import 'dart:async';

import 'package:flutter/material.dart';

import '../../../core/audio/offline_audio_service.dart';
import '../../../core/audio/voice_id.dart';
import '../../../core/curriculum/escenas.dart';
import '../../../core/localization/app_language.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/movimiento.dart';

/// O-20261217-3: Lúa en las ruedas del camino, animada, hace las preguntas de
/// la escena de la semana una tras otra. Flota sin parar, salta a cada
/// pregunta nueva y de ella sale un globo con «Pregunta i de N», la frase
/// inglesa y su traducción. Tocar el globo hace sonar la pregunta; la flecha
/// pasa a la siguiente, y el globo cambia solo cada pocos segundos.
class LuaPregunta extends StatefulWidget {
  final Widget lua;
  final List<PreguntaEscena> preguntas;
  final AppLanguage language;
  final OfflineAudioService? audioService;

  const LuaPregunta({
    super.key,
    required this.lua,
    required this.preguntas,
    required this.language,
    this.audioService,
  });

  @override
  State<LuaPregunta> createState() => _LuaPreguntaState();
}

class _LuaPreguntaState extends State<LuaPregunta> {
  int _i = 0;
  int _salto = 0;
  Timer? _reloxo;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _reloxo ??= movimientoQuieto(context) || widget.preguntas.length < 2
        ? null
        : Timer.periodic(const Duration(seconds: 9), (_) => _seguinte());
  }

  @override
  void dispose() {
    _reloxo?.cancel();
    super.dispose();
  }

  void _seguinte() {
    if (!mounted || widget.preguntas.isEmpty) return;
    setState(() {
      _i = (_i + 1) % widget.preguntas.length;
      _salto++;
    });
  }

  Future<void> _soar() async {
    setState(() => _salto++);
    final servicio = widget.audioService;
    if (servicio == null || widget.preguntas.isEmpty) return;
    final en = widget.preguntas[_i].en;
    final bundle = DefaultAssetBundle.of(context);
    for (final ruta in voiceAssetCandidates(
        estiloIngles(en, paraNeno: true), en, AppLanguage.en)) {
      try {
        await bundle.load(ruta);
      } catch (_) {
        continue;
      }
      await servicio.playAsset(ruta);
      return;
    }
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final n = widget.preguntas.length;
    final q = n == 0 ? null : widget.preguntas[_i % n];
    return Column(
      key: const Key('lua_pregunta'),
      mainAxisSize: MainAxisSize.min,
      children: [
        Flotar(
          child: SaltoLua(disparo: _salto, child: widget.lua),
        ),
        if (q != null)
          AnimatedSwitcher(
            duration: const Duration(milliseconds: 320),
            transitionBuilder: (child, a) => FadeTransition(
              opacity: a,
              child: ScaleTransition(scale: a, child: child),
            ),
            child: _Globo(
              key: ValueKey('lua_globo_${_i % n}'),
              cabeceira: 'Pregunta ${_i % n + 1} de $n',
              en: q.en,
              traducion: q.significado.resolve(lang),
              onSoar: _soar,
              onSeguinte: n > 1 ? _seguinte : null,
            ),
          ),
      ],
    );
  }
}

class _Globo extends StatelessWidget {
  final String cabeceira;
  final String en;
  final String traducion;
  final VoidCallback onSoar;
  final VoidCallback? onSeguinte;

  const _Globo({
    super.key,
    required this.cabeceira,
    required this.en,
    required this.traducion,
    required this.onSoar,
    required this.onSeguinte,
  });

  @override
  Widget build(BuildContext context) {
    const verde = Color(0xFF1F7A3A);
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        const CustomPaint(size: Size(18, 9), painter: _Rabo(verde)),
        Container(
          width: 186,
          padding: const EdgeInsets.fromLTRB(10, 6, 4, 8),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(14),
            border: Border.all(color: verde, width: 2),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            mainAxisSize: MainAxisSize.min,
            children: [
              Row(
                children: [
                  Expanded(
                    child: Text(
                      cabeceira,
                      key: const Key('lua_globo_cabeceira'),
                      style: const TextStyle(
                        fontSize: 12,
                        fontWeight: FontWeight.w800,
                        color: verde,
                      ),
                    ),
                  ),
                  if (onSeguinte != null)
                    SizedBox(
                      width: 36,
                      height: 30,
                      child: IconButton(
                        key: const Key('lua_globo_seguinte'),
                        padding: EdgeInsets.zero,
                        iconSize: 24,
                        tooltip: cabeceira,
                        onPressed: onSeguinte,
                        icon: const Icon(Icons.arrow_forward_rounded,
                            color: verde),
                      ),
                    ),
                ],
              ),
              Semantics(
                button: true,
                label: en,
                child: GestureDetector(
                  key: const Key('lua_globo_soar'),
                  behavior: HitTestBehavior.opaque,
                  onTap: onSoar,
                  child: Padding(
                    padding: const EdgeInsets.only(right: 6),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            const Padding(
                              padding: EdgeInsets.only(top: 1, right: 4),
                              child: Icon(Icons.volume_up_rounded,
                                  size: 16, color: verde),
                            ),
                            Expanded(
                              child: Text(
                                en,
                                key: const Key('lua_globo_en'),
                                maxLines: 4,
                                overflow: TextOverflow.ellipsis,
                                style: const TextStyle(
                                  fontSize: 13,
                                  fontWeight: FontWeight.w800,
                                  color: AppTheme.textPrimary,
                                  height: 1.25,
                                ),
                              ),
                            ),
                          ],
                        ),
                        const SizedBox(height: 3),
                        Text(
                          traducion,
                          maxLines: 3,
                          overflow: TextOverflow.ellipsis,
                          style: const TextStyle(
                            fontSize: 12,
                            color: AppTheme.textSecondary,
                            height: 1.25,
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

class _Rabo extends CustomPainter {
  final Color cor;
  const _Rabo(this.cor);

  @override
  void paint(Canvas canvas, Size size) {
    final p = Path()
      ..moveTo(0, size.height + 1)
      ..lineTo(size.width / 2, 0)
      ..lineTo(size.width, size.height + 1)
      ..close();
    canvas.drawPath(p, Paint()..color = cor);
  }

  @override
  bool shouldRepaint(_Rabo old) => old.cor != cor;
}
