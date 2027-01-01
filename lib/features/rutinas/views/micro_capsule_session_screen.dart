import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../../../data/models/progresion_model.dart';
import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/repetir_ingles.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/lua_pixel.dart';
import '../../../core/curriculum/escenas.dart';
import '../../../core/curriculum/planificador_franxas.dart';
import '../../../core/curriculum/tpr_importance_repetition_engine.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/localization/significados.dart';
import '../../../core/storage/ability_rating_store.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../core/widgets/session_countdown_timer.dart';
import '../../../core/widgets/toca_e_celebra.dart';
import '../../../core/widgets/word_phonetic_card.dart';
import '../../../data/models/tpr_curriculum_scheduler.dart';
import '../../../data/models/word_item_model.dart';
import '../../criancas/criancas_store.dart';
import '../widgets/visual_ability_rating_scale.dart';

/// As tres micro-cápsulas intradía de 5 minutos en contextos distintos usando
/// as mesmas palabras activas do día (`activeDailyWords`).
enum MicroCapsuleType {
  activeTpr,
  dailyRoutine,
  bedtimeStory,
}

/// Tiempos mínimos por microinteracción de la sesión diaria de 5 minutos
/// (O-20261216-1, Paso 1.4). Cada constante fija el tiempo pedagógico mínimo
/// antes de habilitar el avance manual; la pausa de espera nunca avanza sola.
class DailySessionTimings {
  DailySessionTimings._();

  /// Saludo de Lúa y presentación del fenómeno STEAM del mes (calma y foco).
  static const int greetingSteamSeconds = 20;

  /// Escucha del modelo de voz en inglés de una palabra nueva.
  static const int newWordAudioSeconds = 6;

  /// Observación del visema articulatorio y apoyo fonético.
  static const int newWordPhoneticSeconds = 7;

  /// Ejecución del gesto físico TPR con el niño.
  static const int newWordTprSeconds = 8;

  /// Pausa obligatoria de espera tras pregunta de Lúa (>= 5 s, sin avance automático).
  static const int luaWaitPauseSeconds = 5;

  /// Juego activo de reconocimiento de 3 opciones con Lúa.
  static const int newWordRecognitionSeconds = 8;

  /// Primera microinteracción de repaso: escucha + gesto TPR.
  static const int reviewTprSeconds = 8;

  /// Segunda microinteracción de repaso: pausa de espera (>= 5 s) + reconocimiento.
  static const int reviewRecognitionSeconds = 10;

  /// Cada pregunta de la cadena de la escena (O-20261216-2): se oye en
  /// inglés, se espera y el niño toca la lámina o lo hace con el cuerpo.
  static const int sceneQuestionSeconds = 10;

  /// Cada página del mini cuento / canción con las palabras del día (3 × 20 = 60 s).
  static const int storyPageSeconds = 20;

  /// Despedida de Lúa celebrando el premio ganado por el niño.
  static const int farewellAwardSeconds = 15;

  /// Duración mínima real de actividad (4 min) y tope estricto (5 min).
  static const int minSessionSeconds = 240;
  static const int targetFillSeconds = 255;
  static const int maxSessionSeconds = 300;

  /// O-20261221-8: lo que puede ampliarse la sesión con las dominadas.
  static const int maxExtensionSeconds = 120;
}

/// Tipos de paso dentro de la sesión guiada de 5 minutos.
enum DailySessionStepKind {
  greetingSteam,
  newWordAudio,
  newWordPhonetic,
  newWordTpr,
  newWordWaitPause,
  newWordRecognition,
  reviewTpr,
  reviewRecognition,

  /// Pregunta encadenada de la escena de la semana (O-20261216-2).
  sceneQuestion,
  storyOrSongPage,
  farewellAward,
}

/// Un paso concreto de la sesión diaria guiada con Lúa.
class DailySessionStep {
  final DailySessionStepKind kind;
  final int minSeconds;
  final WordItem? word;
  final TprWord? tprWord;
  final List<WordItem> options;
  final int pageIndex;
  final bool isReview;

  /// O-20261221-8: repaso de una palabra dominada que va en la ampliación de
  /// la sesión, hasta 2 minutos más.
  final bool isExtension;

  /// O-20270101-1: la única pregunta de una palabra que ya sabe.
  final bool isCheck;

  /// Solo en [DailySessionStepKind.sceneQuestion]: la escena y su pregunta.
  final EscenaSemana? escena;
  final PreguntaEscena? pregunta;

  /// Número de la pregunta dentro de la cadena (1, 2, 3…).
  final int numeroPregunta;

  const DailySessionStep({
    required this.kind,
    required this.minSeconds,
    this.word,
    this.tprWord,
    this.options = const [],
    this.pageIndex = 0,
    this.isReview = false,
    this.isExtension = false,
    this.isCheck = false,
    this.escena,
    this.pregunta,
    this.numeroPregunta = 0,
  });

  /// Paso con imágenes que se tocan. O-20261224-1: tocar no es requisito para
  /// seguir.
  bool get tocaImaxe =>
      ((kind == DailySessionStepKind.newWordRecognition ||
              kind == DailySessionStepKind.reviewRecognition) &&
          options.isNotEmpty) ||
      (kind == DailySessionStepKind.sceneQuestion &&
          ((pregunta?.esToca ?? false) ||
              (pregunta?.palabras
                      .any((k) => escena?.palabras[k]?.lamina != null) ??
                  false)));
}

/// Construye la secuencia completa de pasos de una sesión diaria real de
/// entre 4 y 5 minutos (240–300 s), completando con repasos de prioritarias y
/// frecuentes o con el mini cuento/canción si las palabras previstas no llenan
/// los 4 minutos mínimos.
class DailySessionBuilder {
  DailySessionBuilder._();

  /// [senRepetir]: las que la familia ha apartado y las que ya están guardadas.
  /// No se presentan ni rellenan huecos; su escena sigue entera.
  static List<DailySessionStep> build({
    required String cursoId,
    required List<WordItem> activeDailyWords,
    CursoTpr? cursoTpr,
    HomeDailySessionPlan? homePlan,
    EscenaSemana? escena,
    List<EscenaSemana> escenasPrevias = const [],
    Set<String> senRepetir = const {},
  }) {
    final steps = <DailySessionStep>[];
    var totalSeconds = 0;

    void addStep(DailySessionStep step) {
      steps.add(step);
      totalSeconds += step.minSeconds;
    }

    // 1. Saludo de Lúa + STEAM del mes (20 s)
    addStep(
      const DailySessionStep(
        kind: DailySessionStepKind.greetingSteam,
        minSeconds: DailySessionTimings.greetingSteamSeconds,
      ),
    );

    final newEntries = <({WordItem item, TprWord? tpr})>[];
    final reviewEntries = <({WordItem item, TprWord? tpr})>[];
    final extensionEntries = <({WordItem item, TprWord? tpr})>[];
    final checkEntries = <({WordItem item, TprWord? tpr})>[];
    final usedIds = <String>{};

    TprWord? tprDe(String id) {
      for (final e in homePlan?.allEntries ?? const <HomeSessionWordEntry>[]) {
        if (e.word.id == id) return e.word;
      }
      for (final m in cursoTpr?.meses ?? const <MesTpr>[]) {
        for (final s in m.semanas) {
          for (final w in s.palabras) {
            if (w.id == id) return w;
          }
        }
      }
      return null;
    }

    // O-20261216-2: con escena, la palabra nueva del día es su centro y todo
    // lo demás cuelga de ella en la cadena de preguntas.
    final centroEscena = escena?.palabras[escena.centro];
    if (centroEscena != null) {
      usedIds.add(centroEscena.id);
      if (!senRepetir.contains(centroEscena.id)) {
        final banco = tprDe(centroEscena.id);
        final tpr = banco == null ? null : centroEscena.noSeuSentido(banco);
        newEntries.add(
            (item: tpr?.toWordItem() ?? centroEscena.toWordItem(), tpr: tpr));
      }
      for (final p in escena!.palabras.values) {
        usedIds.add(p.id);
      }
    }

    if (homePlan != null) {
      for (final e in homePlan.newWords) {
        if (usedIds.add(e.word.id)) {
          // Con escena, las que ocupan un hueco libre entran en corto.
          (centroEscena != null ? reviewEntries : newEntries)
              .add((item: e.word.toWordItem(), tpr: e.word));
        }
      }
      for (final e in homePlan.reviewWords) {
        if (e.isCheck) {
          usedIds.add(e.word.id);
          checkEntries.add((item: e.word.toWordItem(), tpr: e.word));
        } else if (e.isExtension) {
          if (usedIds.add(e.word.id)) {
            extensionEntries.add((item: e.word.toWordItem(), tpr: e.word));
          }
        } else if (usedIds.add(e.word.id)) {
          reviewEntries.add((item: e.word.toWordItem(), tpr: e.word));
        }
      }
    }

    if (newEntries.isEmpty && activeDailyWords.isNotEmpty && escena == null) {
      final capNew = (cursoId == 'curso_0_2' || cursoId == 'curso_2_3') ? 2 : 3;
      for (final w in activeDailyWords.take(capNew)) {
        if (usedIds.add(w.id)) {
          newEntries.add((item: w, tpr: null));
        }
      }
      for (final w in activeDailyWords.skip(capNew)) {
        if (usedIds.add(w.id)) {
          reviewEntries.add((item: w, tpr: null));
        }
      }
    }

    // Banco de distractores para el juego de reconocimiento (3 opciones)
    final pool = <WordItem>[
      for (final e in newEntries) e.item,
      for (final e in reviewEntries) e.item,
      for (final w in activeDailyWords) w,
    ];
    if (cursoTpr != null) {
      for (final m in cursoTpr.meses) {
        for (final s in m.semanas) {
          for (final w in s.palabras) {
            if (pool.length >= 24) break;
            if (!pool.any((p) => p.id == w.id)) {
              pool.add(w.toWordItem());
            }
          }
          if (pool.length >= 24) break;
        }
        if (pool.length >= 24) break;
      }
    }

    List<WordItem> buildOptions(WordItem target, int seed) {
      final distractors = <WordItem>[
        for (final w in pool)
          if (w.id != target.id &&
              w.word.toLowerCase() != target.word.toLowerCase())
            w,
      ];
      final picked = <WordItem>[target];
      for (var i = 0; i < distractors.length && picked.length < 3; i++) {
        final idx = (seed + i * 3) % distractors.length;
        final cand = distractors[idx];
        if (!picked.any((p) => p.id == cand.id)) {
          picked.add(cand);
        }
      }
      // Rotación determinista para que la correcta no esté siempre en posición 0
      if (picked.length == 3) {
        final shift = seed % 3;
        return [
          picked[(0 + shift) % 3],
          picked[(1 + shift) % 3],
          picked[(2 + shift) % 3],
        ];
      }
      return picked;
    }

    // 1b. O-20270101-1: lo que ya sabe, con una sola pregunta cada palabra.
    for (var i = 0; i < checkEntries.length; i++) {
      addStep(DailySessionStep(
        kind: DailySessionStepKind.reviewRecognition,
        minSeconds: DailySessionTimings.reviewRecognitionSeconds,
        word: checkEntries[i].item,
        tprWord: checkEntries[i].tpr,
        options: buildOptions(checkEntries[i].item, i + 5),
        isReview: true,
        isCheck: true,
      ));
    }

    // 2. Palabras nuevas: audio + visema/fonética + gesto TPR + pausa >=5s + reconocimiento
    for (var i = 0; i < newEntries.length; i++) {
      final e = newEntries[i];
      addStep(DailySessionStep(
        kind: DailySessionStepKind.newWordAudio,
        minSeconds: DailySessionTimings.newWordAudioSeconds,
        word: e.item,
        tprWord: e.tpr,
      ));
      addStep(DailySessionStep(
        kind: DailySessionStepKind.newWordPhonetic,
        minSeconds: DailySessionTimings.newWordPhoneticSeconds,
        word: e.item,
        tprWord: e.tpr,
      ));
      addStep(DailySessionStep(
        kind: DailySessionStepKind.newWordTpr,
        minSeconds: DailySessionTimings.newWordTprSeconds,
        word: e.item,
        tprWord: e.tpr,
      ));
      addStep(DailySessionStep(
        kind: DailySessionStepKind.newWordWaitPause,
        minSeconds: DailySessionTimings.luaWaitPauseSeconds,
        word: e.item,
        tprWord: e.tpr,
      ));
      addStep(DailySessionStep(
        kind: DailySessionStepKind.newWordRecognition,
        minSeconds: DailySessionTimings.newWordRecognitionSeconds,
        word: e.item,
        tprWord: e.tpr,
        options: buildOptions(e.item, i + 1),
      ));
    }

    // 2b. O-20261216-2: la cadena de preguntas de la escena, entera y en orden,
    //     y después dos preguntas de cada una de las dos escenas anteriores.
    if (escena != null) {
      var n = 0;
      for (final p in escena.cadena) {
        n++;
        addStep(DailySessionStep(
          kind: DailySessionStepKind.sceneQuestion,
          minSeconds: DailySessionTimings.sceneQuestionSeconds,
          escena: escena,
          pregunta: p,
          numeroPregunta: n,
        ));
      }
      for (final previa in escenasPrevias.take(2)) {
        final tocas = [
          for (final p in previa.cadena)
            if (p.esToca) p,
        ];
        var k = 0;
        for (final p in tocas.take(2)) {
          k++;
          addStep(DailySessionStep(
            kind: DailySessionStepKind.sceneQuestion,
            minSeconds: DailySessionTimings.sceneQuestionSeconds,
            escena: previa,
            pregunta: p,
            numeroPregunta: k,
            isReview: true,
          ));
        }
      }
    }

    // 3. Repasos: cada palabra con al menos 2 microinteracciones distintas
    //    (escucha + gesto TPR, y pausa de espera >=5s + reconocimiento activo).
    const reservedClosing = DailySessionTimings.storyPageSeconds * 3 +
        DailySessionTimings.farewellAwardSeconds; // 60 + 15 = 75 s

    void addReviewPair(({WordItem item, TprWord? tpr}) e, int seed,
        {bool isExtension = false}) {
      addStep(DailySessionStep(
        kind: DailySessionStepKind.reviewTpr,
        minSeconds: DailySessionTimings.reviewTprSeconds,
        word: e.item,
        tprWord: e.tpr,
        isReview: true,
        isExtension: isExtension,
      ));
      addStep(DailySessionStep(
        kind: DailySessionStepKind.reviewRecognition,
        minSeconds: DailySessionTimings.reviewRecognitionSeconds,
        word: e.item,
        tprWord: e.tpr,
        options: buildOptions(e.item, seed),
        isReview: true,
        isExtension: isExtension,
      ));
    }

    var reviewSeed = 11;
    for (final e in reviewEntries) {
      if (totalSeconds +
              DailySessionTimings.reviewTprSeconds +
              DailySessionTimings.reviewRecognitionSeconds +
              reservedClosing >
          DailySessionTimings.maxSessionSeconds - 10) {
        break;
      }
      addReviewPair(e, reviewSeed++);
    }

    // 4. Paso 1.5: si con las palabras previstas no se llega a 4 minutos,
    //    completamos con más repasos de prioritarias y frecuentes del curso.
    if (totalSeconds + reservedClosing <
            DailySessionTimings.targetFillSeconds &&
        cursoTpr != null) {
      final extras = <TprWord>[
        for (final m in cursoTpr.meses)
          for (final s in m.semanas)
            for (final w in s.palabras)
              if ((w.nivel == 'prioritaria' || w.nivel == 'frecuente') &&
                  !usedIds.contains(w.id) &&
                  !senRepetir.contains(w.id))
                w,
      ]..sort((a, b) {
          final na = a.nivel == 'prioritaria' ? 0 : 1;
          final nb = b.nivel == 'prioritaria' ? 0 : 1;
          if (na != nb) return na.compareTo(nb);
          return a.curriculumOrder.compareTo(b.curriculumOrder);
        });
      for (final w in extras) {
        if (totalSeconds + reservedClosing >=
            DailySessionTimings.targetFillSeconds) {
          break;
        }
        if (totalSeconds +
                DailySessionTimings.reviewTprSeconds +
                DailySessionTimings.reviewRecognitionSeconds +
                reservedClosing >
            DailySessionTimings.maxSessionSeconds - 10) {
          break;
        }
        usedIds.add(w.id);
        addReviewPair((item: w.toWordItem(), tpr: w), reviewSeed++);
      }
    }

    // 4b. O-20261221-8, Frank: «Se van eliminando cuando los padres lo
    //     consideren si no se amplia la sesion». Las dominadas que la familia
    //     no ha quitado y no caben amplían la sesión, hasta 2 minutos.
    var extensionSeconds = 0;
    for (final e in extensionEntries) {
      const par = DailySessionTimings.reviewTprSeconds +
          DailySessionTimings.reviewRecognitionSeconds;
      if (extensionSeconds + par > DailySessionTimings.maxExtensionSeconds) {
        break;
      }
      addReviewPair(e, reviewSeed++, isExtension: true);
      extensionSeconds += par;
    }

    // 5. Mini cuento o canción del día con las palabras activas (3 páginas = 60 s)
    final storyFocusList = <WordItem>[
      for (final e in newEntries) e.item,
      if (escena != null)
        for (final k in escena.satelites)
          if (escena.palabras[k] case final p?) p.toWordItem(),
      for (final e in reviewEntries) e.item,
      for (final w in activeDailyWords) w,
    ];
    for (var p = 0; p < 3; p++) {
      final focus = storyFocusList.isNotEmpty
          ? storyFocusList[p % storyFocusList.length]
          : null;
      addStep(DailySessionStep(
        kind: DailySessionStepKind.storyOrSongPage,
        minSeconds: DailySessionTimings.storyPageSeconds,
        word: focus,
        pageIndex: p,
      ));
    }

    // Si aún faltara tiempo (p. ej. sin cursoTpr cargado), añade rondas extra del
    // mini cuento/canción del día hasta superar los 240 s mínimos sin pasar de 300 s.
    var extraPage = 3;
    while (totalSeconds + DailySessionTimings.farewellAwardSeconds <
            DailySessionTimings.targetFillSeconds &&
        totalSeconds +
                DailySessionTimings.storyPageSeconds +
                DailySessionTimings.farewellAwardSeconds <=
            DailySessionTimings.maxSessionSeconds - 5) {
      final focus = storyFocusList.isNotEmpty
          ? storyFocusList[extraPage % storyFocusList.length]
          : null;
      addStep(DailySessionStep(
        kind: DailySessionStepKind.storyOrSongPage,
        minSeconds: DailySessionTimings.storyPageSeconds,
        word: focus,
        pageIndex: extraPage % 3,
      ));
      extraPage++;
    }

    // 6. Despedida de Lúa con el premio del niño (15 s)
    addStep(
      const DailySessionStep(
        kind: DailySessionStepKind.farewellAward,
        minSeconds: DailySessionTimings.farewellAwardSeconds,
      ),
    );

    return List.unmodifiable(steps);
  }
}

/// Pantalla de sesión diaria guiada de 5 minutos (`300s`) con Lúa:
/// - Temporizador global de 5 minutos que manda: al llegar a `00:00` Lúa cierra
///   automáticamente la sesión y lo pendiente pasa a la sesión siguiente.
/// - Secuencia estructurada: saludo + STEAM del mes, palabras nuevas (audio,
///   visema/fonética, gesto TPR, pausa de espera >= 5 s sin avance automático y
///   reconocimiento), repasos (>= 2 microinteracciones c/u), mini cuento/canción
///   y despedida con el premio del niño.
/// - Cierre con `VisualAbilityRatingScale` que registra el progreso en `criancas.json`.
class MicroCapsuleSessionScreen extends StatefulWidget {
  final MicroCapsuleType type;
  final String cursoId;
  final int? ageMonths;
  final List<WordItem> activeDailyWords;
  final AppLanguage language;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final OfflineAudioService? audioService;
  final AbilityRatingStore? abilityStore;
  final CriancasStore? criancasStore;
  final String? crianzaId;
  final CursoTpr? cursoTpr;
  final HomeDailySessionPlan? homeSessionPlan;
  final SessionCountdownController? timerController;
  final DateTime? now;
  final String? steamTitle;

  /// O-20261216-2: la escena de esta semana y las anteriores (para repasar).
  final EscenaSemana? escena;
  final List<EscenaSemana> escenasPrevias;

  const MicroCapsuleSessionScreen({
    super.key,
    required this.type,
    required this.cursoId,
    required this.activeDailyWords,
    required this.language,
    this.ageMonths,
    this.onLanguageChanged,
    this.audioService,
    this.abilityStore,
    this.criancasStore,
    this.crianzaId,
    this.cursoTpr,
    this.homeSessionPlan,
    this.timerController,
    this.now,
    this.steamTitle,
    this.escena,
    this.escenasPrevias = const [],
  });

  @override
  State<MicroCapsuleSessionScreen> createState() =>
      _MicroCapsuleSessionScreenState();
}

class _MicroCapsuleSessionScreenState extends State<MicroCapsuleSessionScreen> {
  late AppLanguage _language = widget.language;
  late final SessionCountdownController _timerController;
  late final bool _ownsTimerController;
  late final List<DailySessionStep> _steps;

  int get _dominadasAmpliadas => _steps
      .where((s) => s.isExtension && s.kind == DailySessionStepKind.reviewTpr)
      .length;

  Timer? _stepTimer;
  int _stepIndex = 0;
  int _stepRemainingSeconds = 0;
  bool _showRating = false;
  bool _timedOut = false;
  bool _ratingSubmitted = false;
  final Set<String> _completedWordIds = <String>{};

  /// O-20261224-1: las imágenes encontradas, para felicitar al final.
  final List<OpcionToca> _acertos = [];

  /// O-20270101-1: por palabra, si hoy la encontró a la primera. Decide si
  /// hace falta repetirla; de cada toque no se guarda nada más.
  final Map<String, bool> _aPrimeira = {};

  /// Entre tres imágenes o más; entre dos, el azar pesa demasiado.
  ValueChanged<bool>? _anotarToque(String? id, int opcions) =>
      id == null || opcions < 3
          ? null
          : (ben) => _aPrimeira[id] = (_aPrimeira[id] ?? true) && ben;

  /// Las que han salido en la sesión: solo esas cuentan como repetidas.
  Set<String> get _mostradas => {
        for (final s in _steps) ...[
          if (s.word case final w?
              when s.kind != DailySessionStepKind.storyOrSongPage)
            w.id,
          if (s.escena case final e? when !s.isReview)
            for (final p in e.palabras.values) p.id,
        ],
      };

  Set<String> get _senRepetir {
    final id = widget.crianzaId;
    final perfil = id == null ? null : widget.criancasStore?.repeticionDe(id);
    if (perfil == null) return const {};
    bool fora(String en, String wid) =>
        perfil.eApartada(en) ||
        switch (perfil.marcas[ChildRepetitionProfile.clave(en)]) {
          2 => true,
          0 => false,
          _ => switch (perfil.progressFor(wid).masteryStage) {
              WordMasteryStage.checking || WordMasteryStage.mastered => true,
              _ => false,
            },
        };
    return {
      for (final m in widget.cursoTpr?.meses ?? const <MesTpr>[])
        for (final s in m.semanas)
          for (final w in s.palabras)
            if (fora(w.en, w.id)) w.id,
      for (final p in widget.escena?.palabras.values ?? const <PalabraEscena>[])
        if (fora(p.en, p.id)) p.id,
    };
  }

  @override
  void initState() {
    super.initState();
    _ownsTimerController = widget.timerController == null;
    _timerController = widget.timerController ??
        SessionCountdownController(
          initialDuration:
              const Duration(seconds: DailySessionTimings.maxSessionSeconds),
          extensionDuration: const Duration(seconds: 120),
          autoStart: true,
        );
    _timerController.addListener(_onGlobalTimerChanged);

    _steps = DailySessionBuilder.build(
      cursoId: widget.cursoId,
      activeDailyWords: widget.activeDailyWords,
      cursoTpr: widget.cursoTpr,
      homePlan: widget.homeSessionPlan,
      // R-3569: cada día de lunes a jueves, la escena con las palabras de ese día.
      escena: widget.escena?.paraElDia((widget.now ?? DateTime.now()).weekday),
      escenasPrevias: widget.escenasPrevias,
      senRepetir: _senRepetir,
    );
    // O-20261221-8: con repasos de dominadas que no caben, la sesión se amplía.
    if (_steps.any((s) => s.isExtension)) {
      _timerController.extendOnce();
    }
    _startStep(0);
  }

  void _onGlobalTimerChanged() {
    if (!mounted) return;
    // El temporizador manda (Paso 1.6): al llegar a 5 minutos (00:00), Lúa
    // cierra la sesión aunque queden actividades; lo que falta pasa a la siguiente.
    if (_timerController.isExpired && !_showRating) {
      _stepTimer?.cancel();
      setState(() {
        _timedOut = true;
        _showRating = true;
      });
    } else if (_timedOut &&
        _showRating &&
        !_ratingSubmitted &&
        _timerController.isRunning) {
      // «+2 min para acabar»: la sesión sigue en el paso en el que estaba.
      setState(() {
        _timedOut = false;
        _showRating = false;
      });
      _contarPaso();
    }
  }

  void _startStep(int index) {
    _stepTimer?.cancel();
    _stepIndex = index;
    _stepRemainingSeconds =
        index < _steps.length ? _steps[index].minSeconds : 0;
    _contarPaso();
  }

  void _contarPaso() {
    _stepTimer?.cancel();
    if (_stepRemainingSeconds > 0) {
      _stepTimer = Timer.periodic(const Duration(seconds: 1), (_) {
        if (!mounted || _showRating) return;
        if (!_timerController.isRunning) return;
        if (_stepRemainingSeconds > 0) {
          setState(() {
            _stepRemainingSeconds--;
          });
        }
        if (_stepRemainingSeconds <= 0) {
          _stepTimer?.cancel();
        }
      });
    }
  }

  @override
  void didUpdateWidget(MicroCapsuleSessionScreen oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.language != widget.language) {
      _language = widget.language;
    }
  }

  void _changeLanguage(AppLanguage lang) {
    setState(() => _language = lang);
    widget.onLanguageChanged?.call(lang);
  }

  void _openRating({bool timedOut = false}) {
    _stepTimer?.cancel();
    _timerController.pause();
    setState(() {
      _timedOut = timedOut;
      _showRating = true;
    });
  }

  void _advanceStep() {
    final current = _steps[_stepIndex];
    if (current.word != null &&
        (current.kind == DailySessionStepKind.newWordRecognition ||
            current.kind == DailySessionStepKind.reviewRecognition)) {
      _completedWordIds.add(current.word!.id);
    }
    if (_stepIndex + 1 < _steps.length) {
      setState(() {
        _startStep(_stepIndex + 1);
      });
    } else {
      _openRating();
    }
  }

  bool get _canAdvanceCurrentStep {
    if (_stepIndex >= _steps.length) return true;
    return _stepRemainingSeconds <= 0;
  }

  String _titleFor(AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    return switch (widget.type) {
      MicroCapsuleType.activeTpr => isGl
          ? 'Sesión con Lúa · Xogo TPR (5 min)'
          : 'Sesión con Lúa · Juego TPR (5 min)',
      MicroCapsuleType.dailyRoutine => isGl
          ? 'Sesión con Lúa · Rutina cotiá (5 min)'
          : 'Sesión con Lúa · Rutina cotidiana (5 min)',
      MicroCapsuleType.bedtimeStory => isGl
          ? 'Sesión con Lúa · Conto do día (5 min)'
          : 'Sesión con Lúa · Cuento del día (5 min)',
    };
  }

  String get _capsuleId => switch (widget.type) {
        MicroCapsuleType.activeTpr => 'capsula_1_tpr',
        MicroCapsuleType.dailyRoutine => 'capsula_2_rutina',
        MicroCapsuleType.bedtimeStory => 'capsula_3_conto',
      };

  String _steamFinal(AppLanguage lang) {
    final daEscena = widget.escena?.steam?.resolve(lang).trim() ?? '';
    return daEscena.isNotEmpty ? daEscena : _steamSubtitle(lang);
  }

  /// Una imagen por lámina: la misma palabra puede llegar por la escena y por
  /// el reconocimiento con ids distintos.
  List<OpcionToca> get _acertosSenRepetir {
    final vistas = <String>{};
    return [
      for (final o in _acertos)
        if (vistas.add(o.lamina ?? o.id)) o,
    ];
  }

  String _steamSubtitle(AppLanguage lang) {
    final custom = widget.steamTitle?.trim();
    if (custom != null && custom.isNotEmpty) return custom;
    final temaEscena = widget.escena?.tema.resolve(lang);
    final steamEscena = widget.escena?.steam?.resolve(lang);
    if (temaEscena != null && temaEscena.isNotEmpty) {
      return steamEscena == null || steamEscena.isEmpty
          ? temaEscena
          : '$steamEscena · ${lang == AppLanguage.gl ? 'escena' : 'escena'}: $temaEscena';
    }
    final now = widget.now ?? DateTime.now();
    final meses = widget.cursoTpr?.meses;
    final mes = meses == null || meses.isEmpty
        ? null
        : meses.firstWhere(
            (m) => m.mesCalendario == ProgresionDoMes.semanaNatural(now).mes,
            orElse: () => meses.first,
          );
    final tema = mes?.semanas.firstOrNull?.tema.resolve(lang);
    if (tema != null && tema.isNotEmpty) return tema;
    return lang == AppLanguage.gl
        ? 'Exploración STEAM e linguaxe en movemento'
        : 'Exploración STEAM y lenguaje en movimiento';
  }

  @override
  void dispose() {
    _stepTimer?.cancel();
    _timerController.removeListener(_onGlobalTimerChanged);
    if (_ownsTimerController) {
      _timerController.dispose();
    }
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final lang = _language;
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final words = widget.activeDailyWords;
    final currentStep =
        _stepIndex < _steps.length ? _steps[_stepIndex] : _steps.last;

    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: _titleFor(lang),
        language: lang,
        onLanguageChanged: _changeLanguage,
      ),
      body: SafeArea(
        // Con otra clave la lista del final empieza arriba: la felicitación se
        // ve antes que la valoración (O-20261224-1).
        key: ValueKey(_showRating),
        child: ListView(
          key: const Key('micro_capsule_session_list'),
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 28),
          children: [
            if (!_showRating) ...[
              SessionCountdownTimer(
                language: lang,
                audioService: widget.audioService,
                controller: _timerController,
                onFinishAndRate: () => _openRating(timedOut: true),
              ),
              const SizedBox(height: 10),
              _StepProgressHeader(
                stepIndex: _stepIndex,
                totalSteps: _steps.length,
                step: currentStep,
                remainingSeconds: _stepRemainingSeconds,
                language: lang,
              ),
              const SizedBox(height: 12),
              _buildStepBody(currentStep, lang),
              const SizedBox(height: 14),
              Semantics(
                button: true,
                label: _nextButtonLabel(currentStep, lang),
                child: FilledButton.icon(
                  key: const Key('session_step_next'),
                  onPressed: _canAdvanceCurrentStep ? _advanceStep : null,
                  style: FilledButton.styleFrom(
                    backgroundColor: AppTheme.tinta,
                    foregroundColor: Colors.white,
                    minimumSize: const Size(double.infinity, AppTheme.touchMin),
                  ),
                  icon: Icon(
                    _stepIndex + 1 == _steps.length
                        ? Icons.emoji_events_rounded
                        : Icons.arrow_forward_rounded,
                  ),
                  label: Text(
                    _nextButtonLabel(currentStep, lang),
                    style: const TextStyle(
                      fontSize: 15.5,
                      fontWeight: FontWeight.w800,
                    ),
                  ),
                ),
              ),
              const SizedBox(height: 10),
              Semantics(
                button: true,
                label: isGl
                    ? 'Rematar sesión e valorar'
                    : 'Terminar sesión y valorar',
                child: OutlinedButton.icon(
                  key: const Key('capsule_finish_now'),
                  onPressed: () => _openRating(),
                  style: OutlinedButton.styleFrom(
                    foregroundColor: acento,
                    side: BorderSide(color: acento.withAlpha(140)),
                    minimumSize: const Size(double.infinity, AppTheme.touchMin),
                  ),
                  icon: const Icon(Icons.check_circle_outline_rounded),
                  label: Text(
                    isGl
                        ? 'Rematar sesión e valorar'
                        : 'Terminar sesión y valorar',
                    style: const TextStyle(
                      fontSize: 14.5,
                      fontWeight: FontWeight.w700,
                    ),
                  ),
                ),
              ),
            ] else ...[
              if (_timedOut)
                Container(
                  key: const Key('session_timeout_banner'),
                  margin: const EdgeInsets.only(bottom: 12),
                  padding: const EdgeInsets.all(14),
                  decoration: BoxDecoration(
                    color: context.acentoTint,
                    borderRadius: BorderRadius.circular(AppTheme.radiusCard),
                    border: Border.all(color: acento.withAlpha(90)),
                  ),
                  child: Text(
                    isGl
                        ? 'Chegamos aos 5 minutos con Lúa. O que faltaba queda gardado para a próxima sesión.'
                        : 'Llegamos a los 5 minutos con Lúa. Lo que faltaba queda guardado para la próxima sesión.',
                    style: const TextStyle(
                      fontSize: 14.5,
                      fontWeight: FontWeight.w700,
                      color: AppTheme.textPrimary,
                      height: 1.35,
                    ),
                  ),
                ),
              if (_steps.any((s) => s.tocaImaxe)) ...[
                FelicitacionAcertos(
                  acertos: _acertosSenRepetir,
                  language: lang,
                  steam: _steamFinal(lang),
                  // Una sola fiesta a la vez: sin confeti bajo el aviso de
                  // tiempo cumplido, ni al salir la celebración de guardar.
                  confeti: !_ratingSubmitted &&
                      (ModalRoute.of(context)?.isCurrent ?? true),
                ),
                const SizedBox(height: 12),
              ],
              VisualAbilityRatingScale(
                language: lang,
                capsuleId: _capsuleId,
                words: [
                  for (final w in words)
                    if (_completedWordIds.isEmpty ||
                        _completedWordIds.contains(w.id))
                      w.id,
                ],
                store: widget.abilityStore,
                now: widget.now,
                onSubmitted: (comp, rep) {
                  setState(() => _ratingSubmitted = true);
                  final cStore = widget.criancasStore;
                  final cId = widget.crianzaId;
                  final curso = widget.cursoTpr;
                  if (cStore != null && cId != null && curso != null) {
                    final agora = widget.now ?? DateTime.now();
                    final fullPlan = widget.homeSessionPlan ??
                        PlanificadorFranxas.planDoDia(
                          curso: curso,
                          profile: cStore.repeticionDe(cId),
                          dia: PlanificadorFranxas.dia(agora),
                        );
                    // Si expiró el temporizador, solo se registran las palabras
                    // completadas; las demás pasan a la siguiente sesión.
                    final completadas =
                        _timedOut && _completedWordIds.isNotEmpty
                            ? {..._completedWordIds}
                            : _mostradas;
                    final needsHelp = comp <= 2;
                    cStore.rexistrarSesionRepeticion(
                      cId,
                      fullPlan,
                      completadas: completadas,
                      needsHelpByWordId: {
                        for (final e in fullPlan.allEntries)
                          if (completadas.contains(e.word.id))
                            // Lo que hoy encontró solo no pide ayuda.
                            e.word.id:
                                needsHelp && _aPrimeira[e.word.id] != true,
                      },
                      acertos: {..._aPrimeira},
                      franxa: switch (widget.type) {
                        MicroCapsuleType.activeTpr => Franxa.libre,
                        MicroCapsuleType.dailyRoutine => Franxa.comida,
                        MicroCapsuleType.bedtimeStory => Franxa.banoNoche,
                      },
                      agora: agora,
                    );
                  }
                },
              ),
              if (_ratingSubmitted) ...[
                const SizedBox(height: 12),
                Semantics(
                  button: true,
                  label: isGl ? 'Volver a Hoxe' : 'Volver a Hoy',
                  child: OutlinedButton.icon(
                    key: const Key('capsule_rating_done'),
                    onPressed: () => Navigator.of(context).maybePop(),
                    style: OutlinedButton.styleFrom(
                      foregroundColor: acento,
                      side: BorderSide(color: acento),
                      minimumSize: const Size(
                        double.infinity,
                        AppTheme.touchMin,
                      ),
                    ),
                    icon: const Icon(Icons.arrow_back_rounded),
                    label: Text(
                      isGl ? 'Volver a Hoxe' : 'Volver a Hoy',
                      style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                ),
              ],
            ],
          ],
        ),
      ),
    );
  }

  /// O-20261216-2: una pregunta de la cadena. Se oye en inglés, la persona
  /// adulta lee lo que significa, espera y el niño toca una de las tres
  /// láminas o lo hace con el cuerpo y toca la suya.
  Widget _buildSceneQuestion(DailySessionStep step, AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final escena = step.escena!;
    final p = step.pregunta!;
    final tema = escena.tema.resolve(lang);
    final etiqueta = step.isReview
        ? (isGl ? 'REPASO · $tema' : 'REPASO · $tema')
        : (isGl
            ? 'ESCENA · $tema · ${step.numeroPregunta} de ${escena.cadena.length}'
            : 'ESCENA · $tema · ${step.numeroPregunta} de ${escena.cadena.length}');

    // O-20261224-1: con el cuerpo también se tocan sus láminas, sin respuesta.
    final opciones = [
      for (final clave in p.esToca ? p.opciones : p.palabras)
        if (escena.palabras[clave] case final w?)
          if (p.esToca || w.lamina != null)
            OpcionToca(
              id: clave,
              en: w.en,
              significado: w.significado,
              lamina: w.lamina,
            ),
    ];

    return _SessionCard(
      key: Key('step_sceneQuestion_${escena.id}_p${step.numeroPregunta}'
          '${step.isReview ? '_repaso' : ''}'),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            etiqueta,
            style: TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.7,
              color: acento,
            ),
          ),
          const SizedBox(height: 8),
          Text(
            p.en,
            key: const Key('escena_pregunta_en'),
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 21,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
              height: 1.25,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            p.significado.resolve(lang),
            style: const TextStyle(
              fontSize: 14.5,
              fontStyle: FontStyle.italic,
              color: AppTheme.textSecondary,
              height: 1.35,
            ),
          ),
          const SizedBox(height: 10),
          BotonEscuchar(
            audioService: widget.audioService,
            texto: p.en,
            language: AppLanguage.en,
            interfaz: lang,
            style: estiloIngles(p.en, paraNeno: true),
            significado: p.significado,
            conVozLenta: true,
          ),
          const SizedBox(height: 12),
          if (opciones.isNotEmpty)
            TocaECelebra(
              preguntaId: '${escena.id}/p${step.numeroPregunta}'
                  '${step.isReview ? '/repaso' : ''}',
              opciones: opciones,
              respuesta: p.esToca ? p.respuesta : null,
              // Con una o dos, del tamaño de las de tocar.
              columnas: 3,
              language: lang,
              audioService: widget.audioService,
              onAcerto: _acertos.add,
              onPrimeiroToque: _anotarToque(
                  escena.palabras[p.respuesta]?.id, opciones.length),
              onRepetir: widget.audioService == null
                  ? null
                  : () => repetirEnIngles(widget.audioService, p.en),
              prefixoClave: 'escena_opcion',
            ),
          const SizedBox(height: 10),
          Text(
            p.esToca
                ? (isGl
                    ? 'Le a pregunta en inglés, espera 5 segundos e deixa que o neno toque a imaxe.'
                    : 'Lee la pregunta en inglés, espera 5 segundos y deja que el niño toque la imagen.')
                : (isGl
                        ? 'Facédeo xuntos co corpo ou buscádeo pola casa. Espera 5 segundos sen axudar.'
                        : 'Hacedlo juntos con el cuerpo o buscadlo por la casa. Espera 5 segundos sin ayudar.') +
                    (opciones.isEmpty
                        ? ''
                        : isGl
                            ? ' Tamén pode tocar a imaxe.'
                            : ' También puede tocar la imagen.'),
            key: const Key('escena_guia_adulto'),
            textAlign: TextAlign.center,
            style: TextStyle(
              fontSize: 13.5,
              fontWeight: FontWeight.w700,
              color: acento,
              height: 1.35,
            ),
          ),
        ],
      ),
    );
  }

  String _nextButtonLabel(DailySessionStep step, AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    if (_stepRemainingSeconds > 0) {
      if (step.kind == DailySessionStepKind.newWordWaitPause) {
        return isGl
            ? 'Espera ao neno (${_stepRemainingSeconds}s)...'
            : 'Espera al niño (${_stepRemainingSeconds}s)...';
      }
      return isGl
          ? 'Continúa en ${_stepRemainingSeconds}s'
          : 'Continúa en ${_stepRemainingSeconds}s';
    }
    if (_stepIndex + 1 == _steps.length) {
      return isGl ? 'Completar e valorar' : 'Completar y valorar';
    }
    return isGl ? 'Seguinte paso' : 'Siguiente paso';
  }

  OpcionToca _opcionDe(WordItem w) {
    String significado(AppLanguage l) {
      final propio = w.meaning.resolve(l).trim();
      if (propio.isNotEmpty) return propio;
      return Significados.de(w.word)?.resolve(l) ?? w.word;
    }

    return OpcionToca(
      id: w.id,
      en: w.word,
      significado: LocalizedString(
        gl: significado(AppLanguage.gl),
        es: significado(AppLanguage.es),
      ),
      lamina: w.laminaKey,
    );
  }

  Widget _buildStepBody(DailySessionStep step, AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final word = step.word;
    final tprAction = step.tprWord?.tprAction.resolve(lang) ?? '';

    switch (step.kind) {
      case DailySessionStepKind.greetingSteam:
        return _SessionCard(
          key: const Key('step_greeting_steam'),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const Center(child: LuaPixel(pose: LuaPose.sit, size: 84)),
              const SizedBox(height: 10),
              Text(
                isGl ? 'OLA! SON LÚA' : '¡HOLA! SOY LÚA',
                textAlign: TextAlign.center,
                style: TextStyle(
                  fontSize: 12.5,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.8,
                  color: acento,
                ),
              ),
              const SizedBox(height: 6),
              Text(
                isGl
                    ? 'Hoxe xogamos 5 minutos con inglés e pensamento STEAM.'
                    : 'Hoy jugamos 5 minutos con inglés y pensamiento STEAM.',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  fontFamily: AppTheme.fontTitulos,
                  fontSize: 19,
                  fontWeight: FontWeight.w800,
                  color: AppTheme.textPrimary,
                ),
              ),
              if (_dominadasAmpliadas > 0) ...[
                const SizedBox(height: 8),
                Text(
                  isGl
                      ? 'Hoxe saúdan $_dominadasAmpliadas palabras gardadas: a sesión amplíase ata 2 minutos.'
                      : 'Hoy saludan $_dominadasAmpliadas palabras guardadas: la sesión se amplía hasta 2 minutos.',
                  key: const Key('sesion_ampliada'),
                  textAlign: TextAlign.center,
                  style: const TextStyle(
                    fontSize: 14,
                    color: AppTheme.textSecondary,
                    height: 1.35,
                  ),
                ),
              ],
              const SizedBox(height: 10),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: context.acentoTint,
                  borderRadius: BorderRadius.circular(AppTheme.radiusField),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      isGl ? 'STEAM DO MES' : 'STEAM DEL MES',
                      style: TextStyle(
                        fontSize: 12,
                        fontWeight: FontWeight.w800,
                        letterSpacing: 0.7,
                        color: acento,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      _steamSubtitle(lang),
                      style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w700,
                        color: AppTheme.textPrimary,
                        height: 1.35,
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 10),
              _ActiveWordsBanner(
                words: widget.activeDailyWords,
                language: lang,
              ),
            ],
          ),
        );

      case DailySessionStepKind.newWordAudio:
      case DailySessionStepKind.newWordPhonetic:
        return _SessionCard(
          key: Key('step_${step.kind.name}_${word?.id ?? _stepIndex}'),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                step.kind == DailySessionStepKind.newWordAudio
                    ? (isGl
                        ? 'PALABRA NOVA · 1. ESCOITAR'
                        : 'PALABRA NUEVA · 1. ESCUCHAR')
                    : (isGl
                        ? 'PALABRA NOVA · 2. VISEMA E FONÉTICA'
                        : 'PALABRA NUEVA · 2. VISEMA Y FONÉTICA'),
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.7,
                  color: acento,
                ),
              ),
              const SizedBox(height: 6),
              Text(
                step.kind == DailySessionStepKind.newWordAudio
                    ? (isGl
                        ? 'Preme para escoitar a palabra clara dúas veces co teu neno.'
                        : 'Pulsa para escuchar la palabra clara dos veces con tu niño.')
                    : (isGl
                        ? 'Observa a boca e as sílabas mentres a pronunciades despacio.'
                        : 'Observa la boca y las sílabas mientras la pronunciáis despacio.'),
                style: const TextStyle(
                  fontSize: 14.5,
                  color: AppTheme.textSecondary,
                  height: 1.35,
                ),
              ),
              const SizedBox(height: 12),
              if (word != null)
                WordPhoneticCard(
                  wordItem: word,
                  language: lang,
                  audioService: widget.audioService,
                  showIllustration:
                      step.kind == DailySessionStepKind.newWordPhonetic,
                ),
            ],
          ),
        );

      case DailySessionStepKind.newWordTpr:
      case DailySessionStepKind.reviewTpr:
        final label = step.isReview
            ? (isGl
                ? 'REPASO · 1. ESCOITA E XESTO TPR'
                : 'REPASO · 1. ESCUCHA Y GESTO TPR')
            : (isGl
                ? 'PALABRA NOVA · 3. XESTO TPR'
                : 'PALABRA NUEVA · 3. GESTO TPR');
        return _SessionCard(
          key: Key('step_${step.kind.name}_${word?.id ?? _stepIndex}'),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                label,
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.7,
                  color: acento,
                ),
              ),
              const SizedBox(height: 8),
              if (word != null)
                WordPhoneticCard(
                  wordItem: word,
                  language: lang,
                  audioService: widget.audioService,
                  showIllustration: false,
                ),
              const SizedBox(height: 10),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: context.acentoTint,
                  borderRadius: BorderRadius.circular(AppTheme.radiusField),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      isGl
                          ? 'GESTO CO CORPO (TPR)'
                          : 'GESTO CON EL CUERPO (TPR)',
                      style: TextStyle(
                        fontSize: 12,
                        fontWeight: FontWeight.w800,
                        letterSpacing: 0.6,
                        color: acento,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      tprAction.isNotEmpty
                          ? tprAction
                          : (isGl
                              ? 'Fai o xesto da palabra mirando ao neno e repite «${word?.word ?? ''}».'
                              : 'Haz el gesto de la palabra mirando al niño y repite «${word?.word ?? ''}».'),
                      style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w600,
                        color: AppTheme.textPrimary,
                        height: 1.4,
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        );

      case DailySessionStepKind.newWordWaitPause:
        return _SessionCard(
          key: Key('step_wait_pause_${word?.id ?? _stepIndex}'),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const Center(child: LuaPixel(pose: LuaPose.sit, size: 72)),
              const SizedBox(height: 8),
              Text(
                isGl
                    ? 'PAUSA DE ESPERA DE LÚA (MÍN. ${DailySessionTimings.luaWaitPauseSeconds} S)'
                    : 'PAUSA DE ESPERA DE LÚA (MÍN. ${DailySessionTimings.luaWaitPauseSeconds} S)',
                textAlign: TextAlign.center,
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.7,
                  color: acento,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                isGl
                    ? 'Pregunta ao neno: «Onde está ${word?.word ?? ''}?» ou «Podes facer ${word?.word ?? ''}?». Espera en silencio polo menos ${DailySessionTimings.luaWaitPauseSeconds} segundos antes de tocar Seguinte.'
                    : 'Pregunta al niño: «¿Dónde está ${word?.word ?? ''}?» o «¿Puedes hacer ${word?.word ?? ''}?». Espera en silencio al menos ${DailySessionTimings.luaWaitPauseSeconds} segundos antes de tocar Siguiente.',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  fontSize: 15.5,
                  color: AppTheme.textPrimary,
                  height: 1.45,
                ),
              ),
              const SizedBox(height: 10),
              Text(
                _stepRemainingSeconds > 0
                    ? (isGl
                        ? 'Tempo de espera: ${_stepRemainingSeconds}s (non avanza só)'
                        : 'Tiempo de espera: ${_stepRemainingSeconds}s (no avanza solo)')
                    : (isGl
                        ? 'Pausa completada. Toca Seguinte cando o neno responda.'
                        : 'Pausa completada. Toca Siguiente cuando el niño responda.'),
                textAlign: TextAlign.center,
                style: TextStyle(
                  fontSize: 13.5,
                  fontWeight: FontWeight.w800,
                  color: _stepRemainingSeconds > 0
                      ? AppTheme.textSecondary
                      : acento,
                ),
              ),
            ],
          ),
        );

      case DailySessionStepKind.newWordRecognition:
      case DailySessionStepKind.reviewRecognition:
        final target = word;
        return _SessionCard(
          key: Key('step_${step.kind.name}_${target?.id ?? _stepIndex}'),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                step.isCheck
                    ? (isGl
                        ? 'LÚA PREGUNTA · SÁBEA XA?'
                        : 'LÚA PREGUNTA · ¿YA LA SABE?')
                    : step.isReview
                        ? (isGl
                            ? 'REPASO · 2. PAUSA E RECOÑECEMENTO'
                            : 'REPASO · 2. PAUSA Y RECONOCIMIENTO')
                        : (isGl
                            ? 'PALABRA NOVA · 5. XOGO CON LÚA'
                            : 'PALABRA NUEVA · 5. JUEGO CON LÚA'),
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.7,
                  color: acento,
                ),
              ),
              const SizedBox(height: 6),
              Text(
                isGl
                    ? 'Di «${target?.word ?? ''}» e deixa 5 segundos de espera para que o neno sinale a resposta:'
                    : 'Di «${target?.word ?? ''}» y deja 5 segundos de espera para que el niño señale la respuesta:',
                style: const TextStyle(
                  fontSize: 15,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.textPrimary,
                  height: 1.35,
                ),
              ),
              const SizedBox(height: 4),
              if (target != null)
                TocaECelebra(
                  preguntaId: '${step.kind.name}/${target.id}/$_stepIndex',
                  opciones: [
                    for (final opt in step.options) _opcionDe(opt),
                  ],
                  respuesta: target.id,
                  language: lang,
                  audioService: widget.audioService,
                  onAcerto: _acertos.add,
                  onPrimeiroToque: _anotarToque(target.id, step.options.length),
                  onRepetir: widget.audioService == null
                      ? null
                      : () => playWordItemAudio(
                            audioService: widget.audioService!,
                            wordItem: target,
                            speed: 1.0,
                            bundle: DefaultAssetBundle.of(context),
                          ),
                  prefixoClave: 'session_choice',
                  conPalabra: true,
                ),
              // Lo que significan, para la persona adulta: las tres por igual,
              // sin señalar la respuesta.
              Wrap(
                key: const Key('session_choice_significados'),
                alignment: WrapAlignment.center,
                spacing: 14,
                runSpacing: 4,
                children: [
                  for (final opt in step.options)
                    Text(
                      '${opt.word} · ${_opcionDe(opt).significado.resolve(lang)}',
                      style: const TextStyle(
                        fontSize: 13.5,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                ],
              ),
            ],
          ),
        );

      case DailySessionStepKind.sceneQuestion:
        return _buildSceneQuestion(step, lang);

      case DailySessionStepKind.storyOrSongPage:
        final words = widget.activeDailyWords;
        final w0 = words.isNotEmpty ? words[0].word : 'hello';
        final w1 = words.length > 1 ? words[1].word : w0;
        final w2 = words.length > 2 ? words[2].word : w1;
        final pageIdx = step.pageIndex.clamp(0, 2);
        final titles = [
          isGl ? 'Mini conto · Páxina 1 de 3' : 'Mini cuento · Página 1 de 3',
          isGl ? 'Mini conto · Páxina 2 de 3' : 'Mini cuento · Página 2 de 3',
          isGl ? 'Mini conto · Páxina 3 de 3' : 'Mini cuento · Página 3 de 3',
        ];
        final texts = [
          isGl
              ? 'Lúa esperta curiosa e mira ao seu arredor: «$w0»! Fai o xesto co neno e repite amodo.'
              : 'Lúa despierta curiosa y mira a su alrededor: «$w0»! Haz el gesto con el niño y repite despacio.',
          isGl
              ? 'No xogo STEAM de hoxe (${_steamSubtitle(lang)}), Lúa atopa «$w1» e convida o neno a descubrilo xuntos.'
              : 'En el juego STEAM de hoy (${_steamSubtitle(lang)}), Lúa encuentra «$w1» e invita al niño a descubrirlo juntos.',
          isGl
              ? 'Ao rematar a aventura, Lúa canta con ritmo suave: «$w0», «$w1» e «$w2». Moi ben feito!'
              : 'Al terminar la aventura, Lúa canta con ritmo suave: «$w0», «$w1» y «$w2». ¡Muy bien hecho!',
        ];
        return _SessionCard(
          key: Key('step_story_page_$pageIdx'),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              ClipRRect(
                borderRadius: BorderRadius.circular(AppTheme.radiusField),
                child: SizedBox(
                  height: 110,
                  child: CustomPaint(
                    painter: _BedtimeLuaScenePainter(pageIndex: pageIdx),
                  ),
                ),
              ),
              const SizedBox(height: 10),
              Text(
                titles[pageIdx],
                style: TextStyle(
                  fontSize: 12.5,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.6,
                  color: acento,
                ),
              ),
              const SizedBox(height: 6),
              Text(
                texts[pageIdx],
                key: const Key('bedtime_story_text'),
                style: const TextStyle(
                  fontSize: 16,
                  color: AppTheme.textPrimary,
                  height: 1.45,
                ),
              ),
              if (word != null) ...[
                const SizedBox(height: 10),
                WordPhoneticCard(
                  wordItem: word,
                  language: lang,
                  audioService: widget.audioService,
                  showIllustration: false,
                ),
              ],
            ],
          ),
        );

      case DailySessionStepKind.farewellAward:
        return _SessionCard(
          key: const Key('step_farewell_award'),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const Center(child: LuaPixel(pose: LuaPose.sit, size: 92)),
              const SizedBox(height: 10),
              Text(
                isGl
                    ? 'PREMIO DE LÚA PARA O NENO'
                    : 'PREMIO DE LÚA PARA EL NIÑO',
                textAlign: TextAlign.center,
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.8,
                  color: acento,
                ),
              ),
              const SizedBox(height: 6),
              Text(
                isGl
                    ? 'Fantástico! Completastes os 5 minutos con Lúa.'
                    : '¡Fantástico! Completasteis los 5 minutos con Lúa.',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  fontFamily: AppTheme.fontTitulos,
                  fontSize: 19,
                  fontWeight: FontWeight.w800,
                  color: AppTheme.textPrimary,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                isGl
                    ? 'Celebra o esforzo cun abrazo e garda a valoración da sesión para axustar os repasos de mañá.'
                    : 'Celebra el esfuerzo con un abrazo y guarda la valoración de la sesión para ajustar los repasos de mañana.',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  fontSize: 14.5,
                  color: AppTheme.textSecondary,
                  height: 1.4,
                ),
              ),
            ],
          ),
        );
    }
  }
}

class _StepProgressHeader extends StatelessWidget {
  final int stepIndex;
  final int totalSteps;
  final DailySessionStep step;
  final int remainingSeconds;
  final AppLanguage language;

  const _StepProgressHeader({
    required this.stepIndex,
    required this.totalSteps,
    required this.step,
    required this.remainingSeconds,
    required this.language,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;
    final progress = (stepIndex + 1) / math.max(1, totalSteps);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Wrap(
          alignment: WrapAlignment.spaceBetween,
          runSpacing: 4,
          spacing: 8,
          children: [
            Text(
              isGl
                  ? 'Paso ${stepIndex + 1} de $totalSteps'
                  : 'Paso ${stepIndex + 1} de $totalSteps',
              style: TextStyle(
                fontSize: 13,
                fontWeight: FontWeight.w800,
                color: acento,
              ),
            ),
            Text(
              remainingSeconds > 0
                  ? (isGl
                      ? 'Mínimo do paso: ${remainingSeconds}s'
                      : 'Mínimo del paso: ${remainingSeconds}s')
                  : (isGl ? 'Listo para seguir' : 'Listo para seguir'),
              style: const TextStyle(
                fontSize: 12.5,
                fontWeight: FontWeight.w700,
                color: AppTheme.textSecondary,
              ),
            ),
          ],
        ),
        const SizedBox(height: 6),
        ClipRRect(
          borderRadius: BorderRadius.circular(6),
          child: LinearProgressIndicator(
            value: progress,
            minHeight: 7,
            backgroundColor: AppTheme.border,
            valueColor: AlwaysStoppedAnimation<Color>(acento),
          ),
        ),
      ],
    );
  }
}

class _SessionCard extends StatelessWidget {
  final Widget child;

  const _SessionCard({super.key, required this.child});

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: AppTheme.border),
      ),
      child: child,
    );
  }
}

class _ActiveWordsBanner extends StatelessWidget {
  final List<WordItem> words;
  final AppLanguage language;

  const _ActiveWordsBanner({
    required this.words,
    required this.language,
  });

  @override
  Widget build(BuildContext context) {
    if (words.isEmpty) return const SizedBox.shrink();
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;

    return Container(
      key: const Key('capsule_active_words_banner'),
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: acento.withAlpha(65)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            isGl
                ? 'PALABRAS ACTIVAS DE HOXE (${words.length})'
                : 'PALABRAS ACTIVAS DE HOY (${words.length})',
            style: TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.7,
              color: acento,
            ),
          ),
          const SizedBox(height: 6),
          Wrap(
            spacing: 6,
            runSpacing: 6,
            children: [
              for (final w in words)
                Builder(
                  builder: (context) {
                    final rawMeaning = w.meaning.resolve(language).trim();
                    final meaning = rawMeaning.isNotEmpty
                        ? rawMeaning
                        : (Significados.de(w.word)?.resolve(language) ?? '');
                    return Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 10,
                        vertical: 5,
                      ),
                      decoration: BoxDecoration(
                        color: Color.alphaBlend(
                          acento.withAlpha(18),
                          Colors.white,
                        ),
                        borderRadius: BorderRadius.circular(10),
                        border: Border.all(color: acento.withAlpha(55)),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          Text(
                            '${w.word} [${w.phoneticFor(language)}]',
                            style: const TextStyle(
                              fontSize: 14,
                              fontWeight: FontWeight.w700,
                              color: AppTheme.textPrimary,
                              height: 1.15,
                            ),
                          ),
                          if (meaning.isNotEmpty)
                            Text(
                              meaning,
                              style: const TextStyle(
                                fontSize: 13.5,
                                color: AppTheme.textSecondary,
                                height: 1.15,
                              ),
                            ),
                        ],
                      ),
                    );
                  },
                ),
            ],
          ),
        ],
      ),
    );
  }
}

class _BedtimeLuaScenePainter extends CustomPainter {
  final int pageIndex;

  const _BedtimeLuaScenePainter({required this.pageIndex});

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;

    final sky = Paint()
      ..color = pageIndex == 2
          ? const Color(0xFF1F2B47)
          : (pageIndex == 1
              ? const Color(0xFF2B4162)
              : const Color(0xFF385A7C));
    canvas.drawRect(Rect.fromLTWH(0, 0, w, h), sky);

    final moon = Paint()..color = const Color(0xFFFFF4C2);
    canvas.drawCircle(Offset(w * 0.18, h * 0.28), 16, moon);

    final star = Paint()..color = const Color(0xFFFFF9DF);
    for (final pt in [
      Offset(w * 0.42, h * 0.22),
      Offset(w * 0.65, h * 0.18),
      Offset(w * 0.82, h * 0.30),
    ]) {
      canvas.drawCircle(pt, 2.5, star);
    }

    final floor = Paint()..color = const Color(0xFF5D7896);
    canvas.drawRect(Rect.fromLTWH(0, h * 0.72, w, h * 0.28), floor);

    final lua = Paint()..color = const Color(0xFFF3B34C);
    final cx = w * (0.34 + pageIndex * 0.16);
    final cy = h * 0.64;
    canvas.drawCircle(Offset(cx, cy), 14, lua);
    final ear = Path()
      ..moveTo(cx - 11, cy - 8)
      ..lineTo(cx - 5, cy - 20)
      ..lineTo(cx, cy - 11)
      ..close();
    final earR = Path()
      ..moveTo(cx + 11, cy - 8)
      ..lineTo(cx + 5, cy - 20)
      ..lineTo(cx, cy - 11)
      ..close();
    canvas.drawPath(ear, lua);
    canvas.drawPath(earR, lua);

    final eye = Paint()
      ..color = const Color(0xFF1D2433)
      ..strokeWidth = 2
      ..style = PaintingStyle.stroke;
    canvas.drawArc(
      Rect.fromCenter(center: Offset(cx - 5, cy - 1), width: 6, height: 4),
      0.1,
      2.9,
      false,
      eye,
    );
    canvas.drawArc(
      Rect.fromCenter(center: Offset(cx + 5, cy - 1), width: 6, height: 4),
      0.1,
      2.9,
      false,
      eye,
    );
  }

  @override
  bool shouldRepaint(covariant _BedtimeLuaScenePainter oldDelegate) =>
      oldDelegate.pageIndex != pageIndex;
}
