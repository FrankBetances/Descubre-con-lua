import 'dart:convert';

import 'package:flutter/foundation.dart';

import '../../core/localization/localized_string.dart';
import 'asamblea_segundo_ciclo_model.dart'
    show ComandoTPR, FaseAsamblea, TipoFaseAsamblea;

/// Cómo se trabaja la orden hoy. Es lo que cambia de un día a otro.
enum ModoDoDia {
  novo,
  material,
  combinar,
  cancion,
  elixir,
  serie,
  ritmo,
  historia,
  rol,
  senModelo,
  contexto,
  familias,
  festa;

  static ModoDoDia fromClave(String? clave) {
    for (final m in values) {
      if (m.name == clave) return m;
    }
    return ModoDoDia.novo;
  }
}

/// Una semana de la progresión: número, nombre y lo que persigue.
@immutable
class SemanaDeProgresion {
  final int numero;
  final LocalizedString nome;
  final LocalizedString meta;

  const SemanaDeProgresion({
    required this.numero,
    required this.nome,
    required this.meta,
  });

  factory SemanaDeProgresion.fromJson(Map<String, dynamic> json) =>
      SemanaDeProgresion(
        numero: (json['numero'] as num?)?.toInt() ?? 0,
        nome: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['nome'] as Map? ?? {})),
        meta: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['meta'] as Map? ?? {})),
      );
}

/// Un día de asamblea: qué órdenes del mes se trabajan y cómo.
///
/// La temática, el material, la canción y las órdenes siguen siendo las del
/// mes, que salen del documento curricular. Lo que este día aporta es el
/// FOCO y la CONSIGNA de la fase núcleo, y qué órdenes entran. Así la asamblea
/// del martes no es la del lunes, que es lo que Frank pidió.
@immutable
class DiaDeProgresion {
  final int semana;
  final int dia;
  final LocalizedString nomeDia;
  final LocalizedString foco;
  final LocalizedString consigna;

  /// Índices sobre `comandosL3` de la fase núcleo del mes.
  final List<int> comandos;
  final ModoDoDia modo;

  const DiaDeProgresion({
    required this.semana,
    required this.dia,
    required this.nomeDia,
    required this.foco,
    required this.consigna,
    required this.comandos,
    required this.modo,
  });

  factory DiaDeProgresion.fromJson(Map<String, dynamic> json) {
    final raw = json['comandos'];
    final comandos = <int>[];
    if (raw is List) {
      for (final c in raw) {
        if (c is num) comandos.add(c.toInt());
      }
    }
    return DiaDeProgresion(
      semana: (json['semana'] as num?)?.toInt() ?? 1,
      dia: (json['dia'] as num?)?.toInt() ?? 1,
      nomeDia: LocalizedString.fromJson(
          Map<String, dynamic>.from(json['nomeDia'] as Map? ?? {})),
      foco: LocalizedString.fromJson(
          Map<String, dynamic>.from(json['foco'] as Map? ?? {})),
      consigna: LocalizedString.fromJson(
          Map<String, dynamic>.from(json['consigna'] as Map? ?? {})),
      comandos: List.unmodifiable(comandos),
      modo: ModoDoDia.fromClave(json['modo']?.toString()),
    );
  }

  /// Las fases del mes con ESTE día dentro.
  ///
  /// Solo cambia la fase núcleo: la apertura, el ritmo y la calma son el
  /// ritual, y el ritual se repite a propósito. En el núcleo entra la consigna
  /// del día y quedan solo las órdenes que hoy tocan, en el orden del día. Si
  /// el mes tiene menos órdenes de las que el día pide, se recortan los
  /// índices que no existen; nunca se queda sin ninguna.
  List<FaseAsamblea> aplicarA(List<FaseAsamblea> fases) {
    return [
      for (final f in fases)
        if (f.tipo == TipoFaseAsamblea.coreTprChallenge &&
            f.comandosL3.isNotEmpty)
          f.copyWith(
            consignaDocente: consigna,
            comandosL3: _ordesDeHoxe(f),
          )
        else
          f,
    ];
  }

  List<ComandoTPR> _ordesDeHoxe(FaseAsamblea f) {
    final elixidas = [
      for (final i in comandos)
        if (i >= 0 && i < f.comandosL3.length) f.comandosL3[i],
    ];
    return elixidas.isEmpty ? [f.comandosL3.first] : elixidas;
  }
}

/// La progresión de un tramo: 4 semanas x 5 días, escalonadas.
@immutable
class ProgresionDoMes {
  final String id;
  final LocalizedString nota;

  /// La línea para la adulta en la fase de reto TPR (M4.1): cómo se dice la
  /// orden en este tramo. `null` si el fichero no la trae.
  final LocalizedString? lineaAdulta;

  /// Los segundos de la espera visible del reto (M4.2). Sin el campo, 5.
  final int esperaSegundos;
  final List<SemanaDeProgresion> semanas;
  final List<DiaDeProgresion> dias;

  const ProgresionDoMes({
    required this.id,
    required this.nota,
    this.lineaAdulta,
    this.esperaSegundos = 5,
    required this.semanas,
    required this.dias,
  });

  /// La clave del tramo: lo que va detrás de «progresion.» en el id.
  String get clave => id.startsWith('progresion.') ? id.substring(11) : id;

  factory ProgresionDoMes.fromJson(Map<String, dynamic> json) {
    final semanas = <SemanaDeProgresion>[];
    for (final s in (json['semanas'] as List? ?? const [])) {
      if (s is Map) {
        semanas.add(SemanaDeProgresion.fromJson(Map<String, dynamic>.from(s)));
      }
    }
    final dias = <DiaDeProgresion>[];
    for (final d in (json['dias'] as List? ?? const [])) {
      if (d is Map) {
        dias.add(DiaDeProgresion.fromJson(Map<String, dynamic>.from(d)));
      }
    }
    return ProgresionDoMes(
      id: (json['id'] as String?)?.trim() ?? '',
      nota: LocalizedString.fromJson(
          Map<String, dynamic>.from(json['nota'] as Map? ?? {})),
      lineaAdulta: json['lineaAdulta'] is Map
          ? LocalizedString.fromJson(
              Map<String, dynamic>.from(json['lineaAdulta'] as Map))
          : null,
      esperaSegundos: (json['esperaSegundos'] as num?)?.toInt() ?? 5,
      semanas: List.unmodifiable(semanas),
      dias: List.unmodifiable(dias),
    );
  }

  static ProgresionDoMes fromRaw(String raw) {
    final decoded = jsonDecode(raw);
    if (decoded is! Map) {
      throw const FormatException('progresión: non é un obxecto');
    }
    return ProgresionDoMes.fromJson(Map<String, dynamic>.from(decoded));
  }

  SemanaDeProgresion? semana(int numero) {
    for (final s in semanas) {
      if (s.numero == numero) return s;
    }
    return null;
  }

  DiaDeProgresion? dia(int semana, int dia) {
    for (final d in dias) {
      if (d.semana == semana && d.dia == dia) return d;
    }
    return null;
  }

  /// LA cuenta de la semana de toda la app (O-20261228-2): de lunes a
  /// domingo. El mes y la semana salen del LUNES de la semana natural, para que
  /// el tema y las palabras no cambien a mitad. El sábado y el domingo son de
  /// la semana que acaba; con [preparar] (el aula) son de la que empieza.
  ///
  /// El lunes 29, 30 o 31 es semana 4. Si ese lunes cae en julio o agosto y
  /// hoy ya es de curso, semana 1 de septiembre. En julio y agosto no hay
  /// curso y la cuenta es la del día del mes.
  static ({int mes, int semana}) semanaNatural(
    DateTime d, {
    bool preparar = false,
  }) {
    bool verao(DateTime x) => x.month == 7 || x.month == 8;
    int doMes(DateTime x) => ((x.day - 1) ~/ 7 + 1).clamp(1, 4);
    if (verao(d)) return (mes: d.month, semana: doMes(d));
    var luns = DateTime(d.year, d.month, d.day - (d.weekday - 1), 12);
    if (preparar && d.weekday > 5) {
      final seguinte = DateTime(d.year, d.month, d.day + 8 - d.weekday, 12);
      // A finales de junio no hay lunes que preparar.
      if (seguinte.month != 7) luns = seguinte;
    }
    if (verao(luns)) return (mes: 9, semana: 1);
    return (mes: luns.month, semana: doMes(luns));
  }

  /// El día que toca hoy: la semana (1-4) y el día laborable (1-5), para el
  /// aula. En fin de semana se abre por el lunes siguiente, que es el que se
  /// prepara. Si el mes elegido no es el de esa semana, por el primer día.
  static ({int semana, int dia}) hoxe({
    DateTime? agora,
    int? mesElixido,
    bool preparar = true,
  }) {
    final d = agora ?? DateTime.now();
    final s = semanaNatural(d, preparar: preparar);
    if (mesElixido != null && mesElixido != s.mes) {
      return (semana: 1, dia: 1);
    }
    final dia = d.weekday > 5 ? 1 : d.weekday;
    return (semana: s.semana, dia: dia);
  }
}
