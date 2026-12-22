import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/local_audio_player.dart';
import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/mouth_viseme_widget.dart';
import 'package:descubre_con_lua/core/widgets/word_phonetic_card.dart';
import 'package:descubre_con_lua/data/models/phonetic_viseme_lexicon.dart';
import 'package:descubre_con_lua/data/models/word_item_model.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('Fase 1 · Audio tiptoe, fonética ES/GL, velocidade e visemas', () {
    test('o ficheiro local de tiptoe existe e ten contido codificado', () {
      final file = File('assets/voice/en_slow_88618b5e_6.m4a');
      expect(file.existsSync(), isTrue);
      expect(file.lengthSync(), greaterThan(3000));
    });

    test('selección exacta de phoneticEs vs phoneticGl segundo o idioma activo',
        () {
      final tiptoe = PhoneticVisemeLexicon.findCurated('tiptoe')!;
      final spoon = PhoneticVisemeLexicon.findCurated('spoon')!;
      final knife = PhoneticVisemeLexicon.findCurated('knife')!;
      final shortWord = PhoneticVisemeLexicon.findCurated('short')!;
      final jug = PhoneticVisemeLexicon.findCurated('jug')!;

      expect(tiptoe.phoneticFor(AppLanguage.es), equals('típ-tou'));
      expect(tiptoe.phoneticFor(AppLanguage.gl), equals('típ-tou'));

      expect(spoon.phoneticFor(AppLanguage.es), equals('spún'));
      expect(spoon.phoneticFor(AppLanguage.gl), equals('spún'));

      expect(knife.phoneticFor(AppLanguage.es), equals('náif'));
      expect(knife.phoneticFor(AppLanguage.gl), equals('náif'));

      // Diferenciación fonolóxica real entre ES e GL
      expect(shortWord.phoneticFor(AppLanguage.es), equals('short'));
      expect(shortWord.phoneticFor(AppLanguage.gl), equals('xort'));

      expect(jug.phoneticFor(AppLanguage.es), equals('yag'));
      expect(jug.phoneticFor(AppLanguage.gl), equals('xag'));
    });

    test('LocalAudioPlayer envía velocidade 1.0x/0.7x mantendo pitch = 1.0',
        () async {
      final calls = <Map<String, dynamic>>[];
      const channel = MethodChannel('com.earlify.descubreconlua/audio');
      TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
          .setMockMethodCallHandler(channel, (call) async {
        if (call.method == 'play') {
          calls.add(Map<String, dynamic>.from(call.arguments as Map));
        }
        return null;
      });
      addTearDown(() {
        TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
            .setMockMethodCallHandler(channel, null);
      });

      final player = LocalAudioPlayer(channel: channel);
      await player.playAsset('assets/voice/en_slow_88618b5e_6.m4a', speed: 1.0);
      await player.playAsset('assets/voice/en_slow_88618b5e_6.m4a', speed: 0.7);
      expect(calls, hasLength(2));
      expect(calls[0]['speed'], equals(1.0));
      expect(calls[0]['pitch'], equals(1.0));
      expect(calls[1]['speed'], equals(0.7));
      expect(calls[1]['pitch'], equals(1.0));
      expect(player.currentSpeed, equals(0.7));
      player.dispose();
    });

    test('VisemeState define polo menos 6 estados e escala duración a 0.7x',
        () {
      expect(VisemeState.values.length, greaterThanOrEqualTo(6));
      final codes = VisemeState.values.map((s) => s.code).toSet();
      expect(
        codes,
        containsAll([
          'neutral_closed',
          'bilabial_press',
          'rounded_tight',
          'rounded_open',
          'spread_smile',
          'open_wide',
          'labiodental_dental',
        ]),
      );

      const frame = VisemeFrame(
        state: VisemeState.roundedTight,
        durationMs: 210,
        phonemeHint: '/təʊ/',
      );
      expect(frame.durationForSpeed(1.0), equals(210));
      expect(frame.durationForSpeed(0.7), equals(300));
    });

    testWidgets(
        'WordPhoneticCard mostra fonética ES/GL, botón 1.0x, botón 0.7x e sincroniza MouthVisemeWidget',
        (tester) async {
      final audio = MockOfflineAudioService();
      addTearDown(audio.dispose);
      final jug = PhoneticVisemeLexicon.findCurated('jug')!;
      final shortWord = PhoneticVisemeLexicon.findCurated('short')!;

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: Scaffold(
            body: ListView(
              children: [
                WordPhoneticCard(
                  wordItem: jug,
                  language: AppLanguage.gl,
                  audioService: audio,
                ),
                SlowSpeedWordButton(
                  audioService: audio,
                  wordItem: shortWord,
                  language: AppLanguage.gl,
                ),
              ],
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();

      // En GL mostra a transcrición galega [xag] e o botón «Máis amodo (0.7x)»
      expect(find.text('[xag]'), findsOneWidget);
      expect(find.text('Máis amodo (0.7x)'), findsWidgets);
      expect(find.byType(MouthVisemeWidget), findsOneWidget);

      await tester.tap(find.byKey(const ValueKey('word_play_normal_jug')));
      await tester.pump(const Duration(milliseconds: 50));
      expect(audio.currentSpeed, equals(1.0));
      expect(audio.currentAssetPath, equals(jug.audioAssetPath));

      await tester.tap(find.byKey(const ValueKey('word_play_slow_jug')));
      await tester.pump(const Duration(milliseconds: 50));
      expect(audio.currentSpeed, equals(0.7));
      expect(audio.speedLog, equals([1.0, 0.7]));

      await tester.tap(find.byKey(const ValueKey('slow_word_btn_short')));
      await tester.pump(const Duration(milliseconds: 50));
      expect(audio.currentAssetPath, equals(shortWord.audioAssetPath));
      expect(audio.currentSpeed, equals(0.7));

      // Avanza ata o final dos temporizadores de visemas para limpar pendentes
      await tester.pump(const Duration(seconds: 3));

      // Cambiando a ES mostra [yag] e «Más lento (0.7x)»
      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: Scaffold(
            body: WordPhoneticCard(
              wordItem: jug,
              language: AppLanguage.es,
              audioService: audio,
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();
      expect(find.text('[yag]'), findsOneWidget);
      expect(find.text('Más lento (0.7x)'), findsOneWidget);
    });

    testWidgets(
        'MouthVisemeWidget avanza pola secuencia de visemas segundo a velocidade',
        (tester) async {
      final tiptoe = PhoneticVisemeLexicon.findCurated('tiptoe')!;
      final seen = <VisemeState>[];

      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: MouthVisemeWidget(
              sequence: tiptoe.visemeSequence,
              isPlaying: true,
              playbackSpeed: 0.7,
              language: AppLanguage.es,
              onVisemeChanged: seen.add,
            ),
          ),
        ),
      );

      // Primeiro frame (/tɪ/ spreadSmile)
      expect(seen.first, equals(VisemeState.spreadSmile));

      // A velocidade 0.7x (240 / 0.7 = 343 ms), aos 250 ms aínda non cambiou
      await tester.pump(const Duration(milliseconds: 250));
      expect(seen.length, equals(1));

      // Despois de 120 ms adicionais xa avanza ao segundo visema (bilabialPress)
      await tester.pump(const Duration(milliseconds: 120));
      expect(seen, contains(VisemeState.bilabialPress));

      // Deixa rematar a secuencia completa
      await tester.pump(const Duration(seconds: 2));
      expect(seen.last, equals(VisemeState.neutralClosed));
    });

    testWidgets(
        'SlowSpeedWordButton reproduce a palabra a velocidade 0.7x en galego',
        (tester) async {
      final audio = MockOfflineAudioService();
      addTearDown(audio.dispose);
      final tiptoe = PhoneticVisemeLexicon.findCurated('tiptoe')!;

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.temaFamilias,
          home: Scaffold(
            body: SlowSpeedWordButton(
              audioService: audio,
              wordItem: tiptoe,
              language: AppLanguage.gl,
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();

      expect(find.text('Máis amodo (0.7x)'), findsOneWidget);
      final slowBtn = find.byKey(const ValueKey('slow_word_btn_tiptoe'));
      expect(slowBtn, findsOneWidget);
      await tester.tap(slowBtn);
      await tester.pump(const Duration(milliseconds: 50));

      expect(audio.currentSpeed, equals(0.7));
      expect(audio.currentAssetPath, equals(tiptoe.audioAssetPath));
      expect(
        audio.callLog,
        contains('playAsset:${tiptoe.audioAssetPath}'),
      );
    });

    test('la h de hands suena j en castellano y h en gallego', () {
      String f(String en, {bool gl = false}) =>
          PhoneticVisemeLexicon.approximatePhonetic(en, galego: gl);
      expect(f('happy hands'), 'jápi jands');
      expect(f('happy hands', gl: true), 'hápi hands');
      expect(f('horizon').startsWith('j'), isTrue);
      expect(f('jelly').startsWith('y'), isTrue);
      expect(f('Where are you?'), 'uér ar yu');
      expect(f('cake'), 'kéik');
      expect(f('slide'), 'sláid');
      // Salía leída letra a letra: «kommunity», «donashon».
      expect(f('community'), 'komiúniti');
      expect(f('donation'), 'dounéishon');
      expect(f('donation', gl: true), 'dounéixon');
    });
  });
}
