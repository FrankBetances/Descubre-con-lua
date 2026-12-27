import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/localization/localized_string.dart';
import '../../../core/navigation/ruta_lua.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/cabecera.dart';
import '../../../core/widgets/mosaico_tarxetas.dart';
import '../../../data/models/actividad_model.dart';
import '../../../data/repositories/content_repository.dart';
import '../materias.dart';
import 'materia_screen.dart';

const LocalizedString nomeAprender =
    LocalizedString(gl: 'Aprender xogando', es: 'Aprender jugando');

/// O-20261226-3: las ocho tarjetas, una por materia.
class AprenderXogandoScreen extends StatefulWidget {
  final ContentRepository repository;
  final String cursoId;

  /// El mes del calendario que usa «Hoxe».
  final int mes;
  final AppLanguage language;
  final ValueChanged<AppLanguage>? onLanguageChanged;
  final OfflineAudioService? audioService;

  const AprenderXogandoScreen({
    super.key,
    required this.repository,
    required this.cursoId,
    required this.mes,
    required this.language,
    this.onLanguageChanged,
    this.audioService,
  });

  @override
  State<AprenderXogandoScreen> createState() => _AprenderXogandoScreenState();
}

class _AprenderXogandoScreenState extends State<AprenderXogandoScreen> {
  late AppLanguage _language = widget.language;
  late CatalogoActividades? _catalogo =
      widget.repository.actividadesSync(widget.cursoId);

  @override
  void initState() {
    super.initState();
    if (_catalogo == null) {
      widget.repository.loadActividades(widget.cursoId).then((c) {
        if (mounted && c != null) setState(() => _catalogo = c);
      });
    }
  }

  void _cambiarLingua(AppLanguage lang) {
    setState(() => _language = lang);
    widget.onLanguageChanged?.call(lang);
  }

  /// Lo de este mes: su dibujo y su título van en la tarjeta.
  Actividad? _desteMes(Materia m) {
    for (final a in _catalogo?.daArea(m.area) ?? const <Actividad>[]) {
      if (a.mes == widget.mes) return a;
    }
    return null;
  }

  /// El título de lo de este mes o, si no lo hay, qué se hace en la materia.
  String _linea(Materia m) =>
      _desteMes(m)?.titulo.resolve(_language) ??
      m.lineaDo(widget.cursoId).resolve(_language);

  void _abrir(Materia m) {
    Navigator.of(context).push(
      RutaLua(
        de: context,
        builder: (_) => MateriaScreen(
          materia: m,
          repository: widget.repository,
          cursoId: widget.cursoId,
          mes: widget.mes,
          language: _language,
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
        titulo: nomeAprender.resolve(_language),
        language: _language,
        onLanguageChanged: _cambiarLingua,
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          key: const Key('aprender_list'),
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 28),
          child: MosaicoTarxetas(
            tarxetas: [
              for (final m in materias)
                TarxetaHoxe(
                  id: 'materia_${m.area}',
                  icono: m.icono,
                  titulo: m.nome.resolve(_language),
                  linea: _linea(m),
                  lamina: _desteMes(m)?.lamina?.clave,
                  onTap: () => _abrir(m),
                ),
            ],
          ),
        ),
      ),
    );
  }
}
