import 'dart:convert';

import 'package:flutter/services.dart';

import '../../../core/localization/localized_string.dart';

class BloqueSeccionAsombro {
  final String steamId;
  final LocalizedString steamTitulo;
  final LocalizedString parteSteam;
  final LocalizedString asombro;
  final LocalizedString esperaAdulto;
  final LocalizedString accion;
  final List<String> inclue;

  const BloqueSeccionAsombro({
    required this.steamId,
    required this.steamTitulo,
    required this.parteSteam,
    required this.asombro,
    required this.esperaAdulto,
    required this.accion,
    required this.inclue,
  });

  factory BloqueSeccionAsombro.fromJson(Map<String, dynamic> j) {
    LocalizedString t(String k) =>
        LocalizedString.fromJson(j[k] as Map<String, dynamic>);
    return BloqueSeccionAsombro(
      steamId: j['steam_id'] as String,
      steamTitulo: t('steam_titulo'),
      parteSteam: t('parte_steam'),
      asombro: t('asombro'),
      esperaAdulto: t('espera_adulto'),
      accion: t('accion'),
      inclue: [
        for (final v in (j['inclue'] as List? ?? const [])) v.toString(),
      ],
    );
  }
}

class EntradaSeccionsAsombro {
  final String curso;
  final int mes;
  final int mesCalendario;
  final String steamId;
  final LocalizedString steamTitulo;
  final LocalizedString asombro;
  final Map<String, BloqueSeccionAsombro> seccions;

  const EntradaSeccionsAsombro({
    required this.curso,
    required this.mes,
    required this.mesCalendario,
    required this.steamId,
    required this.steamTitulo,
    required this.asombro,
    required this.seccions,
  });

  factory EntradaSeccionsAsombro.fromJson(Map<String, dynamic> j) {
    LocalizedString t(String k) =>
        LocalizedString.fromJson(j[k] as Map<String, dynamic>);
    final sec = j['seccions'] as Map<String, dynamic>;
    return EntradaSeccionsAsombro(
      curso: j['curso'] as String,
      mes: (j['mes'] as num).toInt(),
      mesCalendario: (j['mes_calendario'] as num).toInt(),
      steamId: j['steam_id'] as String,
      steamTitulo: t('steam_titulo'),
      asombro: t('asombro'),
      seccions: {
        for (final e in sec.entries)
          e.key: BloqueSeccionAsombro.fromJson(e.value as Map<String, dynamic>),
      },
    );
  }
}

class PlanSeccionsAsombro {
  static const asset = 'assets/content/escoita/seccions_asombro.json';
  static PlanSeccionsAsombro? _cache;

  final List<EntradaSeccionsAsombro> entradas;

  const PlanSeccionsAsombro({required this.entradas});

  static PlanSeccionsAsombro? get lido => _cache;

  static void sembrar(PlanSeccionsAsombro? valor) {
    _cache = valor;
  }

  static PlanSeccionsAsombro fromRaw(String raw) {
    final j = jsonDecode(raw) as Map<String, dynamic>;
    final lista = (j['entradas'] as List? ?? const [])
        .cast<Map<String, dynamic>>()
        .map(EntradaSeccionsAsombro.fromJson)
        .toList(growable: false);
    return PlanSeccionsAsombro(entradas: lista);
  }

  static Future<PlanSeccionsAsombro> cargar({AssetBundle? bundle}) async {
    final c = _cache;
    if (c != null && bundle == null) return c;
    final b = bundle ?? rootBundle;
    final parsed = fromRaw(await b.loadString(asset));
    if (bundle == null) _cache = parsed;
    return parsed;
  }

  EntradaSeccionsAsombro? para(String cursoId, int mes) {
    for (final e in entradas) {
      if (e.curso == cursoId && e.mes == mes) return e;
    }
    return null;
  }

  BloqueSeccionAsombro? bloquePara(
    String cursoId,
    int mes,
    String seccionClave,
  ) =>
      para(cursoId, mes)?.seccions[seccionClave];
}
