import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../data/models/actividad_model.dart';
import '../../familias/widgets/learn_duolingo.dart';
import 'actividade_screen.dart';

/// O-20261227-1: los pasos de una actividad, para la lección de los días.
List<PasoLeccion> pasosDaActividade(Actividad a, AppLanguage lang) => [
      for (final x in a.xogo)
        PasoLeccion(titulo: x.frase.resolve(lang), texto: '', xogo: x),
    ];

/// Abre la actividad como se abre un día de la rueda: una cosa por pantalla.
/// Lo escrito para la persona adulta queda a un toque, en el libro de arriba y
/// en «Cómo se hace en casa».
void abrirActividade(
  BuildContext context, {
  required LocalizedString titulo,
  required Actividad actividade,
  required AppLanguage language,
  ValueChanged<AppLanguage>? onLanguageChanged,
  OfflineAudioService? audioService,
  bool variacion = false,
}) {
  Widget folla(BuildContext _) => ActividadeScreen(
        titulo: titulo,
        actividade: actividade,
        variacion: variacion,
        language: language,
        onLanguageChanged: onLanguageChanged,
        audioService: audioService,
      );
  final nav = Navigator.of(context);
  if (actividade.xogo.isEmpty) {
    nav.push(RutaLua(de: context, builder: folla));
    return;
  }
  nav.push(
    RutaLua(
      de: context,
      builder: (c) => LeccionDuolingoScreen(
        key: Key('xogar_${actividade.id}'),
        pasos: pasosDaActividade(actividade, language),
        language: language,
        audioService: audioService,
        semana: actividade.id,
        palabrasDaSemana: const [],
        onAdulto: () => nav.push(RutaLua(de: c, builder: folla)),
      ),
    ),
  );
}
