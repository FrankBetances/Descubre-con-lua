@Tags(['capturas'])
library;

import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/data/models/guia_dias_model.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/features/aprender/materias.dart';
import 'package:descubre_con_lua/features/aprender/views/aprender_xogando_screen.dart';
import 'package:descubre_con_lua/features/aprender/views/materia_screen.dart';
import 'package:descubre_con_lua/data/models/xogo_model.dart';
import 'package:descubre_con_lua/features/aprender/views/xogar_actividade.dart';
import 'package:descubre_con_lua/core/audio/mock_offline_audio_service.dart';
import 'package:descubre_con_lua/core/brand/imaxe_escena.dart';
import 'package:descubre_con_lua/core/brand/lua_pixel.dart';
import 'package:descubre_con_lua/features/leccions/widgets/leccion_da_semana.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/storage/local_store.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/storage/calendario_store.dart';
import 'package:descubre_con_lua/data/models/actividad_model.dart';
import 'package:descubre_con_lua/data/models/conto_dialogado_model.dart';
import 'package:descubre_con_lua/data/models/leccion_model.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';
import 'package:descubre_con_lua/data/repositories/calendario_repository.dart';
import 'package:descubre_con_lua/data/repositories/content_repository.dart';
import 'package:descubre_con_lua/features/academy/views/guia_atencion_screen.dart';
import 'package:descubre_con_lua/features/calendario/views/calendario_screen.dart';
import 'package:descubre_con_lua/features/calendario/widgets/asemblea_do_dia.dart';
import 'package:descubre_con_lua/features/juega/views/nota_para_casas_screen.dart';
import 'package:descubre_con_lua/features/juega/views/cancions_con_pulso_screen.dart';
import 'package:descubre_con_lua/features/cuentos/views/microcuento_screen.dart';
import 'package:descubre_con_lua/data/models/rexistro_frases_model.dart';
import 'package:descubre_con_lua/data/models/unidade_curricular_model.dart';
import 'package:descubre_con_lua/data/models/hogar_model.dart';
import 'package:descubre_con_lua/core/codigo_casa.dart';
import 'package:descubre_con_lua/data/models/normativa_model.dart';
import 'package:descubre_con_lua/data/models/steam_do_mes_model.dart';
import 'package:descubre_con_lua/data/models/xogos_fogar_model.dart';
import 'package:descubre_con_lua/data/models/unidade_do_mes_model.dart';
import 'package:descubre_con_lua/features/familias/widgets/reto_da_semana.dart';
import 'package:descubre_con_lua/features/planificador/views/planificador_screen.dart';
import 'package:descubre_con_lua/data/models/cancion_pulso_model.dart';
import 'package:descubre_con_lua/features/academy/views/bloques_list_screen.dart';
import 'package:descubre_con_lua/features/academy/views/capsula_detail_screen.dart';
import 'package:descubre_con_lua/features/bienvenida/welcome_screen.dart';
import 'package:descubre_con_lua/features/creditos/credits_screen.dart';
import 'package:descubre_con_lua/features/juega/views/capsulas_aula_screen.dart';
import 'package:descubre_con_lua/data/models/asamblea_segundo_ciclo_model.dart';
import 'package:descubre_con_lua/features/juega/views/asamblea_player_screen.dart';
import 'package:descubre_con_lua/features/juega/widgets/aula_ciclo_panel.dart'
    show nomeDoMes;
import 'package:descubre_con_lua/features/juega/views/unidades_list_screen.dart';
import 'package:descubre_con_lua/features/academy/views/micro_rutina_setembro_screen.dart';
import 'package:descubre_con_lua/features/premios/premios_model.dart';
import 'package:descubre_con_lua/features/premios/premios_repository.dart';
import 'package:descubre_con_lua/features/premios/premios_screen.dart';
import 'package:descubre_con_lua/data/models/steam_model.dart';
import 'package:descubre_con_lua/features/docentes/views/hoxe_docentes_screen.dart';
import 'package:descubre_con_lua/features/docentes/portal_docentes_screen.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:descubre_con_lua/features/criancas/tarxeta_escola_screen.dart';
import 'package:descubre_con_lua/features/criancas/proba_entrada_screen.dart';
import 'package:descubre_con_lua/features/criancas/marcar_palabras_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:descubre_con_lua/features/leccions/widgets/proxecto_0_2.dart';
import 'package:descubre_con_lua/features/leccions/views/calendario_de_leccions_screen.dart';
import 'package:descubre_con_lua/features/criancas/resultados_crianza_screen.dart';
import 'package:descubre_con_lua/features/criancas/rexistro_crianza_screen.dart';
import 'package:descubre_con_lua/features/steam/views/steam_hub_screen.dart';
import 'package:descubre_con_lua/features/steam/views/steam_sesion_guiada_screen.dart';
import 'package:descubre_con_lua/data/models/cuento_model.dart';
import 'package:descubre_con_lua/data/models/como_funciona_o_conto_model.dart';
import 'package:descubre_con_lua/features/familias/views/ponte_ao_dia_screen.dart';
import 'package:descubre_con_lua/data/models/plan_escoita_model.dart';
import 'package:descubre_con_lua/features/cuentos/views/cuento_viewer_screen.dart';
import 'package:descubre_con_lua/features/estimulacion/ar/ar_bridge.dart';
import 'package:descubre_con_lua/features/estimulacion/data/ar_estimulacion_model.dart';
import 'package:descubre_con_lua/features/estimulacion/data/estimulacion_ui.dart';
import 'package:descubre_con_lua/features/estimulacion/views/ar_actividad_screen.dart';
import 'package:descubre_con_lua/features/estimulacion/views/estimulacion_screen.dart';
import 'package:descubre_con_lua/features/juega/widgets/circulo_do_dia.dart';

class _CapturasArBridge implements ArBridge {
  const _CapturasArBridge();

  @override
  Future<ArAvailability> checkAvailability() async => const ArAvailability(
        available: true,
        hasCamera: true,
        hasFrontCamera: true,
        arCoreSupported: true,
        modelShaOk: true,
        reason: 'OK',
      );

  @override
  Future<ArLaunchOutcome> openFaceActivity(String specJson) async =>
      const ArLaunchOutcome(outcome: 'completed', gestureDone: true);

  @override
  Future<ArLaunchOutcome> openScene(String specJson) async =>
      const ArLaunchOutcome(outcome: 'completed');
}

/// Genera las imágenes de pantalla del manual.
///
/// LO QUE ESTO ES: el árbol de widgets REAL pintado por el motor de Flutter,
/// con la tipografía real de la app y con el contenido real de los JSON. La
/// disposición es la que la app calcula, no una maqueta.
///
/// LO QUE ESTO NO ES: una captura de un aparato. Aquí no hay muesca ni barra de
/// gestos, la densidad es la que se fija abajo y no la de un teléfono concreto,
/// la escala de texto del sistema es 1,0 y el audio no suena. La regla 1c de
/// CLAUDE.md dice exactamente esto. Sustituir estas imágenes por capturas de
/// verdad es cambiar los PNG de sitio, sin tocar el manual:
///
///     flutter run -d <dispositivo>
///     adb exec-out screencap -p > docs/capturas/<nombre>.png
///
/// Se corre a mano, no en los gates:
///     flutter test --tags capturas test/capturas_test.dart
/// Pasa pantallas de la lección hasta la [paso].
Future<void> avanzarXogo(WidgetTester t, int paso) async {
  for (var i = 0; i < paso; i++) {
    await t.tap(find.byKey(const Key('leccion_continuar')));
    await t.pump(const Duration(milliseconds: 600));
    await t
        .runAsync(() => Future<void>.delayed(const Duration(milliseconds: 60)));
    await t.pump(const Duration(milliseconds: 600));
  }
}

/// Las cinco edades, en su orden.
const _idades = [
  'curso_0_2',
  'curso_2_3',
  'curso_3_4',
  'curso_4_5',
  'curso_5_6',
];

void main() {
  final salida = Directory('docs/capturas');

  setUpAll(() async {
    TestWidgetsFlutterBinding.ensureInitialized();
    if (!salida.existsSync()) salida.createSync(recursive: true);

    // Sin esto, Flutter pinta con la fuente de relleno y las imágenes no se
    // parecerían a la app. Es la diferencia entre un render útil y un cuadrado
    // con cajas negras.
    //
    // MaterialIcons hace falta aparte: sin ella TODOS los iconos salen como un
    // cuadrado vacío, y en la primera tanda de imágenes salieron así. La
    // fuente vive en la caché del SDK, no en el proyecto, así que se localiza
    // desde el ejecutable de Dart que está corriendo el test.
    // Se BUSCA hacia arriba en vez de contar carpetas: la profundidad del
    // ejecutable de Dart dentro del SDK cambió ya una vez y dejó el fichero
    // sin encontrar.
    File? iconos;
    var dir = File(Platform.resolvedExecutable).parent;
    for (var i = 0; i < 8 && iconos == null; i++) {
      final f = File(
        '${dir.path}/artifacts/material_fonts/MaterialIcons-Regular.otf',
      );
      if (f.existsSync()) iconos = f;
      dir = dir.parent;
    }
    if (iconos == null) {
      fail('No se encuentra MaterialIcons subiendo desde '
          '${Platform.resolvedExecutable}. Sin esa fuente los iconos salen '
          'como un cuadrado vacío y las imágenes no sirven para el manual.');
    }

    for (final entry in {
      'Nunito': [
        'assets/fonts/Nunito-Regular.ttf',
        'assets/fonts/Nunito-SemiBold.ttf',
        'assets/fonts/Nunito-Bold.ttf',
        'assets/fonts/Nunito-ExtraBold.ttf',
      ],
      'PlusJakartaSans': [
        'assets/fonts/PlusJakartaSans-Regular.ttf',
        'assets/fonts/PlusJakartaSans-SemiBold.ttf',
        'assets/fonts/PlusJakartaSans-Bold.ttf',
        'assets/fonts/PlusJakartaSans-ExtraBold.ttf',
      ],
      'Newsreader': [
        'assets/fonts/Newsreader-Medium.ttf',
        'assets/fonts/Newsreader-SemiBold.ttf',
        'assets/fonts/Newsreader-MediumItalic.ttf',
      ],
      'Fredoka': [
        'assets/fonts/Fredoka-SemiBold.ttf',
        'assets/fonts/Fredoka-Bold.ttf',
      ],
      'MaterialIcons': [iconos.path],
    }.entries) {
      final loader = FontLoader(entry.key);
      for (final path in entry.value) {
        loader.addFont(
          File(path).readAsBytes().then((b) => ByteData.view(b.buffer)),
        );
      }
      await loader.load();
    }
  });

  late ContentRepository contenido;
  late Directory tmp;

  setUp(() async {
    // Lo que las pantallas leen del paquete por su cuenta, ya leído desde
    // disco: un futuro del paquete abierto bajo el reloj falso no termina
    // nunca, y colgaba la captura siguiente que lo esperase.
    // La caché del paquete se vacía por lo mismo: guarda la lectura que otra
    // captura dejó a medias.
    rootBundle.clear();
    String ler(String r) => File(r).readAsStringSync();
    PlanCurricular.sembrar(PlanCurricular.fromRaw(
        [for (final f in PlanCurricular.ficheiros) ler(f)],
        ler(PlanCurricular.calendarioAsset)));
    XogosFogar.sembrar(XogosFogar.fromRaw(ler(XogosFogar.assetPath)));
    SteamDoMes.sembrar(SteamDoMes.fromRaw(ler(SteamDoMes.assetPath)));
    Leccions.sembrar(Leccions.fromRaw(ler(Leccions.assetPath)));
    BibliotecaDialogada.sembrar(BibliotecaDialogada.fromRaw(
        [for (final f in BibliotecaDialogada.ficheiros) ler(f)]));
    Normativa.sembrar(Normativa.fromRaw(ler(Normativa.assetPath)));
    GuiaDeCasa.sembrar(GuiaDeCasa.fromRaw(
        ler(GuiaDeCasa.guiaAsset), ler(GuiaDeCasa.idadeAsset)));
    // La guía de cada día y las escenas de las cinco edades (O-20261228-5).
    GuiaDias.sembrar(GuiaDias.fromRaw(ler(GuiaDias.assetPath)));
    for (final c in _idades) {
      if (EscenasRepositorio.sync(c) != null) continue;
      EscenasRepositorio.poner(
          c,
          EscenasCurso.fromJson(
              json.decode(ler('assets/content/escenas/escenas_$c.json'))
                  as Map<String, dynamic>));
    }
    await EstimulacionUi.cargar();
    await Proxectos02.cargar();
    await ArEstimulacionPlan.cargar();
    PlanEscoita.sembrar(
      PlanEscoita.fromRaw(ler('assets/content/escoita/plan_mensual.json')),
    );
    contenido = ContentRepository();
    // Lo mismo con las actividades: Hoy las pide por su cuenta.
    for (final c in const [
      'curso_0_2',
      'curso_2_3',
      'curso_3_4',
      'curso_4_5',
      'curso_5_6',
    ]) {
      contenido.addActividades(
          c,
          CatalogoActividades.fromJson(
              json.decode(ler(CatalogoActividades.ruta(c)))
                  as Map<String, dynamic>));
    }
    await contenido.initialize();
    tmp = Directory.systemTemp.createTempSync('capturas');
  });

  tearDown(() {
    if (tmp.existsSync()) tmp.deleteSync(recursive: true);
  });

  Future<PremiosRepository> premiosConProgreso(WidgetTester tester) async {
    var reloj = DateTime(2026, 3, 1);
    final repo = PremiosRepository(
      store: LocalStore(fileName: 'premios.json', overrideDirectory: tmp.path),
      ahora: () => reloj,
    );
    await tester.runAsync(() async {
      await repo.cargar();
      // Progreso de muestra: sin él las imágenes enseñarían todo a cero y no
      // se vería ni la barra, ni la racha, ni una insignia ganada.
      for (var i = 0; i < 12; i++) {
        await repo.registrar(Perfil.docente, EventoPremio.asamblea);
        await repo.registrar(Perfil.familia, EventoPremio.capsula);
        reloj = reloj.add(const Duration(days: 1));
      }
    });
    return repo;
  }

  /// El contenido del calendario, leído del disco dentro de `runAsync`: bajo
  /// el reloj falso del test una lectura de fichero de verdad no termina.
  Future<CalendarioContenido> contenidoCalendario(WidgetTester tester) async {
    late CalendarioContenido contenido;
    await tester.runAsync(() async {
      contenido = await CalendarioContenido.cargar(
        stringLoader: (path) => File(path).readAsString(),
      );
    });
    return contenido;
  }

  /// El inglés de los cinco cursos, ya leído, como lo deja `main.dart` antes de la
  /// primera pantalla. Sin esto el calendario lo pide por su cuenta y, bajo el
  /// reloj falso, unas veces llega antes de la foto y otras no: el trimestre
  /// salía con «(320 p.)» en una imagen y sin él en la de al lado.
  Future<void> cursoTprLeido(WidgetTester tester) async {
    await tester.runAsync(() async {
      contenido.addProgramaTpr(await ProgramaTpr.cargar(
        stringLoader: (path) => File(path).readAsString(),
      ));
      // Con el banco, el registro de frases resuelve el núcleo del mes.
      await contenido.loadRexistroFrases();
    });
    expect(contenido.programaTprSync?.totalPalabras, 4256,
        reason: 'O inglés dos cinco cursos non chegou a lerse.');
  }

  /// Un calendario con días ya enlazados: sin esto la imagen enseñaría el
  /// curso entero a cero y no se vería ni un estado ni una medalla.
  Future<CalendarioStore> calendarioConProgreso(WidgetTester tester) async {
    final store = CalendarioStore(overrideDirectory: tmp.path);
    await tester.runAsync(() async {
      await store.cargar();
      var dia = DateTime(2026, 3, 1);
      for (var i = 0; i < 6; i++) {
        await store.registrarAula(dia);
        if (i % 2 == 0) await store.registrarHogar(dia);
        dia = dia.add(const Duration(days: 1));
      }
      await store.registrarAula(DateTime.now());
      await store.registrarHogar(DateTime.now());
    });
    return store;
  }

  /// Deja las dos rejillas de Lúa en la caché ANTES de pintar la pantalla.
  ///
  /// Sin esto, la pose `head` no llegaba a cargarse en esta tanda y salía el
  /// hueco vacío en créditos, en la tira de juego y en la cabecera de premios,
  /// mientras `sit` sí salía en la bienvenida. La carga es E/S real y bajo el
  /// reloj falso no avanza de forma fiable; aquí se monta cada pose suelta
  /// dentro de `runAsync`, que es donde la E/S sí corre, y a partir de ahí
  /// `LuaPixel` la lee de su caché estática en el primer build.
  ///
  /// Es un apaño DEL ARNÉS, no de la app: en un aparato no hay reloj falso.
  Future<void> calentarMascota(WidgetTester tester) async {
    for (final pose in LuaPose.values) {
      await tester.pumpWidget(
        MaterialApp(home: Center(child: LuaPixel(pose: pose, size: 64))),
      );
      await tester.pumpAndSettle();
      await tester.runAsync(
        () => Future<void>.delayed(const Duration(milliseconds: 60)),
      );
      await tester.pumpAndSettle();
      expect(
        find.descendant(
          of: find.byType(LuaPixel),
          matching: find.byType(CustomPaint),
        ),
        findsOneWidget,
        reason: 'La pose ${pose.name} no llegó a cargarse; las imágenes '
            'saldrían sin la gata.',
      );
    }
  }

  Future<void> capturar(
    WidgetTester tester,
    String nombre,
    Widget pantalla, {
    Size tamano = const Size(412, 915),

    /// Lo que hay que hacer sobre la pantalla ya montada antes de retratarla:
    /// pulsar hasta una página concreta, responder una reflexión. Sin esto,
    /// una pantalla paginada solo se puede retratar por su primera página.
    Future<void> Function(WidgetTester tester)? antesDeRetratar,

    /// El tema del portal: naranja en casa, verde azulado en la escuela. Sin
    /// él, una pantalla de casa sale en el verde de la escuela y el manual
    /// enseña un color que la app no pinta.
    ThemeData? tema,

    /// Otro fichero, para lo que se mira y no va al manual.
    String? ficheiro,

    /// Una pantalla que en la app se abre desde otra: se retrata igual, con su
    /// flecha de volver. Suelta saldría sin ella y con el título en el borde.
    bool conVolta = false,
  }) async {
    await calentarMascota(tester);

    tester.view.physicalSize = tamano * 2;
    tester.view.devicePixelRatio = 2.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(
      MaterialApp(
        theme: tema ?? AppTheme.lightTheme,
        debugShowCheckedModeBanner: false,
        home: conVolta ? const SizedBox() : pantalla,
      ),
    );
    if (conVolta) {
      tester.state<NavigatorState>(find.byType(Navigator)).push(
            MaterialPageRoute<void>(builder: (_) => pantalla),
          );
    }
    await tester.pumpAndSettle();

    // La gata y las insignias se leen del paquete, que es E/S REAL, y bajo el
    // reloj falso esa espera no avanza de forma fiable: en la primera tanda de
    // imágenes la gata salió a veces y a veces dejó la placa vacía. `runAsync`
    // le da al bucle de eventos la vuelta que le falta, y el pump de después
    // repinta ya con la rejilla cargada.
    await tester.runAsync(() => Future<void>.delayed(
          const Duration(milliseconds: 120),
        ));
    await tester.pumpAndSettle();

    if (antesDeRetratar != null) {
      await antesDeRetratar(tester);
      await tester.pumpAndSettle();
    }

    await expectLater(
      find.byType(MaterialApp),
      matchesGoldenFile(ficheiro ?? '../docs/capturas/$nombre.png'),
    );
  }

  for (final lang in AppLanguage.deInterfaz) {
    final l = lang.code;

    testWidgets('bienvenida · $l', (tester) async {
      await capturar(
          tester,
          'bienvenida-$l',
          WelcomeScreen(
            currentLanguage: lang,
            onToggleLanguage: () {},
            onCasa: () {},
            onEscola: () {},
            onShowCredits: () {},
          ));
    });

    // Lo que cada portal abre primero, el viernes 2 de octubre de 2026 (el
    // día del ejemplo de la revisión) y con 0-2 años. Lo que la pantalla lee
    // del disco se lee antes, dentro de `runAsync`: bajo el reloj falso una
    // lectura no termina y la imagen saldría a medias.
    Future<void> contidoDeHoxe(WidgetTester tester) async {
      await cursoTprLeido(tester);
      await tester.runAsync(() async {
        await contenido.loadCalendarioDias(cursoId: 'curso_0_2');
        await contenido.loadCuentos();
        await contenido.loadDinamicas();
        await contenido.loadSteamUnits();
        // La unidad de octubre: su núcleo va delante en las dos Hoy (M3.10).
        await contenido.loadUnidadeDoMes('curso_0_2', 10);
      });
    }

    final venres = DateTime(2026, 10, 2, 10);

    testWidgets('na casa · hoxe · $l', (tester) async {
      await contidoDeHoxe(tester);
      await capturar(
        tester,
        'hoxe-familias-$l',
        PortalFamiliasScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          agora: venres,
        ),
        tema: AppTheme.temaFamilias,
      );
    });

    // O-20261226-3: las ocho tarjetas de «Aprender xogando» y una materia.
    testWidgets('na casa · aprender xogando · $l', (tester) async {
      await capturar(
        tester,
        'aprender-xogando-$l',
        AprenderXogandoScreen(
          repository: contenido,
          cursoId: 'curso_2_3',
          mes: 10,
          language: lang,
        ),
        tema: AppTheme.temaFamilias,
      );
    });

    testWidgets('na casa · materia · $l', (tester) async {
      await capturar(
        tester,
        'aprender-materia-$l',
        MateriaScreen(
          materia: materias.singleWhere((m) => m.area == 'historia_universal'),
          repository: contenido,
          cursoId: 'curso_2_3',
          mes: 10,
          language: lang,
        ),
        tema: AppTheme.temaFamilias,
      );
    });

    // Para revisar un mes entero de juegos antes de darlo por bueno:
    // XOGOS_REVISA=curso_4_5/4 XOGOS_SAIDA=<carpeta fuera del repositorio>.
    final revisa = Platform.environment['XOGOS_REVISA'];
    final fora = Platform.environment['XOGOS_SAIDA'];
    if (revisa != null && fora != null && l == 'es') {
      final [curso, mes] = revisa.split('/');
      testWidgets('revisa os xogos de $revisa', (tester) async {
        final cat =
            await tester.runAsync(() => contenido.loadActividades(curso));
        await tester.runAsync(FigurasXogo.cargar);
        for (final a
            in cat!.actividades.where((a) => a.mes == int.parse(mes))) {
          await capturar(
            tester,
            'revisa',
            LeccionDuolingoScreen(
              key: ValueKey(a.id),
              pasos: pasosDaActividade(a, lang),
              language: lang,
              semana: a.id,
              palabrasDaSemana: const [],
              onAdulto: () {},
              audioService: MockOfflineAudioService(),
            ),
            tema: AppTheme.temaFamilias,
            ficheiro: '$fora/${a.id}_0.png',
          );
          for (var i = 1; i < a.xogo.length; i++) {
            await tester.tap(find.byKey(const Key('leccion_continuar')));
            await tester.pump(const Duration(milliseconds: 600));
            await tester.runAsync(
                () => Future<void>.delayed(const Duration(milliseconds: 40)));
            await tester.pump(const Duration(milliseconds: 600));
            await expectLater(find.byType(MaterialApp),
                matchesGoldenFile('$fora/${a.id}_$i.png'));
          }
        }
      });
    }

    // Una hoja con los dibujos que se quieran mirar de cerca:
    // XOGOS_LAMINAS=<fichero con «clave|rótulo» por línea>.
    final hoxa = Platform.environment['XOGOS_LAMINAS'];
    if (hoxa != null && l == 'es') {
      testWidgets('revisa as láminas', (tester) async {
        await capturar(
          tester,
          'revisa',
          Scaffold(
            body: Wrap(children: [
              for (final f in File(hoxa).readAsLinesSync())
                SizedBox(
                  width: 120,
                  height: 118,
                  child: Column(children: [
                    SizedBox.square(
                      dimension: 98,
                      child: FittedBox(
                        child: LaminaPalabra(
                          clave: f.split('|').first,
                          significado: f,
                          lang: lang,
                          ancho: 160,
                        ),
                      ),
                    ),
                    Text(f.split('|').last,
                        style: const TextStyle(fontSize: 11)),
                  ]),
                ),
            ]),
          ),
          tamano: const Size(1200, 1300),
          ficheiro: '$hoxa.png',
        );
      });
    }

    // O-20261227-1: cada pantalla de juego de una actividad por edad.
    for (final (curso, _, slug) in const [
      ('curso_0_2', 10, 'onde_esta_a_barriga'),
      ('curso_2_3', 12, 'chove_co_dedo'),
      ('curso_3_4', 12, 'a_lua_de_hoxe'),
      ('curso_4_5', 12, 'castanas_de_papel'),
      ('curso_5_6', 12, 'a_nave_do_salon'),
    ]) {
      for (var paso = 0; paso < 8; paso++) {
        testWidgets('xogo · $slug · $paso · $l', (tester) async {
          final cat =
              await tester.runAsync(() => contenido.loadActividades(curso));
          final a = cat!.actividades.singleWhere((a) => a.id.endsWith(slug));
          if (paso > a.xogo.length) return;
          await tester.runAsync(FigurasXogo.cargar);
          await capturar(
            tester,
            'xogo-${curso.substring(6)}-$paso-$l',
            LeccionDuolingoScreen(
              pasos: pasosDaActividade(a, lang),
              language: lang,
              semana: a.id,
              palabrasDaSemana: const [],
              onAdulto: () {},
              audioService: MockOfflineAudioService(),
            ),
            tema: AppTheme.temaFamilias,
            antesDeRetratar: (t) => avanzarXogo(t, paso),
          );
        });
      }
    }

    // Las dos del manual: una pregunta con tarjetas y un trazo con el dedo.
    for (final (nome, slug, tipo) in const [
      ('aprender-actividade', 'o_reloxo_de_area', 'toca'),
      ('aprender-trazo', 'o_meu_nome_de_xiz', 'traza'),
    ]) {
      testWidgets('na casa · $nome · $l', (tester) async {
        final cat =
            await tester.runAsync(() => contenido.loadActividades('curso_4_5'));
        final a = cat!.actividades.singleWhere((a) => a.id.endsWith(slug));
        await tester.runAsync(FigurasXogo.cargar);
        await capturar(
          tester,
          '$nome-$l',
          LeccionDuolingoScreen(
            pasos: pasosDaActividade(a, lang),
            language: lang,
            semana: a.id,
            palabrasDaSemana: const [],
            onAdulto: () {},
            audioService: MockOfflineAudioService(),
          ),
          tema: AppTheme.temaFamilias,
          antesDeRetratar: (t) =>
              avanzarXogo(t, a.xogo.indexWhere((p) => p.tipo.name == tipo)),
        );
      });
    }

    // O-20261101-1: la pestaña Calendario de hoy, casa y aula (octubre).
    for (final aula in [false, true]) {
      testWidgets('calendario de leccions · ${aula ? 'aula' : 'casa'} · $l',
          (tester) async {
        await capturar(
          tester,
          'calendario-leccions-${aula ? 'aula' : 'casa'}-$l',
          CalendarioDeLeccionsScreen(
            cursoId: 'curso_4_5',
            onCambiarCurso: (_) {},
            language: lang,
            onLanguageChanged: (_) {},
            paraAula: aula,
            agora: DateTime(2026, 10, 2, 10),
            calendarioCompleto: (_) => const SizedBox(),
          ),
          tema: aula ? AppTheme.lightTheme : AppTheme.temaFamilias,
        );
      });
    }

    // O-20261109-1: la hoja del chip, con dos niños en casa.
    testWidgets('na casa · folla do neno · $l', (tester) async {
      await contidoDeHoxe(tester);
      await capturar(
        tester,
        'folla-crianza-$l',
        PortalFamiliasScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          criancas: CriancasStore.enMemoria(const [
            Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
            Crianza(id: 'c2', nome: 'Antón', idade: 2, curso: 'curso_2_3'),
          ]),
          agora: venres,
        ),
        tema: AppTheme.temaFamilias,
        antesDeRetratar: (t) async {
          await t.tap(find.byKey(const ValueKey('selector_idade')));
        },
      );
    });

    // O-20261109-4 (ACOPROS): la lección de 0-2, por proyectos.
    testWidgets('proxecto 0-2 · $l', (tester) async {
      Proxectos02.sembrar(
          Proxectos02.fromRaw(File(Proxectos02.assetPath).readAsStringSync()));
      await capturar(
        tester,
        'proxecto-0-2-$l',
        Scaffold(
          body: SafeArea(
            child: ListView(
              padding: const EdgeInsets.all(16),
              children: [
                LeccionProxecto02(
                  mesCalendario: 10,
                  semana: 1,
                  language: lang,
                ),
              ],
            ),
          ),
        ),
        tema: AppTheme.temaFamilias,
      );
    });

    // O-20261109-5: la lección de Duolingo, un paso y el fin.
    for (final fin in [false, true]) {
      testWidgets('leccion duolingo · ${fin ? 'fin' : 'paso'} · $l',
          (tester) async {
        final lec = Leccions.lidas!.da('curso_4_5', 10, 1)!.$2;
        await capturar(
          tester,
          'leccion-duolingo-${fin ? 'fin' : 'paso'}-$l',
          LeccionDuolingoScreen(
            pasos: pasosDoDia(lec, 2, lang),
            language: lang,
            semana: CriancasStore.semana('curso_4_5', 10, 1),
            palabrasDaSemana: [for (final p in lec.novas) p.en],
            store: CriancasStore.enMemoria(const [
              Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
            ]),
            crianza: const Crianza(
                id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
            agora: DateTime(2026, 10, 6, 18),
          ),
          tema: AppTheme.temaFamilias,
          antesDeRetratar: (t) async {
            await t.tap(find.byKey(const Key('leccion_continuar')));
            if (fin) {
              for (var i = 0; i < 80; i++) {
                if (find
                    .byKey(const Key('leccion_fin'))
                    .evaluate()
                    .isNotEmpty) {
                  break;
                }
                await t.runAsync(() async {
                  await t.tap(find.byKey(const Key('leccion_continuar')));
                  await Future<void>.delayed(const Duration(milliseconds: 20));
                });
                await t.pumpAndSettle();
              }
              expect(find.byKey(const Key('leccion_fin')), findsOneWidget);
            }
          },
        );
      });
    }

    // O-20261111-1: la imagen de la escena encima de su texto, en el primer
    // paso de la lección de Duolingo y en la lección de la semana (casa y aula).
    testWidgets('escena · leccion duolingo · $l', (tester) async {
      final lec = Leccions.lidas!.da('curso_4_5', 11, 1)!.$2;
      await capturar(
        tester,
        'escena-duolingo-$l',
        LeccionDuolingoScreen(
          pasos: pasosDoDia(lec, 2, lang),
          language: lang,
          semana: CriancasStore.semana('curso_4_5', 11, 1),
          palabrasDaSemana: [for (final p in lec.novas) p.en],
          store: CriancasStore.enMemoria(const [
            Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
          ]),
          crianza: const Crianza(
              id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
          agora: DateTime(2026, 11, 2, 18),
        ),
        tema: AppTheme.temaFamilias,
      );
    });
    for (final aula in [false, true]) {
      testWidgets('escena · leccion da semana · ${aula ? 'aula' : 'casa'} · $l',
          (tester) async {
        XogosFogar.sembrar(
            XogosFogar.fromRaw(File(XogosFogar.assetPath).readAsStringSync()));
        SteamDoMes.sembrar(
            SteamDoMes.fromRaw(File(SteamDoMes.assetPath).readAsStringSync()));
        await capturar(
          tester,
          'escena-leccion-${aula ? 'aula' : 'casa'}-$l',
          Scaffold(
            backgroundColor: AppTheme.pageBg,
            body: SafeArea(
              child: SingleChildScrollView(
                child: LeccionDaSemana(
                  leccions: Leccions.lidas!,
                  cursoId: 'curso_3_4',
                  mesCalendario: 1,
                  semana: 2,
                  language: lang,
                  enAula: aula,
                ),
              ),
            ),
          ),
          tema: aula ? AppTheme.lightTheme : AppTheme.temaFamilias,
          antesDeRetratar: (t) async {
            await Scrollable.ensureVisible(t.element(find.byType(ImaxeEscena)),
                alignment: 0.25);
          },
        );
      });
    }

    // O-20261111-2: cada paso de la lección, con el dibujo de SU palabra
    // (4-5 años, unidad 3, lección 2, lunes), y el aviso de un día futuro.
    for (final (n, nome) in [
      (1, 'curl'),
      (2, 'downhill'),
      (3, 'steep'),
      (4, 'bright-orange'),
      (6, 'frase'),
    ]) {
      testWidgets('lamina do paso · $nome · $l', (tester) async {
        final lec = Leccions.lidas!.porId('curso_4_5', 'curso_4_5.03.2')!.$2;
        await capturar(
          tester,
          'leccion-paso-$nome-$l',
          LeccionDuolingoScreen(
            pasos: pasosDoDia(lec, 1, lang),
            language: lang,
            semana: CriancasStore.semana('curso_4_5', 11, 2),
            palabrasDaSemana: [for (final p in lec.novas) p.en],
            store: CriancasStore.enMemoria(const [
              Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
            ]),
            crianza: const Crianza(
                id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
            agora: DateTime(2026, 11, 9, 18),
          ),
          tema: AppTheme.temaFamilias,
          antesDeRetratar: (t) async {
            for (var i = 0; i < n; i++) {
              await t.runAsync(() async {
                await t.tap(find.byKey(const Key('leccion_continuar')));
                await Future<void>.delayed(const Duration(milliseconds: 40));
              });
              await t.pumpAndSettle();
            }
            await t.runAsync(
                () => Future<void>.delayed(const Duration(milliseconds: 120)));
          },
        );
      });
    }

    // O-20261111-4 (P2.21): 5 pasos de lección de curso_4_5 (3 compuestas,
    // 1 Fluent directo y 1 frase de gramática), en gl y es.
    for (final (n, nome) in [
      (1, 'busy-bee'),
      (2, 'land-softly'),
      (3, 'sun-wakes'),
      (4, 'hat'),
      (5, 'if-blown'),
    ]) {
      testWidgets('lamina 4-5 · $nome · $l', (tester) async {
        final lec = Leccions.lidas!.porId('curso_4_5', 'curso_4_5.07.3')!.$2;
        await capturar(
          tester,
          'leccion-4-5-$nome-$l',
          LeccionDuolingoScreen(
            pasos: pasosDoDia(lec, 1, lang),
            language: lang,
            semana: CriancasStore.semana('curso_4_5', 3, 3),
            palabrasDaSemana: [for (final p in lec.novas) p.en],
            store: CriancasStore.enMemoria(const [
              Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
            ]),
            crianza: const Crianza(
                id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
            agora: DateTime(2026, 3, 16, 18),
          ),
          tema: AppTheme.temaFamilias,
          antesDeRetratar: (t) async {
            for (var i = 0; i < n; i++) {
              await t.runAsync(() async {
                await t.tap(find.byKey(const Key('leccion_continuar')));
                await Future<void>.delayed(const Duration(milliseconds: 40));
              });
              await t.pumpAndSettle();
            }
            await t.runAsync(
                () => Future<void>.delayed(const Duration(milliseconds: 120)));
          },
        );
      });
    }
    testWidgets('na casa · aviso dun día futuro · $l', (tester) async {
      await contidoDeHoxe(tester);
      // Noviembre se lee antes, con reloj de verdad: si lo pide la pantalla
      // bajo el reloj falso, esa lectura no termina y cuelga al que venga.
      await tester.runAsync(() => contenido.loadUnidadeDoMes('curso_0_2', 11));
      await capturar(
        tester,
        'hoxe-aviso-dia-futuro-$l',
        PortalFamiliasScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          agora: DateTime(2026, 11, 11, 18),
        ),
        tema: AppTheme.temaFamilias,
        antesDeRetratar: (t) async {
          final xoves = find.byKey(const ValueKey('learn_nodo_3'));
          await Scrollable.ensureVisible(t.element(xoves), alignment: 0.5);
          await t.pumpAndSettle();
          await t.tap(xoves);
          await t.pump(const Duration(milliseconds: 600));
        },
      );
    });

    // O-20261109-3: la hoja de premios de Lúa, abierta desde la tarjeta.
    testWidgets('na casa · premios de Lúa · $l', (tester) async {
      await capturar(
        tester,
        'premios-lua-$l',
        ResultadosCrianzaScreen(
          store: CriancasStore.enMemoria(const [
            Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
          ]),
          language: lang,
          onLanguageChanged: (_) {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          agora: DateTime(2026, 10, 2, 10),
        ),
        tema: AppTheme.temaFamilias,
        antesDeRetratar: (t) async {
          await t.tap(find.byKey(const Key('lua_premios')));
        },
      );
    });

    // O-20261109-1: el registro de la primera vez, ya relleno.
    testWidgets('na casa · rexistro · $l', (tester) async {
      await capturar(
        tester,
        'rexistro-crianza-$l',
        RexistroCrianzaScreen(
          store: CriancasStore.enMemoria(const []),
          language: lang,
          onLanguageChanged: (_) {},
          primeira: true,
          onGardado: (_) {},
        ),
        tema: AppTheme.temaFamilias,
        antesDeRetratar: (t) async {
          await t.enterText(find.byKey(const Key('rexistro_nome')), 'Uxía');
          await t.tap(find.byKey(const ValueKey('rexistro_idade_4')));
        },
      );
    });

    // O-20261109-1: los resultados, con tres semanas observadas.
    testWidgets('na casa · resultados · $l', (tester) async {
      final store = CriancasStore.enMemoria(const [
        Crianza(id: 'c1', nome: 'Uxía', idade: 4, curso: 'curso_4_5'),
      ]);
      final lec = Leccions.lidas!;
      Future<void> marcar(int mes, int semana, int entende, int di) async {
        final k = CriancasStore.semana('curso_4_5', mes, semana);
        final novas = lec.da('curso_4_5', mes, semana)!.$2.novas;
        for (final (i, p) in novas.indexed) {
          if (i < di) {
            await store.observar('c1', k, p.en, Observacion.di);
          } else if (i < di + entende) {
            await store.observar('c1', k, p.en, Observacion.entende);
          }
        }
      }

      await tester.runAsync(() async {
        await marcar(9, 2, 2, 0);
        await marcar(9, 3, 2, 1);
        await marcar(9, 4, 2, 2);
        await marcar(10, 1, 1, 1);
      });
      await capturar(
        tester,
        'resultados-crianza-$l',
        ResultadosCrianzaScreen(
          store: store,
          language: lang,
          onLanguageChanged: (_) {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          agora: DateTime(2026, 10, 2, 10),
        ),
        tema: AppTheme.temaFamilias,
      );
    });

    // F5: el reto de la semana de casa, entero (4-5, noviembre, semana 1).
    testWidgets('na casa · reto da semana · $l', (tester) async {
      // Desde disco y ya leídos: un futuro del paquete abierto antes bajo el
      // reloj falso no termina nunca, ni dentro de runAsync.
      XogosFogar.sembrar(
          XogosFogar.fromRaw(File(XogosFogar.assetPath).readAsStringSync()));
      SteamDoMes.sembrar(
          SteamDoMes.fromRaw(File(SteamDoMes.assetPath).readAsStringSync()));
      final u = UnidadeDoMes.fromJson(jsonDecode(
          File('assets/content/unidades_mes/curso_4_5/unidade.03.json')
              .readAsStringSync()) as Map<String, dynamic>);
      await capturar(
        tester,
        'reto-semana-$l',
        Scaffold(
          backgroundColor: AppTheme.pageBg,
          body: SafeArea(
            child: ListView(
              padding: const EdgeInsets.all(16),
              children: [
                RetoDaSemana(hogar: u.hogar!, semana: 1, language: lang),
              ],
            ),
          ),
        ),
        tamano: const Size(412, 1500),
        tema: AppTheme.temaFamilias,
        antesDeRetratar: (t) async {
          await t.tap(find.byKey(const Key('reto_recast')));
        },
      );
    });

    // M7.3: el Planificador, con el marco del curso arriba.
    testWidgets('aula · planificador · $l', (tester) async {
      // Las unidades y la normativa se leen de disco: con reloj de verdad,
      // antes de montar la pantalla, o el indicador gira sin fin.
      await tester.runAsync(() => Future.wait([
            for (final m in [9, 10, 11, 12, 1, 2, 3, 4, 5, 6])
              contenido.loadUnidadeDoMes('curso_0_2', m),
          ]));
      Normativa.sembrar(
          Normativa.fromRaw(File(Normativa.assetPath).readAsStringSync()));
      await capturar(
        tester,
        'planificador-$l',
        PlanificadorScreen(repository: contenido, initialLanguage: lang),
        tamano: const Size(412, 1500),
      );
    });

    testWidgets('na casa · explorar · $l', (tester) async {
      await contidoDeHoxe(tester);
      await capturar(
        tester,
        'explorar-familias-$l',
        PortalFamiliasScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          agora: venres,
        ),
        tema: AppTheme.temaFamilias,
        antesDeRetratar: (tester) async {
          await tester.tap(find.byKey(const Key('pestana_explorar')));
          await tester.pumpAndSettle();
        },
      );
    });

    testWidgets('na escola · hoxe · $l', (tester) async {
      await contidoDeHoxe(tester);
      await capturar(
        tester,
        'hoxe-docentes-$l',
        PortalDocentesScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          agora: venres,
        ),
        tamano: const Size(412, 1300),
      );
    });

    // O-20261201-2: el Modo Aula en 3-4 años, entero, para comparar con
    // Na casa (la captura de arriba es de 0-2).
    testWidgets('na escola · hoxe 3-4 · $l', (tester) async {
      await contidoDeHoxe(tester);
      await tester.runAsync(() async {
        await contenido.loadCalendarioDias(cursoId: 'curso_3_4');
        await contenido.loadUnidadeDoMes('curso_3_4', 10);
      });
      await capturar(
        tester,
        'hoxe-docentes-3-4-$l',
        HoxeDocentesScreen(
          repository: contenido,
          language: lang,
          onLanguageChanged: (_) {},
          cursoId: 'curso_3_4',
          onCambiarCurso: (_) {},
          audioService: MockOfflineAudioService(),
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          agora: venres,
        ),
        tamano: const Size(412, 2600),
      );
    });

    testWidgets('na escola · recursos · $l', (tester) async {
      await contidoDeHoxe(tester);
      await capturar(
        tester,
        'recursos-docentes-$l',
        PortalDocentesScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          agora: venres,
        ),
        tamano: const Size(412, 1500),
        antesDeRetratar: (tester) async {
          await tester.tap(find.byKey(const Key('pestana_recursos')));
          await tester.pumpAndSettle();
        },
      );
    });

    testWidgets('recursos · unha canción con pulso · $l', (tester) async {
      // La de octubre, abierta desde la lista como la abre la docente. La
      // lista se lee del paquete, que es E/S real: se lee antes.
      late List<CancionConPulso> cancions;
      await tester.runAsync(() async {
        cancions = await contenido.loadCancionsConPulso();
      });
      await capturar(
        tester,
        'cancion-pulso-$l',
        CancionsConPulsoScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          initialLanguage: lang,
        ),
        tamano: const Size(412, 1300),
        antesDeRetratar: (tester) async {
          await tester.tap(find.byKey(ValueKey(cancions[1].id)));
          await tester.pumpAndSettle();
        },
      );
    });

    // M5.1: el visor del microcuento, con el de 2-3 de junio. En el aula, la
    // primera lámina con la tríada y el guion de recast abierto; en casa, la
    // pregunta de la lámina.
    for (final modo in ModoMicrocuento.values) {
      testWidgets('microcuento · ${modo.name} · $l', (tester) async {
        late UnidadeDoMes unidade;
        late RexistroDeFrases rexistro;
        await tester.runAsync(() async {
          unidade = UnidadeDoMes.fromJson(jsonDecode(await File(
                  'assets/content/unidades_mes/curso_2_3/unidade.10.json')
              .readAsString()) as Map<String, dynamic>);
          rexistro = RexistroDeFrases.fromJson(
              jsonDecode(await File(RexistroDeFrases.asset).readAsString())
                  as Map<String, dynamic>);
        });
        await capturar(
          tester,
          'microcuento-${modo.name}-$l',
          MicrocuentoScreen(
            microcuento: unidade.microcuento!,
            modo: modo,
            rexistro: rexistro,
            language: lang,
            audioService: MockOfflineAudioService(),
          ),
          tamano: Size(412, modo == ModoMicrocuento.aula ? 1900 : 1150),
          tema: modo == ModoMicrocuento.casa ? AppTheme.temaFamilias : null,
          antesDeRetratar: modo == ModoMicrocuento.aula
              ? (tester) async {
                  await tester.tap(find.byKey(const ValueKey('abrir_recast')));
                  await tester.pumpAndSettle();
                }
              : null,
        );
      });
    }

    testWidgets('creditos · $l', (tester) async {
      await capturar(
        tester,
        'creditos-$l',
        CreditsScreen(currentLanguage: lang),
        tamano: const Size(412, 1500),
      );
    });

    testWidgets('aula · lista de unidades · $l', (tester) async {
      final premios = await premiosConProgreso(tester);
      // El calendario, ya leído. Si se deja que lo lea la propia sección, la
      // lectura puede no llegar antes del retrato y la imagen sale con un
      // hueco en blanco donde va el calendario.
      final cal = await contenidoCalendario(tester);
      await capturar(
          tester,
          'aula-unidades-$l',
          UnidadesListScreen(
            repository: contenido,
            premios: premios,
            audioService: MockOfflineAudioService(),
            initialLanguage: lang,
            calendarioContenido: cal,
          ),
          // Alto suficiente para que salga el calendario del curso, que va
          // debajo de la tarjeta de la sesión.
          tamano: const Size(412, 1200));
    });

    testWidgets('aula · formación docente · $l', (tester) async {
      final premios = await premiosConProgreso(tester);
      await capturar(
        tester,
        'aula-formacion-$l',
        CapsulasAulaScreen(
          repository: contenido,
          premios: premios,
          initialLanguage: lang,
        ),
        tamano: const Size(412, 1400),
      );
    });

    testWidgets('aula · lista, pestana de 2.º ciclo · $l', (tester) async {
      final premios = await premiosConProgreso(tester);
      final cal = await contenidoCalendario(tester);
      await capturar(
        tester,
        'aula-lista-2ciclo-$l',
        UnidadesListScreen(
          repository: contenido,
          premios: premios,
          audioService: MockOfflineAudioService(),
          initialLanguage: lang,
          calendarioContenido: cal,
        ),
        tamano: const Size(412, 900),
        antesDeRetratar: (tester) async {
          await tester.tap(find.byKey(const ValueKey('tab_segundo_ciclo')));
          await tester.pumpAndSettle();
        },
      );
    });

    // La asamblea de 2.º ciclo como la abre «Comezar a asemblea» en la
    // pestaña 2.º ciclo del Modo Aula: el reproductor, el mismo que en 1.º
    // ciclo. Antes se retrataba BackstageAsambleaScreen, a la que ya no lleva
    // ningún botón, y el manual enseñaba una pantalla que la docente no ve.
    testWidgets('aula · asemblea de 2.º ciclo · $l', (tester) async {
      final asamblea = contenido.getAsambleaByMesYNivelSync(
          10, NivelEducativoSegundoCiclo.infantil4)!;
      // Como la abre la app (M4.1): material, órdenes y fórmulas de la unidad.
      await cursoTprLeido(tester);
      final daUnidade = (await tester.runAsync(() => lerAsembleaDaUnidade(
          contenido,
          cursoDoNivel(NivelEducativoSegundoCiclo.infantil4),
          10,
          lang)))!;
      await capturar(
        tester,
        'aula-2ciclo-asemblea-$l',
        AsambleaPlayerScreen(
          fases: asamblea.fases,
          subtitulo: '${nomeDoMes[asamblea.mes]!.resolve(lang)} · '
              '${asamblea.nivel.etiquetaCorta.resolve(lang)}',
          centroInteres: asamblea.centroInteres.resolve(lang),
          material: daUnidade.material,
          audioService: MockOfflineAudioService(),
          language: lang,
          ponteAoDia: contenido.ponteAoDiaSync,
          ordenes: daUnidade.ordenes,
          formulas: daUnidade.formulas,
        ),
      );
    });

    // Para quen chega novo ao grupo: o que a orde do día dá por sabido,
    // xusto antes do núcleo. O martes da primeira semana de outubro de 5.º,
    // coa orde do esquío.
    testWidgets('aula · antes da orde · $l', (tester) async {
      final asamblea = contenido.getAsambleaByMesYNivelSync(
          10, NivelEducativoSegundoCiclo.infantil5)!;
      final dia = contenido.getProgresionSync('segundo_ciclo.5')!.dia(1, 2)!;
      await capturar(
        tester,
        'aula-antes-da-orde-$l',
        AsambleaPlayerScreen(
          fases: dia.aplicarA(asamblea.fases),
          subtitulo: '${nomeDoMes[asamblea.mes]!.resolve(lang)} · '
              '${asamblea.nivel.etiquetaCorta.resolve(lang)} · '
              'S${dia.semana} ${dia.nomeDia.resolve(lang)}',
          centroInteres: asamblea.centroInteres.resolve(lang),
          audioService: MockOfflineAudioService(),
          language: lang,
          dia: dia,
          ponteAoDia: contenido.ponteAoDiaSync,
        ),
        antesDeRetratar: (tester) async {
          for (var i = 0; i < 2; i++) {
            await tester
                .tap(find.byKey(const ValueKey('player_fase_seguinte')));
            await tester.pumpAndSettle();
          }
        },
      );
    });

    testWidgets('academy · micro-rutina de setembro · $l', (tester) async {
      await capturar(
        tester,
        'academy-micro-rutina-$l',
        MicroRutinaSetembroScreen(
          initialLanguage: lang,
          curriculo: contenido
              .getCapsulaById('academy.segundo_ciclo.setembro.01')
              ?.curriculo,
        ),
        tamano: const Size(412, 2000),
        tema: AppTheme.temaFamilias,
      );
    });

    testWidgets('academy · bloques · $l', (tester) async {
      final premios = await premiosConProgreso(tester);
      final cal = await contenidoCalendario(tester);
      await capturar(
        tester,
        'academy-bloques-$l',
        BloquesListScreen(
          repository: contenido,
          premios: premios,
          initialLanguage: lang,
          calendarioContenido: cal,
        ),
        tamano: const Size(412, 1400),
        tema: AppTheme.temaFamilias,
      );
    });

    testWidgets('academy · lector de cápsula · $l', (tester) async {
      final capsula =
          contenido.getCapsulasByBloqueId('desarrollo_comunicativo').first;
      await capturar(
          tester,
          'academy-lector-$l',
          CapsulaDetailScreen(
            capsula: capsula,
            initialLanguage: lang,
            audioService: MockOfflineAudioService(),
          ),
          tema: AppTheme.temaFamilias);
    });

    testWidgets('academy · o peche de Lúa · $l', (tester) async {
      // La página de la gata es la ÚLTIMA del lector, así que para retratarla
      // hay que recorrer la cápsula entera: cuatro secciones y la reflexión,
      // que no deja pasar sin respuesta.
      final capsula =
          contenido.getCapsulasByBloqueId('desarrollo_comunicativo').first;
      expect(capsula.luaDice, isNotNull,
          reason: 'Esta cápsula ya no trae el cierre de Lúa: la captura '
              'retrataría otra pantalla sin avisar.');
      await capturar(
        tester,
        'academy-lua-peche-$l',
        CapsulaDetailScreen(
          capsula: capsula,
          initialLanguage: lang,
          audioService: MockOfflineAudioService(),
        ),
        tema: AppTheme.temaFamilias,
        antesDeRetratar: (t) async {
          final siguiente = lang == AppLanguage.gl ? 'Seguinte' : 'Siguiente';
          final verdadero = lang == AppLanguage.gl ? 'Verdadeiro' : 'Verdadero';
          for (var i = 0; i < 12; i++) {
            if (find.text(siguiente).evaluate().isEmpty) break;
            final boton = t.widget<ElevatedButton>(find.byType(ElevatedButton));
            if (boton.onPressed == null) {
              if (find.text(verdadero).evaluate().isEmpty) break;
              await t.tap(find.text(verdadero));
              await t.pumpAndSettle();
              continue;
            }
            await t.tap(find.text(siguiente));
            await t.pumpAndSettle();
          }
          expect(find.text(capsula.luaDice!.resolve(lang)), findsOneWidget,
              reason: 'La captura no llegó a la página del cierre de Lúa.');
        },
      );
    });

    testWidgets('premios · $l', (tester) async {
      final premios = await premiosConProgreso(tester);
      final calendario = await calendarioConProgreso(tester);
      await capturar(
        tester,
        'premios-$l',
        PremiosScreen(
          repository: premios,
          currentLanguage: lang,
          contadores: calendario.contadores,
        ),
        tamano: const Size(412, 2200),
      );
    });

    testWidgets('a nota para as casas · $l', (tester) async {
      // La que cierra la asamblea de octubre de 4.º de infantil: centro y núcleo de su
      // unidad del mes y la micro-rutina de casa de 2.º ciclo (M4.3).
      await cursoTprLeido(tester);
      await tester.runAsync(() async {
        await contenido.loadUnidadeDoMes('curso_3_4', 10);
      });
      final unidade = contenido.unidadeDoMesSync('curso_3_4', 10)!;
      final asamblea = contenido.getAsambleaByMesYNivelSync(
          10, NivelEducativoSegundoCiclo.infantil4)!;
      await capturar(
        tester,
        'nota-casas-$l',
        NotaParaCasasScreen(
          centroInteres: unidade.centroInteres,
          nucleo: contenido.nucleoSync(unidade),
          microRutina: asamblea.microRutinaHogar,
          // Como la abre la app: el reto de la semana 1 y su código (M4.4,
          // P10).
          reto: unidade.hogar?.daSemana(1),
          momentoDoReto: unidade.hogar?.momento,
          codigoCasa: CodigoCasa.para('curso_3_4', 10, 1)?.texto,
          language: lang,
          audioService: MockOfflineAudioService(),
        ),
        tamano: const Size(412, 1700),
      );
    });

    testWidgets('calendario · lado familia · $l', (tester) async {
      await cursoTprLeido(tester);
      final calendario = await calendarioConProgreso(tester);
      final cal = await contenidoCalendario(tester);
      await capturar(
        tester,
        'calendario-familia-$l',
        CalendarioScreen(
          store: calendario,
          contenido: cal,
          repository: contenido,
          initialLanguage: lang,
          esDocenteInicial: false,
        ),
        // El lado de la familia se abre desde «Guías para a familia»: va en
        // el naranja de casa, como en la app.
        tema: AppTheme.temaFamilias,
        // Un móvil de verdad, no un lienzo de 1800 px. El Calendario ya no es
        // una página larga: cabe en una pantalla y el mes se pasa de lado.
      );
    });

    testWidgets('calendario escola-fogar · $l', (tester) async {
      await cursoTprLeido(tester);
      final premios = await premiosConProgreso(tester);
      final calendario = await calendarioConProgreso(tester);
      final contenidoCal = await contenidoCalendario(tester);
      await capturar(
        tester,
        'calendario-$l',
        CalendarioScreen(
          store: calendario,
          contenido: contenidoCal,
          repository: contenido,
          premios: premios,
          initialLanguage: lang,
          esDocenteInicial: true,
        ),
        // Un móvil de verdad, no un lienzo de 2000 px: esa altura era la
        // prueba de que la pantalla medía 2,2 pantallas de alto.
      );
    });

    // STEAM: el hub como lo abre el Portal Docentes, una sesión del aula y
    // una de casa. La de casa existe para enseñar que NO es la del aula.
    testWidgets('steam · hub · $l', (tester) async {
      await capturar(
        tester,
        'steam-hub-$l',
        SteamHubScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          initialLanguage: lang,
          audiencia: SteamAudiencia.aula,
        ),
      );
    });

    testWidgets('steam · sesión do aula · $l', (tester) async {
      await capturar(
        tester,
        'steam-sesion-aula-$l',
        SteamSesionGuiadaScreen(
          unit: contenido.getSteamUnitByNivel('I3')!,
          audiencia: SteamAudiencia.aula,
          audioService: MockOfflineAudioService(),
          initialLanguage: lang,
        ),
        tamano: const Size(412, 1500),
      );
    });

    testWidgets('steam · sesión da casa · $l', (tester) async {
      await capturar(
        tester,
        'steam-sesion-casa-$l',
        SteamSesionGuiadaScreen(
          unit: contenido.getSteamUnitByNivel('I4')!,
          audiencia: SteamAudiencia.hogar,
          audioService: MockOfflineAudioService(),
          initialLanguage: lang,
        ),
        tamano: const Size(412, 1500),
        tema: AppTheme.temaFamilias,
      );
    });

    // STEAM el día que le toca: «Hoxe», la portada de la docente, el
    // miércoles 9 de diciembre de 2026, con el grupo de 4-5 años. La fila de
    // ciencia sale sola ese día, debajo de la asamblea, las palabras, el
    // cuento y la dinámica.
    testWidgets('steam · hoxe na aula · $l', (tester) async {
      await cursoTprLeido(tester);
      // Lo que la pantalla lee de disco, leído antes: dentro del reloj falso
      // una lectura no termina y la captura saldría sin cuento ni ciencia.
      await tester.runAsync(() async {
        await contenido.loadCuentos();
        await contenido.loadDinamicas();
        await contenido.loadSteamUnits();
      });
      await capturar(
        tester,
        'steam-hoxe-na-aula-$l',
        HoxeDocentesScreen(
          repository: contenido,
          language: lang,
          onLanguageChanged: (_) {},
          cursoId: 'curso_4_5',
          onCambiarCurso: (_) {},
          audioService: MockOfflineAudioService(),
          agora: DateTime(2026, 12, 9),
        ),
        tamano: const Size(412, 1500),
      );
    });

    // El cuento de la semana abierto desde «O día de hoxe»: octubre, semana
    // 1, jueves, 0-2 años. Arriba, las cinco palabras de hoy y su página;
    // en el texto, el inglés resaltado; debajo, las palabras de la página.
    testWidgets('conto da semana · palabras de hoxe · $l', (tester) async {
      await cursoTprLeido(tester);
      late Cuento conto;
      await tester.runAsync(() async {
        final contos =
            await contenido.loadCuentos(cursoId: 'curso_0_2', mesNumero: 2);
        conto = CirculoDoDia.contoDaSemana(contos, 1)!;
      });
      // Como a primeira vez que se abre un conto: con «Como funciona o
      // conto» despregado, igual nas dúas linguas.
      CuentoViewerScreen.despregarExplicacion();
      addTearDown(CuentoViewerScreen.despregarExplicacion);
      await capturar(
        tester,
        'conto-palabras-$l',
        CuentoViewerScreen(
          cuento: conto,
          language: lang,
          audioService: MockOfflineAudioService(),
          semanaTpr: contenido.cursoTprSync('curso_0_2')!.semanaPorOrden(2, 1),
          dia: 4,
          comoFunciona: ComoFuncionaOConto.fromRaw(
              File(ComoFuncionaOConto.assetPath).readAsStringSync()),
          ponteAoDia: contenido.ponteAoDiaSync,
        ),
        tamano: const Size(412, 1500),
      );
    });

    // O reto do conto e o que dá por sabido, aberto: «Lift the heavy branch
    // together, team!», 4-5 anos en decembro.
    testWidgets('conto · o reto dá por sabido · $l', (tester) async {
      late Cuento conto;
      await tester.runAsync(() async {
        final contos =
            await contenido.loadCuentos(cursoId: 'curso_4_5', mesNumero: 4);
        conto = contos.firstWhere((c) => c.id.startsWith('conto_067_o_neno'));
      });
      CuentoViewerScreen.pregarExplicacion();
      addTearDown(CuentoViewerScreen.despregarExplicacion);
      await capturar(
        tester,
        'conto-reto-$l',
        CuentoViewerScreen(
          cuento: conto,
          language: lang,
          audioService: MockOfflineAudioService(),
          comoFunciona: ComoFuncionaOConto.fromRaw(
              File(ComoFuncionaOConto.assetPath).readAsStringSync()),
          ponteAoDia: contenido.ponteAoDiaSync,
        ),
        tamano: const Size(412, 1500),
        tema: AppTheme.temaFamilias,
        antesDeRetratar: (tester) async {
          final fila = find.byKey(const ValueKey('reto_dadas_por_sabidas'));
          await tester.ensureVisible(fila);
          await tester.tap(fila);
          await tester.pumpAndSettle();
          await tester.ensureVisible(fila);
          await tester.pumpAndSettle();
        },
      );
    });

    // Para a crianza que chega nova a 4-5: as palabras de antes que dan por
    // sabidas as asembleas de outubro, en días de dúas ou tres.
    testWidgets('na casa · ponte ao día · $l', (tester) async {
      await capturar(
        tester,
        'casa-ponte-ao-dia-$l',
        PonteAoDiaScreen(
          ponte: contenido.ponteAoDiaSync!,
          cursoId: 'curso_4_5',
          mes: 10,
          language: lang,
          audioService: MockOfflineAudioService(),
        ),
        tamano: const Size(412, 1500),
        tema: AppTheme.temaFamilias,
      );
    });

    testWidgets('guía de inglés en casa · $l', (tester) async {
      final contenido = await contenidoCalendario(tester);
      await capturar(
        tester,
        'guia-ingles-$l',
        GuiaAtencionScreen(contenido: contenido, initialLanguage: lang),
        tamano: const Size(412, 1500),
        tema: AppTheme.temaFamilias,
      );
    });

    testWidgets('estimulación da linguaxe · $l', (tester) async {
      await capturar(
        tester,
        'estimulacion-$l',
        EstimulacionScreen(
          language: lang,
          onLanguageChanged: (_) {},
          audioService: MockOfflineAudioService(),
          initialCursoId: 'curso_3_4',
          initialMes: 1,
          enAula: false,
        ),
        tamano: const Size(412, 1500),
        tema: AppTheme.temaFamilias,
      );
    });

    // O-20261201-3: una de las cuatro secciones abierta, el juego simbólico,
    // que es contenido nuevo de O-20261130-1.
    testWidgets('estimulación · xogo simbólico · $l', (tester) async {
      await capturar(
        tester,
        'estimulacion-xogo-simbolico-$l',
        EstimulacionScreen(
          language: lang,
          onLanguageChanged: (_) {},
          audioService: MockOfflineAudioService(),
          initialCursoId: 'curso_3_4',
          initialMes: 1,
          enAula: false,
        ),
        tamano: const Size(412, 1500),
        tema: AppTheme.temaFamilias,
        antesDeRetratar: (tester) async {
          final tarxeta =
              find.byKey(const ValueKey('estimulacion_seccion_card_simbolico'));
          await tester.scrollUntilVisible(tarxeta, 300,
              scrollable: find.byType(Scrollable).first);
          await tester.tap(tarxeta);
          await tester.pumpAndSettle();
        },
      );
    });

    testWidgets('realidade aumentada con lúa · $l', (tester) async {
      await capturar(
        tester,
        'ar-lua-$l',
        ArActividadScreen(
          language: lang,
          onLanguageChanged: (_) {},
          audioService: MockOfflineAudioService(),
          initialCursoId: 'curso_3_4',
          initialMes: 1,
          enAula: false,
          arBridge: const _CapturasArBridge(),
        ),
        tamano: const Size(412, 1200),
        tema: AppTheme.temaFamilias,
      );
    });

    // O-20261126-7: las pantallas de P11, para el manual, en gl y es.
    CriancasStore tresNenos() => CriancasStore.enMemoria(const [
          Crianza(id: 'c1', nome: 'Uxía', idade: 1, curso: 'curso_0_2'),
          Crianza(id: 'c2', nome: 'Antón', idade: 3, curso: 'curso_3_4'),
          Crianza(id: 'c3', nome: 'Noa', idade: 5, curso: 'curso_4_5'),
        ]);
    Widget portalCon(CriancasStore s) => PortalFamiliasScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          criancas: s,
          agora: venres,
        );

    /// Desde el 22/12/2026 cada cosa de Hoy vive en su tarjeta: se toca la
    /// tarjeta y se baja hasta [ir]. Si falta una de las dos, el test falla:
    /// antes seguía adelante y retrataba el comienzo de Hoy con otro nombre.
    Future<void> abrirDeHoxe(WidgetTester t, String id, {Key? ir}) async {
      final tarxeta = find.byKey(ValueKey('tarxeta_$id'));
      await t.scrollUntilVisible(tarxeta, 200,
          scrollable: find
              .descendant(
                  of: find.byKey(const Key('hoxe_familias')),
                  matching: find.byType(Scrollable))
              .first);
      await t.pumpAndSettle();
      await t.tap(tarxeta);
      await t.pumpAndSettle();
      await t.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 150)));
      await t.pumpAndSettle();
      expect(find.byKey(ValueKey('pantalla_tarxeta_$id')), findsOneWidget);
      if (ir == null) return;
      expect(find.byKey(ir), findsWidgets);
      await t.ensureVisible(find.byKey(ir).first);
      await t.pumpAndSettle();
    }

    testWidgets('p11 · hoxe con tres nenos · $l', (tester) async {
      await contidoDeHoxe(tester);
      final s = tresNenos();
      await s.escoller('c2');
      await capturar(tester, 'p11-hoxe-nenos-$l', portalCon(s),
          tema: AppTheme.temaFamilias);
    });

    testWidgets('p11 · capa da semana · $l', (tester) async {
      await contidoDeHoxe(tester);
      final s = tresNenos();
      await s.escoller('c2');
      await capturar(tester, 'p11-capa-$l', portalCon(s),
          tema: AppTheme.temaFamilias,
          antesDeRetratar: (t) => abrirDeHoxe(t, 'semana'));
    });

    // O-20261228-5: la guía de cada día. La entrada del lunes en las cinco
    // edades y, de 4 a 5 años, la actividad de cada día de la semana.
    CriancasStore unNeno(String curso) => CriancasStore.enMemoria([
          Crianza(
              id: 'c1',
              nome: 'Uxía',
              idade: _idades.indexOf(curso) + 1,
              curso: curso),
        ]);
    Widget guiaDe(String curso, DateTime agora) => PortalFamiliasScreen(
          repository: contenido,
          audioService: MockOfflineAudioService(),
          currentLanguage: lang,
          onToggleLanguage: () {},
          calendario: CalendarioStore(overrideDirectory: tmp.path),
          criancas: unNeno(curso),
          agora: agora,
        );
    Future<void> abrirDia(WidgetTester t, int i) async {
      final nodo = find.byKey(ValueKey('learn_nodo_$i'));
      expect(nodo, findsOneWidget);
      await t.ensureVisible(nodo);
      await t.pumpAndSettle();
      await t.tap(nodo);
      await t.pumpAndSettle();
      expect(find.byKey(const Key('leccion_continuar')), findsOneWidget);
    }

    for (final curso in _idades) {
      testWidgets('guía do día · $curso · $l', (tester) async {
        await contidoDeHoxe(tester);
        await capturar(
          tester,
          'guia-dia-${curso.substring(6).replaceAll('_', '-')}-$l',
          guiaDe(curso, DateTime(2026, 10, 5, 18)),
          tema: AppTheme.temaFamilias,
          antesDeRetratar: (t) => abrirDia(t, 0),
        );
      });
    }
    for (final (i, nome) in const [
      'luns',
      'martes',
      'mercores',
      'xoves',
      'venres',
      'domingo',
    ].indexed) {
      testWidgets('guía da semana · $nome · $l', (tester) async {
        await contidoDeHoxe(tester);
        await capturar(
          tester,
          'guia-semana-$nome-$l',
          guiaDe('curso_4_5', DateTime(2026, 10, i == 5 ? 11 : 9, 18)),
          tema: AppTheme.temaFamilias,
          antesDeRetratar: (t) async {
            await abrirDia(t, i);
            await t.tap(find.byKey(const Key('leccion_continuar')));
            await t.pumpAndSettle();
            expect(find.byKey(const ValueKey('guia_bloco_1')), findsOneWidget);
          },
        );
      });
    }

    // O-20261226-4: las tarjetas de Hoy y las que más usa la familia.
    for (final (nome, id) in const [
      ('hoxe-tarxetas', null),
      ('hoxe-escena', 'escena'),
      ('hoxe-xogo', 'xogo'),
      ('sesion-momentos', 'sesion'),
    ]) {
      testWidgets('hoxe na casa · $nome · $l', (tester) async {
        await contidoDeHoxe(tester);
        final s = tresNenos();
        await s.escoller('c2');
        await capturar(tester, '$nome-$l', portalCon(s),
            tema: AppTheme.temaFamilias, antesDeRetratar: (t) async {
          if (id != null) return abrirDeHoxe(t, id);
          final mosaico = find.byKey(const Key('mosaico_tarxetas'));
          expect(mosaico, findsOneWidget);
          await t.ensureVisible(mosaico);
        });
      });
    }

    testWidgets('hoxe na casa · un momento do día · $l', (tester) async {
      await contidoDeHoxe(tester);
      final s = tresNenos();
      await s.escoller('c2');
      await capturar(tester, 'sesion-momento-$l', portalCon(s),
          tema: AppTheme.temaFamilias, antesDeRetratar: (t) async {
        await abrirDeHoxe(t, 'sesion', ir: const Key('hoxe_franxa_bano_noche'));
        await t.tap(find.byKey(const Key('hoxe_franxa_bano_noche')));
      });
    });

    testWidgets('p11 · volven hoxe · $l', (tester) async {
      await contidoDeHoxe(tester);
      final s = tresNenos();
      await s.escoller('c2');
      // Palabras marcadas hace tres semanas: hoy le toca volver a alguna.
      final antes = venres.subtract(const Duration(days: 21));
      final lecs = await tester.runAsync(Leccions.cargar);
      final tocaAntes = DiaQueToca.para(agora: antes);
      final lecAntes = lecs!
          .da('curso_3_4', tocaAntes.dia.mesCalendario, tocaAntes.dia.semana)!
          .$2;
      for (final pz in lecAntes.novas.take(4)) {
        await s.observar(
          'c2',
          CriancasStore.semana(
              'curso_3_4', tocaAntes.dia.mesCalendario, tocaAntes.dia.semana),
          pz.en,
          Observacion.entende,
          agora: antes,
        );
      }
      await capturar(tester, 'p11-volven-hoxe-$l', portalCon(s),
          tema: AppTheme.temaFamilias,
          antesDeRetratar: (t) => abrirDeHoxe(t, 'volven'));
    });

    testWidgets('p11 · reto de irmáns · $l', (tester) async {
      await contidoDeHoxe(tester);
      final s = tresNenos();
      await s.escoller('c2');
      await capturar(tester, 'p11-reto-irmans-$l', portalCon(s),
          tema: AppTheme.temaFamilias,
          antesDeRetratar: (t) =>
              abrirDeHoxe(t, 'semana', ir: const Key('reto_irmans_card')));
    });

    testWidgets('p11 · proba de entrada · $l', (tester) async {
      final s = tresNenos();
      await capturar(
        tester,
        'p11-proba-entrada-$l',
        ProbaEntradaScreen(
          store: s,
          crianza: s.criancas[2],
          language: lang,
          audioService: MockOfflineAudioService(),
          agora: venres,
        ),
        tema: AppTheme.temaFamilias,
        conVolta: true,
      );
    });

    for (final domingo in [false, true]) {
      testWidgets(
          'p11 · ${domingo ? 'lúa pregunta' : 'marcar en dez segundos'} · $l',
          (tester) async {
        final s = tresNenos();
        final leccions = await tester.runAsync(Leccions.cargar);
        final toca = DiaQueToca.para(agora: venres);
        final lec = leccions!
            .da('curso_3_4', toca.dia.mesCalendario, toca.dia.semana)!
            .$2;
        await capturar(
          tester,
          '${domingo ? 'p11-lua-pregunta' : 'p11-marcar'}-$l',
          MarcarEnDezSegundosScreen(
            store: s,
            crianza: s.criancas[1],
            semana: CriancasStore.semana(
                'curso_3_4', toca.dia.mesCalendario, toca.dia.semana),
            palabras: lec.novas.take(3).toList(),
            language: lang,
            audioService: MockOfflineAudioService(),
            agora: venres,
            eDomingo: domingo,
          ),
          tema: AppTheme.temaFamilias,
          conVolta: true,
        );
      });
    }

    testWidgets('p11 · tarxeta para a escola · $l', (tester) async {
      final s = tresNenos();
      await capturar(
        tester,
        'p11-tarxeta-escola-$l',
        TarxetaEscolaScreen(store: s, crianza: s.criancas[2], language: lang),
        tema: AppTheme.temaFamilias,
        conVolta: true,
      );
    });
  }
}
