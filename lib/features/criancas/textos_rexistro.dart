import 'package:flutter/material.dart';

import '../../core/localization/app_language.dart';
import '../../data/models/guia_dias_model.dart';

/// Los textos del registro (`guia_dias.json`, bloque `rexistro`): las mismas
/// etiquetas en todas las pantallas de casa. Las claves de cada opción son el
/// nombre de la `Observacion` (y `non_sei`), con `_pista` y `_lua`.
class ConTextosRexistro extends StatelessWidget {
  const ConTextosRexistro({
    super.key,
    required this.language,
    required this.builder,
  });

  final AppLanguage language;
  final Widget Function(BuildContext context, String Function(String) t)
      builder;

  @override
  Widget build(BuildContext context) {
    Widget con(GuiaDias g) => builder(
          context,
          (clave) => g.rexistro[clave]?.resolve(language) ?? '',
        );
    final lida = GuiaDias.lido;
    if (lida != null) return con(lida);
    return FutureBuilder<GuiaDias>(
      future: GuiaDias.cargar(),
      builder: (context, snap) =>
          snap.hasData ? con(snap.data!) : const SizedBox.shrink(),
    );
  }
}
