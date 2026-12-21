import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/steam_model.dart';
import 'package:descubre_con_lua/data/models/asamblea_primeiro_ciclo_model.dart';
import 'package:descubre_con_lua/data/models/asamblea_segundo_ciclo_model.dart';
import 'package:descubre_con_lua/features/calendario/views/calendario_screen.dart';
import 'package:descubre_con_lua/features/docentes/portal_docentes_screen.dart';
import 'package:descubre_con_lua/features/formacion/views/formacion_screen.dart';
import 'package:descubre_con_lua/features/juega/views/asamblea_player_screen.dart';
import 'package:descubre_con_lua/features/juega/views/capsulas_aula_screen.dart';
import 'package:descubre_con_lua/features/juega/views/unidades_list_screen.dart';
import 'package:descubre_con_lua/features/premios/widgets/lua_game_strip.dart';
import 'package:descubre_con_lua/features/steam/views/steam_sesion_guiada_screen.dart';

import '../helpers/pasarela.dart';

/// Lote L4 de la revisión de interfaz: «Hoxe» de la docente y el Modo Aula.
///
/// Lo que se arregla (A4): para empezar la asamblea había que pasar cinco
/// filtros, el nivel de la docente ocupaba lo alto y «Comezar a asemblea»
/// quedaba entre 1.755 y 2.035 px más abajo. Ahora la asamblea de hoy va
/// arriba con un botón, el grupo se elige en un chip, y el nivel y la racha
/// viven en «Eu».
///
/// Todo a 360 × 780 y con la Nunito de verdad: con la fuente de relleno de
/// los tests el texto es más ancho y estas medidas no dirían nada (regla 1c).
void main() {
  final p = Pasarela();
  setUpAll(p.cargar);
  tearDownAll(p.limpar);

  final venres = DateTime(2026, 10, 2, 10);
  final domingo = DateTime(2026, 10, 4, 10);

  Future<void> abrir(WidgetTester tester, Widget w) async {
    tester.view.physicalSize = const Size(360, 780);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(MaterialApp(theme: AppTheme.temaDocentes, home: w));
    await Pasarela.asentar(tester);
  }

  Widget portal(AppLanguage lang, DateTime agora) => PortalDocentesScreen(
        repository: p.contenido,
        audioService: p.audio,
        currentLanguage: lang,
        onToggleLanguage: () {},
        premios: p.premios,
        calendario: p.store,
        agora: agora,
        calendarioContenido: p.calendario,
      );

  String texto(WidgetTester tester, String clave) =>
      tester.widget<Text>(find.byKey(Key(clave))).data ?? '';

  /// Espera a que [f] aparezca. El calendario y la guía se leen del paquete
  /// con E/S de verdad: mientras tanto gira una rueda, y un `pumpAndSettle`
  /// a secas no termina nunca.
  Future<void> esperarA(WidgetTester tester, Finder f) async {
    for (var i = 0; i < 50 && f.evaluate().isEmpty; i++) {
      await tester.pump(const Duration(milliseconds: 60));
      await tester.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 60)));
    }
    expect(f, findsWidgets);
    await tester.pumpAndSettle();
  }

  for (final lang in AppLanguage.deInterfaz) {
    final gl = lang == AppLanguage.gl;

    testWidgets('Hoxe: a lección arriba e a asemblea debaixo (${lang.code})',
        (tester) async {
      await abrir(tester, portal(lang, venres));

      expect(texto(tester, 'hoxe_aula_titulo'),
          gl ? 'A lección desta semana' : 'La lección de esta semana');
      expect(texto(tester, 'hoxe_aula_data'),
          gl ? 'VENRES, 2 DE OUTUBRO' : 'VIERNES, 2 DE OCTUBRE');

      // O-20261201-2 (lote 1, elegido por Frank): en 0-2, como en casa, el
      // camino de los cinco días va arriba, antes de la barra de pestañas, y
      // el proyecto del mes (O-20261109-4, sin gramática) va plegado en
      // «Proxecto do mes», entero a un toque.
      expect(find.byKey(const Key('leccion_ruta_gramatica')), findsNothing);
      final barra = tester.getRect(find.byType(NavigationBar));
      final camino = find.byKey(const Key('aula_camino'));
      expect(camino, findsOneWidget);
      expect(tester.getRect(camino).top, lessThan(barra.top),
          reason: 'O camiño queda baixo a barra de pestanas');
      // O-20261221-3: debajo del camino, todo en tarjetas. El proyecto se
      // abre en su tarjeta, entero.
      final cabeceira = find.byKey(const Key('proxecto_0_2'));
      expect(cabeceira, findsNothing, reason: 'o proxecto vai na súa tarxeta');
      final mosaico = find.byKey(const Key('mosaico_tarxetas'));
      expect(find.byKey(const Key('hoxe_aula_complementario')), findsNothing);
      await Pasarela.abrirTarxeta(tester, 'leccion');
      expect(find.byKey(const ValueKey('pantalla_tarxeta_leccion')),
          findsOneWidget);
      expect(cabeceira, findsOneWidget);
      await Pasarela.volverDaTarxeta(tester);
      final scroll = find.byType(Scrollable).first;
      tester.state<ScrollableState>(scroll).position.jumpTo(0);
      await tester.pumpAndSettle();
      final yCamino = tester.getTopLeft(camino).dy;
      await tester.scrollUntilVisible(mosaico, 300, scrollable: scroll);
      expect(
          tester.getTopLeft(mosaico).dy +
              tester.state<ScrollableState>(scroll).position.pixels,
          greaterThan(yCamino),
          reason: 'as tarxetas van debaixo do camiño');

      // La asamblea, en su tarjeta, con las cuatro fases y su nombre corto.
      await Pasarela.abrirTarxeta(tester, 'asemblea');
      final boton = find.byKey(const Key('boton_asemblea_de_hoxe'));
      expect(boton, findsOneWidget);

      // Las cuatro fases, con su nombre corto.
      for (final f in gl
          ? ['Saúdo', 'Enfoque', 'TPR', 'Calma']
          : ['Saludo', 'Enfoque', 'TPR', 'Calma']) {
        expect(
            find.descendant(
                of: find.byKey(const Key('hoxe_aula_fases')),
                matching: find.text(f)),
            findsOneWidget,
            reason: f);
      }
      await Pasarela.volverDaTarxeta(tester);

      // El nivel y la racha ya no están aquí: están en «Eu».
      expect(find.byType(LuaGameStrip), findsNothing);
      await tester.tap(find.byKey(const Key('pestana_eu')));
      await Pasarela.asentar(tester);
      expect(find.byType(LuaGameStrip), findsOneWidget);
    });

    testWidgets('as fases da tarxeta son as que abre o botón (${lang.code})',
        (tester) async {
      await abrir(tester, portal(lang, venres));
      // O-20261221-3: la asamblea, en su tarjeta.
      await Pasarela.abrirTarxeta(tester, 'asemblea');
      final boton = find.byKey(const Key('boton_asemblea_de_hoxe'));
      await tester.ensureVisible(boton);
      await tester.pumpAndSettle();
      final chips = tester
          .widgetList<Text>(find.descendant(
              of: find.byKey(const Key('hoxe_aula_fases')),
              matching: find.byType(Text)))
          .map((t) => t.data)
          .toList();
      await tester.tap(boton);
      await Pasarela.asentar(tester);
      final player = tester
          .widget<AsambleaPlayerScreen>(find.byType(AsambleaPlayerScreen));
      // m:ss de cada fase, en el orden en que el reproductor las pasa.
      final duracions = [
        for (final f in player.fases)
          '${f.duracionSegundos ~/ 60}:'
              '${(f.duracionSegundos % 60).toString().padLeft(2, '0')}',
      ];
      expect(chips.where(duracions.contains).length, player.fases.length,
          reason: 'Tarxeta: $chips · reprodutor: $duracions');
      expect(player.dia?.semana, 1);
      expect(player.dia?.dia, 5);
    });

    testWidgets('a ciencia: cando toca, os días que non toca (${lang.code})',
        (tester) async {
      await abrir(tester, portal(lang, venres));
      // O-20261221-3: la ciencia, en su tarjeta.
      final fila = find.byKey(const ValueKey('tarxeta_steam'));
      await tester.scrollUntilVisible(fila, 300,
          scrollable: find.byType(Scrollable).first);
      await tester.ensureVisible(fila);
      await tester.pumpAndSettle();
      // 0-2 años: «Brando e duro», el miércoles de la semana 2 de noviembre.
      expect(
          find.descendant(
              of: fila,
              matching: find.text(gl
                  ? 'Toca o mércores da semana 2 de novembro'
                  : 'Toca el miércoles de la semana 2 de noviembre')),
          findsOneWidget);
      await tester.tap(fila);
      await Pasarela.asentar(tester);
      final sesion = tester.widget<SteamSesionGuiadaScreen>(
          find.byType(SteamSesionGuiadaScreen));
      expect(sesion.unit.estadio, 'curso_0_2');
      expect(sesion.audiencia, SteamAudiencia.aula);
    });

    // O-20261221-3: debajo del camino, todo en tarjetas, en este orden:
    // sesión de 45, asamblea y lección. Cada una abre lo suyo entero.
    testWidgets('O-20261221-3 · tarxetas baixo o camiño (${lang.code})',
        (tester) async {
      await abrir(tester, portal(lang, venres));
      for (final curso in ['curso_0_2', 'curso_3_4']) {
        if (curso != 'curso_0_2') {
          await tester.tap(find.byKey(const ValueKey('selector_idade')));
          await tester.pumpAndSettle();
          await tester.tap(find.byKey(ValueKey('idade_$curso')));
          await Pasarela.asentar(tester);
        }
        final camino = find.byKey(const Key('aula_camino'));
        final sesion = find.byKey(const ValueKey('tarxeta_sesion45'));
        final asemblea = find.byKey(const ValueKey('tarxeta_asemblea'));
        final leccion = find.byKey(const ValueKey('tarxeta_leccion'));
        // La lista solo construye lo que está cerca de la vista: la altura
        // se mide sobre la lista entera, sumando lo desplazado.
        final scroll = find.byType(Scrollable).first;
        double desprazado() =>
            tester.state<ScrollableState>(scroll).position.pixels;
        double y(Finder f) => tester.getTopLeft(f).dy + desprazado();
        double x(Finder f) => tester.getTopLeft(f).dx;
        bool antes(Finder a, Finder b) =>
            y(a) < y(b) || (y(a) == y(b) && x(a) < x(b));
        expect(camino, findsOneWidget, reason: curso);
        final yCamino = y(camino);
        await tester.scrollUntilVisible(leccion, 300, scrollable: scroll);
        await tester.pumpAndSettle();
        expect(yCamino, lessThan(y(sesion)), reason: curso);
        expect(antes(sesion, asemblea), isTrue, reason: curso);
        expect(antes(asemblea, leccion), isTrue, reason: curso);
        expect(find.byKey(const Key('hoxe_aula_complementario')), findsNothing,
            reason: curso);
        await tester.ensureVisible(leccion);
        await tester.pumpAndSettle();
        await tester.tap(leccion);
        await Pasarela.asentar(tester);
        final aberta = find.byKey(const ValueKey('pantalla_tarxeta_leccion'));
        expect(aberta, findsOneWidget, reason: curso);
        expect(
            find.descendant(
                of: aberta,
                matching: find.byKey(Key(curso == 'curso_0_2'
                    ? 'proxecto_0_2'
                    : 'leccion_ruta_gramatica'))),
            findsOneWidget,
            reason: '$curso: dentro está a lección enteira');
        await Pasarela.volverDaTarxeta(tester);
        tester
            .state<ScrollableState>(find.byType(Scrollable).first)
            .position
            .jumpTo(0);
        await tester.pumpAndSettle();
      }
    });

    testWidgets(
        'O-20261221-3 · cada tarxeta de Hoxe do aula abre o seu (${lang.code})',
        (tester) async {
      await abrir(tester, portal(lang, venres));
      final ids = await Pasarela.tocarTodasAsTarxetas(tester);
      expect(ids, containsAll(['sesion45', 'asemblea', 'leccion']));
    });

    testWidgets('fin de semana: a lección da semana (${lang.code})',
        (tester) async {
      await abrir(tester, portal(lang, domingo));
      expect(texto(tester, 'hoxe_aula_titulo'),
          gl ? 'A lección desta semana' : 'La lección de esta semana');
      // O-20261221-3: el proyecto, en su tarjeta.
      await Pasarela.abrirTarxeta(tester, 'leccion');
      expect(find.byKey(const Key('proxecto_0_2')), findsOneWidget);
    });

    testWidgets(
        'o grupo elixido en Hoxe abre o calendario dese curso '
        '(${lang.code})', (tester) async {
      await abrir(tester, portal(lang, venres));
      await tester.tap(find.byKey(const ValueKey('selector_idade')));
      await tester.pumpAndSettle();
      await tester.tap(find.byKey(const ValueKey('idade_curso_2_3')));
      await Pasarela.asentar(tester);
      await tester.tap(find.byKey(const Key('pestana_calendario')));
      // O-20261101-1: el calendario de lecciones; el de antes, dentro.
      await esperarA(tester, find.byKey(const Key('calendario_leccions')));
      final completo = find.byKey(const Key('calendario_completo'));
      await tester.scrollUntilVisible(completo, 200,
          scrollable: find
              .descendant(
                  of: find.byKey(const Key('calendario_leccions')),
                  matching: find.byType(Scrollable))
              .first);
      await tester.tap(completo);
      await esperarA(tester, find.byKey(const Key('paginas_meses')));
      final calendario =
          tester.widget<CalendarioScreen>(find.byType(CalendarioScreen));
      expect(calendario.cursoInicial, 'curso_2_3');
      expect(calendario.esDocenteInicial, isTrue);
      // La tira de meses, a la vista: sin el párrafo de entrada ya no queda
      // por debajo del borde del marco.
      final meses = tester.getRect(find.byKey(const Key('selector_meses')));
      final paxinas = tester.getRect(find.byKey(const Key('paginas_meses')));
      expect(meses.bottom, lessThanOrEqualTo(paxinas.top),
          reason: 'A tira de meses queda cortada');
    });

    testWidgets('Recursos e Eu abren o que din (${lang.code})', (tester) async {
      await abrir(tester, portal(lang, venres));
      await tester.tap(find.byKey(const Key('pestana_recursos')));
      await Pasarela.asentar(tester);
      await tester.tap(find.byKey(const ValueKey('recurso_asembleas')));
      await Pasarela.asentar(tester);
      expect(find.byType(UnidadesListScreen), findsOneWidget);
      // El Modo Aula ya no lleva la tira de nivel encima de la asamblea.
      expect(find.byType(LuaGameStrip), findsNothing);
      await tester.tap(find.byKey(const ValueKey('boton_atras')).last);
      await Pasarela.asentar(tester);

      await tester.tap(find.byKey(const Key('pestana_eu')));
      await Pasarela.asentar(tester);
      await tester.tap(find.byKey(const ValueKey('eu_formacion')));
      // Las lecturas de formación del aula no tenían ninguna puerta.
      await esperarA(tester, find.byType(CapsulasAulaScreen));
      await tester.tap(find.byKey(const ValueKey('boton_atras')).last);
      await esperarA(tester, find.byKey(const ValueKey('eu_antes_de_entrar')));
      await tester.tap(find.byKey(const ValueKey('eu_antes_de_entrar')));
      // La guía se lee del paquete con E/S de verdad y, mientras, gira una
      // rueda: basta con ver que se abre la pantalla, sin esperar la calma.
      for (var i = 0;
          i < 10 && find.byType(FormacionScreen).evaluate().isEmpty;
          i++) {
        await tester.pump(const Duration(milliseconds: 100));
      }
      expect(find.byType(FormacionScreen), findsOneWidget);
    });

    // El Modo Aula: «Comezar a asemblea» en la primera pantalla, con el
    // selector plegado, en los diez meses y en los cinco grupos. El contenido
    // cambia cada mes —el centro de interés, el material—, así que se mide
    // en todos y no solo en el de la captura.
    testWidgets(
        'Modo Aula: o botón na primeira pantalla, 10 meses × 5 grupos '
        '(${lang.code})', (tester) async {
      await abrir(
        tester,
        UnidadesListScreen(
          repository: p.contenido,
          audioService: p.audio,
          initialLanguage: lang,
          premios: p.premios,
          calendario: p.store,
          calendarioContenido: p.calendario,
        ),
      );
      const meses = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6];
      final lista = find.byType(Scrollable).first;

      Future<void> medir(String ciclo, String grupo, int mes) async {
        await tester.drag(lista, const Offset(0, 4000));
        await tester.pumpAndSettle();
        final resumo = texto(tester, 'resumo_aula_$ciclo');
        expect(resumo, startsWith('$grupo · '), reason: resumo);
        final boton = find.byKey(ValueKey('comezar_asemblea_$ciclo'));
        expect(boton, findsOneWidget, reason: '$ciclo $grupo mes $mes');
        expect(tester.getRect(boton).bottom, lessThanOrEqualTo(780),
            reason: '$ciclo $grupo mes $mes: o botón queda en '
                '${tester.getRect(boton).bottom}');
      }

      Future<void> elixir(String ciclo, Finder grupo, int mes) async {
        await tester.drag(lista, const Offset(0, 4000));
        await tester.pumpAndSettle();
        await tester.tap(find.byKey(ValueKey('selector_compacto_$ciclo')));
        await tester.pumpAndSettle();
        await tester.ensureVisible(grupo);
        await tester.pumpAndSettle();
        await tester.tap(grupo);
        await tester.pumpAndSettle();
        // La tira de meses va de lado y solo construye lo que se ve: se
        // lleva al principio y se avanza hasta la pastilla.
        final tira = find.descendant(
            of: find.byKey(Key('tira_meses_$ciclo')),
            matching: find.byType(Scrollable));
        await tester.drag(tira, const Offset(3000, 0));
        await tester.pumpAndSettle();
        final pastilla =
            find.byKey(ValueKey(ciclo == '1c' ? '1c_mes_$mes' : 'mes_2c_$mes'));
        await tester.scrollUntilVisible(pastilla, 120, scrollable: tira);
        await tester.pumpAndSettle();
        await tester.tap(pastilla);
        await tester.pumpAndSettle();
        // Se pliega otra vez: la medida es con el selector cerrado.
        await tester
            .ensureVisible(find.byKey(ValueKey('selector_compacto_$ciclo')));
        await tester.pumpAndSettle();
        await tester.tap(find.byKey(ValueKey('selector_compacto_$ciclo')));
        await tester.pumpAndSettle();
      }

      for (final tramo in TramoPrimeiroCiclo.values) {
        for (final mes in meses) {
          await elixir('1c', find.byKey(ValueKey('tramo_1c_$tramo')), mes);
          await medir('1c', tramo.etiquetaCorta.resolve(lang), mes);
        }
      }
      await tester.tap(find.byKey(const ValueKey('tab_segundo_ciclo')));
      await tester.pumpAndSettle();
      for (final nivel in NivelEducativoSegundoCiclo.values) {
        for (final mes in meses) {
          await elixir(
              '2c', find.byKey(ValueKey('clase_2c_${nivel.clave}')), mes);
          await medir('2c', nivel.etiquetaCorta.resolve(lang), mes);
        }
      }
    });
  }
}
