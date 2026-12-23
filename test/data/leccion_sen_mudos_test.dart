import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/audio/voice_id.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:descubre_con_lua/features/leccions/widgets/proxecto_0_2.dart';

/// F-20261223-1: las preguntas propias de cada día de 2 a 6 años salieron
/// mudas porque la lista de voces no las recogía y su gate daba verde. Esto
/// no mira la lista: recorre lo que EMPEZAR enseña de verdad, las 200 semanas,
/// los cinco días y las dos lenguas, y exige la grabación en el disco.
void main() {
  bool existe(String ruta) => File(ruta).existsSync();

  void revisar(PasoLeccion s, AppLanguage lang, String onde, Set<String> mudo) {
    void en(String t) {
      final c = voiceAssetCandidates(
          estiloIngles(t, paraNeno: true), t, AppLanguage.en);
      if (!c.any(existe)) mudo.add('$onde · en · $t');
    }

    void propia(String t) {
      if (!existe(voiceAssetPath(VoiceStyle.tutor, t, lang))) {
        mudo.add('$onde · ${lang.name} · $t');
      }
    }

    if (s.peza case final z? when z.en.isNotEmpty) {
      en(z.en);
      if (z.significado case final x?) propia(x.resolve(lang));
    }
    if (s.dialogo case final d?) {
      en(d.en);
      en(d.respuesta);
    }
    if (s.dito case final x?) propia(x.resolve(lang));
    for (final w in s.voces) {
      en(w.en);
    }
    if (s.conexion case final c?) en(c.con.en);
  }

  test('nada de lo que EMPEZAR deja tocar sale mudo', () {
    final mudo = <String>{};
    for (final c in ['0_2', '2_3', '3_4', '4_5', '5_6']) {
      final curso = EscenasCurso.fromJson(
        json.decode(File('assets/content/escenas/escenas_curso_$c.json')
            .readAsStringSync()) as Map<String, dynamic>,
      );
      for (final e in curso.escenas) {
        for (final lang in [AppLanguage.gl, AppLanguage.es]) {
          for (final dia in [null, 1, 2, 3, 4, 5]) {
            for (final s in pasosDaEscena(e, lang, dia: dia)) {
              revisar(s, lang, e.id, mudo);
            }
          }
        }
      }
    }
    final p02 =
        Proxectos02.fromRaw(File(Proxectos02.assetPath).readAsStringSync());
    for (final mes in [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]) {
      for (final lang in [AppLanguage.gl, AppLanguage.es]) {
        for (var s = 1; s <= 4; s++) {
          for (final paso in pasosDoProxecto(p02.doMes(mes)!, s, lang)) {
            revisar(paso, lang, '0_2 mes $mes', mudo);
          }
        }
      }
    }
    expect(mudo, isEmpty,
        reason: '${mudo.length} mudas:\n${mudo.take(20).join('\n')}');
  });
}
