import 'package:flutter/material.dart';

import '../localization/app_language.dart';
import '../navigation/ruta_lua.dart';
import '../theme/app_theme.dart';
import 'cabecera.dart';

/// O-20261221-3: en Hoy, de casa y del aula, debajo de los niños, la
/// estimulación y el camino de Lúa, todo lo demás es una tarjeta corta: un
/// icono, un título y una línea. Al tocarla se abre su contenido entero en su
/// propia pantalla. Así Hoy no es una lista larga que hay que bajar.
class TarxetaHoxe {
  /// Da la clave de la tarjeta (`tarxeta_<id>`) y de su pantalla
  /// (`pantalla_tarxeta_<id>`).
  final String id;
  final IconData icono;
  final String titulo;
  final String linea;

  /// Lo que hace el toque: abrir su pantalla o, si la tarjeta ya es una
  /// entrada a otra pantalla (el cuento, la ciencia), abrirla directamente.
  final VoidCallback onTap;

  const TarxetaHoxe({
    required this.id,
    required this.icono,
    required this.titulo,
    required this.linea,
    required this.onTap,
  });
}

/// Las tarjetas en dos columnas, todas del mismo alto por fila. Con letra
/// grande del sistema van en una columna, para que nada se corte.
class MosaicoTarxetas extends StatelessWidget {
  final List<TarxetaHoxe> tarxetas;
  const MosaicoTarxetas({super.key, required this.tarxetas});

  @override
  Widget build(BuildContext context) {
    if (tarxetas.isEmpty) return const SizedBox.shrink();
    final unhaColumna = MediaQuery.textScalerOf(context).scale(1) > 1.3;
    final porFila = unhaColumna ? 1 : 2;
    return Column(
      key: const Key('mosaico_tarxetas'),
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        for (var i = 0; i < tarxetas.length; i += porFila) ...[
          if (i > 0) const SizedBox(height: 10),
          IntrinsicHeight(
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                for (var j = i; j < i + porFila; j++) ...[
                  if (j > i) const SizedBox(width: 10),
                  Expanded(
                    child: j < tarxetas.length
                        ? _Tarxeta(t: tarxetas[j])
                        : const SizedBox.shrink(),
                  ),
                ],
              ],
            ),
          ),
        ],
      ],
    );
  }
}

class _Tarxeta extends StatelessWidget {
  final TarxetaHoxe t;
  const _Tarxeta({required this.t});

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      label: '${t.titulo}. ${t.linea}',
      excludeSemantics: true,
      child: Material(
        color: Colors.white,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(AppTheme.radiusCard),
          side: const BorderSide(color: AppTheme.border),
        ),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          key: ValueKey('tarxeta_${t.id}'),
          onTap: t.onTap,
          child: Padding(
            padding: const EdgeInsets.fromLTRB(14, 14, 12, 14),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Container(
                      width: 40,
                      height: 40,
                      decoration: BoxDecoration(
                        color: context.acentoTint,
                        shape: BoxShape.circle,
                      ),
                      child: Icon(t.icono, color: context.acento, size: 22),
                    ),
                    const Spacer(),
                    Icon(
                      Icons.chevron_right_rounded,
                      color: context.acento,
                    ),
                  ],
                ),
                const SizedBox(height: 10),
                Text(
                  t.titulo,
                  style: const TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.w800,
                    color: AppTheme.textPrimary,
                    height: 1.2,
                  ),
                ),
                if (t.linea.isNotEmpty) ...[
                  const SizedBox(height: 4),
                  Text(
                    t.linea,
                    maxLines: 3,
                    overflow: TextOverflow.ellipsis,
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
        ),
      ),
    );
  }
}

/// Abre el contenido entero de una tarjeta en su propia pantalla, con la
/// cabecera de la app y el botón de volver. [envolver] vuelve a poner encima
/// lo que la pantalla de origen heredaba (el niño de la casa), porque una
/// ruta nueva no lo hereda. Con [escoitar], la pantalla se repinta cuando
/// cambia (un juego hecho, una palabra marcada).
Future<void> abrirPantallaTarxeta(
  BuildContext context, {
  required String id,
  required String titulo,
  required AppLanguage language,
  required ValueChanged<AppLanguage> onLanguageChanged,
  required WidgetBuilder corpo,
  Widget Function(Widget child)? envolver,
  Listenable? escoitar,
}) {
  return Navigator.of(context).push(
    RutaLua(
      de: context,
      builder: (_) {
        final pantalla = Scaffold(
          backgroundColor: AppTheme.pageBg,
          appBar: Cabecera(
            titulo: titulo,
            language: language,
            onLanguageChanged: onLanguageChanged,
          ),
          body: SafeArea(
            child: ListView(
              key: ValueKey('pantalla_tarxeta_$id'),
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 28),
              children: [
                if (escoitar == null)
                  Builder(builder: corpo)
                else
                  ListenableBuilder(
                    listenable: escoitar,
                    builder: (context, _) => corpo(context),
                  ),
              ],
            ),
          ),
        );
        return envolver == null ? pantalla : envolver(pantalla);
      },
    ),
  );
}
