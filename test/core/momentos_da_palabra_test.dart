// O-20270101-1. Guarda de la orden de Frank: «no va a necesitar las mismas
// repeticiones; si ya sabe algo o lo asimila rápido podemos pasar a otra» y
// «algún sistema que permita decidir al padre qué palabras entran a repetirse
// y cuáles no se repiten».
import 'dart:io';

import 'package:descubre_con_lua/core/curriculum/planificador_franxas.dart';
import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:flutter_test/flutter_test.dart';

typedef Motor = TprImportanceRepetitionEngine;

void main() {
  late ProgramaTpr programa;
  setUpAll(() async {
    programa = await ProgramaTpr.cargar(
      stringLoader: (p) async => File(p).readAsStringSync(),
    );
  });

  /// [sesions] días; [sabe] dice lo que pasa al preguntar cada palabra.
  ({ChildRepetitionProfile perfil, Map<String, List<int>> saidas}) curso(
    CursoTpr c,
    int sesions,
    bool? Function(TprWord w) sabe, {
    ChildRepetitionProfile perfil = const ChildRepetitionProfile(),
  }) {
    final saidas = <String, List<int>>{};
    for (var d = 1; d <= sesions; d++) {
      final plan = Motor.buildDailySession(curso: c, profile: perfil);
      for (final e in plan.allEntries) {
        (saidas[e.word.id] ??= []).add(d);
      }
      perfil = Motor.applySession(
        plan: plan,
        profile: perfil,
        acertosByWordId: {
          for (final e in plan.allEntries)
            if (sabe(e.word) case final a?) e.word.id: a,
        },
      );
    }
    return (perfil: perfil, saidas: saidas);
  }

  test('quien ya dice una palabra la ve dos veces y queda guardada', () {
    for (final c in programa.cursos) {
      final w = c.meses.first.semanas.first.palabras.first;
      final r = curso(
        c,
        19,
        (x) => x.en == w.en ? true : null,
        perfil: const ChildRepetitionProfile().conMarca(w.en, 2),
      );
      expect(r.saidas[w.id], hasLength(2), reason: '${c.id} ${w.en}');
      expect(r.perfil.progressFor(w.id).masteryStage, WordMasteryStage.mastered,
          reason: '${c.id} ${w.en}');
    }
  });

  test('quien acierta todo conoce más palabras con muchas menos repeticiones',
      () {
    for (final c in programa.cursos) {
      final rapido = curso(c, 60, (_) => true);
      final normal = curso(c, 60, (_) => null);
      expect(rapido.saidas.length, greaterThan(normal.saidas.length),
          reason: c.id);
      for (final e in rapido.saidas.entries) {
        // Dos días de práctica, dos comprobaciones y los dos saludos.
        expect(e.value.length, lessThanOrEqualTo(6), reason: e.key);
      }
    }
  });

  test('a quien le cuesta conserva sus repeticiones', () {
    for (final c in programa.cursos) {
      final custa = curso(c, 60, (_) => false);
      for (final e in custa.perfil.palabras.entries) {
        expect(e.value.masteryStage, isNot(WordMasteryStage.checking),
            reason: e.key);
      }
      final primeira = custa.saidas.entries.first;
      expect(primeira.value.length, greaterThanOrEqualTo(8), reason: c.id);
    }
  });

  test('un fallo en la comprobación devuelve la palabra a práctica', () {
    final c = programa.cursos.first;
    final w = c.meses.first.semanas.first.palabras.first;
    const est = WordImportanceProgress(
      masteryStage: WordMasteryStage.checking,
      exposureCount: 8,
      acertos: 1,
    );
    final despois = Motor.computeNextProgress(
      word: w,
      current: est,
      sessionIndex: 10,
      exposuresDelivered: 1,
      acertou: false,
    );
    expect(despois.masteryStage, WordMasteryStage.learning);
    expect(despois.nextReviewSession, 11);
    expect(despois.acertos, 0);
  });

  test('«No se repite» no sale en la sesión ni en lo que vuelve hoy', () async {
    for (final c in programa.cursos) {
      final w = c.meses.first.semanas.first.palabras.first;
      var perfil = const ChildRepetitionProfile()
          .conEleccion(w.en, EleccionPalabra.nonRepite);
      final r = curso(c, 30, (_) => null, perfil: perfil);
      expect(r.saidas.keys, isNot(contains(w.id)), reason: c.id);
      // Con el día ya empezado, también.
      const dia = '2027-01-04';
      perfil = const ChildRepetitionProfile();
      final plan =
          PlanificadorFranxas.planDoDia(curso: c, profile: perfil, dia: dia);
      final primeira = plan.allEntries.first.word;
      perfil = PlanificadorFranxas.rexistrar(
        profile: perfil,
        plan: plan,
        dia: dia,
        franxa: Franxa.manana,
        traballadas: {primeira.id: Canal.miniReto},
      ).perfil.conEleccion(primeira.en, EleccionPalabra.nonRepite);
      expect(
        [
          for (final e in PlanificadorFranxas.planDoDia(
                  curso: c, profile: perfil, dia: dia)
              .allEntries)
            e.word.id
        ],
        isNot(contains(primeira.id)),
        reason: c.id,
      );
    }
    final store = CriancasStore.enMemoria(const [
      Crianza(id: 'n1', nome: 'Noa', idade: 4, curso: 'curso_4_5'),
    ]);
    final d0 = DateTime(2027, 1, 4, 10);
    await store.observar('n1', 'curso_4_5/1/1', 'Tree', Observacion.entende,
        agora: d0);
    final tarde = d0.add(const Duration(days: 60));
    expect(
        store
            .tarxetasVencidas('n1', agora: tarde)
            .map((t) => t.lemma.toLowerCase()),
        {
          'tree',
        });
    await store.elixir('n1', 'Tree', EleccionPalabra.nonRepite);
    expect(store.tarxetasVencidas('n1', agora: tarde), isEmpty);
    await store.elixir('n1', 'Tree', EleccionPalabra.lua);
    expect(store.tarxetasVencidas('n1', agora: tarde), hasLength(1));
  });

  test('lo elegido entra primero, aunque sea de otra semana', () {
    for (final c in programa.cursos) {
      final lonxe = c.meses.last.semanas.last.palabras.last;
      final semana = c.meses.first.semanas.first;
      final plan = Motor.buildDailySession(
        curso: c,
        profile: const ChildRepetitionProfile()
            .conEleccion(lonxe.en, EleccionPalabra.repite),
        foco: semana.palabras.take(4).toList(),
        semana: (mes: c.meses.first.mesCalendario, semana: semana.semana),
      );
      expect(plan.newWords.first.word.id, lonxe.id, reason: c.id);
    }
  });

  test('lo que la familia marcó antes entra en el sistema nuevo y vuelve igual',
      () {
    final p = const ChildRepetitionProfile()
        .conEleccion('Tree', EleccionPalabra.nonRepite)
        .conMarca('Sun', 2)
        .conMarca('Moon', 1);
    final j = p.toJson();
    expect(ChildRepetitionProfile.clavesJson, containsAll(j.keys));
    final v = ChildRepetitionProfile.fromJson(j);
    expect(v.apartadas, {'tree'});
    expect(v.marcas, {'sun': 2, 'moon': 1});
  });
}
