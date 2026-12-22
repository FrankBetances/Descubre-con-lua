@Tags(['capturas'])
library;

import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/curriculum/tpr_importance_repetition_engine.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/ability_rating_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/session_countdown_timer.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/rutinas/views/micro_capsule_session_screen.dart';
import 'package:descubre_con_lua/main.dart';

Future<void> _loadRealFonts() async {
  final jakarta = FontLoader('PlusJakartaSans');
  for (final f in [
    'assets/fonts/PlusJakartaSans-Regular.ttf',
    'assets/fonts/PlusJakartaSans-SemiBold.ttf',
    'assets/fonts/PlusJakartaSans-Bold.ttf',
    'assets/fonts/PlusJakartaSans-ExtraBold.ttf',
  ]) {
    final file = File(f);
    if (file.existsSync()) {
      jakarta
          .addFont(Future.value(ByteData.view(file.readAsBytesSync().buffer)));
    }
  }
  await jakarta.load();

  final newsreader = FontLoader('Newsreader');
  for (final f in [
    'assets/fonts/Newsreader-Medium.ttf',
    'assets/fonts/Newsreader-SemiBold.ttf',
  ]) {
    final file = File(f);
    if (file.existsSync()) {
      newsreader
          .addFont(Future.value(ByteData.view(file.readAsBytesSync().buffer)));
    }
  }
  await newsreader.load();
}

void main() {
  late ProgramaTpr programa;

  setUpAll(() async {
    await _loadRealFonts();
    programa = await ProgramaTpr.cargar(
      stringLoader: (path) => File(path).readAsString(),
    );
  });

  testWidgets('captura bienvenida en español (primera apertura)',
      (tester) async {
    tester.view.physicalSize = const Size(412, 892);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    final audio = MockOfflineAudioService();
    addTearDown(audio.dispose);

    await tester.pumpWidget(
      RepaintBoundary(
        key: const Key('cap_root'),
        child: DescubreConLuaApp(audioService: audio),
      ),
    );
    await tester.pumpAndSettle();

    await expectLater(
      find.byKey(const Key('cap_root')),
      matchesGoldenFile('../docs/capturas/o20261216-bienvenida-es.png'),
    );
  });

  testWidgets('captura sesión diaria en español a mitad del temporizador',
      (tester) async {
    tester.view.physicalSize = const Size(412, 892);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    final curso = programa.curso('curso_0_2')!;
    final plan = TprImportanceRepetitionEngine.buildDailySession(
      curso: curso,
      profile: const ChildRepetitionProfile(),
    );
    final words = [for (final e in plan.allEntries) e.word.toWordItem()];
    final steps = DailySessionBuilder.build(
      cursoId: 'curso_0_2',
      activeDailyWords: words,
      cursoTpr: curso,
      homePlan: plan,
    );

    final audio = MockOfflineAudioService();
    addTearDown(audio.dispose);
    final store = AbilityRatingStore.enMemoria();
    addTearDown(store.dispose);
    final ctrl = SessionCountdownController(
      initialDuration: const Duration(seconds: 300),
      autoStart: true,
    );
    addTearDown(ctrl.dispose);

    await tester.pumpWidget(
      RepaintBoundary(
        key: const Key('cap_session_root'),
        child: MaterialApp(
          debugShowCheckedModeBanner: false,
          theme: AppTheme.temaFamilias,
          home: MicroCapsuleSessionScreen(
            type: MicroCapsuleType.activeTpr,
            cursoId: 'curso_0_2',
            activeDailyWords: words,
            language: AppLanguage.es,
            audioService: audio,
            abilityStore: store,
            cursoTpr: curso,
            homeSessionPlan: plan,
            timerController: ctrl,
          ),
        ),
      ),
    );
    await tester.pump();

    // Avanzamos hasta mitad de la sesión (~150 s transcurridos, ~02:30 restantes)
    for (final step in steps) {
      if (ctrl.remainingSeconds <= 155) break;
      for (var s = 0; s < step.minSeconds; s++) {
        await tester.pump(const Duration(seconds: 1));
      }
      if (step.requiresChoice && step.word != null) {
        final choiceFinder = find.byKey(Key('session_choice_${step.word!.id}'));
        await tester.ensureVisible(choiceFinder);
        await tester.tap(choiceFinder);
        await tester.pump();
      }
      final nextBtn = find.byKey(const Key('session_step_next'));
      await tester.ensureVisible(nextBtn);
      await tester.tap(nextBtn);
      await tester.pump();
    }

    await expectLater(
      find.byKey(const Key('cap_session_root')),
      matchesGoldenFile(
          '../docs/capturas/o20261216-sesion-diaria-mitad-es.png'),
    );
  });
}
