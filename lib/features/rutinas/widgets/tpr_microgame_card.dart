import 'dart:async';

import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/mouth_viseme_widget.dart';
import '../../../core/widgets/word_phonetic_card.dart';
import '../../../data/models/opposite_pair_model.dart';
import '../../../data/models/word_item_model.dart';

/// Tarxeta de micro-xogo físico TPR (`tpr_microgame`) sen pantallas para o neno
/// ou a nena:
/// - **tiptoe**: xogo de pillar camiñando de puntiñas.
/// - **light on / light off**: xogo co interruptor real do cuarto.
class TprMicrogameCard extends StatefulWidget {
  final TprMicrogame microgame;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  const TprMicrogameCard({
    super.key,
    required this.microgame,
    required this.language,
    this.audioService,
  });

  @override
  State<TprMicrogameCard> createState() => _TprMicrogameCardState();
}

class _TprMicrogameCardState extends State<TprMicrogameCard> {
  bool _lightIsOn = true;
  bool _isPlaying = false;
  double _activeSpeed = 1.0;
  int _playToken = 0;
  WordItem? _activeWord;
  Timer? _visemeTimer;

  WordItem get _primaryWord {
    if (widget.microgame.visualKind == TprMicrogameVisualKind.lightSwitch) {
      return widget.microgame.targetWords.firstWhere(
        (w) => w.id == (_lightIsOn ? 'on' : 'off'),
        orElse: () => widget.microgame.targetWords.first,
      );
    }
    return widget.microgame.targetWords.first;
  }

  Future<void> _playWord(WordItem word, {required double speed}) async {
    _visemeTimer?.cancel();
    final svc = widget.audioService;
    if (svc != null) {
      await playWordItemAudio(
        audioService: svc,
        wordItem: word,
        speed: speed,
        bundle: DefaultAssetBundle.of(context),
      );
    }
    if (!mounted) return;
    setState(() {
      _activeWord = word;
      _activeSpeed = speed;
      _isPlaying = true;
      _playToken++;
    });
    final ms = word.totalVisemeDurationMs(speed: speed).clamp(450, 4500);
    _visemeTimer = Timer(Duration(milliseconds: ms), () {
      if (mounted) setState(() => _isPlaying = false);
    });
  }

  @override
  void dispose() {
    _visemeTimer?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final game = widget.microgame;
    final acento = context.acento;
    final focusWord = _activeWord ?? _primaryWord;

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
          Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              SizedBox(
                width: 84,
                height: 84,
                child: CustomPaint(
                  painter: _TprIllustrationPainter(
                    kind: game.visualKind,
                    lightIsOn: _lightIsOn,
                    accent: acento,
                  ),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      isGl ? 'MICRO-XOGO TPR' : 'MICRO-JUEGO TPR',
                      style: TextStyle(
                        fontSize: 12,
                        fontWeight: FontWeight.w800,
                        letterSpacing: 0.7,
                        color: acento,
                      ),
                    ),
                    const SizedBox(height: 2),
                    Text(
                      game.title.resolve(lang),
                      style: const TextStyle(
                        fontFamily: AppTheme.fontTitulos,
                        fontSize: 19,
                        fontWeight: FontWeight.w800,
                        color: AppTheme.textPrimary,
                        height: 1.2,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      game.subtitle.resolve(lang),
                      style: const TextStyle(
                        fontSize: 14,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 12),
          if (game.visualKind == TprMicrogameVisualKind.lightSwitch) ...[
            Semantics(
              button: true,
              label: isGl
                  ? 'Probar estado do interruptor (${_lightIsOn ? 'light on' : 'light off'})'
                  : 'Probar estado del interruptor (${_lightIsOn ? 'light on' : 'light off'})',
              child: OutlinedButton.icon(
                key: const Key('tpr_light_toggle'),
                onPressed: () {
                  setState(() => _lightIsOn = !_lightIsOn);
                  final w = game.targetWords.firstWhere(
                    (e) => e.id == (_lightIsOn ? 'on' : 'off'),
                    orElse: () => game.targetWords.first,
                  );
                  _playWord(w, speed: _activeSpeed);
                },
                style: OutlinedButton.styleFrom(
                  foregroundColor: acento,
                  backgroundColor: _lightIsOn
                      ? const Color(0xFFFEF9C3)
                      : const Color(0xFFF1F5F9),
                  side: BorderSide(color: acento),
                  minimumSize: const Size(double.infinity, AppTheme.touchMin),
                ),
                icon: Icon(
                  _lightIsOn
                      ? Icons.lightbulb_rounded
                      : Icons.lightbulb_outline_rounded,
                ),
                label: Text(
                  _lightIsOn
                      ? (isGl
                          ? 'Estado actual: Light ON [láit on] · Toca para apagar'
                          : 'Estado actual: Light ON [láit on] · Toca para apagar')
                      : (isGl
                          ? 'Estado actual: Light OFF [láit of] · Toca para acender'
                          : 'Estado actual: Light OFF [láit of] · Toca para encender'),
                  style: const TextStyle(
                    fontSize: 14,
                    fontWeight: FontWeight.w800,
                    color: AppTheme.textPrimary,
                  ),
                ),
              ),
            ),
            const SizedBox(height: 10),
          ],
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: AppTheme.pageBg,
              borderRadius: BorderRadius.circular(AppTheme.radiusField),
              border: Border.all(color: AppTheme.border),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                for (final step in game.steps) ...[
                  Text(
                    step.resolve(lang),
                    style: const TextStyle(
                      fontSize: 14.5,
                      color: AppTheme.textPrimary,
                      height: 1.4,
                    ),
                  ),
                  const SizedBox(height: 6),
                ],
              ],
            ),
          ),
          const SizedBox(height: 12),
          Center(
            child: MouthVisemeWidget(
              sequence: focusWord.visemeSequence,
              isPlaying: _isPlaying,
              playbackSpeed: _activeSpeed,
              language: lang,
              size: 100,
              playToken: _playToken,
            ),
          ),
          const SizedBox(height: 12),
          for (final w in game.targetWords) ...[
            WordPhoneticCard(
              wordItem: w,
              language: lang,
              audioService: widget.audioService,
              showVisemeMouth: false,
              showIllustration: false,
              onPlayed: () {
                setState(() => _activeWord = w);
              },
            ),
            const SizedBox(height: 8),
          ],
        ],
      ),
    );
  }
}

class _TprIllustrationPainter extends CustomPainter {
  final TprMicrogameVisualKind kind;
  final bool lightIsOn;
  final Color accent;

  const _TprIllustrationPainter({
    required this.kind,
    required this.lightIsOn,
    required this.accent,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;

    canvas.drawRRect(
      RRect.fromRectAndRadius(
        Offset.zero & size,
        const Radius.circular(AppTheme.radiusField),
      ),
      Paint()
        ..color = kind == TprMicrogameVisualKind.lightSwitch && !lightIsOn
            ? const Color(0xFF1E293B)
            : Color.alphaBlend(accent.withAlpha(18), Colors.white),
    );

    if (kind == TprMicrogameVisualKind.tiptoeTag) {
      // Pegadas lixeiras de puntiñas en diagonal
      final footPaint = Paint()..color = accent;
      for (final offset in [
        Offset(w * 0.30, h * 0.72),
        Offset(w * 0.56, h * 0.52),
        Offset(w * 0.40, h * 0.30),
      ]) {
        canvas.drawOval(
          Rect.fromCenter(center: offset, width: 12, height: 18),
          footPaint,
        );
        for (var t = -1; t <= 1; t++) {
          canvas.drawCircle(
            Offset(offset.dx + t * 4.5, offset.dy - 12),
            2.2,
            footPaint,
          );
        }
      }
      return;
    }

    // Interruptor e lámpada vectoriais
    final bulbCenter = Offset(w * 0.50, h * 0.42);
    if (lightIsOn) {
      canvas.drawCircle(
        bulbCenter,
        w * 0.30,
        Paint()..color = const Color(0xFFFDE047).withValues(alpha: 0.45),
      );
    }
    canvas.drawCircle(
      bulbCenter,
      w * 0.18,
      Paint()
        ..color = lightIsOn ? const Color(0xFFFACC15) : const Color(0xFF94A3B8),
    );
    canvas.drawRRect(
      RRect.fromRectAndRadius(
        Rect.fromCenter(
          center: Offset(w * 0.50, h * 0.68),
          width: 22,
          height: 12,
        ),
        const Radius.circular(3),
      ),
      Paint()..color = const Color(0xFF64748B),
    );
  }

  @override
  bool shouldRepaint(_TprIllustrationPainter oldDelegate) =>
      oldDelegate.kind != kind ||
      oldDelegate.lightIsOn != lightIsOn ||
      oldDelegate.accent != accent;
}
