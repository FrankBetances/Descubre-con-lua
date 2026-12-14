import 'package:flutter/foundation.dart';

import '../../core/audio/voice_id.dart';
import '../../core/localization/app_language.dart';
import '../../core/localization/localized_string.dart';

/// Posturas articulatorias clave soportadas por [MouthVisemeWidget].
enum VisemeState {
  neutralClosed(
    'neutral_closed',
    LocalizedString(gl: 'Repouso', es: 'Reposo'),
  ),
  bilabialPress(
    'bilabial_press',
    LocalizedString(
        gl: 'Beizos xuntos (/p, b, m/)', es: 'Labios juntos (/p, b, m/)'),
  ),
  roundedTight(
    'rounded_tight',
    LocalizedString(
        gl: 'Beizos redondeados (/uː, əʊ, w/)',
        es: 'Labios redondeados (/uː, əʊ, w/)'),
  ),
  roundedOpen(
    'rounded_open',
    LocalizedString(gl: 'Redondo aberto (/ɔː/)', es: 'Redondo abierto (/ɔː/)'),
  ),
  spreadSmile(
    'spread_smile',
    LocalizedString(
        gl: 'Sorriso estendido (/iː, ɪ/)', es: 'Sonrisa extendida (/iː, ɪ/)'),
  ),
  openWide(
    'open_wide',
    LocalizedString(
        gl: 'Boca aberta (/ɑː, æ, ʌ/)', es: 'Boca abierta (/ɑː, æ, ʌ/)'),
  ),
  labiodentalDental(
    'labiodental_dental',
    LocalizedString(
        gl: 'Beizo e dentes (/f, v, θ/)', es: 'Labio y dientes (/f, v, θ/)'),
  );

  final String code;
  final LocalizedString label;

  const VisemeState(this.code, this.label);

  static VisemeState fromCode(String raw) {
    final normalized = raw.trim().toLowerCase();
    for (final state in VisemeState.values) {
      if (state.code == normalized || state.name.toLowerCase() == normalized) {
        return state;
      }
    }
    return VisemeState.neutralClosed;
  }
}

/// Fotograma temporal de un visema asociado a la articulación de una palabra.
@immutable
class VisemeFrame {
  final VisemeState state;
  final int durationMs;
  final String phonemeHint;

  const VisemeFrame({
    required this.state,
    required this.durationMs,
    this.phonemeHint = '',
  });

  /// Duración ajustada a la velocidad de reproducción (`1.0x` o `0.7x`).
  int durationForSpeed(double speed) {
    final clamped = speed.clamp(0.5, 2.0);
    return (durationMs / clamped).round().clamp(60, 4000);
  }

  factory VisemeFrame.fromJson(Map<String, dynamic> json) => VisemeFrame(
        state: VisemeState.fromCode(json['state']?.toString() ?? ''),
        durationMs: (json['durationMs'] as num?)?.toInt() ?? 180,
        phonemeHint: json['phonemeHint']?.toString() ?? '',
      );

  Map<String, dynamic> toJson() => {
        'state': state.code,
        'durationMs': durationMs,
        if (phonemeHint.isNotEmpty) 'phonemeHint': phonemeHint,
      };

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is VisemeFrame &&
          runtimeType == other.runtimeType &&
          state == other.state &&
          durationMs == other.durationMs &&
          phonemeHint == other.phonemeHint;

  @override
  int get hashCode => Object.hash(state, durationMs, phonemeHint);
}

/// Rutinas diarias a las que se vinculan los campos semánticos y cápsulas.
enum DailyRoutine {
  mealtime(
    'mealtime',
    LocalizedString(gl: 'Comida', es: 'Comida'),
  ),
  bedtime(
    'bedtime',
    LocalizedString(gl: 'Antes de durmir', es: 'Antes de dormir'),
  ),
  playtime(
    'playtime',
    LocalizedString(gl: 'Tempo de xogo', es: 'Tiempo de juego'),
  ),
  homeEnvironment(
    'home_environment',
    LocalizedString(gl: 'Na casa', es: 'En casa'),
  );

  final String code;
  final LocalizedString label;

  const DailyRoutine(this.code, this.label);

  static DailyRoutine fromCode(String raw) {
    final normalized = raw.trim().toLowerCase();
    for (final routine in DailyRoutine.values) {
      if (routine.code == normalized ||
          routine.name.toLowerCase() == normalized) {
        return routine;
      }
    }
    return DailyRoutine.playtime;
  }
}

/// Modelo léxico ampliado con pronunciación figurada bilingüe (ES/GL),
/// secuencia de visemas labiales, campo semántico y rutina cotidiana.
@immutable
class WordItem {
  final String id;
  final String word;
  final String voiceText;
  final LocalizedString meaning;
  final String phoneticEs;
  final String phoneticGl;
  final List<VisemeFrame> visemeSequence;
  final String semanticTopic;
  final DailyRoutine dailyRoutine;
  final String? laminaKey;
  final LocalizedString? tprGesture;
  final String? oppositeWordId;
  final String? colorKey;
  final String? nounKey;

  const WordItem({
    required this.id,
    required this.word,
    String? voiceText,
    required this.meaning,
    required this.phoneticEs,
    required this.phoneticGl,
    required this.visemeSequence,
    required this.semanticTopic,
    required this.dailyRoutine,
    this.laminaKey,
    this.tprGesture,
    this.oppositeWordId,
    this.colorKey,
    this.nounKey,
  }) : voiceText = voiceText ?? word;

  /// Transcripción figurada adaptada al idioma activo de la app (`GL` o `ES`).
  String phoneticFor(AppLanguage language) =>
      language == AppLanguage.gl ? phoneticGl : phoneticEs;

  /// Ruta local de audio offline derivada exactamente de [voiceText].
  String get audioAssetPath =>
      voiceAssetPath(estiloIngles(voiceText), voiceText, AppLanguage.en);

  /// Candidatos de audio ordenados por preferencia (incluyendo variantes
  /// `child` / `slow` / `tutor` y respaldo de la palabra aislada).
  List<String> get audioAssetCandidates {
    final seen = <String>{};
    final out = <String>[];
    void addFor(String raw) {
      if (raw.trim().isEmpty) return;
      for (final p in voiceAssetCandidates(
        estiloIngles(raw, paraNeno: true),
        raw,
        AppLanguage.en,
      )) {
        if (seen.add(p)) out.add(p);
      }
    }

    final primary = audioAssetPath;
    if (seen.add(primary)) out.add(primary);
    addFor(voiceText);
    if (word.trim() != voiceText.trim()) {
      addFor(word);
    }
    if (nounKey != null && nounKey!.trim().isNotEmpty) {
      addFor(nounKey!);
    }
    if (colorKey != null && colorKey!.trim().isNotEmpty) {
      addFor(colorKey!);
    }
    return List.unmodifiable(out);
  }

  /// Duración total de la secuencia de visemas a una velocidad dada.
  int totalVisemeDurationMs({double speed = 1.0}) => visemeSequence.fold<int>(
        0,
        (total, frame) => total + frame.durationForSpeed(speed),
      );

  WordItem copyWith({
    String? id,
    String? word,
    String? voiceText,
    LocalizedString? meaning,
    String? phoneticEs,
    String? phoneticGl,
    List<VisemeFrame>? visemeSequence,
    String? semanticTopic,
    DailyRoutine? dailyRoutine,
    String? laminaKey,
    LocalizedString? tprGesture,
    String? oppositeWordId,
    String? colorKey,
    String? nounKey,
  }) =>
      WordItem(
        id: id ?? this.id,
        word: word ?? this.word,
        voiceText: voiceText ?? this.voiceText,
        meaning: meaning ?? this.meaning,
        phoneticEs: phoneticEs ?? this.phoneticEs,
        phoneticGl: phoneticGl ?? this.phoneticGl,
        visemeSequence: visemeSequence ?? this.visemeSequence,
        semanticTopic: semanticTopic ?? this.semanticTopic,
        dailyRoutine: dailyRoutine ?? this.dailyRoutine,
        laminaKey: laminaKey ?? this.laminaKey,
        tprGesture: tprGesture ?? this.tprGesture,
        oppositeWordId: oppositeWordId ?? this.oppositeWordId,
        colorKey: colorKey ?? this.colorKey,
        nounKey: nounKey ?? this.nounKey,
      );

  factory WordItem.fromJson(Map<String, dynamic> json) {
    final rawVisemes = json['visemeSequence'] as List? ?? const [];
    return WordItem(
      id: json['id']?.toString() ?? '',
      word: json['word']?.toString() ?? '',
      voiceText: json['voiceText']?.toString(),
      meaning: LocalizedString.fromJson(
        Map<String, dynamic>.from(json['meaning'] as Map? ?? const {}),
      ),
      phoneticEs: json['phoneticEs']?.toString() ?? '',
      phoneticGl: json['phoneticGl']?.toString() ?? '',
      visemeSequence: List.unmodifiable([
        for (final v in rawVisemes)
          if (v is Map) VisemeFrame.fromJson(Map<String, dynamic>.from(v)),
      ]),
      semanticTopic: json['semanticTopic']?.toString() ?? 'general',
      dailyRoutine: DailyRoutine.fromCode(
        json['dailyRoutine']?.toString() ?? 'playtime',
      ),
      laminaKey: json['laminaKey']?.toString(),
      tprGesture: json['tprGesture'] is Map
          ? LocalizedString.fromJson(
              Map<String, dynamic>.from(json['tprGesture'] as Map),
            )
          : null,
      oppositeWordId: json['oppositeWordId']?.toString(),
      colorKey: json['colorKey']?.toString(),
      nounKey: json['nounKey']?.toString(),
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'word': word,
        if (voiceText != word) 'voiceText': voiceText,
        'meaning': meaning.toJson(),
        'phoneticEs': phoneticEs,
        'phoneticGl': phoneticGl,
        'visemeSequence': [for (final v in visemeSequence) v.toJson()],
        'semanticTopic': semanticTopic,
        'dailyRoutine': dailyRoutine.code,
        if (laminaKey != null) 'laminaKey': laminaKey,
        if (tprGesture != null) 'tprGesture': tprGesture!.toJson(),
        if (oppositeWordId != null) 'oppositeWordId': oppositeWordId,
        if (colorKey != null) 'colorKey': colorKey,
        if (nounKey != null) 'nounKey': nounKey,
      };

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is WordItem &&
          runtimeType == other.runtimeType &&
          id == other.id &&
          word == other.word &&
          voiceText == other.voiceText &&
          meaning == other.meaning &&
          phoneticEs == other.phoneticEs &&
          phoneticGl == other.phoneticGl &&
          listEquals(visemeSequence, other.visemeSequence) &&
          semanticTopic == other.semanticTopic &&
          dailyRoutine == other.dailyRoutine &&
          laminaKey == other.laminaKey &&
          tprGesture == other.tprGesture &&
          oppositeWordId == other.oppositeWordId &&
          colorKey == other.colorKey &&
          nounKey == other.nounKey;

  @override
  int get hashCode => Object.hash(
        id,
        word,
        voiceText,
        meaning,
        phoneticEs,
        phoneticGl,
        Object.hashAll(visemeSequence),
        semanticTopic,
        dailyRoutine,
        laminaKey,
        tprGesture,
        oppositeWordId,
        colorKey,
        nounKey,
      );
}
