import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/localization/localized_string.dart';
import 'package:descubre_con_lua/features/leccions/widgets/lua_pregunta.dart';

/// El globo de Lúa con las preguntas de la escena (F-20261202-2: lo que se
/// toca se prueba tocándolo). Hoy no lo usa ninguna pantalla; Frank decide si
/// se borra. Mientras exista, sus dos botones hacen lo que dicen.
void main() {
  const preguntas = [
    PreguntaEscena(
      tipo: 'di',
      en: 'What month is it now?',
      significado:
          LocalizedString(gl: 'Que mes é agora?', es: '¿Qué mes es ahora?'),
      palabras: ['month'],
    ),
    PreguntaEscena(
      tipo: 'di',
      en: 'What season comes next?',
      significado:
          LocalizedString(gl: 'Que estación vén?', es: '¿Qué estación viene?'),
      palabras: ['season'],
    ),
  ];

  testWidgets('la flecha pasa a la pregunta siguiente y el globo suena',
      (tester) async {
    await tester.pumpWidget(
      const MediaQuery(
        data: MediaQueryData(disableAnimations: true),
        child: MaterialApp(
          home: Scaffold(
            body: LuaPregunta(
              lua: SizedBox(width: 40, height: 40),
              preguntas: preguntas,
              language: AppLanguage.es,
            ),
          ),
        ),
      ),
    );
    await tester.pump();
    expect(find.text('What month is it now?'), findsOneWidget);

    await tester.tap(find.byKey(const Key('lua_globo_seguinte')));
    await tester.pump(const Duration(milliseconds: 600));
    expect(find.text('What season comes next?'), findsWidgets);

    final soar = find.byKey(const Key('lua_globo_soar')).last;
    await tester.tap(soar);
    await tester.pump(const Duration(milliseconds: 600));
    expect(find.text('What season comes next?'), findsWidgets);
    expect(find.text('¿Qué estación viene?'), findsWidgets);
  });
}
