@Tags(['capturas'])
library;

import 'dart:convert';
import 'dart:io';
import 'dart:ui' as ui;

import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/cuento_model.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/cuentos/views/cuento_viewer_screen.dart';
import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

/// CONTOS=lista de números, LINGUA=es|gl, SAIDA=carpeta.
void main() {
  final env = Platform.environment;
  setUpAll(() async {
    final iconos = File('${env['FLUTTER_ROOT'] ?? '/root/sdk/flutter'}'
        '/bin/cache/artifacts/material_fonts/MaterialIcons-Regular.otf');
    for (final e in {
      'PlusJakartaSans': ['Regular', 'SemiBold', 'Bold', 'ExtraBold']
          .map((p) => 'assets/fonts/PlusJakartaSans-$p.ttf'),
      'Newsreader': ['Medium', 'SemiBold', 'MediumItalic']
          .map((p) => 'assets/fonts/Newsreader-$p.ttf'),
      'Fredoka': ['SemiBold', 'Bold'].map((p) => 'assets/fonts/Fredoka-$p.ttf'),
      'MaterialIcons': [iconos.path],
    }.entries) {
      final l = FontLoader(e.key);
      for (final p in e.value) {
        l.addFont(File(p).readAsBytes().then((b) => ByteData.view(b.buffer)));
      }
      await l.load();
    }
  });

  final quero = (env['CONTOS'] ?? '').split(',').toSet();
  final lang = env['LINGUA'] == 'gl' ? AppLanguage.gl : AppLanguage.es;
  final contos = (jsonDecode(
          File('assets/content/cuentos/historias_progresivas.json')
              .readAsStringSync()) as List)
      .map((e) => Cuento.fromJson(Map<String, dynamic>.from(e as Map)))
      .where((c) => c.ensina != null && quero.contains(c.id.substring(6, 9)))
      .toList();

  for (final c in contos) {
    testWidgets('${c.id} ${lang.code}', (tester) async {
      CuentoViewerScreen.pregarExplicacion();
      final programa = await tester.runAsync(() =>
          ProgramaTpr.cargar(stringLoader: (p) => File(p).readAsString()));
      tester.view.physicalSize = const Size(412, 915);
      tester.view.devicePixelRatio = 1.0;
      final clave = GlobalKey();
      await tester.pumpWidget(RepaintBoundary(
          key: clave,
          child: MaterialApp(
            debugShowCheckedModeBanner: false,
            theme: AppTheme.temaFamilias,
            home: CuentoViewerScreen(
              cuento: c,
              language: lang,
              semanaTpr: programa!
                  .curso(c.cursoId)!
                  .semanaPorOrden(c.mesNumero, c.semanaSugerida!),
            ),
          )));
      for (final p in c.paginas) {
        for (var i = 0; i < 6; i++) {
          await tester.runAsync(
              () => Future<void>.delayed(const Duration(milliseconds: 15)));
          await tester.pump(const Duration(milliseconds: 120));
        }
        await tester.runAsync(() async {
          final b = clave.currentContext!.findRenderObject()!
              as RenderRepaintBoundary;
          final img = await b.toImage(pixelRatio: 1);
          final d = await img.toByteData(format: ui.ImageByteFormat.png);
          File('${env['SAIDA']}/${c.id.substring(6, 9)}_${lang.code}_${p.numero}.png')
              .writeAsBytesSync(Uint8List.view(d!.buffer));
        });
        if (p.numero < c.paginas.length) {
          await tester.tap(find.byKey(const ValueKey('conto_seguinte')));
          await tester.pumpAndSettle();
        }
      }
      await tester.pumpWidget(const SizedBox());
      tester.view.reset();
    });
  }
}
