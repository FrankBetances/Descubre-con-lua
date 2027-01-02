import 'package:flutter/material.dart';

import '../../../core/theme/app_theme.dart';

/// Lo que aprende el niño con un cuento corto, para la persona adulta y antes
/// de empezar: sale solo en la primera lámina.
class QueEnsina extends StatelessWidget {
  final String texto;
  final bool galego;

  const QueEnsina({super.key, required this.texto, required this.galego});

  @override
  Widget build(BuildContext context) => Container(
        width: double.infinity,
        margin: const EdgeInsets.only(bottom: 12),
        padding: const EdgeInsets.fromLTRB(14, 10, 14, 10),
        decoration: BoxDecoration(
          color: context.acentoTint,
          borderRadius: BorderRadius.circular(AppTheme.radiusField),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              galego ? 'QUE ENSINA' : 'QUÉ ENSEÑA',
              style: TextStyle(
                fontSize: 12,
                fontWeight: FontWeight.w800,
                letterSpacing: 0.8,
                color: context.acento,
              ),
            ),
            const SizedBox(height: 4),
            Text(
              texto,
              style: const TextStyle(
                fontSize: 15.5,
                height: 1.4,
                fontWeight: FontWeight.w700,
                color: AppTheme.textPrimary,
              ),
            ),
          ],
        ),
      );
}
