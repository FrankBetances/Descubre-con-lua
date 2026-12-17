import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/curriculum/escenas.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';

/// O-20261217-2: de 2 a 6 años, las palabras de la semana son las de la
/// escena, como en 0-2 son las del proyecto (PalabrasProxecto02): el centro
/// y sus satélites, ajustados al cupo del niño, con lámina, voz y significado.
class PalabrasEscenaSemana extends StatelessWidget {
  final EscenaSemana escena;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final int? cupo;

  const PalabrasEscenaSemana({
    super.key,
    required this.escena,
    required this.language,
    this.audioService,
    this.cupo,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final palabras = escena.focoConCupo(cupo);
    return Column(
      key: const Key('palabras_escena_semana'),
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          isGl
              ? 'As palabras da escena «${escena.tema.resolve(language)}»'
              : 'Las palabras de la escena «${escena.tema.resolve(language)}»',
          style: const TextStyle(fontSize: 14, color: AppTheme.textSecondary),
        ),
        const SizedBox(height: 8),
        Wrap(
          spacing: 8,
          runSpacing: 10,
          children: [
            for (final p in palabras)
              SizedBox(
                width: 104,
                child: Column(
                  children: [
                    if (p.lamina case final c?)
                      LaminaPalabra(
                        clave: c,
                        significado: p.significado.resolve(language),
                        lang: language,
                        ancho: 72,
                      ),
                    const SizedBox(height: 4),
                    BotonEscuchar(
                      key: Key('palabra_escena_${p.clave}'),
                      audioService: audioService,
                      texto: p.en,
                      language: AppLanguage.en,
                      interfaz: language,
                      style: estiloIngles(p.en, paraNeno: true),
                      significado: p.significado,
                      comoChip: true,
                    ),
                    Text(
                      p.significado.resolve(language),
                      textAlign: TextAlign.center,
                      maxLines: 2,
                      overflow: TextOverflow.ellipsis,
                      style: const TextStyle(
                        fontSize: 12.5,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                  ],
                ),
              ),
          ],
        ),
      ],
    );
  }
}
