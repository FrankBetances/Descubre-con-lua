#!/usr/bin/env python3
"""Láminas dos contos soltos do banco: 006, 013, 018, 019, 020, 024 e 026 (37 debuxos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de
from debuxos_02_c import adulta as _adulta0, franxa, cuarto
from debuxos_23_a import cr, cr_sentada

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
BEBE006 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#7c4a26", roupa="#facc15", pantalon="#facc15", zapatos="#fef08a")
PAPA006 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#5c3824", roupa="#22c55e", pantalon="#334155", zapatos="#3f2b1e")

BEBE013 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#f472b6", zapatos="#fde68a")
AVOA013 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", roupa="#3b82f6", falda="#334155", zapatos="#3f2b1e")
FRUT013 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#5c3824", gorro="#16a34a", roupa="#fde047", mandil=BRANCO, falda="#334155", zapatos="#3f2b1e")

NENO018 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#f8fafc", peto="#f97316", pantalon="#f97316", zapatos="#3f2b1e")
AVOA018 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#e2e8f0", bufanda="#16a34a", roupa="#a855f7", falda="#475569", zapatos="#3f2b1e")

BEBE020 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#ef4444", raias=BRANCO, pantalon="#ef4444", zapatos="#fde68a")
PAPA020 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#2c211b", roupa="#22c55e", pantalon="#334155", zapatos="#3f2b1e")

XIANA024 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#5c3824", roupa="#ef4444", vestido=True, zapatos="#3f2b1e")
ANXO024 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
SABELA024 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#e8bd55", roupa="#f8fafc", peto="#16a34a", pantalon="#16a34a", zapatos="#3f2b1e")
AVOA024 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#e2e8f0", roupa="#a855f7", falda="#334155", zapatos="#3f2b1e")

MARTINO026 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#1f1a1a", roupa="#3b82f6", abrigo=True, pantalon="#334155", zapatos="#facc15")
PAPA026 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#5c3824", roupa="#64748b", abrigo=True, pantalon="#334155", zapatos="#3f2b1e")


def bb(asp, x, chan_y, alto=42, **kw):
    return persoa(x, chan_y, alto, tipo="bebe", **dict(asp, **kw))


# ------------------------------------------------------------ axudas propias
def piñeiro(x, chan_y=84, inclina=0):
    f = [rrect(x - 3, chan_y - 16, 6, 16, .8, f="#78350f", s=LIÑA, sw=1.0),
         poli([(x - 20, chan_y - 14), (x + 20, chan_y - 14), (x, chan_y - 42)], f="#16a34a", s=LIÑA, sw=1.1),
         poli([(x - 16, chan_y - 28), (x + 16, chan_y - 28), (x, chan_y - 54)], f="#22c55e", s=LIÑA, sw=1.1),
         poli([(x - 12, chan_y - 42), (x + 12, chan_y - 42), (x, chan_y - 66)], f="#15803d", s=LIÑA, sw=1.1)]
    return xiro_formas(f, inclina, x, chan_y) if inclina else f


def gorrión(x, y, e=1.0):
    return [elipse(x, y, 5.5 * e, 3.8 * e, f="#a16207", s=LIÑA, sw=.8),
            elipse(x + 4 * e, y - 2 * e, 3.2 * e, 2.8 * e, f="#b45309", s=LIÑA, sw=.7),
            poli([(x + 6.5 * e, y - 2.2 * e), (x + 9.5 * e, y - 1.2 * e), (x + 6.5 * e, y - .2 * e)], f="#f59e0b"),
            elipse(x + 4.8 * e, y - 2.6 * e, .7 * e, .7 * e, f=NEGRO),
            poli([(x - 4 * e, y - e), (x - 9 * e, y - 3.5 * e), (x - 8 * e, y + 1 * e)], f="#78350f")]


def peixe_f(x, y, cor="#38bdf8", e=1.0, espello=False):
    f = [elipse(x, y, 10 * e, 6.5 * e, f=cor, s=LIÑA, sw=1.0),
         poli([(x - 8 * e, y), (x - 15 * e, y - 6 * e), (x - 15 * e, y + 6 * e)], f=cor, s=LIÑA, sw=.9),
         elipse(x + 5 * e, y - 1.5 * e, 1.3 * e, 1.3 * e, f=BRANCO),
         elipse(x + 5.4 * e, y - 1.5 * e, .7 * e, .7 * e, f=NEGRO),
         ruta(f"M{x + 8 * e} {y + 1.5 * e} Q{x + 6 * e} {y + 3 * e} {x + 4 * e} {y + 2 * e}", s=LIÑA, sw=.8)]
    return poner(f, espello=True) if espello else f


def alga_ancha(x, y_base=88, h=52, w=14, inclina=0):
    f = [ruta(f"M{x} {y_base} Q{x - w} {y_base - h * .35} {x + w * .3} {y_base - h * .65} Q{x + w} {y_base - h * .85} {x} {y_base - h}", s="#16a34a", sw=w)]
    return xiro_formas(f, inclina, x, y_base) if inclina else f


def estrela_mar(cx, cy, r=7):
    return [poli([(cx, cy - r), (cx + r * .3, cy - r * .3), (cx + r, cy - r * .2), (cx + r * .4, cy + r * .25),
                  (cx + r * .6, cy + r), (cx, cy + r * .5), (cx - r * .6, cy + r), (cx - r * .4, cy + r * .25),
                  (cx - r, cy - r * .2), (cx - r * .3, cy - r * .3)], f="#f97316", s=LIÑA, sw=.9)]


def paraugas(cx, cy, aberto=True, cor="#facc15", ang=0):
    if aberto:
        f = [ruta(f"M{cx} {cy} L{cx} {cy + 26} Q{cx} {cy + 30} {cx - 5} {cy + 30}", s="#78350f", sw=2.0),
             poli([(cx - 22, cy + 4), (cx - 14, cy - 10), (cx, cy - 15), (cx + 14, cy - 10), (cx + 22, cy + 4)], f=cor, s=LIÑA, sw=1.3)]
    else:
        f = [ruta(f"M{cx} {cy - 8} L{cx} {cy + 26} Q{cx} {cy + 30} {cx - 5} {cy + 30}", s="#78350f", sw=2.0),
             poli([(cx - 5, cy + 16), (cx + 5, cy + 16), (cx, cy - 12)], f=cor, s=LIÑA, sw=1.2)]
    return xiro_formas(f, ang, cx, cy + 12) if ang else f


# ============================================================ 006 · ¿Quién sopla?
def b006_1():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + piñeiro(38, 86, inclina=14)
    f += liñas("M10 34 Q28 28 46 36 M8 48 Q26 42 42 50", "#94a3b8", 1.5)
    f += lua_icona(86, 92, 26, pose="de_pe", espello=False)
    f += bb(BEBE006, 128, 92, 42, boca="aberta")
    return f


def b006_2():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + piñeiro(38, 86, inclina=0)
    f += lua_icona(86, 92, 26, pose="sentada", espello=False)
    f += bb(BEBE006, 128, 92, 42, boca="o", ollos="grandes")
    return f


def b006_3():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + piñeiro(34, 86, inclina=16)
    f += [rrect(98, 72, 54, 5, 1, f="#b45309", s=LIÑA, sw=.9), rrect(108, 72, 5, 22, .6, f="#92400e"), rrect(138, 72, 5, 22, .6, f="#92400e")]
    f += lua_icona(76, 92, 26, pose="de_pe", espello=False)
    f += bb(BEBE006, 124, 94, 42, boca="aberta", man_e=(110, 74))
    f += [elipse(56, 68, 3, 1.8, f="#f59e0b"), elipse(68, 78, 3, 1.8, f="#ea580c")]
    return f


def b006_4():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + piñeiro(36, 86, inclina=0)
    for lx in [56, 68, 80]:
        f.append(elipse(lx, 88, 3.2, 1.8, f="#f59e0b", s=LIÑA, sw=.6))
    f += bb(BEBE006, 108, 92, 42, boca="o", ollos="grandes")
    f += [ruta("M108 58 Q114 48 122 52", s="#7c4a26", sw=2.4)]
    f += lua_icona(138, 92, 24, pose="sentada", espello=True)
    return f


def b006_5():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a")
    f += adulta(PAPA006, 52, 94, 78, boca="o")
    cx, cy, e = cabeza_de(52, 94, 78)
    f += franxa(cx, cy, e, "#5c3824")
    f += [elipse(cx - 5.5, cy + 4.5, 3.8, 3.0, f="#fda4af"), elipse(cx + 5.5, cy + 4.5, 3.8, 3.0, f="#fda4af")]
    f += liñas("M66 36 L86 42 M66 42 L88 48", "#38bdf8", 1.5)
    f += bb(BEBE006, 108, 94, 44, boca="aberta", man_e=(94, 64), man_d=(122, 64))
    return f


# ============================================================ 013 · El dedo que manda
def posto_013(maz=True, plat=True, pera=True):
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + [rrect(16, 46, 86, 48, 2, f="#b45309", s=LIÑA, sw=1.3), rrect(16, 18, 86, 10, 1, f="#92400e", s=LIÑA, sw=1.1)]
    if maz:
        f += [elipse(36, 44, 6.5, 6, f="#ef4444", s=LIÑA, sw=.9), ruta("M36 38 L37 34", s="#78350f", sw=1.2)]
    if plat:
        f += [ruta("M54 44 Q64 34 76 46", s="#facc15", sw=5.5), ruta("M54 44 Q64 34 76 46", s=LIÑA, sw=1.0)]
    if pera:
        f += [elipse(84, 15, 4.5, 5.5, f="#84cc16", s=LIÑA, sw=.9), elipse(84, 10, 3, 3.2, f="#84cc16")]
    return f


def cesta_013(x, y, maz=False, plat=False, pera=False):
    f = [rrect(x, y, 22, 14, 3, f="#d97706", s=LIÑA, sw=1.1), ruta(f"M{x + 2} {y} Q{x + 11} {y - 10} {x + 20} {y}", s="#92400e", sw=1.4)]
    if maz:
        f.append(elipse(x + 7, y + 1, 4.5, 4, f="#ef4444", s=LIÑA, sw=.7))
    if plat:
        f.append(ruta(f"M{x + 9} {y + 1} Q{x + 15} {y - 5} {x + 20} {y + 2}", s="#facc15", sw=3.5))
    if pera:
        f.append(elipse(x + 17, y + 1, 3.5, 4.2, f="#84cc16", s=LIÑA, sw=.7))
    return f


def b013_1():
    f = posto_013()
    f += adulta(AVOA013, 126, 95, 86, boca="sorriso", ba=((110, 56), (100, 58)))
    f += bb(BEBE013, 104, 78, 38, boca="aberta", man_e=(50, 44))
    f += cesta_013(114, 62)
    return f


def b013_2():
    f = posto_013(maz=False)
    f += adulta(AVOA013, 126, 95, 86, boca="sorriso")
    f += bb(BEBE013, 104, 78, 38, boca="aberta", man_e=(72, 42))
    f += cesta_013(114, 62, maz=True)
    return f


def b013_3():
    f = posto_013(maz=False, plat=False)
    f += adulta(AVOA013, 126, 95, 86, boca="sorriso")
    f += bb(BEBE013, 104, 78, 38, boca="aberta", man_e=(88, 18))
    f += cesta_013(114, 62, maz=True, plat=True)
    return f


def b013_4():
    f = fondo("#fef9c3") + chao(72, "#d6b084", "#9a734c") + [rrect(24, 66, 112, 24, 2, f="#92400e", s=LIÑA, sw=1.2)]
    f += adulta(AVOA013, 62, 92, 82, boca="sorriso", bd=((76, 56), (88, 56)))
    f += [ruta("M86 56 L94 56", s="#facc15", sw=4.5)]
    f += bb(BEBE013, 104, 88, 40, boca="sorriso", ollos="pechados")
    f += cesta_013(26, 56, maz=True, plat=False, pera=True)
    return f


def b013_5():
    f = posto_013(maz=False, plat=False, pera=False)
    f += adulta(FRUT013, 56, 86, 80, boca="aberta")
    cx, cy, e = cabeza_de(56, 86, 80)
    f += [elipse(cx + 1, cy + 1, 4.2, 4.0, f="#ef4444", s=LIÑA, sw=.8)]
    f += adulta(AVOA013, 126, 95, 86, boca="aberta")
    f += bb(BEBE013, 102, 78, 38, boca="aberta", man_e=(64, cy + 1))
    f += cesta_013(114, 62, maz=True, plat=True, pera=True)
    return f


# ============================================================ 018 · Primero las migas
def horta_018():
    return fondo("#bae6fd") + chao(68, "#4ade80", "#16a34a") + [rrect(0, 74, 160, 26, 0, f="#92400e")]


def b018_1():
    f = horta_018() + adulta(AVOA018, 126, 76, 76, boca="sorriso")
    f += [elipse(78, 86, 13, 4.5, f=BRANCO, s=LIÑA, sw=1.1)]
    for mx in [72, 77, 83]:
        f.append(elipse(mx, 85, 1.2, 1.0, f="#f59e0b"))
    f += gorrión(94, 72, 1.1) + gorrión(106, 62, 1.0)
    f += bb(NENO018, 42, 92, 44, boca="sorriso", man_d=(68, 80))
    return f


def b018_2():
    f = horta_018() + adulta(AVOA018, 128, 76, 76, boca="sorriso")
    f += [elipse(78, 86, 13, 4.5, f=BRANCO, s=LIÑA, sw=1.1)]
    f += gorrión(98, 28, 1.1) + gorrión(122, 22, 1.0)
    f += bb(NENO018, 42, 92, 44, boca="o", man_d=(56, 46))
    return f


def b018_3():
    f = horta_018() + adulta(AVOA018, 128, 76, 76, boca="sorriso")
    f += [elipse(78, 86, 13, 4.5, f=BRANCO, s=LIÑA, sw=1.1)]
    for mx in [72, 78, 84]:
        f.append(elipse(mx, 85, 1.3, 1.0, f="#f59e0b"))
    f += gorrión(72, 76, 1.1) + gorrión(88, 70, 1.0)
    f += bb(NENO018, 42, 92, 44, boca="aberta", man_d=(68, 80))
    return f


def b018_4():
    f = horta_018() + [elipse(78, 86, 13, 4.5, f=BRANCO, s=LIÑA, sw=1.1)]
    for mx in [73, 79, 85]:
        f.append(elipse(mx, 85, 1.3, 1.0, f="#f59e0b"))
    f += gorrión(118, 20, .85) + gorrión(138, 16, .8)
    f += bb(NENO018, 42, 92, 44, boca="aberta", man_d=(68, 78), man_e=(34, 42))
    return f


def b018_5():
    f = horta_018() + [rrect(0, 56, 160, 4, .5, f="#b45309"), rrect(26, 48, 4, 20, .4, f="#78350f"), rrect(128, 48, 4, 20, .4, f="#78350f")]
    f += gorrión(38, 52, .9) + gorrión(118, 52, .9)
    f += [elipse(78, 86, 13, 4.5, f=BRANCO, s=LIÑA, sw=1.1)]
    f += adulta(AVOA018, 108, 92, 72, boca="aberta", ba=((90, 58), (76, 50)), bd=((126, 58), (140, 50)))
    f += bb(NENO018, 42, 92, 44, boca="aberta", man_e=(48, 66), man_d=(48, 66))
    return f


# ============================================================ 019 · Cucú, pececito
def mar_019():
    return fondo("#7dd3fc") + [rrect(0, 78, 160, 22, 0, f="#fde68a")] + estrela_mar(130, 86, 7.5)


def b019_1():
    return mar_019() + peixe_f(48, 48, "#3b82f6", 1.35) + alga_ancha(112, 90, 56, 18)


def b019_2():
    f = mar_019() + [poli([(98, 54), (86, 46), (86, 62)], f="#3b82f6", s=LIÑA, sw=1.0)] + alga_ancha(112, 90, 56, 20)
    f += [elipse(76, 36, 3, 3, f=BRANCO, s="#0284c7", sw=.8), elipse(72, 26, 2.2, 2.2, f=BRANCO, s="#0284c7", sw=.8)]
    return f


def b019_3():
    f = mar_019()
    f += [elipse(74, 72, 24, 10, f="#f472b6", s=LIÑA, sw=1.2), elipse(74, 52, 24, 10, f="#f9a8d4", s=LIÑA, sw=1.2),
          elipse(68, 62, 2.6, 2.6, f=BRANCO), elipse(78, 62, 2.6, 2.6, f=BRANCO),
          elipse(68, 62, 1.2, 1.2, f=NEGRO), elipse(78, 62, 1.2, 1.2, f=NEGRO)]
    return f


def b019_4():
    f = mar_019() + alga_ancha(80, 90, 62, 20, inclina=8)
    f += liñas("M62 44 L54 40 M98 44 L106 40 M60 56 L52 56 M100 56 L108 56", "#0284c7", 1.5)
    for bx, by, r in [(68, 28, 3.2), (88, 22, 2.6), (76, 16, 2.2), (94, 34, 3.0)]:
        f.append(elipse(bx, by, r, r, f=BRANCO, s="#0284c7", sw=.8))
    return f


def b019_5():
    f = mar_019() + alga_ancha(82, 90, 56, 18)
    f += peixe_f(48, 42, "#3b82f6", 1.25, espello=True) + peixe_f(114, 38, "#facc15", 1.2)
    return f


# ============================================================ 020 · ¡Tilín!
def campana_020(x=80, y=22, ang=0):
    f = [ruta(f"M{x} 0 L{x} {y - 6}", s="#ef4444", sw=2.0),
         poli([(x - 8, y + 6), (x + 8, y + 6), (x + 5, y - 5), (x - 5, y - 5)], f="#facc15", s=LIÑA, sw=1.1),
         elipse(x, y + 7, 2.4, 2.4, f="#d97706")]
    return xiro_formas(f, ang, x, y - 5) if ang else f


def b020_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + campana_020(80, 22)
    f += lua_icona(80, 82, 28, pose="salto", espello=False)
    return f


def b020_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + campana_020(80, 22)
    f += bb(BEBE020, 62, 94, 44, boca="aberta", man_d=(74, 42))
    f += lua_icona(106, 82, 26, pose="salto", espello=True)
    return f


def b020_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + campana_020(80, 22, ang=18)
    f += adulta(PAPA020, 66, 95, 86, boca="sorriso", bd=((80, 48), (88, 44)))
    f += bb(BEBE020, 86, 68, 38, boca="aberta", man_e=(80, 28))
    f += lua_icona(128, 95, 24, pose="sentada", espello=True)
    return f


def b020_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + campana_020(80, 22, ang=-16)
    f += adulta(PAPA020, 62, 95, 86, boca="aberta")
    f += bb(BEBE020, 84, 70, 38, boca="aberta", man_e=(84, 44), man_d=(84, 44))
    f += lua_icona(124, 80, 28, pose="salto", espello=True)
    return f


def b020_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += adulta(PAPA020, 92, 95, 68, boca="o")
    cx, cy, e = cabeza_de(92, 95, 68)
    f += bb(BEBE020, 56, 95, 44, boca="aberta", man_d=(cx - 4, cy + 2))
    return f


# ============================================================ 024 · Brazos cortos
def arbore_gordo(cx=80, w=34):
    return [rrect(cx - w / 2, 26, w, 68, 3, f="#78350f", s=LIÑA, sw=1.4),
            elipse(cx, 18, 46, 22, f="#22c55e", s=LIÑA, sw=1.2)]


def b024_1():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + arbore_gordo(80, 38)
    f += cr(XIANA024, 42, 94, 52, boca="aberta", man_e=(26, 56), man_d=(58, 56))
    return f


def b024_2():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + arbore_gordo(80, 42)
    f += cr(XIANA024, 62, 94, 52, boca="recta", man_d=(92, 62), man_e=(56, 62))
    f += lua_icona(130, 94, 24, pose="sentada", espello=True)
    return f


def b024_3():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + arbore_gordo(80, 44)
    f += cr(XIANA024, 46, 94, 52, boca="aberta", man_d=(74, 62))
    f += cr(ANXO024, 114, 94, 52, boca="aberta", man_e=(86, 62))
    return f


def b024_4():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + arbore_gordo(80, 44)
    f += cr(XIANA024, 44, 94, 50, boca="aberta", man_d=(66, 62))
    f += cr(ANXO024, 80, 94, 50, boca="aberta", man_e=(66, 62), man_d=(94, 62))
    f += cr(SABELA024, 116, 94, 50, boca="aberta", man_e=(94, 62))
    return f


def b024_5():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a")
    f += adulta(AVOA024, 80, 94, 82, boca="aberta")
    f += cr(XIANA024, 24, 94, 48, boca="sorriso", man_d=(46, 62))
    f += cr(ANXO024, 52, 94, 46, boca="sorriso", man_e=(44, 62), man_d=(112, 62))
    f += cr(SABELA024, 134, 94, 48, boca="sorriso", man_e=(112, 62))
    return f


def b024_6():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + arbore_gordo(26, 26)
    f += adulta(AVOA024, 88, 94, 84, boca="aberta")
    f += cr(XIANA024, 72, 94, 50, boca="aberta", man_d=(94, 58))
    f += cr(ANXO024, 128, 94, 46, boca="sorriso")
    f += cr(SABELA024, 146, 94, 46, boca="sorriso")
    return f


# ============================================================ 026 · El paraguas que tiraba
def b026_1():
    f = fondo("#cbd5e1") + chao(74, "#94a3b8", "#475569")
    f += liñas("M16 26 L38 22 M12 42 L34 38", BRANCO, 1.4)
    f += cr(MARTINO026, 54, 94, 52, boca="sorriso", man_d=(66, 58)) + paraugas(66, 32, aberto=True)
    f += adulta(PAPA026, 118, 94, 86, boca="sorriso")
    return f


def b026_2():
    f = fondo("#cbd5e1") + chao(74, "#94a3b8", "#475569")
    for hx in [84, 98, 112]:
        f.append(elipse(hx, 90, 4, 2, f="#64748b"))
    f += paraugas(44, 34, aberto=True, ang=-24)
    f += cr(MARTINO026, 66, 94, 52, boca="o", man_e=(48, 50), inclina=-10)
    f += adulta(PAPA026, 130, 94, 86, boca="o")
    return f


def b026_3():
    f = fondo("#cbd5e1") + chao(74, "#94a3b8", "#475569")
    f += paraugas(38, 36, aberto=True, ang=-28)
    f += cr(MARTINO026, 64, 94, 52, boca="recta", man_e=(46, 54), man_d=(48, 56), inclina=-12)
    f += lua_icona(120, 94, 24, pose="de_pe", espello=True)
    return f


def b026_4():
    f = fondo("#cbd5e1") + chao(74, "#94a3b8", "#475569")
    for lx, ly in [(34, 36), (118, 28), (132, 48)]:
        f.append(elipse(lx, ly, 3.5, 2, f="#f59e0b"))
    f += cr(MARTINO026, 78, 94, 52, boca="o", man_d=(92, 60)) + paraugas(96, 48, aberto=False)
    return f


def b026_5():
    f = fondo("#cbd5e1") + chao(74, "#94a3b8", "#475569")
    f += adulta(PAPA026, 96, 94, 86, boca="o")
    f += [poli([(96, 42), (136, 58), (126, 86), (96, 78)], f="#64748b", s=LIÑA, sw=1.2)]
    f += cr(MARTINO026, 44, 94, 52, boca="aberta", man_d=(68, 56)) + paraugas(28, 52, aberto=False)
    return f


def b026_6():
    f = fondo("#cbd5e1") + chao(74, "#94a3b8", "#475569")
    f += adulta(PAPA026, 98, 94, 86, boca="sorriso", ba=((84, 54), (96, 62)))
    for by in [52, 60, 68]:
        f.append(elipse(98, by, 2.6, 2.6, f="#facc15", s=LIÑA, sw=.8))
    f += cr(MARTINO026, 46, 94, 52, boca="sorriso", man_e=(32, 60)) + paraugas(30, 52, aberto=False)
    f += lua_icona(134, 94, 24, pose="sentada", espello=True)
    return f


ESCENAS = {
    "conto_006_o_vento_que_sopraba_1": (b006_1, "vento e piñeiro"),
    "conto_006_o_vento_que_sopraba_2": (b006_2, "quietos sen vento"),
    "conto_006_o_vento_que_sopraba_3": (b006_3, "bebé dóbrase"),
    "conto_006_o_vento_que_sopraba_4": (b006_4, "follas quietas"),
    "conto_006_o_vento_que_sopraba_5": (b006_5, "papá sopra"),
    "conto_013_a_cesta_de_froitas_d_1": (b013_1, "sinala mazá"),
    "conto_013_a_cesta_de_froitas_d_2": (b013_2, "sinala plátano"),
    "conto_013_a_cesta_de_froitas_d_3": (b013_3, "sinala pera"),
    "conto_013_a_cesta_de_froitas_d_4": (b013_4, "proba plátano"),
    "conto_013_a_cesta_de_froitas_d_5": (b013_5, "nariz vermello"),
    "conto_018_a_sementeira_na_hort_1": (b018_1, "migas e pardais"),
    "conto_018_a_sementeira_na_hort_2": (b018_2, "prato baleiro"),
    "conto_018_a_sementeira_na_hort_3": (b018_3, "máis migas"),
    "conto_018_a_sementeira_na_hort_4": (b018_4, "mira ao ceo"),
    "conto_018_a_sementeira_na_hort_5": (b018_5, "avoa paxaro"),
    "conto_019_o_peixi_o_azul_que_n_1": (b019_1, "peixe azul"),
    "conto_019_o_peixi_o_azul_que_n_2": (b019_2, "cola asoma"),
    "conto_019_o_peixi_o_azul_que_n_3": (b019_3, "na cuncha"),
    "conto_019_o_peixi_o_azul_que_n_4": (b019_4, "alga treme"),
    "conto_019_o_peixi_o_azul_que_n_5": (b019_5, "dous peixes"),
    "conto_020_o_gran_sol_que_despi_1": (b020_1, "lúa e campaíña"),
    "conto_020_o_gran_sol_que_despi_2": (b020_2, "bebé estira"),
    "conto_020_o_gran_sol_que_despi_3": (b020_3, "papá levanta"),
    "conto_020_o_gran_sol_que_despi_4": (b020_4, "palmas"),
    "conto_020_o_gran_sol_que_despi_5": (b020_5, "nariz de papá"),
    "conto_024_a__rbore_vella_de_ca_1": (b024_1, "tronco gordo"),
    "conto_024_a__rbore_vella_de_ca_2": (b024_2, "estirar brazos"),
    "conto_024_a__rbore_vella_de_ca_3": (b024_3, "un amigo"),
    "conto_024_a__rbore_vella_de_ca_4": (b024_4, "tres nenos"),
    "conto_024_a__rbore_vella_de_ca_5": (b024_5, "corro avoa"),
    "conto_024_a__rbore_vella_de_ca_6": (b024_6, "abrazo avoa"),
    "conto_026_o_vento_que_levou_o_1": (b026_1, "paraugas amarelo"),
    "conto_026_o_vento_que_levou_o_2": (b026_2, "tira para atrás"),
    "conto_026_o_vento_que_levou_o_3": (b026_3, "aperta forte"),
    "conto_026_o_vento_que_levou_o_4": (b026_4, "paraugas pechado"),
    "conto_026_o_vento_que_levou_o_5": (b026_5, "abrigo vela"),
    "conto_026_o_vento_que_levou_o_6": (b026_6, "tres botóns"),
}
