/// O-20261226-2: las repeticiones a lo largo del día. Dart puro e inmutable.
///
/// Un día cuenta UNA vez para los intervalos, se haga una franja o cinco: las
/// franjas suman exposiciones (una por palabra y canal, nunca más de cuatro al
/// día), no sesiones.
library;

import 'dart:math' as math;

import 'package:flutter/foundation.dart';

import '../../data/models/tpr_curriculum_scheduler.dart';
import 'tpr_importance_repetition_engine.dart';

/// Los momentos del día. `libre` es la sesión entera de cinco minutos.
enum Franxa {
  manana('manana'),
  comida('comida'),
  tarde('tarde'),
  banoNoche('bano_noche'),
  libre('libre');

  final String code;
  const Franxa(this.code);

  static Franxa? deCodigo(String raw) {
    for (final f in values) {
      if (f.code == raw) return f;
    }
    return null;
  }

  /// La franja que propone cada rutina de casa elegida en el alta.
  static const Map<String, Franxa> porRutina = {
    'vestirse': manana,
    'comida': comida,
    'coche': tarde,
    'parque': tarde,
    'bano': banoNoche,
    'durmir': banoNoche,
  };

  static Set<Franxa> suxeridas(Iterable<String> rutinas) => {
        for (final r in rutinas)
          if (porRutina[r] case final f?) f,
      };
}

/// Por dónde llega una palabra. No se repite canal el mismo día.
enum Canal {
  escuchaCuento('escucha_cuento'),
  accionTpr('accion_tpr'),
  observacionEntorno('observacion_entorno'),
  miniReto('mini_reto');

  final String code;
  const Canal(this.code);

  static Canal? deCodigo(String raw) {
    for (final c in values) {
      if (c.code == raw) return c;
    }
    return null;
  }
}

/// Lo que va hecho el día [dia]. Va dentro de `repeticion` de `criancas.json`,
/// con la fecha en día y sin hora, y al cambiar de día deja de valer.
@immutable
class EstadoDia {
  /// `AAAA-MM-DD`.
  final String dia;
  final String curso;

  /// La sesión del motor desde la que se cuentan los intervalos de este día.
  final int sesion;

  /// El plan de hoy, fijo desde la primera franja hecha.
  final List<String> novas;
  final List<String> repaso;

  /// De [repaso], las que ya estaban dominadas al empezar el día.
  final Set<String> mantemento;

  /// De [repaso], las que van en la ampliación de la sesión entera.
  final Set<String> ampliacion;

  /// Exposiciones que la sesión entera da a cada palabra (3 o 4; 1 si solo se
  /// comprueba).
  final Map<String, int> previstas;

  final Set<Franxa> franxas;
  final Map<String, Set<Canal>> canles;

  /// Las que ya recibieron hoy la regla de ayuda.
  final Set<String> axuda;

  /// Las que hoy ya enseñaron si las sabe: cuentan una vez al día.
  final Set<String> vistas;

  static const Set<String> clavesJson = {
    'dia',
    'curso',
    'sesion',
    'novas',
    'repaso',
    'mantemento',
    'ampliacion',
    'previstas',
    'franxas',
    'canles',
    'axuda',
    'vistas',
  };

  const EstadoDia({
    required this.dia,
    required this.curso,
    required this.sesion,
    this.novas = const [],
    this.repaso = const [],
    this.mantemento = const {},
    this.ampliacion = const {},
    this.previstas = const {},
    this.franxas = const {},
    this.canles = const {},
    this.axuda = const {},
    this.vistas = const {},
  });

  factory EstadoDia.doPlan(HomeDailySessionPlan plan, String dia) => EstadoDia(
        dia: dia,
        curso: plan.cursoId,
        sesion: plan.sessionIndex,
        novas: [for (final e in plan.newWords) e.word.id],
        repaso: [for (final e in plan.reviewWords) e.word.id],
        mantemento: {
          for (final e in plan.reviewWords)
            if (e.isMaintenance) e.word.id,
        },
        ampliacion: {
          for (final e in plan.reviewWords)
            if (e.isExtension) e.word.id,
        },
        previstas: {
          for (final e in plan.allEntries) e.word.id: e.plannedExposures,
        },
      );

  bool traballada(String id) => canles[id]?.isNotEmpty ?? false;

  static final RegExp _soDia = RegExp(r'^\d{4}-\d{2}-\d{2}$');

  static EstadoDia? fromJson(Object? raw) {
    if (raw is! Map) return null;
    final dia = raw['dia'];
    if (dia is! String || !_soDia.hasMatch(dia)) return null;
    List<String> lista(Object? v) => [
          if (v is List)
            for (final x in v)
              if (x is String) x,
        ];
    final previstas = raw['previstas'];
    final canles = raw['canles'];
    return EstadoDia(
      dia: dia,
      curso: raw['curso']?.toString() ?? '',
      sesion: ((raw['sesion'] as num?)?.toInt() ?? 1).clamp(1, 99999),
      novas: lista(raw['novas']),
      repaso: lista(raw['repaso']),
      mantemento: lista(raw['mantemento']).toSet(),
      ampliacion: lista(raw['ampliacion']).toSet(),
      previstas: {
        if (previstas is Map)
          for (final e in previstas.entries)
            if (e.value is int) e.key.toString(): e.value as int,
      },
      franxas: {
        for (final f in lista(raw['franxas']))
          if (Franxa.deCodigo(f) case final x?) x,
      },
      canles: {
        if (canles is Map)
          for (final e in canles.entries)
            e.key.toString(): {
              for (final c in lista(e.value))
                if (Canal.deCodigo(c) case final x?) x,
            },
      },
      axuda: lista(raw['axuda']).toSet(),
      vistas: lista(raw['vistas']).toSet(),
    );
  }

  Map<String, dynamic> toJson() => {
        'dia': dia,
        'curso': curso,
        'sesion': sesion,
        'novas': novas,
        'repaso': repaso,
        if (mantemento.isNotEmpty) 'mantemento': mantemento.toList()..sort(),
        if (ampliacion.isNotEmpty) 'ampliacion': ampliacion.toList()..sort(),
        'previstas': previstas,
        'franxas': [for (final f in franxas) f.code],
        'canles': {
          for (final e in canles.entries)
            e.key: [for (final c in e.value) c.code],
        },
        if (axuda.isNotEmpty) 'axuda': axuda.toList()..sort(),
        if (vistas.isNotEmpty) 'vistas': vistas.toList()..sort(),
      };
}

/// Una palabra de una franja corta y el canal por el que toca hoy. Sin canal,
/// ya pasó hoy por todos: se juega con ella y no suma nada.
@immutable
class RetoDeFranxa {
  final HomeSessionWordEntry entrada;
  final Canal? canal;

  const RetoDeFranxa(this.entrada, this.canal);

  TprWord get palabra => entrada.word;
}

/// El perfil tras una franja y las exposiciones entregadas en ella.
@immutable
class ResultadoFranxa {
  final ChildRepetitionProfile perfil;
  final Map<String, int> entregadas;

  const ResultadoFranxa(this.perfil, this.entregadas);
}

class PlanificadorFranxas {
  PlanificadorFranxas._();

  /// Micro-retos por franja corta. Válido de 1 a 3.
  static const int microRetosPorFranxa = 2;
  static const int minMicroRetos = 1;
  static const int maxMicroRetos = 3;

  static const int maxExposicionsPorDia = 4;

  /// Lo que dura una franja corta: de 60 a 90 segundos en total.
  static int segundosDaFranxa(int retos) => retos <= 1 ? 60 : 90;

  /// El día, sin hora.
  static String dia(DateTime d) => '${d.year.toString().padLeft(4, '0')}-'
      '${d.month.toString().padLeft(2, '0')}-'
      '${d.day.toString().padLeft(2, '0')}';

  /// El estado guardado, si es de este día y de este curso.
  static EstadoDia? vixente(
    ChildRepetitionProfile profile,
    String dia,
    String curso,
  ) {
    final e = profile.hoxe;
    return e != null && e.dia == dia && e.curso == curso ? e : null;
  }

  /// El plan de hoy. Antes de la primera franja hecha sale del motor; después
  /// se reconstruye con los ids guardados, sin recalcular nada.
  static HomeDailySessionPlan planDoDia({
    required CursoTpr curso,
    required ChildRepetitionProfile profile,
    required String dia,
    List<TprWord> foco = const [],
    List<TprWord> arranque = const [],
    TprWord? Function(String id)? palabra,
    ({int mes, int semana})? semana,
  }) {
    final estado = vixente(profile, dia, curso.id);
    if (estado == null) {
      return TprImportanceRepetitionEngine.buildDailySession(
        curso: curso,
        profile: profile,
        foco: foco,
        arranque: arranque,
        semana: semana,
      );
    }
    final porId = <String, TprWord>{
      for (final m in curso.meses)
        for (final s in m.semanas)
          for (final w in s.palabras) w.id: w,
      for (final w in foco) w.id: w,
    };
    List<HomeSessionWordEntry> entradas(List<String> ids,
            {bool nova = false}) =>
        [
          for (final id in ids)
            if (porId[id] ?? palabra?.call(id) case final w?
                // O-20270101-1: «No se repite» vale desde que se toca.
                when !profile.eApartada(w.en))
              HomeSessionWordEntry(
                word: TprImportanceRepetitionEngine.paraFamilia(w, profile),
                isNew: nova,
                isMaintenance: estado.mantemento.contains(id),
                isExtension: estado.ampliacion.contains(id),
                isCheck: estado.previstas[id] == 1,
                interactions: switch (estado.previstas[id] ?? 3) {
                  >= 4 => TprImportanceRepetitionEngine.fourInteractions,
                  1 => TprImportanceRepetitionEngine.checkInteractions,
                  _ => TprImportanceRepetitionEngine.threeInteractions,
                },
                previousState: profile.progressFor(id),
              ),
        ];
    final repaso = entradas(estado.repaso);
    return HomeDailySessionPlan(
      sessionIndex: estado.sesion,
      cursoId: curso.id,
      newWords: List.unmodifiable(entradas(estado.novas, nova: true)),
      reviewWords: List.unmodifiable(repaso),
      totalDueReviewsCount: repaso.length,
    );
  }

  /// Las palabras de una franja corta. Primero las que ya empezaron hoy, para
  /// que cada una vuelva por otro canal; después los repasos que tocan (los
  /// que pidieron ayuda y los más cercanos a su mínimo de exposiciones), y las
  /// nuevas solo si queda sitio.
  static List<RetoDeFranxa> retos({
    required HomeDailySessionPlan plan,
    required ChildRepetitionProfile profile,
    required String dia,
    int maximo = microRetosPorFranxa,
  }) {
    final tope = maximo.clamp(minMicroRetos, maxMicroRetos);
    final estado = vixente(profile, dia, plan.cursoId);
    final sesion = estado?.sesion ?? plan.sessionIndex;
    Set<Canal> feitos(String id) => estado?.canles[id] ?? const {};

    final entradas = plan.allEntries;
    final libres = [
      for (var i = 0; i < entradas.length; i++)
        if (feitos(entradas[i].word.id).length <
            (entradas[i].isCheck ? 1 : maxExposicionsPorDia))
          (entradas[i], i),
    ];

    (int, int, int, int) clave((HomeSessionWordEntry, int) x) {
      final (e, orde) = x;
      final st = profile.progressFor(e.word.id);
      final usados = feitos(e.word.id).length;
      if (usados > 0) return (0, usados, 0, orde);
      if (st.exposureCount == 0) return (3, 0, 0, orde);
      if (st.needsHelpCount > 0) {
        return (1, -st.needsHelpCount, _falta(e.word, st), orde);
      }
      return (2, _falta(e.word, st), st.nextReviewSession, orde);
    }

    libres.sort((a, b) {
      final x = clave(a);
      final y = clave(b);
      for (final c in [
        x.$1.compareTo(y.$1),
        x.$2.compareTo(y.$2),
        x.$3.compareTo(y.$3),
        x.$4.compareTo(y.$4),
      ]) {
        if (c != 0) return c;
      }
      return 0;
    });

    if (libres.isEmpty) {
      return [for (final e in entradas.take(tope)) RetoDeFranxa(e, null)];
    }
    return [
      for (final (e, _) in libres.take(tope))
        RetoDeFranxa(
          e,
          // Cada día empieza por un canal distinto; lo que ya sabe solo se
          // pregunta.
          [
            if (e.isCheck) Canal.miniReto,
            for (var i = 0; i < Canal.values.length; i++)
              Canal.values[(sesion - 1 + i) % Canal.values.length],
          ].firstWhere((c) => !feitos(e.word.id).contains(c)),
        ),
    ];
  }

  static int _falta(TprWord w, WordImportanceProgress st) {
    final minimo = w.esPrioritaria
        ? TprImportanceRepetitionEngine.prioritariaMinExposures
        : w.esFrecuente
            ? TprImportanceRepetitionEngine.frecuenteMinExposures
            : TprImportanceRepetitionEngine.complementariaMaxSupportExposures;
    return math.max(0, minimo - st.exposureCount);
  }

  /// Apunta una franja hecha. [traballadas] lleva cada palabra y el canal por
  /// el que pasó; un canal nulo es la sesión entera, que cubre todos los que
  /// falten y entrega las exposiciones previstas que queden.
  static ResultadoFranxa rexistrar({
    required ChildRepetitionProfile profile,
    required HomeDailySessionPlan plan,
    required String dia,
    required Franxa franxa,
    required Map<String, Canal?> traballadas,
    Set<String> axuda = const {},
    Map<String, bool> acertos = const {},
  }) {
    final gardado = vixente(profile, dia, plan.cursoId);
    final estado = gardado ?? EstadoDia.doPlan(plan, dia);
    final doDia = {...estado.novas, ...estado.repaso};
    final palabras = Map<String, WordImportanceProgress>.from(profile.palabras);
    final canles = <String, Set<Canal>>{
      for (final e in estado.canles.entries) e.key: {...e.value},
    };
    final axudadas = {...estado.axuda};
    final vistas = {...estado.vistas};
    final marcas = {...profile.marcas};
    final entregadas = <String, int>{};
    var avanza = false;

    for (final entrada in plan.allEntries) {
      final id = entrada.word.id;
      if (!traballadas.containsKey(id) || !doDia.contains(id)) continue;
      final canal = traballadas[id];
      final feitos = canles[id] ?? <Canal>{};
      final int exposicions;
      if (canal == null) {
        exposicions = math.max(
          0,
          (estado.previstas[id] ?? entrada.plannedExposures) - feitos.length,
        );
      } else {
        if (feitos.contains(canal) || feitos.length >= maxExposicionsPorDia) {
          continue;
        }
        exposicions = 1;
      }
      final pideAxuda = axuda.contains(id) && !axudadas.contains(id);
      final word =
          TprImportanceRepetitionEngine.paraFamilia(entrada.word, profile);
      final actual = profile.estadoDe(entrada.word);
      marcas.remove(ChildRepetitionProfile.clave(entrada.word.en));
      final acertou = vistas.contains(id) ? null : acertos[id];
      if (acertou != null || pideAxuda) vistas.add(id);
      if (feitos.isEmpty) {
        palabras[id] = TprImportanceRepetitionEngine.computeNextProgress(
          word: word,
          current: actual,
          sessionIndex: estado.sesion,
          exposuresDelivered: exposicions,
          needsHelp: pideAxuda,
          acertou: acertou,
        );
        avanza = true;
      } else {
        palabras[id] = TprImportanceRepetitionEngine.conEvidencia(
          antes: actual,
          despois: TprImportanceRepetitionEngine.addSameDayExposures(
            word: word,
            current: actual,
            sessionIndex: estado.sesion,
            exposures: exposicions,
            needsHelp: pideAxuda,
            helpedToday: axudadas.contains(id),
            masteredBefore: estado.mantemento.contains(id),
          ),
          sessionIndex: estado.sesion,
          acertou: pideAxuda ? false : acertou,
        );
      }
      if (pideAxuda) axudadas.add(id);
      canles[id] = canal == null ? {...Canal.values} : {...feitos, canal};
      if (exposicions > 0) entregadas[id] = exposicions;
    }

    return ResultadoFranxa(
      profile.copyWith(
        sesion:
            avanza ? math.max(profile.sesion, estado.sesion) : profile.sesion,
        palabras: palabras,
        marcas: marcas,
        hoxe: EstadoDia(
          dia: estado.dia,
          curso: estado.curso,
          sesion: estado.sesion,
          novas: estado.novas,
          repaso: estado.repaso,
          mantemento: estado.mantemento,
          ampliacion: estado.ampliacion,
          previstas: estado.previstas,
          franxas: {...estado.franxas, franxa},
          canles: canles,
          axuda: axudadas,
          vistas: vistas,
        ),
      ),
      entregadas,
    );
  }
}
