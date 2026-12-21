import 'dart:io';

import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import '../helpers/pasarela.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/audio/widgets/boton_escuchar.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/calendario_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/loaders/content_asset_loader.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/data/repositories/calendario_repository.dart';
import 'package:descubre_con_lua/data/repositories/content_repository.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/features/familias/views/hoxe_familias_screen.dart';
import 'package:descubre_con_lua/features/leccions/widgets/escena_leccion.dart';

/// M3.10 (D1): en Hoy, el núcleo del mes va delante y las cinco del día
/// quedan plegadas debajo. Y el criterio de M3.9: el mismo día, el MISMO
/// núcleo en el calendario y en los dos Hoy.
///
/// Lo que esto no demuestra: las fuentes reales, la escala de texto de un
/// aparato y que el audio suene.
void main() {
  late ContentRepository repo;
  late CalendarioContenido calendario;
  late Directory dir;
  late CalendarioStore store;

  // Un lunes de la semana 3 de octubre: el día que se ve en las capturas.
  final lunes = DateTime(2026, 10, 19);
  const cursos = ['curso_2_3', 'curso_5_6'];

  setUpAll(() async {
    Future<String> ler(String p) => File(p).readAsString();
    final loader = ContentAssetLoader(stringLoader: ler);
    repo = ContentRepository(loader: loader);
    List<String> jsons(String d) => Directory(d)
        .listSync()
        .whereType<File>()
        .map((f) => f.path)
        .where((p) => p.endsWith('.json'))
        .toList()
      ..sort();
    await repo.initialize(
      capsulaPaths: const [],
      asambleaSegundoCicloPaths:
          jsons('assets/content/asambleas_segundo_ciclo'),
    );
    for (final p in jsons('assets/content/asambleas_primeiro_ciclo')) {
      repo.addAsambleaPrimeiroCiclo(await loader.loadAsambleaPrimeiroCiclo(p));
    }
    for (final p in jsons('assets/content/progresion')) {
      repo.addProgresion(await loader.loadProgresion(p));
    }
    repo.addProgramaTpr(await ProgramaTpr.cargar(stringLoader: ler));
    await repo.loadRexistroFrases();
    // Dentro de `testWidgets` el reloj es falso y una lectura de disco no
    // termina: todo lo que las pantallas piden se lee aquí.
    await repo.loadCalendarioDias(cursoId: '');
    for (final c in cursos) {
      await repo.loadUnidadeDoMes(c, 10);
      await repo.loadCuentos(cursoId: c, mesNumero: 2);
    }
    await repo.loadDinamicas();
    await repo.loadSteamUnits();
    // O-20261217-2: de 2 a 6, las palabras de hoy son las de la escena de la
    // semana. En la app se leen al abrir Hoy; aquí, antes, para que el test
    // no dependa de cuándo termina esa lectura.
    for (final c in cursos) {
      EscenasRepositorio.poner(
          c,
          EscenasCurso.fromJson(json.decode(
              await File('assets/content/escenas/escenas_$c.json')
                  .readAsString()) as Map<String, dynamic>));
    }
    calendario = await CalendarioContenido.cargar(stringLoader: ler);
  });

  setUp(() async {
    dir = await Directory.systemTemp.createTemp('hoxe_nucleo_');
    store = CalendarioStore(overrideDirectory: dir.path);
    await store.cargar();
  });

  tearDown(() async {
    if (await dir.exists()) await dir.delete(recursive: true);
  });

  List<String> erroresDe(WidgetTester tester) => [
        for (var e = tester.takeException();
            e != null;
            e = tester.takeException())
          e.toString().split('\n').first,
      ];

  Future<void> pintar(WidgetTester tester, Widget pantalla,
      {double escala = 1.0}) async {
    tester.view.physicalSize = const Size(360, 780);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(MaterialApp(
      theme: AppTheme.lightTheme,
      builder: (context, child) => MediaQuery(
        data: MediaQuery.of(context)
            .copyWith(textScaler: TextScaler.linear(escala)),
        child: child!,
      ),
      home: pantalla,
    ));
    await tester.pumpAndSettle();
  }

  test('o mesmo núcleo no calendario e en Hoxe, o mesmo día', () {
    for (final c in cursos) {
      final doCalendario =
          calendario.trayecto[calendario.indiceNoTrayecto(c, lunes)].unidade!;
      final deHoxe = repo.unidadeDoMesSync(c, lunes.month)!;
      expect(deHoxe.id, doCalendario.id, reason: c);
      // F11 (opción 2 de Frank): o núcleo que pintan os dous é o vocabulario
      // diana do plan curricular para ese curso e mes, o mesmo nos dous.
      expect(repo.nucleoSync(deHoxe).map((p) => p.ref),
          repo.nucleoSync(doCalendario).map((p) => p.ref),
          reason: c);
      expect(repo.nucleoSync(deHoxe).first.ref, startsWith('curriculo.'),
          reason: c);
    }
    expect(repo.unidadeDoMesSync('curso_0_2', 7), isNull,
        reason: 'Xullo non é un mes do curso.');
  });

  // Lo que comprobaba la tarjeta suelta del inglés en casa, que no usaba
  // ninguna pantalla y se retiró: ahora sobre Hoxe de casa de verdad.
  for (final lang in AppLanguage.deInterfaz) {
    Widget casa(DateTime agora) => HoxeFamiliasScreen(
          repository: repo,
          store: store,
          language: lang,
          onLanguageChanged: (_) {},
          cursoId: 'curso_2_3',
          onCambiarCurso: (_) {},
          audioService: MockOfflineAudioService(),
          agora: agora,
        );

    Future<void> abrirPalabras(WidgetTester tester) async {
      // O-20261221-3: las palabras, en su tarjeta de Hoy.
      await Pasarela.abrirTarxeta(tester, 'palabras');
      final tarxeta = find.byKey(const Key('tarxeta_ingles_de_hoxe_fogar'));
      await tester.ensureVisible(tarxeta);
      await tester.pumpAndSettle();
      final abrir = find.descendant(
          of: tarxeta,
          matching: find.byKey(const Key('abrir_palabras_do_dia')));
      // O-20261109-4: en 0-2, las palabras del proyecto, sin pliegue que abrir.
      if (abrir.evaluate().isEmpty) return;
      await tester.ensureVisible(abrir);
      await tester.pumpAndSettle();
      await tester.tap(abrir);
      await tester.pumpAndSettle();
    }

    testWidgets('Hoxe da casa: as do día, coa dinámica da CASA (${lang.code})',
        (tester) async {
      await pintar(tester, casa(lunes));
      await abrirPalabras(tester);
      final tarxeta = find.byKey(const Key('tarxeta_ingles_de_hoxe_fogar'));
      // O-20261217-2: las de hoy, en casa, son las de la escena de la semana.
      escenaVisible(tarxeta, EscenasRepositorio.sync('curso_2_3')!.da(10, 3)!);
      expect(erroresDe(tester), isEmpty);
    });

    testWidgets('Hoxe da casa en agosto: as do primeiro día (${lang.code})',
        (tester) async {
      await tester.runAsync(() => repo.loadUnidadeDoMes('curso_2_3', 9));
      await pintar(tester, casa(DateTime(2026, 8, 3)));
      await abrirPalabras(tester);
      final tarxeta = find.byKey(const Key('tarxeta_ingles_de_hoxe_fogar'));
      escenaVisible(tarxeta, EscenasRepositorio.sync('curso_2_3')!.da(9, 1)!);
      expect(erroresDe(tester), isEmpty);
    });
  }

  for (final lang in AppLanguage.deInterfaz) {
    final gl = lang == AppLanguage.gl;
    for (final escala in [1.0, 1.8]) {
      for (final c in cursos) {
        final etiqueta = '$c, ${lang.code} a escala $escala';

        testWidgets(
            'Hoxe do aula: o núcleo diante e as do día pregadas, '
            '$etiqueta', (tester) async {
          await pintar(
            tester,
            HoxeDocentesScreen(
              repository: repo,
              language: lang,
              onLanguageChanged: (_) {},
              cursoId: c,
              onCambiarCurso: (_) {},
              audioService: MockOfflineAudioService(),
              agora: lunes,
            ),
            escala: escala,
          );
          await comprobar(tester, repo, c, gl,
              lista: find.byKey(const Key('hoxe_docentes')),
              tarxeta: find.byKey(const Key('hoxe_aula_palabras')));
          expect(erroresDe(tester), isEmpty, reason: etiqueta);
        });

        testWidgets(
            'Hoxe da casa: o núcleo diante e as do día pregadas, '
            '$etiqueta', (tester) async {
          await pintar(
            tester,
            HoxeFamiliasScreen(
              repository: repo,
              store: store,
              language: lang,
              onLanguageChanged: (_) {},
              cursoId: c,
              onCambiarCurso: (_) {},
              audioService: MockOfflineAudioService(),
              agora: lunes,
            ),
            escala: escala,
          );
          await comprobar(tester, repo, c, gl,
              lista: find.byKey(const Key('hoxe_familias')),
              tarxeta: find.byKey(const Key('tarxeta_ingles_de_hoxe_fogar')));
          expect(erroresDe(tester), isEmpty, reason: etiqueta);
        });
      }
    }
  }
}

/// Que la tarjeta lleve el núcleo de la unidad, que las cinco del día no se
/// vean hasta abrir el pliegue y que, abierto, estén las cinco.
Future<void> comprobar(
    WidgetTester tester, ContentRepository repo, String curso, bool gl,
    {required Finder lista, required Finder tarxeta}) async {
  final nucleo = repo.nucleoSync(repo.unidadeDoMesSync(curso, 10)!);
  expect(nucleo, isNotEmpty);

  // O-20261221-3: en casa y en el aula, las palabras van en su tarjeta.
  expect(lista, findsOneWidget);
  await Pasarela.abrirTarxeta(tester, 'palabras');
  expect(
      find.byKey(const ValueKey('pantalla_tarxeta_palabras')), findsOneWidget);
  await tester.ensureVisible(tarxeta);
  await tester.pumpAndSettle();
  final enTarxeta = find.descendant(
      of: tarxeta, matching: find.byKey(const Key('nucleo_de_hoxe')));
  expect(enTarxeta, findsOneWidget);
  for (final p in nucleo) {
    expect(find.descendant(of: enTarxeta, matching: find.text(p.en)),
        findsOneWidget,
        reason: p.en);
  }

  // O-20261217-2: de 2 a 6, las palabras de hoy son las de la escena. En
  // casa, a la vista; en el aula, plegadas bajo el núcleo.
  final escena = EscenasRepositorio.sync(curso)!.da(10, 3)!;
  final escenaNaTarxeta =
      find.descendant(of: tarxeta, matching: find.byType(PalabrasEscenaSemana));
  final pliegue = find.descendant(
      of: tarxeta, matching: find.byKey(const Key('abrir_palabras_do_dia')));
  if (pliegue.evaluate().isEmpty) {
    escenaVisible(tarxeta, escena);
    return;
  }
  expect(escenaNaTarxeta, findsNothing, reason: 'As do día van pregadas.');
  expect(
      find.descendant(
          of: tarxeta,
          matching: find.text(gl ? 'PALABRAS DE HOXE' : 'PALABRAS DE HOY')),
      findsOneWidget);
  await tester.ensureVisible(pliegue);
  await tester.pumpAndSettle();
  await tester.tap(pliegue);
  await tester.pumpAndSettle();
  escenaVisible(tarxeta, escena);
}

/// Que la tarjeta enseñe las palabras de la escena de la semana, todas.
void escenaVisible(Finder tarxeta, EscenaSemana escena) {
  final bloque =
      find.descendant(of: tarxeta, matching: find.byType(PalabrasEscenaSemana));
  expect(bloque, findsOneWidget, reason: escena.id);
  // Las del foco de la escena, cada una con su voz.
  final foco = escena.focoConCupo(null);
  expect(foco, isNotEmpty, reason: escena.id);
  for (final p in foco) {
    expect(
        find.descendant(
            of: bloque,
            matching: find.byWidgetPredicate(
                (w) => w is BotonEscuchar && w.texto == p.en)),
        findsWidgets,
        reason: '${escena.id}: ${p.en}');
  }
}
