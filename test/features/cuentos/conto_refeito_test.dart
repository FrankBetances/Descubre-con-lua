import 'dart:convert';
import 'dart:io';

import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/cuento_model.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/cuentos/views/cuento_viewer_screen.dart';
import 'package:descubre_con_lua/features/cuentos/widgets/misions_do_conto.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

/// O-20270101-2: o conto refeito di que ensina antes de empezar, pregunta en
/// dúas alturas en cada páxina e leva as demais palabras nas súas misións. Co
/// contido REAL e nas dúas linguas.
void main() {
  late ProgramaTpr programa;
  late List<Cuento> refeitos;

  setUpAll(() async {
    programa = await ProgramaTpr.cargar(
      stringLoader: (path) => File(path).readAsString(),
    );
    refeitos = (jsonDecode(
            File('assets/content/cuentos/historias_progresivas.json')
                .readAsStringSync()) as List)
        .map((e) => Cuento.fromJson(Map<String, dynamic>.from(e as Map)))
        .where((c) => c.ensina != null)
        .toList();
  });

  setUp(CuentoViewerScreen.pregarExplicacion);
  tearDown(CuentoViewerScreen.despregarExplicacion);

  Future<void> abrir(WidgetTester tester, Cuento c, AppLanguage lang,
      {int? dia, double escala = 1}) async {
    tester.view.physicalSize = const Size(390, 844);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(MaterialApp(
      theme: AppTheme.lightTheme,
      builder: (context, child) => MediaQuery(
        data: MediaQuery.of(context)
            .copyWith(textScaler: TextScaler.linear(escala)),
        child: child!,
      ),
      home: CuentoViewerScreen(
        cuento: c,
        language: lang,
        dia: dia,
        semanaTpr: programa
            .curso(c.cursoId)!
            .semanaPorOrden(c.mesNumero, c.semanaSugerida!),
      ),
    ));
    await tester.pumpAndSettle();
  }

  test('hai un refeito de cada idade, e ida e volta do JSON', () {
    expect(refeitos.map((c) => c.cursoId).toSet(), hasLength(5));
    for (final c in refeitos) {
      expect(Cuento.fromJson(c.toJson()), c);
    }
  });

  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    for (final escala in [1.0, 2.0]) {
      testWidgets(
          'cada conto refeito, páxina a páxina (${lang.code}, letra x$escala)',
          (tester) async {
        for (final c in refeitos) {
          await abrir(tester, c, lang, escala: escala);
          expect(find.text(c.ensina!.resolve(lang)), findsOneWidget,
              reason: c.id);
          for (final p in c.paginas) {
            expect(find.text(p.preguntaImaxe!.resolve(lang)), findsOneWidget);
            expect(
                find.text(p.preguntaExplicar!.resolve(lang)), findsOneWidget);
            final ultima = p.numero == c.paginas.length;
            expect(find.byType(MisionsDoConto),
                ultima ? findsOneWidget : findsNothing,
                reason: '${c.id} p${p.numero}');
            if (!ultima) {
              await tester.tap(find.byKey(const ValueKey('conto_seguinte')));
              await tester.pumpAndSettle();
            }
          }
          expect(tester.takeException(), isNull);
          await tester.pumpWidget(const SizedBox());
        }
      });
    }

    testWidgets(
        'tocar un día abre a súa misión e as súas palabras '
        '(${lang.code})', (tester) async {
      for (final c in refeitos) {
        await abrir(tester, c, lang);
        for (var i = 1; i < c.paginas.length; i++) {
          await tester.tap(find.byKey(const ValueKey('conto_seguinte')));
          await tester.pumpAndSettle();
        }
        for (final m in c.misions) {
          final fila = find.byKey(ValueKey('mision_${m.dia}'));
          await tester.ensureVisible(fila);
          await tester.pumpAndSettle();
          await tester.tap(fila);
          await tester.pumpAndSettle();
          final proposta = find.text(m.proposta.resolve(lang));
          expect(proposta, findsOneWidget);
          expect(tester.getTopLeft(proposta).dy, lessThan(844));
          for (final w in m.palabras) {
            expect(find.byKey(ValueKey('mision_palabra_$w')), findsOneWidget,
                reason: '${c.id} $w');
          }
        }
        await tester.pumpWidget(const SizedBox());
      }
    });

    testWidgets(
        'aberto un mércores, a misión do día sae antes do conto '
        '(${lang.code})', (tester) async {
      final c = refeitos.first;
      await abrir(tester, c, lang, dia: 3);
      expect(find.byKey(const ValueKey('mision_de_hoxe')), findsOneWidget);
      expect(
          find.text(
              c.misions.firstWhere((m) => m.dia == 3).proposta.resolve(lang)),
          findsOneWidget);
      expect(find.byKey(const ValueKey('mision_2')), findsNothing);
    });
  }

  testWidgets('a pregunta á altura do neno vai marcada, e seguen todas',
      (tester) async {
    CuentoViewerScreen.pregarExplicacion();
    final c = refeitos.firstWhere((c) => c.cursoId == 'curso_3_4');
    for (final (lang, altura, frase) in [
      (AppLanguage.gl, 1, 'Con Noa, empezade por sinalar.'),
      (AppLanguage.es, 1, 'Con Noa, empezad por señalar.'),
      (AppLanguage.gl, 2, 'Con Noa, empezade por explicar.'),
      (AppLanguage.es, 3, 'Con Noa, empezad por explicar.'),
    ]) {
      tester.view.physicalSize = const Size(412, 2400);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);
      await tester.pumpWidget(MaterialApp(
        key: ValueKey('$lang $altura'),
        theme: AppTheme.temaFamilias,
        home: CuentoViewerScreen(
          cuento: c,
          language: lang,
          altura: altura,
          nomeNeno: 'Noa',
        ),
      ));
      await tester.pumpAndSettle();
      expect(find.text(frase), findsOneWidget);
      expect(find.byKey(const ValueKey('pregunta_explicar')), findsOneWidget);
      for (var i = 1; i < c.paginas.length; i++) {
        await tester.tap(find.byKey(const ValueKey('conto_seguinte')));
        await tester.pumpAndSettle();
      }
      final preguntas = find.textContaining('Preguntas graduadas');
      await tester.ensureVisible(preguntas);
      await tester.tap(preguntas);
      await tester.pumpAndSettle();
      expect(find.byKey(const ValueKey('pregunta_altura')), findsOneWidget);
      for (final q in c.preguntasGraduadas) {
        expect(find.text(q.enunciado.resolve(lang)), findsOneWidget);
      }
    }
  });
}
