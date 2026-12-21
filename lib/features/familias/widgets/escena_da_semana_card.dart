import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/curriculum/escenas.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/theme/app_theme.dart';

/// O-20261216-2: la escena de la semana, lo primero de la lección. La palabra
/// centro, las que cuelgan de ella con su lámina, cómo se conectan y qué
/// palabras de semanas anteriores vuelven. La sesión diaria con Lúa recorre
/// esta misma escena con su cadena de preguntas.
class EscenaDaSemanaCard extends StatelessWidget {
  final EscenaSemana escena;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  /// O-20261217-2: de 2 a 6 años la tarjeta trae también la cadena de
  /// preguntas de la escena, en orden, con su voz y lo que significa.
  final bool conPreguntas;

  const EscenaDaSemanaCard({
    super.key,
    required this.escena,
    required this.language,
    this.audioService,
    this.conPreguntas = false,
  });

  static const _tipos = <String, LocalizedString>{
    'accion': LocalizedString(gl: 'faise con', es: 'se hace con'),
    'lugar': LocalizedString(gl: 'está en', es: 'está en'),
    'contrario':
        LocalizedString(gl: 'é o contrario de', es: 'es lo contrario de'),
    'color': LocalizedString(gl: 'é de cor', es: 'es de color'),
    'partes': LocalizedString(gl: 'ten', es: 'tiene'),
    'tamano': LocalizedString(gl: 'é', es: 'es'),
    'tipo': LocalizedString(gl: 'vai con', es: 'va con'),
    'estacion': LocalizedString(gl: 'vai con', es: 'va con'),
    'necesita': LocalizedString(gl: 'necesita', es: 'necesita'),
    'protege': LocalizedString(gl: 'protexe con', es: 'protege con'),
    'con': LocalizedString(gl: 'vai con', es: 'va con'),
    'contiene': LocalizedString(gl: 'leva dentro', es: 'lleva dentro'),
    'peso': LocalizedString(gl: 'pesa', es: 'pesa'),
    'sabor': LocalizedString(gl: 'sabe', es: 'sabe'),
    'sensacion': LocalizedString(gl: 'é', es: 'es'),
    'sonido': LocalizedString(gl: 'soa', es: 'suena'),
    'steam': LocalizedString(
        gl: 'no experimento, con', es: 'en el experimento, con'),
  };

  @override
  Widget build(BuildContext context) {
    final lang = language;
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final kicker = TextStyle(
      fontSize: 12,
      fontWeight: FontWeight.w800,
      letterSpacing: 0.7,
      color: acento,
    );

    Widget palabra(String clave, double ancho) {
      final p = escena.palabras[clave];
      if (p == null) return const SizedBox.shrink();
      return SizedBox(
        width: ancho + 8,
        child: Column(
          children: [
            if (p.lamina case final c?)
              LaminaPalabra(
                clave: c,
                significado: p.significado.resolve(lang),
                lang: lang,
                ancho: ancho,
              ),
            const SizedBox(height: 4),
            BotonEscuchar(
              key: Key('escena_semana_palabra_$clave'),
              audioService: audioService,
              texto: p.en,
              language: AppLanguage.en,
              interfaz: lang,
              style: estiloIngles(p.en, paraNeno: true),
              significado: p.significado,
              comoChip: true,
            ),
            Text(
              p.significado.resolve(lang),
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
      );
    }

    String en(String clave) => escena.palabras[clave]?.en ?? clave;

    return Container(
      key: const Key('hoxe_escena_semana'),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: acento.withAlpha(90)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            isGl ? 'A ESCENA DESTA SEMANA' : 'LA ESCENA DE ESTA SEMANA',
            style: kicker,
          ),
          const SizedBox(height: 4),
          Text(
            escena.tema.resolve(lang),
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 19,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          if (escena.steam case final st?) ...[
            const SizedBox(height: 2),
            Text(
              '${isGl ? 'STEAM do mes' : 'STEAM del mes'}: ${st.resolve(lang)}',
              key: const Key('escena_semana_steam'),
              style: TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.w700,
                color: acento,
              ),
            ),
          ],
          const SizedBox(height: 4),
          Text(
            isGl
                ? 'Todo xira arredor de «${en(escena.centro)}». A sesión con Lúa pregunta por estas palabras unhas tras outras.'
                : 'Todo gira alrededor de «${en(escena.centro)}». La sesión con Lúa pregunta por estas palabras una tras otra.',
            style: const TextStyle(
              fontSize: 14,
              color: AppTheme.textSecondary,
              height: 1.35,
            ),
          ),
          const SizedBox(height: 10),
          Center(child: palabra(escena.centro, 120)),
          const SizedBox(height: 8),
          LayoutBuilder(
            builder: (context, box) {
              // Tres por fila: la pastilla cabe entera con su palabra.
              final ancho = ((box.maxWidth - 2 * 6) / 3 - 8).clamp(70.0, 140.0);
              return Wrap(
                alignment: WrapAlignment.center,
                spacing: 6,
                runSpacing: 10,
                children: [
                  for (final s in escena.satelites) palabra(s, ancho),
                ],
              );
            },
          ),
          const SizedBox(height: 12),
          Text(isGl ? 'COMO SE CONECTAN' : 'CÓMO SE CONECTAN', style: kicker),
          const SizedBox(height: 4),
          for (final c in escena.conexiones)
            Padding(
              padding: const EdgeInsets.only(bottom: 2),
              child: Text(
                '${en(c.de)} ${_tipos[c.tipo]?.resolve(lang) ?? '·'} ${en(c.a)}',
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.textPrimary,
                ),
              ),
            ),
          // R-3569: todas las palabras de la semana, por día, con su conexión
          // y su pregunta; la sesión de cada día las trabaja dentro de esta
          // escena.
          if (escena.dias.isNotEmpty) ...[
            const SizedBox(height: 12),
            Text(
              isGl
                  ? 'TODAS AS PALABRAS DA SEMANA, DÍA A DÍA'
                  : 'TODAS LAS PALABRAS DE LA SEMANA, DÍA A DÍA',
              key: const Key('escena_semana_dias'),
              style: kicker,
            ),
            const SizedBox(height: 4),
            for (final d in escena.dias)
              Padding(
                key: Key('escena_semana_dia_${d.dia}'),
                padding: const EdgeInsets.only(bottom: 6),
                child: Text(
                  '${_nomeDia(d.dia, isGl)}: ${[
                    for (final k in d.palabras) en(k)
                  ].join(', ')}',
                  style: const TextStyle(
                    fontSize: 14,
                    color: AppTheme.textPrimary,
                    height: 1.35,
                  ),
                ),
              ),
            for (final d in escena.dias)
              for (final c in d.conexiones)
                Padding(
                  padding: const EdgeInsets.only(bottom: 2),
                  child: Text(
                    '${en(c.de)} ${_tipos[c.tipo]?.resolve(lang) ?? '·'} ${en(c.a)}',
                    style: const TextStyle(
                      fontSize: 13,
                      fontWeight: FontWeight.w600,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                ),
          ],
          // O-20261217-3: el diálogo de Lúa, paso a paso, como el proyecto
          // de 0-2: de lo que ya sabe a llevarlo a casa.
          if (conPreguntas && escena.dialogo.isNotEmpty) ...[
            const SizedBox(height: 12),
            Text(
              isGl
                  ? 'O PROXECTO DA SEMANA, PASO A PASO'
                  : 'EL PROYECTO DE LA SEMANA, PASO A PASO',
              key: const Key('escena_semana_preguntas'),
              style: kicker,
            ),
            const SizedBox(height: 6),
            for (final (i, d) in escena.dialogo.indexed)
              Padding(
                key: Key('escena_semana_paso_${i + 1}'),
                padding: const EdgeInsets.only(bottom: 12),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Paso ${i + 1} · ${d.nomeFase.resolve(lang)}',
                      style: const TextStyle(
                        fontSize: 12.5,
                        fontWeight: FontWeight.w800,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                    const SizedBox(height: 2),
                    BotonEscuchar(
                      audioService: audioService,
                      texto: d.en,
                      language: AppLanguage.en,
                      interfaz: lang,
                      style: estiloIngles(d.en, paraNeno: true),
                      significado: d.significado,
                      comoChip: true,
                      descripcion: d.en,
                    ),
                    Text(
                      d.significado.resolve(lang),
                      style: const TextStyle(
                          fontSize: 14,
                          color: AppTheme.textPrimary,
                          height: 1.3),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      isGl ? 'Lúa amplía:' : 'Lúa amplía:',
                      style: const TextStyle(
                        fontSize: 12.5,
                        fontWeight: FontWeight.w800,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                    BotonEscuchar(
                      audioService: audioService,
                      texto: d.respuesta,
                      language: AppLanguage.en,
                      interfaz: lang,
                      style: estiloIngles(d.respuesta, paraNeno: true),
                      significado: d.respuestaSignificado,
                      comoChip: true,
                      descripcion: d.respuesta,
                    ),
                    Text(
                      d.respuestaSignificado.resolve(lang),
                      style: const TextStyle(
                          fontSize: 14,
                          color: AppTheme.textPrimary,
                          height: 1.3),
                    ),
                  ],
                ),
              ),
          ],
          if (conPreguntas &&
              escena.dialogo.isEmpty &&
              escena.cadena.isNotEmpty) ...[
            const SizedBox(height: 12),
            Text(
              isGl
                  ? 'AS PREGUNTAS, UNHA TRAS OUTRA'
                  : 'LAS PREGUNTAS, UNA TRAS OTRA',
              key: const Key('escena_semana_preguntas'),
              style: kicker,
            ),
            const SizedBox(height: 6),
            for (final (i, q) in escena.cadena.indexed)
              Padding(
                key: Key('escena_semana_pregunta_${i + 1}'),
                padding: const EdgeInsets.only(bottom: 10),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      isGl
                          ? 'Pregunta ${i + 1} de ${escena.cadena.length}'
                          : 'Pregunta ${i + 1} de ${escena.cadena.length}',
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
                      interfaz: lang,
                      style: estiloIngles(q.en, paraNeno: true),
                      significado: q.significado,
                      comoChip: true,
                      descripcion: q.en,
                    ),
                    const SizedBox(height: 2),
                    Text(
                      q.significado.resolve(lang),
                      style: const TextStyle(
                        fontSize: 14,
                        color: AppTheme.textPrimary,
                        height: 1.3,
                      ),
                    ),
                  ],
                ),
              ),
          ],
          if (escena.repasa.isNotEmpty) ...[
            const SizedBox(height: 10),
            Text(
              isGl
                  ? 'E VOLVEN: ${escena.repasa.map(en).join(', ')}'
                  : 'Y VUELVEN: ${escena.repasa.map(en).join(', ')}',
              style: kicker,
            ),
          ],
        ],
      ),
    );
  }
}

String _nomeDia(int dia, bool isGl) => switch (dia) {
      1 => isGl ? 'Luns' : 'Lunes',
      2 => isGl ? 'Martes' : 'Martes',
      3 => isGl ? 'Mércores' : 'Miércoles',
      4 => isGl ? 'Xoves' : 'Jueves',
      _ => isGl ? 'Venres' : 'Viernes',
    };
