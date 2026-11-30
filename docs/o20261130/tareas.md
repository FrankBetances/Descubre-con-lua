# Plan de tareas · O-20261130-1

- **Orden:** `O-20261130-1` (`docs/ORDENES.md`, líneas 701–725)
- **Rama única:** `antigravity/estimulacion-asombro` (un solo agente ejecuta `T-01` a `T-11` seguidas y se revisa cada tarea antes de darla por hecha)
- **Base:** `origin/claude/nice-clarke-m4m306` (`cd049bed0` / último merge)
- **Estados posibles:** `pendiente` | `en obra` | `hecha` | `bloqueada`

## Reglas operativas (AGENTE ÚNICO · SIN ESPERAS)
1. Al empezar, y cada vez que se reanude, hace `git fetch origin`, `git checkout antigravity/estimulacion-asombro`, `git pull`, `git merge --no-edit origin/claude/nice-clarke-m4m306` y activa `git config core.hooksPath tools/git-hooks` (nunca `--no-verify`).
2. **Sin esperas:** hace `T-01` a `T-11` seguidas, en orden, sin parar entre una y otra hasta terminar las 11.
3. **Revisión propia antes de marcar `hecha`:** relee el diff entero, corre en local `tools/gates.sh` y los tests de la tarea, mira las capturas en `gl` y `es` si hay cambio visual, y comprueba que la evidencia cumple su criterio de `O-20261130-1` sin borrar ni sustituir nada.
4. Si un gate sigue en rojo tras intentar arreglarlo, marca la tarea `bloqueada`, anota el error exacto en `docs/o20261130/dudas_frank.md` y continúa con la siguiente tarea que no dependa de ella.
5. **Commits y registro (`docs/PLAN_ANTIGRAVITY.md`):** cada tarea `T-01`..`T-11` corresponde a su paso `P12.1`..`P12.11`. Todo commit empieza por su paso y dos puntos (`P12.1: ...`, nunca `wip T-XX:`). Cada paso añade su fila en `## Registro de commits` de `docs/PLAN_ANTIGRAVITY.md` (el primer commit del paso con `este` y el siguiente poniendo el SHA corto). Commit y push cada fichero o lote (máximo cada 30 minutos).
6. **Audios:** nunca se generan en local. Solo con `.github/workflows/voice-assets.yml` en GitHub (`gh workflow run voice-assets.yml --ref antigravity/estimulacion-asombro -f lang=all`), esperando a verde y haciendo `git pull`.
7. **Seguridad y producto:** sin borrar ni sustituir contenido existente (R-BORRAR); sin lenguaje clínico (`check_finalidade.py`); usar `neno/nena` y `niño/niña` (`check_lexico_galicia.py`); sin emoji del sistema (`check_no_emoji.py`); sin licencias NC/ND (`check_licencias.py`); sin permisos nuevos ni `INTERNET`.

---

## Resumen de estado

| Tarea | Fase | Estado | Título |
| --- | --- | --- | --- |
| T-01 | Fase 1 | `hecha` | Auditoría de los 50 experimentos STEAM (`docs/estimulacion_asombro_auditoria.md`) |
| T-02 | Fase 2 | `hecha` | Generador de 24 iconos vectoriales propios + hoja de contactos |
| T-03 | Fase 3 | `hecha` | Añadir campo `asombro` (`gl`/`es`) a los 50 experimentos de `steam_do_mes.json` |
| T-04 | Fase 3 | `hecha` | Crear `assets/content/escoita/xogo_simbolico.json` (50 piezas graduadas por edad) |
| T-05 | Fase 3 | `hecha` | Contenido JSON de las 4 secciones (`estimulacion_ui.json` + `seccions_asombro.json`) |
| T-06 | Fase 3 | `hecha` | Corpus de voz y generación de audios en GitHub (`Generate Voice Assets`) |
| T-07 | Fase 4 | `hecha` | Integrar los 20 iconos propios en Explorar y Recursos (cero `Icons.*` de módulo) |
| T-08 | Fase 4 | `hecha` | Modelos Dart y rediseño completo de `EstimulacionScreen` en 4 secciones |
| T-09 | Fase 4 | `hecha` | Gate `tools/check_estimulacion_asombro.py` en `tools/gates.sh` y tests de regresión |
| T-10 | Fase 5 | `hecha` | Capturas antes/después (`capturas_test.dart`, escala 1.8) y prueba real en escritorio Linux (Regla 1d) |
| T-11 | Fase 5 | `hecha` | Verificación integral (`tools/gates.sh`, `flutter test`) y evidencias en `docs/ORDENES.md` |

---

## Fase 1 · Auditoría de los 50 experimentos

### T-01 · Auditoría de los 50 experimentos STEAM
- **Estado:** `hecha` · **Evidencia:** `docs/estimulacion_asombro_auditoria.md` (50/50 auditados: 44/50 material simple y seguro, 41/50 con asombro visible, 36 cumplen ambos, 14 con propuesta alternativa; `steam_do_mes.json` sin cambios; `check_finalidade.py`, `check_lexico_galicia.py`, `check_no_emoji.py`, `generadores_al_dia.sh` OK).
- **Qué se hace:**
  - Leer todos los 50 experimentos de `assets/content/steam/steam_do_mes.json` (5 cursos: `curso_0_2`, `curso_2_3`, `curso_3_4`, `curso_4_5`, `curso_5_6` × 10 meses).
  - Crear `docs/estimulacion_asombro_auditoria.md` con una tabla de exactamente **50 filas** y estas 5 columnas:
    1. `id`, edad, mes y título en castellano;
    2. `¿Material simple?` (`sí` o `no`, y por qué: material de casa o del aula, sin compra especial, pocos minutos, seguridad: adulto al lado, 0-3 sin piezas que quepan en la boca, sin calor/cortantes/productos no de cocina, agua en poca cantidad);
    3. `¿Tiene asombro visible?` (`sí` o `no`, y cuál: cambio visible o audible inesperado delante del niño o de la niña);
    4. `Asombro propuesto (gl / es)`;
    5. `Experimento alternativo (si no cumple)` (mismo fenómeno y mismo mes, con material, pasos y seguridad; si cumple, indicar «No hace falta»).
  - **Prohibido modificar `assets/content/steam/steam_do_mes.json` en esta tarea.**
- **Ficheros:**
  - `docs/estimulacion_asombro_auditoria.md` (nuevo)
- **Criterios de O-20261130-1:**
  - Criterio 7 (momento de asombro de los 50 experimentos, en gl y es)
  - Criterio 8 (cada experimento es simple y seguro; los que no cumplan se proponen para cambiar sin cambiarlos antes del sí de Frank)
- **Evidencia requerida:**
  - Recuento explícito en el documento: 50/50 experimentos auditados, cuántos cumplen material simple, cuántos tienen asombro visible y cuántos llevan propuesta alternativa.
  - `python3 tools/check_finalidade.py`, `python3 tools/check_lexico_galicia.py`, `python3 tools/check_no_emoji.py` y `tools/gates.sh` en verde.

---

## Fase 2 · Iconos propios

### T-02 · Generador de 24 iconos vectoriales propios + hoja de contactos
- **Estado:** `hecha` · **Evidencia:** `tools/gen_iconos_o20261130.py --check`, 24 láminas `assets/brand/laminas/ico_*.json` (100×100, mismas esquinas/trazo/paleta que `ico_estimulacion.json`), `docs/capturas/hoja_iconos_o20261130.png` inspeccionada visualmente, `check_laminas.py` (4096 láminas, 70878 formas OK), `check_licencias.py`, `check_no_emoji.py`, `check_bundled_assets.py` OK.
- **Qué se hace:**
  - Crear el script `tools/gen_iconos_o20261130.py` (con flag `--check` para verificar determinismo) que genera **24** láminas vectoriales nuevas en `assets/brand/laminas/` con el mismo formato que `assets/brand/laminas/ico_estimulacion.json`:
    - rejilla `vb: 100`, `vh: 100`;
    - tarjeta base `rrect` (`x: 6, y: 6, w: 88, h: 88, r: 22, sw: 3`), misma familia de trazo (`sw` entre 2.5 y 3.5) y esquinas redondeadas;
    - colores coherentes con `assets/brand/palette.json` y la armonía visual de `ico_estimulacion.json`;
    - 100% geométricos originales generados por el script (sin emoji, sin activos de terceros NC/ND).
  - Lista exacta de los **24 iconos nuevos** (los 20 módulos que hoy usan `Icons.*` en Explorar y Recursos + las 4 secciones de Estimulación; `ico_estimulacion.json` ya existe y se usa como referencia):
    - **Compartidos Explorar + Recursos (5):** `ico_ingles`, `ico_ciencia`, `ico_contos_dialogados`, `ico_steam_do_ano`, `ico_ra`
    - **Solo Explorar (5):** `ico_contos`, `ico_movemento`, `ico_ler`, `ico_laminas`, `ico_xogos_escoita`
    - **Solo Recursos (10):** `ico_asembleas`, `ico_dinamicas`, `ico_cancions`, `ico_programacion`, `ico_repaso`, `ico_escoita`, `ico_colocacions`, `ico_sons`, `ico_vocabulario`, `ico_estratexias`
    - **4 secciones de Estimulación (4):** `ico_est_imitacion`, `ico_est_expresiva`, `ico_est_receptiva`, `ico_est_simbolico`
  - El mismo script genera la hoja de contactos `docs/capturas/hoja_iconos_o20261130.png` renderizando los 24 iconos nuevos con `ico_estimulacion.json` al lado como referencia (25 celdas etiquetadas).
- **Ficheros:**
  - `tools/gen_iconos_o20261130.py` (nuevo)
  - `assets/brand/laminas/ico_*.json` (24 ficheros nuevos)
  - `docs/capturas/hoja_iconos_o20261130.png` (nuevo)
- **Criterios de O-20261130-1:**
  - Criterio 1 (láminas propias de la misma familia que `ico_estimulacion` para todos los módulos de Explorar y Recursos)
  - Criterio 2 y 3 (icono propio para cada una de las 4 secciones)
- **Evidencia requerida:**
  - `python3 tools/gen_iconos_o20261130.py --check`
  - `python3 tools/check_laminas.py`
  - `python3 tools/check_licencias.py`
  - `python3 tools/check_no_emoji.py`
  - `python3 tools/check_bundled_assets.py`
  - `tools/gates.sh` en verde y hoja de contactos `docs/capturas/hoja_iconos_o20261130.png` inspeccionable.

*(Sin parada: al acabar `T-02`, el obrero sigue directamente con `T-03`–`T-11`. El director revisa en lote las tareas `para revisar` cuando esté activo y escribe su informe en `docs/o20261130/informes.md`.)*

---

## Fase 3 · Contenido

### T-03 · Añadir campo `asombro` (`gl` y `es`) a los 50 experimentos en `steam_do_mes.json`
- **Estado:** `hecha` · **Evidencia:** `assets/content/steam/steam_do_mes.json` con 50/50 `asombro.gl` y `asombro.es` no vacíos y cero campos previos modificados; `generadores_al_dia.sh` (14/14 OK), `check_finalidade.py`, `check_lexico_galicia.py`, `check_sin_repetir.py`, `check_no_emoji.py` OK.
- **Qué se hace:**
  - Añadir el campo `"asombro": {"gl": "...", "es": "..."}` a cada uno de los 50 experimentos de `assets/content/steam/steam_do_mes.json`, tomando los textos validados en `docs/estimulacion_asombro_auditoria.md` (T-01).
  - **Regla R-BORRAR:** no borrar, sustituir ni alterar ningún campo existente de ningún experimento. Los experimentos alternativos de T-01 permanecen solo como propuesta en la auditoría.
- **Ficheros:**
  - `assets/content/steam/steam_do_mes.json` (editado: solo se añade `asombro` en los 50 objetos)
- **Criterios de O-20261130-1:**
  - Criterio 7 (los 50 experimentos STEAM tienen escrito su momento de asombro en gl y es)
- **Evidencia requerida:**
  - Verificación de diff (cero campos existentes modificados o eliminados, 50/50 con `asombro.gl` y `asombro.es` no vacíos).
  - `bash tools/generadores_al_dia.sh`, `python3 tools/check_finalidade.py`, `python3 tools/check_lexico_galicia.py`, `python3 tools/check_sin_repetir.py`, `tools/gates.sh` en verde.

### T-04 · Crear `assets/content/escoita/xogo_simbolico.json` (50 piezas)
- **Estado:** `hecha` · **Evidencia:** `assets/content/escoita/xogo_simbolico.json` con 50/50 piezas graduadas por edad (0-2 real, 2-3 muñeco, 3-4 objeto por otro, 4-6 secuencias/papeles) atadas a `steam_id` y `asombro`; `check_finalidade.py`, `check_lexico_galicia.py`, `check_sin_repetir.py`, `check_no_emoji.py`, `generadores_al_dia.sh` OK. (Audios de `frase_modelo` pendientes de GitHub en `T-06`).
- **Qué se hace:**
  - Crear `assets/content/escoita/xogo_simbolico.json` con exactamente **50 piezas** (5 cursos `curso_0_2`..`curso_5_6` × 10 meses 1..10).
  - Cada pieza incluye:
    - `curso`, `mes`, `steam_id`, `steam_titulo` (`gl`/`es`), `parte_steam` (`gl`/`es`),
    - `asombro` (`gl`/`es`, retomando el del experimento del mes),
    - `espera_adulto` (`gl`/`es`, instrucción corta de esperar en silencio unos segundos tras el asombro),
    - `que_fai_adulto` (`gl`/`es`),
    - `que_fai_neno` (`gl`/`es`),
    - `frase_modelo` (`gl`/`es`).
  - Graduación estricta por edad:
    - `curso_0_2`: acciones reales con el objeto;
    - `curso_2_3`: acciones sobre un muñeco;
    - `curso_3_4`: un objeto que hace de otro;
    - `curso_4_5` y `curso_5_6`: secuencias y papeles.
  - Ninguna cadena pide repetir ni traducir (`check_sin_repetir.py`), sin vocabulario clínico (`check_finalidade.py`), usando `neno/nena` y `niño/niña` (`check_lexico_galicia.py`).
- **Ficheros:**
  - `assets/content/escoita/xogo_simbolico.json` (nuevo)
- **Criterios de O-20261130-1:**
  - Criterio 5 (nombra el experimento STEAM del mes y la parte que trabaja)
  - Criterio 6 (Juego simbólico con contenido propio por mes y edad en JSON gl y es)
  - Criterio 9 (parte del momento de asombro del mes)
- **Evidencia requerida:**
  - 50/50 piezas presentes y graduadas por edad.
  - `python3 tools/check_finalidade.py`, `python3 tools/check_lexico_galicia.py`, `python3 tools/check_sin_repetir.py`, `python3 tools/check_no_emoji.py`, `tools/gates.sh` en verde.

### T-05 · Contenido JSON de las 4 secciones (`estimulacion_ui.json` y `seccions_asombro.json`)
- **Estado:** `hecha` · **Evidencia:** `assets/content/escoita/estimulacion_ui.json` ampliado sin borrar claves previas + `assets/content/escoita/seccions_asombro.json` (50 entradas × 4 secciones = 200 bloques, incluido `0-2`); `check_finalidade.py`, `check_lexico_galicia.py`, `check_sin_repetir.py`, `check_no_emoji.py`, `generadores_al_dia.sh` OK.
- **Qué se hace:**
  - Ampliar `assets/content/escoita/estimulacion_ui.json` **sin borrar ninguna clave existente**, añadiendo:
    - textos de la tarjeta superior «O asombro do mes / El asombro del mes» (rótulo, material en una línea, pregunta de pensar tipo «Que cres que pasará? / ¿Qué crees que pasará?», seguridad);
    - definición de las 4 secciones en el orden de Frank (`imitacion`, `expresiva`, `receptiva`, `simbolico`) con título (`gl`/`es`), subtítulo casa/aula (`gl`/`es`), icono (`ico_est_*`) e instrucción corta de espera en silencio tras el asombro;
    - etiquetas necesarias para la vista de sección y para 0-2 en las 4 secciones, de modo que la pantalla no lleve ningún texto escrito a mano en Dart.
  - Crear `assets/content/escoita/seccions_asombro.json` con **50 entradas** (5 cursos × 10 meses), cada una con las **4 secciones** (`imitacion`, `expresiva`, `receptiva`, `simbolico` = **200 bloques**), donde cada bloque:
    - referencia `steam_id`, nombra el experimento STEAM del mes y qué parte de él trabaja (`gl`/`es`),
    - retoma el momento de asombro del mes (`gl`/`es`),
    - lleva su instrucción corta de espera en silencio y la acción concreta de esa sección (reutilizando y enlazando los bloques existentes: `modelo` + RA espejo facial + gestos de `progresion` en Imitación; `progresion` en Expresiva; `escoita` + órdenes TPR en Receptiva; `xogo_simbolico` en Juego simbólico; y repartiendo el contenido de `zero_dous` / `acopros_0_2` para `curso_0_2`).
- **Ficheros:**
  - `assets/content/escoita/estimulacion_ui.json` (ampliado, sin borrar claves previas)
  - `assets/content/escoita/seccions_asombro.json` (nuevo)
- **Criterios de O-20261130-1:**
  - Criterio 2, 3, 4, 5 y 9
- **Evidencia requerida:**
  - 50 entradas × 4 secciones = 200 bloques completos en `gl` y `es`.
  - `python3 tools/check_finalidade.py`, `python3 tools/check_lexico_galicia.py`, `python3 tools/check_sin_repetir.py`, `python3 tools/check_no_emoji.py`, `tools/gates.sh` en verde.

### T-06 · Corpus de voz y generación de audios en GitHub (`Generate Voice Assets`)
- **Estado:** `hecha` · **Evidencia:** `tools/voice_corpus.py` + `voice-corpus.json` (43.439 locuciones); `voice-assets.yml` run `46510935139` (`completed`/`success` -> `da620d118`, `b97cef4ac`) sintetizó los 200 audios (`100 gl` + `100 es`); `check_voice_coverage.py` (43.439/43.439 OK), `prune_voice_assets.py --check` (35.783 gravacións OK), picos de los 200 nuevos audios `<= -1.1 dBFS` (`bad=0`) y `generadores_al_dia.sh` (14/14 OK).
- **Qué se hace:**
  - Actualizar `tools/voice_corpus.py` para incluir las nuevas locuciones con voz (`gl` y `es`) de `assets/content/escoita/xogo_simbolico.json` (`frase_modelo` en `gl` y `es`) y `assets/content/steam/steam_do_mes.json` (`asombro` en `gl` y `es`, si se reproduce con botón de voz).
  - Seguir **estrictamente** el protocolo «AUDIOS: TODOS SE GENERAN EN GITHUB»:
    1. En local: `python3 tools/export_voice_corpus.py` (no genera audio).
    2. Commit y push a `antigravity/estimulacion-asombro-obra`.
    3. Lanzar el workflow en GitHub: `gh workflow run voice-assets.yml --ref antigravity/estimulacion-asombro-obra -f lang=all`.
    4. Esperar a que acabe en verde (`gh run list --workflow voice-assets.yml --branch antigravity/estimulacion-asombro-obra`), sin empujar nada a la rama mientras corre.
    5. `git pull` en `antigravity/estimulacion-asombro-obra`.
    6. Verificar en local `python3 tools/check_voice_coverage.py`, `python3 tools/prune_voice_assets.py --check`, `python3 tools/check_voice_levels.py` y `tools/gates.sh`.
  - Si `gh workflow run` falla o no tiene permisos, anotar el error exacto en `docs/o20261130/dudas_frank.md`, marcar T-06 como `devuelta` con ese motivo y no generar ni suplir audios en local.
- **Ficheros:**
  - `tools/voice_corpus.py` (editado)
  - `voice-corpus.json` (actualizado por `export_voice_corpus.py`)
  - `assets/voice/*.m4a`, `assets/voice_pack/*.m4a`, `voice-assets-manifest.*.json` (generados y commiteados por GitHub Actions)
- **Criterios de O-20261130-1:**
  - Criterio 6 (audio `gl` y `es` de Juego simbólico generado en GitHub)
- **Evidencia requerida:**
  - ID/URL del run en verde de `voice-assets.yml`, `check_voice_coverage.py`, `prune_voice_assets.py --check`, `check_voice_levels.py` y `tools/gates.sh` en verde.

---

## Fase 4 · Pantalla, iconos en portales, gate y tests

### T-07 · Integrar los 20 iconos propios en Explorar y Recursos
- **Estado:** `hecha` · **Evidencia:** `lib/core/widgets/fila_portal.dart`, `lib/features/familias/views/explorar_familias_screen.dart` (11/11 módulos con `ico_*`) y `lib/features/docentes/views/recursos_docentes_screen.dart` (16/16 módulos con `ico_*`); `dart format`, `flutter analyze` (0 issues), `flutter test test/features/estimulacion_test.dart test/features/portales_seleccion_ux_test.dart test/features/portales_escala_test.dart test/features/ux_l6_test.dart` (158/158 OK).
- **Qué se hace:**
  - Actualizar `lib/features/familias/views/explorar_familias_screen.dart` para que los 11 módulos usen `LaminaEscena` con su icono propio (`ico_*`, manteniendo `ico_estimulacion`), eliminando el uso de `Icons.*` como icono de módulo.
  - Actualizar `lib/features/docentes/views/recursos_docentes_screen.dart` para que los 16 módulos pasen su `laminaClave: 'ico_*'` a `FilaPortal`, eliminando el uso de `Icons.*` como icono de módulo (se mantiene la flecha de navegación `chevron_right_rounded` propia de `FilaPortal`).
- **Ficheros:**
  - `lib/features/familias/views/explorar_familias_screen.dart`
  - `lib/features/docentes/views/recursos_docentes_screen.dart`
- **Criterios de O-20261130-1:**
  - Criterio 1 (cada módulo de Explorar y Recursos usa su lámina propia sin `Icons.*` de módulo)
- **Evidencia requerida:**
  - `dart format --output=none --set-exit-if-changed .`, `flutter analyze`, `flutter test test/features/estimulacion_test.dart test/features/portales_seleccion_ux_test.dart test/features/portales_escala_test.dart` y `tools/gates.sh` en verde.

### T-08 · Modelos Dart y rediseño completo de `EstimulacionScreen`
- **Estado:** `hecha` · **Evidencia:** `steam_do_mes_model.dart` (`asombro`, `lido`), `estimulacion_ui.dart`, `ar_estimulacion_model.dart`, `xogo_simbolico_model.dart`, `seccions_asombro_model.dart`, y `estimulacion_screen.dart` rediseñada entera (tarjeta «O asombro do mes» + «Pensamos STEAM», cuadrícula 2×2 de 4 seccións en Na casa, Modo Aula e 0-2, cero `LocalizedString(...)` a mano); `dart format`, `flutter analyze` (0 issues), `flutter test estimulacion_test.dart ar_estimulacion_test.dart steam_do_mes_test.dart` (23/23 OK).
- **Qué se hace:**
  - Actualizar `lib/data/models/steam_do_mes_model.dart` para exponer `asombro` (`LocalizedString`).
  - Actualizar `lib/features/estimulacion/data/estimulacion_ui.dart` y añadir los modelos/cargadores de `assets/content/escoita/xogo_simbolico.json` y `assets/content/escoita/seccions_asombro.json`.
  - Rediseñar entera `lib/features/estimulacion/views/estimulacion_screen.dart` (Regla 6: rediseñar, no parchear):
    1. Arriba: tarjeta «O asombro do mes / El asombro del mes» con título del experimento, qué va a sorprender (`asombro`), material en una línea, aviso de seguridad y pregunta de pensar («¿qué crees que pasará?»), integrando todo el contenido de «Pensamos (STEAM)» sin perder nada.
    2. Debajo: cuadrícula 2×2 con las 4 secciones en el orden exacto de Frank:
       - `1` Imitación (`ico_est_imitacion`)
       - `2` Comunicación expresiva (`ico_est_expresiva`)
       - `3` Comunicación receptiva (`ico_est_receptiva`)
       - `4` Xogo simbólico / Juego simbólico (`ico_est_simbolico`)
    3. Al abrir cada sección (para la edad y mes elegidos): muestra el vínculo al experimento STEAM y la parte que trabaja, el momento de asombro, la instrucción corta de espera en silencio para el adulto, y el contenido repartido:
       - Imitación: «Háblale así (el modelo)», Realidad aumentada con Lúa (espejo facial y escena) y gestos de «Palabras que crecen».
       - Comunicación expresiva: «Palabras que crecen».
       - Comunicación receptiva: «Escucha (el par)» y órdenes TPR del experimento.
       - Juego simbólico: pieza de `xogo_simbolico.json` con su frase modelo y botón de voz `gl`/`es`.
    4. Misma estructura de 4 secciones en **Na casa**, **Modo Aula** y **0-2 años** (repartiendo el contenido de `zero_dous` / `acopros_0_2` sin perder nada).
    5. Cero cadenas de interfaz en español/gallego escritas a mano en el widget: todo sale de los JSON.
    6. Sin desbordes a 360×780 y escala de texto 1.8 en `gl` y `es`.
- **Ficheros:**
  - `lib/data/models/steam_do_mes_model.dart`
  - `lib/features/estimulacion/data/estimulacion_ui.dart`
  - `lib/features/estimulacion/data/xogo_simbolico_model.dart` (nuevo, o en `lib/data/models/`)
  - `lib/features/estimulacion/data/seccions_asombro_model.dart` (nuevo, o en `lib/data/models/`)
  - `lib/features/estimulacion/views/estimulacion_screen.dart`
- **Criterios de O-20261130-1:**
  - Criterios 2, 3, 4, 5, 6, 7 y 9
- **Evidencia requerida:**
  - `dart format --output=none --set-exit-if-changed .`, `flutter analyze`, `flutter test test/features/estimulacion_test.dart test/features/ar_estimulacion_test.dart test/features/steam/steam_do_mes_test.dart` y `tools/gates.sh` en verde.

### T-09 · Gate `tools/check_estimulacion_asombro.py` en `tools/gates.sh` y tests de regresión
- **Estado:** `hecha` · **Evidencia:** `tools/check_estimulacion_asombro.py` (en `tools/gates.sh`) OK en repo y exit code `1` en copia temporal con `asombro` roto; `test/features/estimulacion_test.dart` ampliado (`20/20` OK en `gl`/`es`, Na casa/Modo Aula/0-2 a escala 1.8 y 27 módulos con láminas `ico_*`); `dart format` + `flutter analyze` (0 issues).
- **Qué se hace:**
  - Crear `tools/check_estimulacion_asombro.py` y registrarlo en `tools/gates.sh`. Debe fallar (exit != 0) si:
    1. algún experimento de los 50 en `assets/content/steam/steam_do_mes.json` no tiene `asombro` en `gl` o `es`;
    2. falta alguna pieza de las 50 (5 edades × 10 meses) en `assets/content/escoita/xogo_simbolico.json` o le falta algún campo requerido;
    3. alguna sección de alguna edad o mes (200 bloques) en `seccions_asombro.json` no nombra su experimento STEAM y el asombro que trabaja;
    4. algún módulo en `explorar_familias_screen.dart` o `recursos_docentes_screen.dart` usa `Icons.*` como icono de módulo o referencia una `ico_*` que no existe en `assets/brand/laminas/`.
  - Ampliar `test/features/estimulacion_test.dart` (sin borrar coberturas válidas existentes) para exigir:
    - las 4 secciones en el orden exacto (`Imitación`, `Comunicación expresiva`, `Comunicación receptiva`, `Xogo simbólico` / `Juego simbólico`) en `gl` y `es`, en Na casa, Modo Aula y 0-2;
    - que todo lo existente antes (`Escucha`, `Palabras que crecen`, `Háblale así`, `Pensamos STEAM` y `Realidad aumentada`) sigue visible dentro de alguna sección o en la tarjeta de asombro;
    - que todos los módulos de Explorar y Recursos pintan `LaminaEscena` con su icono propio y ninguno usa `Icons.*` como icono de módulo;
    - ausencia de desbordes a escala de texto 1.8 en `gl` y `es`.
- **Ficheros:**
  - `tools/check_estimulacion_asombro.py` (nuevo)
  - `tools/gates.sh` (editado: añadir el gate)
  - `test/features/estimulacion_test.dart` (editado)
- **Criterios de O-20261130-1:**
  - Criterios 1, 2, 3, 4, 5, 7 y 9
- **Evidencia requerida:**
  - `python3 tools/check_estimulacion_asombro.py` en verde (y probado con fallo simulado en copia temporal si procede).
  - `flutter test test/features/estimulacion_test.dart` y `tools/gates.sh` en verde.

---

## Fase 5 · Verificación, capturas y evidencias

### T-10 · Capturas antes/después, `test/capturas_test.dart` y prueba en escritorio Linux (Regla 1d)
- **Estado:** `hecha` · **Evidencia:** 28 PNGs en `docs/capturas/o20261130/` (antes desde `cd049bed0`, después de `capturas_test.dart --update-goldens` 130/130 OK, escala 1.8 con fontes reais e recheo do círculo `1`–`4`, e proba real en escritorio Linux `Xvfb` polos 2 camiños `Na casa → Hoxe/Explorar → Estimulación` e `Modo Aula → Recursos → Estimulación` en `gl`/`es`), `docs/o20261130/comparativa_antes_despues.md`, `check_manual_pantallas.py` (38 OK), `check_manual_build.py` OK.
- **Qué se hace:**
  - Guardar capturas de **antes** (desde las capturas actuales o renderizadas del commit base `a73c74ea` en copia temporal) y de **después** en `gl` y `es` (también con escala de texto 1.8) de Explorar, Recursos y Estimulación (Na casa, Modo Aula y 0-2).
  - Regenerar capturas con `flutter test --tags capturas --update-goldens test/capturas_test.dart`.
  - Arrancar la app en escritorio Linux con `Xvfb` sobre una **copia temporal fuera del repositorio** (como exige `CLAUDE.md` §1d), recorrer los dos caminos reales:
    1. `Na casa → Hoxe → Estimulación del lenguaje y el pensamiento` (y `Na casa → Explorar`);
    2. `Modo Aula → Recursos → Estimulación del lenguaje y el pensamiento` (y `Modo Aula → Recursos`);
    capturar en `gl` y `es`, guardarlas en `docs/capturas/o20261130/` e inspeccionarlas.
  - Crear `docs/o20261130/comparativa_antes_despues.md` con las capturas de antes y después juntas para que Frank compare.
- **Ficheros:**
  - `docs/capturas/o20261130/*.png` (nuevas)
  - `docs/o20261130/comparativa_antes_despues.md` (nuevo)
  - `docs/capturas/*.png` (si `test/capturas_test.dart` actualiza las del manual; verificar `check_manual_build.py`)
- **Criterios de O-20261130-1:**
  - Criterios 1, 2, 3 y verificación Fase 5
- **Evidencia requerida:**
  - Rutas exactas de todas las capturas (gl, es, escala 1.8, escritorio Linux y antes/después) y `tools/gates.sh` en verde.

### T-11 · Gates completos, `flutter test` y evidencias en `docs/ORDENES.md`
- **Estado:** `hecha` · **Evidencia:** todos los gates rápidos y `generadores_al_dia.sh` (14/14 OK), `dart format` (310 ficheros, 0 cambios), `flutter analyze` (0 issues), `flutter build apk --release` (`626.9MB`) + `aapt2` (solo `CAMERA` y receiver local, 0 `INTERNET`), `capturas_test.dart` (`130/130` OK), suite completa `--exclude-tags capturas` (`1.645` pruebas OK en 5 lotes sin solapamiento ni omisiones), `200` nuevos `.m4a` verificados (`<= -1.1 dBFS`), y evidencias escritas en `docs/ORDENES.md` manteniendo `Estado: abierta` y `- [ ]`.
- **Qué se hace:**
  - Ejecutar `tools/gates.sh` entero y `flutter test --exclude-tags capturas` entero en local y confirmar todo en verde.
  - Escribir la evidencia comprobable al lado de cada uno de los 9 criterios de `O-20261130-1` en `docs/ORDENES.md`, **manteniendo `Estado: abierta` y sin marcar la orden como cumplida** (la revisión final y cierre los hace Claude Code / Frank).
  - Confirmar que `python3 tools/check_ordenes.py`, `python3 tools/check_ordenes_abertas.py`, `python3 tools/check_evidencia_honesta.py` y `tools/gates.sh` pasan en verde.
- **Ficheros:**
  - `docs/ORDENES.md` (solo la sección `O-20261130-1`, evidencias)
- **Criterios de O-20261130-1:**
  - Todos los 9 criterios de `O-20261130-1`
- **Evidencia requerida:**
  - Salida completa en verde de `tools/gates.sh` y `flutter test --exclude-tags capturas`.
