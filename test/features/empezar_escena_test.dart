import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/data/models/guia_dias_model.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/audio/widgets/boton_escuchar.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:descubre_con_lua/features/leccions/widgets/proxecto_0_2.dart';

import '../helpers/pasarela.dart';

/// O-20261217-1: EMPEZAR, en Hoy de casa, abre la escena de la semana: su
/// tema, sus palabras centro y satélites con voz y lámina, y su cadena de
/// preguntas en orden. En las cinco edades.
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  const cursos = [
    'curso_0_2',
    'curso_2_3',
    'curso_3_4',
    'curso_4_5',
    'curso_5_6',
  ];
  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );

  test('los pasos de las 200 escenas: tema, palabras y cadena entera', () {
    for (final c in cursos) {
      for (final e in escenasDe(c).escenas) {
        final pasos = pasosDaEscena(e, AppLanguage.es);
        final foco = [e.centro, ...e.satelites];
        expect(pasos.first.texto, startsWith(e.tema.es), reason: e.id);
        expect(
          [for (final s in pasos.skip(1).take(foco.length)) s.peza?.en],
          [for (final k in foco) e.palabras[k]!.en],
          reason: e.id,
        );
        // O-20261222-1: tras las palabras, en todas las edades, la cadena de
        // preguntas; de 2 a 6 años va después el diálogo de Lúa (seis pasos).
        final n = 1 + foco.length;
        expect(
          [for (final s in pasos.skip(n).take(e.cadena.length)) s.peza?.en],
          [for (final q in e.cadena) q.en],
          reason: e.id,
        );
        expect(e.dialogo.length, c == 'curso_0_2' ? 0 : 6, reason: e.id);
        expect(
          [
            for (final s
                in pasos.skip(n + e.cadena.length).take(e.dialogo.length))
              s.dialogo?.en,
          ],
          [for (final d in e.dialogo) d.en],
          reason: e.id,
        );
        // Con cupo, nunca menos que el centro, y el centro va primero.
        expect(palabrasDaEscena(e, cupo: 0), [e.centro], reason: e.id);
      }
    }
  });

  // O-20261222-5 (F-20261222-6): la última tarjeta salía muda.
  test('el repaso final de las 200 escenas lleva la voz de cada palabra', () {
    for (final c in cursos) {
      for (final e in escenasDe(c).escenas) {
        if (e.repasa.isEmpty) continue;
        for (final lang in [AppLanguage.gl, AppLanguage.es]) {
          expect(
            [for (final w in pasosDaEscena(e, lang).last.voces) w.en],
            [for (final k in e.repasa) e.palabras[k]!.en],
            reason: e.id,
          );
        }
      }
    }
  });

  testWidgets('0 a 2: la canción del proyecto se oye al tocarla',
      (tester) async {
    tester.view.physicalSize = const Size(412, 915);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    final proxecto = Proxectos02.fromRaw(
      File(Proxectos02.assetPath).readAsStringSync(),
    ).doMes(10)!;
    for (final lang in [AppLanguage.gl, AppLanguage.es]) {
      final paso =
          pasosDoProxecto(proxecto, 1, lang).firstWhere((x) => x.dito != null);
      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: LeccionDuolingoScreen(
            key: ValueKey(lang),
            pasos: [paso],
            language: lang,
            audioService: p.audio,
            semana: 'x',
            palabrasDaSemana: const [],
          ),
        ),
      );
      await tester.runAsync(
        () => Future<void>.delayed(const Duration(milliseconds: 300)),
      );
      await Pasarela.asentar(tester);
      final boton = find.byKey(const Key('leccion_paso_dito'));
      await tester.ensureVisible(boton);
      await tester.tap(boton);
      await tester.pump(const Duration(milliseconds: 500));
      expect(
        p.audio.currentAssetPath,
        voiceAssetPath(VoiceStyle.tutor, proxecto.cancion.resolve(lang), lang),
      );
      await p.audio.stop();
      await Pasarela.asentar(tester);
    }
  });

  testWidgets('tocar una palabra del repaso final la dice', (tester) async {
    tester.view.physicalSize = const Size(412, 915);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    final e = escenasDe('curso_5_6').escenas.firstWhere(
          (e) => e.repasa.length > 1,
        );
    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.temaFamilias,
        home: LeccionDuolingoScreen(
          pasos: [pasosDaEscena(e, AppLanguage.es).last],
          language: AppLanguage.es,
          audioService: p.audio,
          semana: 'x',
          palabrasDaSemana: const [],
        ),
      ),
    );
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 300)),
    );
    await Pasarela.asentar(tester);
    final en = e.palabras[e.repasa.last]!.en;
    final boton = find.descendant(
      of: find.byKey(const Key('leccion_paso_voces')),
      matching: find.text(en),
    );
    await tester.ensureVisible(boton);
    await tester.tap(boton);
    await tester.pump(const Duration(milliseconds: 500));
    expect(
      voiceAssetCandidates(VoiceStyle.slow, en, AppLanguage.en),
      contains(p.audio.currentAssetPath),
    );
    expect(p.audio.isPlaying, isTrue);
    await p.audio.stop();
    await Pasarela.asentar(tester);
  });

  for (final c in cursos) {
    testWidgets('tocar EMPEZAR en Hoy abre la escena de $c', (tester) async {
      tester.view.physicalSize = const Size(412, 915);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);
      final idade = {
        'curso_0_2': 1,
        'curso_2_3': 2,
        'curso_3_4': 3,
        'curso_4_5': 4,
        'curso_5_6': 5,
      }[c]!;
      final store = CriancasStore.enMemoria([
        Crianza(id: 'c1', nome: 'Uxía', idade: idade, curso: c),
      ]);
      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: PortalFamiliasScreen(
            repository: p.contenido,
            audioService: p.audio,
            currentLanguage: AppLanguage.es,
            onToggleLanguage: () {},
            premios: p.premios,
            calendario: p.store,
            criancas: store,
            agora: DateTime(2026, 10, 6, 10),
          ),
        ),
      );
      await tester.runAsync(
        () => Future<void>.delayed(const Duration(milliseconds: 200)),
      );
      await Pasarela.asentar(tester);

      await tester.ensureVisible(find.byKey(const Key('learn_empezar')));
      await Pasarela.asentar(tester);
      await tester.tap(find.byKey(const Key('learn_empezar')));
      await Pasarela.asentar(tester);

      // O-20261228-1: los cursos con guía abren la entrada del día; después,
      // la actividad, las palabras, la pausa y las preguntas de siempre.
      if (cursosConGuia.contains(c)) {
        expect(find.text('Martes: Úsala en casa'), findsOneWidget);
        final escena = escenasDe(c)
            .escenas
            .firstWhere((e) => e.tema.es == escenasDe(c).da(10, 1)!.tema.es);
        final hoy = escena.paraElDia(2);
        final primera = find.text('Pregunta 1 de ${hoy.cadena.length}');
        final filas = <String>{};
        // O-20261228-2: de 0 a 2 las de la lista son las de la semana del
        // proyecto; después de la pausa sigue la escena, con sus preguntas.
        final daLista = c == 'curso_0_2'
            ? [
                for (final w in Proxectos02.lidos!.doMes(10)!.daSemana(1)) w.en,
              ]
            : [
                for (final w in escena.palabrasDelDia(2))
                  escena.palabras[w.clave]!.en,
              ];
        for (var i = 0; i < 30 && primera.evaluate().isEmpty; i++) {
          for (final en in daLista) {
            if (find.byKey(ValueKey('guia_fila_$en')).evaluate().isNotEmpty) {
              filas.add(en);
            }
          }
          await tester.tap(find.byKey(const Key('leccion_continuar')));
          await Pasarela.asentar(tester);
        }
        // Con el cupo de la semana, como en el resto de cursos.
        expect(filas, isNotEmpty);
        expect(filas, daLista.take(filas.length).toSet());
        expect(primera, findsOneWidget);
        return;
      }

      // Primer paso: la escena de la semana, con su tema.
      final escena = escenasDe(c).escenas.firstWhere(
            (e) => find
                .textContaining(e.tema.es, findRichText: true)
                .evaluate()
                .isNotEmpty,
          );
      expect(find.text('La escena de la semana'), findsOneWidget);

      // La voz del paso: la primera (la otra es la de la conexión).
      String oido() => tester
          .widget<BotonEscuchar>(
            find
                .descendant(
                  of: find.byKey(const Key('leccion_paso')),
                  matching: find.byType(BotonEscuchar),
                )
                .first,
          )
          .texto;

      // Después, las palabras de ese día (martes 6 de octubre), cada una con
      // su voz, y tras ellas la primera pregunta, como en 0 a 2.
      final hoy = escena.paraElDia(2);
      final palabras = c == 'curso_0_2'
          ? palabrasDaEscena(escena)
          : [for (final w in escena.palabrasDelDia(2)) w.clave];
      String voz(Key k) => tester
          .widget<BotonEscuchar>(
            find.descendant(
              of: find.byKey(k),
              matching: find.byType(BotonEscuchar),
            ),
          )
          .texto;
      final primera = find.text('Pregunta 1 de ${hoy.cadena.length}');
      final oidas = <String>[];
      for (var i = 0; i <= palabras.length; i++) {
        await tester.tap(find.byKey(const Key('leccion_continuar')));
        await Pasarela.asentar(tester);
        if (primera.evaluate().isNotEmpty) break;
        oidas.add(oido());
        if (c != 'curso_0_2') {
          // La conexión con otra palabra, con la voz de la otra.
          expect(voz(const Key('leccion_paso_conexion')), isNotEmpty);
        }
      }
      expect(oidas, [
        for (final k in palabras.take(oidas.length)) escena.palabras[k]!.en,
      ]);
      expect(primera, findsOneWidget);
      expect(oido(), hoy.cadena.first.en);
      if (c == 'curso_0_2') return;
      // Lúa pregunta el primer paso; el adulto espera y luego Lúa amplía.
      for (var i = 0; i < hoy.cadena.length; i++) {
        await tester.tap(find.byKey(const Key('leccion_continuar')));
        await Pasarela.asentar(tester);
      }
      for (final (i, d) in escena.dialogo.indexed) {
        expect(find.textContaining('Paso ${i + 1} de 6 · '), findsOneWidget);
        expect(voz(const Key('dialogo_pregunta')), d.en);
        if (i == 0) {
          expect(find.byKey(const Key('dialogo_respuesta')), findsNothing);
          await tester
              .ensureVisible(find.byKey(const Key('dialogo_ver_respuesta')));
          await tester.tap(find.byKey(const Key('dialogo_ver_respuesta')));
          await Pasarela.asentar(tester);
          expect(voz(const Key('dialogo_respuesta')), d.respuesta);
        }
        await tester.tap(find.byKey(const Key('leccion_continuar')));
        await Pasarela.asentar(tester);
      }
    });
  }
}
