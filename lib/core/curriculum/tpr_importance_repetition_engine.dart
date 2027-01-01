import 'dart:math' as math;

import 'package:flutter/foundation.dart';

import '../../data/models/conto_dialogado_model.dart';
import '../../data/models/tpr_curriculum_scheduler.dart';
import 'planificador_franxas.dart';

/// Estado de dominio de una palabra en el motor de repetición por importancia.
enum WordMasteryStage {
  newWord('new'),
  learning('learning'),
  consolidating('consolidating'),

  /// O-20270101-1: ya la sabe y solo falta comprobarlo dos veces.
  checking('checking'),

  /// Guardada: deja de ocupar sitio y vuelve a saludar dos veces.
  mastered('mastered');

  final String code;
  const WordMasteryStage(this.code);

  static WordMasteryStage fromCode(String raw) {
    final norm = raw.trim().toLowerCase();
    for (final s in WordMasteryStage.values) {
      if (s.code == norm || s.name.toLowerCase() == norm) return s;
    }
    return WordMasteryStage.newWord;
  }
}

/// O-20270101-1: lo que la familia decide de cada palabra, a un toque.
enum EleccionPalabra { repite, lua, nonRepite }

/// Estado por palabra guardado en `criancas.json` (solo contadores enteros y
/// estado de dominio; cero fechas, cero horas y cero PII adicional).
@immutable
class WordImportanceProgress {
  final int exposureCount;
  final int sessionsSeen;
  final WordMasteryStage masteryStage;
  final int nextReviewSession;
  final int needsHelpCount;

  /// Días con acierto sin ayuda dentro del momento en que está: en práctica,
  /// los seguidos; en comprobación, las superadas; guardada, los saludos.
  final int acertos;

  static const Set<String> clavesJson = {
    'exposure_count',
    'sessions_seen',
    'mastery_stage',
    'next_review_session',
    'needs_help_count',
    'acertos',
  };

  const WordImportanceProgress({
    this.exposureCount = 0,
    this.sessionsSeen = 0,
    this.masteryStage = WordMasteryStage.newWord,
    this.nextReviewSession = 1,
    this.needsHelpCount = 0,
    this.acertos = 0,
  });

  bool get isActiveForConsolidation =>
      masteryStage == WordMasteryStage.learning ||
      masteryStage == WordMasteryStage.consolidating;

  WordImportanceProgress copyWith({
    int? exposureCount,
    int? sessionsSeen,
    WordMasteryStage? masteryStage,
    int? nextReviewSession,
    int? needsHelpCount,
    int? acertos,
  }) =>
      WordImportanceProgress(
        exposureCount: exposureCount ?? this.exposureCount,
        sessionsSeen: sessionsSeen ?? this.sessionsSeen,
        masteryStage: masteryStage ?? this.masteryStage,
        nextReviewSession: nextReviewSession ?? this.nextReviewSession,
        needsHelpCount: needsHelpCount ?? this.needsHelpCount,
        acertos: acertos ?? this.acertos,
      );

  factory WordImportanceProgress.fromJson(Map<String, dynamic> j) =>
      WordImportanceProgress(
        exposureCount:
            ((j['exposure_count'] as num?)?.toInt() ?? 0).clamp(0, 9999),
        sessionsSeen:
            ((j['sessions_seen'] as num?)?.toInt() ?? 0).clamp(0, 9999),
        masteryStage: WordMasteryStage.fromCode(
          j['mastery_stage']?.toString() ?? 'new',
        ),
        nextReviewSession:
            ((j['next_review_session'] as num?)?.toInt() ?? 1).clamp(1, 99999),
        needsHelpCount:
            ((j['needs_help_count'] as num?)?.toInt() ?? 0).clamp(0, 9999),
        acertos: ((j['acertos'] as num?)?.toInt() ?? 0).clamp(0, 9),
      );

  Map<String, dynamic> toJson() => {
        'exposure_count': exposureCount,
        'sessions_seen': sessionsSeen,
        'mastery_stage': masteryStage.code,
        'next_review_session': nextReviewSession,
        'needs_help_count': needsHelpCount,
        if (acertos > 0) 'acertos': acertos,
      };
}

/// Estado de repetición de un niño dentro de `criancas.json` (sin fechas ni horas).
@immutable
class ChildRepetitionProfile {
  final int sesion;
  final Map<String, WordImportanceProgress> palabras;

  /// O-20261218-1: palabras (en inglés, en minúsculas) que la familia eligió
  /// como las más importantes. Son las que se repiten hasta dominarlas.
  final Set<String> elegidas;

  /// O-20270101-1: las que la familia ha dicho que no se repitan. Siguen en su
  /// cuento, su escena y su lección.
  final Set<String> apartadas;

  /// O-20270101-1: lo último que la familia o el juego de entrada han dicho de
  /// una palabra (2, la dice; 1, la entiende; 0, todavía no) y que la sesión
  /// aún no ha recogido.
  final Map<String, int> marcas;

  /// O-20261226-2: lo que va hecho en el último día con alguna franja.
  final EstadoDia? hoxe;

  static const Set<String> clavesJson = {
    'sesion',
    'palabras',
    'elegidas',
    'apartadas',
    'marcas',
    'hoxe',
  };

  const ChildRepetitionProfile({
    this.sesion = 0,
    this.palabras = const {},
    this.elegidas = const {},
    this.apartadas = const {},
    this.marcas = const {},
    this.hoxe,
  });

  ChildRepetitionProfile copyWith({
    int? sesion,
    Map<String, WordImportanceProgress>? palabras,
    Set<String>? elegidas,
    Set<String>? apartadas,
    Map<String, int>? marcas,
    EstadoDia? hoxe,
  }) =>
      ChildRepetitionProfile(
        sesion: sesion ?? this.sesion,
        palabras: Map.unmodifiable(palabras ?? this.palabras),
        elegidas: Set.unmodifiable(elegidas ?? this.elegidas),
        apartadas: Set.unmodifiable(apartadas ?? this.apartadas),
        marcas: Map.unmodifiable(marcas ?? this.marcas),
        hoxe: hoxe ?? this.hoxe,
      );

  static String clave(String en) => en.trim().toLowerCase();

  bool eElegida(String en) => elegidas.contains(clave(en));

  bool eApartada(String en) => apartadas.contains(clave(en));

  EleccionPalabra eleccionDe(String en) => eElegida(en)
      ? EleccionPalabra.repite
      : eApartada(en)
          ? EleccionPalabra.nonRepite
          : EleccionPalabra.lua;

  /// Lo que la familia decide de una palabra. Solo cambia esa palabra.
  ChildRepetitionProfile conEleccion(String en, EleccionPalabra eleccion) {
    final k = clave(en);
    return copyWith(
      elegidas: {
        for (final x in elegidas)
          if (x != k) x,
        if (eleccion == EleccionPalabra.repite) k,
      },
      apartadas: {
        for (final x in apartadas)
          if (x != k) x,
        if (eleccion == EleccionPalabra.nonRepite) k,
      },
      // Pedir que se repita una que ya estaba guardada la trae de vuelta.
      marcas: eleccion == EleccionPalabra.repite && !eElegida(en)
          ? {...marcas, k: 0}
          : null,
    );
  }

  /// Marca o desmarca una palabra como importante para la familia.
  ChildRepetitionProfile conElegida(String en, bool importante) => conEleccion(
      en, importante ? EleccionPalabra.repite : EleccionPalabra.lua);

  /// Apunta lo que alguien ha visto: 2, la dice; 1, la entiende; 0, aún no.
  ChildRepetitionProfile conMarca(String en, int marca) =>
      copyWith(marcas: {...marcas, clave(en): marca.clamp(0, 2)});

  /// El momento de la palabra contando lo que la familia ha marcado.
  WordImportanceProgress estadoDe(TprWord w) {
    final base = progressFor(w.id);
    final sabida = base.masteryStage == WordMasteryStage.checking ||
        base.masteryStage == WordMasteryStage.mastered;
    switch (marcas[clave(w.en)]) {
      case 2 when !sabida:
        return base.copyWith(
          masteryStage: WordMasteryStage.checking,
          nextReviewSession: nextSessionIndex,
          acertos: 0,
        );
      case 1 when !sabida:
        return base.copyWith(
          masteryStage: base.masteryStage == WordMasteryStage.newWord
              ? WordMasteryStage.learning
              : null,
          nextReviewSession: base.masteryStage == WordMasteryStage.newWord
              ? nextSessionIndex
              : null,
          acertos: math.max(1, base.acertos),
        );
      case 0 when sabida:
        return base.copyWith(
          masteryStage: WordMasteryStage.learning,
          nextReviewSession: nextSessionIndex,
          acertos: 0,
        );
      default:
        return base;
    }
  }

  int get nextSessionIndex => sesion + 1;

  WordImportanceProgress progressFor(String wordId) =>
      palabras[wordId] ?? const WordImportanceProgress();

  factory ChildRepetitionProfile.fromJson(Object? raw) {
    if (raw is! Map) return const ChildRepetitionProfile();
    final sesion = ((raw['sesion'] as num?)?.toInt() ?? 0).clamp(0, 99999);
    final palabras = <String, WordImportanceProgress>{};
    final rawP = raw['palabras'];
    if (rawP is Map) {
      for (final e in rawP.entries) {
        if (e.value is Map) {
          palabras[e.key.toString()] = WordImportanceProgress.fromJson(
            Map<String, dynamic>.from(e.value as Map),
          );
        }
      }
    }
    Set<String> palabrasDe(Object? v) => Set.unmodifiable({
          if (v is List)
            for (final e in v)
              if (e is String && e.trim().isNotEmpty) clave(e),
        });
    final elegidas = palabrasDe(raw['elegidas']);
    final rawM = raw['marcas'];
    return ChildRepetitionProfile(
      sesion: sesion,
      palabras: Map.unmodifiable(palabras),
      elegidas: elegidas,
      apartadas: palabrasDe(raw['apartadas']).difference(elegidas),
      marcas: Map.unmodifiable({
        if (rawM is Map)
          for (final e in rawM.entries)
            if (e.value is int)
              clave(e.key.toString()): (e.value as int).clamp(0, 2),
      }),
      hoxe: EstadoDia.fromJson(raw['hoxe']),
    );
  }

  Map<String, dynamic> toJson() => {
        'sesion': sesion,
        'palabras': {
          for (final e in palabras.entries) e.key: e.value.toJson(),
        },
        if (elegidas.isNotEmpty) 'elegidas': (elegidas.toList()..sort()),
        if (apartadas.isNotEmpty) 'apartadas': (apartadas.toList()..sort()),
        'marcas': marcas,
        if (hoxe != null) 'hoxe': hoxe!.toJson(),
      };
}

/// Microinteracciones intra-sesión (3 a 4 exposiciones por palabra en casa).
enum HomeMicroInteraction {
  listenAudio(9),
  visemeOrPhonetics(8),
  tprGesture(10),
  recognitionGame(10);

  /// Segundos estimados por microinteracción (documentados para garantizar <= 300 s).
  final int seconds;
  const HomeMicroInteraction(this.seconds);
}

@immutable
class HomeSessionWordEntry {
  final TprWord word;
  final bool isNew;
  final bool isMaintenance;

  /// O-20261221-8: repaso mensual de una palabra dominada que no cabe en los
  /// 300 s y va en la ampliación de la sesión (hasta 2 minutos).
  final bool isExtension;

  /// O-20270101-1: solo se pregunta una vez, para comprobar que ya la sabe.
  final bool isCheck;
  final List<HomeMicroInteraction> interactions;
  final WordImportanceProgress previousState;

  const HomeSessionWordEntry({
    required this.word,
    required this.isNew,
    required this.interactions,
    required this.previousState,
    this.isMaintenance = false,
    this.isExtension = false,
    this.isCheck = false,
  });

  int get plannedExposures => interactions.length;

  int get estimatedSeconds => interactions.fold(0, (sum, i) => sum + i.seconds);
}

@immutable
class HomeDailySessionPlan {
  final int sessionIndex;
  final String cursoId;
  final List<HomeSessionWordEntry> newWords;
  final List<HomeSessionWordEntry> reviewWords;
  final int totalDueReviewsCount;

  const HomeDailySessionPlan({
    required this.sessionIndex,
    required this.cursoId,
    required this.newWords,
    required this.reviewWords,
    required this.totalDueReviewsCount,
  });

  List<HomeSessionWordEntry> get allEntries =>
      List.unmodifiable([...newWords, ...reviewWords]);

  int get estimatedDurationSeconds =>
      allEntries.fold(0, (sum, e) => sum + e.estimatedSeconds);

  /// Lo que ocupa la ampliación: solo repasos mensuales de dominadas.
  int get extensionSeconds => allEntries
      .where((e) => e.isExtension)
      .fold(0, (sum, e) => sum + e.estimatedSeconds);

  bool get isExtended => extensionSeconds > 0;

  /// Los cinco minutos de siempre, sin contar la ampliación.
  bool get fitsInFiveMinutes =>
      estimatedDurationSeconds - extensionSeconds <=
      TprImportanceRepetitionEngine.maxSessionSeconds;

  /// Con la ampliación, como mucho 300 + 120 s.
  bool get fitsWithExtension =>
      estimatedDurationSeconds <=
      TprImportanceRepetitionEngine.maxSessionSeconds +
          TprImportanceRepetitionEngine.maxExtensionSeconds;
}

/// Motor de repetición espaciada por importancia sobre `assets/content/tpr/`
/// (O-20261215-1, Paso 3).
class TprImportanceRepetitionEngine {
  TprImportanceRepetitionEngine._();

  /// Duración máxima de una sesión diaria en casa (5 minutos exactos).
  static const int maxSessionSeconds = 300;

  /// O-20261221-8, Frank: «Se van eliminando cuando los padres lo consideren
  /// si no se amplia la sesion». Las dominadas que la familia no quita y no
  /// caben en los 300 s amplían la sesión hasta 2 minutos.
  static const int maxExtensionSeconds = 120;

  /// O-20261221-8, Frank: «Tope de elegidas». Como mucho 40 palabras con
  /// estrella se aprenden a la vez; las demás esperan su turno y entran según
  /// se dominan las anteriores.
  static const int maxElegidasActivas = 40;

  /// Cuántas palabras con estrella se están aprendiendo ahora (empezadas y
  /// sin dominar).
  static int elegidasAprendiendo(
      CursoTpr curso, ChildRepetitionProfile profile) {
    var n = 0;
    final vistas = <String>{};
    for (final m in curso.meses) {
      for (final s in m.semanas) {
        for (final w in s.palabras) {
          if (!vistas.add(w.id) || !profile.eElegida(w.en)) continue;
          final st = profile.estadoDe(w);
          if (st.exposureCount > 0 && st.isActiveForConsolidation) {
            n++;
          }
        }
      }
    }
    return n;
  }

  /// Una elegida que aún no ha empezado y espera turno porque ya se aprenden
  /// [maxElegidasActivas].
  static bool elegidaEnEspera(
    TprWord w,
    ChildRepetitionProfile profile,
    int aprendiendo,
  ) =>
      profile.eElegida(w.en) &&
      profile.estadoDe(w).masteryStage == WordMasteryStage.newWord &&
      aprendiendo >= maxElegidasActivas;

  /// Cola total de repasos (activos y de mantenimiento) por encima de la cual
  /// no entran palabras nuevas del currículo: seis repasos en los 300 s más
  /// los cuatro de mantenimiento que caben en la ampliación de 120 s.
  static const int maxDueParaNuevasCurriculo = 10;

  /// Microinteracciones estándar (4 = 37 s) y compactas (3 = 29 s).
  static const List<HomeMicroInteraction> fourInteractions = [
    HomeMicroInteraction.listenAudio,
    HomeMicroInteraction.visemeOrPhonetics,
    HomeMicroInteraction.tprGesture,
    HomeMicroInteraction.recognitionGame,
  ];

  static const List<HomeMicroInteraction> threeInteractions = [
    HomeMicroInteraction.listenAudio,
    HomeMicroInteraction.tprGesture,
    HomeMicroInteraction.recognitionGame,
  ];

  /// Una comprobación es una sola pregunta (10 s).
  static const List<HomeMicroInteraction> checkInteractions = [
    HomeMicroInteraction.recognitionGame,
  ];

  /// O-20270101-1. Aciertos sin ayuda en días distintos para pasar a
  /// comprobación, y comprobaciones para guardarla. Dos, porque entre tres
  /// dibujos se acierta uno de cada tres por azar.
  static const int acertosParaComprobar = 2;
  static const int comprobacionsParaGardar = 2;

  /// La segunda comprobación, una semana después; los saludos de una guardada,
  /// al mes y a los tres meses. En sesiones, como el resto: un mes son 20.
  static const int segundaComprobacionGap = 5;
  static const int segundoSaudoGap = 40;
  static const int maxSaudos = 2;
  static const int maxComprobacionsPorSesion = 4;

  /// Elegidas de otras semanas que entran delante de la escena cada día.
  static const int maxElegidasDiante = 2;

  /// Reglas por nivel (Paso 3.3):
  /// - prioritaria: 30..40 exposiciones en >= 8 sesiones distintas.
  ///   Intervalos: S, S+1, S+2, S+3, S+5, S+8, S+12, S+17, S+23.
  ///   Tras mastered: repaso de mantenimiento mensual (+20 sesiones).
  static const int prioritariaMinExposures = 30;
  static const int prioritariaMaxExposures = 40;
  static const int prioritariaMinSessions = 8;
  static const List<int> prioritariaGaps = [1, 1, 1, 2, 3, 4, 5, 6];
  static const int prioritariaMaintenanceGap = 20;

  /// - frecuente: 20..29 exposiciones en >= 6 sesiones distintas.
  ///   Intervalos: S, S+1, S+2, S+4, S+7, S+11, S+16, S+22.
  static const int frecuenteMinExposures = 20;
  static const int frecuenteMaxExposures = 29;
  static const int frecuenteMinSessions = 6;
  static const List<int> frecuenteGaps = [1, 1, 2, 3, 4, 5, 6];

  /// - complementaria: 6..12 exposiciones solo de apoyo (nunca entra como nueva
  ///   en casa ni pasa a mastered).
  static const int complementariaMaxSupportExposures = 12;

  /// Franja de repasos por sesión (4 a 6 repasos con next_review_session <= S).
  static const int minReviewsPerSession = 4;
  static const int maxReviewsPerSession = 6;

  /// O-20261218-1 y O-20270101-1, órdenes de Frank: entran todas las palabras
  /// y la familia decide. «Se repite» la hace prioritaria (de 30 a 40 veces en
  /// al menos 8 sesiones, hasta que la domine); las demás conservan su nivel:
  /// una elección solo cambia esa palabra.
  static TprWord paraFamilia(TprWord w, ChildRepetitionProfile profile) =>
      profile.eElegida(w.en) ? w.conNivel('prioritaria') : w;

  /// Cuántas palabras nuevas del juego de entrada van delante cada día.
  static const int maxArranqueNovas = 2;

  /// Techo de palabras nuevas por sesión (no es cuota).
  static int maxNewWordsForCurso(String cursoId) =>
      (cursoId == 'curso_0_2' || cursoId == 'curso_2_3') ? 2 : 3;

  /// Devuelve las palabras del curso ordenadas por `curriculum_order`, con las
  /// prioritarias primero y las frecuentes después (las complementarias nunca
  /// entran como nuevas en casa).
  ///
  /// O-20270101-1: con [semana], el hueco que deja una palabra sabida lo ocupan,
  /// por este orden, las más usadas de esa semana, las más usadas de las
  /// anteriores y lo que viene después.
  static List<TprWord> orderedHomeEligibleWords(
    CursoTpr curso, {
    ChildRepetitionProfile profile = const ChildRepetitionProfile(),
    ({int mes, int semana})? semana,
  }) {
    if (semana != null) {
      final tramos = <List<TprWord>>[[], [], []];
      var tramo = 1;
      for (final m in curso.meses) {
        for (final s in m.semanas) {
          final esta =
              m.mesCalendario == semana.mes && s.semana == semana.semana;
          if (esta) tramo = 2;
          tramos[esta ? 0 : tramo].addAll([
            for (final w in s.palabras)
              if (paraFamilia(w, profile) case final x
                  when x.esPrioritaria || x.esFrecuente)
                x,
          ]);
        }
      }
      int usadas(TprWord a, TprWord b) {
        final c = b.importancia.compareTo(a.importancia);
        return c != 0 ? c : a.curriculumOrder.compareTo(b.curriculumOrder);
      }

      tramos[0].sort(usadas);
      tramos[1].sort(usadas);
      tramos[2].sort((a, b) => a.curriculumOrder.compareTo(b.curriculumOrder));
      final todas = [for (final t in tramos) ...t];
      return List.unmodifiable([
        for (final w in todas)
          if (profile.eElegida(w.en)) w,
        for (final w in todas)
          if (!profile.eElegida(w.en)) w,
      ]);
    }
    final all = <TprWord>[
      for (final m in curso.meses)
        for (final s in m.semanas)
          for (final w0 in s.palabras)
            if (paraFamilia(w0, profile) case final w
                when w.esPrioritaria || w.esFrecuente)
              w,
    ];
    all.sort((a, b) {
      // Prioritarias primero; dentro de cada nivel, orden estricto de curriculum_order.
      final pA = a.esPrioritaria ? 0 : 1;
      final pB = b.esPrioritaria ? 0 : 1;
      if (pA != pB) return pA.compareTo(pB);
      return a.curriculumOrder.compareTo(b.curriculumOrder);
    });
    return List.unmodifiable(all);
  }

  /// Elige 3 o 4 microinteracciones garantizando que ninguna palabra supere su
  /// ventana máxima al pasar a `mastered` (prioritaria <= 40, frecuente <= 29).
  static List<HomeMicroInteraction> _interactionsFor({
    required TprWord word,
    required WordImportanceProgress state,
    required bool compact,
  }) {
    if (word.esFrecuente) {
      if (state.exposureCount + 4 > frecuenteMaxExposures) {
        return threeInteractions;
      }
      return compact ? threeInteractions : fourInteractions;
    }
    if (word.esPrioritaria) {
      if (state.masteryStage != WordMasteryStage.mastered &&
          state.exposureCount + 4 > prioritariaMaxExposures) {
        return threeInteractions;
      }
      return compact ? threeInteractions : fourInteractions;
    }
    return threeInteractions;
  }

  /// Construye la sesión diaria de casa (<= 300 s) para [curso] y [profile].
  static HomeDailySessionPlan buildDailySession({
    required CursoTpr curso,
    required ChildRepetitionProfile profile,
    int? sessionIndex,
    List<TprWord> foco = const [],
    List<TprWord> arranque = const [],
    ({int mes, int semana})? semana,
  }) {
    final currentSession = sessionIndex ?? profile.nextSessionIndex;
    // O-20261216-2: las palabras de la escena de la semana van delante, aunque
    // vengan de una edad anterior; el resto del curso sigue detrás.
    final focoIds = {for (final w in foco) w.id};
    // O-20270101-1: las del juego de entrada. Delante van como mucho dos que
    // aún no conoce; las que ya están en marcha solo siguen su ritmo.
    final arranqueNovas = <TprWord>[];
    final arranqueEnMarcha = <TprWord>[];
    final outroDia = <String>{};
    var estreas = 0;
    for (final w0 in arranque) {
      final w = paraFamilia(
          w0.esComplementaria ? w0.conNivel('frecuente') : w0, profile);
      final st = profile.estadoDe(w);
      if (st.masteryStage != WordMasteryStage.newWord) {
        // Las que entiende y aún no salieron entran de dos en dos: así queda
        // sitio para las de la semana.
        final estrea = st.exposureCount == 0 &&
            st.masteryStage != WordMasteryStage.checking;
        if (estrea && ++estreas > maxArranqueNovas) {
          outroDia.add(ChildRepetitionProfile.clave(w.en));
          continue;
        }
        arranqueEnMarcha.add(w);
      } else if (arranqueNovas.length < maxArranqueNovas &&
          !profile.eApartada(w.en)) {
        arranqueNovas.add(w);
      }
    }
    final xaVan = <String>{};
    final curriculo = [
      for (final w
          in orderedHomeEligibleWords(curso, profile: profile, semana: semana))
        if (!focoIds.contains(w.id)) w,
    ];
    final diante = foco.isEmpty
        ? const <String>{}
        : {
            for (final w in curriculo
                .where((w) =>
                    profile.eElegida(w.en) &&
                    profile.estadoDe(w).masteryStage ==
                        WordMasteryStage.newWord)
                .take(maxElegidasDiante))
              w.id,
          };
    final eligible = [
      for (final w in [
        for (final w in curriculo)
          if (diante.contains(w.id)) w,
        ...arranqueNovas,
        for (final w in foco) paraFamilia(w, profile),
        ...arranqueEnMarcha,
        for (final w in curriculo)
          if (!diante.contains(w.id) &&
              !outroDia.contains(ChildRepetitionProfile.clave(w.en)))
            w,
      ])
        // O-20270101-1: la familia ha dicho que no se repita.
        if (!profile.eApartada(w.en) &&
            (arranque.isEmpty || xaVan.add(ChildRepetitionProfile.clave(w.en))))
          w,
    ];
    final newCeiling = foco.isEmpty
        ? maxNewWordsForCurso(curso.id)
        : math.max(maxNewWordsForCurso(curso.id), foco.length);

    final dueActive = <({TprWord word, WordImportanceProgress state})>[];
    final dueMaintenance = <({TprWord word, WordImportanceProgress state})>[];
    final dueChecks = <({TprWord word, WordImportanceProgress state})>[];
    final unseen = <TprWord>[];
    var activas = 0;

    for (final w in eligible) {
      final st = profile.estadoDe(w);
      if (profile.eElegida(w.en) &&
          st.exposureCount > 0 &&
          st.isActiveForConsolidation) {
        activas++;
      }
      if (st.exposureCount == 0 &&
          st.masteryStage == WordMasteryStage.newWord) {
        unseen.add(w);
      } else if (st.masteryStage == WordMasteryStage.mastered) {
        if (st.nextReviewSession <= currentSession) {
          dueMaintenance.add((word: w, state: st));
        }
      } else if (st.masteryStage == WordMasteryStage.checking) {
        if (st.nextReviewSession <= currentSession) {
          dueChecks.add((word: w, state: st));
        }
      } else if (st.nextReviewSession <= currentSession) {
        dueActive.add((word: w, state: st));
      }
    }

    int compareDue(
      ({TprWord word, WordImportanceProgress state}) a,
      ({TprWord word, WordImportanceProgress state}) b,
    ) {
      // 1) Prioritarias antes que frecuentes cuando hay más repasos de los que caben
      final pA = a.word.esPrioritaria ? 0 : 1;
      final pB = b.word.esPrioritaria ? 0 : 1;
      if (pA != pB) return pA.compareTo(pB);
      // 2) Palabras que necesitaron ayuda recientemente primero
      final hCmp = b.state.needsHelpCount.compareTo(a.state.needsHelpCount);
      if (hCmp != 0) return hCmp;
      // 3) Más vencidas primero
      final oA = currentSession - a.state.nextReviewSession;
      final oB = currentSession - b.state.nextReviewSession;
      final oCmp = oB.compareTo(oA);
      if (oCmp != 0) return oCmp;
      return a.word.curriculumOrder.compareTo(b.word.curriculumOrder);
    }

    dueActive.sort(compareDue);
    dueMaintenance.sort((a, b) =>
        a.state.nextReviewSession.compareTo(b.state.nextReviewSession));

    dueChecks.sort((a, b) =>
        a.state.nextReviewSession.compareTo(b.state.nextReviewSession));

    final totalDue = dueActive.length + dueMaintenance.length;

    // 1. Seleccionar repasos vencidos (hasta maxReviewsPerSession = 6)
    final chosenReviews = <HomeSessionWordEntry>[];
    var usedSeconds = 0;

    // O-20270101-1: primero, lo que ya sabe, con una sola pregunta cada una.
    for (final item in dueChecks.take(maxComprobacionsPorSesion)) {
      chosenReviews.add(
        HomeSessionWordEntry(
          word: item.word,
          isNew: false,
          isCheck: true,
          interactions: checkInteractions,
          previousState: item.state,
        ),
      );
      usedSeconds += checkInteractions.first.seconds;
    }
    final comprobacions = chosenReviews.length;

    for (final item in dueActive) {
      if (chosenReviews.length - comprobacions >= maxReviewsPerSession) break;
      final interactions = _interactionsFor(
        word: item.word,
        state: item.state,
        // Mientras quedan palabras por estrenar, seis repasos de 4 (222 s) y
        // dos nuevas de 4 (74 s) caben en 300 s.
        compact: chosenReviews.length - comprobacions >= 4 && unseen.isEmpty,
      );
      final secs = interactions.fold<int>(0, (s, i) => s + i.seconds);
      if (usedSeconds + secs > maxSessionSeconds) break;
      chosenReviews.add(
        HomeSessionWordEntry(
          word: item.word,
          isNew: false,
          interactions: interactions,
          previousState: item.state,
        ),
      );
      usedSeconds += secs;
    }

    // Si quedan huecos de repaso (< 6), incluir mantenimiento mensual de prioritarias
    for (final item in dueMaintenance) {
      if (chosenReviews.length - comprobacions >= maxReviewsPerSession) break;
      const interactions = threeInteractions;
      final secs = interactions.fold<int>(0, (s, i) => s + i.seconds);
      if (usedSeconds + secs > maxSessionSeconds) break;
      chosenReviews.add(
        HomeSessionWordEntry(
          word: item.word,
          isNew: false,
          isMaintenance: true,
          interactions: interactions,
          previousState: item.state,
        ),
      );
      usedSeconds += secs;
    }

    // 2. Palabras nuevas (techo, NO cuota): solo entran si los repasos vencidos
    // caben enteros en la sesión (dueActive <= maxReviewsPerSession) y queda
    // tiempo dentro de los 300 segundos.
    final chosenNew = <HomeSessionWordEntry>[];
    // Entran nuevas aunque la cola pase un poco de los seis repasos: así las
    // últimas elegidas del trimestre se estrenan a tiempo de dominarse.
    if (dueActive.length < maxReviewsPerSession + newCeiling) {
      // Con cuatro repasos o más esperando entra solo una: la cola no se
      // dispara y se aprenden las mismas.
      final tope = foco.isEmpty && dueActive.length >= 4
          ? math.min(1, newCeiling)
          : newCeiling;
      for (final word in unseen) {
        if (chosenNew.length >= tope) break;
        final elegida = profile.eElegida(word.en);
        if (elegida && activas >= maxElegidasActivas) continue;
        // Las que no elige la familia (niveles del currículo) no entran si la
        // cola total, con las dominadas, ya no cabe en 300 s + ampliación.
        if (!elegida && totalDue > maxDueParaNuevasCurriculo) break;
        final interactions = _interactionsFor(
          word: word,
          state: const WordImportanceProgress(),
          compact: false,
        );
        final secs = interactions.fold<int>(0, (s, i) => s + i.seconds);
        if (usedSeconds + secs > maxSessionSeconds) break;
        chosenNew.add(
          HomeSessionWordEntry(
            word: word,
            isNew: true,
            interactions: interactions,
            previousState: const WordImportanceProgress(),
          ),
        );
        usedSeconds += secs;
        if (elegida) activas++;
      }
    }

    // 3. O-20261221-8: las dominadas vencidas que no han cabido amplían la
    // sesión, hasta 2 minutos, mientras la familia no les quite la estrella.
    final yaEstan = {for (final e in chosenReviews) e.word.id};
    var extensionUsed = 0;
    for (final item in dueMaintenance) {
      if (yaEstan.contains(item.word.id)) continue;
      const interactions = threeInteractions;
      final secs = interactions.fold<int>(0, (s, i) => s + i.seconds);
      if (extensionUsed + secs > maxExtensionSeconds) break;
      chosenReviews.add(
        HomeSessionWordEntry(
          word: item.word,
          isNew: false,
          isMaintenance: true,
          isExtension: true,
          interactions: interactions,
          previousState: item.state,
        ),
      );
      extensionUsed += secs;
    }

    return HomeDailySessionPlan(
      sessionIndex: currentSession,
      cursoId: curso.id,
      newWords: List.unmodifiable(chosenNew),
      reviewWords: List.unmodifiable(chosenReviews),
      totalDueReviewsCount: totalDue,
    );
  }

  /// Calcula el siguiente estado de una palabra tras una sesión.
  ///
  /// - Si [needsHelp] es verdadero (comprensión <= 2): intervalo vuelve a `S+1`
  ///   con prioridad alta y `needs_help_count + 1`.
  /// - Si es `complementaria`: nunca pasa a `mastered` (apoyo 6..12 exposiciones).
  /// - [acertou] es lo que se ha visto hoy: sí, no, o nada (`null`).
  static WordImportanceProgress computeNextProgress({
    required TprWord word,
    required WordImportanceProgress current,
    required int sessionIndex,
    required int exposuresDelivered,
    bool needsHelp = false,
    bool? acertou,
  }) =>
      conEvidencia(
        antes: current,
        despois: _avanzar(
          word: word,
          current: current,
          sessionIndex: sessionIndex,
          exposuresDelivered: exposuresDelivered,
          needsHelp: needsHelp,
        ),
        sessionIndex: sessionIndex,
        acertou: needsHelp ? false : acertou,
      );

  /// O-20270101-1: mueve la palabra de momento según lo visto hoy. [antes] es
  /// como empezó el día y [despois], ya con las veces de hoy sumadas.
  static WordImportanceProgress conEvidencia({
    required WordImportanceProgress antes,
    required WordImportanceProgress despois,
    required int sessionIndex,
    required bool? acertou,
  }) {
    if (acertou == null) return despois;
    final sabida = antes.masteryStage == WordMasteryStage.checking ||
        antes.masteryStage == WordMasteryStage.mastered;
    if (!acertou) {
      // Si duda en una comprobación o en un saludo, vuelve a práctica.
      return sabida
          ? despois.copyWith(
              masteryStage: WordMasteryStage.learning,
              nextReviewSession: sessionIndex + 1,
              acertos: 0,
            )
          : despois.copyWith(acertos: 0);
    }
    if (antes.masteryStage == WordMasteryStage.mastered) return despois;
    final acertos = antes.acertos + 1;
    if (antes.masteryStage == WordMasteryStage.checking) {
      return acertos >= comprobacionsParaGardar
          ? despois.copyWith(
              masteryStage: WordMasteryStage.mastered,
              nextReviewSession: sessionIndex + prioritariaMaintenanceGap,
              acertos: 0,
            )
          : despois.copyWith(
              masteryStage: WordMasteryStage.checking,
              nextReviewSession: sessionIndex + segundaComprobacionGap,
              acertos: acertos,
            );
    }
    if (despois.masteryStage == WordMasteryStage.mastered) return despois;
    return acertos >= acertosParaComprobar
        ? despois.copyWith(
            masteryStage: WordMasteryStage.checking,
            nextReviewSession: sessionIndex + 1,
            acertos: 0,
          )
        : despois.copyWith(acertos: acertos);
  }

  static WordImportanceProgress _avanzar({
    required TprWord word,
    required WordImportanceProgress current,
    required int sessionIndex,
    required int exposuresDelivered,
    required bool needsHelp,
  }) {
    final added = exposuresDelivered.clamp(1, 4);

    if (word.esComplementaria) {
      final capped = math.min(
        complementariaMaxSupportExposures,
        current.exposureCount + added,
      );
      return current.copyWith(
        exposureCount: capped,
        sessionsSeen: current.sessionsSeen + 1,
        masteryStage: current.masteryStage == WordMasteryStage.newWord
            ? WordMasteryStage.learning
            : null,
        nextReviewSession: sessionIndex + 10,
      );
    }

    // El saludo de una palabra ya guardada: al mes y a los tres meses.
    if (current.masteryStage == WordMasteryStage.mastered) {
      if (needsHelp) {
        return current.copyWith(
          sessionsSeen: current.sessionsSeen + 1,
          nextReviewSession: sessionIndex + 1,
          needsHelpCount: current.needsHelpCount + 1,
        );
      }
      return current.copyWith(
        sessionsSeen: current.sessionsSeen + 1,
        nextReviewSession: sessionIndex +
            (current.acertos + 1 >= maxSaudos ? 9999 : segundoSaudoGap),
        acertos: math.min(maxSaudos, current.acertos + 1),
      );
    }

    final maxWindow =
        word.esPrioritaria ? prioritariaMaxExposures : frecuenteMaxExposures;
    final nextSessions = current.sessionsSeen + 1;
    final rawExposures = current.exposureCount + added;
    final boundedExposures = math.min(rawExposures, maxWindow);

    if (needsHelp) {
      // Reinicio a S+1 con prioridad alta; mantiene la palabra sin dominar
      // salvo que ya haya alcanzado el techo de ventana (protección contra bucle).
      return current.copyWith(
        exposureCount: math.min(boundedExposures, maxWindow - 1),
        sessionsSeen: nextSessions,
        masteryStage: WordMasteryStage.learning,
        nextReviewSession: sessionIndex + 1,
        needsHelpCount: current.needsHelpCount + 1,
      );
    }

    return _schedule(
      word: word,
      current: current,
      exposures: boundedExposures,
      sessions: nextSessions,
      sessionIndex: sessionIndex,
    );
  }

  /// Etapa y próxima sesión de una palabra con [exposures] en [sessions].
  static WordImportanceProgress _schedule({
    required TprWord word,
    required WordImportanceProgress current,
    required int exposures,
    required int sessions,
    required int sessionIndex,
  }) {
    final minExposures =
        word.esPrioritaria ? prioritariaMinExposures : frecuenteMinExposures;
    final minSessions =
        word.esPrioritaria ? prioritariaMinSessions : frecuenteMinSessions;
    final reachedMastery = exposures >= minExposures && sessions >= minSessions;

    final WordMasteryStage nextStage;
    if (reachedMastery) {
      nextStage = WordMasteryStage.mastered;
    } else if (current.masteryStage == WordMasteryStage.checking) {
      // Sin respuesta que mirar, la comprobación sigue pendiente.
      nextStage = WordMasteryStage.checking;
    } else if (sessions >= 3 && exposures >= 12) {
      nextStage = WordMasteryStage.consolidating;
    } else {
      nextStage = WordMasteryStage.learning;
    }

    final gaps = word.esPrioritaria ? prioritariaGaps : frecuenteGaps;
    // Una sesión entera da 3 o 4 exposiciones. Quien solo hace franjas cortas
    // da menos, y la espera no crece hasta haberlas recibido.
    final gapIdx = math
        .min(sessions - 1, (exposures / threeInteractions.length).ceil() - 1)
        .clamp(0, gaps.length - 1);
    final nextReview = reachedMastery
        ? sessionIndex + prioritariaMaintenanceGap
        : sessionIndex + gaps[gapIdx];

    return current.copyWith(
      exposureCount: exposures,
      sessionsSeen: sessions,
      masteryStage: nextStage,
      nextReviewSession: nextReview,
      acertos: reachedMastery ? 0 : null,
    );
  }

  /// O-20261226-2: más exposiciones de una palabra que ya contó hoy. No suma
  /// sesión; el intervalo se cuenta desde la sesión del día. La ayuda se
  /// aplica como mucho una vez al día. [masteredBefore]: ya estaba dominada al
  /// empezar el día, y su repaso mensual no suma exposiciones.
  static WordImportanceProgress addSameDayExposures({
    required TprWord word,
    required WordImportanceProgress current,
    required int sessionIndex,
    required int exposures,
    bool needsHelp = false,
    bool helpedToday = false,
    bool masteredBefore = false,
  }) {
    final added = exposures.clamp(0, 4);
    if (masteredBefore) {
      return needsHelp
          ? current.copyWith(
              nextReviewSession: sessionIndex + 1,
              needsHelpCount: current.needsHelpCount + 1,
            )
          : current;
    }
    if (word.esComplementaria) {
      return current.copyWith(
        exposureCount: math.min(
          complementariaMaxSupportExposures,
          current.exposureCount + added,
        ),
      );
    }
    // Comprobada o guardada hoy: el plazo ya está puesto y no lo mueve otro
    // juego.
    if (!needsHelp &&
        (current.masteryStage == WordMasteryStage.checking ||
            current.masteryStage == WordMasteryStage.mastered)) {
      return current.copyWith(
        exposureCount: math.min(
          current.exposureCount + added,
          word.esPrioritaria ? prioritariaMaxExposures : frecuenteMaxExposures,
        ),
      );
    }
    final maxWindow =
        word.esPrioritaria ? prioritariaMaxExposures : frecuenteMaxExposures;
    final total = math.min(current.exposureCount + added, maxWindow);
    if (needsHelp) {
      return current.copyWith(
        exposureCount: math.min(total, maxWindow - 1),
        masteryStage: WordMasteryStage.learning,
        nextReviewSession: sessionIndex + 1,
        needsHelpCount: current.needsHelpCount + 1,
      );
    }
    if (helpedToday) {
      return current.copyWith(
        exposureCount: math.min(total, maxWindow - 1),
      );
    }
    return _schedule(
      word: word,
      current: current,
      exposures: total,
      sessions: current.sessionsSeen,
      sessionIndex: sessionIndex,
    );
  }

  /// Aplica una sesión completa al perfil del niño (puro, sin E/S).
  static ChildRepetitionProfile applySession({
    required HomeDailySessionPlan plan,
    required ChildRepetitionProfile profile,
    Map<String, bool> needsHelpByWordId = const {},
    Map<String, bool> acertosByWordId = const {},
  }) {
    final nextPalabras = Map<String, WordImportanceProgress>.from(
      profile.palabras,
    );
    for (final entry in plan.allEntries) {
      final prev = profile.estadoDe(entry.word);
      nextPalabras[entry.word.id] = computeNextProgress(
        word: paraFamilia(entry.word, profile),
        current: prev,
        sessionIndex: plan.sessionIndex,
        exposuresDelivered: entry.plannedExposures,
        needsHelp: needsHelpByWordId[entry.word.id] ?? false,
        acertou: acertosByWordId[entry.word.id],
      );
    }
    return profile.copyWith(
      sesion: math.max(profile.sesion, plan.sessionIndex),
      palabras: nextPalabras,
      marcas: {
        for (final m in profile.marcas.entries)
          if (!plan.allEntries
              .any((e) => ChildRepetitionProfile.clave(e.word.en) == m.key))
            m.key: m.value,
      },
    );
  }

  /// Paso 3.7: prioriza los cuentos dialógicos que contienen palabras en
  /// `learning` o `consolidating` del niño activo, y entre ellos los que tienen
  /// más palabras `prioritaria`.
  static List<ContoDialogado> prioritizeDialogicStories({
    required List<ContoDialogado> stories,
    required ChildRepetitionProfile profile,
    required CursoTpr curso,
  }) {
    if (stories.length <= 1) return List.unmodifiable(stories);

    final activeTokens = <String, ({bool isPrioritaria})>{};
    for (final m in curso.meses) {
      for (final s in m.semanas) {
        for (final w in s.palabras) {
          final st = profile.progressFor(w.id);
          if (!st.isActiveForConsolidation) continue;
          final norm = w.en.trim().toLowerCase();
          final prev = activeTokens[norm];
          if (prev == null || w.esPrioritaria) {
            activeTokens[norm] = (isPrioritaria: w.esPrioritaria);
          }
        }
      }
    }

    if (activeTokens.isEmpty) return List.unmodifiable(stories);

    ({int activeHits, int prioritariaHits}) scoreStory(ContoDialogado story) {
      var activeHits = 0;
      var prioritariaHits = 0;
      for (final diana in story.palabrasDiana) {
        final norm = diana.trim().toLowerCase();
        final match = activeTokens[norm];
        if (match != null) {
          activeHits++;
          if (match.isPrioritaria) prioritariaHits++;
        }
      }
      return (activeHits: activeHits, prioritariaHits: prioritariaHits);
    }

    final indexed = [
      for (var i = 0; i < stories.length; i++)
        (story: stories[i], score: scoreStory(stories[i]), index: i),
    ];
    indexed.sort((a, b) {
      // 1) Más palabras prioritarias en learning/consolidating
      final pCmp = b.score.prioritariaHits.compareTo(a.score.prioritariaHits);
      if (pCmp != 0) return pCmp;
      // 2) Más palabras activas en learning/consolidating
      final aCmp = b.score.activeHits.compareTo(a.score.activeHits);
      if (aCmp != 0) return aCmp;
      return a.index.compareTo(b.index);
    });
    return List.unmodifiable([for (final x in indexed) x.story]);
  }
}
