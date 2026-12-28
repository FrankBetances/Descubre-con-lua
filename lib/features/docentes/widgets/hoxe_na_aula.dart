import 'package:flutter/material.dart';

import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';
import '../../../data/models/steam_model.dart';
import '../../../data/models/tpr_curriculum_scheduler.dart';

/// El día del curso que toca: el de hoy, o el primero del curso en julio y
/// agosto, que no son lectivos y en los que se prepara septiembre.
/// [aula]: el fin de semana el aula enseña ya la semana que empieza.
({DiaDoCursoTpr dia, bool prevista}) diaDoCursoParaHoxe({
  DateTime? agora,
  bool aula = false,
}) {
  final hoxe = CursoTpr.hoxe(agora: agora, preparar: aula);
  if (hoxe != null) return (dia: hoxe, prevista: false);
  return (dia: (mesCalendario: 9, semana: 1, dia: 1), prevista: true);
}

/// El día que toca, en casa y en el aula. De lunes a viernes, el de hoy; el
/// fin de semana, el lunes; en julio y agosto, el primero de septiembre. La
/// semana es la misma en los dos portales; solo el fin de semana el aula mira
/// ya el lunes que viene y en casa sigue la semana que acaba.
class DiaQueToca {
  const DiaQueToca({
    required this.dia,
    required this.finDeSemana,
    required this.prevista,
  });

  final DiaDoCursoTpr dia;

  /// Hoy es sábado o domingo: lo que se enseña es el lunes.
  final bool finDeSemana;

  /// Julio o agosto: lo que se enseña es el primer día del curso.
  final bool prevista;

  bool get eHoxe => !finDeSemana && !prevista;

  /// El mes del curso (1 es septiembre).
  int get mesDoCurso => SteamDiaNoCalendario.mesDoCursoDe(dia.mesCalendario);

  static DiaQueToca para({DateTime? agora, bool aula = false}) {
    final d = agora ?? DateTime.now();
    final h = diaDoCursoParaHoxe(agora: d, aula: aula);
    return DiaQueToca(
      dia: h.dia,
      finDeSemana: !h.prevista && d.weekday > 5,
      prevista: h.prevista,
    );
  }
}

/// 4000 → «4.000», como se escriben los miles en gallego y en castellano.
String formatarMiles(int n) {
  final s = '$n';
  final out = StringBuffer();
  for (var i = 0; i < s.length; i++) {
    if (i > 0 && (s.length - i) % 3 == 0) out.write('.');
    out.write(s[i]);
  }
  return out.toString();
}

/// Los números del trayecto, CONTADOS en el contenido: si alguien añade o
/// quita una palabra, esta hoja lo dice sin que nadie la toque.
///
/// Sustituye a una hoja con los números escritos a mano —800, 280, 200…— y con
/// la distribución atribuida al CDI MacArthur-Bates y a Rescorla. El orden de
/// las categorías sí se inspira en el vocabulario temprano que describen esos
/// inventarios; los porcentajes y el ritmo son del programa, y la nota de
/// fuentes, que sale del contenido, lo dice así.
class ProxeccionDoCurso extends StatelessWidget {
  final ProgramaTpr programa;
  final AppLanguage language;
  final ScrollController? scrollController;
  final VoidCallback onPechar;

  const ProxeccionDoCurso({
    super.key,
    required this.programa,
    required this.language,
    required this.onPechar,
    this.scrollController,
  });

  // Cada categoría lleva su color también en la letra, así que tienen que
  // pasar AA sobre blanco: 5,17, 5,02, 5,18, 7,10 y 4,92:1. Los de antes
  // —verde, naranja y mostaza claros— se quedaban entre 2,4 y 3,4:1.
  static const List<Color> _cores = [
    Color(0xFF2563EB),
    Color(0xFF15803D),
    Color(0xFFC2410C),
    Color(0xFF6D28D9),
    Color(0xFFA16207),
  ];

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final total = programa.totalPalabras;
    final porCategoria = programa.porCategoria;
    final ritmo = programa.modelo.ritmoDiario;
    const dias = WeeklyTprScheduler.diasConPalabrasNovas;
    final primeiro = programa.cursos.first;
    final semanasPorMes = primeiro.meses.first.semanas.length;
    final meses = primeiro.meses.length;
    final cursos = programa.cursos.length;

    return ListView(
      controller: scrollController,
      padding: const EdgeInsets.all(20),
      children: [
        Center(
          child: Container(
            width: 40,
            height: 4,
            decoration: BoxDecoration(
              color: const Color(0xFFCBD5E0),
              borderRadius: BorderRadius.circular(2),
            ),
          ),
        ),
        const SizedBox(height: 16),
        Text(
          isGl
              ? 'PROXECCIÓN LÉXICA · ${formatarMiles(total)} PALABRAS DE 0 A 6 ANOS'
              : 'PROYECCIÓN LÉXICA · ${formatarMiles(total)} PALABRAS DE 0 A 6 AÑOS',
          style: TextStyle(
            fontSize: 12,
            fontWeight: FontWeight.w800,
            color: context.acento,
            letterSpacing: 0.8,
          ),
        ),
        const SizedBox(height: 2),
        Text(
          isGl
              ? 'Cinco palabras novas cada día, $cursos cursos'
              : 'Cinco palabras nuevas cada día, $cursos cursos',
          style: const TextStyle(
            fontSize: 17,
            fontWeight: FontWeight.bold,
            color: AppTheme.textPrimary,
          ),
        ),
        const SizedBox(height: 16),
        Container(
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(
            color: AppTheme.pageBg,
            borderRadius: BorderRadius.circular(14),
            border: Border.all(color: AppTheme.border),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                isGl ? 'O traxecto en números' : 'El trayecto en números',
                style: TextStyle(
                  fontSize: 13.5,
                  fontWeight: FontWeight.bold,
                  color: context.acento,
                ),
              ),
              const SizedBox(height: 8),
              _Fila(
                isGl ? 'Luns a xoves:' : 'Lunes a jueves:',
                isGl
                    ? 'reparto diario progresivo en $dias días (ata $ritmo novas ao día)'
                    : 'reparto diario progresivo en $dias días (hasta $ritmo nuevas al día)',
              ),
              _Fila(
                isGl ? 'Venres:' : 'Viernes:',
                isGl
                    ? 'ningunha nova; reto coas palabras da semana'
                    : 'ninguna nueva; reto con las palabras de la semana',
              ),
              _Fila(
                isGl ? 'Cada curso:' : 'Cada curso:',
                isGl
                    ? '$meses meses · $semanasPorMes semanas por mes'
                    : '$meses meses · $semanasPorMes semanas por mes',
              ),
              _Fila(
                isGl ? 'De 0 a 6 anos:' : 'De 0 a 6 años:',
                isGl
                    ? '${formatarMiles(total)} palabras en $cursos cursos, ordenadas por idade e importancia'
                    : '${formatarMiles(total)} palabras en $cursos cursos, ordenadas por edad e importancia',
                destacado: true,
              ),
            ],
          ),
        ),
        const SizedBox(height: 18),
        Text(
          isGl ? 'OS CINCO CURSOS' : 'LOS CINCO CURSOS',
          style: const TextStyle(
            fontSize: 12,
            fontWeight: FontWeight.w800,
            color: AppTheme.textSecondary,
            letterSpacing: 0.8,
          ),
        ),
        const SizedBox(height: 8),
        for (final c in programa.cursos)
          _Fila(
            c.etiqueta.resolve(language),
            isGl
                ? '${c.totalPalabras} palabras · trimestres '
                    '${c.palabrasEnMeses(const [9, 10, 11, 12])} · '
                    '${c.palabrasEnMeses(const [1, 2, 3])} · '
                    '${c.palabrasEnMeses(const [4, 5, 6])}'
                : '${c.totalPalabras} palabras · trimestres '
                    '${c.palabrasEnMeses(const [9, 10, 11, 12])} · '
                    '${c.palabrasEnMeses(const [1, 2, 3])} · '
                    '${c.palabrasEnMeses(const [4, 5, 6])}',
          ),
        const SizedBox(height: 18),
        const Text(
          'REPARTO POR CATEGORÍAS',
          style: TextStyle(
            fontSize: 12,
            fontWeight: FontWeight.w800,
            color: AppTheme.textSecondary,
            letterSpacing: 0.8,
          ),
        ),
        const SizedBox(height: 12),
        for (final (i, c) in programa.modelo.categorias.indexed) ...[
          _Categoria(
            titulo: c.nome.resolve(language),
            detalle: '${formatarMiles(porCategoria[c.clave] ?? 0)} palabras · '
                '${c.descricion.resolve(language)}',
            cor: _cores[i % _cores.length],
            porcentaxe: total == 0 ? 0 : (porCategoria[c.clave] ?? 0) / total,
          ),
          const SizedBox(height: 10),
        ],
        const SizedBox(height: 6),
        Text(
          programa.modelo.fontes.resolve(language),
          key: const Key('proxeccion_fontes'),
          style: const TextStyle(
            fontSize: 12,
            color: AppTheme.textSecondary,
            fontStyle: FontStyle.italic,
            height: 1.4,
          ),
        ),
        const SizedBox(height: 20),
        SizedBox(
          width: double.infinity,
          child: ElevatedButton(
            onPressed: onPechar,
            style: ElevatedButton.styleFrom(
              minimumSize: const Size(0, AppTheme.touchMin),
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(12),
              ),
            ),
            child: Text(
              isGl ? 'Pechar' : 'Cerrar',
              style: const TextStyle(fontWeight: FontWeight.bold),
            ),
          ),
        ),
      ],
    );
  }
}

class _Fila extends StatelessWidget {
  final String rotulo;
  final String valor;
  final bool destacado;

  const _Fila(this.rotulo, this.valor, {this.destacado = false});

  @override
  Widget build(BuildContext context) {
    final cor = destacado ? context.acento : AppTheme.textSecondary;
    // Un solo texto con el rótulo en negrita, no una fila de dos: a escala de
    // texto grande el rótulo y el valor no caben lado a lado.
    return Padding(
      padding: const EdgeInsets.only(bottom: 4),
      child: Text.rich(
        TextSpan(children: [
          TextSpan(
            text: '$rotulo ',
            style: TextStyle(
              fontWeight: FontWeight.w800,
              color: destacado ? context.acento : AppTheme.textPrimary,
            ),
          ),
          TextSpan(text: valor),
        ]),
        style: TextStyle(
          fontSize: 12,
          fontWeight: destacado ? FontWeight.w800 : FontWeight.w500,
          color: cor,
          height: 1.35,
        ),
      ),
    );
  }
}

class _Categoria extends StatelessWidget {
  final String titulo;
  final String detalle;
  final Color cor;
  final double porcentaxe;

  const _Categoria({
    required this.titulo,
    required this.detalle,
    required this.cor,
    required this.porcentaxe,
  });

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          children: [
            Expanded(
              child: Text(
                titulo,
                style: TextStyle(
                  fontSize: 12.5,
                  fontWeight: FontWeight.bold,
                  color: cor,
                ),
              ),
            ),
            Text(
              '${(porcentaxe * 100).round()} %',
              style: TextStyle(
                fontSize: 12,
                fontWeight: FontWeight.bold,
                color: cor,
              ),
            ),
          ],
        ),
        const SizedBox(height: 4),
        ClipRRect(
          borderRadius: BorderRadius.circular(4),
          child: LinearProgressIndicator(
            value: porcentaxe,
            backgroundColor: cor.withValues(alpha: 0.15),
            valueColor: AlwaysStoppedAnimation<Color>(cor),
            minHeight: 6,
          ),
        ),
        const SizedBox(height: 3),
        Text(
          detalle,
          style: const TextStyle(
            fontSize: 12,
            color: AppTheme.textSecondary,
          ),
        ),
      ],
    );
  }
}
