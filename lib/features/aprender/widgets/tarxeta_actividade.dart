import 'package:flutter/material.dart';

import '../../../core/brand/imaxe_escena.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/movimiento.dart';
import '../../../data/models/actividad_model.dart';
import '../views/actividade_screen.dart';

/// La tarjeta de una actividad: su dibujo, el rótulo y el título. La [grande]
/// lleva su «Empezar», como el día de hoy en el camino.
class TarxetaActividade extends StatelessWidget {
  final Actividad actividade;
  final AppLanguage language;
  final String rotulo;
  final bool grande;
  final VoidCallback onTap;

  const TarxetaActividade({
    super.key,
    required this.actividade,
    required this.language,
    required this.rotulo,
    required this.onTap,
    this.grande = false,
  });

  @override
  Widget build(BuildContext context) {
    final idade = actividade.edadMeses;
    final l = actividade.lamina;
    // El color va con el mes: el mismo siempre.
    final campo =
        AppTheme.campos[(actividade.mes + 3) % 12 % AppTheme.campos.length];
    return Pulsable(
      child: Material(
        color: campo,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        ),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          key: Key('materia_actividade_${actividade.id}'),
          onTap: onTap,
          child: Padding(
            padding: EdgeInsets.all(grande ? 18 : 12),
            child: Column(
              children: [
                if (l != null) ...[
                  LaminaPalabra(
                    clave: l.clave,
                    significado: l.significado.resolve(language),
                    lang: language,
                    ancho: grande ? 190 : 112,
                  ),
                  const SizedBox(height: 10),
                ],
                Text(
                  rotulo,
                  textAlign: TextAlign.center,
                  style: const TextStyle(
                    fontSize: 14,
                    fontWeight: FontWeight.w800,
                    color: AppTheme.tinta,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  actividade.titulo.resolve(language),
                  textAlign: TextAlign.center,
                  style: TextStyle(
                    fontFamily: AppTheme.fontTitulos,
                    fontSize: grande ? 24 : 17,
                    fontWeight: FontWeight.w700,
                    color: AppTheme.tinta,
                    height: 1.15,
                  ),
                ),
                if (idade != null) ...[
                  const SizedBox(height: 4),
                  Text(
                    idadeEnMeses(idade),
                    textAlign: TextAlign.center,
                    style: const TextStyle(fontSize: 14, color: AppTheme.tinta),
                  ),
                ],
                if (grande) ...[
                  const SizedBox(height: 14),
                  Container(
                    width: double.infinity,
                    padding: const EdgeInsets.symmetric(vertical: 15),
                    alignment: Alignment.center,
                    decoration: const ShapeDecoration(
                      color: AppTheme.tinta,
                      shape: StadiumBorder(),
                    ),
                    child: const Text(
                      'EMPEZAR',
                      style: TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.w900,
                        letterSpacing: 0.6,
                        color: Colors.white,
                      ),
                    ),
                  ),
                ],
              ],
            ),
          ),
        ),
      ),
    );
  }
}
