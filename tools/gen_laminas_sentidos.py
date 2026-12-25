#!/usr/bin/env python3
"""Las láminas del sentido que pide la escena (tools/escenas/sentidos.txt):
la ola no es una mano que saluda ni la roca es mecer. Mismo formato vectorial
del set (lienzo 160×100, sin texto) y mismos trazos que gen_laminas_palabras.

Uso: python3 tools/gen_laminas_sentidos.py [--check]"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_laminas_palabras import E, F, L, LAMINAS, P, PEL, PELB, R, frecha, nino, tubo  # noqa: E402


def fondo(cor):
    return [R(0, 0, 160, 100, 0, cor)]


def ola():
    o = fondo("#e0f2fe")
    # una sola ola, grande y rizada: el mar (pal_sea) son dos pequeñas
    o.append(F("M8 92 C34 88 40 16 92 12 C128 10 144 38 130 54 C122 64 104 58 108 46 "
               "C86 44 80 68 96 80 C110 90 134 82 154 92 Z", "#0ea5e9", "#075985", 3))
    o.append(L("M34 80 C44 50 60 28 90 24", "#7dd3fc", 5))
    for x, y, r in ((96, 14, 7), (110, 17, 8), (123, 26, 8), (131, 38, 7), (130, 50, 6), (110, 46, 4)):
        o.append(E(x, y, r, r, "#ffffff", "#7dd3fc", 1.5))
    o.append(F("M0 88 Q20 80 40 88 T80 88 T120 88 T160 88 L160 100 L0 100 Z", "#38bdf8", "#0284c7", 2.5))
    return o


def afundirse():
    o = fondo("#e0f2fe")
    o.append(F("M0 30 Q20 24 40 30 T80 30 T120 30 T160 30 L160 100 L0 100 Z", "#38bdf8", "#0284c7", 3))
    # una llave que baja al fondo, con sus burbujas
    for x, y, r in ((62, 22, 5), (52, 40, 4), (60, 54, 3)):
        o.append(E(x, y, r, r, "#e0f2fe", "#075985", 2))
    o += tubo([(84, 50), (108, 80)], "#fbbf24", "#92400e", 6)
    o += tubo([(100, 70), (112, 62)], "#fbbf24", "#92400e", 4) + tubo([(108, 80), (120, 72)], "#fbbf24", "#92400e", 4)
    o.append(E(77, 42, 13, 13, "#fbbf24", "#92400e", 3))
    o.append(E(77, 42, 5, 5, "#38bdf8", "#92400e", 2))
    o += frecha((134, 36), (134, 84), "#1e3a8a", 6)
    o.append(L("M6 94 Q40 90 80 94 T154 94", "#b45309", 5))
    return o


def rocha():
    o = fondo("#38bdf8")
    o.append(F("M0 82 Q40 76 80 82 T160 82 L160 100 L0 100 Z", "#fde68a", "#d97706", 2.5))
    o.append(P([(30, 86), (40, 50), (62, 30), (88, 36), (104, 24), (124, 46), (134, 86)], "#78716c", "#44403c", 3))
    o.append(P([(62, 30), (88, 36), (80, 56), (56, 52)], "#a8a29e"))
    o.append(P([(104, 24), (124, 46), (108, 54), (96, 40)], "#a8a29e"))
    o.append(L("M80 56 L76 74 M108 54 L116 70", "#44403c", 2.5))
    for x in (18, 144):
        o.append(L(f"M{x} 88 Q{x - 9} 72 {x} 60 Q{x + 9} 48 {x} 36", "#15803d", 5))
    for x, y, r in ((28, 22, 4), (38, 12, 3), (142, 18, 4)):
        o.append(E(x, y, r, r, "#e0f2fe", "#075985", 1.5))
    return o


def letra():
    o = fondo("#dbeafe")
    o.append(R(40, 6, 80, 88, 10, "#ffffff", "#1e3a8a", 4))
    # la A, grande: trazos, no texto
    o.append(L("M57 80 L80 20 L103 80", "#e11d48", 11))
    o.append(L("M67 58 L93 58", "#e11d48", 10))
    return o


def alto():
    o = fondo("#e0f2fe")
    o.append(R(0, 90, 160, 10, 0, "#86c96a", "#3f7d2e", 2))
    # la casa queda abajo y pequeña; el globo, arriba del todo
    o.append(R(34, 72, 30, 18, 1, "#fde68a", "#92400e", 2.5))
    o.append(P([(30, 73), (49, 58), (68, 73)], "#ef4444", "#991b1b", 2.5))
    o.append(R(45, 79, 8, 11, 0, "#92400e"))
    o.append(L("M108 36 Q114 46 108 54", "#475569", 2))
    o.append(E(108, 20, 15, 17, "#8b5cf6", "#5b21b6", 3))
    o.append(E(103, 14, 4, 6, "#ddd6fe"))
    o.append(P([(104, 40), (108, 35), (112, 40)], "#8b5cf6", "#5b21b6", 2))
    o += [E(48, 20, 12, 6, "#ffffff", "#cbd5e1", 2), E(58, 24, 10, 5, "#ffffff", "#cbd5e1", 2)]
    o += frecha((140, 86), (140, 14), "#1e3a8a", 6)
    return o


def curto():
    # la pareja de pal_long: la misma serpiente, muy pequeña
    o = fondo("#e0f2fe")
    o.append(R(0, 74, 160, 26, 0, "#86c96a"))
    o.append(L("M0 74 L160 74", "#3f7d2e", 2))
    o.append(L("M62 62 Q71 55 80 62 T96 61", "#22c55e", 9))
    o.append(E(98, 61, 7, 6, "#15803d"))
    o.append(E(100, 59, 1.8, 1.8, "#ffffff"))
    o += frecha((80, 36), (58, 36), "#1e3a8a", 4) + frecha((80, 36), (106, 36), "#1e3a8a", 4)
    o.append(L("M54 26 L54 70 M110 26 L110 70", "#94a3b8", 2))
    return o


def cepillar():
    o = fondo("#fef3c7")
    o.append(E(66, 50, 38, 40, PEL, PELB, 3))
    o.append(F("M28 44 C24 -2 110 -2 104 44 C88 20 46 22 28 44 Z", "#5a3a1a"))
    o += [E(52, 42, 3.5, 4.5, "#1f2937"), E(80, 42, 3.5, 4.5, "#1f2937")]
    o.append(R(46, 58, 40, 20, 9, "#7f1d1d", "#9a3412", 2.5))  # la boca, abierta
    o.append(R(50, 59, 32, 7, 2, "#ffffff"))
    o += tubo([(70, 70), (128, 70)], "#3b82f6", "#1e3a8a", 6)  # el cepillo, en los dientes
    o.append(R(58, 66, 22, 6, 1, "#ffffff", "#0284c7", 1.5))
    o += tubo([(150, 100), (130, 80)], "#ef4444", "#991b1b", 12)
    o.append(E(126, 72, 10, 9, PEL, PELB, 2.5))
    for x, y, r in ((44, 66, 5), (40, 76, 4), (88, 80, 4)):
        o.append(E(x, y, r, r, "#ffffff", "#7dd3fc", 1.5))
    o += [L("M96 56 L124 56", "#1e3a8a", 3), L("M104 48 L130 48", "#1e3a8a", 3)]  # va y viene
    return o


def veleiro():
    o = fondo("#e0f2fe")
    for x, alto_ in ((50, 14), (82, 6), (114, 18)):
        o.append(L(f"M{x} 70 L{x} {alto_}", "#78350f", 4))
        o.append(P([(x, alto_), (x + 14, alto_ + 4), (x, alto_ + 8)], "#ef4444", "#991b1b", 1.5))
        o.append(F(f"M{x - 13} {alto_ + 11} L{x + 13} {alto_ + 11} Q{x + 19} {alto_ + 22} {x + 13} {alto_ + 32} "
                   f"L{x - 13} {alto_ + 32} Q{x - 7} {alto_ + 22} {x - 13} {alto_ + 11} Z", "#fef9c3", "#a16207", 2.5))
    o.append(P([(14, 58), (38, 66), (124, 66), (150, 52), (136, 86), (36, 86)], "#92400e", "#451a03", 3))
    o.append(L("M28 74 L140 74", "#fbbf24", 3))
    for x in (52, 72, 92, 112):
        o.append(E(x, 80, 3, 3, "#451a03"))
    o.append(F("M0 84 Q20 76 40 84 T80 84 T120 84 T160 84 L160 100 L0 100 Z", "#38bdf8", "#0284c7", 2.5))
    return o


def suelo(y, cor="#86c96a", borde="#3f7d2e"):
    return [R(-4, y, 168, 104 - y, 0, cor, borde, 2)]


def rio():
    o = fondo("#86c96a")
    # el agua baja entre las dos orillas, de arriba abajo
    o.append(F("M66 0 C96 24 40 52 34 100 L124 100 C112 60 134 30 94 0 Z", "#38bdf8", "#a16207", 5))
    o.append(L("M76 22 Q84 27 92 22 M66 56 Q75 61 84 56 M70 82 Q81 88 92 82", "#e0f2fe", 3))
    for x, y in ((22, 30), (140, 62)):
        o += tubo([(x, y + 14), (x, y + 2)], "#92400e", "#451a03", 4)
        o.append(E(x, y - 8, 13, 13, "#15803d", "#14532d", 2.5))
    return o


def piscina():
    o = fondo("#e7e5e4")
    o.append(R(14, 18, 132, 72, 10, "#38bdf8", "#f8fafc", 9))
    o.append(R(9, 13, 142, 82, 13, None, "#64748b", 2.5))
    o.append(L("M30 46 Q40 52 50 46 Q60 40 70 46 M44 68 Q54 74 64 68 Q74 62 84 68", "#e0f2fe", 3))
    # la escalerilla que sube por el borde
    o.append(L("M110 56 L110 14 Q110 5 118 5 M132 56 L132 14 Q132 5 140 5", "#334155", 5))
    o.append(L("M110 30 L132 30 M110 42 L132 42 M110 54 L132 54", "#334155", 4))
    return o


def costa():
    o = fondo("#e0f2fe")
    o.append(F("M0 58 Q20 52 40 58 T80 58 T120 58 T160 58 L160 100 L0 100 Z", "#38bdf8", "#0284c7", 2.5))
    # la tierra entra desde la izquierda: hierba, acantilado y playa
    o.append(P([(0, 34), (52, 30), (60, 70), (0, 74)], "#b45309", "#78350f", 3))
    o.append(F("M0 30 Q26 22 54 30 L52 36 L0 40 Z", "#86c96a", "#3f7d2e", 2.5))
    o.append(F("M0 70 C40 62 64 70 96 100 L0 100 Z", "#fde68a", "#d97706", 2.5))
    o.append(L("M16 42 L14 62 M36 40 L40 64", "#78350f", 2.5))
    o.append(R(24, 6, 12, 22, 2, "#ffffff", "#334155", 2.5))
    o.append(R(24, 14, 12, 7, 0, "#ef4444"))
    o.append(P([(22, 7), (30, 0), (38, 7)], "#ef4444", "#991b1b", 2))
    o.append(E(128, 18, 11, 11, "#fbbf24", "#d97706", 2.5))
    return o


def cocina():
    o = fondo("#fef3c7")
    o.append(R(28, 36, 104, 60, 4, "#e2e8f0", "#334155", 3))
    o.append(R(24, 28, 112, 12, 3, "#475569", "#1e293b", 3))
    # dos fogones encendidos y la olla encima de uno
    for x in (52, 108):
        o.append(E(x, 27, 18, 4, "#1e293b"))
        for dx in (-10, 0, 10):
            o.append(P([(x + dx - 4, 26), (x + dx, 16), (x + dx + 4, 26)], "#3b82f6"))
    o.append(R(90, 4, 36, 15, 3, "#ef4444", "#991b1b", 3))
    o.append(L("M84 9 L90 9 M126 9 L132 9", "#991b1b", 4))
    for x in (46, 66, 94, 114):
        o.append(E(x, 49, 4.5, 4.5, "#334155"))
    o.append(R(42, 60, 76, 28, 3, "#cbd5e1", "#334155", 2.5))
    return o


def horno():
    o = fondo("#fef3c7")
    o.append(R(20, 4, 120, 92, 6, "#94a3b8", "#1e293b", 4))
    for x in (38, 58, 102, 122):
        o.append(E(x, 16, 5, 5, "#1e293b"))
    o.append(R(32, 30, 96, 58, 5, "#fde68a", "#1e293b", 4))
    o.append(L("M42 30 L118 30", "#e2e8f0", 6))
    o.append(L("M36 76 L124 76", "#64748b", 3))
    # el bizcocho dentro, visto por el cristal
    o.append(R(58, 62, 44, 14, 2, "#b45309", "#78350f", 2.5))
    o.append(F("M56 64 C56 42 104 42 104 64 Z", "#f59e0b", "#92400e", 3))
    o.append(E(80, 47, 4, 4, "#dc2626"))
    return o


def chan():
    o = fondo("#e0f2fe")
    o.append(R(-4, 62, 168, 42, 0, "#a16207", "#713f12", 2))
    o.append(R(-4, 56, 168, 14, 0, "#4ade80", "#15803d", 2))
    for x in range(8, 160, 16):
        o.append(L(f"M{x} 57 L{x - 3} 48 M{x} 57 L{x + 1} 46 M{x} 57 L{x + 5} 49", "#15803d", 2.5))
    # dos pies descalzos de pie sobre el suelo
    for x in (62, 98):
        o += tubo([(x, -2), (x, 46)], PEL, PELB, 14)
        o.append(F(f"M{x - 9} 40 L{x + 8} 40 Q{x + 22} 46 {x + 20} 56 L{x - 9} 56 Q{x - 13} 48 {x - 9} 40 Z", PEL, PELB, 2.5))
    for x, y in ((24, 84), (80, 90), (134, 82)):
        o.append(E(x, y, 5, 3, "#d6d3d1"))
    return o


def antigamente():
    o = fondo("#e7d3a8")
    # foto antigua, en sepia: un carro de caballos y un farol
    o.append(R(8, 6, 144, 88, 2, "#f3e2bd", "#6b4423", 6))
    o.append(L("M16 78 L144 78", "#6b4423", 3))
    o.append(R(74, 38, 44, 24, 3, "#a67c4a", "#4a2e14", 3))
    for x in (80, 112):
        o.append(E(x, 66, 12, 12, None, "#4a2e14", 3.5))
        o.append(L(f"M{x - 12} 66 L{x + 12} 66 M{x} 54 L{x} 78", "#4a2e14", 2))
    o.append(L("M74 54 L58 52", "#4a2e14", 3))
    o.append(E(46, 52, 16, 9, "#8a5a2b", "#4a2e14", 2.5))
    o.append(P([(34, 50), (26, 30), (38, 28), (46, 46)], "#8a5a2b", "#4a2e14", 2.5))
    o.append(P([(28, 30), (17, 40), (22, 45), (34, 38)], "#8a5a2b", "#4a2e14", 2.5))
    o.append(L("M37 58 L34 76 M45 60 L47 76 M56 58 L58 76 M60 48 Q68 52 66 64", "#4a2e14", 3.5))
    o.append(L("M134 78 L134 30", "#4a2e14", 4))
    o.append(P([(126, 18), (142, 18), (139, 30), (129, 30)], "#fbbf24", "#4a2e14", 2.5))
    o.append(P([(124, 18), (134, 11), (144, 18)], "#4a2e14"))
    return o


def pasaxeiro():
    o = fondo("#e0f2fe")
    o.append(R(8, 4, 144, 80, 12, "#fbbf24", "#92400e", 4))
    o.append(R(20, 12, 120, 56, 6, "#bae6fd", "#92400e", 3))
    o.append(R(48, 24, 12, 48, 5, "#2563eb", "#1e3a8a", 2.5))
    o += nino((76, 30), (74, 42), (72, 62), [[(86, 54), (96, 56)]], [[(96, 62), (98, 78)]])
    o.append(R(52, 64, 34, 8, 3, "#2563eb", "#1e3a8a", 2.5))
    for x in (34, 126):
        o.append(E(x, 86, 12, 12, "#1f2937", "#0f172a", 2))
        o.append(E(x, 86, 5, 5, "#cbd5e1"))
    return o


def armario():
    o = fondo("#fef3c7")
    o.append(R(26, 4, 108, 88, 4, "#b45309", "#78350f", 4))
    o.append(R(34, 10, 46, 76, 1, "#fde68a", "#78350f", 2.5))
    # la puerta abierta enseña las baldas con platos y ropa; la otra, cerrada
    o.append(L("M34 36 L80 36 M34 62 L80 62", "#78350f", 3.5))
    for y in (33, 29, 25):
        o.append(E(56, y, 15, 2.8, "#ffffff", "#475569", 1.5))
    o.append(R(40, 52, 34, 9, 3, "#ef4444", "#991b1b", 2))
    o.append(R(42, 44, 30, 8, 3, "#3b82f6", "#1e3a8a", 2))
    o.append(R(42, 73, 32, 12, 3, "#22c55e", "#15803d", 2))
    o.append(P([(34, 10), (12, 4), (12, 96), (34, 86)], "#d97706", "#78350f", 3))
    o.append(R(82, 10, 46, 76, 1, "#d97706", "#78350f", 2.5))
    o.append(E(88, 48, 4, 4, "#fde68a", "#78350f", 2))
    o.append(E(18, 50, 3.5, 3.5, "#fde68a", "#78350f", 2))
    o.append(L("M36 92 L36 98 M124 92 L124 98", "#78350f", 7))
    return o


def saia():
    o = fondo("#fce7f3")
    o.append(R(54, 14, 52, 12, 2, "#9d174d", "#831843", 3))
    o.append(F("M54 26 L106 26 L138 86 Q126 96 114 87 Q102 97 91 88 Q80 98 69 88 "
               "Q58 97 46 87 Q34 96 22 86 Z", "#ec4899", "#831843", 3.5))
    o.append(L("M66 28 L50 84 M80 28 L80 86 M94 28 L110 84", "#be185d", 3))
    return o


def xersei():
    o = fondo("#e0f2fe")
    o.append(P([(58, 10), (102, 10), (130, 22), (150, 76), (132, 83), (114, 46), (114, 92), (46, 92),
                (46, 46), (28, 83), (10, 76), (30, 22)], "#16a34a", "#14532d", 3.5))
    o.append(F("M62 10 Q80 30 98 10 Q80 17 62 10 Z", "#e0f2fe", "#14532d", 3))
    # los puños, la cintura y las trenzas del punto
    o.append(R(46, 82, 68, 10, 0, "#15803d", "#14532d", 2.5))
    o.append(P([(10, 76), (28, 83), (31, 76), (14, 68)], "#15803d", "#14532d", 2))
    o.append(P([(150, 76), (132, 83), (129, 76), (146, 68)], "#15803d", "#14532d", 2))
    for x in range(52, 114, 8):
        o.append(L(f"M{x} 83 L{x} 91", "#86efac", 2))
    for x in (64, 80, 96):
        o.append(L(f"M{x} 34 Q{x + 7} 40 {x} 46 Q{x - 7} 52 {x} 58 Q{x + 7} 64 {x} 70 Q{x - 7} 75 {x} 80", "#bbf7d0", 3.5))
    return o


def cova():
    o = fondo("#e0f2fe")
    o += suelo(84)
    o.append(F("M4 86 C10 40 36 8 80 8 C128 8 152 46 156 86 Z", "#a8a29e", "#57534e", 4))
    o.append(F("M46 86 C46 50 60 34 80 34 C102 34 114 52 114 86 Z", "#1c1917", "#0c0a09", 4))
    o.append(L("M26 56 L36 48 M118 30 L128 40 M62 20 L74 18", "#57534e", 3))
    o.append(E(34, 86, 9, 6, "#78716c", "#44403c", 2))
    o.append(E(128, 87, 12, 7, "#78716c", "#44403c", 2))
    return o


def balon(x, y, r):
    o = [E(x, y, r, r, "#ffffff", "#0f172a", 3)]
    k = r * .42
    o.append(P([(x, y - k), (x + k, y - k * .25), (x + k * .6, y + k * .8),
                (x - k * .6, y + k * .8), (x - k, y - k * .25)], "#0f172a"))
    o.append(L(f"M{x} {y - k} L{x} {y - r} M{x + k} {y - k * .25} L{x + r * .95} {y - r * .3} "
               f"M{x - k} {y - k * .25} L{x - r * .95} {y - r * .3}", "#0f172a", 2))
    return o


def marcar():
    o = fondo("#bae6fd")
    o += suelo(76)
    for x in range(56, 148, 13):
        o.append(L(f"M{x} 14 L{x} 78", "#64748b", 1.5))
    for y in range(26, 78, 13):
        o.append(L(f"M46 {y} L148 {y}", "#64748b", 1.5))
    o.append(L("M46 80 L46 12 L148 12 L148 80", "#dc2626", 7))
    o += balon(96, 50, 16)
    o.append(L("M14 74 L52 62 M10 62 L44 52 M24 86 L62 74", "#1e3a8a", 3.5))
    return o


def gardar():
    o = fondo("#fef3c7")
    o += suelo(88, "#d6a15e", "#92400e")
    o.append(P([(40, 50), (120, 50), (132, 38), (52, 38)], "#7c2d12", "#451a03", 3))
    # el osito entra en su caja
    for x, y, r in ((68, 16, 6), (92, 16, 6), (80, 26, 14), (80, 46, 17)):
        o.append(E(x, y, r, r, "#c2854a", "#78350f", 2.5))
    o.append(E(80, 30, 6, 5, "#f5deb3"))
    o.append(E(75, 23, 1.8, 2.2, "#1f2937"))
    o.append(E(85, 23, 1.8, 2.2, "#1f2937"))
    o.append(R(36, 52, 88, 40, 3, "#f59e0b", "#92400e", 3.5))
    o.append(P([(36, 52), (20, 62), (36, 68)], "#fbbf24", "#92400e", 2.5))
    o.append(P([(124, 52), (140, 62), (124, 68)], "#fbbf24", "#92400e", 2.5))
    o += frecha((140, 8), (112, 34), "#15803d", 6)
    return o


def man(x, y):
    """Una mano de adulto que entra desde arriba a la derecha."""
    o = tubo([(x + 70, y - 30), (x + 30, y - 14)], "#2563eb", "#1e3a8a", 18)
    o += tubo([(x + 30, y - 14), (x + 8, y - 4)], PEL, PELB, 13)
    o.append(E(x, y, 15, 10, PEL, PELB, 2.5))
    for dx in (-10, -1, 8):
        o += tubo([(x + dx, y + 4), (x + dx - 3, y + 16)], PEL, PELB, 5)
    return o


def por():
    o = fondo("#fef3c7")
    o.append(R(10, 66, 140, 10, 2, "#b45309", "#78350f", 3))
    o.append(L("M26 76 L26 98 M134 76 L134 98", "#78350f", 7))
    # la taza queda sobre la mesa y la mano la está soltando
    o.append(R(52, 42, 30, 24, 4, "#ef4444", "#991b1b", 3))
    o.append(L("M52 48 Q38 50 46 60 L52 61", "#991b1b", 4))
    o += man(78, 34)
    o += frecha((30, 22), (30, 58), "#15803d", 6)
    return o


def recta():
    o = fondo("#ffffff")
    o.append(L("M10 62 L150 62", "#0f172a", 5))
    o.append(P([(158, 62), (146, 55), (146, 69)], "#0f172a"))
    for i, x in enumerate(range(20, 141, 30)):
        o.append(L(f"M{x} 52 L{x} 72", "#0f172a", 4))
        # sin cifras: en cada marca, un punto más que en la anterior
        for j in range(i + 1):
            o.append(E(x - 6 + 12 * (j % 2) if i else x, 82 + 7 * (j // 2), 3, 3, "#2563eb"))
    o.append(L("M20 50 Q35 20 50 50 M50 50 Q65 20 80 50 M80 50 Q95 20 110 50", "#e11d48", 4))
    o.append(P([(110, 50), (101, 43), (112, 38)], "#e11d48"))
    return o


def impar():
    o = fondo("#ffffff")
    # dos van juntos en su pareja; el tercero se queda solo
    o.append(R(10, 26, 92, 48, 24, "#dbeafe", "#1e3a8a", 3))
    for x in (34, 78):
        o.append(E(x, 50, 17, 17, "#2563eb", "#1e3a8a", 3))
    o.append(E(132, 50, 17, 17, "#f97316", "#9a3412", 3))
    o.append(E(132, 50, 26, 26, None, "#9a3412", 3))
    return o


def primaria():
    o = fondo("#e0f2fe")
    o += suelo(84)
    o.append(R(48, 30, 68, 54, 2, "#fde68a", "#92400e", 3))
    o.append(P([(42, 32), (82, 6), (122, 32)], "#dc2626", "#7f1d1d", 3))
    o.append(E(82, 23, 7, 7, "#ffffff", "#334155", 2))
    o.append(L("M82 23 L82 18 M82 23 L86 23", "#334155", 1.8))
    o.append(R(73, 60, 18, 24, 2, "#92400e", "#451a03", 2.5))
    for x in (54, 96):
        o.append(R(x, 40, 14, 14, 1, "#38bdf8", "#1e3a8a", 2.5))
    # dos niños mayores con su mochila
    for x, mira, cor in ((24, 1, ("#22c55e", "#15803d")), (138, -1, ("#8b5cf6", "#5b21b6"))):
        o.append(R(x - 13 * mira - 7, 52, 14, 20, 5, "#f97316", "#9a3412", 2.5))
        o += nino((x, 40), (x, 52), (x, 70), [[(x + 9 * mira, 66)]], [[(x - 5, 92)], [(x + 6, 92)]],
                  camisa=cor, mira=mira)
    return o


def azucre():
    o = fondo("#fce7f3")
    o.append(F("M30 46 L104 46 Q104 92 67 92 Q30 92 30 46 Z", "#60a5fa", "#1e3a8a", 3.5))
    o.append(L("M30 54 Q12 56 18 68 Q22 76 36 72 M104 54 Q122 56 116 68 Q112 76 98 72", "#1e3a8a", 5))
    o.append(F("M34 46 Q48 20 67 28 Q88 20 100 46 Z", "#ffffff", "#94a3b8", 2.5))
    for x, y in ((52, 34), (68, 40), (82, 33), (60, 43), (76, 26)):
        o.append(R(x, y, 6, 6, 1, "#f8fafc", "#94a3b8", 1.5))
    o += tubo([(84, 40), (124, 10)], "#cbd5e1", "#475569", 5)
    o.append(E(80, 43, 9, 6, "#cbd5e1", "#475569", 2.5))
    for x, y in ((122, 78), (138, 78), (130, 63)):
        o.append(R(x, y, 15, 14, 2, "#ffffff", "#64748b", 2.5))
    return o


def aforrar():
    o = fondo("#dcfce7")
    # la hucha y la moneda que entra por la ranura
    for x in (52, 72, 96, 114):
        o.append(R(x, 80, 11, 16, 3, "#f472b6", "#9d174d", 2.5))
    o.append(E(82, 60, 46, 30, "#f9a8d4", "#9d174d", 3.5))
    o.append(E(130, 58, 11, 13, "#f472b6", "#9d174d", 3))
    o.append(E(128, 55, 2, 3, "#831843"))
    o.append(E(134, 55, 2, 3, "#831843"))
    o.append(E(112, 46, 3, 3.5, "#1f2937"))
    o.append(P([(96, 36), (108, 20), (114, 40)], "#f472b6", "#9d174d", 3))
    o.append(L("M37 56 Q23 50 29 64", "#9d174d", 3.5))
    o.append(R(64, 33, 30, 6, 3, "#831843"))
    o.append(E(79, 16, 14, 14, "#fbbf24", "#92400e", 3))
    o.append(E(79, 16, 8, 8, None, "#92400e", 2))
    return o


def estreito():
    o = fondo("#e0f2fe")
    o += suelo(88, "#d6d3d1", "#78716c")
    # dos casas casi juntas y entre ellas una puerta estrecha
    for x in (6, 94):
        o.append(R(x, 8, 60, 82, 2, "#f59e0b" if x < 80 else "#ef4444", "#78350f", 3))
        o.append(R(x + 20, 22, 20, 18, 1, "#fef08a", "#78350f", 2.5))
    o.append(R(70, 22, 20, 68, 1, "#e0f2fe", "#451a03", 3))
    o.append(R(73, 26, 14, 64, 1, "#b45309", "#451a03", 2.5))
    o.append(E(83, 60, 2.5, 2.5, "#fde68a"))
    o += frecha((34, 62), (64, 62), "#1e3a8a", 7)
    o += frecha((126, 62), (96, 62), "#1e3a8a", 7)
    return o


def pinza():
    o = fondo("#e0f2fe")
    o.append(L("M2 66 Q80 76 158 66", "#475569", 3))
    o.append(P([(58, 6), (76, 6), (82, 94), (66, 94)], "#f59e0b", "#92400e", 3.5))
    o.append(P([(84, 6), (102, 6), (94, 94), (78, 94)], "#fbbf24", "#92400e", 3.5))
    o.append(E(80, 42, 13, 13, None, "#64748b", 6))
    o.append(L("M68 50 L58 64 M92 50 L102 64", "#64748b", 5))
    return o


def vestido_lunares():
    # vestirse y vestido: una niña que se pone un vestido de lunares
    o = fondo("#fef3c7")
    o += suelo(92, "#d6a15e", "#92400e")
    for x in (68, 92):
        o += tubo([(x, 74), (x, 93)], PEL, PELB, 8)
        o.append(E(x, 94, 8, 4, "#1f2937"))
    for s in (-1, 1):
        o += tubo([(80 + s * 16, 44), (80 + s * 40, 56)], PEL, PELB, 7)
    o.append(P([(66, 36), (94, 36), (112, 46), (106, 58), (96, 52), (120, 84), (40, 84), (64, 52), (54, 58),
                (48, 46)], "#ec4899", "#831843", 3.5))
    for x, y in ((72, 46), (90, 48), (66, 64), (84, 62), (100, 70), (54, 76), (76, 76), (96, 79)):
        o.append(E(x, y, 4.8, 4.8, "#ffffff", "#831843", 1.5))
    o.append(E(80, 22, 17, 17, PEL, PELB, 2.5))
    o.append(F("M63 20 C60 -1 100 -1 97 20 C88 10 72 10 63 20 Z", "#5a3a1a"))
    o += [E(74, 23, 2.2, 2.8, "#1f2937"), E(86, 23, 2.2, 2.8, "#1f2937")]
    o.append(L("M74 30 Q80 35 86 30", "#9a3412", 2))
    o += frecha((140, 22), (140, 66), "#15803d", 5)
    return o


# Lo que tools/check_laminas.py exige ver.
ENSINA = {"vestido_lunares": ["vestido", "lunares"]}


# slug → (dibujo, qué se ve)
DEBUXOS = {
    "rio": (rio, "Un río que baja entre dos orillas verdes, con árboles a los lados."),
    "piscina": (piscina, "Una piscina vista desde arriba, con su borde y su escalerilla."),
    "costa": (costa, "La línea de costa: el mar, la playa, el acantilado y un faro."),
    "cocina": (cocina, "Una cocina con los fogones encendidos y una olla encima."),
    "horno": (horno, "Un horno con la puerta de cristal y un bizcocho dentro."),
    "chan": (chan, "Dos pies descalzos sobre el suelo, con hierba y tierra."),
    "antigamente": (antigamente, "Una foto antigua en color sepia: un carro de caballos y un farol."),
    "pasaxeiro": (pasaxeiro, "Una persona sentada en un autobús."),
    "armario": (armario, "Un armario de casa con una puerta abierta: platos y ropa doblada."),
    "saia": (saia, "Una falda con vuelo y cintura."),
    "xersei": (xersei, "Un jersey de punto con trenzas, puños y cintura."),
    "cova": (cova, "Una cueva en la roca, con la boca oscura."),
    "marcar": (marcar, "Un balón que entra en la portería."),
    "gardar": (gardar, "Un osito de peluche entra en su caja, con una flecha."),
    "por": (por, "Una mano deja una taza encima de la mesa."),
    "recta": (recta, "Una recta con marcas, un punto más en cada una y saltos de una a otra."),
    "impar": (impar, "Tres puntos: dos forman pareja y uno queda suelto."),
    "primaria": (primaria, "Un colegio y dos niños mayores con su mochila."),
    "azucre": (azucre, "Un azucarero lleno, con su cucharilla y terrones de azúcar."),
    "aforrar": (aforrar, "Una hucha y una moneda que entra por la ranura."),
    "estreito": (estreito, "Una puerta estrecha entre dos casas, con dos flechas que la aprietan."),
    "vestido_lunares": (vestido_lunares, "Una niña se pone un vestido lleno de lunares."),
    "pinza": (pinza, "Una pinza de la ropa muy grande, sobre la cuerda."),
    "ola": (ola, "Una ola grande del mar, rizada y con espuma."),
    "afundirse": (afundirse, "Una llave baja bajo el agua hasta el fondo, con burbujas y una flecha hacia abajo."),
    "rocha": (rocha, "Una roca grande en el fondo del mar, entre algas."),
    "letra": (letra, "Una letra A muy grande en una tarjeta."),
    "alto": (alto, "Un globo volando muy alto, por encima de una casa, y una flecha hacia arriba."),
    "curto": (curto, "Una serpiente muy corta entre dos marcas juntas."),
    "cepillar": (cepillar, "Un niño se cepilla los dientes: el cepillo va y viene en su boca."),
    "veleiro": (veleiro, "Un barco de vela antiguo, de madera y con tres mástiles."),
}


def sin_t(formas):
    """El pintor de la app (lamina_vector.dart) no entiende T: cada T pasa a
    su Q, o la forma sale sin relleno en el móvil."""
    for f in formas:
        if "d" not in f:
            continue
        piezas = re.findall(r"[MLQCZT]|-?\d*\.?\d+", f["d"])
        out, i, orden, pos, control = [], 0, "", (0.0, 0.0), None
        while i < len(piezas):
            if piezas[i].isalpha():
                orden = piezas[i]
                i += 1
                if orden == "Z":
                    out.append("Z")
                    continue
            n = {"M": 2, "L": 2, "T": 2, "Q": 4, "C": 6}[orden]
            v = [float(x) for x in piezas[i:i + n]]
            i += n
            if orden == "T":
                c = (2 * pos[0] - control[0], 2 * pos[1] - control[1]) if control else pos
                out.append(f"Q{c[0]:g} {c[1]:g} {v[0]:g} {v[1]:g}")
                control = c
            else:
                out.append(orden + " ".join(f"{x:g}" for x in v))
                control = (v[0], v[1]) if orden == "Q" else None
            pos = (v[-2], v[-1])
        f["d"] = " ".join(out)
    return formas


def main() -> int:
    check = "--check" in sys.argv
    mal = []
    for slug, (dibujo, que) in DEBUXOS.items():
        ruta = LAMINAS / f"pal_sentido_{slug}.json"
        texto = json.dumps({"vb": 160, "vh": 100, "nota": f"{que} Sen texto.",
                            **({"ensina": ENSINA[slug]} if slug in ENSINA else {}), "formas": sin_t(dibujo())},
                           ensure_ascii=False, indent=1) + "\n"
        if not check:
            ruta.write_text(texto, encoding="utf-8")
        elif not ruta.is_file() or ruta.read_text(encoding="utf-8") != texto:
            mal.append(ruta.name)
    if mal:
        print("FALLO: láminas sin regenerar:", ", ".join(mal), "→ python3 tools/gen_laminas_sentidos.py")
        return 1
    print(f"OK: {len(DEBUXOS)} láminas de sentido")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
