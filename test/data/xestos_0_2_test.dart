import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

/// O-20261228-4: estes catro xestos dise só o xesto. Fóra da súa actividade,
/// «Enseña la palma abierta antes de golpear» entendíase mal.
void main() {
  const esperados = {
    'Hand': ('Ensina a palma aberta.', 'Enseña la palma abierta.'),
    'Bath time': ('Sinala a bañeira.', 'Señala la bañera.'),
    'Eye': ('Sinala o teu ollo.', 'Señala tu ojo.'),
    'One, two, three': ('Marca tres dedos.', 'Marca tres dedos.'),
  };

  test('os catro xestos de 0 a 2 anos din só o xesto, en todos os sitios', () {
    final texto = File(
      'assets/content/acopros/proxectos_0_2.json',
    ).readAsStringSync();
    final vistos = <String, int>{};

    void percorre(Object? nodo) {
      if (nodo is Map) {
        final en = nodo['en'];
        final xesto = nodo['xesto'];
        if (xesto is Map && esperados.containsKey(en)) {
          final (gl, es) = esperados[en]!;
          expect(xesto['gl'], gl, reason: '$en en galego');
          expect(xesto['es'], es, reason: '$en en castelán');
          vistos[en as String] = (vistos[en] ?? 0) + 1;
        }
        nodo.values.forEach(percorre);
      } else if (nodo is List) {
        nodo.forEach(percorre);
      }
    }

    percorre(jsonDecode(texto));
    expect(vistos.keys.toSet(), esperados.keys.toSet());

    for (final cola in [
      'antes de golpear',
      'antes de petar',
      'antes de jugar con los vasos',
      'antes de xogar cos vasos',
      'antes de mirar la hoja',
      'antes de mirar pola folla',
      'antes de soltar la pelota',
      'antes de soltar a pelota',
    ]) {
      expect(texto.contains(cola), isFalse, reason: cola);
    }
  });
}
