import '../localization/app_language.dart';

/// Identificación visible de la compilación instalada (versión, número de build
/// y commit corto). Se inyecta desde CI con `--dart-define` en Android e iOS
/// para que Frank sepa siempre qué compilación exacta está probando (O-20261216-1).
class AppBuildInfo {
  AppBuildInfo._();

  static const String version = String.fromEnvironment(
    'APP_VERSION',
    defaultValue: '1.0.0',
  );

  static const String buildNumber = String.fromEnvironment(
    'APP_BUILD',
    defaultValue: '1',
  );

  static const String commitShort = String.fromEnvironment(
    'APP_COMMIT',
    defaultValue: 'local',
  );

  static String summary(AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    return isGl
        ? 'Versión $version · Build $buildNumber · $commitShort'
        : 'Versión $version · Build $buildNumber · $commitShort';
  }
}
