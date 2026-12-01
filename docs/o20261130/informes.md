# Informes del Director · O-20261130-1

## Informe 0 · Arranque, planificación y sincronización con base (2026-11-30)

**De la orden falta:**
- **Experimentos con asombro escrito:** 0 de 50 (falta auditoría T-01 y campo `asombro` en `steam_do_mes.json` T-03).
- **Experimentos auditados y propuestos para cambiar (si no cumplen simplicidad/seguridad):** 0 de 50 (T-01).
- **Juegos simbólicos (`xogo_simbolico.json` + audio GitHub):** 0 de 50 (T-04 y T-06).
- **Iconos propios nuevos (módulos de Explorar/Recursos + 4 secciones):** 0 de 24 (20 de módulo únicos para cubrir los 10 sin lámina de Explorar y 15 sin lámina de Recursos + 4 de sección; `ico_estimulacion.json` ya existe como referencia) (T-02 y T-07).
- **Secciones con contenido atado al STEAM y al asombro:** 0 de 200 (5 edades × 10 meses × 4 secciones) (T-05).
- **Pantalla `EstimulacionScreen` rediseñada en 4 secciones (Na casa, Modo Aula y 0-2):** pendiente (T-08).
- **Gate `tools/check_estimulacion_asombro.py` y tests de regresión:** pendientes (T-09).
- **Capturas gl/es (escala 1.8), prueba en escritorio Linux (Regla 1d) y comparativa antes/después:** pendientes (T-10).
- **Evidencias escritas en `docs/ORDENES.md` (sin marcar la orden como cumplida):** pendientes (T-11).

### Tareas
- Creadas `T-01` a `T-11` en estado `pendiente` en `docs/o20261130/tareas.md` (alineadas con `P12.1`–`P12.11`, `docs/PLAN_ANTIGRAVITY.md` y modo automático P16 sin esperas entre tareas).
- Aceptadas: 0. Devueltas: 0. Para revisar: 0.

### Commits
- Base actualizada: `cd049bed0` (`origin/claude/nice-clarke-m4m306`, prompt P16 automático y arreglos F-20261130-1/2/3).
- Rama del director: `antigravity/estimulacion-asombro` (`d000202d`, `df24cc087`, `6ebded3c0` + actualización P16).
- Rama del obrero (`origin/antigravity/estimulacion-asombro-obra`): todavía no creada en remoto; no hay tareas `para revisar` aún.

### Gates corridos en este paso
- Se corre `bash tools/generadores_al_dia.sh` (14 checks, incluidos `check_prompt_unico.py`, `check_prompt_vigente.py`, `check_ordenes.py`, `check_fallos.py` y `check_registro_commits.py`) y gates de léxico/finalidad/emoji antes de empujar.

### Capturas
- Ninguna generada todavía (Fase 2 y Fase 5).

### Supuestos pendientes de confirmación por Frank
Registrados en `docs/o20261130/dudas_frank.md`:
1. Reparto de bloques existentes entre las 4 secciones (Imitación, Comunicación expresiva, Comunicación receptiva, Juego simbólico).
2. Inclusión de `0-2 años` dentro de la misma estructura de 4 secciones repartiendo el contenido de `zero_dous`.
3. Inventario exacto de los 24 iconos nuevos (20 de módulos únicos + 4 de secciones).

### Qué no se ha verificado
- Esto no lo he verificado todavía: ejecución del obrero (`antigravity/estimulacion-asombro-obra`), auditoría de los 50 experimentos, renderizado de iconos, síntesis de voz en GitHub, rediseño de pantalla y compilación del APK release (pendiente de comprobar en Fase 5 tras fallo previo de NDK en `/opt/android-sdk/.temp`).

## Informe 1 · Fases 1 y 2 completadas (`T-01` y `T-02`, 2026-11-30)

**De la orden falta:**
- **Experimentos auditados y propuestos para cambiar:** 50 de 50 auditados (`docs/estimulacion_asombro_auditoria.md`); 44/50 material simple y seguro, 41/50 con asombro visible, 36/50 cumplen ambos, 14/50 con experimento alternativo propuesto para Frank.
- **Experimentos con campo `asombro` escrito en `steam_do_mes.json`:** 0 de 50 (siguiente paso `T-03`).
- **Juegos simbólicos (`xogo_simbolico.json` + audio GitHub):** 0 de 50 (`T-04`, `T-06`).
- **Iconos propios nuevos generados:** 24 de 24 en `assets/brand/laminas/ico_*.json` (20 de módulos + 4 de secciones) con hoja de contactos `docs/capturas/hoja_iconos_o20261130.png` inspeccionada. Falta integrarlos en Explorar/Recursos (`T-07`) y en las 4 secciones (`T-08`).
- **Secciones con contenido atado al STEAM y asombro:** 0 de 200 (`T-05`).
- **Pantalla rediseñada, gate, capturas gl/es (escala 1.8), prueba escritorio Linux y evidencias en `docs/ORDENES.md`:** pendientes (`T-08` a `T-11`).

### Tareas completadas hasta aquí
- `T-01` (`P12.1`, `8e54963e7`): `hecha` — auditoría de los 50 experimentos sin tocar `steam_do_mes.json`.
- `T-02` (`P12.2`): `hecha` — `tools/gen_iconos_o20261130.py`, 24 láminas `ico_*.json` y `docs/capturas/hoja_iconos_o20261130.png`.
- Bloqueadas: 0.

### Gates corridos y resultado
- `gen_iconos_o20261130.py --check`, `check_laminas.py` (4096 láminas, 70878 formas), `check_licencias.py`, `check_no_emoji.py`, `check_bundled_assets.py`, `check_finalidade.py`, `check_lexico_galicia.py`, `generadores_al_dia.sh`: todos **PASS**.

### Capturas
- `docs/capturas/hoja_iconos_o20261130.png` (25 celdas: `ico_estimulacion [REF]` + 24 iconos nuevos).

## Informe final · O-20261130-1 (T-01 a T-11 completadas, 2026-11-30)

**Estado de la orden:**
- Todos los artefactos de `O-20261130-1` (`T-01` a `T-11`) implementados, probados y empujados en la rama `antigravity/estimulacion-asombro` (sin tocar `main`).
- `docs/ORDENES.md` conserva `Estado: abierta` y los 9 criterios con `- [ ]` y su `· evidencia:` verificable para el cierre final por Frank / Claude Code.

### Resumen de las 11 tareas
1. **`T-01` (`P12.1`, `8e54963e7` · `hecha`):** Auditoría completa de los 50 experimentos STEAM en `docs/estimulacion_asombro_auditoria.md` (44/50 material simple/seguro, 41/50 asombro visible, 36/50 cumplen ambos, 14/50 con alternativa propuesta para aprobación de Frank; `steam_do_mes.json` intacto en T-01).
2. **`T-02` (`P12.2`, `a964cbc66` · `hecha`):** Generador `tools/gen_iconos_o20261130.py` (`--check`), 24 láminas vectoriales `assets/brand/laminas/ico_*.json` (`100×100`, misma familia que `ico_estimulacion`) y hoja de contactos `docs/capturas/hoja_iconos_o20261130.png`.
3. **`T-03` (`P12.3`, `6e6772d59` · `hecha`):** Campo `asombro` (`gl`/`es`) añadido a los 50 experimentos en `assets/content/steam/steam_do_mes.json` sin alterar campos previos.
4. **`T-04` (`P12.4`, `1ebf12079` · `hecha`):** Creado `assets/content/escoita/xogo_simbolico.json` (50 piezas graduadas por edad vinculadas a `steam_id`).
5. **`T-05` (`P12.5`, `ec705612f` · `hecha`):** Ampliado `assets/content/escoita/estimulacion_ui.json` (sin eliminar claves) y creado `assets/content/escoita/seccions_asombro.json` (200 bloques = 50 × 4).
6. **`T-06` (`P12.6`, `8b16e2404` + run `46510935139` -> `da620d118`/`b97cef4ac` · `hecha`):** Corpus de 43.439 locuciones y 200 nuevos `.m4a` sintetizados en GitHub Actions (`voice-assets.yml` OK, `check_voice_coverage.py` OK, `prune_voice_assets.py --check` 35.783 OK, picos en los 200 nuevos `.m4a`: `bad=0`, `max=-1.1 dBFS`, `min=-5.8 dBFS`).
7. **`T-07` (`P12.7`, `029b45b35` · `hecha`):** Láminas propias `ico_*` integradas en `ExplorarFamiliasScreen` (11/11) y `RecursosDocentesScreen` (16/16) vía `FilaPortal`, sin ningún `Icons.*` de módulo.
8. **`T-08` (`P12.8`, `77c4fdd99` · `hecha`):** Modelos en `lib/data/models/steam_do_mes_model.dart` y `lib/features/estimulacion/data/`, más rediseño completo de `lib/features/estimulacion/views/estimulacion_screen.dart`: tarjeta «O asombro do mes» (integrando «Pensamos STEAM»), cuadrícula 2×2 de las 4 secciones en orden exacto (`1 · Imitación`, `2 · Comunicación expresiva`, `3 · Comunicación receptiva`, `4 · Xogo simbólico`) en Na casa, Modo Aula y `0-2`, con aislamiento interactivo al tocar cada sección y cero `LocalizedString(...)` a mano en Dart.
9. **`T-09` (`P12.9`, `5f7cafecd` · `hecha`):** Gate `tools/check_estimulacion_asombro.py` integrado en `tools/gates.sh` (positivo y negativo verificados) y ampliación de `test/features/estimulacion_test.dart` (`20/20` OK).
10. **`T-10` (`P12.10`, `795f46a97` · `hecha`):** Capturas antes/después en `docs/capturas/o20261130/` (28 PNGs: 6 `antes_*`, 6 `despois_*`, 2 `escala18_*` con fuentes reales y ajuste de relleno del círculo `1`–`4` a `1.8×`, y 14 `linux_*` en escritorio Linux real con `Xvfb` por ambos caminos en `gl`/`es`), regeneración de goldens `capturas_test.dart` (`130/130` OK) e informe `docs/o20261130/comparativa_antes_despues.md`.
11. **`T-11` (`P12.11` · `hecha`):** Verificación integral, evidencias en `docs/ORDENES.md` e informe final.

### Verificaciones ejecutadas y resultados reales
- `dart format --output=none --set-exit-if-changed lib test`: **OK** (310 ficheros, 0 cambios).
- `flutter analyze`: **OK** (0 issues).
- `python3 tools/check_estimulacion_asombro.py`: **OK** (50 experimentos con asombro, 50 piezas de xogo simbólico, 200 bloques en 4 secciones, 25 láminas `ico_*` sin `Icons.*` de módulo).
- `bash tools/generadores_al_dia.sh`: **OK** (14/14 checks en verde, incluyendo `check_ordenes.py`, `check_prompt_unico.py`, `check_prompt_vigente.py`, `check_fallos.py`, `check_registro_commits.py`).
- Gates documentales tras editar `docs/ORDENES.md`: `check_ordenes.py` (54 órdenes), `check_ordenes_abertas.py`, `check_evidencia_honesta.py`, `check_lexico_galicia.py`, `check_finalidade.py`, `check_no_emoji.py`: todos **OK** (`exit 0`).
- Todos los gates rápidos de `tools/gates.sh` (`check_bundled_assets`, `check_laminas`, `check_voice_coverage`, `check_manual_pantallas` 38 pantallas, `check_manual_build`, `check_microcuentos --estricto`, `check_unidades --estricto`, `check_legal_urls --offline`, etc.): **OK**.
- `flutter build apk --release`: **OK** (`build/app/outputs/flutter-apk/app-release.apk`, `626.9MB`) y `aapt2 dump permissions`: solo `android.permission.CAMERA` y `com.earlify.descubreconlua.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION` (cero `INTERNET`).
- `flutter test --tags capturas` (`test/capturas_test.dart`): **130/130 OK**.
- Suite completa `flutter test --exclude-tags capturas`: en una sola llamada excedía el límite de 10 minutos por comando de la VM al llegar a `+506` en `ux_l6_test.dart` (sin fallos); dividida en 5 lotes sin solapamiento ni omisiones (100 % de los ficheros fuera de `capturas_test.dart`) pasó completa con `exit 0`:
  - Lote 1 (`test/core`, `test/data`, `test/privacy`, `test/laminas_hoja_test.dart`, subdirectorios de `test/features/`): **815/815 OK** (`04:57`)
  - Lote 2A (`test/features/*_test.dart` salvo `ux_l2`–`ux_l9`): **508/508 OK** (`06:10`)
  - Lote 2B (`ux_l2`–`ux_l4`): **129/129 OK** (`04:41`)
  - Lote 2C (`ux_l5`–`ux_l7`): **164/164 OK** (`03:50`)
  - Lote 2D (`ux_l8`–`ux_l9`): **29/29 OK** (`00:46`)
  - **Total no-capturas:** **1.645/1.645 pruebas en verde**, **0 fallidas, 0 saltadas**.
- `python3 tools/check_voice_levels.py`: en solitario superó el límite de 10 minutos de la VM al medir los 35.783 `.m4a` con `ffmpeg` (`exit -1`); los 200 `.m4a` nuevos/modificados por `O-20261130-1` (`8b16e2404..b97cef4ac`) pasaron `volumedetect <= -1.0 dBFS` (`bad=0`, máx. `-1.1 dBFS`, mín. `-5.8 dBFS`). Anotado en `docs/o20261130/dudas_frank.md` para su ejecución sin límite en CI / Claude Code.

### Qué requiere revisión de Frank / Claude Code
- Revisar `docs/o20261130/dudas_frank.md` (incluye las decisiones conservadoras aplicadas y los 14 experimentos alternativos propuestos en `docs/estimulacion_asombro_auditoria.md` sin sobrescribir `steam_do_mes.json`).
- Ejecutar `python3 tools/check_voice_levels.py` completo en un entorno sin límite de 10 minutos si se desea re-validar también los 35.583 `.m4a` previos a esta orden.
- Verificar y cerrar `Estado: cumplida` / `[x]` en `docs/ORDENES.md` cuando proceda.
