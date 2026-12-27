package com.earlify.descubreconlua

import android.content.Intent
import android.content.res.AssetFileDescriptor
import android.media.AudioAttributes
import android.media.MediaPlayer
import com.earlify.descubreconlua.ar.ArBridge
import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel

/**
 * Hosts the offline audio and local AR bridges.
 *
 * Playback goes through the platform's own MediaPlayer reading a bundled asset
 * file descriptor. AR uses local-only ARCore/Filament/MediaPipe with zero
 * network permissions and volatile RAM frames only.
 */
class MainActivity : FlutterActivity() {

    private var player: MediaPlayer? = null
    private var channel: MethodChannel? = null
    private var arBridge: ArBridge? = null

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)

        arBridge = ArBridge(this).also { it.attach(flutterEngine) }

        val methodChannel = MethodChannel(
            flutterEngine.dartExecutor.binaryMessenger,
            CHANNEL,
        )
        channel = methodChannel

        methodChannel.setMethodCallHandler { call, result ->
            when (call.method) {
                "play" -> {
                    val asset = call.argument<String>("asset")
                    if (asset.isNullOrBlank()) {
                        result.error("EMPTY_ASSET", "Asset path cannot be empty", null)
                    } else {
                        val speed = call.argument<Double>("speed") ?: 1.0
                        val pitch = call.argument<Double>("pitch") ?: 1.0
                        play(asset, speed, pitch, result)
                    }
                }
                "pause" -> {
                    runCatching { player?.takeIf { it.isPlaying }?.pause() }
                    result.success(null)
                }
                "stop" -> {
                    releasePlayer()
                    result.success(null)
                }
                "release" -> {
                    releasePlayer()
                    result.success(null)
                }
                // Carpeta privada de la app, para que Dart pueda guardar el
                // progreso de premios sin añadir una dependencia como
                // path_provider. Esta carpeta la borra Android al desinstalar y
                // ninguna otra app puede leerla. No sale de aquí ni un byte:
                // sigue sin haber permiso de red.
                "filesDir" -> result.success(filesDir.absolutePath)
                else -> result.notImplemented()
            }
        }
    }

    private fun play(
        assetPath: String,
        speed: Double,
        pitch: Double,
        result: MethodChannel.Result,
    ) {
        val clampedSpeed = speed.coerceIn(0.5, 2.0)
        val clampedPitch = pitch.coerceIn(0.5, 2.0)

        // Resuming the same recording must not restart it from the beginning:
        // a teacher pausing mid-verse expects the pulse to continue.
        val current = player
        val canResume = current != null &&
            currentAsset == assetPath &&
            kotlin.math.abs(currentSpeed - clampedSpeed) < 0.01 &&
            !isCompleted &&
            runCatching {
                !current.isPlaying &&
                    current.currentPosition > 0 &&
                    current.currentPosition < current.duration - 50
            }.getOrDefault(false)
        if (canResume && current != null) {
            runCatching { current.start() }
                .onSuccess { result.success(null) }
                .onFailure { result.error("PLAY_FAILED", it.message, null) }
            return
        }

        releasePlayer()

        val lookupKey = flutterLoader().getLookupKeyForAsset(assetPath)

        var descriptor: AssetFileDescriptor? = null
        try {
            val grabacion = abrirGrabacion(lookupKey)
            descriptor = grabacion.descriptor
            val mediaPlayer = MediaPlayer().apply {
                setAudioAttributes(
                    AudioAttributes.Builder()
                        .setUsage(AudioAttributes.USAGE_MEDIA)
                        .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH)
                        .build(),
                )
                setDataSource(
                    grabacion.descriptor.fileDescriptor,
                    grabacion.inicio,
                    grabacion.tamano,
                )
                setOnCompletionListener { mp ->
                    if (mp === player) {
                        isCompleted = true
                        channel?.invokeMethod("onCompleted", null)
                    }
                }
                setOnErrorListener { mp, _, _ ->
                    if (mp === player) {
                        player = null
                        isCompleted = true
                        channel?.invokeMethod("onCompleted", null)
                    }
                    runCatching { mp.release() }
                    true
                }
                prepare()
                start()
                if ((kotlin.math.abs(clampedSpeed - 1.0) >= 0.01 ||
                        kotlin.math.abs(clampedPitch - 1.0) >= 0.01) &&
                    android.os.Build.VERSION.SDK_INT >= 23
                ) {
                    runCatching {
                        val params = playbackParams
                        params.speed = clampedSpeed.toFloat()
                        params.pitch = clampedPitch.toFloat()
                        playbackParams = params
                        if (!isPlaying) start()
                    }
                }
            }
            player = mediaPlayer
            currentAsset = assetPath
            currentSpeed = if (
                android.os.Build.VERSION.SDK_INT >= 23 &&
                    (kotlin.math.abs(clampedSpeed - 1.0) >= 0.01 ||
                        kotlin.math.abs(clampedPitch - 1.0) >= 0.01)
            ) {
                runCatching {
                    val actual = mediaPlayer.playbackParams.speed.toDouble()
                    if (kotlin.math.abs(actual - clampedSpeed) < 0.02) {
                        clampedSpeed
                    } else {
                        1.0
                    }
                }.getOrDefault(1.0)
            } else {
                1.0
            }
            isCompleted = false
            result.success(null)
        } catch (e: Exception) {
            releasePlayer()
            // A recording that is not in the package is a build defect, not a
            // silent no-op: the Dart side turns this into a visible message.
            result.error("ASSET_UNAVAILABLE", e.message ?: "Cannot play $assetPath", null)
        } finally {
            runCatching { descriptor?.close() }
        }
    }

    private class Grabacion(
        val descriptor: AssetFileDescriptor,
        val inicio: Long,
        val tamano: Long,
    )

    /**
     * La grabación suelta y, si no está, dentro de su banco. En Google Play van
     * sueltas las inglesas y agrupadas las gallegas y castellanas
     * (tools/bancos_android.py, O-20261227-5); el APK de pruebas, al revés
     * (tools/apk_unico.py, F-20261222-2).
     */
    private fun abrirGrabacion(lookupKey: String): Grabacion {
        try {
            val suelta = assets.openFd(lookupKey)
            return Grabacion(suelta, suelta.startOffset, suelta.length)
        } catch (e: java.io.IOException) {
            val carpeta = lookupKey.substringBeforeLast('/')
            val sitio = indiceDelBanco(carpeta)[lookupKey.substringAfterLast('/')]
                ?.split('\t') ?: throw e
            val banco = assets.openFd("$carpeta/banco_${sitio[0]}.bin")
            return Grabacion(
                banco,
                banco.startOffset + sitio[1].toLong(),
                sitio[2].toLong(),
            )
        }
    }

    /**
     * nombre -> «banco, posición, tamaño», sin partir: son más de 55.000 y solo se
     * parte la que suena. Vacío si la carpeta no lleva banco.
     */
    private fun indiceDelBanco(carpeta: String): Map<String, String> =
        indices.getOrPut(carpeta) {
            runCatching {
                assets.open("$carpeta/banco.idx").bufferedReader().useLines { linas ->
                    linas.filter { it.isNotBlank() }
                        .associate { it.substringBefore('\t') to it.substringAfter('\t') }
                }
            }.getOrDefault(emptyMap())
        }

    private val indices = mutableMapOf<String, Map<String, String>>()

    private fun releasePlayer() {
        runCatching {
            player?.apply {
                if (isPlaying) stop()
                release()
            }
        }
        player = null
        currentAsset = null
        currentSpeed = 1.0
        isCompleted = false
    }

    private fun flutterLoader() =
        io.flutter.FlutterInjector.instance().flutterLoader()

    @Deprecated("Deprecated in Java")
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        if (arBridge?.onActivityResult(requestCode, resultCode, data) == true) {
            return
        }
        @Suppress("DEPRECATION")
        super.onActivityResult(requestCode, resultCode, data)
    }

    override fun onDestroy() {
        releasePlayer()
        arBridge?.detach()
        arBridge = null
        channel?.setMethodCallHandler(null)
        channel = null
        super.onDestroy()
    }

    private var currentAsset: String? = null
    private var currentSpeed: Double = 1.0
    private var isCompleted: Boolean = false

    private companion object {
        const val CHANNEL = "com.earlify.descubreconlua/audio"
    }
}
