#!/usr/bin/env python3
"""Láminas dos contos 121 a 125 (de 4 a 5 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import gota_auga, lavabo, escuma
from debuxos_23_a import bigote, bloque, NOA44
from debuxos_23_c import armazon_lentes, osito, coxin_am
from debuxos_23_d import IRIA
from debuxos_23_e import espello_bano


# ------------------------------------------------------------ axudas 4-5
def cr4(asp, x, chan_y, alto=58, **kw):
    """Criatura de 4 a 5 anos (alto 56 a 62)."""
    return persoa(x, chan_y, alto, **dict(asp, **kw))


def cr4_s(asp, x, chan_y, alto=58, **kw):
    e = alto / 92.0
    kw.setdefault("pe_e", (x - 16 * e, chan_y - 2))
    kw.setdefault("pe_d", (x + 16 * e, chan_y - 2))
    return persoa(x, chan_y, alto, cadeira=(x, chan_y - 8 * e), **dict(asp, **kw))


def lua_pano(x, chan_y, alto=24, **kw):
    """Lúa co seu pano vermello dos contos de 4 a 5 anos."""
    f = lua_icona(x, chan_y, alto, **kw)
    sy = chan_y - alto * .48
    f += [poli([(x - alto * .2, sy), (x + alto * .2, sy), (x, sy + alto * .24)], f="#e2574c", s=LIÑA, sw=1.0)]
    return f


def culler_pau(x, y, xiro=0, t=1.0):
    f = [rrect(-1.8, -14, 3.6, 26, 1.2, f="#c48a4a", s=LIÑA, sw=1.1),
         elipse(0, -16, 4.4, 5.6, f="#c48a4a", s=LIÑA, sw=1.2)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def cunca_auga(x, y, chea=True, cor="#60a5fa"):
    f = [rrect(x - 6, y - 9, 12, 10, 1.5, f=BRANCO, s=LIÑA, sw=1.2),
         ruta(f"M{x+6} {y-7} Q{x+10} {y-4} {x+6} {y-1}", s=LIÑA, sw=1.1)]
    if chea:
        f.append(rrect(x - 5, y - 7, 10, 3.2, .5, f=cor))
    return f


def venda(x, y, gorda=False, molhada=False, cor="#f8fafc"):
    h = 9 if gorda else 4.2
    f = [rrect(x - 10, y - h / 2, 20, h, 2, f="#93c5fd" if molhada else cor, s=LIÑA, sw=1.1)]
    if gorda:
        f.append(ruta(f"M{x-7} {y} L{x+7} {y}", s="#64748b", sw=1.0))
    if molhada:
        f += gota_auga(x - 4, y + 7, .45) + gota_auga(x + 4, y + 8, .45)
    return f


def peza_puzle(x, y, cor="#3b82f6", xiro=0, t=1.0):
    f = [rrect(-7, -7, 14, 14, 2, f=cor, s=LIÑA, sw=1.3),
         elipse(0, -8.5, 3.2, 3.2, f=cor, s=LIÑA, sw=1.1)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def puzle_chan(x=54, y=76, w=56, h=20):
    return [rrect(x, y, w, h, 2, f="#fef3c7", s=LIÑA, sw=1.4),
            rrect(x + 4, y + 3, 14, 14, 2, f="#e2574c"),
            rrect(x + 21, y + 3, 14, 14, 2, f="#f5c443"),
            # oco da peza azul ao revés
            rrect(x + 38, y + 3, 14, 14, 2, f="#94a3b8", s=LIÑA, sw=1.0),
            elipse(x + 45, y + 18, 2.8, 2.8, f="#94a3b8")]


# ------------------------------------------------------------ personaxes
ANTIA = dict(pel="#f6c39a", pelo="curto", cor_pelo="#c2531f", roupa="#3f9a5e", pantalon="#3c5a80", zapatos="#5a3a2a")
BRAIS = dict(pel="#f7c9a4", pelo="curto", cor_pelo="#6e4426", roupa="#7f1d1d", pantalon="#4b5563", zapatos="#3f2b1e", lentes=True)
MESTRA121 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#5b3418", roupa="#fde68a", pantalon="#475569", zapatos="#3f2b1e", lentes=True)

XURXO = dict(pel="#f4be94", pelo="curto", cor_pelo="#1f1a1a", roupa="#f97316", pantalon="#334155", zapatos="#3f2b1e")
NELA123 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#6e4426", roupa="#f7f3e3", peto="#f5c443", pantalon="#f5c443", zapatos="#7a4a24")
AVO123 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#f7f3e3", chaleco="#2f6fc4", pantalon="#4b5563", zapatos="#3f2b1e")

BRUNO124 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#1e3a8a", pantalon="#4b5563", zapatos="#3f2b1e")
CARLA124 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#6e4426", lazo="#e2574c", roupa="#f7f3e3", peto="#f472b6", pantalon="#f472b6", zapatos="#9d174d")

UXIO = dict(pel="#e9ad84", pelo="calvo", cor_pelo="#3b2a20", roupa="#e2574c", pantalon="#334155", zapatos="#1f2937")
NENO_Q = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#6e4426", roupa="#3b82f6", pantalon="#4b5563", zapatos="#3f2b1e")


# ============================================================ 121 · A culler de pau
def conto_121_s1_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += cunca_auga(60, 72) + cunca_auga(100, 72) + venda(80, 70, gorda=False)
    f += adulta(MESTRA121, 138, 95, 78, ((126, 60), (124, 70)), ((148, 60), (150, 70)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(138, 95, 78)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += cr4(ANTIA, 34, 95, 58, man_e=(22, 74), man_d=(50, 70), mira=(1, 0), boca="aberta")
    f += cr4(BRAIS, 78, 95, 56, man_e=(66, 72), man_d=(90, 72), mira=(1, 0), boca="aberta")
    f += cr4(NOA44, 108, 95, 56, man_e=(96, 72), man_d=(120, 72), mira=(-1, 0), boca="aberta")
    return f


def conto_121_s1_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(78, 95, 68, 22) + cunca_auga(64, 72) + cunca_auga(92, 72)
    f += cr4(ANTIA, 34, 95, 58, man_e=(28, 60), man_d=(46, 60), mira=(1, 0), boca="aberta", ollos="grandes")
    f += cr4(BRAIS, 78, 95, 56, man_e=(66, 62), man_d=(90, 62), mira=(0, 0), boca="aberta")
    f += cr4(NOA44, 114, 95, 56, man_e=(102, 62), man_d=(126, 62), mira=(-1, 0), boca="aberta")
    f += golpes(34, 48, 8, "#e2574c", 4, -150, -30) + golpes(78, 48, 8, "#e2574c", 4, -150, -30)
    # Lúa tapando as orellas coas patas
    f += lua_pano(142, 95, 26, ollos="pechados", cabeza=-6)
    f += [elipse(135, 74, 3.0, 2.5, f=BRANCO, s=LIÑA, sw=.9), elipse(149, 74, 3.0, 2.5, f=BRANCO, s=LIÑA, sw=.9)]
    return f


def conto_121_s1_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr4(BRAIS, 78, 95, 58, man_e=(66, 74), man_d=(88, 52), mira=(0, 0), boca="o", ollos="risa")
    f += culler_pau(88, 58, 12, 1.2)
    f += cr4(ANTIA, 32, 95, 58, man_e=(20, 74), man_d=(36, 62), mira=(1, 0), boca="o", ollos="grandes")
    f += cr4(NOA44, 118, 95, 56, man_e=(106, 74), man_d=(130, 74), mira=(-1, 0), boca="o")
    f += adulta(MESTRA121, 144, 95, 78, ((134, 60), (132, 70)), ((154, 60), (156, 70)), mira=(-1, .1), boca="o")
    cx, cy, e = cabeza_de(144, 95, 78)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_121_s1_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 68, 22) + cunca_auga(64, 72) + venda(92, 72)
    f += cr4(ANTIA, 46, 95, 60, man_e=(32, 42), man_d=(62, 62), mira=(1, 0), boca="sorriso", brazos="arriba")
    f += culler_pau(64, 58, -10, 1.15)
    f += cr4(BRAIS, 94, 95, 56, man_e=(84, 78), man_d=(104, 78), mira=(-1, 0), boca="sorriso")
    f += cr4(NOA44, 130, 95, 56, man_e=(120, 78), man_d=(140, 78), mira=(-1, 0), boca="sorriso")
    return f


def conto_121_s1_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 72, 22)
    for cx in (58, 80, 102):
        f += cunca_auga(cx, 72) + venda(cx, 67, gorda=(cx == 80))
    f += cr4(ANTIA, 34, 95, 58, man_e=(22, 72), man_d=(52, 64), mira=(1, 0), boca="sorriso")
    f += culler_pau(52, 62, 18, 1.0)
    f += cr4(BRAIS, 96, 95, 58, man_e=(84, 74), man_d=(110, 34), mira=(-1, 0), boca="o", brazos="arriba")
    f += cr4(NOA44, 134, 95, 56, man_e=(124, 76), man_d=(144, 76), mira=(-1, 0), boca="sorriso")
    return f


def conto_121_s1_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 68, 22) + cunca_auga(80, 72, chea=False)
    f += cr4(NOA44, 114, 95, 58, man_e=(96, 62), man_d=(126, 74), mira=(-1, 0), boca="aberta", ollos="risa")
    f += venda(92, 64, gorda=True, molhada=True)
    f += cr4(ANTIA, 40, 95, 58, man_e=(28, 74), man_d=(62, 66), mira=(1, 0), boca="aberta", ollos="risa")
    f += culler_pau(64, 66, 35, 1.0)
    f += cr4(BRAIS, 78, 95, 56, man_e=(64, 66), man_d=(90, 74), mira=(0, 0), boca="aberta", ollos="risa")
    f += lua_pano(144, 95, 22, ollos="abertos", cabeza=-8)
    return f


def conto_121_s1_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # mestra sentada nunha cadeira pequena suxeitando o seu brazo erguido!
    f += adulta(MESTRA121, 122, 95, 76, ((110, 52), (112, 24)), ((130, 56), (116, 46)), cadeira=(122, 82), mira=(-1, .1), boca="triste")
    cx, cy, e = cabeza_de(122, 95, 76)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += cr4(ANTIA, 32, 95, 56, man_e=(22, 74), man_d=(44, 74), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr4(BRAIS, 62, 95, 56, man_e=(50, 74), man_d=(74, 74), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr4(NOA44, 90, 95, 56, man_e=(78, 74), man_d=(100, 66), mira=(1, 0), boca="aberta", ollos="risa")
    f += culler_pau(100, 62, -12, .95)
    return f


# ============================================================ 122 · A ponte de Xurxo
def conto_122_s2_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # torre moi estreita e inclinada
    for i, cor in enumerate(("#e2574c", "#f5c443", "#3b82f6", "#4f9b5e")):
        f += bloque(82 + i * 2.2, 90 - i * 11, 11, 11, cor)
    f += cr4(XURXO, 46, 95, 58, man_e=(34, 72), man_d=(78, 44), mira=(1, -.3), boca="aberta", ollos="risa")
    f += bloque(88, 44, 11, 11, "#9333ea")
    f += cr4(IRIA, 126, 95, 58, man_e=(114, 74), man_d=(138, 74), mira=(-1, -.2), boca="o", ollos="grandes")
    return f


def conto_122_s2_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(18, 18, 30, 26, 2, f="#cfe9fa", s=LIÑA, sw=1.5), ruta("M33 18 L33 44 M18 31 L48 31", s=LIÑA, sw=1.2)]
    for bx, cor in [(62, "#e2574c"), (78, "#f5c443"), (96, "#3b82f6"), (110, "#4f9b5e")]:
        f += xiro_formas(bloque(bx, 91, 10, 10, cor), 22, bx, 91)
    f += cr4(XURXO, 46, 95, 58, man_e=(32, 54), man_d=(60, 56), mira=(-1, -.3), boca="triste", brazos="arriba")
    f += cr4(IRIA, 128, 95, 58, man_e=(118, 78), man_d=(138, 78), mira=(-1, 0), boca="recta")
    return f


def conto_122_s2_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # Xurxo cos pés moi separados, firme!
    f += cr4(XURXO, 64, 95, 58, man_e=(42, 66), man_d=(86, 66), pe_e=(42, 95), pe_d=(86, 95), mira=(0, 0), boca="aberta", ollos="risa")
    f += cr4(IRIA, 118, 95, 58, man_e=(104, 68), man_d=(130, 72), mira=(-1, 0), boca="o", ollos="grandes")
    return f


def conto_122_s2_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # plano grande con base ancha, 2 piares, táboas e un pato amarelo nunha esquina
    f += [rrect(44, 58, 72, 34, 2, f=BRANCO, s=LIÑA, sw=1.4),
          rrect(52, 80, 44, 8, 1, f=None, s="#2f6fc4", sw=1.4),
          rrect(58, 68, 7, 12, 1, f=None, s="#2f6fc4", sw=1.3),
          rrect(83, 68, 7, 12, 1, f=None, s="#2f6fc4", sw=1.3),
          rrect(52, 64, 44, 4, 1, f=None, s="#e2574c", sw=1.4),
          elipse(106, 78, 5, 3.8, f="#f5c443", s=LIÑA, sw=.9), elipse(109, 73.5, 2.8, 2.6, f="#f5c443", s=LIÑA, sw=.9)]
    f += cr4_s(XURXO, 28, 95, 50, man_e=(18, 76), man_d=(48, 74), mira=(1, .1), boca="sorriso")
    f += cr4_s(IRIA, 130, 95, 50, man_e=(112, 74), man_d=(140, 76), mira=(-1, .1), boca="sorriso")
    f += lua_pano(146, 95, 20, ollos="abertos", cabeza=-8)
    return f


def conto_122_s2_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # base ancha + dous piares + táboa
    f += [rrect(52, 84, 56, 10, 1.5, f="#b9773f", s=LIÑA, sw=1.4),
          rrect(60, 62, 11, 22, 1.5, f="#3b82f6", s=LIÑA, sw=1.4),
          rrect(89, 62, 11, 22, 1.5, f="#3b82f6", s=LIÑA, sw=1.4),
          elipse(46, 92, 4.8, 2.6, f="#f5c443", s=LIÑA, sw=1.0)]
    f += cr4(XURXO, 34, 95, 58, man_e=(22, 74), man_d=(54, 80), mira=(1, .2), boca="sorriso")
    f += cr4(IRIA, 126, 95, 58, man_e=(98, 56), man_d=(138, 72), mira=(-1, -.1), boca="sorriso")
    f += [rrect(64, 52, 44, 6, 1.5, f="#e2574c", s=LIÑA, sw=1.3)]
    return f


def conto_122_s2_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += [rrect(48, 84, 64, 10, 1.5, f="#b9773f", s=LIÑA, sw=1.4),
          rrect(58, 62, 12, 22, 1.5, f="#3b82f6", s=LIÑA, sw=1.4),
          rrect(90, 62, 12, 22, 1.5, f="#3b82f6", s=LIÑA, sw=1.4),
          rrect(48, 55, 64, 7, 1.5, f="#e2574c", s=LIÑA, sw=1.4),
          # pato de goma enriba da ponte!
          elipse(78, 50, 6.2, 4.4, f="#f5c443", s=LIÑA, sw=1.2), elipse(82, 45, 3.6, 3.4, f="#f5c443", s=LIÑA, sw=1.1),
          poli([(85, 44.5), (89, 45.5), (85, 46.5)], f="#f97316")]
    f += cr4(XURXO, 28, 95, 58, man_e=(18, 76), man_d=(40, 76), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr4(IRIA, 132, 95, 58, man_e=(114, 56), man_d=(144, 74), mira=(-1, -.2), boca="aberta", ollos="risa")
    return f


def conto_122_s2_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 72, 22)
    # bocadillo altísimo de pan, queixo, tomate
    for i, cor in enumerate(("#d4a35a", "#fde047", "#ef4444", "#d4a35a", "#fde047", "#d4a35a")):
        f.append(rrect(68, 68 - i * 5.2, 24, 5.2, 1.2, f=cor, s=LIÑA, sw=1.0))
    f += cr4_s(XURXO, 40, 95, 58, man_e=(28, 74), man_d=(54, 70), mira=(1, -.1), boca="o", ollos="grandes")
    f += cr4_s(IRIA, 122, 95, 56, man_e=(110, 74), man_d=(134, 74), mira=(-1, 0), boca="aberta", ollos="risa")
    return f


# ============================================================ 123 · As mans de Nela
def conto_123_s3_1():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + lavabo(124, 95, 48, 34) + lua_pano(126, 62, 22, ollos="abertos", cabeza=-8)
    f += cr4(NELA123, 46, 95, 58, man_e=(36, 70), man_d=(74, 52), mira=(1, -.1), boca="aberta")
    f += mh((74, 52), NELA123["pel"], 4.0)
    f += adulta(AVO123, 98, 95, 82, ((86, 56), (82, 66)), ((110, 56), (114, 66)), mira=(-1, .1), boca="o")
    cx, cy, e = cabeza_de(98, 95, 82)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def conto_123_s3_2():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + mesa(80, 95, 70, 22)
    f += [rrect(94, 60, 12, 14, 2, f="#3b82f6", s=LIÑA, sw=1.2)]
    f += cr4(NELA123, 52, 95, 58, man_e=(44, 68), man_d=(60, 68), mira=(0, 0), boca="sorriso", ollos="pechados")
    f += mh((48, 68), "#3b82f6", 4.0) + mh((56, 68), "#3b82f6", 4.0)
    f += adulta(AVO123, 120, 95, 82, ((108, 56), (100, 64)), ((132, 56), (136, 66)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(120, 95, 82)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def conto_123_s3_3():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68)
    # primeiro plano das mans con pintura azul na palma e ocos brancos nos dedos!
    f += [elipse(80, 62, 14, 15, f=NELA123["pel"], s=LIÑA, sw=1.5), elipse(80, 64, 9.5, 9.5, f="#3b82f6")]
    for ang, fx, fy in [(-45, 62, 52), (-20, 70, 42), (0, 80, 40), (20, 90, 42), (42, 96, 54)]:
        f += [rrect(fx - 3.2, fy - 7, 6.4, 13, 3, f=NELA123["pel"], s=LIÑA, sw=1.2)]
    f += cr4(NELA123, 34, 95, 56, man_e=(24, 74), man_d=(46, 72), mira=(1, -.1), boca="o", ollos="grandes")
    f += adulta(AVO123, 126, 95, 82, ((112, 56), (94, 52)), ((138, 56), (140, 66)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 82)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def conto_123_s3_4():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + lavabo(76, 95, 52, 36)
    f += [ruta("M76 50 L76 68", s="#38bdf8", sw=2.8)]
    f += cr4(NELA123, 52, 95, 58, man_e=(66, 62), man_d=(76, 62), mira=(1, .1), boca="aberta", ollos="risa")
    f += escuma(74, 62, .65)
    f += adulta(AVO123, 126, 95, 82, ((110, 58), (98, 66)), ((138, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 82)
    f += bigote(cx, cy, e, "#cbd5e1")
    f += [rrect(92, 66, 16, 12, 2, f="#f5c443", s=LIÑA, sw=1.1)]
    return f


def conto_123_s3_5():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68)
    f += cr4(NELA123, 56, 95, 58, man_e=(40, 56), man_d=(72, 54), mira=(1, -.3), boca="aberta", ollos="risa")
    f += escuma(42, 62, .85) + escuma(72, 62, .85)
    # pastilla de xabón verde no aire
    f += [rrect(68, 34, 14, 9, 3, f="#4f9b5e", s=LIÑA, sw=1.3)] + liñas("M62 46 Q68 42 72 44", "#38bdf8", 1.4)
    f += adulta(AVO123, 118, 95, 82, ((102, 56), (98, 54)), ((112, 60), (104, 58)), mira=(-1, .1), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(118, 95, 82)
    f += bigote(cx, cy, e, "#cbd5e1")
    f += palmas(102, 56, AVO123["pel"], .18) + lua_pano(144, 95, 22, ollos="abertos", cabeza=-8)
    return f


def conto_123_s3_6():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + mesa(80, 95, 68, 22)
    f += venda(96, 70, gorda=False, molhada=True)
    f += cr4(NELA123, 46, 95, 58, man_e=(36, 70), man_d=(58, 68), mira=(1, 0), boca="aberta", ollos="risa")
    f += venda(58, 68, gorda=True, molhada=False, cor=BRANCO)
    f += adulta(AVO123, 126, 95, 82, ((112, 58), (110, 68)), ((138, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 82)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def conto_123_s3_7():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68)
    f += adulta(AVO123, 102, 95, 84, ((88, 56), (84, 66)), ((116, 56), (120, 66)), mira=(-1, 0), boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(102, 95, 84)
    f += bigote(cx, cy, e, "#cbd5e1")
    # orella dereita do avó toda azul!
    f += [elipse(cx + 17 * e, cy, 4.4, 5.2, f="#2563eb", s=LIÑA, sw=1.2)]
    f += mh((84, 66), "#3b82f6", 3.6) + mh((120, 66), "#3b82f6", 3.6)
    f += cr4(NELA123, 44, 95, 58, man_e=(32, 74), man_d=(62, 66), mira=(1, -.1), boca="aberta", ollos="risa")
    f += [rrect(60, 62, 12, 7.5, 2.5, f="#4f9b5e", s=LIÑA, sw=1.2)]
    return f


# ============================================================ 124 · A peza azul de Bruno
def conto_124_s4_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + puzle_chan(48, 76, 62, 20)
    f += cr4_s(BRUNO124, 52, 95, 58, man_e=(40, 74), man_d=(84, 78), mira=(1, .2), boca="triste")
    f += [elipse(46, 60, 3.0, 2.0, f="#ef4444aa"), elipse(58, 60, 3.0, 2.0, f="#ef4444aa")]
    f += peza_puzle(86, 78, "#3b82f6", 0, .95)
    f += cr4_s(CARLA124, 124, 95, 56, boca="o")
    return f


def conto_124_s4_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr4(BRUNO124, 48, 95, 58, man_e=(36, 74), man_d=(74, 68), mira=(1, 0), boca="o", ollos="grandes")
    f += cr4_s(CARLA124, 108, 95, 56, man_e=(96, 76), man_d=(120, 76), mira=(-1, 0), boca="o", ollos="grandes")
    # peza azul voando polo aire
    f += peza_puzle(82, 42, "#3b82f6", 32, 1.1) + liñas("M62 56 Q72 44 80 42", "#6b4bb0", 1.5)
    f += lua_pano(142, 95, 22, ollos="grandes", cabeza=-8)
    return f


def conto_124_s4_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + coxin_am(62, 86, 56, 16)
    # Bruno tumbado boca arriba respirando co osiño sobre o peito
    f += [ruta("M42 80 L90 80", s="#1e3a8a", sw=13), elipse(34, 76, 11, 10, f=BRUNO124["pel"], s=LIÑA, sw=1.5),
          ruta("M30 74 Q32 72 34 74 M36 74 Q38 72 40 74", s=LIÑA, sw=1.1),
          elipse(35, 80, 1.6, 1.8, f="#7f1d1d")]
    f += osito(62, 70, 1.0) + liñas("M62 58 L62 52 M56 59 L54 55", "#38bdf8", 1.4)
    f += cr4_s(CARLA124, 130, 95, 50, mira=(1, 0), boca="recta")
    return f


def conto_124_s4_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + osito(80, 88, .95)
    f += cr4_s(BRUNO124, 50, 95, 56, man_e=(38, 76), man_d=(80, 72), mira=(1, 0), boca="sorriso")
    f += cr4_s(CARLA124, 110, 95, 56, man_e=(80, 72), man_d=(122, 76), mira=(-1, 0), boca="sorriso")
    f += mh((80, 72), BRUNO124["pel"], 3.2)
    return f


def conto_124_s4_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + puzle_chan(48, 76, 62, 20)
    f += cr4_s(BRUNO124, 46, 95, 56, man_e=(34, 74), man_d=(68, 60), mira=(1, -.1), boca="o", ollos="grandes")
    f += peza_puzle(76, 56, "#3b82f6", 180, 1.15)
    f += cr4_s(CARLA124, 126, 95, 56, man_e=(100, 78), man_d=(138, 76), mira=(-1, .2), boca="sorriso")
    f += lua_pano(144, 95, 20, ollos="abertos", cabeza=-8)
    return f


def conto_124_s4_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + osito(46, 86, 1.05) + venda(46, 88, gorda=False, cor=BRANCO)
    f += [rrect(76, 82, 28, 12, 2, f="#60a5fa", s=LIÑA, sw=1.2)]
    f += cr4_s(CARLA124, 96, 95, 56, man_e=(84, 68), man_d=(108, 76), mira=(-1, .1), boca="sorriso")
    f += venda(86, 68, gorda=True, molhada=True)
    f += cr4_s(BRUNO124, 134, 95, 54, mira=(-1, .2), boca="o")
    f += lua_pano(18, 95, 20, ollos="abertos", cabeza=8)
    return f


def conto_124_s4_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr4(BRUNO124, 58, 95, 58, man_e=(44, 68), man_d=(72, 68), mira=(0, -.1), boca="o", ollos="grandes")
    # capucha detrás do pescozo e peza azul caendo!
    f += [elipse(58, 60, 12, 5.5, f="#1e3a8a", s=LIÑA, sw=1.3)]
    f += peza_puzle(76, 54, "#3b82f6", 28, 1.0) + liñas("M66 56 L72 54", "#6b4bb0", 1.4)
    f += cr4(CARLA124, 118, 95, 58, man_e=(106, 60), man_d=(130, 74), mira=(-1, 0), boca="aberta", ollos="risa")
    return f


# ============================================================ 125 · Simón di
def conto_125_s1_1():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += adulta(MESTRA121, 30, 92, 78, ((18, 56), (16, 66)), ((42, 56), (52, 42)), mira=(1, 0), boca="sorriso")
    cx, cy, e = cabeza_de(30, 92, 78)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    # Uxío saltando no aire antes de tempo
    f += cr4(UXIO, 80, 74, 56, man_e=(64, 42), man_d=(96, 42), pe_e=(70, 70), pe_d=(90, 70), mira=(0, 0), boca="aberta", ollos="risa", brazos="arriba")
    f += cr4(NOA44, 126, 94, 56, man_e=(108, 64), man_d=(138, 74), mira=(-1, -.2), boca="aberta", ollos="risa")
    return f


def conto_125_s1_2():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += adulta(MESTRA121, 28, 92, 78, ((16, 56), (14, 66)), ((40, 56), (44, 34)), mira=(1, 0), boca="aberta")
    cx, cy, e = cabeza_de(28, 92, 78)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += cr4(UXIO, 74, 94, 58, man_e=(62, 72), man_d=(86, 72), pe_e=(64, 94), pe_d=(84, 90), mira=(0, 0), boca="triste")
    f += cr4(NENO_Q, 112, 94, 56, man_e=(102, 78), man_d=(122, 78), mira=(0, 0), boca="recta")
    f += lua_pano(142, 94, 22, ollos="abertos", cabeza=-8)
    return f


def conto_125_s1_3():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + [rrect(12, 76, 36, 12, 2, f="#b9773f", s=LIÑA, sw=1.3)]
    f += cr4_s(UXIO, 30, 88, 52, man_e=(24, 64), man_d=(36, 64), mira=(1, 0), boca="recta")
    f += cr4(NOA44, 82, 94, 58, man_e=(72, 78), man_d=(92, 78), mira=(1, -.1), boca="recta")
    f += adulta(MESTRA121, 130, 94, 80, ((118, 58), (116, 68)), ((142, 58), (144, 68)), mira=(-1, .1), boca="aberta")
    cx, cy, e = cabeza_de(130, 94, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_125_s1_4():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += cr4(UXIO, 56, 94, 58, man_e=(48, 78), man_d=(56, 56), mira=(0, 0), boca="sorriso")
    f += cr4(NOA44, 108, 94, 58, man_e=(100, 78), man_d=(108, 56), mira=(0, 0), boca="sorriso", ollos="risa")
    return f


def conto_125_s1_5():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + [rrect(18, 78, 124, 10, 2, f="#b9773f", s=LIÑA, sw=1.2)]
    f += cr4_s(NENO_Q, 32, 88, 44, boca="o")
    f += cr4(UXIO, 68, 94, 58, man_e=(58, 78), man_d=(68, 56), mira=(1, 0), boca="sorriso")
    f += cr4(NOA44, 102, 94, 58, man_e=(92, 78), man_d=(102, 56), mira=(-1, 0), boca="sorriso")
    return f


def conto_125_s1_6():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += cr4(UXIO, 68, 94, 60, man_e=(56, 74), man_d=(68, 72), mira=(0, 0), boca="aberta", ollos="risa")
    f += cr4(NOA44, 96, 94, 58, man_e=(82, 72), man_d=(108, 74), mira=(-1, 0), boca="sorriso")
    f += golpes(68, 66, 7, "#e2574c", 4, -150, -30) + lua_pano(136, 94, 22, ollos="abertos", cabeza=-8)
    return f


def conto_125_s1_7():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + [rrect(94, 76, 52, 12, 2, f="#b9773f", s=LIÑA, sw=1.3)]
    f += adulta(MESTRA121, 120, 94, 76, ((108, 56), (120, 44)), ((132, 58), (134, 68)), cadeira=(120, 80), mira=(-1, 0), boca="o")
    cx, cy, e = cabeza_de(120, 94, 76)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += cr4(UXIO, 40, 94, 58, man_e=(28, 74), man_d=(68, 66), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr4(NOA44, 74, 94, 56, man_e=(66, 68), man_d=(82, 68), mira=(1, 0), boca="aberta", ollos="risa")
    f += palmas(74, 62, NOA44["pel"], .18)
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "121_s1": ("Todos falan á vez e ninguén escoita a Antía.", "Berran tan forte que Lúa tapa as orellas.",
               "Brais ráscase as costas coa culler de pau.", "Antía sostén a culler e levanta a man.",
               "Brais agarda coa man levantada.", "Noa sostén a venda empapada.",
               "A mestra agarda suxeitando o seu propio brazo."),
    "122_s2": ("A torre estreita de Xurxo bambea.", "Bloques polo chan e xanela pechada.",
               "Xurxo separa os pés e queda firme.", "Plano da ponte cun pato amarelo.",
               "Base ancha, dous piares e táboa.", "Ponte firme co pato de goma enriba.",
               "Xurxo abre a boca ante o bocadillo altísimo."),
    "123_s3": ("Nela ensina as mans dicindo que están limpas.", "Nela frota as mans con pintura azul.",
               "Ocos sen pintar entre os dedos.", "Entrelaza os dedos baixo o chorro de auga.",
               "Nela caza o xabón verde no aire.", "Seca as mans coa venda gorda.",
               "O avó ten unha orella azul de rascála."),
    "124_s4": ("Bruno empuxa a peza azul e ponse vermello.", "Carla cae sentada e a peza voa.",
               "Bruno respira fondo co osiño no peito.", "Bruno pídelle perdón dando a man a Carla.",
               "Bruno xira a peza azul e mira o saínte.", "Osiño con venda e venda empapada.",
               "A peza azul cae da capucha de Bruno."),
    "125_s1": ("Uxío salta no aire antes de tempo.", "Uxío move os xeonllos e os demais quietos.",
               "Noa mira fixamente a boca da mestra.", "Uxío e Noa tocan o nariz á vez.",
               "Os dous finalistas tocan o nariz.", "Noa escoita o corazón de Uxío.",
               "A mestra sentada no banco co dedo no nariz."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
