import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/iconos_contenido.dart';
import '../../../core/brand/lua_pixel.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/storage/calendario_store.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../data/models/calendario_model.dart';
import '../../../data/models/dia_calendario_dual_model.dart';
import '../../../data/models/steam_model.dart';
import '../../../data/models/tpr_curriculum_scheduler.dart';
import '../../../data/repositories/calendario_repository.dart';
import '../../../data/repositories/content_repository.dart';
import '../../docentes/widgets/hoxe_na_aula.dart';
import '../../steam/widgets/steam_comun.dart';
import '../../steam/widgets/steam_no_calendario.dart';
import '../../../data/models/leccion_model.dart';
import '../../leccions/widgets/leccion_da_semana.dart';
import '../widgets/nucleo_do_mes.dart';
import '../widgets/palabras_do_dia.dart';

/// Calendario Escolar Completo para o Fogar (Familias).
///
/// Ofrece ás familias unha experiencia curricular análoga e simétrica á do profesorado:
/// - 5 cursos escolares diferenciados (0-2, 2-3, 3-4, 4-5, 5-6 anos).
/// - Seis anos de traxecto: cada curso cos seus dez meses (Setembro a Xuño),
///   co tema, a rutina e o inglés DESE curso.
/// - Reixa de calendario escolar mensual de 20 días lectivos (4 semanas x 5 días).
/// - Selección directa por día, con rutina de 3 min, momento do día, frase de conexión
///   coa asemblea de aula e reto TPR oral en inglés con reprodución de son nativo.
/// - Rexistro 1-toque no CalendarioStore e seguimento de racha.
class CalendarioFogarScreen extends StatefulWidget {
  final ContentRepository repository;
  final CalendarioStore store;
  final AppLanguage initialLanguage;
  final OfflineAudioService? audioService;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final String? initialCursoId;

  /// Para los tests: el día que se quiere ver. Por defecto, hoy.
  final DateTime? agora;

  const CalendarioFogarScreen({
    super.key,
    required this.repository,
    required this.store,
    this.initialLanguage = AppLanguage.gl,
    this.audioService,
    this.onLanguageChanged,
    this.initialCursoId,
    this.agora,
  });

  @override
  State<CalendarioFogarScreen> createState() => _CalendarioFogarScreenState();
}

class _CalendarioFogarScreenState extends State<CalendarioFogarScreen> {
  late AppLanguage _language;
  late String _cursoSeleccionado;
  late int _mesIndex; // 0..9 (Setembro=0..Xuño=9)
  int _semana = 1; // 1..4
  int _diaSemana = 1; // 1..5 (Luns a Venres)
  List<DiaCalendarioDual> _diasDoMes = const [];
  CalendarioContenido? _contenido;
  bool _isLoading = true;
  bool _amosarReixaCompleta = true;
  final List<GlobalKey> _chavesMeses =
      List.generate(_mesesNomes.length, (_) => GlobalKey());

  static const List<Map<String, String>> _cursos = [
    {'id': 'curso_0_2', 'gl': '0-2 anos (Nido)', 'es': '0-2 años (Nido)'},
    {
      'id': 'curso_2_3',
      'gl': '2-3 anos (Maternal)',
      'es': '2-3 años (Maternal)'
    },
    {
      'id': 'curso_3_4',
      'gl': '3-4 anos (4.º Infantil)',
      'es': '3-4 años (4.º Infantil)'
    },
    {
      'id': 'curso_4_5',
      'gl': '4-5 anos (5.º Infantil)',
      'es': '4-5 años (5.º Infantil)'
    },
    {
      'id': 'curso_5_6',
      'gl': '5-6 anos (6.º Infantil)',
      'es': '5-6 años (6.º Infantil)'
    },
  ];

  static const List<Map<String, String>> _mesesNomes = [
    {'gl': 'Setembro', 'es': 'Septiembre'},
    {'gl': 'Outubro', 'es': 'Octubre'},
    {'gl': 'Novembro', 'es': 'Noviembre'},
    {'gl': 'Decembro', 'es': 'Diciembre'},
    {'gl': 'Xaneiro', 'es': 'Enero'},
    {'gl': 'Febreiro', 'es': 'Febrero'},
    {'gl': 'Marzo', 'es': 'Marzo'},
    {'gl': 'Abril', 'es': 'Abril'},
    {'gl': 'Maio', 'es': 'Mayo'},
    {'gl': 'Xuño', 'es': 'Junio'},
  ];

  static const List<Map<String, String>> _diasSemanaNomes = [
    {'gl': 'Luns', 'es': 'Lunes'},
    {'gl': 'Martes', 'es': 'Martes'},
    {'gl': 'Mércores', 'es': 'Miércoles'},
    {'gl': 'Xoves', 'es': 'Jueves'},
    {'gl': 'Venres', 'es': 'Viernes'},
  ];

  @override
  void initState() {
    super.initState();
    // P11: la lección de cada semana, en la ficha del día.
    if (Leccions.lidas == null) {
      Leccions.cargar().then((_) {
        if (mounted) setState(() {});
      }, onError: (_) {});
    }
    _language = widget.initialLanguage;
    _cursoSeleccionado = widget.initialCursoId ?? _cursos.first['id']!;
    // Abre no día que toca, coa MESMA conta que «Hoxe na aula»: antes abría
    // sempre en setembro e, de outubro a xuño, a familia lía o xogo doutro mes
    // sen aviso.
    final hoxe = diaDoCursoParaHoxe(agora: widget.agora).dia;
    _mesIndex = _indiceDoMes(hoxe.mesCalendario);
    _semana = hoxe.semana;
    _diaSemana = hoxe.dia;

    CalendarioContenido.cargar().then((c) {
      if (mounted) {
        setState(() => _contenido = c);
      }
    });

    // El inglés del curso: las palabras de cada día y los totales de cada
    // trimestre. Aparte y sin esperar: la rutina de casa se pinta igual.
    if (widget.repository.rexistroFrasesSync == null) {
      widget.repository.loadRexistroFrases().then((_) {
        if (mounted) setState(() {});
      });
    }
    if (widget.repository.programaTprSync == null) {
      widget.repository.loadProgramaTpr().then((_) {
        if (mounted) setState(() {});
      });
    }

    _cargarDias();
  }

  /// Leva á vista, na tira, a pastilla do mes elixido.
  // En el Portal Familias el calendario es una pestaña: si la lengua cambia
  // en otra, al volver aquí tiene que estar en la nueva.
  @override
  void didUpdateWidget(covariant CalendarioFogarScreen oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.initialLanguage != widget.initialLanguage) {
      _language = widget.initialLanguage;
    }
  }

  void _amosarMesElixido() {
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final ctx = _chavesMeses[_mesIndex].currentContext;
      final pastilla = ctx?.findRenderObject();
      if (!mounted || ctx == null || pastilla == null) return;
      // Só a tira de meses: `Scrollable.ensureVisible` moveríaas todas, e a
      // páxina saltaría ao cambiar de curso coa lista un pouco baixada.
      Scrollable.of(ctx).position.ensureVisible(pastilla, alignment: 0.5);
    });
  }

  Future<void> _cargarDias() async {
    setState(() => _isLoading = true);
    final mesNumero = _mesIndex + 1;
    final dias = await widget.repository.loadCalendarioDias(
      cursoId: _cursoSeleccionado,
      mes: mesNumero,
    );
    if (!mounted) return;
    setState(() {
      _diasDoMes = dias;
      _isLoading = false;
    });
    _amosarMesElixido();
  }

  DiaCalendarioDual? get _diaActual {
    for (final d in _diasDoMes) {
      if (d.semanaNumero == _semana && d.diaSemanaNumero == _diaSemana) {
        return d;
      }
    }
    return _diasDoMes.isNotEmpty ? _diasDoMes.first : null;
  }

  /// O mes do curso elixido: o seu tema, a súa rutina e o seu inglés. Antes
  /// era o mesmo mes xenérico para as cinco idades.
  MesCurricular? get _mesCurricularActual {
    final contenido = _contenido;
    if (contenido == null) return null;
    for (final m in contenido.trayecto) {
      if (m.cursoId == _cursoSeleccionado && m.mesDoCurso == _mesIndex + 1) {
        return m;
      }
    }
    final meses = contenido.meses;
    return _mesIndex < meses.length ? meses[_mesIndex] : null;
  }

  /// A sesión STEAM que cae neste mes do curso elixido, se a hai.
  List<SteamUnit> get _steamDoMes => widget.repository.getSteamUnitsDoMes(
        cursoId: _cursoSeleccionado,
        mes: _mesIndex + 1,
      );

  @override
  Widget build(BuildContext context) {
    final lang = _language;
    final isGl = lang == AppLanguage.gl;
    final dia = _diaActual;
    final mesCurricular = _mesCurricularActual;
    final estadoHoy = widget.store.estadoParaFecha(DateTime.now());
    final bool feitoHoxe = estadoHoy == EstadoEstimulacion.soloHogar ||
        estadoHoy == EstadoEstimulacion.dobleEstimulacion;

    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        // «Calendario Escolar no Fogar» no cabe a 360 px junto al icono de la
        // vista y el selector de lengua.
        titulo: isGl ? 'Calendario' : 'Calendario',
        language: _language,
        onLanguageChanged: (newLang) {
          setState(() => _language = newLang);
          widget.onLanguageChanged?.call(newLang);
        },
        accions: [
          IconButton(
            tooltip: isGl
                ? 'Cambiar vista de calendario'
                : 'Cambiar vista de calendario',
            icon: Icon(
              _amosarReixaCompleta
                  ? Icons.calendar_view_month_rounded
                  : Icons.view_day_rounded,
              color: Colors.white,
            ),
            onPressed: () {
              setState(() => _amosarReixaCompleta = !_amosarReixaCompleta);
            },
          ),
        ],
      ),
      body: SafeArea(
        child: _isLoading
            ? const Center(child: CircularProgressIndicator())
            : ListView(
                padding: const EdgeInsets.fromLTRB(16, 12, 16, 24),
                children: [
                  // 1. Selector Horizontal de Curso Escolar
                  SingleChildScrollView(
                    scrollDirection: Axis.horizontal,
                    child: Row(
                      children: _cursos.map((c) {
                        final isSel = _cursoSeleccionado == c['id'];
                        return Padding(
                          padding: const EdgeInsets.only(right: 8),
                          child: ChoiceChip(
                            label: FittedBox(
                              fit: BoxFit.scaleDown,
                              child: Text(isGl ? c['gl']! : c['es']!),
                            ),
                            selected: isSel,
                            onSelected: (selected) {
                              if (selected && _cursoSeleccionado != c['id']) {
                                setState(() => _cursoSeleccionado = c['id']!);
                                _cargarDias();
                              }
                            },
                          ),
                        );
                      }).toList(),
                    ),
                  ),
                  const SizedBox(height: 10),

                  // 2. Selector de Trimestres Curriculares (Estruturación das 3 Etapas)
                  _buildTrimesterBar(isGl),
                  const SizedBox(height: 8),

                  // 3. Os dez meses do curso elixido. Todos construídos (son
                  // dez) para poder levar á vista o do día: se abre en marzo,
                  // a tira non pode quedar en setembro-decembro.
                  SizedBox(
                    height: 38,
                    child: SingleChildScrollView(
                      scrollDirection: Axis.horizontal,
                      child: Row(
                        children: [
                          for (var index = 0;
                              index < _mesesNomes.length;
                              index++)
                            Padding(
                              padding: EdgeInsets.only(
                                  right:
                                      index < _mesesNomes.length - 1 ? 6 : 0),
                              child: _chipDoMes(index, isGl),
                            ),
                        ],
                      ),
                    ),
                  ),
                  const SizedBox(height: 14),

                  // 3. Cadro Resumo do Mes Escolar
                  if (mesCurricular != null) ...[
                    Container(
                      padding: const EdgeInsets.all(14),
                      decoration: BoxDecoration(
                        color: Colors.white,
                        borderRadius: BorderRadius.circular(14),
                        border: Border.all(color: AppTheme.border),
                        boxShadow: [
                          BoxShadow(
                            color: Colors.black.withValues(alpha: 0.03),
                            blurRadius: 6,
                            offset: const Offset(0, 2),
                          ),
                        ],
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            children: [
                              CircleAvatar(
                                radius: 18,
                                backgroundColor: context.acentoTint,
                                child: Icon(
                                  iconoDeContenido(mesCurricular.icono),
                                  color: context.acento,
                                  size: 20,
                                ),
                              ),
                              const SizedBox(width: 10),
                              Expanded(
                                child: Column(
                                  crossAxisAlignment: CrossAxisAlignment.start,
                                  children: [
                                    Text(
                                      // P11: la unidad del plan curricular
                                      // del mes, la misma de la lección.
                                      '${isGl ? _mesesNomes[_mesIndex]["gl"] : _mesesNomes[_mesIndex]["es"]} · ${(_unidadeDoMes?.titulo ?? mesCurricular.centroInteres).resolve(lang)}',
                                      style: TextStyle(
                                        fontSize: 14,
                                        fontWeight: FontWeight.bold,
                                        color: context.acento,
                                      ),
                                    ),
                                    if (_unidadeDoMes == null &&
                                        mesCurricular
                                            .objetivoPedagogico.hasParity) ...[
                                      const SizedBox(height: 2),
                                      Text(
                                        mesCurricular.objetivoPedagogico
                                            .resolve(lang),
                                        style: const TextStyle(
                                          fontSize: 14,
                                          color: AppTheme.textSecondary,
                                        ),
                                        maxLines: 2,
                                        overflow: TextOverflow.ellipsis,
                                      ),
                                    ],
                                  ],
                                ),
                              ),
                            ],
                          ),
                          // El mes es su unidad: lo mismo que ve la docente en
                          // el calendario del aula, sin lo que es del aula.
                          if (mesCurricular.unidade case final unidade?) ...[
                            const SizedBox(height: 12),
                            NucleoDoMes(
                              unidade: unidade,
                              nucleo: widget.repository.nucleoSync(unidade),
                              contraste:
                                  widget.repository.contrasteSync(unidade),
                              language: lang,
                              audioService: widget.audioService,
                              enCasa: true,
                            ),
                          ],
                          if (mesCurricular.ingles.frase.isNotEmpty) ...[
                            const SizedBox(height: 10),
                            Container(
                              padding: const EdgeInsets.symmetric(
                                  horizontal: 10, vertical: 6),
                              decoration: BoxDecoration(
                                color: const Color(0xFFEBF8FF),
                                borderRadius: BorderRadius.circular(8),
                              ),
                              child: Row(
                                children: [
                                  const Icon(Icons.volume_up_rounded,
                                      size: 16, color: Color(0xFF2B6CB0)),
                                  const SizedBox(width: 8),
                                  Expanded(
                                    child: Text(
                                      'English (L3): «${mesCurricular.ingles.frase}»',
                                      style: const TextStyle(
                                        fontSize: 14,
                                        fontWeight: FontWeight.w600,
                                        color: Color(0xFF1A365D),
                                      ),
                                    ),
                                  ),
                                  BotonEscuchar(
                                    audioService: widget.audioService,
                                    texto: mesCurricular.ingles.frase,
                                    language: AppLanguage.en,
                                    interfaz: lang,
                                    compacto: true,
                                  ),
                                ],
                              ),
                            ),
                          ],
                        ],
                      ),
                    ),
                    const SizedBox(height: 14),
                  ],

                  // O día STEAM deste mes, se o hai: con el á vista non fai
                  // falta abrir os vinte días para atopalo.
                  if (_steamDoMes case final steam when steam.isNotEmpty) ...[
                    AvisoSteamDoMes(unidades: steam, language: _language),
                    const SizedBox(height: 14),
                  ],

                  // 4. Reixa de Calendario Escolar Mensual (20 Días Lectivos: 4 Semanas x 5 Días)
                  if (_amosarReixaCompleta) ...[
                    Container(
                      padding: const EdgeInsets.all(12),
                      decoration: BoxDecoration(
                        color: Colors.white,
                        borderRadius: BorderRadius.circular(16),
                        border: Border.all(color: AppTheme.border),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          // Wrap: o título en castelán («CUADRÍCULA ESCOLAR ·
                          // 20 DÍAS LECTIVOS») máis a suxestión desbordaban
                          // 271 px a 400 de ancho.
                          Wrap(
                            spacing: 8,
                            runSpacing: 2,
                            crossAxisAlignment: WrapCrossAlignment.center,
                            children: [
                              Text(
                                isGl
                                    ? 'REIXA ESCOLAR · 20 DÍAS LECTIVOS'
                                    : 'CUADRÍCULA ESCOLAR · 20 DÍAS LECTIVOS',
                                style: const TextStyle(
                                  fontSize: 12,
                                  fontWeight: FontWeight.w800,
                                  color: AppTheme.textSecondary,
                                  letterSpacing: 0.8,
                                ),
                              ),
                              Text(
                                isGl
                                    ? 'Toca un día para abrilo'
                                    : 'Toca un día para abrirlo',
                                style: const TextStyle(
                                  fontSize: 12,
                                  color: AppTheme.textMuted,
                                ),
                              ),
                            ],
                          ),
                          const SizedBox(height: 10),
                          // Cabeceira L, M, M, X, V
                          Row(
                            children: _diasSemanaNomes.map((d) {
                              return Expanded(
                                child: Text(
                                  (isGl ? d['gl']! : d['es']!)
                                      .substring(0, 1)
                                      .toUpperCase(),
                                  textAlign: TextAlign.center,
                                  style: const TextStyle(
                                    fontSize: 12,
                                    fontWeight: FontWeight.bold,
                                    color: AppTheme.textSecondary,
                                  ),
                                ),
                              );
                            }).toList(),
                          ),
                          const SizedBox(height: 6),
                          const Divider(height: 1),
                          const SizedBox(height: 8),

                          // As 4 semanas do mes
                          ...List.generate(4, (semanaIdx) {
                            final semanaNum = semanaIdx + 1;
                            return Padding(
                              padding: const EdgeInsets.only(bottom: 6.0),
                              child: Row(
                                children: List.generate(5, (diaIdx) {
                                  final diaSemanaNum = diaIdx + 1;
                                  final diaGlobalIdx = semanaIdx * 5 + diaIdx;
                                  final DiaCalendarioDual? diaItem =
                                      diaGlobalIdx < _diasDoMes.length
                                          ? _diasDoMes[diaGlobalIdx]
                                          : null;
                                  final isSelected = _semana == semanaNum &&
                                      _diaSemana == diaSemanaNum;
                                  final esSteam = _steamDoMes.any((u) =>
                                      u.diaNoCalendario?.coincide(
                                        mes: _mesIndex + 1,
                                        semana: semanaNum,
                                        dia: diaSemanaNum,
                                      ) ??
                                      false);

                                  return Expanded(
                                    child: Padding(
                                      padding: const EdgeInsets.symmetric(
                                          horizontal: 3.0),
                                      child: InkWell(
                                        onTap: () {
                                          setState(() {
                                            _semana = semanaNum;
                                            _diaSemana = diaSemanaNum;
                                          });
                                        },
                                        borderRadius: BorderRadius.circular(8),
                                        child: Container(
                                          padding: const EdgeInsets.symmetric(
                                              vertical: 8),
                                          decoration: BoxDecoration(
                                            color: isSelected
                                                ? context.acento
                                                : const Color(0xFFF7FAFC),
                                            borderRadius:
                                                BorderRadius.circular(8),
                                            border: Border.all(
                                              color: isSelected
                                                  ? context.acento
                                                  : const Color(0xFFE2E8F0),
                                              width: isSelected ? 1.5 : 1.0,
                                            ),
                                          ),
                                          child: Column(
                                            children: [
                                              FittedBox(
                                                fit: BoxFit.scaleDown,
                                                child: Text(
                                                  '${diaGlobalIdx + 1}',
                                                  style: TextStyle(
                                                    fontSize: 12,
                                                    fontWeight: FontWeight.bold,
                                                    color: isSelected
                                                        ? Colors.white
                                                        : AppTheme.textPrimary,
                                                  ),
                                                ),
                                              ),
                                              const SizedBox(height: 2),
                                              // O día STEAM leva o seu
                                              // símbolo no sitio do punto.
                                              SizedBox(
                                                height: 10,
                                                child: esSteam
                                                    ? Icon(
                                                        Icons.science_rounded,
                                                        key: ValueKey(
                                                            'reixa_steam_${semanaNum}_$diaSemanaNum'),
                                                        size: 10,
                                                        color: isSelected
                                                            ? Colors.white
                                                            : steamTinta,
                                                      )
                                                    : Icon(
                                                        Icons.circle_rounded,
                                                        size: 5,
                                                        color: isSelected
                                                            ? Colors.white
                                                            : (diaItem != null
                                                                ? AppTheme
                                                                    .primaryDark
                                                                : Colors
                                                                    .transparent),
                                                      ),
                                              ),
                                            ],
                                          ),
                                        ),
                                      ),
                                    ),
                                  );
                                }),
                              ),
                            );
                          }),
                        ],
                      ),
                    ),
                    const SizedBox(height: 14),
                  ] else ...[
                    // Selector de Semanas e Días en modo pastillas
                    Container(
                      color: Colors.white,
                      padding: const EdgeInsets.all(12),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          SingleChildScrollView(
                            scrollDirection: Axis.horizontal,
                            child: Row(
                              children: List.generate(4, (index) {
                                final s = index + 1;
                                final isSel = _semana == s;
                                return Padding(
                                  padding: const EdgeInsets.only(right: 8.0),
                                  child: ChoiceChip(
                                    label: FittedBox(
                                      fit: BoxFit.scaleDown,
                                      child: Text(
                                          '${isGl ? "Semana" : "Semana"} $s'),
                                    ),
                                    selected: isSel,
                                    onSelected: (selected) {
                                      if (selected) setState(() => _semana = s);
                                    },
                                  ),
                                );
                              }),
                            ),
                          ),
                          const SizedBox(height: 8),
                          SingleChildScrollView(
                            scrollDirection: Axis.horizontal,
                            child: Row(
                              children: List.generate(5, (index) {
                                final d = index + 1;
                                final isSel = _diaSemana == d;
                                final diaNome = isGl
                                    ? _diasSemanaNomes[index]['gl']!
                                    : _diasSemanaNomes[index]['es']!;
                                return Padding(
                                  padding: const EdgeInsets.only(right: 8.0),
                                  child: ChoiceChip(
                                    label: FittedBox(
                                      fit: BoxFit.scaleDown,
                                      child: Text(diaNome),
                                    ),
                                    selected: isSel,
                                    onSelected: (selected) {
                                      if (selected) {
                                        setState(() => _diaSemana = d);
                                      }
                                    },
                                  ),
                                );
                              }),
                            ),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(height: 14),
                  ],

                  // 5. Contido Detallado do Día Seleccionado
                  if (dia != null) ...[
                    _buildDetalleDoDia(dia, isGl, feitoHoxe),
                  ] else ...[
                    Container(
                      padding: const EdgeInsets.all(24),
                      alignment: Alignment.center,
                      child: Text(
                        isGl
                            ? 'Non hai actividades dispoñibles para este día.'
                            : 'No hay actividades disponibles para este día.',
                        style: const TextStyle(color: AppTheme.textSecondary),
                      ),
                    ),
                  ],

                  const SizedBox(height: 16),

                  // 6. Cadro de Seguimento do Fogar e Racha
                  Container(
                    padding: const EdgeInsets.all(14),
                    decoration: BoxDecoration(
                      color: Colors.white,
                      borderRadius: BorderRadius.circular(14),
                      border: Border.all(color: AppTheme.border),
                    ),
                    child: Row(
                      children: [
                        const LuaPixel(size: 40),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                isGl
                                    ? 'O teu seguimento no fogar'
                                    : 'Tu seguimiento en el hogar',
                                style: const TextStyle(
                                  fontSize: 14,
                                  fontWeight: FontWeight.bold,
                                  color: AppTheme.textPrimary,
                                ),
                              ),
                              const SizedBox(height: 3),
                              Text(
                                isGl
                                    ? 'Total sesións na casa: ${widget.store.totalSesionesHogar} · Racha: ${widget.store.rachaActual} días'
                                    : 'Total sesiones en casa: ${widget.store.totalSesionesHogar} · Racha: ${widget.store.rachaActual} días',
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
                ],
              ),
      ),
    );
  }

  /// Unha pastilla da tira de meses, coa súa chave para levala á vista.
  Widget _chipDoMes(int index, bool isGl) {
    final isSel = _mesIndex == index;
    final mesNome =
        isGl ? _mesesNomes[index]['gl']! : _mesesNomes[index]['es']!;
    return ChoiceChip(
      key: _chavesMeses[index],
      label: FittedBox(
        fit: BoxFit.scaleDown,
        child: Text(mesNome),
      ),
      selected: isSel,
      onSelected: (selected) {
        if (selected && _mesIndex != index) {
          setState(() => _mesIndex = index);
          _cargarDias();
        }
      },
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
      ),
    );
  }

  Widget _buildDetalleDoDia(DiaCalendarioDual dia, bool isGl, bool feitoHoxe) {
    final fam = dia.familias;
    final prof = dia.profesorado;
    final diaSemanaNome = isGl
        ? _diasSemanaNomes[dia.diaSemanaNumero - 1]['gl']!
        : _diasSemanaNomes[dia.diaSemanaNumero - 1]['es']!;

    return Card(
      elevation: 1,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: const BorderSide(color: AppTheme.border),
      ),
      child: Padding(
        padding: const EdgeInsets.all(18),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Cabecera do Día. Wrap: coa escala de texto grande a pastilla
            // do día da semana e a etiqueta do día do curso non caben na
            // mesma liña.
            Wrap(
              spacing: 8,
              runSpacing: 4,
              crossAxisAlignment: WrapCrossAlignment.center,
              children: [
                Container(
                  padding:
                      const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                  decoration: BoxDecoration(
                    color: context.acento,
                    borderRadius: BorderRadius.circular(6),
                  ),
                  child: Text(
                    '$diaSemanaNome · ${isGl ? "Semana" : "Semana"} ${dia.semanaNumero}',
                    style: const TextStyle(
                      color: Colors.white,
                      fontSize: 12,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
                // Sen Flexible: dentro dun Wrap non vale, porque Wrap non é
                // un Flex. O espazo poño o `spacing` do Wrap.
                Text(
                  isGl
                      ? 'Día ${dia.diaCursoNumero} do curso'
                      : 'Día ${dia.diaCursoNumero} del curso',
                  style: const TextStyle(
                    fontSize: 12,
                    color: AppTheme.textMuted,
                  ),
                ),
              ],
            ),
            const SizedBox(height: 12),

            // P11: la lección de esta semana, la misma que abre Hoxe.
            if (_leccionDe(dia) case (final u, final l)) ...[
              LeccionNoCalendario(
                unidade: u,
                leccion: l,
                semana: dia.semanaNumero,
                language: _language,
                audioService: widget.audioService,
              ),
              const SizedBox(height: 12),
            ]
            // F5: el reto de casa de esta semana y su momento, el mismo que
            // enseña Hoxe.
            else if (_mesCurricularActual?.unidade?.hogar case final hogar?)
              if (hogar.daSemana(dia.semanaNumero) case final reto?) ...[
                Container(
                  key: ValueKey('calendario_reto_${dia.semanaNumero}'),
                  width: double.infinity,
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: context.acentoTint,
                    borderRadius: BorderRadius.circular(10),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        '${isGl ? 'RETO DA SEMANA' : 'RETO DE LA SEMANA'} · '
                        '${reto.nomeFase.resolve(_language).toUpperCase()}',
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.w800,
                          letterSpacing: 0.6,
                          color: context.acento,
                        ),
                      ),
                      const SizedBox(height: 6),
                      BotonEscuchar(
                        audioService: widget.audioService,
                        texto: reto.frase.en,
                        language: AppLanguage.en,
                        interfaz: _language,
                        style: estiloIngles(reto.frase.en),
                        comoChip: true,
                        colorChip: context.acento,
                        descripcion: reto.frase.en,
                        significado: reto.frase.significado,
                      ),
                      const SizedBox(height: 6),
                      Text(
                        '${hogar.momento.resolve(_language)} · '
                        '${hogar.minutos} min',
                        style: const TextStyle(
                          fontSize: 14,
                          color: AppTheme.textSecondary,
                          height: 1.35,
                        ),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 12),
              ],

            // Tema do Día
            Text(
              dia.temaDia.resolve(_language),
              style: TextStyle(
                fontSize: 16,
                fontWeight: FontWeight.bold,
                color: context.acento,
              ),
            ),
            const SizedBox(height: 10),

            // Momento Suxerido do Día no Fogar
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
              decoration: BoxDecoration(
                color: const Color(0xFFF7FAFC),
                borderRadius: BorderRadius.circular(8),
                border: Border.all(color: const Color(0xFFE2E8F0)),
              ),
              child: Row(
                children: [
                  const Icon(Icons.schedule_rounded,
                      size: 15, color: Color(0xFF4A5568)),
                  const SizedBox(width: 6),
                  Expanded(
                    child: Text(
                      '${isGl ? "Momento suxerido" : "Momento sugerido"}: ${fam.momento.resolve(_language)}',
                      style: const TextStyle(
                        fontSize: 12,
                        fontWeight: FontWeight.w600,
                        color: Color(0xFF4A5568),
                      ),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 14),

            // Actividade Concreta no Fogar (3 min)
            Text(
              isGl
                  ? 'Xogo de 3 minutos na casa:'
                  : 'Juego de 3 minutos en casa:',
              style: const TextStyle(
                fontSize: 12,
                fontWeight: FontWeight.w800,
                color: AppTheme.textPrimary,
              ),
            ),
            const SizedBox(height: 4),
            Text(
              fam.rutinaFogar.resolve(_language),
              style: const TextStyle(
                fontSize: 14,
                color: Color(0xFF2D3748),
                height: 1.45,
              ),
            ),
            const SizedBox(height: 14),

            // Reto TPR en Inglés (L3) con BotonEscuchar
            if ((prof.tprIngles ?? '').isNotEmpty) ...[
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: const Color(0xFFEBF8FF),
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: const Color(0xFFBEE3F8)),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Row(
                      children: [
                        Icon(Icons.sports_gymnastics_rounded,
                            size: 16, color: Color(0xFF2B6CB0)),
                        SizedBox(width: 6),
                        Expanded(
                          child: Text(
                            'Acción TPR en inglés',
                            style: TextStyle(
                              fontSize: 12,
                              fontWeight: FontWeight.bold,
                              color: Color(0xFF2B6CB0),
                            ),
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 6),
                    Row(
                      children: [
                        Expanded(
                          child: Text(
                            '«${prof.tprIngles}»',
                            style: const TextStyle(
                              fontSize: 14,
                              fontWeight: FontWeight.bold,
                              color: Color(0xFF1A365D),
                            ),
                          ),
                        ),
                        const SizedBox(width: 8),
                        BotonEscuchar(
                          audioService: widget.audioService,
                          texto: prof.tprIngles!,
                          language: AppLanguage.en,
                          interfaz: _language,
                          compacto: true,
                        ),
                      ],
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 14),
            ],

            // O xogo STEAM de casa, o mesmo día que o aula fai a súa sesión.
            for (final u in widget.repository.getSteamUnitsDoDia(
              cursoId: _cursoSeleccionado,
              mes: _mesIndex + 1,
              semana: dia.semanaNumero,
              dia: dia.diaSemanaNumero,
            )) ...[
              FilaSteamDoDia(
                unidade: u,
                audiencia: SteamAudiencia.hogar,
                language: _language,
                onTap: () => abrirSesionSteam(
                  context,
                  unidade: u,
                  audiencia: SteamAudiencia.hogar,
                  language: _language,
                  audioService: widget.audioService,
                  // Si cambia de lengua en la sesión, el calendario vuelve en
                  // esa lengua: lo mismo que hace el selector de arriba.
                  onLanguageChanged: (newLang) {
                    setState(() => _language = newLang);
                    widget.onLanguageChanged?.call(newLang);
                  },
                ),
              ),
              const SizedBox(height: 14),
            ],

            // Las palabras inglesas de ESTE día: las mismas que la docente ve
            // en el aula el mismo día de la misma semana.
            ..._buildPalabrasDoDia(dia, isGl),

            // Conexión coa Escola Infantil
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: const Color(0xFFFFFDF5),
                borderRadius: BorderRadius.circular(10),
                border: Border.all(color: const Color(0xFFF6D4A0)),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      const Icon(Icons.school_rounded,
                          size: 16, color: AppTheme.warning),
                      const SizedBox(width: 6),
                      Expanded(
                        child: Text(
                          isGl
                              ? 'Conexión coa escola infantil'
                              : 'Conexión con la escuela infantil',
                          // #C05621 daba 4,49:1 sobre este fondo; el ámbar
                          // de la casa pasa AA.
                          style: const TextStyle(
                            fontSize: 12,
                            fontWeight: FontWeight.bold,
                            color: AppTheme.warning,
                          ),
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 4),
                  Text(
                    fam.fraseConexion.resolve(_language),
                    style: const TextStyle(
                      fontSize: 14,
                      color: Color(0xFF4A5568),
                      height: 1.35,
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 12),

            // Consello Pedagóxico para a Familia
            Text(
              isGl
                  ? 'Pauta para a persoa adulta:'
                  : 'Pauta para la persona adulta:',
              style: const TextStyle(
                fontSize: 12,
                fontWeight: FontWeight.bold,
                color: AppTheme.textSecondary,
              ),
            ),
            const SizedBox(height: 2),
            Text(
              fam.consignaFamilia.resolve(_language),
              style: const TextStyle(
                fontSize: 14,
                fontStyle: FontStyle.italic,
                color: AppTheme.textMuted,
              ),
            ),
            const SizedBox(height: 18),

            // Un toque para decir que el juego de hoy ya está hecho. El
            // verbo de confirmar es el mismo en toda la app: «Xa o fixemos».
            ConstrainedBox(
              constraints: const BoxConstraints(
                minWidth: double.infinity,
                minHeight: AppTheme.touchMin,
              ),
              child: ElevatedButton.icon(
                onPressed: () {
                  widget.store.registrarHogar(DateTime.now());
                  setState(() {});
                  ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(
                      content: Text(
                        isGl
                            ? 'Xogo do fogar rexistrado. Moitas grazas polo teu tempo!'
                            : 'Juego del hogar registrado. ¡Muchas gracias por tu tiempo!',
                      ),
                      duration: const Duration(seconds: 2),
                    ),
                  );
                },
                icon: Icon(
                  feitoHoxe
                      ? Icons.check_circle_rounded
                      : Icons.check_circle_outline_rounded,
                  size: 20,
                ),
                label: FittedBox(
                  fit: BoxFit.scaleDown,
                  child: Text(
                    feitoHoxe
                        ? (isGl ? 'Feito hoxe' : 'Hecho hoy')
                        : (isGl ? 'Xa o fixemos' : 'Ya lo hicimos'),
                    style: const TextStyle(fontWeight: FontWeight.bold),
                  ),
                ),
                style: ElevatedButton.styleFrom(
                  padding:
                      const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  /// Los tres trimestres por meses del calendario, como en el aula.
  static const List<
      ({
        String gl,
        String es,
        String mesesGl,
        String mesesEs,
        List<int> meses
      })> _trimestres = [
    (
      gl: '1.º Outono',
      es: '1.º Otoño',
      mesesGl: 'Set-Dec',
      mesesEs: 'Sep-Dic',
      meses: [9, 10, 11, 12]
    ),
    (
      gl: '2.º Inverno',
      es: '2.º Invierno',
      mesesGl: 'Xan-Mar',
      mesesEs: 'Ene-Mar',
      meses: [1, 2, 3]
    ),
    (
      gl: '3.º Primavera',
      es: '3.º Primavera',
      mesesGl: 'Abr-Xuñ',
      mesesEs: 'Abr-Jun',
      meses: [4, 5, 6]
    ),
  ];

  /// El índice 0..9 del curso (septiembre es 0) de cada mes del calendario.
  UnidadeDeLeccions? get _unidadeDoMes => Leccions.lidas
      ?.da(_cursoSeleccionado, _mesIndex < 4 ? _mesIndex + 9 : _mesIndex - 3, 1)
      ?.$1;

  (UnidadeDeLeccions, Leccion)? _leccionDe(DiaCalendarioDual dia) =>
      Leccions.lidas?.da(_cursoSeleccionado,
          _mesIndex < 4 ? _mesIndex + 9 : _mesIndex - 3, dia.semanaNumero);

  static int _indiceDoMes(int mesCalendario) =>
      mesCalendario >= 9 ? mesCalendario - 9 : mesCalendario + 3;

  int get _trimestreActual {
    for (var i = 0; i < _trimestres.length; i++) {
      if (_trimestres[i].meses.map(_indiceDoMes).contains(_mesIndex)) return i;
    }
    return 0;
  }

  Widget _buildTrimesterBar(bool isGl) {
    final trimestreActual = _trimestreActual;
    final curso = widget.repository.cursoTprSync(_cursoSeleccionado);

    return Container(
      padding: const EdgeInsets.all(3),
      decoration: BoxDecoration(
        color: const Color(0xFFEDF2F7),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Row(
        children: List.generate(3, (i) {
          final t = _trimestres[i];
          final isActivo = trimestreActual == i;
          final inicio = _indiceDoMes(t.meses.first);
          // Las palabras del trimestre se cuentan en el curso; sin él, el
          // trimestre va sin número antes que con uno escrito a mano.
          final meses = isGl ? t.mesesGl : t.mesesEs;
          final sub = curso == null
              ? meses
              : '$meses (${curso.palabrasEnMeses(t.meses)} p.)';
          return Expanded(
            child: InkWell(
              onTap: () {
                if (_mesIndex != inicio) {
                  setState(() => _mesIndex = inicio);
                  _cargarDias();
                }
              },
              borderRadius: BorderRadius.circular(9),
              child: Container(
                padding: const EdgeInsets.symmetric(vertical: 5, horizontal: 4),
                // 48 de alto como mínimo: la diana táctil de Android (L6).
                constraints: const BoxConstraints(minHeight: AppTheme.touchMin),
                alignment: Alignment.center,
                decoration: BoxDecoration(
                  color: isActivo ? Colors.white : Colors.transparent,
                  borderRadius: BorderRadius.circular(9),
                  boxShadow: isActivo
                      ? const [
                          BoxShadow(
                            color: Color(0x14000000),
                            blurRadius: 3,
                            offset: Offset(0, 1),
                          )
                        ]
                      : null,
                ),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    FittedBox(
                      fit: BoxFit.scaleDown,
                      child: Text(
                        isGl ? t.gl : t.es,
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight:
                              isActivo ? FontWeight.bold : FontWeight.w600,
                          color: isActivo
                              ? context.acento
                              : AppTheme.textSecondary,
                        ),
                      ),
                    ),
                    const SizedBox(height: 1),
                    FittedBox(
                      fit: BoxFit.scaleDown,
                      child: Text(
                        sub,
                        style: TextStyle(
                          fontSize: 12,
                          // Más ancha que Nunito: con las letras juntas cabe a 12.
                          letterSpacing: -0.4,
                          color: isActivo ? context.acento : AppTheme.textMuted,
                          fontWeight:
                              isActivo ? FontWeight.w700 : FontWeight.normal,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          );
        }),
      ),
    );
  }

  /// Las palabras inglesas del día elegido, o nada si el curso no está leído.
  List<Widget> _buildPalabrasDoDia(DiaCalendarioDual dia, bool isGl) {
    final curso = widget.repository.cursoTprSync(_cursoSeleccionado);
    if (curso == null) return const [];
    MesTpr? mes;
    for (final m in curso.meses) {
      if (m.orden == _mesIndex + 1) mes = m;
    }
    final plan = mes?.semana(dia.semanaNumero)?.planDoDia(dia.diaSemanaNumero);
    if (plan == null) return const [];
    return [
      BloqueInglesDoDia(
        key: const Key('palabras_do_dia_calendario_fogar'),
        rotulo: isGl
            ? 'O INGLÉS DESTE DÍA NA CASA'
            : 'EL INGLÉS DE ESTE DÍA EN CASA',
        plan: plan,
        modeloDoDia: curso.modelo.dia(dia.diaSemanaNumero),
        semana: mes!.semana(dia.semanaNumero),
        language: _language,
        audioService: widget.audioService,
        paraFogar: true,
      ),
      const SizedBox(height: 14),
    ];
  }
}
