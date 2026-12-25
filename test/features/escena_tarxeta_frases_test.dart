import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';

import '../helpers/pasarela.dart';

/// O-20261224-1: la tarjeta «La escena de la semana», abierta desde Hoy,
/// enseña cada conexión con su frase escrita en la lengua de la pantalla,
/// nunca «Boat está en Sea».
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  const idades = {'curso_0_2': 1, 'curso_4_5': 4};
  final agora = DateTime(2026, 10, 6, 10);
  final toca = DiaQueToca.para(agora: agora);

  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );

  setUpAll(() {
    for (final c in idades.keys) {
      EscenasRepositorio.poner(c, escenasDe(c));
    }
  });

  for (final c in idades.keys) {
    for (final lang in [AppLanguage.gl, AppLanguage.es]) {
      testWidgets('$c en ${lang.name}: las conexiones son las frases escritas',
          (tester) async {
        tester.view.physicalSize = const Size(412, 30000);
        tester.view.devicePixelRatio = 1.0;
        addTearDown(tester.view.reset);
        final e = escenasDe(c).da(toca.dia.mesCalendario, toca.dia.semana)!;
        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: PortalFamiliasScreen(
              repository: p.contenido,
              audioService: p.audio,
              currentLanguage: lang,
              onToggleLanguage: () {},
              premios: p.premios,
              calendario: p.store,
              criancas: CriancasStore.enMemoria([
                Crianza(id: 'c1', nome: 'Uxía', idade: idades[c]!, curso: c),
              ]),
              agora: agora,
            ),
          ),
        );
        await tester.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 300)),
        );
        await Pasarela.asentar(tester);
        await Pasarela.abrirTarxeta(tester, 'escena');

        final tarxeta = find.byKey(const Key('hoxe_escena_semana'));
        expect(tarxeta, findsOneWidget);
        final textos = tester
            .widgetList<Text>(
              find.descendant(of: tarxeta, matching: find.byType(Text)),
            )
            .map((t) => t.data ?? '')
            .toList();
        final todas = [
          ...e.conexiones,
          for (final d in e.dias) ...d.conexiones,
        ];
        expect(todas, isNotEmpty);
        for (final x in todas) {
          final de = e.palabras[x.de]!.en, a = e.palabras[x.a]!.en;
          expect(x.frase, isNotNull, reason: '${e.id} $de $a sin frase');
          expect(textos, contains(x.frase!.resolve(lang)), reason: e.id);
          expect(
            textos.where((t) => t.startsWith('$de ') && t.endsWith(' $a')),
            isEmpty,
            reason: '${e.id}: plantilla con $de y $a',
          );
        }
      });
    }
  }
}
