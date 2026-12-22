import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart' show rootBundle;

import '../../data/models/word_item_model.dart';
import '../audio/offline_audio_service.dart';
import '../brand/imaxe_escena.dart';
import '../localization/app_language.dart';
import '../localization/significados.dart';
import '../theme/app_theme.dart';
import 'mouth_viseme_widget.dart';

final Map<String, bool> _wordAssetAvailabilityCache = {};

/// Reproduce [wordItem] buscando en [bundle] la primera variante de voz
/// disponible (`audioAssetCandidates`: `slow`, `child`, `tutor`, respaldo), para
/// que ninguna palabra o frase quede muda por estilo de locución.
Future<String?> playWordItemAudio({
  required OfflineAudioService audioService,
  required WordItem wordItem,
  required double speed,
  AssetBundle? bundle,
}) async {
  if (audioService.isPlaying) {
    await audioService.stop();
  }
  final effectiveBundle = bundle ?? rootBundle;
  final useCache = identical(effectiveBundle, rootBundle);
  final candidates = wordItem.audioAssetCandidates;
  final tried = <String>{};

  for (final path in candidates) {
    var exists = useCache ? _wordAssetAvailabilityCache[path] : null;
    if (exists == null) {
      try {
        await effectiveBundle.load(path);
        exists = true;
      } catch (_) {
        exists = false;
      }
      if (useCache) _wordAssetAvailabilityCache[path] = exists;
    }
    if (!exists) continue;
    tried.add(path);
    try {
      await audioService.playAsset(path, speed: speed);
      return path;
    } catch (_) {
      // Seguir co seguinte candidato se a reprodución falla.
    }
  }

  for (final path in candidates) {
    if (tried.contains(path)) continue;
    try {
      await audioService.playAsset(path, speed: speed);
      return path;
    } catch (_) {}
  }
  return null;
}

/// Tarjeta de palabra enriquecida con:
/// - Transcripción fonética figurada adaptada al idioma activo (`GL` / `ES`).
/// - Reproducción local a velocidad normal (`1.0x`) y botón **«Más lento» (`0.7x`)**
///   / **«Máis amodo» (`0.7x`)** sin alteración de tono (`pitch = 1.0`).
/// - Widget vectorial [MouthVisemeWidget] sincronizado con el audio.
class WordPhoneticCard extends StatefulWidget {
  final WordItem wordItem;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final bool showVisemeMouth;
  final bool showIllustration;
  final Widget? customIllustration;
  final VoidCallback? onPlayed;

  const WordPhoneticCard({
    super.key,
    required this.wordItem,
    required this.language,
    this.audioService,
    this.showVisemeMouth = true,
    this.showIllustration = true,
    this.customIllustration,
    this.onPlayed,
  });

  @override
  State<WordPhoneticCard> createState() => _WordPhoneticCardState();
}

class _WordPhoneticCardState extends State<WordPhoneticCard> {
  StreamSubscription<bool>? _sub;
  Timer? _visemeFallbackTimer;
  bool _isPlaying = false;
  double _activeSpeed = 1.0;
  int _playToken = 0;

  @override
  void initState() {
    super.initState();
    _bindAudio();
  }

  @override
  void didUpdateWidget(WordPhoneticCard oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.audioService != widget.audioService) {
      _bindAudio();
    }
  }

  void _bindAudio() {
    _sub?.cancel();
    final service = widget.audioService;
    if (service == null) return;
    _sub = service.isPlayingStream.listen((playing) {
      if (!mounted) return;
      final mine = playing &&
          widget.wordItem.audioAssetCandidates
              .contains(service.currentAssetPath);
      if (!mine && _isPlaying) {
        setState(() => _isPlaying = false);
      }
    });
  }

  Future<void> _play({required double speed}) async {
    _visemeFallbackTimer?.cancel();
    final bundle = DefaultAssetBundle.of(context);
    final service = widget.audioService;
    if (service != null) {
      await playWordItemAudio(
        audioService: service,
        wordItem: widget.wordItem,
        speed: speed,
        bundle: bundle,
      );
    }
    widget.onPlayed?.call();
    if (!mounted) return;
    setState(() {
      _activeSpeed = speed;
      _isPlaying = true;
      _playToken++;
    });

    final totalMs =
        widget.wordItem.totalVisemeDurationMs(speed: speed).clamp(450, 5000);
    _visemeFallbackTimer = Timer(Duration(milliseconds: totalMs), () {
      if (mounted) {
        setState(() => _isPlaying = false);
      }
    });
  }

  @override
  void dispose() {
    _sub?.cancel();
    _visemeFallbackTimer?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final w = widget.wordItem;
    final phonetic = w.phoneticFor(lang);
    final rawMeaning = w.meaning.resolve(lang).trim();
    final meaning = rawMeaning.isNotEmpty
        ? rawMeaning
        : (Significados.de(w.word)?.resolve(lang).trim() ?? '');
    final gesture = w.tprGesture?.resolve(lang) ?? '';
    final acento = context.acento;
    final slowLabel = isGl ? 'Máis amodo (0.7x)' : 'Más lento (0.7x)';
    final normalLabel = isGl ? 'Escoitar (1.0x)' : 'Escuchar (1.0x)';

    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              if (widget.customIllustration != null) ...[
                widget.customIllustration!,
                const SizedBox(width: 12),
              ] else if (widget.showIllustration &&
                  w.laminaKey != null &&
                  w.laminaKey!.isNotEmpty) ...[
                LaminaPalabra(
                  clave: w.laminaKey!,
                  significado: meaning.isNotEmpty ? meaning : w.word,
                  lang: lang,
                  ancho: 72,
                ),
                const SizedBox(width: 12),
              ],
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      w.word,
                      style: const TextStyle(
                        fontFamily: AppTheme.fontTitulos,
                        fontSize: 22,
                        fontWeight: FontWeight.w800,
                        color: AppTheme.textPrimary,
                        height: 1.15,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      '[$phonetic]',
                      key: ValueKey('word_phonetic_${w.id}'),
                      style: TextStyle(
                        fontSize: 15.5,
                        fontWeight: FontWeight.w700,
                        color: acento,
                        letterSpacing: 0.3,
                      ),
                    ),
                    if (meaning.isNotEmpty) ...[
                      const SizedBox(height: 4),
                      Text(
                        meaning,
                        style: const TextStyle(
                          fontSize: 14.5,
                          fontWeight: FontWeight.w600,
                          color: AppTheme.textSecondary,
                        ),
                      ),
                    ],
                  ],
                ),
              ),
              if (widget.showVisemeMouth) ...[
                const SizedBox(width: 8),
                MouthVisemeWidget(
                  sequence: w.visemeSequence,
                  isPlaying: _isPlaying,
                  playbackSpeed: _activeSpeed,
                  language: lang,
                  size: 92,
                  playToken: _playToken,
                  showLabel: false,
                ),
              ],
            ],
          ),
          if (gesture.isNotEmpty) ...[
            const SizedBox(height: 8),
            Text(
              gesture,
              style: const TextStyle(
                fontSize: 14,
                color: AppTheme.textSecondary,
                height: 1.35,
              ),
            ),
          ],
          const SizedBox(height: 12),
          Wrap(
            spacing: 8,
            runSpacing: 8,
            children: [
              Semantics(
                button: true,
                label: '$normalLabel: ${w.word}',
                child: FilledButton.icon(
                  key: ValueKey('word_play_normal_${w.id}'),
                  onPressed: () => _play(speed: 1.0),
                  style: FilledButton.styleFrom(
                    backgroundColor: AppTheme.tinta,
                    foregroundColor: Colors.white,
                    minimumSize:
                        const Size(AppTheme.touchMin, AppTheme.touchMin),
                    padding: const EdgeInsets.symmetric(
                      horizontal: 14,
                      vertical: 10,
                    ),
                  ),
                  icon: const Icon(Icons.volume_up_rounded, size: 20),
                  label: Text(
                    normalLabel,
                    style: const TextStyle(
                      fontSize: 14,
                      fontWeight: FontWeight.w700,
                    ),
                  ),
                ),
              ),
              Semantics(
                button: true,
                label: '$slowLabel: ${w.word}',
                child: OutlinedButton.icon(
                  key: ValueKey('word_play_slow_${w.id}'),
                  onPressed: () => _play(speed: 0.7),
                  style: OutlinedButton.styleFrom(
                    foregroundColor: acento,
                    backgroundColor:
                        Color.alphaBlend(acento.withAlpha(16), Colors.white),
                    side: BorderSide(color: acento),
                    minimumSize:
                        const Size(AppTheme.touchMin, AppTheme.touchMin),
                    padding: const EdgeInsets.symmetric(
                      horizontal: 14,
                      vertical: 10,
                    ),
                  ),
                  icon: const Icon(Icons.slow_motion_video_rounded, size: 20),
                  label: Text(
                    slowLabel,
                    style: const TextStyle(
                      fontSize: 14,
                      fontWeight: FontWeight.w700,
                    ),
                  ),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}

/// Botón compacto reutilizable **«Más lento (0.7x)» / «Máis amodo (0.7x)»**
/// para incrustar junto a tarjetas de palabra existentes.
class SlowSpeedWordButton extends StatelessWidget {
  final OfflineAudioService audioService;
  final WordItem wordItem;
  final AppLanguage language;
  final VoidCallback? onPressedExtra;

  const SlowSpeedWordButton({
    super.key,
    required this.audioService,
    required this.wordItem,
    required this.language,
    this.onPressedExtra,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final label = isGl ? 'Máis amodo (0.7x)' : 'Más lento (0.7x)';
    final color = context.acento;
    return Semantics(
      container: true,
      button: true,
      label: '$label: ${wordItem.word}',
      child: OutlinedButton.icon(
        key: ValueKey('slow_word_btn_${wordItem.id}'),
        onPressed: () async {
          onPressedExtra?.call();
          await playWordItemAudio(
            audioService: audioService,
            wordItem: wordItem,
            speed: 0.7,
            bundle: DefaultAssetBundle.of(context),
          );
        },
        style: OutlinedButton.styleFrom(
          foregroundColor: color,
          backgroundColor: Color.alphaBlend(color.withAlpha(14), Colors.white),
          side: BorderSide(color: color.withAlpha(90)),
          minimumSize: const Size(AppTheme.touchMin, AppTheme.touchMin),
          padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
        ),
        icon: const Icon(Icons.slow_motion_video_rounded, size: 18),
        label: Text(
          label,
          style: const TextStyle(
            fontSize: 13.5,
            fontWeight: FontWeight.w700,
          ),
        ),
      ),
    );
  }
}
