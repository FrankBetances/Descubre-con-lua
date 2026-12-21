// R-3569 y F-20261221-1: entran las 3569 palabras de 2 a 6 años, todas como
// nuevas. Frank, 21/12/2026: «Nunca absolutamente nunca puedes dejar fuera las
// 3569 palabras». Este test cae si una sola queda fuera o pasa a repaso.
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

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
}
