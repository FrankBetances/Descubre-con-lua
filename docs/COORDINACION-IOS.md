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
- El repositorio es **privado** (API de GitHub, `visibility: private`): cada
  minuto de `macos-*` en Actions cuenta ×10 de la cuota. Por eso los jobs
  macOS corren **solo con `workflow_dispatch`**, nunca en cada push.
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
| T2 | Puente Swift del canal de audio y `filesDir` | A | RECLAMADA | Local + `macos-15` (T4) | Depende de T1 |
| T3 | iOS sin RA: lanzadores ocultos y auditoría de plataforma en `lib/` | B | LIBRE | Local | Ficheros disjuntos de T1/T2 |
| T4 | `.github/workflows/ios.yml`: gates + simulador Release + capturas AXe | B | LIBRE | `ubuntu-latest` + `macos-15` | Disjunto de T1/T2/T3 |
| T5 | Revisión de capturas iPhone e iPad y arreglos de disposición | B | BLOQUEADA | `macos-15` + Local | Espera el primer run verde de T4 |
| T6 | Firma y subida a TestFlight sin EAS | A (+ Frank) | BLOQUEADA | `macos-15` | Espera D3 y la cuenta Apple de Frank |
| T7 | Ficha de privacidad de App Store | B | LIBRE | Local | Disjunto del resto |
| T8 | Validación en iPhone e iPad reales | Frank | BLOQUEADA | TestFlight | Único punto para «visto en iOS» |

Estados: `LIBRE` · `RECLAMADA` · `EN CURSO` · `PAUSADA` · `EN REVISIÓN` · `HECHA` · `BLOQUEADA`.

## 6. Bitácora (una línea por push, la más reciente abajo)

- 2026-12-09 · [A] T0 · Rama `ios/comun` desde `main` (`ee8a6d1b`), este documento, `docs/PLAN-IOS.md`, O-20261209-1 en `docs/ORDENES.md` y línea de plataforma de `CLAUDE.md` cambiada. Lado A sin obrero: `Agent` denegado por R00.
- 2026-12-09 · [A] D1 decidida por Frank: bundle `com.earlify.descubreconlua`. T1 reclamada por A.
- 2026-12-09 · [A] T1 · `ios/` (bundle `com.earlify.descubreconlua`, «Descubre con Lúa», gl/es, `ITSAppUsesNonExemptEncryption=false`, sin red ni segundo plano), icono y arranque desde la rejilla de Lúa (`tools/build_launcher_icons.py --solo-ios`) y gate `tools/check_ios_plist.py` en `tools/gates.sh`. `android/` sin tocar. T1 `EN REVISIÓN` hasta compilar en T4; T2 reclamada por A.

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
