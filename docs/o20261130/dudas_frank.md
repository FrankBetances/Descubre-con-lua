# Dudas y supuestos pendientes de Frank · O-20261130-1

Ninguna duda detiene el trabajo: aquí se registra cada decisión conservadora aplicada para que Frank pueda revisarla o ajustarla al final.

## Supuestos aplicados desde el inicio (2026-11-30)

1. **Reparto de los bloques existentes en las 4 secciones**
   - **Opción aplicada:**
     - `1 · Imitación`: «Fálalle así / Háblale así (o modelo)», «Realidade aumentada con Lúa» (espejo facial y escena) y los gestos de «Palabras que medran / Palabras que crecen».
     - `2 · Comunicación expresiva`: «Palabras que medran / Palabras que crecen».
     - `3 · Comunicación receptiva`: «Escoita / Escucha (o par)» y las órdenes con el cuerpo (TPR del experimento).
     - `4 · Xogo simbólico / Juego simbólico`: contenido nuevo en `assets/content/escoita/xogo_simbolico.json`.
     - Tarjeta superior «O asombro do mes / El asombro del mes»: integra «Pensamos (STEAM)» sin perder nada.
   - **Reversible:** sí, sin borrar ningún bloque.

2. **0-2 años con la misma estructura de 4 secciones**
   - **Opción aplicada:** `curso_0_2` usa las mismas 4 secciones que el resto de cursos, repartiendo todo el contenido de `zero_dous` / `acopros_0_2` entre ellas para que no se pierda nada.
   - **Reversible:** sí, `zero_dous` permanece intacto en `estimulacion_ui.json`.

3. **Experimentos que no cumplan simplicidad o seguridad en la auditoría (Fase 1)**
   - **Opción aplicada:** se mantiene intacto el experimento existente en `assets/content/steam/steam_do_mes.json` (solo se añade el campo `asombro`), y el experimento alternativo queda escrito como propuesta en `docs/estimulacion_asombro_auditoria.md` (R-BORRAR).

4. **Reutilización de iconos entre Explorar y Recursos**
   - **Opción aplicada:** los 5 módulos que aparecen tanto en Explorar como en Recursos (`ingles/palabras`, `ciencia`, `contos_dialogados`, `steam_do_ano`, `ra`) comparten su lámina propia (`ico_*`), igual que ya ocurre con `ico_estimulacion`. Total: 20 iconos nuevos de módulo + 4 de sección = 24 iconos nuevos.

5. **Nota operativa de verificación en esta VM (2 vCPUs, límite de 10 minutos por comando)**
   - `python3 tools/check_voice_levels.py` (sobre los 35.783 `.m4a` del corpus) superó el límite de 10 minutos por comando en esta VM (`exit -1`); los 200 `.m4a` nuevos/modificados en `O-20261130-1` (`8b16e2404..b97cef4ac`) sí se verificaron con `ffmpeg volumedetect` (`bad=0`). Conviene que CI / Claude Code corra `check_voice_levels.py` completo sin límite de 10 minutos.
   - `flutter test --exclude-tags capturas` en una sola invocación también alcanzaba el límite de 10 minutos en `ux_l6_test.dart`; dividido en 5 lotes sin solapamiento cubriendo el 100 % de los ficheros de test fuera de `capturas_test.dart`, aprobó las **1.645 pruebas** con `exit 0` (`815 + 508 + 129 + 164 + 29`), además de `capturas_test.dart` (**130/130**).
