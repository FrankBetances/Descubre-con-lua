# Coordinación · Descubre con Lúa en iOS

Documento vivo y único punto de verdad entre los dos lados. **Quien lo lea al
empezar una sesión sabe qué está hecho, qué está en curso y qué toca después,
sin preguntar a Frank.** Orden de origen: O-20261209-1 en `docs/ORDENES.md`.
Método copiado de `FrankBetances/Valeria:ios/comun` (`docs/COORDINACION-IOS.md`,
`docs/PLAN-IOS.md`, `.github/workflows/ios.yml`); el contenido es el de esta app.

## 1. Equipos y rama

| Lado | Director (planifica y revisa) | Obrero (ejecuta) | Entorno |
| --- | --- | --- | --- |
| A | Claude Opus | Claude Sonnet | Claude Code en la nube (Linux, sin Mac) |
| B | Gemini Neon | Gemini Hydrogen | Antigravity (sin Mac) |

- **Ningún lado tiene Mac.** Todo lo que necesita macOS o Xcode corre en
  GitHub Actions (`macos-15`), lanzado a mano con `workflow_dispatch`.
- **Rama común: `ios/comun`.** Todo el trabajo de iOS vive ahí. Está **fuera de
  `claude/**`** a propósito: un push a ella no lanza `ci.yml`.
- El paso a `main` sigue R-MAIN de `CLAUDE.md` cuando el CI de la rama esté en
  verde y Android siga intacto (gates de `ci.yml` en verde).
- Ramas personales, si hacen falta: `ios/a-<tarea>` y `ios/b-<tarea>`, que se
  integran en `ios/comun` por merge (nunca `--force`, nunca rebase de la común).
- **Lado A sin obrero por ahora:** `.claude/settings.json` deniega `Agent` y
  `Workflow` (R00), así que Opus ejecuta las tareas de A hasta que Frank lo
  cambie.

## 2. Guardado automático (obligatorio en los dos lados)

1. **Al terminar cada tarea**, por pequeña que sea: commit + push a
   `ios/comun` en ese mismo momento, antes de empezar la siguiente.
2. **Antes de que se acaben los créditos o el contexto**: commit + push de lo
   que haya, aunque esté a medias, con el prefijo `WIP:` y la tarea marcada
   `PAUSADA` en §5 con una línea de «dónde lo dejo».
3. `git pull origin ios/comun` antes de empezar y otra vez antes de empujar.
   Si hay conflicto, se integra lo de los dos; nunca se descarta trabajo del
   otro lado.
4. Mensaje de commit: `[A|B] T<n>: <qué cambia>`. Ejemplo:
   `[A] T2: puente Swift del canal de audio`.
5. Cada push actualiza §5 (estado) y añade una línea al final de §6
   (bitácora) **en el mismo commit**. Si no está en este documento, para el
   otro lado no existe.

## 3. Relevo cuando un lado se queda sin créditos

El lado que entra hace, en este orden y sin preguntar a Frank:
`git pull origin ios/comun` → lee §5 y las 10 últimas líneas de §6 → reclama la
primera tarea `PAUSADA` o `LIBRE` en §5 con un push inmediato → trabaja.
Una tarea `RECLAMADA` o `EN CURSO` sin push en 24 h pasa a `LIBRE`.

## 4. Inventario comprobado (9/12/2026, sobre `main` en `ee8a6d1b`)

Cada línea dice con qué se comprobó.

- **Flutter puro, sin paquetes**: `pubspec.yaml` solo depende de `flutter`
  (leído). Flutter **3.47.9** fijado en `.github/workflows/ci.yml` (línea
  `flutter-version`). **No existe `ios/`** (`ls ios`). EAS no sirve: compila
  Expo/React Native, no Flutter.
- **Canal nativo `com.earlify.descubreconlua/audio`**, implementado solo en
  `android/app/src/main/kotlin/com/earlify/descubreconlua/MainActivity.kt`
  (leído). Contrato:
  - `play` con `{asset: String, speed: double}`: si es el mismo asset en
    pausa, reanuda sin volver al principio; si no, suelta el anterior y
    reproduce la grabación del paquete Flutter. Asset vacío → error
    `EMPTY_ASSET`; grabación que no está → error `ASSET_UNAVAILABLE`.
    Velocidad distinta de 1.0 se aplica (O-20261109-4, voz lenta en 0-2 años).
  - Al acabar, el nativo llama a `onCompleted` en el mismo canal.
  - `pause`, `stop`, `release` → `null`. `stop` y `release` sueltan el
    reproductor.
  - `filesDir` → ruta de la carpeta privada de la app.
  - Lado Dart: `lib/core/audio/local_audio_player.dart` y
    `lib/core/storage/local_store.dart`. **Sin el equivalente en Swift, en iOS
    la app sale muda y no guarda `premios.json`, `user_progress.json` ni
    `criancas.json`.**
- **RA solo Android**: canal `com.earlify.descubreconlua/ar`
  (`lib/features/estimulacion/ar/ar_bridge.dart`, ARCore/Filament/MediaPipe en
  Kotlin). En Dart ya captura `MissingPluginException` y devuelve
  `unsupported` (leído): en iOS no revienta, pero falta comprobar que no quede
  ningún botón muerto ni texto de Android (T3).
- `grep -rn "Platform.isAndroid|Platform.isIOS|AndroidView|defaultTargetPlatform" lib`
  no da ninguna coincidencia: hoy no hay bifurcación de plataforma en `lib/`.
- `assets/voice` pesa **532 MB** (`du -sh`).
- El repositorio es **público** desde el 9/12/2026 (lo dijo Frank; antes la
  API daba `private`). Los minutos de `macos-*` de un repo público no gastan
  cuota, pero cada build tarda: se gastan lo mínimo (§8, D5).
- Android: `applicationId "com.earlify.descubreconlua"` en
  `android/app/build.gradle`.
- En Valeria la firma y la subida a TestFlight las hacía EAS. **Aquí hay que
  sustituirlas** (D3).

## 5. Estado de tareas

Plan detallado en [`docs/PLAN-IOS.md`](./PLAN-IOS.md).

| Id | Tarea | Lado | Estado | Dónde corre | Última nota |
| --- | --- | --- | --- | --- | --- |
| T0 | Rama `ios/comun`, este documento, plan y orden en `ORDENES.md` | A | HECHA | Local | 9/12/2026 |
| T1 | `ios/` con `flutter create --platforms=ios`, bundle (D1), `Info.plist` (D2) | A | EN REVISIÓN | GitHub (`macos-15`, T4) | `ios/` generado con Flutter 3.47.9; gate `tools/check_ios_plist.py` (rojo con otro bundle, verde ahora); icono y arranque desde `lua_head.txt`. Falta compilarlo en el job de T4 (no visto en iOS) |
| T2 | Puente Swift del canal de audio y `filesDir` | A | EN REVISIÓN | GitHub (`macos-15`, T4) | `ios/Runner/AppDelegate.swift`: los 5 métodos de `MainActivity.kt` (`play`, `pause`, `stop`, `release`, `filesDir`) más `onCompleted`, `EMPTY_ASSET`, `ASSET_UNAVAILABLE`, velocidad lenta y carpeta fuera de iCloud; gate `tools/check_canal_ios.py` (rojo sin `filesDir`, verde ahora). Falta compilarlo y oírlo en el simulador (T4); no oído en iOS |
| T3 | iOS sin RA: lanzadores ocultos y auditoría de plataforma en `lib/` | B | HECHA | GitHub (`ubuntu-latest`) | Run `48321074227` `gates` en verde (1.669 tests, incluidos `ios_sin_ra_test.dart` y `ar_estimulacion_test.dart`, `dart format`, `flutter analyze`, `check_toques_probados` y 42+ gates); `docs/auditoria-plataforma-ios.md` |
| T4 | `.github/workflows/ios.yml`: gates + simulador Release + capturas AXe | B | HECHA | `ubuntu-latest` + `macos-15` | Run `48327027171` (`6f326834`) en VERDE: `gates` (20m26s) + `simulador` (24m12s), `ios/` y `AppDelegate.swift` compilados, app viva >15s sin crash en iPhone e iPad (`gl` y `es`), 12 capturas en artefacto `ios-simulator-screenshots` (en simulador, no visto en iOS real) |
| T5 | Revisión de capturas iPhone e iPad y arreglos de disposición | B | HECHA | `macos-15` + GitHub | Run `48377982405` (`5837ab5f`) en VERDE (`gates` 20m20s con `ios_layout_iphone_ipad_test.dart` a 390×844 y 820×1180 + `simulador` 25m57s): las 12 capturas nuevas (`gl` y `es`, iPhone e iPad) verificadas una a una en `docs/revision-simulador-ios.md` con ancho máximo centrado en iPad (600/640 pt), castellano correcto y cero `RenderFlex` (en simulador, no visto en iOS real) |
| T6 | Firma y subida a TestFlight sin EAS | A (+ Frank) | EN REVISIÓN · subido a App Store Connect, falta que Frank lo instale (T8) | GitHub (`macos-15`) | Run `48364703130` (`0e5f647d`, build `4`) en VERDE (21m29s): gates iOS, `flutter build ios --release --no-codesign`, `xcodebuild archive` sin perfil Development y `xcodebuild -exportArchive` con firma Apple Distribution y subida a TestFlight completados (no visto en iOS real hasta T8) |
| T7 | Ficha de privacidad de App Store | B | HECHA | GitHub (`ubuntu-latest`) | `docs/app-store-privacidad.md` listo para App Store Connect; D2 (`ITSAppUsesNonExemptEncryption=false`) verificado con `grep` en `lib/`; `gates` en verde en run `48321074227` (`check_legal_urls --offline`, `check_contact_email`, `check_ios_plist`) |
| T8 | Validación en iPhone e iPad reales | Frank | BLOQUEADA | TestFlight | Único punto para «visto en iOS» (build `4` ya subido a App Store Connect en run `48364703130`) |

Estados: `LIBRE` · `RECLAMADA` · `EN CURSO` · `PAUSADA` · `EN REVISIÓN` · `HECHA` · `BLOQUEADA`.

## 6. Bitácora (una línea por push, la más reciente abajo)

- 2026-12-09 · [A] T0 · Rama `ios/comun` desde `main` (`ee8a6d1b`), este documento, `docs/PLAN-IOS.md`, O-20261209-1 en `docs/ORDENES.md` y línea de plataforma de `CLAUDE.md` cambiada. Lado A sin obrero: `Agent` denegado por R00.
- 2026-12-09 · [A] D1 decidida por Frank: bundle `com.earlify.descubreconlua`. T1 reclamada por A.
- 2026-12-09 · [A] T1 · `ios/` (bundle `com.earlify.descubreconlua`, «Descubre con Lúa», gl/es, `ITSAppUsesNonExemptEncryption=false`, sin red ni segundo plano), icono y arranque desde la rejilla de Lúa (`tools/build_launcher_icons.py --solo-ios`) y gate `tools/check_ios_plist.py` en `tools/gates.sh`. `android/` sin tocar. T1 `EN REVISIÓN` hasta compilar en T4; T2 reclamada por A.
- 2026-12-09 · [A] D5 (Frank): todo en GitHub y automático, nada en su ordenador, lo mínimo de Mac. Corrige el prompt del lado B (pedía instalar Flutter en local y dejaba el Mac a mano): manda §8 D5 y el prompt P18 vigente. Repo público. F-20261209-1.
- 2026-12-09 · [B] T7 · T7 reclamada por B.
- 2026-12-09 · [B] T7 · `docs/app-store-privacidad.md` (respuestas campo a campo App Store Connect, dictamen D2 con `grep` en `lib/`, sin red, ficheros locales, correo fijo); corregido falso positivo `@1x/@2x/@3x.png` de `ios/Runner/Assets.xcassets` en `tools/check_contact_email.py`. Verificado con `check_legal_urls.py --offline`, `check_contact_email.py` y `check_ios_plist.py` en verde. T7 `HECHA`.
- 2026-12-09 · [B] T3 · T3 reclamada por B.
- 2026-12-09 · [A] T2 · Canal `com.earlify.descubreconlua/audio` en Swift (`AVAudioPlayer`, sesión `.playback` sin segundo plano, `filesDir` en Application Support excluido de la copia) y gate `tools/check_canal_ios.py` en `tools/gates.sh`. Sin compilar: lo compila el job `simulador` de T4 (lado B). T2 `EN REVISIÓN`.
- 2026-12-09 · [B] T3 · iOS sin RA en `ar_actividad_screen.dart` y `estimulacion_screen.dart` (oculta `ar_btn_abrir_mesa`, `ar_btn_abrir_espello` y `estimulacion_abrir_ra` y filtra menciones a ARCore cuando `!available`, mostrando modo sin cámara con contenido STEAM íntegro); `test/features/ios_sin_ra_test.dart` (rojo antes del cambio), `test/features/ar_estimulacion_test.dart` y `docs/auditoria-plataforma-ios.md`. Nota D5/P18: antes de llegar P18 se había cambiado Flutter a 3.47.9 y deps en la VM remota; desde P18 no se usa nada en local, se verifica todo en GitHub (T4). T3 `EN REVISIÓN` (run sin ver hasta T4).
- 2026-12-09 · [B] T4 · T4 reclamada por B.
- 2026-12-09 · [B] T4 · `.github/workflows/ios.yml` (gates `ubuntu-latest` + `simulador` `macos-15` automático en push según D5, Xcode 26.x, Flutter 3.47.9 con caché, un solo build Release sin CocoaPods, AXe 12 capturas iPhone/iPad gl/es), `tools/ios-sim-smoke.sh` y `tools/ios-sim-tour.sh`. T4 `EN REVISIÓN` (lanzando primer run en GitHub).
- 2026-12-09 · [B] T4 · Run `48316677365` rojo en 4 gates (38+ en verde, incluidos `flutter analyze`, `check_ios_plist`, `check_canal_ios`, `check_ci_timeouts`, `ios_sin_ra_test`). Corregidos: `dart format` en `ios_sin_ra_test.dart`, toque a `ar_btn_sen_camara` y reset de `MaterialApp` en `ar_estimulacion_test.dart`, y `fetch-depth: 2` en `ios.yml` (como `ci.yml` para `check_registro_commits`). Relanzando automático en GitHub.
- 2026-12-09 · [B] T4/T3 · Run `48321074227`: job `gates` en VERDE (T3 `HECHA`, T7 confirmada en GitHub); `simulador` falló en `aot_assembly_release` porque Flutter solo soporta debug para `iphonesimulator`. Cambiado `ios.yml` a `flutter build ios --simulator --debug` y relanzando automático.
- 2026-12-09 · [B] T4 · Run `48327027171` (`6f326834`): `gates` en VERDE (20m26s); `simulador` (`macos-15`) cancelado dos veces por GitHub a los 15m02s en cola sin asignar runner (`runner_name: null`, saturación de cola `macos-15`). Relanzado `--failed` para completar el build de simulador y las 12 capturas. T4 sigue `EN REVISIÓN`; T5 `BLOQUEADA` hasta ver las capturas.
- 2026-12-09 · [A] T6 · Frank: identificador, app en App Store Connect y los cuatro secretos `APPLE_*` hechos. Workflow `ios-testflight.yml` (fichero aparte de `ios.yml` del lado B): archivo firmado y subida a TestFlight en cada push de código, sin EAS. Revisión de T4: el job `simulador` compila en `--debug`, y el plan pedía Release; el lado B lo justifica en el workflow, lo dejo y la build Release real la hace `ios-testflight.yml`.
- 2026-12-09 · [A] Los runs de Mac 48327027171 (simulador) y 48343279376 (TestFlight) se cancelaron sin empezar: GitHub sin Mac libre («not acquired by Runner»). Relanzados por A. Por orden de Frank («pásaselo a Antigravity y que lo hagan neón»), el seguimiento de los runs de Mac y TestFlight pasa al lado B (Neon), con permiso para arreglar T2 y T6: prompt P19 vigente.
- 2026-12-09 · [B] T4/T6 · Run `48327027171` (`6f326834`) en VERDE (simulador iPhone e iPad `gl`/`es` + 12 capturas en artefacto `ios-simulator-screenshots`, T4 `HECHA`, T5 `RECLAMADA`). Run TestFlight `48343279376` falló en `pip install Pillow` por PEP 668 (`externally-managed-environment`); arreglado en `.github/workflows/ios-testflight.yml` con `venv` temporal en `$RUNNER_TEMP/py` y relanzando automático.
- 2026-12-09 · [B] T5 · Revisadas las 12 capturas del run `48327027171` (`docs/revision-simulador-ios.md`). Arreglado ancho máximo en iPad (600/640 pt sin cambiar Android) en `welcome_screen.dart`, `rexistro_crianza_screen.dart` y `hoxe_docentes_screen.dart`; corregidos selector `ES` y coordenadas iPad en `tools/ios-sim-tour.sh`; añadido `test/features/ios_layout_iphone_ipad_test.dart` (390×844 y 820×1180). T5 `EN REVISIÓN` (esperando runs de simulador y TestFlight en GitHub).
- 2026-12-09 · [B] T6 · Run TestFlight `48362394470`: gates iOS y `flutter build ios --release --no-codesign` en VERDE; `xcodebuild archive` falló pidiendo perfil «iOS App Development» (equipo sin dispositivos registrados). Arreglado en `.github/workflows/ios-testflight.yml` (`CODE_SIGNING_ALLOWED=NO` en archive; firma Apple Distribution en `-exportArchive`) y añadido `ios-testflight.yml` a `paths-ignore` de `ios.yml`. Relanzando en GitHub.
- 2026-12-09 · [B] T5 · Run `48364703236`: gates de contenido e iOS en verde; `flutter analyze` y `flutter test` fallaron en `test/features/ios_layout_iphone_ipad_test.dart` (`MockOfflineAudioService` y `onIrACalendario` inexistentes en `HoxeDocentesScreen`). Corregidos parámetros del constructor (`agora: DateTime(2026, 10, 5)` sin `audioService`/`onIrACalendario`) y relanzando gates en GitHub.
- 2026-12-09 · [B] T6 · Run TestFlight `48364703130` (`0e5f647d`) en VERDE (21m29s): build `4` firmado con Apple Distribution y subido a App Store Connect / TestFlight. T6 pasa a `EN REVISIÓN · subido a App Store Connect, falta que Frank lo instale (T8)` (no visto en iOS real).
- 2026-12-09 · [B] T5 · Run `48372632285` (`037d5700`) `gates` en VERDE (25m53s) y run `48377982405` (`5837ab5f`, `gates` 20m20s + `simulador` 25m57s) en VERDE con las 12 capturas actualizadas verificadas una a una en `docs/revision-simulador-ios.md` (iPhone e iPad en `gl` y `es`, iPad centrado a 600/640 pt, cero `RenderFlex`, en simulador). T5 `HECHA`.
- 2026-12-09 · [A] T6 · Apple aceptó el build 4 (App Apple ID 6845088069, versión 1.0.0) con el aviso ITMS-90725: compilado con el SDK de iOS 26.2; desde abril de 2027 hará falta el SDK de iOS 27 (Xcode 27). `ios-testflight.yml` usa ahora el Xcode estable más nuevo del runner en vez de forzar 26.x. Que el runner tenga ya Xcode 27 no está verificado: lo dirá el registro del paso «Elegir el Xcode».
- 2026-12-10 · [A] T6 · Build 6 (run 48403246890) aceptado otra vez con ITMS-90725: el registro muestra que `macos-15` tiene como mucho Xcode 26.3 (SDK de iOS 26.2). `ios-testflight.yml` pasa a `runs-on: macos-26` y avisa en el run si tampoco hay Xcode 27. Que `macos-26` tenga Xcode 27 no está verificado: lo dirá el registro del siguiente run.
- 2026-12-10 · [A] T6 · Run 48514692278 en verde: build 7 subido desde `macos-26-arm64` con Xcode 26.6 (17F113), el más nuevo que GitHub tiene hoy. Tampoco hay Xcode 27 en `macos-26`: el aviso ITMS-90725 seguirá hasta que GitHub lo instale; el flujo lo cogerá solo. Plazo de Apple: abril de 2027.
- 2026-12-10 · [A] T6 · F-20261210-1: tocar solo `ios-testflight.yml` ya no sube un build (negación de su propia ruta; gate `tools/check_ios_testflight.py`). El build 7 lo subió un cambio del flujo que Frank no pidió. Neon: un aviso «no tiene Xcode 27» en los runs es esperado mientras GitHub no traiga Xcode 27 a macos-26.
- 2026-12-23 · [A] T6 · GitHub no dio un Mac arm64 en once intentos (run 51326532880). `ios-testflight.yml` admite `macos-26-intel`, con el mismo Xcode 26.6, y sube los límites de tiempo porque compila más despacio: el run 51353997050 agotó 30 minutos en «Preparar Flutter para el archivo de Xcode». Con eso el run 51377939436 salió en verde desde `macos-26-intel`: build 26, registro «Upload succeeded», una hora y 50 minutos en total. El código de la app es el de main ef9b352df. Probado por Frank en iPhone el 24/12/2026.

## 7. Plan de trabajo

El plan completo vive en [`docs/PLAN-IOS.md`](./PLAN-IOS.md): tareas cerradas,
ficheros disjuntos por ola entre A y B, y un criterio de terminada comprobable
en cada una. Builds y procesos pesados, solo en CI.

## 8. Decisiones de Frank

- **D0. DECIDIDA (Frank, 9/12/2026):** portar a iOS compilando en la nube;
  Opus dirige y Sonnet ejecuta en A, Neon dirige y Hydrogen ejecuta en B;
  relevo automático entre lados.
- **D1. DECIDIDA (Frank, 9/12/2026):** bundle `com.earlify.descubreconlua`
  (el mismo que el `applicationId` de Android). Palabras de Frank: «ok mantengo
  com.earlify.descubreconlua».
- **D2. A confirmar por Frank:** `ITSAppUsesNonExemptEncryption=false`. La app
  no tiene red ni cifrado propio en `lib/` (por verificar en T7 con `grep`).
- **D3. Abierta:** cómo se firma y se sube sin EAS. Recomendación en
  `docs/PLAN-IOS.md` (T6).
- **D5. DECIDIDA (Frank, 9/12/2026): todo en GitHub, todo automático, lo
  mínimo de Xcode.** Palabras de Frank: «Yo necesito que todo se haga en GitHub,
  necesito ahorrar lo máximo posible de Xcode» y «Yo no quiero nada en mi
  ordenador, no quiero nada mano todo tiene que automatizarse». Obliga a los dos
  lados, por encima de cualquier prompt anterior:
  1. **Nada se instala ni se compila en el ordenador de Frank.** Ni Flutter, ni
     Xcode, ni gates. Antigravity solo edita ficheros y usa git.
  2. **Los gates los corre GitHub.** `ios.yml` lanza en `ubuntu-latest`, con
     cada push a `ios/comun`, `tools/gates.sh`, `flutter analyze` y
     `flutter test`. Un push que deja ese job en rojo se arregla en el
     siguiente push, antes de empezar otra tarea.
  3. **El Mac arranca solo, nunca a mano**: el job `simulador` (`macos-15`)
     corre con cada push a `ios/comun` que toque `ios/**`, `lib/**`,
     `assets/**`, `pubspec.yaml` o `.github/workflows/ios.yml`, y solo si el
     job de gates salió en verde (`needs: gates`). `workflow_dispatch` se
     queda solo de reserva.
  4. **Un solo build por run**: se compila una vez y con esa app se sacan las
     capturas de iPhone y de iPad, en gl y es, en el mismo job.
  5. **Sin CocoaPods** (la app no tiene paquetes) y con caché de Flutter
     (`subosito/flutter-action` con `cache: true`).
  6. `concurrency` con `cancel-in-progress: true`: si llega otro push, el run
     viejo se cancela.
  7. Los arreglos de disposición (T5) se prueban antes con widget tests a
     tamaño de iPhone (390×844) y de iPad (820×1180) en el job de Linux.
  8. Lo único que no se automatiza lo exige Apple a Frank, una sola vez: crear
     la app en App Store Connect, crear la clave de API y guardarla como
     secretos de GitHub, e instalar TestFlight en su iPhone. Después, la subida
     a TestFlight también es automática (T6).
- **D4. Abierta:** primer TestFlight sin RA (recomendado, como en Valeria);
  ARKit, aparte y solo con el «sí» de Frank.

## 9. Reglas de `CLAUDE.md` que también obligan al lado B

`CLAUDE.md` manda en este repositorio, para los dos lados. Las imprescindibles
para iOS:

- **R∞ y R1-R7**: la orden se cumple entera; nada de atajos; «esto no lo he
  verificado» cuando no se ha mirado; el informe empieza por lo que falta.
- **R000**: antes de cada push que lance un workflow, se corre en local lo que
  lo va a tumbar (`tools/gates.sh`, `flutter analyze`, `flutter test`).
- **R-BORRAR**: no se borra, quita ni sustituye nada sin que Frank lo pida.
- **Android no se toca ni se rompe**: ningún cambio en `android/`; los gates de
  `ci.yml` siguen en verde.
- **Privacidad compilada**: sin red en iOS (nada en `Info.plist` que la pida),
  ningún dato sale del aparato, solo los tres ficheros de la carpeta privada.
- **Nada de «hecho» en iOS** de lo que no se ha visto en un iPhone o iPad real:
  se escribe «no visto en iOS».
- **Licencias**: nada NC ni ND (`tools/check_licencias.py`).
- **Lo que se toca se prueba tocándolo** (regla 1d).
