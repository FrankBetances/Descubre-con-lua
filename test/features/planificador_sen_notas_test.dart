import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/data/models/normativa_model.dart';
import 'package:descubre_con_lua/data/repositories/content_repository.dart';
import 'package:descubre_con_lua/features/planificador/views/planificador_screen.dart';

/// O-20261226-6: la docente lee el nombre de la norma, no notas de la obra.
final interno =
    RegExp(r'contrastar|DOG|Frank|referencias/|\.txt', caseSensitive: false);

void main() {
  test('el aviso de la normativa no lleva notas internas', () {
    final j = jsonDecode(File(Normativa.assetPath).readAsStringSync()) as Map;
    for (final l in ['gl', 'es']) {
      final aviso = (j['aviso'] as Map)[l] as String;
      expect(aviso, contains('150/2022'));
      expect(interno.hasMatch(aviso), isFalse, reason: aviso);
    }
  });

  for (final lang in AppLanguage.values) {
    testWidgets('el Planificador no enseña notas internas (${lang.name})',
        (tester) async {
      tester.view.physicalSize = const Size(412, 3000);
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      final repo = ContentRepository();
      await tester.runAsync(() => Future.wait([
            for (final m in [9, 10, 11, 12, 1, 2, 3, 4, 5, 6])
              repo.loadUnidadeDoMes('curso_0_2', m),
          ]));
      Normativa.sembrar(
          Normativa.fromRaw(File(Normativa.assetPath).readAsStringSync()));
      await tester.pumpWidget(MaterialApp(
          home: PlanificadorScreen(repository: repo, initialLanguage: lang)));
      for (var i = 0; i < 10; i++) {
        await tester.pump(const Duration(milliseconds: 100));
      }
      expect(
          find.byKey(const ValueKey('planificador_aviso_dog')), findsOneWidget);
      expect(find.textContaining('150/2022'), findsWidgets);
      expect(find.textContaining(interno, findRichText: true), findsNothing);
    });
  }
}
