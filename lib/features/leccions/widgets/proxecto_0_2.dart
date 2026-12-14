import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/localization/significados.dart';
import '../../../core/theme/app_theme.dart';
import '../../../data/models/leccion_model.dart';
import '../../../data/models/phonetic_viseme_lexicon.dart';

/// 0-2 años por proyectos (O-20261109-4, ACOPROS): un proyecto por mes con
/// unas 20 palabras, su canción, una rima tradicional y cuatro semanas que
/// empiezan por el vocabulario y la canción. Sin gramática: «Ya debería
/// saber» son palabras sueltas y «Cómo hablar», frases de dos elementos con
/// su gesto. Lo genera `tools/gen_acopros_0_2.py` del material de 0-2.
class PalabraProxecto {
  final String en;
  final LocalizedString significado;
  final LocalizedString xesto;

  /// O-20261111-2: la lámina que dibuja ESTA palabra y su gesto.
  final String? lamina;
  const PalabraProxecto(
      {required this.en,
      required this.significado,
      required this.xesto,
      this.lamina});
}

class MiraENota02 {
  final LocalizedString titulo;
  final String fraseEn;
  final LocalizedString significado;
  final LocalizedString guia;
  final LocalizedString observar;

  const MiraENota02({
    required this.titulo,
    required this.fraseEn,
    required this.significado,
    required this.guia,
    required this.observar,
  });
}

class Proxecto02 {
  final int mesCalendario;
  final LocalizedString titulo;
  final LocalizedString? steam;
  final LocalizedString cancion;
  final String rimaEn;
  final LocalizedString rima;

  /// O-20261111-2: las láminas de la canción y de la rima.
  final String? cancionLamina;
  final String? rimaLamina;
  final List<PalabraProxecto> palabras;
  final List<({int semana, LocalizedString fase, List<String> palabras})>
      semanas;
  final List<Map<String, CapaSemanal>> capasPorSemana;
  final List<String> comoFalar;
  final List<String> xaSabe;
  final LocalizedString guia;
  final MiraENota02? miraENota;

  const Proxecto02({
    required this.mesCalendario,
    required this.titulo,
    required this.steam,
    required this.cancion,
    required this.rimaEn,
    required this.rima,
    this.cancionLamina,
    this.rimaLamina,
    required this.palabras,
    required this.semanas,
    this.capasPorSemana = const [],
    required this.comoFalar,
    required this.xaSabe,
    required this.guia,
    this.miraENota,
  });

  PalabraProxecto? palabra(String en) =>
      palabras.where((p) => p.en == en).firstOrNull;

  /// Las palabras de la semana 1 a 4 (la 5.ª es la 4.ª).
  List<PalabraProxecto> daSemana(int semana) {
    final s = semanas[(semana.clamp(1, semanas.length)) - 1];
    return [
      for (final en in s.palabras)
        if (palabra(en) case final p?) p,
    ];
  }

  /// Las 3 capas y sus rutinas M2 para la semana 1 a 4.
  Map<String, CapaSemanal> capasDaSemana(int semana) {
    if (capasPorSemana.isEmpty) return const {};
    return capasPorSemana[(semana.clamp(1, capasPorSemana.length)) - 1];
  }

  /// Palabras de la semana ajustadas al [cupo] del niño (Paso 2 de P11).
  List<PalabraProxecto> daSemanaConCupo(int semana, int? cupo) {
    final base = daSemana(semana);
    if (cupo == null || cupo <= 0) return base;
    if (base.length >= cupo) return base.take(cupo).toList(growable: false);
    final out = List<PalabraProxecto>.from(base);
    final vistos = {for (final p in out) p.en.trim().toLowerCase()};
    for (final extra
        in capasDaSemana(semana)['mais']?.pezas ?? const <PezaDaLeccion>[]) {
      if (out.length >= cupo) break;
      final k = extra.en.trim().toLowerCase();
      if (k.isEmpty || vistos.contains(k)) continue;
      vistos.add(k);
      out.add(
        palabra(extra.en) ??
            PalabraProxecto(
              en: extra.en,
              significado:
                  extra.significado ?? const LocalizedString(gl: '', es: ''),
              xesto: extra.xesto ?? const LocalizedString(gl: '', es: ''),
              lamina: extra.lamina,
            ),
      );
    }
    return out;
  }
}

class Proxectos02 {
  final List<Proxecto02> proxectos;
  const Proxectos02(this.proxectos);

  static const assetPath = 'assets/content/acopros/proxectos_0_2.json';
  static Proxectos02? _lidos;
  static Future<Proxectos02>? _enCurso;
  static Proxectos02? get lidos => _lidos;

  static Future<Proxectos02> cargar() => _enCurso ??=
      rootBundle.loadString(assetPath).then((r) => _lidos = fromRaw(r));

  @visibleForTesting
  static void sembrar(Proxectos02 p) {
    _lidos = p;
    _enCurso = SynchronousFuture(p);
  }

  Proxecto02? doMes(int mes) =>
      proxectos.where((p) => p.mesCalendario == mes).firstOrNull;

  static LocalizedString _t(Object? v) => LocalizedString.fromJson(
      Map<String, dynamic>.from(v is Map ? v : const {}));

  static Proxectos02 fromRaw(String raw) {
    final j = json.decode(raw) as Map<String, dynamic>;
    List<String> l(Object? v) => [for (final x in v as List) x.toString()];
    Map<String, CapaSemanal> capasSem(Map<String, dynamic> semMap) {
      final rawCapas = semMap['capas'] as Map? ?? const {};
      final rawRuts = semMap['rutinas'] as Map? ?? const {};
      final rutsBase = <String, RutinaFogar>{
        for (final e in rawRuts.entries)
          if (e.value is Map)
            e.key.toString():
                RutinaFogar.fromJson(Map<String, dynamic>.from(e.value as Map)),
      };
      final out = <String, CapaSemanal>{};
      for (final e in rawCapas.entries) {
        if (e.value is Map) {
          final parsed =
              CapaSemanal.fromJson(Map<String, dynamic>.from(e.value as Map));
          out[e.key.toString()] = parsed.rutinas.isNotEmpty
              ? parsed
              : CapaSemanal(
                  texto: parsed.texto,
                  en: parsed.en,
                  pezas: parsed.pezas,
                  rutinas: rutsBase,
                );
        }
      }
      return out;
    }

    return Proxectos02([
      for (final p in j['proxectos'] as List)
        Proxecto02(
          mesCalendario: p['mesCalendario'] as int,
          titulo: _t(p['proxecto']),
          steam: p['steam'] is Map
              ? _t((p['steam'] as Map)['titulo'] ?? p['steam'])
              : null,
          cancion: _t(p['cancion']),
          rimaEn: (p['rima'] as Map)['en'] as String,
          rima: _t(p['rima']),
          cancionLamina: (p['cancion'] as Map)['lamina'] as String?,
          rimaLamina: (p['rima'] as Map)['lamina'] as String?,
          palabras: [
            for (final w in p['palabras'] as List)
              PalabraProxecto(
                en: w['en'] as String,
                significado: _t(w),
                xesto: _t(w['xesto']),
                lamina: w['lamina'] as String?,
              ),
          ],
          semanas: [
            for (final s in p['semanas'] as List)
              (
                semana: s['semana'] as int,
                fase: _t(s['fase']),
                palabras: l(s['palabras']),
              ),
          ],
          capasPorSemana: [
            for (final s in p['semanas'] as List)
              capasSem(Map<String, dynamic>.from(s as Map)),
          ],
          comoFalar: l(p['comoFalar']),
          xaSabe: l(p['xaSabe']),
          guia: _t(p['guia']),
          miraENota: p['mira_e_nota'] is Map
              ? () {
                  final m = p['mira_e_nota'] as Map<String, dynamic>;
                  return MiraENota02(
                    titulo: _t(m['titulo']),
                    fraseEn: (m['frase_en'] as String?) ?? '',
                    significado: _t(m['significado']),
                    guia: _t(m['guia']),
                    observar: _t(m['observar']),
                  );
                }()
              : null,
        ),
    ]);
  }
}

/// La lección de 0-2: el proyecto del mes y lo de esta semana.
class LeccionProxecto02 extends StatefulWidget {
  final int mesCalendario;
  final int semana;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final int? cupo;

  const LeccionProxecto02({
    super.key,
    required this.mesCalendario,
    required this.semana,
    required this.language,
    this.audioService,
    this.cupo,
  });

  @override
  State<LeccionProxecto02> createState() => _LeccionProxecto02State();
}

class _LeccionProxecto02State extends State<LeccionProxecto02> {
  Proxectos02? _p = Proxectos02.lidos;

  @override
  void initState() {
    super.initState();
    if (_p == null) {
      Proxectos02.cargar().then((p) {
        if (mounted) setState(() => _p = p);
      }, onError: (_) {});
    }
  }

  Widget _escoitar(
    String en,
    LocalizedString? significado, {
    bool mostrarSignificado = true,
    bool mostrarFonetica = true,
  }) =>
      _PalabraProxectoChip(
        en: en,
        language: widget.language,
        audioService: widget.audioService,
        significado: significado,
        mostrarSignificado: mostrarSignificado,
        mostrarFonetica: mostrarFonetica,
      );

  @override
  Widget build(BuildContext context) {
    final pr = _p?.doMes(widget.mesCalendario);
    if (pr == null) return const SizedBox.shrink();
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final s = pr.semanas[(widget.semana.clamp(1, pr.semanas.length)) - 1];
    final daSemana = pr.daSemanaConCupo(widget.semana, widget.cupo);

    Widget seccion(Key key, String titulo, List<Widget> fillos) => Padding(
          key: key,
          padding: const EdgeInsets.only(top: 14),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(titulo.toUpperCase(),
                  style: TextStyle(
                      fontSize: 13,
                      letterSpacing: 0.5,
                      fontWeight: FontWeight.w900,
                      color: acento)),
              const SizedBox(height: 6),
              ...fillos,
            ],
          ),
        );

    Text corpo(String t) => Text(t,
        style: const TextStyle(
            fontSize: 15, height: 1.35, color: AppTheme.textPrimary));

    return Material(
      key: const Key('proxecto_0_2'),
      color: Colors.white,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        side: const BorderSide(color: AppTheme.border),
      ),
      child: Padding(
        padding: const EdgeInsets.fromLTRB(16, 14, 16, 16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
                isGl
                    ? 'PROXECTO DO MES · 0-2 ANOS'
                    : 'PROYECTO DEL MES · 0-2 AÑOS',
                style: TextStyle(
                    fontSize: 13,
                    letterSpacing: 0.5,
                    fontWeight: FontWeight.w900,
                    color: acento)),
            const SizedBox(height: 4),
            Text(pr.titulo.resolve(lang),
                style: const TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.w800,
                    color: AppTheme.textPrimary)),
            if (pr.steam case final st?)
              Text('STEAM: ${st.resolve(lang)}',
                  style: TextStyle(
                      fontSize: 14,
                      fontWeight: FontWeight.w700,
                      color: acento)),
            seccion(
              const Key('proxecto_semana'),
              '${isGl ? 'Semana' : 'Semana'} ${s.semana} · ${s.fase.resolve(lang)}',
              [
                Wrap(spacing: 8, runSpacing: 8, children: [
                  for (final p in daSemana) _escoitar(p.en, p.significado),
                ]),
              ],
            ),
            seccion(const Key('proxecto_cancion'),
                isGl ? 'A canción do proxecto' : 'La canción del proyecto', [
              corpo('«${pr.cancion.resolve(lang)}»'),
            ]),
            seccion(const Key('proxecto_rima'),
                isGl ? 'Rima tradicional' : 'Rima tradicional', [
              _escoitar(
                pr.rimaEn,
                pr.rima,
                mostrarSignificado: false,
                mostrarFonetica: false,
              ),
              const SizedBox(height: 4),
              Text(pr.rima.resolve(lang),
                  style: const TextStyle(
                      fontSize: 14, color: AppTheme.textSecondary)),
            ]),
            seccion(
                const Key('proxecto_como_falar'),
                isGl
                    ? 'Como falar: ata tres palabras, co xesto'
                    : 'Cómo hablar: hasta tres palabras, con el gesto',
                [
                  for (final f in pr.comoFalar)
                    Padding(
                      padding: const EdgeInsets.only(bottom: 8),
                      child: Row(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Flexible(
                            flex: 3,
                            child: _escoitar(f, pr.palabra(f)?.significado),
                          ),
                          const SizedBox(width: 8),
                          Expanded(
                            flex: 4,
                            child: Text(
                                pr.palabra(f)?.xesto.resolve(lang) ?? '',
                                style: const TextStyle(
                                    fontSize: 14,
                                    height: 1.3,
                                    color: AppTheme.textSecondary)),
                          ),
                        ],
                      ),
                    ),
                ]),
            seccion(const Key('proxecto_xa_sabe'),
                isGl ? 'Xa debería saber' : 'Ya debería saber', [
              if (pr.xaSabe.isEmpty)
                corpo(isGl
                    ? 'É o primeiro proxecto: empezamos.'
                    : 'Es el primer proyecto: empezamos.')
              else
                Wrap(spacing: 8, runSpacing: 8, children: [
                  for (final w in pr.xaSabe) _escoitar(w, null),
                ]),
            ]),
            seccion(const Key('proxecto_guia'), isGl ? 'Guía' : 'Guía',
                [corpo(pr.guia.resolve(lang))]),
            Theme(
              data:
                  Theme.of(context).copyWith(dividerColor: Colors.transparent),
              child: ExpansionTile(
                key: const Key('proxecto_palabras'),
                tilePadding: EdgeInsets.zero,
                title: Text(
                    isGl
                        ? 'As ${pr.palabras.length} palabras do proxecto'
                        : 'Las ${pr.palabras.length} palabras del proyecto',
                    style: const TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w800,
                        color: AppTheme.textPrimary)),
                children: [
                  Wrap(spacing: 8, runSpacing: 8, children: [
                    for (final p in pr.palabras) _escoitar(p.en, p.significado),
                  ]),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Las palabras de la semana del proyecto de 0-2, para «Más material del
/// día» (ACOPROS: «20 palabras bien escogidas», no el banco diario).
class PalabrasProxecto02 extends StatelessWidget {
  final int mesCalendario;
  final int semana;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final int? cupo;

  const PalabrasProxecto02({
    super.key,
    required this.mesCalendario,
    required this.semana,
    required this.language,
    this.audioService,
    this.cupo,
  });

  @override
  Widget build(BuildContext context) {
    final pr = Proxectos02.lidos?.doMes(mesCalendario);
    if (pr == null) return const SizedBox.shrink();
    final isGl = language == AppLanguage.gl;
    return Column(
      key: const Key('palabras_proxecto_0_2'),
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
            isGl
                ? 'As palabras desta semana, das ${pr.palabras.length} do proxecto'
                : 'Las palabras de esta semana, de las ${pr.palabras.length} del proyecto',
            style:
                const TextStyle(fontSize: 14, color: AppTheme.textSecondary)),
        const SizedBox(height: 8),
        Wrap(spacing: 8, runSpacing: 8, children: [
          for (final p in pr.daSemanaConCupo(semana, cupo))
            _PalabraProxectoChip(
              en: p.en,
              language: language,
              audioService: audioService,
              significado: p.significado,
            ),
        ]),
      ],
    );
  }
}

class _PalabraProxectoChip extends StatelessWidget {
  final String en;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final LocalizedString? significado;
  final bool mostrarSignificado;
  final bool mostrarFonetica;

  const _PalabraProxectoChip({
    required this.en,
    required this.language,
    required this.audioService,
    required this.significado,
    this.mostrarSignificado = true,
    this.mostrarFonetica = true,
  });

  @override
  Widget build(BuildContext context) {
    final acento = context.acento;
    final sig = significado ?? Significados.de(en);
    final boton = BotonEscuchar(
      audioService: audioService,
      texto: en,
      language: AppLanguage.en,
      interfaz: language,
      style: estiloIngles(en, paraNeno: true),
      comoChip: true,
      colorChip: acento,
      descripcion: en,
      significado: sig,
    );
    final mostrarTexto = !en.contains('\n');
    final phonetic = mostrarTexto && mostrarFonetica
        ? PhoneticVisemeLexicon.resolve(en).phoneticFor(language)
        : '';
    final meaning = mostrarTexto && mostrarSignificado
        ? (sig?.resolve(language) ?? '')
        : '';
    if (phonetic.isEmpty && meaning.isEmpty) {
      return boton;
    }
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      mainAxisSize: MainAxisSize.min,
      children: [
        boton,
        if (phonetic.isNotEmpty) ...[
          const SizedBox(height: 3),
          Text(
            '[$phonetic]',
            style: TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w700,
              color: acento,
            ),
          ),
        ],
        if (meaning.isNotEmpty)
          Text(
            meaning,
            style: const TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w600,
              color: AppTheme.textSecondary,
              height: 1.25,
            ),
          ),
      ],
    );
  }
}
