#!/usr/bin/env python3
"""Láminas dos contos 136, 138, 139 e 140 (de 4 a 5 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import sol_grande
from debuxos_23_a import bigote, NOA44
from debuxos_23_c import armazon_lentes
from debuxos_23_d import IRIA
from debuxos_45_a import cr4, cr4_s, lua_pano, BRAIS, MESTRA121
from debuxos_45_b import TOME129
from debuxos_45_c import ROSA132

# ------------------------------------------------------------ personaxes
MAMA136 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#1f1a1a", roupa="#4b5563", bufanda="#9ca3af", pantalon="#334155", zapatos="#3f2b1e")
PAPA136 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa=BRANCO, manga_curta=True, pantalon="#334155", zapatos="#3f2b1e")
LEO138 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#4a2c1a", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e", gorro="#3f9a5e")
DANIELA = dict(pel="#f6c39a", pelo="cola", cor_pelo="#4a2c1a", roupa="#14b8a6", pantalon="#334155", zapatos="#3f2b1e")
PAPA139 = dict(tipo="adulta", pel="#efba90", pelo="rizos", cor_pelo="#4a2c1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")
PANADEIRO = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#d4a017", roupa="#f7f3e3", mandil=BRANCO, pantalon="#4b5563", zapatos="#3f2b1e")
VET = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#4a2c1a", roupa="#3f9a5e", pantalon="#2c553b", zapatos="#3f2b1e")
MAMA140 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#5b3418", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
PAPA140 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#f7f3e3", pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def abrigo_v(x, y, t=1.0, dobrado=False):
    if dobrado:
        return poner([rrect(-11, -5, 22, 10, 2, f="#e2574c", s=LIÑA, sw=1.3),
                      ruta("M-11 0 L11 0", s="#991b1b", sw=1.0)], e=t, dx=x, dy=y)
    return poner([poli([(-8, -11), (8, -11), (12, 12), (-12, 12)], f="#e2574c", s=LIÑA, sw=1.4),
                  ruta("M0 -11 L0 12", s="#7f1d1d", sw=1.2),
                  ruta("M-8 -9 L-14 3 M8 -9 L14 3", s="#e2574c", sw=4.6)], e=t, dx=x, dy=y)


def caixa_doazon(x=84, y=62, w=48, h=32, postal=False):
    f = [rrect(x, y, w, h, 2, f="#c8925a", s=LIÑA, sw=1.5),
         rrect(x + 4, y - 6, 16, 10, 2, f="#3b82f6", s=LIÑA, sw=1.0),
         rrect(x + 24, y - 5, 18, 9, 2, f="#f5c443", s=LIÑA, sw=1.0)]
    if postal:
        f += [rrect(x + 12, y + 6, 24, 17, 1.5, f=BRANCO, s=LIÑA, sw=1.1),
              elipse(x + 24, y + 13, 3.8, 3.8, f="#f3c29c", s=LIÑA, sw=.8),
              elipse(x + 24, y + 9, 2.2, 1.8, f="#cbd5e1")]
    return f


def ponte_cordas(x0=36, x1=124, y=72, colcho=True):
    f = []
    if colcho:
        f.append(rrect(x0 - 4, y + 14, x1 - x0 + 8, 9, 2, f="#60a5fa", s=LIÑA, sw=1.3))
    f += [rrect(x0 - 4, y - 10, 6, 26, 1, f="#7a4c21", s=LIÑA, sw=1.2),
          rrect(x1 - 2, y - 10, 6, 26, 1, f="#7a4c21", s=LIÑA, sw=1.2),
          ruta(f"M{x0} {y-6} Q{(x0+x1)/2} {y+2} {x1} {y-6}", s="#d4a35a", sw=2.2),
          ruta(f"M{x0} {y+4} Q{(x0+x1)/2} {y+10} {x1} {y+4}", s="#d4a35a", sw=2.2)]
    for tx in range(x0 + 10, x1 - 6, 12):
        f.append(rrect(tx, y + 2, 9, 4, 1, f="#b9773f", s=LIÑA, sw=1.0))
    return f


def tren(x, y, t=1.0):
    f = [rrect(-28, -14, 52, 22, 3, f="#e2574c", s=LIÑA, sw=1.5),
         rrect(-22, -9, 10, 8, 1, f="#bae6fd"), rrect(-8, -9, 10, 8, 1, f="#bae6fd"),
         rrect(6, -9, 12, 8, 1, f="#bae6fd"),
         elipse(-16, 9, 4.2, 4.2, f="#334155"), elipse(10, 9, 4.2, 4.2, f="#334155")]
    return poner(f, e=t, dx=x, dy=y)


def xeado(x, y, cor="#f472b6", t=1.0):
    return poner([poli([(-4.5, 0), (4.5, 0), (0, 12)], f="#d4a35a", s=LIÑA, sw=1.1),
                  elipse(0, -3, 5.2, 5.0, f=cor, s=LIÑA, sw=1.1)], e=t, dx=x, dy=y)


def aro_chan(cx, cy, rx=28, ry=10, cor="#3b82f6"):
    return [elipse(cx, cy, rx, ry, f=None, s=cor, sw=3.2)]


def ficha(x, y, cor="#f5c443", icono="pan"):
    f = [rrect(x - 8, y - 9, 16, 18, 2, f=BRANCO, s=cor, sw=1.8)]
    if icono == "pan":
        f.append(elipse(x, y, 5.2, 3.0, f="#d4a35a", s=LIÑA, sw=.8))
    elif icono == "vet":
        f.append(ruta(f"M{x} {y-4} L{x} {y+4} M{x-4} {y} L{x+4} {y}", s="#3f9a5e", sw=2.0))
    return f


# ============================================================ 136 · O abrigo vermello de Rosa
def conto_136_s4_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + caixa_doazon(68, 62, 46, 32)
    f += cr4(ROSA132, 38, 95, 58, man_e=(28, 72), man_d=(48, 72), mira=(1, 0), boca="triste")
    f += abrigo_v(38, 76, .85)
    f += adulta(MESTRA121, 134, 95, 82, ((122, 58), (114, 64)), ((146, 58), (148, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(134, 95, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += [elipse(112, 62, 6.2, 5.0, f="#3b82f6", s=LIÑA, sw=1.0)]
    return f


def conto_136_s4_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # nube de lembranza: arco da vella e avoa
    f += [elipse(112, 34, 34, 20, f=BRANCO, s="#94a3b8", sw=1.3),
          ruta("M92 40 Q112 18 132 40", s="#e2574c", sw=2.2),
          ruta("M96 40 Q112 22 128 40", s="#f5c443", sw=2.0),
          ruta("M100 40 Q112 26 124 40", s="#3b82f6", sw=2.0),
          elipse(106, 44, 5, 2.5, f="#92400e"), elipse(120, 44, 5, 2.5, f="#92400e")]
    f += cr4(ROSA132, 48, 95, 58, man_e=(36, 70), man_d=(60, 70), mira=(0, 0), boca="sorriso", ollos="pechados")
    f += abrigo_v(48, 72, .95)
    return f


def conto_136_s4_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 68, 22)
    f += [rrect(62, 58, 36, 22, 1.5, f=BRANCO, s=LIÑA, sw=1.2),
          elipse(80, 68, 5, 5, f="#f3c29c", s=LIÑA, sw=.8), elipse(80, 63, 3, 2, f="#cbd5e1"),
          elipse(69, 72, 3, 1.5, f="#38bdf8"), elipse(91, 72, 3, 1.8, f="#92400e")]
    f += abrigo_v(26, 70, .8)
    f += cr4_s(ROSA132, 46, 95, 56, man_e=(36, 76), man_d=(66, 68), mira=(1, .1), boca="sorriso")
    f += lua_pano(136, 95, 22, ollos="abertos", cabeza=-8)
    return f


def conto_136_s4_4():
    f = fondo("#fed7aa") + chao(66, "#cbd5e1", "#94a3b8")
    # escaparate con boneco sen abrigo tremendo
    f += [rrect(86, 22, 58, 52, 2, f="#e0f2fe", s=LIÑA, sw=1.6),
          elipse(115, 42, 6, 6, f="#fde68a", s=LIÑA, sw=1.1),
          rrect(108, 48, 14, 22, 2, f="#f8fafc", s=LIÑA, sw=1.1)] + liñas("M100 54 L103 54 M127 54 L130 54", "#38bdf8", 1.5)
    f += cr4(ROSA132, 56, 94, 58, man_e=(46, 74), man_d=(66, 74), mira=(1, -.2), boca="o")
    f += abrigo_v(56, 76, .75)
    f += adulta(MAMA136, 26, 94, 82, ((14, 58), (12, 68)), ((38, 58), (44, 68)), mira=(1, .1), boca="sorriso")
    return f


def conto_136_s4_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + caixa_doazon(68, 62, 46, 32, postal=True)
    f += abrigo_v(91, 56, .85, dobrado=True)
    f += cr4(ROSA132, 44, 95, 58, man_e=(32, 74), man_d=(72, 64), mira=(1, .1), boca="sorriso")
    f += adulta(MESTRA121, 134, 95, 82, ((122, 58), (124, 64)), ((146, 58), (148, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(134, 95, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_136_s4_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + caixa_doazon(96, 62, 44, 32, postal=True)
    f += cr4(ROSA132, 48, 95, 58, man_e=(36, 74), man_d=(72, 68), mira=(1, 0), boca="aberta", ollos="risa")
    # 4 castañas exactas saíndo do peto!
    for cx, cy in [(68, 66), (75, 63), (82, 66), (75, 70)]:
        f.append(elipse(cx, cy, 3.0, 2.6, f="#7c2d12", s=LIÑA, sw=.8))
    f += adulta(MESTRA121, 144, 95, 78, ((134, 60), (132, 68)), ((154, 60), (156, 68)), mira=(-1, .1), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(144, 95, 78)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += lua_pano(22, 95, 22, ollos="abertos", cabeza=8)
    return f


def conto_136_s4_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(118, 18, 32, 76, 1.5, f="#cfe9fa", s=LIÑA, sw=1.4)]
    f += caixa_doazon(22, 66, 36, 28)
    f += adulta(PAPA136, 94, 95, 84, ((80, 56), (102, 60)), ((108, 56), (86, 60)), mira=(-1, .1), boca="o")
    cx, cy, e = cabeza_de(94, 95, 84)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += liñas("M72 48 L75 48 M112 48 L115 48", "#38bdf8", 1.5)
    f += cr4(ROSA132, 70, 95, 58, man_e=(60, 74), man_d=(88, 68), mira=(1, -.1), boca="aberta", ollos="risa")
    return f


# ============================================================ 138 · A ponte de cordas
def conto_138_s2_1():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + ponte_cordas(58, 142, 70)
    f += cr4(TOME129, 34, 94, 58, man_e=(24, 72), man_d=(44, 72), mira=(1, 0), boca="o", ollos="grandes")
    return f


def conto_138_s2_2():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + ponte_cordas(58, 140, 70)
    f += cr4(NOA44, 98, 70, 52, man_e=(86, 48), man_d=(110, 48), mira=(0, 0), boca="aberta", ollos="risa", brazos="arriba")
    f += cr4(LEO138, 146, 94, 54, mira=(-1, 0), boca="sorriso")
    f += cr4(TOME129, 32, 94, 58, man_e=(24, 62), man_d=(40, 62), mira=(1, 0), boca="triste", ollos="pechados")
    return f


def conto_138_s2_3():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + ponte_cordas(58, 142, 70)
    f += cr4_s(TOME129, 44, 94, 56, man_e=(34, 74), man_d=(72, 68), mira=(1, .1), boca="o", ollos="grandes")
    f += liñas("M80 76 L80 86", "#e2574c", 1.8)
    return f


def conto_138_s2_4():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + ponte_cordas(40, 124, 70)
    f += cr4(LEO138, 36, 94, 56, man_e=(26, 74), man_d=(52, 68), mira=(1, 0), boca="sorriso")
    f += cr4(TOME129, 68, 74, 56, man_e=(52, 68), man_d=(92, 64), mira=(1, 0), boca="o")
    f += cr4(NOA44, 118, 94, 56, man_e=(92, 64), man_d=(130, 74), mira=(-1, 0), boca="sorriso")
    return f


def conto_138_s2_5():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + ponte_cordas(38, 122, 70)
    f += cr4(TOME129, 80, 74, 58, man_e=(54, 48), man_d=(106, 48), mira=(0, 0), boca="aberta", ollos="risa", brazos="arriba")
    f += cr4(LEO138, 26, 94, 54, boca="aberta", ollos="risa")
    f += cr4(NOA44, 134, 94, 54, boca="aberta", ollos="risa")
    f += lua_pano(146, 92, 20, pose="tumbada", ollos="abertos")
    return f


def conto_138_s2_6():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + sol_grande(140, 16, 8)
    f += cr4(TOME129, 80, 94, 58, inclina=10, man_e=(64, 74), man_d=(98, 74), mira=(0, .2), boca="aberta", ollos="risa")
    f += adulta(MESTRA121, 30, 94, 82, ((18, 56), (16, 54)), ((40, 60), (26, 58)), mira=(1, .1), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(30, 94, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += palmas(20, 56, MESTRA121["pel"], .18)
    f += cr4(NOA44, 118, 94, 54, boca="sorriso") + cr4(LEO138, 144, 94, 54, boca="sorriso")
    return f


def conto_138_s2_7():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + ponte_cordas(36, 126, 70)
    # mestra cruzando a ponte baixa a catro patas coas gafas vermellas na punta!
    f += adulta(MESTRA121, 80, 78, 66, ((66, 62), (62, 74)), ((94, 62), (98, 74)), cadeira=(80, 68), mira=(1, .2), boca="o")
    cx, cy, e = cabeza_de(80, 78, 66)
    f += armazon_lentes(cx + 3, cy + 4, e, "#d8342c")
    f += cr4(TOME129, 134, 94, 56, man_e=(122, 68), man_d=(146, 74), mira=(-1, -.1), boca="aberta", ollos="risa")
    f += lua_pano(24, 92, 20, ollos="abertos", cabeza=8)
    return f


# ============================================================ 139 · O horario do tren
def conto_139_s3_1():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + [rrect(0, 58, 160, 8, 0, f="#64748b")]
    f += tren(128, 48, 1.0) + liñas("M92 48 L100 48 M90 42 L98 42", "#64748b", 1.5)
    f += cr4(DANIELA, 62, 94, 58, man_e=(50, 74), man_d=(92, 54), mira=(1, -.2), boca="o", ollos="grandes")
    f += adulta(PAPA139, 30, 94, 82, ((18, 58), (16, 68)), ((42, 58), (46, 68)), mira=(1, 0), boca="triste")
    f += [rrect(12, 74, 16, 18, 2, f="#8c5b2b", s=LIÑA, sw=1.2)]
    return f


def conto_139_s3_2():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + [elipse(132, 24, 9, 9, f=BRANCO, s=LIÑA, sw=1.4), ruta("M132 24 L132 18 M132 24 L137 24", s=LIÑA, sw=1.2)]
    f += [rrect(44, 78, 24, 16, 2, f="#8c5b2b", s=LIÑA, sw=1.3)]
    f += cr4_s(DANIELA, 56, 80, 56, man_e=(48, 66), man_d=(64, 66), mira=(0, 0), boca="triste")
    f += adulta(PAPA139, 108, 94, 82, ((96, 58), (100, 68)), ((120, 58), (116, 68)), mira=(-1, .1), boca="sorriso")
    return f


def conto_139_s3_3():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68)
    # panel de horarios con debuxos de trens e reloxos!
    f += [rrect(52, 16, 68, 44, 2.5, f="#1e293b", s="#64748b", sw=1.8),
          rrect(58, 22, 22, 12, 1.5, f="#e2574c"), elipse(100, 28, 7, 7, f=BRANCO),
          rrect(58, 40, 22, 12, 1.5, f="#f5c443"), elipse(100, 46, 7, 7, f=BRANCO)]
    f += cr4(DANIELA, 38, 95, 58, man_e=(26, 74), man_d=(62, 46), mira=(1, -.3), boca="aberta", ollos="risa")
    f += adulta(PAPA139, 134, 95, 82, ((122, 58), (120, 68)), ((146, 58), (148, 68)), mira=(-1, -.2), boca="o", ollos="grandes")
    return f


def conto_139_s3_4():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68)
    f += [rrect(94, 26, 54, 42, 2, f="#fef3c7", s=LIÑA, sw=1.4), rrect(108, 36, 26, 12, 1, f="#60a5fa")]
    f += cr4(DANIELA, 44, 95, 58, man_e=(32, 74), man_d=(60, 56), mira=(1, 0), boca="aberta", ollos="risa")
    f += mh((60, 56), DANIELA["pel"], 3.2)
    f += adulta(PAPA139, 78, 95, 82, ((66, 58), (64, 68)), ((90, 58), (94, 68)), mira=(-1, .1), boca="sorriso")
    f += [rrect(86, 46, 14, 18, 3, f="#3f9a5e", s=LIÑA, sw=1.2)] + lua_pano(93, 46, 16, ollos="abertos")
    return f


def conto_139_s3_5():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8")
    f += [elipse(132, 20, 9, 9, f=BRANCO, s=LIÑA, sw=1.4), ruta("M132 20 L132 14 M132 20 L137 22", s=LIÑA, sw=1.2)]
    f += [ruta("M46 72 L106 72", s="#e2574c", sw=6.2), elipse(76, 66, 6.2, 5.2, f="#f5c443", s=LIÑA, sw=1.1)]
    f += cr4(DANIELA, 40, 94, 58, man_e=(28, 74), man_d=(48, 72), mira=(1, 0), boca="aberta", ollos="risa")
    f += adulta(PAPA139, 118, 94, 82, ((106, 60), (104, 72)), ((130, 60), (132, 70)), mira=(-1, .1), boca="sorriso")
    return f


def conto_139_s3_6():
    f = fondo("#cfe9fa") + sol_grande(134, 16, 9) + [rrect(0, 54, 160, 22, 0, f="#3a92c4")]
    # ponte de ferro de Porto e barcos de cores
    f += [ruta("M18 54 Q80 18 142 54 M18 42 L142 42", s="#475569", sw=2.6)]
    f += [poli([(42, 62), (62, 62), (58, 69), (46, 69)], f="#e2574c", s=LIÑA, sw=1.0),
          poli([(98, 64), (118, 64), (114, 71), (102, 71)], f="#f5c443", s=LIÑA, sw=1.0)]
    f += chao(74, "#cbd5e1", "#94a3b8")
    f += adulta(PAPA139, 64, 96, 80, ((52, 60), (50, 70)), ((76, 60), (80, 72)), mira=(1, .1), boca="sorriso")
    f += cr4(DANIELA, 94, 96, 56, man_e=(80, 72), man_d=(106, 74), mira=(0, 0), boca="aberta", ollos="risa")
    return f


def conto_139_s3_7():
    f = fondo("#cfe9fa") + [rrect(0, 56, 160, 18, 0, f="#3a92c4")] + chao(72, "#cbd5e1", "#94a3b8")
    f += cr4(DANIELA, 44, 96, 58, man_e=(32, 74), man_d=(62, 68), mira=(1, 0), boca="aberta", ollos="risa")
    f += [rrect(60, 58, 18, 14, 1, f=BRANCO, s=LIÑA, sw=1.1)] + xeado(66, 65, "#f472b6", .45) + xeado(73, 65, "#38bdf8", .45)
    f += adulta(PAPA139, 114, 96, 82, ((100, 58), (94, 62)), ((128, 58), (134, 62)), mira=(-1, .1), boca="o", ollos="grandes")
    # un xeado en cada man de papá!
    f += xeado(92, 58, "#f472b6", .95) + xeado(136, 58, "#78350f", .95)
    return f


# ============================================================ 140 · Os dous aros de Brais
def conto_140_s4_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + aro_chan(52, 86, 26, 9, "#3b82f6") + aro_chan(110, 86, 26, 9, "#e2574c")
    f += ficha(52, 84, "#3f9a5e", "vet")
    f += cr4(BRAIS, 34, 94, 58, man_e=(22, 74), man_d=(48, 78), mira=(1, .2), boca="sorriso")
    f += adulta(IRIA, 132, 94, 56, ((122, 74), (120, 78)), ((142, 74), (144, 78)), mira=(-1, .1), boca="o")
    return f


def conto_140_s4_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + aro_chan(50, 88, 24, 8, "#3b82f6") + aro_chan(110, 88, 24, 8, "#e2574c")
    f += cr4(BRAIS, 78, 94, 58, man_e=(66, 62), man_d=(88, 48), mira=(0, 0), boca="o")
    f += ficha(88, 42, "#f5c443", "pan")
    f += cr4(IRIA, 132, 94, 56, man_e=(114, 74), man_d=(144, 76), mira=(-1, .1), boca="sorriso")
    return f


def conto_140_s4_3():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + [rrect(16, 28, 38, 44, 3, f="#78350f", s=LIÑA, sw=1.4), rrect(22, 42, 26, 22, 2, f="#1f2937")]
    f += adulta(PANADEIRO, 82, 95, 82, ((70, 56), (94, 62)), ((94, 56), (98, 66)), mira=(1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(82, 95, 82)
    f += bigote(cx, cy, e, "#d4a017")
    f += [rrect(92, 58, 20, 8, 3, f="#d4a35a", s=LIÑA, sw=1.1)]
    f += cr4(BRAIS, 48, 95, 56, mira=(1, 0), boca="o", ollos="grandes")
    f += adulta(MAMA140, 128, 95, 82, ((116, 58), (112, 64)), ((140, 58), (142, 68)), mira=(-1, .1), boca="sorriso")
    return f


def conto_140_s4_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # aros superpostos coma un oito coa ficha do panadeiro no centro!
    f += aro_chan(64, 86, 28, 10, "#3b82f6") + aro_chan(96, 86, 28, 10, "#e2574c")
    f += ficha(80, 84, "#f5c443", "pan")
    f += cr4(BRAIS, 34, 94, 58, man_e=(22, 74), man_d=(68, 82), mira=(1, .2), boca="aberta", ollos="risa")
    f += cr4(IRIA, 130, 94, 56, boca="o", ollos="grandes")
    f += lua_pano(104, 88, 18, ollos="abertos", cabeza=-8)
    return f


def conto_140_s4_5():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 72, 22)
    f += [elipse(74, 70, 16, 5, f=BRANCO), elipse(74, 68, 9, 6, f="#fef3c7", s=LIÑA, sw=1.1)]
    f += cr4(BRAIS, 50, 95, 58, man_e=(40, 72), man_d=(66, 68), mira=(1, .1), boca="aberta", ollos="risa", mandil=BRANCO)
    f += [elipse(46, 54, 4.2, 3.0, f="#ffffffcc"), elipse(55, 56, 3.5, 2.5, f="#ffffffcc")]
    f += adulta(PANADEIRO, 122, 95, 82, ((110, 58), (108, 68)), ((134, 58), (138, 68)), mira=(-1, .1), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(122, 95, 82)
    f += bigote(cx, cy, e, "#d4a017")
    return f


def conto_140_s4_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 72, 22)
    # can de pan dourado con orellas longas e rabo
    f += [elipse(78, 68, 12, 5.5, f="#d4a35a", s=LIÑA, sw=1.2), elipse(90, 63, 5.5, 4.5, f="#d4a35a", s=LIÑA, sw=1.2),
          elipse(94, 65, 2.2, 5.5, f="#b47b34", s=LIÑA, sw=.9),
          ruta("M66 68 Q60 62 63 58", s="#b47b34", sw=2.6)]
    f += adulta(VET, 122, 95, 82, ((108, 56), (92, 62)), ((134, 58), (136, 68)), mira=(-1, .2), boca="recta")
    f += cr4(BRAIS, 34, 95, 56, boca="sorriso") + cr4(IRIA, 146, 95, 54, boca="aberta", ollos="risa")
    return f


def conto_140_s4_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + aro_chan(64, 88, 26, 9, "#3b82f6") + aro_chan(96, 88, 26, 9, "#e2574c")
    f += adulta(MAMA140, 80, 94, 78, ((68, 58), (72, 68)), ((92, 58), (88, 68)), mira=(0, .1), boca="sorriso")
    # papá coa camisa colgando dun fío cosido ao pantalón!
    f += adulta(PAPA140, 126, 95, 82, ((114, 58), (112, 68)), ((138, 58), (140, 68)), mira=(-1, .1), boca="o")
    cx, cy, e = cabeza_de(126, 95, 82)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += [ruta("M126 70 Q138 78 142 88", s="#e2574c", sw=1.4), rrect(138, 86, 12, 8, 1.5, f="#f7f3e3", s=LIÑA, sw=1.0)]
    f += cr4(BRAIS, 32, 95, 56, boca="aberta", ollos="risa")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "136_s4": ("Rosa abraza o abrigo vermello xunto á caixa.", "Nube de lembranza co arco da vella.",
               "Rosa debuxa a avoa na postal.", "Rosa mira o boneco sen abrigo no escaparate.",
               "Abrigo dobrado na caixa coa postal enriba.", "Rosa saca catro castañas do peto.",
               "Papá treme en manga curta e Rosa abrázao."),
    "138_s2": ("Tomé mira a ponte baixa con cóxegas na barriga.", "Noa salta na ponte e Tomé tapa os ollos.",
               "Tomé mide a altura da ponte á colchoneta.", "Leo e Noa axudan a Tomé a poñer un pé.",
               "Tomé abanéase rindo no medio da ponte.", "Tomé fai unha reverencia ao final.",
               "A mestra cruza a gatas coas gafas na punta."),
    "139_s3": ("Daniela sinala o tren que marcha.", "Daniela enfadada sentada na maleta.",
               "Daniela mira o panel de horarios.", "Daniela levanta tres dedos facendo o plan.",
               "Boneco nunha bufanda coma padiola.", "Paseo en Porto coa ponte e barcos.",
               "Papá cun xeado en cada man."),
    "140_s4": ("Brais pon dous aros no chan.", "Brais dubida coa ficha do panadeiro.",
               "O panadeiro entrega pan quente.", "Os dous aros coma un oito co panadeiro no medio.",
               "Brais amasa coa cara chea de fariña.", "A veterinaria examina o can de pan.",
               "Papá coa camisa cosida ao pantalón."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
