import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/theme/app_theme.dart';
import '../../../data/models/cuento_model.dart';
import '../../calendario/widgets/palabras_do_dia.dart';
import 'palabras_do_conto.dart';

/// Las misiones del cuento, de martes a viernes (O-20270101-2). El texto lleva
/// solo las palabras que mueven la historia; las demás de la semana están
/// aquí, cada una en lo que se hace ese día con el mismo cuento. Tocar un día
/// abre lo que se hace y sus palabras, con su gesto y su voz.
class MisionsDoConto extends StatefulWidget {
  final Cuento cuento;
  final PalabrasNoConto palabras;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  /// 2 a 5: solo la de ese día, abierta. `null`: las cuatro, y abierta la de
  /// hoy si la hay.
  final int? soDia;

  const MisionsDoConto({
    super.key,
    required this.cuento,
    required this.palabras,
    required this.language,
    this.audioService,
    this.soDia,
  });

  static const Map<int, LocalizedString> nomes = {
    2: LocalizedString(gl: 'Martes', es: 'Martes'),
    3: LocalizedString(gl: 'Mércores', es: 'Miércoles'),
    4: LocalizedString(gl: 'Xoves', es: 'Jueves'),
    5: LocalizedString(gl: 'Venres', es: 'Viernes'),
  };

  static const Map<int, LocalizedString> verbos = {
    2: LocalizedString(gl: 'Úsaa na casa', es: 'Úsala en casa'),
    3: LocalizedString(gl: 'O experimento', es: 'El experimento'),
    4: LocalizedString(gl: 'Que pensa?', es: '¿Qué piensa?'),
    5: LocalizedString(gl: 'Cóntao ti', es: 'Cuéntalo tú'),
  };

  static const Map<int, IconData> iconas = {
    2: Icons.home_rounded,
    3: Icons.science_rounded,
    4: Icons.psychology_rounded,
    5: Icons.record_voice_over_rounded,
  };

  @override
  State<MisionsDoConto> createState() => _MisionsDoContoState();
}

class _MisionsDoContoState extends State<MisionsDoConto> {
  late int? _aberta = widget.soDia ?? widget.palabras.dia;

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final misions = [
      for (final m in widget.cuento.misions)
        if (widget.soDia == null || m.dia == widget.soDia) m,
    ];
    if (misions.isEmpty) return const SizedBox.shrink();
    return Container(
      key: const ValueKey('misions_do_conto'),
      margin: const EdgeInsets.only(bottom: AppTheme.spaceLg),
      padding: const EdgeInsets.fromLTRB(14, 12, 14, 4),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusField),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            widget.soDia != null
                ? (isGl ? 'A misión de hoxe' : 'La misión de hoy')
                : (isGl
                    ? 'O conto segue toda a semana'
                    : 'El cuento sigue toda la semana'),
            style: const TextStyle(
              fontSize: 15,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          for (final m in misions) ..._mision(context, m, lang),
        ],
      ),
    );
  }

  List<Widget> _mision(
      BuildContext context, MisionDoConto m, AppLanguage lang) {
    final aberta = _aberta == m.dia;
    return [
      InkWell(
        key: ValueKey('mision_${m.dia}'),
        onTap: () => setState(() => _aberta = aberta ? null : m.dia),
        child: ConstrainedBox(
          constraints: const BoxConstraints(minHeight: AppTheme.touchMin),
          child: Row(
            children: [
              Icon(MisionsDoConto.iconas[m.dia],
                  size: 20, color: context.acento),
              const SizedBox(width: 10),
              Expanded(
                child: Text(
                  '${MisionsDoConto.nomes[m.dia]!.resolve(lang)}: '
                  '${MisionsDoConto.verbos[m.dia]!.resolve(lang)}',
                  style: const TextStyle(
                    fontSize: 14.5,
                    fontWeight: FontWeight.w700,
                    color: AppTheme.textPrimary,
                  ),
                ),
              ),
              Icon(
                aberta
                    ? Icons.keyboard_arrow_up_rounded
                    : Icons.keyboard_arrow_down_rounded,
                color: context.acento,
              ),
            ],
          ),
        ),
      ),
      if (aberta) ...[
        Text(
          m.proposta.resolve(lang),
          key: ValueKey('mision_proposta_${m.dia}'),
          style: const TextStyle(
            fontSize: 15,
            height: 1.45,
            color: AppTheme.textPrimary,
          ),
        ),
        const SizedBox(height: AppTheme.spaceMd),
        for (final en in m.palabras)
          PalabraConXesto(
            key: ValueKey('mision_palabra_$en'),
            palabra: widget.palabras.palabraDaSemana(en),
            language: lang,
            audioService: widget.audioService,
          ),
      ],
    ];
  }
}
