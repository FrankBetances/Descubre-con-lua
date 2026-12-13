import 'package:flutter/foundation.dart';

import '../../data/models/phonetic_viseme_lexicon.dart';
import '../../data/models/word_item_model.dart';
import '../storage/ability_rating_store.dart';

/// Nivel de progresividad curricular en espiral.
enum ProgressionLevel {
  /// Tramo base (`2-3 años`): prioriza colores aislados y sustantivos simples.
  baseIsolated,

  /// Tramo `3-4 años` en adelante (o tras dominar colores base >= 3):
  /// bloquea colores aislados y promociona a sintagmas `Color + Sustantivo`.
  combinatorialColorNoun,
}

/// Reto de discriminación combinada `Color + Sustantivo`.
@immutable
class CombinatorialChallenge {
  final WordItem target;
  final List<WordItem> options;
  final String promptEn;

  const CombinatorialChallenge({
    required this.target,
    required this.options,
    required this.promptEn,
  });
}

/// Motor de progresividad curricular en espiral (`ProgressionEngine`).
///
/// Reglas:
/// - **2-3 años (Nivel Base):** prioriza colores aislados (`red`, `blue`,
///   `yellow`, `green`, `black`, `orange`) y sustantivos simples.
/// - **3-4 años en adelante (Nivel Combinatorio):** cuando el perfil tiene los
///   colores base en nivel >= 3 en [VisualAbilityRatingScale] o tiene tramo
///   >= 36 meses (`curso_3_4`, `curso_4_5`, `curso_5_6`), bloquea preguntas de
///   color aislado y promociona automáticamente a sintagmas `Color + Sustantivo`
///   (`red balloon`, `blue balloon`, `red hat`, `black hat`).
class ProgressionEngine {
  ProgressionEngine._();

  static const List<String> isolatedColors = [
    'red',
    'blue',
    'yellow',
    'green',
    'black',
    'orange',
  ];

  static const List<String> simpleNouns = [
    'balloon',
    'hat',
    'cup',
    'spoon',
  ];

  static const List<String> combinatorialPhraseIds = [
    'blue_balloon',
    'red_hat',
    'red_balloon',
    'black_hat',
    'yellow_balloon',
    'green_hat',
  ];

  static final Set<String> _isolatedColorSet = isolatedColors.toSet();

  static bool isIsolatedColor(String wordOrId) {
    final norm = wordOrId.trim().toLowerCase();
    return _isolatedColorSet.contains(norm);
  }

  /// Comprueba si el perfil ha alcanzado nivel >= 3 en todos los colores base.
  static bool hasMasteredBaseColors(Map<String, AbilityScore> wordScores) {
    for (final color in isolatedColors) {
      final score = wordScores[color];
      if (score == null) return false;
      if (score.comprehension < 3 || score.repetition < 3) {
        return false;
      }
    }
    return true;
  }

  /// Resuelve el nivel curricular activo para el perfil.
  static ProgressionLevel resolveLevel({
    required String cursoId,
    int? ageMonths,
    Map<String, AbilityScore> wordScores = const {},
  }) {
    if (ageMonths != null && ageMonths >= 36) {
      return ProgressionLevel.combinatorialColorNoun;
    }
    if (cursoId == 'curso_3_4' ||
        cursoId == 'curso_4_5' ||
        cursoId == 'curso_5_6') {
      return ProgressionLevel.combinatorialColorNoun;
    }
    if (hasMasteredBaseColors(wordScores)) {
      return ProgressionLevel.combinatorialColorNoun;
    }
    return ProgressionLevel.baseIsolated;
  }

  /// Indica si se permiten preguntas de color aislado (`blue` o `red` solos).
  static bool allowsIsolatedColorQuestions({
    required String cursoId,
    int? ageMonths,
    Map<String, AbilityScore> wordScores = const {},
  }) =>
      resolveLevel(
        cursoId: cursoId,
        ageMonths: ageMonths,
        wordScores: wordScores,
      ) ==
      ProgressionLevel.baseIsolated;

  /// Filtra una lista de candidatos bloqueando colores aislados cuando el nivel
  /// activo es combinatorio (`3-4 años` en adelante o base dominada >= 3).
  static List<WordItem> filterQuestions(
    List<WordItem> candidates, {
    required String cursoId,
    int? ageMonths,
    Map<String, AbilityScore> wordScores = const {},
  }) {
    if (allowsIsolatedColorQuestions(
      cursoId: cursoId,
      ageMonths: ageMonths,
      wordScores: wordScores,
    )) {
      return List.unmodifiable(candidates);
    }
    return List.unmodifiable([
      for (final item in candidates)
        if (!isIsolatedColor(item.word) &&
            !isIsolatedColor(item.id) &&
            item.semanticTopic != 'colors')
          item,
    ]);
  }

  /// Genera la lista de palabras activas según el nivel curricular.
  static List<WordItem> buildActiveWords({
    required String cursoId,
    int? ageMonths,
    Map<String, AbilityScore> wordScores = const {},
  }) {
    final level = resolveLevel(
      cursoId: cursoId,
      ageMonths: ageMonths,
      wordScores: wordScores,
    );
    if (level == ProgressionLevel.baseIsolated) {
      return List.unmodifiable([
        for (final key in [...isolatedColors, ...simpleNouns])
          PhoneticVisemeLexicon.findCurated(key)!,
      ]);
    }
    // En nivel combinatorio (3-4+): cero colores aislados; sintagmas Color + Sustantivo.
    return List.unmodifiable([
      for (final key in combinatorialPhraseIds)
        PhoneticVisemeLexicon.findCurated(key)!,
    ]);
  }

  /// Construye retos de discriminación combinada `Color + Sustantivo` para 3-4+.
  static List<CombinatorialChallenge> buildCombinatorialChallenges() {
    final blueBalloon = PhoneticVisemeLexicon.findCurated('blue_balloon')!;
    final redHat = PhoneticVisemeLexicon.findCurated('red_hat')!;
    final redBalloon = PhoneticVisemeLexicon.findCurated('red_balloon')!;
    final blackHat = PhoneticVisemeLexicon.findCurated('black_hat')!;
    final yellowBalloon = PhoneticVisemeLexicon.findCurated('yellow_balloon')!;
    final greenHat = PhoneticVisemeLexicon.findCurated('green_hat')!;

    return List.unmodifiable([
      CombinatorialChallenge(
        target: blueBalloon,
        options: [blueBalloon, redHat, redBalloon],
        promptEn: 'Is it a blue balloon or a red hat?',
      ),
      CombinatorialChallenge(
        target: redHat,
        options: [redHat, blackHat, blueBalloon],
        promptEn: 'Is it a red hat or a black hat?',
      ),
      CombinatorialChallenge(
        target: redBalloon,
        options: [redBalloon, yellowBalloon, redHat],
        promptEn: 'Is it a red balloon or a red hat?',
      ),
      CombinatorialChallenge(
        target: blackHat,
        options: [blackHat, greenHat, blueBalloon],
        promptEn: 'Is it a black hat or a green hat?',
      ),
    ]);
  }
}
