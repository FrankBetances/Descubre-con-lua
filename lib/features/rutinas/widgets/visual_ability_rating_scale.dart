import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/storage/ability_rating_store.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/movimiento.dart';
import '../../criancas/textos_rexistro.dart';

enum _LuaDimension { comprehension, repetition }

/// Escala visual independiente de 4 niveis con ilustracións vectoriais propias
/// de Lúa (sen texto denso e sen emojis do sistema) para que a persoa adulta
/// valore ao peche de cada cápsula:
/// - **Dimensión 1 · Comprensión**: *¿Cómo lo entiende?* / *Como o entende?*
/// - **Dimensión 2 · Repetición y Expresión**: *¿Cómo lo repite o lo dice?* / *Como o repite ou o di?*
///
/// Ao confirmar niveis >= 3 en repetición/expresión, dispara a animación
/// vectorial de felicitación e recompensa de Lúa.
class VisualAbilityRatingScale extends StatefulWidget {
  final AppLanguage language;
  final List<String> words;
  final String capsuleId;
  final AbilityRatingStore? store;
  final DateTime? now;
  final void Function(int comprehension, int repetition)? onSubmitted;

  const VisualAbilityRatingScale({
    super.key,
    required this.language,
    required this.words,
    required this.capsuleId,
    this.store,
    this.now,
    this.onSubmitted,
  });

  @override
  State<VisualAbilityRatingScale> createState() =>
      _VisualAbilityRatingScaleState();
}

class _VisualAbilityRatingScaleState extends State<VisualAbilityRatingScale> {
  int? _comprehension;
  int? _repetition;
  bool _confirmed = false;
  bool _showCelebration = false;

  static const _comprehensionLabels = <LocalizedString>[
    LocalizedString(gl: 'Con xesto ou axuda', es: 'Con gesto o ayuda'),
    LocalizedString(
      gl: 'Sinálao ou fai o xesto',
      es: 'Lo señala o hace el gesto',
    ),
    LocalizedString(gl: 'Enténdeo só', es: 'Lo entiende solo'),
  ];

  static const _repetitionLabels = <LocalizedString>[
    LocalizedString(gl: 'Aínda en silencio', es: 'Aún en silencio'),
    LocalizedString(gl: 'Intenta o son', es: 'Intenta el sonido'),
    LocalizedString(
      gl: 'Repíteo tras o adulto',
      es: 'Lo repite tras el adulto',
    ),
    LocalizedString(gl: 'Dío só', es: 'Lo dice solo'),
  ];

  Future<void> _confirm() async {
    final comp = _comprehension ?? 2;
    final rep = _repetition ?? 2;

    if (widget.store case final s?) {
      await s.saveRating(
        capsuleId: widget.capsuleId,
        words: widget.words,
        comprehension: comp,
        repetition: rep,
        day: widget.now,
      );
    }

    if (!mounted) return;
    setState(() {
      _confirmed = true;
      _showCelebration = rep >= 3;
    });
    widget.onSubmitted?.call(comp, rep);
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;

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
            isGl ? 'PECHE DA CÁPSULA' : 'CIERRE DE LA CÁPSULA',
            style: TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.7,
              color: acento,
            ),
          ),
          const SizedBox(height: 6),
          Text(
            isGl ? 'Como o entende?' : '¿Cómo lo entiende?',
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 19,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 10),
          // El primer nivel se llama como en el registro.
          ConTextosRexistro(
            language: lang,
            builder: (context, t) => _RatingLevelGrid(
              dimension: _LuaDimension.comprehension,
              labels: [
                LocalizedString(gl: t('aindaNon'), es: t('aindaNon')),
                ..._comprehensionLabels,
              ],
              selectedLevel: _comprehension,
              language: lang,
              keyPrefix: 'rating_comprehension',
              onSelect: (lvl) => setState(() {
                _comprehension = lvl;
                _confirmed = false;
              }),
            ),
          ),
          const SizedBox(height: 18),
          Text(
            isGl ? 'Como o repite ou o di?' : '¿Cómo lo repite o lo dice?',
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 19,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 10),
          _RatingLevelGrid(
            dimension: _LuaDimension.repetition,
            labels: _repetitionLabels,
            selectedLevel: _repetition,
            language: lang,
            keyPrefix: 'rating_repetition',
            onSelect: (lvl) => setState(() {
              _repetition = lvl;
              _confirmed = false;
            }),
          ),
          const SizedBox(height: 16),
          Semantics(
            button: true,
            label: isGl ? 'Gardar valoración' : 'Guardar valoración',
            child: FilledButton.icon(
              key: const Key('rating_confirm'),
              onPressed: (_comprehension != null && _repetition != null)
                  ? _confirm
                  : null,
              style: FilledButton.styleFrom(
                backgroundColor: AppTheme.tinta,
                foregroundColor: Colors.white,
                minimumSize: const Size(double.infinity, AppTheme.touchMin),
              ),
              icon: const Icon(Icons.check_rounded),
              label: Text(
                isGl ? 'Gardar valoración' : 'Guardar valoración',
                style: const TextStyle(
                  fontSize: 15.5,
                  fontWeight: FontWeight.w800,
                ),
              ),
            ),
          ),
          if (_confirmed && _showCelebration) ...[
            const SizedBox(height: 16),
            _LuaRewardCelebration(
              key: const Key('lua_celebration_reward'),
              language: lang,
            ),
          ] else if (_confirmed) ...[
            const SizedBox(height: 12),
            Container(
              key: const Key('rating_saved_notice'),
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: AppTheme.primaryLight,
                borderRadius: BorderRadius.circular(AppTheme.radiusField),
                border: Border.all(color: AppTheme.borderActive),
              ),
              child: Text(
                isGl
                    ? 'Valoración gardada en local. Seguiremos xogando sen présa.'
                    : 'Valoración guardada en local. Seguiremos jugando sin prisa.',
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.textPrimary,
                ),
              ),
            ),
          ],
        ],
      ),
    );
  }
}

class _RatingLevelGrid extends StatelessWidget {
  final _LuaDimension dimension;
  final List<LocalizedString> labels;
  final int? selectedLevel;
  final AppLanguage language;
  final String keyPrefix;
  final ValueChanged<int> onSelect;

  const _RatingLevelGrid({
    required this.dimension,
    required this.labels,
    required this.selectedLevel,
    required this.language,
    required this.keyPrefix,
    required this.onSelect,
  });

  @override
  Widget build(BuildContext context) {
    final acento = context.acento;
    return LayoutBuilder(
      builder: (context, constraints) {
        final twoCols = constraints.maxWidth >= 280;
        final itemWidth =
            twoCols ? (constraints.maxWidth - 10) / 2 : constraints.maxWidth;
        return Wrap(
          spacing: 10,
          runSpacing: 10,
          children: [
            for (var i = 0; i < 4; i++)
              SizedBox(
                width: itemWidth,
                child: _LuaRatingTile(
                  key: ValueKey('${keyPrefix}_${i + 1}'),
                  dimension: dimension,
                  level: i + 1,
                  label: labels[i].resolve(language),
                  selected: selectedLevel == i + 1,
                  accent: acento,
                  onTap: () => onSelect(i + 1),
                ),
              ),
          ],
        );
      },
    );
  }
}

class _LuaRatingTile extends StatelessWidget {
  final _LuaDimension dimension;
  final int level;
  final String label;
  final bool selected;
  final Color accent;
  final VoidCallback onTap;

  const _LuaRatingTile({
    super.key,
    required this.dimension,
    required this.level,
    required this.label,
    required this.selected,
    required this.accent,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      selected: selected,
      label: 'Nivel $level: $label',
      child: Material(
        color: selected
            ? Color.alphaBlend(accent.withAlpha(24), Colors.white)
            : AppTheme.pageBg,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(AppTheme.radiusField),
          side: BorderSide(
            color: selected ? accent : AppTheme.border,
            width: selected ? 2.2 : 1,
          ),
        ),
        child: InkWell(
          onTap: onTap,
          borderRadius: BorderRadius.circular(AppTheme.radiusField),
          child: Container(
            constraints: const BoxConstraints(minHeight: 88),
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 10),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                SizedBox(
                  width: 56,
                  height: 48,
                  child: CustomPaint(
                    painter: _LuaPosePainter(
                      dimension: dimension,
                      level: level,
                      accent: accent,
                    ),
                  ),
                ),
                const SizedBox(height: 6),
                Text(
                  label,
                  textAlign: TextAlign.center,
                  style: TextStyle(
                    fontSize: 13.5,
                    fontWeight: selected ? FontWeight.w800 : FontWeight.w700,
                    color: selected ? accent : AppTheme.textPrimary,
                    height: 1.2,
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

/// Animación vectorial propia (CustomPainter) de felicitación e recompensa de Lúa.
class _LuaRewardCelebration extends StatefulWidget {
  final AppLanguage language;

  const _LuaRewardCelebration({super.key, required this.language});

  @override
  State<_LuaRewardCelebration> createState() => _LuaRewardCelebrationState();
}

class _LuaRewardCelebrationState extends State<_LuaRewardCelebration>
    with SingleTickerProviderStateMixin {
  late final AnimationController _controller = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1100),
  );

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (movimientoQuieto(context)) {
      _controller.value = 1.0;
    } else if (_controller.value == 0.0 && !_controller.isAnimating) {
      _controller.forward();
    }
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final isGl = widget.language == AppLanguage.gl;
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: AppTheme.successBg,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: AppTheme.successInk, width: 1.5),
      ),
      child: Column(
        children: [
          SizedBox(
            width: 140,
            height: 92,
            child: AnimatedBuilder(
              animation: _controller,
              builder: (context, _) => CustomPaint(
                painter: _LuaCelebrationPainter(
                  progress: Curves.easeOutBack
                      .transform(_controller.value)
                      .clamp(0.0, 1.2),
                ),
              ),
            ),
          ),
          const SizedBox(height: 8),
          Text(
            isGl
                ? 'Bravo! Lúa celebra este gran paso en inglés.'
                : '¡Bravo! Lúa celebra este gran paso en inglés.',
            textAlign: TextAlign.center,
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 17,
              fontWeight: FontWeight.w800,
              color: AppTheme.successInk,
            ),
          ),
        ],
      ),
    );
  }
}

/// Debuxo vectorial propio de Lúa nos 4 estados de cada dimensión (cero emojis).
class _LuaPosePainter extends CustomPainter {
  final _LuaDimension dimension;
  final int level;
  final Color accent;

  const _LuaPosePainter({
    required this.dimension,
    required this.level,
    required this.accent,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;
    final cx = w * 0.5;
    final cy = h * 0.56;
    final r = math.min(w, h) * 0.34;

    canvas.save();
    if (dimension == _LuaDimension.comprehension && level == 1) {
      canvas.translate(cx, cy);
      canvas.rotate(-0.12);
      canvas.translate(-cx, -cy);
    }

    // Orellas triangulares de Lúa
    final fur = Paint()..color = const Color(0xFF334155);
    final innerEar = Paint()..color = const Color(0xFFFDA4AF);

    void drawEar(double dir) {
      final path = Path()
        ..moveTo(cx + dir * r * 0.35, cy - r * 0.72)
        ..lineTo(cx + dir * r * 0.92, cy - r * 1.22)
        ..lineTo(cx + dir * r * 0.92, cy - r * 0.28)
        ..close();
      canvas.drawPath(path, fur);
      final inner = Path()
        ..moveTo(cx + dir * r * 0.48, cy - r * 0.70)
        ..lineTo(cx + dir * r * 0.80, cy - r * 1.02)
        ..lineTo(cx + dir * r * 0.80, cy - r * 0.42)
        ..close();
      canvas.drawPath(inner, innerEar);
    }

    drawEar(-1);
    drawEar(1);

    // Cabeza de Lúa
    canvas.drawOval(
      Rect.fromCenter(center: Offset(cx, cy), width: r * 2.1, height: r * 1.85),
      fur,
    );

    // Ollos turquesa ou arcos alegres no nivel 4
    final eyePaint = Paint()..color = const Color(0xFF00C4BE);
    if (level == 4) {
      final happyEye = Paint()
        ..color = const Color(0xFF00C4BE)
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2.2
        ..strokeCap = StrokeCap.round;
      canvas.drawArc(
        Rect.fromCenter(
          center: Offset(cx - r * 0.42, cy - r * 0.12),
          width: r * 0.45,
          height: r * 0.34,
        ),
        math.pi,
        math.pi,
        false,
        happyEye,
      );
      canvas.drawArc(
        Rect.fromCenter(
          center: Offset(cx + r * 0.42, cy - r * 0.12),
          width: r * 0.45,
          height: r * 0.34,
        ),
        math.pi,
        math.pi,
        false,
        happyEye,
      );
    } else {
      final lookShift = (dimension == _LuaDimension.comprehension && level == 2)
          ? r * 0.12
          : 0.0;
      canvas.drawCircle(
        Offset(cx - r * 0.40 + lookShift, cy - r * 0.12),
        r * 0.17,
        eyePaint,
      );
      canvas.drawCircle(
        Offset(cx + r * 0.40 + lookShift, cy - r * 0.12),
        r * 0.17,
        eyePaint,
      );
    }

    // Nariz rosa
    canvas.drawCircle(
      Offset(cx, cy + r * 0.12),
      r * 0.11,
      Paint()..color = const Color(0xFFF472B6),
    );

    // Boca segundo nivel de expresión
    final mouthPaint = Paint()
      ..color = Colors.white
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.6
      ..strokeCap = StrokeCap.round;
    if (dimension == _LuaDimension.repetition && level == 2) {
      canvas.drawCircle(
        Offset(cx, cy + r * 0.38),
        r * 0.15,
        Paint()..color = const Color(0xFFFDA4AF),
      );
    } else if (level >= 3) {
      canvas.drawArc(
        Rect.fromCenter(
          center: Offset(cx, cy + r * 0.30),
          width: r * 0.50,
          height: r * 0.28,
        ),
        0.1,
        math.pi - 0.2,
        false,
        mouthPaint,
      );
    } else {
      canvas.drawLine(
        Offset(cx - r * 0.18, cy + r * 0.35),
        Offset(cx + r * 0.18, cy + r * 0.35),
        mouthPaint,
      );
    }
    canvas.restore();

    // Trazos distintivos de cada nivel e dimensión
    final indicator = Paint()
      ..color = accent
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.0
      ..strokeCap = StrokeCap.round;

    if (dimension == _LuaDimension.comprehension) {
      if (level == 1) {
        // Puntos suspensivos de reflexión
        for (var i = 0; i < 3; i++) {
          canvas.drawCircle(
            Offset(w * 0.80 + i * 4.0, h * (0.28 - i * 0.05)),
            1.8,
            Paint()..color = accent,
          );
        }
      } else if (level == 2) {
        // Pista lateral (frecha suave)
        canvas.drawLine(
          Offset(w * 0.78, h * 0.34),
          Offset(w * 0.92, h * 0.34),
          indicator,
        );
        canvas.drawLine(
          Offset(w * 0.86, h * 0.26),
          Offset(w * 0.92, h * 0.34),
          indicator,
        );
      } else if (level == 3) {
        // Pata sinalando
        canvas.drawLine(
          Offset(w * 0.74, h * 0.72),
          Offset(w * 0.92, h * 0.56),
          Paint()
            ..color = const Color(0xFF334155)
            ..strokeWidth = 3.2
            ..strokeCap = StrokeCap.round,
        );
      } else if (level == 4) {
        // Brillos de comprensión autónoma
        _drawMiniStar(
            canvas, Offset(w * 0.15, h * 0.24), 5, const Color(0xFFFACC15));
        _drawMiniStar(
            canvas, Offset(w * 0.85, h * 0.24), 5, const Color(0xFFFACC15));
      }
    } else {
      if (level == 1) {
        // Onda entrante (escoita en silencio)
        canvas.drawArc(
          Rect.fromCenter(
              center: Offset(w * 0.16, h * 0.45), width: 10, height: 18),
          -0.9,
          1.8,
          false,
          indicator,
        );
      } else if (level == 2) {
        // Primeiro son suave
        canvas.drawCircle(
          Offset(w * 0.82, h * 0.62),
          2.6,
          Paint()..color = accent,
        );
      } else if (level == 3) {
        // Ondas sonoras de eco
        canvas.drawArc(
          Rect.fromCenter(
              center: Offset(w * 0.78, h * 0.52), width: 10, height: 14),
          -0.8,
          1.6,
          false,
          indicator,
        );
        canvas.drawArc(
          Rect.fromCenter(
              center: Offset(w * 0.82, h * 0.52), width: 18, height: 22),
          -0.8,
          1.6,
          false,
          indicator,
        );
      } else if (level == 4) {
        // Estrella de logro
        _drawMiniStar(
            canvas, Offset(w * 0.84, h * 0.26), 6.5, const Color(0xFFFACC15));
      }
    }
  }

  void _drawMiniStar(Canvas canvas, Offset c, double radius, Color color) {
    final path = Path();
    for (var i = 0; i < 10; i++) {
      final angle = -math.pi / 2 + i * math.pi / 5;
      final r = i.isEven ? radius : radius * 0.45;
      final pt = Offset(c.dx + r * math.cos(angle), c.dy + r * math.sin(angle));
      if (i == 0) {
        path.moveTo(pt.dx, pt.dy);
      } else {
        path.lineTo(pt.dx, pt.dy);
      }
    }
    path.close();
    canvas.drawPath(path, Paint()..color = color);
  }

  @override
  bool shouldRepaint(_LuaPosePainter oldDelegate) =>
      oldDelegate.dimension != dimension ||
      oldDelegate.level != level ||
      oldDelegate.accent != accent;
}

class _LuaCelebrationPainter extends CustomPainter {
  final double progress;

  const _LuaCelebrationPainter({required this.progress});

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;
    final jump = -8.0 * math.sin(math.pi * progress.clamp(0.0, 1.0));

    // Estrelas vectoriais ao redor
    final starOffsets = [
      Offset(w * 0.16, h * 0.30),
      Offset(w * 0.50, h * 0.12),
      Offset(w * 0.84, h * 0.30),
    ];
    for (var i = 0; i < starOffsets.length; i++) {
      final s = 6.0 + 3.0 * progress.clamp(0.0, 1.0);
      _paintStar(
        canvas,
        starOffsets[i],
        s,
        i == 1 ? const Color(0xFFFACC15) : const Color(0xFF00C4BE),
      );
    }

    // Lúa central saltando feliz
    canvas.save();
    canvas.translate(0, jump);
    const _LuaPosePainter(
      dimension: _LuaDimension.repetition,
      level: 4,
      accent: Color(0xFF047857),
    ).paint(canvas, Size(w, h));
    canvas.restore();
  }

  void _paintStar(Canvas canvas, Offset c, double radius, Color color) {
    final path = Path();
    for (var i = 0; i < 10; i++) {
      final angle = -math.pi / 2 + i * math.pi / 5;
      final r = i.isEven ? radius : radius * 0.45;
      final pt = Offset(c.dx + r * math.cos(angle), c.dy + r * math.sin(angle));
      if (i == 0) {
        path.moveTo(pt.dx, pt.dy);
      } else {
        path.lineTo(pt.dx, pt.dy);
      }
    }
    path.close();
    canvas.drawPath(path, Paint()..color = color);
  }

  @override
  bool shouldRepaint(_LuaCelebrationPainter oldDelegate) =>
      oldDelegate.progress != progress;
}
