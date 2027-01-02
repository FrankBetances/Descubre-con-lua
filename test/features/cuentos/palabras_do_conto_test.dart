import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/cuento_model.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/features/cuentos/views/cuento_viewer_screen.dart';
import 'package:descubre_con_lua/features/cuentos/widgets/palabras_do_conto.dart';

/// Que o conto da semana e as palabras do día vaian da man.
///
/// Frank: «no tiene sentido un cuento que no tenga las palabras del dia». O
/// conto de cada semana leva as vinte palabras da súa semana; estes tests
/// comproban que o visor as atopa, que marca as de hoxe e que leva a docente
/// á páxina onde está cada unha. Co contido REAL, non cun inventado.
void main() {
  late ProgramaTpr programa;
  late List<Cuento> semanais;
  late List<Cuento> banco;

  /// Os mesmos contos sen misións nin «que ensina»: a cabeceira das palabras é
  /// para os que non as levan, e os 200 da semana xa as levan todos.
  late List<Cuento> senMisions;

  setUpAll(() async {
    // Do disco AQUÍ, non dentro de testWidgets: alí o reloxo é falso e unha
    // lectura de disco de verdade non remata.
    programa = await ProgramaTpr.cargar(
      stringLoader: (path) => File(path).readAsString(),
    );
    List<Cuento> ler(String ruta) =>
        (jsonDecode(File(ruta).readAsStringSync()) as List)
            .map((e) => Cuento.fromJson(Map<String, dynamic>.from(e as Map)))
            .toList();
    semanais = ler('assets/content/cuentos/historias_progresivas.json')
        .where((c) => c.paginas.any((p) => p.palabras.isNotEmpty))
        .toList();
    senMisions = (jsonDecode(
            File('assets/content/cuentos/historias_progresivas.json')
                .readAsStringSync()) as List)
        .map((e) => Cuento.fromJson(Map<String, dynamic>.from(e as Map)
          ..remove('misions')
          ..remove('ensina')))
        .where((c) => c.paginas.any((p) => p.palabras.isNotEmpty))
        .toList();
    banco = ler('assets/content/cuentos/banco100_cuentos.json');
  });

  SemanaTpr semanaDe(Cuento c) => programa
      .curso(c.cursoId)!
      .semanaPorOrden(c.mesNumero, c.semanaSugerida!)!;

  test('o texto pártese polas comiñas inglesas, coas comiñas dentro', () {
    final t = PalabrasNoConto.trozos('Di “Hello!” e “Bye”.');
    expect(t.map((x) => x.texto), ['Di ', '“Hello!”', ' e ', '“Bye”', '.']);
    expect(t.map((x) => x.ingles), [false, true, false, true, false]);
    expect(PalabrasNoConto.trozos('Sen inglés.').single.ingles, isFalse);
    expect(PalabrasNoConto.clave(' Bee rhymes with tree! '),
        'bee rhymes with tree');
    expect(PalabrasNoConto.clave('I think so because…'), 'i think so because');
    expect(PalabrasNoConto.clave('How would you feel if...?'),
        'how would you feel if');
  });

  test(
      'os 200 contos da semana levan as súas palabras, e cada día atopa as '
      'súas', () {
    expect(semanais, hasLength(200));
    for (final c in semanais) {
      final semana = semanaDe(c);
      expect(PalabrasNoConto(cuento: c, semana: semana).conPaxina(), isNotEmpty,
          reason: '${c.id}: a semana trae palabras no conto');
      for (var d = 1; d <= 5; d++) {
        expect(PalabrasNoConto(cuento: c, semana: semana, dia: d).conPaxina(),
            isNotEmpty,
            reason: '${c.id}, día $d: palabras atopadas no conto');
      }

      for (final p in c.paginas) {
        // O refeito pode ter páxinas sen inglés (O-20270101-2).
        expect(p.palabras.length, inInclusiveRange(c.ensina == null ? 1 : 0, 4),
            reason: '${c.id} p${p.numero}');
        for (final lang in [AppLanguage.gl, AppLanguage.es]) {
          final ingles = PalabrasNoConto.trozos(p.texto.resolve(lang))
              .where((t) => t.ingles)
              .map((t) => PalabrasNoConto.clave(
                  t.texto.substring(1, t.texto.length - 1)))
              .toSet();
          expect(ingles, p.palabras.map(PalabrasNoConto.clave).toSet(),
              reason: '${c.id} p${p.numero} ${lang.code}: o inglés do texto '
                  'é o declarado na páxina');
        }
      }
    }
  });

  // As pastillas da cabeceira, unha por palabra: levan a chave
  // «ir_a_paxina_<palabra>».
  final pastillas = find.byWidgetPredicate((w) =>
      w.key is ValueKey<String> &&
      (w.key as ValueKey<String>).value.startsWith('ir_a_paxina_'));

  // Quen abre estes contos xa viu «Como funciona» unha vez: aquí mírase a
  // cabeceira das palabras, que coa explicación aberta queda máis abaixo.
  setUp(CuentoViewerScreen.pregarExplicacion);
  tearDown(CuentoViewerScreen.despregarExplicacion);

  Future<void> abrir(WidgetTester tester, Widget pantalla) async {
    tester.view.physicalSize = const Size(400, 900);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(
      MaterialApp(theme: AppTheme.lightTheme, home: pantalla),
    );
    await tester.pumpAndSettle();
  }

  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    final isGl = lang == AppLanguage.gl;

    testWidgets(
        'aberto dende o día (${lang.code}): as palabras de hoxe, a súa páxina e '
        'a súa marca', (tester) async {
      // Escollemos un conto no que o día 1 ten coincidencias directas coa
      // semana para probar tamén a marca «Hoxe» / «Hoy».
      late Cuento c;
      late SemanaTpr semana;
      late List<({TprWord palabra, int paxina})> deHoxe;
      var atopado = false;
      for (final cand in senMisions) {
        final s = semanaDe(cand);
        final pnc = PalabrasNoConto(cuento: cand, semana: s, dia: 1);
        final lista = pnc.conPaxina();
        if (lista.isNotEmpty &&
            lista.length <= WeeklyTprScheduler.palabrasPorDia &&
            pnc.eDeHoxe(lista.first.palabra.en)) {
          c = cand;
          semana = s;
          deHoxe = lista;
          atopado = true;
          break;
        }
      }
      expect(atopado, isTrue);

      await abrir(
        tester,
        CuentoViewerScreen(
          cuento: c,
          language: lang,
          audioService: MockOfflineAudioService(),
          semanaTpr: semana,
          dia: 1,
        ),
      );

      expect(find.byKey(const Key('palabras_do_conto')), findsOneWidget);
      expect(
          find.text(isGl
              ? 'AS ${deHoxe.length} PALABRAS DE HOXE ESTÁN NESTE CONTO'
              : 'LAS ${deHoxe.length} PALABRAS DE HOY ESTÁN EN ESTE CUENTO'),
          findsOneWidget);
      for (final item in deHoxe) {
        expect(find.byKey(ValueKey('ir_a_paxina_${item.palabra.en}')),
            findsOneWidget);
      }

      // Tocar unha leva á páxina onde está, e a vista vai con ela.
      final escollida = deHoxe.first;
      final chip = find.byKey(ValueKey('ir_a_paxina_${escollida.palabra.en}'));
      final cabeceira = find.byKey(const Key('palabras_do_conto'));
      expect(tester.getTopLeft(cabeceira).dy, greaterThan(0));
      await tester.tap(chip);
      await tester.pumpAndSettle();
      expect(find.text('${escollida.paxina} / ${c.paginas.length}'),
          findsOneWidget);
      expect(tester.getTopLeft(cabeceira).dy, lessThan(0),
          reason: 'despois do salto vese a páxina, non a cabeceira');

      // Na páxina: a palabra coa súa voz, o seu significado e a marca de hoxe.
      final daPaxina = find.byKey(const Key('palabras_da_paxina'));
      await tester.ensureVisible(daPaxina);
      expect(
          find.descendant(
              of: daPaxina, matching: find.text(escollida.palabra.en)),
          findsOneWidget);
      expect(
          find.descendant(
              of: daPaxina,
              matching: find.textContaining(escollida.palabra.significado(lang),
                  findRichText: true)),
          findsWidgets);
      expect(
          find.descendant(
              of: daPaxina, matching: find.text(isGl ? 'Hoxe' : 'Hoy')),
          findsWidgets);
    });

    testWidgets(
        'dende a biblioteca (${lang.code}): as palabras da semana, pechadas ata '
        'que se pide', (tester) async {
      // Un conto coas palabras de toda a semana na primeira páxina.
      final base = (jsonDecode(
                  File('assets/content/cuentos/historias_progresivas.json')
                      .readAsStringSync()) as List)
              .firstWhere((e) => (e as Map)['id'] == senMisions.first.id)
          as Map<String, dynamic>;
      final daSemana = semanaDe(senMisions.first).palabras;
      (base['paginas'] as List).first['palabras'] = [
        for (final p in daSemana) p.en
      ];
      final c = Cuento.fromJson(base
        ..remove('misions')
        ..remove('ensina'));
      final semana = semanaDe(c);
      final total =
          PalabrasNoConto(cuento: c, semana: semana).conPaxina().length;
      expect(total, greaterThan(WeeklyTprScheduler.palabrasPorDia));
      await abrir(
        tester,
        CuentoViewerScreen(
          cuento: c,
          language: lang,
          audioService: MockOfflineAudioService(),
          semanaTpr: semana,
        ),
      );

      expect(
          find.text(isGl
              ? 'AS $total PALABRAS DA SEMANA ESTÁN NESTE CONTO'
              : 'LAS $total PALABRAS DE LA SEMANA ESTÁN EN ESTE CUENTO'),
          findsOneWidget);
      // Moitas pastillas taparían o conto: empezan pechadas.
      expect(pastillas, findsNothing);
      await tester.tap(find.byKey(const Key('palabras_do_conto_abrir')));
      await tester.pumpAndSettle();
      expect(pastillas, findsNWidgets(total));
      // Sen día non hai «hoxe».
      expect(find.text(isGl ? 'Hoxe' : 'Hoy'), findsNothing);
    });
  }

  for (final escala in [1.0, 1.8]) {
    testWidgets(
        'a cabeceira non corta a frase máis longa dos contos (a escala $escala)',
        (tester) async {
      Cuento? achado;
      var longa = '';
      for (final conto in senMisions) {
        final semana = semanaDe(conto);
        for (final item
            in PalabrasNoConto(cuento: conto, semana: semana).conPaxina()) {
          if (item.palabra.en.length > longa.length) {
            achado = conto;
            longa = item.palabra.en;
          }
        }
      }
      final c = achado!;
      final semana = semanaDe(c);
      tester.view.physicalSize = const Size(360, 780);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);
      await tester.pumpWidget(MaterialApp(
        theme: AppTheme.lightTheme,
        builder: (context, child) => MediaQuery(
          data: MediaQuery.of(context)
              .copyWith(textScaler: TextScaler.linear(escala)),
          child: child!,
        ),
        home: CuentoViewerScreen(
          cuento: c,
          language: AppLanguage.es,
          audioService: MockOfflineAudioService(),
          semanaTpr: semana,
        ),
      ));
      await tester.pumpAndSettle();

      // Abrimos a cabeceira para amosar todas as pastillas do conto.
      if (find.byKey(ValueKey('ir_a_paxina_$longa')).evaluate().isEmpty) {
        final abrirBtn = find.byKey(const Key('palabras_do_conto_abrir'));
        await tester.ensureVisible(abrirBtn);
        await tester.pumpAndSettle();
        await tester.tap(abrirBtn);
        await tester.pumpAndSettle();
      }

      final item = PalabrasNoConto(cuento: c, semana: semana)
          .conPaxina()
          .firstWhere((i) => i.palabra.en == longa);
      final etiqueta = find.text('$longa · pág. ${item.paxina}');
      expect(etiqueta, findsOneWidget);
      final paragrafo = tester.renderObject<RenderParagraph>(etiqueta);
      // O chip difuminaba o final nunha soa liña: iso é o «overflow shader».
      expect(paragrafo.debugHasOverflowShader, isFalse,
          reason: 'a etiqueta vese enteira, sen cortar');
      expect(paragrafo.didExceedMaxLines, isFalse,
          reason: 'a etiqueta vese enteira, sen cortar');
      expect(tester.takeException(), isNull);
    });
  }

  // Lote L2: a mesma barra de pasos que no resto da app. A frecha volve, o
  // botón principal avanza e, na última páxina, pecha o conto: antes quedaba
  // apagado, sen saída. A idade, o mes e a semana van enriba do título, que
  // na cabeceira se cortaban.
  for (final lang in [AppLanguage.gl, AppLanguage.es]) {
    final isGl = lang == AppLanguage.gl;
    testWidgets('pasar páxinas ata o final pecha o conto (${lang.code})',
        (tester) async {
      final c = semanais.firstWhere((c) => c.paginas.length > 2);
      tester.view.physicalSize = const Size(360, 780);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);
      await tester.pumpWidget(MaterialApp(
        theme: AppTheme.lightTheme,
        home: Builder(
          builder: (context) => Scaffold(
            body: Center(
              child: TextButton(
                onPressed: () => Navigator.of(context).push(MaterialPageRoute(
                  builder: (_) => CuentoViewerScreen(
                    cuento: c,
                    language: lang,
                    audioService: MockOfflineAudioService(),
                  ),
                )),
                child: const Text('abrir'),
              ),
            ),
          ),
        ),
      ));
      await tester.tap(find.text('abrir'));
      await tester.pumpAndSettle();

      final meta =
          tester.widget<Text>(find.byKey(const ValueKey('conto_meta')));
      expect(meta.data, contains(isGl ? 'anos' : 'años'));
      expect(meta.data, contains('semana ${c.semanaSugerida}'));

      final atras = find.byKey(const ValueKey('conto_anterior'));
      final seguinte = find.byKey(const ValueKey('conto_seguinte'));
      expect(tester.widget<OutlinedButton>(atras).onPressed, isNull);
      for (var i = 1; i < c.paginas.length; i++) {
        expect(find.text('$i / ${c.paginas.length}'), findsOneWidget);
        expect(find.byWidgetPredicate((w) => w is ElevatedButton && w.enabled),
            findsOneWidget);
        await tester.tap(seguinte);
        await tester.pumpAndSettle();
      }
      expect(tester.widget<OutlinedButton>(atras).onPressed, isNotNull);
      expect(find.text(isGl ? 'Rematar' : 'Terminar'), findsOneWidget);
      await tester.tap(seguinte);
      await tester.pumpAndSettle();
      expect(find.byType(CuentoViewerScreen), findsNothing);
      expect(find.text('abrir'), findsOneWidget);
    });
  }

  testWidgets('un conto do banco, sen semana, lese coma sempre',
      (tester) async {
    final c = banco.first;
    expect(c.paginas.every((p) => p.palabras.isEmpty), isTrue);
    await abrir(
      tester,
      CuentoViewerScreen(
        cuento: c,
        language: AppLanguage.gl,
        audioService: MockOfflineAudioService(),
      ),
    );
    expect(find.byKey(const Key('palabras_do_conto')), findsNothing);
    expect(find.byKey(const Key('palabras_da_paxina')), findsNothing);
    expect(find.byKey(const Key('texto_do_conto')), findsOneWidget);
  });
}
