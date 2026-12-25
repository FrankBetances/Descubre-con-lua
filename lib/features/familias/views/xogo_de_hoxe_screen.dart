import 'dart:async';

import 'package:flutter/material.dart';

import '../../../core/widgets/toca_e_celebra.dart';
import '../../../core/widgets/pauta_espera_recast.dart';
import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/lua_pixel.dart';
import '../../../core/brand/lua_valeria.dart';
import '../../../core/curriculum/escenas.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/localization/significados.dart';
import '../../../core/storage/calendario_store.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../core/widgets/celebracion_xuntos.dart';
import '../../../core/widgets/movimiento.dart';
import '../../../core/widgets/session_countdown_timer.dart';
import '../../../data/models/calendario_model.dart';
import '../../../data/models/dia_calendario_dual_model.dart';
import '../../../data/models/phonetic_viseme_lexicon.dart';
import '../../../data/models/tpr_curriculum_scheduler.dart';
import '../../calendario/widgets/palabras_do_dia.dart';

/// El juego de casa de un día, en palabras de casa.
///
/// El momento como título («Antes de durmir»), el texto entero, el inglés que
/// se oye desde aquí, el porqué plegado y un solo botón: «Xa o fixemos», que
/// suma a la racha de la persona adulta. Antes este juego se titulaba con el
/// nombre interno de la asamblea, y había que marcarlo «Feito Hoxe» dentro
/// del calendario.
class XogoDeHoxeScreen extends StatefulWidget {
  const XogoDeHoxeScreen({
    super.key,
    required this.dia,
    required this.eHoxe,
    required this.nomeDoDia,
    required this.language,
    required this.store,
    this.onLanguageChanged,
    this.audioService,
    this.plan,
    this.agora,
    this.timerController,
    this.escena,
  });

  final DiaCalendarioDual dia;

  /// Es el juego de HOY. El fin de semana se enseña el del lunes, y ese no
  /// se marca como hecho: no se ha hecho todavía.
  final bool eHoxe;
  final LocalizedString nomeDoDia;
  final AppLanguage language;
  final CalendarioStore store;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final OfflineAudioService? audioService;

  /// Las palabras inglesas de ese día, si el curso está cargado.
  final DailyTprPlan? plan;
  final DateTime? agora;
  final SessionCountdownController? timerController;

  /// O-20261217-5: de 2 a 6 años, la escena de la semana con el diálogo
  /// escalonado de Lúa entra en el juego del gato.
  final EscenaSemana? escena;

  @override
  State<XogoDeHoxeScreen> createState() => _XogoDeHoxeScreenState();
}

class _XogoDeHoxeScreenState extends State<XogoDeHoxeScreen> {
  late AppLanguage _language = widget.language;
  bool _porque = false;
  bool _celebrado = false;
  final _lista = ScrollController();
  late final SessionCountdownController _timer;
  late final bool _ownsTimer;

  @override
  void initState() {
    super.initState();
    _ownsTimer = widget.timerController == null;
    _timer = widget.timerController ??
        SessionCountdownController(
          initialDuration: const Duration(minutes: 3),
          extensionDuration: const Duration(minutes: 2),
          autoStart: !(widget.eHoxe && _feito),
        );
  }

  @override
  void dispose() {
    _lista.dispose();
    if (_ownsTimer) {
      _timer.dispose();
    }
    super.dispose();
  }

  @override
  void didUpdateWidget(covariant XogoDeHoxeScreen oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.language != widget.language) _language = widget.language;
  }

  void _cambiarLingua(AppLanguage l) {
    setState(() => _language = l);
    widget.onLanguageChanged?.call(l);
  }

  bool get _feito {
    final e = widget.store.estadoParaFecha(widget.agora ?? DateTime.now());
    return e == EstadoEstimulacion.soloHogar ||
        e == EstadoEstimulacion.dobleEstimulacion;
  }

  /// La respuesta es inmediata: el día queda apuntado en memoria al momento
  /// y el disco se escribe por detrás. Esperar a la escritura dejaba el botón
  /// sin respuesta un instante, justo cuando se acaba de hacer el juego.
  void _xaOFixemos() {
    _timer.pause();
    unawaited(widget.store.registrarHogar(widget.agora ?? DateTime.now()));
    // O-20261222-3: «Ya lo hicimos» también se celebra entre los dos.
    setState(() => _celebrado = true);
    if (_lista.hasClients) {
      _lista.animateTo(
        0,
        duration: const Duration(milliseconds: 350),
        curve: Curves.easeOut,
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final lang = _language;
    final isGl = lang == AppLanguage.gl;
    final fam = widget.dia.familias;
    final tpr = widget.dia.profesorado.tprIngles?.trim() ?? '';
    final dia = widget.nomeDoDia.resolve(lang);
    final feito = widget.eHoxe && _feito;

    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: widget.eHoxe
            ? (isGl ? 'O xogo de hoxe' : 'El juego de hoy')
            : (isGl
                ? 'O xogo do ${dia.toLowerCase()}'
                : 'El juego del ${dia.toLowerCase()}'),
        language: lang,
        onLanguageChanged: _cambiarLingua,
      ),
      body: SafeArea(
        child: Column(
          children: [
            Expanded(
              child: ListView(
                key: const Key('xogo_de_hoxe'),
                controller: _lista,
                padding: const EdgeInsets.fromLTRB(20, 18, 20, 24),
                children: [
                  Text(
                    '${dia.toUpperCase()} · 3 MIN',
                    style: TextStyle(
                      fontSize: 12.5,
                      fontWeight: FontWeight.w800,
                      letterSpacing: 0.8,
                      color: context.acento,
                    ),
                  ),
                  if (_celebrado) ...[
                    const SizedBox(height: 12),
                    CelebracionXuntos(
                      key: const Key('xogo_celebracion'),
                      language: lang,
                      agora: widget.agora,
                      titular: isGl
                          ? 'Bravo! Rematastes os 3 minutos de xogo xuntos.'
                          : '¡Bravo! Habéis completado los 3 minutos de juego juntos.',
                    ),
                  ],
                  if (widget.escena case final e?
                      when e.dialogo.isNotEmpty) ...[
                    const SizedBox(height: 10),
                    DialogoLuaXogo(
                      escena: e,
                      language: lang,
                      audioService: widget.audioService,
                    ),
                  ],
                  if (!feito) ...[
                    const SizedBox(height: 10),
                    SessionCountdownTimer(
                      language: lang,
                      audioService: widget.audioService,
                      controller: _timer,
                      compact: true,
                      finishLabel: isGl
                          ? 'Xa o fixemos! Celebrar'
                          : '¡Ya lo hicimos! Celebrar',
                      onFinishAndRate: () {
                        if (widget.eHoxe) _xaOFixemos();
                        setState(() => _celebrado = true);
                      },
                    ),
                  ],
                  const SizedBox(height: 14),
                  Text(
                    isGl ? 'O momento' : 'El momento',
                    style: const TextStyle(
                      fontSize: 14,
                      fontWeight: FontWeight.w700,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                  Semantics(
                    header: true,
                    child: Text(
                      fam.momento.resolve(lang),
                      key: const Key('xogo_momento'),
                      style: const TextStyle(
                        fontFamily: AppTheme.fontTitulos,
                        fontSize: 29,
                        fontWeight: FontWeight.w600,
                        color: AppTheme.tinta,
                        height: 1.1,
                      ),
                    ),
                  ),
                  const SizedBox(height: 14),
                  Text(
                    fam.rutinaFogar.resolve(lang),
                    key: const Key('xogo_texto'),
                    style: const TextStyle(
                      fontSize: 18,
                      color: AppTheme.textPrimary,
                      height: 1.5,
                    ),
                  ),
                  if (tpr.isNotEmpty) ...[
                    const SizedBox(height: 22),
                    _Ingles(
                      frase: tpr,
                      plan: widget.plan,
                      language: lang,
                      audioService: widget.audioService,
                    ),
                  ],
                  const SizedBox(height: 18),
                  _Pregado(
                    titulo: isGl ? 'Por que funciona' : 'Por qué funciona',
                    aberto: _porque,
                    onTap: () => setState(() => _porque = !_porque),
                    textos: [
                      fam.consignaFamilia.resolve(lang),
                      fam.fraseConexion.resolve(lang),
                    ],
                  ),
                ],
              ),
            ),
            _BarraFeito(
              eHoxe: widget.eHoxe,
              feito: feito,
              racha: widget.store.rachaActual,
              language: lang,
              nomeDoDia: dia,
              onFeito: _xaOFixemos,
            ),
          ],
        ),
      ),
    );
  }
}

/// La frase en inglés del juego, con su voz, y las palabras del día.
class _Ingles extends StatelessWidget {
  const _Ingles({
    required this.frase,
    required this.plan,
    required this.language,
    required this.audioService,
  });

  final String frase;
  final DailyTprPlan? plan;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final resolvedFrase = PhoneticVisemeLexicon.resolve(frase);
    final phoneticFrase = resolvedFrase.phoneticFor(language);
    final meaningFrase = Significados.de(frase)?.resolve(language) ?? '';
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            isGl ? 'EN INGLÉS, CO CORPO' : 'EN INGLÉS, CON EL CUERPO',
            style: const TextStyle(
              fontSize: 12.5,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.8,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 8),
          Row(
            children: [
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      '«$frase»',
                      key: const Key('xogo_ingles'),
                      style: const TextStyle(
                        fontSize: 19,
                        fontWeight: FontWeight.w800,
                        color: AppTheme.textPrimary,
                        height: 1.3,
                      ),
                    ),
                    if (phoneticFrase.isNotEmpty) ...[
                      const SizedBox(height: 3),
                      Text(
                        '[$phoneticFrase]',
                        style: TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.w700,
                          color: context.acento,
                        ),
                      ),
                    ],
                    if (meaningFrase.isNotEmpty)
                      Text(
                        meaningFrase,
                        style: const TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.w600,
                          color: AppTheme.textSecondary,
                          height: 1.3,
                        ),
                      ),
                  ],
                ),
              ),
              const SizedBox(width: 8),
              BotonEscuchar(
                audioService: audioService,
                texto: frase,
                language: AppLanguage.en,
                interfaz: language,
                style: estiloIngles(frase, paraNeno: true),
                compacto: true,
                descripcion: frase,
              ),
            ],
          ),
          PautaEsperaRecast(tipo: 'xogo', language: language),
          if (plan case final p? when p.newWords.isNotEmpty) ...[
            const SizedBox(height: 12),
            PalabrasDoDia(
              plan: p,
              language: language,
              audioService: audioService,
              paraFogar: true,
              detalle: false,
            ),
          ],
        ],
      ),
    );
  }
}

/// El porqué, plegado: la teoría no va delante de lo que hay que hacer.
class _Pregado extends StatelessWidget {
  const _Pregado({
    required this.titulo,
    required this.aberto,
    required this.onTap,
    required this.textos,
  });

  final String titulo;
  final bool aberto;
  final VoidCallback onTap;
  final List<String> textos;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.white,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        side: const BorderSide(color: AppTheme.border),
      ),
      clipBehavior: Clip.antiAlias,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          InkWell(
            key: const Key('xogo_por_que'),
            onTap: onTap,
            child: ConstrainedBox(
              constraints: const BoxConstraints(minHeight: 52),
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 16),
                child: Row(
                  children: [
                    Icon(
                      Icons.lightbulb_outline_rounded,
                      color: context.acento,
                      size: 22,
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Text(
                        titulo,
                        style: const TextStyle(
                          fontSize: 16,
                          fontWeight: FontWeight.w800,
                          color: AppTheme.textPrimary,
                        ),
                      ),
                    ),
                    Icon(
                      aberto
                          ? Icons.expand_less_rounded
                          : Icons.expand_more_rounded,
                      color: AppTheme.textSecondary,
                    ),
                  ],
                ),
              ),
            ),
          ),
          if (aberto)
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  for (final t in textos.where((t) => t.trim().isNotEmpty))
                    Padding(
                      padding: const EdgeInsets.only(top: 8),
                      child: Text(
                        t,
                        style: const TextStyle(
                          fontSize: 15.5,
                          color: AppTheme.textPrimary,
                          height: 1.45,
                        ),
                      ),
                    ),
                ],
              ),
            ),
        ],
      ),
    );
  }
}

/// Abajo, el único botón: «Xa o fixemos». Hecho, Lúa lo celebra con la
/// racha de la persona adulta; nunca con nada de la criatura.
class _BarraFeito extends StatelessWidget {
  const _BarraFeito({
    required this.eHoxe,
    required this.feito,
    required this.racha,
    required this.language,
    required this.nomeDoDia,
    required this.onFeito,
  });

  final bool eHoxe;
  final bool feito;
  final int racha;
  final AppLanguage language;
  final String nomeDoDia;
  final VoidCallback onFeito;

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.fromLTRB(20, 12, 20, 16),
      color: Colors.white,
      child: !eHoxe
          ? Text(
              isGl
                  ? 'Este xogo é para o ${nomeDoDia.toLowerCase()}. Ese día podedes marcalo como feito.'
                  : 'Este juego es para el ${nomeDoDia.toLowerCase()}. Ese día podréis marcarlo como hecho.',
              key: const Key('xogo_non_e_hoxe'),
              style: const TextStyle(
                fontSize: 15,
                color: AppTheme.textSecondary,
                height: 1.35,
              ),
            )
          : feito
              ? Row(
                  key: const Key('xogo_feito'),
                  children: [
                    const ExcludeSemantics(
                      child: LuaPixel(pose: LuaPose.head, size: 40),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Text(
                        racha > 1
                            ? (isGl
                                ? 'Feito. Levades $racha días seguidos.'
                                : 'Hecho. Lleváis $racha días seguidos.')
                            : (isGl
                                ? 'Feito hoxe. Moi ben!'
                                : 'Hecho hoy. ¡Muy bien!'),
                        style: const TextStyle(
                          fontSize: 16,
                          fontWeight: FontWeight.w800,
                          color: AppTheme.successInk,
                          height: 1.3,
                        ),
                      ),
                    ),
                  ],
                )
              : SizedBox(
                  height: 56,
                  child: ElevatedButton.icon(
                    key: const Key('xogo_xa_o_fixemos'),
                    onPressed: onFeito,
                    icon: const Icon(Icons.check_rounded, size: 24),
                    label: Text(
                      isGl ? 'Xa o fixemos' : 'Ya lo hicimos',
                      style: const TextStyle(
                        fontSize: 17,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                ),
    );
  }
}

/// O-20261217-5: la escena de la semana en el juego del gato. Lúa hace las
/// preguntas una a una, de lo que ya sabe a lo que pasa en casa; la persona
/// adulta escucha la pregunta, espera, ve la respuesta y pasa a la siguiente.
class DialogoLuaXogo extends StatefulWidget {
  const DialogoLuaXogo({
    super.key,
    required this.escena,
    required this.language,
    this.audioService,
  });

  final EscenaSemana escena;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  @override
  State<DialogoLuaXogo> createState() => _DialogoLuaXogoState();
}

class _DialogoLuaXogoState extends State<DialogoLuaXogo> {
  int _i = 0;
  bool _resposta = false;

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final pasos = widget.escena.dialogo;
    final p = pasos[_i];
    final ultimo = _i == pasos.length - 1;
    final w = widget.escena.palabras[p.lamina];
    // O-20261222-3: cada pregunta, su color, su lámina grande y Lúa hablando.
    return AnimatedContainer(
      key: const Key('xogo_escena'),
      duration: movimientoQuieto(context)
          ? Duration.zero
          : const Duration(milliseconds: 350),
      padding: const EdgeInsets.fromLTRB(16, 18, 16, 16),
      decoration: BoxDecoration(
        color: AppTheme.campos[_i % AppTheme.campos.length],
        borderRadius: BorderRadius.circular(28),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            widget.escena.tema.resolve(lang),
            key: const Key('xogo_escena_tema'),
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 27,
              fontWeight: FontWeight.w600,
              color: AppTheme.tinta,
              height: 1.08,
            ),
          ),
          if (widget.escena.steam case final st?) ...[
            const SizedBox(height: 4),
            Text(
              st.resolve(lang),
              style: const TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.w600,
                color: AppTheme.tinta,
                height: 1.35,
              ),
            ),
          ],
          const SizedBox(height: 12),
          // Los pasos, como las casillas del tablero: por dónde vais.
          Row(
            children: [
              for (var k = 0; k < pasos.length; k++)
                Expanded(
                  child: Container(
                    height: 10,
                    margin: EdgeInsets.only(left: k == 0 ? 0 : 5),
                    decoration: BoxDecoration(
                      color: k <= _i ? AppTheme.tinta : const Color(0x99FFFFFF),
                      borderRadius: BorderRadius.circular(5),
                    ),
                  ),
                ),
            ],
          ),
          const SizedBox(height: 8),
          Text(
            'Paso ${_i + 1} / ${pasos.length} · ${p.nomeFase.resolve(lang)}',
            key: Key('xogo_escena_paso_${_i + 1}'),
            style: const TextStyle(
              fontSize: 13,
              fontWeight: FontWeight.w800,
              color: AppTheme.tinta,
            ),
          ),
          const SizedBox(height: 10),
          Container(
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(24),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                if (w != null && w.lamina != null) ...[
                  Center(
                    child: Entrada(
                      key: ValueKey('xogo_lamina_$_i'),
                      // O-20261224-1: cualquier respuesta vale y la imagen
                      // celebra.
                      child: TocaECelebra(
                        preguntaId: '${widget.escena.id}/xogo/$_i',
                        opciones: [
                          OpcionToca(
                              id: w.clave,
                              en: w.en,
                              significado: w.significado,
                              lamina: w.lamina),
                        ],
                        language: lang,
                        audioService: widget.audioService,
                        onAcerto: (_) {},
                        prefixoClave: 'xogo_toca',
                        senMarco: 210,
                      ),
                    ),
                  ),
                  const SizedBox(height: 14),
                ],
                Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    ExcludeSemantics(
                      child: SaltoLua(
                        key: ValueKey('xogo_lua_$_i'),
                        alEntrar: true,
                        child: const MedallonLua(
                          tam: 68,
                          child: LuaValeria(ancho: 48),
                        ),
                      ),
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          BotonEscuchar(
                            key: const Key('xogo_escena_pregunta'),
                            audioService: widget.audioService,
                            texto: p.en,
                            language: AppLanguage.en,
                            interfaz: lang,
                            style: estiloIngles(p.en, paraNeno: true),
                            comoChip: true,
                            descripcion: p.en,
                          ),
                          Text(
                            p.significado.resolve(lang),
                            style: const TextStyle(
                              fontSize: 15,
                              color: AppTheme.textSecondary,
                              height: 1.3,
                            ),
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
                if (_resposta) ...[
                  const SizedBox(height: 12),
                  Entrada(
                    child: Container(
                      padding: const EdgeInsets.all(12),
                      decoration: BoxDecoration(
                        color: AppTheme.docentesTint,
                        borderRadius: BorderRadius.circular(18),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          BotonEscuchar(
                            key: const Key('xogo_escena_resposta'),
                            audioService: widget.audioService,
                            texto: p.respuesta,
                            language: AppLanguage.en,
                            interfaz: lang,
                            style: estiloIngles(p.respuesta, paraNeno: true),
                            comoChip: true,
                            descripcion: p.respuesta,
                          ),
                          Text(
                            p.respuestaSignificado.resolve(lang),
                            style: const TextStyle(
                              fontSize: 15,
                              color: AppTheme.textSecondary,
                              height: 1.3,
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                ],
              ],
            ),
          ),
          const SizedBox(height: 14),
          FilledButton(
            key: const Key('xogo_escena_seguinte'),
            style: FilledButton.styleFrom(minimumSize: const Size(0, 54)),
            onPressed: () => setState(() {
              if (!_resposta) {
                _resposta = true;
              } else {
                _resposta = false;
                _i = ultimo ? 0 : _i + 1;
              }
            }),
            child: Text(
              !_resposta
                  ? (isGl ? 'Ver a resposta' : 'Ver la respuesta')
                  : ultimo
                      ? (isGl ? 'Volver empezar' : 'Volver a empezar')
                      : (isGl ? 'Seguinte pregunta' : 'Siguiente pregunta'),
            ),
          ),
        ],
      ),
    );
  }
}
