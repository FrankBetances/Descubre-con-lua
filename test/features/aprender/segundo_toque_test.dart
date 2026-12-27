import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/actividad_model.dart';
import 'package:descubre_con_lua/data/models/xogo_model.dart';
import 'package:descubre_con_lua/features/aprender/xogos/vista_xogo.dart';

/// O-20261227-5: en «Aprender jugando», el segundo toque en cualquier dibujo o
/// en la frase dice lo que significa, en la lengua de la app. Con los pasos de
/// verdad: el primero de cada tipo de juego.
void main() {
  final pasos = <TipoXogo, PasoXogo>{};
  setUpAll(() {
    // En orden fijo: cada máquina lista los ficheros a su manera, y el paso
    // elegido cambiaba de una a otra.
    final ficheros = Directory('assets/content/actividades')
        .listSync()
        .whereType<File>()
        .where((f) => f.path.contains('actividades_'))
        .toList()
      ..sort((a, b) => a.path.compareTo(b.path));
    for (final f in ficheros) {
      final c = CatalogoActividades.fromJson(
          jsonDecode(f.readAsStringSync()) as Map<String, dynamic>);
      for (final a in c.actividades) {
        for (final x in a.xogo) {
          if (x.laminas.isEmpty) continue;
          // Mejor uno con varios dibujos: también se prueba cambiar de uno a otro.
          final xa = pasos[x.tipo];
          if (xa == null || (xa.laminas.length < 2 && x.laminas.length > 1)) {
            pasos[x.tipo] = x;
          }
        }
      }
    }
  });

  Finder chave(String k) => find.byKey(Key(k));
  late MockOfflineAudioService audio;

  Future<void> montar(WidgetTester t, TipoXogo tipo, AppLanguage lang) async {
    t.view.physicalSize = const Size(412, 1100);
    t.view.devicePixelRatio = 1;
    addTearDown(t.view.reset);
    audio = MockOfflineAudioService();
    await t.runAsync(FigurasXogo.cargar);
    await t.pumpWidget(const SizedBox());
    await t.pumpWidget(MaterialApp(
      theme: AppTheme.temaFamilias,
      home: MediaQuery(
        data: const MediaQueryData(
            size: Size(412, 1100), disableAnimations: true),
        child: Scaffold(
          body: ListView(padding: const EdgeInsets.all(20), children: [
            VistaXogo(
              titulo: const Text('Xoga'),
              altoFolla: 760,
              xogo: pasos[tipo]!,
              id: 'proba',
              lang: lang,
              audioService: audio,
              onAcerto: (_) {},
            ),
          ]),
        ),
      ),
    ));
    await t
        .runAsync(() => Future<void>.delayed(const Duration(milliseconds: 60)));
    await t.pumpAndSettle();
  }

  Future<void> tocarEn(WidgetTester t, Offset p) async {
    await t.tapAt(p);
    // La primera vez se lee de disco qué grabaciones hay.
    await t
        .runAsync(() => Future<void>.delayed(const Duration(milliseconds: 60)));
    await t.pumpAndSettle();
    expect(t.takeException(), isNull);
  }

  /// Lo último que ha sonado es [s] en [lang], y está escrito.
  void dito(LocalizedString s, AppLanguage lang, {String? por}) {
    final ruta = voiceAssetPath(VoiceStyle.tutor, s.resolve(lang), lang);
    expect(audio.currentAssetPath?.split('/').last, ruta.split('/').last,
        reason: '$por: ${s.resolve(lang)}');
  }

  Future<void> dousToques(WidgetTester t, String k, LaminaXogo l,
      AppLanguage lang, String por) async {
    final onde = t.getCenter(chave(k));
    await tocarEn(t, onde);
    expect(chave('xogo_significado'), findsNothing, reason: por);
    await tocarEn(t, onde);
    dito(l.significado, lang, por: por);
    expect(t.widget<Text>(chave('xogo_significado')).data,
        '${l.en}: ${l.significado.resolve(lang)}',
        reason: por);
  }

  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    testWidgets('dos toques en un dibujo: el significado (${lang.name})',
        (t) async {
      for (final (tipo, k) in [
        (TipoXogo.mira, 'xogo_toca_0'),
        (TipoXogo.toca, 'xogo_toca_0'),
        (TipoXogo.toca, 'xogo_toca_1'),
        (TipoXogo.fai, 'xogo_toca_0'),
        (TipoXogo.conta, 'xogo_conta_0'),
        (TipoXogo.ordena, 'xogo_ordena_0'),
        (TipoXogo.ordena, 'xogo_ordena_1'),
        (TipoXogo.parella, 'xogo_parella_0'),
        (TipoXogo.clasifica, 'xogo_cousa_0'),
        (TipoXogo.destapa, 'xogo_destapa_0'),
      ]) {
        await montar(t, tipo, lang);
        final i = int.parse(k.split('_').last);
        await dousToques(t, k, pasos[tipo]!.laminas[i], lang, '$tipo $k');
      }
    });

    testWidgets(
        'la frase: un toque en inglés, dos el significado '
        '(${lang.name})', (t) async {
      for (final tipo in TipoXogo.values) {
        await montar(t, tipo, lang);
        await t.ensureVisible(chave('xogo_frase_voz'));
        final onde = t.getCenter(chave('xogo_frase_voz'));
        await t.tapAt(onde);
        await t.pump(const Duration(milliseconds: 80));
        await tocarEn(t, onde);
        dito(pasos[tipo]!.frase, lang, por: '$tipo');
        await t.pump(const Duration(seconds: 3));
        await t.pumpAndSettle();
      }
    });
  }

  testWidgets('el tercero vuelve al inglés, y cambiar de dibujo también',
      (t) async {
    await montar(t, TipoXogo.destapa, AppLanguage.gl);
    final l = pasos[TipoXogo.destapa]!.laminas;
    await dousToques(t, 'xogo_destapa_0', l[0], AppLanguage.gl, 'destapa');
    await tocarEn(t, t.getCenter(chave('xogo_destapa_0')));
    expect(audio.currentAssetPath, contains('/en_'));
    expect(chave('xogo_significado'), findsNothing);
    await dousToques(t, 'xogo_destapa_1', l[1], AppLanguage.gl, 'destapa');
  });

  testWidgets('ordenar: el dibujo ya subió y el segundo toque cae en su hueco',
      (t) async {
    await montar(t, TipoXogo.ordena, AppLanguage.gl);
    final l = pasos[TipoXogo.ordena]!.laminas.first;
    await tocarEn(t, t.getCenter(chave('xogo_ordena_0')));
    expect(chave('xogo_posta_0'), findsOneWidget);
    final oco = chave('xogo_oco_0');
    await t.tap(oco);
    await t.pumpAndSettle();
    dito(l.significado, AppLanguage.gl);
    expect(chave('xogo_significado'), findsOneWidget);
    // Y el que ya está en su sitio también se toca.
    await tocarEn(t, t.getCenter(chave('xogo_posta_0')));
    expect(audio.currentAssetPath, contains('/en_'));
  });

  testWidgets('los toques de más no estropean el juego', (t) async {
    await montar(t, TipoXogo.clasifica, AppLanguage.es);
    final x = pasos[TipoXogo.clasifica]!;
    for (final (i, c) in x.cesto.indexed) {
      final onde = t.getCenter(chave('xogo_cesto_$c'));
      await t.tapAt(onde);
      await t.pump(const Duration(milliseconds: 90));
      await tocarEn(t, onde);
      dito(x.cestos[c].significado, AppLanguage.es, por: 'cesto $c');
      expect(chave('xogo_dentro_$i'), findsOneWidget);
      expect(chave('xogo_dentro_${i + 1}'), findsNothing);
      await t.pump(const Duration(milliseconds: 500));
      await t.pumpAndSettle();
    }
    // La celebración vuelve en cuanto se toca otra cosa.
    await tocarEn(t, t.getCenter(chave('xogo_cesto_0')));
    await tocarEn(t, t.getCenter(chave('xogo_cesto_1')));
    expect(chave('xogo_acerto'), findsOneWidget);
  });

  testWidgets('los de dibujar: acabados, un toque dice el significado',
      (t) async {
    for (final tipo in [TipoXogo.rasca, TipoXogo.pinta]) {
      await montar(t, tipo, AppLanguage.gl);
      final r = t.getRect(chave('xogo_lenzo'));
      final l = r.shortestSide;
      final o = r.center - Offset(l / 2, l / 2);
      for (var y = 10.0; y < 100; y += 20) {
        final g = await t.startGesture(o + Offset(30, y) * (l / 100));
        for (var x = 4.0; x < 97; x += 8) {
          await g.moveTo(o + Offset(x, y) * (l / 100));
        }
        await g.up();
      }
      await t.pumpAndSettle();
      expect(chave('xogo_acerto'), findsOneWidget);
      expect(audio.currentAssetPath, contains('/en_'), reason: '$tipo');
      await tocarEn(t, o + const Offset(10, 10) * (l / 100));
      dito(pasos[tipo]!.laminas.first.significado, AppLanguage.gl,
          por: '$tipo');
      expect(chave('xogo_significado'), findsOneWidget);
    }
  });

  testWidgets('unir y trazar: acabados, un toque dice el significado',
      (t) async {
    for (final tipo in [TipoXogo.une, TipoXogo.traza]) {
      await montar(t, tipo, AppLanguage.es);
      final x = pasos[tipo]!;
      final r = t.getRect(chave('xogo_lenzo'));
      final l = r.shortestSide;
      final o = r.center - Offset(l / 2, l / 2);
      final figuras = FigurasXogo.lidas!;
      final une = figuras.unir[x.figura];
      final trazos = tipo == TipoXogo.traza
          ? figuras.trazos[x.figura]!
          : [
              [...une!.puntos, if (une.pecha) une.puntos.first]
            ];
      for (final trazo in trazos) {
        final g = await t.startGesture(o + trazo.first * (l / 100));
        for (final p in trazo.skip(1)) {
          await g.moveTo(o + p * (l / 100));
        }
        await g.up();
      }
      await t.pumpAndSettle();
      expect(chave('xogo_acerto'), findsOneWidget);
      expect(audio.currentAssetPath, contains('/en_'), reason: '$tipo');
      await tocarEn(t, o + const Offset(50, 50) * (l / 100));
      final dita =
          x.laminas[tipo == TipoXogo.traza && x.laminas.length > 1 ? 1 : 0];
      dito(dita.significado, AppLanguage.es, por: '$tipo');
      expect(chave('xogo_significado'), findsOneWidget);
    }
  });
}
