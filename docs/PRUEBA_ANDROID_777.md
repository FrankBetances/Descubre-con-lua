# El build 777 abierto en un Android (23/12/2026, O-20261222-5)

Android 14 oficial, emulado. El AAB que se subió a Google Play, montado con bundletool como lo monta la tienda (base, lengua, pantalla y paquete de voz).

Voces en Opus de tools/voces_android.py:
- Descodificador de Android (MediaCodec): 400 de 400 con sonido, entre ellas 150 de las tarjetas finales y las 40 más cortas.
- Reproductor de la app (MediaPlayer con openFd): 80 de 80 a velocidad normal y 80 de 80 a 0,7.
- Dentro del paquete, las 31968 inglesas y las 49919 gallegas y castellanas van sin comprimir, como necesita openFd.

EMPEZAR de 5 a 6 años, miércoles 23/12, tocando la voz de cada tarjeta y mirando si Android abre y reproduce el sonido. La primera tarjeta (la escena) no lleva voz:

1. Escucha y repite con gesto: Celebration · suena
2. Escucha y repite con gesto: Countdown to midnight · suena
3. Escucha y repite con gesto: Glittering · suena
4. Escucha y repite con gesto: Handwritten · suena
5. Escucha y repite con gesto: Joyous · suena
6. Escucha y repite con gesto: Make a card · suena
7. Pregunta 1 de 13: sin botón de voz
8. Pregunta 2 de 13: sin botón de voz
9. Pregunta 3 de 13: sin botón de voz
10. Pregunta 4 de 13: sin botón de voz
11. Pregunta 5 de 13: sin botón de voz
12. Pregunta 6 de 13: Ring the bell, today we celebrate! Who i · suena
13. Pregunta 7 de 13: At the winter festival, every child carr · suena
14. Pregunta 8 de 13: At the concert we shake a bell and sing. · suena
15. Pregunta 9 de 13: At the party there will be a gift for ea · suena
16. Pregunta 10 de 13: A gift for a friend. Touch the gift. · suena
17. Pregunta 11 de 13: Light the candle carefully. Touch the ca · suena
18. Pregunta 12 de 13: A paper lantern glows. Touch the lantern · suena
19. Pregunta 13 de 13: Ring the bell: ding, dong! Touch the bel · suena
20. Paso 1 de 6 · Lo que ya sabe: Remember winter? It is cold and dark ear · suena
21. Paso 2 de 6 · Una pregunta lleva a otra: We ring the bell, we sing and we dance.  · suena
22. Paso 3 de 6 · Una pregunta lleva a otra: What did we listen to at the festival? · suena
23. Paso 4 de 6 · Una pregunta lleva a otra: The party is ready! What sound do you he · suena
24. Paso 5 de 6 · Qué pasa y por qué: What did we do to celebrate? · suena
25. Paso 6 de 6 · En casa: At home, what gift can you make for your · suena
26. Repasamos en la escena: sin botón de voz

Lo mudo eran las preguntas propias del día, sin grabar (F-20261223-1), y la última tarjeta, sin botón (F-20261222-6). Las dos pasaban también en iOS. Arregladas en el código; falta verlas en el build siguiente.

Límite de la prueba: se comprueba que Android reproduce el fichero; nadie lo ha oído con sus oídos en este emulador.
