import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/curriculum/planificador_franxas.dart';
import 'package:descubre_con_lua/data/models/actividad_model.dart';
import 'package:descubre_con_lua/data/repositories/content_repository.dart';

/// O-20261226-2: una actividad por franja y día, rotando, y las actividades
/// por curso y área, con el catálogo real.
Map<String, dynamic> _texto(String t) => {'gl': t, 'es': t, 'en': t};

Actividad _actividade(
  String id, {
  required String franxa,
  required String variacion,
  int mes = 10,
}) =>
    Actividad.fromJson({
      'id': id,
      'area': 'escritura',
      'nivel_evolutivo': 2,
      'edad': '2-3',
      'mes': mes,
      'semana': 2,
      'steam_mes': 'STEAM-2_3-10',
      'franja_sugerida': franxa,
      'modalidad': 'mini_reto',
      'duracion_segundos': 60,
      'palabras': ['x'],
      'titulo': _texto(id),
      'materiales_cotidianos': [_texto('m')],
      'seguridad': _texto('s'),
      'guion_adulto': _texto('g'),
      'accion_nino': _texto('a'),
      'por_que_pasa': _texto('p'),
      'variacion_repeticion_dia': {
        'franja': variacion,
        'modalidad': 'accion_tpr',
        ..._texto('v'),
      },
    });

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  List<(String, bool)> toca(CatalogoActividades c, Franxa f, int dia) => [
        for (final a
            in c.daFranxa(mes: 10, semana: 2, franxa: f, diaDaSemana: dia))
          (a.actividad.id, a.variacion),
      ];

  test('dos en la misma franja: una por día y su variación ese día', () {
    final c = CatalogoActividades([
      _actividade('a', franxa: 'manana', variacion: 'tarde'),
      _actividade('b', franxa: 'manana', variacion: 'comida'),
    ]);
    expect(toca(c, Franxa.manana, 1), [('a', false)]);
    expect(toca(c, Franxa.tarde, 1), [('a', true)]);
    expect(toca(c, Franxa.comida, 1), isEmpty);
    expect(toca(c, Franxa.manana, 2), [('b', false)]);
    expect(toca(c, Franxa.comida, 2), [('b', true)]);
    expect(toca(c, Franxa.tarde, 2), isEmpty);
    expect(toca(c, Franxa.manana, 3), [('a', false)]);
  });

  test('una propia y la de otra para retomar', () {
    final c = CatalogoActividades([
      _actividade('a', franxa: 'manana', variacion: 'tarde'),
      _actividade('b', franxa: 'tarde', variacion: 'bano_noche'),
    ]);
    expect(toca(c, Franxa.tarde, 4), [('b', false), ('a', true)]);
    expect(toca(c, Franxa.banoNoche, 4), [('b', true)]);
  });

  test('las cinco edades: ningún momento del día sin su actividad', () async {
    final repo = ContentRepository();
    const momentos = [
      Franxa.manana,
      Franxa.comida,
      Franxa.tarde,
      Franxa.banoNoche,
    ];
    for (final (curso, idades) in const [
      ('curso_0_2', <int?>[null, 6, 9, 12, 18, 23]),
      ('curso_2_3', <int?>[null]),
      ('curso_3_4', <int?>[null]),
      ('curso_4_5', <int?>[null]),
      ('curso_5_6', <int?>[null]),
    ]) {
      final c = (await repo.loadActividades(curso))!;
      for (final idade in idades) {
        for (final mes in const [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]) {
          for (var semana = 1; semana <= 4; semana++) {
            for (var dia = 1; dia <= 5; dia++) {
              final vistas = <String>{};
              for (final f in momentos) {
                final l = c.daFranxa(
                    mes: mes,
                    semana: semana,
                    franxa: f,
                    diaDaSemana: dia,
                    idadeMeses: idade);
                final sitio = '$curso $idade $mes.$semana día $dia ${f.code}';
                expect(l, isNotEmpty, reason: sitio);
                for (final a in l) {
                  expect(a.actividad.valeParaMeses(idade), isTrue,
                      reason: sitio);
                  expect(vistas.add('${a.actividad.id} ${a.variacion}'), isTrue,
                      reason: '$sitio repite ${a.actividad.id}');
                }
              }
            }
          }
        }
      }
    }
  });

  test('por curso y área, en el orden del curso', () async {
    final repo = ContentRepository();
    for (final (curso, area) in const [
      ('curso_5_6', 'astronomia'),
      ('curso_2_3', 'historia_universal'),
      ('curso_4_5', 'lectura_fonologica'),
    ]) {
      final l = await repo.loadActividadesDeArea(curso, area);
      expect(l, isNotEmpty, reason: '$curso $area');
      expect(l.every((a) => a.area == area), isTrue);
    }
    final c = CatalogoActividades([
      _actividade('xan', franxa: 'manana', variacion: 'tarde', mes: 1),
      _actividade('set', franxa: 'manana', variacion: 'tarde', mes: 9),
      _actividade('dec', franxa: 'manana', variacion: 'tarde', mes: 12),
    ]);
    expect(
        [for (final a in c.daArea('escritura')) a.id], ['set', 'dec', 'xan']);
    expect(areasActividade, hasLength(8));
  });
}
