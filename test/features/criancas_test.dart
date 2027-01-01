import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/data/models/guia_dias_model.dart';
import 'package:descubre_con_lua/core/audio/widgets/boton_escuchar.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/core/storage/local_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/leccion_model.dart';
import 'package:descubre_con_lua/features/criancas/axuste_semanal.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/criancas/marcar_palabras_screen.dart';
import 'package:descubre_con_lua/features/criancas/xogo_lua.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';

import '../helpers/pasarela.dart';

/// O-20261109-1: el registro de cada niño en casa, el chip con su nombre,
/// varios niños y la pantalla de resultados.
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  final martes = DateTime(2026, 10, 6, 10);

  CriancasStore storeEnDisco(Directory dir) => CriancasStore(
        store: LocalStore(
          fileName: CriancasStore.nomeFicheiro,
          overrideDirectory: dir.path,
        ),
      );

  Directory dir() {
    final d = Directory.systemTemp.createTempSync('criancas_');
    addTearDown(() => d.deleteSync(recursive: true));
    return d;
  }

  Future<void> abrir(
    WidgetTester tester,
    CriancasStore store, {
    AppLanguage lang = AppLanguage.gl,
  }) async {
    tester.view.physicalSize = const Size(412, 915);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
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
          criancas: store,
          agora: martes,
        ),
      ),
    );
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 50)),
    );
    await Pasarela.asentar(tester);
  }

  testWidgets(
    'a primeira vez pide nome, idade e curso con Lúa; a segunda xa non',
    (tester) async {
      final d = dir();
      final s1 = storeEnDisco(d);
      await abrir(tester, s1);
      expect(find.byKey(const Key('rexistro_crianza')), findsOneWidget);
      final boton = find.byKey(const Key('rexistro_gardar'));
      expect(tester.widget<FilledButton>(boton).onPressed, isNull);
      await tester.drag(
        find.byKey(const Key('rexistro_crianza')),
        const Offset(0, -400),
      );
      await tester.pump();
      expect(find.byKey(const Key('rexistro_privacidade')), findsOneWidget);
      await tester.drag(
        find.byKey(const Key('rexistro_crianza')),
        const Offset(0, 400),
      );
      await tester.pump();

      await tester.enterText(find.byKey(const Key('rexistro_nome')), 'Breixo');
      await tester.tap(find.byKey(const ValueKey('rexistro_idade_3')));
      await tester.pump();
      await tester.ensureVisible(
        find.byKey(const ValueKey('rexistro_rutina_comida')),
      );
      await tester.tap(find.byKey(const ValueKey('rexistro_rutina_comida')));
      await tester.pump();
      await tester.ensureVisible(
        find.byKey(const ValueKey('rexistro_curso_curso_3_4')),
      );
      // La edad propone su curso.
      expect(
        tester
            .widget<ChoiceChip>(
              find.byKey(const ValueKey('rexistro_curso_curso_3_4')),
            )
            .selected,
        isTrue,
      );
      await tester.ensureVisible(boton);
      await tester.runAsync(() async {
        await tester.tap(boton);
        await Future<void>.delayed(const Duration(milliseconds: 50));
      });
      await Pasarela.asentar(tester);

      expect(s1.criancas.single.rutinas, contains('comida'));

      // P11.3 + Alta única: Breixo tiene 3 años (>=2) -> entra en la prueba de Lúa.
      expect(find.byKey(const Key('proba_titulo')), findsOneWidget);
      await tester.runAsync(() async {
        await tester.tap(find.byKey(const Key('proba_saltar')));
        await Future<void>.delayed(const Duration(milliseconds: 50));
      });
      await Pasarela.asentar(tester);

      // P11.1: tras acabar la prueba, pregunta si hay otro niño en casa.
      expect(find.byKey(const Key('rexistro_outro_neno')), findsOneWidget);
      expect(find.text('Hai outro neno ou nena na casa?'), findsOneWidget);
      await tester.tap(find.byKey(const Key('rexistro_outro_non')));
      await Pasarela.asentar(tester);

      expect(find.byKey(const Key('hoxe_familias')), findsOneWidget);
      expect(find.byKey(const Key('selector_nome')), findsOneWidget);
      expect(find.text('Breixo · '), findsOneWidget);
      expect(find.text('3-4 anos'), findsWidgets);

      // Otra vez, como al volver a abrir la app: sin registro ni prueba, con Breixo.
      await tester.pumpWidget(const SizedBox());
      await abrir(tester, storeEnDisco(d));
      expect(find.byKey(const Key('rexistro_crianza')), findsNothing);
      expect(find.byKey(const Key('retomar_proba_entrada_card')), findsNothing);
      expect(find.text('Breixo · '), findsOneWidget);
      expect(find.text('3-4 anos'), findsWidgets);
    },
  );

  testWidgets('alta: rexistrar varios nenos seguidos sen saír', (tester) async {
    final d = dir();
    final s = storeEnDisco(d);
    await abrir(tester, s, lang: AppLanguage.es);

    await tester.enterText(find.byKey(const Key('rexistro_nome')), 'Sabela');
    await tester.tap(find.byKey(const ValueKey('rexistro_idade_1')));
    await tester.pump();
    await tester.ensureVisible(find.byKey(const Key('rexistro_gardar')));
    await tester.runAsync(() async {
      await tester.tap(find.byKey(const Key('rexistro_gardar')));
      await Future<void>.delayed(const Duration(milliseconds: 50));
    });
    await Pasarela.asentar(tester);

    // O-20270101-1: de 0 a 2 años, las diez palabras en vez del juego.
    expect(find.byKey(const Key('proba_primeiras')), findsOneWidget);
    await tester.runAsync(() async {
      await tester.tap(find.byKey(const Key('proba_saltar')));
      await Future<void>.delayed(const Duration(milliseconds: 50));
    });
    await Pasarela.asentar(tester);
    expect(find.text('¿Hay otro niño o niña en casa?'), findsOneWidget);
    await tester.tap(find.byKey(const Key('rexistro_outro_si')));
    await Pasarela.asentar(tester);

    await tester.enterText(find.byKey(const Key('rexistro_nome')), 'Brais');
    await tester.tap(find.byKey(const ValueKey('rexistro_idade_5')));
    await tester.pump();
    await tester.ensureVisible(find.byKey(const Key('rexistro_gardar')));
    await tester.runAsync(() async {
      await tester.tap(find.byKey(const Key('rexistro_gardar')));
      await Future<void>.delayed(const Duration(milliseconds: 50));
    });
    await Pasarela.asentar(tester);

    // Brais (5 años) pasa por la prueba como último tramo antes de preguntar otro.
    expect(find.byKey(const Key('proba_titulo')), findsOneWidget);
    await tester.runAsync(() async {
      await tester.tap(find.byKey(const Key('proba_saltar')));
      await Future<void>.delayed(const Duration(milliseconds: 50));
    });
    await Pasarela.asentar(tester);

    expect(find.byKey(const Key('rexistro_outro_neno')), findsOneWidget);
    await tester.tap(find.byKey(const Key('rexistro_outro_non')));
    await Pasarela.asentar(tester);

    expect(s.criancas.map((c) => c.nome), ['Sabela', 'Brais']);
    expect(find.byKey(const Key('fila_nenos_hoxe')), findsOneWidget);
    expect(find.byKey(const ValueKey('hoxe_neno_c1')), findsOneWidget);
    expect(find.byKey(const ValueKey('hoxe_neno_c2')), findsOneWidget);
  });

  testWidgets(
    'varios nenos: cambiar de neno, de curso e borrar',
    (tester) async {
      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Uxía', idade: 1, curso: 'curso_0_2'),
        Crianza(id: 'c2', nome: 'Antón', idade: 5, curso: 'curso_5_6'),
      ]);
      await abrir(tester, store);
      expect(find.text('Uxía · '), findsOneWidget);

      await tester.tap(find.byKey(const ValueKey('selector_idade')));
      await Pasarela.asentar(tester);
      expect(find.byKey(const Key('folla_crianza')), findsOneWidget);
      // P11.1: la lista de cursos ya no está en la hoja del chip.
      for (final c in CriancasStore.cursosOrde) {
        expect(find.byKey(ValueKey('idade_$c')), findsNothing);
      }

      await tester.tap(find.byKey(const ValueKey('crianza_c2')));
      await Pasarela.asentar(tester);
      expect(find.byKey(const Key('selector_nome')), findsOneWidget);
      expect(find.text('Antón · '), findsOneWidget);
      expect(find.text('5-6 anos'), findsWidgets);

      // Cambiar el curso solo dentro de «Editar a …», con confirmación.
      await tester.tap(find.byKey(const ValueKey('selector_idade')));
      await Pasarela.asentar(tester);
      await tester.tap(find.byKey(const Key('crianza_editar')));
      await Pasarela.asentar(tester);
      await tester.ensureVisible(
        find.byKey(const ValueKey('rexistro_curso_curso_4_5')),
      );
      await tester.tap(find.byKey(const ValueKey('rexistro_curso_curso_4_5')));
      await tester.pump();
      await tester.ensureVisible(find.byKey(const Key('rexistro_gardar')));
      await tester.tap(find.byKey(const Key('rexistro_gardar')));
      await Pasarela.asentar(tester);
      expect(find.byKey(const Key('rexistro_confirmar_curso')), findsOneWidget);
      await tester.tap(find.byKey(const Key('rexistro_confirmar_curso_si')));
      await Pasarela.asentar(tester);
      expect(store.activa!.curso, 'curso_4_5');

      // Borrar a Antón deja a Uxía.
      await tester.tap(find.byKey(const ValueKey('selector_idade')));
      await Pasarela.asentar(tester);
      await tester.ensureVisible(find.byKey(const Key('crianza_borrar')));
      await tester.tap(find.byKey(const Key('crianza_borrar')));
      await Pasarela.asentar(tester);
      await tester.tap(find.byKey(const Key('crianza_borrar_si')));
      await Pasarela.asentar(tester);
      expect(store.criancas.map((c) => c.nome), ['Uxía']);
      expect(find.text('Uxía · '), findsOneWidget);
    },
  );

  testWidgets(
    'tres nenos (0-2, 3-4 e 5-6): cambia entre eles e actualiza Hoxe, Calendario e Explorar',
    (tester) async {
      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Noa', idade: 1, curso: 'curso_0_2'),
        Crianza(id: 'c2', nome: 'Leo', idade: 3, curso: 'curso_3_4'),
        Crianza(id: 'c3', nome: 'Aldara', idade: 5, curso: 'curso_5_6'),
      ]);
      await abrir(tester, store);

      expect(find.byKey(const Key('fila_nenos_hoxe')), findsOneWidget);
      expect(find.byKey(const ValueKey('hoxe_neno_c1')), findsOneWidget);
      expect(find.byKey(const ValueKey('hoxe_neno_c2')), findsOneWidget);
      expect(find.byKey(const ValueKey('hoxe_neno_c3')), findsOneWidget);
      expect(find.byKey(const ValueKey('hoxe_neno_toca_c1')), findsOneWidget);
      expect(find.byKey(const ValueKey('hoxe_neno_toca_c2')), findsOneWidget);
      expect(find.byKey(const ValueKey('hoxe_neno_toca_c3')), findsOneWidget);

      // 1) Activo inicial: Noa (0-2): Hoxe, Calendario y Explorar en curso_0_2.
      // O-20261221-3: el proyecto, en la tarjeta de la lección de Hoy.
      await Pasarela.abrirTarxeta(tester, 'leccion');
      expect(find.byKey(const Key('proxecto_0_2')), findsOneWidget);
      await Pasarela.volverDaTarxeta(tester);
      await tester.tap(find.byKey(const Key('pestana_calendario')));
      await Pasarela.asentar(tester);
      expect(
        find.byKey(const ValueKey('calendario_leccions_curso_0_2')),
        findsOneWidget,
      );
      await tester.tap(find.byKey(const Key('pestana_explorar')));
      await Pasarela.asentar(tester);
      expect(find.text('0-2 anos'), findsWidgets);

      // 2) Volver a Hoxe y tocar Leo (3-4): Hoxe, Calendario y Explorar pasan a curso_3_4.
      await tester.tap(find.byKey(const Key('pestana_hoxe')));
      await Pasarela.asentar(tester);
      // Hoy crece con la escena de la semana: se sube hasta ver al niño.
      await tester.scrollUntilVisible(
        find.byKey(const ValueKey('hoxe_neno_c2')),
        -300,
        scrollable: find.byType(Scrollable).first,
      );
      await Pasarela.asentar(tester);
      await tester.ensureVisible(find.byKey(const ValueKey('hoxe_neno_c2')));
      await tester.tap(find.byKey(const ValueKey('hoxe_neno_c2')));
      await Pasarela.asentar(tester);
      expect(store.activa!.id, 'c2');
      expect(find.byKey(const Key('proxecto_0_2')), findsNothing);
      await Pasarela.abrirTarxeta(tester, 'leccion');
      await tester.scrollUntilVisible(
        find.byKey(const Key('leccion_cabeceira')),
        300,
        scrollable: find.byType(Scrollable).last,
      );
      expect(
        find.byWidgetPredicate(
          (w) =>
              w.key is ValueKey<String> &&
              (w.key as ValueKey<String>).value.startsWith(
                    'leccion_curso_3_4.',
                  ),
        ),
        findsOneWidget,
      );
      await Pasarela.volverDaTarxeta(tester);

      await tester.tap(find.byKey(const Key('pestana_calendario')));
      await Pasarela.asentar(tester);
      expect(
        find.byKey(const ValueKey('calendario_leccions_curso_3_4')),
        findsOneWidget,
      );

      await tester.tap(find.byKey(const Key('pestana_explorar')));
      await Pasarela.asentar(tester);
      expect(find.text('3-4 anos'), findsWidgets);

      // 3) Volver a Hoxe y tocar Aldara (5-6): Hoxe, Calendario y Explorar pasan a curso_5_6.
      await tester.tap(find.byKey(const Key('pestana_hoxe')));
      await Pasarela.asentar(tester);
      // Hoy crece con la escena de la semana: se sube hasta ver al niño.
      await tester.scrollUntilVisible(
        find.byKey(const ValueKey('hoxe_neno_c3')),
        -300,
        scrollable: find.byType(Scrollable).first,
      );
      await Pasarela.asentar(tester);
      await tester.ensureVisible(find.byKey(const ValueKey('hoxe_neno_c3')));
      await tester.tap(find.byKey(const ValueKey('hoxe_neno_c3')));
      await Pasarela.asentar(tester);
      expect(store.activa!.id, 'c3');

      await Pasarela.abrirTarxeta(tester, 'leccion');
      await tester.scrollUntilVisible(
        find.byKey(const Key('leccion_cabeceira')),
        300,
        scrollable: find.byType(Scrollable).last,
      );
      expect(
        find.byWidgetPredicate(
          (w) =>
              w.key is ValueKey<String> &&
              (w.key as ValueKey<String>).value.startsWith(
                    'leccion_curso_5_6.',
                  ),
        ),
        findsOneWidget,
      );
      await Pasarela.volverDaTarxeta(tester);

      await tester.tap(find.byKey(const Key('pestana_calendario')));
      await Pasarela.asentar(tester);
      expect(
        find.byKey(const ValueKey('calendario_leccions_curso_5_6')),
        findsOneWidget,
      );

      await tester.tap(find.byKey(const Key('pestana_explorar')));
      await Pasarela.asentar(tester);
      expect(find.text('5-6 anos'), findsWidgets);
    },
  );

  testWidgets('setembro propón o curso seguinte por mes e ano de nacemento', (
    tester,
  ) async {
    final store = CriancasStore.enMemoria(const [
      Crianza(
        id: 'c1',
        nome: 'Uxía',
        idade: 1,
        curso: 'curso_0_2',
        mesNacemento: 5,
        anoNacemento: 2024,
      ),
    ]);
    tester.view.physicalSize = const Size(412, 915);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.temaFamilias,
        home: PortalFamiliasScreen(
          repository: p.contenido,
          audioService: p.audio,
          currentLanguage: AppLanguage.gl,
          onToggleLanguage: () {},
          premios: p.premios,
          calendario: p.store,
          criancas: store,
          agora: DateTime(2026, 9, 10),
        ),
      ),
    );
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 50)),
    );
    await Pasarela.asentar(tester);

    expect(find.byKey(const Key('setembro_promocion_card')), findsOneWidget);
    await tester.tap(find.byKey(const Key('setembro_promocion_si')));
    await Pasarela.asentar(tester);

    expect(store.activa!.curso, 'curso_2_3');
    expect(store.activa!.promocionVistaAno, 2026);
    expect(find.byKey(const Key('setembro_promocion_card')), findsNothing);
  });

  testWidgets(
    'resultados: Lúa, sen evolución inventada, e a observación da semana conta',
    (tester) async {
      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
      ]);
      await abrir(tester, store, lang: AppLanguage.es);

      await tester.tap(find.byKey(const ValueKey('selector_idade')));
      await Pasarela.asentar(tester);
      await tester.tap(find.byKey(const Key('crianza_resultados')));
      await Pasarela.asentar(tester);

      expect(find.byKey(const Key('tarxeta_lua')), findsOneWidget);
      expect(find.text('Resultados de Uxía'), findsOneWidget);
      // Sin marcas: ni una cifra que no exista, y la evolución lo dice.
      expect(
        find.descendant(
          of: find.byKey(const Key('resultados_entende')),
          matching: find.text('0'),
        ),
        findsOneWidget,
      );
      final lista = find
          .descendant(
            of: find.byKey(const Key('resultados_crianza')),
            matching: find.byType(Scrollable),
          )
          .first;
      await tester.scrollUntilVisible(
        find.textContaining('Todavía no has marcado ninguna palabra'),
        300,
        scrollable: lista,
      );
      expect(
        find.textContaining('Todavía no has marcado ninguna palabra'),
        findsOneWidget,
      );

      // La primera palabra nueva de esta semana: «la dice».
      final opcion = find.byWidgetPredicate(
        (w) =>
            w.key is ValueKey<String> &&
            (w.key as ValueKey<String>).value.endsWith('_di') &&
            (w.key as ValueKey<String>).value.startsWith('observar_'),
      );
      expect(opcion, findsWidgets);
      await tester.ensureVisible(opcion.first);
      await tester.tap(opcion.first);
      await Pasarela.asentar(tester);

      expect(store.totais('c1'), (entende: 1, di: 1));
      expect(store.evolucion('c1'), hasLength(1));
      await tester.drag(
        find.byKey(const Key('resultados_crianza')),
        const Offset(0, 3000),
      );
      await Pasarela.asentar(tester);
      expect(find.textContaining('Uxía ya entiende 1 palabra'), findsOneWidget);
      expect(
        find.textContaining('Todavía no has marcado ninguna palabra'),
        findsNothing,
      );
      // Lo que hizo la persona adulta, con las medallas de premios.
      await tester.scrollUntilVisible(
        find.byKey(const Key('resultados_adulto')),
        300,
        scrollable: find
            .descendant(
              of: find.byKey(const Key('resultados_crianza')),
              matching: find.byType(Scrollable),
            )
            .first,
      );
      expect(find.textContaining('Días de juego en casa'), findsOneWidget);
    },
  );

  testWidgets('Guías leva aos resultados', (tester) async {
    await abrir(
      tester,
      CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Uxía', idade: 1, curso: 'curso_0_2'),
      ]),
    );
    await tester.tap(find.byKey(const Key('pestana_guias')));
    await Pasarela.asentar(tester);
    await tester.tap(find.byKey(const ValueKey('guia_resultados')));
    await Pasarela.asentar(tester);
    expect(find.byKey(const Key('resultados_crianza')), findsOneWidget);
  });

  test('o que se observa persiste e borrar o neno bórrao todo', () async {
    final d = Directory.systemTemp.createTempSync('criancas_');
    addTearDown(() => d.deleteSync(recursive: true));
    final a = storeEnDisco(d);
    await a.cargar();
    final c = await a.engadir(nome: ' Iria ', idade: 2, curso: 'curso_2_3');
    final s = CriancasStore.semana('curso_2_3', 10, 1);
    await a.observar(c.id, s, 'leaf', Observacion.entende);
    await a.observar(c.id, s, 'tree', Observacion.di);

    final b = storeEnDisco(d);
    await b.cargar();
    expect(b.activa!.nome, 'Iria');
    expect(b.observacion(c.id, s, 'leaf'), Observacion.entende);
    expect(b.totais(c.id), (entende: 2, di: 1));

    await b.borrar(c.id);
    final raw =
        File('${d.path}/${CriancasStore.nomeFicheiro}').readAsStringSync();
    expect(raw.contains('Iria'), isFalse);
    expect(raw.contains('leaf'), isFalse);
  });

  testWidgets(
    'Lúa de Valeria en Hoy: xogar dá XP e a primeira insignia, e a folla de premios a mostra',
    (tester) async {
      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
      ]);
      await abrir(tester, store);
      // O-20261221-3: los premios de Lúa, en su tarjeta de Hoy.
      await Pasarela.abrirTarxeta(tester, 'premios');
      final tarxeta = find.byKey(const Key('tarxeta_lua'));
      await tester.ensureVisible(tarxeta);
      await tester.pumpAndSettle();
      expect(find.text('Nivel 1 · Gatiña'), findsOneWidget);
      expect(find.byKey(const Key('lua_racha')), findsOneWidget);

      await tester.ensureVisible(find.byKey(const Key('lua_acariciar')));
      await tester.pump();
      await tester.tap(find.byKey(const Key('lua_acariciar')));
      await tester.pump();
      expect(find.text('Ronroneo!'), findsOneWidget);
      await tester.pump(const Duration(seconds: 2));

      await tester.ensureVisible(find.byKey(const Key('lua_xogar')));
      await tester.tap(find.byKey(const Key('lua_xogar')));
      await Pasarela.asentar(tester);
      expect(find.byKey(const Key('recompensa_lua')), findsOneWidget);
      expect(find.text('Primeiro paso de Lúa'), findsOneWidget);
      expect(store.xogo('c1').xp, greaterThan(0));
      expect(store.xogo('c1').insignias, contains('primera'));
      await tester.tap(find.byKey(const Key('recompensa_continuar')));
      await Pasarela.asentar(tester);

      // Unha vez ao día.
      expect(
        tester
            .widget<FilledButton>(find.byKey(const Key('lua_xogar')))
            .onPressed,
        isNull,
      );

      await tester.ensureVisible(find.byKey(const Key('lua_premios')));
      await tester.tap(find.byKey(const Key('lua_premios')));
      await Pasarela.asentar(tester);
      expect(find.byKey(const Key('premios_lua')), findsOneWidget);
      expect(find.text('INSIGNIAS · 1 DE 18'), findsOneWidget);
      await tester.scrollUntilVisible(
        find.text('Lazo Escarlata'),
        300,
        scrollable: find
            .descendant(
              of: find.byKey(const Key('premios_lua')),
              matching: find.byType(Scrollable),
            )
            .first,
      );
      expect(find.text('Lazo Escarlata'), findsOneWidget);
    },
  );

  test('o xogo de Valeria: racha, insignias e obxectos', () {
    final c = CatalogoLua.lido!;
    var g = const XogoLua();
    for (var d = 1; d <= 3; d++) {
      g = rexistrarSesion(
        g,
        c,
        agora: DateTime(2026, 10, d, 12),
        palabras: 2,
        perfecta: true,
      ).xogo;
    }
    expect(g.racha, 3);
    expect(g.insignias, containsAll(['primera', 'racha3', 'perfecta']));
    expect(
      g.obxectos,
      containsAll(['snack_fish', 'neck_red_bow', 'head_flower']),
    );
    // El mismo día no suma dos veces.
    final mesmo = rexistrarSesion(
      g,
      c,
      agora: DateTime(2026, 10, 3, 18),
      palabras: 2,
      perfecta: true,
    );
    expect(mesmo.xogo.xp, g.xp);
    expect(mesmo.recompensa.xaXogouHoxe, isTrue);
  });

  testWidgets(
    'Learn de Duolingo: o nodo de hoxe abre a lección paso a paso e o fin dá XP',
    (tester) async {
      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
      ]);
      await abrir(tester, store);
      expect(find.byKey(const Key('learn_banner')), findsOneWidget);
      expect(find.byKey(const Key('learn_empezar')), findsOneWidget);
      expect(find.byKey(const Key('learn_xp')), findsOneWidget);

      // martes: o nodo de hoxe é o segundo.
      await tester.ensureVisible(find.byKey(const ValueKey('learn_nodo_1')));
      await tester.pump();
      await tester.tap(find.byKey(const ValueKey('learn_nodo_1')));
      await Pasarela.asentar(tester);
      expect(find.byKey(const Key('leccion_progreso')), findsOneWidget);
      for (var i = 0; i < 40; i++) {
        if (find.byKey(const Key('leccion_fin')).evaluate().isNotEmpty) break;
        await tester.runAsync(() async {
          await tester.tap(find.byKey(const Key('leccion_continuar')));
          await Future<void>.delayed(const Duration(milliseconds: 20));
        });
        await Pasarela.asentar(tester);
      }
      expect(find.byKey(const Key('leccion_fin')), findsOneWidget);
      expect(find.byKey(const Key('leccion_fin_xp')), findsOneWidget);
      // XP, racha e premio de Lúa, como o fin de duolingo-clone.
      expect(
        find.descendant(
          of: find.byKey(const Key('leccion_fin_racha')),
          matching: find.text('1'),
        ),
        findsOneWidget,
      );
      expect(find.text('Primeiro paso de Lúa'), findsOneWidget);
      expect(store.xogo('c1').xp, greaterThan(0));
      await tester.tap(find.byKey(const Key('leccion_continuar')));
      await Pasarela.asentar(tester);
      expect(find.byKey(const Key('marcar10_titulo')), findsOneWidget);
      await tester.tap(find.byKey(const Key('marcar10_listo')));
      await Pasarela.asentar(tester);
      expect(find.byKey(const Key('learn_banner')), findsOneWidget);
    },
  );

  test(
    'FSRS por neno: semente, vencemento e intervalos distintos por marca',
    () async {
      final d = dir();
      final store = storeEnDisco(d);
      await store.cargar();
      final dia0 = DateTime(2026, 10, 5);
      final n1 = await store.engadir(
        nome: 'Uxía',
        idade: 3,
        curso: 'curso_3_4',
      );
      final n2 = await store.engadir(
        nome: 'Antón',
        idade: 5,
        curso: 'curso_5_6',
      );

      // Siembra conocida: queda programada en el futuro (no vencida hoy).
      await store.sembrarRepaso(
        n1.id,
        ['Leaf', 'River'],
        agora: dia0,
        nivel: Observacion.di,
      );
      expect(store.tarxetasDe(n1.id), hasLength(2));
      expect(store.tarxetasDe(n2.id), isEmpty);
      expect(store.tarxetasVencidas(n1.id, agora: dia0), isEmpty);

      // Marcar «di» alarga más que «entende», y «entende» más que «aindaNon».
      await store.observar(
        n1.id,
        CriancasStore.semana('curso_3_4', 10, 1),
        'Sun',
        Observacion.di,
        agora: dia0,
      );
      await store.observar(
        n1.id,
        CriancasStore.semana('curso_3_4', 10, 1),
        'Cloud',
        Observacion.entende,
        agora: dia0,
      );
      await store.observar(
        n1.id,
        CriancasStore.semana('curso_3_4', 10, 1),
        'Rain',
        Observacion.aindaNon,
        agora: dia0,
      );
      final cSun = store.tarxetaDe(n1.id, 'Sun')!;
      final cCloud = store.tarxetaDe(n1.id, 'Cloud')!;
      final cRain = store.tarxetaDe(n1.id, 'Rain')!;
      expect(cSun.scheduledDays, greaterThanOrEqualTo(cCloud.scheduledDays));
      expect(cCloud.scheduledDays, greaterThanOrEqualTo(cRain.scheduledDays));

      // Cuando pasan días suficientes, las tarjetas vencen para n1 y no para n2.
      final mesDespois = dia0.add(const Duration(days: 30));
      expect(store.tarxetasVencidas(n1.id, agora: mesDespois), hasLength(5));
      expect(store.volvenHoxe(n1.id, agora: mesDespois), hasLength(4));
      expect(store.haiMoitasVencidas(n1.id, agora: mesDespois), isFalse);
      expect(store.tarxetasVencidas(n2.id, agora: mesDespois), isEmpty);

      // Siembra vencida hoy para n2: con 7 (> 6) salta haiMoitasVencidas.
      await store.sembrarRepaso(
        n2.id,
        ['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven'],
        agora: dia0,
        vencidasHoxe: true,
      );
      expect(store.tarxetasVencidas(n2.id, agora: dia0), hasLength(7));
      expect(store.haiMoitasVencidas(n2.id, agora: dia0), isTrue);

      // Persiste en criancas.json y borrar a n1 elimina solo sus tarjetas.
      final re = storeEnDisco(d);
      await re.cargar();
      expect(re.tarxetasDe(n1.id), hasLength(5));
      expect(re.tarxetasDe(n2.id), hasLength(7));
      await re.borrar(n1.id);
      expect(re.tarxetasDe(n1.id), isEmpty);
      expect(re.tarxetasDe(n2.id), hasLength(7));
    },
  );

  testWidgets(
    'Volven hoxe en Hoxe: mostra 2-4 vencidas por neno e >6 frea palabras novas',
    (tester) async {
      final agora = DateTime(2026, 11, 16);
      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Uxía', idade: 3, curso: 'curso_3_4'),
        Crianza(id: 'c2', nome: 'Antón', idade: 5, curso: 'curso_5_6'),
      ]);
      // 7 palabras vencidas hoy para c1 (> 6): no entran palabras nuevas.
      await store.sembrarRepaso(
        'c1',
        ['Clap', 'Knees', 'Leaf', 'Roll', 'Warm', 'Small', 'Tall'],
        agora: agora,
        vencidasHoxe: true,
      );
      // 2 vencidas hoy para c2: sí entran palabras nuevas y muestra 2 en Volven hoxe.
      await store.sembrarRepaso(
        'c2',
        ['Coat', 'Seed'],
        agora: agora,
        vencidasHoxe: true,
      );
      await store.escoller('c1');

      tester.view.physicalSize = const Size(412, 915);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);
      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: PortalFamiliasScreen(
            repository: p.contenido,
            audioService: p.audio,
            currentLanguage: AppLanguage.gl,
            onToggleLanguage: () {},
            premios: p.premios,
            calendario: p.store,
            criancas: store,
            agora: agora,
          ),
        ),
      );
      await tester.runAsync(
        () => Future<void>.delayed(const Duration(milliseconds: 50)),
      );
      await Pasarela.asentar(tester);

      // O-20261201-6 (F-20261201-2): la ruta de Lúa sigue a la vista aunque
      // haya más de 6.
      expect(find.byKey(const Key('learn_banner')), findsOneWidget);
      expect(find.byKey(const Key('learn_camino')), findsOneWidget);
      // O-20261221-3: las que vuelven, en su tarjeta de Hoy. Solo enseña un
      // bloque de hasta 4 tarjetas a la vez.
      await Pasarela.abrirTarxeta(tester, 'volven');
      expect(find.byKey(const Key('volven_hoxe_card')), findsOneWidget);
      expect(find.byKey(const Key('volven_hoxe_titulo')), findsOneWidget);
      expect(find.byKey(const Key('volven_hoxe_sen_novas')), findsOneWidget);
      final visibles = find.byWidgetPredicate(
        (w) =>
            w.key is ValueKey<String> &&
            (w.key! as ValueKey<String>).value.startsWith('volven_hoxe_') &&
            (w.key! as ValueKey<String>).value != 'volven_hoxe_card' &&
            (w.key! as ValueKey<String>).value != 'volven_hoxe_titulo' &&
            (w.key! as ValueKey<String>).value != 'volven_hoxe_sen_novas',
      );
      expect(visibles, findsNWidgets(4));

      // Al marcar «Dia» en una, baja a 6 vencidas: ya entran palabras nuevas.
      await tester.tap(find.byKey(const ValueKey('volven_marcar_Clap_di')));
      await Pasarela.asentar(tester);
      expect(find.byKey(const Key('volven_hoxe_sen_novas')), findsNothing);
      expect(find.byKey(const ValueKey('volven_hoxe_Clap')), findsNothing);
      await Pasarela.volverDaTarxeta(tester);
      expect(find.byKey(const Key('learn_banner')), findsOneWidget);

      // Cambiar a Antón (c2) muestra solo sus 2 palabras vencidas.
      tester
          .state<ScrollableState>(find.byType(Scrollable).first)
          .position
          .jumpTo(0);
      await tester.pumpAndSettle();
      await tester.tap(find.byKey(const ValueKey('hoxe_neno_c2')));
      await Pasarela.asentar(tester);
      await Pasarela.abrirTarxeta(tester, 'volven');
      expect(find.byKey(const ValueKey('volven_hoxe_Coat')), findsOneWidget);
      expect(find.byKey(const ValueKey('volven_hoxe_Seed')), findsOneWidget);
      expect(find.byKey(const ValueKey('volven_hoxe_Knees')), findsNothing);
    },
  );

  testWidgets(
    'M1: marcar tres palabras nunha soa pantalla actualiza FSRS e semanasConMarcas',
    (tester) async {
      final agora = DateTime(2026, 11, 16);
      const neno = Crianza(
        id: 'c1',
        nome: 'Breixo',
        idade: 3,
        curso: 'curso_3_4',
      );
      final store = CriancasStore.enMemoria(const [neno]);
      const pezas = [
        PezaDaLeccion(
          tipo: 'palabra',
          en: 'Leaf',
          significado: LocalizedString(gl: 'folla', es: 'hoja'),
          lamina: 'autumn_leaf',
        ),
        PezaDaLeccion(
          tipo: 'palabra',
          en: 'Clap',
          significado: LocalizedString(gl: 'aplaudir', es: 'aplaudir'),
          lamina: 'body_clap',
        ),
        PezaDaLeccion(
          tipo: 'palabra',
          en: 'Seed',
          significado: LocalizedString(gl: 'semente', es: 'semilla'),
          lamina: 'plant_seed',
        ),
      ];
      tester.view.physicalSize = const Size(412, 915);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: MarcarEnDezSegundosScreen(
            store: store,
            crianza: neno,
            semana: CriancasStore.semana('curso_3_4', 11, 2),
            palabras: pezas,
            language: AppLanguage.gl,
            audioService: p.audio,
            agora: agora,
          ),
        ),
      );
      await Pasarela.asentar(tester);

      expect(find.byKey(const Key('marcar10_titulo')), findsOneWidget);
      await tester.tap(find.byKey(const ValueKey('marcar10_Leaf_di')));
      await tester.tap(find.byKey(const ValueKey('marcar10_Clap_entende')));
      await tester.tap(find.byKey(const ValueKey('marcar10_Seed_aindaNon')));
      await Pasarela.asentar(tester);

      final tarxetas = store.tarxetasDe('c1');
      expect(tarxetas.keys, containsAll(['leaf', 'clap', 'seed']));
      expect(tarxetas['leaf']!.reps, 1);
      expect(tarxetas['seed']!.reps, 1);
      expect(
        tarxetas['leaf']!.scheduledDays,
        greaterThanOrEqualTo(tarxetas['seed']!.scheduledDays),
      );
      expect(store.criancas.single.semanasConMarcas, 1);
      expect(store.escoitasDe('c1', 'Leaf'), 1);
    },
  );

  testWidgets(
    'M1: Lúa pregunta en domingo e recordatorio sen reñir tras dúas semanas sen marcas',
    (tester) async {
      final domingo = DateTime(2026, 11, 15, 11);
      final store = CriancasStore.enMemoria(const [
        Crianza(
          id: 'c1',
          nome: 'Uxía',
          idade: 3,
          curso: 'curso_3_4',
          semanaAlta: 'curso_3_4/9/1',
        ),
      ]);
      tester.view.physicalSize = const Size(412, 915);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: PortalFamiliasScreen(
            repository: p.contenido,
            audioService: p.audio,
            currentLanguage: AppLanguage.gl,
            onToggleLanguage: () {},
            premios: p.premios,
            calendario: p.store,
            criancas: store,
            agora: domingo,
          ),
        ),
      );
      await tester.runAsync(
        () => Future<void>.delayed(const Duration(milliseconds: 50)),
      );
      await Pasarela.asentar(tester);

      expect(find.byKey(const Key('aviso_duas_semanas_sen_marcas')),
          findsOneWidget);
      // O-20261221-3: la pregunta del domingo, en su tarjeta de Hoy.
      await Pasarela.abrirTarxeta(tester, 'domingo');
      expect(find.byKey(const Key('lua_pregunta_card')), findsOneWidget);
      expect(find.byKey(const Key('lua_pregunta_titulo')), findsOneWidget);

      final botonsDomingo = find.byWidgetPredicate(
        (w) =>
            w.key is ValueKey<String> &&
            (w.key! as ValueKey<String>).value.startsWith('lua_pregunta_') &&
            (w.key! as ValueKey<String>).value.endsWith('_di'),
      );
      expect(botonsDomingo, findsWidgets);
      await tester.tap(botonsDomingo.first);
      await Pasarela.asentar(tester);

      expect(store.tarxetasDe('c1'), isNotEmpty);
      expect(store.criancas.single.semanasConMarcas, 1);
      await Pasarela.volverDaTarxeta(tester);
      expect(
          find.byKey(const Key('aviso_duas_semanas_sen_marcas')), findsNothing);
    },
  );

  testWidgets(
    'M4: contador Oíuna N veces por palabra e neno e reinicio ao borrar',
    (tester) async {
      final agora = DateTime(2026, 11, 16);
      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Uxía', idade: 3, curso: 'curso_3_4'),
        Crianza(id: 'c2', nome: 'Antón', idade: 5, curso: 'curso_5_6'),
      ]);
      for (var i = 0; i < 4; i++) {
        await store.rexistrarEscoita('c1', 'Leaf');
      }
      expect(store.escoitasDe('c1', 'Leaf'), 4);
      expect(store.escoitasDe('c2', 'Leaf'), 0);

      tester.view.physicalSize = const Size(412, 915);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: MarcarEnDezSegundosScreen(
            store: store,
            crianza: store.criancas.first,
            semana: CriancasStore.semana('curso_3_4', 11, 2),
            palabras: const [
              PezaDaLeccion(
                tipo: 'palabra',
                en: 'Leaf',
                significado: LocalizedString(gl: 'folla', es: 'hoja'),
              ),
            ],
            language: AppLanguage.es,
            audioService: p.audio,
            agora: agora,
          ),
        ),
      );
      await Pasarela.asentar(tester);

      expect(find.byKey(const ValueKey('escoitas_leaf')), findsOneWidget);
      expect(find.text('La ha oído 4 veces'), findsOneWidget);

      await tester.tap(find.byKey(const ValueKey('marcar10_Leaf_entende')));
      await Pasarela.asentar(tester);
      expect(store.escoitasDe('c1', 'Leaf'), 5);
      expect(find.text('La ha oído 5 veces'), findsOneWidget);

      await store.borrar('c1');
      expect(store.escoitasDe('c1', 'Leaf'), 0);
    },
  );

  testWidgets(
    'Paso 1: o mesmo neno con capa mais e con capa apoio ve pezas distintas en Hoxe',
    (tester) async {
      final toca = DiaQueToca.para(agora: martes);
      // O-20261217-2: de 2 a 6 las capas de Hoy salen de la escena.
      final lec = EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_curso_3_4.json')
              .readAsStringSync(),
        ) as Map<String, dynamic>,
      ).da(toca.dia.mesCalendario, toca.dia.semana)!;
      final prev = CriancasStore.semanaAnterior(
        'curso_3_4',
        toca.dia.mesCalendario,
        toca.dia.semana,
      )!;
      final maisPezas = lec.capas['mais']!.pezas;
      final apoioPezas = lec.capas['apoio']!.pezas;
      expect(maisPezas, isNotEmpty);
      expect(apoioPezas, isNotEmpty);
      expect(
        {for (final pz in maisPezas) pz.en},
        isNot(equals({for (final pz in apoioPezas) pz.en})),
      );

      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Uxía', idade: 3, curso: 'curso_3_4', cupo: 3),
      ]);
      for (final w in ['hello_prev', 'water_prev', 'leaf_prev']) {
        await store.observar(
          'c1',
          prev,
          w,
          Observacion.di,
          agora: martes.subtract(const Duration(days: 7)),
        );
      }
      expect(
        store
            .calcularAxustePara(
              'c1',
              mesCalendario: toca.dia.mesCalendario,
              semana: toca.dia.semana,
              agora: martes,
            )
            .capa,
        CapaSemana.mais,
      );

      await abrir(tester, store);
      // O-20261221-3: la capa de la semana, en su tarjeta de Hoy.
      await Pasarela.abrirTarxeta(tester, 'semana');
      expect(find.byKey(const ValueKey('capa_semanal_mais')), findsOneWidget);
      for (final pz in maisPezas) {
        expect(
          find.byKey(ValueKey('capa_peza_mais_${pz.en}')),
          findsOneWidget,
        );
      }

      await Pasarela.volverDaTarxeta(tester);

      // Mesmo neno con >6 tarxetas vencidas pasa a capa apoio e mostra as súas pezas.
      final antes = martes.subtract(const Duration(days: 10));
      for (var i = 0; i < 7; i++) {
        await store.observar(
          'c1',
          prev,
          'vencida_extra_$i',
          Observacion.aindaNon,
          agora: antes,
        );
      }
      expect(
        store
            .calcularAxustePara(
              'c1',
              mesCalendario: toca.dia.mesCalendario,
              semana: toca.dia.semana,
              agora: martes,
            )
            .capa,
        CapaSemana.apoio,
      );

      await abrir(tester, store);
      await Pasarela.abrirTarxeta(tester, 'semana');
      expect(find.byKey(const ValueKey('capa_semanal_apoio')), findsOneWidget);
      expect(find.byKey(const ValueKey('capa_semanal_mais')), findsNothing);
      for (final pz in apoioPezas) {
        expect(
          find.byKey(ValueKey('capa_peza_apoio_${pz.en}')),
          findsOneWidget,
        );
      }
    },
  );

  testWidgets(
    'Paso 2: dous nenos no mesmo curso e semana con cupo 2 e 5 ven 2 e 5 palabras en Hoxe e na lección',
    (tester) async {
      final leccions = await Leccions.cargar();
      final toca = DiaQueToca.para(agora: martes);
      final lec =
          leccions.da('curso_3_4', toca.dia.mesCalendario, toca.dia.semana)!.$2;
      final prev = CriancasStore.semanaAnterior(
        'curso_3_4',
        toca.dia.mesCalendario,
        toca.dia.semana,
      )!;
      final esperadas2 = lec.novasConCupo(2);
      final esperadas5 = lec.novasConCupo(5);
      expect(esperadas2.length, 2);
      expect(esperadas5.length, 5);

      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Noa', idade: 3, curso: 'curso_3_4', cupo: 2),
        Crianza(id: 'c2', nome: 'Leo', idade: 3, curso: 'curso_3_4', cupo: 4),
      ]);
      for (final w in ['hello_prev', 'water_prev', 'leaf_prev']) {
        await store.observar(
          'c2',
          prev,
          w,
          Observacion.di,
          agora: martes.subtract(const Duration(days: 7)),
        );
      }
      expect(
        store
            .calcularAxustePara(
              'c1',
              mesCalendario: toca.dia.mesCalendario,
              semana: toca.dia.semana,
              agora: martes,
            )
            .cupoNovas,
        2,
      );
      expect(
        store
            .calcularAxustePara(
              'c2',
              mesCalendario: toca.dia.mesCalendario,
              semana: toca.dia.semana,
              agora: martes,
            )
            .cupoNovas,
        5,
      );

      // 1) Nena con cupo = 2.
      await abrir(tester, store);
      // O-20261221-3: la lección de la semana, en su tarjeta de Hoy.
      await Pasarela.abrirTarxeta(tester, 'leccion');
      await tester.scrollUntilVisible(
        find.byKey(const Key('leccion_novas')),
        300,
        scrollable: find.byType(Scrollable).last,
      );
      final chip2 = find.descendant(
        of: find.byKey(const Key('leccion_novas')),
        matching: find.byType(BotonEscuchar),
      );
      expect(chip2, findsNWidgets(2));
      expect(
        pasosDoDia(lec, toca.dia.dia, AppLanguage.gl, cupo: 2)
            .where((s) => s.peza != null && s.peza!.tipo != 'gramatica'),
        hasLength(2),
      );
      await Pasarela.volverDaTarxeta(tester);

      // Abrir a lección do día dende Hoxe e verificar os 2 pasos de palabra.
      // O proxecto da semana (O-20261217-3) alonga Hoxe: hai que volver subir.
      await tester.scrollUntilVisible(
        find.byKey(const Key('learn_empezar')),
        -300,
        scrollable: find.byType(Scrollable).first,
      );
      await tester.ensureVisible(find.byKey(const Key('learn_empezar')));
      await Pasarela.asentar(tester);
      await tester.tap(find.byKey(const Key('learn_empezar')));
      await Pasarela.asentar(tester);
      // O-20261222-1: EMPEZAR abre a actividade do día: a escena e as palabras
      // dese día, todas (R-3569), sexa cal sexa o cupo.
      final escena = EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_curso_3_4.json')
              .readAsStringSync(),
        ) as Map<String, dynamic>,
      ).da(toca.dia.mesCalendario, toca.dia.semana)!;
      // O-20261228-2: con a guía, as palabras do día van xuntas na lista.
      final doDia = {
        for (final w in escena.palabrasDelDia(toca.dia.dia)) w.en,
      };
      final vistas = <String>{};
      for (var i = 0; i < 6 && vistas.length < doDia.length; i++) {
        await tester.tap(find.byKey(const Key('leccion_continuar')));
        await Pasarela.asentar(tester);
        final lista = find
            .descendant(
              of: find.byKey(const Key('leccion_paso')),
              matching: find.byType(Scrollable),
            )
            .first;
        for (final en in doDia) {
          if (find.byKey(const Key('guia_tres')).evaluate().isNotEmpty) break;
          final fila = find.byKey(ValueKey('guia_fila_$en'));
          if (fila.evaluate().isEmpty && i > 0) {
            try {
              await tester.scrollUntilVisible(fila, 200, scrollable: lista);
            } on StateError {
              // Esta pantalla non a ten.
            }
          }
          if (fila.evaluate().isNotEmpty) vistas.add(en);
        }
      }
      expect(vistas, doDia);
      await tester.tap(find.byKey(const Key('leccion_pechar')));
      await Pasarela.asentar(tester);

      // 2) Cambiar ao neno con cupo = 5 na mesma semana e curso.
      await store.escoller('c2');
      await abrir(tester, store);
      // O-20261221-3: la lección de la semana, en su tarjeta de Hoy.
      await Pasarela.abrirTarxeta(tester, 'leccion');
      await tester.scrollUntilVisible(
        find.byKey(const Key('leccion_novas')),
        300,
        scrollable: find.byType(Scrollable).last,
      );
      final chip5 = find.descendant(
        of: find.byKey(const Key('leccion_novas')),
        matching: find.byType(BotonEscuchar),
      );
      expect(chip5, findsNWidgets(5));
      expect(
        pasosDoDia(lec, toca.dia.dia, AppLanguage.gl, cupo: 5)
            .where((s) => s.peza != null && s.peza!.tipo != 'gramatica'),
        hasLength(5),
      );
    },
  );

  // O-20261201-6 (F-20261201-2): con más de 6 palabras vencidas, la ruta de
  // Lúa se ve y la lección de ese día se abre sin palabras nuevas, solo con
  // el repaso (la regla de P11).
  group('O-20261201-6 · a ruta de Lúa sempre á vista', () {
    for (final (curso, idade) in const [
      ('curso_0_2', 1),
      ('curso_2_3', 2),
      ('curso_3_4', 3),
      ('curso_4_5', 4),
      ('curso_5_6', 5),
    ]) {
      testWidgets(
          'con máis de 6 vencidas: ruta á vista e día só de repaso · $curso',
          (tester) async {
        final agora = DateTime(2026, 11, 16);
        final store = CriancasStore.enMemoria([
          Crianza(id: 'c2', nome: 'Antón', idade: idade, curso: curso),
        ]);
        // Siete palabras de una semana anterior del curso, no de esta.
        final l = (await tester.runAsync(Leccions.cargar))!;
        final toca = DiaQueToca.para(agora: agora);
        final (_, lec) = l.da(curso, toca.dia.mesCalendario, toca.dia.semana)!;
        final estaSemana = {for (final x in lec.novas) x.en.toLowerCase()};
        final vencidas = [
          for (final x in {
            for (var w = 1; w < 5; w++) ...l.da(curso, 9, w)!.$2.novas,
          })
            if (!estaSemana.contains(x.en.toLowerCase())) x.en,
        ].take(7).toList();
        expect(vencidas, hasLength(7));
        await store.sembrarRepaso(
          'c2',
          vencidas,
          agora: agora,
          vencidasHoxe: true,
        );
        tester.view.physicalSize = const Size(412, 915);
        tester.view.devicePixelRatio = 1.0;
        addTearDown(tester.view.reset);
        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: PortalFamiliasScreen(
              repository: p.contenido,
              audioService: p.audio,
              currentLanguage: AppLanguage.gl,
              onToggleLanguage: () {},
              premios: p.premios,
              calendario: p.store,
              criancas: store,
              agora: agora,
            ),
          ),
        );
        await tester.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 50)),
        );
        await Pasarela.asentar(tester);

        expect(find.byKey(const Key('learn_banner')), findsOneWidget);
        // O-20261221-3: las que vuelven, en su tarjeta de Hoy.
        await Pasarela.abrirTarxeta(tester, 'volven');
        expect(find.byKey(const Key('volven_hoxe_sen_novas')), findsOneWidget);
        await Pasarela.volverDaTarxeta(tester);
        tester
            .state<ScrollableState>(find.byType(Scrollable).first)
            .position
            .jumpTo(0);
        await tester.pumpAndSettle();
        // El 16/11/2026 es lunes: el nodo de hoy es el primero.
        final nodo = find.byKey(const ValueKey('learn_nodo_0'));
        expect(nodo, findsOneWidget);

        await tester.ensureVisible(nodo);
        await tester.pumpAndSettle();
        await tester.tap(nodo);
        await Pasarela.asentar(tester);
        final pantalla = tester
            .widget<LeccionDuolingoScreen>(find.byType(LeccionDuolingoScreen));
        final daLeccion = {
          for (final w in pantalla.palabrasDaSemana) w.trim().toLowerCase(),
        };
        expect(daLeccion, {for (final w in vencidas) w.toLowerCase()});
        // F-20261225-5: se enseñan de verdad, una por pantalla con su lámina, y
        // ningún paso pide las palabras nuevas de la semana.
        final ensina = {
          for (final x in pantalla.pasos) ...[
            if (x.peza case final z? when z.lamina != null) z.en.toLowerCase(),
            // O-20261228-1: en la guía van como protagonistas y en la lista.
            if (x.guia?.palabra case final z? when z.lamina != null)
              z.en.toLowerCase(),
            for (final f in x.lista ?? const <PalabraDaLista>[])
              if (f.peza.lamina != null) f.peza.en.toLowerCase(),
          ],
        };
        expect(ensina, containsAll(daLeccion));
        final texto =
            pantalla.pasos.first.entrada?.que ?? pantalla.pasos.first.texto;
        expect(texto, contains('non entran palabras novas'));
        expect(texto, contains('STEAM'));
        for (final w in lec.novas) {
          expect(texto, isNot(contains('«${w.en}»')));
        }
      });
    }
  });
}
