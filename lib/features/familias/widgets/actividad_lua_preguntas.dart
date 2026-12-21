import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/curriculum/escenas.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';

/// O-20261221-11: parte la cadena de preguntas del día en [n] tramos seguidos
/// y en orden, para que cada actividad con Lúa lleve los suyos. Unidos otra
/// vez dan exactamente la cadena: ni saltos ni repetidas. Los tramos van de
/// mayor a menor (la sobra entra en los primeros) y nunca hay uno vacío.
List<List<PreguntaEscena>> repartirPreguntas(
  List<PreguntaEscena> cadena,
  int n,
) {
  if (cadena.isEmpty || n < 1) return const [];
  final tramos = n > cadena.length ? cadena.length : n;
  final base = cadena.length ~/ tramos;
  final sobra = cadena.length % tramos;
  final out = <List<PreguntaEscena>>[];
  var desde = 0;
  for (var i = 0; i < tramos; i++) {
    final largo = base + (i < sobra ? 1 : 0);
    out.add(cadena.sublist(desde, desde + largo));
    desde += largo;
  }
  return out;
}

/// Cuántas actividades con Lúa tiene el día: los tres momentos cortos de la
/// sesión de cada día.
const int actividadesLuaDelDia = 3;

/// O-20261221-11: una actividad con Lúa del día de 2 a 6 años. Sus preguntas
/// de la escena van DENTRO de ella, como en cada actividad del proyecto de
/// 0-2: Lúa pregunta en inglés, espera la respuesta del niño y la amplía.
class ActividadLuaPreguntas extends StatelessWidget {
  /// Escena ya ajustada al día ([EscenaSemana.paraElDia]).
  final EscenaSemana escena;

  /// Posición de la actividad, de 1 a [total].
  final int numero;
  final int total;

  /// Sus preguntas, un tramo de [repartirPreguntas].
  final List<PreguntaEscena> preguntas;

  /// Cuántas preguntas había antes de este tramo en la cadena del día.
  final int desde;

  /// Cuántas tiene la cadena entera del día.
  final int totalCadena;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  const ActividadLuaPreguntas({
    super.key,
    required this.escena,
    required this.numero,
    required this.total,
    required this.preguntas,
    required this.desde,
    required this.totalCadena,
    required this.language,
    this.audioService,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;
    return Container(
      key: Key('actividade_lua_$numero'),
      margin: const EdgeInsets.fromLTRB(10, 6, 10, 0),
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: acento.withAlpha(90)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            isGl
                ? 'MOMENTO $numero DE $total CON LÚA'
                : 'MOMENTO $numero DE $total CON LÚA',
            style: TextStyle(
              fontSize: 12.5,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.7,
              color: acento,
            ),
          ),
          const SizedBox(height: 6),
          for (final (i, q) in preguntas.indexed)
            _PreguntaDentro(
              key: Key('actividade_lua_${numero}_pregunta_${desde + i + 1}'),
              escena: escena,
              pregunta: q,
              numero: desde + i + 1,
              total: totalCadena,
              language: language,
              audioService: audioService,
            ),
        ],
      ),
    );
  }
}

class _PreguntaDentro extends StatelessWidget {
  final EscenaSemana escena;
  final PreguntaEscena pregunta;
  final int numero;
  final int total;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  const _PreguntaDentro({
    super.key,
    required this.escena,
    required this.pregunta,
    required this.numero,
    required this.total,
    required this.language,
    required this.audioService,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final q = pregunta;
    final resp = q.respuesta == null ? null : escena.palabras[q.respuesta];
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            'Pregunta $numero de $total',
            style: const TextStyle(
              fontSize: 12.5,
              fontWeight: FontWeight.w800,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 2),
          BotonEscuchar(
            audioService: audioService,
            texto: q.en,
            language: AppLanguage.en,
            interfaz: language,
            style: estiloIngles(q.en, paraNeno: true),
            significado: q.significado,
            comoChip: true,
            descripcion: q.en,
          ),
          Text(
            q.significado.resolve(language),
            style: const TextStyle(
              fontSize: 14,
              color: AppTheme.textPrimary,
              height: 1.3,
            ),
          ),
          const SizedBox(height: 2),
          Text(
            resp != null
                ? (isGl
                    ? 'Lúa espera a resposta e amplía: ${resp.en}, ${resp.significado.resolve(language)}.'
                    : 'Lúa espera la respuesta y la amplía: ${resp.en}, ${resp.significado.resolve(language)}.')
                : (isGl
                    ? 'Lúa espera: que o faga co corpo ou o busque na casa.'
                    : 'Lúa espera: que lo haga con el cuerpo o lo busque en casa.'),
            style: const TextStyle(
              fontSize: 13,
              color: AppTheme.textSecondary,
              height: 1.3,
            ),
          ),
        ],
      ),
    );
  }
}
