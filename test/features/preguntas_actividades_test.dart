import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/features/familias/widgets/actividad_lua_preguntas.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';

/// O-20261222-1: de 2 a 6 años cada día del círculo abre su actividad con la
/// forma de 0 a 2: la escena, las palabras de ese día (cada una con su conexión)
/// y sus preguntas enteras y en orden. En las cuatro edades y los cinco días.
void main() {
  const cursos = ['curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6'];

  EscenasCurso escenasDe(String c) => EscenasCurso.fromJson(
        json.decode(
          File('assets/content/escenas/escenas_$c.json').readAsStringSync(),
        ) as Map<String, dynamic>,
      );

  test('cada día abre sus palabras, sus conexiones y sus preguntas', () {
    for (final c in cursos) {
      for (final e in escenasDe(c).escenas) {
        for (var d = 1; d <= 5; d++) {
          final donde = '${e.id} día $d';
          final pasos = pasosDaEscena(e, AppLanguage.es, dia: d);
          final cadena = e.paraElDia(d).cadena;
          // El viernes no trae palabras nuevas: la escena entera.
          final hoy = e.palabrasDelDia(d);
          final palabras = [
            for (final w in hoy.isEmpty ? e.foco : hoy) w.en,
          ];
          expect(pasos.first.laminas, isNotEmpty, reason: donde);
          final deHoy = pasos.skip(1).take(palabras.length).toList();
          expect([for (final p in deHoy) p.peza?.en], palabras, reason: donde);
          for (final p in deHoy) {
            expect(p.conexion, isNotNull, reason: '$donde: ${p.peza?.en}');
          }
          expect(
            [
              for (final p
                  in pasos.skip(1 + palabras.length).take(cadena.length))
                p.peza?.en,
            ],
            [for (final q in cadena) q.en],
            reason: donde,
          );
        }
      }
    }
  });

  test('repartirPreguntas: entera, en orden y sin tramos vacíos', () {
    for (final c in cursos) {
      for (final e in escenasDe(c).escenas) {
        for (var d = 1; d <= 5; d++) {
          final cadena = e.paraElDia(d).cadena;
          final t = repartirPreguntas(cadena, actividadesLuaDelDia);
          expect(t.expand((x) => x).toList(), cadena, reason: '$c ${e.id} $d');
          expect(t.every((x) => x.isNotEmpty), isTrue);
        }
      }
    }
  });
}
