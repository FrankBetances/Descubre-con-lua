import 'package:flutter/foundation.dart';

import 'local_store.dart';

/// Puntuación observada polo adulto (1..4) para unha palabra ou bloque.
@immutable
class AbilityScore {
  final int comprehension;
  final int repetition;

  /// Día en formato `YYYY-MM-DD`, sempre sen hora nin milisegundos.
  final String updatedDay;

  const AbilityScore({
    required this.comprehension,
    required this.repetition,
    required this.updatedDay,
  });

  factory AbilityScore.fromJson(Map<String, dynamic> json) => AbilityScore(
        comprehension:
            ((json['comprehension'] as num?)?.toInt() ?? 1).clamp(1, 4),
        repetition: ((json['repetition'] as num?)?.toInt() ?? 1).clamp(1, 4),
        updatedDay: AbilityRatingStore.formatDayOnly(
          json['updatedDay']?.toString(),
        ),
      );

  Map<String, dynamic> toJson() => {
        'comprehension': comprehension.clamp(1, 4),
        'repetition': repetition.clamp(1, 4),
        'updatedDay': updatedDay,
      };
}

/// Rexistro dun peche de cápsula coa escala visual de comprensión e repetición.
@immutable
class CapsuleRatingEntry {
  final String capsuleId;
  final int comprehension;
  final int repetition;
  final String day;
  final List<String> words;

  const CapsuleRatingEntry({
    required this.capsuleId,
    required this.comprehension,
    required this.repetition,
    required this.day,
    required this.words,
  });

  factory CapsuleRatingEntry.fromJson(Map<String, dynamic> json) =>
      CapsuleRatingEntry(
        capsuleId: json['capsuleId']?.toString() ?? '',
        comprehension:
            ((json['comprehension'] as num?)?.toInt() ?? 1).clamp(1, 4),
        repetition: ((json['repetition'] as num?)?.toInt() ?? 1).clamp(1, 4),
        day: AbilityRatingStore.formatDayOnly(json['day']?.toString()),
        words: List.unmodifiable([
          for (final w in (json['words'] as List? ?? const []))
            w.toString().trim().toLowerCase(),
        ]),
      );

  Map<String, dynamic> toJson() => {
        'capsuleId': capsuleId,
        'comprehension': comprehension.clamp(1, 4),
        'repetition': repetition.clamp(1, 4),
        'day': day,
        'words': words,
      };
}

/// Almacenamento local 100 % offline das puntuacións visuais (1..4) de
/// comprensión e repetición/expresión.
///
/// Privacidade estrita:
/// - 0 datos persoais identificativos (sen nomes, sen idade exacta, sen IDs de dispositivo).
/// - 0 horas nin timestamps en milisegundos (só datas `YYYY-MM-DD`).
/// - Garde separado en `ability_ratings.json` para non alterar o esquema
///   vixiado de `criancas.json`, `user_progress.json` nin `premios.json`.
class AbilityRatingStore extends ChangeNotifier {
  static const String defaultFileName = 'ability_ratings.json';

  static AbilityRatingStore Function() crear = () => AbilityRatingStore();

  final LocalStore? _store;
  final Map<String, AbilityScore> _wordScores = {};
  final List<CapsuleRatingEntry> _entries = [];
  bool _loaded = false;

  AbilityRatingStore({LocalStore? store})
      : _store = store ?? LocalStore(fileName: defaultFileName);

  AbilityRatingStore.enMemoria() : _store = null {
    _loaded = true;
  }

  bool get loaded => _loaded;
  Map<String, AbilityScore> get wordScores => Map.unmodifiable(_wordScores);
  List<CapsuleRatingEntry> get entries => List.unmodifiable(_entries);

  static String dayString(DateTime date) {
    final y = date.year.toString().padLeft(4, '0');
    final m = date.month.toString().padLeft(2, '0');
    final d = date.day.toString().padLeft(2, '0');
    return '$y-$m-$d';
  }

  static String formatDayOnly(String? raw) {
    if (raw != null && raw.length >= 10) {
      final candidate = raw.substring(0, 10);
      if (RegExp(r'^\d{4}-\d{2}-\d{2}$').hasMatch(candidate)) {
        return candidate;
      }
    }
    return dayString(DateTime.now());
  }

  static String normalizeWordKey(String word) =>
      word.trim().toLowerCase().replaceAll(RegExp(r'\s+'), ' ');

  Future<void> cargar() async {
    final store = _store;
    if (store == null) {
      _loaded = true;
      notifyListeners();
      return;
    }
    final raw = await store.read();
    _wordScores.clear();
    _entries.clear();
    if (raw != null) {
      final rawWords = raw['wordScores'];
      if (rawWords is Map) {
        for (final entry in rawWords.entries) {
          if (entry.value is Map) {
            _wordScores[normalizeWordKey(entry.key.toString())] =
                AbilityScore.fromJson(
              Map<String, dynamic>.from(entry.value as Map),
            );
          }
        }
      }
      final rawEntries = raw['entries'];
      if (rawEntries is List) {
        for (final item in rawEntries) {
          if (item is Map) {
            _entries.add(
              CapsuleRatingEntry.fromJson(Map<String, dynamic>.from(item)),
            );
          }
        }
      }
    }
    _loaded = true;
    notifyListeners();
  }

  AbilityScore? scoreForWord(String word) =>
      _wordScores[normalizeWordKey(word)];

  bool completedToday(String capsuleId, DateTime day) {
    final targetDay = dayString(day);
    return _entries.any(
      (e) => e.capsuleId == capsuleId && e.day == targetDay,
    );
  }

  Future<void> saveRating({
    required String capsuleId,
    required List<String> words,
    required int comprehension,
    required int repetition,
    DateTime? day,
  }) async {
    final c = comprehension.clamp(1, 4);
    final r = repetition.clamp(1, 4);
    final cleanDay = dayString(day ?? DateTime.now());
    final normalizedWords = [
      for (final w in words)
        if (normalizeWordKey(w).isNotEmpty) normalizeWordKey(w),
    ];

    for (final key in normalizedWords) {
      _wordScores[key] = AbilityScore(
        comprehension: c,
        repetition: r,
        updatedDay: cleanDay,
      );
    }

    _entries.add(
      CapsuleRatingEntry(
        capsuleId: capsuleId,
        comprehension: c,
        repetition: r,
        day: cleanDay,
        words: List.unmodifiable(normalizedWords),
      ),
    );
    notifyListeners();
    await _persist();
  }

  Future<void> _persist() async {
    final store = _store;
    if (store == null) return;
    await store.write({
      'wordScores': {
        for (final e in _wordScores.entries) e.key: e.value.toJson(),
      },
      'entries': [for (final e in _entries) e.toJson()],
    });
  }
}
