import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/curriculum/progression_engine.dart';
import '../../../core/curriculum/tpr_importance_repetition_engine.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/significados.dart';
import '../../../core/storage/ability_rating_store.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../core/widgets/session_countdown_timer.dart';
import '../../../core/widgets/word_phonetic_card.dart';
import '../../../data/models/opposite_pair_model.dart';
import '../../../data/models/semantic_topic_model.dart';
import '../../../data/models/tpr_curriculum_scheduler.dart';
import '../../../data/models/word_item_model.dart';
import '../../criancas/criancas_store.dart';
import '../widgets/opposite_comparison_card.dart';
import '../widgets/semantic_three_choice_challenge.dart';
import '../widgets/tpr_microgame_card.dart';
import '../widgets/visual_ability_rating_scale.dart';

/// As tres micro-cápsulas intradía de 5 minutos en contextos distintos usando
/// as mesmas palabras activas do día (`activeDailyWords`).
enum MicroCapsuleType {
  activeTpr,
  dailyRoutine,
  bedtimeStory,
}

/// Pantalla de sesión dunha micro-cápsula de 5 minutos (`300s`) con:
/// - Temporizador discreto na cabeceira (`SessionCountdownTimer`).
/// - Contido específico (Xogo activo / TPR, Rutina cotidiana ou Conto antes
///   de durmir) traballando as `activeDailyWords`.
/// - Peche directo coa escala visual `VisualAbilityRatingScale`.
class MicroCapsuleSessionScreen extends StatefulWidget {
  final MicroCapsuleType type;
  final String cursoId;
  final int? ageMonths;
  final List<WordItem> activeDailyWords;
  final AppLanguage language;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final OfflineAudioService? audioService;
  final AbilityRatingStore? abilityStore;
  final CriancasStore? criancasStore;
  final String? crianzaId;
  final CursoTpr? cursoTpr;
  final HomeDailySessionPlan? homeSessionPlan;
  final SessionCountdownController? timerController;
  final DateTime? now;

  const MicroCapsuleSessionScreen({
    super.key,
    required this.type,
    required this.cursoId,
    required this.activeDailyWords,
    required this.language,
    this.ageMonths,
    this.onLanguageChanged,
    this.audioService,
    this.abilityStore,
    this.criancasStore,
    this.crianzaId,
    this.cursoTpr,
    this.homeSessionPlan,
    this.timerController,
    this.now,
  });

  @override
  State<MicroCapsuleSessionScreen> createState() =>
      _MicroCapsuleSessionScreenState();
}

class _MicroCapsuleSessionScreenState extends State<MicroCapsuleSessionScreen> {
  late AppLanguage _language = widget.language;
  late final SessionCountdownController _timerController;
  late final bool _ownsTimerController;
  bool _showRating = false;
  bool _ratingSubmitted = false;
  int _tprTab = 0; // 0: tiptoe, 1: light on/off, 2: opposites
  int _bedtimePage = 0;

  @override
  void initState() {
    super.initState();
    _ownsTimerController = widget.timerController == null;
    _timerController = widget.timerController ??
        SessionCountdownController(
          initialDuration: const Duration(seconds: 300),
          extensionDuration: const Duration(seconds: 120),
          autoStart: true,
        );
  }

  @override
  void didUpdateWidget(MicroCapsuleSessionScreen oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.language != widget.language) {
      _language = widget.language;
    }
  }

  void _changeLanguage(AppLanguage lang) {
    setState(() => _language = lang);
    widget.onLanguageChanged?.call(lang);
  }

  void _openRating() {
    _timerController.pause();
    setState(() => _showRating = true);
  }

  String _titleFor(AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    return switch (widget.type) {
      MicroCapsuleType.activeTpr => isGl
          ? 'Cápsula 1 · Xogo activo / TPR'
          : 'Cápsula 1 · Juego activo / TPR',
      MicroCapsuleType.dailyRoutine =>
        isGl ? 'Cápsula 2 · Rutina cotiá' : 'Cápsula 2 · Rutina cotidiana',
      MicroCapsuleType.bedtimeStory => isGl
          ? 'Cápsula 3 · Conto antes de durmir'
          : 'Cápsula 3 · Cuento antes de dormir',
    };
  }

  String get _capsuleId => switch (widget.type) {
        MicroCapsuleType.activeTpr => 'capsula_1_tpr',
        MicroCapsuleType.dailyRoutine => 'capsula_2_rutina',
        MicroCapsuleType.bedtimeStory => 'capsula_3_conto',
      };

  @override
  void dispose() {
    if (_ownsTimerController) {
      _timerController.dispose();
    }
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final lang = _language;
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final words = widget.activeDailyWords;

    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: _titleFor(lang),
        language: lang,
        onLanguageChanged: _changeLanguage,
      ),
      body: SafeArea(
        child: ListView(
          key: const Key('micro_capsule_session_list'),
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 28),
          children: [
            if (!_showRating) ...[
              SessionCountdownTimer(
                language: lang,
                audioService: widget.audioService,
                controller: _timerController,
                onFinishAndRate: _openRating,
              ),
              const SizedBox(height: 12),
              _ActiveWordsBanner(
                words: words,
                language: lang,
              ),
              const SizedBox(height: 14),
              switch (widget.type) {
                MicroCapsuleType.activeTpr => _buildCapsule1(lang),
                MicroCapsuleType.dailyRoutine => _buildCapsule2(lang),
                MicroCapsuleType.bedtimeStory => _buildCapsule3(lang),
              },
              const SizedBox(height: 16),
              Semantics(
                button: true,
                label: isGl
                    ? 'Rematar sesión e valorar'
                    : 'Terminar sesión y valorar',
                child: FilledButton.icon(
                  key: const Key('capsule_finish_now'),
                  onPressed: _openRating,
                  style: FilledButton.styleFrom(
                    backgroundColor: acento,
                    foregroundColor: Colors.white,
                    minimumSize: const Size(double.infinity, AppTheme.touchMin),
                  ),
                  icon: const Icon(Icons.check_circle_outline_rounded),
                  label: Text(
                    isGl
                        ? 'Rematar sesión e valorar'
                        : 'Terminar sesión y valorar',
                    style: const TextStyle(
                      fontSize: 15.5,
                      fontWeight: FontWeight.w800,
                    ),
                  ),
                ),
              ),
            ] else ...[
              VisualAbilityRatingScale(
                language: lang,
                capsuleId: _capsuleId,
                words: [for (final w in words) w.id],
                store: widget.abilityStore,
                now: widget.now,
                onSubmitted: (comp, rep) {
                  setState(() => _ratingSubmitted = true);
                  final cStore = widget.criancasStore;
                  final cId = widget.crianzaId;
                  final curso = widget.cursoTpr;
                  if (cStore != null && cId != null && curso != null) {
                    final plan = widget.homeSessionPlan ??
                        TprImportanceRepetitionEngine.buildDailySession(
                          curso: curso,
                          profile: cStore.repeticionDe(cId),
                        );
                    final needsHelp = comp <= 2;
                    cStore.rexistrarSesionRepeticion(
                      cId,
                      plan,
                      needsHelpByWordId: {
                        for (final e in plan.allEntries) e.word.id: needsHelp,
                      },
                    );
                  }
                },
              ),
              if (_ratingSubmitted) ...[
                const SizedBox(height: 12),
                Semantics(
                  button: true,
                  label: isGl ? 'Volver a Hoxe' : 'Volver a Hoy',
                  child: OutlinedButton.icon(
                    key: const Key('capsule_rating_done'),
                    onPressed: () => Navigator.of(context).maybePop(),
                    style: OutlinedButton.styleFrom(
                      foregroundColor: acento,
                      side: BorderSide(color: acento),
                      minimumSize: const Size(
                        double.infinity,
                        AppTheme.touchMin,
                      ),
                    ),
                    icon: const Icon(Icons.arrow_back_rounded),
                    label: Text(
                      isGl ? 'Volver a Hoxe' : 'Volver a Hoy',
                      style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                ),
              ],
            ],
          ],
        ),
      ),
    );
  }

  Widget _buildCapsule1(AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final tabs = [
      (
        'tpr_tab_tiptoe',
        isGl ? 'Tiptoe' : 'Tiptoe',
      ),
      (
        'tpr_tab_light',
        isGl ? 'Light on / off' : 'Light on / off',
      ),
      (
        'tpr_tab_opposites',
        isGl ? 'Opostos' : 'Opuestos',
      ),
    ];

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: [
            for (var i = 0; i < tabs.length; i++)
              ChoiceChip(
                key: Key(tabs[i].$1),
                label: Text(
                  tabs[i].$2,
                  style: TextStyle(
                    fontSize: 14,
                    fontWeight: FontWeight.w700,
                    color: _tprTab == i ? Colors.white : AppTheme.textPrimary,
                  ),
                ),
                selected: _tprTab == i,
                selectedColor: acento,
                backgroundColor: Colors.white,
                showCheckmark: false,
                materialTapTargetSize: MaterialTapTargetSize.padded,
                onSelected: (_) => setState(() => _tprTab = i),
              ),
          ],
        ),
        const SizedBox(height: 12),
        if (_tprTab == 0)
          TprMicrogameCard(
            microgame: TprMicrogamesCatalog.tiptoe,
            language: lang,
            audioService: widget.audioService,
          )
        else if (_tprTab == 1)
          TprMicrogameCard(
            microgame: TprMicrogamesCatalog.lightOnOff,
            language: lang,
            audioService: widget.audioService,
          )
        else
          for (final pair in OppositePairsCatalog.all) ...[
            OppositeComparisonCard(
              pair: pair,
              language: lang,
              audioService: widget.audioService,
            ),
            const SizedBox(height: 12),
          ],
      ],
    );
  }

  Widget _buildCapsule2(AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    final scores = widget.abilityStore?.wordScores ?? const {};
    final level = ProgressionEngine.resolveLevel(
      cursoId: widget.cursoId,
      ageMonths: widget.ageMonths,
      wordScores: scores,
    );
    final combinatorial = level == ProgressionLevel.combinatorialColorNoun;
    final challenges = ProgressionEngine.buildCombinatorialChallenges();

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        SemanticThreeChoiceChallenge(
          topic: SemanticRoutineCatalog.tableware,
          language: lang,
          audioService: widget.audioService,
        ),
        const SizedBox(height: 14),
        Container(
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(AppTheme.radiusCard),
            border: Border.all(color: AppTheme.border),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                combinatorial
                    ? (isGl
                        ? 'PROGRESIÓN EN ESPIRAL · NIVEL COMBINATORIO (3-4+)'
                        : 'PROGRESIÓN EN ESPIRAL · NIVEL COMBINATORIO (3-4+)')
                    : (isGl
                        ? 'PROGRESIÓN EN ESPIRAL · CORES BASE (2-3 ANOS)'
                        : 'PROGRESIÓN EN ESPIRAL · COLORES BASE (2-3 AÑOS)'),
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 0.6,
                  color: context.acento,
                ),
              ),
              const SizedBox(height: 6),
              Text(
                combinatorial
                    ? (isGl
                        ? 'As cores illadas xa están superadas: combinamos Cor + Substantivo.'
                        : 'Los colores aislados ya están superados: combinamos Color + Sustantivo.')
                    : (isGl
                        ? 'Priorizamos cores básicas illadas antes de combinalas con obxectos.'
                        : 'Priorizamos colores básicos aislados antes de combinarlos con objetos.'),
                style: const TextStyle(
                  fontSize: 14,
                  color: AppTheme.textSecondary,
                  height: 1.35,
                ),
              ),
              const SizedBox(height: 12),
              if (combinatorial)
                SemanticThreeChoiceChallenge(
                  topic: SemanticRoutineCatalog.colorNounPhrases,
                  language: lang,
                  audioService: widget.audioService,
                  combinatorialChallenges: challenges,
                )
              else
                SemanticThreeChoiceChallenge(
                  topic: SemanticRoutineCatalog.baseColors,
                  language: lang,
                  audioService: widget.audioService,
                ),
            ],
          ),
        ),
      ],
    );
  }

  Widget _buildCapsule3(AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final words = widget.activeDailyWords;
    final w0 = words.isNotEmpty ? words[0] : null;
    final w1 = words.length > 1 ? words[1] : w0;
    final w2 = words.length > 2 ? words[2] : w1;

    final pages = [
      (
        title:
            isGl ? 'Páxina 1 · Camiño á cama' : 'Página 1 · Camino a la cama',
        text: isGl
            ? 'Chega a noite e Lúa camiña moi suave polas alfombras: «${w0?.word ?? 'tiptoe'}»! Antes de deitarse mira os seus xoguetes favoritos.'
            : 'Llega la noche y Lúa camina muy suave por la alfombra: «${w0?.word ?? 'tiptoe'}»! Antes de acostarse mira sus juguetes favoritos.',
        focus: w0,
      ),
      (
        title: isGl
            ? 'Páxina 2 · A mesa tranquila'
            : 'Página 2 · La mesa tranquila',
        text: isGl
            ? 'Na cociña todo quedou recollido despois da cea: «${w1?.word ?? 'spoon'}» e «${w2?.word ?? 'cup'}». Lúa bocexa con calma.'
            : 'En la cocina todo ha quedado recogido después de la cena: «${w1?.word ?? 'spoon'}» y «${w2?.word ?? 'cup'}». Lúa bosteza con calma.',
        focus: w1,
      ),
      (
        title: isGl ? 'Páxina 3 · Apagar a luz' : 'Página 3 · Apagar la luz',
        text: isGl
            ? 'Xunto á lámpada do cuarto, Lúa despide o día cun sorriso: «light off» e lembra con cariño «${w2?.word ?? 'tall'}». Boas noites!'
            : 'Junto a la lámpara de la habitación, Lúa despide el día con una sonrisa: «light off» y recuerda con cariño «${w2?.word ?? 'tall'}». ¡Buenas noches!',
        focus: w2,
      ),
    ];

    final page = pages[_bedtimePage];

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
          ClipRRect(
            borderRadius: BorderRadius.circular(AppTheme.radiusField),
            child: SizedBox(
              height: 120,
              child: CustomPaint(
                painter: _BedtimeLuaScenePainter(pageIndex: _bedtimePage),
              ),
            ),
          ),
          const SizedBox(height: 12),
          Text(
            page.title,
            style: TextStyle(
              fontSize: 12.5,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.6,
              color: acento,
            ),
          ),
          const SizedBox(height: 6),
          Text(
            page.text,
            key: const Key('bedtime_story_text'),
            style: const TextStyle(
              fontSize: 16.5,
              color: AppTheme.textPrimary,
              height: 1.45,
            ),
          ),
          const SizedBox(height: 12),
          if (page.focus case final focusWord?)
            WordPhoneticCard(
              wordItem: focusWord,
              language: lang,
              audioService: widget.audioService,
              showIllustration: false,
            ),
          const SizedBox(height: 12),
          Row(
            children: [
              Expanded(
                child: OutlinedButton(
                  key: const Key('bedtime_prev'),
                  onPressed: _bedtimePage > 0
                      ? () => setState(() => _bedtimePage--)
                      : null,
                  style: OutlinedButton.styleFrom(
                    minimumSize: const Size(0, AppTheme.touchMin),
                  ),
                  child: Text(isGl ? 'Anterior' : 'Anterior'),
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: FilledButton(
                  key: const Key('bedtime_next'),
                  onPressed: _bedtimePage < pages.length - 1
                      ? () => setState(() => _bedtimePage++)
                      : null,
                  style: FilledButton.styleFrom(
                    backgroundColor: acento,
                    foregroundColor: Colors.white,
                    minimumSize: const Size(0, AppTheme.touchMin),
                  ),
                  child: Text(isGl ? 'Seguinte' : 'Siguiente'),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}

class _ActiveWordsBanner extends StatelessWidget {
  final List<WordItem> words;
  final AppLanguage language;

  const _ActiveWordsBanner({
    required this.words,
    required this.language,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;
    return Container(
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusField),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            isGl
                ? 'PALABRAS ACTIVAS DO DÍA (COMPÁRTENSE NAS 3 CÁPSULAS)'
                : 'PALABRAS ACTIVAS DEL DÍA (COMPARTIDAS EN LAS 3 CÁPSULAS)',
            style: TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.5,
              color: acento,
            ),
          ),
          const SizedBox(height: 8),
          Wrap(
            spacing: 8,
            runSpacing: 6,
            children: [
              for (final w in words)
                Builder(
                  builder: (context) {
                    final rawMeaning = w.meaning.resolve(language).trim();
                    final meaning = rawMeaning.isNotEmpty
                        ? rawMeaning
                        : (Significados.de(w.word)?.resolve(language) ?? '');
                    return Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 10,
                        vertical: 6,
                      ),
                      decoration: BoxDecoration(
                        color: Color.alphaBlend(
                          acento.withAlpha(14),
                          Colors.white,
                        ),
                        borderRadius:
                            BorderRadius.circular(AppTheme.radiusField),
                        border: Border.all(color: acento.withAlpha(65)),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          Text(
                            '${w.word} [${w.phoneticFor(language)}]',
                            style: const TextStyle(
                              fontSize: 14,
                              fontWeight: FontWeight.w700,
                              color: AppTheme.textPrimary,
                            ),
                          ),
                          if (meaning.isNotEmpty)
                            Text(
                              meaning,
                              style: const TextStyle(
                                fontSize: 14,
                                color: AppTheme.textSecondary,
                                height: 1.25,
                              ),
                            ),
                        ],
                      ),
                    );
                  },
                ),
            ],
          ),
        ],
      ),
    );
  }
}

class _BedtimeLuaScenePainter extends CustomPainter {
  final int pageIndex;

  const _BedtimeLuaScenePainter({required this.pageIndex});

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;
    canvas.drawRect(
      Offset.zero & size,
      Paint()..color = const Color(0xFF0F172A),
    );

    // Lúa crecente nocturna no ceo
    final moonCenter = Offset(w * (0.20 + 0.15 * pageIndex), h * 0.30);
    canvas.drawCircle(moonCenter, 18, Paint()..color = const Color(0xFFFDE68A));
    canvas.drawCircle(
      Offset(moonCenter.dx + 7, moonCenter.dy - 4),
      15,
      Paint()..color = const Color(0xFF0F172A),
    );

    // Estreliñas
    final starPaint = Paint()..color = const Color(0xFFFEF08A);
    for (final pt in [
      Offset(w * 0.45, h * 0.22),
      Offset(w * 0.72, h * 0.18),
      Offset(w * 0.85, h * 0.36),
    ]) {
      canvas.drawCircle(pt, 2.5, starPaint);
    }

    // Manta acolledora
    canvas.drawRRect(
      RRect.fromRectAndCorners(
        Rect.fromLTWH(0, h * 0.68, w, h * 0.32),
        topLeft: const Radius.circular(18),
        topRight: const Radius.circular(18),
      ),
      Paint()..color = const Color(0xFF1E3A8A),
    );

    // Silueta tranquila da gata Lúa durmindo
    final catCenter = Offset(w * 0.56, h * 0.62);
    final fur = Paint()..color = const Color(0xFF334155);
    canvas.drawOval(
      Rect.fromCenter(center: catCenter, width: 52, height: 34),
      fur,
    );
    canvas.drawCircle(Offset(catCenter.dx - 20, catCenter.dy - 8), 14, fur);
    final ear = Path()
      ..moveTo(catCenter.dx - 28, catCenter.dy - 18)
      ..lineTo(catCenter.dx - 24, catCenter.dy - 30)
      ..lineTo(catCenter.dx - 14, catCenter.dy - 20)
      ..close();
    canvas.drawPath(ear, fur);
  }

  @override
  bool shouldRepaint(_BedtimeLuaScenePainter oldDelegate) =>
      oldDelegate.pageIndex != pageIndex;
}
