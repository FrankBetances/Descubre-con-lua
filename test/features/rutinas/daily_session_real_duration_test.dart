import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/ability_rating_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/session_countdown_timer.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/bienvenida/nomes_inicio.dart';
import 'package:descubre_con_lua/features/creditos/credits_screen.dart';
import 'package:descubre_con_lua/features/rutinas/views/micro_capsule_session_screen.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/visual_ability_rating_scale.dart';
import 'package:descubre_con_lua/main.dart';

void main() {
  late ProgramaTpr programa;

  setUpAll(() async {
    programa = await ProgramaTpr.cargar(
      stringLoader: (path) => File(path).readAsString(),
    );
  });

  group('O-20261216-1 Paso 1 · Duración real de la sesión diaria (240-300 s)',
      () {
    testWidgets(
        'cada uno de los 5 cursos dura entre 240 y 300 s reales con toques del adulto y pausa >= 5 s sin avance automático',
        (tester) async {
      const cursos = [
        'curso_0_2',
        'curso_2_3',
        'curso_3_4',
        'curso_4_5',
        'curso_5_6',
      ];
      tester.view.physicalSize = const Size(430, 932);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      for (final cursoId in cursos) {
        final curso = programa.curso(cursoId)!;
        final plan = TprImportanceRepetitionEngine.buildDailySession(
          curso: curso,
          profile: const ChildRepetitionProfile(),
        );
        final words = [for (final e in plan.allEntries) e.word.toWordItem()];
        final expectedSteps = DailySessionBuilder.build(
          cursoId: cursoId,
          activeDailyWords: words,
          cursoTpr: curso,
          homePlan: plan,
        );
        final audio = MockOfflineAudioService();
        final store = AbilityRatingStore.enMemoria();
        final ctrl = SessionCountdownController(
          initialDuration: const Duration(seconds: 300),
          autoStart: true,
        );

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: MicroCapsuleSessionScreen(
              key: ValueKey('session_$cursoId'),
              type: MicroCapsuleType.activeTpr,
              cursoId: cursoId,
              activeDailyWords: words,
              language: AppLanguage.es,
              audioService: audio,
              abilityStore: store,
              cursoTpr: curso,
              homeSessionPlan: plan,
              timerController: ctrl,
            ),
          ),
        );
        await tester.pump();

        var checkedWaitPauseNoAutoAdvance = false;

        for (final step in expectedSteps) {
          // Avanzamos segundo a segundo el tiempo mínimo del paso actual.
          for (var s = 0; s < step.minSeconds; s++) {
            await tester.pump(const Duration(seconds: 1));
          }

          if (step.kind == DailySessionStepKind.newWordWaitPause &&
              !checkedWaitPauseNoAutoAdvance) {
            // La pausa de espera de >= 5 s NO puede avanzar sola.
            expect(step.minSeconds, greaterThanOrEqualTo(5));
            await tester.pump(const Duration(seconds: 2));
            expect(
              find.byKey(Key('step_wait_pause_${step.word!.id}')),
              findsOneWidget,
              reason:
                  '$cursoId: la pausa de espera avanzó sola sin toque del adulto',
            );
            checkedWaitPauseNoAutoAdvance = true;
          }

          if (step.requiresChoice && step.word != null) {
            final choiceFinder =
                find.byKey(Key('session_choice_${step.word!.id}'));
            await tester.ensureVisible(choiceFinder);
            await tester.tap(choiceFinder);
            await tester.pump();
          }

          final nextBtn = find.byKey(const Key('session_step_next'));
          await tester.ensureVisible(nextBtn);
          await tester.tap(nextBtn);
          await tester.pump();
        }

        expect(checkedWaitPauseNoAutoAdvance, isTrue, reason: cursoId);
        expect(find.byType(VisualAbilityRatingScale), findsOneWidget,
            reason: '$cursoId debe cerrar en valoración tras completar pasos');

        final elapsed = 300 - ctrl.remainingSeconds;
        // ignore: avoid_print
        print(
            'DESPUÉS [$cursoId]: ${elapsed}s (${expectedSteps.length} pasos, quedan ${ctrl.remainingSeconds}s)');
        expect(
          elapsed,
          inInclusiveRange(240, 300),
          reason: '$cursoId duró ${elapsed}s (debe estar entre 240 y 300 s)',
        );

        ctrl.dispose();
        store.dispose();
        audio.dispose();
      }
    });

    testWidgets(
        'al llegar a 300 s el temporizador manda y Lúa cierra automáticamente aunque queden actividades',
        (tester) async {
      final curso = programa.curso('curso_3_4')!;
      final plan = TprImportanceRepetitionEngine.buildDailySession(
        curso: curso,
        profile: const ChildRepetitionProfile(),
      );
      final words = [for (final e in plan.allEntries) e.word.toWordItem()];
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
            cursoId: 'curso_3_4',
            activeDailyWords: words,
            language: AppLanguage.es,
            audioService: audio,
            abilityStore: store,
            cursoTpr: curso,
            homeSessionPlan: plan,
            timerController: ctrl,
          ),
        ),
      );
      await tester.pump();

      // Avanzamos 300 segundos sin completar pasos: el temporizador debe cerrar solo.
      await tester.pump(const Duration(seconds: 300));
      await tester.pump();

      expect(ctrl.remainingSeconds, equals(0));
      expect(find.byKey(const Key('session_timeout_banner')), findsOneWidget);
      expect(find.byType(VisualAbilityRatingScale), findsOneWidget);
    });
  });

  group(
      'O-20261216-1 Paso 0.2 y Paso 3.5 · Versión visible y arranque en español',
      () {
    testWidgets(
        'sin preferencia guardada, la app arranca en español y conserva gallego al elegirlo',
        (tester) async {
      final audio = MockOfflineAudioService();
      addTearDown(audio.dispose);

      // Sin especificar initialLanguage -> español por defecto (piloto RD)
      await tester.pumpWidget(
        DescubreConLuaApp(
          key: const ValueKey('app_default_es'),
          audioService: audio,
        ),
      );
      await tester.pumpAndSettle();

      // Primera pantalla en español
      expect(
        find.text(NomesInicio.pregunta.resolve(AppLanguage.es)),
        findsOneWidget,
      );
      expect(
        find.text(NomesInicio.casa.resolve(AppLanguage.es)),
        findsOneWidget,
      );
      expect(
        find.text(NomesInicio.escola.resolve(AppLanguage.es)),
        findsOneWidget,
      );

      // El gallego sigue disponible si se elige explícitamente
      await tester.pumpWidget(
        DescubreConLuaApp(
          key: const ValueKey('app_explicit_gl'),
          audioService: audio,
          initialLanguage: AppLanguage.gl,
        ),
      );
      await tester.pumpAndSettle();
      expect(
        find.text(NomesInicio.pregunta.resolve(AppLanguage.gl)),
        findsOneWidget,
      );
      expect(
        find.text(NomesInicio.casa.resolve(AppLanguage.gl)),
        findsOneWidget,
      );
    });

    testWidgets(
        'Créditos/Acerca de muestra versión, número de build y commit corto',
        (tester) async {
      await tester.pumpWidget(
        const MaterialApp(
          home: CreditsScreen(currentLanguage: AppLanguage.es),
        ),
      );
      await tester.pumpAndSettle();

      final buildLine = find.byKey(const Key('app_build_info_line'));
      expect(buildLine, findsOneWidget);
      final text = tester.widget<Text>(buildLine).data ?? '';
      expect(text, contains('Versión'));
      expect(text, contains('Build'));
    });
  });
}
