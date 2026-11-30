# Bitácora de estado · O-20261130-1

| Campo | Valor |
| --- | --- |
| **Fecha** | 2026-11-30 |
| **Agente** | Agente único (`antigravity/estimulacion-asombro`) |
| **Tarea** | `T-06` (`P12.6`) en obra (lanzando síntesis en GitHub) |
| **Qué quedó hecho** | Ampliado `tools/voice_corpus.py` con `asombro` (`steam_do_mes.json`) y `frase_modelo` (`xogo_simbolico.json`), y exportado `voice-corpus.json` (43.439 locuciones: 100 `gl` + 100 `es` pendientes de síntesis en GitHub). |
| **Qué falta de esa tarea** | Lanzar y esperar `gh workflow run voice-assets.yml --ref antigravity/estimulacion-asombro -f lang=all`, hacer `git pull` con las 200 grabaciones `.m4a`, y verificar `check_voice_coverage.py`, `prune_voice_assets.py --check` y `check_voice_levels.py`. |
| **Siguiente paso exacto** | Mientras `voice-assets.yml` corre en GitHub (sin empujar nada a la rama), avanzar en local con `T-07` (`explorar_familias_screen.dart` y `recursos_docentes_screen.dart`); al terminar el workflow en verde, hacer `git pull`, verificar `T-06` y cerrarla como `hecha`. |
| **Último commit** | `ec705612f` (`P12.5`; se actualiza con `P12.6` a medias) |

---

## Historial

- **2026-11-30 · `P12.0` (`d000202d`–`ba8ec46de`):** Plan, sincronización con base `cd049bed0`, `core.hooksPath` activado.
- **2026-11-30 · `P12.1` (`8e54963e7` · `T-01` hecha):** Auditoría de 50 experimentos en `docs/estimulacion_asombro_auditoria.md` (36 cumplen ambos, 14 con alternativa propuesta).
- **2026-11-30 · `P12.2` (`a964cbc66` · `T-02` hecha):** Generador `tools/gen_iconos_o20261130.py`, 24 iconos propios `ico_*.json` y hoja de contactos `docs/capturas/hoja_iconos_o20261130.png`.
- **2026-11-30 · `P12.3` (`6e6772d59` · `T-03` hecha):** Campo `asombro` (`gl`/`es`) añadido a los 50 experimentos en `assets/content/steam/steam_do_mes.json`.
- **2026-11-30 · `P12.4` (`1ebf12079` · `T-04` hecha):** Creado `assets/content/escoita/xogo_simbolico.json` (50 piezas graduadas por edad).
- **2026-11-30 · `P12.5` (`ec705612f` · `T-05` hecha):** Ampliado `estimulacion_ui.json` y creado `seccions_asombro.json` (200 bloques).
- **2026-11-30 · `P12.6` (`T-06` en obra):** Exportado `voice-corpus.json` (43.439 locuciones; 100 `gl` + 100 `es` para `voice-assets.yml` en GitHub).
