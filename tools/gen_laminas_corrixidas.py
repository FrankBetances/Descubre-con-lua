#!/usr/bin/env python3
"""F-20261225-7: láminas redibujadas porque no enseñaban su palabra (una regla de
medir para «norma», flechas y marcas para «debajo», «antes» o «porque») o porque
dos palabras de la misma semana llevaban el mismo dibujo (verdura y brócoli).

Cada una se redibuja en SU clave, con lo que cuenta la escena de su semana. Las
escribe tools/gen_laminas_claras.py, que las suma a las suyas; el freno es
tools/check_palabra_xesto_lamina.py."""

from __future__ import annotations

import math

from gen_laminas_claras import (CEO, CREMA, TINTA, amorodo, cabeza, casa, cesta, corazon, flecha, man_dedo, nube,
                                ollo, onda, pelo_curto, sol)
from gen_laminas_claras import persoa as depe
from gen_laminas_palabras import E, F, L, P, PEL, PELB, R, tubo
from gen_laminas_sentidos import fondo, suelo
from laminas_gesto import estrela, persoa as perfil

MADEIRA = ("#d6a15e", "#92400e")
VERM, AZUL, VERDE, LARAN, MORADO = (("#ef4444", "#991b1b"), ("#3b82f6", "#1e3a8a"), ("#22c55e", "#15803d"),
                                    ("#f59e0b", "#b45309"), ("#a855f7", "#6b21a8"))
PE = [[(-4, 22)], [(5, 22)]]
ANDA = [[(6, 12), (8, 22)], [(-6, 12), (-8, 22)]]


def dentro(y=80):
    return fondo(CREMA) + suelo(y, *MADEIRA)


def fora(y=78):
    return fondo(CEO) + suelo(y)


def visto(x, y, s=1.0, cor="#16a34a"):
    return [L(f"M{x - 7 * s} {y} L{x - 2 * s} {y + 6 * s} L{x + 8 * s} {y - 7 * s}", cor, 4 * s)]


def man(x, y, s=1.0, n=5, manga=AZUL):
    """Una mano abierta de frente, con n dedos levantados."""
    o = tubo([(x, y + 16 * s), (x, y + 34 * s)], *manga, 13 * s)
    for i, (dx, dy) in enumerate(((-9, -15), (-3, -19), (3, -19), (9, -15))):
        if i < min(n, 4):
            o += tubo([(x + dx * .8 * s, y), (x + dx * s, y + dy * s)], PEL, PELB, 5 * s)
    if n >= 5:
        o += tubo([(x + 8 * s, y + 6 * s), (x + 17 * s, y - 3 * s)], PEL, PELB, 5 * s)
    o.append(R(x - 11 * s, y - 4 * s, 22 * s, 20 * s, 8 * s, PEL, PELB, 2.5))
    return o


def globo_fala(x, y, w, h, rabo):
    rx, ry = rabo
    return [P([(x + (rx - x) * .25 - 6, y + h * .3), (x + (rx - x) * .25 + 6, y + h * .3), (rx, ry)], "#ffffff", "#475569", 2.5),
            E(x, y, w, h, "#ffffff", "#475569", 2.5), E(x, y, w - 2, h - 2, "#ffffff")]


def globo_pensa(x, y, w, h, desde):
    dx, dy = desde
    return [E(dx, dy, 2.5, 2.5, "#ffffff", "#64748b", 2), E((dx + x) / 2, (dy + y + h) / 2, 4, 4, "#ffffff", "#64748b", 2),
            E(x, y, w, h, "#ffffff", "#64748b", 2.5)]


def maza(x, y, r=9, cor="#ef4444"):
    return [E(x, y, r, r, cor, "#991b1b", 2), L(f"M{x} {y - r + 1} L{x + 2} {y - r - 5}", "#78350f", 2.5),
            E(x + 6, y - r - 3, 4, 2.4, "#22c55e", "#15803d", 1)]


def arbore(x, chan, s=1.0, mazas=()):
    o = tubo([(x, chan), (x, chan - 28 * s)], "#92400e", "#451a03", 8 * s)
    o += [E(x, chan - 44 * s, 24 * s, 21 * s, "#22c55e", "#15803d", 2.5)]
    for dx, dy in mazas:
        o.append(E(x + dx * s, chan + (dy - 44) * s, 4 * s, 4 * s, "#ef4444", "#991b1b", 1.5))
    return o


def balon(x, y, r=11):
    return [E(x, y, r, r, *VERM, 2.5), L(f"M{x - r} {y} Q{x} {y - r * .6} {x + r} {y}", "#ffffff", 2.5)]


def osiño(x, y, s=1.0):
    o = [E(x + k * 9 * s, y - 9 * s, 4.5 * s, 4.5 * s, "#b45309", "#78350f", 2) for k in (-1, 1)]
    o += [E(x, y + 13 * s, 11 * s, 11 * s, "#b45309", "#78350f", 2.5), E(x, y, 12 * s, 11 * s, "#d97706", "#78350f", 2.5)]
    o += ollo(x - 4 * s, y - 2 * s, 1.6 * s) + ollo(x + 4 * s, y - 2 * s, 1.6 * s)
    o.append(E(x, y + 4 * s, 2.4 * s, 1.8 * s, TINTA))
    return o


def can(x, y, s=1.0, cor="#d97706"):
    o = [E(x + 4 * s, y + 16 * s, 17 * s, 13 * s, cor, "#78350f", 2.5)]
    o += tubo([(x + 19 * s, y + 12 * s), (x + 27 * s, y + 1 * s)], cor, "#78350f", 4 * s)
    for k in (-6, 12):
        o += tubo([(x + k * s, y + 24 * s), (x + k * s, y + 32 * s)], cor, "#78350f", 5 * s)
    o.append(E(x - 9 * s, y, 13 * s, 12 * s, cor, "#78350f", 2.5))
    for k in (-1, 1):
        o.append(E(x - 9 * s + k * 12 * s, y + 1 * s, 4 * s, 9 * s, "#78350f"))
    o += ollo(x - 13 * s, y - 2 * s, 1.8 * s) + ollo(x - 5 * s, y - 2 * s, 1.8 * s)
    o.append(E(x - 9 * s, y + 5 * s, 3 * s, 2.2 * s, TINTA))
    return o


def billete(x, y):
    return [R(x - 18, y - 10, 36, 20, 2, "#86efac", "#15803d", 2), E(x, y, 6, 6, "#dcfce7", "#15803d", 2)]


def moeda(x, y, r=7):
    return [E(x, y, r, r, "#fbbf24", "#b45309", 2), E(x, y, r * .55, r * .55, None, "#b45309", 1.3)]


def folla_calendario(x, y, w, h, filas, cols):
    o = [R(x, y, w, h, 4, "#ffffff", "#475569", 2.5), R(x, y, w, 14, 4, *VERM, 2)]
    return o


# ── Normas, saúdos e escola ────────────────────────────────────────────────
def norma():
    """Las normas de clase en un cartel: mano arriba, silencio y juntos."""
    o = fondo(CREMA) + suelo(90, *MADEIRA) + [R(6, 5, 148, 80, 5, "#ffffff", "#1e3a8a", 3.5)]
    for x, c in ((31, "#dbeafe"), (80, "#fce7f3"), (129, "#dcfce7")):
        o.append(R(x - 21, 12, 42, 50, 5, c, "#64748b", 2))
    o += man(31, 34, .72)
    o += cabeza(80, 38, 15, "nino", boca=False)
    o += tubo([(80, 60), (80, 45)], PEL, PELB, 5)
    o += cabeza(119, 32, 8, "nino") + cabeza(139, 32, 8, "nino", "#1f2937")
    o += tubo([(115, 48), (143, 48)], PEL, PELB, 5)
    for x in (31, 80, 129):
        o += visto(x, 73, 1)
    return o


def man_arriba():
    """Un niño sentado levanta la mano y espera."""
    o = dentro(82)
    o += tubo([(92, 44), (106, 12)], PEL, PELB, 8)
    o.append(E(107, 11, 7, 7, PEL, PELB, 2.5))
    o.append(R(60, 50, 40, 34, 10, *AZUL, 3))
    o += cabeza(80, 34, 17, "nino")
    o.append(R(34, 70, 92, 9, 2, "#d97706", "#78350f", 2.5))
    o += tubo([(44, 80), (44, 98)], "#d97706", "#78350f", 5) + tubo([(116, 80), (116, 98)], "#d97706", "#78350f", 5)
    return o


def nome():
    """Un niño con su tarjeta de nombre y su cara en ella."""
    o = dentro(90)
    o.append(R(46, 52, 68, 50, 16, *VERDE, 3))
    o += cabeza(80, 29, 20, "nino")
    o.append(L("M62 52 L74 64 M98 52 L86 64", "#1e3a8a", 2.5))
    o.append(R(58, 63, 44, 26, 3, "#ffffff", "#1e3a8a", 3))
    o += cabeza(69, 77, 6, "nino")
    o.append(L("M80 72 Q83 68 86 72 T92 72 T97 72 M80 81 L96 81", "#1e3a8a", 2.5))
    return o


def nenos():
    """Tres niños que juegan juntos."""
    o = fora(80)
    o += depe(34, 92, 66, "nino", VERM) + depe(80, 92, 66, "nino", LARAN, "#1f2937") + depe(126, 92, 66, "nino", AZUL, "#b45309")
    o += balon(57, 86, 8)
    return o


def ola_man():
    """Un niño que dice hola con la mano."""
    o = dentro(90)
    o.append(R(40, 54, 52, 48, 14, *VERM, 3))
    o += tubo([(88, 64), (108, 42)], PEL, PELB, 8)
    o += man(113, 28, .85)[4:]
    o.append(L("M133 14 Q142 24 136 36 M144 10 Q154 24 147 40", "#1e3a8a", 3))
    o += cabeza(66, 32, 20, "nino")
    return o


def ata_logo():
    """Una niña se va con su mochila y dice adiós."""
    o = fora(80)
    o += casa(10, 82, 42, 32)
    o += perfil(104, 34, [[(-14, -8), (-22, -22)], [(6, 16)]], ANDA, MORADO, "#5a3a1a", mira=1, r=11, alt=1.1)
    o.append(R(80, 44, 17, 22, 6, *LARAN, 2.5))
    o.append(L("M68 14 Q62 20 66 28 M60 12 Q52 20 58 32", "#1e3a8a", 2.5))
    o += flecha((128, 66), (152, 66), "#15803d", 5)
    return o


# ── Onde está ──────────────────────────────────────────────────────────────
def mesa(x, y, w, h):
    return [R(x, y, w, 8, 2, "#d97706", "#78350f", 2.5)] + tubo([(x + 8, y + 9), (x + 8, y + h)], "#d97706", "#78350f", 5) \
        + tubo([(x + w - 8, y + 9), (x + w - 8, y + h)], "#d97706", "#78350f", 5)


def debaixo():
    o = dentro(86) + mesa(26, 32, 108, 60)
    return o + balon(80, 76, 15)


def detras():
    """Un niño asoma por detrás de un árbol."""
    o = fora(80)
    o.append(E(101, 40, 14, 14, PEL, PELB, 2.5))
    o.append(pelo_curto(101, 38, 14, "#5a3a1a"))
    o += ollo(106, 41, 2.2) + ollo(112, 41, 1.8)
    o.append(L("M103 47 Q107 51 111 47", "#9a3412", 2))
    o.append(R(84, 54, 30, 28, 8, *VERM, 2.5))
    o += tubo([(104, 82), (104, 92)], "#475569", "#1e293b", 7)
    o.append(R(58, 30, 36, 60, 5, "#92400e", "#451a03", 3))
    o.append(E(72, 18, 42, 22, "#22c55e", "#15803d", 3))
    o.append(E(92, 58, 5, 4, PEL, PELB, 2))
    return o


def ao_lado():
    """Un gato sentado al lado de una caja."""
    o = dentro(84)
    o.append(R(16, 42, 58, 48, 3, "#d97706", "#78350f", 3))
    o.append(L("M16 58 L74 58 M45 42 L45 58", "#78350f", 2.5))
    o.append(E(110, 74, 19, 18, "#6b7280", "#1f2937", 3))
    o += tubo([(126, 84), (143, 78), (142, 62)], "#6b7280", "#1f2937", 5)
    for k in (-1, 1):
        o.append(P([(110 + k * 15, 42), (110 + k * 16, 22), (110 + k * 4, 32)], "#6b7280", "#1f2937", 2.5))
    o.append(E(110, 46, 18, 15, "#6b7280", "#1f2937", 3))
    o += [E(103, 45, 3, 3.4, "#fef08a", TINTA, 1.5), E(117, 45, 3, 3.4, "#fef08a", TINTA, 1.5), E(110, 51, 2.4, 1.8, "#f472b6")]
    return o


def arriba_escaleira():
    """Un niño sube las escaleras hacia la planta de arriba."""
    o = fondo(CREMA)
    for i in range(6):
        o.append(R(20 + i * 20, 88 - i * 12, 142 - i * 20, 14 + i * 12, 0, "#d6a15e", "#92400e", 2))
    o += perfil(74, 16, [[(12, 2), (20, -4)], [(-8, 14)]], [[(10, 6), (12, 14)], [(-6, 12), (-8, 20)]], VERM, "#5a3a1a", r=10)
    o += flecha((16, 62), (52, 30), "#1e3a8a", 5)
    return o


def ao_outro_lado():
    """Un perro al otro lado de la carretera."""
    o = fondo("#86c96a")
    o.append(R(-4, 32, 168, 40, 0, "#475569", "#1f2937", 2.5))
    for x in range(2, 150, 28):
        o.append(R(x, 50, 16, 4, 0, "#ffffff"))
    o += can(80, 6, .62)
    o += perfil(40, 66, [[(12, -6), (18, -16)], [(-6, 12)]], [[(-3, 10)], [(4, 10)]], VERM, "#5a3a1a", r=10, alt=.6)
    o += flecha((104, 88), (104, 36), "#fde047", 6)
    return o


def estranxeiro():
    """Un avión que va de un lado a otro del mundo."""
    o = fondo("#dbeafe")
    o.append(E(80, 62, 34, 34, "#38bdf8", "#0369a1", 3))
    o.append(F("M56 44 C66 34 80 40 76 52 C72 62 60 66 54 58 Z", *VERDE, 1.5))
    o.append(F("M86 62 C98 54 110 62 104 76 C98 86 88 82 84 74 Z", *VERDE, 1.5))
    o.append(L("M22 56 C46 9 114 9 138 56", "#64748b", 2.5))
    for x in (20, 140):
        o += [P([(x, 74), (x - 8, 58), (x + 8, 58)], *VERM, 2), E(x, 55, 9, 9, *VERM, 2), E(x, 55, 3.5, 3.5, "#ffffff")]
    o.append(P([(92, 19), (88, 29), (81, 27), (83, 20), (72, 17), (68, 22), (64, 20), (66, 13), (63, 8), (68, 7), (73, 12),
                (84, 13), (84, 5), (90, 5), (94, 14), (104, 17), (105, 21)], "#f8fafc", "#1e3a8a", 2.5))
    return o


def beira_rio():
    """La orilla del río, con un niño que mira el agua."""
    o = fondo(CEO) + suelo(44)
    o.append(F("M160 44 C120 50 96 60 74 100 L164 100 L164 44 Z", "#38bdf8", "#0369a1", 3))
    o.append(F("M150 44 C112 49 86 60 62 100 L76 100 C98 62 122 51 164 46 Z", "#fde68a", "#a16207", 2.5))
    o.append(L("M112 74 Q118 70 124 74 T136 74 M126 88 Q132 84 138 88 T150 88", "#e0f2fe", 3))
    o += depe(38, 88, 58, "nino", VERM)
    o += flecha((86, 28), (82, 74), "#dc2626", 6)
    return o


# ── Tempo, orde e cantidade ────────────────────────────────────────────────
def mans(x, sucias):
    o = []
    for k in (-1, 1):
        o += man(x + k * 15, 42, .82, manga=VERM)
    if sucias:
        for dx, dy, r in ((-18, 46, 4), (-11, 40, 3), (-20, 30, 2.6), (12, 44, 4.5), (20, 48, 3), (17, 30, 2.6)):
            o.append(E(x + dx, dy, r, r, "#78350f"))
    else:
        for dx, dy in ((-32, 20), (0, 14), (32, 20)):
            o += estrela(x + dx, dy, 5)
    return o


def antes():
    """Antes de lavarse: las manos sucias, delante del grifo."""
    o = [R(0, 0, 160, 100, 0, CREMA), R(80, 0, 80, 100, 0, "#e2e8f0")]
    o += mans(40, True)
    o += [R(3, 3, 74, 94, 6, None, "#dc2626", 5)]
    o += _limpas_pequenas(121)
    return o


def _limpas_pequenas(x):
    o = tubo([(x - 22, 24), (x, 24), (x, 36)], "#cbd5e1", "#64748b", 7)
    o += [L(f"M{x} 42 L{x} 60", "#94a3b8", 5), F(f"M{x - 28} 66 L{x + 28} 66 Q{x + 22} 86 {x} 86 Q{x - 22} 86 {x - 28} 66 Z",
                                                  "#f1f5f9", "#94a3b8", 3)]
    return o


def despois():
    """Después de lavarse: las manos limpias."""
    o = [R(0, 0, 80, 100, 0, "#e2e8f0"), R(80, 0, 80, 100, 0, "#e0f2fe")]
    o += _limpas_pequenas(41)
    o += mans(120, False)
    o += [R(83, 3, 74, 94, 6, None, "#16a34a", 5)]
    return o


def sucio():
    """Unos calcetines y unas manos con barro."""
    o = dentro(88)
    o += man(42, 40, 1.15, manga=VERM)
    for x, y, r in ((36, 40, 5), (47, 47, 6), (31, 26, 3), (45, 24, 3), (55, 40, 3)):
        o.append(E(x, y, r, r * .9, "#78350f"))
    o.append(F("M98 14 L124 14 L124 52 C138 58 142 74 128 78 L104 78 C96 76 98 62 98 52 Z", "#f8fafc", "#475569", 3))
    o.append(L("M98 23 L124 23", "#3b82f6", 5))
    for x, y, rx, ry in ((108, 40, 7, 6), (120, 62, 8, 6), (106, 68, 5, 5), (133, 70, 5, 4)):
        o.append(E(x, y, rx, ry, "#78350f"))
    return o


def pasado():
    """El pueblo de antes: un carro de caballos en una foto vieja."""
    o = fondo("#78350f")
    o.append(R(10, 8, 140, 84, 2, "#fde9c8", "#451a03", 3))
    o += [R(18, 66, 124, 18, 0, "#d6b27c")]
    o += casa(92, 68, 36, 26, "#e8cf9f", "#a1743c")
    o += [E(43, 52, 15, 9, "#92683a", "#451a03", 2.5), E(26, 40, 7, 6, "#92683a", "#451a03", 2.5)]
    o += tubo([(32, 48), (28, 42)], "#92683a", "#451a03", 6)
    for x in (34, 40, 50, 55):
        o += tubo([(x, 60), (x, 74)], "#92683a", "#451a03", 2.5)
    o.append(L("M56 52 L72 56", "#451a03", 2.5))
    o.append(P([(68, 48), (96, 48), (92, 62), (72, 62)], "#a1743c", "#451a03", 2.5))
    for x in (74, 91):
        o += [E(x, 70, 7, 7, None, "#451a03", 2.5), L(f"M{x - 7} 70 L{x + 7} 70 M{x} 63 L{x} 77", "#451a03", 1.5)]
    return o


def poucos():
    """Un árbol con dos manzanas al lado de uno con muchas."""
    o = fora(84) + arbore(46, 90, 1.25, ((-8, 2), (9, -4)))
    o += arbore(122, 88, .8, ((-14, 0), (-7, 8), (0, -10), (8, 6), (14, -2), (-8, -8), (1, 2), (8, -8)))
    o.append(R(8, 4, 76, 92, 8, None, "#dc2626", 4))
    return o


def moitos():
    """Un árbol lleno de manzanas al lado de uno con dos."""
    o = fora(84)
    o += arbore(110, 90, 1.25, ((-15, 0), (-9, 9), (-1, -13), (7, 9), (15, 1), (-10, -8), (-2, 0), (8, -8), (1, 11), (15, -8)))
    o += arbore(34, 88, .8, ((-8, 2), (9, -4)))
    o.append(R(72, 4, 78, 92, 8, None, "#dc2626", 4))
    return o


def idade():
    """Un niño con cinco velas y cinco dedos."""
    o = dentro(86)
    o.append(R(24, 56, 46, 44, 12, *AZUL, 3))
    o += cabeza(47, 34, 18, "nino")
    o += man(88, 36, .95, manga=AZUL)
    o.append(R(108, 62, 44, 26, 4, "#fbcfe8", "#9d174d", 2.5))
    o.append(L("M109 72 Q115 78 120 72 T130 72 T140 72 T151 72", "#ffffff", 4))
    for i in range(5):
        x = 114 + i * 8
        o += [R(x - 1.5, 48, 3.4, 14, 1, "#38bdf8", "#1e3a8a", 1), E(x, 43, 2.4, 4, "#fbbf24", "#b45309", 1)]
    return o


def semana():
    """Siete días en fila, uno marcado."""
    o = dentro(82)
    cores = ("#ef4444", "#f59e0b", "#fde047", "#22c55e", "#38bdf8", "#3b82f6", "#a855f7")
    for i, c in enumerate(cores):
        x = 7 + i * 21
        o += [R(x, 30, 19, 40, 3, "#ffffff", "#475569", 2), R(x, 30, 19, 12, 3, c, "#475569", 2),
              E(x + 9.5, 56, 5.5, 5.5, c, "#475569", 1.5)]
    o.append(L("M10 20 L150 20 M10 14 L10 26 M150 14 L150 26", "#1e3a8a", 3))
    return o


def seguinte():
    """Una serie: después del círculo rojo viene el azul."""
    o = dentro(82)
    for i, c in enumerate((VERM, AZUL, VERM)):
        o.append(E(22 + i * 36, 48, 14, 14, *c, 3))
    o.append(R(114, 30, 38, 36, 6, "#ffffff", "#16a34a", 4))
    o.append(E(133, 48, 13, 13, *AZUL, 3))
    o += flecha((94, 16), (132, 16), "#16a34a", 6)
    return o


def futuro():
    """Un niño se imagina de mayor, de astronauta."""
    o = dentro(88)
    o += depe(34, 94, 60, "nino", VERM)
    o += globo_pensa(104, 42, 48, 37, (52, 38))
    o += [R(88, 50, 32, 26, 9, "#f1f5f9", "#475569", 2.5), E(104, 36, 18, 18, "#e2e8f0", "#475569", 3),
          E(104, 37, 13, 12, PEL, PELB, 2)]
    o += ollo(99, 36, 1.8) + ollo(109, 36, 1.8)
    o += [L("M100 42 Q104 45 108 42", "#9a3412", 2), R(94, 58, 7, 5, 1, *VERM, 1.2), R(106, 58, 7, 5, 1, *AZUL, 1.2)]
    return o + estrela(72, 30, 6) + estrela(136, 30, 6)


# ── Accións e xeitos ───────────────────────────────────────────────────────
def lambon_corre(x, cor, y=34):
    return perfil(x, y, [[(12, 4), (20, -4)], [(-10, 8), (-18, 14)]], [[(10, 8), (14, 20)], [(-8, 12), (-16, 16)]],
                  cor, "#5a3a1a", r=11, alt=1.1)


def raios(x, y):
    return [L(f"M{x} {y} L{x + 26} {y} M{x - 6} {y + 12} L{x + 20} {y + 12} M{x} {y + 24} L{x + 26} {y + 24}", "#1e3a8a", 4)]


def rapido():
    """Una liebre que corre mucho."""
    o = fora(74) + raios(12, 40)
    o += [E(86, 58, 27, 14, "#d6a15e", "#78350f", 3), E(118, 46, 13, 11, "#d6a15e", "#78350f", 3)]
    for dx in (0, 7):
        o.append(E(106 - dx, 32 - dx * .4, 4, 13, "#d6a15e", "#78350f", 2.5))
    o += ollo(121, 44, 2.4) + [E(60, 52, 6, 6, "#ffffff", "#78350f", 2), E(130, 48, 2, 2, "#9d174d")]
    o += tubo([(104, 66), (128, 76)], "#d6a15e", "#78350f", 5) + tubo([(68, 66), (46, 78)], "#d6a15e", "#78350f", 5)
    return o


def rapidamente():
    """Un niño lanza la pelota muy rápido."""
    o = fora(80)
    o += perfil(38, 34, [[(14, -2), (26, -8)], [(-10, 8), (-14, 16)]], [[(8, 12), (14, 22)], [(-8, 12), (-14, 20)]],
                VERDE, "#5a3a1a", r=11, alt=1.1)
    return o + raios(82, 24) + balon(132, 36, 14)


def perder():
    """Dos en la meta: uno llega primero y el otro, que pierde, sonríe."""
    o = fora(80)
    o += perfil(112, 34, [[(10, -10), (12, -22)], [(-10, -10), (-12, -22)]], ANDA, AZUL, "#1f2937", r=10, alt=1.05)
    o.append(L("M134 14 L134 84", "#475569", 3))
    for i in range(3):
        for j in range(3):
            o.append(R(134 + i * 7, 14 + j * 7, 7, 7, 0, "#1f2937" if (i + j) % 2 else "#ffffff"))
    o.append(R(134, 14, 21, 21, 0, None, "#1f2937", 1.5))
    o += perfil(44, 36, [[(10, 4), (16, -4)], [(-10, 4), (-16, -4)]], PE, VERM, "#5a3a1a", r=11, alt=1.1)
    o.append(R(18, 10, 54, 84, 8, None, "#dc2626", 3.5))
    return o


def con_coidado():
    """Un niño lleva despacio un vaso lleno en una bandeja."""
    o = dentro(84)
    o += perfil(52, 30, [[(14, 10), (30, 10)], [(12, 12), (30, 12)]], [[(5, 24)], [(-6, 24)]], AZUL, "#5a3a1a", r=12, alt=1.2)
    o.append(R(78, 56, 44, 5, 2, "#d97706", "#78350f", 2))
    o.append(P([(90, 32), (112, 32), (109, 55), (93, 55)], "#bae6fd", "#1e3a8a", 2.5))
    o.append(P([(91, 36), (111, 36), (109, 54), (93, 54)], "#38bdf8"))
    o.append(L("M60 92 L70 92 M80 92 L90 92 M100 92 L110 92", "#ffffff", 3))
    return o


def tose():
    """Un niño tose tapándose con el brazo."""
    o = fondo(CREMA)
    o.append(R(40, 62, 60, 43, 14, *AZUL, 3))
    o += cabeza(74, 36, 24, "nino", boca=False)
    o += tubo([(48, 76), (66, 56), (102, 54)], *AZUL, 14)
    o.append(E(108, 53, 8, 8, PEL, PELB, 2.5))
    o.append(L("M112 34 L124 28 M116 42 L132 42 M112 24 L120 14", "#64748b", 3.5))
    return o


def intenta():
    """Un niño vuelve a levantar una torre de bloques que se cayó."""
    o = dentro(84)
    o += perfil(42, 34, [[(14, 2), (30, 0)], [(-8, 14)]], PE, VERM, "#5a3a1a", r=12, alt=1.15)
    for y, c in ((68, AZUL), (50, LARAN)):
        o.append(R(76, y, 22, 17, 2, *c, 2.5))
    o.append(R(75, 28, 22, 17, 2, *VERDE, 2.5))
    o.append(R(118, 72, 22, 17, 2, *MORADO, 2.5))
    o += flecha((128, 62), (104, 36), "#1e3a8a", 5)
    return o


def elixe():
    """Un niño elige una manzana entre dos frutas."""
    o = dentro(82)
    o += maza(50, 38, 20)
    o += [F("M96 26 C98 60 126 66 146 44 C130 50 112 44 106 24 Z", "#fde047", "#a16207", 3)]
    o += man_dedo((52, 56), (84, 100), AZUL)
    o.append(E(50, 36, 30, 30, None, "#16a34a", 4))
    return o


def decide():
    """Un niño piensa entre la pelota y el oso."""
    o = dentro(90)
    o.append(R(58, 66, 44, 40, 12, *VERDE, 3))
    o += cabeza(80, 47, 18, "nino")
    o += tubo([(94, 82), (92, 64)], PEL, PELB, 6)
    o += globo_pensa(30, 32, 26, 24, (58, 50)) + globo_pensa(130, 32, 26, 24, (102, 50))
    return o + balon(30, 32, 13) + osiño(130, 26, .85)


def de_acordo():
    """Dos niños dicen que sí a la vez con el pulgar."""
    o = dentro(90)
    for x, k, c, p in ((44, 1, VERM, "#5a3a1a"), (116, -1, AZUL, "#1f2937")):
        o.append(R(x - 20, 56, 40, 46, 12, *c, 3))
        o += cabeza(x, 36, 17, "nino", p)
        o += tubo([(x + k * 16, 76), (x + k * 26, 66)], PEL, PELB, 7)
        o += [E(x + k * 28, 62, 7, 6, PEL, PELB, 2.5)] + tubo([(x + k * 27, 58), (x + k * 27, 47)], PEL, PELB, 5)
    return o + visto(80, 22, 1.6)


def resposta():
    """Un amigo pregunta y otro da la respuesta."""
    o = dentro(90)
    o += depe(28, 96, 58, "nino", VERM) + depe(132, 96, 58, "nino", AZUL, "#1f2937")
    o += globo_fala(50, 22, 24, 17, (34, 42)) + globo_fala(110, 22, 24, 17, (126, 42))
    o.append(L("M44 17 Q50 8 55 16 Q56 21 50 24 L50 27", "#dc2626", 3.5))
    o.append(E(50, 32, 2, 2, "#dc2626"))
    return o + visto(110, 22, 1.3)


def lembra():
    """Un niño recuerda el día de la playa."""
    o = dentro(90)
    o.append(R(16, 66, 44, 40, 12, *LARAN, 3))
    o += cabeza(38, 46, 18, "nino")
    o += tubo([(54, 80), (54, 48)], PEL, PELB, 6)
    o += globo_pensa(108, 40, 46, 34, (62, 34))
    o += [F("M68 48 Q88 42 108 48 T148 48 C142 64 128 72 108 72 C88 72 74 64 68 48 Z", "#38bdf8", "#0369a1", 2)]
    o += [P([(92, 48), (124, 48), (118, 58), (98, 58)], *VERM, 2), L("M108 48 L108 20", "#78350f", 3),
          P([(110, 22), (126, 44), (110, 44)], "#ffffff", "#475569", 2), E(80, 26, 6, 6, "#fbbf24", "#b45309", 2)]
    return o


def reunion():
    """Los niños sentados en círculo, con uno que habla."""
    o = dentro(26)
    o.append(E(80, 66, 62, 28, "#fca5a5", "#991b1b", 3))
    o.append(E(80, 66, 44, 18, "#fecaca"))
    for x, y, c, p in ((48, 34, VERM, "#5a3a1a"), (80, 26, AZUL, "#1f2937"), (112, 34, VERDE, "#b45309"),
                       (24, 62, LARAN, "#1f2937"), (136, 62, MORADO, "#5a3a1a")):
        o += [R(x - 12, y + 9, 24, 19, 8, *c, 2.5)] + cabeza(x, y, 11, "nino", p)
    for x, c, p in ((58, "#5a3a1a", AZUL), (102, "#1f2937", VERM)):
        o += [E(x, 72, 11, 11, c, "#111827", 2), R(x - 13, 82, 26, 18, 8, *p, 2.5)]
    return o


def explica():
    """Una niña explica un dibujo a sus amigos."""
    o = dentro(88)
    o += [R(62, 8, 62, 46, 3, "#ffffff", "#475569", 3)] + casa(78, 46, 26, 16)
    o += depe(34, 94, 68, "nino", MORADO) + tubo([(44, 58), (72, 38)], PEL, PELB, 5)
    for x, c, p in ((92, VERM, "#5a3a1a"), (130, AZUL, "#1f2937")):
        o += [R(x - 14, 82, 28, 24, 8, *c, 2.5), E(x, 72, 12, 12, p, "#111827", 2.5)]
    return o


def erro():
    """Un niño con un gorro del revés y un zapato en la mano."""
    o = dentro(90)
    o.append(R(54, 62, 52, 44, 14, *AZUL, 3))
    o += cabeza(80, 46, 19, "nino", boca=False)
    o.append(E(80, 56, 4, 4, "#9a3412", "#7f1d1d", 1.5))
    # un zapato en la cabeza: el error que hace gracia
    o.append(F("M56 8 L78 8 L80 16 C92 17 104 19 105 28 L56 28 Z", *VERM, 3))
    o.append(L("M56 28 L105 28", "#ffffff", 4))
    o += tubo([(100, 76), (118, 58)], PEL, PELB, 7) + tubo([(60, 76), (42, 58)], PEL, PELB, 7)
    o.append(L("M122 30 L132 24 M126 40 L138 40 M38 30 L28 24 M34 40 L22 40", "#f59e0b", 3))
    return o


def porque():
    """Llueve, y por eso el niño lleva paraguas."""
    o = fora(82)
    o += nube(38, 26, 26, 15) + [L("M24 46 L20 56 M38 48 L34 58 M52 46 L48 56", "#0284c7", 4)]
    o += flecha((62, 58), (88, 58), "#dc2626", 7)
    o += depe(124, 96, 58, "nino", VERDE)
    o += [L("M140 74 L140 20", "#78350f", 3), F("M98 34 C102 6 150 6 154 34 Q147 28 140 34 Q133 28 126 34 Q119 28 112 34 Q105 28 98 34 Z", *VERM, 3)]
    return o


def opinion():
    """A uno le gusta más la manzana y a otro, el plátano."""
    o = dentro(92)
    o += depe(30, 98, 54, "nino", VERM) + depe(130, 98, 54, "nino", AZUL, "#1f2937")
    o += globo_fala(50, 24, 27, 20, (36, 46)) + globo_fala(110, 24, 27, 20, (124, 46))
    o += maza(42, 27, 9) + corazon(61, 24, .5)
    o += [F("M94 16 C95 32 108 36 117 28 C108 30 101 26 99 15 Z", "#fde047", "#a16207", 2)] + corazon(123, 24, .5)
    return o


def outro():
    """Dos zapatos: uno puesto y el otro, señalado."""
    o = dentro(74)
    for x in (18, 84):
        o += [F(f"M{x} 34 L{x + 20} 34 L{x + 24} 46 C{x + 38} 48 {x + 50} 52 {x + 50} 64 L{x} 64 Z", *VERM, 3),
              L(f"M{x} 65 L{x + 50} 65", "#ffffff", 5), L(f"M{x + 22} 44 L{x + 32} 42", "#ffffff", 2.5)]
    o += man_dedo((112, 38), (140, 4), VERDE)
    o.append(R(76, 26, 68, 48, 8, None, "#16a34a", 3.5))
    return o


def eu_so():
    """Un niño se lava la cara él solo delante del lavabo."""
    o = fondo(CREMA)
    o += [R(96, 6, 48, 44, 6, "#bae6fd", "#1e3a8a", 3), R(84, 66, 76, 12, 3, "#ffffff", "#64748b", 3), R(108, 78, 26, 26, 2, "#f1f5f9", "#64748b", 2.5)]
    o += tubo([(120, 64), (120, 54), (108, 54)], "#cbd5e1", "#64748b", 5) + [L("M106 59 L106 65", "#0284c7", 4)]
    o.append(R(28, 60, 48, 46, 13, *VERDE, 3))
    o += cabeza(52, 38, 20, "nino")
    for k in (-1, 1):
        o += tubo([(52 + k * 24, 72), (52 + k * 19, 50)], PEL, PELB, 7)
        o.append(E(52 + k * 15, 45, 6, 7, PEL, PELB, 2))
    for x, y in ((28, 28), (78, 30), (80, 46)):
        o.append(E(x, y, 3, 4, "#38bdf8", "#0284c7", 1.5))
    return o


def xogan_xuntos():
    """Dos amigos se pasan la pelota."""
    o = fora(80)
    o += depe(34, 92, 68, "nino", VERM) + depe(126, 92, 68, "nino", AZUL, "#1f2937")
    o += tubo([(44, 56), (60, 48)], PEL, PELB, 5) + tubo([(116, 56), (100, 48)], PEL, PELB, 5)
    return o + balon(80, 42, 13)


def importante():
    """Un diploma con un sello: un papel importante."""
    o = dentro(84)
    o += [R(28, 10, 104, 66, 3, "#fffbeb", "#b45309", 4), R(35, 17, 90, 52, 1, None, "#f59e0b", 1.8)]
    o.append(L("M50 30 L110 30 M44 42 L116 42 M44 52 L92 52", "#64748b", 3.5))
    o += [P([(100, 66), (96, 90), (106, 82), (110, 66)], *VERM, 2), P([(112, 66), (118, 90), (108, 82), (104, 66)], *VERM, 2)]
    return o + [E(107, 61, 12, 12, "#fbbf24", "#b45309", 3)] + estrela(107, 61, 7, "#fef9c3")


def vestirse():
    """Una niña se pone su vestido azul de lunares."""
    o = dentro(90)
    o += tubo([(70, 80), (69, 95)], PEL, PELB, 7) + tubo([(90, 80), (91, 95)], PEL, PELB, 7)
    o += tubo([(66, 48), (44, 24)], *AZUL, 14) + tubo([(94, 48), (116, 24)], *AZUL, 14)
    o += [E(41, 20, 6, 6, PEL, PELB, 2.5), E(119, 20, 6, 6, PEL, PELB, 2.5)]
    o += cabeza(80, 29, 15, "muller", "#7c2d12")
    o.append(P([(64, 43), (96, 43), (96, 58), (114, 84), (46, 84), (64, 58)], *AZUL, 3))
    o.append(E(80, 43, 11, 4, PEL, "#1e3a8a", 2))
    for x, y in ((72, 54), (88, 54), (64, 66), (80, 64), (96, 66), (56, 78), (72, 77), (88, 77), (104, 78)):
        o.append(E(x, y, 3, 3, "#ffffff"))
    return o


# ── Cousas ─────────────────────────────────────────────────────────────────
def pau():
    """Un palo del parque."""
    o = fora(66)
    o += tubo([(24, 78), (62, 60), (100, 52), (138, 30)], "#92400e", "#451a03", 11)
    o += tubo([(92, 54), (108, 76)], "#92400e", "#451a03", 6) + tubo([(58, 61), (52, 40)], "#92400e", "#451a03", 6)
    o.append(L("M36 71 L50 65 M74 57 L88 54 M112 45 L124 38", "#d97706", 2))
    o.append(E(50, 34, 8, 5, *VERDE, 2))
    return o


def posto():
    """Un niño con el gorro puesto."""
    o = fondo(CEO)
    o.append(R(46, 70, 68, 35, 16, *AZUL, 3))
    o += cabeza(80, 50, 25, "nino")
    o.append(F("M52 42 C52 4 108 4 108 42 Z", *VERM, 3))
    o.append(R(49, 34, 62, 13, 6, "#fef2f2", "#991b1b", 3))
    o.append(E(80, 9, 8, 8, "#fef2f2", "#991b1b", 2.5))
    o += flecha((134, 10), (112, 26), "#1e3a8a", 5)
    return o


def almofada():
    o = fondo("#dbeafe")
    o += [R(-6, 62, 172, 44, 6, "#93c5fd", "#1e3a8a", 3)]
    o.append(F("M26 24 Q80 34 134 24 Q144 20 140 32 Q134 52 140 70 Q144 82 132 78 Q80 70 28 78 Q16 82 20 70 Q26 52 20 32 Q16 20 26 24 Z",
               "#ffffff", "#64748b", 3.5))
    o.append(L("M58 44 Q80 54 102 44 M66 56 Q80 62 94 56", "#cbd5e1", 3))
    return o


def noz():
    o = fora(72)
    o += [E(54, 52, 30, 27, "#b7793f", "#5b3413", 3.5), L("M54 26 Q50 52 54 78", "#5b3413", 3),
          L("M36 38 Q44 46 36 54 M34 62 Q42 60 44 70 M72 38 Q64 46 72 54 M74 62 Q66 60 64 70", "#5b3413", 2.5)]
    o += [E(118, 58, 25, 22, "#b7793f", "#5b3413", 3.5), E(118, 58, 19, 16, "#f3d9b1", "#5b3413", 2)]
    o.append(F("M118 46 C104 42 100 56 106 60 C102 68 112 74 118 68 C124 74 134 68 130 60 C136 56 132 42 118 46 Z", "#d6a15e", "#78350f", 2.5))
    o.append(L("M118 46 L118 69", "#78350f", 2))
    return o


def ourizo_castaña():
    """El erizo verde, abierto, con la castaña dentro."""
    o = fora(80)
    pts = []
    for i in range(44):
        a = i * 2 * math.pi / 44
        r = 1.0 if i % 2 else .8
        pts.append((round(80 + 50 * r * math.cos(a), 1), round(52 + 42 * r * math.sin(a), 1)))
    o.append(P(pts, "#84cc16", "#3f6212", 2.5))
    o.append(E(80, 53, 26, 21, "#fef9c3", "#3f6212", 2.5))
    o.append(F("M80 34 C98 38 102 58 94 68 Q80 74 66 68 C58 58 62 38 80 34 Z", "#92400e", "#451a03", 3))
    o.append(E(80, 66, 11, 4, "#d6a15e"))
    return o


def ovella():
    """Una oveja grande con mucha lana."""
    o = fora(74)
    for x in (60, 74, 100, 112):
        o += tubo([(x, 72), (x, 90)], "#475569", "#1f2937", 5)
    bolas = ((56, 52, 16), (70, 38, 16), (90, 36, 16), (108, 44, 16), (112, 58, 15), (94, 66, 15), (72, 66, 15))
    for x, y, r in bolas:
        o.append(E(x, y, r, r, "#f8fafc", "#64748b", 3))
    o.append(E(86, 52, 30, 20, "#f8fafc"))
    o += [E(40, 46, 13, 16, "#475569", "#1f2937", 2.5), E(26, 42, 7, 4, "#475569", "#1f2937", 2), E(54, 42, 7, 4, "#475569", "#1f2937", 2),
          E(40, 32, 11, 7, "#f8fafc", "#64748b", 2.5)]
    for x in (35, 45):
        o += [E(x, 45, 3.2, 3.6, "#ffffff"), E(x, 46, 1.8, 2.2, "#111827")]
    o.append(L("M36 55 Q40 58 44 55", "#f8fafc", 2))
    return o


def retumba():
    """Un tambor grande que retumba."""
    o = dentro(84)
    o += [R(46, 42, 68, 40, 4, *VERM, 3), E(80, 82, 34, 9, *VERM, 3), L("M48 46 L62 82 L76 48 L90 84 L104 48 L112 80", "#fde68a", 2.5),
          E(80, 42, 34, 11, "#fef3c7", "#78350f", 3)]
    o += tubo([(104, 8), (88, 38)], "#d97706", "#78350f", 4) + [E(87, 39, 5, 5, "#fef3c7", "#78350f", 2)]
    for k in (-1, 1):
        for d in (44, 54, 64):
            o.append(L(f"M{80 + k * d} {62 - (d - 34) * .6} Q{80 + k * (d + 8)} 62 {80 + k * d} {62 + (d - 34) * .6}", "#1e3a8a", 3))
    return o


def mascota():
    """Un niño acaricia a su perro."""
    o = dentro(86)
    o += can(108, 46, 1.25)
    o.append(R(18, 56, 40, 46, 12, *AZUL, 3))
    o += cabeza(38, 34, 18, "nino")
    o += tubo([(54, 66), (76, 40), (92, 30)], PEL, PELB, 7)
    return o + corazon(70, 16, .8)


def actuar():
    """Una niña con corona hace de reina en el escenario."""
    o = fondo("#fde68a") + suelo(84, "#b45309", "#78350f")
    o += depe(80, 94, 74, "nino", MORADO, saia=True)
    o += tubo([(90, 52), (116, 34)], PEL, PELB, 5)
    o.append(P([(68, 23), (66, 8), (73, 14), (80, 4), (87, 14), (94, 8), (92, 23)], "#fbbf24", "#b45309", 2.5))
    for x in (-4, 130):
        o.append(R(x, -4, 34, 92, 4, *VERM, 3))
        o.append(L(f"M{x + 11} 0 L{x + 11} 86 M{x + 22} 0 L{x + 22} 86", "#991b1b", 2.5))
    return o


def teatro():
    """Un teatro: el telón, el escenario y el público."""
    o = fondo("#1e293b")
    o += [R(18, 8, 124, 62, 2, "#fde68a", "#b45309", 4), R(18, 60, 124, 12, 0, "#b45309", "#78350f", 2.5)]
    o += [F("M20 10 L62 10 Q58 40 28 60 L20 60 Z", *VERM, 3), F("M140 10 L98 10 Q102 40 132 60 L140 60 Z", *VERM, 3)]
    o.append(F("M18 6 L142 6 L142 18 Q131 26 121 18 Q111 26 101 18 Q90 26 80 18 Q70 26 59 18 Q49 26 39 18 Q28 26 18 18 Z", *VERM, 2.5))
    for x, c in ((26, "#5a3a1a"), (62, "#1f2937"), (98, "#b45309"), (134, "#5a3a1a")):
        o += [R(x - 13, 92, 26, 14, 6, "#3b82f6", "#1e3a8a", 2), E(x, 84, 11, 11, c, "#0f172a", 2)]
    return o


def verduras():
    """Tres verduras: zanahoria, guisantes y pepino."""
    o = dentro(78)
    o += [F("M18 44 C30 34 44 40 44 52 C40 66 30 80 22 88 C16 76 12 56 18 44 Z", "#f97316", "#9a3412", 3),
          L("M20 56 L30 54 M22 68 L31 66", "#9a3412", 2), L("M30 38 L24 18 M32 38 L36 16 M34 40 L48 24", "#16a34a", 5)]
    o += [F("M56 60 Q80 20 108 36 Q100 70 56 60 Z", "#4ade80", "#15803d", 3)]
    for x, y in ((71, 53), (81, 47), (91, 42)):
        o.append(E(x, y, 6, 6, "#86efac", "#15803d", 2))
    o += tubo([(112, 80), (146, 46)], "#16a34a", "#14532d", 16) + [L("M116 74 L120 70 M126 64 L130 60 M136 54 L140 50", "#bbf7d0", 2.5)]
    return o


def diñeiro():
    o = dentro(84)
    for x, y in ((52, 34), (58, 44)):
        o += [R(x - 36, y - 18, 72, 36, 3, "#86efac", "#15803d", 3), E(x, y, 11, 11, "#dcfce7", "#15803d", 2.5)]
    for x, n in ((108, 5), (130, 3)):
        for i in range(n):
            o.append(E(x, 78 - i * 8, 12, 6, "#fbbf24", "#b45309", 2.5))
    return o + moeda(66, 74, 9) + moeda(86, 78, 9)


def dentista():
    """El dentista mira los dientes de un niño."""
    o = fondo("#e0f2fe") + suelo(90, "#cbd5e1", "#64748b")
    o += [R(12, 60, 78, 18, 7, *AZUL, 3), R(6, 34, 20, 40, 8, *AZUL, 3), R(28, 56, 44, 20, 9, *VERM, 2.5)]
    o += cabeza(42, 40, 18, "nino", boca=False)
    o += [E(46, 49, 7, 6, "#7f1d1d", "#9a3412", 2), R(42, 44, 8, 4, 1, "#ffffff")]
    o.append(R(98, 56, 46, 48, 12, "#ffffff", "#64748b", 3))
    o += cabeza(120, 34, 17, "home", "#1f2937", boca=False)
    o.append(R(108, 37, 24, 13, 5, "#a7f3d0", "#0f766e", 2))
    o += tubo([(102, 68), (78, 58)], PEL, PELB, 6) + [L("M76 57 L58 50", "#64748b", 3), E(56, 49, 4, 4, "#ffffff", "#64748b", 2)]
    return o


def personaxe():
    """Un personaje de cuento: un dragón que sale del libro."""
    o = dentro(88)
    o += [P([(20, 66), (80, 74), (80, 96), (20, 88)], "#ffffff", "#1e3a8a", 3), P([(140, 66), (80, 74), (80, 96), (140, 88)], "#ffffff", "#1e3a8a", 3)]
    o += tubo([(80, 76), (74, 58), (86, 44)], *VERDE, 18)
    o += [P([(70, 60), (40, 40), (52, 66)], "#86efac", "#15803d", 2.5), P([(94, 54), (126, 36), (112, 64)], "#86efac", "#15803d", 2.5)]
    o += [E(88, 30, 20, 16, *VERDE, 3), E(103, 36, 11, 8, "#4ade80", "#15803d", 2.5)]
    for x in (76, 88):
        o.append(P([(x, 18), (x + 3, 6), (x + 9, 15)], "#fde047", "#a16207", 2))
    o += ollo(91, 27, 3.4) + [E(107, 34, 1.5, 1.5, TINTA), L("M98 42 Q105 44 110 40", "#14532d", 2)]
    return o


def educado():
    """Un niño se quita el sombrero para saludar."""
    o = dentro(90)
    o.append(R(52, 62, 52, 44, 14, *AZUL, 3))
    o += cabeza(78, 42, 20, "nino")
    o += tubo([(100, 74), (120, 50), (118, 30)], PEL, PELB, 7)
    o += [E(116, 24, 27, 6, "#d97706", "#78350f", 3), R(101, 4, 30, 20, 6, "#d97706", "#78350f", 3), R(101, 15, 30, 6, 0, *VERM, 1)]
    o.append(E(118, 29, 6, 5, PEL, PELB, 2))
    return o


def grazas_moitas():
    """Un niño abraza un regalo y da las gracias."""
    o = dentro(90)
    o.append(R(50, 60, 60, 46, 14, *MORADO, 3))
    o += cabeza(80, 36, 20, "nino")
    o += [R(62, 64, 36, 28, 3, *VERM, 3), L("M80 64 L80 92 M62 76 L98 76", "#fde047", 4)]
    o += tubo([(54, 74), (66, 88)], PEL, PELB, 7) + tubo([(106, 74), (94, 88)], PEL, PELB, 7)
    return o + corazon(28, 30, 1.1) + corazon(134, 24, 1.3) + corazon(142, 56, .8)


def campo():
    """Un campo verde y grande con surcos."""
    o = fondo(CEO) + [F("M-4 48 Q40 34 80 42 T164 38 L164 104 L-4 104 Z", "#86c96a", "#3f7d2e", 3)]
    for a, b in ((70, -4), (76, 34), (82, 78), (88, 124), (94, 164)):
        o.append(L(f"M{a} 44 L{b} 102", "#4d9a3a", 4))
    o += sol(134, 18, 11)
    for x in (18, 30):
        o += arbore(x, 48, .5)
    return o


def ximnasio():
    """Un gimnasio: colchoneta, espalderas y pesas."""
    o = dentro(70)
    o += [R(10, 8, 40, 60, 2, None, "#92400e", 4)] + [L(f"M10 {y} L50 {y}", "#92400e", 4) for y in (20, 32, 44, 56)]
    o += [R(62, 74, 88, 14, 3, *AZUL, 3)]
    o += tubo([(92, 50), (128, 50)], "#94a3b8", "#475569", 4)
    for x in (88, 132):
        o.append(R(x - 5, 36, 10, 28, 3, "#334155", "#0f172a", 2.5))
    o += [L("M76 4 L76 24 M104 4 L104 24", "#64748b", 3), E(76, 30, 6, 6, None, "#dc2626", 4), E(104, 30, 6, 6, None, "#dc2626", 4)]
    return o


def nadan_xuntos():
    """Tres delfines que nadan juntos."""
    o = fondo("#38bdf8") + [R(0, 0, 160, 22, 0, CEO), onda(22, "#38bdf8", "#0284c7")]
    for x, y, s in ((42, 44, .85), (106, 48, .95), (66, 78, .85)):
        o.append(F(f"M{x - 30 * s} {y + 4 * s} C{x - 16 * s} {y - 18 * s} {x + 14 * s} {y - 18 * s} {x + 30 * s} {y + 2 * s} "
                   f"L{x + 38 * s} {y + 6 * s} L{x + 28 * s} {y + 8 * s} C{x + 10 * s} {y + 14 * s} {x - 14 * s} {y + 10 * s} {x - 30 * s} {y + 4 * s} Z",
                   "#1d4ed8", "#0f172a", 2.5))
        o.append(P([(x - 30 * s, y + 4 * s), (x - 42 * s, y - 6 * s), (x - 38 * s, y + 4 * s), (x - 44 * s, y + 12 * s)], "#1d4ed8", "#0f172a", 2))
        o.append(P([(x - 4 * s, y - 11 * s), (x - 8 * s, y - 22 * s), (x + 7 * s, y - 11 * s)], "#1d4ed8", "#0f172a", 2))
        o += [E(x + 20 * s, y - 1 * s, 2.6 * s, 2.6 * s, "#ffffff"), E(x + 20.5 * s, y - 1 * s, 1.4 * s, 1.4 * s, "#111827")]
    return o


def contaminacion():
    """Humo negro y basura en el agua."""
    o = fondo("#cbd5e1")
    o += [R(18, 30, 14, 40, 0, "#9f1239", "#4c0519", 2.5), R(42, 38, 14, 32, 0, "#9f1239", "#4c0519", 2.5), R(10, 54, 60, 22, 0, "#64748b", "#1f2937", 2.5)]
    for x, y, r in ((30, 20, 11), (48, 13, 13), (68, 18, 12), (88, 11, 12), (56, 28, 9)):
        o.append(E(x, y, r, r * .8, "#475569", "#1f2937", 1.5))
    o.append(onda(74, "#7c8f5a", "#3f4a2a"))
    o += [R(88, 68, 12, 22, 4, "#bae6fd", "#1e3a8a", 2.5), R(91, 61, 6, 7, 1, *VERM, 2), R(114, 72, 18, 15, 2, "#94a3b8", "#334155", 2.5),
          F("M136 86 Q142 70 154 74 Q152 88 136 86 Z", "#ffffff", "#64748b", 2.5)]
    return o


DEBUXOS = {
    "pal_cur_rule": (norma, "Un cartel con las normas de clase: mano arriba, silencio y juntos.", ["norma", "cartel"]),
    "pal_cur_hand_up": (man_arriba, "Un niño en su mesa con la mano levantada.", ["mano arriba"]),
    "pal_cur_name": (nome, "Un niño con su nombre en una tarjeta.", ["nombre"]),
    "pal_cur_children": (nenos, "Tres niños que juegan juntos.", ["niños"]),
    "pal_cur_hi": (ola_man, "Un niño que saluda con la mano.", ["hola"]),
    "pal_cur_see_you": (ata_logo, "Un niño se va de casa con su mochila y dice adiós.", ["hasta luego"]),
    "pal_cur_under": (debaixo, "Una pelota debajo de una mesa.", ["debajo"]),
    "pal_cur_behind": (detras, "Un niño que se asoma por detrás de un árbol.", ["detrás"]),
    "pal_cur_next_to": (ao_lado, "Un gato sentado al lado de una caja.", ["al lado"]),
    "pal_cur_upstairs": (arriba_escaleira, "Un niño que sube las escaleras.", ["arriba", "escaleras"]),
    "pal_cur_across": (ao_outro_lado, "Un perro que espera al otro lado de la carretera.", ["al otro lado"]),
    "pal_cur_abroad": (estranxeiro, "Un avión que vuela de un país a otro del mundo.", ["en el extranjero"]),
    "pal_cur_river_bank": (beira_rio, "Un niño en la orilla del río.", ["orilla"]),
    "pal_cur_before": (antes, "Antes de lavarse: las manos sucias.", ["antes"]),
    "pal_cur_after": (despois, "Después de lavarse: las manos limpias.", ["después"]),
    "pal_dirty": (sucio, "Una mano y un calcetín con manchas de barro.", ["sucio"]),
    "pal_cur_past": (pasado, "Una foto vieja con un carro de caballos.", ["pasado"]),
    "pal_cur_few": (poucos, "Un árbol con pocas manzanas, al lado de uno con muchas.", ["pocos"]),
    "pal_cur_many": (moitos, "Un árbol con muchas manzanas, al lado de uno con pocas.", ["muchos"]),
    "pal_cur_age": (idade, "Un niño que enseña cinco dedos y una tarta con cinco velas.", ["edad"]),
    "pal_cur_week": (semana, "Los siete días de la semana en fila.", ["semana"]),
    "pal_cur_next": (seguinte, "Una serie de círculos y el que viene después.", ["siguiente"]),
    "pal_cur_future": (futuro, "Un niño se imagina de mayor, de astronauta.", ["futuro"]),
    "pal_quick": (rapido, "Una liebre que corre muy rápido.", ["rápido"]),
    "pal_cur_quickly": (rapidamente, "Un niño que lanza la pelota muy rápido.", ["rápidamente"]),
    "pal_cur_lose": (perder, "Un niño que llega segundo a la meta y sonríe.", ["perder"]),
    "pal_cur_carefully": (con_coidado, "Un niño que lleva despacio un vaso lleno.", ["con cuidado"]),
    "pal_cur_cough": (tose, "Un niño que tose y se tapa con el brazo.", ["tos"]),
    "pal_cur_try": (intenta, "Un niño que vuelve a levantar su torre de bloques.", ["intentar"]),
    "pal_cur_choose": (elixe, "Una mano que elige la manzana y no el plátano.", ["elegir"]),
    "pal_cur_decide": (decide, "Un niño que piensa si prefiere la pelota o el oso.", ["decidir"]),
    "pal_agree": (de_acordo, "Dos niños que dicen que sí con el pulgar.", ["de acuerdo"]),
    "pal_cur_answer": (resposta, "Un niño pregunta y su amigo le da la respuesta.", ["respuesta"]),
    "pal_cur_remember": (lembra, "Un niño que recuerda el día del barco.", ["recordar"]),
    "pal_cur_meeting": (reunion, "Niños sentados en círculo.", ["reunión"]),
    "pal_cur_explain": (explica, "Un niño que explica un dibujo a sus amigos.", ["explicar"]),
    "pal_cur_mistake": (erro, "Un niño con un zapato en la cabeza: ¡vaya error!", ["error"]),
    "pal_cur_because": (porque, "Llueve, y por eso el niño lleva paraguas.", ["porque"]),
    "pal_cur_opinion": (opinion, "A un niño le gusta la manzana y a otro, el plátano.", ["opinión"]),
    "pal_cur_other": (outro, "Dos zapatos y una mano que señala el otro.", ["otro"]),
    "pal_cur_by_myself": (eu_so, "Un niño que se lava la cara él solo.", ["yo solo"]),
    "pal_cur_play_together": (xogan_xuntos, "Dos amigos que juegan juntos a la pelota.", ["jugar juntos"]),
    "pal_cur_important": (importante, "Un diploma con su sello: un papel importante.", ["importante"]),
    "pal_vestirse": (vestirse, "Una niña que se pone un vestido azul de lunares.", ["vestirse", "vestido", "lunares"]),
    "pal_stick": (pau, "Un palo en el parque.", ["palo"]),
    "pal_on": (posto, "Un niño con el gorro puesto.", ["puesto"]),
    "pal_pillow": (almofada, "Una almohada blanda encima de la cama.", ["almohada"]),
    "pal_cur_nut": (noz, "Una nuez entera y otra abierta.", ["nuez"]),
    "pal_chestnut_husk": (ourizo_castaña, "El erizo verde de la castaña, abierto.", ["erizo de castaña"]),
    "pal_pal_sheep": (ovella, "Una oveja con mucha lana.", ["oveja"]),
    "pal_rumble": (retumba, "Un tambor grande que retumba.", ["retumbar"]),
    "pal_cur_pet": (mascota, "Un niño que acaricia a su perro.", ["mascota"]),
    "pal_act": (actuar, "Una niña con corona que actúa en el escenario.", ["actuar"]),
    "pal_cur_theatre": (teatro, "Un teatro con telón, escenario y público.", ["teatro"]),
    "pal_cur_vegetable": (verduras, "Zanahoria, guisantes y pepino: verduras.", ["verdura"]),
    "pal_cur_money": (diñeiro, "Billetes y monedas.", ["dinero"]),
    "pal_cur_dentist": (dentista, "Un dentista que mira los dientes de un niño.", ["dentista"]),
    "pal_cur_character": (personaxe, "Un dragón que sale de un cuento.", ["personaje"]),
    "pal_cur_polite": (educado, "Un niño que se quita el sombrero para saludar.", ["educado"]),
    "pal_thank_you_so_much": (grazas_moitas, "Un niño que abraza un regalo y da las gracias.", ["gracias"]),
    "pal_cur_field": (campo, "Un campo verde y grande.", ["campo"]),
    "pal_cur_gym": (ximnasio, "Un gimnasio con espalderas, anillas y pesas.", ["gimnasio"]),
    "pal_cur_swim_together": (nadan_xuntos, "Tres delfines que nadan juntos.", ["nadar juntos"]),
    "pal_cur_pollution": (contaminacion, "Humo negro y basura en el agua.", ["contaminación"]),
}
