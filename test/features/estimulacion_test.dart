import 'dart:convert';
import 'dart:io';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/brand/lamina_vector.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/calendario_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/plan_escoita_model.dart';
import 'package:descubre_con_lua/data/models/steam_do_mes_model.dart';
import 'package:descubre_con_lua/data/repositories/content_repository.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/features/docentes/views/recursos_docentes_screen.dart';
import 'package:descubre_con_lua/features/estimulacion/data/ar_estimulacion_model.dart';
import 'package:descubre_con_lua/features/estimulacion/data/estimulacion_ui.dart';
import 'package:descubre_con_lua/features/estimulacion/data/seccions_asombro_model.dart';
import 'package:descubre_con_lua/features/estimulacion/data/xogo_simbolico_model.dart';
import 'package:descubre_con_lua/features/estimulacion/views/estimulacion_screen.dart';
import 'package:descubre_con_lua/features/familias/views/explorar_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/views/hoxe_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/paso_escoita.dart';
import 'package:descubre_con_lua/features/leccions/widgets/proxecto_0_2.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

import '../helpers/pasarela.dart';

class _TestAssetBundle extends AssetBundle {
  final Set<String> audioPaths;
  _TestAssetBundle(this.audioPaths);

  @override
  Future<ByteData> load(String key) async {
    if (audioPaths.contains(key)) return ByteData(4);
    final f = File(key);
    if (f.existsSync()) {
      return ByteData.view(f.readAsBytesSync().buffer);
    }
    throw Exception('Asset not found: $key');
  }

  @override
  Future<String> loadString(String key, {bool cache = true}) async {
    final f = File(key);
    if (f.existsSync()) return f.readAsStringSync();
    return rootBundle.loadString(key, cache: cache);
  }

  @override
  void evict(String key) {}
}

void main() {
  setUpAll(() async {
    TestWidgetsFlutterBinding.ensureInitialized();
    await EstimulacionUi.cargar();
    await Proxectos02.cargar();
    await ArEstimulacionPlan.cargar();
    SteamDoMes.sembrar(
      SteamDoMes.fromRaw(
        File(SteamDoMes.assetPath).readAsStringSync(),
      ),
    );
    PlanXogoSimbolico.sembrar(
      PlanXogoSimbolico.fromRaw(
        File(PlanXogoSimbolico.asset).readAsStringSync(),
      ),
    );
    PlanSeccionsAsombro.sembrar(
      PlanSeccionsAsombro.fromRaw(
        File(PlanSeccionsAsombro.asset).readAsStringSync(),
      ),
    );
    PlanEscoita.sembrar(
      PlanEscoita.fromRaw(
        File('assets/content/escoita/plan_mensual.json').readAsStringSync(),
      ),
    );
  });
  tearDownAll(() {
    PlanEscoita.sembrar(null);
    PlanXogoSimbolico.sembrar(null);
    PlanSeccionsAsombro.sembrar(null);
  });

  test('las 40 piezas tienen pensamiento STEAM en las cuatro edades', () async {
    final plan = PlanEscoita.fromRaw(
      File('assets/content/escoita/plan_mensual.json').readAsStringSync(),
    );
    expect(plan.pezas.length, 40);
    const cursos = ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6'];
    for (final c in cursos) {
      for (var mes = 1; mes <= 10; mes++) {
        final peza = plan.de(c, mes);
        expect(peza, isNotNull, reason: 'Falta pieza $c M$mes');
        expect(peza!.steamId, isNotEmpty, reason: 'Falta steamId $c M$mes');
        final pen = peza.pensamiento;
        expect(pen, isNotNull, reason: 'Falta pensamiento $c M$mes');
        expect(pen!.momentos.length, 4);
        for (final m in pen.momentos) {
          expect(m.preguntaEn, isNotEmpty);
          expect(m.significado.gl, isNotEmpty);
          expect(m.significado.es, isNotEmpty);
          expect(m.guia.gl, isNotEmpty);
          expect(m.guia.es, isNotEmpty);
          expect(m.observar.gl, isNotEmpty);
          expect(m.observar.es, isNotEmpty);
        }
        if (c == 'curso_2_3' || c == 'curso_3_4') {
          expect(pen.edadModo, 'elige_dos');
        } else if (c == 'curso_4_5') {
          expect(pen.edadModo, 'palabra_corta');
        } else {
          expect(pen.edadModo, 'explica_because');
          expect(
            pen.explica.modeloEn?.toLowerCase().contains('because'),
            isTrue,
            reason: '5-6 M$mes explica debe usar because',
          );
        }
      }
    }
  });

  group('EstimulacionScreen en gl y es a escala de texto 1.8', () {
    for (final lang in AppLanguage.deInterfaz) {
      for (final enAula in [false, true]) {
        testWidgets(
          '${lang.code} · ${enAula ? "Modo Aula" : "Na casa"} sin desbordes',
          (tester) async {
            tester.view.physicalSize = const Size(360, 780);
            tester.view.devicePixelRatio = 1.0;
            addTearDown(tester.view.reset);

            final audio = MockOfflineAudioService();
            addTearDown(audio.dispose);

            await tester.pumpWidget(
              MaterialApp(
                theme: AppTheme.lightTheme,
                builder: (ctx, child) => MediaQuery(
                  data: MediaQuery.of(ctx).copyWith(
                    textScaler: const TextScaler.linear(1.8),
                  ),
                  child: child!,
                ),
                home: EstimulacionScreen(
                  language: lang,
                  onLanguageChanged: (_) {},
                  audioService: audio,
                  initialCursoId: 'curso_3_4',
                  initialMes: 1,
                  enAula: enAula,
                ),
              ),
            );
            await tester.pumpAndSettle();

            expect(
                find.byKey(const Key('estimulacion_screen')), findsOneWidget);
            expect(
                find.byKey(const Key('estimulacion_titulo')), findsOneWidget);
            expect(find.byKey(const Key('estimulacion_steam_banner')),
                findsOneWidget);
            if (enAula) {
              expect(
                find.byKey(const Key('estimulacion_guia_asemblea')),
                findsOneWidget,
              );
            }
            // O-20261201-5: los diez meses, en la lista que abre el botón
            // del mes, no en la cabecera.
            expect(
                find.byKey(const ValueKey('estimulacion_mes_1')), findsNothing);
            final botonMes = find.byKey(const Key('estimulacion_mes_actual'));
            await tester.ensureVisible(botonMes);
            await tester.pumpAndSettle();
            await tester.tap(botonMes);
            await tester.pumpAndSettle();
            for (var m = 1; m <= 10; m++) {
              expect(
                find.byKey(ValueKey('estimulacion_mes_$m')),
                findsOneWidget,
              );
            }

            // Cambiar al mes 6 antes de desplazarse abajo y comprobar que actualiza.
            final mes6 = find.byKey(const Key('estimulacion_mes_6'));
            await tester.ensureVisible(mes6);
            await tester.pumpAndSettle();
            await tester.tap(mes6);
            await tester.pumpAndSettle();
            expect(find.byKey(const Key('estimulacion_meses_folla')),
                findsNothing);
            tester
                .state<ScrollableState>(find.byType(Scrollable).first)
                .position
                .jumpTo(0);
            await tester.pumpAndSettle();
            expect(find.textContaining('Mes 6 ·'), findsOneWidget);

            // Desplazar para comprobar los 4 bloques y los 4 momentos de Pensamos.
            await tester.scrollUntilVisible(
              find.byKey(const Key('bloque_estimulacion_escoita')),
              350,
              scrollable: find.byType(Scrollable).first,
            );
            await tester.pumpAndSettle();
            expect(
              find.byKey(const Key('bloque_estimulacion_escoita')),
              findsOneWidget,
            );

            await tester.scrollUntilVisible(
              find.byKey(const Key('bloque_estimulacion_pensamos')),
              400,
              scrollable: find.byType(Scrollable).first,
            );
            await tester.pumpAndSettle();
            expect(
              find.byKey(const Key('bloque_estimulacion_pensamos')),
              findsOneWidget,
            );
            for (final k in ['predice', 'proba', 'compara', 'explica']) {
              await tester.scrollUntilVisible(
                find.byKey(ValueKey('estimulacion_momento_$k')),
                250,
                scrollable: find.byType(Scrollable).first,
              );
              expect(
                find.byKey(ValueKey('estimulacion_momento_$k')),
                findsOneWidget,
              );
            }
          },
        );
      }
    }

    testWidgets('0-2 mostra o proxecto e o momento Mira e nota sen preguntas',
        (tester) async {
      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.lightTheme,
          home: EstimulacionScreen(
            language: AppLanguage.gl,
            onLanguageChanged: (_) {},
            initialCursoId: 'curso_0_2',
            initialMes: 1,
          ),
        ),
      );
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('bloque_estimulacion_0_2')), findsOneWidget);
    });
  });

  group('Botón Oír amodo / Oír despacio na sección pide slow', () {
    for (final lang in AppLanguage.deInterfaz) {
      testWidgets('en ${lang.code}, preme slow nun momento de Pensamos',
          (tester) async {
        final plan = PlanEscoita.fromRaw(
          File('assets/content/escoita/plan_mensual.json').readAsStringSync(),
        );
        PlanEscoita.sembrar(plan);
        addTearDown(() => PlanEscoita.sembrar(null));

        final peza = plan.de('curso_2_3', 1)!;
        final pregunta = peza.pensamiento!.predice.preguntaEn;
        final rutaChild =
            voiceAssetPath(VoiceStyle.child, pregunta, AppLanguage.en);
        final rutaSlow =
            voiceAssetPath(VoiceStyle.slow, pregunta, AppLanguage.en);
        final bundle = _TestAssetBundle({rutaChild, rutaSlow});
        final audio = MockOfflineAudioService();
        addTearDown(audio.dispose);

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.lightTheme,
            home: DefaultAssetBundle(
              bundle: bundle,
              child: EstimulacionScreen(
                language: lang,
                onLanguageChanged: (_) {},
                audioService: audio,
                initialCursoId: 'curso_2_3',
                initialMes: 1,
              ),
            ),
          ),
        );
        await tester.pumpAndSettle();

        final cardPredice =
            find.byKey(const ValueKey('estimulacion_momento_predice'));
        await tester.scrollUntilVisible(
          cardPredice,
          350,
          scrollable: find.byType(Scrollable).first,
        );
        await tester.pumpAndSettle();

        final etiquetaLenta =
            lang == AppLanguage.gl ? 'Oír amodo' : 'Oír despacio';
        final botonLenta = find.descendant(
          of: cardPredice,
          matching: find.text(etiquetaLenta),
        );
        await tester.ensureVisible(botonLenta.first);
        await tester.tap(botonLenta.first);
        await tester.pumpAndSettle();

        expect(audio.currentAssetPath, rutaSlow);
      });
    }
  });

  group('Entradas principais en Na casa, Modo Aula e dentro da lección', () {
    testWidgets('Na casa (Hoxe e Explorar) e Modo Aula (Hoxe e Recursos)',
        (tester) async {
      final repo = ContentRepository();
      final store = CalendarioStore();
      await tester.runAsync(() async {
        await repo.loadCuentos();
        await repo.loadProgramaTpr();
        await repo.loadSteamUnits();
        await Proxectos02.cargar();
      });

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.lightTheme,
          home: HoxeFamiliasScreen(
            repository: repo,
            store: store,
            language: AppLanguage.gl,
            onLanguageChanged: (_) {},
            cursoId: 'curso_3_4',
            onCambiarCurso: (_) {},
          ),
        ),
      );
      await tester.pumpAndSettle();
      // F-20261120-2 / P10.3: una sola entrada arriba de Hoxe, sin bajar.
      expect(
          find.byKey(const Key('entrada_estimulacion_casa')), findsOneWidget);
      expect(
          tester
              .getTopLeft(find.byKey(const Key('entrada_estimulacion_casa')))
              .dy,
          lessThan(300));

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.lightTheme,
          home: ExplorarFamiliasScreen(
            repository: repo,
            language: AppLanguage.es,
            onLanguageChanged: (_) {},
            cursoId: 'curso_3_4',
            onCambiarCurso: (_) {},
            audioService: MockOfflineAudioService(),
          ),
        ),
      );
      await tester.pumpAndSettle();
      await tester.scrollUntilVisible(
        find.byKey(const ValueKey('explorar_estimulacion')),
        300,
        scrollable: find.byType(Scrollable).first,
      );
      expect(
          find.byKey(const ValueKey('explorar_estimulacion')), findsOneWidget);

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.lightTheme,
          home: HoxeDocentesScreen(
            repository: repo,
            language: AppLanguage.gl,
            onLanguageChanged: (_) {},
            cursoId: 'curso_3_4',
            onCambiarCurso: (_) {},
          ),
        ),
      );
      await tester.pumpAndSettle();
      // F-20261120-2 / P10.3: una sola entrada arriba de Hoxe del aula, sin bajar.
      expect(
          find.byKey(const Key('entrada_estimulacion_aula')), findsOneWidget);
      expect(
          tester
              .getTopLeft(find.byKey(const Key('entrada_estimulacion_aula')))
              .dy,
          lessThan(300));

      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.lightTheme,
          home: RecursosDocentesScreen(
            repository: repo,
            language: AppLanguage.es,
            onLanguageChanged: (_) {},
            cursoId: 'curso_3_4',
            audioService: MockOfflineAudioService(),
          ),
        ),
      );
      await tester.pumpAndSettle();
      await tester.scrollUntilVisible(
        find.byKey(const ValueKey('recurso_estimulacion')),
        300,
        scrollable: find.byType(Scrollable).first,
      );
      expect(
          find.byKey(const ValueKey('recurso_estimulacion')), findsOneWidget);
    });

    testWidgets('VistaPasoEscoita enlaza coa sección sen quitar pasos',
        (tester) async {
      final plan = PlanEscoita.fromRaw(
        File('assets/content/escoita/plan_mensual.json').readAsStringSync(),
      );
      final paso = PasoEscoita(semana: 1, peza: plan.de('curso_2_3', 1)!);
      await tester.pumpWidget(
        MaterialApp(
          theme: AppTheme.lightTheme,
          home: Scaffold(
            body: SingleChildScrollView(
              child: VistaPasoEscoita(
                paso: paso,
                lang: AppLanguage.gl,
                audioService: null,
              ),
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('paso_escoita_ver_seccion')), findsOneWidget);
      await tester.tap(find.byKey(const Key('paso_escoita_ver_seccion')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('estimulacion_screen')), findsOneWidget);
    });
  });

  group('O-20261130-1 · 4 seccións dende o asombro STEAM e iconas propias', () {
    setUp(() {
      PlanEscoita.sembrar(
        PlanEscoita.fromRaw(
          File('assets/content/escoita/plan_mensual.json').readAsStringSync(),
        ),
      );
    });

    test(
        '50 asombros STEAM, 50 pezas graduadas de xogo simbólico e 200 seccións',
        () {
      final steam = SteamDoMes.fromRaw(
        File(SteamDoMes.assetPath).readAsStringSync(),
      );
      final xogo = PlanXogoSimbolico.lido!;
      final secs = PlanSeccionsAsombro.lido!;

      expect(steam.experimentos, hasLength(50));
      for (final e in steam.experimentos) {
        expect(e.asombro, isNotNull, reason: e.id);
        expect(e.asombro!.gl.trim(), isNotEmpty, reason: e.id);
        expect(e.asombro!.es.trim(), isNotEmpty, reason: e.id);
      }

      expect(xogo.piezas, hasLength(50));
      expect(secs.entradas, hasLength(50));
      const cursos = [
        'curso_0_2',
        'curso_2_3',
        'curso_3_4',
        'curso_4_5',
        'curso_5_6',
      ];
      for (final c in cursos) {
        for (var mes = 1; mes <= 10; mes++) {
          final p = xogo.para(c, mes);
          expect(p, isNotNull, reason: '$c M$mes');
          expect(p!.fraseModelo.gl.trim(), isNotEmpty);
          expect(p.fraseModelo.es.trim(), isNotEmpty);
          if (c == 'curso_0_2') {
            expect(p.graduacion.es.toLowerCase(), contains('real'));
          } else if (c == 'curso_2_3') {
            expect(p.graduacion.es.toLowerCase(), contains('muñec'));
          } else if (c == 'curso_3_4') {
            expect(p.graduacion.es.toLowerCase(), contains('otro'));
          } else {
            expect(p.graduacion.es.toLowerCase(), contains('papel'));
          }

          final ent = secs.para(c, mes);
          expect(ent, isNotNull, reason: 'sec $c M$mes');
          expect(
            ent!.seccions.keys.toList(),
            ['imitacion', 'expresiva', 'receptiva', 'simbolico'],
          );
          for (final b in ent.seccions.values) {
            expect(b.steamId, p.steamId);
            expect(b.esperaAdulto.gl.trim(), isNotEmpty);
            expect(b.esperaAdulto.es.trim(), isNotEmpty);
          }
        }
      }
    });

    for (final lang in AppLanguage.deInterfaz) {
      for (final enAula in [false, true]) {
        for (final cursoId in ['curso_3_4', 'curso_0_2']) {
          testWidgets(
            '${lang.code} · ${enAula ? "Aula" : "Casa"} · $cursoId: 4 seccións en orde e todo o contido á escala 1.8',
            (tester) async {
              tester.view.physicalSize = const Size(360, 780);
              tester.view.devicePixelRatio = 1.0;
              addTearDown(tester.view.reset);

              final audio = MockOfflineAudioService();
              addTearDown(audio.dispose);

              await tester.pumpWidget(
                MediaQuery(
                  data: const MediaQueryData(
                    size: Size(360, 780),
                    textScaler: TextScaler.linear(1.8),
                  ),
                  child: MaterialApp(
                    theme:
                        enAula ? AppTheme.temaDocentes : AppTheme.temaFamilias,
                    home: EstimulacionScreen(
                      language: lang,
                      onLanguageChanged: (_) {},
                      audioService: audio,
                      initialCursoId: cursoId,
                      initialMes: 1,
                      enAula: enAula,
                    ),
                  ),
                ),
              );
              await tester.pumpAndSettle();
              expect(tester.takeException(), isNull);

              expect(
                find.byKey(const Key('estimulacion_asombro_mes')),
                findsOneWidget,
              );
              expect(
                find.byKey(const Key('estimulacion_seccions_grid')),
                findsOneWidget,
              );

              final gl = lang == AppLanguage.gl;
              final esperados = [
                ('imitacion', '1. Imitación', 'ico_est_imitacion'),
                (
                  'expresiva',
                  '2. Comunicación expresiva',
                  'ico_est_expresiva',
                ),
                (
                  'receptiva',
                  '3. Comunicación receptiva',
                  'ico_est_receptiva',
                ),
                (
                  'simbolico',
                  gl ? '4. Xogo simbólico' : '4. Juego simbólico',
                  'ico_est_simbolico',
                ),
              ];
              final pos = <Offset>[];
              for (final (clave, titulo, icono) in esperados) {
                final card =
                    find.byKey(ValueKey('estimulacion_seccion_card_$clave'));
                expect(card, findsOneWidget);
                expect(
                  find.descendant(of: card, matching: find.text(titulo)),
                  findsOneWidget,
                );
                final lamina = tester.widget<LaminaEscena>(
                  find.descendant(
                    of: card,
                    matching: find.byType(LaminaEscena),
                  ),
                );
                expect(lamina.clave, icono);
                pos.add(tester.getTopLeft(card));
                expect(
                  find.byKey(ValueKey('seccion_estimulacion_$clave')),
                  findsOneWidget,
                );
              }
              // Orde da cuadrícula 2x2: [0] arriba-esq, [1] arriba-der, [2] abaixo-esq, [3] abaixo-der.
              expect(pos[0].dx, lessThan(pos[1].dx));
              expect(pos[2].dx, lessThan(pos[3].dx));
              expect(pos[0].dy, lessThan(pos[2].dy));
              expect(pos[1].dy, lessThan(pos[3].dy));

              // Contido previo recolocado + novos bloques.
              if (cursoId == 'curso_0_2') {
                expect(
                  find.byKey(const Key('bloque_estimulacion_0_2')),
                  findsOneWidget,
                );
              } else {
                expect(
                  find.byKey(const Key('bloque_estimulacion_pensamos')),
                  findsOneWidget,
                );
                expect(
                  find.byKey(const Key('bloque_estimulacion_modelo')),
                  findsOneWidget,
                );
                expect(
                  find.byKey(const Key('bloque_estimulacion_progresion')),
                  findsOneWidget,
                );
                expect(
                  find.byKey(const Key('bloque_estimulacion_escoita')),
                  findsOneWidget,
                );
              }
              expect(
                find.byKey(const Key('bloque_estimulacion_ra')),
                findsOneWidget,
              );
              expect(
                find.byKey(const Key('bloque_estimulacion_ordes_tpr')),
                findsOneWidget,
              );
              expect(
                find.byKey(const Key('bloque_estimulacion_simbolico')),
                findsOneWidget,
              );

              // O-20261202-2: tocar un camino entra en su contenido, en su
              // pantalla; al volver siguen las cuatro.
              final btnSimb = find.byKey(
                const ValueKey('estimulacion_seccion_card_simbolico'),
              );
              await tester.ensureVisible(btnSimb);
              await tester.pumpAndSettle();
              await tester.tap(btnSimb);
              await tester.pumpAndSettle();
              final pantalla = find.byKey(
                  const ValueKey('estimulacion_seccion_pantalla_simbolico'));
              expect(pantalla, findsOneWidget);
              expect(
                find.descendant(
                    of: pantalla,
                    matching: find.byKey(
                        const ValueKey('seccion_estimulacion_simbolico'))),
                findsOneWidget,
              );
              tester.state<NavigatorState>(find.byType(Navigator).first).pop();
              await tester.pumpAndSettle();
              expect(
                find.byKey(const ValueKey('seccion_estimulacion_imitacion')),
                findsOneWidget,
              );
              expect(tester.takeException(), isNull);
            },
          );
        }
      }
    }

    testWidgets(
      'Explorar (11) e Recursos (16) pintan láminas ico_* propias sen Icons.* de módulo',
      (tester) async {
        final repo = ContentRepository();
        await tester.runAsync(() async {
          await repo.loadCuentos();
          await repo.loadProgramaTpr();
          await repo.loadSteamUnits();
        });

        await tester.pumpWidget(
          MaterialApp(
            theme: AppTheme.temaFamilias,
            home: ExplorarFamiliasScreen(
              repository: repo,
              language: AppLanguage.gl,
              onLanguageChanged: (_) {},
              cursoId: 'curso_3_4',
              onCambiarCurso: (_) {},
              audioService: MockOfflineAudioService(),
            ),
          ),
        );
        await tester.pumpAndSettle();

        const clavesExplorar = [
          'explorar_contos',
          'explorar_ingles',
          'explorar_movemento',
          'explorar_ler',
          'explorar_laminas',
          'explorar_ciencia',
          'explorar_contos_dialogados',
          'explorar_xogos_escoita',
          'explorar_steam_do_ano',
          'explorar_estimulacion',
          'explorar_ra',
        ];
        for (final k in clavesExplorar) {
          final tile = find.byKey(ValueKey(k));
          await tester.scrollUntilVisible(
            tile,
            250,
            scrollable: find.byType(Scrollable).first,
          );
          expect(tile, findsOneWidget);
          final lam = tester.widget<LaminaEscena>(
            find.descendant(of: tile, matching: find.byType(LaminaEscena)),
          );
          expect(lam.clave, startsWith('ico_'));
          expect(
            find.descendant(of: tile, matching: find.byType(Icon)),
            findsNothing,
          );
        }

        await tester.pumpWidget(
          MaterialApp(
            key: const ValueKey('app_recursos'),
            theme: AppTheme.temaDocentes,
            home: RecursosDocentesScreen(
              repository: repo,
              language: AppLanguage.es,
              onLanguageChanged: (_) {},
              cursoId: 'curso_3_4',
              audioService: MockOfflineAudioService(),
            ),
          ),
        );
        await tester.pumpAndSettle();
        expect(find.byKey(const Key('recursos_docentes')), findsOneWidget);

        const clavesRecursos = [
          'recurso_asembleas',
          'recurso_dinamicas',
          'recurso_cancions',
          'recurso_ciencia',
          'recurso_contos_dialogados',
          'recurso_steam_do_ano',
          'recurso_estimulacion',
          'recurso_ra',
          'recurso_programacion',
          'recurso_palabras',
          'recurso_repaso',
          'recurso_escoita',
          'recurso_colocacions',
          'recurso_sons',
          'recurso_vocabulario',
          'recurso_estratexias',
        ];
        for (final k in clavesRecursos) {
          final fila = find.byKey(ValueKey(k));
          if (fila.evaluate().isEmpty) {
            await tester.scrollUntilVisible(
              fila,
              150,
              scrollable: find.byType(Scrollable).first,
            );
          }
          expect(fila, findsOneWidget, reason: 'Falta $k');
          final lam = tester.widget<LaminaEscena>(
            find.descendant(of: fila, matching: find.byType(LaminaEscena)),
          );
          expect(lam.clave, startsWith('ico_'));
          // O único Icon nunha FilaPortal debe ser a frecha de navegación.
          final iconas = tester
              .widgetList<Icon>(
                find.descendant(of: fila, matching: find.byType(Icon)),
              )
              .toList();
          expect(iconas.map((i) => i.icon).toList(),
              [Icons.chevron_right_rounded]);
        }
      },
    );
  });

  // O-20261201-1: la cuadrícula de las cuatro secciones va justo debajo de la
  // tarjeta del asombro, antes de «Pensamos», y la cabecera las nombra.
  group('O-20261201-1 · secciones arriba y cabecera que las nombra', () {
    for (final lang in AppLanguage.deInterfaz) {
      for (final enAula in [false, true]) {
        testWidgets(
            '${lang.code} · ${enAula ? "Modo Aula" : "Na casa"}: cuadrícula antes de Pensamos',
            (tester) async {
          tester.view.physicalSize = const Size(360, 780);
          tester.view.devicePixelRatio = 1.0;
          addTearDown(tester.view.reset);
          final audio = MockOfflineAudioService();
          addTearDown(audio.dispose);
          await tester.pumpWidget(MaterialApp(
            theme: AppTheme.lightTheme,
            home: EstimulacionScreen(
              language: lang,
              onLanguageChanged: (_) {},
              audioService: audio,
              initialCursoId: 'curso_3_4',
              initialMes: 1,
              enAula: enAula,
            ),
          ));
          await tester.pumpAndSettle();

          final j = jsonDecode(
              File('assets/content/escoita/estimulacion_ui.json')
                  .readAsStringSync()) as Map<String, dynamic>;
          final sub = ((j[enAula ? 'subtitulo_aula' : 'subtitulo_casa']
                  as Map<String, dynamic>)[lang.code] as String)
              .toLowerCase();
          // Y es esa la que se ve en la cabecera.
          expect(
              find.textContaining(
                  (j[enAula ? 'subtitulo_aula' : 'subtitulo_casa']
                      as Map<String, dynamic>)[lang.code] as String),
              findsWidgets);
          final nomes = lang == AppLanguage.gl
              ? [
                  'imitación',
                  'comunicación expresiva',
                  'comunicación receptiva',
                  'xogo simbólico',
                  'asombro'
                ]
              : [
                  'imitación',
                  'comunicación expresiva',
                  'comunicación receptiva',
                  'juego simbólico',
                  'asombro'
                ];
          for (final n in nomes) {
            expect(sub.contains(n), isTrue,
                reason: 'la cabecera no nombra «$n»');
          }

          final banner = find.byKey(const Key('estimulacion_steam_banner'));
          final card =
              find.byKey(const ValueKey('estimulacion_seccion_card_imitacion'));
          final pensamos = find.byKey(const Key('tarxeta_pensamos_asombro'));
          await tester.scrollUntilVisible(card, 300,
              scrollable: find.byType(Scrollable).first);
          await tester.pumpAndSettle();
          expect(
              find.descendant(
                  of: banner,
                  matching:
                      find.byKey(const Key('bloque_estimulacion_pensamos'))),
              findsNothing,
              reason: 'Pensamos ya no va dentro de la tarjeta del asombro');
          await tester.scrollUntilVisible(pensamos, 400,
              scrollable: find.byType(Scrollable).first);
          await tester.pumpAndSettle();
          expect(
              find.descendant(
                  of: pensamos,
                  matching:
                      find.byKey(const Key('bloque_estimulacion_pensamos'))),
              findsOneWidget);
          final scroll = tester
              .state<ScrollableState>(find.byType(Scrollable).first)
              .position;
          scroll.jumpTo(0);
          await tester.pumpAndSettle();
          await tester.scrollUntilVisible(card, 300,
              scrollable: find.byType(Scrollable).first);
          await tester.pumpAndSettle();
          final offCard = scroll.pixels + tester.getTopLeft(card).dy;
          await tester.scrollUntilVisible(pensamos, 400,
              scrollable: find.byType(Scrollable).first);
          await tester.pumpAndSettle();
          final offPensamos = scroll.pixels + tester.getTopLeft(pensamos).dy;
          expect(offCard, lessThan(offPensamos),
              reason: 'la cuadrícula tiene que ir antes que Pensamos');
        });
      }
    }
  });

  // F-20261201-1 (O-20261201-5): al abrir la pantalla en un móvil de 360×780
  // se ve ya la tarjeta del asombro del mes; nada la empuja fuera.
  group('O-20261201-5 · os catro camiños vense sen desprazar e logo o asombro',
      () {
    // Con las fuentes reales (regla 1c): con la de relleno, más ancha, el
    // test mediría otra app.
    setUpAll(Pasarela.cargarFontes);
    for (final lang in AppLanguage.deInterfaz) {
      for (final enAula in [false, true]) {
        testWidgets(
            '${lang.code} · ${enAula ? "Modo Aula" : "Na casa"}: os catro camiños na primeira pantalla',
            (tester) async {
          tester.view.physicalSize = const Size(360, 780);
          tester.view.devicePixelRatio = 1.0;
          addTearDown(tester.view.reset);
          final audio = MockOfflineAudioService();
          addTearDown(audio.dispose);
          await tester.pumpWidget(MaterialApp(
            theme: AppTheme.lightTheme,
            home: EstimulacionScreen(
              language: lang,
              onLanguageChanged: (_) {},
              audioService: audio,
              initialCursoId: 'curso_3_4',
              initialMes: 1,
              enAula: enAula,
            ),
          ));
          await tester.pumpAndSettle();
          expect(find.byKey(const ValueKey('estimulacion_mes_1')), findsNothing,
              reason: 'sin rejilla de meses na cabeceira');
          // Frank: «tiene que empezar con los cuatro caminos y luego el
          // asombro del mes».
          final camino =
              find.byKey(const ValueKey('estimulacion_seccion_card_imitacion'));
          final banner = find.byKey(const Key('estimulacion_steam_banner'));
          expect(camino, findsOneWidget);
          expect(banner, findsOneWidget);
          expect(tester.getTopLeft(camino).dy, lessThan(780 - 120),
              reason: 'os catro camiños teñen que verse sen desprazar');
          expect(tester.getTopLeft(banner).dy,
              greaterThan(tester.getTopLeft(camino).dy),
              reason: 'o asombro do mes vai despois dos catro camiños');
        });
      }
    }
  });

  // F-20261202-2 (O-20261202-2): cada tarjeta de los cuatro caminos entra en
  // su contenido; tocarla no puede quedarse en marcarla.
  group('O-20261202-2 · cada camiño entra no seu contido', () {
    setUpAll(Pasarela.cargarFontes);
    // Si la pantalla se abre con una sección elegida (initialSeccion), el
    // botón «Todas las secciones» vuelve a mostrar las cuatro.
    testWidgets('initialSeccion e «todas as seccións» volve ás catro',
        (tester) async {
      final audio = MockOfflineAudioService();
      addTearDown(audio.dispose);
      await tester.pumpWidget(MaterialApp(
        theme: AppTheme.lightTheme,
        home: EstimulacionScreen(
          language: AppLanguage.es,
          onLanguageChanged: (_) {},
          audioService: audio,
          initialCursoId: 'curso_3_4',
          initialMes: 1,
          initialSeccion: 'simbolico',
        ),
      ));
      await tester.pumpAndSettle();
      expect(find.byKey(const ValueKey('seccion_estimulacion_imitacion')),
          findsNothing);
      final todas = find.byKey(const Key('estimulacion_todas_seccions'));
      await tester.ensureVisible(todas);
      await tester.pumpAndSettle();
      await tester.tap(todas);
      await tester.pumpAndSettle();
      for (final clave in [
        'imitacion',
        'expresiva',
        'receptiva',
        'simbolico'
      ]) {
        expect(
            find.byKey(ValueKey('seccion_estimulacion_$clave')), findsOneWidget,
            reason: clave);
      }
    });
    for (final lang in AppLanguage.deInterfaz) {
      for (final enAula in [false, true]) {
        testWidgets(
            '${lang.code} · ${enAula ? "Modo Aula" : "Na casa"}: as catro tarxetas abren a súa sección',
            (tester) async {
          tester.view.physicalSize = const Size(360, 780);
          tester.view.devicePixelRatio = 1.0;
          addTearDown(tester.view.reset);
          final audio = MockOfflineAudioService();
          addTearDown(audio.dispose);
          await tester.pumpWidget(MaterialApp(
            theme: AppTheme.lightTheme,
            home: EstimulacionScreen(
              language: lang,
              onLanguageChanged: (_) {},
              audioService: audio,
              initialCursoId: 'curso_3_4',
              initialMes: 1,
              enAula: enAula,
            ),
          ));
          await tester.pumpAndSettle();
          for (final clave in [
            'imitacion',
            'expresiva',
            'receptiva',
            'simbolico'
          ]) {
            final tarxeta =
                find.byKey(ValueKey('estimulacion_seccion_card_$clave'));
            await tester.ensureVisible(tarxeta);
            await tester.pumpAndSettle();
            await tester.tap(tarxeta);
            await tester.pumpAndSettle();
            final pantalla =
                find.byKey(ValueKey('estimulacion_seccion_pantalla_$clave'));
            expect(pantalla, findsOneWidget, reason: '$clave non abre nada');
            final contido = find.descendant(
                of: pantalla,
                matching: find.byKey(ValueKey('seccion_estimulacion_$clave')));
            expect(contido, findsOneWidget, reason: clave);
            expect(tester.getTopLeft(contido).dy, lessThan(780 - 200),
                reason: '$clave: o contido vese ao entrar');
            tester.state<NavigatorState>(find.byType(Navigator).first).pop();
            await tester.pumpAndSettle();
          }
        });
      }
    }
  });
}
