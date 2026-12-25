#!/usr/bin/env bash
# F-20261225-3: ffmpeg en el servidor, con segunda fuente.
#
# El servidor de paquetes de Ubuntu falló las tres veces seguidas y el build
# cayó, por segunda vez (la primera, F-20261223-2). Repetir contra el mismo
# servidor caído no sirve: si no responde, ffmpeg se toma de PyPI. Solo se usa
# para medir y comprimir voces en el servidor; no entra en la app.
#
#   bash tools/instalar_ffmpeg.sh            (FFMPEG_SIN_APT=1 prueba la segunda fuente)
set -uo pipefail
VERSION=0.8.2
DESTINO=${FFMPEG_DESTINO:-/usr/local/bin}
ADMIN=sudo; command -v sudo > /dev/null || ADMIN=

if [ -z "${FFMPEG_SIN_APT:-}" ]; then
  if command -v ffmpeg > /dev/null; then ffmpeg -version | head -1; exit 0; fi
  for intento in 1 2; do
    if $ADMIN timeout -k 10 90 apt-get -o Acquire::Retries=3 -o Acquire::http::Timeout=20 update -qq \
      && $ADMIN timeout -k 10 180 apt-get -o Acquire::Retries=3 -o Acquire::http::Timeout=20 install -y -qq ffmpeg; then
      ffmpeg -version | head -1 && exit 0
    fi
    echo "ffmpeg: intento $intento con Ubuntu sin éxito"
    $ADMIN dpkg --configure -a || true
  done
fi

echo "ffmpeg: segunda fuente, PyPI"
sitio=$(mktemp -d)
timeout -k 10 240 python3 -m pip install -q --retries 5 --timeout 20 --only-binary :all: \
  --target "$sitio" "imageio-ffmpeg==$VERSION" || exit 1
binario=$(find "$sitio" -path '*binaries/ffmpeg-*' -type f | head -1)
[ -n "$binario" ] || { echo "ffmpeg: PyPI no trae el programa"; exit 1; }
$ADMIN install -m 755 "$binario" "$DESTINO/ffmpeg" || exit 1
"$DESTINO/ffmpeg" -version | head -1
