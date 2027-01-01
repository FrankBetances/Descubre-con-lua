// R-3569 y F-20261221-1: entran las 3569 palabras de 2 a 6 años, todas como
// nuevas. Frank, 21/12/2026: «Nunca absolutamente nunca puedes dejar fuera las
// 3569 palabras». Este test cae si una sola queda fuera o pasa a repaso.
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/data/models/tpr_curriculum_scheduler.dart';

void main() {
  late ProgramaTpr programa;
  const cursos = ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6'];

  setUpAll(() async {
    programa =
        await ProgramaTpr.cargar(stringLoader: (p) => File(p).readAsString());
  });

  Iterable<SemanaTpr> semanas(String c) =>
      programa.curso(c)!.meses.expand((m) => m.semanas);

  test('R-3569 · as 3569 palabras de 2 a 6 están nas 160 semanas', () {
    var total = 0, nsem = 0;
    for (final c in cursos) {
      for (final s in semanas(c)) {
        nsem++;
        total += s.palabras.length;
      }
    }
    expect(nsem, 160);
    expect(total, greaterThanOrEqualTo(3569));
  });

  test(
      'R-3569 · ningunha vai a repaso: de luns a xoves entran todas como novas',
      () {
    for (final f in Directory('assets/content/tpr').listSync(recursive: true)) {
      if (f is File && f.path.endsWith('.json')) {
        expect(f.readAsStringSync().contains('"repaso"'), isFalse,
            reason: '${f.path} marca palabras como repaso');
      }
    }
    for (final c in cursos) {
      for (final s in semanas(c)) {
        final novas = {
          for (final d in s.plan.take(4))
            for (final w in d.newWords) w.id,
        };
        expect(novas, {for (final w in s.palabras) w.id},
            reason: '$c semana ${s.semana}: non todas entran como novas');
      }
    }
  });

  test(
      'R-3569 · cada unha das 3569 ten xesto, lámina, escena, conexión, '
      'pregunta, conto e lección', () {
    const meses = [
      'setembro', 'outubro', 'novembro', 'decembro', 'xaneiro', //
      'febreiro', 'marzo', 'abril', 'maio', 'xuno',
    ];
    const mesCal = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6];
    String k(String e) =>
        e.toLowerCase().replaceAll(RegExp(r'[!.?¡¿,]'), '').trim();
    dynamic lee(String p) => json.decode(File(p).readAsStringSync());
    final contos = <String, Set<String>>{};
    for (final h
        in lee('assets/content/cuentos/historias_progresivas.json') as List) {
      if (h['semanaSugerida'] == null) continue;
      contos['${h['cursoId']}.${h['mesNumero']}.${h['semanaSugerida']}'] = {
        for (final pg in h['paginas'] as List)
          for (final w in (pg['palabras'] as List?) ?? []) k(w as String),
        // Los rehechos (O-20270101-2, «Si a todo» de Frank, 1/1/2027): el texto
        // lleva las palabras que mueven la historia y las demás van en las
        // misiones de ese mismo cuento.
        for (final m in (h['misions'] as List?) ?? [])
          for (final w in m['palabras'] as List) k(w as String),
      };
    }
    final leccions = lee('assets/content/leccions/leccions.json')['cursos'];
    final faltan = <String>[];
    var total = 0;
    for (final c in cursos) {
      final ensinadas = <String>{
        for (final u in leccions[c]['unidades'] as List)
          for (final l in u['leccions'] as List)
            for (final key in ['novas', 'xaSabe', 'repasa'])
              for (final p in (l[key] as List?) ?? []) k(p['en'] as String),
      };
      final escenas = EscenasCurso.fromJson(
          lee('assets/content/escenas/escenas_$c.json')
              as Map<String, dynamic>);
      for (var i = 0; i < 10; i++) {
        final n = (i + 1).toString().padLeft(2, '0');
        final mes = lee('assets/content/tpr/$c/tpr.$n.${meses[i]}.json');
        for (final s in mes['semanas'] as List) {
          final e = escenas.da(mesCal[i], s['semana'] as int)!;
          final enEscena = {
            k(e.centro),
            ...e.satelites.map(k),
            for (final d in e.dias) ...d.palabras.map(k),
          };
          final conx = {
            for (final x in [
              ...e.conexiones,
              for (final d in e.dias) ...d.conexiones,
            ]) ...[k(x.de), k(x.a)],
          };
          final preg = {
            for (final q in [...e.cadena, for (final d in e.dias) ...d.cadena])
              ...q.palabras.map(k),
          };
          final conto = contos['$c.${i + 1}.${s['semana']}'] ?? const {};
          for (final w in s['palabras'] as List) {
            total++;
            final x = k(w['en'] as String);
            final que = <String, bool>{
              'xesto':
                  ((w['tprAction'] as Map?)?['gl'] as String? ?? '').isNotEmpty,
              'lámina': (w['lamina'] as String? ?? '').isNotEmpty,
              'escena': enEscena.contains(x),
              'conexión': conx.contains(x),
              'pregunta': preg.contains(x),
              'conto': conto.contains(x),
              'lección': ensinadas.contains(x),
            };
            for (final q in que.entries) {
              if (!q.value) {
                faltan.add('$c ${meses[i]} s${s['semana']} $x: ${q.key}');
              }
            }
          }
        }
      }
    }
    expect(total, greaterThanOrEqualTo(3569));
    expect(faltan, isEmpty, reason: faltan.take(20).join('\n'));
  });

  test('R-3569 · a sesión do día leva as palabras e preguntas dese día', () {
    final e = EscenasCurso.fromJson(json.decode(
            File('assets/content/escenas/escenas_curso_4_5.json')
                .readAsStringSync()) as Map<String, dynamic>)
        .escenas
        .first;
    expect(e.dias.map((d) => d.dia), [1, 2, 3, 4]);
    for (final d in e.dias) {
      final hoxe = e.paraElDia(d.dia);
      for (final w in d.palabras) {
        expect({hoxe.centro, ...hoxe.satelites}, contains(w));
        expect(hoxe.palabras[w], isNotNull, reason: w);
      }
      expect(hoxe.cadena.take(d.cadena.length).map((q) => q.en),
          d.cadena.take(EscenaSemana.maxCadenaSesion).map((q) => q.en));
      expect(
          hoxe.cadena.length, lessThanOrEqualTo(EscenaSemana.maxCadenaSesion));
    }
    expect(identical(e.paraElDia(5), e), isTrue);
  });
}
