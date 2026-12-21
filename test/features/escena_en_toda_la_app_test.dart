import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/leccion_model.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/criancas/resultados_crianza_screen.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:descubre_con_lua/features/estimulacion/views/estimulacion_screen.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/leccions/widgets/leccion_da_semana.dart';

import '../helpers/pasarela.dart';

/// O-20261217-2 (F-20261217-1): de 2 a 6 años la escena de la semana manda
/// en toda la app, como el proyecto en 0-2: Hoy de casa, la lección de la
/// semana, Hoy del Modo Aula, Estimulación y los resultados del niño enseñan
/// sus palabras, cómo se conectan y su cadena de preguntas.
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  const cursos = ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6'];
  const idades = {
    'curso_2_3': 2,
    'curso_3_4': 3,
    'curso_4_5': 4,
    'curso_5_6': 5,
  };
  final agora = DateTime(2026, 10, 6, 10);
  final toca = DiaQueToca.para(agora: agora);
  final leccions =
      Leccions.fromRaw(File(Leccions.assetPath).readAsStringSync());

  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );

  setUpAll(() {
    for (final c in cursos) {
      EscenasRepositorio.poner(c, escenasDe(c));
    }
  });

  EscenaSemana escenaDe(String c) =>
      escenasDe(c).da(toca.dia.mesCalendario, toca.dia.semana)!;

  Future<void> alto(WidgetTester tester) async {
    // Pantalla muy alta: todo lo de la pantalla se construye a la vez.
    tester.view.physicalSize = const Size(412, 30000);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
  }

  Future<void> esperar(WidgetTester tester) async {
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 300)),
    );
    await Pasarela.asentar(tester);
  }

  /// La tarjeta de la escena con sus palabras, sus conexiones y la cadena
  /// entera de preguntas.
  void tarxetaConPreguntas(Key clave, EscenaSemana e) {
    final tarxeta = find.byKey(clave);
    expect(tarxeta, findsOneWidget, reason: '$clave ${e.id}');
    Finder dentro(Finder f) => find.descendant(of: tarxeta, matching: f);
    expect(dentro(find.text(e.tema.es)), findsOneWidget, reason: e.id);
    expect(
      dentro(find.byKey(Key('escena_semana_palabra_${e.centro}'))),
      findsOneWidget,
      reason: e.id,
    );
    // O-20261217-3: de 2 a 6, el Proyecto de la semana con los seis pasos
    // del diálogo de Lúa, cada uno con su pregunta y su respuesta ampliada.
    expect(
      dentro(find.byKey(const Key('escena_semana_preguntas'))),
      findsOneWidget,
      reason: e.id,
    );
    expect(e.dialogo.length, 6, reason: e.id);
    for (var i = 1; i <= e.dialogo.length; i++) {
      expect(
        dentro(find.byKey(Key('escena_semana_paso_$i'))),
        findsOneWidget,
        reason: '${e.id} paso $i',
      );
    }
  }

  test('cada escena de 2 a 6 trae su núcleo, más y apoyo con rutinas', () {
    for (final c in cursos) {
      for (final e in escenasDe(c).escenas) {
        expect(e.capas.keys, containsAll(['nucleo', 'mais', 'apoio']),
            reason: e.id);
        final enEscena = {
          for (final w in e.palabras.values) w.en,
          for (final q in e.cadena) q.en,
        };
        for (final capa in e.capas.values) {
          expect(capa.texto.es, contains('«${e.tema.es}»'), reason: e.id);
          expect(enEscena, contains(capa.en), reason: e.id);
          for (final pz in capa.pezas) {
            expect(enEscena, contains(pz.en), reason: '${e.id} ${pz.en}');
          }
          expect(capa.rutinas, isNotEmpty, reason: e.id);
          for (final r in capa.rutinas.values) {
            expect(enEscena, contains(r.en), reason: '${e.id} ${r.en}');
          }
        }
      }
    }
  });

  for (final c in cursos) {
    group(c, () {
      testWidgets(
          'Hoy de casa: cabecera, palabras, núcleo, rutinas y '
          'preguntas son de la escena', (tester) async {
        await alto(tester);
        final e = escenaDe(c);
        final store = CriancasStore.enMemoria([
          Crianza(id: 'c1', nome: 'Uxía', idade: idades[c]!, curso: c),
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
              agora: agora,
            ),
          ),
        );
        await esperar(tester);

        // La cabecera del camino lleva el tema de la escena y su STEAM.
        expect(find.text(e.tema.es), findsWidgets);
        // O-20261221-3: la escena, en su tarjeta de Hoy.
        await Pasarela.abrirTarxeta(tester, 'escena');
        tarxetaConPreguntas(const Key('hoxe_escena_semana'), e);
        await Pasarela.volverDaTarxeta(tester);
        // Las palabras de hoy, en su tarjeta, son las de la escena.
        final nombra =
            find.textContaining('scena «${e.tema.es}»', skipOffstage: false);
        await Pasarela.abrirTarxeta(tester, 'palabras');
        expect(
            find.byKey(const Key('palabras_escena_semana'),
                skipOffstage: false),
            findsOneWidget);
        expect(
            find.byKey(Key('palabra_escena_${e.centro}'), skipOffstage: false),
            findsOneWidget);
        var nombran = nombra.evaluate().length;
        await Pasarela.volverDaTarxeta(tester);
        // El núcleo y las rutinas de casa nombran la escena.
        await Pasarela.abrirTarxeta(tester, 'semana');
        nombran += nombra.evaluate().length;
        expect(nombran, greaterThanOrEqualTo(2), reason: e.id);
      });

      testWidgets('la lección de la semana empieza por la escena',
          (tester) async {
        await alto(tester);
        final e = escenaDe(c);
        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Scaffold(
              body: SingleChildScrollView(
                child: Column(
                  children: [
                    LeccionFamilia(
                      leccions: leccions,
                      cursoId: c,
                      mesCalendario: toca.dia.mesCalendario,
                      semana: toca.dia.semana,
                      dia: 1,
                      language: AppLanguage.es,
                      audioService: p.audio,
                    ),
                    LeccionDaSemana(
                      leccions: leccions,
                      cursoId: c,
                      mesCalendario: toca.dia.mesCalendario,
                      semana: toca.dia.semana,
                      language: AppLanguage.es,
                      audioService: p.audio,
                    ),
                  ],
                ),
              ),
            ),
          ),
        );
        await esperar(tester);
        final tarxetas = find.byKey(const Key('leccion_escena_semana'));
        expect(tarxetas, findsNWidgets(2), reason: e.id);
        for (var i = 1; i <= e.dialogo.length; i++) {
          expect(find.byKey(Key('escena_semana_paso_$i')), findsNWidgets(2),
              reason: '${e.id} paso $i');
        }
      });

      testWidgets('Hoy del Modo Aula: la escena a la vista y su camino',
          (tester) async {
        await alto(tester);
        final e = escenaDe(c);
        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: HoxeDocentesScreen(
              repository: p.contenido,
              language: AppLanguage.es,
              onLanguageChanged: (_) {},
              cursoId: c,
              onCambiarCurso: (_) {},
              audioService: p.audio,
              agora: agora,
            ),
          ),
        );
        await esperar(tester);
        // El camino del aula lleva el tema de la escena.
        expect(
          find.descendant(
            of: find.byKey(const Key('aula_camino')),
            matching: find.text(e.tema.es),
          ),
          findsOneWidget,
        );
        // O-20261221-3: la escena, en su tarjeta de Hoy.
        await Pasarela.abrirTarxeta(tester, 'escena');
        tarxetaConPreguntas(const Key('hoxe_aula_escena'), e);
      });

      testWidgets('Estimulación trae la escena de la semana', (tester) async {
        await alto(tester);
        final e = escenaDe(c);
        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: EstimulacionScreen(
              language: AppLanguage.es,
              onLanguageChanged: (_) {},
              audioService: p.audio,
              initialCursoId: c,
              initialMes: _indiceMes(toca.dia.mesCalendario),
              enAula: false,
            ),
          ),
        );
        await esperar(tester);
        final enPantalla = escenasDe(c).escenas.where(
              (x) =>
                  x.mes == toca.dia.mesCalendario &&
                  find
                      .descendant(
                        of: find.byKey(const Key('estimulacion_escena_semana')),
                        matching: find.text(x.tema.es),
                      )
                      .evaluate()
                      .isNotEmpty,
            );
        expect(enPantalla, isNotEmpty, reason: e.id);
        tarxetaConPreguntas(
          const Key('estimulacion_escena_semana'),
          enPantalla.first,
        );
      });

      testWidgets('los resultados del niño cuentan las palabras de la escena',
          (tester) async {
        await alto(tester);
        final e = escenaDe(c);
        final store = CriancasStore.enMemoria([
          Crianza(id: 'c1', nome: 'Uxía', idade: idades[c]!, curso: c),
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
        await esperar(tester);
        final observadas = [
          for (final el in find
              .byWidgetPredicate((w) =>
                  w.key is ValueKey<String> &&
                  (w.key! as ValueKey<String>).value.startsWith('observar_'))
              .evaluate())
            (el.widget.key! as ValueKey<String>).value.substring(9),
        ].where((k) => !k.contains('_')).toList();
        expect(observadas, isNotEmpty, reason: e.id);
        expect(observadas.first, e.palabras[e.centro]!.en, reason: e.id);
        final daEscena = {for (final w in e.foco) w.en};
        for (final o in observadas) {
          expect(daEscena, contains(o), reason: '${e.id} $o');
        }
      });
    });
  }
}

/// El índice de mes que usa Estimulación: setembro es 1.
int _indiceMes(int mesCalendario) =>
    mesCalendario >= 9 ? mesCalendario - 8 : mesCalendario + 4;
