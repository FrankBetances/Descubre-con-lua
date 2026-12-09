# Plan de trabajo · Descubre con Lúa en iOS (Flutter, compilado en la nube)

**Rama común:** `ios/comun` · **Autor:** lado A (Opus) · **Fecha:** 9/12/2026
**Orden:** O-20261209-1 (`docs/ORDENES.md`) · **Coordinación:** [`docs/COORDINACION-IOS.md`](./COORDINACION-IOS.md)
**Estado del producto en iOS:** no visto en iOS (nada compilado todavía).

Reglas para todas las tareas:

- Todo en GitHub y automático (D5 de `docs/COORDINACION-IOS.md` §8, que manda
  sobre este plan): nada se instala ni se compila en el ordenador de Frank; los
  gates los corre `ios.yml` en Linux con cada push a `ios/comun`, y el Mac
  (`macos-15`) arranca solo cuando cambia código y los gates salen en verde.
- `android/` no se toca. Si una tarea lo necesitara, se para y se pregunta.
- Ninguna tarea puede decir «visto en iOS»: como mucho «en simulador».

## 1. Olas y reparto (A y B nunca tocan los mismos ficheros en la misma ola)

```
Ola 1 (paralelo):  [A] T1 ios/ generado      | [B] T3 iOS sin RA (lib/)   | [B] T7 privacidad App Store
Ola 2 (paralelo):  [A] T2 puente Swift        | [B] T4 ios.yml
Ola 3:             [B] T5 revisión de capturas iPhone/iPad + arreglos de disposición
Ola 4 (Frank):     [A] T6 firma + TestFlight sin EAS  ──►  [Frank] T8 iPhone/iPad reales
Fuera del hito:    ARKit (solo con el «sí» de Frank, D4)
```

## 2. Tareas

### T1 · Generar `ios/` (lado A)
- **Qué:** `flutter create --platforms=ios --org com.earlify --project-name descubre_con_lua .`
  sobre la rama, sin tocar `android/` ni `lib/`. Bundle
  `com.earlify.descubreconlua` (D1, decidido por Frank el 9/12/2026) en `Runner.xcodeproj` (las tres
  configuraciones). `ITSAppUsesNonExemptEncryption=false` en `Info.plist` (D2,
  a confirmar por Frank). Nombre visible «Descubre con Lúa». Sin
  `UIBackgroundModes`, sin `NSAppTransportSecurity` relajado, sin ninguna clave
  de red. **Sin `NSCameraUsageDescription`** mientras no haya RA en iOS (D4).
  Icono de iOS generado desde la misma rejilla de Lúa (`assets/brand/lua_head.txt`
  vía `tools/build_launcher_icons.py`), 1024×1024 sin canal alfa.
- **Ficheros:** `ios/**`, `tools/build_launcher_icons.py` (solo añadir la salida iOS).
- **Dónde corre:** local (Linux genera `ios/` sin Xcode); el build, en T4.
- **Terminada cuando:** `git diff --stat main -- android/` vacío; un gate
  nuevo `tools/check_ios_plist.py` (en `tools/gates.sh`) falla si el bundle no
  es el de D1, si falta `ITSAppUsesNonExemptEncryption`, si aparece
  `UIBackgroundModes`, `NSAllowsArbitraryLoads` o una descripción de uso de
  cámara/micrófono sin RA; `flutter analyze` y `flutter test` en verde.

### T2 · Puente Swift del canal de audio (lado A)
- **Qué:** en `ios/Runner/AppDelegate.swift` (o un fichero propio
  `ios/Runner/LuaAudioChannel.swift`), el canal `com.earlify.descubreconlua/audio`
  con el **mismo contrato que `MainActivity.kt`** (ver §4 de la coordinación):
  `play` (reanudar si es el mismo asset; `EMPTY_ASSET`; `ASSET_UNAVAILABLE`;
  velocidad con `enableRate`/`rate`), `onCompleted` al acabar, `pause`, `stop`,
  `release`, `filesDir`. Audio con `AVAudioPlayer` y `AVAudioSession`
  categoría `.playback`, **sin** modo en segundo plano. La ruta del asset se
  resuelve con `FlutterDartProject.lookupKey(forAsset:)`. `filesDir` =
  Application Support de la app, creada si no existe y marcada
  `isExcludedFromBackup = true` (los datos no salen del aparato, tampoco a
  iCloud). El canal de RA no se implementa en iOS: Dart ya devuelve
  `unsupported`.
- **Ficheros:** `ios/Runner/*.swift`.
- **Dónde corre:** local para escribir; compila y se prueba en T4.
- **Terminada cuando:** el job macOS de T4 compila; en el simulador se llama a
  `filesDir` y a `play` de una grabación real (paso de prueba en el workflow,
  con el registro del simulador sin `ASSET_UNAVAILABLE`); tabla método a
  método Kotlin ↔ Swift en el commit. «No oído en iOS» hasta T8.

### T3 · iOS sin RA (lado B)
- **Qué:** auditar en `lib/` cada lanzador de RA y de espejo facial y cada texto
  que nombre Android, ARCore o Play. En iOS (`Platform.isIOS`, o mejor la
  disponibilidad `unsupported` que ya da `ar_bridge.dart`), los lanzadores no
  se pintan y la actividad se ofrece en su modo sin cámara. Ningún botón muerto.
- **Ficheros:** `lib/features/estimulacion/**`, `test/features/**`,
  `docs/auditoria-plataforma-ios.md` (nuevo).
- **Dónde corre:** local.
- **Terminada cuando:** test que, con la disponibilidad `unsupported`, recorre
  las pantallas de Estimulación en gl y es y exige que no haya ningún lanzador
  de RA ni texto de Android; el informe lista cada punto con su decisión;
  gates, analyze y test en verde.

### T4 · `.github/workflows/ios.yml` (lado B)
- **Qué**, copiando el método de `FrankBetances/Valeria:ios/comun/.github/workflows/ios.yml`
  y adaptado a Flutter:
  - `on:` `push` a `ios/comun` (solo el job de gates) y `workflow_dispatch`;
    `paths-ignore` de `docs/**.md`, `docs/**.html`, `docs/capturas/**`,
    `README.md`, `CLAUDE.md`; `concurrency` con `cancel-in-progress`.
  - Job `gates` en `ubuntu-latest`: Flutter 3.47.9, `bash tools/gates.sh`,
    `flutter analyze`, `flutter test`.
  - Job `simulador` en `macos-15`, **solo con `workflow_dispatch`**, con
    `timeout-minutes`: Xcode 26.x, Flutter 3.47.9,
    `flutter build ios --simulator --release` (si Flutter lo rechaza,
    `xcodebuild -configuration Release -sdk iphonesimulator CODE_SIGNING_ALLOWED=NO`);
    instalar en un simulador iPhone y uno iPad; vivo más de 15 s sin crash;
    capturas con AXe en gl y es de la bienvenida y de los dos caminos
    (Na escola y Na casa); subir capturas y registros como artefacto.
  - Pasos de red con `--max-time`/`--retry` o `timeout` (lo exige
    `tools/check_ci_timeouts.py`).
- **Ficheros:** `.github/workflows/ios.yml`, `tools/ios-sim-smoke.sh`,
  `tools/ios-sim-tour.sh`.
- **Dónde corre:** `ubuntu-latest` + `macos-15`.
- **Terminada cuando:** un run de `workflow_dispatch` en verde en `ios/comun`
  con al menos 12 capturas (2 aparatos × 2 lenguas × 3 pantallas) en el
  artefacto, y su número de run en la bitácora.

### T5 · Revisión de capturas iPhone e iPad (lado B)
- **Qué:** mirar una a una las capturas de T4: SafeArea (muesca, isla, barra
  de gestos), `RenderFlex` cortado en gallego, y el iPad (ancho máximo, nada
  estirado). Arreglar lo que salga sin tocar la disposición de Android.
- **Ficheros:** según lo hallado, en `lib/`; `docs/revision-simulador-ios.md`.
- **Dónde corre:** `macos-15` + local.
- **Terminada cuando:** el informe nombra cada captura con lo visto; tras los
  arreglos, un run nuevo de T4 en verde y las capturas nuevas en el informe.

### T6 · Firma y TestFlight sin EAS (lado A + Frank)
- **Recomendación (D3):** clave de API de App Store Connect como secretos de
  GitHub, y firma automática de Xcode en el runner
  (`xcodebuild archive -allowProvisioningUpdates` con
  `-authenticationKeyPath/-authenticationKeyID/-authenticationKeyIssuerID`),
  después `xcodebuild -exportArchive` con `ExportOptions.plist`
  `method=app-store-connect` y `destination=upload`, que sube a TestFlight sin
  herramientas de terceros. Alternativa: certificado `.p12` y perfil como
  secretos, con `flutter build ipa --export-options-plist`. La primera es más
  simple de mantener; que la clave tenga permiso para crear el certificado de
  distribución **no lo he verificado**.
- **Lo que solo puede hacer Frank:** confirmar D2, crear la app en App
  Store Connect con ese bundle, crear la clave de API y guardar los secretos en
  GitHub.
- **Ficheros:** `.github/workflows/ios.yml` (job `testflight`, solo
  `workflow_dispatch`), `ios/ExportOptions.plist`.
- **Terminada cuando:** run en verde con la subida aceptada por App Store
  Connect y el número de build en la bitácora.

### T7 · Ficha de privacidad de App Store (lado B)
- **Qué:** `docs/app-store-privacidad.md`, coherente con `docs/privacy.html` y
  `docs/play-seguridad-datos.md`: «No se recopilan datos», sin red, los tres
  ficheros locales, correo de contacto fijo de `CLAUDE.md`; dictamen de D2
  con el `grep` de cifrado en `lib/`.
- **Ficheros:** `docs/app-store-privacidad.md`.
- **Terminada cuando:** `tools/check_legal_urls.py --offline` y
  `tools/check_contact_email.py` en verde, y cada respuesta copiable campo a
  campo.

### T8 · iPhone e iPad reales (Frank)
- Frank instala desde TestFlight y recorre bienvenida, Na escola y Na casa en gl
  y es; comprueba que suena la voz y que el progreso se guarda al cerrar y
  abrir. Es el único punto que permite decir «visto en iOS».
