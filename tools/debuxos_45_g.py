#!/usr/bin/env python3
"""Láminas dos contos 151 a 155 (de 4 a 5 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import sol_grande, gota_auga
from debuxos_23_a import bigote
from debuxos_23_c import armazon_lentes
from debuxos_45_a import cr4, cr4_s, lua_pano, ANTIA, BRAIS, MESTRA121
from debuxos_45_c import MARTINO132
from debuxos_45_d import DANIELA
from debuxos_45_f import cangrexo

# ------------------------------------------------------------ personaxes
XOEL151 = dict(pel="#f6c39a", pelo="punta", cor_pelo="#6e4426", roupa="#3f9a5e", curtas=True, pantalon="#3f9a5e", zapatos="#f6c39a")
PAPA151 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#efba90", curtas=True, pantalon="#2f6fc4", zapatos="#efba90")

HUGO152 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e", gorro="#e2574c")
PAPA152 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#4a2c1a", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")

BRAIS153 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#f97316", pantalon="#334155", zapatos="#3f2b1e")
AVO153 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#cbd5e1", pantalon="#4b5563", zapatos="#3f2b1e", gorro="#64748b")

SABELA154 = dict(pel="#f6c39a", pelo="trenzas", cor_pelo="#4a2c1a", lazo="#e2574c", roupa="#f5c443", pantalon="#3c5a80", zapatos="#3f2b1e")
XIAN154 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
PAPA154 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#4b9c5c", pantalon="#475569", zapatos="#3f2b1e")
PAPA155 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#9ca3af", roupa="#efba90", curtas=True, pantalon="#3b82f6", zapatos="#efba90", bufanda=BRANCO)


# ------------------------------------------------------------ axudas propias
def barco_papel(x, y, t=1.0):
    return poner([poli([(-11, 2), (11, 2), (7, 7), (-7, 7)], f=BRANCO, s=LIÑA, sw=1.1),
                  poli([(-6, 2), (0, -7), (6, 2)], f="#f1f5f9", s=LIÑA, sw=1.1)], e=t, dx=x, dy=y)


def botella_p(x, y, t=1.0, xiro=0):
    f = [rrect(-3.2, -5, 6.4, 12, 1.5, f="#bae6fd", s=LIÑA, sw=1.0),
         rrect(-1.8, -8, 3.6, 3.2, .5, f="#3b82f6")]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def colector_amarelo(x, y):
    return [rrect(x - 14, y - 24, 28, 34, 2, f="#f5c443", s=LIÑA, sw=1.4),
            rrect(x - 16, y - 28, 32, 6, 1.5, f="#eab308", s=LIÑA, sw=1.3)] + botella_p(x, y - 7, .75)


def peixino(x, y, t=1.0):
    return poner([elipse(0, 0, 4.6, 2.2, f="#cbd5e1", s=LIÑA, sw=.8),
                  poli([(-4, 0), (-7, -2.5), (-7, 2.5)], f="#94a3b8"),
                  elipse(2.6, -.5, .6, .6, f=NEGRO)], e=t, dx=x, dy=y)


def gafas_buceo(x, y, r=4.2):
    return [elipse(x - r, y, r, r * .8, f="#bae6fdaa", s="#0284c7", sw=1.5),
            elipse(x + r, y, r, r * .8, f="#bae6fdaa", s="#0284c7", sw=1.5)]


def barreno(x, y, w=64, h=22, auga="#38bdf8"):
    return [rrect(x - w / 2, y - h, w, h, 3, f="#2563eb", s=LIÑA, sw=1.5),
            elipse(x, y - h, w / 2 - 2, 5.5, f=auga, s="#1d4ed8", sw=1.1)]


def sandia(x, y, rx=16, ry=12):
    return [elipse(x, y, rx, ry, f="#16a34a", s=LIÑA, sw=1.5),
            ruta(f"M{x-8} {y-ry+2} Q{x-10} {y} {x-8} {y+ry-2} M{x} {y-ry+1} L{x} {y+ry-1} M{x+8} {y-ry+2} Q{x+10} {y} {x+8} {y+ry-2}",
                 s="#14532d", sw=2.0)]


def pota_vapor(x, y, tapa_inclinada=False):
    f = [rrect(x - 16, y - 10, 32, 20, 2.5, f="#64748b", s=LIÑA, sw=1.5),
         ruta(f"M{x-8} {y-14} Q{x-11} {y-22} {x-7} {y-30} M{x} {y-14} Q{x+3} {y-22} {x} {y-30} M{x+8} {y-14} Q{x+5} {y-22} {x+8} {y-30}",
              s="#94a3b8", sw=1.8)]
    if tapa_inclinada:
        f += xiro_formas([rrect(x - 18, y - 22, 36, 5, 2, f="#bae6fd", s=LIÑA, sw=1.2)], -18, x, y - 20)
    else:
        f += [rrect(x - 18, y - 14, 36, 5, 2, f="#bae6fd", s=LIÑA, sw=1.2)]
    return f


# ============================================================ 151 · A auga turbia de Xoel
def conto_151_s3_1():
    f = fondo("#cfe9fa") + [rrect(0, 58, 160, 42, 0, f="#a16207"), rrect(0, 82, 160, 18, 0, f="#f3d28f")]
    f += cr4(XOEL151, 56, 86, 54, boca="o") + gafas_buceo(56, 50, 3.8)
    f += adulta(PAPA151, 114, 92, 74, ((102, 60), (98, 70)), ((126, 60), (130, 70)), cadeira=(112, 78), mira=(-1, .2), boca="sorriso")
    return f


def conto_151_s3_2():
    f = fondo("#cfe9fa") + [rrect(0, 54, 160, 18, 0, f="#3a92c4")] + chao(70, "#f3d28f", "#c49a52")
    for ax in (68, 92, 114):
        f.append(elipse(ax, 88, 9, 3.5, f="#365314"))
    f += cr4(XOEL151, 46, 94, 56, man_d=(68, 82), boca="o") + gafas_buceo(46, 50, 3.2)
    f += adulta(PAPA151, 128, 94, 82, ((114, 56), (104, 24)), ((140, 58), (142, 68)), mira=(-1, .1), boca="sorriso")
    return f


def conto_151_s3_3():
    f = fondo("#cfe9fa") + [rrect(0, 58, 160, 42, 0, f="#38bdf8")]
    f += [elipse(80, 88, 28, 11, f="#92400e88"), elipse(80, 78, 20, 9, f="#92400e66")]
    f += cr4(XOEL151, 80, 86, 56, boca="o", ollos="grandes") + gafas_buceo(80, 48, 3.6)
    return f


def conto_151_s3_4():
    f = fondo("#cfe9fa") + [rrect(0, 58, 160, 22, 0, f="#38bdf8")] + chao(78, "#f3d28f", "#c49a52")
    f += cr4_s(XOEL151, 56, 86, 52, man_e=(48, 70), man_d=(64, 70), boca="recta")
    f += adulta(PAPA151, 102, 86, 72, ((92, 56), (92, 68)), ((112, 56), (112, 68)), cadeira=(102, 72), mira=(-1, .1), boca="recta")
    f += lua_pano(140, 94, 20, ollos="abertos")
    return f


def conto_151_s3_5():
    f = fondo("#38bdf8") + [rrect(0, 74, 160, 26, 0, f="#f3d28f"), elipse(48, 86, 7, 4, f="#fecdd3"), elipse(124, 88, 6, 4, f=BRANCO)]
    for fx, fy in [(62, 56), (78, 52), (94, 58), (110, 54), (86, 66)]:
        f += peixino(fx, fy, 1.1)
    f += cr4(XOEL151, 30, 84, 48, boca="aberta", ollos="risa") + gafas_buceo(30, 50, 3.4)
    return f


def conto_151_s3_6():
    f = fondo("#cfe9fa") + [rrect(0, 58, 160, 42, 0, f="#38bdf8")]
    f += [elipse(114, 82, 26, 10, f="#92400e88")] + gota_auga(94, 48, .75) + gota_auga(134, 46, .75)
    f += adulta(PAPA151, 114, 80, 74, ((100, 44), (96, 32)), ((128, 44), (132, 32)), mira=(-1, .2), boca="aberta", ollos="risa")
    f += cr4(XOEL151, 44, 86, 56, man_e=(38, 66), man_d=(50, 66), mira=(1, 0), boca="triste")
    return f


def conto_151_s3_7():
    f = fondo("#cfe9fa") + [rrect(0, 60, 160, 40, 0, f="#38bdf8")]
    f += adulta(PAPA151, 108, 90, 80, ((96, 54), (94, 66)), ((120, 54), (122, 66)), mira=(0, .1), boca="o", ollos="grandes")
    f += cangrexo(98, 92, .85) + peixino(68, 76, .9) + peixino(56, 80, .85)
    f += cr4(XOEL151, 38, 86, 54, boca="aberta", ollos="risa") + gafas_buceo(38, 50, 3.4)
    return f


# ============================================================ 152 · Praia limpa
def conto_152_s4_1():
    f = fondo("#cfe9fa") + [rrect(0, 54, 160, 14, 0, f="#38bdf8")] + chao(66, "#f3d28f", "#c49a52")
    f += botella_p(84, 86, 1.0, 45) + botella_p(116, 82, 1.0, -30) + botella_p(136, 74, .9, 75)
    f += cr4(HUGO152, 44, 94, 58, man_e=(32, 74), man_d=(58, 72), boca="triste")
    return f


def conto_152_s4_2():
    f = fondo("#cfe9fa") + [rrect(0, 52, 160, 14, 0, f="#38bdf8")] + chao(64, "#f3d28f", "#c49a52")
    # 3 pasos debuxados na area
    f += [rrect(58, 76, 16, 14, 2, f=None, s="#92400e", sw=1.4),
          rrect(82, 76, 16, 14, 2, f=None, s="#92400e", sw=1.4),
          rrect(106, 76, 16, 14, 2, f=None, s="#92400e", sw=1.4)]
    f += cr4_s(HUGO152, 36, 94, 54, man_d=(58, 80), boca="sorriso")
    f += cr4(DANIELA, 134, 94, 56, boca="o")
    return f


def conto_152_s4_3():
    f = fondo("#cfe9fa") + [rrect(0, 52, 160, 14, 0, f="#38bdf8")] + chao(64, "#f3d28f", "#c49a52")
    f += colector_amarelo(126, 82)
    f += cr4(HUGO152, 86, 94, 56, man_d=(112, 72), boca="aberta", ollos="risa")
    f += cr4(MARTINO132, 34, 94, 54, man_d=(48, 76), boca="aberta", ollos="risa") + [rrect(44, 72, 18, 22, 4, f="#94a3b8", s=LIÑA, sw=1.2)]
    return f


def conto_152_s4_4():
    f = fondo("#cfe9fa") + [rrect(0, 52, 160, 14, 0, f="#38bdf8")] + chao(64, "#f3d28f", "#c49a52") + colector_amarelo(124, 82)
    f += cr4(DANIELA, 82, 94, 56, man_e=(70, 70), man_d=(94, 70), boca="aberta", ollos="risa") + botella_p(70, 68, .85) + botella_p(94, 68, .85)
    f += [rrect(16, 76, 28, 18, 4, f="#94a3b8", s=LIÑA, sw=1.2)] + lua_pano(38, 92, 22, ollos="abertos")
    return f


def conto_152_s4_5():
    f = fondo("#cfe9fa") + sol_grande(134, 16, 8) + [rrect(0, 52, 160, 14, 0, f="#38bdf8")] + chao(64, "#fde68a", "#c49a52")
    f += colector_amarelo(136, 82)
    f += cr4(HUGO152, 42, 94, 56, man_e=(26, 58), man_d=(58, 58), boca="aberta", ollos="risa", brazos="arriba")
    f += cr4(MARTINO132, 74, 94, 54, man_e=(66, 66), man_d=(82, 66), boca="aberta", ollos="risa") + palmas(74, 60, MARTINO132["pel"], .18)
    f += cr4(DANIELA, 102, 94, 54, boca="sorriso")
    return f


def conto_152_s4_6():
    f = fondo("#cfe9fa") + chao(64, "#fde68a", "#c49a52") + colector_amarelo(128, 82)
    f += adulta(PAPA152, 52, 94, 82, ((40, 58), (38, 68)), ((64, 56), (56, 36)), mira=(0, -.2), boca="o")
    cx, cy, e = cabeza_de(52, 94, 82)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += botella_p(56, 32, .85, -35)
    f += cr4(HUGO152, 94, 94, 56, man_d=(114, 68), boca="recta")
    return f


def conto_152_s4_7():
    f = fondo("#cfe9fa") + chao(64, "#fde68a", "#c49a52")
    f += adulta(PAPA152, 58, 94, 76, ((46, 60), (44, 70)), ((70, 62), (76, 86)), cadeira=(58, 80), mira=(1, .3), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(58, 94, 76)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += [rrect(72, 82, 9, 9, 2, f="#22c55e", s=LIÑA, sw=1.0), rrect(80, 90, 9, 5, 1, f="#f472b6")]
    f += cr4(HUGO152, 108, 94, 56, boca="sorriso") + cr4(DANIELA, 138, 94, 54, boca="aberta", ollos="risa")
    return f


# ============================================================ 153 · A sandía que flota
def conto_153_s1_1():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + barreno(80, 94, 66, 22)
    f += cr4(BRAIS153, 36, 94, 56, man_d=(52, 68), boca="sorriso") + [rrect(46, 62, 18, 14, 1, f=BRANCO, s=LIÑA, sw=1.1)]
    f += adulta(AVO153, 130, 94, 78, ((118, 60), (116, 70)), ((142, 60), (144, 70)), cadeira=(128, 80), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(130, 94, 78)
    f += bigote(cx, cy, e, BRANCO)
    return f


def conto_153_s1_2():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + barreno(80, 94, 72, 26)
    # pedriña pequena no fondo!
    f += [elipse(80, 88, 5.2, 3.6, f="#475569", s=LIÑA, sw=1.1)]
    f += cr4(BRAIS153, 40, 94, 56, inclina=8, mira=(1, .3), boca="o", ollos="grandes")
    f += adulta(AVO153, 126, 94, 80, ((112, 60), (108, 70)), ((138, 60), (140, 70)), mira=(-1, .2), boca="o")
    cx, cy, e = cabeza_de(126, 94, 80)
    f += bigote(cx, cy, e, BRANCO)
    return f


def conto_153_s1_3():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + barreno(80, 94, 72, 26)
    # cortiza gorda flotando e pedriña no fondo
    f += [elipse(66, 88, 4.5, 3.2, f="#475569"), rrect(80, 62, 16, 12, 3, f="#c48a4a", s=LIÑA, sw=1.3)]
    f += cr4(BRAIS153, 40, 94, 56, man_d=(82, 62), boca="aberta", ollos="risa")
    f += adulta(AVO153, 128, 94, 80, ((114, 58), (102, 62)), ((140, 58), (142, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(128, 94, 80)
    f += bigote(cx, cy, e, BRANCO)
    return f


def conto_153_s1_4():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + barreno(98, 94, 58, 22) + [rrect(94, 68, 12, 9, 2, f="#c48a4a", s=LIÑA, sw=1.1)]
    f += cr4(BRAIS153, 38, 94, 56, man_d=(56, 68), boca="sorriso") + [rrect(50, 62, 18, 14, 1, f=BRANCO, s=LIÑA, sw=1.1), ruta("M53 66 L65 72", s="#e2574c", sw=1.4)]
    f += lua_pano(78, 92, 22, ollos="abertos")
    return f


def conto_153_s1_5():
    f = fondo("#cfe9fa") + sol_grande(134, 16, 8) + chao(66, "#d4d9c9", "#9ba38f") + barreno(80, 94, 72, 24)
    # barco de papel con cortiza dentro e a súa sombra abaixo
    f += [elipse(80, 88, 12, 3.2, f="#0369a155")] + barco_papel(80, 64, 1.1) + [rrect(76, 58, 8, 6, 1.5, f="#c48a4a", s=LIÑA, sw=.9)]
    f += [elipse(132, 94, 5.2, 3.5, f="#475569")]
    f += cr4(BRAIS153, 34, 94, 56, boca="sorriso")
    return f


def conto_153_s1_6():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + barreno(96, 94, 66, 22)
    f += adulta(AVO153, 96, 94, 82, ((82, 52), (82, 42)), ((110, 52), (110, 42)), mira=(0, .1), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(96, 94, 82)
    f += bigote(cx, cy, e, BRANCO)
    f += sandia(96, 38, 18, 13)
    f += cr4(BRAIS153, 34, 94, 56, man_e=(26, 74), man_d=(42, 74), boca="sorriso")
    return f


def conto_153_s1_7():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + barreno(96, 94, 68, 22)
    # sandía xigante flotando e salpicando!
    f += sandia(96, 68, 18, 12) + gota_auga(72, 56, .65) + gota_auga(120, 54, .65)
    f += adulta(AVO153, 132, 94, 82, ((120, 58), (118, 68)), ((144, 58), (146, 68)), mira=(-1, .2), boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(132, 94, 82)
    f += bigote(cx, cy, e, BRANCO)
    f += cr4(BRAIS153, 36, 94, 56, man_d=(62, 68), boca="aberta", ollos="risa")
    return f


# ============================================================ 154 · A carreira de barcos
def conto_154_s2_1():
    f = fondo("#cfe9fa") + chao(64, "#85c26f", "#5e9c4a") + [rrect(0, 74, 160, 18, 0, f="#38bdf8")]
    f += barco_papel(68, 78, .95) + barco_papel(108, 78, .95)
    f += cr4_s(SABELA154, 42, 76, 50, boca="o") + cr4_s(XIAN154, 130, 76, 50, boca="sorriso")
    f += adulta(PAPA154, 88, 74, 66, ((78, 52), (76, 62)), ((98, 52), (100, 62)), cadeira=(88, 64), boca="sorriso")
    return f


def conto_154_s2_2():
    f = fondo("#cfe9fa") + chao(64, "#85c26f", "#5e9c4a") + [rrect(0, 74, 160, 18, 0, f="#38bdf8")]
    f += barco_papel(76, 78, 1.0) + liñas("M62 82 L52 82", "#e2574c", 1.5)
    f += cr4_s(SABELA154, 42, 78, 52, boca="o") + [elipse(36, 56, 3.6, 2.6, f="#ef4444bb"), elipse(48, 56, 3.6, 2.6, f="#ef4444bb")]
    f += cr4(XIAN154, 124, 78, 52, boca="aberta", ollos="risa")
    return f


def conto_154_s2_3():
    f = fondo("#38bdf8") + [elipse(132, 72, 14, 9, f="#94a3b8"), elipse(146, 66, 12, 8, f="#64748b")]
    # folla seca flotando coa corrente cara ás pedras
    f += [ruta("M62 56 Q78 44 92 56 Q78 68 62 56 Z", f="#d97706", s=LIÑA, sw=1.3)]
    f += liñas("M98 56 L118 56 M112 52 L118 56 L112 60", BRANCO, 1.8)
    f += cr4_s(SABELA154, 30, 86, 52, boca="o", ollos="grandes")
    return f


def conto_154_s2_4():
    f = fondo("#cfe9fa") + chao(64, "#85c26f", "#5e9c4a") + [rrect(0, 74, 160, 18, 0, f="#38bdf8")]
    f += adulta(PAPA154, 128, 78, 72, ((116, 50), (118, 66)), ((140, 52), (142, 62)), boca="sorriso")
    f += [ruta("M118 64 L118 82", s="#7a4c21", sw=2.6)] + barco_papel(52, 78, .95)
    f += cr4(SABELA154, 42, 76, 52, boca="aberta", ollos="risa") + cr4(XIAN154, 86, 76, 52, boca="o")
    return f


def conto_154_s2_5():
    f = fondo("#cfe9fa") + chao(64, "#85c26f", "#5e9c4a") + [rrect(0, 74, 160, 18, 0, f="#38bdf8")]
    f += barco_papel(68, 78, .95) + barco_papel(106, 78, .95)
    f += cr4(SABELA154, 42, 72, 50, boca="aberta", ollos="risa") + cr4(XIAN154, 102, 72, 50, boca="aberta", ollos="risa")
    f += lua_pano(138, 74, 22, ollos="abertos")
    return f


def conto_154_s2_6():
    f = fondo("#cfe9fa") + chao(64, "#85c26f", "#5e9c4a") + [rrect(0, 74, 160, 18, 0, f="#38bdf8")]
    f += cr4(XIAN154, 114, 78, 56, boca="triste") + barco_papel(108, 82, .95)
    f += [elipse(108, 54, 3.4, 2.4, f="#ef4444bb"), elipse(120, 54, 3.4, 2.4, f="#ef4444bb")]
    f += cr4(SABELA154, 44, 76, 56, man_d=(72, 68), boca="sorriso")
    return f


def conto_154_s2_7():
    f = fondo("#cfe9fa") + [poli([(0, 26), (160, 96), (0, 96)], f="#78b85c", s=LIÑA, sw=1.3)]
    # fío de auga baixando pola costa ata o cu de papá!
    f += [ruta("M42 48 Q74 62 96 74 Q112 80 124 88", s="#38bdf8", sw=3.6)]
    f += cr4(SABELA154, 28, 46, 44, man_d=(42, 42), boca="aberta", ollos="risa") + [rrect(36, 38, 12, 9, 2, f="#22c55e", s=LIÑA, sw=1.0)]
    f += adulta(PAPA154, 126, 86, 72, ((114, 52), (112, 62)), ((138, 52), (140, 62)), mira=(-1, .2), boca="o", ollos="grandes")
    f += [elipse(126, 86, 14, 5, f="#1d4ed8")]
    return f


# ============================================================ 155 · O ciclo da auga
def conto_155_s3_1():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68) + [rrect(16, 14, 56, 42, 2, f="#94a3b8", s=LIÑA, sw=1.5)]
    for gx, gy in [(28, 24), (42, 30), (56, 22), (34, 42), (52, 44)]:
        f += gota_auga(gx, gy, .45, "#bae6fd")
    f += cr4(ANTIA, 68, 95, 58, boca="o", ollos="grandes")
    f += cr4(BRAIS, 124, 95, 58, man_e=(116, 74), man_d=(132, 74), boca="recta")
    return f


def conto_155_s3_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22) + pota_vapor(80, 62, tapa_inclinada=False)
    f += adulta(MESTRA121, 126, 95, 82, ((112, 56), (98, 46)), ((138, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += cr4_s(ANTIA, 32, 95, 52, boca="o") + cr4_s(BRAIS, 56, 95, 50, boca="o")
    return f


def conto_155_s3_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22) + pota_vapor(74, 62, tapa_inclinada=True)
    f += [rrect(94, 60, 12, 14, 1.5, f="#dbeafe", s=LIÑA, sw=1.1)]
    for gy in (48, 54, 60):
        f += gota_auga(98, gy, .4)
    f += adulta(MESTRA121, 126, 95, 82, ((112, 56), (92, 42)), ((138, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += cr4_s(ANTIA, 34, 95, 54, boca="o", ollos="grandes")
    return f


def conto_155_s3_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22) + pota_vapor(70, 62, tapa_inclinada=True)
    f += [rrect(96, 60, 12, 14, 1.5, f="#dbeafe", s=LIÑA, sw=1.1)]
    f += cr4(ANTIA, 40, 95, 56, man_d=(72, 44), boca="aberta", ollos="risa")
    f += cr4(BRAIS, 122, 95, 56, boca="recta") + lua_pano(144, 68, 20, ollos="abertos")
    return f


def conto_155_s3_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(16, 16, 48, 34, 2, f="#cbd5e1", s=LIÑA, sw=1.4), elipse(40, 30, 14, 7, f="#64748b")]
    f += cr4(ANTIA, 66, 95, 56, man_e=(48, 44), boca="aberta", ollos="risa")
    f += cr4(BRAIS, 102, 95, 56, boca="o")
    f += adulta(MESTRA121, 134, 95, 82, ((122, 58), (120, 68)), ((146, 58), (148, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(134, 95, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_155_s3_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # cartolina grande co ciclo da auga + señor da regadeira nunha esquina!
    f += [rrect(44, 22, 72, 48, 2, f=BRANCO, s=LIÑA, sw=1.5),
          rrect(48, 56, 64, 10, 1, f="#3b82f6"), elipse(80, 34, 16, 7, f="#94a3b8"),
          ruta("M58 52 L64 40 M96 42 L96 54", s="#0284c7", sw=1.8),
          # señor da regadeira
          elipse(104, 30, 3.2, 3.2, f="#efba90"), rrect(101, 33, 6, 7, 1, f="#e2574c")]
    f += cr4(BRAIS, 126, 95, 56, man_e=(106, 36), boca="aberta", ollos="risa")
    f += cr4(ANTIA, 32, 95, 56, boca="sorriso")
    return f


def conto_155_s3_7():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68)
    # vapor branco e pinga caendo na calva de papá!
    f += [elipse(80, 18, 24, 9, f="#ffffffcc"), elipse(110, 26, 20, 8, f="#ffffffcc")]
    f += gota_auga(98, 28, .65)
    f += adulta(PAPA155, 98, 95, 82, ((86, 58), (84, 68)), ((110, 58), (112, 68)), mira=(0, -.5), boca="o", ollos="grandes")
    f += cr4(ANTIA, 38, 95, 58, man_d=(84, 38), boca="aberta", ollos="risa")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "151_s3": ("Xoel coas gafas na auga marrón turbia.", "Montóns de algas esparcidas na praia.",
               "Nube marrón de area arredor do pé de Xoel.", "Xoel e papá quietos coma estatuas.",
               "Auga clara cun banco de cinco peixiños.", "Papá salpicando e nube marrón de area.",
               "Cangrexo diminuto no pé de papá."),
    "152_s4": ("Botellas na area e unha onda traendo máis.", "Hugo debuxa os tres pasos do plan na area.",
               "Colector amarelo co debuxo da botella.", "Lúa mete a pata no saco aberto.",
               "Praia limpa e brillante co colector amarelo.", "Papá bebe da botella e Hugo sinala o colector.",
               "Papá cunha luva pequena en dous dedos."),
    "153_s1": ("Brais e o avó xunto ao barreño azul.", "A pedriña pequena no fondo do barreño.",
               "A cortiza gorda flota e a pedriña está abaixo.", "Brais risca a lista e Lúa toca a cortiza.",
               "Barco de papel con cortiza e sombra no fondo.", "O avó levanta a sandía enorme.",
               "A sandía xigante flota salpicando."),
    "154_s2": ("Dous barcos de papel no regato.", "Sabela coas meixelas vermellas e o barco atrás.",
               "Folla seca indo soa coa corrente.", "Papá move a meta río abaixo.",
               "Dous barcos baixando e Lúa na beira.", "O barco de Xián pegado aos seus pés.",
               "A auga baixa da regadeira ao cu de papá."),
    "155_s3": ("Gotas de choiva no cristal da aula.", "Pota con vapor e tapa fría.",
               "Tapa inclinada con gotas caendo ao vaso.", "Antía segue o camiño da auga co dedo.",
               "Antía sinala as nubes pola fiestra.", "Cartolina do ciclo co señor da regadeira.",
               "Gota caendo na calva de papá no baño."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
