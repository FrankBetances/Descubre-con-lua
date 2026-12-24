# Plan · Celebrar cada acierto y animar a repetir

Orden O-20261224-1. Aprobado por Frank el 24/12/2026: «El trabajo se va a ejecutar en modo orquestador, opus al mando sonnet trabaja». Opus dirige y revisa; Sonnet ejecuta, una tarea cada vez.

## Lo que hay hoy, comprobado en el código

1. EMPEZAR (Inicio, En casa, Hoy; y Modo Aula, Hoy). Las preguntas dicen «Que toque la lámina que responde», pero la lámina no responde al toque: `LaminaPalabra` solo pinta (`lib/core/brand/imaxe_escena.dart`). No hay celebración por acierto, solo la del final de la lección.
2. La sesión de 5 minutos (Inicio, En casa, Hoy). Las tres imágenes se tocan. Al acertar cambia el borde a verde y sale un texto pequeño. Al fallar, el borde y el texto se ponen naranjas. En el juego de reconocer la palabra, el fallo sale en rojo y las opciones son texto sin imagen. El botón de seguir no se abre hasta acertar. La felicitación llega después de guardar la valoración.
3. Los juegos de escucha (Inicio, En casa, Explorar). Se tocan dos dibujos. Al acertar sale un cuadro verde; al fallar, la app da la respuesta. No tienen final.

Hay 2412 preguntas de tocar en las 200 escenas de 0 a 6 años. Todas sus opciones tienen lámina y sus 1352 respuestas distintas tienen ya la voz inglesa grabada.

## Cómo va a ser

**Al acertar.** La imagen tocada crece y salta, sale confeti a su alrededor y Lúa salta. Se oye la palabra en inglés con su grabación de siempre. Dura un segundo y medio y no tapa la imagen ni la pregunta.

**Al no acertar.** Nada en rojo, ni aspas, ni sonido, ni la palabra «fallo». La imagen se mece y Lúa anima: «¡Casi! Vamos a escucharla otra vez». La pregunta queda para repetirla. Al segundo intento, la imagen buena late con suavidad para que el niño la encuentre. Quien acierta después de probar recibe la misma celebración que quien acierta a la primera.

**Nunca se bloquea.** Se puede seguir sin haber acertado, y no resta puntos ni racha.

**Al terminar.** Lúa felicita por todos los aciertos: las imágenes encontradas aparecen juntas, con el STEAM de la semana y el gesto del día para hacer entre los dos. No se enseñan los intentos ni un «8 de 10». Si no hubo aciertos, se celebra haber jugado juntos y se propone repetir. También sale si se acaba el tiempo.

**Nada nuevo se guarda.** Los aciertos viven en la pantalla y se olvidan al cerrarla. La política de privacidad no cambia.

**Para todos los niños.** La celebración se ve, no depende del sonido. Con el movimiento reducido del móvil no hay confeti ni saltos: queda el color, la cara de Lúa y el texto. El lector de pantalla lo dice.

## Qué se cambia, en orden

1. Una sola pieza común, `lib/core/widgets/toca_e_celebra.dart`: recibe las opciones y la respuesta, y hace el acierto, el ánimo, la ayuda y el final. Reutiliza `Confeti`, `SaltoLua` y `CelebracionXuntos`, que Frank ya aprobó.
2. Los textos de ánimo y de felicitación, en gallego y castellano, en `assets/content/premios/animos.json`. Varios y rotando, para que no se repita siempre el mismo.
3. EMPEZAR, en casa y en el aula, en las cinco edades: las láminas pasan a responder.
4. La sesión de 5 minutos: las preguntas de la escena y el juego de reconocer la palabra, que gana sus tres imágenes. La felicitación pasa a salir antes de la valoración.
5. Los juegos de escucha: celebración, ánimo sin dar la respuesta al primer intento y final tras una ronda de seis.
6. Pruebas que tocan de verdad: la buena, la mala dos veces y luego la buena, seguir sin acertar, y el final. En las cinco edades, en casa y en el aula, en gallego y castellano, con letra grande y con movimiento reducido.
7. Un freno, `tools/check_celebracion.py`: falla si una pregunta de tocar se pinta sin la pieza común o si vuelve el rojo o un recuento de fallos.
8. Captura de la app para Frank y, con su visto bueno, los builds.

## Lo que queda igual

- La prueba de nivel: la marca la persona adulta y no pide elegir imagen. Celebrar ahí empujaría la respuesta.
- El juego del gato y las preguntas abiertas de Lúa: cualquier respuesta vale y ya tienen su celebración al final.
- El reto de tres opciones de `semantic_three_choice_challenge.dart`: hoy no se abre desde ninguna pantalla.

## Riesgos

- La sesión dura cinco minutos: cada celebración cabe en el tiempo que ya tiene la pregunta.
- Demasiada fiesta distrae de la palabra: por eso el acierto es breve y lo grande se guarda para el final.
- No hacen falta voces nuevas, así que el peso de Android no debería subir. Lo medirá el CI.

## Un punto que decide Frank

El README y las reglas dicen que el niño no usa la pantalla, y la app ya dice «deja que el niño toque la imagen». Propuesta: el niño toca con la persona adulta al lado, que lleva el móvil, y se corrige esa frase en el README.
