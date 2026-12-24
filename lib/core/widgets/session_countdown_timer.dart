import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../audio/offline_audio_service.dart';
import '../brand/lua_valeria.dart';
import '../brand/pixel_award.dart';
import '../localization/app_language.dart';
import '../theme/app_theme.dart';
import 'movimiento.dart';

/// Controlador do temporizador de peche de sesión (5 minutos / 300 segundos)
/// con extensión única opcional (+2 min / 120 segundos) e pausa automática.
class SessionCountdownController extends ChangeNotifier {
  static const String chimeAssetPath = 'assets/audio/session_chime.wav';

  final Duration initialDuration;
  final Duration extensionDuration;
  final VoidCallback? onExpired;

  Timer? _timer;
  int _remainingSeconds;
  int _totalSeconds;
  bool _isRunning = false;
  bool _isExpired = false;
  bool _hasUsedExtension = false;

  SessionCountdownController({
    this.initialDuration = const Duration(minutes: 5),
    this.extensionDuration = const Duration(minutes: 2),
    this.onExpired,
    bool autoStart = true,
  })  : _remainingSeconds = initialDuration.inSeconds,
        _totalSeconds = math.max(1, initialDuration.inSeconds) {
    if (autoStart) {
      start();
    }
  }

  int get remainingSeconds => _remainingSeconds;
  int get totalSeconds => _totalSeconds;
  bool get isRunning => _isRunning;
  bool get isPaused => !_isRunning && !_isExpired;
  bool get isExpired => _isExpired;
  bool get hasUsedExtension => _hasUsedExtension;

  double get progress =>
      (_remainingSeconds / math.max(1, _totalSeconds)).clamp(0.0, 1.0);

  String get formattedTime {
    final mins = (_remainingSeconds ~/ 60).toString().padLeft(2, '0');
    final secs = (_remainingSeconds % 60).toString().padLeft(2, '0');
    return '$mins:$secs';
  }

  void start() {
    if (_isExpired || _isRunning) return;
    _isRunning = true;
    _timer?.cancel();
    _timer = Timer.periodic(const Duration(seconds: 1), (_) => tick());
    notifyListeners();
  }

  void pause() {
    if (!_isRunning) return;
    _isRunning = false;
    _timer?.cancel();
    _timer = null;
    notifyListeners();
  }

  void resume() => start();

  void togglePause() {
    if (_isRunning) {
      pause();
    } else {
      resume();
    }
  }

  /// Avanza un segundo manualmente (útil en tests deterministas sen reloxo real).
  void tick() {
    if (!_isRunning || _isExpired) return;
    if (_remainingSeconds > 0) {
      _remainingSeconds--;
    }
    if (_remainingSeconds <= 0) {
      _remainingSeconds = 0;
      _isRunning = false;
      _isExpired = true;
      _timer?.cancel();
      _timer = null;
      notifyListeners();
      onExpired?.call();
      return;
    }
    notifyListeners();
  }

  /// Engade +2 min (unha única vez) para non cortar unha actividade a medias.
  bool extendOnce() {
    if (_hasUsedExtension) return false;
    final extra = extensionDuration.inSeconds;
    _hasUsedExtension = true;
    _remainingSeconds += extra;
    _totalSeconds = math.max(1, _remainingSeconds);
    _isExpired = false;
    start();
    return true;
  }

  @override
  void dispose() {
    _timer?.cancel();
    _timer = null;
    super.dispose();
  }
}

/// Temporizador discreto na cabeceira da sesión:
/// - Anel e barra vectorial progresiva (0 emojis).
/// - Pausable se a persoa adulta sae da pantalla ou preme o control.
/// - Ao chegar a `00:00`, reproduce un aviso sonoro suave offline e abre o
///   modal de peche con **«Terminar sesión y valorar»** e **«+2 min para acabar»**.
class SessionCountdownTimer extends StatefulWidget {
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final VoidCallback onFinishAndRate;
  final SessionCountdownController? controller;
  final bool compact;
  final String? finishLabel;

  const SessionCountdownTimer({
    super.key,
    required this.language,
    required this.onFinishAndRate,
    this.audioService,
    this.controller,
    this.compact = false,
    this.finishLabel,
  });

  @override
  State<SessionCountdownTimer> createState() => _SessionCountdownTimerState();
}

class _SessionCountdownTimerState extends State<SessionCountdownTimer>
    with WidgetsBindingObserver {
  late SessionCountdownController _controller;
  late bool _ownsController;
  bool _modalVisible = false;
  bool _pausedByLifecycle = false;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    _ownsController = widget.controller == null;
    _controller = widget.controller ??
        SessionCountdownController(
          initialDuration: const Duration(seconds: 300),
          extensionDuration: const Duration(seconds: 120),
          autoStart: true,
        );
    _controller.addListener(_onControllerChanged);
  }

  @override
  void didUpdateWidget(SessionCountdownTimer oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (!identical(oldWidget.controller, widget.controller)) {
      _controller.removeListener(_onControllerChanged);
      if (_ownsController) {
        _controller.dispose();
      }
      _ownsController = widget.controller == null;
      _controller = widget.controller ??
          SessionCountdownController(
            initialDuration: const Duration(seconds: 300),
            extensionDuration: const Duration(seconds: 120),
            autoStart: true,
          );
      _pausedByLifecycle = false;
      _controller.addListener(_onControllerChanged);
    }
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state == AppLifecycleState.paused ||
        state == AppLifecycleState.inactive ||
        state == AppLifecycleState.hidden) {
      if (_controller.isRunning) {
        _pausedByLifecycle = true;
        _controller.pause();
      }
    } else if (state == AppLifecycleState.resumed) {
      if (_pausedByLifecycle) {
        _pausedByLifecycle = false;
        _controller.resume();
      }
    }
  }

  void _togglePause() {
    _pausedByLifecycle = false;
    _controller.togglePause();
  }

  void _onControllerChanged() {
    if (!mounted) return;
    if (_controller.isExpired && !_modalVisible) {
      _handleExpired();
    }
    setState(() {});
  }

  Future<void> _soarAviso() async {
    final svc = widget.audioService;
    if (svc == null) return;
    try {
      if (svc.isPlaying) {
        await svc.stop();
      }
      await svc.playAsset(SessionCountdownController.chimeAssetPath);
    } catch (_) {}
  }

  Future<void> _handleExpired() async {
    _modalVisible = true;
    // Sin esperar al aviso sonoro: quien usa el reloj puede retirarlo de la
    // pantalla al cumplirse el tiempo, y el diálogo no llegaría a salir.
    unawaited(_soarAviso());
    await showDialog<void>(
      context: context,
      barrierDismissible: false,
      builder: (ctx) {
        final isGl = widget.language == AppLanguage.gl;
        final acento = Theme.of(ctx).colorScheme.primary;
        return Dialog(
          key: const Key('session_timeout_modal'),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(AppTheme.radiusCard),
          ),
          clipBehavior: Clip.antiAlias,
          child: Stack(
            children: [
              const Positioned.fill(
                child: Confeti(cores: coresCelebracion),
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(20, 20, 20, 18),
                child: SingleChildScrollView(
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Estrelas(
                        estrela: (t) => PixelAward(
                          glyph: AwardGlyph.star,
                          tier: AwardTier.gold,
                          size: t,
                        ),
                      ),
                      const SizedBox(height: 6),
                      const SaltoLua(
                        alEntrar: true,
                        child: LuaValeria(ancho: 84, cara: CaraLua.love),
                      ),
                      const SizedBox(height: 12),
                      Text(
                        isGl
                            ? 'Parabéns! Tempo cumprido'
                            : '¡Bravo! Tiempo cumplido',
                        textAlign: TextAlign.center,
                        style: const TextStyle(
                          fontFamily: AppTheme.fontTitulos,
                          fontSize: 21,
                          fontWeight: FontWeight.w900,
                          color: AppTheme.textPrimary,
                        ),
                      ),
                      const SizedBox(height: 8),
                      Text(
                        isGl
                            ? 'Completastes a sesión con Lúa. Celebrádeo xuntos e pechade con calma!'
                            : '¡Habéis completado la sesión con Lúa! Celebradlo juntos y cerrad con calma.',
                        textAlign: TextAlign.center,
                        style: const TextStyle(
                          fontSize: 15,
                          color: AppTheme.textSecondary,
                          height: 1.4,
                        ),
                      ),
                      const SizedBox(height: 18),
                      SizedBox(
                        width: double.infinity,
                        child: FilledButton.icon(
                          key: const Key('session_modal_finish'),
                          onPressed: () {
                            _modalVisible = false;
                            Navigator.of(ctx).pop();
                            widget.onFinishAndRate();
                          },
                          icon: const Icon(Icons.celebration_rounded, size: 20),
                          style: FilledButton.styleFrom(
                            backgroundColor: AppTheme.tinta,
                            foregroundColor: Colors.white,
                            minimumSize: const Size(
                                AppTheme.touchMin, AppTheme.touchMin),
                            padding: const EdgeInsets.symmetric(
                              horizontal: 16,
                              vertical: 12,
                            ),
                          ),
                          label: Text(
                            widget.finishLabel ??
                                (isGl
                                    ? 'Rematar sesión e valorar'
                                    : 'Terminar sesión y valorar'),
                            textAlign: TextAlign.center,
                            style: const TextStyle(
                              fontSize: 15,
                              fontWeight: FontWeight.w800,
                            ),
                          ),
                        ),
                      ),
                      if (!_controller.hasUsedExtension) ...[
                        const SizedBox(height: 10),
                        SizedBox(
                          width: double.infinity,
                          child: OutlinedButton(
                            key: const Key('session_modal_extend'),
                            onPressed: () {
                              _controller.extendOnce();
                              _modalVisible = false;
                              Navigator.of(ctx).pop();
                            },
                            style: OutlinedButton.styleFrom(
                              foregroundColor: acento,
                              side: BorderSide(color: acento),
                              minimumSize: const Size(
                                  AppTheme.touchMin, AppTheme.touchMin),
                              padding: const EdgeInsets.symmetric(
                                horizontal: 16,
                                vertical: 12,
                              ),
                            ),
                            child: Text(
                              isGl
                                  ? '+2 min para rematar'
                                  : '+2 min para acabar',
                              style: const TextStyle(
                                fontSize: 14,
                                fontWeight: FontWeight.w700,
                              ),
                            ),
                          ),
                        ),
                      ],
                    ],
                  ),
                ),
              ),
            ],
          ),
        );
      },
    );
    _modalVisible = false;
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    _controller.removeListener(_onControllerChanged);
    if (_ownsController) {
      _controller.dispose();
    }
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final isGl = widget.language == AppLanguage.gl;
    final acento = context.acento;
    final progress = _controller.progress;
    final quieto = movimientoQuieto(context);
    final phaseColor = _controller.isExpired
        ? AppTheme.successInk
        : (progress <= 0.30 ? AppTheme.warning : acento);
    final minsTotal = math.max(1, (_controller.totalSeconds / 60).round());
    final String statusLabel;
    if (_controller.isExpired) {
      statusLabel = isGl
          ? 'Tempo cumprido · A celebrar!'
          : 'Tiempo cumplido · ¡A celebrar!';
    } else if (_controller.isRunning && _controller.hasUsedExtension) {
      statusLabel =
          isGl ? 'Tempo extra · $minsTotal min' : 'Prórroga · $minsTotal min';
    } else if (_controller.isRunning && progress <= 0.30) {
      statusLabel =
          isGl ? 'Recta final · Xogo activo' : 'Recta final · Juego activo';
    } else if (_controller.isRunning) {
      statusLabel = widget.compact
          ? (isGl ? 'En xogo · $minsTotal min' : 'En juego · $minsTotal min')
          : (isGl
              ? 'Cápsula de $minsTotal min en curso'
              : 'Cápsula de $minsTotal min en curso');
    } else {
      statusLabel = widget.compact
          ? (isGl ? 'En pausa' : 'En pausa')
          : (isGl ? 'Temporizador en pausa' : 'Temporizador en pausa');
    }

    final animDuration =
        quieto ? Duration.zero : const Duration(milliseconds: 550);

    return Container(
      padding: EdgeInsets.symmetric(
        horizontal: widget.compact ? 10 : 12,
        vertical: widget.compact ? 4 : 8,
      ),
      decoration: BoxDecoration(
        color: Color.alphaBlend(phaseColor.withAlpha(14), Colors.white),
        borderRadius: BorderRadius.circular(AppTheme.radiusField),
        border: Border.all(color: phaseColor.withAlpha(75)),
      ),
      child: TweenAnimationBuilder<double>(
        tween: Tween<double>(end: progress),
        duration: animDuration,
        curve: Curves.easeOutCubic,
        builder: (context, animProgress, _) {
          if (widget.compact) {
            return Row(
              children: [
                SizedBox(
                  width: 26,
                  height: 26,
                  child: Stack(
                    alignment: Alignment.center,
                    children: [
                      CustomPaint(
                        size: const Size(26, 26),
                        painter: _CountdownRingPainter(
                          progress: animProgress,
                          color: phaseColor,
                        ),
                      ),
                      if (_controller.isExpired)
                        Icon(
                          Icons.celebration_rounded,
                          size: 13,
                          color: phaseColor,
                        ),
                    ],
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Row(
                        children: [
                          Text(
                            _controller.formattedTime,
                            key: const Key('session_timer_text'),
                            style: TextStyle(
                              fontSize: 15,
                              fontWeight: FontWeight.w900,
                              color: phaseColor,
                            ),
                          ),
                          const SizedBox(width: 8),
                          Flexible(
                            child: Text(
                              statusLabel,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: const TextStyle(
                                fontSize: 13,
                                fontWeight: FontWeight.w700,
                                color: AppTheme.textSecondary,
                              ),
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 5),
                      SizedBox(
                        width: double.infinity,
                        height: 7,
                        child: CustomPaint(
                          painter: _DynamicTimelinePainter(
                            progress: animProgress,
                            color: phaseColor,
                            milestones: minsTotal,
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
                IconButton(
                  key: const Key('session_timer_toggle'),
                  tooltip: _controller.isRunning
                      ? (isGl ? 'Pausar temporizador' : 'Pausar temporizador')
                      : (isGl
                          ? 'Continuar temporizador'
                          : 'Reanudar temporizador'),
                  onPressed: _togglePause,
                  constraints: const BoxConstraints(
                    minWidth: AppTheme.touchMin,
                    minHeight: AppTheme.touchMin,
                  ),
                  icon: Icon(
                    _controller.isRunning
                        ? Icons.pause_rounded
                        : Icons.play_arrow_rounded,
                    color: phaseColor,
                  ),
                ),
              ],
            );
          }
          return Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Row(
                children: [
                  SizedBox(
                    width: 28,
                    height: 28,
                    child: Stack(
                      alignment: Alignment.center,
                      children: [
                        CustomPaint(
                          size: const Size(28, 28),
                          painter: _CountdownRingPainter(
                            progress: animProgress,
                            color: phaseColor,
                          ),
                        ),
                        if (_controller.isExpired)
                          Icon(
                            Icons.celebration_rounded,
                            size: 14,
                            color: phaseColor,
                          ),
                      ],
                    ),
                  ),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          _controller.formattedTime,
                          key: const Key('session_timer_text'),
                          style: TextStyle(
                            fontSize: 16,
                            fontWeight: FontWeight.w800,
                            color: phaseColor,
                          ),
                        ),
                        Text(
                          statusLabel,
                          style: const TextStyle(
                            fontSize: 14,
                            fontWeight: FontWeight.w600,
                            color: AppTheme.textSecondary,
                          ),
                        ),
                      ],
                    ),
                  ),
                  IconButton(
                    key: const Key('session_timer_toggle'),
                    tooltip: _controller.isRunning
                        ? (isGl ? 'Pausar temporizador' : 'Pausar temporizador')
                        : (isGl
                            ? 'Continuar temporizador'
                            : 'Reanudar temporizador'),
                    onPressed: _togglePause,
                    constraints: const BoxConstraints(
                      minWidth: AppTheme.touchMin,
                      minHeight: AppTheme.touchMin,
                    ),
                    icon: Icon(
                      _controller.isRunning
                          ? Icons.pause_rounded
                          : Icons.play_arrow_rounded,
                      color: phaseColor,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 6),
              SizedBox(
                width: double.infinity,
                height: 8,
                child: CustomPaint(
                  painter: _DynamicTimelinePainter(
                    progress: animProgress,
                    color: phaseColor,
                    milestones: minsTotal,
                  ),
                ),
              ),
            ],
          );
        },
      ),
    );
  }
}

class _CountdownRingPainter extends CustomPainter {
  final double progress;
  final Color color;

  const _CountdownRingPainter({
    required this.progress,
    required this.color,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final center = Offset(size.width / 2, size.height / 2);
    final radius = math.min(size.width, size.height) / 2 - 2.5;
    canvas.drawCircle(
      center,
      radius,
      Paint()
        ..color = color.withValues(alpha: 0.20)
        ..style = PaintingStyle.stroke
        ..strokeWidth = 3.2,
    );
    canvas.drawArc(
      Rect.fromCircle(center: center, radius: radius),
      -math.pi / 2,
      math.pi * 2 * progress.clamp(0.0, 1.0),
      false,
      Paint()
        ..color = color
        ..style = PaintingStyle.stroke
        ..strokeWidth = 3.2
        ..strokeCap = StrokeCap.round,
    );
  }

  @override
  bool shouldRepaint(_CountdownRingPainter oldDelegate) =>
      oldDelegate.progress != progress || oldDelegate.color != color;
}

class _DynamicTimelinePainter extends CustomPainter {
  final double progress;
  final Color color;
  final int milestones;

  const _DynamicTimelinePainter({
    required this.progress,
    required this.color,
    required this.milestones,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final p = progress.clamp(0.0, 1.0);
    final barHeight = math.min(size.height * 0.68, 5.5);
    final top = (size.height - barHeight) / 2;
    final radius = Radius.circular(barHeight / 2);
    final trackRect = RRect.fromRectAndRadius(
      Rect.fromLTWH(0, top, size.width, barHeight),
      radius,
    );
    canvas.drawRRect(
      trackRect,
      Paint()..color = color.withValues(alpha: 0.16),
    );
    if (p > 0) {
      final fillWidth = math.max(barHeight, size.width * p);
      final fillRect = RRect.fromRectAndRadius(
        Rect.fromLTWH(0, top, math.min(size.width, fillWidth), barHeight),
        radius,
      );
      canvas.drawRRect(
        fillRect,
        Paint()..color = color,
      );
      final headX = math.min(
        size.width - barHeight / 2,
        math.max(barHeight / 2, size.width * p),
      );
      canvas.drawCircle(
        Offset(headX, size.height / 2),
        size.height * 0.45,
        Paint()..color = Colors.white,
      );
      canvas.drawCircle(
        Offset(headX, size.height / 2),
        size.height * 0.34,
        Paint()..color = color,
      );
    }
    if (milestones > 1 && milestones <= 7) {
      for (var i = 1; i < milestones; i++) {
        final tickX = size.width * (i / milestones);
        canvas.drawCircle(
          Offset(tickX, size.height / 2),
          1.4,
          Paint()..color = Colors.white.withValues(alpha: 0.75),
        );
      }
    }
  }

  @override
  bool shouldRepaint(_DynamicTimelinePainter oldDelegate) =>
      oldDelegate.progress != progress ||
      oldDelegate.color != color ||
      oldDelegate.milestones != milestones;
}
