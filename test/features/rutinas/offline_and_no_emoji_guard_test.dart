import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

void main() {
  group('Fase 6 · Gardas de privacidade, offline-first e cero emojis', () {
    final emojiRegex = RegExp(
      r'[\u{1F000}-\u{1FAFF}\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D]',
      unicode: true,
    );

    final newFiles = [
      'lib/data/models/word_item_model.dart',
      'lib/data/models/phonetic_viseme_lexicon.dart',
      'lib/data/models/semantic_topic_model.dart',
      'lib/data/models/opposite_pair_model.dart',
      'lib/core/widgets/mouth_viseme_widget.dart',
      'lib/core/widgets/word_phonetic_card.dart',
      'lib/core/widgets/color_noun_vector_graphic.dart',
      'lib/core/widgets/session_countdown_timer.dart',
      'lib/core/storage/ability_rating_store.dart',
      'lib/core/curriculum/progression_engine.dart',
      'lib/core/curriculum/tpr_importance_repetition_engine.dart',
      'lib/features/rutinas/widgets/semantic_three_choice_challenge.dart',
      'lib/features/rutinas/widgets/opposite_comparison_card.dart',
      'lib/features/rutinas/widgets/tpr_microgame_card.dart',
      'lib/features/rutinas/widgets/visual_ability_rating_scale.dart',
      'lib/features/rutinas/widgets/daily_micro_capsules_planner.dart',
      'lib/features/rutinas/views/micro_capsule_session_screen.dart',
      'lib/features/rutinas/views/franxa_screen.dart',
      'lib/core/curriculum/planificador_franxas.dart',
      'lib/data/models/actividad_model.dart',
    ];

    test(
        'ningún ficheiro novo contén emojis do sistema nin chamadas de rede ou micrófono',
        () {
      for (final path in newFiles) {
        final content = File(path).readAsStringSync();
        expect(
          emojiRegex.hasMatch(content),
          isFalse,
          reason: '$path non pode conter emojis do sistema',
        );
        expect(content, isNot(contains('HttpClient')));
        expect(content, isNot(contains('http.get')));
        expect(content, isNot(contains('http.post')));
        expect(content, isNot(contains('RECORD_AUDIO')));
      }
    });

    test(
        'AndroidManifest.xml e Info.plist manteñen 0 permisos de rede e 0 permisos de micrófono',
        () {
      final manifest =
          File('android/app/src/main/AndroidManifest.xml').readAsStringSync();
      expect(manifest, isNot(contains('android.permission.RECORD_AUDIO')));
      expect(manifest, isNot(contains('android.permission.MICROPHONE')));

      final plist = File('ios/Runner/Info.plist').readAsStringSync();
      expect(plist, isNot(contains('NSMicrophoneUsageDescription')));
      expect(plist, isNot(contains('NSSpeechRecognitionUsageDescription')));
      expect(plist, isNot(contains('NSAppTransportSecurity')));
    });
  });
}
