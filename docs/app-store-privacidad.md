# Privacidad y cumplimiento · App Store Connect (iOS)

Declaración campo a campo para **App Store Connect** correspondiente a **Descubre con Lúa** (`com.earlify.descubreconlua`) en iOS, coherente con [`docs/privacy.html`](./privacy.html) y [`docs/play-seguridad-datos.md`](./play-seguridad-datos.md).

## 1. Resumen verificable del binario iOS

- **Red y transmisión de datos:** **NINGUNA.** La app funciona 100 % sin conexión. No hay paquetes de terceros en `pubspec.yaml`, ni SDKs de analítica, publicidad o telemetría, ni llamadas HTTP/HTTPS/WebSocket en `lib/`.
- **Permisos en `ios/Runner/Info.plist`** (comprobado por `tools/check_ios_plist.py`):
  - Sin `NSAppTransportSecurity` relajado (`NSAllowsArbitraryLoads`).
  - Sin `UIBackgroundModes`.
  - Sin `NSCameraUsageDescription`, `NSMicrophoneUsageDescription`, ubicación, fotos, contactos ni seguimiento (`NSUserTrackingUsageDescription`). En iOS la app se entrega sin realidad aumentada ni acceso a cámara (D4).
- **Almacenamiento estrictamente local:** únicamente en la carpeta privada de la app en el dispositivo (`Application Support`, con exclusión de copia de seguridad en iCloud en el puente nativo iOS), que ninguna otra app puede leer y que nunca sale del aparato:
  - `premios.json`: contadores de uso de la persona adulta (asambleas dirigidas, cápsulas leídas, racha actual y mejor racha, fecha del último día sin hora, identificadores de insignias).
  - `user_progress.json`: contadores del recorrido de la persona adulta, casillas de día sin hora y fichas de repaso espaciado por palabra inglesa del catálogo (fechas en día, sin hora).
  - `criancas.json`: solo en casa (*Academy*), nombre o apodo que escribe la familia, mes y año de nacimiento (sin día), edad, curso, rutinas elegidas, observaciones semanales de palabras inglesas sin fecha ni hora, fichas de repaso por palabra (fechas en día, sin hora), premios de Lúa del niño y, del último día jugado, ese día sin hora, las palabras que tocaban, los momentos del día hechos y el camino de cada palabra. En el aula no se registra a ningún niño. Se borra desde la propia app o al desinstalar.
  - `ability_ratings.json`: valoraciones de 1 a 4 de la persona adulta (momento o cápsula, palabras del catálogo y día sin hora; sin nombre de ningún niño).
  - `calendario_progreso.json`: si se usa el Calendario Escuela · Hogar, fechas en día sin hora con las casillas de aula/hogar e identificadores de la lista cerrada «Hoy hice» de la persona adulta.

## 2. Respuestas campo a campo en App Store Connect

### A. Privacidad de la app (*App Privacy*)

| Campo en App Store Connect | Valor para copiar / seleccionar | Evidencia en el código |
| --- | --- | --- |
| **URL de la política de privacidad** (*Privacy Policy URL*) | `https://frankbetances.github.io/Descubre-con-lua/privacy.html` | Publicada en GitHub Pages (`docs/privacy.html`); comprobada por `tools/check_legal_urls.py`. |
| **¿Recopila datos esta app o alguno de sus socios externos?** (*Do you or your third-party partners collect data from this app?*) | **No, no recopilamos datos de esta app** (*No, we do not collect data from this app*) | Sin red, sin cuentas, sin analítica ni SDKs externos. Todo lo guardado permanece exclusivamente en el almacenamiento privado del dispositivo. |
| **Etiqueta resultante en la ficha de App Store** | **No se recopilan datos** (*Data Not Collected*) | Coherente con «No» en Google Play (`docs/play-seguridad-datos.md`) y con `docs/privacy.html`. |

### B. Información de la app y contacto (*App Information*)

| Campo en App Store Connect | Valor para copiar | Notas |
| --- | --- | --- |
| **Nombre de la app** | `Descubre con Lúa` | Coincide con `CFBundleDisplayName` en `ios/Runner/Info.plist`. |
| **Identificador de paquete** (*Bundle ID*) | `com.earlify.descubreconlua` | Decisión D1 (Frank, 9/12/2026); comprobado por `tools/check_ios_plist.py`. |
| **Idiomas** | Gallego (`gl`) y Castellano (`es`) | Declarados en `CFBundleLocalizations` de `ios/Runner/Info.plist`. |
| **URL de soporte** (*Support URL*) | `https://frankbetances.github.io/Descubre-con-lua/` | Comprobada por `tools/check_legal_urls.py`. |
| **URL de condiciones de uso** (*Terms / EULA*, si procede) | `https://frankbetances.github.io/Descubre-con-lua/terms.html` | Comprobada por `tools/check_legal_urls.py`. |
| **Correo electrónico de contacto** (*Contact Email* / *App Review Contact*) | `frank.alberto.betances.reinoso@gmail.com` | Dirección fija del proyecto (`tools/check_contact_email.py`). |
| **Categoría infantil / Público** (*Made for Kids*, si se marca) | **Cumple requisitos de apps para niños (0–5 años bajo supervisión adulta)**: cero analítica de terceros, cero publicidad, cero compras integradas, cero enlaces externos sin control y cero recopilación de datos. | La pantalla la maneja la persona adulta (docente o familia); el niño no usa la pantalla. |

### C. Cumplimiento de exportación (*Export Compliance* · D2)

| Campo en App Store Connect | Valor para copiar / seleccionar | Estado |
| --- | --- | --- |
| **¿Tu app usa cifrado?** (*Does your app use encryption?*) | **No** | Pendiente de confirmación final de Frank (D2). |
| **Clave en `ios/Runner/Info.plist`** | `ITSAppUsesNonExemptEncryption` = `false` | Ya declarada en `ios/Runner/Info.plist` y vigilada por `tools/check_ios_plist.py`. |

## 3. Dictamen técnico sobre `ITSAppUsesNonExemptEncryption=false` (D2)

Comprobación ejecutada sobre todo `lib/` (9/12/2026):

1. `grep -rniE "crypt|cipher|aes|tls|https" lib`:
   - Devuelve 105 líneas, **todas falsos positivos** de la subcadena `aes` dentro de palabras en castellano/gallego o nombres de clases (`maestra`, `LaminaEscena`, `pautaEsperaRecast`, `paes`, etc.).
2. `grep -rniE "crypt|cipher|tls|https" lib`: **0 coincidencias**.
3. `grep -rniE "\baes\b" lib`: **0 coincidencias**.
4. `grep -rnE "HttpClient|WebSocket|Socket|http://|https://" lib/`: **0 coincidencias**.
5. `pubspec.yaml`: únicamente depende de `flutter` (cero paquetes de red o criptografía).

**Dictamen:** la aplicación no utiliza ningún algoritmo de cifrado propio ni de terceros, ni realiza conexiones HTTPS/TLS. Corresponde declarar **`ITSAppUsesNonExemptEncryption = false`** (pendiente de confirmación explícita de Frank según D2).

## 4. Verificación

- `python3 tools/check_legal_urls.py --offline`: comprueba `docs/privacy.html`, `docs/terms.html`, `docs/index.html` y el correo de contacto.
- `python3 tools/check_contact_email.py`: comprueba que en todo el repositorio solo aparece `frank.alberto.betances.reinoso@gmail.com`.
- `python3 tools/check_ios_plist.py`: comprueba `Bundle ID`, `ITSAppUsesNonExemptEncryption=false` y ausencia de permisos de red, segundo plano, cámara o micrófono en `ios/Runner/Info.plist`.
