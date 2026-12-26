#!/usr/bin/env bash
# Toques y lectura de la pantalla del simulador iOS con AXe. Se carga con
# `source` desde ios-sim-tour.sh e ios-sim-voz.sh, que antes ponen UDID, W y H.
#
# AXe puede contestar dos cosas que no son un fallo de la app (run 51874124139):
#   «The input was refused. No input was sent.»    no se mandó nada: se repite.
#   «Input stopped. Some input may have been sent» quizá llegó: se mira la
#   pantalla y solo se repite si sigue igual.

AXE_TMP=$(mktemp -d)

cat > "$AXE_TMP/buscar.py" <<'PY'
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
    # Lo que queda fuera de la vista llega como 0x0 en (0, 0): no dice si está
    # arriba o abajo, así que no cuenta como encontrado (run 51929670637).
    if isinstance(f, dict) and f.get("width") and f.get("height") and any(isinstance(t, str) and rx.search(t) for t in textos):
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

arbol_de_pantalla() { axe describe-ui --udid "$UDID" 2>/dev/null || true; }

# axe_buscar PATRON YMIN YMAX, en puntos del simulador.
axe_buscar() {
  local arbol
  arbol=$(arbol_de_pantalla)
  python3 -I "$AXE_TMP/buscar.py" "$1" "$2" "$3" "$W" <<<"$arbol"
}

# pantalla_al_registro PNG: lo que hay en pantalla, elemento a elemento, y la
# foto en pequeño, para entender un fallo leyendo solo el registro del run.
pantalla_al_registro() {
  local arbol
  arbol=$(arbol_de_pantalla)
  echo "--- en pantalla ---"
  python3 -I -c '
import json, sys
raw = sys.stdin.read()
def andar(n):
    if isinstance(n, list):
        for x in n: andar(x)
    elif isinstance(n, dict):
        f = n.get("frame") or {}
        t = [str(n.get(k)) for k in ("AXLabel", "AXValue", "title") if n.get(k)]
        if t:
            print("  (%d,%d) %dx%d %s %s" % (f.get("x", 0), f.get("y", 0), f.get("width", 0), f.get("height", 0), n.get("type"), " | ".join(t).replace("\n", " / ")[:160]))
        andar(n.get("children") or [])
try:
    andar(json.loads(raw))
except ValueError:
    print("  sin árbol:", raw[:300])
' <<<"$arbol"
  if [ -s "$1" ] && sips -Z 700 -s format jpeg -s formatOptions 45 "$1" --out "$AXE_TMP/foto.jpg" >/dev/null 2>&1; then
    echo "--- foto (base64, jpeg) ---"
    base64 < "$AXE_TMP/foto.jpg" | fold -w 200
    echo "--- fin de la foto ---"
  fi
}

# axe_entrada ORDEN...: manda un toque, un gesto o una tecla.
# Devuelve 0 si llegó, 3 si AXe se paró a medias y 1 si no hay manera.
axe_entrada() {
  local intento salida
  for intento in $(seq 1 40); do
    if salida=$(axe "$@" --udid "$UDID" 2>&1); then
      [ "$intento" -eq 1 ] || echo "[axe] «$1» llegó al intento $intento" >&2
      return 0
    fi
    case "$salida" in
      *"No input was sent"*) sleep 0.5 ;;
      *"Input stopped"*) echo "[axe] «$1» se paró a medias" >&2; return 3 ;;
      *) echo "[axe] «$*»: $salida" >&2; return 1 ;;
    esac
  done
  echo "[axe] «$*» rechazado $intento veces: $salida" >&2
  return 1
}

# axe_toque X Y: toca y, si AXe se para a medias, mira la pantalla y repite
# solo si no ha cambiado.
axe_toque() {
  local antes despues estado vez
  for vez in 1 2 3 4 5; do
    antes=$(arbol_de_pantalla)
    estado=0
    axe_entrada tap -x "$1" -y "$2" || estado=$?
    [ "$estado" -eq 3 ] || return "$estado"
    sleep 2
    despues=$(arbol_de_pantalla)
    if [ -n "$despues" ] && [ "$antes" != "$despues" ]; then
      echo "[axe] La pantalla cambió: el toque llegó" >&2
      return 0
    fi
  done
  # Un altavoz no cambia la pantalla: quien llama comprueba siempre lo que espera.
  echo "[axe] El toque en ($1, $2) no cambia la pantalla tras $vez veces" >&2
}
