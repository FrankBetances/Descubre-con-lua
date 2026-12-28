import 'package:flutter/foundation.dart';

import '../../../core/curriculum/escenas.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../data/models/guia_dias_model.dart';
import '../../../data/models/leccion_model.dart';
import '../../../data/models/steam_do_mes_model.dart';
import '../../leccions/widgets/proxecto_0_2.dart';
import 'learn_duolingo.dart';

/// O-20261228-1: lo que abre cada día del camino en casa. Primero la entrada,
/// después la actividad propia del día, las palabras jugando, la pausa y, si
/// se quiere seguir, las preguntas, el diálogo y el repaso de siempre.
///
/// De 2 a 6 todo sale de [pasosDaEscena] y, de 0 a 2, de [pasosDoProxecto]:
/// no se quita ninguna palabra, pregunta ni paso del diálogo (R-3569). Solo
/// dejan de repetirse las pantallas de palabra que ya han salido como
/// protagonistas o en la lista.
List<PasoLeccion> pasosDaGuia({
  required GuiaDias guia,
  required Leccion leccion,
  // De 2 a 6 años, la escena de la semana. De 0 a 2, el proyecto del mes y la
  // semana que toca, y además su escena: nada de lo que abría se quita.
  EscenaSemana? escena,
  Proxecto02? proxecto,
  int semana = 1,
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
        escena!,
        lang,
        leccion: leccion,
        cupo: cupo,
        dia: diaEscena,
      );
  bool ePalabra(PasoLeccion s) => s.peza?.tipo == 'palabra';

  // De 0 a 2, las palabras de la semana con el cupo del niño, que nunca baja
  // de dos.
  final semanaDoProxecto = [
    for (final w in proxecto?.daSemanaConCupo(
          semana,
          cupo == null || cupo <= 0 || cupo > 1 ? cupo : 2,
        ) ??
        const <PalabraProxecto>[])
      PezaDaLeccion(
        tipo: 'palabra',
        en: w.en,
        significado: w.significado,
        lamina: w.lamina,
        xesto: w.xesto,
      ),
  ];

  final base = proxecto == null
      ? daEscena(dia)
      : pasosDoProxecto(proxecto, semana, lang,
          cupo: cupo == null || cupo <= 0 || cupo > 1 ? cupo : 2);

  // La pantalla de cada palabra, con su gesto y su conexión: primero la de
  // este día y, si no, la de otro de la misma semana.
  final daPalabra = <String, PasoLeccion>{};
  if (proxecto == null) {
    for (final s in [
      ...base,
      for (var i = 1; i <= 4; i++) ...daEscena(i),
      ...daEscena(null),
    ]) {
      if (ePalabra(s)) daPalabra.putIfAbsent(norm(s.peza!.en), () => s);
    }
  }

  final repaso = vuelven != null;
  PezaDaLeccion enEscena(PezaDaLeccion p) => daPalabra[norm(p.en)]?.peza ?? p;
  final novas = [
    for (final p in leccion.novas)
      if (p.en.isNotEmpty) p,
  ];

  // Las protagonistas de la semana. De 2 a 6, las primeras nuevas que están en
  // las palabras de la semana, con lámina, gesto y conexión; si faltan, las
  // del lunes de la escena y las de los demás días.
  List<PezaDaLeccion> daSemana() {
    if (proxecto != null) return semanaDoProxecto.take(3).toList();
    final dentro = <String>{
      for (var i = 1; i <= 4; i++)
        for (final w in escena!.palabrasDelDia(i)) norm(w.en),
    };
    final out = <String, PezaDaLeccion>{};
    for (final en in [
      for (final p in novas)
        if (dentro.contains(norm(p.en))) p.en,
      for (var i = 1; i <= 4; i++)
        for (final w in escena!.palabrasDelDia(i)) w.en,
    ]) {
      if (out.length == 3) break;
      final s = daPalabra[norm(en)];
      final p = s?.peza;
      if (p?.lamina == null || p?.xesto == null || s?.conexion == null) {
        continue;
      }
      out.putIfAbsent(norm(en), () => p!);
    }
    return out.values.toList(growable: false);
  }

  final protas = vuelven == null
      ? daSemana()
      : vuelven
          .where((p) => p.en.isNotEmpty)
          .take(3)
          .map(enEscena)
          .toList(growable: false);
  final enProtas = {for (final p in protas) norm(p.en)};

  // Las nuevas que iban delante y no son protagonistas no se pierden: van en
  // la lista del lunes (R-3569).
  final soltas = <PezaDaLeccion>[
    if (proxecto == null && !repaso)
      for (final p in novas.take(3))
        if (!enProtas.contains(norm(p.en))) enEscena(p),
  ];

  // Las palabras propias del día: de lunes a jueves; de 0 a 2, las de la
  // semana todos los días.
  final doDia = <PezaDaLeccion>[
    if (proxecto != null)
      ...semanaDoProxecto
    else if (dia <= 4)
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

  // El martes, con la rutina de la familia. La capa de apoyo, y de 0 a 2
  // todas, no traen una frase sino una palabra con su gesto.
  final rutinas =
      proxecto != null ? proxecto.capasDaSemana(semana) : escena!.capas;
  final r = rutinas[capa]?.rutinas[rutina] ??
      rutinas['nucleo']?.rutinas[rutina] ??
      leccion.capas['nucleo']?.rutinas[rutina];
  PezaDaLeccion? palabraDaRutina;
  if (r != null && (proxecto != null || capa == 'apoio')) {
    final k = norm(r.en);
    if (proxecto != null) {
      final w = proxecto.palabras.where((w) => norm(w.en) == k).firstOrNull;
      if (w != null) {
        palabraDaRutina = PezaDaLeccion(
          tipo: 'palabra',
          en: w.en,
          significado: w.significado,
          xesto: w.xesto,
        );
      }
    } else {
      final w = escena!.palabras.values.where((w) => norm(w.en) == k);
      if (w.isNotEmpty) {
        palabraDaRutina = PezaDaLeccion(
          tipo: 'palabra',
          en: w.first.en,
          significado: w.first.significado,
          xesto: daPalabra[k]?.peza?.xesto ?? w.first.xesto ?? r.xesto,
        );
      }
    }
  }
  final soaPalabra = dia == 2 && palabraDaRutina != null;

  // La frase de la rutina trae su traducción en `xesto`. Donde los datos traen
  // ahí un gesto (sin punto final), la traducción es la de esa misma frase en
  // las preguntas de la escena: nunca un gesto como significado.
  LocalizedString? traducion() {
    if (r == null) return null;
    if (RegExp(r'[.!?]$').hasMatch(r.xesto.es.trim())) return r.xesto;
    final k = norm(r.en);
    for (final q in [
      ...?escena?.cadena,
      for (final d in escena?.dias ?? const <DiaEscena>[]) ...d.cadena,
    ]) {
      if (norm(q.en) == k) return q.significado;
    }
    for (final q in escena?.dialogo ?? const <PasoDialogo>[]) {
      if (norm(q.en) == k) return q.significado;
      if (norm(q.respuesta) == k) return q.respuestaSignificado;
    }
    return null;
  }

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
        linas: linas([
          for (final l in soaPalabra ? d.fasPalabra : d.fas) l.resolve(lang)
        ]),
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
              if (proxecto?.steam ?? escena?.steam case final s?)
                'STEAM: ${s.resolve(lang)}',
            ].join('\n\n')
          : ((soaPalabra ? d.quePalabra : null) ?? d.que)
              .resolve(lang)
              .replaceAll('{neno}', nome ?? x('neno')),
      para: d.para.resolve(lang),
      necesitades: necesitades,
      minutos: x('minutos').replaceAll('{n}', '${d.minutos}'),
      protagonistas: protas,
      vosasTres: x(protas.length < 3 ? 'vosas_poucas' : 'vosas_tres'),
      etiquetaQue: x('que_facedes'),
      etiquetaPara: x('para_que'),
      etiquetaNecesitades: x('que_necesitades'),
      fio: dia == 1 ? x(protas.length < 3 ? 'fio_poucas' : 'fio') : null,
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
        ActividadeDaGuia(
          palabra: p,
          conexion: daPalabra[norm(p.en)]?.conexion,
          blocos: blocos(ocos),
        ),
        '${d.verbo.resolve(lang)}, ${i + 1} de ${protas.length}',
      ));
    }
  } else if (dia == 2) {
    final chave = guia.momentos.containsKey(rutina) ? rutina : 'bano';
    final momento = guia.momentos[chave]!.resolve(lang);
    actividade.add(propio(ActividadeDaGuia(
      momento: momento,
      // El recuadro del escudo, con el cuidado propio de ese momento.
      seguridade:
          '${x('con_coidado')}: ${guia.coidadoMomentos[chave]!.resolve(lang)}',
      frase: palabraDaRutina ??
          (r == null
              ? frase(1)
              : PezaDaLeccion(
                  tipo: 'frase', en: r.en, significado: traducion())),
      blocos: blocos({
        'momento': momento,
        'xesto': minuscula(palabraDaRutina?.xesto?.resolve(lang) ?? ''),
      }),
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
      blocos: blocos({'neno': nome ?? x('neno')}),
    )));
    if (abrirConto != null && conto != null) {
      final a = actividade.removeLast();
      actividade.add(PasoLeccion(
          titulo: a.titulo, texto: '', guia: a.guia, abrirConto: abrirConto));
    }
  }

  final semProtas = [
    for (final p in doDia)
      if (!enProtas.contains(norm(p.en))) p,
  ];
  final naLista = repaso
      ? vuelven
      : proxecto != null
          // De 0 a 2, todas las de la semana menos las que ese día ya han
          // tenido su pantalla.
          ? (dia == 1 || dia == 7 ? semProtas : doDia)
          : switch (dia) {
              1 => <PezaDaLeccion>[
                  ...semProtas,
                  for (final p in soltas)
                    if (!semProtas.any((q) => norm(q.en) == norm(p.en))) p,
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
              : !repaso && dia == 5 && proxecto == null
                  ? 'vosas_tres'
                  : 'palabras_hoxe'),
          texto: naLista.any((p) => daPalabra[norm(p.en)]?.conexion != null)
              ? x('toca_fila')
              : '',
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
  // De 2 a 6 el domingo termina aquí. De 0 a 2, cada día sigue con lo suyo.
  if (dia == 7 && proxecto == null) return pasos;

  // Lo de siempre, en su orden, menos la portada y las palabras ya vistas. De
  // 0 a 2, lo de la escena de la semana y después la canción y la rima.
  final vistas = {
    ...enProtas.where((_) => dia == 1 || dia == 5 || dia == 7),
    for (final p in naLista) norm(p.en),
  };
  // La escena abre con su portada; el proyecto, ya con su primera palabra.
  for (final s in [
    if (proxecto == null)
      ...base.skip(1)
    else ...[
      if (escena != null) ...daEscena(dia).skip(1),
      ...base,
    ],
  ]) {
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
