import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/docentes/portal_docentes_screen.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';

import '../helpers/pasarela.dart';

/// O-20270102-2: al tocar GL o ES dentro de una tarjeta abierta desde Hoy, el
/// título y el contenido cambian al momento sin volver atrás.
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  final agora = DateTime(2026, 10, 6, 10);

  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );

  setUpAll(() {
    EscenasRepositorio.poner('curso_3_4', escenasDe('curso_3_4'));
  });

  testWidgets('En casa: cambiar GL y ES dentro de una tarjeta actualiza todo',
      (tester) async {
    tester.view.physicalSize = const Size(412, 30000);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.temaFamilias,
        home: PortalFamiliasScreen(
          repository: p.contenido,
          audioService: p.audio,
          currentLanguage: AppLanguage.es,
          onToggleLanguage: () {},
          premios: p.premios,
          calendario: p.store,
          criancas: CriancasStore.enMemoria([
            const Crianza(
              id: 'c1',
              nome: 'Uxía',
              idade: 3,
              curso: 'curso_3_4',
            ),
          ]),
          agora: agora,
        ),
      ),
    );
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 300)),
    );
    await Pasarela.asentar(tester);
    await Pasarela.abrirTarxeta(tester, 'sesion');

    final pantalla = find.ancestor(
      of: find.byKey(const ValueKey('pantalla_tarxeta_sesion')),
      matching: find.byType(Scaffold),
    );
    expect(pantalla, findsOneWidget);

    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('La sesión de 5 minutos'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('EL DÍA CON LÚA · 5 MOMENTOS'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('A sesión de 5 minutos'),
      ),
      findsNothing,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('O DÍA CON LÚA · 5 MOMENTOS'),
      ),
      findsNothing,
    );

    await tester.tap(
      find.descendant(
        of: pantalla,
        matching: find.byKey(const ValueKey('lingua_gl')),
      ),
    );
    await tester.pumpAndSettle();

    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('A sesión de 5 minutos'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('O DÍA CON LÚA · 5 MOMENTOS'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('La sesión de 5 minutos'),
      ),
      findsNothing,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('EL DÍA CON LÚA · 5 MOMENTOS'),
      ),
      findsNothing,
    );

    await tester.tap(
      find.descendant(
        of: pantalla,
        matching: find.byKey(const ValueKey('lingua_es')),
      ),
    );
    await tester.pumpAndSettle();

    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('La sesión de 5 minutos'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('EL DÍA CON LÚA · 5 MOMENTOS'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('A sesión de 5 minutos'),
      ),
      findsNothing,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('O DÍA CON LÚA · 5 MOMENTOS'),
      ),
      findsNothing,
    );
  });

  testWidgets('Modo Aula: cambiar GL y ES dentro de una tarjeta actualiza todo',
      (tester) async {
    tester.view.physicalSize = const Size(412, 30000);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.temaDocentes,
        home: PortalDocentesScreen(
          repository: p.contenido,
          audioService: p.audio,
          currentLanguage: AppLanguage.es,
          onToggleLanguage: () {},
          premios: p.premios,
          calendario: p.store,
          agora: agora,
        ),
      ),
    );
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 300)),
    );
    await Pasarela.asentar(tester);
    await Pasarela.abrirTarxeta(tester, 'palabras');

    final pantalla = find.ancestor(
      of: find.byKey(const ValueKey('pantalla_tarxeta_palabras')),
      matching: find.byType(Scaffold),
    );
    expect(pantalla, findsOneWidget);

    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('Las palabras de hoy'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('PALABRAS DE HOY'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('As palabras de hoxe'),
      ),
      findsNothing,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('PALABRAS DE HOXE'),
      ),
      findsNothing,
    );

    await tester.tap(
      find.descendant(
        of: pantalla,
        matching: find.byKey(const ValueKey('lingua_gl')),
      ),
    );
    await tester.pumpAndSettle();

    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('As palabras de hoxe'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('PALABRAS DE HOXE'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('Las palabras de hoy'),
      ),
      findsNothing,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('PALABRAS DE HOY'),
      ),
      findsNothing,
    );

    await tester.tap(
      find.descendant(
        of: pantalla,
        matching: find.byKey(const ValueKey('lingua_es')),
      ),
    );
    await tester.pumpAndSettle();

    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('Las palabras de hoy'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('PALABRAS DE HOY'),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('As palabras de hoxe'),
      ),
      findsNothing,
    );
    expect(
      find.descendant(
        of: pantalla,
        matching: find.text('PALABRAS DE HOXE'),
      ),
      findsNothing,
    );
  });
}
