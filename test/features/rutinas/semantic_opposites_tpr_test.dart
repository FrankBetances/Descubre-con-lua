import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/opposite_pair_model.dart';
import 'package:descubre_con_lua/data/models/semantic_topic_model.dart';
import 'package:descubre_con_lua/data/models/word_item_model.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/opposite_comparison_card.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/semantic_three_choice_challenge.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/tpr_microgame_card.dart';

void main() {
  group('Fase 2 e Fase 3 · Campos semánticos, opostos e micro-xogos TPR', () {
    test(
      'tópico tableware asociado a mealtime inclúe cup, jug, spoon, fork, knife e lámina pal_knife',
      () {
        final tableware = SemanticRoutineCatalog.tableware;
        expect(tableware.id, equals('tableware'));
        expect(tableware.routine, equals(DailyRoutine.mealtime));
        expect(
          tableware.words.map((w) => w.id).toList(),
          equals(['cup', 'jug', 'spoon', 'fork', 'knife']),
        );
        expect(
            File('assets/brand/laminas/pal_knife.json').existsSync(), isTrue);

        for (final w in tableware.words) {
          final choices = tableware.buildThreeChoicesFor(w);
          expect(choices, hasLength(3));
          expect(choices.any((c) => c.id == w.id), isTrue);
          expect(choices.every((c) => c.semanticTopic == 'tableware'), isTrue);
        }
      },
    );

    testWidgets(
      'SemanticThreeChoiceChallenge presenta consigna e 3 opcións do mesmo campo semántico',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        var completed = false;

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Scaffold(
              body: ListView(
                children: [
                  SemanticThreeChoiceChallenge(
                    topic: SemanticRoutineCatalog.tableware,
                    language: AppLanguage.es,
                    audioService: audio,
                    onCompleted: () => completed = true,
                  ),
                ],
              ),
            ),
          ),
        );
        await tester.pumpAndSettle();

        await tester.tap(find.byKey(const Key('semantic_prompt_play')));
        await tester.pump(const Duration(milliseconds: 50));
        expect(audio.callLog, isNotEmpty);

        await tester.tap(find.byKey(const Key('semantic_prompt_slow')));
        await tester.pump(const Duration(milliseconds: 50));
        expect(audio.currentSpeed, equals(0.7));

        var sawSpoonPrompt = false;
        final scrollable = find.byType(Scrollable).first;
        for (var step = 0;
            step < SemanticRoutineCatalog.tableware.words.length;
            step++) {
          final promptFinder =
              find.byKey(const Key('semantic_challenge_prompt'));
          await tester.scrollUntilVisible(
            promptFinder,
            -200,
            scrollable: scrollable,
          );
          await tester.ensureVisible(promptFinder);
          await tester.pumpAndSettle();
          final promptText = tester.widget<Text>(promptFinder).data;
          if (promptText == 'What is it? Is it a spoon, a fork, or a knife?') {
            sawSpoonPrompt = true;
          }
          final target = SemanticRoutineCatalog.tableware.words[step];
          final choiceBtn =
              find.byKey(ValueKey('semantic_choice_${target.id}'));
          await tester.scrollUntilVisible(
            choiceBtn,
            150,
            scrollable: scrollable,
          );
          await tester.ensureVisible(choiceBtn);
          await tester.pumpAndSettle();
          await tester.tap(choiceBtn);
          await tester.pump(const Duration(milliseconds: 50));

          final nextBtn = find.byKey(const Key('semantic_choice_next'));
          await tester.scrollUntilVisible(
            nextBtn,
            150,
            scrollable: scrollable,
          );
          await tester.ensureVisible(nextBtn);
          await tester.pumpAndSettle();
          await tester.tap(nextBtn);
          await tester.pump(const Duration(milliseconds: 50));
        }
        expect(sawSpoonPrompt, isTrue);
        expect(completed, isTrue);
        await tester.pump(const Duration(seconds: 3));
      },
    );

    testWidgets(
      'OppositeComparisonCard mostra tall/short, big/small e on/off con preguntas e audio',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);

        expect(
          OppositePairsCatalog.tallShort.oppositeOf('tall')?.id,
          equals('short'),
        );
        expect(
          OppositePairsCatalog.bigSmall.oppositeOf('big')?.id,
          equals('small'),
        );
        expect(
          OppositePairsCatalog.onOff.oppositeOf('on')?.id,
          equals('off'),
        );

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Scaffold(
              body: ListView(
                children: [
                  OppositeComparisonCard(
                    pair: OppositePairsCatalog.tallShort,
                    language: AppLanguage.gl,
                    audioService: audio,
                  ),
                ],
              ),
            ),
          ),
        );
        await tester.pumpAndSettle();

        expect(find.textContaining('Which one is short?'), findsOneWidget);
        expect(find.textContaining('Which one is tall?'), findsOneWidget);
        expect(find.text('[xort]'), findsOneWidget);
        expect(find.text('[tol]'), findsOneWidget);

        final scrollable = find.byType(Scrollable).first;
        final playTall = find.byKey(const ValueKey('opposite_play_tall'));
        await tester.scrollUntilVisible(playTall, 120, scrollable: scrollable);
        await tester.tap(playTall);
        await tester.pump(const Duration(milliseconds: 50));
        expect(audio.currentSpeed, equals(1.0));

        final slowShort = find.byKey(const ValueKey('opposite_slow_short'));
        await tester.scrollUntilVisible(slowShort, 120, scrollable: scrollable);
        await tester.tap(slowShort);
        await tester.pump(const Duration(milliseconds: 50));
        expect(audio.currentSpeed, equals(0.7));

        await tester.pump(const Duration(seconds: 3));
      },
    );

    testWidgets(
      'TprMicrogameCard rende tarxetas tiptoe e light on/off co interruptor interactivo',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Scaffold(
              body: ListView(
                children: [
                  TprMicrogameCard(
                    microgame: TprMicrogamesCatalog.tiptoe,
                    language: AppLanguage.es,
                    audioService: audio,
                  ),
                  const SizedBox(height: 12),
                  TprMicrogameCard(
                    microgame: TprMicrogamesCatalog.lightOnOff,
                    language: AppLanguage.es,
                    audioService: audio,
                  ),
                ],
              ),
            ),
          ),
        );
        await tester.pumpAndSettle();

        expect(find.textContaining('tiptoe, tiptoe...'), findsWidgets);

        final toggle = find.byKey(const Key('tpr_light_toggle'));
        await tester.scrollUntilVisible(
          toggle,
          200,
          scrollable: find.byType(Scrollable).first,
        );
        await tester.ensureVisible(toggle);
        await tester.pumpAndSettle();
        expect(find.textContaining('Light ON'), findsOneWidget);

        await tester.tap(toggle);
        await tester.pump(const Duration(milliseconds: 50));
        expect(find.textContaining('Light OFF'), findsOneWidget);

        await tester.tap(toggle);
        await tester.pump(const Duration(milliseconds: 50));
        expect(find.textContaining('Light ON'), findsOneWidget);

        await tester.pump(const Duration(seconds: 3));
      },
    );
  });
}
