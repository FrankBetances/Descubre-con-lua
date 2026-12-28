import 'dart:convert';

import 'package:flutter/services.dart' show rootBundle;

import '../../core/localization/app_language.dart';
import '../../core/localization/localized_string.dart';
import 'phonetic_viseme_lexicon.dart';
import 'progresion_model.dart';
import 'word_item_model.dart';

/// Una palabra (o frase) inglesa del curso, con su significado y su gesto.
///
/// El inglés es CONTENIDO que la persona adulta escucha y dice, no una lengua
/// de interfaz: por eso [en] no se traduce, y [gl] y [es] son lo que la palabra
/// significa, no una etiqueta.
class TprWord {
  final String id;
  final String en;
  final String gl;
  final String es;

  /// Qué se hace con el cuerpo al decirla. En las dos lenguas: la docente lee
  /// el gesto en la lengua de la app mientras dice la palabra en inglés.
  final LocalizedString tprAction;

  /// `noun`, `verb`, `adjective`, `phrase` o `complex`.
  final String category;

  /// O-20261111-2: la lámina que dibuja ESTA palabra y su gesto.
  final String? lamina;

  /// O-20261126-5: si la palabra ya era nueva en una edad anterior, el curso
  /// del que vuelve (aquí es repaso, no nueva). Lo escribe tools/vocab_idade.py.
  final String? volve;

  /// O-20261215-1: metadatos STEAM e importancia pedagógica (escritos por
  /// `tools/reordenar_tpr_inplace.py` desde `tools/tpr_clasificacion.csv`).
  final String steamPillar;
  final String curriculumBlock;
  final String semanticField;
  final double importancia;

  /// `prioritaria`, `frecuente` o `complementaria`.
  final String nivel;

  /// Orden 1..N dentro del curso.
  final int curriculumOrder;

  final String? _phoneticEs;
  final String? _phoneticGl;
  final List<VisemeFrame>? _visemeSequence;

  const TprWord({
    required this.id,
    required this.en,
    required this.gl,
    required this.es,
    required this.tprAction,
    required this.category,
    this.lamina,
    this.volve,
    this.steamPillar = 'core_language',
    this.curriculumBlock = 'core_noun',
    this.semanticField = 'everyday_world',
    this.importancia = 0.0,
    this.nivel = 'complementaria',
    this.curriculumOrder = 0,
    String? phoneticEs,
    String? phoneticGl,
    List<VisemeFrame>? visemeSequence,
  })  : _phoneticEs = phoneticEs,
        _phoneticGl = phoneticGl,
        _visemeSequence = visemeSequence;

  /// La misma palabra con otro nivel de repetición (O-20261218-1: la familia
  /// elige cuáles se repiten hasta dominarlas).
  TprWord conNivel(String otro) => otro == nivel
      ? this
      : TprWord(
          id: id,
          en: en,
          gl: gl,
          es: es,
          tprAction: tprAction,
          category: category,
          lamina: lamina,
          volve: volve,
          steamPillar: steamPillar,
          curriculumBlock: curriculumBlock,
          semanticField: semanticField,
          importancia: importancia,
          nivel: otro,
          curriculumOrder: curriculumOrder,
          phoneticEs: _phoneticEs,
          phoneticGl: _phoneticGl,
          visemeSequence: _visemeSequence,
        );

  /// La misma palabra con el sentido que fija una escena (O-20261224-1).
  TprWord conSentido({
    required String gl,
    required String es,
    required String? lamina,
    required LocalizedString tprAction,
  }) =>
      TprWord(
        id: id,
        en: en,
        gl: gl,
        es: es,
        tprAction: tprAction,
        category: category,
        lamina: lamina,
        volve: volve,
        steamPillar: steamPillar,
        curriculumBlock: curriculumBlock,
        semanticField: semanticField,
        importancia: importancia,
        nivel: nivel,
        curriculumOrder: curriculumOrder,
        phoneticEs: _phoneticEs,
        phoneticGl: _phoneticGl,
        visemeSequence: _visemeSequence,
      );

  bool get esPrioritaria => nivel == 'prioritaria';
  bool get esFrecuente => nivel == 'frecuente';
  bool get esComplementaria => nivel == 'complementaria';

  factory TprWord.fromJson(Map<String, dynamic> json) {
    final accion = json['tprAction'];
    final rawVisemes = json['visemeSequence'];
    return TprWord(
      id: json['id'] as String,
      en: json['en'] as String,
      gl: json['gl'] as String,
      es: json['es'] as String,
      tprAction: accion is Map
          ? LocalizedString.fromJson(Map<String, dynamic>.from(accion))
          : const LocalizedString(gl: '', es: ''),
      category: json['category'] as String? ?? 'noun',
      lamina: json['lamina'] as String?,
      volve: json['volve'] as String?,
      steamPillar: json['steam_pillar'] as String? ?? 'core_language',
      curriculumBlock: json['curriculum_block'] as String? ?? 'core_noun',
      semanticField: json['semantic_field'] as String? ?? 'everyday_world',
      importancia: (json['importancia'] as num?)?.toDouble() ?? 0.0,
      nivel: json['nivel'] as String? ?? 'complementaria',
      curriculumOrder: (json['curriculum_order'] as num?)?.toInt() ?? 0,
      phoneticEs: json['phoneticEs'] as String?,
      phoneticGl: json['phoneticGl'] as String?,
      visemeSequence: rawVisemes is List
          ? List.unmodifiable([
              for (final v in rawVisemes)
                if (v is Map)
                  VisemeFrame.fromJson(Map<String, dynamic>.from(v)),
            ])
          : null,
    );
  }

  /// Lo que la palabra significa, en la lengua en que se lee la app.
  String significado(AppLanguage lang) => lang == AppLanguage.gl ? gl : es;

  WordItem toWordItem() => PhoneticVisemeLexicon.resolve(
        en,
        meaning: LocalizedString(gl: gl, es: es),
        laminaKey: lamina,
        tprGesture: tprAction,
      ).copyWith(
        id: id,
        phoneticEs: _phoneticEs,
        phoneticGl: _phoneticGl,
        visemeSequence: _visemeSequence,
      );

  String get phoneticEs => _phoneticEs ?? toWordItem().phoneticEs;

  String get phoneticGl => _phoneticGl ?? toWordItem().phoneticGl;

  String phoneticFor(AppLanguage lang) =>
      lang == AppLanguage.gl ? phoneticGl : phoneticEs;

  List<VisemeFrame> get visemeSequence =>
      _visemeSequence ?? toWordItem().visemeSequence;
}

/// Lo que toca un día: las palabras nuevas y las que se repasan.
class DailyTprPlan {
  /// 1 (lunes) a 5 (viernes).
  final int dia;

  /// `A`, `B`, `C` o `D`; vacío el viernes, que no trae palabras nuevas.
  final String bloque;
  final List<TprWord> newWords;
  final List<TprWord> reviewWords;

  /// Repasos diferidos de semanas anteriores en el aula (O-20261215-1, Paso 3.6):
  /// prioritarias en semanas +1, +2, +3, +5, +8; frecuentes en +1, +2, +4, +8.
  final List<TprWord> deferredReviewWords;

  const DailyTprPlan({
    required this.dia,
    required this.bloque,
    required this.newWords,
    required this.reviewWords,
    this.deferredReviewWords = const [],
  });

  int get totalLoad =>
      newWords.length + reviewWords.length + deferredReviewWords.length;

  List<TprWord> get allWords => [
        ...newWords,
        ...reviewWords,
        ...deferredReviewWords,
      ];

  /// El viernes: cero nuevas y el reto con las palabras de la semana.
  bool get eReto => newWords.isEmpty;

  DailyTprPlan withDeferredReviews(List<TprWord> deferred) => DailyTprPlan(
        dia: dia,
        bloque: bloque,
        newWords: newWords,
        reviewWords: reviewWords,
        deferredReviewWords: List.unmodifiable(deferred),
      );
}

/// El reparto de una semana de tamaño variable en cinco días (lunes a viernes),
/// más la programación de repasos diferidos a nivel de grupo en el aula.
class WeeklyTprScheduler {
  static const int palabrasPorDia = 5;
  static const int diasConPalabrasNovas = 4;
  static const int palabrasPorSemana = palabrasPorDia * diasConPalabrasNovas;
  static const List<String> bloques = ['A', 'B', 'C', 'D'];

  /// Semanas de retorno en el aula (sin guardar datos de ningún niño):
  /// prioritarias vuelven en +1, +2, +3, +5 y +8; frecuentes en +1, +2, +4 y +8.
  static const List<int> aulaOffsetsPrioritarias = [1, 2, 3, 5, 8];
  static const List<int> aulaOffsetsFrecuentes = [1, 2, 4, 8];

  /// Los cinco días, de lunes (índice 0) a viernes (índice 4).
  /// Admite semanas de tamaño variable (reparto equilibrado en bloques A, B, C, D).
  static List<DailyTprPlan> scheduleWeek(List<TprWord> weekWords) {
    if (weekWords.isEmpty) {
      return [
        for (var i = 0; i < diasConPalabrasNovas; i++)
          DailyTprPlan(
            dia: i + 1,
            bloque: bloques[i],
            newWords: const [],
            reviewWords: const [],
          ),
        const DailyTprPlan(
          dia: 5,
          bloque: '',
          newWords: [],
          reviewWords: [],
        ),
      ];
    }

    final total = weekWords.length;
    final plans = <DailyTprPlan>[];
    final accum = <TprWord>[];

    for (var i = 0; i < diasConPalabrasNovas; i++) {
      final start = (i * total) ~/ diasConPalabrasNovas;
      final end = ((i + 1) * total) ~/ diasConPalabrasNovas;
      final nuevas = List<TprWord>.unmodifiable(weekWords.sublist(start, end));
      plans.add(
        DailyTprPlan(
          dia: i + 1,
          bloque: bloques[i],
          newWords: nuevas,
          reviewWords: List<TprWord>.unmodifiable(accum),
        ),
      );
      accum.addAll(nuevas);
    }

    plans.add(
      DailyTprPlan(
        dia: 5,
        bloque: '',
        newWords: const [],
        reviewWords: List.unmodifiable(weekWords),
      ),
    );
    return plans;
  }

  /// Calcula los repasos diferidos a nivel de grupo en el aula para la semana
  /// [globalWeekIndex] (0..39) de [curso]:
  /// - `prioritaria`: semanas +1, +2, +3, +5 y +8.
  /// - `frecuente`: semanas +1, +2, +4 y +8.
  /// - `complementaria`: solo en su semana (no vuelve como repaso diferido).
  static List<TprWord> deferredReviewsForWeek(
    CursoTpr curso,
    int globalWeekIndex,
  ) {
    final allWeeks = <SemanaTpr>[
      for (final m in curso.meses) ...m.semanas,
    ];
    if (globalWeekIndex <= 0 || globalWeekIndex >= allWeeks.length) {
      return const [];
    }

    final seenIds = <String>{};
    final out = <TprWord>[];

    for (final offset in aulaOffsetsPrioritarias) {
      final srcIdx = globalWeekIndex - offset;
      if (srcIdx < 0) continue;
      for (final w in allWeeks[srcIdx].palabras) {
        if (w.esPrioritaria && seenIds.add(w.id)) {
          out.add(w);
        }
      }
    }

    for (final offset in aulaOffsetsFrecuentes) {
      final srcIdx = globalWeekIndex - offset;
      if (srcIdx < 0) continue;
      for (final w in allWeeks[srcIdx].palabras) {
        if (w.esFrecuente && seenIds.add(w.id)) {
          out.add(w);
        }
      }
    }

    return List.unmodifiable(out);
  }
}

/// Una semana del curso: su tema y sus palabras en orden curricular.
class SemanaTpr {
  final int semana;
  final LocalizedString tema;
  final List<TprWord> palabras;

  const SemanaTpr({
    required this.semana,
    required this.tema,
    required this.palabras,
  });

  factory SemanaTpr.fromJson(Map<String, dynamic> json) => SemanaTpr(
        semana: (json['semana'] as num).toInt(),
        tema: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['tema'] as Map)),
        palabras: List.unmodifiable([
          for (final p in json['palabras'] as List)
            TprWord.fromJson(Map<String, dynamic>.from(p as Map)),
        ]),
      );

  List<DailyTprPlan> get plan => WeeklyTprScheduler.scheduleWeek(palabras);

  /// El plan de un día, de 1 (lunes) a 5 (viernes).
  DailyTprPlan planDoDia(int dia) => plan[(dia.clamp(1, 5)) - 1];
}

/// Un mes del curso: cuatro semanas.
class MesTpr {
  /// 1 es septiembre: el orden del CURSO, no el del calendario.
  final int orden;

  /// 9 es septiembre, 6 es junio: el mes del calendario.
  final int mesCalendario;
  final List<SemanaTpr> semanas;

  const MesTpr({
    required this.orden,
    required this.mesCalendario,
    required this.semanas,
  });

  factory MesTpr.fromJson(Map<String, dynamic> json) => MesTpr(
        orden: (json['orden'] as num).toInt(),
        mesCalendario: (json['mesCalendario'] as num).toInt(),
        semanas: List.unmodifiable([
          for (final s in json['semanas'] as List)
            SemanaTpr.fromJson(Map<String, dynamic>.from(s as Map)),
        ]),
      );

  int get totalPalabras =>
      semanas.fold(0, (total, s) => total + s.palabras.length);

  SemanaTpr? semana(int numero) {
    for (final s in semanas) {
      if (s.semana == numero) return s;
    }
    return null;
  }
}

/// Lo que no cambia de semana a semana: qué se hace cada día.
class DiaDoModeloTpr {
  final int dia;
  final String bloque;
  final LocalizedString dinamica;
  final LocalizedString dinamicaFogar;

  const DiaDoModeloTpr({
    required this.dia,
    required this.bloque,
    required this.dinamica,
    required this.dinamicaFogar,
  });

  factory DiaDoModeloTpr.fromJson(Map<String, dynamic> json) => DiaDoModeloTpr(
        dia: (json['dia'] as num).toInt(),
        bloque: json['bloque'] as String? ?? '',
        dinamica: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['dinamica'] as Map)),
        dinamicaFogar: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['dinamicaFogar'] as Map)),
      );
}

/// El nombre y la descripción de una categoría gramatical.
class CategoriaTpr {
  final String clave;
  final LocalizedString nome;
  final LocalizedString descricion;

  const CategoriaTpr({
    required this.clave,
    required this.nome,
    required this.descricion,
  });

  factory CategoriaTpr.fromJson(Map<String, dynamic> json) => CategoriaTpr(
        clave: json['clave'] as String,
        nome: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['nome'] as Map)),
        descricion: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['descricion'] as Map)),
      );
}

/// Un curso del trayecto tal como lo declara el modelo: su id, su etiqueta de
/// edad y los diez ficheros de mes.
class CursoDoModeloTpr {
  final String id;
  final LocalizedString etiqueta;
  final List<String> meses;

  const CursoDoModeloTpr({
    required this.id,
    required this.etiqueta,
    required this.meses,
  });

  factory CursoDoModeloTpr.fromJson(Map<String, dynamic> json) =>
      CursoDoModeloTpr(
        id: json['id'] as String,
        etiqueta: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['etiqueta'] as Map)),
        meses: List.unmodifiable(
            (json['meses'] as List? ?? const []).map((e) => e.toString())),
      );
}

/// El modelo: el ritmo, los cinco días, las categorías y los cinco cursos.
class ModeloTpr {
  final int ritmoDiario;

  /// De 0-2 a 5-6 años, en orden.
  final List<CursoDoModeloTpr> cursos;
  final List<DiaDoModeloTpr> dias;
  final List<CategoriaTpr> categorias;

  /// De dónde sale la ORDEN de las categorías, y qué no sale de ahí.
  final LocalizedString fontes;

  const ModeloTpr({
    required this.ritmoDiario,
    required this.cursos,
    required this.dias,
    required this.categorias,
    required this.fontes,
  });

  factory ModeloTpr.fromJson(Map<String, dynamic> json) => ModeloTpr(
        ritmoDiario: (json['ritmoDiario'] as num?)?.toInt() ?? 5,
        cursos: List.unmodifiable([
          for (final c in json['cursos'] as List? ?? const [])
            CursoDoModeloTpr.fromJson(Map<String, dynamic>.from(c as Map)),
        ]),
        dias: List.unmodifiable([
          for (final d in json['dias'] as List? ?? const [])
            DiaDoModeloTpr.fromJson(Map<String, dynamic>.from(d as Map)),
        ]),
        categorias: List.unmodifiable([
          for (final c in json['categorias'] as List? ?? const [])
            CategoriaTpr.fromJson(Map<String, dynamic>.from(c as Map)),
        ]),
        fontes: LocalizedString.fromJson(
            Map<String, dynamic>.from(json['fontes'] as Map? ?? const {})),
      );

  DiaDoModeloTpr? dia(int numero) {
    for (final d in dias) {
      if (d.dia == numero) return d;
    }
    return null;
  }
}

/// El día del curso al que apunta una fecha: mes, semana (1-4) y día (1-5).
typedef DiaDoCursoTpr = ({int mesCalendario, int semana, int dia});

/// Una palabra del curso y el día en que es nueva. [orden] es el mes en el
/// orden del CURSO (septiembre es 1), [dia] va de 1 (lunes) a 4 (jueves).
typedef PalabraNoCurso = ({
  TprWord palabra,
  int orden,
  int mesCalendario,
  int semana,
  int dia,
});

/// El número de la tarjeta de repaso de una palabra: el mismo en cada
/// arranque y en cada aparato, porque sale del id de la palabra (FNV-1a de 32
/// bits, sin el bit de signo). Un contador cambiaría si alguien reordena el
/// JSON, y la tarjeta guardada acabaría apuntando a otra palabra.
int idDaTarxetaDeRepaso(String idDaPalabra) {
  var h = 0x811c9dc5;
  for (final c in utf8.encode(idDaPalabra)) {
    h ^= c;
    h = (h * 0x01000193) & 0xffffffff;
  }
  return h & 0x7fffffff;
}

/// El id que tenía una palabra de 3-4 años antes de M1.3, cuando ese curso
/// usaba la palabra pelada («hello») y no el esquema de los otros cuatro
/// («3_4.setembro.s1.hello»). Las tarjetas de repaso guardadas antes del
/// cambio llevan el número de ese id viejo: sin esto, la persona adulta
/// perdería su repaso de 3-4 al actualizar. Nulo si el id no es de 3-4.
String? idAntigoDaPalabra(String idDaPalabra) =>
    RegExp(r'^3_4\.[a-z]+\.s[1-4]\.(.+)$').firstMatch(idDaPalabra)?.group(1);

/// El inglés de UN curso: los diez meses de un grupo de edad.
///
/// Aquí no hay ni una palabra: si algo de esta clase se puede leer en
/// pantalla, viene del JSON. Y los totales —20 por semana, 80 por mes, 800
/// por curso, el reparto por categorías— se CUENTAN, no se escriben, para que
/// no puedan discrepar de lo que el curso trae.
class CursoTpr {
  static const String modeloAsset = 'assets/content/tpr/modelo.json';

  /// `curso_0_2` … `curso_5_6`.
  final String id;
  final LocalizedString etiqueta;
  final ModeloTpr modelo;

  /// De septiembre a junio.
  final List<MesTpr> meses;

  const CursoTpr({
    required this.id,
    required this.etiqueta,
    required this.modelo,
    required this.meses,
  });

  MesTpr? mes(int mesCalendario) {
    for (final m in meses) {
      if (m.mesCalendario == mesCalendario) return m;
    }
    return null;
  }

  SemanaTpr? semana(int mesCalendario, int semana) =>
      mes(mesCalendario)?.semana(semana);

  DailyTprPlan? planDoDia(int mesCalendario, int semana, int dia) {
    final mesObj = mes(mesCalendario);
    final semObj = mesObj?.semana(semana);
    if (mesObj == null || semObj == null) return null;
    final base = semObj.planDoDia(dia);
    final globalWeekIdx = (mesObj.orden - 1) * 4 + (semObj.semana - 1);
    final deferred = WeeklyTprScheduler.deferredReviewsForWeek(
      this,
      globalWeekIdx,
    );
    return deferred.isEmpty ? base : base.withDeferredReviews(deferred);
  }

  /// La semana [semana] del mes [orden] del CURSO (1 es septiembre), que es
  /// como numeran el mes los cuentos y el aula. El mismo mes que
  /// [semana], contado de otra manera.
  SemanaTpr? semanaPorOrden(int orden, int semana) {
    for (final m in meses) {
      if (m.orden == orden) return m.semana(semana);
    }
    return null;
  }

  int get totalPalabras => meses.fold(0, (t, m) => t + m.totalPalabras);

  /// Cuántas palabras hay de cada categoría, contadas en el contenido.
  Map<String, int> get porCategoria {
    final cuenta = <String, int>{};
    for (final m in meses) {
      for (final s in m.semanas) {
        for (final p in s.palabras) {
          cuenta[p.category] = (cuenta[p.category] ?? 0) + 1;
        }
      }
    }
    return cuenta;
  }

  /// Cada palabra del curso con el día en que es nueva, en el orden en que se
  /// dan: de septiembre a junio, semana a semana, de lunes a jueves.
  List<PalabraNoCurso> get palabrasEnOrde => [
        for (final m in meses)
          for (final s in m.semanas)
            for (var d = 1; d <= WeeklyTprScheduler.diasConPalabrasNovas; d++)
              for (final p in s.planDoDia(d).newWords)
                (
                  palabra: p,
                  orden: m.orden,
                  mesCalendario: m.mesCalendario,
                  semana: s.semana,
                  dia: d,
                ),
      ];

  /// Las palabras que ya salieron como nuevas hasta [hoxe], incluido: las que
  /// se pueden repasar ese día. Ninguna del futuro, porque repasar una palabra
  /// que la clase aún no ha visto no es repaso.
  List<PalabraNoCurso> introducidasAta(DiaDoCursoTpr hoxe) {
    final ordeHoxe = mes(hoxe.mesCalendario)?.orden;
    if (ordeHoxe == null) return const [];
    int chave(int orden, int semana, int dia) =>
        orden * 100 + semana * 10 + dia;
    final limite = chave(ordeHoxe, hoxe.semana, hoxe.dia);
    return [
      for (final p in palabrasEnOrde)
        if (chave(p.orden, p.semana, p.dia) <= limite) p,
    ];
  }

  /// Las palabras de los meses del calendario que se pidan (un trimestre).
  int palabrasEnMeses(Iterable<int> mesesCalendario) {
    final pedidos = mesesCalendario.toSet();
    return meses
        .where((m) => pedidos.contains(m.mesCalendario))
        .fold(0, (t, m) => t + m.totalPalabras);
  }

  /// El día que toca hoy, o `null` en julio y agosto, que no son del curso.
  ///
  /// La semana y el día salen de [ProgresionDoMes.hoxe], la MISMA regla que la
  /// asamblea del día: si cada tarjeta calculara el día a su manera, la
  /// palabra de «hoxe» y la asamblea de «hoxe» podrían no ser del mismo día.
  ///
  /// El mes y la semana son los de [ProgresionDoMes.semanaNatural]. Con
  /// [preparar], el fin de semana es ya la semana que empieza.
  static DiaDoCursoTpr? hoxe({DateTime? agora, bool preparar = false}) {
    final d = agora ?? DateTime.now();
    if (d.month == 7 || d.month == 8) return null;
    final s = ProgresionDoMes.semanaNatural(d, preparar: preparar);
    final dia = d.weekday > 5 ? 1 : d.weekday;
    return (mesCalendario: s.mes, semana: s.semana, dia: dia);
  }
}

/// El grupo del aula y el curso de inglés que le corresponde.
///
/// 1.º ciclo: 0-2 y 2-3. 2.º ciclo: 4.º es 3-4 años, 5.º es 4-5 y 6.º es 5-6.
/// Si cada pantalla hiciera su propia cuenta, la docente de 5.º podría ver en
/// el calendario las palabras de un curso y en la tarjeta de hoy las de otro.
///
/// La clave es la del grupo de la asamblea (`GrupoDaAsemblea.clave`).
const Map<String, String> cursoTprDoGrupo = {
  '1c_0_2': 'curso_0_2',
  '1c_2_3': 'curso_2_3',
  '2c_4_infantil': 'curso_3_4',
  '2c_5_infantil': 'curso_4_5',
  '2c_6_infantil': 'curso_5_6',
};

/// El trayecto entero: el modelo y los cinco cursos, de 0-2 a 5-6 años.
///
/// Sale de `assets/content/tpr/`. Cinco palabras nuevas al día en cada curso:
/// 800 por curso y 4.000 en el trayecto, sin repetir ninguna.
class ProgramaTpr {
  final ModeloTpr modelo;

  /// De 0-2 a 5-6 años, en el orden del modelo.
  final List<CursoTpr> cursos;

  const ProgramaTpr({required this.modelo, required this.cursos});

  static Future<ProgramaTpr> cargar({
    Future<String> Function(String path)? stringLoader,
  }) async {
    final ler = stringLoader ?? rootBundle.loadString;
    final modelo = ModeloTpr.fromJson(Map<String, dynamic>.from(
        jsonDecode(await ler(CursoTpr.modeloAsset)) as Map));
    final cursos = <CursoTpr>[];
    for (final c in modelo.cursos) {
      final meses = <MesTpr>[
        for (final ruta in c.meses)
          MesTpr.fromJson(
              Map<String, dynamic>.from(jsonDecode(await ler(ruta)) as Map)),
      ]..sort((a, b) => a.orden.compareTo(b.orden));
      cursos.add(CursoTpr(
        id: c.id,
        etiqueta: c.etiqueta,
        modelo: modelo,
        meses: List.unmodifiable(meses),
      ));
    }
    return ProgramaTpr(modelo: modelo, cursos: List.unmodifiable(cursos));
  }

  /// El curso con ese id, o `null` si el modelo no lo trae.
  CursoTpr? curso(String id) {
    for (final c in cursos) {
      if (c.id == id) return c;
    }
    return null;
  }

  int get totalPalabras => cursos.fold(0, (t, c) => t + c.totalPalabras);

  /// La palabra del banco con ese id (`3_4.maio.s4.whisper`), o `null`.
  /// Busca primero por el prefijo del id y, si la palabra se reubicó en otro
  /// curso conservando su id original (O-20261215-1), recorre el resto.
  TprWord? palabra(String id) {
    final punto = id.indexOf('.');
    if (punto > 0) {
      final preferido = curso('curso_${id.substring(0, punto)}');
      if (preferido != null) {
        for (final m in preferido.meses) {
          for (final s in m.semanas) {
            for (final p in s.palabras) {
              if (p.id == id) return p;
            }
          }
        }
      }
    }
    for (final c in cursos) {
      for (final m in c.meses) {
        for (final s in m.semanas) {
          for (final p in s.palabras) {
            if (p.id == id) return p;
          }
        }
      }
    }
    return null;
  }

  /// Cuántas palabras hay de cada categoría en todo el trayecto.
  Map<String, int> get porCategoria {
    final cuenta = <String, int>{};
    for (final c in cursos) {
      c.porCategoria.forEach((k, v) => cuenta[k] = (cuenta[k] ?? 0) + v);
    }
    return cuenta;
  }
}
