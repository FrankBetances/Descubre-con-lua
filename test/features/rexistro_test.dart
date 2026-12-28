import 'dart:io';

import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/guia_dias_model.dart';
import 'package:descubre_con_lua/data/models/leccion_model.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/criancas/marcar_palabras_screen.dart';
import 'package:descubre_con_lua/features/criancas/xogo_lua.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import '../helpers/pasarela.dart';

/// El registro de lo que la familia ha visto, los puntos y la racha, en las
/// cinco edades.
void main() {
  const cursos = [
    'curso_0_2',
    'curso_2_3',
    'curso_3_4',
    'curso_4_5',
    'curso_5_6',
  ];
  const pezas = [
    PezaDaLeccion(
      tipo: 'palabra',
      en: 'Leaf',
      significado: LocalizedString(gl: 'folla', es: 'hoja'),
    ),
    PezaDaLeccion(
      tipo: 'palabra',
      en: 'Clap',
      significado: LocalizedString(gl: 'palmada', es: 'palmada'),
    ),
  ];
  const semana = 'curso_4_5/11/2';

  setUpAll(Pasarela.cargarFontes);

  CriancasStore store(String curso) => CriancasStore.enMemoria([
        Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: curso),
      ]);

  Future<void> montar(
    WidgetTester tester,
    CriancasStore s, {
    AppLanguage lang = AppLanguage.es,
    Size size = const Size(390, 844),
    double escala = 1,
  }) async {
    tester.view.physicalSize = size;
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.temaFamilias,
        builder: (context, child) => MediaQuery(
          data: MediaQuery.of(context)
              .copyWith(textScaler: TextScaler.linear(escala)),
          child: child!,
        ),
        home: MarcarEnDezSegundosScreen(
          store: s,
          crianza: s.criancas.first,
          semana: semana,
          palabras: pezas,
          language: lang,
          agora: DateTime(2026, 11, 10),
        ),
      ),
    );
    await tester.pumpAndSettle();
  }

  Finder opcion(String palabra, String o) =>
      find.byKey(ValueKey('marcar10_${palabra}_$o'));

  Color cor(WidgetTester tester, String palabra, String o) =>
      tester.widget<Material>(opcion(palabra, o)).color!;

  Future<void> tocar(WidgetTester tester, String palabra, String o) async {
    await tester.ensureVisible(opcion(palabra, o));
    await tester.pumpAndSettle();
    await tester.tap(opcion(palabra, o));
    await tester.pumpAndSettle();
  }

  const opcions = ['aindaNon', 'entende', 'di', 'non_sei'];

  for (final curso in cursos) {
    for (final lang in [AppLanguage.gl, AppLanguage.es]) {
      testWidgets(
          '$curso ${lang.name}: cuatro opciones iguales, ninguna marcada y '
          'cada una hace lo suyo', (tester) async {
        final guia = GuiaDias.lido!;
        String t(String k) => guia.rexistro[k]!.resolve(lang);
        final s = store(curso);
        await montar(tester, s, lang: lang);

        expect(find.text(t('titulo')), findsOneWidget);
        expect(find.text(t('so_o_visto')), findsOneWidget);
        expect(find.text(t('para_que')), findsOneWidget);
        final tamanos = <Size>{};
        for (final o in opcions) {
          expect(opcion('Leaf', o), findsOneWidget);
          expect(cor(tester, 'Leaf', o), Colors.white, reason: 'sin premarcar');
          tamanos.add(tester.getSize(opcion('Leaf', o)));
          expect(
            find.descendant(of: opcion('Leaf', o), matching: find.text(t(o))),
            findsOneWidget,
          );
          final pista = t(o == 'di' && curso == 'curso_0_2'
              ? 'di_pista_0_2'
              : '${o}_pista');
          expect(
            find.descendant(of: opcion('Leaf', o), matching: find.text(pista)),
            findsOneWidget,
          );
        }
        expect(tamanos, hasLength(1), reason: 'las cuatro miden lo mismo');
        // Sin cuenta de escuchas, sin línea de «0 veces».
        expect(find.byKey(const ValueKey('escoitas_leaf')), findsNothing);

        await tocar(tester, 'Leaf', 'non_sei');
        expect(cor(tester, 'Leaf', 'non_sei'), isNot(Colors.white));
        expect(find.text(t('non_sei_lua')), findsOneWidget);
        expect(s.tarxetasDe('c1'), isEmpty);
        expect(s.marcasDaSemana('c1', semana), isEmpty);
        expect(s.escoitasDe('c1', 'Leaf'), 0);

        await tocar(tester, 'Leaf', 'di');
        expect(find.text(t('di_lua')), findsOneWidget);
        expect(s.observacion('c1', semana, 'Leaf'), Observacion.di);
        final reps = s.tarxetaDe('c1', 'Leaf')!.reps;

        // «No estoy seguro» no quita la marca que hubiera, y Lúa lo dice.
        await tocar(tester, 'Leaf', 'non_sei');
        expect(find.text(t('non_sei_lua_xa')), findsOneWidget);
        expect(find.text(t('non_sei_lua')), findsNothing);
        expect(s.observacion('c1', semana, 'Leaf'), Observacion.di);
        expect(s.tarxetaDe('c1', 'Leaf')!.reps, reps);

        await tocar(tester, 'Leaf', 'entende');
        expect(find.text(t('entende_lua')), findsOneWidget);
        expect(s.observacion('c1', semana, 'Leaf'), Observacion.entende);

        await tocar(tester, 'Leaf', 'aindaNon');
        expect(find.text(t('aindaNon_lua')), findsOneWidget);
        expect(cor(tester, 'Leaf', 'aindaNon'), isNot(Colors.white));
        expect(s.marcasDaSemana('c1', semana), isEmpty);
        // Lo que dice Lúa es verdad: la palabra queda para «Vuelven hoy».
        expect(
          s
              .tarxetasVencidas('c1', agora: DateTime(2026, 11, 16))
              .map((c) => c.lemma),
          contains('Leaf'),
        );
        expect(tester.takeException(), isNull);
      });

      testWidgets('$curso ${lang.name}: 360 px y letra 1.8 sin desbordar',
          (tester) async {
        final s = store(curso);
        await montar(tester, s,
            lang: lang, size: const Size(360, 740), escala: 1.8);
        for (final p in ['Leaf', 'Clap']) {
          for (final o in opcions) {
            await tocar(tester, p, o);
            expect(tester.takeException(), isNull);
          }
        }
        await tester.scrollUntilVisible(
          find.byKey(const Key('rexistro_apoio')),
          200,
          scrollable: find.byType(Scrollable).first,
        );
        expect(tester.takeException(), isNull);
      });
    }
  }

  testWidgets('con «entiende» guardado, «no estoy seguro» lo dice',
      (tester) async {
    for (final curso in cursos) {
      for (final lang in [AppLanguage.gl, AppLanguage.es]) {
        final s = store(curso);
        await s.observar('c1', semana, 'Leaf', Observacion.entende);
        await montar(tester, s, lang: lang);
        await tocar(tester, 'Leaf', 'non_sei');
        expect(
          find.text(GuiaDias.lido!.rexistro['non_sei_lua_xa']!.resolve(lang)),
          findsOneWidget,
        );
        expect(s.observacion('c1', semana, 'Leaf'), Observacion.entende);
        await tester.pumpWidget(const SizedBox());
      }
    }
  });

  testWidgets('una marca guardada de entiende o dice sale marcada',
      (tester) async {
    final s = store('curso_4_5');
    await s.observar('c1', semana, 'Leaf', Observacion.entende);
    await montar(tester, s);
    expect(cor(tester, 'Leaf', 'entende'), isNot(Colors.white));
    expect(cor(tester, 'Clap', 'aindaNon'), Colors.white);
  });

  testWidgets('en 390x844 se ve la mayor parte de dos palabras',
      (tester) async {
    for (final lang in [AppLanguage.gl, AppLanguage.es]) {
      await montar(tester, store('curso_4_5'), lang: lang);
      final fondo =
          tester.getTopLeft(find.byKey(const Key('marcar10_listo'))).dy;
      final segunda = find.byKey(const ValueKey('marcar10_card_Clap'));
      final top = tester.getTopLeft(segunda).dy;
      final alto = tester.getSize(segunda).height;
      debugPrint('$lang: segunda tarjeta $top + $alto, fondo $fondo');
      expect((fondo - top) / alto, greaterThan(0.5));
      await tester.pumpWidget(const SizedBox());
    }
  });

  group('puntos y racha', () {
    final c = CatalogoLua.lido!;

    XogoLua xogar(XogoLua g, DateTime dia,
            {int palabras = 0, bool p = false}) =>
        rexistrarSesion(g, c, agora: dia, palabras: palabras, perfecta: p).xogo;

    test('los mismos puntos se marque lo que se marque, en las cinco edades',
        () async {
      for (final curso in cursos) {
        final xp = <int>{};
        for (final o in [null, Observacion.entende, Observacion.di]) {
          final s = store(curso);
          if (o != null) {
            await s.observar('c1', semana, 'Leaf', o);
            await s.observar('c1', semana, 'Clap', o);
          }
          final r = await s.xogarHoxe(
            'c1',
            c,
            agora: DateTime(2026, 11, 10),
            semana: semana,
            palabrasDaSemana: ['Leaf', 'Clap'],
          );
          xp.add(r.xpGanado);
        }
        // Base 20, veinte fijos y la racha del primer día.
        expect(xp, {42});
      }
    });

    // Noviembre de 2026: el 6 es viernes y el 9, lunes.
    test('de viernes a lunes sigue', () {
      var g = xogar(const XogoLua(), DateTime(2026, 11, 6));
      expect(g.rachaViva(DateTime(2026, 11, 9)), 1);
      g = xogar(g, DateTime(2026, 11, 9));
      expect(g.racha, 2);
    });

    test('un miércoles perdido sigue', () {
      var g = xogar(const XogoLua(), DateTime(2026, 11, 10));
      expect(g.rachaViva(DateTime(2026, 11, 12)), 1);
      g = xogar(g, DateTime(2026, 11, 12));
      expect(g.racha, 2);
    });

    test('con dos días entre semana perdidos empieza de nuevo', () {
      var g = xogar(const XogoLua(), DateTime(2026, 11, 9));
      g = xogar(g, DateTime(2026, 11, 10));
      expect(g.racha, 2);
      expect(g.rachaViva(DateTime(2026, 11, 13)), 0);
      expect(xogar(g, DateTime(2026, 11, 13)).racha, 1);
    });

    test('el fin de semana y un día más se perdonan; dos, no', () {
      final g = xogar(const XogoLua(), DateTime(2026, 11, 6));
      expect(g.rachaViva(DateTime(2026, 11, 10)), 1);
      expect(g.rachaViva(DateTime(2026, 11, 11)), 0);
    });

    test('las insignias de perfecta siguen', () {
      final g =
          xogar(const XogoLua(), DateTime(2026, 11, 9), palabras: 6, p: true);
      expect(g.insignias, containsAll(['perfecta', 'maraton']));
    });
  });

  test('ninguna pantalla de casa escribe las etiquetas viejas', () {
    for (final f in Directory('lib').listSync(recursive: true)) {
      if (f is! File || !f.path.endsWith('.dart')) continue;
      expect(f.readAsStringSync(), isNot(contains("'Aún no'")), reason: f.path);
    }
  });
}
