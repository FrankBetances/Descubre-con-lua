// O-20261221-8 (tarea 9): la sesión diaria con Lúa dura de verdad cinco
// minutos en las cinco edades, en las 40 semanas y de lunes a viernes, con la
// escena del día (R-3569: EscenaSemana.paraElDia).
import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/ability_rating_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/session_countdown_timer.dart';

import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/rutinas/views/micro_capsule_session_screen.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/visual_ability_rating_scale.dart';

void main() {
  late ProgramaTpr programa;
  const cursos = [
    'curso_0_2',
    'curso_2_3',
    'curso_3_4',
    'curso_4_5',
    'curso_5_6',
  ];

  setUpAll(() async {
    programa = await ProgramaTpr.cargar(
      stringLoader: (path) => File(path).readAsString(),
    );
  });

  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync())
      as Map<String, dynamic>);

  test(
      'en las 5 edades, 40 semanas y de luns a venres a sesión coa escena do '
      'día dura entre 240 e 300 s e pregunta polas palabras novas dese día',
      () {
    final fuera = <String>[];
    var sesiones = 0;
    for (final c in cursos) {
      final curso = programa.curso(c)!;
      final plan = TprImportanceRepetitionEngine.buildDailySession(
        curso: curso,
        profile: const ChildRepetitionProfile(),
      );
      final words = [for (final e in plan.allEntries) e.word.toWordItem()];
      final escenas = escenasDe(c);
      for (final e in escenas.escenas) {
        for (var dia = 1; dia <= 5; dia++) {
          final hoxe = e.paraElDia(dia);
          final pasos = DailySessionBuilder.build(
            cursoId: c,
            activeDailyWords: words,
            cursoTpr: curso,
            homePlan: plan,
            escena: hoxe,
            escenasPrevias: escenas.anterioresA(e),
          );
          sesiones++;
          final s = pasos.fold<int>(0, (a, p) => a + p.minSeconds);
          if (s < DailySessionTimings.minSessionSeconds ||
              s > DailySessionTimings.maxSessionSeconds) {
            fuera.add('$c ${e.id} día $dia: ${s}s');
          }
          // As preguntas novas do día saen na sesión dese día.
          final deHoxe = [
            for (final d in e.dias)
              if (d.dia == dia) ...d.cadena,
          ];
          final preguntadas = {
            for (final p in pasos)
              if (p.kind == DailySessionStepKind.sceneQuestion && !p.isReview)
                p.pregunta!.en,
          };
          for (final q in deHoxe.take(EscenaSemana.maxCadenaSesion)) {
            if (!preguntadas.contains(q.en)) {
              fuera.add('$c ${e.id} día $dia: falta «${q.en}»');
            }
          }
        }
      }
    }
    expect(sesiones, 5 * 40 * 5);
    expect(fuera, isEmpty, reason: fuera.take(20).join('\n'));
  });

  testWidgets(
      'Inicio, En casa, Hoy, sesión con Lúa: o luns, coa escena do día, '
      'tocando cada paso, dura entre 240 e 300 s reais nas 5 edades',
      (tester) async {
    tester.view.physicalSize = const Size(430, 932);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    final lunes = DateTime(2026, 11, 2);
    for (final c in cursos) {
      final curso = programa.curso(c)!;
      final plan = TprImportanceRepetitionEngine.buildDailySession(
        curso: curso,
        profile: const ChildRepetitionProfile(),
      );
      final words = [for (final e in plan.allEntries) e.word.toWordItem()];
      final escenas = escenasDe(c);
      final escena = escenas.da(11, 1)!;
      final pasos = DailySessionBuilder.build(
        cursoId: c,
        activeDailyWords: words,
        cursoTpr: curso,
        homePlan: plan,
        escena: escena.paraElDia(lunes.weekday),
        escenasPrevias: escenas.anterioresA(escena),
      );
      final audio = MockOfflineAudioService();
      final store = AbilityRatingStore.enMemoria();
      final ctrl = SessionCountdownController(
        initialDuration: const Duration(seconds: 300),
        autoStart: true,
      );
      await tester.pumpWidget(MaterialApp(
        theme: AppTheme.temaFamilias,
        home: MicroCapsuleSessionScreen(
          key: ValueKey('sesion_$c'),
          type: MicroCapsuleType.activeTpr,
          cursoId: c,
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
      ));
      await tester.pump();
      final next = find.byKey(const Key('session_step_next'));
      for (final paso in pasos) {
        for (var s = 0; s < paso.minSeconds; s++) {
          await tester.pump(const Duration(seconds: 1));
        }
        if (paso.kind == DailySessionStepKind.sceneQuestion &&
            paso.pregunta!.esToca) {
          final f =
              find.byKey(Key('escena_opcion_${paso.pregunta!.respuesta}'));
          await tester.ensureVisible(f);
          await tester.tap(f);
          await tester.pump();
        } else if (paso.tocaImaxe && paso.word != null) {
          final f = find.byKey(Key('session_choice_${paso.word!.id}'));
          await tester.ensureVisible(f);
          await tester.tap(f);
          await tester.pump();
        }
        await tester.ensureVisible(next);
        await tester.tap(next);
        await tester.pump();
      }
      expect(find.byType(VisualAbilityRatingScale), findsOneWidget, reason: c);
      final usados = 300 - ctrl.remainingSeconds;
      expect(usados, inInclusiveRange(240, 300), reason: '$c: ${usados}s');
      ctrl.dispose();
      store.dispose();
      audio.dispose();
    }
  });

  // O-20261221-8, Frank: «Se van eliminando cuando los padres lo consideren
  // si no se amplia la sesion».
  ({HomeDailySessionPlan plan, ChildRepetitionProfile profile}) ampliada(
      CursoTpr curso) {
    final elegidas = <String>{
      for (final m in curso.meses)
        if (const [9, 10, 11, 12].contains(m.mesCalendario))
          for (final s in m.semanas)
            for (final w in s.palabras)
              if (w.esPrioritaria) ChildRepetitionProfile.clave(w.en),
    };
    var profile = ChildRepetitionProfile(elegidas: elegidas);
    for (var n = 1; n <= 200; n++) {
      final plan = TprImportanceRepetitionEngine.buildDailySession(
          curso: curso, profile: profile, sessionIndex: n);
      if (plan.isExtended) return (plan: plan, profile: profile);
      profile = TprImportanceRepetitionEngine.applySession(
          plan: plan, profile: profile);
    }
    throw StateError('${curso.id}: ninguna sesión ampliada');
  }

  test(
      'as dominadas que non caben amplían a sesión ata 2 minutos, e ao '
      'dicir que non se repiten a familia sácaas do repaso', () {
    final curso = programa.curso('curso_2_3')!;
    final r = ampliada(curso);
    final ext = [
      for (final e in r.plan.allEntries)
        if (e.isExtension) e,
    ];
    expect(ext, isNotEmpty);
    for (final e in ext) {
      expect(e.isMaintenance, isTrue);
      expect(r.profile.progressFor(e.word.id).masteryStage,
          WordMasteryStage.mastered);
    }
    expect(r.plan.fitsInFiveMinutes, isTrue);
    expect(r.plan.extensionSeconds,
        lessThanOrEqualTo(TprImportanceRepetitionEngine.maxExtensionSeconds));
    var senRepetir = r.profile;
    for (final e in ext) {
      senRepetir = senRepetir.conEleccion(e.word.en, EleccionPalabra.nonRepite);
    }
    final despois = TprImportanceRepetitionEngine.buildDailySession(
        curso: curso, profile: senRepetir, sessionIndex: r.plan.sessionIndex);
    final ids = {for (final e in despois.allEntries) e.word.id};
    for (final e in ext) {
      expect(ids, isNot(contains(e.word.id)), reason: e.word.en);
    }
  });

  testWidgets(
      'Inicio, En casa, Hoy, sesión con Lúa: con dominadas que non caben, o '
      'temporizador pasa a 7 minutos e Lúa dio por que', (tester) async {
    tester.view.physicalSize = const Size(430, 932);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    final curso = programa.curso('curso_2_3')!;
    final plan = ampliada(curso).plan;
    final words = [for (final e in plan.allEntries) e.word.toWordItem()];
    final pasos = DailySessionBuilder.build(
      cursoId: curso.id,
      activeDailyWords: words,
      cursoTpr: curso,
      homePlan: plan,
    );
    expect(pasos.any((p) => p.isExtension), isTrue);
    final audio = MockOfflineAudioService();
    addTearDown(audio.dispose);
    final store = AbilityRatingStore.enMemoria();
    addTearDown(store.dispose);
    final ctrl = SessionCountdownController(
      initialDuration: const Duration(seconds: 300),
      extensionDuration: const Duration(seconds: 120),
      autoStart: true,
    );
    addTearDown(ctrl.dispose);
    await tester.pumpWidget(MaterialApp(
      theme: AppTheme.temaFamilias,
      home: MicroCapsuleSessionScreen(
        type: MicroCapsuleType.activeTpr,
        cursoId: curso.id,
        activeDailyWords: words,
        language: AppLanguage.es,
        audioService: audio,
        abilityStore: store,
        cursoTpr: curso,
        homeSessionPlan: plan,
        timerController: ctrl,
      ),
    ));
    await tester.pump();
    expect(ctrl.remainingSeconds, greaterThan(300));
    expect(ctrl.remainingSeconds, lessThanOrEqualTo(420));
    expect(find.byKey(const Key('sesion_ampliada')), findsOneWidget);
    expect(find.textContaining('palabras guardadas'), findsOneWidget);
    final total = pasos.fold<int>(0, (a, p) => a + p.minSeconds);
    expect(total, lessThanOrEqualTo(420));
    await tester.pumpWidget(const SizedBox());
    ctrl.pause();
    await tester.pump(const Duration(seconds: 1));
  });
}
