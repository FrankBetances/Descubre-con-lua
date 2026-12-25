#!/usr/bin/env python3
"""O-20261224-1: láminas que enseñan lo que dice la frase.

Cada una se redibuja en SU clave (la app la usa en más sitios): aquí mandan
estos dibujos sobre los de tools/laminas_gesto.py, el banco y las tandas
sueltas. Mismo formato vectorial (lienzo 160×100, fondo de escena, sin texto).
El campo «ensina» dice qué se ve y lo exige tools/check_laminas.py. Lúa es la
gata de las láminas de cuentos (tools/draw_microcuentos.py).

Uso: python3 tools/gen_laminas_claras.py [--check]"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from draw_microcuentos import lua_b  # noqa: E402
from gen_laminas_palabras import E, F, L, LAMINAS, P, PEL, PELB, R, tubo  # noqa: E402
from gen_laminas_sentidos import fondo, sin_t, suelo  # noqa: E402

TINTA = "#1f2937"
CEO, CREMA = "#e0f2fe", "#fef3c7"
CANAS, CANASB = "#e5e7eb", "#6b7280"


# ── Piezas ────────────────────────────────────────────────────────────────
def ollo(x, y, r=2.6):
    return [E(x, y, r, r * 1.15, TINTA), E(x + r * .3, y - r * .4, r * .35, r * .35, "#ffffff")]


def corazon(x, y, s=1.0, cor="#ef4444"):
    k = lambda a, b: f"{x + a * s:g} {y + b * s:g}"
    return [F(f"M{k(0, 10)} C{k(-16, -1)} {k(-12, -13)} {k(-6, -12)} C{k(-2, -12)} {k(0, -8)} {k(0, -6)} "
              f"C{k(0, -8)} {k(2, -12)} {k(6, -12)} C{k(12, -13)} {k(16, -1)} {k(0, 10)} Z", cor, "#991b1b", 2)]


def man_dedo(punta, desde, manga=("#22c55e", "#15803d")):
    """Una mano que señala: el índice acaba justo en `punta`."""
    (px, py), (dx, dy) = punta, desde
    n = math.hypot(dx - px, dy - py) or 1
    ux, uy = (dx - px) / n, (dy - py) / n
    a = lambda d, l=0.0: (round(px + ux * d - uy * l, 1), round(py + uy * d + ux * l, 1))
    o = tubo([a(34), (dx, dy)], *manga, 15)
    o += tubo([a(0), a(22)], PEL, PELB, 7)
    cx, cy = a(28, 3)
    o.append(E(cx, cy, 11, 11, PEL, PELB, 2.5))
    for d, l in ((23, 9), (28, 11), (34, 9)):
        x, y = a(d, l)
        o.append(E(x, y, 4, 4, PEL, PELB, 2))
    return o


def flecha(a, b, cor="#1e3a8a", sw=7):
    """Con la punta grande: la de frecha() queda tapada por un trazo grueso."""
    (x1, y1), (x2, y2) = a, b
    t = math.atan2(y2 - y1, x2 - x1)
    p = lambda d, l: [round(x2 - d * math.cos(t) - l * math.sin(t), 1), round(y2 - d * math.sin(t) + l * math.cos(t), 1)]
    n = sw * 2
    cola = p(n - 2, 0)
    return [L(f"M{x1} {y1} L{cola[0]} {cola[1]}", cor, sw), P([p(0, 0), p(n, sw * 1.4), p(n, -sw * 1.4)], cor)]


def pelo_curto(cx, cy, r, cor):
    alto = max(-4, cy - r * 1.55)  # los puntos de control, dentro del lienzo
    return F(f"M{cx - r} {cy} C{cx - r - 2} {alto} {cx + r + 2} {alto} {cx + r} {cy} "
             f"C{cx + r * .45} {cy - r * .8} {cx - r * .45} {cy - r * .45} {cx - r} {cy} Z", cor, "#111827", 1.5)


def cabeza(cx, cy, r, tipo, cor="#5a3a1a", boca=True):
    """Una cabeza de frente: nino, muller, home, avoa, avo, bebe."""
    o = []
    if tipo == "muller":
        # melena por arriba y por los lados, detrás de la cara: la barbilla, libre
        w, pe_, cima = r * 1.4, cy + r * 1.05, max(-4, cy - r * 1.7)
        o.append(F(f"M{cx - w} {pe_} C{cx - w - r * .2} {cima} {cx + w + r * .2} {cima} {cx + w} {pe_} "
                   f"L{cx + r * .95} {pe_} Q{cx} {cy - r * .3} {cx - r * .95} {pe_} Z", cor, "#111827", 2))
    if tipo == "avoa":
        o.append(E(cx, cy - r * 1.2, r * .55, r * .5, CANAS, CANASB, 2))
    o.append(E(cx - r, cy + 1, r * .22, r * .28, PEL, PELB, 2))
    o.append(E(cx + r, cy + 1, r * .22, r * .28, PEL, PELB, 2))
    o.append(E(cx, cy, r, r, PEL, PELB, 2.5))
    if tipo in ("nino", "muller", "home"):
        o.append(pelo_curto(cx, cy - r * .1, r, cor))
    elif tipo == "avoa":
        o.append(pelo_curto(cx, cy - r * .1, r, CANAS))
    elif tipo == "avo":
        for s in (-1, 1):
            o.append(E(cx + s * r * .88, cy - r * .35, r * .3, r * .45, CANAS, CANASB, 1.5))
    elif tipo == "bebe":
        o.append(L(f"M{cx} {cy - r} Q{cx + 7} {cy - r - 6} {cx + 2} {cy - r - 7}", cor, 2.5))
    o += ollo(cx - r * .36, cy + r * .02, max(1.3, r * .11)) + ollo(cx + r * .36, cy + r * .02, max(1.3, r * .11))
    if tipo in ("avoa", "avo"):
        for s in (-1, 1):
            o.append(E(cx + s * r * .38, cy + r * .02, r * .3, r * .26, None, "#1d4ed8", 1.6))
        o.append(L(f"M{cx - r * .08} {cy} L{cx + r * .08} {cy}", "#1d4ed8", 1.6))
    if tipo == "avo":
        o.append(F(f"M{cx - r * .5} {cy + r * .42} Q{cx} {cy + r * .12} {cx + r * .5} {cy + r * .42} "
                   f"Q{cx} {cy + r * .62} {cx - r * .5} {cy + r * .42} Z", CANAS, CANASB, 1.5))
    if boca:
        y = cy + r * (.62 if tipo == "avo" else .45)
        o.append(L(f"M{cx - r * .3} {y} Q{cx} {y + r * .3} {cx + r * .3} {y}", "#9a3412", 2))
    return o


def persoa(x, chan, h, tipo, roupa=("#3b82f6", "#1e3a8a"), cor="#5a3a1a", saia=False, brazos=True):
    """De pie y de frente, de alto `h`, con los pies en `chan`."""
    r = h * (.17 if tipo == "nino" else .15)
    cy = chan - h + r
    ombro, cadeira, w = cy + r * 1.05, chan - h * .28, h * .15
    o = []
    for s in (-1, 1):
        o += tubo([(x + s * w * .5, cadeira), (x + s * w * .55, chan - 3)], "#475569", "#1e293b", h * .08)
        o.append(E(x + s * w * .7, chan - 2, h * .07, h * .04, TINTA))
    if brazos:
        for s in (-1, 1):
            o += tubo([(x + s * w * .8, ombro + 4), (x + s * w * 1.55, ombro + h * .25)], PEL, PELB, h * .055)
    if saia:
        o.append(P([(x - w * .8, ombro), (x + w * .8, ombro), (x + w * 1.35, chan - h * .18),
                    (x - w * 1.35, chan - h * .18)], *roupa, 2.5))
    else:
        o.append(R(x - w, ombro, 2 * w, cadeira - ombro + 4, w * .5, *roupa, 2.5))
    o += cabeza(x, cy, r, tipo, cor)
    return o


def folla(x, y, s, cor):
    return [P([(x, y - 4 * s), (x + 3 * s, y - s), (x + 6 * s, y), (x + 2 * s, y + 2 * s), (x, y + 5 * s),
               (x - 2 * s, y + 2 * s), (x - 6 * s, y), (x - 3 * s, y - s)], cor, "#7c2d12", 1.2)]


def arbol_outono(x, chan, copas, tronco=16):
    o = tubo([(x, chan), (x, chan - 40)], "#92400e", "#451a03", tronco)
    for i, (cx, cy, r) in enumerate(copas):
        o.append(E(cx, cy, r, r * .85, ("#ea580c", "#b45309", "#f59e0b", "#92400e")[i % 4], "#7c2d12", 2))
    return o


def pola(y):
    return tubo([(-2, y - 4), (60, y + 2), (162, y - 2)], "#92400e", "#451a03", 10)


def pe(x, y, s=1.0, ensina=-1):
    """Un pie descalzo visto desde arriba: cinco dedos, el gordo a la izquierda."""
    o = [F(f"M{x - 22 * s} {y} C{x - 26 * s} {y - 16 * s} {x + 26 * s} {y - 18 * s} {x + 24 * s} {y + 4 * s} "
           f"C{x + 22 * s} {y + 26 * s} {x + 16 * s} {y + 40 * s} {x} {y + 40 * s} "
           f"C{x - 18 * s} {y + 40 * s} {x - 18 * s} {y + 20 * s} {x - 22 * s} {y} Z", PEL, PELB, 3)]
    for i, (dx, dy, r) in enumerate(((-17, -22, 9), (-3, -25, 6.6), (8, -23, 6), (17, -18, 5.4), (24, -11, 4.6))):
        o.append(E(x + dx * s, y + dy * s, r * s, r * 1.15 * s, PEL, PELB, 2.5))
        o.append(E(x + dx * s, y + (dy - r * .45) * s, r * .55 * s, r * .4 * s, "#fde8d0", PELB, 1))
    return o


def casa(x, chan, w, h, parede="#fde68a", teito="#dc2626"):
    o = [R(x, chan - h, w, h, 1, parede, "#92400e", 2)]
    o.append(P([(x - w * .14, chan - h + 1), (x + w / 2, chan - h - w * .5), (x + w * 1.14, chan - h + 1)],
               teito, "#7f1d1d", 2))
    o.append(R(x + w * .38, chan - h * .55, w * .24, h * .55, 1, "#92400e"))
    o.append(R(x + w * .1, chan - h * .82, w * .22, h * .26, 1, "#38bdf8", "#1e3a8a", 1.2))
    return o


def nube(x, y, rx, ry):
    o = []
    bolas = ((-rx * .55, ry * .25, .55), (0, -ry * .3, .72), (rx * .55, ry * .2, .55), (0, ry * .4, .62))
    for dx, dy, k in bolas:
        o.append(E(x + dx, y + dy, rx * k, ry * k, "#ffffff", "#64748b", 2.5))
    for dx, dy, k in bolas:
        o.append(E(x + dx, y + dy, rx * k - 2, ry * k - 2, "#ffffff"))
    o.append(E(x, y + ry * .1, rx * .8, ry * .6, "#ffffff"))
    return o


def limon(x, y, rx=18, ry=14, cor="#fde047", borde="#a16207"):
    o = [E(x, y, rx, ry, cor, borde, 3)]
    for s in (-1, 1):
        o.append(E(x + s * rx, y, 4, 3, cor, borde, 2))
    o.append(E(x - rx * .35, y - ry * .4, rx * .2, ry * .15, "#fefce8"))
    o.append(P([(x + 2, y - ry), (x + 14, y - ry - 8), (x + 12, y - ry + 1)], "#22c55e", "#15803d", 1.5))
    return o


def amorodo(x, y):
    o = [F(f"M{x - 18} {y - 8} C{x - 18} {y - 24} {x + 18} {y - 24} {x + 18} {y - 8} "
           f"C{x + 18} {y + 6} {x + 6} {y + 24} {x} {y + 24} C{x - 6} {y + 24} {x - 18} {y + 6} {x - 18} {y - 8} Z",
           "#ef4444", "#991b1b", 3)]
    o.append(P([(x - 14, y - 18), (x - 4, y - 16), (x, y - 27), (x + 4, y - 16), (x + 14, y - 18), (x, y - 10)],
               "#22c55e", "#15803d", 1.5))
    for dx, dy in ((-9, -5), (2, -2), (10, -7), (-5, 7), (6, 8), (0, 16)):
        o.append(E(x + dx, y + dy, 1.3, 1.8, "#fef08a"))
    return o


def cara_xesto(cx, cy, r, xesto, cor="#5a3a1a"):
    """Cara grande: acido (todo apretado) o amargo (lengua fuera)."""
    o = [E(cx, cy, r, r, PEL, PELB, 3), pelo_curto(cx, cy - r * .2, r, cor)]
    for s in (-1, 1):
        ex, ey = cx + s * r * .4, cy - r * .02
        if xesto == "acido":
            o.append(L(f"M{ex + s * 6} {ey - 5} L{ex - s * 3} {ey} L{ex + s * 6} {ey + 5}", TINTA, 3))
        else:
            o.append(L(f"M{ex - 6} {ey + 2} L{ex + 6} {ey + 2}", TINTA, 3))
            o.append(L(f"M{ex - s * 6} {ey - 6} L{ex + s * 6} {ey - 10}", TINTA, 2.5))
    if xesto == "acido":
        o.append(E(cx, cy + r * .52, r * .15, r * .13, "#9a3412", "#7f1d1d", 2))
        o.append(L(f"M{cx - r * .36} {cy + r * .5} L{cx - r * .22} {cy + r * .52} "
                   f"M{cx + r * .36} {cy + r * .5} L{cx + r * .22} {cy + r * .52}", "#9a3412", 2.5))
        for s in (-1, 1):
            o.append(L(f"M{cx + s * r * 1.12} {cy - r * .3} L{cx + s * r * 1.3} {cy - r * .45} "
                       f"M{cx + s * r * 1.15} {cy} L{cx + s * r * 1.38} {cy}", "#475569", 2.5))
    else:
        o.append(R(cx - r * .42, cy + r * .35, r * .84, r * .24, 4, "#7f1d1d", "#9a3412", 2))
        o.append(F(f"M{cx - r * .24} {cy + r * .45} L{cx + r * .24} {cy + r * .45} "
                   f"C{cx + r * .3} {cy + r * 1.02} {cx - r * .3} {cy + r * 1.02} {cx - r * .24} {cy + r * .45} Z",
                   "#f472b6", "#9d174d", 2))
    return o


def cara_sorriso(cx, cy, r, cor="#5a3a1a"):
    o = [E(cx - r, cy, 6, 8, PEL, PELB, 2.5), E(cx + r, cy, 6, 8, PEL, PELB, 2.5)]
    o += [E(cx, cy, r, r, PEL, PELB, 3), pelo_curto(cx, cy - r * .22, r, cor)]
    o += ollo(cx - r * .38, cy - r * .08, 4) + ollo(cx + r * .38, cy - r * .08, 4)
    return o


def lobo(cx, cy, s=1.0):
    o = []
    for k in (-1, 1):
        o.append(P([(cx + k * 22 * s, cy - 12 * s), (cx + k * 24 * s, cy - 42 * s), (cx + k * 6 * s, cy - 24 * s)],
                   "#6b7280", "#374151", 2.5))
    o.append(E(cx, cy, 26 * s, 24 * s, "#9ca3af", "#374151", 3))
    o.append(E(cx, cy + 12 * s, 16 * s, 13 * s, "#f3f4f6", "#374151", 2))
    o.append(E(cx, cy + 5 * s, 6 * s, 4 * s, TINTA))
    o.append(L(f"M{cx - 10 * s} {cy + 14 * s} Q{cx} {cy + 24 * s} {cx + 10 * s} {cy + 14 * s}", "#7f1d1d", 2.5))
    for k in (-1, 1):
        o.append(L(f"M{cx + k * 15 * s} {cy - 6 * s} Q{cx + k * 10 * s} {cy - 12 * s} {cx + k * 5 * s} {cy - 6 * s}",
                   TINTA, 2.5))
    return o


def gato_cara(cx, cy, s=1.0, cor="#f59e0b", borde="#92400e"):
    o = []
    for k in (-1, 1):
        o.append(P([(cx + k * 17 * s, cy - 6 * s), (cx + k * 18 * s, cy - 26 * s), (cx + k * 4 * s, cy - 16 * s)],
                   cor, borde, 2.5))
    o.append(E(cx, cy, 19 * s, 17 * s, cor, borde, 2.5))
    o += ollo(cx - 7 * s, cy - 3 * s, 2.8 * s) + ollo(cx + 7 * s, cy - 3 * s, 2.8 * s)
    o.append(P([(cx - 3 * s, cy + 3 * s), (cx + 3 * s, cy + 3 * s), (cx, cy + 6 * s)], "#ec4899"))
    o.append(L(f"M{cx - 6 * s} {cy + 9 * s} Q{cx - 3 * s} {cy + 12 * s} {cx} {cy + 7 * s} "
               f"Q{cx + 3 * s} {cy + 12 * s} {cx + 6 * s} {cy + 9 * s}", borde, 1.5))
    for k in (-1, 1):
        o.append(L(f"M{cx + k * 9 * s} {cy + 5 * s} L{cx + k * 26 * s} {cy + 2 * s} "
                   f"M{cx + k * 9 * s} {cy + 8 * s} L{cx + k * 25 * s} {cy + 10 * s}", borde, 1.2))
    return o


def onda(y, cor="#38bdf8", borde="#0284c7"):
    return F(f"M-2 {y} Q18 {y - 8} 38 {y} Q58 {y - 8} 78 {y} Q98 {y - 8} 118 {y} Q138 {y - 8} 162 {y} "
             f"L162 102 L-2 102 Z", cor, borde, 2.5)


# ── Los dibujos ───────────────────────────────────────────────────────────
def esquío():
    o = fondo(CEO)
    o += arbol_outono(24, 104, ((16, 24, 22), (38, 14, 18), (138, 16, 20), (150, 36, 16)), 22)
    o += pola(78)
    ROXO, BORDE = "#c2410c", "#7c2d12"
    # el rabo, enorme y en S
    o.append(F("M98 74 C152 82 158 24 132 16 C112 10 104 30 118 36 C132 40 132 62 98 58 Z", ROXO, BORDE, 3))
    o.append(E(84, 60, 18, 22, ROXO, BORDE, 3))
    o.append(E(80, 64, 9, 14, "#fed7aa"))
    for x, pico in ((64, 56), (92, 98)):
        o.append(P([(x - 2, 26), (pico, 2), (x + 10, 20)], ROXO, BORDE, 2.5))
    o.append(E(77, 32, 21, 19, ROXO, BORDE, 3))
    o.append(E(75, 40, 12, 9, "#fed7aa"))
    o += ollo(69, 29, 3.8) + ollo(85, 29, 3.8)
    o.append(E(76, 37, 3, 2.4, TINTA))
    o.append(L("M70 43 Q76 48 82 43", BORDE, 2))
    o.append(E(80, 56, 7, 8, "#b45309", "#451a03", 2))  # la bellota
    o.append(R(72, 48, 16, 6, 3, "#78350f", "#451a03", 1.5))
    for x in (70, 90):
        o.append(E(x, 56, 6, 4.5, ROXO, BORDE, 2))
        o.append(E(x, 78, 9, 5, ROXO, BORDE, 2.5))
    for x, y, s in ((140, 70, 1.3), (44, 92, 1.1), (120, 90, 1.2)):
        o += folla(x, y, s, "#f59e0b")
    return o


def mono():
    o = fondo(CEO)
    o += tubo([(16, 104), (16, 0)], "#92400e", "#451a03", 20)
    for x, y, r in ((16, 14, 20), (40, 10, 17), (128, 13, 22), (146, 26, 18), (148, 80, 16)):
        o.append(E(x, y, r, r * .85, "#22c55e", "#15803d", 2))
    o += pola(20)
    PELO, BORDE, CARA = "#92400e", "#451a03", "#f5d0a9"
    o.append(L("M104 76 C140 84 142 40 122 46 C110 52 122 64 128 56", BORDE, 9))
    o.append(L("M104 76 C140 84 142 40 122 46 C110 52 122 64 128 56", PELO, 5.5))
    o += tubo([(70, 66), (44, 42), (50, 18)], PELO, BORDE, 9)  # colgado de la rama
    o.append(E(50, 18, 7, 7, CARA, BORDE, 2))
    o.append(E(86, 74, 19, 20, PELO, BORDE, 3))
    o.append(E(86, 77, 11, 13, CARA))
    o += tubo([(102, 66), (116, 78), (106, 86)], PELO, BORDE, 9)
    for x in (72, 100):
        o.append(E(x, 92, 11, 6, CARA, BORDE, 2.5))
    for x in (60, 112):
        o.append(E(x, 42, 10, 11, PELO, BORDE, 2.5))
        o.append(E(x, 42, 5, 6, CARA))
    o.append(E(86, 42, 25, 23, PELO, BORDE, 3))
    for x in (78, 94):
        o.append(E(x, 39, 11, 12, CARA))
    o.append(E(86, 52, 18, 12, CARA))
    o += ollo(79, 39, 3.8) + ollo(93, 39, 3.8)
    o += [E(83, 49, 1.5, 1.5, BORDE), E(89, 49, 1.5, 1.5, BORDE)]
    o.append(L("M76 55 Q86 64 96 55", BORDE, 2.5))
    return o


def azul():
    o = fondo("#f1f5f9")
    o += suelo(88, "#cbd5e1", "#64748b")
    o.append(R(20, 10, 78, 78, 8, "#2563eb", "#1e3a8a", 4))
    o += man_dedo((88, 60), (166, 92))
    return o


def maior():
    o = fondo(CEO)
    o += suelo(86)
    GRIS, BG = "#d1d5db", "#4b5563"
    # ratón
    o.append(L("M6 82 Q-2 70 8 66", "#f472b6", 2.5))
    o.append(E(15, 80, 9, 6, GRIS, BG, 2))
    o.append(E(19, 70, 4.5, 4.5, "#f9a8d4", BG, 2))
    o.append(E(23, 78, 6, 5.5, GRIS, BG, 2))
    o += [E(24, 76, 1.4, 1.4, TINTA), E(29, 79, 1.8, 1.8, "#ec4899")]
    # gato
    o.append(L("M40 82 Q32 62 40 56", "#92400e", 8))
    o.append(L("M40 82 Q32 62 40 56", "#f59e0b", 5))
    o.append(E(52, 74, 12, 13, "#f59e0b", "#92400e", 2.5))
    o += gato_cara(55, 55, .72)
    # elefante, el grande
    EL, EB = "#94a3b8", "#475569"
    for x in (90, 106, 128, 140):
        o.append(R(x, 62, 13, 26, 4, EL, EB, 2.5))
    o.append(E(116, 48, 38, 28, EL, EB, 3))
    o.append(E(96, 34, 22, 22, EL, EB, 3))
    o += tubo([(84, 42), (78, 62), (80, 76), (72, 78)], EL, EB, 9)
    o.append(E(106, 34, 14, 18, "#cbd5e1", EB, 2.5))
    o += ollo(88, 30, 2.8)
    o.append(P([(84, 46), (94, 52), (86, 55)], "#ffffff", EB, 1.5))
    return o


def sorriso():
    o = fondo(CREMA)
    o += cara_sorriso(64, 50, 40)
    o.append(F("M42 60 Q64 66 86 60 Q80 82 64 82 Q48 82 42 60 Z", "#7f1d1d", "#9a3412", 3))
    o.append(F("M45 62 Q64 67 83 62 L81 67 Q64 71 47 67 Z", "#ffffff"))
    o += man_dedo((88, 66), (166, 92), ("#3b82f6", "#1e3a8a"))
    return o


def nariz(cor="#5a3a1a", manga=("#ef4444", "#991b1b"), lado=1, fondo_cor=CREMA):
    def dibuja():
        o = fondo(fondo_cor)
        cx = 80 - 16 * lado
        o.extend(cara_sorriso(cx, 50, 40, cor))
        o.append(E(cx, 55, 8, 7, "#fb923c", "#c2410c", 2.5))
        o.append(L(f"M{cx - 16} 74 Q{cx} 86 {cx + 16} 74", "#9a3412", 3))
        o.extend(man_dedo((cx + 6 * lado, 58), (80 + 86 * lado, 94), manga))
        return o
    return dibuja


def porquiño_pe():
    o = fondo("#dcfce7")
    o.append(R(10, 66, 140, 40, 12, "#bfdbfe", "#1d4ed8", 2.5))
    o += pe(86, 52, 1.25)
    o += man_dedo((58, 27), (-6, 62), ("#a855f7", "#6b21a8"))
    return o


def dedas():
    o = fondo(CEO)
    o += pe(70, 52, 1.25)
    o.append(onda(76))
    for x, y, r in ((18, 62, 11), (32, 78, 8), (120, 66, 12), (138, 80, 8), (104, 82, 7), (14, 84, 6),
                    (58, 74, 7), (148, 58, 6), (128, 30, 6), (140, 18, 4)):
        o.append(E(x, y, r, r, "#ffffff", "#0ea5e9", 2))
        o.append(E(x - r * .3, y - r * .3, r * .22, r * .22, "#bae6fd"))
    o += man_dedo((100, 36), (166, 14), ("#22c55e", "#15803d"))
    return o


def parque_outono():
    o = fondo(CEO)
    o += suelo(76, "#a3c76d", "#4d7c0f")
    o += arbol_outono(36, 84, ((36, 24, 24), (18, 38, 17), (56, 36, 18), (38, 44, 15)))
    for y in (56, 63):
        o.append(R(84, y, 62, 6, 2, "#b45309", "#78350f", 2))
    o.append(R(82, 72, 66, 7, 2, "#b45309", "#78350f", 2))
    o.append(L("M90 56 L90 92 M140 56 L140 92", "#44403c", 4))
    for i, (x, y) in enumerate(((14, 88), (32, 94), (54, 86), (70, 93), (96, 90), (118, 94), (136, 88),
                                (76, 80), (150, 82), (66, 46))):
        o += folla(x, y, 1.35, ("#ea580c", "#b45309", "#f59e0b")[i % 3])
    return o


def coche_quedo():
    o = fondo(CEO)
    o += suelo(86, "#94a3b8", "#475569")
    o.append(F("M8 74 L12 50 L28 46 L46 10 L120 10 L140 46 L152 52 L154 74 Z", "#ef4444", "#991b1b", 3))
    o.append(R(46, 16, 74, 42, 5, "#bae6fd", "#991b1b", 3))
    o += cabeza(82, 38, 20, "nino", boca=False)
    o.append(E(82, 50, 4, 2.5, "#9a3412"))
    o += tubo([(84, 68), (83, 46)], PEL, PELB, 5.5)  # el dedo en los labios
    o.append(E(88, 66, 9, 8, PEL, PELB, 2.5))
    for x in (38, 122):
        o.append(E(x, 78, 13, 13, TINTA, "#0f172a", 2))
        o.append(E(x, 78, 5, 5, "#cbd5e1"))
    o.append(L("M141 22 Q145 26 141 30 M148 18 Q155 26 148 34", "#475569", 2))
    return o


def familia():
    o = fondo(CREMA)
    o += suelo(90, "#d6a15e", "#92400e")
    o += persoa(22, 92, 66, "avoa", ("#a855f7", "#6b21a8"), saia=True)
    o += persoa(55, 92, 76, "home", ("#3b82f6", "#1e3a8a"), "#1f2937")
    o += persoa(96, 92, 72, "muller", ("#22c55e", "#15803d"), "#7c2d12", saia=True, brazos=False)
    # el bebé en brazos
    o.append(R(94, 46, 18, 20, 8, "#fde047", "#a16207", 2))
    o += cabeza(103, 42, 8.5, "bebe")
    o += tubo([(86, 48), (90, 62), (110, 60)], PEL, PELB, 4.5)
    o += persoa(136, 92, 48, "muller", ("#ec4899", "#9d174d"), "#b45309", saia=True)
    return o


def con_avoa():
    o = fondo(CREMA)
    o.append(R(12, 34, 136, 62, 16, "#f97316", "#9a3412", 3))  # el sofá
    o.append(R(4, 62, 22, 36, 9, "#fb923c", "#9a3412", 3))
    o.append(R(134, 62, 22, 36, 9, "#fb923c", "#9a3412", 3))
    o.append(R(34, 46, 44, 46, 14, "#a855f7", "#6b21a8", 3))
    o += cabeza(56, 34, 18, "avoa")
    o.append(R(92, 58, 30, 34, 10, "#22c55e", "#15803d", 3))
    o += cabeza(107, 46, 15, "nino")
    # el libro abierto, grande, en el regazo de las dos
    o.append(P([(46, 68), (82, 74), (82, 96), (46, 90)], "#ffffff", "#1e3a8a", 3))
    o.append(P([(82, 74), (118, 68), (118, 90), (82, 96)], "#ffffff", "#1e3a8a", 3))
    o.append(L("M52 76 L76 80 M52 83 L76 87", "#94a3b8", 2))
    o.append(E(101, 80, 7, 7, "#fbbf24", "#92400e", 2))
    o += [E(46, 80, 6, 7, PEL, PELB, 2), E(118, 80, 6, 7, PEL, PELB, 2)]
    return o


def avo_ventana():
    o = fondo("#fde68a")
    for x in range(6, 160, 22):
        o.append(L(f"M{x} 0 L{x} 100", "#fcd34d", 3))
    o.append(R(34, 6, 92, 82, 4, "#7dd3fc", "#78350f", 6))
    o.append(R(58, 62, 44, 24, 10, "#16a34a", "#14532d", 2.5))
    o += cabeza(78, 42, 23, "avo")
    o += tubo([(100, 68), (116, 56), (114, 36)], "#16a34a", "#14532d", 9)  # saluda
    o.append(E(114, 29, 9, 10, PEL, PELB, 2.5))
    for dx in (-7, -2, 3, 8):
        o += tubo([(114 + dx, 24), (114 + dx * 1.3, 13)], PEL, PELB, 4)
    o.append(R(26, 86, 108, 9, 2, "#b45309", "#78350f", 3))
    o.append(L("M130 16 Q138 24 132 32 M137 10 Q149 24 140 38", "#1e3a8a", 2.5))
    return o


def cu():
    o = fondo(CEO)
    o += suelo(84, "#d6a15e", "#92400e")
    # sentado y de espaldas: pelo, espalda y culo
    for s in (-1, 1):
        o += tubo([(70 + s * 26, 78), (70 + s * 46, 88)], "#1d4ed8", "#1e3a8a", 11)
        o.append(E(70 + s * 50, 89, 7, 5, TINTA))
    for s in (-1, 1):
        o += tubo([(70 + s * 18, 42), (70 + s * 32, 62)], PEL, PELB, 8)
    o.append(R(48, 34, 44, 38, 14, "#ef4444", "#991b1b", 3))
    for s in (-1, 1):
        o.append(E(70 + s * 14, 76, 17, 14, "#2563eb", "#1e3a8a", 3))
    o.append(L("M70 64 L70 87", "#1e3a8a", 3))
    for s in (-1, 1):
        o.append(E(70 + s * 18, 22, 5, 6, PEL, PELB, 2))
    o.append(E(70, 20, 18, 18, "#5a3a1a", "#3b2410", 2.5))
    o += flecha((150, 44), (103, 73), "#dc2626", 8)
    return o


def lupa_maza():
    o = fondo("#f0fdf4")
    o += suelo(88, "#d6a15e", "#92400e")
    o += tubo([(100, 68), (136, 92)], "#92400e", "#451a03", 11)
    o.append(E(72, 44, 39, 39, "#e0f2fe", "#475569", 7))
    o.append(F("M72 30 C56 18 40 32 46 52 C52 72 64 74 72 68 C80 74 92 72 98 52 C104 32 88 18 72 30 Z",
               "#dc2626", "#7f1d1d", 3))
    o.append(L("M72 30 Q72 20 78 15", "#451a03", 3.5))
    o.append(P([(76, 22), (92, 16), (86, 28)], "#22c55e", "#15803d", 1.5))
    o.append(E(58, 40, 5, 8, "#fca5a5"))
    o.append(L("M42 34 Q48 16 64 12", "#ffffff", 4))
    return o


def araña():
    o = fondo("#f0fdf4")
    for x, y in ((24, 8), (136, 8)):
        o.append(L(f"M{x} {y} L80 46", "#cbd5e1", 1.5))
    for s in (-1, 1):
        for rodilla, punta in (((34, 10), (58, 4)), ((48, 26), (72, 34)),
                               ((50, 56), (70, 70)), ((36, 74), (52, 94))):
            d = f"M{80 + s * 12} 50 L{80 + s * rodilla[0]} {rodilla[1]} L{80 + s * punta[0]} {punta[1]}"
            o.append(L(d, "#111827", 5.5))
    o.append(E(80, 62, 22, 20, "#374151", "#111827", 3))
    o.append(E(80, 38, 17, 15, "#4b5563", "#111827", 3))
    for x in (73, 87):
        o.append(E(x, 36, 6, 6.5, "#ffffff"))
        o += ollo(x, 37, 3)
    o.append(L("M73 46 Q80 51 87 46", "#ffffff", 2.5))
    return o


def doce_ou_acedo():
    o = fondo("#ffffff")
    o.append(R(0, 0, 80, 100, 0, "#fce7f3"))
    o.append(R(80, 0, 80, 100, 0, "#ecfccb"))
    o.append(L("M80 4 L80 96", "#64748b", 3))
    o += amorodo(40, 52)
    o += limon(120, 54, 24, 19)
    return o


def mais_acedo():
    o = fondo("#ecfccb")
    o += cara_xesto(54, 54, 36, "acido")
    o += limon(127, 58, 23, 18)
    return o


def amargo():
    o = fondo("#e0f2fe")
    o += cara_xesto(54, 52, 36, "amargo", "#1f2937")
    o.append(E(128, 56, 24, 22, "#65a30d", "#3f6212", 3))
    o.append(E(128, 56, 17, 15.5, "#d9f99d", "#3f6212", 2))
    for i in range(8):
        a = math.radians(i * 45)
        o.append(L(f"M128 56 L{round(128 + 16 * math.cos(a), 1)} {round(56 + 14.5 * math.sin(a), 1)}", "#65a30d", 2))
    return o


def brocoli():
    o = fondo(CREMA)
    o += suelo(88, "#d6a15e", "#92400e")
    o.append(P([(64, 58), (96, 58), (92, 90), (68, 90)], "#a3e635", "#3f6212", 3))
    o += tubo([(72, 62), (54, 48)], "#a3e635", "#3f6212", 9) + tubo([(88, 62), (106, 48)], "#a3e635", "#3f6212", 9)
    bolas = ((48, 44, 20), (112, 44, 20), (62, 28, 21), (98, 28, 21), (80, 20, 19), (80, 42, 22))
    for x, y, r in bolas:
        o.append(E(x, y, r, r * .92, "#16a34a", "#14532d", 3))
    for x, y, r in bolas:
        for dx, dy in ((-7, -5), (6, -7), (1, 4), (-9, 6), (9, 5)):
            o.append(E(x + dx, y + dy, 3, 3, "#4ade80"))
    return o


def rio_abaixo():
    o = fondo("#86c96a")
    o.append(R(-2, -2, 164, 22, 0, "#e0f2fe"))
    # el río baja de arriba a la izquierda hasta abajo, con sus dos orillas
    o.append(F("M26 20 C60 40 40 66 46 102 L150 102 C118 60 92 36 50 20 Z", "#38bdf8", "#a16207", 5))
    o.append(L("M48 34 Q56 40 64 36 M60 88 Q70 94 80 88 M110 90 Q118 96 126 90", "#e0f2fe", 3))
    for x, y in ((18, 64), (140, 36)):
        o += tubo([(x, y + 14), (x, y)], "#92400e", "#451a03", 5)
        o.append(E(x, y - 8, 13, 13, "#15803d", "#14532d", 2.5))
    # la barca con una niña que rema
    o.append(R(72, 46, 18, 22, 7, "#ef4444", "#991b1b", 2.5))
    o += cabeza(81, 38, 12, "muller", "#7c2d12")
    o.append(P([(50, 60), (116, 62), (104, 80), (66, 79)], "#b45309", "#451a03", 3))
    o.append(L("M58 68 L108 70", "#fbbf24", 3))
    o += tubo([(92, 54), (124, 84)], "#d97706", "#78350f", 4)
    o.append(E(127, 87, 5, 9, "#d97706", "#78350f", 2))
    o += flecha((124, 46), (140, 66), "#1e3a8a", 6)
    return o


def monte_mar():
    o = fondo(CEO)
    o.append(P([(-2, 92), (42, 8), (100, 92)], "#a8a29e", "#57534e", 3))
    o.append(P([(30, 32), (42, 8), (56, 30), (46, 26), (40, 34), (36, 27)], "#ffffff", "#94a3b8", 1.5))
    o.append(P([(-2, 72), (60, 60), (114, 86), (162, 70), (162, 102), (-2, 102)], "#86c96a", "#3f7d2e", 2.5))
    o.append(F("M112 102 C108 78 130 68 162 70 L162 102 Z", "#1d4ed8", "#1e3a8a", 2.5))
    o.append(L("M44 30 C72 46 40 62 66 72 C92 82 100 66 128 86", "#075985", 11))
    o.append(L("M44 30 C72 46 40 62 66 72 C92 82 100 66 128 86", "#38bdf8", 7))
    o.append(L("M126 92 Q132 88 138 92 Q144 96 150 92", "#e0f2fe", 2.5))
    o.append(E(140, 18, 11, 11, "#fbbf24", "#d97706", 2.5))
    return o


def vila_medrou():
    o = fondo(CEO)
    o += suelo(86)
    o += casa(12, 88, 30, 26)
    o += flecha((52, 70), (72, 70), "#1e3a8a", 7)
    o += casa(84, 68, 17, 24, "#bfdbfe", "#1d4ed8") + casa(110, 62, 19, 30, "#fecaca")
    o += casa(136, 66, 17, 24, "#bbf7d0", "#15803d")
    o += casa(86, 92, 20, 20) + casa(114, 94, 18, 24, "#e9d5ff", "#7e22ce") + casa(138, 90, 17, 20, "#fed7aa")
    return o


def vila_de_antes():
    o = fondo("#e0f2fe")
    o += suelo(88)
    for x, h, p, t in ((6, 22, "#fde68a", "#dc2626"), (30, 32, "#bfdbfe", "#1d4ed8"),
                       (56, 24, "#fecaca", "#dc2626"), (80, 34, "#bbf7d0", "#15803d"),
                       (106, 26, "#e9d5ff", "#7e22ce"), (132, 30, "#fed7aa", "#dc2626")):
        o += casa(x, 92, 19, h, p, t)
    o.extend([E(134, 52, 4, 4, "#ffffff", "#64748b", 2), E(122, 46, 6, 5, "#ffffff", "#64748b", 2)])
    o += nube(76, 24, 44, 24)
    o += casa(66, 38, 20, 16)
    return o


def avoa_nai():
    o = fondo(CREMA)
    o += suelo(90, "#d6a15e", "#92400e")
    o += persoa(48, 92, 80, "avoa", ("#a855f7", "#6b21a8"), saia=True)
    o += tubo([(70, 58), (72, 92)], "#b45309", "#78350f", 4)  # el bastón
    o.append(L("M70 58 Q70 51 76 53", "#78350f", 4))
    o += persoa(112, 92, 80, "muller", ("#22c55e", "#15803d"), "#5a3a1a")
    return o


def bisavos():
    o = fondo("#e7d3a8")
    o.append(R(10, 5, 140, 90, 3, "#fef3c7", "#6b4423", 8))
    for x, tipo, roupa, saia in ((54, "avoa", ("#7c6f9b", "#3f3a55"), True),
                                 (108, "avo", ("#8a6d4b", "#4a2e14"), False)):
        o.append(R(x - 24, 62, 48, 30, 14, *roupa, 3))
        o += cabeza(x, 44, 21, tipo)
        o.append(L(f"M{x - 9} 27 Q{x} 24 {x + 9} 27 M{x - 17} 50 L{x - 12} 52 M{x + 17} 50 L{x + 12} 52", "#b9794a", 1.6))
    return o


def gato_sombreiro():
    o = fondo("#dbeafe")
    o += suelo(90, "#d6a15e", "#92400e")
    o.append(E(80, 82, 28, 18, "#f59e0b", "#92400e", 3))
    o += gato_cara(80, 56, 1.35)
    o.append(R(62, 6, 36, 28, 3, "#2563eb", "#1e3a8a", 3))
    o.append(R(62, 23, 36, 7, 0, "#ef4444"))
    o.append(R(48, 31, 64, 7, 3, "#2563eb", "#1e3a8a", 3))
    return o


def porquiño_porta():
    o = fondo(CEO)
    o += suelo(88)
    o.append(R(82, 8, 68, 82, 2, "#fde68a", "#92400e", 3))
    o.append(R(94, 20, 44, 70, 3, "#b45309", "#451a03", 3.5))
    o.append(L("M108 24 L108 88 M123 24 L123 88", "#92400e", 2))
    o.append(E(102, 56, 3.5, 3.5, "#fde047", "#92400e", 1.5))
    ROSA, BORDE = "#f9a8d4", "#9d174d"
    for x in (34, 56):
        o.append(R(x - 6, 76, 12, 15, 4, ROSA, BORDE, 2.5))
    o.append(E(44, 68, 22, 19, ROSA, BORDE, 3))
    o += tubo([(58, 62), (88, 48)], ROSA, BORDE, 8)  # llama a la puerta
    o.append(E(90, 47, 6, 6, ROSA, BORDE, 2.5))
    for s in (-1, 1):
        o.append(P([(44 + s * 18, 30), (44 + s * 21, 10), (44 + s * 4, 21)], ROSA, BORDE, 2.5))
    o.append(E(44, 38, 22, 20, ROSA, BORDE, 3))
    o.append(E(44, 46, 11, 8, "#f472b6", BORDE, 2.5))
    o += [E(40, 46, 2, 3, BORDE), E(48, 46, 2, 3, BORDE)] + ollo(36, 33, 3) + ollo(52, 33, 3)
    o.append(L("M86 34 L90 27 M96 40 L104 36 M95 52 L103 55", "#1e3a8a", 3))
    return o


def ladrillo_palla():
    o = fondo(CEO)
    o += suelo(88)
    o.append(R(10, 34, 78, 58, 1, "#dc2626", "#7f1d1d", 3))
    for i, y in enumerate(range(43, 90, 9)):
        o.append(L(f"M10 {y} L88 {y}", "#fecaca", 2))
        for x in range(20 + 9 * (i % 2), 88, 18):
            o.append(L(f"M{x} {y - 9} L{x} {y}", "#fecaca", 2))
    o.append(P([(3, 36), (49, 6), (95, 36)], "#7c2d12", "#451a03", 3))
    o.append(R(40, 64, 18, 28, 2, "#92400e", "#451a03", 2.5))
    o.append(R(112, 66, 34, 26, 1, "#fde047", "#a16207", 2.5))
    for x in range(116, 146, 6):
        o.append(L(f"M{x} 68 L{x - 2} 90", "#ca8a04", 2))
    o.append(P([(104, 68), (129, 46), (154, 68)], "#facc15", "#a16207", 2.5))
    o.append(L("M129 48 L116 68 M129 48 L129 68 M129 48 L142 68", "#ca8a04", 2))
    o.append(R(123, 76, 12, 16, 2, "#92400e", "#451a03", 2))
    return o


def lobo_amable():
    o = fondo("#e0f2fe")
    o += suelo(86)
    o.append(E(58, 86, 30, 18, "#9ca3af", "#374151", 3))
    o += lobo(58, 56, 1.25)
    o += tubo([(84, 80), (108, 62)], "#9ca3af", "#374151", 9)
    o += tubo([(110, 66), (110, 38)], "#22c55e", "#15803d", 3.5)
    for i in range(6):
        a = math.radians(i * 60)
        o.append(E(round(110 + 9 * math.cos(a), 1), round(34 + 9 * math.sin(a), 1), 7, 7, "#f472b6", "#9d174d", 2))
    o.append(E(110, 34, 6, 6, "#fde047", "#a16207", 2))
    o += corazon(138, 24, 1.3)
    return o


def lua_aperta():
    o = fondo(CREMA)
    o += suelo(88, "#d6a15e", "#92400e")
    o += lua_b(64, 94, 82, mans=False, brazo_d=60, brazo_e=60)
    o += persoa(104, 92, 68, "nino", ("#ef4444", "#991b1b"), brazos=False)
    # los brazos rodean a Lúa y ella se deja
    o += tubo([(96, 56), (70, 66), (48, 60)], PEL, PELB, 6)
    o.append(E(48, 60, 4.5, 4.5, PEL, PELB, 2))
    o += corazon(128, 22, 1.2)
    o += [L("M22 34 Q15 44 22 54 M14 30 Q4 44 14 58", "#d97706", 2.5)]
    return o


def lua_grazas():
    o = fondo("#e0f2fe")
    o += suelo(88)
    o += lua_b(42, 94, 82)
    o += persoa(118, 92, 68, "nino", ("#ef4444", "#991b1b"), brazos=False)
    o += tubo([(108, 50), (96, 66)], PEL, PELB, 5)
    o += tubo([(128, 50), (142, 40), (140, 22)], PEL, PELB, 5)  # saluda
    o.append(E(140, 17, 7, 7, PEL, PELB, 2.5))
    o.append(L("M150 8 Q157 16 152 26", "#1e3a8a", 2.5))
    o += corazon(80, 26, 1.4)
    return o


def lua_cara():
    # Solo la cabeza de Lúa, de las orejas a la barbilla: el cuerpo no cabe.
    formas = lua_b(80, 178, 176)
    return fondo("#fef3c7") + formas[next(i for i, f in enumerate(formas) if f["t"] == "poli"):]


def lua_gata():
    return fondo("#e0f2fe") + suelo(88) + lua_b(80, 95, 92)


def barcos():
    o = fondo("#e0f2fe")
    o.append(onda(72))
    for x, y, s, vela, casco in ((36, 70, .75, "#fde047", "#2563eb"), (114, 70, 1.1, "#ffffff", "#dc2626")):
        o.append(L(f"M{x} {y} L{x} {y - 52 * s}", "#78350f", 4))
        o.append(P([(x + 3, y - 52 * s), (x + 28 * s, y - 10 * s), (x + 3, y - 10 * s)], vela, "#334155", 2.5))
        o.append(P([(x - 28 * s, y - 2), (x + 30 * s, y - 2), (x + 18 * s, y + 16 * s), (x - 18 * s, y + 16 * s)],
                   casco, "#1e293b", 3))
    for y in (30, 46, 62):
        o.append(L(f"M62 {y} L{96 if y < 60 else 82} {y}", "#1e3a8a", 4))
    return o


def pedra_cortiza():
    o = fondo("#f0f9ff")
    o.append(R(6, 28, 148, 70, 4, "#7dd3fc", "#475569", 4))
    o.append(L("M8 30 Q28 24 48 30 T88 30 T128 30 T152 30", "#0284c7", 3))
    o += suelo(90, "#d6a15e", "#92400e")
    # el corcho flota arriba
    o.append(R(28, 14, 36, 24, 7, "#e7b877", "#78350f", 3))
    for x, y in ((36, 21), (48, 28), (56, 20), (40, 32)):
        o.append(E(x, y, 2, 2, "#92400e"))
    o.append(P([(92, 90), (98, 70), (116, 64), (134, 72), (140, 90)], "#78716c", "#292524", 3))
    o.append(E(108, 74, 7, 4, "#a8a29e"))
    for x, y, r in ((114, 52, 4), (108, 40, 3), (118, 34, 2.5)):
        o.append(E(x, y, r, r, "#f0f9ff", "#075985", 2))
    o += flecha((142, 40), (142, 66), "#1e3a8a", 6)
    return o


def gaivota_corvo():
    o = fondo("#e0f2fe")
    o.append(onda(82))
    o.append(E(138, 18, 11, 11, "#fbbf24", "#d97706", 2.5))
    # la gaviota, blanca, arriba del todo
    o.append(F("M14 22 Q34 4 52 24 Q70 4 92 20 Q72 18 60 34 Q52 40 44 33 Q34 18 14 22 Z", "#ffffff", "#475569", 2.5))
    o.append(E(53, 28, 9, 6, "#ffffff", "#475569", 2))
    o.append(E(62, 23, 5.5, 5, "#ffffff", "#475569", 2))
    o.append(P([(66, 22), (76, 25), (66, 27)], "#f59e0b", "#b45309", 1.5))
    o += ollo(63, 22, 1.5)
    # el cormorán, negro, rozando el agua
    o.append(F("M84 72 Q94 52 110 70 Q122 56 138 68 L112 78 Z", "#374151", "#0f172a", 2.5))
    o.append(E(108, 74, 17, 8, "#1f2937", "#0f172a", 2.5))
    o.append(L("M122 72 Q134 70 138 60", "#1f2937", 7))
    o.append(E(139, 59, 6, 5, "#1f2937", "#0f172a", 2))
    o.append(P([(143, 57), (156, 60), (143, 62)], "#f59e0b", "#b45309", 1.5))
    o.append(E(140, 58, 1.6, 1.6, "#ffffff"))
    o += flecha((14, 72), (14, 44), "#1e3a8a", 6)
    return o


def boto_de_menos():
    o = fondo(CREMA)
    o += persoa(36, 94, 62, "nino", ("#ef4444", "#991b1b"))
    o.extend([E(56, 42, 3.5, 3.5, "#ffffff", "#64748b", 2), E(68, 36, 5.5, 5, "#ffffff", "#64748b", 2)])
    o += nube(112, 38, 40, 34)
    o += cabeza(103, 40, 17, "muller", "#1f2937")
    o += corazon(131, 36, 1.15)
    return o


# clave → (dibujo, lo que se ve, lo que enseña)
DEBUXOS = {
    "pal_xesto_where_is_the_squirrel": (esquío, "Una ardilla asomada en un árbol de otoño.", ["ardilla", "árbol"]),
    "pal_xesto_where_s_the_monkey": (mono, "Un mono colgado de la rama de un árbol.", ["mono", "árbol"]),
    "pal_xesto_which_one_is_blue": (azul, "Un cuadrado azul grande y un dedo que lo señala.", ["azul", "dedo"]),
    "pal_xesto_which_is_the_biggest": (maior, "Un ratón, un gato y un elefante, de menor a mayor.", ["ratón", "gato", "elefante"]),
    "pal_xesto_where_s_the_smile": (sorriso, "Una cara con una gran sonrisa y un dedo que la señala.", ["cara", "sonrisa", "dedo"]),
    "pal_xesto_where_s_your_nose": (nariz(), "Una cara y un dedo en la nariz.", ["cara", "nariz", "dedo"]),
    "pal_xesto_simon_says_touch_your_nose": (nariz("#1f2937", ("#3b82f6", "#1e3a8a"), -1, "#e0f2fe"),
                                             "Una cara que se toca la nariz con el dedo.", ["cara", "nariz", "dedo"]),
    "pal_xesto_this_little_piggy": (porquiño_pe, "Un pie descalzo y una mano que toca un dedo.", ["pie", "dedos"]),
    "pal_xesto_where_are_your_toes": (dedas, "Un pie descalzo en el baño, con burbujas, y un dedo que señala los dedos.", ["pie", "dedos", "burbujas"]),
    "pal_xesto_autumn_park": (parque_outono, "Un parque con un árbol marrón y naranja, un banco y hojas en el suelo.", ["parque", "árbol", "banco", "hojas"]),
    "pal_xesto_quiet_car": (coche_quedo, "Un coche con un niño que pide silencio con el dedo en los labios.", ["coche", "silencio"]),
    "pal_xesto_all_the_family": (familia, "La familia: la abuela, dos adultos, una niña y un bebé.", ["abuela", "adultos", "niña", "bebé"]),
    "pal_xesto_with_grandma": (con_avoa, "Una abuela y un niño leen juntos un libro.", ["abuela", "niño", "libro"]),
    "pal_xesto_here_s_grandad": (avo_ventana, "El abuelo saluda desde una ventana.", ["abuelo", "ventana"]),
    "pal_cur_bottom": (cu, "Un niño sentado de espaldas y una flecha al culito.", ["culo", "niño", "flecha"]),
    "pal_xesto_can_you_find_something_red": (lupa_maza, "Una lupa sobre una manzana roja.", ["lupa", "manzana", "rojo"]),
    "pal_xesto_how_many_legs_has_it_got": (araña, "Una araña de ocho patas.", ["araña", "ocho patas"]),
    "pal_xesto_is_it_sweet_or_sour": (doce_ou_acedo, "Una fresa a un lado y un limón al otro.", ["fresa", "limón"]),
    "pal_xesto_sourer": (mais_acedo, "Un limón y una cara apretada de ácido.", ["limón", "cara"]),
    "pal_xesto_bitter": (amargo, "Una lima y una cara de amargo con la lengua fuera.", ["lima", "cara"]),
    "pal_xesto_what_colour_is_broccoli": (brocoli, "Un brócoli grande y verde.", ["brócoli", "verde"]),
    "pal_gently_down_the_stream": (rio_abaixo, "Una barca que baja por un río con sus dos orillas.", ["barca", "río"]),
    "pal_xesto_where_does_the_river_go": (monte_mar, "Un río que baja del monte al mar.", ["río", "monte", "mar"]),
    "pal_xesto_the_town_was_small_but_now_it_is_big": (vila_medrou, "Una casa, una flecha y muchas casas.", ["casa", "flecha", "casas"]),
    "pal_xesto_was_the_town_always_big": (vila_de_antes, "Muchas casas y, en una nube de pensamiento, una sola.", ["casas", "pensamiento"]),
    "pal_xesto_my_grandma_is_older_than_my_mum": (avoa_nai, "Una abuela con bastón y una madre.", ["abuela", "madre"]),
    "pal_xesto_great_grandparents": (bisavos, "Los bisabuelos, muy mayores, en un marco.", ["bisabuela", "bisabuelo", "marco"]),
    "pal_xesto_cat_and_hat_rhyme": (gato_sombreiro, "Un gato con sombrero.", ["gato", "sombrero"]),
    "pal_xesto_little_pig_let_me_in": (porquiño_porta, "Un cerdito llama a una puerta.", ["cerdito", "puerta"]),
    "pal_xesto_the_brick_house_is_stronger_than_the_straw_house": (ladrillo_palla, "Una casa de ladrillo grande y una casa de paja.", ["casa de ladrillo", "casa de paja"]),
    "pal_xesto_what_if_the_wolf_was_kind": (lobo_amable, "Un lobo sonriente que ofrece una flor, con un corazón.", ["lobo", "flor", "corazón"]),
    "pal_hug_l_a_goodbye": (lua_aperta, "Un niño abraza a Lúa, la gata.", ["Lúa", "gata", "abrazo"]),
    "pal_thank_you_l_a": (lua_grazas, "Lúa, la gata, y un niño que la saluda, con un corazón.", ["Lúa", "gata", "saludo", "corazón"]),
    "pal_xesto_which_boat_is_faster": (barcos, "Dos barcos, uno delante con líneas de velocidad.", ["barcos", "velocidad"]),
    "pal_xesto_the_stone_sinks_but_the_cork_floats": (pedra_cortiza, "Un corcho flota arriba y una piedra está en el fondo.", ["corcho", "piedra", "agua"]),
    "pal_xesto_the_gull_flies_higher_than_the_cormorant": (gaivota_corvo, "Una gaviota arriba y un cormorán cerca del agua.", ["gaviota", "cormorán"]),
    "pal_miss": (boto_de_menos, "Un niño piensa en su amiga, con un corazón.", ["niño", "amiga", "corazón"]),
    "pal_sentido_cara_lua": (lua_cara, "La cara de Lúa, la gata.", ["Lúa", "gata", "cara"]),
    "pal_sentido_lua": (lua_gata, "Lúa, la gata.", ["Lúa", "gata"]),
    "pal_spotty": (None, "Una camiseta llena de lunares.", ["lunares"]),
}


def lunares():
    o = fondo("#fef3c7")
    o.append(P([(56, 8), (104, 8), (146, 30), (132, 52), (116, 44), (116, 94), (44, 94), (44, 44), (28, 52),
                (14, 30)], "#22c55e", "#15803d", 4))
    o.append(F("M62 8 Q80 30 98 8 Z", "#fef3c7", "#15803d", 3))
    for x, y, cor in ((58, 34, "#fde047"), (84, 40, "#ef4444"), (104, 28, "#ffffff"), (68, 56, "#ffffff"),
                      (100, 58, "#fde047"), (54, 78, "#ef4444"), (84, 74, "#3b82f6"), (106, 80, "#ef4444"),
                      (32, 36, "#3b82f6"), (128, 36, "#3b82f6")):
        o.append(E(x, y, 7.5, 7.5, cor, "#14532d", 2))
    return o


DEBUXOS["pal_spotty"] = (lunares, *DEBUXOS["pal_spotty"][1:])



# ── O-20261224-1, una sola imagen responde: las que no enseñaban lo pedido ──
def sol(x, y, r=13):
    o = []
    for i in range(8):
        a = math.radians(i * 45)
        o.append(L(f"M{x + r * 1.25 * math.cos(a):.1f} {y + r * 1.25 * math.sin(a):.1f} "
                   f"L{x + r * 1.65 * math.cos(a):.1f} {y + r * 1.65 * math.sin(a):.1f}", "#d97706", 3))
    o.append(E(x, y, r, r, "#fde047", "#d97706", 2.5))
    return o


def paxaro(x, y, s=1.0):
    o = [P([(x - 14 * s, y), (x - 27 * s, y - 7 * s), (x - 27 * s, y + 7 * s)], "#1d4ed8", "#1e3a8a", 2)]
    o.append(E(x, y, 16 * s, 11 * s, "#3b82f6", "#1e3a8a", 2.5))
    o.append(E(x + 14 * s, y - 7 * s, 8 * s, 8 * s, "#3b82f6", "#1e3a8a", 2.5))
    o.append(P([(x + 21 * s, y - 9 * s), (x + 30 * s, y - 6 * s), (x + 21 * s, y - 3 * s)], "#f59e0b", "#92400e", 1.5))
    o.append(F(f"M{x - 8 * s} {y - 2 * s} Q{x - 6 * s} {y - 26 * s} {x + 10 * s} {y - 4 * s} Z",
               "#60a5fa", "#1e3a8a", 2))
    o += ollo(x + 16 * s, y - 9 * s, 1.8 * s)
    return o


def mollado():
    o = fondo(CEO)
    o += suelo(86)
    o += persoa(80, 92, 78, "nino", ("#2563eb", "#1e3a8a"))
    for x, y in ((66, 4), (96, 6), (60, 34), (102, 36), (58, 60), (104, 62), (70, 78), (92, 78),
                 (24, 14), (40, 40), (20, 58), (136, 12), (122, 38), (142, 58)):
        o.append(L(f"M{x} {y} L{x - 2} {y + 7}", "#0284c7", 4))
    return o


def ceo_noite():
    o = fondo("#1e2a5a")
    estrelas = ((22, 20, 6), (52, 38, 4), (80, 16, 7), (112, 32, 5), (140, 16, 6),
                (30, 58, 5), (72, 56, 5), (104, 62, 6), (138, 52, 4))
    for x, y, r in estrelas:
        o.append(P([(x + (r if i % 2 == 0 else r * .45) * math.cos(math.radians(i * 36 - 90)),
                     y + (r if i % 2 == 0 else r * .45) * math.sin(math.radians(i * 36 - 90))) for i in range(10)],
                   "#fde047", "#d97706", 1))
    o.append(P([(-2, 102), (-2, 84), (36, 76), (80, 84), (122, 74), (162, 84), (162, 102)], "#14532d", "#052e16", 2.5))
    return o


def ceo_gris():
    o = fondo("#cbd5e1")
    for x, y, rx, ry in ((34, 26, 30, 16), (92, 20, 34, 16), (132, 38, 26, 14), (58, 54, 32, 16), (112, 66, 30, 15)):
        o += [{**f, **{k: ("#94a3b8" if v == "#ffffff" else "#475569") for k, v in f.items()
                       if v in ("#ffffff", "#64748b")}} for f in nube(x, y, rx, ry)]
    return o


def ceo_grande():
    o = fondo("#7dd3fc")
    o += sol(132, 26, 14)
    o += nube(38, 30, 26, 14) + nube(112, 74, 28, 15) + nube(30, 80, 18, 10)
    o += paxaro(72, 54)
    return o


def goma():
    o = fondo(CREMA)
    o += suelo(84, "#d6a15e", "#92400e")
    o.append(L("M10 76 L44 76", "#475569", 4))
    o.append(P([(50, 56), (112, 30), (132, 56), (70, 82)], "#f472b6", "#9d174d", 3.5))
    o.append(P([(92, 39), (112, 30), (132, 56), (112, 65)], "#2563eb", "#1e3a8a", 3.5))
    for x, y in ((40, 88), (52, 92), (30, 92)):
        o.append(E(x, y, 3, 2, "#f9a8d4", "#9d174d", 1))
    return o


def escenario():
    o = fondo("#1e293b")
    o += suelo(82, "#b45309", "#78350f")
    o.append(P([(62, 0), (98, 0), (128, 90), (32, 90)], "#fde68a"))
    for x in (0, 138):
        o.append(R(x, 0, 22, 92, 2, "#b91c1c", "#7f1d1d", 3))
    return o


def actor():
    o = escenario()
    o += persoa(80, 93, 78, "nino", ("#7c3aed", "#4c1d95"))
    o.append(R(64, 3, 32, 17, 2, "#111827", "#000000", 2))
    o.append(R(55, 18, 50, 5, 2, "#111827"))
    o.append(R(64, 13, 32, 5, 0, "#ef4444"))
    return o


def actriz():
    o = escenario()
    o += persoa(78, 93, 80, "muller", ("#db2777", "#831843"), saia=True)
    o.append(L("M98 62 L110 50", "#475569", 4))
    o.append(E(112, 48, 6, 6, "#94a3b8", "#334155", 2))
    for x, y in ((124, 30), (116, 16)):
        o.append(E(x, y, 4, 3, "#fde047"))
        o.append(L(f"M{x + 4} {y} L{x + 4} {y - 12}", "#fde047", 2.5))
    return o


def raina():
    o = fondo("#ede9fe")
    o += suelo(88, "#d6a15e", "#92400e")
    o += persoa(80, 93, 72, "muller", ("#facc15", "#a16207"), saia=True)
    o.append(P([(58, 68), (102, 68), (112, 92), (48, 92)], "#facc15", "#a16207", 3))
    o.append(P([(65, 24), (62, 4), (72, 13), (80, 2), (88, 13), (98, 4), (95, 24)], "#f59e0b", "#92400e", 2.5))
    o.append(E(80, 17, 3.5, 3.5, "#ef4444"))
    return o


def xogador():
    o = fondo(CEO)
    o += suelo(84)
    o += persoa(58, 90, 76, "nino", ("#ef4444", "#991b1b"), brazos=True)
    o += tubo([(66, 68), (90, 78)], "#475569", "#1e293b", 8)
    o.append(E(93, 79, 7, 5, TINTA))
    o.append(E(120, 72, 15, 15, "#ffffff", "#0f172a", 3))
    o.append(P([(120, 64), (128, 70), (125, 79), (115, 79), (112, 70)], "#0f172a"))
    o.append(L("M140 62 L154 56 M142 74 L156 74", "#1e3a8a", 3))
    return o


def foto():
    o = fondo("#e7d3a8")
    o.append(R(26, 6, 108, 88, 3, "#ffffff", "#475569", 3))
    o.append(R(34, 14, 92, 62, 1, "#bae6fd", "#1e3a8a", 2))
    o.append(R(35, 60, 90, 15, 0, "#86c96a"))
    o.append(F("M96 62 C124 58 118 32 106 30 C110 44 100 52 90 54 Z", "#ea580c", "#7c2d12", 2.5))
    o.append(E(82, 60, 16, 12, "#ea580c", "#7c2d12", 2.5))
    for k in (-1, 1):
        o.append(P([(72 + k * 14, 40), (72 + k * 17, 20), (72 + k * 3, 32)], "#ea580c", "#7c2d12", 2.5))
    o.append(E(72, 44, 17, 15, "#f97316", "#7c2d12", 2.5))
    o.append(F("M57 46 Q72 66 87 46 Q72 52 57 46 Z", "#ffffff", "#7c2d12", 1.5))
    o += ollo(65, 41) + ollo(79, 41)
    o.append(E(72, 52, 3, 2.5, TINTA))
    o.append(R(68, 1, 26, 10, 1, "#fde047", "#a16207", 2))
    return o


def barca(x, y, cor="#dc2626", borde="#7f1d1d"):
    return [L(f"M{x} {y} L{x} {y - 22}", "#78350f", 3),
            P([(x + 2, y - 22), (x + 16, y - 6), (x + 2, y - 6)], "#ffffff", "#475569", 2),
            P([(x - 17, y - 2), (x + 17, y - 2), (x + 10, y + 8), (x - 10, y + 8)], cor, borde, 2.5)]


def ria():
    o = fondo(CEO)
    o += suelo(36)
    o.append(F("M62 36 C74 56 34 70 6 100 L154 100 C126 70 86 56 98 36 Z", "#38bdf8", "#0369a1", 3))
    o += barca(58, 82) + barca(106, 80, "#facc15", "#a16207") + barca(84, 60, "#22c55e", "#15803d")
    return o


def linha():
    o = fondo("#f8fafc")
    o.append(R(46, 14, 68, 68, 0, "#e0f2fe", "#94a3b8", 3))
    o.append(L("M46 82 L114 82", "#dc2626", 8))
    o += flecha((142, 56), (120, 79), "#1e3a8a", 5)
    return o


def arriba_do_todo():
    o = fondo(CREMA)
    o.append(R(46, 22, 68, 74, 4, "#e0f2fe", "#475569", 3.5))
    o.append(R(48, 34, 64, 60, 2, "#38bdf8"))
    o.append(R(66, 23, 28, 17, 4, "#d6a15e", "#92400e", 3))
    o += [E(74, 29, 1.6, 1.6, "#92400e"), E(84, 33, 1.6, 1.6, "#92400e")]
    o.append(E(80, 84, 14, 9, "#78716c", "#44403c", 3))
    o += flecha((140, 8), (100, 28), "#dc2626", 7)
    return o


def de_madeira():
    o = fondo(CEO)
    o.append(L("M80 68 L80 6", "#78350f", 5))
    o.append(P([(84, 8), (122, 52), (84, 52)], "#fef9c3", "#a16207", 2.5))
    o.append(P([(14, 54), (146, 54), (124, 90), (36, 90)], "#b45309", "#451a03", 3.5))
    o.append(L("M20 66 L140 66 M28 78 L132 78", "#451a03", 2.5))
    o.append(L("M52 54 L52 66 M100 54 L100 66 M76 66 L76 78 M58 78 L58 90 M106 78 L106 90", "#451a03", 2))
    o.append(E(40, 60, 3, 2, "#451a03"))
    o.append(E(118, 72, 3, 2, "#451a03"))
    o.append(onda(86))
    return o


def cesta(x, y, mazas):
    o = []
    for dx, dy in mazas:
        o.append(E(x + dx, y + dy, 7, 7, "#ef4444", "#991b1b", 2))
    o.append(P([(x - 22, y), (x + 22, y), (x + 16, y + 24), (x - 16, y + 24)], "#d97706", "#78350f", 3))
    o.append(L(f"M{x - 19} {y + 9} L{x + 19} {y + 9} M{x - 17} {y + 17} L{x + 17} {y + 17}", "#78350f", 1.5))
    return o


def o_que_mais():
    o = fondo(CREMA)
    o += suelo(86, "#d6a15e", "#92400e")
    o += cesta(28, 62, ((0, -3),)) + cesta(132, 62, ((-8, -3), (8, -3)))
    o += cesta(80, 62, ((-14, -3), (0, -3), (14, -3), (-8, -15), (8, -15), (0, -27)))
    return o


def abonda():
    o = fondo(CEO)
    o += suelo(86)
    o.append(L("M34 56 C34 -2 126 -2 126 56", "#78350f", 6))
    for x, y in ((48, 50), (66, 50), (84, 50), (102, 50), (116, 52), (56, 36), (76, 36), (96, 36), (66, 22),
                 (86, 22)):
        o.append(E(x, y, 11, 11, "#ef4444", "#991b1b", 2.5))
    o.append(P([(28, 52), (132, 52), (118, 92), (42, 92)], "#d97706", "#78350f", 3.5))
    o.append(L("M33 66 L127 66 M38 80 L122 80", "#78350f", 2))
    return o


def uvas_maduras():
    o = fondo("#fef9c3")
    o.append(L("M80 4 L80 24", "#78350f", 6))
    o.append(P([(84, 12), (112, 2), (122, 18), (100, 26)], "#22c55e", "#15803d", 2.5))
    for x, y in ((56, 30), (74, 28), (92, 30), (106, 34), (64, 44), (82, 44), (99, 47), (72, 59), (90, 59),
                 (80, 74), (81, 88)):
        o.append(E(x, y, 10, 10, "#6b21a8", "#3b0764", 2.5))
        o.append(E(x - 3, y - 4, 2.5, 2.5, "#e9d5ff"))
    return o


def lonxe():
    o = fondo("#1e293b")
    o.append(P([(-2, 102), (66, 40), (94, 40), (162, 102)], "#334155", "#64748b", 2))
    o.append(L("M80 98 L80 84 M80 74 L80 64 M80 56 L80 50", "#94a3b8", 3))
    for x, y, r in ((80, 20, 6),):
        o.append(P([(x + (r if i % 2 == 0 else r * .45) * math.cos(math.radians(i * 36 - 90)),
                     y + (r if i % 2 == 0 else r * .45) * math.sin(math.radians(i * 36 - 90))) for i in range(10)],
                   "#fde047", "#d97706", 1.2))
    o.append(E(80, 20, 12, 12, None, "#94a3b8", 1.5))
    return o


def ultima_folla():
    o = fondo(CEO)
    o += suelo(88)
    o += tubo([(36, 92), (38, 20)], "#92400e", "#451a03", 14)
    o += tubo([(38, 42), (108, 28)], "#92400e", "#451a03", 6)
    o += tubo([(36, 28), (14, 12)], "#92400e", "#451a03", 5)
    o += folla(108, 44, 2.6, "#ea580c")
    for x, y in ((66, 91), (92, 94), (122, 90), (144, 93)):
        o += folla(x, y, 1.2, "#b45309")
    return o


def plumas():
    o = fondo(CEO)
    for i, (x, y, cor) in enumerate(((150, 30, "#22c55e"), (154, 54, "#3b82f6"), (146, 78, "#a855f7"))):
        o.append(F(f"M68 54 Q{(68 + x) / 2} {y - 22 + i * 6} {x} {y} Q{(68 + x) / 2} {y + 16} 68 58 Z",
                   cor, "#1e3a8a", 2.5))
        o.append(L(f"M70 56 L{x - 6} {y}", "#1e3a8a", 1.5))
    o.append(E(56, 56, 24, 18, "#f97316", "#9a3412", 3))
    o.append(E(32, 38, 15, 14, "#f97316", "#9a3412", 3))
    o.append(P([(19, 36), (4, 42), (20, 46)], "#facc15", "#92400e", 2))
    o += ollo(28, 35, 3)
    o.append(L("M50 73 L48 88 M64 73 L66 88", "#92400e", 3.5))
    return o


def cabaza_pesa():
    o = fondo(CREMA)
    o += suelo(92, "#d6a15e", "#92400e")
    o.append(P([(80, 58), (66, 92), (94, 92)], "#94a3b8", "#334155", 3))
    o.append(L("M22 70 L138 40", "#334155", 6))
    o.append(E(44, 46, 26, 19, "#f97316", "#9a3412", 3))
    o.append(E(44, 46, 11, 19, None, "#9a3412", 2))
    o.append(L("M44 27 Q45 19 52 18", "#15803d", 5))
    o += folla(124, 33, 2.0, "#22c55e")
    o += flecha((10, 30), (10, 66), "#1e3a8a", 5)
    return o


def dragon_na_paxina():
    o = fondo("#dbeafe")
    o.append(R(10, 10, 140, 82, 4, "#7c2d12", "#451a03", 3))
    for x in (16, 80):
        o.append(R(x, 14, 64, 72, 2, "#fffbeb", "#a16207", 2))
    o.append(L("M26 30 L70 30 M26 44 L70 44 M26 58 L60 58", "#94a3b8", 3))
    o.append(E(108, 62, 20, 15, "#22c55e", "#15803d", 3))
    o.append(P([(116, 52), (138, 24), (136, 58)], "#86efac", "#15803d", 2.5))
    o.append(E(98, 38, 13, 12, "#22c55e", "#15803d", 3))
    o.append(E(89, 43, 9, 7, "#22c55e", "#15803d", 2.5))
    o += ollo(100, 35, 2.6)
    for x in (96, 106):
        o.append(P([(x - 4, 28), (x, 17), (x + 4, 28)], "#facc15", "#a16207", 1.5))
    o.append(L("M126 68 Q142 76 134 82", "#15803d", 5))
    return o


def cubo_con_globos():
    o = fondo(CEO)
    o += suelo(88)
    for x, y, cor in ((54, 38, "#ef4444"), (80, 30, "#facc15"), (106, 38, "#22c55e"), (68, 46, "#a855f7"),
                      (94, 46, "#f97316")):
        o.append(E(x, y, 15, 16, cor, "#334155", 2.5))
        o.append(E(x - 5, y - 6, 3, 4, "#ffffff"))
    o.append(L("M40 52 C40 8 120 8 120 52", "#64748b", 3))
    o.append(P([(38, 48), (122, 48), (110, 94), (50, 94)], "#3b82f6", "#1e3a8a", 3.5))
    o.append(R(36, 45, 88, 8, 3, "#60a5fa", "#1e3a8a", 2.5))
    return o


def flor_preciosa():
    o = fondo("#dcfce7")
    o += tubo([(80, 96), (80, 56)], "#22c55e", "#15803d", 6)
    o += folla(62, 80, 2.4, "#22c55e") + folla(100, 76, 2.4, "#22c55e")
    for i in range(8):
        a = math.radians(i * 45)
        o.append(E(round(80 + 23 * math.cos(a), 1), round(40 + 23 * math.sin(a), 1), 14, 14, "#ec4899", "#9d174d", 2.5))
    o.append(E(80, 40, 15, 15, "#fde047", "#a16207", 2.5))
    for x, y in ((26, 22), (136, 20), (132, 64), (28, 60)):
        o.append(P([(x, y - 9), (x + 3, y - 3), (x + 9, y), (x + 3, y + 3), (x, y + 9), (x - 3, y + 3),
                    (x - 9, y), (x - 3, y - 3)], "#facc15", "#d97706", 1.5))
    return o


def flor_nova():
    o = fondo(CEO)
    o += suelo(80, "#a16207", "#713f12")
    o += tubo([(80, 82), (80, 48)], "#22c55e", "#15803d", 5)
    o.append(F("M80 68 Q60 66 56 52 Q76 52 80 68 Z", "#4ade80", "#15803d", 2.5))
    o.append(F("M80 62 Q100 60 104 46 Q84 46 80 62 Z", "#4ade80", "#15803d", 2.5))
    o.append(F("M80 20 C66 30 64 50 80 54 C96 50 94 30 80 20 Z", "#f472b6", "#9d174d", 3))
    o.append(F("M80 54 C68 52 66 40 68 34 Q74 46 80 46 Q86 46 92 34 C94 40 92 52 80 54 Z",
               "#22c55e", "#15803d", 2))
    return o


def carpeta_cunha_flor():
    o = fondo("#dbeafe")
    o += suelo(90, "#d6a15e", "#92400e")
    o.append(R(34, 30, 92, 62, 4, "#2563eb", "#1e3a8a", 3))
    o.append(R(48, 6, 64, 70, 2, "#ffffff", "#334155", 2.5))
    o.append(L("M80 62 L80 36", "#15803d", 4))
    for i in range(6):
        a = math.radians(i * 60)
        o.append(E(round(80 + 11 * math.cos(a), 1), round(27 + 11 * math.sin(a), 1), 8, 8, "#ef4444", "#991b1b", 2))
    o.append(E(80, 27, 7, 7, "#fde047", "#a16207", 2))
    o.append(P([(30, 58), (130, 58), (124, 92), (36, 92)], "#60a5fa", "#1e3a8a", 3))
    return o


def paso_sobre_o_rio():
    o = fondo(CEO)
    o += suelo(62)
    o.append(R(-4, 70, 168, 34, 0, "#38bdf8", "#0369a1", 3))
    o.append(L("M16 82 Q28 77 40 82 T64 82 M92 90 Q104 85 116 90 T140 90", "#e0f2fe", 3))
    for x in (38, 118):
        o.append(R(x, 40, 9, 40, 1, "#a8a29e", "#57534e", 2.5))
    o.append(R(-4, 32, 168, 12, 0, "#64748b", "#334155", 3))
    o.append(R(58, 14, 40, 14, 5, "#ef4444", "#991b1b", 2.5))
    o.append(R(68, 7, 22, 10, 4, "#fecaca", "#991b1b", 2))
    for x in (68, 88):
        o.append(E(x, 29, 5, 5, "#1f2937"))
    return o


def cientifica():
    o = fondo("#f0fdf4")
    o += persoa(80, 98, 90, "muller", ("#ffffff", "#475569"), brazos=False)
    for s in (-1, 1):
        o += tubo([(80 + s * 12, 46), (80 + s * 34, 68), (80 + s * 46, 50)], "#ffffff", "#475569", 7)
        x = 80 + s * 48
        for d in (-7, 0, 7):
            o += tubo([(x + d, 40), (x + d * 1.3, 24)], "#facc15", "#a16207", 5)
        o += tubo([(x - s * 8, 42), (x - s * 19, 34)], "#facc15", "#a16207", 5)
        o.append(E(x, 42, 12, 11, "#facc15", "#a16207", 2.5))
    return o


NOVAS = {
    "pal_sentido_ceo_noite": (ceo_noite, "El cielo de noche, lleno de estrellas.", ["cielo", "noche", "estrellas"]),
    "pal_sentido_ceo_gris": (ceo_gris, "El cielo gris, lleno de nubes.", ["cielo", "gris", "nubes"]),
    "pal_wet": (mollado, "Un niño mojado bajo la lluvia.", ["niño mojado", "lluvia"]),
    "pal_sky": (ceo_grande, "El cielo azul, muy grande, con nubes, sol y un pájaro.", ["cielo", "nubes", "sol", "pájaro"]),
    "pal_cur_eraser": (goma, "Una goma de borrar rosa y azul junto a una raya de lápiz.", ["goma"]),
    "pal_cur_actor": (actor, "Un actor con sombrero en el escenario.", ["actor", "escenario"]),
    "pal_cur_actress": (actriz, "Una actriz con vestido que canta en el escenario.", ["actriz", "escenario"]),
    "pal_cur_queen": (raina, "Una reina con corona de oro y vestido largo amarillo.", ["reina", "corona", "vestido"]),
    "pal_cur_player": (xogador, "Un niño jugador que da una patada al balón.", ["jugador", "balón"]),
    "pal_photo": (foto, "Una foto en papel con un zorrito.", ["foto", "zorro"]),
    "pal_estuary": (ria, "La ría con sus barcas, entre el mar y el río.", ["ría", "barcas"]),
    "pal_line": (linha, "Un cuadrado con un lado marcado por una línea roja.", ["línea", "cuadrado"]),
    "pal_top": (arriba_do_todo, "Un corcho arriba del todo del agua y una piedra en el fondo.", ["corcho", "arriba"]),
    "pal_wooden": (de_madeira, "Un barco viejo de tablas de madera.", ["barco", "madera"]),
    "pal_most": (o_que_mais, "Tres cestas: la del medio tiene muchas más manzanas.", ["cestas", "manzanas"]),
    "pal_cur_enough": (abonda, "Una cesta llena de manzanas.", ["cesta llena"]),
    "pal_xesto_ripest": (uvas_maduras, "Un racimo de uvas oscuras y maduras.", ["uvas"]),
    "pal_far": (lonxe, "Una estrella muy pequeña, lejos, al final del camino.", ["estrella", "lejos"]),
    "pal_last": (ultima_folla, "La última hoja en la rama del árbol.", ["hoja", "árbol"]),
    "pal_feathers": (plumas, "Un pájaro con una cola de plumas largas.", ["pájaro", "cola", "plumas"]),
    "pal_cur_than": (cabaza_pesa, "Una balanza: la calabaza pesa más que la hoja.", ["calabaza", "hoja", "balanza"]),
    "pal_cur_then": (dragon_na_paxina, "La página de un libro con un dragón.", ["libro", "dragón"]),
    "pal_water_balloon": (cubo_con_globos, "Globos de agua dentro de un cubo.", ["globos de agua", "cubo"]),
    "pal_xesto_lovely": (flor_preciosa, "Una flor abierta, muy bonita, que brilla.", ["flor"]),
    "pal_cur_young": (flor_nova, "Una flor joven, todavía en capullo.", ["flor", "capullo"]),
    "pal_drawing_folder": (carpeta_cunha_flor, "Una carpeta con el dibujo de una flor.", ["carpeta", "flor"]),
    "pal_overpass": (paso_sobre_o_rio, "Un coche pasa por el puente y el río corre por debajo.", ["coche", "puente", "río"]),
    "pal_scientist": (cientifica, "Una científica que enseña sus guantes amarillos.", ["científica", "guantes"]),
}
DEBUXOS.update(NOVAS)


def todas() -> dict:
    """Las de aquí y las de tools/gen_laminas_corrixidas.py, que usa estas piezas."""
    from gen_laminas_corrixidas import DEBUXOS as CORRIXIDAS  # noqa: E402
    from gen_laminas_da_escena import DEBUXOS as DA_ESCENA  # noqa: E402
    return {**DEBUXOS, **CORRIXIDAS, **DA_ESCENA}


def textos() -> dict[str, str]:
    return {clave: json.dumps({"vb": 160, "vh": 100, "nota": f"{que} Sen texto.", "ensina": ensina,
                               "formas": sin_t(dibujo())}, ensure_ascii=False, indent=1) + "\n"
            for clave, (dibujo, que, ensina) in todas().items()}


def main() -> int:
    check = "--check" in sys.argv
    mal = []
    for clave, texto in textos().items():
        ruta = LAMINAS / f"{clave}.json"
        if not check:
            ruta.write_text(texto, encoding="utf-8")
        elif not ruta.is_file() or ruta.read_text(encoding="utf-8") != texto:
            mal.append(ruta.name)
    if mal:
        print("FALLO: láminas sin regenerar:", ", ".join(mal), "→ python3 tools/gen_laminas_claras.py")
        return 1
    print(f"OK: {len(todas())} láminas claras")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
