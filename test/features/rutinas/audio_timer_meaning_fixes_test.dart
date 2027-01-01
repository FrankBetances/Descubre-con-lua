import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/local_audio_player.dart';
import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/audio/widgets/boton_escuchar.dart';
import 'package:descubre_con_lua/core/brand/lua_valeria.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/mouth_viseme_widget.dart';
import 'package:descubre_con_lua/core/widgets/movimiento.dart';
import 'package:descubre_con_lua/core/widgets/session_countdown_timer.dart';
import 'package:descubre_con_lua/core/widgets/word_phonetic_card.dart';
import 'package:descubre_con_lua/data/models/leccion_model.dart';
import 'package:descubre_con_lua/data/models/phonetic_viseme_lexicon.dart';
import 'package:descubre_con_lua/data/models/word_item_model.dart';
import 'package:descubre_con_lua/features/calendario/widgets/palabras_do_dia.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/criancas/marcar_palabras_screen.dart';
import 'package:descubre_con_lua/features/criancas/escaleira_entrada.dart';
import 'package:descubre_con_lua/features/criancas/proba_entrada.dart';
import 'package:descubre_con_lua/features/criancas/proba_entrada_screen.dart';
import 'package:descubre_con_lua/features/criancas/xogo_lua.dart';
import 'package:descubre_con_lua/features/english/views/fsrs_trainer_screen.dart';
import 'package:descubre_con_lua/features/english/views/listening_screen.dart';
import 'package:descubre_con_lua/features/english/views/palabras_do_traxecto_screen.dart';
import 'package:descubre_con_lua/features/familias/views/xogo_de_hoxe_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:descubre_con_lua/features/leccions/widgets/proxecto_0_2.dart';
import 'package:descubre_con_lua/features/rutinas/widgets/daily_micro_capsules_planner.dart';

import '../../helpers/pasarela.dart';

void main() {
  final p = Pasarela();
  setUpAll(() async {
    await p.cargar();
    await Proxectos02.cargar();
    await CatalogoLua.cargar();
  });
  tearDownAll(p.limpar);

  group('Sonido en 0-2 años (curso_0_2) y modo lento', () {
    testWidgets(
      'BotonEscuchar reproduce frases y palabras de 0-2 aunque falte estilo tutor',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        const frases = ['Splash, water!', 'Bath time', 'Tap, spoon!', 'Water'];

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Scaffold(
              body: Column(
                children: [
                  for (final f in frases)
                    BotonEscuchar(
                      key: ValueKey('btn_0_2_$f'),
                      audioService: audio,
                      texto: f,
                      language: AppLanguage.en,
                      interfaz: AppLanguage.es,
                      comoChip: true,
                    ),
                ],
              ),
            ),
          ),
        );
        await Pasarela.asentar(tester);

        for (final f in frases) {
          audio.reset();
          await tester.tap(find.byKey(ValueKey('btn_0_2_$f')));
          await Pasarela.asentar(tester);
          expect(
            audio.callLog.any((c) => c.startsWith('playAsset:assets/voice/')),
            isTrue,
            reason: 'Falta audio real en asset manifest para "$f"',
          );
        }
      },
    );

    testWidgets(
      'LeccionDuolingoScreen de 0-2 reproduce 1.0x y 0.7x con visema activo',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        final pr = Proxectos02.lidos!.doMes(9)!;
        final pasos = pasosDoProxecto(pr, 1, AppLanguage.es);
        final firstWord = pasos.first.peza!;
        final timerCtrl = SessionCountdownController(autoStart: false);
        addTearDown(timerCtrl.dispose);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: LeccionDuolingoScreen(
              pasos: pasos,
              language: AppLanguage.es,
              audioService: audio,
              semana: '0_2-m9-s1',
              palabrasDaSemana: [firstWord.en],
              timerController: timerCtrl,
            ),
          ),
        );
        await Pasarela.asentar(tester);

        await tester.scrollUntilVisible(
          find.byType(BotonEscuchar).first,
          150,
          scrollable: find.byType(Scrollable).first,
        );
        await tester.tap(find.byType(BotonEscuchar).first);
        await Pasarela.asentar(tester);
        expect(audio.speedLog.last, equals(1.0));
        expect(
          audio.currentAssetPath,
          startsWith('assets/voice/'),
        );

        await tester.scrollUntilVisible(
          find.byType(MouthVisemeWidget),
          150,
          scrollable: find.byType(Scrollable).first,
        );
        expect(find.byType(MouthVisemeWidget), findsOneWidget);

        await tester.ensureVisible(find.byType(SlowSpeedWordButton).first);
        await tester.tap(find.byType(SlowSpeedWordButton).first);
        await Pasarela.asentar(tester);
        expect(audio.speedLog.last, equals(0.7));
      },
    );
  });

  group('Sonido y significados en repasos de todas las edades', () {
    testWidgets(
      'Palabras sueltas de repaso reproducen audio con BotonEscuchar por defecto y TarxetaMarcarPalabra',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        final store = CriancasStore.enMemoria(const [
          Crianza(id: 'n1', nome: 'Noa', idade: 4, curso: 'curso_3_4'),
        ]);
        const peza = PezaDaLeccion(
          tipo: 'palabra',
          en: 'Leaf',
          significado: LocalizedString(gl: 'Folla', es: 'Hoja'),
        );

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Scaffold(
              body: Column(
                children: [
                  BotonEscuchar(
                    key: const Key('btn_repaso_coat'),
                    audioService: audio,
                    texto: 'Coat',
                    language: AppLanguage.en,
                    interfaz: AppLanguage.es,
                    comoChip: true,
                  ),
                  TarxetaMarcarPalabra(
                    store: store,
                    crianzaId: 'n1',
                    semana: '3_4-m10-s1',
                    peza: peza,
                    language: AppLanguage.es,
                    audioService: audio,
                  ),
                ],
              ),
            ),
          ),
        );
        await Pasarela.asentar(tester);

        await tester.tap(find.byKey(const Key('btn_repaso_coat')));
        await Pasarela.asentar(tester);
        expect(audio.callLog, isNotEmpty);

        audio.reset();
        await tester.tap(
          find.descendant(
            of: find.byType(TarxetaMarcarPalabra),
            matching: find.byType(BotonEscuchar),
          ),
        );
        await Pasarela.asentar(tester);
        expect(audio.callLog, isNotEmpty);
        expect(find.text('Hoja'), findsOneWidget);
        expect(
          find.text('[${peza.phoneticFor(AppLanguage.es)}]'),
          findsOneWidget,
        );
      },
    );

    testWidgets(
      'PalabrasDoDia activa pastillas con audio, fonética y significado en repasos de lunes a xoves e venres',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        final curso = p.programa.curso('curso_3_4')!;
        final martesConRepaso = curso.planDoDia(9, 4, 2)!;
        final venresReto = curso.planDoDia(9, 4, 5)!;

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.lightTheme,
            home: Scaffold(
              body: SingleChildScrollView(
                child: Column(
                  children: [
                    PalabrasDoDia(
                      key: const Key('dia_repaso_martes'),
                      plan: martesConRepaso,
                      language: AppLanguage.es,
                      audioService: audio,
                      detalle: true,
                    ),
                    PalabrasDoDia(
                      key: const Key('dia_repaso_venres'),
                      plan: venresReto,
                      language: AppLanguage.es,
                      audioService: audio,
                      detalle: true,
                    ),
                  ],
                ),
              ),
            ),
          ),
        );
        await Pasarela.asentar(tester);

        final firstReview = martesConRepaso.reviewWords.first;
        final reviewChip = find.descendant(
          of: find.byKey(const Key('dia_repaso_martes')),
          matching: find.widgetWithText(BotonEscuchar, firstReview.en),
        );
        expect(reviewChip, findsWidgets);
        await tester.ensureVisible(reviewChip.first);
        await tester.tap(reviewChip.first);
        await Pasarela.asentar(tester);
        expect(audio.callLog, isNotEmpty);

        expect(
          find.descendant(
            of: find.byKey(const Key('dia_repaso_martes')),
            matching: find.text(firstReview.significado(AppLanguage.es)),
          ),
          findsWidgets,
        );
        expect(
          find.descendant(
            of: find.byKey(const Key('dia_repaso_venres')),
            matching: find.byKey(const Key('reto_con_voz')),
          ),
          findsOneWidget,
        );
      },
    );

    testWidgets(
      'FsrsTrainerScreen reproduce audio, amosa fonética e ten botón lento 0.7x en 3-4 anos',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        final timerCtrl = SessionCountdownController(autoStart: false);
        addTearDown(timerCtrl.dispose);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.lightTheme,
            home: FsrsTrainerScreen(
              programa: p.programa,
              progreso: p.progreso,
              cursoInicial: 'curso_3_4',
              language: AppLanguage.es,
              audioService: audio,
              agora: Pasarela.agora,
              timerController: timerCtrl,
            ),
          ),
        );
        await Pasarela.asentar(tester);

        final wordText =
            tester.widget<Text>(find.byKey(const Key('fsrs_palabra'))).data!;
        final expectedPhonetic =
            PhoneticVisemeLexicon.resolve(wordText).phoneticFor(AppLanguage.es);
        expect(find.text('[$expectedPhonetic]'), findsOneWidget);

        await tester.tap(
          find.descendant(
            of: find.byKey(const Key('fsrs_tarxeta')),
            matching: find.byType(BotonEscuchar),
          ),
        );
        await Pasarela.asentar(tester);
        expect(audio.speedLog.last, equals(1.0));

        await tester.tap(
          find.descendant(
            of: find.byKey(const Key('fsrs_tarxeta')),
            matching: find.byType(SlowSpeedWordButton),
          ),
        );
        await Pasarela.asentar(tester);
        expect(audio.speedLog.last, equals(0.7));
      },
    );
  });

  group('Temporizador dinámico con celebración al cerrar', () {
    testWidgets(
      'LeccionDuolingoScreen mostra temporizador, abre diálogo festivo con Lúa e conclúe en _Fin',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        final timerCtrl = SessionCountdownController(
          initialDuration: const Duration(seconds: 5),
          autoStart: true,
        );
        addTearDown(timerCtrl.dispose);
        final pr = Proxectos02.lidos!.doMes(9)!;

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: LeccionDuolingoScreen(
              pasos: pasosDoProxecto(pr, 1, AppLanguage.es),
              language: AppLanguage.es,
              audioService: audio,
              semana: '0_2-m9-s1',
              palabrasDaSemana: const ['Water'],
              timerController: timerCtrl,
            ),
          ),
        );
        await Pasarela.asentar(tester);

        expect(find.byKey(const Key('session_timer_text')), findsOneWidget);
        expect(find.text('00:05'), findsOneWidget);

        await tester.tap(find.byKey(const Key('session_timer_toggle')));
        await tester.pump();
        expect(timerCtrl.isPaused, isTrue);

        await tester.tap(find.byKey(const Key('session_timer_toggle')));
        await tester.pump();
        expect(timerCtrl.isRunning, isTrue);

        await tester.pump(const Duration(seconds: 5));
        await Pasarela.asentar(tester);

        expect(
          audio.callLog,
          contains('playAsset:${SessionCountdownController.chimeAssetPath}'),
        );
        expect(find.byKey(const Key('session_timeout_modal')), findsOneWidget);
        expect(
          find.descendant(
            of: find.byKey(const Key('session_timeout_modal')),
            matching: find.byType(LuaValeria),
          ),
          findsOneWidget,
        );
        expect(
          find.descendant(
            of: find.byKey(const Key('session_timeout_modal')),
            matching: find.byType(Confeti),
          ),
          findsOneWidget,
        );
        expect(
          find.descendant(
            of: find.byKey(const Key('session_timeout_modal')),
            matching: find.byType(Estrelas),
          ),
          findsOneWidget,
        );

        await tester.tap(find.byKey(const Key('session_modal_finish')));
        await Pasarela.asentar(tester);
        expect(find.byKey(const Key('leccion_fin')), findsOneWidget);
      },
    );

    testWidgets(
      'XogoDeHoxeScreen e FsrsTrainerScreen amosan temporizador e pechan con celebración',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        final xogoCtrl = SessionCountdownController(
          initialDuration: const Duration(seconds: 4),
          autoStart: true,
        );
        addTearDown(xogoCtrl.dispose);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: XogoDeHoxeScreen(
              dia: p.diaDeCasa,
              eHoxe: false,
              nomeDoDia: const LocalizedString(gl: 'Venres', es: 'Viernes'),
              language: AppLanguage.es,
              store: p.store,
              audioService: audio,
              timerController: xogoCtrl,
            ),
          ),
        );
        await Pasarela.asentar(tester);
        expect(find.text('00:04'), findsOneWidget);

        await tester.pump(const Duration(seconds: 4));
        await Pasarela.asentar(tester);
        expect(find.byKey(const Key('session_timeout_modal')), findsOneWidget);
        await tester.tap(find.byKey(const Key('session_modal_finish')));
        await Pasarela.asentar(tester);
        expect(find.byKey(const Key('xogo_celebracion')), findsOneWidget);

        final fsrsCtrl = SessionCountdownController(
          initialDuration: const Duration(seconds: 3),
          autoStart: true,
        );
        addTearDown(fsrsCtrl.dispose);
        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.lightTheme,
            home: FsrsTrainerScreen(
              programa: p.programa,
              progreso: p.progreso,
              cursoInicial: 'curso_3_4',
              language: AppLanguage.es,
              audioService: audio,
              agora: Pasarela.agora,
              timerController: fsrsCtrl,
            ),
          ),
        );
        await Pasarela.asentar(tester);
        expect(find.text('00:03'), findsOneWidget);

        await tester.pump(const Duration(seconds: 3));
        await Pasarela.asentar(tester);
        await tester.tap(find.byKey(const Key('session_modal_finish')));
        await Pasarela.asentar(tester);
        expect(find.byKey(const Key('fsrs_fin')), findsOneWidget);
        expect(
          find.descendant(
            of: find.byKey(const Key('fsrs_fin')),
            matching: find.byType(LuaValeria),
          ),
          findsOneWidget,
        );
      },
    );
  });

  group('Significado e pronunciación debaixo de cada palabra', () {
    testWidgets(
      'LeccionDuolingoScreen, LeccionProxecto02 e DailyMicroCapsulesPlanner amosan fonética e significado en GL e ES',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        final timerCtrl = SessionCountdownController(autoStart: false);
        addTearDown(timerCtrl.dispose);
        final spoonWord = WordItem(
          id: 'w_spoon',
          word: 'spoon',
          dailyRoutine: DailyRoutine.mealtime,
          semanticTopic: 'tableware',
          phoneticEs: PhoneticVisemeLexicon.resolve('spoon').phoneticEs,
          phoneticGl: PhoneticVisemeLexicon.resolve('spoon').phoneticGl,
          meaning: const LocalizedString(gl: 'Culler', es: 'Cuchara'),
          visemeSequence: PhoneticVisemeLexicon.resolve('spoon').visemeSequence,
        );
        const pasos = [
          PasoLeccion(
            titulo: 'Escucha',
            texto: 'Fai o xesto.',
            peza: PezaDaLeccion(
              tipo: 'palabra',
              en: 'spoon',
              significado: LocalizedString(gl: 'Culler', es: 'Cuchara'),
            ),
          ),
        ];

        for (final lang in AppLanguage.deInterfaz) {
          final meaning = lang == AppLanguage.gl ? 'Culler' : 'Cuchara';
          await tester.pumpWidget(
            MaterialApp(
              theme: AppTheme.temaFamilias,
              home: Scaffold(
                body: SingleChildScrollView(
                  child: Column(
                    children: [
                      SizedBox(
                        height: 620,
                        child: LeccionDuolingoScreen(
                          pasos: pasos,
                          language: lang,
                          audioService: audio,
                          semana: 's1',
                          palabrasDaSemana: const ['spoon'],
                          timerController: timerCtrl,
                        ),
                      ),
                      LeccionProxecto02(
                        mesCalendario: 9,
                        semana: 1,
                        language: lang,
                        audioService: audio,
                      ),
                      DailyMicroCapsulesPlanner(
                        cursoId: 'curso_3_4',
                        language: lang,
                        audioService: audio,
                        activeDailyWords: [spoonWord],
                      ),
                    ],
                  ),
                ),
              ),
            ),
          );
          await Pasarela.asentar(tester);

          final pasoSignificado =
              find.byKey(const Key('leccion_paso_significado'));
          expect(pasoSignificado, findsOneWidget);
          expect(tester.widget<Text>(pasoSignificado).data, equals(meaning));
          expect(
            find.descendant(
              of: find.byType(DailyMicroCapsulesPlanner),
              matching: find.text(meaning),
            ),
            findsOneWidget,
          );
          expect(
            find.text('spoon [${spoonWord.phoneticFor(lang)}]'),
            findsOneWidget,
          );
          expect(
            find.descendant(
              of: find.byKey(const Key('proxecto_semana')),
              matching: find.byWidgetPredicate(
                (w) => w is Text && (w.data?.startsWith('[') ?? false),
              ),
            ),
            findsWidgets,
          );
        }
      },
    );

    testWidgets(
      'MarcarEnDezSegundosScreen mantén Listo visible no pé e pecha ao tocalo',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        const crianza = Crianza(
          id: 'c1',
          nome: 'Uxía',
          idade: 4,
          curso: 'curso_4_5',
        );
        final store = CriancasStore.enMemoria(const [crianza]);
        const palabras = [
          PezaDaLeccion(
            tipo: 'palabra',
            en: 'Leaf',
            significado: LocalizedString(gl: 'Folla', es: 'Hoja'),
          ),
          PezaDaLeccion(
            tipo: 'palabra',
            en: 'Coat',
            significado: LocalizedString(gl: 'Abrigo', es: 'Abrigo'),
          ),
          PezaDaLeccion(
            tipo: 'palabra',
            en: 'Seed',
            significado: LocalizedString(gl: 'Semente', es: 'Semilla'),
          ),
          PezaDaLeccion(
            tipo: 'palabra',
            en: 'Water',
            significado: LocalizedString(gl: 'Auga', es: 'Agua'),
          ),
        ];

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Builder(
              builder: (context) => Scaffold(
                body: Center(
                  child: FilledButton(
                    key: const Key('abrir_marcar_test'),
                    onPressed: () => Navigator.of(context).push(
                      MaterialPageRoute<void>(
                        builder: (_) => MarcarEnDezSegundosScreen(
                          store: store,
                          crianza: crianza,
                          semana: '4_5-m10-s1',
                          palabras: palabras,
                          language: AppLanguage.es,
                          audioService: audio,
                        ),
                      ),
                    ),
                    child: const Text('Abrir'),
                  ),
                ),
              ),
            ),
          ),
        );
        await tester.tap(find.byKey(const Key('abrir_marcar_test')));
        await Pasarela.asentar(tester);

        final listoBtn = find.byKey(const Key('marcar10_listo'));
        expect(listoBtn, findsOneWidget);
        await tester.tap(listoBtn);
        await Pasarela.asentar(tester);
        expect(find.byKey(const Key('abrir_marcar_test')), findsOneWidget);
      },
    );
  });

  group('Auditoría integral: audio, temporizador y pantallas de palabras', () {
    test(
      'LocalAudioPlayer ignora errores tardíos de playAsset si ya comenzó otra pista',
      () async {
        const channel = MethodChannel('descubre_con_lua/audio_seq_test');
        final messenger =
            TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger;
        final firstGate = Completer<void>();
        var callCount = 0;

        messenger.setMockMethodCallHandler(channel, (call) async {
          if (call.method == 'play') {
            callCount++;
            if (callCount == 1) {
              await firstGate.future;
            }
            return null;
          }
          return null;
        });
        addTearDown(() => messenger.setMockMethodCallHandler(channel, null));

        final player = LocalAudioPlayer(channel: channel);
        addTearDown(player.dispose);

        final firstFuture = player.playAsset('assets/voice/a.mp3');
        await player.playAsset('assets/voice/b.mp3', speed: 0.7);
        expect(player.isPlaying, isTrue);
        expect(player.currentAssetPath, 'assets/voice/b.mp3');
        expect(player.currentSpeed, 0.7);

        firstGate.completeError(
          PlatformException(code: 'MISSING', message: 'missing a'),
        );
        await expectLater(firstFuture, throwsA(isA<AudioAssetException>()));

        // El fallo tardío de 'a.mp3' no debe pisar el estado de 'b.mp3'.
        expect(player.isPlaying, isTrue);
        expect(player.currentAssetPath, 'assets/voice/b.mp3');

        await messenger.handlePlatformMessage(
          channel.name,
          channel.codec.encodeMethodCall(const MethodCall('onCompleted')),
          (_) {},
        );
        expect(player.isPlaying, isFalse);

        await player.playAsset('assets/voice/c.mp3');
        expect(player.isPlaying, isTrue);
        await player.pause();
        expect(player.isPlaying, isFalse);
      },
    );

    testWidgets(
      'SessionCountdownTimer reinicia progress en prórroga, reanuda por lifecycle y soporta cambio de controller',
      (tester) async {
        final c1 = SessionCountdownController(
          initialDuration: const Duration(seconds: 4),
          extensionDuration: const Duration(seconds: 120),
          autoStart: false,
        );
        final c2 = SessionCountdownController(
          initialDuration: const Duration(seconds: 90),
          autoStart: false,
        );
        addTearDown(c1.dispose);
        addTearDown(c2.dispose);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Scaffold(
              body: SessionCountdownTimer(
                language: AppLanguage.es,
                onFinishAndRate: () {},
                controller: c1,
              ),
            ),
          ),
        );

        c1.start();
        await tester.pump();
        for (var i = 0; i < 4; i++) {
          c1.tick();
        }
        await tester.pump();
        await tester.pump(const Duration(milliseconds: 50));
        expect(c1.isExpired, isTrue);
        expect(find.byKey(const Key('session_modal_extend')), findsOneWidget);

        await tester.tap(find.byKey(const Key('session_modal_extend')));
        await tester.pump();
        await tester.pump(const Duration(milliseconds: 50));
        expect(c1.hasUsedExtension, isTrue);
        expect(c1.remainingSeconds, 120);
        expect(c1.totalSeconds, 120);
        expect(c1.progress, 1.0);
        expect(find.textContaining('Prórroga · 2 min'), findsOneWidget);

        // Pausa y reanudación automática por ciclo de vida de app.
        tester.binding.handleAppLifecycleStateChanged(AppLifecycleState.paused);
        await tester.pump();
        expect(c1.isRunning, isFalse);

        tester.binding
            .handleAppLifecycleStateChanged(AppLifecycleState.resumed);
        await tester.pump();
        expect(c1.isRunning, isTrue);

        // Si el adulto pausa manualmente, volver a primer plano no reanuda.
        await tester.tap(find.byKey(const Key('session_timer_toggle')));
        await tester.pump();
        expect(c1.isRunning, isFalse);

        tester.binding.handleAppLifecycleStateChanged(AppLifecycleState.paused);
        await tester.pump();
        tester.binding
            .handleAppLifecycleStateChanged(AppLifecycleState.resumed);
        await tester.pump();
        expect(c1.isRunning, isFalse);

        // Cambio de controlador en didUpdateWidget.
        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: Scaffold(
              body: SessionCountdownTimer(
                language: AppLanguage.gl,
                onFinishAndRate: () {},
                controller: c2,
              ),
            ),
          ),
        );
        await tester.pump();
        expect(find.text('01:30'), findsOneWidget);
      },
    );

    testWidgets(
      'ProbaEntradaScreen muestra fonética figurada y significado bajo BotonEscuchar',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);
        final store = CriancasStore.enMemoria(const [
          Crianza(
            id: 'c_audit',
            nome: 'Noa',
            idade: 4,
            curso: 'curso_3_4',
            probaCompletada: false,
          ),
        ]);
        final firstItem = EscaleiraEntrada.xogar(
            CatalogoProbaEntrada.lido!, 'curso_3_4', const []).seguinte!.item;
        final expectedPhonetic = PhoneticVisemeLexicon.resolve(firstItem.en)
            .phoneticFor(AppLanguage.es);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: ProbaEntradaScreen(
              store: store,
              crianza: store.criancas.single,
              language: AppLanguage.es,
              audioService: audio,
            ),
          ),
        );
        await Pasarela.asentar(tester);

        expect(find.byKey(const Key('proba_fonetica')), findsOneWidget);
        expect(find.text('[$expectedPhonetic]'), findsOneWidget);
        expect(find.byKey(const Key('proba_significado')), findsOneWidget);
        expect(
          find.text(firstItem.enSignificado.resolve(AppLanguage.es)),
          findsOneWidget,
        );

        await tester.tap(find.byType(BotonEscuchar).first);
        await Pasarela.asentar(tester);
        expect(audio.callLog, isNotEmpty);
      },
    );

    testWidgets(
      'PalabrasDoTraxectoScreen y ListeningScreen muestran fonética y modo lento sin overflow',
      (tester) async {
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: PalabrasDoTraxectoScreen(
              programa: p.programa,
              cursoInicial: 'curso_3_4',
              language: AppLanguage.es,
              audioService: audio,
            ),
          ),
        );
        await Pasarela.asentar(tester);

        expect(find.textContaining('['), findsWidgets);

        tester.view.physicalSize = const Size(360, 640);
        tester.view.devicePixelRatio = 1.0;
        addTearDown(tester.view.reset);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            builder: (context, child) => MediaQuery(
              data: MediaQuery.of(context).copyWith(
                textScaler: const TextScaler.linear(1.8),
              ),
              child: child!,
            ),
            home: ListeningScreen(
              programa: p.programa,
              cursoInicial: 'curso_3_4',
              language: AppLanguage.es,
              audioService: audio,
            ),
          ),
        );
        await Pasarela.asentar(tester);
        expect(tester.takeException(), isNull);

        expect(find.byType(SlowSpeedWordButton), findsOneWidget);
        await tester.ensureVisible(find.byType(SlowSpeedWordButton));
        await Pasarela.asentar(tester);
        await tester.tap(find.byType(SlowSpeedWordButton));
        await Pasarela.asentar(tester);
        expect(audio.speedLog, contains(0.7));

        await tester.ensureVisible(find.byKey(const Key('escoita_amosar')));
        await Pasarela.asentar(tester);
        await tester.tap(find.byKey(const Key('escoita_amosar')));
        await Pasarela.asentar(tester);
        expect(find.byKey(const Key('escoita_fonetica')), findsOneWidget);
      },
    );
  });
}
