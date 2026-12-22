import 'package:flutter/material.dart';

import '../../core/audio/offline_audio_service.dart';
import '../../core/audio/voice_id.dart';
import '../../core/audio/widgets/boton_escuchar.dart';
import '../../core/brand/imaxe_escena.dart';
import '../../core/localization/app_language.dart';
import '../../core/localization/significados.dart';
import '../../core/theme/app_theme.dart';
import '../../data/models/leccion_model.dart';
import '../../data/models/phonetic_viseme_lexicon.dart';
import 'criancas_store.dart';

/// M1 + M4: pantalla de diez segundos al acabar el juego del día (y base para
/// «Lúa pregunta» en domingo). Muestra de 2 a 4 palabras con su lámina,
/// cuántas veces la ha oído y los tres botones grandes para la persona adulta.
class MarcarEnDezSegundosScreen extends StatelessWidget {
  const MarcarEnDezSegundosScreen({
    super.key,
    required this.store,
    required this.crianza,
    required this.semana,
    required this.palabras,
    required this.language,
    this.audioService,
    this.agora,
    this.eDomingo = false,
  });

  final CriancasStore store;
  final Crianza crianza;
  final String semana;
  final List<PezaDaLeccion> palabras;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final DateTime? agora;
  final bool eDomingo;

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final vistas = palabras.take(4).toList(growable: false);
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: AppBar(
        backgroundColor: AppTheme.campoCoral,
        elevation: 0,
        title: Text(
          eDomingo
              ? 'Lúa pregunta'
              : (isGl ? 'Como foi hoxe?' : '¿Cómo fue hoy?'),
          key: Key(eDomingo ? 'lua_pregunta_titulo' : 'marcar10_titulo'),
          style: const TextStyle(
            fontFamily: AppTheme.fontTitulos,
            fontSize: 22,
            fontWeight: FontWeight.w600,
            color: AppTheme.tinta,
          ),
        ),
      ),
      body: SafeArea(
        child: ListenableBuilder(
          listenable: store,
          builder: (context, _) => Column(
            children: [
              Expanded(
                child: ListView(
                  padding: const EdgeInsets.fromLTRB(20, 8, 20, 16),
                  children: [
                    if (eDomingo)
                      Padding(
                        padding: const EdgeInsets.only(bottom: 12),
                        child: Text(
                          isGl
                              ? 'Tres palabras desta semana para ${crianza.nome}.'
                              : 'Tres palabras de esta semana para ${crianza.nome}.',
                          style: const TextStyle(
                            fontSize: 15,
                            color: AppTheme.textSecondary,
                          ),
                        ),
                      ),
                    for (final p in vistas) ...[
                      TarxetaMarcarPalabra(
                        key: ValueKey('marcar10_card_${p.en}'),
                        peza: p,
                        store: store,
                        crianzaId: crianza.id,
                        semana: semana,
                        language: language,
                        audioService: audioService,
                        agora: agora,
                        prefixoBoton: 'marcar10',
                      ),
                      const SizedBox(height: 12),
                    ],
                  ],
                ),
              ),
              Container(
                width: double.infinity,
                decoration: const BoxDecoration(
                  color: AppTheme.pageBg,
                  border: Border(top: BorderSide(color: AppTheme.border)),
                ),
                padding: const EdgeInsets.fromLTRB(20, 12, 20, 16),
                child: SizedBox(
                  height: 52,
                  child: FilledButton(
                    key: const Key('marcar10_listo'),
                    onPressed: () => Navigator.of(context).pop(),
                    child: Text(
                      isGl ? 'Listo' : 'Listo',
                      style: const TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// Tarjeta reutilizable de palabra con lámina, audio, contador de escuchas (M4)
/// y tres botones grandes («aínda non / entende / dío») sin pantalla para el niño.
class TarxetaMarcarPalabra extends StatelessWidget {
  const TarxetaMarcarPalabra({
    super.key,
    required this.peza,
    required this.store,
    required this.crianzaId,
    required this.semana,
    required this.language,
    this.audioService,
    this.agora,
    this.prefixoBoton = 'marcar10',
  });

  final PezaDaLeccion peza;
  final CriancasStore store;
  final String crianzaId;
  final String semana;
  final AppLanguage language;
  final OfflineAudioService? audioService;
  final DateTime? agora;
  final String prefixoBoton;

  static String textoEscoitas(int n, AppLanguage lang) {
    final isGl = lang == AppLanguage.gl;
    if (isGl) return n == 1 ? 'Oíuna 1 vez' : 'Oíuna $n veces';
    return n == 1 ? 'La ha oído 1 vez' : 'La ha oído $n veces';
  }

  @override
  Widget build(BuildContext context) {
    final isGl = language == AppLanguage.gl;
    final actual = store.observacion(crianzaId, semana, peza.en);
    final escoitas = store.escoitasDe(crianzaId, peza.en);
    final clave = CriancasStore.claveRepaso(peza.en);
    final acento = context.acento;

    Widget boton(Observacion o, String texto) {
      final marcado = actual == o;
      return Expanded(
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 2),
          child: Semantics(
            button: true,
            selected: marcado,
            label: '${peza.en}: $texto',
            child: Material(
              key: ValueKey('${prefixoBoton}_${peza.en}_${o.name}'),
              color: marcado ? acento : Colors.white,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(12),
                side: BorderSide(
                  color: marcado ? acento : AppTheme.border,
                  width: marcado ? 1.8 : 1,
                ),
              ),
              child: InkWell(
                borderRadius: BorderRadius.circular(12),
                onTap: () => store.observar(
                  crianzaId,
                  semana,
                  peza.en,
                  o,
                  agora: agora,
                ),
                child: ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 48),
                  child: Center(
                    child: Padding(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 6,
                        vertical: 10,
                      ),
                      child: Text(
                        texto,
                        textAlign: TextAlign.center,
                        style: TextStyle(
                          fontSize: 13.5,
                          fontWeight: FontWeight.w800,
                          color: marcado ? Colors.white : AppTheme.textPrimary,
                        ),
                      ),
                    ),
                  ),
                ),
              ),
            ),
          ),
        ),
      );
    }

    return Container(
      padding: const EdgeInsets.all(14),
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
              if (peza.lamina case final lam?) ...[
                LaminaPalabra(
                  clave: lam,
                  significado: peza.significado?.resolve(language) ?? peza.en,
                  lang: language,
                  ancho: 56,
                ),
                const SizedBox(width: 12),
              ],
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    BotonEscuchar(
                      audioService: audioService,
                      texto: peza.en,
                      language: AppLanguage.en,
                      interfaz: language,
                      style: estiloIngles(peza.en, paraNeno: true),
                      comoChip: true,
                      colorChip: acento,
                      descripcion: peza.en,
                      significado: peza.significado,
                      onEscoitar: () => store.rexistrarEscoita(
                        crianzaId,
                        peza.en,
                      ),
                    ),
                    Builder(
                      builder: (context) {
                        final phonetic = PhoneticVisemeLexicon.resolve(peza.en)
                            .phoneticFor(language);
                        final meaning =
                            (peza.significado ?? Significados.de(peza.en))
                                    ?.resolve(language) ??
                                '';
                        if (phonetic.isEmpty && meaning.isEmpty) {
                          return const SizedBox.shrink();
                        }
                        return Padding(
                          padding: const EdgeInsets.only(top: 4),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              if (phonetic.isNotEmpty)
                                Text(
                                  '[$phonetic]',
                                  style: TextStyle(
                                    fontSize: 14,
                                    fontWeight: FontWeight.w700,
                                    color: acento,
                                  ),
                                ),
                              if (meaning.isNotEmpty)
                                Text(
                                  meaning,
                                  style: const TextStyle(
                                    fontSize: 14,
                                    fontWeight: FontWeight.w600,
                                    color: AppTheme.textPrimary,
                                    height: 1.3,
                                  ),
                                ),
                            ],
                          ),
                        );
                      },
                    ),
                    const SizedBox(height: 6),
                    Text(
                      textoEscoitas(escoitas, language),
                      key: ValueKey('escoitas_$clave'),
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
          const SizedBox(height: 10),
          Row(
            children: [
              boton(Observacion.aindaNon, isGl ? 'Aínda non' : 'Aún no'),
              boton(Observacion.entende, isGl ? 'Entende' : 'La entiende'),
              boton(Observacion.di, isGl ? 'Dío' : 'La dice'),
            ],
          ),
          const SizedBox(height: 8),
          // O-20261218-1: la familia elige las palabras más importantes; esas
          // son las que se repiten hasta dominarlas.
          Builder(builder: (context) {
            final importante = store.eImportante(crianzaId, peza.en);
            final texto = importante
                ? (isGl ? 'Importante para nós' : 'Importante para nosotros')
                : (isGl ? 'Marcar como importante' : 'Marcar como importante');
            return Semantics(
              button: true,
              toggled: importante,
              label: '${peza.en}: $texto',
              child: Material(
                key: ValueKey('${prefixoBoton}_${peza.en}_importante'),
                color:
                    importante ? acento.withValues(alpha: 0.12) : Colors.white,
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
                    peza.en,
                    !importante,
                  ),
                  child: ConstrainedBox(
                    constraints: const BoxConstraints(minHeight: 48),
                    child: Padding(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 10,
                        vertical: 10,
                      ),
                      child: Row(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          Icon(
                            importante
                                ? Icons.star_rounded
                                : Icons.star_outline_rounded,
                            color: importante ? acento : AppTheme.textSecondary,
                            size: 22,
                          ),
                          const SizedBox(width: 8),
                          Flexible(
                            child: Text(
                              texto,
                              textAlign: TextAlign.center,
                              style: const TextStyle(
                                fontSize: 13.5,
                                fontWeight: FontWeight.w800,
                                color: AppTheme.textPrimary,
                              ),
                            ),
                          ),
                        ],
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
