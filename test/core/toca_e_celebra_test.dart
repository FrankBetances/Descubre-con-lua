import 'dart:convert';
import 'dart:io';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/brand/lua_valeria.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/celebracion_xuntos.dart';
import 'package:descubre_con_lua/core/widgets/movimiento.dart';
import 'package:descubre_con_lua/core/widgets/toca_e_celebra.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

/// O-20261224-1: la pieza común. Se toca de verdad.
OpcionToca _op(String id) => OpcionToca(
      id: id,
      en: id,
      significado: LocalizedString(gl: '$id gl', es: '$id es'),
      debuxo: (_) => const SizedBox(width: 40, height: 40),
    );

final _opcions = [_op('apple'), _op('ball'), _op('cat')];

void main() {
  final acertados = <String>[];
  var repeticions = 0;
  late MockOfflineAudioService voz;

  setUp(() {
    acertados.clear();
    repeticions = 0;
    voz = MockOfflineAudioService();
  });

  Widget app(Widget child, {bool reducido = false, double escala = 1}) =>
      MaterialApp(
        theme: AppTheme.temaFamilias,
        home: Builder(
          builder: (context) => MediaQuery(
            data: MediaQuery.of(context).copyWith(
              disableAnimations: reducido,
              textScaler: TextScaler.linear(escala),
            ),
            child: Scaffold(body: SingleChildScrollView(child: child)),
          ),
        ),
      );

  Widget peza({
    String id = 'p1',
    AppLanguage lang = AppLanguage.es,
    bool conPalabra = false,
    bool conVoz = true,
  }) =>
      TocaECelebra(
        preguntaId: id,
        opciones: _opcions,
        respuesta: 'ball',
        language: lang,
        audioService: conVoz ? voz : null,
        onAcerto: (o) => acertados.add(o.id),
        onRepetir: () => repeticions++,
        prefixoClave: 't',
        conPalabra: conPalabra,
      );

  Future<void> cargar(WidgetTester tester) => tester.runAsync(() async {
        await AnimosLua.cargar();
      });

  Future<void> montar(WidgetTester tester, Widget w) async {
    await cargar(tester);
    await tester.pumpWidget(w);
    await tester.pumpAndSettle();
  }

  Future<void> tocar(WidgetTester tester, String id) async {
    await tester.ensureVisible(find.byKey(Key('t_$id')));
    await tester.tap(find.byKey(Key('t_$id')));
    await tester.pumpAndSettle();
  }

  String texto(WidgetTester tester, String clave) =>
      tester.widget<Text>(find.byKey(Key('t_$clave'))).data!;

  Color borde(WidgetTester tester, String id) {
    final c = tester.widget<Container>(find
        .descendant(
            of: find.byKey(Key('t_$id')), matching: find.byType(Container))
        .first);
    return ((c.decoration! as BoxDecoration).border! as Border).top.color;
  }

  CaraLua cara(WidgetTester tester) =>
      tester.widget<LuaValeria>(find.byType(LuaValeria)).cara;

  testWidgets('acierto a la primera: celebra, suena y avisa una sola vez',
      (tester) async {
    await montar(tester, app(peza()));
    await tocar(tester, 'ball');
    expect(find.byKey(const Key('t_acerto')), findsOneWidget);
    expect(borde(tester, 'ball'), AppTheme.successInk);
    expect(cara(tester), CaraLua.love);
    expect(voz.currentAssetPath,
        voiceAssetPath(VoiceStyle.slow, 'ball', AppLanguage.en));
    await tocar(tester, 'ball');
    expect(acertados, ['ball']);
    expect(voz.callLog.where((c) => c.startsWith('playAsset:')).length, 2);
    expect(voz.callLog, contains('stop'));
  });

  testWidgets('sin servicio de voz celebra igual', (tester) async {
    await montar(tester, app(peza(conVoz: false)));
    await tocar(tester, 'ball');
    expect(acertados, ['ball']);
    expect(find.byKey(const Key('t_acerto')), findsOneWidget);
  });

  testWidgets('no acertar anima, no revela y ayuda a la segunda',
      (tester) async {
    await montar(tester, app(peza()));
    await tocar(tester, 'apple');
    expect(acertados, isEmpty);
    expect(find.byKey(const Key('t_animo')), findsOneWidget);
    expect(find.byKey(const Key('t_axuda')), findsNothing);
    expect(find.byType(Latido), findsNothing);
    expect(cara(tester), CaraLua.neutral);
    for (final o in _opcions) {
      expect(borde(tester, o.id), AppTheme.border);
    }
    expect(find.byType(Icon), findsOneWidget); // solo el altavoz
    for (final t in tester.widgetList<Text>(find.byType(Text))) {
      expect(
          t.style?.color,
          isNot(anyOf(
              Colors.red, Colors.orange, AppTheme.error, AppTheme.errorInk)));
    }
    await tocar(tester, 'repetir');
    expect(repeticions, 1);

    await tocar(tester, 'cat');
    expect(find.byKey(const Key('t_axuda')), findsOneWidget);
    expect(find.byType(Latido), findsOneWidget);
    expect(borde(tester, 'ball'), isNot(AppTheme.successInk));
    expect(acertados, isEmpty);
  });

  testWidgets('acertar después de probar celebra igual que a la primera',
      (tester) async {
    await montar(tester, app(peza()));
    await tocar(tester, 'ball');
    final primeira = texto(tester, 'acerto');

    await tester.pumpWidget(const SizedBox());
    await montar(tester, app(peza()));
    await tocar(tester, 'apple');
    await tocar(tester, 'cat');
    await tocar(tester, 'ball');
    expect(texto(tester, 'acerto'), primeira);
    expect(borde(tester, 'ball'), AppTheme.successInk);
    expect(cara(tester), CaraLua.love);
    for (final k in ['t_animo', 't_axuda', 't_repetir']) {
      expect(find.byKey(Key(k)), findsNothing);
    }
    expect(find.byType(Latido), findsNothing);
  });

  testWidgets('otra pregunta empieza de nuevo', (tester) async {
    await montar(tester, app(peza()));
    await tocar(tester, 'ball');
    await tester.pumpWidget(app(peza(id: 'p2')));
    await tester.pumpAndSettle();
    expect(find.byKey(const Key('t_acerto')), findsNothing);
    expect(borde(tester, 'ball'), AppTheme.border);
    await tocar(tester, 'ball');
    expect(acertados, ['ball', 'ball']);
  });

  testWidgets('movimiento reducido: ni confeti ni latido, halo fijo',
      (tester) async {
    luaQuieta = false;
    addTearDown(() => luaQuieta = true);
    await cargar(tester);
    await tester.pumpWidget(app(peza(), reducido: true));
    // LuaValeria tiene su propio reloj: aquí se avanza a mano.
    Future<void> toque(String id) async {
      await tester.tap(find.byKey(Key('t_$id')));
      await tester.pump(const Duration(milliseconds: 100));
    }

    await toque('apple');
    await toque('cat');
    expect(find.byType(Latido), findsOneWidget);
    expect(
        find.descendant(
            of: find.byType(Latido), matching: find.byType(ScaleTransition)),
        findsNothing);
    expect(borde(tester, 'ball'), AppTheme.petroleo);
    await toque('ball');
    expect(find.byType(Confeti), findsNothing);
    expect(borde(tester, 'ball'), AppTheme.successInk);
    await tester.pumpWidget(const SizedBox());
  });

  testWidgets('con movimiento: latido, confeti y celebración que termina',
      (tester) async {
    luaQuieta = false;
    addTearDown(() => luaQuieta = true);
    await cargar(tester);
    await tester.pumpWidget(app(peza()));
    Future<void> toque(String id) async {
      await tester.tap(find.byKey(Key('t_$id')));
      await tester.pump(const Duration(milliseconds: 300));
    }

    await toque('apple');
    await toque('apple');
    expect(
        find.descendant(
            of: find.byType(Latido), matching: find.byType(ScaleTransition)),
        findsOneWidget);
    await toque('ball');
    expect(find.byType(Confeti), findsOneWidget);
    expect(find.byType(Latido), findsNothing);
    await tester.pump(const Duration(seconds: 3));
    expect(tester.takeException(), isNull);
    await tester.pumpWidget(const SizedBox());
  });

  testWidgets('gl y es: textos y botón en su lengua', (tester) async {
    final lidos = <String>{};
    for (final (lang, boton) in [
      (AppLanguage.gl, 'Escoitar outra vez'),
      (AppLanguage.es, 'Escuchar otra vez'),
    ]) {
      await tester.pumpWidget(const SizedBox());
      await montar(tester, app(peza(lang: lang)));
      await tocar(tester, 'apple');
      expect(find.text(boton), findsOneWidget);
      lidos.add(texto(tester, 'animo'));
    }
    expect(lidos.length, 2);
  });

  testWidgets('320 dp y texto 2.0: una fila, áreas de 48 y sin desbordar',
      (tester) async {
    tester.view.physicalSize = const Size(320, 640);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    for (final lang in AppLanguage.deInterfaz) {
      await tester.pumpWidget(const SizedBox());
      await montar(tester, app(peza(lang: lang, conPalabra: true), escala: 2));
      await tocar(tester, 'apple');
      await tocar(tester, 'cat');
      final ys = <double>{};
      for (final o in _opcions) {
        final s = tester.getSize(find.byKey(Key('t_${o.id}')));
        expect(s.width, greaterThanOrEqualTo(48));
        expect(s.height, greaterThanOrEqualTo(48));
        ys.add(tester.getTopLeft(find.byKey(Key('t_${o.id}'))).dy);
      }
      expect(ys.length, 1);
      await tocar(tester, 'ball');
      expect(tester.takeException(), isNull);

      await tester.pumpWidget(app(
          FelicitacionAcertos(
              acertos: _opcions,
              language: lang,
              steam: 'Ciencia: a auga',
              nome: 'Uxía'),
          escala: 2));
      await tester.pumpAndSettle();
      expect(tester.takeException(), isNull);
    }
  });

  testWidgets('una imagen sola no pasa de 176 y se toca igual', (tester) async {
    await montar(
        tester,
        app(TocaECelebra(
          preguntaId: 'sola',
          audioService: voz,
          opciones: [_opcions.first],
          language: AppLanguage.es,
          onAcerto: (o) => acertados.add(o.id),
          prefixoClave: 't',
        )));
    final imaxe = find.byKey(const Key('t_apple'));
    expect(tester.getSize(imaxe).height, lessThanOrEqualTo(176));
    await tester.tap(imaxe);
    await tester.pump();
    expect(acertados, ['apple']);
    await tester.pumpWidget(const SizedBox());
  });

  testWidgets('el final enseña lo encontrado sin repetir y sin números',
      (tester) async {
    await cargar(tester);
    for (final lang in AppLanguage.deInterfaz) {
      for (final acertos in [
        [_opcions[1], _opcions[0], _opcions[1]],
        <OpcionToca>[],
      ]) {
        await tester.pumpWidget(const SizedBox());
        await tester.pumpWidget(app(FelicitacionAcertos(
            acertos: acertos, language: lang, steam: 'Ciencia')));
        await tester.runAsync(
            () => Future<void>.delayed(const Duration(milliseconds: 60)));
        await tester.pumpAndSettle();
        expect(find.byType(CelebracionXuntos), findsOneWidget);
        expect(find.byKey(const Key('celebracion_xesto')), findsOneWidget);
        expect(find.textContaining('Ciencia'), findsOneWidget);
        final laminas = find.byKey(const Key('acertos_laminas'));
        if (acertos.isEmpty) {
          expect(laminas, findsNothing);
        } else {
          expect(tester.widget<Wrap>(laminas).children.length, 2);
        }
        for (final t in tester.widgetList<Text>(find.byType(Text))) {
          expect(t.data, isNot(matches(r'\d')));
          expect(t.data, isNotEmpty);
        }
      }
    }
  });

  test('animos.json: gallego y castellano, suficientes y sin castigo', () {
    final j = jsonDecode(File(AnimosLua.asset).readAsStringSync()) as Map;
    const minimos = {
      'acerto': 6,
      'animo': 6,
      'axuda': 3,
      'final': 5,
      'final_sen_acertos': 3,
    };
    final castigo = RegExp(
        r'(?<!\p{L})(fallo\p{L}*|fallaches|fallaste\p{L}*|error\p{L}*|erro|erros|'
        r'mal|incorrect\p{L}*|perder|perdiches|perdiste|peor)(?!\p{L})',
        caseSensitive: false,
        unicode: true);
    for (final e in minimos.entries) {
      final l = j[e.key] as List;
      expect(l.length, greaterThanOrEqualTo(e.value), reason: e.key);
      for (final x in l) {
        for (final lang in ['gl', 'es']) {
          final t = (x as Map)[lang] as String;
          expect(t.trim(), isNotEmpty);
          expect(castigo.hasMatch(t), isFalse, reason: t);
          expect(t, isNot(matches(r'\d')));
        }
      }
    }
  });
}
