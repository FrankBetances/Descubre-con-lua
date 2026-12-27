import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:descubre_con_lua/core/curriculum/escenas.dart';
import 'package:descubre_con_lua/core/curriculum/planificador_franxas.dart';
import 'package:descubre_con_lua/core/localization/app_language.dart';
import 'package:descubre_con_lua/core/theme/app_theme.dart';
import 'package:descubre_con_lua/core/widgets/celebracion_xuntos.dart';
import 'package:descubre_con_lua/data/models/actividad_model.dart';
import 'package:descubre_con_lua/features/aprender/xogos/vista_xogo.dart';
import 'package:descubre_con_lua/features/familias/widgets/learn_duolingo.dart';
import 'package:descubre_con_lua/features/criancas/criancas_store.dart';
import 'package:descubre_con_lua/features/familias/portal_familias_screen.dart';
import 'package:descubre_con_lua/features/rutinas/views/franxa_screen.dart';

import '../../helpers/pasarela.dart';

/// O-20261226-2: por Hoy, en las cinco edades, cada franja se toca, abre su
/// contenido a la vista y al valorar queda marcada.
const idades = {
  'curso_0_2': 1,
  'curso_2_3': 2,
  'curso_3_4': 3,
  'curso_4_5': 4,
  'curso_5_6': 5,
};

/// Un martes de la semana que tiene el ejemplo de cada curso.
final datas = {
  'curso_0_2': DateTime(2026, 10, 6, 10),
  'curso_2_3': DateTime(2026, 10, 13, 10),
  'curso_3_4': DateTime(2026, 10, 6, 10),
  'curso_4_5': DateTime(2027, 3, 16, 10),
  'curso_5_6': DateTime(2026, 12, 1, 10),
};

void main() {
  final p = Pasarela();
  setUpAll(() async {
    await p.cargar();
    for (final c in idades.keys) {
      EscenasRepositorio.poner(
          c,
          EscenasCurso.fromJson(json.decode(
              File('assets/content/escenas/escenas_$c.json')
                  .readAsStringSync()) as Map<String, dynamic>));
      p.contenido.addActividades(
          c,
          CatalogoActividades.fromJson(
              json.decode(File(CatalogoActividades.ruta(c)).readAsStringSync())
                  as Map<String, dynamic>));
    }
  });
  tearDownAll(p.limpar);

  Finder chave(String k) => find.byKey(Key(k));

  Future<void> asentar(WidgetTester t) async {
    for (var i = 0; i < 4; i++) {
      await t.runAsync(
          () => Future<void>.delayed(const Duration(milliseconds: 40)));
      await t.pump(const Duration(milliseconds: 100));
    }
    await t.pumpAndSettle();
  }

  Future<void> tocar(WidgetTester t, Finder f) async {
    await t.ensureVisible(f);
    await t.pumpAndSettle();
    await t.tap(f);
    await asentar(t);
  }

  Future<void> valorar(WidgetTester t, int repeticion) async {
    await tocar(t, find.byKey(const ValueKey('rating_comprehension_4')));
    await tocar(t, find.byKey(ValueKey('rating_repetition_$repeticion')));
    await tocar(t, chave('rating_confirm'));
  }

  /// La tarjeta [k] lleva la marca de hecha.
  bool feita(WidgetTester t, String k) =>
      find
          .ancestor(of: find.byKey(Key(k)), matching: find.byType(Semantics))
          .evaluate()
          .isNotEmpty &&
      find
          .descendant(
              of: find.byKey(Key(k), skipOffstage: false),
              matching:
                  find.byIcon(Icons.check_circle_rounded, skipOffstage: false),
              skipOffstage: false)
          .evaluate()
          .isNotEmpty;

  Finder palabras() => find.byWidgetPredicate((w) =>
      w.key is ValueKey<String> &&
      (w.key! as ValueKey<String>).value.startsWith('franxa_palabra_'));

  for (final c in idades.keys) {
    for (final lang in AppLanguage.deInterfaz) {
      testWidgets('$c (${lang.code}), letra 1.6: las cinco franjas', (t) async {
        t.view.physicalSize = const Size(360, 740);
        t.view.devicePixelRatio = 1.0;
        t.platformDispatcher.textScaleFactorTestValue = 1.6;
        addTearDown(t.view.reset);
        addTearDown(t.platformDispatcher.clearTextScaleFactorTestValue);
        final store = CriancasStore.enMemoria([
          Crianza(
            id: 'c1',
            nome: 'Uxía',
            idade: idades[c]!,
            curso: c,
            rutinas: const ['vestirse', 'bano'],
          ),
        ]);
        final agora = datas[c]!;
        await t.pumpWidget(MaterialApp(
          theme: AppTheme.temaFamilias,
          home: PortalFamiliasScreen(
            repository: p.contenido,
            audioService: p.audio,
            currentLanguage: lang,
            onToggleLanguage: () {},
            premios: p.premios,
            calendario: p.store,
            criancas: store,
            agora: agora,
          ),
        ));
        await asentar(t);
        await Pasarela.abrirTarxeta(t, 'sesion');
        expect(chave('hoxe_micro_capsules_planner'), findsOneWidget);
        expect(t.takeException(), isNull);

        final ids = <Set<String>>[];
        for (final f in [
          Franxa.manana,
          Franxa.comida,
          Franxa.tarde,
          Franxa.banoNoche,
        ]) {
          final tarxeta = 'hoxe_franxa_${f.code}';
          expect(feita(t, tarxeta), isFalse);
          await tocar(t, chave(tarxeta));
          expect(find.byType(FranxaScreen), findsOneWidget);
          final ecra = t.widget<FranxaScreen>(find.byType(FranxaScreen));
          ids.add({for (final e in ecra.plan!.allEntries) e.word.id});
          expect(palabras(), findsNWidgets(2), reason: '$c ${f.code}');

          final vista = t.getRect(chave('franxa_list'));
          final primeiro = ecra.actividades.isEmpty
              ? palabras().first
              : chave(
                  'materia_actividade_${ecra.actividades.first.actividad.id}');
          final r = t.getRect(primeiro);
          expect(r.top, greaterThanOrEqualTo(vista.top - 1));
          expect(r.top, lessThan(vista.bottom));

          // En las cinco edades, cada momento del día trae su actividad.
          expect(ecra.actividades, isNotEmpty, reason: '$c ${f.code}');
          for (final a in ecra.actividades) {
            final act = a.actividad;
            expect(find.text(act.titulo.resolve(lang)), findsOneWidget);
            // O-20261227-1: al tocarla se juega, con dibujos y sin hojas de
            // texto; lo de la persona adulta, en el libro de arriba.
            await tocar(t, chave('materia_actividade_${act.id}'));
            expect(find.byType(LeccionDuolingoScreen), findsOneWidget);
            expect(
                find.text(act.xogo.first.frase.resolve(lang)), findsOneWidget);
            expect(find.byType(VistaXogo), findsOneWidget);
            await t.tap(chave('leccion_adulto'));
            await asentar(t);
            expect(find.text(act.guionAdulto.resolve(lang)), findsOneWidget);
            expect(find.text(act.porQuePasa.resolve(lang)), findsOneWidget);
            // Lo que se le dice se escucha: el altavoz se ve, no solo existe.
            expect(t.getSize(chave('actividade_voz_${act.id}')).height,
                greaterThan(20),
                reason: act.id);
            await t.ensureVisible(chave('actividade_ingles_${act.id}'));
            await t.pumpAndSettle();
            await t.tap(chave('actividade_ingles_${act.id}'));
            await asentar(t);
            expect(find.text(act.titulo.en), findsOneWidget);
            expect(find.text(act.guionAdulto.en), findsOneWidget);
            expect(find.text(act.variacion.texto.en), findsOneWidget);
            await t.ensureVisible(chave('actividade_volver_${act.id}'));
            await t.pumpAndSettle();
            await t.tap(chave('actividade_volver_${act.id}'));
            await asentar(t);
            expect(find.text(act.titulo.resolve(lang)), findsOneWidget);
            expect(find.text(act.titulo.en), findsNothing);
            await t.tap(chave('boton_atras').last);
            await asentar(t);
            await t.tap(chave('leccion_pechar'));
            await asentar(t);
            expect(find.byType(FranxaScreen), findsOneWidget);
          }

          if (f == Franxa.comida) {
            await tocar(t, chave('hoxe_capsula_2_rutina'));
            expect(chave('step_greeting_steam'), findsOneWidget);
            Navigator.of(t.element(chave('step_greeting_steam'))).pop();
            await asentar(t);
          }
          if (f == Franxa.banoNoche) {
            await tocar(t, chave('hoxe_capsula_3_conto'));
            expect(chave('step_greeting_steam'), findsOneWidget);
            Navigator.of(t.element(chave('step_greeting_steam'))).pop();
            await asentar(t);
          }

          await valorar(t, f == Franxa.manana ? 4 : 2);
          expect(find.byType(CelebracionXuntos), findsOneWidget);
          final titular = t
              .widget<CelebracionXuntos>(find.byType(CelebracionXuntos))
              .titular;
          expect(
              titular,
              contains(ecra.actividades.isEmpty
                  ? ': '
                  : ecra.actividades.first.actividad.titulo.resolve(lang)));
          expect(t.takeException(), isNull);
          await t.ensureVisible(chave('franxa_volver'));
          await t.pumpAndSettle();
          await t.tap(chave('franxa_volver'));
          await asentar(t);
          expect(find.byType(FranxaScreen), findsNothing);
          expect(feita(t, tarxeta), isTrue, reason: tarxeta);
        }

        // Las mismas palabras en todas las franjas del día.
        for (final x in ids) {
          expect(x, ids.first);
        }

        await tocar(t, chave('hoxe_capsula_1_tpr'));
        expect(chave('step_greeting_steam'), findsOneWidget);
        final rolo = find
            .descendant(
                of: chave('micro_capsule_session_list'),
                matching: find.byType(Scrollable))
            .first;
        await t.scrollUntilVisible(chave('capsule_finish_now'), 200,
            scrollable: rolo);
        await tocar(t, chave('capsule_finish_now'));
        final rolo2 = find
            .descendant(
                of: chave('micro_capsule_session_list'),
                matching: find.byType(Scrollable))
            .first;
        await t.scrollUntilVisible(chave('rating_confirm'), 200,
            scrollable: rolo2);
        await valorar(t, 2);
        await t.scrollUntilVisible(chave('capsule_rating_done'), 200,
            scrollable: rolo2);
        await tocar(t, chave('capsule_rating_done'));
        expect(feita(t, 'hoxe_capsula_1_tpr'), isTrue);

        final rexistro = store.repeticionDe('c1');
        expect(rexistro.sesion, 1, reason: 'un día es una sesión');
        expect(rexistro.hoxe!.franxas, Franxa.values.toSet());
        for (final w in rexistro.palabras.values) {
          expect(w.sessionsSeen, 1);
          expect(w.exposureCount, lessThanOrEqualTo(4));
        }
        expect(t.takeException(), isNull);
      });
    }
  }
}
