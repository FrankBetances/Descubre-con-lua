# Auditoría de plataforma iOS y RA en `lib/` (T3)

Auditoría de lanzadores de realidad aumentada (RA), espejo facial con cámara y referencias a Android, ARCore o Play Store en `lib/` y en los textos mostrados en Estimulación, para garantizar que en iOS (`ArAvailability.unsupported`, D4) no se pinte ningún botón muerto ni texto de Android y toda la actividad STEAM se ofrezca en su modo sin cámara.

## 1. Búsqueda de bifurcaciones de plataforma en `lib/`

- Comando: `grep -rn "Platform.isAndroid\|Platform.isIOS\|AndroidView\|defaultTargetPlatform" lib`
- Resultado: **0 coincidencias**.
- Decisión: mantener la detección por capacidad (`ArBridge.checkAvailability()`) sin acoplar widgets a `Platform.isIOS`. En iOS el canal nativo `com.earlify.descubreconlua/ar` no existe, `MethodChannelArBridge` captura `MissingPluginException` y devuelve `ArAvailability.unsupported` (`available: false`).

## 2. Inventario de puntos encontrados y decisión

| Punto (`fichero:símbolo`) | Qué hace / qué texto muestra | Decisión T3 |
| --- | --- | --- |
| `lib/features/estimulacion/ar/ar_bridge.dart` (`MethodChannelArBridge.checkAvailability`) | Llama al canal nativo `com.earlify.descubreconlua/ar`; ante `MissingPluginException` devuelve `ArAvailability.unsupported`. | **Mantener.** Fuente única de disponibilidad para Estimulación. |
| `lib/features/estimulacion/views/estimulacion_screen.dart` (`EstimulacionScreen`, `_BloqueRa`, clave `estimulacion_abrir_ra`) | Pintaba siempre el botón `FilledButton.icon` («Abrir escena na mesa» / `Icons.view_in_ar_rounded`) sin consultar `ArBridge`. | **Cambiar.** Inyectar `ArBridge` (por defecto `MethodChannelArBridge`) y comprobar disponibilidad en `_cargar()`. Cuando `!available`, **no se pinta `estimulacion_abrir_ra`**; se conserva todo el contenido STEAM (título, guía adulta, actividad facial, frase en inglés con `BotonEscuchar`) y se muestra directamente el bloque sin cámara (`estimulacion_ra_sen_camara`: láminas de soporte, vocabulario y eventos con voz). |
| `lib/features/estimulacion/views/ar_actividad_screen.dart` (`_TarxetaEscenaRa`, `ar_btn_abrir_mesa`) | Pintaba el botón de cámara/RA «Abrir escena na mesa» aunque `available == false`. | **Cambiar.** Solo se pinta cuando `_arDispoñible` es `true`. Cuando `available == false`, no se pinta ningún botón de cámara ni botón muerto. |
| `lib/features/estimulacion/views/ar_actividad_screen.dart` (`_TarxetaEspelloFacial`, `ar_btn_abrir_espello`) | Pintaba el botón «Espello de Lúa (cámara frontal)» aunque `available == false`. | **Cambiar.** Solo se pinta cuando `_arDispoñible && hasFrontCamera`. Se conserva el título, la guía y la frase en inglés de la actividad facial para hacerla cara a cara con la persona adulta. |
| `lib/features/estimulacion/views/ar_actividad_screen.dart` (`ar_aviso_sen_camara`, `ui.ra.avisoSenArcore`) | Mostraba el aviso «Este aparello non ten cámara nin soporte ARCore…» (nombra explícitamente **ARCore**). | **Cambiar.** Cuando `available == false` por plataforma sin RA (`unsupported` o `available == false`), no se muestra el banner con la palabra `ARCore`; se abre directamente `_VersionSenCamaraCard`. |
| `lib/features/estimulacion/views/ar_actividad_screen.dart` (`_VersionSenCamaraCard`, `escena.fallbackInstrucion`) | Mostraba `fallback_instrucion` de `assets/content/escoita/ar_estimulacion.json`, cuya primera frase dice «Este aparello non ten cámara nin soporte ARCore. Podedes xogar igual coas láminas…». | **Cambiar.** En `_VersionSenCamaraCard`, se filtra la frase que nombra `ARCore` cuando `!arDispoñible` para mostrar solo la indicación neutra del juego con láminas y voz, sin tocar los JSON ni romper gates de contenido. |
| `lib/features/docentes/views/recursos_docentes_screen.dart` (`recurso_ra`) y `lib/features/familias/views/explorar_familias_screen.dart` (`explorar_ra`) | Tarjetas de acceso que abren `ArActividadScreen`. Vigiladas por `tools/check_estimulacion_asombro.py` (exige los 11 iconos en Explorar y los 16 en Recursos). | **Mantener entradas.** Al abrirlas con `ArAvailability.unsupported`, `ArActividadScreen` presenta directamente la actividad STEAM en modo sin cámara, sin botones de cámara ni menciones a Android/ARCore. |
| `lib/features/creditos/credits_screen.dart` (líneas 178–179, 388) | Atribución legal Apache 2.0 de `ARCore SDK, Filament & MediaPipe` (usados en la build Android). | **Mantener.** Es texto de licencias de código abierto en Créditos, no un lanzador ni texto de Estimulación. |
| `lib/features/laminas/views/lamina_detail_screen.dart` (líneas 49–50) | Indica «diante dun espello de man» / «delante de un espejo de mano». | **Mantener.** Se refiere a un espejo físico de mano, no a la cámara del móvil. |
| `lib/features/calendario/**` | Comentarios internos en código sobre Android 15 (borde a borde) y dianas táctiles de 48 dp. Ningún texto visible en pantalla. | **Sin cambios.** Solo comentarios de código. |

## 3. Verificación (TDD rojo → verde)

- Test dedicado: `test/features/ios_sin_ra_test.dart`.
  - Simula iOS dejando el canal `com.earlify.descubreconlua/ar` sin manejador nativo (`MissingPluginException` → `ArAvailability.unsupported`).
  - Recorre `EstimulacionScreen` y `ArActividadScreen` en `gl` y `es`, en **Na casa** (`enAula: false`) y **Modo Aula** (`enAula: true`).
  - Exige ausencia de `estimulacion_abrir_ra`, `ar_btn_abrir_mesa`, `ar_btn_abrir_espello`, `Icons.view_in_ar_rounded`, `Icons.face_retouching_natural_rounded` y de cualquier `Text` que contenga `Android`, `ARCore`, `Play Store` o `Google Play`.
  - Exige que el modo sin cámara (`estimulacion_ra_sen_camara` y `ar_version_sen_camara`) esté visible con el contenido STEAM íntegro.
- Estado antes del cambio: **rojo** (pintaba `estimulacion_abrir_ra`, `ar_btn_abrir_mesa`, `ar_btn_abrir_espello` y textos con `ARCore`).
- Estado tras el cambio: **verde**, junto con `test/features/ar_estimulacion_test.dart`, `flutter analyze`, `flutter test` y `bash tools/gates.sh`.
