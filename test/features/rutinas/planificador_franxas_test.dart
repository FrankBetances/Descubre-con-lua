import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/curriculum/planificador_franxas.dart';
import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/core/storage/local_store.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';

/// O-20261226-2: un día cuenta una vez, se haga una franja o cinco. En las
/// cinco edades, con el catálogo real de palabras.
const cursos = [
  'curso_0_2',
  'curso_2_3',
  'curso_3_4',
  'curso_4_5',
  'curso_5_6',
];

const libre = [Franxa.libre];
const tres = [Franxa.manana, Franxa.comida, Franxa.libre];
const cinco = [
  Franxa.manana,
  Franxa.comida,
  Franxa.tarde,
  Franxa.banoNoche,
  Franxa.libre,
];
const unaCurta = [Franxa.manana];
const tresCurtas = [Franxa.manana, Franxa.comida, Franxa.tarde];
const catroCurtas = [
  Franxa.manana,
  Franxa.comida,
  Franxa.tarde,
  Franxa.banoNoche,
];

String diaN(int d) => PlanificadorFranxas.dia(DateTime(2026, 9, 1 + d));

Map<String, dynamic> senHoxe(ChildRepetitionProfile p) =>
    p.toJson()..remove('hoxe');

class Simulacion {
  ChildRepetitionProfile perfil = const ChildRepetitionProfile();
  final primeiro = <String, int>{};
  final dominada = <String, int>{};
  final dias = <String, Set<int>>{};

  void anota(int d, Iterable<String> ids) {
    for (final id in ids) {
      primeiro.putIfAbsent(id, () => d);
      if (!dominada.containsKey(id)) (dias[id] ??= {}).add(d);
      if (perfil.progressFor(id).masteryStage == WordMasteryStage.mastered) {
        dominada.putIfAbsent(id, () => d);
      }
    }
  }

  int get mediana {
    final v = [for (final e in dominada.entries) e.value - primeiro[e.key]! + 1]
      ..sort();
    return v.isEmpty ? -1 : v[v.length ~/ 2];
  }
}

/// El motor nuevo: cada día, las franjas de [franxas], comprobando en cada una
/// las reglas del día.
Simulacion simular(CursoTpr curso, List<Franxa> franxas, {int dias = 60}) {
  final s = Simulacion();
  for (var d = 0; d < dias; d++) {
    final dia = diaN(d);
    Set<String>? doDia;
    final entregadas = <String, int>{};
    final antes = s.perfil;
    var segundosCurtas = 0;
    for (final f in franxas) {
      final plan = PlanificadorFranxas.planDoDia(
          curso: curso, profile: s.perfil, dia: dia);
      final ids = {for (final e in plan.allEntries) e.word.id};
      doDia ??= ids;
      expect(ids, doDia, reason: '${curso.id} día $d ${f.code}: mismas');
      final Map<String, Canal?> traballadas;
      if (f == Franxa.libre) {
        traballadas = {for (final id in ids) id: null};
      } else {
        final retos =
            PlanificadorFranxas.retos(plan: plan, profile: s.perfil, dia: dia);
        expect(retos.length,
            lessThanOrEqualTo(PlanificadorFranxas.microRetosPorFranxa));
        if (retos.any((r) => r.canal != null)) {
          segundosCurtas += PlanificadorFranxas.segundosDaFranxa(retos.length);
        }
        final hoxe = PlanificadorFranxas.vixente(s.perfil, dia, curso.id);
        for (final r in retos) {
          if (r.canal == null) continue;
          expect(hoxe?.canles[r.palabra.id] ?? const <Canal>{},
              isNot(contains(r.canal)),
              reason: '${r.palabra.id} repite canal el día $d');
        }
        traballadas = {
          for (final r in retos)
            if (r.canal != null) r.palabra.id: r.canal,
        };
      }
      final res = PlanificadorFranxas.rexistrar(
        profile: s.perfil,
        plan: plan,
        dia: dia,
        franxa: f,
        traballadas: traballadas,
      );
      s.perfil = res.perfil;
      for (final e in res.entregadas.entries) {
        entregadas[e.key] = (entregadas[e.key] ?? 0) + e.value;
      }
      s.anota(d, res.entregadas.keys);
    }
    expect(segundosCurtas, lessThanOrEqualTo(420));
    expect(s.perfil.sesion - antes.sesion, inInclusiveRange(0, 1));
    for (final e in entregadas.entries) {
      expect(e.value, inInclusiveRange(1, 4), reason: '${e.key} día $d');
      final a = antes.progressFor(e.key);
      final p = s.perfil.progressFor(e.key);
      expect(p.sessionsSeen - a.sessionsSeen, 1, reason: '${e.key} día $d');
      expect(p.exposureCount, lessThanOrEqualTo(40));
    }
  }
  return s;
}

/// El motor de antes: [sesions] cápsulas al día, cada una una sesión entera.
Simulacion simularVello(CursoTpr curso, int sesions, {int dias = 60}) {
  final s = Simulacion();
  for (var d = 0; d < dias; d++) {
    for (var i = 0; i < sesions; i++) {
      final plan = TprImportanceRepetitionEngine.buildDailySession(
          curso: curso, profile: s.perfil);
      s.perfil = TprImportanceRepetitionEngine.applySession(
          plan: plan, profile: s.perfil);
      s.anota(d, [for (final e in plan.allEntries) e.word.id]);
    }
  }
  return s;
}

void main() {
  late ProgramaTpr programa;
  setUpAll(() async {
    programa = await ProgramaTpr.cargar(
        stringLoader: (p) async => File(p).readAsStringSync());
  });

  CursoTpr curso(String id) => programa.curso(id)!;

  test('60 días: la tabla de las cinco edades y sus mínimos', () {
    final filas = <String>[
      'edad | 1 (libre) | 3 | 5 | 1 corta | 3 cortas | 4 cortas | vello 1 | vello 3',
    ];
    for (final id in cursos) {
      final c = curso(id);
      final niveis = {
        for (final m in c.meses)
          for (final s in m.semanas)
            for (final w in s.palabras) w.id: w.nivel,
      };
      final celas = <String>[id];
      for (final franxas in [
        libre,
        tres,
        cinco,
        unaCurta,
        tresCurtas,
        catroCurtas,
      ]) {
        final s = simular(c, franxas);
        celas.add('${s.mediana} (${s.dominada.length})');
        for (final w in s.dominada.keys) {
          expect(
            s.dias[w]!.length,
            greaterThanOrEqualTo(niveis[w] == 'prioritaria' ? 8 : 6),
            reason: '$id $w ${franxas.map((f) => f.code)}',
          );
        }
      }
      for (final n in [1, 3]) {
        final s = simularVello(c, n);
        celas.add('${s.mediana} (${s.dominada.length})');
      }
      filas.add(celas.join(' | '));
    }
    // ignore: avoid_print
    print('Mediana de días hasta dominar (palabras dominadas)\n'
        '${filas.join('\n')}');
  });

  test('`libre` sola deja exactamente lo mismo que el motor de antes', () {
    for (final id in cursos) {
      final novo = simular(curso(id), libre);
      final vello = simularVello(curso(id), 1);
      expect(senHoxe(novo.perfil), senHoxe(vello.perfil), reason: id);
      expect(novo.perfil.sesion, 60);
    }
  });

  // F-20261226-1: con solo franjas cortas no se dominaba ninguna en 60 días.
  test('solo con las cuatro franjas cortas también se domina', () {
    for (final id in cursos) {
      final s = simular(curso(id), catroCurtas);
      expect(s.dominada.length, greaterThanOrEqualTo(10), reason: id);
      expect(s.mediana, lessThanOrEqualTo(25), reason: id);
    }
  });

  test('en las franjas cortas cada palabra vuelve por otro canal', () {
    for (final id in cursos) {
      final s = simular(curso(id), catroCurtas, dias: 1);
      final canles = s.perfil.hoxe!.canles;
      expect(canles.length, PlanificadorFranxas.microRetosPorFranxa);
      for (final c in canles.values) {
        expect(c, Canal.values.toSet(), reason: id);
      }
    }
  });

  test('cortas y después libre: el día acaba igual que solo libre', () {
    for (final id in cursos) {
      final s = simular(curso(id), cinco, dias: 20);
      final so = simular(curso(id), libre, dias: 20);
      expect(senHoxe(s.perfil), senHoxe(so.perfil), reason: id);
    }
  });

  test('cambio de día: el estado se vacía y la sesión avanza una vez', () {
    for (final id in cursos) {
      final s = simular(curso(id), cinco, dias: 1);
      expect(s.perfil.sesion, 1);
      expect(s.perfil.hoxe!.franxas, cinco.toSet());
      final plan = PlanificadorFranxas.planDoDia(
          curso: curso(id), profile: s.perfil, dia: diaN(1));
      expect(plan.sessionIndex, 2);
      expect(PlanificadorFranxas.vixente(s.perfil, diaN(1), id), isNull);
      final retos = PlanificadorFranxas.retos(
          plan: plan, profile: s.perfil, dia: diaN(1));
      expect(retos.first.canal, Canal.accionTpr);
      final res = PlanificadorFranxas.rexistrar(
        profile: s.perfil,
        plan: plan,
        dia: diaN(1),
        franxa: Franxa.tarde,
        traballadas: {for (final r in retos) r.palabra.id: r.canal},
      );
      expect(res.perfil.hoxe!.dia, diaN(1));
      expect(res.perfil.hoxe!.franxas, {Franxa.tarde});
      expect(res.perfil.sesion, 2);
    }
  });

  test('la ayuda se aplica como mucho una vez al día', () {
    for (final id in cursos) {
      var p = const ChildRepetitionProfile();
      final plan = PlanificadorFranxas.planDoDia(
          curso: curso(id), profile: p, dia: diaN(0));
      final w = plan.allEntries.first.word.id;
      for (final canal in Canal.values) {
        p = PlanificadorFranxas.rexistrar(
          profile: p,
          plan: plan,
          dia: diaN(0),
          franxa: Franxa.manana,
          traballadas: {w: canal},
          axuda: {w},
        ).perfil;
      }
      final st = p.progressFor(w);
      expect(st.needsHelpCount, 1, reason: id);
      expect(st.sessionsSeen, 1);
      expect(st.exposureCount, 4);
      expect(st.nextReviewSession, 2);
    }
  });

  test('un criancas.json antiguo carga y sigue contando', () async {
    for (final id in cursos) {
      final dir = Directory.systemTemp.createTempSync('franxas_vello_');
      addTearDown(() => dir.deleteSync(recursive: true));
      final vello = simularVello(curso(id), 1, dias: 3).perfil;
      expect(vello.toJson().containsKey('hoxe'), isFalse);
      File('${dir.path}/criancas.json').writeAsStringSync(json.encode({
        'criancas': [
          {'id': 'c1', 'nome': 'Uxía', 'idade': 3, 'curso': id},
        ],
        'activa': 'c1',
        'repeticion': {'c1': vello.toJson()},
      }));
      CriancasStore novo() => CriancasStore(
            store: LocalStore(
                fileName: CriancasStore.nomeFicheiro,
                overrideDirectory: dir.path),
          );
      final s = novo();
      await s.cargar();
      expect(s.repeticionDe('c1').sesion, 3);
      expect(s.repeticionDe('c1').hoxe, isNull);
      final agora = DateTime(2026, 10, 6, 21, 47);
      final dia = PlanificadorFranxas.dia(agora);
      final plan = PlanificadorFranxas.planDoDia(
          curso: curso(id), profile: s.repeticionDe('c1'), dia: dia);
      await s.rexistrarFranxaCurta(
        'c1',
        plan,
        franxa: Franxa.manana,
        retos: PlanificadorFranxas.retos(
            plan: plan, profile: s.repeticionDe('c1'), dia: dia),
        agora: agora,
      );
      await s.rexistrarSesionRepeticion('c1', plan, agora: agora);
      await s.rexistrarSesionRepeticion('c1', plan, agora: agora);
      final outra = novo();
      await outra.cargar();
      final p = outra.repeticionDe('c1');
      expect(p.sesion, 4, reason: id);
      expect(p.hoxe!.dia, '2026-10-06');
      expect(p.hoxe!.franxas, {Franxa.manana, Franxa.libre});
      // El plan reconstruido es el guardado.
      final igual = PlanificadorFranxas.planDoDia(
          curso: curso(id), profile: p, dia: dia, palabra: programa.palabra);
      expect([for (final e in igual.allEntries) e.word.id],
          [for (final e in plan.allEntries) e.word.id]);
      expect([for (final e in igual.allEntries) e.plannedExposures],
          [for (final e in plan.allEntries) e.plannedExposures]);
    }
  });

  test('las palabras elegidas antes de la primera sesión no se pierden',
      () async {
    final dir = Directory.systemTemp.createTempSync('franxas_elixidas_');
    addTearDown(() => dir.deleteSync(recursive: true));
    File('${dir.path}/criancas.json').writeAsStringSync(json.encode({
      'criancas': [
        {'id': 'c1', 'nome': 'Uxía', 'idade': 3, 'curso': 'curso_3_4'},
      ],
      'activa': 'c1',
      'repeticion': {
        'c1': {
          'sesion': 0,
          'palabras': <String, dynamic>{},
          'elegidas': ['mum'],
        },
      },
    }));
    final s = CriancasStore(
      store: LocalStore(
          fileName: CriancasStore.nomeFicheiro, overrideDirectory: dir.path),
    );
    await s.cargar();
    expect(s.repeticionDe('c1').elegidas, {'mum'});
  });

  test('las rutinas elegidas proponen sus franjas', () {
    expect(Franxa.suxeridas(['vestirse', 'comida']),
        {Franxa.manana, Franxa.comida});
    expect(Franxa.suxeridas(['coche', 'parque']), {Franxa.tarde});
    expect(Franxa.suxeridas(['bano', 'durmir']), {Franxa.banoNoche});
  });
}
