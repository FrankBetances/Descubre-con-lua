import 'package:flutter/material.dart';

import '../../core/audio/offline_audio_service.dart';
import '../../core/audio/voice_id.dart';
import '../../core/audio/widgets/boton_escuchar.dart';
import '../../core/brand/imaxe_escena.dart';
import '../../core/brand/lua_valeria.dart';
import '../../core/localization/app_language.dart';
import '../../core/localization/significados.dart';
import '../../core/theme/app_theme.dart';
import '../../data/models/leccion_model.dart';
import '../../data/models/phonetic_viseme_lexicon.dart';
import 'criancas_store.dart';
import 'textos_rexistro.dart';

/// M1 + M4: pantalla de diez segundos al acabar el juego del día (y base para
/// «Lúa pregunta» en domingo). Muestra de 2 a 4 palabras con su lámina,
/// cuántas veces la ha oído y las cuatro opciones para la persona adulta.
class MarcarEnDezSegundosScreen extends StatelessWidget {
  const MarcarEnDezSegundosScreen({
    super.key,
    required this.store,
    required this.crianza,
    required this.semana,
    required this.palabras,
    required this.language,
    this.audioService,
    this.agora,
    this.eDomingo = false,
  });

  final CriancasStore store;
  final Crianza crianza;
  final String semana;
  final List<PezaDaLeccion> palabras;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final DateTime? agora;
  final bool eDomingo;

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final vistas = palabras.take(4).toList(growable: false);
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: AppBar(
        backgroundColor: AppTheme.campoCoral,
        elevation: 0,
        title: ConTextosRexistro(
          language: language,
          builder: (context, t) => FittedBox(
            fit: BoxFit.scaleDown,
            alignment: Alignment.centerLeft,
            child: Text(
              eDomingo ? 'Lúa pregunta' : t('titulo'),
              key: Key(eDomingo ? 'lua_pregunta_titulo' : 'marcar10_titulo'),
              style: const TextStyle(
                fontFamily: AppTheme.fontTitulos,
                fontSize: 22,
                fontWeight: FontWeight.w600,
                color: AppTheme.tinta,
              ),
            ),
          ),
        ),
      ),
      body: SafeArea(
        child: ListenableBuilder(
          listenable: store,
          builder: (context, _) => Column(
            children: [
              Expanded(
                child: ListView(
                  padding: const EdgeInsets.fromLTRB(20, 8, 20, 16),
                  children: [
                    if (eDomingo)
                      Padding(
                        padding: const EdgeInsets.only(bottom: 4),
                        child: Text(
                          isGl
                              ? 'Tres palabras desta semana para ${crianza.nome}.'
                              : 'Tres palabras de esta semana para ${crianza.nome}.',
                          style: const TextStyle(
                            fontSize: 15,
                            color: AppTheme.textSecondary,
                          ),
                        ),
                      ),
                    IntroRexistro(language: language),
                    for (final p in vistas) ...[
                      TarxetaMarcarPalabra(
                        key: ValueKey('marcar10_card_${p.en}'),
                        peza: p,
                        store: store,
                        crianzaId: crianza.id,
                        semana: semana,
                        language: language,
                        audioService: audioService,
                        agora: agora,
                        prefixoBoton: 'marcar10',
                      ),
                      const SizedBox(height: 10),
                    ],
                    ApoioRexistro(language: language),
                  ],
                ),
              ),
              Container(
                width: double.infinity,
                decoration: const BoxDecoration(
                  color: AppTheme.pageBg,
                  border: Border(top: BorderSide(color: AppTheme.border)),
                ),
                padding: const EdgeInsets.fromLTRB(20, 12, 20, 16),
                child: SizedBox(
                  height: 52,
                  child: FilledButton(
                    key: const Key('marcar10_listo'),
                    onPressed: () => Navigator.of(context).pop(),
                    child: Text(
                      isGl ? 'Listo' : 'Listo',
                      style: const TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// Qué ha visto la familia y con qué lo apunta, antes de las tarjetas.
class IntroRexistro extends StatelessWidget {
  const IntroRexistro({super.key, required this.language});

  final AppLanguage language;

  @override
  Widget build(BuildContext context) => ConTextosRexistro(
        language: language,
        builder: (context, t) => Padding(
          padding: const EdgeInsets.only(bottom: 8),
          child: Column(
            key: const Key('rexistro_intro'),
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                t('so_o_visto'),
                style: const TextStyle(
                  fontSize: 14,
                  height: 1.3,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.textPrimary,
                ),
              ),
              Text(
                t('para_que'),
                style: const TextStyle(
                  fontSize: 13.5,
                  height: 1.3,
                  color: AppTheme.textSecondary,
                ),
              ),
            ],
          ),
        ),
      );
}

/// El texto de apoyo, al final del registro.
class ApoioRexistro extends StatelessWidget {
  const ApoioRexistro({super.key, required this.language});

  final AppLanguage language;

  @override
  Widget build(BuildContext context) => ConTextosRexistro(
        language: language,
        builder: (context, t) => Text(
          t('apoio'),
          key: const Key('rexistro_apoio'),
          style: const TextStyle(
            fontSize: 13.5,
            height: 1.35,
            color: AppTheme.textSecondary,
          ),
        ),
      );
}

/// Tarjeta reutilizable de palabra con lámina, audio, contador de escuchas (M4)
/// y cuatro opciones del mismo tamaño, sin pantalla para el niño. «No estoy
/// seguro» no es una observación: no escribe ni quita ninguna marca.
class TarxetaMarcarPalabra extends StatefulWidget {
  const TarxetaMarcarPalabra({
    super.key,
    required this.peza,
    required this.store,
    required this.crianzaId,
    required this.semana,
    required this.language,
    this.audioService,
    this.agora,
    this.prefixoBoton = 'marcar10',
  });

  final PezaDaLeccion peza;
  final CriancasStore store;
  final String crianzaId;
  final String semana;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final DateTime? agora;
  final String prefixoBoton;

  @override
  State<TarxetaMarcarPalabra> createState() => _TarxetaMarcarPalabraState();

  static String textoEscoitas(int n, AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    if (isGl) return n == 1 ? 'Oíuna 1 vez' : 'Oíuna $n veces';
    return n == 1 ? 'La ha oído 1 vez' : 'La ha oído $n veces';
  }
}

class _TarxetaMarcarPalabraState extends State<TarxetaMarcarPalabra>
    with AutomaticKeepAliveClientMixin {
  static const _nonSei = 'non_sei';
  static const _opcions = ['aindaNon', 'entende', 'di', _nonSei];

  /// Lo tocado con la tarjeta abierta; solo en memoria.
  String? _escolla;

  @override
  bool get wantKeepAlive => _escolla != null;

  @override
  void didUpdateWidget(TarxetaMarcarPalabra old) {
    super.didUpdateWidget(old);
    if (old.peza.en != widget.peza.en ||
        old.semana != widget.semana ||
        old.crianzaId != widget.crianzaId) {
      _escolla = null;
    }
  }

  void _tocar(String opcion) {
    setState(() => _escolla = opcion);
    updateKeepAlive();
    if (opcion == _nonSei) return;
    widget.store.observar(
      widget.crianzaId,
      widget.semana,
      widget.peza.en,
      Observacion.values.byName(opcion),
      agora: widget.agora,
    );
  }

  @override
  Widget build(BuildContext context) {
    super.build(context);
    return ConTextosRexistro(language: widget.language, builder: _tarxeta);
  }

  Widget _tarxeta(BuildContext context, String Function(String) t) {
    final peza = widget.peza;
    final store = widget.store;
    final crianzaId = widget.crianzaId;
    final language = widget.language;
    final audioService = widget.audioService;
    final prefixoBoton = widget.prefixoBoton;
    final isGl = language == AppLanguage.gl;
    final gardada = store.observacion(crianzaId, widget.semana, peza.en);
    // Nada sale marcado de antemano, salvo lo que ya se guardó.
    final marcada =
        _escolla ?? (gardada == Observacion.aindaNon ? null : gardada.name);
    final escoitas = store.escoitasDe(crianzaId, peza.en);
    final clave = CriancasStore.claveRepaso(peza.en);
    final acento = context.acento;
    final bebe =
        store.criancas.any((c) => c.id == crianzaId && c.curso == 'curso_0_2');
    String pista(String o) =>
        t(o == 'di' && bebe ? 'di_pista_0_2' : '${o}_pista');

    // Las cuatro celdas miden lo mismo: cada una reserva el sitio de la más
    // larga y enseña la suya.
    Widget contido(String o, bool sel) => Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text(
              t(o),
              textAlign: TextAlign.center,
              style: TextStyle(
                fontSize: 13.5,
                height: 1.2,
                fontWeight: FontWeight.w800,
                color: sel ? Colors.white : AppTheme.textPrimary,
              ),
            ),
            const SizedBox(height: 2),
            Text(
              pista(o),
              textAlign: TextAlign.center,
              style: TextStyle(
                fontSize: 12,
                height: 1.2,
                color: sel ? Colors.white : AppTheme.textSecondary,
              ),
            ),
          ],
        );

    Widget boton(String o) {
      final sel = marcada == o;
      return Expanded(
        child: Padding(
          padding: const EdgeInsets.all(2),
          child: Semantics(
            button: true,
            selected: sel,
            label: '${peza.en}: ${t(o)}. ${pista(o)}',
            excludeSemantics: true,
            onTap: () => _tocar(o),
            child: Material(
              key: ValueKey('${prefixoBoton}_${peza.en}_$o'),
              color: sel ? acento : Colors.white,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(12),
                side: BorderSide(
                  color: sel ? acento : AppTheme.border,
                  width: sel ? 1.8 : 1,
                ),
              ),
              child: InkWell(
                borderRadius: BorderRadius.circular(12),
                onTap: () => _tocar(o),
                child: ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 48),
                  child: Padding(
                    padding: const EdgeInsets.symmetric(
                      horizontal: 5,
                      vertical: 6,
                    ),
                    child: IndexedStack(
                      alignment: Alignment.center,
                      index: _opcions.indexOf(o),
                      children: [
                        for (final x in _opcions) contido(x, sel),
                      ],
                    ),
                  ),
                ),
              ),
            ),
          ),
        ),
      );
    }

    return Container(
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              if (peza.lamina case final lam?) ...[
                LaminaPalabra(
                  clave: lam,
                  significado: peza.significado?.resolve(language) ?? peza.en,
                  lang: language,
                  ancho: 48,
                ),
                const SizedBox(width: 12),
              ],
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    BotonEscuchar(
                      audioService: audioService,
                      texto: peza.en,
                      language: AppLanguage.en,
                      interfaz: language,
                      style: estiloIngles(peza.en, paraNeno: true),
                      comoChip: true,
                      colorChip: acento,
                      descripcion: peza.en,
                      significado: peza.significado,
                      onEscoitar: () => store.rexistrarEscoita(
                        crianzaId,
                        peza.en,
                      ),
                    ),
                    Builder(
                      builder: (context) {
                        final phonetic = PhoneticVisemeLexicon.resolve(peza.en)
                            .phoneticFor(language);
                        final meaning =
                            (peza.significado ?? Significados.de(peza.en))
                                    ?.resolve(language) ??
                                '';
                        if (phonetic.isEmpty && meaning.isEmpty) {
                          return const SizedBox.shrink();
                        }
                        return Padding(
                          padding: const EdgeInsets.only(top: 2),
                          child: Wrap(
                            spacing: 8,
                            children: [
                              if (phonetic.isNotEmpty)
                                Text(
                                  '[$phonetic]',
                                  style: TextStyle(
                                    fontSize: 14,
                                    fontWeight: FontWeight.w700,
                                    color: acento,
                                  ),
                                ),
                              if (meaning.isNotEmpty)
                                Text(
                                  meaning,
                                  style: const TextStyle(
                                    fontSize: 14,
                                    fontWeight: FontWeight.w600,
                                    color: AppTheme.textPrimary,
                                    height: 1.3,
                                  ),
                                ),
                            ],
                          ),
                        );
                      },
                    ),
                    // Sin cuenta no hay línea: «0 veces» justo después de
                    // escucharla no dice la verdad.
                    if (escoitas > 0)
                      Text(
                        TarxetaMarcarPalabra.textoEscoitas(escoitas, language),
                        key: ValueKey('escoitas_$clave'),
                        style: const TextStyle(
                          fontSize: 13,
                          color: AppTheme.textSecondary,
                        ),
                      ),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 8),
          for (final fila in const [
            ['aindaNon', 'entende'],
            ['di', _nonSei],
          ])
            IntrinsicHeight(
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [for (final o in fila) boton(o)],
              ),
            ),
          if (_escolla case final o?)
            Padding(
              key: ValueKey('${prefixoBoton}_${peza.en}_lua'),
              padding: const EdgeInsets.only(top: 6),
              child: Semantics(
                liveRegion: true,
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const LuaValeria(ancho: 26, cara: CaraLua.love),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        // Con marca guardada, «no estoy seguro» no la quita: se dice.
                        t(o == _nonSei && gardada != Observacion.aindaNon
                            ? 'non_sei_lua_xa'
                            : '${o}_lua'),
                        style: const TextStyle(
                          fontSize: 13.5,
                          height: 1.3,
                          fontWeight: FontWeight.w700,
                          color: AppTheme.textPrimary,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          const SizedBox(height: 8),
          // O-20261218-1: la familia elige las palabras más importantes; esas
          // son las que se repiten hasta dominarlas.
          Builder(builder: (context) {
            final importante = store.eImportante(crianzaId, peza.en);
            final texto = importante
                ? (isGl ? 'Importante para nós' : 'Importante para nosotros')
                : (isGl ? 'Marcar como importante' : 'Marcar como importante');
            return Semantics(
              button: true,
              toggled: importante,
              label: '${peza.en}: $texto',
              child: Material(
                key: ValueKey('${prefixoBoton}_${peza.en}_importante'),
                color:
                    importante ? acento.withValues(alpha: 0.12) : Colors.white,
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(12),
                  side: BorderSide(
                    color: importante ? acento : AppTheme.border,
                    width: importante ? 1.8 : 1,
                  ),
                ),
                child: InkWell(
                  borderRadius: BorderRadius.circular(12),
                  onTap: () => store.marcarImportante(
                    crianzaId,
                    peza.en,
                    !importante,
                  ),
                  child: ConstrainedBox(
                    constraints: const BoxConstraints(minHeight: 48),
                    child: Padding(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 10,
                        vertical: 10,
                      ),
                      child: Row(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          Icon(
                            importante
                                ? Icons.star_rounded
                                : Icons.star_outline_rounded,
                            color: importante ? acento : AppTheme.textSecondary,
                            size: 22,
                          ),
                          const SizedBox(width: 8),
                          Flexible(
                            child: Text(
                              texto,
                              textAlign: TextAlign.center,
                              style: const TextStyle(
                                fontSize: 13.5,
                                fontWeight: FontWeight.w800,
                                color: AppTheme.textPrimary,
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                ),
              ),
            );
          }),
        ],
      ),
    );
  }
}
