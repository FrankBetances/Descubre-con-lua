import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/data/models/guia_dias_model.dart';
import 'package:descubre_con_lua/data/models/leccion_model.dart';
import 'package:descubre_con_lua/data/models/steam_do_mes_model.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/cuentos/views/cuento_viewer_screen.dart';
import 'package:descubre_con_lua/features/docentes/widgets/hoxe_na_aula.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:descubre_con_lua/features/familias/widgets/pasos_da_guia.dart';
import 'package:descubre_con_lua/features/leccions/widgets/proxecto_0_2.dart';

import '../helpers/pasarela.dart';

/// O-20261228-1 y 2: la guía de cada día en casa, en las cinco edades.
const cursoProba = 'curso_4_5';

/// Las cinco, escritas a mano: si falta una sola, falla.
const idades = [
  'curso_0_2',
  'curso_2_3',
  'curso_3_4',
  'curso_4_5',
  'curso_5_6',
];
const deDousASeis = ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6'];
const meses = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6];
const capas = ['nucleo', 'mais', 'apoio'];
const linguas = [AppLanguage.gl, AppLanguage.es];

void main() {
  final p = Pasarela();
  late final GuiaDias guia;
  late final SteamDoMes steam;
  late final Leccions leccions;
  late final Proxectos02 proxectos;
  final escenasPor = <String, EscenasCurso>{};

  setUpAll(() async {
    await p.cargar();
    guia = GuiaDias.fromRaw(File(GuiaDias.assetPath).readAsStringSync());
    steam = SteamDoMes.fromRaw(File(SteamDoMes.assetPath).readAsStringSync());
    leccions = Leccions.fromRaw(File(Leccions.assetPath).readAsStringSync());
    proxectos =
        Proxectos02.fromRaw(File(Proxectos02.assetPath).readAsStringSync());
    GuiaDias.sembrar(guia);
    Leccions.sembrar(leccions);
    SteamDoMes.sembrar(steam);
    Proxectos02.sembrar(proxectos);
    // De 0 a 2 también: su escena de la semana sigue detrás de la pausa.
    for (final c in idades) {
      escenasPor[c] = EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );
      EscenasRepositorio.poner(c, escenasPor[c]);
    }
  });
  tearDownAll(p.limpar);

  /// Las 40 semanas de una edad.
  List<Semana> semanasDe(String curso) => [
        for (final m in meses)
          for (var n = 1; n <= 4; n++)
            Semana(
              curso,
              m,
              n,
              escenasPor[curso]?.da(m, n),
              curso == 'curso_0_2' ? proxectos.doMes(m) : null,
              leccions.da(curso, m, n)!.$2,
            ),
      ];

  Semana semana(String curso, int mes, int n) =>
      semanasDe(curso).firstWhere((s) => s.mes == mes && s.n == n);

  List<PasoLeccion> daGuia(Semana s, AppLanguage lang, int dia,
          {String rutina = 'bano',
          String capa = 'nucleo',
          String? nome,
          bool pasado = false}) =>
      pasosDaGuia(
        guia: guia.para(s.curso),
        leccion: s.leccion,
        escena: s.escena,
        proxecto: s.proxecto,
        semana: s.n,
        dia: dia,
        lang: lang,
        steam: steam.para(s.curso, s.mes),
        rutina: rutina,
        capa: capa,
        nome: nome,
        conto: 'Conto',
        abrirConto: () {},
        pasado: pasado,
      );

  /// Todo lo que se lee en un paso.
  Iterable<String> textos(PasoLeccion s, AppLanguage lang) sync* {
    yield s.titulo;
    yield s.texto;
    yield* [s.boton, s.rematar, s.dialogoPeche].nonNulls;
    for (final z in [
      s.peza,
      s.guia?.palabra,
      s.guia?.frase,
      ...?s.entrada?.protagonistas,
      ...?s.lista?.map((w) => w.peza),
    ].nonNulls) {
      yield z.significado?.resolve(lang) ?? '';
      yield z.xesto?.resolve(lang) ?? '';
    }
    if (s.entrada case final e?) {
      yield* [e.que, e.para, e.necesitades, e.minutos, e.vosasTres];
      yield* [e.fio, e.aberto].nonNulls;
    }
    if (s.guia case final a?) {
      for (final b in a.blocos) {
        yield b.titulo;
        yield* b.linas;
      }
      for (final d in a.datos) {
        yield d.rotulo;
        yield d.texto;
      }
      yield* [a.momento, a.seguridade, a.aoLado, a.abrirConto, a.senConto]
          .nonNulls;
    }
    if (s.conexion case final c?) yield c.texto;
    for (final w in s.lista ?? const <PalabraDaLista>[]) {
      yield w.conexion?.texto ?? '';
    }
  }

  // Choque con los datos, apuntado en el informe: una frase de la escena 4 de
  // octubre es el juego del eco y dice «repites». No se toca sin Frank.
  final daEscenaConEco =
      RegExp(r'palmada e ti repítela|palmada y tú la repites');
  final prohibido = RegExp(r'rep[ií]t[ae]', caseSensitive: false);

  Set<String> vistas(List<PasoLeccion> l) => {
        for (final s in l) ...[
          if (s.peza case final z? when z.tipo == 'palabra') z.en,
          if (s.guia?.palabra case final z?) z.en,
          for (final w in s.lista ?? const <PalabraDaLista>[]) w.peza.en,
        ],
      };

  test('las cinco edades: 40 semanas y 6 días con su guía, en gl y es', () {
    final feo = RegExp(r'\b(mal|error|fallo)\b|—|\{|\}', caseSensitive: false);
    expect(idades.toSet(), cursosConGuia);
    for (final curso in idades) {
      final semanas = semanasDe(curso);
      expect(semanas, hasLength(40), reason: curso);
      for (final s in semanas) {
        expect(s.escena != null || s.proxecto != null, isTrue,
            reason: s.toString());
        for (final lang in linguas) {
          final firmas = <String>{};
          for (final dia in GuiaDias.orde) {
            final onde = '$s ${lang.name} día $dia';
            final pasos = daGuia(s, lang, dia);
            final e = pasos.first.entrada;
            expect(e, isNotNull, reason: onde);
            expect(e!.protagonistas, hasLength(3), reason: onde);
            expect(e.necesitades, isNotEmpty, reason: onde);
            expect(e.que, isNotEmpty, reason: onde);
            expect(e.para, isNotEmpty, reason: onde);
            final propios = pasos.where((x) => x.guia != null).toList();
            expect(propios, hasLength(dia == 1 || dia == 7 ? 3 : 1),
                reason: onde);
            for (final x in propios) {
              expect(x.guia!.blocos, hasLength(3), reason: onde);
              for (final b in x.guia!.blocos) {
                expect(b.linas.length, inInclusiveRange(1, 3),
                    reason: '$onde: ${b.titulo} ${b.linas}');
              }
            }
            // Ninguna línea se cae por un hueco sin su dato.
            final d = guia.para(curso).dias[dia]!;
            final martesPalabra = dia == 2 && curso == 'curso_0_2';
            final b = propios.first.guia!.blocos;
            expect(b[0].linas,
                hasLength((martesPalabra ? d.fasPalabra : d.fas).length),
                reason: onde);
            expect(b[1].linas, hasLength(d.esperas.length), reason: onde);
            if (dia == 3 || dia == 4) {
              final g = propios.single.guia!;
              expect(g.seguridade, isNotNull, reason: onde);
              expect(g.frase, isNotNull, reason: onde);
              expect(g.datos.last.texto, isNotEmpty, reason: onde);
            }
            if (dia == 2) {
              expect(propios.single.guia!.momento, isNotEmpty, reason: onde);
              expect(propios.single.guia!.frase, isNotNull, reason: onde);
            }
            firmas.add(b.expand((x) => x.linas).join());
            expect(pasos.where((x) => x.pausa), hasLength(1), reason: onde);
            for (final x in pasos) {
              final datos = <String>{
                for (final z in [
                  x.peza,
                  x.guia?.palabra,
                  x.guia?.frase,
                  ...?x.entrada?.protagonistas,
                  ...?x.lista?.map((w) => w.peza),
                ].nonNulls) ...[
                  z.significado?.resolve(lang) ?? '',
                  z.xesto?.resolve(lang) ?? '',
                ],
              };
              for (final t in textos(x, lang)) {
                expect(
                    prohibido.hasMatch(t) &&
                        !daEscenaConEco.hasMatch(t) &&
                        !datos.contains(t),
                    isFalse,
                    reason: '$onde: $t');
                // El significado y el gesto de una palabra son su dato
                // («Bad» es «Mal»): la regla es para lo que escribe la guía.
                if ((x.guia != null || x.entrada != null) &&
                    !datos.contains(t)) {
                  expect(feo.hasMatch(t), isFalse, reason: '$onde: $t');
                }
              }
            }
          }
          expect(firmas, hasLength(6), reason: '$s ${lang.name}');
        }
      }
    }
  });

  test('toda protagonista tiene lámina, gesto, significado y conexión', () {
    for (final curso in idades) {
      for (final s in semanasDe(curso)) {
        for (final lang in linguas) {
          final pasos = daGuia(s, lang, 1);
          for (final z in pasos.first.entrada!.protagonistas) {
            final onde = '$s ${lang.name} ${z.en}';
            expect(z.lamina, isNotNull, reason: onde);
            expect(z.xesto?.resolve(lang), isNotEmpty, reason: onde);
            expect(z.significado?.resolve(lang), isNotEmpty, reason: onde);
          }
          // De 0 a 2 los datos no traen conexiones.
          for (final x in pasos.where((x) => x.guia?.palabra != null)) {
            expect(x.guia!.conexion, s.proxecto != null ? isNull : isNotNull,
                reason: '$s ${lang.name} ${x.guia!.palabra!.en}');
          }
        }
      }
    }
  });

  test('no se pierde ni una palabra, pregunta, paso ni repaso (R-3569)', () {
    for (final curso in deDousASeis) {
      for (final s in semanasDe(curso)) {
        final e = s.escena!;
        final semana = <String>{};
        for (final lang in linguas) {
          for (var dia = 1; dia <= 5; dia++) {
            final onde = '$s ${lang.name} día $dia';
            final vello = pasosDaEscena(e, lang, leccion: s.leccion, dia: dia);
            final novo = daGuia(s, lang, dia);
            expect(
              vistas(novo),
              containsAll(<String>{
                for (final x in vello)
                  if (x.peza case final z? when z.tipo == 'palabra') z.en,
                for (final w in e.palabrasDelDia(dia)) w.en,
              }),
              reason: onde,
            );
            semana.addAll(vistas(novo));
            // Las nuevas que iban delante siguen el lunes (sin distinguir
            // mayúsculas: la escena escribe la suya).
            if (dia == 1) {
              expect(
                {for (final en in vistas(novo)) en.trim().toLowerCase()},
                containsAll(<String>[
                  for (final z
                      in s.leccion.novas.where((z) => z.en.isNotEmpty).take(3))
                    z.en.trim().toLowerCase(),
                ]),
                reason: onde,
              );
            }
            List<String> preguntas(List<PasoLeccion> l) => [
                  for (final x in l)
                    if (x.peza case final z? when z.tipo == 'frase') z.en,
                ];
            expect(preguntas(novo), preguntas(vello), reason: onde);
            expect([for (final x in novo) x.dialogo?.en].nonNulls,
                [for (final x in vello) x.dialogo?.en].nonNulls,
                reason: onde);
            expect([
              for (final x in novo)
                for (final w in x.voces) w.en
            ], [
              for (final x in vello)
                for (final w in x.voces) w.en
            ], reason: onde);
          }
        }
        expect(
          semana,
          containsAll(<String>{
            for (var d = 1; d <= 4; d++)
              for (final w in e.palabrasDelDia(d)) w.en,
          }),
          reason: e.id,
        );
      }
    }
  });

  test('de 0 a 2: cada día las palabras de la semana, la canción y la rima',
      () {
    for (final s in semanasDe('curso_0_2')) {
      for (final lang in linguas) {
        for (final dia in GuiaDias.orde) {
          final onde = '$s ${lang.name} día $dia';
          final vello = pasosDoProxecto(s.proxecto!, s.n, lang);
          final novo = daGuia(s, lang, dia);
          expect(
            vistas(novo),
            containsAll(<String>{
              for (final w in s.proxecto!.daSemana(s.n)) w.en,
            }),
            reason: onde,
          );
          final despois = novo.sublist(novo.indexWhere((x) => x.pausa) + 1);
          // La canción y la rima cierran.
          final cola = vello.where((x) => x.peza?.tipo != 'palabra').toList();
          expect(
              despois
                  .sublist(despois.length - cola.length)
                  .map((x) => x.titulo),
              cola.map((x) => x.titulo),
              reason: onde);
          expect(despois.last.peza?.en, s.proxecto!.rimaEn, reason: onde);
          // Y nada de la escena de la semana se pierde.
          final escena =
              pasosDaEscena(s.escena!, lang, leccion: s.leccion, dia: dia);
          expect(
              {for (final en in vistas(novo)) en.toLowerCase()},
              containsAll(<String>[
                for (final x in escena)
                  if (x.peza case final z? when z.tipo == 'palabra')
                    z.en.toLowerCase(),
              ]),
              reason: onde);
          List<String> preguntas(List<PasoLeccion> l) => [
                for (final x in l)
                  if (x.toca != null) x.peza!.en,
              ];
          expect(preguntas(novo), preguntas(escena), reason: onde);
          expect([
            for (final x in novo)
              for (final w in x.voces) w.en
          ], [
            for (final x in escena)
              for (final w in x.voces) w.en
          ], reason: onde);
        }
      }
    }
  });

  test('de 0 a 2 nada espera que hable ni pregunta qué pasará', () {
    final habla =
        RegExp(r'diga|conteste|responda|adiviñe|adivine|elija|escolla');
    final nomeado = RegExp(r'\b(el|al|del|o|ao|do) (niño|neno|bebé)\b',
        caseSensitive: false);
    for (final s in semanasDe('curso_0_2')) {
      for (final lang in linguas) {
        for (final dia in GuiaDias.orde) {
          final pasos = daGuia(s, lang, dia);
          for (final x in pasos.where((x) => x.eDaGuia)) {
            for (final t in textos(x, lang)) {
              expect(t, isNot(contains('crees que')), reason: '$s $dia');
              expect(t, isNot(contains('cres que')), reason: '$s $dia');
            }
          }
          for (final x in pasos.where((x) => x.guia != null)) {
            for (final l in x.guia!.blocos[1].linas) {
              expect(habla.hasMatch(l), isFalse, reason: l);
              expect(l, isNot(contains('palabra')));
            }
          }
        }
      }
    }
    // Lo que escribe la guía nunca dice «el niño» ni «el bebé». El gesto de
    // cada palabra viene de sus datos y entra por el hueco {xesto}.
    final g = guia.para('curso_0_2');
    for (final lang in linguas) {
      for (final d in g.dias.values) {
        for (final t in [
          d.que,
          d.para,
          ...d.fas,
          ...d.fasPalabra,
          ...d.esperas,
          ...d.respondes,
        ]) {
          expect(nomeado.hasMatch(t.resolve(lang)), isFalse,
              reason: t.resolve(lang));
        }
      }
      for (final k in ['esperas_titulo', 'neno', 'ao_lado']) {
        expect(nomeado.hasMatch(g.texto(k, lang)), isFalse, reason: k);
      }
    }
  });

  test('el martes lleva el cuidado de su momento, en las cinco edades', () {
    expect(guia.coidadoMomentos.keys.toSet(), guia.momentos.keys.toSet());
    expect(guia.coidadoMomentos.keys.toSet(), Crianza.rutinasValidas.toSet());
    final salta =
        RegExp(r'haz lo que dice|fai o que di\b', caseSensitive: false);
    for (final curso in idades) {
      for (final s in semanasDe(curso)) {
        for (final lang in linguas) {
          for (final capa in capas) {
            for (final rutina in Crianza.rutinasValidas) {
              final onde = '$s ${lang.name} $capa $rutina';
              final pasos = daGuia(s, lang, 2, rutina: rutina, capa: capa);
              final g = pasos.firstWhere((x) => x.guia != null).guia!;
              expect(g.momento, guia.momentos[rutina]!.resolve(lang),
                  reason: onde);
              expect(
                  g.seguridade,
                  '${guia.texto('con_coidado', lang)}: '
                  '${guia.coidadoMomentos[rutina]!.resolve(lang)}',
                  reason: onde);
              expect(g.aoLado, isNull, reason: onde);
              for (final x in pasos.where((x) => x.eDaGuia)) {
                for (final t in textos(x, lang)) {
                  expect(salta.hasMatch(t), isFalse, reason: '$onde: $t');
                }
              }
            }
          }
        }
      }
    }
  });

  test('cada edad tiene sus 10 experimentos con lo que hace falta en casa', () {
    for (final curso in idades) {
      final ids = {
        for (final e in steam.experimentos)
          if (e.curso == curso) e.id,
      };
      expect(ids, hasLength(10), reason: curso);
      for (final id in ids) {
        final m = guia.materiais[id];
        expect(m, isNotNull, reason: id);
        expect(m!.semanas, hasLength(3), reason: id);
        for (final t in [m.enteiro, ...m.semanas]) {
          expect(t.gl, isNotEmpty, reason: id);
          expect(t.es, isNotEmpty, reason: id);
        }
      }
    }
  });

  test(
      'de 0 a 3 ni los pasos de casa ni los materiales nombran piezas pequeñas',
      () {
    final pequeno = RegExp(
        r'(?<![a-záéíóúñ])(noz|noces|nuez|nueces|uvas?|globos?|moedas?|'
        r'monedas?|botón|botóns|botones|canicas?|imán|imáns|imanes)'
        r'(?![a-záéíóúñ])',
        caseSensitive: false);
    for (final e in steam.experimentos) {
      if (e.curso != 'curso_0_2' && e.curso != 'curso_2_3') continue;
      final m = guia.materiais[e.id]!;
      for (final t in [...e.casa, m.enteiro, ...m.semanas]) {
        for (final l in [t.gl, t.es]) {
          expect(pequeno.hasMatch(l), isFalse, reason: '${e.id}: $l');
        }
      }
    }
    // Ni la frase inglesa del miércoles y del jueves.
    final english = RegExp(
        r'\b(nuts?|grapes?|coins?|buttons?|marbles?|magnets?|balloons?)\b',
        caseSensitive: false);
    for (final curso in ['curso_0_2', 'curso_2_3']) {
      for (final s in semanasDe(curso)) {
        for (final dia in [3, 4]) {
          final f = daGuia(s, AppLanguage.es, dia)
              .firstWhere((x) => x.guia != null)
              .guia!
              .frase!;
          expect(english.hasMatch(f.en), isFalse, reason: '$s $dia: ${f.en}');
        }
      }
    }
  });

  test('con dos protagonistas ningún texto dice tres', () {
    final tres = RegExp(r'\btres\b', caseSensitive: false);
    for (final s in semanasDe('curso_0_2')) {
      for (final lang in linguas) {
        for (final dia in GuiaDias.orde) {
          final pasos = pasosDaGuia(
            guia: guia.para(s.curso),
            leccion: s.leccion,
            proxecto: s.proxecto,
            semana: s.n,
            dia: dia,
            lang: lang,
            steam: steam.para(s.curso, s.mes),
            conto: 'Conto',
            cupo: 2,
          );
          expect(pasos.first.entrada!.protagonistas, hasLength(2));
          // La canción y «One, two, three» pueden contar: eso es suyo.
          final datos = [
            for (final w in [
              for (final w in s.proxecto!.palabras) (w.significado, w.xesto),
              for (final c in s.proxecto!.capasDaSemana(s.n).values) ...[
                for (final z in c.pezas)
                  if (z.xesto case final x?) (z.significado ?? x, x),
                for (final r in c.rutinas.values) (r.xesto, r.xesto),
              ],
            ])
              for (final t in [w.$1, w.$2])
                t.resolve(lang).toLowerCase().replaceFirst(RegExp(r'[.]$'), ''),
          ];
          // Primero los largos: uno corto partiría el gesto entero.
          datos.sort((a, b) => b.length.compareTo(a.length));
          String propio(String t) => datos.fold(
              t.toLowerCase(), (x, d) => d.isEmpty ? x : x.replaceAll(d, ''));
          for (final x in pasos.where((x) => x.eDaGuia)) {
            for (final t in textos(x, lang)) {
              expect(tres.hasMatch(propio(t)), isFalse, reason: '$s $dia: $t');
            }
          }
        }
      }
    }
  });

  test('el martes, en las tres capas, el significado no es un gesto', () {
    bool existe(String r) => File(r).existsSync();
    for (final curso in idades) {
      for (final s in semanasDe(curso)) {
        final rutinas = s.proxecto?.capasDaSemana(s.n) ?? s.escena!.capas;
        for (final lang in linguas) {
          final gestos = <String>{
            for (final w in s.proxecto?.palabras ?? const <PalabraProxecto>[])
              w.xesto.resolve(lang),
            for (final w
                in s.escena?.palabras.values ?? const <PalabraEscena>[])
              if (w.xesto case final x?) x.resolve(lang),
          };
          for (final capa in capas) {
            for (final rutina in Crianza.rutinasValidas) {
              final onde = '$s ${lang.name} $capa $rutina';
              final r = rutinas[capa]!.rutinas[rutina]!;
              final g = daGuia(s, lang, 2, rutina: rutina, capa: capa)
                  .firstWhere((x) => x.guia != null)
                  .guia!;
              final f = g.frase!;
              final sig = f.significado!.resolve(lang);
              expect(f.en.toLowerCase(), r.en.toLowerCase(), reason: onde);
              expect(gestos, isNot(contains(sig)), reason: onde);
              if (capa == 'apoio' || s.proxecto != null) {
                expect(f.tipo, 'palabra', reason: onde);
                expect(sig, isNot(r.xesto.resolve(lang)), reason: onde);
                expect(g.blocos.first.linas, hasLength(3), reason: onde);
              }
              final base = voiceAssetPath(VoiceStyle.tutor, sig, lang);
              expect(
                  existe(base) ||
                      existe(base.replaceFirst(
                          'assets/voice/', 'assets/voice_pack/')),
                  isTrue,
                  reason: '$onde: $sig');
            }
          }
        }
      }
    }
  });

  test('ninguna línea deja fuera a las niñas', () {
    final raw = File(GuiaDias.assetPath).readAsStringSync();
    expect(RegExp(r'con él\b|faino con el\b|ábrazalo|abrázalo').hasMatch(raw),
        isFalse);
  });

  test('el día de repaso: las que vuelven, sin nuevas ni preguntas', () {
    for (final curso in idades) {
      final s = semanasDe(curso)[4];
      final vuelven =
          semanasDe(curso)[0].leccion.novas.take(8).toList(growable: false);
      for (final dia in GuiaDias.orde) {
        final pasos = pasosDaGuia(
          guia: guia.para(curso),
          leccion: s.leccion,
          escena: s.escena,
          proxecto: s.proxecto,
          semana: s.n,
          dia: dia,
          lang: AppLanguage.es,
          steam: steam.para(curso, s.mes),
          vuelven: vuelven,
        );
        expect(
            pasos.last.lista!.map((w) => w.peza.en), vuelven.map((z) => z.en));
        expect(pasos.where((x) => x.pausa || x.dialogo != null), isEmpty);
        expect(pasos.first.entrada!.protagonistas.map((z) => z.en),
            vuelven.take(3).map((z) => z.en));
      }
    }
  });

  test('las preguntas de registro salen de las palabras del día', () {
    for (final curso in idades) {
      final s = semanasDe(curso)[0];
      final tres = daGuia(s, AppLanguage.es, 1)
          .first
          .entrada!
          .protagonistas
          .map((z) => z.en)
          .toList();
      for (final dia in [1, 5, 7]) {
        expect(daGuia(s, AppLanguage.es, dia).first.rexistro!.map((z) => z.en),
            tres);
      }
      for (final dia in [2, 3, 4]) {
        expect(
            daGuia(s, AppLanguage.es, dia).first.rexistro!.map((z) => z.en),
            (s.proxecto != null
                    ? s.proxecto!.daSemana(s.n).map((w) => w.en)
                    : s.escena!.palabrasDelDia(dia).map((w) => w.en))
                .take(4),
            reason: '$curso $dia');
      }
    }
  });

  test('todo el inglés y su significado que se puede tocar tiene grabación',
      () {
    bool existe(String r) => File(r).existsSync();
    final mudo = <String>{};
    for (final curso in idades) {
      for (final s in semanasDe(curso)) {
        for (final lang in linguas) {
          void en(String t) {
            if (!voiceAssetCandidates(
                    estiloIngles(t, paraNeno: true), t, AppLanguage.en)
                .any(existe)) {
              mudo.add('$s · en · $t');
            }
          }

          void peza(PezaDaLeccion z) {
            en(z.en);
            if (z.significado case final x?) {
              final base =
                  voiceAssetPath(VoiceStyle.tutor, x.resolve(lang), lang);
              if (!existe(base) &&
                  !existe(base.replaceFirst(
                      'assets/voice/', 'assets/voice_pack/'))) {
                mudo.add('$s · ${lang.name} · ${x.resolve(lang)}');
              }
            }
          }

          void paso(PasoLeccion x) {
            [
              x.peza,
              x.guia?.palabra,
              x.guia?.frase,
              ...?x.entrada?.protagonistas,
            ].nonNulls.forEach(peza);
            for (final w in x.lista ?? const <PalabraDaLista>[]) {
              peza(w.peza);
              if (w.conexion case final c?) en(c.con.en);
            }
            if (x.guia?.conexion case final c?) en(c.con.en);
            if (x.conexion case final c?) en(c.con.en);
            if (x.dialogo case final d?) {
              en(d.en);
              en(d.respuesta);
            }
            for (final w in x.voces) {
              en(w.en);
            }
          }

          for (final dia in GuiaDias.orde) {
            daGuia(s, lang, dia).forEach(paso);
          }
          // Lo que cambia con la capa y la rutina es el martes.
          for (final capa in capas) {
            for (final rutina in Crianza.rutinasValidas) {
              daGuia(s, lang, 2, rutina: rutina, capa: capa)
                  .where((x) => x.guia != null)
                  .forEach(paso);
            }
          }
        }
      }
    }
    expect(mudo, isEmpty,
        reason: '${mudo.length} mudas:\n${mudo.take(30).join('\n')}');
  });

  Future<void> esperar(WidgetTester t) async {
    await t.runAsync(
        () => Future<void>.delayed(const Duration(milliseconds: 250)));
    await Pasarela.asentar(t);
  }

  Future<void> abrirHoxe(WidgetTester t, DateTime agora,
      {String curso = cursoProba,
      AppLanguage lang = AppLanguage.es,
      Size tam = const Size(390, 844),
      double escala = 1.0}) async {
    t.view.physicalSize = tam;
    t.view.devicePixelRatio = 1.0;
    addTearDown(t.view.reset);
    final store = CriancasStore.enMemoria([
      Crianza(
          id: 'c1',
          nome: 'Uxía',
          idade: const {
            'curso_0_2': 1,
            'curso_2_3': 2,
            'curso_3_4': 3,
            'curso_4_5': 4,
            'curso_5_6': 5,
          }[curso]!,
          curso: curso),
    ]);
    await t.pumpWidget(MaterialApp(
      // Cada llamada, una app nueva: sin esto queda abierta la de antes.
      key: UniqueKey(),
      theme: AppTheme.temaFamilias,
      builder: (c, child) => MediaQuery(
        data: MediaQuery.of(c).copyWith(textScaler: TextScaler.linear(escala)),
        child: child!,
      ),
      home: PortalFamiliasScreen(
        repository: p.contenido,
        audioService: p.audio,
        currentLanguage: lang,
        onToggleLanguage: () {},
        premios: p.premios,
        calendario: p.store,
        criancas: store,
        agora: agora,
      ),
    ));
    for (var i = 0; i < 12; i++) {
      await esperar(t);
      if (find.byKey(const ValueKey('learn_nodo_0')).evaluate().isNotEmpty &&
          find.byKey(const Key('learn_lua')).evaluate().isNotEmpty) {
        break;
      }
    }
    // El cuento de la semana llega por su lado.
    await esperar(t);
    await esperar(t);
  }

  Finder nodo(int i) => find.byKey(ValueKey('learn_nodo_$i'));
  Future<void> tocar(WidgetTester t, Finder f) async {
    await t.ensureVisible(f);
    await Pasarela.asentar(t);
    await t.tap(f);
    await esperar(t);
  }

  Future<void> seguir(WidgetTester t) =>
      tocar(t, find.byKey(const Key('leccion_continuar')));

  // Viernes 9 de octubre de 2026.
  final venres = DateTime(2026, 10, 9, 18);
  final domingo = DateTime(2026, 10, 11, 18);

  for (final curso in idades) {
    testWidgets('$curso: los seis nodos abren su actividad propia', (t) async {
      const titulos = [
        'Lunes: Conoce',
        'Martes: Úsala en casa',
        'Miércoles: Dila en el experimento',
        'Jueves: Prueba',
        'Viernes: Cuéntala',
        'Domingo: Recuerda',
      ];
      for (var i = 0; i < 6; i++) {
        await abrirHoxe(t, i == 5 ? domingo : venres, curso: curso);
        expect(nodo(5), findsOneWidget);
        expect(find.byKey(const Key('learn_dia_pasado')), findsOneWidget);
        await tocar(t, nodo(i));
        expect(find.text(titulos[i]), findsOneWidget, reason: titulos[i]);
        expect(find.text('Empezamos'), findsOneWidget);
        expect(find.byKey(const Key('guia_fio')),
            i == 0 ? findsOneWidget : findsNothing);
        await seguir(t);
        expect(find.byKey(const ValueKey('guia_bloco_1')), findsOneWidget,
            reason: titulos[i]);
        await t.scrollUntilVisible(
          find.byKey(const ValueKey('guia_bloco_3')),
          200,
          scrollable: find
              .descendant(
                of: find.byKey(const Key('leccion_paso')),
                matching: find.byType(Scrollable),
              )
              .first,
        );
      }
    });
  }

  testWidgets('Abrir el cuento abre el visor', (t) async {
    await abrirHoxe(t, venres);
    await tocar(t, nodo(4));
    await seguir(t);
    expect(find.byKey(const Key('guia_conto')), findsOneWidget);
    await tocar(t, find.byKey(const Key('guia_abrir_conto')));
    expect(find.byType(CuentoViewerScreen), findsOneWidget);
  });

  testWidgets('en la pausa: Seguir jugando sigue y Terminar llega al final',
      (t) async {
    for (final rematar in [false, true]) {
      await abrirHoxe(t, venres);
      await tocar(t, nodo(1));
      for (var i = 0; i < 3; i++) {
        await seguir(t);
      }
      expect(find.text('Lo de hoy ya está.'), findsOneWidget);
      expect(find.text('Seguir jugando con Lúa'), findsOneWidget);
      if (rematar) {
        await tocar(t, find.byKey(const Key('leccion_rematar')));
        expect(find.byKey(const Key('leccion_fin')), findsOneWidget);
      } else {
        await seguir(t);
        expect(find.textContaining('Pregunta 1 de'), findsOneWidget);
      }
    }
  });

  for (final curso in idades) {
    testWidgets('$curso: la rueda, nada tapa un día en gl y es, a 360 y 390',
        (t) async {
      for (final ancho in [360.0, 390.0]) {
        for (final lang in linguas) {
          // De lunes a domingo, para ver «Empezar» bajo cada verbo.
          for (final agora in [
            for (var d = 5; d <= 9; d++) DateTime(2026, 10, d, 18),
            domingo,
          ]) {
            await abrirHoxe(t, agora,
                curso: curso, lang: lang, tam: Size(ancho, 844));
            final tapan = [
              for (final k in ['learn_lua', 'learn_globo'])
                (k, t.getRect(find.byKey(Key(k)))),
            ];
            for (var i = 0; i < 6; i++) {
              final r = t.getRect(nodo(i));
              expect(r.left, greaterThanOrEqualTo(0));
              expect(r.right, lessThanOrEqualTo(ancho));
              for (final (k, o) in tapan) {
                expect(r.overlaps(o), isFalse,
                    reason:
                        '$k tapa el nodo $i · $ancho · ${lang.name} $agora');
              }
            }
            // «Empezar» no roza el verbo del día anterior, ni al flotar.
            final empezar = find.byKey(const Key('learn_empezar'));
            if (empezar.evaluate().isNotEmpty) {
              final r = t.getRect(empezar);
              for (var i = 0; i < 6; i++) {
                for (final e in find
                    .descendant(of: nodo(i), matching: find.byType(Text))
                    .evaluate()) {
                  if ((e.widget as Text).data == 'EMPEZAR') continue;
                  final o = t.getRect(find.byElementPredicate((x) => x == e));
                  expect(r.inflate(3).overlaps(o), isFalse,
                      reason: 'Empezar roza ${(e.widget as Text).data} · '
                          '$ancho ${lang.name} $agora');
                }
              }
            }
            expect(find.byKey(const Key('learn_dia_pasado')),
                agora.weekday == 1 ? findsNothing : findsOneWidget);
            expect(t.takeException(), isNull);
          }
        }
      }
    });
  }

  for (final curso in idades) {
    testWidgets('$curso: a 360 px y letra 1,8 ningún paso de la guía desborda',
        (t) async {
      t.view.physicalSize = const Size(360, 780);
      t.view.devicePixelRatio = 1.0;
      addTearDown(t.view.reset);
      final e = semana(curso, 10, 2);
      for (final lang in linguas) {
        for (final dia in GuiaDias.orde) {
          final pasos =
              daGuia(e, lang, dia, nome: 'Uxía', pasado: true, capa: 'apoio')
                  .where((s) => s.eDaGuia)
                  .toList();
          for (final (i, s) in pasos.indexed) {
            await t.pumpWidget(MaterialApp(
              theme: AppTheme.temaFamilias,
              builder: (c, child) => MediaQuery(
                data: MediaQuery.of(c)
                    .copyWith(textScaler: const TextScaler.linear(1.8)),
                child: child!,
              ),
              home: LeccionDuolingoScreen(
                key: ValueKey('$curso$lang$dia$i'),
                pasos: [s, if (s.pausa) s],
                language: lang,
                audioService: p.audio,
                semana: 'x',
                palabrasDaSemana: const [],
              ),
            ));
            await esperar(t);
            final lista = find
                .descendant(
                  of: find.byKey(const Key('leccion_paso')),
                  matching: find.byType(Scrollable),
                )
                .first;
            if (s.lista != null) {
              final fila =
                  find.byKey(ValueKey('guia_abrir_${s.lista!.first.peza.en}'));
              await t.scrollUntilVisible(fila, 100, scrollable: lista);
              await t.tap(fila);
              await Pasarela.asentar(t);
            }
            for (var n = 0; n < 12; n++) {
              await t.drag(lista, const Offset(0, -300));
              await t.pump(const Duration(milliseconds: 100));
            }
            expect(t.takeException(), isNull,
                reason: '${lang.name} día $dia: ${s.titulo}');
          }
        }
      }
    });
  }

  testWidgets('a 390 x 844 el primer bloque se ve sin bajar', (t) async {
    await abrirHoxe(t, venres);
    await tocar(t, nodo(0));
    await seguir(t);
    final bloco = t.getRect(find.byKey(const ValueKey('guia_bloco_1')));
    final folla = t.getRect(find.byKey(const Key('leccion_paso')));
    expect(bloco.top, lessThan(folla.bottom - 80));
  });

  testWidgets('la caja de Hoy se toca y abre lo de hoy', (t) async {
    await abrirHoxe(t, venres);
    expect(find.byKey(const Key('learn_banner_play')), findsOneWidget);
    await tocar(t, find.byKey(const Key('learn_banner_play')));
    expect(find.text('Viernes: Cuéntala'), findsOneWidget);
  });

  testWidgets('el reloj dura los minutos del día', (t) async {
    for (final (i, min) in [(1, 3), (3, 10)]) {
      await abrirHoxe(t, venres);
      await tocar(t, nodo(i));
      expect(find.textContaining('En juego · $min min'), findsOneWidget);
    }
  });

  testWidgets('el jueves manda el niño, con su nombre en la caja de Hoy',
      (t) async {
    final xoves = DateTime(2026, 10, 8, 18);
    for (final (lang, texto) in [
      (
        AppLanguage.es,
        'El experimento de la semana, y hoy manda Uxía. 10 minutos.'
      ),
      (
        AppLanguage.gl,
        'O experimento da semana, e hoxe manda Uxía. 10 minutos.'
      ),
    ]) {
      await abrirHoxe(t, xoves, lang: lang);
      expect(find.text(texto), findsOneWidget);
    }
    final e = semana(cursoProba, 10, 1);
    for (final lang in linguas) {
      final sen = daGuia(e, lang, 4).first.entrada!.que;
      expect(
          sen,
          endsWith(lang == AppLanguage.gl
              ? 'manda o teu neno ou a túa nena.'
              : 'manda tu niño o tu niña.'));
    }
  });

  test('de lunes a domingo, la misma semana y las mismas tres palabras', () {
    (int, int) semana(DateTime d) {
      final t = DiaQueToca.para(agora: d);
      return (t.dia.mesCalendario, t.dia.semana);
    }

    List<String> tres((int, int) s) => [
          for (final z in leccions.da(cursoProba, s.$1, s.$2)!.$2.novas.take(3))
            z.en,
        ];

    final luns = semana(DateTime(2026, 10, 5, 12));
    for (var d = 5; d <= 11; d++) {
      final s = semana(DateTime(2026, 10, d, 12));
      expect(s, luns, reason: '$d de octubre');
      expect(tres(s), tres(luns), reason: '$d de octubre');
    }

    // El curso entero: cada semana natural tiene una sola y salen las 40.
    final saidas = <(int, int)>{};
    for (var l = DateTime(2026, 8, 31, 12);
        l.isBefore(DateTime(2027, 6, 30));
        l = DateTime(l.year, l.month, l.day + 7, 12)) {
      final daSemana = <(int, int)>{
        for (var i = 0; i < 7; i++)
          if (DateTime(l.year, l.month, l.day + i, 12) case final d
              when !DiaQueToca.para(agora: d).prevista &&
                  d.isAfter(DateTime(2026, 9, 1)) &&
                  d.isBefore(DateTime(2027, 7, 1)))
            semana(d),
      };
      // La semana que empieza en agosto y la que acaba en julio cuentan los
      // días de curso con la cuenta de siempre.
      expect(daSemana.length, 1, reason: 'semana del $l');
      saidas.addAll(daSemana);
    }
    expect(saidas, hasLength(40));
    expect(saidas, {
      for (final m in [9, 10, 11, 12, 1, 2, 3, 4, 5, 6])
        for (var s = 1; s <= 4; s++) (m, s),
    });
  });

  test('el fin de semana: en casa la semana que acaba, en el aula la que viene',
      () {
    final sabado = DateTime(2026, 10, 10, 12);
    final casa = DiaQueToca.para(agora: sabado);
    final aula = DiaQueToca.para(agora: sabado, aula: true);
    expect((casa.dia.mesCalendario, casa.dia.semana, casa.dia.dia), (10, 1, 1));
    expect((aula.dia.mesCalendario, aula.dia.semana, aula.dia.dia), (10, 2, 1));
    // Con el lunes en agosto, la primera semana de septiembre.
    final primeiro = DiaQueToca.para(agora: DateTime(2026, 9, 1));
    expect((primeiro.dia.mesCalendario, primeiro.dia.semana), (9, 1));
    // El jueves 1 de octubre sigue en la última de septiembre.
    final xoves = DiaQueToca.para(agora: DateTime(2026, 10, 1));
    expect((xoves.dia.mesCalendario, xoves.dia.semana), (9, 4));
  });
}

class Semana {
  final String curso;
  final int mes;
  final int n;
  final EscenaSemana? escena;
  final Proxecto02? proxecto;
  final Leccion leccion;
  const Semana(
      this.curso, this.mes, this.n, this.escena, this.proxecto, this.leccion);

  @override
  String toString() => '$curso $mes.$n';
}
