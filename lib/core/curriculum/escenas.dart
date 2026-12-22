import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';

import '../../data/models/leccion_model.dart';
import '../../data/models/phonetic_viseme_lexicon.dart';
import '../../data/models/word_item_model.dart';
import '../localization/app_language.dart';
import '../localization/localized_string.dart';

/// Una palabra de la escena con su lámina y lo que significa (O-20261216-2).
class PalabraEscena {
  final String clave;
  final String id;
  final String en;
  final String? lamina;
  final LocalizedString significado;

  const PalabraEscena({
    required this.clave,
    required this.id,
    required this.en,
    required this.lamina,
    required this.significado,
  });

  /// La palabra como ítem de la sesión: misma voz, lámina y significado.
  WordItem toWordItem() => PhoneticVisemeLexicon.resolve(
        en,
        meaning: significado,
        laminaKey: lamina,
      ).copyWith(id: id);

  factory PalabraEscena.fromJson(Map<String, dynamic> j) => PalabraEscena(
        clave: j['clave'] as String,
        id: j['id'] as String,
        en: j['en'] as String,
        lamina: j['lamina'] as String?,
        significado:
            LocalizedString.fromJson(j['significado'] as Map<String, dynamic>),
      );
}

/// Una pregunta de la cadena: «toca» (el niño señala una de tres láminas) o
/// «cuerpo» (lo hace con el cuerpo o lo busca en la habitación).
class PreguntaEscena {
  final String tipo;
  final String en;
  final LocalizedString significado;
  final List<String> palabras;
  final String? respuesta;
  final List<String> opciones;

  const PreguntaEscena({
    required this.tipo,
    required this.en,
    required this.significado,
    required this.palabras,
    this.respuesta,
    this.opciones = const [],
  });

  bool get esToca => tipo == 'toca' && respuesta != null && opciones.isNotEmpty;

  factory PreguntaEscena.fromJson(Map<String, dynamic> j) => PreguntaEscena(
        tipo: j['tipo'] as String,
        en: j['en'] as String,
        significado: LocalizedString(
          gl: j['gl'] as String,
          es: j['es'] as String,
        ),
        palabras: [for (final p in j['palabras'] as List) p as String],
        respuesta: j['respuesta'] as String?,
        opciones: [for (final p in (j['opciones'] as List?) ?? []) p as String],
      );
}

/// O-20261217-3: un paso del diálogo escalonado de Lúa. Lúa pregunta, el
/// niño contesta y Lúa amplía su respuesta (lectura dialógica). Las seis
/// fases, en orden: ancla (lo que ya sabe), nombre, cualidad, accion,
/// porque y casa.
class PasoDialogo {
  final String fase;
  final String lamina;
  final String en;
  final LocalizedString significado;
  final String respuesta;
  final LocalizedString respuestaSignificado;

  const PasoDialogo({
    required this.fase,
    required this.lamina,
    required this.en,
    required this.significado,
    required this.respuesta,
    required this.respuestaSignificado,
  });

  /// El nombre de la fase para la persona adulta.
  LocalizedString get nomeFase => switch (fase) {
        'ancla' =>
          const LocalizedString(gl: 'O que xa sabe', es: 'Lo que ya sabe'),
        'casa' => const LocalizedString(gl: 'Na casa', es: 'En casa'),
        'porque' => const LocalizedString(
            gl: 'Que pasa e por que', es: 'Qué pasa y por qué'),
        _ => const LocalizedString(
            gl: 'Unha pregunta leva a outra', es: 'Una pregunta lleva a otra'),
      };

  factory PasoDialogo.fromJson(Map<String, dynamic> j) => PasoDialogo(
        fase: j['fase'] as String,
        lamina: j['palabra'] as String,
        en: j['en'] as String,
        significado:
            LocalizedString(gl: j['gl'] as String, es: j['es'] as String),
        respuesta: j['r_en'] as String,
        respuestaSignificado:
            LocalizedString(gl: j['r_gl'] as String, es: j['r_es'] as String),
      );
}

/// Cómo se conectan dos palabras de la escena: `star` está en `night`.
class ConexionEscena {
  final String de;
  final String tipo;
  final String a;

  /// La frase que une las dos palabras, escrita a mano (lunes a jueves de 2 a
  /// 6 años).
  final LocalizedString? frase;

  const ConexionEscena({
    required this.de,
    required this.tipo,
    required this.a,
    this.frase,
  });

  /// La conexión dicha en la lengua de la pantalla, con el inglés de las dos
  /// palabras: «lantern lleva dentro candle».
  String? enTexto(EscenaSemana e, AppLanguage lang) {
    if (frase case final f?) return f.resolve(lang);
    final x = e.palabras[de]?.en, y = e.palabras[a]?.en;
    final como = tipos[tipo]?.resolve(lang);
    return x == null || y == null || como == null ? null : '$x $como $y';
  }

  static const tipos = <String, LocalizedString>{
    'accion': LocalizedString(gl: 'faise con', es: 'se hace con'),
    'lugar': LocalizedString(gl: 'está en', es: 'está en'),
    'contrario':
        LocalizedString(gl: 'é o contrario de', es: 'es lo contrario de'),
    'color': LocalizedString(gl: 'é de cor', es: 'es de color'),
    'partes': LocalizedString(gl: 'ten', es: 'tiene'),
    'tamano': LocalizedString(gl: 'é', es: 'es'),
    'tipo': LocalizedString(gl: 'vai con', es: 'va con'),
    'estacion': LocalizedString(gl: 'vai con', es: 'va con'),
    'necesita': LocalizedString(gl: 'necesita', es: 'necesita'),
    'protege': LocalizedString(gl: 'protexe con', es: 'protege con'),
    'con': LocalizedString(gl: 'vai con', es: 'va con'),
    'contiene': LocalizedString(gl: 'leva dentro', es: 'lleva dentro'),
    'peso': LocalizedString(gl: 'pesa', es: 'pesa'),
    'sabor': LocalizedString(gl: 'sabe', es: 'sabe'),
    'sensacion': LocalizedString(gl: 'é', es: 'es'),
    'sonido': LocalizedString(gl: 'soa', es: 'suena'),
    'steam': LocalizedString(
        gl: 'no experimento, con', es: 'en el experimento, con'),
  };

  factory ConexionEscena.fromJson(Map<String, dynamic> j) => ConexionEscena(
        de: j['de'] as String,
        tipo: j['tipo'] as String,
        a: j['a'] as String,
        frase: j['es'] == null
            ? null
            : LocalizedString(gl: j['gl'] as String, es: j['es'] as String),
      );
}

/// R-3569: un día de lunes a jueves de la escena (2 a 6 años). Lleva las
/// palabras de la lista de la semana que tocan ese día, cada una con su
/// conexión con la escena y su pregunta.
class DiaEscena {
  final int dia;
  final List<String> palabras;
  final List<ConexionEscena> conexiones;
  final List<PreguntaEscena> cadena;

  const DiaEscena({
    required this.dia,
    required this.palabras,
    this.conexiones = const [],
    this.cadena = const [],
  });

  factory DiaEscena.fromJson(Map<String, dynamic> j) => DiaEscena(
        dia: (j['dia'] as num).toInt(),
        palabras: [for (final p in j['palabras'] as List) p as String],
        conexiones: [
          for (final c in (j['conexiones'] as List?) ?? [])
            ConexionEscena.fromJson(c as Map<String, dynamic>),
        ],
        cadena: [
          for (final p in (j['cadena'] as List?) ?? [])
            PreguntaEscena.fromJson(p as Map<String, dynamic>),
        ],
      );
}

/// La escena de una semana: una palabra centro, sus satélites, cómo se
/// conectan y la cadena de preguntas que las recorre.
class EscenaSemana {
  final String id;
  final int mes;
  final int semana;
  final LocalizedString tema;

  /// R-STEAM: el STEAM del mes de esta escena y su fenómeno.
  final LocalizedString? steam;
  final String? fenomeno;
  final String centro;
  final List<String> satelites;
  final List<ConexionEscena> conexiones;
  final List<String> repasa;
  final List<PreguntaEscena> cadena;

  /// O-20261217-3: el diálogo escalonado de Lúa (vacío en 0-2).
  final List<PasoDialogo> dialogo;
  final Map<String, PalabraEscena> palabras;

  /// O-20261217-2: núcleo, más y apoyo de la semana, con sus rutinas de
  /// casa, sacados de la propia escena (en 0-2 salen del proyecto).
  final Map<String, CapaSemanal> capas;

  /// R-3569: las palabras de la semana repartidas de lunes (1) a jueves (4).
  final List<DiaEscena> dias;

  const EscenaSemana({
    required this.id,
    required this.mes,
    required this.semana,
    required this.tema,
    this.steam,
    this.fenomeno,
    required this.centro,
    required this.satelites,
    this.conexiones = const [],
    required this.repasa,
    required this.cadena,
    this.dialogo = const [],
    required this.palabras,
    this.capas = const {},
    this.dias = const [],
  });

  /// Máximo de preguntas de la escena en la sesión de cinco minutos.
  static const int maxCadenaSesion = 13;

  /// R-3569: la escena del día [weekday] (1 lunes … 7 domingo). De lunes a
  /// jueves suma las palabras de ese día, con sus conexiones, y pone sus
  /// preguntas delante de la cadena, que se corta a [maxCadenaSesion] para
  /// que quepa en la sesión. El viernes y el fin de semana, la escena entera.
  EscenaSemana paraElDia(int weekday) {
    final d = dias.where((x) => x.dia == weekday).firstOrNull;
    if (d == null) return this;
    final propias = {centro, ...satelites};
    final extra = [
      for (final k in d.palabras)
        if (!propias.contains(k)) k,
    ];
    return EscenaSemana(
      id: id,
      mes: mes,
      semana: semana,
      tema: tema,
      steam: steam,
      fenomeno: fenomeno,
      centro: centro,
      satelites: [...satelites, ...extra],
      conexiones: [...conexiones, ...d.conexiones],
      repasa: repasa,
      cadena: [...d.cadena, ...cadena].take(maxCadenaSesion).toList(),
      dialogo: dialogo,
      palabras: palabras,
      capas: capas,
      // Ya es la escena de un día: volver a pedir el día no suma nada.
      dias: const [],
    );
  }

  /// Las palabras que entran ese día (vacío el viernes y el fin de semana).
  List<PalabraEscena> palabrasDelDia(int weekday) => [
        for (final d in dias)
          if (d.dia == weekday)
            for (final k in d.palabras)
              if (palabras[k] case final p?) p,
      ];

  /// La palabra centro y sus satélites, en ese orden.
  List<PalabraEscena> get foco => [
        for (final k in [centro, ...satelites])
          if (palabras[k] case final p?) p,
      ];

  /// Las palabras de la escena ajustadas al cupo del niño: el centro
  /// siempre, y detrás los satélites hasta el cupo.
  List<PalabraEscena> focoConCupo(int? cupo) {
    final f = foco;
    if (cupo == null || cupo >= f.length) return f;
    return f.take(cupo < 1 ? 1 : cupo).toList(growable: false);
  }

  factory EscenaSemana.fromJson(Map<String, dynamic> j) => EscenaSemana(
        id: j['id'] as String,
        mes: (j['mes'] as num).toInt(),
        semana: (j['semana'] as num).toInt(),
        tema: LocalizedString.fromJson(j['tema'] as Map<String, dynamic>),
        steam: switch (j['steam']) {
          {'titulo': final Map<String, dynamic> t} =>
            LocalizedString.fromJson(t),
          _ => null,
        },
        fenomeno: (j['steam'] as Map<String, dynamic>?)?['fenomeno'] as String?,
        centro: j['centro'] as String,
        satelites: [for (final p in j['satelites'] as List) p as String],
        conexiones: [
          for (final c in (j['conexiones'] as List?) ?? [])
            ConexionEscena.fromJson(c as Map<String, dynamic>),
        ],
        repasa: [for (final p in j['repasa'] as List) p as String],
        cadena: [
          for (final p in j['cadena'] as List)
            PreguntaEscena.fromJson(p as Map<String, dynamic>),
        ],
        dialogo: [
          for (final p in (j['dialogo'] as List?) ?? [])
            PasoDialogo.fromJson(p as Map<String, dynamic>),
        ],
        palabras: {
          for (final e in (j['palabras'] as Map<String, dynamic>).entries)
            e.key: PalabraEscena.fromJson(e.value as Map<String, dynamic>),
        },
        capas: {
          for (final e
              in ((j['capas'] as Map<String, dynamic>?) ?? const {}).entries)
            e.key: CapaSemanal.fromJson(e.value as Map<String, dynamic>),
        },
        dias: [
          for (final d in (j['dias'] as List?) ?? [])
            DiaEscena.fromJson(d as Map<String, dynamic>),
        ],
      );
}

/// Las 40 escenas de un curso, en el orden del curso (septiembre a junio).
class EscenasCurso {
  final String curso;
  final List<EscenaSemana> escenas;

  const EscenasCurso({required this.curso, required this.escenas});

  factory EscenasCurso.fromJson(Map<String, dynamic> j) => EscenasCurso(
        curso: j['curso'] as String,
        escenas: [
          for (final e in j['escenas'] as List)
            EscenaSemana.fromJson(e as Map<String, dynamic>),
        ],
      );

  int _indice(int mes, int semana) =>
      escenas.indexWhere((e) => e.mes == mes && e.semana == semana);

  /// La escena de la semana que toca. Si el mes no es lectivo (julio,
  /// agosto) o la semana no existe, la primera semana de ese mes, y si no,
  /// ninguna: nunca se enseña otra en su lugar.
  EscenaSemana? da(int mes, int semana) {
    final i = _indice(mes, semana);
    if (i >= 0) return escenas[i];
    for (final e in escenas) {
      if (e.mes == mes) return e;
    }
    return null;
  }

  /// Las escenas anteriores a la de esta semana, de la más cercana a la más
  /// lejana: de ellas salen los repasos encadenados.
  List<EscenaSemana> anterioresA(EscenaSemana escena) {
    final i = escenas.indexWhere((e) => e.id == escena.id);
    if (i <= 0) return const [];
    return escenas.sublist(0, i).reversed.toList();
  }
}

/// Carga `assets/content/escenas/escenas_<curso>.json` una vez por curso.
class EscenasRepositorio {
  EscenasRepositorio._();

  static final Map<String, EscenasCurso?> _cache = {};

  static EscenasCurso? sync(String cursoId) => _cache[cursoId];

  static Future<EscenasCurso?> cargar(
    String cursoId, {
    AssetBundle? bundle,
  }) async {
    if (_cache.containsKey(cursoId)) return _cache[cursoId];
    try {
      final raw = await (bundle ?? rootBundle)
          .loadString('assets/content/escenas/escenas_$cursoId.json');
      final escenas = EscenasCurso.fromJson(
        json.decode(raw) as Map<String, dynamic>,
      );
      _cache[cursoId] = escenas;
      return escenas;
    } on FlutterError {
      // Edad sin escenas todavía: la sesión sigue con su recorrido de siempre.
      _cache[cursoId] = null;
      return null;
    }
  }

  /// Solo para tests.
  static void poner(String cursoId, EscenasCurso? escenas) =>
      _cache[cursoId] = escenas;
}
