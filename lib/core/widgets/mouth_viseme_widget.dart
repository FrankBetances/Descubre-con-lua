import 'dart:async';
import 'dart:ui' show lerpDouble;

import 'package:flutter/material.dart';

import '../../data/models/word_item_model.dart';
import '../localization/app_language.dart';
import '../theme/app_theme.dart';
import 'movimiento.dart';

/// Geometría paramétrica de labios, dientes y apertura bucal para cada visema.
@immutable
class VisemePose {
  /// Apertura vertical relativa (0.0 cerrado .. 1.0 muy abierto).
  final double openY;

  /// Anchura horizontal relativa de comisuras (0.35 fruncido .. 1.0 sonrisa).
  final double widthX;

  /// Factor de redondeamiento labial (0.0 plano .. 1.0 círculo).
  final double roundness;

  /// Visibilidad de dientes superiores e inferiores (0.0 .. 1.0).
  final double upperTeeth;
  final double lowerTeeth;

  /// Visibilidad de lengua en cavidad abierta (0.0 .. 1.0).
  final double tongue;

  /// Tensión bilabial (labios apretados en /p, b, m/).
  final double lipPress;

  /// Contacto labiodental/dental (/f, v, θ/).
  final double dentalBite;

  const VisemePose({
    required this.openY,
    required this.widthX,
    required this.roundness,
    required this.upperTeeth,
    required this.lowerTeeth,
    required this.tongue,
    required this.lipPress,
    required this.dentalBite,
  });

  static VisemePose forState(VisemeState state) => switch (state) {
        VisemeState.neutralClosed => const VisemePose(
            openY: 0.04,
            widthX: 0.72,
            roundness: 0.0,
            upperTeeth: 0.0,
            lowerTeeth: 0.0,
            tongue: 0.0,
            lipPress: 0.15,
            dentalBite: 0.0,
          ),
        VisemeState.bilabialPress => const VisemePose(
            openY: 0.0,
            widthX: 0.66,
            roundness: 0.08,
            upperTeeth: 0.0,
            lowerTeeth: 0.0,
            tongue: 0.0,
            lipPress: 1.0,
            dentalBite: 0.0,
          ),
        VisemeState.roundedTight => const VisemePose(
            openY: 0.36,
            widthX: 0.36,
            roundness: 1.0,
            upperTeeth: 0.0,
            lowerTeeth: 0.0,
            tongue: 0.15,
            lipPress: 0.0,
            dentalBite: 0.0,
          ),
        VisemeState.roundedOpen => const VisemePose(
            openY: 0.68,
            widthX: 0.50,
            roundness: 0.85,
            upperTeeth: 0.25,
            lowerTeeth: 0.25,
            tongue: 0.45,
            lipPress: 0.0,
            dentalBite: 0.0,
          ),
        VisemeState.spreadSmile => const VisemePose(
            openY: 0.28,
            widthX: 0.96,
            roundness: 0.0,
            upperTeeth: 0.90,
            lowerTeeth: 0.70,
            tongue: 0.15,
            lipPress: 0.0,
            dentalBite: 0.0,
          ),
        VisemeState.openWide => const VisemePose(
            openY: 0.94,
            widthX: 0.78,
            roundness: 0.22,
            upperTeeth: 0.75,
            lowerTeeth: 0.65,
            tongue: 0.85,
            lipPress: 0.0,
            dentalBite: 0.0,
          ),
        VisemeState.labiodentalDental => const VisemePose(
            openY: 0.18,
            widthX: 0.80,
            roundness: 0.05,
            upperTeeth: 0.95,
            lowerTeeth: 0.0,
            tongue: 0.10,
            lipPress: 0.0,
            dentalBite: 1.0,
          ),
      };

  static VisemePose lerp(VisemePose a, VisemePose b, double t) => VisemePose(
        openY: lerpDouble(a.openY, b.openY, t)!,
        widthX: lerpDouble(a.widthX, b.widthX, t)!,
        roundness: lerpDouble(a.roundness, b.roundness, t)!,
        upperTeeth: lerpDouble(a.upperTeeth, b.upperTeeth, t)!,
        lowerTeeth: lerpDouble(a.lowerTeeth, b.lowerTeeth, t)!,
        tongue: lerpDouble(a.tongue, b.tongue, t)!,
        lipPress: lerpDouble(a.lipPress, b.lipPress, t)!,
        dentalBite: lerpDouble(a.dentalBite, b.dentalBite, t)!,
      );
}

/// Widget vectorial animado (`CustomPainter`) que representa de forma esquemática
/// e amigable os beizos, a boca e a apertura articulatoria sincronizada co audio
/// tanto a `1.0x` como en modo lento `0.7x`.
class MouthVisemeWidget extends StatefulWidget {
  final List<VisemeFrame> sequence;
  final bool isPlaying;
  final double playbackSpeed;
  final AppLanguage language;
  final double size;
  final int playToken;
  final VisemeState? forcedState;
  final ValueChanged<VisemeState>? onVisemeChanged;
  final bool showLabel;

  const MouthVisemeWidget({
    super.key,
    required this.sequence,
    required this.isPlaying,
    this.playbackSpeed = 1.0,
    this.language = AppLanguage.gl,
    this.size = 112,
    this.playToken = 0,
    this.forcedState,
    this.onVisemeChanged,
    this.showLabel = true,
  });

  @override
  State<MouthVisemeWidget> createState() => _MouthVisemeWidgetState();
}

class _MouthVisemeWidgetState extends State<MouthVisemeWidget>
    with SingleTickerProviderStateMixin {
  late final AnimationController _morph = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 95),
  );

  Timer? _stepTimer;
  int _stepIndex = -1;
  VisemeState _fromState = VisemeState.neutralClosed;
  VisemeState _activeState = VisemeState.neutralClosed;
  String _activePhoneme = '';

  @override
  void initState() {
    super.initState();
    _syncStateFromWidget(initial: true);
  }

  @override
  void didUpdateWidget(MouthVisemeWidget oldWidget) {
    super.didUpdateWidget(oldWidget);
    final seqChanged = oldWidget.sequence != widget.sequence;
    final tokenChanged = oldWidget.playToken != widget.playToken;
    final playingChanged = oldWidget.isPlaying != widget.isPlaying;
    final speedChanged = oldWidget.playbackSpeed != widget.playbackSpeed;
    final forcedChanged = oldWidget.forcedState != widget.forcedState;

    if (forcedChanged && widget.forcedState != null) {
      _cancelPlayback();
      _transitionTo(widget.forcedState!, '');
      return;
    }

    if (widget.isPlaying &&
        (playingChanged || tokenChanged || seqChanged || speedChanged)) {
      _startSequence();
    } else if (!widget.isPlaying && playingChanged) {
      _cancelPlayback();
      _transitionTo(VisemeState.neutralClosed, '');
    } else if (seqChanged && !widget.isPlaying) {
      _syncStateFromWidget(initial: false);
    }
  }

  void _syncStateFromWidget({required bool initial}) {
    if (widget.forcedState != null) {
      _activeState = widget.forcedState!;
      _fromState = _activeState;
      _morph.value = 1.0;
      return;
    }
    if (widget.isPlaying) {
      _startSequence();
    } else {
      _activeState = VisemeState.neutralClosed;
      _fromState = VisemeState.neutralClosed;
      _activePhoneme = '';
      if (initial) _morph.value = 1.0;
    }
  }

  void _startSequence() {
    _cancelPlayback();
    if (widget.sequence.isEmpty) {
      _transitionTo(VisemeState.neutralClosed, '');
      return;
    }
    _stepIndex = 0;
    _runStep(0);
  }

  void _runStep(int index) {
    if (!mounted) return;
    if (index >= widget.sequence.length) {
      _stepIndex = -1;
      _transitionTo(VisemeState.neutralClosed, '');
      return;
    }
    final frame = widget.sequence[index];
    _stepIndex = index;
    _transitionTo(frame.state, frame.phonemeHint);

    final stepMs = frame.durationForSpeed(widget.playbackSpeed);
    _stepTimer = Timer(Duration(milliseconds: stepMs), () {
      _runStep(index + 1);
    });
  }

  void _transitionTo(VisemeState next, String phoneme) {
    if (!mounted) return;
    final changed = _activeState != next || _activePhoneme != phoneme;
    setState(() {
      _fromState = _activeState;
      _activeState = next;
      _activePhoneme = phoneme;
    });
    if (changed) {
      widget.onVisemeChanged?.call(next);
    }
    if (movimientoQuieto(context)) {
      _morph.value = 1.0;
    } else {
      _morph.forward(from: 0.0);
    }
  }

  void _cancelPlayback() {
    _stepTimer?.cancel();
    _stepTimer = null;
    _stepIndex = -1;
  }

  @override
  void dispose() {
    _cancelPlayback();
    _morph.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final isGl = widget.language == AppLanguage.gl;
    final stateLabel = _activeState.label.resolve(widget.language);
    final caption = _activePhoneme.isNotEmpty
        ? '$_activePhoneme · $stateLabel'
        : stateLabel;
    final speedTag = widget.playbackSpeed < 0.9
        ? (isGl ? '0.7x amodo' : '0.7x lento')
        : '1.0x';

    return Semantics(
      label: isGl
          ? 'Guía visual de beizos: $caption'
          : 'Guía visual de labios: $caption',
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Container(
            width: widget.size,
            height: widget.size * 0.72,
            decoration: BoxDecoration(
              color: const Color(0xFFFFF8F3),
              borderRadius: BorderRadius.circular(AppTheme.radiusCard),
              border: Border.all(
                color: _stepIndex >= 0 ? context.acento : AppTheme.border,
                width: _stepIndex >= 0 ? 2 : 1,
              ),
            ),
            child: AnimatedBuilder(
              animation: _morph,
              builder: (context, _) {
                final t = Curves.easeOutCubic.transform(_morph.value);
                final pose = VisemePose.lerp(
                  VisemePose.forState(_fromState),
                  VisemePose.forState(_activeState),
                  t,
                );
                return CustomPaint(
                  painter: _MouthVisemePainter(
                    pose: pose,
                    accent: context.acento,
                    isActive: _stepIndex >= 0,
                  ),
                );
              },
            ),
          ),
          if (widget.showLabel) ...[
            const SizedBox(height: 6),
            Text(
              _stepIndex >= 0 ? '$caption ($speedTag)' : stateLabel,
              textAlign: TextAlign.center,
              style: const TextStyle(
                fontSize: 12.5,
                fontWeight: FontWeight.w700,
                color: AppTheme.textSecondary,
              ),
            ),
          ],
        ],
      ),
    );
  }
}

class _MouthVisemePainter extends CustomPainter {
  final VisemePose pose;
  final Color accent;
  final bool isActive;

  const _MouthVisemePainter({
    required this.pose,
    required this.accent,
    required this.isActive,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final cx = size.width / 2;
    final cy = size.height * 0.54;

    // Fondo facial suave (mejillas cálidas esquemáticas)
    final cheekPaint = Paint()
      ..color = const Color(0xFFFFDEC9).withValues(alpha: 0.72);
    canvas.drawCircle(
      Offset(size.width * 0.19, cy + size.height * 0.04),
      size.width * 0.09,
      cheekPaint,
    );
    canvas.drawCircle(
      Offset(size.width * 0.81, cy + size.height * 0.04),
      size.width * 0.09,
      cheekPaint,
    );

    // Pista sutil de la punta de la nariz arriba para situar los labios
    final nosePaint = Paint()
      ..color = const Color(0xFFD1A388)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.2
      ..strokeCap = StrokeCap.round;
    final nosePath = Path()
      ..moveTo(cx - size.width * 0.06, size.height * 0.18)
      ..quadraticBezierTo(
        cx,
        size.height * 0.24,
        cx + size.width * 0.06,
        size.height * 0.18,
      );
    canvas.drawPath(nosePath, nosePaint);

    final halfW = size.width * (0.14 + 0.21 * pose.widthX);
    final halfH = size.height * (0.02 + 0.24 * pose.openY);

    // Cavidad bucal interior
    final cavityPath =
        _buildMouthOpeningPath(cx, cy, halfW, halfH, pose.roundness);

    if (pose.openY > 0.03) {
      canvas.save();
      canvas.clipPath(cavityPath);
      canvas.drawRect(
        Rect.fromCenter(
          center: Offset(cx, cy),
          width: halfW * 2.4,
          height: halfH * 2.6,
        ),
        Paint()..color = const Color(0xFF5A1D24),
      );

      // Lengua redondeada
      if (pose.tongue > 0.05) {
        final tonguePaint = Paint()..color = const Color(0xFFF28B94);
        canvas.drawOval(
          Rect.fromCenter(
            center: Offset(cx, cy + halfH * (0.78 - 0.15 * pose.tongue)),
            width: halfW * 1.25,
            height: halfH * (0.75 + 0.25 * pose.tongue),
          ),
          tonguePaint,
        );
      }

      // Dientes superiores
      if (pose.upperTeeth > 0.05) {
        final teethH = halfH * 0.42 * pose.upperTeeth + 2.5;
        final teethRect = RRect.fromRectAndCorners(
          Rect.fromLTWH(
            cx - halfW * 0.72,
            cy - halfH,
            halfW * 1.44,
            teethH,
          ),
          bottomLeft: const Radius.circular(4),
          bottomRight: const Radius.circular(4),
        );
        canvas.drawRRect(teethRect, Paint()..color = Colors.white);
      }

      // Dientes inferiores
      if (pose.lowerTeeth > 0.05) {
        final teethH = halfH * 0.34 * pose.lowerTeeth + 2.0;
        final teethRect = RRect.fromRectAndCorners(
          Rect.fromLTWH(
            cx - halfW * 0.64,
            cy + halfH - teethH,
            halfW * 1.28,
            teethH,
          ),
          topLeft: const Radius.circular(4),
          topRight: const Radius.circular(4),
        );
        canvas.drawRRect(teethRect, Paint()..color = Colors.white);
      }
      canvas.restore();
    }

    // Labios coral suaves y bien definidos
    final lipThickness = size.height * (0.075 + 0.03 * pose.roundness);
    final lipFill = Paint()..color = const Color(0xFFE05D67);
    final lipOutline = Paint()
      ..color = const Color(0xFF8C2D36)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.0
      ..strokeJoin = StrokeJoin.round;

    // Labio superior con arco de Cupido
    final upperLip = Path()
      ..moveTo(cx - halfW, cy)
      ..quadraticBezierTo(
        cx - halfW * 0.45,
        cy - halfH - lipThickness * 1.15,
        cx,
        cy - halfH - lipThickness * 0.65,
      )
      ..quadraticBezierTo(
        cx + halfW * 0.45,
        cy - halfH - lipThickness * 1.15,
        cx + halfW,
        cy,
      )
      ..quadraticBezierTo(
        cx,
        cy - halfH * 0.95,
        cx - halfW,
        cy,
      )
      ..close();

    // Labio inferior
    final lowerLipOffset = pose.dentalBite * size.height * 0.03;
    final lowerLip = Path()
      ..moveTo(cx - halfW, cy)
      ..quadraticBezierTo(
        cx,
        cy + halfH * 0.95 + lowerLipOffset,
        cx + halfW,
        cy,
      )
      ..quadraticBezierTo(
        cx + halfW * 0.52,
        cy + halfH + lipThickness * 1.25 + lowerLipOffset,
        cx,
        cy + halfH + lipThickness * 1.3 + lowerLipOffset,
      )
      ..quadraticBezierTo(
        cx - halfW * 0.52,
        cy + halfH + lipThickness * 1.25 + lowerLipOffset,
        cx - halfW,
        cy,
      )
      ..close();

    canvas.drawPath(upperLip, lipFill);
    canvas.drawPath(lowerLip, lipFill);
    canvas.drawPath(upperLip, lipOutline);
    canvas.drawPath(lowerLip, lipOutline);

    // Línea de sellado bilabial en /p, b, m/
    if (pose.lipPress > 0.3) {
      final pressPaint = Paint()
        ..color = const Color(0xFF731E26).withValues(alpha: pose.lipPress)
        ..strokeWidth = 2.6
        ..strokeCap = StrokeCap.round;
      canvas.drawLine(
        Offset(cx - halfW * 0.88, cy),
        Offset(cx + halfW * 0.88, cy),
        pressPaint,
      );
    }

    // Dientes superiores apoyados sobre el labio inferior en /f, v, θ/
    if (pose.dentalBite > 0.4) {
      final biteRect = RRect.fromRectAndCorners(
        Rect.fromLTWH(
          cx - halfW * 0.58,
          cy - size.height * 0.01,
          halfW * 1.16,
          size.height * 0.075,
        ),
        bottomLeft: const Radius.circular(4),
        bottomRight: const Radius.circular(4),
      );
      canvas.drawRRect(biteRect, Paint()..color = Colors.white);
      canvas.drawRRect(
        biteRect,
        Paint()
          ..color = const Color(0xFF8C2D36)
          ..style = PaintingStyle.stroke
          ..strokeWidth = 1.4,
      );
    }

    // Indicador sutil de actividad sin parpadeos agresivos
    if (isActive) {
      final dotPaint = Paint()..color = accent;
      canvas.drawCircle(
        Offset(size.width - 10, 10),
        4,
        dotPaint,
      );
    }
  }

  Path _buildMouthOpeningPath(
    double cx,
    double cy,
    double halfW,
    double halfH,
    double roundness,
  ) {
    if (roundness > 0.65) {
      return Path()
        ..addOval(
          Rect.fromCenter(
            center: Offset(cx, cy),
            width: halfW * 1.75,
            height: halfH * 1.95,
          ),
        );
    }
    return Path()
      ..moveTo(cx - halfW, cy)
      ..quadraticBezierTo(cx, cy - halfH * 1.15, cx + halfW, cy)
      ..quadraticBezierTo(cx, cy + halfH * 1.15, cx - halfW, cy)
      ..close();
  }

  @override
  bool shouldRepaint(_MouthVisemePainter oldDelegate) =>
      oldDelegate.pose != pose ||
      oldDelegate.accent != accent ||
      oldDelegate.isActive != isActive;
}
