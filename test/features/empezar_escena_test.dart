import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/audio/widgets/boton_escuchar.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';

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
