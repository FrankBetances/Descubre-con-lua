import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/brand/lamina_vector.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/toca_e_celebra.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../data/models/plan_escoita_model.dart';
import '../../../data/models/steam_do_mes_model.dart';
import '../../docentes/nomes_docentes.dart';
import '../../familias/nomes_familias.dart';
import '../../familias/widgets/selector_idade.dart';
import '../../../core/curriculum/escenas.dart';
import '../../docentes/widgets/hoxe_na_aula.dart';
import '../../familias/widgets/escena_da_semana_card.dart';
import '../../leccions/widgets/proxecto_0_2.dart';
import '../ar/ar_bridge.dart';
import '../data/ar_estimulacion_model.dart';
import '../data/estimulacion_ui.dart';
import '../data/seccions_asombro_model.dart';
import '../data/xogo_simbolico_model.dart';
import 'ar_actividad_screen.dart';

/// Estimulación da linguaxe e do pensamento en catro seccións vertebradas
/// polo experimento STEAM e o asombro cotián do mes (O-20261130-1):
///   Arriba: tarxeta «O asombro do mes» (experimento, asombro, material,
///   seguridade, pregunta de pensar e «Pensamos STEAM»).
///   Debaixo: cuadrícula 2x2 coas 4 seccións na orde de Frank:
///     1. Imitación («Fálalle así», RA con Lúa e espello facial, xestos)
///     2. Comunicación expresiva («Palabras que medran»)
///     3. Comunicación receptiva («Escoita (o par)» e ordes TPR do STEAM)
///     4. Xogo simbólico (peza graduada por idade en `xogo_simbolico.json`)
class EstimulacionScreen extends StatefulWidget {
  const EstimulacionScreen({
    super.key,
    required this.language,
    required this.onLanguageChanged,
    this.audioService,
    this.initialCursoId = 'curso_3_4',
    this.initialMes = 1,
    this.enAula = false,
    this.onCambiarCurso,
    this.initialSeccion,
    this.arBridge = const MethodChannelArBridge(),
  });

  final AppLanguage language;
  final ValueChanged<AppLanguage> onLanguageChanged;
  final OfflineAudioService? audioService;
  final String initialCursoId;
  final int initialMes;
  final bool enAula;
  final ValueChanged<String>? onCambiarCurso;
  final String? initialSeccion;
  final ArBridge arBridge;

  @override
  State<EstimulacionScreen> createState() => _EstimulacionScreenState();
}

class _EstimulacionScreenState extends State<EstimulacionScreen> {
  late AppLanguage _lang;
  late String _cursoId;
  late int _mes;
  String? _seccionActiva;

  EstimulacionUi? _ui = EstimulacionUi.lido;
  PlanEscoita? _plan = PlanEscoita.lido;
  Proxectos02? _proxectos = Proxectos02.lidos;
  SteamDoMes? _steam = SteamDoMes.lido;
  ArEstimulacionPlan? _arPlan = ArEstimulacionPlan.lido;
  ArAvailability? _arAvailability;
  PlanXogoSimbolico? _xogoSimbolico = PlanXogoSimbolico.lido;
  PlanSeccionsAsombro? _seccionsAsombro = PlanSeccionsAsombro.lido;

  @override
  void initState() {
    super.initState();
    _lang = widget.language;
    _cursoId = widget.initialCursoId;
    _mes = widget.initialMes.clamp(1, 10);
    _seccionActiva = widget.initialSeccion;
    _cargar();
  }

  @override
  void didUpdateWidget(covariant EstimulacionScreen oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.language != widget.language) {
      _lang = widget.language;
    }
  }

  Future<void> _cargar() async {
    final uiFuture = _ui == null ? EstimulacionUi.cargar() : Future.value(_ui!);
    final planFuture =
        _plan == null ? PlanEscoita.cargar() : Future.value(_plan);
    final proxFuture =
        _proxectos == null ? Proxectos02.cargar() : Future.value(_proxectos!);
    final steamFuture =
        _steam == null ? SteamDoMes.cargar() : Future.value(_steam!);
    final arFuture =
        _arPlan == null ? ArEstimulacionPlan.cargar() : Future.value(_arPlan!);
    final arAvailFuture = widget.arBridge.checkAvailability();
    final xogoFuture = _xogoSimbolico == null
        ? PlanXogoSimbolico.cargar()
        : Future.value(_xogoSimbolico!);
    final secFuture = _seccionsAsombro == null
        ? PlanSeccionsAsombro.cargar()
        : Future.value(_seccionsAsombro!);

    final ui = await uiFuture;
    final plan = await planFuture;
    final prox = await proxFuture;
    final steam = await steamFuture;
    final ar = await arFuture;
    final arAvail = await arAvailFuture;
    final xogo = await xogoFuture;
    final sec = await secFuture;
    if (!mounted) return;
    setState(() {
      _ui = ui;
      _plan = plan;
      _proxectos = prox;
      _steam = steam;
      _arPlan = ar;
      _arAvailability = arAvail;
      _xogoSimbolico = xogo;
      _seccionsAsombro = sec;
    });
  }

  void _cambiarLingua(AppLanguage l) {
    setState(() => _lang = l);
    widget.onLanguageChanged(l);
  }

  @override
  Widget build(BuildContext context) {
    final lang = _lang;
    final ui = _ui;
    final enAula = widget.enAula;
    final portalNombre =
        (enAula ? NomesDocentes.estimulacion : NomesFamilias.estimulacion)
            .resolve(lang);

    if (ui == null) {
      return Scaffold(
        backgroundColor: AppTheme.pageBg,
        appBar: Cabecera(
          titulo: portalNombre,
          language: lang,
          onLanguageChanged: _cambiarLingua,
        ),
        body: const Center(child: CircularProgressIndicator()),
      );
    }

    final mesCal = EstimulacionUi.calendarioDeMes(_mes);
    final steamExp = _steam?.para(_cursoId, mesCal);
    final peza = _cursoId == 'curso_0_2' ? null : _plan?.de(_cursoId, _mes);
    final proxecto = _cursoId == 'curso_0_2' ? _proxectos?.doMes(mesCal) : null;
    final entradaAsombro = _seccionsAsombro?.para(_cursoId, _mes);
    final pezaXogo = _xogoSimbolico?.para(_cursoId, _mes);
    final arEscena = _arPlan?.escenaDe(_cursoId, _mes);
    final arFacial =
        arEscena != null ? _arPlan?.facialDe(arEscena.faceId) : null;

    final steamTitulo = steamExp?.titulo.resolve(lang) ??
        entradaAsombro?.steamTitulo.resolve(lang) ??
        peza?.steamTitulo.resolve(lang) ??
        proxecto?.steam?.resolve(lang);
    final asombroTexto = steamExp?.asombro?.resolve(lang) ??
        entradaAsombro?.asombro.resolve(lang) ??
        '';

    final seccionsMostrar = _seccionActiva == null
        ? ui.seccions
        : [
            for (final s in ui.seccions)
              if (s.clave == _seccionActiva) s,
          ];

    Widget tarxetaSeccion(SeccionUi s) => _TarxetaSeccionCompleta(
          key: ValueKey('seccion_estimulacion_${s.clave}'),
          ui: ui,
          seccion: s,
          bloqueAsombro: entradaAsombro?.seccions[s.clave],
          steam: steamExp,
          peza: peza,
          proxecto: proxecto,
          pezaXogo: pezaXogo,
          arPlan: _arPlan,
          arEscena: arEscena,
          arFacial: arFacial,
          arDisponible: _arAvailability?.available == true,
          arBridge: widget.arBridge,
          lang: lang,
          enAula: enAula,
          cursoId: _cursoId,
          mes: _mes,
          audioService: widget.audioService,
          onLanguageChanged: _cambiarLingua,
        );

    // O-20261202-2 (F-20261202-2): tocar un camino ENTRA en su contenido, en
    // una pantalla propia. Antes solo lo marcaba y el contenido aparecía muy
    // abajo, fuera de la vista: parecía que la tarjeta no hacía nada.
    void abrirSeccion(SeccionUi s) => Navigator.of(context).push(RutaLua(
          de: context,
          builder: (_) => Scaffold(
            backgroundColor: AppTheme.pageBg,
            appBar: Cabecera(
              titulo: '${s.numero}. ${s.titulo.resolve(lang)}',
              language: lang,
              onLanguageChanged: _cambiarLingua,
            ),
            body: SafeArea(
              child: SingleChildScrollView(
                key: ValueKey('estimulacion_seccion_pantalla_${s.clave}'),
                padding: const EdgeInsets.fromLTRB(16, 14, 16, 32),
                child: tarxetaSeccion(s),
              ),
            ),
          ),
        ));

    Widget corpoSeccions() => Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            for (final s in seccionsMostrar) ...[
              tarxetaSeccion(s),
              const SizedBox(height: 14),
            ],
          ],
        );

    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: ui.titulo.resolve(lang),
        language: lang,
        onLanguageChanged: _cambiarLingua,
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          key: const Key('estimulacion_screen'),
          padding: const EdgeInsets.fromLTRB(16, 14, 16, 32),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              _CabeceraSeccion(
                ui: ui,
                lang: lang,
                enAula: enAula,
                cursoId: _cursoId,
                mes: _mes,
                onCambiarCurso: (c) {
                  setState(() => _cursoId = c);
                  widget.onCambiarCurso?.call(c);
                },
                onCambiarMes: (m) => setState(() => _mes = m),
              ),
              const SizedBox(height: 16),
              // O-20261201-5: primero los cuatro caminos, después el asombro.
              _CuadriculaSeccions(
                ui: ui,
                lang: lang,
                seccionActiva: _seccionActiva,
                onSeleccionar: (clave) => abrirSeccion(
                    ui.seccions.firstWhere((s) => s.clave == clave)),
                onMostrarTodas: () => setState(() => _seccionActiva = null),
              ),
              const SizedBox(height: 18),
              _TarxetaAsombroMes(
                ui: ui,
                lang: lang,
                enAula: enAula,
                cursoId: _cursoId,
                steam: steamExp,
                steamTitulo: steamTitulo,
                asombroTexto: asombroTexto,
                peza: peza,
                proxecto: proxecto,
                audioService: widget.audioService,
              ),
              // O-20261217-2: de 2 a 6, la escena de la semana del mes que se
              // mira, como en 0-2 manda el proyecto: sus palabras, cómo se
              // conectan y sus preguntas en cadena.
              if (_cursoId != 'curso_0_2')
                if (EscenasRepositorio.sync(_cursoId)?.da(
                  mesCal,
                  switch (DiaQueToca.para(aula: widget.enAula)) {
                    final h when h.dia.mesCalendario == mesCal => h.dia.semana,
                    _ => 1,
                  },
                )
                    case final escena?) ...[
                  const SizedBox(height: 16),
                  EscenaDaSemanaCard(
                    key: const Key('estimulacion_escena_semana'),
                    escena: escena,
                    language: lang,
                    audioService: widget.audioService,
                    conPreguntas: true,
                  ),
                ],
              const SizedBox(height: 16),
              if (_cursoId == 'curso_0_2')
                KeyedSubtree(
                  key: const Key('bloque_estimulacion_0_2'),
                  child: corpoSeccions(),
                )
              else
                corpoSeccions(),
              if (peza?.pensamiento case final pens?) ...[
                const SizedBox(height: 18),
                Container(
                  key: const Key('tarxeta_pensamos_asombro'),
                  padding: const EdgeInsets.all(16),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(AppTheme.radiusCard),
                    border:
                        Border.all(color: const Color(0xFFE0B46B), width: 1.5),
                  ),
                  child: _BloquePensamosIntegrado(
                    ui: ui,
                    pens: pens,
                    lang: lang,
                    enAula: enAula,
                    audioService: widget.audioService,
                  ),
                ),
              ],
            ],
          ),
        ),
      ),
    );
  }
}

class _CabeceraSeccion extends StatelessWidget {
  const _CabeceraSeccion({
    required this.ui,
    required this.lang,
    required this.enAula,
    required this.cursoId,
    required this.mes,
    required this.onCambiarCurso,
    required this.onCambiarMes,
  });

  final EstimulacionUi ui;
  final AppLanguage lang;
  final bool enAula;
  final String cursoId;
  final int mes;
  final ValueChanged<String> onCambiarCurso;
  final ValueChanged<int> onCambiarMes;

  @override
  Widget build(BuildContext context) {
    final mesInfo = ui.mesUi(mes);
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: context.acento.withAlpha(70), width: 1.5),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              ClipRRect(
                borderRadius: BorderRadius.circular(14),
                child: const LaminaEscena(
                  clave: 'ico_estimulacion',
                  ancho: 52,
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Container(
                      padding: const EdgeInsets.symmetric(
                          horizontal: 10, vertical: 3),
                      decoration: BoxDecoration(
                        color: context.acentoTint,
                        borderRadius: BorderRadius.circular(999),
                      ),
                      child: Text(
                        (enAula ? ui.etiquetaAula : ui.etiquetaCasa)
                            .resolve(lang),
                        key: const Key('estimulacion_etiqueta_modo'),
                        style: TextStyle(
                          fontSize: 12.5,
                          fontWeight: FontWeight.w800,
                          letterSpacing: 0.5,
                          color: context.acento,
                        ),
                      ),
                    ),
                    const SizedBox(height: 6),
                    Text(
                      ui.titulo.resolve(lang),
                      key: const Key('estimulacion_titulo'),
                      style: const TextStyle(
                        fontFamily: AppTheme.fontTitulos,
                        fontSize: 20,
                        fontWeight: FontWeight.w700,
                        color: AppTheme.textPrimary,
                        height: 1.2,
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
          Text(
            (enAula ? ui.subtituloAula : ui.subtituloCasa).resolve(lang),
            style: const TextStyle(
              fontSize: 14.5,
              height: 1.4,
              color: AppTheme.textSecondary,
            ),
          ),
          if (enAula) ...[
            const SizedBox(height: 10),
            Container(
              key: const Key('estimulacion_guia_asemblea'),
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: context.acentoTint,
                borderRadius: BorderRadius.circular(12),
              ),
              child: Text(
                ui.guiaAsemblea.resolve(lang),
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w600,
                  height: 1.35,
                  color: AppTheme.textPrimary,
                ),
              ),
            ),
          ],
          const SizedBox(height: 14),
          Wrap(
            spacing: 10,
            runSpacing: 8,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [
              SelectorIdade(
                cursoId: cursoId,
                language: lang,
                paraAula: enAula,
                onCambiar: onCambiarCurso,
              ),
              // O-20261201-5: el mes se cambia desde aquí. Antes había debajo
              // una rejilla de diez botones (P9.3) que tapaba el asombro del
              // mes y los cuatro caminos; ahora la lista se abre con un toque.
              Material(
                color: AppTheme.pageBg,
                shape: const StadiumBorder(
                    side: BorderSide(color: AppTheme.border)),
                clipBehavior: Clip.antiAlias,
                child: InkWell(
                  key: const Key('estimulacion_mes_actual'),
                  onTap: () => _abrirMeses(context),
                  child: Padding(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                    child: Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        Flexible(
                          child: Text(
                            '${ui.mesActual.resolve(lang)} $mes · ${mesInfo.nome.resolve(lang)}',
                            style: const TextStyle(
                              fontSize: 14,
                              fontWeight: FontWeight.w800,
                              color: AppTheme.textPrimary,
                            ),
                          ),
                        ),
                        const SizedBox(width: 4),
                        Icon(Icons.expand_more_rounded,
                            size: 20, color: context.acento),
                      ],
                    ),
                  ),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }

  /// Los diez meses del curso, en una hoja que sube desde abajo.
  void _abrirMeses(BuildContext context) {
    showModalBottomSheet<void>(
      context: context,
      showDragHandle: true,
      // Con letra grande los diez meses no caben: la hoja se desplaza.
      isScrollControlled: true,
      builder: (hoja) => SafeArea(
        child: SingleChildScrollView(
          child: Padding(
            key: const Key('estimulacion_meses_folla'),
            padding: const EdgeInsets.fromLTRB(16, 0, 16, 20),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  ui.mesesNav.resolve(lang).toUpperCase(),
                  style: const TextStyle(
                    fontSize: 12.5,
                    fontWeight: FontWeight.w800,
                    letterSpacing: 0.6,
                    color: AppTheme.textSecondary,
                  ),
                ),
                const SizedBox(height: 10),
                Wrap(
                  spacing: 6,
                  runSpacing: 6,
                  children: [
                    for (final m in ui.meses)
                      ChoiceChip(
                        key: ValueKey('estimulacion_mes_${m.mes}'),
                        label: Text('${m.mes} · ${m.curto.resolve(lang)}'),
                        selected: m.mes == mes,
                        selectedColor: hoja.acentoTint,
                        labelStyle: TextStyle(
                          fontSize: 14,
                          fontWeight:
                              m.mes == mes ? FontWeight.w800 : FontWeight.w600,
                          color:
                              m.mes == mes ? hoja.acento : AppTheme.textPrimary,
                        ),
                        side: BorderSide(
                          color: m.mes == mes ? hoja.acento : AppTheme.border,
                        ),
                        onSelected: (_) {
                          Navigator.of(hoja).pop();
                          onCambiarMes(m.mes);
                        },
                      ),
                  ],
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _TarxetaAsombroMes extends StatelessWidget {
  const _TarxetaAsombroMes({
    required this.ui,
    required this.lang,
    required this.enAula,
    required this.cursoId,
    required this.steam,
    required this.steamTitulo,
    required this.asombroTexto,
    required this.peza,
    required this.proxecto,
    required this.audioService,
  });

  final EstimulacionUi ui;
  final AppLanguage lang;
  final bool enAula;
  final String cursoId;
  final ExperimentoSteam? steam;
  final String? steamTitulo;
  final String asombroTexto;
  final PezaMensual? peza;
  final Proxecto02? proxecto;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final am = ui.asombroMes;
    final materialLinha =
        steam?.material.map((m) => m.resolve(lang)).join(', ') ?? '';
    final pensaPregunta = cursoId == 'curso_0_2'
        ? am.preguntaZeroDous.resolve(lang)
        : am.preguntaPensar.resolve(lang);

    return Container(
      key: const Key('estimulacion_steam_banner'),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: const Color(0xFFE0B46B), width: 1.5),
      ),
      child: Column(
        key: const Key('estimulacion_asombro_mes'),
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Wrap(
            spacing: 8,
            runSpacing: 6,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [
              Container(
                padding:
                    const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                decoration: BoxDecoration(
                  color: const Color(0xFFFFF4DC),
                  borderRadius: BorderRadius.circular(999),
                ),
                child: Text(
                  am.rotulo.resolve(lang).toUpperCase(),
                  style: const TextStyle(
                    fontSize: 12.5,
                    fontWeight: FontWeight.w800,
                    letterSpacing: 0.5,
                    color: Color(0xFF8A4F00),
                  ),
                ),
              ),
              if (steam != null)
                Container(
                  padding:
                      const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                  decoration: BoxDecoration(
                    color: context.acentoTint,
                    borderRadius: BorderRadius.circular(999),
                  ),
                  child: Text(
                    steam!.nomeFenomeno.resolve(lang),
                    style: TextStyle(
                      fontSize: 12.5,
                      fontWeight: FontWeight.w800,
                      color: context.acento,
                    ),
                  ),
                ),
            ],
          ),
          const SizedBox(height: 8),
          Text(
            ui.experimentoMes.resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w700,
              color: AppTheme.textSecondary,
            ),
          ),
          if (steamTitulo != null && steamTitulo!.isNotEmpty) ...[
            const SizedBox(height: 2),
            Text(
              steamTitulo!,
              style: const TextStyle(
                fontFamily: AppTheme.fontTitulos,
                fontSize: 20,
                fontWeight: FontWeight.w700,
                color: AppTheme.textPrimary,
                height: 1.2,
              ),
            ),
          ],
          if (asombroTexto.isNotEmpty) ...[
            const SizedBox(height: 12),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: const Color(0xFFFFF8EC),
                borderRadius: BorderRadius.circular(12),
                border: Border.all(color: const Color(0xFFE8C587)),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    asombroTexto,
                    style: const TextStyle(
                      fontSize: 15.5,
                      fontWeight: FontWeight.w700,
                      height: 1.4,
                      color: AppTheme.textPrimary,
                    ),
                  ),
                  const SizedBox(height: 8),
                  BotonEscuchar(
                    audioService: audioService,
                    texto: asombroTexto,
                    language: lang,
                    interfaz: lang,
                    style: VoiceStyle.tutor,
                    descripcion: asombroTexto,
                  ),
                ],
              ),
            ),
          ],
          if (materialLinha.isNotEmpty) ...[
            const SizedBox(height: 10),
            Text(
              '${am.material.resolve(lang)}: $materialLinha',
              style: const TextStyle(
                fontSize: 14,
                height: 1.4,
                color: AppTheme.textPrimary,
              ),
            ),
          ],
          if (steam != null) ...[
            const SizedBox(height: 8),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
              decoration: BoxDecoration(
                color: AppTheme.warningBg,
                borderRadius: BorderRadius.circular(10),
              ),
              child: Text(
                '${am.seguridade.resolve(lang)}: ${steam!.seguridade.resolve(lang)}',
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w600,
                  height: 1.35,
                  color: AppTheme.warning,
                ),
              ),
            ),
          ],
          const SizedBox(height: 10),
          Container(
            width: double.infinity,
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: context.acentoTint,
              borderRadius: BorderRadius.circular(12),
            ),
            child: Text(
              pensaPregunta,
              style: TextStyle(
                fontSize: 15,
                fontWeight: FontWeight.w700,
                height: 1.35,
                color: context.acento,
              ),
            ),
          ),
          // O-20261201-1: «Pensamos» va en su propia tarjeta, debajo de las
          // cuatro secciones, para que la cuadrícula se vea sin bajar tanto.
          if (peza?.pensamiento == null && proxecto != null) ...[
            const SizedBox(height: 12),
            Text(
              ui.zeroDousSenPreguntas.resolve(lang),
              style: const TextStyle(
                fontSize: 14,
                height: 1.4,
                color: AppTheme.textSecondary,
              ),
            ),
            if (enAula) ...[
              const SizedBox(height: 6),
              Text(
                ui.zeroDousAulaNota.resolve(lang),
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w600,
                  height: 1.35,
                  color: AppTheme.textPrimary,
                ),
              ),
            ],
          ],
        ],
      ),
    );
  }
}

class _BloquePensamosIntegrado extends StatelessWidget {
  const _BloquePensamosIntegrado({
    required this.ui,
    required this.pens,
    required this.lang,
    required this.enAula,
    required this.audioService,
  });

  final EstimulacionUi ui;
  final PensamientoSteam pens;
  final AppLanguage lang;
  final bool enAula;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final b = ui.pensamos;
    final idadeLabel = b.idadeModo[pens.edadModo];
    return Column(
      key: const Key('bloque_estimulacion_pensamos'),
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          ui.asombroMes.pensamosTitulo.resolve(lang),
          style: const TextStyle(
            fontFamily: AppTheme.fontTitulos,
            fontSize: 18,
            fontWeight: FontWeight.w700,
            color: AppTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 4),
        Text(
          (enAula ? b.subtituloAula : b.subtituloCasa).resolve(lang),
          style: const TextStyle(
            fontSize: 14,
            height: 1.4,
            color: AppTheme.textSecondary,
          ),
        ),
        if (idadeLabel != null) ...[
          const SizedBox(height: 10),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
            decoration: BoxDecoration(
              color: context.acentoTint,
              borderRadius: BorderRadius.circular(10),
            ),
            child: Text(
              idadeLabel.resolve(lang),
              style: TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.w700,
                color: context.acento,
              ),
            ),
          ),
        ],
        const SizedBox(height: 12),
        for (final m in pens.momentos) _momentoCard(context, b, m),
      ],
    );
  }

  Widget _momentoCard(
    BuildContext context,
    BloquePensamosUi b,
    MomentoPensamiento m,
  ) {
    final info = b.momentos[m.clave];
    final titulo =
        info != null ? '${info.orde}. ${info.nome.resolve(lang)}' : m.clave;
    return Container(
      key: ValueKey('estimulacion_momento_${m.clave}'),
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: const Color(0xFFFCFBF8),
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            titulo,
            style: TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 16.5,
              fontWeight: FontWeight.w700,
              color: context.acento,
            ),
          ),
          const SizedBox(height: 8),
          BotonEscuchar(
            audioService: audioService,
            texto: m.preguntaEn,
            language: AppLanguage.en,
            interfaz: lang,
            style: estiloIngles(m.preguntaEn, paraNeno: true),
            conVozLenta: true,
            comoChip: true,
            descripcion: m.preguntaEn,
            significado: m.significado,
          ),
          const SizedBox(height: 6),
          Text(
            '${b.significado.resolve(lang)}: ${m.significado.resolve(lang)}',
            style: const TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w600,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 6),
          Text(
            '${b.guia.resolve(lang)}: ${m.guia.resolve(lang)}',
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            '${b.observar.resolve(lang)}: ${m.observar.resolve(lang)}',
            style: const TextStyle(
              fontSize: 14,
              height: 1.35,
              color: AppTheme.textSecondary,
            ),
          ),
          if (m.modeloEn != null && m.modeloEn!.isNotEmpty) ...[
            const SizedBox(height: 10),
            Text(
              '${b.modeloAdulto.resolve(lang)}:',
              style: const TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.w800,
                color: AppTheme.textPrimary,
              ),
            ),
            const SizedBox(height: 4),
            BotonEscuchar(
              audioService: audioService,
              texto: m.modeloEn!,
              language: AppLanguage.en,
              interfaz: lang,
              style: estiloIngles(m.modeloEn!, paraNeno: true),
              conVozLenta: true,
              comoChip: true,
              descripcion: m.modeloEn!,
              significado: m.modeloSignificado,
            ),
            if (m.modeloSignificado != null) ...[
              const SizedBox(height: 2),
              Text(
                m.modeloSignificado!.resolve(lang),
                style: const TextStyle(
                  fontSize: 14,
                  color: AppTheme.textSecondary,
                ),
              ),
            ],
          ],
          if (enAula && info != null) ...[
            const SizedBox(height: 8),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(8),
              decoration: BoxDecoration(
                color: context.acentoTint,
                borderRadius: BorderRadius.circular(8),
              ),
              child: Text(
                info.aula.resolve(lang),
                style: TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w600,
                  color: context.acento,
                ),
              ),
            ),
          ],
        ],
      ),
    );
  }
}

class _CuadriculaSeccions extends StatelessWidget {
  const _CuadriculaSeccions({
    required this.ui,
    required this.lang,
    required this.seccionActiva,
    required this.onSeleccionar,
    required this.onMostrarTodas,
  });

  final EstimulacionUi ui;
  final AppLanguage lang;
  final String? seccionActiva;
  final ValueChanged<String> onSeleccionar;
  final VoidCallback onMostrarTodas;

  static Color _cor(String hex) =>
      Color(int.parse('FF${hex.replaceFirst('#', '')}', radix: 16));

  Widget _celda(BuildContext context, SeccionUi s) {
    final seleccionada = seccionActiva == s.clave;
    final tituloTexto = '${s.numero}. ${s.titulo.resolve(lang)}';
    final fondo = _cor(s.corFondo);
    final acento = _cor(s.corAcento);
    return Semantics(
      button: true,
      selected: seleccionada,
      label: '$tituloTexto. ${ui.etiquetasSeccion.tocaAbrir.resolve(lang)}',
      child: Material(
        color: fondo,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        elevation: seleccionada ? 3 : 0,
        shadowColor: acento.withAlpha(90),
        child: InkWell(
          key: ValueKey('estimulacion_seccion_card_${s.clave}'),
          borderRadius: BorderRadius.circular(AppTheme.radiusCard),
          onTap: () => onSeleccionar(s.clave),
          child: Container(
            constraints: const BoxConstraints(minHeight: 48),
            padding: const EdgeInsets.fromLTRB(14, 14, 14, 16),
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(AppTheme.radiusCard),
              border: Border.all(
                color: seleccionada ? acento : acento.withAlpha(70),
                width: seleccionada ? 2.5 : 1.5,
              ),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    ClipRRect(
                      borderRadius: BorderRadius.circular(14),
                      child: LaminaEscena(clave: s.icono, ancho: 58),
                    ),
                    const Spacer(),
                    Container(
                      constraints:
                          const BoxConstraints(minWidth: 30, minHeight: 30),
                      padding: const EdgeInsets.all(6),
                      alignment: Alignment.center,
                      decoration: BoxDecoration(
                        color: acento,
                        shape: BoxShape.circle,
                      ),
                      child: Text(
                        s.numero,
                        style: const TextStyle(
                          fontFamily: AppTheme.fontTitulos,
                          fontSize: 15,
                          fontWeight: FontWeight.w700,
                          height: 1.0,
                          color: Colors.white,
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 12),
                Text(
                  tituloTexto,
                  style: TextStyle(
                    fontFamily: AppTheme.fontTitulos,
                    fontSize: 16.5,
                    fontWeight: FontWeight.w700,
                    color: acento,
                    height: 1.2,
                  ),
                ),
                const SizedBox(height: 5),
                Text(
                  s.resumo.resolve(lang),
                  style: const TextStyle(
                    fontSize: 14,
                    height: 1.35,
                    color: AppTheme.textPrimary,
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
    final secs = ui.seccions;
    return Column(
      key: const Key('estimulacion_seccions_grid'),
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          ui.seccionsTitulo.resolve(lang),
          style: const TextStyle(
            fontFamily: AppTheme.fontTitulos,
            fontSize: 19,
            fontWeight: FontWeight.w700,
            color: AppTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 4),
        Text(
          ui.seccionsSubtitulo.resolve(lang),
          style: const TextStyle(
            fontSize: 14,
            height: 1.4,
            color: AppTheme.textSecondary,
          ),
        ),
        if (seccionActiva != null) ...[
          const SizedBox(height: 10),
          OutlinedButton.icon(
            key: const Key('estimulacion_todas_seccions'),
            onPressed: onMostrarTodas,
            icon: const Icon(Icons.grid_view_rounded, size: 18),
            label: Text(ui.etiquetasSeccion.volverSeccions.resolve(lang)),
          ),
        ],
        const SizedBox(height: 12),
        if (secs.length >= 4) ...[
          IntrinsicHeight(
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Expanded(child: _celda(context, secs[0])),
                const SizedBox(width: 10),
                Expanded(child: _celda(context, secs[1])),
              ],
            ),
          ),
          const SizedBox(height: 10),
          IntrinsicHeight(
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Expanded(child: _celda(context, secs[2])),
                const SizedBox(width: 10),
                Expanded(child: _celda(context, secs[3])),
              ],
            ),
          ),
        ],
      ],
    );
  }
}

class _TarxetaSeccionCompleta extends StatelessWidget {
  const _TarxetaSeccionCompleta({
    super.key,
    required this.ui,
    required this.seccion,
    required this.bloqueAsombro,
    required this.steam,
    required this.peza,
    required this.proxecto,
    required this.pezaXogo,
    required this.arPlan,
    required this.arEscena,
    required this.arFacial,
    required this.arDisponible,
    required this.arBridge,
    required this.lang,
    required this.enAula,
    required this.cursoId,
    required this.mes,
    required this.audioService,
    required this.onLanguageChanged,
  });

  final EstimulacionUi ui;
  final SeccionUi seccion;
  final BloqueSeccionAsombro? bloqueAsombro;
  final ExperimentoSteam? steam;
  final PezaMensual? peza;
  final Proxecto02? proxecto;
  final PezaXogoSimbolico? pezaXogo;
  final ArEstimulacionPlan? arPlan;
  final ArEscenaMensual? arEscena;
  final ArActividadFacial? arFacial;
  final bool arDisponible;
  final ArBridge arBridge;
  final AppLanguage lang;
  final bool enAula;
  final String cursoId;
  final int mes;
  final OfflineAudioService? audioService;
  final ValueChanged<AppLanguage> onLanguageChanged;

  @override
  Widget build(BuildContext context) {
    final et = ui.etiquetasSeccion;
    final expNombre = bloqueAsombro?.steamTitulo.resolve(lang) ??
        steam?.titulo.resolve(lang) ??
        '';
    final parteSteam = bloqueAsombro?.parteSteam.resolve(lang) ?? '';
    final asombro = bloqueAsombro?.asombro.resolve(lang) ??
        steam?.asombro?.resolve(lang) ??
        '';
    final esperaAdulto = bloqueAsombro?.esperaAdulto.resolve(lang) ??
        seccion.esperaAdulto.resolve(lang);
    final accion = bloqueAsombro?.accion.resolve(lang) ?? '';

    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: context.acento.withAlpha(80), width: 1.5),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              ClipRRect(
                borderRadius: BorderRadius.circular(12),
                child: LaminaEscena(clave: seccion.icono, ancho: 44),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: Text(
                  '${seccion.numero}. ${seccion.titulo.resolve(lang)}',
                  style: const TextStyle(
                    fontFamily: AppTheme.fontTitulos,
                    fontSize: 19,
                    fontWeight: FontWeight.w700,
                    color: AppTheme.textPrimary,
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 6),
          Text(
            (enAula ? seccion.subtituloAula : seccion.subtituloCasa)
                .resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 10),
          // 1. Instrucción corta de silencio do adulto antes de falar.
          Container(
            width: double.infinity,
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: const Color(0xFFFFF8EC),
              borderRadius: BorderRadius.circular(12),
              border: Border.all(color: const Color(0xFFE8C587)),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  et.esperaTitulo.resolve(lang).toUpperCase(),
                  style: const TextStyle(
                    fontSize: 12.5,
                    fontWeight: FontWeight.w800,
                    letterSpacing: 0.5,
                    color: Color(0xFF8A4F00),
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  esperaAdulto,
                  style: const TextStyle(
                    fontSize: 14,
                    fontWeight: FontWeight.w600,
                    height: 1.4,
                    color: AppTheme.textPrimary,
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 10),
          // 2. Vínculo co experimento STEAM do mes, parte que traballa e asombro.
          if (expNombre.isNotEmpty || parteSteam.isNotEmpty)
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: context.acentoTint,
                borderRadius: BorderRadius.circular(12),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  if (expNombre.isNotEmpty)
                    Text(
                      '${et.experimento.resolve(lang)}: $expNombre',
                      style: TextStyle(
                        fontSize: 14,
                        fontWeight: FontWeight.w800,
                        color: context.acento,
                      ),
                    ),
                  if (parteSteam.isNotEmpty) ...[
                    const SizedBox(height: 4),
                    Text(
                      '${et.parteSteam.resolve(lang)}: $parteSteam',
                      style: const TextStyle(
                        fontSize: 14,
                        fontWeight: FontWeight.w600,
                        height: 1.35,
                        color: AppTheme.textPrimary,
                      ),
                    ),
                  ],
                  if (asombro.isNotEmpty) ...[
                    const SizedBox(height: 4),
                    Text(
                      '${et.asombroClave.resolve(lang)}: $asombro',
                      style: const TextStyle(
                        fontSize: 14,
                        height: 1.35,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                  ],
                ],
              ),
            ),
          if (accion.isNotEmpty) ...[
            const SizedBox(height: 10),
            Text(
              '${et.queFacer.resolve(lang)}: $accion',
              style: const TextStyle(
                fontSize: 14.5,
                height: 1.4,
                color: AppTheme.textPrimary,
              ),
            ),
          ],
          const SizedBox(height: 14),
          ..._contidoSeccion(context),
        ],
      ),
    );
  }

  List<Widget> _contidoSeccion(BuildContext context) {
    switch (seccion.clave) {
      case 'imitacion':
        return _contidoImitacion(context);
      case 'expresiva':
        return _contidoExpresiva(context);
      case 'receptiva':
        return _contidoReceptiva(context);
      case 'simbolico':
        return _contidoSimbolico(context);
      default:
        return const [];
    }
  }

  List<Widget> _contidoImitacion(BuildContext context) {
    final et = ui.etiquetasSeccion;
    return [
      if (proxecto != null) ...[
        if (proxecto!.miraENota case final mira?) ...[
          _Subtarxeta(
            titulo:
                '${et.miraNotaTitulo.resolve(lang)} · ${mira.titulo.resolve(lang)}',
            fillo: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                BotonEscuchar(
                  audioService: audioService,
                  texto: mira.fraseEn,
                  language: AppLanguage.en,
                  interfaz: lang,
                  style: estiloIngles(mira.fraseEn, paraNeno: true),
                  conVozLenta: true,
                  comoChip: true,
                  descripcion: mira.fraseEn,
                  significado: mira.significado,
                ),
                const SizedBox(height: 6),
                Text(
                  '${ui.pensamos.significado.resolve(lang)}: ${mira.significado.resolve(lang)}',
                  style: const TextStyle(
                    fontSize: 14,
                    fontWeight: FontWeight.w600,
                    color: AppTheme.textPrimary,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  '${ui.pensamos.guia.resolve(lang)}: ${mira.guia.resolve(lang)}',
                  style: const TextStyle(
                    fontSize: 14,
                    height: 1.4,
                    color: AppTheme.textSecondary,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  '${ui.pensamos.observar.resolve(lang)}: ${mira.observar.resolve(lang)}',
                  style: const TextStyle(
                    fontSize: 14,
                    height: 1.35,
                    color: AppTheme.textSecondary,
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 12),
        ],
        _Subtarxeta(
          titulo: et.xestosTitulo.resolve(lang),
          fillo: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              for (final pal in proxecto!.palabras.take(3))
                Padding(
                  padding: const EdgeInsets.only(bottom: 8),
                  child: Text(
                    '${pal.en} (${pal.significado.resolve(lang)}): ${pal.xesto.resolve(lang)}',
                    style: const TextStyle(
                      fontSize: 14,
                      height: 1.35,
                      color: AppTheme.textPrimary,
                    ),
                  ),
                ),
            ],
          ),
        ),
        const SizedBox(height: 12),
      ],
      if (peza != null) ...[
        _BloqueModelo(
          ui: ui,
          peza: peza!,
          lang: lang,
          enAula: enAula,
          audioService: audioService,
        ),
        const SizedBox(height: 12),
        _Subtarxeta(
          titulo: et.xestosTitulo.resolve(lang),
          fillo: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              for (final f in peza!.fases)
                Padding(
                  padding: const EdgeInsets.only(bottom: 8),
                  child: Text(
                    '${f.en}: ${f.accion.resolve(lang)}',
                    style: const TextStyle(
                      fontSize: 14,
                      height: 1.35,
                      color: AppTheme.textPrimary,
                    ),
                  ),
                ),
            ],
          ),
        ),
        const SizedBox(height: 12),
      ],
      if (arPlan != null && arEscena != null)
        _BloqueRa(
          ui: ui,
          escena: arEscena!,
          facial: arFacial,
          arDisponible: arDisponible,
          arBridge: arBridge,
          lang: lang,
          enAula: enAula,
          cursoId: cursoId,
          mes: mes,
          audioService: audioService,
          onLanguageChanged: onLanguageChanged,
          arPlan: arPlan!,
        ),
    ];
  }

  List<Widget> _contidoExpresiva(BuildContext context) {
    final et = ui.etiquetasSeccion;
    return [
      if (peza != null)
        _BloqueProgresion(
          ui: ui,
          peza: peza!,
          lang: lang,
          enAula: enAula,
          audioService: audioService,
        ),
      if (proxecto != null) ...[
        Text(
          ui.zeroDousPalabras.resolve(lang),
          style: const TextStyle(
            fontSize: 15,
            fontWeight: FontWeight.w800,
            color: AppTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 8),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: [
            for (final pal in proxecto!.palabras.take(6))
              Container(
                width: 146,
                padding: const EdgeInsets.all(8),
                decoration: BoxDecoration(
                  color: AppTheme.pageBg,
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(color: AppTheme.border),
                ),
                child: Column(
                  children: [
                    if (pal.lamina case final c?)
                      LaminaPalabra(
                        clave: c,
                        significado: pal.significado.resolve(lang),
                        lang: lang,
                        ancho: 68,
                      ),
                    const SizedBox(height: 4),
                    BotonEscuchar(
                      audioService: audioService,
                      texto: pal.en,
                      language: AppLanguage.en,
                      interfaz: lang,
                      style: estiloIngles(pal.en, paraNeno: true),
                      conVozLenta: true,
                      comoChip: true,
                      descripcion: pal.en,
                      significado: pal.significado,
                    ),
                  ],
                ),
              ),
          ],
        ),
        const SizedBox(height: 12),
        _Subtarxeta(
          titulo: et.cancionTitulo.resolve(lang),
          fillo: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              BotonEscuchar(
                audioService: audioService,
                texto: proxecto!.rimaEn,
                language: AppLanguage.en,
                interfaz: lang,
                style: estiloIngles(proxecto!.rimaEn, paraNeno: true),
                conVozLenta: true,
                comoChip: true,
                descripcion: proxecto!.rimaEn,
                significado: proxecto!.rima,
              ),
              const SizedBox(height: 6),
              Text(
                proxecto!.rima.resolve(lang),
                style: const TextStyle(
                  fontSize: 14,
                  height: 1.4,
                  color: AppTheme.textSecondary,
                ),
              ),
            ],
          ),
        ),
      ],
    ];
  }

  List<Widget> _contidoReceptiva(BuildContext context) {
    final et = ui.etiquetasSeccion;
    return [
      if (peza != null) ...[
        _BloqueEscoita(
          ui: ui,
          peza: peza!,
          lang: lang,
          enAula: enAula,
          audioService: audioService,
        ),
        const SizedBox(height: 12),
      ],
      if (proxecto != null) ...[
        _Subtarxeta(
          titulo: et.cancionTitulo.resolve(lang),
          fillo: Text(
            proxecto!.cancion.resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textPrimary,
            ),
          ),
        ),
        const SizedBox(height: 12),
      ],
      if (steam != null && steam!.ordes.isNotEmpty)
        _Subtarxeta(
          key: const Key('bloque_estimulacion_ordes_tpr'),
          titulo: et.ordesTitulo.resolve(lang),
          fillo: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              for (final o in steam!.ordes)
                Padding(
                  padding: const EdgeInsets.only(bottom: 10),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      BotonEscuchar(
                        audioService: audioService,
                        texto: o.en,
                        language: AppLanguage.en,
                        interfaz: lang,
                        style: estiloIngles(o.en, paraNeno: true),
                        conVozLenta: true,
                        comoChip: true,
                        descripcion: o.en,
                        significado: o.significado,
                      ),
                      const SizedBox(height: 4),
                      Text(
                        o.significado.resolve(lang),
                        style: const TextStyle(
                          fontSize: 14,
                          color: AppTheme.textSecondary,
                        ),
                      ),
                    ],
                  ),
                ),
            ],
          ),
        ),
    ];
  }

  List<Widget> _contidoSimbolico(BuildContext context) {
    final p = pezaXogo;
    if (p == null) return const [];
    return [
      _BloqueXogoSimbolico(
        ui: ui,
        peza: p,
        lang: lang,
        audioService: audioService,
      ),
    ];
  }
}

class _Subtarxeta extends StatelessWidget {
  const _Subtarxeta({
    super.key,
    required this.titulo,
    required this.fillo,
  });

  final String titulo;
  final Widget fillo;

  @override
  Widget build(BuildContext context) {
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: const Color(0xFFFCFBF8),
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            titulo,
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 16.5,
              fontWeight: FontWeight.w700,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 10),
          fillo,
        ],
      ),
    );
  }
}

class _BloqueEscoita extends StatelessWidget {
  const _BloqueEscoita({
    required this.ui,
    required this.peza,
    required this.lang,
    required this.enAula,
    required this.audioService,
  });

  final EstimulacionUi ui;
  final PezaMensual peza;
  final AppLanguage lang;
  final bool enAula;
  final OfflineAudioService? audioService;

  Widget _baixoDoPar(PalabraEscoita p) => Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          BotonEscuchar(
            audioService: audioService,
            texto: p.en,
            language: AppLanguage.en,
            interfaz: lang,
            style: estiloIngles(p.en, paraNeno: true),
            conVozLenta: true,
            comoChip: true,
            descripcion: p.en,
            significado: p.significado,
          ),
          const SizedBox(height: 4),
          Text(
            p.significado.resolve(lang),
            textAlign: TextAlign.center,
            style: const TextStyle(
              fontSize: 14,
              color: AppTheme.textSecondary,
            ),
          ),
        ],
      );

  @override
  Widget build(BuildContext context) {
    final b = ui.escoita;
    final dous = {peza.a.en: peza.a, peza.b.en: peza.b};
    return _Subtarxeta(
      key: const Key('bloque_estimulacion_escoita'),
      titulo: b.titulo.resolve(lang),
      fillo: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            (enAula ? b.subtituloAula : b.subtituloCasa).resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 12),
          // O-20261224-1: se pide elegir la lámina: las dos se tocan.
          TocaECelebra(
            preguntaId: 'estimulacion_par/${peza.curso}/${peza.mes}',
            opciones: [
              for (final w in dous.values)
                OpcionToca(
                  id: w.en,
                  en: w.en,
                  significado: w.significado,
                  lamina: w.lamina,
                ),
            ],
            language: lang,
            audioService: audioService,
            onAcerto: (_) {},
            prefixoClave: 'estimulacion_par',
            debaixo: (o) => _baixoDoPar(dous[o.id]!),
          ),
          const SizedBox(height: 12),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
            decoration: BoxDecoration(
              color: context.acentoTint,
              borderRadius: BorderRadius.circular(10),
            ),
            child: Text(
              '${b.fonemaRotulo.resolve(lang)}: ${peza.fonema}',
              style: TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.w700,
                color: context.acento,
              ),
            ),
          ),
          const SizedBox(height: 8),
          Text(
            peza.nota.resolve(lang),
            style: const TextStyle(
              fontSize: 14.5,
              height: 1.4,
              color: AppTheme.textPrimary,
            ),
          ),
        ],
      ),
    );
  }
}

class _BloqueProgresion extends StatelessWidget {
  const _BloqueProgresion({
    required this.ui,
    required this.peza,
    required this.lang,
    required this.enAula,
    required this.audioService,
  });

  final EstimulacionUi ui;
  final PezaMensual peza;
  final AppLanguage lang;
  final bool enAula;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final b = ui.progresion;
    return _Subtarxeta(
      key: const Key('bloque_estimulacion_progresion'),
      titulo: b.titulo.resolve(lang),
      fillo: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            (enAula ? b.subtituloAula : b.subtituloCasa).resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 10),
          Text(
            peza.tema.resolve(lang),
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 16.5,
              fontWeight: FontWeight.w700,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 12),
          for (final f in peza.fases)
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  if (f.lamina case final c?) ...[
                    LaminaPalabra(
                      clave: c,
                      significado: f.significado.resolve(lang),
                      lang: lang,
                      ancho: 72,
                    ),
                    const SizedBox(width: 12),
                  ],
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          b.fases[f.tipo]?.resolve(lang) ?? f.tipo,
                          style: TextStyle(
                            fontSize: 12.5,
                            fontWeight: FontWeight.w900,
                            letterSpacing: 0.6,
                            color: context.acento,
                          ),
                        ),
                        const SizedBox(height: 4),
                        Wrap(
                          spacing: 8,
                          runSpacing: 6,
                          crossAxisAlignment: WrapCrossAlignment.center,
                          children: [
                            BotonEscuchar(
                              audioService: audioService,
                              texto: f.en,
                              language: AppLanguage.en,
                              interfaz: lang,
                              style: estiloIngles(f.en, paraNeno: true),
                              conVozLenta: true,
                              comoChip: true,
                              descripcion: f.en,
                              significado: f.significado,
                            ),
                            if (f.frase.isNotEmpty)
                              BotonEscuchar(
                                audioService: audioService,
                                texto: f.frase,
                                language: AppLanguage.en,
                                interfaz: lang,
                                style: estiloIngles(f.frase, paraNeno: true),
                                conVozLenta: true,
                                comoChip: true,
                                descripcion: f.frase,
                                significado: f.accion,
                              ),
                          ],
                        ),
                        const SizedBox(height: 4),
                        Text(
                          f.accion.resolve(lang),
                          style: const TextStyle(
                            fontSize: 14,
                            height: 1.35,
                            color: AppTheme.textPrimary,
                          ),
                        ),
                      ],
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

class _BloqueModelo extends StatelessWidget {
  const _BloqueModelo({
    required this.ui,
    required this.peza,
    required this.lang,
    required this.enAula,
    required this.audioService,
  });

  final EstimulacionUi ui;
  final PezaMensual peza;
  final AppLanguage lang;
  final bool enAula;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final b = ui.modelo;
    return _Subtarxeta(
      key: const Key('bloque_estimulacion_modelo'),
      titulo: b.titulo.resolve(lang),
      fillo: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            (enAula ? b.subtituloAula : b.subtituloCasa).resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 10),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(10),
              border: Border.all(color: AppTheme.border),
            ),
            child: Text(
              '${b.seDi.resolve(lang)} «${peza.neno}»',
              style: const TextStyle(
                fontSize: 15,
                fontWeight: FontWeight.w700,
                color: AppTheme.textPrimary,
              ),
            ),
          ),
          const SizedBox(height: 10),
          for (var i = 0; i < peza.adulto.length; i++)
            Padding(
              padding: const EdgeInsets.only(bottom: 8),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  BotonEscuchar(
                    audioService: audioService,
                    texto: peza.adulto[i],
                    language: AppLanguage.en,
                    interfaz: lang,
                    style: estiloIngles(peza.adulto[i], paraNeno: true),
                    conVozLenta: true,
                    comoChip: true,
                    descripcion: peza.adulto[i],
                    significado: i < peza.adultoSignificado.length
                        ? peza.adultoSignificado[i]
                        : null,
                  ),
                  if (i < peza.adultoSignificado.length) ...[
                    const SizedBox(height: 2),
                    Text(
                      peza.adultoSignificado[i].resolve(lang),
                      style: const TextStyle(
                        fontSize: 14,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                  ],
                ],
              ),
            ),
          const SizedBox(height: 4),
          Text(
            peza.notaModelo.resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textPrimary,
            ),
          ),
        ],
      ),
    );
  }
}

class _BloqueRa extends StatelessWidget {
  const _BloqueRa({
    required this.ui,
    required this.escena,
    required this.facial,
    required this.arDisponible,
    required this.arBridge,
    required this.lang,
    required this.enAula,
    required this.cursoId,
    required this.mes,
    required this.audioService,
    required this.onLanguageChanged,
    required this.arPlan,
  });

  final EstimulacionUi ui;
  final ArEscenaMensual escena;
  final ArActividadFacial? facial;
  final bool arDisponible;
  final ArBridge arBridge;
  final AppLanguage lang;
  final bool enAula;
  final String cursoId;
  final int mes;
  final OfflineAudioService? audioService;
  final ValueChanged<AppLanguage> onLanguageChanged;
  final ArEstimulacionPlan arPlan;

  @override
  Widget build(BuildContext context) {
    return _Subtarxeta(
      key: const Key('bloque_estimulacion_ra'),
      titulo:
          '${ui.ra.titulo.resolve(lang)} · ${ui.etiquetasSeccion.espejoTitulo.resolve(lang)}',
      fillo: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            (enAula ? ui.ra.subtituloAula : ui.ra.subtituloCasa).resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 8),
          Text(
            escena.titulo.resolve(lang),
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 16.5,
              fontWeight: FontWeight.w700,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 6),
          Text(
            escena.guiaAdulto.resolve(lang),
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textSecondary,
            ),
          ),
          if (facial != null) ...[
            const SizedBox(height: 8),
            Text(
              '${facial!.titulo.resolve(lang)}: ${facial!.guia.resolve(lang)}',
              style: const TextStyle(
                fontSize: 14,
                height: 1.35,
                color: AppTheme.textPrimary,
              ),
            ),
          ],
          const SizedBox(height: 10),
          BotonEscuchar(
            audioService: audioService,
            texto: escena.fraseCenaEn,
            language: AppLanguage.en,
            interfaz: lang,
            style: estiloIngles(escena.fraseCenaEn, paraNeno: true),
            conVozLenta: true,
            comoChip: true,
            descripcion: escena.fraseCenaEn,
            significado: escena.fraseCenaSig,
          ),
          const SizedBox(height: 12),
          if (arDisponible)
            FilledButton.icon(
              key: const Key('estimulacion_abrir_ra'),
              onPressed: () => Navigator.of(context).push(
                RutaLua(
                  de: context,
                  builder: (_) => ArActividadScreen(
                    language: lang,
                    onLanguageChanged: onLanguageChanged,
                    audioService: audioService,
                    initialCursoId: cursoId,
                    initialMes: mes,
                    enAula: enAula,
                    arBridge: arBridge,
                    plan: arPlan,
                    ui: ui,
                  ),
                ),
              ),
              icon: const Icon(Icons.view_in_ar_rounded),
              label: Text(ui.ra.abrirMesa.resolve(lang)),
            )
          else
            Container(
              key: const Key('estimulacion_ra_sen_camara'),
              width: double.infinity,
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: AppTheme.pageBg,
                borderRadius: BorderRadius.circular(12),
                border: Border.all(color: AppTheme.border),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    ui.ra.modoSenCamara.resolve(lang),
                    style: const TextStyle(
                      fontFamily: AppTheme.fontTitulos,
                      fontSize: 15,
                      fontWeight: FontWeight.w700,
                      color: AppTheme.textPrimary,
                    ),
                  ),
                  if (escena.laminasSuporte.isNotEmpty) ...[
                    const SizedBox(height: 10),
                    Wrap(
                      spacing: 10,
                      runSpacing: 10,
                      children: [
                        for (var i = 0; i < escena.laminasSuporte.length; i++)
                          Container(
                            padding: const EdgeInsets.all(8),
                            decoration: BoxDecoration(
                              color: Colors.white,
                              borderRadius: BorderRadius.circular(10),
                              border: Border.all(color: AppTheme.border),
                            ),
                            child: Column(
                              mainAxisSize: MainAxisSize.min,
                              children: [
                                LaminaEscena(
                                  clave: escena.laminasSuporte[i],
                                  ancho: 64,
                                ),
                                if (i < escena.palabrasEn.length) ...[
                                  const SizedBox(height: 6),
                                  BotonEscuchar(
                                    audioService: audioService,
                                    texto: escena.palabrasEn[i],
                                    language: AppLanguage.en,
                                    interfaz: lang,
                                    style: estiloIngles(
                                      escena.palabrasEn[i],
                                      paraNeno: true,
                                    ),
                                    comoChip: true,
                                  ),
                                ],
                              ],
                            ),
                          ),
                      ],
                    ),
                  ],
                  if (escena.eventos.isNotEmpty) ...[
                    const SizedBox(height: 10),
                    for (final ev in escena.eventos)
                      Padding(
                        padding: const EdgeInsets.only(bottom: 8),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              '${ev.label.resolve(lang)}: ${ev.prompt.resolve(lang)}',
                              style: const TextStyle(
                                fontSize: 13.5,
                                height: 1.35,
                                color: AppTheme.textPrimary,
                              ),
                            ),
                            const SizedBox(height: 4),
                            BotonEscuchar(
                              audioService: audioService,
                              texto: ev.englishPhrase,
                              language: AppLanguage.en,
                              interfaz: lang,
                              style: estiloIngles(
                                ev.englishPhrase,
                                paraNeno: true,
                              ),
                              conVozLenta: true,
                              comoChip: true,
                              descripcion: ev.englishPhrase,
                            ),
                          ],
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
}

class _BloqueXogoSimbolico extends StatelessWidget {
  const _BloqueXogoSimbolico({
    required this.ui,
    required this.peza,
    required this.lang,
    required this.audioService,
  });

  final EstimulacionUi ui;
  final PezaXogoSimbolico peza;
  final AppLanguage lang;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final et = ui.etiquetasSeccion;
    final frase = peza.fraseModelo.resolve(lang);
    return _Subtarxeta(
      key: const Key('bloque_estimulacion_simbolico'),
      titulo:
          '${et.graduacion.resolve(lang)}: ${peza.graduacion.resolve(lang)}',
      fillo: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            '${et.adultoFai.resolve(lang)}: ${peza.queFaiAdulto.resolve(lang)}',
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 8),
          Text(
            '${et.nenoFai.resolve(lang)}: ${peza.queFaiNeno.resolve(lang)}',
            style: const TextStyle(
              fontSize: 14,
              height: 1.4,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 10),
          Container(
            width: double.infinity,
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(12),
              border: Border.all(color: context.acento.withAlpha(70)),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  et.fraseModelo.resolve(lang).toUpperCase(),
                  style: TextStyle(
                    fontSize: 12.5,
                    fontWeight: FontWeight.w800,
                    letterSpacing: 0.5,
                    color: context.acento,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  frase,
                  style: const TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.w700,
                    height: 1.35,
                    color: AppTheme.textPrimary,
                  ),
                ),
                const SizedBox(height: 8),
                BotonEscuchar(
                  audioService: audioService,
                  texto: frase,
                  language: lang,
                  interfaz: lang,
                  style: VoiceStyle.tutor,
                  descripcion: frase,
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
