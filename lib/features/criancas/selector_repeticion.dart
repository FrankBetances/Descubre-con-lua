import 'package:flutter/material.dart';

import '../../core/brand/imaxe_escena.dart';
import '../../core/brand/lua_valeria.dart';
import '../../core/curriculum/tpr_importance_repetition_engine.dart';
import '../../core/localization/app_language.dart';
import '../../core/theme/app_theme.dart';
import '../../data/models/word_item_model.dart';
import 'criancas_store.dart';

/// O-20270101-1: la familia decide de cada palabra, con un toque, si se
/// repite, si va al ritmo de Lúa o si no se repite.
String nomeEleccion(EleccionPalabra e, AppLanguage lang) {
  final gl = lang == AppLanguage.gl;
  return switch (e) {
    EleccionPalabra.repite => gl ? 'Repítese' : 'Se repite',
    EleccionPalabra.lua => gl ? 'Ao ritmo de Lúa' : 'Al ritmo de Lúa',
    EleccionPalabra.nonRepite => gl ? 'Non se repite' : 'No se repite',
  };
}

IconData _icono(EleccionPalabra e) => switch (e) {
      EleccionPalabra.repite => Icons.star_rounded,
      EleccionPalabra.lua => Icons.pets_rounded,
      EleccionPalabra.nonRepite => Icons.do_not_disturb_on_outlined,
    };

/// Las tres opciones, del mismo tamaño, con la elegida rellena.
class SelectorRepeticion extends StatelessWidget {
  const SelectorRepeticion({
    super.key,
    required this.store,
    required this.crianzaId,
    required this.palabra,
    required this.language,
    required this.prefixoBoton,
  });

  final CriancasStore store;
  final String crianzaId;
  final String palabra;
  final AppLanguage language;

  /// La clave de cada botón es `<prefixo>_<palabra>_<opción>`.
  final String prefixoBoton;

  @override
  Widget build(BuildContext context) {
    final acento = context.acento;
    final escollida = store.eleccionDe(crianzaId, palabra);
    return IntrinsicHeight(
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          for (final e in EleccionPalabra.values)
            Expanded(
              child: Padding(
                padding: const EdgeInsets.all(2),
                child: Semantics(
                  button: true,
                  selected: escollida == e,
                  label: '$palabra: ${nomeEleccion(e, language)}',
                  excludeSemantics: true,
                  onTap: () => store.elixir(crianzaId, palabra, e),
                  child: Material(
                    key: ValueKey('${prefixoBoton}_${palabra}_${e.name}'),
                    color: escollida == e ? acento : Colors.white,
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                      side: BorderSide(
                        color: escollida == e ? acento : AppTheme.border,
                        width: escollida == e ? 1.8 : 1,
                      ),
                    ),
                    child: InkWell(
                      borderRadius: BorderRadius.circular(12),
                      onTap: () => store.elixir(crianzaId, palabra, e),
                      child: ConstrainedBox(
                        constraints: const BoxConstraints(minHeight: 52),
                        child: Padding(
                          padding: const EdgeInsets.symmetric(
                            horizontal: 3,
                            vertical: 5,
                          ),
                          child: Column(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              Icon(
                                _icono(e),
                                size: 19,
                                color: escollida == e
                                    ? Colors.white
                                    : AppTheme.textSecondary,
                              ),
                              Text(
                                nomeEleccion(e, language),
                                textAlign: TextAlign.center,
                                style: TextStyle(
                                  fontSize: 13,
                                  height: 1.12,
                                  fontWeight: FontWeight.w800,
                                  color: escollida == e
                                      ? Colors.white
                                      : AppTheme.textPrimary,
                                ),
                              ),
                            ],
                          ),
                        ),
                      ),
                    ),
                  ),
                ),
              ),
            ),
        ],
      ),
    );
  }
}

/// Lo que dice Lúa cuando se eligen más palabras nuevas de las que caben hoy.
String? avisoDeQuenda(ChildRepetitionProfile perfil, AppLanguage lang,
    {required int novasElixidas}) {
  const hoxe = TprImportanceRepetitionEngine.maxElegidasDiante;
  final resto = novasElixidas - hoxe;
  if (resto <= 0) return null;
  final gl = lang == AppLanguage.gl;
  return gl
      ? 'Hoxe entran $hoxe das que escolliches; ${resto == 1 ? 'a outra' : 'as outras $resto'}, dende mañá.'
      : 'Hoy entran $hoxe de las que has elegido; ${resto == 1 ? 'la otra' : 'las otras $resto'}, desde mañana.';
}

/// Hoja con las palabras de hoy, para decidir antes de empezar la sesión.
Future<void> abrirEleccionDeHoxe(
  BuildContext context, {
  required CriancasStore store,
  required String crianzaId,
  required List<WordItem> palabras,
  required AppLanguage language,
}) {
  final gl = language == AppLanguage.gl;
  return showModalBottomSheet<void>(
    context: context,
    isScrollControlled: true,
    backgroundColor: AppTheme.pageBg,
    builder: (context) => DraggableScrollableSheet(
      expand: false,
      initialChildSize: 0.8,
      maxChildSize: 0.94,
      builder: (context, scroll) => ListenableBuilder(
        listenable: store,
        builder: (context, _) => ListView(
          key: const Key('eleccion_hoxe'),
          controller: scroll,
          padding: const EdgeInsets.fromLTRB(16, 16, 16, 24),
          children: [
            Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const LuaValeria(ancho: 44, cara: CaraLua.love),
                const SizedBox(width: 10),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        gl
                            ? 'Que palabras se repiten?'
                            : '¿Qué palabras se repiten?',
                        style: const TextStyle(
                          fontFamily: AppTheme.fontTitulos,
                          fontSize: 20,
                          fontWeight: FontWeight.w600,
                          color: AppTheme.tinta,
                        ),
                      ),
                      Text(
                        gl
                            ? 'Decidídelo vós. Se non tocas nada, Lúa repite o que aínda non sabe e deixa descansar o que xa sabe.'
                            : 'Lo decidís vosotros. Si no tocas nada, Lúa repite lo que aún no sabe y deja descansar lo que ya sabe.',
                        style: const TextStyle(
                          fontSize: 14,
                          height: 1.3,
                          color: AppTheme.textSecondary,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            const SizedBox(height: 12),
            for (final w in palabras)
              Container(
                margin: const EdgeInsets.only(bottom: 8),
                padding: const EdgeInsets.all(8),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(16),
                  border: Border.all(color: AppTheme.border),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Row(
                      children: [
                        if (w.laminaKey case final lam?) ...[
                          LaminaPalabra(
                            clave: lam,
                            significado: w.meaning.resolve(language),
                            lang: language,
                            ancho: 48,
                          ),
                          const SizedBox(width: 10),
                        ],
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                w.word,
                                style: const TextStyle(
                                  fontSize: 16,
                                  fontWeight: FontWeight.w800,
                                  color: AppTheme.textPrimary,
                                ),
                              ),
                              Text(
                                w.meaning.resolve(language),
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
                    const SizedBox(height: 4),
                    SelectorRepeticion(
                      store: store,
                      crianzaId: crianzaId,
                      palabra: w.word,
                      language: language,
                      prefixoBoton: 'hoxe',
                    ),
                  ],
                ),
              ),
            const SizedBox(height: 4),
            SizedBox(
              height: 52,
              child: FilledButton(
                key: const Key('eleccion_hoxe_listo'),
                onPressed: () => Navigator.of(context).pop(),
                child: const Text('Listo'),
              ),
            ),
          ],
        ),
      ),
    ),
  );
}
