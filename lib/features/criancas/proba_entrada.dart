import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';

import '../../core/localization/app_language.dart';
import '../../core/localization/localized_string.dart';
import 'criancas_store.dart';

@immutable
class DescricionPeldano {
  const DescricionPeldano({
    required this.nivel,
    required this.comprension,
    required this.titulo,
  });

  final int nivel;
  final bool comprension;
  final LocalizedString titulo;

  factory DescricionPeldano.fromJson(Map<String, dynamic> j) =>
      DescricionPeldano(
        nivel: j['nivel'] is int ? j['nivel'] as int : 1,
        comprension: j['tipo']?.toString() == 'comprension',
        titulo: LocalizedString.fromJson(j['titulo']),
      );
}

@immutable
class ItemProba {
  const ItemProba({
    required this.id,
    required this.peldano,
    required this.steamId,
    required this.steamTitulo,
    required this.experimentoParte,
    required this.en,
    required this.enSignificado,
    required this.instrucion,
    required this.obxectoCasa,
    required this.lamina,
    required this.palabrasSemente,
  });

  final String id;
  final int peldano;
  final String steamId;
  final LocalizedString steamTitulo;
  final LocalizedString experimentoParte;
  final String en;
  final LocalizedString enSignificado;
  final LocalizedString instrucion;
  final LocalizedString obxectoCasa;
  final String lamina;
  final List<String> palabrasSemente;

  bool get esExpresion => peldano >= 4;

  bool contaAcerto(Observacion o) => esExpresion
      ? o == Observacion.di
      : (o == Observacion.entende || o == Observacion.di);

  factory ItemProba.fromJson(Map<String, dynamic> j) => ItemProba(
        id: j['id']?.toString() ?? '',
        peldano: j['peldano'] is int ? j['peldano'] as int : 1,
        steamId: j['steamId']?.toString() ?? '',
        steamTitulo: LocalizedString.fromJson(j['steamTitulo']),
        experimentoParte: LocalizedString.fromJson(j['experimentoParte']),
        en: j['en']?.toString() ?? '',
        enSignificado: LocalizedString.fromJson(j['enSignificado']),
        instrucion: LocalizedString.fromJson(j['instrucion']),
        obxectoCasa: LocalizedString.fromJson(j['obxectoCasa']),
        lamina: j['lamina']?.toString() ?? '',
        palabrasSemente: [
          for (final w in (j['palabrasSemente'] as List? ?? const []))
            w.toString(),
        ],
      );
}

/// De 0 a 2 años no hay toques: la familia ve diez palabras con su gesto
/// (O-20270101-1).
@immutable
class PrimeiraPalabra {
  const PrimeiraPalabra({
    required this.en,
    required this.significado,
    required this.xesto,
    required this.lamina,
  });

  final String en;
  final LocalizedString significado;
  final LocalizedString xesto;
  final String lamina;

  factory PrimeiraPalabra.fromJson(Map<String, dynamic> j) => PrimeiraPalabra(
        en: j['en']?.toString() ?? '',
        significado: LocalizedString.fromJson(j['significado']),
        xesto: LocalizedString.fromJson(j['xesto']),
        lamina: j['lamina']?.toString() ?? '',
      );
}

@immutable
class ResultadoProbaEntrada {
  const ResultadoProbaEntrada({
    required this.peldano,
    this.entende,
    this.di,
    this.semente = const {},
  });

  /// De 1 a 6, dentro de su curso.
  final int peldano;

  /// Escalones de `EscaleiraEntrada`; nulos de 0 a 2 años o si se salta.
  final int? entende;
  final int? di;
  final Map<String, Observacion> semente;
}

class CatalogoProbaEntrada {
  CatalogoProbaEntrada({
    required this.peldanos,
    required this.cursos,
    this.primeiras = const [],
  });

  static const assetPath = 'assets/content/nivel/proba_entrada.json';
  static CatalogoProbaEntrada? _cache;
  static CatalogoProbaEntrada? get lido => _cache;

  static void sembrar(CatalogoProbaEntrada c) => _cache = c;

  final List<DescricionPeldano> peldanos;
  final Map<String, List<ItemProba>> cursos;
  final List<PrimeiraPalabra> primeiras;

  static Future<CatalogoProbaEntrada> cargar({AssetBundle? bundle}) async {
    if (_cache != null && bundle == null) return _cache!;
    final raw = await (bundle ?? rootBundle).loadString(assetPath);
    final cat = fromJsonString(raw);
    if (bundle == null) _cache = cat;
    return cat;
  }

  static CatalogoProbaEntrada fromJsonString(String raw) {
    final doc = json.decode(raw) as Map<String, dynamic>;
    final pels = [
      for (final p in (doc['peldanos'] as List? ?? const []))
        DescricionPeldano.fromJson(p as Map<String, dynamic>),
    ];
    final cursosMap = <String, List<ItemProba>>{};
    final rawCursos = doc['cursos'] as Map<String, dynamic>? ?? const {};
    for (final e in rawCursos.entries) {
      cursosMap[e.key] = List.unmodifiable([
        for (final it in (e.value as List))
          ItemProba.fromJson(it as Map<String, dynamic>),
      ]);
    }
    return CatalogoProbaEntrada(
      peldanos: List.unmodifiable(pels),
      cursos: Map.unmodifiable(cursosMap),
      primeiras: List.unmodifiable([
        for (final p in (doc['primeirasPalabras'] as List? ?? const []))
          PrimeiraPalabra.fromJson(p as Map<String, dynamic>),
      ]),
    );
  }

  List<ItemProba> itemsDoCurso(String curso) =>
      cursos[curso] ?? cursos['curso_2_3'] ?? const [];

  DescricionPeldano? descricionDe(int peldano) {
    for (final p in peldanos) {
      if (p.nivel == peldano) return p;
    }
    return null;
  }

  /// Las cinco edades lo tienen: de 0 a 2 años, con las diez palabras.
  static bool debeFacerProba(Crianza c) => !c.probaCompletada;

  static String textoPeldano(int peldano, AppLanguage lang) {
    final p = peldano.clamp(1, 6);
    final isGl = lang == AppLanguage.gl;
    return switch (p) {
      1 => isGl
          ? 'Paso 1: comprende ordes con xesto'
          : 'Paso 1: comprende órdenes con gesto',
      2 => isGl ? 'Paso 2: sinala obxectos' : 'Paso 2: señala objetos',
      3 =>
        isGl ? 'Paso 3: distingue contrastes' : 'Paso 3: distingue contrastes',
      4 =>
        isGl ? 'Paso 4: di palabras soltas' : 'Paso 4: dice palabras sueltas',
      5 => isGl ? 'Paso 5: xunta dúas palabras' : 'Paso 5: junta dos palabras',
      _ => isGl ? 'Paso 6: di frases curtas' : 'Paso 6: dice frases cortas',
    };
  }
}
