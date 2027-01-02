#!/usr/bin/env python3
"""Láminas dos contos soltos do banco: 030, 033, 036, 039, 040, 046 e 047 (42 debuxos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de
from debuxos_02_c import adulta as _adulta0, franxa, cuarto
from debuxos_23_a import cr, cr_sentada, bigote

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
XIANA030 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#5c3824", roupa="#ef4444", vestido=True, zapatos="#3f2b1e")
IRMAN030 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#22c55e", pantalon="#334155", zapatos="#3f2b1e")
MAMA030 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")

MARTINO033 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#1f1a1a", roupa="#f8fafc", peto="#2563eb", pantalon="#2563eb", zapatos="#3f2b1e")
AVOA033 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", roupa="#a855f7", mandil=BRANCO, falda="#475569", zapatos="#3f2b1e")

NENO039 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#ef4444", pantalon="#ef4444", curtas=True, zapatos="#f6c39a")

XIANA040 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#5c3824", roupa="#f8fafc", peto="#f472b6", pantalon="#f472b6", zapatos="#3f2b1e")
MAMA040 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#4a2c1a", roupa="#10b981", pantalon="#334155", zapatos="#3f2b1e")
PAPA040 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#5c3824", lentes=True, roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")

MARTINO046 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#1f1a1a", roupa="#22c55e", pantalon="#334155", zapatos="#3f2b1e")
MESTRA046 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#4a2c1a", lentes=True, roupa="#f472b6", falda="#334155", zapatos="#3f2b1e")
AVO046 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#e2e8f0", roupa="#f8fafc", chaleco="#92400e", pantalon="#334155", zapatos="#3f2b1e")

UXIA047 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#4a2c1a", roupa="#facc15", pantalon="#334155", zapatos="#3f2b1e")
AVO047 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#e2e8f0", roupa="#f8fafc", chaleco="#64748b", pantalon="#334155", zapatos="#3f2b1e")


def c34(asp, x, chan_y, alto=54, **kw):
    return persoa(x, chan_y, alto, tipo="crianza", **dict(asp, **kw))


# ------------------------------------------------------------ axudas propias
def dinamita(x, y, e=1.0, lingua=False, espello=False):
    f = [elipse(x, y, 9 * e, 5.5 * e, f=BRANCO, s=LIÑA, sw=1.0),
         elipse(x - 2 * e, y - 1 * e, 4 * e, 3.2 * e, f="#b45309"),
         elipse(x + 8 * e, y - 4 * e, 5 * e, 4.5 * e, f=BRANCO, s=LIÑA, sw=.9),
         elipse(x + 6 * e, y - 7.5 * e, 2.2 * e, 3.8 * e, f="#92400e", s=LIÑA, sw=.7),
         elipse(x + 12 * e, y - 4 * e, 1.3 * e, 1.1 * e, f=NEGRO),
         elipse(x + 9.5 * e, y - 5 * e, .9 * e, .9 * e, f=NEGRO),
         rrect(x - 6 * e, y + 3 * e, 2.5 * e, 6 * e, .6, f=BRANCO, s=LIÑA, sw=.7),
         rrect(x + 3 * e, y + 3 * e, 2.5 * e, 6 * e, .6, f=BRANCO, s=LIÑA, sw=.7),
         ruta(f"M{x - 8 * e} {y - 2 * e} Q{x - 14 * e} {y - 8 * e} {x - 11 * e} {y - 12 * e}", s="#b45309", sw=2.6 * e)]
    if lingua:
        f.append(elipse(x + 11.5 * e, y - 1.5 * e, 2.2 * e, 1.6 * e, f="#f472b6", s=LIÑA, sw=.5))
    return poner(f, espello=True) if espello else f


def ra_rita(x, y, e=1.0, lingua=False, espello=False):
    f = [elipse(x, y, 8 * e, 5.5 * e, f="#22c55e", s=LIÑA, sw=1.0),
         elipse(x - 3 * e, y - 5 * e, 2.6 * e, 2.6 * e, f=BRANCO, s=LIÑA, sw=.8),
         elipse(x + 3 * e, y - 5 * e, 2.6 * e, 2.6 * e, f=BRANCO, s=LIÑA, sw=.8),
         elipse(x - 3 * e, y - 5 * e, 1.1 * e, 1.1 * e, f=NEGRO),
         elipse(x + 3 * e, y - 5 * e, 1.1 * e, 1.1 * e, f=NEGRO),
         poli([(x - 4 * e, y - 8 * e), (x, y - 6.5 * e), (x + 4 * e, y - 8 * e), (x + 2 * e, y - 5 * e), (x - 2 * e, y - 5 * e)], f="#facc15", s=LIÑA, sw=.5)]
    if lingua:
        f.append(ruta(f"M{x} {y + 1 * e} Q{x + 5 * e} {y + 5 * e} {x + 8 * e} {y + 2 * e}", s="#f472b6", sw=2.0 * e))
    return poner(f, espello=True) if espello else f


def gaivota_b(x, y, e=1.0, voando=True, cansa=False):
    f = [elipse(x, y, 9 * e, 5.5 * e, f=BRANCO, s=LIÑA, sw=1.0),
         elipse(x + 8 * e, y - 4 * e, 4.5 * e, 4 * e, f=BRANCO, s=LIÑA, sw=.9),
         poli([(x + 11.5 * e, y - 4.5 * e), (x + 17 * e, y - 3.2 * e), (x + 11.5 * e, y - 2 * e)], f="#f59e0b", s=LIÑA, sw=.7),
         elipse(x + 9.5 * e, y - 5 * e, .9 * e, .9 * e, f=NEGRO)]
    if voando:
        f += [poli([(x - 2 * e, y - 2 * e), (x - 16 * e, y - 16 * e), (x + 4 * e, y - 10 * e)], f=BRANCO, s=LIÑA, sw=1.0),
              poli([(x + 2 * e, y - 2 * e), (x - 6 * e, y - 20 * e), (x + 10 * e, y - 10 * e)], f="#e2e8f0", s=LIÑA, sw=.9)]
    if cansa:
        f.append(elipse(x + 14 * e, y - 1.5 * e, 2 * e, 1.3 * e, f="#f472b6"))
    return f


def reloxo_p(cx, cy, r=14, ang_m=0, cor=BRANCO):
    import math
    a = -math.pi / 2 + math.radians(ang_m)
    f = [elipse(cx, cy, r, r, f=cor, s=LIÑA, sw=1.4),
         elipse(cx, cy - r * .75, 1.3, 1.3, f="#ef4444"),
         ruta(f"M{cx} {cy} L{cx} {cy - r * .45}", s=LIÑA, sw=1.5),
         ruta(f"M{cx} {cy} L{cx + math.cos(a) * r * .7} {cy + math.sin(a) * r * .7}", s="#ef4444", sw=1.3),
         elipse(cx, cy, 1.6, 1.6, f=NEGRO)]
    return f


def torre_bloques(cx, y_base=92, n=5, extra_vermello=False):
    cores = ["#3b82f6", "#facc15", "#22c55e", "#a855f7", "#f97316"]
    f = []
    for i in range(n):
        f.append(rrect(cx - 10, y_base - (i + 1) * 9, 20, 9, 1, f=cores[i % len(cores)], s=LIÑA, sw=1.0))
    if extra_vermello:
        f.append(rrect(cx - 10, y_base - (n + 1) * 9, 20, 9, 1, f="#ef4444", s=LIÑA, sw=1.1))
    return f


# ============================================================ 030 · Quién coge a quién
def parque_030():
    return fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a") + [
        rrect(0, 62, 160, 4, .5, f="#b45309"), rrect(20, 56, 4, 14, .4, f="#78350f"), rrect(80, 56, 4, 14, .4, f="#78350f"), rrect(136, 56, 4, 14, .4, f="#78350f")]


def b030_1():
    f = parque_030() + adulta(MAMA030, 134, 82, 74, boca="sorriso")
    f += cr(XIANA030, 46, 94, 52, boca="sorriso", man_d=(62, 62))
    f += [ruta("M62 62 Q72 72 80 68", s="#2563eb", sw=2.0)]
    f += dinamita(96, 84, 1.1)
    return f


def b030_2():
    f = parque_030()
    f += cr(XIANA030, 44, 94, 52, boca="aberta", man_d=(60, 58), inclina=10)
    f += [ruta("M60 58 Q68 64 74 62", s="#2563eb", sw=2.0)]
    f += dinamita(110, 82, 1.15, lingua=True)
    return f


def b030_3():
    f = fondo("#4ade80") + [rrect(24, 24, 34, 12, 2, f="#92400e", s=LIÑA, sw=1.1),
                             elipse(118, 36, 14, 14, f="#38bdf8", s="#64748b", sw=2.0),
                             elipse(78, 56, 10, 8, f="#3b82f6", s=LIÑA, sw=1.0),
                             ruta("M20 42 Q60 10 136 28 Q144 68 82 76 Q14 78 20 42", s="#78350f", sw=1.5)]
    f += cr(XIANA030, 118, 94, 48, boca="o")
    return f


def b030_4():
    f = parque_030()
    f += cr_sentada(XIANA030, 74, 92, 50, boca="aberta")
    f += dinamita(86, 76, 1.05, lingua=True)
    f += [ruta("M36 90 Q46 94 56 88", s="#2563eb", sw=2.0)]
    return f


def b030_5():
    f = parque_030() + adulta(MAMA030, 134, 82, 74, boca="sorriso")
    f += cr(IRMAN030, 38, 90, 44, boca="aberta")
    f += cr_sentada(XIANA030, 92, 92, 50, boca="sorriso", man_e=(76, 68))
    f += [rrect(68, 62, 16, 14, 2, f="#f97316", s=LIÑA, sw=1.0)]
    return f


def b030_6():
    f = parque_030()
    f += cr_sentada(XIANA030, 62, 92, 52, boca="sorriso")
    f += cr_sentada(IRMAN030, 76, 92, 42, boca="sorriso", roupa="#f97316")
    f += [rrect(88, 68, 16, 8, 2, f="#f97316", s=LIÑA, sw=1.0)]
    f += dinamita(114, 72, 1.05)
    return f


# ============================================================ 033 · El brazo largo
def macieira_033(maz=True):
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + [
        rrect(94, 42, 12, 52, 2, f="#78350f", s=LIÑA, sw=1.2),
        elipse(100, 30, 36, 24, f="#22c55e", s=LIÑA, sw=1.2)]
    if maz:
        f += [elipse(84, 38, 5.5, 5, f="#ef4444", s=LIÑA, sw=.9), ruta("M84 33 L85 29", s="#78350f", sw=1.2)]
    return f


def angazo(x1, y1, x2, y2):
    return [ruta(f"M{x1} {y1} L{x2} {y2}", s="#92400e", sw=2.4),
            ruta(f"M{x2 - 5} {y2} L{x2 + 5} {y2}", s="#64748b", sw=2.6)]


def b033_1():
    f = macieira_033() + cr(MARTINO033, 68, 94, 52, boca="o", man_d=(80, 44))
    f += adulta(AVOA033, 130, 94, 84, boca="sorriso")
    return f


def b033_2():
    f = macieira_033() + cr(MARTINO033, 68, 80, 52, boca="aberta", man_d=(80, 38))
    f += lua_icona(30, 94, 24, pose="sentada", espello=False)
    return f


def b033_3():
    f = macieira_033() + cr(MARTINO033, 46, 94, 52, boca="sorriso", man_d=(62, 58))
    f += adulta(AVOA033, 128, 94, 84, boca="sorriso", ba=((114, 56), (94, 56)))
    f += angazo(58, 60, 86, 44)
    return f


def b033_4():
    f = macieira_033(maz=False) + cr(MARTINO033, 38, 94, 52, boca="aberta") + angazo(48, 62, 82, 40)
    f += adulta(AVOA033, 118, 94, 84, boca="sorriso", ba=((104, 58), (96, 66)), bd=((132, 58), (124, 66)))
    f += [rrect(94, 64, 32, 16, 4, f=BRANCO, s=LIÑA, sw=1.0), elipse(108, 62, 5.5, 5, f="#ef4444", s=LIÑA, sw=.9)]
    return f


def b033_5():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a")
    f += [rrect(68, 62, 68, 12, 2, f="#94a3b8", s=LIÑA, sw=1.2), rrect(74, 74, 8, 18, .8, f="#64748b"), rrect(122, 74, 8, 18, .8, f="#64748b"),
          elipse(104, 88, 6, 6, f="#3b82f6", s=LIÑA, sw=.9)]
    f += angazo(24, 90, 42, 48)
    f += cr_sentada(MARTINO033, 46, 92, 48, boca="sorriso", man_d=(68, 86))
    return f


def b033_6():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + angazo(36, 68, 72, 84)
    f += [elipse(78, 86, 5.5, 5.5, f="#3b82f6", s=LIÑA, sw=.9), rrect(88, 84, 12, 6, 2, f="#78350f", s=LIÑA, sw=.9)]
    f += cr(MARTINO033, 28, 94, 52, boca="aberta", man_d=(44, 72))
    f += adulta(AVOA033, 126, 94, 84, boca="aberta", ba=((112, 54), (104, 42)))
    f += [ruta("M104 42 L104 32", s="#94a3b8", sw=2.0), elipse(104, 30, 3.2, 2.2, f="#94a3b8", s=LIÑA, sw=.7)]
    return f


# ============================================================ 036 · La nube que se rompe
def charco_036(nube=True, ondas=False):
    f = fondo("#bae6fd") + chao(66, "#4ade80", "#16a34a") + [elipse(88, 82, 36, 12, f="#38bdf8", s="#0284c7", sw=1.2)]
    if nube:
        f += [elipse(88, 82, 14, 5.5, f=BRANCO), elipse(80, 81, 7, 4, f=BRANCO), elipse(96, 81, 7, 4, f=BRANCO)]
    if ondas:
        f += [elipse(88, 82, 16, 6, f=None, s=BRANCO, sw=1.3), elipse(88, 82, 25, 9, f=None, s=BRANCO, sw=1.1)]
    return f


def nube_ceo(x=88, y=22):
    return [elipse(x, y, 16, 8, f=BRANCO, s="#94a3b8", sw=.8), elipse(x - 10, y + 2, 9, 6, f=BRANCO), elipse(x + 10, y + 2, 9, 6, f=BRANCO)]


def b036_1():
    return charco_036(nube=False) + nube_ceo(88, 18) + ra_rita(46, 52, 1.35)


def b036_2():
    return charco_036(nube=True) + nube_ceo(88, 18) + ra_rita(44, 72, 1.3)


def b036_3():
    return charco_036(nube=False, ondas=True) + nube_ceo(88, 18) + ra_rita(58, 72, 1.3)


def b036_4():
    return charco_036(nube=True) + nube_ceo(88, 18) + ra_rita(44, 72, 1.3)


def b036_5():
    f = charco_036(nube=True) + nube_ceo(88, 18) + ra_rita(38, 72, 1.25)
    f += [ruta("M88 32 L88 70 M84 64 L88 70 L92 64 M84 38 L88 32 L92 38", s="#ef4444", sw=1.6)]
    return f


def b036_6():
    f = charco_036(nube=True) + ra_rita(46, 68, 1.25, lingua=True) + ra_rita(88, 82, 1.0, lingua=True)
    return f


# ============================================================ 039 · Alas abiertas
def praia_039():
    return fondo("#bae6fd") + [rrect(0, 56, 160, 18, 0, f="#0284c7"), rrect(0, 72, 160, 28, 0, f="#fde68a"),
                                poli([(114, 62), (126, 46), (144, 52), (148, 66)], f="#64748b", s=LIÑA, sw=1.1)]


def b039_1():
    return praia_039() + gaivota_b(56, 48, 1.15, voando=True) + liñas("M38 40 L32 34 M42 52 L34 56", "#94a3b8", 1.3)


def b039_2():
    return praia_039() + gaivota_b(52, 82, 1.2, voando=False, cansa=True)


def b039_3():
    return praia_039() + [elipse(98, 28, 8, 4, f="#facc15", s="#b45309", sw=.9)] + gaivota_b(46, 80, 1.15, voando=False)


def b039_4():
    f = praia_039() + [elipse(116, 30, 7, 3.5, f="#facc15", s="#b45309", sw=.8)]
    f += liñas("M48 48 Q64 42 80 48 M52 56 Q68 50 84 56", BRANCO, 1.5)
    f += gaivota_b(66, 34, 1.2, voando=True)
    return f


def b039_5():
    f = praia_039() + gaivota_b(132, 42, 1.2, voando=False) + liñas("M148 34 L156 28 M148 40 L158 40", "#ef4444", 1.4)
    return f


def b039_6():
    f = praia_039() + c34(NENO039, 54, 94, 52, boca="aberta", man_e=(36, 56), man_d=(72, 56))
    f += gaivota_b(98, 30, 1.05, voando=True)
    return f


# ============================================================ 040 · Guárdame la torre
def b040_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + torre_bloques(108, 92, 6)
    f += cr(XIANA040, 48, 94, 52, boca="o")
    return f


def b040_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + torre_bloques(92, 92, 6)
    f += cr(XIANA040, 62, 94, 52, boca="o", man_d=(84, 38), inclina=6)
    f += lua_icona(130, 94, 24, pose="sentada", espello=True)
    return f


def b040_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + [rrect(108, 18, 36, 76, 1, f="#e0f2fe", s=LIÑA, sw=1.4)]
    f += cr(XIANA040, 68, 94, 52, boca="recta", man_d=(84, 60))
    f += [rrect(76, 52, 16, 10, 1.2, f="#ef4444", s=LIÑA, sw=1.0)]
    return f


def b040_4():
    f = cuarto("#e0f2fe", "#dbeafe", "#60a5fa", y=68)
    f += [rrect(52, 52, 36, 16, 4, f=BRANCO, s=LIÑA, sw=1.2), ruta("M70 52 L70 42 L78 42", s="#94a3b8", sw=2.6)]
    f += cr(XIANA040, 68, 94, 52, boca="sorriso", man_d=(70, 48))
    f += adulta(MAMA040, 32, 94, 84, boca="sorriso")
    f += [rrect(116, 22, 34, 68, 1, f="#fef9c3", s=LIÑA, sw=1.3)] + torre_bloques(133, 88, 4)
    return f


def b040_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + torre_bloques(84, 92, 6, extra_vermello=True)
    f += cr(XIANA040, 48, 94, 52, boca="aberta", man_d=(72, 34))
    f += lua_icona(128, 94, 24, pose="sentada", espello=True)
    return f


def b040_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 68, 22)
    f += [rrect(62, 62, 14, 10, 1, f="#3b82f6", s=LIÑA, sw=.8), rrect(78, 62, 14, 10, 1, f="#facc15", s=LIÑA, sw=.8)]
    f += cr(XIANA040, 44, 94, 52, boca="sorriso", man_d=(68, 64))
    f += adulta(PAPA040, 128, 94, 84, boca="o", inclina=10)
    return f


# ============================================================ 046 · La hora del patio
def b046_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += reloxo_p(80, 22, 13, 180) + reloxo_p(80, 56, 11, 270, "#fde68a")
    f += c34(MARTINO046, 42, 94, 54, boca="o")
    return f


def b046_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + [rrect(112, 18, 34, 76, 1, f="#b45309", s=LIÑA, sw=1.4)]
    f += reloxo_p(44, 52, 11, 0, "#fde68a")
    f += c34(MARTINO046, 82, 94, 54, boca="aberta", man_e=(70, 36), man_d=(94, 36))
    f += adulta(MESTRA046, 22, 94, 82, boca="recta")
    return f


def b046_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + reloxo_p(78, 52, 14, 90, "#fde68a")
    f += liñas("M62 42 Q78 28 94 42 M94 62 Q78 76 62 62", "#ef4444", 1.4)
    f += c34(MARTINO046, 42, 94, 54, boca="aberta", man_d=(72, 52))
    f += lua_icona(128, 94, 24, pose="sentada", espello=True)
    return f


def b046_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + reloxo_p(80, 24, 15, 320) + reloxo_p(122, 64, 11, 45, "#fde68a")
    f += c34(MARTINO046, 46, 94, 54, boca="recta")
    return f


def b046_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + reloxo_p(66, 24, 15, 0)
    f += [rrect(112, 18, 34, 76, 1, f="#bae6fd", s=LIÑA, sw=1.4)]
    f += cr_sentada(MARTINO046, 66, 92, 52, boca="sorriso")
    f += adulta(MESTRA046, 122, 94, 84, boca="aberta")
    return f


def b046_6():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(80, 95, 68, 22)
    f += [rrect(72, 64, 16, 8, 3, f="#fde68a", s=LIÑA, sw=.9)]
    f += reloxo_p(114, 24, 13, 150)
    f += adulta(AVO046, 124, 94, 86, boca="sorriso", ba=((110, 48), (114, 28)))
    f += c34(MARTINO046, 38, 94, 54, boca="aberta", man_d=(58, 48))
    return f


# ============================================================ 047 · ¿Quién toca el tambor?
def b047_1():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + [rrect(24, 34, 10, 56, 1, f="#78350f"), elipse(29, 24, 22, 16, f="#22c55e")]
    f += c34(UXIA047, 86, 94, 54, boca="o", man_d=(96, 48))
    return f


def b047_2():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + [rrect(58, 62, 68, 12, 2, f="#92400e", s=LIÑA, sw=1.2), rrect(64, 74, 6, 18, .6, f="#78350f"), rrect(114, 74, 6, 18, .6, f="#78350f")]
    f += [rrect(16, 78, 18, 12, 1, f="#facc15", s=LIÑA, sw=1.0)]
    f += lua_icona(92, 92, 22, pose="sentada", espello=True)
    f += cr_sentada(UXIA047, 46, 94, 50, boca="o")
    return f


def b047_3():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a")
    f += c34(UXIA047, 80, 94, 56, boca="aberta", ollos="grandes", man_e=(76, 62), man_d=(84, 62))
    f += liñas("M62 58 L54 54 M98 58 L106 54 M62 66 L54 70 M98 66 L106 70", "#ef4444", 1.5)
    return f


def b047_4():
    f = fondo("#bae6fd") + chao(68, "#4ade80", "#16a34a") + nube_ceo(104, 22)
    f += [rrect(44, 74, 64, 16, 6, f="#facc15", s=LIÑA, sw=1.2), elipse(42, 74, 10, 9, f="#f6c39a", s=LIÑA, sw=1.1)]
    return f


def b047_5():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a")
    f += lua_icona(98, 92, 28, pose="durmida", espello=True)
    f += cr_sentada(UXIA047, 56, 92, 50, boca="aberta", inclina=12)
    f += [elipse(132, 34, 6, 4.5, f="#facc15", s=LIÑA, sw=.7), elipse(140, 34, 6, 4.5, f="#f472b6", s=LIÑA, sw=.7)]
    return f


def b047_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(58, 56, 48, 36, 4, f="#92400e", s=LIÑA, sw=1.3)]
    f += adulta(AVO047, 82, 92, 82, boca="o")
    cx, cy, e = cabeza_de(82, 92, 82)
    f += bigote(cx, cy, e, "#e2e8f0")
    f += c34(UXIA047, 52, 94, 54, boca="o", inclina=12)
    return f


ESCENAS = {
    "conto_030_o_can_dinamita_e_os_1": (b030_1, "correa e dinamita"),
    "conto_030_o_can_dinamita_e_os_2": (b030_2, "correr tras dinamita"),
    "conto_030_o_can_dinamita_e_os_3": (b030_3, "pegadas arredor"),
    "conto_030_o_can_dinamita_e_os_4": (b030_4, "sentada na herba"),
    "conto_030_o_can_dinamita_e_os_5": (b030_5, "irmán sen abrigo"),
    "conto_030_o_can_dinamita_e_os_6": (b030_6, "manga de dinamita"),
    "conto_033_o_manzano_que_deu_ma_1": (b033_1, "mazá alta"),
    "conto_033_o_manzano_que_deu_ma_2": (b033_2, "saltos sen chegar"),
    "conto_033_o_manzano_que_deu_ma_3": (b033_3, "angazo longo"),
    "conto_033_o_manzano_que_deu_ma_4": (b033_4, "mazá no mandil"),
    "conto_033_o_manzano_que_deu_ma_5": (b033_5, "pelota baixo banco"),
    "conto_033_o_manzano_que_deu_ma_6": (b033_6, "tres cousas"),
    "conto_036_a_ra_que_quer_a_salt_1": (b036_1, "ra e nube"),
    "conto_036_a_ra_que_quer_a_salt_2": (b036_2, "nube no charco"),
    "conto_036_a_ra_que_quer_a_salt_3": (b036_3, "ondas rompen nube"),
    "conto_036_a_ra_que_quer_a_salt_4": (b036_4, "ra quieta"),
    "conto_036_a_ra_que_quer_a_salt_5": (b036_5, "mesma nube"),
    "conto_036_a_ra_que_quer_a_salt_6": (b036_6, "reflexo lingua"),
    "conto_039_a_gaivota_curiosa_da_1": (b039_1, "gaivota cara rocha"),
    "conto_039_a_gaivota_curiosa_da_2": (b039_2, "gaivota cansa"),
    "conto_039_a_gaivota_curiosa_da_3": (b039_3, "folla voando"),
    "conto_039_a_gaivota_curiosa_da_4": (b039_4, "ás quietas"),
    "conto_039_a_gaivota_curiosa_da_5": (b039_5, "na rocha"),
    "conto_039_a_gaivota_curiosa_da_6": (b039_6, "neno imita"),
    "conto_040_a_festa_da_auga_e_o_1": (b040_1, "torre de bloques"),
    "conto_040_a_festa_da_auga_e_o_2": (b040_2, "baile con bloque"),
    "conto_040_a_festa_da_auga_e_o_3": (b040_3, "porta co bloque"),
    "conto_040_a_festa_da_auga_e_o_4": (b040_4, "lavar mans"),
    "conto_040_a_festa_da_auga_e_o_5": (b040_5, "bloque arriba"),
    "conto_040_a_festa_da_auga_e_o_6": (b040_6, "papá corre"),
    "conto_046_o_reloxo_da_escola_q_1": (b046_1, "reloxo cartón"),
    "conto_046_o_reloxo_da_escola_q_2": (b046_2, "doce patio"),
    "conto_046_o_reloxo_da_escola_q_3": (b046_3, "agulla xira"),
    "conto_046_o_reloxo_da_escola_q_4": (b046_4, "reloxo grande"),
    "conto_046_o_reloxo_da_escola_q_5": (b046_5, "tic tac xeonllo"),
    "conto_046_o_reloxo_da_escola_q_6": (b046_6, "avó merenda"),
    "conto_047_o_peito_que_gardaba_1": (b047_1, "escoita tambor"),
    "conto_047_o_peito_que_gardaba_2": (b047_2, "baixo banco"),
    "conto_047_o_peito_que_gardaba_3": (b047_3, "mans no peito"),
    "conto_047_o_peito_que_gardaba_4": (b047_4, "tumbada herba"),
    "conto_047_o_peito_que_gardaba_5": (b047_5, "corazón lúa"),
    "conto_047_o_peito_que_gardaba_6": (b047_6, "avó mecedora"),
}
