import AVFoundation
import Flutter
import UIKit

@main
@objc class AppDelegate: FlutterAppDelegate, FlutterImplicitEngineDelegate {
  private var luaAudio: LuaAudioChannel?

  override func application(
    _ application: UIApplication,
    didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?
  ) -> Bool {
    return super.application(application, didFinishLaunchingWithOptions: launchOptions)
  }

  func didInitializeImplicitFlutterEngine(_ engineBridge: FlutterImplicitEngineBridge) {
    GeneratedPluginRegistrant.register(with: engineBridge.pluginRegistry)
    // T2 (O-20261209-1): el mismo canal que MainActivity.kt en Android. Sin él,
    // en iOS la app sale muda y no guarda premios, progreso ni crianzas.
    luaAudio = LuaAudioChannel(messenger: engineBridge.applicationRegistrar.messenger())
  }
}

/// Canal `com.earlify.descubreconlua/audio`, con el mismo contrato que
/// `android/app/src/main/kotlin/com/earlify/descubreconlua/MainActivity.kt`:
///
/// | Método     | Android (MediaPlayer)                        | iOS (AVAudioPlayer)                          |
/// |------------|----------------------------------------------|----------------------------------------------|
/// | play       | mismo asset → reanuda; si no, suelta y carga | igual                                        |
/// |            | asset vacío → EMPTY_ASSET                    | igual                                        |
/// |            | grabación que no está → ASSET_UNAVAILABLE    | igual                                        |
/// |            | speed ≠ 1 → playbackParams.setSpeed          | enableRate + rate                            |
/// | onCompleted| al acabar, nativo → Dart                     | audioPlayerDidFinishPlaying → Dart           |
/// | pause      | pausa si suena → null                        | igual                                        |
/// | stop       | suelta el reproductor → null                 | igual                                        |
/// | release    | suelta el reproductor → null                 | igual                                        |
/// | filesDir   | getFilesDir() (privada, se borra al desinst.) | Application Support, fuera de la copia de iCloud |
///
/// Ningún dato sale del aparato: no hay red, y la carpeta queda excluida de la
/// copia de seguridad para que tampoco viaje a iCloud.
final class LuaAudioChannel: NSObject, AVAudioPlayerDelegate {
  private static let name = "com.earlify.descubreconlua/audio"

  private let channel: FlutterMethodChannel
  private var player: AVAudioPlayer?
  private var currentAsset: String?
  private var currentSpeed: Float = 1.0
  private var isCompleted: Bool = false

  init(messenger: FlutterBinaryMessenger) {
    channel = FlutterMethodChannel(name: LuaAudioChannel.name, binaryMessenger: messenger)
    super.init()
    channel.setMethodCallHandler { [weak self] call, result in
      self?.handle(call, result: result) ?? result(FlutterMethodNotImplemented)
    }
  }

  private func handle(_ call: FlutterMethodCall, result: @escaping FlutterResult) {
    switch call.method {
    case "play":
      let args = call.arguments as? [String: Any]
      let asset = (args?["asset"] as? String) ?? ""
      if asset.trimmingCharacters(in: .whitespaces).isEmpty {
        result(FlutterError(code: "EMPTY_ASSET", message: "Asset path cannot be empty", details: nil))
        return
      }
      let speed = (args?["speed"] as? NSNumber)?.floatValue ?? 1.0
      play(asset, speed: speed, result: result)
    case "pause":
      if let p = player, p.isPlaying { p.pause() }
      result(nil)
    case "stop", "release":
      releasePlayer()
      result(nil)
    case "filesDir":
      filesDir(result)
    default:
      result(FlutterMethodNotImplemented)
    }
  }

  private func play(_ assetPath: String, speed: Float, result: FlutterResult) {
    let clampedSpeed = max(0.5, min(2.0, speed))

    // Reanudar la misma grabación no la vuelve a empezar: la docente que pausa
    // a mitad de un verso espera que el pulso siga.
    if let current = player,
       currentAsset == assetPath,
       abs(currentSpeed - clampedSpeed) < 0.01,
       !isCompleted,
       !current.isPlaying,
       current.currentTime > 0,
       current.currentTime < current.duration - 0.05 {
      current.play()
      result(nil)
      return
    }

    releasePlayer()

    let key = FlutterDartProject.lookupKey(forAsset: assetPath)
    guard let abrir = grabacion(key) else {
      // Una grabación que no está en el paquete es un defecto de compilación,
      // no un silencio: Dart lo convierte en un mensaje visible.
      result(FlutterError(code: "ASSET_UNAVAILABLE", message: "Cannot play \(assetPath)", details: nil))
      return
    }

    do {
      let session = AVAudioSession.sharedInstance()
      // .playback: suena aunque el interruptor de silencio esté puesto (la voz
      // es el contenido). Sin UIBackgroundModes: al salir de la app, se calla.
      do {
        try session.setCategory(.playback, mode: .spokenAudio, options: [])
      } catch {
        try? session.setCategory(.playback)
      }
      try session.setActive(true)

      let newPlayer = try abrir()
      newPlayer.delegate = self
      let hasCustomRate = abs(clampedSpeed - 1.0) >= 0.01
      // O-20261109-4 (ACOPROS): en 0-2 años la voz va más lenta.
      if hasCustomRate {
        newPlayer.enableRate = true
      }
      newPlayer.prepareToPlay()
      if hasCustomRate {
        newPlayer.rate = clampedSpeed
      }

      var activePlayer = newPlayer
      var effectiveSpeed = clampedSpeed
      if !activePlayer.play() {
        let fallbackPlayer = try abrir()
        fallbackPlayer.delegate = self
        fallbackPlayer.prepareToPlay()
        fallbackPlayer.play()
        activePlayer = fallbackPlayer
        effectiveSpeed = 1.0
      }

      player = activePlayer
      currentAsset = assetPath
      currentSpeed = effectiveSpeed
      isCompleted = false
      result(nil)
    } catch {
      releasePlayer()
      result(FlutterError(code: "ASSET_UNAVAILABLE", message: error.localizedDescription, details: nil))
    }
  }

  /// La grabación suelta y, si no está, dentro de su banco, igual que en
  /// MainActivity.kt.
  private func grabacion(_ key: String) -> (() throws -> AVAudioPlayer)? {
    if let path = Bundle.main.path(forResource: key, ofType: nil) {
      return { try AVAudioPlayer(contentsOf: URL(fileURLWithPath: path)) }
    }
    let url = Bundle.main.bundleURL.appendingPathComponent(key)
    guard let datos = BancoDeVoces.datos(carpeta: url.deletingLastPathComponent(), nome: url.lastPathComponent)
    else { return nil }
    return { try AVAudioPlayer(data: datos, fileTypeHint: AVFileType.caf.rawValue) }
  }

  func audioPlayerDidFinishPlaying(_ finishedPlayer: AVAudioPlayer, successfully flag: Bool) {
    guard finishedPlayer === self.player else { return }
    isCompleted = true
    channel.invokeMethod("onCompleted", arguments: nil)
  }

  func audioPlayerDecodeErrorDidOccur(_ failedPlayer: AVAudioPlayer, error: Error?) {
    guard failedPlayer === self.player else { return }
    self.player = nil
    isCompleted = true
    channel.invokeMethod("onCompleted", arguments: nil)
  }

  private func releasePlayer() {
    if let p = player {
      if p.isPlaying { p.stop() }
      p.delegate = nil
    }
    player = nil
    currentAsset = nil
    currentSpeed = 1.0
    isCompleted = false
  }

  private func filesDir(_ result: FlutterResult) {
    do {
      var dir = try FileManager.default.url(
        for: .applicationSupportDirectory, in: .userDomainMask,
        appropriateFor: nil, create: true)
      try FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
      var values = URLResourceValues()
      values.isExcludedFromBackup = true
      try dir.setResourceValues(values)
      result(dir.path)
    } catch {
      result(FlutterError(code: "NO_FILES_DIR", message: error.localizedDescription, details: nil))
    }
  }
}
