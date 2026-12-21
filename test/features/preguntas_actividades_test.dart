import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/brand/lua_valeria.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/actividad_lua_preguntas.dart';

import '../helpers/pasarela.dart';

/// O-20261221-11: de 2 a 6 años las preguntas de la escena del día van dentro
/// de las actividades con Lúa de Hoy (casa y Modo Aula), enteras y en orden;
/// 0 a 2 no cambia.
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  const cursos = ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6'];
  const idades = {
    'curso_0_2': 1,
    'curso_2_3': 2,
    'curso_3_4': 3,
    'curso_4_5': 4,
    'curso_5_6': 5,
  };
  final agora = DateTime(2026, 10, 6, 10);
  final toca = DiaQueToca.para(agora: agora);

  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );

  setUpAll(() {
    for (final c in [...cursos, 'curso_0_2']) {
      if (File('assets/content/escenas/escenas_$c.json').existsSync()) {
        EscenasRepositorio.poner(c, escenasDe(c));
      }
    }
  });

  setUp(() => luaQuieta = false);
  tearDown(() => luaQuieta = true);

  Widget sinMovimiento(BuildContext c, Widget? child) => MediaQuery(
        data: MediaQuery.of(c).copyWith(disableAnimations: true),
        child: child!,
      );

  void alto(WidgetTester tester) {
    tester.view.physicalSize = const Size(412, 30000);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
  }

  Future<void> esperar(WidgetTester tester) async {
    for (var i = 0; i < 20; i++) {
      await tester.pump(const Duration(milliseconds: 60));
      await tester.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 40)));
    }
  }

  Future<void> montarCasa(
      WidgetTester tester, String c, AppLanguage lang) async {
    alto(tester);
    final store = CriancasStore.enMemoria([
      Crianza(id: 'c1', nome: 'Uxía', idade: idades[c]!, curso: c),
    ]);
    await tester.pumpWidget(
      MaterialApp(
        builder: sinMovimiento,
        theme: AppTheme.temaFamilias,
        home: PortalFamiliasScreen(
          repository: p.contenido,
          audioService: p.audio,
          currentLanguage: lang,
          onToggleLanguage: () {},
          premios: p.premios,
          calendario: p.store,
          criancas: store,
          agora: agora,
        ),
      ),
    );
    await esperar(tester);
  }

  Future<void> montarAula(
      WidgetTester tester, String c, AppLanguage lang) async {
    alto(tester);
    await tester.pumpWidget(
      MaterialApp(
        builder: sinMovimiento,
        theme: AppTheme.temaFamilias,
        home: HoxeDocentesScreen(
          repository: p.contenido,
          language: lang,
          onLanguageChanged: (_) {},
          cursoId: c,
          onCambiarCurso: (_) {},
          audioService: p.audio,
          agora: agora,
        ),
      ),
    );
    await esperar(tester);
  }

  void comprobar(WidgetTester tester, String c, AppLanguage lang) {
    final e = EscenasRepositorio.sync(c)!
        .da(toca.dia.mesCalendario, toca.dia.semana)!;
    final cadena = e.paraElDia(toca.dia.dia).cadena;
    expect(cadena, isNotEmpty, reason: c);
    final tramos = repartirPreguntas(cadena, actividadesLuaDelDia);
    expect(tramos.expand((t) => t).toList(), cadena,
        reason: '$c el reparto no es la cadena entera y en orden');
    final camino = find.byKey(const Key('learn_camino'));
    expect(camino, findsOneWidget, reason: c);
    var global = 0;
    double? yAnterior;
    for (final (a, tramo) in tramos.indexed) {
      final actividad = find.descendant(
        of: camino,
        matching: find.byKey(Key('actividade_lua_${a + 1}')),
      );
      expect(actividad, findsOneWidget, reason: '$c actividad ${a + 1}');
      for (final q in tramo) {
        global++;
        final pieza = find.descendant(
          of: actividad,
          matching: find.byKey(Key('actividade_lua_${a + 1}_pregunta_$global')),
        );
        expect(pieza, findsOneWidget, reason: '$c pregunta $global');
        expect(find.descendant(of: pieza, matching: find.text(q.en)),
            findsOneWidget,
            reason: '$c ${q.en}');
        expect(
            find.descendant(
                of: pieza, matching: find.text(q.significado.resolve(lang))),
            findsOneWidget,
            reason: '$c ${q.significado.resolve(lang)}');
        // En orden: cada pregunta va más abajo que la anterior.
        final y = tester.getTopLeft(pieza).dy;
        if (yAnterior != null) {
          expect(y, greaterThan(yAnterior), reason: '$c orden $global');
        }
        yAnterior = y;
      }
    }
    expect(global, cadena.length, reason: '$c cadena entera');
    expect(
        find.descendant(
          of: camino,
          matching: find.byKey(Key('actividade_lua_${tramos.length + 1}')),
        ),
        findsNothing,
        reason: '$c sobran actividades');
  }

  test('repartirPreguntas: entera, en orden y sin tramos vacíos', () {
    for (final c in cursos) {
      for (final e in escenasDe(c).escenas) {
        for (var d = 1; d <= 5; d++) {
          final cadena = e.paraElDia(d).cadena;
          final t = repartirPreguntas(cadena, actividadesLuaDelDia);
          expect(t.expand((x) => x).toList(), cadena, reason: '$c ${e.id} $d');
          expect(t.every((x) => x.isNotEmpty), isTrue);
        }
      }
    }
  });

  for (final c in cursos) {
    for (final lang in [AppLanguage.gl, AppLanguage.es]) {
      testWidgets('$c ${lang.name}: Hoy de casa, preguntas dentro',
          (tester) async {
        await montarCasa(tester, c, lang);
        comprobar(tester, c, lang);
      });
      testWidgets('$c ${lang.name}: Hoy del Modo Aula, preguntas dentro',
          (tester) async {
        await montarAula(tester, c, lang);
        comprobar(tester, c, lang);
      });
    }
  }

  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    testWidgets('curso_0_2 ${lang.name}: casa y aula siguen sin escena',
        (tester) async {
      await montarCasa(tester, 'curso_0_2', lang);
      expect(find.byKey(const Key('learn_escena_rueda')), findsNothing);
      expect(find.byKey(const Key('actividade_lua_1')), findsNothing);
      await montarAula(tester, 'curso_0_2', lang);
      expect(find.byKey(const Key('learn_escena_rueda')), findsNothing);
      expect(find.byKey(const Key('actividade_lua_1')), findsNothing);
    });
  }
}
