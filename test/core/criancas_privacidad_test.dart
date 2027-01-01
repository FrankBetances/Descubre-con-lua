import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/curriculum/planificador_franxas.dart';
import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/core/storage/local_store.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/criancas/xogo_lua.dart';

/// El gate del TERCER fichero que la app guarda en el aparato: `criancas.json`
/// (O-20261109-1, decidido por Frank el 9/11/2026).
///
/// La política de privacidad declara exactamente esto: de cada niño, el
/// nombre, la edad en años y el curso; cuál se vio el último; y por semana
/// del curso, sin fecha ni hora, qué palabras la persona adulta marcó como
/// «la entiende» o «la dice». Si aparece una clave más, o una hora, falla.
void main() {
  late Directory dir;
  setUp(() => dir = Directory.systemTemp.createTempSync('criancas_priv_'));
  tearDown(() => dir.deleteSync(recursive: true));

  test('criancas.json: solo estas claves, sin hora ni fecha', () async {
    final s = CriancasStore(
      store: LocalStore(
        fileName: CriancasStore.nomeFicheiro,
        overrideDirectory: dir.path,
      ),
    );
    await s.cargar();
    final a = await s.engadir(
      nome: 'Uxía',
      idade: 2,
      curso: 'curso_2_3',
      mesNacemento: 3,
      anoNacemento: 2024,
      rutinas: const ['bano', 'comida'],
      semanaAlta: CriancasStore.semana('curso_2_3', 9, 1),
    );
    final b = await s.engadir(
      nome: 'Antón',
      idade: 5,
      curso: 'curso_5_6',
      mesNacemento: 11,
      anoNacemento: 2021,
      promocionVistaAno: 2026,
      rutinas: const ['parque'],
      semanaAlta: CriancasStore.semana('curso_5_6', 9, 1),
    );
    await s.escoller(a.id);
    await s.observar(
      a.id,
      CriancasStore.semana('curso_2_3', 10, 2),
      'leaf',
      Observacion.entende,
      agora: DateTime(2026, 10, 6, 21, 48),
    );
    await s.observar(
      b.id,
      CriancasStore.semana('curso_5_6', 3, 4),
      'river',
      Observacion.di,
      agora: DateTime(2026, 10, 6, 21, 49),
    );
    await s.rexistrarEscoita(a.id, 'leaf');
    await s.gardarRespostaProba(
      a.id,
      Observacion.entende,
      palabrasSemente: const ['boat'],
      agora: DateTime(2026, 10, 6, 21, 51),
    );
    await s.completarProba(
      b.id,
      peldano: 3,
      semente: const {'map': Observacion.di},
      agora: DateTime(2026, 10, 6, 21, 52),
    );
    await s.rexistrarAxusteSemanal(
      a.id,
      mesCalendario: 10,
      semana: 3,
      agora: DateTime(2026, 10, 12, 9),
    );

    // O-20261109-3: el juego del niño con Lúa (XP, racha, insignias, armario).
    final c = CatalogoLua.lido!;
    await s.xogarHoxe(
      a.id,
      c,
      agora: DateTime(2026, 10, 6, 21, 47),
      semana: CriancasStore.semana('curso_2_3', 10, 2),
      palabrasDaSemana: ['leaf'],
    );
    await s.acariciar(a.id);
    await s.darPeixe(a.id, DateTime(2026, 10, 6, 21, 50));

    await s.rexistrarRetoIrmans(
      chave: 'curso_2_3__curso_3_4/10/2',
      idMenor: a.id,
      semanaMenor: CriancasStore.semana('curso_2_3', 10, 2),
      palabraMenor: 'water',
      obsMenor: Observacion.entende,
      idMaior: b.id,
      semanaMaior: CriancasStore.semana('curso_5_6', 10, 2),
      palabraMaior: 'tower',
      obsMaior: Observacion.di,
      agora: DateTime(2026, 10, 12, 9),
    );

    const sampleWord = TprWord(
      id: '2_3.setembro.s1.water',
      en: 'Water',
      gl: 'Auga',
      es: 'Agua',
      tprAction: LocalizedString(gl: 'Tocar a auga', es: 'Tocar el agua'),
      category: 'noun',
      nivel: 'prioritaria',
      curriculumOrder: 1,
    );
    const plan = HomeDailySessionPlan(
      sessionIndex: 1,
      cursoId: 'curso_2_3',
      newWords: [
        HomeSessionWordEntry(
          word: sampleWord,
          isNew: true,
          interactions: TprImportanceRepetitionEngine.fourInteractions,
          previousState: WordImportanceProgress(),
        ),
      ],
      reviewWords: [],
      totalDueReviewsCount: 0,
    );
    await s.rexistrarSesionRepeticion(
      a.id,
      plan,
      agora: DateTime(2026, 10, 6, 21, 53),
    );
    // O-20261226-2: una franja corta del mismo día, con ayuda pedida.
    await s.rexistrarFranxaCurta(
      a.id,
      plan,
      franxa: Franxa.banoNoche,
      retos: PlanificadorFranxas.retos(
        plan: plan,
        profile: s.repeticionDe(a.id),
        dia: '2026-10-06',
      ),
      needsHelp: true,
      agora: DateTime(2026, 10, 6, 21, 54),
    );

    final raw =
        File('${dir.path}/${CriancasStore.nomeFicheiro}').readAsStringSync();
    final j = json.decode(raw) as Map<String, dynamic>;

    expect(j.keys.toSet(), {
      'criancas',
      'activa',
      'observacions',
      'xogo',
      'repaso',
      'escoitas',
      'axustes',
      'retosIrmans',
      'repeticion',
    });
    final repeticion = j['repeticion'] as Map;
    expect(repeticion[a.id], isA<Map>());
    for (final porNeno in repeticion.values) {
      final m = porNeno as Map;
      expect(m.keys.toSet().difference(ChildRepetitionProfile.clavesJson),
          isEmpty);
      expect(m['sesion'], isA<int>());
      // El estado de hoy: día sin hora y solo identificadores.
      final hoxe = m['hoxe'] as Map;
      expect(hoxe.keys.toSet().difference(EstadoDia.clavesJson), isEmpty);
      expect(hoxe['dia'], '2026-10-06');
      expect(hoxe['curso'], 'curso_2_3');
      expect(hoxe['sesion'], isA<int>());
      for (final k in ['novas', 'repaso', 'mantemento', 'axuda', 'vistas']) {
        for (final v in (hoxe[k] as List? ?? const [])) {
          expect(v, sampleWord.id, reason: k);
        }
      }
      expect(hoxe['franxas'], containsAll(['libre', 'bano_noche']));
      final canais = {for (final c in Canal.values) c.code};
      for (final e in (hoxe['canles'] as Map).entries) {
        expect(e.key, sampleWord.id);
        expect(canais.containsAll((e.value as List).cast<String>()), isTrue);
      }
      for (final e in (hoxe['previstas'] as Map).entries) {
        expect(e.key, sampleWord.id);
        expect(e.value, inInclusiveRange(1, 4));
      }
      // O-20270101-1: solo la palabra y una marca de 0 a 2.
      for (final e in (m['marcas'] as Map).entries) {
        expect(e.key, isA<String>());
        expect(e.value, inInclusiveRange(0, 2));
      }
      for (final k in ['elegidas', 'apartadas']) {
        expect((m[k] as List? ?? const []).whereType<String>().length,
            (m[k] as List? ?? const []).length);
      }
      for (final w in (m['palabras'] as Map).values) {
        final wm = w as Map;
        expect(
          wm.keys.toSet().difference(WordImportanceProgress.clavesJson),
          isEmpty,
        );
        expect(wm['exposure_count'], isA<int>());
        expect(wm['sessions_seen'], isA<int>());
        expect(wm['next_review_session'], isA<int>());
        expect(wm['needs_help_count'], isA<int>());
        expect(
          wm['mastery_stage'],
          anyOf('new', 'learning', 'consolidating', 'checking', 'mastered'),
        );
      }
    }
    final rm = RegExp(r'^curso_\d_\d__curso_\d_\d/\d{1,2}/[1-5]$');
    for (final k in (j['retosIrmans'] as List)) {
      expect(rm.hasMatch(k.toString()), isTrue);
    }
    for (final g in (j['xogo'] as Map).values) {
      expect((g as Map).keys.toSet().difference(XogoLua.claves), isEmpty);
      // Las dos fechas del juego, en día y sin hora.
      expect(g['ultimoDia'], '2026-10-06');
      expect(g['comeu'], '2026-10-06');
    }
    const clavesCrianza = {
      'id',
      'nome',
      'idade',
      'curso',
      'mesNacemento',
      'anoNacemento',
      'promocionVistaAno',
      'rutinas',
      'semanasConMarcas',
      'ultimaSemanaMarca',
      'semanaAlta',
      'peldano',
      'probaCompletada',
      'xogoRespostas',
      'nivelEntende',
      'nivelDi',
      'cupo',
      'semanasBaixas',
      'semanasDiAlto',
    };
    final semana = RegExp(r'^curso_\d_\d/\d{1,2}/[1-5]$');
    for (final c in j['criancas'] as List) {
      final m = c as Map;
      expect(m.keys.toSet().difference(clavesCrianza), isEmpty);
      expect(m['idade'], isA<int>());
      if (m['mesNacemento'] != null) {
        expect(m['mesNacemento'], inInclusiveRange(1, 12));
      }
      if (m['anoNacemento'] != null) {
        expect(m['anoNacemento'], isA<int>());
      }
      if (m['rutinas'] != null) {
        expect(m['rutinas'], isA<List>());
      }
      if (m['semanasConMarcas'] != null) {
        expect(m['semanasConMarcas'], isA<int>());
      }
      if (m['ultimaSemanaMarca'] != null) {
        expect(semana.hasMatch(m['ultimaSemanaMarca'] as String), isTrue);
      }
      if (m['semanaAlta'] != null) {
        expect(semana.hasMatch(m['semanaAlta'] as String), isTrue);
      }
      if (m['peldano'] != null) {
        expect(m['peldano'], inInclusiveRange(1, 6));
      }
      if (m['probaCompletada'] != null) {
        expect(m['probaCompletada'], isA<bool>());
      }
      if (m['xogoRespostas'] != null) {
        expect(m['xogoRespostas'], everyElement(inInclusiveRange(0, 2)));
      }
      for (final k in ['nivelEntende', 'nivelDi']) {
        if (m[k] != null) expect(m[k], inInclusiveRange(-1, 11));
      }
      if (m['cupo'] != null) {
        expect(m['cupo'], inInclusiveRange(1, 7));
      }
    }
    const clavesAxuste = {'taxa', 'capa', 'cupo', 'peldano', 'consolidando'};
    final axustes = j['axustes'] as Map;
    expect(axustes[a.id], isNotEmpty);
    for (final porNeno in axustes.values) {
      for (final e in (porNeno as Map).entries) {
        expect(semana.hasMatch(e.key as String), isTrue);
        final m = e.value as Map;
        expect(m.keys.toSet().difference(clavesAxuste), isEmpty);
      }
    }
    for (final porNeno in (j['observacions'] as Map).values) {
      for (final e in (porNeno as Map).entries) {
        expect(
          semana.hasMatch(e.key as String),
          isTrue,
          reason: 'semana sin fecha: ${e.key}',
        );
        for (final v in (e.value as Map).values) {
          expect(v, anyOf(1, 2));
        }
      }
    }
    const clavesTarxeta = {
      'id',
      'lemma',
      'difficulty',
      'stability',
      'retrievability',
      'reps',
      'lapses',
      'lastReviewDate',
      'nextDueDate',
      'scheduledDays',
      'state',
    };
    final soloDia = RegExp(r'^\d{4}-\d{2}-\d{2}$');
    final repaso = j['repaso'] as Map;
    expect(repaso, isNotEmpty);
    for (final porNeno in repaso.values) {
      for (final card in (porNeno as Map).values) {
        final m = card as Map;
        expect(m.keys.toSet().difference(clavesTarxeta), isEmpty);
        expect(soloDia.hasMatch(m['lastReviewDate'] as String), isTrue);
        expect(soloDia.hasMatch(m['nextDueDate'] as String), isTrue);
      }
    }
    final escoitas = j['escoitas'] as Map;
    expect(escoitas[a.id]['leaf'], greaterThanOrEqualTo(2));
    for (final porNeno in escoitas.values) {
      for (final v in (porNeno as Map).values) {
        expect(v, isA<int>());
        expect(v as int, greaterThan(0));
      }
    }
    // Ni una hora, ni milisegundos desde 1970.
    expect(RegExp(r'\d{2}:\d{2}').hasMatch(raw), isFalse);
    expect(RegExp(r'\d{10,}').hasMatch(raw), isFalse);
  });
}
