import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/curriculum/planificador_franxas.dart';
import '../../../core/curriculum/tpr_importance_repetition_engine.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/localization/significados.dart';
import '../../../core/storage/ability_rating_store.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../core/widgets/celebracion_xuntos.dart';
import '../../../data/models/actividad_model.dart';
import '../../criancas/criancas_store.dart';
import '../../aprender/materias.dart';
import '../../aprender/views/xogar_actividade.dart';
import '../../aprender/widgets/tarxeta_actividade.dart';
import '../widgets/actividade_card.dart' show caixaActividade;
import '../widgets/visual_ability_rating_scale.dart';

/// Cómo se llama cada momento del día.
LocalizedString nomeDaFranxa(Franxa f) => switch (f) {
      Franxa.manana =>
        const LocalizedString(gl: 'Pola mañá', es: 'Por la mañana'),
      Franxa.comida =>
        const LocalizedString(gl: 'Na comida', es: 'En la comida'),
      Franxa.tarde =>
        const LocalizedString(gl: 'Pola tarde', es: 'Por la tarde'),
      Franxa.banoNoche =>
        const LocalizedString(gl: 'Baño e noite', es: 'Baño y noche'),
      Franxa.libre => const LocalizedString(
          gl: 'A sesión enteira · 5 min', es: 'La sesión entera · 5 min'),
    };

/// Qué hacer con la palabra según el canal que le toca. Nunca se le pide al
/// niño que repita ni que traduzca.
LocalizedString consignaDoCanal(
    Canal? canal, String en, LocalizedString xesto) {
  switch (canal) {
    case Canal.escuchaCuento:
      return LocalizedString(
        gl: 'Conta algo moi curto que lle pasa a Lúa e mete «$en» dentro. Só ten que escoitar.',
        es: 'Cuenta algo muy corto que le pasa a Lúa y mete «$en» dentro. Solo tiene que escuchar.',
      );
    case Canal.accionTpr:
      final gl = xesto.gl.trim();
      final es = xesto.es.trim();
      return LocalizedString(
        gl: gl.isEmpty
            ? 'Di «$en» mentres o facedes xuntos co corpo.'
            : 'Di «$en» e facede xuntos o xesto: $gl.',
        es: es.isEmpty
            ? 'Di «$en» mientras lo hacéis juntos con el cuerpo.'
            : 'Di «$en» y haced juntos el gesto: $es.',
      );
    case Canal.observacionEntorno:
      return LocalizedString(
        gl: 'Buscádeo arredor vosa. Cando apareza, nómbrao: «$en».',
        es: 'Buscadlo a vuestro alrededor. Cuando aparezca, nómbralo: «$en».',
      );
    case Canal.miniReto:
      return LocalizedString(
        gl: 'Pregunta por «$en» e agarda cinco segundos: que o sinale ou o faga.',
        es: 'Pregunta por «$en» y espera cinco segundos: que lo señale o lo haga.',
      );
    case null:
      return const LocalizedString(
        gl: 'Hoxe xa pasou por todos os camiños: agora só xogade.',
        es: 'Hoy ya ha pasado por todos los caminos: ahora solo jugad.',
      );
  }
}

/// O-20261226-2: una franja corta del día. La actividad de la semana que toca
/// en este momento (si la hay), las palabras de la franja y la valoración.
class FranxaScreen extends StatefulWidget {
  final Franxa franxa;
  final AppLanguage language;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final OfflineAudioService? audioService;
  final AbilityRatingStore? abilityStore;
  final CriancasStore? criancasStore;
  final String? crianzaId;

  /// El plan del día, el mismo para todas las franjas.
  final HomeDailySessionPlan? plan;
  final List<ActividadDaFranxa> actividades;
  final DateTime? agora;

  /// La cápsula de cinco minutos que vive en esta franja (rutina o cuento).
  final ({Key chave, LocalizedString nome, VoidCallback abrir})? capsula;

  const FranxaScreen({
    super.key,
    required this.franxa,
    required this.language,
    this.onLanguageChanged,
    this.audioService,
    this.abilityStore,
    this.criancasStore,
    this.crianzaId,
    this.plan,
    this.actividades = const [],
    this.agora,
    this.capsula,
  });

  @override
  State<FranxaScreen> createState() => _FranxaScreenState();
}

class _FranxaScreenState extends State<FranxaScreen> {
  late AppLanguage _language = widget.language;
  late final DateTime _agora = widget.agora ?? DateTime.now();

  /// Se eligen al abrir y no cambian mientras se está en la pantalla.
  late final List<RetoDeFranxa> _retos = _elixir();
  final _final = GlobalKey();
  int? _repeticion;

  List<RetoDeFranxa> _elixir() {
    final plan = widget.plan;
    if (plan == null) return const [];
    final id = widget.crianzaId;
    return PlanificadorFranxas.retos(
      plan: plan,
      profile: (id == null ? null : widget.criancasStore?.repeticionDe(id)) ??
          const ChildRepetitionProfile(),
      dia: PlanificadorFranxas.dia(_agora),
    );
  }

  void _gardar(int comprension, int repeticion) {
    final store = widget.criancasStore;
    final id = widget.crianzaId;
    final plan = widget.plan;
    if (store != null && id != null && plan != null) {
      store.rexistrarFranxaCurta(
        id,
        plan,
        franxa: widget.franxa,
        retos: _retos,
        needsHelp: comprension <= 2,
        // «Lo entiende solo», o lo señaló cuando se le preguntó por ello.
        acertos: {
          for (final r in _retos)
            if (comprension >= 4 ||
                (comprension == 3 && r.canal == Canal.miniReto))
              r.palabra.id: true,
        },
        agora: _agora,
      );
    }
    setState(() => _repeticion = repeticion);
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final c = _final.currentContext;
      if (c != null) Scrollable.ensureVisible(c);
    });
  }

  LocalizedString _materia(Actividad a) =>
      materias.firstWhere((m) => m.area == a.area).nome;

  String _descuberta(AppLanguage lang) {
    final feito = widget.actividades.isNotEmpty
        ? widget.actividades.first.actividad.titulo.resolve(lang)
        : [for (final r in _retos) r.palabra.en].join(', ');
    final gl = lang == AppLanguage.gl;
    if (feito.isEmpty) {
      return gl ? 'Un momento máis xuntos' : 'Un momento más juntos';
    }
    return gl ? 'Hoxe descubristes: $feito' : 'Hoy habéis descubierto: $feito';
  }

  @override
  Widget build(BuildContext context) {
    final lang = _language;
    final gl = lang == AppLanguage.gl;
    final acento = context.acento;
    final capsula = widget.capsula;
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: nomeDaFranxa(widget.franxa).resolve(lang),
        language: lang,
        onLanguageChanged: (l) {
          setState(() => _language = l);
          widget.onLanguageChanged?.call(l);
        },
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          key: const Key('franxa_list'),
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 28),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              for (final a in widget.actividades) ...[
                // O-20261227-1: se juega como un día de la rueda; lo escrito
                // para la persona adulta queda dentro, a un toque.
                TarxetaActividade(
                  actividade: a.actividad,
                  language: lang,
                  rotulo: a.variacion
                      ? (gl ? 'Volvemos xogar' : 'Volvemos a jugar')
                      : _materia(a.actividad).resolve(lang),
                  grande: true,
                  onTap: () => abrirActividade(
                    context,
                    titulo: _materia(a.actividad),
                    actividade: a.actividad,
                    variacion: a.variacion,
                    language: lang,
                    audioService: widget.audioService,
                  ),
                ),
                const SizedBox(height: 12),
              ],
              for (final r in _retos) ...[
                _PalabraCard(
                  reto: r,
                  language: lang,
                  audioService: widget.audioService,
                ),
                const SizedBox(height: 12),
              ],
              if (capsula != null) ...[
                OutlinedButton.icon(
                  key: capsula.chave,
                  onPressed: capsula.abrir,
                  style: OutlinedButton.styleFrom(
                    foregroundColor: acento,
                    side: BorderSide(color: acento),
                    minimumSize: const Size(double.infinity, AppTheme.touchMin),
                  ),
                  icon: const Icon(Icons.timer_rounded),
                  label: Text(
                    capsula.nome.resolve(lang),
                    textAlign: TextAlign.center,
                    style: const TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.w800,
                    ),
                  ),
                ),
                const SizedBox(height: 12),
              ],
              VisualAbilityRatingScale(
                language: lang,
                capsuleId: 'franxa_${widget.franxa.code}',
                words: [for (final r in _retos) r.palabra.id],
                store: widget.abilityStore,
                now: _agora,
                onSubmitted: _gardar,
              ),
              if (_repeticion case final rep?) ...[
                const SizedBox(height: 12),
                KeyedSubtree(
                  key: _final,
                  child: CelebracionXuntos(
                    titular: _descuberta(lang),
                    language: lang,
                    agora: _agora,
                    // La valoración ya celebra con confeti desde el 3.
                    confeti: rep < 3,
                  ),
                ),
                const SizedBox(height: 12),
                OutlinedButton.icon(
                  key: const Key('franxa_volver'),
                  onPressed: () => Navigator.of(context).maybePop(),
                  style: OutlinedButton.styleFrom(
                    foregroundColor: acento,
                    side: BorderSide(color: acento),
                    minimumSize: const Size(double.infinity, AppTheme.touchMin),
                  ),
                  icon: const Icon(Icons.arrow_back_rounded),
                  label: Text(
                    gl ? 'Volver a Hoxe' : 'Volver a Hoy',
                    style: const TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.w800,
                    ),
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

/// Una palabra de la franja: lámina, voz, significado y consigna.
class _PalabraCard extends StatelessWidget {
  final RetoDeFranxa reto;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  const _PalabraCard({
    required this.reto,
    required this.language,
    required this.audioService,
  });

  @override
  Widget build(BuildContext context) {
    final w = reto.palabra;
    final item = w.toWordItem();
    String significado(AppLanguage l) {
      final propio = w.significado(l).trim();
      return propio.isNotEmpty
          ? propio
          : (Significados.de(w.en)?.resolve(l) ?? w.en);
    }

    final xunto = LocalizedString(
      gl: significado(AppLanguage.gl),
      es: significado(AppLanguage.es),
    );
    return Container(
      key: Key('franxa_palabra_${w.id}'),
      padding: const EdgeInsets.all(16),
      decoration: caixaActividade,
      child: Column(
        children: [
          if (item.laminaKey case final clave?)
            LaminaPalabra(
              clave: clave,
              significado: significado(language),
              lang: language,
              ancho: 180,
            ),
          const SizedBox(height: 8),
          Text(
            w.en,
            textAlign: TextAlign.center,
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 22,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          Text(
            significado(language),
            textAlign: TextAlign.center,
            style: const TextStyle(
              fontSize: 15,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 6),
          BotonEscuchar(
            audioService: audioService,
            texto: w.en,
            language: AppLanguage.en,
            interfaz: language,
            style: estiloIngles(w.en, paraNeno: true),
            significado: xunto,
            conVozLenta: true,
          ),
          const SizedBox(height: 6),
          Text(
            consignaDoCanal(reto.canal, w.en, w.tprAction).resolve(language),
            key: Key('franxa_consigna_${w.id}'),
            textAlign: TextAlign.center,
            style: TextStyle(
              fontSize: 14.5,
              fontWeight: FontWeight.w700,
              color: context.acento,
              height: 1.35,
            ),
          ),
        ],
      ),
    );
  }
}
