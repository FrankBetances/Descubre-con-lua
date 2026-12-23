// O-20261222-6: «Mueve cuatro y compila» (Frank, 23/12/2026). Greet,
// Comfortable, Discover y Surprising salen de 0 a 2 años y entran en 4 a 5,
// cada una en la semana de su tema. Que lleven gesto, lámina, escena, pregunta,
// cuento y lección lo exige tpr_3569_todas_test.dart.
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

void main() {
  const destino = {
    'Greet': 'tpr.04.decembro.json',
    'Comfortable': 'tpr.01.setembro.json',
    'Discover': 'tpr.08.abril.json',
    'Surprising': 'tpr.06.febreiro.json',
  };

  test('as catro están na semana 4 do seu mes, de 4 a 5 anos', () {
    for (final e in destino.entries) {
      final mes = json.decode(
          File('assets/content/tpr/curso_4_5/${e.value}').readAsStringSync());
      final s4 = (mes['semanas'] as List).firstWhere((s) => s['semana'] == 4);
      expect(
          [for (final w in s4['palabras'] as List) w['en']], contains(e.key));
    }
  });

  test('de 0 a 2 anos non queda ningunha: listas, escenas, contos e leccións',
      () {
    final textos = <String>[
      for (final f in Directory('assets/content/tpr/curso_0_2').listSync())
        (f as File).readAsStringSync(),
      File('assets/content/escenas/escenas_curso_0_2.json').readAsStringSync(),
      json.encode(json.decode(File('assets/content/leccions/leccions.json')
          .readAsStringSync())['cursos']['curso_0_2']),
      json.encode([
        for (final h in json.decode(
            File('assets/content/cuentos/historias_progresivas.json')
                .readAsStringSync()) as List)
          if (h['cursoId'] == 'curso_0_2') h,
      ]),
    ];
    for (final w in destino.keys) {
      for (final t in textos) {
        expect(RegExp('\\b$w\\b', caseSensitive: false).hasMatch(t), isFalse,
            reason: w);
      }
    }
  });
}
