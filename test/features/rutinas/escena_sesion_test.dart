import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/ability_rating_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/session_countdown_timer.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/familias/widgets/escena_da_semana_card.dart';
import 'package:descubre_con_lua/features/rutinas/views/micro_capsule_session_screen.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/visual_ability_rating_scale.dart';

/// O-20261216-2 · F-20261216-1: la sesión diaria sigue la escena de la semana.
/// Cada pregunta de la cadena sale en orden, con sus tres láminas cuando el
/// niño tiene que tocar. O-20261224-1: tocar la buena celebra, y sin acertar
/// se sigue igual.
void main() {
  late ProgramaTpr programa;
  late EscenasCurso escenas;
  // Las edades que ya tienen escenas: el test las cubre todas.
  final cursos = [
    for (final c in [
      'curso_0_2',
      'curso_2_3',
      'curso_3_4',
      'curso_4_5',
      'curso_5_6',
    ])
      if (File('assets/content/escenas/escenas_$c.json').existsSync()) c,
  ];
  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );

  setUpAll(() async {
    programa = await ProgramaTpr.cargar(
      stringLoader: (path) => File(path).readAsString(),
    );
    escenas = escenasDe('curso_4_5');
  });

  List<DailySessionStep> pasosDe(
    EscenaSemana escena, {
    String cursoId = 'curso_4_5',
    EscenasCurso? delCurso,
  }) {
    final curso = programa.curso(cursoId)!;
    final plan = TprImportanceRepetitionEngine.buildDailySession(
      curso: curso,
      profile: const ChildRepetitionProfile(),
    );
    return DailySessionBuilder.build(
      cursoId: cursoId,
      activeDailyWords: [for (final e in plan.allEntries) e.word.toWordItem()],
      cursoTpr: curso,
      homePlan: plan,
      escena: escena,
      escenasPrevias: (delCurso ?? escenas).anterioresA(escena),
    );
  }

  test('cada edad con escenas: 40 semanas y la sesión sigue su escena', () {
    expect(cursos, contains('curso_4_5'));
    for (final c in cursos) {
      final escenas = escenasDe(c);
      expect(escenas.escenas, hasLength(40), reason: c);
      for (final escena in escenas.escenas) {
        final pasos = pasosDe(escena, cursoId: c, delCurso: escenas);
        final propias = [
          for (final p in pasos)
            if (p.kind == DailySessionStepKind.sceneQuestion && !p.isReview) p,
        ];
        // La cadena entera, en su orden.
        expect(
          [for (final p in propias) p.pregunta!.en],
          [for (final p in escena.cadena) p.en],
          reason: escena.id,
        );
        expect(propias.length, greaterThanOrEqualTo(6), reason: escena.id);
        // La palabra nueva del día es el centro de la escena.
        final nueva = pasos.firstWhere(
          (p) => p.kind == DailySessionStepKind.newWordAudio,
        );
        expect(
          nueva.word!.id,
          escena.palabras[escena.centro]!.id,
          reason: escena.id,
        );
        // Desde la segunda semana se repasan preguntas de escenas anteriores.
        final repasos = [
          for (final p in pasos)
            if (p.kind == DailySessionStepKind.sceneQuestion && p.isReview) p,
        ];
        if (escena != escenas.escenas.first) {
          expect(repasos, isNotEmpty, reason: escena.id);
          for (final r in repasos) {
            expect(r.escena!.id, isNot(escena.id));
          }
        }
        final total = pasos.fold<int>(0, (s, p) => s + p.minSeconds);
        expect(total, inInclusiveRange(240, 300), reason: escena.id);
      }
    }
  });

  test('las palabras nuevas del día son las de la escena, en todas las semanas',
      () {
    for (final c in cursos) {
      final curso = programa.curso(c)!;
      for (final escena in escenasDe(c).escenas) {
        final foco = [
          for (final k in [escena.centro, ...escena.satelites])
            programa.palabra(escena.palabras[k]!.id)!,
        ];
        final plan = TprImportanceRepetitionEngine.buildDailySession(
          curso: curso,
          profile: const ChildRepetitionProfile(),
          foco: foco,
        );
        expect(
          [for (final e in plan.newWords) e.word.id],
          [for (final w in foco) w.id],
          reason: escena.id,
        );
      }
    }
  });

  test('la escena que toca sale del mes y la semana del curso', () {
    final s = escenas.da(11, 1)!;
    expect(s.centro,
        'mountain'); // O-20261217-7: el centro es la palabra nueva del currículo
    expect(escenas.anterioresA(s).first.id, '4_5.outubro.s4');
    expect(escenas.da(7, 1), isNull);
  });

  testWidgets(
      'tocar cada pregunta de la escena del árbol: la lámina mala anima y deja '
      'seguir, la buena celebra, y aparece la siguiente pregunta',
      (tester) async {
    tester.view.physicalSize = const Size(430, 932);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    // R-3569: el lunes la sesión trabaja la escena con las palabras del lunes.
    final lunes = DateTime(2026, 11, 2);
    final escena = escenas.da(11, 1)!.paraElDia(lunes.weekday);
    final curso = programa.curso('curso_4_5')!;
    final plan = TprImportanceRepetitionEngine.buildDailySession(
      curso: curso,
      profile: const ChildRepetitionProfile(),
    );
    final words = [for (final e in plan.allEntries) e.word.toWordItem()];
    final pasos = pasosDe(escena);
    final audio = MockOfflineAudioService();
    addTearDown(audio.dispose);
    final store = AbilityRatingStore.enMemoria();
    addTearDown(store.dispose);
    final ctrl = SessionCountdownController(
      initialDuration: const Duration(seconds: 300),
      autoStart: true,
    );
    addTearDown(ctrl.dispose);

    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.temaFamilias,
        home: MicroCapsuleSessionScreen(
          type: MicroCapsuleType.activeTpr,
          cursoId: 'curso_4_5',
          activeDailyWords: words,
          language: AppLanguage.es,
          audioService: audio,
          abilityStore: store,
          cursoTpr: curso,
          homeSessionPlan: plan,
          timerController: ctrl,
          now: lunes,
          escena: escena,
          escenasPrevias: escenas.anterioresA(escena),
        ),
      ),
    );
    await tester.pump();

    // El saludo nombra el tema de la escena.
    expect(find.textContaining(escena.tema.es), findsOneWidget);
    expect(find.textContaining(escena.steam!.es), findsOneWidget);

    // Sin mirar si está a la vista: el ánimo de Lúa alarga el paso.
    final next =
        find.byKey(const Key('session_step_next'), skipOffstage: false);
    var preguntasVistas = 0;
    for (var i = 0; i < pasos.length; i++) {
      final paso = pasos[i];
      for (var s = 0; s < paso.minSeconds; s++) {
        await tester.pump(const Duration(seconds: 1));
      }
      if (paso.kind == DailySessionStepKind.sceneQuestion) {
        final p = paso.pregunta!;
        final clave = Key('step_sceneQuestion_${paso.escena!.id}'
            '_p${paso.numeroPregunta}${paso.isReview ? '_repaso' : ''}');
        expect(find.byKey(clave), findsOneWidget, reason: p.en);
        expect(find.text(p.en), findsOneWidget);
        expect(find.text(p.significado.es), findsOneWidget);
        preguntasVistas++;
        if (p.esToca) {
          for (final o in p.opciones) {
            expect(find.byKey(Key('escena_opcion_$o')), findsOneWidget);
          }
          final mala = p.opciones.firstWhere((o) => o != p.respuesta);
          await tester.ensureVisible(find.byKey(Key('escena_opcion_$mala')));
          await tester.tap(find.byKey(Key('escena_opcion_$mala')));
          await tester.pump();
          expect(
            tester.widget<FilledButton>(next).onPressed,
            isNotNull,
            reason: 'sin acertar se sigue igual: ${p.en}',
          );
          expect(find.byKey(const Key('escena_opcion_animo')), findsOneWidget);
          await tester.tap(find.byKey(Key('escena_opcion_${p.respuesta}')));
          await tester.pump();
          expect(find.byKey(const Key('escena_opcion_acerto')), findsOneWidget);
          expect(find.byKey(const Key('escena_opcion_animo')), findsNothing);
        }
      } else if (paso.tocaImaxe && paso.word != null) {
        final f = find.byKey(Key('session_choice_${paso.word!.id}'));
        await tester.ensureVisible(f);
        await tester.tap(f);
        await tester.pump();
      }
      await tester.ensureVisible(next);
      await tester.tap(next);
      await tester.pump();
      if (i + 1 < pasos.length &&
          pasos[i + 1].kind == DailySessionStepKind.sceneQuestion) {
        expect(find.text(pasos[i + 1].pregunta!.en), findsOneWidget);
      }
    }

    expect(preguntasVistas, greaterThanOrEqualTo(escena.cadena.length));
    expect(find.byType(VisualAbilityRatingScale), findsOneWidget);
  });

  for (final lang in [AppLanguage.es, AppLanguage.gl]) {
    testWidgets(
        'Hoy: la escena de la semana abre la lección con su centro, '
        'sus satélites, el STEAM del mes y cómo se conectan (${lang.code})',
        (tester) async {
      tester.view.physicalSize = const Size(430, 2400);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);
      final escena = escenas.da(12, 3)!;
      await tester.pumpWidget(MaterialApp(
        theme: AppTheme.temaFamilias,
        home: Scaffold(
          body: SingleChildScrollView(
            child: EscenaDaSemanaCard(escena: escena, language: lang),
          ),
        ),
      ));
      await tester.pump();
      expect(find.byKey(const Key('hoxe_escena_semana')), findsOneWidget);
      expect(find.text(escena.tema.resolve(lang)), findsOneWidget);
      expect(find.textContaining(escena.steam!.resolve(lang)), findsOneWidget);
      for (final k in [escena.centro, ...escena.satelites]) {
        expect(find.byKey(Key('escena_semana_palabra_$k')), findsOneWidget,
            reason: k);
      }
      expect(tester.takeException(), isNull);
    });
  }
}
