import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/toca_e_celebra.dart';
import '../../../core/widgets/movimiento.dart';
import '../../../data/models/plan_escoita_model.dart';
import '../../estimulacion/views/estimulacion_screen.dart';
import '../nomes_familias.dart';

/// O-20261119-8: la actividad de escucha de la semana, dentro de la lección.
/// La pieza es la del mes; la actividad cambia con la semana (1 a 4).
class PasoEscoita {
  final int semana;
  final PezaMensual peza;
  const PasoEscoita({required this.semana, required this.peza});

  /// El mes y la semana salen del id de la lección: «curso_4_5.03.2».
  static PasoEscoita? para(String leccionId, PlanEscoita? plan) {
    final m = RegExp(r'^(curso_\d_\d)\.(\d+)\.(\d+)$').firstMatch(leccionId);
    if (m == null || plan == null) return null;
    final peza = plan.de(m.group(1)!, int.parse(m.group(2)!));
    final semana = int.parse(m.group(3)!);
    if (peza == null || semana < 1 || semana > 4) return null;
    // Las semanas 1 y 4 son del par: si está pendiente (P7.9), no se enseña.
    if (peza.parPendiente && (semana == 1 || semana == 4)) return null;
    return PasoEscoita(semana: semana, peza: peza);
  }

  /// O-20261224-1: en las semanas del par se tocan sus dos dibujos.
  bool get sinalase => semana == 1 || semana == 4;

  String titulo(AppLanguage lang) {
    final gl = lang == AppLanguage.gl;
    return switch (semana) {
      1 => gl ? 'Escoita e sinala' : 'Escucha y señala',
      2 => gl ? 'Palabras que medran' : 'Palabras que crecen',
      3 => gl ? 'Fálalle así' : 'Háblale así',
      _ => gl ? 'Xogo do par' : 'Juego del par',
    };
  }
}

class VistaPasoEscoita extends StatelessWidget {
  final PasoEscoita paso;
  final AppLanguage lang;
  final OfflineAudioService? audioService;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final ValueChanged<OpcionToca>? onAcerto;
  const VistaPasoEscoita({
    super.key,
    required this.paso,
    required this.lang,
    required this.audioService,
    this.onLanguageChanged,
    this.onAcerto,
  });

  Widget _palabra(PalabraEscoita p, {double ancho = 130}) => Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          if (p.lamina case final c?)
            LaminaPalabra(
              clave: c,
              significado: p.significado.resolve(lang),
              lang: lang,
              ancho: ancho,
            ),
          const SizedBox(height: 6),
          _voz(p),
        ],
      );

  Widget _voz(PalabraEscoita p) => BotonEscuchar(
        audioService: audioService,
        texto: p.en,
        language: AppLanguage.en,
        interfaz: lang,
        style: estiloIngles(p.en, paraNeno: true),
        conVozLenta: true,
        comoChip: true,
        descripcion: p.en,
        significado: p.significado,
      );

  Text _nota(String t) => Text(
        t,
        style: const TextStyle(
          fontSize: 16,
          height: 1.4,
          color: AppTheme.textPrimary,
        ),
      );

  @override
  Widget build(BuildContext context) {
    final p = paso.peza;
    final gl = lang == AppLanguage.gl;
    final dous = {p.a.en: p.a, p.b.en: p.b};
    final par = Entrada(
      orden: 1,
      child: TocaECelebra(
        preguntaId: 'par/${p.curso}/${p.mes}/${paso.semana}',
        opciones: [
          for (final w in dous.values)
            OpcionToca(
              id: w.en,
              en: w.en,
              significado: w.significado,
              lamina: w.lamina,
            ),
        ],
        language: lang,
        audioService: audioService,
        onAcerto: onAcerto ?? (_) {},
        prefixoClave: 'escoita_par',
        debaixo: (o) => Center(child: _voz(dous[o.id]!)),
      ),
    );
    final List<Widget> corpo = switch (paso.semana) {
      1 => [
          par,
          const SizedBox(height: 14),
          _nota(p.nota.resolve(lang)),
          const SizedBox(height: 8),
          _nota(
            gl
                ? 'Di ti unha das dúas sen sinalar; o neno ou a nena sinala o debuxo.'
                : 'Di tú una de las dos sin señalar; el niño o la niña señala el dibujo.',
          ),
        ],
      2 => [
          Text(
            p.tema.resolve(lang),
            style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w800),
          ),
          const SizedBox(height: 10),
          for (var i = 0; i < p.fases.length; i++)
            Entrada(
              orden: i + 1,
              child: Padding(
                padding: const EdgeInsets.only(bottom: 14),
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    _palabra(p.fases[i], ancho: 96),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            _tipo(p.fases[i].tipo, gl),
                            style: TextStyle(
                              fontSize: 14,
                              fontWeight: FontWeight.w900,
                              letterSpacing: 0.6,
                              color: context.acento,
                            ),
                          ),
                          const SizedBox(height: 4),
                          _nota(p.fases[i].accion.resolve(lang)),
                        ],
                      ),
                    ),
                  ],
                ),
              ),
            ),
        ],
      3 => [
          _nota(
            gl
                ? 'Se di «${p.neno}», devólvelle a palabra un pouco máis longa:'
                : 'Si dice «${p.neno}», devuélvele la palabra un poco más larga:',
          ),
          const SizedBox(height: 10),
          for (var i = 0; i < p.adulto.length; i++)
            Entrada(
              orden: i + 1,
              child: Padding(
                padding: const EdgeInsets.only(bottom: 8),
                child: BotonEscuchar(
                  audioService: audioService,
                  texto: p.adulto[i],
                  language: AppLanguage.en,
                  interfaz: lang,
                  style: estiloIngles(p.adulto[i], paraNeno: true),
                  conVozLenta: true,
                  comoChip: true,
                  descripcion: p.adulto[i],
                  significado: i < p.adultoSignificado.length
                      ? p.adultoSignificado[i]
                      : null,
                ),
              ),
            ),
          const SizedBox(height: 6),
          _nota(p.notaModelo.resolve(lang)),
        ],
      _ => [
          par,
          const SizedBox(height: 14),
          _nota(p.misionAcerto.resolve(lang)),
          const SizedBox(height: 8),
          _nota(p.pista.resolve(lang)),
          const SizedBox(height: 8),
          _nota(p.misionFallo.resolve(lang)),
        ],
    };
    return Column(
      key: Key('leccion_escoita_s${paso.semana}'),
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        ...corpo,
        const SizedBox(height: 14),
        Align(
          alignment: Alignment.centerLeft,
          child: TextButton.icon(
            key: const Key('paso_escoita_ver_seccion'),
            icon: const Icon(Icons.open_in_new_rounded, size: 18),
            label: Text(NomesFamilias.estimulacion.resolve(lang)),
            onPressed: () => Navigator.of(context).push(
              RutaLua(
                de: context,
                builder: (_) => EstimulacionScreen(
                  language: lang,
                  onLanguageChanged: onLanguageChanged ?? (_) {},
                  audioService: audioService,
                  initialCursoId: p.curso,
                  initialMes: p.mes,
                  enAula: false,
                ),
              ),
            ),
          ),
        ),
      ],
    );
  }

  static String _tipo(String t, bool gl) => switch (t) {
        'concepto' => gl ? 'O QUE É' : 'QUÉ ES',
        'parte' => gl ? 'UNHA PARTE' : 'UNA PARTE',
        'accion' => gl ? 'O QUE FAI' : 'QUÉ HACE',
        _ => gl ? 'COMO É' : 'CÓMO ES',
      };
}
