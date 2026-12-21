# Pendientes de Frank, uno por uno

Orden de Frank del 20/12/2026: se trabaja de arriba abajo, una tarea cada vez. Una tarea solo sale de esta lista cuando Frank la ve en la app. No se lanza ningún build hasta que la lista llegue a cero. Cada tarea dice dónde está ya el trabajo hecho, para rescatarlo y no tirarlo.

## Pendientes

7. Todo nuevo y original, nada repetido. Hecho en las escenas; falta en el resto del contenido, ver abajo.
8. Actividades escalonadas con preguntas, como en 0 a 2.
   Trabajo ya hecho: 84f6a602d (seis pasos escalonados de Lúa).
9. La sesión diaria con Lúa dura de verdad 5 minutos.
   Trabajo ya hecho: 97c89e5f4, 2802aaafe y 82640969c.
10. El paso de los meses, el círculo que gira, con la escena dentro de la rueda y con animación, como en 0 a 2.
    Trabajo ya hecho: 4518c5db7 y 84f6a602d.
11. Las preguntas integradas en las actividades con Lúa, no en una tarjeta aparte, sin trocear.
    Trabajo ya hecho: 84f6a602d.
12. El botón del juego del gato abre en 2 a 6 años las escenas y sus preguntas, como en 0 a 2.
    Trabajo ya hecho: 149ee05dd.
13. EMPEZAR unido a la escena.
    Trabajo ya hecho: 3104eb9fe.
14. En 5 a 6 años y en todas las edades se nota el cambio: preguntas y conexiones como en 0 a 2.
    Trabajo ya hecho: 4518c5db7.
15. Generar las voces y arreglar lo que haga falta.
    Trabajo ya hecho: 0be95b068, df443c2be, 7593e6056 y los commits de voz del workflow.
16. Reciclar lo que ya hay, no rehacer.
17. El AAB de Android por debajo de 500 MB en el módulo base.
    Trabajo ya hecho: 394f4b587 y d583adf22.
18. Build de Android y de iOS con todos los cambios, solo al final.
19. Subir a main, solo al final.

## Reglas de trabajo

- Nunca un build sabiendo que hay un error; terminar todo antes de enviar.
- Barreras para que los fallos no vuelvan a ocurrir, y las soluciones fijadas en memoria.
- Cada dos minutos, en pantalla, la orden y su ejecución.
- Nada se envía a ningún sitio hasta que estén todos los cambios.
- Una tarea cada vez, avisando al terminar, con la lista una menos hasta cero, sin parar y sin pedir permiso de lo ya ordenado.
- Solo se hace lo que Frank ve.
- Las 48 horas sin cambios no pueden volver a ocurrir nunca.

## Hechas en el código, para ver en el build final

Frank (20/12/2026): no hay builds hasta que la lista llegue a cero; estas se ven en la app en ese build. Ninguna está vista todavía en la app.

1. Las palabras de cada edad, todas dentro (20/12/2026, O-20261220-2 corregida por O-20261220-3). La primera versión dejó fuera 3417 palabras por decisión de Claude Code (F-20261220-2); ya han vuelto todas a las listas TPR, cada una en su edad: la de su id, subida a 4 a 5 si es de nivel A2, a 3 a 4 si es una frase nacida en 0 a 2 o 2 a 3, o a la semana de la escena que la nombra. Quedan 4216 palabras: 0 a 2, 687; 2 a 3, 624; 3 a 4, 927; 4 a 5, 1017; 5 a 6, 961. Cada una lleva su acción TPR y su lámina: las 786 que estaban sin imagen tienen desde O-20261220-4 una lámina que dibuja el gesto de su acción TPR con lo que nombra (tools/laminas_gesto.py), comprobado con tools/check_laminas.py y tools/check_laminas_leccion.py. Comprobado con tools/curriculo/devolver_archivadas.py --check, tools/check_curriculo.py --listas, tools/check_escenas.py, tools/reordenar_tpr_inplace.py --check, tools/planificador_5_palabras.py --check, tools/check_contos_palabras.py, tools/gen_leccions.py --check, tools/check_unidades.py --estricto, tools/check_microcuentos.py --estricto, tools/check_laminas_leccion.py --tope-tpr y tools/generadores_al_dia.sh. Falta: las voces de las palabras devueltas (tarea 15) y pasar los tests de Dart, que he ajustado y no he ejecutado porque compilan y no tengo permiso.
2. Las palabras más importantes se repiten más (tools/curriculo/niveles_por_importancia.py). En 2 a 6, la mitad más importante de cada edad y las palabras de la escena de cada semana son prioritarias (de 30 a 40 exposiciones) y la otra mitad frecuente (de 20 a 29); en cada semana van primero las cuatro oficiales y la escena. En 0 a 2 las devueltas entran como frecuentes. Comprobado con tools/curriculo/niveles_por_importancia.py --check y tools/reordenar_tpr_inplace.py --check. Falta: los tests de Dart del motor, que no he ejecutado.
3. Entran todas las palabras y los padres deciden cuáles son las más importantes, y esas se repiten (O-20261218-1). En Academy, Resultados de cada niño, la tarjeta «Todas las palabras de esta semana» enseña las de su semana TPR, entre 20 y 30, cada una con su lámina, su significado y una estrella, y cuenta cuántas ha elegido la familia. La estrella guarda la palabra elegida en criancas.json (el mismo campo de antes, sin fecha ni hora). El motor pasa la elegida a prioritaria aunque no sea de la escena, y la sesión de casa la repite de 30 a 40 veces; las demás siguen entrando con la escena de su semana y en el aula, donde el plan del día reparte todas las de la semana. Código: lib/features/criancas/resultados_crianza_screen.dart, sobre el trabajo de 302a9fdff. Test que toca la estrella y comprueba la tarjeta, el contador y el motor: test/features/rutinas/eleccion_familia_test.dart. dart analyze sin avisos y tools/check_toques_probados.py OK. Falta: ejecutar el test, que no he ejecutado porque compila y no tengo permiso.
4. Motor de repetición con el número correcto de repeticiones, de 20 a 40 exposiciones (O-20261215-1). El motor de c9da26a41 (lib/core/curriculum/tpr_importance_repetition_engine.dart) ya repite las prioritarias de 30 a 40 veces en al menos 8 sesiones, las frecuentes de 20 a 29 en al menos 6 y las de apoyo hasta 12, y guarda cada sesión de casa al valorarla. Lo que faltaba es que se viera: en Academy, Resultados de cada niño, cada palabra de la tarjeta «Todas las palabras de esta semana» dice ahora cuántas veces lleva y su meta (Lleva 7 de 30 a 40 veces; Lleva 7 de 20 a 29 veces; Apoyo con la escena: 7 de hasta 12 veces; Dominada: 32 veces, vuelve una vez al mes), con las cifras del motor, y al marcarla con la estrella pasa a la meta de 30 a 40. Tests: test/features/rutinas/eleccion_familia_test.dart y la simulación de 200 sesiones de test/features/rutinas/tpr_importance_and_simulation_test.dart. dart analyze sin avisos. Falta: ejecutar los tests, que no he ejecutado porque compilan y no tengo permiso.
5. Conexiones significativas obligatorias, más preguntas y más repeticiones, sobre las escenas de aa3ad0eb5, d0b0a9507, 8ca02c61c, ff3198010, 98fe2cd70 y 4acec010b. En las 200 escenas, cada palabra del centro y de los satélites está conectada con otra (antes 49 sueltas), y cada una con lámina sale al menos en una pregunta (antes 11 sin ninguna). La pregunta nueva nace de la conexión, por ejemplo Leaf and tree go together. Touch the leaf. Las preguntas pasan de 1925 a 2498. Cada escena llega a 13, el máximo que cabe en los 5 minutos de la sesión, cuyo temporizador cierra a los 300 s. Además, las 191 preguntas que decían Touch the con un verbo o un adjetivo se dicen ahora en inglés correcto. Generador: tools/gen_escenas.py (reforzar y MAX_CADENA) y tools/escenas/corregir_toca.py. Gate: tools/check_escenas.py exige las conexiones, una pregunta por palabra y no más de 13. Comprobado con tools/check_escenas.py, tools/gen_escenas.py --check, tools/check_capas_semana.py y tools/generadores_al_dia.sh. Falta: las voces de las preguntas nuevas (tarea 15).
6. Aprendizaje significativo y asociativo, sobre las escenas de tools/escenas/. En las 200 escenas, un sustantivo está conectado con un verbo (lo que hace o lo que se hace con él) y con un adjetivo (cómo es); antes faltaba en 138 escenas. Cada asociación lleva una frase inglesa escrita a mano y una pregunta de tocar, por ejemplo The snail can crawl. Touch crawl. o A slimy snail. Touch slimy. Las palabras salen de la escena o de la lista de su semana, con lámina. Los tiempos verbales siguen la gramática de Cambridge por edad: 3 a 4 años, presente continuo en las 40 escenas (The leaf is falling.); 4 a 5, pasado (The paper boat floated on the water.); 5 a 6, pasado y futuro (Last week a rocket landed. Tomorrow a new rocket will blast off.). Antes faltaba en 79 escenas. Si no cabe en las 13 preguntas de la sesión, la asociación va en la misma pregunta que otra. Además, cada palabra de la escena sale en alguna pregunta. Contenido: tools/escenas/asociar.py; generador: tools/gen_escenas.py (asociar); gate: tools/check_escenas.py exige el sustantivo con verbo, el sustantivo con adjetivo y el tiempo de cada edad. Comprobado con tools/check_escenas.py, tools/regenerar_todo.sh dos veces y tools/generadores_al_dia.sh. Falta: las voces de las frases nuevas (tarea 15).
7. Escenas sin nada repetido. En las 200 escenas ninguna pregunta ni paso del diálogo de Lúa se dice igual en dos escenas: antes se repetían 46 preguntas y 20 pasos del diálogo. Además, «New word! What do we say?», que salía 134 veces y el niño no podía contestar, es ahora una pregunta sacada de la conexión de la palabra, por ejemplo What do we do with the chair? o What colour is the square? Los significados de significados.json salen ahora de las escenas construidas, así que cubren también las preguntas generadas. Generador: tools/gen_escenas.py. Gate: tools/check_escenas.py. Falta: las frases repetidas entre semanas en el resto del contenido, contadas por unidad o fichero: 238 en las asambleas de segundo ciclo y 94 en las de primer ciclo, casi todas instrucciones de rutina para la docente; 171 en el banco de láminas frente a registro; 130 en gramatica frente a leccions; 95 en curriculo; 88 en biblioteca; 81 en registro; 45 en las lecciones de 0 a 2 y 8 en unidades_mes. Faltan también las voces (tarea 15).
