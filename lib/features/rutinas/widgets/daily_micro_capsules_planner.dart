import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/curriculum/escenas.dart';
import '../../../core/curriculum/planificador_franxas.dart';
import '../../../core/curriculum/progression_engine.dart';
import '../../../core/curriculum/tpr_importance_repetition_engine.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/localization/significados.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/storage/ability_rating_store.dart';
import '../../../core/theme/app_theme.dart';
import '../../../data/models/tpr_curriculum_scheduler.dart';
import '../../../data/models/actividad_model.dart';
import '../../../data/models/word_item_model.dart';
import '../../criancas/criancas_store.dart';
import '../../criancas/selector_repeticion.dart';
import '../views/franxa_screen.dart';
import '../views/micro_capsule_session_screen.dart';

/// O-20261226-2: os cinco momentos do día na pestana `Hoxe`: a sesión enteira
/// de cinco minutos e catro franxas curtas coas mesmas palabras do día.
class DailyMicroCapsulesPlanner extends StatelessWidget {
  final String cursoId;
  final int? ageMonths;
  final AppLanguage language;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final OfflineAudioService? audioService;
  final AbilityRatingStore? abilityStore;
  final CriancasStore? criancasStore;
  final String? crianzaId;
  final CursoTpr? cursoTpr;
  final HomeDailySessionPlan? homeSessionPlan;
  final List<WordItem> activeDailyWords;
  final DateTime? agora;

  /// O-20261216-2: la escena de esta semana y las anteriores, para repasar.
  final EscenaSemana? escena;
  final List<EscenaSemana> escenasPrevias;

  /// As actividades do curso e a semana que toca.
  final CatalogoActividades? actividades;
  final int? mes;
  final int? semana;

  const DailyMicroCapsulesPlanner({
    super.key,
    required this.cursoId,
    required this.language,
    required this.activeDailyWords,
    this.ageMonths,
    this.onLanguageChanged,
    this.audioService,
    this.abilityStore,
    this.criancasStore,
    this.crianzaId,
    this.cursoTpr,
    this.homeSessionPlan,
    this.agora,
    this.escena,
    this.escenasPrevias = const [],
    this.actividades,
    this.mes,
    this.semana,
  });

  /// Constrúe a lista compartida de palabras activas do día a partir do motor
  /// de repetición por importancia (`TprImportanceRepetitionEngine`) sobre
  /// `assets/content/tpr/`. Non usa palabras fixas codificadas (O-20261215-1).
  static List<WordItem> resolveActiveDailyWords({
    required String cursoId,
    int? ageMonths,
    Map<String, AbilityScore> wordScores = const {},
    List<WordItem> lessonWords = const [],
    CursoTpr? cursoTpr,
    ChildRepetitionProfile? childProfile,
  }) {
    if (cursoTpr != null) {
      final plan = TprImportanceRepetitionEngine.buildDailySession(
        curso: cursoTpr,
        profile: childProfile ?? const ChildRepetitionProfile(),
      );
      if (plan.allEntries.isNotEmpty) {
        return List.unmodifiable([
          for (final entry in plan.allEntries) entry.word.toWordItem(),
        ]);
      }
    }

    final seen = <String>{};
    final out = <WordItem>[];

    void addWord(WordItem w) {
      if (seen.add(w.id)) out.add(w);
    }

    // Mentres carga `assets/content/tpr/`, só usa palabras da lección filtradas
    // e o motor de progresión en espiral (cero palabras fixas alleas ao curso).
    final filtered = ProgressionEngine.filterQuestions(
      lessonWords,
      cursoId: cursoId,
      ageMonths: ageMonths,
      wordScores: wordScores,
    );
    for (final w in filtered.take(4)) {
      addWord(w);
    }

    final spiral = ProgressionEngine.buildActiveWords(
      cursoId: cursoId,
      ageMonths: ageMonths,
      wordScores: wordScores,
    );
    for (final w in spiral.take(2)) {
      addWord(w);
    }

    return List.unmodifiable(out.take(6));
  }

  List<ActividadDaFranxa> _actividadesDe(Franxa f) {
    final m = mes;
    final s = semana;
    if (m == null || s == null) return const [];
    return actividades?.daFranxa(
          mes: m,
          semana: s,
          franxa: f,
          diaDaSemana: (agora ?? DateTime.now()).weekday,
          idadeMeses: ageMonths,
        ) ??
        const [];
  }

  /// A cápsula de cinco minutos que vive dentro dunha franxa.
  ({Key chave, LocalizedString nome, VoidCallback abrir})? _capsulaDe(
    BuildContext context,
    Franxa f,
  ) =>
      switch (f) {
        Franxa.comida => (
            chave: const Key('hoxe_capsula_2_rutina'),
            nome: const LocalizedString(
              gl: 'Rutina cotiá con Lúa · 5 min',
              es: 'Rutina cotidiana con Lúa · 5 min',
            ),
            abrir: () => _openCapsule(context, MicroCapsuleType.dailyRoutine),
          ),
        Franxa.banoNoche => (
            chave: const Key('hoxe_capsula_3_conto'),
            nome: const LocalizedString(
              gl: 'Conto do día con Lúa · 5 min',
              es: 'Cuento del día con Lúa · 5 min',
            ),
            abrir: () => _openCapsule(context, MicroCapsuleType.bedtimeStory),
          ),
        _ => null,
      };

  void _openFranxa(BuildContext context, Franxa f) {
    Navigator.of(context).push(
      RutaLua(
        de: context,
        builder: (context) => FranxaScreen(
          franxa: f,
          language: language,
          onLanguageChanged: onLanguageChanged,
          audioService: audioService,
          abilityStore: abilityStore,
          criancasStore: criancasStore,
          crianzaId: crianzaId,
          plan: homeSessionPlan,
          actividades: _actividadesDe(f),
          agora: agora,
          capsula: _capsulaDe(context, f),
        ),
      ),
    );
  }

  void _openCapsule(BuildContext context, MicroCapsuleType type) {
    Navigator.of(context).push(
      RutaLua(
        de: context,
        builder: (_) => MicroCapsuleSessionScreen(
          type: type,
          cursoId: cursoId,
          ageMonths: ageMonths,
          activeDailyWords: activeDailyWords,
          language: language,
          onLanguageChanged: onLanguageChanged,
          audioService: audioService,
          abilityStore: abilityStore,
          criancasStore: criancasStore,
          crianzaId: crianzaId,
          cursoTpr: cursoTpr,
          homeSessionPlan: homeSessionPlan,
          now: agora,
          escena: escena,
          escenasPrevias: escenasPrevias,
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;
    final today = agora ?? DateTime.now();

    final id = crianzaId;
    final curso = cursoTpr;
    final casa = criancasStore;
    final rexistro = casa != null && id != null && curso != null
        ? casa.repeticionDe(id)
        : null;
    final feitas = rexistro == null
        ? null
        : PlanificadorFranxas.vixente(
                    rexistro, PlanificadorFranxas.dia(today), curso!.id)
                ?.franxas ??
            const <Franxa>{};
    bool feita(Franxa f) =>
        feitas?.contains(f) ??
        (abilityStore?.completedToday(
              f == Franxa.libre ? 'capsula_1_tpr' : 'franxa_${f.code}',
              today,
            ) ??
            false);
    final suxeridas = Franxa.suxeridas([
      for (final c in casa?.criancas ?? const <Crianza>[])
        if (c.id == id) ...c.rutinas,
    ]);

    String linea(Franxa f) {
      if (f == Franxa.libre) {
        return isGl
            ? 'STEAM do mes, palabras novas, repasos TPR e mini conto'
            : 'STEAM del mes, palabras nuevas, repasos TPR y mini cuento';
      }
      final feito = [
        for (final a in _actividadesDe(f))
          if (a.variacion)
            '${isGl ? 'Outra volta a' : 'Otra vuelta a'}: '
                '${a.actividad.titulo.resolve(language)}'
          else
            a.actividad.titulo.resolve(language),
      ].join(' · ');
      final curta = isGl
          ? 'Palabras do día · de 1 minuto a 1 e medio'
          : 'Palabras del día · de 1 minuto a 1 y medio';
      return feito.isEmpty ? curta : feito;
    }

    return Container(
      key: const Key('hoxe_micro_capsules_planner'),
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
            isGl ? 'O DÍA CON LÚA · 5 MOMENTOS' : 'EL DÍA CON LÚA · 5 MOMENTOS',
            style: TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.7,
              color: acento,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            isGl
                ? 'As mesmas palabras ao longo do día'
                : 'Las mismas palabras a lo largo del día',
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 18,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            isGl
                ? 'Facede os momentos que poidades: o que quede volve outro día.'
                : 'Haced los momentos que podáis: lo que quede vuelve otro día.',
            style: const TextStyle(
              fontSize: 14,
              color: AppTheme.textSecondary,
              height: 1.3,
            ),
          ),
          if (activeDailyWords.isNotEmpty) ...[
            const SizedBox(height: 6),
            Wrap(
              spacing: 6,
              runSpacing: 4,
              children: [
                for (final w in activeDailyWords)
                  Builder(
                    builder: (context) {
                      final rawMeaning = w.meaning.resolve(language).trim();
                      final meaning = rawMeaning.isNotEmpty
                          ? rawMeaning
                          : (Significados.de(w.word)?.resolve(language) ?? '');
                      return Container(
                        padding: const EdgeInsets.symmetric(
                          horizontal: 8,
                          vertical: 3,
                        ),
                        decoration: BoxDecoration(
                          color: Color.alphaBlend(
                            acento.withAlpha(14),
                            Colors.white,
                          ),
                          borderRadius: BorderRadius.circular(8),
                          border: Border.all(color: acento.withAlpha(50)),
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
                                height: 1.15,
                              ),
                            ),
                            if (meaning.isNotEmpty)
                              Text(
                                meaning,
                                style: const TextStyle(
                                  fontSize: 14,
                                  color: AppTheme.textSecondary,
                                  height: 1.15,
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
          if (rexistro != null && activeDailyWords.isNotEmpty) ...[
            const SizedBox(height: 8),
            // O-20270101-1: la familia decide antes de empezar.
            OutlinedButton.icon(
              key: const Key('hoxe_elixir_palabras'),
              style: OutlinedButton.styleFrom(
                minimumSize: const Size.fromHeight(48),
                foregroundColor: AppTheme.textPrimary,
                side: BorderSide(color: acento, width: 1.4),
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(12),
                ),
              ),
              icon: Icon(Icons.star_rounded, color: acento),
              label: Text(
                isGl ? 'Elixir que se repite' : 'Elegir qué se repite',
                style: const TextStyle(
                  fontSize: 15,
                  fontWeight: FontWeight.w800,
                ),
              ),
              onPressed: () => abrirEleccionDeHoxe(
                context,
                store: casa!,
                crianzaId: id!,
                palabras: activeDailyWords,
                language: language,
              ),
            ),
          ],
          const SizedBox(height: 8),
          for (final f in const [
            Franxa.libre,
            Franxa.manana,
            Franxa.comida,
            Franxa.tarde,
            Franxa.banoNoche,
          ]) ...[
            _CapsuleLauncherTile(
              tileKey: f == Franxa.libre
                  ? const Key('hoxe_capsula_1_tpr')
                  : Key('hoxe_franxa_${f.code}'),
              title: nomeDaFranxa(f).resolve(language),
              subtitle: linea(f),
              suggested: suxeridas.contains(f),
              iconKind: switch (f) {
                Franxa.libre => _CapsuleIconKind.tpr,
                Franxa.manana => _CapsuleIconKind.morning,
                Franxa.comida => _CapsuleIconKind.routine,
                Franxa.tarde => _CapsuleIconKind.afternoon,
                Franxa.banoNoche => _CapsuleIconKind.bedtime,
              },
              doneToday: feita(f),
              accent: acento,
              language: language,
              onTap: () => f == Franxa.libre
                  ? _openCapsule(context, MicroCapsuleType.activeTpr)
                  : _openFranxa(context, f),
            ),
            const SizedBox(height: 8),
          ],
        ],
      ),
    );
  }
}

enum _CapsuleIconKind { tpr, morning, routine, afternoon, bedtime }

class _CapsuleLauncherTile extends StatelessWidget {
  final Key tileKey;
  final String title;
  final String subtitle;
  final _CapsuleIconKind iconKind;
  final bool doneToday;
  final bool suggested;
  final Color accent;
  final AppLanguage language;
  final VoidCallback onTap;

  const _CapsuleLauncherTile({
    required this.tileKey,
    required this.title,
    required this.subtitle,
    required this.iconKind,
    required this.doneToday,
    required this.suggested,
    required this.accent,
    required this.language,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    return Semantics(
      button: true,
      label: '$title. $subtitle',
      child: Material(
        color: AppTheme.pageBg,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(AppTheme.radiusField),
          side: BorderSide(
            color: doneToday ? AppTheme.successInk : AppTheme.border,
            width: doneToday ? 1.5 : 1,
          ),
        ),
        child: InkWell(
          key: tileKey,
          onTap: onTap,
          borderRadius: BorderRadius.circular(AppTheme.radiusField),
          child: Container(
            constraints: const BoxConstraints(minHeight: AppTheme.touchMin),
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
            child: Row(
              children: [
                SizedBox(
                  width: 40,
                  height: 40,
                  child: CustomPaint(
                    painter: _CapsuleIconPainter(
                      kind: iconKind,
                      accent: accent,
                    ),
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        title,
                        style: const TextStyle(
                          fontSize: 15,
                          fontWeight: FontWeight.w800,
                          color: AppTheme.textPrimary,
                        ),
                      ),
                      const SizedBox(height: 2),
                      Text(
                        subtitle,
                        style: const TextStyle(
                          fontSize: 14,
                          color: AppTheme.textSecondary,
                          height: 1.3,
                        ),
                      ),
                      if (suggested) ...[
                        const SizedBox(height: 2),
                        Text(
                          isGl
                              ? 'Proposta pola vosa rutina'
                              : 'Propuesta por vuestra rutina',
                          style: TextStyle(
                            fontSize: 13,
                            fontWeight: FontWeight.w800,
                            color: accent,
                          ),
                        ),
                      ],
                    ],
                  ),
                ),
                const SizedBox(width: 8),
                if (doneToday)
                  Icon(
                    Icons.check_circle_rounded,
                    color: AppTheme.successInk,
                    semanticLabel: isGl ? 'Feita hoxe' : 'Hecha hoy',
                  )
                else
                  Icon(
                    Icons.chevron_right_rounded,
                    color: accent,
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _CapsuleIconPainter extends CustomPainter {
  final _CapsuleIconKind kind;
  final Color accent;

  const _CapsuleIconPainter({
    required this.kind,
    required this.accent,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;
    canvas.drawRRect(
      RRect.fromRectAndRadius(Offset.zero & size, const Radius.circular(10)),
      Paint()..color = Color.alphaBlend(accent.withAlpha(22), Colors.white),
    );
    final p = Paint()
      ..color = accent
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.4
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round;

    switch (kind) {
      case _CapsuleIconKind.tpr:
        // Pegadas / salto activo
        canvas.drawOval(
          Rect.fromCenter(
              center: Offset(w * 0.36, h * 0.62), width: 9, height: 14),
          Paint()..color = accent,
        );
        canvas.drawOval(
          Rect.fromCenter(
              center: Offset(w * 0.64, h * 0.38), width: 9, height: 14),
          Paint()..color = accent,
        );
      case _CapsuleIconKind.morning:
        // Sol naciente
        canvas.drawArc(
          Rect.fromCenter(
              center: Offset(w * 0.50, h * 0.64),
              width: w * 0.40,
              height: h * 0.40),
          math.pi,
          math.pi,
          false,
          p,
        );
        canvas.drawLine(
            Offset(w * 0.22, h * 0.72), Offset(w * 0.78, h * 0.72), p);
        canvas.drawLine(
            Offset(w * 0.50, h * 0.22), Offset(w * 0.50, h * 0.32), p);
      case _CapsuleIconKind.afternoon:
        // Sol enteiro
        canvas.drawCircle(Offset(w * 0.50, h * 0.50), w * 0.16, p);
        for (var i = 0; i < 8; i++) {
          final d = Offset.fromDirection(i * math.pi / 4);
          final c = Offset(w * 0.50, h * 0.50);
          canvas.drawLine(c + d * (w * 0.25), c + d * (w * 0.32), p);
        }
      case _CapsuleIconKind.routine:
        // Prato e culler vectoriais
        canvas.drawCircle(Offset(w * 0.44, h * 0.52), w * 0.22, p);
        canvas.drawLine(
            Offset(w * 0.76, h * 0.28), Offset(w * 0.76, h * 0.74), p);
      case _CapsuleIconKind.bedtime:
        // Lúa crecente nocturna
        canvas.drawArc(
          Rect.fromCenter(
              center: Offset(w * 0.50, h * 0.50),
              width: w * 0.46,
              height: h * 0.46),
          0.4,
          math.pi * 1.35,
          false,
          p,
        );
    }
  }

  @override
  bool shouldRepaint(_CapsuleIconPainter oldDelegate) =>
      oldDelegate.kind != kind || oldDelegate.accent != accent;
}
