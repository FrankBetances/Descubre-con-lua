import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart' show ScrollCacheExtent;

import '../../formacion/widgets/lista_de_practica.dart';
import '../../juega/widgets/pasos_do_dia.dart';
import '../../juega/widgets/tarxeta_curricular.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../criancas/xogo_lua.dart' show CatalogoLua;
import '../../../core/curriculum/escenas.dart';
import '../../../core/curriculum/planificador_franxas.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/localization/significados.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/curriculum/tpr_importance_repetition_engine.dart';
import '../../../core/storage/ability_rating_store.dart';
import '../../../core/storage/calendario_store.dart';
import '../../../core/theme/app_theme.dart';
import '../../rutinas/widgets/daily_micro_capsules_planner.dart';
import '../../../data/models/fsrs_card_model.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../core/widgets/celebracion_xuntos.dart';
import '../../../core/widgets/mosaico_tarxetas.dart';
import '../../../core/widgets/movimiento.dart';
import '../../../core/widgets/toca_e_celebra.dart';
import '../../../data/models/calendario_model.dart';
import '../../../data/models/cuento_model.dart';
import '../../../data/models/dia_calendario_dual_model.dart';
import '../../../data/models/guia_dias_model.dart';
import '../../../data/models/ponte_ao_dia_model.dart';
import '../../../data/models/rexistro_frases_model.dart';
import '../../../data/models/steam_do_mes_model.dart';
import '../../../data/models/steam_model.dart';
import '../../../data/models/tpr_curriculum_scheduler.dart';
import '../../../data/models/word_item_model.dart';
import '../../../data/models/phonetic_viseme_lexicon.dart';
import '../../../data/repositories/content_repository.dart';
import '../../aprender/views/aprender_xogando_screen.dart';
import '../../calendario/widgets/nucleo_de_hoxe.dart';
import '../../calendario/widgets/palabras_do_dia.dart';
import '../../cuentos/views/cuento_viewer_screen.dart';
import '../../cuentos/views/microcuento_screen.dart' show ModoMicrocuento;
import '../../cuentos/widgets/boton_microcuento.dart';
import '../../docentes/widgets/hoxe_na_aula.dart';
import '../../juega/widgets/aula_ciclo_panel.dart' show nomeDoMes;
import '../../leccions/widgets/leccion_da_semana.dart';
import '../../criancas/crianza_da_casa.dart';
import '../../criancas/marcar_palabras_screen.dart';
import '../../criancas/textos_rexistro.dart';
import '../../criancas/criancas_store.dart';
import '../../criancas/escaleira_entrada.dart';
import '../../criancas/proba_entrada.dart';
import '../../criancas/proba_entrada_screen.dart';
import '../../criancas/reto_irmans.dart';
import '../../criancas/tarxeta_lua.dart';
import '../widgets/learn_duolingo.dart';
import '../widgets/pasos_da_guia.dart';
import '../../leccions/widgets/escena_leccion.dart';
import '../../leccions/widgets/proxecto_0_2.dart';
import '../../../core/brand/lua_valeria.dart';
import '../../../data/models/leccion_model.dart';
import '../../steam/widgets/steam_no_calendario.dart';
import '../nomes_familias.dart';
import '../widgets/escena_da_semana_card.dart';
import '../widgets/reto_da_semana.dart';
import '../widgets/selector_idade.dart';
import '../../estimulacion/widgets/entrada_estimulacion.dart';
import 'codigo_da_escola_screen.dart';
import 'ponte_ao_dia_screen.dart';
import 'xogo_de_hoxe_screen.dart';

/// «Hoxe», la portada de casa: la lección de la semana (P11), y debajo, como
/// material complementario, el juego de tres minutos, las palabras del día,
/// el reto del mes y el cuento.
class HoxeFamiliasScreen extends StatefulWidget {
  const HoxeFamiliasScreen({
    super.key,
    required this.repository,
    required this.store,
    required this.language,
    required this.onLanguageChanged,
    required this.cursoId,
    required this.onCambiarCurso,
    this.audioService,
    this.abilityStore,
    this.agora,
  });

  final ContentRepository repository;
  final CalendarioStore store;
  final AppLanguage language;
  final ValueChanged<AppLanguage> onLanguageChanged;
  final String cursoId;
  final ValueChanged<String> onCambiarCurso;
  final OfflineAudioService? audioService;
  final AbilityRatingStore? abilityStore;

  /// Para los tests: el día que se quiere ver. Por defecto, hoy.
  final DateTime? agora;

  @override
  State<HoxeFamiliasScreen> createState() => _HoxeFamiliasScreenState();
}

class _HoxeFamiliasScreenState extends State<HoxeFamiliasScreen> {
  DiaCalendarioDual? _dia;
  Cuento? _conto;
  SteamUnit? _steam;
  Leccions? _leccions;
  bool _cargando = true;
  late final AbilityRatingStore _abilityStore =
      widget.abilityStore ?? AbilityRatingStore.crear();
  late final bool _ownsAbilityStore = widget.abilityStore == null;

  late DiaQueToca _toca = DiaQueToca.para(agora: widget.agora);

  @override
  void initState() {
    super.initState();
    if (!_abilityStore.loaded) {
      _abilityStore.cargar();
    }
    _cargar();
  }

  @override
  void dispose() {
    if (_ownsAbilityStore) {
      _abilityStore.dispose();
    }
    super.dispose();
  }

  @override
  void didUpdateWidget(covariant HoxeFamiliasScreen oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.cursoId != widget.cursoId) _cargar();
  }

  /// Cada cosa llega por su lado y se pinta en cuanto llega: el juego no
  /// espera al inglés ni al cuento. Si una lectura tarda, lo demás ya está.
  void _cargar() {
    setState(() {
      _cargando = true;
      _dia = null;
      _conto = null;
      _steam = null;
    });
    _toca = DiaQueToca.para(agora: widget.agora);
    final curso = widget.cursoId;
    if (cursosConGuia.contains(curso)) {
      if (GuiaDias.lido == null) {
        GuiaDias.cargar().then((_) {
          if (mounted) setState(() {});
        }, onError: (_) {});
      }
      if (SteamDoMes.lido == null) {
        SteamDoMes.cargar().then((_) {
          if (mounted) setState(() {});
        }, onError: (_) {});
      }
    }
    final mes = _toca.mesDoCurso;
    final repo = widget.repository;
    bool vixente() => mounted && curso == widget.cursoId;

    // O-20261216-2: la escena de la semana manda en la sesión diaria.
    if (EscenasRepositorio.sync(curso) == null) {
      EscenasRepositorio.cargar(curso).then((e) {
        if (vixente() && e != null) setState(() {});
      });
    }

    repo.loadCalendarioDias(cursoId: curso, mes: mes).then((dias) {
      if (!vixente()) return;
      DiaCalendarioDual? dia;
      for (final d in dias) {
        if (d.semanaNumero == _toca.dia.semana &&
            d.diaSemanaNumero == _toca.dia.dia) {
          dia = d;
          break;
        }
      }
      setState(() {
        _dia = dia;
        _cargando = false;
      });
    });

    repo.loadCuentos(cursoId: curso, mesNumero: mes).then((cuentos) {
      if (!vixente()) return;
      // Solo el de ESTA semana: si no hay, no se enseña otro en su lugar.
      final daSemana =
          cuentos.where((c) => c.semanaSugerida == _toca.dia.semana).toList();
      Cuento? conto;
      for (final c in daSemana) {
        if (c.levaPalabras) {
          conto = c;
          break;
        }
      }
      conto ??= daSemana.isEmpty ? null : daSemana.first;
      setState(() => _conto = conto);
    });

    // O-20261226-2: las actividades de las franjas.
    if (repo.actividadesSync(curso) == null) {
      repo.loadActividades(curso).then((a) {
        if (vixente() && a != null) setState(() {});
      });
    }

    if (repo.programaTprSync == null) {
      repo.loadProgramaTpr().then((_) {
        if (mounted) setState(() {});
      });
    }
    // M3.10: el núcleo del mes, el mismo que ve la escuela, va delante.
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

    Leccions.cargar().then<Leccions?>((l) => l, onError: (_) => null).then((l) {
      if (mounted && l != null) setState(() => _leccions = l);
    });
    if (CatalogoProbaEntrada.lido == null) {
      CatalogoProbaEntrada.cargar().then((_) {
        if (mounted) setState(() {});
      }, onError: (_) {});
    }
    if (CatalogoRetoIrmans.lido == null) {
      CatalogoRetoIrmans.cargar().then((_) {
        if (mounted) setState(() {});
      }, onError: (_) {});
    }
    if (Proxectos02.lidos == null) {
      Proxectos02.cargar().then((_) {
        if (mounted) setState(() {});
      }, onError: (_) {});
    }

    repo.loadSteamUnits().then((_) {
      if (!vixente()) return;
      setState(() => _steam = steamDoDiaDoCurso(repo, curso, _toca.dia));
    });
  }

  bool get _feitoHoxe {
    final e = widget.store.estadoParaFecha(widget.agora ?? DateTime.now());
    return e == EstadoEstimulacion.soloHogar ||
        e == EstadoEstimulacion.dobleEstimulacion;
  }

  static const _semana = <LocalizedString>[
    LocalizedString(gl: 'Luns', es: 'Lunes'),
    LocalizedString(gl: 'Martes', es: 'Martes'),
    LocalizedString(gl: 'Mércores', es: 'Miércoles'),
    LocalizedString(gl: 'Xoves', es: 'Jueves'),
    LocalizedString(gl: 'Venres', es: 'Viernes'),
    LocalizedString(gl: 'Sábado', es: 'Sábado'),
    LocalizedString(gl: 'Domingo', es: 'Domingo'),
  ];

  /// «Domingo, 4 de outubro»: la fecha de verdad, aunque se enseñe el lunes.
  String _data(AppLanguage lang) {
    final d = widget.agora ?? DateTime.now();
    final mes = nomeDoMes[d.month]?.resolve(lang).toLowerCase() ?? '';
    return '${_semana[d.weekday - 1].resolve(lang)}, ${d.day} de $mes';
  }

  /// El nombre del día que se enseña, en minúscula: «luns».
  String _diaQueToca(AppLanguage lang) =>
      _semana[_toca.dia.dia - 1].resolve(lang).toLowerCase();

  String _titulo(AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    if (_toca.prevista) {
      return isGl ? 'Para empezar en setembro' : 'Para empezar en septiembre';
    }
    return isGl ? 'A lección desta semana' : 'La lección de esta semana';
  }

  void _abrirXogo() {
    final dia = _dia;
    if (dia == null) return;
    final programa = widget.repository.programaTprSync;
    final curso = programa?.curso(widget.cursoId);
    Navigator.of(context)
        .push(
          RutaLua(
            de: context,
            builder: (_) => XogoDeHoxeScreen(
              dia: dia,
              eHoxe: _toca.eHoxe,
              nomeDoDia: _semana[_toca.dia.dia - 1],
              language: widget.language,
              onLanguageChanged: widget.onLanguageChanged,
              audioService: widget.audioService,
              store: widget.store,
              agora: widget.agora,
              plan: curso?.planDoDia(
                _toca.dia.mesCalendario,
                _toca.dia.semana,
                _toca.dia.dia,
              ),
              escena: widget.cursoId == 'curso_0_2'
                  ? null
                  : EscenasRepositorio.sync(widget.cursoId)?.da(
                      _toca.dia.mesCalendario,
                      _toca.dia.semana,
                    ),
            ),
          ),
        )
        .then((_) => mounted ? setState(() {}) : null);
  }

  void _abrirConto(Cuento conto) {
    Navigator.of(context).push(
      RutaLua(
        de: context,
        builder: (_) => CuentoViewerScreen(
          cuento: conto,
          altura: EscaleiraEntrada.alturaDasPreguntas(
              CrianzaDaCasa.maybeOf(context)?.store.activa),
          nomeNeno: CrianzaDaCasa.maybeOf(context)?.store.activa?.nome,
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

  void _abrirPonteAoDia(PonteAoDia ponte) {
    Navigator.of(context).push(
      RutaLua(
        de: context,
        builder: (_) => PonteAoDiaScreen(
          ponte: ponte,
          cursoId: widget.cursoId,
          mes: _toca.dia.mesCalendario,
          language: widget.language,
          onLanguageChanged: widget.onLanguageChanged,
          onCambiarCurso: widget.onCambiarCurso,
          audioService: widget.audioService,
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final programa = widget.repository.programaTprSync;
    final curso = programa?.curso(widget.cursoId);
    final plan = curso?.planDoDia(
      _toca.dia.mesCalendario,
      _toca.dia.semana,
      _toca.dia.dia,
    );
    // Para quen chega novo: o que dan por sabido as asembleas deste mes.
    final ponte = widget.repository.ponteAoDiaSync;
    final dadasPorSabidas =
        ponte?.doMes(widget.cursoId, _toca.dia.mesCalendario) ?? const [];

    final casa = CrianzaDaCasa.maybeOf(context);
    final criancas = casa?.store.criancas ?? const <Crianza>[];
    final nenoActivo = casa?.store.activa;
    final agora = widget.agora ?? DateTime.now();
    final proxSetembro = (casa != null && nenoActivo != null)
        ? casa.store.cursoPropostoEnSetembro(nenoActivo, agora)
        : null;

    String resumoHoxePara(Crianza c) {
      final feito = casa?.store.xogo(c.id).xogouHoxe(agora) ?? false;
      final prefixo = feito ? (lang == AppLanguage.gl ? 'Feito' : 'Hecho') : '';
      String tema = '';
      if (c.curso == 'curso_0_2') {
        tema = Proxectos02.lidos
                ?.doMes(_toca.dia.mesCalendario)
                ?.titulo
                .resolve(lang) ??
            '';
      } else {
        // O-20261217-2: de 2 a 6, el tema de la escena de la semana.
        tema = EscenasRepositorio.sync(c.curso)
                ?.da(_toca.dia.mesCalendario, _toca.dia.semana)
                ?.tema
                .resolve(lang) ??
            _leccions
                ?.da(c.curso, _toca.dia.mesCalendario, _toca.dia.semana)
                ?.$1
                .titulo
                .resolve(lang) ??
            '';
      }
      if (tema.isEmpty) {
        return prefixo.isNotEmpty
            ? prefixo
            : '${_semana[_toca.dia.dia - 1].resolve(lang)} · S${_toca.dia.semana}';
      }
      return prefixo.isNotEmpty ? '$prefixo · $tema' : tema;
    }

    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: NomesFamilias.hoxe.resolve(lang),
        language: lang,
        onLanguageChanged: widget.onLanguageChanged,
      ),
      body: SafeArea(
        child: ListView(
          key: const Key('hoxe_familias'),
          scrollCacheExtent: const ScrollCacheExtent.pixels(1200),
          padding: const EdgeInsets.fromLTRB(16, 8, 16, 28),
          children: [
            // O-20261028-4: la edad, la fecha y el título en una fila, para
            // que la lección entre en la primera pantalla.
            // Con letra normal, en una fila; con letra grande, el título
            // baja debajo del selector en vez de estrecharse.
            Builder(
              builder: (context) {
                final grande = MediaQuery.textScalerOf(context).scale(1) > 1.3;
                final selector = SelectorIdade(
                  cursoId: widget.cursoId,
                  language: lang,
                  onCambiar: widget.onCambiarCurso,
                );
                final titulo = Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      _data(lang).toUpperCase(),
                      key: const Key('hoxe_data'),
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
                        key: const Key('hoxe_titulo'),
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
                    : Row(
                        children: [
                          selector,
                          const SizedBox(width: 12),
                          Expanded(child: titulo),
                        ],
                      );
              },
            ),
            if (_toca.finDeSemana || _toca.prevista) ...[
              const SizedBox(height: 4),
              Text(
                _toca.prevista
                    ? (lang == AppLanguage.gl
                        ? 'Xullo e agosto: a primeira lección do curso.'
                        : 'Julio y agosto: la primera lección del curso.')
                    : (lang == AppLanguage.gl
                        ? 'Fin de semana: bo momento para repasala.'
                        : 'Fin de semana: buen momento para repasarla.'),
                key: const Key('hoxe_fin_de_semana'),
                style: const TextStyle(
                  fontSize: 13,
                  color: AppTheme.textSecondary,
                ),
              ),
            ],
            // P11.1: en septiembre, si por mes/año de nacimiento toca el curso
            // siguiente, la app lo propone y la persona adulta confirma.
            if (proxSetembro != null && nenoActivo != null && casa != null) ...[
              const SizedBox(height: 6),
              Container(
                key: const Key('setembro_promocion_card'),
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: context.acentoTint,
                  borderRadius: BorderRadius.circular(AppTheme.radiusCard),
                  border: Border.all(color: context.acento.withAlpha(110)),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      lang == AppLanguage.gl
                          ? 'É setembro! ${nenoActivo.nome} pasa a ${NomesFamilias.idade(proxSetembro).resolve(lang)}?'
                          : '¡Es septiembre! ¿${nenoActivo.nome} pasa a ${NomesFamilias.idade(proxSetembro).resolve(lang)}?',
                      style: const TextStyle(
                        fontSize: 14.5,
                        fontWeight: FontWeight.w800,
                        color: AppTheme.textPrimary,
                      ),
                    ),
                    const SizedBox(height: 8),
                    Row(
                      children: [
                        FilledButton(
                          key: const Key('setembro_promocion_si'),
                          onPressed: () =>
                              casa.store.responderPromocionSetembro(
                            nenoActivo.id,
                            ano: agora.year,
                            aceptar: true,
                            agora: agora,
                          ),
                          child: Text(
                            lang == AppLanguage.gl
                                ? 'Pasar a ${NomesFamilias.idade(proxSetembro).resolve(lang)}'
                                : 'Pasar a ${NomesFamilias.idade(proxSetembro).resolve(lang)}',
                          ),
                        ),
                        const SizedBox(width: 8),
                        OutlinedButton(
                          key: const Key('setembro_promocion_non'),
                          onPressed: () =>
                              casa.store.responderPromocionSetembro(
                            nenoActivo.id,
                            ano: agora.year,
                            aceptar: false,
                            agora: agora,
                          ),
                          child: Text(
                            lang == AppLanguage.gl
                                ? 'Manter agora'
                                : 'Mantener ahora',
                          ),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
            ],
            // P11.1: fila arriba con cada niño de la casa (su Lúa, su nombre,
            // su curso y en una línea lo que le toca hoy). Un toque cambia el
            // niño activo y actualiza Hoxe, Calendario y Explorar.
            if (criancas.isNotEmpty && casa != null) ...[
              const SizedBox(height: 6),
              FutureBuilder<CatalogoLua>(
                future: CatalogoLua.cargar(),
                initialData: CatalogoLua.lido,
                builder: (context, cat) {
                  final ini = cat.data?.deInicio ?? const {};
                  return SingleChildScrollView(
                    key: const Key('fila_nenos_hoxe'),
                    scrollDirection: Axis.horizontal,
                    child: Row(
                      children: [
                        for (var idx = 0; idx < criancas.length; idx++) ...[
                          if (idx > 0) const SizedBox(width: 8),
                          Builder(
                            builder: (context) {
                              final c = criancas[idx];
                              final activo = c.id == nenoActivo?.id;
                              final g = casa.store.xogo(c.id);
                              final tocaLinha = resumoHoxePara(c);
                              final cursoNome =
                                  NomesFamilias.idade(c.curso).resolve(lang);
                              return Semantics(
                                button: true,
                                selected: activo,
                                label: '${c.nome}, $cursoNome, $tocaLinha',
                                excludeSemantics: true,
                                child: Material(
                                  color: activo
                                      ? context.acentoTint
                                      : Colors.white,
                                  shape: RoundedRectangleBorder(
                                    borderRadius: BorderRadius.circular(14),
                                    side: BorderSide(
                                      color: activo
                                          ? context.acento
                                          : AppTheme.border,
                                      width: activo ? 1.5 : 1,
                                    ),
                                  ),
                                  child: InkWell(
                                    key: ValueKey('hoxe_neno_${c.id}'),
                                    borderRadius: BorderRadius.circular(14),
                                    onTap: () => casa.store.escoller(c.id),
                                    child: ConstrainedBox(
                                      constraints: const BoxConstraints(
                                        minHeight: 48,
                                        maxWidth: 205,
                                      ),
                                      child: Padding(
                                        padding: const EdgeInsets.symmetric(
                                          horizontal: 10,
                                          vertical: 5,
                                        ),
                                        child: Row(
                                          mainAxisSize: MainAxisSize.min,
                                          children: [
                                            LuaValeria(
                                              ancho: 24,
                                              cabeza: g.cabeza ?? ini['head'],
                                              pescozo: g.pescozo ?? ini['neck'],
                                            ),
                                            const SizedBox(width: 8),
                                            Flexible(
                                              child: Column(
                                                mainAxisSize: MainAxisSize.min,
                                                crossAxisAlignment:
                                                    CrossAxisAlignment.start,
                                                children: [
                                                  Text(
                                                    '${c.nome} · $cursoNome',
                                                    maxLines: 1,
                                                    overflow:
                                                        TextOverflow.ellipsis,
                                                    style: TextStyle(
                                                      fontSize: 14,
                                                      fontWeight:
                                                          FontWeight.w800,
                                                      height: 1.15,
                                                      color: activo
                                                          ? context.acento
                                                          : AppTheme
                                                              .textPrimary,
                                                    ),
                                                  ),
                                                  const SizedBox(height: 1),
                                                  Text(
                                                    tocaLinha,
                                                    key: ValueKey(
                                                      'hoxe_neno_toca_${c.id}',
                                                    ),
                                                    maxLines: 1,
                                                    overflow:
                                                        TextOverflow.ellipsis,
                                                    style: const TextStyle(
                                                      fontSize: 14,
                                                      height: 1.15,
                                                      color: AppTheme
                                                          .textSecondary,
                                                    ),
                                                  ),
                                                ],
                                              ),
                                            ),
                                          ],
                                        ),
                                      ),
                                    ),
                                  ),
                                ),
                              );
                            },
                          ),
                        ],
                      ],
                    ),
                  );
                },
              ),
            ],
            // O-20261120-1 (F-20261120-2): la estimulación del lenguaje y el
            // pensamiento, arriba y a la vista, no al final de la lección.
            const SizedBox(height: 2),
            EntradaEstimulacionCard(
              cursoId: widget.cursoId,
              mesCalendario: _toca.dia.mesCalendario,
              language: lang,
              onLanguageChanged: widget.onLanguageChanged,
              audioService: widget.audioService,
              enAula: false,
              onCambiarCurso: widget.onCambiarCurso,
              compacta: true,
            ),
            // O-20261109-5: la pantalla «Learn» de duolingo-clone: puntos y
            // racha del niño, la unidad en su caja verde y el camino de los
            // cinco días en nodos; el nodo de hoy abre la lección paso a paso.
            const SizedBox(height: 2),
            FutureBuilder<Leccions?>(
              future: Leccions.cargar().then<Leccions?>(
                (l) => l,
                onError: (_) => null,
              ),
              builder: (context, snap) {
                final da = snap.data?.da(
                  widget.cursoId,
                  _toca.dia.mesCalendario,
                  _toca.dia.semana,
                );
                if (da == null) {
                  return MosaicoTarxetas(
                    tarxetas: _outrasTarxetas(
                        context, plan, curso, ponte, dadasPorSabidas),
                  );
                }
                final (u, lec) = da;
                final escenaHoxe = widget.cursoId == 'curso_0_2'
                    ? null
                    : EscenasRepositorio.sync(widget.cursoId)?.da(
                        _toca.dia.mesCalendario,
                        _toca.dia.semana,
                      );
                final neno = casa?.store.activa;
                final xogo = neno == null ? null : casa!.store.xogo(neno.id);
                final ax = (neno != null && casa != null)
                    ? casa.store.calcularAxustePara(
                        neno.id,
                        mesCalendario: _toca.dia.mesCalendario,
                        semana: _toca.dia.semana,
                        agora: agora,
                      )
                    : null;
                final cupo = ax?.cupoNovas;
                final novasDoNeno = lec.novasConCupo(cupo);
                final semanaKey = CriancasStore.semana(
                  widget.cursoId,
                  _toca.dia.mesCalendario,
                  _toca.dia.semana,
                );
                // O-20261228-1 y 2: cada día tiene su guía y el domingo, su
                // nodo. De 0 a 2 sale del proyecto del mes; el resto, de la
                // escena de la semana.
                final proxectoHoxe = widget.cursoId == 'curso_0_2'
                    ? Proxectos02.lidos?.doMes(_toca.dia.mesCalendario)
                    : null;
                final guia = cursosConGuia.contains(widget.cursoId) &&
                        (escenaHoxe != null || proxectoHoxe != null)
                    ? GuiaDias.lido?.para(widget.cursoId)
                    : null;
                final dias =
                    guia == null ? const [1, 2, 3, 4, 5] : GuiaDias.orde;
                final actual = _toca.prevista
                    ? 0
                    : guia != null && agora.weekday == DateTime.sunday
                        ? 5
                        : _toca.finDeSemana
                            ? 4
                            : _toca.dia.dia - 1;
                // O-20261111-2 (B): un día que aún no ha llegado no se abre,
                // pero lo dice: nunca un toque sin respuesta.
                void avisar(int i) {
                  const nomes = [
                    LocalizedString(gl: 'o luns', es: 'el lunes'),
                    LocalizedString(gl: 'o martes', es: 'el martes'),
                    LocalizedString(gl: 'o mércores', es: 'el miércoles'),
                    LocalizedString(gl: 'o xoves', es: 'el jueves'),
                    LocalizedString(gl: 'o venres', es: 'el viernes'),
                    LocalizedString(gl: 'o domingo', es: 'el domingo'),
                  ];
                  ScaffoldMessenger.of(context)
                    ..hideCurrentSnackBar()
                    ..showSnackBar(
                      SnackBar(
                        key: const Key('learn_aviso_futuro'),
                        content: Text(
                          lang == AppLanguage.gl
                              ? 'Este día ábrese ${nomes[i].gl}'
                              : 'Este día se abre ${nomes[i].es}',
                        ),
                      ),
                    );
                }

                // Se fija abajo, al contar las vencidas: el toque llega después.
                List<PezaDaLeccion>? repasoDeHoxe;
                void abrirLeccion(int i) => abrirLeccionDuolingo(
                      context,
                      leccion: lec,
                      dia: dias[i],
                      pasos: guia == null
                          ? null
                          : pasosDaGuia(
                              guia: guia,
                              leccion: lec,
                              escena:
                                  EscenasRepositorio.sync(widget.cursoId)?.da(
                                _toca.dia.mesCalendario,
                                _toca.dia.semana,
                              ),
                              proxecto: proxectoHoxe,
                              semana: _toca.dia.semana,
                              dia: dias[i],
                              lang: lang,
                              steam: SteamDoMes.lido?.para(
                                widget.cursoId,
                                _toca.dia.mesCalendario,
                              ),
                              rutina: neno?.rutinas.firstOrNull ?? 'bano',
                              capa: ax?.capa.name ?? 'nucleo',
                              nome: neno?.nome,
                              conto: _conto?.titulo.resolve(lang),
                              abrirConto: _conto == null
                                  ? null
                                  : () => _abrirConto(_conto!),
                              cupo: cupo,
                              vuelven: repasoDeHoxe,
                              pasado: i < actual,
                            ),
                      language: lang,
                      semana: semanaKey,
                      cursoId: widget.cursoId,
                      mesCalendario: _toca.dia.mesCalendario,
                      semanaN: _toca.dia.semana,
                      audioService: widget.audioService,
                      store: casa?.store,
                      crianza: neno,
                      agora: widget.agora,
                      cupo: cupo,
                      vuelven: repasoDeHoxe,
                      escena: EscenasRepositorio.sync(widget.cursoId)?.da(
                        _toca.dia.mesCalendario,
                        _toca.dia.semana,
                      ),
                    );
                void abrir(int i) => i > actual ? avisar(i) : abrirLeccion(i);
                final excluidas = {
                  for (final p in novasDoNeno) CriancasStore.claveRepaso(p.en),
                };
                final vencidas = (neno != null && casa != null)
                    ? casa.store.tarxetasVencidas(
                        neno.id,
                        agora: agora,
                        excluir: excluidas,
                      )
                    : const <FSRSCard>[];
                final volven = vencidas.take(4).toList(growable: false);
                final moitasVencidas = vencidas.length > 6;
                final mapaPezas = _pezasDoCurso(snap.data, widget.cursoId);
                // F-20261225-5: el día de repaso enseña las palabras vencidas de
                // este niño, no el repaso de la lección, que está vacío.
                if (moitasVencidas) {
                  final pezas = [
                    for (final t in vencidas)
                      if (mapaPezas[CriancasStore.claveRepaso(t.lemma)]
                          case final p?)
                        p,
                  ].take(maxRepasoDoDia).toList(growable: false);
                  if (pezas.isNotEmpty) repasoDeHoxe = pezas;
                }
                final senMarcas = (neno != null && casa != null)
                    ? casa.store.semanasSenMarcas(
                        neno.id,
                        mesCalendario: _toca.dia.mesCalendario,
                        semana: _toca.dia.semana,
                      )
                    : 0;
                final vistosDomingo = <String>{};
                final palabrasDomingo = [
                  for (final p in [...novasDoNeno, ...lec.repasa])
                    if (vistosDomingo.add(CriancasStore.claveRepaso(p.en))) p,
                ].take(3).toList(growable: false);
                return Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    if (xogo != null)
                      CabeceraLearn(
                        curso: Text(
                          neno!.nome,
                          overflow: TextOverflow.ellipsis,
                          style: const TextStyle(
                            fontSize: 15,
                            fontWeight: FontWeight.w800,
                            color: AppTheme.textPrimary,
                          ),
                        ),
                        xp: xogo.xp,
                        racha: xogo.rachaViva(agora),
                      ),
                    if (neno != null &&
                        casa != null &&
                        CatalogoProbaEntrada.debeFacerProba(neno)) ...[
                      const SizedBox(height: 6),
                      Container(
                        key: const Key('retomar_proba_entrada_card'),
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
                              lang == AppLanguage.gl
                                  ? 'Xogo de Lúa pendente para ${neno.nome}'
                                  : 'Juego de Lúa pendiente para ${neno.nome}',
                              style: const TextStyle(
                                fontSize: 15,
                                fontWeight: FontWeight.w800,
                                color: AppTheme.textPrimary,
                              ),
                            ),
                            const SizedBox(height: 6),
                            Text(
                              lang == AppLanguage.gl
                                  ? 'Son doce preguntas como moito e serven para saber por que palabras empezar.'
                                  : 'Son doce preguntas como mucho y sirven para saber por qué palabras empezar.',
                              style: const TextStyle(
                                fontSize: 14,
                                color: AppTheme.textSecondary,
                                height: 1.3,
                              ),
                            ),
                            const SizedBox(height: 10),
                            Row(
                              children: [
                                Expanded(
                                  child: FilledButton(
                                    key: const Key('retomar_proba_entrada'),
                                    onPressed: () => Navigator.of(context).push(
                                      RutaLua(
                                        de: context,
                                        builder: (_) => ProbaEntradaScreen(
                                          store: casa.store,
                                          crianza: neno,
                                          language: lang,
                                          audioService: widget.audioService,
                                          agora: agora,
                                        ),
                                      ),
                                    ),
                                    child: Text(
                                      lang == AppLanguage.gl
                                          ? 'Seguir onde quedou'
                                          : 'Seguir donde se quedó',
                                    ),
                                  ),
                                ),
                                const SizedBox(width: 8),
                                TextButton(
                                  key: const Key('saltar_proba_desde_hoxe'),
                                  onPressed: () => casa.store.completarProba(
                                    neno.id,
                                    peldano: neno.peldano,
                                    agora: agora,
                                  ),
                                  child: const Text('Saltar'),
                                ),
                              ],
                            ),
                          ],
                        ),
                      ),
                    ],
                    if (senMarcas >= 2 && neno != null) ...[
                      const SizedBox(height: 6),
                      Container(
                        key: const Key('aviso_duas_semanas_sen_marcas'),
                        padding: const EdgeInsets.symmetric(
                          horizontal: 14,
                          vertical: 10,
                        ),
                        decoration: BoxDecoration(
                          color: AppTheme.pageBg,
                          borderRadius: BorderRadius.circular(14),
                          border: Border.all(color: AppTheme.border),
                        ),
                        child: Text(
                          lang == AppLanguage.gl
                              ? 'Levas dúas semanas sen marcar as palabras de ${neno.nome}. Podes facelo nun intre cando xoguedes.'
                              : 'Llevas dos semanas sin marcar las palabras de ${neno.nome}. Puedes hacerlo en un momento cuando juguéis.',
                          style: const TextStyle(
                            fontSize: 14,
                            color: AppTheme.textSecondary,
                            height: 1.3,
                          ),
                        ),
                      ),
                    ],
                    // O-20261201-6 (F-20261201-2): la ruta de Lúa se ve
                    // siempre. Con más de 6 vencidas, el día se abre solo con
                    // el repaso (la regla de P11: ese día no entran nuevas).
                    ...[
                      const SizedBox(height: 6),
                      BannerUnidade(
                        campo: AppTheme.campoDeCurso(widget.cursoId),
                        // O-20261217-2: de 2 a 6, la escena y su STEAM.
                        titulo: escenaHoxe?.tema.resolve(lang) ??
                            u.titulo.resolve(lang),
                        descricion: escenaHoxe?.steam?.resolve(lang) ??
                            u.steam?.resolve(lang) ??
                            '',
                        continuar:
                            lang == AppLanguage.gl ? 'Continuar' : 'Continuar',
                        onContinuar: () => abrir(actual),
                        hoxe: guia == null
                            ? const []
                            : _lineasDeHoxe(
                                guia,
                                dias[actual],
                                lang,
                                lec,
                                // De 0 a 2, o en apoyo, el martes suena una
                                // palabra y no una frase.
                                soaPalabra: proxectoHoxe != null ||
                                    ax?.capa.name == 'apoio',
                                // «Hoy» solo cuando es el día de verdad.
                                eHoxe: !_toca.prevista &&
                                    agora.weekday == dias[actual],
                              ),
                      ),
                      CaminoNodos(
                        etiquetas: [
                          for (final d in dias) _semana[d - 1].resolve(lang),
                        ],
                        iconos: guia == null ? null : _iconosDosDias,
                        verbos: guia == null
                            ? null
                            : [
                                for (final d in dias)
                                  guia.dias[d]!.verbo.resolve(lang),
                              ],
                        actual: actual,
                        feitoHoxe: xogo?.xogouHoxe(agora) ?? false,
                        empezar: lang == AppLanguage.gl ? 'Empezar' : 'Empezar',
                        onNodo: abrir,
                        language: lang,
                        audioService: widget.audioService,
                        // O-20261226-5: Aprender jugando, debajo de Lúa.
                        globo: GloboLua(
                          id: 'aprender',
                          icono: Icons.toys_rounded,
                          titulo: nomeAprender.resolve(lang),
                          linea: lang == AppLanguage.gl
                              ? 'Ler, contar\ne moito máis'
                              : 'Leer, contar\ny mucho más',
                          onTap: () => Navigator.of(context).push(
                            RutaLua(
                              de: context,
                              builder: (_) => AprenderXogandoScreen(
                                repository: widget.repository,
                                cursoId: widget.cursoId,
                                mes: _toca.dia.mesCalendario,
                                language: lang,
                                onLanguageChanged: widget.onLanguageChanged,
                                audioService: widget.audioService,
                              ),
                            ),
                          ),
                        ),
                        lua: xogo == null
                            ? null
                            : FutureBuilder<CatalogoLua>(
                                future: CatalogoLua.cargar(),
                                initialData: CatalogoLua.lido,
                                builder: (context, cat) {
                                  final ini = cat.data?.deInicio ?? const {};
                                  return LuaValeria(
                                    key: const Key('hoxe_lua'),
                                    ancho: 112,
                                    cabeza: xogo.cabeza ?? ini['head'],
                                    pescozo: xogo.pescozo ?? ini['neck'],
                                  );
                                },
                              ),
                      ),
                    ],
                    if (guia != null &&
                        !_toca.prevista &&
                        agora.weekday != DateTime.monday)
                      Padding(
                        padding: const EdgeInsets.only(top: 10),
                        child: Text(
                          guia.texto('pasou', lang),
                          key: const Key('learn_dia_pasado'),
                          textAlign: TextAlign.center,
                          style: const TextStyle(
                            fontSize: 14,
                            height: 1.3,
                            color: AppTheme.textSecondary,
                          ),
                        ),
                      ),
                    const SizedBox(height: 14),
                    // O-20261221-3: debajo del camino, todo lo demás en
                    // tarjetas cortas que abren su contenido entero.
                    MosaicoTarxetas(
                      tarxetas: [
                        if (EscenasRepositorio.sync(widget.cursoId)?.da(
                          _toca.dia.mesCalendario,
                          _toca.dia.semana,
                        )
                            case final escena?)
                          TarxetaHoxe(
                            id: 'escena',
                            icono: Icons.landscape_rounded,
                            titulo: lang == AppLanguage.gl
                                ? 'A escena da semana'
                                : 'La escena de la semana',
                            linea: escena.tema.resolve(lang),
                            onTap: () => _abrirTarxeta(
                              'escena',
                              (l) => l == AppLanguage.gl
                                  ? 'A escena da semana'
                                  : 'La escena de la semana',
                              (context, l, _) => EscenaDaSemanaCard(
                                escena: escena,
                                conPreguntas: widget.cursoId != 'curso_0_2',
                                language: l,
                                audioService: widget.audioService,
                              ),
                            ),
                          ),
                        if (neno != null && casa != null && ax != null)
                          TarxetaHoxe(
                            id: 'semana',
                            icono: Icons.home_rounded,
                            titulo: lang == AppLanguage.gl
                                ? 'Esta semana na casa'
                                : 'Esta semana en casa',
                            linea: lang == AppLanguage.gl
                                ? 'A capa de ${neno.nome}, as rutinas e os retos.'
                                : 'La capa de ${neno.nome}, las rutinas y los retos.',
                            onTap: () => _abrirTarxeta(
                              'semana',
                              (l) => l == AppLanguage.gl
                                  ? 'Esta semana na casa'
                                  : 'Esta semana en casa',
                              (context, l, _) => Builder(
                                builder: (context) {
                                  final capaKey = ax.capa.name;
                                  final Map<String, CapaSemanal> capasSem = neno
                                              .curso ==
                                          'curso_0_2'
                                      ? (Proxectos02.lidos
                                              ?.doMes(_toca.dia.mesCalendario)
                                              ?.capasDaSemana(
                                                  _toca.dia.semana) ??
                                          lec.capas)
                                      : (escenaHoxe?.capas.isNotEmpty ?? false)
                                          ? escenaHoxe!.capas
                                          : lec.capas;
                                  final capaObj =
                                      capasSem[capaKey] ?? capasSem['nucleo'];
                                  final capaUsada =
                                      capasSem.containsKey(capaKey)
                                          ? capaKey
                                          : 'nucleo';
                                  final ruts = capaObj?.rutinas ?? const {};
                                  final irmansPar =
                                      _parellaIrmans(casa.store.criancas);
                                  final pezaIrmans = irmansPar == null
                                      ? null
                                      : CatalogoRetoIrmans.lido?.paraCursos(
                                          irmansPar.$1.curso,
                                          irmansPar.$2.curso,
                                          mesCalendario:
                                              _toca.dia.mesCalendario,
                                          semanaDoMes: _toca.dia.semana,
                                        );
                                  return Column(
                                    crossAxisAlignment:
                                        CrossAxisAlignment.stretch,
                                    children: [
                                      Padding(
                                        padding: const EdgeInsets.only(top: 8),
                                        child: Text(
                                          ax.explicacion(l),
                                          key: const Key(
                                              'axuste_semanal_explicacion'),
                                          style: const TextStyle(
                                            fontSize: 14,
                                            color: AppTheme.textSecondary,
                                            height: 1.3,
                                          ),
                                        ),
                                      ),
                                      if (capaObj != null) ...[
                                        const SizedBox(height: 10),
                                        _CapaSemanalCard(
                                          capaKey: capaUsada,
                                          capaObj: capaObj,
                                          language: l,
                                          audioService: widget.audioService,
                                        ),
                                      ],
                                      if (ruts.isNotEmpty) ...[
                                        const SizedBox(height: 10),
                                        _RutinasFogarCard(
                                          neno: neno,
                                          rutinas: ruts,
                                          store: casa.store,
                                          language: l,
                                          audioService: widget.audioService,
                                        ),
                                      ],
                                      if (irmansPar != null &&
                                          pezaIrmans != null) ...[
                                        const SizedBox(height: 10),
                                        _RetoIrmansCard(
                                          menor: irmansPar.$1,
                                          maior: irmansPar.$2,
                                          peza: pezaIrmans,
                                          mesCalendario:
                                              _toca.dia.mesCalendario,
                                          semanaDoMes: _toca.dia.semana,
                                          leccions: _leccions,
                                          store: casa.store,
                                          agora: agora,
                                          language: l,
                                          audioService: widget.audioService,
                                        ),
                                      ],
                                    ],
                                  );
                                },
                              ),
                            ),
                          ),
                        if (agora.weekday == DateTime.sunday &&
                            neno != null &&
                            casa != null &&
                            palabrasDomingo.isNotEmpty)
                          TarxetaHoxe(
                            id: 'domingo',
                            icono: Icons.question_answer_rounded,
                            titulo: lang == AppLanguage.gl
                                ? 'Lúa pregunta'
                                : 'Lúa pregunta',
                            linea: lang == AppLanguage.gl
                                ? 'Que palabras di xa ${neno.nome}?'
                                : '¿Qué palabras dice ya ${neno.nome}?',
                            onTap: () => _abrirTarxeta(
                              'domingo',
                              (_) => 'Lúa pregunta',
                              (context, l, _) => _LuaPreguntaCard(
                                neno: neno,
                                semana: semanaKey,
                                palabras: palabrasDomingo,
                                store: casa.store,
                                agora: agora,
                                language: l,
                                audioService: widget.audioService,
                              ),
                            ),
                          ),
                        if (volven.isNotEmpty && neno != null && casa != null)
                          TarxetaHoxe(
                            id: 'volven',
                            icono: Icons.replay_rounded,
                            titulo: lang == AppLanguage.gl
                                ? 'Volven hoxe'
                                : 'Vuelven hoy',
                            linea: lang == AppLanguage.gl
                                ? '${vencidas.length} palabras para repasar.'
                                : '${vencidas.length} palabras para repasar.',
                            onTap: () => _abrirTarxeta(
                              'volven',
                              (l) => l == AppLanguage.gl
                                  ? 'Volven hoxe'
                                  : 'Vuelven hoy',
                              (context, l, _) {
                                // Abierta, se repinta al marcar: la lista
                                // se vuelve a leer del niño cada vez.
                                final agoraVencidas =
                                    casa.store.tarxetasVencidas(
                                  neno.id,
                                  agora: agora,
                                  excluir: excluidas,
                                );
                                return _VolvenHoxeCard(
                                  nenoId: neno.id,
                                  vencidasTotais: agoraVencidas.length,
                                  tarxetas: agoraVencidas
                                      .take(4)
                                      .toList(growable: false),
                                  pezas: mapaPezas,
                                  store: casa.store,
                                  agora: agora,
                                  language: l,
                                  audioService: widget.audioService,
                                );
                              },
                            ),
                          ),
                        ..._outrasTarxetas(
                            context, plan, curso, ponte, dadasPorSabidas),
                      ],
                    ),
                    const SizedBox(height: 8),
                  ],
                );
              },
            ),
          ],
        ),
      ),
    );
  }

  /// O-20261228-1: los iconos del camino, de lunes a viernes y domingo.
  static const _iconosDosDias = <IconData>[
    Icons.hearing_rounded,
    Icons.home_rounded,
    Icons.record_voice_over_rounded,
    Icons.science_rounded,
    Icons.menu_book_rounded,
    Icons.favorite_rounded,
  ];

  /// Lo de hoy en la caja de arriba: qué toca, qué hacéis, cuánto y con qué.
  List<String> _lineasDeHoxe(
    GuiaDias guia,
    int dia,
    AppLanguage lang,
    Leccion lec, {
    required bool eHoxe,
    required bool soaPalabra,
  }) {
    final d = guia.dias[dia]!;
    final nome = d.nome.resolve(lang);
    final verbo = d.verbo.resolve(lang);
    final ex = SteamDoMes.lido?.para(widget.cursoId, _toca.dia.mesCalendario);
    final materiais = ex == null
        ? ''
        : guia.materiais[ex.id]?.daSemana(lec.numero).resolve(lang) ?? '';
    final falta =
        d.necesitades.resolve(lang).replaceAll('{materiais}', materiais);
    return [
      eHoxe
          ? guia
              .texto('hoxe', lang)
              .replaceAll('{dia}', nome.toLowerCase())
              .replaceAll('{verbo}', verbo)
          : '$nome: $verbo',
      // Qué y cuánto, seguidos: una línea menos y Aprender jugando se ve al
      // abrir (O-20261226-5).
      [
        ((soaPalabra ? d.quePalabra : null) ?? d.que).resolve(lang).replaceAll(
              '{neno}',
              CrianzaDaCasa.maybeOf(context)?.store.activa?.nome ??
                  guia.texto('neno', lang),
            ),
        '${guia.texto('minutos', lang).replaceAll('{n}', '${d.minutos}')}.',
      ].join(' '),
      if (falta.isNotEmpty) '${guia.texto('que_necesitades', lang)}: $falta',
    ];
  }

  /// O-20261221-3: abre el contenido de una tarjeta de Hoy en su pantalla,
  /// con el niño de la casa encima y repintándose cuando cambia algo.
  void _abrirTarxeta(
    String id,
    String Function(AppLanguage) titulo,
    Widget Function(
      BuildContext context,
      AppLanguage lang,
      ValueChanged<AppLanguage> onLanguageChanged,
    ) corpo,
  ) {
    final casa = CrianzaDaCasa.maybeOf(context);
    abrirPantallaTarxeta(
      context,
      id: id,
      titulo: titulo,
      language: widget.language,
      onLanguageChanged: widget.onLanguageChanged,
      corpo: corpo,
      escoitar: Listenable.merge(
          [widget.store, _abilityStore, if (casa != null) casa.store]),
      envolver: casa == null
          ? null
          : (child) => CrianzaDaCasa(
                store: casa.store,
                onLanguageChanged: casa.onLanguageChanged,
                abrirResultados: casa.abrirResultados,
                agora: casa.agora,
                audioService: casa.audioService,
                child: child,
              ),
    ).then((_) => mounted ? setState(() {}) : null);
  }

  /// O-20261221-3: las tarjetas de Hoy que no dependen de la lección: la
  /// sesión de cinco minutos, la lección entera, los premios, el juego y las
  /// palabras de hoy, el reto y el mes, el cuento, la ciencia, el código de
  /// la escuela y la lista de práctica. Antes iban en lista y en «Más para
  /// casa»; ahora cada una abre su contenido.
  List<TarxetaHoxe> _outrasTarxetas(
    BuildContext context,
    DailyTprPlan? plan,
    CursoTpr? curso,
    PonteAoDia? ponte,
    List<Object?> dadasPorSabidas,
  ) {
    final lang = widget.language;
    final gl = lang == AppLanguage.gl;
    final agora = widget.agora ?? DateTime.now();
    final casaAtiva = CrianzaDaCasa.maybeOf(context);
    final nenoAtivo = casaAtiva?.store.activa;
    final nenoActivo = nenoAtivo;
    final moitas = _haiMoitasVencidas(context, _leccions);
    final hogar = widget.repository
        .unidadeDoMesSync(widget.cursoId, _toca.dia.mesCalendario)
        ?.hogar;
    final escenaXogo = widget.cursoId == 'curso_0_2'
        ? null
        : EscenasRepositorio.sync(widget.cursoId)
            ?.da(_toca.dia.mesCalendario, _toca.dia.semana);
    return [
      if (!_cargando)
        TarxetaHoxe(
          id: 'xogo',
          icono: Icons.play_circle_fill_rounded,
          titulo: gl ? 'O xogo de hoxe · 3 min' : 'El juego de hoy · 3 min',
          linea: _toca.eHoxe && _feitoHoxe
              ? (gl ? 'Xa o fixestes hoxe.' : 'Ya lo hicisteis hoy.')
              : _dia == null
                  ? (gl
                      ? 'Hoxe non hai xogo no calendario.'
                      : 'Hoy no hay juego en el calendario.')
                  : (escenaXogo?.tema.resolve(lang) ??
                      _dia!.familias.momento.resolve(lang)),
          onTap: () => _abrirTarxeta(
            'xogo',
            (l) => l == AppLanguage.gl ? 'O xogo de hoxe' : 'El juego de hoy',
            (context, l, _) {
              final dia = _dia;
              if (dia == null) {
                return Container(
                  key: const Key('hoxe_sen_xogo'),
                  padding: const EdgeInsets.all(18),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(20),
                    border: Border.all(color: AppTheme.border),
                  ),
                  child: Text(
                    l == AppLanguage.gl
                        ? 'O xogo deste día non está no calendario. Mira o Calendario ou Explorar.'
                        : 'El juego de este día no está en el calendario. Mira el Calendario o Explorar.',
                    style: const TextStyle(
                      fontSize: 15.5,
                      color: AppTheme.textSecondary,
                      height: 1.4,
                    ),
                  ),
                );
              }
              return _TarxetaXogo(
                dia: dia,
                language: l,
                rotulo: _toca.eHoxe
                    ? (l == AppLanguage.gl
                        ? 'O XOGO DE HOXE · 3 MIN'
                        : 'EL JUEGO DE HOY · 3 MIN')
                    : (l == AppLanguage.gl
                        ? 'O XOGO DO ${_diaQueToca(l).toUpperCase()} · 3 MIN'
                        : 'EL JUEGO DEL ${_diaQueToca(l).toUpperCase()} · 3 MIN'),
                feito: _toca.eHoxe && _feitoHoxe,
                racha: widget.store.rachaActual,
                onComezar: _abrirXogo,
                audioService: widget.audioService,
                // O-20261221-2: de 2 a 6 años, la escena de la
                // semana con los seis pasos de Lúa.
                escena: widget.cursoId == 'curso_0_2'
                    ? null
                    : EscenasRepositorio.sync(widget.cursoId)?.da(
                        _toca.dia.mesCalendario,
                        _toca.dia.semana,
                      ),
              );
            },
          ),
        ),
      TarxetaHoxe(
        id: 'sesion',
        icono: Icons.timer_rounded,
        titulo: gl ? 'A sesión de 5 minutos' : 'La sesión de 5 minutos',
        linea: gl
            ? 'Cinco momentos do día coas mesmas palabras.'
            : 'Cinco momentos del día con las mismas palabras.',
        onTap: () => _abrirTarxeta(
          'sesion',
          (l) => l == AppLanguage.gl
              ? 'A sesión de 5 minutos'
              : 'La sesión de 5 minutos',
          (context, l, onLang) => ListenableBuilder(
            listenable: _abilityStore,
            builder: (context, _) {
              final lessonWords = [
                for (final w in plan?.newWords ?? const <TprWord>[])
                  w.toWordItem(),
              ];
              final casa = CrianzaDaCasa.maybeOf(context);
              final cStore = casa?.store;
              final cId = nenoActivo?.id;
              final cursoTpr =
                  widget.repository.programaTprSync?.curso(widget.cursoId);
              final childProfile = (cStore != null && cId != null)
                  ? cStore.repeticionDe(cId)
                  : const ChildRepetitionProfile();
              // O-20261216-2: la escena de la semana elige las palabras
              // del día: su centro y sus satélites, conectadas.
              final escenas = EscenasRepositorio.sync(widget.cursoId);
              final escena = escenas?.da(
                _toca.dia.mesCalendario,
                _toca.dia.semana,
              );
              final programaTpr = widget.repository.programaTprSync;
              final foco = <TprWord>[
                if (escena != null && programaTpr != null)
                  for (final k in [escena.centro, ...escena.satelites])
                    if (escena.palabras[k] case final pe?)
                      if (programaTpr.palabra(pe.id) case final w?)
                        pe.noSeuSentido(w),
              ];
              final homePlan = cursoTpr != null
                  ? PlanificadorFranxas.planDoDia(
                      curso: cursoTpr,
                      profile: childProfile,
                      dia: PlanificadorFranxas.dia(agora),
                      foco: foco,
                      arranque: [
                        if (programaTpr != null && nenoActivo != null)
                          if (CatalogoProbaEntrada.lido case final cat?)
                            ...EscaleiraEntrada.palabrasDeArranque(
                              cat: cat,
                              programa: programaTpr,
                              crianza: nenoActivo,
                              profile: childProfile,
                            ),
                      ],
                      palabra: programaTpr?.palabra,
                      semana: (
                        mes: _toca.dia.mesCalendario,
                        semana: _toca.dia.semana,
                      ),
                    )
                  : null;
              final activeWords =
                  homePlan != null && homePlan.allEntries.isNotEmpty
                      ? List<WordItem>.unmodifiable([
                          for (final e in homePlan.allEntries)
                            e.word.toWordItem(),
                        ])
                      : DailyMicroCapsulesPlanner.resolveActiveDailyWords(
                          cursoId: widget.cursoId,
                          ageMonths: nenoActivo?.mesesEn(agora),
                          wordScores: _abilityStore.wordScores,
                          lessonWords: lessonWords,
                          cursoTpr: cursoTpr,
                          childProfile: childProfile,
                        );
              return DailyMicroCapsulesPlanner(
                escena: escena,
                escenasPrevias:
                    escena == null ? const [] : escenas!.anterioresA(escena),
                cursoId: widget.cursoId,
                ageMonths: nenoActivo?.mesesEn(agora),
                language: l,
                onLanguageChanged: onLang,
                audioService: widget.audioService,
                abilityStore: _abilityStore,
                criancasStore: cStore,
                crianzaId: cId,
                cursoTpr: cursoTpr,
                homeSessionPlan: homePlan,
                activeDailyWords: activeWords,
                agora: agora,
                actividades: widget.repository.actividadesSync(widget.cursoId),
                mes: _toca.dia.mesCalendario,
                semana: _toca.dia.semana,
              );
            },
          ),
        ),
      ),
      if (plan != null && curso != null)
        TarxetaHoxe(
          id: 'palabras',
          icono: Icons.record_voice_over_rounded,
          titulo: gl ? 'As palabras de hoxe' : 'Las palabras de hoy',
          linea: gl
              ? 'O núcleo do mes e as de hoxe, coa súa voz.'
              : 'El núcleo del mes y las de hoy, con su voz.',
          onTap: () => _abrirTarxeta(
            'palabras',
            (l) => l == AppLanguage.gl
                ? 'As palabras de hoxe'
                : 'Las palabras de hoy',
            (context, l, _) => _TarxetaPalabras(
              proxecto02: widget.cursoId == 'curso_0_2'
                  ? (_toca.dia.mesCalendario, _toca.dia.semana)
                  : null,
              escena: widget.cursoId == 'curso_0_2'
                  ? null
                  : EscenasRepositorio.sync(widget.cursoId)?.da(
                      _toca.dia.mesCalendario,
                      _toca.dia.semana,
                    ),
              plan: plan,
              modeloDoDia: curso.modelo.dia(_toca.dia.dia),
              nucleo: switch (widget.repository.unidadeDoMesSync(
                widget.cursoId,
                _toca.dia.mesCalendario,
              )) {
                final u? => widget.repository.nucleoSync(u),
                null => const <PezaDaUnidade>[],
              },
              language: l,
              audioService: widget.audioService,
            ),
          ),
        ),
      if (!moitas)
        TarxetaHoxe(
          id: 'leccion',
          icono: Icons.menu_book_rounded,
          titulo: gl ? 'A lección enteira' : 'La lección entera',
          linea: gl
              ? 'Todo o da semana, para consultar.'
              : 'Todo lo de la semana, para consultar.',
          onTap: () => _abrirTarxeta(
            'leccion',
            (l) => l == AppLanguage.gl
                ? 'A lección da semana'
                : 'La lección de la semana',
            (context, l, _) => LeccionDaSemanaCargada(
              conEscena: false,
              cursoId: widget.cursoId,
              mesCalendario: _toca.dia.mesCalendario,
              semana: _toca.dia.semana,
              dia: _toca.dia.dia,
              cupo: casaAtiva == null || nenoAtivo == null
                  ? null
                  : casaAtiva.store
                      .calcularAxustePara(
                        nenoAtivo.id,
                        mesCalendario: _toca.dia.mesCalendario,
                        semana: _toca.dia.semana,
                        agora: widget.agora ?? DateTime.now(),
                      )
                      .cupoNovas,
              language: l,
              audioService: widget.audioService,
            ),
          ),
        ),
      if (casaAtiva != null && nenoAtivo != null)
        TarxetaHoxe(
          id: 'premios',
          icono: Icons.emoji_events_rounded,
          titulo: gl ? 'Os premios de Lúa' : 'Los premios de Lúa',
          linea: gl
              ? 'O que gañou ${nenoAtivo.nome}.'
              : 'Lo que ha ganado ${nenoAtivo.nome}.',
          onTap: () => _abrirTarxeta(
            'premios',
            (l) => l == AppLanguage.gl
                ? 'Os premios de Lúa'
                : 'Los premios de Lúa',
            (context, l, _) => FutureBuilder<Leccions?>(
              future: Leccions.cargar().then<Leccions?>(
                (l) => l,
                onError: (_) => null,
              ),
              builder: (context, snap) {
                final cupoLua = casaAtiva.store
                    .calcularAxustePara(
                      nenoAtivo.id,
                      mesCalendario: _toca.dia.mesCalendario,
                      semana: _toca.dia.semana,
                      agora: widget.agora ?? DateTime.now(),
                    )
                    .cupoNovas;
                return TarxetaLua(
                  key: ValueKey('tarxeta_lua_${nenoAtivo.id}'),
                  store: casaAtiva.store,
                  crianza: nenoAtivo,
                  language: l,
                  agora: widget.agora,
                  semana: CriancasStore.semana(
                    nenoAtivo.curso,
                    _toca.dia.mesCalendario,
                    _toca.dia.semana,
                  ),
                  palabrasDaSemana: nenoAtivo.curso == 'curso_0_2'
                      ? [
                          for (final w in Proxectos02.lidos
                                  ?.doMes(_toca.dia.mesCalendario)
                                  ?.daSemanaConCupo(
                                    _toca.dia.semana,
                                    cupoLua,
                                  ) ??
                              const <PalabraProxecto>[])
                            w.en,
                        ]
                      // O-20261217-2: de 2 a 6, las de la escena.
                      : switch (EscenasRepositorio.sync(nenoAtivo.curso)
                          ?.da(_toca.dia.mesCalendario, _toca.dia.semana)) {
                          final escenaNeno? => [
                              for (final w in escenaNeno.focoConCupo(cupoLua))
                                w.en,
                            ],
                          _ => [
                              for (final p in snap.data
                                      ?.da(
                                        nenoAtivo.curso,
                                        _toca.dia.mesCalendario,
                                        _toca.dia.semana,
                                      )
                                      ?.$2
                                      .novasConCupo(cupoLua) ??
                                  const <PezaDaLeccion>[])
                                if (p.en.isNotEmpty) p.en,
                            ],
                        },
                );
              },
            ),
          ),
        ),
      if (hogar != null)
        TarxetaHoxe(
          id: 'reto',
          icono: Icons.flag_rounded,
          titulo: gl ? 'O reto do mes' : 'El reto del mes',
          linea: gl
              ? 'Semana ${_toca.dia.semana} de 4.'
              : 'Semana ${_toca.dia.semana} de 4.',
          onTap: () => _abrirTarxeta(
            'reto',
            (l) => l == AppLanguage.gl ? 'O reto do mes' : 'El reto del mes',
            (context, l, onLang) => RetoDaSemana(
              hogar: hogar,
              semana: _toca.dia.semana,
              rotulo: l == AppLanguage.gl
                  ? 'O RETO DO MES · SEMANA ${_toca.dia.semana} DE 4'
                  : 'EL RETO DEL MES · SEMANA ${_toca.dia.semana} DE 4',
              language: l,
              audioService: widget.audioService,
              lectura: hogar.microcuento == null
                  ? null
                  : BotonMicrocuento(
                      repository: widget.repository,
                      cursoId: widget.cursoId,
                      mesCalendario: _toca.dia.mesCalendario,
                      modo: ModoMicrocuento.casa,
                      language: l,
                      onLanguageChanged: onLang,
                      audioService: widget.audioService,
                    ),
            ),
          ),
        ),
      TarxetaHoxe(
        id: 'mes',
        icono: Icons.calendar_month_rounded,
        titulo: gl ? 'O mes' : 'El mes',
        linea: gl
            ? 'O que se traballa este mes e os seus pasos.'
            : 'Lo que se trabaja este mes y sus pasos.',
        onTap: () => _abrirTarxeta(
          'mes',
          (l) => l == AppLanguage.gl ? 'O mes' : 'El mes',
          (context, l, _) => Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              if (ponte != null && dadasPorSabidas.isNotEmpty) ...[
                _FilaPonteAoDia(
                  ponte: ponte,
                  cantas: dadasPorSabidas.length,
                  mes: _toca.dia.mesCalendario,
                  language: l,
                  onTap: () => _abrirPonteAoDia(ponte),
                ),
                const SizedBox(height: 14),
              ],
              TarxetaCurricular(
                cursoId: widget.cursoId,
                mesCalendario: _toca.dia.mesCalendario,
                language: l,
                audioService: widget.audioService,
                enCasa: true,
                conAccesos: false,
              ),
              PasosDoMes(
                cursoId: widget.cursoId,
                mesCalendario: _toca.dia.mesCalendario,
                semana: _toca.dia.semana,
                language: l,
                audioService: widget.audioService,
                enCasa: true,
              ),
            ],
          ),
        ),
      ),
      if (_conto case final conto?)
        TarxetaHoxe(
          id: 'conto',
          icono: Icons.auto_stories_rounded,
          titulo: gl ? 'O conto da semana' : 'El cuento de la semana',
          linea: conto.titulo.resolve(lang),
          onTap: () => _abrirConto(conto),
        ),
      if (_steam case final steam?)
        TarxetaHoxe(
          id: 'steam',
          icono: Icons.science_rounded,
          titulo: gl ? 'A ciencia de hoxe' : 'La ciencia de hoy',
          linea: 'STEAM',
          onTap: () => abrirSesionSteam(
            context,
            unidade: steam,
            audiencia: SteamAudiencia.hogar,
            language: lang,
            audioService: widget.audioService,
            onLanguageChanged: widget.onLanguageChanged,
          ),
        ),
      TarxetaHoxe(
        id: 'codigo',
        icono: Icons.pin_rounded,
        titulo: gl ? 'Código da escola' : 'Código de la escuela',
        linea: gl
            ? 'Abre a semana que di a nota da escola.'
            : 'Abre la semana que dice la nota de la escuela.',
        onTap: () => Navigator.of(context).push(
          RutaLua(
            de: context,
            builder: (_) => CodigoDaEscolaScreen(
              repository: widget.repository,
              language: lang,
              onLanguageChanged: widget.onLanguageChanged,
              audioService: widget.audioService,
            ),
          ),
        ),
      ),
      TarxetaHoxe(
        id: 'practica',
        icono: Icons.checklist_rounded,
        titulo: gl ? 'Lista de práctica' : 'Lista de práctica',
        linea: gl
            ? 'O que fixestes e o que queda.'
            : 'Lo que habéis hecho y lo que queda.',
        onTap: () => _abrirTarxeta(
          'practica',
          (_) => 'Lista de práctica',
          (context, l, _) => ListaDePracticaCard(
            store: widget.store,
            perfil: 'hogar',
            dia: widget.agora ?? DateTime.now(),
            language: l,
          ),
        ),
      ),
    ];
  }

  Map<String, PezaDaLeccion> _pezasDoCurso(Leccions? lec, String cursoId) {
    final mapa = <String, PezaDaLeccion>{};
    if (lec == null) return mapa;
    void engadirCurso(String cid) {
      for (final u in lec.unidades[cid] ?? const <UnidadeDeLeccions>[]) {
        for (final l in u.leccions) {
          for (final p in [...l.novas, ...l.repasa, ...l.xaSabe]) {
            mapa.putIfAbsent(CriancasStore.claveRepaso(p.en), () => p);
          }
        }
      }
    }

    engadirCurso(cursoId);
    for (final cid in lec.unidades.keys) {
      if (cid != cursoId) engadirCurso(cid);
    }
    return mapa;
  }

  bool _haiMoitasVencidas(BuildContext context, Leccions? lec) {
    final casa = CrianzaDaCasa.maybeOf(context);
    final neno = casa?.store.activa;
    if (casa == null || neno == null) return false;
    final par =
        lec?.da(widget.cursoId, _toca.dia.mesCalendario, _toca.dia.semana);
    final cupo = casa.store
        .calcularAxustePara(
          neno.id,
          mesCalendario: _toca.dia.mesCalendario,
          semana: _toca.dia.semana,
          agora: widget.agora ?? DateTime.now(),
        )
        .cupoNovas;
    final excluidas = {
      for (final p in par?.$2.novasConCupo(cupo) ?? const <PezaDaLeccion>[])
        CriancasStore.claveRepaso(p.en),
    };
    return casa.store.haiMoitasVencidas(
      neno.id,
      agora: widget.agora,
      excluir: excluidas,
    );
  }
}

/// El juego de casa: el momento como título, el principio del texto y un
/// solo botón. Es la única tarjeta con sombra de la app: lo de hoy, delante.
class _TarxetaXogo extends StatelessWidget {
  const _TarxetaXogo({
    required this.dia,
    required this.language,
    required this.rotulo,
    required this.feito,
    required this.racha,
    required this.onComezar,
    required this.audioService,
    this.escena,
  });

  final OfflineAudioService? audioService;

  /// O-20261221-2: de 2 a 6 años, la actividad del día deja de ser una sola
  /// frase: el tema de la escena y los seis pasos escalonados de Lúa, cada
  /// uno con su pregunta. La frase de rutina sigue, debajo.
  final EscenaSemana? escena;

  final DiaCalendarioDual dia;
  final AppLanguage language;
  final String rotulo;
  final bool feito;
  final int racha;
  final VoidCallback onComezar;

  /// La primera frase del juego: lo que se hace. El porqué va dentro.
  static String _comezo(String texto) {
    final i = texto.indexOf('. ');
    return i > 0 ? texto.substring(0, i + 1) : texto;
  }

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final fam = dia.familias;
    final e = escena;
    final conEscena = e != null && e.dialogo.isNotEmpty;
    final campo = conEscena
        ? AppTheme.campoDeCurso('curso_${e.id.split('.').first}')
        : AppTheme.campoRosa;
    // O-20261222-3: se ve como un juego. Lúa, el tema y «Comenzar» arriba, y
    // debajo el tablero: seis casillas de color, cada una con su lámina.
    return Container(
      key: const Key('hoxe_xogo'),
      clipBehavior: Clip.antiAlias,
      decoration: BoxDecoration(
        color: campo,
        borderRadius: BorderRadius.circular(28),
      ),
      padding: const EdgeInsets.fromLTRB(16, 18, 16, 18),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      rotulo,
                      style: const TextStyle(
                        fontSize: 12.5,
                        fontWeight: FontWeight.w800,
                        letterSpacing: 0.8,
                        color: AppTheme.tinta,
                      ),
                    ),
                    const SizedBox(height: 6),
                    Text(
                      conEscena
                          ? e.tema.resolve(language)
                          : fam.momento.resolve(language),
                      key: const Key('hoxe_xogo_titulo'),
                      style: const TextStyle(
                        fontFamily: AppTheme.fontTitulos,
                        fontSize: 31,
                        fontWeight: FontWeight.w600,
                        color: AppTheme.tinta,
                        height: 1.05,
                      ),
                    ),
                    if (e?.steam?.resolve(language) case final st?
                        when conEscena && st.isNotEmpty) ...[
                      const SizedBox(height: 6),
                      Text(
                        'STEAM: $st',
                        key: const Key('hoxe_xogo_steam'),
                        style: const TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.w700,
                          color: AppTheme.tinta,
                          height: 1.25,
                        ),
                      ),
                    ],
                  ],
                ),
              ),
              const SizedBox(width: 10),
              const ExcludeSemantics(
                child: SaltoLua(
                  alEntrar: true,
                  child: MedallonLua(tam: 96, child: LuaValeria(ancho: 64)),
                ),
              ),
            ],
          ),
          const SizedBox(height: 16),
          if (!feito)
            SizedBox(
              height: 52,
              child: ElevatedButton.icon(
                key: const Key('hoxe_comezar'),
                onPressed: onComezar,
                icon: const Icon(Icons.play_arrow_rounded, size: 24),
                label: Text(
                  isGl ? 'Comezar' : 'Comenzar',
                  style: const TextStyle(
                    fontSize: 17,
                    fontWeight: FontWeight.w800,
                  ),
                ),
              ),
            )
          else
            Row(
              key: const Key('hoxe_feito'),
              children: [
                const Icon(
                  Icons.check_circle_rounded,
                  color: AppTheme.tinta,
                  size: 26,
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: Text(
                    racha > 1
                        ? (isGl
                            ? 'Xa o fixestes hoxe. Levades $racha días seguidos.'
                            : 'Ya lo hicisteis hoy. Lleváis $racha días seguidos.')
                        : (isGl
                            ? 'Xa o fixestes hoxe.'
                            : 'Ya lo hicisteis hoy.'),
                    style: const TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.w800,
                      color: AppTheme.tinta,
                      height: 1.3,
                    ),
                  ),
                ),
                TextButton(
                  onPressed: onComezar,
                  child: Text(isGl ? 'Velo' : 'Verlo'),
                ),
              ],
            ),
          if (conEscena) ...[
            const SizedBox(height: 16),
            _Taboleiro(
              escena: e,
              language: language,
              audioService: audioService,
            ),
          ],
          const SizedBox(height: 12),
          Container(
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(
              color: const Color(0x99FFFFFF),
              borderRadius: BorderRadius.circular(20),
            ),
            // Entera: cortada con puntos suspensivos se perdía justo el título
            // del cuento, que es lo que une el juego con la escuela.
            child: Text(
              conEscena
                  ? '${fam.momento.resolve(language)}: '
                      '${_comezo(fam.rutinaFogar.resolve(language))}'
                  : _comezo(fam.rutinaFogar.resolve(language)),
              key: const Key('hoxe_xogo_texto'),
              style: const TextStyle(
                fontSize: 15,
                color: AppTheme.tinta,
                height: 1.4,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

/// Las seis casillas del juego, de dos en dos. Con la letra grande del sistema
/// van en una columna, para que nada se corte.
class _Taboleiro extends StatelessWidget {
  const _Taboleiro({
    required this.escena,
    required this.language,
    required this.audioService,
  });

  final EscenaSemana escena;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final porFila = MediaQuery.textScalerOf(context).scale(1) > 1.3 ? 1 : 2;
    final pasos = escena.dialogo;
    return Column(
      children: [
        for (var i = 0; i < pasos.length; i += porFila)
          Padding(
            padding: EdgeInsets.only(top: i == 0 ? 0 : 10),
            child: IntrinsicHeight(
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  for (var j = i; j < i + porFila; j++) ...[
                    if (j > i) const SizedBox(width: 10),
                    Expanded(
                      child: j >= pasos.length
                          ? const SizedBox.shrink()
                          : Entrada(
                              orden: j,
                              child: _PasoEscalonado(
                                key: Key('hoxe_xogo_paso_${j + 1}'),
                                numero: j + 1,
                                total: pasos.length,
                                paso: pasos[j],
                                palabra: escena.palabras[pasos[j].lamina],
                                preguntaId: '${escena.id}/taboleiro/$j',
                                language: language,
                                audioService: audioService,
                              ),
                            ),
                    ),
                  ],
                ],
              ),
            ),
          ),
      ],
    );
  }
}

/// O-20261221-2: un paso de la escalera de Lúa en la tarjeta del juego de
/// hoy: su número, su fase, la pregunta en inglés y lo que significa.
class _PasoEscalonado extends StatelessWidget {
  const _PasoEscalonado({
    super.key,
    required this.numero,
    required this.total,
    required this.paso,
    required this.palabra,
    required this.preguntaId,
    required this.language,
    required this.audioService,
  });

  final String preguntaId;
  final OfflineAudioService? audioService;
  final int numero;
  final int total;
  final PasoDialogo paso;
  final PalabraEscena? palabra;
  final AppLanguage language;

  @override
  Widget build(BuildContext context) {
    final campo = AppTheme.campos[(numero - 1) % AppTheme.campos.length];
    return Container(
      padding: const EdgeInsets.fromLTRB(10, 10, 10, 12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(22),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Container(
            width: double.infinity,
            padding: const EdgeInsets.all(8),
            decoration: BoxDecoration(
              color: campo,
              borderRadius: BorderRadius.circular(16),
            ),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Container(
                  constraints:
                      const BoxConstraints(minWidth: 30, minHeight: 30),
                  alignment: Alignment.center,
                  decoration: const BoxDecoration(
                    color: AppTheme.tinta,
                    shape: BoxShape.circle,
                  ),
                  child: Text(
                    '$numero',
                    style: const TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.w800,
                      color: Colors.white,
                    ),
                  ),
                ),
                const SizedBox(width: 6),
                if (palabra case final w? when w.lamina != null)
                  Expanded(
                    child: Align(
                      alignment: Alignment.topRight,
                      child: FittedBox(
                        fit: BoxFit.scaleDown,
                        child: TocaECelebra(
                          preguntaId: preguntaId,
                          opciones: [
                            OpcionToca(
                              id: w.clave,
                              en: w.en,
                              significado: w.significado,
                              lamina: w.lamina,
                            ),
                          ],
                          language: language,
                          audioService: audioService,
                          onAcerto: (_) {},
                          prefixoClave: 'hoxe_xogo_toca_$numero',
                          senMarco: 78,
                          soImaxe: true,
                        ),
                      ),
                    ),
                  ),
              ],
            ),
          ),
          const SizedBox(height: 8),
          Text(
            'Paso $numero de $total · ${paso.nomeFase.resolve(language)}',
            style: const TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w700,
              color: AppTheme.petroleo,
              height: 1.25,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            paso.en,
            style: const TextStyle(
              fontSize: 15.5,
              fontWeight: FontWeight.w800,
              color: AppTheme.tinta,
              height: 1.25,
            ),
          ),
          const SizedBox(height: 2),
          Text(
            paso.significado.resolve(language),
            style: const TextStyle(
              fontSize: 14,
              color: AppTheme.textSecondary,
              height: 1.3,
            ),
          ),
        ],
      ),
    );
  }
}

/// El inglés de hoy: el núcleo del mes delante y, plegadas debajo, las
/// palabras del día con su voz (el viernes, las veinte del reto).
class _TarxetaPalabras extends StatelessWidget {
  const _TarxetaPalabras({
    required this.plan,
    required this.modeloDoDia,
    required this.nucleo,
    required this.language,
    required this.audioService,
    this.proxecto02,
    this.escena,
  });

  /// O-20261217-2: de 2 a 6, la escena de la semana; `null` en 0-2.
  final EscenaSemana? escena;

  /// Mes y semana del proyecto de 0-2; `null` en el resto de edades.
  final (int, int)? proxecto02;

  final DailyTprPlan plan;
  final List<PezaDaUnidade> nucleo;

  static const _tituloPalabras = LocalizedString(
    gl: 'PALABRAS DE HOXE',
    es: 'PALABRAS DE HOY',
  );
  final DiaDoModeloTpr? modeloDoDia;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    // O-20261109-4 (ACOPROS): en 0-2, las del proyecto, no el banco diario.
    final Widget palabras = proxecto02 != null
        ? PalabrasProxecto02(
            mesCalendario: proxecto02!.$1,
            semana: proxecto02!.$2,
            language: language,
            audioService: audioService,
          )
        : escena != null
            ? PalabrasEscenaSemana(
                escena: escena!,
                language: language,
                audioService: audioService,
              )
            : PalabrasDoDia(
                plan: plan,
                modeloDoDia: modeloDoDia,
                language: language,
                audioService: audioService,
                paraFogar: true,
                detalle: false,
              );
    return Card(
      key: const Key('tarxeta_ingles_de_hoxe_fogar'),
      margin: EdgeInsets.zero,
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              NomesFamilias.ingles.resolve(language).toUpperCase(),
              style: const TextStyle(
                fontSize: 12.5,
                fontWeight: FontWeight.w800,
                letterSpacing: 0.8,
                color: AppTheme.textSecondary,
              ),
            ),
            const SizedBox(height: 2),
            // Las palabras son para la criatura y quien las dice no siempre
            // las sabe: un toque las dice en inglés; dos, lo que quieren decir.
            Text(
              NomesFamilias.inglesToques.resolve(language),
              key: const Key('hoxe_ingles_toques'),
              style: const TextStyle(
                fontSize: 14,
                color: AppTheme.textSecondary,
              ),
            ),
            const SizedBox(height: 6),
            // M3.10 (D1): sin núcleo leído, la tarjeta de siempre. En 0-2
            // (ACOPROS), las palabras del proyecto, a la vista.
            if (nucleo.isEmpty || proxecto02 != null)
              palabras
            // O-20261217-2: de 2 a 6, las de la escena a la vista y, debajo,
            // el núcleo del mes, como estaba.
            else if (escena != null) ...[
              palabras,
              const SizedBox(height: 12),
              NucleoDeHoxe(
                nucleo: nucleo,
                language: language,
                audioService: audioService,
              ),
            ] else ...[
              const SizedBox(height: 4),
              NucleoDeHoxe(
                nucleo: nucleo,
                language: language,
                audioService: audioService,
              ),
              const SizedBox(height: 10),
              PalabrasDoDiaPlegadas(
                titulo: _tituloPalabras.resolve(language),
                language: language,
                child: palabras,
              ),
            ],
          ],
        ),
      ),
    );
  }
}

/// La puerta de «Ponte ao día»: para quien llega nuevo al curso, cuántas
/// palabras de antes dan por sabidas las asambleas de este mes.
class _FilaPonteAoDia extends StatelessWidget {
  const _FilaPonteAoDia({
    required this.ponte,
    required this.cantas,
    required this.mes,
    required this.language,
    required this.onTap,
  });

  final PonteAoDia ponte;
  final int cantas;
  final int mes;
  final AppLanguage language;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final nomeMes = nomeDoMes[mes]?.resolve(language).toLowerCase() ?? '';
    final entrada = ponte
        .texto('casa', 'entrada')
        .resolve(language)
        .replaceAll('{n}', '$cantas')
        .replaceAll('{mes}', nomeMes);
    return Card(
      margin: EdgeInsets.zero,
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        key: const Key('hoxe_ponte_ao_dia'),
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(14),
          child: Row(
            children: [
              Container(
                width: 48,
                height: 48,
                decoration: BoxDecoration(
                  color: context.acentoTint,
                  borderRadius: BorderRadius.circular(14),
                ),
                child: Icon(
                  Icons.update_rounded,
                  color: context.acento,
                  size: 26,
                ),
              ),
              const SizedBox(width: 14),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      ponte
                          .texto('casa', 'titulo')
                          .resolve(language)
                          .toUpperCase(),
                      style: const TextStyle(
                        fontSize: 12,
                        fontWeight: FontWeight.w800,
                        letterSpacing: 0.8,
                        color: AppTheme.textSecondary,
                      ),
                    ),
                    const SizedBox(height: 2),
                    Text(
                      entrada,
                      style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w600,
                        color: AppTheme.textPrimary,
                        height: 1.3,
                      ),
                    ),
                  ],
                ),
              ),
              const Icon(
                Icons.chevron_right_rounded,
                color: AppTheme.textSecondary,
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _VolvenHoxeCard extends StatelessWidget {
  const _VolvenHoxeCard({
    required this.nenoId,
    required this.vencidasTotais,
    required this.tarxetas,
    required this.pezas,
    required this.store,
    required this.agora,
    required this.language,
    required this.audioService,
  });

  final String nenoId;
  final int vencidasTotais;
  final List<FSRSCard> tarxetas;
  final Map<String, PezaDaLeccion> pezas;
  final CriancasStore store;
  final DateTime agora;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;
    final moitas = vencidasTotais > 6;
    return Container(
      key: const Key('volven_hoxe_card'),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              Icon(Icons.replay_rounded, color: acento, size: 22),
              const SizedBox(width: 8),
              Expanded(
                child: Text(
                  isGl ? 'Volven hoxe' : 'Vuelven hoy',
                  key: const Key('volven_hoxe_titulo'),
                  style: TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.w800,
                    color: acento,
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 6),
          Text(
            moitas
                ? (isGl
                    ? 'Hoxe non entran palabras novas: hai $vencidasTotais palabras vencidas para repasar con calma.'
                    : 'Hoy no entran palabras nuevas: hay $vencidasTotais palabras vencidas para repasar con calma.')
                : (isGl
                    ? 'Palabras doutros días para lembrar xuntos. Marca o que ves sen pantalla para o neno.'
                    : 'Palabras de otros días para recordar juntos. Marca lo que ves sin pantalla para el niño.'),
            key: moitas ? const Key('volven_hoxe_sen_novas') : null,
            style: const TextStyle(
              fontSize: 14,
              color: AppTheme.textSecondary,
              height: 1.35,
            ),
          ),
          const SizedBox(height: 10),
          for (var i = 0; i < tarxetas.length; i++) ...[
            if (i > 0) const Divider(height: 16, color: AppTheme.border),
            _FilaVolvenHoxe(
              nenoId: nenoId,
              tarxeta: tarxetas[i],
              peza: pezas[CriancasStore.claveRepaso(tarxetas[i].lemma)],
              store: store,
              agora: agora,
              language: language,
              audioService: audioService,
            ),
          ],
        ],
      ),
    );
  }
}

class _FilaVolvenHoxe extends StatelessWidget {
  const _FilaVolvenHoxe({
    required this.nenoId,
    required this.tarxeta,
    required this.peza,
    required this.store,
    required this.agora,
    required this.language,
    required this.audioService,
  });

  final String nenoId;
  final FSRSCard tarxeta;
  final PezaDaLeccion? peza;
  final CriancasStore store;
  final DateTime agora;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final en = peza?.en ?? tarxeta.lemma;
    final significado = peza?.significado;
    final lamina = peza?.lamina;
    final xesto = peza?.xesto?.resolve(language);

    Widget boton(Observacion o, String texto) {
      return Expanded(
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 2),
          child: Semantics(
            button: true,
            label: '$en: $texto',
            child: Material(
              key: ValueKey('volven_marcar_${tarxeta.lemma}_${o.name}'),
              color: Colors.white,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(12),
                side: const BorderSide(color: AppTheme.border),
              ),
              child: InkWell(
                borderRadius: BorderRadius.circular(12),
                onTap: () => store.repasar(nenoId, en, o, agora: agora),
                child: ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 48),
                  child: Center(
                    child: Padding(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 6,
                        vertical: 8,
                      ),
                      child: Text(
                        texto,
                        textAlign: TextAlign.center,
                        style: const TextStyle(
                          fontSize: 13,
                          fontWeight: FontWeight.w700,
                          color: AppTheme.textPrimary,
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
    }

    return Column(
      key: ValueKey('volven_hoxe_${tarxeta.lemma}'),
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Row(
          crossAxisAlignment: CrossAxisAlignment.center,
          children: [
            if (lamina != null) ...[
              LaminaPalabra(
                clave: lamina,
                significado: significado?.resolve(language) ?? en,
                lang: language,
                ancho: 48,
              ),
              const SizedBox(width: 10),
            ],
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  BotonEscuchar(
                    audioService: audioService,
                    texto: en,
                    language: AppLanguage.en,
                    interfaz: language,
                    style: estiloIngles(en, paraNeno: true),
                    comoChip: true,
                    colorChip: context.acento,
                    descripcion: en,
                    significado: significado,
                    onEscoitar: () => store.rexistrarEscoita(nenoId, en),
                  ),
                  Builder(
                    builder: (context) {
                      final phonetic = PhoneticVisemeLexicon.resolve(en)
                          .phoneticFor(language);
                      final meaning = (significado ?? Significados.de(en))
                              ?.resolve(language) ??
                          '';
                      if (phonetic.isEmpty && meaning.isEmpty) {
                        return const SizedBox.shrink();
                      }
                      return Padding(
                        padding: const EdgeInsets.only(top: 4),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            if (phonetic.isNotEmpty)
                              Text(
                                '[$phonetic]',
                                style: TextStyle(
                                  fontSize: 14,
                                  fontWeight: FontWeight.w700,
                                  color: context.acento,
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
                  const SizedBox(height: 4),
                  Text(
                    TarxetaMarcarPalabra.textoEscoitas(
                      store.escoitasDe(nenoId, en),
                      language,
                    ),
                    key: ValueKey('escoitas_${CriancasStore.claveRepaso(en)}'),
                    style: const TextStyle(
                      fontSize: 14,
                      fontWeight: FontWeight.w700,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                  if (xesto != null) ...[
                    const SizedBox(height: 4),
                    Text(
                      xesto,
                      style: const TextStyle(
                        fontSize: 14,
                        color: AppTheme.textSecondary,
                        height: 1.3,
                      ),
                    ),
                  ],
                ],
              ),
            ),
          ],
        ),
        const SizedBox(height: 8),
        ConTextosRexistro(
          language: language,
          builder: (context, t) {
            final botons = [
              for (final o in Observacion.values) boton(o, t(o.name)),
            ];
            // Con letra grande, uno debajo de otro: ninguna palabra partida.
            if (MediaQuery.textScalerOf(context).scale(13) > 17) {
              return Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  for (final b in botons)
                    Padding(
                      padding: const EdgeInsets.only(bottom: 4),
                      child: Row(children: [b]),
                    ),
                ],
              );
            }
            return Row(children: botons);
          },
        ),
      ],
    );
  }
}

class _LuaPreguntaCard extends StatelessWidget {
  const _LuaPreguntaCard({
    required this.neno,
    required this.semana,
    required this.palabras,
    required this.store,
    required this.agora,
    required this.language,
    required this.audioService,
  });

  final Crianza neno;
  final String semana;
  final List<PezaDaLeccion> palabras;
  final CriancasStore store;
  final DateTime agora;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;
    return Container(
      key: const Key('lua_pregunta_card'),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              const LuaValeria(ancho: 32, cara: CaraLua.love),
              const SizedBox(width: 8),
              Expanded(
                child: Text(
                  'Lúa pregunta',
                  key: const Key('lua_pregunta_titulo'),
                  style: TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.w800,
                    color: acento,
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 6),
          Text(
            isGl
                ? 'Tres palabras desta semana para ${neno.nome}.'
                : 'Tres palabras de esta semana para ${neno.nome}.',
            style: const TextStyle(
              fontSize: 14,
              color: AppTheme.textSecondary,
              height: 1.35,
            ),
          ),
          const SizedBox(height: 8),
          IntroRexistro(language: language),
          for (var i = 0; i < palabras.length; i++) ...[
            if (i > 0) const SizedBox(height: 8),
            TarxetaMarcarPalabra(
              key: ValueKey('lua_pregunta_card_${palabras[i].en}'),
              peza: palabras[i],
              store: store,
              crianzaId: neno.id,
              semana: semana,
              language: language,
              audioService: audioService,
              agora: agora,
              prefixoBoton: 'lua_pregunta',
            ),
          ],
          const SizedBox(height: 10),
          ApoioRexistro(language: language),
        ],
      ),
    );
  }
}

class _CapaSemanalCard extends StatelessWidget {
  const _CapaSemanalCard({
    required this.capaKey,
    required this.capaObj,
    required this.language,
    this.audioService,
  });

  final String capaKey;
  final CapaSemanal capaObj;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;
    final etiquetaCapa = switch (capaKey) {
      'mais' => isGl ? 'Capa · Máis' : 'Capa · Más',
      'apoio' => isGl ? 'Capa · Apoio' : 'Capa · Apoyo',
      _ => 'Capa · Núcleo',
    };
    final sigCapa = capaObj.en.isEmpty ? null : Significados.de(capaObj.en);
    return Container(
      key: ValueKey('capa_semanal_$capaKey'),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              Container(
                padding:
                    const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                decoration: BoxDecoration(
                  color: acento.withValues(alpha: 0.10),
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: acento.withValues(alpha: 0.35)),
                ),
                child: Text(
                  etiquetaCapa,
                  key: ValueKey('capa_semanal_titulo_$capaKey'),
                  style: const TextStyle(
                    fontSize: 14,
                    fontWeight: FontWeight.w800,
                    color: AppTheme.textPrimary,
                  ),
                ),
              ),
            ],
          ),
          if (capaObj.texto.resolve(language).isNotEmpty) ...[
            const SizedBox(height: 8),
            Text(
              capaObj.texto.resolve(language),
              key: ValueKey('capa_semanal_texto_$capaKey'),
              style: const TextStyle(
                fontSize: 15,
                color: AppTheme.textPrimary,
                height: 1.35,
              ),
            ),
          ],
          if (capaObj.en.isNotEmpty) ...[
            const SizedBox(height: 8),
            BotonEscuchar(
              key: ValueKey('capa_semanal_audio_$capaKey'),
              audioService: audioService,
              texto: capaObj.en,
              language: AppLanguage.en,
              interfaz: language,
              style: estiloIngles(capaObj.en, paraNeno: true),
              conVozLenta: true,
              comoChip: true,
              colorChip: acento,
              descripcion: capaObj.en,
              significado: sigCapa,
            ),
            if (sigCapa case final sc?)
              if (sc.resolve(language).isNotEmpty) ...[
                const SizedBox(height: 4),
                Text(
                  sc.resolve(language),
                  style: const TextStyle(
                    fontSize: 14,
                    color: AppTheme.textSecondary,
                    height: 1.3,
                  ),
                ),
              ],
          ],
          if (capaObj.pezas.isNotEmpty) ...[
            const SizedBox(height: 10),
            for (var i = 0; i < capaObj.pezas.length; i++) ...[
              if (i > 0) const SizedBox(height: 8),
              Builder(
                builder: (context) {
                  final p = capaObj.pezas[i];
                  final sig = p.significado ?? Significados.de(p.en);
                  final sigTxt = sig?.resolve(language) ?? '';
                  final xestoTxt = p.xesto?.resolve(language) ?? '';
                  return Container(
                    key: ValueKey('capa_peza_${capaKey}_${p.en}'),
                    padding: const EdgeInsets.all(10),
                    decoration: BoxDecoration(
                      color: AppTheme.pageBg,
                      borderRadius: BorderRadius.circular(14),
                      border: Border.all(color: AppTheme.border),
                    ),
                    child: Row(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        if (p.lamina case final lam?)
                          if (lam.isNotEmpty) ...[
                            LaminaPalabra(
                              clave: lam,
                              significado: sigTxt.isNotEmpty ? sigTxt : p.en,
                              lang: language,
                              ancho: 60,
                            ),
                            const SizedBox(width: 10),
                          ],
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              BotonEscuchar(
                                audioService: audioService,
                                texto: p.en,
                                language: AppLanguage.en,
                                interfaz: language,
                                style: estiloIngles(p.en, paraNeno: true),
                                conVozLenta: true,
                                comoChip: true,
                                colorChip: acento,
                                descripcion: p.en,
                                significado: sig,
                              ),
                              Builder(
                                builder: (context) {
                                  final phonetic =
                                      PhoneticVisemeLexicon.resolve(p.en)
                                          .phoneticFor(language);
                                  if (phonetic.isEmpty) {
                                    return const SizedBox.shrink();
                                  }
                                  return Padding(
                                    padding: const EdgeInsets.only(top: 4),
                                    child: Text(
                                      '[$phonetic]',
                                      style: TextStyle(
                                        fontSize: 14,
                                        fontWeight: FontWeight.w700,
                                        color: acento,
                                      ),
                                    ),
                                  );
                                },
                              ),
                              if (sigTxt.isNotEmpty) ...[
                                const SizedBox(height: 4),
                                Text(
                                  sigTxt,
                                  style: const TextStyle(
                                    fontSize: 14,
                                    fontWeight: FontWeight.w600,
                                    color: AppTheme.textPrimary,
                                    height: 1.3,
                                  ),
                                ),
                              ],
                              if (xestoTxt.isNotEmpty) ...[
                                const SizedBox(height: 2),
                                Text(
                                  xestoTxt,
                                  style: const TextStyle(
                                    fontSize: 14,
                                    color: AppTheme.textSecondary,
                                    height: 1.3,
                                  ),
                                ),
                              ],
                            ],
                          ),
                        ),
                      ],
                    ),
                  );
                },
              ),
            ],
          ],
        ],
      ),
    );
  }
}

(Crianza, Crianza)? _parellaIrmans(List<Crianza> criancas) {
  if (criancas.length < 2) return null;
  const orde = CatalogoRetoIrmans.ordeCursos;
  final ordenadas = [...criancas]
    ..sort((a, b) => orde.indexOf(a.curso).compareTo(orde.indexOf(b.curso)));
  final menor = ordenadas.first;
  for (var i = ordenadas.length - 1; i > 0; i--) {
    if (ordenadas[i].curso != menor.curso) {
      return (menor, ordenadas[i]);
    }
  }
  return null;
}

class _RutinasFogarCard extends StatelessWidget {
  const _RutinasFogarCard({
    required this.neno,
    required this.rutinas,
    required this.store,
    required this.language,
    this.audioService,
  });

  final Crianza neno;
  final Map<String, RutinaFogar> rutinas;
  final CriancasStore store;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  static const _titulos = <String, (String, String)>{
    'bano': ('No baño', 'En el baño'),
    'comida': ('Na comida', 'En la comida'),
    'coche': ('No coche', 'En el coche'),
    'vestirse': ('Ao vestirse', 'Al vestirse'),
    'durmir': ('Antes de durmir', 'Antes de dormir'),
    'parque': ('No parque', 'En el parque'),
  };

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final acento = context.acento;
    final elixidas = neno.rutinas.isEmpty ? const ['bano'] : neno.rutinas;
    final visibles = [
      for (final rk in elixidas)
        if (rutinas[rk] case final r?) (rk, r),
    ];
    if (visibles.isEmpty) return const SizedBox.shrink();
    return Container(
      key: const Key('rutinas_fogar_card'),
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
                ? 'Nas túas rutinas · ${neno.nome}'
                : 'En tus rutinas · ${neno.nome}',
            key: const Key('rutinas_fogar_titulo'),
            style: TextStyle(
              fontSize: 15,
              fontWeight: FontWeight.w800,
              color: acento,
            ),
          ),
          const SizedBox(height: 8),
          for (var i = 0; i < visibles.length; i++) ...[
            if (i > 0) const SizedBox(height: 10),
            Builder(
              builder: (context) {
                final rk = visibles[i].$1;
                final r = visibles[i].$2;
                final nomes = _titulos[rk] ?? (rk, rk);
                return Container(
                  key: ValueKey('rutina_fogar_$rk'),
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: AppTheme.pageBg,
                    borderRadius: BorderRadius.circular(14),
                    border: Border.all(color: AppTheme.border),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        isGl ? nomes.$1 : nomes.$2,
                        style: const TextStyle(
                          fontSize: 13.5,
                          fontWeight: FontWeight.w800,
                          color: AppTheme.textPrimary,
                        ),
                      ),
                      const SizedBox(height: 4),
                      Text(
                        r.texto.resolve(language),
                        style: const TextStyle(
                          fontSize: 14,
                          color: AppTheme.textPrimary,
                          height: 1.35,
                        ),
                      ),
                      const SizedBox(height: 4),
                      Text(
                        r.xesto.resolve(language),
                        style: const TextStyle(
                          fontSize: 14,
                          color: AppTheme.textSecondary,
                          height: 1.3,
                        ),
                      ),
                      if (r.en.isNotEmpty) ...[
                        const SizedBox(height: 6),
                        BotonEscuchar(
                          key: ValueKey('rutina_audio_$rk'),
                          audioService: audioService,
                          texto: r.en,
                          language: AppLanguage.en,
                          interfaz: language,
                          style: estiloIngles(r.en, paraNeno: true),
                          comoChip: true,
                          colorChip: acento,
                          onEscoitar: () => store.rexistrarEscoita(
                            neno.id,
                            r.en,
                          ),
                        ),
                      ],
                    ],
                  ),
                );
              },
            ),
          ],
        ],
      ),
    );
  }
}

class _RetoIrmansCard extends StatefulWidget {
  const _RetoIrmansCard({
    required this.menor,
    required this.maior,
    required this.peza,
    required this.mesCalendario,
    required this.semanaDoMes,
    required this.leccions,
    required this.store,
    required this.agora,
    required this.language,
    this.audioService,
  });

  final Crianza menor;
  final Crianza maior;
  final RetoIrmansPeza peza;
  final int mesCalendario;
  final int semanaDoMes;
  final Leccions? leccions;
  final CriancasStore store;
  final DateTime agora;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  @override
  State<_RetoIrmansCard> createState() => _RetoIrmansCardState();
}

class _RetoIrmansCardState extends State<_RetoIrmansCard> {
  // Nada premarcado: solo se apunta lo que la persona adulta toque.
  Observacion? _obsMenor;
  Observacion? _obsMaior;

  (String, String?) _palabraDoMaior() {
    if (widget.maior.curso == widget.peza.cursoMaior) {
      return (
        widget.peza.palabraMaior.en,
        widget.peza.steamMaior.resolve(widget.language),
      );
    }
    final lec = widget.leccions;
    if (lec != null) {
      const meses = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6];
      final mIdx = meses.indexOf(widget.mesCalendario);
      final us = lec.unidades[widget.maior.curso];
      if (us != null && mIdx >= 0 && mIdx < us.length) {
        final u = us[mIdx];
        final sIdx = (widget.semanaDoMes - 1).clamp(0, u.leccions.length - 1);
        final l = u.leccions[sIdx];
        final cands = [
          ...l.novas,
          ...l.repasa,
          ...l.xaSabe,
        ];
        if (cands.isNotEmpty) {
          return (
            cands.first.en,
            u.steam?.resolve(widget.language) ??
                u.titulo.resolve(widget.language),
          );
        }
      }
    }
    return (
      widget.peza.palabraMaior.en,
      widget.peza.steamMaior.resolve(widget.language),
    );
  }

  Widget _selectorNeno(
    String nome,
    String curso,
    String palabra,
    Observacion? actual,
    ValueChanged<Observacion> onSelect,
    String prefixo,
  ) {
    final opciones = <(Observacion, String)>[
      (Observacion.aindaNon, '${prefixo}_ainda'),
      (Observacion.entende, '${prefixo}_entende'),
      (Observacion.di, '${prefixo}_di'),
    ];
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          '$nome (${NomesFamilias.idade(curso).resolve(widget.language)}): «$palabra»',
          style: const TextStyle(
            fontSize: 13.5,
            fontWeight: FontWeight.w700,
            color: AppTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 6),
        ConTextosRexistro(
          language: widget.language,
          builder: (context, t) => Wrap(
            spacing: 6,
            runSpacing: 6,
            children: [
              for (final op in opciones)
                ChoiceChip(
                  key: ValueKey(op.$2),
                  label: Text(t(op.$1.name)),
                  selected: actual == op.$1,
                  onSelected: (_) => onSelect(op.$1),
                  materialTapTargetSize: MaterialTapTargetSize.padded,
                ),
            ],
          ),
        ),
      ],
    );
  }

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: widget.store,
      builder: (context, _) {
        final isGl = widget.language == AppLanguage.gl;
        final acento = context.acento;
        final chave =
            '${widget.peza.cursoMenor}__${widget.peza.cursoMaior}/${widget.mesCalendario}/${widget.semanaDoMes}';
        final feito = widget.store.retoIrmansFeito(chave);
        final infoMaior = _palabraDoMaior();

        if (feito) {
          return Container(
            key: const Key('reto_irmans_feito'),
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
            decoration: BoxDecoration(
              color: AppTheme.pageBg,
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: AppTheme.border),
            ),
            child: Text(
              isGl
                  ? 'Reto de irmáns desta semana feito (${widget.maior.nome} e ${widget.menor.nome}).'
                  : 'Reto de hermanos de esta semana hecho (${widget.maior.nome} y ${widget.menor.nome}).',
              style: const TextStyle(
                fontSize: 13.5,
                color: AppTheme.textSecondary,
              ),
            ),
          );
        }

        return Container(
          key: const Key('reto_irmans_card'),
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(18),
            border: Border.all(color: AppTheme.border),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Row(
                children: [
                  const LuaValeria(ancho: 30, cara: CaraLua.love),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(
                      isGl ? 'Reto de irmáns' : 'Reto de hermanos',
                      key: const Key('reto_irmans_titulo'),
                      style: TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.w800,
                        color: acento,
                      ),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 4),
              Text(
                widget.peza.titulo.resolve(widget.language),
                style: const TextStyle(
                  fontSize: 13.5,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.textSecondary,
                ),
              ),
              const SizedBox(height: 6),
              Text(
                widget.peza.instrucion.resolve(widget.language),
                style: const TextStyle(
                  fontSize: 14,
                  color: AppTheme.textPrimary,
                  height: 1.35,
                ),
              ),
              if (widget.maior.curso != widget.peza.cursoMaior &&
                  infoMaior.$2 != null) ...[
                const SizedBox(height: 4),
                Text(
                  isGl
                      ? '${widget.maior.nome} suma tamén «${infoMaior.$1}» (${infoMaior.$2}).'
                      : '${widget.maior.nome} suma también «${infoMaior.$1}» (${infoMaior.$2}).',
                  style: const TextStyle(
                    fontSize: 13.5,
                    color: AppTheme.textSecondary,
                  ),
                ),
              ],
              const SizedBox(height: 8),
              BotonEscuchar(
                key: const Key('reto_irmans_audio'),
                audioService: widget.audioService,
                texto: widget.peza.fraseEn,
                language: AppLanguage.en,
                interfaz: widget.language,
                style: estiloIngles(widget.peza.fraseEn, paraNeno: true),
                comoChip: true,
                colorChip: acento,
                descripcion: widget.peza.fraseEn,
                significado: widget.peza.fraseSignificado,
              ),
              const SizedBox(height: 10),
              _selectorNeno(
                widget.maior.nome,
                widget.maior.curso,
                infoMaior.$1,
                _obsMaior,
                (o) => setState(() => _obsMaior = o),
                'reto_irmans_maior',
              ),
              const SizedBox(height: 8),
              _selectorNeno(
                widget.menor.nome,
                widget.menor.curso,
                widget.peza.palabraMenor.en,
                _obsMenor,
                (o) => setState(() => _obsMenor = o),
                'reto_irmans_menor',
              ),
              const SizedBox(height: 10),
              ConstrainedBox(
                constraints: const BoxConstraints(minHeight: 48),
                child: FilledButton(
                  key: const Key('reto_irmans_gardar'),
                  onPressed: () {
                    widget.store.rexistrarRetoIrmans(
                      chave: chave,
                      idMenor: widget.menor.id,
                      semanaMenor: CriancasStore.semana(
                        widget.menor.curso,
                        widget.mesCalendario,
                        widget.semanaDoMes,
                      ),
                      palabraMenor: widget.peza.palabraMenor.en,
                      obsMenor: _obsMenor,
                      idMaior: widget.maior.id,
                      semanaMaior: CriancasStore.semana(
                        widget.maior.curso,
                        widget.mesCalendario,
                        widget.semanaDoMes,
                      ),
                      palabraMaior: infoMaior.$1,
                      obsMaior: _obsMaior,
                      agora: widget.agora,
                    );
                  },
                  child: Text(
                    isGl ? 'Gardar reto dos dous' : 'Guardar reto de los dos',
                  ),
                ),
              ),
            ],
          ),
        );
      },
    );
  }
}
