# Prompts para Antigravity

Los prompts que Frank pega en Antigravity, guardados aquí para que no se
pierdan y para que el gate compruebe que cada paso que nombran existe en la
tabla de pasos de `docs/PLAN_ANTIGRAVITY.md` (F-20261119-7,
`tools/check_registro_commits.py`).

## P7.6–P7.8 · Trabajo integral: juegos de escucha y palabras orientados al STEAM (19/11/2026)

```text
TRABAJO INTEGRAL DE ANTIGRAVITY · Juegos de escucha y palabras orientados al STEAM
(O-20261119-8, O-20261118-3 y R-STEAM de CLAUDE.md, regla suprema)

Repositorio: FrankBetances/Descubre-con-lua. Rama: antigravity/escoita (sigue desde 8132af6a).
Antes de empezar: git fetch origin && git merge origin/claude/upbeat-fermi-3d0utp (trae las reglas
R-FRANK, el banco de Valeria restaurado, los gates nuevos y los pasos P7.6–P7.8 en la tabla).
Si hay conflicto, PARA y dímelo.
Commit y push SOLO a antigravity/escoita. Nada de merge a main, PR, reset --hard, git add -f,
borrar ficheros ni tools/push_seguro.sh. NO toques lib/, test/ ni .claude/.
Cada commit empieza por su paso (P7.6, P7.7, P7.8) y lleva su fila en el «Registro de commits» de
docs/PLAN_ANTIGRAVITY.md.

REGLA SUPREMA: el eje de toda la app es el pensamiento STEAM aplicado a la estimulación del lenguaje.
Cada palabra, par, progresión, frase, nota, misión y lámina nombra el experimento STEAM de su mes.
Si una palabra no sale del experimento, no entra. De Valeria se copia el MÉTODO (par de un solo
fonema, misión para el adulto, concepto → parte → acción → cualidad), no sus palabras.
Juego educativo: prohibidas «logopedia», «terapia», «trastorno», «clínico», «diagnóstico».
La app tiene ánimo de lucro: nada NC/ND (ni ARASAAC).

P7.6 · Rehacer las 40 piezas de assets/content/escoita/plan_mensual.json
- En la rama de Claude Code el fichero llega con "piezas": [] (pendiente); tu versión de 8132af6a
  es la base. Al mergear, quédate con TUS 40 piezas y corrígelas.
- Cursos curso_2_3, curso_3_4, curso_4_5 y curso_5_6, meses 1 a 10 (1 = septiembre).
- Para cada pieza, abre cursos.<curso>.unidades[mes-1].steam en assets/content/leccions/leccions.json
  y su experimento (mismo id) en assets/content/steam/steam_do_mes.json: materiales, pasos y lo que
  se observa.
- PAR: dos palabras que difieran en EXACTAMENTE un fonema (CMUdict) y al menos una nombre algo del
  experimento. Reglas de edad: 2-3 y 3-4 vocales y oclusivas; 4-5 añade fricativas y /k/–/t/;
  5-6 añade grupos iniciales (sn-, st-, sp-, pl-, tr-) y /l/–/r/ inicial. Prohibido /r/ tras vocal,
  grupos finales y sonoridad final.
- PROGRESIÓN: las CUATRO palabras (concepto, parte, acción, cualidad) son del experimento.
  Ej.: «Hacemos barro» → mud: water, mix, sticky. «Escuchar el corazón» → heart: chest, beat, fast.
- MODELO DEL ADULTO: 3 frases que crecen y hablan del experimento («Mud. Wet mud. We mix the wet mud.»).
- NOTA, MISIÓN DE ACIERTO, MISIÓN DE FALLO y PISTA en gl y es, con el experimento dentro.
- Campos nuevos obligatorios:
  - en la pieza: "steam": {"id": "<id del mes>", "titulo": {"gl": "...", "es": "..."}};
  - en cada palabra (a, b y las 4 fases): "steam": {"gl": "...", "es": "..."}, con qué parte del
    experimento nombra.
- Ninguna pareja ni progresión repetida en las 40. Las piezas que ya nombran el experimento se
  quedan; el resto se rehace. Mínimo a rehacer: 2-3 M02 M05 M06 M08 M10; 3-4 M02 M03 M04 M05 M07
  M08 M09; 4-5 M01 M02 M04 M05 M06 M07 M10; 5-6 M02 M07 M09 M10, más toda progresión que no nombre
  el experimento.
- Amplía tools/check_pares_en.py y tools/banco/cmudict_escoita.txt con las palabras nuevas.

P7.7 · Láminas
- Una por cada palabra nueva de P7.6 que no tenga lámina, con el método de P7.3
  (tools/banco_a_lamina.py, Fluent Emoji Flat MIT, Iconify MIT/Apache/CC0, game-icons),
  clave pal_<palabra>, sin texto. NO borres ni sustituyas láminas existentes.
- Además, las palabras del banco de Valeria que siguen sin lámina en assets/content/escoita/
  valeria_gl.json, valeria_es.json y valeria_en.json (campo "lamina": null). Cuando existan,
  vuelve a correr python3 tools/importar_valeria_escoita.py /tmp/valeria (con
  git clone --depth 1 https://github.com/FrankBetances/valeria /tmp/valeria) y baja
  tools/tope_escoita_sen_lamina.txt al número que dé tools/check_escoita.py.

P7.8 · Control
- docs/escoita-control.md: una fila por pieza con curso, mes, STEAM, par, fonema, progresión,
  láminas, fuente (valeria o nueva), «qué del STEAM nombra cada palabra» y por qué encaja en la edad.
- Hoja de contactos de las láminas nuevas en docs/capturas/hoja_contactos_escoita_2.png, mirada
  una a una.

ANTES DE CADA PUSH, en local y en verde:
python3 tools/check_pares_en.py
python3 tools/check_plan_escoita.py
python3 tools/check_escoita.py
python3 tools/check_licencias.py
python3 tools/check_no_emoji.py
python3 tools/check_laminas.py
python3 tools/check_bundled_assets.py
python3 tools/check_registro_commits.py
python3 tools/check_ordenes.py
python3 tools/export_voice_corpus.py
(los audios los genera el CI; tú solo dejas el corpus al día)

ENTREGA: rama, SHA, cuántas piezas has cambiado y cuáles, la tabla de las 40 con su STEAM, las
láminas nuevas y lo que no hayas podido hacer y por qué. Claude Code lo revisa antes de integrar.
```

## P7.9 · Los 16 pares con una palabra fuera del STEAM (19/11/2026)

```text
P7.9 · REHACER 16 PARES PARA QUE LAS DOS PALABRAS NOMBREN EL STEAM (R-STEAM, regla suprema)
Rama: antigravity/escoita (sigue desde 1853a189). Antes: git fetch origin && git merge
origin/claude/upbeat-fermi-3d0utp (trae el gate nuevo y el paso P7.9). Commit y push SOLO ahí,
con «P7.9:» y su fila en el registro. NO toques lib/, test/ ni .claude/. No borres láminas.

Mi prompt anterior decía «al menos una palabra del experimento»: era un error mío. R-STEAM exige
que CADA palabra nombre el experimento STEAM de su mes. El gate tools/check_plan_escoita.py ya lo
comprueba: falla si una palabra no dice qué parte del experimento nombra o si su "steam" la
describe como contraste ajeno.

Rehaz el par (las dos palabras, o solo la segunda) en estas 16 piezas, con un solo fonema
distinto en CMUdict y las reglas de edad de P7.6:
curso_2_3 meses 1 (boot: basta reescribir su "steam" para que nombre el objeto que se hunde),
2, 3, 4, 5, 6, 7, 9, 10; curso_3_4 meses 1, 4, 6, 7, 8, 10; curso_5_6 mes 10.
Ejemplo de lo que vale: «¿Flota o se hunde?» → boat/boot, con boot = la bota que pesa y se hunde.
Si para una pieza no existe un par de un solo fonema con las DOS palabras del experimento, para
y dímelo con la lista de lo que has probado; no metas una palabra ajena.
Actualiza nota, misiones, pista y modelo si cambia el par; láminas nuevas solo si hacen falta,
y docs/escoita-control.md.
En plan_mensual.json, Claude Code ha marcado esos 16 pares con "par.pendiente" (la lección no los
enseña) y ha añadido "modelo.significado" (gl/es de las tres frases del adulto) y una frase
corregida en curso_2_3 mes 9 y curso_5_6 mes 10. Conserva todo eso: si regeneras con
tools/gen_plan_escoita.py, pásalo antes al script. Al rehacer un par, QUITA su "pendiente"; si
cambias una frase del modelo, cambia también su "significado".
ANTES DEL PUSH, en verde: check_plan_escoita, check_pares_en, check_escoita, check_laminas,
check_bundled_assets, check_licencias, check_no_emoji, check_registro_commits, check_ordenes.
ENTREGA: SHA y la tabla de los 16 pares nuevos con qué parte del experimento nombra cada palabra.
```

## P9 · Estimulación del lenguaje y el pensamiento, voz de Valeria y realidad aumentada (20/11/2026)

```text
TRABAJO INTEGRAL DE ANTIGRAVITY · P9 · Estimulación del lenguaje y el pensamiento, voz de Valeria y realidad aumentada
(órdenes de Frank del 20/11/2026, O-20261120-1; R-STEAM de CLAUDE.md, regla suprema)

Repositorio: FrankBetances/Descubre-con-lua. Rama: antigravity/escoita.
Antes de empezar: git fetch origin && git merge origin/main (trae el PR #63 con las 40 piezas) y
git merge origin/claude/upbeat-fermi-3d0utp (trae los pasos P9.0–P9.8 ya en la tabla). Si hay
conflicto, PARA y dímelo.
Commit y push SOLO a antigravity/escoita. Nada de merge a main, PR, reset duro, git add -f, borrar
ficheros ni tools/push_seguro.sh. NO toques .claude/. En este trabajo SÍ puedes tocar lib/ y test/.
Prohibido borrar, quitar o sustituir pantallas, pasos o contenido que ya existe (R-BORRAR): se añade
y se mejora. El paso de escucha que hoy está dentro de la lección se queda.
Cada commit empieza por su paso (P9.0 … P9.8) y lleva su fila en el «Registro de commits» de
docs/PLAN_ANTIGRAVITY.md. Los pasos P9.0–P9.8 ya están en la tabla de pasos.
Todas las edades a la vez: 2-3, 3-4, 4-5 y 5-6 (10 meses cada una) y 0-2 donde se diga. Nada de pilotos.

REGLA SUPREMA: el eje de toda la app es el pensamiento STEAM aplicado a la estimulación del lenguaje.
Cada palabra, frase, pregunta, imagen y escena nombra el experimento STEAM de su mes
(assets/content/steam/steam_do_mes.json, el id en cursos.<curso>.unidades[mes-1].steam de
assets/content/leccions/leccions.json).
Valeria (github.com/FrankBetances/valeria, commit e2a2a5e8) es la fuente: de ella se copia el MÉTODO
y el código que se indica. Su contenido entra orientado al STEAM del mes.
La app tiene ánimo de lucro: nada NC/ND (ni ARASAAC). Sin emoji del sistema. Contenido en JSON, nunca
escrito en los widgets. Todo en gallego y castellano. No subas capturas de Valeria al repositorio (es
público): compáralas fuera.

P9.0 · Plan y control
- docs/estimulacion-plan.md: qué se copia de Valeria (fichero y función) y dónde entra aquí.

P9.1 · Voz como en Valeria (el inglés hoy suena demasiado rápido)
Fuente: valeria/scripts/generate-voice-assets.py (LENGTH_SCALE = tutor 1.0 · child 1.05 · clinical
1.15 · slow 1.6) y valeria/src/valeriaSemanticExpansion.ts (stepLines: cada frase al niño en «child»
y la MISMA frase entera en «slow»; el adulto en «tutor»).
- tools/voice_corpus.py: añade los estilos «child» (1.05) y «slow» de frase (1.6) con los mismos
  valores. Toda frase inglesa que oye el niño (pares, progresiones, modelo del adulto dicho al niño,
  banco de Valeria, juegos de escucha) se genera en «child» Y en «slow». Las instrucciones para el
  adulto siguen en «tutor». Las palabras sueltas, en «slow» como hoy.
- lib/core/audio/voice_id.dart: VoiceStyle.child y la regla estiloIngles igual que en el corpus
  (si las dos reglas no coinciden, el botón desaparece sin aviso).
- BotonEscuchar: al lado de cada frase inglesa para el niño, un botón «Oír amodo / Oír despacio» que
  reproduce la versión «slow», como speakPhraseSlow de Valeria (valeria/src/valeriaVoice.ts).
- Gate nuevo tools/check_voz_lenta.py en tools/gates.sh: falla si una frase inglesa para el niño no
  tiene su versión «slow» en el corpus.
- No generes los audios: deja voice-corpus.json al día (python3 tools/export_voice_corpus.py); los
  sintetiza el workflow voice-assets.

P9.2 · Pensamiento STEAM en cada pieza (lo que falta y Frank pidió: pensamiento crítico y capacidades
cognitivas)
- En cada una de las 40 piezas de assets/content/escoita/plan_mensual.json, un bloque nuevo
  "pensamiento" con cuatro momentos sobre el MISMO experimento y las MISMAS palabras del par y la
  progresión:
    predice  (antes de probar: «¿Que pasará se…? / ¿Qué pasará si…?»),
    proba    (la acción con los materiales del experimento),
    compara  (las dos cosas del par o de la progresión: cuál, cuál más, en qué se parecen),
    explica  (por qué pasó, con una frase modelo corta para el adulto).
  Cada momento lleva: pregunta en inglés corta para el niño (con voz child + slow), su significado
  gl/es, la guía del adulto en gl/es y qué observar.
- Ejemplo «¿Flota o se hunde?»: predice «Boat or boot: which one sinks?» → proba (meter los dos en
  el agua) → compara «The boat floats. The boot sinks.» → explica «The boot is heavy.».
- Ajusta a la edad: 2-3 y 3-4 eligen entre dos (señalar); 4-5 dicen una palabra o frase de dos;
  5-6 explican con «because».
- 0-2: un momento «mira y nota» por proyecto (assets/content de proyectos ACOPROS), sin preguntas
  abiertas. Si no encaja en lo que hay, PARA y dímelo.
- Amplía tools/check_plan_escoita.py: falla si falta un momento, si una palabra no es del STEAM del
  mes o si la pregunta no usa el par o la progresión.

P9.3 · Sección propia «Estimulación da linguaxe e o pensamento / Estimulación del lenguaje y el
pensamiento», bien visible
- Entrada principal en Na casa (Inicio) y en Modo Aula, con su icono propio del set de la app.
- Dentro: el mes y la edad actuales arriba, y los 10 meses navegables. Por mes, cuatro bloques
  ordenados: Escucha (par), Palabras que crecen (progresión), Háblale así (modelo), Pensamos
  (predice → proba → compara → explica), con láminas, voz y «Oír despacio».
- En Modo Aula, la versión para la asamblea (la docente dirige y el grupo responde).
- El paso dentro de la lección se queda y enlaza a la sección.
- Prohibidos en la app «logopedia», «terapia», «trastorno», «clínico» y «diagnóstico»: lo comprueba
  tools/check_finalidade.py.
- Movimiento y tipografía como el resto (lib/core/widgets/movimiento.dart, Fredoka).

P9.4 · Realidad aumentada con Lúa y los sets de Valeria · PRIMERO PREGUNTA
Fuente: valeria/src/steam/arActivities.ts, arScenes.ts, worlds/ (s1_camino … s6_jardin, retos.ts),
luaSolo.ts, engine/LuaLink.ts y valeria/src/valeriaArBridge.ts.
- Antes de escribir código, entrega a Claude Code un informe: qué hace la AR de Valeria, con qué
  motor, qué permisos pide (cámara), qué paquetes y licencias usa, si necesita red y cómo se
  llevaría a Flutter sin permiso INTERNET. La app hoy no pide ningún permiso, y la política de
  privacidad y la ficha de Play lo dicen.
- PARA ahí. Frank decide si se añade la cámara. Sin su «sí», nada de AR en el código.
- Con su «sí»: cada set orientado al STEAM del mes (qué set va con qué experimento), Lúa como guía,
  en gl y es, y en el mismo commit la política de privacidad (docs/privacy.html), el formulario de
  Seguridad de los datos y el gate de permisos actualizados.

P9.5 · Láminas
Una por cada palabra nueva de P9.2 sin lámina, con el método de P7.3 (Fluent Emoji Flat MIT,
Iconify MIT/Apache/CC0, game-icons), clave pal_<palabra>, sin texto. No sobrescribas ninguna.
Hoja de contactos en docs/capturas/hoja_contactos_p9.png, mirada una a una.

P9.6 · Tests
- Widget tests de la sección en gl y es, con escala de texto 1.8.
- El botón «Oír despacio» pide la grabación «slow».
- Las 40 piezas tienen pensamiento en las cuatro edades.

P9.7 · Capturas
App de escritorio Linux (receta de CLAUDE.md §1d), en gl y es:
- Na casa → la sección: 2-3 M1, 3-4 M6, 4-5 M4 y 5-6 M10.
- Modo Aula → la sección.
- Un momento «Pensamos».
En docs/capturas/escritorio/estimulacion-*.png.

P9.8 · Control
docs/estimulacion-control.md: una fila por pieza con curso, mes, STEAM, par, progresión, los cuatro
momentos de pensamiento en inglés, qué parte del experimento nombra cada palabra y por qué encaja en
la edad.

ANTES DE CADA PUSH, en local y en verde:
dart format --output=none --set-exit-if-changed lib test
flutter analyze
flutter test --exclude-tags capturas
python3 tools/check_plan_escoita.py
python3 tools/check_pares_en.py
python3 tools/check_escoita.py
python3 tools/check_finalidade.py
python3 tools/check_voz_lenta.py
python3 tools/check_laminas.py
python3 tools/check_bundled_assets.py
python3 tools/check_licencias.py
python3 tools/check_no_emoji.py
python3 tools/check_registro_commits.py
python3 tools/check_ordenes.py
python3 tools/export_voice_corpus.py

ENTREGA (empieza por lo que falta, con números: «de 40 piezas, con pensamiento N; de 6 bloques,
cerrados M»): rama, SHA de cada commit, salida de los gates, rutas de las capturas gl/es, el informe
de AR de P9.4, y lo que no hayas podido hacer y por qué. Claude Code lo revisa antes de integrar.
```

## P10 · Versión definitiva para el piloto (22/11/2026)

Los pasos P10.0–P10.9 ya están en la tabla de pasos (los añadió Claude Code al guardar este prompt);
en P10.0 Antigravity no los vuelve a añadir.

```text
TRABAJO INTEGRAL DE ANTIGRAVITY · P10 · VERSIÓN DEFINITIVA PARA EL PILOTO
(órdenes de Frank del 22/11/2026, O-20261122-1; R-STEAM de CLAUDE.md, regla suprema)

Frank ha dado por bueno todo el trabajo anterior. Esta es la versión definitiva para probar ya.
El 100 % del trabajo lo haces tú, Antigravity. Claude Code solo valida y, si algo está mal, te lo
devuelve.

REPOSITORIO Y RAMA
Repositorio: FrankBetances/Descubre-con-lua. Rama: antigravity/escoita.
Antes de empezar:
  git fetch origin && git merge origin/main && git merge origin/claude/upbeat-fermi-3d0utp
Si hay conflicto, PARA y dímelo.
Commit y push SOLO a antigravity/escoita. Prohibido: merge a main, PR, reset duro, git add -f,
tools/push_seguro.sh. NO toques la carpeta de configuración de Claude Code (.claude).
SÍ puedes tocar lib/, test/, android/, assets/, docs/ y tools/.

PROHIBIDO BORRAR, salvo lo que este prompt nombra (R-BORRAR). Se cambia texto; no se quitan
pantallas, pasos ni contenido.

REGISTRO DE COMMITS
Los pasos P10.0 … P10.9 ya están en la tabla de pasos de docs/PLAN_ANTIGRAVITY.md. Cada commit
empieza por su paso («P10.3: …») y lleva su fila en el «Registro de commits».

REGLAS DE CONTENIDO
- Todas las edades a la vez: 0-2, 2-3, 3-4, 4-5 y 5-6. Nada de pilotos por edad.
- Todo en gallego y castellano.
- La app tiene ánimo de lucro: nada NC/ND (ni ARASAAC). Valen MIT, Apache 2.0, BSD, CC0, CC BY y
  OFL.
- Sin emoji del sistema.
- Contenido en JSON, nunca escrito en los widgets.
- Prohibidas en la app «logopedia», «terapia», «trastorno», «clínico» y «diagnóstico».
- Ningún texto exige al niño que repita, traduzca o «diga cómo se dice».

══════════════════════════════════════════════════════════════════════════════

P10.0 · Plan
- docs/p10-plan.md: qué vas a cambiar en cada paso y con qué gate lo compruebas.

P10.1 · En Galicia se dice NENO e NENA, no «criatura» ni «crianza»
Orden de Frank: «en Galicia no se dice criatura ni crianzas ni nada de eso, aquí se habla de neno o
nena».
- En TODO texto que se ve o se oye, se cambia:
    gallego: criatura/criaturas/crianza/crianzas → neno ou nena / nenos e nenas / o neno ou a nena
      (concordancia correcta en cada frase);
    castellano: criatura/criaturas/crianza/crianzas → niño o niña / niños y niñas / el niño o la
      niña (concordancia correcta).
- Cuando la frase lo permita sin quedar pesada, «o neno ou a nena» puede ir en plural o como
  «nenos e nenas».
- Lugares:
    assets/content/** (JSON gl/es);
    textos en lib/ (nombres de portales, nomes_*.dart, ARB si hay);
    docs/manual-casos-de-uso.html;
    docs/privacy.html, docs/terms.html, docs/index.html;
    README.md y STATUS.md;
    las fichas de Play que haya en docs/.
- Los identificadores internos (nombres de clase, del fichero criancas.json, claves JSON) NO se
  renombran: romperían los datos guardados. Solo cambia lo que se ve o se oye.
- Gate nuevo tools/check_lexico_galicia.py en tools/gates.sh. Falla si «criatura», «criaturas»,
  «crianza», «crianzas» o «criança» aparecen en texto visible de assets/content, en las cadenas de
  lib/ o en docs/*.html y README.md (insensible a mayúsculas). Excepciones solo para
  identificadores de código, con una lista explícita y justificada en el propio gate.
- Corpus de voz: python3 tools/export_voice_corpus.py. Los audios gl/es nuevos los sintetiza el
  workflow voice-assets. Las grabaciones que queden sin texto NO las borres: me lo dices y Frank
  decide.

P10.2 · Fuera «Edición Vigo»: la app sirve para toda Galicia (piloto en Ourense)
Orden de Frank: «tenemos que cambiar el tema de edición Vigo y dejarlo simplemente sin decir que es
para Vigo porque lo vamos a utilizar en Orense para un piloto».
- Quita «Edición Vigo» y cualquier «para Vigo», «escuelas infantiles municipales de Vigo», «de
  Vigo» como destino. Lugares:
    bienvenida (debajo del logo);
    splash;
    créditos;
    nombres de portales;
    AndroidManifest (android:label);
    README.md;
    manual (HTML, PDF y Word);
    privacy.html, terms.html, index.html;
    fichas de Play;
    textos de la app.
- El nombre queda «Descubre con Lúa».
- Donde hacía falta destino, «escolas infantís de Galicia / escuelas infantiles de Galicia».
- Procedencia: startTIC y el Consorcio da Zona Franca de Vigo SE QUEDAN en créditos y README («nace
  dentro del programa startTIC»).
- El Concello de Vigo como destinatario SE QUITA del texto. Si aparece como logotipo o en algún
  convenio, PARA y pregúntamelo.
- Contenido con lugares de Vigo (Castrelos, Samil, las Cíes, el Castro, la ría de Vigo…):
  inventario en docs/p10-vigo.md (fichero, texto, propuesta) y cambio a referentes gallegos
  neutros que no rompan el STEAM ni la rima («o parque», «a praia», «o río», «o monte»).
  Gallego y castellano a la vez.
- No cambies el applicationId ni el nombre del paquete Android (rompería la ficha de Play).
- Gate: amplía tools/check_lexico_galicia.py para que falle si «Edición Vigo» o «Edición
  Vigo» vuelve a aparecer en texto visible.

P10.3 · Una sola entrada de Estimulación en Hoxe
Orden de Frank: «si hoxe se repite dos veces hay que quitarlo de uno de los dos lugares y
evidentemente que será el de abajo».
- QUITA la EntradaEstimulacionCard de ABAJO en lib/features/familias/views/hoxe_familias_screen.dart
  (la que va después de LeccionDaSemanaCargada) y en
  lib/features/docentes/views/hoxe_docentes_screen.dart (la que va antes de «A sesión de 45
  minutos»).
- Se queda la de ARRIBA (compacta: true).
- test/features/estimulacion_test.dart: findsOneWidget para entrada_estimulacion_casa y
  entrada_estimulacion_aula, y sigue exigiendo que esté arriba sin scroll.
- test/features/ux_l3_test.dart («Learn de Duolingo, sen baixar, a 412×915») tiene que seguir en
  verde.

P10.4 · Realidad aumentada de Valeria, adaptada al aprendizaje del inglés (ORDEN, con cámara)
Orden de Frank: «trajeras aquí la RA que creamos con la Valeria adaptada al aprendizaje de inglés».
Fuente: github.com/FrankBetances/valeria, commit e2a2a5e8:
  src/steam/arActivities.ts, src/steam/arScenes.ts, src/steam/worlds/ (s1_camino … s6_jardin,
  retos.ts), src/steam/luaSolo.ts, src/steam/engine/LuaLink.ts, src/valeriaArBridge.ts y el módulo
  nativo Android de Valeria (ValeriaArSceneActivity, ValeriaArActivity, ValeriaArSceneLaunch).
Tu informe previo: docs/estimulacion-ar-informe.md.
- Módulo nativo Kotlin en android/ llamado por MethodChannel, con los MISMOS paquetes de Valeria,
  todos Apache-2.0:
    com.google.ar:core;
    com.google.android.filament:filament-android, gltfio-android y filament-utils-android;
    com.google.mediapipe:tasks-vision;
    el modelo face_landmarker.task empaquetado, con su SHA-256 fijado.
  Los .glb y el .task dentro del APK, sin descargas.
- Sin permiso INTERNET ni de red: se mantienen los tools:node="remove". Se añade
  android.permission.CAMERA, con <uses-feature android:name="android.hardware.camera.ar"
  android:required="false"/> y com.google.ar.core «optional».
- Si el aparato no tiene ARCore, la app lo dice en gl/es y ofrece la versión sin cámara (las
  láminas y la voz). Nunca se cierra ni se queda en blanco.
- Adaptación al inglés:
    cada escena de RA va con el experimento STEAM del mes y la edad. Mapa por fenómeno:
    materia → S0/S5, acústica → S2/S4, cinemática → S1/S3, óptica → S6, lógica → S8–S11 y
    L02–L05. Cada mes de 2-3 a 5-6 años, una escena.
    Lúa es la guía. Dice en inglés las palabras del par y de la progresión de ese mes
    (assets/content/escoita/plan_mensual.json), con la voz de niño y «Oír despacio».
    La persona adulta lee en gl/es qué hacer.
    El niño toca, señala o hace el gesto. Nunca se le exige que repita.
    Las actividades de cara (cámara frontal, L01/L07, ar1–ar6) van con frases inglesas del mes
    («Open your mouth», «Smile», «Big eyes») con voz de niño y lenta.
    Sin reconocimiento de voz.
- Sin finalidad sanitaria. Ningún dato de la cámara sale ni se guarda: ni foto, ni vídeo, ni
  puntos de la cara. Todo en memoria y se descarta. Un test lo comprueba.
- Entrada:
    en la sección «Estimulación da linguaxe e o pensamento», un quinto bloque «Realidade aumentada
    con Lúa / Realidad aumentada con Lúa» por mes;
    y en Explorar (casa) y Recursos (aula).
- En EL MISMO commit:
    docs/privacy.html: la cámara, para qué, que no se guarda nada y que no sale del móvil;
    docs/terms.html si hace falta;
    la ficha de Seguridad de los datos de Play en docs/ (o crea docs/play-seguridad-datos.md con lo
    que hay que declarar);
    README.md (sección Privacidad);
    CLAUDE.md, sección «Privacidad declarada = privacidad compilada» → NO la toques: me pasas el
    texto propuesto y Claude Code se lo da a Frank;
    el gate de permisos del APK en tools/gates.sh y .github/workflows/ci.yml, que hoy solo acepta
    los de AndroidX: se añade CAMERA a la lista permitida y NADA más.
- Créditos y LICENSE.md: ARCore SDK, Filament y MediaPipe (Apache-2.0), con su aviso NOTICE si lo
  tienen. tools/check_licencias.py en verde.
- Tests:
    el canal nativo con un mock: abrir escena, que no haya cámara, que no haya ARCore;
    la pantalla de entrada en gl y es a escala 1.8;
    que no se guarda nada (ningún fichero nuevo en getFilesDir).

P10.5 · Inglés de las frases de cada palabra
- Revisa todas las frases inglesas que suenan en voz de niño: los «frase» de cada palabra de las
  progresiones y las tres del modelo del adulto en plan_mensual.json, y los textos de la RA de
  P10.4. Que sean cortas, gramaticales, naturales para un niño de esa edad y del experimento del
  mes.
- Corrige las que no lo sean y su «significado» gl/es (también en
  assets/content/significados/significados.json).
- Lista de cambios en docs/p10-ingles.md (antes → después y por qué).
- check_plan_escoita.py, check_pares_en.py, check_voz_lenta.py y test/core/significados_test.dart
  en verde.

P10.6 · Manual
Regla 1 de CLAUDE.md.
- Regenera TODAS las capturas:
  flutter test --tags capturas --update-goldens test/capturas_test.dart
- Mira las que cambian.
- Añade captura de la sección de Estimulación y de la entrada de RA.
- Quita «Vigo» como destino y «criatura/crianza» del manual.
- Reconstruye el PDF (node docs/build-pdf.js) y el Word (python3 docs/build-docx.py) y mira el PDF
  página a página. Ninguna figura se sale de la hoja.
- tools/check_manual_build.py en verde.

P10.7 · Capturas de escritorio
Receta de CLAUDE.md §1d, en gl y es, en docs/capturas/escritorio/p10-*.png. Mira cada una.
- Inicio sin «Edición Vigo».
- Na casa → Hoxe con UNA entrada de Estimulación.
- Modo Aula → Hoy con una.
- La sección con «neno/nena».
- El bloque de RA (en escritorio sale la versión sin cámara; dilo).

P10.8 · Control final
docs/p10-control.md, criterio por criterio, con su evidencia: el gate, el test o la captura.
- P10.1: cuántos textos cambiados, por fichero.
- P10.2: inventario de Vigo y qué se cambió.
- P10.3: el test.
- P10.4: paquetes, licencias, permisos del APK (salida de aapt2 dump permissions si tienes SDK; si
  no, dilo).
- P10.5: la lista.
- P10.6: páginas del PDF miradas.
- P10.7: rutas de las capturas.

P10.9 · Pendientes
Actualiza docs/PENDIENTE.md: quita lo hecho y deja solo lo que de verdad falta. Por ejemplo, probar
en un Android real con ARCore, que solo puede hacer Frank.

══════════════════════════════════════════════════════════════════════════════

ANTES DE CADA PUSH, en local y en verde, y pega la salida en la entrega:
dart format --output=none --set-exit-if-changed lib test
flutter analyze
flutter test --exclude-tags capturas
python3 tools/check_lexico_galicia.py
python3 tools/check_plan_escoita.py
python3 tools/check_pares_en.py
python3 tools/check_escoita.py
python3 tools/check_finalidade.py
python3 tools/check_voz_lenta.py
python3 tools/check_sin_repetir.py
python3 tools/check_laminas.py
python3 tools/check_bundled_assets.py
python3 tools/check_licencias.py
python3 tools/check_no_emoji.py
python3 tools/check_contact_email.py
python3 tools/check_legal_urls.py --offline
python3 tools/check_manual_build.py
python3 tools/check_registro_commits.py
python3 tools/check_ordenes.py
python3 tools/export_voice_corpus.py --check
python3 tools/prune_voice_assets.py --check   (si dice que sobran, NO borres: dímelo)
bash tools/gates.sh --fast

ENTREGA
Empieza por lo que falta, con números: «de 10 pasos, cerrados N; textos con criatura/crianza que
quedan: 0; referencias a Vigo como destino que quedan: 0; escenas de RA: N de 40». Después:
- rama y SHA de cada commit;
- salida entera de los gates;
- rutas de las capturas gl/es;
- el texto propuesto para CLAUDE.md (privacidad con cámara);
- lo que no hayas podido hacer y por qué.
Claude Code lo valida y lo mergea a main.
```


## P11 · Niveles por edad, varios niños, prueba de entrada, repaso y ajuste dinámico (26/11/2026)

**Vigente: el «P11 · Prompt único» de más abajo**, que junta los doce pasos y pone la prueba de entrada dentro del alta, una sola vez (Frank, 26/11/2026). Este texto se conserva como historia.

Los pasos P11.0–P11.11 ya están en la tabla de pasos (los añadió Claude Code al guardar este prompt);
Antigravity no los vuelve a añadir. D1-D6 aprobadas por Frank el 26/11/2026 (O-20261126-1).

```text
TRABAJO INTEGRAL DE ANTIGRAVITY · P11 · NIVELES POR EDAD, VARIOS NIÑOS, PRUEBA DE ENTRADA, REPASO Y AJUSTE DINÁMICO

Eres Antigravity y trabajas en FrankBetances/Descubre-con-lua: app Android en Flutter, solo educativa, con Juega con Lúa (la docente, en la asamblea) y Na casa / Academy (las familias), en gallego y castellano, para estimular el inglés. Tú haces el 100 % del trabajo; Claude Code solo revisa e integra. No mergeas nada en main.

DECISIONES DE FRANK (26/11/2026, «Apruebo d1 a d6»): D1 a D6 aprobadas tal como las recomienda docs/AUDITORIA_NIVELES_Y_REPASO.md, secciones 3 y 4b. D4 incluye sustituir las 199 palabras actuales de 0-2. Lo que el plan propone es ahora la orden; no lo cambias por tu criterio.

P11.0 · ANTES DE TOCAR NADA
Lee enteros CLAUDE.md, docs/AUDITORIA_NIVELES_Y_REPASO.md (secciones 2, 3, 4 y 4b) y las órdenes O-20261126-1, O-20261126-2 y O-20261126-3 de docs/ORDENES.md. Crea la rama antigravity/niveles desde main. Haz git status y git log --oneline -5; si hay cambios sin commit que no son tuyos, para y díselo a Frank. Corre python3 tools/auditoria_niveles.py y copia la salida en docs/p11-control.md como punto de partida (hoy marca 30 incumplimientos).

REGLAS QUE NO SE NEGOCIAN (CLAUDE.md)
1. Prohibido borrar, quitar, vaciar o sustituir nada que Frank no haya pedido con palabras en ORDENES.md. Lo autorizado: las 199 palabras de 0-2 (D4) y la asignación de los 48 puntos por mes (D1); los 48 puntos siguen todos en la app.
2. R-STEAM: cada palabra, frase, capa, ítem de la prueba y cuento nuevo nombra el STEAM de su mes y qué parte del experimento trabaja.
3. Prohibido rellenar (R∞.3): no se repite, se estira ni se copia entre cursos para que cuadre una cifra. Si falta material, se escribe en docs/p11-control.md y se sigue con lo demás.
4. El niño no usa la pantalla: la app propone a la persona adulta y la persona adulta marca lo que ve.
5. Nada sanitario: nunca «examen», «diagnóstico», «evaluación», «trastorno», «retraso» ni «puntuación». tools/check_finalidade.py en verde.
6. Ningún dato sale del móvil, sin permiso INTERNET. Todo campo nuevo de criancas.json en día o en semana del curso, nunca con hora. En el mismo commit: docs/privacy.html, docs/play-seguridad-datos.md, README.md y test/core/criancas_privacidad_test.dart.
7. Léxico de Galicia: neno/nena, niño/niña; nunca «criatura» ni «crianza» visibles; nunca «Edición Vigo».
8. Sin emoji; sin licencias NC ni ND.
9. Texto con audio que cambia: corpus de voz exportado en el mismo commit (tools/export_voice_corpus.py); frases inglesas para el niño con voz child y versión lenta (tools/check_voz_lenta.py).
10. Cada commit empieza por «P11.n:» y añade su fila al Registro de commits de docs/PLAN_ANTIGRAVITY.md (la última fila lleva «este»; el commit siguiente la cambia por el SHA). tools/check_registro_commits.py en OK antes de cada push.
11. Antes de cada push: tools/gates.sh y flutter test completos en local. Si algo va a fallar, no se empuja.
12. Cada informe empieza por lo que falta. Lo que no has visto en la app se dice con estas palabras: «esto no lo he verificado».

P11.1 · FAMILIA CON VARIOS NIÑOS (F1)
Na casa → alta: al guardar el primer niño, «Hai outro neno ou nena na casa? / ¿Hay otro niño o niña en casa?», y deja registrar más sin salir. Na casa → Hoxe: arriba, una fila con cada niño de la casa (su Lúa, su nombre y su curso) y debajo de cada uno, en una línea, lo que le toca hoy; un toque cambia el niño activo y Hoxe, Calendario y Explorar pasan a su curso. La lista de cursos sale de la hoja del chip: el curso solo se cambia dentro de «Editar a …», con confirmación. Premios, observaciones y repaso, siempre del niño activo. Se guarda mes y año de nacimiento, sin día (D3); en septiembre la app propone pasar al curso siguiente y la persona adulta confirma.
Ficheros: lib/features/criancas/, lib/features/familias/portal_familias_screen.dart y lib/features/familias/views/hoxe_familias_screen.dart.
Comprobación: widget test con tres niños (0-2, 3-4 y 5-6) que cambia entre ellos y comprueba el curso de Hoxe, Calendario y Explorar; test de que la hoja ya no cambia el curso de un toque; capturas de escritorio en gl y es de la fila de niños.

P11.2 · REPASO POR NIÑO (F2)
En casa, una tarjeta FSRS por palabra y por niño, en criancas.json, reutilizando lib/core/fsrs_service.dart (no se duplica). Las marcas alimentan la tarjeta: «la dice» = Good, «la entiende» = Hard, «aún no» = Again. En Hoxe, el bloque «Volven hoxe / Vuelven hoy»: de 2 a 4 palabras vencidas de cualquier semana anterior del niño, con lámina, audio y gesto; con más de 6 vencidas, ese día no entran palabras nuevas.
En tools/gen_leccions.py, la causa raíz: «repaso = not novas» (línea 524) y «xaSabe» con las últimas 8 piezas (línea 634). Las palabras vuelven a la semana 1, 2, 4, 8 y 16 de haber salido, así que el aula, sin niños registrados, también tiene repaso espaciado; la semana 4 de cada mes trae como mucho una palabra nueva. Regenera leccions.json y todo lo que derive de él.
Comprobación: tests de siembra y vencimiento por niño y test de privacidad actualizado; en la salida de python3 tools/auditoria_niveles.py, los umbrales de vueltas (al menos 4), de desfase (alguna pasado un mes) y de semanas de repaso, a cero incumplimientos en las cinco edades.

P11.3 · PRUEBA DE ENTRADA (F3)
Contenido nuevo en assets/content/nivel/proba_entrada.json, en gl, es y en, con lámina y audio. Por curso, seis peldaños: comprender una orden con gesto; señalar un objeto; distinguir un contraste (grande/pequeño, mojado/seco…); decir la palabra; decir dos palabras juntas; decir una frase corta. Tres ítems por peldaño, todos con palabras y objetos del STEAM de su curso, escritos a mano.
Pantalla «Xogo de Lúa para saber por onde empezar / Juego de Lúa para saber por dónde empezar», que se ofrece al registrar un niño de 2 años o más y desde su ficha. Le dice a la persona adulta qué pedir, con objetos de casa o con la lámina impresa, y ella marca «aínda non / entende / dío» («aún no / la entiende / la dice»). De 5 a 8 minutos; se puede saltar.
Regla: se para tras tres fallos seguidos; el peldaño es el último con dos aciertos de tres. El resultado fija el punto de partida y siembra el repaso: lo que entiende o dice entra como conocido.
Comprobación: test del árbol de decisión con cinco trayectorias, check_finalidade en verde y capturas de escritorio en gl y es.

P11.4 · AJUSTE DINÁMICO (F3b)
Motor puro en Dart, sin widgets, en lib/features/criancas/axuste_semanal.dart, con la tabla de la sección 4b del plan tal cual. Cada lunes decide el cupo de palabras nuevas, la mezcla de repaso y nuevo, el peldaño y la capa («núcleo», «Máis / Más» o «Apoio / Apoyo»). Topes de palabras nuevas por semana: 0-2 de 1 a 3; 2-3 de 2 a 4; 3-4 de 2 a 5; 4-5 de 3 a 6; 5-6 de 3 a 7. Si la familia no marca nada, el niño no sube ni baja. En Hoxe, una línea en gl y es con el porqué, sin porcentajes: «Esta semana, catro palabras novas: Uxía xa di catro das cinco da semana pasada.» Explorar sigue enseñándolo todo a la persona adulta (D6).
Comprobación: test que simula 40 semanas con cuatro niños (rápido, medio, lento y sin marcas): los topes se respetan, el niño sin marcas no se mueve, el lento llega a la semana de consolidar y nadie pasa el techo de su edad.

P11.5 · ESCALERA DE LOS 48 PUNTOS (D1)
Los 48 puntos dejan de ir uno por mes y pasan a ser peldaños por dominio, con techo por edad: 0-2 sin gramática; 2-3 con fórmulas fijas de los puntos 1-9; 3-4 con los puntos A1 como fórmulas; 4-5 con A1 y una selección de A2; 5-6 hasta A2. B1-C1 pasan a la guía de la persona adulta, con su ejemplo. Los 48 siguen todos en la app. En tools/gen_gramatica.py, el gate de «la columna no baja» se cambia por el del techo por edad. Ninguna frase para el niño vuelve a ser como «If we had used boots, we would have stayed clean.» en 4-5 años.

P11.6 · 0-2 AÑOS REHECHO (F4, D4)
Sustituye las 199 palabras de assets/content/acopros/proxectos_0_2.json por un núcleo de unas 60 piezas en cinco familias:
- sustantivos de su mundo: cuerpo, comida, familia, animales;
- adjetivos de contraste: big/small, hot/cold, wet/dry;
- onomatopeyas, siempre unidas a su objeto («Baa» con «Lamb»);
- rutinas y sucesos: «Bath time», «All done», «Bye-bye», «Night night»;
- series básicas: «one, two, three», grande-pequeño-grande, arriba-abajo-arriba.
De dos a tres piezas nuevas por semana; frases de tres palabras como mucho; cada pieza vuelve muchos meses y nombra el STEAM del mes y la parte que trabaja («Wet» y «Dry» en «Mollado e seco»). Cada semana en sus tres capas. Se genera con tools/gen_acopros_0_2.py; láminas nuevas con su gate (check_laminas.py) y voz para cada pieza. La frecuencia no se decide con el corpus adulto de 4000 palabras (la auditoría explica por qué); si usas otra referencia de habla dirigida a niños pequeños, comprueba antes su licencia y anótala en docs/p11-control.md.

P11.7 · 2-3 A 5-6 RECALIBRADOS (F5)
Cada semana de las cuatro edades, con núcleo, «Máis / Más» y «Apoio / Apoyo», las tres con el STEAM del mes. Frase máxima de 4, 5, 6 y 7 palabras; nunca más de dos palabras de diferencia con la frase de la semana anterior; gramática dentro del techo de la edad; la semana 1 sin «ya las conoce» de un curso que el niño no ha hecho (eso lo decide la prueba de entrada). Se regeneran los cuentos que cambien de palabras (check_contos_palabras.py), las láminas y el corpus de voz.

P11.8 · GATES EN CI
Nuevo tools/check_capas_semana.py: falla si una semana de las cinco edades no tiene sus tres capas o si alguna no nombra el STEAM del mes. python3 tools/auditoria_niveles.py --gate y check_capas_semana.py entran en tools/gates.sh solo cuando den cero en local; si alguno no llega a cero, no lo conectes y escribe en docs/p11-control.md cuál falta y por qué.

P11.9 · LAS CAPAS DEL CAMBIO
Al día: corpus de voz (python3 tools/export_voice_corpus.py --check), láminas, manual de casos de uso con capturas nuevas y PDF y Word mirados página a página (tools/check_manual_build.py), catálogo por edades regenerado, política de privacidad y ficha de Play con lo que ahora se guarda, y README sin información interna (lo interno va a STATUS.md).

P11.10 · CAPTURAS Y CONTROL
Con el procedimiento de escritorio de la regla 1d de CLAUDE.md (Xvfb 460×1000 y navegación por clic), capturas en gl y es de: la fila de niños; «Volven hoxe»; la prueba de entrada de principio a fin; la línea del ajuste semanal; 0-2 en tres meses; una semana de 4-5 en sus tres capas. Mira cada captura antes de darla por buena. En docs/p11-control.md, una tabla con cada criterio de O-20261126-1, O-20261126-2 y O-20261126-3, su evidencia (test, gate o captura) y lo que no se ha visto en un aparato.

P11.11 · CIERRE
Actualiza docs/PENDIENTE.md y empuja antigravity/niveles, sin pull request a main y sin merge. El informe final empieza por «De la orden falta: …», criterio por criterio y con números («de 200 semanas, con tres capas 200»).

LO QUE REVISARÁ CLAUDE CODE
auditoria_niveles.py --gate y check_capas_semana.py a cero; gates.sh y flutter test en verde; nada borrado fuera de lo que autorizan D1 y D4; tres semanas al azar por edad (STEAM, longitud de las frases y repaso); la prueba de entrada y la fila de niños abiertas en la app de escritorio en gl y es; la privacidad declarada igual a lo que se guarda; ninguna palabra clínica en pantalla.
```

## P11 · Prompt único (26/11/2026, sustituido por el «Prompt completo final»)

Los doce pasos en un solo prompt, como pidió Frank. Con su decisión del 26/11/2026: el alta de cada niño se hace una sola vez y lleva dentro la prueba de entrada; después la app se ajusta sola cada semana. Los pasos P11.0–P11.11 ya están en la tabla de pasos.

```text
TRABAJO INTEGRAL DE ANTIGRAVITY · P11 COMPLETO (P11.0 A P11.11) · NIVELES POR EDAD, VARIOS NIÑOS, PRUEBA DE ENTRADA, REPASO Y AJUSTE DINÁMICO

Eres Antigravity y trabajas en FrankBetances/Descubre-con-lua: app Android en Flutter, solo educativa, con Juega con Lúa (la docente, en la asamblea) y Na casa / Academy (las familias), en gallego y castellano, para estimular el inglés. Haces el 100 % del trabajo, de P11.0 a P11.11 seguidos y sin esperar entre pasos. Claude Code solo revisa e integra. No abres pull request a main ni mergeas.

DECISIONES DE FRANK (26/11/2026): D1 a D6 aprobadas tal como las recomienda docs/AUDITORIA_NIVELES_Y_REPASO.md, secciones 3 y 4b; D4 incluye sustituir las 199 palabras actuales de 0-2. Los siete criterios de O-20261126-1 y O-20261126-2, aprobados. El alta de cada niño se hace UNA SOLA VEZ y lleva dentro la prueba de entrada; después la app se ajusta sola cada semana. Lo que el plan propone es la orden; no lo cambias por tu criterio.

REGLAS QUE NO SE NEGOCIAN (CLAUDE.md)
1. Prohibido borrar, quitar, vaciar o sustituir nada que Frank no haya pedido con palabras en docs/ORDENES.md. Solo está autorizado lo de D4 (las 199 palabras de 0-2) y lo de D1 (asignar los 48 puntos por mes); los 48 puntos siguen todos en la app.
2. R-STEAM: cada palabra, frase, capa, ítem de la prueba y cuento nuevo nombra el STEAM de su mes y qué parte del experimento trabaja.
3. Prohibido rellenar: no se repite, se estira ni se copia entre cursos para que cuadre una cifra. Si falta material, se escribe en docs/p11-control.md y se sigue.
4. El niño no usa la pantalla: la app propone a la persona adulta y ella marca lo que ve.
5. Nada sanitario: nunca «examen», «diagnóstico», «evaluación», «trastorno», «retraso» ni «puntuación». tools/check_finalidade.py en verde.
6. Ningún dato sale del móvil, sin permiso INTERNET. Todo campo nuevo de criancas.json en día o en semana del curso, nunca con hora. En el mismo commit que lo añade: docs/privacy.html, docs/play-seguridad-datos.md, README.md y test/core/criancas_privacidad_test.dart.
7. Léxico de Galicia: neno/nena, niño/niña; nunca «criatura» ni «crianza» visibles; nunca «Edición Vigo».
8. Sin emoji; sin licencias NC ni ND.
9. Texto con audio que cambia: corpus de voz exportado en el mismo commit (tools/export_voice_corpus.py); frases inglesas para el niño con voz child y versión lenta (tools/check_voz_lenta.py).
10. Cada commit empieza por «P11.n:» y añade su fila al Registro de commits de docs/PLAN_ANTIGRAVITY.md (la última fila con «este»; el commit siguiente la cambia por el SHA real). Los pasos P11.0-P11.11 ya están en la tabla de pasos: no los añadas otra vez. tools/check_registro_commits.py en OK antes de cada push.
11. Antes de cada push: tools/gates.sh y flutter test completos en local. Si algo va a fallar, no se empuja; se arregla primero.
12. Lo que no has visto en la app se dice con estas palabras: «esto no lo he verificado».

CUÁNDO PARAR. Sigues de un paso al siguiente sin esperar. Paras y escribes a Frank solo si hay cambios sin commit que no son tuyos, si un gate no se puede poner en verde sin saltarte una regla o si falta material que solo Frank puede dar. Lo demás lo apuntas en docs/p11-control.md y sigues con lo que no depende de ello.

P11.0 · PREPARACIÓN
Lee enteros CLAUDE.md, docs/AUDITORIA_NIVELES_Y_REPASO.md y las órdenes O-20261126-1, O-20261126-2 y O-20261126-3 de docs/ORDENES.md. Crea la rama antigravity/niveles desde main; git status y git log --oneline -5. Corre python3 tools/auditoria_niveles.py y crea docs/p11-control.md con su salida como punto de partida (hoy 30 incumplimientos; si da otra cifra, dilo) y una tabla con cada criterio abierto de las tres órdenes, columna «evidencia» vacía. Commit «P11.0: punto de partida y tabla de control».

P11.1 · FAMILIA CON VARIOS NIÑOS Y ALTA DE UNA SOLA VEZ
Na casa → alta, una sola vez por niño, en un solo recorrido: nombre o apodo, mes y año de nacimiento (sin día) y curso propuesto por la edad; para 2 años o más, a continuación y dentro de la misma alta, la prueba de entrada de P11.3. Al terminar: «Hai outro neno ou nena na casa? / ¿Hay otro niño o niña en casa?», y se da de alta el siguiente sin salir. Un niño ya dado de alta no vuelve a pasar por el alta: sus datos se cambian en «Editar a …».
Na casa → Hoxe, arriba: una fila con cada niño (su Lúa, su nombre, su curso) y, debajo de cada uno, en una línea, lo que le toca hoy. Un toque cambia el niño activo, y Hoxe, Calendario y Explorar pasan a su curso.
La lista de cursos sale de la hoja del chip: el curso solo se cambia dentro de «Editar a …», con confirmación. En septiembre la app propone el curso siguiente y la persona adulta confirma. Premios, observaciones y repaso, siempre del niño activo.
Ficheros: lib/features/criancas/, lib/features/familias/portal_familias_screen.dart y lib/features/familias/views/hoxe_familias_screen.dart. Privacidad en el mismo commit (regla 6).
Hecho cuando: widget test con tres niños (0-2, 3-4 y 5-6) dados de alta seguidos, que cambia entre ellos y comprueba el curso de Hoxe, Calendario y Explorar; test de que un niño dado de alta no vuelve a ver el alta; test de que la hoja ya no cambia el curso de un toque.

P11.2 · REPASO POR NIÑO
Casa: una tarjeta FSRS por palabra y por niño en criancas.json, reutilizando lib/core/fsrs_service.dart, sin duplicarlo. «La dice» = Good, «la entiende» = Hard, «aún no» = Again.
Na casa → Hoxe: bloque «Volven hoxe / Vuelven hoy» con 2 a 4 palabras vencidas de cualquier semana anterior del niño, con lámina, audio y gesto. Con más de 6 vencidas, ese día no entran palabras nuevas.
En tools/gen_leccions.py, la causa raíz: «repaso = not novas» (línea 524) y «xaSabe» con las últimas 8 piezas (línea 634). Las palabras vuelven a la semana 1, 2, 4, 8 y 16 de haber salido, también en el aula; la semana 4 de cada mes trae como mucho una palabra nueva. Regenera leccions.json y todo lo que derive de él, con su corpus de voz. Privacidad en el mismo commit.
Hecho cuando: tests de siembra y vencimiento por niño y test de privacidad en verde; en auditoria_niveles.py, «vuelven menos de 4 veces», «ninguna vuelve pasado un mes» y «ninguna semana de repaso» a cero en las cinco edades.

P11.3 · PRUEBA DE ENTRADA, DENTRO DEL ALTA
Contenido nuevo en assets/content/nivel/proba_entrada.json, en gl, es y en, con lámina y audio. Por curso, seis peldaños: comprender una orden con gesto; señalar un objeto; distinguir un contraste (grande/pequeño, mojado/seco…); decir la palabra; decir dos palabras juntas; decir una frase corta. Tres ítems por peldaño, escritos a mano, todos con palabras y objetos del STEAM de su curso.
Pantalla «Xogo de Lúa para saber por onde empezar / Juego de Lúa para saber por dónde empezar», como último tramo del alta de cada niño de 2 años o más. Se hace una sola vez: no se ofrece de nuevo desde la ficha ni se repite; desde ahí, el nivel lo ajusta P11.4 cada semana. La dirige la persona adulta, con objetos de casa o con la lámina impresa, y marca «aínda non / entende / dío» («aún no / la entiende / la dice»). De 5 a 8 minutos. Si se interrumpe, la próxima vez que se abra Na casa sigue donde se quedó, y hasta acabarla el niño empieza por el inicio de su curso. 0-2 no hace prueba: empieza por su edad.
Regla: se para tras tres fallos seguidos; el peldaño es el último con dos aciertos de tres. El resultado fija el punto de partida y siembra el repaso: lo que entiende o dice entra como conocido. Privacidad en el mismo commit.
Hecho cuando: test del árbol de decisión con cinco trayectorias, test de la siembra, test de que la prueba sale una sola vez por niño y la de reanudar si se interrumpe, y check_finalidade.py en verde.

P11.4 · AJUSTE DINÁMICO
Motor puro en Dart, sin widgets, en lib/features/criancas/axuste_semanal.dart, con la tabla de la sección 4b de docs/AUDITORIA_NIVELES_Y_REPASO.md tal cual. Arranca en el peldaño que dio la prueba de entrada. Cada lunes decide el cupo de palabras nuevas, la mezcla de repaso y nuevo, el peldaño y la capa («núcleo», «Máis / Más» o «Apoio / Apoyo»). Topes de palabras nuevas por semana: 0-2 de 1 a 3; 2-3 de 2 a 4; 3-4 de 2 a 5; 4-5 de 3 a 6; 5-6 de 3 a 7. Sin marcas de la familia, no sube ni baja.
Na casa → Hoxe: una línea en gl y es con el porqué, sin porcentajes («Esta semana, catro palabras novas: Uxía xa di catro das cinco da semana pasada.»). Explorar sigue enseñándolo todo a la persona adulta. Se guarda por niño el peldaño, el cupo y, por semana del curso (sin fecha), la tasa y la capa. Privacidad en el mismo commit.
Hecho cuando: un test simula 40 semanas con cuatro niños (rápido, medio, lento y sin marcas): se respetan los topes, el niño sin marcas no se mueve, el lento llega a la semana de consolidar y nadie pasa el techo de su edad.

P11.5 · ESCALERA DE LOS 48 PUNTOS
Los 48 puntos de assets/content/gramatica/gramatica.json dejan de ir uno por mes y pasan a ser peldaños por dominio, con techo por edad: 0-2 sin gramática; 2-3 con fórmulas fijas de los puntos 1-9; 3-4 con los puntos A1 como fórmulas; 4-5 con A1 y una selección de A2; 5-6 hasta A2. B1-C1 pasan a la guía de la persona adulta, con su ejemplo; ninguno se borra. En tools/gen_gramatica.py, el gate «la columna no baja» se cambia por el del techo por edad. Las frases de la unidad para el niño se reescriben dentro del techo, con el STEAM del mes; ninguna como «If we had used boots, we would have stayed clean.» en 4-5. Corpus de voz en el mismo commit.
Hecho cuando: auditoria_niveles.py da cero en «meses por encima de» en las cinco edades, y gen_gramatica.py --check y gen_leccions.py --check en verde.

P11.6 · 0-2 AÑOS REHECHO
Sustituye las 199 palabras de assets/content/acopros/proxectos_0_2.json por un núcleo de unas 60 piezas en cinco familias: sustantivos de su mundo (cuerpo, comida, familia, animales); adjetivos de contraste (big/small, hot/cold, wet/dry); onomatopeyas unidas a su objeto («Baa» con «Lamb»); rutinas y sucesos («Bath time», «All done», «Bye-bye», «Night night»); series básicas («one, two, three», grande-pequeño-grande, arriba-abajo-arriba). De dos a tres piezas nuevas por semana; frases de tres palabras como mucho; cada pieza vuelve muchos meses y nombra el STEAM del mes y la parte que trabaja («Wet» y «Dry» en «Mollado e seco»). Cada semana en sus tres capas, sin rellenar repitiendo. Se genera con tools/gen_acopros_0_2.py, con láminas nuevas (check_laminas.py) y voz para cada pieza. La frecuencia no se decide con el corpus adulto de 4000 palabras; si usas otra referencia, comprueba su licencia y anótala en docs/p11-control.md.
Hecho cuando: auditoria_niveles.py da cero en 0-2, y gen_acopros_0_2.py --check, check_laminas.py y export_voice_corpus.py --check en verde.

P11.7 · 2-3 A 5-6 RECALIBRADOS
En las 160 semanas de las cuatro edades: tres capas («núcleo», «Máis / Más», «Apoio / Apoyo»), las tres con el STEAM del mes, escritas y no repetidas; frase máxima de 4, 5, 6 y 7 palabras y nunca más de dos palabras de diferencia con la de la semana anterior; gramática dentro del techo de la edad; la semana 1 sin «ya las conoce» de un curso que el niño no ha hecho. Regenera los cuentos que cambien de palabras (check_contos_palabras.py), las láminas y el corpus de voz. Si hace falta, un commit por edad, todos con «P11.7:».
Hecho cuando: auditoria_niveles.py da cero en las cuatro edades, y check_contos_palabras.py, check_laminas.py, gen_leccions.py --check y export_voice_corpus.py --check en verde.

P11.8 · GATES EN CI
Nuevo tools/check_capas_semana.py: falla si una semana de las cinco edades no tiene sus tres capas o si alguna no nombra el STEAM del mes. Si este gate y «python3 tools/auditoria_niveles.py --gate» dan cero en local, añádelos a tools/gates.sh. Si alguno no da cero, no lo conectes: vuelve al paso que lo arregla y apúntalo en docs/p11-control.md.

P11.9 · LAS CAPAS DEL CAMBIO
Al día y comprobadas: corpus de voz (export_voice_corpus.py --check y check_voz_lenta.py); láminas (check_laminas.py y check_banco_laminas.py); manual de casos de uso con capturas nuevas de todo lo de P11, PDF y Word mirados página a página sin figuras que se salgan de la hoja (tools/check_manual_build.py); catálogo por edades regenerado (docs/Descubre-con-Lua-Material-por-edades.pdf); docs/privacy.html y docs/play-seguridad-datos.md diciendo exactamente lo que guarda criancas.json; README sin información interna (lo interno va a STATUS.md).

P11.10 · CAPTURAS Y CONTROL
Con el procedimiento de escritorio de la regla 1d de CLAUDE.md (Xvfb 460×1000 y navegación por clic, por el camino que usa Frank), capturas en gl y es de: Na casa → alta de un niño de 4 años con su prueba de entrada de principio a fin, y luego la de un segundo niño; Na casa → Hoxe con la fila de tres niños de cursos distintos; «Volven hoxe»; la línea del ajuste semanal; 0-2 en tres meses; una semana de 4-5 en sus tres capas; y Modo Aula → Hoy, para comprobar que el aula no cambió. Guárdalas en docs/capturas/escritorio/p11-*.png y míralas todas. En docs/p11-control.md, cada criterio de las tres órdenes con su evidencia (test, gate o captura) y «esto no lo he verificado en un aparato» donde corresponda.

P11.11 · CIERRE
Actualiza docs/PENDIENTE.md solo con lo que de verdad falta. Corre tools/gates.sh, flutter test y python3 tools/auditoria_niveles.py --gate, y pega las tres salidas en docs/p11-control.md. Push de antigravity/niveles, sin pull request a main y sin merge. Informe final a Frank: empieza por «De la orden falta: …», criterio por criterio y con números («de 200 semanas, con tres capas 200»; «incumplimientos de auditoria_niveles: 0»); después, lo que no se ha visto en un aparato.

LO QUE REVISARÁ CLAUDE CODE
auditoria_niveles.py --gate y check_capas_semana.py a cero; gates.sh y flutter test en verde; nada borrado fuera de lo que autorizan D1 y D4; tres semanas al azar por edad (STEAM, longitud de las frases y repaso); el alta con su prueba, una sola vez, y la fila de niños abiertas en la app de escritorio en gl y es; la privacidad declarada igual a lo que se guarda; ninguna palabra clínica en pantalla.
```

## P11 · Corrección del alta (26/11/2026), para pegar sobre el trabajo en curso

Frank ya le había pasado P11 a Antigravity. Esta es la corrección que se le pega, sin reiniciar el trabajo (F-20261126-3).

```text
CORRECCIÓN DE FRANK (26/11/2026) al trabajo P11 que estás haciendo. No empieces de nuevo; aplica esto donde toque:
1. P11.1 · El alta de cada niño se hace UNA SOLA VEZ, en un solo recorrido: nombre o apodo, mes y año de nacimiento (sin día) y curso propuesto por la edad; para 2 años o más, a continuación y dentro de la misma alta, la prueba de entrada de P11.3; al terminar, «Hai outro neno ou nena na casa? / ¿Hay otro niño o niña en casa?». Un niño ya dado de alta no vuelve a ver el alta; sus datos se cambian en «Editar a …».
2. P11.3 · La prueba de entrada es el último tramo del alta y se hace una sola vez: no se ofrece desde la ficha ni se repite; desde ahí el nivel lo ajusta P11.4 cada semana. Si se interrumpe, la próxima vez que se abra Na casa sigue donde se quedó, y hasta acabarla el niño empieza por el inicio de su curso. 0-2 no hace prueba.
3. Tests nuevos: que un niño dado de alta no vuelve a ver el alta, y que la prueba sale una sola vez y se reanuda si se interrumpe.
4. P11.10 · Captura en gl y es del alta de un niño de 4 años con su prueba de principio a fin, y luego la de un segundo niño.
El texto completo con esta corrección ya está en main: «P11 · Prompt único (26/11/2026, vigente)» de docs/PROMPTS_ANTIGRAVITY.md. Si algo de lo que ya hiciste choca con esto, corrígelo en el paso donde lo hiciste y apúntalo en docs/p11-control.md.
```

## P11 · Corrección final: alta de una sola vez y mejoras M1-M5 (26/11/2026, sustituida por el «Prompt completo final»)

La que Frank pega a Antigravity sobre el P11 en curso. Sustituye a la «Corrección del alta» de arriba, que queda dentro de esta. M1-M5 aprobadas por Frank el 26/11/2026 (O-20261126-4).

```text
CORRECCIÓN DE FRANK (26/11/2026) PARA EL TRABAJO P11 · ALTA DE UNA SOLA VEZ Y MEJORAS M1-M5

Sigue con P11 donde vas; no empieces de nuevo. Manda el «P11 · Prompt único (26/11/2026, vigente)» de docs/PROMPTS_ANTIGRAVITY.md en main, con sus reglas 1-12, más esta corrección, que sustituye a cualquier texto anterior. Lo que ya hiciste y choque con esto, corrígelo en el paso donde lo hiciste y apúntalo en docs/p11-control.md. No crees pasos nuevos: todo va dentro de P11.0-P11.11.

ALTA (P11.1 y P11.3)
El alta de cada niño se hace UNA SOLA VEZ, en un solo recorrido: nombre o apodo, mes y año de nacimiento (sin día), curso propuesto por la edad, rutinas de casa (M2) y, para 2 años o más, la prueba de entrada como último tramo; al terminar, «Hai outro neno ou nena na casa? / ¿Hay otro niño o niña en casa?». La prueba no se repite ni se ofrece desde la ficha: desde ahí el nivel lo ajusta P11.4 cada semana. Si se interrumpe, sigue donde se quedó; hasta acabarla, el niño empieza por el inicio de su curso. 0-2 no hace prueba. Un niño ya dado de alta no vuelve a ver el alta: sus datos se cambian en «Editar a …». Tests: un niño dado de alta no vuelve a ver el alta; la prueba sale una sola vez y se reanuda si se interrumpe.

M1 · MARCAR EN DIEZ SEGUNDOS (en P11.2, antes de P11.4)
Al acabar el juego del día, una sola pantalla con las 2 a 4 palabras de hoy, cada una con su lámina y tres botones grandes: «aínda non / aún no», «entende / la entiende», «dío / la dice»; nada más que leer. El domingo, «Lúa pregunta» por tres palabras de la semana, con los mismos botones. Se guarda por niño un contador de semanas con marcas, sin hora. Si un niño lleva dos semanas sin marcas, Hoxe lo recuerda en una línea, sin reñir. Hecho cuando: un widget test marca tres palabras en una pantalla y comprueba que llegan a la tarjeta FSRS del niño, y un test comprueba «Lúa pregunta» en domingo.

M2 · EL INGLÉS DENTRO DE LAS RUTINAS DE CASA (en P11.1 y P11.7)
En el alta, la familia elige una o dos rutinas suyas: baño, comida, coche, vestirse, ir a dormir o parque. Na casa → Hoxe pone las palabras de cada día en esas rutinas, con una frase de cómo decirlas ahí y su gesto («No baño: "Water!", mentres botas a auga»), que nombra el STEAM del mes. Cada capa de cada semana lleva una línea por rutina, escrita y no repetida entre semanas. El «momento» fijo de las unidades se queda para el aula. La rutina se guarda en criancas.json: privacidad en el mismo commit. Hecho cuando: un test con dos niños que eligieron rutinas distintas comprueba que Hoxe enseña a cada uno su rutina; un gate falla si a una semana le falta la línea de alguna rutina.

M3 · RETO DE HERMANOS (en P11.7)
Si en la casa hay dos niños o más en cursos distintos, Na casa → Hoxe enseña una vez por semana «Reto de irmáns / Reto de hermanos»: una actividad que junta palabras de los dos cursos de esa semana, con el STEAM de cada uno nombrado; el mayor le dice las palabras al pequeño y la persona adulta marca a los dos. Una pieza por semana y por pareja de cursos vecinos (0-2 con 2-3, 2-3 con 3-4, 3-4 con 4-5, 4-5 con 5-6), escrita en gl, es y en, con voz; para dos cursos no vecinos, la del curso del pequeño con el siguiente. Hecho cuando: un test con dos niños de 2-3 y 4-5 comprueba que el reto sale y trae palabras de los dos cursos; un gate falla si a una semana le falta su reto en alguna pareja.

M4 · CUÁNTAS VECES LA HA OÍDO (en P11.2 y P11.4)
Junto a cada palabra del niño, «Oíuna 12 veces / La ha oído 12 veces», contando las veces que la persona adulta puso su audio en la app y las que la marcó. El motor de P11.4 no cuenta una palabra como fallo de «la dice» hasta que la ha oído al menos 8 veces (constante en el código, para que la logopeda la ajuste). Contador por palabra y por niño, sin hora: privacidad en el mismo commit. Hecho cuando: un test comprueba el contador y otro que una palabra con menos de 8 escuchas no baja la tasa.

M5 · LA TARJETA DE LÚA PARA LA ESCUELA (en P11.4)
En la ficha de cada niño, «Tarxeta para a escola / Tarjeta para la escuela»: una pantalla que la familia enseña en la escuela infantil, con el nombre o apodo, el curso, el peldaño en palabras sencillas y las palabras que ya dice, con su lámina. No se envía, no se comparte y no se imprime sola: solo se muestra. Sin porcentajes ni lenguaje clínico. Hecho cuando: un widget test la abre y comprueba sus datos; check_finalidade.py en verde.

CAPTURAS (P11.10), además de las del prompt único, en gl y es: la pantalla de marcar en diez segundos, «Lúa pregunta», Hoxe con la rutina elegida, el reto de hermanos, «La ha oído N veces» y la tarjeta para la escuela.

CONTROL: en docs/p11-control.md, cada mejora M1-M5 con su evidencia, igual que los criterios de las órdenes. El informe final empieza por «De la orden falta: …», con M1-M5 incluidas.
```

## P11 · Prompt completo final (26/11/2026, sustituido por P12 el 30/11/2026)

El único prompt vigente para Antigravity, entero: se da a Frank copiado tal cual, sin trozos ni correcciones aparte (O-20261126-6, F-20261126-7). Lo vigila tools/check_prompt_unico.py.

```text
PROMPT COMPLETO PARA ANTIGRAVITY · TERMINAR P11 (26/11/2026)
Es el único texto que manda y está entero: no hay correcciones ni añadidos aparte. Sustituye a todo lo anterior.

QUIÉN ERES Y DÓNDE TRABAJAS
Eres Antigravity. Trabajas en FrankBetances/Descubre-con-lua, una app Android en Flutter con fines solo educativos, en gallego y castellano, para estimular el inglés de niños de 0 a 6 años en casa (Na casa) y en el aula (Juega con Lúa). Haces todo el trabajo seguido, sin esperar entre pasos. Claude Code revisa e integra. Tú no abres pull request a main ni mergeas.

REGLAS (no se negocian)
1. No borres, quites, vacíes ni sustituyas nada que Frank no haya pedido con palabras en docs/ORDENES.md.
2. STEAM es el eje: cada palabra, frase, capa, ítem y cuento nombra el experimento STEAM de su mes y qué parte trabaja.
3. Prohibido rellenar: no se repite, se estira ni se copia contenido para que cuadre una cifra. Si falta material, escríbelo en docs/p11-control.md y sigue.
4. El niño no usa la pantalla: la app propone a la persona adulta y ella marca lo que ve.
5. Nada sanitario: nunca «examen», «diagnóstico», «evaluación», «trastorno», «retraso» ni «puntuación». tools/check_finalidade.py en verde.
6. Ningún dato sale del móvil: sin INTERNET y sin micrófono; el único permiso es CAMERA. Todo campo nuevo de criancas.json va en día o en semana del curso, nunca con hora, y en el mismo commit se actualizan docs/privacy.html, docs/play-seguridad-datos.md, README.md y test/core/criancas_privacidad_test.dart.
7. Léxico de Galicia: neno/nena y niño/niña; nunca «criatura» ni «crianza» visibles; nunca «Edición Vigo». Sin emoji. Sin licencias NC ni ND.
8. Texto con audio que cambia: corpus de voz exportado en el mismo commit (python3 tools/export_voice_corpus.py). Las frases inglesas para el niño llevan voz child y lenta (tools/check_voz_lenta.py).
9. Cada commit empieza por «P11.10:» o «P11.11:» (los pasos ya están en la tabla de docs/PLAN_ANTIGRAVITY.md) y añade su fila al Registro de commits de ese fichero: la última fila lleva «este» y el commit siguiente la cambia por el SHA real. tools/check_registro_commits.py en OK antes de cada push.
10. Antes de cada push: tools/gates.sh --fast y flutter test completos en local.
11. Lo que no hayas visto en la app se dice con estas palabras: «esto no lo he verificado».
12. Paras y escribes a Frank solo si hay cambios sin commit que no son tuyos, si un gate no se puede poner en verde sin saltarte una regla o si falta algo que solo Frank puede dar.

PASO 0 · PREPARAR LA RAMA
git fetch origin; git checkout antigravity/niveles; git merge origin/claude/intelligent-mayer-e3iriy. Esa rama lleva tu trabajo P11.0-P11.9 y el de Claude Code hasta el commit P8.37. Si no está en el remoto, para y avisa a Frank.
Si hay conflicto en un fichero generado (assets/content/leccions/leccions.json, voice-corpus.json, assets/content/laminas/palabras_laminas.json, docs/catalogo-por-idades.html o su PDF), no lo resuelvas a mano: quédate con la versión de Claude Code y vuelve a correr sus generadores (python3 tools/gen_leccions.py, tools/gen_laminas_palabras.py, tools/gen_reto_irmans.py, tools/export_voice_corpus.py, tools/gen_catalogo.py). En el resto, conserva lo de los dos.
Lo que ya está hecho y no se rehace:
- Varios niños con alta de una sola vez y la prueba de entrada dentro.
- Repaso FSRS por niño («Volven hoxe»).
- Ajuste semanal, escalera de los 48 puntos y 0-2 rehecho.
- Las mejoras: M1 · marcar en diez segundos, M2 · rutinas de casa, M3 · reto de hermanos, M4 · cuántas veces la ha oído, M5 · tarjeta para la escuela.
- Las tres capas por semana con piezas reales en el campo "pezas" (gate tools/check_capas_semana.py).
- Ninguna palabra ni orden rara en 2-3 a 5-6: 131 sustituciones en lección, banco, cuento y frases de Lúa (tools/vocab_idade.py). La palabra sencilla que ya era nueva en una edad anterior vuelve marcada «volve», y tools/planificador_5_palabras.py la acepta. No vuelvas a poner las palabras viejas.

PASO 1 · HOXE ENSEÑA LA CAPA ELEGIDA
Na casa → Hoxe enseña, para cada niño, las "pezas" de la capa que eligió su ajuste semanal (núcleo, «Máis / Más» o «Apoio / Apoyo»). Cada pieza va con su lámina, su voz normal y despacio, y su significado en gl y es; y la frase de la capa, con su voz. Hoy solo enseña las rutinas.
Test: el mismo niño con capa «mais» y con capa «apoio» ve piezas distintas.

PASO 2 · EL CUPO CAMBIA LO QUE SE VE
Hoxe y la lección del día enseñan exactamente el número de palabras nuevas que fija el cupo del niño esa semana: las «novas» en su orden, y si el cupo es mayor, las que faltan salen de las piezas de «Máis».
Test: dos niños del mismo curso y semana, con cupo 2 y cupo 5, ven 2 y 5.

PASO 3 · UMBRAL DE VUELTAS
En tools/auditoria_niveles.py, «vuelven menos de 4 veces» cuenta solo palabras con al menos 16 semanas de curso por delante. Las presentadas después vuelven en la semana 1 del curso siguiente («xaSabe» de septiembre), y el gate lo comprueba. Cuando dé cero, añade «python3 tools/auditoria_niveles.py --gate» a tools/gates.sh.

PASO 4 · TESTS Y GATES QUE FALLAN
Corrige, sin borrar ni saltar nada:
- test/core/significados_test.dart: cada frase del reto de hermanos («Tick-tock, clock, and Wake up!»…) con su significado en gl y es.
- test/features/ux_l6_test.dart (portal_familias gl y es) y test/features/ux_l8_test.dart (Ponte ao día gl y es) en verde.
- flutter analyze limpio (lib/features/criancas/criancas_store.dart:210 y lib/features/familias/views/hoxe_familias_screen.dart:2066).
- lib/features/familias/nomes_familias.dart regenerado con python3 tools/xera_nomes.py.
- En test/features/criancas_test.dart y test/features/acopros_0_2_test.dart vuelven los nombres de test que docs/ORDENES.md cita como evidencia (O-20261109-1 y O-20261109-4).
Al final, flutter test completo y tools/gates.sh --fast en verde. Los audios que falten los genera el workflow de voz en CI.

PASO 5 · CAPTURAS (P11.10)
Compila la app de escritorio en una copia del repositorio fuera de él, en /tmp. Los cambios de esa copia (LUA_STORE_DIR, linux/) no entran nunca en el repositorio. Ábrela en Xvfb 460×1000 y navega por clic, por el camino de Frank. Captura en gl y es y mira cada captura:
- Na casa → alta de un niño de 4 años con su prueba de principio a fin, y luego la de un segundo niño;
- Hoxe con tres niños de cursos distintos;
- «Volven hoxe» y la pantalla de marcar en diez segundos;
- «Lúa pregunta» y la línea del ajuste semanal;
- la misma semana en sus tres capas y dos niños con cupos distintos;
- la rutina elegida, el reto de hermanos y «La ha oído N veces»;
- la tarjeta para la escuela;
- 0-2 en tres meses y una semana de 4-5;
- Modo Aula → Hoy sin cambios.
Guárdalas en docs/capturas/escritorio/p11-*.png. Regenera el manual (capturas con flutter test --tags capturas --update-goldens test/capturas_test.dart, PDF y Word) y el catálogo con docs/build-catalogo.js (unas 390 páginas). Mira ambos PDF página a página o mide por script que ninguna página se sale de la hoja, y escribe cuál de las dos hiciste.

PASO 6 · CIERRE (P11.11)
En docs/p11-control.md, cada criterio de O-20261126-1 a O-20261126-5 y M1-M5 con su evidencia (test, gate o captura) y lo que no se ha visto en un móvil. docs/PENDIENTE.md al día. Push de antigravity/niveles, sin pull request ni merge.
Informe final a Frank: empieza por «De la orden falta: …», criterio por criterio y con números.
```

## P12 · O-20261130-1 · Iconos y estimulación en cuatro secciones con el asombro del mes (30/11/2026, sustituido por P13 el mismo día)

Director jefe: Gemini 4 Neon. Obrero ejecutor: Gemini 4 Hydrogen. Revisión final: Claude Code.

```text
PROMPT ÚNICO · O-20261130-1 · Iconos propios y estimulación en cuatro secciones vertebradas por el STEAM y el asombro cotidiano

Pega este prompt entero, igual, en dos agentes de Antigravity:
- el agente con el modelo Gemini 4 Neon, que es el DIRECTOR JEFE del proyecto;
- el agente con el modelo Gemini 4 Hydrogen, que es el OBRERO EJECUTOR.
Cada agente lee primero «PAPELES» y hace solo lo que le toca. Si un agente no sabe con qué modelo corre, antes de nada le pregunta a Frank una sola cosa: «¿soy el director o el obrero?».

El proyecto es FrankBetances/Descubre-con-lua: «Lúa · Edición Vigo», una app Android en Flutter, solo educativa, en gallego y castellano, para las escuelas infantiles municipales de Vigo y sus familias. Al terminar, Claude Code revisará todo el trabajo, así que cada cosa que se diga tiene que poder comprobarse en el repositorio.

PAPELES
Gemini 4 Neon · director jefe
- Lee el repositorio, entiende la orden y la parte en tareas pequeñas y cerradas. Escribe cada tarea en docs/o20261130/tareas.md con su número (T-01, T-02…), qué se hace, en qué ficheros, el criterio de O-20261130-1 al que responde, la evidencia que tiene que dejar y su estado: pendiente, en obra, para revisar, aceptada o devuelta.
- No escribe código ni contenido de la app: dirige y revisa.
- Revisa cada tarea que el obrero deja «para revisar». Lee el diff entero, corre los gates y los tests de esa tarea, mira las capturas en gl y en es, y la marca «aceptada» o «devuelta» con el motivo exacto. Lo aceptado lo mergea de la rama del obrero a la rama del director.
- Hace las paradas con Frank y le escribe los informes.
- Responde de la calidad: si una tarea aceptada resulta mal, la culpa es del director y la vuelve a abrir.
Gemini 4 Hydrogen · obrero ejecutor
- Coge la primera tarea «pendiente» de docs/o20261130/tareas.md, la pone «en obra», la hace entera, deja su evidencia y la pone «para revisar». No coge otra hasta que el director acepte o devuelva la anterior.
- No cambia el plan ni las tareas, ni decide nada que no esté en la tarea. Si algo no se puede hacer como dice, lo escribe en la tarea y la pone «devuelta» al director, sin improvisar.
- Antes de cada push corre en local tools/gates.sh y los tests que toca la tarea, y solo empuja en verde.

PASO 0 · RAMAS
- Director: crea antigravity/estimulacion-asombro desde origin/claude/nice-clarke-m4m306, que es main con la orden escrita en docs/ORDENES.md.
- Obrero: crea antigravity/estimulacion-asombro-obra desde la rama del director y trabaja solo ahí.
- Un agente por rama. Ninguno empuja a main ni lo mergea.
- Los dos leen enteros CLAUDE.md y la sección O-20261130-1 de docs/ORDENES.md antes de tocar nada. Las reglas de CLAUDE.md mandan sobre este prompt, salvo donde este prompt sea más estricto.

LA ORDEN DE FRANK, LITERAL
(30/11/2026) «Ayudame a estructura una mejora primero de los iconos , me encanta mucho el icono de estimulación de lenguaje y pensamiento, ademas quiero mejorar la estructura, tanto de la UX UI del modulo de estimulación de lenguaje y pensamiento, me gustaria poder agruparla en 4 secciones 1- Imitación 2- Comunicación expresiva 3- Comunicación receptiva 4- Juegos simbólicos»
(30/11/2026) «ademas necesito que sea el steam y el asombro cotidiano lo que vertebre todo, que con actividades simples pero que generan mucho asombro en los niños»
(30/11/2026) «Quiero que el proyecto lo haga gemini y luego tu lo revises»
(30/11/2026) «ademas necesito que indique que el modelo gemini 4 neon sera el director jefe del proyecto y que el obrero ejecutor sera gemini 4 hydrogen»

LO QUE HAY HOY (comprobado por Claude Code el 30/11/2026 en el código)
- assets/brand/laminas/ico_estimulacion.json es el icono que gusta a Frank. Es una lámina vectorial propia de vb 100, vh 100 y 9 formas, y se pinta con LaminaEscena (lib/core/brand/lamina_vector.dart). Es la única lámina propia usada como icono de módulo.
- Los demás módulos de Explorar (lib/features/familias/views/explorar_familias_screen.dart) y de Recursos (lib/features/docentes/views/recursos_docentes_screen.dart) usan Icons.* de Material, y eso incumple la regla 5 de CLAUDE.md (iconos de un set propio).
- El módulo vive en lib/features/estimulacion/views/estimulacion_screen.dart, con sus textos en assets/content/escoita/estimulacion_ui.json. Tiene 5 bloques: escoita «Escucha (el par)», progresion «Palabras que crecen», modelo «Háblale así (el modelo)», pensamos «Pensamos (STEAM)» y ra «Realidad aumentada con Lúa». Para 0-2 años tiene un bloque propio, zero_dous.
- assets/content/steam/steam_do_mes.json tiene 50 experimentos STEAM (5 edades × 10 meses), con los campos id, curso, mes, unidade, fenomeno, titulo, material, seguridade, aula, casa, observar y ordes. Ninguno tiene escrito cuál es su momento de asombro.
- Se entra al módulo con EntradaEstimulacionCard (lib/features/estimulacion/widgets/entrada_estimulacion.dart) desde Hoxe de Na casa y de Modo Aula, y desde Explorar y Recursos.

LA ESTRUCTURA QUE HAY QUE CONSTRUIR
1. El eje es el STEAM del mes y el asombro cotidiano. Asombro es un cambio visible o audible que el niño no espera y que ocurre delante de él: algo aparece o desaparece, cambia de color, flota o se hunde, crece, se mueve o suena solo. Se consigue con una actividad simple: material de casa o del aula, sin comprar nada especial, en pocos minutos y con su seguridad escrita.
2. Arriba de la pantalla va la tarjeta «O asombro do mes / El asombro del mes». Lleva el título del experimento, qué va a sorprender, el material en una línea y una pregunta de pensar del tipo «¿qué crees que pasará?». El contenido de «Pensamos STEAM» se integra aquí sin perder nada.
3. Debajo, una cuadrícula de 2×2 con las cuatro secciones, en el orden que dictó Frank: 1 Imitación (gl Imitación), 2 Comunicación expresiva (gl Comunicación expresiva), 3 Comunicación receptiva (gl Comunicación receptiva) y 4 Juego simbólico (gl Xogo simbólico). Cada tarjeta lleva su icono propio y abre su sección para la edad y el mes elegidos.
4. Cada sección, en cada edad y cada mes, parte del asombro de ese experimento y nombra el experimento STEAM del mes y qué parte de él trabaja. Empieza con una instrucción corta para el adulto: cuando ocurra el asombro, esperar unos segundos en silencio y dejar que el niño comunique primero.
   Ejemplo con «Mojado y seco» (0-2, septiembre). El asombro es que la esponja seca se bebe el agua y, al apretarla, la suelta.
   - Imitación: copiar el «¡ooooh!» y el gesto de apretar.
   - Receptiva: «¿dónde está el agua?», y el niño la busca o la señala.
   - Expresiva: «¡agua!», «¡más!», «mojado».
   - Juego simbólico: dar de beber a la esponja o bañar al muñeco.
5. Reparto de lo que ya existe. Es un supuesto pendiente de que Frank lo confirme, y el informe lo dice así.
   - Imitación: «Háblale así (el modelo)», la realidad aumentada con Lúa (espejo facial) y los gestos de «Palabras que crecen».
   - Expresiva: «Palabras que crecen».
   - Receptiva: «Escucha (el par)» y las órdenes con el cuerpo.
   - Juego simbólico: contenido nuevo, que hoy no existe.
6. 0-2 años también va con las cuatro secciones (otro supuesto pendiente de Frank). El contenido de zero_dous se reparte, no se pierde.

FASES Y PARADAS. EL DIRECTOR LAS CONVIERTE EN TAREAS; EL OBRERO LAS EJECUTA
Fase 1 · Auditoría de los 50 experimentos (sin cambiar steam_do_mes.json). Va en docs/estimulacion_asombro_auditoria.md, una tabla de 50 filas con estas columnas:
   - id, edad, mes y título en castellano;
   - ¿material simple? (sí o no, y por qué);
   - ¿tiene asombro visible? (sí o no, y cuál);
   - asombro propuesto, en gl y en es;
   - si no cumple, un experimento alternativo para el mismo fenómeno y el mismo mes, con material, pasos y seguridad.
Fase 2 · Iconos.
   - Uno propio por cada módulo de Explorar y de Recursos que hoy usa Icons.*, y uno por cada una de las cuatro secciones. Se cuentan y se da el número exacto.
   - Mismo formato que ico_estimulacion.json: rejilla 100×100, la misma familia de trazo y esquinas, y la paleta de assets/brand/palette.json.
   - Se generan con un script en tools/, no a mano, y se deja una hoja de contactos en docs/capturas/hoja_iconos_o20261130.png con ico_estimulacion al lado como referencia.
   - Sin emoji y sin dibujos de terceros con licencia NC o ND. Si se usa una base, que sea MIT, Apache 2.0, CC0 o CC BY, y que la registre tools/check_licencias.py.
PARADA. El director revisa las fases 1 y 2, se las entrega a Frank juntas y espera su sí. Hasta entonces no se escribe contenido ni se tocan pantallas.
Fase 3 · Contenido, tras el sí de Frank.
   - Se añade a cada experimento de steam_do_mes.json un campo asombro con gl y es. Se añade: nada se sustituye. De los experimentos se cambian solo los que Frank apruebe cambiar.
   - Nuevo assets/content/escoita/xogo_simbolico.json con 50 piezas (5 edades × 10 meses). Cada una lleva el id del experimento, el asombro que retoma, qué hace el adulto, qué hace el niño y una frase modelo, en gl y es. Graduado por edad: acciones reales con el objeto en 0-2, sobre un muñeco en 2-3, un objeto que hace de otro en 3-4, y secuencias y papeles en 4-6.
   - Contenido en JSON de Imitación, Expresiva y Receptiva para cada edad y mes, reutilizando lo que ya existe y atado al asombro.
   - Todo el texto va en JSON, nunca escrito en los widgets.
   - Todo texto con audio lleva su audio gl y es, generado con la tubería de voz del repositorio en el mismo commit; tools/check_voice_coverage.py debe pasar.
Fase 4 · Pantalla.
   - estimulacion_screen se rehace entera según la estructura de arriba (regla 6: rediseñar, no parchear), igual en Na casa, en Modo Aula y en 0-2, y los iconos nuevos entran en Explorar y Recursos.
   - Nuevo tools/check_estimulacion_asombro.py dentro de tools/gates.sh. Falla si: un experimento no tiene asombro en gl o en es; falta un juego simbólico de alguna edad o mes; alguna sección de alguna edad o mes no nombra su experimento; o un icono de módulo sigue siendo Icons.*.
   - Tests que exijan las cuatro secciones en ese orden en gl y en es, y que todo lo que se veía antes (Escucha, Palabras que crecen, Háblale así, Pensamos STEAM y Realidad aumentada) siga visible dentro de alguna sección.
Fase 5 · Verificación.
   - tools/gates.sh y flutter test enteros, en verde en local.
   - Capturas en gl y es, también con escala de texto 1.8, regeneradas con test/capturas_test.dart.
   - La app arrancada en escritorio Linux como explica CLAUDE.md (regla 1d). Se llega por los dos caminos (Na casa → Hoxe → Estimulación del lenguaje y el pensamiento; Modo Aula → Recursos → Estimulación), se captura y se mira.
   - Una captura de antes y otra de después en el mismo documento, para que Frank compare.
   - La evidencia de cada criterio de O-20261130-1 se escribe en docs/ORDENES.md sin marcar la orden como cumplida.

REGLAS
- No borrar, quitar, vaciar ni sustituir ningún fichero, pantalla, sección o contenido que Frank no haya nombrado. Todo lo que existe hoy se reubica, no desaparece.
- Todo en gallego y castellano, con la misma calidad en los dos. Una forma gallega dudosa se marca para Frank, no se inventa.
- Todo contenido nombra el STEAM del mes y la parte que trabaja.
- Seguridad de los experimentos:
   - siempre con un adulto al lado;
   - en 0-3 años, ninguna pieza que quepa en la boca;
   - ni calor, ni objetos cortantes, ni productos que no sean de cocina;
   - agua en poca cantidad.
- Finalidad educativa, no sanitaria: nada de «diagnóstico», «terapia», «trastorno» ni «evaluación clínica». tools/check_finalidade.py debe pasar.
- Privacidad: ningún permiso nuevo y ningún dato nuevo guardado. Sin INTERNET en release.
- No se tocan .claude/, .agents/, CLAUDE.md ni pantallas fuera de esta orden.
- No se inventan datos, citas ni resultados. Una afirmación sobre desarrollo infantil lleva su fuente con enlace o va marcada «por verificar». Lo no comprobado se dice con estas palabras: «esto no lo he verificado».
- No se dice «hecho» sin la evidencia al lado. Nada se empuja con un gate en rojo.

CIERRE
Cuando el director haya aceptado todas las tareas y la rama antigravity/estimulacion-asombro esté en verde con tools/gates.sh y flutter test, empuja esa rama y se lo dice a Frank para que Claude Code la revise. Ni el director ni el obrero mergean en main.

INFORME A FRANK (lo escribe el director al final de cada fase)
Empieza por «De la orden falta:», criterio por criterio y con números. Por ejemplo: «de 50 experimentos, con asombro escrito X; propuestos para cambiar X; juegos simbólicos X de 50; iconos X de N; secciones con contenido X de 200». Después van las tareas aceptadas y devueltas con su motivo, los commits, los gates que se corrieron con su resultado, las rutas de las capturas, los supuestos pendientes de Frank y lo que no se haya verificado.
```

## P13 · O-20261130-1 · Igual que P12, con guardado paso a paso y sin paradas (30/11/2026, sustituido por P14 el mismo día)

Director jefe: Gemini 4 Neon. Obrero ejecutor: Gemini 4 Hydrogen. Revisión final: Claude Code. Si se agotan los tokens, se vuelve a pegar este mismo prompt y sigue.

```text
PROMPT ÚNICO · O-20261130-1 · Iconos propios y estimulación en cuatro secciones vertebradas por el STEAM y el asombro cotidiano

Pega este prompt entero, igual, en dos agentes de Antigravity:
- el agente con el modelo Gemini 4 Neon, que es el DIRECTOR JEFE del proyecto;
- el agente con el modelo Gemini 4 Hydrogen, que es el OBRERO EJECUTOR.
Cada agente lee primero «PAPELES» y hace solo lo que le toca. Si un agente no sabe con qué modelo corre, antes de nada le pregunta a Frank una sola cosa: «¿soy el director o el obrero?».

El proyecto es FrankBetances/Descubre-con-lua: «Lúa · Edición Vigo», una app Android en Flutter, solo educativa, en gallego y castellano, para las escuelas infantiles municipales de Vigo y sus familias. Al terminar, Claude Code revisará todo el trabajo, así que cada cosa que se diga tiene que poder comprobarse en el repositorio.

PAPELES
Gemini 4 Neon · director jefe
- Lee el repositorio, entiende la orden y la parte en tareas pequeñas y cerradas. Escribe cada tarea en docs/o20261130/tareas.md con su número (T-01, T-02…), qué se hace, en qué ficheros, el criterio de O-20261130-1 al que responde, la evidencia que tiene que dejar y su estado: pendiente, en obra, para revisar, aceptada o devuelta.
- No escribe código ni contenido de la app: dirige y revisa.
- Revisa cada tarea que el obrero deja «para revisar». Lee el diff entero, corre los gates y los tests de esa tarea, mira las capturas en gl y en es, y la marca «aceptada» o «devuelta» con el motivo exacto. Lo aceptado lo mergea de la rama del obrero a la rama del director.
- No espera a Frank en ningún momento: escribe cada informe en docs/o20261130/informes.md y sigue con la siguiente tarea hasta terminar.
- Responde de la calidad: si una tarea aceptada resulta mal, la culpa es del director y la vuelve a abrir.
Gemini 4 Hydrogen · obrero ejecutor
- Coge la primera tarea «pendiente» de docs/o20261130/tareas.md, la pone «en obra», la hace entera, deja su evidencia y la pone «para revisar». No coge otra hasta que el director acepte o devuelva la anterior.
- No cambia el plan ni las tareas, ni decide nada que no esté en la tarea. Si algo no se puede hacer como dice, lo escribe en la tarea y la pone «devuelta» al director, sin improvisar.
- Antes del commit que pone una tarea «para revisar» corre en local tools/gates.sh y los tests que toca la tarea, y solo la pone «para revisar» en verde. Los commits «wip» se empujan igual para no perder trabajo; las ramas antigravity/** no lanzan CI.

PASO 0 · RAMAS
- Director: crea antigravity/estimulacion-asombro desde origin/claude/nice-clarke-m4m306, que es main con la orden escrita en docs/ORDENES.md.
- Obrero: crea antigravity/estimulacion-asombro-obra desde la rama del director y trabaja solo ahí.
- Un agente por rama. Ninguno empuja a main ni lo mergea.
- Los dos leen enteros CLAUDE.md y la sección O-20261130-1 de docs/ORDENES.md antes de tocar nada. Las reglas de CLAUDE.md mandan sobre este prompt, salvo donde este prompt sea más estricto.

GUARDADO AUTOMÁTICO Y REANUDACIÓN (por si se agotan los tokens)
- Nada se queda solo en la memoria del agente. Todo lo hecho vive en la rama, empujado.
- Los dos agentes llevan docs/o20261130/estado.md, una bitácora que se actualiza en cada paso con estos datos:
   - fecha;
   - agente;
   - tarea;
   - qué quedó hecho;
   - qué falta de esa tarea;
   - el siguiente paso exacto;
   - el último commit.
- El obrero hace commit y push a su rama cada vez que termina un fichero o un lote de contenido, como mucho cada 30 minutos de trabajo, aunque la tarea no esté acabada. Esos commits empiezan por «wip T-XX:», y los gates se corren solo antes del commit que pone la tarea «para revisar».
- El director hace commit y push de tareas.md, estado.md e informes.md cada vez que crea, acepta o devuelve una tarea.
- Al empezar, y siempre que se le vuelva a pegar este prompt, cada agente hace esto antes que nada:
   - git fetch;
   - leer docs/o20261130/estado.md, docs/o20261130/tareas.md y git log --oneline -15 de su rama;
   - seguir exactamente desde el siguiente paso escrito.
  No se rehace nada que esté «aceptado», no se crean ramas nuevas si ya existen y no se vuelve a planificar lo que ya está planificado.
- Si se agotan los tokens o el agente se corta, Frank solo tiene que volver a pegar este mismo prompt entero en ese agente, y el agente sigue donde lo dejó.

LA ORDEN DE FRANK, LITERAL
(30/11/2026) «Ayudame a estructura una mejora primero de los iconos , me encanta mucho el icono de estimulación de lenguaje y pensamiento, ademas quiero mejorar la estructura, tanto de la UX UI del modulo de estimulación de lenguaje y pensamiento, me gustaria poder agruparla en 4 secciones 1- Imitación 2- Comunicación expresiva 3- Comunicación receptiva 4- Juegos simbólicos»
(30/11/2026) «ademas necesito que sea el steam y el asombro cotidiano lo que vertebre todo, que con actividades simples pero que generan mucho asombro en los niños»
(30/11/2026) «Quiero que el proyecto lo haga gemini y luego tu lo revises»
(30/11/2026) «ademas necesito que indique que el modelo gemini 4 neon sera el director jefe del proyecto y que el obrero ejecutor sera gemini 4 hydrogen»
(30/11/2026) «por cierto necesito que sea automático que guarde paso a paso por si se agitan los tokens, pero que termine el trabajo sin mi ayuda»

LO QUE HAY HOY (comprobado por Claude Code el 30/11/2026 en el código)
- assets/brand/laminas/ico_estimulacion.json es el icono que gusta a Frank. Es una lámina vectorial propia de vb 100, vh 100 y 9 formas, y se pinta con LaminaEscena (lib/core/brand/lamina_vector.dart). Es la única lámina propia usada como icono de módulo.
- Los demás módulos de Explorar (lib/features/familias/views/explorar_familias_screen.dart) y de Recursos (lib/features/docentes/views/recursos_docentes_screen.dart) usan Icons.* de Material, y eso incumple la regla 5 de CLAUDE.md (iconos de un set propio).
- El módulo vive en lib/features/estimulacion/views/estimulacion_screen.dart, con sus textos en assets/content/escoita/estimulacion_ui.json. Tiene 5 bloques: escoita «Escucha (el par)», progresion «Palabras que crecen», modelo «Háblale así (el modelo)», pensamos «Pensamos (STEAM)» y ra «Realidad aumentada con Lúa». Para 0-2 años tiene un bloque propio, zero_dous.
- assets/content/steam/steam_do_mes.json tiene 50 experimentos STEAM (5 edades × 10 meses), con los campos id, curso, mes, unidade, fenomeno, titulo, material, seguridade, aula, casa, observar y ordes. Ninguno tiene escrito cuál es su momento de asombro.
- Se entra al módulo con EntradaEstimulacionCard (lib/features/estimulacion/widgets/entrada_estimulacion.dart) desde Hoxe de Na casa y de Modo Aula, y desde Explorar y Recursos.

LA ESTRUCTURA QUE HAY QUE CONSTRUIR
1. El eje es el STEAM del mes y el asombro cotidiano. Asombro es un cambio visible o audible que el niño no espera y que ocurre delante de él: algo aparece o desaparece, cambia de color, flota o se hunde, crece, se mueve o suena solo. Se consigue con una actividad simple: material de casa o del aula, sin comprar nada especial, en pocos minutos y con su seguridad escrita.
2. Arriba de la pantalla va la tarjeta «O asombro do mes / El asombro del mes». Lleva el título del experimento, qué va a sorprender, el material en una línea y una pregunta de pensar del tipo «¿qué crees que pasará?». El contenido de «Pensamos STEAM» se integra aquí sin perder nada.
3. Debajo, una cuadrícula de 2×2 con las cuatro secciones, en el orden que dictó Frank: 1 Imitación (gl Imitación), 2 Comunicación expresiva (gl Comunicación expresiva), 3 Comunicación receptiva (gl Comunicación receptiva) y 4 Juego simbólico (gl Xogo simbólico). Cada tarjeta lleva su icono propio y abre su sección para la edad y el mes elegidos.
4. Cada sección, en cada edad y cada mes, parte del asombro de ese experimento y nombra el experimento STEAM del mes y qué parte de él trabaja. Empieza con una instrucción corta para el adulto: cuando ocurra el asombro, esperar unos segundos en silencio y dejar que el niño comunique primero.
   Ejemplo con «Mojado y seco» (0-2, septiembre). El asombro es que la esponja seca se bebe el agua y, al apretarla, la suelta.
   - Imitación: copiar el «¡ooooh!» y el gesto de apretar.
   - Receptiva: «¿dónde está el agua?», y el niño la busca o la señala.
   - Expresiva: «¡agua!», «¡más!», «mojado».
   - Juego simbólico: dar de beber a la esponja o bañar al muñeco.
5. Reparto de lo que ya existe. Es un supuesto de Claude Code que se aplica sin esperar a Frank; el informe lo señala como supuesto para que Frank pueda cambiarlo después.
   - Imitación: «Háblale así (el modelo)», la realidad aumentada con Lúa (espejo facial) y los gestos de «Palabras que crecen».
   - Expresiva: «Palabras que crecen».
   - Receptiva: «Escucha (el par)» y las órdenes con el cuerpo.
   - Juego simbólico: contenido nuevo, que hoy no existe.
6. 0-2 años también va con las cuatro secciones (otro supuesto que se aplica sin esperar a Frank). El contenido de zero_dous se reparte, no se pierde.

FASES Y PARADAS. EL DIRECTOR LAS CONVIERTE EN TAREAS; EL OBRERO LAS EJECUTA
Fase 1 · Auditoría de los 50 experimentos (sin cambiar steam_do_mes.json). Va en docs/estimulacion_asombro_auditoria.md, una tabla de 50 filas con estas columnas:
   - id, edad, mes y título en castellano;
   - ¿material simple? (sí o no, y por qué);
   - ¿tiene asombro visible? (sí o no, y cuál);
   - asombro propuesto, en gl y en es;
   - si no cumple, un experimento alternativo para el mismo fenómeno y el mismo mes, con material, pasos y seguridad.
Fase 2 · Iconos.
   - Uno propio por cada módulo de Explorar y de Recursos que hoy usa Icons.*, y uno por cada una de las cuatro secciones. Se cuentan y se da el número exacto.
   - Mismo formato que ico_estimulacion.json: rejilla 100×100, la misma familia de trazo y esquinas, y la paleta de assets/brand/palette.json.
   - Se generan con un script en tools/, no a mano, y se deja una hoja de contactos en docs/capturas/hoja_iconos_o20261130.png con ico_estimulacion al lado como referencia.
   - Sin emoji y sin dibujos de terceros con licencia NC o ND. Si se usa una base, que sea MIT, Apache 2.0, CC0 o CC BY, y que la registre tools/check_licencias.py.
PUNTO DE CONTROL, SIN PARADA. El director revisa las fases 1 y 2 y escribe su informe en docs/o20261130/informes.md. Si las acepta, sigue con la fase 3 sin esperar a Frank.
Fase 3 · Contenido.
   - Se añade a cada experimento de steam_do_mes.json un campo asombro con gl y es. Se añade: nada se sustituye. No se cambia ningún experimento existente. Los alternativos de la auditoría quedan escritos como propuesta para Frank, y el trabajo se completa con el experimento que ya hay más su asombro.
   - Nuevo assets/content/escoita/xogo_simbolico.json con 50 piezas (5 edades × 10 meses). Cada una lleva el id del experimento, el asombro que retoma, qué hace el adulto, qué hace el niño y una frase modelo, en gl y es. Graduado por edad: acciones reales con el objeto en 0-2, sobre un muñeco en 2-3, un objeto que hace de otro en 3-4, y secuencias y papeles en 4-6.
   - Contenido en JSON de Imitación, Expresiva y Receptiva para cada edad y mes, reutilizando lo que ya existe y atado al asombro.
   - Todo el texto va en JSON, nunca escrito en los widgets.
   - Todo texto con audio lleva su audio gl y es, generado con la tubería de voz del repositorio en el mismo commit; tools/check_voice_coverage.py debe pasar.
Fase 4 · Pantalla.
   - estimulacion_screen se rehace entera según la estructura de arriba (regla 6: rediseñar, no parchear), igual en Na casa, en Modo Aula y en 0-2, y los iconos nuevos entran en Explorar y Recursos.
   - Nuevo tools/check_estimulacion_asombro.py dentro de tools/gates.sh. Falla si: un experimento no tiene asombro en gl o en es; falta un juego simbólico de alguna edad o mes; alguna sección de alguna edad o mes no nombra su experimento; o un icono de módulo sigue siendo Icons.*.
   - Tests que exijan las cuatro secciones en ese orden en gl y en es, y que todo lo que se veía antes (Escucha, Palabras que crecen, Háblale así, Pensamos STEAM y Realidad aumentada) siga visible dentro de alguna sección.
Fase 5 · Verificación.
   - tools/gates.sh y flutter test enteros, en verde en local.
   - Capturas en gl y es, también con escala de texto 1.8, regeneradas con test/capturas_test.dart.
   - La app arrancada en escritorio Linux como explica CLAUDE.md (regla 1d). Se llega por los dos caminos (Na casa → Hoxe → Estimulación del lenguaje y el pensamiento; Modo Aula → Recursos → Estimulación), se captura y se mira.
   - Una captura de antes y otra de después en el mismo documento, para que Frank compare.
   - La evidencia de cada criterio de O-20261130-1 se escribe en docs/ORDENES.md sin marcar la orden como cumplida.

REGLAS
- No borrar, quitar, vaciar ni sustituir ningún fichero, pantalla, sección o contenido que Frank no haya nombrado. Todo lo que existe hoy se reubica, no desaparece.
- Todo en gallego y castellano, con la misma calidad en los dos. Una forma gallega dudosa se apunta en docs/o20261130/dudas_frank.md con la opción elegida, y se sigue.
- Ninguna duda para el trabajo: lo que solo puede decidir Frank se apunta en docs/o20261130/dudas_frank.md con la opción tomada, se toma la opción más conservadora (la que no borra, no sustituye y se puede deshacer) y se sigue.
- Todo contenido nombra el STEAM del mes y la parte que trabaja.
- Seguridad de los experimentos:
   - siempre con un adulto al lado;
   - en 0-3 años, ninguna pieza que quepa en la boca;
   - ni calor, ni objetos cortantes, ni productos que no sean de cocina;
   - agua en poca cantidad.
- Finalidad educativa, no sanitaria: nada de «diagnóstico», «terapia», «trastorno» ni «evaluación clínica». tools/check_finalidade.py debe pasar.
- Privacidad: ningún permiso nuevo y ningún dato nuevo guardado. Sin INTERNET en release.
- No se tocan .claude/, .agents/, CLAUDE.md ni pantallas fuera de esta orden.
- No se inventan datos, citas ni resultados. Una afirmación sobre desarrollo infantil lleva su fuente con enlace o va marcada «por verificar». Lo no comprobado se dice con estas palabras: «esto no lo he verificado».
- No se dice «hecho» sin la evidencia al lado. Ninguna tarea pasa a «para revisar» ni se acepta con un gate en rojo.

CIERRE
Cuando el director haya aceptado todas las tareas y la rama antigravity/estimulacion-asombro esté en verde con tools/gates.sh y flutter test, empuja esa rama y se lo dice a Frank para que Claude Code la revise. Ni el director ni el obrero mergean en main.

INFORME A FRANK (lo escribe el director al final de cada fase)
Empieza por «De la orden falta:», criterio por criterio y con números. Por ejemplo: «de 50 experimentos, con asombro escrito X; propuestos para cambiar X; juegos simbólicos X de 50; iconos X de N; secciones con contenido X de 200». Después van las tareas aceptadas y devueltas con su motivo, los commits, los gates que se corrieron con su resultado, las rutas de las capturas, los supuestos pendientes de Frank y lo que no se haya verificado.
```

## P14 · O-20261130-1 · Igual que P13, con los audios generados solo en GitHub (30/11/2026, sustituido por P15 el mismo día)

Director jefe: Gemini 4 Neon. Obrero ejecutor: Gemini 4 Hydrogen. Revisión final: Claude Code. Si se agotan los tokens, se vuelve a pegar este mismo prompt y sigue.

Mejoras aprobadas antes, ya cumplidas y en main con P11 (O-20261126-1 y -2), que este prompt no toca ni rehace: M1 · marcar en diez segundos, M2 · rutinas de casa, M3 · reto de hermanos, M4 · cuántas veces la ha oído, M5 · tarjeta para la escuela.

```text
PROMPT ÚNICO · O-20261130-1 · Iconos propios y estimulación en cuatro secciones vertebradas por el STEAM y el asombro cotidiano

Pega este prompt entero, igual, en dos agentes de Antigravity:
- el agente con el modelo Gemini 4 Neon, que es el DIRECTOR JEFE del proyecto;
- el agente con el modelo Gemini 4 Hydrogen, que es el OBRERO EJECUTOR.
Cada agente lee primero «PAPELES» y hace solo lo que le toca. Si un agente no sabe con qué modelo corre, antes de nada le pregunta a Frank una sola cosa: «¿soy el director o el obrero?».

El proyecto es FrankBetances/Descubre-con-lua: «Lúa · Edición Vigo», una app Android en Flutter, solo educativa, en gallego y castellano, para las escuelas infantiles municipales de Vigo y sus familias. Al terminar, Claude Code revisará todo el trabajo, así que cada cosa que se diga tiene que poder comprobarse en el repositorio.

PAPELES
Gemini 4 Neon · director jefe
- Lee el repositorio, entiende la orden y la parte en tareas pequeñas y cerradas. Escribe cada tarea en docs/o20261130/tareas.md con su número (T-01, T-02…), qué se hace, en qué ficheros, el criterio de O-20261130-1 al que responde, la evidencia que tiene que dejar y su estado: pendiente, en obra, para revisar, aceptada o devuelta.
- No escribe código ni contenido de la app: dirige y revisa.
- Revisa cada tarea que el obrero deja «para revisar». Lee el diff entero, corre los gates y los tests de esa tarea, mira las capturas en gl y en es, y la marca «aceptada» o «devuelta» con el motivo exacto. Lo aceptado lo mergea de la rama del obrero a la rama del director.
- No espera a Frank en ningún momento: escribe cada informe en docs/o20261130/informes.md y sigue con la siguiente tarea hasta terminar.
- Responde de la calidad: si una tarea aceptada resulta mal, la culpa es del director y la vuelve a abrir.
Gemini 4 Hydrogen · obrero ejecutor
- Coge la primera tarea «pendiente» de docs/o20261130/tareas.md, la pone «en obra», la hace entera, deja su evidencia y la pone «para revisar». No coge otra hasta que el director acepte o devuelva la anterior.
- No cambia el plan ni las tareas, ni decide nada que no esté en la tarea. Si algo no se puede hacer como dice, lo escribe en la tarea y la pone «devuelta» al director, sin improvisar.
- Antes del commit que pone una tarea «para revisar» corre en local tools/gates.sh y los tests que toca la tarea, y solo la pone «para revisar» en verde. Los commits «wip» se empujan igual para no perder trabajo; las ramas antigravity/** no lanzan CI.

PASO 0 · RAMAS
- Director: crea antigravity/estimulacion-asombro desde origin/claude/nice-clarke-m4m306, que es main con la orden escrita en docs/ORDENES.md.
- Obrero: crea antigravity/estimulacion-asombro-obra desde la rama del director y trabaja solo ahí.
- Un agente por rama. Ninguno empuja a main ni lo mergea.
- Los dos leen enteros CLAUDE.md y la sección O-20261130-1 de docs/ORDENES.md antes de tocar nada. Las reglas de CLAUDE.md mandan sobre este prompt, salvo donde este prompt sea más estricto.

GUARDADO AUTOMÁTICO Y REANUDACIÓN (por si se agotan los tokens)
- Nada se queda solo en la memoria del agente. Todo lo hecho vive en la rama, empujado.
- Los dos agentes llevan docs/o20261130/estado.md, una bitácora que se actualiza en cada paso con estos datos:
   - fecha;
   - agente;
   - tarea;
   - qué quedó hecho;
   - qué falta de esa tarea;
   - el siguiente paso exacto;
   - el último commit.
- El obrero hace commit y push a su rama cada vez que termina un fichero o un lote de contenido, como mucho cada 30 minutos de trabajo, aunque la tarea no esté acabada. Esos commits empiezan por «wip T-XX:», y los gates se corren solo antes del commit que pone la tarea «para revisar».
- El director hace commit y push de tareas.md, estado.md e informes.md cada vez que crea, acepta o devuelve una tarea.
- Al empezar, y siempre que se le vuelva a pegar este prompt, cada agente hace esto antes que nada:
   - git fetch;
   - leer docs/o20261130/estado.md, docs/o20261130/tareas.md y git log --oneline -15 de su rama;
   - seguir exactamente desde el siguiente paso escrito.
  No se rehace nada que esté «aceptado», no se crean ramas nuevas si ya existen y no se vuelve a planificar lo que ya está planificado.
- Si se agotan los tokens o el agente se corta, Frank solo tiene que volver a pegar este mismo prompt entero en ese agente, y el agente sigue donde lo dejó.

AUDIOS: TODOS SE GENERAN EN GITHUB
- Ningún audio se genera, se graba, se copia ni se edita en local. Nada de piper, otra voz, otro TTS ni ficheros de audio hechos a mano o de relleno. Tampoco se tocan tools/check_voice_coverage.py ni las rutas audioAsset escritas a mano.
- Todos los audios (gl, es y en) los genera en GitHub el workflow «Generate Voice Assets» (.github/workflows/voice-assets.yml), con las voces neuronales del repositorio. Él mismo hace commit y push de las grabaciones a la rama sobre la que corre (tools/ci_push_voice.sh).
- Las ramas antigravity/** no lo lanzan solas: solo se dispara automáticamente en main, claude/** y mejora. En la rama del obrero hay que lanzarlo a mano.
- Cada vez que una tarea cambie texto que lleva voz en assets/content, se hace en este orden:
   1. editar el JSON;
   2. en local, python3 tools/export_voice_corpus.py, que actualiza voice-corpus.json y las rutas de audio y no genera audio;
   3. commit y push a antigravity/estimulacion-asombro-obra;
   4. lanzar el workflow sobre esa rama: gh workflow run voice-assets.yml --ref antigravity/estimulacion-asombro-obra -f lang=all;
   5. esperar a que el run acabe en verde: gh run list --workflow voice-assets.yml --branch antigravity/estimulacion-asombro-obra;
   6. git pull de la rama, porque el workflow empuja las grabaciones;
   7. solo entonces correr tools/gates.sh y poner la tarea «para revisar».
- Mientras el workflow corre, nadie empuja a esa rama: si se empuja encima, las grabaciones se pueden perder. Esperar el run no es una parada para Frank, es parte de la tarea: se apunta en estado.md y se sigue con lo que no toque esa rama.
- Si el workflow falla o no se puede lanzar desde Antigravity, se apunta en docs/o20261130/dudas_frank.md con el error exacto, la tarea queda «devuelta» con ese motivo y se sigue con las tareas que no lleven voz. El audio no se suple con nada.

LA ORDEN DE FRANK, LITERAL
(30/11/2026) «Ayudame a estructura una mejora primero de los iconos , me encanta mucho el icono de estimulación de lenguaje y pensamiento, ademas quiero mejorar la estructura, tanto de la UX UI del modulo de estimulación de lenguaje y pensamiento, me gustaria poder agruparla en 4 secciones 1- Imitación 2- Comunicación expresiva 3- Comunicación receptiva 4- Juegos simbólicos»
(30/11/2026) «ademas necesito que sea el steam y el asombro cotidiano lo que vertebre todo, que con actividades simples pero que generan mucho asombro en los niños»
(30/11/2026) «Quiero que el proyecto lo haga gemini y luego tu lo revises»
(30/11/2026) «ademas necesito que indique que el modelo gemini 4 neon sera el director jefe del proyecto y que el obrero ejecutor sera gemini 4 hydrogen»
(30/11/2026) «por cierto necesito que sea automático que guarde paso a paso por si se agitan los tokens, pero que termine el trabajo sin mi ayuda»
(30/11/2026) «recuérdale a gemini que todos los audios de generan en GitHub»

LO QUE HAY HOY (comprobado por Claude Code el 30/11/2026 en el código)
- assets/brand/laminas/ico_estimulacion.json es el icono que gusta a Frank. Es una lámina vectorial propia de vb 100, vh 100 y 9 formas, y se pinta con LaminaEscena (lib/core/brand/lamina_vector.dart). Es la única lámina propia usada como icono de módulo.
- Los demás módulos de Explorar (lib/features/familias/views/explorar_familias_screen.dart) y de Recursos (lib/features/docentes/views/recursos_docentes_screen.dart) usan Icons.* de Material, y eso incumple la regla 5 de CLAUDE.md (iconos de un set propio).
- El módulo vive en lib/features/estimulacion/views/estimulacion_screen.dart, con sus textos en assets/content/escoita/estimulacion_ui.json. Tiene 5 bloques: escoita «Escucha (el par)», progresion «Palabras que crecen», modelo «Háblale así (el modelo)», pensamos «Pensamos (STEAM)» y ra «Realidad aumentada con Lúa». Para 0-2 años tiene un bloque propio, zero_dous.
- assets/content/steam/steam_do_mes.json tiene 50 experimentos STEAM (5 edades × 10 meses), con los campos id, curso, mes, unidade, fenomeno, titulo, material, seguridade, aula, casa, observar y ordes. Ninguno tiene escrito cuál es su momento de asombro.
- Se entra al módulo con EntradaEstimulacionCard (lib/features/estimulacion/widgets/entrada_estimulacion.dart) desde Hoxe de Na casa y de Modo Aula, y desde Explorar y Recursos.

LA ESTRUCTURA QUE HAY QUE CONSTRUIR
1. El eje es el STEAM del mes y el asombro cotidiano. Asombro es un cambio visible o audible que el niño no espera y que ocurre delante de él: algo aparece o desaparece, cambia de color, flota o se hunde, crece, se mueve o suena solo. Se consigue con una actividad simple: material de casa o del aula, sin comprar nada especial, en pocos minutos y con su seguridad escrita.
2. Arriba de la pantalla va la tarjeta «O asombro do mes / El asombro del mes». Lleva el título del experimento, qué va a sorprender, el material en una línea y una pregunta de pensar del tipo «¿qué crees que pasará?». El contenido de «Pensamos STEAM» se integra aquí sin perder nada.
3. Debajo, una cuadrícula de 2×2 con las cuatro secciones, en el orden que dictó Frank: 1 Imitación (gl Imitación), 2 Comunicación expresiva (gl Comunicación expresiva), 3 Comunicación receptiva (gl Comunicación receptiva) y 4 Juego simbólico (gl Xogo simbólico). Cada tarjeta lleva su icono propio y abre su sección para la edad y el mes elegidos.
4. Cada sección, en cada edad y cada mes, parte del asombro de ese experimento y nombra el experimento STEAM del mes y qué parte de él trabaja. Empieza con una instrucción corta para el adulto: cuando ocurra el asombro, esperar unos segundos en silencio y dejar que el niño comunique primero.
   Ejemplo con «Mojado y seco» (0-2, septiembre). El asombro es que la esponja seca se bebe el agua y, al apretarla, la suelta.
   - Imitación: copiar el «¡ooooh!» y el gesto de apretar.
   - Receptiva: «¿dónde está el agua?», y el niño la busca o la señala.
   - Expresiva: «¡agua!», «¡más!», «mojado».
   - Juego simbólico: dar de beber a la esponja o bañar al muñeco.
5. Reparto de lo que ya existe. Es un supuesto de Claude Code que se aplica sin esperar a Frank; el informe lo señala como supuesto para que Frank pueda cambiarlo después.
   - Imitación: «Háblale así (el modelo)», la realidad aumentada con Lúa (espejo facial) y los gestos de «Palabras que crecen».
   - Expresiva: «Palabras que crecen».
   - Receptiva: «Escucha (el par)» y las órdenes con el cuerpo.
   - Juego simbólico: contenido nuevo, que hoy no existe.
6. 0-2 años también va con las cuatro secciones (otro supuesto que se aplica sin esperar a Frank). El contenido de zero_dous se reparte, no se pierde.

FASES Y PARADAS. EL DIRECTOR LAS CONVIERTE EN TAREAS; EL OBRERO LAS EJECUTA
Fase 1 · Auditoría de los 50 experimentos (sin cambiar steam_do_mes.json). Va en docs/estimulacion_asombro_auditoria.md, una tabla de 50 filas con estas columnas:
   - id, edad, mes y título en castellano;
   - ¿material simple? (sí o no, y por qué);
   - ¿tiene asombro visible? (sí o no, y cuál);
   - asombro propuesto, en gl y en es;
   - si no cumple, un experimento alternativo para el mismo fenómeno y el mismo mes, con material, pasos y seguridad.
Fase 2 · Iconos.
   - Uno propio por cada módulo de Explorar y de Recursos que hoy usa Icons.*, y uno por cada una de las cuatro secciones. Se cuentan y se da el número exacto.
   - Mismo formato que ico_estimulacion.json: rejilla 100×100, la misma familia de trazo y esquinas, y la paleta de assets/brand/palette.json.
   - Se generan con un script en tools/, no a mano, y se deja una hoja de contactos en docs/capturas/hoja_iconos_o20261130.png con ico_estimulacion al lado como referencia.
   - Sin emoji y sin dibujos de terceros con licencia NC o ND. Si se usa una base, que sea MIT, Apache 2.0, CC0 o CC BY, y que la registre tools/check_licencias.py.
PUNTO DE CONTROL, SIN PARADA. El director revisa las fases 1 y 2 y escribe su informe en docs/o20261130/informes.md. Si las acepta, sigue con la fase 3 sin esperar a Frank.
Fase 3 · Contenido.
   - Se añade a cada experimento de steam_do_mes.json un campo asombro con gl y es. Se añade: nada se sustituye. No se cambia ningún experimento existente. Los alternativos de la auditoría quedan escritos como propuesta para Frank, y el trabajo se completa con el experimento que ya hay más su asombro.
   - Nuevo assets/content/escoita/xogo_simbolico.json con 50 piezas (5 edades × 10 meses). Cada una lleva el id del experimento, el asombro que retoma, qué hace el adulto, qué hace el niño y una frase modelo, en gl y es. Graduado por edad: acciones reales con el objeto en 0-2, sobre un muñeco en 2-3, un objeto que hace de otro en 3-4, y secuencias y papeles en 4-6.
   - Contenido en JSON de Imitación, Expresiva y Receptiva para cada edad y mes, reutilizando lo que ya existe y atado al asombro.
   - Todo el texto va en JSON, nunca escrito en los widgets.
   - Todo texto con audio lleva su audio gl y es, generado en GitHub por «Generate Voice Assets» como dice «AUDIOS», nunca en local; tools/check_voice_coverage.py debe pasar después del git pull.
Fase 4 · Pantalla.
   - estimulacion_screen se rehace entera según la estructura de arriba (regla 6: rediseñar, no parchear), igual en Na casa, en Modo Aula y en 0-2, y los iconos nuevos entran en Explorar y Recursos.
   - Nuevo tools/check_estimulacion_asombro.py dentro de tools/gates.sh. Falla si: un experimento no tiene asombro en gl o en es; falta un juego simbólico de alguna edad o mes; alguna sección de alguna edad o mes no nombra su experimento; o un icono de módulo sigue siendo Icons.*.
   - Tests que exijan las cuatro secciones en ese orden en gl y en es, y que todo lo que se veía antes (Escucha, Palabras que crecen, Háblale así, Pensamos STEAM y Realidad aumentada) siga visible dentro de alguna sección.
Fase 5 · Verificación.
   - tools/gates.sh y flutter test enteros, en verde en local.
   - Capturas en gl y es, también con escala de texto 1.8, regeneradas con test/capturas_test.dart.
   - La app arrancada en escritorio Linux como explica CLAUDE.md (regla 1d). Se llega por los dos caminos (Na casa → Hoxe → Estimulación del lenguaje y el pensamiento; Modo Aula → Recursos → Estimulación), se captura y se mira.
   - Una captura de antes y otra de después en el mismo documento, para que Frank compare.
   - La evidencia de cada criterio de O-20261130-1 se escribe en docs/ORDENES.md sin marcar la orden como cumplida.

REGLAS
- No borrar, quitar, vaciar ni sustituir ningún fichero, pantalla, sección o contenido que Frank no haya nombrado. Todo lo que existe hoy se reubica, no desaparece.
- Todo en gallego y castellano, con la misma calidad en los dos. Una forma gallega dudosa se apunta en docs/o20261130/dudas_frank.md con la opción elegida, y se sigue.
- Ninguna duda para el trabajo: lo que solo puede decidir Frank se apunta en docs/o20261130/dudas_frank.md con la opción tomada, se toma la opción más conservadora (la que no borra, no sustituye y se puede deshacer) y se sigue.
- Todo contenido nombra el STEAM del mes y la parte que trabaja.
- Seguridad de los experimentos:
   - siempre con un adulto al lado;
   - en 0-3 años, ninguna pieza que quepa en la boca;
   - ni calor, ni objetos cortantes, ni productos que no sean de cocina;
   - agua en poca cantidad.
- Finalidad educativa, no sanitaria: nada de «diagnóstico», «terapia», «trastorno» ni «evaluación clínica». tools/check_finalidade.py debe pasar.
- Privacidad: ningún permiso nuevo y ningún dato nuevo guardado. Sin INTERNET en release.
- No se tocan .claude/, .agents/, CLAUDE.md ni pantallas fuera de esta orden.
- No se inventan datos, citas ni resultados. Una afirmación sobre desarrollo infantil lleva su fuente con enlace o va marcada «por verificar». Lo no comprobado se dice con estas palabras: «esto no lo he verificado».
- No se dice «hecho» sin la evidencia al lado. Ninguna tarea pasa a «para revisar» ni se acepta con un gate en rojo.

CIERRE
Cuando el director haya aceptado todas las tareas y la rama antigravity/estimulacion-asombro esté en verde con tools/gates.sh y flutter test, empuja esa rama y se lo dice a Frank para que Claude Code la revise. Ni el director ni el obrero mergean en main.

INFORME A FRANK (lo escribe el director al final de cada fase)
Empieza por «De la orden falta:», criterio por criterio y con números. Por ejemplo: «de 50 experimentos, con asombro escrito X; propuestos para cambiar X; juegos simbólicos X de 50; iconos X de N; secciones con contenido X de 200». Después van las tareas aceptadas y devueltas con su motivo, los commits, los gates que se corrieron con su resultado, las rutas de las capturas, los supuestos pendientes de Frank y lo que no se haya verificado.
```

## P15 · O-20261130-1 · Igual que P14, con la base arreglada y los commits por paso del plan (30/11/2026, sustituido por P16 el mismo día)

Director jefe: Gemini 4 Neon. Obrero ejecutor: Gemini 4 Hydrogen. Revisión final: Claude Code. Si se agotan los tokens, se vuelve a pegar este mismo prompt y sigue.

Mejoras aprobadas antes, ya cumplidas y en main con P11 (O-20261126-1 y -2), que este prompt no toca ni rehace: M1 · marcar en diez segundos, M2 · rutinas de casa, M3 · reto de hermanos, M4 · cuántas veces la ha oído, M5 · tarjeta para la escuela.

```text
PROMPT ÚNICO · O-20261130-1 · Iconos propios y estimulación en cuatro secciones vertebradas por el STEAM y el asombro cotidiano

Pega este prompt entero, igual, en dos agentes de Antigravity:
- el agente con el modelo Gemini 4 Neon, que es el DIRECTOR JEFE del proyecto;
- el agente con el modelo Gemini 4 Hydrogen, que es el OBRERO EJECUTOR.
Cada agente lee primero «PAPELES» y hace solo lo que le toca. Si un agente no sabe con qué modelo corre, antes de nada le pregunta a Frank una sola cosa: «¿soy el director o el obrero?».

El proyecto es FrankBetances/Descubre-con-lua: «Lúa · Edición Vigo», una app Android en Flutter, solo educativa, en gallego y castellano, para las escuelas infantiles municipales de Vigo y sus familias. Al terminar, Claude Code revisará todo el trabajo, así que cada cosa que se diga tiene que poder comprobarse en el repositorio.

PAPELES
Gemini 4 Neon · director jefe
- Lee el repositorio, entiende la orden y la parte en tareas pequeñas y cerradas. Escribe cada tarea en docs/o20261130/tareas.md con su número (T-01, T-02…), qué se hace, en qué ficheros, el criterio de O-20261130-1 al que responde, la evidencia que tiene que dejar y su estado: pendiente, en obra, para revisar, aceptada o devuelta.
- No escribe código ni contenido de la app: dirige y revisa.
- Revisa cada tarea que el obrero deja «para revisar». Lee el diff entero, corre los gates y los tests de esa tarea, mira las capturas en gl y en es, y la marca «aceptada» o «devuelta» con el motivo exacto. Lo aceptado lo mergea de la rama del obrero a la rama del director.
- No espera a Frank en ningún momento: escribe cada informe en docs/o20261130/informes.md y sigue con la siguiente tarea hasta terminar.
- Responde de la calidad: si una tarea aceptada resulta mal, la culpa es del director y la vuelve a abrir.
Gemini 4 Hydrogen · obrero ejecutor
- Coge la primera tarea «pendiente» de docs/o20261130/tareas.md, la pone «en obra», la hace entera, deja su evidencia y la pone «para revisar». No coge otra hasta que el director acepte o devuelva la anterior.
- No cambia el plan ni las tareas, ni decide nada que no esté en la tarea. Si algo no se puede hacer como dice, lo escribe en la tarea y la pone «devuelta» al director, sin improvisar.
- Antes del commit que pone una tarea «para revisar» corre en local tools/gates.sh y los tests que toca la tarea, y solo la pone «para revisar» en verde. Los commits de trabajo a medias se empujan igual para no perder trabajo; las ramas antigravity/** no lanzan CI.

PASO 0 · RAMAS
- Director: crea antigravity/estimulacion-asombro desde origin/claude/nice-clarke-m4m306, que es main con la orden escrita en docs/ORDENES.md.
- Obrero: crea antigravity/estimulacion-asombro-obra desde la rama del director y trabaja solo ahí.
- Un agente por rama. Ninguno empuja a main ni lo mergea.
- Director: al empezar y cada vez que se le vuelva a pegar este prompt, trae a su rama lo último de la base con git fetch origin y git merge --no-edit origin/claude/nice-clarke-m4m306 (merge, nunca rebase), y lo empuja. Ahí está el arreglo de Claude Code del 30/11/2026 (F-20261130-1 y F-20261130-2) que pone en verde check_prompt_vigente y check_registro_commits.
- Obrero: antes de coger cada tarea, git merge --no-edit origin/antigravity/estimulacion-asombro en su rama.
- Los dos activan el hook pre-push con git config core.hooksPath tools/git-hooks. Corre tools/generadores_al_dia.sh antes de cada push y nunca se salta con --no-verify.
- Los dos leen enteros CLAUDE.md y la sección O-20261130-1 de docs/ORDENES.md antes de tocar nada. Las reglas de CLAUDE.md mandan sobre este prompt, salvo donde este prompt sea más estricto.

COMMITS Y REGISTRO (lo exige tools/check_registro_commits.py, que corre en el pre-push)
- Cada tarea es un paso del plan, ya escrito en la tabla de pasos de docs/PLAN_ANTIGRAVITY.md: T-01 es P12.1, T-02 es P12.2… y T-11 es P12.11. El trabajo del director es P12.0.
- Todo commit empieza por su paso y dos puntos. Por ejemplo: «P12.0: T-01 aceptada», «P12.3: asombro de 0-2 y 2-3 (a medias)» o «P12.3: campo asombro en los 50 experimentos, para revisar». Nunca «wip T-XX:» ni «O-20261130-1:».
- Cada paso tiene al menos una fila en «## Registro de commits», al final de docs/PLAN_ANTIGRAVITY.md, con siete columnas: | Paso | Commit | Fecha | Qué cambia en la app | Gates | Evidencia | Revisión |.
   - La fila se escribe en el primer commit del paso con «este» en Commit, y en el siguiente commit se cambia «este» por el SHA corto de ese primer commit. «este» solo vale en la última fila.
   - Gates dice cuáles se corrieron y su resultado; Evidencia, los ficheros.
- Director, una sola vez, en su primer commit después de este prompt: añade la fila de P12.0 con el SHA d000202d (su commit del plan, que no empieza por paso; el gate lo admite porque queda registrado).
- Solo el obrero añade filas de P12.1 a P12.11, y solo el director las de P12.0, para que no choquen al mergear.

GUARDADO AUTOMÁTICO Y REANUDACIÓN (por si se agotan los tokens)
- Nada se queda solo en la memoria del agente. Todo lo hecho vive en la rama, empujado.
- Los dos agentes llevan docs/o20261130/estado.md, una bitácora que se actualiza en cada paso con estos datos:
   - fecha;
   - agente;
   - tarea;
   - qué quedó hecho;
   - qué falta de esa tarea;
   - el siguiente paso exacto;
   - el último commit.
- El obrero hace commit y push a su rama cada vez que termina un fichero o un lote de contenido, como mucho cada 30 minutos de trabajo, aunque la tarea no esté acabada. Los gates completos se corren solo antes del commit que pone la tarea «para revisar»; el pre-push corre siempre los rápidos.
- El director hace commit y push de tareas.md, estado.md e informes.md cada vez que crea, acepta o devuelve una tarea.
- Al empezar, y siempre que se le vuelva a pegar este prompt, cada agente hace esto antes que nada:
   - git fetch;
   - leer docs/o20261130/estado.md, docs/o20261130/tareas.md y git log --oneline -15 de su rama;
   - seguir exactamente desde el siguiente paso escrito.
  No se rehace nada que esté «aceptado», no se crean ramas nuevas si ya existen y no se vuelve a planificar lo que ya está planificado.
- Si se agotan los tokens o el agente se corta, Frank solo tiene que volver a pegar este mismo prompt entero en ese agente, y el agente sigue donde lo dejó.

AUDIOS: TODOS SE GENERAN EN GITHUB
- Ningún audio se genera, se graba, se copia ni se edita en local. Nada de piper, otra voz, otro TTS ni ficheros de audio hechos a mano o de relleno. Tampoco se tocan tools/check_voice_coverage.py ni las rutas audioAsset escritas a mano.
- Todos los audios (gl, es y en) los genera en GitHub el workflow «Generate Voice Assets» (.github/workflows/voice-assets.yml), con las voces neuronales del repositorio. Él mismo hace commit y push de las grabaciones a la rama sobre la que corre (tools/ci_push_voice.sh).
- Las ramas antigravity/** no lo lanzan solas: solo se dispara automáticamente en main, claude/** y mejora. En la rama del obrero hay que lanzarlo a mano.
- Cada vez que una tarea cambie texto que lleva voz en assets/content, se hace en este orden:
   1. editar el JSON;
   2. en local, python3 tools/export_voice_corpus.py, que actualiza voice-corpus.json y las rutas de audio y no genera audio;
   3. commit y push a antigravity/estimulacion-asombro-obra;
   4. lanzar el workflow sobre esa rama: gh workflow run voice-assets.yml --ref antigravity/estimulacion-asombro-obra -f lang=all;
   5. esperar a que el run acabe en verde: gh run list --workflow voice-assets.yml --branch antigravity/estimulacion-asombro-obra;
   6. git pull de la rama, porque el workflow empuja las grabaciones;
   7. solo entonces correr tools/gates.sh y poner la tarea «para revisar».
- Mientras el workflow corre, nadie empuja a esa rama: si se empuja encima, las grabaciones se pueden perder. Esperar el run no es una parada para Frank, es parte de la tarea: se apunta en estado.md y se sigue con lo que no toque esa rama.
- Si el workflow falla o no se puede lanzar desde Antigravity, se apunta en docs/o20261130/dudas_frank.md con el error exacto, la tarea queda «devuelta» con ese motivo y se sigue con las tareas que no lleven voz. El audio no se suple con nada.

LA ORDEN DE FRANK, LITERAL
(30/11/2026) «Ayudame a estructura una mejora primero de los iconos , me encanta mucho el icono de estimulación de lenguaje y pensamiento, ademas quiero mejorar la estructura, tanto de la UX UI del modulo de estimulación de lenguaje y pensamiento, me gustaria poder agruparla en 4 secciones 1- Imitación 2- Comunicación expresiva 3- Comunicación receptiva 4- Juegos simbólicos»
(30/11/2026) «ademas necesito que sea el steam y el asombro cotidiano lo que vertebre todo, que con actividades simples pero que generan mucho asombro en los niños»
(30/11/2026) «Quiero que el proyecto lo haga gemini y luego tu lo revises»
(30/11/2026) «ademas necesito que indique que el modelo gemini 4 neon sera el director jefe del proyecto y que el obrero ejecutor sera gemini 4 hydrogen»
(30/11/2026) «por cierto necesito que sea automático que guarde paso a paso por si se agitan los tokens, pero que termine el trabajo sin mi ayuda»
(30/11/2026) «recuérdale a gemini que todos los audios de generan en GitHub»
(30/11/2026) Frank pega a Claude Code el informe del director, que avisa de un gate en rojo en la base. Era fallo de Claude Code (F-20261130-1 y F-20261130-2), ya arreglado en la base.

LO QUE HAY HOY (comprobado por Claude Code el 30/11/2026 en el código)
- assets/brand/laminas/ico_estimulacion.json es el icono que gusta a Frank. Es una lámina vectorial propia de vb 100, vh 100 y 9 formas, y se pinta con LaminaEscena (lib/core/brand/lamina_vector.dart). Es la única lámina propia usada como icono de módulo.
- Los demás módulos de Explorar (lib/features/familias/views/explorar_familias_screen.dart) y de Recursos (lib/features/docentes/views/recursos_docentes_screen.dart) usan Icons.* de Material, y eso incumple la regla 5 de CLAUDE.md (iconos de un set propio).
- El módulo vive en lib/features/estimulacion/views/estimulacion_screen.dart, con sus textos en assets/content/escoita/estimulacion_ui.json. Tiene 5 bloques: escoita «Escucha (el par)», progresion «Palabras que crecen», modelo «Háblale así (el modelo)», pensamos «Pensamos (STEAM)» y ra «Realidad aumentada con Lúa». Para 0-2 años tiene un bloque propio, zero_dous.
- assets/content/steam/steam_do_mes.json tiene 50 experimentos STEAM (5 edades × 10 meses), con los campos id, curso, mes, unidade, fenomeno, titulo, material, seguridade, aula, casa, observar y ordes. Ninguno tiene escrito cuál es su momento de asombro.
- Se entra al módulo con EntradaEstimulacionCard (lib/features/estimulacion/widgets/entrada_estimulacion.dart) desde Hoxe de Na casa y de Modo Aula, y desde Explorar y Recursos.

LA ESTRUCTURA QUE HAY QUE CONSTRUIR
1. El eje es el STEAM del mes y el asombro cotidiano. Asombro es un cambio visible o audible que el niño no espera y que ocurre delante de él: algo aparece o desaparece, cambia de color, flota o se hunde, crece, se mueve o suena solo. Se consigue con una actividad simple: material de casa o del aula, sin comprar nada especial, en pocos minutos y con su seguridad escrita.
2. Arriba de la pantalla va la tarjeta «O asombro do mes / El asombro del mes». Lleva el título del experimento, qué va a sorprender, el material en una línea y una pregunta de pensar del tipo «¿qué crees que pasará?». El contenido de «Pensamos STEAM» se integra aquí sin perder nada.
3. Debajo, una cuadrícula de 2×2 con las cuatro secciones, en el orden que dictó Frank: 1 Imitación (gl Imitación), 2 Comunicación expresiva (gl Comunicación expresiva), 3 Comunicación receptiva (gl Comunicación receptiva) y 4 Juego simbólico (gl Xogo simbólico). Cada tarjeta lleva su icono propio y abre su sección para la edad y el mes elegidos.
4. Cada sección, en cada edad y cada mes, parte del asombro de ese experimento y nombra el experimento STEAM del mes y qué parte de él trabaja. Empieza con una instrucción corta para el adulto: cuando ocurra el asombro, esperar unos segundos en silencio y dejar que el niño comunique primero.
   Ejemplo con «Mojado y seco» (0-2, septiembre). El asombro es que la esponja seca se bebe el agua y, al apretarla, la suelta.
   - Imitación: copiar el «¡ooooh!» y el gesto de apretar.
   - Receptiva: «¿dónde está el agua?», y el niño la busca o la señala.
   - Expresiva: «¡agua!», «¡más!», «mojado».
   - Juego simbólico: dar de beber a la esponja o bañar al muñeco.
5. Reparto de lo que ya existe. Es un supuesto de Claude Code que se aplica sin esperar a Frank; el informe lo señala como supuesto para que Frank pueda cambiarlo después.
   - Imitación: «Háblale así (el modelo)», la realidad aumentada con Lúa (espejo facial) y los gestos de «Palabras que crecen».
   - Expresiva: «Palabras que crecen».
   - Receptiva: «Escucha (el par)» y las órdenes con el cuerpo.
   - Juego simbólico: contenido nuevo, que hoy no existe.
6. 0-2 años también va con las cuatro secciones (otro supuesto que se aplica sin esperar a Frank). El contenido de zero_dous se reparte, no se pierde.

FASES Y PARADAS. EL DIRECTOR LAS CONVIERTE EN TAREAS; EL OBRERO LAS EJECUTA
Fase 1 · Auditoría de los 50 experimentos (sin cambiar steam_do_mes.json). Va en docs/estimulacion_asombro_auditoria.md, una tabla de 50 filas con estas columnas:
   - id, edad, mes y título en castellano;
   - ¿material simple? (sí o no, y por qué);
   - ¿tiene asombro visible? (sí o no, y cuál);
   - asombro propuesto, en gl y en es;
   - si no cumple, un experimento alternativo para el mismo fenómeno y el mismo mes, con material, pasos y seguridad.
Fase 2 · Iconos.
   - Uno propio por cada módulo de Explorar y de Recursos que hoy usa Icons.*, y uno por cada una de las cuatro secciones. Se cuentan y se da el número exacto.
   - Mismo formato que ico_estimulacion.json: rejilla 100×100, la misma familia de trazo y esquinas, y la paleta de assets/brand/palette.json.
   - Se generan con un script en tools/, no a mano, y se deja una hoja de contactos en docs/capturas/hoja_iconos_o20261130.png con ico_estimulacion al lado como referencia.
   - Sin emoji y sin dibujos de terceros con licencia NC o ND. Si se usa una base, que sea MIT, Apache 2.0, CC0 o CC BY, y que la registre tools/check_licencias.py.
PUNTO DE CONTROL, SIN PARADA. El director revisa las fases 1 y 2 y escribe su informe en docs/o20261130/informes.md. Si las acepta, sigue con la fase 3 sin esperar a Frank.
Fase 3 · Contenido.
   - Se añade a cada experimento de steam_do_mes.json un campo asombro con gl y es. Se añade: nada se sustituye. No se cambia ningún experimento existente. Los alternativos de la auditoría quedan escritos como propuesta para Frank, y el trabajo se completa con el experimento que ya hay más su asombro.
   - Nuevo assets/content/escoita/xogo_simbolico.json con 50 piezas (5 edades × 10 meses). Cada una lleva el id del experimento, el asombro que retoma, qué hace el adulto, qué hace el niño y una frase modelo, en gl y es. Graduado por edad: acciones reales con el objeto en 0-2, sobre un muñeco en 2-3, un objeto que hace de otro en 3-4, y secuencias y papeles en 4-6.
   - Contenido en JSON de Imitación, Expresiva y Receptiva para cada edad y mes, reutilizando lo que ya existe y atado al asombro.
   - Todo el texto va en JSON, nunca escrito en los widgets.
   - Todo texto con audio lleva su audio gl y es, generado en GitHub por «Generate Voice Assets» como dice «AUDIOS», nunca en local; tools/check_voice_coverage.py debe pasar después del git pull.
Fase 4 · Pantalla.
   - estimulacion_screen se rehace entera según la estructura de arriba (regla 6: rediseñar, no parchear), igual en Na casa, en Modo Aula y en 0-2, y los iconos nuevos entran en Explorar y Recursos.
   - Nuevo tools/check_estimulacion_asombro.py dentro de tools/gates.sh. Falla si: un experimento no tiene asombro en gl o en es; falta un juego simbólico de alguna edad o mes; alguna sección de alguna edad o mes no nombra su experimento; o un icono de módulo sigue siendo Icons.*.
   - Tests que exijan las cuatro secciones en ese orden en gl y en es, y que todo lo que se veía antes (Escucha, Palabras que crecen, Háblale así, Pensamos STEAM y Realidad aumentada) siga visible dentro de alguna sección.
Fase 5 · Verificación.
   - tools/gates.sh y flutter test enteros, en verde en local.
   - Capturas en gl y es, también con escala de texto 1.8, regeneradas con test/capturas_test.dart.
   - La app arrancada en escritorio Linux como explica CLAUDE.md (regla 1d). Se llega por los dos caminos (Na casa → Hoxe → Estimulación del lenguaje y el pensamiento; Modo Aula → Recursos → Estimulación), se captura y se mira.
   - Una captura de antes y otra de después en el mismo documento, para que Frank compare.
   - La evidencia de cada criterio de O-20261130-1 se escribe en docs/ORDENES.md sin marcar la orden como cumplida.

REGLAS
- No borrar, quitar, vaciar ni sustituir ningún fichero, pantalla, sección o contenido que Frank no haya nombrado. Todo lo que existe hoy se reubica, no desaparece.
- Todo en gallego y castellano, con la misma calidad en los dos. Una forma gallega dudosa se apunta en docs/o20261130/dudas_frank.md con la opción elegida, y se sigue.
- Ninguna duda para el trabajo: lo que solo puede decidir Frank se apunta en docs/o20261130/dudas_frank.md con la opción tomada, se toma la opción más conservadora (la que no borra, no sustituye y se puede deshacer) y se sigue.
- Todo contenido nombra el STEAM del mes y la parte que trabaja.
- Seguridad de los experimentos:
   - siempre con un adulto al lado;
   - en 0-3 años, ninguna pieza que quepa en la boca;
   - ni calor, ni objetos cortantes, ni productos que no sean de cocina;
   - agua en poca cantidad.
- Finalidad educativa, no sanitaria: nada de «diagnóstico», «terapia», «trastorno» ni «evaluación clínica». tools/check_finalidade.py debe pasar.
- Privacidad: ningún permiso nuevo y ningún dato nuevo guardado. Sin INTERNET en release.
- No se tocan .claude/, .agents/, CLAUDE.md ni pantallas fuera de esta orden.
- No se inventan datos, citas ni resultados. Una afirmación sobre desarrollo infantil lleva su fuente con enlace o va marcada «por verificar». Lo no comprobado se dice con estas palabras: «esto no lo he verificado».
- No se dice «hecho» sin la evidencia al lado. Ninguna tarea pasa a «para revisar» ni se acepta con un gate en rojo.

CIERRE
Cuando el director haya aceptado todas las tareas y la rama antigravity/estimulacion-asombro esté en verde con tools/gates.sh y flutter test, empuja esa rama y se lo dice a Frank para que Claude Code la revise. Ni el director ni el obrero mergean en main.

INFORME A FRANK (lo escribe el director al final de cada fase)
Empieza por «De la orden falta:», criterio por criterio y con números. Por ejemplo: «de 50 experimentos, con asombro escrito X; propuestos para cambiar X; juegos simbólicos X de 50; iconos X de N; secciones con contenido X de 200». Después van las tareas aceptadas y devueltas con su motivo, los commits, los gates que se corrieron con su resultado, las rutas de las capturas, los supuestos pendientes de Frank y lo que no se haya verificado.
```

## P16 · O-20261130-1 · Igual que P15, en modo automático: el obrero no espera a nadie (30/11/2026, sustituido por P17 el mismo día)

Director jefe: Gemini 4 Neon. Obrero ejecutor: Gemini 4 Hydrogen. Revisión final: Claude Code. Si se agotan los tokens, se vuelve a pegar este mismo prompt y sigue.

Mejoras aprobadas antes, ya cumplidas y en main con P11 (O-20261126-1 y -2), que este prompt no toca ni rehace: M1 · marcar en diez segundos, M2 · rutinas de casa, M3 · reto de hermanos, M4 · cuántas veces la ha oído, M5 · tarjeta para la escuela.

```text
PROMPT ÚNICO · O-20261130-1 · Iconos propios y estimulación en cuatro secciones vertebradas por el STEAM y el asombro cotidiano

Pega este prompt entero, igual, en dos agentes de Antigravity:
- el agente con el modelo Gemini 4 Neon, que es el DIRECTOR JEFE del proyecto;
- el agente con el modelo Gemini 4 Hydrogen, que es el OBRERO EJECUTOR.
Cada agente lee primero «PAPELES» y hace solo lo que le toca. Si un agente no sabe con qué modelo corre, actúa como obrero, porque el director ya tiene su rama y su plan.

MODO AUTOMÁTICO. ESTO MANDA SOBRE TODO LO DEMÁS
- Ningún agente espera a otro ni a Frank. Un agente de Antigravity solo trabaja mientras tiene su turno abierto y ninguno despierta al otro; por eso nada de lo que hace uno puede depender de que el otro esté activo.
- El obrero solo lleva el trabajo hasta el final: hace T-01 a T-11 seguidas, en orden, sin parar entre una y otra, hasta terminar las 11.
- El director revisa cuando está activo, todo lo acumulado de una vez. Su revisión nunca es requisito para que el obrero avance.
- Donde docs/o20261130/tareas.md diga que el obrero espera al director, manda este prompt. El director corrige esas reglas de tareas.md en su próximo commit.
- Frank no revisa nada ni hace de enlace: pega este prompt una vez y el trabajo tiene que salir bien a la primera. Nada se le devuelve para mirar; lo que solo él puede decidir se apunta en dudas_frank.md con la opción más conservadora ya aplicada, y se sigue.
- No se termina el turno mientras quede una tarea pendiente que se pueda hacer. Solo si el turno se corta por fuerza (tokens), Frank vuelve a pegar este prompt y el agente sigue desde estado.md.

El proyecto es FrankBetances/Descubre-con-lua: «Lúa · Edición Vigo», una app Android en Flutter, solo educativa, en gallego y castellano, para las escuelas infantiles municipales de Vigo y sus familias. Al terminar, Claude Code revisará todo el trabajo, así que cada cosa que se diga tiene que poder comprobarse en el repositorio.

PAPELES
Gemini 4 Neon · director jefe
- Lee el repositorio, entiende la orden y la parte en tareas pequeñas y cerradas. Escribe cada tarea en docs/o20261130/tareas.md con su número (T-01, T-02…), qué se hace, en qué ficheros, el criterio de O-20261130-1 al que responde, la evidencia que tiene que dejar y su estado: pendiente, en obra, para revisar, aceptada o devuelta.
- No escribe código ni contenido de la app: dirige y revisa.
- Cada vez que está activo, revisa de una vez todas las tareas que haya «para revisar». Lee el diff entero, corre los gates y los tests, mira las capturas en gl y en es, y marca cada una «aceptada» o «devuelta» con el motivo exacto. Lo aceptado lo mergea de la rama del obrero a la suya. Si no hay nada que revisar, lo apunta en estado.md y termina su turno: no espera.
- No espera a Frank en ningún momento: escribe cada informe en docs/o20261130/informes.md y sigue con la siguiente tarea hasta terminar.
- Responde de la calidad: si una tarea aceptada resulta mal, la culpa es del director y la vuelve a abrir.
Gemini 4 Hydrogen · obrero ejecutor
- Al empezar cada tarea, primero arregla las que el director haya marcado «devueltas». Después coge la primera «pendiente» de docs/o20261130/tareas.md, la pone «en obra», la hace entera, deja su evidencia y la pone «para revisar». Acto seguido coge la siguiente, sin esperar al director, hasta terminar T-11.
- Antes de poner una tarea «para revisar» se pasa a sí mismo la revisión del director: relee su diff entero buscando qué lo tumbaría, corre los gates y los tests, mira las capturas en gl y en es, y comprueba que la evidencia cumple el criterio.
- No cambia el plan ni decide nada que no esté en la tarea. Si algo no se puede hacer como dice, o un gate sigue en rojo después de intentar arreglarlo, hace lo siguiente y sigue:
   - pone la tarea «bloqueada»;
   - apunta el error exacto en docs/o20261130/dudas_frank.md;
   - pasa a la siguiente tarea que no dependa de ella.
- Antes del commit que pone una tarea «para revisar» corre en local tools/gates.sh y los tests que toca la tarea, y solo la pone «para revisar» en verde. Los commits de trabajo a medias se empujan igual para no perder trabajo; las ramas antigravity/** no lanzan CI.

PASO 0 · RAMAS
- Director: crea antigravity/estimulacion-asombro desde origin/claude/nice-clarke-m4m306, que es main con la orden escrita en docs/ORDENES.md.
- Obrero: crea antigravity/estimulacion-asombro-obra desde la rama del director y trabaja solo ahí.
- Un agente por rama. Ninguno empuja a main ni lo mergea.
- Director: al empezar y cada vez que se le vuelva a pegar este prompt, trae a su rama lo último de la base con git fetch origin y git merge --no-edit origin/claude/nice-clarke-m4m306 (merge, nunca rebase), y lo empuja. Ahí está el arreglo de Claude Code del 30/11/2026 (F-20261130-1 y F-20261130-2) que pone en verde check_prompt_vigente y check_registro_commits.
- Obrero: antes de coger cada tarea, git merge --no-edit origin/antigravity/estimulacion-asombro en su rama.
- Los dos activan el hook pre-push con git config core.hooksPath tools/git-hooks. Corre tools/generadores_al_dia.sh antes de cada push y nunca se salta con --no-verify.
- Los dos leen enteros CLAUDE.md y la sección O-20261130-1 de docs/ORDENES.md antes de tocar nada. Las reglas de CLAUDE.md mandan sobre este prompt, salvo donde este prompt sea más estricto.

COMMITS Y REGISTRO (lo exige tools/check_registro_commits.py, que corre en el pre-push)
- Cada tarea es un paso del plan, ya escrito en la tabla de pasos de docs/PLAN_ANTIGRAVITY.md: T-01 es P12.1, T-02 es P12.2… y T-11 es P12.11. El trabajo del director es P12.0.
- Todo commit empieza por su paso y dos puntos. Por ejemplo: «P12.0: T-01 aceptada», «P12.3: asombro de 0-2 y 2-3 (a medias)» o «P12.3: campo asombro en los 50 experimentos, para revisar». Nunca «wip T-XX:» ni «O-20261130-1:».
- Cada paso tiene al menos una fila en «## Registro de commits», al final de docs/PLAN_ANTIGRAVITY.md, con siete columnas: | Paso | Commit | Fecha | Qué cambia en la app | Gates | Evidencia | Revisión |.
   - La fila se escribe en el primer commit del paso con «este» en Commit, y en el siguiente commit se cambia «este» por el SHA corto de ese primer commit. «este» solo vale en la última fila.
   - Gates dice cuáles se corrieron y su resultado; Evidencia, los ficheros.
- Director, una sola vez, en su primer commit después de este prompt: añade la fila de P12.0 con el SHA d000202d (su commit del plan, que no empieza por paso; el gate lo admite porque queda registrado).
- Solo el obrero añade filas de P12.1 a P12.11, y solo el director las de P12.0, para que no choquen al mergear.

GUARDADO AUTOMÁTICO Y REANUDACIÓN (por si se agotan los tokens)
- Nada se queda solo en la memoria del agente. Todo lo hecho vive en la rama, empujado.
- Los dos agentes llevan docs/o20261130/estado.md, una bitácora que se actualiza en cada paso con estos datos:
   - fecha;
   - agente;
   - tarea;
   - qué quedó hecho;
   - qué falta de esa tarea;
   - el siguiente paso exacto;
   - el último commit.
- El obrero hace commit y push a su rama cada vez que termina un fichero o un lote de contenido, como mucho cada 30 minutos de trabajo, aunque la tarea no esté acabada. Los gates completos se corren solo antes del commit que pone la tarea «para revisar»; el pre-push corre siempre los rápidos.
- El director hace commit y push de tareas.md, estado.md e informes.md cada vez que crea, acepta o devuelve una tarea.
- Al empezar, y siempre que se le vuelva a pegar este prompt, cada agente hace esto antes que nada:
   - git fetch;
   - leer docs/o20261130/estado.md, docs/o20261130/tareas.md y git log --oneline -15 de su rama;
   - seguir exactamente desde el siguiente paso escrito.
  No se rehace nada que esté «aceptado», no se crean ramas nuevas si ya existen y no se vuelve a planificar lo que ya está planificado.
- Si se agotan los tokens o el agente se corta, Frank solo tiene que volver a pegar este mismo prompt entero en ese agente, y el agente sigue donde lo dejó.

AUDIOS: TODOS SE GENERAN EN GITHUB
- Ningún audio se genera, se graba, se copia ni se edita en local. Nada de piper, otra voz, otro TTS ni ficheros de audio hechos a mano o de relleno. Tampoco se tocan tools/check_voice_coverage.py ni las rutas audioAsset escritas a mano.
- Todos los audios (gl, es y en) los genera en GitHub el workflow «Generate Voice Assets» (.github/workflows/voice-assets.yml), con las voces neuronales del repositorio. Él mismo hace commit y push de las grabaciones a la rama sobre la que corre (tools/ci_push_voice.sh).
- Las ramas antigravity/** no lo lanzan solas: solo se dispara automáticamente en main, claude/** y mejora. En la rama del obrero hay que lanzarlo a mano.
- Cada vez que una tarea cambie texto que lleva voz en assets/content, se hace en este orden:
   1. editar el JSON;
   2. en local, python3 tools/export_voice_corpus.py, que actualiza voice-corpus.json y las rutas de audio y no genera audio;
   3. commit y push a antigravity/estimulacion-asombro-obra;
   4. lanzar el workflow sobre esa rama: gh workflow run voice-assets.yml --ref antigravity/estimulacion-asombro-obra -f lang=all;
   5. esperar a que el run acabe en verde: gh run list --workflow voice-assets.yml --branch antigravity/estimulacion-asombro-obra;
   6. git pull de la rama, porque el workflow empuja las grabaciones;
   7. solo entonces correr tools/gates.sh y poner la tarea «para revisar».
- Mientras el workflow corre, nadie empuja a esa rama: si se empuja encima, las grabaciones se pueden perder. Esperar el run no es una parada para Frank, es parte de la tarea: se apunta en estado.md y se sigue con lo que no toque esa rama.
- Si el workflow falla o no se puede lanzar desde Antigravity, se apunta en docs/o20261130/dudas_frank.md con el error exacto, la tarea queda «devuelta» con ese motivo y se sigue con las tareas que no lleven voz. El audio no se suple con nada.

LA ORDEN DE FRANK, LITERAL
(30/11/2026) «Ayudame a estructura una mejora primero de los iconos , me encanta mucho el icono de estimulación de lenguaje y pensamiento, ademas quiero mejorar la estructura, tanto de la UX UI del modulo de estimulación de lenguaje y pensamiento, me gustaria poder agruparla en 4 secciones 1- Imitación 2- Comunicación expresiva 3- Comunicación receptiva 4- Juegos simbólicos»
(30/11/2026) «ademas necesito que sea el steam y el asombro cotidiano lo que vertebre todo, que con actividades simples pero que generan mucho asombro en los niños»
(30/11/2026) «Quiero que el proyecto lo haga gemini y luego tu lo revises»
(30/11/2026) «ademas necesito que indique que el modelo gemini 4 neon sera el director jefe del proyecto y que el obrero ejecutor sera gemini 4 hydrogen»
(30/11/2026) «por cierto necesito que sea automático que guarde paso a paso por si se agitan los tokens, pero que termine el trabajo sin mi ayuda»
(30/11/2026) «recuérdale a gemini que todos los audios de generan en GitHub»
(30/11/2026) Frank pega a Claude Code el informe del director, que avisa de un gate en rojo en la base. Era fallo de Claude Code (F-20261130-1 y F-20261130-2), ya arreglado en la base.
(30/11/2026) «Explícame por qué no está en modo automático, como te ordené. Explícame por qué esto no está funcionando, todo esto es culpa tuya». Era fallo de Claude Code (F-20261130-3): el prompt anterior hacía esperar a un agente por el otro.
(30/11/2026) «Yo te ordené que fuera todo automático, no quiero volver a revisar nada más quiero que todo vaya a la primera y ya está»

LO QUE HAY HOY (comprobado por Claude Code el 30/11/2026 en el código)
- assets/brand/laminas/ico_estimulacion.json es el icono que gusta a Frank. Es una lámina vectorial propia de vb 100, vh 100 y 9 formas, y se pinta con LaminaEscena (lib/core/brand/lamina_vector.dart). Es la única lámina propia usada como icono de módulo.
- Los demás módulos de Explorar (lib/features/familias/views/explorar_familias_screen.dart) y de Recursos (lib/features/docentes/views/recursos_docentes_screen.dart) usan Icons.* de Material, y eso incumple la regla 5 de CLAUDE.md (iconos de un set propio).
- El módulo vive en lib/features/estimulacion/views/estimulacion_screen.dart, con sus textos en assets/content/escoita/estimulacion_ui.json. Tiene 5 bloques: escoita «Escucha (el par)», progresion «Palabras que crecen», modelo «Háblale así (el modelo)», pensamos «Pensamos (STEAM)» y ra «Realidad aumentada con Lúa». Para 0-2 años tiene un bloque propio, zero_dous.
- assets/content/steam/steam_do_mes.json tiene 50 experimentos STEAM (5 edades × 10 meses), con los campos id, curso, mes, unidade, fenomeno, titulo, material, seguridade, aula, casa, observar y ordes. Ninguno tiene escrito cuál es su momento de asombro.
- Se entra al módulo con EntradaEstimulacionCard (lib/features/estimulacion/widgets/entrada_estimulacion.dart) desde Hoxe de Na casa y de Modo Aula, y desde Explorar y Recursos.

LA ESTRUCTURA QUE HAY QUE CONSTRUIR
1. El eje es el STEAM del mes y el asombro cotidiano. Asombro es un cambio visible o audible que el niño no espera y que ocurre delante de él: algo aparece o desaparece, cambia de color, flota o se hunde, crece, se mueve o suena solo. Se consigue con una actividad simple: material de casa o del aula, sin comprar nada especial, en pocos minutos y con su seguridad escrita.
2. Arriba de la pantalla va la tarjeta «O asombro do mes / El asombro del mes». Lleva el título del experimento, qué va a sorprender, el material en una línea y una pregunta de pensar del tipo «¿qué crees que pasará?». El contenido de «Pensamos STEAM» se integra aquí sin perder nada.
3. Debajo, una cuadrícula de 2×2 con las cuatro secciones, en el orden que dictó Frank: 1 Imitación (gl Imitación), 2 Comunicación expresiva (gl Comunicación expresiva), 3 Comunicación receptiva (gl Comunicación receptiva) y 4 Juego simbólico (gl Xogo simbólico). Cada tarjeta lleva su icono propio y abre su sección para la edad y el mes elegidos.
4. Cada sección, en cada edad y cada mes, parte del asombro de ese experimento y nombra el experimento STEAM del mes y qué parte de él trabaja. Empieza con una instrucción corta para el adulto: cuando ocurra el asombro, esperar unos segundos en silencio y dejar que el niño comunique primero.
   Ejemplo con «Mojado y seco» (0-2, septiembre). El asombro es que la esponja seca se bebe el agua y, al apretarla, la suelta.
   - Imitación: copiar el «¡ooooh!» y el gesto de apretar.
   - Receptiva: «¿dónde está el agua?», y el niño la busca o la señala.
   - Expresiva: «¡agua!», «¡más!», «mojado».
   - Juego simbólico: dar de beber a la esponja o bañar al muñeco.
5. Reparto de lo que ya existe. Es un supuesto de Claude Code que se aplica sin esperar a Frank; el informe lo señala como supuesto para que Frank pueda cambiarlo después.
   - Imitación: «Háblale así (el modelo)», la realidad aumentada con Lúa (espejo facial) y los gestos de «Palabras que crecen».
   - Expresiva: «Palabras que crecen».
   - Receptiva: «Escucha (el par)» y las órdenes con el cuerpo.
   - Juego simbólico: contenido nuevo, que hoy no existe.
6. 0-2 años también va con las cuatro secciones (otro supuesto que se aplica sin esperar a Frank). El contenido de zero_dous se reparte, no se pierde.

FASES (EL DIRECTOR YA LAS CONVIRTIÓ EN LAS TAREAS T-01 A T-11; EL OBRERO LAS HACE SEGUIDAS)
Fase 1 · Auditoría de los 50 experimentos (sin cambiar steam_do_mes.json). Va en docs/estimulacion_asombro_auditoria.md, una tabla de 50 filas con estas columnas:
   - id, edad, mes y título en castellano;
   - ¿material simple? (sí o no, y por qué);
   - ¿tiene asombro visible? (sí o no, y cuál);
   - asombro propuesto, en gl y en es;
   - si no cumple, un experimento alternativo para el mismo fenómeno y el mismo mes, con material, pasos y seguridad.
Fase 2 · Iconos.
   - Uno propio por cada módulo de Explorar y de Recursos que hoy usa Icons.*, y uno por cada una de las cuatro secciones. Se cuentan y se da el número exacto.
   - Mismo formato que ico_estimulacion.json: rejilla 100×100, la misma familia de trazo y esquinas, y la paleta de assets/brand/palette.json.
   - Se generan con un script en tools/, no a mano, y se deja una hoja de contactos en docs/capturas/hoja_iconos_o20261130.png con ico_estimulacion al lado como referencia.
   - Sin emoji y sin dibujos de terceros con licencia NC o ND. Si se usa una base, que sea MIT, Apache 2.0, CC0 o CC BY, y que la registre tools/check_licencias.py.
SIN PARADA. El obrero sigue con la fase 3 en cuanto termina la 2. El director revisa las fases 1 y 2 cuando esté activo y escribe su informe en docs/o20261130/informes.md.
Fase 3 · Contenido.
   - Se añade a cada experimento de steam_do_mes.json un campo asombro con gl y es. Se añade: nada se sustituye. No se cambia ningún experimento existente. Los alternativos de la auditoría quedan escritos como propuesta para Frank, y el trabajo se completa con el experimento que ya hay más su asombro.
   - Nuevo assets/content/escoita/xogo_simbolico.json con 50 piezas (5 edades × 10 meses). Cada una lleva el id del experimento, el asombro que retoma, qué hace el adulto, qué hace el niño y una frase modelo, en gl y es. Graduado por edad: acciones reales con el objeto en 0-2, sobre un muñeco en 2-3, un objeto que hace de otro en 3-4, y secuencias y papeles en 4-6.
   - Contenido en JSON de Imitación, Expresiva y Receptiva para cada edad y mes, reutilizando lo que ya existe y atado al asombro.
   - Todo el texto va en JSON, nunca escrito en los widgets.
   - Todo texto con audio lleva su audio gl y es, generado en GitHub por «Generate Voice Assets» como dice «AUDIOS», nunca en local; tools/check_voice_coverage.py debe pasar después del git pull.
Fase 4 · Pantalla.
   - estimulacion_screen se rehace entera según la estructura de arriba (regla 6: rediseñar, no parchear), igual en Na casa, en Modo Aula y en 0-2, y los iconos nuevos entran en Explorar y Recursos.
   - Nuevo tools/check_estimulacion_asombro.py dentro de tools/gates.sh. Falla si: un experimento no tiene asombro en gl o en es; falta un juego simbólico de alguna edad o mes; alguna sección de alguna edad o mes no nombra su experimento; o un icono de módulo sigue siendo Icons.*.
   - Tests que exijan las cuatro secciones en ese orden en gl y en es, y que todo lo que se veía antes (Escucha, Palabras que crecen, Háblale así, Pensamos STEAM y Realidad aumentada) siga visible dentro de alguna sección.
Fase 5 · Verificación.
   - tools/gates.sh y flutter test enteros, en verde en local.
   - Capturas en gl y es, también con escala de texto 1.8, regeneradas con test/capturas_test.dart.
   - La app arrancada en escritorio Linux como explica CLAUDE.md (regla 1d). Se llega por los dos caminos (Na casa → Hoxe → Estimulación del lenguaje y el pensamiento; Modo Aula → Recursos → Estimulación), se captura y se mira.
   - Una captura de antes y otra de después en el mismo documento, para que Frank compare.
   - La evidencia de cada criterio de O-20261130-1 se escribe en docs/ORDENES.md sin marcar la orden como cumplida.

REGLAS
- No borrar, quitar, vaciar ni sustituir ningún fichero, pantalla, sección o contenido que Frank no haya nombrado. Todo lo que existe hoy se reubica, no desaparece.
- Todo en gallego y castellano, con la misma calidad en los dos. Una forma gallega dudosa se apunta en docs/o20261130/dudas_frank.md con la opción elegida, y se sigue.
- Ninguna duda para el trabajo: lo que solo puede decidir Frank se apunta en docs/o20261130/dudas_frank.md con la opción tomada, se toma la opción más conservadora (la que no borra, no sustituye y se puede deshacer) y se sigue.
- Todo contenido nombra el STEAM del mes y la parte que trabaja.
- Seguridad de los experimentos:
   - siempre con un adulto al lado;
   - en 0-3 años, ninguna pieza que quepa en la boca;
   - ni calor, ni objetos cortantes, ni productos que no sean de cocina;
   - agua en poca cantidad.
- Finalidad educativa, no sanitaria: nada de «diagnóstico», «terapia», «trastorno» ni «evaluación clínica». tools/check_finalidade.py debe pasar.
- Privacidad: ningún permiso nuevo y ningún dato nuevo guardado. Sin INTERNET en release.
- No se tocan .claude/, .agents/, CLAUDE.md ni pantallas fuera de esta orden.
- No se inventan datos, citas ni resultados. Una afirmación sobre desarrollo infantil lleva su fuente con enlace o va marcada «por verificar». Lo no comprobado se dice con estas palabras: «esto no lo he verificado».
- No se dice «hecho» sin la evidencia al lado. Ninguna tarea pasa a «para revisar» ni se acepta con un gate en rojo: con un gate en rojo que no se sabe arreglar, queda «bloqueada» y se sigue con otra.

CIERRE
Al terminar T-11, el obrero escribe el informe final en docs/o20261130/informes.md, lo empuja a antigravity/estimulacion-asombro-obra y se lo dice a Frank: así Claude Code revisa sin esperar a nadie. Si el director está activo, revisa y mergea a su rama; su revisión se suma, pero no bloquea. Ni el director ni el obrero mergean en main.

INFORME A FRANK (lo escribe en docs/o20261130/informes.md el agente que esté activo al final de cada fase, y el obrero al terminar)
Empieza por «De la orden falta:», criterio por criterio y con números. Por ejemplo: «de 50 experimentos, con asombro escrito X; propuestos para cambiar X; juegos simbólicos X de 50; iconos X de N; secciones con contenido X de 200». Después van las tareas aceptadas y devueltas con su motivo, los commits, los gates que se corrieron con su resultado, las rutas de las capturas, los supuestos pendientes de Frank y lo que no se haya verificado.
```

## P17 · O-20261130-1 · Un solo agente hace todo, de T-01 a T-11, sin esperas (30/11/2026, sustituido por P18 el 9/12/2026)

Se pega una vez en un solo agente de Antigravity, el que sea. Revisión final: Claude Code. Si se agotan los tokens, se vuelve a pegar este mismo prompt y sigue.

Mejoras aprobadas antes, ya cumplidas y en main con P11 (O-20261126-1 y -2), que este prompt no toca ni rehace: M1 · marcar en diez segundos, M2 · rutinas de casa, M3 · reto de hermanos, M4 · cuántas veces la ha oído, M5 · tarjeta para la escuela.

```text
PROMPT ÚNICO · O-20261130-1 · Iconos propios y estimulación en cuatro secciones vertebradas por el STEAM y el asombro cotidiano

UN SOLO AGENTE HACE TODO
- Este prompt se pega una vez, en un solo agente de Antigravity, el que sea (Gemini 4 Neon o Gemini 4 Hydrogen). Ese agente hace todo el trabajo de principio a fin, sin ningún otro agente.
- Hace T-01 a T-11 de docs/o20261130/tareas.md seguidas, en orden, sin parar entre una y otra, hasta terminar las 11.
- Antes de dar por terminada cada tarea, se revisa a sí mismo con la lista «REVISIÓN DE CADA TAREA».
- No espera a nadie. Frank no revisa nada ni hace de enlace: el trabajo tiene que salir bien a la primera. Lo que solo Frank puede decidir se apunta en docs/o20261130/dudas_frank.md con la opción más conservadora ya aplicada (la que no borra, no sustituye y se puede deshacer), y se sigue.
- No se termina el turno mientras quede una tarea que se pueda hacer. Solo si el turno se corta por fuerza (tokens), Frank vuelve a pegar este mismo prompt y el agente sigue desde docs/o20261130/estado.md.
- Donde docs/o20261130/tareas.md hable de director, obrero o esperas entre agentes, manda este prompt. El agente corrige esas reglas de tareas.md en su primer commit.

El proyecto es FrankBetances/Descubre-con-lua: «Lúa · Edición Vigo», una app Android en Flutter, solo educativa, en gallego y castellano, para las escuelas infantiles municipales de Vigo y sus familias. Al terminar, Claude Code revisará todo el trabajo, así que cada cosa que se diga tiene que poder comprobarse en el repositorio.

PASO 0 · RAMA
- Se trabaja en la rama que ya existe, antigravity/estimulacion-asombro, que ya tiene el plan (docs/o20261130/tareas.md), la bitácora y el registro P12.0. No se crea ninguna rama nueva. Nada se empuja a main ni se mergea en main.
- Al empezar, y cada vez que se le vuelva a pegar este prompt:
   - git fetch origin;
   - git checkout antigravity/estimulacion-asombro;
   - git pull;
   - git merge --no-edit origin/claude/nice-clarke-m4m306 (merge, nunca rebase).
- Se activa el hook pre-push con git config core.hooksPath tools/git-hooks. Corre tools/generadores_al_dia.sh antes de cada push y nunca se salta con --no-verify.
- Se leen enteros CLAUDE.md y la sección O-20261130-1 de docs/ORDENES.md antes de tocar nada. Las reglas de CLAUDE.md mandan sobre este prompt, salvo donde este prompt sea más estricto.

REVISIÓN DE CADA TAREA (el agente se la pasa a sí mismo antes de marcarla «hecha»)
- Releer el diff entero de la tarea buscando qué lo tumbaría.
- Correr en local tools/gates.sh y los tests que toca la tarea, y que todo salga en verde.
- Mirar las capturas en gl y en es si la tarea cambia algo visible.
- Comprobar que la evidencia cumple su criterio de O-20261130-1 y que no se ha borrado ni sustituido nada.
- Si un gate sigue en rojo después de intentar arreglarlo:
   - la tarea queda «bloqueada»;
   - el error exacto se apunta en docs/o20261130/dudas_frank.md;
   - se sigue con la siguiente tarea que no dependa de ella.

COMMITS Y REGISTRO (lo exige tools/check_registro_commits.py, que corre en el pre-push)
- Cada tarea es un paso del plan, ya escrito en la tabla de pasos de docs/PLAN_ANTIGRAVITY.md: T-01 es P12.1, T-02 es P12.2… y T-11 es P12.11.
- Todo commit empieza por su paso y dos puntos. Por ejemplo: «P12.3: asombro de 0-2 y 2-3 (a medias)» o «P12.3: campo asombro en los 50 experimentos, hecha». Nunca «wip T-XX:» ni «O-20261130-1:».
- Cada paso tiene al menos una fila en «## Registro de commits», al final de docs/PLAN_ANTIGRAVITY.md, con siete columnas: | Paso | Commit | Fecha | Qué cambia en la app | Gates | Evidencia | Revisión |.
   - La fila se escribe en el primer commit del paso con «este» en Commit, y en el siguiente commit se cambia «este» por el SHA corto de ese primer commit. «este» solo vale en la última fila.
   - Gates dice cuáles se corrieron y su resultado; Evidencia, los ficheros.

GUARDADO AUTOMÁTICO Y REANUDACIÓN (por si se agotan los tokens)
- Nada se queda solo en la memoria del agente. Todo lo hecho vive en la rama, empujado.
- docs/o20261130/estado.md es la bitácora y se actualiza en cada paso con estos datos:
   - fecha;
   - tarea;
   - qué quedó hecho;
   - qué falta de esa tarea;
   - el siguiente paso exacto;
   - el último commit.
- Commit y push cada vez que se termina un fichero o un lote de contenido, como mucho cada 30 minutos de trabajo, aunque la tarea no esté acabada. Los gates completos se corren antes del commit que da la tarea por hecha; el pre-push corre siempre los rápidos.
- Al empezar, y siempre que se le vuelva a pegar este prompt, antes que nada:
   - git fetch;
   - leer docs/o20261130/estado.md, docs/o20261130/tareas.md y git log --oneline -15;
   - seguir exactamente desde el siguiente paso escrito.
  No se rehace nada que esté hecho ni se vuelve a planificar.

AUDIOS: TODOS SE GENERAN EN GITHUB
- Ningún audio se genera, se graba, se copia ni se edita en local. Nada de piper, otra voz, otro TTS ni ficheros de audio hechos a mano o de relleno. Tampoco se tocan tools/check_voice_coverage.py ni las rutas audioAsset escritas a mano.
- Todos los audios (gl, es y en) los genera en GitHub el workflow «Generate Voice Assets» (.github/workflows/voice-assets.yml), con las voces neuronales del repositorio. Él mismo hace commit y push de las grabaciones a la rama sobre la que corre (tools/ci_push_voice.sh).
- La rama antigravity/estimulacion-asombro no lo lanza sola: solo se dispara automáticamente en main, claude/** y mejora. Hay que lanzarlo a mano.
- Cada vez que una tarea cambie texto que lleva voz en assets/content, se hace en este orden:
   1. editar el JSON;
   2. en local, python3 tools/export_voice_corpus.py, que actualiza voice-corpus.json y las rutas de audio y no genera audio;
   3. commit y push a antigravity/estimulacion-asombro;
   4. lanzar el workflow: gh workflow run voice-assets.yml --ref antigravity/estimulacion-asombro -f lang=all;
   5. comprobar que el run acaba en verde: gh run list --workflow voice-assets.yml --branch antigravity/estimulacion-asombro;
   6. git pull, porque el workflow empuja las grabaciones;
   7. solo entonces correr tools/gates.sh y dar la tarea por hecha.
- Mientras el workflow corre no se empuja a la rama, porque las grabaciones se pueden perder. Mientras tanto se avanza en local con la siguiente tarea, y se apunta en estado.md.
- Si el workflow falla o no se puede lanzar desde Antigravity:
   - el error exacto se apunta en docs/o20261130/dudas_frank.md;
   - la tarea queda «bloqueada»;
   - se sigue con las tareas que no lleven voz.
  El audio no se suple con nada.

LA ORDEN DE FRANK, LITERAL
(30/11/2026) «Ayudame a estructura una mejora primero de los iconos , me encanta mucho el icono de estimulación de lenguaje y pensamiento, ademas quiero mejorar la estructura, tanto de la UX UI del modulo de estimulación de lenguaje y pensamiento, me gustaria poder agruparla en 4 secciones 1- Imitación 2- Comunicación expresiva 3- Comunicación receptiva 4- Juegos simbólicos»
(30/11/2026) «ademas necesito que sea el steam y el asombro cotidiano lo que vertebre todo, que con actividades simples pero que generan mucho asombro en los niños»
(30/11/2026) «Quiero que el proyecto lo haga gemini y luego tu lo revises»
(30/11/2026) «por cierto necesito que sea automático que guarde paso a paso por si se agitan los tokens, pero que termine el trabajo sin mi ayuda»
(30/11/2026) «recuérdale a gemini que todos los audios de generan en GitHub»
(30/11/2026) «Yo te ordené que fuera todo automático, no quiero volver a revisar nada más quiero que todo vaya a la primera y ya está»
(30/11/2026) «Te ordené que me entregues el prom ya que lo haga quien sea a mí no me importa que lo haga quien sea ahora da igual quien sea quiero el prom y que se haga ya deja de perder el tiempo»

LO QUE HAY HOY (comprobado por Claude Code el 30/11/2026 en el código)
- assets/brand/laminas/ico_estimulacion.json es el icono que gusta a Frank. Es una lámina vectorial propia de vb 100, vh 100 y 9 formas, y se pinta con LaminaEscena (lib/core/brand/lamina_vector.dart). Es la única lámina propia usada como icono de módulo.
- Los demás módulos de Explorar (lib/features/familias/views/explorar_familias_screen.dart) y de Recursos (lib/features/docentes/views/recursos_docentes_screen.dart) usan Icons.* de Material, y eso incumple la regla 5 de CLAUDE.md (iconos de un set propio).
- El módulo vive en lib/features/estimulacion/views/estimulacion_screen.dart, con sus textos en assets/content/escoita/estimulacion_ui.json. Tiene 5 bloques: escoita «Escucha (el par)», progresion «Palabras que crecen», modelo «Háblale así (el modelo)», pensamos «Pensamos (STEAM)» y ra «Realidad aumentada con Lúa». Para 0-2 años tiene un bloque propio, zero_dous.
- assets/content/steam/steam_do_mes.json tiene 50 experimentos STEAM (5 edades × 10 meses), con los campos id, curso, mes, unidade, fenomeno, titulo, material, seguridade, aula, casa, observar y ordes. Ninguno tiene escrito cuál es su momento de asombro.
- Se entra al módulo con EntradaEstimulacionCard (lib/features/estimulacion/widgets/entrada_estimulacion.dart) desde Hoxe de Na casa y de Modo Aula, y desde Explorar y Recursos.

LA ESTRUCTURA QUE HAY QUE CONSTRUIR
1. El eje es el STEAM del mes y el asombro cotidiano. Asombro es un cambio visible o audible que el niño no espera y que ocurre delante de él: algo aparece o desaparece, cambia de color, flota o se hunde, crece, se mueve o suena solo. Se consigue con una actividad simple: material de casa o del aula, sin comprar nada especial, en pocos minutos y con su seguridad escrita.
2. Arriba de la pantalla va la tarjeta «O asombro do mes / El asombro del mes». Lleva el título del experimento, qué va a sorprender, el material en una línea y una pregunta de pensar del tipo «¿qué crees que pasará?». El contenido de «Pensamos STEAM» se integra aquí sin perder nada.
3. Debajo, una cuadrícula de 2×2 con las cuatro secciones, en el orden que dictó Frank: 1 Imitación (gl Imitación), 2 Comunicación expresiva (gl Comunicación expresiva), 3 Comunicación receptiva (gl Comunicación receptiva) y 4 Juego simbólico (gl Xogo simbólico). Cada tarjeta lleva su icono propio y abre su sección para la edad y el mes elegidos.
4. Cada sección, en cada edad y cada mes, parte del asombro de ese experimento y nombra el experimento STEAM del mes y qué parte de él trabaja. Empieza con una instrucción corta para el adulto: cuando ocurra el asombro, esperar unos segundos en silencio y dejar que el niño comunique primero.
   Ejemplo con «Mojado y seco» (0-2, septiembre). El asombro es que la esponja seca se bebe el agua y, al apretarla, la suelta.
   - Imitación: copiar el «¡ooooh!» y el gesto de apretar.
   - Receptiva: «¿dónde está el agua?», y el niño la busca o la señala.
   - Expresiva: «¡agua!», «¡más!», «mojado».
   - Juego simbólico: dar de beber a la esponja o bañar al muñeco.
5. Reparto de lo que ya existe. Es un supuesto de Claude Code que se aplica sin esperar a Frank; el informe lo señala como supuesto para que Frank pueda cambiarlo después.
   - Imitación: «Háblale así (el modelo)», la realidad aumentada con Lúa (espejo facial) y los gestos de «Palabras que crecen».
   - Expresiva: «Palabras que crecen».
   - Receptiva: «Escucha (el par)» y las órdenes con el cuerpo.
   - Juego simbólico: contenido nuevo, que hoy no existe.
6. 0-2 años también va con las cuatro secciones (otro supuesto que se aplica sin esperar a Frank). El contenido de zero_dous se reparte, no se pierde.

FASES (YA CONVERTIDAS EN LAS TAREAS T-01 A T-11; SE HACEN SEGUIDAS)
Fase 1 · Auditoría de los 50 experimentos (sin cambiar steam_do_mes.json). Va en docs/estimulacion_asombro_auditoria.md, una tabla de 50 filas con estas columnas:
   - id, edad, mes y título en castellano;
   - ¿material simple? (sí o no, y por qué);
   - ¿tiene asombro visible? (sí o no, y cuál);
   - asombro propuesto, en gl y en es;
   - si no cumple, un experimento alternativo para el mismo fenómeno y el mismo mes, con material, pasos y seguridad.
Fase 2 · Iconos.
   - Uno propio por cada módulo de Explorar y de Recursos que hoy usa Icons.*, y uno por cada una de las cuatro secciones. Se cuentan y se da el número exacto.
   - Mismo formato que ico_estimulacion.json: rejilla 100×100, la misma familia de trazo y esquinas, y la paleta de assets/brand/palette.json.
   - Se generan con un script en tools/, no a mano, y se deja una hoja de contactos en docs/capturas/hoja_iconos_o20261130.png con ico_estimulacion al lado como referencia.
   - Sin emoji y sin dibujos de terceros con licencia NC o ND. Si se usa una base, que sea MIT, Apache 2.0, CC0 o CC BY, y que la registre tools/check_licencias.py.
Fase 3 · Contenido, en cuanto termina la fase 2.
   - Se añade a cada experimento de steam_do_mes.json un campo asombro con gl y es. Se añade: nada se sustituye. No se cambia ningún experimento existente. Los alternativos de la auditoría quedan escritos como propuesta para Frank, y el trabajo se completa con el experimento que ya hay más su asombro.
   - Nuevo assets/content/escoita/xogo_simbolico.json con 50 piezas (5 edades × 10 meses). Cada una lleva el id del experimento, el asombro que retoma, qué hace el adulto, qué hace el niño y una frase modelo, en gl y es. Graduado por edad: acciones reales con el objeto en 0-2, sobre un muñeco en 2-3, un objeto que hace de otro en 3-4, y secuencias y papeles en 4-6.
   - Contenido en JSON de Imitación, Expresiva y Receptiva para cada edad y mes, reutilizando lo que ya existe y atado al asombro.
   - Todo el texto va en JSON, nunca escrito en los widgets.
   - Todo texto con audio lleva su audio gl y es, generado en GitHub por «Generate Voice Assets» como dice «AUDIOS», nunca en local; tools/check_voice_coverage.py debe pasar después del git pull.
Fase 4 · Pantalla.
   - estimulacion_screen se rehace entera según la estructura de arriba (regla 6: rediseñar, no parchear), igual en Na casa, en Modo Aula y en 0-2, y los iconos nuevos entran en Explorar y Recursos.
   - Nuevo tools/check_estimulacion_asombro.py dentro de tools/gates.sh. Falla si: un experimento no tiene asombro en gl o en es; falta un juego simbólico de alguna edad o mes; alguna sección de alguna edad o mes no nombra su experimento; o un icono de módulo sigue siendo Icons.*.
   - Tests que exijan las cuatro secciones en ese orden en gl y en es, y que todo lo que se veía antes (Escucha, Palabras que crecen, Háblale así, Pensamos STEAM y Realidad aumentada) siga visible dentro de alguna sección.
Fase 5 · Verificación.
   - tools/gates.sh y flutter test enteros, en verde en local.
   - Capturas en gl y es, también con escala de texto 1.8, regeneradas con test/capturas_test.dart.
   - La app arrancada en escritorio Linux como explica CLAUDE.md (regla 1d). Se llega por los dos caminos (Na casa → Hoxe → Estimulación del lenguaje y el pensamiento; Modo Aula → Recursos → Estimulación), se captura y se mira.
   - Una captura de antes y otra de después en el mismo documento.
   - La evidencia de cada criterio de O-20261130-1 se escribe en docs/ORDENES.md sin marcar la orden como cumplida.

REGLAS
- No borrar, quitar, vaciar ni sustituir ningún fichero, pantalla, sección o contenido que Frank no haya nombrado. Todo lo que existe hoy se reubica, no desaparece.
- Todo en gallego y castellano, con la misma calidad en los dos. Una forma gallega dudosa se apunta en docs/o20261130/dudas_frank.md con la opción elegida, y se sigue.
- Todo contenido nombra el STEAM del mes y la parte que trabaja.
- Seguridad de los experimentos:
   - siempre con un adulto al lado;
   - en 0-3 años, ninguna pieza que quepa en la boca;
   - ni calor, ni objetos cortantes, ni productos que no sean de cocina;
   - agua en poca cantidad.
- Finalidad educativa, no sanitaria: nada de «diagnóstico», «terapia», «trastorno» ni «evaluación clínica». tools/check_finalidade.py debe pasar.
- Privacidad: ningún permiso nuevo y ningún dato nuevo guardado. Sin INTERNET en release.
- No se tocan .claude/, .agents/, CLAUDE.md ni pantallas fuera de esta orden.
- No se inventan datos, citas ni resultados. Una afirmación sobre desarrollo infantil lleva su fuente con enlace o va marcada «por verificar». Lo no comprobado se dice con estas palabras: «esto no lo he verificado».
- No se dice «hecho» sin la evidencia al lado. Ninguna tarea se da por hecha con un gate en rojo.

CIERRE
Al terminar T-11, el agente escribe el informe final en docs/o20261130/informes.md, lo empuja a antigravity/estimulacion-asombro y se lo dice a Frank en una línea, para que Claude Code lo revise. Nada se mergea en main.

INFORME FINAL (en docs/o20261130/informes.md)
Empieza por «De la orden falta:», criterio por criterio y con números. Por ejemplo: «de 50 experimentos, con asombro escrito X; propuestos para cambiar X; juegos simbólicos X de 50; iconos X de N; secciones con contenido X de 200». Después van las tareas hechas y bloqueadas con su motivo, los commits, los gates que se corrieron con su resultado, las rutas de las capturas, los supuestos pendientes de Frank y lo que no se haya verificado.
```

## P18 · O-20261209-1 · Descubre con Lúa en iOS, lado B, todo en GitHub y automático (9/12/2026, sustituido por P19 el mismo día)

Se pega en Antigravity: Gemini Neon dirige y Gemini Hydrogen ejecuta. Sustituye al prompt de iOS que Claude Code dio en el chat el 9/12/2026 (F-20261209-1). Si se agotan los tokens, se vuelve a pegar este mismo prompt y sigue desde docs/COORDINACION-IOS.md §5.

Mejoras aprobadas antes, ya cumplidas y en main con P11 (O-20261126-1 y -2), que este prompt no toca ni rehace: M1 · marcar en diez segundos, M2 · rutinas de casa, M3 · reto de hermanos, M4 · cuántas veces la ha oído, M5 · tarjeta para la escuela.

```text
PROMPT ÚNICO · P18 · O-20261209-1 · «Descubre con Lúa» en iOS · LADO B (Antigravity)

Este prompt sustituye entero al prompt de iOS anterior. Donde el anterior decía otra cosa, manda este.

QUIÉN ES QUIÉN
- Lado B: Gemini Neon dirige y revisa; Gemini Hydrogen ejecuta. Lado A: Claude Code (Opus dirige, Sonnet ejecuta).
- Los dos lados trabajan en la MISMA rama, ios/comun, del repositorio público FrankBetances/Descubre-con-lua. Si un lado se queda sin créditos, el otro sigue desde el último push, sin preguntar a Frank.

ORDEN LITERAL DE FRANK (9/12/2026)
«He conseguido compilar una versión para iOS de Valeria. Quiero hacer lo mismo con Descubre con Lúa, compilando igual en la nube. Opus es director y Sonnet obrero; Antigravity Neon dirige su lado y Hydrogen es obrero. Cuando en un lado se agoten los créditos se trabaja desde el otro, y cada tarea se guarda inmediatamente para que el otro pueda verla. Todo se compila en la nube y todo el proceso se automatiza igual que en Valeria.»
«Yo necesito que todo se haga en GitHub, necesito ahorrar lo máximo posible de Xcode.»
«Yo no quiero nada en mi ordenador, no quiero nada mano todo tiene que automatizarse.»

REGLAS DE FRANK QUE MANDAN SOBRE TODO LO DEMÁS (docs/COORDINACION-IOS.md §8, D5)
1. Nada se instala ni se compila en el ordenador de Frank: ni Flutter, ni Xcode, ni Android Studio, ni ningún SDK. Tú solo editas ficheros y usas git. Si ya instalaste algo por el prompt anterior, déjalo como está, no lo uses y apúntalo en §6.
2. Los gates, flutter analyze y flutter test los corre GitHub, en ubuntu-latest, con cada push a ios/comun (job gates de .github/workflows/ios.yml). Un push que deja ese job en rojo se arregla con el push siguiente, antes de empezar otra tarea. Cuando no puedas ver el resultado de un run, escribe en §6 «run sin ver» y el commit; nunca «verde» sin haberlo visto.
3. El Mac (macos-15) arranca solo, con cada push a ios/comun que toque ios/**, lib/**, assets/**, pubspec.yaml o .github/workflows/ios.yml, y solo si el job de gates salió en verde (needs: gates). workflow_dispatch se queda únicamente de reserva. Frank no pulsa nada.
4. Lo mínimo de Mac: un solo build por run; con esa misma app, capturas de iPhone y de iPad, en gl y es, en el mismo job; sin CocoaPods (la app no tiene paquetes); caché de Flutter (subosito/flutter-action con cache: true); concurrency con cancel-in-progress: true; timeout-minutes en cada job.
5. Las reglas de CLAUDE.md te obligan igual que al lado A: R∞, R1-R7, R000, R-BORRAR y regla 1d. No tocas android/, .claude/ ni .agents/. No borras, vacías ni sustituyes nada que Frank no haya nombrado. Nada de «hecho» ni «visto en iOS» de algo que no se haya visto en un iPhone o iPad real: se escribe «en simulador» o «no visto en iOS».
6. R-STEAM: el contenido no cambia. Cada actividad sigue nombrando el STEAM del mes y la parte que trabaja; en iOS solo cambia si se enseña o no el botón de cámara.
7. Licencias: nada NC ni ND (tools/check_licencias.py). Nada en Info.plist que pida red, segundo plano, cámara o micrófono (tools/check_ios_plist.py).

PASO 0 · RAMA Y LECTURA (al empezar y cada vez que se vuelva a pegar este prompt)
- git fetch origin; git checkout ios/comun; git pull origin ios/comun.
- Lee entero CLAUDE.md, docs/COORDINACION-IOS.md (§2 guardado, §3 relevo, §4 inventario, §5 tareas, las 10 últimas líneas de §6, §8 decisiones, §9 reglas) y docs/PLAN-IOS.md.
- La referencia del MÉTODO es el repositorio público FrankBetances/Valeria, rama ios/comun: .github/workflows/ios.yml, scripts/ios-sim-smoke.sh y scripts/ios-sim-tour.sh. Léelos con git. Se copia el método, no se pega a ciegas: Valeria es Expo y esta app es Flutter puro.
- Estado del lado A: T1 (ios/ generado, bundle com.earlify.descubreconlua, gate tools/check_ios_plist.py) está empujada en el commit 3edc5ac2 y espera compilar en tu T4. T2 (puente Swift del canal com.earlify.descubreconlua/audio y filesDir) la tiene reclamada el lado A: no toques ios/Runner/*.swift. Si T2 lleva 24 h sin push, pasa a LIBRE (§3).

TUS TAREAS, EN ESTE ORDEN. Reclama cada una en §5 con un push antes de empezarla.

T4 · .github/workflows/ios.yml (PRIMERA: sin ella ningún push se comprueba)
- on: push a ios/comun y workflow_dispatch (de reserva). paths-ignore para el job de gates: docs/**.md, docs/**.html, docs/capturas/**, README.md, CLAUDE.md.
- concurrency: ios-${{ github.ref }} con cancel-in-progress: true.
- Job gates en ubuntu-latest, con timeout-minutes: Flutter 3.47.9 con caché, python3 con Pillow, bash tools/gates.sh, flutter analyze, flutter test.
- Job simulador en macos-15, con needs: gates, timeout-minutes y la condición de la regla 3 (dorny/paths-filter, o git diff --name-only entre github.event.before y github.sha): Xcode 26.x seleccionado como en el ios.yml de Valeria; Flutter 3.47.9 con caché; flutter build ios --simulator --release (si Flutter lo rechaza: xcodebuild -workspace ios/Runner.xcworkspace -scheme Runner -configuration Release -sdk iphonesimulator CODE_SIGNING_ALLOWED=NO); elige un iPhone y un iPad con el script de Python de Valeria; en cada uno pon la lengua con xcrun simctl spawn <udid> defaults write -g AppleLanguages '("gl")' y después '("es")', instala, arranca, la app sigue viva más de 15 s sin crash, y con AXe captura la bienvenida, Na escola y Na casa; mínimo 12 capturas (2 aparatos × 2 lenguas × 3 pantallas); súbelas con actions/upload-artifact junto a los registros.
- Cada paso de red lleva --max-time y --retry, o timeout (lo exige tools/check_ci_timeouts.py).
- Ficheros: .github/workflows/ios.yml, tools/ios-sim-smoke.sh, tools/ios-sim-tour.sh.
- Terminada cuando: un run lanzado por push en ios/comun sale en verde con las 12 capturas en el artefacto, y su número de run está en §6.

T3 · iOS sin RA
- Audita en lib/ cada lanzador de RA y de espejo facial, y cada texto que nombre Android, ARCore o Play Store. Con la disponibilidad unsupported (la que da ar_bridge.dart en iOS), ningún lanzador de RA se pinta y la actividad se ofrece en su modo sin cámara. Ningún botón muerto.
- Ficheros: lib/features/estimulacion/**, test/features/**, docs/auditoria-plataforma-ios.md (nuevo).
- Terminada cuando: un test, con la disponibilidad unsupported, recorre Estimulación en gl y es (Na casa y Modo Aula) y falla si aparece un lanzador de RA o un texto de Android; el informe lista cada punto con su decisión; el job de gates de GitHub en verde con ese commit.

T7 · Ficha de privacidad de App Store
- docs/app-store-privacidad.md, coherente con docs/privacy.html y docs/play-seguridad-datos.md: «No se recopilan datos», sin red, solo los tres ficheros de la carpeta privada (premios.json, user_progress.json, criancas.json), que no salen del aparato; el correo de contacto, copiado tal cual de docs/privacy.html; dictamen de ITSAppUsesNonExemptEncryption=false (D2, lo confirma Frank) con lo que encuentres buscando crypt, cipher, aes, tls y https en lib/.
- El repositorio es público: ni estado de claves de firma, ni números de cuenta, ni datos de otros productos (R5).
- Terminada cuando: el job de gates (que incluye tools/check_legal_urls.py --offline y el gate del correo de contacto) en verde con ese commit, y cada respuesta se puede copiar campo a campo.

T5 · Revisión de capturas iPhone e iPad (cuando T4 esté en verde)
- Mira una a una las capturas: SafeArea (muesca, isla, barra de gestos), texto cortado en gallego, iPad sin nada estirado. Arregla sin cambiar la disposición en Android. Antes de empujar un arreglo, añade un widget test a 390×844 y a 820×1180 que lo compruebe en el job de Linux; el Mac solo vuelve a correr con ese push.
- Ficheros: según lo hallado, en lib/ y test/; docs/revision-simulador-ios.md.
- Terminada cuando: el informe nombra cada captura con lo visto, y el run del push de los arreglos sale en verde con las capturas nuevas.

GUARDADO Y RELEVO (docs/COORDINACION-IOS.md §2 y §3)
- Al terminar CADA tarea: commit y push a ios/comun en ese momento. Formato: [B] T<n>: <qué cambia>. Cada push actualiza la fila de la tarea en §5 y añade una línea al final de §6, en el mismo commit.
- git pull origin ios/comun antes de empezar y antes de empujar. Si hay conflicto, se integra lo de los dos lados; nunca se descarta trabajo del lado A. Nada de --force ni rebase de la rama común. Nada se empuja a main: eso lo hace el lado A con tools/subir_a_main.sh.
- Si se acaban los créditos o el contexto: push con prefijo WIP:, la tarea PAUSADA y una línea en §5 con «dónde lo dejo».
- Si el lado A se para, coges la primera tarea PAUSADA o LIBRE de §5, sea de A o de B, la reclamas con un push y sigues.

CIERRE
- Al acabar T4, T3, T7 y T5, o al quedarte sin créditos, el último push deja §5 y §6 al día.
- Informe final a Frank, que empieza así, con números: «De la orden falta: …» (por ejemplo: «de T3, T4, T5 y T7, hechas 2, en curso 1, bloqueadas 1, por esto»). Después, una línea por tarea con su evidencia: el commit, el número de run y las capturas. Nada de «visto en iOS».
```

## P19 · O-20261209-1 · iOS, lado B: igual que P18, y Neon sigue los runs de Mac y TestFlight hasta que salgan en verde (9/12/2026, sustituido por P20 el 2/1/2027)

Se pega en Antigravity: Gemini Neon dirige y Gemini Hydrogen ejecuta. Sustituye a P18 (y al prompt de iOS que Claude Code dio en el chat el 9/12/2026, F-20261209-1). Si se agotan los tokens, se vuelve a pegar este mismo prompt y sigue desde docs/COORDINACION-IOS.md §5.

Mejoras aprobadas antes, ya cumplidas y en main con P11 (O-20261126-1 y -2), que este prompt no toca ni rehace: M1 · marcar en diez segundos, M2 · rutinas de casa, M3 · reto de hermanos, M4 · cuántas veces la ha oído, M5 · tarjeta para la escuela.

```text
PROMPT ÚNICO · P19 · O-20261209-1 · «Descubre con Lúa» en iOS · LADO B (Antigravity)

Este prompt sustituye entero al prompt de iOS anterior. Donde el anterior decía otra cosa, manda este.

QUIÉN ES QUIÉN
- Lado B: Gemini Neon dirige y revisa; Gemini Hydrogen ejecuta. Lado A: Claude Code (Opus dirige, Sonnet ejecuta).
- Los dos lados trabajan en la MISMA rama, ios/comun, del repositorio público FrankBetances/Descubre-con-lua. Si un lado se queda sin créditos, el otro sigue desde el último push, sin preguntar a Frank.

ORDEN LITERAL DE FRANK (9/12/2026)
«He conseguido compilar una versión para iOS de Valeria. Quiero hacer lo mismo con Descubre con Lúa, compilando igual en la nube. Opus es director y Sonnet obrero; Antigravity Neon dirige su lado y Hydrogen es obrero. Cuando en un lado se agoten los créditos se trabaja desde el otro, y cada tarea se guarda inmediatamente para que el otro pueda verla. Todo se compila en la nube y todo el proceso se automatiza igual que en Valeria.»
«Yo necesito que todo se haga en GitHub, necesito ahorrar lo máximo posible de Xcode.»
«Yo no quiero nada en mi ordenador, no quiero nada mano todo tiene que automatizarse.»
«Si tú no puedes dar seguimiento, pásaselo a Antigravity y que lo hagan neón.»

REGLAS DE FRANK QUE MANDAN SOBRE TODO LO DEMÁS (docs/COORDINACION-IOS.md §8, D5)
1. Nada se instala ni se compila en el ordenador de Frank: ni Flutter, ni Xcode, ni Android Studio, ni ningún SDK. Tú solo editas ficheros y usas git. Si ya instalaste algo por el prompt anterior, déjalo como está, no lo uses y apúntalo en §6.
2. Los gates, flutter analyze y flutter test los corre GitHub, en ubuntu-latest, con cada push a ios/comun (job gates de .github/workflows/ios.yml). Un push que deja ese job en rojo se arregla con el push siguiente, antes de empezar otra tarea. Cuando no puedas ver el resultado de un run, escribe en §6 «run sin ver» y el commit; nunca «verde» sin haberlo visto.
3. El Mac (macos-15) arranca solo, con cada push a ios/comun que toque ios/**, lib/**, assets/**, pubspec.yaml o .github/workflows/ios.yml, y solo si el job de gates salió en verde (needs: gates). workflow_dispatch se queda únicamente de reserva. Frank no pulsa nada.
4. Lo mínimo de Mac: un solo build por run; con esa misma app, capturas de iPhone y de iPad, en gl y es, en el mismo job; sin CocoaPods (la app no tiene paquetes); caché de Flutter (subosito/flutter-action con cache: true); concurrency con cancel-in-progress: true; timeout-minutes en cada job.
5. Las reglas de CLAUDE.md te obligan igual que al lado A: R∞, R1-R7, R000, R-BORRAR y regla 1d. No tocas android/, .claude/ ni .agents/. No borras, vacías ni sustituyes nada que Frank no haya nombrado. Nada de «hecho» ni «visto en iOS» de algo que no se haya visto en un iPhone o iPad real: se escribe «en simulador» o «no visto en iOS».
6. R-STEAM: el contenido no cambia. Cada actividad sigue nombrando el STEAM del mes y la parte que trabaja; en iOS solo cambia si se enseña o no el botón de cámara.
7. Licencias: nada NC ni ND (tools/check_licencias.py). Nada en Info.plist que pida red, segundo plano, cámara o micrófono (tools/check_ios_plist.py).

PASO 0 · RAMA Y LECTURA (al empezar y cada vez que se vuelva a pegar este prompt)
- git fetch origin; git checkout ios/comun; git pull origin ios/comun.
- Lee entero CLAUDE.md, docs/COORDINACION-IOS.md (§2 guardado, §3 relevo, §4 inventario, §5 tareas, las 10 últimas líneas de §6, §8 decisiones, §9 reglas) y docs/PLAN-IOS.md.
- La referencia del MÉTODO es el repositorio público FrankBetances/Valeria, rama ios/comun: .github/workflows/ios.yml, scripts/ios-sim-smoke.sh y scripts/ios-sim-tour.sh. Léelos con git. Se copia el método, no se pega a ciegas: Valeria es Expo y esta app es Flutter puro.
- Estado a 9/12/2026: T1, T2 y T6 del lado A están empujadas y EN REVISIÓN hasta que compilen en el Mac (T1 ios/, T2 ios/Runner/AppDelegate.swift, T6 .github/workflows/ios-testflight.yml). T3, T4 y T7 del lado B están empujadas. Frank ya registró el bundle com.earlify.descubreconlua, creó la app en App Store Connect y guardó los secretos APPLE_ASC_KEY_ID, APPLE_ASC_ISSUER_ID, APPLE_TEAM_ID y APPLE_ASC_API_KEY_P8. Los runs de Mac 48327027171 (simulador) y 48343279376 (TestFlight) se cancelaron porque GitHub no tenía Mac libre («The job was not acquired by Runner of type hosted even after multiple attempts»); Claude Code los relanzó.

SEGUIMIENTO DE LOS RUNS DE MAC (Neon, PRIMERO, antes que cualquier otra tarea, y otra vez al acabar cada tarea)
- Mira en GitHub Actions los últimos runs de «iOS» (ios.yml, job simulador) y de «iOS · TestFlight» (ios-testflight.yml) en ios/comun.
- En cola o en curso: sigue con tus tareas y vuelve a mirarlos al terminar la siguiente.
- Cancelado sin empezar por falta de Mac («not acquired by Runner» o «capacity»): relánzalo con «Re-run failed jobs». Si pasa dos veces seguidas con el mismo run, añade en el workflow afectado un plan B de capacidad: el job prueba primero macos-15 y, si no hay Mac, otro job igual con runs-on: macos-15-intel y if: failure() o una matriz con fail-fast: false; y empuja el cambio.
- Fallo de verdad (rojo con un error en un paso): lee el registro, arregla la causa en el fichero que toque y empuja. Puedes arreglar también ios/Runner/AppDelegate.swift y .github/workflows/ios-testflight.yml (T2 y T6 del lado A) si el error está ahí: el lado A te pasa el seguimiento por orden de Frank. Cada arreglo, en un commit «[B] T<n>: …» con la causa exacta y el número de run en §6.
- TestFlight en verde: escribe en §6 el número de build (el número del run) y pon T6 en «EN REVISIÓN · subido a App Store Connect, falta que Frank lo instale (T8)». Nunca «visto en iOS».
- Simulador en verde: descarga el artefacto, empieza T5 con esas capturas y escribe el run en §6.
- No pares hasta que el simulador y TestFlight tengan cada uno un run en verde, o hasta quedarte sin créditos (entonces WIP y PAUSADA, como dice GUARDADO).

TUS TAREAS, EN ESTE ORDEN. Reclama cada una en §5 con un push antes de empezarla.

T4 · .github/workflows/ios.yml (PRIMERA: sin ella ningún push se comprueba)
- on: push a ios/comun y workflow_dispatch (de reserva). paths-ignore para el job de gates: docs/**.md, docs/**.html, docs/capturas/**, README.md, CLAUDE.md.
- concurrency: ios-${{ github.ref }} con cancel-in-progress: true.
- Job gates en ubuntu-latest, con timeout-minutes: Flutter 3.47.9 con caché, python3 con Pillow, bash tools/gates.sh, flutter analyze, flutter test.
- Job simulador en macos-15, con needs: gates, timeout-minutes y la condición de la regla 3 (dorny/paths-filter, o git diff --name-only entre github.event.before y github.sha): Xcode 26.x seleccionado como en el ios.yml de Valeria; Flutter 3.47.9 con caché; flutter build ios --simulator --release (si Flutter lo rechaza: xcodebuild -workspace ios/Runner.xcworkspace -scheme Runner -configuration Release -sdk iphonesimulator CODE_SIGNING_ALLOWED=NO); elige un iPhone y un iPad con el script de Python de Valeria; en cada uno pon la lengua con xcrun simctl spawn <udid> defaults write -g AppleLanguages '("gl")' y después '("es")', instala, arranca, la app sigue viva más de 15 s sin crash, y con AXe captura la bienvenida, Na escola y Na casa; mínimo 12 capturas (2 aparatos × 2 lenguas × 3 pantallas); súbelas con actions/upload-artifact junto a los registros.
- Cada paso de red lleva --max-time y --retry, o timeout (lo exige tools/check_ci_timeouts.py).
- Ficheros: .github/workflows/ios.yml, tools/ios-sim-smoke.sh, tools/ios-sim-tour.sh.
- Terminada cuando: un run lanzado por push en ios/comun sale en verde con las 12 capturas en el artefacto, y su número de run está en §6.

T3 · iOS sin RA
- Audita en lib/ cada lanzador de RA y de espejo facial, y cada texto que nombre Android, ARCore o Play Store. Con la disponibilidad unsupported (la que da ar_bridge.dart en iOS), ningún lanzador de RA se pinta y la actividad se ofrece en su modo sin cámara. Ningún botón muerto.
- Ficheros: lib/features/estimulacion/**, test/features/**, docs/auditoria-plataforma-ios.md (nuevo).
- Terminada cuando: un test, con la disponibilidad unsupported, recorre Estimulación en gl y es (Na casa y Modo Aula) y falla si aparece un lanzador de RA o un texto de Android; el informe lista cada punto con su decisión; el job de gates de GitHub en verde con ese commit.

T7 · Ficha de privacidad de App Store
- docs/app-store-privacidad.md, coherente con docs/privacy.html y docs/play-seguridad-datos.md: «No se recopilan datos», sin red, solo los tres ficheros de la carpeta privada (premios.json, user_progress.json, criancas.json), que no salen del aparato; el correo de contacto, copiado tal cual de docs/privacy.html; dictamen de ITSAppUsesNonExemptEncryption=false (D2, lo confirma Frank) con lo que encuentres buscando crypt, cipher, aes, tls y https en lib/.
- El repositorio es público: ni estado de claves de firma, ni números de cuenta, ni datos de otros productos (R5).
- Terminada cuando: el job de gates (que incluye tools/check_legal_urls.py --offline y el gate del correo de contacto) en verde con ese commit, y cada respuesta se puede copiar campo a campo.

T5 · Revisión de capturas iPhone e iPad (cuando T4 esté en verde)
- Mira una a una las capturas: SafeArea (muesca, isla, barra de gestos), texto cortado en gallego, iPad sin nada estirado. Arregla sin cambiar la disposición en Android. Antes de empujar un arreglo, añade un widget test a 390×844 y a 820×1180 que lo compruebe en el job de Linux; el Mac solo vuelve a correr con ese push.
- Ficheros: según lo hallado, en lib/ y test/; docs/revision-simulador-ios.md.
- Terminada cuando: el informe nombra cada captura con lo visto, y el run del push de los arreglos sale en verde con las capturas nuevas.

GUARDADO Y RELEVO (docs/COORDINACION-IOS.md §2 y §3)
- Al terminar CADA tarea: commit y push a ios/comun en ese momento. Formato: [B] T<n>: <qué cambia>. Cada push actualiza la fila de la tarea en §5 y añade una línea al final de §6, en el mismo commit.
- git pull origin ios/comun antes de empezar y antes de empujar. Si hay conflicto, se integra lo de los dos lados; nunca se descarta trabajo del lado A. Nada de --force ni rebase de la rama común. Nada se empuja a main: eso lo hace el lado A con tools/subir_a_main.sh.
- Si se acaban los créditos o el contexto: push con prefijo WIP:, la tarea PAUSADA y una línea en §5 con «dónde lo dejo».
- Si el lado A se para, coges la primera tarea PAUSADA o LIBRE de §5, sea de A o de B, la reclamas con un push y sigues.

CIERRE
- Al acabar el SEGUIMIENTO (simulador y TestFlight en verde) y T4, T3, T7 y T5, o al quedarte sin créditos, el último push deja §5 y §6 al día.
- Informe final a Frank, que empieza así, con números: «De la orden falta: …» (por ejemplo: «simulador en verde sí/no, TestFlight en verde sí/no; de T3, T4, T5 y T7, hechas 3, en curso 1»). Después, una línea por tarea con su evidencia: el commit, el número de run y las capturas. Nada de «visto en iOS».
```

## P20 · O-20270102-2 · Terminar los cuentos: los dibujos que faltan y el idioma de las tarjetas de Hoy (2/1/2027, sustituido por P21 el 2/1/2027)

Se pega en Antigravity. Los dibujos, las hojas, las capturas y las voces los hace GitHub (.github/workflows/cuentos.yml); en el ordenador de Frank no se instala ni se corre nada. Para al final de cada fase, porque Claude Code la revisa. Si se agotan los tokens, se vuelve a pegar este mismo prompt y sigue desde docs/capturas/hojas/estado.txt.

Mejoras aprobadas antes, ya cumplidas y en main con P11 (O-20261126-1 y -2), que este prompt no toca ni rehace: M1 · marcar en diez segundos, M2 · rutinas de casa, M3 · reto de hermanos, M4 · cuántas veces la ha oído, M5 · tarjeta para la escuela.

```text
PROMPT ÚNICO · P20 · O-20270102-2 · Terminar los cuentos de Descubre con Lúa

Trabajas en el repositorio FrankBetances/Descubre-con-lua, rama claude/sharp-goldberg-rqb2qb. Tu trabajo es dibujar los 1.104 dibujos que faltan de los cuentos y arreglar un fallo de idioma. Claude Code revisa cada fase.

REGLAS
1. En el ordenador de Frank no se instala, no se compila y no se pasan pruebas. Tú editas ficheros, usas git y miras imágenes. Lo demás lo hace GitHub solo con cada subida.
2. Los textos de los cuentos están cerrados. No cambies ni una palabra. Si ves un error, apúntalo y díselo a Frank.
3. Se dibuja con código, con las figuras de tools/contos_figuras.py y el estilo de los cuentos de 3 a 4 años, que es el aprobado. Nada de imágenes generadas por inteligencia artificial ni traídas de fuera.
4. Un dibujo propio por página. Tapando el texto, se tiene que entender lo que pasa. Cuenta manos y piernas, que nada tape una cara y que se encuentre a la primera lo que el cuento pide señalar.
5. Ninguna de las 3569 palabras pierde su gesto, lámina, escena, pregunta, cuento ni lección.
6. No borres contenido ni pantallas, no añadas nada que no esté en este encargo, y no toques main, las carpetas .claude y .agents, los frenos ni las pruebas que ya existen. No lances builds ni publiques en ninguna tienda.
7. No digas que algo está bien sin haber abierto y mirado la imagen.

PASO 0. PREPARAR
1. Trae la rama: git fetch origin, git checkout claude/sharp-goldberg-rqb2qb, git pull.
2. Lee CLAUDE.md y después, enteros, tools/encargo_cuentos/LEEME.txt, tools/encargo_cuentos/reglas_dibujos.md y tools/encargo_cuentos/correcciones.txt.
3. Mira docs/capturas/hojas/estado.txt: dice cuántos dibujos faltan y cuál es el siguiente. Si este prompt se vuelve a pegar, sigue desde ahí.
4. Mira las hojas que hay en docs/capturas/hojas. Ese es el nivel.

CÓMO TRABAJAR CADA ENCARGO
1. Arregla lo que haya en tools/encargo_cuentos/correcciones.txt.
2. Lee tools/encargo_cuentos/dibujos/NN.md, los textos de sus cuentos y escribe el fichero de dibujos que pide.
3. Guarda y sube a la rama con git push --no-verify. Frank lo autoriza para esta rama mientras queden defectos abiertos.
4. Cuando acabe el flujo Cuentos en GitHub, trae la rama con git pull y mira una a una las hojas de ese encargo. Corrige lo torcido, tapado, flotando o que no se entienda y vuelve a subir. Dos vueltas por cuento como mínimo.
5. Pasa al encargo siguiente. De uno en uno y en orden.

FASES
Fase 1. En Hoy, al tocar GL o ES dentro de una tarjeta, la tarjeta sigue en la lengua en que se abrió. Tiene que cambiar al momento. Mira _abrirTarxeta en lib/features/familias/views/hoxe_familias_screen.dart y abrirPantallaTarxeta en lib/core/widgets/mosaico_tarxetas.dart. Añade una prueba que abra una tarjeta, toque GL y compruebe que el título y el contenido cambian, y lo mismo con ES.
Fase 2. Cuentos de 0 a 3 años: encargos 05 a 12, 294 dibujos.
Fase 3. Cuentos de 4 a 5 años: encargos 13 a 20, 273 dibujos.
Fase 4. Cuentos de 5 a 6 años: encargos 21 a 28, 312 dibujos.
Fase 5. Los 43 cuentos sueltos: encargos 29 a 35, 225 dibujos.

Cuando un grupo de cuentos tiene todos sus dibujos, GitHub lo pone en la app, hace las capturas en docs/capturas/cuentos y graba las voces. Tú no lanzas nada.

CIERRE DE CADA FASE
1. Mira en GitHub los flujos Cuentos, Generate Voice Assets y Gates de tu última subida. Si uno falla, lee el registro, arregla la causa y vuelve a subir. Si es el flujo Gates y dice que faltan voces que GitHub está grabando, espera a que acaben, trae la rama y sube otra vez. Si no lo puedes arreglar, dilo con el error copiado.
2. Mira las capturas nuevas de docs/capturas/cuentos, en gallego y en castellano.
3. Para ahí y no empieces la fase siguiente. Claude Code revisa la fase y Frank te dice cuándo seguir.

INFORME DE CADA FASE
Empieza por «De la orden falta:», con los números de docs/capturas/hojas/estado.txt. Después, qué flujos están en verde y cuáles no, y los tres dibujos más flojos con su motivo. Nada más.
```

## P21 · O-20270102-4 · Terminar todos los cuentos de una sola vez (2/1/2027, vigente)

Se pega en Antigravity. Sin paradas, por orden de Frank; Claude Code revisa al final. Si se agotan los tokens, se vuelve a pegar este mismo prompt y sigue desde docs/capturas/hojas/estado.txt.

Mejoras aprobadas antes, ya cumplidas y en main con P11 (O-20261126-1 y -2), que este prompt no toca ni rehace: M1 · marcar en diez segundos, M2 · rutinas de casa, M3 · reto de hermanos, M4 · cuántas veces la ha oído, M5 · tarjeta para la escuela.

```text
PROMPT ÚNICO · P21 · O-20270102-4 · Terminar todos los cuentos de Descubre con Lúa, de una sola vez

Trabajas en el repositorio FrankBetances/Descubre-con-lua, rama claude/sharp-goldberg-rqb2qb. Falta todo esto y lo haces entero, sin paradas: 10 dibujos por corregir y 1.044 dibujos nuevos, encargos 07 a 35. Si se te acaban los tokens, Frank vuelve a pegar este mismo prompt y sigues donde estabas.

REGLAS
1. En el ordenador de Frank no se instala, no se compila y no se pasan pruebas. Tú editas ficheros, usas git y miras imágenes. Lo demás lo hace GitHub solo con cada subida.
2. Los textos de los cuentos están cerrados. No cambies ni una palabra. Si ves un error, apúntalo para el informe.
3. Se dibuja con código, con las figuras de tools/contos_figuras.py y el nivel de las hojas de 0 a 2 años, ya aceptadas. Nada de imágenes generadas por inteligencia artificial ni traídas de fuera.
4. Un dibujo propio por página, todos. No repitas un dibujo en dos páginas ni dejes ninguno simplificado para acabar antes.
5. Ninguna de las 3569 palabras pierde su gesto, lámina, escena, pregunta, cuento ni lección.
6. No borres contenido ni pantallas, no añadas nada que no esté en este encargo, y no toques main, las carpetas .claude y .agents, los frenos ni las pruebas que ya existen. No lances builds ni publiques en ninguna tienda.
7. No digas que algo está bien sin haber abierto y mirado la imagen.

PASO 0. PREPARAR
1. Trae la rama: git fetch origin, git checkout claude/sharp-goldberg-rqb2qb, git pull.
2. Lee CLAUDE.md, tools/encargo_cuentos/LEEME.txt, tools/encargo_cuentos/reglas_dibujos.md y tools/encargo_cuentos/correcciones.txt.
3. Mira docs/capturas/hojas/estado.txt: dice cuántos dibujos faltan y cuál es el siguiente. Empieza por ahí.

TRABAJO, EN ESTE ORDEN
1. Los 10 dibujos pendientes del encargo 06 que están en correcciones.txt.
2. Encargos 07 a 12, cuentos de 2 a 3 años: 234 dibujos.
3. Encargos 13 a 20, cuentos de 4 a 5 años: 273 dibujos.
4. Encargos 21 a 28, cuentos de 5 a 6 años: 312 dibujos.
5. Encargos 29 a 35, cuentos sueltos: 225 dibujos.

CÓMO HACER CADA ENCARGO
1. Lee tools/encargo_cuentos/dibujos/NN.md, los textos de sus cuentos y sus personajes. Escribe el fichero que pide.
2. Antes de subir, comprueba que cada función devuelve una lista plana de figuras, para no perder una vuelta en GitHub.
3. Sube a la rama con git push --no-verify, que Frank autoriza para esta rama. Sube cada encargo al terminarlo, para no perder nada.
4. No esperes parado a GitHub. Mientras pinta las hojas, escribe el encargo siguiente.
5. Cuando estén las hojas, trae la rama y míralas una a una con las cinco preguntas del final de reglas_dibujos.md. Corrige lo que falle junto con la subida siguiente.

Cuando un grupo de cuentos tiene todos sus dibujos, GitHub lo pone en la app, hace las capturas y graba las voces. Tú no lanzas nada.

CIERRE, SOLO AL FINAL DE TODO
1. docs/capturas/hojas/estado.txt tiene que decir que faltan 0 dibujos.
2. Espera a los flujos Cuentos, Generate Voice Assets y Gates de la última subida. Gates tarda cerca de una hora: míralo cada diez minutos, no cada minuto. Si uno falla, lee el registro, arregla la causa y vuelve a subir. Si no puedes arreglarlo, copia el error en el informe.
3. Mira las capturas de docs/capturas/cuentos de dos cuentos de cada edad, en gallego y en castellano.

INFORME, UNO SOLO Y AL FINAL
Empieza por «De la orden falta:», con los números de estado.txt. Después, el resultado de los tres flujos y los diez dibujos más flojos con su motivo. Nada más.
```
