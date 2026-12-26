import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../data/models/actividad_model.dart';
import '../../../data/repositories/content_repository.dart';
import '../../juega/widgets/aula_ciclo_panel.dart' show nomeDoMes;
import '../../lectura/views/aprender_a_ler_screen.dart';
import '../materias.dart';
import 'actividade_screen.dart';

/// O-20261226-3: una materia para la edad del niño. Arriba, lo de este mes;
/// debajo, lo de los otros meses, de septiembre a junio.
class MateriaScreen extends StatefulWidget {
  final Materia materia;
  final ContentRepository repository;
  final String cursoId;
  final int mes;
  final AppLanguage language;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final OfflineAudioService? audioService;

  const MateriaScreen({
    super.key,
    required this.materia,
    required this.repository,
    required this.cursoId,
    required this.mes,
    required this.language,
    this.onLanguageChanged,
    this.audioService,
  });

  @override
  State<MateriaScreen> createState() => _MateriaScreenState();
}

class _MateriaScreenState extends State<MateriaScreen> {
  late AppLanguage _language = widget.language;
  late final Future<CatalogoActividades?> _catalogo =
      widget.repository.loadActividades(widget.cursoId);

  void _cambiarLingua(AppLanguage lang) {
    setState(() => _language = lang);
    widget.onLanguageChanged?.call(lang);
  }

  void _abrir(Actividad a) {
    Navigator.of(context).push(
      RutaLua(
        de: context,
        builder: (_) => ActividadeScreen(
          titulo: widget.materia.nome,
          actividade: a,
          language: _language,
          onLanguageChanged: _cambiarLingua,
          audioService: widget.audioService,
        ),
      ),
    );
  }

  void _abrirAprenderALer() {
    Navigator.of(context).push(
      RutaLua(
        de: context,
        builder: (_) => AprenderALerScreen(
          repository: widget.repository,
          initialLanguage: _language,
          onLanguageChanged: _cambiarLingua,
          audioService: widget.audioService,
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: AppTheme.pageBg,
      appBar: Cabecera(
        titulo: widget.materia.nome.resolve(_language),
        language: _language,
        onLanguageChanged: _cambiarLingua,
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          key: const Key('materia_list'),
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 28),
          child: FutureBuilder<CatalogoActividades?>(
            future: _catalogo,
            initialData: widget.repository.actividadesSync(widget.cursoId),
            builder: (context, snap) {
              final catalogo = snap.data;
              if (catalogo == null &&
                  snap.connectionState != ConnectionState.done) {
                return _cargando();
              }
              return _contido(
                catalogo?.daArea(widget.materia.area) ?? const <Actividad>[],
              );
            },
          ),
        ),
      ),
    );
  }

  Widget _cargando() => Padding(
        key: const Key('materia_cargando'),
        padding: const EdgeInsets.only(top: 40),
        child: Column(
          children: [
            const CircularProgressIndicator(),
            const SizedBox(height: 14),
            Text(
              _language == AppLanguage.gl
                  ? 'Preparando as actividades…'
                  : 'Preparando las actividades…',
              textAlign: TextAlign.center,
            ),
          ],
        ),
      );

  Widget _contido(List<Actividad> todas) {
    final gl = _language == AppLanguage.gl;
    final desteMes = [
      for (final a in todas)
        if (a.mes == widget.mes) a,
    ];
    final outras = [
      for (final a in todas)
        if (a.mes != widget.mes) a,
    ];
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        for (final a in desteMes) ...[
          _FilaActividade(
            actividade: a,
            language: _language,
            desteMes: true,
            onTap: () => _abrir(a),
          ),
          const SizedBox(height: 10),
        ],
        if (todas.isEmpty)
          _Aviso(
            key: const Key('materia_baleira'),
            texto: gl
                ? 'Aquí aínda non hai actividades. Mentres tanto, podedes xogar con outra tarxeta.'
                : 'Aquí todavía no hay actividades. Mientras tanto, podéis jugar con otra tarjeta.',
          )
        else if (desteMes.isEmpty)
          _Aviso(
            key: const Key('materia_sen_mes'),
            texto: gl
                ? 'Este mes aínda non ten actividade propia. Escollede unha doutro mes.'
                : 'Este mes todavía no tiene actividad propia. Elegid una de otro mes.',
          ),
        if (widget.materia.area == 'lectura_fonologica') ...[
          const SizedBox(height: 4),
          OutlinedButton.icon(
            key: const Key('materia_aprender_a_ler'),
            onPressed: _abrirAprenderALer,
            style: OutlinedButton.styleFrom(
              foregroundColor: context.acento,
              side: BorderSide(color: context.acento),
              padding: const EdgeInsets.all(14),
              minimumSize: const Size(double.infinity, AppTheme.touchMin),
            ),
            icon: const Icon(Icons.menu_book_rounded),
            label: Text(
              gl
                  ? 'Letras, sons e rimas para xogar'
                  : 'Letras, sonidos y rimas para jugar',
              textAlign: TextAlign.center,
              style: const TextStyle(fontWeight: FontWeight.w800),
            ),
          ),
        ],
        if (outras.isNotEmpty) ...[
          const SizedBox(height: 18),
          Text(
            gl ? 'Os outros meses' : 'Los otros meses',
            style: const TextStyle(
              fontFamily: AppTheme.fontTitulos,
              fontSize: 18,
              fontWeight: FontWeight.w800,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 10),
          for (final a in outras) ...[
            _FilaActividade(
              actividade: a,
              language: _language,
              onTap: () => _abrir(a),
            ),
            const SizedBox(height: 10),
          ],
        ],
      ],
    );
  }
}

class _Aviso extends StatelessWidget {
  final String texto;
  const _Aviso({super.key, required this.texto});

  @override
  Widget build(BuildContext context) => Container(
        margin: const EdgeInsets.only(bottom: 10),
        padding: const EdgeInsets.all(16),
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(AppTheme.radiusCard),
          border: Border.all(color: AppTheme.border),
        ),
        child: Text(
          texto,
          style: const TextStyle(
            fontSize: 15,
            color: AppTheme.textSecondary,
            height: 1.4,
          ),
        ),
      );
}

/// Una actividad de la lista: el mes y el título. La de este mes, destacada.
class _FilaActividade extends StatelessWidget {
  final Actividad actividade;
  final AppLanguage language;
  final bool desteMes;
  final VoidCallback onTap;

  const _FilaActividade({
    required this.actividade,
    required this.language,
    required this.onTap,
    this.desteMes = false,
  });

  @override
  Widget build(BuildContext context) {
    final mes = nomeDoMes[actividade.mes]?.resolve(language) ?? '';
    final rotulo = desteMes ? 'Este mes · $mes' : mes;
    final acento = context.acento;
    final idade = actividade.edadMeses;
    return Material(
      color: desteMes ? context.acentoTint : Colors.white,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(AppTheme.radiusCard),
        side: BorderSide(
          color: desteMes ? acento : AppTheme.border,
          width: desteMes ? 2 : 1,
        ),
      ),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        key: Key('materia_actividade_${actividade.id}'),
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Row(
            children: [
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      rotulo,
                      style: TextStyle(
                        fontSize: 13,
                        fontWeight: FontWeight.w800,
                        color: desteMes ? AppTheme.textPrimary : acento,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      actividade.titulo.resolve(language),
                      style: TextStyle(
                        fontFamily: AppTheme.fontTitulos,
                        fontSize: desteMes ? 21 : 17,
                        fontWeight: FontWeight.w700,
                        color: AppTheme.textPrimary,
                        height: 1.2,
                      ),
                    ),
                    if (idade != null) ...[
                      const SizedBox(height: 4),
                      Text(
                        idadeEnMeses(idade),
                        style: const TextStyle(
                          fontSize: 13.5,
                          color: AppTheme.textSecondary,
                        ),
                      ),
                    ],
                  ],
                ),
              ),
              const SizedBox(width: 8),
              Icon(Icons.arrow_forward_rounded, color: acento),
            ],
          ),
        ),
      ),
    );
  }
}
