# Informes del Director · O-20261130-1

## Informe 0 · Arranque y planificación (2026-11-30)

**De la orden falta:**
- **Experimentos con asombro escrito:** 0 de 50 (falta auditoría T-01 y campo `asombro` en `steam_do_mes.json` T-03).
- **Experimentos auditados y propuestos para cambiar (si no cumplen simplicidad/seguridad):** 0 de 50 (T-01).
- **Juegos simbólicos (`xogo_simbolico.json` + audio GitHub):** 0 de 50 (T-04 y T-06).
- **Iconos propios nuevos (módulos de Explorar/Recursos + 4 secciones):** 0 de 24 (20 de módulo únicos para cubrir los 10 sin lámina de Explorar y 15 sin lámina de Recursos, más 4 de sección; `ico_estimulacion.json` ya existe como referencia) (T-02 y T-07).
- **Secciones con contenido atado al STEAM y al asombro:** 0 de 200 (5 edades × 10 meses × 4 secciones) (T-05).
- **Pantalla `EstimulacionScreen` rediseñada en 4 secciones (Na casa, Modo Aula y 0-2):** pendiente (T-08).
- **Gate `tools/check_estimulacion_asombro.py` y tests de regresión:** pendientes (T-09).
- **Capturas gl/es (escala 1.8), prueba en escritorio Linux (Regla 1d) y comparativa antes/después:** pendientes (T-10).
- **Evidencias escritas en `docs/ORDENES.md` (sin cerrar la orden):** pendientes (T-11).

### Tareas
- Creadas `T-01` a `T-11` en estado `pendiente` en `docs/o20261130/tareas.md`.
- Aceptadas: 0. Devueltas: 0.

### Commits
- Base: `a73c74ea` (`origin/claude/nice-clarke-m4m306`).
- Rama del director: `antigravity/estimulacion-asombro`.

### Gates corridos en este paso
- No se modificó código ni contenido de la app; se correrán los gates sobre `docs/o20261130/*` antes de empujar.

### Capturas
- Ninguna generada todavía (Fase 2 y Fase 5).

### Supuestos pendientes de confirmación por Frank
Registrados en `docs/o20261130/dudas_frank.md`:
1. Reparto de bloques existentes entre las 4 secciones (Imitación, Comunicación expresiva, Comunicación receptiva, Juego simbólico).
2. Inclusión de `0-2 años` dentro de la misma estructura de 4 secciones repartiendo el contenido de `zero_dous`.
3. Inventario exacto de los 24 iconos nuevos (20 de módulos únicos + 4 de secciones).

### Qué no se ha verificado
- Esto no lo he verificado todavía: ejecución del obrero, auditoría de los 50 experimentos, renderizado de iconos, síntesis de voz en GitHub, rediseño de pantalla y compilación del APK release (durante el `/env-setup` previo falló la descarga/descompresión de NDK `28.2.13676358` en `/opt/android-sdk/.temp`; se verificará de nuevo en Fase 5).
