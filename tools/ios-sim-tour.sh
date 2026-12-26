#!/usr/bin/env bash
set -euo pipefail

# Recorrido de 3 pantallas en simulador iOS mediante AXe (T4):
#   01-bienvenida · 02-na-escola · 03-na-casa
# En cada aparato (iphone/ipad) y cada lengua (gl/es) → 12 capturas en total.
# Método adaptado de FrankBetances/Valeria:ios/comun/scripts/ios-sim-tour.sh.
# Uso: tools/ios-sim-tour.sh <UDID> <BUNDLE_ID> <OUT_DIR> <PREFIX> <LANG>
UDID="${1:?Falta UDID}"
BUNDLE_ID="${2:?Falta bundle id}"
OUT_DIR="${3:?Falta directorio de salida}"
PREFIX="${4:-iphone}"
LANG_CODE="${5:-gl}"

mkdir -p "$OUT_DIR"

# Obtener dimensiones lógicas en puntos para coordenadas de respaldo
read -r SCR_W SCR_H < <(python3 - "$UDID" "$PREFIX" <<'PY'
import json, re, subprocess, sys
udid, prefix = sys.argv[1], sys.argv[2]
w, h = (402, 874) if prefix == "iphone" else (1032, 1376)
try:
    out = subprocess.check_output(
        ["axe", "--output", "json", "displays", "--udid", udid],
        text=True,
        stderr=subprocess.DEVNULL,
    )
    text = json.dumps(json.loads(out))
    mw = re.search(r'"width"\s*:\s*(\d+(?:\.\d+)?)', text)
    mh = re.search(r'"height"\s*:\s*(\d+(?:\.\d+)?)', text)
    if mw and mh:
        pw, ph = float(mw.group(1)), float(mh.group(1))
        if 300 <= pw <= 1600 and 500 <= ph <= 2000:
            w, h = pw, ph
except Exception:
    pass
print(int(round(w)), int(round(h)))
PY
)
echo "[$PREFIX/$LANG_CODE] Pantalla lógica: ${SCR_W}x${SCR_H} pt"

W="$SCR_W"
H="$SCR_H"
# shellcheck source=tools/ios-sim-axe.sh
source "$(dirname "$0")/ios-sim-axe.sh"

fallo() {
  echo "ERROR [$PREFIX/$LANG_CODE]: $*" >&2
  xcrun simctl io "$UDID" screenshot "$OUT_DIR/${PREFIX}-${LANG_CODE}-recorrido-fallo.png" >/dev/null 2>&1 || true
  arbol_de_pantalla > "$OUT_DIR/${PREFIX}-${LANG_CODE}-recorrido-fallo.json"
  pantalla_al_registro "$OUT_DIR/${PREFIX}-${LANG_CODE}-recorrido-fallo.png"
  exit 1
}

# ver PATRON [SEGUNDOS]: espera a que el elemento esté en pantalla. Sin esto el
# recorrido salía en verde con tres capturas de la misma pantalla (run 51874124139).
ver() {
  local fin=$((SECONDS + ${2:-60})) estado
  while true; do
    read -r estado _ _ <<<"$(axe_buscar "$1" 0 "$H")"
    [ "$estado" = "VE" ] && return 0
    [ "$SECONDS" -ge "$fin" ] && fallo "no aparece «$1» en ${2:-60} s"
    sleep 1
  done
}

# tocar PATRON: lo busca por su etiqueta y lo toca donde está.
tocar() {
  local x y
  ver "$1"
  read -r _ x y <<<"$(axe_buscar "$1" 0 "$H")"
  echo "[$PREFIX/$LANG_CODE] Toco «$1» en ($x, $y)"
  axe_toque "$x" "$y" || fallo "el toque en «$1» no llegó a la app"
}

# Etiquetas de los dos portales y de lo que abre cada uno (NomesInicio).
if [ "$LANG_CODE" = "es" ]; then
  LABEL_CASA='^En casa\. '
  LABEL_ESCOLA='^En la escuela\. '
  BOTON_LENGUA='^ES$'
  DENTRO_CASA='¿Quién va a aprender\?'
else
  LABEL_CASA='^Na casa\. '
  LABEL_ESCOLA='^Na escola\. '
  BOTON_LENGUA='^GL$'
  DENTRO_CASA='Quen vai aprender\?'
fi
DENTRO_ESCOLA='Recursos'

select_es_if_needed() {
  # Si la app no ha arrancado en la lengua pedida, se elige en el selector.
  local estado
  ver '^(En|Na) casa\. ' 90
  read -r estado _ _ <<<"$(axe_buscar "$LABEL_CASA" 0 "$H")"
  if [ "$estado" != "VE" ]; then
    tocar "$BOTON_LENGUA"
  fi
  ver "$LABEL_CASA"
}

relaunch_welcome() {
  xcrun simctl terminate "$UDID" "$BUNDLE_ID" 2>/dev/null || true
  sleep 1
  xcrun simctl spawn "$UDID" defaults write -g AppleLanguages "(\"$LANG_CODE\")"
  xcrun simctl launch "$UDID" "$BUNDLE_ID" >/dev/null
  sleep 4
  select_es_if_needed
}

# 1) Bienvenida (la app ya está arrancada tras ios-sim-smoke.sh)
select_es_if_needed
sleep 2
echo "=== [$PREFIX/$LANG_CODE] Captura 1 → ${PREFIX}-${LANG_CODE}-01-bienvenida.png ==="
xcrun simctl io "$UDID" screenshot "$OUT_DIR/${PREFIX}-${LANG_CODE}-01-bienvenida.png"
ls -lh "$OUT_DIR/${PREFIX}-${LANG_CODE}-01-bienvenida.png"

# 2) Na escola (Portal Docentes)
echo "=== [$PREFIX/$LANG_CODE] Entrando en Na escola ==="
tocar "$LABEL_ESCOLA"
ver "$DENTRO_ESCOLA"
sleep 2
echo "=== [$PREFIX/$LANG_CODE] Captura 2 → ${PREFIX}-${LANG_CODE}-02-na-escola.png ==="
xcrun simctl io "$UDID" screenshot "$OUT_DIR/${PREFIX}-${LANG_CODE}-02-na-escola.png"
ls -lh "$OUT_DIR/${PREFIX}-${LANG_CODE}-02-na-escola.png"

# 3) Volver a bienvenida y entrar en Na casa (Portal Familias)
echo "=== [$PREFIX/$LANG_CODE] Relanzando para entrar en Na casa ==="
relaunch_welcome
tocar "$LABEL_CASA"
ver "$DENTRO_CASA"
sleep 2
echo "=== [$PREFIX/$LANG_CODE] Captura 3 → ${PREFIX}-${LANG_CODE}-03-na-casa.png ==="
xcrun simctl io "$UDID" screenshot "$OUT_DIR/${PREFIX}-${LANG_CODE}-03-na-casa.png"
ls -lh "$OUT_DIR/${PREFIX}-${LANG_CODE}-03-na-casa.png"

echo "=== [$PREFIX/$LANG_CODE] Resumen SHA-256 ==="
shasum -a 256 "$OUT_DIR/${PREFIX}-${LANG_CODE}-"0*.png
DISTINTAS=$(shasum -a 256 "$OUT_DIR/${PREFIX}-${LANG_CODE}-"0*.png | awk '{print $1}' | sort -u | wc -l)
[ "$DISTINTAS" -eq 3 ] || fallo "hay capturas repetidas: solo $DISTINTAS distintas de 3"
echo "OK: 3 capturas completadas para $PREFIX ($LANG_CODE)"
