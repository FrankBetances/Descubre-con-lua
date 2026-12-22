#!/usr/bin/env bash
# O-20261202-3 (F-20261202-3): lo terminado y en verde llega a main solo.
#
# Frank, 02/12/2026: «desde el maldito principio te dije que sería en
# automático». Este script hace entero el paso que se quedaba a medias:
#   1. comprueba que el run de Gates de ESTE commit en la rama salió en verde;
#   2. sube el commit a main solo si main no tiene nada que la rama no tenga
#      (avance directo: nunca reescribe main ni fuerza nada);
#   3. espera el run de Gates de main y dice cómo acaba; si se cancela por
#      tiempo (no por un fallo), lo relanza una vez.
#
#   bash tools/subir_a_main.sh
set -euo pipefail
cd "$(dirname "$0")/.."
REPO=FrankBetances/Descubre-con-lua
RAMA=$(git rev-parse --abbrev-ref HEAD)
SHA=$(git rev-parse HEAD)

# F-20261217-5: nunca se sube a main con un defecto conocido sin arreglar.
if grep -q '^- ' docs/DEFECTOS_ABIERTOS.md; then
  echo "ALTO: hay defectos conocidos sin arreglar en docs/DEFECTOS_ABIERTOS.md:"
  grep '^- ' docs/DEFECTOS_ABIERTOS.md; exit 1
fi

# F-20261222-3: main lanza los builds; hace falta la captura y el sí de Frank.
python3 tools/frenos_frank.py --build

git fetch -q origin "$RAMA" main
if [ "$(git rev-parse "origin/$RAMA")" != "$SHA" ]; then
  echo "ALTO: el commit local no está empujado a origin/$RAMA."; exit 1
fi
if [ "$(git rev-list --count HEAD..origin/main)" != 0 ]; then
  echo "ALTO: main tiene commits que la rama no tiene; primero un merge en la rama."; exit 1
fi

run_de() {  # run de Gates (push) de un commit en una rama
  gh api "repos/$REPO/actions/runs?branch=$1&head_sha=$2&per_page=10" \
    --jq '[.workflow_runs[] | select(.name=="Gates") | select(.event=="push")][0] | "\(.id) \(.status) \(.conclusion)"'
}

esperar() {  # espera un run hasta que acabe; imprime su conclusión
  local id=$1 s
  while :; do
    s=$(gh api "repos/$REPO/actions/runs/$id" --jq '"\(.status) \(.conclusion)"')
    [ "${s%% *}" = completed ] && { echo "${s#* }"; return; }
    timeout 60 tail -f /dev/null || true
  done
}

read -r ID ESTADO CONCL <<<"$(run_de "$RAMA" "$SHA")"
if [ -z "${ID:-}" ] || [ "$ID" = null ]; then
  echo "ALTO: no hay run de Gates para $SHA en $RAMA."; exit 1
fi
[ "$ESTADO" = completed ] || CONCL=$(esperar "$ID")
if [ "$CONCL" != success ]; then
  echo "ALTO: el run $ID de la rama acabó en «$CONCL»; no se sube a main."; exit 1
fi
echo "Rama en verde (run $ID). Subiendo $SHA a main…"
git push origin HEAD:main

# F-20261222-4: el build de iOS se vigila hasta TestFlight, sin esperar a Gates.
bash tools/vigilar_ios.sh "$SHA" &
IOS=$!

for intento in 1 2; do
  ID=""
  for _ in $(seq 1 20); do
    read -r ID _ _ <<<"$(run_de main "$SHA")"
    [ -n "$ID" ] && [ "$ID" != null ] && break
    timeout 20 tail -f /dev/null || true
  done
  CONCL=$(esperar "$ID")
  echo "main: run $ID, intento $intento: $CONCL"
  [ "$CONCL" = success ] && { wait "$IOS"; exit $?; }
  if [ "$CONCL" = cancelled ] && [ "$intento" = 1 ]; then
    gh api -X POST "repos/$REPO/actions/runs/$ID/rerun" >/dev/null
    continue
  fi
  wait "$IOS" || true
  exit 1
done
exit 1
