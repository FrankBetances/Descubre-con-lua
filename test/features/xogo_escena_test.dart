import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/features/familias/views/xogo_de_hoxe_screen.dart';

import '../helpers/pasarela.dart';

/// O-20261217-5: de 2 a 6 años, el juego del gato lleva la escena de la
/// semana con los seis pasos de Lúa, y cada botón lleva al paso siguiente.
Future<void> centrar(WidgetTester tester, Finder f) async {
  await Scrollable.ensureVisible(tester.element(f), alignment: 0.5);
  await tester.pumpAndSettle(const Duration(milliseconds: 100));
}

void main() {
  final p = Pasarela();
  setUpAll(() async => p.cargar());
  tearDownAll(p.limpar);

  for (final curso in ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6']) {
    testWidgets('el juego del gato de $curso recorre los seis pasos',
        (tester) async {
      final j = jsonDecode(
        File('assets/content/escenas/escenas_$curso.json').readAsStringSync(),
      ) as Map<String, dynamic>;
      final escena = EscenasCurso.fromJson(j).escenas.first;
      expect(escena.dialogo, hasLength(6));
      final audio = MockOfflineAudioService();
      addTearDown(audio.dispose);
      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: XogoDeHoxeScreen(
            dia: p.diaDeCasa,
            eHoxe: false,
            nomeDoDia: const LocalizedString(gl: 'Luns', es: 'Lunes'),
            language: AppLanguage.es,
            store: p.store,
            audioService: audio,
            escena: escena,
          ),
        ),
      );
      await Pasarela.asentar(tester);
      // La escena va arriba, antes del momento y la rutina de siempre.
      final escenaDy =
          tester.getTopLeft(find.byKey(const Key('xogo_escena'))).dy;
      final momento = find.byKey(const Key('xogo_momento'));
      if (momento.evaluate().isNotEmpty) {
        expect(escenaDy, lessThan(tester.getTopLeft(momento).dy));
      } else {
        // Con la lámina grande el momento queda más abajo: se llega bajando.
        final lista = find
            .descendant(
              of: find.byKey(const Key('xogo_de_hoxe')),
              matching: find.byType(Scrollable),
            )
            .first;
        await tester.scrollUntilVisible(momento, 200, scrollable: lista);
        expect(momento, findsOneWidget);
        await tester.scrollUntilVisible(
            find.byKey(const Key('xogo_escena_seguinte')), -200,
            scrollable: lista);
      }
      final seguinte = find.byKey(const Key('xogo_escena_seguinte'));
      await tester.ensureVisible(seguinte);
      expect(find.text(escena.tema.es), findsOneWidget);
      for (var i = 1; i <= 6; i++) {
        expect(find.byKey(Key('xogo_escena_paso_$i')), findsOneWidget);
        await centrar(tester, seguinte);
        await tester.tap(seguinte);
        await Pasarela.asentar(tester);
        expect(find.byKey(const Key('xogo_escena_resposta')), findsOneWidget);
        await centrar(tester, seguinte);
        await tester.tap(seguinte);
        await Pasarela.asentar(tester);
      }
      expect(find.byKey(const Key('xogo_escena_paso_1')), findsOneWidget);
    });
  }
}
