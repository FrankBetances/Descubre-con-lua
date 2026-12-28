import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/repetir_ingles.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/audio/widgets/boton_escuchar.dart';
import '../../../core/brand/imaxe_escena.dart';
import '../../../core/curriculum/escenas.dart';
import '../../../core/brand/lua_valeria.dart';
import '../../../core/brand/pixel_award.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/localization/significados.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/mouth_viseme_widget.dart';
import '../../../core/widgets/celebracion_xuntos.dart';
import '../../../core/widgets/movimiento.dart';
import '../../../core/widgets/session_countdown_timer.dart';
import '../../../core/widgets/toca_e_celebra.dart';
import '../../../core/widgets/word_phonetic_card.dart';
import '../../../data/models/guia_dias_model.dart';
import '../../../data/models/leccion_model.dart';
import '../../../data/models/word_item_model.dart';
import '../../criancas/criancas_store.dart';
import '../../criancas/marcar_palabras_screen.dart';
import '../../criancas/xogo_lua.dart';
import '../../leccions/widgets/proxecto_0_2.dart';
import '../../../data/models/plan_escoita_model.dart';
import 'paso_escoita.dart';
import 'vistas_da_guia.dart';
import '../../leccions/widgets/lua_pregunta.dart';
import '../../aprender/xogos/vista_xogo.dart';
import '../../../data/models/xogo_model.dart';

/// La pantalla «Learn» de duolingo-clone, copiada (O-20261109-5).
///
/// Fuente: sanidhyy/duolingo-clone (MIT): `app/(main)/learn/unit-banner.tsx`,
/// `lesson-button.tsx`, `components/user-progress.tsx`, `app/lesson/header.tsx`,
/// `footer.tsx`, `quiz.tsx` y `result-card.tsx`. Mismos colores (green-500 y
/// green-600, neutral-200 y neutral-400, orange-400 y rose-500), el mismo
/// zigzag de 8 nodos, el nodo actual con su anillo y su cartel «Start», la
/// barra de la lección con la X y el botón de abajo, y la pantalla de fin con
/// «Total XP». Lo que cambia: los corazones son la racha, y el premio es Lúa.
class DuoCores {
  // O-20261222-3: los colores de earlifyhealth.com. El petróleo con blanco da
  // 6:1 y la tinta sobre los campos, más de 8:1.
  static const verde = AppTheme.petroleo;
  static const verdeBorde = Color(0xFF0A525E);
  static const verdeClaro = AppTheme.turquesa;
  static const bloqueado = Color(0xFFDCE9E6);
  static const bloqueadoBorde = Color(0xFF8FA3A0);
  static const laranxa = AppTheme.campoCoral;
  static const laranxaTexto = Color(0xFFB23A1E);
  static const rosa = AppTheme.campoRosa;
  static const rosaTexto = Color(0xFFB0215F);
  static const trilla = Color(0xFFDCE9E6);
  static const textoVerde = AppTheme.petroleo;
}

/// `user-progress.tsx`: el curso a la izquierda, los puntos y la racha.
class CabeceraLearn extends StatelessWidget {
  final Widget curso;
  final int xp;
  final int racha;
  const CabeceraLearn({
    super.key,
    required this.curso,
    required this.xp,
    required this.racha,
  });

  @override
  Widget build(BuildContext context) => Row(
        key: const Key('learn_cabeceira'),
        children: [
          Flexible(child: curso),
          const SizedBox(width: 8),
          const PixelAward(
              glyph: AwardGlyph.star, tier: AwardTier.gold, size: 26),
          const SizedBox(width: 4),
          Text(
            '$xp',
            key: const Key('learn_xp'),
            style: const TextStyle(
              fontSize: 17,
              fontWeight: FontWeight.w900,
              color: DuoCores.laranxaTexto,
            ),
          ),
          const SizedBox(width: 12),
          PixelAward(
            glyph: AwardGlyph.flame,
            tier: tierDeRacha(racha),
            size: 24,
            locked: racha == 0,
          ),
          const SizedBox(width: 4),
          Text(
            '$racha',
            key: const Key('learn_racha'),
            style: const TextStyle(
              fontSize: 17,
              fontWeight: FontWeight.w900,
              color: DuoCores.rosaTexto,
            ),
          ),
        ],
      );
}

/// `unit-banner.tsx`: la caja verde con el título de la unidad y «Continuar».
class BannerUnidade extends StatelessWidget {
  final String titulo;
  final String descricion;
  final String continuar;
  final VoidCallback? onContinuar;

  /// O-20261222-3: el campo de color de la edad.
  final Color campo;

  /// O-20261228-1: lo de hoy: qué toca, qué hacéis, cuánto y qué hace falta.
  final List<String> hoxe;
  const BannerUnidade({
    super.key,
    required this.titulo,
    required this.descricion,
    required this.continuar,
    this.onContinuar,
    this.campo = AppTheme.campoMenta,
    this.hoxe = const [],
  });

  @override
  Widget build(BuildContext context) => Entrada(
        child: Pulsable(
          child: GestureDetector(
            onTap: onContinuar,
            child: Container(
              key: const Key('learn_banner'),
              clipBehavior: Clip.antiAlias,
              decoration: BoxDecoration(
                color: campo,
                borderRadius: BorderRadius.circular(28),
              ),
              child: Stack(
                children: [
                  // Dos lunas de adorno, sin texto ni toque.
                  const Positioned(
                    right: -26,
                    top: -30,
                    child: _Circulo(diametro: 110),
                  ),
                  const Positioned(
                    right: 46,
                    bottom: -38,
                    child: _Circulo(diametro: 70),
                  ),
                  Padding(
                    padding: const EdgeInsets.symmetric(
                        horizontal: 18, vertical: 12),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          titulo,
                          style: const TextStyle(
                            fontFamily: AppTheme.fontTitulos,
                            fontSize: 26,
                            fontWeight: FontWeight.w600,
                            height: 1.05,
                            color: AppTheme.tinta,
                          ),
                        ),
                        const SizedBox(height: 4),
                        Text(
                          descricion,
                          style: const TextStyle(
                            fontSize: 15.5,
                            height: 1.3,
                            fontWeight: FontWeight.w600,
                            color: AppTheme.tinta,
                          ),
                        ),
                        if (hoxe.isNotEmpty) ...[
                          const SizedBox(height: 8),
                          Container(
                            key: const Key('learn_banner_hoxe'),
                            width: double.infinity,
                            padding: const EdgeInsets.all(10),
                            decoration: BoxDecoration(
                              color: Colors.white,
                              borderRadius: BorderRadius.circular(16),
                            ),
                            child: Row(
                              children: [
                                Expanded(
                                  child: Column(
                                    crossAxisAlignment:
                                        CrossAxisAlignment.start,
                                    children: [
                                      for (final (i, l) in hoxe.indexed)
                                        Text(
                                          l,
                                          style: TextStyle(
                                            fontSize: i == 0 ? 17 : 14,
                                            height: 1.3,
                                            fontWeight: i == 0
                                                ? FontWeight.w800
                                                : FontWeight.w600,
                                            color: AppTheme.tinta,
                                          ),
                                        ),
                                    ],
                                  ),
                                ),
                                const SizedBox(width: 8),
                                // La caja se toca: este es el aviso.
                                const Icon(
                                  Icons.play_circle_fill_rounded,
                                  key: Key('learn_banner_play'),
                                  color: DuoCores.verde,
                                  size: 44,
                                ),
                              ],
                            ),
                          ),
                        ],
                        // En la fuente el botón va `hidden ... xl:flex`: en el móvil no
                        // sale, y la caja entera se toca.
                        if (onContinuar != null &&
                            MediaQuery.sizeOf(context).width >= 600) ...[
                          const SizedBox(height: 12),
                          _BotonDuo(
                            key: const Key('learn_banner_continuar'),
                            texto: continuar,
                            fondo: Colors.white,
                            borde: const Color(0xFFD4D4D4),
                            cor: DuoCores.textoVerde,
                            onTap: onContinuar,
                            icono: Icons.menu_book_rounded,
                          ),
                        ],
                      ],
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      );
}

class _Circulo extends StatelessWidget {
  final double diametro;
  const _Circulo({required this.diametro});

  @override
  Widget build(BuildContext context) => Container(
        width: diametro,
        height: diametro,
        decoration: const BoxDecoration(
          shape: BoxShape.circle,
          color: Color(0x59FFFFFF),
        ),
      );
}

/// Un botón de Duolingo: color plano con el borde inferior grueso.
class _BotonDuo extends StatelessWidget {
  final String texto;
  final Color fondo;
  final Color borde;
  final Color cor;
  final VoidCallback? onTap;
  final IconData? icono;
  final bool ancho;
  const _BotonDuo({
    super.key,
    required this.texto,
    required this.fondo,
    required this.borde,
    required this.cor,
    required this.onTap,
    this.icono,
    this.ancho = false,
  });

  @override
  Widget build(BuildContext context) {
    final off = onTap == null;
    return Semantics(
      button: true,
      child: Pulsable(
        child: GestureDetector(
          onTap: onTap,
          child: Container(
            width: ancho ? double.infinity : null,
            constraints: const BoxConstraints(minHeight: 54),
            padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 10),
            decoration: ShapeDecoration(
              color: off ? DuoCores.bloqueado : fondo,
              shape: StadiumBorder(side: BorderSide(color: borde)),
            ),
            child: Row(
              mainAxisSize: ancho ? MainAxisSize.max : MainAxisSize.min,
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                if (icono != null) ...[
                  Icon(icono, color: off ? Colors.white : cor, size: 20),
                  const SizedBox(width: 8),
                ],
                Flexible(
                  child: Text(
                    texto,
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      fontFamily: AppTheme.fontFamily,
                      fontSize: 17,
                      fontWeight: FontWeight.w700,
                      color: off ? Colors.white : cor,
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

enum EstadoNodo { feito, actual, bloqueado }

/// `lesson-button.tsx`: los nodos en zigzag. El ciclo de 8 y la sangría de
/// 40 px son los de la fuente; el último lleva corona.
class CaminoNodos extends StatelessWidget {
  final List<String> etiquetas;
  final int actual;
  final bool feitoHoxe;
  final String empezar;
  final ValueChanged<int> onNodo;
  final Widget? lua;

  /// O-20261226-5: lo que Lúa enseña debajo de ella, en el hueco a la derecha
  /// del jueves y del viernes.
  final Widget? globo;

  /// O-20261217-3: las preguntas de la escena que Lúa hace en las ruedas.
  final List<PreguntaEscena> preguntas;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  /// O-20261228-1: el icono y el verbo de cada día. Sin ellos el camino es el
  /// de siempre: estrella, corona y tic en lo pasado.
  final List<IconData>? iconos;
  final List<String>? verbos;

  const CaminoNodos({
    super.key,
    required this.etiquetas,
    required this.actual,
    required this.feitoHoxe,
    required this.empezar,
    required this.onNodo,
    this.lua,
    this.globo,
    this.preguntas = const [],
    this.language = AppLanguage.es,
    this.audioService,
    this.iconos,
    this.verbos,
  });

  static double sangria(int i) {
    final c = i % 8;
    final int n;
    if (c <= 2) {
      n = c;
    } else if (c <= 6) {
      n = 4 - c;
    } else {
      n = c - 8;
    }
    return n * 40.0;
  }

  @override
  Widget build(BuildContext context) {
    // O-20261118-1: Lúa va pegada al camino, en el hueco que deja el zigzag
    // al irse a la izquierda (nodos 1-3), no contra el borde de la pantalla.
    return LayoutBuilder(
      builder: (context, c) => SizedBox(
        key: const Key('learn_camino'),
        width: double.infinity,
        child: Stack(
          alignment: Alignment.topCenter,
          children: [
            if (lua != null && preguntas.isNotEmpty)
              Positioned(
                key: const Key('learn_lua'),
                left: c.maxWidth / 2 + 6,
                right: 0,
                top: 70,
                // O-20261217-3: Lúa, animada en las ruedas, hace las
                // preguntas de la escena de la semana.
                child: Entrada(
                  orden: 6,
                  child: LuaPregunta(
                    lua: lua!,
                    preguntas: preguntas,
                    language: language,
                    audioService: audioService,
                  ),
                ),
              )
            else if (lua != null)
              Positioned(
                key: const Key('learn_lua'),
                // Con los verbos debajo, el nodo es más ancho. Y con la caja de
                // hoy encima, Lúa sube con su bocadillo para que Aprender
                // jugando se vea al abrir (O-20261226-5).
                left: c.maxWidth / 2 + (verbos == null ? 28 : 60),
                top: verbos == null ? 84 : 20,
                // O-20261119-7: Lúa entra, y salta si se la toca.
                child: Entrada(orden: 6, child: SaltoLua(child: lua!)),
              ),
            SizedBox(
              width: double.infinity,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.center,
                children: [
                  for (var i = 0; i < etiquetas.length; i++)
                    Padding(
                      padding: EdgeInsets.only(top: i == 0 ? 4 : 1),
                      // `right: ${rightPosition}px` de la fuente. Con relleno y
                      // no con Transform.translate: un nodo trasladado solo al
                      // pintar queda fuera de la caja de su padre y no recibe el
                      // toque (O-20261111-2, B: el miércoles no respondía).
                      child: Padding(
                        padding: EdgeInsets.only(
                          right: sangria(i) > 0 ? 2 * sangria(i) : 0,
                          left: sangria(i) < 0 ? -2 * sangria(i) : 0,
                        ),
                        child: Entrada(
                          orden: i + 1,
                          child: _Nodo(
                            key: ValueKey('learn_nodo_$i'),
                            avance: actual / etiquetas.length,
                            campo: AppTheme.campos[i % AppTheme.campos.length],
                            etiqueta: etiquetas[i],
                            estado: i < actual || (i == actual && feitoHoxe)
                                ? EstadoNodo.feito
                                : i == actual
                                    ? EstadoNodo.actual
                                    : EstadoNodo.bloqueado,
                            ultimo: i == etiquetas.length - 1,
                            empezar: empezar,
                            icono: iconos?[i],
                            verbo: verbos?[i],
                            // Con iconos, un día pasado no se tacha: la app no
                            // sabe si se jugó.
                            tic: iconos == null || (i == actual && feitoHoxe),
                            onTap: () => onNodo(i),
                          ),
                        ),
                      ),
                    ),
                ],
              ),
            ),
            // Encima del camino, para que reciba su toque. A la izquierda deja
            // libre el viernes con su «Empezar» (56 a cada lado del centro).
            if (globo != null)
              Positioned(
                key: const Key('learn_globo'),
                left: c.maxWidth / 2 + 62,
                right: 0,
                top: verbos == null ? 222 : 158,
                child: Entrada(orden: 7, child: Flotar(child: globo!)),
              ),
          ],
        ),
      ),
    );
  }
}

/// O-20261226-5: el bocadillo de Lúa. Una tarjeta de color con su punta hacia
/// la gata; un toque abre lo que dice.
class GloboLua extends StatelessWidget {
  final String id;
  final IconData icono;
  final String titulo;
  final String linea;
  final VoidCallback onTap;

  const GloboLua({
    super.key,
    required this.id,
    required this.icono,
    required this.titulo,
    required this.linea,
    required this.onTap,
  });

  static const double punta = 10;

  @override
  Widget build(BuildContext context) {
    // Con letra grande «Empezar» del viernes es más ancho: la tarjeta acaba
    // antes de llegar a él, y la línea la dice el lector de pantalla.
    final letraGrande = MediaQuery.textScalerOf(context).scale(1) > 1.15;
    final alto = letraGrande ? 136.0 : 196.0;
    return Semantics(
      button: true,
      label: '$titulo. ${linea.replaceAll('\n', ' ')}',
      excludeSemantics: true,
      child: Pulsable(
        child: DecoratedBox(
          decoration: const ShapeDecoration(
            shape: _FormaGlobo(),
            shadows: AppTheme.shadowCard,
          ),
          child: Material(
            color: AppTheme.campoRosa,
            shape: const _FormaGlobo(
              borde: BorderSide(color: Colors.white, width: 3),
            ),
            clipBehavior: Clip.antiAlias,
            child: InkWell(
              key: ValueKey('tarxeta_$id'),
              onTap: onTap,
              child: SizedBox(
                height: alto + punta,
                child: Padding(
                  padding: const EdgeInsets.fromLTRB(6, 10 + punta, 6, 10),
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Container(
                        width: 52,
                        height: 52,
                        decoration: const BoxDecoration(
                          color: Colors.white,
                          shape: BoxShape.circle,
                        ),
                        child: Icon(icono, color: AppTheme.tinta, size: 30),
                      ),
                      const SizedBox(height: 8),
                      // El hueco es fijo: con letra grande el título ocupa
                      // todo el ancho, sin cortarse ni tapar el camino.
                      Flexible(
                        child: FittedBox(
                          fit: BoxFit.scaleDown,
                          child: Text(
                            titulo.replaceFirst(' ', '\n'),
                            textAlign: TextAlign.center,
                            style: const TextStyle(
                              fontFamily: AppTheme.fontTitulos,
                              fontSize: 23,
                              fontWeight: FontWeight.w700,
                              color: AppTheme.tinta,
                              height: 1.1,
                            ),
                          ),
                        ),
                      ),
                      if (!letraGrande) ...[
                        const SizedBox(height: 6),
                        Text(
                          linea,
                          textAlign: TextAlign.center,
                          style: const TextStyle(
                            fontSize: 14,
                            color: AppTheme.tinta,
                            height: 1.25,
                          ),
                        ),
                      ],
                    ],
                  ),
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _FormaGlobo extends ShapeBorder {
  final BorderSide borde;
  const _FormaGlobo({this.borde = BorderSide.none});

  @override
  EdgeInsetsGeometry get dimensions => EdgeInsets.zero;

  @override
  Path getInnerPath(Rect rect, {TextDirection? textDirection}) =>
      getOuterPath(rect, textDirection: textDirection);

  @override
  Path getOuterPath(Rect rect, {TextDirection? textDirection}) {
    final teito = rect.top + GloboLua.punta;
    final caixa = Path()
      ..addRRect(RRect.fromLTRBR(rect.left, teito, rect.right, rect.bottom,
          const Radius.circular(22)));
    final punta = Path()
      ..moveTo(rect.left + 24, teito + 1)
      ..lineTo(rect.left + 28, rect.top)
      ..lineTo(rect.left + 46, teito + 1)
      ..close();
    return Path.combine(PathOperation.union, caixa, punta);
  }

  @override
  void paint(Canvas canvas, Rect rect, {TextDirection? textDirection}) {
    if (borde.style == BorderStyle.none) return;
    canvas.drawPath(
      getOuterPath(rect),
      borde.toPaint()..strokeJoin = StrokeJoin.round,
    );
  }

  @override
  ShapeBorder scale(double t) => _FormaGlobo(borde: borde.scale(t));
}

class _Nodo extends StatelessWidget {
  final double avance;

  /// O-20261222-3: cada día del camino tiene su color; el que aún no se abre
  /// lo enseña más claro, no en gris.
  final Color campo;
  final String etiqueta;
  final EstadoNodo estado;
  final bool ultimo;
  final String empezar;
  final VoidCallback onTap;
  final IconData? icono;
  final String? verbo;

  /// Un nodo hecho enseña el tic, salvo si el camino no sabe si se jugó.
  final bool tic;
  const _Nodo({
    super.key,
    this.icono,
    this.verbo,
    this.tic = true,
    this.avance = 0,
    this.campo = AppTheme.campoMenta,
    required this.etiqueta,
    required this.estado,
    required this.ultimo,
    required this.empezar,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final bloq = estado == EstadoNodo.bloqueado;
    final boton = Container(
      width: 60,
      height: 60,
      decoration: BoxDecoration(
        shape: BoxShape.circle,
        color: bloq ? Color.lerp(campo, Colors.white, 0.5) : campo,
        border: Border.all(color: Colors.white, width: 4),
        boxShadow: AppTheme.shadowCard,
      ),
      child: Icon(
        estado == EstadoNodo.feito && tic
            ? Icons.check_rounded
            : icono ??
                (ultimo ? Icons.workspace_premium_rounded : Icons.star_rounded),
        size: 32,
        color: bloq ? const Color(0x800A1E2E) : AppTheme.tinta,
      ),
    );
    // O-20261111-2 (B): los cinco nodos responden siempre. Quien los pinta
    // decide si abre la lección o avisa de cuándo se abre; aquí nunca hay un
    // toque mudo. El área de toque cubre el nodo y su etiqueta (≥ 48 px).
    return Semantics(
      button: true,
      label: verbo == null ? etiqueta : '$etiqueta. $verbo',
      child: Pulsable(
        child: GestureDetector(
          behavior: HitTestBehavior.opaque,
          onTap: onTap,
          child: ConstrainedBox(
            constraints: const BoxConstraints(minWidth: 88, minHeight: 48),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                // Con el verbo del día anterior justo encima, «Empezar»
                // necesita aire (también al flotar).
                if (estado == EstadoNodo.actual && verbo != null)
                  const SizedBox(height: 12),
                if (estado == EstadoNodo.actual)
                  SizedBox(
                    width: 88,
                    height: 116,
                    child: Stack(
                      alignment: Alignment.center,
                      clipBehavior: Clip.none,
                      children: [
                        Positioned(
                          top: 28,
                          child: SizedBox(
                            width: 88,
                            height: 88,
                            // O-20261119-8: el anillo de Valeria, que se
                            // dibuja con lo que va de semana.
                            child: AnilloAvance(
                              valor: avance,
                              tam: 88,
                              fondo: DuoCores.trilla,
                              cor: DuoCores.verdeClaro,
                            ),
                          ),
                        ),
                        // O-20261119-7: el de hoy late, para que se vea qué toca.
                        Positioned(
                          top: 42,
                          child: Halo(cor: DuoCores.verdeClaro, child: boton),
                        ),
                        Positioned(
                          top: 0,
                          child: Flotar(
                            child: Container(
                              key: const Key('learn_empezar'),
                              padding: const EdgeInsets.symmetric(
                                horizontal: 16,
                                vertical: 9,
                              ),
                              decoration: const ShapeDecoration(
                                color: AppTheme.tinta,
                                shape: StadiumBorder(),
                              ),
                              child: Text(
                                empezar.toUpperCase(),
                                style: const TextStyle(
                                  fontWeight: FontWeight.w900,
                                  letterSpacing: 0.6,
                                  color: Colors.white,
                                ),
                              ),
                            ),
                          ),
                        ),
                      ],
                    ),
                  )
                else
                  boton,
                const SizedBox(height: 2),
                Text(
                  etiqueta,
                  style: TextStyle(
                    fontSize: 13,
                    fontWeight: FontWeight.w800,
                    color: bloq ? AppTheme.textSecondary : AppTheme.tinta,
                  ),
                ),
                if (verbo case final v?)
                  SizedBox(
                    width: 104,
                    child: Text(
                      v,
                      textAlign: TextAlign.center,
                      maxLines: 2,
                      // Con letra muy grande no crece tanto que tape a Lúa;
                      // el lector de pantalla lo dice entero.
                      textScaler: MediaQuery.textScalerOf(context)
                          .clamp(maxScaleFactor: 1.2),
                      overflow: TextOverflow.ellipsis,
                      style: TextStyle(
                        fontSize: 14,
                        height: 1.15,
                        fontWeight: FontWeight.w600,
                        color: bloq ? AppTheme.textSecondary : AppTheme.tinta,
                      ),
                    ),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

/// Un paso de la lección: lo que hay que enseñar en esa pantalla.
class PasoLeccion {
  final String titulo;
  final String texto;
  final PezaDaLeccion? peza;

  /// O-20261111-1: la escena del reto, con su imagen encima del texto.
  final LocalizedString? escena;

  /// O-20261111-2: las láminas de lo que nombra un paso sin pieza propia
  /// (las palabras nuevas de la semana, la canción): clave y significado.
  final List<({String clave, String significado})> laminas;

  /// O-20261119-8: la actividad de escucha de la semana.
  final PasoEscoita? escoita;

  /// O-20261217-3: un paso del diálogo escalonado de Lúa, con su lámina.
  final PasoDialogo? dialogo;

  /// O-20261222-1: con qué otra palabra de la escena se conecta la del paso.
  final ({String texto, PalabraEscena con})? conexion;

  /// O-20261222-5: las palabras del repaso final, cada una con su voz.
  final List<PalabraEscena> voces;

  /// O-20261222-5: lo que se dice en la lengua de la pantalla (la canción).
  final LocalizedString? dito;

  /// O-20261224-1: la pregunta de tocar: sus láminas responden.
  final ({
    String preguntaId,
    List<OpcionToca> opcions,
    String? respuesta,
  })? toca;

  /// O-20261227-1: un paso de juego de «Aprender xogando».
  final PasoXogo? xogo;

  /// O-20261228-1: la guía de cada día en casa: la entrada, la actividad con
  /// sus tres bloques, la lista de palabras y la pausa.
  final EntradaDaGuia? entrada;
  final ActividadeDaGuia? guia;
  final List<PalabraDaLista>? lista;
  final bool pausa;
  final VoidCallback? abrirConto;

  /// Lo que dice el botón de abajo, y el segundo botón de la pausa.
  final String? boton;
  final String? rematar;

  /// Las palabras por las que se pregunta al terminar.
  final List<PezaDaLeccion>? rexistro;

  /// O-20261228-1: lo que dura el día; el reloj de arriba cuenta eso.
  final int? minutos;

  /// Lo que se dice al adulto tras la respuesta de Lúa, si cambia.
  final String? dialogoPeche;
  const PasoLeccion({
    required this.titulo,
    required this.texto,
    this.peza,
    this.escena,
    this.laminas = const [],
    this.escoita,
    this.dialogo,
    this.conexion,
    this.voces = const [],
    this.dito,
    this.toca,
    this.xogo,
    this.entrada,
    this.guia,
    this.lista,
    this.pausa = false,
    this.abrirConto,
    this.boton,
    this.rematar,
    this.rexistro,
    this.minutos,
    this.dialogoPeche,
  });

  bool get eDaGuia => entrada != null || guia != null || lista != null || pausa;
}

/// Cuántas palabras vencidas caben en un día de solo repaso (cinco minutos).
const maxRepasoDoDia = 10;

/// Los pasos del día: qué se hace, cada palabra nueva con su voz y la frase.
List<PasoLeccion> pasosDoDia(
  Leccion l,
  int dia,
  AppLanguage lang, {
  int? cupo,
  // O-20261201-6 y F-20261225-5: con más de 6 palabras vencidas el día no trae
  // nuevas; solo las que le vuelven a este niño.
  List<PezaDaLeccion>? vuelven,
  LocalizedString? steam,
}) {
  final isGl = lang == AppLanguage.gl;
  final d =
      l.dias.isEmpty ? null : l.dias[(dia - 1).clamp(0, l.dias.length - 1)];
  final novas = l.novasConCupo(cupo);
  final pezas = vuelven ?? (l.repaso ? [...novas, ...l.repasa] : novas);
  // O-20261111-2: la lámina de la escena solo va en el paso del reto (el día
  // cuyo inglés es la frase del reto). Los demás días enseñan los dibujos de
  // las palabras de la semana, que son las que ese paso nombra.
  final eReto =
      vuelven == null && d != null && d.en != null && d.en == l.reto.frase.en;
  final escena = eReto && l.escena.resolve(lang).isNotEmpty ? l.escena : null;
  final daSemana = [
    for (final p in pezas)
      if (p.lamina case final c?)
        (clave: c, significado: p.significado?.resolve(lang) ?? p.en),
  ];
  return [
    if (d != null)
      PasoLeccion(
        titulo: d.dia.resolve(lang),
        texto: vuelven == null
            ? d.texto.resolve(lang)
            : [
                isGl
                    ? 'Hoxe non entran palabras novas: repasade xuntos as que volven, co seu xesto.'
                    : 'Hoy no entran palabras nuevas: repasad juntos las que vuelven, con su gesto.',
                if (steam != null) 'STEAM: ${steam.resolve(lang)}',
              ].join('\n\n'),
        escena: escena,
        laminas: escena == null ? daSemana : const [],
      ),
    for (final p in pezas)
      if (p.en.isNotEmpty)
        PasoLeccion(
          titulo: isGl
              ? 'Escoita e repite con xesto'
              : 'Escucha y repite con gesto',
          texto: p.xesto?.resolve(lang) ?? '',
          peza: p,
        ),
    if (l.fraseGramatica case final f?)
      PasoLeccion(
        titulo: isGl ? 'A frase da semana' : 'La frase de la semana',
        texto: '',
        peza: f,
      ),
    if (PasoEscoita.para(l.id, PlanEscoita.lido) case final e?)
      PasoLeccion(titulo: e.titulo(lang), texto: '', escoita: e),
  ];
}

/// O-20261217-1: las palabras nuevas de la escena para este niño: el centro y
/// sus satélites, recortadas al cupo de su ajuste (nunca menos que el centro).
List<String> palabrasDaEscena(EscenaSemana e, {int? cupo}) {
  final todas = [e.centro, ...e.satelites];
  if (cupo == null || cupo >= todas.length) return todas;
  return todas.take(cupo < 1 ? 1 : cupo).toList(growable: false);
}

/// O-20261217-1: los pasos de EMPEZAR salen de la escena de la semana: su
/// tema y STEAM, cada palabra centro y satélite con su lámina y su voz, la
/// cadena de preguntas en orden y, al final, los repasos dentro de la escena.
/// El gesto de cada palabra se toma de la lección, si la trae. La pregunta
/// no enseña la respuesta en grande: solo las láminas para elegir.
List<PasoLeccion> pasosDaEscena(
  EscenaSemana e,
  AppLanguage lang, {
  Leccion? leccion,
  int? cupo,
  int? dia,
}) {
  // O-20261222-1: de 2 a 6 años cada día del círculo abre lo suyo, con la
  // misma forma que 0 a 2: la escena, sus palabras y sus preguntas.
  final propias = dia == null ? const <PalabraEscena>[] : e.palabrasDelDia(dia);
  if (dia != null) e = e.paraElDia(dia);
  final isGl = lang == AppLanguage.gl;
  final xestos = <String, LocalizedString>{
    for (final p in [
      ...?leccion?.xaSabe,
      ...?leccion?.novas,
      ...?leccion?.repasa,
    ])
      if (p.xesto case final x?) p.en.trim().toLowerCase(): x,
  };
  PezaDaLeccion peza(PalabraEscena w) => PezaDaLeccion(
        tipo: 'palabra',
        en: w.en,
        significado: w.significado,
        lamina: w.lamina,
        xesto: w.xesto ?? xestos[w.en.trim().toLowerCase()],
      );
  ({String clave, String significado})? lamina(String k) {
    final w = e.palabras[k];
    final c = w?.lamina;
    if (w == null || c == null) return null;
    return (clave: c, significado: w.significado.resolve(lang));
  }

  final foco = propias.isEmpty
      ? palabrasDaEscena(e, cupo: cupo)
      : [for (final w in propias) w.clave];
  ({String texto, PalabraEscena con})? conexion(String k) {
    if (e.dialogo.isEmpty) return null;
    // Primero la suya, escrita a mano; si no, otra que la nombre.
    for (final c in [
      ...e.conexiones.where((c) => c.de == k && c.frase != null),
      ...e.conexiones,
    ]) {
      if (c.de != k && c.a != k) continue;
      final con = e.palabras[c.de == k ? c.a : c.de];
      final texto = c.enTexto(lang);
      if (con != null && texto != null) return (texto: texto, con: con);
    }
    return null;
  }

  // O-20261224-1: las de hacer con el cuerpo también se tocan, sin respuesta:
  // cualquiera de sus láminas es buena.
  ({String preguntaId, List<OpcionToca> opcions, String? respuesta})? toca(
      int i, PreguntaEscena q) {
    final opcions = [
      for (final k in q.esToca ? q.opciones : q.palabras)
        if (e.palabras[k] case final w?)
          if (w.lamina case final c?)
            OpcionToca(id: k, en: w.en, significado: w.significado, lamina: c),
    ];
    if (q.esToca ? !opcions.any((o) => o.id == q.respuesta) : opcions.isEmpty) {
      return null;
    }
    return (
      preguntaId: '${e.id}/${dia ?? 0}/$i',
      opcions: opcions,
      respuesta: q.esToca ? q.respuesta : null,
    );
  }

  String indicacion(PreguntaEscena q) {
    if (q.esToca) {
      return isGl
          ? 'Que toque a lámina que responde.'
          : 'Que toque la lámina que responde.';
    }
    final corpo = isGl
        ? 'Que o faga co corpo ou o busque na casa.'
        : 'Que lo haga con el cuerpo o lo busque en casa.';
    if (!q.palabras.any((k) => lamina(k) != null)) return corpo;
    return '$corpo ${isGl ? 'Tamén pode tocar a imaxe.' : 'También puede tocar la imagen.'}';
  }

  final steam = e.steam?.resolve(lang);
  return [
    PasoLeccion(
      titulo: isGl ? 'A escena da semana' : 'La escena de la semana',
      texto: [
        e.tema.resolve(lang),
        if (steam != null && steam.isNotEmpty) 'STEAM: $steam',
      ].join(' · '),
      laminas: [
        for (final k in foco)
          if (lamina(k) case final l?) l
      ],
    ),
    for (final k in foco)
      if (e.palabras[k] case final w?)
        PasoLeccion(
          titulo: isGl
              ? 'Escoita e repite con xesto'
              : 'Escucha y repite con gesto',
          texto: peza(w).xesto?.resolve(lang) ?? '',
          peza: peza(w),
          conexion: conexion(k),
        ),
    // Como en 0 a 2: tras las palabras, las preguntas, una por pantalla y
    // con sus láminas.
    for (final (i, q) in e.cadena.indexed)
      PasoLeccion(
        titulo: isGl
            ? 'Pregunta ${i + 1} de ${e.cadena.length}'
            : 'Pregunta ${i + 1} de ${e.cadena.length}',
        texto: indicacion(q),
        peza: PezaDaLeccion(
          tipo: 'frase',
          en: q.en,
          significado: q.significado,
        ),
        laminas: [
          for (final k in q.esToca ? q.opciones : q.palabras)
            if (lamina(k) case final l?) l,
        ],
        toca: toca(i, q),
      ),
    // O-20261217-3: de 2 a 6 años, el diálogo escalonado de Lúa tras
    // las preguntas: ancla en lo que ya sabe, qué es, cómo
    // es, qué hace, qué pasa y por qué, y en casa.
    for (final (i, d) in e.dialogo.indexed)
      PasoLeccion(
        titulo: isGl
            ? 'Paso ${i + 1} de ${e.dialogo.length} · ${d.nomeFase.resolve(lang)}'
            : 'Paso ${i + 1} de ${e.dialogo.length} · ${d.nomeFase.resolve(lang)}',
        texto: '',
        dialogo: d,
        laminas: [
          if (lamina(d.lamina) case final l?) l,
        ],
        // O-20261224-1: cualquier respuesta vale y la imagen celebra.
        toca: switch (e.palabras[d.lamina]) {
          final w? when w.lamina != null => (
              preguntaId: '${e.id}/${dia ?? 0}/d$i',
              opcions: [
                OpcionToca(
                    id: w.clave,
                    en: w.en,
                    significado: w.significado,
                    lamina: w.lamina),
              ],
              respuesta: null,
            ),
          _ => null,
        },
      ),
    if (e.repasa.isNotEmpty)
      PasoLeccion(
        titulo: isGl ? 'Repasamos na escena' : 'Repasamos en la escena',
        texto: isGl
            ? 'Toca cada palabra, escoitádea e facede o xesto.'
            : 'Toca cada palabra, escuchadla y haced el gesto.',
        voces: [
          for (final k in e.repasa)
            if (e.palabras[k] case final w?) w,
        ],
        laminas: [
          for (final k in e.repasa)
            if (lamina(k) case final l?) l
        ],
      ),
  ];
}

/// Los pasos de 0-2 (ACOPROS): las cinco palabras de la semana con su gesto,
/// la canción y la rima tradicional. Sin frase de gramática.
List<PasoLeccion> pasosDoProxecto(
  Proxecto02 p,
  int semana,
  AppLanguage lang, {
  int? cupo,
}) {
  final isGl = lang == AppLanguage.gl;
  return [
    for (final w in p.daSemanaConCupo(semana, cupo))
      PasoLeccion(
        titulo: isGl ? 'Escoita e fai o xesto' : 'Escucha y haz el gesto',
        texto: w.xesto.resolve(lang),
        peza: PezaDaLeccion(
          tipo: 'palabra',
          en: w.en,
          significado: w.significado,
          lamina: w.lamina,
        ),
      ),
    PasoLeccion(
      titulo: isGl ? 'A canción do proxecto' : 'La canción del proyecto',
      texto: '«${p.cancion.resolve(lang)}»',
      dito: p.cancion,
      laminas: [
        if (p.cancionLamina case final c?)
          (clave: c, significado: p.cancion.resolve(lang)),
      ],
    ),
    PasoLeccion(
      titulo: isGl ? 'Rima tradicional' : 'Rima tradicional',
      texto: '',
      peza: PezaDaLeccion(
        tipo: 'frase',
        en: p.rimaEn,
        significado: p.rima,
        lamina: p.rimaLamina,
      ),
    ),
  ];
}

/// `app/lesson`: la X, la barra de progreso, un paso por pantalla y el botón
/// «Continuar» abajo. Al final, `quiz.tsx`: «¡Muy bien! Lección completada»
/// con las tarjetas de XP y de racha, y Lúa.
class LeccionDuolingoScreen extends StatefulWidget {
  final List<PasoLeccion> pasos;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final CriancasStore? store;
  final Crianza? crianza;
  final String semana;
  final List<String> palabrasDaSemana;
  final DateTime? agora;
  final SessionCountdownController? timerController;

  /// O-20261224-1: el STEAM de la semana, para la felicitación del final.
  final String? steam;

  /// O-20261227-1: abre lo que necesita la persona adulta; con él, la lección
  /// lleva su botón arriba. «Aprender xogando» no cuenta como la lección del
  /// día: el camino de los días y la racha quedan como estaban.
  final VoidCallback? onAdulto;

  const LeccionDuolingoScreen({
    super.key,
    required this.pasos,
    required this.language,
    required this.semana,
    required this.palabrasDaSemana,
    this.audioService,
    this.store,
    this.crianza,
    this.agora,
    this.timerController,
    this.steam,
    this.onAdulto,
  });

  @override
  State<LeccionDuolingoScreen> createState() => _LeccionDuolingoScreenState();
}

class _LeccionDuolingoScreenState extends State<LeccionDuolingoScreen> {
  int _i = 0;
  RecompensaLua? _r;
  bool _fin = false;

  /// O-20261224-1: solo en memoria; se olvidan al cerrar la lección.
  final List<OpcionToca> _acertos = [];
  late final SessionCountdownController _timer;
  late final bool _ownsTimer;

  @override
  void initState() {
    super.initState();
    _ownsTimer = widget.timerController == null;
    _timer = widget.timerController ??
        SessionCountdownController(
          initialDuration:
              Duration(minutes: widget.pasos.firstOrNull?.minutos ?? 5),
          extensionDuration: const Duration(minutes: 2),
          autoStart: true,
        );
  }

  @override
  void dispose() {
    if (_ownsTimer) {
      _timer.dispose();
    }
    super.dispose();
  }

  Future<void> _concluirLeccion() async {
    if (_fin) return;
    _timer.pause();
    final c = CatalogoLua.lido ?? await CatalogoLua.cargar();
    RecompensaLua? r;
    if (widget.store case final s?) {
      if (widget.crianza case final n?) {
        r = await s.xogarHoxe(
          n.id,
          c,
          agora: widget.agora ?? DateTime.now(),
          semana: widget.semana,
          palabrasDaSemana: widget.palabrasDaSemana,
        );
      }
    }
    if (mounted) {
      setState(() {
        _r = r;
        _fin = true;
      });
    }
  }

  Future<void> _continuar() async {
    if (_i < widget.pasos.length - 1) {
      setState(() => _i++);
      return;
    }
    await _concluirLeccion();
  }

  List<PezaDaLeccion> _pezasDeHoxe() {
    // O-20261228-1: la guía de cada día dice por qué palabras se pregunta.
    if (widget.pasos.firstOrNull?.rexistro case final r?) return r;
    final vistos = <String>{};
    final out = <PezaDaLeccion>[];
    for (final p in widget.pasos) {
      final z = p.peza;
      if (z == null) continue;
      if (vistos.add(CriancasStore.claveRepaso(z.en))) {
        out.add(z);
        if (out.length >= 4) break;
      }
    }
    return out;
  }

  void _rematarLeccion() {
    final store = widget.store;
    final crianza = widget.crianza;
    final pezas = _pezasDeHoxe();
    if (store != null && crianza != null && pezas.isNotEmpty) {
      Navigator.of(context).pushReplacement(
        RutaLua(
          de: context,
          builder: (_) => MarcarEnDezSegundosScreen(
            store: store,
            crianza: crianza,
            semana: widget.semana,
            palabras: pezas,
            language: widget.language,
            audioService: widget.audioService,
            agora: widget.agora,
          ),
        ),
      );
      return;
    }
    Navigator.of(context).maybePop();
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final isGl = lang == AppLanguage.gl;
    final total = widget.pasos.isEmpty ? 1 : widget.pasos.length;
    final onEscoitar = (widget.store != null && widget.crianza != null)
        ? (String en) => widget.store!.rexistrarEscoita(widget.crianza!.id, en)
        : null;
    final paso = !_fin && widget.pasos.isNotEmpty ? widget.pasos[_i] : null;
    final ultimo = _i >= widget.pasos.length - 1;
    // O-20261228-1: en la pausa se puede terminar o seguir jugando.
    final conRematar = paso?.rematar != null && !ultimo;
    final textoBoton = paso?.rematar != null && ultimo
        ? paso!.rematar!
        : paso?.boton ?? 'Continuar';
    // O-20261222-3: cada paso, su campo de color, y lo que se enseña, en una
    // tarjeta blanca y redonda, como en la web.
    final campo = _fin
        ? AppTheme.campoMenta
        : AppTheme.campos[_i % AppTheme.campos.length];
    return AnimatedContainer(
      duration: movimientoQuieto(context)
          ? Duration.zero
          : const Duration(milliseconds: 450),
      color: campo,
      child: Scaffold(
        backgroundColor: Colors.transparent,
        body: SafeArea(
          child: Column(
            children: [
              // header.tsx: la X, la barra y la racha.
              Padding(
                padding: const EdgeInsets.fromLTRB(8, 12, 20, 8),
                child: Row(
                  children: [
                    IconButton(
                      key: const Key('leccion_pechar'),
                      tooltip: isGl ? 'Saír' : 'Salir',
                      icon: const Icon(
                        Icons.close_rounded,
                        color: AppTheme.tinta,
                        size: 28,
                      ),
                      onPressed: () => Navigator.of(context).maybePop(),
                    ),
                    Expanded(
                      child: ClipRRect(
                        borderRadius: BorderRadius.circular(8),
                        // O-20261119-7: la barra corre hasta su sitio.
                        child: TweenAnimationBuilder<double>(
                          tween: Tween(end: _fin ? 1 : (_i + 1) / total),
                          duration: movimientoQuieto(context)
                              ? Duration.zero
                              : const Duration(milliseconds: 450),
                          curve: Curves.easeOutCubic,
                          builder: (context, v, _) => LinearProgressIndicator(
                            key: const Key('leccion_progreso'),
                            value: v,
                            minHeight: 16,
                            backgroundColor: const Color(0x99FFFFFF),
                            color: AppTheme.tinta,
                          ),
                        ),
                      ),
                    ),
                    if (widget.onAdulto case final f?)
                      IconButton(
                        key: const Key('leccion_adulto'),
                        tooltip: isGl
                            ? 'Para a persoa adulta'
                            : 'Para la persona adulta',
                        icon: const Icon(
                          Icons.menu_book_rounded,
                          color: AppTheme.tinta,
                          size: 28,
                        ),
                        onPressed: f,
                      ),
                  ],
                ),
              ),
              if (!_fin)
                Padding(
                  padding: const EdgeInsets.fromLTRB(16, 0, 16, 6),
                  child: SessionCountdownTimer(
                    language: lang,
                    audioService: widget.audioService,
                    controller: _timer,
                    compact: true,
                    finishLabel:
                        isGl ? 'Celebrar e pechar' : 'Celebrar y cerrar',
                    onFinishAndRate: _concluirLeccion,
                  ),
                ),
              Expanded(
                child: _Transicion(
                  clave: _fin ? -1 : _i,
                  child: _fin
                      ? _Fin(
                          r: _r,
                          lang: lang,
                          nome: widget.crianza?.nome,
                          conPremios: widget.onAdulto == null,
                          acertos: widget.pasos.any((p) =>
                                  p.toca != null ||
                                  p.xogo != null ||
                                  (p.escoita?.sinalase ?? false))
                              ? _acertos
                              : null,
                          steam: widget.steam,
                        )
                      : _Folla(
                          child: _PasoVista(
                            paso: widget.pasos.isEmpty
                                ? const PasoLeccion(titulo: '', texto: '')
                                : widget.pasos[_i],
                            lang: lang,
                            audioService: widget.audioService,
                            onEscoitar: onEscoitar,
                            onAcerto: _acertos.add,
                            id: '${widget.semana}/$_i',
                            onAdulto: widget.onAdulto,
                          ),
                        ),
                ),
              ),
              // footer.tsx: la franja de abajo con el botón.
              if (conRematar)
                Padding(
                  padding: const EdgeInsets.fromLTRB(20, 10, 20, 0),
                  child: _BotonDuo(
                    key: const Key('leccion_rematar'),
                    texto: paso!.rematar!,
                    fondo: Colors.white,
                    borde: AppTheme.tinta,
                    cor: AppTheme.tinta,
                    ancho: true,
                    onTap: _concluirLeccion,
                  ),
                ),
              Padding(
                padding: const EdgeInsets.fromLTRB(20, 14, 20, 18),
                child: _BotonDuo(
                  key: const Key('leccion_continuar'),
                  texto: textoBoton,
                  fondo: AppTheme.tinta,
                  borde: AppTheme.tinta,
                  cor: Colors.white,
                  ancho: true,
                  onTap: _fin ? _rematarLeccion : _continuar,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// La hoja blanca y redonda donde va cada paso, sobre su campo de color.
class _Folla extends StatelessWidget {
  final Widget child;
  const _Folla({required this.child});

  @override
  Widget build(BuildContext context) => Padding(
        padding: const EdgeInsets.fromLTRB(16, 4, 16, 0),
        child: DecoratedBox(
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(28),
            boxShadow: AppTheme.shadowCard,
          ),
          child: Material(
            color: Colors.white,
            borderRadius: BorderRadius.circular(28),
            clipBehavior: Clip.antiAlias,
            child: child,
          ),
        ),
      );
}

/// O-20261119-7: cada paso entra por la derecha y el anterior se va por la
/// izquierda, como al pasar página. Con movimiento reducido, el paso cambia
/// sin más.
class _Transicion extends StatelessWidget {
  final int clave;
  final Widget child;
  const _Transicion({required this.clave, required this.child});

  @override
  Widget build(BuildContext context) {
    if (movimientoQuieto(context)) return child;
    return AnimatedSwitcher(
      duration: const Duration(milliseconds: 320),
      switchInCurve: Curves.easeOutCubic,
      switchOutCurve: Curves.easeInCubic,
      transitionBuilder: (child, a) {
        final entra = child.key == ValueKey(clave);
        final desde = Offset(entra ? 0.35 : -0.35, 0);
        return FadeTransition(
          opacity: a,
          child: SlideTransition(
            position: Tween(begin: desde, end: Offset.zero).animate(a),
            child: child,
          ),
        );
      },
      child: KeyedSubtree(key: ValueKey(clave), child: child),
    );
  }
}

class _PasoVista extends StatelessWidget {
  final PasoLeccion paso;
  final AppLanguage lang;
  final OfflineAudioService? audioService;
  final ValueChanged<String>? onEscoitar;
  final ValueChanged<OpcionToca> onAcerto;
  final String id;
  final VoidCallback? onAdulto;
  const _PasoVista({
    required this.paso,
    required this.id,
    this.onAdulto,
    required this.lang,
    required this.audioService,
    required this.onAcerto,
    this.onEscoitar,
  });

  @override
  Widget build(BuildContext context) => paso.xogo == null
      ? _lista(context)
      // O-20261227-1: el juego llena la hoja: el título arriba, el juego en
      // el medio, tan grande como quepa, y Lúa con su frase abajo.
      : LayoutBuilder(
          builder: (context, c) => SingleChildScrollView(
            key: const Key('leccion_paso'),
            padding: const EdgeInsets.fromLTRB(20, 20, 20, 16),
            child: ConstrainedBox(
              constraints: BoxConstraints(minHeight: c.maxHeight - 36),
              child: VistaXogo(
                key: ValueKey('vista_xogo_$id'),
                titulo: _titulo(),
                altoFolla: c.maxHeight - 36,
                xogo: paso.xogo!,
                id: id,
                lang: lang,
                audioService: audioService,
                onAcerto: onAcerto,
                onAdulto: onAdulto,
              ),
            ),
          ),
        );

  Widget _titulo() => Text(
        paso.titulo,
        style: const TextStyle(
          fontSize: 27,
          fontFamily: AppTheme.fontTitulos,
          fontWeight: FontWeight.w600,
          height: 1.12,
          color: AppTheme.tinta,
        ),
      );

  Widget _lista(BuildContext context) => paso.eDaGuia
      ? VistaDaGuia(
          titulo: _titulo(),
          paso: paso,
          lang: lang,
          audioService: audioService,
          onEscoitar: onEscoitar,
        )
      : _folla(context);

  Widget _folla(BuildContext context) => ListView(
        key: const Key('leccion_paso'),
        padding: const EdgeInsets.fromLTRB(24, 20, 24, 20),
        children: [
          _titulo(),
          const SizedBox(height: 24),
          if (paso.toca case final t?) ...[
            Entrada(
              key: const Key('leccion_paso_laminas'),
              orden: 2,
              child: TocaECelebra(
                preguntaId: t.preguntaId,
                opciones: t.opcions,
                respuesta: t.respuesta,
                language: lang,
                audioService: audioService,
                onAcerto: onAcerto,
                prefixoClave: 'leccion_toca',
                senMarco: paso.dialogo == null ? null : 240,
                onRepetir: audioService == null || paso.peza == null
                    ? null
                    : () => repetirEnIngles(audioService, paso.peza!.en,
                        onEscoitar: onEscoitar),
              ),
            ),
            const SizedBox(height: 16),
          ] else if (paso.laminas.isNotEmpty) ...[
            Entrada(
              orden: 2,
              // O-20261222-3: de dos en dos y a todo el ancho de la hoja: las
              // láminas son lo que mira el niño. Con más de seis, de tres.
              child: LayoutBuilder(
                builder: (context, caja) {
                  final n = paso.laminas.length;
                  // Con la pregunta debajo, tres láminas van en una fila: la
                  // indicación tiene que caber en la pantalla.
                  final cols = n > 6 || (n == 3 && paso.peza != null) ? 3 : 2;
                  return Wrap(
                    key: const Key('leccion_paso_laminas'),
                    alignment: WrapAlignment.center,
                    crossAxisAlignment: WrapCrossAlignment.center,
                    spacing: 10,
                    runSpacing: 10,
                    children: [
                      for (final l in paso.laminas)
                        LaminaPalabra(
                          clave: l.clave,
                          significado: l.significado,
                          lang: lang,
                          ancho: n == 1
                              ? 240
                              : ((caja.maxWidth - 10 * (cols - 1)) / cols)
                                  .floorToDouble(),
                        ),
                    ],
                  );
                },
              ),
            ),
            const SizedBox(height: 16),
          ],
          if (paso.voces.isNotEmpty) ...[
            Wrap(
              key: const Key('leccion_paso_voces'),
              alignment: WrapAlignment.center,
              spacing: 10,
              runSpacing: 10,
              children: [
                for (final w in paso.voces)
                  BotonEscuchar(
                    audioService: audioService,
                    texto: w.en,
                    language: AppLanguage.en,
                    interfaz: lang,
                    style: estiloIngles(w.en, paraNeno: true),
                    comoChip: true,
                    colorChip: DuoCores.verde,
                    descripcion: w.en,
                    significado: w.significado,
                    onEscoitar:
                        onEscoitar == null ? null : () => onEscoitar!(w.en),
                  ),
              ],
            ),
            const SizedBox(height: 16),
          ],
          if (paso.peza case final p?) ...[
            if (p.lamina case final c?) ...[
              Entrada(
                orden: 2,
                child: Center(
                  child: LaminaPalabra(
                    clave: c,
                    significado: p.significado?.resolve(lang) ?? p.en,
                    lang: lang,
                  ),
                ),
              ),
              const SizedBox(height: 16),
            ],
            Center(
              child: BotonEscuchar(
                audioService: audioService,
                texto: p.en,
                language: AppLanguage.en,
                interfaz: lang,
                style: estiloIngles(p.en, paraNeno: true),
                comoChip: true,
                colorChip: DuoCores.verde,
                descripcion: p.en,
                significado: p.significado,
                onEscoitar: onEscoitar == null ? null : () => onEscoitar!(p.en),
              ),
            ),
            if (p.en.isNotEmpty) ...[
              const SizedBox(height: 8),
              Center(
                child: Text(
                  '[${p.phoneticFor(lang)}]',
                  style: const TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.w800,
                    color: DuoCores.textoVerde,
                    letterSpacing: 0.3,
                  ),
                ),
              ),
              if (((p.significado ?? Significados.de(p.en))?.resolve(lang) ??
                      '')
                  .isNotEmpty) ...[
                const SizedBox(height: 6),
                Center(
                  child: Text(
                    (p.significado ?? Significados.de(p.en))!.resolve(lang),
                    key: const Key('leccion_paso_significado'),
                    textAlign: TextAlign.center,
                    style: const TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.w700,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                ),
              ],
              if (audioService case final svc?) ...[
                const SizedBox(height: 8),
                Center(
                  child: SlowSpeedWordButton(
                    audioService: svc,
                    wordItem: p.toWordItem(),
                    language: lang,
                    onPressedExtra:
                        onEscoitar == null ? null : () => onEscoitar!(p.en),
                  ),
                ),
              ],
              const SizedBox(height: 12),
              Center(
                child: BocaPasoSincronizada(
                  wordItem: p.toWordItem(),
                  audioService: audioService,
                  language: lang,
                ),
              ),
            ] else if (((p.significado ?? Significados.de(p.en))
                        ?.resolve(lang) ??
                    '')
                .isNotEmpty) ...[
              const SizedBox(height: 8),
              Center(
                child: Text(
                  (p.significado ?? Significados.de(p.en))!.resolve(lang),
                  key: const Key('leccion_paso_significado'),
                  textAlign: TextAlign.center,
                  style: const TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.w700,
                    color: AppTheme.textSecondary,
                  ),
                ),
              ),
            ],
            const SizedBox(height: 20),
          ],
          if (paso.conexion case final c?) ...[
            ConexionVista(
              conexion: c,
              lang: lang,
              audioService: audioService,
            ),
            const SizedBox(height: 16),
          ],
          if (paso.escena case final e?) ...[
            Entrada(
              orden: 2,
              child: ImaxeEscena(escena: e, lang: lang, ancho: 260),
            ),
            const SizedBox(height: 8),
            Text(
              e.resolve(lang),
              key: const Key('leccion_paso_escena'),
              textAlign: TextAlign.center,
              style: const TextStyle(
                fontSize: 16,
                fontWeight: FontWeight.w700,
                color: AppTheme.textSecondary,
              ),
            ),
            const SizedBox(height: 16),
          ],
          if (paso.escoita case final e?)
            VistaPasoEscoita(
              paso: e,
              lang: lang,
              audioService: audioService,
              onAcerto: onAcerto,
            ),
          if (paso.dialogo case final d?)
            _VistaDialogo(
              key: ValueKey('dialogo_${d.en}'),
              paso: d,
              lang: lang,
              audioService: audioService,
              peche: paso.dialogoPeche,
            ),
          if (paso.dito case final d?) ...[
            Center(
              child: BotonEscuchar(
                key: const Key('leccion_paso_dito'),
                audioService: audioService,
                texto: d.resolve(lang),
                language: lang,
                comoChip: true,
                colorChip: DuoCores.verde,
              ),
            ),
          ] else if (paso.texto.isNotEmpty)
            Text(
              paso.texto,
              style: const TextStyle(
                fontSize: 18,
                height: 1.4,
                color: AppTheme.textPrimary,
              ),
            ),
        ],
      );
}

/// O-20261222-1: la conexión de la palabra con otra de la misma escena, con la
/// lámina y la voz de la otra.
class ConexionVista extends StatelessWidget {
  final ({String texto, PalabraEscena con}) conexion;
  final AppLanguage lang;
  final OfflineAudioService? audioService;
  const ConexionVista({
    super.key,
    required this.conexion,
    required this.lang,
    required this.audioService,
  });

  @override
  Widget build(BuildContext context) {
    final con = conexion.con;
    return Row(
      key: const Key('leccion_paso_conexion'),
      children: [
        if (con.lamina case final c?) ...[
          LaminaPalabra(
            clave: c,
            significado: con.significado.resolve(lang),
            lang: lang,
            ancho: 88,
          ),
          const SizedBox(width: 12),
        ],
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                conexion.texto,
                style: const TextStyle(
                  fontSize: 17,
                  height: 1.3,
                  fontWeight: FontWeight.w700,
                  color: AppTheme.textPrimary,
                ),
              ),
              const SizedBox(height: 6),
              BotonEscuchar(
                key: const Key('leccion_conexion_voz'),
                audioService: audioService,
                texto: con.en,
                language: AppLanguage.en,
                interfaz: lang,
                style: estiloIngles(con.en, paraNeno: true),
                comoChip: true,
                colorChip: DuoCores.verde,
                descripcion: con.en,
                significado: con.significado,
              ),
            ],
          ),
        ),
      ],
    );
  }
}

class BocaPasoSincronizada extends StatelessWidget {
  final WordItem wordItem;
  final OfflineAudioService? audioService;
  final AppLanguage language;

  const BocaPasoSincronizada({
    super.key,
    required this.wordItem,
    required this.audioService,
    required this.language,
  });

  @override
  Widget build(BuildContext context) {
    final svc = audioService;
    if (svc == null) {
      return MouthVisemeWidget(
        sequence: wordItem.visemeSequence,
        isPlaying: false,
        language: language,
        size: 100,
      );
    }
    return StreamBuilder<bool>(
      stream: svc.isPlayingStream,
      initialData: svc.isPlaying,
      builder: (context, snap) {
        final currentPath = svc.currentAssetPath;
        final playing = (snap.data ?? false) &&
            currentPath != null &&
            wordItem.audioAssetCandidates.contains(currentPath);
        return MouthVisemeWidget(
          sequence: wordItem.visemeSequence,
          isPlaying: playing,
          playbackSpeed: svc.currentSpeed,
          language: language,
          size: 100,
        );
      },
    );
  }
}

class _Fin extends StatelessWidget {
  final RecompensaLua? r;
  final AppLanguage lang;
  final String? nome;

  /// O-20261224-1: `null` si la lección no tenía preguntas de tocar.
  final List<OpcionToca>? acertos;
  final String? steam;

  /// Sin ellos, el final solo felicita.
  final bool conPremios;
  const _Fin({
    required this.r,
    required this.lang,
    required this.nome,
    this.acertos,
    this.steam,
    this.conPremios = true,
  });

  @override
  Widget build(BuildContext context) {
    final isGl = lang == AppLanguage.gl;
    final c = CatalogoLua.lido;
    final lista = ListView(
      key: const Key('leccion_fin'),
      padding: const EdgeInsets.fromLTRB(24, 24, 24, 24),
      children: [
        // O-20261119-7: Lúa salta de alegría al llegar, y otra vez si se la
        // toca.
        if (r?.xaXogouHoxe != true)
          Estrelas(
            estrela: (t) => PixelAward(
              glyph: AwardGlyph.star,
              tier: AwardTier.gold,
              size: t,
            ),
          ),
        const SizedBox(height: 6),
        if (acertos case final a?) ...[
          Text(
            r?.xaXogouHoxe == true
                ? (isGl
                    ? 'Xa xogastes hoxe. Mañá máis!'
                    : 'Ya jugasteis hoy. ¡Mañana más!')
                : !conPremios
                    ? (isGl ? 'Xogo completado.' : 'Juego completado.')
                    : (isGl ? 'Lección completada.' : 'Lección completada.'),
            key: const Key('leccion_fin_estado'),
            textAlign: TextAlign.center,
            style: const TextStyle(
              fontSize: 16,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 10),
          FelicitacionAcertos(
            acertos: a,
            language: lang,
            steam: steam,
            nome: nome,
            confeti: false,
            deXogo: !conPremios,
          ),
        ] else
          CelebracionXuntos(
            confeti: false,
            language: lang,
            titular: r?.xaXogouHoxe == true
                ? (isGl
                    ? 'Xa xogastes hoxe.\nMañá máis!'
                    : 'Ya jugasteis hoy.\n¡Mañana más!')
                : (isGl
                    ? 'Moi ben${nome == null ? '' : ', $nome'}!\nLección completada.'
                    : '¡Muy bien${nome == null ? '' : ', $nome'}!\nLección completada.'),
          ),
        const SizedBox(height: 20),
        if (conPremios)
          Entrada(
            orden: 2,
            child: Row(
              children: [
                Expanded(
                  child: _Resultado(
                    key: const Key('leccion_fin_xp'),
                    titulo: 'Total XP',
                    valor: r?.xpGanado ?? 0,
                    cor: DuoCores.laranxa,
                    texto: DuoCores.laranxaTexto,
                    icono: AwardGlyph.star,
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  // Donde duolingo-clone pone los corazones, la racha.
                  child: _Resultado(
                    key: const Key('leccion_fin_racha'),
                    titulo: isGl ? 'Racha' : 'Racha',
                    valor: r?.racha ?? 0,
                    cor: DuoCores.rosa,
                    texto: DuoCores.rosaTexto,
                    icono: AwardGlyph.flame,
                  ),
                ),
              ],
            ),
          ),
        if (r != null && c != null) ...[
          const SizedBox(height: 12),
          Text(
            'Nivel ${r!.nivel} · ${c.nomeNivel(r!.nivel).resolve(lang)}',
            key: const Key('leccion_fin_nivel'),
            textAlign: TextAlign.center,
            style: const TextStyle(
              fontSize: 16,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          for (final i in r!.insigniasNovas) ...[
            const SizedBox(height: 14),
            Entrada(
              orden: 4,
              desde: 30,
              child: Center(
                child: Latido(
                  escala: 1.1,
                  child: PixelAward(glyph: i.glyph, tier: i.tier, size: 48),
                ),
              ),
            ),
            Text(
              i.nome.resolve(lang),
              textAlign: TextAlign.center,
              style: const TextStyle(fontWeight: FontWeight.w800),
            ),
          ],
          for (final o in r!.obxectosNovos) ...[
            const SizedBox(height: 14),
            Center(child: ObxectoLuaIcona(id: o.id, alto: 26)),
            Text(
              '${isGl ? 'Novo para Lúa' : 'Nuevo para Lúa'}: ${o.nome.resolve(lang)}',
              textAlign: TextAlign.center,
              style: const TextStyle(fontWeight: FontWeight.w800),
            ),
          ],
        ],
      ],
    );
    // Confeti propio por encima, solo si la lección se acaba de completar.
    if (r?.xaXogouHoxe == true) return lista;
    return Stack(
      children: [
        lista,
        const Positioned.fill(child: Confeti(cores: coresCelebracion)),
      ],
    );
  }
}

/// `result-card.tsx`: la cabecera de color y el valor dentro.
class _Resultado extends StatelessWidget {
  final String titulo;
  final int valor;
  final Color cor;
  final Color texto;
  final AwardGlyph icono;
  const _Resultado({
    super.key,
    required this.titulo,
    required this.valor,
    required this.cor,
    required this.texto,
    required this.icono,
  });

  @override
  Widget build(BuildContext context) => Container(
        decoration: BoxDecoration(
          color: cor,
          borderRadius: BorderRadius.circular(16),
          border: Border.all(color: cor, width: 2),
        ),
        child: Column(
          children: [
            Padding(
              padding: const EdgeInsets.all(6),
              child: Text(
                titulo.toUpperCase(),
                style: const TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w900,
                  color: AppTheme.tinta,
                ),
              ),
            ),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(18),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(14),
              ),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  PixelAward(glyph: icono, tier: AwardTier.gold, size: 26),
                  const SizedBox(width: 8),
                  ContadorAnimado(
                    valor: valor,
                    style: TextStyle(
                      fontSize: 20,
                      fontWeight: FontWeight.w900,
                      color: texto,
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
      );
}

/// Abre la lección de [dia] a pantalla completa.
void abrirLeccionDuolingo(
  BuildContext context, {
  required Leccion leccion,
  required int dia,
  required AppLanguage language,
  required String semana,
  String cursoId = '',
  int mesCalendario = 0,
  int semanaN = 1,
  OfflineAudioService? audioService,
  CriancasStore? store,
  Crianza? crianza,
  DateTime? agora,
  int? cupo,
  // O-20261201-6: las palabras que vuelven, si hoy toca solo repaso.
  List<PezaDaLeccion>? vuelven,
  // O-20261217-1: con escena, EMPEZAR enseña la escena de la semana. Solo un
  // día de solo repaso (más de 6 vencidas) enseña las palabras que vuelven.
  EscenaSemana? escena,
  // O-20261228-1: en casa, los pasos de la guía del día ya hechos.
  List<PasoLeccion>? pasos,
}) {
  final deEscena = vuelven == null ? escena : null;
  final proxecto = vuelven == null && deEscena == null && cursoId == 'curso_0_2'
      ? Proxectos02.lidos?.doMes(mesCalendario)
      : null;
  Navigator.of(context).push(
    RutaLua(
      de: context,
      builder: (_) => LeccionDuolingoScreen(
        pasos: pasos ??
            (deEscena != null
                ? pasosDaEscena(
                    deEscena,
                    language,
                    leccion: leccion,
                    cupo: cupo,
                    dia: dia,
                  )
                : proxecto != null
                    ? pasosDoProxecto(proxecto, semanaN, language, cupo: cupo)
                    : pasosDoDia(leccion, dia, language,
                        cupo: cupo, vuelven: vuelven, steam: escena?.steam)),
        language: language,
        audioService: audioService,
        store: store,
        crianza: crianza,
        semana: semana,
        palabrasDaSemana: deEscena != null
            ? [
                for (final k in palabrasDaEscena(deEscena, cupo: cupo))
                  if (deEscena.palabras[k] case final w?) w.en,
              ]
            : proxecto != null
                ? [
                    for (final w in proxecto.daSemanaConCupo(semanaN, cupo))
                      w.en
                  ]
                : [
                    for (final p in vuelven ?? leccion.novasConCupo(cupo))
                      if (p.en.isNotEmpty) p.en,
                  ],
        agora: agora,
        steam: escena?.steam?.resolve(language),
      ),
    ),
  );
}

/// O-20261217-3: Lúa pregunta, el niño contesta y Lúa amplía su respuesta
/// (lectura dialógica: preguntar, esperar, ampliar y repetir). La respuesta
/// no se enseña hasta que la persona adulta la pide: primero se espera.
class _VistaDialogo extends StatefulWidget {
  final PasoDialogo paso;
  final AppLanguage lang;
  final OfflineAudioService? audioService;
  final String? peche;
  const _VistaDialogo({
    super.key,
    required this.paso,
    required this.lang,
    required this.audioService,
    this.peche,
  });

  @override
  State<_VistaDialogo> createState() => _VistaDialogoState();
}

class _VistaDialogoState extends State<_VistaDialogo> {
  bool _amplia = false;

  @override
  Widget build(BuildContext context) {
    final d = widget.paso;
    final lang = widget.lang;
    final isGl = lang == AppLanguage.gl;
    Widget frase(String en, LocalizedString sig, Key clave) => Column(
          key: clave,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            BotonEscuchar(
              audioService: widget.audioService,
              texto: en,
              language: AppLanguage.en,
              interfaz: lang,
              style: estiloIngles(en, paraNeno: true),
              comoChip: true,
              colorChip: DuoCores.verde,
              descripcion: en,
              significado: sig,
            ),
            const SizedBox(height: 4),
            Text(
              sig.resolve(lang),
              style: const TextStyle(
                fontSize: 16,
                height: 1.3,
                color: AppTheme.textPrimary,
              ),
            ),
          ],
        );
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const SaltoLua(alEntrar: true, child: LuaValeria(ancho: 64)),
            const SizedBox(width: 10),
            Expanded(
              child: Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(16),
                  border: Border.all(color: DuoCores.verde, width: 2),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      isGl ? 'Lúa pregunta' : 'Lúa pregunta',
                      style: const TextStyle(
                        fontSize: 13,
                        fontWeight: FontWeight.w800,
                        color: DuoCores.textoVerde,
                      ),
                    ),
                    const SizedBox(height: 6),
                    frase(d.en, d.significado, const Key('dialogo_pregunta')),
                  ],
                ),
              ),
            ),
          ],
        ),
        const SizedBox(height: 16),
        if (!_amplia) ...[
          Text(
            isGl
                ? 'Agarda a súa resposta: conta ata cinco en silencio. Calquera resposta vale.'
                : 'Espera su respuesta: cuenta hasta cinco en silencio. Cualquier respuesta vale.',
            style: const TextStyle(
              fontSize: 15,
              height: 1.35,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 10),
          OutlinedButton.icon(
            key: const Key('dialogo_ver_respuesta'),
            onPressed: () => setState(() => _amplia = true),
            icon: const Icon(Icons.record_voice_over_rounded),
            label: Text(
                isGl ? 'Lúa amplía a resposta' : 'Lúa amplía la respuesta'),
          ),
        ] else ...[
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: const Color(0xFFEFF8F1),
              borderRadius: BorderRadius.circular(16),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  isGl ? 'Lúa amplía' : 'Lúa amplía',
                  style: const TextStyle(
                    fontSize: 13,
                    fontWeight: FontWeight.w800,
                    color: DuoCores.textoVerde,
                  ),
                ),
                const SizedBox(height: 6),
                frase(d.respuesta, d.respuestaSignificado,
                    const Key('dialogo_respuesta')),
                const SizedBox(height: 6),
                Text(
                  widget.peche ??
                      (isGl
                          ? 'Dio con el a frase enteira e que a repita contigo.'
                          : 'Dila con él la frase entera y que la repita contigo.'),
                  style: const TextStyle(
                    fontSize: 14,
                    color: AppTheme.textSecondary,
                  ),
                ),
              ],
            ),
          ),
        ],
      ],
    );
  }
}
