# Pendientes de Frank, uno por uno

Orden de Frank del 20/12/2026: se trabaja de arriba abajo, una tarea cada vez. Una tarea solo sale de esta lista cuando Frank la ve en la app. No se lanza ningún build hasta que la lista llegue a cero. Cada tarea dice dónde está ya el trabajo hecho, para rescatarlo y no tirarlo.

## Pendientes

1. Vocabulario escalonado según la edad madurativa, con las listas de Oxford y Cambridge, plan pedagógico por edad, sin mezclar edades.
   Trabajo ya hecho: 5bcc607ad (tools/curriculo/curriculo_2_6.py, 160 semanas con fuente), c9da26a41 y 97c89e5f4 (clasificación por edad).
2. Centrarse en las palabras más importantes: las que más se repiten en la vida se repiten más, las demás menos.
   Trabajo ya hecho: c9da26a41 (tools/importancia_tpr.py y tools/tpr_clasificacion.csv).
3. Entran todas las palabras y los padres deciden al final cuáles son las más importantes, y esas se repiten.
   Trabajo ya hecho: 302a9fdff (botón Importante en marcar palabras, motor de repetición).
4. Motor de repetición con el número correcto de repeticiones, de 20 a 40 exposiciones.
   Trabajo ya hecho: c9da26a41 (lib/core/curriculum/tpr_importance_repetition_engine.dart).
5. Conexiones significativas obligatorias: árbol, hojas, colores, y más preguntas y más repeticiones.
   Trabajo ya hecho: aa3ad0eb5, d0b0a9507, 8ca02c61c, ff3198010, 98fe2cd70 (escenas conectadas de las cinco edades) y 4acec010b (escenas recicladas sobre el currículo nuevo).
6. Aprendizaje significativo y asociativo: sustantivos, verbos, adjetivos y tiempos conectados; una escena con muchas palabras se aprovecha entera.
   Trabajo ya hecho: las mismas escenas del punto 5 (tools/escenas/).
7. Todo nuevo y original, nada repetido.
   Trabajo ya hecho: b7b9b0b44 (las 44 escenas que mezclaban edades).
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

## Terminadas

(ninguna todavía: Frank no ha visto ninguna en la app)
