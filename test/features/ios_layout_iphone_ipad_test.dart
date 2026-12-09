import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/offline_audio_service.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/calendario_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/repositories/content_repository.dart';
import 'package:descubre_con_lua/features/bienvenida/welcome_screen.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/criancas/rexistro_crianza_screen.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/features/premios/premios_repository.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  const sizes = <(String, Size)>[
    ('iPhone 390x844', Size(390, 844)),
    ('iPad 820x1180', Size(820, 1180)),
  ];

  Future<void> comprobarSenDesborde(
    WidgetTester tester, {
    required Size size,
    required Widget child,
    VoidCallback? extraChecks,
  }) async {
    final overflows = <FlutterErrorDetails>[];
    final oldHandler = FlutterError.onError;
    FlutterError.onError = (details) {
      if (details.exceptionAsString().contains('overflowed') ||
          details.exceptionAsString().contains('OVERFLOWING')) {
        overflows.add(details);
      } else {
        oldHandler?.call(details);
      }
    };
    addTearDown(() => FlutterError.onError = oldHandler);

    await tester.binding.setSurfaceSize(size);
    addTearDown(() => tester.binding.setSurfaceSize(null));

    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.lightTheme,
        home: MediaQuery(
          data: MediaQueryData(
            size: size,
            padding: const EdgeInsets.only(top: 59, bottom: 34),
          ),
          child: child,
        ),
      ),
    );
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 120)),
    );
    await tester.pump();
    await tester.pumpAndSettle();

    expect(overflows, isEmpty);
    extraChecks?.call();
  }

  group('T5 · Disposición iPhone (390x844) e iPad (820x1180) en gl y es', () {
    for (final (label, size) in sizes) {
      for (final lang in [AppLanguage.gl, AppLanguage.es]) {
        testWidgets('WelcomeScreen ($label, ${lang.name})', (tester) async {
          await comprobarSenDesborde(
            tester,
            size: size,
            child: WelcomeScreen(
              currentLanguage: lang,
              onToggleLanguage: () {},
              onLanguageChanged: (_) {},
              onCasa: () {},
              onEscola: () {},
              onShowCredits: () {},
            ),
            extraChecks: () {
              final casaRect = tester.getRect(
                find.byKey(const Key('inicio_na_casa')),
              );
              final escolaRect = tester.getRect(
                find.byKey(const Key('inicio_na_escola')),
              );
              expect(casaRect.width, lessThanOrEqualTo(600));
              expect(escolaRect.width, lessThanOrEqualTo(600));
            },
          );
        });

        testWidgets(
          'RexistroCrianzaScreen ($label, ${lang.name})',
          (tester) async {
            final store = CriancasStore();
            await comprobarSenDesborde(
              tester,
              size: size,
              child: RexistroCrianzaScreen(
                store: store,
                language: lang,
                onLanguageChanged: (_) {},
                primeira: true,
              ),
              extraChecks: () {},
            );
            await tester.scrollUntilVisible(
              find.byKey(const Key('rexistro_privacidade')),
              200,
              scrollable: find.byType(Scrollable).first,
            );
            final privRect = tester.getRect(
              find.byKey(const Key('rexistro_privacidade')),
            );
            expect(privRect.width, lessThanOrEqualTo(640));
          },
        );

        testWidgets(
          'HoxeDocentesScreen ($label, ${lang.name})',
          (tester) async {
            final repo = ContentRepository();
            await tester.runAsync(() async {
              await repo.initialize();
              await repo.loadProgramaTpr();
            });
            await comprobarSenDesborde(
              tester,
              size: size,
              child: HoxeDocentesScreen(
                repository: repo,
                premios: PremiosRepository(),
                calendario: CalendarioStore(),
                language: lang,
                onLanguageChanged: (_) {},
                cursoId: 'curso_0_2',
                onCambiarCurso: (_) {},
                audioService: MockOfflineAudioService(),
                onIrACalendario: () {},
              ),
              extraChecks: () {
                final titRect = tester.getRect(
                  find.byKey(const Key('hoxe_aula_titulo')),
                );
                expect(titRect.width, lessThanOrEqualTo(640));
              },
            );
          },
        );
      }
    }
  });
}
