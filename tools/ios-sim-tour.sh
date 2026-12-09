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

tap_label_or_xy() {
  local label="$1"
  local fx="$2"
  local fy="$3"
  if axe tap --label "$label" --udid "$UDID" >/dev/null 2>&1; then
    echo "[$PREFIX/$LANG_CODE] Pulsado por etiqueta AXe: $label"
  else
    echo "[$PREFIX/$LANG_CODE] Etiqueta '$label' no encontrada; usando coordenadas ($fx, $fy)"
    axe tap -x "$fx" -y "$fy" --udid "$UDID" || true
  fi
}

select_es_if_needed() {
  if [ "$LANG_CODE" = "es" ]; then
    # La app arranca en gl por defecto; pulsar el botón ES del selector arriba a la derecha.
    local es_x es_y
    if [ "$PREFIX" = "ipad" ]; then
      es_x=$((SCR_W * 75 / 100))
      es_y=$((SCR_H * 6 / 100))
    else
      es_x=$((SCR_W * 86 / 100))
      es_y=$((SCR_H * 12 / 100))
    fi
    tap_label_or_xy "ES" "$es_x" "$es_y"
    sleep 1.5
  fi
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

# Etiquetas de los dos portales según idioma (NomesInicio)
if [ "$LANG_CODE" = "es" ]; then
  LABEL_CASA="En casa"
  LABEL_ESCOLA="En la escuela"
else
  LABEL_CASA="Na casa"
  LABEL_ESCOLA="Na escola"
fi

CASA_X=$((SCR_W * 50 / 100))
ESCOLA_X=$((SCR_W * 50 / 100))
if [ "$PREFIX" = "ipad" ]; then
  CASA_Y=$((SCR_H * 79 / 100))
  ESCOLA_Y=$((SCR_H * 86 / 100))
else
  CASA_Y=$((SCR_H * 65 / 100))
  ESCOLA_Y=$((SCR_H * 77 / 100))
fi

# 2) Na escola (Portal Docentes)
echo "=== [$PREFIX/$LANG_CODE] Entrando en $LABEL_ESCOLA ==="
tap_label_or_xy "$LABEL_ESCOLA" "$ESCOLA_X" "$ESCOLA_Y"
sleep 3
echo "=== [$PREFIX/$LANG_CODE] Captura 2 → ${PREFIX}-${LANG_CODE}-02-na-escola.png ==="
xcrun simctl io "$UDID" screenshot "$OUT_DIR/${PREFIX}-${LANG_CODE}-02-na-escola.png"
ls -lh "$OUT_DIR/${PREFIX}-${LANG_CODE}-02-na-escola.png"

# 3) Volver a bienvenida y entrar en Na casa (Portal Familias)
echo "=== [$PREFIX/$LANG_CODE] Relanzando para entrar en $LABEL_CASA ==="
relaunch_welcome
tap_label_or_xy "$LABEL_CASA" "$CASA_X" "$CASA_Y"
sleep 3
echo "=== [$PREFIX/$LANG_CODE] Captura 3 → ${PREFIX}-${LANG_CODE}-03-na-casa.png ==="
xcrun simctl io "$UDID" screenshot "$OUT_DIR/${PREFIX}-${LANG_CODE}-03-na-casa.png"
ls -lh "$OUT_DIR/${PREFIX}-${LANG_CODE}-03-na-casa.png"

echo "=== [$PREFIX/$LANG_CODE] Resumen SHA-256 ==="
shasum -a 256 "$OUT_DIR/${PREFIX}-${LANG_CODE}-"0*.png
echo "OK: 3 capturas completadas para $PREFIX ($LANG_CODE)"
