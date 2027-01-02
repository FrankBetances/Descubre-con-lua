#!/usr/bin/env python3
"""Láminas dos contos 156 a 160 (de 4 a 5 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import sol_grande, gota_auga
from debuxos_23_a import bigote
from debuxos_23_c import armazon_lentes
from debuxos_23_d import IRIA
from debuxos_45_a import cr4, cr4_s, lua_pano, MESTRA121, NELA123
from debuxos_45_b import TOME129
from debuxos_45_c import MARTINO132, IAGO134
from debuxos_45_d import LEO138
from debuxos_45_f import gaivota_p, cangrexo

# ------------------------------------------------------------ personaxes
AVOA156 = dict(tipo="adulta", pel="#f3c29c", pelo="rizos", cor_pelo="#cbd5e1", roupa="#4f9b5e", pantalon="#4b5563", zapatos="#3f2b1e", lentes=True)
AVO157 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#e2e8f0", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e", gorro="#1e3a8a")
PAPA157 = dict(tipo="adulta", pel="#efba90", pelo="rizos", cor_pelo="#4a2c1a", roupa="#e2574c", raias=BRANCO, pantalon="#334155", zapatos="#3f2b1e")
PAPA158 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#6e4426", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")
AVOA159 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#e2e8f0", roupa="#a855f7", bufanda="#f472b6", falda="#4b5563", zapatos="#3f2b1e")
NELA159 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#f5c443", vestido=True, zapatos="#7a4a24")
TIA160 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#2563eb", roupa="#f7f3e3", mandil="#f5c443", pantalon="#334155", zapatos="#3f2b1e")
PAPA160 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#4b9c5c", pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def garza(x, y, t=1.0):
    return poner([ruta("M0 0 L0 18 M0 8 L5 13 L2 14", s="#92400e", sw=1.6),
                  elipse(0, -3, 7.5, 4.5, f="#94a3b8", s=LIÑA, sw=1.2),
                  ruta("M5 -5 Q10 -14 7 -20", s="#94a3b8", sw=3.6),
                  elipse(8, -21, 3.0, 2.5, f="#94a3b8", s=LIÑA, sw=1.0),
                  poli([(10.5, -21.5), (17, -20.5), (10.5, -19.5)], f="#f59e0b"),
                  elipse(8.6, -21.6, .6, .6, f=NEGRO)], e=t, dx=x, dy=y)


def batea(x=80, y=58, w=72):
    f = [rrect(x - w / 2, y, w, 6, 1.5, f="#92400e", s=LIÑA, sw=1.4)]
    for rx in range(int(x - w / 2 + 12), int(x + w / 2 - 6), 14):
        f.append(ruta(f"M{rx} {y+6} L{rx} {y+36}", s="#475569", sw=2.4))
    return f


def mexillons(x, y0, y1):
    f = []
    for y in range(y0, y1, 6):
        f += [elipse(x - 4, y, 4.0, 2.6, f="#0f172a"), elipse(x + 4, y + 3, 4.0, 2.6, f="#1e293b")]
    return f


def mariola(x=54, y=72):
    f = []
    for i in range(5):
        f.append(rrect(x + i * 14, y + (i % 2) * 8, 12, 12, 1, f=None, s=BRANCO, sw=1.6))
    return f


def disco(x, y, r=7.5, cor="#e2574c"):
    return [elipse(x, y, r, r * .38, f=cor, s=LIÑA, sw=1.2), elipse(x, y - 1, r * .55, r * .2, f="#fca5a5")]


def globo_auga(x, y, cor="#38bdf8"):
    return [elipse(x, y, 5.5, 6.2, f=cor, s=LIÑA, sw=1.0), poli([(x - 2, y - 6), (x + 2, y - 6), (x, y - 8)], f=cor)]


# ============================================================ 156 · Onde vai o río
def conto_156_s4_1():
    f = fondo("#cfe9fa") + [rrect(0, 62, 160, 14, 0, f="#38bdf8")] + chao(74, "#85c26f", "#5e9c4a")
    f += [rrect(16, 42, 22, 28, 4, f="#92400e", s=LIÑA, sw=1.4)]
    f += adulta(AVOA156, 42, 94, 80, ((30, 58), (28, 68)), ((54, 58), (64, 68)), mira=(1, .1), boca="aberta", ollos="risa")
    f += cr4(TOME129, 78, 94, 56, man_e=(64, 68), boca="o")
    return f


def conto_156_s4_2():
    f = fondo("#cfe9fa") + [rrect(0, 58, 160, 20, 0, f="#38bdf8")] + chao(76, "#85c26f", "#5e9c4a")
    f += garza(116, 56, 1.15)
    f += cr4(TOME129, 52, 94, 56, man_d=(88, 52), boca="o")
    f += adulta(AVOA156, 26, 94, 70, ((16, 58), (14, 68)), ((36, 58), (40, 68)), cadeira=(26, 78), boca="sorriso")
    return f


def conto_156_s4_3():
    f = fondo("#cfe9fa") + [rrect(0, 54, 160, 16, 0, f="#38bdf8")] + chao(68, "#b89b5e", "#8c703c")
    f += gaivota_p(116, 22, 1.0, voando=True)
    for cx in (66, 84, 102):
        f.append(elipse(cx, 88, 5.2, 3.6, f=BRANCO, s=LIÑA, sw=.9))
    f += cr4_s(TOME129, 36, 94, 54, man_d=(42, 68), boca="o")
    f += lua_pano(134, 92, 22, ollos="abertos")
    return f


def conto_156_s4_4():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a")
    for cx in (110, 122, 134, 146):
        f.append(rrect(cx, 38, 4, 48, 1, f="#65a30d", s="#365314", sw=.9))
    f += cr4(TOME129, 76, 94, 56, man_e=(64, 56), man_d=(98, 56), boca="aberta", ollos="risa")
    f += mh((64, 56), TOME129["pel"], 3.2)
    f += adulta(AVOA156, 36, 94, 80, ((28, 60), (42, 68)), ((44, 60), (30, 68)), boca="recta")
    return f


def conto_156_s4_5():
    f = fondo("#cfe9fa") + [rrect(0, 54, 160, 46, 0, f="#2563eb"),
                            poli([(0, 66), (48, 66), (110, 74), (110, 82), (0, 82)], f="#38bdf8"),
                            rrect(0, 82, 160, 18, 0, f="#f3d28f")]
    f += [elipse(110, 76, 12, 5, f=BRANCO), elipse(124, 78, 9, 4, f=BRANCO)]
    f += cr4(TOME129, 46, 94, 54, boca="o", ollos="grandes")
    f += adulta(AVOA156, 22, 94, 78, ((12, 58), (10, 68)), ((32, 58), (36, 68)), boca="o", ollos="grandes")
    return f


def conto_156_s4_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22)
    # bandexa con fariña, río debuxado e garza de plastilina!
    f += [rrect(46, 58, 68, 16, 2, f="#f8fafc", s=LIÑA, sw=1.3),
          ruta("M52 66 Q80 60 108 66", s="#38bdf8", sw=4.0)] + garza(80, 60, .6)
    f += cr4(TOME129, 34, 95, 56, boca="aberta", ollos="risa")
    f += adulta(AVOA156, 128, 95, 80, ((116, 58), (114, 68)), ((140, 58), (142, 68)), boca="aberta", ollos="risa")
    return f


def conto_156_s4_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    for mx in (58, 72, 86, 100):
        f.append(elipse(mx, 92, 1.8, 1.3, f="#d4a35a"))
    f += adulta(AVOA156, 120, 95, 78, ((108, 60), (106, 70)), ((132, 60), (134, 70)), cadeira=(118, 80), boca="sorriso")
    f += [poli([(108, 74), (118, 74), (113, 66)], f="#fde047", s=LIÑA, sw=.9)]
    f += gaivota_p(80, 86, .85) + cr4(TOME129, 38, 95, 56, boca="aberta", ollos="risa")
    return f


# ============================================================ 157 · A batea dos mexillóns
def conto_157_s1_1():
    f = fondo("#bfe5fb") + [rrect(0, 52, 160, 48, 0, f="#2f80c2")] + batea(104, 52, 64)
    f += [poli([(14, 76), (82, 76), (72, 90), (24, 90)], f="#b9773f", s=LIÑA, sw=1.5)]
    f += cr4_s(IRIA, 38, 78, 46, boca="o") + [rrect(30, 58, 16, 14, 2, f="#f97316", s=LIÑA, sw=1.1)]
    f += adulta(AVO157, 64, 78, 66, ((54, 52), (52, 62)), ((74, 52), (76, 62)), cadeira=(64, 68), boca="sorriso")
    cx, cy, e = cabeza_de(64, 78, 66)
    f += franxa(cx, cy, e, BRANCO)
    return f


def conto_157_s1_2():
    f = fondo("#bfe5fb") + [rrect(0, 48, 160, 52, 0, f="#1e6fa8")] + batea(80, 42, 92)
    f += cr4(IRIA, 34, 92, 54, man_d=(58, 62), boca="o") + [rrect(26, 68, 16, 14, 2, f="#f97316", s=LIÑA, sw=1.1)]
    f += adulta(AVO157, 128, 92, 78, ((116, 56), (112, 66)), ((140, 56), (142, 66)), boca="sorriso")
    cx, cy, e = cabeza_de(128, 92, 78)
    f += franxa(cx, cy, e, BRANCO)
    return f


def conto_157_s1_3():
    f = fondo("#bfe5fb") + [rrect(0, 54, 160, 46, 0, f="#2f80c2")] + [poli([(18, 76), (142, 76), (132, 92), (28, 92)], f="#b9773f", s=LIÑA, sw=1.5)]
    f += [ruta("M62 66 L136 52", s="#475569", sw=3.2)]
    f += cr4_s(IRIA, 66, 80, 48, man_e=(58, 66), man_d=(74, 64), boca="aberta") + [rrect(58, 60, 16, 14, 2, f="#f97316", s=LIÑA, sw=1.1)]
    f += adulta(AVO157, 98, 80, 68, ((88, 54), (82, 62)), ((108, 54), (102, 62)), cadeira=(98, 68), boca="o")
    cx, cy, e = cabeza_de(98, 80, 68)
    f += franxa(cx, cy, e, BRANCO)
    return f


def conto_157_s1_4():
    f = fondo("#bfe5fb") + [rrect(0, 56, 160, 44, 0, f="#2f80c2")] + [poli([(16, 78), (118, 78), (108, 92), (26, 92)], f="#b9773f", s=LIÑA, sw=1.5)]
    # corda chea de mexillóns negros brillantes pingando!
    f += [ruta("M118 28 L118 82", s="#475569", sw=3.2)] + mexillons(118, 34, 72)
    f += gota_auga(108, 68, .5) + gota_auga(128, 74, .5)
    f += cr4_s(IRIA, 46, 80, 50, boca="o", ollos="grandes") + [rrect(38, 60, 16, 14, 2, f="#f97316", s=LIÑA, sw=1.1)]
    f += adulta(AVO157, 82, 80, 68, ((72, 54), (96, 52)), ((92, 54), (114, 48)), cadeira=(82, 68), boca="sorriso")
    cx, cy, e = cabeza_de(82, 80, 68)
    f += franxa(cx, cy, e, BRANCO)
    return f


def conto_157_s1_5():
    f = fondo("#1e6fa8") + [rrect(0, 72, 160, 28, 0, f="#b9773f")]
    f += [ruta("M54 14 L54 76", s="#475569", sw=4.0)] + mexillons(54, 24, 62)
    f += lua_pano(104, 88, 22, ollos="grandes") + cangrexo(132, 86, .95)
    return f


def conto_157_s1_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # debuxo da batea arriba e mexillóns abaixo
    f += [rrect(62, 54, 38, 28, 1.5, f=BRANCO, s=LIÑA, sw=1.2)] + batea(81, 60, 28)
    f += cr4(IRIA, 40, 95, 56, man_d=(62, 66), boca="aberta")
    f += adulta(PAPA157, 126, 95, 82, ((114, 58), (112, 68)), ((138, 58), (140, 68)), mira=(-1, .1), boca="o")
    return f


def conto_157_s1_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    avo_sen = dict(AVO157, gorro=None)
    f += adulta(avo_sen, 98, 95, 78, ((86, 60), (92, 46)), ((110, 60), (104, 46)), cadeira=(98, 80), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(98, 95, 78)
    f += franxa(cx, cy, e, BRANCO)
    f += cr4(IRIA, 56, 90, 54, man_d=(82, 34), boca="recta") + [rrect(76, 26, 16, 8, 2, f="#1e3a8a", s=LIÑA, sw=1.1)]
    return f


# ============================================================ 158 · A liña do tempo
def conto_158_s2_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += [rrect(66, 72, 28, 22, 2, f="#c8925a", s=LIÑA, sw=1.3), rrect(70, 66, 8, 8, 1, f=BRANCO, s=LIÑA, sw=.8), rrect(82, 64, 8, 8, 1, f=BRANCO, s=LIÑA, sw=.8)]
    f += cr4(MARTINO132, 38, 95, 56, man_e=(32, 74), man_d=(44, 74), boca="triste")
    f += adulta(MESTRA121, 126, 95, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), mira=(-1, .2), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_158_s2_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # foto grande: pés con area e bañador de peixes laranxas!
    f += [rrect(52, 28, 56, 42, 2, f=BRANCO, s=LIÑA, sw=1.5), rrect(56, 32, 48, 34, 1, f="#fde68a"),
          rrect(68, 36, 24, 12, 1.5, f="#3b82f6"), elipse(76, 42, 3.2, 1.8, f="#f97316"), elipse(86, 42, 3.2, 1.8, f="#f97316"),
          elipse(72, 58, 5, 3, f="#f6c39a"), elipse(88, 58, 5, 3, f="#f6c39a")]
    f += cr4(MARTINO132, 34, 95, 54, man_d=(52, 54), boca="o", ollos="grandes")
    return f


def conto_158_s2_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += [rrect(68, 76, 24, 16, 1.5, f=BRANCO, s=LIÑA, sw=1.2)]
    f += cr4_s(MARTINO132, 46, 95, 56, man_d=(62, 58), boca="aberta", ollos="risa") + mh((62, 58), MARTINO132["pel"], 3.2)
    f += cr4_s(NELA123, 122, 95, 54, boca="o")
    return f


def conto_158_s2_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # fita longa coas 3 fotos en orde: outono, inverno, praia
    f += [rrect(16, 74, 128, 18, 1.5, f="#fef3c7", s=LIÑA, sw=1.3),
          rrect(24, 77, 22, 12, 1, f="#fb923c"), rrect(68, 77, 22, 12, 1, f="#e2574c"), rrect(112, 77, 22, 12, 1, f="#fde047")]
    f += cr4_s(MARTINO132, 118, 74, 48, boca="sorriso") + lua_pano(54, 92, 20, ollos="abertos")
    return f


def conto_158_s2_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # táboa de altura na parede con marca de setembro debaixo da cabeza!
    f += [rrect(68, 14, 24, 80, 1.5, f="#fef3c7", s=LIÑA, sw=1.4), ruta("M68 48 L92 48", s="#e2574c", sw=2.6)]
    f += cr4(MARTINO132, 80, 95, 62, boca="aberta", ollos="risa")
    return f


def conto_158_s2_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr4(MARTINO132, 46, 95, 58, man_e=(32, 62), man_d=(62, 62), boca="aberta", ollos="risa")
    f += cr4(NELA123, 96, 95, 56, man_d=(108, 36), boca="recta", brazos="arriba")
    f += adulta(MESTRA121, 136, 95, 74, ((124, 60), (122, 70)), ((146, 60), (148, 70)), cadeira=(136, 80), boca="sorriso")
    cx, cy, e = cabeza_de(136, 95, 74)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_158_s2_7():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68)
    # foto antiga dun bebé con orellas de abano!
    f += [rrect(48, 30, 34, 28, 2, f=BRANCO, s=LIÑA, sw=1.4),
          elipse(65, 44, 7.2, 7.0, f="#efba90", s=LIÑA, sw=1.1),
          elipse(56, 44, 3.0, 4.0, f="#efba90", s=LIÑA, sw=1.0), elipse(74, 44, 3.0, 4.0, f="#efba90", s=LIÑA, sw=1.0)]
    f += adulta(PAPA158, 122, 95, 82, ((108, 42), (108, 38)), ((136, 42), (136, 38)), boca="o")
    f += cr4(MARTINO132, 34, 95, 56, man_d=(48, 52), boca="aberta", ollos="risa")
    return f


# ============================================================ 159 · O diploma de Nela
def conto_159_s3_1():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += [elipse(30, 22, 7, 8, f="#e2574c"), elipse(52, 18, 7, 8, f="#f5c443"), elipse(132, 20, 7, 8, f="#3b82f6")]
    f += [rrect(16, 42, 36, 52, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    f += cr4(NELA159, 76, 94, 58, boca="o") + liñas("M66 86 L63 86 M86 86 L89 86", "#e2574c", 1.6)
    return f


def conto_159_s3_2():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + [rrect(18, 40, 44, 54, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    f += cr4(NELA159, 64, 94, 58, boca="triste") + liñas("M54 84 L50 84 M74 84 L78 84", "#e2574c", 1.6)
    for cx in (104, 126, 146):
        f += [rrect(cx - 7, 68, 14, 24, 1.5, f="#64748b", s=LIÑA, sw=1.1)]
    return f


def conto_159_s3_3():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += adulta(AVOA159, 114, 94, 80, ((102, 56), (98, 32)), ((126, 58), (128, 68)), mira=(-1, 0), boca="aberta", ollos="risa")
    f += cr4(NELA159, 44, 94, 56, boca="sorriso") + lua_pano(136, 96, 20, ollos="abertos")
    return f


def conto_159_s3_4():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += [ruta("M0 16 Q80 28 160 16", s="#e2574c", sw=1.6)]
    f += cr4(NELA159, 66, 94, 58, man_d=(88, 52), boca="aberta", ollos="risa")
    f += adulta(AVOA159, 126, 94, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), mira=(-1, 0), boca="aberta", ollos="risa")
    return f


def conto_159_s3_5():
    f = fondo("#fef3c7") + chao(66, "#b9773f", "#7a4c21")
    f += cr4(NELA159, 66, 94, 58, man_e=(56, 70), man_d=(76, 70), boca="aberta", ollos="risa")
    # rolo do diploma cun lazo vermello!
    f += [rrect(56, 66, 20, 7, 3, f=BRANCO, s=LIÑA, sw=1.2), rrect(64, 65, 4, 9, 1, f="#e2574c")]
    f += adulta(MESTRA121, 124, 94, 80, ((110, 56), (108, 54)), ((118, 60), (112, 58)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(124, 94, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += palmas(110, 56, MESTRA121["pel"], .18)
    return f


def conto_159_s3_6():
    f = fondo("#fef3c7") + chao(66, "#b9773f", "#7a4c21")
    f += adulta(MESTRA121, 98, 94, 82, ((86, 58), (82, 62)), ((110, 58), (114, 62)), boca="o")
    cx, cy, e = cabeza_de(98, 94, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += liñas("M86 82 L82 82 M110 82 L114 82", "#e2574c", 1.6)
    f += [elipse(80, 58, 5, 5, f="#e2574c"), elipse(86, 54, 5, 5, f="#f5c443")]
    f += cr4(NELA159, 40, 94, 56, man_d=(62, 56), boca="sorriso")
    return f


def conto_159_s3_7():
    f = fondo("#fef3c7") + chao(66, "#b9773f", "#7a4c21")
    f += [elipse(26, 20, 6.5, 7.5, f="#e2574c"), elipse(134, 22, 6.5, 7.5, f="#3b82f6")]
    f += adulta(MESTRA121, 66, 94, 82, ((52, 46), (44, 34)), ((80, 46), (88, 34)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(66, 94, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += [elipse(44, 30, 5, 5, f="#e2574c"), elipse(88, 30, 5, 5, f="#f5c443")]
    f += cr4(NELA159, 108, 94, 56, man_e=(96, 52), man_d=(120, 52), boca="aberta", ollos="risa", brazos="arriba")
    return f


# ============================================================ 160 · O disco na árbore
def conto_160_s4_1():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + arbore(116, 70, 52) + disco(108, 28, 8.5)
    f += cr4(LEO138, 42, 94, 56, boca="o") + cr4(IAGO134, 78, 94, 56, man_d=(98, 42), boca="aberta")
    return f


def conto_160_s4_2():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + [rrect(22, 74, 48, 12, 2, f="#b9773f", s=LIÑA, sw=1.3)]
    f += cr4_s(LEO138, 46, 94, 54, man_d=(56, 58), boca="o") + mh((56, 58), LEO138["pel"], 3.2)
    f += adulta(TIA160, 126, 94, 82, ((114, 58), (112, 68)), ((138, 58), (140, 68)), boca="sorriso")
    f += cr4(IAGO134, 84, 94, 54, boca="sorriso")
    return f


def conto_160_s4_3():
    f = fondo("#cfe9fa") + chao(66, "#94a3b8", "#64748b") + mariola(42, 74)
    f += cr4(LEO138, 58, 76, 52, pe_e=(54, 74), pe_d=(68, 66), boca="aberta", ollos="risa")
    f += lua_pano(96, 86, 20, pose="de_pe", ollos="abertos")
    f += cr4(IAGO134, 134, 94, 56, boca="aberta", ollos="risa")
    return f


def conto_160_s4_4():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a")
    f += cr4(IAGO134, 34, 94, 56, man_d=(56, 58), boca="aberta", ollos="risa") + globo_auga(62, 54, "#38bdf8")
    f += cr4(LEO138, 84, 94, 56, boca="aberta", ollos="risa") + gota_auga(80, 56, .6) + gota_auga(94, 58, .6)
    f += adulta(TIA160, 132, 94, 80, ((120, 58), (118, 68)), ((144, 58), (146, 68)), boca="sorriso")
    f += [rrect(68, 92, 5, 3, 1, f="#e2574c"), rrect(94, 93, 5, 3, 1, f="#3b82f6")]
    return f


def conto_160_s4_5():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + arbore(126, 70, 50) + disco(118, 28, 7.5)
    # aspersor con chorros en abanico
    f += [rrect(76, 86, 8, 8, 1, f="#64748b"), ruta("M80 86 Q60 66 42 86 M80 86 Q80 58 80 86 M80 86 Q100 66 118 86", s="#38bdf8", sw=2.0)]
    f += cr4(LEO138, 48, 94, 54, boca="aberta", ollos="risa") + cr4(IAGO134, 98, 94, 54, boca="aberta", ollos="risa")
    f += adulta(TIA160, 144, 94, 78, ((134, 58), (126, 40)), ((152, 58), (154, 68)), boca="o") + [ruta("M126 42 L118 30", s="#7a4c21", sw=2.0)]
    return f


def conto_160_s4_6():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + arbore(118, 70, 50)
    f += disco(82, 82, 8.5) + liñas("M62 28 L88 26 M54 42 L82 40", "#60a5fa", 1.8)
    f += cr4(LEO138, 108, 94, 56, man_e=(100, 74), man_d=(122, 74), boca="aberta", ollos="risa")
    f += cr4(IAGO134, 40, 94, 56, man_d=(68, 72), boca="o", ollos="grandes")
    return f


def conto_160_s4_7():
    f = fondo("#cfe9fa") + chao(66, "#94a3b8", "#64748b") + arbore(128, 70, 48) + disco(120, 28, 7.5) + mariola(42, 76)
    f += adulta(PAPA160, 72, 92, 82, ((60, 58), (58, 68)), ((84, 58), (86, 68)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(72, 92, 82)
    f += franxa(cx, cy, e, "#1f1a1a")
    f += [elipse(72, 88, 18, 6.2, f="#3f2b1e", s=LIÑA, sw=1.3)]
    f += cr4(LEO138, 24, 94, 54, boca="aberta", ollos="risa")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "156_s4": ("Tomé e a avoa coa mochila enorme pola beira.", "Unha garza gris quieta nunha pata na auga.",
               "Tomé sinala as cunchas brancas na lama.", "Tomé conta tres pistas cos dedos.",
               "O río ábrese e entra no mar con escuma.", "Mapa de fariña cunha garza de plastilina.",
               "Migas e gaivota ata o bocadillo do peto."),
    "157_s1": ("Iria co chaleco laranxa cara á batea.", "Cordas tensas baixando da batea á auga.",
               "Iria e o avó tiran xuntos do cabo.", "Corda cuberta de mexillóns negros pingando.",
               "Lúa bufa ao cangrexo xunto aos mexillóns.", "Debuxo da batea arriba e mexillóns abaixo.",
               "Iria levanta a pucha e mira a calva do avó."),
    "158_s2": ("A mestra abre a caixa das fotos.", "Foto dos pés con area e bañador de peixes.",
               "Martiño conta tres pistas cos dedos.", "Fita longa coas fotos de outono, inverno e praia.",
               "Martiño pasa a marca de setembro.", "Martiño fala e Nela levanta a man.",
               "Foto do bebé con orellas de abano iguais a papá."),
    "159_s3": ("Nela coas pernas trementes tras o biombo.", "Nela mira as cadeiras cheas de familias.",
               "A avoa do pano de flores saúda entre o público.", "Nela saúda á avoa camiñando.",
               "Nela abraza o diploma co lazo vermello.", "A mestra coas pernas trementes e o ramo.",
               "A mestra e Nela bailan felices."),
    "160_s4": ("O disco vermello atrapado na póla alta.", "Leo levanta tres dedos co plan.",
               "Mariola de xiz con Lúa nas catro patas.", "Globo de auga estourando sobre Leo.",
               "Correndo polos chorros do aspersor.", "O vento tira o disco aos pés de Leo.",
               "O pé enorme de papá tapa tres casas."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
