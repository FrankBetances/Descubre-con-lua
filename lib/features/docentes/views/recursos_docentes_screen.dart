import 'package:flutter/material.dart';

import '../../../data/models/progresion_model.dart';
import '../../english/widgets/nucleo_arriba.dart';
import '../../../core/audio/offline_audio_service.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/storage/calendario_store.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../core/widgets/fila_portal.dart';
import '../../../data/models/steam_model.dart';
import '../../../data/repositories/calendario_repository.dart';
import '../../../data/repositories/content_repository.dart';
import '../../cuentos/views/biblioteca_contos_screen.dart';
import '../../english/views/collocations_screen.dart';
import '../../english/views/fsrs_trainer_screen.dart';
import '../../english/views/listening_screen.dart';
import '../../english/views/palabras_do_traxecto_screen.dart';
import '../../juega/views/cancions_con_pulso_screen.dart';
import '../../juega/views/unidades_list_screen.dart';
import '../../lectura/views/phonix_quest_screen.dart';
import '../../palabras/views/vocabulario_ingles_screen.dart';
import '../../planificador/views/dinamicas_screen.dart';
import '../../planificador/views/estrategias_screen.dart';
import '../../planificador/views/planificador_screen.dart';
import '../../estimulacion/data/estimulacion_ui.dart';
import '../../estimulacion/views/ar_actividad_screen.dart';
import '../../estimulacion/views/estimulacion_screen.dart';
import '../../premios/premios_repository.dart';
import '../../steam/views/steam_do_ano_screen.dart';
import '../../steam/views/steam_hub_screen.dart';
import '../nomes_docentes.dart';

/// «Recursos»: todo lo que no es la asamblea de hoy, agrupado por para qué
/// sirve.
///
/// Antes eran siete tarjetas en tres secciones numeradas —«1. ASEMBLEA E AULA
/// ACTIVA (72 BPM)», «3. INMERSIÓN L3…»—, cada una con su párrafo y su botón.
/// Ahora cada recurso es una fila con su nombre y una línea que dice qué hay
/// dentro, y los grupos se llaman por lo que la docente va a hacer.
class RecursosDocentesScreen extends StatelessWidget {
  const RecursosDocentesScreen({
    super.key,
    required this.repository,
    required this.language,
    required this.onLanguageChanged,
    required this.cursoId,
    required this.audioService,
    this.premios,
    this.calendario,
    this.agora,
    this.calendarioContenido,
  });

  final ContentRepository repository;
  final AppLanguage language;
  final ValueChanged<AppLanguage> onLanguageChanged;

  /// El grupo elegido en «Hoxe»: la ciencia, las palabras y el inglés abren
  /// en él.
  final String cursoId;
  final OfflineAudioService audioService;
  final PremiosRepository? premios;
  final CalendarioStore? calendario;

  /// Para los tests: el día que se quiere ver. Por defecto, hoy.
  final DateTime? agora;

  /// Los diez meses, si ya están leídos: el Modo Aula los usa en su
  /// calendario. Sin ellos los lee él solo.
  final CalendarioContenido? calendarioContenido;

  void _abrir(BuildContext context, WidgetBuilder builder) {
    Navigator.of(context).push(RutaLua(de: context, builder: builder));
  }

  @override
  Widget build(BuildContext context) {
    final grupos = <(
      LocalizedString,
      List<(String, String, LocalizedString, LocalizedString, WidgetBuilder)>
    )>[
      (
        NomesDocentes.paraAsemblea,
        [
          (
            'recurso_asembleas',
            'ico_asembleas',
            NomesDocentes.asembleas,
            NomesDocentes.asembleasDi,
            (_) => UnidadesListScreen(
                  repository: repository,
                  premios: premios,
                  calendario: calendario,
                  calendarioContenido: calendarioContenido,
                  audioService: audioService,
                  initialLanguage: language,
                  onLanguageChanged: onLanguageChanged,
                ),
          ),
          (
            'recurso_dinamicas',
            'ico_dinamicas',
            NomesDocentes.dinamicas,
            NomesDocentes.dinamicasDi,
            (_) => DinamicasScreen(
                  repository: repository,
                  audioService: audioService,
                  initialLanguage: language,
                  onLanguageChanged: onLanguageChanged,
                ),
          ),
          (
            'recurso_cancions',
            'ico_cancions',
            NomesDocentes.cancions,
            NomesDocentes.cancionsDi,
            (_) => CancionsConPulsoScreen(
                  repository: repository,
                  audioService: audioService,
                  initialLanguage: language,
                  onLanguageChanged: onLanguageChanged,
                ),
          ),
          (
            'recurso_ciencia',
            'ico_ciencia',
            NomesDocentes.ciencia,
            NomesDocentes.cienciaDi,
            (_) => SteamHubScreen(
                  repository: repository,
                  audioService: audioService,
                  initialLanguage: language,
                  onLanguageChanged: onLanguageChanged,
                  audiencia: SteamAudiencia.aula,
                  initialCursoId: cursoId,
                ),
          ),
          // F10: los 100 cuentos dialogados y el STEAM de todo el curso.
          (
            'recurso_contos_dialogados',
            'ico_contos_dialogados',
            const LocalizedString(gl: 'Os 100 contos', es: 'Los 100 cuentos'),
            const LocalizedString(
                gl: 'Contos dialogados, por unidade do plan',
                es: 'Cuentos dialogados, por unidad del plan'),
            (_) => BibliotecaContosScreen(
                  language: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                ),
          ),
          (
            'recurso_steam_do_ano',
            'ico_steam_do_ano',
            const LocalizedString(gl: 'STEAM do curso', es: 'STEAM del curso'),
            const LocalizedString(
                gl: 'Un experimento cada mes, co tema da unidade',
                es: 'Un experimento cada mes, con el tema de la unidad'),
            (_) => SteamDoAnoScreen(
                  cursoId: cursoId,
                  language: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                ),
          ),
          (
            'recurso_estimulacion',
            'ico_estimulacion',
            NomesDocentes.estimulacion,
            NomesDocentes.estimulacionDi,
            (_) => EstimulacionScreen(
                  language: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                  initialCursoId: cursoId,
                  initialMes: EstimulacionUi.mesDeCalendario(
                      ProgresionDoMes.semanaNatural(agora ?? DateTime.now(),
                              preparar: true)
                          .mes),
                  enAula: true,
                ),
          ),
          (
            'recurso_ra',
            'ico_ra',
            NomesDocentes.realidadeAumentada,
            NomesDocentes.realidadeAumentadaDi,
            (_) => ArActividadScreen(
                  language: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                  initialCursoId: cursoId,
                  initialMes: EstimulacionUi.mesDeCalendario(
                      ProgresionDoMes.semanaNatural(agora ?? DateTime.now(),
                              preparar: true)
                          .mes),
                  enAula: true,
                ),
          ),
        ],
      ),
      (
        NomesDocentes.paraPlanificar,
        [
          (
            'recurso_programacion',
            'ico_programacion',
            NomesDocentes.programacion,
            NomesDocentes.programacionDi,
            (_) => PlanificadorScreen(
                  repository: repository,
                  initialLanguage: language,
                  onLanguageChanged: onLanguageChanged,
                ),
          ),
        ],
      ),
      (
        NomesDocentes.ingles,
        [
          (
            'recurso_palabras',
            'ico_ingles',
            NomesDocentes.palabrasCurso,
            NomesDocentes.palabrasCursoDi,
            (_) => PalabrasDoTraxectoScreen(
                  aula: true,
                  nucleoDo: (c) => NucleoArriba(
                    repository: repository,
                    cursoId: c,
                    mesCalendario: ProgresionDoMes.semanaNatural(
                            agora ?? DateTime.now(),
                            preparar: true)
                        .mes,
                    language: language,
                    audioService: audioService,
                  ),
                  programa: repository.programaTprSync,
                  cursoInicial: cursoId,
                  language: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                  agora: agora,
                  titulo: NomesDocentes.palabrasCurso,
                ),
          ),
          (
            'recurso_repaso',
            'ico_repaso',
            NomesDocentes.repaso,
            NomesDocentes.repasoDi,
            (_) => FsrsTrainerScreen(
                  nucleoDo: (c) => NucleoArriba(
                    repository: repository,
                    cursoId: c,
                    mesCalendario: ProgresionDoMes.semanaNatural(
                            agora ?? DateTime.now(),
                            preparar: true)
                        .mes,
                    language: language,
                    audioService: audioService,
                  ),
                  programa: repository.programaTprSync,
                  cursoInicial: cursoId,
                  language: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                  agora: agora,
                ),
          ),
          (
            'recurso_escoita',
            'ico_escoita',
            NomesDocentes.escoita,
            NomesDocentes.escoitaDi,
            (_) => ListeningScreen(
                  nucleoDo: (c) => NucleoArriba(
                    repository: repository,
                    cursoId: c,
                    mesCalendario: ProgresionDoMes.semanaNatural(
                            agora ?? DateTime.now(),
                            preparar: true)
                        .mes,
                    language: language,
                    audioService: audioService,
                  ),
                  programa: repository.programaTprSync,
                  cursoInicial: cursoId,
                  language: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                  agora: agora,
                ),
          ),
          (
            'recurso_colocacions',
            'ico_colocacions',
            NomesDocentes.colocacions,
            NomesDocentes.colocacionsDi,
            (_) => CollocationsScreen(
                  repository: repository,
                  initialLanguage: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                ),
          ),
          (
            'recurso_sons',
            'ico_sons',
            NomesDocentes.sons,
            NomesDocentes.sonsDi,
            (_) => PhonixQuestScreen(
                  repository: repository,
                  initialLanguage: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                ),
          ),
          (
            'recurso_vocabulario',
            'ico_vocabulario',
            NomesDocentes.vocabulario,
            NomesDocentes.vocabularioDi,
            (_) => VocabularioInglesScreen(
                  repository: repository,
                  initialLanguage: language,
                  onLanguageChanged: onLanguageChanged,
                  audioService: audioService,
                ),
          ),
        ],
      ),
      (
        NomesDocentes.paraSaberMais,
        [
          (
            'recurso_estratexias',
            'ico_estratexias',
            NomesDocentes.estratexias,
            NomesDocentes.estratexiasDi,
            (_) => EstrategiasScreen(
                  repository: repository,
                  initialLanguage: language,
                  onLanguageChanged: onLanguageChanged,
                ),
          ),
        ],
      ),
    ];

    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: NomesDocentes.recursos.resolve(language),
        language: language,
        onLanguageChanged: onLanguageChanged,
      ),
      body: SafeArea(
        child: ListView(
          key: const Key('recursos_docentes'),
          padding: const EdgeInsets.fromLTRB(16, 18, 16, 28),
          children: [
            for (final (i, (rotulo, filas)) in grupos.indexed) ...[
              if (i > 0) const SizedBox(height: 14),
              RotuloGrupo(rotulo.resolve(language)),
              for (final (clave, laminaClave, nome, di, abrir) in filas) ...[
                FilaPortal(
                  clave: clave,
                  laminaClave: laminaClave,
                  nome: nome.resolve(language),
                  di: di.resolve(language),
                  onTap: () => _abrir(context, abrir),
                ),
                const SizedBox(height: 10),
              ],
            ],
          ],
        ),
      ),
    );
  }
}
