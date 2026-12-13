import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../audio/offline_audio_service.dart';
import '../localization/app_language.dart';
import '../theme/app_theme.dart';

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
    _totalSeconds = math.max(_totalSeconds, _remainingSeconds);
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

  const SessionCountdownTimer({
    super.key,
    required this.language,
    required this.onFinishAndRate,
    this.audioService,
    this.controller,
  });

  @override
  State<SessionCountdownTimer> createState() => _SessionCountdownTimerState();
}

class _SessionCountdownTimerState extends State<SessionCountdownTimer>
    with WidgetsBindingObserver {
  late final SessionCountdownController _controller;
  late final bool _ownsController;
  bool _modalVisible = false;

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
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state == AppLifecycleState.paused ||
        state == AppLifecycleState.inactive ||
        state == AppLifecycleState.hidden) {
      _controller.pause();
    }
  }

  void _onControllerChanged() {
    if (!mounted) return;
    if (_controller.isExpired && !_modalVisible) {
      _handleExpired();
    }
    setState(() {});
  }

  Future<void> _handleExpired() async {
    _modalVisible = true;
    final svc = widget.audioService;
    if (svc != null) {
      try {
        if (svc.isPlaying) {
          await svc.stop();
        }
        await svc.playAsset(SessionCountdownController.chimeAssetPath);
      } catch (_) {}
    }
    if (!mounted) return;
    await showDialog<void>(
      context: context,
      barrierDismissible: false,
      builder: (ctx) {
        final isGl = widget.language == AppLanguage.gl;
        final acento = Theme.of(ctx).colorScheme.primary;
        return AlertDialog(
          key: const Key('session_timeout_modal'),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(AppTheme.radiusCard),
          ),
          title: Text(
            isGl ? 'Tempo da micro-cápsula' : 'Tiempo de la micro-cápsula',
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 20,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          content: Text(
            isGl
                ? 'Pasaron os minutos desta cápsula. É un bo momento para pechar con calma e valorar como foi.'
                : 'Han pasado los minutos de esta cápsula. Es buen momento para cerrar con calma y valorar cómo fue.',
            style: const TextStyle(
              fontSize: 15,
              color: AppTheme.textSecondary,
              height: 1.4,
            ),
          ),
          actions: [
            if (!_controller.hasUsedExtension)
              OutlinedButton(
                key: const Key('session_modal_extend'),
                onPressed: () {
                  _controller.extendOnce();
                  _modalVisible = false;
                  Navigator.of(ctx).pop();
                },
                style: OutlinedButton.styleFrom(
                  foregroundColor: acento,
                  side: BorderSide(color: acento),
                  minimumSize: const Size(AppTheme.touchMin, AppTheme.touchMin),
                ),
                child: Text(
                  isGl ? '+2 min para rematar' : '+2 min para acabar',
                  style: const TextStyle(fontWeight: FontWeight.w700),
                ),
              ),
            FilledButton(
              key: const Key('session_modal_finish'),
              onPressed: () {
                _modalVisible = false;
                Navigator.of(ctx).pop();
                widget.onFinishAndRate();
              },
              style: FilledButton.styleFrom(
                backgroundColor: acento,
                foregroundColor: Colors.white,
                minimumSize: const Size(AppTheme.touchMin, AppTheme.touchMin),
              ),
              child: Text(
                isGl ? 'Rematar sesión e valorar' : 'Terminar sesión y valorar',
                style: const TextStyle(fontWeight: FontWeight.w800),
              ),
            ),
          ],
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

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
      decoration: BoxDecoration(
        color: Color.alphaBlend(acento.withAlpha(14), Colors.white),
        borderRadius: BorderRadius.circular(AppTheme.radiusField),
        border: Border.all(color: acento.withAlpha(70)),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Row(
            children: [
              SizedBox(
                width: 28,
                height: 28,
                child: CustomPaint(
                  painter: _CountdownRingPainter(
                    progress: progress,
                    color: acento,
                  ),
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
                        color: acento,
                      ),
                    ),
                    Text(
                      _controller.isRunning
                          ? (isGl
                              ? 'Cápsula de 5 min en curso'
                              : 'Cápsula de 5 min en curso')
                          : (isGl
                              ? 'Temporizador en pausa'
                              : 'Temporizador en pausa'),
                      style: const TextStyle(
                        fontSize: 12.5,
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
                onPressed: _controller.togglePause,
                constraints: const BoxConstraints(
                  minWidth: AppTheme.touchMin,
                  minHeight: AppTheme.touchMin,
                ),
                icon: Icon(
                  _controller.isRunning
                      ? Icons.pause_rounded
                      : Icons.play_arrow_rounded,
                  color: acento,
                ),
              ),
            ],
          ),
          const SizedBox(height: 6),
          ClipRRect(
            borderRadius: BorderRadius.circular(4),
            child: LinearProgressIndicator(
              value: progress,
              minHeight: 5,
              backgroundColor: Colors.white,
              color: acento,
            ),
          ),
        ],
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
