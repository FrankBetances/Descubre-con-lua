import 'package:flutter/services.dart' show rootBundle;

import '../localization/app_language.dart';
import 'local_audio_player.dart' show AudioAssetException;
import 'offline_audio_service.dart';
import 'voice_id.dart';

/// O-20261224-1: vuelve a sonar la frase inglesa de una pregunta con la misma
/// grabación y el mismo orden de rutas que su BotonEscuchar.
Future<void> repetirEnIngles(
  OfflineAudioService? servizo,
  String en, {
  void Function(String en)? onEscoitar,
}) async {
  if (servizo == null) return;
  if (servizo.isPlaying) await servizo.stop();
  onEscoitar?.call(en);
  for (final ruta in voiceAssetCandidates(
      estiloIngles(en, paraNeno: true), en, AppLanguage.en)) {
    try {
      await servizo.playAsset(ruta);
      return;
    } on AudioAssetException {
      // La siguiente grabación de la misma frase.
    }
  }
}

final Map<String, bool> _hayVozDe = {};

/// Dice [texto], lo que significa una palabra o una frase inglesa, en la
/// lengua de la app. Es el segundo toque de `BotonEscuchar` y de los dibujos
/// de «Aprender jugando» (O-20261227-5).
Future<void> dicirSignificado(
    OfflineAudioService? servizo, String texto, AppLanguage lang) async {
  if (servizo == null) return;
  final base = voiceAssetPath(VoiceStyle.tutor, texto, lang);
  for (final ruta in [
    base.replaceFirst('assets/voice/', 'assets/voice_pack/'),
    base,
  ]) {
    if (_hayVozDe[ruta] ??= await hayVoz(rootBundle, ruta)) {
      if (servizo.isPlaying) await servizo.stop();
      await servizo.playAsset(ruta);
      return;
    }
  }
}
