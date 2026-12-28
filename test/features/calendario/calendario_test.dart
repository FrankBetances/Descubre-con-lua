import 'dart:convert';
import 'dart:io';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/calendario_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/calendario_model.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/data/loaders/content_asset_loader.dart';
import 'package:descubre_con_lua/data/repositories/calendario_repository.dart';
import 'package:descubre_con_lua/data/repositories/content_repository.dart';
import 'package:descubre_con_lua/features/academy/views/guia_atencion_screen.dart';
import 'package:descubre_con_lua/features/calendario/views/calendario_screen.dart';
import 'package:descubre_con_lua/features/calendario/widgets/asemblea_do_dia.dart';
import 'package:descubre_con_lua/features/premios/premios_model.dart';

import '../../helpers/scroll_helpers.dart';

Widget _wrap(Widget child) =>
    MaterialApp(theme: AppTheme.lightTheme, home: child);

/// El contenido real del repositorio, leído del disco.
///
/// Se lee el MISMO fichero que viaja en el paquete, no una copia de prueba: si
/// alguien rompe `meses.json`, estos tests se enteran. Es lo que hacen ya los
/// tests de unidades y cápsulas.
Future<CalendarioContenido> _contenidoDeDisco() => CalendarioContenido.cargar(
      stringLoader: (path) => File(path).readAsString(),
    );

void main() {
  late CalendarioContenido contenido;
  late ContentRepository repositorio;

  setUpAll(() async {
    contenido = await _contenidoDeDisco();
    // El contenido REAL del repositorio, leído del disco: si alguien borra la
    // unidad o le cambia el id, estos tests se enteran.
    repositorio = ContentRepository(
      loader: ContentAssetLoader(
        stringLoader: (path) => File(path).readAsString(),
      ),
    );
    await repositorio.initialize(
      capsulaPaths: const [],
    );
    // El banco y el registro, que resuelven el núcleo de cada unidad del mes.
    await repositorio.loadProgramaTpr();
    await repositorio.loadRexistroFrases();
  });
  // O grupo da asemblea de catro fases que abre unha tarxeta: o do seu curso,
  // ese mes. É o que mira o botón «Comezar a asemblea».
  GrupoDaAsemblea? grupoDaTarxeta(MesCurricular m) {
    for (final g in gruposDaAsembleaDoDia(repositorio, m.mesCalendario)) {
      if (cursoTprDoGrupo[g.clave] == m.cursoId && g.disponible) return g;
    }
    return null;
  }

  group('CalendarioModel & 10 Meses Curriculares de Galicia', () {
    test('contén exactamente 10 meses de setembro a xunho', () {
      expect(contenido.meses.length, 10);
      expect(contenido.meses.first.orden, 1);
      expect(contenido.meses.first.mesCalendario, 9); // Setembro
      expect(contenido.meses.last.orden, 10);
      expect(contenido.meses.last.mesCalendario, 6); // Xuño
    });

    test('todos os meses teñen paridade lingüística e contidos TPR completos',
        () {
      for (final mes in contenido.meses) {
        expect(mes.nombreMes.hasParity, isTrue);
        expect(mes.centroInteres.hasParity, isTrue);
        expect(mes.objetivoPedagogico.hasParity, isTrue);
        expect(mes.actividadAula.hasParity, isTrue);
        expect(mes.actividadHogar.hasParity, isTrue);
        expect(mes.rutinaRecomendadaHogar.hasParity, isTrue);

        expect(mes.ingles.tpr, isNotEmpty);
        expect(mes.ingles.frase, isNotEmpty);
        expect(mes.minutosSugeridos, inInclusiveRange(2, 8));
        // El icono es un token de contenido, nunca un IconData.
        expect(mes.icono, isNotEmpty);
      }
    });

    test('mesActualParaFecha resolve correctamente o mes escolar regular', () {
      final setembro = DateTime(2026, 9, 15);
      expect(contenido.mesParaFecha(setembro).mesCalendario, 9);

      final febreiro = DateTime(2027, 2, 20);
      expect(contenido.mesParaFecha(febreiro).mesCalendario, 2);

      final xunho = DateTime(2027, 6, 10);
      expect(contenido.mesParaFecha(xunho).mesCalendario, 6);
    });

    // Edge case: Vacation months (Xullo e Agosto)
    test(
        'mesActualParaFecha xestiona meses de vacacións (xullo e agosto) con fallback a setembro',
        () {
      final xullo = DateTime(2026, 7, 20);
      final agosto = DateTime(2026, 8, 15);
      final agostoFin = DateTime(2026, 8, 31);

      expect(contenido.mesParaFecha(xullo).mesCalendario, 9);
      expect(contenido.mesParaFecha(xullo).orden, 1);

      expect(contenido.mesParaFecha(agosto).mesCalendario, 9);
      expect(contenido.mesParaFecha(agostoFin).mesCalendario, 9);
    });

    // Edge case: Boundary dates and Leap Year
    test('mesActualParaFecha resolve datas límite de curso e ano bisesto', () {
      final inicioCurso = DateTime(2026, 9, 1);
      expect(contenido.mesParaFecha(inicioCurso).mesCalendario, 9);

      final finCurso = DateTime(2027, 6, 30);
      expect(contenido.mesParaFecha(finCurso).mesCalendario, 6);

      final finAno = DateTime(2026, 12, 31);
      expect(contenido.mesParaFecha(finAno).mesCalendario, 12);

      // O-20261228-2: el viernes 1 de enero es de la semana del lunes 28 de
      // diciembre; enero empieza el lunes 4.
      final anoNovo = DateTime(2027, 1, 1);
      expect(contenido.mesParaFecha(anoNovo).mesCalendario, 12);
      expect(contenido.mesParaFecha(DateTime(2027, 1, 4)).mesCalendario, 1);

      final anoBisesto = DateTime(2028, 2, 29);
      expect(contenido.mesParaFecha(anoBisesto).mesCalendario, 2);
    });

    test('orde curricular e estritamente secuencial de 1 a 10', () {
      for (int i = 0; i < contenido.meses.length; i++) {
        expect(contenido.meses[i].orden, i + 1);
      }
    });
  });

  group('CalendarioStore - Persistencia Soberana e Doble Estimulación', () {
    late Directory tempDir;
    late CalendarioStore store;

    setUp(() async {
      tempDir = await Directory.systemTemp.createTemp('cal_test_');
      store = CalendarioStore(overrideDirectory: tempDir.path);
      await store.cargar();
    });

    tearDown(() async {
      if (await tempDir.exists()) {
        await tempDir.delete(recursive: true);
      }
    });

    test(
        'grafo completo de transición de estados e dobre estimulación reactiva',
        () async {
      final hoxe = DateTime(2026, 10, 15);
      expect(store.estadoParaFecha(hoxe), EstadoEstimulacion.sinRegistro);
      expect(store.totalDobleEstimulacion, 0);

      // Transición: sinRegistro -> soloAula
      final r1 = await store.registrarAula(hoxe);
      expect(r1, isTrue);
      expect(store.estadoParaFecha(hoxe), EstadoEstimulacion.soloAula);
      expect(store.totalSesionesAula, 1);
      expect(store.totalDobleEstimulacion, 0);

      // Transición: soloAula -> dobleEstimulacion
      final r2 = await store.registrarHogar(hoxe);
      expect(r2, isTrue);
      expect(store.estadoParaFecha(hoxe), EstadoEstimulacion.dobleEstimulacion);
      expect(store.totalSesionesHogar, 1);
      expect(store.totalDobleEstimulacion, 1);

      // Transición: toggle fogar desactiva dobre estimulación -> soloAula
      await store.toggleHogar(hoxe);
      expect(store.estadoParaFecha(hoxe), EstadoEstimulacion.soloAula);
      expect(store.totalDobleEstimulacion, 0);
      expect(store.totalSesionesHogar, 0);

      // Transición: toggle fogar reactiva dobre estimulación -> dobleEstimulacion
      await store.toggleHogar(hoxe);
      expect(store.estadoParaFecha(hoxe), EstadoEstimulacion.dobleEstimulacion);
      expect(store.totalDobleEstimulacion, 1);
      expect(store.totalSesionesHogar, 1);
    });

    test('transición inversa: rexistro primeiro en fogar e despois aula',
        () async {
      final data = DateTime(2026, 11, 20);
      expect(store.estadoParaFecha(data), EstadoEstimulacion.sinRegistro);

      // Rexistrar fogar primeiro
      await store.registrarHogar(data);
      expect(store.estadoParaFecha(data), EstadoEstimulacion.soloHogar);
      expect(store.totalDobleEstimulacion, 0);

      // Despois rexistrar aula -> Doble Estimulación
      await store.registrarAula(data);
      expect(store.estadoParaFecha(data), EstadoEstimulacion.dobleEstimulacion);
      expect(store.totalDobleEstimulacion, 1);
    });

    test(
        'idempotencia: chamadas repetidas a registrarAula non duplican contadores',
        () async {
      final data = DateTime(2026, 12, 5);
      expect(await store.registrarAula(data), isTrue); // Nova alta
      expect(await store.registrarAula(data), isFalse); // Xa existía
      expect(await store.registrarAula(data), isFalse); // Xa existía

      expect(store.totalSesionesAula, 1);
    });

    test('persistencia soberana roundtrip con múltiples datas independentes',
        () async {
      final d1 = DateTime(2026, 9, 15);
      final d2 = DateTime(2026, 9, 16);
      final d3 = DateTime(2026, 9, 17);
      final d4 = DateTime(2026, 9, 18);

      // d1: Doble Estimulación
      await store.registrarAula(d1);
      await store.registrarHogar(d1);

      // d2: Só Aula
      await store.registrarAula(d2);

      // d3: Só Fogar
      await store.registrarHogar(d3);

      // d4: Sen rexistro

      // Novo store le exactamente o mesmo estado do ficheiro en disco
      final storePersistido = CalendarioStore(overrideDirectory: tempDir.path);
      await storePersistido.cargar();

      expect(storePersistido.estadoParaFecha(d1),
          EstadoEstimulacion.dobleEstimulacion);
      expect(storePersistido.estadoParaFecha(d2), EstadoEstimulacion.soloAula);
      expect(storePersistido.estadoParaFecha(d3), EstadoEstimulacion.soloHogar);
      expect(
          storePersistido.estadoParaFecha(d4), EstadoEstimulacion.sinRegistro);

      expect(storePersistido.totalDobleEstimulacion, 1);
      expect(storePersistido.totalSesionesAula, 2);
      expect(storePersistido.totalSesionesHogar, 2);
    });

    test('recuperación limpa ante ficheiro JSON corrupto ou baleiro', () async {
      final file = File('${tempDir.path}/calendario_progreso.json');
      await file.writeAsString('{{{CORRUPT_JSON_DATA_INVALID_SYNTAX???');

      final storeCorrupto = CalendarioStore(overrideDirectory: tempDir.path);
      await storeCorrupto.cargar();

      // Debe abrir sen lanzar excepción e inicializar con mapa baleiro
      expect(storeCorrupto.totalDobleEstimulacion, 0);
      expect(storeCorrupto.totalSesionesAula, 0);

      // Pode seguir escribindo e gardando correctamente
      await storeCorrupto.registrarAula(DateTime(2026, 10, 1));
      expect(storeCorrupto.totalSesionesAula, 1);
    });
  });

  group('O traxecto de 0 a 6 anos: cincuenta tarxetas, non dez', () {
    const cursos = [
      'curso_0_2',
      'curso_2_3',
      'curso_3_4',
      'curso_4_5',
      'curso_5_6',
    ];

    test('cinco cursos de dez meses, de setembro a xuño, en orde', () {
      expect(contenido.trayecto, hasLength(50));
      for (final (c, cursoId) in cursos.indexed) {
        final meses = contenido.trayecto.sublist(c * 10, c * 10 + 10);
        expect(meses.map((m) => m.cursoId).toSet(), {cursoId});
        expect(meses.map((m) => m.mesCalendario),
            [9, 10, 11, 12, 1, 2, 3, 4, 5, 6],
            reason: cursoId);
        expect(meses.map((m) => m.mesDoCurso), List.generate(10, (i) => i + 1),
            reason: cursoId);
        expect(contenido.inicioDoCurso(cursoId), c * 10);
        expect(meses.first.etiquetaCurso?.hasParity, isTrue, reason: cursoId);
      }
    });

    // M3.9: cada tarxeta é a unidade do seu mes, e o seu centro é o da
    // asemblea (D4). 0-2 e 2-3 comparten asemblea de 1.º ciclo e por iso o
    // centro: dentro dun curso non se repite ningún.
    test('cada tarxeta é a súa unidade, sen repetir centro no curso', () {
      final centros = <String, Set<String>>{};
      for (final m in contenido.trayecto) {
        final onde = '${m.cursoId} mes ${m.mesCalendario}';
        final u = m.unidade;
        expect(u, isNotNull, reason: onde);
        expect((u!.curso, u.mesCalendario), (m.cursoId, m.mesCalendario),
            reason: onde);
        expect(m.nombreMes.hasParity, isTrue, reason: onde);
        expect(m.centroInteres.gl, u.centroInteres.gl, reason: onde);
        expect(m.centroInteres.es, u.centroInteres.es, reason: onde);
        expect(u.nucleo, isNotEmpty, reason: onde);
        // O tema vello do currículo xa non se pinta.
        expect(m.objetivoPedagogico.hasParity, isFalse, reason: onde);
        expect(m.actividadAula.hasParity, isFalse, reason: onde);
        expect(m.actividadHogar.hasParity, isFalse, reason: onde);
        expect(m.ingles.frase, isEmpty, reason: onde);
        expect(
            centros.putIfAbsent(m.cursoId!, () => {}).add(m.centroInteres.gl),
            isTrue,
            reason: '$onde repite «${m.centroInteres.gl}»');
      }
    });

    test('os minutos de casa son os do curso, que medran coa idade', () {
      expect(
          contenido
              .trayecto[contenido.inicioDoCurso('curso_0_2')].minutosSugeridos,
          3);
      expect(
          contenido
              .trayecto[contenido.inicioDoCurso('curso_5_6')].minutosSugeridos,
          8);
    });

    test('o mes de hoxe búscase dentro do curso pedido', () {
      final outubro = DateTime(2026, 10, 14);
      for (final cursoId in cursos) {
        final m =
            contenido.trayecto[contenido.indiceNoTrayecto(cursoId, outubro)];
        expect((m.cursoId, m.mesCalendario), (cursoId, 10));
      }
    });
  });

  group('O traxecto na pantalla', () {
    late Directory tempDir;
    late CalendarioStore store;

    setUp(() async {
      tempDir = await Directory.systemTemp.createTemp('cal_traxecto_');
      store = CalendarioStore(overrideDirectory: tempDir.path);
      await store.cargar();
    });

    tearDown(() async {
      if (await tempDir.exists()) await tempDir.delete(recursive: true);
    });

    Future<void> abrir(WidgetTester tester,
        {required bool docente, String? curso, int? mes}) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);
      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        repository: repositorio,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: docente,
        cursoInicial: curso,
        mesInicialIndex: mes,
      )));
      await tester.pumpAndSettle();
    }

    MesCurricular mesDe(String curso, int mesDoCurso) =>
        contenido.trayecto[contenido.inicioDoCurso(curso) + mesDoCurso - 1];

    for (final docente in [true, false]) {
      final lado = docente ? 'aula' : 'familia';

      testWidgets('$lado: elixir o curso salta ao MESMO mes dese curso',
          (tester) async {
        await abrir(tester, docente: docente, curso: 'curso_0_2', mes: 1);
        expect(find.text(mesDe('curso_0_2', 2).centroInteres.gl), findsWidgets);

        for (final curso in ['curso_4_5', 'curso_2_3', 'curso_5_6']) {
          final chip = find.byKey(ValueKey('curso_fogar_$curso'));
          await tester.ensureVisible(chip);
          await tester.pumpAndSettle();
          await tester.tap(chip);
          await tester.pumpAndSettle();
          final oct = mesDe(curso, 2);
          expect(oct.mesCalendario, 10);
          expect(find.text(oct.centroInteres.gl), findsWidgets, reason: curso);
          // 2-3 comparte asemblea, e por iso centro, con 0-2 (D4).
          if (oct.centroInteres.gl != mesDe('curso_0_2', 2).centroInteres.gl) {
            expect(
                find.text(mesDe('curso_0_2', 2).centroInteres.gl), findsNothing,
                reason: curso);
          }
          // A pastilla da tarxeta di de que curso é.
          expect(
              find.descendant(
                  of: find.byKey(const Key('tarxeta_mes_curso')),
                  matching: find.text(oct.etiquetaCurso!.gl)),
              findsOneWidget,
              reason: curso);
        }
      });
    }

    testWidgets('deslizando desde xuño de 0-2 chégase a setembro de 2-3',
        (tester) async {
      await abrir(tester, docente: false, curso: 'curso_0_2', mes: 9);
      final xuno = mesDe('curso_0_2', 10);
      expect(xuno.mesCalendario, 6);
      expect(find.text(xuno.centroInteres.gl), findsWidgets);

      await tester.drag(
          find.byKey(const Key('paginas_meses')), const Offset(-500, 0));
      await tester.pumpAndSettle();

      final setembro = mesDe('curso_2_3', 1);
      expect(setembro.mesCalendario, 9);
      expect(find.text(setembro.centroInteres.gl), findsWidgets);
      expect(find.text(xuno.centroInteres.gl), findsNothing);
    });

    testWidgets('as pastillas de mes son as dez do curso aberto, non 50',
        (tester) async {
      await abrir(tester, docente: true, curso: 'curso_3_4', mes: 0);
      // A tira é perezosa: non se constrúen todas á vez. Cóntase o que ten.
      final tira =
          tester.widget<ListView>(find.byKey(const Key('selector_meses')));
      expect(tira.childrenDelegate.estimatedChildCount, 10 + 9,
          reason: 'dez pastillas e nove separadores');
      final primeira = find.descendant(
          of: find
              .descendant(
                  of: find.byKey(const Key('selector_meses')),
                  matching: find.byType(ChoiceChip))
              .first,
          matching: find.byType(Text));
      expect(
          tester.widget<Text>(primeira).data,
          contenido
              .trayecto[contenido.inicioDoCurso('curso_3_4')].nombreMes.gl);
    });
  });

  group('CalendarioScreen UI Widget Tests — 1-Touch Launch & Dual Flow', () {
    late Directory tempDir;
    late CalendarioStore store;

    setUp(() async {
      tempDir = await Directory.systemTemp.createTemp('cal_ui_test_');
      store = CalendarioStore(overrideDirectory: tempDir.path);
      await store.cargar();
    });

    tearDown(() async {
      if (await tempDir.exists()) {
        await tempDir.delete(recursive: true);
      }
    });

    testWidgets('renderiza correctamente a cabeceira e o conmutador dual',
        (tester) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
      )));
      await tester.pumpAndSettle();

      expect(find.text('Calendario'), findsOneWidget);
      expect(find.text('Aula (Docentes)'), findsOneWidget);
      expect(find.text('Fogar (Familias)'), findsOneWidget);
    });

    testWidgets('os dez meses teñen unidade e o de hoxe ábrese',
        (tester) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      // Isto é o que Frank pedía: que o calendario sirva en setembro, non só
      // en xuño. Durante meses houbo UNHA unidade para dez meses. Agora o
      // botón abre a asemblea de catro fases do curso da tarxeta (M4.3), así
      // que as cincuenta tarxetas do traxecto teñen que ter a súa.
      for (final m in contenido.trayecto) {
        expect(grupoDaTarxeta(m), isNotNull,
            reason: '${m.cursoId} ${m.nombreMes.gl} quedou sen asemblea');
      }

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        repository: repositorio,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
      )));
      await tester.pumpAndSettle();

      expect(
          find.byKey(const Key('boton_iniciar_sesion_aula')), findsOneWidget);
      expect(find.byKey(const Key('aviso_mes_en_preparacion')), findsNothing);
    });

    testWidgets('o mes cámbiase deslizando a tarxeta de lado', (tester) async {
      // O que Frank pediu: tarxetas de desprazamento lateral. O que había era
      // unha tira de tarxetas de 160 px metida nunha páxina que medía 2,2
      // pantallas de alto, e o mes non se cambiaba deslizando: cambiábase
      // baixando ata as pastillas. Agora cada mes é unha páxina enteira.
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        repository: repositorio,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
      )));
      await tester.pumpAndSettle();

      // A pantalla abre polo mes que toca hoxe, non sempre por setembro, e
      // no primeiro curso do traxecto.
      final indice = contenido.indiceNoTrayecto('curso_0_2', DateTime.now());
      final aberto = contenido.trayecto[indice];
      final seguinte = contenido.trayecto[indice + 1];
      expect(find.text(aberto.centroInteres.gl), findsWidgets);

      await tester.drag(
          find.byKey(const Key('paginas_meses')), const Offset(-500, 0));
      await tester.pumpAndSettle();

      expect(find.text(seguinte.centroInteres.gl), findsWidgets);
      // E o mes anterior XA NON ESTÁ na árbore. Non é un detalle: cando a
      // páxina veciña se construía había dous botóns «Iniciar asemblea» á vez,
      // un deles doutro mes e tocable polo canto.
      expect(find.text(aberto.centroInteres.gl), findsNothing);
    });

    testWidgets('a pastilla do mes aberto non se queda fóra da tira',
        (tester) async {
      // A tira de pastillas non se move soa. Deslizando ata o quinto mes, a
      // súa pastilla quedaba fóra da pantalla e a fila seguía a ensinar os
      // catro primeiros, ningún deles marcado.
      const ancho = 600.0;
      tester.view.physicalSize = const Size(ancho, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        repository: repositorio,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
      )));
      await tester.pumpAndSettle();

      final inicio = contenido.indiceParaFecha(DateTime.now());
      const saltos = 5;
      for (var i = 0; i < saltos; i++) {
        await tester.drag(
            find.byKey(const Key('paginas_meses')), const Offset(-500, 0));
        await tester.pumpAndSettle();
      }

      final destino =
          contenido.meses[(inicio + saltos) % contenido.meses.length];
      final pastilla = find.descendant(
        of: find.byType(ChoiceChip),
        matching: find.text(destino.nombreMes.gl),
      );
      expect(pastilla, findsOneWidget);

      final caixa = tester.getRect(pastilla);
      expect(caixa.left, greaterThanOrEqualTo(0.0),
          reason: '${destino.nombreMes.gl} quedou fóra pola esquerda');
      expect(caixa.right, lessThanOrEqualTo(ancho),
          reason: '${destino.nombreMes.gl} quedou fóra pola dereita');
    });

    testWidgets('cada mes leva á SÚA asemblea, non todos á mesma',
        (tester) async {
      // O defecto orixinal: `unidades.first` como rede de seguridade facía que
      // os dez meses abrisen a asemblea do Mar de Vigo. Dez asembleas
      // distintas por curso é a proba de que iso xa non pode pasar.
      for (final curso in CalendarioContenido.cursos) {
        final ids = {
          for (final m in contenido.trayecto.where((m) => m.cursoId == curso))
            grupoDaTarxeta(m)?.primeiro?.id ?? grupoDaTarxeta(m)?.segundo?.id,
        };
        expect(ids.length, 10, reason: '$curso comparte asemblea: $ids');
        expect(ids, isNot(contains(null)), reason: curso);
      }
    });

    testWidgets('un mes sen unidade escrita non abre nada, e dío',
        (tester) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      // Hoxe todos os meses teñen asemblea, así que este caso hai que
      // fabricalo cun repositorio baleiro: a rama segue viva e ten que seguir
      // dicindo «en preparación» en vez de caer noutra asemblea calquera.
      final senAsembleas = ContentRepository(
        loader: ContentAssetLoader(
          stringLoader: (path) => File(path).readAsString(),
        ),
      );

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        repository: senAsembleas,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
      )));
      await tester.pumpAndSettle();

      expect(find.byKey(const Key('boton_iniciar_sesion_aula')), findsNothing);
      expect(find.byKey(const Key('aviso_mes_en_preparacion')), findsOneWidget);
    });

    testWidgets('o mes que si ten unidade lanza esa unidade, non outra',
        (tester) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      MesCurricular? sesionRecibida;
      bool? esDocenteRecibido;

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        repository: repositorio,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
        onIniciarSesion: (mes, esDocente) {
          sesionRecibida = mes;
          esDocenteRecibido = esDocente;
        },
      )));
      await tester.pumpAndSettle();

      // O mes que a pantalla abre soa, que é o de hoxe: se lanzase outro, o
      // que a docente ten diante e o que se abre non coincidirían.
      final mesConUnidade = contenido.mesParaFecha(DateTime.now());

      // Xuño é o décimo: a fila de meses é horizontal e ese chip nin sequera
      // está construído ata que se empuxa cara alá.
      await tester.dragUntilVisible(
        find.descendant(
          of: find.byKey(const Key('selector_meses')),
          matching: find.text(mesConUnidade.nombreMes.gl),
        ),
        find.byKey(const Key('selector_meses')),
        const Offset(-220, 0),
      );
      await tester.pumpAndSettle();

      await tester.tap(find.descendant(
        of: find.byKey(const Key('selector_meses')),
        matching: find.text(mesConUnidade.nombreMes.gl),
      ));
      await tester.pumpAndSettle();

      final botonLanzar = find.byKey(const Key('boton_iniciar_sesion_aula'));
      expect(botonLanzar, findsOneWidget);
      await tester.ensureVisible(botonLanzar);
      await tester.pumpAndSettle();
      await tester.tap(botonLanzar);
      await tester.pumpAndSettle();

      expect(esDocenteRecibido, isTrue);
      expect(sesionRecibida?.mesCalendario, mesConUnidade.mesCalendario);
      // A tarxeta é a do primeiro curso do traxecto, que é o que abre a
      // pantalla, e o botón lanza a asemblea dese curso.
      expect(sesionRecibida?.cursoId, 'curso_0_2');
      expect(grupoDaTarxeta(sesionRecibida!), isNotNull);
    });

    testWidgets(
        'o lado da familia ensina a rutina do mes, non un botón que abre outra cousa',
        (tester) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        repository: repositorio,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: false,
      )));
      await tester.pumpAndSettle();

      // Antes había aquí un botón que abría unha cápsula elixida por descarte
      // —sempre a mesma, sen relación co mes—. Agora o que hai é a rutina
      // dese mes, que si existe para os dez.
      expect(find.byKey(const Key('boton_iniciar_sesion_fogar')), findsNothing);

      // O que ten diante é o núcleo DESE mes, o mesmo que ve a docente, coa
      // súa voz e sen o que é do aula.
      final hoxe = contenido
          .trayecto[contenido.indiceNoTrayecto('curso_0_2', DateTime.now())];
      final nucleo = repositorio.nucleoSync(hoxe.unidade!);
      expect(nucleo, hasLength(hoxe.unidade!.nucleo.length));
      await expectAfterScrolling(
        tester,
        find.text(nucleo.first.en),
        matcher: findsWidgets,
      );
      expect(find.text('QUE OBSERVAR'), findsNothing);
    });

    testWidgets(
        'conmutador dual de roles e temporizador sutil actualizan a interface de inmediato',
        (tester) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
      )));
      await tester.pumpAndSettle();

      // En modo Aula: vese o núcleo do mes, o temporizador sutil da asemblea
      // e as instrucións breves. A actividade do currículo vello xa non.
      expect(find.text('O NÚCLEO DO MES'), findsOneWidget);
      expect(find.textContaining('ACTIVIDADE NA AULA'), findsNothing);
      expect(
          find.textContaining('Temporizador sutil: 5-8 min'), findsOneWidget);
      expect(find.textContaining('Instrucións breves para a asemblea:'),
          findsOneWidget);
      expect(find.textContaining('MICRO-RUTINA NO FOGAR'), findsNothing);

      // Conmutar a Fogar (Familias)
      final tabFogar = find.byKey(const Key('tab_rol_familia'));
      expect(tabFogar, findsOneWidget);
      await tester.tap(tabFogar);
      await tester.pumpAndSettle();

      // En modo Fogar: o núcleo, o temporizador sutil de fogar e a ligazón á
      // guía. A micro-rutina do currículo vello contaba outro tema: volve coa
      // casa da unidade (M6).
      expect(find.text('O NÚCLEO DO MES'), findsOneWidget);
      expect(find.textContaining('MICRO-RUTINA NO FOGAR'), findsNothing);
      expect(find.textContaining('ACTIVIDADE NA AULA'), findsNothing);
      // O mes que abre a pantalla: o do trayecto de 0-2, o curso por defecto,
      // e non o mes xenérico do calendario escolar. En setembro os dous
      // coincidían e o test pasaba por casualidade; dende outubro, non.
      final mesDeHoxe = contenido
          .trayecto[contenido.indiceNoTrayecto('curso_0_2', DateTime.now())];
      final esperado = mesDeHoxe.minutosSugeridos == 3
          ? 'Temporizador sutil: 3 min'
          : 'Temporizador sutil: 3-${mesDeHoxe.minutosSugeridos} min';
      expect(find.textContaining(esperado), findsOneWidget);
      expect(find.byKey(const Key('boton_guia_atencion')), findsOneWidget);
      expect(find.text('Ver a guía de inglés na casa'), findsOneWidget);

      // Conmutar de volta a Aula (Docentes)
      final tabAula = find.byKey(const Key('tab_rol_docente'));
      expect(tabAula, findsOneWidget);
      await tester.tap(tabAula);
      await tester.pumpAndSettle();

      expect(find.text('O NÚCLEO DO MES'), findsOneWidget);
      expect(
          find.textContaining('Temporizador sutil: 5-8 min'), findsOneWidget);
    });

    testWidgets(
        'o cartel de hoxe reacciona ao rexistrar, e só fala do lado propio',
        (tester) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        repository: repositorio,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
      )));
      await tester.pumpAndSettle();

      // Nada rexistrado: a conta propia, e NUNCA unha promesa sobre o outro
      // lado. A app non ten rede: este aparato non sabe o que pasou na casa.
      await expectAfterScrolling(
        tester,
        find.textContaining('Asembleas rexistradas: 0'),
      );
      expect(find.textContaining('Dobre Estimulación'), findsNothing);

      final botonAula = find.byKey(const Key('boton_rexistrar_aula'));
      expect(botonAula, findsOneWidget);
      await tester.ensureVisible(botonAula);
      await tester.pumpAndSettle();
      await tester.tap(botonAula);
      await tester.pumpAndSettle();

      // Primeiro o feito: quedou rexistrado.
      expect(store.totalSesionesAula, 1);

      // E o cartel cambia sen saír da pantalla, dicindo o que esta docente ten
      // que facer agora: darlle a nota ás familias.
      await expectAfterScrolling(
        tester,
        find.textContaining('Lembra darlles a nota'),
      );

      // E o lado da familia segue a cero neste aparato: rexistrar no aula non
      // marca ningunha casa.
      expect(store.totalSesionesHogar, 0);
    });

    testWidgets(
        'cambio de chip de mes actualiza o detalle curricular e a sesión recomendada',
        (tester) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
      )));
      await tester.pumpAndSettle();

      // Outubro sale dos veces: en su tarjeta del carrusel y en la pastilla
      // del selector. Se pulsa la primera —la tarjeta— que es lo que hace
      // cualquiera al ver el carrusel; antes el finder cogía las dos y el
      // test moría con «Bad state: Too many elements».
      final tarxetaOutubro = find.text('Outubro').first;
      expect(tarxetaOutubro, findsOneWidget);
      await tester.ensureVisible(tarxetaOutubro);
      await tester.pumpAndSettle();
      await tester.tap(tarxetaOutubro);
      await tester.pumpAndSettle();

      // El centro de interés de octubre DEL CURSO ABIERTO (0-2) aparece en
      // la ficha del mes.
      final outubro =
          contenido.trayecto[contenido.inicioDoCurso('curso_0_2') + 1];
      expect(outubro.mesCalendario, 10);
      await expectAfterScrolling(
        tester,
        find.textContaining(outubro.centroInteres.gl),
        matcher: findsWidgets,
      );
    });

    testWidgets(
        'alternancia de idioma (gl/es) actualiza todos os textos sen fallos',
        (tester) async {
      tester.view.physicalSize = const Size(600, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      await tester.pumpWidget(_wrap(CalendarioScreen(
        store: store,
        contenido: contenido,
        initialLanguage: AppLanguage.gl,
        esDocenteInicial: true,
      )));
      await tester.pumpAndSettle();

      expect(find.text('Calendario'), findsOneWidget);

      // Cambiar idioma a castelán
      final botonEs = find.text('ES');
      if (botonEs.evaluate().isNotEmpty) {
        await tester.tap(botonEs);
        await tester.pumpAndSettle();

        expect(find.text('Calendario'), findsOneWidget);
        expect(find.text('Hogar (Familias)'), findsOneWidget);
        expect(
            find.textContaining('Temporizador sutil: 5-8 min'), findsOneWidget);
      }
    });
  });

  group('GuiaAtencionScreen UI Widget Tests', () {
    testWidgets('mostra os tramos de idade e as tres regras da casa',
        (tester) async {
      await tester.pumpWidget(_wrap(GuiaAtencionScreen(
        initialLanguage: AppLanguage.gl,
        contenido: contenido,
      )));
      await tester.pumpAndSettle();

      expect(find.text('O inglés na casa'), findsOneWidget);
      // Cada tramo sale dos veces cuando está elegido —en su pastilla y en la
      // cabecera de la ficha—, así que se comprueba que está, no cuántas.
      expect(find.text('0 a 6 meses'), findsWidgets);
      expect(find.text('6 a 12 meses'), findsOneWidget);
      expect(find.text('12 a 18 meses'), findsOneWidget);
      expect(find.text('18 a 24 meses'), findsOneWidget);
      expect(find.text('24 a 36 meses'), findsOneWidget);

      // Las tres reglas de la casa, ya sin titularse como neurociencia.
      expect(find.text('1. Unha lingua, unha rutina'), findsOneWidget);
      expect(
          find.text('2. Entender vén moito antes que falar'), findsOneWidget);
      expect(find.text('3. A app é para ti, non para o neno ou a nena'),
          findsOneWidget);

      // Cambiar de tramo a 24-36 meses
      await tester.tap(find.text('24 a 36 meses'));
      await tester.pumpAndSettle();

      // Sugerencia de juego, no un umbral del desarrollo.
      expect(find.text('Xogo suxerido: arredor de 8 min'), findsOneWidget);
    });
  });

  group('Privacidad: lo que el calendario guarda, y nada más', () {
    late Directory tempDir;
    late CalendarioStore store;

    setUp(() async {
      tempDir = await Directory.systemTemp.createTemp('cal_priv_');
      store = CalendarioStore(overrideDirectory: tempDir.path);
      await store.cargar();
    });

    tearDown(() async {
      if (await tempDir.exists()) await tempDir.delete(recursive: true);
    });

    test('el fichero solo tiene fechas sin hora y dos casillas', () async {
      await store.registrarAula(DateTime(2026, 10, 15, 9, 30));
      await store.registrarHogar(DateTime(2026, 10, 15, 20, 45));
      // La lista de práctica de la adulta (P7): ids de la lista cerrada.
      await store.alternarPractica(
          DateTime(2026, 10, 15, 11, 5), 'aula', 'espera');
      await store.alternarPractica(
          DateTime(2026, 10, 15, 21, 40), 'hogar', 'microconto');
      // Lo que no está en la lista cerrada no entra.
      await store.alternarPractica(
          DateTime(2026, 10, 15), 'aula', 'Martiño dixo water');
      await store.alternarPractica(DateTime(2026, 10, 15), 'neno', 'espera');

      final crudo =
          File('${tempDir.path}/calendario_progreso.json').readAsStringSync();

      // Si aparece una clave nueva, este test para el cambio: añadir un campo
      // obliga a actualizar docs/privacy.html y el formulario de Seguridad de
      // los datos de Play Console EN EL MISMO CAMBIO. Lo declarado y lo
      // compilado no pueden decir cosas distintas.
      const permitidas = {'registros', 'aula', 'hogar', 'practica'};
      final fecha = RegExp(r'^\d{4}-\d{2}-\d{2}$');
      final claves = RegExp(r'"([^"]+)"\s*:')
          .allMatches(crudo)
          .map((m) => m.group(1)!)
          .where((k) => !fecha.hasMatch(k))
          .toSet();

      expect(claves.difference(permitidas), isEmpty,
          reason: 'Apareció una clave nueva en calendario_progreso.json.');

      // La hora diría a qué hora trabaja una persona concreta, y para enlazar
      // aula y casa basta con el día.
      expect(crudo, isNot(contains('09:30')));
      expect(crudo, isNot(contains('T20:45')));
      expect(crudo, contains('2026-10-15'));
      expect(crudo, isNot(contains('11:05')));
      expect(crudo, isNot(contains('Martiño')));
      expect(crudo, isNot(contains('neno')));
      expect(RegExp(r'\d{13}').hasMatch(crudo), isFalse);
      // Los valores de la lista son ids de la lista cerrada y nada más.
      final practica = (jsonDecode(crudo) as Map)['practica'] as Map;
      for (final dia in practica.values) {
        for (final ids in (dia as Map).values) {
          expect(ListaDePractica.ids, containsAll(ids as List));
        }
      }
    });

    test('la lista de práctica: se marca, se cierra, se reabre y se ve igual',
        () async {
      final dia = DateTime(2026, 10, 16);
      await store.alternarPractica(dia, 'aula', 'nucleo_obxecto');
      await store.alternarPractica(dia, 'aula', 'microconto');
      await store.alternarPractica(dia, 'aula', 'microconto');
      final outro = CalendarioStore(overrideDirectory: tempDir.path);
      await outro.cargar();
      expect(outro.practicaDoDia(dia, 'aula'), {'nucleo_obxecto'});
      expect(outro.practicaDoDia(dia, 'hogar'), isEmpty);
      // Los ids del contenido son exactamente los de la lista cerrada.
      final contido = jsonDecode(
              File('assets/content/modelo/practica.json').readAsStringSync())
          as Map<String, dynamic>;
      expect({for (final i in contido['items'] as List) i['id']},
          ListaDePractica.ids);
    });

    test('el estado de un mes es lo mejor que se logró en él', () async {
      // La tarjeta del carrusel enseña el estado del MES. Antes preguntaba por
      // el día 15 y un mes con media docena de días trabajados salía como «sen
      // rexistro» si el 15 estaba en blanco.
      expect(store.estadoParaMes(2026, 10), EstadoEstimulacion.sinRegistro);

      await store.registrarAula(DateTime(2026, 10, 3));
      expect(store.estadoParaMes(2026, 10), EstadoEstimulacion.soloAula);

      await store.registrarHogar(DateTime(2026, 10, 20));
      expect(store.estadoParaMes(2026, 10), EstadoEstimulacion.soloAula,
          reason: 'Aula un día y casa otro no es doble estimulación.');

      await store.registrarHogar(DateTime(2026, 10, 3));
      expect(
          store.estadoParaMes(2026, 10), EstadoEstimulacion.dobleEstimulacion);

      // Un mes vecino no se contagia.
      expect(store.estadoParaMes(2026, 11), EstadoEstimulacion.sinRegistro);
      expect(store.estadoParaMes(2025, 10), EstadoEstimulacion.sinRegistro);
    });

    test('dos registros el mismo día son un día, no dos', () async {
      await store.registrarAula(DateTime(2026, 10, 15, 9, 0));
      await store.registrarAula(DateTime(2026, 10, 15, 12, 0));
      expect(store.totalSesionesAula, 1);
    });
  });

  group('Medallas del calendario', () {
    late CatalogoPremios catalogo;

    setUpAll(() async {
      final crudo =
          await File('assets/content/premios/premios.json').readAsString();
      catalogo =
          CatalogoPremios.fromJson(json.decode(crudo) as Map<String, dynamic>);
    });

    test('el catálogo sale del JSON, no de un enum escrito a mano', () {
      expect(catalogo.medallas, isNotEmpty);
      for (final m in catalogo.medallas) {
        expect(m.titulo.hasParity, isTrue);
        expect(m.descripcion.hasParity, isTrue);
        expect(m.valor, greaterThan(0));
      }
    });

    test('cada medalla se gana con lo que el calendario mide de verdad', () {
      // Tres cuentas, y solo tres. Si alguna medalla dependiera de algo que la
      // app no mide —«toda la clase», por ejemplo— no habría forma de
      // calcularla aquí, y este test no compilaría.
      const nada = ContadoresCalendario();
      const mucho = ContadoresCalendario(
        diasAula: 99,
        diasFogar: 99,
        diasDobres: 99,
      );

      for (final m in catalogo.medallas) {
        expect(m.ganadaCon(nada), isFalse,
            reason: '${m.id} se gana sin haber hecho nada.');
        expect(m.ganadaCon(mucho), isTrue,
            reason: '${m.id} no se gana ni con el curso entero hecho.');
      }
    });

    test('el avance se lee de la cuenta que corresponde', () {
      const c = ContadoresCalendario(
        diasAula: 3,
        diasFogar: 7,
        diasDobres: 2,
      );
      for (final m in catalogo.medallas) {
        final esperado = switch (m.criterio) {
          CriterioCalendario.aula => 3,
          CriterioCalendario.fogar => 7,
          CriterioCalendario.dobre => 2,
        };
        expect(m.avanceCon(c), esperado);
      }
    });

    test('cada perfil ve sus medallas, y las de ambos las ven los dos', () {
      final docente = catalogo.medallasDe(Perfil.docente);
      final familia = catalogo.medallasDe(Perfil.familia);
      expect(docente, isNotEmpty);
      expect(familia, isNotEmpty);
      for (final m in catalogo.medallas.where((m) => m.perfil == null)) {
        expect(docente, contains(m));
        expect(familia, contains(m));
      }
    });
  });
}
