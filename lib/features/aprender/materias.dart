/// O-20261226-3: las ocho materias de «Aprender xogando», en su orden. El
/// `area` es la del catálogo de actividades (`areasActividade`).
library;

import 'package:flutter/material.dart';

import '../../core/localization/localized_string.dart';

/// Los cursos de 0 a 3 años: escribir es movimiento, huella y garabato.
const Set<String> cursosSenLetras = {'curso_0_2', 'curso_2_3'};

class Materia {
  final String area;
  final IconData icono;
  final LocalizedString nome;

  /// La línea de la tarjeta cuando este mes aún no hay actividad.
  final LocalizedString linea;
  final LocalizedString? lineaSenLetras;

  const Materia({
    required this.area,
    required this.icono,
    required this.nome,
    required this.linea,
    this.lineaSenLetras,
  });

  LocalizedString lineaDo(String cursoId) =>
      cursosSenLetras.contains(cursoId) ? (lineaSenLetras ?? linea) : linea;
}

const List<Materia> materias = [
  Materia(
    area: 'lectura_fonologica',
    icono: Icons.abc_rounded,
    nome: LocalizedString(gl: 'Aprender a ler', es: 'Aprender a leer'),
    linea: LocalizedString(
      gl: 'Sons, rimas e contos.',
      es: 'Sonidos, rimas y cuentos.',
    ),
  ),
  Materia(
    area: 'escritura',
    icono: Icons.draw_rounded,
    nome: LocalizedString(
      gl: 'Aprender a escribir',
      es: 'Aprender a escribir',
    ),
    linea: LocalizedString(
      gl: 'Trazos, debuxos e primeiras marcas.',
      es: 'Trazos, dibujos y primeras marcas.',
    ),
    lineaSenLetras: LocalizedString(
      gl: 'Xesto, pegada e garabato.',
      es: 'Gesto, huella y garabato.',
    ),
  ),
  Materia(
    area: 'matematicas',
    icono: Icons.calculate_rounded,
    nome: LocalizedString(gl: 'Matemáticas', es: 'Matemáticas'),
    linea: LocalizedString(
      gl: 'Cantidades, formas e xogos de ordenar.',
      es: 'Cantidades, formas y juegos de ordenar.',
    ),
  ),
  Materia(
    area: 'steam_fenomenos',
    icono: Icons.cloud_rounded,
    nome: LocalizedString(
      gl: 'Ciencias e fenómenos naturais',
      es: 'Ciencias y fenómenos naturales',
    ),
    linea: LocalizedString(
      gl: 'Auga, aire, luz e moito asombro.',
      es: 'Agua, aire, luz y mucho asombro.',
    ),
  ),
  Materia(
    area: 'cuerpo_humano',
    icono: Icons.monitor_heart_rounded,
    nome: LocalizedString(gl: 'O corpo humano', es: 'El cuerpo humano'),
    linea: LocalizedString(
      gl: 'O que fai o noso corpo.',
      es: 'Lo que hace nuestro cuerpo.',
    ),
  ),
  Materia(
    area: 'astronomia',
    icono: Icons.rocket_launch_rounded,
    nome: LocalizedString(gl: 'Astronomía', es: 'Astronomía'),
    linea: LocalizedString(
      gl: 'O Sol, a Lúa e o ceo.',
      es: 'El Sol, la Luna y el cielo.',
    ),
  ),
  Materia(
    area: 'historia_universal',
    icono: Icons.castle_rounded,
    nome: LocalizedString(gl: 'Historia', es: 'Historia'),
    linea: LocalizedString(
      gl: 'Antes e agora, coma unha aventura.',
      es: 'Antes y ahora, como una aventura.',
    ),
  ),
  Materia(
    area: 'cultura_general',
    icono: Icons.public_rounded,
    nome: LocalizedString(gl: 'Cultura xeral', es: 'Cultura general'),
    linea: LocalizedString(
      gl: 'O mundo que nos rodea.',
      es: 'El mundo que nos rodea.',
    ),
  ),
];
