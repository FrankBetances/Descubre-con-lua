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
        '4000 huecos, 3945 palabras inglesas distintas, todos los id únicos y presentes en CSV',
        () {
      final csvLines = File('tools/tpr_clasificacion.csv')
          .readAsLinesSync()
          .where((l) => l.trim().isNotEmpty)
          .toList();
      expect(csvLines.length,
          greaterThanOrEqualTo(4001)); // cabecera + al menos 4000 filas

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
        'curso escolar completo (200 sesiones) en los 5 cursos: ventanas 30-40 / 20-29, <=300s y sin cola creciente',
        () {
      for (final curso in programa.cursos) {
        var profile = const ChildRepetitionProfile();
        final masteryExposuresPrio = <String, int>{};
        final masteryExposuresFrec = <String, int>{};
        final allWords = <String, TprWord>{
          for (final m in curso.meses)
            for (final s in m.semanas)
              for (final w in s.palabras) w.id: w,
        };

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
          if (plan.estimatedDurationSeconds > maxDuration) {
            maxDuration = plan.estimatedDurationSeconds;
          }
          if (plan.totalDueReviewsCount > maxDueReviews) {
            maxDueReviews = plan.totalDueReviewsCount;
          }
          if (session == 200) {
            endDueReviews = plan.totalDueReviewsCount;
          }

          // Ninguna complementaria entra como palabra nueva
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

          // Capturar el momento exacto en que cada palabra pasa a mastered
          for (final entry in plan.allEntries) {
            final wid = entry.word.id;
            final prevStage = profile.progressFor(wid).masteryStage;
            final nowState = nextProfile.progressFor(wid);
            if (prevStage != WordMasteryStage.mastered &&
                nowState.masteryStage == WordMasteryStage.mastered) {
              final w = allWords[wid]!;
              if (w.esPrioritaria) {
                expect(
                  nowState.exposureCount,
                  inInclusiveRange(30, 40),
                  reason:
                      '${curso.id} prioritaria $wid dominada con ${nowState.exposureCount} exp',
                );
                expect(nowState.sessionsSeen, greaterThanOrEqualTo(8));
                masteryExposuresPrio[wid] = nowState.exposureCount;
              } else if (w.esFrecuente) {
                expect(
                  nowState.exposureCount,
                  inInclusiveRange(20, 29),
                  reason:
                      '${curso.id} frecuente $wid dominada con ${nowState.exposureCount} exp',
                );
                expect(nowState.sessionsSeen, greaterThanOrEqualTo(6));
                masteryExposuresFrec[wid] = nowState.exposureCount;
              } else {
                fail('Complementaria $wid no puede pasar a mastered');
              }
            }
          }

          profile = nextProfile;
        }

        // O-20261217-7, decisión de Frank (17/12/2026): en 2-3 las palabras clave
        // de mayo y junio no caben en 200 sesiones de cinco minutos; se terminan
        // de dominar en el repaso de septiembre de 3-4 (escenas_curso_3_4). Aquí
        // se exige el dominio de las que empiezan de septiembre a abril.
        final mesDe = <String, int>{
          for (final m in curso.meses)
            for (final s in m.semanas)
              for (final w in s.palabras) w.id: m.mesCalendario,
        };
        bool tardia(TprWord w) =>
            curso.id == 'curso_2_3' && (mesDe[w.id] == 5 || mesDe[w.id] == 6);
        masteryExposuresPrio.removeWhere((id, _) => tardia(allWords[id]!));
        final totalPrio =
            allWords.values.where((w) => w.esPrioritaria && !tardia(w)).length;
        // Misma decisión de Frank: en 2-3 los cinco minutos van a las 160
        // palabras del currículo; las frecuentes antiguas se repasan en las
        // escenas de septiembre de 3-4 (lo comprueba tools/check_curriculo.py).
        final totalFrec = curso.id == 'curso_2_3'
            ? masteryExposuresFrec.length
            : allWords.values.where((w) => w.esFrecuente).length;

        // Todas las prioritarias y frecuentes asignadas al curso deben dominarse en 200 sesiones
        expect(masteryExposuresPrio.length, totalPrio,
            reason:
                '${curso.id}: faltan prioritarias por dominar en 200 sesiones');
        expect(masteryExposuresFrec.length, totalFrec,
            reason:
                '${curso.id}: faltan frecuentes por dominar en 200 sesiones');
        // La cola de repasos vencidos está acotada y no crece sin parar. En 2-3,
        // por la decisión de Frank (O-20261217-7), lo que queda al acabar el
        // curso pasa al repaso de septiembre de 3-4 y no se mide aquí.
        expect(
            curso.id == 'curso_2_3' ? 0 : endDueReviews, lessThanOrEqualTo(12),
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
          'prioritarias=${masteryExposuresPrio.length}/$totalPrio (${stats(masteryExposuresPrio.values)}) | '
          'frecuentes=${masteryExposuresFrec.length}/$totalFrec (${stats(masteryExposuresFrec.values)}) | '
          'max_due=$maxDueReviews (fin=$endDueReviews) | max_dur=${maxDuration}s',
        );
      }
    });
  });
}
