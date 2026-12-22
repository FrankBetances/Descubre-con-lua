import 'dart:async';

import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/mouth_viseme_widget.dart';
import '../../../core/widgets/word_phonetic_card.dart';
import '../../../data/models/opposite_pair_model.dart';
import '../../../data/models/word_item_model.dart';

/// Tarxeta de opostos lado a lado (ex. planta alta vs. planta baixa) para
/// guiar á persoa adulta coas preguntas contrastadas (*«Which one is short?»*
/// e *«Which one is tall?»*), fonética activa (`GL`/`ES`) e audio `1.0x`/`0.7x`.
class OppositeComparisonCard extends StatefulWidget {
  final OppositePair pair;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  const OppositeComparisonCard({
    super.key,
    required this.pair,
    required this.language,
    this.audioService,
  });

  @override
  State<OppositeComparisonCard> createState() => _OppositeComparisonCardState();
}

class _OppositeComparisonCardState extends State<OppositeComparisonCard> {
  WordItem? _activeWord;
  bool _isPlaying = false;
  double _activeSpeed = 1.0;
  int _playToken = 0;
  Timer? _visemeTimer;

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
    final pair = widget.pair;
    final acento = context.acento;
    final currentVisemeWord = _activeWord ?? pair.first;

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
          Text(
            (isGl ? 'PAR DE OPOSTOS' : 'PAR DE OPUESTOS'),
            style: TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.7,
              color: acento,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            pair.title.resolve(lang),
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 20,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 6),
          Text(
            pair.adultGuide.resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              color: AppTheme.textSecondary,
              height: 1.35,
            ),
          ),
          const SizedBox(height: 12),
          // Dúas ilustracións contrastadas lado a lado
          LayoutBuilder(
            builder: (context, constraints) {
              final narrow = constraints.maxWidth < 310;
              final panels = [
                _OppositeHalf(
                  word: pair.first,
                  isFirstSide: true,
                  visualKind: pair.visualKind,
                  language: lang,
                  onPlayNormal: () => _playWord(pair.first, speed: 1.0),
                  onPlaySlow: () => _playWord(pair.first, speed: 0.7),
                ),
                _OppositeHalf(
                  word: pair.second,
                  isFirstSide: false,
                  visualKind: pair.visualKind,
                  language: lang,
                  onPlayNormal: () => _playWord(pair.second, speed: 1.0),
                  onPlaySlow: () => _playWord(pair.second, speed: 0.7),
                ),
              ];
              if (narrow) {
                return Column(
                  children: [
                    panels[0],
                    const SizedBox(height: 10),
                    panels[1],
                  ],
                );
              }
              return Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Expanded(child: panels[0]),
                  const SizedBox(width: 10),
                  Expanded(child: panels[1]),
                ],
              );
            },
          ),
          const SizedBox(height: 12),
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: Color.alphaBlend(acento.withAlpha(14), Colors.white),
              borderRadius: BorderRadius.circular(AppTheme.radiusField),
              border: Border.all(color: acento.withAlpha(55)),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  isGl ? 'PREGUNTAS PARA MODELAR:' : 'PREGUNTAS PARA MODELAR:',
                  style: TextStyle(
                    fontSize: 12,
                    fontWeight: FontWeight.w800,
                    letterSpacing: 0.6,
                    color: acento,
                  ),
                ),
                const SizedBox(height: 6),
                Text(
                  '• «${pair.questionFirstEn}»',
                  style: const TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.w700,
                    color: AppTheme.textPrimary,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  '• «${pair.questionSecondEn}»',
                  style: const TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.w700,
                    color: AppTheme.textPrimary,
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 12),
          Center(
            child: MouthVisemeWidget(
              sequence: currentVisemeWord.visemeSequence,
              isPlaying: _isPlaying,
              playbackSpeed: _activeSpeed,
              language: lang,
              size: 100,
              playToken: _playToken,
            ),
          ),
        ],
      ),
    );
  }
}

class _OppositeHalf extends StatelessWidget {
  final WordItem word;
  final bool isFirstSide;
  final OppositeVisualKind visualKind;
  final AppLanguage language;
  final VoidCallback onPlayNormal;
  final VoidCallback onPlaySlow;

  const _OppositeHalf({
    required this.word,
    required this.isFirstSide,
    required this.visualKind,
    required this.language,
    required this.onPlayNormal,
    required this.onPlaySlow,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;
    return Container(
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(
        color: AppTheme.pageBg,
        borderRadius: BorderRadius.circular(AppTheme.radiusField),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        children: [
          SizedBox(
            width: 96,
            height: 86,
            child: CustomPaint(
              painter: _OppositeIllustrationPainter(
                kind: visualKind,
                isFirst: isFirstSide,
              ),
            ),
          ),
          const SizedBox(height: 6),
          Text(
            word.word,
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 18,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          Text(
            '[${word.phoneticFor(language)}]',
            key: ValueKey('opposite_phonetic_${word.id}'),
            style: TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w700,
              color: acento,
            ),
          ),
          Text(
            word.meaning.resolve(language),
            textAlign: TextAlign.center,
            style: const TextStyle(
              fontSize: 13.5,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 8),
          Wrap(
            alignment: WrapAlignment.center,
            spacing: 6,
            runSpacing: 6,
            children: [
              Semantics(
                button: true,
                label: '${isGl ? 'Escoitar' : 'Escuchar'} ${word.word} (1.0x)',
                child: FilledButton(
                  key: ValueKey('opposite_play_${word.id}'),
                  onPressed: onPlayNormal,
                  style: FilledButton.styleFrom(
                    backgroundColor: AppTheme.tinta,
                    foregroundColor: Colors.white,
                    minimumSize: const Size(
                      AppTheme.touchMin,
                      AppTheme.touchMin,
                    ),
                    padding: const EdgeInsets.symmetric(horizontal: 10),
                  ),
                  child: const Text(
                    '1.0x',
                    style:
                        TextStyle(fontSize: 13.5, fontWeight: FontWeight.w800),
                  ),
                ),
              ),
              Semantics(
                button: true,
                label: isGl
                    ? 'Máis amodo ${word.word} (0.7x)'
                    : 'Más lento ${word.word} (0.7x)',
                child: OutlinedButton(
                  key: ValueKey('opposite_slow_${word.id}'),
                  onPressed: onPlaySlow,
                  style: OutlinedButton.styleFrom(
                    foregroundColor: acento,
                    side: BorderSide(color: acento),
                    minimumSize: const Size(
                      AppTheme.touchMin,
                      AppTheme.touchMin,
                    ),
                    padding: const EdgeInsets.symmetric(horizontal: 10),
                  ),
                  child: const Text(
                    '0.7x',
                    style:
                        TextStyle(fontSize: 13.5, fontWeight: FontWeight.w800),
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

class _OppositeIllustrationPainter extends CustomPainter {
  final OppositeVisualKind kind;
  final bool isFirst;

  const _OppositeIllustrationPainter({
    required this.kind,
    required this.isFirst,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;

    // Chan común de referencia para apreciar a escala relativa
    canvas.drawLine(
      Offset(w * 0.10, h * 0.90),
      Offset(w * 0.90, h * 0.90),
      Paint()
        ..color = const Color(0xFFCBD5E1)
        ..strokeWidth = 2.5
        ..strokeCap = StrokeCap.round,
    );

    switch (kind) {
      case OppositeVisualKind.tallShortPlant:
        _paintPlant(canvas, w, h, tall: isFirst);
      case OppositeVisualKind.bigSmallBall:
        _paintBall(canvas, w, h, big: isFirst);
      case OppositeVisualKind.lightOnOff:
        _paintBulb(canvas, w, h, isOn: isFirst);
    }
  }

  void _paintPlant(Canvas canvas, double w, double h, {required bool tall}) {
    final potTop = h * 0.68;
    final potRect = Path()
      ..moveTo(w * 0.34, potTop)
      ..lineTo(w * 0.66, potTop)
      ..lineTo(w * 0.60, h * 0.89)
      ..lineTo(w * 0.40, h * 0.89)
      ..close();
    canvas.drawPath(potRect, Paint()..color = const Color(0xFFD97706));
    canvas.drawPath(
      potRect,
      Paint()
        ..color = const Color(0xFF78350F)
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2,
    );

    final stemTop = tall ? h * 0.14 : h * 0.46;
    canvas.drawLine(
      Offset(w * 0.50, potTop),
      Offset(w * 0.50, stemTop),
      Paint()
        ..color = const Color(0xFF15803D)
        ..strokeWidth = 4
        ..strokeCap = StrokeCap.round,
    );

    final leafPaint = Paint()..color = const Color(0xFF22C55E);
    final leafStroke = Paint()
      ..color = const Color(0xFF14532D)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.8;

    void drawLeaf(Offset c, double rx, double ry) {
      final r = Rect.fromCenter(center: c, width: rx * 2, height: ry * 2);
      canvas.drawOval(r, leafPaint);
      canvas.drawOval(r, leafStroke);
    }

    drawLeaf(Offset(w * 0.36, stemTop + 12), 11, 6);
    drawLeaf(Offset(w * 0.64, stemTop + 12), 11, 6);
    if (tall) {
      drawLeaf(Offset(w * 0.36, h * 0.42), 11, 6);
      drawLeaf(Offset(w * 0.64, h * 0.42), 11, 6);
    }
    // Flor amarela arriba
    canvas.drawCircle(
      Offset(w * 0.50, stemTop),
      tall ? 8 : 6.5,
      Paint()..color = const Color(0xFFFACC15),
    );
  }

  void _paintBall(Canvas canvas, double w, double h, {required bool big}) {
    final radius = big ? w * 0.32 : w * 0.14;
    final cy = h * 0.89 - radius;
    final fill = Paint()..color = const Color(0xFF00C4BE);
    final stroke = Paint()
      ..color = const Color(0xFF0F766E)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.2;
    canvas.drawCircle(Offset(w * 0.50, cy), radius, fill);
    canvas.drawCircle(Offset(w * 0.50, cy), radius, stroke);
    canvas.drawArc(
      Rect.fromCircle(center: Offset(w * 0.50, cy), radius: radius * 0.68),
      -0.8,
      1.6,
      false,
      Paint()
        ..color = Colors.white.withValues(alpha: 0.75)
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2.2
        ..strokeCap = StrokeCap.round,
    );
  }

  void _paintBulb(Canvas canvas, double w, double h, {required bool isOn}) {
    final center = Offset(w * 0.50, h * 0.44);
    if (isOn) {
      canvas.drawCircle(
        center,
        w * 0.32,
        Paint()..color = const Color(0xFFFDE047).withValues(alpha: 0.45),
      );
      final rayPaint = Paint()
        ..color = const Color(0xFFF59E0B)
        ..strokeWidth = 2.4
        ..strokeCap = StrokeCap.round;
      for (final dx in [-24.0, 24.0]) {
        canvas.drawLine(
          Offset(center.dx + dx * 0.75, center.dy - 14),
          Offset(center.dx + dx, center.dy - 22),
          rayPaint,
        );
      }
      canvas.drawLine(
        Offset(center.dx, center.dy - 24),
        Offset(center.dx, center.dy - 34),
        rayPaint,
      );
    }

    canvas.drawCircle(
      center,
      w * 0.19,
      Paint()..color = isOn ? const Color(0xFFFACC15) : const Color(0xFFE2E8F0),
    );
    canvas.drawCircle(
      center,
      w * 0.19,
      Paint()
        ..color = isOn ? const Color(0xFFB45309) : const Color(0xFF64748B)
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2,
    );
    final base = RRect.fromRectAndRadius(
      Rect.fromCenter(
          center: Offset(w * 0.50, h * 0.70), width: 20, height: 14),
      const Radius.circular(4),
    );
    canvas.drawRRect(base, Paint()..color = const Color(0xFF64748B));
  }

  @override
  bool shouldRepaint(_OppositeIllustrationPainter oldDelegate) =>
      oldDelegate.kind != kind || oldDelegate.isFirst != isFirst;
}
