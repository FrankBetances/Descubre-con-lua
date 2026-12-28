import 'package:flutter/foundation.dart';

import '../../../core/curriculum/escenas.dart';
import '../../../core/localization/app_language.dart';
import '../../../data/models/guia_dias_model.dart';
import '../../../data/models/leccion_model.dart';
import '../../../data/models/steam_do_mes_model.dart';
import 'learn_duolingo.dart';

/// O-20261228-1: lo que abre cada día del camino en casa. Primero la entrada,
/// después la actividad propia del día, las palabras jugando, la pausa y, si
/// se quiere seguir, las preguntas, el diálogo y el repaso de siempre.
///
/// Todo sale de [pasosDaEscena]: no se quita ninguna palabra, pregunta ni
/// paso del diálogo (R-3569). Solo dejan de repetirse las pantallas de palabra
/// que ya han salido como protagonistas o en la lista.
List<PasoLeccion> pasosDaGuia({
  required GuiaDias guia,
  required Leccion leccion,
  required EscenaSemana escena,
  required int dia,
  required AppLanguage lang,
  ExperimentoSteam? steam,
  String rutina = 'bano',
  String capa = 'nucleo',
  String? nome,
  String? conto,
  VoidCallback? abrirConto,
  int? cupo,
  // Día de solo repaso: las palabras que vuelven.
  List<PezaDaLeccion>? vuelven,
  bool pasado = false,
}) {
  final d = guia.dias[dia]!;
  String x(String clave) => guia.texto(clave, lang);
  String norm(String s) => s.trim().toLowerCase();

  List<PasoLeccion> daEscena(int? diaEscena) => pasosDaEscena(
        escena,
        lang,
        leccion: leccion,
        cupo: cupo,
        dia: diaEscena,
      );
  bool ePalabra(PasoLeccion s) => s.peza?.tipo == 'palabra';

  final base = daEscena(dia);

  // La pantalla de cada palabra, con su gesto y su conexión: primero la de
  // este día y, si no, la de otro de la misma semana.
  final daPalabra = <String, PasoLeccion>{};
  for (final s in [
    ...base,
    for (var i = 1; i <= 4; i++) ...daEscena(i),
    ...daEscena(null),
  ]) {
    if (ePalabra(s)) daPalabra.putIfAbsent(norm(s.peza!.en), () => s);
  }

  final repaso = vuelven != null;
  final protas = (vuelven ?? leccion.novas)
      .where((p) => p.en.isNotEmpty)
      .take(3)
      .map((p) => daPalabra[norm(p.en)]?.peza ?? p)
      .toList(growable: false);

  // Las palabras propias del día (de lunes a jueves).
  final doDia = <PezaDaLeccion>[
    if (dia <= 4)
      for (final s in base)
        if (ePalabra(s)) s.peza!,
  ];

  final ex = steam;
  final numero = leccion.numero;
  final materiais = ex == null
      ? ''
      : guia.materiais[ex.id]?.daSemana(numero).resolve(lang) ?? '';
  final necesitades =
      d.necesitades.resolve(lang).replaceAll('{materiais}', materiais);

  String minuscula(String s) {
    final t = s.trim().replaceFirst(RegExp(r'[.]$'), '');
    if (t.isEmpty || t.startsWith('¿') || t.startsWith('¡')) return t;
    return t[0].toLowerCase() + t.substring(1);
  }

  /// Los tres bloques con sus huecos rellenos. La línea que se queda sin su
  /// dato no se enseña.
  List<BlocoDaGuia> blocos(Map<String, String?> ocos) {
    List<String> linas(List<String> orixinais) {
      final out = <String>[];
      for (var l in orixinais) {
        var falta = false;
        l = l.replaceAllMapped(RegExp(r'\{(\w+)\}'), (m) {
          final v = ocos[m[1]];
          if (v == null || v.isEmpty) falta = true;
          return v ?? '';
        });
        if (!falta) out.add(l);
      }
      return out;
    }

    return [
      (
        titulo: x('fas_titulo'),
        linas: linas([for (final l in d.fas) l.resolve(lang)]),
      ),
      (
        titulo: x('esperas_titulo'),
        linas: linas([for (final l in d.esperas) l.resolve(lang)]),
      ),
      (
        titulo: x('respondes_titulo'),
        linas: linas([for (final l in d.respondes) l.resolve(lang)]),
      ),
    ];
  }

  final titulo = '${d.nome.resolve(lang)}: ${d.verbo.resolve(lang)}';
  final entrada = PasoLeccion(
    titulo: titulo,
    texto: '',
    boton: x('empezamos'),
    minutos: d.minutos,
    rexistro: repaso
        ? vuelven.take(4).toList(growable: false)
        : (dia >= 2 && dia <= 4)
            ? doDia.take(4).toList(growable: false)
            : protas,
    entrada: EntradaDaGuia(
      que: repaso
          ? [
              x('que_repaso'),
              if (escena.steam case final s?) 'STEAM: ${s.resolve(lang)}',
            ].join('\n\n')
          : d.que.resolve(lang).replaceAll('{neno}', nome ?? x('neno')),
      para: d.para.resolve(lang),
      necesitades: necesitades,
      minutos: x('minutos').replaceAll('{n}', '${d.minutos}'),
      protagonistas: protas,
      vosasTres: x('vosas_tres'),
      etiquetaQue: x('que_facedes'),
      etiquetaPara: x('para_que'),
      etiquetaNecesitades: x('que_necesitades'),
      fio: dia == 1 ? x('fio') : null,
      aberto: pasado ? x('aberto') : null,
    ),
  );

  PasoLeccion propio(ActividadeDaGuia a, [String? t]) =>
      PasoLeccion(titulo: t ?? titulo, texto: '', guia: a);

  PezaDaLeccion? frase(int i) {
    if (i >= leccion.dias.length) return null;
    final dd = leccion.dias[i];
    final en = dd.en;
    if (en == null || en.isEmpty) return null;
    return PezaDaLeccion(tipo: 'frase', en: en, significado: dd.significado);
  }

  final actividade = <PasoLeccion>[];
  if (dia == 1 || dia == 7) {
    for (final (i, p) in protas.indexed) {
      final ocos = <String, String?>{
        'neno': nome ?? x('neno'),
        'xesto': minuscula(p.xesto?.resolve(lang) ?? ''),
        // De «Alto, alta» basta la primera para decirlo seguido.
        'significado':
            minuscula((p.significado?.resolve(lang) ?? '').split(',').first),
      };
      actividade.add(propio(
        ActividadeDaGuia(palabra: p, blocos: blocos(ocos)),
        '${d.verbo.resolve(lang)}, ${i + 1} de ${protas.length}',
      ));
    }
  } else if (dia == 2) {
    final r = escena.capas[capa]?.rutinas[rutina] ??
        escena.capas['nucleo']?.rutinas[rutina] ??
        leccion.capas['nucleo']?.rutinas[rutina];
    final momento =
        (guia.momentos[rutina] ?? guia.momentos['bano'])!.resolve(lang);
    actividade.add(propio(ActividadeDaGuia(
      momento: momento,
      frase: r == null
          ? frase(1)
          : PezaDaLeccion(tipo: 'frase', en: r.en, significado: r.xesto),
      blocos: blocos({'momento': momento}),
    )));
  } else if (dia == 3 || dia == 4) {
    // La semana 4 se repite el experimento entero.
    final paso = ex == null
        ? ''
        : numero <= 3 && numero <= ex.casa.length
            ? ex.casa[numero - 1].resolve(lang)
            : ex.casa.map((c) => c.resolve(lang)).join(' ');
    actividade.add(propio(ActividadeDaGuia(
      datos: [
        if (ex != null) ...[
          (rotulo: x('o_experimento'), texto: ex.titulo.resolve(lang)),
          (rotulo: x(dia == 3 ? 'que_ides_facer' : 'o_paso'), texto: paso),
          (rotulo: x('o_que_usades'), texto: materiais),
        ],
      ],
      frase: frase(dia - 1),
      seguridade: ex == null
          ? null
          : '${x('con_coidado')}: ${ex.seguridade.resolve(lang)}',
      aoLado: x('ao_lado'),
      blocos: blocos({'neno': nome ?? x('neno')}),
    )));
  } else {
    actividade.add(propio(ActividadeDaGuia(
      conto: conto,
      abrirConto: conto == null ? null : x('abrir_conto'),
      senConto: conto == null ? x('sen_conto') : null,
      blocos: blocos(const {}),
    )));
    if (abrirConto != null && conto != null) {
      final a = actividade.removeLast();
      actividade.add(PasoLeccion(
          titulo: a.titulo, texto: '', guia: a.guia, abrirConto: abrirConto));
    }
  }

  final enProtas = {for (final p in protas) norm(p.en)};
  final naLista = repaso
      ? vuelven
      : switch (dia) {
          1 => [
              for (final p in doDia)
                if (!enProtas.contains(norm(p.en))) p,
            ],
          5 => protas,
          7 => const <PezaDaLeccion>[],
          _ => doDia,
        };
  final lista = naLista.isEmpty
      ? null
      : PasoLeccion(
          titulo: x(!repaso && dia == 1
              ? 'e_estas'
              : !repaso && dia == 5
                  ? 'vosas_tres'
                  : 'palabras_hoxe'),
          texto: x('toca_fila'),
          lista: [
            for (final p in naLista)
              (peza: p, conexion: daPalabra[norm(p.en)]?.conexion),
          ],
        );

  final pasos = [entrada, ...actividade, if (lista != null) lista];
  if (repaso) return pasos;

  pasos.add(PasoLeccion(
    titulo: x('pausa'),
    texto: '',
    pausa: true,
    boton: x('seguir'),
    rematar: x('rematar'),
  ));
  // El domingo termina aquí.
  if (dia == 7) return pasos;

  // Lo de siempre, en su orden, menos la portada y las palabras ya vistas.
  final vistas = {
    ...enProtas.where((_) => dia == 1 || dia == 5),
    for (final p in naLista) norm(p.en),
  };
  for (final s in base.skip(1)) {
    if (ePalabra(s)) {
      if (vistas.contains(norm(s.peza!.en))) continue;
      pasos.add(PasoLeccion(
        titulo: x('escoita_xesto'),
        texto: s.texto,
        peza: s.peza,
        conexion: s.conexion,
      ));
    } else if (s.dialogo != null) {
      pasos.add(PasoLeccion(
        titulo: s.titulo,
        texto: s.texto,
        dialogo: s.dialogo,
        laminas: s.laminas,
        toca: s.toca,
        dialogoPeche: x('dialogo_peche'),
      ));
    } else {
      pasos.add(s);
    }
  }
  return pasos;
}
