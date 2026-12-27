import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/actividad_model.dart';
import 'package:descubre_con_lua/data/models/xogo_model.dart';
import 'package:descubre_con_lua/features/aprender/views/actividade_screen.dart';
import 'package:descubre_con_lua/features/aprender/views/xogar_actividade.dart';
import 'package:descubre_con_lua/features/aprender/xogos/vista_xogo.dart';

/// O-20261227-1: cada juego de «Aprender xogando» se juega de verdad, con el
/// dedo, y acaba en su celebración.
Map<String, dynamic> lam(String clave, String en) =>
    {'clave': clave, 'en': en, 'gl': '$en gl', 'es': '$en es'};

PasoXogo paso(String tipo, List<String> l,
        [Map<String, dynamic> mais = const {}]) =>
    PasoXogo.fromJson({
      'tipo': tipo,
      'frase': {'gl': 'Frase gl', 'es': 'Frase es', 'en': 'Short sentence'},
      'laminas': [for (final x in l) lam(x, x)],
      ...mais,
    });

void main() {
  late FigurasXogo figuras;
  setUpAll(() {
    figuras = FigurasXogo.deTexto(File(FigurasXogo.asset).readAsStringSync());
  });

  Finder chave(String k) => find.byKey(Key(k));

  Future<List<String>> montar(WidgetTester t, PasoXogo x,
      {Size ecra = const Size(360, 740), double letra = 1}) async {
    t.view.physicalSize = ecra;
    t.view.devicePixelRatio = 1;
    t.platformDispatcher.textScaleFactorTestValue = letra;
    addTearDown(t.view.reset);
    addTearDown(t.platformDispatcher.clearTextScaleFactorTestValue);
    final acertos = <String>[];
    await t.runAsync(FigurasXogo.cargar);
    await t.pumpWidget(MaterialApp(
      theme: AppTheme.temaFamilias,
      home: MediaQuery(
        data: MediaQueryData(
            size: ecra,
            disableAnimations: true,
            textScaler: TextScaler.linear(letra)),
        child: Scaffold(
          body: ListView(
            padding: const EdgeInsets.all(40),
            children: [
              VistaXogo(
                titulo: const Text('Xoga'),
                altoFolla: 640,
                xogo: x,
                id: 'proba',
                lang: AppLanguage.es,
                audioService: MockOfflineAudioService(),
                onAcerto: (o) => acertos.add(o.en),
              ),
            ],
          ),
        ),
      ),
    ));
    await t
        .runAsync(() => Future<void>.delayed(const Duration(milliseconds: 80)));
    await t.pumpAndSettle();
    expect(t.takeException(), isNull);
    return acertos;
  }

  Future<void> tocar(WidgetTester t, String k) async {
    await t.ensureVisible(chave(k));
    await t.tap(chave(k));
    await t.pumpAndSettle();
    expect(t.takeException(), isNull);
  }

  void feito({bool si = true}) =>
      expect(chave('xogo_acerto'), si ? findsOneWidget : findsNothing);

  testWidgets('toca: la que no es anima, la buena celebra', (t) async {
    final a = await montar(
        t, paso('toca', ['pal_moon', 'folla', 'pal_big'], {'resposta': 1}));
    await tocar(t, 'xogo_toca_0');
    expect(chave('xogo_animo'), findsOneWidget);
    expect(a, isEmpty);
    await tocar(t, 'xogo_toca_1');
    expect(chave('xogo_acerto'), findsOneWidget);
    expect(a, ['folla']);
  });

  testWidgets('conta: cada toque suma uno', (t) async {
    final a = await montar(t, paso('conta', ['folla'], {'numero': 3}));
    await tocar(t, 'xogo_conta_2');
    await tocar(t, 'xogo_conta_2');
    expect(t.widget<Text>(chave('xogo_conta_total')).data, '1');
    await tocar(t, 'xogo_conta_0');
    feito(si: false);
    await tocar(t, 'xogo_conta_1');
    expect(t.widget<Text>(chave('xogo_conta_total')).data, '3');
    feito();
    expect(a, ['folla']);
  });

  testWidgets('ordena: primero, después y al final', (t) async {
    await montar(t, paso('ordena', ['folla', 'pal_moon', 'pal_big']));
    await tocar(t, 'xogo_ordena_1');
    expect(chave('xogo_animo'), findsOneWidget);
    for (final i in [0, 1, 2]) {
      await tocar(t, 'xogo_ordena_$i');
      expect(chave('xogo_posta_$i'), findsOneWidget);
    }
    feito();
  });

  testWidgets('parella: cada una con la suya', (t) async {
    await montar(
        t, paso('parella', ['folla', 'pal_moon', 'pal_big', 'pal_red_tomato']));
    await tocar(t, 'xogo_parella_0');
    await tocar(t, 'xogo_parella_3');
    expect(chave('xogo_animo'), findsOneWidget);
    await tocar(t, 'xogo_parella_1');
    feito(si: false);
    await tocar(t, 'xogo_parella_3');
    await tocar(t, 'xogo_parella_2');
    feito();
  });

  testWidgets('clasifica: arrastrando y tocando el cesto', (t) async {
    await montar(
        t,
        paso('clasifica', [
          'folla',
          'pal_moon',
          'pal_big'
        ], {
          'cestos': [lam('pal_a_big_stone', 'A'), lam('pal_red_tomato', 'B')],
          'cesto': [0, 1, 0],
        }));
    await tocar(t, 'xogo_cesto_1');
    expect(chave('xogo_animo'), findsOneWidget);
    await t.drag(
        chave('xogo_cousa_0'),
        t.getCenter(chave('xogo_cesto_0')) -
            t.getCenter(chave('xogo_cousa_0')));
    await t.pumpAndSettle();
    expect(chave('xogo_dentro_0'), findsOneWidget);
    await tocar(t, 'xogo_cesto_1');
    await tocar(t, 'xogo_cesto_0');
    feito();
  });

  testWidgets('destapa: aparece lo escondido', (t) async {
    await montar(t, paso('destapa', ['folla', 'pal_moon']));
    await tocar(t, 'xogo_destapa_0');
    expect(find.byType(TarxetaXogo), findsOneWidget);
    feito(si: false);
    await tocar(t, 'xogo_destapa_1');
    feito();
  });

  Offset en(WidgetTester t, Offset p) {
    final r = t.getRect(chave('xogo_lenzo'));
    final lado = r.shortestSide;
    final o = r.center - Offset(lado / 2, lado / 2);
    return o + p * (lado / 100);
  }

  testWidgets(
      'traza: todas las letras y caminos se acaban con el dedo, y la '
      'pantalla no se mueve', (t) async {
    for (final e in figuras.trazos.entries) {
      await montar(t, paso('traza', [], {'figura': e.key}));
      final antes = t.getTopLeft(chave('xogo_lenzo'));
      for (final trazo in e.value) {
        feito(si: false);
        final g = await t.startGesture(en(t, trazo.first));
        for (final p in trazo.skip(1)) {
          await g.moveTo(en(t, p));
        }
        await g.up();
        await t.pumpAndSettle();
      }
      expect(chave('xogo_acerto'), findsOneWidget, reason: e.key);
      expect(t.getTopLeft(chave('xogo_lenzo')), antes, reason: e.key);
      await t.pumpWidget(const SizedBox());
    }
  });

  testWidgets('traza: lo cerrado se hace hacia el lado que se quiera',
      (t) async {
    for (final e in figuras.trazos.entries) {
      if ((e.value.first.first - e.value.first.last).distance > 8) continue;
      await montar(t, paso('traza', [], {'figura': e.key}));
      for (final (i, trazo) in e.value.indexed) {
        final ruta = i == 0 ? trazo.reversed.toList() : trazo;
        feito(si: false);
        final g = await t.startGesture(en(t, ruta.first));
        for (final p in ruta.skip(1)) {
          await g.moveTo(en(t, p));
        }
        await g.up();
        await t.pumpAndSettle();
      }
      expect(chave('xogo_acerto'), findsOneWidget, reason: e.key);
      await t.pumpWidget(const SizedBox());
    }
  });

  testWidgets('traza: saltar al final no vale', (t) async {
    await montar(t, paso('traza', [], {'figura': 'recta'}));
    await t.tapAt(en(t, figuras.trazos['recta']!.first.last));
    await t.pumpAndSettle();
    feito(si: false);
  });

  testWidgets('une: todas las figuras, estrella a estrella', (t) async {
    for (final e in figuras.unir.entries) {
      await montar(t, paso('une', ['folla'], {'figura': e.key}));
      for (final p in [
        ...e.value.puntos,
        if (e.value.pecha) e.value.puntos.first,
      ]) {
        feito(si: false);
        await t.tapAt(en(t, p));
        await t.pumpAndSettle();
      }
      expect(chave('xogo_acerto'), findsOneWidget, reason: e.key);
      await t.pumpWidget(const SizedBox());
    }
  });

  testWidgets('pinta y rasca: con el dedo', (t) async {
    Future<void> frota(double paso) async {
      for (var y = 5.0; y < 100; y += paso) {
        final g = await t.startGesture(en(t, Offset(4, y)));
        for (var x = 4.0; x < 97; x += 8) {
          await g.moveTo(en(t, Offset(x, y)));
        }
        await g.up();
        await t.pumpAndSettle();
      }
    }

    await montar(t, paso('pinta', ['folla']));
    await tocar(t, 'xogo_cor_2');
    feito(si: false);
    await frota(50);
    feito();
    await tocar(t, 'xogo_outra_folla');
    await tocar(t, 'xogo_cor_1');
    await frota(50);
    feito();
    await t.pumpWidget(const SizedBox());
    await montar(t, paso('rasca', ['folla']));
    feito(si: false);
    await frota(20);
    feito();
  });

  testWidgets('con letra grande y móvil pequeño, nada se sale', (t) async {
    for (final x in [
      paso('toca', ['folla', 'pal_moon', 'pal_big', 'pal_a_big_stone'],
          {'resposta': 0}),
      paso('conta', ['folla'], {'numero': 12}),
      paso('ordena', ['folla', 'pal_moon', 'pal_big', 'pal_a_big_stone']),
      paso('parella', [
        'folla', 'pal_moon', 'pal_big', //
        'pal_a_big_stone', 'pal_red_tomato', 'pal_star',
      ]),
      paso('clasifica', [
        'folla',
        'pal_moon',
        'pal_big'
      ], {
        'cestos': [lam('pal_a_big_stone', 'A long one'), lam('pal_star', 'B')],
        'cesto': [0, 1, 0],
      }),
      paso('destapa', ['folla', 'pal_moon', 'pal_big', 'pal_a_big_stone']),
      paso('pinta', ['folla']),
      paso('une', ['folla'], {'figura': 'casa'}),
      paso('fai', ['folla']),
    ]) {
      await montar(t, x, ecra: const Size(320, 568), letra: 1.6);
      await t.pumpWidget(const SizedBox());
    }
  });

  testWidgets(
      'la actividad entera: se juega, y lo de la persona adulta está a '
      'un toque', (t) async {
    t.view.physicalSize = const Size(412, 915);
    t.view.devicePixelRatio = 1;
    addTearDown(t.view.reset);
    final j = jsonDecode(
        File(CatalogoActividades.ruta('curso_2_3')).readAsStringSync());
    final a = CatalogoActividades.fromJson(j as Map<String, dynamic>)
        .actividades
        .firstWhere((a) => a.xogo.isNotEmpty);
    await t.runAsync(FigurasXogo.cargar);
    await t.pumpWidget(MaterialApp(
      home: MediaQuery(
        data:
            const MediaQueryData(size: Size(412, 915), disableAnimations: true),
        child: Builder(
          builder: (c) => TextButton(
            onPressed: () => abrirActividade(c,
                titulo: a.titulo.gl.isEmpty
                    ? throw StateError('sin título')
                    : a.xogo.first.frase,
                actividade: a,
                language: AppLanguage.gl),
            child: const Text('abrir'),
          ),
        ),
      ),
    ));
    await t.tap(find.text('abrir'));
    await t.pumpAndSettle();
    for (final x in a.xogo) {
      expect(chave('xogo_${x.tipo.name}'), findsOneWidget);
      expect(find.text(x.frase.gl), findsOneWidget);
      if (x.tipo == TipoXogo.fai) {
        await tocar(t, 'xogo_na_casa');
        expect(find.byType(ActividadeScreen), findsOneWidget);
        expect(chave('actividade_${a.id}'), findsOneWidget);
        await t.tap(chave('boton_atras').last);
        await t.pumpAndSettle();
      }
      await tocar(t, 'leccion_continuar');
    }
    expect(chave('leccion_fin'), findsOneWidget);
    // El camino de los días y la racha no se tocan desde aquí.
    expect(chave('leccion_fin_xp'), findsNothing);
    await tocar(t, 'leccion_adulto');
    expect(find.byType(ActividadeScreen), findsOneWidget);
    await t.tap(chave('boton_atras').last);
    await t.pumpAndSettle();
    await tocar(t, 'leccion_continuar');
    expect(find.text('abrir'), findsOneWidget);
  });
}
