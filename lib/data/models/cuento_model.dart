import 'package:flutter/foundation.dart';
import '../../core/localization/app_language.dart';
import '../../core/localization/localized_string.dart';

/// Total Physical Response (TPR) oral instruction in English with Galician/Spanish guidance.
@immutable
class CuentoTprOral {
  final String fraseEn;
  final String comandoGl;
  final String comandoEs;

  const CuentoTprOral({
    required this.fraseEn,
    required this.comandoGl,
    required this.comandoEs,
  });

  factory CuentoTprOral.fromJson(Map<String, dynamic> json) {
    return CuentoTprOral(
      fraseEn: json['fraseEn']?.toString().trim() ??
          json['frase_en']?.toString().trim() ??
          '',
      comandoGl: json['comandoGl']?.toString().trim() ??
          json['comando_gl']?.toString().trim() ??
          '',
      comandoEs: json['comandoEs']?.toString().trim() ??
          json['comando_es']?.toString().trim() ??
          '',
    );
  }

  Map<String, dynamic> toJson() => {
        'fraseEn': fraseEn,
        'comandoGl': comandoGl,
        'comandoEs': comandoEs,
      };

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is CuentoTprOral &&
          runtimeType == other.runtimeType &&
          fraseEn == other.fraseEn &&
          comandoGl == other.comandoGl &&
          comandoEs == other.comandoEs;

  @override
  int get hashCode => Object.hash(fraseEn, comandoGl, comandoEs);

  @override
  String toString() => 'CuentoTprOral($fraseEn)';
}

/// Single page in a progressive pedagogical story.
@immutable
class CuentoPagina {
  final int numero;
  final LocalizedString? tituloPagina;
  final String lamina;
  final LocalizedString texto;
  final LocalizedString? preguntaImaxe;

  /// La pregunta de hablar de esta página (O-20270101-2): `preguntaImaxe` se
  /// contesta señalando; esta, explicando. Nula en los cuentos sin rehacer.
  final LocalizedString? preguntaExplicar;
  final LocalizedString? guiaAtencion;
  final List<String> vocabularioClave;

  /// El mismo vocabulario en castellano.
  ///
  /// Hasta ahora había UNA lista para las dos lenguas, así que una familia
  /// castellanohablante veía «Acollemento, Cóxegas, Ourizo». Y era la misma
  /// lista en los cien cuentos.
  final List<String> vocabularioClaveEs;

  /// Las palabras inglesas de la semana que salen en ESTA página, tal y como
  /// están en el curso TPR (`assets/content/tpr/`). En el texto van entre
  /// “…”, que es la marca con la que la voz las lee en inglés.
  ///
  /// Es lo que ata el cuento a las palabras del día: la semana trae veinte
  /// palabras y su cuento las lleva todas, repartidas por las páginas. Vacía
  /// en los cuentos del banco, que no son de ninguna semana.
  final List<String> palabras;

  const CuentoPagina({
    required this.numero,
    this.tituloPagina,
    required this.lamina,
    required this.texto,
    this.preguntaImaxe,
    this.preguntaExplicar,
    this.guiaAtencion,
    required this.vocabularioClave,
    this.vocabularioClaveEs = const [],
    this.palabras = const [],
  });

  /// El vocabulario en la lengua activa. Si el castellano no viniera en el
  /// JSON, se cae al galego antes que dejar la tarjeta vacía.
  List<String> vocabularioPara(AppLanguage lang) =>
      lang == AppLanguage.gl || vocabularioClaveEs.isEmpty
          ? vocabularioClave
          : vocabularioClaveEs;

  static List<String> _listaDeTexto(Object? raw) => raw is List
      ? raw.map((e) => e.toString().trim()).toList()
      : const <String>[];

  factory CuentoPagina.fromJson(Map<String, dynamic> json) {
    final rawVocab = json['vocabularioClave'] ?? json['vocabulario_clave'];
    final List<String> vocabList;
    if (rawVocab is List) {
      vocabList = rawVocab.map((e) => e.toString().trim()).toList();
    } else {
      vocabList = const [];
    }

    final rawTitulo = json['tituloPagina'] ?? json['titulo_pagina'];
    final LocalizedString? titulo = rawTitulo is Map<String, dynamic>
        ? LocalizedString.fromJson(rawTitulo)
        : null;

    final rawPregunta = json['preguntaImaxe'] ??
        json['pregunta_imaxe'] ??
        json['preguntaComprension'] ??
        json['pregunta_comprension'];
    final LocalizedString? pregunta = rawPregunta is Map<String, dynamic>
        ? LocalizedString.fromJson(rawPregunta)
        : null;

    final rawExplicar = json['preguntaExplicar'];
    final LocalizedString? explicar = rawExplicar is Map<String, dynamic>
        ? LocalizedString.fromJson(rawExplicar)
        : null;

    final rawGuia = json['guiaAtencion'] ?? json['guia_atencion'];
    final LocalizedString? guia = rawGuia is Map<String, dynamic>
        ? LocalizedString.fromJson(rawGuia)
        : null;

    return CuentoPagina(
      numero: (json['numero'] as num?)?.toInt() ??
          (json['orden'] as num?)?.toInt() ??
          1,
      tituloPagina: titulo,
      lamina: json['lamina']?.toString().trim() ?? '',
      texto: LocalizedString.fromJson(
        json['texto'] as Map<String, dynamic>? ?? const {},
      ),
      preguntaImaxe: pregunta,
      preguntaExplicar: explicar,
      guiaAtencion: guia,
      vocabularioClave: List.unmodifiable(vocabList),
      vocabularioClaveEs: List.unmodifiable(_listaDeTexto(
          json['vocabularioClaveEs'] ?? json['vocabulario_clave_es'])),
      palabras: List.unmodifiable(_listaDeTexto(json['palabras'])),
    );
  }

  Map<String, dynamic> toJson() => {
        'numero': numero,
        if (tituloPagina != null) 'tituloPagina': tituloPagina!.toJson(),
        'lamina': lamina,
        'texto': texto.toJson(),
        if (preguntaImaxe != null) 'preguntaImaxe': preguntaImaxe!.toJson(),
        if (preguntaExplicar != null)
          'preguntaExplicar': preguntaExplicar!.toJson(),
        if (guiaAtencion != null) 'guiaAtencion': guiaAtencion!.toJson(),
        'vocabularioClave': vocabularioClave,
        'vocabularioClaveEs': vocabularioClaveEs,
        if (palabras.isNotEmpty) 'palabras': palabras,
      };

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is CuentoPagina &&
          runtimeType == other.runtimeType &&
          numero == other.numero &&
          tituloPagina == other.tituloPagina &&
          lamina == other.lamina &&
          texto == other.texto &&
          preguntaImaxe == other.preguntaImaxe &&
          preguntaExplicar == other.preguntaExplicar &&
          guiaAtencion == other.guiaAtencion &&
          listEquals(vocabularioClave, other.vocabularioClave) &&
          listEquals(palabras, other.palabras);

  @override
  int get hashCode => Object.hash(
        numero,
        tituloPagina,
        lamina,
        texto,
        preguntaImaxe,
        preguntaExplicar,
        guiaAtencion,
        Object.hashAll(vocabularioClave),
        Object.hashAll(palabras),
      );

  @override
  String toString() => 'CuentoPagina(p.$numero, lamina: $lamina)';
}

/// La misión de un día de la semana, atada a la historia (O-20270101-2): lo que
/// hacen juntos y las palabras de la semana que se usan al hacerlo. El texto
/// del cuento lleva solo las palabras que mueven la historia; las demás están
/// todas aquí, y ninguna se queda fuera (R-3569).
@immutable
class MisionDoConto {
  /// 2 (martes) a 5 (viernes). El lunes es la primera lectura.
  final int dia;
  final LocalizedString proposta;

  /// Tal y como están en el curso TPR.
  final List<String> palabras;

  const MisionDoConto({
    required this.dia,
    required this.proposta,
    required this.palabras,
  });

  factory MisionDoConto.fromJson(Map<String, dynamic> json) => MisionDoConto(
        dia: (json['dia'] as num).toInt(),
        proposta: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['proposta'] as Map)),
        palabras: List.unmodifiable([
          for (final p in json['palabras'] as List? ?? const [])
            p.toString().trim(),
        ]),
      );

  Map<String, dynamic> toJson() => {
        'dia': dia,
        'proposta': proposta.toJson(),
        'palabras': palabras,
      };

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is MisionDoConto &&
          dia == other.dia &&
          proposta == other.proposta &&
          listEquals(palabras, other.palabras);

  @override
  int get hashCode => Object.hash(dia, proposta, Object.hashAll(palabras));
}

/// Comprehension question graduated by Bloom's cognitive taxonomy for early childhood.
@immutable
class PreguntaGraduada {
  final int nivel; // 1: Literal, 2: Inferencial, 3: Crítico/Creativo
  final String rangoIdade;
  final LocalizedString? tipo;
  final LocalizedString enunciado;
  final LocalizedString? obxectivo;
  final LocalizedString? respostaModelo;
  final LocalizedString? pistaEducadora;

  const PreguntaGraduada({
    required this.nivel,
    required this.rangoIdade,
    this.tipo,
    required this.enunciado,
    this.obxectivo,
    this.respostaModelo,
    this.pistaEducadora,
  });

  factory PreguntaGraduada.fromJson(Map<String, dynamic> json) {
    final rawTipo = json['tipo'];
    final LocalizedString? tipo = rawTipo is Map<String, dynamic>
        ? LocalizedString.fromJson(rawTipo)
        : null;

    final rawObj = json['obxectivo'] ?? json['objetivo'];
    final LocalizedString? obxectivo = rawObj is Map<String, dynamic>
        ? LocalizedString.fromJson(rawObj)
        : null;

    final rawResp = json['respostaModelo'] ?? json['respuesta_modelo'];
    final LocalizedString? resposta = rawResp is Map<String, dynamic>
        ? LocalizedString.fromJson(rawResp)
        : null;

    final rawPista = json['pistaEducadora'] ?? json['pista_educadora'];
    final LocalizedString? pista = rawPista is Map<String, dynamic>
        ? LocalizedString.fromJson(rawPista)
        : null;

    return PreguntaGraduada(
      nivel: (json['nivel'] as num?)?.toInt() ?? 1,
      rangoIdade: json['rangoIdade']?.toString().trim() ??
          json['rango_idade']?.toString().trim() ??
          '0 a 3 anos',
      tipo: tipo,
      enunciado: LocalizedString.fromJson(
        json['enunciado'] as Map<String, dynamic>? ?? const {},
      ),
      obxectivo: obxectivo,
      respostaModelo: resposta,
      pistaEducadora: pista,
    );
  }

  Map<String, dynamic> toJson() => {
        'nivel': nivel,
        'rangoIdade': rangoIdade,
        if (tipo != null) 'tipo': tipo!.toJson(),
        'enunciado': enunciado.toJson(),
        if (obxectivo != null) 'obxectivo': obxectivo!.toJson(),
        if (respostaModelo != null) 'respostaModelo': respostaModelo!.toJson(),
        if (pistaEducadora != null) 'pistaEducadora': pistaEducadora!.toJson(),
      };

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is PreguntaGraduada &&
          runtimeType == other.runtimeType &&
          nivel == other.nivel &&
          rangoIdade == other.rangoIdade &&
          tipo == other.tipo &&
          enunciado == other.enunciado &&
          obxectivo == other.obxectivo &&
          respostaModelo == other.respostaModelo &&
          pistaEducadora == other.pistaEducadora;

  @override
  int get hashCode => Object.hash(
        nivel,
        rangoIdade,
        tipo,
        enunciado,
        obxectivo,
        respostaModelo,
        pistaEducadora,
      );

  @override
  String toString() => 'PreguntaGraduada(nivel: $nivel, $enunciado)';
}

/// Pedagogical story for Infant Education (0-6 years).
///
/// Corresponds to [HistoriaProgresiva] in `.studio_ref/src/data/banco200CuentosData.ts`
/// and `.studio_ref/src/types.ts`.
@immutable
class Cuento {
  final String id;
  final String
      cursoId; // 'curso_0_2', 'curso_2_3', 'curso_3_4', 'curso_4_5', 'curso_5_6'
  final int mesNumero; // 1..10
  /// La semana del mes (1..4) del cuento DE ESA SEMANA, el que lleva sus
  /// palabras inglesas. Nulo en los que no son de ninguna semana: antes el
  /// modelo les ponía la 1 y la biblioteca enseñaba tres cuentos con
  /// «Semana 1» de los que solo uno lo era.
  final int? semanaSugerida;
  final LocalizedString? cursoEtiqueta;
  final LocalizedString? mesNome;
  final LocalizedString? centroInteres;
  final LocalizedString titulo;
  final LocalizedString sinopse;

  /// Qué enseña, en una frase, para la persona adulta y antes de empezar.
  /// Solo la llevan los cuentos rehechos (O-20270101-2).
  final LocalizedString? ensina;

  /// Las misiones de martes a viernes. Vacía en los cuentos sin rehacer.
  final List<MisionDoConto> misions;

  /// Cada palabra inglesa del cuento y de sus misiones tal y como está en el
  /// curso TPR (significado, gesto y lámina). Hace falta porque algunas se
  /// aprendieron otra semana y la de hoy no las trae.
  final List<Map<String, dynamic>> dicionario;
  final int nivelLectura; // 1..5
  final String licenza;
  final String orixeOpenSource;
  final int tempoEsperaSegundos;
  final CuentoTprOral? tprOral;
  final List<CuentoPagina> paginas;
  final List<PreguntaGraduada> preguntasGraduadas;

  const Cuento({
    required this.id,
    required this.cursoId,
    required this.mesNumero,
    required this.semanaSugerida,
    this.cursoEtiqueta,
    this.mesNome,
    this.centroInteres,
    required this.titulo,
    required this.sinopse,
    this.ensina,
    this.misions = const [],
    this.dicionario = const [],
    this.nivelLectura = 1,
    this.licenza = 'Creative Commons CC BY 4.0',
    this.orixeOpenSource = 'Patrimonio Galego Infantil',
    this.tempoEsperaSegundos = 5,
    this.tprOral,
    required this.paginas,
    required this.preguntasGraduadas,
  });

  /// Lleva las palabras inglesas de una semana dentro del texto.
  bool get levaPalabras => paginas.any((p) => p.palabras.isNotEmpty);

  /// Es el cuento de una semana: tiene semana y lleva sus palabras.
  bool get eDaSemana => semanaSugerida != null && levaPalabras;

  /// El mes del calendario (9..12, 1..6) del mes del curso (1..10).
  int get mesCalendario => mesNumero <= 4 ? mesNumero + 8 : mesNumero - 4;

  factory Cuento.fromJson(Map<String, dynamic> json) {
    final rawPaginas = json['paginas'];
    final List<CuentoPagina> paginasList = [];
    if (rawPaginas is List) {
      for (final p in rawPaginas) {
        if (p is Map<String, dynamic>) {
          paginasList.add(CuentoPagina.fromJson(p));
        } else if (p is Map) {
          paginasList.add(CuentoPagina.fromJson(Map<String, dynamic>.from(p)));
        }
      }
    }

    final rawPreguntas = json['preguntasGraduadas'] ??
        json['preguntas_graduadas'] ??
        json['preguntas'];
    final List<PreguntaGraduada> preguntasList = [];
    if (rawPreguntas is List) {
      for (final p in rawPreguntas) {
        if (p is Map<String, dynamic>) {
          preguntasList.add(PreguntaGraduada.fromJson(p));
        } else if (p is Map) {
          preguntasList
              .add(PreguntaGraduada.fromJson(Map<String, dynamic>.from(p)));
        }
      }
    }

    final rawTpr = json['tprOral'] ?? json['tpr_oral'];
    final CuentoTprOral? tpr = rawTpr is Map<String, dynamic>
        ? CuentoTprOral.fromJson(rawTpr)
        : (rawTpr is Map
            ? CuentoTprOral.fromJson(Map<String, dynamic>.from(rawTpr))
            : null);

    final rawCursoEtiqueta = json['cursoEtiqueta'] ?? json['curso_etiqueta'];
    final LocalizedString? cursoEtiqueta =
        rawCursoEtiqueta is Map<String, dynamic>
            ? LocalizedString.fromJson(rawCursoEtiqueta)
            : null;

    final rawMesNome = json['mesNome'] ?? json['mes_nome'];
    final LocalizedString? mesNome = rawMesNome is Map<String, dynamic>
        ? LocalizedString.fromJson(rawMesNome)
        : null;

    final rawCentro = json['centroInteres'] ?? json['centro_interes'];
    final LocalizedString? centro = rawCentro is Map<String, dynamic>
        ? LocalizedString.fromJson(rawCentro)
        : null;

    return Cuento(
      id: json['id']?.toString().trim() ?? '',
      cursoId: json['cursoId']?.toString().trim() ??
          json['curso_id']?.toString().trim() ??
          'curso_0_2',
      mesNumero: (json['mesNumero'] as num?)?.toInt() ??
          (json['mes_numero'] as num?)?.toInt() ??
          1,
      semanaSugerida: (json['semanaSugerida'] as num?)?.toInt() ??
          (json['semana_sugerida'] as num?)?.toInt(),
      cursoEtiqueta: cursoEtiqueta,
      mesNome: mesNome,
      centroInteres: centro,
      titulo: LocalizedString.fromJson(
        json['titulo'] as Map<String, dynamic>? ?? const {},
      ),
      sinopse: LocalizedString.fromJson(
        json['sinopse'] as Map<String, dynamic>? ??
            json['descripcion'] as Map<String, dynamic>? ??
            const {},
      ),
      ensina: json['ensina'] is Map
          ? LocalizedString.fromJson(
              Map<String, dynamic>.from(json['ensina'] as Map))
          : null,
      misions: List.unmodifiable([
        for (final m in json['misions'] as List? ?? const [])
          MisionDoConto.fromJson(Map<String, dynamic>.from(m as Map)),
      ]),
      dicionario: List.unmodifiable([
        for (final p in json['dicionario'] as List? ?? const [])
          Map<String, dynamic>.from(p as Map),
      ]),
      nivelLectura: (json['nivelLectura'] as num?)?.toInt() ??
          (json['nivel_lectura'] as num?)?.toInt() ??
          1,
      licenza:
          json['licenza']?.toString().trim() ?? 'Creative Commons CC BY 4.0',
      orixeOpenSource: json['orixeOpenSource']?.toString().trim() ??
          json['orixe_open_source']?.toString().trim() ??
          'Patrimonio Galego Infantil',
      tempoEsperaSegundos: (json['tempoEsperaSegundos'] as num?)?.toInt() ??
          (json['tempo_espera_segundos'] as num?)?.toInt() ??
          5,
      tprOral: tpr,
      paginas: List.unmodifiable(paginasList),
      preguntasGraduadas: List.unmodifiable(preguntasList),
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'cursoId': cursoId,
        'mesNumero': mesNumero,
        if (semanaSugerida != null) 'semanaSugerida': semanaSugerida,
        if (cursoEtiqueta != null) 'cursoEtiqueta': cursoEtiqueta!.toJson(),
        if (mesNome != null) 'mesNome': mesNome!.toJson(),
        if (centroInteres != null) 'centroInteres': centroInteres!.toJson(),
        'titulo': titulo.toJson(),
        'sinopse': sinopse.toJson(),
        if (ensina != null) 'ensina': ensina!.toJson(),
        if (misions.isNotEmpty)
          'misions': [for (final m in misions) m.toJson()],
        if (dicionario.isNotEmpty) 'dicionario': dicionario,
        'nivelLectura': nivelLectura,
        'licenza': licenza,
        'orixeOpenSource': orixeOpenSource,
        'tempoEsperaSegundos': tempoEsperaSegundos,
        if (tprOral != null) 'tprOral': tprOral!.toJson(),
        'paginas': paginas.map((p) => p.toJson()).toList(),
        'preguntasGraduadas':
            preguntasGraduadas.map((p) => p.toJson()).toList(),
      };

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is Cuento &&
          runtimeType == other.runtimeType &&
          id == other.id &&
          cursoId == other.cursoId &&
          mesNumero == other.mesNumero &&
          semanaSugerida == other.semanaSugerida &&
          cursoEtiqueta == other.cursoEtiqueta &&
          mesNome == other.mesNome &&
          centroInteres == other.centroInteres &&
          titulo == other.titulo &&
          sinopse == other.sinopse &&
          ensina == other.ensina &&
          listEquals(misions, other.misions) &&
          '$dicionario' == '${other.dicionario}' &&
          nivelLectura == other.nivelLectura &&
          licenza == other.licenza &&
          orixeOpenSource == other.orixeOpenSource &&
          tempoEsperaSegundos == other.tempoEsperaSegundos &&
          tprOral == other.tprOral &&
          listEquals(paginas, other.paginas) &&
          listEquals(preguntasGraduadas, other.preguntasGraduadas);

  @override
  int get hashCode => Object.hash(
        id,
        cursoId,
        mesNumero,
        semanaSugerida,
        cursoEtiqueta,
        mesNome,
        centroInteres,
        titulo,
        sinopse,
        ensina,
        Object.hashAll(misions),
        nivelLectura,
        licenza,
        orixeOpenSource,
        tempoEsperaSegundos,
        tprOral,
        Object.hashAll(paginas),
        Object.hashAll(preguntasGraduadas),
      );

  @override
  String toString() => 'Cuento($id, curso: $cursoId, mes: $mesNumero, $titulo)';
}
