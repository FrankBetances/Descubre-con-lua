import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/curriculum/progression_engine.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/ability_rating_store.dart';
import 'package:descubre_con_lua/core/storage/local_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/phonetic_viseme_lexicon.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/visual_ability_rating_scale.dart';

void main() {
  group('Fase 5 · Escala visual de valoración e ProgressionEngine', () {
    late Directory tempDir;

    setUp(() {
      tempDir = Directory.systemTemp.createTempSync('ability_rating_test_');
    });

    tearDown(() {
      if (tempDir.existsSync()) {
        tempDir.deleteSync(recursive: true);
      }
    });

    test(
      'AbilityRatingStore persiste puntuacións 1..4 en disco sen PII nin horas',
      () async {
        final store = AbilityRatingStore(
          store: LocalStore(
            fileName: AbilityRatingStore.defaultFileName,
            overrideDirectory: tempDir.path,
          ),
        );
        await store.cargar();

        await store.saveRating(
          capsuleId: 'capsula_2_rutina',
          words: const ['spoon', 'fork'],
          comprehension: 4,
          repetition: 3,
          day: DateTime(2026, 12, 13, 18, 45),
        );

        final reloaded = AbilityRatingStore(
          store: LocalStore(
            fileName: AbilityRatingStore.defaultFileName,
            overrideDirectory: tempDir.path,
          ),
        );
        await reloaded.cargar();

        expect(reloaded.scoreForWord('spoon')?.comprehension, equals(4));
        expect(reloaded.scoreForWord('spoon')?.repetition, equals(3));
        expect(reloaded.scoreForWord('fork')?.comprehension, equals(4));
        expect(reloaded.scoreForWord('fork')?.repetition, equals(3));
        expect(
          reloaded.completedToday('capsula_2_rutina', DateTime(2026, 12, 13)),
          isTrue,
        );

        final raw =
            File('${tempDir.path}/${AbilityRatingStore.defaultFileName}')
                .readAsStringSync();
        expect(raw, contains('2026-12-13'));
        expect(RegExp(r'\d{2}:\d{2}').hasMatch(raw), isFalse);
        expect(RegExp(r'\d{10,}').hasMatch(raw), isFalse);
      },
    );

    testWidgets(
      'VisualAbilityRatingScale garda puntuacións 1..4 e dispara animación SVG de Lúa en >= 3',
      (tester) async {
        final store = AbilityRatingStore.enMemoria();
        addTearDown(store.dispose);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Scaffold(
              body: ListView(
                children: [
                  VisualAbilityRatingScale(
                    language: AppLanguage.gl,
                    capsuleId: 'capsula_2_rutina',
                    words: const ['spoon', 'fork'],
                    store: store,
                    now: DateTime(2026, 12, 13, 18, 45),
                  ),
                ],
              ),
            ),
          ),
        );
        await tester.pumpAndSettle();

        final scrollable = find.byType(Scrollable).first;

        await tester.tap(find.byKey(const ValueKey('rating_comprehension_1')));
        await tester.pump();
        await tester.tap(find.byKey(const ValueKey('rating_comprehension_2')));
        await tester.pump();
        await tester.tap(find.byKey(const ValueKey('rating_comprehension_3')));
        await tester.pump();

        await tester.scrollUntilVisible(
          find.byKey(const ValueKey('rating_repetition_1')),
          150,
          scrollable: scrollable,
        );
        await tester.tap(find.byKey(const ValueKey('rating_repetition_1')));
        await tester.pump();
        await tester.tap(find.byKey(const ValueKey('rating_repetition_2')));
        await tester.pump();

        await tester.scrollUntilVisible(
          find.byKey(const Key('rating_confirm')),
          150,
          scrollable: scrollable,
        );
        await tester.tap(find.byKey(const Key('rating_confirm')));
        await tester.pumpAndSettle();

        // Nivel 2 en repetición non dispara felicitación
        expect(find.byKey(const Key('lua_celebration_reward')), findsNothing);
        expect(find.byKey(const Key('rating_saved_notice')), findsOneWidget);
        expect(store.scoreForWord('spoon')?.comprehension, equals(3));
        expect(store.scoreForWord('spoon')?.repetition, equals(2));

        // Agora marcamos nivel 4 en comprensión e 3 en repetición -> dispara celebración
        await tester.scrollUntilVisible(
          find.byKey(const ValueKey('rating_comprehension_4')),
          -150,
          scrollable: scrollable,
        );
        await tester.tap(find.byKey(const ValueKey('rating_comprehension_4')));
        await tester.pump();

        await tester.scrollUntilVisible(
          find.byKey(const ValueKey('rating_repetition_3')),
          150,
          scrollable: scrollable,
        );
        await tester.tap(find.byKey(const ValueKey('rating_repetition_3')));
        await tester.pump();

        await tester.scrollUntilVisible(
          find.byKey(const Key('rating_confirm')),
          150,
          scrollable: scrollable,
        );
        await tester.tap(find.byKey(const Key('rating_confirm')));
        await tester.pumpAndSettle();

        expect(find.byKey(const Key('lua_celebration_reward')), findsOneWidget);
        expect(store.scoreForWord('spoon')?.comprehension, equals(4));
        expect(store.scoreForWord('spoon')?.repetition, equals(3));
      },
    );

    test(
      'ProgressionEngine prioriza cores illadas en 2-3 anos e bloquéaas en 3-4+ xerando blue balloon / red hat',
      () {
        expect(
          ProgressionEngine.resolveLevel(
            cursoId: 'curso_2_3',
            ageMonths: 28,
          ),
          equals(ProgressionLevel.baseIsolated),
        );
        expect(
          ProgressionEngine.allowsIsolatedColorQuestions(
            cursoId: 'curso_2_3',
            ageMonths: 28,
          ),
          isTrue,
        );
        final baseWords = ProgressionEngine.buildActiveWords(
          cursoId: 'curso_2_3',
          ageMonths: 28,
        );
        expect(
          baseWords.map((w) => w.id),
          containsAll(['red', 'blue', 'yellow']),
        );

        expect(
          ProgressionEngine.resolveLevel(
            cursoId: 'curso_3_4',
            ageMonths: 40,
          ),
          equals(ProgressionLevel.combinatorialColorNoun),
        );
        expect(
          ProgressionEngine.allowsIsolatedColorQuestions(
            cursoId: 'curso_3_4',
            ageMonths: 40,
          ),
          isFalse,
        );

        final comboWords = ProgressionEngine.buildActiveWords(
          cursoId: 'curso_3_4',
          ageMonths: 40,
        );
        expect(
          comboWords.map((w) => w.word),
          containsAll(['red balloon', 'blue balloon', 'red hat', 'black hat']),
        );
        expect(
          comboWords.any((w) => ProgressionEngine.isIsolatedColor(w.word)),
          isFalse,
        );

        final mixedCandidates = [
          PhoneticVisemeLexicon.findCurated('blue')!,
          PhoneticVisemeLexicon.findCurated('red')!,
          PhoneticVisemeLexicon.findCurated('blue_balloon')!,
          PhoneticVisemeLexicon.findCurated('red_hat')!,
        ];
        final filtered = ProgressionEngine.filterQuestions(
          mixedCandidates,
          cursoId: 'curso_3_4',
        );
        expect(
            filtered.map((w) => w.word), equals(['blue balloon', 'red hat']));

        final challenges = ProgressionEngine.buildCombinatorialChallenges();
        expect(
          challenges.first.promptEn,
          equals('Is it a blue balloon or a red hat?'),
        );

        final masteredScores = {
          for (final color in ProgressionEngine.isolatedColors)
            color: const AbilityScore(
              comprehension: 3,
              repetition: 3,
              updatedDay: '2026-12-13',
            ),
        };
        expect(
          ProgressionEngine.resolveLevel(
            cursoId: 'curso_2_3',
            ageMonths: 32,
            wordScores: masteredScores,
          ),
          equals(ProgressionLevel.combinatorialColorNoun),
        );
        expect(
          ProgressionEngine.allowsIsolatedColorQuestions(
            cursoId: 'curso_2_3',
            ageMonths: 32,
            wordScores: masteredScores,
          ),
          isFalse,
        );
      },
    );
  });
}
