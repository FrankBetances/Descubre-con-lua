#!/usr/bin/env bash
# F-20261126-12: comprueba en segundos que todo lo generado está al día con
# sus fuentes. Lo usan el hook pre-push (tools/git-hooks/pre-push) y el
# primer paso del CI, para que un desfase salga en un minuto y no al final.
# F-20261130-1: también los gates de prompts, órdenes y fallos, que son de
# segundos y se rompieron al cambiar el prompt vigente sin correrlos todos.
set -uo pipefail
cd "$(dirname "$0")/.."
fallos=0
for c in "tools/curriculo/xestos_das_palabras.py --check" "tools/gen_gramatica.py --check" "tools/gen_acopros_0_2.py --check" \
         "tools/gen_leccions.py --check" "tools/curriculo/contos_de_su_edad.py --check" "tools/curriculo/devolver_archivadas.py --check" "tools/curriculo/integrar_plan_unidades.py --check" "tools/escenas/corregir_toca.py --check" "tools/escenas/biblioteca_propias.py" "tools/escenas/microcuentos_propios.py" "tools/check_nada_repetido.py" "tools/curriculo/niveles_por_importancia.py --check" "tools/gen_hogar.py --check" "tools/gen_actividades.py --check" \
         "tools/gen_reto_irmans.py --check" "tools/gen_escenas_retos.py --check" \
         "tools/gen_laminas_palabras.py --check" "tools/gen_laminas_sentidos.py --check" "tools/gen_laminas_claras.py --check" "tools/vocab_idade.py --check" \
         "tools/curriculo/significados_de_piezas.py --check" "tools/export_voice_corpus.py --check" \
         "tools/xera_ponte_ao_dia.py --check" \
         "tools/check_prompt_unico.py" "tools/check_prompt_vigente.py" \
         "tools/check_ordenes.py" "tools/check_fallos.py" \
         "tools/check_registro_commits.py" "tools/check_ci_timeouts.py" \
         "tools/check_toques_probados.py" \
         "tools/check_palabra_xesto_lamina.py"; do
  if python3 $c >/dev/null 2>&1; then echo "OK    $c"
  else echo "ROJO  $c"; fallos=$((fallos+1)); fi
done
if [[ $fallos -gt 0 ]]; then
  echo "$fallos sin regenerar. Arreglo: bash tools/regenerar_todo.sh"; exit 1
fi
