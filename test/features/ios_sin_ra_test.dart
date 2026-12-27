import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/features/estimulacion/views/ar_actividad_screen.dart';
import 'package:descubre_con_lua/features/estimulacion/views/estimulacion_screen.dart';

final _androidTerms = RegExp(
  r'\b(android|arcore|play\s+store|google\s+play)\b',
  caseSensitive: false,
);

List<String> _textosAndroidEnArbore(WidgetTester tester) {
  final atopados = <String>[];
  for (final widget in tester.widgetList<Text>(find.byType(Text))) {
    final s = widget.data ?? widget.textSpan?.toPlainText() ?? '';
    if (_androidTerms.hasMatch(s)) {
      atopados.add(s);
    }
  }
  return atopados;
}

/// Espera a que la pantalla lea sus ficheros de verdad, no un tiempo fijo: con
/// la máquina cargada, 120 ms no bastaban y la rueda de carga no paraba nunca.
Future<void> _cargado(WidgetTester tester) async {
  for (var i = 0; i < 100; i++) {
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 120)),
    );
    await tester.pump();
    if (find.byType(CircularProgressIndicator).evaluate().isEmpty) return;
  }
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  const arChannel = MethodChannel('com.earlify.descubreconlua/ar');

  setUp(() {
    // Simula iOS: el canal nativo de RA no existe (MissingPluginException ->
    // ArAvailability.unsupported).
    TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
        .setMockMethodCallHandler(arChannel, null);
  });

  group('T3 · iOS sin RA (ArAvailability.unsupported)', () {
    for (final lang in [AppLanguage.gl, AppLanguage.es]) {
      for (final enAula in [false, true]) {
        final modo = enAula ? 'Modo Aula' : 'Na casa';

        testWidgets(
          'EstimulacionScreen (${lang.name}, $modo): sen lanzadores de RA nin textos de Android',
          (tester) async {
            await tester.binding.setSurfaceSize(const Size(412, 915));
            addTearDown(() => tester.binding.setSurfaceSize(null));

            await tester.pumpWidget(
              MaterialApp(
                theme: enAula ? AppTheme.temaDocentes : AppTheme.temaFamilias,
                home: EstimulacionScreen(
                  language: lang,
                  onLanguageChanged: (_) {},
                  initialCursoId: 'curso_3_4',
                  initialMes: 1,
                  enAula: enAula,
                  initialSeccion: 'imitacion',
                ),
              ),
            );
            await _cargado(tester);
            await tester.pumpAndSettle();

            final scrollable = find.byType(Scrollable).first;
            await tester.scrollUntilVisible(
              find.byKey(const Key('bloque_estimulacion_ra')),
              250,
              scrollable: scrollable,
            );
            expect(
              find.byKey(const Key('bloque_estimulacion_ra')),
              findsOneWidget,
            );

            // Ningún lanzador de RA ni de cámara facial debe pintarse.
            expect(
              find.byKey(const Key('estimulacion_abrir_ra')),
              findsNothing,
            );
            expect(find.byIcon(Icons.view_in_ar_rounded), findsNothing);
            expect(
              find.byIcon(Icons.face_retouching_natural_rounded),
              findsNothing,
            );

            // Modo sin cámara visible directamente.
            await tester.scrollUntilVisible(
              find.byKey(const Key('estimulacion_ra_sen_camara')),
              200,
              scrollable: scrollable,
            );
            expect(
              find.byKey(const Key('estimulacion_ra_sen_camara')),
              findsOneWidget,
            );

            // Ningún texto de Android, ARCore ni Play Store.
            expect(_textosAndroidEnArbore(tester), isEmpty);
          },
        );

        testWidgets(
          'ArActividadScreen (${lang.name}, $modo): sen lanzadores de RA, modo sen cámara aberto e sen textos de Android',
          (tester) async {
            await tester.binding.setSurfaceSize(const Size(412, 915));
            addTearDown(() => tester.binding.setSurfaceSize(null));

            await tester.pumpWidget(
              MaterialApp(
                theme: enAula ? AppTheme.temaDocentes : AppTheme.temaFamilias,
                home: ArActividadScreen(
                  language: lang,
                  onLanguageChanged: (_) {},
                  initialCursoId: 'curso_3_4',
                  initialMes: 1,
                  enAula: enAula,
                ),
              ),
            );
            await _cargado(tester);
            await tester.pumpAndSettle();

            expect(
              find.byKey(const Key('ar_actividad_screen')),
              findsOneWidget,
            );

            // Ningún lanzador de RA ni de espejo facial.
            expect(find.byKey(const Key('ar_btn_abrir_mesa')), findsNothing);
            expect(find.byKey(const Key('ar_btn_abrir_espello')), findsNothing);
            expect(find.byIcon(Icons.view_in_ar_rounded), findsNothing);
            expect(
              find.byIcon(Icons.face_retouching_natural_rounded),
              findsNothing,
            );

            // La actividad se ofrece en su modo sin cámara.
            final scrollable = find.byType(Scrollable).first;
            await tester.scrollUntilVisible(
              find.byKey(const Key('ar_version_sen_camara')),
              250,
              scrollable: scrollable,
            );
            expect(
              find.byKey(const Key('ar_version_sen_camara')),
              findsOneWidget,
            );

            // Ningún texto que nombre Android, ARCore ni Play Store.
            expect(_textosAndroidEnArbore(tester), isEmpty);
          },
        );
      }
    }
  });
}
