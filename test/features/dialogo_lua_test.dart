import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';

/// O-20261217-3 (F-20261217-2): de 2 a 6 años la actividad con Lúa es un
/// diálogo escalonado de seis pasos, como en 0-2 años: lo que ya sabe, una
/// pregunta lleva a otra, qué pasa y por qué, y en casa. La respuesta crece
/// con la edad: una palabra a los 2-3, dos o tres a los 3-4, una frase corta
/// a los 4-5 y una frase entera a los 5-6.
void main() {
  const cursos = ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6'];
  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );
  int palabras(String s) =>
      s.split(RegExp(r'\s+')).where((w) => w.trim().isNotEmpty).length;

  test('las 160 escenas de 2 a 6 traen los seis pasos de Lúa', () {
    for (final c in cursos) {
      final escenas = escenasDe(c).escenas;
      expect(escenas.length, 40, reason: c);
      for (final e in escenas) {
        expect(
          [for (final d in e.dialogo) d.fase],
          ['ancla', 'nombre', 'cualidad', 'accion', 'porque', 'casa'],
          reason: e.id,
        );
        for (final d in e.dialogo) {
          if (d.fase != 'ancla' && d.fase != 'casa') {
            expect(d.en, contains('?'), reason: e.id);
          }
          expect(d.respuesta, isNotEmpty, reason: e.id);
          expect(d.significado.es, isNotEmpty, reason: e.id);
          expect(d.significado.gl, isNotEmpty, reason: e.id);
          expect(d.respuestaSignificado.es, isNotEmpty, reason: e.id);
          expect(d.respuestaSignificado.gl, isNotEmpty, reason: e.id);
          expect(e.palabras.keys, contains(d.lamina), reason: e.id);
        }
        // Las preguntas no se repiten dentro de la escena.
        expect(
          {for (final d in e.dialogo) d.en}.length,
          6,
          reason: e.id,
        );
      }
    }
  });

  test('la respuesta de Lúa crece con la edad', () {
    final medias = [
      for (final c in cursos)
        () {
          final rs = [
            for (final e in escenasDe(c).escenas)
              for (final d in e.dialogo) palabras(d.respuesta),
          ];
          return rs.reduce((a, b) => a + b) / rs.length;
        }(),
    ];
    for (var i = 1; i < medias.length; i++) {
      expect(medias[i], greaterThan(medias[i - 1]),
          reason: '${cursos[i]} ${medias[i]} frente a ${medias[i - 1]}');
    }
    // A los 2-3 años, una palabra (dos como mucho en compuestos).
    for (final e in escenasDe('curso_2_3').escenas) {
      for (final d in e.dialogo) {
        expect(palabras(d.respuesta), lessThanOrEqualTo(2), reason: e.id);
      }
    }
    // A los 5-6, el paso de «qué pasa y por qué» es una frase entera.
    for (final e in escenasDe('curso_5_6').escenas) {
      final porque = e.dialogo.firstWhere((d) => d.fase == 'porque');
      expect(palabras(porque.respuesta), greaterThanOrEqualTo(4), reason: e.id);
    }
  });
}
