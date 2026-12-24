import 'dart:io';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/brand/lamina_vector.dart';
import 'package:descubre_con_lua/core/brand/lua_valeria.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/movimiento.dart';
import 'package:descubre_con_lua/core/widgets/toca_e_celebra.dart';
import 'package:descubre_con_lua/data/models/escoita_model.dart';
import 'package:descubre_con_lua/data/models/steam_do_mes_model.dart';
import 'package:descubre_con_lua/data/repositories/content_repository.dart';
import 'package:descubre_con_lua/features/familias/views/explorar_familias_screen.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import '../helpers/pasarela.dart';

/// O-20261224-1: en «Escucha y señala» el dibujo se toca, se celebra y la
/// ronda de seis acaba felicitando. Todo, entrando desde Explorar.
void main() {
  final bancos = {
    for (final l in [AppLanguage.gl, AppLanguage.es])
      l: BancoEscoita.fromRaw(
          File(BancoEscoita.assetPath(l)).readAsStringSync()),
  };
  final steam =
      SteamDoMes.fromRaw(File(SteamDoMes.assetPath).readAsStringSync());
  setUpAll(() async {
    TestWidgetsFlutterBinding.ensureInitialized();
    await Pasarela.cargarFontes();
    bancos.forEach(BancoEscoita.sembrar);
    SteamDoMes.sembrar(steam);
  });

  const curso = 'curso_3_4';
  final outubro = DateTime(2026, 10, 6, 10);
  late MockOfflineAudioService audio;
  setUp(() => audio = MockOfflineAudioService());

  Finder chave(String k) => find.byKey(Key(k));

  Future<void> asentar(WidgetTester t) async {
    for (var i = 0; i < 5; i++) {
      await t.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 40)));
      await t.pump(const Duration(milliseconds: 250));
    }
  }

  Future<void> tocar(WidgetTester t, String k) async {
    if (chave(k).evaluate().isEmpty) {
      await t.scrollUntilVisible(chave(k), 200,
          scrollable: find.byType(Scrollable).last);
    }
    await t.ensureVisible(chave(k));
    await t.pump();
    await t.tap(chave(k));
    await asentar(t);
  }

  void pantalla(WidgetTester t, Size s, {double texto = 1}) {
    t.view.physicalSize = s;
    t.view.devicePixelRatio = 1.0;
    t.platformDispatcher.textScaleFactorTestValue = texto;
    addTearDown(t.view.reset);
    addTearDown(t.platformDispatcher.clearTextScaleFactorTestValue);
  }

  /// Explorar → Juegos de escucha → Escucha y señala → el par [i].
  Future<void> abrir(WidgetTester t, AppLanguage lang,
      {int i = 0,
      DateTime? agora,
      Size size = const Size(390, 844),
      double texto = 1}) async {
    pantalla(t, size, texto: texto);
    await t.pumpWidget(MaterialApp(
      key: UniqueKey(),
      theme: AppTheme.temaFamilias,
      home: ExplorarFamiliasScreen(
        repository: ContentRepository(),
        language: lang,
        onLanguageChanged: (_) {},
        cursoId: curso,
        onCambiarCurso: (_) {},
        audioService: audio,
        agora: agora ?? outubro,
      ),
    ));
    await asentar(t);
    final tesela = find.byKey(const ValueKey('explorar_xogos_escoita'));
    await t.scrollUntilVisible(tesela, 250,
        scrollable: find.byType(Scrollable).first);
    await t.ensureVisible(tesela);
    await t.pump();
    await t.tap(tesela);
    await asentar(t);
    await tocar(t, 'escoita_pares');
    final k = 'escoita_par_${bancos[lang]!.pares[i].id}';
    await t.scrollUntilVisible(chave(k), 120,
        scrollable: find
            .descendant(
                of: chave('escoita_pares_lista'),
                matching: find.byType(Scrollable))
            .first);
    await tocar(t, k);
  }

  TocaECelebra pregunta(WidgetTester t) =>
      t.widget<TocaECelebra>(find.byType(TocaECelebra, skipOffstage: false));
  String dita(WidgetTester t) {
    final q = pregunta(t);
    return q.opciones.firstWhere((o) => o.id == q.respuesta).en;
  }

  ParEscoita par(AppLanguage l, int i) =>
      bancos[l]!.pares[i % bancos[l]!.pares.length];
  String titulo(ParEscoita p) => '${p.a.palabra} · ${p.b.palabra}';

  bool activo(WidgetTester t) =>
      t
          .widget<FilledButton>(
              find.byKey(const Key('escoita_seguinte'), skipOffstage: false))
          .onPressed !=
      null;

  Future<void> seguinte(WidgetTester t) async {
    if (chave('escoita_seguinte').evaluate().isEmpty) {
      await t.scrollUntilVisible(chave('escoita_seguinte'), 200,
          scrollable: find
              .descendant(
                  of: chave('escoita_xogo'), matching: find.byType(Scrollable))
              .first);
    }
    await t.ensureVisible(chave('escoita_seguinte'));
    await t.pump();
    await t.tap(chave('escoita_seguinte'));
    await asentar(t);
  }

  List<String> pedidas() => [
        for (final c in audio.callLog)
          if (c.startsWith('playAsset:')) c.substring('playAsset:'.length),
      ];

  String steamDe(AppLanguage l) {
    final e = steam.para(curso, 10)!;
    return 'STEAM: ${e.nomeFenomeno.resolve(l)}: ${e.titulo.resolve(l)}';
  }

  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    testWidgets('ronda acertando las seis, desde el último par (${lang.code})',
        (t) async {
      final n = bancos[lang]!.pares.length;
      await abrir(t, lang, i: n - 1);
      final palabras = <String>[];
      for (var i = 0; i < 6; i++) {
        // Vuelve al principio del banco al pasar el último.
        final p = par(lang, n - 1 + i);
        expect(find.text(titulo(p)), findsOneWidget);
        expect(find.text('Palabra ${i + 1} de 6'), findsOneWidget);
        expect(activo(t), isFalse);
        await tocar(t, 'escoita_escoitar');
        expect(activo(t), isTrue);
        final palabra = dita(t);
        palabras.add(palabra);
        await tocar(t, 'escoita_${pregunta(t).respuesta}');
        expect(
            find.text('Era «$palabra».', skipOffstage: false), findsOneWidget);
        expect(find.text(p.misionAcerto, skipOffstage: false), findsOneWidget);
        expect(chave('escoita_acerto'), findsOneWidget);
        if (i == 5) {
          expect(
              find.text(lang == AppLanguage.gl ? 'Rematar' : 'Terminar',
                  skipOffstage: false),
              findsOneWidget);
        }
        await seguinte(t);
      }
      expect(chave('escoita_final'), findsOneWidget);
      expect(chave('acertos_laminas'), findsOneWidget);
      final laminas = t
          .widgetList<LaminaEscena>(find.descendant(
              of: chave('acertos_laminas'),
              matching: find.byType(LaminaEscena)))
          .length;
      expect(laminas, palabras.toSet().length);
      expect(find.text(steamDe(lang)), findsOneWidget);
      expect(chave('escoita_outra_ronda'), findsOneWidget);
      expect(chave('escoita_volver'), findsOneWidget);

      // Solo la voz de la lengua, con grabación, y nunca la inglesa.
      final validas = {
        for (var i = 0; i < 6; i++)
          for (final p in [par(lang, n - 1 + i).a, par(lang, n - 1 + i).b])
            voiceAssetPath(VoiceStyle.tutor, p.palabra, lang),
      };
      expect(pedidas(), isNotEmpty);
      for (final ruta in pedidas()) {
        expect(validas, contains(ruta));
        expect(ruta, isNot(startsWith('assets/voice/')));
        expect(File(ruta).existsSync(), isTrue, reason: ruta);
      }

      // Otra ronda: empieza en el par séptimo.
      await t.ensureVisible(chave('escoita_outra_ronda'));
      await t.pump();
      await t.tap(chave('escoita_outra_ronda'));
      await asentar(t);
      expect(find.text(titulo(par(lang, n - 1 + 6))), findsOneWidget);
      expect(find.text('Palabra 1 de 6'), findsOneWidget);
      expect(activo(t), isFalse);
    });

    testWidgets('ronda sin tocar ningún dibujo (${lang.code})', (t) async {
      await abrir(t, lang);
      for (var i = 0; i < 6; i++) {
        await tocar(t, 'escoita_escoitar');
        await seguinte(t);
      }
      expect(chave('escoita_final'), findsOneWidget);
      expect(chave('acertos_laminas'), findsNothing);
      expect(find.text(steamDe(lang)), findsOneWidget);
      // «Volver a los juegos» sale también de la lista de pares.
      await t.ensureVisible(chave('escoita_volver'));
      await t.pump();
      await t.tap(chave('escoita_volver'));
      await asentar(t);
      expect(chave('escoita_lista'), findsOneWidget);
      expect(chave('escoita_pares_lista'), findsNothing);
      expect(audio.callLog.last, 'stop', reason: 'al salir se calla');
    });
  }

  testWidgets('tocar antes de escuchar solo hace sonar la palabra', (t) async {
    for (final k in ['escoita_a', 'escoita_b']) {
      await abrir(t, AppLanguage.es);
      audio.reset();
      final esperada = dita(t);
      await tocar(t, k);
      expect(pedidas(), [
        voiceAssetPath(VoiceStyle.tutor, esperada, AppLanguage.es),
      ]);
      expect(chave('escoita_acerto'), findsNothing);
      expect(chave('escoita_animo'), findsNothing);
      expect(chave('escoita_resposta'), findsNothing);
      expect(activo(t), isTrue);
    }
  });

  testWidgets('el mismo botón repite; no cambia de palabra', (t) async {
    await abrir(t, AppLanguage.gl);
    await tocar(t, 'escoita_escoitar');
    final palabra = dita(t);
    await tocar(t, 'escoita_escoitar');
    await tocar(t, 'escoita_escoitar');
    expect(dita(t), palabra);
    final ruta = voiceAssetPath(VoiceStyle.tutor, palabra, AppLanguage.gl);
    expect(pedidas(), [ruta, ruta, ruta]);
  });

  testWidgets('en julio, el final sale sin línea STEAM', (t) async {
    await abrir(t, AppLanguage.es, agora: DateTime(2027, 7, 6, 10));
    for (var i = 0; i < 6; i++) {
      await tocar(t, 'escoita_escoitar');
      await seguinte(t);
    }
    expect(chave('escoita_final'), findsOneWidget);
    expect(find.textContaining('STEAM:'), findsNothing);
  });

  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    testWidgets('360x640 con letra 1.5, sin desbordes (${lang.code})',
        (t) async {
      // gota · bota y boca · bota caen en la misma ronda en castellano.
      await abrir(t, lang, i: 8, size: const Size(360, 640), texto: 1.5);
      for (var i = 0; i < 6; i++) {
        await tocar(t, 'escoita_escoitar');
        final q = pregunta(t);
        final ma = q.respuesta == 'a' ? 'b' : 'a';
        await tocar(t, 'escoita_$ma');
        await tocar(t, 'escoita_$ma');
        await tocar(t, 'escoita_${q.respuesta}');
        expect(t.takeException(), isNull);
        await seguinte(t);
      }
      expect(chave('escoita_final'), findsOneWidget);
      await t.scrollUntilVisible(chave('escoita_volver'), 200,
          scrollable: find
              .descendant(
                  of: chave('escoita_final'), matching: find.byType(Scrollable))
              .first);
      expect(t.takeException(), isNull);
    });
  }

  for (final reducido in [false, true]) {
    testWidgets('acierto con movimiento reducido: $reducido', (t) async {
      luaQuieta = false;
      addTearDown(() => luaQuieta = true);
      t.platformDispatcher.accessibilityFeaturesTestValue =
          FakeAccessibilityFeatures(disableAnimations: reducido);
      addTearDown(t.platformDispatcher.clearAccessibilityFeaturesTestValue);
      await abrir(t, AppLanguage.es);
      await tocar(t, 'escoita_escoitar');
      await tocar(t, 'escoita_${pregunta(t).respuesta}');
      expect(find.byType(Confeti), reducido ? findsNothing : findsOneWidget);
    });
  }

  test('todas las palabras de los pares tienen voz y lámina o rótulo',
      () async {
    for (final MapEntry(key: lang, value: banco) in bancos.entries) {
      for (final p in [
        for (final par in banco.pares) ...[par.a, par.b],
      ]) {
        expect(p.palabra.trim(), isNotEmpty, reason: 'rótulo');
        expect(
            File(voiceAssetPath(VoiceStyle.tutor, p.palabra, lang))
                .existsSync(),
            isTrue,
            reason: 'voz de ${p.palabra}');
        if (p.lamina case final c?) {
          expect(
              await LaminasVectoriales.cargar(c) ??
                  await LaminasRaster.cargar(c),
              isNotNull,
              reason: 'lámina $c de ${p.palabra}');
        }
      }
    }
  });
}
