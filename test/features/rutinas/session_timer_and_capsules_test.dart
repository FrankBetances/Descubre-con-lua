import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/ability_rating_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/boton_atras.dart';
import 'package:descubre_con_lua/core/widgets/session_countdown_timer.dart';
import 'package:descubre_con_lua/data/models/phonetic_viseme_lexicon.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/daily_micro_capsules_planner.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/visual_ability_rating_scale.dart';

void main() {
  group(
      'Fase 4 · Temporizador de 5 min (300s) e planificador de micro-cápsulas',
      () {
    test(
        'SessionCountdownController inicia en 300s, pausa, estende +2 min unha vez e expira',
        () {
      var expiredCount = 0;
      final ctrl = SessionCountdownController(
        autoStart: true,
        onExpired: () => expiredCount++,
      );
      addTearDown(ctrl.dispose);

      expect(ctrl.remainingSeconds, equals(300));
      expect(ctrl.formattedTime, equals('05:00'));

      ctrl.togglePause();
      expect(ctrl.isPaused, isTrue);
      ctrl.tick();
      expect(ctrl.remainingSeconds, equals(300));

      ctrl.togglePause();
      expect(ctrl.isRunning, isTrue);

      for (var i = 0; i < 300; i++) {
        ctrl.tick();
      }
      expect(ctrl.remainingSeconds, equals(0));
      expect(ctrl.formattedTime, equals('00:00'));
      expect(ctrl.isExpired, isTrue);
      expect(expiredCount, equals(1));

      expect(ctrl.extendOnce(), isTrue);
      expect(ctrl.remainingSeconds, equals(120));
      expect(ctrl.formattedTime, equals('02:00'));
      expect(ctrl.hasUsedExtension, isTrue);
      expect(ctrl.extendOnce(), isFalse);

      for (var i = 0; i < 120; i++) {
        ctrl.tick();
      }
      expect(ctrl.isExpired, isTrue);
      expect(expiredCount, equals(2));
    });

    testWidgets(
        'SessionCountdownTimer dispara aviso sonoro e modal ao expirar 300s con +2 min e Terminar sesión y valorar',
        (tester) async {
      final audio = MockOfflineAudioService();
      addTearDown(audio.dispose);
      final ctrl = SessionCountdownController(autoStart: true);
      addTearDown(ctrl.dispose);
      var finished = false;

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: Scaffold(
            body: SessionCountdownTimer(
              language: AppLanguage.es,
              audioService: audio,
              controller: ctrl,
              onFinishAndRate: () => finished = true,
            ),
          ),
        ),
      );

      expect(find.text('05:00'), findsOneWidget);

      // Pausa e reanudación desde o botón da cabeceira
      await tester.tap(find.byKey(const Key('session_timer_toggle')));
      await tester.pump();
      expect(ctrl.isPaused, isTrue);

      await tester.tap(find.byKey(const Key('session_timer_toggle')));
      await tester.pump();
      expect(ctrl.isRunning, isTrue);

      // Avanzar os 300 segundos completos
      await tester.pump(const Duration(seconds: 300));
      await tester.pumpAndSettle();

      expect(
        audio.callLog,
        contains('playAsset:${SessionCountdownController.chimeAssetPath}'),
      );
      expect(find.byKey(const Key('session_timeout_modal')), findsOneWidget);
      expect(find.byKey(const Key('session_modal_extend')), findsOneWidget);
      expect(find.byKey(const Key('session_modal_finish')), findsOneWidget);

      // Probar extensión única +2 min
      await tester.tap(find.byKey(const Key('session_modal_extend')));
      await tester.pumpAndSettle();
      expect(find.text('02:00'), findsOneWidget);

      // Expirar a extensión: xa non debe ofrecer +2 min
      await tester.pump(const Duration(seconds: 120));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('session_modal_extend')), findsNothing);

      await tester.tap(find.byKey(const Key('session_modal_finish')));
      await tester.pumpAndSettle();
      expect(finished, isTrue);
    });

    testWidgets(
        'DailyMicroCapsulesPlanner abre a sesión, a rutina e o conto coas mesmas palabras activas e peche de valoración',
        (tester) async {
      final audio = MockOfflineAudioService();
      addTearDown(audio.dispose);
      final store = AbilityRatingStore.enMemoria();
      addTearDown(store.dispose);

      final activeWords = [
        PhoneticVisemeLexicon.findCurated('tiptoe')!,
        PhoneticVisemeLexicon.findCurated('spoon')!,
        PhoneticVisemeLexicon.findCurated('tall')!,
      ];

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: Scaffold(
            body: ListView(
              children: [
                DailyMicroCapsulesPlanner(
                  cursoId: 'curso_3_4',
                  language: AppLanguage.es,
                  audioService: audio,
                  abilityStore: store,
                  activeDailyWords: activeWords,
                ),
              ],
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();

      // Cápsula 1: Sesión guiada de 5 min (Saludo + STEAM del mes + pasos)
      await tester.tap(find.byKey(const Key('hoxe_capsula_1_tpr')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('step_greeting_steam')), findsOneWidget);
      expect(
        find.byKey(const Key('session_step_next'), skipOffstage: false),
        findsOneWidget,
      );

      // Pechar sesión e valorar desde o botón inferior
      Finder sessionScroll() => find.descendant(
            of: find.byKey(const Key('micro_capsule_session_list')),
            matching: find.byType(Scrollable),
          );
      Future<void> scrollIntoView(Finder target) async {
        await tester.scrollUntilVisible(
          target,
          180,
          scrollable: sessionScroll(),
        );
        await tester.ensureVisible(target);
        await tester.pumpAndSettle();
      }

      await scrollIntoView(find.byKey(const Key('capsule_finish_now')));
      await tester.tap(find.byKey(const Key('capsule_finish_now')));
      await tester.pumpAndSettle();
      expect(find.byType(VisualAbilityRatingScale), findsOneWidget);

      await scrollIntoView(
          find.byKey(const ValueKey('rating_comprehension_4')));
      await tester.tap(find.byKey(const ValueKey('rating_comprehension_4')));
      await tester.pump();
      await scrollIntoView(find.byKey(const ValueKey('rating_repetition_3')));
      await tester.tap(find.byKey(const ValueKey('rating_repetition_3')));
      await tester.pump();
      await scrollIntoView(find.byKey(const Key('rating_confirm')));
      await tester.tap(find.byKey(const Key('rating_confirm')));
      await tester.pumpAndSettle();

      await scrollIntoView(find.byKey(const Key('capsule_rating_done')));
      await tester.tap(find.byKey(const Key('capsule_rating_done')));
      await tester.pumpAndSettle();

      // O-20261226-2: las cápsulas 2 y 3 se abren desde su franja (la rutina
      // en la comida y el cuento en baño y noche), con el mismo contenido.
      Future<void> tocar(Finder f) async {
        await tester.ensureVisible(f);
        await tester.pumpAndSettle();
        await tester.tap(f);
        await tester.pumpAndSettle();
      }

      // Cápsula 2: Rutina cotidiana guiada
      await tocar(find.byKey(const Key('hoxe_franxa_comida')));
      await tocar(find.byKey(const Key('hoxe_capsula_2_rutina')));
      expect(find.byKey(const Key('step_greeting_steam')), findsOneWidget);
      await tocar(find.byType(BotonAtras));
      await tocar(find.byType(BotonAtras));

      // Cápsula 3: Conto do día guiado coas palabras activas
      await tocar(find.byKey(const Key('hoxe_franxa_bano_noche')));
      await tocar(find.byKey(const Key('hoxe_capsula_3_conto')));
      expect(find.byKey(const Key('step_greeting_steam')), findsOneWidget);
      expect(find.textContaining('tiptoe'), findsWidgets);
    });
  });
}
