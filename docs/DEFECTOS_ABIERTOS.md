# Defectos abiertos

F-20261217-5: Claude Code subió a main un cambio sabiendo que había 44 escenas
con edades mezcladas. Desde entonces, en cuanto Claude Code mide o ve un defecto
de lo que Frank pidió, lo apunta aquí **antes de hacer nada más**, con una
línea que empieza por «- ». `tools/subir_a_main.sh` no sube nada a main mientras
quede una línea así: primero se arregla, se quita la línea y después se sube.

Abiertos:
- 18/12/2026. Sobran 630 grabaciones (7,4 MB) de contenido que ya no existe; el gate de voz de tools/gates.sh sale rojo. Borrarlas pide el «borra» de Frank (R-BORRAR): python3 tools/prune_voice_assets.py --borrar.

Cerrados:
· 18/12/2026. Las listas de palabras de 2 a 6 años sin plan por edad: rehechas desde Cambridge, Oxford y el documento de Frank (O-20261217-7, tools/check_curriculo.py --listas).
