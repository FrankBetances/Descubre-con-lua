#!/usr/bin/env python3
"""Láminas dos contos soltos do banco: 052, 054, 057, 058, 059 e 060 (36 debuxos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de
from debuxos_02_c import adulta as _adulta0, cuarto

def adulta(asp, x, chan_y, alto, ba=None, bd=None, **kw):
    e = alto / 130
    hx, hy = kw["cadeira"] if kw.get("cadeira") else (x, chan_y - 52 * e)
    sx, sy = hx + kw.get("inclina", 0), hy - 46 * e
    if ba is None:
        ba = ((sx - 15 * e, sy + 28 * e), (sx - 17 * e, sy + 48 * e))
    if bd is None:
        bd = ((sx + 15 * e, sy + 28 * e), (sx + 17 * e, sy + 48 * e))
    return _adulta0(asp, x, chan_y, alto, ba, bd, **kw)


# ------------------------------------------------------------ personaxes
BRAIS052 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
UXIA052 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#1f1a1a", roupa="#f472b6", pantalon="#475569", zapatos="#3f2b1e")
MESTRA052 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#4a2c1a", roupa="#10b981", falda="#334155", zapatos="#3f2b1e")

NENO054 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#22c55e", pantalon="#22c55e", zapatos="#3f2b1e")
MAMA054 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#5c3824", roupa=BRANCO, falda="#334155", zapatos="#3f2b1e")

UXIA057 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#2c211b", roupa="#f8fafc", peto="#2563eb", pantalon="#2563eb", zapatos="#3f2b1e")
PAPA057 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")

BRAIS058 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#38bdf8", pantalon="#334155", curtas=True, zapatos="#f6c39a")
BRAIS058_P = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#93c5fd", raias="#eff6ff", pantalon="#93c5fd", zapatos="#f6c39a")
AVOA058 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", bufanda="#2563eb", roupa="#a855f7", falda="#334155", zapatos="#3f2b1e")

ANTIA059 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#5c3824", roupa="#facc15", abrigo=True, pantalon="#334155", zapatos="#3f2b1e")
MAMA059 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#ef4444", pantalon="#334155", zapatos="#3f2b1e")
AVO059 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#cbd5e1", gorro="#1d4ed8", roupa="#1e3a8a", pantalon="#334155", zapatos="#0f172a")

BRAIS060 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
ANTIA060 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#5c3824", roupa="#f472b6", pantalon="#475569", zapatos="#3f2b1e")
MARTINO060 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#22c55e", pantalon="#334155", zapatos="#3f2b1e")
SABELA060 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#e8bd55", roupa="#facc15", pantalon="#334155", zapatos="#3f2b1e")
MESTRA060 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#cbd5e1", roupa="#a855f7", falda="#334155", zapatos="#3f2b1e")


def c34(asp, x, chan_y, alto=54, **kw):
    return persoa(x, chan_y, alto, tipo="crianza", **dict(asp, **kw))


# ------------------------------------------------------------ axudas propias
def meco(x=114, chan_y=94, cenoria=True):
    f = [ruta(f"M{x} {chan_y} L{x} {chan_y - 46}", s="#78350f", sw=3.6),
         rrect(x - 14, chan_y - 44, 28, 28, 3, f="#b45309", s=LIÑA, sw=1.2),
         ruta(f"M{x - 22} {chan_y - 34} L{x + 22} {chan_y - 34}", s="#d97706", sw=4.0),
         elipse(x, chan_y - 36, 3.5, 3.5, f="#78350f", s=LIÑA, sw=.8),
         elipse(x, chan_y - 26, 3.5, 3.5, f="#78350f", s=LIÑA, sw=.8),
         elipse(x, chan_y - 54, 10, 10, f="#fde68a", s=LIÑA, sw=1.1),
         elipse(x - 3.5, chan_y - 56, 1.4, 1.4, f=NEGRO), elipse(x + 3.5, chan_y - 56, 1.4, 1.4, f=NEGRO),
         elipse(x, chan_y - 63, 14, 3.5, f="#78350f", s=LIÑA, sw=.9),
         rrect(x - 8, chan_y - 72, 16, 10, 1, f="#78350f", s=LIÑA, sw=.9)]
    if cenoria:
        f.append(poli([(x, chan_y - 54), (x - 12, chan_y - 50), (x, chan_y - 49)], f="#f97316", s=LIÑA, sw=.7))
    return f


def zuca_abella(cx, cy, e=1.0, polen=False):
    f = [elipse(cx - 2 * e, cy - 5 * e, 4.5 * e, 3 * e, f="#e0f2fe", s=LIÑA, sw=.7),
         elipse(cx + 3 * e, cy - 5 * e, 4.5 * e, 3 * e, f="#e0f2fe", s=LIÑA, sw=.7),
         elipse(cx, cy, 8 * e, 5.5 * e, f="#facc15", s=LIÑA, sw=1.0),
         ruta(f"M{cx - 3 * e} {cy - 5 * e} L{cx - 3 * e} {cy + 5 * e} M{cx + 2 * e} {cy - 5 * e} L{cx + 2 * e} {cy + 5 * e}", s=NEGRO, sw=2.0 * e),
         elipse(cx - 5.5 * e, cy - 1 * e, 1.1 * e, 1.1 * e, f=NEGRO),
         poli([(cx - 4 * e, cy - 7 * e), (cx - 1 * e, cy - 5 * e), (cx - 4 * e, cy - 3 * e)], f="#f472b6"),
         elipse(cx - 3 * e, cy + 5.5 * e, 1.4 * e, 1.8 * e, f="#facc15" if polen else "#1f2937"),
         elipse(cx + 2 * e, cy + 5.5 * e, 1.4 * e, 1.8 * e, f="#facc15" if polen else "#1f2937")]
    return f


def margarida(cx, cy, r=6, mancha=False):
    import math
    f = [ruta(f"M{cx} {cy + r} L{cx} {cy + r + 10}", s="#16a34a", sw=1.8)]
    for i in range(6):
        a = i * math.pi / 3
        f.append(elipse(cx + math.cos(a) * r, cy + math.sin(a) * r, r * .55, r * .42, f=BRANCO, s=LIÑA, sw=.6))
    f.append(elipse(cx, cy, r * .45, r * .45, f="#facc15", s=LIÑA, sw=.6))
    if mancha:
        f.append(elipse(cx + r * .9, cy - r * .3, 2.2, 1.8, f="#facc15", s="#b45309", sw=.5))
    return f


def leituga(cx, cy, mustia=False):
    c = "#a3e635" if mustia else "#22c55e"
    h = 4 if mustia else 7
    return [elipse(cx, cy, 8, h, f=c, s="#15803d", sw=.9), elipse(cx - 4, cy + 1, 5, h * .7, f=c), elipse(cx + 4, cy + 1, 5, h * .7, f=c)]


def lanterna(x, y, ang=0, luz=True):
    f = [rrect(x, y, 12, 6, 1.5, f="#1f2937", s=LIÑA, sw=.9), rrect(x + 11, y - 1, 4, 8, .8, f="#facc15", s=LIÑA, sw=.7)]
    if luz:
        f.append(poli([(x + 15, y), (x + 48, y - 14), (x + 48, y + 20)], f="#fef08a"))
    return xiro_formas(f, ang, x + 6, y + 3) if ang else f


# ============================================================ 052 · Sin reír
def b052_1():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b") + meco(120, 94)
    f += c34(BRAIS052, 42, 94, 54, boca="o", man_e=(28, 44), man_d=(56, 62))
    f += c34(UXIA052, 80, 94, 52, boca="aberta", man_e=(68, 48))
    return f


def b052_2():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b") + meco(128, 94)
    f += c34(BRAIS052, 46, 94, 54, boca="aberta")
    f += c34(UXIA052, 88, 94, 54, boca="aberta")
    cx, cy, e = cabeza_de(88, 94, 54)
    f += [elipse(cx + 1, cy + 5, 2.5, 2.2, f="#f472b6", s=LIÑA, sw=.6)]
    return f


def b052_3():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    f += c34(BRAIS052, 62, 94, 56, boca="recta", man_d=(64, 54))
    f += [elipse(74, 52, 5, 3.5, f=BRANCO, s="#94a3b8", sw=.8), elipse(80, 50, 3.5, 2.5, f=BRANCO)]
    f += c34(UXIA052, 118, 94, 54, boca="o")
    return f


def b052_4():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b") + meco(116, 94)
    f += [elipse(116, 58, 5, 5, f=None, s="#ef4444", sw=1.4)]
    f += c34(BRAIS052, 62, 94, 54, boca="recta", mira=(1, 0))
    f += c34(UXIA052, 26, 94, 52, boca="aberta", man_e=(18, 42))
    return f


def b052_5():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b") + meco(112, 94)
    f += c34(BRAIS052, 64, 94, 54, boca="recta")
    f += adulta(MESTRA052, 28, 94, 82, boca="sorriso", bd=((42, 54), (48, 50)))
    f += [rrect(46, 42, 6, 12, 1, f="#fde68a", s=LIÑA, sw=.8)]
    return f


def b052_6():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b") + meco(122, 94, cenoria=False)
    f += [poli([(82, 92), (96, 89), (96, 95)], f="#f97316", s=LIÑA, sw=.9)]
    f += c34(BRAIS052, 42, 94, 54, boca="aberta")
    f += c34(UXIA052, 74, 94, 52, boca="aberta")
    f += adulta(MESTRA052, 14, 94, 82, boca="aberta")
    return f


# ============================================================ 054 · El camino amarillo
def b054_1():
    f = fondo("#bae6fd") + chao(66, "#4ade80", "#16a34a")
    for fx, fy in [(30, 74), (62, 82), (96, 72), (128, 80), (48, 58)]:
        f += margarida(fx, fy, 6.5)
    f += zuca_abella(80, 48, 1.35)
    return f


def b054_2():
    f = fondo("#bae6fd") + chao(66, "#4ade80", "#16a34a")
    f += margarida(42, 78, 7) + margarida(88, 76, 8.5, mancha=True) + margarida(128, 80, 7)
    f += zuca_abella(78, 44, 1.3)
    return f


def b054_3():
    f = fondo("#bae6fd") + chao(64, "#4ade80", "#16a34a") + margarida(80, 76, 15, mancha=True)
    f += zuca_abella(80, 48, 1.9, polen=True)
    return f


def b054_4():
    f = fondo("#bae6fd") + chao(66, "#4ade80", "#16a34a")
    for i, fx in enumerate([22, 44, 66, 88, 110]):
        f += margarida(fx, 78 - (i % 2) * 5, 5.5, mancha=True)
    f += [elipse(138, 66, 13, 13, f="#f472b6", s=LIÑA, sw=1.1), elipse(138, 66, 5.5, 5.5, f="#facc15")]
    f += zuca_abella(78, 36, 1.2, polen=True)
    return f


def b054_5():
    f = fondo("#bae6fd") + chao(66, "#4ade80", "#16a34a")
    f += [elipse(98, 72, 13, 12, f="#f472b6", s=LIÑA, sw=1.1), elipse(98, 72, 5.5, 5.5, f="#facc15")]
    f += c34(NENO054, 58, 94, 54, boca="sorriso")
    cx, cy, e = cabeza_de(58, 94, 54)
    f.append(elipse(cx + 1, cy + 2, 3.0, 2.5, f="#facc15", s="#b45309", sw=.6))
    f += zuca_abella(122, 38, 1.15)
    return f


def b054_6():
    f = fondo("#bae6fd") + chao(66, "#4ade80", "#16a34a")
    f += adulta(MAMA054, 92, 94, 84, boca="aberta")
    cx, cy, e = cabeza_de(92, 94, 84)
    f.append(elipse(cx - 5, cy + 2, 2.8, 2.4, f="#facc15", s="#b45309", sw=.6))
    f += c34(NENO054, 62, 94, 52, boca="sorriso")
    f += zuca_abella(132, 34, 1.0)
    return f


# ============================================================ 057 · La pompa gorda
def b057_1():
    f = cuarto("#bae6fd", "#cbd5e1", "#64748b", y=70)
    f += c34(UXIA057, 46, 94, 54, boca="o", man_d=(62, 48))
    f += [elipse(66, 46, 4, 6, f=None, s="#ef4444", sw=1.6)]
    for bx, by, r in [(78, 42, 2.5), (86, 36, 3), (92, 48, 2.2), (82, 54, 2.8), (98, 40, 2.6), (104, 50, 2.4)]:
        f.append(elipse(bx, by, r, r, f="#e0f2fe", s="#38bdf8", sw=.8))
    f += adulta(PAPA057, 130, 94, 84, boca="sorriso")
    return f


def b057_2():
    f = cuarto("#bae6fd", "#cbd5e1", "#64748b", y=70)
    f += c34(UXIA057, 48, 94, 54, boca="o", man_d=(64, 48))
    f += [elipse(68, 46, 4, 6, f=None, s="#ef4444", sw=1.6)]
    f += liñas("M74 44 L98 40 M76 50 L102 48", "#38bdf8", 1.5)
    f += adulta(PAPA057, 118, 94, 84, boca="sorriso")
    cx, cy, e = cabeza_de(118, 94, 84)
    f.append(elipse(cx - 2, cy + 1, 4.2, 3.2, f=BRANCO, s="#94a3b8", sw=.7))
    return f


def b057_3():
    f = cuarto("#bae6fd", "#cbd5e1", "#64748b", y=70)
    f += c34(UXIA057, 48, 94, 56, boca="o", man_d=(66, 52))
    f += [elipse(70, 50, 4, 6, f=None, s="#ef4444", sw=1.6),
          elipse(96, 46, 18, 18, f="#e0f2fe", s="#38bdf8", sw=1.4),
          elipse(90, 38, 4, 3, f=BRANCO)]
    return f


def b057_4():
    f = cuarto("#bae6fd", "#cbd5e1", "#64748b", y=70)
    f += c34(UXIA057, 40, 94, 56, boca="o", man_d=(58, 52))
    f += [elipse(62, 50, 4, 6, f=None, s="#ef4444", sw=1.6),
          elipse(104, 46, 26, 26, f="#e0f2fe", s="#a855f7", sw=1.6),
          elipse(96, 32, 6, 4, f=BRANCO)]
    return f


def b057_5():
    f = cuarto("#bae6fd", "#cbd5e1", "#64748b", y=70)
    f += c34(UXIA057, 56, 90, 54, boca="aberta", ollos="pechados", man_d=(74, 36))
    for gx, gy in [(76, 26), (86, 34), (68, 38), (82, 46), (92, 24)]:
        f.append(elipse(gx, gy, 2.2, 2.2, f="#38bdf8"))
    f += lua_icona(124, 94, 24, pose="de_pe", espello=True)
    return f


def b057_6():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(80, 95, 92, 22)
    f += c34(UXIA057, 42, 95, 54, boca="o")
    f += [elipse(56, 70, 10, 4, f=BRANCO, s=LIÑA, sw=.9), elipse(104, 70, 10, 4, f=BRANCO, s=LIÑA, sw=.9)]
    f += adulta(PAPA057, 118, 95, 84, boca="o")
    for fy in [56, 62, 68]:
        f.append(ruta(f"M{112 + (fy % 5)} {fy} Q118 {fy + 3} 124 {fy - 1}", s="#facc15", sw=1.8))
    return f


# ============================================================ 058 · La lluvia en los cubos
def b058_1():
    f = fondo("#94a3b8") + chao(70, "#cbd5e1", "#64748b") + leituga(110, 86) + leituga(128, 86)
    f += liñas("M26 16 L22 28 M56 20 L52 32 M96 14 L92 26 M130 22 L126 34", "#38bdf8", 1.6)
    f += c34(BRAIS058, 62, 94, 54, boca="aberta", man_e=(48, 48), man_d=(76, 48))
    f += adulta(AVOA058, 22, 78, 72, boca="sorriso")
    return f


def b058_2():
    f = fondo("#bae6fd") + chao(70, "#fde68a", "#b45309")
    f += leituga(108, 86, mustia=True) + leituga(128, 86, mustia=True)
    f += c34(BRAIS058, 56, 94, 54, boca="aberta")
    return f


def b058_3():
    f = fondo("#bae6fd") + chao(70, "#fde68a", "#b45309")
    f += c34(BRAIS058, 54, 94, 54, boca="sorriso", sombreiro="#fde047")
    f += lua_icona(120, 94, 24, pose="sentada", espello=True)
    return f


def b058_4():
    f = cuarto("#1e293b", "#475569", "#334155", y=68)
    f += [rrect(92, 18, 48, 42, 2, f="#334155", s=LIÑA, sw=2.0)]
    f += liñas("M102 22 L98 36 M118 24 L114 40 M132 22 L128 38 M108 42 L104 54", "#38bdf8", 1.6)
    f += [rrect(16, 62, 68, 32, 3, f="#60a5fa", s=LIÑA, sw=1.3)]
    f += c34(BRAIS058_P, 48, 82, 52, boca="o", ollos="grandes")
    return f


def b058_5():
    f = fondo("#94a3b8") + chao(70, "#cbd5e1", "#64748b") + [rrect(24, 16, 112, 8, 1, f="#64748b", s=LIÑA, sw=1.0)]
    for cx, cor in [(48, "#ef4444"), (80, "#3b82f6"), (112, "#facc15")]:
        f += [rrect(cx - 10, 72, 20, 20, 2, f=cor, s=LIÑA, sw=1.1), elipse(cx, 72, 10, 3, f="#38bdf8")]
    f += c34(BRAIS058, 22, 94, 52, boca="sorriso")
    f += adulta(AVOA058, 140, 94, 80, boca="sorriso")
    return f


def b058_6():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a") + leituga(104, 86) + leituga(124, 86)
    f += c34(BRAIS058, 56, 94, 54, boca="aberta")
    cx, cy, e = cabeza_de(56, 94, 54)
    f.append(rrect(cx - 10, cy - 16, 20, 14, 2, f="#ef4444", s=LIÑA, sw=1.1))
    f += adulta(AVOA058, 142, 94, 78, boca="aberta")
    return f


# ============================================================ 059 · Luces en la niebla
def peirao_059():
    return fondo("#cbd5e1") + [rrect(0, 56, 160, 24, 0, f="#64748b"), rrect(0, 74, 160, 26, 0, f="#94a3b8"),
                               rrect(0, 58, 160, 4, .4, f="#475569"),
                               rrect(112, 46, 36, 12, 3, f="#e2e8f0", s="#94a3b8", sw=.9)]


def b059_1():
    f = peirao_059()
    f += adulta(MAMA059, 28, 94, 84, boca="sorriso", bd=((40, 58), (48, 62)))
    f += c34(ANTIA059, 58, 94, 54, boca="sorriso", man_e=(48, 62), man_d=(72, 54)) + lanterna(72, 50, -8)
    return f


def b059_2():
    f = peirao_059() + c34(ANTIA059, 48, 94, 54, boca="aberta", man_d=(68, 42)) + lanterna(68, 38, -20)
    return f


def b059_3():
    f = peirao_059()
    f += c34(ANTIA059, 34, 94, 54, boca="recta", man_d=(48, 54)) + lanterna(48, 50)
    f += adulta(MAMA059, 92, 94, 82, boca="recta", bd=((106, 54), (114, 54))) + lanterna(114, 50, luz=False)
    f += [elipse(138, 54, 10, 10, f="#fef08a")]
    return f


def b059_4():
    f = peirao_059() + [elipse(88, 58, 22, 22, f="#fef08a")]
    for lx, ly in [(58, 68), (66, 62), (74, 68), (66, 74)]:
        f += lanterna(lx, ly, luz=False)
    f += c34(ANTIA059, 32, 94, 54, boca="aberta", man_d=(54, 64))
    return f


def b059_5():
    f = fondo("#bae6fd") + [rrect(0, 54, 160, 24, 0, f="#0284c7"), rrect(0, 74, 160, 26, 0, f="#94a3b8"),
                            rrect(94, 48, 48, 16, 4, f=BRANCO, s=LIÑA, sw=1.2)]
    f += adulta(AVO059, 118, 54, 52, boca="aberta", ba=((106, 36), (100, 26)))
    f += liñas("M88 46 L76 42 M88 52 L74 52", "#ef4444", 1.5)
    f += adulta(MAMA059, 28, 94, 84, boca="aberta", bd=((42, 58), (50, 62)))
    f += c34(ANTIA059, 60, 86, 54, boca="aberta", man_e=(50, 62))
    return f


def b059_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [elipse(118, 36, 18, 14, f="#475569"), elipse(110, 24, 4, 8, f="#475569"), poli([(130, 32), (144, 38), (132, 46)], f="#475569")]
    for ly in [54, 62, 70]:
        f += lanterna(36, ly, luz=False)
    f += c34(ANTIA059, 22, 95, 54, boca="aberta")
    f += adulta(AVO059, 76, 95, 84, boca="aberta")
    f += lua_icona(128, 95, 24, pose="de_pe", espello=True)
    return f


# ============================================================ 060 · Cada uno el suyo
def b060_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [ruta("M10 12 Q80 28 150 12", s="#ef4444", sw=2.0)]
    f += c34(BRAIS060, 48, 95, 54, boca="aberta", man_e=(32, 52), man_d=(68, 52))
    f += c34(ANTIA060, 114, 95, 54, boca="o", inclina=-8)
    return f


def b060_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += c34(BRAIS060, 56, 95, 54, boca="sorriso", man_d=(80, 44))
    f += c34(ANTIA060, 104, 95, 54, boca="sorriso", man_e=(80, 44))
    f += liñas("M74 36 L70 30 M86 36 L90 30", "#f59e0b", 1.5)
    return f


def b060_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += c34(MARTINO060, 38, 95, 54, boca="sorriso", inclina=22)
    f += c34(BRAIS060, 82, 95, 54, boca="sorriso", inclina=16)
    f += c34(SABELA060, 126, 95, 54, boca="aberta", man_e=(126, 54), man_d=(126, 54))
    return f


def b060_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += c34(BRAIS060, 34, 95, 54, boca="sorriso", man_d=(58, 28))
    f += c34(ANTIA060, 80, 95, 54, boca="sorriso", man_e=(58, 28), man_d=(102, 28))
    f += c34(SABELA060, 126, 95, 54, boca="sorriso", man_e=(102, 28))
    f += c34(MARTINO060, 80, 95, 44, boca="sorriso", inclina=18)
    return f


def b060_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += adulta(MESTRA060, 80, 95, 84, boca="o")
    cx, cy, e = cabeza_de(80, 95, 84)
    f += liñas(f"M{cx - 14} {cy} L{cx - 18} {cy - 4} M{cx + 14} {cy} L{cx + 18} {cy - 4}", "#ef4444", 1.5)
    f += c34(BRAIS060, 32, 95, 52, boca="o")
    f += c34(ANTIA060, 128, 95, 52, boca="o")
    return f


def b060_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    for px, cor in [(28, "#f97316"), (46, "#22c55e"), (64, "#3b82f6"), (82, "#facc15"), (100, "#a855f7"), (118, "#38bdf8")]:
        f += c34(dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa=cor, pantalon="#334155", zapatos="#3f2b1e"), px, 95, 52, boca="aberta")
    f += c34(ANTIA060, 142, 95, 52, boca="sorriso", man_e=(130, 50))
    return f


ESCENAS = {
    "conto_052_a_chifla_do_meco_que_1": (b052_1, "meco de palla"),
    "conto_052_a_chifla_do_meco_que_2": (b052_2, "ollos bizcos"),
    "conto_052_a_chifla_do_meco_que_3": (b052_3, "risa polo nariz"),
    "conto_052_a_chifla_do_meco_que_4": (b052_4, "mira o botón"),
    "conto_052_a_chifla_do_meco_que_5": (b052_5, "empate"),
    "conto_052_a_chifla_do_meco_que_6": (b052_6, "cenoria no chan"),
    "conto_054_a_abella_que_non_ti_1": (b054_1, "abella zuca"),
    "conto_054_a_abella_que_non_ti_2": (b054_2, "mancha amarela"),
    "conto_054_a_abella_que_non_ti_3": (b054_3, "pole nas patas"),
    "conto_054_a_abella_que_non_ti_4": (b054_4, "cinco margaridas"),
    "conto_054_a_abella_que_non_ti_5": (b054_5, "nariz amarela"),
    "conto_054_a_abella_que_non_ti_6": (b054_6, "bico con pole"),
    "conto_057_as_burbullas_que_que_1": (b057_1, "burbullas pequenas"),
    "conto_057_as_burbullas_que_que_2": (b057_2, "xabón no nariz"),
    "conto_057_as_burbullas_que_que_3": (b057_3, "sospiro burbulla"),
    "conto_057_as_burbullas_que_que_4": (b057_4, "burbulla xigante"),
    "conto_057_as_burbullas_que_que_5": (b057_5, "estoura pompa"),
    "conto_057_as_burbullas_que_que_6": (b057_6, "fideos na camisa"),
    "conto_058_a_danza_da_chuvia_do_1": (b058_1, "baile descalzo"),
    "conto_058_a_danza_da_chuvia_do_2": (b058_2, "leitugas con sede"),
    "conto_058_a_danza_da_chuvia_do_3": (b058_3, "baile cara atrás"),
    "conto_058_a_danza_da_chuvia_do_4": (b058_4, "chuvia na ventá"),
    "conto_058_a_danza_da_chuvia_do_5": (b058_5, "tres caldeiros"),
    "conto_058_a_danza_da_chuvia_do_6": (b058_6, "caldeiro na cabeza"),
    "conto_059_o_vello_faro_que_alu_1": (b059_1, "barca na néboa"),
    "conto_059_o_vello_faro_que_alu_2": (b059_2, "unha lanterna"),
    "conto_059_o_vello_faro_que_alu_3": (b059_3, "dúas lanternas"),
    "conto_059_o_vello_faro_que_alu_4": (b059_4, "lanternas xuntas"),
    "conto_059_o_vello_faro_que_alu_5": (b059_5, "bocina da barca"),
    "conto_059_o_vello_faro_que_alu_6": (b059_6, "sombra de can"),
    "conto_060_o_gran_abrazo_do_fin_1": (b060_1, "brazos abertos"),
    "conto_060_o_gran_abrazo_do_fin_2": (b060_2, "chocar a man"),
    "conto_060_o_gran_abrazo_do_fin_3": (b060_3, "saúdos distintos"),
    "conto_060_o_gran_abrazo_do_fin_4": (b060_4, "ponte de mans"),
    "conto_060_o_gran_abrazo_do_fin_5": (b060_5, "mover orellas"),
    "conto_060_o_gran_abrazo_do_fin_6": (b060_6, "abrazo de seis"),
}
