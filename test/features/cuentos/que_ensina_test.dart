import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/conto_dialogado_model.dart';
import 'package:descubre_con_lua/data/models/microcuento_model.dart';
import 'package:descubre_con_lua/features/cuentos/views/contos_dialogados_screen.dart';
import 'package:descubre_con_lua/features/cuentos/views/microcuento_screen.dart';

/// Los cuentos cortos dicen lo que enseñan en la primera lámina, en la lengua
/// elegida, y los que no lo traen no dejan un hueco.
void main() {
  const ensina = {
    'gl': 'Se esperamos xuntos, o medo encolle.',
    'es': 'Si esperamos juntos, el miedo encoge.',
  };

  Map<String, dynamic> micro() =>
      jsonDecode(File('assets/content/unidades_mes/curso_2_3/unidade.10.json')
          .readAsStringSync())['microcuento'] as Map<String, dynamic>;
  Map<String, dynamic> his() {
    final d = jsonDecode(
        File('assets/content/biblioteca/his_a.json').readAsStringSync());
    final lista =
        d is List ? d : (d as Map).values.firstWhere((v) => v is List) as List;
    return Map<String, dynamic>.from(lista.first as Map);
  }

  Future<void> pon(WidgetTester tester, Widget pantalla) async {
    tester.view.physicalSize = const Size(360, 640);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(MaterialApp(
        key: UniqueKey(), theme: AppTheme.lightTheme, home: pantalla));
    await tester.pumpAndSettle();
  }

  for (final lang in AppLanguage.deInterfaz) {
    testWidgets('${lang.code}: sae na primeira lámina e só nela',
        (tester) async {
      final texto = find.text(ensina[lang.code]!);
      await pon(
          tester,
          MicrocuentoScreen(
            microcuento: Microcuento.fromJson({...micro(), 'ensina': ensina}),
            modo: ModoMicrocuento.casa,
            rexistro: null,
            language: lang,
          ));
      expect(texto, findsOneWidget);
      await tester.tap(find.text('Seguinte').evaluate().isEmpty
          ? find.text('Siguiente')
          : find.text('Seguinte'));
      await tester.pumpAndSettle();
      expect(texto, findsNothing);

      await pon(
          tester,
          ContoDialogadoScreen(
            conto: ContoDialogado.fromJson({...his(), 'ensina': ensina}),
            language: lang,
          ));
      expect(texto, findsOneWidget);
    });
  }

  testWidgets('sen esa liña, non queda un recadro baleiro', (tester) async {
    await pon(
        tester,
        MicrocuentoScreen(
          microcuento: Microcuento.fromJson({...micro()}..remove('ensina')),
          modo: ModoMicrocuento.casa,
          rexistro: null,
          language: AppLanguage.es,
        ));
    expect(find.byKey(const ValueKey('microcuento_que_ensina')), findsNothing);
  });
}
