import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/brand/lua_valeria.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/movimiento.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';

import '../helpers/pasarela.dart';

/// O-20261221-10: de 2 a 6 años la rueda de Lunes a Viernes con Lúa lleva
/// DENTRO la escena del día (lámina centro, palabras del día y la pregunta de
/// Lúa), con animación, en Hoy de casa y en Hoy del Modo Aula, en gl y es.
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  const cursos = ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6'];
  const idades = {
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
    for (final c in cursos) {
      EscenasRepositorio.poner(c, escenasDe(c));
    }
  });

  // Los tests corren con el movimiento parado para poder asentar; la
  // animación se comprueba soltándolo (ver _comprobar).
  final quieto = ValueNotifier<bool>(true);
  setUp(() {
    quieto.value = true;
    luaQuieta = false;
  });
  tearDown(() => luaQuieta = true);

  Widget conMovimiento(BuildContext c, Widget? child) =>
      ValueListenableBuilder<bool>(
        valueListenable: quieto,
        builder: (_, q, __) => MediaQuery(
          data: MediaQuery.of(c).copyWith(disableAnimations: q),
          child: child!,
        ),
      );

  Future<void> alto(WidgetTester tester) async {
    tester.view.physicalSize = const Size(412, 30000);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
  }

  // Sin pumpAndSettle: con el movimiento suelto Lúa no deja de moverse.
  Future<void> esperar(WidgetTester tester) async {
    for (var i = 0; i < 20; i++) {
      await tester.pump(const Duration(milliseconds: 60));
      await tester.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 40)));
    }
  }

  for (final c in cursos) {
    for (final lang in [AppLanguage.gl, AppLanguage.es]) {
      testWidgets('$c ${lang.name}: Hoy de casa, escena dentro de la rueda',
          (tester) async {
        await alto(tester);
        final store = CriancasStore.enMemoria([
          Crianza(id: 'c1', nome: 'Uxía', idade: idades[c]!, curso: c),
        ]);
        await tester.pumpWidget(
          MaterialApp(
            builder: conMovimiento,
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
        await _comprobar(tester, c, lang, toca, quieto);
      });

      testWidgets(
          '$c ${lang.name}: Hoy del Modo Aula, escena dentro de la rueda',
          (tester) async {
        await alto(tester);
        await tester.pumpWidget(
          MaterialApp(
            builder: conMovimiento,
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
        await _comprobar(tester, c, lang, toca, quieto);
      });
    }
  }
}

Future<void> _comprobar(WidgetTester tester, String c, AppLanguage lang,
    DiaQueToca toca, ValueNotifier<bool> quieto) async {
  final e =
      EscenasRepositorio.sync(c)!.da(toca.dia.mesCalendario, toca.dia.semana)!;
  final dia = e.paraElDia(toca.dia.dia);
  final rueda = find.byKey(const Key('learn_camino'));
  expect(rueda, findsOneWidget, reason: c);
  final pieza = find.descendant(
    of: rueda,
    matching: find.byKey(const Key('learn_escena_rueda')),
  );
  expect(pieza, findsOneWidget, reason: '$c escena dentro de la rueda');
  Finder dentro(Finder f) => find.descendant(of: pieza, matching: f);
  final lamina = e.palabras[e.centro]!.lamina;
  expect(dentro(find.byKey(Key('lamina_palabra_$lamina'))), findsOneWidget,
      reason: '$c lámina centro');
  final delDia = e.palabrasDelDia(toca.dia.dia);
  expect(delDia, isNotEmpty, reason: c);
  for (final w in delDia) {
    expect(dentro(find.byKey(Key('learn_escena_palabra_${w.clave}'))),
        findsOneWidget,
        reason: '$c ${w.clave}');
  }
  expect(dentro(find.byKey(const Key('lua_pregunta'))), findsOneWidget);
  expect(dentro(find.text(dia.cadena.first.en)), findsOneWidget, reason: c);
  expect(dentro(find.text(dia.cadena.first.significado.resolve(lang))),
      findsOneWidget,
      reason: c);
  // Animación: la lámina flota y Lúa se mueve dentro de la pieza.
  // Se suelta el movimiento: las piezas de la rueda pasan a animarse.
  quieto.value = false;
  await tester.pump();
  Offset pos(Key k) => tester.getTopLeft(dentro(find.byKey(k)));
  final antes = pos(const Key('learn_escena_centro'));
  final flotaLua = find.descendant(
      of: dentro(find.byKey(const Key('lua_pregunta'))),
      matching: find.byType(Flotar));
  expect(flotaLua, findsOneWidget, reason: c);
  final antesLua = tester.getTopLeft(
      find.descendant(of: flotaLua, matching: find.byType(SaltoLua)));
  await tester.pump(const Duration(milliseconds: 700));
  expect(pos(const Key('learn_escena_centro')), isNot(antes),
      reason: '$c la lámina no se mueve');
  expect(
      tester.getTopLeft(
          find.descendant(of: flotaLua, matching: find.byType(SaltoLua))),
      isNot(antesLua),
      reason: '$c Lúa no se mueve');
}
