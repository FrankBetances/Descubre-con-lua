import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart' show rootBundle;

import '../../localization/app_language.dart';
import '../../localization/localized_string.dart';
import '../../localization/significados.dart';
import '../../theme/app_theme.dart';
import '../local_audio_player.dart' show AudioAssetException;
import '../offline_audio_service.dart';
import '../voice_id.dart';

/// El botón de escuchar de una tarjeta.
///
/// Existe porque el apoyo de voz estaba en dos sitios de toda la app —el pulso
/// y las palabras de vocabulario— y el resto de las tarjetas no tenían nada.
/// Para una maestra que no creció falando galego, oír la pronunciación modelo
/// antes de decirla en la asamblea es justo lo que hace útil una voz neuronal.
///
/// Se le pasa el TEXTO, no una ruta. La ruta la deriva [voiceAssetPath] del
/// propio texto, así que es imposible que la tarjeta enseñe una frase y suene
/// otra: si alguien edita la frase, cambia el identificador, la grabación vieja
/// deja de referenciarse y el gate de cobertura lo dice.
///
/// Si la grabación no está —una frase nueva sin sintetizar todavía— el botón
/// NO se pinta. No se pinta apagado ni con un aviso: una tarjeta con un altavoz
/// que no suena es peor que una tarjeta sin altavoz.
class BotonEscuchar extends StatefulWidget {
  final OfflineAudioService? audioService;

  /// El texto tal y como se ve en la tarjeta.
  final String texto;

  /// La lengua de la GRABACIÓN: `en` para el inglés.
  final AppLanguage language;

  /// La lengua de la PANTALLA, para «Escoitar» y lo que lee TalkBack. Hace
  /// falta cuando [language] es `en`: sin ella el rótulo salía «Escuchar»,
  /// en castellano, dentro de la app en gallego.
  final AppLanguage? interfaz;

  /// `slow` solo para palabras sueltas, que existen para ser imitadas.
  final VoiceStyle style;

  /// Con etiqueta («Escoitar») o solo el altavoz redondo.
  final bool compacto;

  /// Se pinta como una pastilla con el PROPIO texto dentro y un altavoz
  /// delante. Es lo que usan las palabras y las órdenes en inglés: la persona
  /// adulta ve lo que va a decir y lo oye en el mismo gesto. Manda sobre
  /// [compacto].
  final bool comoChip;

  /// Color de la pastilla cuando [comoChip]. Por defecto, el de la app.
  final Color? colorChip;

  /// Qué se está escuchando. Va al lector de pantalla, no a la vista.
  final String? descripcion;

  /// Lo que quiere decir, en gallego y castellano. Si está, DOS TOQUES en la
  /// pastilla lo dicen en la lengua de la pantalla: la familia o la docente
  /// que no sabe la palabra la oye en inglés con un toque y entiende qué es
  /// con dos. Además se ve escrito un momento, haya grabación o no.
  final LocalizedString? significado;

  /// P9.1: cuando `true` y [texto] es una frase inglesa (tiene espacios),
  /// muestra al lado el botón «Oír amodo / Oír despacio» que reproduce la
  /// versión `VoiceStyle.slow` (1.6), equivalente a `speakPhraseSlow` de Valeria.
  final bool conVozLenta;

  /// M4: avisa cuando la persona adulta pulsa para reproducir el audio.
  final VoidCallback? onEscoitar;

  const BotonEscuchar({
    super.key,
    required this.audioService,
    required this.texto,
    required this.language,
    this.interfaz,
    this.style = VoiceStyle.tutor,
    this.compacto = false,
    this.comoChip = false,
    this.colorChip,
    this.descripcion,
    this.significado,
    this.conVozLenta = false,
    this.onEscoitar,
  });

  static const _escuchar = LocalizedString(gl: 'Escoitar', es: 'Escuchar');
  static const _oirAmodo = LocalizedString(gl: 'Oír amodo', es: 'Oír despacio');
  static const _parar = LocalizedString(gl: 'Parar', es: 'Parar');

  /// Qué grabaciones de significado existen: se pregunta una vez por ruta.
  static final Map<String, bool> _existeSignificado = {};

  @override
  State<BotonEscuchar> createState() => _BotonEscucharState();
}

class _BotonEscucharState extends State<BotonEscuchar> {
  /// Qué grabaciones existen de verdad en el paquete. Se pregunta una vez por
  /// ruta y se recuerda: la lista del lector tiene una tarjeta por sección y
  /// preguntar en cada repintado sería E/S por fotograma.
  static final Map<String, bool> _existe = {};

  StreamSubscription<bool>? _sub;
  bool _sonando = false;
  bool _sonandoLenta = false;
  bool? _disponible;
  bool? _disponibleLenta;
  String? _rutaActiva;
  AssetBundle? _bundle;
  int _checkToken = 0;

  String get _ruta =>
      voiceAssetPath(widget.style, widget.texto, widget.language);

  String get _rutaEfectiva => _rutaActiva ?? _ruta;

  bool get _esFraseEn =>
      widget.conVozLenta &&
      widget.language == AppLanguage.en &&
      normalizeVoiceText(widget.texto).contains(' ');

  String get _rutaLenta =>
      voiceAssetPath(VoiceStyle.slow, widget.texto, widget.language);

  @override
  void initState() {
    super.initState();
    _escuchar();
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final b = DefaultAssetBundle.of(context);
    if (!identical(b, _bundle)) {
      _bundle = b;
      _comprobar(b);
    }
  }

  @override
  void didUpdateWidget(BotonEscuchar oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.texto != widget.texto ||
        oldWidget.language != widget.language ||
        oldWidget.style != widget.style ||
        oldWidget.conVozLenta != widget.conVozLenta) {
      _rutaActiva = null;
      _comprobar(_bundle ?? DefaultAssetBundle.of(context));
    }
    if (oldWidget.audioService != widget.audioService) _escuchar();
  }

  void _escuchar() {
    _sub?.cancel();
    final servicio = widget.audioService;
    if (servicio == null) return;
    void syncFromService(bool playing) {
      final current = servicio.currentAssetPath;
      final efectiva = _rutaEfectiva;
      final lenta = _esFraseEn &&
          playing &&
          (current == _rutaLenta ||
              (current == efectiva && servicio.currentSpeed < 0.95));
      _sonandoLenta = lenta;
      _sonando = playing && current == efectiva && !lenta;
    }

    syncFromService(servicio.isPlaying);
    _sub = servicio.isPlayingStream.listen((playing) {
      if (!mounted) return;
      setState(() => syncFromService(playing));
    });
  }

  Future<bool> _cargarAsset(AssetBundle bundle, String ruta) async {
    final usarCache = identical(bundle, rootBundle);
    if (usarCache) {
      final recordado = _existe[ruta];
      if (recordado != null) return recordado;
    }
    final hay = await vozSuelta(bundle, ruta);
    if (usarCache) _existe[ruta] = hay;
    return hay;
  }

  Future<void> _comprobar(AssetBundle bundle) async {
    final token = ++_checkToken;
    final candidatos =
        voiceAssetCandidates(widget.style, widget.texto, widget.language);
    String? activa;
    for (final c in candidatos) {
      if (await _cargarAsset(bundle, c)) {
        activa = c;
        break;
      }
    }
    var enBanco = false;
    if (activa == null) {
      for (final c in candidatos) {
        if (await vozEnBanco(bundle, c)) {
          activa = c;
          enBanco = true;
          break;
        }
      }
    }
    final esLenta = _esFraseEn;
    final rutaLenta = _rutaLenta;
    final hayLenta = esLenta &&
        (enBanco
            ? await vozEnBanco(bundle, rutaLenta)
            : await _cargarAsset(bundle, rutaLenta));
    if (!mounted || _checkToken != token) return;
    final servicio = widget.audioService;
    final playing = servicio?.isPlaying ?? false;
    final current = servicio?.currentAssetPath;
    final efectiva = activa ?? _ruta;
    final lentaSonando = esLenta &&
        playing &&
        (current == rutaLenta ||
            (current == efectiva && (servicio?.currentSpeed ?? 1.0) < 0.95));
    setState(() {
      _rutaActiva = activa;
      _disponible = activa != null;
      _disponibleLenta = hayLenta;
      _sonandoLenta = lentaSonando;
      _sonando = playing && current == efectiva && !lentaSonando;
    });
  }

  @override
  void dispose() {
    _sub?.cancel();
    super.dispose();
  }

  /// El suyo, o el del diccionario de significados (F7).
  LocalizedString? get _significado =>
      widget.significado ?? Significados.de(widget.texto);

  Future<void> _pulsar() async {
    final servicio = widget.audioService;
    if (servicio == null) return;
    if (_sonando) {
      await servicio.stop();
      return;
    }
    // Parar lo anterior antes de empezar: si no, dos tarjetas seguidas dejan
    // dos voces hablando encima.
    if (servicio.isPlaying) await servicio.stop();
    widget.onEscoitar?.call();
    final primary = _rutaEfectiva;
    final candidates = <String>[
      primary,
      ...voiceAssetCandidates(widget.style, widget.texto, widget.language)
          .where((c) => c != primary),
    ];
    for (final path in candidates) {
      try {
        await servicio.playAsset(path);
        if (mounted && path != primary) {
          setState(() => _rutaActiva = path);
        }
        return;
      } on AudioAssetException {
        // Probar siguiente ruta alternativa offline si la principal falló.
      }
    }
  }

  Future<void> _pulsarLento() async {
    final servicio = widget.audioService;
    if (servicio == null) return;
    if (_sonandoLenta) {
      await servicio.stop();
      return;
    }
    if (servicio.isPlaying) await servicio.stop();
    widget.onEscoitar?.call();
    try {
      await servicio.playAsset(_rutaLenta);
    } on AudioAssetException {
      try {
        await servicio.playAsset(_rutaEfectiva, speed: 0.7);
      } on AudioAssetException {
        // Evitar fallo sin capturar si ninguna ruta lenta está disponible.
      }
    }
  }

  /// Dos toques: el significado en la lengua de la pantalla. Primero se busca
  /// en el paquete de recursos de voz (`assets/voice_pack/`, donde van los
  /// significados de las palabras del curso) y, si no, en la voz de siempre.
  Future<void> _significar() async {
    final significado = _significado;
    if (significado == null) return;
    final lingua = widget.interfaz ??
        (widget.language == AppLanguage.en ? AppLanguage.gl : widget.language);
    final texto = significado.resolve(lingua);
    if (texto.trim().isEmpty) return;
    ScaffoldMessenger.maybeOf(context)
      ?..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(
        content: Text('${widget.texto}: $texto'),
        duration: const Duration(seconds: 2),
      ));
    final servicio = widget.audioService;
    if (servicio == null) return;
    final base = voiceAssetPath(VoiceStyle.tutor, texto, lingua);
    for (final ruta in [
      base.replaceFirst('assets/voice/', 'assets/voice_pack/'),
      base,
    ]) {
      var hay = BotonEscuchar._existeSignificado[ruta];
      if (hay == null) {
        hay = await hayVoz(rootBundle, ruta);
        BotonEscuchar._existeSignificado[ruta] = hay;
      }
      if (hay) {
        if (servicio.isPlaying) await servicio.stop();
        await servicio.playAsset(ruta);
        return;
      }
    }
  }

  /// La pastilla sin altavoz: el texto en inglés se lee igual, pero no se
  /// puede pulsar. Es lo que se ve mientras una grabación todavía no existe.
  ///
  /// Una palabra del léxico es CONTENIDO; el altavoz es el añadido. Esconder la
  /// palabra entera por no tener todavía su grabación dejaba el apartado
  /// «Léxico e comandos TPR en inglés» con el rótulo puesto y nada debajo.
  Widget _chipMudo(BuildContext context) {
    final color = widget.colorChip ?? context.acento;
    return Container(
      constraints: const BoxConstraints(minHeight: AppTheme.touchMin),
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 12),
      decoration: BoxDecoration(
        // Opaco: sobre una tarjeta ya teñida, un fondo translúcido se oscurecía
        // y el texto dejaba de pasar AA.
        color: Color.alphaBlend(color.withAlpha(12), Colors.white),
        borderRadius: BorderRadius.circular(AppTheme.radiusField),
        border: Border.all(color: color.withAlpha(50)),
      ),
      // Sin grabación, en gris de texto: se lee entero (7,56:1) y no parece
      // que se pueda pulsar.
      child: _textoChip(AppTheme.textSecondary),
    );
  }

  /// Una palabra sola no se parte por la mitad («Toothbru-sh»): si no cabe, se
  /// encoge. Una frase sigue partiéndose por sus espacios.
  Widget _textoChip(Color color) {
    final sola = !widget.texto.trim().contains(' ');
    final texto = Text(
      widget.texto,
      softWrap: !sola,
      style: TextStyle(
        fontSize: 14,
        fontWeight: FontWeight.w700,
        color: color,
      ),
    );
    return sola ? FittedBox(fit: BoxFit.scaleDown, child: texto) : texto;
  }

  Widget _botonLento(BuildContext context) {
    final lingua = widget.interfaz ?? widget.language;
    final etiqueta =
        (_sonandoLenta ? BotonEscuchar._parar : BotonEscuchar._oirAmodo)
            .resolve(lingua);
    final color = widget.colorChip ?? context.acento;
    return Semantics(
      container: true,
      button: true,
      label: '$etiqueta: ${widget.descripcion ?? widget.texto}',
      child: Material(
        color: _sonandoLenta
            ? color
            : Color.alphaBlend(color.withAlpha(14), Colors.white),
        borderRadius: BorderRadius.circular(AppTheme.radiusField),
        child: InkWell(
          onTap: _pulsarLento,
          borderRadius: BorderRadius.circular(AppTheme.radiusField),
          child: Container(
            constraints: const BoxConstraints(minHeight: AppTheme.touchMin),
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(AppTheme.radiusField),
              border: Border.all(color: color.withAlpha(80)),
            ),
            child: Row(
              mainAxisSize: MainAxisSize.min,
              children: [
                Icon(
                  _sonandoLenta
                      ? Icons.stop_rounded
                      : Icons.slow_motion_video_rounded,
                  size: 18,
                  color: _sonandoLenta ? Colors.white : color,
                ),
                const SizedBox(width: 5),
                // Con letra grande la etiqueta baja de línea en vez de
                // salirse del botón (ux a escala 1.8).
                Flexible(
                  child: Text(
                    etiqueta,
                    style: TextStyle(
                      fontSize: 13.5,
                      fontWeight: FontWeight.w700,
                      color: _sonandoLenta ? Colors.white : color,
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final mostrarLenta =
        _esFraseEn && widget.audioService != null && _disponibleLenta == true;
    if (widget.audioService == null || _disponible != true) {
      // En modo pastilla se queda el texto, sin altavoz. En los demás modos el
      // botón desaparece entero: un altavoz suelto que no suena no aporta nada.
      final base =
          widget.comoChip ? _chipMudo(context) : const SizedBox.shrink();
      if (!mostrarLenta) return base;
      return Wrap(
        spacing: 8,
        runSpacing: 6,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [if (widget.comoChip) base, _botonLento(context)],
      );
    }

    final etiqueta = (_sonando ? BotonEscuchar._parar : BotonEscuchar._escuchar)
        .resolve(widget.interfaz ?? widget.language);
    final icono = _sonando ? Icons.stop_rounded : Icons.volume_up_rounded;

    Widget conLento(Widget principal) => mostrarLenta
        ? Wrap(
            spacing: 8,
            runSpacing: 6,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [principal, _botonLento(context)],
          )
        : principal;

    if (widget.comoChip) {
      final color = widget.colorChip ?? context.acento;
      return conLento(Semantics(
        // Un nodo propio, con el tamaño del botón: sin él, la etiqueta se
        // fundía con la del antecesor y TalkBack recibía otro rectángulo.
        container: true,
        button: true,
        label: '$etiqueta: ${widget.descripcion ?? widget.texto}',
        child: Material(
          // Opaco por lo mismo que la pastilla muda: el acento encima da
          // 4,75:1 en docentes y 4,62:1 en familias, esté donde esté.
          color: _sonando
              ? color
              : Color.alphaBlend(color.withAlpha(20), Colors.white),
          borderRadius: BorderRadius.circular(AppTheme.radiusField),
          child: InkWell(
            onTap: _pulsar,
            onDoubleTap: _significado == null ? null : _significar,
            borderRadius: BorderRadius.circular(AppTheme.radiusField),
            child: Container(
              constraints: const BoxConstraints(minHeight: AppTheme.touchMin),
              padding: const EdgeInsets.symmetric(horizontal: 12),
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(AppTheme.radiusField),
                border: Border.all(color: color.withAlpha(90)),
              ),
              child: Row(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Icon(icono, size: 18, color: _sonando ? Colors.white : color),
                  const SizedBox(width: 6),
                  // El texto en inglés NO se recorta: si no cabe entero, se
                  // parte en dos líneas. Una orden a medias no se puede decir.
                  Flexible(
                    child: _textoChip(_sonando ? Colors.white : color),
                  ),
                ],
              ),
            ),
          ),
        ),
      ));
    }

    if (widget.compacto) {
      return conLento(Semantics(
        // Un nodo propio, con el tamaño del botón: sin él, la etiqueta se
        // fundía con la del antecesor y TalkBack recibía otro rectángulo.
        container: true,
        button: true,
        label: widget.descripcion == null
            ? etiqueta
            : '$etiqueta: ${widget.descripcion}',
        child: Material(
          color: _sonando ? context.acento : context.acentoTint,
          shape: const CircleBorder(),
          child: InkWell(
            onTap: _pulsar,
            onDoubleTap: _significado == null ? null : _significar,
            customBorder: const CircleBorder(),
            // 48 dp: el mínimo que se puede pulsar con seguridad, y la mano de
            // una maestra en una asamblea no apunta fino.
            child: SizedBox(
              width: AppTheme.touchMin,
              height: AppTheme.touchMin,
              child: Icon(
                icono,
                size: 22,
                color: _sonando ? Colors.white : context.acento,
              ),
            ),
          ),
        ),
      ));
    }

    return conLento(Semantics(
      container: true,
      button: true,
      label: widget.descripcion == null
          ? etiqueta
          : '$etiqueta: ${widget.descripcion}',
      child: TextButton.icon(
        onPressed: _pulsar,
        icon: Icon(icono, size: 20),
        label: Text(etiqueta),
        style: TextButton.styleFrom(
          foregroundColor: context.acento,
          backgroundColor: context.acentoTint,
          minimumSize: const Size(0, AppTheme.touchMin),
          padding: const EdgeInsets.symmetric(horizontal: AppTheme.spaceLg),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(AppTheme.radiusField),
          ),
        ),
      ),
    ));
  }
}
