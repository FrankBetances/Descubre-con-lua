import 'dart:convert';
import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../audio/local_audio_player.dart' show AudioAssetException;
import '../audio/offline_audio_service.dart';
import '../audio/voice_id.dart';
import '../brand/imaxe_escena.dart';
import '../brand/lua_valeria.dart';
import '../localization/app_language.dart';
import '../localization/localized_string.dart';
import '../theme/app_theme.dart';
import 'celebracion_xuntos.dart';
import 'movimiento.dart';

/// O-20261224-1: tocar la imagen que responde se celebra; lo demás anima a
/// volver a escuchar. Nada penaliza y nada se guarda: los aciertos viven en la
/// pantalla.

/// Los textos de Lúa: assets/content/premios/animos.json.
class AnimosLua {
  AnimosLua._(this._listas);

  static const asset = 'assets/content/premios/animos.json';
  static AnimosLua? _lidos;

  /// Lo ya leído, o `null` si aún no ha cargado.
  static AnimosLua? get lidos => _lidos;

  final Map<String, List<LocalizedString>> _listas;

  static Future<AnimosLua> cargar() async {
    final m = _lidos;
    if (m != null) return m;
    final j = jsonDecode(await rootBundle.loadString(asset)) as Map;
    return _lidos = AnimosLua._({
      for (final e in j.entries)
        if (e.value is List)
          e.key as String: [
            for (final x in e.value as List)
              LocalizedString.fromJson((x as Map).cast<String, dynamic>()),
          ],
    });
  }

  /// El texto de [lista] que toca: el mismo para la misma [semente] y [volta].
  String texto(String lista, String semente, int volta, AppLanguage lang) {
    final l = _listas[lista];
    if (l == null || l.isEmpty) return '';
    final i = (int.parse(fnv1a32(semente), radix: 16) + volta) % l.length;
    return l[i].resolve(lang);
  }
}

/// Una de las imágenes que se pueden tocar.
class OpcionToca {
  const OpcionToca({
    required this.id,
    required this.en,
    required this.significado,
    this.lamina,
    this.debuxo,
    this.rotulo,
  });

  final String id;

  /// La palabra inglesa que suena al acertar.
  final String en;
  final LocalizedString significado;

  /// Clave de [LaminaPalabra].
  final String? lamina;

  /// El dibujo propio, cuando no hay lámina.
  final WidgetBuilder? debuxo;

  /// Lo que se escribe bajo la imagen con [TocaECelebra.conPalabra] en lugar
  /// de [en].
  final String? rotulo;
}

/// La imagen de una opción en un cuadrado de [lado].
class _Imaxe extends StatelessWidget {
  const _Imaxe({
    super.key,
    required this.opcion,
    required this.language,
    required this.lado,
  });

  final OpcionToca opcion;
  final AppLanguage language;
  final double lado;

  @override
  Widget build(BuildContext context) {
    final lamina = opcion.lamina;
    final Widget contido;
    if (lamina != null) {
      contido = LaminaPalabra(
        clave: lamina,
        significado: opcion.significado.resolve(language),
        lang: language,
        ancho: lado,
      );
    } else if (opcion.debuxo != null) {
      contido = opcion.debuxo!(context);
    } else {
      contido = Text(
        opcion.en,
        style: const TextStyle(fontSize: 24, fontWeight: FontWeight.w700),
      );
    }
    return SizedBox(
      width: lado,
      height: lado,
      child: FittedBox(child: contido),
    );
  }
}

/// Las imágenes de una pregunta, que se tocan.
class TocaECelebra extends StatefulWidget {
  const TocaECelebra({
    super.key,
    required this.preguntaId,
    required this.opciones,
    this.respuesta,
    required this.language,
    required this.audioService,
    required this.onAcerto,
    required this.prefixoClave,
    this.onRepetir,
    this.columnas,
    this.conPalabra = false,
    this.soar,
    this.onSenAcerto,
    this.onPrimeiroToque,
    this.senAvaliar,
    this.debaixo,
    this.senMarco,
    this.ladoMaximo,
    this.soImaxe = false,
    this.senMensaxe = false,
    this.segundoToque,
  });

  /// Al cambiar, se empieza de nuevo.
  final String preguntaId;
  final List<OpcionToca> opciones;

  /// El [OpcionToca.id] que responde. Con `null`, cualquier imagen es buena.
  final String? respuesta;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  /// Una sola vez por pregunta; sin [respuesta], una por cada imagen nueva.
  final ValueChanged<OpcionToca> onAcerto;

  /// Vuelve a sonar la pregunta.
  final VoidCallback? onRepetir;

  /// Claves: `<prefixo>_<id>`, `_repetir`, `_acerto`, `_animo` y `_axuda`.
  final String prefixoClave;

  /// Columnas; por defecto, todas las opciones en una fila.
  final int? columnas;

  /// Enseña la palabra inglesa bajo la imagen.
  final bool conPalabra;

  /// Hace sonar la palabra acertada en lugar de la grabación inglesa.
  final Future<void> Function(OpcionToca)? soar;

  /// Cada toque que no acierta. O-20261224-1: no se guarda ni se enseña.
  final VoidCallback? onSenAcerto;

  /// O-20270101-1: si la primera imagen que toca es la buena. Una sola vez por
  /// pregunta, y solo si hay [respuesta]: con eso sabe Lúa si hay que repetir.
  final ValueChanged<bool>? onPrimeiroToque;

  /// Si está, tocar una imagen no se evalúa: solo llama a esto.
  final VoidCallback? senAvaliar;

  /// El ancho de una lámina sola que se toca tal cual, sin tarjeta: así
  /// conserva el tamaño y el dibujo que tenía antes de poder tocarse.
  final double? senMarco;

  /// El ancho mayor de cada tarjeta; por defecto, [_ladoMaximo].
  final double? ladoMaximo;

  /// Solo la imagen, con el ancho de [senMarco] y sin el mensaje de Lúa
  /// debajo: para una casilla pequeña que se mide por dentro.
  final bool soImaxe;

  /// Sin el mensaje de Lúa debajo: lo pone quien la usa.
  final bool senMensaxe;

  /// Cada toque, antes de evaluarlo. Con `true` ya está atendido: es el
  /// segundo toque, que dice el significado (O-20261227-5).
  final bool Function(OpcionToca)? segundoToque;

  /// Lo que va bajo cada imagen y se toca aparte.
  final Widget Function(OpcionToca)? debaixo;

  @override
  State<TocaECelebra> createState() => _TocaECelebraState();
}

class _TocaECelebraState extends State<TocaECelebra>
    with TickerProviderStateMixin {
  static const _oco = 8.0;
  static const _ladoMaximo = 280.0;
  static const _ladoSola = 170.0;

  late final AnimationController _salto = AnimationController(
      vsync: this, duration: const Duration(milliseconds: 1500));
  late final AnimationController _mece = AnimationController(
      vsync: this, duration: const Duration(milliseconds: 600));

  /// La imagen cambia de sitio en el árbol al empezar a latir: con clave
  /// global no se vuelve a cargar.
  final _imaxes = <String, GlobalKey>{};

  AnimosLua? _animos = AnimosLua.lidos;
  bool _acertado = false;

  /// Sin respuesta: las imágenes ya tocadas y la última.
  final _tocadas = <String>{};
  String? _ultima;
  int _probas = 0;
  int _botes = 0;
  String? _mecida;

  @override
  void initState() {
    super.initState();
    if (_animos == null) {
      AnimosLua.cargar().then((a) {
        if (mounted) setState(() => _animos = a);
      }, onError: (Object _) {});
    }
  }

  @override
  void didUpdateWidget(TocaECelebra old) {
    super.didUpdateWidget(old);
    if (old.preguntaId != widget.preguntaId) {
      _acertado = false;
      _tocadas.clear();
      _ultima = null;
      _probas = 0;
      _botes = 0;
      _mecida = null;
      _imaxes.clear();
      _salto.reset();
      _mece.reset();
    }
  }

  @override
  void dispose() {
    _salto.dispose();
    _mece.dispose();
    super.dispose();
  }

  void _tocar(OpcionToca o) {
    final antes = widget.senAvaliar;
    if (antes != null) {
      antes();
      return;
    }
    if (widget.segundoToque?.call(o) ?? false) return;
    final quieto = movimientoQuieto(context);
    final libre = widget.respuesta == null;
    if (!libre && !_acertado && _probas == 0) {
      widget.onPrimeiroToque?.call(o.id == widget.respuesta);
    }
    if (libre || o.id == widget.respuesta) {
      final primeira = libre ? !_tocadas.contains(o.id) : !_acertado;
      setState(() {
        _tocadas.add(o.id);
        _ultima = o.id;
        _acertado = true;
        _botes++;
      });
      if (!quieto) _salto.forward(from: 0);
      final propia = widget.soar;
      propia == null ? _soar(o.en) : propia(o);
      if (primeira) widget.onAcerto(o);
    } else {
      setState(() {
        _mecida = o.id;
        if (!_acertado) _probas++;
      });
      if (!quieto) _mece.forward(from: 0);
      if (!_acertado) widget.onSenAcerto?.call();
    }
  }

  Future<void> _soar(String en) async {
    final servizo = widget.audioService;
    if (servizo == null) return;
    try {
      if (servizo.isPlaying) await servizo.stop();
      for (final ruta in voiceAssetCandidates(
          estiloIngles(en, paraNeno: true), en, AppLanguage.en)) {
        try {
          await servizo.playAsset(ruta);
          return;
        } on AudioAssetException {
          // La siguiente grabación de la misma palabra.
        }
      }
    } catch (_) {
      // Sin voz, la celebración se ve igual.
    }
  }

  @override
  Widget build(BuildContext context) {
    final quieto = movimientoQuieto(context);
    if (widget.soImaxe) {
      return Stack(
        children: [
          _opcion(widget.opciones.first, widget.senMarco ?? 78, quieto),
          if (_acertado && !quieto) _confeti(),
        ],
      );
    }
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Stack(
          children: [
            Padding(
              padding: EdgeInsets.symmetric(
                  vertical: widget.senMarco == null ? 16 : 0),
              child: LayoutBuilder(builder: (context, c) {
                final n = math.max(widget.opciones.length, 1);
                final caben = math.max(
                    1, (c.maxWidth + _oco) ~/ (AppTheme.touchMin + _oco));
                final cols = math.max(1, math.min(widget.columnas ?? n, caben));
                // Una imagen sola no crece hasta tapar el texto de debajo.
                final ancho = math.min(
                    widget.senMarco ??
                        widget.ladoMaximo ??
                        (n == 1 ? _ladoSola : _ladoMaximo),
                    (c.maxWidth - _oco * (cols - 1)) / cols);
                return SizedBox(
                  width: double.infinity,
                  child: Center(
                    child: SizedBox(
                      // Medio punto de más: que el redondeo no parta la fila.
                      width: ancho * cols + _oco * (cols - 1) + 0.5,
                      child: Wrap(
                        alignment: WrapAlignment.center,
                        spacing: _oco,
                        runSpacing: _oco,
                        children: [
                          for (final o in widget.opciones)
                            _opcion(o, ancho, quieto),
                        ],
                      ),
                    ),
                  ),
                );
              }),
            ),
            if (_acertado && !quieto) _confeti(),
          ],
        ),
        if (widget.senMensaxe)
          const SizedBox.shrink()
        else if (quieto)
          _mensaxe()
        else
          AnimatedSize(
            duration: const Duration(milliseconds: 200),
            curve: Curves.easeOut,
            alignment: Alignment.topCenter,
            clipBehavior: Clip.none,
            // O-20261224-1: sin recorte, para el salto de Lúa. Por eso el
            // mensaje aparece cuando el hueco ya está abierto: antes se
            // pintaba encima de lo de abajo.
            child: TweenAnimationBuilder<double>(
              key: ValueKey(_acertado || _probas > 0),
              tween: Tween(begin: 0, end: 1),
              duration: const Duration(milliseconds: 400),
              curve: const Interval(0.5, 1),
              builder: (context, v, child) => Opacity(opacity: v, child: child),
              child: _mensaxe(),
            ),
          ),
      ],
    );
  }

  Widget _confeti() => Positioned.fill(
        child: IgnorePointer(
          child: ClipRect(
            child: Confeti(
                // Sin respuesta, cada imagen nueva vuelve a llover.
                key: ValueKey('confeti_${widget.preguntaId}'
                    '${_tocadas.length > 1 ? '_${_tocadas.length}' : ''}'),
                cores: coresCelebracion),
          ),
        ),
      );

  Widget _opcion(OpcionToca o, double ancho, bool quieto) {
    final buena = o.id == widget.respuesta;
    final celebrada =
        widget.respuesta == null ? _tocadas.contains(o.id) : buena && _acertado;
    final salta = celebrada && o.id == _ultima;
    final axudada = buena && !_acertado && _probas >= 2;
    final Color borde = celebrada
        ? AppTheme.successInk
        : axudada && quieto
            ? AppTheme.petroleo
            : AppTheme.border;

    Widget tarxeta = Container(
      padding: const EdgeInsets.all(3),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: borde, width: 3),
        boxShadow: axudada && quieto
            ? [
                BoxShadow(
                  color: AppTheme.petroleo.withValues(alpha: 0.35),
                  blurRadius: 10,
                  spreadRadius: 2,
                ),
              ]
            : null,
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          // 3 de relleno y 3 de borde a cada lado.
          _Imaxe(
            key: _imaxes.putIfAbsent(o.id, GlobalKey.new),
            opcion: o,
            language: widget.language,
            lado: math.max(0, ancho - 12),
          ),
          if (widget.conPalabra)
            SizedBox(
              width: math.max(0, ancho - 12),
              child: FittedBox(
                fit: BoxFit.scaleDown,
                child: Text(
                  o.rotulo ?? o.en,
                  style: const TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.w700,
                    color: AppTheme.tinta,
                  ),
                ),
              ),
            ),
        ],
      ),
    );
    if (widget.senMarco != null && o.lamina != null) {
      tarxeta = Center(
        child: LaminaPalabra(
          key: _imaxes.putIfAbsent(o.id, GlobalKey.new),
          clave: o.lamina!,
          significado: o.significado.resolve(widget.language),
          lang: widget.language,
          ancho: ancho.floorToDouble(),
        ),
      );
    }
    if (axudada) tarxeta = Latido(child: tarxeta);

    final imaxe = SizedBox(
      width: ancho,
      child: Semantics(
        container: true,
        button: true,
        label: o.significado.resolve(widget.language),
        onTap: () => _tocar(o),
        excludeSemantics: true,
        child: GestureDetector(
          key: Key('${widget.prefixoClave}_${o.id}'),
          behavior: HitTestBehavior.opaque,
          onTap: () => _tocar(o),
          child: AnimatedBuilder(
            animation: Listenable.merge([_salto, _mece]),
            builder: (context, child) {
              var dx = 0.0, dy = 0.0, escala = 1.0;
              if (salta && _salto.isAnimating) {
                final t = _salto.value;
                escala = 1 + 0.12 * math.sin(math.pi * t);
                dy = -12 * math.sin(3 * math.pi * t).abs() * (1 - t);
              } else if (o.id == _mecida && _mece.isAnimating) {
                final t = _mece.value;
                dx = 6 * math.sin(4 * math.pi * t) * (1 - t);
              }
              return Transform.translate(
                offset: Offset(dx, dy),
                child: Transform.scale(scale: escala, child: child),
              );
            },
            child: IgnorePointer(child: tarxeta),
          ),
        ),
      ),
    );
    final debaixo = widget.debaixo;
    if (debaixo == null) return imaxe;
    return SizedBox(
      width: ancho,
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [imaxe, const SizedBox(height: 6), debaixo(o)],
      ),
    );
  }

  Widget _mensaxe() {
    if (!_acertado && _probas == 0) {
      return const SizedBox(width: double.infinity);
    }
    final a = _animos;
    final id = widget.preguntaId;
    final lang = widget.language;
    final p = widget.prefixoClave;

    Widget texto(String clave, String t) => Text(
          t,
          key: Key('${p}_$clave'),
          style: const TextStyle(
            fontSize: 17,
            fontWeight: FontWeight.w700,
            color: AppTheme.tinta,
            height: 1.3,
          ),
        );

    return Padding(
      padding: const EdgeInsets.only(top: 8),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Row(
            children: [
              ExcludeSemantics(
                child: SaltoLua(
                  key: ValueKey('lua_${id}_$_acertado'),
                  alEntrar: _acertado,
                  disparo: _botes,
                  child: MedallonLua(
                    tam: 72,
                    child: LuaValeria(
                      ancho: 52,
                      cara: _acertado ? CaraLua.love : CaraLua.neutral,
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Semantics(
                  container: true,
                  liveRegion: true,
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      // Solo de la pregunta: igual a la primera que después.
                      if (a != null && _acertado)
                        texto('acerto', a.texto('acerto', id, 0, lang)),
                      if (a != null && !_acertado)
                        texto('animo', a.texto('animo', id, _probas - 1, lang)),
                      if (a != null && !_acertado && _probas >= 2) ...[
                        const SizedBox(height: 6),
                        texto('axuda', a.texto('axuda', id, _probas - 2, lang)),
                      ],
                    ],
                  ),
                ),
              ),
            ],
          ),
          if (!_acertado && widget.onRepetir != null) ...[
            const SizedBox(height: 8),
            TextButton.icon(
              key: Key('${p}_repetir'),
              onPressed: widget.onRepetir,
              icon: const Icon(Icons.volume_up_rounded),
              label: Text(lang == AppLanguage.gl
                  ? 'Escoitar outra vez'
                  : 'Escuchar otra vez'),
              style: TextButton.styleFrom(
                foregroundColor: AppTheme.petroleo,
                backgroundColor: AppTheme.primaryLight,
                minimumSize: const Size(0, AppTheme.touchMin),
              ),
            ),
          ],
        ],
      ),
    );
  }
}

/// El final de la tarea: se felicita por cada imagen encontrada, juntas. Sin
/// números.
class FelicitacionAcertos extends StatefulWidget {
  const FelicitacionAcertos({
    super.key,
    required this.acertos,
    required this.language,
    this.steam,
    this.nome,
    this.confeti = true,
    this.deXogo = false,
  });

  /// En orden de acierto; los repetidos por id se enseñan una vez.
  final List<OpcionToca> acertos;
  final AppLanguage language;

  /// El tema STEAM de la semana.
  final String? steam;
  final String? nome;
  final bool confeti;

  /// O-20261227-1: en un juego se mira, se traza y se pinta; no se felicita
  /// por haber escuchado.
  final bool deXogo;

  @override
  State<FelicitacionAcertos> createState() => _FelicitacionAcertosState();
}

class _FelicitacionAcertosState extends State<FelicitacionAcertos> {
  AnimosLua? _animos = AnimosLua.lidos;

  @override
  void initState() {
    super.initState();
    if (_animos == null) {
      AnimosLua.cargar().then((a) {
        if (mounted) setState(() => _animos = a);
      }, onError: (Object _) {});
    }
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final vistos = <String>{};
    final acertos = [
      for (final o in widget.acertos)
        if (vistos.add(o.id)) o,
    ];
    final semente = vistos.join('|');
    final steam = widget.steam?.trim() ?? '';
    final nome = widget.nome?.trim() ?? '';
    final titular = _animos?.texto(
            '${widget.deXogo ? 'final_xogo' : 'final'}'
            '${acertos.isEmpty ? '_sen_acertos' : ''}',
            semente,
            0,
            lang) ??
        '';
    final saudo = _animos?.texto('nome', semente, 0, lang) ?? '';

    const estilo = TextStyle(
      fontSize: 16,
      fontWeight: FontWeight.w700,
      color: AppTheme.tinta,
      height: 1.3,
    );
    final corpo = <Widget>[
      if (nome.isNotEmpty && saudo.isNotEmpty)
        Text(saudo.replaceAll('{nome}', nome),
            textAlign: TextAlign.center, style: estilo),
      if (acertos.isNotEmpty)
        Wrap(
          key: const Key('acertos_laminas'),
          alignment: WrapAlignment.center,
          spacing: 8,
          runSpacing: 8,
          children: [
            for (final o in acertos)
              Semantics(
                container: true,
                image: true,
                label: o.significado.resolve(lang),
                excludeSemantics: true,
                child: Container(
                  padding: const EdgeInsets.all(4),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(16),
                  ),
                  child: _Imaxe(opcion: o, language: lang, lado: 72),
                ),
              ),
          ],
        ),
      if (steam.isNotEmpty)
        Text('STEAM: $steam', textAlign: TextAlign.center, style: estilo),
    ];

    return Semantics(
      container: true,
      liveRegion: true,
      child: CelebracionXuntos(
        titular: titular,
        language: lang,
        confeti: widget.confeti,
        child: corpo.isEmpty
            ? null
            : Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  for (var i = 0; i < corpo.length; i++) ...[
                    if (i > 0) const SizedBox(height: 10),
                    corpo[i],
                  ],
                ],
              ),
      ),
    );
  }
}
