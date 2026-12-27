import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart' show rootBundle;
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/audio/widgets/boton_escuchar.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/actividad_model.dart';
import 'package:descubre_con_lua/data/models/lectura_model.dart';
import 'package:descubre_con_lua/data/models/xogo_model.dart';
import 'package:descubre_con_lua/features/aprender/materias.dart';
import 'package:descubre_con_lua/features/aprender/views/actividade_screen.dart';
import 'package:descubre_con_lua/features/aprender/views/aprender_xogando_screen.dart';
import 'package:descubre_con_lua/features/aprender/views/materia_screen.dart';
import 'package:descubre_con_lua/features/aprender/views/xogar_actividade.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:descubre_con_lua/features/lectura/views/aprender_a_ler_screen.dart';

import '../../helpers/pasarela.dart';

/// O-20261226-3: por Hoy, en las cinco edades, «Aprender xogando» abre las
/// ocho tarjetas, cada una sus actividades y cada actividad entera.
const idades = {
  'curso_0_2': 1,
  'curso_2_3': 2,
  'curso_3_4': 3,
  'curso_4_5': 4,
  'curso_5_6': 5,
};

final datas = {
  'curso_0_2': DateTime(2026, 10, 6, 10),
  'curso_2_3': DateTime(2026, 9, 15, 10),
  'curso_3_4': DateTime(2027, 1, 12, 10),
  'curso_4_5': DateTime(2027, 3, 16, 10),
  'curso_5_6': DateTime(2027, 6, 8, 10),
};

const meses = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6];

/// Un catálogo de prueba completo: 8 materias por 10 meses.
CatalogoActividades catalogoDeProba(String curso) {
  Map<String, String> t(String base) => {
        'gl': '$base en galego para xogar xuntos.',
        'es': '$base en castellano para jugar juntos.',
        'en': '$base in English to play together.',
      };
  return CatalogoActividades.fromJson({
    'actividades': [
      for (final area in areasActividade)
        for (final mes in meses)
          {
            'id': '${curso}_${area}_$mes',
            'area': area,
            'nivel_evolutivo': idades[curso],
            'edad': curso,
            'mes': mes,
            'semana': 1,
            'steam_mes': 'proba',
            'franja_sugerida': 'manana',
            'modalidad': 'mini_reto',
            'duracion_segundos': 75,
            'palabras': ['Again'],
            'titulo': {
              'gl': 'Actividade $area $mes',
              'es': 'Actividad $area $mes',
              'en': 'Activity $area $mes',
            },
            'materiales_cotidianos': [t('Material $mes'), t('Outro $mes')],
            'seguridad': t('Seguridade $area $mes'),
            'guion_adulto': t('Guion $area $mes'),
            'accion_nino': t('Accion $area $mes'),
            'por_que_pasa': t('Porque $area $mes'),
            'variacion_repeticion_dia': {
              'franja': 'tarde',
              'modalidad': 'accion_tpr',
              ...t('Retomar $area $mes'),
            },
            if (curso == 'curso_0_2') 'edad_meses': [4, 12],
            'xogo': [
              for (final (tipo, frase) in const [
                ('toca', 'Que tarxeta é'),
                ('fai', 'Agora na casa'),
              ])
                {
                  'tipo': tipo,
                  'frase': {
                    'gl': '$frase gl $mes',
                    'es': '$frase es $mes',
                    'en': 'Touch the leaf',
                  },
                  'laminas': [
                    for (final l in ['folla', if (tipo == 'toca') 'pal_moon'])
                      {'clave': l, 'en': 'Leaf', 'gl': 'Folla', 'es': 'Hoja'},
                  ],
                  if (tipo == 'toca') 'resposta': 0,
                },
            ],
          },
    ],
  });
}

void main() {
  final p = Pasarela();
  setUpAll(() async {
    await p.cargar();
    for (final c in idades.keys) {
      EscenasRepositorio.poner(
          c,
          EscenasCurso.fromJson(json.decode(
              File('assets/content/escenas/escenas_$c.json')
                  .readAsStringSync()) as Map<String, dynamic>));
    }
  });
  tearDownAll(p.limpar);

  Finder chave(String k) => find.byKey(Key(k));

  Future<void> asentar(WidgetTester t) async {
    for (var i = 0; i < 4; i++) {
      await t.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 40)));
      await t.pump(const Duration(milliseconds: 100));
    }
    await t.pumpAndSettle();
  }

  Future<void> tocar(WidgetTester t, Finder f) async {
    await t.ensureVisible(f);
    await t.pumpAndSettle();
    await t.tap(f);
    await asentar(t);
    expect(t.takeException(), isNull);
  }

  Future<void> volver(WidgetTester t) async {
    await t.tap(chave('boton_atras').last);
    await asentar(t);
    expect(t.takeException(), isNull);
  }

  /// [f] empieza dentro de lo que se ve de la pantalla.
  void aVista(WidgetTester t, Finder f) {
    expect(f, findsOneWidget);
    final r = t.getRect(f);
    final ecra = t.view.physicalSize / t.view.devicePixelRatio;
    expect(r.top, greaterThanOrEqualTo(0));
    expect(r.top, lessThan(ecra.height));
    expect(r.right, lessThanOrEqualTo(ecra.width + 1));
  }

  void tamano(WidgetTester t, double letra) {
    t.view.physicalSize = const Size(360, 740);
    t.view.devicePixelRatio = 1.0;
    t.platformDispatcher.textScaleFactorTestValue = letra;
    addTearDown(t.view.reset);
    addTearDown(t.platformDispatcher.clearTextScaleFactorTestValue);
  }

  /// La actividad abierta: se juega, y en el libro está entera, con su
  /// inglés y su vuelta.
  Future<void> probarActividade(
      WidgetTester t, Actividad a, AppLanguage lang) async {
    expect(find.byType(LeccionDuolingoScreen), findsOneWidget);
    expect(find.text(a.xogo.first.frase.resolve(lang)), findsOneWidget);
    await tocar(t, chave('xogo_toca_0'));
    expect(chave('xogo_toca_acerto'), findsOneWidget);
    await tocar(t, chave('leccion_continuar'));
    expect(find.text(a.xogo.last.frase.resolve(lang)), findsOneWidget);
    await tocar(t, chave('leccion_continuar'));
    aVista(t, chave('leccion_fin'));
    await tocar(t, chave('leccion_adulto'));
    expect(find.byType(ActividadeScreen), findsOneWidget);
    aVista(t, chave('actividade_${a.id}'));
    void textos(AppLanguage l) {
      expect(find.text(a.titulo.resolve(l)), findsOneWidget);
      expect(find.text([for (final m in a.materiais) m.resolve(l)].join('\n')),
          findsOneWidget);
      for (final x in [
        a.seguridade,
        a.guionAdulto,
        a.accionNeno,
        a.porQuePasa,
        a.variacion.texto,
      ]) {
        expect(find.text(x.resolve(l)), findsOneWidget);
      }
      final voz = t.widget<BotonEscuchar>(chave('actividade_voz_${a.id}'));
      expect(voz.texto, a.guionAdulto.resolve(l));
      expect(voz.language, l);
      if (l == AppLanguage.en) {
        expect(voz.significado?.gl, a.guionAdulto.gl);
        expect(voz.significado?.es, a.guionAdulto.es);
      }
    }

    textos(lang);
    if (a.edadMeses case final m?) {
      expect(find.text('De ${m.$1} a ${m.$2} meses'), findsOneWidget);
    }
    await tocar(t, chave('actividade_ingles_${a.id}'));
    aVista(t, chave('actividade_volver_${a.id}'));
    textos(AppLanguage.en);
    await tocar(t, chave('actividade_volver_${a.id}'));
    textos(lang);
    expect(find.text(a.titulo.en), findsNothing);
    await volver(t);
    await t.tap(chave('leccion_pechar'));
    await asentar(t);
  }

  for (final c in idades.keys) {
    for (final lang in AppLanguage.deInterfaz) {
      for (final letra in [1.0, 1.6]) {
        testWidgets('$c (${lang.code}), letra $letra: aprender xogando',
            (t) async {
          tamano(t, letra);
          // La lectura de «Aprender a ler» se queda en el reloj del test
          // anterior: cada test la lee de nuevo.
          ContidoLectura.olvidar();
          rootBundle.clear();
          final catalogo = catalogoDeProba(c);
          p.contenido.addActividades(c, catalogo);
          final agora = datas[c]!;
          await t.pumpWidget(MaterialApp(
            theme: AppTheme.temaFamilias,
            home: PortalFamiliasScreen(
              repository: p.contenido,
              audioService: p.audio,
              currentLanguage: lang,
              onToggleLanguage: () {},
              premios: p.premios,
              calendario: p.store,
              criancas: CriancasStore.enMemoria([
                Crianza(id: 'c1', nome: 'Uxía', idade: idades[c]!, curso: c),
              ]),
              agora: agora,
            ),
          ));
          await asentar(t);

          await Pasarela.abrirTarxeta(t, 'aprender');
          expect(find.byType(AprenderXogandoScreen), findsOneWidget);
          aVista(t, chave('tarxeta_materia_lectura_fonologica'));
          expect(t.takeException(), isNull);

          final nomes = <String>[];
          for (final m in materias) {
            final tarxeta = chave('tarxeta_materia_${m.area}');
            final doMes = catalogo
                .daArea(m.area)
                .singleWhere((a) => a.mes == agora.month);
            expect(
                find.descendant(
                    of: tarxeta,
                    matching: find.text(doMes.titulo.resolve(lang))),
                findsOneWidget);
            nomes.add(m.nome.resolve(lang));
            await tocar(t, tarxeta);
            expect(find.byType(MateriaScreen), findsOneWidget);
            final destacada = chave('materia_actividade_${doMes.id}');
            aVista(t, destacada);

            // Arriba la del mes; debajo las otras, de septiembre a junio.
            final orde = [
              doMes,
              ...catalogo.daArea(m.area).where((a) => a != doMes),
            ];
            expect([
              for (final a in orde.skip(1)) a.mes
            ], [
              for (final x in meses)
                if (x != agora.month) x
            ]);
            // De izquierda a derecha y de arriba abajo.
            var antes = double.negativeInfinity;
            for (final a in orde) {
              final o = t.getTopLeft(chave('materia_actividade_${a.id}'));
              final lugar = o.dy * 1000 + o.dx;
              expect(lugar, greaterThan(antes), reason: a.id);
              antes = lugar;
            }

            await tocar(t, destacada);
            await probarActividade(t, doMes, lang);

            final outra = orde.last;
            await tocar(t, chave('materia_actividade_${outra.id}'));
            expect(find.byType(LeccionDuolingoScreen), findsOneWidget);
            expect(find.text(outra.xogo.first.frase.resolve(lang)),
                findsOneWidget);
            await t.tap(chave('leccion_pechar'));
            await asentar(t);

            if (m.area == 'lectura_fonologica') {
              await tocar(t, chave('materia_aprender_a_ler'));
              expect(find.byType(AprenderALerScreen), findsOneWidget);
              expect(find.byType(TabBar), findsOneWidget);
              aVista(t, find.byType(TabBar));
              await volver(t);
            } else {
              expect(chave('materia_aprender_a_ler'), findsNothing);
            }
            await volver(t);
            expect(find.byType(MateriaScreen), findsNothing);
          }
          expect(nomes, hasLength(8));
          await volver(t);
          expect(find.byType(AprenderXogandoScreen), findsNothing);
          expect(chave('tarxeta_aprender'), findsOneWidget);
        });
      }
    }
  }

  // O-20261226-5: Aprender jugando va debajo de Lúa, en el hueco del camino.
  final luns = {
    'curso_0_2': DateTime(2026, 11, 9),
    'curso_2_3': DateTime(2026, 11, 9),
    'curso_3_4': DateTime(2026, 11, 9),
    'curso_4_5': DateTime(2026, 11, 9),
    'curso_5_6': DateTime(2026, 11, 9),
  };
  for (final c in luns.keys) {
    for (final (ancho, alto, letra) in const [
      (412.0, 915.0, 1.0),
      (360.0, 740.0, 1.0),
      (360.0, 740.0, 1.6),
    ]) {
      testWidgets('$c, $ancho x $alto, letra $letra: debajo de Lúa, sin tapar',
          (t) async {
        for (final lang in AppLanguage.deInterfaz) {
          for (var dia = 0; dia < 5; dia++) {
            tamano(t, letra);
            t.view.physicalSize = Size(ancho, alto);
            await t.pumpWidget(MaterialApp(
              key: UniqueKey(),
              theme: AppTheme.temaFamilias,
              home: PortalFamiliasScreen(
                repository: p.contenido,
                audioService: p.audio,
                currentLanguage: lang,
                onToggleLanguage: () {},
                premios: p.premios,
                calendario: p.store,
                criancas: CriancasStore.enMemoria([
                  Crianza(id: 'c1', nome: 'Uxía', idade: idades[c]!, curso: c),
                ]),
                agora: luns[c]!.add(Duration(days: dia)),
              ),
            ));
            await asentar(t);
            final sitio = '$c ${lang.name} día $dia';
            final globo = chave('tarxeta_aprender');
            if (letra == 1.0 && ancho == 412.0) {
              // Se ve al abrir, sin bajar.
              expect(globo.hitTestable(), findsOneWidget, reason: sitio);
            }
            await t.scrollUntilVisible(globo, 200,
                scrollable: find.byType(Scrollable).first);
            await t.ensureVisible(globo);
            await t.pumpAndSettle();
            expect(globo, findsOneWidget, reason: sitio);
            expect(
                find.descendant(of: chave('mosaico_tarxetas'), matching: globo),
                findsNothing,
                reason: sitio);
            final g = t.getRect(globo);
            final lua = t.getRect(chave('learn_lua'));
            expect(g.top, greaterThanOrEqualTo(lua.bottom - 4), reason: sitio);
            expect(g.right, lessThanOrEqualTo(ancho), reason: sitio);
            expect(g.width, greaterThanOrEqualTo(48), reason: sitio);
            expect(g.bottom,
                lessThanOrEqualTo(t.getRect(chave('learn_camino')).bottom),
                reason: sitio);
            for (var i = 0; i < 5; i++) {
              final n = t.getRect(find.byKey(ValueKey('learn_nodo_$i')));
              expect(g.overlaps(n), isFalse, reason: '$sitio tapa el día $i');
            }
            final empezar = chave('learn_empezar');
            if (empezar.evaluate().isNotEmpty) {
              expect(g.overlaps(t.getRect(empezar)), isFalse,
                  reason: '$sitio tapa Empezar');
            }
            expect(t.takeException(), isNull, reason: sitio);
            if (dia == 0) {
              await t.tap(globo);
              await asentar(t);
              expect(find.byType(AprenderXogandoScreen), findsOneWidget);
            }
          }
        }
      });
    }
  }

  testWidgets('0 a 3: escribir habla de gesto, huella y garabato', (t) async {
    final m = materias.singleWhere((m) => m.area == 'escritura');
    for (final c in cursosSenLetras) {
      expect(m.lineaDo(c).es, 'Gesto, huella y garabato.');
      expect(m.lineaDo(c).gl, 'Xesto, pegada e garabato.');
    }
    expect(m.lineaDo('curso_3_4').es, isNot(contains('huella')));
  });

  testWidgets('sin actividades hay un aviso amable, y leer sigue abierto',
      (t) async {
    tamano(t, 1.6);
    p.contenido.addActividades('curso_3_4', const CatalogoActividades([]));
    for (final m in materias) {
      await t.pumpWidget(MaterialApp(
        theme: AppTheme.temaFamilias,
        home: MateriaScreen(
          key: ValueKey(m.area),
          materia: m,
          repository: p.contenido,
          cursoId: 'curso_3_4',
          mes: 10,
          language: AppLanguage.es,
          audioService: p.audio,
        ),
      ));
      await asentar(t);
      aVista(t, chave('materia_baleira'));
      expect(chave('materia_aprender_a_ler'),
          m.area == 'lectura_fonologica' ? findsOneWidget : findsNothing);
      expect(t.takeException(), isNull);
    }
  });

  group('con los catálogos reales', () {
    for (final c in idades.keys) {
      for (final lang in AppLanguage.deInterfaz) {
        testWidgets(
            '$c (${lang.code}): las 80 se juegan pantalla a pantalla, con '
            'letra grande y sin que nada se salga', (t) async {
          tamano(t, 1.6);
          final catalogo = CatalogoActividades.fromJson(
              json.decode(File(CatalogoActividades.ruta(c)).readAsStringSync())
                  as Map<String, dynamic>);
          expect(catalogo.actividades, hasLength(80));
          await t.runAsync(FigurasXogo.cargar);
          for (final a in catalogo.actividades) {
            expect(a.xogo, isNotEmpty, reason: a.id);
            expect(a.lamina, isNotNull, reason: a.id);
            await t.pumpWidget(MaterialApp(
              key: UniqueKey(),
              theme: AppTheme.temaFamilias,
              home: MediaQuery(
                data: const MediaQueryData(
                  size: Size(360, 740),
                  textScaler: TextScaler.linear(1.6),
                  disableAnimations: true,
                ),
                child: LeccionDuolingoScreen(
                  pasos: pasosDaActividade(a, lang),
                  language: lang,
                  audioService: p.audio,
                  semana: a.id,
                  palabrasDaSemana: const [],
                  onAdulto: () {},
                ),
              ),
            ));
            for (final x in a.xogo) {
              await t.pump(const Duration(milliseconds: 50));
              expect(find.text(x.frase.resolve(lang)), findsOneWidget,
                  reason: a.id);
              expect(chave('xogo_${x.tipo.name}'), findsOneWidget,
                  reason: a.id);
              expect(t.takeException(), isNull, reason: '${a.id} ${x.en}');
              await t.tap(chave('leccion_continuar'));
              await t.pump();
            }
            await t.pump(const Duration(milliseconds: 50));
            expect(chave('leccion_fin'), findsOneWidget, reason: a.id);
          }
        });
      }
    }
  });
}
