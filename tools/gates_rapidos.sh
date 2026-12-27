#!/usr/bin/env bash
# F-20261227-3: los mismos controles que corre GitHub, varios a la vez y en
# un par de minutos. La lista NO se escribe a mano: sale de tools/gates.sh y de
# tools/generadores_al_dia.sh, que es lo que corre el CI, así que no se puede
# quedar corta. El volumen de las voces solo se mide en las que main no tiene ya
# medidas; GitHub mide las 40.000. No sustituye a flutter analyze ni a flutter test.
#
#   bash tools/gates_rapidos.sh            # todos; sale con error si uno falla
#   bash tools/gates_rapidos.sh --lista    # solo enseña la lista
set -uo pipefail
cd "$(dirname "$0")/.."
# Un clon nuevo nace sin el freno que mira cada envío; se engancha aquí.
[[ -n "${CI:-}" ]] || git config core.hooksPath tools/git-hooks
lista() {
  { sed -e ':a' -e '/\\$/{N;s/\\\n//;ba' -e '}' tools/gates.sh \
      | sed -nE 's/^ *run_gate "[^"]*" +(python3 .*)$/\1/p'
    grep -oE '"tools/[^"]+\.py[^"]*"' tools/generadores_al_dia.sh | tr -d '"' | sed 's/^/python3 /'
  } | tr -s ' ' | sort -u | sed 's/check_voice_levels.py$/& --novas/'
}
esperados=$(grep -cE '^ *run_gate "[^"]*" *(\\|python3)' tools/gates.sh)
[[ $(lista | wc -l) -ge $((esperados * 9 / 10)) ]] || { echo "ALTO: la lista no sale entera de tools/gates.sh"; exit 1; }
[[ "${1:-}" == --lista ]] && { lista; exit 0; }
D=$(mktemp -d); export D
uno() {
  local n; n=$(tr -c 'a-zA-Z0-9_\n' '_' <<<"$1")
  if bash -c "$1" >"$D/$n" 2>&1; then echo "OK    $1"; else echo "ROJO  $1"; tail -5 "$D/$n"; fi
}
export -f uno
lista | xargs -d '\n' -P "${HILOS:-3}" -I{} bash -c 'uno "$1"' _ {} >"$D/resumen"
grep -v '^OK' "$D/resumen"
echo "$(grep -c '^OK' "$D/resumen") en verde de $(lista | wc -l)"
! grep -q '^ROJO' "$D/resumen"
