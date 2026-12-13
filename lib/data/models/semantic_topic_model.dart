import 'package:flutter/foundation.dart';

import '../../core/localization/localized_string.dart';
import 'phonetic_viseme_lexicon.dart';
import 'word_item_model.dart';

/// Agrupación de vocabulario por campo semántico vinculada a una rutina diaria.
@immutable
class SemanticTopic {
  final String id;
  final LocalizedString title;
  final DailyRoutine routine;
  final List<WordItem> words;

  const SemanticTopic({
    required this.id,
    required this.title,
    required this.routine,
    required this.words,
  });

  /// Garantiza 3 opciones distintas pertenecientes al MISMO [semanticTopic]
  /// (1 diana + 2 distractores del mismo campo semántico).
  List<WordItem> buildThreeChoicesFor(WordItem target, {int seed = 0}) {
    final sameTopic = words
        .where((w) => w.semanticTopic == target.semanticTopic)
        .toList(growable: false);
    if (sameTopic.length < 3) {
      throw ArgumentError(
        'O tópico ${target.semanticTopic} necesita polo menos 3 palabras.',
      );
    }

    final distractors =
        sameTopic.where((w) => w.id != target.id).toList(growable: false);
    if (distractors.length < 2) {
      throw ArgumentError(
        'Non hai distractores abondo en ${target.semanticTopic} para ${target.id}.',
      );
    }

    final idx1 = seed % distractors.length;
    final idx2 = (seed + 1) % distractors.length;
    final chosen = <WordItem>[
      target,
      distractors[idx1],
      distractors[idx2 == idx1 ? (idx2 + 1) % distractors.length : idx2],
    ];

    // Orden determinista variado según seed para que la respuesta correcta non
    // estea sempre na primeira posición.
    final shift = seed % 3;
    return List.unmodifiable([
      chosen[(0 + shift) % 3],
      chosen[(1 + shift) % 3],
      chosen[(2 + shift) % 3],
    ]);
  }

  /// Consigna oral e escrita en inglés:
  /// *«What is it? Is it a spoon, a fork, or a knife?»*
  static String buildThreeChoicePrompt(List<WordItem> options) {
    if (options.length != 3) {
      throw ArgumentError('O reto require exactamente 3 opcións.');
    }
    String withArticle(String w) {
      final clean = w.trim();
      final lower = clean.toLowerCase();
      final startsWithVowel = lower.startsWith('a') ||
          lower.startsWith('e') ||
          lower.startsWith('i') ||
          lower.startsWith('o') ||
          lower.startsWith('u');
      return '${startsWithVowel ? 'an' : 'a'} $clean';
    }

    return 'What is it? Is it ${withArticle(options[0].word)}, '
        '${withArticle(options[1].word)}, or ${withArticle(options[2].word)}?';
  }
}

/// Catálogo de campos semánticos por rutina cotidiana.
class SemanticRoutineCatalog {
  SemanticRoutineCatalog._();

  static WordItem _w(String key) => PhoneticVisemeLexicon.findCurated(key)!;

  /// Tópico **Elementos de la mesa (`tableware`)** asociado a **Comida (`mealtime`)**.
  static final SemanticTopic tableware = SemanticTopic(
    id: 'tableware',
    title: const LocalizedString(
      gl: 'Elementos da mesa',
      es: 'Elementos de la mesa',
    ),
    routine: DailyRoutine.mealtime,
    words: List.unmodifiable([
      _w('cup'),
      _w('jug'),
      _w('spoon'),
      _w('fork'),
      _w('knife'),
    ]),
  );

  /// Tópico de colores base (2-3 años) asociado a `playtime`.
  static final SemanticTopic baseColors = SemanticTopic(
    id: 'colors',
    title: const LocalizedString(
      gl: 'Cores básicas',
      es: 'Colores básicos',
    ),
    routine: DailyRoutine.playtime,
    words: List.unmodifiable([
      _w('red'),
      _w('blue'),
      _w('yellow'),
      _w('green'),
      _w('black'),
      _w('orange'),
    ]),
  );

  /// Tópico combinatorio Color + Sustantivo (3-4+ años) asociado a `playtime`.
  static final SemanticTopic colorNounPhrases = SemanticTopic(
    id: 'color_noun',
    title: const LocalizedString(
      gl: 'Cor + obxecto',
      es: 'Color + objeto',
    ),
    routine: DailyRoutine.playtime,
    words: List.unmodifiable([
      _w('red_balloon'),
      _w('blue_balloon'),
      _w('red_hat'),
      _w('black_hat'),
      _w('yellow_balloon'),
      _w('green_hat'),
    ]),
  );

  static List<SemanticTopic> get all => [
        tableware,
        baseColors,
        colorNounPhrases,
      ];

  static SemanticTopic? byId(String id) {
    for (final topic in all) {
      if (topic.id == id) return topic;
    }
    return null;
  }
}
