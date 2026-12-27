import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/brand/lua_valeria.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/audio/widgets/boton_escuchar.dart';
import 'package:descubre_con_lua/core/brand/lamina_vector.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/celebracion_xuntos.dart';
import 'package:descubre_con_lua/core/widgets/movimiento.dart';
import 'package:descubre_con_lua/core/widgets/toca_e_celebra.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';

import '../helpers/pasarela.dart';

/// O-20261224-1: en EMPEZAR, las láminas de las preguntas de tocar responden:
/// se celebra el acierto, se anima a repetir, se puede seguir y al final se
/// felicita por lo encontrado. En las cinco edades, en casa y en el aula.
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  const idades = {
    'curso_0_2': 1,
    'curso_2_3': 2,
    'curso_3_4': 3,
    'curso_4_5': 4,
    'curso_5_6': 5,
  };
  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );
  // Un martes lectivo.
  final agora = DateTime(2026, 10, 6, 10);

  Finder chave(String k) => find.byKey(Key(k));

  Future<void> asentar(WidgetTester t) async {
    for (var i = 0; i < 6; i++) {
      await t.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 40)));
      await t.pump(const Duration(milliseconds: 120));
    }
  }

  void pantalla(WidgetTester t, Size s, {double texto = 1}) {
    t.view.physicalSize = s;
    t.view.devicePixelRatio = 1.0;
    t.platformDispatcher.textScaleFactorTestValue = texto;
    addTearDown(t.view.reset);
    addTearDown(t.platformDispatcher.clearTextScaleFactorTestValue);
  }

  /// El camino real: Hoy (casa o aula) y el nodo de hoy.
  Future<void> empezar(
    WidgetTester t,
    String c,
    AppLanguage lang, {
    bool aula = false,
  }) async {
    pantalla(t, const Size(412, 915));
    await t.pumpWidget(
      MaterialApp(
        key: ValueKey('$c$aula$lang'),
        theme: AppTheme.temaFamilias,
        home: aula
            ? HoxeDocentesScreen(
                repository: p.contenido,
                language: lang,
                onLanguageChanged: (_) {},
                cursoId: c,
                onCambiarCurso: (_) {},
                audioService: p.audio,
                agora: agora,
              )
            : PortalFamiliasScreen(
                repository: p.contenido,
                audioService: p.audio,
                currentLanguage: lang,
                onToggleLanguage: () {},
                premios: p.premios,
                calendario: p.store,
                criancas: CriancasStore.enMemoria([
                  Crianza(id: 'c1', nome: 'Uxía', idade: idades[c]!, curso: c),
                ]),
                agora: agora,
              ),
      ),
    );
    await asentar(t);
    await t.ensureVisible(chave('learn_empezar'));
    await asentar(t);
    await t.tap(chave('learn_empezar'));
    await asentar(t);
    expect(chave('leccion_paso'), findsOneWidget);
  }

  Future<void> continuar(WidgetTester t) async {
    // Con la máquina cargada, la lección tarda más que la espera fija.
    for (var i = 0;
        i < 40 && chave('leccion_continuar').evaluate().isEmpty;
        i++) {
      await asentar(t);
    }
    await t.tap(chave('leccion_continuar'));
    await asentar(t);
  }

  /// La primera pregunta con respuesta: las de cuerpo, sin ella, se pasan.
  Future<TocaECelebra> ataAPregunta(WidgetTester t) async {
    for (var i = 0; i < 80; i++) {
      for (final w in t.widgetList<TocaECelebra>(find.byType(TocaECelebra))) {
        if (w.respuesta != null) return w;
      }
      await continuar(t);
    }
    fail('sin pregunta de tocar');
  }

  Future<void> ataOFin(WidgetTester t) async {
    for (var i = 0; i < 80; i++) {
      if (chave('leccion_fin').evaluate().isNotEmpty) return;
      await continuar(t);
    }
    fail('sin final');
  }

  /// Entero dentro de la hoja del paso, sin desplazarla.
  void aVista(WidgetTester t, String k) {
    final vista = t.getRect(chave('leccion_paso'));
    final r = t.getRect(chave(k));
    expect(r.top >= vista.top && r.bottom <= vista.bottom, isTrue,
        reason: '$k en $r, vista $vista');
  }

  Future<void> tocar(WidgetTester t, String id) async {
    await t.ensureVisible(chave('leccion_toca_$id'));
    await t.pump();
    await t.tap(chave('leccion_toca_$id'));
    await asentar(t);
  }

  String mala(TocaECelebra q) =>
      q.opciones.firstWhere((o) => o.id != q.respuesta).id;

  List<String> laminasDoFinal(WidgetTester t) => [
        for (final l in t.widgetList<LaminaEscena>(find.descendant(
            of: chave('acertos_laminas'), matching: find.byType(LaminaEscena))))
          l.clave,
      ];

  test('las 200 escenas: cada pregunta de tocar responde, con su voz', () {
    var escenas = 0, preguntas = 0;
    bool grabada(String en) => voiceAssetCandidates(
            estiloIngles(en, paraNeno: true), en, AppLanguage.en)
        .any((r) => File(r).existsSync());
    for (final c in idades.keys) {
      for (final e in escenasDe(c).escenas) {
        escenas++;
        for (final dia in [null, 1, 2, 3, 4, 5]) {
          final hoxe = dia == null ? e : e.paraElDia(dia);
          final pasos = pasosDaEscena(e, AppLanguage.es, dia: dia);
          final cadea = [
            for (final s in pasos)
              if (s.peza?.tipo == 'frase' && s.dialogo == null) s,
          ];
          expect(cadea.length, hoxe.cadena.length, reason: '${e.id} $dia');
          final ids = <String>{};
          for (final (i, q) in hoxe.cadena.indexed) {
            final toca = cadea[i].toca;
            if (!q.esToca) {
              // Sin respuesta: cualquiera de sus láminas es buena.
              expect(toca?.respuesta, isNull, reason: '${e.id} $dia $i');
              expect([
                for (final o in toca?.opcions ?? <OpcionToca>[]) o.id
              ], [
                for (final k in q.palabras)
                  if (e.palabras[k]?.lamina != null) k,
              ], reason: e.id);
              continue;
            }
            preguntas++;
            expect(toca, isNotNull, reason: '${e.id} $dia ${q.en}');
            expect([for (final o in toca!.opcions) o.id], q.opciones,
                reason: e.id);
            expect(toca.opcions.every((o) => o.lamina != null), isTrue);
            expect(q.opciones, contains(toca.respuesta), reason: e.id);
            expect(toca.respuesta, q.respuesta);
            expect(ids.add(toca.preguntaId), isTrue, reason: e.id);
            expect(grabada(q.en), isTrue, reason: q.en);
            expect(grabada(e.palabras[q.respuesta]!.en), isTrue,
                reason: q.respuesta);
          }
        }
      }
    }
    expect(escenas, 200);
    expect(preguntas, greaterThan(2412));
  });

  for (final c in idades.keys) {
    for (final aula in [false, true]) {
      final sitio = aula ? 'aula' : 'casa';
      final lang =
          (idades[c]!.isEven) != aula ? AppLanguage.gl : AppLanguage.es;
      testWidgets(
          '$c en $sitio (${lang.code}), 360x640 y letra 1.5: acertar, seguir '
          'y final', (t) async {
        await empezar(t, c, lang, aula: aula);
        pantalla(t, const Size(360, 640), texto: 1.5);
        await asentar(t);
        final q = await ataAPregunta(t);
        final boa = q.opciones.firstWhere((o) => o.id == q.respuesta);
        await tocar(t, boa.id);
        aVista(t, 'leccion_toca_acerto');
        expect(
          voiceAssetCandidates(VoiceStyle.slow, boa.en, AppLanguage.en),
          contains(p.audio.currentAssetPath),
        );
        await p.audio.stop();
        await continuar(t);
        await ataOFin(t);
        expect(find.byType(FelicitacionAcertos), findsOneWidget);
        expect(find.byType(CelebracionXuntos), findsOneWidget);
        expect(laminasDoFinal(t), [boa.lamina]);
        expect(
            find.textContaining('Uxía'), aula ? findsNothing : findsOneWidget);
        expect(find.textContaining('STEAM: '), findsOneWidget);
        // En casa la lección trae premios; en el aula no hay niño. Van debajo
        // de la felicitación: se baja hasta ellos.
        final rolo = find
            .descendant(
                of: chave('leccion_fin'), matching: find.byType(Scrollable))
            .first;
        await t.scrollUntilVisible(chave('leccion_fin_racha'), 120,
            scrollable: rolo);
        expect(chave('leccion_fin_xp'), findsOneWidget);
        await t.drag(rolo, const Offset(0, -900));
        await asentar(t);
        expect(
            chave('leccion_fin_nivel'), aula ? findsNothing : findsOneWidget);
        expect(t.takeException(), isNull);
      });
    }
  }

  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    testWidgets(
        'dos veces mal: ánimo y ayuda, repetir suena como la pregunta, y '
        'acertar después (${lang.code})', (t) async {
      await empezar(t, 'curso_3_4', lang);
      pantalla(t, const Size(390, 844));
      await asentar(t);
      final q = await ataAPregunta(t);

      // La grabación del BotonEscuchar de la pregunta.
      final boton = find.descendant(
          of: chave('leccion_paso'), matching: find.byType(BotonEscuchar));
      final frase = t.widget<BotonEscuchar>(boton).texto;
      await t.ensureVisible(boton);
      await t.tap(
          find.descendant(of: boton, matching: find.byType(InkWell)).first);
      await t.pump(const Duration(milliseconds: 500));
      await asentar(t);
      final daPregunta = p.audio.currentAssetPath;
      expect(
        voiceAssetCandidates(VoiceStyle.child, frase, AppLanguage.en),
        contains(daPregunta),
      );
      await p.audio.stop();

      await tocar(t, mala(q));
      expect(chave('leccion_toca_animo'), findsOneWidget);
      expect(chave('leccion_toca_axuda'), findsNothing);
      await tocar(t, mala(q));
      aVista(t, 'leccion_toca_animo');
      aVista(t, 'leccion_toca_axuda');
      expect(chave('leccion_toca_acerto'), findsNothing);
      p.audio.reset();
      await t.ensureVisible(chave('leccion_toca_repetir'));
      await t.tap(chave('leccion_toca_repetir'));
      await asentar(t);
      expect(p.audio.currentAssetPath, daPregunta);
      await p.audio.stop();

      await tocar(t, q.respuesta!);
      aVista(t, 'leccion_toca_acerto');
      expect(chave('leccion_toca_animo'), findsNothing);
      await p.audio.stop();
      await ataOFin(t);
      expect(laminasDoFinal(t),
          [q.opciones.firstWhere((o) => o.id == q.respuesta).lamina]);
    });

    testWidgets('seguir sin acertar: final sin láminas (${lang.code})',
        (t) async {
      await empezar(t, 'curso_2_3', lang);
      final q = await ataAPregunta(t);
      await tocar(t, mala(q));
      await continuar(t);
      await ataOFin(t);
      expect(find.byType(FelicitacionAcertos), findsOneWidget);
      expect(chave('acertos_laminas'), findsNothing);
      await asentar(t);
      final titular =
          t.widget<CelebracionXuntos>(find.byType(CelebracionXuntos)).titular;
      final textos =
          json.decode(File(AnimosLua.asset).readAsStringSync()) as Map;
      expect(
        [for (final x in textos['final_sen_acertos'] as List) x[lang.code]],
        contains(titular),
      );
    });
  }

  testWidgets('se acaba el tiempo: «Celebrar y cerrar» felicita lo encontrado',
      (t) async {
    await empezar(t, 'curso_4_5', AppLanguage.es);
    final q = await ataAPregunta(t);
    await tocar(t, q.respuesta!);
    await p.audio.stop();
    for (var i = 0; i < 320; i++) {
      await t.pump(const Duration(seconds: 1));
    }
    await asentar(t);
    await t.tap(chave('session_modal_finish'));
    await asentar(t);
    expect(chave('leccion_fin'), findsOneWidget);
    expect(laminasDoFinal(t),
        [q.opciones.firstWhere((o) => o.id == q.respuesta).lamina]);
  });

  testWidgets('movimiento: confeti al acertar; reducido, sin él', (t) async {
    for (final quieto in [true, false]) {
      luaQuieta = quieto;
      addTearDown(() => luaQuieta = true);
      final e = escenasDe('curso_5_6').escenas.first;
      final paso = pasosDaEscena(e, AppLanguage.es)
          .firstWhere((s) => s.toca?.respuesta != null);
      pantalla(t, const Size(360, 640), texto: 1.5);
      await t.pumpWidget(MaterialApp(
        key: ValueKey(quieto),
        theme: AppTheme.temaFamilias,
        home: LeccionDuolingoScreen(
          pasos: [paso],
          language: AppLanguage.es,
          audioService: p.audio,
          semana: 'x',
          palabrasDaSemana: const [],
        ),
      ));
      await asentar(t);
      await tocar(t, paso.toca!.respuesta!);
      expect(chave('leccion_toca_acerto'), findsOneWidget);
      expect(
        find.descendant(
            of: find.byType(TocaECelebra), matching: find.byType(Confeti)),
        quieto ? findsNothing : findsOneWidget,
      );
      await p.audio.stop();
      await t.tap(chave('leccion_continuar'));
      await asentar(t);
      expect(chave('leccion_fin'), findsOneWidget);
      // Un solo confeti en el final.
      expect(find.byType(Confeti), quieto ? findsAny : findsOneWidget);
      expect(t.takeException(), isNull);
      await t.pumpWidget(const SizedBox());
      await t.pump(const Duration(seconds: 3));
    }
  });

  testWidgets('sin preguntas de tocar, el final es el de siempre', (t) async {
    final e = escenasDe('curso_5_6').escenas.first;
    final paso =
        pasosDaEscena(e, AppLanguage.es).firstWhere((s) => s.toca == null);
    await t.pumpWidget(MaterialApp(
      theme: AppTheme.temaFamilias,
      home: LeccionDuolingoScreen(
        pasos: [paso],
        language: AppLanguage.es,
        audioService: p.audio,
        semana: 'x',
        palabrasDaSemana: const [],
      ),
    ));
    await asentar(t);
    expect(find.byType(TocaECelebra), findsNothing);
    await continuar(t);
    expect(find.byType(FelicitacionAcertos), findsNothing);
    expect(find.text('¡Muy bien!\nLección completada.'), findsOneWidget);
  });
}
