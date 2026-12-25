#!/usr/bin/env python3
"""O-20261225-2: láminas que no encajaban con la frase de su escena (un timón
para el capitán del equipo, una maceta para la Tierra, un bolso para la
izquierda) o que repetían el dibujo de otra palabra de la misma escena.

Cada una se dibuja con lo que cuenta la escena de su semana. Las escribe
tools/gen_laminas_claras.py, que las suma a las suyas."""

from __future__ import annotations

import math

from gen_laminas_claras import CEO, CREMA, TINTA, cabeza, casa, corazon, flecha, pe, sol
from gen_laminas_claras import persoa as depe
from gen_laminas_corrixidas import ANDA, AZUL, LARAN, MADEIRA, MORADO, PE, VERDE, VERM, arbore, balon, can, dentro, fora, maza
from gen_laminas_palabras import E, F, L, P, PEL, PELB, R, tubo
from gen_laminas_sentidos import fondo, suelo
from laminas_gesto import estrela, persoa as perfil

NOITE = "#1e293b"


def nota(x, y, cor=TINTA):
    return [L(f"M{x} {y} L{x} {y - 13} L{x + 7} {y - 10}", cor, 2.5), E(x - 3, y, 3.6, 2.8, cor)]


def flor(x, y, r, cor, chan):
    o = [L(f"M{x} {y} L{x} {chan}", "#15803d", 3), E(x + 4, (y + chan) / 2, 4, 2, "#22c55e")]
    for k in range(5):
        t = k * math.tau / 5 - math.pi / 2
        o.append(E(round(x + r * math.cos(t), 1), round(y + r * math.sin(t), 1), r * .68, r * .68, cor, "#475569", 1))
    return o + [E(x, y, r * .55, r * .55, "#facc15", "#a16207", 1)]


def barco(x, y, s, casco, vela):
    return [L(f"M{x} {y} L{x} {y - 40 * s}", "#78350f", 3), P([(x + 2, y - 40 * s), (x + 26 * s, y - 6 * s), (x + 2, y - 6 * s)], vela, "#475569", 2),
            P([(x - 28 * s, y), (x + 30 * s, y), (x + 20 * s, y + 15 * s), (x - 18 * s, y + 15 * s)], *casco, 2.5)]


def manopla(x, y, k=1, cor=VERM):
    """Un guante con sus dedos; k, el lado del pulgar."""
    o = []
    for dx, dy in ((-9, -15), (-3, -19), (3, -19), (9, -15)):
        o += tubo([(x + dx * .8, y), (x + dx, y + dy)], *cor, 6)
    o += tubo([(x + k * 8, y + 7), (x + k * 18, y - 3)], *cor, 6)
    return o + [R(x - 13, y - 5, 26, 24, 8, *cor, 2.5), R(x - 12, y + 17, 24, 11, 3, "#ffffff", cor[1], 2.5)]


# ── 5 a 6 años ─────────────────────────────────────────────────────────────
def capitan():
    """La capitana del equipo, con su brazalete, delante de sus compañeros."""
    o = fora(74)
    o += depe(32, 84, 54, "nino", VERM, "#1f2937") + depe(128, 84, 54, "nino", VERM, "#7c2d12")
    o += depe(80, 98, 84, "nino", VERM)
    o += tubo([(92, 45), (112, 24)], PEL, PELB, 6)
    o += [E(114, 21, 5, 5, PEL, PELB, 2), P([(96, 34), (104, 41), (99, 47), (91, 40)], "#fde047", "#a16207", 2)]
    return o + balon(52, 88, 9)


def planeta(x, y, r):
    s = r / 34
    return [E(x, y, r, r, "#38bdf8", "#1e3a8a", 3),
            F(f"M{x - 22 * s} {y - 18 * s} C{x - 8 * s} {y - 34 * s} {x + 4 * s} {y - 22 * s} {x - 2 * s} {y - 10 * s} "
              f"C{x - 6 * s} {y} {x - 20 * s} {y + 4 * s} {x - 26 * s} {y - 4 * s} Z", "#22c55e", "#15803d", 1.5),
            F(f"M{x + 4 * s} {y + 4 * s} C{x + 18 * s} {y - 4 * s} {x + 28 * s} {y + 4 * s} {x + 20 * s} {y + 16 * s} "
              f"C{x + 14 * s} {y + 28 * s} {x + 4 * s} {y + 26 * s} {x + 4 * s} {y + 14 * s} Z", "#22c55e", "#15803d", 1.5),
            L(f"M{x - 20 * s} {y + 18 * s} Q{x - 10 * s} {y + 24 * s} {x - 2 * s} {y + 22 * s}", "#ffffff", 3)]


def a_terra():
    """La Tierra vista desde el espacio, con la Luna al lado."""
    o = fondo(NOITE)
    for x, y in ((14, 16), (34, 80), (112, 10), (150, 84), (128, 76), (24, 48)):
        o.append(E(x, y, 1.6, 1.6, "#ffffff"))
    return o + planeta(74, 50, 36) + [E(134, 30, 11, 11, "#e2e8f0", "#64748b", 2), E(130, 27, 2.4, 2.4, "#94a3b8"), E(138, 34, 2, 2, "#94a3b8")]


def auga_sucia():
    """Un vaso de agua sucia y otro de agua limpia."""
    o = dentro(80)
    for x, cor, borde in ((50, "#a16207", "#713f12"), (114, "#7dd3fc", "#0284c7")):
        o += [P([(x - 22, 20), (x + 22, 20), (x + 17, 88), (x - 17, 88)], "#f8fafc", "#64748b", 3),
              P([(x - 19.5, 38), (x + 19.5, 38), (x + 15, 85), (x - 15, 85)], cor, borde, 1.5)]
    for x, y, r in ((42, 50, 3), (56, 58, 4), (46, 70, 3), (58, 76, 2.5), (50, 44, 2)):
        o.append(E(x, y, r, r * .8, "#451a03"))
    return o + [L("M42 8 L58 24 M58 8 L42 24", "#dc2626", 5), L("M106 14 L112 21 L124 7", "#16a34a", 5)]


def vello():
    """Un libro viejo y roto, con polvo y una telaraña."""
    o = dentro(80)
    o.append(P([(36, 30), (112, 24), (120, 78), (44, 86)], "#a16207", "#451a03", 3))
    o.append(P([(44, 86), (120, 78), (124, 84), (50, 93)], "#fef3c7", "#78350f", 2))
    o += [P([(36, 30), (50, 29), (58, 84), (44, 86)], "#713f12", "#451a03", 2), L("M68 42 L102 39 M70 52 L96 50", "#fde68a", 3)]
    o += [P([(112, 24), (100, 25), (114, 38)], CREMA, "#451a03", 2), L("M80 60 L86 68 L82 74 M100 58 L108 64", "#451a03", 2)]
    o.append(L("M0 2 L30 26 M0 22 Q14 18 16 0 M0 34 Q26 28 28 0", "#94a3b8", 1.8))
    for x, y, r in ((128, 40, 5), (138, 30, 4), (134, 54, 3.5), (146, 44, 3)):
        o.append(E(x, y, r, r * .8, "#d6d3d1", "#a8a29e", 1))
    return o


def cambiar():
    """El mismo barco, antes gastado y ahora recién pintado."""
    o = fondo("#e0f2fe") + [R(-4, 72, 168, 34, 0, "#38bdf8", "#0369a1", 2)]
    o += barco(34, 66, .85, ("#a8a29e", "#57534e"), "#d6d3d1") + barco(124, 66, .85, VERM, "#fde047")
    o += [L("M20 70 L26 76 M40 69 L36 75", "#57534e", 2), P([(48, 46), (55, 52), (47, 54)], "#e0f2fe", "#475569", 1.5)]
    return o + flecha((64, 46), (96, 46), "#15803d", 6)


def nacer():
    """Una mamá con su bebé recién nacido, envuelto en una manta."""
    o = fondo("#fce7f3") + suelo(92, *MADEIRA)
    o += [R(48, 56, 64, 48, 18, *MORADO, 3)]
    o += cabeza(80, 32, 20, "muller")
    o += [E(80, 76, 30, 15, "#ffffff", "#64748b", 3)] + cabeza(62, 70, 11, "bebe")
    o += tubo([(110, 66), (104, 86), (76, 90)], *MORADO, 9)
    return o + [E(73, 90, 5, 5, PEL, PELB, 2)] + corazon(124, 26, .6) + corazon(34, 34, .45)


def banderolas(y, cores=("#ef4444", "#facc15", "#22c55e", "#3b82f6", "#a855f7")):
    o = [L(f"M0 {y} Q80 {y + 22} 160 {y}", "#475569", 2)]
    for i in range(7):
        x = 14 + i * 22
        t = x / 160
        yy = y + 44 * t * (1 - t)
        o.append(P([(x - 7, yy), (x + 7, yy), (x, yy + 13)], cores[i % 5], "#475569", 1.2))
    return o


def festa_da_rua():
    """Una fiesta en la calle: banderines, farolillos y gente que baila."""
    o = fora(80) + casa(4, 80, 26, 30) + casa(130, 80, 26, 30, "#fecaca", "#3b82f6")
    o += banderolas(6)
    o += perfil(58, 46, [[(12, -14)], [(-12, -12)]], [[(8, 10), (4, 20)], [(-6, 22)]], VERM, "#5a3a1a")
    o += perfil(100, 46, [[(-12, -14)], [(12, -12)]], [[(-8, 10), (-4, 20)], [(6, 22)]], AZUL, "#1f2937", mira=-1)
    return o + nota(76, 44, "#7c3aed") + nota(82, 64, "#7c3aed")


def neve():
    """Nieva sobre las casas y los árboles, todo blanco."""
    o = fondo("#bfdbfe") + [F("M-4 76 Q40 60 84 74 Q124 84 164 68 L164 104 L-4 104 Z", "#ffffff", "#94a3b8", 2)]
    o += casa(94, 80, 32, 24)
    o.append(P([(88, 57), (110, 38), (132, 57)], "#ffffff", "#94a3b8", 2))
    for x, h in ((34, 78), (62, 72)):
        o += tubo([(x, h), (x, h - 10)], "#92400e", "#451a03", 5)
        for k in range(3):
            y, w = h - 9 - k * 12, 17 - k * 4
            o += [P([(x - w, y), (x + w, y), (x, y - 18)], "#15803d", "#14532d", 1.5), P([(x - w * .5, y - 9), (x + w * .5, y - 9), (x, y - 18)], "#ffffff")]
    for x, y in ((12, 14), (30, 28), (50, 10), (78, 22), (90, 8), (114, 18), (136, 12), (148, 34), (14, 48), (80, 46), (142, 54), (62, 34), (106, 30)):
        o.append(E(x, y, 3.2, 3.2, "#ffffff", "#93c5fd", 1))
    return o


def ceo_de_noite():
    """El cielo de noche, lleno de estrellas, con la Luna."""
    o = fondo("#172554") + [F("M-4 84 Q40 68 84 82 Q124 92 164 76 L164 104 L-4 104 Z", "#0f172a")]
    o += [E(126, 26, 15, 15, "#fef9c3", "#fde047", 2), E(133, 22, 13, 13, "#172554")]
    for x, y, r in ((22, 20, 7), (54, 38, 5), (80, 16, 7), (34, 58, 5), (98, 50, 6), (140, 60, 5), (68, 62, 4)):
        o += estrela(x, y, r, "#fde047")
    return o


def durmido():
    """Un niño dormido en su cama, tapado."""
    o = fondo("#334155") + suelo(88, *MADEIRA)
    o += [R(10, 26, 9, 66, 3, *LARAN, 2.5), R(142, 46, 9, 46, 3, *LARAN, 2.5), R(16, 62, 130, 22, 4, "#ffffff", "#64748b", 2.5)]
    o += [R(22, 46, 40, 20, 9, "#e0f2fe", "#64748b", 2.5), E(46, 46, 16, 15, PEL, PELB, 2.5)]
    o.append(F("M31 40 C32 24 62 24 62 42 C54 34 42 34 31 40 Z", "#5a3a1a"))
    o += [L("M37 48 Q41 52 44 48 M50 48 Q54 52 57 48", TINTA, 2.2), L("M44 55 Q47 57 50 55", "#9a3412", 2)]
    o.append(F("M62 62 C70 46 130 46 144 60 L144 82 L62 82 Z", *AZUL, 2.5))
    for x, y, s in ((72, 32, 7), (88, 22, 9), (108, 14, 11)):
        o.append(L(f"M{x} {y - s / 2} L{x + s} {y - s / 2} L{x} {y + s / 2} L{x + s} {y + s / 2}", "#e0f2fe", 3))
    return o


def decatarse():
    """Una niña se para y señala una mariquita en la hoja."""
    o = fora(82)
    o += tubo([(120, 88), (118, 56), (134, 34)], "#22c55e", "#15803d", 4) + [E(120, 54, 22, 11, *VERDE, 2.5)]
    o += [E(118, 46, 9, 7, *VERM, 2), E(109, 46, 4, 4, TINTA), L("M118 39 L118 53", TINTA, 1.8), E(114, 44, 1.5, 1.5, TINTA), E(122, 48, 1.5, 1.5, TINTA)]
    o += [E(116, 48, 28, 24, None, "#f59e0b", 2.5)]
    o += perfil(42, 40, [[(12, 0), (32, -5)], [(-6, 14)]], PE, VERM, "#5a3a1a", cara="sorpresa", r=12, alt=1.15)
    return o + [L("M62 10 L62 24", "#dc2626", 5), E(62, 31, 2.8, 2.8, "#dc2626")]


def queimar():
    """Un tronco que arde en la hoguera y se vuelve negro."""
    o = fora(76)
    o += [F("M80 12 C98 30 108 44 102 60 C98 76 62 76 58 60 C54 46 66 42 66 28 C72 32 76 24 80 12 Z", "#f97316", "#9a3412", 2.5),
          F("M80 34 C90 46 94 54 90 62 C86 72 72 72 70 62 C68 54 76 50 80 34 Z", "#fde047")]
    o += tubo([(48, 88), (112, 70)], "#92400e", "#451a03", 11) + tubo([(48, 70), (112, 88)], "#1c1917", "#0c0a09", 11)
    o += [E(80, 79, 3, 2.4, "#f97316"), E(94, 83, 2.6, 2, "#fb923c"), L("M118 40 Q126 32 118 24 Q110 16 120 6", "#94a3b8", 4)]
    return o


def gaivota():
    """Una gaviota que vuela sobre las olas."""
    o = fondo(CEO) + sol(24, 20, 10) + [R(-4, 74, 168, 30, 0, "#38bdf8", "#0369a1", 2)]
    o += [L("M6 86 Q16 80 26 86 T46 86 M70 92 Q80 86 90 92 T110 92 M118 84 Q128 78 138 84", "#ffffff", 3)]
    o += [F("M84 46 C70 20 44 14 26 24 C44 28 56 40 66 52 Z", "#cbd5e1", "#475569", 2.5), F("M86 46 C96 20 120 10 140 18 C122 26 112 38 102 52 Z", "#cbd5e1", "#475569", 2.5)]
    o += [P([(26, 24), (38, 21), (40, 27)], TINTA), P([(140, 18), (128, 17), (127, 23)], TINTA)]
    o += [P([(58, 56), (42, 52), (44, 64)], "#ffffff", "#475569", 2), E(82, 54, 26, 11, "#ffffff", "#475569", 2.5), E(106, 48, 9, 8, "#ffffff", "#475569", 2.5), E(100, 52, 8, 7, "#ffffff")]
    o += [P([(114, 46), (127, 50), (114, 53)], "#f59e0b", "#b45309", 1.5), E(108, 46, 1.8, 1.8, TINTA)]
    return o


def silvestre():
    """Flores silvestres que crecen solas en el monte."""
    o = fondo(CEO) + [P([(-4, 66), (34, 22), (66, 58), (100, 26), (164, 70)], "#94a3b8", "#64748b", 2), P([(34, 22), (24, 34), (34, 36), (44, 33)], "#ffffff")]
    o += suelo(60)
    for x, y, r, c in ((18, 66, 7, "#ef4444"), (42, 56, 8, "#a855f7"), (66, 70, 7, "#ffffff"), (90, 58, 8, "#f472b6"), (114, 68, 7, "#ef4444"), (138, 58, 8, "#60a5fa")):
        o += flor(x, y, r, c, 97)
    return o + [L("M6 98 L10 84 M30 98 L28 82 M54 98 L58 86 M78 98 L76 84 M102 98 L104 82 M126 98 L122 84 M152 98 L154 82", "#15803d", 2.5)]


def rede():
    """Una red de pesca con peces dentro, en el mar."""
    o = fondo("#7dd3fc") + [R(-4, 22, 168, 84, 0, "#38bdf8", "#0369a1", 2)]
    for x, y, c, k in ((66, 58, LARAN, 1), (96, 66, VERM, -1), (78, 78, ("#fde047", "#a16207"), 1)):
        o += [P([(x - k * 9, y), (x - k * 19, y - 7), (x - k * 19, y + 7)], *c, 2), E(x, y, 12, 7, *c, 2), E(x + k * 6, y - 2, 1.6, 1.6, TINTA)]
    o.append(F("M38 30 L122 30 C124 66 108 94 80 94 C52 94 36 66 38 30 Z", "#ffffff22", "#78350f", 3))
    o.append(L("M52 32 L88 92 M70 32 L104 84 M90 32 L115 70 M108 32 L72 92 M90 32 L54 80 M70 32 L43 66", "#78350f", 1.6))
    for x in (38, 59, 80, 101, 122):
        o.append(E(x, 30, 5, 4, *VERM, 1.5))
    return o + [L("M122 30 Q142 18 158 4 M38 30 Q18 18 2 4", "#78350f", 3)]


def patinar():
    """Un niño que patina sobre el hielo."""
    o = fondo("#dbeafe") + [R(-4, 78, 168, 26, 0, "#e0f7ff", "#38bdf8", 3), L("M14 92 L52 88 M96 94 L146 88", "#93c5fd", 2.5)]
    o += perfil(84, 34, [[(12, 2), (22, -4)], [(-12, 4), (-22, 0)]], [[(7, 16), (4, 30)], [(-18, 12), (-32, 10)]], VERM, "#5a3a1a", r=11, alt=1.1)
    o.append(F("M72 31 C74 16 96 16 97 31 Z", *AZUL, 2))
    o.append(E(85, 18, 4, 4, "#ffffff", "#1e3a8a", 1.5))
    o += [L("M78 84 L100 84", "#475569", 3), L("M46 82 L58 86", "#475569", 3)]
    for x, y in ((20, 20), (42, 40), (130, 20), (144, 48), (116, 44)):
        o.append(L(f"M{x - 5} {y} L{x + 5} {y} M{x - 3} {y - 4} L{x + 3} {y + 4} M{x + 3} {y - 4} L{x - 3} {y + 4}", "#60a5fa", 1.8))
    return o


def lados(cara_esquerda: bool):
    """Un niño de espaldas en el cruce: el lado que toca, encendido."""
    o = fora(84)
    for k, activo in ((-1, cara_esquerda), (1, not cara_esquerda)):
        cor = ("#22c55e", "#15803d") if activo else ("#e2e8f0", "#94a3b8")
        x = 80 + k * 46
        o.append(P([(x + k * 30, 42), (x + k * 6, 20), (x + k * 6, 32), (x - k * 20, 32), (x - k * 20, 52), (x + k * 6, 52), (x + k * 6, 64)], *cor, 3))
    o += [R(66, 56, 28, 30, 9, *VERM, 2.5)]
    for k in (-1, 1):
        o += tubo([(80 + k * 6, 84), (80 + k * 6, 95)], "#475569", "#1e293b", 6)
    k = -1 if cara_esquerda else 1
    o += tubo([(80 + k * 12, 64), (80 + k * 27, 58)], PEL, PELB, 6)
    o += tubo([(80 - k * 13, 64), (80 - k * 17, 78)], PEL, PELB, 6)
    return o + [E(80, 40, 15, 15, "#5a3a1a", "#111827", 2.5), E(66, 42, 3, 4, PEL, PELB, 1.5), E(94, 42, 3, 4, PEL, PELB, 1.5)]


def esquerda():
    return lados(True)


def dereita():
    return lados(False)


def estacions():
    """El mismo árbol en las cuatro estaciones."""
    o = []
    for i, (ceo, chan, copa, borde) in enumerate((("#e0f2fe", "#86c96a", "#f9a8d4", "#be185d"), ("#fef9c3", "#fde68a", "#22c55e", "#15803d"),
                                                  ("#ffedd5", "#d6a15e", "#ea580c", "#7c2d12"), ("#dbeafe", "#ffffff", None, None))):
        x = i * 40
        o += [R(x, 0, 40, 100, 0, ceo), R(x, 78, 40, 22, 0, chan)]
        o += tubo([(x + 20, 82), (x + 20, 46)], "#92400e", "#451a03", 5)
        if copa:
            o.append(E(x + 20, 40, 16, 18, copa, borde, 2))
        else:
            o.append(L(f"M{x + 20} 58 L{x + 8} 40 M{x + 20} 52 L{x + 32} 34 M{x + 20} 46 L{x + 18} 28", "#78350f", 3.5))
    for dx, dy in ((12, 34), (24, 30), (28, 44), (16, 48)):
        o += [E(dx, dy, 3, 3, "#ffffff"), E(80 + dx * .9, 66 + dy * .4, 3, 2, "#ea580c")]
        o.append(E(120 + dx, dy - 16 if dy < 40 else dy + 22, 2.4, 2.4, "#ffffff", "#93c5fd", 1))
    o += sol(66, 12, 6)
    return o + [L("M40 0 L40 100 M80 0 L80 100 M120 0 L120 100", "#64748b", 2)]


def capa():
    """Una niña con una capa roja que vuela al viento."""
    o = fora(82)
    o.append(F("M84 38 C64 40 40 34 16 48 C28 54 22 66 12 74 C40 76 62 82 78 74 Z", *VERM, 3))
    o += [L("M72 46 C54 48 40 50 30 58 M74 60 C58 62 46 64 34 70", "#991b1b", 2)]
    o += perfil(90, 32, [[(14, -4), (28, -14)], [(8, 14)]], [[(8, 14), (14, 28)], [(-8, 14), (-12, 28)]], AZUL, "#7c2d12", r=13, alt=1.3)
    return o + tubo([(82, 45), (96, 45)], *VERM, 5)


def orgulloso():
    """Un niño con la barbilla alta, que enseña la torre que ha hecho."""
    o = dentro(84)
    for i, c in enumerate((AZUL, VERDE, LARAN, VERM)):
        o.append(R(112 - 11, 72 - i * 16, 24, 15, 2, *c, 2))
    o += tubo([(56, 92), (55, 76)], "#475569", "#1e293b", 8) + tubo([(70, 92), (70, 76)], "#475569", "#1e293b", 8)
    o.append(R(46, 46, 34, 36, 11, *LARAN, 2.5))
    o += tubo([(48, 52), (34, 62), (48, 72)], PEL, PELB, 6) + tubo([(78, 52), (94, 52)], PEL, PELB, 6)
    o += cabeza(63, 27, 17, "nino", boca=False) + [L("M54 33 Q63 42 72 33", "#9a3412", 3)]
    return o + estrela(63, 60, 9, "#fde047") + [L("M92 14 L98 20 M130 10 L125 18 M112 4 L112 12", "#f59e0b", 3.5)]


def fora_da_casa():
    """Una niña sale por la puerta de casa al jardín."""
    o = fora(76)
    o += [R(-4, 0, 74, 92, 0, "#fde68a", "#92400e", 3), R(22, 22, 34, 66, 2, "#78350f", "#451a03", 3), P([(22, 22), (8, 30), (8, 96), (22, 88)], "#d97706", "#451a03", 2.5)]
    o += sol(140, 18, 10) + arbore(138, 82, .7) + flor(116, 80, 4, "#f472b6", 92)
    o += perfil(76, 40, [[(12, 4), (20, -4)], [(-10, 10)]], ANDA, VERM, "#5a3a1a", r=12, alt=1.15)
    return o + flecha((92, 66), (122, 66), "#15803d", 5)


def banda():
    """Tres niños tocan juntos: tambor, guitarra y trompeta."""
    o = dentro(82)
    for x, roupa, cor in ((30, VERM, "#5a3a1a"), (80, AZUL, "#1f2937"), (128, VERDE, "#7c2d12")):
        o += depe(x, 95, 70, "nino", roupa, cor, brazos=False)
    o += [R(14, 60, 32, 20, 3, "#fde047", "#a16207", 2.5), E(30, 60, 16, 5, "#ffffff", "#a16207", 2)]
    o += tubo([(20, 50), (24, 58)], PEL, PELB, 4) + tubo([(40, 50), (36, 58)], PEL, PELB, 4)
    o += tubo([(76, 68), (108, 46)], "#92400e", "#451a03", 4) + [E(74, 69, 13, 10, *LARAN, 2.5), E(74, 69, 4, 3, "#451a03")]
    o += tubo([(90, 54), (100, 52)], PEL, PELB, 4) + tubo([(70, 54), (76, 66)], PEL, PELB, 4)
    o += tubo([(128, 47), (142, 47)], "#facc15", "#a16207", 4) + [P([(142, 47), (156, 38), (156, 56)], "#facc15", "#a16207", 2)]
    o += tubo([(120, 56), (134, 49)], PEL, PELB, 4)
    return o + nota(54, 22) + nota(104, 20)


def dar_de_comer():
    """Una niña le pone la comida a su perro."""
    o = dentro(82)
    o += can(118, 50, 1.05)
    o += [P([(72, 80), (104, 80), (99, 94), (77, 94)], *AZUL, 2.5), E(88, 80, 15, 5, "#92400e", "#451a03", 2)]
    for x, y in ((74, 60), (80, 68), (76, 73)):
        o.append(E(x, y, 3, 2.4, "#92400e", "#451a03", 1))
    o += perfil(34, 34, [[(18, 8), (32, 10)], [(-4, 16)]], PE, VERM, "#5a3a1a", r=13, alt=1.3)
    return o


def cuarto_de_bano():
    """El cuarto de baño entero: lavabo con espejo, váter y bañera."""
    o = fondo("#cffafe") + suelo(76, "#e2e8f0", "#64748b")
    o += [R(10, 10, 28, 28, 14, "#ffffff", "#0284c7", 3), R(6, 52, 36, 11, 5, "#ffffff", "#64748b", 2.5), R(18, 63, 12, 24, 2, "#ffffff", "#64748b", 2.5)]
    o += tubo([(24, 51), (24, 45), (31, 45)], "#94a3b8", "#475569", 3)
    o += [R(58, 38, 22, 22, 3, "#ffffff", "#64748b", 2.5), E(69, 64, 15, 6, "#ffffff", "#64748b", 2.5), P([(58, 68), (80, 68), (76, 88), (62, 88)], "#ffffff", "#64748b", 2.5)]
    o += [R(94, 58, 62, 30, 13, "#ffffff", "#64748b", 3), R(90, 54, 70, 7, 3, "#ffffff", "#64748b", 2.5)]
    o += tubo([(146, 52), (146, 26), (130, 26)], "#94a3b8", "#475569", 4) + [L("M126 32 L124 42 M131 32 L131 42 M136 32 L138 42", "#0284c7", 2.5)]
    for x, y, r in ((102, 48, 6), (112, 45, 7), (120, 50, 5)):
        o.append(E(x, y, r, r, "#ffffff", "#7dd3fc", 2))
    return o


def gorro():
    """Un niño con un gorro de lana rojo hasta las orejas."""
    o = fondo("#dbeafe")
    o += [R(46, 78, 68, 26, 13, *AZUL, 3)] + cabeza(80, 58, 27, "nino")
    o.append(F("M50 50 C48 8 112 8 110 50 Z", *VERM, 3))
    o += [L("M66 44 C66 30 70 22 74 18 M94 44 C94 30 90 22 86 18", "#991b1b", 2.5), R(46, 42, 68, 14, 7, "#fca5a5", "#991b1b", 3)]
    o.append(L("M58 44 L58 54 M69 44 L69 54 M80 44 L80 54 M91 44 L91 54 M102 44 L102 54", "#991b1b", 2))
    o.append(E(80, 11, 8, 8, "#ffffff", "#991b1b", 2.5))
    for x, y in ((18, 22), (30, 54), (142, 20), (132, 50), (20, 82), (144, 80)):
        o.append(E(x, y, 3, 3, "#ffffff", "#60a5fa", 1.5))
    return o


def o_mesmo_son():
    """Dos campanas iguales que suenan igual."""
    o = dentro(84)
    for x in (42, 118):
        o += [F(f"M{x - 20} 66 C{x - 14} 58 {x - 16} 26 {x} 24 C{x + 16} 26 {x + 14} 58 {x + 20} 66 Z", "#facc15", "#a16207", 3), E(x, 71, 5, 5, "#a16207"), E(x, 21, 4, 4, None, "#a16207", 2.5)]
        k = -1 if x < 80 else 1
        o.append(L(f"M{x + k * 25} 34 Q{x + k * 31} 46 {x + k * 25} 58 M{x + k * 32} 28 Q{x + k * 41} 46 {x + k * 32} 64", "#2563eb", 3))
    return o + [R(68, 40, 24, 6, 2, "#16a34a"), R(68, 51, 24, 6, 2, "#16a34a")]


def escola_nova():
    """Una niña con mochila llega por primera vez a su escuela nueva."""
    o = fora(78)
    o += [R(62, 26, 92, 56, 2, "#bfdbfe", "#1e3a8a", 3), R(56, 18, 104, 11, 2, *VERDE, 2.5), R(98, 52, 22, 30, 2, *LARAN, 2.5)]
    for x in (70, 128):
        o += [R(x, 36, 20, 14, 2, "#fef9c3", "#1e3a8a", 2), R(x, 58, 20, 14, 2, "#fef9c3", "#1e3a8a", 2)]
    o += [L("M109 18 L109 3", "#475569", 2.5), P([(109, 3), (124, 7), (109, 11)], *VERM, 1.5)]
    o += [R(16, 53, 14, 22, 5, *VERM, 2.5)]
    o += perfil(38, 38, [[(12, -10)], [(-6, 12)]], ANDA, MORADO, "#7c2d12", r=12, alt=1.2)
    return o + estrela(146, 9, 5, "#fde047") + [L("M58 90 L98 84", "#fde68a", 4)]


def folla_carmesi():
    """Una mano que enseña una hoja de color carmesí, muy oscura."""
    o = fondo("#fff7ed")
    pts = [(80, 6), (89, 24), (103, 16), (100, 34), (120, 34), (108, 48), (114, 58), (92, 60), (82, 68), (78, 68), (68, 60), (46, 58), (52, 48), (40, 34), (60, 34), (57, 16), (71, 24)]
    o += [P(pts, "#881337", "#4c0519", 3), L("M80 18 L80 88 M80 54 L58 40 M80 54 L102 40", "#fda4af", 2.2)]
    o += tubo([(150, 100), (112, 90)], *VERDE, 16)
    return o + [E(98, 86, 15, 10, PEL, PELB, 2.5)] + tubo([(96, 80), (80, 78)], PEL, PELB, 6) + tubo([(94, 90), (79, 86)], PEL, PELB, 6)


def vaso():
    """Un vaso de colores con su asa, lleno para beber."""
    o = dentro(78)
    o += [L("M104 38 C130 34 130 72 100 70", "#1e3a8a", 12), L("M104 38 C130 34 130 72 100 70", "#60a5fa", 7)]
    o += [P([(46, 22), (108, 22), (102, 90), (52, 90)], *AZUL, 3), E(77, 22, 31, 7, "#e0f2fe", "#1e3a8a", 3)]
    return o + estrela(77, 56, 14, "#fde047")


def barquiño():
    """Un barquito de juguete que flota en la bañera."""
    o = fondo("#cffafe")
    o += [R(8, 50, 144, 46, 18, "#ffffff", "#64748b", 3.5), R(14, 50, 132, 20, 4, "#38bdf8", "#0284c7", 2)]
    o += barco(78, 48, .95, VERM, "#fde047")
    o += [L("M20 60 Q28 54 36 60 T52 60 M104 60 Q112 54 120 60 T136 60", "#ffffff", 3)]
    for x, y, r in ((28, 44, 7), (38, 38, 5), (128, 44, 8), (138, 36, 5)):
        o.append(E(x, y, r, r, "#ffffff", "#7dd3fc", 2))
    return o


def quedarse():
    """Un perro sentado se queda quieto mientras la mano dice: quédate."""
    o = fora(82)
    o += can(112, 48, 1.2)
    o += tubo([(6, 74), (36, 56)], *AZUL, 13)
    for dx, dy in ((-9, -17), (-3, -21), (4, -21), (11, -17)):
        o += tubo([(48 + dx * .7, 48), (48 + dx, 48 + dy)], PEL, PELB, 5)
    o += tubo([(56, 54), (66, 44)], PEL, PELB, 5) + [R(37, 42, 23, 22, 8, PEL, PELB, 2.5)]
    return o + [E(110, 89, 34, 7, None, "#dc2626", 3)]


def froita():
    """Un frutero con manzana, plátano, uvas y naranja."""
    o = dentro(80)
    for x, y in ((62, 34), (70, 30), (78, 34), (66, 42), (74, 42), (70, 50)):
        o.append(E(x, y, 6, 6, *MORADO, 1.5))
    o += maza(48, 50, 14) + [E(106, 50, 14, 14, *LARAN, 2.5), E(106, 38, 2, 1.6, "#15803d")]
    o.append(F("M80 56 C92 48 98 32 96 16 C108 28 110 52 92 62 Z", "#fde047", "#a16207", 2.5))
    return o + [P([(26, 56), (134, 56), (112, 86), (48, 86)], "#38bdf8", "#1e3a8a", 3), R(60, 86, 40, 7, 2, "#38bdf8", "#1e3a8a", 2.5)]


def luva():
    """Un solo guante."""
    return fondo("#e0f2fe") + [E(80, 88, 36, 5, "#bae6fd")] + [_escala(f, 80, 52, 1.75) for f in manopla(80, 52, 1, MORADO)]


def luvas():
    """Un par de guantes, uno para cada mano."""
    o = fondo("#e0f2fe")
    o += [_escala(f, 44, 50, 1.45) for f in manopla(44, 50, 1, MORADO)] + [_escala(f, 116, 50, 1.45) for f in manopla(116, 50, -1, MORADO)]
    return o


def _escala(f, cx, cy, k):
    """La forma, k veces más grande alrededor de (cx, cy). Solo para rrect y ruta M/L."""
    f = dict(f)
    if f["t"] == "rrect":
        f.update(x=cx + (f["x"] - cx) * k, y=cy + (f["y"] - cy) * k, w=f["w"] * k, h=f["h"] * k, r=f["r"] * k)
    else:
        n = [float(v) for v in f["d"].replace("M", " ").replace("L", " ").split()]
        f["d"] = "M" + " L".join(f"{cx + (n[i] - cx) * k:g} {cy + (n[i + 1] - cy) * k:g}" for i in range(0, len(n), 2))
    f["sw"] = f["sw"] * k
    return f


def dormitorio():
    """El dormitorio: cama, mesilla con lámpara y ventana con la luna."""
    o = fondo("#e0e7ff") + suelo(78, *MADEIRA)
    o += [R(12, 10, 40, 32, 2, "#1e293b", "#92400e", 3.5), E(36, 24, 8, 8, "#fef9c3"), E(40, 22, 7, 7, "#1e293b"), E(20, 18, 1.4, 1.4, "#ffffff"), E(22, 34, 1.4, 1.4, "#ffffff")]
    o += [R(52, 40, 8, 48, 2, *LARAN, 2.5), R(136, 56, 8, 32, 2, *LARAN, 2.5), R(58, 62, 80, 18, 3, "#ffffff", "#64748b", 2.5), R(62, 54, 24, 12, 5, "#ffffff", "#64748b", 2.5)]
    o.append(F("M84 60 L137 60 L137 80 L84 80 Z", *MORADO, 2.5))
    o += [R(14, 64, 26, 24, 2, *LARAN, 2.5), E(27, 76, 2, 2, "#78350f"), L("M27 64 L27 56", "#78350f", 3), P([(18, 57), (36, 57), (32, 46), (22, 46)], "#fde047", "#a16207", 2)]
    return o + [R(92, 14, 34, 24, 2, "#ffffff", "#92400e", 2.5)] + corazon(109, 25, .5)


def pes():
    """Dos pies descalzos, uno al lado del otro."""
    o = fondo(CREMA) + suelo(90, *MADEIRA)
    dereito = pe(112, 44, 1.05)
    esq = []
    for f in pe(112, 44, 1.05):
        f = dict(f)
        if f["t"] == "elipse":
            f["cx"] = 160 - f["cx"]
        else:
            t = f["d"].replace(",", " ").split()
            x, fuera = True, []
            for v in t:
                letra = v[0] if v[0].isalpha() else ""
                num = v[len(letra):]
                if num:
                    fuera.append(letra + (f"{160 - float(num):g}" if x else num))
                    x = not x
                else:
                    fuera.append(letra)
            f["d"] = " ".join(fuera)
        esq.append(f)
    return o + dereito + esq


def seco():
    """Una niña ya seca, envuelta en su toalla, al sol."""
    o = fora(82) + sol(136, 20, 11)
    o += [R(50, 52, 60, 54, 16, "#2dd4bf", "#0f766e", 3)] + cabeza(80, 34, 19, "nino")
    o += [L("M56 62 L104 100 M104 62 L84 78", "#0f766e", 2.5)]
    o += tubo([(56, 68), (74, 72)], PEL, PELB, 7) + tubo([(104, 68), (88, 72)], PEL, PELB, 7)
    return o + [L("M118 48 L130 54 M116 60 L130 66 M30 48 L42 42", "#f59e0b", 3)]


def papa():
    """Un papá con su niña en brazos."""
    o = dentro(90)
    o += [R(44, 58, 58, 48, 16, *AZUL, 3)] + cabeza(70, 34, 20, "home")
    o += [R(92, 50, 26, 34, 11, *VERM, 2.5)] + cabeza(106, 36, 13, "nino", "#7c2d12")
    o += tubo([(98, 48), (80, 58)], PEL, PELB, 5) + tubo([(52, 70), (70, 88), (112, 80)], *AZUL, 10) + [E(115, 79, 6, 6, PEL, PELB, 2)]
    return o + corazon(136, 24, .6)


def de_pe():
    """Un niño de pie, al lado de una silla vacía."""
    o = dentro(82)
    o += tubo([(110, 90), (110, 34)], "#b45309", "#78350f", 6) + tubo([(110, 64), (138, 64), (138, 90)], "#b45309", "#78350f", 6)
    o += depe(60, 95, 84, "nino", VERM)
    return o + flecha((26, 86), (26, 24), "#15803d", 6)


def mil():
    """Un cielo con muchísimas estrellas: mil y más."""
    o = fondo("#1e1b4b")
    for i in range(16):
        for j in range(10):
            x, y = 6 + i * 9.9 + (4 if j % 2 else 0), 6 + j * 9.8
            if x < 157:
                o.append(E(round(x + ((i * 7 + j * 3) % 5 - 2) * .8, 1), round(y + ((i * 3 + j * 5) % 5 - 2) * .8, 1), 1.5 + (i * j) % 3 * .6, 1.5 + (i * j) % 3 * .6,
                           ("#fde047", "#ffffff", "#93c5fd")[(i + j) % 3]))
    return o


def seguir():
    """Dos patitos que siguen a su mamá pata."""
    o = fora(74)

    def pato(x, y, s, cor, borde):
        return [P([(x - 18 * s, y - 3 * s), (x - 27 * s, y - 10 * s), (x - 14 * s, y - 9 * s)], cor, borde, 2), E(x, y, 20 * s, 12 * s, cor, borde, 2.5),
                E(x + 15 * s, y - 16 * s, 9 * s, 9 * s, cor, borde, 2.5), P([(x + 23 * s, y - 18 * s), (x + 33 * s, y - 14 * s), (x + 23 * s, y - 11 * s)], "#f97316", "#9a3412", 1.5),
                E(x + 17 * s, y - 18 * s, 1.8 * s, 1.8 * s, TINTA), L(f"M{x - 4 * s} {y + 11 * s} L{x - 4 * s} {y + 19 * s} M{x + 5 * s} {y + 11 * s} L{x + 5 * s} {y + 19 * s}", "#f97316", 3)]
    o += pato(114, 58, 1.15, "#ffffff", "#475569") + pato(64, 74, .62, "#fde047", "#a16207") + pato(28, 74, .62, "#fde047", "#a16207")
    return o + flecha((22, 24), (76, 24), "#1e3a8a", 5)


def musico():
    """Un músico que toca la trompeta."""
    o = dentro(90)
    o += [R(38, 56, 46, 50, 14, *MORADO, 3)] + cabeza(61, 35, 19, "home", boca=False)
    o += tubo([(70, 46), (112, 46)], "#facc15", "#a16207", 5) + [P([(110, 46), (138, 28), (138, 64)], "#facc15", "#a16207", 3), R(82, 49, 20, 12, 5, None, "#a16207", 3)]
    o += tubo([(80, 66), (98, 60), (92, 50)], PEL, PELB, 6) + tubo([(46, 66), (62, 74), (80, 56)], PEL, PELB, 6)
    return o + nota(118, 20, "#7c3aed") + nota(146, 22, "#7c3aed")


def xogar():
    """Niños que juegan: uno con la pelota y otra en el tobogán."""
    o = fora(80)
    o += tubo([(104, 86), (104, 30)], "#475569", "#1e293b", 4) + tubo([(94, 86), (94, 30)], "#475569", "#1e293b", 4)
    o += [L("M94 42 L104 42 M94 54 L104 54 M94 66 L104 66", "#475569", 3)] + tubo([(100, 34), (112, 36), (144, 80), (156, 82)], "#facc15", "#a16207", 9)
    o += tubo([(118, 38), (134, 56)], "#2563eb", "#1e3a8a", 6) + tubo([(118, 38), (120, 24)], *MORADO, 11) + tubo([(120, 28), (132, 18)], PEL, PELB, 4)
    o += [E(121, 13, 8, 8, PEL, PELB, 2.5), F("M113 12 C113 1 130 1 129 12 C124 7 118 7 113 12 Z", "#7c2d12"), E(121, 13, 1.3, 1.6, TINTA), E(126, 13, 1.3, 1.6, TINTA), L("M120 17 Q123 19.5 126 17", "#9a3412", 1.5)]
    o += perfil(34, 38, [[(14, -8), (22, -16)], [(-12, -8)]], [[(10, 8), (18, 14)], [(-5, 24)]], VERM, "#5a3a1a", r=11, alt=1.1)
    return o + balon(66, 72, 10)


def folla_verde():
    """Una hoja verde de árbol."""
    o = fondo(CEO)
    o += tubo([(26, 88), (52, 68)], "#92400e", "#451a03", 5)
    return o + [F("M48 72 C44 30 84 10 132 12 C134 60 104 92 48 72 Z", *VERDE, 3.5), L("M50 70 L116 26 M70 57 L68 36 M86 46 L88 24 M74 54 L98 62 M92 42 L116 48", "#bbf7d0", 3)]


def laranxa():
    """Una naranja entera y otra partida, con sus gajos."""
    o = dentro(78)
    o += [E(54, 54, 27, 26, *LARAN, 3), E(54, 30, 4, 3, "#15803d"), F("M56 30 C62 16 78 16 82 22 C76 32 64 34 56 30 Z", *VERDE, 2), E(44, 44, 5, 4, "#fcd34d")]
    o += [E(114, 62, 25, 25, "#f59e0b", "#b45309", 3), E(114, 62, 21, 21, "#fff7ed"), E(114, 62, 18.5, 18.5, "#fbbf24")]
    for k in range(4):
        t = k * math.pi / 4
        dx, dy = 19 * math.cos(t), 19 * math.sin(t)
        o.append(L(f"M{114 - dx:.1f} {62 - dy:.1f} L{114 + dx:.1f} {62 + dy:.1f}", "#fff7ed", 2.5))
    return o


def fondo_do_mar():
    """El fondo del mar, con una flecha que baja hasta la arena."""
    o = fondo("#38bdf8") + [R(-4, 0, 168, 14, 0, "#bae6fd"), L("M0 14 Q10 8 20 14 T40 14 T60 14 T80 14 T100 14 T120 14 T140 14 T160 14", "#ffffff", 3)]
    o += [F("M-4 80 Q40 70 80 80 Q120 88 164 76 L164 104 L-4 104 Z", "#fde68a", "#a16207", 2.5)]
    o += flecha((80, 20), (80, 76), "#dc2626", 7)
    o += [L("M24 82 Q16 68 24 56 Q32 46 24 36 M36 82 Q44 70 36 60", "#15803d", 5), E(132, 84, 13, 8, "#94a3b8", "#475569", 2)] + estrela(110, 88, 8, "#f97316")
    return o + [P([(122, 44), (112, 37), (112, 51)], *LARAN, 2), E(132, 44, 13, 8, *LARAN, 2), E(139, 42, 1.7, 1.7, TINTA)]


# ── Láminas que no se entendían a tamaño de tarjeta ────────────────────────
def man_aberta(x, y, s=1.0, k=1):
    """Una mano de frente con los cinco dedos separados; k, el lado del pulgar."""
    o = []
    for bx, dx, dy in ((-11, -17, -18), (-4, -6, -26), (4, 6, -26), (11, 17, -18)):
        o += tubo([(x + bx * s, y), (x + dx * s, y + dy * s)], PEL, PELB, 5.6 * s)
    o += tubo([(x + k * 9 * s, y + 10 * s), (x + k * 23 * s, y - 3 * s)], PEL, PELB, 7 * s)
    return o + [R(x - 14 * s, y - 5 * s, 28 * s, 28 * s, 9 * s, PEL, PELB, 3)]


def mans_abertas():
    """Dos manos abiertas."""
    o = fondo(CREMA) + suelo(90, *MADEIRA)
    for x, k in ((46, 1), (114, -1)):
        o += tubo([(x, 74), (x, 94)], *VERDE, 18)
        o += man_aberta(x, 50, 1.35, k)
    return o


def irmans(cal):
    """Dos hermanos de la mano; un círculo rodea a la persona que se nombra."""
    o = dentro(84)
    x = 50 if cal == "irma" else 110
    o.append(E(x, 50, 37, 47, "#fef9c3", "#f59e0b", 3.5))
    o += _nena(50, 94, 76) + depe(110, 94, 76, "nino", AZUL)
    return o + tubo([(65, 66), (80, 72), (95, 66)], PEL, PELB, 5)


def _nena(x, chan, h):
    o = depe(x, chan, h, "nino", ("#ec4899", "#9d174d"), "#7c2d12", saia=True)
    r = h * .17
    cy = chan - h + r
    for k in (-1, 1):
        o += [E(x + k * r * 1.25, cy + r * .5, r * .36, r * .62, "#7c2d12", "#111827", 1.5), E(x + k * r * 1.1, cy - r * .1, 2.4, 2.4, "#facc15", "#a16207", 1)]
    return o


def irma():
    return irmans("irma")


def irman():
    return irmans("irman")


def mirar():
    """Una niña mira de cerca una mariposa con sus manos como gafas."""
    o = fora(86)
    o += [R(18, 66, 58, 38, 14, *VERM, 3)] + cabeza(47, 40, 24, "nino")
    for k in (-1, 1):
        o += [E(47 + k * 10, 38, 9.5, 9.5, "#ffffff", PELB, 5), E(49 + k * 10, 38, 3.6, 3.6, TINTA)]
        o += tubo([(47 + k * 27, 76), (47 + k * 26, 52), (47 + k * 17, 44)], PEL, PELB, 6)
    for k in (-1, 1):
        o += [E(124 + k * 11, 34, 11, 13, *LARAN, 2.5), E(124 + k * 9, 52, 8, 9, *MORADO, 2.5)]
    return o + tubo([(124, 26), (124, 58)], TINTA, "#111827", 3) + [L("M78 40 L86 40 M92 40 L100 40", "#1e3a8a", 3.5), L("M124 26 L118 16 M124 26 L130 16", TINTA, 2)]


def ombros():
    """Un niño se toca los dos hombros con las manos."""
    o = dentro(92)
    o += [R(42, 62, 76, 42, 18, *AZUL, 3)] + cabeza(80, 32, 21, "nino")
    for k in (-1, 1):
        o += tubo([(80 + k * 38, 74), (80 + k * 50, 84), (80 + k * 34, 64)], PEL, PELB, 8)
        o += [E(80 + k * 31, 62, 8, 6, PEL, PELB, 2.5)] + flecha((80 + k * 62, 30), (80 + k * 44, 52), "#dc2626", 5)
    return o


def deda():
    """Un pie grande, con el dedo gordo señalado."""
    o = fondo(CREMA) + suelo(90, *MADEIRA) + pe(98, 46, 1.2)
    o += [E(77, 20, 13, 14, None, "#dc2626", 3.5)]
    return o + flecha((26, 48), (60, 27), "#dc2626", 6)


def animais():
    """Varios animales: un conejo, un perro, un pez y un pájaro."""
    o = fora(74) + can(40, 46, .95)
    o += [E(100, 74, 15, 12, "#ffffff", "#475569", 2.5)]
    for dx in (-5, 5):
        o += [E(112 + dx, 43, 4.5, 12, "#ffffff", "#475569", 2.2), E(112 + dx, 44, 1.6, 7, "#f9a8d4")]
    o += [E(112, 60, 10, 9, "#ffffff", "#475569", 2.5), E(109, 58, 1.7, 1.7, TINTA), E(116, 58, 1.7, 1.7, TINTA), E(112, 63, 2, 1.5, "#f472b6"), E(86, 76, 4.5, 4.5, "#ffffff", "#475569", 2)]
    o += [E(76, 20, 11, 7, *VERM, 2), E(87, 15, 6, 6, *VERM, 2), P([(92, 13), (100, 16), (92, 18)], "#f59e0b", "#b45309", 1.2), E(88, 14, 1.4, 1.4, TINTA), P([(66, 20), (55, 14), (57, 26)], *VERM, 2), P([(74, 18), (64, 6), (82, 14)], "#fca5a5", "#991b1b", 1.8)]
    return o + [E(140, 88, 24, 9, "#38bdf8", "#0369a1", 2), P([(148, 86), (156, 81), (156, 91)], *LARAN, 1.5), E(140, 86, 9, 5, *LARAN, 1.5), E(135, 85, 1.2, 1.2, TINTA)]


def cola():
    """Un gato de espaldas con la cola en alto y una flecha que la señala."""
    o = fora(80)
    o += [L("M100 78 C132 84 140 60 124 46 C112 36 118 20 132 22", "#7c2d12", 13), L("M100 78 C132 84 140 60 124 46 C112 36 118 20 132 22", "#f59e0b", 8)]
    o += [E(82, 70, 24, 22, "#f59e0b", "#7c2d12", 3), P([(64, 34), (62, 12), (78, 24)], "#f59e0b", "#7c2d12", 2.5), P([(100, 34), (102, 12), (86, 24)], "#f59e0b", "#7c2d12", 2.5), E(82, 36, 20, 17, "#f59e0b", "#7c2d12", 3)]
    o += [L("M76 22 L76 29 M82 20 L82 29 M88 22 L88 29 M70 62 L82 66 L94 62 M70 74 L82 78 L94 74", "#7c2d12", 2.5)]
    return o + flecha((156, 60), (140, 54), "#dc2626", 5)


def rei():
    """Un rey con su corona, su capa y su barba."""
    o = fondo("#ede9fe") + suelo(90, *MADEIRA)
    o.append(P([(46, 56), (114, 56), (130, 102), (30, 102)], *VERM, 3))
    o += [R(60, 54, 40, 48, 8, *MORADO, 3), L("M80 56 L80 100", "#fde047", 4)]
    o += cabeza(80, 38, 19, "home")
    o.append(F("M62 42 C62 66 98 66 98 42 C92 50 68 50 62 42 Z", "#e5e7eb", "#6b7280", 2))
    o += [L("M75 50 Q80 54 85 50", "#9a3412", 2.5), P([(60, 26), (58, 4), (70, 14), (80, 1), (90, 14), (102, 4), (100, 26)], "#facc15", "#a16207", 3)]
    return o + [E(80, 19, 3.4, 3.4, *VERM, 1.2), E(68, 20, 2.6, 2.6, *AZUL, 1), E(92, 20, 2.6, 2.6, *AZUL, 1)]


def rir():
    """Un niño se ríe a carcajadas con las manos en la barriga."""
    o = fondo("#fef9c3") + suelo(92, *MADEIRA)
    o += [R(50, 62, 60, 42, 17, *VERM, 3)] + cabeza(80, 36, 23, "nino", boca=False)
    o += [E(80, 48, 11, 8, "#7f1d1d", "#450a0a", 2), F("M71 45 L89 45 Q88 49 80 49 Q72 49 71 45 Z", "#ffffff"), E(80, 53, 6, 2.6, "#f87171")]
    o += tubo([(52, 72), (46, 86), (70, 86)], PEL, PELB, 7) + tubo([(108, 72), (114, 86), (90, 86)], PEL, PELB, 7)
    return o + [L("M38 20 L28 14 M36 34 L24 34 M40 48 L30 54 M122 20 L132 14 M124 34 L136 34 M120 48 L130 54", "#f59e0b", 4)]


def preto():
    """Dos amigos muy juntos, y otro lejos."""
    o = fora(80)
    o += depe(34, 94, 70, "nino", VERM) + depe(64, 94, 70, "nino", AZUL, "#1f2937") + depe(144, 84, 26, "nino", VERDE)
    return o + flecha((10, 12), (32, 12), "#dc2626", 5) + flecha((88, 12), (66, 12), "#dc2626", 5)


def niño_ovos():
    """Un nido con tres huevos sobre una rama."""
    o = fondo(CEO) + tubo([(-2, 84), (162, 76)], "#92400e", "#451a03", 10)
    for x, y in ((62, 44), (98, 44), (80, 40)):
        o.append(E(x, y, 12, 15, "#bae6fd", "#0369a1", 2.5))
    o.append(F("M34 48 C38 88 122 88 126 48 C106 58 54 58 34 48 Z", "#b45309", "#451a03", 3))
    o.append(L("M42 58 L74 70 M56 62 L94 76 M78 62 L110 70 M120 56 L88 72 M104 60 L66 76 M34 48 L26 42 M126 48 L134 42", "#fcd34d", 2.2))
    return o + [E(140, 66, 11, 6, *VERDE, 2), E(18, 72, 10, 6, *VERDE, 2)]


def soster():
    """Un niño sostiene la pelota con las dos manos."""
    o = dentro(92)
    o += [R(50, 58, 60, 46, 16, *AZUL, 3)] + cabeza(80, 28, 19, "nino") + balon(80, 70, 19)
    for k in (-1, 1):
        o += tubo([(80 + k * 30, 66), (80 + k * 36, 84), (80 + k * 20, 80)], PEL, PELB, 7) + [E(80 + k * 18, 77, 6, 7, PEL, PELB, 2.5)]
    return o


def lunares():
    """Un perro blanco con lunares negros y un pañuelo de lunares."""
    o = fora(82)
    o += [E(92, 66, 32, 20, "#ffffff", "#334155", 3)] + tubo([(122, 58), (138, 42)], "#ffffff", "#334155", 6)
    for x in (70, 84, 102, 114):
        o += tubo([(x, 80), (x, 93)], "#ffffff", "#334155", 7)
    o += [E(52, 40, 21, 19, "#ffffff", "#334155", 3), E(33, 42, 7, 14, "#1f2937"), E(71, 42, 7, 14, "#1f2937")]
    for x, y, r in ((82, 60, 5), (98, 70, 5), (106, 56, 4.5), (116, 68, 4), (90, 76, 3.5), (58, 30, 4), (44, 50, 3)):
        o.append(E(x, y, r, r * .9, "#1f2937"))
    o += [E(45, 38, 2.6, 2.6, TINTA), E(59, 38, 2.6, 2.6, TINTA), E(52, 47, 4.5, 3.2, TINTA)]
    return o + [P([(38, 58), (72, 58), (55, 78)], *VERM, 2.5), E(48, 63, 2.4, 2.4, "#ffffff"), E(60, 63, 2.4, 2.4, "#ffffff"), E(55, 70, 2.4, 2.4, "#ffffff")]


def condutor():
    """La conductora del autobús, con las manos en el volante."""
    o = fondo("#bae6fd") + [R(4, 4, 152, 92, 12, "#fde047", "#a16207", 4), R(16, 12, 128, 58, 8, "#e0f2fe", "#1e3a8a", 3)]
    o += [R(54, 58, 52, 34, 14, *AZUL, 3)] + cabeza(80, 38, 17, "muller", "#7c2d12")
    o += [P([(63, 27), (65, 15), (95, 15), (97, 27)], *AZUL, 2.5), R(60, 25, 40, 5, 2, "#1e3a8a")]
    o += [E(80, 78, 23, 15, None, "#1f2937", 6), L("M58 78 L102 78 M80 78 L80 92", "#1f2937", 4), E(80, 78, 5, 4, "#1f2937")]
    return o + [E(58, 74, 6, 6, PEL, PELB, 2.5), E(102, 74, 6, 6, PEL, PELB, 2.5)]


def levar_posto():
    """Un niño vestido con gorro, bufanda, abrigo y botas."""
    o = fora(84)
    o += [R(62, 78, 14, 18, 3, *LARAN, 2.5), R(84, 78, 14, 18, 3, *LARAN, 2.5), P([(58, 48), (102, 48), (110, 84), (50, 84)], *VERDE, 3)]
    o += tubo([(58, 54), (44, 72)], *VERDE, 10) + tubo([(102, 54), (116, 72)], *VERDE, 10) + [E(42, 76, 6, 6, *MORADO, 2.5), E(118, 76, 6, 6, *MORADO, 2.5)]
    o += cabeza(80, 32, 16, "nino") + [F("M63 28 C62 6 98 6 97 28 Z", *VERM, 2.5), R(61, 24, 38, 7, 3, "#fca5a5", "#991b1b", 2)]
    o += [R(64, 46, 32, 9, 4, *AZUL, 2.5), R(86, 52, 9, 18, 3, *AZUL, 2.5), L("M80 58 L80 82", "#15803d", 2.5)]
    return o + [E(75, 66, 2, 2, "#fde047"), E(75, 76, 2, 2, "#fde047")]


def respirar():
    """Una niña con los ojos cerrados: el aire entra y sale."""
    o = fondo(CEO) + suelo(92)
    o += [R(46, 64, 56, 38, 16, *VERDE, 3), E(74, 38, 23, 23, PEL, PELB, 3), F("M50 36 C48 6 100 6 98 36 C86 22 62 22 50 36 Z", "#5a3a1a", "#111827", 1.5)]
    o += [L("M61 38 Q66 43 70 38 M79 38 Q83 43 88 38", TINTA, 2.6), E(75, 45, 3, 2.4, "#eab08a", PELB, 1.2), L("M69 52 Q75 57 81 52", "#9a3412", 2.5)]
    o += tubo([(48, 72), (56, 86), (70, 82)], PEL, PELB, 6) + tubo([(100, 72), (92, 88), (78, 86)], PEL, PELB, 6)
    o += flecha((146, 30), (104, 40), "#0284c7", 5) + flecha((104, 56), (146, 66), "#38bdf8", 5)
    return o + [L("M118 20 Q128 14 138 18 M120 76 Q130 82 142 78", "#7dd3fc", 3)]


def pel():
    """Una mano que acaricia la piel del brazo."""
    o = dentro(84)
    o += tubo([(30, 66), (126, 66)], PEL, PELB, 24) + [R(-4, 48, 34, 36, 5, *VERM, 3), E(134, 66, 14, 13, PEL, PELB, 3)]
    for dy in (-7, 0, 7):
        o += tubo([(140, 66 + dy), (154, 66 + dy * 1.2)], PEL, PELB, 5)
    o += tubo([(112, 6), (90, 34)], *AZUL, 14)
    for dx in (-13, -5, 3, 11):
        o += tubo([(82 + dx * .5, 42), (74 + dx, 58)], PEL, PELB, 5)
    return o + [E(84, 40, 13, 9, PEL, PELB, 2.5), L("M46 46 Q56 42 64 46 M100 48 Q110 44 118 48", "#f59e0b", 3)]


def pequeniño():
    """Un pollito muy pequeño al lado de una gallina grande."""
    o = fora(82)
    o += [P([(66, 52), (46, 30), (52, 62)], "#ffffff", "#475569", 2.5), E(84, 60, 30, 23, "#ffffff", "#475569", 3), E(108, 34, 15, 14, "#ffffff", "#475569", 3), E(102, 46, 11, 13, "#ffffff")]
    o += [P([(98, 24), (100, 10), (107, 18), (113, 9), (117, 24)], *VERM, 2), P([(121, 32), (133, 37), (121, 41)], "#f59e0b", "#b45309", 2), E(112, 32, 2.2, 2.2, TINTA), E(118, 46, 4, 5, *VERM, 1.5)]
    o += [L("M76 82 L76 93 M92 82 L92 93", "#f59e0b", 4), F("M66 56 Q84 74 98 56 Q84 62 66 56 Z", "#e2e8f0", "#475569", 2)]
    o += [E(30, 84, 7, 6, "#fde047", "#a16207", 2), E(34, 76, 5, 5, "#fde047", "#a16207", 2), E(35.5, 75, 1, 1, TINTA), P([(38, 75), (43, 77), (38, 79)], "#f97316")]
    return o + flecha((30, 40), (32, 66), "#dc2626", 5)


def comba():
    """Una niña que salta a la comba."""
    o = fora(86)
    o += [L("M52 50 C34 -2 126 -2 108 50", "#dc2626", 4), E(80, 92, 17, 3, "#3f7d2e")]
    o += depe(80, 86, 62, "nino", MORADO, "#7c2d12", brazos=False)
    for k in (-1, 1):
        o += tubo([(80 + k * 9, 46), (80 + k * 26, 52)], PEL, PELB, 5) + tubo([(80 + k * 28, 56), (80 + k * 28, 46)], "#facc15", "#a16207", 4)
    return o + [L("M60 90 L56 84 M100 90 L104 84", "#1e3a8a", 3)]


def capucha():
    """Un niño con la capucha del abrigo puesta bajo la nieve."""
    o = fondo("#dbeafe") + suelo(92, "#ffffff", "#94a3b8")
    o += [R(44, 64, 72, 38, 18, *AZUL, 3), E(80, 40, 33, 34, *AZUL, 3.5), E(80, 43, 25, 26, "#ffffff", "#93c5fd", 3)] + cabeza(80, 44, 18, "nino")
    o += [L("M72 72 L72 88 M88 72 L88 88", "#ffffff", 3), E(72, 90, 2.6, 2.6, "#ffffff"), E(88, 90, 2.6, 2.6, "#ffffff"), P([(74, 8), (86, 8), (80, -1)], *AZUL, 2)]
    for x, y in ((16, 20), (30, 48), (14, 74), (144, 18), (130, 44), (148, 70), (48, 8), (118, 6)):
        o.append(E(x, y, 3.2, 3.2, "#ffffff", "#60a5fa", 1.5))
    return o


def roupa_tendida():
    """Ropa tendida: camiseta, pantalón, vestido y calcetín."""
    o = fora(86) + [L("M0 16 Q80 24 160 16", "#475569", 2.5)]
    o += [P([(10, 24), (18, 20), (32, 20), (40, 24), (46, 36), (38, 40), (36, 34), (36, 60), (14, 60), (14, 34), (12, 40), (4, 36)], *VERM, 2.5)]
    o += [P([(54, 22), (82, 22), (86, 72), (72, 72), (68, 40), (64, 72), (50, 72)], *AZUL, 2.5)]
    o += [P([(96, 22), (114, 22), (114, 38), (124, 66), (86, 66), (96, 38)], "#ec4899", "#9d174d", 2.5), P([(132, 21), (144, 20), (144, 46), (156, 50), (156, 58), (132, 58)], *VERDE, 2.5)]
    for x in (18, 34, 58, 78, 98, 112, 138):
        o.append(R(x - 2, 13, 4, 10, 1, "#fde047", "#a16207", 1.2))
    return o + [L("M14 46 L36 46", "#fecaca", 4), E(105, 52, 2.5, 2.5, "#ffffff"), E(97, 58, 2.5, 2.5, "#ffffff"), E(113, 58, 2.5, 2.5, "#ffffff")]


def camisa():
    """Una camisa con cuello, botones y bolsillo."""
    o = fondo("#fef9c3")
    o.append(P([(56, 14), (104, 14), (134, 30), (146, 62), (124, 70), (114, 48), (114, 94), (46, 94), (46, 48), (36, 70), (14, 62), (26, 30)], "#93c5fd", "#1e3a8a", 3.5))
    o += [P([(56, 14), (80, 34), (66, 42), (52, 20)], "#ffffff", "#1e3a8a", 2.5), P([(104, 14), (80, 34), (94, 42), (108, 20)], "#ffffff", "#1e3a8a", 2.5), L("M80 34 L80 94", "#1e3a8a", 2.5), R(90, 52, 18, 18, 2, "#bfdbfe", "#1e3a8a", 2)]
    return o + [E(76, y, 2.8, 2.8, "#ffffff", "#1e3a8a", 1.5) for y in (46, 59, 72, 85)]


def baixiño():
    """Un niño habla muy bajito, con la mano junto a la boca."""
    o = fondo("#e0e7ff") + suelo(90, *MADEIRA)
    o += [R(26, 64, 52, 38, 15, *MORADO, 3)] + cabeza(54, 40, 22, "nino", boca=False)
    o += [E(62, 50, 3.4, 2.8, "#9a3412")] + tubo([(76, 76), (84, 62), (76, 50)], PEL, PELB, 6) + [E(75, 47, 5, 9, PEL, PELB, 2.5)]
    o += [L("M92 44 Q96 49 92 54", "#6366f1", 3), L("M100 42 Q105 49 100 56", "#a5b4fc", 2.5)]
    return o + [E(134, 84, 11, 9, "#fdba74", "#7c2d12", 2.5), E(134, 70, 9, 8, "#fdba74", "#7c2d12", 2.5), P([(126, 66), (126, 57), (132, 63)], "#fdba74", "#7c2d12", 2), P([(142, 66), (142, 57), (136, 63)], "#fdba74", "#7c2d12", 2),
                L("M129 70 Q131 72 133 70 M135 70 Q137 72 139 70", TINTA, 1.6)]


def botas_de_choiva():
    """Unas botas de lluvia amarillas en un charco."""
    o = fora(76) + [E(80, 90, 62, 9, "#38bdf8", "#0369a1", 2.5)]
    for x in (42, 90):
        o.append(P([(x, 26), (x + 24, 26), (x + 24, 66), (x + 38, 72), (x + 40, 86), (x, 86)], "#facc15", "#a16207", 3))
        o += [R(x - 2, 22, 28, 9, 3, "#fef08a", "#a16207", 2.5), R(x - 1, 83, 42, 6, 2, "#a16207")]
    for x, y in ((18, 14), (34, 34), (78, 10), (130, 16), (146, 40), (120, 44)):
        o.append(E(x, y, 2.6, 4.4, "#38bdf8", "#0284c7", 1.2))
    return o


DEBUXOS = {
    "pal_captain": (capitan, "La capitana de un equipo, con su brazalete, delante de sus compañeros.", ["capitana", "equipo"]),
    "pal_sentido_a_terra": (a_terra, "El planeta Tierra con la Luna.", ["la Tierra"]),
    "pal_cur_dirty_water": (auga_sucia, "Un vaso de agua sucia al lado de uno limpio.", ["agua sucia"]),
    "pal_old": (vello, "Un libro viejo, roto y con polvo.", ["viejo"]),
    "pal_change": (cambiar, "Un barco gastado y el mismo barco recién pintado.", ["cambiar"]),
    "pal_cur_born": (nacer, "Una mamá con su bebé recién nacido.", ["nacer"]),
    "pal_cur_festival": (festa_da_rua, "Una fiesta en la calle con banderines y baile.", ["fiesta"]),
    "pal_pal_snow": (neve, "Nieve que cae sobre la casa y los árboles.", ["nieve"]),
    "pal_cur_night_sky": (ceo_de_noite, "El cielo de noche con estrellas y luna.", ["cielo de noche"]),
    "pal_cur_asleep": (durmido, "Un niño dormido en su cama.", ["dormido"]),
    "pal_cur_notice": (decatarse, "Una niña que se da cuenta de que hay una mariquita.", ["darse cuenta"]),
    "pal_cur_burn": (queimar, "Un tronco que se quema en la hoguera.", ["quemar"]),
    "pal_cur_sea_bird": (gaivota, "Una gaviota que vuela sobre el mar.", ["ave marina"]),
    "pal_cur_wild": (silvestre, "Flores que crecen solas en el monte.", ["salvaje", "flor"]),
    "pal_cur_net": (rede, "Una red de pesca con peces.", ["red"]),
    "pal_cur_skate": (patinar, "Un niño que patina sobre el hielo.", ["patinar"]),
    "pal_left": (esquerda, "Un niño de espaldas señala la izquierda.", ["izquierda"]),
    "pal_right": (dereita, "Un niño de espaldas señala la derecha.", ["derecha"]),
    "pal_cur_season": (estacions, "El mismo árbol en primavera, verano, otoño e invierno.", ["estación"]),
    "pal_cape": (capa, "Una niña con una capa roja al viento.", ["capa"]),
    "pal_cur_proud": (orgulloso, "Un niño orgulloso de la torre que ha hecho.", ["orgulloso"]),
    "pal_cur_outside": (fora_da_casa, "Una niña que sale de casa al jardín.", ["fuera"]),
    "pal_cur_band": (banda, "Tres niños que tocan juntos en una banda.", ["banda"]),
    "pal_feed": (dar_de_comer, "Una niña que da de comer a su perro.", ["dar de comer"]),
    "pal_cur_bathroom": (cuarto_de_bano, "Un cuarto de baño con lavabo, váter y bañera.", ["cuarto de baño"]),
    "pal_hat": (gorro, "Un niño con un gorro de lana rojo.", ["gorro"]),
    "pal_cur_same_sound": (o_mesmo_son, "Dos campanas iguales que suenan igual.", ["el mismo sonido"]),
    "pal_cur_new_school": (escola_nova, "Una niña con mochila llega a su escuela nueva.", ["escuela nueva"]),
    "pal_crimson_leaf": (folla_carmesi, "Una mano enseña una hoja carmesí.", ["hoja carmesí"]),
    "pal_cup": (vaso, "Un vaso azul con asa y una estrella.", ["vaso"]),
    "pal_cur_toy_boat": (barquiño, "Un barquito de juguete en la bañera.", ["barquito"]),
    "pal_stay": (quedarse, "Un perro que se queda quieto ante la mano.", ["quedarse"]),
    "pal_cur_fruit": (froita, "Un frutero con varias frutas.", ["fruta"]),
    "pal_cur_glove": (luva, "Un guante.", ["guante"]),
    "pal_gloves": (luvas, "Un par de guantes.", ["guantes"]),
    "pal_cur_bedroom": (dormitorio, "Un dormitorio con cama, lámpara y ventana.", ["dormitorio"]),
    "pal_feet": (pes, "Dos pies descalzos.", ["pies"]),
    "pal_dry": (seco, "Una niña seca, envuelta en su toalla, al sol.", ["seco", "toalla"]),
    "pal_daddy": (papa, "Un papá con su niña en brazos.", ["papá"]),
    "pal_stand": (de_pe, "Un niño de pie al lado de una silla vacía.", ["estar de pie"]),
    "pal_cur_thousand": (mil, "Un cielo con muchísimas estrellas.", ["mil"]),
    "pal_follow": (seguir, "Dos patitos que siguen a su mamá.", ["seguir"]),
    "pal_cur_musician": (musico, "Un músico que toca la trompeta.", ["músico"]),
    "pal_cur_play": (xogar, "Niños que juegan con la pelota y el tobogán.", ["jugar"]),
    "pal_sentido_folla_verde": (folla_verde, "Una hoja verde.", ["hoja"]),
    "pal_sentido_laranxa": (laranxa, "Una naranja entera y otra partida.", ["naranja"]),
    "pal_cur_bottom": (fondo_do_mar, "El fondo del mar, con arena, algas y un pez.", ["fondo"]),
    "pal_hands": (mans_abertas, "Dos manos abiertas.", ["manos"]),
    "pal_sister": (irma, "Una niña de la mano de su hermano, señalada ella.", ["hermana"]),
    "pal_brother": (irman, "Un niño de la mano de su hermana, señalado él.", ["hermano"]),
    "pal_look": (mirar, "Una niña que mira una mariposa.", ["mirar"]),
    "pal_shoulders": (ombros, "Un niño se toca los hombros.", ["hombros"]),
    "pal_toe": (deda, "Un pie con el dedo gordo señalado.", ["dedo del pie"]),
    "pal_animal": (animais, "Un perro, un conejo, un pájaro y un pez.", ["animal"]),
    "pal_tail": (cola, "Un gato con la cola en alto.", ["cola"]),
    "pal_king": (rei, "Un rey con corona y capa.", ["rey"]),
    "pal_laugh": (rir, "Un niño que se ríe con las manos en la barriga.", ["reír"]),
    "pal_near": (preto, "Dos amigos muy cerca y otro lejos.", ["cerca"]),
    "pal_nest": (niño_ovos, "Un nido con tres huevos.", ["nido"]),
    "pal_hold": (soster, "Un niño que sostiene una pelota.", ["sostener"]),
    "pal_spotted": (lunares, "Un perro con lunares.", ["lunares"]),
    "pal_driver": (condutor, "La conductora del autobús con el volante.", ["conductor"]),
    "pal_wear": (levar_posto, "Un niño con gorro, bufanda, abrigo y botas puestos.", ["llevar puesto"]),
    "pal_breathe": (respirar, "Una niña que respira: el aire entra y sale.", ["respirar"]),
    "pal_skin": (pel, "Una mano que acaricia la piel del brazo.", ["piel"]),
    "pal_little": (pequeniño, "Un pollito pequeñito junto a una gallina.", ["pequeñito"]),
    "pal_skip": (comba, "Una niña que salta a la comba.", ["saltar a la comba"]),
    "pal_hood": (capucha, "Un niño con la capucha puesta.", ["capucha"]),
    "pal_cur_clothes": (roupa_tendida, "Ropa tendida: camiseta, pantalón, vestido y calcetín.", ["ropa"]),
    "pal_cur_shirt": (camisa, "Una camisa con botones.", ["camisa"]),
    "pal_cur_quietly": (baixiño, "Un niño que habla bajito junto a un gato dormido.", ["bajito"]),
    "pal_rain_boots": (botas_de_choiva, "Unas botas de lluvia en un charco.", ["botas de lluvia"]),
}
