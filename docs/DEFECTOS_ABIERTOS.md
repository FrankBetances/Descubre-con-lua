# Defectos abiertos

F-20261217-5: Claude Code subió a main un cambio sabiendo que había 44 escenas
con edades mezcladas. Desde entonces, en cuanto Claude Code mide o ve un defecto
de lo que Frank pidió, lo apunta aquí **antes de hacer nada más**, con una
línea que empieza por «- ». `tools/subir_a_main.sh` no sube nada a main mientras
quede una línea así: primero se arregla, se quita la línea y después se sube.

Abiertos:
- 20/12/2026. El juego del gato de 2 a 6 años (xogo_de_hoxe_screen.dart) sigue enseñando arriba la frase de siempre (momento y rutina) y la escena de Lúa va debajo del temporizador, fuera de la vista.
- 20/12/2026. Las semanas de 2 a 6 años llevan las 4 palabras oficiales delante y detrás 20 o 30 palabras viejas de la semana; la lista sigue desordenada. Decisión de Frank pendiente: las viejas a repaso o borradas.
- 20/12/2026. Frank no ve los cambios en el build 20 de iOS (commit 302a9fdff) y dice que Android está roto; la app no se ha abierto para comprobarlo.
- 20/12/2026. Los cuentos semanales de 2 a 6 años no llevan las palabras de su semana nueva: no se rehicieron con las listas de O-20261217-7, y tools/check_contos_palabras.py ya no comprueba las 20 palabras de la semana.
- 18/12/2026. Sobran 630 grabaciones (7,4 MB) de contenido que ya no existe; el gate de voz de tools/gates.sh sale rojo. Borrarlas pide el «borra» de Frank (R-BORRAR): python3 tools/prune_voice_assets.py --borrar.

Cerrados:
· 21/12/2026. Las preguntas nuevas del diálogo de las escenas decían en gallego y castellano el nombre sin artículo, por ejemplo «¿Qué hay en hierba?». Lo hice yo en la tarea 7. Cerrado el 21/12/2026 en tools/gen_escenas.py con la forma «Mira: hierba. ¿Qué hay ahí?»; comprobado con tools/check_escenas.py y leyendo escenas_curso_2_3.json.
· 18/12/2026. Unidades del mes que citaban palabras que ya no estaban en las listas: cerrado el 20/12/2026, tools/check_unidades.py --estricto da 50 de 50.
· 18/12/2026. Ocho microcuentos de 4 a 6 años con palabras que ya no eran del núcleo: cerrado el 20/12/2026, tools/check_microcuentos.py --estricto da 40 de 40.
· 20/12/2026. 191 preguntas de las escenas decían «Look! Touch the X.» con un verbo o un adjetivo (Touch the sit down, Touch the tall), que no es inglés: corregidas el mismo día según el tipo de palabra (tools/escenas/corregir_toca.py --check, en tools/generadores_al_dia.sh).
· 18/12/2026. Las listas de palabras de 2 a 6 años sin plan por edad: rehechas desde Cambridge, Oxford y el documento de Frank (O-20261217-7, tools/check_curriculo.py --listas).
