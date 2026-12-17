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
        // O-20261217-3: de 2 a 6 años, tras las palabras va el diálogo
        // escalonado de Lúa (seis pasos); en 0-2, la cadena de preguntas.
        if (c == 'curso_0_2') {
          expect(e.dialogo, isEmpty, reason: e.id);
          expect(
            [
              for (final s in pasos.skip(1 + foco.length).take(e.cadena.length))
                s.peza?.en,
            ],
            [for (final q in e.cadena) q.en],
            reason: e.id,
          );
        } else {
          expect(e.dialogo.length, 6, reason: e.id);
          expect(
            [
              for (final s in pasos.skip(1 + foco.length).take(6)) s.dialogo?.en
            ],
            [for (final d in e.dialogo) d.en],
            reason: e.id,
          );
        }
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

      String oido() => tester
          .widget<BotonEscuchar>(
            find.descendant(
              of: find.byKey(const Key('leccion_paso')),
              matching: find.byType(BotonEscuchar),
            ),
          )
          .texto;

      String voz(Key k) => tester
          .widget<BotonEscuchar>(
            find.descendant(
              of: find.byKey(k),
              matching: find.byType(BotonEscuchar),
            ),
          )
          .texto;

      // Después, la palabra centro con su voz.
      await tester.tap(find.byKey(const Key('leccion_continuar')));
      await Pasarela.asentar(tester);
      expect(oido(), escena.palabras[escena.centro]!.en);

      // Las palabras salen en el orden de la escena (recortadas al cupo del
      // niño) y, tras ellas, la primera pregunta de la cadena.
      final foco = palabrasDaEscena(escena);
      final oidas = [oido()];
      final primera = c == 'curso_0_2'
          ? find.text('Pregunta 1 de ${escena.cadena.length}')
          : find.textContaining('Paso 1 de 6 · ');
      for (var i = 0; i < foco.length && primera.evaluate().isEmpty; i++) {
        await tester.tap(find.byKey(const Key('leccion_continuar')));
        await Pasarela.asentar(tester);
        if (primera.evaluate().isEmpty) oidas.add(oido());
      }
      expect(oidas, [
        for (final k in foco.take(oidas.length)) escena.palabras[k]!.en,
      ]);
      expect(primera, findsOneWidget);
      if (c == 'curso_0_2') {
        expect(oido(), escena.cadena.first.en);
        return;
      }
      // Lúa pregunta el primer paso; el adulto espera y luego Lúa amplía.
      expect(oido(), escena.dialogo.first.en);
      expect(find.byKey(const Key('dialogo_respuesta')), findsNothing);
      await tester.ensureVisible(
        find.byKey(const Key('dialogo_ver_respuesta')),
      );
      await tester.tap(find.byKey(const Key('dialogo_ver_respuesta')));
      await Pasarela.asentar(tester);
      expect(
        voz(const Key('dialogo_respuesta')),
        escena.dialogo.first.respuesta,
      );
      // Y los seis pasos, uno tras otro, cada uno con su pregunta.
      for (var i = 1; i < escena.dialogo.length; i++) {
        await tester.tap(find.byKey(const Key('leccion_continuar')));
        await Pasarela.asentar(tester);
        expect(find.textContaining('Paso ${i + 1} de 6 · '), findsOneWidget);
        expect(
          voz(const Key('dialogo_pregunta')),
          escena.dialogo[i].en,
        );
      }
    });
  }
}
