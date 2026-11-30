import 'dart:convert';

import 'package:flutter/services.dart';

import '../../../core/localization/localized_string.dart';

class PezaXogoSimbolico {
  final String curso;
  final int mes;
  final int mesCalendario;
  final String steamId;
  final LocalizedString steamTitulo;
  final LocalizedString parteSteam;
  final LocalizedString graduacion;
  final LocalizedString asombro;
  final LocalizedString esperaAdulto;
  final LocalizedString queFaiAdulto;
  final LocalizedString queFaiNeno;
  final LocalizedString fraseModelo;

  const PezaXogoSimbolico({
    required this.curso,
    required this.mes,
    required this.mesCalendario,
    required this.steamId,
    required this.steamTitulo,
    required this.parteSteam,
    required this.graduacion,
    required this.asombro,
    required this.esperaAdulto,
    required this.queFaiAdulto,
    required this.queFaiNeno,
    required this.fraseModelo,
  });

  factory PezaXogoSimbolico.fromJson(Map<String, dynamic> j) {
    LocalizedString t(String k) =>
        LocalizedString.fromJson(j[k] as Map<String, dynamic>);
    return PezaXogoSimbolico(
      curso: j['curso'] as String,
      mes: (j['mes'] as num).toInt(),
      mesCalendario: (j['mes_calendario'] as num).toInt(),
      steamId: j['steam_id'] as String,
      steamTitulo: t('steam_titulo'),
      parteSteam: t('parte_steam'),
      graduacion: t('graduacion'),
      asombro: t('asombro'),
      esperaAdulto: t('espera_adulto'),
      queFaiAdulto: t('que_fai_adulto'),
      queFaiNeno: t('que_fai_neno'),
      fraseModelo: t('frase_modelo'),
    );
  }
}

class PlanXogoSimbolico {
  static const asset = 'assets/content/escoita/xogo_simbolico.json';
  static PlanXogoSimbolico? _cache;

  final List<PezaXogoSimbolico> piezas;

  const PlanXogoSimbolico({required this.piezas});

  static PlanXogoSimbolico? get lido => _cache;

  static void sembrar(PlanXogoSimbolico? valor) {
    _cache = valor;
  }

  static PlanXogoSimbolico fromRaw(String raw) {
    final j = jsonDecode(raw) as Map<String, dynamic>;
    final lista = (j['piezas'] as List? ?? const [])
        .cast<Map<String, dynamic>>()
        .map(PezaXogoSimbolico.fromJson)
        .toList(growable: false);
    return PlanXogoSimbolico(piezas: lista);
  }

  static Future<PlanXogoSimbolico> cargar({AssetBundle? bundle}) async {
    final c = _cache;
    if (c != null && bundle == null) return c;
    final b = bundle ?? rootBundle;
    final parsed = fromRaw(await b.loadString(asset));
    if (bundle == null) _cache = parsed;
    return parsed;
  }

  PezaXogoSimbolico? para(String cursoId, int mes) {
    for (final p in piezas) {
      if (p.curso == cursoId && p.mes == mes) return p;
    }
    return null;
  }
}
