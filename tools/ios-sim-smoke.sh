#!/usr/bin/env bash
set -euo pipefail

# Smoke test de arranque en simulador iOS para Descubre con Lúa (T4).
# Método adaptado de FrankBetances/Valeria:ios/comun/scripts/ios-sim-smoke.sh.
# Uso: tools/ios-sim-smoke.sh <UDID> <BUNDLE_ID> <APP_PATH> <OUT_DIR> <PREFIX> <LANG>
UDID="${1:?Falta UDID del simulador}"
BUNDLE_ID="${2:?Falta bundle id}"
APP_PATH="${3:?Falta ruta al .app}"
OUT_DIR="${4:?Falta directorio de salida}"
PREFIX="${5:-iphone}"
LANG_CODE="${6:-gl}"

mkdir -p "$OUT_DIR"
LOG_FILE="$OUT_DIR/${PREFIX}-${LANG_CODE}-launch.log"
PNG_FILE="$OUT_DIR/${PREFIX}-${LANG_CODE}-launch.png"

echo "=== [$PREFIX/$LANG_CODE] Arrancando simulador $UDID ==="
xcrun simctl boot "$UDID" 2>/dev/null || true
xcrun simctl bootstatus "$UDID" -b

# Barra de estado limpia y determinista
xcrun simctl status_bar "$UDID" override \
  --time "09:41" \
  --batteryState charged \
  --batteryLevel 100 \
  --wifiBars 3 \
  --cellularBars 4 2>/dev/null || true

# Fijar idioma del simulador antes de arrancar
xcrun simctl terminate "$UDID" "$BUNDLE_ID" 2>/dev/null || true
xcrun simctl spawn "$UDID" defaults write -g AppleLanguages "(\"$LANG_CODE\")"

echo "=== [$PREFIX/$LANG_CODE] Instalando $APP_PATH ==="
xcrun simctl uninstall "$UDID" "$BUNDLE_ID" 2>/dev/null || true
xcrun simctl install "$UDID" "$APP_PATH"

APP_EXEC=$(defaults read "$APP_PATH/Info.plist" CFBundleExecutable 2>/dev/null || echo "Runner")
echo "Ejecutable: $APP_EXEC"

# Captura de logs del proceso durante >15s
xcrun simctl spawn "$UDID" log stream \
  --style compact \
  --predicate "process == \"$APP_EXEC\" OR eventMessage CONTAINS \"Flutter\" OR eventMessage CONTAINS \"ASSET_UNAVAILABLE\"" \
  > "$LOG_FILE" 2>&1 &
LOG_PID=$!

echo "=== [$PREFIX/$LANG_CODE] Lanzando $BUNDLE_ID ==="
LAUNCH_OUT=$(xcrun simctl launch "$UDID" "$BUNDLE_ID")
echo "$LAUNCH_OUT"
APP_PID=$(echo "$LAUNCH_OUT" | awk '{print $2}')

sleep 16

# Comprobar que el proceso sigue vivo tras >15 s (sin crash nativo al abrir)
ALIVE=0
# Sin tubería a `grep -q`: con pipefail, grep corta al encontrar la app, el
# comando muere con «Broken pipe» y una app viva salía como muerta (run 51865317925).
PROCESOS=$(xcrun simctl spawn "$UDID" launchctl list)
if [ -n "$APP_PID" ] && grep -qF "$BUNDLE_ID" <<<"$PROCESOS"; then
  ALIVE=1
fi
echo "Proceso tras 16s (PID=$APP_PID): alive=$ALIVE" | tee -a "$LOG_FILE"

echo "=== [$PREFIX/$LANG_CODE] Capturando pantalla inicial en $PNG_FILE ==="
xcrun simctl io "$UDID" screenshot "$PNG_FILE"
ls -lh "$PNG_FILE" "$LOG_FILE"

kill "$LOG_PID" 2>/dev/null || true
wait "$LOG_PID" 2>/dev/null || true

# Comprobar si hubo crash report en DiagnosticReports
CRASHES=$(find "$HOME/Library/Logs/DiagnosticReports" -maxdepth 2 -name "${APP_EXEC}*" -mmin -5 2>/dev/null || true)
if [ -n "$CRASHES" ]; then
  echo "ERROR: Se detectaron crash reports recientes:" | tee -a "$LOG_FILE"
  echo "$CRASHES" | tee -a "$LOG_FILE"
  head -n 80 "$(echo "$CRASHES" | head -n 1)" >> "$LOG_FILE" || true
  exit 1
fi

REGISTRO=$(grep -v '^Filtering the log data' "$LOG_FILE" || true)
if grep -qE "Fatal Exception|EXC_BAD_ACCESS|SIGABRT|NSInvalidArgumentException" <<<"$REGISTRO"; then
  echo "ERROR: Excepción fatal detectada en $LOG_FILE"
  tail -n 60 "$LOG_FILE"
  exit 1
fi

if [ "$ALIVE" -ne 1 ]; then
  echo "ERROR: La app no siguió viva tras 16 segundos"
  tail -n 60 "$LOG_FILE"
  exit 1
fi

echo "OK: $PREFIX ($LANG_CODE) arrancó, siguió viva >15s y generó captura ($PNG_FILE)"
