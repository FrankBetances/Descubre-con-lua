import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/audio/widgets/boton_escuchar.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/localization/significados.dart';

/// F7: todo botón en inglés dice su significado con dos toques. Si la pantalla
/// no se lo pasa, sale del diccionario de significados.
void main() {
  final dic = Significados.fromRaw(
      File('assets/content/significados/significados.json').readAsStringSync());

  test('ninguna frase inglesa del corpus de voz se queda sin significado', () {
    final corpus = (jsonDecode(File('voice-corpus.json').readAsStringSync())
        as Map)['corpus'] as List;
    final conSignificado = <String>{
      for (final e in corpus)
        if ((e['source'] as String).endsWith('/significado'))
          (e['source'] as String).replaceFirst(RegExp(r'/significado$'), ''),
    };
    final tprConTraduccion = <String>{};
    final tprDir = Directory('assets/content/tpr');
    for (final entity in tprDir.listSync(recursive: true)) {
      if (entity is! File || !entity.path.endsWith('.json')) continue;
      if (entity.path.endsWith('modelo.json')) continue;
      final data =
          jsonDecode(entity.readAsStringSync()) as Map<String, dynamic>;
      final semanas = data['semanas'] as List<dynamic>? ?? const [];
      for (final s in semanas) {
        final palabras =
            (s as Map<String, dynamic>)['palabras'] as List<dynamic>? ??
                const [];
        for (final p in palabras) {
          final m = p as Map<String, dynamic>;
          final en = (m['en'] as String? ?? '').trim();
          final gl = (m['gl'] as String? ?? '').trim();
          final es = (m['es'] as String? ?? '').trim();
          if (en.isNotEmpty && gl.isNotEmpty && es.isNotEmpty) {
            tprConTraduccion.add(en);
          }
        }
      }
    }
    // Aprender jugando: el inglés de una actividad significa lo que dice su
    // mismo guion en gallego y en castellano, y los dos van al corpus.
    final deActividad = {
      for (final l in ['gl', 'es'])
        l: {
          for (final e in corpus)
            if (e['lang'] == l &&
                (e['source'] as String).startsWith('actividades/'))
              e['source'] as String,
        },
    };
    // O-20261227-1: la frase y la palabra inglesa de un juego llevan al lado, en su mismo
    // paso, la gallega y la castellana, y la pantalla se las pasa al botón.
    // Al contar, la palabra inglesa suena con su cifra a la vista.
    final deXogo = <String>{
      ...'one two three four five six seven eight nine ten eleven twelve'
          .split(' '),
    };
    for (final f in Directory('assets/content/actividades')
        .listSync()
        .whereType<File>()
        .where((f) => f.path.endsWith('.json'))) {
      final acts =
          (jsonDecode(f.readAsStringSync()) as Map)['actividades'] as List;
      for (final a in acts) {
        for (final p in (a as Map)['xogo'] as List) {
          for (final t in [
            (p as Map)['frase'] as Map,
            for (final k in ['laminas', 'cestos'])
              ...((p[k] as List?) ?? const []).cast<Map>(),
          ]) {
            if (['gl', 'es'].every((l) => '${t[l] ?? ''}'.trim() != '')) {
              deXogo.add('${t['en']}');
            }
          }
        }
      }
    }
    final sinNada = <String>{
      for (final e in corpus)
        if (e['lang'] == 'en' &&
            !conSignificado.contains(e['source']) &&
            !(e['source'] as String).startsWith('corpus') &&
            !(e['source'] as String).startsWith('curriculo') &&
            !(e['source'] as String).startsWith('biblioteca') &&
            !(deActividad['gl']!.contains(e['source']) &&
                deActividad['es']!.contains(e['source'])) &&
            !((e['source'] as String).startsWith('tpr.') &&
                tprConTraduccion.contains(e['text'])) &&
            !((e['source'] as String).contains('/xogo/') &&
                deXogo.contains(e['text'])) &&
            !dic.containsKey(e['text']))
          e['text'] as String,
    };
    expect(sinNada, isEmpty);
  });

  test('cada significado trae gallego y castellano', () {
    for (final e in dic.entries) {
      expect(e.value.gl.trim(), isNotEmpty, reason: e.key);
      expect(e.value.es.trim(), isNotEmpty, reason: e.key);
    }
  });

  for (final lang in AppLanguage.deInterfaz) {
    testWidgets(
        'dos toques sin significado propio: el del diccionario, ${lang.code}',
        (tester) async {
      Significados.sembrar(dic);
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: BotonEscuchar(
            audioService: MockOfflineAudioService(),
            texto: 'Show me!',
            language: AppLanguage.en,
            interfaz: lang,
            comoChip: true,
          ),
        ),
      ));
      await tester.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 200)));
      await tester.pumpAndSettle();
      final chip = find.byType(InkWell).first;
      await tester.tap(chip);
      await tester.pump(const Duration(milliseconds: 50));
      await tester.tap(chip);
      await tester.pumpAndSettle();
      expect(find.text('Show me!: ${dic['Show me!']!.resolve(lang)}'),
          findsOneWidget);
    });
  }
}
