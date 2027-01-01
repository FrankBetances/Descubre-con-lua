import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/criancas/escaleira_entrada.dart';
import 'package:descubre_con_lua/features/criancas/proba_entrada.dart';
import 'package:descubre_con_lua/features/criancas/proba_entrada_screen.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';

import '../helpers/pasarela.dart';

void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  test('catálogo proba_entrada: 4 cursos, 6 peldaños, 3 ítems cada uno y STEAM',
      () {
    final cat = CatalogoProbaEntrada.lido!;
    for (final c in const [
      'curso_2_3',
      'curso_3_4',
      'curso_4_5',
      'curso_5_6',
    ]) {
      final items = cat.itemsDoCurso(c);
      expect(items, hasLength(18));
      for (var pel = 1; pel <= 6; pel++) {
        final doPeldano = items.where((x) => x.peldano == pel).toList();
        expect(doPeldano, hasLength(3));
        for (final it in doPeldano) {
          expect(it.steamTitulo.gl, isNotEmpty);
          expect(it.steamTitulo.es, isNotEmpty);
          expect(it.experimentoParte.gl, isNotEmpty);
          expect(it.lamina, isNotEmpty);
          expect(it.palabrasSemente, isNotEmpty);
        }
      }
    }
  });

  /// Juega entero: [sabe] dice qué hace el niño en cada pregunta.
  (EstadoXogo, List<PreguntaXogo>) xogo(
    String curso,
    Observacion Function(PreguntaXogo p) sabe,
  ) {
    final cat = CatalogoProbaEntrada.lido!;
    final respostas = <Observacion>[];
    final feitas = <PreguntaXogo>[];
    var e = EscaleiraEntrada.xogar(cat, curso, respostas);
    while (!e.terminado) {
      feitas.add(e.seguinte!);
      respostas.add(sabe(e.seguinte!));
      e = EscaleiraEntrada.xogar(cat, curso, respostas);
    }
    return (e, feitas);
  }

  /// Un niño que entiende hasta [entende] y dice hasta [di].
  Observacion Function(PreguntaXogo) neno(int entende, int di) =>
      (q) => q.rama == RamaXogo.entender
          ? (q.escalon <= entende ? Observacion.entende : Observacion.aindaNon)
          : (q.escalon <= di ? Observacion.di : Observacion.entende);

  test('o xogo sobe e baixa: atopa o sitio de cada neno en doce preguntas', () {
    for (final (ci, curso) in EscaleiraEntrada.cursos.indexed) {
      final medio = ci * 3 + 1;
      final min = ci == 0 ? 0 : (ci - 1) * 3;
      final max = ci == 3 ? 11 : ci * 3 + 5;
      for (var entende = min - 1; entende <= max; entende++) {
        for (var di = min - 1; di <= entende; di++) {
          final (e, feitas) = xogo(curso, neno(entende, di));
          final razon = '$curso entende $entende, di $di';
          expect(feitas.length, lessThanOrEqualTo(12), reason: razon);
          // Empieza en la mitad de su edad.
          expect(feitas.first.escalon, medio, reason: razon);
          // Con seis preguntas por rama llega a tres escalones: dentro de ese
          // alcance acierta; más allá se queda en el borde, del mismo lado.
          int esperado(int real, int inicio) => real.clamp(
              inicio - 3 < min - 1 ? min - 1 : inicio - 3, inicio + 2);
          expect(e.entende, esperado(entende, medio), reason: razon);
          // Ninguna pregunta se hace dos veces.
          expect({for (final q in feitas) q.item.id}.length, feitas.length,
              reason: razon);
          // Sube tras dos aciertos y baja tras dos dudas: nunca salta de dos.
          for (var i = 1; i < feitas.length; i++) {
            if (feitas[i].rama != feitas[i - 1].rama) continue;
            expect((feitas[i].escalon - feitas[i - 1].escalon).abs(),
                lessThanOrEqualTo(1),
                reason: razon);
          }
        }
      }
    }
  });

  test('chega á idade do lado, para arriba e para abaixo', () {
    // Cuatro años, y sabe lo de cinco.
    final (arriba, _) = xogo('curso_4_5', neno(11, 11));
    expect(EscaleiraEntrada.cursoDe(arriba.entende!), 'curso_5_6');
    expect(
        EscaleiraEntrada.peldanoDe('curso_4_5',
            entende: arriba.entende!, di: arriba.di!),
        6);
    // Cuatro años, y necesita lo de tres.
    final (abaixo, _) = xogo('curso_4_5', neno(3, -1));
    expect(EscaleiraEntrada.cursoDe(abaixo.entende!), 'curso_3_4');
    expect(
        EscaleiraEntrada.peldanoDe('curso_4_5',
            entende: abaixo.entende!, di: abaixo.di!),
        1);
  });

  test('o resultado cambia a sesión: o que di compróbase, o que non, empeza',
      () async {
    final agora = DateTime(2026, 11, 16);
    final cat = CatalogoProbaEntrada.lido!;
    for (final (curso, entende, di) in [
      ('curso_4_5', 3, -1),
      ('curso_4_5', 7, 7),
      ('curso_3_4', 8, 5),
      ('curso_2_3', 0, -1),
      ('curso_5_6', 11, 9),
    ]) {
      final store = CriancasStore.enMemoria([
        Crianza(
          id: 'c1',
          nome: 'Brais',
          idade: 4,
          curso: curso,
          probaCompletada: false,
        ),
      ]);
      final (e, _) = xogo(curso, neno(entende, di));
      await store.completarProba(
        'c1',
        peldano:
            EscaleiraEntrada.peldanoDe(curso, entende: e.entende!, di: e.di!),
        entende: e.entende,
        di: e.di,
        semente: e.semente,
        agora: agora,
      );
      final c = store.criancas.single;
      expect(c.probaCompletada, isTrue);
      expect(c.nivelEntende, e.entende);
      expect(store.tarxetasVencidas('c1', agora: agora), isEmpty);
      // Ida y vuelta al fichero.
      final lida = Crianza.fromJson(c.toJson())!;
      expect((lida.nivelEntende, lida.nivelDi), (c.nivelEntende, c.nivelDi));

      final perfil = store.repeticionDe('c1');
      // Como en Hoy: las palabras de la semana van siempre en el plan.
      final foco = p.programa
          .curso(curso)!
          .meses
          .firstWhere((m) => m.mesCalendario == 11)
          .semanas
          .firstWhere((s) => s.semana == 2)
          .palabras
          .take(6)
          .toList();
      final arranque = EscaleiraEntrada.palabrasDeArranque(
        cat: cat,
        programa: p.programa,
        crianza: c,
        profile: perfil,
      );
      final plan = TprImportanceRepetitionEngine.buildDailySession(
        curso: p.programa.curso(curso)!,
        profile: perfil,
        arranque: arranque,
        foco: foco,
        semana: (mes: 11, semana: 2),
      );
      String k(String en) => en.toLowerCase();
      final ditas = {
        for (final x in e.semente.entries)
          if (x.value == Observacion.di) x.key,
      };
      final comproba = {
        for (final x in plan.reviewWords)
          if (x.isCheck) k(x.word.en),
      };
      if (ditas.isEmpty) {
        expect(comproba, isEmpty, reason: '$curso $entende');
      } else {
        expect(comproba, isNotEmpty, reason: '$curso $entende');
        expect(ditas.containsAll(comproba), isTrue, reason: '$curso $entende');
      }
      for (final x in plan.newWords) {
        expect(ditas.contains(k(x.word.en)), isFalse);
      }
      // Empieza por una palabra de su escalón, y deja sitio a la semana.
      final doXogo = {for (final w in arranque) k(w.en)};
      final porAprender = arranque.any(
          (w) => perfil.estadoDe(w).masteryStage == WordMasteryStage.newWord);
      final primeira = porAprender ? plan.newWords : plan.reviewWords;
      expect(doXogo.contains(k(primeira.first.word.en)), isTrue,
          reason: '$curso $entende: ${primeira.map((x) => x.word.en)}');
      // Y siguen entrando palabras de la semana el mismo día.
      expect(
        plan.newWords.where((x) => !doXogo.contains(k(x.word.en))),
        hasLength(greaterThanOrEqualTo(2)),
        reason: '$curso $entende: ${plan.allEntries.map((x) => x.word.en)}',
      );
      final sen = TprImportanceRepetitionEngine.buildDailySession(
        curso: p.programa.curso(curso)!,
        profile: const ChildRepetitionProfile(),
        semana: (mes: 11, semana: 2),
      );
      expect(
        plan.allEntries.map((x) => x.word.en).toList(),
        isNot(sen.allEntries.map((x) => x.word.en).toList()),
      );
    }
  });

  test('sen o xogo, a sesión segue igual ca antes', () {
    expect(
      EscaleiraEntrada.palabrasDeArranque(
        cat: CatalogoProbaEntrada.lido!,
        programa: p.programa,
        crianza: const Crianza(
            id: 'x', nome: 'Noa', idade: 4, curso: 'curso_4_5', peldano: 3),
        profile: const ChildRepetitionProfile(),
      ),
      isEmpty,
    );
    expect(
      EscaleiraEntrada.alturaDasPreguntas(const Crianza(
          id: 'x', nome: 'Noa', idade: 4, curso: 'curso_4_5', peldano: 3)),
      isNull,
    );
  });

  test('cada palabra do xogo entra unha vez e, aprendida, sobe ao seguinte',
      () {
    final cat = CatalogoProbaEntrada.lido!;
    const c = Crianza(
      id: 'x',
      nome: 'Noa',
      idade: 4,
      curso: 'curso_4_5',
      nivelEntende: 5,
      nivelDi: 2,
    );
    var perfil = const ChildRepetitionProfile();
    List<TprWord> arranque() => EscaleiraEntrada.palabrasDeArranque(
        cat: cat, programa: p.programa, crianza: c, profile: perfil);
    final antes = {for (final w in arranque()) w.en};
    final vistas = <String>{};
    for (var d = 0; d < 60; d++) {
      final a = arranque();
      final plan = TprImportanceRepetitionEngine.buildDailySession(
        curso: p.programa.curso('curso_4_5')!,
        profile: perfil,
        arranque: a,
        semana: (mes: 11, semana: 2),
      );
      final ids = [for (final e in plan.allEntries) e.word.en.toLowerCase()];
      expect(ids.toSet().length, ids.length);
      vistas.addAll([for (final e in plan.allEntries) e.word.en]);
      perfil = TprImportanceRepetitionEngine.applySession(
        plan: plan,
        profile: perfil,
        acertosByWordId: {for (final e in plan.allEntries) e.word.id: true},
      );
    }
    expect(vistas.containsAll(antes), isTrue, reason: '$antes');
    expect({for (final w in arranque()) w.en}.difference(antes), isNotEmpty);
  });

  test('de 0 a 2 anos: dez palabras do seu programa, co seu xesto', () {
    final primeiras = CatalogoProbaEntrada.lido!.primeiras;
    expect(primeiras, hasLength(10));
    final doCurso = {
      for (final m in p.programa.curso('curso_0_2')!.meses)
        for (final s in m.semanas)
          for (final w in s.palabras) w.en: w,
    };
    for (final x in primeiras) {
      final w = doCurso[x.en]!;
      expect(x.lamina, w.lamina);
      expect((x.significado.gl, x.significado.es), (w.gl, w.es));
      expect(w.tprAction.gl, startsWith(x.xesto.gl));
      expect(w.tprAction.es, startsWith(x.xesto.es));
    }
  });

  testWidgets(
    'o xogo reanúdase se se interrompe e repítese desde a ficha',
    (tester) async {
      final agora = DateTime(2026, 11, 16, 10);
      // Niño dado de alta con 2 respuestas guardadas y la prueba aún sin terminar.
      final store = CriancasStore.enMemoria(const [
        Crianza(
          id: 'c1',
          nome: 'Uxía',
          idade: 3,
          curso: 'curso_3_4',
          peldano: 1,
          probaCompletada: false,
          probaRespostas: [1, 1],
        ),
      ]);

      tester.view.physicalSize = const Size(412, 915);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: PortalFamiliasScreen(
            repository: p.contenido,
            audioService: p.audio,
            currentLanguage: AppLanguage.gl,
            onToggleLanguage: () {},
            premios: p.premios,
            calendario: p.store,
            criancas: store,
            agora: agora,
          ),
        ),
      );
      await tester.runAsync(
        () => Future<void>.delayed(const Duration(milliseconds: 50)),
      );
      await Pasarela.asentar(tester);

      // Hasta acabarla, el niño empieza en el peldaño 1 y Hoxe ofrece reanudarla.
      expect(store.criancas.single.peldano, 1);
      expect(
          find.byKey(const Key('retomar_proba_entrada_card')), findsOneWidget);

      await tester.tap(find.byKey(const Key('retomar_proba_entrada')));
      await Pasarela.asentar(tester);
      // Con dos aciertos guardados, sube: tercera pregunta, el paso siguiente.
      expect(find.textContaining('pregunta 3'), findsOneWidget);
      expect(find.textContaining('Distinguir un contraste'), findsOneWidget);

      // Dos dudas: se queda en «sinalar» y pasa a decir.
      for (var i = 0; i < 2; i++) {
        await tester.tap(find.byKey(const Key('proba_aindaNon')));
        await Pasarela.asentar(tester);
      }
      expect(find.textContaining('Dicir'), findsWidgets);
      while (find.byKey(const Key('proba_resumo')).evaluate().isEmpty) {
        await tester.tap(find.byKey(const Key('proba_entende')));
        await Pasarela.asentar(tester);
      }
      expect(find.byKey(const Key('proba_resumo_entende')), findsOneWidget);
      expect(find.byKey(const Key('proba_resumo_empeza')), findsOneWidget);
      expect(store.criancas.single.nivelEntende, 4);
      expect(store.criancas.single.peldano, 2);
      expect(store.criancas.single.probaCompletada, isTrue);
      expect(store.criancas.single.probaRespostas, isEmpty);

      await tester.tap(find.byKey(const Key('proba_rematar')));
      await Pasarela.asentar(tester);

      // Al volver a Hoxe, ya no aparece nunca más el bloque de reanudar.
      expect(find.byKey(const Key('retomar_proba_entrada_card')), findsNothing);

      // O-20270101-1: la ficha deja repetirlo, y saltarlo no borra nada.
      await tester.tap(find.byKey(const Key('selector_idade')));
      await Pasarela.asentar(tester);
      await tester.ensureVisible(find.byKey(const Key('crianza_xogo_entrada')));
      await tester.tap(find.byKey(const Key('crianza_xogo_entrada')));
      await Pasarela.asentar(tester);
      expect(find.textContaining('pregunta 1'), findsOneWidget);
      await tester.tap(find.byKey(const Key('proba_saltar')));
      await Pasarela.asentar(tester);
      expect(store.criancas.single.peldano, 2);
      expect(store.criancas.single.nivelEntende, 4);
      expect(find.byKey(const Key('retomar_proba_entrada_card')), findsNothing);
    },
  );

  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    for (final escala in [1.0, 2.0]) {
      testWidgets('0 a 2 anos en ${lang.name}, letra x$escala: marca e gárdase',
          (tester) async {
        final store = CriancasStore.enMemoria(const [
          Crianza(
            id: 'c0',
            nome: 'Sabela',
            idade: 1,
            curso: 'curso_0_2',
            probaCompletada: false,
          ),
        ]);
        expect(
            CatalogoProbaEntrada.debeFacerProba(store.criancas.single), isTrue);
        tester.view.physicalSize = const Size(360, 800);
        tester.view.devicePixelRatio = 1.0;
        addTearDown(tester.view.reset);
        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            builder: (context, child) => MediaQuery(
              data: MediaQuery.of(context)
                  .copyWith(textScaler: TextScaler.linear(escala)),
              child: child!,
            ),
            home: ProbaEntradaScreen(
              store: store,
              crianza: store.criancas.single,
              language: lang,
              audioService: p.audio,
            ),
          ),
        );
        await Pasarela.asentar(tester);
        Future<void> tocar(String chave) async {
          final f = find.byKey(Key(chave));
          await tester.scrollUntilVisible(f, 200,
              scrollable: find.byType(Scrollable).first);
          await tester.ensureVisible(f);
          await tester.pump();
          await tester.tap(f);
          await Pasarela.asentar(tester);
        }

        await tocar('primeira_Hello_di');
        await tocar('primeira_Water_entende');
        await tocar('primeira_Drum_aindaNon');
        await tester.scrollUntilVisible(
            find.byKey(const Key('primeiras_listo')), 200,
            scrollable: find.byType(Scrollable).first);
        await tester.ensureVisible(find.byKey(const Key('primeiras_listo')));
        await tester.pump();
        await tester.tap(find.byKey(const Key('primeiras_listo')));
        await Pasarela.asentar(tester);
        expect(find.byKey(const Key('proba_resumo')), findsOneWidget);
        expect(find.text('drum'), findsOneWidget);
        expect(find.text('hello'), findsOneWidget);
        expect(store.criancas.single.probaCompletada, isTrue);
        expect(store.repeticionDe('c0').marcas,
            {'hello': 2, 'water': 1, 'drum': 0});
        final plan = TprImportanceRepetitionEngine.buildDailySession(
          curso: p.programa.curso('curso_0_2')!,
          profile: store.repeticionDe('c0'),
          arranque: EscaleiraEntrada.palabrasDeArranque(
            cat: CatalogoProbaEntrada.lido!,
            programa: p.programa,
            crianza: store.criancas.single,
            profile: store.repeticionDe('c0'),
          ),
        );
        expect(plan.newWords.first.word.en, 'Drum');
        expect(plan.reviewWords.where((e) => e.isCheck).map((e) => e.word.en),
            contains('Hello'));
        expect(tester.takeException(), isNull);
      });
    }
  }

  testWidgets('proba de entrada: a pantalla en es completa', (tester) async {
    final store = CriancasStore.enMemoria(const [
      Crianza(
        id: 'c2',
        nome: 'Mateo',
        idade: 4,
        curso: 'curso_4_5',
        probaCompletada: false,
      ),
    ]);
    tester.view.physicalSize = const Size(412, 915);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.temaFamilias,
        home: ProbaEntradaScreen(
          store: store,
          crianza: store.criancas.single,
          language: AppLanguage.es,
          audioService: p.audio,
        ),
      ),
    );
    await Pasarela.asentar(tester);

    expect(find.byKey(const Key('proba_titulo')), findsOneWidget);
    expect(
        find.text('Juego de Lúa para saber por dónde empezar'), findsOneWidget);
    expect(find.byKey(const Key('proba_steam')), findsOneWidget);
  });
}
