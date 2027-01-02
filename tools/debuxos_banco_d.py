#!/usr/bin/env python3
"""Láminas dos contos soltos do banco: 062, 064, 066, 069, 077 e 080 (42 debuxos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de
from debuxos_02_c import adulta as _adulta0, franxa, cuarto
from debuxos_23_a import bigote
from debuxos_45_a import cr4, cr4_s, lua_pano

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
MARTINO062 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
IRIA062 = dict(pel="#f6c39a", pelo="cola", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#475569", zapatos="#3f2b1e")
AVOA062 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#cbd5e1", roupa="#16a34a", abrigo=True, pantalon="#334155", zapatos="#3f2b1e")

BRAIS066 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#5c3824", roupa="#38bdf8", puntos="#facc15", pantalon="#38bdf8", zapatos="#f6c39a")
PAPA066 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#94a3b8", pantalon="#334155", zapatos="#3f2b1e")
VECINO066 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#cbd5e1", roupa="#60a5fa", raias=BRANCO, pantalon="#60a5fa", zapatos="#3f2b1e")

SARA069 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#e8bd55", roupa="#facc15", pantalon="#334155", zapatos="#3f2b1e")
AVOA069 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", sombreiro="#fde68a", roupa="#a855f7", falda="#334155", zapatos="#3f2b1e")
TIO069 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", gorro="#2563eb", roupa="#ef4444", pantalon="#334155", zapatos="#3f2b1e")
AVO069 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#cbd5e1", gorro="#1f2937", roupa="#64748b", pantalon="#334155", zapatos="#3f2b1e")

XIANA077 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#5c3824", roupa="#38bdf8", chaleco="#f97316", pantalon="#334155", zapatos="#3f2b1e")
AVOA077 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", gorro="#1d4ed8", roupa="#1e3a8a", pantalon="#334155", zapatos="#0f172a")

ANTIA080 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#f97316", vestido=True, zapatos="#3f2b1e")
MAMA080 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e")
SENORA080 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", bufanda="#16a34a", roupa="#a855f7", falda="#475569", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def leon(x, y, e=1.0, lingua=False, senta=False):
    f = [elipse(x, y, 12 * e, 7 * e, f="#f59e0b", s=LIÑA, sw=1.0),
         elipse(x + 11 * e, y - 5 * e, 8 * e, 8 * e, f="#c2410c", s=LIÑA, sw=1.0),
         elipse(x + 11 * e, y - 5 * e, 5.5 * e, 5.5 * e, f="#fbbf24", s=LIÑA, sw=.8),
         elipse(x + 9.5 * e, y - 6 * e, 1 * e, 1 * e, f=NEGRO), elipse(x + 13 * e, y - 6 * e, 1 * e, 1 * e, f=NEGRO),
         elipse(x + 11.2 * e, y - 4 * e, 1.3 * e, 1 * e, f="#78350f"),
         ruta(f"M{x - 10 * e} {y} Q{x - 20 * e} {y + 2 * e} {x - 24 * e} {y - 3 * e}", s="#f59e0b", sw=2.4 * e),
         elipse(x - 24 * e, y - 3 * e, 2.5 * e, 2.5 * e, f="#c2410c")]
    if lingua:
        f.append(elipse(x + 11.5 * e, y - 1 * e, 2 * e, 1.4 * e, f="#f472b6"))
    if not senta:
        f += [rrect(x - 8 * e, y + 4 * e, 3 * e, 7 * e, .6, f="#f59e0b", s=LIÑA, sw=.7),
              rrect(x + 4 * e, y + 4 * e, 3 * e, 7 * e, .6, f="#f59e0b", s=LIÑA, sw=.7)]
    return f


def cebra(x, y, e=.8):
    return [elipse(x, y, 9 * e, 5.5 * e, f=BRANCO, s=LIÑA, sw=.9),
            ruta(f"M{x - 4 * e} {y - 5 * e} L{x - 4 * e} {y + 5 * e} M{x} {y - 5 * e} L{x} {y + 5 * e} M{x + 4 * e} {y - 5 * e} L{x + 4 * e} {y + 5 * e}", s=NEGRO, sw=1.4 * e),
            elipse(x + 8 * e, y - 6 * e, 3.8 * e, 3.2 * e, f=BRANCO, s=LIÑA, sw=.8),
            rrect(x - 6 * e, y + 4 * e, 2 * e, 7 * e, .4, f=BRANCO, s=LIÑA, sw=.7),
            rrect(x + 4 * e, y + 4 * e, 2 * e, 7 * e, .4, f=BRANCO, s=LIÑA, sw=.7)]


def xirafa(x, y, e=.8):
    return [elipse(x, y, 7 * e, 5 * e, f="#facc15", s=LIÑA, sw=.9),
            rrect(x + 4 * e, y - 18 * e, 3.5 * e, 18 * e, 1, f="#facc15", s=LIÑA, sw=.8),
            elipse(x + 7 * e, y - 19 * e, 4 * e, 2.8 * e, f="#facc15", s=LIÑA, sw=.8),
            rrect(x - 5 * e, y + 4 * e, 2 * e, 10 * e, .4, f="#facc15", s=LIÑA, sw=.7),
            rrect(x + 3 * e, y + 4 * e, 2 * e, 10 * e, .4, f="#facc15", s=LIÑA, sw=.7)]


def rato(x, y, e=.9):
    return [elipse(x, y, 4.5 * e, 3 * e, f="#94a3b8", s=LIÑA, sw=.7),
            elipse(x + 3 * e, y - 3 * e, 2 * e, 2 * e, f="#cbd5e1", s=LIÑA, sw=.6),
            elipse(x + 4.2 * e, y - .5 * e, .6 * e, .6 * e, f=NEGRO)]


def potro(x, y, e=1.0, cubo=True, cabeza_baixa=False):
    f = [elipse(x, y, 12 * e, 7 * e, f="#b45309", s=LIÑA, sw=1.0),
         elipse(x + 2 * e, y - 1 * e, 4 * e, 3 * e, f=BRANCO),
         rrect(x - 9 * e, y + 5 * e, 2.8 * e, 11 * e, .6, f="#92400e", s=LIÑA, sw=.8),
         rrect(x + 6 * e, y + 5 * e, 2.8 * e, 11 * e, .6, f="#92400e", s=LIÑA, sw=.8)]
    if cabeza_baixa:
        f += [rrect(x + 9 * e, y - 2 * e, 5 * e, 14 * e, 2, f="#b45309", s=LIÑA, sw=.9),
              elipse(x + 12 * e, y + 12 * e, 4.5 * e, 3.2 * e, f="#92400e", s=LIÑA, sw=.8)]
    else:
        f += [rrect(x + 8 * e, y - 15 * e, 5 * e, 14 * e, 2, f="#b45309", s=LIÑA, sw=.9),
              elipse(x + 13 * e, y - 14 * e, 5.5 * e, 3.5 * e, f="#92400e", s=LIÑA, sw=.9),
              elipse(x + 11.5 * e, y - 15.5 * e, 1 * e, 1 * e, f=NEGRO)]
    f.append(ruta(f"M{x - 11 * e} {y - 2 * e} Q{x - 18 * e} {y + 2 * e} {x - 20 * e} {y + 8 * e}", s="#78350f", sw=2.6 * e))
    if cubo:
        f += [rrect(x - 25 * e, y + 5 * e, 8 * e, 9 * e, 1, f="#cbd5e1", s=LIÑA, sw=.9)]
    return f


def golfino_d(x, y, e=.9):
    return [elipse(x, y, 10 * e, 4.8 * e, f="#64748b", s=LIÑA, sw=.9),
            poli([(x - 2 * e, y - 4 * e), (x - 5 * e, y - 10 * e), (x + 2 * e, y - 4 * e)], f="#475569", s=LIÑA, sw=.8),
            elipse(x + 7 * e, y - 1 * e, 1 * e, 1 * e, f=NEGRO)]


def fogueira(x=118, y=68, e=1.0):
    return [rrect(x - 12 * e, y - 2 * e, 24 * e, 5 * e, 1, f="#78350f"),
            poli([(x - 10 * e, y), (x - 4 * e, y - 20 * e), (x + 2 * e, y - 8 * e), (x + 5 * e, y - 24 * e), (x + 10 * e, y)], f="#ef4444"),
            poli([(x - 5 * e, y), (x, y - 14 * e), (x + 5 * e, y)], f="#facc15")]


# ============================================================ 062 · La máquina del tren
def b062_1():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    f += adulta(AVOA062, 80, 94, 84, boca="sorriso", ba=((66, 56), (56, 62)), bd=((94, 56), (104, 62)))
    f += cr4(MARTINO062, 42, 94, 58, boca="aberta", man_d=(56, 62)) + [rrect(32, 54, 12, 16, 2, f="#ef4444", s=LIÑA, sw=.9)]
    f += cr4(IRIA062, 118, 94, 52, boca="sorriso", man_e=(104, 62))
    return f


def b062_2():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    f += [ruta("M66 16 Q72 10 78 16 Q84 10 90 16", s=LIÑA, sw=1.5)]
    f += cr4(MARTINO062, 42, 84, 56, boca="o") + adulta(AVOA062, 80, 94, 84, boca="recta")
    f += cr4(IRIA062, 118, 84, 50, boca="o")
    return f


def b062_3():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    f += adulta(AVOA062, 80, 94, 84, boca="sorriso")
    f += cr4(MARTINO062, 42, 90, 56, boca="o")
    f += cr4(IRIA062, 118, 90, 50, boca="sorriso")
    return f


def b062_4():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    f += adulta(AVOA062, 126, 94, 84, boca="sorriso")
    f += cr4(MARTINO062, 46, 94, 58, boca="aberta", man_d=(60, 56)) + [rrect(36, 54, 12, 16, 2, f="#ef4444", s=LIÑA, sw=.9)]
    f += cr4(IRIA062, 82, 94, 50, boca="recta", man_e=(48, 60))
    return f


def b062_5():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    for px in [28, 52, 76, 100]:
        f.append(rrect(px, 80, 14, 12, .5, f=BRANCO))
    f += [rrect(124, 16, 16, 36, 2, f="#1f2937", s=LIÑA, sw=1.1), elipse(132, 26, 4.5, 4.5, f="#475569"), elipse(132, 40, 4.5, 4.5, f="#22c55e")]
    f += cr4(MARTINO062, 44, 94, 56, boca="o", man_d=(54, 48))
    f += cr4(IRIA062, 74, 94, 50, boca="sorriso")
    f += adulta(AVOA062, 102, 94, 84, boca="sorriso")
    return f


def b062_6():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b") + [rrect(112, 22, 38, 72, 1, f="#fde68a", s=LIÑA, sw=1.3), rrect(104, 86, 46, 8, 1, f="#94a3b8")]
    f += cr4(IRIA062, 82, 94, 52, boca="aberta", man_e=(68, 58), man_d=(96, 58))
    f += cr4(MARTINO062, 44, 94, 56, boca="sorriso", man_d=(72, 62))
    return f


def b062_7():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr4(MARTINO062, 42, 95, 58, boca="recta")
    f += cr4(IRIA062, 74, 95, 52, boca="recta")
    f += lua_pano(124, 95, 28, pose="durmida", espello=True)
    return f


# ============================================================ 064 · La sombra que camina
def sabana_064(sol_x=36, sombra_x=76):
    return fondo("#fef08a") + chao(68, "#fbbf24", "#d97706") + [
        elipse(sol_x, 18, 10, 10, f="#f97316"),
        rrect(72, 26, 12, 48, 2, f="#78350f"), elipse(78, 22, 34, 14, f="#65a30d", s=LIÑA, sw=1.1),
        elipse(sombra_x, 82, 28, 8, f="#a16207")]


def pedras_064(cx=76, cy=82):
    return [elipse(cx + dx, cy + dy, 4.2, 2.8, f="#64748b", s=LIÑA, sw=.8) for dx, dy in [(-24, 0), (-14, 7), (0, 9), (14, 7), (24, 0), (-14, -7), (14, -7)]]


def b064_1():
    return sabana_064(36, 76) + pedras_064(76, 82) + leon(76, 78, 1.0, senta=True) + cebra(132, 78, .75) + rato(26, 88, .9) + xirafa(148, 70, .65)


def b064_2():
    return sabana_064(64, 62) + pedras_064(82, 82) + leon(84, 78, 1.0, senta=True)


def b064_3():
    return sabana_064(80, 62) + pedras_064(62, 82) + leon(90, 78, 1.0)


def b064_4():
    f = sabana_064(98, 48) + pedras_064(64, 82) + leon(98, 78, 1.0)
    f += xirafa(42, 68, .7) + rato(38, 86, 1.0)
    return f


def b064_5():
    f = sabana_064(134, 42) + pedras_064(114, 82) + leon(114, 78, 1.0, lingua=True, senta=True)
    f += cebra(34, 80, .7) + xirafa(52, 66, .65) + rato(22, 88, .9)
    return f


def b064_6():
    f = sabana_064(134, 64) + cebra(40, 80, .75) + xirafa(60, 68, .65) + rato(82, 88, .95) + leon(118, 78, 1.0)
    return f


def b064_7():
    f = sabana_064(134, 78) + [elipse(cx, 88, 7, 4, f="#64748b", s=LIÑA, sw=.8) for cx in [34, 64, 94, 124]]
    f += rato(34, 82, .9) + cebra(64, 78, .7) + leon(94, 76, .95, senta=True) + xirafa(126, 68, .6)
    return f


# ============================================================ 066 · ¿Quién silba?
def b066_1():
    f = cuarto("#1e293b", "#475569", "#334155", y=68)
    f += [rrect(94, 16, 46, 42, 2, f="#0f172a", s="#94a3b8", sw=2.0), elipse(34, 64, 7, 7, f="#fde047")]
    f += cr4(BRAIS066, 56, 95, 58, boca="o")
    return f


def b066_2():
    f = cuarto("#334155", "#64748b", "#334155", y=68)
    f += adulta(PAPA066, 48, 95, 86, boca="recta", bd=((62, 54), (74, 52)))
    cx, cy, e = cabeza_de(48, 95, 86)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += [rrect(72, 48, 12, 6, 1.5, f="#1f2937"), poli([(84, 48), (112, 36), (112, 64)], f="#fef08a")]
    f += cr4(BRAIS066, 80, 95, 56, boca="o")
    f += lua_pano(126, 95, 24, pose="sentada", espello=True)
    return f


def b066_3():
    f = cuarto("#1e293b", "#475569", "#334155", y=68)
    f += [rrect(68, 16, 44, 44, 2, f="#0f172a", s="#94a3b8", sw=2.0), rrect(108, 16, 8, 44, .5, f="#e2e8f0")]
    f += liñas("M112 24 L94 30 M112 40 L92 44", "#38bdf8", 1.5)
    f += cr4(BRAIS066, 78, 95, 58, boca="o", man_d=(102, 38))
    f += adulta(PAPA066, 36, 95, 80, boca="sorriso")
    return f


def b066_4():
    f = cuarto("#1e293b", "#475569", "#334155", y=68)
    f += [rrect(68, 16, 44, 44, 2, f="#0f172a", s="#94a3b8", sw=2.0), rrect(100, 16, 12, 44, .5, f="#e2e8f0")]
    f += adulta(PAPA066, 126, 95, 84, boca="sorriso", ba=((112, 46), (104, 36)))
    f += cr4(BRAIS066, 48, 95, 58, boca="aberta", man_e=(54, 58), man_d=(54, 58))
    return f


def b066_5():
    f = cuarto("#1e293b", "#475569", "#334155", y=68)
    f += [rrect(106, 16, 36, 44, 2, f="#0f172a", s="#94a3b8", sw=2.0), rrect(134, 16, 8, 44, .5, f="#e2e8f0")]
    f += cr4(BRAIS066, 56, 95, 62, boca="o")
    f += [elipse(78, 46, 3, 2.2, f="#facc15"), ruta("M81 46 L81 36 L86 38", s="#facc15", sw=1.5)]
    return f


def b066_6():
    f = cuarto("#1e293b", "#475569", "#334155", y=68)
    f += [rrect(108, 18, 36, 42, 2, f="#0f172a", s="#94a3b8", sw=2.0)] + liñas("M114 26 L124 34 M130 30 L138 40", "#bae6fd", 1.4)
    f += cr4(BRAIS066, 54, 95, 58, boca="o", man_d=(68, 48))
    f += [rrect(68, 46, 10, 22, 3, f="#38bdf8", s=LIÑA, sw=1.0), rrect(70, 42, 6, 4, .8, f="#0284c7")]
    f += adulta(PAPA066, 22, 95, 82, boca="aberta")
    return f


def b066_7():
    f = fondo("#0f172a") + [rrect(12, 16, 136, 80, 2, f="#334155", s=LIÑA, sw=1.4),
                             rrect(24, 28, 44, 48, 2, f="#fef08a", s=LIÑA, sw=1.4),
                             rrect(92, 28, 44, 48, 2, f="#fef08a", s=LIÑA, sw=1.4)]
    f += cr4(BRAIS066, 46, 78, 48, boca="o") + [rrect(52, 46, 7, 14, 2, f="#38bdf8")]
    f += adulta(VECINO066, 114, 80, 56, boca="o")
    cx, cy, e = cabeza_de(114, 80, 56)
    f += bigote(cx, cy, e, "#cbd5e1") + [rrect(120, 46, 7, 14, 2, f="#38bdf8")]
    return f


# ============================================================ 069 · Clonc, clonc
def prado_069():
    return fondo("#bae6fd") + chao(68, "#4ade80", "#16a34a") + [
        rrect(0, 62, 160, 4, .5, f="#b45309"), rrect(26, 54, 4, 18, .4, f="#78350f"), rrect(80, 54, 4, 18, .4, f="#78350f"), rrect(134, 54, 4, 18, .4, f="#78350f")]


def b069_1():
    f = prado_069() + potro(86, 78, 1.1, cubo=True)
    f += cr4(SARA069, 34, 94, 56, boca="o")
    f += adulta(AVOA069, 134, 94, 80, boca="o")
    return f


def b069_2():
    f = prado_069() + potro(82, 76, 1.25, cubo=True)
    f += liñas("M34 62 L24 56 M36 74 L22 76 M112 58 L124 52", "#ef4444", 1.5)
    f += [elipse(82, 84, 46, 8, f=None, s="#92400e", sw=1.2)]
    return f


def b069_3():
    f = prado_069() + potro(126, 76, 1.0, cubo=True)
    f += adulta(TIO069, 26, 94, 78, boca="aberta")
    f += adulta(AVO069, 58, 94, 76, boca="aberta")
    f += [elipse(86, 88, 7, 4.5, f="#78350f", s=LIÑA, sw=.8), elipse(93, 84, 4, 3.5, f="#78350f")]
    return f


def b069_4():
    f = prado_069() + potro(106, 78, 1.1, cubo=True)
    f += cr4(SARA069, 44, 94, 58, boca="aberta", man_d=(72, 74))
    f += adulta(AVOA069, 18, 94, 82, boca="sorriso")
    return f


def b069_5():
    f = prado_069() + potro(118, 78, 1.0, cubo=True)
    f += cr4(SARA069, 22, 94, 56, boca="recta", man_d=(26, 52))
    f += adulta(TIO069, 56, 94, 78, boca="o")
    f += adulta(AVO069, 86, 94, 76, boca="recta")
    return f


def b069_6():
    f = prado_069() + potro(96, 80, 1.15, cubo=False, cabeza_baixa=True)
    f += [rrect(46, 82, 10, 11, 1, f="#cbd5e1", s=LIÑA, sw=.9)]
    f += adulta(AVOA069, 58, 94, 82, boca="sorriso")
    return f


def b069_7():
    f = fondo("#bae6fd") + chao(70, "#cbd5e1", "#64748b")
    f += adulta(TIO069, 58, 94, 84, boca="o", inclina=12)
    f += [ruta("M42 74 L30 82", s="#78350f", sw=1.4), rrect(22, 80, 10, 8, 1.5, f="#94a3b8", s=LIÑA, sw=.9)]
    f += cr4(SARA069, 120, 94, 58, boca="aberta", man_e=(86, 74))
    return f


# ============================================================ 077 · Bajito
def barca_077():
    return fondo("#bae6fd") + [rrect(0, 56, 160, 44, 0, f="#0284c7"), rrect(14, 58, 108, 22, 5, f=BRANCO, s=LIÑA, sw=1.4)]


def b077_1():
    f = barca_077() + cr4(XIANA077, 46, 76, 54, boca="aberta") + adulta(AVOA077, 94, 78, 74, boca="recta")
    f += [poli([(130, 58), (135, 48), (140, 58)], f="#475569"), poli([(144, 58), (148, 50), (152, 58)], f="#475569")]
    return f


def b077_2():
    f = barca_077() + cr4(XIANA077, 46, 76, 54, boca="o") + adulta(AVOA077, 94, 78, 74, boca="recta")
    return f


def b077_3():
    f = barca_077() + cr4(XIANA077, 46, 76, 54, boca="aberta") + adulta(AVOA077, 94, 78, 74, boca="recta")
    f += liñas("M62 34 L72 28 M64 40 L76 40", "#ef4444", 1.5)
    f += [poli([(146, 56), (149, 51), (152, 56)], f="#475569")]
    return f


def b077_4():
    f = barca_077() + cr4_s(XIANA077, 50, 74, 50, boca="o", ollos="grandes") + adulta(AVOA077, 92, 78, 72, boca="sorriso")
    f += [poli([(126, 60), (132, 46), (138, 60)], f="#475569"), poli([(142, 60), (147, 48), (152, 60)], f="#475569")]
    return f


def b077_5():
    f = barca_077() + cr4_s(XIANA077, 52, 74, 52, boca="sorriso", man_d=(60, 44)) + golfino_d(134, 56, 1.05)
    return f


def b077_6():
    f = barca_077() + cr4(XIANA077, 46, 76, 54, boca="sorriso", man_d=(66, 58))
    f += [rrect(68, 56, 16, 12, 2, f="#64748b", s=LIÑA, sw=1.0)] + adulta(AVOA077, 94, 78, 74, boca="sorriso")
    f += golfino_d(132, 42, .85) + golfino_d(146, 54, .7)
    return f


def b077_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(16, 48, 86, 26, 4, f="#64748b", s=LIÑA, sw=1.4), rrect(16, 68, 86, 22, 0, f="#1f2937")]
    f += [elipse(84, 82, 7, 5.5, f="#f97316", s=LIÑA, sw=.8), poli([(78, 78), (81, 73), (84, 78)], f="#f97316"),
          poli([(86, 78), (89, 73), (92, 78)], f="#f97316"), elipse(86, 82, 1, 1, f=NEGRO)]
    f += cr4_s(XIANA077, 124, 92, 54, boca="sorriso")
    return f


# ============================================================ 080 · La hoguera que no quema
def praia_noite_080():
    return fondo("#1e293b") + [rrect(0, 56, 160, 16, 0, f="#0f172a"), rrect(0, 70, 160, 30, 0, f="#b45309")]


def b080_1():
    f = fondo("#fb923c") + [rrect(0, 56, 160, 16, 0, f="#0284c7"), rrect(0, 70, 160, 30, 0, f="#fde68a")]
    f += fogueira(122, 66, 1.0) + [ruta("M86 68 L156 68", s="#92400e", sw=1.6)]
    f += [rrect(18, 78, 56, 12, 2, f="#38bdf8")]
    f += cr4_s(ANTIA080, 36, 88, 52, boca="recta") + adulta(MAMA080, 62, 88, 74, boca="sorriso")
    return f


def b080_2():
    f = fondo("#fb923c") + [rrect(0, 52, 160, 22, 0, f="#0284c7"), rrect(0, 70, 160, 30, 0, f="#fde68a")]
    f += [elipse(94, 72, 34, 8, f=BRANCO, s="#38bdf8", sw=1.2)]
    f += cr4(ANTIA080, 42, 92, 56, boca="o", man_d=(62, 74)) + [ruta("M62 74 L72 88", s="#78350f", sw=2.0)]
    f += adulta(MAMA080, 134, 92, 80, boca="sorriso")
    return f


def b080_3():
    f = fondo("#475569") + [rrect(0, 56, 160, 16, 0, f="#1e3a8a"), rrect(0, 70, 160, 30, 0, f="#b45309")]
    f += [poli([(80, 86), (96, 62), (112, 86)], f=BRANCO, s="#94a3b8", sw=1.2)]
    f += cr4_s(ANTIA080, 48, 92, 54, boca="triste")
    return f


def b080_4():
    f = praia_noite_080()
    f += [poli([(86, 86), (102, 52), (118, 86)], f="#ef4444", s="#facc15", sw=1.4), elipse(102, 76, 12, 10, f="#facc15")]
    f += cr4_s(ANTIA080, 52, 92, 54, boca="o", man_d=(78, 82))
    f += [rrect(76, 78, 12, 6, 1.5, f="#1f2937")]
    f += adulta(MAMA080, 136, 92, 80, boca="sorriso")
    return f


def b080_5():
    f = praia_noite_080()
    f += [poli([(68, 86), (88, 46), (108, 86)], f="#ef4444", s="#facc15", sw=1.5),
          poli([(76, 86), (88, 60), (100, 86)], f="#facc15")]
    f += cr4(ANTIA080, 42, 92, 56, boca="aberta", man_d=(70, 68))
    return f


def b080_6():
    f = praia_noite_080()
    f += fogueira(136, 56, .6)
    f += [poli([(68, 86), (80, 62), (92, 86)], f="#ef4444", s="#facc15", sw=1.2)]
    f += cr4(ANTIA080, 42, 94, 54, boca="aberta") + adulta(MAMA080, 114, 94, 80, boca="aberta")
    f += adulta(SENORA080, 18, 94, 78, boca="aberta")
    f += lua_pano(60, 94, 22, pose="salto", espello=False)
    return f


def b080_7():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(24, 16, 112, 42, 2, f="#bae6fd", s="#92400e", sw=2.0),
          elipse(80, 64, 18, 7, f=BRANCO, s=LIÑA, sw=1.1), elipse(80, 63, 14, 4, f="#38bdf8")]
    f += cr4(ANTIA080, 52, 95, 58, boca="aberta", man_d=(92, 34))
    f += adulta(MAMA080, 108, 95, 84, boca="aberta")
    f += [elipse(104, 34, 4, 2.5, f="#22c55e")]
    return f


ESCENAS = {
    "conto_062_o_cami_o_seguro_cara_1": (b062_1, "guía pola rúa"),
    "conto_062_o_cami_o_seguro_cara_2": (b062_2, "miran gaivota"),
    "conto_062_o_cami_o_seguro_cara_3": (b062_3, "sacoden o pé"),
    "conto_062_o_cami_o_seguro_cara_4": (b062_4, "máquina e vagón"),
    "conto_062_o_cami_o_seguro_cara_5": (b062_5, "semáforo verde"),
    "conto_062_o_cami_o_seguro_cara_6": (b062_6, "iria máquina"),
    "conto_062_o_cami_o_seguro_cara_7": (b062_7, "tren e lúa"),
    "conto_064_o_le_n_que_aprendeu_1": (b064_1, "pedras do león"),
    "conto_064_o_le_n_que_aprendeu_2": (b064_2, "rabo ao sol"),
    "conto_064_o_le_n_que_aprendeu_3": (b064_3, "mover pedras"),
    "conto_064_o_le_n_que_aprendeu_4": (b064_4, "tres mudanzas"),
    "conto_064_o_le_n_que_aprendeu_5": (b064_5, "león ao sol"),
    "conto_064_o_le_n_que_aprendeu_6": (b064_6, "caben todos"),
    "conto_064_o_le_n_que_aprendeu_7": (b064_7, "asentos de pedra"),
    "conto_066_o_vento_do_norte_que_1": (b066_1, "asubío de noite"),
    "conto_066_o_vento_do_norte_que_2": (b066_2, "orellas de lúa"),
    "conto_066_o_vento_do_norte_que_3": (b066_3, "fenda da ventá"),
    "conto_066_o_vento_do_norte_que_4": (b066_4, "abrir e pechar"),
    "conto_066_o_vento_do_norte_que_5": (b066_5, "beizos estreitos"),
    "conto_066_o_vento_do_norte_que_6": (b066_6, "soprar botella"),
    "conto_066_o_vento_do_norte_que_7": (b066_7, "veciño botella"),
    "conto_069_o_cabalo_que_corr_a_1": (b069_1, "potro e caldeiro"),
    "conto_069_o_cabalo_que_corr_a_2": (b069_2, "voltas no prado"),
    "conto_069_o_cabalo_que_corr_a_3": (b069_3, "tres correndo"),
    "conto_069_o_cabalo_que_corr_a_4": (b069_4, "sinala caldeiro"),
    "conto_069_o_cabalo_que_corr_a_5": (b069_5, "todos quietos"),
    "conto_069_o_cabalo_que_corr_a_6": (b069_6, "avoa quita corda"),
    "conto_069_o_cabalo_que_corr_a_7": (b069_7, "lata na chaqueta"),
    "conto_077_o_barco_mari_eiro_qu_1": (b077_1, "berrar aos golfiños"),
    "conto_077_o_barco_mari_eiro_qu_2": (b077_2, "inchar carrillos"),
    "conto_077_o_barco_mari_eiro_qu_3": (b077_3, "máis lonxe"),
    "conto_077_o_barco_mari_eiro_qu_4": (b077_4, "en silencio"),
    "conto_077_o_barco_mari_eiro_qu_5": (b077_5, "murmurar ola"),
    "conto_077_o_barco_mari_eiro_qu_6": (b077_6, "parar motor"),
    "conto_077_o_barco_mari_eiro_qu_7": (b077_7, "gato baixo sofá"),
    "conto_080_a_gran_fogueira_de_s_1": (b080_1, "fogueira maiores"),
    "conto_080_a_gran_fogueira_de_s_2": (b080_2, "ola borra"),
    "conto_080_a_gran_fogueira_de_s_3": (b080_3, "montón cunchas"),
    "conto_080_a_gran_fogueira_de_s_4": (b080_4, "alga vermella"),
    "conto_080_a_gran_fogueira_de_s_5": (b080_5, "fogueira sen lume"),
    "conto_080_a_gran_fogueira_de_s_6": (b080_6, "corro na praia"),
    "conto_080_a_gran_fogueira_de_s_7": (b080_7, "herbas de san xoán"),
}
