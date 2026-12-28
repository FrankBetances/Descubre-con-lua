import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/data/models/guia_dias_model.dart';
import 'package:descubre_con_lua/core/brand/lua_valeria.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';

import '../helpers/pasarela.dart';

/// O-20261222-1: el círculo de Lunes a Viernes de 2 a 6 años es el de 0 a 2,
/// pieza por pieza, en las cuatro edades, en casa y en el Modo Aula. Nada
/// suelto debajo del título de la escena (F-20261222-3).
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  const cursos = [
    'curso_0_2',
    'curso_2_3',
    'curso_3_4',
    'curso_4_5',
    'curso_5_6'
  ];
  const idades = {
    'curso_0_2': 1,
    'curso_2_3': 2,
    'curso_3_4': 3,
    'curso_4_5': 4,
    'curso_5_6': 5,
  };
  final agora = DateTime(2026, 10, 6, 10);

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

  setUp(() => luaQuieta = false);
  tearDown(() => luaQuieta = true);

  Widget conMovimiento(BuildContext c, Widget? child) => MediaQuery(
        data: MediaQuery.of(c).copyWith(disableAnimations: true),
        child: child!,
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

  Future<List<String>> casa(WidgetTester tester, String c) async {
    await tester.pumpWidget(
      MaterialApp(
        key: ValueKey('casa$c'),
        builder: conMovimiento,
        theme: AppTheme.temaFamilias,
        home: PortalFamiliasScreen(
          repository: p.contenido,
          audioService: p.audio,
          currentLanguage: AppLanguage.es,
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
    await esperar(tester);
    return _piezas(tester);
  }

  Future<List<String>> aula(WidgetTester tester, String c) async {
    await tester.pumpWidget(
      MaterialApp(
        key: ValueKey('aula$c'),
        builder: conMovimiento,
        theme: AppTheme.temaFamilias,
        home: HoxeDocentesScreen(
          repository: p.contenido,
          language: AppLanguage.es,
          onLanguageChanged: (_) {},
          cursoId: c,
          onCambiarCurso: (_) {},
          audioService: p.audio,
          agora: agora,
        ),
      ),
    );
    await esperar(tester);
    return _piezas(tester);
  }

  for (final (sitio, montar) in [('casa', casa), ('Modo Aula', aula)]) {
    testWidgets('$sitio: el círculo de 2 a 6 años es el de 0 a 2',
        (tester) async {
      await alto(tester);
      final modelo = await montar(tester, 'curso_0_2');
      expect(modelo, contains('learn_lua'));
      for (final c in cursos.skip(1)) {
        // O-20261228-1: en casa, los cursos con guía llevan además el domingo.
        final esperado = [
          for (final p in modelo) ...[
            if (p == 'learn_globo' &&
                sitio == 'casa' &&
                cursosConGuia.contains(c))
              'learn_nodo_5',
            p,
          ],
        ];
        expect(await montar(tester, c), esperado, reason: c);
      }
    });
  }
}

/// Las piezas del camino, en orden, sin lo que cambia con la edad.
List<String> _piezas(WidgetTester tester) => [
      for (final el in find
          .descendant(
            of: find.byKey(const Key('learn_camino')),
            matching: find.byWidgetPredicate((w) => w.key is ValueKey<String>),
          )
          .evaluate())
        (el.widget.key! as ValueKey<String>).value,
    ];
