import 'dart:math' as math;

import 'package:flutter/gestures.dart';
import 'package:flutter/material.dart';

import '../../../core/brand/imaxe_escena.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/movimiento.dart';
import '../../../data/models/xogo_model.dart';

/// O-20261227-1: los juegos de dibujar con el dedo. Lo que se pinta vive solo
/// en la pantalla.

/// Espera a las figuras, que se leen una vez.
class ConFiguras extends StatelessWidget {
  final Widget Function(FigurasXogo) builder;
  const ConFiguras({super.key, required this.builder});

  @override
  Widget build(BuildContext context) => FutureBuilder<FigurasXogo>(
        future: FigurasXogo.cargar(),
        initialData: FigurasXogo.lidas,
        builder: (context, s) =>
            s.hasData ? builder(s.data!) : const SizedBox(height: 280),
      );
}

/// Un cuadrado donde manda el dedo: la lista de fuera no se mueve mientras se
/// dibuja. Los puntos llegan de 0 a 100.
class Lenzo extends StatefulWidget {
  final ValueChanged<Offset> onBaixa;
  final ValueChanged<Offset> onMove;
  final VoidCallback? onSolta;

  /// Se tocó sin arrastrar (O-20261227-5).
  final ValueChanged<Offset>? onToque;
  final Color fondo;
  final String rotulo;
  final Widget child;

  const Lenzo({
    super.key,
    required this.onBaixa,
    required this.onMove,
    this.onSolta,
    this.onToque,
    this.fondo = AppTheme.primaryLight,
    required this.rotulo,
    required this.child,
  });

  @override
  State<Lenzo> createState() => _LenzoState();
}

class _LenzoState extends State<Lenzo> {
  Offset _inicio = Offset.zero;
  bool _quieto = false;

  @override
  Widget build(BuildContext context) => LayoutBuilder(builder: (context, c) {
        final lado = math.min(c.maxWidth, 380.0);
        Offset cen(Offset p) => p * (100 / lado);
        return Center(
          child: SizedBox.square(
            dimension: lado,
            child: Semantics(
              label: widget.rotulo,
              child: RawGestureDetector(
                gestures: {
                  EagerGestureRecognizer: GestureRecognizerFactoryWithHandlers<
                      EagerGestureRecognizer>(
                    EagerGestureRecognizer.new,
                    (_) {},
                  ),
                },
                child: Listener(
                  behavior: HitTestBehavior.opaque,
                  onPointerDown: (e) {
                    _inicio = cen(e.localPosition);
                    _quieto = true;
                    widget.onBaixa(_inicio);
                  },
                  onPointerMove: (e) {
                    final p = cen(e.localPosition);
                    if ((p - _inicio).distance > 4) _quieto = false;
                    widget.onMove(p);
                  },
                  onPointerUp: (_) {
                    widget.onSolta?.call();
                    if (_quieto) widget.onToque?.call(_inicio);
                  },
                  child: ClipRRect(
                    borderRadius: BorderRadius.circular(24),
                    child: ColoredBox(color: widget.fondo, child: widget.child),
                  ),
                ),
              ),
            ),
          ),
        );
      });
}

Path _camino(Iterable<Offset> pts, double k) {
  final p = Path();
  var primeiro = true;
  for (final o in pts) {
    primeiro ? p.moveTo(o.dx * k, o.dy * k) : p.lineTo(o.dx * k, o.dy * k);
    primeiro = false;
  }
  return p;
}

Paint _linha(Color cor, double ancho) => Paint()
  ..style = PaintingStyle.stroke
  ..strokeCap = StrokeCap.round
  ..strokeJoin = StrokeJoin.round
  ..strokeWidth = ancho
  ..color = cor;

/// Pone algo con su centro en [p] (de 0 a 100), sin salirse del lienzo.
class _En extends SingleChildLayoutDelegate {
  final Offset p;
  const _En(this.p);

  @override
  BoxConstraints getConstraintsForChild(BoxConstraints c) => c.loosen();

  @override
  Offset getPositionForChild(Size size, Size f) {
    double eixe(double v, double total, double lado) =>
        (v / 100 * total - lado / 2).clamp(0.0, total - lado).toDouble();
    return Offset(
        eixe(p.dx, size.width, f.width), eixe(p.dy, size.height, f.height));
  }

  @override
  bool shouldRelayout(_En old) => old.p != p;
}

Widget _enPunto(Offset p, double lado, LaminaXogo l, AppLanguage lang) =>
    CustomSingleChildLayout(
      delegate: _En(p),
      child: SizedBox.square(
        dimension: lado,
        child: FittedBox(
          child: LaminaPalabra(
            clave: l.clave,
            significado: l.significado.resolve(lang),
            lang: lang,
            ancho: 120,
          ),
        ),
      ),
    );

/// Se sigue el camino con el dedo, trazo a trazo. [quen] va con el dedo y
/// [ata] espera al final. Levantar el dedo no pierde lo hecho.
class XogoTraza extends StatefulWidget {
  final List<List<Offset>> trazos;
  final LaminaXogo? quen;
  final LaminaXogo? ata;
  final AppLanguage lang;
  final void Function(String id, LaminaXogo l) onDi;
  final VoidCallback onFeito;

  const XogoTraza({
    super.key,
    required this.trazos,
    required this.lang,
    required this.onDi,
    required this.onFeito,
    this.quen,
    this.ata,
  });

  @override
  State<XogoTraza> createState() => _XogoTrazaState();
}

class _XogoTrazaState extends State<XogoTraza> {
  /// Lejos que puede ir el dedo sin salirse, en centésimas del lienzo.
  static const _folga = 16.0;
  late final List<List<Offset>> _trazos = [...widget.trazos];
  int _t = 0;
  int _p = 0;

  bool get _feito => _t >= _trazos.length;

  /// Una figura cerrada se hace hacia el lado que quiera la criatura.
  void _xira(Offset d) {
    final trazo = _trazos[_t];
    if (_p > 12 || trazo.length < 30) return;
    if ((trazo.first - trazo.last).distance > 8) return;
    double preto(Iterable<Offset> ps) =>
        ps.take(14).map((o) => (o - d).distance).reduce(math.min);
    if (preto(trazo.reversed) + 4 < preto(trazo)) {
      _trazos[_t] = trazo.reversed.toList();
      _p = 0;
    }
  }

  /// Si ya estaba acabado al bajar el dedo: el toque que acaba no cuenta.
  bool _xaFeito = false;

  /// Tocar un dibujo dice qué es; acabado el camino, vale cualquier sitio.
  void _toque(Offset d) {
    if (_feito != _xaFeito) return;
    final onde = _feito ? _trazos.last.last : _trazos[_t][_p];
    final preto = [
      if (widget.ata case final l?) ('1', l, _trazos.last.last),
      if (widget.quen case final l?) ('0', l, onde),
    ].where((x) => _feito || (x.$3 - d).distance < 12).firstOrNull;
    if (preto != null) widget.onDi(preto.$1, preto.$2);
  }

  void _segue(Offset d) {
    if (_feito) return;
    _xira(d);
    final trazo = _trazos[_t];
    var ata = _p;
    // Unos pocos puntos por delante: ni se salta el camino ni se atasca.
    for (var i = _p; i < trazo.length && i <= _p + 5; i++) {
      if ((trazo[i] - d).distance <= _folga) ata = i;
    }
    if (ata == _p) return;
    setState(() => _p = ata);
    if (_p >= trazo.length - 1) {
      setState(() {
        _t++;
        _p = 0;
      });
      if (_feito) widget.onFeito();
    }
  }

  @override
  Widget build(BuildContext context) {
    final gl = widget.lang == AppLanguage.gl;
    final onde = _feito ? _trazos.last.last : _trazos[_t][_p];
    final quen = widget.quen;
    final ata = widget.ata;
    return Lenzo(
      key: const Key('xogo_lenzo'),
      rotulo: gl ? 'Segue o camiño co dedo' : 'Sigue el camino con el dedo',
      onBaixa: (d) {
        _xaFeito = _feito;
        _segue(d);
      },
      onMove: _segue,
      onToque: _toque,
      child: Stack(
        fit: StackFit.expand,
        children: [
          CustomPaint(painter: _PintaTraza(_trazos, _t, _p)),
          if (ata != null) _enPunto(_trazos.last.last, 62, ata, widget.lang),
          IgnorePointer(
            child: quen != null
                ? _enPunto(onde, 62, quen, widget.lang)
                : CustomSingleChildLayout(
                    delegate: _En(onde),
                    child: _feito
                        ? const SizedBox.shrink()
                        : const Halo(
                            cor: AppTheme.turquesa,
                            child: CircleAvatar(
                              radius: 20,
                              backgroundColor: AppTheme.tinta,
                              child: Icon(Icons.pets_rounded,
                                  color: Colors.white, size: 22),
                            ),
                          ),
                  ),
          ),
        ],
      ),
    );
  }
}

class _PintaTraza extends CustomPainter {
  final List<List<Offset>> trazos;
  final int t;
  final int p;
  const _PintaTraza(this.trazos, this.t, this.p);

  @override
  void paint(Canvas canvas, Size size) {
    final k = size.width / 100;
    for (final tr in trazos) {
      canvas.drawPath(_camino(tr, k), _linha(Colors.white, 34));
    }
    // El centro del camino, a puntos.
    final punto = Paint()..color = AppTheme.borderActive;
    for (final tr in trazos) {
      for (var i = 0; i < tr.length; i += 2) {
        canvas.drawCircle(tr[i] * k, 2.6, punto);
      }
    }
    final feito = _linha(AppTheme.turquesa, 22);
    for (var i = 0; i < trazos.length && i <= t; i++) {
      final ata = i < t ? trazos[i].length : p + 1;
      canvas.drawPath(_camino(trazos[i].take(ata), k), feito);
    }
  }

  @override
  bool shouldRepaint(_PintaTraza old) => old.t != t || old.p != p;
}

/// El cielo de noche: se unen las estrellas, y al acabar sale el dibujo.
class XogoUne extends StatefulWidget {
  final ({List<Offset> puntos, bool pecha}) figura;
  final LaminaXogo? lamina;
  final AppLanguage lang;
  final void Function(String id, LaminaXogo l) onDi;
  final VoidCallback onFeito;

  const XogoUne({
    super.key,
    required this.figura,
    required this.lang,
    required this.onDi,
    required this.onFeito,
    this.lamina,
  });

  @override
  State<XogoUne> createState() => _XogoUneState();
}

class _XogoUneState extends State<XogoUne> {
  late final _ruta = [
    ...widget.figura.puntos,
    if (widget.figura.pecha) widget.figura.puntos.first,
  ];
  int _unidas = 0;
  Offset? _dedo;
  bool _xaFeito = false;

  void _toca(Offset d) {
    if (_unidas >= _ruta.length) return;
    final chega = (_ruta[_unidas] - d).distance <= 13;
    setState(() {
      _dedo = d;
      if (chega) _unidas++;
    });
    if (chega && _unidas == _ruta.length) {
      _dedo = null;
      widget.onFeito();
    }
  }

  @override
  Widget build(BuildContext context) {
    final gl = widget.lang == AppLanguage.gl;
    final feito = _unidas >= _ruta.length;
    final l = widget.lamina;
    return Lenzo(
      key: const Key('xogo_lenzo'),
      fondo: AppTheme.tinta,
      rotulo: gl ? 'Une as estrelas co dedo' : 'Une las estrellas con el dedo',
      onBaixa: (d) {
        _xaFeito = feito;
        _toca(d);
      },
      onMove: _toca,
      onToque: (_) {
        if (_xaFeito && l != null) widget.onDi('0', l);
      },
      onSolta: () => setState(() => _dedo = null),
      child: Stack(
        fit: StackFit.expand,
        children: [
          CustomPaint(painter: _PintaUne(_ruta, _unidas, feito ? null : _dedo)),
          if (!feito)
            IgnorePointer(
              child: CustomSingleChildLayout(
                delegate: _En(_ruta[_unidas]),
                child: const Halo(
                  cor: AppTheme.star,
                  child:
                      Icon(Icons.star_rounded, color: AppTheme.star, size: 46),
                ),
              ),
            ),
          if (feito && l != null)
            Center(
              child: Entrada(
                child: _enPunto(const Offset(50, 50), 110, l, widget.lang),
              ),
            ),
        ],
      ),
    );
  }
}

class _PintaUne extends CustomPainter {
  final List<Offset> ruta;
  final int unidas;
  final Offset? dedo;
  const _PintaUne(this.ruta, this.unidas, this.dedo);

  @override
  void paint(Canvas canvas, Size size) {
    final k = size.width / 100;
    // El fondo del cielo, siempre el mismo.
    final r = math.Random(7);
    final lonxe = Paint()..color = const Color(0x66FFFFFF);
    for (var i = 0; i < 46; i++) {
      canvas.drawCircle(
          Offset(r.nextDouble() * size.width, r.nextDouble() * size.height),
          0.6 + r.nextDouble(),
          lonxe);
    }
    final linha = _linha(AppTheme.star, 6);
    canvas.drawPath(_camino(ruta.take(unidas), k), linha);
    if (dedo case final d? when unidas > 0) {
      canvas.drawLine(ruta[unidas - 1] * k, d * k,
          _linha(AppTheme.star.withValues(alpha: 0.5), 6));
    }
    final numerados = <Offset>{};
    for (final (i, p) in ruta.indexed) {
      if (!numerados.add(p)) continue;
      canvas.drawCircle(p * k, i < unidas ? 9 : 7,
          Paint()..color = i < unidas ? AppTheme.star : Colors.white);
      final t = TextPainter(
        text: TextSpan(
          text: '${i + 1}',
          style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              color: Colors.white,
              fontSize: 17,
              fontWeight: FontWeight.w800),
        ),
        textDirection: TextDirection.ltr,
      )..layout();
      final onde = p * k + const Offset(14, -20);
      t.paint(
        canvas,
        Offset(
            math.min(onde.dx, size.width - t.width - 4), math.max(onde.dy, 2)),
      );
      t.dispose();
    }
  }

  @override
  bool shouldRepaint(_PintaUne old) => old.unidas != unidas || old.dedo != dedo;
}

/// Pintar libre: huellas, garabatos, letras. Cualquier marca vale.
class XogoPinta extends StatefulWidget {
  final LaminaXogo? modelo;
  final AppLanguage lang;
  final void Function(String id, LaminaXogo l) onDi;
  final VoidCallback onFeito;

  const XogoPinta({
    super.key,
    required this.lang,
    required this.onDi,
    required this.onFeito,
    this.modelo,
  });

  @override
  State<XogoPinta> createState() => _XogoPintaState();
}

class _XogoPintaState extends State<XogoPinta> {
  static const cores = [
    Color(0xFFE8590C),
    Color(0xFF1971C2),
    Color(0xFF2F9E44),
    Color(0xFFC2255C),
    Color(0xFF7048E8),
  ];
  final _trazos = <({Color cor, List<Offset> pts})>[];
  Color _cor = cores.first;
  double _pintado = 0;
  int _version = 0;
  bool _feito = false;

  /// El dedo está sobre el modelo y aún no se ha movido: si se levanta, dice
  /// qué es; si se mueve, pinta desde ahí.
  Offset? _agarda;

  void _baixa(Offset d) {
    if (widget.modelo != null && d.dx < 24 && d.dy < 24) {
      _agarda = d;
    } else {
      _comeza(d);
    }
  }

  void _comeza(Offset d) => setState(() {
        _trazos.add((cor: _cor, pts: [d]));
        _version++;
        _pintado += 12;
      });

  void _move(Offset d) {
    if (_agarda case final a?) {
      if ((d - a).distance <= 4) return;
      _agarda = null;
      _comeza(a);
    }
    if (_trazos.isEmpty) return;
    final pts = _trazos.last.pts;
    setState(() {
      _pintado += (pts.last - d).distance;
      pts.add(d);
      _version++;
    });
  }

  /// Se celebra al levantar el dedo, para no cortar el trazo.
  void _solta() {
    if (_agarda != null) {
      _agarda = null;
      widget.onDi('0', widget.modelo!);
      return;
    }
    if (_feito || _pintado < 120) return;
    _feito = true;
    widget.onFeito();
  }

  @override
  Widget build(BuildContext context) {
    final gl = widget.lang == AppLanguage.gl;
    final m = widget.modelo;
    return Column(
      children: [
        Lenzo(
          key: const Key('xogo_lenzo'),
          rotulo: gl ? 'Pinta co dedo' : 'Pinta con el dedo',
          onBaixa: _baixa,
          onMove: _move,
          onSolta: _solta,
          child: Stack(
            fit: StackFit.expand,
            children: [
              if (m != null)
                Opacity(
                  opacity: 0.9,
                  child: _enPunto(const Offset(4, 4), 84, m, widget.lang),
                ),
              CustomPaint(painter: _PintaLibre(_trazos, _version)),
            ],
          ),
        ),
        const SizedBox(height: 8),
        Wrap(
          alignment: WrapAlignment.center,
          children: [
            for (final (i, c) in cores.indexed)
              Semantics(
                button: true,
                label: 'Color ${i + 1}',
                child: GestureDetector(
                  key: Key('xogo_cor_$i'),
                  behavior: HitTestBehavior.opaque,
                  onTap: () => setState(() => _cor = c),
                  child: SizedBox.square(
                    dimension: 48,
                    child: Center(
                      child: AnimatedContainer(
                        duration: const Duration(milliseconds: 150),
                        width: _cor == c ? 42 : 30,
                        height: _cor == c ? 42 : 30,
                        decoration: BoxDecoration(
                          color: c,
                          shape: BoxShape.circle,
                          border: Border.all(
                            color:
                                _cor == c ? AppTheme.tinta : Colors.transparent,
                            width: 3,
                          ),
                        ),
                      ),
                    ),
                  ),
                ),
              ),
            IconButton(
              key: const Key('xogo_outra_folla'),
              tooltip: gl ? 'Outra folla' : 'Otra hoja',
              onPressed: () => setState(() {
                _trazos.clear();
                _version++;
              }),
              icon: const Icon(Icons.refresh_rounded, color: AppTheme.tinta),
            ),
          ],
        ),
      ],
    );
  }
}

class _PintaLibre extends CustomPainter {
  final List<({Color cor, List<Offset> pts})> trazos;
  final int version;
  const _PintaLibre(this.trazos, this.version);

  @override
  void paint(Canvas canvas, Size size) {
    final k = size.width / 100;
    for (final t in trazos) {
      if (t.pts.length == 1) {
        canvas.drawCircle(t.pts.first * k, 9, Paint()..color = t.cor);
      } else {
        canvas.drawPath(_camino(t.pts, k), _linha(t.cor, 16));
      }
    }
  }

  @override
  bool shouldRepaint(_PintaLibre old) => old.version != version;
}

/// Se frota y aparece lo que hay debajo.
class XogoRasca extends StatefulWidget {
  final LaminaXogo lamina;
  final AppLanguage lang;
  final void Function(String id, LaminaXogo l) onDi;
  final VoidCallback onFeito;

  const XogoRasca({
    super.key,
    required this.lamina,
    required this.lang,
    required this.onDi,
    required this.onFeito,
  });

  @override
  State<XogoRasca> createState() => _XogoRascaState();
}

class _XogoRascaState extends State<XogoRasca> {
  static const _lado = 8;
  final _trazos = <List<Offset>>[];
  final _limpas = <int>{};
  int _version = 0;
  bool _feito = false;
  bool _xaFeito = false;

  void _limpa(Offset d) {
    for (var x = 0; x < _lado; x++) {
      for (var y = 0; y < _lado; y++) {
        final c = Offset((x + 0.5) * 100 / _lado, (y + 0.5) * 100 / _lado);
        if ((c - d).distance < 14) _limpas.add(y * _lado + x);
      }
    }
    _version++;
    if (!_feito && _limpas.length >= _lado * _lado * 0.5) {
      _feito = true;
      widget.onFeito();
    }
  }

  @override
  Widget build(BuildContext context) {
    final gl = widget.lang == AppLanguage.gl;
    return Lenzo(
      key: const Key('xogo_lenzo'),
      rotulo: gl ? 'Frega co dedo' : 'Frota con el dedo',
      onBaixa: (d) => setState(() {
        _xaFeito = _feito;
        _trazos.add([d]);
        _limpa(d);
      }),
      onToque: (_) {
        if (_xaFeito) widget.onDi('0', widget.lamina);
      },
      onMove: (d) => setState(() {
        _trazos.last.add(d);
        _limpa(d);
      }),
      child: Stack(
        fit: StackFit.expand,
        children: [
          FittedBox(
            child: LaminaPalabra(
              clave: widget.lamina.clave,
              significado: widget.lamina.significado.resolve(widget.lang),
              lang: widget.lang,
              ancho: 300,
            ),
          ),
          AnimatedOpacity(
            opacity: _feito ? 0 : 1,
            duration: const Duration(milliseconds: 500),
            child: CustomPaint(painter: _PintaRasca(_trazos, _version)),
          ),
        ],
      ),
    );
  }
}

class _PintaRasca extends CustomPainter {
  final List<List<Offset>> trazos;
  final int version;
  const _PintaRasca(this.trazos, this.version);

  @override
  void paint(Canvas canvas, Size size) {
    final k = size.width / 100;
    final caixa = Offset.zero & size;
    canvas.saveLayer(caixa, Paint());
    canvas.drawRect(caixa, Paint()..color = AppTheme.campoLila);
    final r = math.Random(3);
    for (var i = 0; i < 70; i++) {
      canvas.drawCircle(
        Offset(r.nextDouble() * size.width, r.nextDouble() * size.height),
        4 + r.nextDouble() * 10,
        Paint()..color = const Color(0x40FFFFFF),
      );
    }
    final goma = _linha(Colors.black, 0.24 * size.width)
      ..blendMode = BlendMode.clear;
    for (final t in trazos) {
      canvas.drawPath(
          _camino(
              t.length == 1 ? [t.first, t.first + const Offset(0.1, 0)] : t, k),
          goma);
    }
    canvas.restore();
  }

  @override
  bool shouldRepaint(_PintaRasca old) => old.version != version;
}
