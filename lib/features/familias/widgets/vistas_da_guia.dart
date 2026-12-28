import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/brand/lua_valeria.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/movimiento.dart';
import '../../../core/widgets/word_phonetic_card.dart';
import '../../../data/models/guia_dias_model.dart';
import '../../../data/models/leccion_model.dart';
import 'learn_duolingo.dart';

/// O-20261228-1: las pantallas de la guía de cada día en casa.
class VistaDaGuia extends StatelessWidget {
  final Widget titulo;
  final PasoLeccion paso;
  final AppLanguage lang;
  final OfflineAudioService? audioService;
  final ValueChanged<String>? onEscoitar;

  const VistaDaGuia({
    super.key,
    required this.titulo,
    required this.paso,
    required this.lang,
    required this.audioService,
    this.onEscoitar,
  });

  static const _texto = TextStyle(
    fontSize: 16,
    height: 1.35,
    fontWeight: FontWeight.w600,
    color: AppTheme.tinta,
  );

  Widget _voz(PezaDaLeccion p) => BotonEscuchar(
        audioService: audioService,
        texto: p.en,
        language: AppLanguage.en,
        interfaz: lang,
        style: estiloIngles(p.en, paraNeno: true),
        comoChip: true,
        colorChip: DuoCores.verde,
        descripcion: p.en,
        significado: p.significado,
        onEscoitar: onEscoitar == null ? null : () => onEscoitar!(p.en),
      );

  Widget _significado(PezaDaLeccion p) => Text(
        p.significado?.resolve(lang) ?? '',
        style: const TextStyle(
          fontSize: 17,
          fontWeight: FontWeight.w700,
          color: AppTheme.textSecondary,
        ),
      );

  /// La pronunciación escrita y la versión lenta, como en las demás palabras.
  List<Widget> _amodo(PezaDaLeccion p) => [
        Text(
          '[${p.phoneticFor(lang)}]',
          style: const TextStyle(
            fontSize: 15,
            fontWeight: FontWeight.w800,
            color: DuoCores.textoVerde,
          ),
        ),
        if (audioService case final svc?)
          SlowSpeedWordButton(
            audioService: svc,
            wordItem: p.toWordItem(),
            language: lang,
            onPressedExtra: onEscoitar == null ? null : () => onEscoitar!(p.en),
          ),
      ];

  @override
  Widget build(BuildContext context) => ListView(
        key: const Key('leccion_paso'),
        padding: const EdgeInsets.fromLTRB(20, 16, 20, 20),
        children: [
          titulo,
          const SizedBox(height: 12),
          if (paso.entrada case final e?) ..._entrada(e),
          if (paso.guia case final a?) ..._actividade(context, a),
          if (paso.lista case final l?) ...[
            if (paso.texto.isNotEmpty) ...[
              Text(paso.texto, style: _texto),
              const SizedBox(height: 10),
            ],
            for (final w in l)
              _Fila(
                key: ValueKey('guia_fila_${w.peza.en}'),
                palabra: w,
                lang: lang,
                audioService: audioService,
                voz: _voz(w.peza),
                amodo: _amodo(w.peza),
              ),
          ],
          if (paso.pausa)
            const Padding(
              padding: EdgeInsets.only(top: 24),
              child: Center(
                child: SaltoLua(alEntrar: true, child: LuaValeria(ancho: 180)),
              ),
            ),
        ],
      );

  Widget _lamina(PezaDaLeccion p, String clave) => LaminaPalabra(
        clave: clave,
        significado: p.significado?.resolve(lang) ?? p.en,
        lang: lang,
        ancho: 112,
      );

  List<Widget> _entrada(EntradaDaGuia e) {
    Widget lina(IconData icono, String rotulo, String texto, Color campo) =>
        Padding(
          padding: const EdgeInsets.only(bottom: 10),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Container(
                width: 40,
                height: 40,
                decoration: BoxDecoration(color: campo, shape: BoxShape.circle),
                child: Icon(icono, color: AppTheme.tinta, size: 22),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      rotulo,
                      style: const TextStyle(
                        fontSize: 13,
                        fontWeight: FontWeight.w800,
                        color: DuoCores.textoVerde,
                      ),
                    ),
                    Text(texto, style: _texto),
                  ],
                ),
              ),
            ],
          ),
        );
    return [
      if (e.aberto case final a?) ...[
        Text(a, key: const Key('guia_aberto'), style: _texto),
        const SizedBox(height: 10),
      ],
      lina(Icons.pan_tool_rounded, e.etiquetaQue, e.que, AppTheme.campoCoral),
      lina(Icons.favorite_rounded, e.etiquetaPara, e.para, AppTheme.campoRosa),
      lina(Icons.shopping_basket_rounded, e.etiquetaNecesitades, e.necesitades,
          AppTheme.campoVerde),
      Row(
        children: [
          const Icon(Icons.schedule_rounded, color: AppTheme.tinta, size: 20),
          const SizedBox(width: 6),
          Text(e.minutos, style: _texto),
        ],
      ),
      const SizedBox(height: 14),
      Text(
        e.vosasTres,
        style: const TextStyle(
          fontSize: 19,
          fontFamily: AppTheme.fontTitulos,
          fontWeight: FontWeight.w600,
          color: AppTheme.tinta,
        ),
      ),
      const SizedBox(height: 8),
      Wrap(
        key: const Key('guia_tres'),
        spacing: 8,
        runSpacing: 8,
        children: [for (final p in e.protagonistas) _voz(p)],
      ),
      if (e.fio case final f?) ...[
        const SizedBox(height: 14),
        Row(
          key: const Key('guia_fio'),
          children: [
            const LuaValeria(ancho: 64),
            const SizedBox(width: 10),
            Expanded(child: Text(f, style: _texto)),
          ],
        ),
      ],
    ];
  }

  List<Widget> _actividade(BuildContext context, ActividadeDaGuia a) {
    final grande = MediaQuery.textScalerOf(context).scale(1) > 1.3;
    return [
      if (a.palabra case final p?) ...[
        // La lámina, pequeña y al lado de su voz: el primer bloque se ve sin
        // bajar. Con letra grande, una debajo de otra.
        if (grande) ...[
          if (p.lamina case final c?) Center(child: _lamina(p, c)),
          const SizedBox(height: 8),
          Center(child: _voz(p)),
          const SizedBox(height: 4),
          Center(child: _significado(p)),
        ] else
          Row(
            children: [
              if (p.lamina case final c?) _lamina(p, c),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    _voz(p),
                    const SizedBox(height: 4),
                    _significado(p),
                  ],
                ),
              ),
            ],
          ),
        const SizedBox(height: 12),
      ],
      if (a.momento case final m?) ...[
        Text(m, key: const Key('guia_momento'), style: _texto),
        const SizedBox(height: 8),
      ],
      for (final d in a.datos) ...[
        Text(
          d.rotulo,
          style: const TextStyle(
            fontSize: 13,
            fontWeight: FontWeight.w800,
            color: DuoCores.textoVerde,
          ),
        ),
        Text(d.texto, style: _texto),
        const SizedBox(height: 8),
      ],
      if (a.frase case final f?) ...[
        Align(alignment: Alignment.centerLeft, child: _voz(f)),
        const SizedBox(height: 4),
        _significado(f),
        const SizedBox(height: 10),
      ],
      if (a.seguridade case final s?) ...[
        Container(
          key: const Key('guia_seguridade'),
          padding: const EdgeInsets.all(10),
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(14),
            border: Border.all(color: DuoCores.laranxaTexto, width: 2),
          ),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Icon(Icons.shield_rounded,
                  color: DuoCores.laranxaTexto, size: 22),
              const SizedBox(width: 8),
              Expanded(
                child: Text([s, if (a.aoLado case final l?) l].join(' '),
                    style: _texto),
              ),
            ],
          ),
        ),
        const SizedBox(height: 10),
      ],
      if (a.conto case final c?) ...[
        Text(
          c,
          key: const Key('guia_conto'),
          style: const TextStyle(
            fontSize: 20,
            fontFamily: AppTheme.fontTitulos,
            fontWeight: FontWeight.w600,
            color: AppTheme.tinta,
          ),
        ),
        const SizedBox(height: 8),
      ],
      if (a.abrirConto case final t?) ...[
        FilledButton.icon(
          key: const Key('guia_abrir_conto'),
          style: FilledButton.styleFrom(
            backgroundColor: DuoCores.verde,
            foregroundColor: Colors.white,
            minimumSize: const Size.fromHeight(60),
          ),
          onPressed: paso.abrirConto,
          icon: const Icon(Icons.menu_book_rounded),
          label: Text(t,
              textAlign: TextAlign.center,
              style:
                  const TextStyle(fontSize: 18, fontWeight: FontWeight.w800)),
        ),
        const SizedBox(height: 12),
      ],
      if (a.senConto case final t?) ...[
        Text(t, key: const Key('guia_sen_conto'), style: _texto),
        const SizedBox(height: 12),
      ],
      for (final (i, b) in a.blocos.indexed)
        Container(
          key: ValueKey('guia_bloco_${i + 1}'),
          margin: const EdgeInsets.only(bottom: 10),
          padding: const EdgeInsets.all(12),
          decoration: BoxDecoration(
            color: const [
              AppTheme.campoMenta,
              AppTheme.campoCeo,
              AppTheme.campoCoral,
            ][i],
            borderRadius: BorderRadius.circular(18),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                '${i + 1}. ${b.titulo}',
                style: const TextStyle(
                  fontSize: 18,
                  fontFamily: AppTheme.fontTitulos,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.tinta,
                ),
              ),
              for (final l in b.linas)
                Padding(
                  padding: const EdgeInsets.only(top: 6),
                  child: Text(l, style: _texto),
                ),
            ],
          ),
        ),
      if (a.conexion case final c?) ...[
        ConexionVista(
          conexion: c,
          lang: lang,
          audioService: audioService,
        ),
        const SizedBox(height: 10),
      ],
      if (a.palabra case final p?) ...[
        Center(
          child: Column(children: [
            ..._amodo(p),
            const SizedBox(height: 8),
            BocaPasoSincronizada(
              wordItem: p.toWordItem(),
              audioService: audioService,
              language: lang,
            ),
          ]),
        ),
      ],
    ];
  }
}

/// Una palabra de la lista: lámina, voz, significado y gesto a la vista; al
/// tocar la fila se abre con qué se une.
class _Fila extends StatefulWidget {
  final PalabraDaLista palabra;
  final AppLanguage lang;
  final OfflineAudioService? audioService;
  final Widget voz;
  final List<Widget> amodo;

  const _Fila({
    super.key,
    required this.palabra,
    required this.lang,
    required this.audioService,
    required this.voz,
    required this.amodo,
  });

  @override
  State<_Fila> createState() => _FilaState();
}

class _FilaState extends State<_Fila> {
  bool _aberta = false;

  @override
  Widget build(BuildContext context) {
    final p = widget.palabra.peza;
    final lang = widget.lang;
    final grande = MediaQuery.textScalerOf(context).scale(1) > 1.3;
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Material(
        color: const Color(0xFFF2F8F7),
        borderRadius: BorderRadius.circular(18),
        child: InkWell(
          key: ValueKey('guia_abrir_${p.en}'),
          borderRadius: BorderRadius.circular(18),
          onTap: () => setState(() => _aberta = !_aberta),
          child: Padding(
            padding: const EdgeInsets.all(10),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    if (p.lamina case final c?) ...[
                      LaminaPalabra(
                        clave: c,
                        significado: p.significado?.resolve(lang) ?? p.en,
                        lang: lang,
                        ancho: grande ? 48 : 72,
                      ),
                      const SizedBox(width: 10),
                    ],
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          widget.voz,
                          const SizedBox(height: 4),
                          Text(
                            p.significado?.resolve(lang) ?? '',
                            style: const TextStyle(
                              fontSize: 16,
                              fontWeight: FontWeight.w800,
                              color: AppTheme.tinta,
                            ),
                          ),
                          if (p.xesto case final x?)
                            Text(
                              x.resolve(lang),
                              style: const TextStyle(
                                fontSize: 15,
                                height: 1.3,
                                color: AppTheme.textSecondary,
                              ),
                            ),
                        ],
                      ),
                    ),
                    Icon(
                      _aberta
                          ? Icons.expand_less_rounded
                          : Icons.expand_more_rounded,
                      color: AppTheme.tinta,
                    ),
                  ],
                ),
                if (_aberta) ...[
                  const SizedBox(height: 10),
                  if (widget.palabra.conexion case final c?) ...[
                    ConexionVista(
                      conexion: c,
                      lang: lang,
                      audioService: widget.audioService,
                    ),
                    const SizedBox(height: 8),
                  ],
                  Wrap(
                    spacing: 10,
                    runSpacing: 6,
                    crossAxisAlignment: WrapCrossAlignment.center,
                    children: widget.amodo,
                  ),
                ],
              ],
            ),
          ),
        ),
      ),
    );
  }
}
