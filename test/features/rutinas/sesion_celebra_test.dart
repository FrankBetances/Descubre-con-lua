import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/brand/lamina_vector.dart';
import 'package:descubre_con_lua/core/brand/lua_valeria.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/ability_rating_store.dart';
import 'package:descubre_con_lua/core/storage/local_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/celebracion_xuntos.dart';
import 'package:descubre_con_lua/core/widgets/movimiento.dart';
import 'package:descubre_con_lua/core/widgets/toca_e_celebra.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/visual_ability_rating_scale.dart';

import '../../helpers/pasarela.dart';

/// O-20261224-1: en la sesión de 5 minutos las imágenes de la escena y del
/// reconocimiento se tocan: se celebra, se anima, nunca se bloquea y al final
/// se felicita, sin guardar nada. Por Hoy, en las cinco edades.
const idades = {
  'curso_0_2': 1,
  'curso_2_3': 2,
  'curso_3_4': 3,
  'curso_4_5': 4,
  'curso_5_6': 5,
};

void main() {
  final p = Pasarela();
  setUpAll(() async {
    await p.cargar();
    // Como main.dart: las escenas, leídas antes de abrir Hoy.
    for (final c in idades.keys) {
      EscenasRepositorio.poner(
          c,
          EscenasCurso.fromJson(json.decode(
              File('assets/content/escenas/escenas_$c.json')
                  .readAsStringSync()) as Map<String, dynamic>));
    }
  });
  tearDownAll(p.limpar);

  // Un martes lectivo.
  final agora = DateTime(2026, 10, 6, 10);

  Finder chave(String k) => find.byKey(Key(k));
  final lista = chave('micro_capsule_session_list');

  Future<void> asentar(WidgetTester t) async {
    for (var i = 0; i < 4; i++) {
      await t.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 40)));
      await t.pump(const Duration(milliseconds: 60));
    }
  }

  void pantalla(WidgetTester t, Size s, {double texto = 1}) {
    t.view.physicalSize = s;
    t.view.devicePixelRatio = 1.0;
    t.platformDispatcher.textScaleFactorTestValue = texto;
    addTearDown(t.view.reset);
    addTearDown(t.platformDispatcher.clearTextScaleFactorTestValue);
  }

  late Directory tmp;
  late AbilityRatingStore notas;
  setUp(() {
    tmp = Directory.systemTemp.createTempSync('sesion_celebra_');
    AbilityRatingStore.crear = () => notas = AbilityRatingStore.enMemoria();
  });
  tearDown(() {
    tmp.deleteSync(recursive: true);
    AbilityRatingStore.crear = AbilityRatingStore.enMemoria;
  });

  /// El camino real: Hoy, la tarjeta de la sesión y la primera cápsula.
  Future<void> abrir(WidgetTester t, String c, AppLanguage lang) async {
    pantalla(t, const Size(412, 915));
    await t.pumpWidget(MaterialApp(
      key: ValueKey('$c$lang'),
      theme: AppTheme.temaFamilias,
      home: PortalFamiliasScreen(
        repository: p.contenido,
        audioService: p.audio,
        currentLanguage: lang,
        onToggleLanguage: () {},
        premios: p.premios,
        calendario: p.store,
        criancas: CriancasStore.enMemoria(
          [Crianza(id: 'c1', nome: 'Uxía', idade: idades[c]!, curso: c)],
          store: LocalStore(
              fileName: 'criancas.json', overrideDirectory: tmp.path),
        ),
        agora: agora,
      ),
    ));
    await asentar(t);
    await Pasarela.abrirTarxeta(t, 'sesion');
    await t.ensureVisible(chave('hoxe_capsula_1_tpr'));
    await t.pumpAndSettle();
    await t.tap(chave('hoxe_capsula_1_tpr'));
    await t.pumpAndSettle();
    expect(chave('step_greeting_steam'), findsOneWidget);
  }

  // El botón puede quedar fuera de la vista al cambiar el alto del paso.
  final siguiente =
      find.byKey(const Key('session_step_next'), skipOffstage: false);
  bool podeSeguir(WidgetTester t) =>
      t.widget<FilledButton>(siguiente).onPressed != null;
  // Sin botón ya es el final: se completó o se acabó el tiempo.
  bool rematada() => find
      .byType(FelicitacionAcertos, skipOffstage: false)
      .evaluate()
      .isNotEmpty;

  Future<void> seguir(WidgetTester t) async {
    if (siguiente.evaluate().isEmpty) {
      await t.scrollUntilVisible(chave('session_step_next'), 200,
          scrollable: find
              .descendant(of: lista, matching: find.byType(Scrollable))
              .first);
    }
    for (var s = 0; s < 30 && !rematada() && !podeSeguir(t); s++) {
      await t.pump(const Duration(seconds: 1));
    }
    if (rematada()) return;
    await t.ensureVisible(siguiente);
    await t.pump();
    await t.tap(chave('session_step_next'));
    await t.pump(const Duration(milliseconds: 50));
  }

  Future<TocaECelebra> ata(WidgetTester t, String prefixo) async {
    for (var i = 0; i < 60; i++) {
      for (final w
          in t.widgetList<TocaECelebra>(find.byType(TocaECelebra)).toList()) {
        // Las de cuerpo, sin respuesta, se pasan.
        if (w.prefixoClave == prefixo && w.respuesta != null) {
          await asentar(t);
          return w;
        }
      }
      await seguir(t);
    }
    fail('sin paso $prefixo');
  }

  Future<void> tocar(WidgetTester t, String k) async {
    await t.ensureVisible(chave(k));
    await t.pump();
    await t.tap(chave(k));
    await asentar(t);
  }

  String mala(TocaECelebra q) =>
      q.opciones.firstWhere((o) => o.id != q.respuesta).id;
  OpcionToca boa(TocaECelebra q) =>
      q.opciones.firstWhere((o) => o.id == q.respuesta);

  /// Entero dentro de la lista, sin desplazarla.
  void aVista(WidgetTester t, String k) {
    final vista = t.getRect(lista);
    final r = t.getRect(chave(k));
    expect(r.top >= vista.top && r.bottom <= vista.bottom, isTrue,
        reason: '$k en $r, vista $vista');
  }

  void sinAlarma(WidgetTester t) {
    const alarma = [
      Color(0xFFE65100),
      Color(0xFFBF360C),
      Color(0xFFC62828),
      Color(0xFFFFEBEE),
    ];
    for (final w in t.allWidgets) {
      final cores = <Color?>[];
      if (w is Text) cores.add(w.style?.color);
      if (w is Icon) cores.add(w.color);
      if (w is Container && w.decoration is BoxDecoration) {
        final d = w.decoration! as BoxDecoration;
        cores.add(d.color);
        if (d.border case final Border b) cores.add(b.top.color);
      }
      for (final c in cores) {
        expect(alarma, isNot(contains(c)), reason: '$w');
      }
    }
  }

  String gardado() => [
        for (final f in tmp.listSync().whereType<File>())
          '${f.path}:${f.readAsStringSync()}',
      ].join('|');

  List<String> laminasDoFinal(WidgetTester t) => [
        for (final l in t.widgetList<LaminaEscena>(find.descendant(
            of: chave('acertos_laminas'), matching: find.byType(LaminaEscena))))
          l.clave,
      ];

  Future<void> rematar(WidgetTester t) async {
    await t.scrollUntilVisible(chave('capsule_finish_now'), 200,
        scrollable: find
            .descendant(of: lista, matching: find.byType(Scrollable))
            .first);
    await t.ensureVisible(chave('capsule_finish_now'));
    await t.pump();
    await t.tap(chave('capsule_finish_now'));
    await asentar(t);
  }

  List<String> textosAnimos(String lista, AppLanguage lang) => [
        for (final x in (json.decode(File(AnimosLua.asset).readAsStringSync())
            as Map)[lista] as List)
          x[lang.code] as String,
      ];

  for (final c in idades.keys) {
    final lang = idades[c]!.isEven ? AppLanguage.gl : AppLanguage.es;
    testWidgets(
        '$c (${lang.code}), 360x640 y letra 1.5: reconocimiento y escena '
        'con imágenes, se sigue sin acertar y se felicita', (t) async {
      await abrir(t, c, lang);
      pantalla(t, const Size(360, 640), texto: 1.5);
      await asentar(t);

      // Reconocimiento de la palabra nueva.
      var q = await ata(t, 'session_choice');
      expect(q.conPalabra, isTrue);
      expect(q.opciones, hasLength(3));
      for (final o in q.opciones) {
        expect(
          find.descendant(
              of: chave('session_choice_${o.id}'),
              matching: find.byKey(Key('lamina_palabra_${o.lamina}'))),
          findsOneWidget,
          reason: o.en,
        );
        expect(
            find.descendant(
                of: chave('session_choice_${o.id}'), matching: find.text(o.en)),
            findsOneWidget);
        expect(find.text('${o.en} · ${o.significado.resolve(lang)}'),
            findsOneWidget);
      }
      final antes = gardado();

      await tocar(t, 'session_choice_${mala(q)}');
      expect(chave('session_choice_animo'), findsOneWidget);
      expect(chave('session_choice_axuda'), findsNothing);
      await tocar(t, 'session_choice_${mala(q)}');
      expect(chave('session_choice_axuda'), findsOneWidget);
      expect(chave('session_choice_acerto'), findsNothing);
      sinAlarma(t);
      p.audio.reset();
      await tocar(t, 'session_choice_repetir');
      expect(p.audio.currentAssetPath, isNotNull);
      await p.audio.stop();

      await tocar(t, 'session_choice_${q.respuesta}');
      aVista(t, 'session_choice_acerto');
      expect(chave('session_choice_animo'), findsNothing);
      await p.audio.stop();
      final primeira = boa(q);
      await seguir(t);

      // Primera pregunta de tocar de la escena: mal dos veces y se sigue.
      q = await ata(t, 'escena_opcion');
      final frase = t.widget<Text>(chave('escena_pregunta_en')).data!;
      final guia = t.widget<Text>(chave('escena_guia_adulto')).data;
      await tocar(t, 'escena_opcion_${mala(q)}');
      await tocar(t, 'escena_opcion_${mala(q)}');
      expect(chave('escena_opcion_animo'), findsOneWidget);
      expect(chave('escena_opcion_axuda'), findsOneWidget);
      expect(t.widget<Text>(chave('escena_guia_adulto')).data, guia);
      sinAlarma(t);
      p.audio.reset();
      await tocar(t, 'escena_opcion_repetir');
      expect(
        voiceAssetCandidates(
            estiloIngles(frase, paraNeno: true), frase, AppLanguage.en),
        contains(p.audio.currentAssetPath),
      );
      await p.audio.stop();
      for (var s = 0; s < 30 && !podeSeguir(t); s++) {
        await t.pump(const Duration(seconds: 1));
      }
      expect(podeSeguir(t), isTrue, reason: 'sin acertar se sigue');
      await seguir(t);

      // La siguiente: acertar.
      q = await ata(t, 'escena_opcion');
      await tocar(t, 'escena_opcion_${q.respuesta}');
      aVista(t, 'escena_opcion_acerto');
      expect(t.widget<Text>(chave('escena_guia_adulto')).data, guia);
      await p.audio.stop();
      final segunda = boa(q);

      // Nada guardado por tocar.
      expect(gardado(), antes);
      expect(notas.entries, isEmpty);
      expect(notas.wordScores, isEmpty);

      await rematar(t);
      expect(find.byType(FelicitacionAcertos), findsOneWidget);
      expect(
        laminasDoFinal(t),
        {primeira.lamina, segunda.lamina}.toList(),
      );
      expect(find.textContaining('STEAM: '), findsOneWidget);
      // Arriba del final, sin desplazar.
      expect(t.getTopLeft(find.byType(FelicitacionAcertos)).dy,
          greaterThanOrEqualTo(t.getTopLeft(lista).dy));
      final rolo =
          find.descendant(of: lista, matching: find.byType(Scrollable)).first;
      await t.scrollUntilVisible(chave('rating_confirm'), 200,
          scrollable: rolo);
      expect(find.byType(VisualAbilityRatingScale), findsOneWidget);
      expect(t.takeException(), isNull);
    });
  }

  for (final lang in [AppLanguage.es, AppLanguage.gl]) {
    testWidgets('toda la sesión sin tocar: final sin láminas (${lang.code})',
        (t) async {
      await abrir(t, 'curso_2_3', lang);
      for (var i = 0; i < 60; i++) {
        if (find.byType(FelicitacionAcertos).evaluate().isNotEmpty) break;
        await seguir(t);
      }
      await asentar(t);
      expect(find.byType(FelicitacionAcertos), findsOneWidget);
      expect(chave('acertos_laminas'), findsNothing);
      expect(
        textosAnimos('final_sen_acertos', lang),
        contains(t
            .widget<CelebracionXuntos>(find.byType(CelebracionXuntos))
            .titular),
      );
    });
  }

  testWidgets('se acaba el tiempo: se felicita lo encontrado', (t) async {
    await abrir(t, 'curso_4_5', AppLanguage.es);
    luaQuieta = true;
    final q = await ata(t, 'session_choice');
    await tocar(t, 'session_choice_${q.respuesta}');
    await p.audio.stop();
    luaQuieta = false;
    addTearDown(() => luaQuieta = true);
    for (var i = 0; i < 320; i++) {
      await t.pump(const Duration(seconds: 1));
    }
    await asentar(t);
    final confetiDaFelicitacion = find.descendant(
        of: find.byType(FelicitacionAcertos), matching: find.byType(Confeti));
    // El aviso de tiempo cumplido trae su confeti: mientras, solo ese.
    expect(chave('session_timeout_modal'), findsOneWidget);
    expect(confetiDaFelicitacion, findsNothing);
    await t.tap(chave('session_modal_finish'));
    await t.pump(const Duration(milliseconds: 500));
    await asentar(t);
    expect(confetiDaFelicitacion, findsOneWidget);
    expect(chave('session_timeout_banner'), findsOneWidget);
    expect(laminasDoFinal(t), [boa(q).lamina]);
  });

  testWidgets('«+2 min para acabar» devuelve a la sesión en el mismo paso',
      (t) async {
    await abrir(t, 'curso_4_5', AppLanguage.es);
    luaQuieta = true;
    final q = await ata(t, 'session_choice');
    for (var i = 0; i < 320; i++) {
      await t.pump(const Duration(seconds: 1));
    }
    await asentar(t);
    expect(chave('session_timeout_modal'), findsOneWidget);
    await t.tap(chave('session_modal_extend'));
    await t.pump(const Duration(milliseconds: 500));
    await asentar(t);
    expect(chave('session_timeout_modal'), findsNothing);
    expect(find.byType(VisualAbilityRatingScale), findsNothing);
    expect(chave('session_choice_${q.respuesta}'), findsOneWidget);
    await seguir(t);
    expect(chave('session_choice_${q.respuesta}'), findsNothing);
    // Al cumplirse los dos minutos se cierra, ya sin otra prórroga.
    for (var i = 0; i < 130; i++) {
      await t.pump(const Duration(seconds: 1));
    }
    await asentar(t);
    expect(chave('session_modal_extend'), findsNothing);
    await t.tap(chave('session_modal_finish'));
    await t.pump(const Duration(milliseconds: 500));
    await asentar(t);
    expect(chave('session_timeout_banner'), findsOneWidget);
    expect(find.byType(VisualAbilityRatingScale), findsOneWidget);
  });

  testWidgets(
      'movimiento: confeti al acertar y uno solo al final; reducido, ninguno',
      (t) async {
    for (final quieto in [false, true]) {
      luaQuieta = quieto;
      addTearDown(() => luaQuieta = true);
      p.audio.reset();
      // Hoy se abre quieto: tiene animaciones sin fin.
      luaQuieta = true;
      await abrir(t, 'curso_5_6', quieto ? AppLanguage.gl : AppLanguage.es);
      luaQuieta = quieto;
      final q = await ata(t, 'session_choice');
      await tocar(t, 'session_choice_${q.respuesta}');
      expect(
        find.descendant(
            of: find.byType(TocaECelebra), matching: find.byType(Confeti)),
        quieto ? findsNothing : findsOneWidget,
      );
      await p.audio.stop();
      await rematar(t);
      int confetis() => find.byType(Confeti).evaluate().length;
      if (!quieto) expect(confetis(), 1);
      final rolo =
          find.descendant(of: lista, matching: find.byType(Scrollable)).first;
      for (final k in [
        'rating_comprehension_4',
        'rating_repetition_4',
        'rating_confirm',
      ]) {
        final f = k == 'rating_confirm' ? chave(k) : find.byKey(ValueKey(k));
        await t.scrollUntilVisible(f, 150, scrollable: rolo);
        await t.ensureVisible(f);
        await t.pump();
        await t.tap(f);
        await t.pump(const Duration(milliseconds: 100));
      }
      await asentar(t);
      expect(chave('lua_celebration_reward'), findsOneWidget);
      // La felicitación deja de echar confeti al guardar.
      expect(
        find.descendant(
            of: find.byType(FelicitacionAcertos, skipOffstage: false),
            matching: find.byType(Confeti, skipOffstage: false)),
        findsNothing,
      );
      expect(t.takeException(), isNull);
      await t.pumpWidget(const SizedBox());
      await t.pump(const Duration(seconds: 3));
    }
  });
}
