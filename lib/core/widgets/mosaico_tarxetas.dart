import 'package:flutter/material.dart';

import '../brand/imaxe_escena.dart';
import '../localization/app_language.dart';
import '../navigation/ruta_lua.dart';
import '../theme/app_theme.dart';
import 'cabecera.dart';
import 'movimiento.dart';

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

  /// O-20261227-1: el dibujo grande, en lugar del icono (clave de lámina).
  final String? lamina;

  /// Lo que hace el toque: abrir su pantalla o, si la tarjeta ya es una
  /// entrada a otra pantalla (el cuento, la ciencia), abrirla directamente.
  final VoidCallback onTap;

  const TarxetaHoxe({
    required this.id,
    required this.icono,
    required this.titulo,
    required this.linea,
    required this.onTap,
    this.lamina,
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
                        ? _Tarxeta(
                            t: tarxetas[j],
                            campo: AppTheme.campos[j % AppTheme.campos.length],
                          )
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

  /// O-20261222-3: cada tarjeta, su color de la web, con la letra en tinta.
  final Color campo;
  const _Tarxeta({required this.t, required this.campo});

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      label: '${t.titulo}. ${t.linea}',
      excludeSemantics: true,
      child: Pulsable(
        child: Material(
          color: campo,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(AppTheme.radiusCard),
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
                  if (t.lamina case final c?)
                    Center(
                      child: LaminaPalabra(
                        clave: c,
                        significado: t.titulo,
                        lang: AppLanguage.es,
                        ancho: 112,
                      ),
                    )
                  else
                    Row(
                      children: [
                        Container(
                          width: 48,
                          height: 48,
                          decoration: const BoxDecoration(
                            color: Colors.white,
                            shape: BoxShape.circle,
                          ),
                          child: Icon(t.icono, color: AppTheme.tinta, size: 26),
                        ),
                        const Spacer(),
                        const Icon(
                          Icons.arrow_forward_rounded,
                          color: AppTheme.tinta,
                          size: 22,
                        ),
                      ],
                    ),
                  const SizedBox(height: 10),
                  Text(
                    t.titulo,
                    style: const TextStyle(
                      fontFamily: AppTheme.fontTitulos,
                      fontSize: 21,
                      fontWeight: FontWeight.w600,
                      color: AppTheme.tinta,
                      height: 1.1,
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
                        color: AppTheme.tinta,
                        height: 1.3,
                      ),
                    ),
                  ],
                ],
              ),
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
  required String Function(AppLanguage) titulo,
  required AppLanguage language,
  required ValueChanged<AppLanguage> onLanguageChanged,
  required Widget Function(
    BuildContext context,
    AppLanguage language,
    ValueChanged<AppLanguage> onLanguageChanged,
  ) corpo,
  Widget Function(Widget child)? envolver,
  Listenable? escoitar,
}) {
  return Navigator.of(context).push(
    RutaLua(
      de: context,
      builder: (_) {
        final pantalla = _PantallaTarxeta(
          id: id,
          titulo: titulo,
          language: language,
          onLanguageChanged: onLanguageChanged,
          corpo: corpo,
          escoitar: escoitar,
        );
        return envolver == null ? pantalla : envolver(pantalla);
      },
    ),
  );
}

class _PantallaTarxeta extends StatefulWidget {
  const _PantallaTarxeta({
    required this.id,
    required this.titulo,
    required this.language,
    required this.onLanguageChanged,
    required this.corpo,
    this.escoitar,
  });

  final String id;
  final String Function(AppLanguage) titulo;
  final AppLanguage language;
  final ValueChanged<AppLanguage> onLanguageChanged;
  final Widget Function(
    BuildContext context,
    AppLanguage language,
    ValueChanged<AppLanguage> onLanguageChanged,
  ) corpo;
  final Listenable? escoitar;

  @override
  State<_PantallaTarxeta> createState() => _PantallaTarxetaState();
}

class _PantallaTarxetaState extends State<_PantallaTarxeta> {
  late AppLanguage _language = widget.language;

  void _cambiarLingua(AppLanguage lang) {
    if (_language == lang) return;
    setState(() => _language = lang);
    widget.onLanguageChanged(lang);
  }

  @override
  Widget build(BuildContext context) {
    final escoitar = widget.escoitar;
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: widget.titulo(_language),
        language: _language,
        onLanguageChanged: _cambiarLingua,
      ),
      body: SafeArea(
        child: ListView(
          key: ValueKey('pantalla_tarxeta_${widget.id}'),
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 28),
          children: [
            if (escoitar == null)
              Builder(
                builder: (context) =>
                    widget.corpo(context, _language, _cambiarLingua),
              )
            else
              ListenableBuilder(
                listenable: escoitar,
                builder: (context, _) =>
                    widget.corpo(context, _language, _cambiarLingua),
              ),
          ],
        ),
      ),
    );
  }
}
