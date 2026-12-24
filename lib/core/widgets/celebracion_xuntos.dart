import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../brand/lua_valeria.dart';
import '../localization/app_language.dart';
import '../localization/localized_string.dart';
import '../theme/app_theme.dart';
import 'movimiento.dart';

/// O-20261222-3: el final se celebra entre los dos, la persona adulta y la
/// criatura. Lúa salta, cae confeti y propone un gesto para hacer juntos, uno
/// distinto cada día. No suena nada: la alegría la ponen ellos.
class CelebracionXuntos extends StatefulWidget {
  const CelebracionXuntos({
    super.key,
    required this.titular,
    required this.language,
    this.agora,
    this.confeti = true,
    this.child,
  });

  final String titular;
  final AppLanguage language;
  final DateTime? agora;

  /// Sin confeti cuando la pantalla ya pone el suyo.
  final bool confeti;

  /// O-20261224-1: lo que va entre el titular y el gesto (las imágenes
  /// encontradas). Sin él, la celebración es la de siempre.
  final Widget? child;

  static const asset = 'assets/content/premios/xestos_xuntos.json';
  static List<LocalizedString>? _xestos;

  static Future<List<LocalizedString>> _ler() async {
    final j = jsonDecode(await rootBundle.loadString(asset)) as Map;
    return _xestos = [
      for (final x in j['xestos'] as List)
        LocalizedString.fromJson((x as Map).cast<String, dynamic>()),
    ];
  }

  @override
  State<CelebracionXuntos> createState() => _CelebracionXuntosState();
}

class _CelebracionXuntosState extends State<CelebracionXuntos> {
  List<LocalizedString>? _x = CelebracionXuntos._xestos;

  @override
  void initState() {
    super.initState();
    if (_x == null) {
      CelebracionXuntos._ler().then((x) {
        if (mounted) setState(() => _x = x);
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final lang = widget.language;
    final x = _x;
    final dia = (widget.agora ?? DateTime.now()).weekday - 1;
    return ClipRRect(
      borderRadius: BorderRadius.circular(28),
      child: Stack(
        children: [
          Container(
            width: double.infinity,
            color: AppTheme.campoRosa,
            padding: const EdgeInsets.fromLTRB(20, 22, 20, 22),
            child: Column(
              children: [
                const _LuaContenta(),
                const SizedBox(height: 14),
                Text(
                  widget.titular,
                  textAlign: TextAlign.center,
                  style: const TextStyle(
                    fontFamily: AppTheme.fontTitulos,
                    fontSize: 24,
                    fontWeight: FontWeight.w600,
                    color: AppTheme.tinta,
                    height: 1.15,
                  ),
                ),
                if (widget.child != null) ...[
                  const SizedBox(height: 14),
                  widget.child!,
                ],
                if (x != null && x.isNotEmpty) ...[
                  const SizedBox(height: 14),
                  Container(
                    key: const Key('celebracion_xesto'),
                    padding: const EdgeInsets.symmetric(
                      horizontal: 18,
                      vertical: 12,
                    ),
                    decoration: BoxDecoration(
                      color: Colors.white,
                      borderRadius: BorderRadius.circular(24),
                    ),
                    child: Text(
                      x[dia % x.length].resolve(lang),
                      textAlign: TextAlign.center,
                      style: const TextStyle(
                        fontSize: 17,
                        fontWeight: FontWeight.w700,
                        color: AppTheme.tinta,
                        height: 1.3,
                      ),
                    ),
                  ),
                ],
              ],
            ),
          ),
          if (widget.confeti)
            const Positioned.fill(child: Confeti(cores: coresCelebracion)),
        ],
      ),
    );
  }
}

/// Lúa en su medallón turquesa, como en la web, con un salto al llegar.
class _LuaContenta extends StatelessWidget {
  const _LuaContenta();

  @override
  Widget build(BuildContext context) => const ExcludeSemantics(
        child: SaltoLua(
          alEntrar: true,
          child: MedallonLua(
            tam: 116,
            child: LuaValeria(ancho: 78, cara: CaraLua.love),
          ),
        ),
      );
}

/// El medallón de la web: Lúa sobre un disco turquesa con el borde blanco.
class MedallonLua extends StatelessWidget {
  const MedallonLua({
    super.key,
    required this.child,
    this.tam = 96,
    this.fondo = AppTheme.turquesa,
  });

  final Widget child;
  final double tam;
  final Color fondo;

  @override
  Widget build(BuildContext context) => Container(
        width: tam,
        height: tam,
        padding: EdgeInsets.all(tam * 0.13),
        decoration: BoxDecoration(
          color: fondo,
          shape: BoxShape.circle,
          border: Border.all(color: Colors.white, width: tam > 80 ? 5 : 3),
          boxShadow: AppTheme.shadowCard,
        ),
        child: FittedBox(child: child),
      );
}
