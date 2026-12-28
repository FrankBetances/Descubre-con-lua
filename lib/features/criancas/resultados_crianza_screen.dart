import 'package:flutter/material.dart';

import '../../core/brand/imaxe_escena.dart';
import '../../core/curriculum/escenas.dart';
import '../../core/curriculum/tpr_importance_repetition_engine.dart';
import '../../core/localization/app_language.dart';
import '../../core/storage/calendario_store.dart';
import '../../core/theme/app_theme.dart';
import '../../core/widgets/cabecera.dart';
import '../../data/models/leccion_model.dart';
import '../../data/models/tpr_curriculum_scheduler.dart';
import '../docentes/widgets/hoxe_na_aula.dart';
import '../premios/medallas_widget.dart';
import '../premios/premios_model.dart';
import '../premios/premios_repository.dart';
import 'criancas_store.dart';
import 'marcar_palabras_screen.dart';
import 'textos_rexistro.dart';
import 'tarxeta_lua.dart';
import '../leccions/widgets/proxecto_0_2.dart';

/// Los resultados de un niño de la casa (O-20261109-1).
///
/// Solo enseña lo que existe: lo que hizo la persona adulta (los días de
/// juego que marcó en el calendario, su racha y sus medallas) y lo que ella
/// misma observó del niño, palabra a palabra. La app no mide al niño ni guarda
/// sus aciertos ni sus intentos; por eso aquí no hay ni una cifra que no venga
/// de una marca de la persona adulta. Sin marcas, la pantalla lo dice y no
/// dibuja ninguna evolución.
class ResultadosCrianzaScreen extends StatefulWidget {
  const ResultadosCrianzaScreen({
    super.key,
    required this.store,
    required this.language,
    required this.onLanguageChanged,
    this.calendario,
    this.premios,
    this.agora,
  });

  final CriancasStore store;
  final AppLanguage language;
  final ValueChanged<AppLanguage> onLanguageChanged;
  final CalendarioStore? calendario;
  final PremiosRepository? premios;
  final DateTime? agora;

  @override
  State<ResultadosCrianzaScreen> createState() =>
      _ResultadosCrianzaScreenState();
}

class _ResultadosCrianzaScreenState extends State<ResultadosCrianzaScreen> {
  late final Future<Leccions?> _leccions = Leccions.cargar().then<Leccions?>(
    (l) => l,
    onError: (_) => null,
  );
  // O-20261218-1 (tarea 3): todas las palabras de la semana, para que la
  // familia elija entre todas las que entran cuáles se repiten.
  late final Future<ProgramaTpr?> _programa =
      ProgramaTpr.cargar().then<ProgramaTpr?>(
    (p) => p,
    onError: (_) => null,
  );
  late AppLanguage _lang = widget.language;

  @override
  void initState() {
    super.initState();
    widget.store.addListener(_cambio);
    widget.calendario?.addListener(_cambio);
    widget.premios?.addListener(_cambio);
    if (widget.calendario case final c? when !c.isCargado) c.cargar();
    if (widget.premios case final p? when !p.cargado) p.cargar();
  }

  @override
  void dispose() {
    widget.store.removeListener(_cambio);
    widget.calendario?.removeListener(_cambio);
    widget.premios?.removeListener(_cambio);
    super.dispose();
  }

  void _cambio() {
    if (mounted) setState(() {});
  }

  @override
  Widget build(BuildContext context) {
    final lang = _lang;
    final isGl = lang == AppLanguage.gl;
    final c = widget.store.activa;
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: c == null
            ? (isGl ? 'Resultados' : 'Resultados')
            : (isGl ? 'Resultados de ${c.nome}' : 'Resultados de ${c.nome}'),
        language: lang,
        onLanguageChanged: (l) {
          setState(() => _lang = l);
          widget.onLanguageChanged(l);
        },
      ),
      body: SafeArea(
        child: c == null
            ? const SizedBox.shrink()
            : FutureBuilder<Leccions?>(
                future: _leccions,
                builder: (context, snap) => _corpo(context, c, snap.data, lang),
              ),
      ),
    );
  }

  Widget _corpo(
    BuildContext context,
    Crianza c,
    Leccions? l,
    AppLanguage lang,
  ) {
    final isGl = lang == AppLanguage.gl;
    final store = widget.store;
    final toca = DiaQueToca.para(agora: widget.agora);
    final semanaKey = CriancasStore.semana(
      c.curso,
      toca.dia.mesCalendario,
      toca.dia.semana,
    );
    final lec = l?.da(c.curso, toca.dia.mesCalendario, toca.dia.semana)?.$2;
    final ax = store.calcularAxustePara(
      c.id,
      mesCalendario: toca.dia.mesCalendario,
      semana: toca.dia.semana,
      agora: widget.agora,
    );
    // O-20261109-4: en 0-2, las palabras de la semana del proyecto (con cupo).
    final proxecto = c.curso == 'curso_0_2'
        ? Proxectos02.lidos?.doMes(toca.dia.mesCalendario)
        : null;
    final palabras = proxecto != null
        ? [
            for (final w in proxecto.daSemanaConCupo(
              toca.dia.semana,
              ax.cupoNovas,
            ))
              PezaDaLeccion(
                tipo: 'palabra',
                en: w.en,
                significado: w.significado,
              ),
          ]
        // O-20261217-2: de 2 a 6, las palabras de la escena de la semana.
        : switch (EscenasRepositorio.sync(c.curso)
            ?.da(toca.dia.mesCalendario, toca.dia.semana)) {
            final escena? => [
                for (final w in escena.focoConCupo(ax.cupoNovas))
                  PezaDaLeccion(
                    tipo: 'palabra',
                    en: w.en,
                    significado: w.significado,
                    lamina: w.lamina,
                  ),
              ],
            _ => [
                for (final p in lec?.novasConCupo(ax.cupoNovas) ??
                    const <PezaDaLeccion>[])
                  if (p.en.isNotEmpty) p,
              ],
          };
    final totais = store.totais(c.id);
    final evolucion = store.evolucion(c.id);
    final contadores = widget.calendario?.contadores;
    final racha = widget.calendario?.rachaActual ?? 0;
    final medallas =
        widget.premios?.catalogo?.medallasDe(Perfil.familia) ?? const [];

    final mensaxe = _mensaxe(
      isGl: isGl,
      nome: c.nome,
      entende: totais.entende,
      di: totais.di,
      diasCasa: contadores?.diasFogar ?? 0,
      racha: racha,
    );

    Widget tarxeta({required Key key, required List<Widget> children}) =>
        Container(
          key: key,
          margin: const EdgeInsets.only(bottom: 14),
          padding: const EdgeInsets.fromLTRB(16, 14, 16, 16),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(AppTheme.radiusCard),
            border: Border.all(color: AppTheme.border),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: children,
          ),
        );

    Text titulo(String t) => Text(
          t,
          style: const TextStyle(
            fontSize: 17,
            fontWeight: FontWeight.w800,
            color: AppTheme.textPrimary,
          ),
        );

    Text nota(String t) => Text(
          t,
          style: const TextStyle(
            fontSize: 14,
            height: 1.35,
            color: AppTheme.textSecondary,
          ),
        );

    return ListView(
      key: const Key('resultados_crianza'),
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 28),
      children: [
        // O-20261109-3: la tarjeta de Lúa de Valeria, con sus premios.
        TarxetaLua(
          store: store,
          crianza: c,
          language: lang,
          agora: widget.agora,
          semana: semanaKey,
          palabrasDaSemana: [for (final p in palabras) p.en],
        ),
        const SizedBox(height: 12),
        Text(
          mensaxe,
          key: const Key('resultados_mensaxe'),
          style: const TextStyle(
            fontSize: 15.5,
            height: 1.35,
            fontWeight: FontWeight.w600,
            color: AppTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 14),
        // Las cuentas grandes.
        Row(
          children: [
            _Cifra(
              key: const Key('resultados_entende'),
              numero: totais.entende,
              texto: isGl ? 'palabras que entende' : 'palabras que entiende',
              icono: Icons.hearing_rounded,
            ),
            const SizedBox(width: 10),
            _Cifra(
              key: const Key('resultados_di'),
              numero: totais.di,
              texto: isGl ? 'palabras que di' : 'palabras que dice',
              icono: Icons.record_voice_over_rounded,
            ),
          ],
        ),
        const SizedBox(height: 14),
        // La observación de esta semana.
        tarxeta(
          key: const Key('resultados_observar'),
          children: [
            titulo(
              isGl
                  ? 'Esta semana, que viches?'
                  : 'Esta semana, ¿qué has visto?',
            ),
            const SizedBox(height: 4),
            nota(
              isGl
                  ? 'Marca cada palabra nova cando a entenda (fai o xesto, mira, colle) ou cando a diga. É a túa observación, non un exame.'
                  : 'Marca cada palabra nueva cuando la entienda (hace el gesto, mira, coge) o cuando la diga. Es tu observación, no un examen.',
            ),
            const SizedBox(height: 10),
            if (palabras.isEmpty)
              nota(
                isGl
                    ? 'Esta semana non hai palabras novas: é de repaso.'
                    : 'Esta semana no hay palabras nuevas: es de repaso.',
              )
            else
              for (final p in palabras)
                _FilaObservacion(
                  key: ValueKey('observar_${p.en}'),
                  palabra: p.en,
                  significado: p.significado?.resolve(lang),
                  valor: store.observacion(c.id, semanaKey, p.en),
                  escoitas: store.escoitasDe(c.id, p.en),
                  lang: lang,
                  onCambiar: (o) => store.observar(c.id, semanaKey, p.en, o),
                ),
          ],
        ),
        // O-20261218-1 (tarea 3): entran todas las palabras de la semana y la
        // familia decide cuáles son las más importantes; esas se repiten.
        FutureBuilder<ProgramaTpr?>(
          future: _programa,
          builder: (context, snap) {
            final semana = snap.data
                ?.curso(c.curso)
                ?.semana(toca.dia.mesCalendario, toca.dia.semana);
            if (semana == null || semana.palabras.isEmpty) {
              return const SizedBox.shrink();
            }
            return _TodasDaSemana(
              key: const Key('resultados_todas_semana'),
              palabras: semana.palabras,
              store: store,
              crianzaId: c.id,
              lang: lang,
              curso: snap.data?.curso(c.curso),
            );
          },
        ),
        // La evolución: solo semanas con marcas.
        tarxeta(
          key: const Key('resultados_evolucion'),
          children: [
            titulo(isGl ? 'Semana a semana' : 'Semana a semana'),
            const SizedBox(height: 8),
            if (evolucion.isEmpty)
              nota(
                isGl
                    ? 'Aínda non marcaches ningunha palabra. Cando o fagas, aquí verás como medra semana a semana.'
                    : 'Todavía no has marcado ninguna palabra. Cuando lo hagas, aquí verás cómo crece semana a semana.',
              )
            else ...[
              _Lenda(lang: lang),
              const SizedBox(height: 8),
              for (final e in evolucion)
                _BarraSemana(
                  etiqueta: _etiquetaSemana(e.semana, lang),
                  entende: e.entende,
                  di: e.di,
                  maximo: evolucion
                      .map((x) => x.entende + x.di)
                      .fold<int>(1, (a, b) => a > b ? a : b),
                ),
            ],
          ],
        ),
        // Lo que hizo la persona adulta, con las medallas de premios.
        tarxeta(
          key: const Key('resultados_adulto'),
          children: [
            titulo(
              isGl ? 'O que fixestes xuntos' : 'Lo que habéis hecho juntos',
            ),
            const SizedBox(height: 6),
            nota(
              isGl
                  ? 'Días de xogo en casa marcados no calendario: ${contadores?.diasFogar ?? 0}. Días seguidos agora: $racha.'
                  : 'Días de juego en casa marcados en el calendario: ${contadores?.diasFogar ?? 0}. Días seguidos ahora: $racha.',
            ),
            if (contadores != null && medallas.isNotEmpty) ...[
              const SizedBox(height: 12),
              MedallasCalendario(
                medallas: medallas,
                contadores: contadores,
                lang: lang,
                titulo: isGl ? 'Medallas' : 'Medallas',
              ),
            ],
          ],
        ),
        nota(
          isGl
              ? 'Todo isto gárdase só neste móbil e non é unha avaliación: cada neno leva o seu ritmo.'
              : 'Todo esto se guarda solo en este móvil y no es una evaluación: cada niño lleva su ritmo.',
        ),
      ],
    );
  }

  static String _etiquetaSemana(String clave, AppLanguage lang) {
    final p = clave.split('/');
    if (p.length != 3) return clave;
    final mes = int.tryParse(p[1]) ?? 9;
    const gl = [
      'xan',
      'feb',
      'mar',
      'abr',
      'mai',
      'xuñ',
      'xul',
      'ago',
      'set',
      'out',
      'nov',
      'dec',
    ];
    const es = [
      'ene',
      'feb',
      'mar',
      'abr',
      'may',
      'jun',
      'jul',
      'ago',
      'sep',
      'oct',
      'nov',
      'dic',
    ];
    final nome = (lang == AppLanguage.gl ? gl : es)[(mes - 1).clamp(0, 11)];
    return '$nome · s${p[2]}';
  }

  /// El ánimo de Lúa, con los números que hay y ninguno más.
  static String _mensaxe({
    required bool isGl,
    required String nome,
    required int entende,
    required int di,
    required int diasCasa,
    required int racha,
  }) {
    if (entende == 0 && diasCasa == 0) {
      return isGl
          ? 'Empezamos! Xoga cun minuto ao día e marca aquí o que vexas.'
          : '¡Empezamos! Juega un minuto al día y marca aquí lo que veas.';
    }
    if (entende == 0) {
      return isGl
          ? 'Levades $diasCasa ${diasCasa == 1 ? 'día' : 'días'} de xogo. Cando vexas que $nome entende unha palabra, márcaa.'
          : 'Lleváis $diasCasa ${diasCasa == 1 ? 'día' : 'días'} de juego. Cuando veas que $nome entiende una palabra, márcala.';
    }
    final base = isGl
        ? '$nome xa entende $entende ${entende == 1 ? 'palabra' : 'palabras'} en inglés'
        : '$nome ya entiende $entende ${entende == 1 ? 'palabra' : 'palabras'} en inglés';
    final dise = di == 0
        ? (isGl
            ? '. Dicilas chegará despois: primeiro escóitanse.'
            : '. Decirlas llegará después: primero se escuchan.')
        : (isGl ? ' e di $di. Moi ben!' : ' y dice $di. ¡Muy bien!');
    final rachaTxt = racha >= 2
        ? (isGl
            ? ' Levades $racha días seguidos.'
            : ' Lleváis $racha días seguidos.')
        : '';
    return '$base$dise$rachaTxt';
  }
}

class _Cifra extends StatelessWidget {
  const _Cifra({
    super.key,
    required this.numero,
    required this.texto,
    required this.icono,
  });

  final int numero;
  final String texto;
  final IconData icono;

  @override
  Widget build(BuildContext context) => Expanded(
        child: Container(
          padding: const EdgeInsets.all(12),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(AppTheme.radiusCard),
            border: Border.all(color: AppTheme.border),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Icon(icono, color: context.acento, size: 22),
              const SizedBox(height: 4),
              Text(
                '$numero',
                style: TextStyle(
                  fontSize: 28,
                  fontWeight: FontWeight.w900,
                  color: context.acento,
                ),
              ),
              Text(
                texto,
                style: const TextStyle(
                  fontSize: 13.5,
                  height: 1.25,
                  color: AppTheme.textSecondary,
                ),
              ),
            ],
          ),
        ),
      );
}

class _FilaObservacion extends StatefulWidget {
  const _FilaObservacion({
    super.key,
    required this.palabra,
    required this.significado,
    required this.valor,
    required this.escoitas,
    required this.lang,
    required this.onCambiar,
  });

  final String palabra;
  final String? significado;
  final Observacion valor;
  final int escoitas;
  final AppLanguage lang;
  final ValueChanged<Observacion> onCambiar;

  @override
  State<_FilaObservacion> createState() => _FilaObservacionState();
}

class _FilaObservacionState extends State<_FilaObservacion> {
  /// «La está escuchando» no se guarda como marca: solo se enseña tocada
  /// mientras la pantalla está abierta, nunca de antemano.
  bool _tocada = false;

  @override
  Widget build(BuildContext context) {
    final palabra = widget.palabra;
    final significado = widget.significado;
    final valor = widget.valor;
    final escoitas = widget.escoitas;
    final lang = widget.lang;
    final acento = context.acento;
    Widget opcion(Observacion o, String texto) {
      final sel = valor == o && (o != Observacion.aindaNon || _tocada);
      return ChoiceChip(
        key: ValueKey('observar_${palabra}_${o.name}'),
        label: Text(texto),
        selected: sel,
        showCheckmark: false,
        selectedColor: acento,
        labelStyle: TextStyle(
          fontWeight: FontWeight.w700,
          color: sel ? Colors.white : AppTheme.textPrimary,
        ),
        onSelected: (_) {
          setState(() => _tocada = true);
          widget.onCambiar(o);
        },
      );
    }

    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text.rich(
            TextSpan(
              children: [
                TextSpan(
                  text: palabra,
                  style: const TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.w800,
                    color: AppTheme.textPrimary,
                  ),
                ),
                if (significado != null && significado.isNotEmpty)
                  TextSpan(
                    text: '  ·  $significado',
                    style: const TextStyle(
                      fontSize: 14,
                      color: AppTheme.textSecondary,
                    ),
                  ),
              ],
            ),
          ),
          const SizedBox(height: 2),
          Text(
            TarxetaMarcarPalabra.textoEscoitas(escoitas, lang),
            key: ValueKey('obs_escoitas_${CriancasStore.claveRepaso(palabra)}'),
            style: const TextStyle(
              fontSize: 14,
              color: AppTheme.textSecondary,
              fontWeight: FontWeight.w600,
            ),
          ),
          const SizedBox(height: 6),
          ConTextosRexistro(
            language: lang,
            builder: (context, t) => Wrap(
              spacing: 6,
              runSpacing: 6,
              children: [
                for (final o in Observacion.values) opcion(o, t(o.name)),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class _Lenda extends StatelessWidget {
  const _Lenda({required this.lang});
  final AppLanguage lang;

  @override
  Widget build(BuildContext context) {
    final isGl = lang == AppLanguage.gl;
    Widget item(Color cor, String t) => Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Container(
              width: 12,
              height: 12,
              decoration: BoxDecoration(
                color: cor,
                borderRadius: BorderRadius.circular(3),
              ),
            ),
            const SizedBox(width: 6),
            Text(
              t,
              style: const TextStyle(
                  fontSize: 13.5, color: AppTheme.textSecondary),
            ),
          ],
        );
    return Wrap(
      spacing: 16,
      children: [
        item(context.acento.withAlpha(110), isGl ? 'Entende' : 'Entiende'),
        item(context.acento, isGl ? 'Di' : 'Dice'),
      ],
    );
  }
}

class _BarraSemana extends StatelessWidget {
  const _BarraSemana({
    required this.etiqueta,
    required this.entende,
    required this.di,
    required this.maximo,
  });

  final String etiqueta;
  final int entende;
  final int di;
  final int maximo;

  @override
  Widget build(BuildContext context) {
    final acento = context.acento;
    return Padding(
      padding: const EdgeInsets.only(bottom: 8),
      child: Row(
        children: [
          SizedBox(
            width: 64,
            child: Text(
              etiqueta,
              style: const TextStyle(
                fontSize: 13.5,
                fontWeight: FontWeight.w700,
                color: AppTheme.textSecondary,
              ),
            ),
          ),
          Expanded(
            child: LayoutBuilder(
              builder: (context, box) {
                final unidade = box.maxWidth / (maximo < 1 ? 1 : maximo);
                return Row(
                  children: [
                    Container(
                      width: unidade * entende,
                      height: 16,
                      color: acento.withAlpha(110),
                    ),
                    Container(width: unidade * di, height: 16, color: acento),
                  ],
                );
              },
            ),
          ),
          SizedBox(
            width: 44,
            child: Text(
              '${entende + di}',
              textAlign: TextAlign.right,
              style: const TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.w800,
                color: AppTheme.textPrimary,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

/// O-20261218-1 (tarea 3): todas las palabras TPR de la semana del niño, con
/// su lámina y su estrella. La familia marca como importantes las que quiera;
/// esas pasan a prioritarias en la sesión de casa y se repiten hasta
/// dominarlas. Las demás siguen entrando con la escena de su semana.
/// Tarea 4 (O-20261215-1, O-20261218-1): lo que el motor de repetición hace
/// con una palabra, dicho a la familia. Prioritaria: de 30 a 40 veces;
/// frecuente: de 20 a 29; complementaria: apoyo con la escena, hasta 12.
String textoRepeticions(
  TprWord w,
  WordImportanceProgress st,
  AppLanguage lang, {
  bool enEspera = false,
}) {
  final isGl = lang == AppLanguage.gl;
  final n = st.exposureCount;
  // O-20261221-8, Frank: «Tope de elegidas».
  if (enEspera) {
    return isGl
        ? 'En espera: entra cando domine unha das 40 que xa aprende.'
        : 'En espera: entra cuando domine una de las 40 que ya aprende.';
  }
  if (st.masteryStage == WordMasteryStage.mastered) {
    return isGl
        // O-20261221-8: vuelve mientras tenga la estrella; la familia la
        // quita cuando lo considere.
        ? 'Dominada: $n veces. Volve unha vez ao mes mentres teña a estrela; quítalla cando xa a saiba.'
        : 'Dominada: $n veces. Vuelve una vez al mes mientras tenga la estrella; quítasela cuando ya la sepa.';
  }
  if (w.esPrioritaria) {
    return isGl ? 'Leva $n de 30 a 40 veces' : 'Lleva $n de 30 a 40 veces';
  }
  if (w.esFrecuente) {
    return isGl ? 'Leva $n de 20 a 29 veces' : 'Lleva $n de 20 a 29 veces';
  }
  return isGl
      ? 'Apoio coa escena: $n de ata 12 veces'
      : 'Apoyo con la escena: $n de hasta 12 veces';
}

class _TodasDaSemana extends StatelessWidget {
  const _TodasDaSemana({
    super.key,
    required this.palabras,
    required this.store,
    required this.crianzaId,
    required this.lang,
    this.curso,
  });

  final List<TprWord> palabras;
  final CriancasStore store;
  final String crianzaId;
  final AppLanguage lang;

  /// O-20261221-8: para saber cuántas elegidas se aprenden ya (tope de 40).
  final CursoTpr? curso;

  @override
  Widget build(BuildContext context) {
    final isGl = lang == AppLanguage.gl;
    final acento = context.acento;
    final elixidas =
        palabras.where((w) => store.eImportante(crianzaId, w.en)).length;
    return Container(
      margin: const EdgeInsets.only(bottom: 14),
      padding: const EdgeInsets.fromLTRB(16, 14, 16, 16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        border: Border.all(color: AppTheme.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            isGl
                ? 'Todas as palabras desta semana'
                : 'Todas las palabras de esta semana',
            style: const TextStyle(
              fontSize: 17,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            isGl
                ? 'Entran as ${palabras.length}. Marca coa estrela as máis importantes para vós: esas repítense ata dominalas.'
                : 'Entran las ${palabras.length}. Marca con la estrella las más importantes para vosotros: esas se repiten hasta dominarlas.',
            style: const TextStyle(
              fontSize: 14,
              height: 1.35,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 6),
          Text(
            isGl
                ? 'Importantes: $elixidas de ${palabras.length}'
                : 'Importantes: $elixidas de ${palabras.length}',
            key: const Key('todas_semana_contador'),
            style: TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w800,
              color: acento,
            ),
          ),
          const SizedBox(height: 8),
          for (final w in palabras)
            Builder(builder: (context) {
              final importante = store.eImportante(crianzaId, w.en);
              final significado = isGl ? w.gl : w.es;
              final perfil = store.repeticionDe(crianzaId);
              final aprendiendo = curso == null
                  ? 0
                  : TprImportanceRepetitionEngine.elegidasAprendiendo(
                      curso!, perfil);
              final repeticions = textoRepeticions(
                TprImportanceRepetitionEngine.paraFamilia(w, perfil),
                perfil.progressFor(w.id),
                lang,
                enEspera: TprImportanceRepetitionEngine.elegidaEnEspera(
                    w, perfil, aprendiendo),
              );
              return Padding(
                padding: const EdgeInsets.only(bottom: 6),
                child: Semantics(
                  button: true,
                  toggled: importante,
                  label: '${w.en}: $significado',
                  child: Material(
                    key: ValueKey('todas_${w.en}_importante'),
                    color: importante
                        ? acento.withValues(alpha: 0.12)
                        : Colors.white,
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                      side: BorderSide(
                        color: importante ? acento : AppTheme.border,
                        width: importante ? 1.8 : 1,
                      ),
                    ),
                    child: InkWell(
                      borderRadius: BorderRadius.circular(12),
                      onTap: () => store.marcarImportante(
                        crianzaId,
                        w.en,
                        !importante,
                      ),
                      child: ConstrainedBox(
                        constraints: const BoxConstraints(minHeight: 56),
                        child: Padding(
                          padding: const EdgeInsets.symmetric(
                            horizontal: 10,
                            vertical: 6,
                          ),
                          child: Row(
                            children: [
                              if (w.lamina case final lam?) ...[
                                LaminaPalabra(
                                  clave: lam,
                                  significado: significado,
                                  lang: lang,
                                  ancho: 56,
                                ),
                                const SizedBox(width: 10),
                              ],
                              Expanded(
                                child: Column(
                                  crossAxisAlignment: CrossAxisAlignment.start,
                                  children: [
                                    Text(
                                      w.en,
                                      style: const TextStyle(
                                        fontSize: 16,
                                        fontWeight: FontWeight.w800,
                                        color: AppTheme.textPrimary,
                                      ),
                                    ),
                                    Text(
                                      significado,
                                      style: const TextStyle(
                                        fontSize: 13.5,
                                        height: 1.3,
                                        color: AppTheme.textSecondary,
                                      ),
                                    ),
                                    // Tarea 4: el motor de repetición, a
                                    // la vista: cuántas veces lleva y su meta.
                                    Text(
                                      repeticions,
                                      key: ValueKey('repeticions_${w.en}'),
                                      style: TextStyle(
                                        fontSize: 13,
                                        height: 1.3,
                                        fontWeight: FontWeight.w700,
                                        color: acento,
                                      ),
                                    ),
                                  ],
                                ),
                              ),
                              Icon(
                                importante
                                    ? Icons.star_rounded
                                    : Icons.star_outline_rounded,
                                color: importante
                                    ? acento
                                    : AppTheme.textSecondary,
                                size: 26,
                              ),
                            ],
                          ),
                        ),
                      ),
                    ),
                  ),
                ),
              );
            }),
        ],
      ),
    );
  }
}
