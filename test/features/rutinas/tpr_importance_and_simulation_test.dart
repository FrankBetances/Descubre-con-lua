import 'dart:convert';
import 'dart:io';

import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/core/storage/local_store.dart';
import 'package:descubre_con_lua/data/models/conto_dialogado_model.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/daily_micro_capsules_planner.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  late ProgramaTpr programa;
  late Set<String> steamKeys;

  setUpAll(() async {
    programa = await ProgramaTpr.cargar(
      stringLoader: (path) => File(path).readAsString(),
    );
    final steamJson = jsonDecode(
      File('assets/content/steam/steam_do_mes.json').readAsStringSync(),
    ) as Map<String, dynamic>;
    steamKeys = {
      for (final e in (steamJson['experimentos'] as List).cast<Map>())
        '${e['curso']}/${e['mes']}',
    };
  });

  group(
      'O-20261215-1 · Paso 4.1: integridad curricular in-place en assets/content/tpr/',
      () {
    test(
        '4256 huecos, cada palabra en su edad, y al menos las 3945 palabras inglesas distintas; ids únicos y en el CSV',
        () {
      final csvLines = File('tools/tpr_clasificacion.csv')
          .readAsLinesSync()
          .where((l) => l.trim().isNotEmpty)
          .toList();
      expect(csvLines.length,
          4257); // cabecera + los 4256 huecos (O-20261220-3, O-20261221-4)

      final csvIds = <String>{};
      for (final line in csvLines.skip(1)) {
        csvIds.add(line.split(',').first.trim());
      }
      expect(csvIds.length, csvLines.length - 1);

      final ids = <String>{};
      final distinctEn = <String>{};
      var total = 0;

      for (final c in programa.cursos) {
        for (final m in c.meses) {
          for (final s in m.semanas) {
            for (final w in s.palabras) {
              total++;
              expect(ids.add(w.id), isTrue, reason: 'id duplicado: ${w.id}');
              distinctEn.add(w.en.trim().toLowerCase());
            }
          }
        }
      }

      expect(total, csvIds.length);
      // O-20261220-2: las de otra edad no se pierden, van al archivo.
      final archivo = jsonDecode(
          File('tools/curriculo/archivo_palabras_fuera_de_edad.json')
              .readAsStringSync()) as Map<String, dynamic>;
      for (final v in archivo.values) {
        for (final p in (v as List).cast<Map>()) {
          distinctEn.add((p['en'] as String).trim().toLowerCase());
        }
      }
      expect(distinctEn.length, greaterThanOrEqualTo(3945));
      expect(ids, csvIds);
    });

    test(
        'cero frases/complejas en 0-2 y 2-3, 5 pilares STEAM por curso, tema semanal, STEAM mensual y orden de niveles',
        () {
      const fivePillars = {
        'science',
        'technology',
        'engineering',
        'arts',
        'maths',
      };
      const nivelRank = {
        'prioritaria': 0,
        'frecuente': 1,
        'complementaria': 2,
      };

      for (final c in programa.cursos) {
        final pilaresCurso = <String>{};
        var expectedOrder = 0;

        for (final m in c.meses) {
          expect(
            steamKeys.contains('${c.id}/${m.mesCalendario}'),
            isTrue,
            reason: 'Falta STEAM para ${c.id}/${m.mesCalendario}',
          );

          for (final s in m.semanas) {
            expect(s.tema.hasParity, isTrue,
                reason: '${c.id} m${m.mesCalendario} s${s.semana} sin tema');
            var lastRank = -1;
            for (final w in s.palabras) {
              if (c.id == 'curso_0_2' || c.id == 'curso_2_3') {
                final wordTokens =
                    RegExp(r'[a-z]+').allMatches(w.en.toLowerCase()).length;
                expect(
                  w.category,
                  isNot('complex'),
                  reason: '${w.id} (complex) prohibida en ${c.id}',
                );
                if (w.category == 'phrase') {
                  expect(
                    wordTokens,
                    lessThanOrEqualTo(1),
                    reason:
                        '${w.id} (${w.en}) frase multipalabra prohibida en ${c.id}',
                  );
                }
                if (w.nivel == 'prioritaria' || w.nivel == 'frecuente') {
                  expect(
                    wordTokens,
                    lessThanOrEqualTo(2),
                    reason:
                        '${w.id} (${w.en}) >2 palabras prohibida en ${w.nivel} de ${c.id}',
                  );
                }
              }

              expect(
                nivelRank.containsKey(w.nivel),
                isTrue,
                reason: '${w.id} sin nivel válido (${w.nivel})',
              );
              final rank = nivelRank[w.nivel]!;
              expect(
                rank,
                greaterThanOrEqualTo(lastRank),
                reason:
                    '${c.id} m${m.mesCalendario} s${s.semana}: ${w.id} (${w.nivel}) rompe el orden prioritaria->frecuente->complementaria',
              );
              lastRank = rank;

              pilaresCurso.add(w.steamPillar);
              expectedOrder++;
              expect(
                w.curriculumOrder,
                expectedOrder,
                reason: '${w.id}: curriculum_order fuera de secuencia',
              );
            }
          }
        }

        expect(
          pilaresCurso.containsAll(fivePillars),
          isTrue,
          reason: '${c.id} debe incluir los 5 pilares STEAM ($pilaresCurso)',
        );
      }
    });
  });

  group('O-20261215-1 · Pasos 2.7 y 3: migración, aula, cápsulas y cuentos',
      () {
    test(
        'migrarObservacionsConPrograma conserva 100% de marcas al reubicar palabras',
        () async {
      final dir = Directory.systemTemp.createTempSync('lua_migra_obs_');
      try {
        final store = CriancasStore(
          store: LocalStore(
            fileName: CriancasStore.nomeFicheiro,
            overrideDirectory: dir.path,
          ),
        );
        await store.cargar();
        final neno = await store.engadir(
          nome: 'Brais',
          idade: 1,
          curso: 'curso_0_2',
        );

        // Simulamos marcas guardadas en semanas antiguas antes de la reubicación
        final oldWeek = CriancasStore.semana('curso_0_2', 9, 1);
        await store.observar(
            neno.id, oldWeek, 'Hello, little one!', Observacion.entende);
        await store.observar(neno.id, oldWeek, 'Cot', Observacion.di);

        final migradas = await store.migrarObservacionsConPrograma(programa);
        expect(migradas, greaterThanOrEqualTo(1));

        // Ninguna marca se pierde: todas siguen accesibles en su nueva semana
        final reload = CriancasStore(
          store: LocalStore(
            fileName: CriancasStore.nomeFicheiro,
            overrideDirectory: dir.path,
          ),
        );
        await reload.cargar();
        final raw = File('${dir.path}/${CriancasStore.nomeFicheiro}')
            .readAsStringSync();
        expect(raw, contains('Hello, little one!'));
        expect(raw, contains('Cot'));
      } finally {
        dir.deleteSync(recursive: true);
      }
    });

    test(
        'DailyMicroCapsulesPlanner.resolveActiveDailyWords usa el motor por importancia sin palabras fijas',
        () {
      final curso02 = programa.curso('curso_0_2')!;
      final words = DailyMicroCapsulesPlanner.resolveActiveDailyWords(
        cursoId: 'curso_0_2',
        cursoTpr: curso02,
        childProfile: const ChildRepetitionProfile(),
      );
      expect(words, isNotEmpty);
      expect(words.length, lessThanOrEqualTo(2));
      // No debe inyectar tiptoe/tall/short fijos en 0-2
      final lower = words.map((w) => w.word.toLowerCase()).toSet();
      expect(lower, isNot(contains('tiptoe')));
      expect(lower, isNot(contains('tall')));
      expect(lower, isNot(contains('short')));
    });

    test(
        'aula: WeeklyTprScheduler devuelve prioritarias en +1,+2,+3,+5,+8, frecuentes en +1,+2,+4,+8 y ninguna complementaria',
        () {
      final curso = programa.curso('curso_3_4')!;
      final week0 = curso.meses.first.semanas.first;
      final prioIds =
          week0.palabras.where((w) => w.esPrioritaria).map((w) => w.id).toSet();
      final frecIds =
          week0.palabras.where((w) => w.esFrecuente).map((w) => w.id).toSet();
      final compIds = week0.palabras
          .where((w) => w.esComplementaria)
          .map((w) => w.id)
          .toSet();

      expect(prioIds, isNotEmpty);

      for (final offset in [1, 2, 3, 5, 8]) {
        final deferred =
            WeeklyTprScheduler.deferredReviewsForWeek(curso, offset);
        final defIds = deferred.map((w) => w.id).toSet();
        expect(defIds.containsAll(prioIds), isTrue,
            reason: 'Prioritarias de semana 0 deben volver en +$offset');
        expect(defIds.intersection(compIds), isEmpty,
            reason:
                'Complementarias no vuelven en repasos diferidos (+$offset)');
      }

      if (frecIds.isNotEmpty) {
        for (final offset in [1, 2, 4, 8]) {
          final deferred =
              WeeklyTprScheduler.deferredReviewsForWeek(curso, offset);
          final defIds = deferred.map((w) => w.id).toSet();
          expect(defIds.containsAll(frecIds), isTrue,
              reason: 'Frecuentes de semana 0 deben volver en +$offset');
        }
      }
    });

    test(
        'cuentos dialógicos priorizan palabras en learning/consolidating y prioritarias',
        () {
      final curso = programa.curso('curso_2_3')!;
      final prioWord = curso.meses
          .expand((m) => m.semanas)
          .expand((s) => s.palabras)
          .firstWhere((w) => w.esPrioritaria);
      final frecWord = curso.meses
          .expand((m) => m.semanas)
          .expand((s) => s.palabras)
          .firstWhere((w) => w.esFrecuente);

      final profile = ChildRepetitionProfile(
        sesion: 3,
        palabras: {
          prioWord.id: const WordImportanceProgress(
            exposureCount: 8,
            sessionsSeen: 2,
            masteryStage: WordMasteryStage.learning,
            nextReviewSession: 4,
          ),
          frecWord.id: const WordImportanceProgress(
            exposureCount: 8,
            sessionsSeen: 2,
            masteryStage: WordMasteryStage.learning,
            nextReviewSession: 4,
          ),
        },
      );

      final stories = [
        const ContoDialogado(
          id: 'HIS-A',
          cohorte: '2-3',
          unidade: 'u1',
          titulo: LocalizedString(gl: 'Sen activas', es: 'Sin activas'),
          tituloEn: 'None',
          palabrasDiana: ['zzzzz'],
          fraseLua: null,
          laminas: [],
        ),
        ContoDialogado(
          id: 'HIS-B',
          cohorte: '2-3',
          unidade: 'u1',
          titulo:
              const LocalizedString(gl: 'Con frecuente', es: 'Con frecuente'),
          tituloEn: 'Frec',
          palabrasDiana: [frecWord.en],
          fraseLua: null,
          laminas: const [],
        ),
        ContoDialogado(
          id: 'HIS-C',
          cohorte: '2-3',
          unidade: 'u1',
          titulo: const LocalizedString(
              gl: 'Con prioritaria', es: 'Con prioritaria'),
          tituloEn: 'Prio',
          palabrasDiana: [prioWord.en],
          fraseLua: null,
          laminas: const [],
        ),
      ];

      final ranked = TprImportanceRepetitionEngine.prioritizeDialogicStories(
        stories: stories,
        profile: profile,
        curso: curso,
      );
      expect(ranked.map((s) => s.id).toList(), ['HIS-C', 'HIS-B', 'HIS-A']);
    });
  });

  group(
      'O-20261215-1 · Paso 4.2: simulación de 200 sesiones sobre el catálogo real',
      () {
    test(
        'curso escolar completo (200 sesiones) en los 5 cursos: las palabras que elige la familia se dominan (30-40 en 8 sesiones), <=300s y sin cola creciente',
        () {
      for (final curso in programa.cursos) {
        // O-20261218-1, orden de Frank: entran todas las palabras y la familia
        // decide cuáles son las más importantes; esas se repiten hasta
        // dominarlas. Aquí la familia elige las prioritarias del primer
        // trimestre; ningún otro dominio se exige dentro del curso.
        final elegidas = <String>{
          for (final m in curso.meses)
            if (const [9, 10, 11, 12].contains(m.mesCalendario))
              for (final s in m.semanas)
                for (final w in s.palabras)
                  if (w.esPrioritaria) ChildRepetitionProfile.clave(w.en),
        };
        expect(elegidas, isNotEmpty, reason: curso.id);
        var profile = ChildRepetitionProfile(elegidas: elegidas);
        var quedan = elegidas;
        final masteryExposuresPrio = <String, int>{};
        final masteryExposuresFrec = <String, int>{};
        final allWords = <String, TprWord>{
          for (final m in curso.meses)
            for (final s in m.semanas)
              for (final w in s.palabras)
                w.id: TprImportanceRepetitionEngine.paraFamilia(w, profile),
        };

        final crudas = <String, TprWord>{
          for (final m in curso.meses)
            for (final s in m.semanas)
              for (final w in s.palabras) w.id: w,
        };
        var maxActivas = 0;
        final empezo = <String, int>{};
        var maxDuration = 0;
        var maxDueReviews = 0;
        var endDueReviews = 0;

        for (var session = 1; session <= 200; session++) {
          final plan = TprImportanceRepetitionEngine.buildDailySession(
            curso: curso,
            profile: profile,
            sessionIndex: session,
          );

          expect(
            plan.fitsInFiveMinutes,
            isTrue,
            reason:
                '${curso.id} sesión $session supera 300s (${plan.estimatedDurationSeconds}s)',
          );
          // O-20261221-8, Frank: «Se van eliminando cuando los padres lo
          // consideren si no se amplia la sesion». Aquí la familia no quita
          // ninguna: la ampliación lleva solo repasos de dominadas, hasta 120 s.
          expect(plan.fitsWithExtension, isTrue,
              reason: '${curso.id} sesión $session supera 420s');
          for (final e in plan.allEntries.where((e) => e.isExtension)) {
            expect(e.isMaintenance, isTrue);
          }
          if (plan.estimatedDurationSeconds > maxDuration) {
            maxDuration = plan.estimatedDurationSeconds;
          }
          if (plan.totalDueReviewsCount > maxDueReviews) {
            maxDueReviews = plan.totalDueReviewsCount;
          }
          if (session == 200) {
            endDueReviews = plan.totalDueReviewsCount;
          }

          // Fuera de la escena, solo entran como nuevas las que se repiten
          for (final nw in plan.newWords) {
            expect(nw.word.esComplementaria, isFalse);
          }

          // Simulación realista con ~5 % de peticiones de ayuda en repasos activos
          final helpMap = <String, bool>{
            for (final e in plan.allEntries)
              e.word.id: !e.isNew &&
                  !e.isMaintenance &&
                  ((session + e.word.curriculumOrder) % 23 == 0),
          };

          final nextProfile = TprImportanceRepetitionEngine.applySession(
            plan: plan,
            profile: profile,
            needsHelpByWordId: helpMap,
          );
          expect(nextProfile.elegidas, quedan);

          for (final entry in plan.allEntries) {
            final wid = entry.word.id;
            final prevStage = profile.progressFor(wid).masteryStage;
            final nowState = nextProfile.progressFor(wid);
            if (prevStage != WordMasteryStage.mastered &&
                nowState.masteryStage == WordMasteryStage.mastered) {
              // El nivel con el que la trató el motor en esa sesión: si la
              // familia ya quitó todas las estrellas, vuelven los niveles
              // del currículo (O-20261218-1).
              final w = TprImportanceRepetitionEngine.paraFamilia(
                  crudas[wid]!, profile);
              if (w.esPrioritaria) {
                expect(
                  nowState.exposureCount,
                  inInclusiveRange(30, 40),
                  reason:
                      '${curso.id} elegida $wid dominada con ${nowState.exposureCount} exp',
                );
                expect(nowState.sessionsSeen, greaterThanOrEqualTo(8));
                masteryExposuresPrio[wid] = nowState.exposureCount;
              } else if (w.esFrecuente) {
                masteryExposuresFrec[wid] = nowState.exposureCount;
              } else {
                fail(
                    '$wid no elegida por la familia no puede pasar a mastered');
              }
            }
          }

          for (final e in plan.newWords) {
            empezo.putIfAbsent(e.word.id, () => session);
          }
          profile = nextProfile;
          // O-20261221-8, Frank: «Se van eliminando cuando los padres lo
          // consideren». Supuesto de la simulación: la familia quita la
          // estrella cuando la palabra dominada pasa bien su primer repaso
          // mensual.
          for (final e in plan.allEntries) {
            if (e.isMaintenance && !(helpMap[e.word.id] ?? false)) {
              profile = profile.conElegida(e.word.en, false);
            }
          }
          quedan = profile.elegidas;
          final activas =
              TprImportanceRepetitionEngine.elegidasAprendiendo(curso, profile);
          if (activas > maxActivas) maxActivas = activas;
        }

        // O-20261221-8, Frank: «Tope de elegidas». Como mucho 40 se aprenden
        // a la vez; las demás esperan su turno. Toda elegida que empieza
        // antes de la sesión 150 se domina dentro del curso.
        final sinDominar = [
          for (final w in allWords.values)
            if (w.esPrioritaria &&
                (empezo[w.id] ?? 999) <= 150 &&
                !masteryExposuresPrio.containsKey(w.id))
              w.id,
        ];
        expect(sinDominar, isEmpty,
            reason: '${curso.id}: empezadas a tiempo y sin dominar');
        expect(maxActivas,
            lessThanOrEqualTo(TprImportanceRepetitionEngine.maxElegidasActivas),
            reason: '${curso.id}: más de 40 elegidas a la vez');
        final totalPrio = allWords.values.where((w) => w.esPrioritaria).length;
        final totalFrec = allWords.values.where((w) => w.esFrecuente).length;
        expect(masteryExposuresPrio.length, greaterThan(0), reason: curso.id);
        // La cola de repasos vencidos está acotada y no crece sin parar
        expect(endDueReviews, lessThanOrEqualTo(12),
            reason:
                '${curso.id}: cola de repasos vencidos sin acotar ($endDueReviews)');

        String stats(Iterable<int> vals) {
          final list = vals.toList()..sort();
          if (list.isEmpty) return 'ninguna';
          final avg = list.fold<int>(0, (a, b) => a + b) / list.length;
          return 'min=${list.first}, media=${avg.toStringAsFixed(1)}, max=${list.last}';
        }

        // ignore: avoid_print
        print(
          'SIM200 ${curso.id} | '
          'elegidas=${masteryExposuresPrio.length}/$totalPrio (${stats(masteryExposuresPrio.values)}) | a la vez=$maxActivas | '
          'frecuentes=${masteryExposuresFrec.length}/$totalFrec (${stats(masteryExposuresFrec.values)}) | '
          'max_due=$maxDueReviews (fin=$endDueReviews) | max_dur=${maxDuration}s',
        );
      }
    });
  });
}
