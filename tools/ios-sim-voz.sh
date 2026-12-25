#!/usr/bin/env bash
set -euo pipefail

# O-20261209-1: en el simulador iOS suena la voz y se guardan los tres ficheros
# en la carpeta privada, con el mismo contrato que MainActivity.kt.
#
# Recorrido en castellano y en iPhone, con AXe, sobre el .app ya compilado:
#   En casa (ficha de Nico) -> Hoy -> Las palabras de hoy -> un altavoz
#   En la escuela -> Recursos -> El repaso      (escribe user_progress.json)
#   En la escuela -> Yo -> Formación -> lectura (escribe premios.json)
# criancas.json lo escribe el botón Guardar de la ficha.
#
# Que suena no se supone: lldb se engancha a la app con dos puntos de parada que
# continúan solos, en -[AVAudioPlayer play] (url y duración) y en
# audioPlayerDidFinishPlaying del canal de AppDelegate.swift.
#
# Uso: tools/ios-sim-voz.sh <UDID> <BUNDLE_ID> <APP_PATH> <OUT_DIR>
UDID="${1:?Falta UDID del simulador}"
BUNDLE_ID="${2:?Falta bundle id}"
APP_PATH="${3:?Falta ruta al .app}"
OUT_DIR="${4:?Falta directorio de salida}"

mkdir -p "$OUT_DIR"
OUT_DIR=$(cd "$OUT_DIR" && pwd)
TMP=$(mktemp -d)
EVENTOS="$OUT_DIR/iphone-es-voz-eventos.txt"
LLDB_LOG="$OUT_DIR/iphone-es-voz-lldb.log"
SYS_LOG="$OUT_DIR/iphone-es-voz-sistema.log"
: > "$EVENTOS"
LLDB_PID=""
LOG_PID=""
APP_PID=""
DATA_DIR=""
# Medidas de diseño (iPhone 16 Pro); se corrigen con las del árbol de AXe.
W=402
H=874
# Las capturas empiezan en 11: el paso de iPad cuenta *-0*.png del recorrido.
N=10

aviso() { echo "[voz] $*"; }

foto() {
  N=$((N + 1))
  xcrun simctl io "$UDID" screenshot "$OUT_DIR/iphone-es-voz-$N-$1.png" >/dev/null
  aviso "Captura iphone-es-voz-$N-$1.png"
}

fallo() {
  echo "ERROR [voz]: $*" >&2
  exit 1
}

al_salir() {
  local estado=$?
  set +e
  if [ "$estado" -ne 0 ]; then
    xcrun simctl io "$UDID" screenshot "$OUT_DIR/iphone-es-voz-fallo.png" >/dev/null 2>&1
    axe describe-ui --udid "$UDID" > "$OUT_DIR/iphone-es-voz-fallo-describe-ui.json" 2>&1
    if [ -n "$DATA_DIR" ]; then
      find "$DATA_DIR/Library" -maxdepth 3 > "$OUT_DIR/iphone-es-voz-fallo-carpeta.txt" 2>&1
      cp "$DATA_DIR/Library/Application Support/"*.json "$OUT_DIR/" 2>/dev/null
    fi
    echo "--- eventos ---"; cat "$EVENTOS"
    echo "--- lldb ---"; tail -n 40 "$LLDB_LOG" 2>/dev/null
    echo "--- árbol de accesibilidad ---"
    head -c 6000 "$OUT_DIR/iphone-es-voz-fallo-describe-ui.json"; echo
  fi
  # Solo se paran los dos procesos que arrancó este script.
  [ -n "$LLDB_PID" ] && kill "$LLDB_PID" 2>/dev/null
  [ -n "$LOG_PID" ] && kill "$LOG_PID" 2>/dev/null
  exit "$estado"
}
trap al_salir EXIT

# --- Lectura de la pantalla --------------------------------------------------

cat > "$TMP/buscar.py" <<'PY'
"""Lee `axe describe-ui` y busca un elemento. Salida: VE x y | FUERA x y | NO."""
import json, re, sys

patron, ymin, ymax, ancho = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
raw = sys.stdin.read()
ini = min([i for i in (raw.find("["), raw.find("{")) if i >= 0], default=-1)
try:
    arbol = json.loads(raw[ini:]) if ini >= 0 else []
except ValueError:
    arbol = []
rx = re.compile(patron, re.M)
ve, fuera = [], []


def andar(n):
    if isinstance(n, list):
        for x in n:
            andar(x)
        return
    if not isinstance(n, dict):
        return
    f = n.get("frame")
    textos = [n.get(k) for k in ("AXLabel", "label", "AXValue", "value", "title")]
    if isinstance(f, dict) and any(isinstance(t, str) and rx.search(t) for t in textos):
        x = f.get("x", 0) + f.get("width", 0) / 2
        y = f.get("y", 0) + f.get("height", 0) / 2
        area = f.get("width", 0) * f.get("height", 0)
        (ve if ymin <= y <= ymax and 0 <= x <= ancho else fuera).append((area, y, x))
    for v in n.values():
        if isinstance(v, (list, dict)):
            andar(v)


andar(arbol)
if ve:
    _, y, x = min(ve)
    print("VE", round(x), round(y))
elif fuera:
    _, y, x = min(fuera)
    print("FUERA", round(x), round(y))
else:
    print("NO 0 0")
PY

# Coordenadas de diseño (402x874) a puntos del simulador.
px() { echo $(($1 * W / 402)); }
py() { echo $(($1 * H / 874)); }

# buscar PATRON [YMIN YMAX] (en coordenadas de diseño)
buscar() {
  { axe describe-ui --udid "$UDID" 2>/dev/null || true; } \
    | python3 -I "$TMP/buscar.py" "$1" "$(py "${2:-0}")" "$(py "${3:-874}")" "$W"
}

# esperar PATRON [SEGUNDOS]: sondea hasta que el elemento está a la vista.
esperar() {
  local fin=$((SECONDS + ${2:-30})) estado
  while true; do
    read -r estado _ _ <<<"$(buscar "$1")"
    [ "$estado" = "VE" ] && return 0
    [ "$SECONDS" -ge "$fin" ] && fallo "no apareció «$1» en ${2:-30} s"
    sleep 1
  done
}

# tocar PATRON FX FY [YMIN YMAX]: por etiqueta y, si no aparece, por posición.
tocar() {
  local fin=$((SECONDS + 15)) estado x y
  while true; do
    read -r estado x y <<<"$(buscar "$1" "${4:-0}" "${5:-874}")"
    if [ "$estado" = "VE" ]; then
      aviso "Toco «$1» en ($x, $y)"
      break
    fi
    if [ "$SECONDS" -ge "$fin" ]; then
      x=$(px "$2")
      y=$(py "$3")
      aviso "«$1» sin etiqueta a la vista; toco por posición ($x, $y)"
      break
    fi
    sleep 1
  done
  axe tap -x "$x" -y "$y" --udid "$UDID" >/dev/null
  sleep 1
}

# bajar_hasta PATRON YMIN YMAX: desplaza la lista hasta tenerlo a la vista.
bajar_hasta() {
  local i estado y desde hasta
  for i in $(seq 1 16); do
    read -r estado _ y <<<"$(buscar "$1" "$2" "$3")"
    [ "$estado" = "VE" ] && return 0
    desde=$(py 620)
    hasta=$(py 370)
    # Si ya quedó por encima, se vuelve atrás.
    if [ "$estado" = "FUERA" ] && [ "$y" -lt "$(py "$2")" ]; then
      desde=$(py 370)
      hasta=$(py 620)
    fi
    axe swipe --start-x $((W / 2)) --start-y "$desde" --end-x $((W / 2)) --end-y "$hasta" \
      --duration 0.8 --udid "$UDID" >/dev/null
    sleep 1.5
  done
  fallo "no se llega a «$1» tras $i desplazamientos"
}

esperar_fichero() {
  local fin=$((SECONDS + 20))
  until [ -s "$DATA_DIR/Library/Application Support/$1" ]; do
    [ "$SECONDS" -ge "$fin" ] && fallo "la app no escribió $1"
    sleep 1
  done
  aviso "Escrito $1"
}

lanzar() {
  local salida
  xcrun simctl terminate "$UDID" "$BUNDLE_ID" 2>/dev/null || true
  salida=$(xcrun simctl launch "$UDID" "$BUNDLE_ID")
  echo "$salida"
  APP_PID=$(echo "$salida" | awk '{print $NF}')
  esperar '^En casa\. ' 90
}

# --- 1. Instalación limpia y ficha en casa ----------------------------------

xcrun simctl boot "$UDID" 2>/dev/null || true
xcrun simctl bootstatus "$UDID" -b
xcrun simctl terminate "$UDID" "$BUNDLE_ID" 2>/dev/null || true
xcrun simctl spawn "$UDID" defaults write -g AppleLanguages '("es")'
# Sin restos del recorrido: los tres ficheros tienen que nacer aquí.
xcrun simctl uninstall "$UDID" "$BUNDLE_ID" 2>/dev/null || true
xcrun simctl install "$UDID" "$APP_PATH"
DATA_DIR=$(xcrun simctl get_app_container "$UDID" "$BUNDLE_ID" data)

lanzar
read -r W H < <({ axe describe-ui --udid "$UDID" 2>/dev/null || true; } | python3 -I -c '
import json, sys
raw = sys.stdin.read()
try:
    d = json.loads(raw[raw.index("["):])
    f = d[0]["frame"]
    w, h = int(f["width"]), int(f["height"])
    assert 300 <= w <= 500 and 600 <= h <= 1100
    print(w, h)
except Exception:
    print(402, 874)
')
aviso "Pantalla lógica: ${W}x${H} pt"
foto bienvenida

tocar '^ES$' 350 106
tocar '^En casa\. ' 201 574
esperar '¿Quién va a aprender\?' 30

tocar '^Nombre o apodo$' 201 292 200 500
sleep 1
axe type 'Nico' --udid "$UDID" >/dev/null
# Intro (HID 40) cierra el teclado, que taparía la edad.
axe key 40 --udid "$UDID" >/dev/null
esperar 'Nico' 15
sleep 1
tocar '^1 año$' 139 498 100 800
foto ficha

bajar_hasta '^Guardar$' 130 830
tocar '^Guardar$' 201 702 130 830
esperar '^No, entrar en casa$' 30
esperar_fichero criancas.json
foto ficha-guardada
tocar '^No, entrar en casa$' 201 397
esperar 'La lección de esta semana' 30
foto hoy

# --- 2. Actividad con altavoz: que suene ------------------------------------

bajar_hasta '^Las palabras de hoy\. ' 140 750
tocar '^Las palabras de hoy\. ' 106 500 140 750
esperar '^Escuchar: ' 30
foto palabras-de-hoy

# En el runner de CI, permiso de depuración sin diálogo.
if [ "${CI:-}" = "true" ]; then
  sudo -n /usr/sbin/DevToolsSecurity -enable 2>/dev/null || true
fi

cat > "$TMP/voz_lldb.py" <<'PY'
"""Dos puntos de parada que anotan y continúan solos."""
import os

import lldb

EVENTOS = os.environ["VOZ_EVENTOS"]


def anotar(linea):
    with open(EVENTOS, "a") as f:
        f.write(linea + "\n")


def evaluar(frame, expr, objeto):
    op = lldb.SBExpressionOptions()
    op.SetLanguage(lldb.eLanguageTypeObjC_plus_plus)
    op.SetTimeoutInMicroSeconds(30_000_000)
    op.SetIgnoreBreakpoints(True)
    op.SetSuppressPersistentResult(True)
    v = frame.EvaluateExpression(expr, op)
    if not v.GetError().Success():
        return "ERROR " + " ".join(str(v.GetError().GetCString()).split())
    return str(v.GetObjectDescription() if objeto else v.GetValue())


def al_play(frame, bp_loc, extra):
    reg = frame.FindRegister("arg1")
    if not reg.IsValid():
        reg = frame.FindRegister("x0")
    yo = "(id)0x%x" % reg.GetValueAsUnsigned()
    url = evaluar(frame, "(id)[(id)[%s url] absoluteString]" % yo, True)
    dur = evaluar(frame, "(double)[%s duration]" % yo, False)
    # O-20261225-3: las voces salen del banco, como datos en CAF y sin fichero.
    tam = evaluar(frame, "(unsigned long)[(id)[%s data] length]" % yo, False)
    anotar("PLAY dur=%s url=%s datos=%s" % (dur, url.strip(), tam))
    return False


def al_acabar(frame, bp_loc, extra):
    anotar("FIN " + str(frame.GetFunctionName()))
    return False


def __lldb_init_module(debugger, extra):
    target = debugger.GetSelectedTarget()
    play = target.BreakpointCreateByName("-[AVAudioPlayer play]")
    play.SetScriptCallbackFunction("voz_lldb.al_play")
    fin = target.BreakpointCreateByRegex("LuaAudioChannel.*audioPlayerDidFinishPlaying")
    fin.SetScriptCallbackFunction("voz_lldb.al_acabar")
    anotar("LISTO play=%d fin=%d" % (play.GetNumLocations(), fin.GetNumLocations()))
PY

cat > "$TMP/voz.lldb" <<EOF
process attach --pid $APP_PID
process handle -p true -s false -n false SIGPROF SIGUSR1 SIGUSR2 SIGPIPE
command script import $TMP/voz_lldb.py
process continue
EOF

xcrun simctl spawn "$UDID" log stream --level debug --style compact \
  --predicate "processID == $APP_PID" > "$SYS_LOG" 2>&1 &
LOG_PID=$!

aviso "Enganchando lldb al proceso $APP_PID"
VOZ_EVENTOS="$EVENTOS" xcrun lldb --batch -s "$TMP/voz.lldb" > "$LLDB_LOG" 2>&1 &
LLDB_PID=$!
FIN_ESPERA=$((SECONDS + 240))
until grep -q '^LISTO ' "$EVENTOS"; do
  kill -0 "$LLDB_PID" 2>/dev/null || fallo "lldb terminó sin poner los puntos de parada"
  [ "$SECONDS" -ge "$FIN_ESPERA" ] && fallo "lldb no quedó listo en 240 s"
  sleep 2
done
grep -q '^LISTO play=[1-9][0-9]* fin=[1-9]' "$EVENTOS" || fallo "algún punto de parada quedó sin resolver: $(cat "$EVENTOS")"
sleep 3

esperar '^Escuchar: ' 60
tocar '^Escuchar: ' 68 244 130 830
FIN_ESPERA=$((SECONDS + 90))
until grep -q '^PLAY ' "$EVENTOS"; do
  [ "$SECONDS" -ge "$FIN_ESPERA" ] && fallo "se tocó el altavoz y AVAudioPlayer play no se llamó"
  sleep 1
done
foto sonando
FIN_ESPERA=$((SECONDS + 60))
until awk '/^PLAY /{p=1} p && /^FIN /{ok=1} END{exit !ok}' "$EVENTOS"; do
  [ "$SECONDS" -ge "$FIN_ESPERA" ] && fallo "la reproducción empezó y no llegó audioPlayerDidFinishPlaying"
  sleep 1
done
cat "$EVENTOS"
python3 -I - "$EVENTOS" <<'PY' || fallo "no hay un play con una grabación de la app, duración > 0 y final posterior"
import re, sys

lineas = open(sys.argv[1], encoding="utf-8").read().splitlines()
for i, linea in enumerate(lineas):
    m = re.match(r"PLAY dur=([0-9.]+) url=(?:.*flutter_assets/assets/|.* datos=[1-9])", linea)
    if m and float(m.group(1)) > 0 and any(x.startswith("FIN ") for x in lineas[i + 1:]):
        print("[voz] SUENA:", linea)
        sys.exit(0)
sys.exit(1)
PY
foto terminada

# Al cerrar la app, lldb acaba solo.
xcrun simctl terminate "$UDID" "$BUNDLE_ID" 2>/dev/null || true
for _ in $(seq 1 30); do
  kill -0 "$LLDB_PID" 2>/dev/null || break
  sleep 1
done
kill "$LLDB_PID" 2>/dev/null || true
wait "$LLDB_PID" 2>/dev/null || true
LLDB_PID=""
kill "$LOG_PID" 2>/dev/null || true
wait "$LOG_PID" 2>/dev/null || true
LOG_PID=""

# --- 3. En la escuela: repaso (user_progress) y lectura (premios) -----------

lanzar
tocar '^En la escuela\. ' 201 678
esperar '^Recursos$' 30
tocar '^Recursos$' 251 806
esperar 'PARA LA ASAMBLEA' 30

bajar_hasta '^El repaso$' 140 750
tocar '^El repaso$' 201 483 140 750
esperar '^Pausar temporizador$|PRIMERO, EL NÚCLEO|SIN REPASAR|NUEVA HOY' 30
bajar_hasta '^Mostrar el significado$' 130 845
tocar '^Mostrar el significado$' 201 800 130 845
bajar_hasta '^Bien$' 130 845
foto repaso
tocar '^Bien$' 137 800 130 845
esperar_fichero user_progress.json
foto repaso-puntuado

tocar '^Back$' 28 90 40 140
esperar '^Yo$' 30
tocar '^Yo$' 352 806
esperar '^Formación en el aula$' 30
tocar '^Formación en el aula$' 201 537 130 750
esperar '^Las cuatro fases de la asamblea$' 30
bajar_hasta '^El pulso que se ve$' 140 830
tocar '^El pulso que se ve$' 201 458 140 830
esperar 'Paso 1 de 6' 30
for paso in 2 3 4 5; do
  tocar '^Siguiente$' 235 796
  esperar "Paso $paso de 6" 20
done
tocar '^Verdadero$' 201 407
sleep 1
tocar '^Siguiente$' 235 796
esperar 'Paso 6 de 6' 20
tocar '^Verdadero$' 201 407
esperar_fichero premios.json
foto lectura-hecha

# --- 4. Los tres ficheros en la carpeta privada -----------------------------

# La misma que devuelve `filesDir` en ios/Runner/AppDelegate.swift.
CARPETA="$DATA_DIR/Library/Application Support"
aviso "Carpeta privada: $CARPETA"
ls -l "$CARPETA"
python3 -I - "$CARPETA" "$OUT_DIR" <<'PY' || fallo "los ficheros guardados no cumplen el contrato"
import json, os, re, shutil, sys

carpeta, salida = sys.argv[1], sys.argv[2]
mal = []
datos = {}
for nombre in ("criancas.json", "premios.json", "user_progress.json"):
    ruta = os.path.join(carpeta, nombre)
    if not os.path.isfile(ruta):
        mal.append(f"falta {nombre}")
        continue
    shutil.copy(ruta, os.path.join(salida, nombre))
    try:
        datos[nombre] = json.load(open(ruta, encoding="utf-8"))
    except ValueError as e:
        mal.append(f"{nombre} no es JSON: {e}")


def sin_hora(valor, donde, clave=""):
    if isinstance(valor, dict):
        for k, v in valor.items():
            if re.search(r"hora|time|hour|minut", k, re.I):
                mal.append(f"{donde}: clave con hora «{k}»")
            sin_hora(v, donde, k)
    elif isinstance(valor, list):
        for v in valor:
            sin_hora(v, donde, clave)
    elif isinstance(valor, str):
        if re.search(r"\d{1,2}:\d{2}|\d{4}-\d{2}-\d{2}[T ]\d", valor):
            mal.append(f"{donde}: hora en «{valor}»")
    elif isinstance(valor, (int, float)) and not isinstance(valor, bool):
        # Milisegundos o segundos desde 1970 (los `id` de tarjeta son otra cosa).
        if valor >= 1e11 or (clave != "id" and 1.5e9 <= valor <= 2.5e9):
            mal.append(f"{donde}: instante en «{clave}» = {valor}")


for nombre, contenido in datos.items():
    sin_hora(contenido, nombre)
    print(f"[voz] {nombre}: {json.dumps(contenido, ensure_ascii=False)}")

if not mal:
    if [c.get("nome") for c in datos["criancas.json"].get("criancas", [])] != ["Nico"]:
        mal.append("criancas.json no tiene la ficha de Nico")
    if datos["premios.json"].get("docente", {}).get("capsulas", 0) < 1:
        mal.append("premios.json no cuenta la lectura")
    if not datos["user_progress.json"].get("fsrsCards"):
        mal.append("user_progress.json no tiene la tarjeta repasada")
for m in mal:
    print("ERROR [voz]:", m)
sys.exit(1 if mal else 0)
PY

echo "OK [voz]: suena en el simulador y los tres ficheros están en la carpeta privada, sin horas"
