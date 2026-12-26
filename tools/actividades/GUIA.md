# Guía para escribir las 400 actividades

Modelo de tono y profundidad: docs/PASO_1_EJEMPLOS.json, aprobado por Frank. Mes modelo: tools/actividades/curso_0_2/9.json. Plan: docs/PLAN_400_ACTIVIDADES.md. Las tres de tools/actividades/aprobadas.json ya las aprobó Frank: van en su curso y mes tal cual, sin cambiarles una letra.

## Formato de tools/actividades/<curso>/<mes>.json

Lista de ocho objetos. Cada texto es [gallego, castellano, inglés].

    {"slug": "a_roda", "area": "historia_universal", "semana": 2,
     "franja": "manana", "modalidad": "accion_tpr", "segundos": 75,
     "palabras": ["Wheel", "Again"],
     "titulo": [gl, es, en],
     "materiales": [[gl, es, en], ...],
     "seguridad": [gl, es, en],
     "guion": [gl, es, en],
     "accion": [gl, es, en],
     "porque": [gl, es, en],
     "var": {"franja": "tarde", "modalidad": "observacion_entorno", "t": [gl, es, en]}}

- franja: manana, comida, tarde o bano_noche (libre es la sesión entera y no lleva actividad). modalidad: escucha_cuento, accion_tpr, observacion_entorno o mini_reto. Reparte las cuatro modalidades y las franjas dentro del mes; en cada mes, al menos cuatro franjas distintas entre las actividades y sus variaciones.
- palabras: de 1 a 3, escritas igual que en la lista inglesa de SU semana, y que de verdad salgan en la actividad.
- edad_meses solo en curso_0_2: [min, max]. Reparte entre 0 a 12 y 12 a 24 meses, y ajusta lo que hace a esa edad: un bebé de 4 meses mira, escucha y agarra; no contesta ni construye.

## Cómo se escribe

- Alegre, concreto y corto. La emoción es el asombro compartido, nunca el miedo, la prisa ni el fallo.
- guion: lo que la persona adulta le dice al niño, tal cual, en 2 a 4 frases habladas. Sin tecnicismos. Termina con una pregunta abierta o una invitación. En 0 a 2, frases muy cortas.
- accion: qué mira, toca, hace o cuenta, en orden y con detalle. Ningún «experimenta» ni «explora» sin decir qué.
- porque: EXACTAMENTE dos frases (dos puntos finales, sin abreviaturas con punto), ciertas y claras. Si no estás seguro de un hecho, elige otro que sí sea seguro. En historia, sin fechas cerradas dudosas: «hace muchísimo tiempo». Las de Altamira y las del primer fuego están discutidas.
- var: el mismo concepto unas horas después, en OTRA franja y con OTRA modalidad, sin ningún material preparado.
- seguridad: un aviso útil y propio de esa actividad, no una fórmula repetida.
- Cada actividad se une al STEAM de su mes cuando es natural; no lo fuerces con una frase pegada.
- El inglés es británico y natural (torch, Mum, colour, nappy). El gallego es normativo y vivo, pensado en gallego: neno, nena, xoguete, amodiño, lúa, fiestra, carriño. Nada de castellanismos ni lusismos (nada de «criança», «janela», «ventana», «juguete»). Ninguna lengua es traducción palabra por palabra de otra.
- Juegos de sonidos: cada lengua usa sus propias palabras. Comprueba que riman o empiezan igual de verdad en esa lengua, por sonido y no por letra.
- Persona adulta en segunda persona de singular («di», «ponle»); el niño en tercera, con formas que sirvan para niño y niña cuando se pueda.

## Lo que no puede salir

- Pedir que repita, que traduzca o que diga cómo se dice algo; corregir («no se dice así»).
- Dejar al niño solo con la pantalla.
- Emoji, «criatura», «crianza», vocabulario clínico (terapia, trastorno, diagnóstico, logopedia).
- Llama, objetos calientes, punzantes o tóxicos en cualquier edad; mirar al Sol; imanes sueltos pequeños.
- Menos de 3 años: nada que quepa por un cilindro de 3,2 cm de ancho y 5,7 de fondo, ni globos, cordeles largos, bolsas de plástico, pilas sueltas, miel, frutos secos, uvas, alubias, lentejas, monedas, canicas, botones ni castañas al alcance. Objetos de más de 6 cm. Siempre agua con poca altura y la mano de la persona adulta cerca.
- Harina y masa crudas: nunca antes de los 3 años; después, sin llevarlas a la boca y con lavado de manos. Hielo: nunca con sal y nunca suelto en la boca. Comida: que ya la haya probado antes en casa.
- De 3 a 4 años: tampoco globos ni alimentos de riesgo (uvas enteras, frutos secos, salchicha en rodajas, palomitas, caramelos duros).
- Escritura en curso_0_2 y curso_2_3: movimiento, huella y garabato. Ni letras ni números que escribir.
- Que lengua, matemáticas o escritura parezcan un examen.

## Comprobar

    python3 tools/gen_actividades.py --datos <curso> <mes>
    python3 tools/gen_actividades.py --mes <curso> <mes>
    python3 tools/gen_actividades.py && python3 tools/check_actividades.py --parcial
    python3 tools/check_sin_repetir.py; python3 tools/check_lexico_galicia.py; python3 tools/check_neno_toca.py; python3 tools/check_finalidade.py; python3 tools/check_nada_repetido.py
