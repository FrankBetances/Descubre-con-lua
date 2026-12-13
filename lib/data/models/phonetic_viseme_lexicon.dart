import '../../core/localization/localized_string.dart';
import 'word_item_model.dart';

/// Catálogo curado y motor heurístico local para transcripción figurada (ES/GL)
/// y secuencias articulatorias de visemas labiales (`MouthVisemeWidget`).
///
/// Funciona 100 % offline sin dependencias externas ni llamadas de red.
class PhoneticVisemeLexicon {
  PhoneticVisemeLexicon._();

  static const VisemeFrame _rest = VisemeFrame(
    state: VisemeState.neutralClosed,
    durationMs: 140,
  );

  static VisemeFrame _f(
    VisemeState state,
    int durationMs, [
    String phonemeHint = '',
  ]) =>
      VisemeFrame(
        state: state,
        durationMs: durationMs,
        phonemeHint: phonemeHint,
      );

  /// Entradas curadas manualmente con pronunciación ES/GL exacta y audio local
  /// verificado en `assets/voice/`.
  static final Map<String, WordItem> _curated = {
    'tiptoe': WordItem(
      id: 'tiptoe',
      word: 'tiptoe',
      voiceText: 'Tiptoe',
      meaning: const LocalizedString(
        gl: 'Camiñar de puntiñas',
        es: 'Caminar de puntillas',
      ),
      phoneticEs: 'típ-tou',
      phoneticGl: 'típ-tou',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.spreadSmile, 240, '/tɪ/'),
        _f(VisemeState.bilabialPress, 160, '/p/'),
        _f(VisemeState.roundedTight, 340, '/təʊ/'),
        _rest,
      ]),
      semanticTopic: 'tpr_movement',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_tiptoe',
      tprGesture: const LocalizedString(
        gl: 'Camiñar de puntiñas sen facer ruído mentres dis «tiptoe, tiptoe...».',
        es: 'Caminar de puntillas sin hacer ruido mientras dices «tiptoe, tiptoe...».',
      ),
    ),
    // --------------------------------------------------------- tableware (mealtime)
    'cup': WordItem(
      id: 'cup',
      word: 'cup',
      voiceText: 'cup',
      meaning: const LocalizedString(gl: 'Vaso / Cunca', es: 'Vaso / Taza'),
      phoneticEs: 'kap',
      phoneticGl: 'kap',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.openWide, 240, '/kʌ/'),
        _f(VisemeState.bilabialPress, 170, '/p/'),
        _rest,
      ]),
      semanticTopic: 'tableware',
      dailyRoutine: DailyRoutine.mealtime,
      laminaKey: 'pal_cup',
      tprGesture: const LocalizedString(
        gl: 'Facer que bebes dun vaso coas dúas mans.',
        es: 'Hacer que bebes de un vaso con las dos manos.',
      ),
    ),
    'jug': WordItem(
      id: 'jug',
      word: 'jug',
      voiceText: 'Jug',
      meaning: const LocalizedString(gl: 'Xerra', es: 'Jarra'),
      phoneticEs: 'yag',
      phoneticGl: 'xag',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.spreadSmile, 170, '/dʒ/'),
        _f(VisemeState.openWide, 260, '/ʌɡ/'),
        _rest,
      ]),
      semanticTopic: 'tableware',
      dailyRoutine: DailyRoutine.mealtime,
      laminaKey: 'pal_jug',
      tprGesture: const LocalizedString(
        gl: 'Inclinar a xerra coma se botases auga nun vaso.',
        es: 'Inclinar la jarra como si echaras agua en un vaso.',
      ),
    ),
    'spoon': WordItem(
      id: 'spoon',
      word: 'spoon',
      voiceText: 'spoon',
      meaning: const LocalizedString(gl: 'Culler', es: 'Cuchara'),
      phoneticEs: 'spún',
      phoneticGl: 'spún',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.spreadSmile, 150, '/s/'),
        _f(VisemeState.bilabialPress, 160, '/p/'),
        _f(VisemeState.roundedTight, 320, '/uːn/'),
        _rest,
      ]),
      semanticTopic: 'tableware',
      dailyRoutine: DailyRoutine.mealtime,
      laminaKey: 'pal_spoon',
      tprGesture: const LocalizedString(
        gl: 'Coller sopa imaxinaria coa culler e levala á boca.',
        es: 'Coger sopa imaginaria con la cuchara y llevarla a la boca.',
      ),
    ),
    'fork': WordItem(
      id: 'fork',
      word: 'fork',
      voiceText: 'fork',
      meaning: const LocalizedString(gl: 'Garfo', es: 'Tenedor'),
      phoneticEs: 'fork',
      phoneticGl: 'fork',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.labiodentalDental, 190, '/f/'),
        _f(VisemeState.roundedOpen, 290, '/ɔːk/'),
        _rest,
      ]),
      semanticTopic: 'tableware',
      dailyRoutine: DailyRoutine.mealtime,
      laminaKey: 'pal_fork',
      tprGesture: const LocalizedString(
        gl: 'Pinchar un anaco de froita co garfo.',
        es: 'Pinchar un trozo de fruta con el tenedor.',
      ),
    ),
    'knife': WordItem(
      id: 'knife',
      word: 'knife',
      voiceText: 'knife',
      meaning: const LocalizedString(gl: 'Coitelo', es: 'Cuchillo'),
      phoneticEs: 'náif',
      phoneticGl: 'náif',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.openWide, 220, '/na/'),
        _f(VisemeState.spreadSmile, 180, '/ɪ/'),
        _f(VisemeState.labiodentalDental, 220, '/f/'),
        _rest,
      ]),
      semanticTopic: 'tableware',
      dailyRoutine: DailyRoutine.mealtime,
      laminaKey: 'pal_knife',
      tprGesture: const LocalizedString(
        gl: 'Facer que untas ou cortas pan amodo na táboa.',
        es: 'Hacer que untas o cortas pan despacio en la tabla.',
      ),
    ),
    // --------------------------------------------------------- opposites
    'tall': WordItem(
      id: 'tall',
      word: 'tall',
      voiceText: 'tall',
      meaning: const LocalizedString(gl: 'Alto / Alta', es: 'Alto / Alta'),
      phoneticEs: 'tol',
      phoneticGl: 'tol',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedOpen, 320, '/tɔːl/'),
        _rest,
      ]),
      semanticTopic: 'opposites',
      dailyRoutine: DailyRoutine.homeEnvironment,
      laminaKey: 'pal_tall',
      oppositeWordId: 'short',
      tprGesture: const LocalizedString(
        gl: 'Estirar os brazos ben arriba facéndose moi alto.',
        es: 'Estirar los brazos bien arriba haciéndose muy alto.',
      ),
    ),
    'short': WordItem(
      id: 'short',
      word: 'short',
      voiceText: 'short',
      meaning: const LocalizedString(gl: 'Baixo / Baixa', es: 'Bajo / Baja'),
      phoneticEs: 'short',
      phoneticGl: 'xort',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedTight, 170, '/ʃ/'),
        _f(VisemeState.roundedOpen, 280, '/ɔːt/'),
        _rest,
      ]),
      semanticTopic: 'opposites',
      dailyRoutine: DailyRoutine.homeEnvironment,
      laminaKey: 'pal_short',
      oppositeWordId: 'tall',
      tprGesture: const LocalizedString(
        gl: 'Agacharse un pouquiño preto do chan.',
        es: 'Agacharse un poquito cerca del suelo.',
      ),
    ),
    'big': WordItem(
      id: 'big',
      word: 'big',
      voiceText: 'big',
      meaning: const LocalizedString(gl: 'Grande', es: 'Grande'),
      phoneticEs: 'big',
      phoneticGl: 'big',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.bilabialPress, 160, '/b/'),
        _f(VisemeState.spreadSmile, 260, '/ɪɡ/'),
        _rest,
      ]),
      semanticTopic: 'opposites',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_big',
      oppositeWordId: 'small',
      tprGesture: const LocalizedString(
        gl: 'Abrir os brazos nun círculo enorme.',
        es: 'Abrir los brazos en un círculo enorme.',
      ),
    ),
    'small': WordItem(
      id: 'small',
      word: 'small',
      voiceText: 'small',
      meaning: const LocalizedString(
        gl: 'Pequeno / Pequena',
        es: 'Pequeño / Pequeña',
      ),
      phoneticEs: 'smol',
      phoneticGl: 'smol',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.spreadSmile, 150, '/s/'),
        _f(VisemeState.bilabialPress, 160, '/m/'),
        _f(VisemeState.roundedOpen, 290, '/ɔːl/'),
        _rest,
      ]),
      semanticTopic: 'opposites',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_small',
      oppositeWordId: 'big',
      tprGesture: const LocalizedString(
        gl: 'Xuntar os dedos deixando un espazo pequechiño.',
        es: 'Juntar los dedos dejando un espacio pequeñito.',
      ),
    ),
    'on': WordItem(
      id: 'on',
      word: 'on',
      voiceText: 'on',
      meaning: const LocalizedString(gl: 'Aceso', es: 'Encendido'),
      phoneticEs: 'on',
      phoneticGl: 'on',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedOpen, 290, '/ɒn/'),
        _rest,
      ]),
      semanticTopic: 'opposites',
      dailyRoutine: DailyRoutine.homeEnvironment,
      laminaKey: 'pal_lights_on',
      oppositeWordId: 'off',
      tprGesture: const LocalizedString(
        gl: 'Premer o interruptor para acender a luz.',
        es: 'Pulsar el interruptor para encender la luz.',
      ),
    ),
    'off': WordItem(
      id: 'off',
      word: 'off',
      voiceText: 'off',
      meaning: const LocalizedString(gl: 'Apagado', es: 'Apagado'),
      phoneticEs: 'of',
      phoneticGl: 'of',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedOpen, 220, '/ɒ/'),
        _f(VisemeState.labiodentalDental, 220, '/f/'),
        _rest,
      ]),
      semanticTopic: 'opposites',
      dailyRoutine: DailyRoutine.homeEnvironment,
      laminaKey: 'pal_lights_off',
      oppositeWordId: 'on',
      tprGesture: const LocalizedString(
        gl: 'Premer o interruptor para apagar a luz.',
        es: 'Pulsar el interruptor para apagar la luz.',
      ),
    ),
    // --------------------------------------------------------- isolated colors (2-3)
    'red': WordItem(
      id: 'red',
      word: 'red',
      voiceText: 'red',
      meaning: const LocalizedString(gl: 'Vermello', es: 'Rojo'),
      phoneticEs: 'red',
      phoneticGl: 'red',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedTight, 160, '/r/'),
        _f(VisemeState.openWide, 240, '/ed/'),
        _rest,
      ]),
      semanticTopic: 'colors',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_red',
      colorKey: 'red',
    ),
    'blue': WordItem(
      id: 'blue',
      word: 'blue',
      voiceText: 'blue',
      meaning: const LocalizedString(gl: 'Azul', es: 'Azul'),
      phoneticEs: 'blú',
      phoneticGl: 'blú',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.bilabialPress, 160, '/b/'),
        _f(VisemeState.roundedTight, 300, '/luː/'),
        _rest,
      ]),
      semanticTopic: 'colors',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_blue',
      colorKey: 'blue',
    ),
    'yellow': WordItem(
      id: 'yellow',
      word: 'yellow',
      voiceText: 'yellow',
      meaning: const LocalizedString(gl: 'Amarelo', es: 'Amarillo'),
      phoneticEs: 'yé-lou',
      phoneticGl: 'ié-lou',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.spreadSmile, 170, '/j/'),
        _f(VisemeState.openWide, 210, '/el/'),
        _f(VisemeState.roundedTight, 270, '/əʊ/'),
        _rest,
      ]),
      semanticTopic: 'colors',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_yellow',
      colorKey: 'yellow',
    ),
    'green': WordItem(
      id: 'green',
      word: 'green',
      voiceText: 'green',
      meaning: const LocalizedString(gl: 'Verde', es: 'Verde'),
      phoneticEs: 'grín',
      phoneticGl: 'grín',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedTight, 160, '/ɡr/'),
        _f(VisemeState.spreadSmile, 300, '/iːn/'),
        _rest,
      ]),
      semanticTopic: 'colors',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_green',
      colorKey: 'green',
    ),
    'black': WordItem(
      id: 'black',
      word: 'black',
      voiceText: 'black',
      meaning: const LocalizedString(gl: 'Negro', es: 'Negro'),
      phoneticEs: 'blak',
      phoneticGl: 'blak',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.bilabialPress, 160, '/b/'),
        _f(VisemeState.openWide, 270, '/læk/'),
        _rest,
      ]),
      semanticTopic: 'colors',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_black',
      colorKey: 'black',
    ),
    'orange': WordItem(
      id: 'orange',
      word: 'orange',
      voiceText: 'orange',
      meaning: const LocalizedString(gl: 'Laranxa', es: 'Naranja'),
      phoneticEs: 'ó-rench',
      phoneticGl: 'ó-renx',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedOpen, 230, '/ɒ/'),
        _f(VisemeState.spreadSmile, 260, '/rɪndʒ/'),
        _rest,
      ]),
      semanticTopic: 'colors',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_orange',
      colorKey: 'orange',
    ),
    // --------------------------------------------------------- simple nouns
    'balloon': WordItem(
      id: 'balloon',
      word: 'balloon',
      voiceText: 'balloon',
      meaning: const LocalizedString(gl: 'Globo', es: 'Globo'),
      phoneticEs: 'ba-lún',
      phoneticGl: 'ba-lún',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.bilabialPress, 160, '/b/'),
        _f(VisemeState.openWide, 180, '/ə/'),
        _f(VisemeState.roundedTight, 300, '/luːn/'),
        _rest,
      ]),
      semanticTopic: 'toys_clothes',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_balloon',
      nounKey: 'balloon',
    ),
    'hat': WordItem(
      id: 'hat',
      word: 'hat',
      voiceText: 'hat',
      meaning: const LocalizedString(
          gl: 'Gorro / Sombreiro', es: 'Gorro / Sombrero'),
      phoneticEs: 'jat',
      phoneticGl: 'hat',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.openWide, 290, '/hæt/'),
        _rest,
      ]),
      semanticTopic: 'toys_clothes',
      dailyRoutine: DailyRoutine.playtime,
      laminaKey: 'pal_hat',
      nounKey: 'hat',
    ),
    'light': WordItem(
      id: 'light',
      word: 'light',
      voiceText: 'light',
      meaning: const LocalizedString(gl: 'Luz', es: 'Luz'),
      phoneticEs: 'láit',
      phoneticGl: 'láit',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.openWide, 210, '/la/'),
        _f(VisemeState.spreadSmile, 200, '/ɪt/'),
        _rest,
      ]),
      semanticTopic: 'home_objects',
      dailyRoutine: DailyRoutine.homeEnvironment,
      laminaKey: 'pal_light',
      nounKey: 'light',
    ),
    // --------------------------------------------------------- color + noun phrases (3-4+)
    'red_balloon': WordItem(
      id: 'red_balloon',
      word: 'red balloon',
      voiceText: 'red',
      meaning: const LocalizedString(gl: 'Globo vermello', es: 'Globo rojo'),
      phoneticEs: 'red ba-lún',
      phoneticGl: 'red ba-lún',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedTight, 150, '/r/'),
        _f(VisemeState.openWide, 190, '/ed/'),
        _f(VisemeState.bilabialPress, 150, '/b/'),
        _f(VisemeState.roundedTight, 280, '/luːn/'),
        _rest,
      ]),
      semanticTopic: 'color_noun',
      dailyRoutine: DailyRoutine.playtime,
      colorKey: 'red',
      nounKey: 'balloon',
    ),
    'blue_balloon': WordItem(
      id: 'blue_balloon',
      word: 'blue balloon',
      voiceText: 'blue',
      meaning: const LocalizedString(gl: 'Globo azul', es: 'Globo azul'),
      phoneticEs: 'blú ba-lún',
      phoneticGl: 'blú ba-lún',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.bilabialPress, 150, '/b/'),
        _f(VisemeState.roundedTight, 240, '/luː/'),
        _f(VisemeState.bilabialPress, 150, '/b/'),
        _f(VisemeState.roundedTight, 280, '/luːn/'),
        _rest,
      ]),
      semanticTopic: 'color_noun',
      dailyRoutine: DailyRoutine.playtime,
      colorKey: 'blue',
      nounKey: 'balloon',
    ),
    'red_hat': WordItem(
      id: 'red_hat',
      word: 'red hat',
      voiceText: 'red',
      meaning: const LocalizedString(gl: 'Gorro vermello', es: 'Gorro rojo'),
      phoneticEs: 'red jat',
      phoneticGl: 'red hat',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedTight, 150, '/r/'),
        _f(VisemeState.openWide, 200, '/ed/'),
        _f(VisemeState.openWide, 230, '/hæt/'),
        _rest,
      ]),
      semanticTopic: 'color_noun',
      dailyRoutine: DailyRoutine.playtime,
      colorKey: 'red',
      nounKey: 'hat',
    ),
    'black_hat': WordItem(
      id: 'black_hat',
      word: 'black hat',
      voiceText: 'black',
      meaning: const LocalizedString(gl: 'Gorro negro', es: 'Gorro negro'),
      phoneticEs: 'blak jat',
      phoneticGl: 'blak hat',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.bilabialPress, 150, '/b/'),
        _f(VisemeState.openWide, 220, '/læk/'),
        _f(VisemeState.openWide, 220, '/hæt/'),
        _rest,
      ]),
      semanticTopic: 'color_noun',
      dailyRoutine: DailyRoutine.playtime,
      colorKey: 'black',
      nounKey: 'hat',
    ),
    'yellow_balloon': WordItem(
      id: 'yellow_balloon',
      word: 'yellow balloon',
      voiceText: 'yellow',
      meaning: const LocalizedString(gl: 'Globo amarelo', es: 'Globo amarillo'),
      phoneticEs: 'yé-lou ba-lún',
      phoneticGl: 'ié-lou ba-lún',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.spreadSmile, 150, '/j/'),
        _f(VisemeState.roundedTight, 220, '/əʊ/'),
        _f(VisemeState.bilabialPress, 150, '/b/'),
        _f(VisemeState.roundedTight, 260, '/luːn/'),
        _rest,
      ]),
      semanticTopic: 'color_noun',
      dailyRoutine: DailyRoutine.playtime,
      colorKey: 'yellow',
      nounKey: 'balloon',
    ),
    'green_hat': WordItem(
      id: 'green_hat',
      word: 'green hat',
      voiceText: 'green',
      meaning: const LocalizedString(gl: 'Gorro verde', es: 'Gorro verde'),
      phoneticEs: 'grín jat',
      phoneticGl: 'grín hat',
      visemeSequence: List.unmodifiable([
        _f(VisemeState.roundedTight, 150, '/ɡr/'),
        _f(VisemeState.spreadSmile, 240, '/iːn/'),
        _f(VisemeState.openWide, 220, '/hæt/'),
        _rest,
      ]),
      semanticTopic: 'color_noun',
      dailyRoutine: DailyRoutine.playtime,
      colorKey: 'green',
      nounKey: 'hat',
    ),
  };

  /// Busca una palabra curada por identificador o lema inglés.
  static WordItem? findCurated(String keyOrWord) {
    final norm = _normalizeKey(keyOrWord);
    if (_curated.containsKey(norm)) return _curated[norm];
    final underscore = norm.replaceAll(' ', '_');
    return _curated[underscore];
  }

  /// Devuelve el [WordItem] enriquecido para cualquier palabra o frase inglesa
  /// del curso (curado si existe, o derivado por reglas ES/GL offline).
  static WordItem resolve(
    String englishWord, {
    LocalizedString? meaning,
    String? laminaKey,
    LocalizedString? tprGesture,
    String semanticTopic = 'general',
    DailyRoutine dailyRoutine = DailyRoutine.playtime,
  }) {
    final curated = findCurated(englishWord);
    if (curated != null) {
      return curated.copyWith(
        meaning: meaning ?? curated.meaning,
        laminaKey: laminaKey ?? curated.laminaKey,
        tprGesture: tprGesture ?? curated.tprGesture,
      );
    }

    final clean = englishWord.trim();
    final key = _normalizeKey(clean).replaceAll(' ', '_');
    return WordItem(
      id: key.isEmpty ? 'word' : key,
      word: clean,
      voiceText: clean,
      meaning: meaning ?? const LocalizedString(gl: '', es: ''),
      phoneticEs: approximatePhonetic(clean, galego: false),
      phoneticGl: approximatePhonetic(clean, galego: true),
      visemeSequence: deriveVisemeSequence(clean),
      semanticTopic: semanticTopic,
      dailyRoutine: dailyRoutine,
      laminaKey: laminaKey,
      tprGesture: tprGesture,
    );
  }

  /// Genera pronunciación figurada legible adaptada a español (`galego: false`)
  /// o gallego (`galego: true`).
  static String approximatePhonetic(String english, {required bool galego}) {
    final tokens = english
        .trim()
        .toLowerCase()
        .split(RegExp(r'[\s\-]+'))
        .where((t) => t.isNotEmpty)
        .toList();
    if (tokens.isEmpty) return '';

    final mapped = <String>[];
    for (final rawToken in tokens) {
      final alpha = rawToken.replaceAll(RegExp(r"[^a-z']"), '');
      if (alpha.isEmpty) continue;
      final curated = findCurated(alpha);
      if (curated != null) {
        mapped.add(galego ? curated.phoneticGl : curated.phoneticEs);
        continue;
      }
      mapped.add(_approxWord(alpha, galego: galego));
    }
    return mapped.join(' ');
  }

  static String _approxWord(String w, {required bool galego}) {
    var s = w.toLowerCase();
    s = s.replaceAll('tion', 'shon');
    s = s.replaceAll('oo', 'ú');
    s = s.replaceAll('ee', 'í');
    s = s.replaceAll('ea', 'í');
    s = s.replaceAll('sh', galego ? 'x' : 'sh');
    s = s.replaceAll('ch', 'ch');
    s = s.replaceAll('ph', 'f');
    s = s.replaceAll('qu', 'ku');
    if (s.startsWith('kn')) {
      s = s.substring(1);
    }
    if (s.startsWith('h')) {
      s = '${galego ? 'h' : 'j'}${s.substring(1)}';
    }
    if (s.startsWith('j')) {
      s = '${galego ? 'x' : 'y'}${s.substring(1)}';
    }
    s = s.replaceAll('j', galego ? 'x' : 'y');
    s = s.replaceAll('w', 'u');
    if (s.endsWith('e') && s.length > 2) {
      s = s.substring(0, s.length - 1);
    }
    return s;
  }

  /// Deriva una secuencia coherente de visemas labiales a partir del texto inglés.
  static List<VisemeFrame> deriveVisemeSequence(String english) {
    final lower = english.toLowerCase().replaceAll(RegExp(r'[^a-z\s]'), '');
    if (lower.trim().isEmpty) {
      return const [_rest];
    }

    final frames = <VisemeFrame>[];
    var i = 0;
    while (i < lower.length) {
      final ch = lower[i];
      if (ch == ' ') {
        i++;
        continue;
      }
      final two = i + 1 < lower.length ? lower.substring(i, i + 2) : '';
      VisemeFrame? next;
      if (two == 'oo' || two == 'ow' || two == 'ou') {
        next = _f(VisemeState.roundedTight, 250, '/$two/');
        i += 2;
      } else if (two == 'ee' || two == 'ea') {
        next = _f(VisemeState.spreadSmile, 240, '/$two/');
        i += 2;
      } else if (two == 'th') {
        next = _f(VisemeState.labiodentalDental, 180, '/θ/');
        i += 2;
      } else if (two == 'sh' || two == 'ch') {
        next = _f(VisemeState.roundedTight, 170, '/$two/');
        i += 2;
      } else if (two == 'ph') {
        next = _f(VisemeState.labiodentalDental, 170, '/f/');
        i += 2;
      } else {
        i++;
        switch (ch) {
          case 'p':
          case 'b':
          case 'm':
            next = _f(VisemeState.bilabialPress, 160, '/$ch/');
          case 'f':
          case 'v':
            next = _f(VisemeState.labiodentalDental, 170, '/$ch/');
          case 'u':
          case 'w':
            next = _f(VisemeState.roundedTight, 210, '/$ch/');
          case 'o':
            next = _f(VisemeState.roundedOpen, 220, '/$ch/');
          case 'i':
          case 'e':
          case 'y':
            next = _f(VisemeState.spreadSmile, 200, '/$ch/');
          case 'a':
            next = _f(VisemeState.openWide, 220, '/$ch/');
          default:
            next = null;
        }
      }
      if (next != null && (frames.isEmpty || frames.last.state != next.state)) {
        frames.add(next);
      }
      if (frames.length >= 6) break;
    }

    if (frames.isEmpty) {
      frames.add(_f(VisemeState.openWide, 240, '/a/'));
    }
    frames.add(_rest);
    return List.unmodifiable(frames);
  }

  static String _normalizeKey(String input) => input
      .trim()
      .toLowerCase()
      .replaceAll(RegExp(r'[.,!?¡¿«»"“”]'), '')
      .replaceAll(RegExp(r'\s+'), ' ');
}
