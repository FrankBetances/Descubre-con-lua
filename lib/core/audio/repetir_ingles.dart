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
