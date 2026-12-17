# Defectos abiertos

F-20261217-5: Claude Code subió a main un cambio sabiendo que había 44 escenas
con edades mezcladas. Desde entonces, en cuanto Claude Code mide o ve un defecto
de lo que Frank pidió, lo apunta aquí **antes de hacer nada más**, con una
línea que empieza por «- ». `tools/subir_a_main.sh` no sube nada a main mientras
quede una línea así: primero se arregla, se quita la línea y después se sube.

Abiertos:
- Las listas de palabras de cada semana (assets/content/tpr/curso_2_3 a curso_5_6) no siguen un plan por edad: palabras sueltas sin tema (5-6, junio: seabed, referee, cone, zebra, tulip) y en 4-5 casi solo frases hechas. Hay que rehacerlas semana a semana desde Cambridge Pre A1 Starters y referencias/base/curriculo-vocabulario-infantil-2-6.txt, y luego las escenas sobre ellas. Pendiente de que Frank diga por qué edad se empieza.
