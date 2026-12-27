import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/repetir_ingles.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/brand/lua_valeria.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/celebracion_xuntos.dart';
import '../../../core/widgets/movimiento.dart';
import '../../../core/widgets/toca_e_celebra.dart';
import '../../../data/models/xogo_model.dart';
import 'xogos_debuxo.dart';

/// Las palabras de contar, todas con voz.
const numerosEn = [
  'one', 'two', 'three', 'four', 'five', 'six', //
  'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve',
];

/// O-20261227-1: un paso de juego dentro de la lección: el juego, su frase en
/// inglés con voz y, al acabarlo, la celebración. Nada penaliza y nada se
/// guarda.
class VistaXogo extends StatefulWidget {
  final PasoXogo xogo;

  /// Cambia con cada paso: siembra el orden en que salen las cosas.
  final String id;
  final AppLanguage lang;
  final OfflineAudioService? audioService;
  final ValueChanged<OpcionToca> onAcerto;

  /// La frase pequeña, arriba.
  final Widget titulo;

  /// Lo alto de la hoja: el juego se hace tan grande como quepa.
  final double altoFolla;

  /// Abre lo que necesita la persona adulta para hacerlo de verdad.
  final VoidCallback? onAdulto;

  const VistaXogo({
    super.key,
    required this.titulo,
    required this.altoFolla,
    required this.xogo,
    required this.id,
    required this.lang,
    required this.audioService,
    required this.onAcerto,
    this.onAdulto,
  });

  @override
  State<VistaXogo> createState() => _VistaXogoState();
}

class _VistaXogoState extends State<VistaXogo> {
  AnimosLua? _animos = AnimosLua.lidos;
  bool _feito = false;
  int _probas = 0;

  @override
  void initState() {
    super.initState();
    if (_animos == null) {
      AnimosLua.cargar().then((a) {
        if (mounted) setState(() => _animos = a);
      }, onError: (Object _) {});
    }
  }

  OpcionToca _opcion(int i, LaminaXogo l) => OpcionToca(
      id: '$i', en: l.en, significado: l.significado, lamina: l.clave);

  void _soar(String en) {
    repetirEnIngles(widget.audioService, en).catchError((Object _) {});
  }

  /// El dibujo que se acaba de tocar, y el que acaba de decir qué significa.
  String? _tocado;
  LaminaXogo? _dito;

  bool _segundo(String id, LaminaXogo l) {
    final si = _tocado == id;
    // Tras el significado, el toque siguiente vuelve a ser el primero.
    _tocado = si ? null : id;
    if (si || _dito != null) setState(() => _dito = si ? l : null);
    if (si) {
      dicirSignificado(widget.audioService, l.significado.resolve(widget.lang),
              widget.lang)
          .catchError((Object _) {});
    }
    return si;
  }

  /// Un dibujo que ya está hecho: un toque, en inglés; el segundo, lo que
  /// significa.
  void _dicir(String id, LaminaXogo l) {
    if (!_segundo(id, l)) _soar(l.en);
  }

  /// Sin el dibujo que no acierta en el mensaje: solo se anima.
  void _outraVez() {
    if (!_feito) setState(() => _probas++);
  }

  void _rematar() {
    if (_feito) return;
    setState(() => _feito = true);
    final l = widget.xogo.laminas;
    if (l.isNotEmpty) widget.onAcerto(_opcion(0, l.first));
  }

  /// Lo que queda para el juego, sin el título, Lúa ni sus huecos.
  double get _alto => math.max(
      270.0, widget.altoFolla - (widget.xogo.tipo == TipoXogo.fai ? 278 : 208));

  Widget _xogo() {
    final x = widget.xogo;
    final alto = _alto;
    switch (x.tipo) {
      case TipoXogo.mira:
      case TipoXogo.toca:
      case TipoXogo.fai:
        return LayoutBuilder(builder: (context, c) {
          // Dos tarjetas van una bajo otra si así son más grandes.
          final (lado, cols) =
              repartir(2, c.maxWidth, alto - 32, maximo: _ladoDous);
          final dous = x.laminas.length == 2;
          return TocaECelebra(
            preguntaId: widget.id,
            opciones: [for (final (i, l) in x.laminas.indexed) _opcion(i, l)],
            respuesta: x.resposta?.toString(),
            language: widget.lang,
            audioService: widget.audioService,
            onAcerto: (o) {
              setState(() => _feito = true);
              widget.onAcerto(o);
            },
            onSenAcerto: _outraVez,
            senMensaxe: true,
            segundoToque: (o) =>
                _segundo('toca${o.id}', x.laminas[int.parse(o.id)]),
            prefixoClave: 'xogo_toca',
            columnas: dous
                ? cols
                : x.laminas.length > 2
                    ? 2
                    : null,
            ladoMaximo: dous ? lado : null,
            senMarco: x.laminas.length == 1 ? 340 : null,
            onRepetir: widget.audioService == null ? null : () => _soar(x.en),
          );
        });
      case TipoXogo.conta:
        return XogoConta(
          lamina: x.laminas.first,
          numero: x.numero,
          alto: alto,
          lang: widget.lang,
          onConta: (n) => _soar(numerosEn[n - 1]),
          segundo: _segundo,
          onDi: _dicir,
          onFeito: _rematar,
        );
      case TipoXogo.ordena:
        return XogoOrdena(
          laminas: x.laminas,
          alto: alto,
          semente: widget.id,
          lang: widget.lang,
          onAcerta: (l) => _soar(l.en),
          segundo: _segundo,
          onDi: _dicir,
          onFalla: _outraVez,
          onFeito: _rematar,
        );
      case TipoXogo.parella:
        return XogoParella(
          laminas: x.laminas,
          alto: alto,
          semente: widget.id,
          lang: widget.lang,
          onAcerta: (l) => _soar(l.en),
          segundo: _segundo,
          onDi: _dicir,
          onFalla: _outraVez,
          onFeito: _rematar,
        );
      case TipoXogo.clasifica:
        return XogoClasifica(
          laminas: x.laminas,
          cestos: x.cestos,
          cesto: x.cesto,
          alto: alto,
          lang: widget.lang,
          onAcerta: (l) => _soar(l.en),
          segundo: _segundo,
          onDi: _dicir,
          onFalla: _outraVez,
          onFeito: _rematar,
        );
      case TipoXogo.destapa:
        return XogoDestapa(
          laminas: x.laminas,
          alto: alto,
          lang: widget.lang,
          onDestapa: (l) => _soar(l.en),
          segundo: _segundo,
          onFeito: _rematar,
        );
      case TipoXogo.une:
      case TipoXogo.traza:
        return ConFiguras(
          builder: (f) => x.tipo == TipoXogo.une
              ? XogoUne(
                  figura: f.unir[x.figura]!,
                  lamina: x.laminas.firstOrNull,
                  lang: widget.lang,
                  onDi: _dicir,
                  onFeito: () {
                    if (x.laminas.firstOrNull case final l?) _dicir('0', l);
                    _rematar();
                  },
                )
              : XogoTraza(
                  trazos: f.trazos[x.figura]!,
                  quen: x.laminas.firstOrNull,
                  ata: x.laminas.length > 1 ? x.laminas[1] : null,
                  lang: widget.lang,
                  onDi: _dicir,
                  onFeito: () {
                    // La última de las dos que hay en el camino.
                    if (x.laminas.length > 1) {
                      _tocado = null;
                      _dicir('1', x.laminas[1]);
                    } else if (x.laminas.firstOrNull case final l?) {
                      _tocado = null;
                      _dicir('0', l);
                    }
                    _rematar();
                  },
                ),
        );
      case TipoXogo.pinta:
        return XogoPinta(
          modelo: x.laminas.firstOrNull,
          lang: widget.lang,
          onDi: _dicir,
          onFeito: () {
            if (x.laminas.firstOrNull case final l?) {
              _tocado = null;
              _dicir('0', l);
            }
            _rematar();
          },
        );
      case TipoXogo.rasca:
        return XogoRasca(
          lamina: x.laminas.first,
          lang: widget.lang,
          onDi: _dicir,
          onFeito: () {
            _dicir('0', x.laminas.first);
            _rematar();
          },
        );
    }
  }

  @override
  Widget build(BuildContext context) {
    final x = widget.xogo;
    final gl = widget.lang == AppLanguage.gl;
    final quieto = movimientoQuieto(context);
    return Column(
      key: Key('xogo_${x.tipo.name}'),
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        widget.titulo,
        Padding(
          padding: const EdgeInsets.symmetric(vertical: 14),
          child: Stack(
            children: [
              _xogo(),
              if (_feito && !quieto)
                const Positioned.fill(
                  child: IgnorePointer(
                    child: ClipRect(child: Confeti(cores: coresCelebracion)),
                  ),
                ),
            ],
          ),
        ),
        Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            _lua(),
            if (x.tipo == TipoXogo.fai && widget.onAdulto != null) ...[
              const SizedBox(height: 14),
              OutlinedButton.icon(
                key: const Key('xogo_na_casa'),
                onPressed: widget.onAdulto,
                style: OutlinedButton.styleFrom(
                  foregroundColor: AppTheme.petroleo,
                  side: const BorderSide(color: AppTheme.petroleo, width: 2),
                  minimumSize: const Size(double.infinity, 56),
                  shape: const StadiumBorder(),
                ),
                icon: const Icon(Icons.home_rounded),
                label: Text(
                  gl ? 'Como se fai na casa' : 'Cómo se hace en casa',
                  style: const TextStyle(
                      fontSize: 16, fontWeight: FontWeight.w800),
                ),
              ),
            ],
          ],
        ),
      ],
    );
  }

  /// Lo que va escrito junto a Lúa: el significado que se acaba de oír, la
  /// celebración o el ánimo.
  (String, String)? _mensaxe(AnimosLua? a) {
    if (_dito case final l?) {
      return ('significado', '${l.en}: ${l.significado.resolve(widget.lang)}');
    }
    if (a == null || (!_feito && _probas == 0)) return null;
    return _feito
        ? ('acerto', a.texto('acerto_xogo', widget.id, 0, widget.lang))
        : ('animo', a.texto('animo_xogo', widget.id, _probas - 1, widget.lang));
  }

  /// Lúa acompaña desde el principio con la frase en inglés; al jugar, anima
  /// o celebra encima, en un hueco que ya estaba: nada se mueve de sitio.
  Widget _lua() {
    final a = _animos;
    Widget texto(String clave, String t) => Text(
          t,
          key: Key('xogo_$clave'),
          style: const TextStyle(
            fontSize: 17,
            fontWeight: FontWeight.w700,
            color: AppTheme.tinta,
            height: 1.25,
          ),
        );
    return Row(
      children: [
        ExcludeSemantics(
          child: SaltoLua(
            key: ValueKey(_feito),
            alEntrar: _feito,
            child: MedallonLua(
              tam: 84,
              child: LuaValeria(
                ancho: 60,
                cara: _feito ? CaraLua.love : CaraLua.neutral,
              ),
            ),
          ),
        ),
        const SizedBox(width: 12),
        Expanded(
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 104),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                if (_mensaxe(a) case (final clave, final t)?)
                  Padding(
                    padding: const EdgeInsets.only(bottom: 8),
                    child: Semantics(
                      container: true,
                      liveRegion: true,
                      child: texto(clave, t),
                    ),
                  ),
                BotonEscuchar(
                  key: const Key('xogo_frase_voz'),
                  audioService: widget.audioService,
                  texto: widget.xogo.en,
                  language: AppLanguage.en,
                  interfaz: widget.lang,
                  style: estiloIngles(widget.xogo.en, paraNeno: true),
                  comoChip: true,
                  colorChip: AppTheme.petroleo,
                  descripcion: widget.xogo.en,
                  significado: widget.xogo.frase,
                ),
              ],
            ),
          ),
        ),
      ],
    );
  }
}

/// Una o dos imágenes: las de los más pequeños, las más grandes.
const _ladoDous = 230.0;

/// El lado más grande con el que caben [n] cuadrados en [ancho] por [alto], y
/// en cuántas columnas.
(double, int) repartir(int n, double ancho, double alto,
    {double oco = 8, double maximo = 170}) {
  var mellor = (0.0, 1);
  for (var cols = 1; cols <= math.min(n, 4); cols++) {
    final filas = (n / cols).ceil();
    final lado = [
      maximo,
      (ancho - oco * (cols - 1)) / cols,
      (alto - oco * (filas - 1)) / filas,
    ].reduce(math.min).floorToDouble();
    if (lado > mellor.$1) mellor = (lado, cols);
  }
  return mellor;
}

/// Lo mismo cada vez para la misma [semente], y nunca el orden de partida.
List<int> barallar(int n, String semente) {
  final l = List.generate(n, (i) => i);
  if (n < 2) return l;
  l.shuffle(math.Random(int.parse(fnv1a32(semente), radix: 16)));
  final igual = [for (final (i, v) in l.indexed) i == v].every((e) => e);
  return igual ? [...l.skip(1), l.first] : l;
}

/// Un dibujo en su tarjeta blanca, que se puede tocar.
class TarxetaXogo extends StatelessWidget {
  final LaminaXogo lamina;
  final AppLanguage lang;
  final double lado;
  final Color borde;
  final VoidCallback? onTap;

  /// Se mueve de lado a lado cada vez que cambia: «esa no, otra».
  final int meneo;

  const TarxetaXogo({
    super.key,
    required this.lamina,
    required this.lang,
    required this.lado,
    this.borde = AppTheme.border,
    this.onTap,
    this.meneo = 0,
  });

  @override
  Widget build(BuildContext context) {
    final interior = Container(
      width: lado,
      height: lado,
      padding: const EdgeInsets.all(3),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: borde, width: 3),
      ),
      child: FittedBox(
        child: LaminaPalabra(
          clave: lamina.clave,
          significado: lamina.significado.resolve(lang),
          lang: lang,
          ancho: 160,
        ),
      ),
    );
    if (onTap == null) return interior;
    return Semantics(
      button: true,
      label: lamina.significado.resolve(lang),
      excludeSemantics: true,
      onTap: onTap,
      child: GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTap: onTap,
        child: meneo == 0 || movimientoQuieto(context)
            ? interior
            : TweenAnimationBuilder<double>(
                key: ValueKey(meneo),
                tween: Tween(begin: 0, end: 1),
                duration: const Duration(milliseconds: 500),
                builder: (_, t, child) => Transform.translate(
                  offset: Offset(6 * math.sin(4 * math.pi * t) * (1 - t), 0),
                  child: child,
                ),
                child: interior,
              ),
      ),
    );
  }
}

/// Avisa de un toque en un dibujo. Devuelve `true` si es el segundo seguido en
/// el mismo: ya ha dicho lo que significa y el juego no lo cuenta
/// (O-20261227-5).
typedef SegundoToque = bool Function(String id, LaminaXogo l);

/// Un número en su círculo.
class _Bola extends StatelessWidget {
  final int n;
  const _Bola(this.n);

  @override
  Widget build(BuildContext context) => Container(
        width: 30,
        height: 30,
        alignment: Alignment.center,
        decoration:
            const BoxDecoration(color: AppTheme.tinta, shape: BoxShape.circle),
        child: Text(
          '$n',
          textScaler: TextScaler.noScaling,
          style: const TextStyle(
            fontSize: 16,
            fontWeight: FontWeight.w900,
            color: Colors.white,
          ),
        ),
      );
}

/// Se tocan una a una y cada toque dice su número.
class XogoConta extends StatefulWidget {
  final LaminaXogo lamina;
  final int numero;
  final AppLanguage lang;
  final double alto;
  final ValueChanged<int> onConta;
  final SegundoToque segundo;
  final void Function(String id, LaminaXogo l) onDi;
  final VoidCallback onFeito;

  const XogoConta({
    super.key,
    required this.lamina,
    required this.numero,
    required this.lang,
    required this.alto,
    required this.onConta,
    required this.segundo,
    required this.onDi,
    required this.onFeito,
  });

  @override
  State<XogoConta> createState() => _XogoContaState();
}

class _XogoContaState extends State<XogoConta> {
  /// Las tocadas, en el orden en que se contaron.
  final _tocadas = <int>[];

  void _tocar(int i) {
    if (_tocadas.contains(i)) {
      widget.onDi('conta$i', widget.lamina);
      return;
    }
    if (widget.segundo('conta$i', widget.lamina)) return;
    setState(() => _tocadas.add(i));
    widget.onConta(_tocadas.length);
    if (_tocadas.length == widget.numero) widget.onFeito();
  }

  @override
  Widget build(BuildContext context) {
    final n = widget.numero;
    return LayoutBuilder(builder: (context, c) {
      final (lado, cols) = repartir(n, c.maxWidth, widget.alto - 68,
          maximo: n <= 2 ? _ladoDous : 170);
      return Column(
        children: [
          Center(
            child: SizedBox(
              width: lado * cols + 8 * (cols - 1) + 0.5,
              child: Wrap(
                alignment: WrapAlignment.center,
                spacing: 8,
                runSpacing: 8,
                children: [
                  for (var i = 0; i < n; i++)
                    Stack(
                      children: [
                        TarxetaXogo(
                          key: Key('xogo_conta_$i'),
                          lamina: widget.lamina,
                          lang: widget.lang,
                          lado: lado,
                          borde: _tocadas.contains(i)
                              ? AppTheme.successInk
                              : AppTheme.border,
                          onTap: () => _tocar(i),
                        ),
                        if (_tocadas.contains(i))
                          Positioned(
                            top: 4,
                            right: 4,
                            child: IgnorePointer(
                                child: _Bola(_tocadas.indexOf(i) + 1)),
                          ),
                      ],
                    ),
                ],
              ),
            ),
          ),
          const SizedBox(height: 8),
          SizedBox(
            height: 60,
            child: FittedBox(
              child: Text(
                _tocadas.isEmpty ? ' ' : '${_tocadas.length}',
                key: const Key('xogo_conta_total'),
                style: const TextStyle(
                  fontFamily: AppTheme.fontTitulos,
                  fontSize: 52,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.petroleo,
                  height: 1.1,
                ),
              ),
            ),
          ),
        ],
      );
    });
  }
}

/// Primero esto, después aquello: cada dibujo sube a su sitio.
class XogoOrdena extends StatefulWidget {
  final List<LaminaXogo> laminas;
  final String semente;
  final AppLanguage lang;
  final double alto;
  final ValueChanged<LaminaXogo> onAcerta;
  final VoidCallback onFalla;
  final SegundoToque segundo;
  final void Function(String id, LaminaXogo l) onDi;
  final VoidCallback onFeito;

  const XogoOrdena({
    super.key,
    required this.laminas,
    required this.semente,
    required this.lang,
    required this.alto,
    required this.onAcerta,
    required this.onFalla,
    required this.segundo,
    required this.onDi,
    required this.onFeito,
  });

  @override
  State<XogoOrdena> createState() => _XogoOrdenaState();
}

class _XogoOrdenaState extends State<XogoOrdena> {
  late final _orde = barallar(widget.laminas.length, widget.semente);
  int _postas = 0;
  final _meneos = <int, int>{};

  void _tocar(int i) {
    if (widget.segundo('ordena$i', widget.laminas[i])) return;
    if (i == _postas) {
      setState(() => _postas++);
      widget.onAcerta(widget.laminas[i]);
      if (_postas == widget.laminas.length) widget.onFeito();
    } else {
      setState(() => _meneos[i] = (_meneos[i] ?? 0) + 1);
      widget.onFalla();
    }
  }

  @override
  Widget build(BuildContext context) {
    final n = widget.laminas.length;
    return LayoutBuilder(builder: (context, c) {
      final lado =
          math.min(120.0, ((c.maxWidth - 8 * (n - 1)) / n).floorToDouble());
      // Las que esperan van debajo, más grandes, de dos en dos si caben.
      final (grande, cols) =
          repartir(n, c.maxWidth, widget.alto - lado - 20, maximo: 160);
      Widget fila(List<Widget> l) => Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              for (final (i, w) in l.indexed) ...[
                if (i > 0) const SizedBox(width: 8),
                w,
              ],
            ],
          );
      return Column(
        children: [
          fila([
            for (var i = 0; i < n; i++)
              i < _postas
                  ? Stack(children: [
                      TarxetaXogo(
                        key: Key('xogo_posta_$i'),
                        lamina: widget.laminas[i],
                        lang: widget.lang,
                        lado: lado,
                        borde: AppTheme.successInk,
                        onTap: () => widget.onDi('ordena$i', widget.laminas[i]),
                      ),
                      Positioned(
                        top: 4,
                        left: 4,
                        child: IgnorePointer(child: _Bola(i + 1)),
                      ),
                    ])
                  : Container(
                      width: lado,
                      height: lado,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(
                        color: AppTheme.primaryLight,
                        borderRadius: BorderRadius.circular(18),
                        border: Border.all(
                          color: i == _postas
                              ? AppTheme.petroleo
                              : AppTheme.borderActive,
                          width: 3,
                        ),
                      ),
                      child: _Bola(i + 1),
                    ),
          ]),
          const SizedBox(height: 20),
          SizedBox(
            width: grande * cols + 8 * (cols - 1) + 0.5,
            child: Wrap(
              alignment: WrapAlignment.center,
              spacing: 8,
              runSpacing: 8,
              children: [
                for (final i in _orde)
                  i < _postas
                      // El dibujo ya subió, pero el segundo toque cae aquí.
                      ? ExcludeSemantics(
                          child: GestureDetector(
                            key: Key('xogo_oco_$i'),
                            behavior: HitTestBehavior.opaque,
                            onTap: () =>
                                widget.onDi('ordena$i', widget.laminas[i]),
                            child: SizedBox(width: grande, height: grande),
                          ),
                        )
                      : TarxetaXogo(
                          key: Key('xogo_ordena_$i'),
                          lamina: widget.laminas[i],
                          lang: widget.lang,
                          lado: grande,
                          meneo: _meneos[i] ?? 0,
                          onTap: () => _tocar(i),
                        ),
              ],
            ),
          ),
        ],
      );
    });
  }
}

/// Las parejas: se toca una y después la que va con ella.
class XogoParella extends StatefulWidget {
  /// De dos en dos: la 0 va con la 1, la 2 con la 3.
  final List<LaminaXogo> laminas;
  final String semente;
  final AppLanguage lang;
  final double alto;
  final ValueChanged<LaminaXogo> onAcerta;
  final VoidCallback onFalla;
  final SegundoToque segundo;
  final void Function(String id, LaminaXogo l) onDi;
  final VoidCallback onFeito;

  const XogoParella({
    super.key,
    required this.laminas,
    required this.semente,
    required this.lang,
    required this.alto,
    required this.onAcerta,
    required this.onFalla,
    required this.segundo,
    required this.onDi,
    required this.onFeito,
  });

  @override
  State<XogoParella> createState() => _XogoParellaState();
}

class _XogoParellaState extends State<XogoParella> {
  late final _dereita = barallar(widget.laminas.length ~/ 2, widget.semente);
  final _feitas = <int>[];
  int? _escollida;
  final _meneos = <int, int>{};

  static const _cores = [
    AppTheme.campoCoral,
    AppTheme.campoCeo,
    AppTheme.campoVerde,
    AppTheme.campoLila,
  ];

  void _tocar(int i) {
    final par = i ~/ 2;
    if (_feitas.contains(par)) {
      widget.onDi('parella$i', widget.laminas[i]);
      return;
    }
    if (widget.segundo('parella$i', widget.laminas[i])) return;
    final e = _escollida;
    if (e == null || e.isEven == i.isEven) {
      setState(() => _escollida = i);
      widget.onAcerta(widget.laminas[i]);
      return;
    }
    if (e ~/ 2 == par) {
      setState(() {
        _feitas.add(par);
        _escollida = null;
      });
      widget.onAcerta(widget.laminas[i]);
      if (_feitas.length * 2 == widget.laminas.length) widget.onFeito();
    } else {
      setState(() => _meneos[i] = (_meneos[i] ?? 0) + 1);
      widget.onFalla();
    }
  }

  Widget _tarxeta(int i, double lado) {
    final par = i ~/ 2;
    final feita = _feitas.indexOf(par);
    return Container(
      padding: const EdgeInsets.all(4),
      decoration: BoxDecoration(
        color: feita < 0 ? Colors.transparent : _cores[feita % _cores.length],
        borderRadius: BorderRadius.circular(22),
      ),
      child: TarxetaXogo(
        key: Key('xogo_parella_$i'),
        lamina: widget.laminas[i],
        lang: widget.lang,
        lado: lado,
        meneo: _meneos[i] ?? 0,
        borde: feita >= 0
            ? AppTheme.successInk
            : _escollida == i
                ? AppTheme.petroleo
                : AppTheme.border,
        onTap: () => _tocar(i),
      ),
    );
  }

  @override
  Widget build(BuildContext context) => LayoutBuilder(builder: (context, c) {
        final filas = _dereita.length;
        final lado = [
          160.0,
          c.maxWidth / 2 - 18,
          (widget.alto - 10 * (filas - 1)) / filas - 8,
        ].reduce(math.min).floorToDouble();
        return Column(
          children: [
            for (var f = 0; f < filas; f++) ...[
              if (f > 0) const SizedBox(height: 10),
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  _tarxeta(f * 2, lado),
                  _tarxeta(_dereita[f] * 2 + 1, lado),
                ],
              ),
            ],
          ],
        );
      });
}

/// Cada cosa, a su cesto: se arrastra o se toca el cesto.
class XogoClasifica extends StatefulWidget {
  final List<LaminaXogo> laminas;
  final List<LaminaXogo> cestos;
  final List<int> cesto;
  final AppLanguage lang;
  final double alto;
  final ValueChanged<LaminaXogo> onAcerta;
  final VoidCallback onFalla;
  final SegundoToque segundo;
  final void Function(String id, LaminaXogo l) onDi;
  final VoidCallback onFeito;

  const XogoClasifica({
    super.key,
    required this.laminas,
    required this.cestos,
    required this.cesto,
    required this.lang,
    required this.alto,
    required this.onAcerta,
    required this.onFalla,
    required this.segundo,
    required this.onDi,
    required this.onFeito,
  });

  @override
  State<XogoClasifica> createState() => _XogoClasificaState();
}

class _XogoClasificaState extends State<XogoClasifica> {
  int _i = 0;
  int _meneo = 0;

  /// El cesto recién tocado: otro toque enseguida no deja ahí la cosa que
  /// viene detrás, dice qué es el cesto.
  int? _recente;
  Timer? _espera;

  @override
  void dispose() {
    _espera?.cancel();
    super.dispose();
  }

  /// Cada vez que se deja algo es un toque nuevo.
  int _vez = 0;

  void _tocarCesto(int c) {
    final cesto = widget.cestos[c];
    if (_i >= widget.laminas.length || _recente == c) {
      widget.onDi('cesto$c/$_vez', cesto);
      return;
    }
    widget.segundo('cesto$c/${++_vez}', cesto);
    _recente = c;
    _espera?.cancel();
    _espera = Timer(const Duration(milliseconds: 450), () => _recente = null);
    _deixar(c);
  }

  void _deixar(int c) {
    if (_i >= widget.laminas.length) return;
    if (widget.cesto[_i] == c) {
      final l = widget.laminas[_i];
      setState(() {
        _i++;
        _meneo = 0;
      });
      widget.onAcerta(l);
      if (_i == widget.laminas.length) widget.onFeito();
    } else {
      setState(() => _meneo++);
      widget.onFalla();
    }
  }

  @override
  Widget build(BuildContext context) => LayoutBuilder(builder: (context, c) {
        final ancho = (c.maxWidth - 12) / 2;
        final cousa = (widget.alto * 0.4).clamp(120.0, 180.0).toDouble();
        final marca = (widget.alto * 0.24).clamp(76.0, 110.0).toDouble();
        final queda = _i < widget.laminas.length;
        return Column(
          children: [
            SizedBox(
              height: cousa,
              child: Center(
                child: !queda
                    ? const Icon(Icons.check_circle_rounded,
                        size: 84, color: AppTheme.successInk)
                    : Draggable<int>(
                        key: Key('xogo_cousa_$_i'),
                        data: _i,
                        feedback: Material(
                          color: Colors.transparent,
                          child: TarxetaXogo(
                            lamina: widget.laminas[_i],
                            lang: widget.lang,
                            lado: cousa,
                            borde: AppTheme.petroleo,
                          ),
                        ),
                        childWhenDragging:
                            SizedBox(width: cousa, height: cousa),
                        child: TarxetaXogo(
                          lamina: widget.laminas[_i],
                          lang: widget.lang,
                          lado: cousa,
                          meneo: _meneo,
                          onTap: () =>
                              widget.onDi('cousa$_i', widget.laminas[_i]),
                        ),
                      ),
              ),
            ),
            const SizedBox(height: 14),
            Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                for (final (k, cesto) in widget.cestos.indexed) ...[
                  if (k > 0) const SizedBox(width: 12),
                  SizedBox(
                    width: ancho,
                    child: DragTarget<int>(
                      onAcceptWithDetails: (_) {
                        _recente = null;
                        _deixar(k);
                      },
                      builder: (context, enriba, _) => Semantics(
                        button: true,
                        label: cesto.significado.resolve(widget.lang),
                        excludeSemantics: true,
                        onTap: () => _tocarCesto(k),
                        child: GestureDetector(
                          key: Key('xogo_cesto_$k'),
                          behavior: HitTestBehavior.opaque,
                          onTap: () => _tocarCesto(k),
                          child: Container(
                            padding: const EdgeInsets.all(10),
                            decoration: BoxDecoration(
                              color: k == 0
                                  ? AppTheme.campoCeo
                                  : AppTheme.campoCoral,
                              borderRadius: BorderRadius.circular(22),
                              border: Border.all(
                                color: enriba.isEmpty
                                    ? Colors.white
                                    : AppTheme.tinta,
                                width: 3,
                              ),
                            ),
                            child: Column(
                              children: [
                                TarxetaXogo(
                                  lamina: cesto,
                                  lang: widget.lang,
                                  lado: marca,
                                  borde: Colors.white,
                                ),
                                const SizedBox(height: 6),
                                Text(
                                  cesto.significado.resolve(widget.lang),
                                  textAlign: TextAlign.center,
                                  style: const TextStyle(
                                    fontSize: 16,
                                    fontWeight: FontWeight.w800,
                                    color: AppTheme.tinta,
                                  ),
                                ),
                                const SizedBox(height: 6),
                                Wrap(
                                  spacing: 4,
                                  runSpacing: 4,
                                  children: [
                                    for (var j = 0; j < _i; j++)
                                      if (widget.cesto[j] == k)
                                        TarxetaXogo(
                                          key: Key('xogo_dentro_$j'),
                                          lamina: widget.laminas[j],
                                          lang: widget.lang,
                                          lado: 50,
                                          borde: AppTheme.successInk,
                                        ),
                                    const SizedBox(height: 50),
                                  ],
                                ),
                              ],
                            ),
                          ),
                        ),
                      ),
                    ),
                  ),
                ],
              ],
            ),
          ],
        );
      });
}

/// Hay algo escondido: cada toque destapa un dibujo.
class XogoDestapa extends StatefulWidget {
  final List<LaminaXogo> laminas;
  final AppLanguage lang;
  final double alto;
  final ValueChanged<LaminaXogo> onDestapa;
  final SegundoToque segundo;
  final VoidCallback onFeito;

  const XogoDestapa({
    super.key,
    required this.laminas,
    required this.lang,
    required this.alto,
    required this.onDestapa,
    required this.segundo,
    required this.onFeito,
  });

  @override
  State<XogoDestapa> createState() => _XogoDestapaState();
}

class _XogoDestapaState extends State<XogoDestapa> {
  final _vistas = <int>{};

  void _tocar(int i) {
    if (widget.segundo('destapa$i', widget.laminas[i])) return;
    widget.onDestapa(widget.laminas[i]);
    if (!_vistas.add(i)) return;
    setState(() {});
    if (_vistas.length == widget.laminas.length) widget.onFeito();
  }

  @override
  Widget build(BuildContext context) {
    final n = widget.laminas.length;
    final gl = widget.lang == AppLanguage.gl;
    return LayoutBuilder(builder: (context, c) {
      final (lado, cols) = repartir(n, c.maxWidth, widget.alto,
          oco: 10, maximo: switch (n) { 1 => 300, 2 => _ladoDous, _ => 170 });
      return Center(
        child: SizedBox(
          width: lado * cols + 10 * (cols - 1) + 0.5,
          child: Wrap(
            alignment: WrapAlignment.center,
            spacing: 10,
            runSpacing: 10,
            children: [
              for (final (i, l) in widget.laminas.indexed)
                GestureDetector(
                  key: Key('xogo_destapa_$i'),
                  behavior: HitTestBehavior.opaque,
                  onTap: () => _tocar(i),
                  child: AnimatedSwitcher(
                    duration: movimientoQuieto(context)
                        ? Duration.zero
                        : const Duration(milliseconds: 380),
                    transitionBuilder: (w, a) => ScaleTransition(
                      scale:
                          CurvedAnimation(parent: a, curve: Curves.easeOutBack),
                      child: w,
                    ),
                    child: _vistas.contains(i)
                        ? TarxetaXogo(
                            key: const ValueKey('vista'),
                            lamina: l,
                            lang: widget.lang,
                            lado: lado,
                            borde: AppTheme.successInk,
                          )
                        : Semantics(
                            key: const ValueKey('tapada'),
                            button: true,
                            label: gl ? 'Destapar' : 'Destapar',
                            child: Container(
                              width: lado,
                              height: lado,
                              decoration: BoxDecoration(
                                color: AppTheme
                                    .campos[(i + 1) % AppTheme.campos.length],
                                borderRadius: BorderRadius.circular(18),
                                border:
                                    Border.all(color: Colors.white, width: 4),
                                boxShadow: AppTheme.shadowCard,
                              ),
                              child: Icon(
                                Icons.pets_rounded,
                                size: lado * 0.4,
                                color: Colors.white,
                              ),
                            ),
                          ),
                  ),
                ),
            ],
          ),
        ),
      );
    });
  }
}
