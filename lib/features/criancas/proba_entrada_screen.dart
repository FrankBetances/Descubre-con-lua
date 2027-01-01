import 'package:flutter/material.dart';

import '../../core/audio/offline_audio_service.dart';
import '../../core/audio/voice_id.dart';
import '../../core/audio/widgets/boton_escuchar.dart';
import '../../core/brand/imaxe_escena.dart';
import '../../core/brand/lua_pixel.dart';
import '../../core/localization/app_language.dart';
import '../../core/theme/app_theme.dart';
import '../../data/models/phonetic_viseme_lexicon.dart';
import '../familias/nomes_familias.dart';
import 'criancas_store.dart';
import 'escaleira_entrada.dart';
import 'textos_rexistro.dart';
import 'proba_entrada.dart';

/// Juego de Lúa para saber por dónde empezar (P11.3, O-20270101-1).
///
/// Sale al dar de alta a un niño, se reanuda donde quedó si se interrumpe y la
/// familia lo repite cuando quiere desde la ficha. De 2 a 6 años sube y baja
/// según responde; de 0 a 2, la familia marca diez palabras.
class ProbaEntradaScreen extends StatefulWidget {
  const ProbaEntradaScreen({
    super.key,
    required this.store,
    required this.crianza,
    required this.language,
    this.audioService,
    this.agora,
    this.embutido = false,
    this.onRematada,
  });

  final CriancasStore store;
  final Crianza crianza;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final DateTime? agora;
  final bool embutido;
  final ValueChanged<ResultadoProbaEntrada>? onRematada;

  @override
  State<ProbaEntradaScreen> createState() => _ProbaEntradaScreenState();
}

class _ProbaEntradaScreenState extends State<ProbaEntradaScreen> {
  late List<Observacion> _respostas = [
    for (final code in widget.crianza.probaRespostas)
      Observacion.values[code.clamp(0, Observacion.values.length - 1)],
  ];
  ResultadoProbaEntrada? _resultado;
  final Map<String, Observacion> _primeiras = {};
  bool _ocupado = false;

  Crianza get _actual => widget.store.criancas.firstWhere(
        (c) => c.id == widget.crianza.id,
        orElse: () => widget.crianza,
      );

  Future<void> _responder(
    CatalogoProbaEntrada cat,
    PreguntaXogo pregunta,
    Observacion o,
  ) async {
    if (_ocupado) return;
    setState(() => _ocupado = true);
    final novas = [..._respostas, o];
    await widget.store.gardarRespostaProba(
      _actual.id,
      o,
      palabrasSemente: pregunta.item.palabrasSemente,
      agora: widget.agora,
    );
    final curso = _actual.curso;
    final ev = EscaleiraEntrada.xogar(cat, curso, novas);
    if (ev.terminado) {
      await _completar(
        ResultadoProbaEntrada(
          peldano: EscaleiraEntrada.peldanoDe(
            curso,
            entende: ev.entende!,
            di: ev.di!,
          ),
          entende: ev.entende,
          di: ev.di,
          semente: ev.semente,
        ),
        novas,
      );
      return;
    }
    if (mounted) {
      setState(() {
        _respostas = novas;
        _ocupado = false;
      });
    }
  }

  Future<void> _completar(
    ResultadoProbaEntrada res,
    List<Observacion> respostas,
  ) async {
    await widget.store.completarProba(
      _actual.id,
      peldano: res.peldano,
      entende: res.entende,
      di: res.di,
      semente: res.semente,
      agora: widget.agora,
    );
    if (!mounted) return;
    setState(() {
      _respostas = respostas;
      _resultado = res;
      _ocupado = false;
    });
  }

  Future<void> _gardarPrimeiras() async {
    if (_ocupado || _primeiras.isEmpty) return;
    setState(() => _ocupado = true);
    await _completar(
      ResultadoProbaEntrada(
        peldano: _actual.peldano,
        semente: {
          for (final e in _primeiras.entries)
            CriancasStore.claveRepaso(e.key): e.value,
        },
      ),
      const [],
    );
  }

  Future<void> _saltar() async {
    if (_ocupado) return;
    setState(() => _ocupado = true);
    // Saltarlo deja el punto de partida como estaba.
    final ev = ResultadoProbaEntrada(peldano: _actual.peldano);
    await widget.store.completarProba(
      _actual.id,
      peldano: ev.peldano,
      agora: widget.agora,
    );
    if (mounted) _sair(ev);
  }

  void _sair(ResultadoProbaEntrada res) {
    if (widget.onRematada case final f?) {
      f(res);
    } else {
      Navigator.of(context).pop(res);
    }
  }

  Widget _botonObservacion({
    required String chave,
    required String etiqueta,
    required String texto,
    required VoidCallback? onTap,
    bool marcada = false,
  }) =>
      Expanded(
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 3),
          child: Semantics(
            button: true,
            selected: marcada,
            label: '$etiqueta: $texto',
            child: Material(
              key: Key(chave),
              color: marcada ? AppTheme.tinta : Colors.white,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(14),
                side: BorderSide(
                    color: marcada ? AppTheme.tinta : AppTheme.border),
              ),
              child: InkWell(
                borderRadius: BorderRadius.circular(14),
                onTap: onTap,
                child: ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 54),
                  child: Center(
                    child: Padding(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 6,
                        vertical: 10,
                      ),
                      child: Text(
                        texto,
                        textAlign: TextAlign.center,
                        style: TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.w800,
                          color: marcada ? Colors.white : AppTheme.textPrimary,
                        ),
                      ),
                    ),
                  ),
                ),
              ),
            ),
          ),
        ),
      );

  /// Los tres botones, en fila o, con letra grande, uno debajo de otro.
  Widget _opcions(List<Widget> botons) =>
      MediaQuery.textScalerOf(context).scale(13) > 17
          ? Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                for (final b in botons)
                  Padding(
                    padding: const EdgeInsets.only(bottom: 4),
                    child: Row(children: [b]),
                  ),
              ],
            )
          : Row(children: botons);

  Widget _vistaPrimeiras(CatalogoProbaEntrada cat) {
    final lang = widget.language;
    final gl = lang == AppLanguage.gl;
    final nome = _actual.nome;
    return ListView(
      key: const Key('proba_primeiras'),
      padding: const EdgeInsets.fromLTRB(20, 8, 20, 28),
      children: [
        Text(
          gl
              ? 'Dez palabras para saber por onde empezar'
              : 'Diez palabras para saber por dónde empezar',
          key: const Key('proba_titulo'),
          style: const TextStyle(
            fontSize: 19,
            fontWeight: FontWeight.w800,
            color: AppTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 4),
        Text(
          gl
              ? 'Dicídelle cada palabra co seu xesto e marcade o que vedes en $nome. As que non teñades claras, deixádeas sen marcar.'
              : 'Decidle cada palabra con su gesto y marcad lo que veis en $nome. Las que no tengáis claras, dejadlas sin marcar.',
          style: const TextStyle(
            fontSize: 15,
            color: AppTheme.textSecondary,
            height: 1.35,
          ),
        ),
        const SizedBox(height: 12),
        ConTextosRexistro(
          language: lang,
          builder: (context, t) => Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              for (final p in cat.primeiras)
                Container(
                  margin: const EdgeInsets.only(bottom: 10),
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(18),
                    border: Border.all(color: AppTheme.border),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Row(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          LaminaPalabra(
                            clave: p.lamina,
                            significado: p.significado.resolve(lang),
                            lang: lang,
                            ancho: 72,
                          ),
                          const SizedBox(width: 12),
                          Expanded(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                BotonEscuchar(
                                  audioService: widget.audioService,
                                  texto: p.en,
                                  language: AppLanguage.en,
                                  interfaz: lang,
                                  style: estiloIngles(p.en, paraNeno: true),
                                  comoChip: true,
                                  colorChip: context.acento,
                                  descripcion: p.en,
                                  significado: p.significado,
                                ),
                                const SizedBox(height: 4),
                                Text(
                                  '[${PhoneticVisemeLexicon.resolve(p.en).phoneticFor(lang)}] · ${p.significado.resolve(lang)}',
                                  style: const TextStyle(
                                    fontSize: 14,
                                    fontWeight: FontWeight.w700,
                                    color: AppTheme.textPrimary,
                                  ),
                                ),
                                const SizedBox(height: 2),
                                Text(
                                  p.xesto.resolve(lang),
                                  style: const TextStyle(
                                    fontSize: 14,
                                    color: AppTheme.textSecondary,
                                    height: 1.3,
                                  ),
                                ),
                              ],
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 10),
                      _opcions([
                        for (final o in Observacion.values)
                          _botonObservacion(
                            chave: 'primeira_${p.en}_${o.name}',
                            etiqueta: p.en,
                            texto: t(o.name),
                            marcada: _primeiras[p.en] == o,
                            onTap: () => setState(() {
                              if (_primeiras[p.en] == o) {
                                _primeiras.remove(p.en);
                              } else {
                                _primeiras[p.en] = o;
                              }
                            }),
                          ),
                      ]),
                    ],
                  ),
                ),
            ],
          ),
        ),
        const SizedBox(height: 6),
        SizedBox(
          height: 52,
          child: FilledButton(
            key: const Key('primeiras_listo'),
            style: FilledButton.styleFrom(backgroundColor: AppTheme.tinta),
            onPressed: _ocupado || _primeiras.isEmpty ? null : _gardarPrimeiras,
            child: const Text(
              'Listo',
              style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800),
            ),
          ),
        ),
      ],
    );
  }

  String _nivelEnPalabras(RamaXogo rama, int e) {
    final lang = widget.language;
    final gl = lang == AppLanguage.gl;
    if (e < 0) {
      return rama == RamaXogo.entender
          ? (gl ? 'Empeza polas primeiras.' : 'Empieza por las primeras.')
          : (gl
              ? 'Aínda non, primeiro escoita.'
              : 'Todavía no, primero escucha.');
    }
    final paso = e % EscaleiraEntrada.escalonsPorCurso +
        (rama == RamaXogo.dicir ? 4 : 1);
    final idade =
        NomesFamilias.idade(EscaleiraEntrada.cursoDe(e)).resolve(lang);
    final titulo = switch (paso) {
      1 => gl ? 'Ordes co seu xesto' : 'Órdenes con su gesto',
      2 => gl ? 'Obxectos que sinala' : 'Objetos que señala',
      3 => gl
          ? 'Contrastes, coma grande e pequeno'
          : 'Contrastes, como grande y pequeño',
      4 => gl ? 'Palabras soltas' : 'Palabras sueltas',
      5 => gl ? 'Dúas palabras xuntas' : 'Dos palabras juntas',
      _ => gl ? 'Frases curtas' : 'Frases cortas',
    };
    return gl
        ? '$titulo, con palabras de $idade.'
        : '$titulo, con palabras de $idade.';
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final nome = _actual.nome;

    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: AppBar(
        backgroundColor: AppTheme.campoCoral,
        elevation: 0,
        automaticallyImplyLeading: !widget.embutido,
        titleSpacing: widget.embutido ? 20 : null,
        title: Text(
          isGl ? 'Xogo de Lúa · $nome' : 'Juego de Lúa · $nome',
          style: const TextStyle(
            fontFamily: AppTheme.fontTitulos,
            fontSize: 22,
            fontWeight: FontWeight.w600,
            color: AppTheme.tinta,
          ),
        ),
        actions: [
          if (_resultado == null)
            TextButton(
              key: const Key('proba_saltar'),
              onPressed: _ocupado ? null : _saltar,
              child: Text(
                isGl ? 'Saltar' : 'Saltar',
                style: const TextStyle(
                  fontWeight: FontWeight.w700,
                  color: AppTheme.tinta,
                ),
              ),
            ),
        ],
      ),
      body: FutureBuilder<CatalogoProbaEntrada>(
        future: CatalogoProbaEntrada.cargar(),
        initialData: CatalogoProbaEntrada.lido,
        builder: (context, snap) {
          final cat = snap.data;
          if (cat == null) {
            return const Center(child: CircularProgressIndicator());
          }
          if (_resultado case final res?) {
            String lista(Observacion o) => [
                  for (final e in res.semente.entries)
                    if (e.value == o) e.key,
                ].join(', ');
            final apartados = <(String, String, String)>[
              if (res.entende case final e?)
                (
                  'proba_resumo_entende',
                  isGl ? 'Entende' : 'Entiende',
                  _nivelEnPalabras(RamaXogo.entender, e),
                ),
              if (res.di case final e?)
                (
                  'proba_resumo_di',
                  isGl ? 'Di' : 'Dice',
                  _nivelEnPalabras(RamaXogo.dicir, e),
                ),
              if (lista(Observacion.aindaNon) case final l when l.isNotEmpty)
                (
                  'proba_resumo_empeza',
                  isGl
                      ? 'A sesión de 5 minutos empeza por aquí'
                      : 'La sesión de 5 minutos empieza por aquí',
                  l,
                ),
              if (lista(Observacion.entende) case final l when l.isNotEmpty)
                (
                  'proba_resumo_practica',
                  isGl
                      ? 'Xa as entende: practícanse para que as diga'
                      : 'Ya las entiende: se practican para que las diga',
                  l,
                ),
              if (lista(Observacion.di) case final l when l.isNotEmpty)
                (
                  'proba_resumo_comproba',
                  isGl
                      ? 'Xa as di: só se comproban'
                      : 'Ya las dice: solo se comprueban',
                  l,
                ),
            ];
            return ListView(
              key: const Key('proba_resumo'),
              padding: const EdgeInsets.fromLTRB(20, 20, 20, 28),
              children: [
                const Center(child: LuaPixel(pose: LuaPose.sit, size: 96)),
                const SizedBox(height: 16),
                Text(
                  isGl
                      ? 'Xa sabemos por onde empezar con $nome'
                      : 'Ya sabemos por dónde empezar con $nome',
                  textAlign: TextAlign.center,
                  style: const TextStyle(
                    fontSize: 20,
                    fontWeight: FontWeight.w800,
                    color: AppTheme.textPrimary,
                  ),
                ),
                const SizedBox(height: 12),
                Container(
                  padding: const EdgeInsets.all(16),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(18),
                    border: Border.all(color: AppTheme.border),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      for (final (chave, titulo, texto) in apartados) ...[
                        Text(
                          titulo,
                          style: TextStyle(
                            fontSize: 14,
                            fontWeight: FontWeight.w800,
                            color: acento,
                          ),
                        ),
                        const SizedBox(height: 2),
                        Text(
                          texto,
                          key: Key(chave),
                          style: const TextStyle(
                            fontSize: 16,
                            fontWeight: FontWeight.w600,
                            color: AppTheme.textPrimary,
                            height: 1.35,
                          ),
                        ),
                        const SizedBox(height: 12),
                      ],
                      Text(
                        isGl
                            ? 'É un punto de partida, non unha nota. Podedes repetilo cando queirades desde a súa ficha.'
                            : 'Es un punto de partida, no una nota. Podéis repetirlo cuando queráis desde su ficha.',
                        style: const TextStyle(
                          fontSize: 14,
                          color: AppTheme.textSecondary,
                          height: 1.35,
                        ),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 20),
                SizedBox(
                  height: 52,
                  child: FilledButton(
                    key: const Key('proba_rematar'),
                    style:
                        FilledButton.styleFrom(backgroundColor: AppTheme.tinta),
                    onPressed: () => _sair(res),
                    child: Text(
                      isGl ? 'Continuar' : 'Continuar',
                      style: const TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                ),
              ],
            );
          }

          if (_actual.curso == 'curso_0_2') return _vistaPrimeiras(cat);

          final estado = EscaleiraEntrada.xogar(cat, _actual.curso, _respostas);
          final pregunta = estado.seguinte;
          if (pregunta == null) return const SizedBox.shrink();
          final item = pregunta.item;
          final pelDesc = cat.descricionDe(item.peldano);
          final numero = estado.feitas + 1;

          return ListView(
            key: const Key('proba_entrada_vista'),
            padding: const EdgeInsets.fromLTRB(20, 8, 20, 28),
            children: [
              Text(
                isGl
                    ? 'Xogo de Lúa para saber por onde empezar'
                    : 'Juego de Lúa para saber por dónde empezar',
                key: const Key('proba_titulo'),
                style: const TextStyle(
                  fontSize: 19,
                  fontWeight: FontWeight.w800,
                  color: AppTheme.textPrimary,
                ),
              ),
              const SizedBox(height: 4),
              Text(
                isGl
                    ? '${pelDesc?.titulo.resolve(lang) ?? ''} · pregunta $numero, ${EscaleiraEntrada.maxPreguntas} como moito'
                    : '${pelDesc?.titulo.resolve(lang) ?? ''} · pregunta $numero, ${EscaleiraEntrada.maxPreguntas} como mucho',
                key: const Key('proba_progreso'),
                style: TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w700,
                  color: acento,
                ),
              ),
              const SizedBox(height: 12),
              Container(
                padding: const EdgeInsets.all(14),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(18),
                  border: Border.all(color: AppTheme.border),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Text(
                      isGl
                          ? 'STEAM: ${item.steamTitulo.resolve(lang)} · ${item.experimentoParte.resolve(lang)}'
                          : 'STEAM: ${item.steamTitulo.resolve(lang)} · ${item.experimentoParte.resolve(lang)}',
                      key: const Key('proba_steam'),
                      style: const TextStyle(
                        fontSize: 14,
                        fontWeight: FontWeight.w700,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                    const SizedBox(height: 10),
                    Center(
                      child: LaminaPalabra(
                        clave: item.lamina,
                        significado: item.enSignificado.resolve(lang),
                        lang: lang,
                        ancho: 120,
                      ),
                    ),
                    const SizedBox(height: 10),
                    Center(
                      child: BotonEscuchar(
                        audioService: widget.audioService,
                        texto: item.en,
                        language: AppLanguage.en,
                        interfaz: lang,
                        style: estiloIngles(item.en, paraNeno: true),
                        comoChip: true,
                        colorChip: acento,
                        descripcion: item.en,
                        significado: item.enSignificado,
                      ),
                    ),
                    Builder(
                      builder: (_) {
                        final phonetic = PhoneticVisemeLexicon.resolve(item.en)
                            .phoneticFor(lang);
                        final meaning = item.enSignificado.resolve(lang);
                        return Column(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            if (phonetic.isNotEmpty) ...[
                              const SizedBox(height: 8),
                              Text(
                                '[$phonetic]',
                                key: const Key('proba_fonetica'),
                                textAlign: TextAlign.center,
                                style: const TextStyle(
                                  fontSize: 14,
                                  fontWeight: FontWeight.w700,
                                  color: AppTheme.textSecondary,
                                ),
                              ),
                            ],
                            if (meaning.isNotEmpty) ...[
                              const SizedBox(height: 4),
                              Text(
                                meaning,
                                key: const Key('proba_significado'),
                                textAlign: TextAlign.center,
                                style: const TextStyle(
                                  fontSize: 15,
                                  fontWeight: FontWeight.w700,
                                  color: AppTheme.textPrimary,
                                ),
                              ),
                            ],
                          ],
                        );
                      },
                    ),
                    const SizedBox(height: 10),
                    Text(
                      item.instrucion.resolve(lang),
                      key: const Key('proba_instrucion'),
                      style: const TextStyle(
                        fontSize: 15,
                        color: AppTheme.textPrimary,
                        height: 1.4,
                      ),
                    ),
                    if (item.obxectoCasa.resolve(lang).isNotEmpty) ...[
                      const SizedBox(height: 8),
                      Text(
                        isGl
                            ? 'Con cousas da casa: ${item.obxectoCasa.resolve(lang)}'
                            : 'Con cosas de casa: ${item.obxectoCasa.resolve(lang)}',
                        style: const TextStyle(
                          fontSize: 14,
                          color: AppTheme.textSecondary,
                        ),
                      ),
                    ],
                  ],
                ),
              ),
              const SizedBox(height: 16),
              Text(
                isGl ? 'Que ves en $nome?' : '¿Qué ves en $nome?',
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.textSecondary,
                ),
              ),
              const SizedBox(height: 8),
              ConTextosRexistro(
                language: lang,
                builder: (context, t) => _opcions([
                  for (final o in Observacion.values)
                    _botonObservacion(
                      chave: 'proba_${o.name}',
                      etiqueta: item.en,
                      texto: t(o.name),
                      onTap:
                          _ocupado ? null : () => _responder(cat, pregunta, o),
                    ),
                ]),
              ),
            ],
          );
        },
      ),
    );
  }
}
