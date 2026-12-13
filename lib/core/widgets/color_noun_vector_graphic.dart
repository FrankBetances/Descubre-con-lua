import 'package:flutter/material.dart';

/// Ilustración vectorial propia (`CustomPainter`) de obxectos pintados cunha
/// cor concreta para os retos de cores illadas (2-3 anos) e sintagmas
/// `Cor + Substantivo` (3-4+ anos: `red balloon`, `blue balloon`, `red hat`,
/// `black hat`). Sen emojis do sistema.
class ColorNounVectorGraphic extends StatelessWidget {
  final String colorKey;
  final String nounKey;
  final double size;

  const ColorNounVectorGraphic({
    super.key,
    required this.colorKey,
    required this.nounKey,
    this.size = 120,
  });

  static Color resolveColor(String key) => switch (key.toLowerCase().trim()) {
        'red' => const Color(0xFFE11D48),
        'blue' => const Color(0xFF2563EB),
        'yellow' => const Color(0xFFFACC15),
        'green' => const Color(0xFF16A34A),
        'black' => const Color(0xFF1E293B),
        'orange' => const Color(0xFFF97316),
        _ => const Color(0xFF00C4BE),
      };

  static Color resolveStroke(String key) => switch (key.toLowerCase().trim()) {
        'red' => const Color(0xFF881337),
        'blue' => const Color(0xFF1E3A8A),
        'yellow' => const Color(0xFFA16207),
        'green' => const Color(0xFF14532D),
        'black' => const Color(0xFF020617),
        'orange' => const Color(0xFF9A3412),
        _ => const Color(0xFF0F766E),
      };

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: size,
      height: size,
      child: CustomPaint(
        painter: _ColorNounPainter(
          fillColor: resolveColor(colorKey),
          strokeColor: resolveStroke(colorKey),
          nounKey: nounKey.toLowerCase().trim(),
        ),
      ),
    );
  }
}

class _ColorNounPainter extends CustomPainter {
  final Color fillColor;
  final Color strokeColor;
  final String nounKey;

  const _ColorNounPainter({
    required this.fillColor,
    required this.strokeColor,
    required this.nounKey,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;

    // Fondo circular suave de contraste
    canvas.drawCircle(
      Offset(w / 2, h / 2),
      w * 0.46,
      Paint()..color = const Color(0xFFF1F5F9),
    );

    final fill = Paint()..color = fillColor;
    final stroke = Paint()
      ..color = strokeColor
      ..style = PaintingStyle.stroke
      ..strokeWidth = w * 0.032
      ..strokeJoin = StrokeJoin.round
      ..strokeCap = StrokeCap.round;

    switch (nounKey) {
      case 'balloon':
        // Corda ondulada
        final stringPath = Path()
          ..moveTo(w * 0.50, h * 0.68)
          ..quadraticBezierTo(w * 0.44, h * 0.78, w * 0.52, h * 0.85)
          ..quadraticBezierTo(w * 0.56, h * 0.90, w * 0.48, h * 0.95);
        canvas.drawPath(
          stringPath,
          Paint()
            ..color = const Color(0xFF64748B)
            ..style = PaintingStyle.stroke
            ..strokeWidth = w * 0.025
            ..strokeCap = StrokeCap.round,
        );
        // Nó do globo
        final knot = Path()
          ..moveTo(w * 0.46, h * 0.68)
          ..lineTo(w * 0.54, h * 0.68)
          ..lineTo(w * 0.50, h * 0.62)
          ..close();
        canvas.drawPath(knot, fill);
        canvas.drawPath(knot, stroke);
        // Corpo ovalado do globo
        final oval = Rect.fromCenter(
          center: Offset(w * 0.50, h * 0.39),
          width: w * 0.48,
          height: h * 0.54,
        );
        canvas.drawOval(oval, fill);
        canvas.drawOval(oval, stroke);
        // Brillo especular
        canvas.drawOval(
          Rect.fromCenter(
            center: Offset(w * 0.40, h * 0.28),
            width: w * 0.10,
            height: h * 0.16,
          ),
          Paint()..color = Colors.white.withValues(alpha: 0.45),
        );
      case 'hat':
        // Pompón superior
        canvas.drawCircle(
          Offset(w * 0.50, h * 0.22),
          w * 0.075,
          Paint()..color = fillColor.withValues(alpha: 0.85),
        );
        canvas.drawCircle(Offset(w * 0.50, h * 0.22), w * 0.075, stroke);
        // Copa do gorro
        final dome = Path()
          ..moveTo(w * 0.24, h * 0.64)
          ..quadraticBezierTo(w * 0.25, h * 0.25, w * 0.50, h * 0.25)
          ..quadraticBezierTo(w * 0.75, h * 0.25, w * 0.76, h * 0.64)
          ..close();
        canvas.drawPath(dome, fill);
        canvas.drawPath(dome, stroke);
        // Ala / bordo inferior
        final brim = RRect.fromRectAndRadius(
          Rect.fromLTWH(w * 0.16, h * 0.60, w * 0.68, h * 0.14),
          Radius.circular(w * 0.07),
        );
        canvas.drawRRect(brim, Paint()..color = fillColor);
        canvas.drawRRect(brim, stroke);
        // Detalle de banda clara
        canvas.drawLine(
          Offset(w * 0.24, h * 0.64),
          Offset(w * 0.76, h * 0.64),
          Paint()
            ..color = Colors.white.withValues(alpha: 0.55)
            ..strokeWidth = w * 0.025,
        );
      case 'cup':
        final cup = RRect.fromRectAndCorners(
          Rect.fromLTWH(w * 0.30, h * 0.30, w * 0.40, h * 0.44),
          bottomLeft: Radius.circular(w * 0.10),
          bottomRight: Radius.circular(w * 0.10),
        );
        canvas.drawRRect(cup, fill);
        canvas.drawRRect(cup, stroke);
        canvas.drawArc(
          Rect.fromLTWH(w * 0.65, h * 0.38, w * 0.16, h * 0.22),
          -1.4,
          2.8,
          false,
          stroke,
        );
      default:
        // Mancha de cor pura para o nivel base (2-3 anos)
        final swatch = Path()
          ..moveTo(w * 0.50, h * 0.20)
          ..cubicTo(w * 0.78, h * 0.20, w * 0.84, h * 0.46, w * 0.76, h * 0.68)
          ..cubicTo(w * 0.68, h * 0.84, w * 0.32, h * 0.84, w * 0.24, h * 0.66)
          ..cubicTo(w * 0.16, h * 0.44, w * 0.24, h * 0.20, w * 0.50, h * 0.20)
          ..close();
        canvas.drawPath(swatch, fill);
        canvas.drawPath(swatch, stroke);
        canvas.drawCircle(
          Offset(w * 0.39, h * 0.38),
          w * 0.06,
          Paint()..color = Colors.white.withValues(alpha: 0.45),
        );
    }
  }

  @override
  bool shouldRepaint(_ColorNounPainter oldDelegate) =>
      oldDelegate.fillColor != fillColor ||
      oldDelegate.strokeColor != strokeColor ||
      oldDelegate.nounKey != nounKey;
}
