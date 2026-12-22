import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/celebracion_xuntos.dart';
import 'package:descubre_con_lua/core/widgets/movimiento.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import '../helpers/pasarela.dart';

/// O-20261222-3: la alegría se comparte. El final propone un gesto para los
/// dos, distinto cada día y en las dos lenguas, y cada edad tiene su campo.
void main() {
  setUpAll(TestWidgetsFlutterBinding.ensureInitialized);

  testWidgets('cada día de lunes a viernes, un gesto distinto para los dos',
      (tester) async {
    for (final lang in AppLanguage.deInterfaz) {
      final vistos = <String>{};
      for (var d = 21; d <= 25; d++) {
        await tester.pumpWidget(MaterialApp(
          theme: AppTheme.temaFamilias,
          home: Scaffold(
            body: CelebracionXuntos(
              key: ValueKey('$lang$d'),
              titular: 'x',
              language: lang,
              agora: DateTime(2026, 12, d),
            ),
          ),
        ));
        await tester.runAsync(
            () => Future<void>.delayed(const Duration(milliseconds: 60)));
        await Pasarela.asentar(tester);
        expect(find.byType(Confeti), findsOneWidget);
        expect(find.byType(MedallonLua), findsOneWidget);
        vistos.add(tester
            .widget<Text>(find.descendant(
                of: find.byKey(const Key('celebracion_xesto')),
                matching: find.byType(Text)))
            .data!);
      }
      expect(vistos.length, 5, reason: '$lang');
    }
  });

  testWidgets('la equis de la lección vuelve a la pantalla de antes',
      (tester) async {
    await tester.pumpWidget(MaterialApp(
      theme: AppTheme.temaFamilias,
      home: Builder(
        builder: (context) => TextButton(
          onPressed: () => Navigator.of(context).push(
            MaterialPageRoute<void>(
              builder: (_) => const LeccionDuolingoScreen(
                pasos: [PasoLeccion(titulo: 'Escena', texto: 'texto')],
                language: AppLanguage.es,
                semana: 'curso_4_5/12/2',
                palabrasDaSemana: [],
              ),
            ),
          ),
          child: const Text('Inicio de prueba'),
        ),
      ),
    ));
    await tester.tap(find.text('Inicio de prueba'));
    await Pasarela.asentar(tester);
    expect(find.text('Escena'), findsOneWidget);
    final equis = find.byKey(const Key('leccion_pechar'));
    expect(equis, findsOneWidget);
    await tester.tap(equis);
    await Pasarela.asentar(tester);
    expect(find.text('Escena'), findsNothing);
    expect(find.text('Inicio de prueba').hitTestable(), findsOneWidget);
  });

  test('cinco edades, cinco campos distintos', () {
    final campos = {
      for (final c in ['0_2', '2_3', '3_4', '4_5', '5_6'])
        AppTheme.campoDeCurso('curso_$c'),
    };
    expect(campos.length, 5);
  });
}
