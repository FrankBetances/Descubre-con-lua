import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/guia_dias_model.dart';
import 'package:descubre_con_lua/data/models/leccion_model.dart';
import 'package:descubre_con_lua/data/models/steam_do_mes_model.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/cuentos/views/cuento_viewer_screen.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:descubre_con_lua/features/familias/widgets/pasos_da_guia.dart';

import '../helpers/pasarela.dart';

/// O-20261228-1: la guía de cada día en casa, de 4 a 5 años.
const cursoProba = 'curso_4_5';

void main() {
  final p = Pasarela();
  late final GuiaDias guia;
  late final SteamDoMes steam;
  late final Leccions leccions;
  late final EscenasCurso escenas;

  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );

  setUpAll(() async {
    await p.cargar();
    guia = GuiaDias.fromRaw(File(GuiaDias.assetPath).readAsStringSync());
    steam = SteamDoMes.fromRaw(File(SteamDoMes.assetPath).readAsStringSync());
    leccions = Leccions.fromRaw(File(Leccions.assetPath).readAsStringSync());
    escenas = escenasDe(cursoProba);
    GuiaDias.sembrar(guia);
    Leccions.sembrar(leccions);
    SteamDoMes.sembrar(steam);
    for (final c in [cursoProba, 'curso_3_4']) {
      EscenasRepositorio.poner(c, escenasDe(c));
    }
  });
  tearDownAll(p.limpar);

  Leccion leccionDe(EscenaSemana e) =>
      leccions.da(cursoProba, e.mes, e.semana)!.$2;

  List<PasoLeccion> daGuia(EscenaSemana e, AppLanguage lang, int dia,
          {String rutina = 'bano', String? nome, bool pasado = false}) =>
      pasosDaGuia(
        guia: guia,
        leccion: leccionDe(e),
        escena: e,
        dia: dia,
        lang: lang,
        steam: steam.para(cursoProba, e.mes),
        rutina: rutina,
        nome: nome,
        conto: 'Conto',
        abrirConto: () {},
        pasado: pasado,
      );

  const linguas = [AppLanguage.gl, AppLanguage.es];

  /// Todo lo que se lee en un paso.
  Iterable<String> textos(PasoLeccion s, AppLanguage lang) sync* {
    yield s.titulo;
    yield s.texto;
    yield* [s.boton, s.rematar, s.dialogoPeche].nonNulls;
    for (final z in [
      s.peza,
      s.guia?.palabra,
      s.guia?.frase,
      ...?s.entrada?.protagonistas,
      ...?s.lista?.map((w) => w.peza),
    ].nonNulls) {
      yield z.significado?.resolve(lang) ?? '';
      yield z.xesto?.resolve(lang) ?? '';
    }
    if (s.entrada case final e?) {
      yield* [e.que, e.para, e.necesitades, e.minutos, e.vosasTres];
      yield* [e.fio, e.aberto].nonNulls;
    }
    if (s.guia case final a?) {
      for (final b in a.blocos) {
        yield b.titulo;
        yield* b.linas;
      }
      for (final d in a.datos) {
        yield d.rotulo;
        yield d.texto;
      }
      yield* [a.momento, a.seguridade, a.aoLado, a.abrirConto, a.senConto]
          .nonNulls;
    }
    if (s.conexion case final c?) yield c.texto;
    for (final w in s.lista ?? const <PalabraDaLista>[]) {
      yield w.conexion?.texto ?? '';
    }
  }

  // Choque con los datos, apuntado en el informe: una frase de la escena 4 de
  // octubre es el juego del eco y dice «repites». No se toca sin Frank.
  final daEscenaConEco =
      RegExp(r'palmada e ti repítela|palmada y tú la repites');

  test('las 40 semanas: entrada, actividad propia distinta y tres bloques', () {
    final prohibido = RegExp(r'rep[ií]t[ae]', caseSensitive: false);
    final feo = RegExp(r'\b(mal|error|fallo)\b|—|\{|\}', caseSensitive: false);
    expect(escenas.escenas, hasLength(40));
    for (final e in escenas.escenas) {
      for (final lang in linguas) {
        final firmas = <String>{};
        for (final dia in GuiaDias.orde) {
          final onde = '${e.id} ${lang.name} día $dia';
          final pasos = daGuia(e, lang, dia);
          expect(pasos.first.entrada, isNotNull, reason: onde);
          expect(pasos.first.entrada!.protagonistas, hasLength(3),
              reason: onde);
          expect(pasos.first.entrada!.necesitades, isNotEmpty, reason: onde);
          final propios = pasos.where((s) => s.guia != null).toList();
          expect(propios, hasLength(dia == 1 || dia == 7 ? 3 : 1),
              reason: onde);
          for (final s in propios) {
            expect(s.guia!.blocos, hasLength(3), reason: onde);
            for (final b in s.guia!.blocos) {
              expect(b.linas.length, inInclusiveRange(1, 3), reason: onde);
            }
          }
          if (dia == 3 || dia == 4) {
            expect(propios.single.guia!.seguridade, isNotNull, reason: onde);
            expect(propios.single.guia!.frase, isNotNull, reason: onde);
          }
          if (dia == 2) {
            expect(propios.single.guia!.momento, isNotEmpty, reason: onde);
          }
          firmas.add(propios.first.guia!.blocos.expand((b) => b.linas).join());
          if (dia == 7) expect(pasos.last.pausa, isTrue, reason: onde);
          for (final s in pasos) {
            for (final t in textos(s, lang)) {
              expect(
                  prohibido.hasMatch(t) && !daEscenaConEco.hasMatch(t), isFalse,
                  reason: '$onde: $t');
              // Los huecos y las palabras feas, en lo que escribe la guía.
              if (s.guia != null || s.entrada != null) {
                expect(feo.hasMatch(t), isFalse, reason: '$onde: $t');
              }
            }
          }
        }
        expect(firmas, hasLength(6), reason: '${e.id} ${lang.name}');
      }
    }
  });

  test('no se pierde ni una palabra, pregunta, paso ni repaso (R-3569)', () {
    for (final e in escenas.escenas) {
      final semana = <String>{};
      for (final lang in linguas) {
        for (var dia = 1; dia <= 5; dia++) {
          final onde = '${e.id} ${lang.name} día $dia';
          final vello = pasosDaEscena(e, lang, leccion: leccionDe(e), dia: dia);
          final novo = daGuia(e, lang, dia);
          final vistas = <String>{
            for (final s in novo) ...[
              if (s.peza case final z? when z.tipo == 'palabra') z.en,
              if (s.guia?.palabra case final z?) z.en,
              for (final w in s.lista ?? const <PalabraDaLista>[]) w.peza.en,
            ],
          };
          expect(
            vistas,
            containsAll(<String>{
              for (final s in vello)
                if (s.peza case final z? when z.tipo == 'palabra') z.en,
              for (final w in e.palabrasDelDia(dia)) w.en,
            }),
            reason: onde,
          );
          semana.addAll(vistas);
          List<String> preguntas(List<PasoLeccion> l) => [
                for (final s in l)
                  if (s.peza case final z? when z.tipo == 'frase') z.en,
              ];
          expect(preguntas(novo), preguntas(vello), reason: onde);
          expect([for (final s in novo) s.dialogo?.en].nonNulls,
              [for (final s in vello) s.dialogo?.en].nonNulls,
              reason: onde);
          expect([
            for (final s in novo)
              for (final w in s.voces) w.en
          ], [
            for (final s in vello)
              for (final w in s.voces) w.en
          ], reason: onde);
        }
      }
      expect(
        semana,
        containsAll(<String>{
          for (var d = 1; d <= 4; d++)
            for (final w in e.palabrasDelDia(d)) w.en,
        }),
        reason: e.id,
      );
    }
  });

  test('ninguna línea deja fuera a las niñas', () {
    final raw = File(GuiaDias.assetPath).readAsStringSync();
    expect(RegExp(r'con él\b|faino con el\b').hasMatch(raw), isFalse);
  });

  test('el día de repaso: las que vuelven, sin nuevas ni preguntas', () {
    final e = escenas.escenas[4];
    final vuelven = leccionDe(escenas.escenas[0]).novas.take(8).toList();
    for (final dia in GuiaDias.orde) {
      final pasos = pasosDaGuia(
        guia: guia,
        leccion: leccionDe(e),
        escena: e,
        dia: dia,
        lang: AppLanguage.es,
        steam: steam.para(cursoProba, e.mes),
        vuelven: vuelven,
      );
      expect(pasos.last.lista!.map((w) => w.peza.en), vuelven.map((z) => z.en));
      expect(pasos.where((s) => s.pausa || s.dialogo != null), isEmpty);
      expect(pasos.first.entrada!.protagonistas.map((z) => z.en),
          vuelven.take(3).map((z) => z.en));
    }
  });

  test('las preguntas de registro salen de las palabras del día', () {
    final e = escenas.escenas.first;
    final tres = leccionDe(e).novas.take(3).map((z) => z.en).toList();
    for (final dia in [1, 5, 7]) {
      expect(daGuia(e, AppLanguage.es, dia).first.rexistro!.map((z) => z.en),
          tres);
    }
    for (final dia in [2, 3, 4]) {
      expect(daGuia(e, AppLanguage.es, dia).first.rexistro!.map((z) => z.en),
          e.palabrasDelDia(dia).take(4).map((w) => w.en));
    }
  });

  test('todo el inglés y su significado que se puede tocar tiene grabación',
      () {
    bool existe(String r) => File(r).existsSync();
    final mudo = <String>{};
    for (final e in escenas.escenas) {
      for (final lang in linguas) {
        void en(String t) {
          if (!voiceAssetCandidates(
                  estiloIngles(t, paraNeno: true), t, AppLanguage.en)
              .any(existe)) {
            mudo.add('${e.id} · en · $t');
          }
        }

        void peza(PezaDaLeccion z) {
          en(z.en);
          if (z.significado case final x?) {
            final base =
                voiceAssetPath(VoiceStyle.tutor, x.resolve(lang), lang);
            if (!existe(base) &&
                !existe(
                    base.replaceFirst('assets/voice/', 'assets/voice_pack/'))) {
              mudo.add('${e.id} · ${lang.name} · ${x.resolve(lang)}');
            }
          }
        }

        for (final rutina in Crianza.rutinasValidas) {
          for (final dia in GuiaDias.orde) {
            for (final s in daGuia(e, lang, dia, rutina: rutina)) {
              [
                s.peza,
                s.guia?.palabra,
                s.guia?.frase,
                ...?s.entrada?.protagonistas,
              ].nonNulls.forEach(peza);
              for (final w in s.lista ?? const <PalabraDaLista>[]) {
                peza(w.peza);
                if (w.conexion case final c?) en(c.con.en);
              }
              if (s.conexion case final c?) en(c.con.en);
              if (s.dialogo case final d?) {
                en(d.en);
                en(d.respuesta);
              }
              for (final w in s.voces) {
                en(w.en);
              }
            }
          }
        }
      }
    }
    // Ya venía muda antes de la guía: en la rutina de vestirse de una semana,
    // lo que hay como significado es un gesto, sin grabación propia.
    mudo.removeWhere((m) => m.contains('Nadar co'));
    expect(mudo, isEmpty,
        reason: '${mudo.length} mudas:\n${mudo.take(30).join('\n')}');
  });

  Future<void> esperar(WidgetTester t) async {
    await t.runAsync(
        () => Future<void>.delayed(const Duration(milliseconds: 250)));
    await Pasarela.asentar(t);
  }

  Future<void> abrirHoxe(WidgetTester t, DateTime agora,
      {String curso = cursoProba,
      AppLanguage lang = AppLanguage.es,
      Size tam = const Size(390, 844),
      double escala = 1.0}) async {
    t.view.physicalSize = tam;
    t.view.devicePixelRatio = 1.0;
    addTearDown(t.view.reset);
    final store = CriancasStore.enMemoria([
      Crianza(
          id: 'c1',
          nome: 'Uxía',
          idade: curso == cursoProba ? 4 : 3,
          curso: curso),
    ]);
    await t.pumpWidget(MaterialApp(
      // Cada llamada, una app nueva: sin esto queda abierta la de antes.
      key: UniqueKey(),
      theme: AppTheme.temaFamilias,
      builder: (c, child) => MediaQuery(
        data: MediaQuery.of(c).copyWith(textScaler: TextScaler.linear(escala)),
        child: child!,
      ),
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
    ));
    for (var i = 0; i < 12; i++) {
      await esperar(t);
      if (find.byKey(const ValueKey('learn_nodo_0')).evaluate().isNotEmpty &&
          find.byKey(const Key('learn_lua')).evaluate().isNotEmpty) {
        break;
      }
    }
    // El cuento de la semana llega por su lado.
    await esperar(t);
    await esperar(t);
  }

  Finder nodo(int i) => find.byKey(ValueKey('learn_nodo_$i'));
  Future<void> tocar(WidgetTester t, Finder f) async {
    await t.ensureVisible(f);
    await Pasarela.asentar(t);
    await t.tap(f);
    await esperar(t);
  }

  Future<void> seguir(WidgetTester t) =>
      tocar(t, find.byKey(const Key('leccion_continuar')));

  // Viernes 9 de octubre de 2026.
  final venres = DateTime(2026, 10, 9, 18);
  final domingo = DateTime(2026, 10, 11, 18);

  testWidgets('cada nodo abre su actividad propia', (t) async {
    const titulos = [
      'Lunes: Conoce',
      'Martes: Úsala en casa',
      'Miércoles: Dila en el experimento',
      'Jueves: Prueba',
      'Viernes: Cuéntala',
      'Domingo: Recuerda',
    ];
    for (var i = 0; i < 6; i++) {
      await abrirHoxe(t, i == 5 ? domingo : venres);
      expect(nodo(5), findsOneWidget);
      await tocar(t, nodo(i));
      expect(find.text(titulos[i]), findsOneWidget, reason: titulos[i]);
      expect(find.text('Empezamos'), findsOneWidget);
      expect(find.byKey(const Key('guia_fio')),
          i == 0 ? findsOneWidget : findsNothing);
      await seguir(t);
      expect(find.byKey(const ValueKey('guia_bloco_1')), findsOneWidget,
          reason: titulos[i]);
      await t.scrollUntilVisible(
        find.byKey(const ValueKey('guia_bloco_3')),
        200,
        scrollable: find
            .descendant(
              of: find.byKey(const Key('leccion_paso')),
              matching: find.byType(Scrollable),
            )
            .first,
      );
    }
  });

  testWidgets('Abrir el cuento abre el visor', (t) async {
    await abrirHoxe(t, venres);
    await tocar(t, nodo(4));
    await seguir(t);
    expect(find.byKey(const Key('guia_conto')), findsOneWidget);
    await tocar(t, find.byKey(const Key('guia_abrir_conto')));
    expect(find.byType(CuentoViewerScreen), findsOneWidget);
  });

  testWidgets('en la pausa: Seguir jugando sigue y Terminar llega al final',
      (t) async {
    for (final rematar in [false, true]) {
      await abrirHoxe(t, venres);
      await tocar(t, nodo(1));
      for (var i = 0; i < 3; i++) {
        await seguir(t);
      }
      expect(find.text('Lo de hoy ya está.'), findsOneWidget);
      expect(find.text('Seguir jugando con Lúa'), findsOneWidget);
      if (rematar) {
        await tocar(t, find.byKey(const Key('leccion_rematar')));
        expect(find.byKey(const Key('leccion_fin')), findsOneWidget);
      } else {
        await seguir(t);
        expect(find.textContaining('Pregunta 1 de'), findsOneWidget);
      }
    }
  });

  testWidgets('la rueda: nada tapa un día, en gl y es, a 360 y 390', (t) async {
    for (final ancho in [360.0, 390.0]) {
      for (final lang in linguas) {
        // De lunes a domingo, para ver «Empezar» bajo cada verbo.
        for (final agora in [
          for (var d = 5; d <= 9; d++) DateTime(2026, 10, d, 18),
          domingo,
        ]) {
          await abrirHoxe(t, agora, lang: lang, tam: Size(ancho, 844));
          final tapan = [
            for (final k in ['learn_lua', 'learn_globo'])
              (k, t.getRect(find.byKey(Key(k)))),
          ];
          for (var i = 0; i < 6; i++) {
            final r = t.getRect(nodo(i));
            expect(r.left, greaterThanOrEqualTo(0));
            expect(r.right, lessThanOrEqualTo(ancho));
            for (final (k, o) in tapan) {
              expect(r.overlaps(o), isFalse,
                  reason: '$k tapa el nodo $i · $ancho · ${lang.name} $agora');
            }
          }
          // «Empezar» no roza el verbo del día anterior, ni al flotar.
          final empezar = find.byKey(const Key('learn_empezar'));
          if (empezar.evaluate().isNotEmpty) {
            final r = t.getRect(empezar);
            for (var i = 0; i < 6; i++) {
              for (final e in find
                  .descendant(of: nodo(i), matching: find.byType(Text))
                  .evaluate()) {
                if ((e.widget as Text).data == 'EMPEZAR') continue;
                final o = t.getRect(find.byElementPredicate((x) => x == e));
                expect(r.inflate(3).overlaps(o), isFalse,
                    reason: 'Empezar roza ${(e.widget as Text).data} · '
                        '$ancho ${lang.name} $agora');
              }
            }
          }
          expect(find.byKey(const Key('learn_dia_pasado')),
              agora.weekday == 1 ? findsNothing : findsOneWidget);
          expect(t.takeException(), isNull);
        }
      }
    }
  });

  testWidgets('a 360 px y letra 1,8 ningún paso de la guía desborda',
      (t) async {
    t.view.physicalSize = const Size(360, 780);
    t.view.devicePixelRatio = 1.0;
    addTearDown(t.view.reset);
    final e = escenas.da(10, 2)!;
    for (final lang in linguas) {
      for (final dia in GuiaDias.orde) {
        final pasos = daGuia(e, lang, dia, nome: 'Uxía', pasado: true)
            .where((s) => s.eDaGuia)
            .toList();
        for (final (i, s) in pasos.indexed) {
          await t.pumpWidget(MaterialApp(
            theme: AppTheme.temaFamilias,
            builder: (c, child) => MediaQuery(
              data: MediaQuery.of(c)
                  .copyWith(textScaler: const TextScaler.linear(1.8)),
              child: child!,
            ),
            home: LeccionDuolingoScreen(
              key: ValueKey('$lang$dia$i'),
              pasos: [s, if (s.pausa) s],
              language: lang,
              audioService: p.audio,
              semana: 'x',
              palabrasDaSemana: const [],
            ),
          ));
          await esperar(t);
          final lista = find
              .descendant(
                of: find.byKey(const Key('leccion_paso')),
                matching: find.byType(Scrollable),
              )
              .first;
          if (s.lista != null) {
            final fila =
                find.byKey(ValueKey('guia_abrir_${s.lista!.first.peza.en}'));
            await t.scrollUntilVisible(fila, 100, scrollable: lista);
            await t.tap(fila);
            await Pasarela.asentar(t);
          }
          for (var n = 0; n < 12; n++) {
            await t.drag(lista, const Offset(0, -300));
            await t.pump(const Duration(milliseconds: 100));
          }
          expect(t.takeException(), isNull,
              reason: '${lang.name} día $dia: ${s.titulo}');
        }
      }
    }
  });

  testWidgets('a 390 x 844 el primer bloque se ve sin bajar', (t) async {
    await abrirHoxe(t, venres);
    await tocar(t, nodo(0));
    await seguir(t);
    final bloco = t.getRect(find.byKey(const ValueKey('guia_bloco_1')));
    final folla = t.getRect(find.byKey(const Key('leccion_paso')));
    expect(bloco.top, lessThan(folla.bottom - 80));
  });

  testWidgets('la caja de Hoy se toca y abre lo de hoy', (t) async {
    await abrirHoxe(t, venres);
    expect(find.byKey(const Key('learn_banner_play')), findsOneWidget);
    await tocar(t, find.byKey(const Key('learn_banner_play')));
    expect(find.text('Viernes: Cuéntala'), findsOneWidget);
  });

  testWidgets('el reloj dura los minutos del día', (t) async {
    for (final (i, min) in [(1, 3), (3, 10)]) {
      await abrirHoxe(t, venres);
      await tocar(t, nodo(i));
      expect(find.textContaining('En juego · $min min'), findsOneWidget);
    }
  });

  testWidgets('el jueves manda el niño, con su nombre en la caja de Hoy',
      (t) async {
    final xoves = DateTime(2026, 10, 8, 18);
    for (final (lang, texto) in [
      (AppLanguage.es, 'El experimento de la semana, y hoy manda Uxía.'),
      (AppLanguage.gl, 'O experimento da semana, e hoxe manda Uxía.'),
    ]) {
      await abrirHoxe(t, xoves, lang: lang);
      expect(find.text(texto), findsOneWidget);
    }
    final e = escenas.da(10, 1)!;
    for (final lang in linguas) {
      final sen = daGuia(e, lang, 4).first.entrada!.que;
      expect(
          sen,
          endsWith(lang == AppLanguage.gl
              ? 'manda o teu neno ou a túa nena.'
              : 'manda tu niño o tu niña.'));
    }
  });

  test('de lunes a domingo, la misma semana y las mismas tres palabras', () {
    (int, int) semana(DateTime d) {
      final t = DiaQueToca.para(agora: d);
      return (t.dia.mesCalendario, t.dia.semana);
    }

    List<String> tres((int, int) s) => [
          for (final z in leccions.da(cursoProba, s.$1, s.$2)!.$2.novas.take(3))
            z.en,
        ];

    final luns = semana(DateTime(2026, 10, 5, 12));
    for (var d = 5; d <= 11; d++) {
      final s = semana(DateTime(2026, 10, d, 12));
      expect(s, luns, reason: '$d de octubre');
      expect(tres(s), tres(luns), reason: '$d de octubre');
    }

    // El curso entero: cada semana natural tiene una sola y salen las 40.
    final saidas = <(int, int)>{};
    for (var l = DateTime(2026, 8, 31, 12);
        l.isBefore(DateTime(2027, 6, 30));
        l = DateTime(l.year, l.month, l.day + 7, 12)) {
      final daSemana = <(int, int)>{
        for (var i = 0; i < 7; i++)
          if (DateTime(l.year, l.month, l.day + i, 12) case final d
              when !DiaQueToca.para(agora: d).prevista &&
                  d.isAfter(DateTime(2026, 9, 1)) &&
                  d.isBefore(DateTime(2027, 7, 1)))
            semana(d),
      };
      // La semana que empieza en agosto y la que acaba en julio cuentan los
      // días de curso con la cuenta de siempre.
      expect(daSemana.length, 1, reason: 'semana del $l');
      saidas.addAll(daSemana);
    }
    expect(saidas, hasLength(40));
    expect(saidas, {
      for (final m in [9, 10, 11, 12, 1, 2, 3, 4, 5, 6])
        for (var s = 1; s <= 4; s++) (m, s),
    });
  });

  test('el fin de semana: en casa la semana que acaba, en el aula la que viene',
      () {
    final sabado = DateTime(2026, 10, 10, 12);
    final casa = DiaQueToca.para(agora: sabado);
    final aula = DiaQueToca.para(agora: sabado, aula: true);
    expect((casa.dia.mesCalendario, casa.dia.semana, casa.dia.dia), (10, 1, 1));
    expect((aula.dia.mesCalendario, aula.dia.semana, aula.dia.dia), (10, 2, 1));
    // Con el lunes en agosto, la primera semana de septiembre.
    final primeiro = DiaQueToca.para(agora: DateTime(2026, 9, 1));
    expect((primeiro.dia.mesCalendario, primeiro.dia.semana), (9, 1));
    // El jueves 1 de octubre sigue en la última de septiembre.
    final xoves = DiaQueToca.para(agora: DateTime(2026, 10, 1));
    expect((xoves.dia.mesCalendario, xoves.dia.semana), (9, 4));
  });

  testWidgets('3 a 4 años sigue como estaba: cinco días y sin guía', (t) async {
    await abrirHoxe(t, venres, curso: 'curso_3_4');
    expect(nodo(4), findsOneWidget);
    expect(nodo(5), findsNothing);
    expect(find.byKey(const Key('learn_banner_hoxe')), findsNothing);
    expect(find.byKey(const Key('learn_dia_pasado')), findsNothing);
    await tocar(t, nodo(1));
    expect(find.text('La escena de la semana'), findsOneWidget);
    expect(find.text('Continuar'), findsOneWidget);
  });
}
