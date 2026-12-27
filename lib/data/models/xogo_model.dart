/// O-20261227-1: los pasos de juego de una actividad de «Aprender xogando».
library;

import 'dart:convert';
import 'dart:ui' show Offset;

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart' show rootBundle;

import '../../core/localization/localized_string.dart';

/// Un dibujo con su palabra inglesa, que tiene voz, y lo que quiere decir.
@immutable
class LaminaXogo {
  final String clave;
  final String en;
  final LocalizedString significado;

  const LaminaXogo({
    required this.clave,
    required this.en,
    required this.significado,
  });

  factory LaminaXogo.fromJson(Map<String, dynamic> j) => LaminaXogo(
        clave: j['clave'] as String,
        en: j['en'] as String,
        significado:
            LocalizedString(gl: j['gl'] as String, es: j['es'] as String),
      );
}

enum TipoXogo {
  /// Se mira y se toca el dibujo.
  mira,

  /// La pregunta se responde tocando un dibujo.
  toca,

  /// Se cuenta tocando cada dibujo.
  conta,

  /// Se pone en orden.
  ordena,

  /// Se juntan las parejas.
  parella,

  /// Cada cosa, a su cesto.
  clasifica,

  /// Se unen los puntos.
  une,

  /// Se sigue el trazo con el dedo.
  traza,

  /// Se pinta libre con el dedo.
  pinta,

  /// Se frota y aparece el dibujo.
  rasca,

  /// Se toca y se destapa lo escondido.
  destapa,

  /// Ahora de verdad, con las cosas de casa.
  fai;

  static TipoXogo deCodigo(Object? v) =>
      values.asNameMap()['$v'] ?? (throw FormatException('xogo «$v»'));
}

@immutable
class PasoXogo {
  final TipoXogo tipo;

  /// La frase corta: en la lengua de la pantalla y en inglés, con su voz.
  final LocalizedString frase;
  final String en;
  final List<LaminaXogo> laminas;

  /// [TipoXogo.toca]: la lámina que responde.
  final int? resposta;

  /// [TipoXogo.conta]: cuántas hay.
  final int numero;

  /// [TipoXogo.clasifica]: los dos cestos y a cuál va cada lámina.
  final List<LaminaXogo> cestos;
  final List<int> cesto;

  /// [TipoXogo.traza] y [TipoXogo.une].
  final String? figura;

  const PasoXogo({
    required this.tipo,
    required this.frase,
    required this.en,
    this.laminas = const [],
    this.resposta,
    this.numero = 0,
    this.cestos = const [],
    this.cesto = const [],
    this.figura,
  });

  static List<LaminaXogo> _laminas(Object? v) => List.unmodifiable([
        for (final l in (v as List?) ?? const [])
          LaminaXogo.fromJson(Map<String, dynamic>.from(l as Map)),
      ]);

  factory PasoXogo.fromJson(Map<String, dynamic> j) {
    final f = Map<String, dynamic>.from(j['frase'] as Map);
    return PasoXogo(
      tipo: TipoXogo.deCodigo(j['tipo']),
      frase: LocalizedString(gl: f['gl'] as String, es: f['es'] as String),
      en: f['en'] as String,
      laminas: _laminas(j['laminas']),
      resposta: (j['resposta'] as num?)?.toInt(),
      numero: (j['numero'] as num?)?.toInt() ?? 0,
      cestos: _laminas(j['cestos']),
      cesto: List.unmodifiable([
        for (final c in (j['cesto'] as List?) ?? const []) (c as num).toInt()
      ]),
      figura: j['figura'] as String?,
    );
  }
}

/// Las figuras que se trazan y se unen: `tools/gen_figuras.py`.
class FigurasXogo {
  final Map<String, List<List<Offset>>> trazos;
  final Map<String, ({List<Offset> puntos, bool pecha})> unir;

  const FigurasXogo(this.trazos, this.unir);

  static const asset = 'assets/content/xogos/figuras.json';
  static FigurasXogo? _lidas;
  static FigurasXogo? get lidas => _lidas;

  static Future<FigurasXogo> cargar() async =>
      _lidas ??= FigurasXogo.deTexto(await rootBundle.loadString(asset));

  factory FigurasXogo.deTexto(String texto) {
    final j = jsonDecode(texto) as Map<String, dynamic>;
    List<Offset> puntos(Object? v) => [
          for (final p in v as List)
            Offset(
                ((p as List)[0] as num).toDouble(), (p[1] as num).toDouble()),
        ];
    return FigurasXogo(
      {
        for (final e in (j['trazos'] as Map<String, dynamic>).entries)
          e.key: [for (final t in e.value as List) puntos(t)],
      },
      {
        for (final e in (j['unir'] as Map<String, dynamic>).entries)
          e.key: (
            puntos: puntos((e.value as Map)['puntos']),
            pecha: (e.value as Map)['pecha'] as bool,
          ),
      },
    );
  }
}
