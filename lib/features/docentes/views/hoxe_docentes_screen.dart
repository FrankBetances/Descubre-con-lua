import 'package:flutter/material.dart';

import '../../leccions/widgets/proxecto_0_2.dart';

import '../../formacion/widgets/lista_de_practica.dart';
import '../../juega/views/sesion45_screen.dart';
import '../../juega/widgets/pasos_do_dia.dart';
import '../../juega/widgets/tarxeta_curricular.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/storage/calendario_store.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../core/widgets/mosaico_tarxetas.dart';
import '../../../data/models/asamblea_segundo_ciclo_model.dart';
import '../../../data/models/cuento_model.dart';
import '../../../data/models/dinamica_model.dart';
import '../../../data/models/rexistro_frases_model.dart';
import '../../../data/models/steam_model.dart';
import '../../../data/models/tpr_curriculum_scheduler.dart';
import '../../../data/repositories/content_repository.dart';
import '../../calendario/widgets/asemblea_do_dia.dart';
import '../../calendario/widgets/nucleo_de_hoxe.dart';
import '../../calendario/widgets/palabras_do_dia.dart';
import '../../cuentos/views/cuento_viewer_screen.dart';
import '../../familias/widgets/selector_idade.dart';
import '../../juega/widgets/aula_ciclo_panel.dart' show nomeDoMes;
import '../../premios/premios_repository.dart';
import '../../leccions/widgets/leccion_da_semana.dart';
import '../../../core/brand/lua_valeria.dart';
import '../../../data/models/leccion_model.dart';
import '../../criancas/xogo_lua.dart';
import '../../familias/widgets/learn_duolingo.dart';
import '../../planificador/views/dinamicas_screen.dart';
import '../../steam/widgets/steam_no_calendario.dart';
import '../../estimulacion/widgets/entrada_estimulacion.dart';
import '../../../core/curriculum/escenas.dart';
import '../../familias/widgets/escena_da_semana_card.dart';
import '../../leccions/widgets/escena_leccion.dart';
import '../nomes_docentes.dart';
import '../widgets/hoxe_na_aula.dart'
    show DiaQueToca, ProxeccionDoCurso, formatarMiles;

/// «Hoxe», la portada de la docente: la lección de la semana (P11), la misma
/// que ven las familias, y la sesión de 45 minutos.
///
/// Debajo, como material complementario: la asamblea diaria con sus cuatro
/// fases y su botón, las palabras del banco, el plan del mes, el cuento, la
/// dinámica del día y, si toca, la ciencia.
class HoxeDocentesScreen extends StatefulWidget {
  const HoxeDocentesScreen({
    super.key,
    required this.repository,
    required this.language,
    required this.onLanguageChanged,
    required this.cursoId,
    required this.onCambiarCurso,
    this.audioService,
    this.agora,
    this.premios,
    this.calendario,
  });

  final ContentRepository repository;
  final AppLanguage language;
  final ValueChanged<AppLanguage> onLanguageChanged;
  final String cursoId;
  final ValueChanged<String> onCambiarCurso;
  final OfflineAudioService? audioService;
  final DateTime? agora;

  /// Para que la asamblea, al rematarla, cuente en los premios y en el
  /// calendario del aula (M4.3).
  final PremiosRepository? premios;
  final CalendarioStore? calendario;

  @override
  State<HoxeDocentesScreen> createState() => _HoxeDocentesScreenState();
}

class _HoxeDocentesScreenState extends State<HoxeDocentesScreen> {
  late DiaQueToca _toca = DiaQueToca.para(agora: widget.agora, aula: true);

  /// O-20261201-2: la lección de la semana (en 0-2, el proyecto del mes),
  /// plegada dentro del tercer botón grande.
  Cuento? _conto;
  DinamicaPedagogica? _dinamica;
  SteamUnit? _steam;

  /// La sesión de ciencia del curso, toque hoy o no: los demás días se dice
  /// cuándo toca, para que la docente la prepare.
  SteamUnit? _steamDoCurso;

  static const _diasClave = ['luns', 'martes', 'mercores', 'xoves', 'venres'];

  static const _semana = <LocalizedString>[
    LocalizedString(gl: 'Luns', es: 'Lunes'),
    LocalizedString(gl: 'Martes', es: 'Martes'),
    LocalizedString(gl: 'Mércores', es: 'Miércoles'),
    LocalizedString(gl: 'Xoves', es: 'Jueves'),
    LocalizedString(gl: 'Venres', es: 'Viernes'),
    LocalizedString(gl: 'Sábado', es: 'Sábado'),
    LocalizedString(gl: 'Domingo', es: 'Domingo'),
  ];

  @override
  void initState() {
    super.initState();
    _cargar();
  }

  @override
  void didUpdateWidget(covariant HoxeDocentesScreen oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.cursoId != widget.cursoId) _cargar();
  }

  /// Cada cosa llega por su lado: la asamblea no espera al cuento.
  void _cargar() {
    _toca = DiaQueToca.para(agora: widget.agora, aula: true);
    final curso = widget.cursoId;
    final repo = widget.repository;
    bool vixente() => mounted && curso == widget.cursoId;
    // Sin setState: se llama desde initState y didUpdateWidget, y en los dos
    // casos el build viene detrás.
    _conto = null;
    _steam = null;
    _steamDoCurso = null;

    repo.loadCuentos(cursoId: curso, mesNumero: _toca.mesDoCurso).then((cs) {
      if (!vixente()) return;
      final daSemana =
          cs.where((c) => c.semanaSugerida == _toca.dia.semana).toList();
      Cuento? conto;
      for (final c in daSemana) {
        if (c.levaPalabras) {
          conto = c;
          break;
        }
      }
      setState(
          () => _conto = conto ?? (daSemana.isEmpty ? null : daSemana.first));
    });
    repo.loadDinamicas().then((ds) {
      if (!mounted) return;
      final clave = _diasClave[_toca.dia.dia - 1];
      DinamicaPedagogica? dinamica;
      for (final d in ds) {
        if (d.diaSemana == clave) {
          dinamica = d;
          break;
        }
      }
      setState(() => _dinamica = dinamica);
    });
    if (repo.programaTprSync == null) {
      repo.loadProgramaTpr().then((_) {
        if (mounted) setState(() {});
      });
    }
    // M3.10: el núcleo del mes va delante de las cinco del día. La unidad y
    // el registro que lo resuelve, cada uno por su lado.
    if (repo.unidadeDoMesSync(curso, _toca.dia.mesCalendario) == null) {
      repo.loadUnidadeDoMes(curso, _toca.dia.mesCalendario).then((_) {
        if (vixente()) setState(() {});
      });
    }
    if (repo.rexistroFrasesSync == null) {
      repo.loadRexistroFrases().then((_) {
        if (mounted) setState(() {});
      });
    }
    repo.loadSteamUnits().then((_) {
      if (!vixente()) return;
      setState(() {
        _steam = steamDoDiaDoCurso(repo, curso, _toca.dia);
        _steamDoCurso = repo.steamUnits
            .where((u) => u.estadio == curso && u.diaNoCalendario != null)
            .firstOrNull;
      });
    });
  }

  GrupoDaAsemblea? get _grupo {
    for (final g
        in gruposDaAsembleaDoDia(widget.repository, _toca.dia.mesCalendario)) {
      if (cursoTprDoGrupo[g.clave] == widget.cursoId && g.disponible) return g;
    }
    return null;
  }

  String _data(AppLanguage lang) {
    final d = widget.agora ?? DateTime.now();
    final mes = nomeDoMes[d.month]?.resolve(lang).toLowerCase() ?? '';
    return '${_semana[d.weekday - 1].resolve(lang)}, ${d.day} de $mes';
  }

  String _titulo(AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    if (_toca.prevista) {
      return isGl ? 'Para empezar en setembro' : 'Para empezar en septiembre';
    }
    return isGl ? 'A lección desta semana' : 'La lección de esta semana';
  }

  void _comezar(GrupoDaAsemblea grupo) {
    abrirAsembleaDoDia(
      context,
      repo: widget.repository,
      grupo: grupo,
      mesCalendario: _toca.dia.mesCalendario,
      semana: _toca.dia.semana,
      dia: _toca.dia.dia,
      language: widget.language,
      audioService: widget.audioService,
      premios: widget.premios,
      calendario: widget.calendario,
    );
  }

  void _abrirConto(Cuento conto) {
    Navigator.of(context).push(
      RutaLua(
        de: context,
        builder: (_) => CuentoViewerScreen(
          cuento: conto,
          language: widget.language,
          onLanguageChanged: widget.onLanguageChanged,
          audioService: widget.audioService,
          semanaTpr: switch (conto.semanaSugerida) {
            final semana? => widget.repository
                .cursoTprSync(conto.cursoId)
                ?.semanaPorOrden(conto.mesNumero, semana),
            null => null,
          },
          dia: _toca.eHoxe ? _toca.dia.dia : null,
        ),
      ),
    );
  }

  void _abrirSteam(SteamUnit unidade) => abrirSesionSteam(
        context,
        unidade: unidade,
        audiencia: SteamAudiencia.aula,
        language: widget.language,
        audioService: widget.audioService,
        onLanguageChanged: widget.onLanguageChanged,
      );

  /// «Toca o mércores da semana 2 de novembro», o «Foi…» si ya pasó este
  /// curso. El día que toca no se llega aquí: sale la sesión entera.
  String _candoToca(SteamDiaNoCalendario d, AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    final hoxe = (_toca.mesDoCurso, _toca.dia.semana, _toca.dia.dia);
    final pasou = hoxe.$1 > d.mes ||
        (hoxe.$1 == d.mes &&
            (hoxe.$2 > d.semana || (hoxe.$2 == d.semana && hoxe.$3 > d.dia)));
    final dia = _semana[d.dia - 1].resolve(lang).toLowerCase();
    final mesCalendario = d.mes <= 4 ? d.mes + 8 : d.mes - 4;
    final mes = nomeDoMes[mesCalendario]?.resolve(lang).toLowerCase() ?? '';
    if (isGl) {
      return '${pasou ? 'Foi' : 'Toca'} o $dia da semana ${d.semana} de $mes';
    }
    return '${pasou ? 'Fue' : 'Toca'} el $dia de la semana ${d.semana} de $mes';
  }

  void _verPalabras(ProgramaTpr programa) {
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.white,
      shape: const RoundedRectangleBorder(
        borderRadius: BorderRadius.vertical(top: Radius.circular(24)),
      ),
      builder: (sheetContext) => DraggableScrollableSheet(
        expand: false,
        initialChildSize: 0.85,
        maxChildSize: 0.95,
        minChildSize: 0.5,
        builder: (context, scrollController) => ProxeccionDoCurso(
          programa: programa,
          language: widget.language,
          scrollController: scrollController,
          onPechar: () => Navigator.of(sheetContext).pop(),
        ),
      ),
    );
  }

  /// O-20261221-3: abre el contenido de una tarjeta de Hoy en su pantalla.
  void _abrirTarxeta(
    String id,
    String Function(AppLanguage) titulo,
    Widget Function(
      BuildContext context,
      AppLanguage lang,
      ValueChanged<AppLanguage> onLanguageChanged,
    ) corpo,
  ) {
    abrirPantallaTarxeta(
      context,
      id: id,
      titulo: titulo,
      language: widget.language,
      onLanguageChanged: widget.onLanguageChanged,
      corpo: corpo,
      escoitar: widget.calendario,
    ).then((_) => mounted ? setState(() {}) : null);
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final programa = widget.repository.programaTprSync;
    final curso = programa?.curso(widget.cursoId);
    final escenaAula = widget.cursoId == 'curso_0_2'
        ? null
        : EscenasRepositorio.sync(widget.cursoId)
            ?.da(_toca.dia.mesCalendario, _toca.dia.semana);
    final plan = curso?.planDoDia(
        _toca.dia.mesCalendario, _toca.dia.semana, _toca.dia.dia);
    final grupo = _grupo;
    final unidade = widget.repository
        .unidadeDoMesSync(widget.cursoId, _toca.dia.mesCalendario);
    final nucleo = unidade == null
        ? const <PezaDaUnidade>[]
        : widget.repository.nucleoSync(unidade);

    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: NomesDocentes.hoxe.resolve(lang),
        language: lang,
        onLanguageChanged: widget.onLanguageChanged,
      ),
      body: SafeArea(
        child: ListView(
          key: const Key('hoxe_docentes'),
          padding: EdgeInsets.fromLTRB(
            16 +
                ((MediaQuery.sizeOf(context).width - 640) / 2)
                    .clamp(0.0, double.infinity),
            14,
            16 +
                ((MediaQuery.sizeOf(context).width - 640) / 2)
                    .clamp(0.0, double.infinity),
            28,
          ),
          children: [
            // O-20261101-1: la edad, la fecha y el título en una fila.
            // Con letra normal, en una fila; con letra grande, el título
            // baja debajo del selector en vez de estrecharse.
            Builder(builder: (context) {
              final grande = MediaQuery.textScalerOf(context).scale(1) > 1.3;
              final selector = SelectorIdade(
                cursoId: widget.cursoId,
                language: lang,
                onCambiar: widget.onCambiarCurso,
                paraAula: true,
              );
              final titulo = Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    _data(lang).toUpperCase(),
                    key: const Key('hoxe_aula_data'),
                    style: const TextStyle(
                      fontSize: 12,
                      fontWeight: FontWeight.w800,
                      letterSpacing: 0.6,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                  Semantics(
                    header: true,
                    child: Text(
                      _titulo(lang),
                      key: const Key('hoxe_aula_titulo'),
                      style: const TextStyle(
                        fontSize: 17,
                        fontWeight: FontWeight.w800,
                        color: AppTheme.textPrimary,
                        height: 1.2,
                      ),
                    ),
                  ),
                ],
              );
              return grande
                  ? Wrap(
                      spacing: 12,
                      runSpacing: 6,
                      crossAxisAlignment: WrapCrossAlignment.center,
                      children: [selector, titulo],
                    )
                  : Row(children: [
                      selector,
                      const SizedBox(width: 12),
                      Expanded(child: titulo),
                    ]);
            }),
            // O-20261120-1 (F-20261120-2): la estimulación del lenguaje y el
            // pensamiento, arriba y a la vista, no al final de la sesión.
            const SizedBox(height: 6),
            EntradaEstimulacionCard(
              cursoId: widget.cursoId,
              mesCalendario: _toca.dia.mesCalendario,
              language: lang,
              onLanguageChanged: widget.onLanguageChanged,
              audioService: widget.audioService,
              enAula: true,
              onCambiarCurso: widget.onCambiarCurso,
              compacta: true,
            ),
            // O-20261201-2 (lotes 1 y 2 elegidos por Frank): como en casa, el
            // camino de los cinco días con Lúa arriba, en todas las edades
            // (también en 0-2). Debajo, solo tres botones grandes; la lección
            // de la semana (en 0-2, el proyecto del mes) va plegada dentro del
            // tercero, entera. Antes (O-20261119-7) en 0-2 iba el proyecto
            // primero y el camino debajo.
            const SizedBox(height: 10),
            _CaminoDoAula(
              cursoId: widget.cursoId,
              toca: _toca,
              language: lang,
              audioService: widget.audioService,
              agora: widget.agora,
            ),
            // O-20261221-3: debajo del camino, todo lo demás en tarjetas
            // cortas que abren su contenido entero o su pantalla.
            const SizedBox(height: 14),
            MosaicoTarxetas(
              tarxetas: [
                if (escenaAula case final escena?)
                  TarxetaHoxe(
                    id: 'escena',
                    icono: Icons.landscape_rounded,
                    titulo:
                        isGl ? 'A escena da semana' : 'La escena de la semana',
                    linea: escena.tema.resolve(lang),
                    onTap: () => _abrirTarxeta(
                      'escena',
                      (l) => l == AppLanguage.gl
                          ? 'A escena da semana'
                          : 'La escena de la semana',
                      (context, l, _) => EscenaDaSemanaCard(
                        key: const Key('hoxe_aula_escena'),
                        escena: escena,
                        language: l,
                        audioService: widget.audioService,
                        conPreguntas: true,
                      ),
                    ),
                  ),
                TarxetaHoxe(
                  id: 'sesion45',
                  icono: Icons.schedule_rounded,
                  titulo: NomesDocentes.botonSesion45.resolve(lang),
                  linea: NomesDocentes.botonSesion45Di.resolve(lang),
                  onTap: () => Navigator.of(context).push(RutaLua(
                    de: context,
                    builder: (_) => Sesion45Screen(
                      repository: widget.repository,
                      cursoId: widget.cursoId,
                      mesCalendario: _toca.dia.mesCalendario,
                      segundoCiclo: !widget.cursoId.startsWith('curso_0_2') &&
                          !widget.cursoId.startsWith('curso_2_3'),
                      language: lang,
                      onLanguageChanged: widget.onLanguageChanged,
                      audioService: widget.audioService,
                    ),
                  )),
                ),
                TarxetaHoxe(
                  id: 'asemblea',
                  icono: Icons.groups_rounded,
                  titulo: NomesDocentes.botonAsemblea.resolve(lang),
                  linea: grupo != null
                      ? NomesDocentes.botonAsembleaDi.resolve(lang)
                      : (isGl
                          ? 'Este mes non ten asemblea escrita para este grupo.'
                          : 'Este mes no tiene asamblea escrita para este grupo.'),
                  onTap: () => _abrirTarxeta(
                    'asemblea',
                    (l) => NomesDocentes.botonAsemblea.resolve(l),
                    (context, l, _) => grupo != null
                        ? _TarxetaAsemblea(
                            grupo: grupo,
                            repository: widget.repository,
                            toca: _toca,
                            language: l,
                            onComezar: () => _comezar(grupo),
                          )
                        : Container(
                            key: const Key('hoxe_aula_sen_asemblea'),
                            padding: const EdgeInsets.all(18),
                            decoration: BoxDecoration(
                              color: Colors.white,
                              borderRadius: BorderRadius.circular(20),
                              border: Border.all(color: AppTheme.border),
                            ),
                            child: Text(
                              l == AppLanguage.gl
                                  ? 'Este mes non ten asemblea escrita para este grupo.'
                                  : 'Este mes no tiene asamblea escrita para este grupo.',
                              style: const TextStyle(
                                fontSize: 15.5,
                                color: AppTheme.textSecondary,
                              ),
                            ),
                          ),
                  ),
                ),
                TarxetaHoxe(
                  id: 'leccion',
                  icono: Icons.menu_book_rounded,
                  titulo: (widget.cursoId == 'curso_0_2'
                          ? NomesDocentes.botonProxecto
                          : NomesDocentes.botonLeccion)
                      .resolve(lang),
                  linea: (widget.cursoId == 'curso_0_2'
                          ? NomesDocentes.botonProxectoDi
                          : NomesDocentes.botonLeccionDi)
                      .resolve(lang),
                  onTap: () => _abrirTarxeta(
                    'leccion',
                    (l) => (widget.cursoId == 'curso_0_2'
                            ? NomesDocentes.botonProxecto
                            : NomesDocentes.botonLeccion)
                        .resolve(l),
                    (context, l, _) => LeccionDaSemanaCargada(
                      // La escena ya va a la vista, encima (O-20261217-2).
                      conEscena: false,
                      cursoId: widget.cursoId,
                      mesCalendario: _toca.dia.mesCalendario,
                      semana: _toca.dia.semana,
                      dia: _toca.dia.dia,
                      language: l,
                      audioService: widget.audioService,
                      enAula: true,
                    ),
                  ),
                ),
                if (plan != null && curso != null && programa != null)
                  TarxetaHoxe(
                    id: 'palabras',
                    icono: Icons.record_voice_over_rounded,
                    titulo:
                        isGl ? 'As palabras de hoxe' : 'Las palabras de hoy',
                    linea: isGl
                        ? 'O núcleo do mes e as de hoxe, coa súa voz.'
                        : 'El núcleo del mes y las de hoy, con su voz.',
                    onTap: () => _abrirTarxeta(
                      'palabras',
                      (l) => l == AppLanguage.gl
                          ? 'As palabras de hoxe'
                          : 'Las palabras de hoy',
                      (context, l, _) {
                        final gl = l == AppLanguage.gl;
                        final tituloPalabrasCard =
                            gl ? 'PALABRAS DE HOXE' : 'PALABRAS DE HOY';
                        return Card(
                          key: const Key('hoxe_aula_palabras'),
                          margin: EdgeInsets.zero,
                          child: Padding(
                            padding: const EdgeInsets.fromLTRB(16, 16, 16, 8),
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.stretch,
                              children: [
                                // M3.10 (D1): el núcleo del mes delante; las cinco
                                // del día, plegadas debajo, para que la tarjeta no
                                // crezca. Sin núcleo leído, la tarjeta de siempre.
                                if (nucleo.isNotEmpty &&
                                    widget.cursoId != 'curso_0_2') ...[
                                  NucleoDeHoxe(
                                    nucleo: nucleo,
                                    language: l,
                                    audioService: widget.audioService,
                                  ),
                                  const SizedBox(height: 10),
                                  PalabrasDoDiaPlegadas(
                                    titulo: tituloPalabrasCard,
                                    language: l,
                                    child: widget.cursoId == 'curso_0_2'
                                        ? PalabrasProxecto02(
                                            mesCalendario:
                                                _toca.dia.mesCalendario,
                                            semana: _toca.dia.semana,
                                            language: l,
                                            audioService: widget.audioService,
                                          )
                                        : escenaAula != null
                                            ? PalabrasEscenaSemana(
                                                escena: escenaAula,
                                                language: l,
                                                audioService:
                                                    widget.audioService,
                                              )
                                            : PalabrasDoDia(
                                                plan: plan,
                                                modeloDoDia: curso.modelo
                                                    .dia(_toca.dia.dia),
                                                semana: curso.semana(
                                                    _toca.dia.mesCalendario,
                                                    _toca.dia.semana),
                                                language: l,
                                                audioService:
                                                    widget.audioService,
                                                detalle: false,
                                              ),
                                  ),
                                ] else ...[
                                  Text(
                                    tituloPalabrasCard,
                                    style: const TextStyle(
                                      fontSize: 12.5,
                                      fontWeight: FontWeight.w800,
                                      letterSpacing: 0.8,
                                      color: AppTheme.textSecondary,
                                    ),
                                  ),
                                  const SizedBox(height: 6),
                                  if (widget.cursoId == 'curso_0_2')
                                    PalabrasProxecto02(
                                      mesCalendario: _toca.dia.mesCalendario,
                                      semana: _toca.dia.semana,
                                      language: l,
                                      audioService: widget.audioService,
                                    )
                                  else if (escenaAula != null)
                                    PalabrasEscenaSemana(
                                      escena: escenaAula,
                                      language: l,
                                      audioService: widget.audioService,
                                    )
                                  else
                                    PalabrasDoDia(
                                      plan: plan,
                                      modeloDoDia:
                                          curso.modelo.dia(_toca.dia.dia),
                                      semana: curso.semana(
                                          _toca.dia.mesCalendario,
                                          _toca.dia.semana),
                                      language: l,
                                      audioService: widget.audioService,
                                      detalle: false,
                                    ),
                                ],
                                Align(
                                  alignment: Alignment.centerLeft,
                                  child: TextButton(
                                    key: const Key(
                                        'boton_ver_palabras_do_curso'),
                                    onPressed: () => _verPalabras(programa),
                                    child: Text(gl
                                        ? 'Ver as ${formatarMiles(programa.totalPalabras)} palabras'
                                        : 'Ver las ${formatarMiles(programa.totalPalabras)} palabras'),
                                  ),
                                ),
                              ],
                            ),
                          ),
                        );
                      },
                    ),
                  ),
                TarxetaHoxe(
                  id: 'mes',
                  icono: Icons.calendar_month_rounded,
                  titulo: isGl ? 'O mes' : 'El mes',
                  linea: isGl
                      ? 'O que se traballa este mes e os seus pasos.'
                      : 'Lo que se trabaja este mes y sus pasos.',
                  onTap: () => _abrirTarxeta(
                    'mes',
                    (l) => l == AppLanguage.gl ? 'O mes' : 'El mes',
                    (context, l, _) => Column(
                      crossAxisAlignment: CrossAxisAlignment.stretch,
                      children: [
                        TarxetaCurricular(
                          cursoId: widget.cursoId,
                          mesCalendario: _toca.dia.mesCalendario,
                          language: l,
                          audioService: widget.audioService,
                          conAccesos: false,
                        ),
                        PasosDoMes(
                          cursoId: widget.cursoId,
                          mesCalendario: _toca.dia.mesCalendario,
                          semana: _toca.dia.semana,
                          language: l,
                          audioService: widget.audioService,
                        )
                      ],
                    ),
                  ),
                ),
                if (_conto case final conto?)
                  TarxetaHoxe(
                    id: 'conto',
                    icono: Icons.auto_stories_rounded,
                    titulo: isGl
                        ? 'O conto longo da semana'
                        : 'El cuento largo de la semana',
                    linea: conto.titulo.resolve(lang),
                    onTap: () => _abrirConto(conto),
                  ),
                if (_dinamica case final d?)
                  TarxetaHoxe(
                    id: 'dinamica',
                    icono: Icons.directions_run_rounded,
                    titulo: isGl
                        ? 'Dinámica · ${d.duracionMinutos} min'
                        : 'Dinámica · ${d.duracionMinutos} min',
                    linea: d.titulo.resolve(lang),
                    onTap: () => Navigator.of(context).push(
                      RutaLua(
                        de: context,
                        builder: (_) => DinamicasScreen(
                          repository: widget.repository,
                          audioService: widget.audioService,
                          initialLanguage: lang,
                          onLanguageChanged: widget.onLanguageChanged,
                        ),
                      ),
                    ),
                  ),
                if (_steam case final steam?)
                  TarxetaHoxe(
                    id: 'steam',
                    icono: Icons.science_rounded,
                    titulo: isGl
                        ? 'A sesión STEAM de hoxe'
                        : 'La sesión STEAM de hoy',
                    linea: steam.titulo.resolve(lang),
                    onTap: () => _abrirSteam(steam),
                  )
                else if (_steamDoCurso case final steam?)
                  TarxetaHoxe(
                    id: 'steam',
                    icono: Icons.science_rounded,
                    titulo:
                        isGl ? 'Ciencia coas mans' : 'Ciencia con las manos',
                    linea: _candoToca(steam.diaNoCalendario!, lang),
                    onTap: () => _abrirSteam(steam),
                  ),
                if (widget.calendario case final cal?)
                  TarxetaHoxe(
                    id: 'practica',
                    icono: Icons.checklist_rounded,
                    titulo: 'Lista de práctica',
                    linea: isGl
                        ? 'O que fixestes e o que queda.'
                        : 'Lo que habéis hecho y lo que queda.',
                    onTap: () => _abrirTarxeta(
                      'practica',
                      (_) => 'Lista de práctica',
                      (context, l, _) => ListaDePracticaCard(
                        store: cal,
                        perfil: 'aula',
                        dia: widget.agora ?? DateTime.now(),
                        language: l,
                      ),
                    ),
                  ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}

/// La asamblea del día: su centro de interés, las cuatro fases con sus
/// minutos y un solo botón. La única tarjeta con sombra del portal.
class _TarxetaAsemblea extends StatelessWidget {
  const _TarxetaAsemblea({
    required this.grupo,
    required this.repository,
    required this.toca,
    required this.language,
    required this.onComezar,
  });

  final GrupoDaAsemblea grupo;
  final ContentRepository repository;
  final DiaQueToca toca;
  final AppLanguage language;
  final VoidCallback onComezar;

  static const _nomeCurto = {
    TipoFaseAsamblea.aperturaSaudo: LocalizedString(gl: 'Saúdo', es: 'Saludo'),
    TipoFaseAsamblea.movementRhythmFocus:
        LocalizedString(gl: 'Enfoque', es: 'Enfoque'),
    TipoFaseAsamblea.coreTprChallenge: LocalizedString(gl: 'TPR', es: 'TPR'),
    TipoFaseAsamblea.calmaTransicion: LocalizedString(gl: 'Calma', es: 'Calma'),
  };

  static String _minutos(int s) =>
      '${s ~/ 60}:${(s % 60).toString().padLeft(2, '0')}';

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final base = grupo.primeiro?.fases ?? grupo.segundo?.fases ?? const [];
    final dia = repository
        .getProgresionSync(grupo.claveProgresion)
        ?.dia(toca.dia.semana, toca.dia.dia);
    final fases = dia?.aplicarA(base) ?? base;
    final total = fases.fold<int>(0, (s, f) => s + f.duracionSegundos);
    final minutos = (total / 60).round();
    final tema = (grupo.primeiro?.centroInteres ?? grupo.segundo?.centroInteres)
            ?.resolve(language) ??
        '';
    final mes = nomeDoMes[toca.dia.mesCalendario]?.resolve(language) ?? '';

    return Container(
      key: const Key('hoxe_aula_asemblea'),
      decoration: BoxDecoration(
        color: AppTheme.campoMenta,
        borderRadius: BorderRadius.circular(28),
      ),
      padding: const EdgeInsets.fromLTRB(18, 16, 18, 18),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            '${grupo.etiqueta.resolve(language)} · ${mes.toLowerCase()} · '
                    'semana ${toca.dia.semana} · $minutos min'
                .toUpperCase(),
            key: const Key('hoxe_aula_rotulo'),
            style: const TextStyle(
              fontSize: 12.5,
              fontWeight: FontWeight.w800,
              letterSpacing: 0.8,
              color: AppTheme.tinta,
            ),
          ),
          const SizedBox(height: 6),
          Text(
            tema,
            key: const Key('hoxe_aula_tema'),
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 29,
              fontWeight: FontWeight.w600,
              color: AppTheme.tinta,
              height: 1.08,
            ),
          ),
          const SizedBox(height: 14),
          // Las cuatro fases, con sus minutos: de un vistazo se ve cuánto
          // dura y en qué orden va.
          Row(
            key: const Key('hoxe_aula_fases'),
            children: [
              for (final (i, f) in fases.indexed) ...[
                if (i > 0) const SizedBox(width: 6),
                Expanded(
                  child: Container(
                    padding:
                        const EdgeInsets.symmetric(vertical: 8, horizontal: 4),
                    decoration: BoxDecoration(
                      color: Colors.white,
                      borderRadius: BorderRadius.circular(16),
                    ),
                    child: Column(
                      children: [
                        Text(
                          (_nomeCurto[f.tipo] ?? f.titulo).resolve(language),
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(
                            fontSize: 13,
                            fontWeight: FontWeight.w800,
                            color: context.acento,
                          ),
                        ),
                        const SizedBox(height: 2),
                        Text(
                          _minutos(f.duracionSegundos),
                          style: const TextStyle(
                            fontSize: 13,
                            fontWeight: FontWeight.w700,
                            color: AppTheme.textSecondary,
                            fontFeatures: [FontFeature.tabularFigures()],
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ],
          ),
          const SizedBox(height: 16),
          SizedBox(
            height: 52,
            child: ElevatedButton.icon(
              key: const Key('boton_asemblea_de_hoxe'),
              onPressed: onComezar,
              icon: const Icon(Icons.play_arrow_rounded, size: 24),
              label: Text(
                isGl ? 'Comezar a asemblea' : 'Comenzar la asamblea',
                style: const TextStyle(
                  fontSize: 16,
                  fontWeight: FontWeight.w800,
                ),
              ),
              style: ElevatedButton.styleFrom(
                padding: const EdgeInsets.symmetric(horizontal: 16),
              ),
            ),
          ),
        ],
      ),
    );
  }
}

/// O-20261119-7 (Frank: «quiero el Modo Aula como camino con banner, igual
/// que el de casa»): la caja verde de la unidad y los cinco días en zigzag,
/// con Lúa al lado. El día de hoy abre la lección paso a paso, como en casa;
/// en el aula no se registra a ningún niño, así que no da premios.
class _CaminoDoAula extends StatelessWidget {
  final String cursoId;
  final DiaQueToca toca;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final DateTime? agora;
  const _CaminoDoAula({
    required this.cursoId,
    required this.toca,
    required this.language,
    required this.audioService,
    required this.agora,
  });

  static const _dias = <LocalizedString>[
    LocalizedString(gl: 'Luns', es: 'Lunes'),
    LocalizedString(gl: 'Martes', es: 'Martes'),
    LocalizedString(gl: 'Mércores', es: 'Miércoles'),
    LocalizedString(gl: 'Xoves', es: 'Jueves'),
    LocalizedString(gl: 'Venres', es: 'Viernes'),
  ];

  @override
  Widget build(BuildContext context) => FutureBuilder<Leccions?>(
        future:
            Leccions.cargar().then<Leccions?>((l) => l, onError: (_) => null),
        builder: (context, snap) {
          final da =
              snap.data?.da(cursoId, toca.dia.mesCalendario, toca.dia.semana);
          if (da == null) return const SizedBox.shrink();
          final (u, lec) = da;
          final lang = language;
          // O-20261217-2: el camino del aula abre la escena de la semana,
          // como el de casa (O-20261217-1).
          final escena = EscenasRepositorio.sync(cursoId)
              ?.da(toca.dia.mesCalendario, toca.dia.semana);
          final escenaBanner = cursoId == 'curso_0_2' ? null : escena;
          final actual = toca.prevista
              ? 0
              : toca.finDeSemana
                  ? 4
                  : toca.dia.dia - 1;
          void abrir(int i) {
            if (i > actual) {
              ScaffoldMessenger.of(context)
                ..hideCurrentSnackBar()
                ..showSnackBar(SnackBar(
                  key: const Key('aula_aviso_futuro'),
                  content: Text(lang == AppLanguage.gl
                      ? 'Este día ábrese o ${_dias[i].gl.toLowerCase()}'
                      : 'Este día se abre el ${_dias[i].es.toLowerCase()}'),
                ));
              return;
            }
            abrirLeccionDuolingo(context,
                leccion: lec,
                dia: i + 1,
                language: lang,
                semana: '$cursoId/${toca.dia.mesCalendario}/${toca.dia.semana}',
                cursoId: cursoId,
                mesCalendario: toca.dia.mesCalendario,
                semanaN: toca.dia.semana,
                audioService: audioService,
                escena: escena,
                agora: agora);
          }

          return Column(
            key: const Key('aula_camino'),
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              BannerUnidade(
                campo: AppTheme.campoDeCurso(cursoId),
                titulo:
                    escenaBanner?.tema.resolve(lang) ?? u.titulo.resolve(lang),
                descricion: escenaBanner?.steam?.resolve(lang) ??
                    u.steam?.resolve(lang) ??
                    '',
                continuar: 'Continuar',
                onContinuar: () => abrir(actual),
              ),
              CaminoNodos(
                etiquetas: [for (final d in _dias) d.resolve(lang)],
                actual: actual,
                feitoHoxe: false,
                empezar: 'Empezar',
                onNodo: abrir,
                language: lang,
                audioService: audioService,
                lua: FutureBuilder<CatalogoLua>(
                  future: CatalogoLua.cargar(),
                  initialData: CatalogoLua.lido,
                  builder: (context, cat) {
                    final ini = cat.data?.deInicio ?? const {};
                    return LuaValeria(
                        key: const Key('aula_lua'),
                        ancho: 112,
                        cabeza: ini['head'],
                        pescozo: ini['neck']);
                  },
                ),
              ),
            ],
          );
        },
      );
}
