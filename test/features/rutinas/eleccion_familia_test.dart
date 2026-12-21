// O-20261218-1 · F-20261218-1. Orden de Frank: «entran todas y los padres
// deciden al final cuáles son las más importantes y esas se repiten», en todas
// las edades. Este test es la guarda: falla si una palabra elegida por la
// familia no se repite hasta dominarla, si una palabra de la escena de la
// semana no entra en la sesión, o si se exige dominar palabras no elegidas.
import 'dart:io';

import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/leccion_model.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/criancas/marcar_palabras_screen.dart';
import 'package:descubre_con_lua/features/criancas/resultados_crianza_screen.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import '../../helpers/pasarela.dart';

void main() {
  late ProgramaTpr programa;

  setUpAll(() async {
    programa = await ProgramaTpr.cargar(
      stringLoader: (path) => File(path).readAsString(),
    );
  });

  test('sin elección de la familia, cada palabra conserva su nivel', () {
    for (final c in programa.cursos) {
      for (final m in c.meses) {
        for (final s in m.semanas) {
          for (final w in s.palabras) {
            final f = TprImportanceRepetitionEngine.paraFamilia(
                w, const ChildRepetitionProfile());
            expect(f.nivel, w.nivel, reason: w.id);
          }
        }
      }
    }
  });

  test(
      'con elección, las elegidas se repiten hasta dominarlas y las demás '
      'solo entran como apoyo, en todas las edades', () {
    for (final c in programa.cursos) {
      final todas = [
        for (final m in c.meses)
          for (final s in m.semanas) ...s.palabras,
      ];
      final elegida = todas.firstWhere((w) => !w.esPrioritaria);
      final otra = todas.firstWhere((w) => w.esPrioritaria);
      final perfil = const ChildRepetitionProfile().conElegida(
        elegida.en,
        true,
      );
      expect(
        TprImportanceRepetitionEngine.paraFamilia(elegida, perfil).nivel,
        'prioritaria',
        reason: '${c.id}: la elegida por la familia se repite',
      );
      expect(
        TprImportanceRepetitionEngine.paraFamilia(otra, perfil).nivel,
        'complementaria',
        reason: '${c.id}: la no elegida no se exige dominar',
      );
    }
  });

  test(
      'con elección de la familia, todas las palabras de la escena de la '
      'semana entran en la sesión, también las no elegidas', () {
    for (final c in programa.cursos) {
      final semana = c.meses.first.semanas.first;
      final foco = semana.palabras.take(6).toList();
      final perfil = const ChildRepetitionProfile().conElegida(
        foco.first.en,
        true,
      );
      final plan = TprImportanceRepetitionEngine.buildDailySession(
        curso: c,
        profile: perfil,
        foco: foco,
      );
      expect(
        [for (final e in plan.newWords) e.word.id],
        [for (final w in foco) w.id],
        reason: c.id,
      );
    }
  });

  test('la elección se guarda en criancas.json solo como palabra, sin fecha',
      () {
    final perfil = const ChildRepetitionProfile()
        .conElegida('Tree', true)
        .conElegida(' boat ', true)
        .conElegida('tree', false)
        .conElegida('Sun', true);
    final json = perfil.toJson();
    expect(json['elegidas'], ['boat', 'sun']);
    expect(ChildRepetitionProfile.clavesJson, containsAll(json.keys));
    final vuelta = ChildRepetitionProfile.fromJson(json);
    expect(vuelta.elegidas, {'boat', 'sun'});
    expect(
        const ChildRepetitionProfile().toJson().containsKey('elegidas'), false);
  });

  testWidgets(
      'en la tarjeta de la palabra, tocar «Marcar como importante» la marca, '
      'se ve marcada y vuelve a desmarcarse', (tester) async {
    final store = CriancasStore.enMemoria(const [
      Crianza(id: 'n1', nome: 'Noa', idade: 4, curso: 'curso_4_5'),
    ]);
    const peza = PezaDaLeccion(
      tipo: 'palabra',
      en: 'Tree',
      significado: LocalizedString(gl: 'Árbore', es: 'Árbol'),
    );
    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.temaFamilias,
        home: Scaffold(
          body: SingleChildScrollView(
            child: ListenableBuilder(
              listenable: store,
              builder: (context, _) => TarxetaMarcarPalabra(
                store: store,
                crianzaId: 'n1',
                semana: '4_5-m11-s1',
                peza: peza,
                language: AppLanguage.es,
              ),
            ),
          ),
        ),
      ),
    );
    await Pasarela.asentar(tester);

    final boton = find.byKey(const ValueKey('marcar10_Tree_importante'));
    expect(boton, findsOneWidget);
    expect(find.text('Marcar como importante'), findsOneWidget);

    await tester.tap(boton);
    await Pasarela.asentar(tester);
    expect(store.eImportante('n1', 'Tree'), isTrue);
    expect(find.text('Importante para nosotros'), findsOneWidget);
    expect(
      TprImportanceRepetitionEngine.paraFamilia(
        const TprWord(
          id: 'x',
          en: 'tree',
          gl: 'árbore',
          es: 'árbol',
          tprAction: LocalizedString(gl: '', es: ''),
          category: 'noun',
        ),
        store.repeticionDe('n1'),
      ).esPrioritaria,
      isTrue,
    );

    await tester.tap(boton);
    await Pasarela.asentar(tester);
    expect(store.eImportante('n1', 'Tree'), isFalse);
    expect(find.text('Marcar como importante'), findsOneWidget);
  });

  testWidgets(
      'tarea 3: en Academy, Resultados del niño, salen TODAS las palabras de '
      'la semana con su estrella; tocar una la hace importante y la sesión '
      'de casa la repite como prioritaria', (tester) async {
    tester.view.physicalSize = const Size(412, 30000);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    final agora = DateTime(2026, 10, 6, 10);
    final toca = DiaQueToca.para(agora: agora);
    final curso = programa.curso('curso_4_5')!;
    final semana = curso.semana(toca.dia.mesCalendario, toca.dia.semana)!;
    expect(semana.palabras.length, greaterThan(4));
    final store = CriancasStore.enMemoria(const [
      Crianza(id: 'n1', nome: 'Noa', idade: 4, curso: 'curso_4_5'),
    ]);
    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.temaFamilias,
        home: ResultadosCrianzaScreen(
          store: store,
          language: AppLanguage.es,
          onLanguageChanged: (_) {},
          agora: agora,
        ),
      ),
    );
    // Las listas de las cinco edades pesan más desde R-3569: se espera a que
    // el programa termine de cargar, con un tope de 10 s.
    final tarxeta = find.byKey(const Key('resultados_todas_semana'));
    for (var i = 0; i < 50 && tarxeta.evaluate().isEmpty; i++) {
      await tester.runAsync(
        () => Future<void>.delayed(const Duration(milliseconds: 200)),
      );
      await tester.pump();
    }
    await Pasarela.asentar(tester);

    expect(tarxeta, findsOneWidget);
    for (final w in semana.palabras) {
      expect(
        find.descendant(
          of: tarxeta,
          matching: find.byKey(ValueKey('todas_${w.en}_importante')),
        ),
        findsOneWidget,
        reason: w.id,
      );
    }
    expect(
      find.text('Importantes: 0 de ${semana.palabras.length}'),
      findsOneWidget,
    );

    final ultima = semana.palabras.last;
    final boton = find.byKey(ValueKey('todas_${ultima.en}_importante'));
    await tester.ensureVisible(boton);
    await tester.tap(boton);
    await Pasarela.asentar(tester);
    expect(store.eImportante('n1', ultima.en), isTrue);
    expect(
      find.text('Importantes: 1 de ${semana.palabras.length}'),
      findsOneWidget,
    );
    expect(
      find.descendant(of: boton, matching: find.byIcon(Icons.star_rounded)),
      findsOneWidget,
    );
    // Tarea 4: el motor, a la vista. La elegida pasa a la meta de 30 a 40.
    expect(
      find.descendant(
        of: boton,
        matching: find.text('Lleva 0 de 30 a 40 veces'),
      ),
      findsOneWidget,
    );
    final enCasa = TprImportanceRepetitionEngine.orderedHomeEligibleWords(
      curso,
      profile: store.repeticionDe('n1'),
    );
    expect(
      enCasa.any((w) => w.id == ultima.id && w.esPrioritaria),
      isTrue,
    );
  });

  test(
      'tarea 4: lo que la familia lee de cada palabra sale del motor: '
      '30 a 40, 20 a 29, apoyo hasta 12 o dominada', () {
    const base = TprWord(
      id: 'x',
      en: 'tree',
      gl: 'árbore',
      es: 'árbol',
      tprAction: LocalizedString(gl: '', es: ''),
      category: 'noun',
    );
    const lleva = WordImportanceProgress(exposureCount: 7);
    expect(
      textoRepeticions(base.conNivel('prioritaria'), lleva, AppLanguage.es),
      'Lleva 7 de 30 a 40 veces',
    );
    expect(
      textoRepeticions(base.conNivel('frecuente'), lleva, AppLanguage.es),
      'Lleva 7 de 20 a 29 veces',
    );
    expect(
      textoRepeticions(base.conNivel('complementaria'), lleva, AppLanguage.gl),
      'Apoio coa escena: 7 de ata 12 veces',
    );
    expect(
      textoRepeticions(
        base.conNivel('prioritaria'),
        const WordImportanceProgress(
          exposureCount: 32,
          masteryStage: WordMasteryStage.mastered,
        ),
        AppLanguage.es,
      ),
      'Dominada: 32 veces. Vuelve una vez al mes mientras tenga la estrella; '
      'quítasela cuando ya la sepa.',
    );
    // O-20261221-8: la elegida que espera turno por el tope de 40 lo dice.
    expect(
      textoRepeticions(base.conNivel('prioritaria'),
          const WordImportanceProgress(), AppLanguage.es,
          enEspera: true),
      'En espera: entra cuando domine una de las 40 que ya aprende.',
    );
    expect(
      TprImportanceRepetitionEngine.elegidaEnEspera(
          base,
          const ChildRepetitionProfile(elegidas: {'tree'}),
          TprImportanceRepetitionEngine.maxElegidasActivas),
      isTrue,
    );
    expect(
      TprImportanceRepetitionEngine.elegidaEnEspera(
          base, const ChildRepetitionProfile(elegidas: {'tree'}), 39),
      isFalse,
    );
    // Las cifras del texto son las del motor, no otras.
    expect(TprImportanceRepetitionEngine.prioritariaMinExposures, 30);
    expect(TprImportanceRepetitionEngine.prioritariaMaxExposures, 40);
    expect(TprImportanceRepetitionEngine.frecuenteMinExposures, 20);
    expect(TprImportanceRepetitionEngine.frecuenteMaxExposures, 29);
    expect(TprImportanceRepetitionEngine.complementariaMaxSupportExposures, 12);
  });
}
