# Pendientes de Frank, uno por uno

Orden de Frank del 20/12/2026: se trabaja de arriba abajo, una tarea cada vez. Una tarea solo sale de esta lista cuando Frank la ve en la app. No se lanza ningún build hasta que la lista llegue a cero. Cada tarea dice dónde está ya el trabajo hecho, para rescatarlo y no tirarlo.

## Pendientes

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

## Hechas en el código, para ver en el build final

Frank (20/12/2026): no hay builds hasta que la lista llegue a cero; estas se ven en la app en ese build. Ninguna está vista todavía en la app.

1. Solo las palabras de su edad, con las listas oficiales de Cambridge y Oxford por edad (20/12/2026). En 2 a 6 cada semana TPR, escena, diálogo de seis pasos, cuento semanal, lección, unidad del mes y microcuento lleva solo palabras de su edad o de una menor; lo sacado está en tools/curriculo/archivo_palabras_fuera_de_edad.json, sin perder ninguna. Comprobado con tools/check_curriculo.py --listas, tools/gen_escenas.py --check, tools/check_escenas.py, tools/curriculo/contos_de_su_edad.py --check, tools/check_contos_palabras.py, tools/gen_leccions.py --check, tools/check_unidades.py --estricto, tools/check_microcuentos.py --estricto y tools/generadores_al_dia.sh. Falta: las voces de los textos nuevos (tarea 15) y pasar los tests de Dart, que no he ejecutado porque compilan y no tengo permiso.
