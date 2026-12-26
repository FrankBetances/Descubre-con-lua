import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/theme/app_theme.dart';
import '../../../data/models/actividad_model.dart';

/// La caja blanca de las tarjetas de una actividad y de sus palabras.
BoxDecoration get caixaActividade => BoxDecoration(
      color: Colors.white,
      borderRadius: BorderRadius.circular(AppTheme.radiusCard),
      border: Border.all(color: AppTheme.border),
    );

/// La actividad, en la lengua de la pantalla o en inglés. La usan la franja
/// del día y la pantalla de «Aprender xogando» (O-20261226-3), que además
/// pone el botón de escuchar lo que se le dice al niño.
class ActividadeCard extends StatefulWidget {
  final Actividad actividade;
  final bool variacion;
  final AppLanguage language;

  /// Pone el altavoz de «qué decirle». Si la grabación aún no está, el botón
  /// no se pinta ([BotonEscuchar]).
  final bool conVoz;
  final OfflineAudioService? audioService;

  const ActividadeCard({
    super.key,
    required this.actividade,
    required this.language,
    this.variacion = false,
    this.conVoz = false,
    this.audioService,
  });

  @override
  State<ActividadeCard> createState() => _ActividadeCardState();
}

class _ActividadeCardState extends State<ActividadeCard> {
  bool _enIngles = false;
  final _boton = GlobalKey();

  /// Cambia de lengua. El inglés puede ser más largo: si el botón para volver
  /// queda debajo de lo que se ve, la lista baja lo justo para enseñarlo.
  void _cambiar() {
    setState(() => _enIngles = !_enIngles);
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final c = _boton.currentContext;
      if (c == null || !c.mounted) return;
      Scrollable.ensureVisible(
        c,
        duration: const Duration(milliseconds: 200),
        alignmentPolicy: ScrollPositionAlignmentPolicy.keepVisibleAtEnd,
      );
    });
  }

  @override
  Widget build(BuildContext context) {
    final a = widget.actividade;
    final gl = widget.language == AppLanguage.gl;
    final lang = _enIngles ? AppLanguage.en : widget.language;
    final acento = context.acento;

    Widget parte(String clave, String rotulo, String texto) => Padding(
          padding: const EdgeInsets.only(top: 12),
          child: Column(
            key: Key('actividade_${clave}_${a.id}'),
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                rotulo,
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.7,
                  color: acento,
                ),
              ),
              const SizedBox(height: 4),
              Text(
                texto,
                style: const TextStyle(
                  fontSize: 15,
                  color: AppTheme.textPrimary,
                  height: 1.4,
                ),
              ),
            ],
          ),
        );

    final retomar = parte(
      'retomar',
      gl ? 'COMO RETOMALO' : 'CÓMO RETOMARLO',
      a.variacion.texto.resolve(lang),
    );

    return Container(
      key: Key('actividade_${a.id}'),
      padding: const EdgeInsets.all(16),
      decoration: caixaActividade,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            a.titulo.resolve(lang),
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 20,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
              height: 1.25,
            ),
          ),
          if (widget.variacion) retomar,
          parte(
            'materiais',
            gl ? 'QUE FAI FALTA' : 'QUÉ HACE FALTA',
            [for (final m in a.materiais) m.resolve(lang)].join('\n'),
          ),
          parte(
            'seguridade',
            gl ? 'SEGURIDADE' : 'SEGURIDAD',
            a.seguridade.resolve(lang),
          ),
          parte(
            'guion',
            gl ? 'QUE DICIRLLE' : 'QUÉ DECIRLE',
            a.guionAdulto.resolve(lang),
          ),
          if (widget.conVoz)
            Align(
              alignment: Alignment.centerLeft,
              child: Padding(
                padding: const EdgeInsets.only(top: 6),
                child: BotonEscuchar(
                  key: Key('actividade_voz_${a.id}'),
                  audioService: widget.audioService,
                  texto: a.guionAdulto.resolve(lang),
                  language: lang,
                  interfaz: widget.language,
                  // Dos toques en el inglés: lo que dice, en la lengua de la
                  // pantalla. Es el mismo guion, ya escrito y grabado.
                  significado: lang == AppLanguage.en
                      ? LocalizedString(
                          gl: a.guionAdulto.gl,
                          es: a.guionAdulto.es,
                        )
                      : null,
                  style: lang == AppLanguage.en
                      ? estiloIngles(a.guionAdulto.en)
                      : VoiceStyle.tutor,
                ),
              ),
            ),
          parte(
            'accion',
            gl ? 'QUE FAI O NENO OU A NENA' : 'QUÉ HACE EL NIÑO O LA NIÑA',
            a.accionNeno.resolve(lang),
          ),
          parte(
            'porque',
            gl ? 'POR QUE PASA' : 'POR QUÉ PASA',
            a.porQuePasa.resolve(lang),
          ),
          if (!widget.variacion) retomar,
          const SizedBox(height: 12),
          KeyedSubtree(
            key: _boton,
            child: OutlinedButton.icon(
              key: Key('actividade_${_enIngles ? 'volver' : 'ingles'}_${a.id}'),
              onPressed: _cambiar,
              style: OutlinedButton.styleFrom(
                foregroundColor: acento,
                side: BorderSide(color: acento),
                minimumSize: const Size(double.infinity, AppTheme.touchMin),
              ),
              icon: const Icon(Icons.translate_rounded),
              label: Text(
                _enIngles
                    ? (gl ? 'Volver ao galego' : 'Volver al castellano')
                    : 'En inglés',
                textAlign: TextAlign.center,
                style: const TextStyle(fontWeight: FontWeight.w800),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
