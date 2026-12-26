import 'dart:convert';
import 'dart:io';

import 'package:descubre_con_lua/core/audio/widgets/boton_escuchar.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/features/familias/widgets/escena_da_semana_card.dart';
import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter_test/flutter_test.dart';

import '../helpers/pasarela.dart';

/// O-20261225-2: en un móvil de 360, ninguna palabra de las 200 escenas se
/// parte por la mitad en su botón («Toothbru-sh», «Cardboa-rd box»).
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  for (final c in ['0_2', '2_3', '3_4', '4_5', '5_6']) {
    testWidgets('curso $c: palabras enteras a 360', (tester) async {
      tester.view.physicalSize = const Size(360, 4000);
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      final escenas = EscenasCurso.fromJson(
        json.decode(File('assets/content/escenas/escenas_curso_$c.json')
            .readAsStringSync()) as Map<String, dynamic>,
      ).escenas;
      var miradas = 0;
      for (final e in escenas) {
        await tester.pumpWidget(MaterialApp(
          theme: AppTheme.temaFamilias,
          home: Scaffold(
            body: SingleChildScrollView(
              child: EscenaDaSemanaCard(
                key: ValueKey(e.id),
                escena: e,
                language: AppLanguage.es,
                audioService: p.audio,
              ),
            ),
          ),
        ));
        await tester.runAsync(
            () => Future<void>.delayed(const Duration(milliseconds: 20)));
        await tester.pump();
        final textos = find.descendant(
            of: find.byWidgetPredicate((w) =>
                w is BotonEscuchar &&
                '${w.key}'.contains('escena_semana_palabra_')),
            matching: find.byType(RichText));
        for (final el in textos.evaluate()) {
          final r = el.renderObject! as RenderParagraph;
          final t = r.text.toPlainText();
          for (final m in RegExp(r'[A-Za-z]{2,}').allMatches(t)) {
            final filas = r
                .getBoxesForSelection(
                    TextSelection(baseOffset: m.start, extentOffset: m.end))
                .map((b) => b.top.round())
                .toSet();
            expect(filas, hasLength(1), reason: '${e.id}: «$t»');
            miradas++;
          }
        }
      }
      expect(miradas, greaterThan(200));
    });
  }
}
