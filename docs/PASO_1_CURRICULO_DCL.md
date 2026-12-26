# Paso 1 · Diagnóstico, propuesta y tres ejemplos

Orden O-20261226-2 de docs/ORDENES.md, 26/12/2026. En este paso no cambia nada de `lib/` ni de `assets/`. El Paso 2 empieza con el sí de Frank.

## 1. Diagnóstico del repositorio

### Estructura, modelos y catálogos

- `lib/core/` lleva el motor, la voz, el progreso y el almacén; `lib/data/` los modelos, cargadores, repositorio y validador; `lib/features/` las pantallas.
- Palabras: `lib/data/models/tpr_curriculum_scheduler.dart` y `assets/content/tpr/curso_*/`. Son 4256 huecos en cinco cursos, diez meses y cuatro semanas por mes.
- Escenas: `lib/core/curriculum/escenas.dart` y `assets/content/escenas/`, 40 semanas por curso y 200 en total.
- STEAM: `assets/content/steam/steam_do_mes.json`, con 50 experimentos, y `unidades_steam.json`, con 5 unidades.
- Lectura: `assets/content/lectura/aprender_a_ler.json`, con 3 actividades de conciencia fonológica, 4 categorías, 6 palabras de cubos y 3 pares de sonidos. No están repartidas por edad ni por mes.
- Cuentos: `assets/content/cuentos/` y `assets/content/biblioteca/`.
- Lenguas: `lib/core/localization/localized_string.dart` solo guarda gallego y castellano. El inglés es la lengua que se aprende: `AppLanguage.en` existe para las grabaciones y no es idioma de la pantalla.

### Motor de repetición

- El principal es `lib/core/curriculum/tpr_importance_repetition_engine.dart`. Prioritarias: de 30 a 40 exposiciones en 8 sesiones o más. Frecuentes: de 20 a 29 en 6 o más. De apoyo: hasta 12.
- Los intervalos se cuentan en sesiones, no en días. La sesión dura hasta 300 segundos, con una ampliación de 120. Como mucho, 40 palabras elegidas por la familia a la vez.
- Una palabra recibe 3 o 4 exposiciones, todas dentro de la misma sesión.
- El segundo motor es `lib/core/fsrs_service.dart`, que cuenta en días y es del entrenador de la persona adulta.
- El progreso del niño está en `lib/features/criancas/criancas_store.dart`, fichero `criancas.json`, sin fechas ni horas en la parte de repetición. Ya guarda qué rutinas eligió la familia: baño, comida, coche, vestirse, dormir y parque.
- Ya hay un reparto del día: `lib/features/rutinas/widgets/daily_micro_capsules_planner.dart`, con tres cápsulas de cinco minutos.

**Defecto medido.** Cada una de esas tres cápsulas cuenta como una sesión entera, así que hacer las tres adelanta los intervalos como si hubieran pasado tres días. Simulación de 60 días sobre una copia del motor real:

| Curso | Días hasta dominar una palabra, con una cápsula al día (mediana) | Con las tres cápsulas (mediana) |
|---|---|---|
| 0 a 2 | 22 | 5 |
| 2 a 3 | 22 | 8 |
| 5 a 6 | 22 | 8 |

Además entran palabras nuevas en cada cápsula, aunque la pantalla dice que son las mismas en los tres momentos. Está apuntado en docs/DEFECTOS_ABIERTOS.md. Con una sola cápsula al día no ocurre.

### Edades, temas y cobertura

- Cinco cursos: 0 a 2, 2 a 3, 3 a 4, 4 a 5 y 5 a 6. Coinciden uno a uno con los niveles 1 a 5 del encargo.
- STEAM: un experimento por mes y curso, repartidos a partes iguales en cinco fenómenos: materia, sonido, movimiento, luz y lógica.
- Lo que ya se toca dentro de esos experimentos: flotar, sombras, rampas, viento, hielo, patrones, uno a uno, clasificar, y escuchar el corazón en un solo mes.
- Lo que falta como bloque propio: el cuerpo por dentro, la astronomía, la historia universal, las matemáticas ordenadas por edad y la lectura ordenada por edad. Capilaridad y disolución no aparecen en ningún catálogo.

### Validadores

- `tools/gates.sh` reúne todos los controles; hay 138 ficheros de test.
- Currículo y edades: `check_curriculo.py`, `auditoria_niveles.py`, `check_unidades.py`, `check_nada_repetido.py`, `check_capas_semana.py`.
- Lengua: `check_lexico_galicia.py`, `check_sin_repetir.py`, `check_neno_toca.py`, `lib/data/validators/content_validator.dart`.
- Voz, peso y dibujo: `check_voice_coverage.py`, `check_tamano_base.py`, `check_laminas.py`, `check_no_emoji.py`.
- Privacidad: `test/core/criancas_privacidad_test.dart`, `test/core/progreso_privacidad_test.dart` y `test/features/premios_test.dart`.
- No hay ninguno que exija el inglés en los textos de actividades ni que compruebe la seguridad de los materiales por edad. Los dos son nuevos.

## 2. Lo que dicen las fuentes

La lista completa, con enlace y forma de comprobación, está en docs/REFERENCIAS_CURRICULO_DCL.md.

Son 120 fichas: 12 con la página oficial o el artículo abiertos y 108 con el resumen leído. No se dejaron abrir EEF, NAEYC, JPL y las guías de Victoria.

Lo que cambia el diseño:

- **De 20 a 40 exposiciones** es un parámetro de diseño, no un dato demostrado para todos los niños. La cifra más cercana, 36, sale de 27 niños con dificultades del lenguaje (Storkel, 2017). Se mantiene como configurable y no se presenta a las familias como ciencia.
- **De 3 a 5 momentos de 60 a 90 segundos**: no hay ninguna fuente que lo mida. Es razonable por comodidad, y así se dice.
- **Lo que mejor respaldo tiene es repetir en días distintos** (Childers y Tomasello, 2002). Repartir dentro del mismo día no ha demostrado que se retenga mejor (Olsson, 2022, tesis). Por eso el motor cuenta días y usa las franjas para variar el canal.
- **Lectura.** En español pesa la sílaba (Míguez-Álvarez, 2021), y el sonido con su letra rinde más que el sonido solo (Stalega, 2024). El Decreto 150/2022 dice que «a adquisición do código escrito non é un obxectivo que se deba alcanzar nesta etapa»: se juega con sonidos y letras, y no se examina a nadie.
- **Historia.** En los pasajes consultados de los dos decretos no aparece como contenido; sí el tiempo, antes y después, y el patrimonio. Los hitos entran como cuento y reto unidos a esas nociones.
- **Seguridad.** El cilindro de piezas pequeñas mide 31,7 mm de diámetro y hasta 57,1 de fondo (16 CFR 1501.4). La Academia Americana de Pediatría deja los alimentos de riesgo fuera hasta los 4 años o más, y avisa de los globos hasta los 8. El control de materiales usará esos límites, más estrictos que los 3 años del encargo.

## 3. Propuesta · Eje A, las repeticiones durante el día

**Dónde se ve:** Inicio, En casa, Hoy, tarjeta La sesión de 5 minutos. Las tres cápsulas pasan a ser las franjas del día. La rueda de los días, el gato y EMPEZAR no se tocan.

**Regla que arregla el defecto:** un día cuenta una sola vez para los intervalos, se hagan una o cinco franjas. Las franjas suman exposiciones, no días. Las palabras nuevas entran una vez al día.

**Las cuentas:** 8 días distintos por 4 canales al día son 32 exposiciones, dentro de la ventana de 30 a 40 que ya usa el motor. Para las frecuentes, 6 por 4 son 24, dentro de 20 a 29. La cantidad total no sube: se reparte mejor.

| Pieza | Cómo queda |
|---|---|
| Franjas | `manana`, `comida`, `tarde`, `bano_noche`, `libre`. Se proponen a partir de las rutinas que la familia ya eligió. |
| Canales | `escucha_cuento`, `accion_tpr`, `observacion_entorno`, `mini_reto`. Un concepto no repite canal el mismo día. |
| Carga | Hasta 2 micro-retos por franja, configurable de 1 a 3, de 60 a 90 segundos. Las repeticiones de un día no pasan de las que da la sesión entera (300 segundos más 120); si una familia hace los ratos cortos y además la sesión entera, juega más tiempo, pero las repeticiones no suben. |
| Orden | Primero lo que toca repasar; después lo que necesitó ayuda; después lo que está más cerca de consolidarse. |
| Franja saltada | No genera deuda ni aviso. Lo que faltó pasa al día siguiente. |
| Refuerzo | La celebración que ya existe, con una frase que nombra lo que el niño descubrió. |

**Código:** `lib/core/curriculum/planificador_franxas.dart`, nuevo y puro, reparte el plan que ya calcula `buildDailySession`. `rexistrarSesionRepeticion` pasa a cerrar el día una sola vez.

**Lo que se guarda:** en `criancas.json`, el día en que se hizo la última franja, sin hora, y qué franjas y canales van hechos ese día; al cambiar de día se vacía. Obliga a actualizar en el mismo cambio la política de privacidad, el texto de Seguridad de los datos y el test de privacidad.

## 4. Propuesta · Eje B, los contenidos

- Catálogo nuevo: `assets/content/actividades/<area>.json`, con su modelo inmutable. Los catálogos actuales no cambian y ninguna de las 3569 palabras se mueve.
- Texto en tres lenguas: un tipo nuevo, `TextoTrilingue`, que exige gallego, castellano e inglés. `LocalizedString` se queda como está.
- Volumen: 8 áreas por 5 niveles por 10 meses son 400 actividades. Frank añadió el 26/12/2026 escritura y cultura general, y las ocho tarjetas de Aprender jugando (O-20261226-3).
- Cada una lleva los campos del encargo y además `mes`, `semana`, `steam_mes`, `palabras` y `seguridad`. Así cada actividad pertenece al STEAM de su mes y repite palabras que ya son de su edad.
- Cada nivel empieza por lo que el niño ya puede hacer. En el nivel 1, separando de 0 a 12 meses y de 12 a 24, el área de lectura es rima, canto y vocabulario, nunca letras.
- El fuego se cuenta con cuento, luz y sombra en todas las edades, sin llama.
- Control nuevo, `tools/check_actividades.py`: falla si falta un campo o una lengua, si la explicación no tiene dos frases, si una palabra no es de su edad, si la variación repite canal o pide materiales, o si un material no es seguro antes de los 3 años.
- Orden de entrega, decidido por Frank el 26/12/2026: las cinco edades a la vez, 400 actividades y el arreglo del motor en todas. El build, uno solo y al final.

**Peso.** Android lleva 227 MB de 440 y el iPhone 455 de 650. Hoy hay 37344 grabaciones de 13,6 KB de media. Grabar todos los textos en tres lenguas serían unas 3600 más, y más largas que la media. Se propone grabar solo la frase para el niño, `guion_adulto`, en las tres lenguas: 900. Lo demás lo lee la persona adulta.

## 5. Tres ejemplos completos

Están en docs/PASO_1_EJEMPLOS.json, en gallego, castellano e inglés. Las palabras son de la edad, el mes y la semana de cada ejemplo, comprobado contra `assets/content/tpr/`.

| Ejemplo | Edad y momento | STEAM del mes |
|---|---|---|
| La Tierra da la vuelta y llega la noche | 5 a 6, diciembre, por la tarde y al acostarse | El círculo que gira |
| ¡Qué bien que inventaron la rueda! | 2 a 3, octubre, por la mañana y de paseo | El viento empuja el barco |
| Empieza como lentejas | 4 a 5, marzo, en la comida y de camino a casa | El molinillo de viento |

## 6. Lo que decide Frank

1. **Nombre del niño.** El encargo pide no guardar datos personales de menores. Hoy se guardan en el móvil el nombre o apodo, la edad y el curso, por su decisión del 9/11/2026, y no salen de él. Propuesta: dejarlo como está.
2. **El inglés en pantalla.** Propuesta: las actividades tienen el texto entero en las tres lenguas y un botón enseña la versión inglesa. La pantalla sigue en gallego o castellano.
3. **El día sin hora.** Propuesta: guardarlo como dice el punto 3. Sin él, el motor no puede saber que tres franjas son del mismo día.
