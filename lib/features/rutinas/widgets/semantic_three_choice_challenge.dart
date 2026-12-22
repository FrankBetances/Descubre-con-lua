import 'dart:async';

import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/curriculum/progression_engine.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/color_noun_vector_graphic.dart';
import '../../../core/widgets/mouth_viseme_widget.dart';
import '../../../core/widgets/word_phonetic_card.dart';
import '../../../data/models/semantic_topic_model.dart';
import '../../../data/models/word_item_model.dart';

/// Reto visual de 3 opcións do MESMO campo semántico ([SemanticTopic]) para
/// estimular a evocación verbal activa antes de que a persoa adulta marque.
///
/// Exemplo: *«What is it? Is it a spoon, a fork, or a knife?»*
class SemanticThreeChoiceChallenge extends StatefulWidget {
  final SemanticTopic topic;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final List<CombinatorialChallenge>? combinatorialChallenges;
  final VoidCallback? onCompleted;

  const SemanticThreeChoiceChallenge({
    super.key,
    required this.topic,
    required this.language,
    this.audioService,
    this.combinatorialChallenges,
    this.onCompleted,
  });

  @override
  State<SemanticThreeChoiceChallenge> createState() =>
      _SemanticThreeChoiceChallengeState();
}

class _SemanticThreeChoiceChallengeState
    extends State<SemanticThreeChoiceChallenge> {
  int _index = 0;
  String? _selectedWordId;
  bool _isPlaying = false;
  double _activeSpeed = 1.0;
  int _playToken = 0;
  Timer? _visemeTimer;

  List<CombinatorialChallenge>? get _comboList =>
      (widget.combinatorialChallenges != null &&
              widget.combinatorialChallenges!.isNotEmpty)
          ? widget.combinatorialChallenges
          : null;

  int get _totalCount => _comboList?.length ?? widget.topic.words.length;

  WordItem get _currentTarget {
    final combos = _comboList;
    if (combos != null) {
      return combos[_index % combos.length].target;
    }
    return widget.topic.words[_index % widget.topic.words.length];
  }

  List<WordItem> get _currentOptions {
    final combos = _comboList;
    if (combos != null) {
      return combos[_index % combos.length].options;
    }
    final target = _currentTarget;
    // Priorizar el orden canónico spoon, fork, knife cuando el objetivo es spoon.
    if (widget.topic.id == 'tableware' && target.id == 'spoon') {
      final byId = {for (final w in widget.topic.words) w.id: w};
      final spoon = byId['spoon'];
      final fork = byId['fork'];
      final knife = byId['knife'];
      if (spoon != null && fork != null && knife != null) {
        return [spoon, fork, knife];
      }
    }
    return widget.topic.buildThreeChoicesFor(target, seed: _index);
  }

  String _currentPrompt(List<WordItem> options) {
    final combos = _comboList;
    if (combos != null) {
      return combos[_index % combos.length].promptEn;
    }
    return SemanticTopic.buildThreeChoicePrompt(options);
  }

  Future<void> _playPrompt({required double speed}) async {
    _visemeTimer?.cancel();
    final target = _currentTarget;
    final bundle = DefaultAssetBundle.of(context);
    final svc = widget.audioService;
    if (svc != null) {
      if (svc.isPlaying) {
        await svc.stop();
      }
      final promptAsset = voiceAssetPath(
        VoiceStyle.tutor,
        'What is it?',
        AppLanguage.en,
      );
      try {
        await svc.playAsset(promptAsset, speed: speed);
      } catch (_) {
        await playWordItemAudio(
          audioService: svc,
          wordItem: target,
          speed: speed,
          bundle: bundle,
        );
      }
    }
    if (!mounted) return;
    setState(() {
      _activeSpeed = speed;
      _isPlaying = true;
      _playToken++;
    });
    final ms = target.totalVisemeDurationMs(speed: speed).clamp(500, 4500);
    _visemeTimer = Timer(Duration(milliseconds: ms), () {
      if (mounted) setState(() => _isPlaying = false);
    });
  }

  Future<void> _playTargetWord({required double speed}) async {
    _visemeTimer?.cancel();
    final target = _currentTarget;
    final svc = widget.audioService;
    if (svc != null) {
      await playWordItemAudio(
        audioService: svc,
        wordItem: target,
        speed: speed,
        bundle: DefaultAssetBundle.of(context),
      );
    }
    if (!mounted) return;
    setState(() {
      _activeSpeed = speed;
      _isPlaying = true;
      _playToken++;
    });
    final ms = target.totalVisemeDurationMs(speed: speed).clamp(500, 4500);
    _visemeTimer = Timer(Duration(milliseconds: ms), () {
      if (mounted) setState(() => _isPlaying = false);
    });
  }

  void _selectOption(WordItem option) {
    setState(() {
      _selectedWordId = option.id;
    });
    _playTargetWord(speed: _activeSpeed);
  }

  void _next() {
    if (_index + 1 >= _totalCount) {
      widget.onCompleted?.call();
      setState(() {
        _index = 0;
        _selectedWordId = null;
      });
      return;
    }
    setState(() {
      _index++;
      _selectedWordId = null;
      _isPlaying = false;
    });
  }

  @override
  void dispose() {
    _visemeTimer?.cancel();
    super.dispose();
  }

  Widget _buildTargetIllustration(WordItem target, AppLanguage lang) {
    if (target.colorKey != null && target.nounKey != null) {
      return ColorNounVectorGraphic(
        colorKey: target.colorKey!,
        nounKey: target.nounKey!,
        size: 132,
      );
    }
    if (target.colorKey != null && target.semanticTopic == 'colors') {
      return ColorNounVectorGraphic(
        colorKey: target.colorKey!,
        nounKey: 'swatch',
        size: 132,
      );
    }
    if (target.laminaKey case final clave?) {
      return LaminaPalabra(
        clave: clave,
        significado: target.meaning.resolve(lang),
        lang: lang,
        ancho: 150,
      );
    }
    return const SizedBox(width: 120, height: 100);
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final target = _currentTarget;
    final options = _currentOptions;
    final promptEn = _currentPrompt(options);
    final acento = context.acento;
    final isCorrect = _selectedWordId == target.id;
    final hasAnswered = _selectedWordId != null;

    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Wrap(
            alignment: WrapAlignment.spaceBetween,
            crossAxisAlignment: WrapCrossAlignment.center,
            spacing: 8,
            runSpacing: 4,
            children: [
              Text(
                '${widget.topic.routine.label.resolve(lang).toUpperCase()} · '
                '${widget.topic.title.resolve(lang).toUpperCase()}',
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.7,
                  color: acento,
                ),
              ),
              Text(
                '${_index + 1} / $_totalCount',
                style: const TextStyle(
                  fontSize: 13,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.textSecondary,
                ),
              ),
            ],
          ),
          const SizedBox(height: 12),
          Center(
            child: _buildTargetIllustration(target, lang),
          ),
          const SizedBox(height: 12),
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: Color.alphaBlend(acento.withAlpha(14), Colors.white),
              borderRadius: BorderRadius.circular(AppTheme.radiusField),
              border: Border.all(color: acento.withAlpha(60)),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  promptEn,
                  key: const Key('semantic_challenge_prompt'),
                  style: const TextStyle(
                    fontFamily: AppTheme.fontTitulos,
                    fontSize: 18,
                    fontWeight: FontWeight.w700,
                    color: AppTheme.textPrimary,
                    height: 1.3,
                  ),
                ),
                const SizedBox(height: 6),
                Text(
                  isGl
                      ? 'Ensina a imaxe e agarda uns segundos para que o neno ou a nena intente nomealo antes de marcar.'
                      : 'Muestra la imagen y espera unos segundos para que el niño o la niña intente nombrarlo antes de marcar.',
                  style: const TextStyle(
                    fontSize: 14,
                    color: AppTheme.textSecondary,
                    height: 1.35,
                  ),
                ),
                const SizedBox(height: 10),
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  children: [
                    Semantics(
                      button: true,
                      label: isGl
                          ? 'Escoitar pregunta e palabra (1.0x)'
                          : 'Escuchar pregunta y palabra (1.0x)',
                      child: FilledButton.icon(
                        key: const Key('semantic_prompt_play'),
                        onPressed: () => _playPrompt(speed: 1.0),
                        style: FilledButton.styleFrom(
                          backgroundColor: AppTheme.tinta,
                          foregroundColor: Colors.white,
                          minimumSize: const Size(
                            AppTheme.touchMin,
                            AppTheme.touchMin,
                          ),
                        ),
                        icon: const Icon(Icons.volume_up_rounded, size: 20),
                        label:
                            Text(isGl ? 'Escoitar (1.0x)' : 'Escuchar (1.0x)'),
                      ),
                    ),
                    Semantics(
                      button: true,
                      label: isGl
                          ? 'Escoitar máis amodo (0.7x)'
                          : 'Escuchar más lento (0.7x)',
                      child: OutlinedButton.icon(
                        key: const Key('semantic_prompt_slow'),
                        onPressed: () => _playTargetWord(speed: 0.7),
                        style: OutlinedButton.styleFrom(
                          foregroundColor: acento,
                          side: BorderSide(color: acento),
                          minimumSize: const Size(
                            AppTheme.touchMin,
                            AppTheme.touchMin,
                          ),
                        ),
                        icon: const Icon(
                          Icons.slow_motion_video_rounded,
                          size: 20,
                        ),
                        label: Text(
                          isGl ? 'Máis amodo (0.7x)' : 'Más lento (0.7x)',
                        ),
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),
          const SizedBox(height: 12),
          Center(
            child: MouthVisemeWidget(
              sequence: target.visemeSequence,
              isPlaying: _isPlaying,
              playbackSpeed: _activeSpeed,
              language: lang,
              size: 104,
              playToken: _playToken,
            ),
          ),
          const SizedBox(height: 14),
          Text(
            isGl
                ? 'Orixe semántica común · marca a resposta observada:'
                : 'Mismo campo semántico · marca la respuesta observada:',
            style: const TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w700,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 8),
          for (final opt in options) ...[
            _OptionButton(
              key: ValueKey('semantic_choice_${opt.id}'),
              option: opt,
              language: lang,
              selected: _selectedWordId == opt.id,
              isCorrectOption: opt.id == target.id,
              revealResult: hasAnswered,
              onTap: () => _selectOption(opt),
            ),
            const SizedBox(height: 8),
          ],
          if (hasAnswered) ...[
            const SizedBox(height: 6),
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: isCorrect ? AppTheme.successBg : AppTheme.warningBg,
                borderRadius: BorderRadius.circular(AppTheme.radiusField),
                border: Border.all(
                  color: isCorrect ? AppTheme.successInk : AppTheme.warning,
                ),
              ),
              child: Row(
                children: [
                  Icon(
                    isCorrect
                        ? Icons.check_circle_rounded
                        : Icons.chat_bubble_outline_rounded,
                    color: isCorrect ? AppTheme.successInk : AppTheme.warning,
                  ),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(
                      isCorrect
                          ? (isGl
                              ? 'Xenial! É «${target.word}» [${target.phoneticFor(lang)}].'
                              : '¡Genial! Es «${target.word}» [${target.phoneticFor(lang)}].')
                          : (isGl
                              ? 'Modela con calma: «It is a ${target.word}!» [${target.phoneticFor(lang)}].'
                              : 'Modela con calma: «It is a ${target.word}!» [${target.phoneticFor(lang)}].'),
                      style: const TextStyle(
                        fontSize: 14.5,
                        fontWeight: FontWeight.w700,
                        color: AppTheme.textPrimary,
                      ),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 10),
            Semantics(
              button: true,
              label: _index + 1 >= _totalCount
                  ? (isGl ? 'Completar reto' : 'Completar reto')
                  : (isGl ? 'Seguinte obxecto' : 'Siguiente objeto'),
              child: FilledButton.icon(
                key: const Key('semantic_choice_next'),
                onPressed: _next,
                style: FilledButton.styleFrom(
                  backgroundColor: AppTheme.tinta,
                  foregroundColor: Colors.white,
                  minimumSize: const Size(double.infinity, AppTheme.touchMin),
                ),
                icon: const Icon(Icons.arrow_forward_rounded),
                label: Text(
                  _index + 1 >= _totalCount
                      ? (isGl ? 'Completar reto' : 'Completar reto')
                      : (isGl ? 'Seguinte' : 'Siguiente'),
                  style: const TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.w800,
                  ),
                ),
              ),
            ),
          ],
        ],
      ),
    );
  }
}

class _OptionButton extends StatelessWidget {
  final WordItem option;
  final AppLanguage language;
  final bool selected;
  final bool isCorrectOption;
  final bool revealResult;
  final VoidCallback onTap;

  const _OptionButton({
    super.key,
    required this.option,
    required this.language,
    required this.selected,
    required this.isCorrectOption,
    required this.revealResult,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final acento = context.acento;
    final bgColor = selected
        ? (isCorrectOption ? AppTheme.successInk : AppTheme.warning)
        : (revealResult && isCorrectOption ? AppTheme.successBg : Colors.white);
    final fgColor = selected ? Colors.white : AppTheme.textPrimary;
    final subColor = selected ? Colors.white : AppTheme.textSecondary;

    return Semantics(
      button: true,
      selected: selected,
      label: '${option.word}, ${option.phoneticFor(language)}',
      child: Material(
        color: bgColor,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(AppTheme.radiusField),
          side: BorderSide(
            color: selected
                ? bgColor
                : (revealResult && isCorrectOption
                    ? AppTheme.successInk
                    : acento.withAlpha(80)),
            width: selected ? 2 : 1.2,
          ),
        ),
        child: InkWell(
          onTap: onTap,
          borderRadius: BorderRadius.circular(AppTheme.radiusField),
          child: Container(
            constraints: const BoxConstraints(minHeight: AppTheme.touchMin),
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
            child: Row(
              children: [
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Wrap(
                        spacing: 8,
                        runSpacing: 4,
                        crossAxisAlignment: WrapCrossAlignment.center,
                        children: [
                          Text(
                            option.word,
                            style: TextStyle(
                              fontSize: 16,
                              fontWeight: FontWeight.w800,
                              color: fgColor,
                            ),
                          ),
                          Text(
                            '[${option.phoneticFor(language)}]',
                            style: TextStyle(
                              fontSize: 14,
                              fontWeight: FontWeight.w600,
                              color: subColor,
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 2),
                      Text(
                        option.meaning.resolve(language),
                        style: TextStyle(
                          fontSize: 14,
                          color: subColor,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
