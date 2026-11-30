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
