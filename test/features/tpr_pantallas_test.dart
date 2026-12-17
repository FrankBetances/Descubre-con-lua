import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import '../helpers/pasarela.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/calendario_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/loaders/content_asset_loader.dart';
import 'package:descubre_con_lua/data/models/asamblea_primeiro_ciclo_model.dart';
import 'package:descubre_con_lua/data/models/asamblea_segundo_ciclo_model.dart';
import 'package:descubre_con_lua/data/models/progresion_model.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/data/repositories/calendario_repository.dart';
import 'package:descubre_con_lua/data/repositories/content_repository.dart';
import 'package:descubre_con_lua/features/calendario/views/calendario_fogar_screen.dart';
import 'package:descubre_con_lua/features/calendario/views/calendario_screen.dart';
import 'package:descubre_con_lua/features/calendario/widgets/palabras_do_dia.dart';
import 'package:descubre_con_lua/features/docentes/portal_docentes_screen.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/data/models/leccion_model.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/juega/views/asamblea_player_screen.dart';
import 'package:descubre_con_lua/features/premios/premios_repository.dart';

/// Las cinco palabras diarias, en las pantallas donde la docente y la familia
/// las ven. No basta con que «no desborde»: aquí se comprueba QUÉ sale, porque
/// una tarjeta bien dispuesta con las palabras de otro día pasaría todos los
/// tests de escala.
///
/// Las tarjetas nuevas se miden SOLAS, a 360×640 y con texto grande. Los
/// portales enteros se abren aparte, a un tamaño en que lo que ya había en
/// ellos cabe: si no, un desborde anterior a estas tarjetas taparía uno suyo.
///
/// Lo que un widget test NO demuestra: las fuentes reales, la muesca y la barra
/// de gestos, las densidades reales y que el audio suene. Eso, en un aparato.
void main() {
  late ProgramaTpr programa;
  // El curso con el que abren los portales y el calendario: el primero.
  CursoTpr curso0() => programa.curso('curso_0_2')!;
  late CursoTpr curso;
  late CalendarioContenido contenido;
  late ContentRepository repo;
  late CalendarioStore store;
  late Directory dir;

  setUpAll(() async {
    Future<String> ler(String p) => File(p).readAsString();
    programa = await ProgramaTpr.cargar(stringLoader: ler);
    curso = curso0();
    contenido = await CalendarioContenido.cargar(stringLoader: ler);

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
    // Lo que en la app llega por descubrimiento del paquete.
    for (final p in jsons('assets/content/asambleas_primeiro_ciclo')) {
      repo.addAsambleaPrimeiroCiclo(await loader.loadAsambleaPrimeiroCiclo(p));
    }
    for (final p in jsons('assets/content/progresion')) {
      repo.addProgresion(await loader.loadProgresion(p));
    }
    repo.addProgramaTpr(programa);
    // El banco de días se lee aquí, con E/S de verdad: dentro de un
    // `testWidgets` el reloj es falso y una lectura de disco no termina.
    await repo.loadCalendarioDias(cursoId: '');
    // M4.1: la asamblea lee su unidad y el registro antes de abrirse.
    await repo.loadRexistroFrases();
    for (final c in cursoTprDoGrupo.values) {
      for (final mes in const [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]) {
        await repo.loadUnidadeDoMes(c, mes);
      }
    }
  });

  setUp(() async {
    dir = await Directory.systemTemp.createTemp('tpr_pantallas_');
    store = CalendarioStore(overrideDirectory: dir.path);
    await store.cargar();
  });

  tearDown(() async {
    if (await dir.exists()) await dir.delete(recursive: true);
  });

  // Lo que devuelve `takeException()` SE GUARDA y se devuelve. Recoger los
  // errores con un `FlutterError.onError` puesto en `setUp` no sirve:
  // `testWidgets` cambia ese manejador mientras corre el test, la lista salía
  // siempre vacía y un desborde de 150 px pasaba en verde. Se comprobó con un
  // desborde a propósito. El fichero y la línea del desborde los imprime el
  // propio binding en la consola.
  List<String> erroresDe(WidgetTester tester) {
    final fuera = <String>[];
    for (var e = tester.takeException();
        e != null;
        e = tester.takeException()) {
      fuera.add(e.toString().split('\n').first);
    }
    return fuera;
  }

  Future<void> pintar(WidgetTester tester, Widget pantalla,
      {double escala = 1.0, Size tamano = const Size(360, 640)}) async {
    tester.view.physicalSize = tamano;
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

  /// M3.10: en Hoy, las palabras del día van plegadas bajo el núcleo del mes.
  /// Si la tarjeta lleva el pliegue cerrado, se abre antes de mirarlas.
  Future<void> abrirPliegue(WidgetTester tester, Finder dentro) async {
    final abrir = find.descendant(
        of: dentro, matching: find.byKey(const Key('abrir_palabras_do_dia')));
    if (abrir.evaluate().isEmpty) return;
    if (find
        .descendant(of: dentro, matching: find.byType(PalabrasDoDia))
        .evaluate()
        .isNotEmpty) {
      return;
    }
    await tester.ensureVisible(abrir);
    await tester.pumpAndSettle();
    await tester.tap(abrir);
    await tester.pumpAndSettle();
  }

  void compruebaPalabras(Finder dentro, DailyTprPlan plan, AppLanguage lang) {
    // O-20261109-4 (ACOPROS): en Hoy de 0-2, casa y aula, las palabras son
    // las de la semana del proyecto, no el banco diario.
    final proxecto = find.descendant(
        of: dentro,
        matching:
            find.byKey(const Key('palabras_proxecto_0_2'), skipOffstage: false),
        skipOffstage: false);
    if (proxecto.evaluate().isNotEmpty) {
      expect(find.descendant(of: dentro, matching: find.byType(PalabrasDoDia)),
          findsNothing);
      return;
    }
    expect(
      find.descendant(
          of: dentro, matching: find.text(PalabrasDoDia.resumo(plan, lang))),
      findsOneWidget,
    );
    for (final p in plan.newWords) {
      expect(find.descendant(of: dentro, matching: find.text(p.en)),
          findsOneWidget,
          reason: p.en);
    }
  }

  // Los 200 días de cada curso, al ancho que cada pieza tiene en un teléfono de
  // 360: 260 el recuadro del calendario de casa (el más estrecho de los tres;
  // el del aula y el del día en casa tienen 280) y 293 las palabras dentro de
  // las tarjetas de los portales. Anchos medidos en las pantallas reales.
  // Un día con la frase más larga del curso es el que desborda, no el lunes
  // que sale en la captura.
  group('Os 1.000 días dos cinco cursos caben', () {
    for (final cursoId in cursoTprDoGrupo.values) {
      for (final lang in AppLanguage.deInterfaz) {
        for (final escala in [1.0, 1.8]) {
          for (final mesCalendario in [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]) {
            testWidgets(
                '$cursoId, mes $mesCalendario, ${lang.code} a escala $escala',
                (tester) async {
              final curso = programa.curso(cursoId)!;
              final mes = curso.mes(mesCalendario)!;
              await pintar(
                tester,
                Scaffold(
                  body: SingleChildScrollView(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        for (final s in mes.semanas)
                          for (var dia = 1; dia <= 5; dia++) ...[
                            for (final fogar in [false, true])
                              SizedBox(
                                width: 260,
                                child: BloqueInglesDoDia(
                                  rotulo: fogar
                                      ? 'O INGLÉS DESTE DÍA NA CASA'
                                      : 'INGLÉS DO DÍA · 5 PALABRAS NOVAS DE LUNS A XOVES',
                                  plan: s.planDoDia(dia),
                                  modeloDoDia: curso.modelo.dia(dia),
                                  semana: s,
                                  language: lang,
                                  paraFogar: fogar,
                                ),
                              ),
                            for (final fogar in [false, true])
                              SizedBox(
                                width: 293,
                                child: PalabrasDoDia(
                                  plan: s.planDoDia(dia),
                                  modeloDoDia: curso.modelo.dia(dia),
                                  language: lang,
                                  paraFogar: fogar,
                                  detalle: false,
                                ),
                              ),
                          ],
                      ],
                    ),
                  ),
                ),
                escala: escala,
              );
              expect(find.byType(PalabrasDoDia), findsNWidgets(20 * 4));
              expect(erroresDe(tester), isEmpty,
                  reason: 'Algún día de $cursoId, mes $mesCalendario, desborda '
                      'en ${lang.code} a escala $escala.');
            });
          }
        }
      }
    }
  });

  // Un miércoles de la cuarta semana: bloque C, cinco nuevas y diez de repaso.
  final miercoles = DateTime(2026, 9, 23);

  for (final lang in AppLanguage.deInterfaz) {
    for (final escala in [1.0, 1.8]) {
      final etiqueta = '${lang.code} a escala $escala';

      // «Hoxe», la portada de la docente, que sustituye a la tarjeta «Hoxe na
      // aula»: las mismas comprobaciones, ahora sobre la pantalla entera.
      group('«Hoxe» da docente, en $etiqueta', () {
        final gl = lang == AppLanguage.gl;
        final lista = find.byKey(const Key('hoxe_docentes'));
        final palabras = find.byKey(const Key('hoxe_aula_palabras'));

        Widget hoxeDocente(DateTime agora,
                {String cursoId = 'curso_0_2',
                ValueChanged<String>? onCambiarCurso}) =>
            HoxeDocentesScreen(
              repository: repo,
              language: lang,
              onLanguageChanged: (_) {},
              cursoId: cursoId,
              onCambiarCurso: onCambiarCurso ?? (_) {},
              audioService: MockOfflineAudioService(),
              agora: agora,
            );

        Future<void> baixarAsPalabras(WidgetTester tester) async {
          // O-20261101-1: el material del día va plegado al final.
          await Pasarela.abrirMaisParaCasa(tester);
          await tester.dragUntilVisible(palabras, lista, const Offset(0, -150));
          await tester.pumpAndSettle();
        }

        testWidgets('as palabras son as do día da data, e cabe',
            (tester) async {
          await pintar(tester, hoxeDocente(miercoles), escala: escala);
          expect(erroresDe(tester), isEmpty,
              reason: 'Hoxe desborda en $etiqueta.');
          await baixarAsPalabras(tester);
          final plan = curso.planDoDia(9, 4, 3)!;
          final s94 = curso.semana(9, 4)!;
          expect(plan.newWords.length + plan.reviewWords.length,
              lessThanOrEqualTo(s94.palabras.length));
          expect(plan.newWords, isNotEmpty);
          await abrirPliegue(tester, palabras);
          compruebaPalabras(palabras, plan, lang);
          expect(
              find.descendant(
                  of: palabras,
                  matching:
                      find.text(gl ? 'PALABRAS DE HOXE' : 'PALABRAS DE HOY')),
              findsOneWidget);
          expect(erroresDe(tester), isEmpty,
              reason: 'As palabras de hoxe desbordan en $etiqueta.');

          // «Ver as 4.000 palabras» abre a folla cos números contados.
          final ver = find.byKey(const Key('boton_ver_palabras_do_curso'));
          await tester.ensureVisible(ver);
          await tester.pumpAndSettle();
          expect(
              find.descendant(
                  of: ver,
                  matching: find.text(gl
                      ? 'Ver as ${formatarMiles(programa.totalPalabras)} palabras'
                      : 'Ver las ${formatarMiles(programa.totalPalabras)} palabras')),
              findsOneWidget);
          await tester.tap(ver);
          await tester.pumpAndSettle();
          expect(find.byType(ProxeccionDoCurso), findsOneWidget);
          expect(erroresDe(tester), isEmpty);
        });

        testWidgets('en xullo di que é o primeiro día, e ensina ese',
            (tester) async {
          await pintar(tester, hoxeDocente(DateTime(2026, 7, 15)),
              escala: escala);
          expect(
              find.text(gl
                  ? 'Para empezar en setembro'
                  : 'Para empezar en septiembre'),
              findsOneWidget);
          await baixarAsPalabras(tester);
          await abrirPliegue(tester, palabras);
          compruebaPalabras(palabras, curso.planDoDia(9, 1, 1)!, lang);
          expect(erroresDe(tester), isEmpty);
        });

        testWidgets('o venres: ningunha nova e as vinte en reto',
            (tester) async {
          await pintar(tester, hoxeDocente(DateTime(2026, 9, 25)),
              escala: escala);
          await baixarAsPalabras(tester);
          final plan = curso.planDoDia(9, 4, 5)!;
          expect(plan.newWords, isEmpty);
          expect(
              plan.reviewWords, hasLength(curso.semana(9, 4)!.palabras.length));
          await abrirPliegue(tester, palabras);
          compruebaPalabras(palabras, plan, lang);
          // As vinte, por bloques: o reto xógase así (no en 0-2, que trabaja
          // por proyectos: O-20261109-4).
          final cero2 = find
              .byKey(const Key('palabras_proxecto_0_2'), skipOffstage: false)
              .evaluate()
              .isNotEmpty;
          for (final p in cero2 ? const <TprWord>[] : plan.reviewWords) {
            expect(
                find.descendant(
                    of: palabras, matching: find.textContaining(p.en)),
                findsWidgets,
                reason: p.en);
          }
          expect(erroresDe(tester), isEmpty);
        });

        testWidgets('elixir outro grupo trae as palabras DESE curso',
            (tester) async {
          var seleccionado = 'curso_0_2';
          await pintar(
            tester,
            StatefulBuilder(
              builder: (context, setState) => hoxeDocente(
                miercoles,
                cursoId: seleccionado,
                onCambiarCurso: (c) => setState(() => seleccionado = c),
              ),
            ),
            escala: escala,
          );
          for (final id in ['curso_4_5', 'curso_2_3', 'curso_5_6']) {
            // O selector está arriba de todo: vólvese ao principio.
            await tester.drag(lista, const Offset(0, 30000));
            await tester.pumpAndSettle();
            await tester.tap(find.byKey(const ValueKey('selector_idade')));
            await tester.pumpAndSettle();
            final opcion = find.byKey(ValueKey('idade_$id'));
            await tester.ensureVisible(opcion);
            await tester.pumpAndSettle();
            await tester.tap(opcion);
            await tester.pumpAndSettle();
            expect(seleccionado, id);
            await baixarAsPalabras(tester);
            await abrirPliegue(tester, palabras);
            compruebaPalabras(
                palabras, programa.curso(id)!.planDoDia(9, 4, 3)!, lang);
            expect(erroresDe(tester), isEmpty, reason: id);
          }
        });
      });

      testWidgets('A folla das 4.000: os números contados, en $etiqueta',
          (tester) async {
        var pechada = false;
        await pintar(
          tester,
          Scaffold(
            body: ProxeccionDoCurso(
              programa: programa,
              language: lang,
              onPechar: () => pechada = true,
            ),
          ),
          escala: escala,
        );
        final gl = lang == AppLanguage.gl;
        expect(
            find.text(gl
                ? 'PROXECCIÓN LÉXICA · ${formatarMiles(programa.totalPalabras)} PALABRAS DE 0 A 6 ANOS'
                : 'PROYECCIÓN LÉXICA · ${formatarMiles(programa.totalPalabras)} PALABRAS DE 0 A 6 AÑOS'),
            findsOneWidget);
        expect(
            find.textContaining(gl
                ? '${formatarMiles(programa.totalPalabras)} palabras en 5 cursos'
                : '${formatarMiles(programa.totalPalabras)} palabras en 5 cursos'),
            findsOneWidget);
        expect(erroresDe(tester), isEmpty,
            reason: 'A folla das 4.000 desborda en $etiqueta.');

        // Baixando: os cinco cursos, as cinco categorías co seu número, as
        // fontes e pechar.
        final lista = find.byType(Scrollable).first;
        for (final c in programa.cursos) {
          final fila = find.textContaining(
              '${c.etiqueta.resolve(lang)} '
              '${c.totalPalabras} palabras · trimestres '
              '${c.palabrasEnMeses(const [9, 10, 11, 12])} · '
              '${c.palabrasEnMeses(const [1, 2, 3])} · '
              '${c.palabrasEnMeses(const [4, 5, 6])}',
              skipOffstage: false);
          // Sin `skipOffstage`, una fila que asoma justo por debajo del borde
          // no cuenta como encontrada y el arrastre la salta.
          await tester.scrollUntilVisible(fila, 150, scrollable: lista);
          await tester.pumpAndSettle();
          expect(fila, findsOneWidget, reason: c.id);
        }
        for (final n in [
          for (final c in programa.modelo.categorias)
            formatarMiles(programa.porCategoria[c.clave] ?? 0)
        ]) {
          final fila = find.textContaining(RegExp('^$n palabras · [^t]'));
          await tester.scrollUntilVisible(fila, 150, scrollable: lista);
          expect(fila, findsOneWidget, reason: n);
        }
        final fontes = find.byKey(const Key('proxeccion_fontes'));
        await tester.scrollUntilVisible(fontes, 150, scrollable: lista);
        expect(
            tester.widget<Text>(fontes).data,
            gl
                ? contains('non normas deses inventarios')
                : contains('no normas de esos inventarios'));
        final pechar = find.text(gl ? 'Pechar' : 'Cerrar');
        await tester.scrollUntilVisible(pechar, 150, scrollable: lista);
        await tester.tap(pechar);
        expect(pechada, isTrue);
        expect(erroresDe(tester), isEmpty);
      });

      testWidgets(
          'O calendario do aula: as palabras do día que marca a tira, en $etiqueta',
          (tester) async {
        // Outubro, por índice: o calendario abre polo mes de hoxe e o test non
        // pode depender da data en que se corra.
        await pintar(
          tester,
          CalendarioScreen(
            store: store,
            contenido: contenido,
            repository: repo,
            audioService: MockOfflineAudioService(),
            initialLanguage: lang,
            esDocenteInicial: true,
            mesInicialIndex: 1,
          ),
          escala: escala,
        );
        final lista = find
            .descendant(
                of: find.byKey(const Key('paginas_meses')),
                matching: find.byType(Scrollable))
            .first;
        final bloque = find.byKey(const ValueKey('palabras_do_dia_aula_10'));
        await tester.scrollUntilVisible(bloque, 200, scrollable: lista);
        await tester.pumpAndSettle();
        expect(bloque, findsOneWidget);

        // A tira abre polo día de hoxe; as palabras son as dese día.
        final hoxe = ProgresionDoMes.hoxe();
        compruebaPalabras(
            bloque, curso.planDoDia(10, hoxe.semana, hoxe.dia)!, lang);
        expect(erroresDe(tester), isEmpty,
            reason: 'O bloque de palabras desborda en $etiqueta.');

        // E se a docente toca outro día, as palabras cambian con el.
        final outroDia = hoxe.dia == 2 ? 4 : 2;
        final pastilla = find.byKey(ValueKey('cal_dia_$outroDia'));
        await tester.ensureVisible(pastilla);
        await tester.pumpAndSettle();
        await tester.tap(pastilla);
        await tester.pumpAndSettle();
        await tester.scrollUntilVisible(bloque, 200, scrollable: lista);
        await tester.pumpAndSettle();
        compruebaPalabras(
            bloque, curso.planDoDia(10, hoxe.semana, outroDia)!, lang);
        expect(erroresDe(tester), isEmpty);
      });
    }

    testWidgets(
        'O calendario en modo familia: as palabras do día na casa, en ${lang.code}',
        (tester) async {
      // A 520 de ancho e non a 360: a tarxeta do día na casa, que vai xusto
      // enriba deste bloque, xa desbordaba a 360 en `main` antes deste cambio
      // (comprobado cun test sobre `main`). Aquí mírase QUE palabras saen; que
      // o bloque cabe a 360, co ancho que ten nesta pantalla, mídese no grupo
      // «Os 200 días do curso».
      await pintar(
        tester,
        CalendarioScreen(
          store: store,
          contenido: contenido,
          repository: repo,
          audioService: MockOfflineAudioService(),
          initialLanguage: lang,
          esDocenteInicial: false,
          mesInicialIndex: 1,
        ),
        tamano: const Size(520, 2600),
      );
      final lista = find
          .descendant(
              of: find.byKey(const Key('paginas_meses')),
              matching: find.byType(Scrollable))
          .first;
      final bloque = find.byKey(const Key('palabras_do_dia_fogar'));
      await tester.scrollUntilVisible(bloque, 200, scrollable: lista);
      await tester.pumpAndSettle();
      expect(bloque, findsOneWidget);
      final hoxe = ProgresionDoMes.hoxe();
      compruebaPalabras(
          bloque, curso.planDoDia(10, hoxe.semana, hoxe.dia)!, lang);
      // A dinámica de CASA dese día.
      expect(
          find.descendant(
              of: bloque,
              matching: find.text(
                  curso.modelo.dia(hoxe.dia)!.dinamicaFogar.resolve(lang))),
          findsOneWidget);
      expect(erroresDe(tester), isEmpty);
    });

    testWidgets(
        'O calendario da casa (Portal Familias): as palabras do día elixido, en ${lang.code}',
        (tester) async {
      // A 400×2600, como os demais tests desta pantalla: o que se mide aquí é
      // QUE palabras saen, non se caben. O que se engadiu —PalabrasDoDia— xa
      // se mide a 360×640 e con texto grande nas tarxetas de arriba.
      await pintar(
        tester,
        CalendarioFogarScreen(
          repository: repo,
          store: store,
          initialLanguage: lang,
          audioService: MockOfflineAudioService(),
          agora: DateTime(2026, 10, 2),
        ),
        tamano: const Size(400, 2600),
      );
      final bloque = find.byKey(const Key('palabras_do_dia_calendario_fogar'));
      final lista = find.byType(Scrollable).first;
      await tester.scrollUntilVisible(bloque, 200, scrollable: lista);
      await tester.pumpAndSettle();
      expect(bloque, findsOneWidget);
      // O calendario da casa abre no día que toca: o venres 2/10 é outubro,
      // semana 1, día 5. Antes abría sempre en setembro.
      compruebaPalabras(bloque, curso.planDoDia(10, 1, 5)!, lang);
      expect(erroresDe(tester), isEmpty);
    });

    testWidgets(
        'O portal docente: «Comezar a asemblea» abre a asemblea DE HOXE, en ${lang.code}',
        (tester) async {
      await pintar(
        tester,
        PortalDocentesScreen(
          repository: repo,
          premios: PremiosRepository(),
          calendario: store,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
          agora: miercoles,
        ),
        tamano: const Size(400, 900),
      );
      const hoxe = (mesCalendario: 9, semana: 4, dia: 3);
      final lista = find.byKey(const Key('hoxe_docentes'));
      final palabras = find.byKey(const Key('hoxe_aula_palabras'));
      await Pasarela.abrirMaisParaCasa(tester);
      await tester.dragUntilVisible(palabras, lista, const Offset(0, -150));
      await tester.pumpAndSettle();
      await abrirPliegue(tester, palabras);
      compruebaPalabras(palabras,
          curso.planDoDia(hoxe.mesCalendario, hoxe.semana, hoxe.dia)!, lang);

      // «Ver as 4.000 palabras» abre a folla cos números contados.
      final ver = find.byKey(const Key('boton_ver_palabras_do_curso'));
      await tester.ensureVisible(ver);
      await tester.pumpAndSettle();
      await tester.tap(ver);
      await tester.pumpAndSettle();
      expect(find.byType(ProxeccionDoCurso), findsOneWidget);
      expect(erroresDe(tester), isEmpty);
      final folla = find
          .descendant(
              of: find.byType(ProxeccionDoCurso),
              matching: find.byType(Scrollable))
          .first;
      final pechar = find.descendant(
          of: find.byType(ProxeccionDoCurso),
          matching: find.text(lang == AppLanguage.gl ? 'Pechar' : 'Cerrar'));
      await tester.scrollUntilVisible(pechar, 200, scrollable: folla);
      await tester.pumpAndSettle();
      await tester.tap(pechar);
      await tester.pumpAndSettle();
      expect(find.byType(ProxeccionDoCurso), findsNothing);

      // «Comezar a asemblea»: o grupo elíxese arriba e abre a asemblea DESE
      // grupo, ese día. Un curso de cada ciclo: o de 1.º leva material e
      // canción, o de 2.º non.
      for (final (grupo, cursoId) in [
        (TramoPrimeiroCiclo.lactantes0a2.etiquetaCorta, 'curso_0_2'),
        (NivelEducativoSegundoCiclo.infantil4.etiquetaCorta, 'curso_3_4'),
      ]) {
        await tester.drag(lista, const Offset(0, 30000));
        await tester.pumpAndSettle();
        await tester.tap(find.byKey(const ValueKey('selector_idade')));
        await tester.pumpAndSettle();
        await tester.tap(find.byKey(ValueKey('idade_$cursoId')));
        await tester.pumpAndSettle();
        await Pasarela.abrirMaisParaCasa(tester);
        await tester.dragUntilVisible(palabras, lista, const Offset(0, -150));
        await tester.pumpAndSettle();
        await abrirPliegue(tester, palabras);
        compruebaPalabras(
            palabras,
            programa
                .curso(cursoId)!
                .planDoDia(hoxe.mesCalendario, hoxe.semana, hoxe.dia)!,
            lang);
        // P11: la asamblea va en el material complementario, justo encima
        // de las palabras: la lista solo mantiene lo que está cerca de la
        // vista, así que se sube hasta ella.
        final iniciar = find.byKey(const Key('boton_asemblea_de_hoxe'));
        await tester.scrollUntilVisible(iniciar, -200,
            scrollable: find
                .descendant(of: lista, matching: find.byType(Scrollable))
                .first);
        await tester.ensureVisible(iniciar);
        await tester.pumpAndSettle();
        await tester.tap(iniciar);
        await tester.pumpAndSettle();
        expect(erroresDe(tester), isEmpty, reason: cursoId);
        expect(find.byType(AsambleaPlayerScreen), findsOneWidget);
        final player = tester
            .widget<AsambleaPlayerScreen>(find.byType(AsambleaPlayerScreen));
        expect(player.dia?.semana, hoxe.semana, reason: cursoId);
        expect(player.dia?.dia, hoxe.dia, reason: cursoId);
        expect(player.semana?.numero, hoxe.semana, reason: cursoId);
        expect(player.subtitulo, contains(grupo.resolve(lang)),
            reason: cursoId);
        expect(
            player.subtitulo,
            contains('S${hoxe.semana} '
                '${PalabrasDoDia.nomesDosDias[hoxe.dia - 1].resolve(lang)}'),
            reason: cursoId);
        // O reprodutor leva o seu propio botón atrás: vólvese polo Navigator.
        tester.state<NavigatorState>(find.byType(Navigator).first).pop();
        await tester.pumpAndSettle();
        expect(find.byType(AsambleaPlayerScreen), findsNothing);
      }
    });

    testWidgets(
        'O portal das familias leva o inglés de hoxe, co día de hoxe, en ${lang.code}',
        (tester) async {
      await pintar(
        tester,
        PortalFamiliasScreen(
          repository: repo,
          premios: PremiosRepository(),
          calendario: store,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
        ),
        tamano: const Size(400, 2600),
      );
      final tarxeta = find.byKey(const Key('tarxeta_ingles_de_hoxe_fogar'));
      await Pasarela.abrirMaisParaCasa(tester);
      await tester.scrollUntilVisible(tarxeta, 200,
          scrollable: find.byType(Scrollable).first);
      await tester.pumpAndSettle();
      expect(tarxeta, findsOneWidget);
      final hoxe = diaDoCursoParaHoxe().dia;
      await abrirPliegue(tester, tarxeta);
      compruebaPalabras(tarxeta,
          curso.planDoDia(hoxe.mesCalendario, hoxe.semana, hoxe.dia)!, lang);
    });
  }

  // O-20261119-7: Na escola → Hoy, el camino de los cinco días con el banner
  // de la unidad, igual que en casa, y debajo todo lo del aula.
  for (final cursoId in ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6']) {
    for (final lang in AppLanguage.deInterfaz) {
      testWidgets('aula $cursoId: camino con banner, en ${lang.code}',
          (tester) async {
        Leccions.sembrar(
            Leccions.fromRaw(File(Leccions.assetPath).readAsStringSync()));
        await pintar(
            tester,
            HoxeDocentesScreen(
              repository: repo,
              language: lang,
              onLanguageChanged: (_) {},
              cursoId: cursoId,
              onCambiarCurso: (_) {},
              audioService: MockOfflineAudioService(),
              agora: DateTime(2026, 11, 19),
            ),
            tamano: const Size(412, 915));
        expect(find.byKey(const Key('aula_camino')), findsOneWidget);
        expect(find.byKey(const Key('learn_banner')), findsOneWidget);
        for (var i = 0; i < 5; i++) {
          expect(find.byKey(ValueKey('learn_nodo_$i')), findsOneWidget);
        }
        // Lo del aula sigue debajo, sin quitar nada.
        expect(find.byKey(const Key('hoxe_aula_titulo')), findsOneWidget);
        expect(erroresDe(tester), isEmpty);
      });
    }
  }
}
