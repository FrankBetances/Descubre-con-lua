import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart' show rootBundle;

import '../../core/curriculum/escenas.dart';
import '../../core/localization/app_language.dart';
import '../../core/localization/localized_string.dart';
import 'leccion_model.dart';

/// Las cinco edades llevan la guía de cada día (O-20261228-1 y 2).
const cursosConGuia = {
  'curso_0_2',
  'curso_2_3',
  'curso_3_4',
  'curso_4_5',
  'curso_5_6',
};

LocalizedString _t(Object? v) => LocalizedString.fromJson(
    Map<String, dynamic>.from(v is Map ? v : const {}));

List<LocalizedString> _ts(Object? v) =>
    [for (final x in (v as List? ?? const [])) _t(x)];

/// O-20261228-1: lo que se hace un día de la semana en casa.
@immutable
class GuiaDoDia {
  final LocalizedString nome;
  final LocalizedString verbo;
  final LocalizedString que;
  final LocalizedString para;
  final LocalizedString necesitades;
  final int minutos;
  final List<LocalizedString> fas;
  final List<LocalizedString> esperas;
  final List<LocalizedString> respondes;

  /// El martes, cuando lo que suena es una palabra suelta y no una frase.
  final LocalizedString? quePalabra;
  final List<LocalizedString> fasPalabra;

  const GuiaDoDia({
    required this.nome,
    required this.verbo,
    required this.que,
    required this.para,
    required this.necesitades,
    required this.minutos,
    required this.fas,
    required this.esperas,
    required this.respondes,
    this.quePalabra,
    this.fasPalabra = const [],
  });

  factory GuiaDoDia.fromJson(Map<String, dynamic> j) => GuiaDoDia(
        nome: _t(j['nome']),
        verbo: _t(j['verbo']),
        que: _t(j['que']),
        para: _t(j['para']),
        necesitades: _t(j['necesitades']),
        minutos: (j['minutos'] as num).toInt(),
        fas: _ts(j['fas']),
        esperas: _ts(j['esperas']),
        respondes: _ts(j['respondes']),
        quePalabra: j['quePalabra'] == null ? null : _t(j['quePalabra']),
        fasPalabra: _ts(j['fasPalabra']),
      );
}

/// Lo que hace falta en casa para el experimento del mes: el de las semanas
/// 1 a 3 y el del experimento entero (semana 4).
@immutable
class MateriaisDaCasa {
  final LocalizedString enteiro;
  final List<LocalizedString> semanas;
  const MateriaisDaCasa(this.enteiro, this.semanas);

  LocalizedString daSemana(int n) =>
      n >= 1 && n <= semanas.length ? semanas[n - 1] : enteiro;
}

/// `assets/content/leccions/guia_dias.json`.
@immutable
class GuiaDias {
  final Map<int, GuiaDoDia> dias;
  final Map<String, LocalizedString> momentos;

  /// El martes, el aviso de cuidado de cada momento de la casa.
  final Map<String, LocalizedString> coidadoMomentos;
  final Map<String, MateriaisDaCasa> materiais;
  final Map<String, LocalizedString> textos;

  /// Los textos del registro de lo que la familia ha visto.
  final Map<String, LocalizedString> rexistro;

  /// Lo que cambia en cada edad, tal como viene del fichero.
  final Map<String, dynamic> porCurso;

  /// Los días del fichero sin mezclar, para mezclarlos con los de cada edad.
  final Map<String, dynamic> _diasBase;

  const GuiaDias({
    this.porCurso = const {},
    Map<String, dynamic> diasBase = const {},
    required this.dias,
    required this.momentos,
    required this.coidadoMomentos,
    required this.materiais,
    required this.textos,
    required this.rexistro,
  }) : _diasBase = diasBase;

  /// La guía de una edad: la base con lo que esa edad cambia encima.
  GuiaDias para(String curso) {
    final propio = porCurso[curso];
    if (propio is! Map) return this;
    return GuiaDias(
      dias: {
        for (final e in _diasBase.entries)
          int.parse(e.key): GuiaDoDia.fromJson({
            ...e.value as Map<String, dynamic>,
            ...?(propio[e.key] as Map<String, dynamic>?),
          }),
      },
      momentos: momentos,
      coidadoMomentos: coidadoMomentos,
      materiais: materiais,
      textos: {
        ...textos,
        for (final e in (propio['textos'] as Map? ?? const {}).entries)
          e.key as String: _t(e.value),
      },
      rexistro: rexistro,
    );
  }

  static const assetPath = 'assets/content/leccions/guia_dias.json';

  /// Los días del camino, en su orden: lunes a viernes y domingo.
  static const orde = [1, 2, 3, 4, 5, 7];

  String texto(String clave, AppLanguage lang) =>
      textos[clave]?.resolve(lang) ?? '';

  factory GuiaDias.fromRaw(String raw) {
    final j = jsonDecode(raw) as Map<String, dynamic>;
    return GuiaDias(
      porCurso: j['porCurso'] as Map<String, dynamic>? ?? const {},
      diasBase: j['dias'] as Map<String, dynamic>,
      dias: {
        for (final e in (j['dias'] as Map<String, dynamic>).entries)
          int.parse(e.key): GuiaDoDia.fromJson(e.value as Map<String, dynamic>),
      },
      momentos: {
        for (final e in (j['momentos'] as Map<String, dynamic>).entries)
          e.key: _t(e.value),
      },
      coidadoMomentos: {
        for (final e in (j['coidadoMomentos'] as Map<String, dynamic>).entries)
          e.key: _t(e.value),
      },
      materiais: {
        for (final e in (j['materiaisCasa'] as Map<String, dynamic>).entries)
          e.key: MateriaisDaCasa(
            _t((e.value as Map)['enteiro']),
            _ts((e.value as Map)['semanas']),
          ),
      },
      textos: {
        for (final e in (j['textos'] as Map<String, dynamic>).entries)
          e.key: _t(e.value),
      },
      rexistro: {
        for (final e in (j['rexistro'] as Map<String, dynamic>).entries)
          e.key: _t(e.value),
      },
    );
  }

  static Future<GuiaDias>? _enCurso;
  static GuiaDias? _lido;
  static GuiaDias? get lido => _lido;

  static Future<GuiaDias> cargar() => _enCurso ??=
      rootBundle.loadString(assetPath).then((r) => _lido = GuiaDias.fromRaw(r));

  @visibleForTesting
  static void sembrar(GuiaDias g) {
    _lido = g;
    _enCurso = SynchronousFuture(g);
  }
}

/// La primera pantalla del día: qué hacéis, para qué y qué necesitáis.
@immutable
class EntradaDaGuia {
  final String que;
  final String para;
  final String necesitades;
  final String minutos;
  final List<PezaDaLeccion> protagonistas;
  final String vosasTres;
  final String etiquetaQue;
  final String etiquetaPara;
  final String etiquetaNecesitades;

  /// El hilo de Lúa: solo el lunes.
  final String? fio;

  /// «Cuando os venga bien»: solo si el día abierto ya pasó.
  final String? aberto;

  const EntradaDaGuia({
    required this.que,
    required this.para,
    required this.necesitades,
    required this.minutos,
    required this.protagonistas,
    required this.vosasTres,
    required this.etiquetaQue,
    required this.etiquetaPara,
    required this.etiquetaNecesitades,
    this.fio,
    this.aberto,
  });
}

/// Un bloque numerado de la actividad: título y de una a tres líneas.
typedef BlocoDaGuia = ({String titulo, List<String> linas});

/// La actividad propia del día: lo que se enseña y los tres bloques.
@immutable
class ActividadeDaGuia {
  final List<BlocoDaGuia> blocos;

  /// El momento de la casa (martes).
  final String? momento;

  /// Cabecera y texto: el experimento, el paso de hoy.
  final List<({String rotulo, String texto})> datos;

  /// Lunes y domingo, la palabra protagonista; el resto, la frase inglesa.
  final PezaDaLeccion? palabra;
  final PezaDaLeccion? frase;

  final String? seguridade;
  final String? aoLado;

  /// Lunes y domingo, con qué se une la palabra protagonista.
  final ({String texto, PalabraEscena con})? conexion;

  /// Viernes: el título del cuento y el botón que lo abre.
  final String? conto;
  final String? abrirConto;
  final String? senConto;

  const ActividadeDaGuia({
    required this.blocos,
    this.momento,
    this.datos = const [],
    this.palabra,
    this.conexion,
    this.frase,
    this.seguridade,
    this.aoLado,
    this.conto,
    this.abrirConto,
    this.senConto,
  });
}

/// Una palabra de la lista «jugando»: lámina, voz, gesto y conexión.
typedef PalabraDaLista = ({
  PezaDaLeccion peza,
  ({String texto, PalabraEscena con})? conexion,
});
