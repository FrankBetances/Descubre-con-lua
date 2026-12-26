import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../data/models/actividad_model.dart';
import '../../rutinas/widgets/actividade_card.dart';

/// Se escribe igual en gallego y en castellano.
String idadeEnMeses((int, int) meses) => 'De ${meses.$1} a ${meses.$2} meses';

/// O-20261226-3: una actividad entera.
class ActividadeScreen extends StatefulWidget {
  /// La materia, para la cabecera.
  final LocalizedString titulo;
  final Actividad actividade;
  final AppLanguage language;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final OfflineAudioService? audioService;

  const ActividadeScreen({
    super.key,
    required this.titulo,
    required this.actividade,
    required this.language,
    this.onLanguageChanged,
    this.audioService,
  });

  @override
  State<ActividadeScreen> createState() => _ActividadeScreenState();
}

class _ActividadeScreenState extends State<ActividadeScreen> {
  late AppLanguage _language = widget.language;

  @override
  Widget build(BuildContext context) {
    final idade = widget.actividade.edadMeses;
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: widget.titulo.resolve(_language),
        language: _language,
        onLanguageChanged: (l) {
          setState(() => _language = l);
          widget.onLanguageChanged?.call(l);
        },
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          key: const Key('actividade_list'),
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 28),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              if (idade != null) ...[
                Text(
                  idadeEnMeses(idade),
                  key: const Key('actividade_idade'),
                  style: const TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.w800,
                    color: AppTheme.textSecondary,
                  ),
                ),
                const SizedBox(height: 10),
              ],
              ActividadeCard(
                actividade: widget.actividade,
                language: _language,
                conVoz: true,
                audioService: widget.audioService,
              ),
            ],
          ),
        ),
      ),
    );
  }
}
