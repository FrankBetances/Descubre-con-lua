import 'package:flutter/foundation.dart';

import '../../core/localization/localized_string.dart';
import 'phonetic_viseme_lexicon.dart';
import 'word_item_model.dart';

/// Tipo de escena visual contrastada para pares de opuestos.
enum OppositeVisualKind {
  tallShortPlant,
  bigSmallBall,
  lightOnOff,
}

/// Par de opuestos vinculado (antónimo + ilustración contrastada + preguntas guía).
@immutable
class OppositePair {
  final String id;
  final WordItem first;
  final WordItem second;
  final OppositeVisualKind visualKind;
  final LocalizedString title;
  final LocalizedString adultGuide;
  final String questionFirstEn;
  final String questionSecondEn;

  const OppositePair({
    required this.id,
    required this.first,
    required this.second,
    required this.visualKind,
    required this.title,
    required this.adultGuide,
    required this.questionFirstEn,
    required this.questionSecondEn,
  });

  WordItem? oppositeOf(String wordId) {
    if (first.id == wordId) return second;
    if (second.id == wordId) return first;
    return null;
  }
}

/// Catálogo de pares de opuestos de la Fase 3 (`tall`/`short`, `big`/`small`, `on`/`off`).
class OppositePairsCatalog {
  OppositePairsCatalog._();

  static WordItem _w(String id) => PhoneticVisemeLexicon.findCurated(id)!;

  static final OppositePair tallShort = OppositePair(
    id: 'tall_short',
    first: _w('tall'),
    second: _w('short'),
    visualKind: OppositeVisualKind.tallShortPlant,
    title: const LocalizedString(gl: 'Alto e baixo', es: 'Alto y bajo'),
    adultGuide: const LocalizedString(
      gl: 'Amosa as dúas plantas á vez e sinala cada unha mentres preguntas en voz clara:',
      es: 'Muestra las dos plantas a la vez y señala cada una mientras preguntas en voz clara:',
    ),
    questionFirstEn: 'Which one is short?',
    questionSecondEn: 'Which one is tall?',
  );

  static final OppositePair bigSmall = OppositePair(
    id: 'big_small',
    first: _w('big'),
    second: _w('small'),
    visualKind: OppositeVisualKind.bigSmallBall,
    title: const LocalizedString(
      gl: 'Grande e pequeno',
      es: 'Grande y pequeño',
    ),
    adultGuide: const LocalizedString(
      gl: 'Compara os dous tamaños cos brazos abertos e coa man pechada:',
      es: 'Compara los dos tamaños con los brazos abiertos y con la mano cerrada:',
    ),
    questionFirstEn: 'Which one is small?',
    questionSecondEn: 'Which one is big?',
  );

  static final OppositePair onOff = OppositePair(
    id: 'on_off',
    first: _w('on'),
    second: _w('off'),
    visualKind: OppositeVisualKind.lightOnOff,
    title: const LocalizedString(
      gl: 'Aceso e apagado',
      es: 'Encendido y apagado',
    ),
    adultGuide: const LocalizedString(
      gl: 'Xoga co contraste da luz acesa e apagada antes de probar co interruptor real do cuarto:',
      es: 'Juega con el contraste de la luz encendida y apagada antes de probar con el interruptor real de la habitación:',
    ),
    questionFirstEn: 'Which one is on?',
    questionSecondEn: 'Which one is off?',
  );

  static List<OppositePair> get all => [tallShort, bigSmall, onOff];
}

enum TprMicrogameVisualKind { tiptoeTag, lightSwitch }

/// Tarjeta física de Micro-Juego TPR (`tpr_microgame`) sin pantallas para el niño.
@immutable
class TprMicrogame {
  final String id;
  final String type;
  final LocalizedString title;
  final LocalizedString subtitle;
  final List<LocalizedString> steps;
  final String spokenCueEn;
  final List<WordItem> targetWords;
  final TprMicrogameVisualKind visualKind;

  const TprMicrogame({
    required this.id,
    this.type = 'tpr_microgame',
    required this.title,
    required this.subtitle,
    required this.steps,
    required this.spokenCueEn,
    required this.targetWords,
    required this.visualKind,
  });
}

class TprMicrogamesCatalog {
  TprMicrogamesCatalog._();

  static WordItem _w(String id) => PhoneticVisemeLexicon.findCurated(id)!;

  static final TprMicrogame tiptoe = TprMicrogame(
    id: 'tpr_tiptoe',
    title: const LocalizedString(
      gl: 'Xogo de pillar de puntiñas (tiptoe)',
      es: 'Juego de pillar de puntillas (tiptoe)',
    ),
    subtitle: const LocalizedString(
      gl: 'Xogo físico sen pantalla · 5 minutos de movemento suave',
      es: 'Juego físico sin pantalla · 5 minutos de movimiento suave',
    ),
    steps: const [
      LocalizedString(
        gl: '1. Deixa o móbil á marxe despois de escoitar o modelo de voz.',
        es: '1. Deja el móvil aparte después de escuchar el modelo de voz.',
      ),
      LocalizedString(
        gl: '2. Quen pilla camiña de puntiñas sen facer ruído mentres repite: «tiptoe, tiptoe...».',
        es: '2. Quien pilla camina de puntillas sin hacer ruido mientras repite: «tiptoe, tiptoe...».',
      ),
      LocalizedString(
        gl: '3. Ao chegar preto, facede unha aperta suave e trocade quen camiña de puntiñas.',
        es: '3. Al llegar cerca, daos un abrazo suave y cambiad quién camina de puntillas.',
      ),
    ],
    spokenCueEn: 'tiptoe, tiptoe...',
    targetWords: List.unmodifiable([_w('tiptoe')]),
    visualKind: TprMicrogameVisualKind.tiptoeTag,
  );

  static final TprMicrogame lightOnOff = TprMicrogame(
    id: 'tpr_light_on_off',
    title: const LocalizedString(
      gl: 'Xogo de luz acesa e apagada (light on / light off)',
      es: 'Juego de luz encendida y apagada (light on / light off)',
    ),
    subtitle: const LocalizedString(
      gl: 'Xogo co interruptor real do cuarto',
      es: 'Juego con el interruptor real de la habitación',
    ),
    steps: const [
      LocalizedString(
        gl: '1. Achegádevos xuntos ao interruptor real da luz do cuarto.',
        es: '1. Acercaos juntos al interruptor real de la luz de la habitación.',
      ),
      LocalizedString(
        gl: '2. O neno ou a nena preme o interruptor e ti preguntas: «Is the light on or off?».',
        es: '2. El niño o la niña pulsa el interruptor y tú preguntas: «Is the light on or off?».',
      ),
      LocalizedString(
        gl: '3. Celebra con naturalidade devolvendo a resposta clara: «Light on!» ou «Light off!».',
        es: '3. Celebra con naturalidad devolviendo la respuesta clara: «Light on!» o «Light off!».',
      ),
    ],
    spokenCueEn: 'light on / light off',
    targetWords: List.unmodifiable([_w('light'), _w('on'), _w('off')]),
    visualKind: TprMicrogameVisualKind.lightSwitch,
  );

  static List<TprMicrogame> get all => [tiptoe, lightOnOff];
}
