#!/usr/bin/env python3
"""O-20261220-4: las láminas de las 786 palabras TPR que estaban sin imagen.

Cada lámina dibuja el gesto de la acción TPR de su palabra (la persona que lo
hace) y el objeto que la nombra, con las mismas piezas, paleta y trazo que el
resto del set (tools/gen_laminas_palabras.py). Sin texto ni emoji.

La tabla GESTOS da, palabra por palabra, la postura, los objetos y la cara,
leídos de su acción TPR (assets/content/tpr/). La usa
tools/gen_laminas_palabras.py, que escribe las láminas y el mapa.
"""
from __future__ import annotations

import math
import re
import zlib

PEL, PELB = "#f5c9a0", "#b9794a"
TINTA = "#334155"
HERBA, HERBAB = "#86c96a", "#3f8f3a"
CAMISAS = [("#ef4444", "#991b1b"), ("#22c55e", "#15803d"), ("#3b82f6", "#1e3a8a"),
           ("#f59e0b", "#b45309"), ("#a855f7", "#6b21a8"), ("#ec4899", "#9d174d"),
           ("#14b8a6", "#0f766e")]
PELOS = ["#5a3a1a", "#1f2937", "#b45309", "#7c2d12", "#a16207"]


# ── Piezas básicas (el mismo formato que gen_laminas_palabras.py) ──────────
def E(cx, cy, rx, ry, f=None, s=None, sw=0):
    d = {"t": "elipse", "cx": cx, "cy": cy, "rx": rx, "ry": ry}
    if f: d["f"] = f
    if s: d["s"], d["sw"] = s, sw or 3
    return d


def R(x, y, w, h, r=0, f=None, s=None, sw=0):
    d = {"t": "rrect", "x": x, "y": y, "w": w, "h": h, "r": r}
    if f: d["f"] = f
    if s: d["s"], d["sw"] = s, sw or 3
    return d


def P(pts, f=None, s=None, sw=0):
    d = {"t": "poli", "p": [list(p) for p in pts]}
    if f: d["f"] = f
    if s: d["s"], d["sw"] = s, sw or 3
    return d


def _abs(d: str) -> str:
    """Pasa los tramos relativos (q, l) a coordenadas absolutas: el set y su
    gate (tools/check_laminas.py) leen las rutas en absoluto."""
    if not re.search(r"[ql]", d):
        return d
    toks = re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", d)
    out, i, cx, cy, cmd = [], 0, 0.0, 0.0, None
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd in "Zz":
                out.append("Z")
            continue
        n = {"M": 2, "L": 2, "Q": 4, "C": 6, "A": 7, "q": 4, "l": 2}[cmd]
        v = [float(x) for x in toks[i:i + n]]
        i += n
        if cmd == "q":
            out.append(f"Q{cx + v[0]:g} {cy + v[1]:g} {cx + v[2]:g} {cy + v[3]:g}")
            cx, cy = cx + v[2], cy + v[3]
        elif cmd == "l":
            out.append(f"L{cx + v[0]:g} {cy + v[1]:g}")
            cx, cy = cx + v[0], cy + v[1]
        else:
            out.append(cmd + " ".join(f"{x:g}" for x in v))
            cx, cy = v[-2], v[-1]
    return " ".join(out)


def L(d, s, sw, f=None):
    o = {"t": "ruta", "d": _abs(d), "s": s, "sw": sw}
    if f: o["f"] = f
    return o


def F(d, f, s=None, sw=0):
    o = {"t": "ruta", "d": _abs(d), "f": f}
    if s: o["s"], o["sw"] = s, sw or 3
    return o


def tubo(pts, cor, borde, sw):
    d = "M" + " L".join(f"{x:g} {y:g}" for x, y in pts)
    return [L(d, borde, sw + 3), L(d, cor, sw)]


def frecha(a, b, cor=TINTA, sw=3):
    (x1, y1), (x2, y2) = a, b
    t = math.atan2(y2 - y1, x2 - x1)
    p = lambda ang, n: (round(x2 + n * math.cos(t + ang), 1), round(y2 + n * math.sin(t + ang), 1))
    return [L(f"M{x1} {y1} L{x2} {y2}", cor, sw), P([p(0, 6), p(2.4, 6), p(-2.4, 6)], cor)]


# ── La persona ─────────────────────────────────────────────────────────────
def persoa(x, y, brazos, pernas, camisa, pelo, cara="abertos", r=9, mira=1, alt=1.0):
    """Una persona con la cabeza en (x, y). `brazos`: [delante, detrás], líneas
    relativas al hombro; `pernas`, relativas a la cadera."""
    o = []
    ombro = (x, y + 13 * alt)
    cadeira = (x, y + 32 * alt)
    for p in pernas:
        pts = [(cadeira[0] + a, cadeira[1] + b) for a, b in p]
        o += tubo([cadeira, *pts], "#2563eb", "#1e3a8a", 6)
        px, py = pts[-1]
        o.append(E(px + 2 * mira, py, 5, 3, "#1f2937"))
    if len(brazos) > 1 and brazos[1]:
        o += tubo([ombro, *[(ombro[0] + a, ombro[1] + b) for a, b in brazos[1]]], PEL, PELB, 4)
    o += tubo([ombro, cadeira], *camisa, 13)
    if brazos and brazos[0]:
        o += tubo([ombro, *[(ombro[0] + a, ombro[1] + b) for a, b in brazos[0]]], PEL, PELB, 4)
    o.append(E(x, y, r, r, PEL, PELB, 2.5))
    o.append(F(f"M{x - r} {y - 1} C{x - r} {y - r - 6} {x + r} {y - r - 6} {x + r} {y - 1} "
               f"C{x + r * .3} {y - r * .75} {x - r * .3} {y - r * .75} {x - r} {y - 1} Z", pelo))
    ox = x + 3 * mira
    if cara == "pechados":
        o.append(L(f"M{ox - 5} {y + 1} Q{ox - 3} {y + 3} {ox - 1} {y + 1}", "#1f2937", 1.5))
        o.append(L(f"M{ox + 1} {y + 1} Q{ox + 3} {y + 3} {ox + 5} {y + 1}", "#1f2937", 1.5))
        o.append(L(f"M{ox - 2} {y + 5} Q{ox} {y + 7} {ox + 2} {y + 5}", "#9a3412", 1.5))
    else:
        o.append(E(ox - 3, y + 1, 1.3, 1.6, "#1f2937"))
        o.append(E(ox + 3, y + 1, 1.3, 1.6, "#1f2937"))
        if cara == "sorpresa":
            o.append(E(ox, y + 5.5, 2, 2.4, "#9a3412"))
        elif cara == "aceda":
            o.append(L(f"M{ox - 3} {y + 6} L{ox - 1} {y + 5} L{ox + 1} {y + 6} L{ox + 3} {y + 5}", "#9a3412", 1.5))
        elif cara == "seria":
            o.append(L(f"M{ox - 2.5} {y + 5.5} L{ox + 2.5} {y + 5.5}", "#9a3412", 1.5))
        else:
            o.append(L(f"M{ox - 3} {y + 5} Q{ox} {y + 7.5} {ox + 3} {y + 5}", "#9a3412", 1.5))
    return o


DE_PE = [[(-4, 22)], [(5, 22)]]
CAMIÑA = [[(6, 12), (8, 22)], [(-6, 12), (-8, 22)]]
CORRE = [[(10, 8), (14, 20)], [(-8, 12), (-16, 16)]]
DOBRADAS = [[(8, 10), (4, 20)], [(-8, 10), (-4, 20)]]
SENTADO = [[(16, 0), (18, 10)], [(14, 2), (24, 6)]]
PUNTILLAS = [[(-3, 24)], [(4, 24)]]

# postura -> (brazos [delante, detrás], pernas, desprazamento vertical da cabeza)
POSTURAS = {
    "arriba": ([[(10, -10), (14, -24)], [(-10, -10), (-14, -24)]], DE_PE, 0),
    "pulgar": ([[(12, -2), (20, -10)], [(-6, 18)]], DE_PE, 0),
    "dous_pulgares": ([[(12, -2), (20, -10)], [(-12, -2), (-20, -10)]], DE_PE, 0),
    "peito": ([[(8, 10), (2, 6)], [(-6, 18)]], DE_PE, 0),
    "mans_peito": ([[(8, 10), (2, 6)], [(-8, 10), (-2, 6)]], DE_PE, 0),
    "sinala": ([[(14, -2), (28, -6)], [(-6, 18)]], DE_PE, 0),
    "sinala_atras": ([[(-14, -2), (-28, -6)], [(6, 18)]], DE_PE, 0),
    "sinala_arriba": ([[(8, -12), (12, -26)], [(-6, 18)]], DE_PE, 0),
    "sinala_abaixo": ([[(12, 10), (22, 22)], [(-6, 18)]], DE_PE, 0),
    "saúda": ([[(12, -8), (16, -22)], [(-6, 18)]], DE_PE, 0),
    "abre": ([[(16, -2), (30, -6)], [(-16, -2), (-30, -6)]], DE_PE, 0),
    "ofrece": ([[(12, 8), (24, 8)], [(10, 10), (22, 10)]], DE_PE, 0),
    "tende": ([[(14, 4), (28, 4)], [(-6, 18)]], DE_PE, 0),
    "abraza": ([[(10, 10), (-2, 12)], [(-10, 10), (2, 12)]], DE_PE, 0),
    "orella": ([[(10, -4), (8, -12)], [(-6, 18)]], DE_PE, 0),
    "visera": ([[(12, -6), (6, -14)], [(-6, 18)]], DE_PE, 0),
    "cabeza": ([[(10, -4), (6, -14)], [(-6, 18)]], DE_PE, 0),
    "boca": ([[(10, 2), (5, -6)], [(-6, 18)]], DE_PE, 0),
    "cintura": ([[(12, 8), (6, 18)], [(-12, 8), (-6, 18)]], DE_PE, 0),
    "forte": ([[(14, 0), (16, -14)], [(-14, 0), (-16, -14)]], DE_PE, 0),
    "punos": ([[(10, 10), (8, 20)], [(-10, 10), (-8, 20)]], DE_PE, 0),
    "palmas": ([[(10, 6), (16, -2)], [(8, 8), (15, 0)]], DE_PE, 0),
    "encolle": ([[(10, 4), (18, -4)], [(-10, 4), (-18, -4)]], DE_PE, 0),
    "dedos": ([[(10, -6), (16, -18)], [(-10, -6), (-16, -18)]], DE_PE, 0),
    "devagar": ([[(14, 8), (26, 12)], [(-12, 10), (-22, 14)]], DE_PE, 0),
    "quieto": ([[(4, 18)], [(-4, 18)]], DE_PE, 0),
    "baila": ([[(12, -8), (16, -22)], [(-14, 2), (-26, 6)]], DOBRADAS, 0),
    "corre": ([[(12, 4), (20, -4)], [(-10, 8), (-18, 14)]], CORRE, 0),
    "salta": ([[(10, -10), (14, -24)], [(-10, -10), (-14, -24)]], DOBRADAS, -10),
    "agacha": ([[(12, 10), (22, 18)], [(-8, 12)]], [[(10, 6), (4, 12)], [(-10, 6), (-6, 12)]], 10),
    "sentado": ([[(12, 8), (20, 12)], [(-8, 14)]], SENTADO, 10),
    "estira": ([[(6, -14), (8, -28)], [(-6, -14), (-8, -28)]], PUNTILLAS, -2),
    "camiña": ([[(10, 10), (14, 18)], [(-10, 10), (-14, 18)]], CAMIÑA, 0),
    "man_arriba": ([[(6, -12), (8, -26)], [(-6, 18)]], DE_PE, 0),
    "escribe": ([[(14, -4), (24, -10)], [(-6, 18)]], DE_PE, 0),
    "igual": ([[(14, 2), (26, 0)], [(-14, 2), (-26, 0)]], DE_PE, 0),
    "balanza": ([[(14, 6), (26, 10)], [(-14, -2), (-26, -6)]], DE_PE, 0),
    "rema": ([[(14, 6), (24, 0)], [(10, 8), (20, 4)]], SENTADO, 10),
    "colle": ([[(12, -6), (22, -14)], [(-6, 18)]], DE_PE, 0),
}


def postura(nome, x=58, y=30, camisa=CAMISAS[0], pelo=PELOS[0], cara="abertos"):
    br, pe, dy = POSTURAS[nome]
    alt = 0.82 if nome in ("agacha", "sentado", "rema") else 1.0
    o = persoa(x, y + dy, br, pe, camisa, pelo, cara, alt=alt)
    ombro = (x, y + dy + 13 * alt)
    man = br[0][-1] if br and br[0] else (0, 0)
    mx, my = ombro[0] + man[0], ombro[1] + man[1]
    if nome in ("pulgar", "dous_pulgares"):
        o += [E(mx, my - 2, 3.5, 3.5, PEL, PELB, 2), L(f"M{mx} {my - 5} L{mx} {my - 11}", PELB, 4),
              L(f"M{mx} {my - 5} L{mx} {my - 11}", PEL, 2.5)]
        if nome == "dous_pulgares":
            nx = ombro[0] - man[0]
            o += [E(nx, my - 2, 3.5, 3.5, PEL, PELB, 2), L(f"M{nx} {my - 5} L{nx} {my - 11}", PELB, 4),
                  L(f"M{nx} {my - 5} L{nx} {my - 11}", PEL, 2.5)]
    if nome == "punos":
        o += [E(mx, my, 3.5, 3.5, PEL, PELB, 2), E(ombro[0] - man[0], my, 3.5, 3.5, PEL, PELB, 2)]
    if nome == "corre":
        o += [L(f"M{x - 30} {y + 20} L{x - 18} {y + 20}", "#94a3b8", 2.5),
              L(f"M{x - 34} {y + 30} L{x - 20} {y + 30}", "#94a3b8", 2.5)]
    if nome == "devagar":
        o.append(L(f"M{x + 22} {y + 6} q6 -4 12 0 q6 4 12 0", "#94a3b8", 2))
    if nome == "palmas":
        o += [L(f"M{mx + 6} {my - 6} L{mx + 11} {my - 10}", "#f59e0b", 2.5),
              L(f"M{mx + 7} {my + 1} L{mx + 13} {my + 1}", "#f59e0b", 2.5)]
    if nome == "dedos":
        for sx in (1, -1):
            hx = ombro[0] + sx * 16
            for k in range(3):
                o.append(L(f"M{hx + sx * (k * 3 - 3)} {ombro[1] - 20} L{hx + sx * (k * 4 - 5)} {ombro[1] - 27}",
                           "#f59e0b", 1.8))
    return o


def chan():
    return [L("M4 92 L156 92", "#94a3b8", 3)]


# ── Dous e grupo ───────────────────────────────────────────────────────────
def parella(tipo, k):
    a, b = CAMISAS[k % 7], CAMISAS[(k + 3) % 7]
    pa, pb = PELOS[k % 5], PELOS[(k + 2) % 5]
    o = chan()
    if tipo == "man":        # dar la mano
        o += persoa(46, 34, [[(12, 8), (20, 6)], [(-6, 18)]], DE_PE, a, pa)
        o += persoa(114, 34, [[(-12, 8), (-20, 6)], [(6, 18)]], DE_PE, b, pb, mira=-1)
        o.append(E(80, 53, 5, 4, PEL, PELB, 2))
    elif tipo == "abrazo":
        o += persoa(66, 34, [[(12, 8), (26, 10)], [(-6, 18)]], DE_PE, a, pa)
        o += persoa(94, 34, [[(-12, 8), (-26, 10)], [(6, 18)]], DE_PE, b, pb, mira=-1)
        o.append(F("M80 20 C76 14 70 18 74 23 L80 28 L86 23 C90 18 84 14 80 20 Z", "#ef4444", "#991b1b", 1.5))
    elif tipo == "choca":    # chocar las manos en alto
        o += persoa(50, 34, [[(12, -6), (22, -18)], [(-6, 18)]], DE_PE, a, pa)
        o += persoa(110, 34, [[(-12, -6), (-22, -18)], [(6, 18)]], DE_PE, b, pb, mira=-1)
        o += [E(80, 28, 5, 5, PEL, PELB, 2), L("M80 16 L80 10", "#f59e0b", 2.5), L("M70 20 L66 15", "#f59e0b", 2.5),
              L("M90 20 L94 15", "#f59e0b", 2.5)]
    elif tipo == "fala":     # hablar con otro
        o += persoa(42, 34, [[(12, 6), (20, 0)], [(-6, 18)]], DE_PE, a, pa)
        o += persoa(118, 34, [[(-6, 18)], [(6, 18)]], DE_PE, b, pb, mira=-1)
        o += [L("M62 32 q6 -4 12 0", TINTA, 2), L("M60 38 q9 -6 18 0", TINTA, 2), L("M58 44 q12 -8 24 0", TINTA, 2)]
    elif tipo == "dá":       # dar algo
        o += persoa(46, 34, [[(12, 8), (24, 6)], [(-6, 18)]], DE_PE, a, pa)
        o += persoa(114, 34, [[(-12, 8), (-24, 8)], [(6, 18)]], DE_PE, b, pb, mira=-1)
    elif tipo == "ombro":    # la mano en el hombro del otro
        o += persoa(56, 34, [[(12, -2), (34, -2)], [(-6, 18)]], DE_PE, a, pa)
        o += persoa(96, 36, [[(-6, 18)], [(6, 18)]], DE_PE, b, pb, mira=-1, cara="abertos")
    elif tipo == "troca":    # cambiar de sitio
        o += persoa(46, 34, [[(10, 10), (14, 18)], [(-10, 10)]], CAMIÑA, a, pa)
        o += persoa(114, 34, [[(-10, 10), (-14, 18)], [(10, 10)]], CAMIÑA, b, pb, mira=-1)
        o += frecha((66, 18), (94, 18)) + frecha((94, 26), (66, 26))
    elif tipo == "copia":    # copiar el gesto como en un espejo
        o += persoa(48, 34, [[(12, -8), (16, -22)], [(-6, 18)]], DE_PE, a, pa)
        o += persoa(112, 34, [[(-12, -8), (-16, -22)], [(6, 18)]], DE_PE, b, pb, mira=-1)
        o.append(L("M80 10 L80 90", "#cbd5e1", 2))
    return o


def grupo(tipo, k):
    o = chan()
    xs = (34, 80, 126)
    for i, x in enumerate(xs):
        c, p = CAMISAS[(k + 2 * i) % 7], PELOS[(k + i) % 5]
        if tipo == "arriba":
            br = [[(10, -10), (14, -24)], [(-10, -10), (-14, -24)]]
        elif tipo == "man_arriba":
            br = [[(6, -12), (8, -26)], [(-6, 18)]]
        elif tipo == "roda":     # en corro, de la mano
            br = [[(12, 10), (22, 14)], [(-12, 10), (-22, 14)]]
        elif tipo == "fila":
            br = [[(4, 18)], [(-4, 18)]]
        elif tipo == "centro":   # las manos juntas en el centro
            br = [[(46 - x, 12)], [(-6, 18)]] if i != 1 else [[(0, 14)], [(-4, 18)]]
        elif tipo == "saúda":
            br = [[(12, -8), (16, -22)], [(-6, 18)]]
        elif tipo == "canta":
            br = [[(14, -2), (24, -6)], [(-14, -2), (-24, -6)]]
        else:
            br = [[(4, 18)], [(-4, 18)]]
        o += persoa(x, 36, br, DE_PE, c, p, r=8)
    if tipo == "canta":
        o += notas(80, 12)
    if tipo == "centro":
        o.append(E(80, 52, 6, 4, PEL, PELB, 2))
    return o


def adulto_bebe(tipo, k):
    """La persona adulta con el bebé (0 a 2 años)."""
    c = CAMISAS[(k + 4) % 7]
    o = chan()
    o += persoa(66, 26, [[(12, 12), (6, 22)], [(-10, 12), (2, 22)]], [[(-4, 26)], [(6, 26)]], c, PELOS[k % 5], r=10, alt=1.15)
    bx, by = 76, 54
    if tipo == "alto":       # el bebé en alto
        bx, by = 92, 18
        o = chan() + persoa(66, 30, [[(14, -6), (24, -12)], [(10, -6), (22, -12)]], [[(-4, 26)], [(6, 26)]], c,
                             PELOS[k % 5], r=10, alt=1.15)
    o += [E(bx, by + 8, 9, 7, "#fde68a", "#ca8a04", 2), E(bx, by - 2, 7, 7, PEL, PELB, 2),
          E(bx - 2.5, by - 2, 1, 1.2, "#1f2937"), E(bx + 2.5, by - 2, 1, 1.2, "#1f2937"),
          L(f"M{bx - 2} {by + 1.5} Q{bx} {by + 3.5} {bx + 2} {by + 1.5}", "#9a3412", 1.2)]
    return o


# ── Os obxectos ────────────────────────────────────────────────────────────
def notas(x, y):
    return [E(x, y + 8, 3.5, 2.6, TINTA), L(f"M{x + 3} {y + 8} L{x + 3} {y - 4}", TINTA, 2),
            E(x + 12, y + 4, 3.5, 2.6, TINTA), L(f"M{x + 15} {y + 4} L{x + 15} {y - 8}", TINTA, 2),
            L(f"M{x + 3} {y - 4} L{x + 15} {y - 8}", TINTA, 3)]


def corazon(x, y, s=1.0, f="#ef4444"):
    return [F(f"M{x} {y} C{x - 5 * s} {y - 8 * s} {x - 14 * s} {y - 2 * s} {x} {y + 10 * s} "
              f"C{x + 14 * s} {y - 2 * s} {x + 5 * s} {y - 8 * s} {x} {y} Z", f, "#991b1b", 2)]


def estrela(x, y, r=7, f="#fde047"):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((round(x + rr * math.cos(a), 1), round(y + rr * math.sin(a), 1)))
    return [P(pts, f, "#ca8a04", 1.5)]


def man_dedos(x, y, n):
    """Una mano abierta que enseña n dedos (0 a 5)."""
    o = [R(x - 7, y, 14, 12, 5, PEL, PELB, 2)]
    for i in range(5):
        dx = x - 6 + i * 3
        if i < n:
            o.append(L(f"M{dx} {y + 2} L{dx} {y - 8}", PELB, 4))
            o.append(L(f"M{dx} {y + 2} L{dx} {y - 8}", PEL, 2.5))
    return o


def obx(nome, x=120, y=58):
    """Cada obxecto, centrado en (x, y), dentro de unha caixa de uns 36×36."""
    o = []
    if nome == "reloxo":
        o += [E(x, y, 14, 14, "#ffffff", TINTA, 3), L(f"M{x} {y} L{x} {y - 9}", TINTA, 2.5),
              L(f"M{x} {y} L{x + 7} {y + 3}", TINTA, 2.5), E(x, y, 1.6, 1.6, TINTA)]
    elif nome == "calendario":
        o += [R(x - 15, y - 14, 30, 28, 3, "#ffffff", TINTA, 2.5), R(x - 15, y - 14, 30, 8, 3, "#ef4444")]
        for i in range(3):
            for j in range(4):
                o.append(R(x - 12 + j * 7, y - 3 + i * 6, 4, 3, 0.5, "#cbd5e1"))
        o.append(R(x + 2, y + 3, 5, 4, 1, "#22c55e"))
    elif nome == "mapa":
        o += [P([(x - 17, y - 10), (x - 6, y - 14), (x + 6, y - 10), (x + 17, y - 14), (x + 17, y + 12),
                 (x + 6, y + 16), (x - 6, y + 12), (x - 17, y + 16)], "#fef3c7", "#a16207", 2.5),
              L(f"M{x - 12} {y + 6} q8 -12 14 -2 q6 8 12 -6", "#3b82f6", 2), E(x + 12, y - 4, 2.8, 2.8, "#ef4444")]
    elif nome == "libro":
        o += [P([(x, y - 8), (x - 18, y - 12), (x - 18, y + 10), (x, y + 14)], "#ffffff", "#2563eb", 2.5),
              P([(x, y - 8), (x + 18, y - 12), (x + 18, y + 10), (x, y + 14)], "#ffffff", "#2563eb", 2.5),
              L(f"M{x - 14} {y - 4} L{x - 4} {y - 2}", "#94a3b8", 1.5), L(f"M{x + 4} {y - 2} L{x + 14} {y - 4}", "#94a3b8", 1.5)]
    elif nome == "bloques":
        for i, (c, b) in enumerate((("#ef4444", "#991b1b"), ("#3b82f6", "#1e3a8a"), ("#f59e0b", "#b45309"),
                                    ("#22c55e", "#15803d"))):
            o.append(R(x - 8 + (i % 2) * 2, y + 22 - i * 11, 16, 11, 1.5, c, b, 2))
    elif nome == "bloque":
        o.append(R(x - 9, y - 9, 18, 18, 2, "#f59e0b", "#b45309", 2.5))
    elif nome == "caixa":
        o += [R(x - 14, y - 8, 28, 22, 2, "#d6a46b", "#7c4a1e", 2.5), L(f"M{x - 14} {y - 1} L{x + 14} {y - 1}", "#7c4a1e", 2)]
    elif nome == "agasallo":
        o += [R(x - 13, y - 6, 26, 20, 2, "#ec4899", "#9d174d", 2.5), R(x - 2, y - 6, 4, 20, 0, "#fde047"),
              F(f"M{x} {y - 6} C{x - 10} {y - 16} {x - 12} {y - 4} {x} {y - 6} C{x + 12} {y - 4} {x + 10} {y - 16} {x} {y - 6} Z",
                "#fde047", "#ca8a04", 1.5)]
    elif nome == "pelota":
        o += [E(x, y, 12, 12, "#ef4444", "#991b1b", 2.5), L(f"M{x - 12} {y} Q{x} {y - 6} {x + 12} {y}", "#ffffff", 2.5)]
    elif nome == "flor":
        o.append(L(f"M{x} {y} L{x} {y + 20}", HERBAB, 3))
        for a in range(0, 360, 60):
            o.append(E(x + 7 * math.cos(math.radians(a)), y + 7 * math.sin(math.radians(a)), 5, 5, "#f472b6", "#be185d", 1.5))
        o.append(E(x, y, 4, 4, "#fde047", "#ca8a04", 1.5))
    elif nome == "froita":
        o += [E(x, y + 2, 11, 11, "#ef4444", "#991b1b", 2.5), L(f"M{x} {y - 8} L{x + 2} {y - 14}", "#7c4a1e", 2.5),
              E(x + 6, y - 12, 4, 2, HERBA, HERBAB, 1.5)]
    elif nome == "uvas":
        for i, (dx, dy) in enumerate(((-6, -6), (0, -6), (6, -6), (-3, 0), (3, 0), (0, 6))):
            o.append(E(x + dx, y + dy, 4, 4, "#8b5cf6", "#5b21b6", 1.5))
        o.append(L(f"M{x} {y - 10} L{x + 2} {y - 16}", "#7c4a1e", 2.5))
    elif nome == "castaña":
        o += [F(f"M{x - 10} {y + 6} C{x - 12} {y - 8} {x + 12} {y - 8} {x + 10} {y + 6} Q{x} {y + 12} {x - 10} {y + 6} Z",
                "#92400e", "#451a03", 2.5), F(f"M{x - 9} {y + 5} Q{x} {y + 11} {x + 9} {y + 5} Q{x} {y + 8} {x - 9} {y + 5} Z", "#fde68a")]
    elif nome == "cunca":
        o += [F(f"M{x - 16} {y - 2} L{x + 16} {y - 2} Q{x + 14} {y + 14} {x} {y + 14} Q{x - 14} {y + 14} {x - 16} {y - 2} Z",
                "#fef3c7", "#a16207", 2.5)]
    elif nome == "cunca_froita":
        o += obx("froita", x - 6, y - 8) + [E(x + 6, y - 8, 6, 6, "#f59e0b", "#b45309", 2)] + obx("cunca", x, y)
    elif nome == "prato":
        o += [E(x, y + 4, 18, 6, "#ffffff", TINTA, 2.5), E(x - 4, y + 2, 3, 2.5, "#22c55e"), E(x + 3, y + 3, 3, 2.5, "#22c55e"),
              E(x, y, 3, 2.5, "#22c55e")]
    elif nome == "cunca_quente":
        o += [R(x - 10, y - 6, 20, 18, 3, "#ffffff", TINTA, 2.5), L(f"M{x + 10} {y - 2} q8 0 8 6 q0 6 -8 6", TINTA, 2.5),
              L(f"M{x - 4} {y - 10} q-3 -4 0 -8", "#94a3b8", 2), L(f"M{x + 3} {y - 10} q-3 -4 0 -8", "#94a3b8", 2)]
    elif nome == "botella":
        o += [R(x - 6, y - 8, 12, 24, 4, "#bae6fd", "#0369a1", 2.5), R(x - 3, y - 14, 6, 6, 1, "#0369a1")]
    elif nome == "tambor":
        o += [R(x - 14, y - 6, 28, 18, 2, "#ef4444", "#991b1b", 2.5), E(x, y - 6, 14, 4, "#fef3c7", "#a16207", 2),
              L(f"M{x - 18} {y - 22} L{x - 6} {y - 10}", "#7c4a1e", 2.5)]
    elif nome == "notas":
        o += notas(x - 8, y)
    elif nome == "burbulla":
        o += [E(x, y, 10, 10, "#e0f2fe", "#38bdf8", 2), E(x - 3, y - 3, 2.5, 1.5, "#ffffff"),
              E(x + 14, y - 14, 5, 5, "#e0f2fe", "#38bdf8", 1.5)]
    elif nome == "lupa":
        o += [E(x - 3, y - 3, 10, 10, "#e0f2fe", TINTA, 3), L(f"M{x + 4} {y + 4} L{x + 14} {y + 14}", "#7c4a1e", 4)]
    elif nome == "variña":
        o += [L(f"M{x - 12} {y + 14} L{x + 4} {y - 4}", TINTA, 3)] + estrela(x + 6, y - 6, 7)
        o += estrela(x - 10, y - 12, 3.5) + estrela(x + 16, y + 6, 3.5)
    elif nome == "corazon":
        o += corazon(x, y - 4, 1.4)
    elif nome == "sol":
        o += [E(x, y, 10, 10, "#fde047", "#ca8a04", 2.5)]
        for a in range(0, 360, 45):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            o.append(L(f"M{x + 13 * c:.1f} {y + 13 * s:.1f} L{x + 18 * c:.1f} {y + 18 * s:.1f}", "#ca8a04", 2.5))
    elif nome == "lua":
        o.append(F(f"M{x + 4} {y - 12} C{x - 14} {y - 12} {x - 14} {y + 12} {x + 4} {y + 12} "
                   f"C{x - 6} {y + 8} {x - 6} {y - 8} {x + 4} {y - 12} Z", "#fde68a", "#ca8a04", 2))
    elif nome == "estrelas":
        o += estrela(x, y, 8) + estrela(x - 14, y + 10, 5) + estrela(x + 12, y + 12, 4)
    elif nome == "nube":
        o += [E(x - 8, y, 9, 7, "#ffffff", "#94a3b8", 2), E(x + 4, y - 4, 11, 9, "#ffffff", "#94a3b8", 2),
              E(x + 12, y + 2, 8, 6, "#ffffff", "#94a3b8", 2)]
    elif nome == "chuvia":
        o += obx("nube", x, y - 8) + [L(f"M{x - 8 + i * 8} {y + 4} L{x - 10 + i * 8} {y + 12}", "#3b82f6", 2.5) for i in range(3)]
    elif nome == "folla":
        o += [F(f"M{x - 12} {y + 10} C{x - 12} {y - 8} {x + 6} {y - 14} {x + 12} {y - 12} C{x + 12} {y + 4} {x - 2} {y + 12} {x - 12} {y + 10} Z",
                "#f59e0b", "#b45309", 2.5), L(f"M{x - 10} {y + 8} L{x + 8} {y - 8}", "#b45309", 1.5)]
    elif nome == "arbore":
        o += [R(x - 4, y, 8, 22, 1, "#92400e", "#451a03", 2), E(x, y - 6, 16, 14, HERBA, HERBAB, 2.5)]
    elif nome == "casa":
        o += [R(x - 14, y - 2, 28, 22, 1, "#fde68a", "#a16207", 2.5), P([(x - 18, y - 2), (x, y - 18), (x + 18, y - 2)], "#ef4444", "#991b1b", 2.5),
              R(x - 4, y + 8, 8, 12, 1, "#7c4a1e")]
    elif nome == "tenda":
        o += [R(x - 16, y - 4, 32, 24, 1, "#ffffff", TINTA, 2.5), P([(x - 18, y - 4), (x - 14, y - 14), (x + 14, y - 14), (x + 18, y - 4)], "#22c55e", "#15803d", 2),
              R(x - 12, y + 2, 10, 8, 1, "#bae6fd"), R(x + 3, y + 4, 8, 16, 1, "#7c4a1e")]
    elif nome == "barco":
        o += [F(f"M{x - 18} {y + 4} L{x + 18} {y + 4} L{x + 12} {y + 14} L{x - 12} {y + 14} Z", "#ef4444", "#991b1b", 2.5),
              L(f"M{x} {y + 4} L{x} {y - 18}", TINTA, 2.5), P([(x + 1, y - 16), (x + 14, y), (x + 1, y)], "#ffffff", "#94a3b8", 2)]
    elif nome == "autobus":
        o += [R(x - 18, y - 8, 36, 20, 4, "#f59e0b", "#b45309", 2.5), R(x - 14, y - 4, 8, 6, 1, "#bae6fd"),
              R(x - 3, y - 4, 8, 6, 1, "#bae6fd"), R(x + 8, y - 4, 7, 6, 1, "#bae6fd"),
              E(x - 10, y + 13, 4, 4, "#1f2937"), E(x + 10, y + 13, 4, 4, "#1f2937")]
    elif nome == "peixe":
        o += [E(x, y, 13, 8, "#38bdf8", "#0369a1", 2.5), P([(x + 11, y), (x + 20, y - 7), (x + 20, y + 7)], "#38bdf8", "#0369a1", 2),
              E(x - 6, y - 2, 1.6, 1.6, "#1f2937")]
    elif nome == "paxaro":
        o += [E(x, y, 10, 8, "#60a5fa", "#1d4ed8", 2.5), E(x - 9, y - 6, 6, 6, "#60a5fa", "#1d4ed8", 2),
              P([(x - 15, y - 6), (x - 20, y - 4), (x - 15, y - 3)], "#f59e0b"), F(f"M{x - 2} {y - 2} q8 -10 14 -2 Z", "#93c5fd", "#1d4ed8", 1.5),
              E(x - 10, y - 7, 1.3, 1.3, "#1f2937")]
    elif nome == "abella":
        o += [E(x, y, 10, 7, "#fde047", "#1f2937", 2), L(f"M{x - 3} {y - 6} L{x - 3} {y + 6}", "#1f2937", 2.5),
              L(f"M{x + 3} {y - 6} L{x + 3} {y + 6}", "#1f2937", 2.5), E(x - 2, y - 10, 5, 4, "#e0f2fe", "#94a3b8", 1.5),
              E(x + 4, y - 10, 5, 4, "#e0f2fe", "#94a3b8", 1.5)]
    elif nome == "vaca":
        o += [E(x, y, 16, 10, "#ffffff", TINTA, 2.5), E(x - 4, y - 2, 4, 3, TINTA), E(x + 7, y + 3, 3, 2.5, TINTA),
              E(x - 16, y - 4, 7, 6, "#ffffff", TINTA, 2), E(x - 18, y - 1, 3.5, 2.5, "#fbcfe8"),
              L(f"M{x - 8} {y + 9} L{x - 8} {y + 18}", TINTA, 3), L(f"M{x + 8} {y + 9} L{x + 8} {y + 18}", TINTA, 3)]
    elif nome == "can":
        o += [E(x + 2, y + 2, 14, 8, "#d6a46b", "#7c4a1e", 2.5), E(x - 12, y - 6, 7, 6, "#d6a46b", "#7c4a1e", 2),
              E(x - 16, y - 9, 3, 6, "#7c4a1e"), E(x - 14, y - 7, 1.3, 1.3, "#1f2937"),
              L(f"M{x - 6} {y + 9} L{x - 6} {y + 18}", "#7c4a1e", 3), L(f"M{x + 10} {y + 9} L{x + 10} {y + 18}", "#7c4a1e", 3)]
    elif nome == "oso":
        o += [E(x, y + 6, 11, 11, "#b45309", "#78350f", 2.5), E(x, y - 10, 8, 8, "#b45309", "#78350f", 2.5),
              E(x - 7, y - 16, 3.5, 3.5, "#b45309", "#78350f", 2), E(x + 7, y - 16, 3.5, 3.5, "#b45309", "#78350f", 2),
              E(x, y - 8, 3, 2.2, "#fde68a"), E(x - 3, y - 12, 1.2, 1.2, "#1f2937"), E(x + 3, y - 12, 1.2, 1.2, "#1f2937")]
    elif nome == "manta":
        o += [F(f"M{x - 18} {y - 6} Q{x} {y - 12} {x + 18} {y - 6} L{x + 16} {y + 16} Q{x} {y + 10} {x - 16} {y + 16} Z",
                "#a5b4fc", "#4338ca", 2.5), L(f"M{x - 10} {y - 4} L{x - 8} {y + 10}", "#4338ca", 1.5), L(f"M{x + 6} {y - 6} L{x + 8} {y + 10}", "#4338ca", 1.5)]
    elif nome == "toalla":
        o += [R(x - 14, y - 12, 28, 26, 3, "#99f6e4", "#0f766e", 2.5), L(f"M{x - 14} {y + 6} L{x + 14} {y + 6}", "#0f766e", 2)]
    elif nome == "espello":
        o += [E(x, y - 2, 12, 16, "#e0f2fe", "#a16207", 3), L(f"M{x - 4} {y - 10} L{x - 8} {y - 2}", "#ffffff", 2),
              L(f"M{x} {y + 14} L{x} {y + 22}", "#a16207", 3)]
    elif nome == "foto":
        o += [R(x - 15, y - 12, 30, 24, 2, "#ffffff", TINTA, 2.5), E(x, y - 4, 5, 5, PEL, PELB, 1.5),
              F(f"M{x - 9} {y + 10} Q{x} {y - 2} {x + 9} {y + 10} Z", "#3b82f6")]
    elif nome == "tarxeta":
        o += [R(x - 13, y - 10, 26, 20, 3, "#ffffff", "#7c3aed", 2.5)] + corazon(x, y - 3, 0.6, "#a855f7")
    elif nome == "papel":
        o += [R(x - 12, y - 15, 24, 30, 2, "#ffffff", TINTA, 2.5)] + [L(f"M{x - 7} {y - 8 + i * 6} L{x + 7} {y - 8 + i * 6}", "#94a3b8", 2) for i in range(4)]
    elif nome == "lapis":
        o += [P([(x - 14, y + 12), (x + 8, y - 10), (x + 13, y - 5), (x - 9, y + 17)], "#f59e0b", "#b45309", 2),
              P([(x - 14, y + 12), (x - 9, y + 17), (x - 17, y + 20)], "#fde68a", "#b45309", 1.5)]
    elif nome == "escritura":   # o que se escribe no aire
        o += [L(f"M{x - 16} {y} q4 -10 8 0 q4 10 8 0 q4 -10 8 0 q4 10 8 0", "#a855f7", 2.5)] + obx("lapis", x + 10, y + 14)
    elif nome == "moeda":
        o += [E(x, y, 9, 9, "#fde047", "#ca8a04", 2.5), E(x, y, 5, 5, None, "#ca8a04", 1.5)]
    elif nome == "moedas":
        for i, (dx, dy) in enumerate(((-8, 6), (6, 6), (-1, -2), (-8, -10), (7, -10))):
            o += [E(x + dx, y + dy, 7, 7, "#fde047", "#ca8a04", 2)]
    elif nome == "dado":
        o += [R(x - 11, y - 11, 22, 22, 4, "#ffffff", TINTA, 2.5)] + [E(x + a, y + b, 2, 2, TINTA) for a, b in
                                                                       ((-5, -5), (5, -5), (-5, 0), (5, 0), (-5, 5), (5, 5))]
    elif nome == "coroa":
        o += [P([(x - 14, y + 8), (x - 14, y - 6), (x - 7, y + 1), (x, y - 10), (x + 7, y + 1), (x + 14, y - 6), (x + 14, y + 8)],
                "#fde047", "#ca8a04", 2.5), E(x, y + 3, 2.5, 2.5, "#ef4444")]
    elif nome == "mochila":
        o += [R(x - 12, y - 12, 24, 28, 6, "#3b82f6", "#1e3a8a", 2.5), R(x - 8, y + 2, 16, 10, 3, "#60a5fa", "#1e3a8a", 2),
              L(f"M{x - 6} {y - 12} Q{x} {y - 22} {x + 6} {y - 12}", "#1e3a8a", 3)]
    elif nome == "campá":
        o += [F(f"M{x - 12} {y + 8} Q{x - 10} {y - 14} {x} {y - 14} Q{x + 10} {y - 14} {x + 12} {y + 8} Z", "#fde047", "#ca8a04", 2.5),
              E(x, y + 11, 3, 3, "#ca8a04"), L(f"M{x - 18} {y - 6} q-4 4 0 8", "#94a3b8", 2), L(f"M{x + 18} {y - 6} q4 4 0 8", "#94a3b8", 2)]
    elif nome == "telefono":
        o += [R(x - 8, y - 14, 16, 28, 3, "#1f2937", "#0f172a", 2), R(x - 6, y - 10, 12, 18, 1, "#bae6fd")]
    elif nome == "camara":
        o += [R(x - 15, y - 8, 30, 20, 3, "#475569", "#1e293b", 2.5), E(x, y + 2, 6, 6, "#bae6fd", "#1e293b", 2),
              R(x - 10, y - 12, 8, 5, 1, "#1e293b"), L(f"M{x + 18} {y - 12} L{x + 22} {y - 16}", "#f59e0b", 2)]
    elif nome == "bolsa":
        o += [P([(x - 12, y - 6), (x + 12, y - 6), (x + 14, y + 16), (x - 14, y + 16)], "#bbf7d0", "#15803d", 2.5),
              L(f"M{x - 6} {y - 6} Q{x} {y - 16} {x + 6} {y - 6}", "#15803d", 2.5)]
    elif nome == "pa":
        o += [L(f"M{x + 12} {y - 16} L{x - 2} {y + 4}", "#7c4a1e", 3.5), F(f"M{x - 8} {y} L{x + 2} {y + 8} L{x - 6} {y + 18} L{x - 14} {y + 10} Z", "#94a3b8", "#475569", 2)]
    elif nome == "ola":
        o += [R(x - 14, y - 6, 28, 18, 3, "#64748b", "#334155", 2.5), L(f"M{x - 18} {y - 6} L{x + 18} {y - 6}", "#334155", 3),
              L(f"M{x - 4} {y - 10} q-3 -4 0 -8", "#94a3b8", 2), L(f"M{x + 4} {y - 10} q-3 -4 0 -8", "#94a3b8", 2)]
    elif nome == "termometro":
        o += [R(x - 4, y - 18, 8, 28, 4, "#ffffff", TINTA, 2.5), E(x, y + 12, 6, 6, "#ef4444", "#991b1b", 2), R(x - 1.5, y - 8, 3, 18, 1, "#ef4444")]
    elif nome == "balanza":
        o += [L(f"M{x} {y - 14} L{x} {y + 16}", TINTA, 3), L(f"M{x - 16} {y - 8} L{x + 16} {y - 14}", TINTA, 3),
              F(f"M{x - 22} {y + 2} L{x - 10} {y + 2} Q{x - 16} {y + 8} {x - 22} {y + 2} Z", "#fde047", "#ca8a04", 1.5),
              F(f"M{x + 10} {y - 4} L{x + 22} {y - 4} Q{x + 16} {y + 2} {x + 10} {y - 4} Z", "#fde047", "#ca8a04", 1.5),
              L(f"M{x - 16} {y - 8} L{x - 16} {y + 2}", TINTA, 1.5), L(f"M{x + 16} {y - 14} L{x + 16} {y - 4}", TINTA, 1.5),
              R(x - 8, y + 14, 16, 4, 1, TINTA)]
    elif nome == "adiante":
        o += frecha((x - 16, y), (x + 14, y), "#22c55e", 4)
    elif nome == "atras":
        o += frecha((x + 16, y), (x - 14, y), "#a855f7", 4)
    elif nome == "arriba":
        o += frecha((x, y + 16), (x, y - 14), "#22c55e", 4)
    elif nome == "abaixo":
        o += frecha((x, y - 16), (x, y + 14), "#3b82f6", 4)
    elif nome.startswith("dedos"):
        o += man_dedos(x, y, int(nome[5:]))
    elif nome == "velocidade":
        o += [L(f"M{x - 16} {y - 8 + i * 8} L{x + 12} {y - 8 + i * 8}", "#94a3b8", 3) for i in range(3)]
    elif nome == "ondas":     # son forte
        o += [L(f"M{x - 10 + i * 8} {y - 10 - i * 2} q6 {10 + i * 2} 0 {20 + i * 4}", "#f59e0b", 2.5) for i in range(3)]
    elif nome == "sen_son":   # son baixiño
        o += [L(f"M{x - 6} {y - 5} q4 5 0 10", "#cbd5e1", 2), L(f"M{x} {y - 7} q5 7 0 14", "#e2e8f0", 2)]
    elif nome == "vento":
        o += [L(f"M{x - 16} {y - 6} q16 -8 24 0 q4 6 -4 6", "#94a3b8", 2.5), L(f"M{x - 18} {y + 6} q18 -6 28 2", "#94a3b8", 2.5)]
    elif nome == "brillos":
        o += estrela(x, y, 6) + estrela(x - 12, y + 10, 4) + estrela(x + 12, y - 10, 4) + estrela(x + 10, y + 12, 3)
    elif nome == "pensamento":
        o += [E(x, y - 6, 16, 11, "#ffffff", "#94a3b8", 2), E(x - 16, y + 10, 4, 3, "#ffffff", "#94a3b8", 1.5),
              E(x - 22, y + 16, 2.5, 2, "#ffffff", "#94a3b8", 1.5)]
    elif nome == "lampada":
        o += [E(x, y - 4, 10, 11, "#fde047", "#ca8a04", 2.5), R(x - 5, y + 6, 10, 7, 1, "#94a3b8", "#475569", 1.5),
              L(f"M{x - 16} {y - 14} L{x - 12} {y - 10}", "#ca8a04", 2), L(f"M{x + 16} {y - 14} L{x + 12} {y - 10}", "#ca8a04", 2),
              L(f"M{x} {y - 20} L{x} {y - 17}", "#ca8a04", 2)]
    elif nome == "mar":
        o += [F(f"M{x - 22} {y + 4} q6 -6 11 0 q5 6 11 0 q6 -6 11 0 q5 6 11 0 L{x + 22} {y + 18} L{x - 22} {y + 18} Z", "#38bdf8", "#0369a1", 2)]
    elif nome == "escaleira":
        o += [P([(x - 18, y + 16), (x - 18, y + 6), (x - 6, y + 6), (x - 6, y - 4), (x + 6, y - 4), (x + 6, y - 14),
                 (x + 18, y - 14), (x + 18, y + 16)], "#fde68a", "#a16207", 2.5)]
    elif nome == "tubo":
        o += [R(x - 16, y - 6, 32, 12, 6, "#f59e0b", "#b45309", 2.5), E(x + 16, y, 4, 6, "#1f2937")]
    elif nome == "porta":
        o += [R(x - 12, y - 20, 24, 40, 2, "#92400e", "#451a03", 2.5), E(x + 6, y + 2, 2, 2, "#fde047")]
    elif nome == "cortina":
        o += [L(f"M{x - 18} {y - 22} L{x + 18} {y - 22}", "#7c4a1e", 3),
              F(f"M{x - 18} {y - 22} Q{x - 10} {y} {x - 16} {y + 24} L{x - 4} {y + 24} Q{x - 6} {y} {x - 2} {y - 22} Z", "#ef4444", "#991b1b", 2)]
    elif nome == "almofada":
        o += [R(x - 16, y - 10, 32, 22, 8, "#c4b5fd", "#6d28d9", 2.5)]
    elif nome == "titere":
        o += [R(x - 8, y - 4, 16, 22, 4, "#22c55e", "#15803d", 2.5), E(x, y - 8, 9, 8, "#22c55e", "#15803d", 2.5),
              E(x - 3, y - 10, 2.5, 2.5, "#ffffff"), E(x + 3, y - 10, 2.5, 2.5, "#ffffff"), E(x - 3, y - 10, 1, 1, "#1f2937"),
              E(x + 3, y - 10, 1, 1, "#1f2937"), L(f"M{x - 4} {y - 4} L{x + 4} {y - 4}", "#991b1b", 2)]
    elif nome == "pau":       # el palo de la palabra
        o += [L(f"M{x - 12} {y + 16} L{x + 10} {y - 14}", "#92400e", 5)] + estrela(x + 12, y - 16, 5)
    elif nome == "claqueta":
        o += [R(x - 14, y - 4, 28, 18, 2, "#1f2937", "#0f172a", 2), P([(x - 14, y - 6), (x + 14, y - 12), (x + 14, y - 8), (x - 14, y - 2)], "#ffffff", "#0f172a", 2)]
    elif nome == "boton":
        o += [R(x - 10, y - 10, 20, 20, 3, "#e2e8f0", TINTA, 2), E(x, y, 6, 6, "#ef4444", "#991b1b", 2)]
    elif nome == "interruptor":
        o += [R(x - 9, y - 13, 18, 26, 3, "#ffffff", TINTA, 2), R(x - 4, y - 8, 8, 8, 1, "#94a3b8")] + obx("lampada", x + 4, y - 30)[0:0]
    elif nome == "pedra":
        o += [F(f"M{x - 16} {y + 10} Q{x - 18} {y - 8} {x - 2} {y - 10} Q{x + 18} {y - 10} {x + 16} {y + 10} Z", "#a8a29e", "#57534e", 2.5)]
    elif nome == "pegada":
        o += [E(x, y + 4, 6, 9, "#d6a46b", "#7c4a1e", 1.5)] + [E(x - 5 + i * 3, y - 8, 1.6, 1.8, "#d6a46b") for i in range(4)]
    elif nome == "lentes":
        o += [E(x - 8, y, 7, 6, "#e0f2fe", TINTA, 2.5), E(x + 8, y, 7, 6, "#e0f2fe", TINTA, 2.5), L(f"M{x - 1} {y} L{x + 1} {y}", TINTA, 2.5)]
    elif nome == "caras":     # el panel de las emociones
        o += [R(x - 18, y - 14, 36, 28, 3, "#ffffff", TINTA, 2)]
        for i, b in enumerate((5, 1, 3)):
            cx = x - 10 + i * 10
            o += [E(cx, y, 4.5, 4.5, "#fde047", "#ca8a04", 1.2),
                  L(f"M{cx - 2} {y + 1.5} Q{cx} {y + b - 1} {cx + 2} {y + 1.5}", "#1f2937", 1)]
    elif nome == "planeta":
        o += [E(x, y, 14, 14, "#38bdf8", "#0369a1", 2.5), F(f"M{x - 8} {y - 8} q6 2 4 8 q-4 4 -8 -2 Z", "#22c55e"),
              F(f"M{x + 2} {y + 4} q8 -2 8 6 q-6 2 -8 -6 Z", "#22c55e")]
    elif nome == "foguete":
        o += [F(f"M{x} {y - 18} Q{x + 9} {y - 6} {x + 7} {y + 10} L{x - 7} {y + 10} Q{x - 9} {y - 6} {x} {y - 18} Z", "#ffffff", TINTA, 2.5),
              E(x, y - 4, 3.5, 3.5, "#38bdf8", TINTA, 1.5), P([(x - 4, y + 10), (x + 4, y + 10), (x, y + 20)], "#f97316")]
    elif nome == "constelacion":
        pts = [(x - 16, y + 6), (x - 6, y), (x + 4, y + 2), (x + 12, y - 8), (x + 18, y + 4)]
        o += [L("M" + " L".join(f"{a} {b}" for a, b in pts), "#94a3b8", 1.5)] + [e for a, b in pts for e in estrela(a, b, 3.5)]
    elif nome == "cesta":
        o += [F(f"M{x - 16} {y - 2} L{x + 16} {y - 2} L{x + 12} {y + 16} L{x - 12} {y + 16} Z", "#d6a46b", "#7c4a1e", 2.5),
              L(f"M{x - 12} {y - 2} Q{x} {y - 22} {x + 12} {y - 2}", "#7c4a1e", 2.5), E(x - 5, y - 4, 5, 5, "#ef4444"), E(x + 5, y - 4, 5, 5, "#f59e0b")]
    elif nome == "plastilina":
        o += [E(x - 7, y + 4, 8, 7, "#a855f7", "#6b21a8", 2), E(x + 8, y + 4, 8, 7, "#a855f7", "#6b21a8", 2)]
    elif nome == "ceras":
        o += [R(x - 12 + i * 7, y - 12, 5, 24, 1.5, c, "#334155", 1.5) for i, c in enumerate(("#ef4444", "#3b82f6", "#22c55e", "#f59e0b"))]
    elif nome == "zapato":
        o += [F(f"M{x - 16} {y + 6} L{x - 14} {y - 6} L{x - 2} {y - 6} Q{x + 4} {y + 2} {x + 16} {y + 2} L{x + 16} {y + 8} Z", "#ef4444", "#991b1b", 2.5)]
    elif nome == "corteza":
        o += [R(x - 10, y - 18, 20, 38, 2, "#92400e", "#451a03", 2.5)] + [L(f"M{x - 6 + i * 6} {y - 14} L{x - 4 + i * 6} {y + 14}", "#451a03", 1.5) for i in range(3)]
    elif nome == "pano":
        o += [F(f"M{x - 14} {y - 10} Q{x} {y - 16} {x + 14} {y - 10} Q{x + 10} {y + 4} {x + 14} {y + 14} Q{x} {y + 8} {x - 14} {y + 14} Q{x - 10} {y + 4} {x - 14} {y - 10} Z",
                "#fbcfe8", "#be185d", 2)]
    elif nome == "piano":
        o += [R(x - 18, y - 4, 36, 16, 2, "#ffffff", TINTA, 2)] + [R(x - 14 + i * 7, y - 4, 4, 9, 0.5, TINTA) for i in range(5)]
    elif nome == "cinto":
        o += [L(f"M{x - 16} {y - 14} L{x + 14} {y + 14}", "#475569", 4), R(x - 4, y - 4, 8, 8, 1, "#94a3b8", "#334155", 1.5)]
    elif nome == "billete":
        o += [R(x - 16, y - 9, 32, 18, 2, "#fef3c7", "#a16207", 2), L(f"M{x + 6} {y - 9} L{x + 6} {y + 9}", "#a16207", 1.5)]
    elif nome == "diploma":
        o += [R(x - 16, y - 11, 32, 22, 2, "#fef3c7", "#a16207", 2.5), E(x + 9, y + 6, 4, 4, "#ef4444", "#991b1b", 1.5),
              L(f"M{x - 10} {y - 4} L{x + 6} {y - 4}", "#a16207", 1.5)]
    elif nome == "bandeira":
        o += [L(f"M{x - 10} {y + 18} L{x - 10} {y - 16}", TINTA, 3), P([(x - 10, y - 16), (x + 14, y - 10), (x - 10, y - 2)], "#ef4444", "#991b1b", 2)]
    elif nome == "obxectivo":
        o += [E(x, y, 14, 14, "#ffffff", "#ef4444", 3), E(x, y, 8, 8, "#ffffff", "#ef4444", 3), E(x, y, 3, 3, "#ef4444")]
    elif nome == "pezas":     # piezas de puzle
        o += [R(x - 16, y - 10, 14, 14, 2, "#22c55e", "#15803d", 2), R(x + 2, y - 10, 14, 14, 2, "#3b82f6", "#1e3a8a", 2),
              R(x - 16, y + 6, 14, 14, 2, "#f59e0b", "#b45309", 2), R(x + 2, y + 6, 14, 14, 2, "#ffffff", "#94a3b8", 2)]
    elif nome == "forma":
        o += [R(x - 16, y - 2, 12, 12, 1, "#3b82f6", "#1e3a8a", 2), E(x + 8, y + 4, 7, 7, "#ef4444", "#991b1b", 2),
              P([(x - 4, y - 18), (x + 6, y - 4), (x - 14, y - 4)], "#22c55e", "#15803d", 2)]
    elif nome == "tixola":    # la olla
        o += [R(x - 14, y - 4, 28, 18, 4, "#94a3b8", "#334155", 2.5), L(f"M{x - 20} {y - 2} L{x - 14} {y - 2}", "#334155", 3),
              L(f"M{x + 14} {y - 2} L{x + 20} {y - 2}", "#334155", 3), L(f"M{x + 4} {y - 6} L{x + 10} {y - 22}", "#a16207", 3)]
    elif nome == "pan":
        o += [F(f"M{x - 16} {y + 8} Q{x - 16} {y - 10} {x} {y - 10} Q{x + 16} {y - 10} {x + 16} {y + 8} Z", "#d97706", "#92400e", 2.5),
              L(f"M{x - 6} {y - 6} L{x - 2} {y + 2}", "#92400e", 1.5), L(f"M{x + 4} {y - 6} L{x + 8} {y + 2}", "#92400e", 1.5)]
    elif nome == "ferramenta":
        o += [L(f"M{x - 12} {y + 14} L{x + 6} {y - 4}", "#7c4a1e", 4), R(x + 2, y - 14, 16, 8, 1, "#94a3b8", "#334155", 2)]
    elif nome == "lavabo":
        o += [F(f"M{x - 18} {y - 2} L{x + 18} {y - 2} Q{x + 16} {y + 12} {x} {y + 12} Q{x - 16} {y + 12} {x - 18} {y - 2} Z", "#ffffff", TINTA, 2.5),
              L(f"M{x + 8} {y - 2} L{x + 8} {y - 14} L{x} {y - 14}", "#94a3b8", 3), L(f"M{x} {y - 10} L{x} {y - 4}", "#38bdf8", 2)]
    elif nome == "xabron":
        o += [R(x - 10, y - 6, 20, 12, 5, "#f9a8d4", "#be185d", 2)] + obx("burbulla", x + 8, y - 12)[:2]
    elif nome == "cepillo":
        o += [L(f"M{x - 16} {y + 6} L{x + 8} {y - 2}", "#38bdf8", 4), R(x + 6, y - 10, 10, 6, 1, "#ffffff", "#94a3b8", 1.5)]
    elif nome == "pixama":
        o += [R(x - 12, y - 10, 24, 24, 3, "#a5b4fc", "#4338ca", 2.5), E(x - 4, y - 2, 2, 2, "#fde047"), E(x + 5, y + 5, 2, 2, "#fde047")]
    elif nome == "cuberto":
        o += [L(f"M{x - 6} {y - 16} L{x - 6} {y + 16}", "#94a3b8", 3), L(f"M{x - 10} {y - 16} L{x - 10} {y - 6} L{x - 2} {y - 6} L{x - 2} {y - 16}", "#94a3b8", 2),
              E(x + 8, y - 10, 4, 6, "#94a3b8", "#475569", 1.5), L(f"M{x + 8} {y - 4} L{x + 8} {y + 16}", "#94a3b8", 3)]
    elif nome == "puf":
        o += [E(x, y + 6, 16, 12, "#f97316", "#c2410c", 2.5), E(x, y - 2, 12, 4, "#fdba74")]
    elif nome == "banda":
        o += [L(f"M{x - 12} {y - 14} L{x + 12} {y + 14}", "#ef4444", 6)] + estrela(x, y, 4)
    elif nome == "ancora":
        o += [L(f"M{x} {y - 14} L{x} {y + 14}", TINTA, 3), E(x, y - 16, 3, 3, None, TINTA, 2), L(f"M{x - 8} {y - 8} L{x + 8} {y - 8}", TINTA, 3),
              L(f"M{x - 12} {y + 6} Q{x} {y + 20} {x + 12} {y + 6}", TINTA, 3)]
    elif nome == "golfiño":
        o += [F(f"M{x - 18} {y + 4} Q{x - 4} {y - 14} {x + 16} {y - 2} L{x + 20} {y - 8} L{x + 18} {y + 4} Q{x} {y + 10} {x - 18} {y + 4} Z", "#60a5fa", "#1d4ed8", 2),
              E(x - 10, y, 1.3, 1.3, "#1f2937")]
    elif nome == "medusa":
        o += [F(f"M{x - 12} {y} Q{x} {y - 20} {x + 12} {y} Z", "#f0abfc", "#a21caf", 2)] + [L(f"M{x - 8 + i * 5} {y} q-3 6 0 12 q3 6 0 10", "#a21caf", 1.5) for i in range(4)]
    elif nome == "pinguin":
        o += [E(x, y + 4, 10, 14, "#1f2937"), E(x, y + 6, 6, 10, "#ffffff"), E(x, y - 12, 7, 7, "#1f2937"),
              E(x - 2, y - 13, 1.2, 1.2, "#ffffff"), P([(x + 5, y - 11), (x + 10, y - 9), (x + 5, y - 8)], "#f59e0b")]
    elif nome == "cangrexo":
        o += [E(x, y + 4, 13, 8, "#ef4444", "#991b1b", 2.5), E(x - 16, y - 4, 4, 3, "#ef4444", "#991b1b", 1.5),
              E(x + 16, y - 4, 4, 3, "#ef4444", "#991b1b", 1.5)] + [L(f"M{x - 10 + i * 6} {y + 10} L{x - 12 + i * 6} {y + 16}", "#991b1b", 2) for i in range(5)]
    elif nome == "alga":
        o += [L(f"M{x - 8 + i * 6} {y + 18} q-4 -10 0 -18 q4 -8 0 -16", HERBAB, 3) for i in range(4)] + obx("peixe", x + 6, y - 4)[:0]
    elif nome == "folla_verde":
        o += [F(f"M{x - 12} {y + 10} C{x - 12} {y - 8} {x + 6} {y - 14} {x + 12} {y - 12} C{x + 12} {y + 4} {x - 2} {y + 12} {x - 12} {y + 10} Z",
                HERBA, HERBAB, 2.5), L(f"M{x - 10} {y + 8} L{x + 8} {y - 8}", HERBAB, 1.5)]
    elif nome == "arco":      # el puente con las manos
        o += [L(f"M{x - 16} {y + 14} Q{x} {y - 20} {x + 16} {y + 14}", "#a16207", 5)]
    elif nome == "torre_caendo":
        o += [R(x - 14, y + 8, 14, 10, 1.5, "#ef4444", "#991b1b", 2), R(x + 2, y + 10, 14, 10, 1.5, "#3b82f6", "#1e3a8a", 2),
              P([(x - 4, y - 16), (x + 8, y - 12), (x + 4, y - 2), (x - 8, y - 6)], "#f59e0b", "#b45309", 2)]
    elif nome == "circulo":
        o += [E(x, y, 14, 14, None, "#a855f7", 3), E(x + 14, y - 14, 3, 3, "#a855f7")]
    elif nome == "metade":
        o += [L(f"M{x} {y - 18} L{x} {y + 18}", "#94a3b8", 2)] + corazon(x, y - 4, 1.3, "#f472b6")
    elif nome == "sombra":
        o += [E(x, y + 14, 16, 4, "#cbd5e1")]
    elif nome == "lume":
        o += [F(f"M{x} {y - 16} Q{x + 12} {y - 2} {x + 8} {y + 10} L{x - 8} {y + 10} Q{x - 12} {y - 2} {x} {y - 16} Z", "#f97316", "#c2410c", 2),
              F(f"M{x} {y - 4} Q{x + 6} {y + 4} {x + 3} {y + 10} L{x - 3} {y + 10} Q{x - 6} {y + 4} {x} {y - 4} Z", "#fde047")]
    elif nome == "xeo":
        o += [R(x - 10, y - 10, 20, 20, 3, "#e0f2fe", "#38bdf8", 2.5), L(f"M{x - 4} {y - 6} L{x - 6} {y}", "#ffffff", 2)]
    elif nome == "pinga":
        o += [F(f"M{x} {y - 12} Q{x + 9} {y + 2} {x} {y + 8} Q{x - 9} {y + 2} {x} {y - 12} Z", "#38bdf8", "#0369a1", 2)]
    elif nome == "camino":
        o += [F(f"M{x - 6} {y - 18} L{x + 6} {y - 18} L{x + 18} {y + 18} L{x - 18} {y + 18} Z", "#fde68a", "#a16207", 2)]
    elif nome == "lonxe":     # algo muy lejos
        o += [P([(x - 18, y + 10), (x - 6, y - 6), (x + 2, y + 4), (x + 10, y - 10), (x + 20, y + 10)], "#a5b4fc", "#4338ca", 2)] + estrela(x + 10, y - 16, 3)
    elif nome == "silencio":  # el dedo en los labios, con la luna
        o += obx("lua", x, y)
    else:
        raise KeyError(nome)
    return o


# ── La tabla: palabra -> postura u obxecto ─────────────────────────────────
# Formato: "postura obxecto[,obxecto] [cara]". Posturas de dos o grupo:
# "parella:<tipo>", "grupo:<tipo>", "bebe:<tipo>". Obxecto "-" = ninguno.
GESTOS = {}


def _carga(texto: str):
    for liña in texto.strip().splitlines():
        if not liña.strip() or liña.lstrip().startswith("#"):
            continue
        k, spec = liña.rsplit("=", 1)
        GESTOS[k.strip().strip('"')] = spec.strip()


def debuxar(clave: str) -> list:
    spec = GESTOS[clave].split()
    pos = spec[0]
    obs = [] if len(spec) < 2 or spec[1] == "-" else spec[1].split(",")
    cara = spec[2] if len(spec) > 2 else "abertos"
    k = zlib.crc32(clave.encode("utf-8"))
    if pos.startswith("parella:"):
        o = parella(pos.split(":")[1], k)
        sitios = [(80, 70), (80, 16)]
    elif pos.startswith("grupo:"):
        o = grupo(pos.split(":")[1], k)
        sitios = [(80, 16), (140, 30)]
    elif pos.startswith("bebe:"):
        o = adulto_bebe(pos.split(":")[1], k)
        sitios = [(126, 56), (126, 20)]
    else:
        o = chan() + postura(pos, camisa=CAMISAS[k % 7], pelo=PELOS[k % 5], cara=cara)
        man = {"ofrece": (96, 50), "tende": (98, 46), "abraza": (58, 56), "colle": (90, 26),
               "sostiene": (90, 50)}.get(pos)
        sitios = [man or (120, 56), (126, 18)]
    for i, n in enumerate(obs):
        x, y = sitios[min(i, len(sitios) - 1)]
        o += obx(n, x, y)
    return o


_carga("""
peaceful = bebe:colo corazon
precious = bebe:colo brillos
snug = bebe:colo manta
babble = bebe:colo ondas
familiar = sinala foto
loving = bebe:colo corazon
settle = bebe:colo silencio
chubby = bebe:colo corazon
coax = bebe:colo notas
content = bebe:colo sol
gaze = bebe:colo brillos
joyful = arriba sol
routine = sinala reloxo
pat softly = bebe:colo sen_son
silky = tende pano
tender = boca corazon
ticklish feet = agacha zapato
wiggly = baila velocidade
scratchy = tende corteza
mushy = agacha castaña
share out = ofrece castaña
toasty = tende lume
open up = ofrece agasallo
merry = bebe:colo notas
pass around = bebe:colo corazon
woof = agacha can
soft-furred = abraza oso
purring = bebe:colo sen_son
breathe slowly = mans_peito vento pechados
dreamy = sinala_arriba nube
faint = agacha tambor
hushed = boca sen_son
bouncy = salta puf
whee = bebe:alto brillos
found = arriba oso
gone = encolle -
surprising = encolle brillos sorpresa
merry tune = boca notas
squeezy = ofrece pelota
hold it = bebe:colo froita
smell it = boca froita
tangy = boca froita aceda
try it = boca froita
busy fingers = dedos -
nimble = dedos velocidade
tapping game = agacha tambor
coo = bebe:colo notas
fresh-smelling = boca brillos
wipe clean = boca pano
popping sound = boca burbulla
reach for = colle burbulla
summery = saúda sol
last day = saúda dedos1
bittersweet = parella:abrazo -
farewell song = grupo:saúda notas
keepsake = ofrece caixa
thankful = peito corazon
treasured = abraza caixa
welcome back = abre sol
building blocks = agacha bloques
stack up = estira bloques
considerate = sentado reloxo
sharing = ofrece plastilina
caring = parella:ombro corazon
speedy = corre velocidade
sporty = saúda pelota
groovy = baila notas
lively = baila notas
autumn park = sinala mapa
swirly = sinala vento
rumbly = boca ondas
quiet car = devagar sen_son
slow down = devagar -
sluggish = devagar -
zippy = corre velocidade
salty wind = mans_peito mar
fierce = forte - sorpresa
waddling = camiña pinguin
trace around = sinala forma
stackable = ofrece bloques
say please = mans_peito corazon
tuneful = boca notas
restful = mans_peito lua pechados
whispery = boca sen_son
fragile = ofrece burbulla
spit out = agacha lavabo
fresh breath = boca vento
seaworthy = pulgar barco
turn out = agacha pa
grown bigger = estira arriba
new = ofrece agasallo
it goes here = agacha caixa
where does it go = visera caixa
one by one = grupo:fila dedos1
here's grandad = sinala foto
who's this = sinala foto
can i play = tende pelota
hand it over = ofrece pelota
with grandma = parella:man corazon
"one for you, one for me" = parella:dá bloques
next to me = sentado almofada
there it is = bebe:colo brillos
good job = pulgar estrelas
what's your name = peito -
where's the smile = boca brillos
crayons in the pot = agacha ceras
let's play = grupo:arriba pelota
you and me = parella:fala corazon
fresh and clean = bebe:colo brillos
up you come = bebe:alto -
sit with me = sentado almofada
are you ok = parella:ombro corazon
where's your nose = cabeza brillos
how high can you jump = salta arriba
this little piggy = agacha zapato
stop spinning = quieto vento
tickly = abraza brillos
blow a raspberry = bebe:colo sen_son
does that tickle = bebe:colo brillos
it's you = bebe:colo corazon
"ready, go" = corre velocidade
stop right there = quieto -
wiggle = baila -
who's in the mirror = sinala espello
look at me = cabeza brillos
how big is baby = abre -
"my turn, your turn" = bebe:colo corazon
your hand in mine = bebe:colo corazon
let's dance = baila notas
here it is = sinala brillos
where is the squirrel = visera arbore
brave = cintura estrelas
who's there = orella porta
not too hot = tende cunca_quente
what is it = ofrece caixa
can i have one = tende froita
ripe = colle froita
where's your hand = encolle -
with music = baila notas
all the family = abre corazon
is it warm = tende cunca_quente
cheer = arriba estrelas
"ho, ho, ho" = mans_peito estrelas
merry and bright = palmas brillos
what's inside = ofrece agasallo
read me a story = ofrece libro
ready to go = cintura mochila
wipe = boca toalla
"here a moo, there a moo" = sinala vaca
what does the cow say = sinala vaca
where's the birdie = visera paxaro
here's the shop = sinala tenda
soft and slow = devagar -
comfy = sentado almofada
"listen, what's that" = orella ondas
"toot, toot" = boca barco
clever = cabeza lampada
where did i go = agacha almofada
playful = salta can
"grrr, grrr" = forte oso
who lives here = visera casa sorpresa
here i am = saúda cortina
where's teddy = agacha manta,oso
where's the monkey = visera arbore
magic = colle variña
who am i = peito pensamento
pretend = forte pensamento
let's make music = ofrece tambor
what animal are you = sinala titere
find something red = visera pelota
which one is blue = ofrece bloque
what colour is it = encolle bloque
make a shape = arriba forma
what shape is this = ofrece forma
soft and sweet = agacha froita
trace = sinala forma
fruit in a bowl = agacha cunca_froita
share the fruit = parella:dá froita
yum yum = boca froita
can i try some = tende froita
bunch of grapes = colle uvas
here it comes = bebe:colo pelota
bitter = boca froita aceda
look through the tube = visera tubo
what a colour = colle froita
let's sing = abre notas
piece by piece = ofrece froita
what's in the basket = agacha cesta
sniff a flower = boca flor
pretty = sinala flor
small and quick = dedos velocidade
"slowly, slowly" = devagar -
"buzz, buzz" = abre abella
curious = sinala lupa
"grow, grow, grow" = estira folla_verde
breathe in slowly = mans_peito vento pechados
where are you going = encolle camino
"quietly, quietly" = camiña sen_son
free = abre sol
"open, shut them" = dedos notas
"ready, steady, go" = agacha velocidade
"tap, tap, tap" = agacha tambor
i can do it = arriba estrelas
out you come = bebe:alto toalla
where are your toes = agacha zapato
relaxed = sentado sol pechados
all gone = encolle -
all clean now = abre brillos
enjoy your meal = abre prato
will it float = agacha mar
and then = encolle pensamento
great = dous_pulgares estrelas
imagine = cabeza pensamento pechados
the end = ofrece libro
rhyme = palmas notas
pass me a peg = tende -
"row, row, row your boat" = rema barco
wonderful = abre estrelas sorpresa
let's dig = agacha pa
time for a drink = boca botella
graceful = devagar golfiño
wobbly = baila medusa
can i keep it = abraza pedra
look what i found = ofrece pedra
see you in september = saúda calendario
see you soon = saúda calendario
together again = parella:abrazo -
grateful = mans_peito corazon
excited for summer = salta sol
have fun = palmas estrelas
brilliant = arriba estrelas
older = estira arriba
promise card = tende tarxeta
take a turn = colle pau
honest = peito corazon
"if you want to talk, raise your hand" = man_arriba -
respectful = parella:fala -
we listen because we care = orella corazon
who wants to be captain = man_arriba barco
"hold it, please" = ofrece caixa
share blocks = parella:dá bloques
can you help me build = ofrece bloque
it fell down because it was too high = encolle torre_caendo
let's build a bridge = arriba arco
count to twenty = tende xabron
"water first, then soap" = tende lavabo,xabron
well-rested = estira sol
clear table = tende brillos
sorted = agacha ceras
energetic = salta velocidade
why do we wash our hands = encolle xabron
i'm sorry = peito corazon
kind words = parella:fala corazon
peaceful mind = sentado nube pechados
kind-hearted = parella:ombro corazon
apologise = peito - seria
express = abre ondas
forgive = parella:abrazo corazon
frustrated = punos - seria
how do you feel = sinala caras
that's ok = abre sol
freeze immediately = quieto -
quick-thinking = cabeza lampada
"ready, steady, stop" = quieto boton
signal = man_arriba bandeira
don't move a muscle = quieto -
react = corre velocidade
reaction = salta ondas
simon says touch your nose = cabeza titere
sudden = quieto velocidade sorpresa
out of sight = agacha almofada
can you catch me = corre velocidade
"if i touch you, you're it" = parella:ombro velocidade
look at one spot = visera obxectivo
focused = visera obxectivo
how long can you stand on one leg = balanza dedos3
wobble and hold = balanza -
clap after me = palmas ondas
count down = saúda dedos5
echo game = palmas ondas
"one step, two steps" = camiña pegada
countdown = saúda dedos3
"five, four, three, two, one" = saúda dedos5
breathtaking = abre estrelas sorpresa
up the hill and down again = camiña escaleira
what can you see from here = visera lonxe
ancient = devagar arbore
how old is this tree = sinala arbore
mighty = forte arbore
put it back gently = agacha pedra
how many legs has it got = sinala cangrexo
wriggly = baila -
found one = colle folla
can you find something red = visera folla
is ice hot or cold = tende xeo
it melts because it's warm = tende xeo,sol
melty = agacha pinga
predict = cabeza pensamento
what will happen if it gets warm = encolle xeo
less than three = saúda dedos2
lighter in weight = balanza folla
more than five = dous_pulgares dedos5
take one away = tende bloque
which one is heavier = balanza pedra
which light is the brightest = sinala lampada
admire = encolle estrelas sorpresa
give away = parella:dá agasallo
grateful heart = mans_peito corazon
help others = parella:man corazon
warm-hearted = abraza corazon
this is for you = ofrece tarxeta
generous = ofrece agasallo
kindness = mans_peito corazon
thoughtful = cabeza corazon
street sign = sinala bandeira
we found it = palmas mapa
where are we on the map = sinala mapa
over or under = sinala_arriba arriba,abaixo
"well done, explorer" = pulgar mapa
"next stop, please" = tende boton
on time = sinala reloxo
"seat belts on, please" = sentado cinto
transfer = parella:troca autobus
timetable = sinala reloxo
which bus goes to the beach = sinala autobus
"knock, knock" = tende porta
diligent = cabeza ferramenta
i want to be a baker = tende pan
useful = colle ferramenta
what do you want to be = sinala pensamento
comical = baila - sorpresa
"if you are the king, walk slowly" = camiña coroa
rehearse = baila claqueta
script = ofrece papel
theatrical = abre cortina
fresh = mans_peito sol
royal = cabeza coroa
lazy = estira lua pechados
abracadabra = colle variña
magical = dedos brillos
who are you today = sinala titere
good sport = parella:man pelota
keep score = saúda dedos3
play fair = parella:man dado
turn order = sinala dedos1
"if you roll a six, go again" = tende dado
it's a draw = parella:man balanza
tied = palmas balanza
change voices = boca ondas
deep voice = boca ondas
squeaky voice = boca sen_son
where did he go = agacha titere
"first he whispers, then he shouts" = boca ondas
"hello, i'm sock" = colle titere
reply = parella:fala titere
guess the taste = boca froita pechados
flavour = boca froita
is it sweet or sour = boca froita aceda
mild = boca prato
sourer = boca froita aceda
yuck or yum = boca prato aceda
size = igual bloque
biggest = abre arriba
staircase = sinala escaleira
which is the biggest = sinala bloques
can i have more peas = ofrece prato
what colour is broccoli = sinala prato
homemade = tende tixola
vegetables make us strong = forte prato
wholesome = mans_peito prato
"pass it, please" = tende prato
cheap = ofrece moeda
expensive = ofrece moedas
how much is it = sinala froita
kilo = balanza froita
the bag is heavier with potatoes = balanza bolsa
nature reserve = abre arbore
remote = sinala lonxe
we walk on the path so the plants can grow = camiña camino
what bird is that = sinala_arriba paxaro
"dive, catch, fly" = agacha peixe
squawk = boca paxaro
the gull flies higher than the cormorant = abre paxaro
soft voice = boca sen_son
what lives on the seabed = sinala_abaixo cangrexo
whisper to me = orella sen_son
"don't touch, just look" = visera flor
turn off lights = tende interruptor
leave only footprints = camiña pegada
reuse = ofrece bolsa
thumbs up for a clean beach = pulgar mar
wasteful = tende pinga
independent = peito estrelas
lighter than water = arriba pinga
record = escribe papel
result = saúda dedos4
all by myself = peito estrelas
does it float or sink = sinala_arriba mar
i think it will sink = sinala_abaixo pedra
it floats because it's light = arriba folla
prediction = cabeza pensamento
"the stone sinks, but the cork floats" = balanza pedra
"ready, set, blow" = boca barco
which boat is faster = boca barco,velocidade
humid = encolle nube
where does rain come from = sinala_arriba chuvia
brackish = boca pinga aceda
where does the river go = sinala camino
what grows on the ropes = sinala_abaixo alga
seafaring = saúda ancora
much taller = estira arriba
remember when = cabeza atras
tell a story = abre libro
lovely = mans_peito corazon
achievement = arriba estrelas
do you remember = cabeza pensamento
i'm taller now than in september = estira arriba
memorable = encolle estrelas sorpresa
my favourite day was the beach = sinala mar
proud of myself = mans_peito estrelas
we did it = grupo:arriba estrelas
excited for next year = salta calendario
look forward = sinala adiante
next year = sinala adiante
ready for more = camiña adiante
see you next year = grupo:saúda calendario
wave to families = grupo:saúda corazon
ceremony = camiña diploma
shout hooray = arriba ondas
confident = cintura estrelas
hooray for us = grupo:arriba estrelas
next year we will be the oldest = estira arriba
choose together = grupo:man_arriba -
majority = grupo:man_arriba dedos5
shake on it = parella:man -
thoughtful idea = cabeza lampada
who agrees = man_arriba -
democratic = grupo:man_arriba -
fairest = igual balanza
i think so because = cabeza pensamento
most of us chose the park = grupo:man_arriba arbore
suggest = tende lampada
unanimous = grupo:man_arriba estrelas
challenge = forte obxectivo
everyone can play = grupo:roda pelota
mission = sinala obxectivo
role = sinala tarxeta
"team, huddle up" = grupo:centro -
team leader = cintura banda
determined = punos obxectivo seria
encourage = palmas estrelas
inclusive = grupo:roda corazon
organised = agacha bloques
supportive = parella:ombro corazon
teamwork = grupo:centro estrelas
together we are stronger = grupo:arriba corazon
you can do it = pulgar estrelas
ask for help = man_arriba -
figure out = cabeza lampada sorpresa
plan b = saúda dedos2
solution = cabeza lampada
test an idea = ofrece lampada
try again = camiña atras
clever idea = cabeza lampada
"if it doesn't work, we try again" = encolle atras
let's try another way = sinala camino
solved = palmas pezas
tricky = cabeza pezas
we solved it together = parella:choca pezas
what can we do = encolle pensamento
even = igual balanza
five minutes each = saúda dedos5
peaceful solution = parella:man corazon
sign = escribe escritura
"you first, then me" = sinala dedos1
agreed = parella:man -
class charter = escribe papel
it's a deal = parella:man -
keep a promise = peito corazon
make a deal = parella:man tarxeta
signature = escribe escritura
swap toys = parella:troca oso
trustworthy = parella:ombro corazon
"when the timer rings, we swap" = parella:troca reloxo
sense = cabeza brillos
tune in = orella ondas
aromatic = boca flor
identify = tende froita
listen with your eyes closed = orella notas pechados
sharp-eyed = visera lupa
what's in the bag = agacha bolsa
which sense do we use = sinala brillos
slow down your breathing = mans_peito vento pechados
warm-up exercise = abre velocidade
stretch as high as you can = estira arriba
upright posture = sentado arriba
hours of sleep = saúda lua
tell a dream = abre nube
"first pyjamas, then teeth, then a story" = ofrece pixama,cepillo
refreshed = estira sol
rise and shine = estira sol
what did you dream about = cabeza nube
equal weight = igual balanza
even out = igual balanza
heavy side = balanza pedra
which side goes down = sinala balanza
estimate = encolle balanza
gram = tende folla
lightest = balanza folla
show me the heavy side = balanza pedra
the chestnut is heavier than the leaf = balanza castaña,folla
difference = igual -
even number = saúda dedos2
how many chestnuts = sinala castaña
number line = camiña pegada
share equally = parella:dá castaña
total = saúda dedos5
"two, four, six, eight" = salta dedos4
"if i take one away, there are four" = saúda dedos4
odd = saúda dedos3
three plus two makes five = dous_pulgares dedos5
let's find out = palmas lupa
roasting time = sinala reloxo,lume
write down = escribe papel
compare results = igual papel
curious mind = visera lupa
hypothesis = cabeza pensamento
scientific = cabeza lentes
"the warmer it gets, the faster it cooks" = palmas lume
what do you think will happen = cabeza pensamento
harvest time = agacha cesta
shake the tree gently = colle arbore
"first we pick, then we sort, then we share" = ofrece cesta
how many crates did we fill = sinala caixa
plentiful = abre cesta
ripest = colle froita
seasonal = sinala calendario
can you see the plough = sinala_arriba constelacion
stars are further away than the moon = sinala_arriba estrelas,lua
"ten, nine, eight... blast off" = salta foguete
weightless = baila foguete
last week = sinala_atras calendario
next month = sinala calendario
one more sleep = saúda lua
plan ahead = sinala calendario,adiante
shortest day = mans_peito sol
today = sinala_abaixo calendario
tomorrow = sinala adiante,sol
yesterday = sinala_atras atras
how many days until the party = sinala calendario
solstice = abre sol
what day is it today = sinala calendario
"yesterday was monday, today is tuesday" = sinala_atras calendario
happy holidays = grupo:saúda sol
tradition = grupo:roda corazon
glittering = dedos brillos
handwritten = escribe papel
joyous = salta estrelas
make a resolution = peito libro
next year i will read more books = ofrece libro
"three, two, one, happy new year" = salta estrelas
traditional = baila notas
"first, then, finally" = saúda dedos3
imagine long ago = cabeza pensamento pechados
"long, long ago" = sinala_atras atras
tell in order = saúda dedos3
visit = camiña casa
what happened next = sinala adiante
famous = sinala estrelas
historic = tende pedra
hold up one finger for first = saúda dedos1
remember the past = sinala_atras atras
symbol = sinala circulo
this tree is older than our grandparents = sinala arbore
modern = estira casa
"in the past, people travelled by boat" = rema barco
"the town was small, but now it is big" = abre casa
was the town always big = encolle casa
first-ever = saúda dedos1
great-grandparents = sinala_atras foto
life story = devagar adiante
share memories = parella:fala foto
childhood = agacha foto
how old are you = saúda dedos4
i'm five and a half = dous_pulgares dedos5
my grandma is older than my mum = sinala foto
oldest = sinala_arriba foto
younger = agacha foto
act it out = baila libro
happy ending = parella:abrazo libro
surprise ending = encolle libro sorpresa
and then what happened = sinala libro,adiante
ending = ofrece libro
exciting = encolle estrelas sorpresa
"first the hero was lost, then she found her way home" = camiña casa
how does the story begin = saúda libro
imaginary = dedos variña
invent = cabeza lampada
plot twist = baila libro sorpresa
retell = saúda libro
setting = abre casa
they lived happily ever after = parella:abrazo casa
cat and hat rhyme = cabeza notas
find a rhyme = palmas notas
freeze on command = quieto bandeira
rhyme card = colle tarxeta
bee rhymes with tree = abre abella,arbore
poem = peito papel
poetic = devagar notas
recite = peito ondas
rhyming = palmas notas
verse = palmas papel
"when i say freeze, don't move" = quieto -
actor's line = boca claqueta
clear voice = boca ondas
"cut! once more, please" = colle claqueta
direct = sinala claqueta
off-stage = agacha cortina
say your line = boca cortina
scene = abre cortina
stage directions = abre adiante
take turns directing = parella:dá claqueta
well-rehearsed = pulgar claqueta
cue = sinala claqueta
props = ofrece coroa
out of tune = boca notas aceda
sing in tune = boca notas
sing softer = boca sen_son
"softer, please" = devagar sen_son
chorus = grupo:canta -
"everybody, sing the chorus" = grupo:canta -
"first the solo, then the choir" = boca notas
harmonious = grupo:canta corazon
harmony = palmas notas
loudest = boca ondas
melody = devagar notas
"when the conductor stops, we stop" = quieto notas
silly story = encolle libro
strongest house = forte casa
change the ending = ofrece libro,atras
"little pig, let me in" = tende porta
swap roles = parella:troca titere
the brick house is stronger than the straw house = forte casa
what if the wolf was kind = cabeza pensamento
continue = camiña adiante
regular = agacha tambor
what comes next = sinala forma
"clap, stamp, clap, stamp, what comes next" = palmas forma
predict what's next = sinala adiante
repeating = palmas atras
spot the mistake = sinala lupa
the pattern repeats again and again = sinala circulo
reflection game = parella:copia -
"if you fold it, both halves match" = palmas metade
is it the same on both sides = igual metade
mirrored = parella:copia espello
sort by number = agacha escaleira
countless = dedos estrelas
how many petals does it have = sinala flor
natural = tende folla_verde
pastel = devagar flor
turn it around and try again = colle pezas
vivid = encolle flor sorpresa
which piece goes here = sinala pezas
clean and clear = devagar mar
give a thumbs up = pulgar -
precious sea = mans_peito mar
every piece counts = saúda dedos1
let's clean the beach = colle bolsa
thumbs up for a clean sea = pulgar mar
volunteer = man_arriba corazon
take only photos = colle camara
take photos = colle camara
seagrass is a home for little fish = sinala_abaixo alga,peixe
"most crabs walk sideways, but the spider crab walks forwards" = camiña cangrexo
what lives in the seagrass = sinala_abaixo alga
every little thing helps = tende pinga
share toys = parella:dá oso
how can we help the planet = encolle planeta
renewable = sinala circulo,sol
sustainable = balanza planeta
turn off the light when you leave = tende interruptor
walking is better than driving for short trips = camiña camino
social = grupo:saúda golfiño
whistle sound = boca ondas
communicate = parella:fala golfiño
intelligent = cabeza golfiño
sleek = tende golfiño
mood = sinala caras
name a feeling = sinala caras
show you care = parella:abrazo corazon
breathe calmly = mans_peito vento pechados
calmer = mans_peito nube pechados
satisfied = mans_peito sol
emotion = peito caras
hopeful = sinala_arriba sol
how are you feeling today = sinala termometro
let's breathe together = grupo:roda vento
overwhelmed = cabeza nube seria
talk it through = parella:fala -
"when i feel angry, i breathe slowly" = punos vento seria
calm and clear = boca sen_son
calm voice = boca sen_son
different opinions = parella:fala pensamento
fair solution = igual balanza
i see it differently = encolle pensamento
make up = parella:man corazon
open hands to agree = abre -
open-minded = cabeza brillos
point of view = visera lupa
see both sides = igual metade
take turns talking = colle pau
disagree kindly = parella:fala -
disagreement = parella:fala -
feelings words = peito caras
let's find a fair solution = parella:man balanza
understanding = parella:ombro -
we can both be right = parella:man estrelas
"you think this, but i think that" = parella:fala pensamento
give a compliment = parella:fala estrelas
good deed = pulgar corazon
helping hand = tende corazon
include someone = grupo:roda -
notice feelings = sinala caras
put yourself in their shoes = parella:troca zapato
shake hands kindly = parella:man corazon
smile of thanks = parella:fala corazon
compassionate = mans_peito corazon
compliment = boca estrelas
do you want to play with us = grupo:roda pelota
empathy = parella:ombro corazon
gentle-hearted = mans_peito corazon
how would you feel if = peito caras
kind words make people smile = boca corazon
kindest = abre corazon
welcoming = abre casa
you're a great friend = pulgar corazon
thank-you note = ofrece tarxeta
hobby = colle pelota
relaxing = sentado sol pechados
thank you for helping me = mans_peito corazon
useful helper = ofrece caixa
what do you do to feel calm = mans_peito nube pechados
write a thank-you note = escribe tarxeta
best moment = saúda estrelas
farewell party = baila agasallo
first day = saúda mochila
five years = saúda dedos5
grown so much = estira arriba
look back on = sinala_atras foto
thank the teachers = peito corazon
do you remember our first day = saúda mochila
happiest = salta estrelas
nostalgic = sinala_atras foto
unforgettable = mans_peito estrelas
we have grown so much in five years = estira arriba
"when i was two, i couldn't write my name, but now i can" = escribe escritura
bigger school = abre casa
independent learner = ofrece libro
stand tall and proud = estira estrelas
timetable board = sinala reloxo
can you write your name = escribe escritura
eager = salta mochila
i'm ready for primary = arriba mochila
letters and numbers = escribe papel
line up at the bell = grupo:fila campá
next year i will learn to read books by myself = ofrece libro
ready for primary = pulgar mochila
try your best = punos estrelas
"when the bell rings, we line up" = grupo:fila campá
write your name = escribe escritura
"congratulations, class" = palmas diploma
family audience = grupo:saúda corazon
accomplished = arriba diploma
shout for joy = arriba ondas
emotional = mans_peito corazon
"first we sing, then we get our certificates, and finally we celebrate" = grupo:canta diploma
"hip, hip, hooray" = arriba estrelas
unstoppable = corre velocidade
we did it together = grupo:arriba diploma
keep in touch = boca telefono
see you in primary = grupo:saúda mochila
adventurous = camiña mapa
carefree = salta sol
send me a postcard = escribe tarxeta
where will you go this summer = sinala mapa
""")
