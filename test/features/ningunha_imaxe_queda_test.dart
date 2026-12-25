import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/brand/lamina_vector.dart';
import 'package:descubre_con_lua/core/brand/lua_valeria.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/movimiento.dart';
import 'package:descubre_con_lua/core/widgets/toca_e_celebra.dart';
import 'package:descubre_con_lua/data/models/plan_escoita_model.dart';
import 'package:descubre_con_lua/features/familias/views/xogo_de_hoxe_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:descubre_con_lua/features/familias/widgets/paso_escoita.dart';
import 'package:descubre_con_lua/features/rutinas/views/micro_capsule_session_screen.dart';

import '../helpers/pasarela.dart';

/// O-20261224-1: ninguna imagen de una pregunta se queda sin responder al
/// tocarla: ni las de tocar, ni las de hacer con el cuerpo, ni las del par.
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  const cursos = [
    'curso_0_2',
    'curso_2_3',
    'curso_3_4',
    'curso_4_5',
    'curso_5_6',
  ];
  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );
  bool grabada(String en) =>
      voiceAssetCandidates(estiloIngles(en, paraNeno: true), en, AppLanguage.en)
          .any((r) => File(r).existsSync());

  Finder chave(String k) => find.byKey(Key(k));

  Future<void> asentar(WidgetTester t) async {
    for (var i = 0; i < 4; i++) {
      await t.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 40)));
      await t.pump(const Duration(milliseconds: 120));
    }
  }

  void pantalla(WidgetTester t) {
    t.view.physicalSize = const Size(360, 640);
    t.view.devicePixelRatio = 1.0;
    t.platformDispatcher.textScaleFactorTestValue = 1.5;
    addTearDown(t.view.reset);
    addTearDown(t.platformDispatcher.clearTextScaleFactorTestValue);
    luaQuieta = false;
    addTearDown(() => luaQuieta = true);
  }

  Future<void> pechar(WidgetTester t) async {
    await p.audio.stop();
    await t.pumpWidget(const SizedBox());
    await t.pump(const Duration(seconds: 3));
  }

  /// Toca todas las imágenes si no hay respuesta, y la buena si la hay. Cada
  /// toque se celebra. Devuelve las láminas encontradas.
  Future<List<String>> tocarImaxes(WidgetTester t, TocaECelebra q) async {
    final ids = q.respuesta == null
        ? [for (final o in q.opciones) o.id]
        : [q.respuesta!];
    for (final id in ids) {
      final k = '${q.prefixoClave}_$id';
      await t.ensureVisible(chave(k));
      await t.pump();
      p.audio.reset();
      await t.tap(chave(k));
      await asentar(t);
      expect(chave('${q.prefixoClave}_acerto'), findsOneWidget, reason: k);
      expect(chave('${q.prefixoClave}_animo'), findsNothing, reason: k);
      expect(
        find.descendant(
            of: find.byWidgetPredicate(
                (w) => w is TocaECelebra && w.preguntaId == q.preguntaId),
            matching: find.byType(Confeti)),
        findsOneWidget,
        reason: k,
      );
      expect(p.audio.currentAssetPath, isNotNull, reason: k);
      await p.audio.stop();
    }
    expect(t.takeException(), isNull);
    return [
      for (final id in ids) q.opciones.firstWhere((o) => o.id == id).lamina!,
    ];
  }

  test('200 escenas y sus días: ninguna pregunta deja láminas sin tocar', () {
    var escenas = 0, corpo = 0;
    final mal = <String>{};
    for (final c in cursos) {
      for (final e in escenasDe(c).escenas) {
        escenas++;
        for (final lang in [AppLanguage.gl, AppLanguage.es]) {
          for (final dia in [null, 1, 2, 3, 4, 5]) {
            for (final s in pasosDaEscena(e, lang, dia: dia)) {
              if (s.peza?.tipo != 'frase' || s.dialogo != null) continue;
              if (s.laminas.isEmpty) continue;
              final toca = s.toca;
              final tocables = [for (final o in toca?.opcions ?? []) o.lamina];
              if (tocables.join('|') !=
                  [for (final l in s.laminas) l.clave].join('|')) {
                mal.add('${e.id} $dia ${s.peza!.en}: $tocables');
                continue;
              }
              if (toca!.respuesta != null) continue;
              corpo++;
              for (final o in toca.opcions) {
                if (!grabada(o.en)) mal.add('${e.id} sin voz: ${o.en}');
              }
            }
          }
        }
      }
    }
    expect(mal, isEmpty, reason: mal.take(20).join('\n'));
    expect(escenas, 200);
    expect(corpo, greaterThan(0));
  });

  /// Un paso en la lección, hasta la felicitación.
  Future<void> naLeccion(WidgetTester t, PasoLeccion paso,
      {AppLanguage lang = AppLanguage.es, ThemeData? tema}) async {
    await t.pumpWidget(MaterialApp(
      theme: tema ?? AppTheme.temaFamilias,
      home: LeccionDuolingoScreen(
        pasos: [paso],
        language: lang,
        audioService: p.audio,
        semana: 'x',
        palabrasDaSemana: const [],
      ),
    ));
    await asentar(t);
    final vistas =
        await tocarImaxes(t, t.widget<TocaECelebra>(find.byType(TocaECelebra)));
    await t.tap(chave('leccion_continuar'));
    await asentar(t);
    expect(find.byType(FelicitacionAcertos), findsOneWidget);
    expect({
      for (final l in t.widgetList<LaminaEscena>(find.descendant(
          of: chave('acertos_laminas'), matching: find.byType(LaminaEscena))))
        l.clave,
    }, vistas.toSet());
    expect(t.takeException(), isNull);
  }

  PasoLeccion corpoDe(String c) => [
        for (final e in escenasDe(c).escenas)
          ...pasosDaEscena(e, AppLanguage.es)
      ].firstWhere((s) => s.toca != null && s.toca!.respuesta == null);

  for (final c in cursos) {
    testWidgets('EMPEZAR $c: con el cuerpo, cada imagen tocada celebra',
        (t) async {
      pantalla(t);
      await naLeccion(t, corpoDe(c));
      await pechar(t);
    });
  }

  testWidgets('EMPEZAR 5_6.decembro.s2: «Touch the star»', (t) async {
    pantalla(t);
    final e = escenasDe('curso_5_6')
        .escenas
        .firstWhere((e) => e.id == '5_6.decembro.s2');
    final paso = pasosDaEscena(e, AppLanguage.es)
        .firstWhere((s) => s.peza?.en.endsWith('Touch the star.') ?? false);
    expect(paso.toca!.respuesta, 'star');
    await naLeccion(t, paso);
    await pechar(t);
  });

  for (final c in cursos.skip(1)) {
    for (final semana in [1, 4]) {
      testWidgets('EMPEZAR $c semana $semana: el par celebra', (t) async {
        pantalla(t);
        final plan =
            PlanEscoita.fromRaw(File(PlanEscoita.assetPath).readAsStringSync());
        PasoEscoita? e;
        for (var mes = 1; mes <= 10 && e == null; mes++) {
          e = PasoEscoita.para(
              '$c.${mes.toString().padLeft(2, '0')}.$semana', plan);
          if (e != null &&
              (e.peza.a.lamina == null || e.peza.b.lamina == null)) {
            e = null;
          }
        }
        await naLeccion(
            t,
            PasoLeccion(
                titulo: e!.titulo(AppLanguage.es), texto: '', escoita: e));
        await pechar(t);
      });
    }
  }

  // El botón puede quedar fuera de la vista al cambiar el alto del paso.
  final siguiente =
      find.byKey(const Key('session_step_next'), skipOffstage: false);

  Future<TocaECelebra> ata(
      WidgetTester t, bool Function(TocaECelebra) vale) async {
    for (var i = 0; i < 60; i++) {
      for (final w in t.widgetList<TocaECelebra>(find.byType(TocaECelebra))) {
        if (w.prefixoClave == 'escena_opcion' && vale(w)) return w;
      }
      if (siguiente.evaluate().isEmpty) {
        await t.scrollUntilVisible(chave('session_step_next'), 200,
            scrollable: find
                .descendant(
                    of: chave('micro_capsule_session_list'),
                    matching: find.byType(Scrollable))
                .first);
      }
      for (var s = 0;
          s < 30 && t.widget<FilledButton>(siguiente).onPressed == null;
          s++) {
        await t.pump(const Duration(seconds: 1));
      }
      await t.ensureVisible(siguiente);
      await t.pump();
      await t.tap(chave('session_step_next'));
      await asentar(t);
    }
    fail('sin la pregunta');
  }

  Future<void> naSesion(WidgetTester t, String c, EscenaSemana e,
      bool Function(TocaECelebra) vale) async {
    await t.pumpWidget(MaterialApp(
      theme: AppTheme.temaFamilias,
      home: MicroCapsuleSessionScreen(
        type: MicroCapsuleType.activeTpr,
        cursoId: c,
        activeDailyWords: [
          for (final k in [e.centro, ...e.satelites].take(3))
            e.palabras[k]!.toWordItem(),
        ],
        language: AppLanguage.es,
        audioService: p.audio,
        escena: e,
      ),
    ));
    await asentar(t);
    final q = await ata(t, vale);
    await tocarImaxes(t, q);
  }

  for (final c in cursos) {
    testWidgets('sesión $c: con el cuerpo, cada imagen tocada celebra',
        (t) async {
      pantalla(t);
      final e = escenasDe(c).escenas.firstWhere((e) => e.cadena.any((q) =>
          !q.esToca && q.palabras.any((k) => e.palabras[k]?.lamina != null)));
      await naSesion(t, c, e, (w) => w.respuesta == null);
      await pechar(t);
    });
  }

  testWidgets('sesión 5_6.decembro.s2: «Touch the star»', (t) async {
    pantalla(t);
    final e = escenasDe('curso_5_6')
        .escenas
        .firstWhere((e) => e.id == '5_6.decembro.s2');
    await naSesion(t, 'curso_5_6', e, (w) => w.respuesta == 'star');
    await pechar(t);
  });

  // Las preguntas de Lúa: casa y aula abren la misma lección, cada una con su
  // tema, y el juego de hoy de casa tiene las suyas.
  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    for (final (onde, tema) in [
      ('casa', AppTheme.temaFamilias),
      ('aula', AppTheme.temaDocentes),
    ]) {
      testWidgets('pregunta de Lúa en $onde, ${lang.name}: la imagen celebra',
          (t) async {
        pantalla(t);
        final e = escenasDe('curso_5_6').escenas.firstWhere((e) =>
            e.dialogo.any((d) => d.en.startsWith('Who flies in the rocket')));
        final paso = pasosDaEscena(e, lang).firstWhere((s) =>
            s.dialogo?.en.startsWith('Who flies in the rocket') ?? false);
        expect(paso.toca!.respuesta, isNull);
        await naLeccion(t, paso, lang: lang, tema: tema);
        await pechar(t);
      });
    }

    testWidgets('juego de hoy, ${lang.name}: la imagen de Lúa celebra',
        (t) async {
      pantalla(t);
      final e = escenasDe('curso_5_6').escenas.firstWhere(
          (e) => e.palabras[e.dialogo.first.lamina]?.lamina != null);
      await t.pumpWidget(MaterialApp(
        theme: AppTheme.temaFamilias,
        home: Scaffold(
          body: SingleChildScrollView(
            child: DialogoLuaXogo(
                escena: e, language: lang, audioService: p.audio),
          ),
        ),
      ));
      await asentar(t);
      await tocarImaxes(t, t.widget<TocaECelebra>(find.byType(TocaECelebra)));
      await pechar(t);
    });
  }
}
