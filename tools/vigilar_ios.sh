#!/usr/bin/env bash
# F-20261222-4: el build de iOS de un commit de main llega a TestFlight o se dice
# por qué no. Si GitHub no tiene un Mac libre, cancela el job sin dar un solo
# paso: eso no es un fallo del código y se relanza solo. Un fallo de verdad (con
# pasos ejecutados) no se relanza: se para y se dice qué paso falló.
#
#   bash tools/vigilar_ios.sh <commit>
set -uo pipefail
R=repos/FrankBetances/Descubre-con-lua/actions
SHA=${1:?falta el commit}
pausa() { timeout "$1" tail -f /dev/null || true; }

ID=""
for _ in $(seq 1 10); do
  ID=$(gh api "$R/workflows/ios-testflight.yml/runs?head_sha=$SHA&per_page=1" --jq '.workflow_runs[0].id // empty' 2>/dev/null)
  [ -n "$ID" ] && break
  pausa 20
done
if [ -z "$ID" ]; then
  echo "iOS: este commit no lanza build (no cambia código de la app)."; exit 0
fi

for intento in 1 2 3 4 5 6; do
  until [ "$(gh api "$R/runs/$ID" --jq .status 2>/dev/null)" = completed ]; do pausa 60; done
  C=$(gh api "$R/runs/$ID" --jq .conclusion)
  if [ "$C" = success ]; then
    echo "iOS: build $(gh api "$R/runs/$ID" --jq .run_number) subido a TestFlight (run $ID)."; exit 0
  fi
  # El job de las voces corre en Linux: solo cuentan los pasos del Mac, y
  # cualquier paso que haya fallado.
  PASOS=$(gh api "$R/runs/$ID/jobs" --jq '[.jobs[] | (.name | contains("TestFlight")) as $mac | .steps[]? | select($mac or .conclusion=="failure")] | length')
  if [ "$PASOS" != 0 ]; then
    echo "ALTO: el build de iOS falló (run $ID, $C) en: $(gh api "$R/runs/$ID/jobs" --jq '[.jobs[].steps[] | select(.conclusion=="failure") | .name] | join(", ")')"; exit 1
  fi
  echo "iOS: GitHub no dio un Mac libre (intento $intento); se relanza."
  gh api -X POST "$R/runs/$ID/rerun" >/dev/null || { echo "ALTO: no se pudo relanzar el run $ID."; exit 1; }
  pausa 60
done
echo "ALTO: seis intentos sin un Mac libre en GitHub; el build de iOS no ha salido."; exit 1
