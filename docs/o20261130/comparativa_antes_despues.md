# Comparativa antes / después · O-20261130-1

Todas las capturas están en [`docs/capturas/o20261130/`](../../capturas/o20261130/) y en [`docs/capturas/`](../../capturas/) (`capturas_test.dart --update-goldens`), verificadas visualmente en gallego (`gl`) y castellano (`es`), además de la ejecución real en escritorio Linux con `Xvfb` sobre copia temporal (`/tmp/lua_linux_1d`, Regla 1d).

## 1. Módulos de Explorar Familias (Na casa) y Recursos Docentes (Modo Aula)

| Pantalla / Idioma | Antes (base `cd049bed0`) | Después (iconos vectoriales propios `ico_*`) | Qué cambia |
| --- | --- | --- | --- |
| **Explorar Familias (`gl`)** | `docs/capturas/o20261130/antes_explorar-familias-gl.png` | `docs/capturas/o20261130/despois_explorar-familias-gl.png` · `docs/capturas/explorar-familias-gl.png` | 10 módulos pasan de `Icons.*` planos a láminas propias `ico_*` de la familia `ico_estimulacion` (11/11). |
| **Explorar Familias (`es`)** | `docs/capturas/o20261130/antes_explorar-familias-es.png` | `docs/capturas/o20261130/despois_explorar-familias-es.png` · `docs/capturas/explorar-familias-es.png` | Igual en castellano, más recorrido real en Linux (`linux_03_casa_explorar_gl.png`, `linux_04_casa_explorar_es.png`). |
| **Recursos Docentes (`gl`)** | `docs/capturas/o20261130/antes_recursos-docentes-gl.png` | `docs/capturas/o20261130/despois_recursos-docentes-gl.png` · `docs/capturas/recursos-docentes-gl.png` | 15 filas pasan de `Icons.*` a láminas propias `ico_*` (16/16); se mantiene la flecha `chevron_right_rounded`. |
| **Recursos Docentes (`es`)** | `docs/capturas/o20261130/antes_recursos-docentes-es.png` | `docs/capturas/o20261130/despois_recursos-docentes-es.png` · `docs/capturas/recursos-docentes-es.png` | Igual en castellano y recorrido real en Linux (`linux_06_aula_recursos_gl.png`, `linux_07_aula_recursos_es.png`). |
| **Hoja de los 24 iconos nuevos** | — | `docs/capturas/hoja_iconos_o20261130.png` | 25 celdas etiquetadas (`ico_estimulacion [REF]` + 20 módulos + 4 secciones de Estimulación). |

## 2. Estimulación del lenguaje y el pensamiento (`EstimulacionScreen`)

| Vista | Antes (`cd049bed0`) | Después (O-20261130-1) | Qué cambia |
| --- | --- | --- | --- |
| **Na casa (`gl` / `es`, entrada superior)** | `docs/capturas/o20261130/antes_estimulacion-gl.png` · `antes_estimulacion-es.png` | `docs/capturas/o20261130/despois_estimulacion-gl.png` · `despois_estimulacion-es.png` | Sustituye el listado plano por la tarjeta superior «O asombro do mes / El asombro del mes» (experimento, asombro con audio, material en una línea, seguridad, pregunta de pensar y los 4 momentos de «Pensamos STEAM»). |
| **Escala de texto `1.8` a `360×780` (`gl` / `es`)** | — | `docs/capturas/o20261130/escala18_estimulacion_gl.png` · `escala18_estimulacion_es.png` | Cuadrícula 2×2 y tarjetas sin solapes ni desbordamientos a escala 1.8. |
| **Recorrido real en escritorio Linux (`Xvfb`) — Na casa** | — | `docs/capturas/o20261130/linux_01_welcome.png` · `linux_02_casa_hoxe_gl.png` · `linux_08_casa_estimulacion_top_gl.png` · `linux_09_casa_estimulacion_grid_gl.png` · `linux_10_casa_estimulacion_grid_es.png` | Camino completo `Bienvenida → Na casa → alta → Hoxe → Estimulación` verificado por pulsación real en Linux. |
| **Recorrido real en escritorio Linux (`Xvfb`) — Modo Aula (0-2)** | — | `docs/capturas/o20261130/linux_05_aula_hoxe_gl.png` · `linux_11_aula_estimulacion_top_gl.png` · `linux_12_aula_estimulacion_grid_gl.png` · `linux_13_xogo_simbolico_0_2_gl.png` · `linux_14_xogo_simbolico_0_2_es.png` | Camino `Modo Aula → Recursos → Estimulación → 4. Xogo simbólico` con el icono propio, instrucción de espera en silencio y enlace al experimento STEAM y asombro en `gl` y `es`. |
