# Revisión de capturas en simulador iOS (iPhone e iPad · T5)

Revisión una a una de las 12 capturas generadas en el run **`48327027171`** (artefacto `ios-simulator-screenshots`, simulador iPhone 16 Pro 402×874 pt e iPad Air 13" 1032×1376 pt). **Todo lo descrito aquí es en simulador (no visto en iOS real).**

## 1. Revisión captura por captura (run `48327027171`)

| Captura | Qué se vio | Estado / acción |
| --- | --- | --- |
| `iphone-gl-01-bienvenida.png` | Bienvenida en gallego. Isla dinámica, SafeArea superior e inferior correctas; Lúa, «Descubre con Lúa», «Onde vas usala?», «Na casa», «Na escola», «Quen fai isto» y pie de privacidad centrados y sin cortes ni `RenderFlex`. | **OK** |
| `iphone-gl-02-na-escola.png` | Portal Docentes («Hoxe») en gallego. Cabecera, selector `0-2 anos`, tarjeta «Estimulación da linguaxe e o pensamento», banner STEAM, camino Duolingo (`Luns`, `Martes`, `Mércores EMPEZAR`, `Xoves`), Lúa y barra inferior (`Hoxe`, `Calendario`, `Recursos`, `Eu`) por encima de la barra de gestos. Sin cortes ni `RenderFlex`. | **OK** |
| `iphone-gl-03-na-casa.png` | Portal Familias («Quen vai aprender?») en gallego. Cabecera, Lúa con bocadillo, campos `Nome`, `Mes`/`Ano`, chips de `Idade`, `Curso` y `Rutinas da casa` con SafeArea correcta y sin `RenderFlex`. | **OK** |
| `iphone-es-01-bienvenida.png` | Se veía aún en gallego (`GL` seleccionado): `tools/ios-sim-tour.sh` pulsaba `--label "Castellano"` / `y=9%` en lugar de `--label "ES"` / `y=12%`. Disposición sin cortes. | **Corregido en `tools/ios-sim-tour.sh`** |
| `iphone-es-02-na-escola.png` | Portal Docentes en gallego por el mismo motivo del selector `ES` del tour. Disposición correcta sin cortes. | **Corregido en `tools/ios-sim-tour.sh`** |
| `iphone-es-03-na-casa.png` | «Quen vai aprender?» en gallego por el mismo motivo del selector `ES`. Disposición correcta sin cortes. | **Corregido en `tools/ios-sim-tour.sh`** |
| `ipad-gl-01-bienvenida.png` | Bienvenida en gallego en iPad Air 13". SafeArea correcta, sin `RenderFlex`, pero las tarjetas «Na casa» y «Na escola» se estiraban a todo el ancho (1032 pt). | **Arreglado en `welcome_screen.dart`** (ancho máximo 600 pt centrado en tableta; sin cambios en móvil/Android) |
| `ipad-gl-02-na-escola.png` | Abrió «Quen vai aprender?» en lugar de «Na escola» (en iPad `y=77%` caía en «Na casa», no en «Na escola» en `y=86%`), y el formulario se estiraba a los 1032 pt de ancho. | **Arreglado en `rexistro_crianza_screen.dart` y `hoxe_docentes_screen.dart`** (ancho máximo 640 pt centrado en tableta) + coordenadas iPad en `tools/ios-sim-tour.sh` |
| `ipad-gl-03-na-casa.png` | Permaneció en Bienvenida porque `y=62%` en iPad quedaba por encima de la tarjeta «Na casa» (`y=79%`). | **Corregido en `tools/ios-sim-tour.sh`** |
| `ipad-es-01-bienvenida.png` | Bienvenida aún en gallego (`GL`) y tarjetas estiradas a 1032 pt. | **Arreglado** (`welcome_screen.dart` + `tools/ios-sim-tour.sh`) |
| `ipad-es-02-na-escola.png` | «Quen vai aprender?» aún en gallego y formulario estirado a 1032 pt. | **Arreglado** (`rexistro_crianza_screen.dart` + `hoxe_docentes_screen.dart` + `tools/ios-sim-tour.sh`) |
| `ipad-es-03-na-casa.png` | Bienvenida aún en gallego por las coordenadas de «Na casa» en iPad. | **Arreglado** (`welcome_screen.dart` + `tools/ios-sim-tour.sh`) |

## 2. Arreglos aplicados (sin tocar Android)

1. **`lib/features/bienvenida/welcome_screen.dart`**: relleno horizontal adaptable `((constraints.maxWidth - 600) / 2).clamp(0.0, double.infinity)`. En móviles Android/iPhone (`<= 600 dp`) vale `0.0` (disposición idéntica); en iPad centra el contenido a un máximo de 600 pt.
2. **`lib/features/criancas/rexistro_crianza_screen.dart`**: relleno horizontal adaptable en el `ListView` principal (`maxWidth: 640` en tableta, `0.0` extra en móvil).
3. **`lib/features/docentes/views/hoxe_docentes_screen.dart`**: relleno horizontal adaptable en el `ListView` principal (`maxWidth: 640` en tableta, `0.0` extra en móvil).
4. **`tools/ios-sim-tour.sh`**: selector de idioma `--label "ES"` con coordenadas de respaldo calibradas para iPhone (`86%, 12%`) e iPad (`75%, 6%`), y coordenadas de respaldo de «Na casa» (`79%`) y «Na escola» (`86%`) en iPad.
5. **Widget test en Linux (`test/features/ios_layout_iphone_ipad_test.dart`)**: prueba `WelcomeScreen`, `RexistroCrianzaScreen` y `HoxeDocentesScreen` a **390×844** (iPhone con SafeArea superior 59 / inferior 34) y **820×1180** (iPad) en `gl` y `es`, exigiendo cero desbordes `RenderFlex` y ancho `<= 600` / `<= 640` pt.

## 3. Verificación tras los arreglos

- Pendiente de ver el nuevo run automático de `ios.yml` (`gates` en Linux + `simulador` en `macos-15`) con las 12 capturas actualizadas en `gl` y `es` en iPhone e iPad.
