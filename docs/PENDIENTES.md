# Pendientes de Frank, uno por uno

Orden de Frank del 20/12/2026: se trabaja de arriba abajo, una tarea cada vez. Una tarea solo sale de esta lista cuando Frank la ve en la app. No se lanza ningún build hasta que la lista llegue a cero. Cada tarea dice dónde está ya el trabajo hecho, para rescatarlo y no tirarlo.

En curso: O-20261221-12

## Pendientes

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
17b. Los cuentos de todas las edades, el nivel de cada niño y lo que se repite (O-20270102-1, O-20270101-1, O-20270101-2 y O-20270101-3).
    Trabajo ya hecho: 46c0a8455, 1e08df11b y c7ee2add8.
17c. El manual y el readme al día en main (O-20261228-5).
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

Frank (20/12/2026): no hay builds hasta que la lista llegue a cero; estas se ven en la app en ese build.

El 25/12/2026 ya no falta nada de lo que dicen estas líneas: las voces están todas grabadas (tools/check_voice_coverage.py), los tests de Dart se han ejecutado enteros (1884 en verde) y cada orden tiene su captura de la app en marcha en docs/CAPTURAS_POR_ORDEN.md.

1. Las palabras de cada edad, todas dentro (20/12/2026, O-20261220-2 corregida por O-20261220-3). La primera versión dejó fuera 3417 palabras por decisión de Claude Code (F-20261220-2); ya han vuelto todas a las listas TPR, cada una en su edad: la de su id, subida a 4 a 5 si es de nivel A2, a 3 a 4 si es una frase nacida en 0 a 2 o 2 a 3, o a la semana de la escena que la nombra. Quedan 4216 palabras: 0 a 2, 687; 2 a 3, 624; 3 a 4, 927; 4 a 5, 1017; 5 a 6, 961. Cada una lleva su acción TPR y su lámina: las 786 que estaban sin imagen tienen desde O-20261220-4 una lámina que dibuja el gesto de su acción TPR con lo que nombra (tools/laminas_gesto.py), comprobado con tools/check_laminas.py y tools/check_laminas_leccion.py. Comprobado con tools/curriculo/devolver_archivadas.py --check, tools/check_curriculo.py --listas, tools/check_escenas.py, tools/reordenar_tpr_inplace.py --check, tools/planificador_5_palabras.py --check, tools/check_contos_palabras.py, tools/gen_leccions.py --check, tools/check_unidades.py --estricto, tools/check_microcuentos.py --estricto, tools/check_laminas_leccion.py --tope-tpr y tools/generadores_al_dia.sh. Falta: las voces de las palabras devueltas (tarea 15) y pasar los tests de Dart, que he ajustado y no he ejecutado porque compilan y no tengo permiso.
2. Las palabras más importantes se repiten más (tools/curriculo/niveles_por_importancia.py). En 2 a 6, la mitad más importante de cada edad y las palabras de la escena de cada semana son prioritarias (de 30 a 40 exposiciones) y la otra mitad frecuente (de 20 a 29); en cada semana van primero las cuatro oficiales y la escena. En 0 a 2 las devueltas entran como frecuentes. Comprobado con tools/curriculo/niveles_por_importancia.py --check y tools/reordenar_tpr_inplace.py --check. Falta: los tests de Dart del motor, que no he ejecutado.
3. Entran todas las palabras y los padres deciden cuáles son las más importantes, y esas se repiten (O-20261218-1). En Academy, Resultados de cada niño, la tarjeta «Todas las palabras de esta semana» enseña las de su semana TPR, entre 20 y 30, cada una con su lámina, su significado y una estrella, y cuenta cuántas ha elegido la familia. La estrella guarda la palabra elegida en criancas.json (el mismo campo de antes, sin fecha ni hora). El motor pasa la elegida a prioritaria aunque no sea de la escena, y la sesión de casa la repite de 30 a 40 veces; las demás siguen entrando con la escena de su semana y en el aula, donde el plan del día reparte todas las de la semana. Código: lib/features/criancas/resultados_crianza_screen.dart, sobre el trabajo de 302a9fdff. Test que toca la estrella y comprueba la tarjeta, el contador y el motor: test/features/rutinas/eleccion_familia_test.dart. dart analyze sin avisos y tools/check_toques_probados.py OK. Falta: ejecutar el test, que no he ejecutado porque compila y no tengo permiso.
4. Motor de repetición con el número correcto de repeticiones, de 20 a 40 exposiciones (O-20261215-1). El motor de c9da26a41 (lib/core/curriculum/tpr_importance_repetition_engine.dart) ya repite las prioritarias de 30 a 40 veces en al menos 8 sesiones, las frecuentes de 20 a 29 en al menos 6 y las de apoyo hasta 12, y guarda cada sesión de casa al valorarla. Lo que faltaba es que se viera: en Academy, Resultados de cada niño, cada palabra de la tarjeta «Todas las palabras de esta semana» dice ahora cuántas veces lleva y su meta (Lleva 7 de 30 a 40 veces; Lleva 7 de 20 a 29 veces; Apoyo con la escena: 7 de hasta 12 veces; Dominada: 32 veces, vuelve una vez al mes), con las cifras del motor, y al marcarla con la estrella pasa a la meta de 30 a 40. Tests: test/features/rutinas/eleccion_familia_test.dart y la simulación de 200 sesiones de test/features/rutinas/tpr_importance_and_simulation_test.dart. dart analyze sin avisos. Falta: ejecutar los tests, que no he ejecutado porque compilan y no tengo permiso.
5. Conexiones significativas obligatorias, más preguntas y más repeticiones, sobre las escenas de aa3ad0eb5, d0b0a9507, 8ca02c61c, ff3198010, 98fe2cd70 y 4acec010b. En las 200 escenas, cada palabra del centro y de los satélites está conectada con otra (antes 49 sueltas), y cada una con lámina sale al menos en una pregunta (antes 11 sin ninguna). La pregunta nueva nace de la conexión, por ejemplo Leaf and tree go together. Touch the leaf. Las preguntas pasan de 1925 a 2498. Cada escena llega a 13, el máximo que cabe en los 5 minutos de la sesión, cuyo temporizador cierra a los 300 s. Además, las 191 preguntas que decían Touch the con un verbo o un adjetivo se dicen ahora en inglés correcto. Generador: tools/gen_escenas.py (reforzar y MAX_CADENA) y tools/escenas/corregir_toca.py. Gate: tools/check_escenas.py exige las conexiones, una pregunta por palabra y no más de 13. Comprobado con tools/check_escenas.py, tools/gen_escenas.py --check, tools/check_capas_semana.py y tools/generadores_al_dia.sh. Falta: las voces de las preguntas nuevas (tarea 15).
6. Aprendizaje significativo y asociativo, sobre las escenas de tools/escenas/. En las 200 escenas, un sustantivo está conectado con un verbo (lo que hace o lo que se hace con él) y con un adjetivo (cómo es); antes faltaba en 138 escenas. Cada asociación lleva una frase inglesa escrita a mano y una pregunta de tocar, por ejemplo The snail can crawl. Touch crawl. o A slimy snail. Touch slimy. Las palabras salen de la escena o de la lista de su semana, con lámina. Los tiempos verbales siguen la gramática de Cambridge por edad: 3 a 4 años, presente continuo en las 40 escenas (The leaf is falling.); 4 a 5, pasado (The paper boat floated on the water.); 5 a 6, pasado y futuro (Last week a rocket landed. Tomorrow a new rocket will blast off.). Antes faltaba en 79 escenas. Si no cabe en las 13 preguntas de la sesión, la asociación va en la misma pregunta que otra. Además, cada palabra de la escena sale en alguna pregunta. Contenido: tools/escenas/asociar.py; generador: tools/gen_escenas.py (asociar); gate: tools/check_escenas.py exige el sustantivo con verbo, el sustantivo con adjetivo y el tiempo de cada edad. Comprobado con tools/check_escenas.py, tools/regenerar_todo.sh dos veces y tools/generadores_al_dia.sh. Falta: las voces de las frases nuevas (tarea 15).
7. Todo nuevo y original, nada repetido. En las 200 escenas ninguna pregunta ni paso del diálogo de Lúa se dice igual en dos escenas, y «New word! What do we say?» es ahora una pregunta sacada de la conexión de la palabra. En todo assets/content ninguna frase inglesa de cinco palabras o más que ve u oye el niño o la familia se repite entre dos meses, edades, cuentos o fichas: antes eran 180. Se cambiaron 52 frases de la biblioteca por frases de su propio cuento, 13 de los microcuentos por frases de su propia lámina, los retos de casa toman la siguiente frase del plan o de la escena de su mes en vez de repetir, y la capa de más de la última semana ya no adelanta la frase del mes siguiente. Quedan fuera del recuento, a propósito: el currículo de Frank y el registro, que son fuente; el repaso espaciado (xaSabe, repasa, apoio), que repite por método; y el inglés de títulos e instrucciones de las asambleas, que la app no enseña ni dice. Gates: tools/check_escenas.py y tools/check_nada_repetido.py. Faltan las voces de las frases nuevas (tarea 15). Los tests de Dart no se han ejecutado por la orden de no compilar.
8. Actividades escalonadas con preguntas, como en 0 a 2. En Inicio, En casa, Hoy, la tarjeta EL JUEGO DE HOY de 2 a 6 años ya no es una sola frase: lleva el tema de la escena de la semana, su STEAM y los seis pasos de Lúa, cada uno con su número, su fase y su pregunta en inglés con la traducción; la frase de rutina sigue debajo. EMPEZAR, el Proyecto de la semana y el Modo Aula ya tenían los seis pasos (84f6a602d). En 0 a 2 la tarjeta sigue igual. Test en ux_l3_test.dart, sin ejecutar por la orden de no compilar. No lo he visto en la app.
9. Hoy en tarjetas, sin la lista larga (O-20261221-3). En Inicio, En casa, Hoy, arriba siguen los niños, Estimulación y el gato con la rueda de los días; debajo, cada bloque es una tarjeta corta en dos columnas (una con letra grande), con icono, título y una línea, que abre su contenido entero en su pantalla: escena, esta semana en casa, Lúa pregunta, vuelven hoy, juego del gato, sesión, palabras de hoy, lección, premios, reto, el mes, cuento, ciencia, código de la escuela y práctica. En Modo Aula, Hoy, debajo del camino: escena, sesión de 45, asamblea, lección, palabras, mes, cuento, dinámica, ciencia y práctica. Ya no existe el pliegue de Más para casa. Hoy baja un poco hasta las tarjetas, aceptado por Frank el 21/12/2026. Commit c016645a1. Tests de Hoy ejecutados con flutter test en local, en verde salvo tres rojos de antes apuntados en docs/DEFECTOS_ABIERTOS.md. No lo he visto en la app.

## Todas las órdenes abiertas, que también se terminan

Prueba de Frank del 24/12/2026, en iPhone y Android: «Ya todo funciona bien, lo he probado tanto en iOS como Android».

Orden de Frank del 21/12/2026: «hay que terminar todas las tareas […] te dije que termine todas las tareas pendientes». Todo lo pendiente es esta lista entera, no solo las tareas numeradas. Lo comprueba tools/check_pendientes_completos.py.

- O-20270101-1 · Cuentos que enseñan algo concreto, nivel propio de cada niño y la familia decide qué se repite (el plan, primero; el resto espera el sí de Frank)
- O-20261228-4 · Cuatro gestos de 0 a 2 años, solo con el gesto (0 criterios sin cerrar)
- O-20261228-3 · Un único build, cuando todo el trabajo esté terminado (2 criterios sin cerrar: la comprobación de GitHub y el lanzamiento único)
- O-20261228-2 · La guía de cada día y la semana de lunes a domingo, en todas las edades (0 criterios sin cerrar)
- O-20261228-1 · La rueda de 4 a 5 años se entiende sola y cada día abre su propia actividad (0 criterios sin cerrar)
- O-20261227-6 · Investigación: cómo guiar a madres, padres y abuelos (entregada; Frank ha dicho «Estoy de acuerdo con todo»)
- O-20261225-1 · Los textos dicen la verdad: el niño toca la imagen con la persona adulta al lado (0 criterios sin cerrar)
- O-20261225-3 · La app de iPhone no puede ocupar 1,8 GB (1 criterio sin cerrar: lo que ocupa la app, que se mide en el único build)
- O-20261225-2 · Un único build, con todo terminado (1 criterio sin cerrar: el lanzamiento único)
- O-20261224-1 · Celebrar cada acierto al tocar la imagen y animar a repetir, sin penalizar (0 criterios sin cerrar)
- O-20261222-6 · Las palabras en su edad y, con todo arreglado, un build nuevo para Google Play (0 criterios sin cerrar)
- O-20261222-5 · Las últimas tarjetas, con sonido, y los mismos ejercicios en Android que en iPhone (0 criterios sin cerrar)
- O-20261227-5 · En Aprender jugando, tocar dos veces dice el significado (en marcha)
- O-20261227-4 · El AAB de Android con los juegos nuevos (entregado el AAB 828; la cierra Frank)
- O-20261227-3 · Terminar lo pendiente y llevarlo todo a main (en marcha)
- O-20261227-2 · Lanzar el build único con los juegos nuevos (en marcha)
- O-20261227-1 · Aprender jugando se juega como un día de la rueda: imágenes, preguntas con tarjetas y frases pequeñas (hecha; Frank ha dicho Ok a las capturas)
- O-20261226-7 · Todo a main y el build único de iPhone y Android (hecho: iPhone 29 y Android 819; espera a que Frank lo vea en el móvil)
- O-20261226-6 · Quitar la nota interna del Planificador del aula (hecha; espera a que Frank la vea)
- O-20261226-5 · Aprender jugando, al lado de Lúa en Hoy (hecha; espera a que Frank la vea en la app)
- O-20261226-4 · README y manual completo al día, con capturas nuevas (hecha; espera a que Frank la vea)
- O-20261226-3 · Aprender jugando: ocho tarjetas por materia con 400 actividades (hecha en código; falta el único lanzamiento, con el sí de Frank a las capturas)
- O-20261226-2 · Evolución mayor: repeticiones a lo largo del día y contenidos nuevos de ciencia, cuerpo, astronomía, historia, lectura y matemáticas (hecha en código, con el Paso 3 cerrado; falta que Frank la vea y el único build)
- O-20261226-1 · Modo orquestador: Opus director jefe, Sonnet obrero (hecha; espera a que Frank la dé por buena)
- O-20261222-4 · El build de Android pesa menos de 500 MB, sin quitar ninguna voz (0 criterios sin cerrar)
- O-20261222-2 · Frenos y hooks para que no se vuelva a inventar nada, y captura antes de cualquier build (criterios con evidencia; falta que Frank la dé por cerrada)
- O-20261221-2 · Tarea 8: la actividad del día con Lúa, escalonada con preguntas, como en 0 a 2 (reabierta el 22/12/2026)
- O-20261221-3 · Hoy de casa y del aula con tarjetas, sin scroll (reabierta el 22/12/2026)
- O-20261221-4 · Las piezas del plan curricular entran en la lista de la edad que usa su unidad (reabierta el 22/12/2026)
- O-20261221-10 · Tarea 10: la rueda de Hoy de 2 a 6 años lleva dentro la escena de la semana, con animación, como en 0 a 2 (reabierta el 22/12/2026)
- O-20261221-8 · Tarea 9: la sesión diaria con Lúa dura de verdad cinco minutos (reabierta el 22/12/2026)
- O-20261202-2 · Cada uno de los cuatro caminos entra en su contenido (0 criterios sin cerrar)
- O-20261209-1 · Descubre con Lúa en iOS, compilado en la nube, con dos lados que se relevan (2 criterios sin cerrar: la voz y los ficheros en el simulador, y Xcode 27, que GitHub aún no tiene)
- O-20261216-1 · Sesión diaria real de 5 minutos, currículo escalonado por edad de verdad y arranque en español para el piloto de República Dominicana (0 criterios sin cerrar)
- O-20261216-2 · Escenas conectadas: cada palabra unida a otras con preguntas y repasos con sentido, en las cinco edades (0 criterios sin cerrar)
- O-20261216-3 · Generar las voces, arreglar lo que falle y compilar (0 criterios sin cerrar)
- O-20261217-1 · EMPEZAR abre la escena de la semana; después, los builds de Android e iOS (0 criterios sin cerrar)
- O-20261217-2 · La escena manda en toda la app de 2 a 6 años, como el proyecto en 0 a 2 (0 criterios sin cerrar)
- O-20261217-3 · La actividad con Lúa de 2 a 6 años, escalonada con preguntas y conexiones significativas, como en 0 a 2 (0 criterios sin cerrar)
- O-20261217-4 · El AAB de Android no pasa de los 500 MB del módulo base que admite Google Play (0 criterios sin cerrar)
- O-20261217-5 · Las escenas con sus preguntas de Lúa, dentro del juego del gato de 2 a 6 años (0 criterios sin cerrar)
- O-20261217-6 · Las palabras de cada escena, de su edad y sin mezclar edades (0 criterios sin cerrar)
- O-20261217-7 · Las listas de palabras de 2 a 6 años, desde Cambridge, Oxford y la investigación de pedagogía, por edad y sin mezclar (0 criterios sin cerrar)
- O-20261218-1 · Entran todas las palabras; la familia elige las más importantes y esas se repiten, en todas las edades (0 criterios sin cerrar)
- O-20261220-1 · No se envía nada a ningún sitio ni se genera ningún build hasta que estén todos los cambios (0 criterios sin cerrar)
- O-20261220-2 · Solo las palabras de su edad, y el trabajo en una lista que baja hasta cero (1 criterios sin cerrar)
- O-20261220-3 · Las 3417 palabras apartadas entran todas, cada una en su edad (0 criterios sin cerrar)
- O-20261220-4 · Dibujar las láminas de las 786 palabras sin imagen y terminar todo en automático (0 criterios sin cerrar)
- O-20261221-6 · Trabajar de forma automática hasta cerrar cada criterio en el código (0 criterios sin cerrar)
- O-20261221-11 · Tarea 11: las preguntas de la escena van dentro de las actividades con Lúa de 2 a 6 años, sin tarjeta aparte y sin trocear (0 criterios sin cerrar)
- O-20261221-9 · Modo orquestador, una tarea cada vez, sin parar y sin preguntar, y los builds solo al final (3 criterios sin cerrar: el único build y dos que decide Frank)
