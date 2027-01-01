/// O-20270101-1 · El juego de entrada que sube y baja. Dart puro: con las
/// mismas respuestas sale siempre la misma pregunta, y por eso se puede dejar a
/// medias y seguir otro día guardando solo las respuestas.
library;

import 'package:flutter/foundation.dart';

import '../../core/curriculum/tpr_importance_repetition_engine.dart';
import '../../data/models/tpr_curriculum_scheduler.dart';
import 'criancas_store.dart';
import 'proba_entrada.dart';

/// Entender y decir van por separado: casi siempre se entiende antes.
enum RamaXogo { entender, dicir }

@immutable
class PreguntaXogo {
  const PreguntaXogo({
    required this.item,
    required this.rama,
    required this.escalon,
  });

  final ItemProba item;
  final RamaXogo rama;

  /// De 0 (lo primero de 2 a 3 años) a 11 (lo último de 5 a 6).
  final int escalon;
}

/// Cómo va el juego después de unas respuestas.
@immutable
class EstadoXogo {
  const EstadoXogo({
    required this.seguinte,
    required this.feitas,
    required this.entende,
    required this.di,
    required this.semente,
  });

  /// Lo que toca preguntar; nulo cuando ya está.
  final PreguntaXogo? seguinte;
  final int feitas;

  /// El último escalón que pasa en cada rama; -1 si aún no pasa ninguno.
  final int? entende;
  final int? di;
  final Map<String, Observacion> semente;

  bool get terminado => seguinte == null;
}

class _Rama {
  _Rama(this.min, this.max, int inicio) : pos = inicio.clamp(min, max);

  final int min;
  final int max;
  int pos;
  int acertos = 0;
  int dubidas = 0;
  int feitas = 0;
  int? pasado;
  int? fallado;
  int? fin;

  void resposta(bool ben) {
    feitas++;
    ben ? acertos++ : dubidas++;
    if (acertos == 2) {
      pasado = pos;
      if (pos == max || fallado == pos + 1) {
        fin = pos;
      } else {
        pos++;
      }
      acertos = dubidas = 0;
    } else if (dubidas == 2) {
      fallado = pos;
      if (pos == min || pasado == pos - 1) {
        fin = pos - 1;
      } else {
        pos--;
      }
      acertos = dubidas = 0;
    }
    if (fin == null && feitas >= EscaleiraEntrada.maxPorRama) {
      fin = pasado ?? (fallado ?? pos) - 1;
    }
  }
}

class EscaleiraEntrada {
  EscaleiraEntrada._();

  static const List<String> cursos = [
    'curso_2_3',
    'curso_3_4',
    'curso_4_5',
    'curso_5_6',
  ];

  static const int escalonsPorCurso = 3;
  static const int maxPorRama = 6;
  static const int maxPreguntas = 2 * maxPorRama;

  /// Palabras nuevas que el punto de partida mete al día en la sesión. El
  /// resto del sitio es de la semana.
  static const int arranqueAoDia =
      TprImportanceRepetitionEngine.maxArranqueNovas;

  static String cursoDe(int escalon) =>
      cursos[(escalon ~/ escalonsPorCurso).clamp(0, cursos.length - 1)];

  static List<ItemProba> itemsDe(
    CatalogoProbaEntrada cat,
    RamaXogo rama,
    int escalon,
  ) {
    final peldano =
        escalon % escalonsPorCurso + (rama == RamaXogo.dicir ? 4 : 1);
    return [
      for (final it in cat.cursos[cursoDe(escalon)] ?? const <ItemProba>[])
        if (it.peldano == peldano) it,
    ];
  }

  /// Rejuega las respuestas. Empieza en la mitad de su edad; con dos aciertos
  /// sube, con dos dudas baja, y llega hasta la edad de al lado.
  static EstadoXogo xogar(
    CatalogoProbaEntrada cat,
    String curso,
    List<Observacion> respostas,
  ) {
    final ci = cursos.indexOf(curso).clamp(0, cursos.length - 1);
    final min = ((ci - 1) * escalonsPorCurso).clamp(0, 11);
    final max = ((ci + 2) * escalonsPorCurso - 1).clamp(0, 11);
    final medio = ci * escalonsPorCurso + 1;
    final semente = <String, Observacion>{};
    var i = 0;

    PreguntaXogo? percorrer(RamaXogo rama, _Rama r) {
      while (r.fin == null) {
        final item = itemsDe(cat, rama, r.pos)[r.acertos + r.dubidas];
        if (i >= respostas.length) {
          return PreguntaXogo(item: item, rama: rama, escalon: r.pos);
        }
        final o = respostas[i++];
        for (final raw in item.palabrasSemente) {
          final w = CriancasStore.claveRepaso(raw);
          if (w.isEmpty) continue;
          final previa = semente[w];
          if (previa == null || o.index > previa.index) semente[w] = o;
        }
        r.resposta(item.contaAcerto(o));
      }
      return null;
    }

    final e = _Rama(min, max, medio);
    var seguinte = percorrer(RamaXogo.entender, e);
    _Rama? d;
    if (seguinte == null) {
      // Lo que no entiende no se le pide que lo diga.
      d = _Rama(min, max, e.fin! < medio ? e.fin! : medio);
      seguinte = percorrer(RamaXogo.dicir, d);
    }
    final di = d?.fin;
    // Lo que dice, lo entiende.
    final entende = e.fin == null
        ? null
        : (di != null && di > e.fin!)
            ? di
            : e.fin;
    return EstadoXogo(
      seguinte: seguinte,
      feitas: i,
      entende: entende,
      di: di,
      semente: Map.unmodifiable(semente),
    );
  }

  /// El paso de su curso, de 1 a 6, con el que se calcula el cupo de la semana
  /// y la altura de las preguntas del cuento.
  static int peldanoDe(String curso, {required int entende, required int di}) {
    final base =
        cursos.indexOf(curso).clamp(0, cursos.length - 1) * escalonsPorCurso;
    if (di >= base) return (4 + di - base).clamp(4, 6);
    return (1 + entende - base).clamp(1, 3);
  }

  /// La pregunta del cuento que va primero: señalar, explicar o imaginar.
  /// Nula mientras no se ha hecho el juego.
  static int? alturaDasPreguntas(Crianza? c) =>
      c == null || c.nivelEntende == null
          ? null
          : ((c.peldano + 1) ~/ 2).clamp(1, 3);

  static final Expando<Map<String, Map<String, TprWord>>> _indices = Expando();

  static TprWord? _buscar(ProgramaTpr programa, String en, String curso) {
    final indice = _indices[programa] ??= {
      for (final c in programa.cursos)
        c.id: {
          for (final m in c.meses)
            for (final s in m.semanas)
              for (final w in s.palabras) ChildRepetitionProfile.clave(w.en): w,
        },
    };
    final k = ChildRepetitionProfile.clave(en);
    return indice[curso]?[k] ??
        [for (final m in indice.values) m[k]].nonNulls.firstOrNull;
  }

  /// Las palabras del juego que entran en la sesión de este niño: primero las
  /// que le tocan aprender (las que aún no salieron y el escalón siguiente al
  /// suyo) y detrás las que ya están en marcha o solo hay que comprobar.
  static List<TprWord> palabrasDeArranque({
    required CatalogoProbaEntrada cat,
    required ProgramaTpr programa,
    required Crianza crianza,
    required ChildRepetitionProfile profile,
  }) {
    final novas = <String, TprWord>{};
    final enMarcha = <String, TprWord>{};

    bool sabida(TprWord w) => switch (profile.estadoDe(w).masteryStage) {
          WordMasteryStage.checking || WordMasteryStage.mastered => true,
          _ => false,
        };
    void sumar(TprWord w, {required bool toca}) {
      final k = ChildRepetitionProfile.clave(w.en);
      if (profile.estadoDe(w).masteryStage != WordMasteryStage.newWord) {
        enMarcha.putIfAbsent(k, () => w);
      } else if (toca || profile.marcas[k] == 0) {
        novas.putIfAbsent(k, () => w);
      }
    }

    if (crianza.curso == 'curso_0_2') {
      for (final p in cat.primeiras) {
        final w = _buscar(programa, p.en, crianza.curso);
        if (w != null) sumar(w, toca: false);
      }
      return List.unmodifiable([...novas.values, ...enMarcha.values]);
    }

    final entende = crianza.nivelEntende;
    final di = crianza.nivelDi;
    if (entende == null || di == null) return const [];
    final ci = cursos.indexOf(crianza.curso).clamp(0, cursos.length - 1);
    final min = ((ci - 1) * escalonsPorCurso).clamp(0, 11);
    final max = ((ci + 2) * escalonsPorCurso - 1).clamp(0, 11);
    for (final (rama, nivel) in [
      (RamaXogo.entender, entende),
      (RamaXogo.dicir, di),
    ]) {
      // El escalón que está subiendo: cuando sabe todas sus palabras, el otro.
      var aberto = true;
      for (var e = min; e <= max; e++) {
        final palabras = [
          for (final it in itemsDe(cat, rama, e))
            for (final en in it.palabrasSemente)
              if (_buscar(programa, en, cursoDe(e)) case final w?) w,
        ];
        final toca = e > nivel && aberto;
        for (final w in palabras) {
          sumar(w, toca: toca);
        }
        if (toca && !palabras.every(sabida)) aberto = false;
      }
    }
    return List.unmodifiable([...novas.values, ...enMarcha.values]);
  }
}
