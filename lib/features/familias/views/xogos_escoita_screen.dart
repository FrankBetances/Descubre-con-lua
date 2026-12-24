import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../core/widgets/movimiento.dart';
import '../../../core/widgets/toca_e_celebra.dart';
import '../../../data/models/escoita_model.dart';
import '../../../data/models/steam_do_mes_model.dart';

/// Na casa → Explorar → Xogos de escoita (O-20261119-8).
///
/// Los pares, las progresiones, los contrarios, las rutinas y las categorías
/// de Valeria, en la lengua de la app. Adaptado: el niño no habla a la
/// pantalla; la app dice una palabra y el niño toca el dibujo, con la persona
/// adulta al lado. Juego educativo, sin finalidad sanitaria.
class XogosEscoitaScreen extends StatefulWidget {
  final AppLanguage language;
  final ValueChanged<AppLanguage> onLanguageChanged;
  final OfflineAudioService? audioService;

  /// Curso y mes del calendario, para el STEAM del final de la ronda.
  final String? cursoId;
  final int? mesCalendario;

  const XogosEscoitaScreen({
    super.key,
    required this.language,
    required this.onLanguageChanged,
    this.audioService,
    this.cursoId,
    this.mesCalendario,
  });

  static const titulo = LocalizedString(
    gl: 'Xogos de escoita',
    es: 'Juegos de escucha',
  );

  @override
  State<XogosEscoitaScreen> createState() => _XogosEscoitaScreenState();
}

class _XogosEscoitaScreenState extends State<XogosEscoitaScreen> {
  // La lengua cambia aquí mismo al tocar GL/ES, como en las demás pantallas
  // que se abren desde Explorar.
  late AppLanguage _lang = widget.language;

  @override
  Widget build(BuildContext context) {
    final lang = _lang == AppLanguage.es ? AppLanguage.es : AppLanguage.gl;
    final audioService = widget.audioService;
    const titulo = XogosEscoitaScreen.titulo;
    final isGl = lang == AppLanguage.gl;
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: titulo.resolve(lang),
        language: _lang,
        onLanguageChanged: (l) {
          setState(() => _lang = l);
          widget.onLanguageChanged(l);
        },
      ),
      body: FutureBuilder<BancoEscoita>(
        future: BancoEscoita.cargar(lang),
        builder: (context, s) {
          final b = s.data;
          if (b == null) {
            return const Center(child: CircularProgressIndicator());
          }
          final seccions = <_Seccion>[
            _Seccion(
              clave: 'escoita_pares',
              icona: Icons.hearing_rounded,
              nome: isGl ? 'Escoita e sinala' : 'Escucha y señala',
              di: isGl
                  ? 'Dúas palabras que só cambian nun son'
                  : 'Dos palabras que solo cambian en un sonido',
              n: b.pares.length,
              abrir: (_) => _ParesScreen(
                banco: b,
                lang: lang,
                audio: audioService,
                cursoId: widget.cursoId,
                mes: widget.mesCalendario,
              ),
            ),
            for (final (clave, icona, nome, di, grupos) in [
              (
                'escoita_progresions',
                Icons.trending_up_rounded,
                isGl ? 'Palabras que medran' : 'Palabras que crecen',
                isGl
                    ? 'O que é, unha parte, o que fai e como é'
                    : 'Qué es, una parte, qué hace y cómo es',
                b.progresions,
              ),
              (
                'escoita_capsulas',
                Icons.compare_arrows_rounded,
                isGl ? 'Contrarios' : 'Contrarios',
                isGl
                    ? 'Grande e pequeno, cheo e baleiro…'
                    : 'Grande y pequeño, lleno y vacío…',
                b.capsulas,
              ),
              (
                'escoita_escenarios',
                Icons.wb_sunny_rounded,
                isGl ? 'Rutinas do día' : 'Rutinas del día',
                isGl
                    ? 'As palabras da mañá, o baño e a cama'
                    : 'Las palabras de la mañana, el baño y la cama',
                b.escenarios,
              ),
              (
                'escoita_categorias',
                Icons.category_rounded,
                isGl ? 'Categorías' : 'Categorías',
                isGl
                    ? 'Froitas, animais, cores, o corpo…'
                    : 'Frutas, animales, colores, el cuerpo…',
                b.categorias,
              ),
            ])
              _Seccion(
                clave: clave,
                icona: icona,
                nome: nome,
                di: di,
                n: grupos.length,
                abrir: (_) => _GruposScreen(
                  titulo: nome,
                  grupos: grupos,
                  lang: lang,
                  audio: audioService,
                ),
              ),
          ];
          return ListView(
            key: const Key('escoita_lista'),
            padding: const EdgeInsets.fromLTRB(16, 16, 16, 32),
            children: [
              Text(
                isGl
                    ? 'Para xogar xuntos: a app di a palabra e o neno ou a nena toca o debuxo, coa persoa adulta ao lado.'
                    : 'Para jugar juntos: la app dice la palabra y el niño o la niña toca el dibujo, con la persona adulta al lado.',
                style: const TextStyle(
                  fontSize: 16,
                  height: 1.35,
                  color: AppTheme.textSecondary,
                ),
              ),
              const SizedBox(height: 14),
              for (var i = 0; i < seccions.length; i++)
                Entrada(
                  orden: i,
                  child: Padding(
                    padding: const EdgeInsets.only(bottom: 12),
                    child: _TarxetaSeccion(
                      s: seccions[i],
                      onTap: () => Navigator.of(
                        context,
                      ).push(RutaLua(de: context, builder: seccions[i].abrir)),
                    ),
                  ),
                ),
            ],
          );
        },
      ),
    );
  }
}

class _Seccion {
  final String clave;
  final IconData icona;
  final String nome;
  final String di;
  final int n;
  final WidgetBuilder abrir;
  const _Seccion({
    required this.clave,
    required this.icona,
    required this.nome,
    required this.di,
    required this.n,
    required this.abrir,
  });
}

class _TarxetaSeccion extends StatelessWidget {
  final _Seccion s;
  final VoidCallback onTap;
  const _TarxetaSeccion({required this.s, required this.onTap});

  @override
  Widget build(BuildContext context) {
    final acento = context.acento;
    return Pulsable(
      child: Material(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        child: InkWell(
          key: Key(s.clave),
          borderRadius: BorderRadius.circular(AppTheme.radiusCard),
          onTap: onTap,
          child: Container(
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              // Fondo propio: sin él, la sombra de color se ve a través.
              color: Colors.white,
              borderRadius: BorderRadius.circular(AppTheme.radiusCard),
              border: Border.all(color: AppTheme.border),
              // El canto de abajo de Valeria: el botón en relieve.
              boxShadow: [
                BoxShadow(
                  color: acento.withAlpha(110),
                  offset: const Offset(0, 4),
                ),
              ],
            ),
            child: Row(
              children: [
                Container(
                  width: 52,
                  height: 52,
                  decoration: BoxDecoration(
                    color: context.acentoTint,
                    borderRadius: BorderRadius.circular(16),
                  ),
                  child: Icon(s.icona, color: acento, size: 30),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        s.nome,
                        style: const TextStyle(
                          fontSize: 19,
                          fontWeight: FontWeight.w900,
                          color: AppTheme.textPrimary,
                        ),
                      ),
                      const SizedBox(height: 2),
                      Text(
                        s.di,
                        style: const TextStyle(
                          fontSize: 15,
                          color: AppTheme.textSecondary,
                        ),
                      ),
                    ],
                  ),
                ),
                const SizedBox(width: 8),
                Text(
                  '${s.n}',
                  style: TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.w900,
                    color: acento,
                  ),
                ),
                Icon(Icons.chevron_right_rounded, color: acento),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

/// El dibujo de una palabra; sin lámina, la palabra escrita en grande.
class _Debuxo extends StatelessWidget {
  final PezaEscoita p;
  final AppLanguage lang;
  final double ancho;
  const _Debuxo({required this.p, required this.lang, this.ancho = 140});

  @override
  Widget build(BuildContext context) {
    if (p.lamina case final c?) {
      return LaminaPalabra(
        clave: c,
        significado: p.palabra,
        lang: lang,
        ancho: ancho,
      );
    }
    return Semantics(
      image: true,
      label: p.palabra,
      child: Container(
        width: ancho,
        height: ancho * 0.75,
        alignment: Alignment.center,
        decoration: BoxDecoration(
          color: context.acentoTint,
          borderRadius: BorderRadius.circular(16),
        ),
        child: Text(
          p.palabra,
          textAlign: TextAlign.center,
          style: TextStyle(
            fontSize: 22,
            fontWeight: FontWeight.w900,
            color: context.acento,
          ),
        ),
      ),
    );
  }
}

Future<void> _soar(
  OfflineAudioService? a,
  String texto,
  AppLanguage lang,
) async {
  if (a == null || texto.isEmpty) return;
  try {
    await a.playAsset(voiceAssetPath(VoiceStyle.tutor, texto, lang));
  } catch (_) {
    // Sin grabación todavía: el texto sigue en pantalla para leerlo.
  }
}

class _ParesScreen extends StatelessWidget {
  final BancoEscoita banco;
  final AppLanguage lang;
  final OfflineAudioService? audio;
  final String? cursoId;
  final int? mes;
  const _ParesScreen({
    required this.banco,
    required this.lang,
    required this.audio,
    required this.cursoId,
    required this.mes,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = lang == AppLanguage.gl;
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: AppBar(
        title: Text(isGl ? 'Escoita e sinala' : 'Escucha y señala'),
      ),
      body: ListView(
        key: const Key('escoita_pares_lista'),
        padding: const EdgeInsets.all(16),
        children: [
          for (var i = 0; i < banco.pares.length; i++)
            Entrada(
              orden: i,
              child: Card(
                margin: const EdgeInsets.only(bottom: 10),
                child: ListTile(
                  key: Key('escoita_par_${banco.pares[i].id}'),
                  contentPadding: const EdgeInsets.symmetric(
                    horizontal: 16,
                    vertical: 6,
                  ),
                  title: Text(
                    '${banco.pares[i].a.palabra} · ${banco.pares[i].b.palabra}',
                    style: const TextStyle(
                      fontSize: 19,
                      fontWeight: FontWeight.w900,
                    ),
                  ),
                  trailing: Icon(
                    Icons.play_circle_fill_rounded,
                    color: context.acento,
                    size: 34,
                  ),
                  onTap: () async {
                    // «Volver a los juegos» devuelve true: se sale también
                    // de la lista de pares.
                    final volver = await Navigator.of(context).push(
                      RutaLua<bool>(
                        de: context,
                        builder: (_) => XogoPar(
                          pares: banco.pares,
                          inicio: i,
                          lang: lang,
                          audio: audio,
                          cursoId: cursoId,
                          mes: mes,
                        ),
                      ),
                    );
                    if (volver == true && context.mounted) {
                      Navigator.of(context).pop();
                    }
                  },
                ),
              ),
            ),
        ],
      ),
    );
  }
}

/// Palabras de cada ronda de «Escucha y señala».
const _rolda = 6;

/// Escucha y señala: una ronda de seis pares, empezando por el elegido y
/// siguiendo el banco. La app dice una de las dos palabras y el niño toca el
/// dibujo, con la persona adulta al lado. O-20261224-1: el acierto se celebra,
/// la solución no se da al primer intento y nada se cuenta ni se guarda.
class XogoPar extends StatefulWidget {
  final List<ParEscoita> pares;
  final int inicio;
  final AppLanguage lang;
  final OfflineAudioService? audio;
  final math.Random? azar;
  final String? cursoId;
  final int? mes;
  const XogoPar({
    super.key,
    required this.pares,
    required this.inicio,
    required this.lang,
    required this.audio,
    this.azar,
    this.cursoId,
    this.mes,
  });

  @override
  State<XogoPar> createState() => _XogoParState();
}

class _XogoParState extends State<XogoPar> {
  late final math.Random _azar = widget.azar ?? math.Random();
  final _scroll = ScrollController();
  final _acertos = <OpcionToca>[];
  ExperimentoSteam? _steam;

  late int _inicio = widget.inicio;

  /// Posición en la ronda, de 0 a [_rolda] - 1.
  int _i = 0;

  /// Distinto en cada pregunta, también si un par vuelve a salir.
  int _volta = 0;
  late PezaEscoita _dita;
  bool _oida = false;
  bool _acertado = false;
  bool _probou = false;
  bool _axuda = false;
  bool _fin = false;

  ParEscoita get _par => widget.pares[(_inicio + _i) % widget.pares.length];

  @override
  void initState() {
    super.initState();
    _novaPalabra();
    _cargarSteam();
  }

  Future<void> _cargarSteam() async {
    final curso = widget.cursoId;
    final mes = widget.mes;
    if (curso == null || mes == null) return;
    try {
      final e = (await SteamDoMes.cargar()).para(curso, mes);
      if (mounted) setState(() => _steam = e);
    } catch (_) {
      // Sin experimento, el final sale sin la línea STEAM.
    }
  }

  @override
  void dispose() {
    _calar();
    _scroll.dispose();
    super.dispose();
  }

  void _calar() {
    final a = widget.audio;
    if (a == null) return;
    unawaited(a.stop().catchError((Object _) {}));
  }

  void _novaPalabra() {
    _dita = _azar.nextBool() ? _par.a : _par.b;
    _oida = false;
    _acertado = false;
    _probou = false;
    _axuda = false;
    _volta++;
  }

  Future<void> _di(String palabra) async {
    final a = widget.audio;
    if (a == null) return;
    try {
      if (a.isPlaying) await a.stop();
    } catch (_) {}
    if (mounted) await _soar(a, palabra, widget.lang);
  }

  void _escoitar() {
    setState(() => _oida = true);
    _di(_dita.palabra);
  }

  void _arriba() {
    if (_scroll.hasClients) _scroll.jumpTo(0);
  }

  void _seguinte() {
    _calar();
    setState(() {
      if (_i == _rolda - 1) {
        _fin = true;
      } else {
        _i++;
        _novaPalabra();
      }
    });
    _arriba();
  }

  void _outraRolda() {
    _calar();
    setState(() {
      _inicio = (_inicio + _rolda) % widget.pares.length;
      _i = 0;
      _fin = false;
      _acertos.clear();
      _novaPalabra();
    });
    _arriba();
  }

  /// [id] es `a` o `b` en la pregunta y la palabra en el final, para que una
  /// palabra encontrada dos veces salga una.
  OpcionToca _opcion(PezaEscoita p, String id) => OpcionToca(
        id: id,
        en: p.palabra,
        rotulo: p.palabra,
        significado: LocalizedString(gl: p.palabra, es: p.palabra),
        lamina: p.lamina,
        debuxo:
            p.lamina == null ? (_) => _Debuxo(p: p, lang: widget.lang) : null,
      );

  @override
  Widget build(BuildContext context) {
    final isGl = widget.lang == AppLanguage.gl;
    final par = _par;
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: AppBar(
        title: Text(_fin
            ? (isGl ? 'Escoita e sinala' : 'Escucha y señala')
            : '${par.a.palabra} · ${par.b.palabra}'),
      ),
      body: SafeArea(
        child: _fin ? _final(isGl) : _xogo(context, isGl, par),
      ),
    );
  }

  Widget _xogo(BuildContext context, bool isGl, ParEscoita par) {
    const texto = TextStyle(fontSize: 16, height: 1.35);
    Widget caixa(String clave, Color cor, List<Widget> fillos) => Padding(
          padding: const EdgeInsets.only(top: 14),
          child: Container(
            key: Key(clave),
            width: double.infinity,
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              color: cor,
              borderRadius: BorderRadius.circular(16),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: fillos,
            ),
          ),
        );
    final escoitar = FilledButton.icon(
      key: const Key('escoita_escoitar'),
      style: FilledButton.styleFrom(
        backgroundColor: AppTheme.tinta,
        minimumSize: const Size(220, 56),
      ),
      onPressed: _escoitar,
      icon: const Icon(Icons.volume_up_rounded),
      // El estilo va en el texto: en el botón perdería la letra de la app.
      label: Text(
        isGl ? 'Escoitar' : 'Escuchar',
        style: const TextStyle(fontSize: 20, fontWeight: FontWeight.w900),
      ),
    );
    return ListView(
      key: const Key('escoita_xogo'),
      controller: _scroll,
      padding: const EdgeInsets.all(16),
      children: [
        Text(
          'Palabra ${_i + 1} de $_rolda',
          style: TextStyle(
            fontSize: 13,
            fontWeight: FontWeight.w800,
            color: context.acento,
          ),
        ),
        const SizedBox(height: 6),
        ClipRRect(
          borderRadius: BorderRadius.circular(6),
          child: LinearProgressIndicator(
            value: (_i + 1) / _rolda,
            minHeight: 7,
            backgroundColor: AppTheme.border,
            valueColor: AlwaysStoppedAnimation<Color>(context.acento),
          ),
        ),
        const SizedBox(height: 12),
        Text(
          isGl
              ? '1. Tocade «Escoitar». 2. O neno ou a nena toca o debuxo que oíu, contigo ao lado.'
              : '1. Tocad «Escuchar». 2. El niño o la niña toca el dibujo que oyó, contigo al lado.',
          style: texto,
        ),
        const SizedBox(height: 14),
        Center(child: Latido(child: escoitar)),
        TocaECelebra(
          preguntaId: '${par.id}/$_volta',
          opciones: [_opcion(par.a, 'a'), _opcion(par.b, 'b')],
          respuesta: identical(_dita, par.a) ? 'a' : 'b',
          language: widget.lang,
          audioService: widget.audio,
          prefixoClave: 'escoita',
          conPalabra: true,
          soar: (_) => _di(_dita.palabra),
          senAvaliar: _oida ? null : _escoitar,
          onRepetir: _escoitar,
          onAcerto: (_) => setState(() {
            _acertado = true;
            _acertos.add(_opcion(_dita, _dita.palabra));
          }),
          onSenAcerto: () => setState(() {
            _axuda = _probou;
            _probou = true;
          }),
        ),
        if (_acertado)
          caixa('escoita_resposta', const Color(0xFFDCFCE7), [
            Text(
              'Era «${_dita.palabra}».',
              style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w900),
            ),
            const SizedBox(height: 8),
            Text(par.misionAcerto, style: texto),
          ])
        else if (_axuda)
          caixa('escoita_pista', AppTheme.primaryLight, [
            Text(par.pista, style: texto),
            const SizedBox(height: 6),
            Text(par.misionFallo, style: texto),
          ]),
        const SizedBox(height: 16),
        FilledButton(
          key: const Key('escoita_seguinte'),
          style: FilledButton.styleFrom(
            minimumSize: const Size.fromHeight(AppTheme.touchMin),
          ),
          onPressed: _oida ? _seguinte : null,
          child: Text(
            _i == _rolda - 1
                ? (isGl ? 'Rematar' : 'Terminar')
                : (isGl ? 'Palabra seguinte' : 'Siguiente palabra'),
            textAlign: TextAlign.center,
            style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w800),
          ),
        ),
      ],
    );
  }

  Widget _final(bool isGl) {
    final e = _steam;
    return ListView(
      key: const Key('escoita_final'),
      controller: _scroll,
      padding: const EdgeInsets.all(16),
      children: [
        FelicitacionAcertos(
          acertos: _acertos,
          language: widget.lang,
          steam: e == null
              ? null
              : '${e.nomeFenomeno.resolve(widget.lang)}: ${e.titulo.resolve(widget.lang)}',
        ),
        const SizedBox(height: 16),
        FilledButton.icon(
          key: const Key('escoita_outra_ronda'),
          style: FilledButton.styleFrom(
            minimumSize: const Size.fromHeight(AppTheme.touchMin),
          ),
          onPressed: _outraRolda,
          icon: const Icon(Icons.replay_rounded),
          label: Text(isGl ? 'Outra rolda' : 'Otra ronda'),
        ),
        const SizedBox(height: 8),
        OutlinedButton(
          key: const Key('escoita_volver'),
          style: OutlinedButton.styleFrom(
            minimumSize: const Size.fromHeight(AppTheme.touchMin),
          ),
          onPressed: () => Navigator.of(context).pop(true),
          child: Text(
            isGl ? 'Volver aos xogos' : 'Volver a los juegos',
            textAlign: TextAlign.center,
          ),
        ),
      ],
    );
  }
}

class _GruposScreen extends StatelessWidget {
  final String titulo;
  final List<GrupoEscoita> grupos;
  final AppLanguage lang;
  final OfflineAudioService? audio;
  const _GruposScreen({
    required this.titulo,
    required this.grupos,
    required this.lang,
    required this.audio,
  });

  @override
  Widget build(BuildContext context) => Scaffold(
        backgroundColor: AppTheme.pageBg,
        appBar: AppBar(title: Text(titulo)),
        body: ListView(
          key: const Key('escoita_grupos'),
          padding: const EdgeInsets.all(16),
          children: [
            for (var i = 0; i < grupos.length; i++)
              Entrada(
                orden: i,
                child: Card(
                  margin: const EdgeInsets.only(bottom: 14),
                  child: Padding(
                    padding: const EdgeInsets.all(14),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          grupos[i].titulo,
                          style: const TextStyle(
                            fontSize: 19,
                            fontWeight: FontWeight.w900,
                          ),
                        ),
                        if (grupos[i].subtitulo.isNotEmpty) ...[
                          const SizedBox(height: 4),
                          Text(
                            grupos[i].subtitulo,
                            style: const TextStyle(
                              fontSize: 15,
                              color: AppTheme.textSecondary,
                            ),
                          ),
                        ],
                        const SizedBox(height: 10),
                        for (final p in grupos[i].pezas)
                          _FilaPeza(p: p, lang: lang, audio: audio),
                      ],
                    ),
                  ),
                ),
              ),
          ],
        ),
      );
}

class _FilaPeza extends StatelessWidget {
  final PezaEscoita p;
  final AppLanguage lang;
  final OfflineAudioService? audio;
  const _FilaPeza({required this.p, required this.lang, required this.audio});

  @override
  Widget build(BuildContext context) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 8),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            _Debuxo(p: p, lang: lang, ancho: 96),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      Flexible(
                        child: Text(
                          p.palabra,
                          style: const TextStyle(
                            fontSize: 19,
                            fontWeight: FontWeight.w900,
                          ),
                        ),
                      ),
                      IconButton(
                        tooltip:
                            lang == AppLanguage.gl ? 'Escoitar' : 'Escuchar',
                        icon: Icon(Icons.volume_up_rounded,
                            color: context.acento),
                        onPressed: () => _soar(audio, p.palabra, lang),
                      ),
                    ],
                  ),
                  if (p.frase.isNotEmpty)
                    Text(p.frase, style: const TextStyle(fontSize: 16)),
                  if (p.accion.isNotEmpty) ...[
                    const SizedBox(height: 4),
                    Text(
                      p.accion,
                      style: const TextStyle(
                        fontSize: 15,
                        height: 1.3,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                  ],
                ],
              ),
            ),
          ],
        ),
      );
}
