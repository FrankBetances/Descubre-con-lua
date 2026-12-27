/// O-20261226-2: las actividades de ciencia, cuerpo, astronomía, historia,
/// lectura y matemáticas, en gallego, castellano e inglés.
library;

import 'package:flutter/foundation.dart';

import '../../core/curriculum/planificador_franxas.dart';
import '../../core/localization/app_language.dart';
import 'xogo_model.dart';

/// Un texto en las tres lenguas. `LocalizedString` sigue siendo de dos.
@immutable
class TextoTrilingue {
  final String gl;
  final String es;
  final String en;

  const TextoTrilingue({required this.gl, required this.es, required this.en});

  factory TextoTrilingue.fromJson(Map<String, dynamic> j) {
    String campo(String k) {
      final v = j[k];
      if (v is! String || v.trim().isEmpty) {
        throw FormatException('falta el texto «$k»', j);
      }
      return v;
    }

    return TextoTrilingue(gl: campo('gl'), es: campo('es'), en: campo('en'));
  }

  String resolve(AppLanguage lang) => switch (lang) {
        AppLanguage.gl => gl,
        AppLanguage.en => en,
        _ => es,
      };
}

/// Cómo se retoma la actividad en otro momento del mismo día.
@immutable
class VariacionActividad {
  final Franxa franxa;
  final Canal modalidade;
  final TextoTrilingue texto;

  const VariacionActividad({
    required this.franxa,
    required this.modalidade,
    required this.texto,
  });

  factory VariacionActividad.fromJson(Map<String, dynamic> j) =>
      VariacionActividad(
        franxa: _franxa(j['franja']),
        modalidade: _canal(j['modalidad']),
        texto: TextoTrilingue.fromJson(j),
      );
}

Franxa _franxa(Object? v) =>
    Franxa.deCodigo('$v') ?? (throw FormatException('franja «$v»'));

Canal _canal(Object? v) =>
    Canal.deCodigo('$v') ?? (throw FormatException('modalidad «$v»'));

TextoTrilingue _texto(Object? v) =>
    TextoTrilingue.fromJson(Map<String, dynamic>.from(v as Map));

/// Las ocho áreas del catálogo.
const List<String> areasActividade = [
  'steam_fenomenos',
  'cuerpo_humano',
  'astronomia',
  'historia_universal',
  'lectura_fonologica',
  'matematicas',
  'escritura',
  'cultura_general',
];

@immutable
class Actividad {
  final String id;
  final String area;
  final int nivelEvolutivo;
  final String edad;

  /// Mes del calendario y semana del mes.
  final int mes;
  final int semana;
  final String steamMes;
  final Franxa franxaSuxerida;
  final Canal modalidade;
  final int duracionSegundos;
  final List<String> palabras;
  final TextoTrilingue titulo;
  final List<TextoTrilingue> materiais;
  final TextoTrilingue seguridade;
  final TextoTrilingue guionAdulto;
  final TextoTrilingue accionNeno;
  final TextoTrilingue porQuePasa;
  final VariacionActividad variacion;

  /// Solo en `curso_0_2`, opcional: de cuántos a cuántos meses.
  final (int, int)? edadMeses;

  /// O-20261227-1: lo que se juega en la pantalla, paso a paso.
  final List<PasoXogo> xogo;

  /// El dibujo de su tarjeta: distinto del de sus vecinas de mes y de materia.
  final LaminaXogo? portada;

  const Actividad({
    required this.id,
    required this.area,
    required this.nivelEvolutivo,
    required this.edad,
    required this.mes,
    required this.semana,
    required this.steamMes,
    required this.franxaSuxerida,
    required this.modalidade,
    required this.duracionSegundos,
    required this.palabras,
    required this.titulo,
    required this.materiais,
    required this.seguridade,
    required this.guionAdulto,
    required this.accionNeno,
    required this.porQuePasa,
    required this.variacion,
    this.edadMeses,
    this.xogo = const [],
    this.portada,
  });

  /// Sin edad en meses, vale para cualquiera del curso.
  bool valeParaMeses(int? meses) {
    final r = edadMeses;
    return r == null || meses == null || (meses >= r.$1 && meses <= r.$2);
  }

  factory Actividad.fromJson(Map<String, dynamic> j) {
    final meses = j['edad_meses'];
    return Actividad(
      id: j['id'] as String,
      area: j['area'] as String,
      nivelEvolutivo: (j['nivel_evolutivo'] as num).toInt(),
      edad: j['edad'] as String,
      mes: (j['mes'] as num).toInt(),
      semana: (j['semana'] as num).toInt(),
      steamMes: j['steam_mes'] as String,
      franxaSuxerida: _franxa(j['franja_sugerida']),
      modalidade: _canal(j['modalidad']),
      duracionSegundos: (j['duracion_segundos'] as num).toInt(),
      palabras: List.unmodifiable((j['palabras'] as List).cast<String>()),
      titulo: _texto(j['titulo']),
      materiais: List.unmodifiable([
        for (final m in j['materiales_cotidianos'] as List) _texto(m),
      ]),
      seguridade: _texto(j['seguridad']),
      guionAdulto: _texto(j['guion_adulto']),
      accionNeno: _texto(j['accion_nino']),
      porQuePasa: _texto(j['por_que_pasa']),
      variacion: VariacionActividad.fromJson(
        Map<String, dynamic>.from(j['variacion_repeticion_dia'] as Map),
      ),
      edadMeses: meses is List && meses.length == 2
          ? ((meses[0] as num).toInt(), (meses[1] as num).toInt())
          : null,
      xogo: List.unmodifiable([
        for (final p in (j['xogo'] as List?) ?? const [])
          PasoXogo.fromJson(Map<String, dynamic>.from(p as Map)),
      ]),
      portada: j['portada'] is Map
          ? LaminaXogo.fromJson(Map<String, dynamic>.from(j['portada'] as Map))
          : null,
    );
  }

  /// El dibujo de su tarjeta.
  LaminaXogo? get lamina {
    if (portada != null) return portada;
    for (final p in xogo) {
      if (p.laminas.isNotEmpty) return p.laminas.first;
    }
    return null;
  }
}

/// Una actividad que toca en una franja: la propuesta, o su forma de
/// retomarla.
typedef ActividadDaFranxa = ({Actividad actividad, bool variacion});

@immutable
class CatalogoActividades {
  final List<Actividad> actividades;

  const CatalogoActividades(this.actividades);

  static String ruta(String cursoId) =>
      'assets/content/actividades/actividades_$cursoId.json';

  factory CatalogoActividades.fromJson(Map<String, dynamic> j) =>
      CatalogoActividades(List.unmodifiable([
        for (final a in j['actividades'] as List)
          Actividad.fromJson(Map<String, dynamic>.from(a as Map)),
      ]));

  /// Las de un área, en el orden del curso (septiembre a junio) y de semana.
  List<Actividad> daArea(String area) {
    return [
      for (final a in actividades)
        if (a.area == area) a,
    ]..sort((a, b) => _orde(a.mes, a.semana).compareTo(_orde(b.mes, b.semana)));
  }

  /// El sitio de una semana en el curso, de septiembre a junio.
  static int _orde(int mes, int semana) => (mes + 3) % 12 * 10 + semana;

  /// Lo que se enseña en [franxa] el día [diaDaSemana] (1 lunes … 7 domingo):
  /// de las actividades de la semana que la proponen, una, que rota por días;
  /// y detrás, la forma de retomar una de las que hoy tocan en otra franja.
  /// Si la semana no trae nada para [franxa], vuelve la más reciente de las
  /// semanas anteriores que se retoma en ese momento: ningún momento del día
  /// se queda sin su actividad, y lo de antes se repasa.
  List<ActividadDaFranxa> daFranxa({
    required int mes,
    required int semana,
    required Franxa franxa,
    required int diaDaSemana,
    int? idadeMeses,
  }) {
    final daSemana = [
      for (final a in actividades)
        if (a.mes == mes && a.semana == semana && a.valeParaMeses(idadeMeses))
          a,
    ]..sort((a, b) => a.id.compareTo(b.id));
    T? deHoxe<T>(List<T> l) =>
        l.isEmpty ? null : l[(diaDaSemana - 1) % l.length];
    final propostas = <Franxa, Actividad>{
      for (final f in Franxa.values)
        if (deHoxe([
          for (final a in daSemana)
            if (a.franxaSuxerida == f) a,
        ])
            case final a?)
          f: a,
    };
    final propia = propostas[franxa];
    final retomada = deHoxe([
      for (final a in propostas.values)
        if (a.variacion.franxa == franxa) a,
    ]);
    if (propia == null && retomada == null) {
      final doutra = _doutraSemana(mes, semana, franxa, idadeMeses);
      return [if (doutra != null) doutra];
    }
    return [
      if (propia != null) (actividad: propia, variacion: false),
      if (retomada != null) (actividad: retomada, variacion: true),
    ];
  }

  ActividadDaFranxa? _doutraSemana(
      int mes, int semana, Franxa franxa, int? idadeMeses) {
    final agora = _orde(mes, semana);
    Actividad? maisPreto(
        bool Function(Actividad) serve, bool Function(int) cando) {
      final l = [
        for (final a in actividades)
          if (serve(a) &&
              a.valeParaMeses(idadeMeses) &&
              cando(_orde(a.mes, a.semana)))
            a,
      ]..sort((a, b) {
          final d = (_orde(a.mes, a.semana) - agora)
              .abs()
              .compareTo((_orde(b.mes, b.semana) - agora).abs());
          return d != 0 ? d : a.id.compareTo(b.id);
        });
      return l.isEmpty ? null : l.first;
    }

    bool antes(int o) => o < agora;
    bool despois(int o) => o > agora;
    if (maisPreto((a) => a.variacion.franxa == franxa, antes) case final a?) {
      return (actividad: a, variacion: true);
    }
    // Al empezar el curso no hay semanas anteriores: se adelanta la primera
    // actividad pensada para ese momento.
    final outra = maisPreto((a) => a.franxaSuxerida == franxa, antes) ??
        maisPreto((a) => a.franxaSuxerida == franxa, despois);
    return outra == null ? null : (actividad: outra, variacion: false);
  }
}
