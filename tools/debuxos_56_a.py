#!/usr/bin/env python3
"""Láminas dos contos 161 a 165 (de 5 a 6 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_23_a import bigote, NOA44, coche
from debuxos_23_c import armazon_lentes
from debuxos_45_a import lua_pano, MESTRA121, XURXO
from debuxos_45_c import IAGO134
from debuxos_45_d import LEO138
from debuxos_45_e import LIA142
from debuxos_45_g import SABELA154, XIAN154


# ------------------------------------------------------------ axudas 5-6
def cr5(asp, x, chan_y, alto=62, **kw):
    """Criatura de 5 a 6 anos (alto 60 a 66)."""
    return persoa(x, chan_y, alto, tipo="maior", **dict(asp, **kw))


def cr5_s(asp, x, chan_y, alto=62, **kw):
    e = alto / 96.0
    kw.setdefault("pe_e", (x - 16 * e, chan_y - 2))
    kw.setdefault("pe_d", (x + 16 * e, chan_y - 2))
    return persoa(x, chan_y, alto, tipo="maior", cadeira=(x, chan_y - 8 * e), **dict(asp, **kw))


def insignia(x, y, tipo="man", r=6.2):
    cor = {"man": "#e2574c", "ollo": "#2563eb", "chave": "#16a34a", "vasoira": "#d97706"}[tipo]
    f = [elipse(x, y, r, r, f=BRANCO, s=cor, sw=1.8)]
    if tipo == "man":
        f.append(elipse(x, y + .6, 2.8, 3.0, f=cor))
    elif tipo == "ollo":
        f += [elipse(x, y, 3.4, 2.0, f=None, s=cor, sw=1.2), elipse(x, y, 1.3, 1.3, f=cor)]
    elif tipo == "chave":
        f += [elipse(x - 2, y, 1.8, 1.8, f=None, s=cor, sw=1.2), ruta(f"M{x} {y} L{x+4} {y}", s=cor, sw=1.4)]
    elif tipo == "vasoira":
        f += [ruta(f"M{x} {y-4} L{x} {y+2}", s=cor, sw=1.4), poli([(x - 2.6, y + 4), (x + 2.6, y + 4), (x + 1.4, y + 1), (x - 1.4, y + 1)], f=cor)]
    return f


def cartel_votos(x=46, y=18, w=68, h=46, raias_n=(0, 0, 0)):
    f = [rrect(x, y, w, h, 2, f=BRANCO, s=LIÑA, sw=1.5),
         # libro azul, tobogán verde, cadro vermello
         rrect(x + 6, y + 6, 14, 16, 1.5, f="#3b82f6", s=LIÑA, sw=1.0),
         ruta(f"M{x+26} {y+22} L{x+36} {y+6} L{x+40} {y+22}", s="#16a34a", sw=3.2),
         rrect(x + 48, y + 6, 14, 16, 1.5, f="#e2574c", s=LIÑA, sw=1.0)]
    for col, (bx, n) in enumerate([(x + 13, raias_n[0]), (x + 33, raias_n[1]), (x + 55, raias_n[2])]):
        for i in range(n):
            rx = bx - (n - 1) * 2.5 + i * 5
            f.append(ruta(f"M{rx} {y+28} L{rx} {y+40}", s="#1f2937", sw=2.0))
    return f


def reloxo_maza(x, y, t=1.0):
    return poner([elipse(0, 0, 7.5, 7.0, f="#e2574c", s=LIÑA, sw=1.2),
                  elipse(0, -7, 2.2, 1.6, f="#16a34a"),
                  elipse(0, 0, 4.4, 4.4, f=BRANCO, s=LIÑA, sw=.9),
                  ruta("M0 0 L0 -3 M0 0 L2.5 1.5", s=LIÑA, sw=1.1)], e=t, dx=x, dy=y)


def bolsa_azul(x, y, aberta=False, t=1.0):
    f = [elipse(0, 4, 11, 12, f="#2563eb", s=LIÑA, sw=1.4)]
    if not aberta:
        f += [ruta("M-7 -4 L7 -4", s="#e2574c", sw=2.6)]
    else:
        f += [elipse(0, -5, 7.5, 3.0, f="#1e3a8a", s=LIÑA, sw=1.1)]
    return poner(f, e=t, dx=x, dy=y)


# ------------------------------------------------------------ personaxes
PAPA161 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#60a5fa", mandil="#f5c443", pantalon="#334155", zapatos="#3f2b1e")
MAMA161 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#334155", zapatos="#3f2b1e")
PAPA162 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#4b9c5c", pantalon="#334155", zapatos="#3f2b1e")
PAPA163 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#e8bd55", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
ROI164 = dict(pel="#f4be94", pelo="calvo", cor_pelo="#1f1a1a", roupa="#e2574c", pantalon="#334155", zapatos="#3f2b1e")
MENCIA164 = dict(pel="#f6c39a", pelo="trenzas", cor_pelo="#6e4426", lazo="#ffd23f", roupa="#f7f3e3", peto="#3c5a80", pantalon="#3c5a80", zapatos="#7a4a24")
AVO164 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#4b9c5c", pantalon="#4b5563", zapatos="#3f2b1e")
DUARTE165 = dict(pel="#f6c39a", pelo="punta", cor_pelo="#1f1a1a", roupa="#4b9c5c", pantalon="#334155", zapatos="#3f2b1e")
PAPA165 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#60a5fa", pantalon="#334155", zapatos="#f6c39a")
NENO_R = dict(pel="#f6c39a", pelo="curto", cor_pelo="#4a2c1a", roupa="#a855f7", pantalon="#334155", zapatos="#3f2b1e")


# ============================================================ 161 · A votación do libro
def conto_161_s1_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr5(SABELA154, 34, 95, 62, boca="o") + [rrect(26, 68, 16, 12, 1.5, f="#3b82f6", s=LIÑA, sw=1.1)]
    f += cr5(XIAN154, 70, 95, 62, man_e=(62, 54), man_d=(78, 54), boca="aberta", ollos="grandes") + golpes(70, 42, 8, "#e2574c", 4, -150, -30)
    f += cr5(NOA44, 106, 86, 60, man_e=(94, 48), man_d=(118, 48), boca="aberta", ollos="risa", brazos="arriba")
    f += adulta(MESTRA121, 138, 95, 80, ((126, 58), (124, 68)), ((148, 58), (150, 68)), boca="o")
    cx, cy, e = cabeza_de(138, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_161_s1_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # Xián coas 2 mans en alto + 1 pé levantado; outros 4 cunha man cada un; Sabela contando
    f += cr5(XIAN154, 32, 95, 62, man_e=(20, 34), man_d=(44, 34), pe_d=(44, 82), boca="aberta", ollos="risa", brazos="arriba")
    for nx in (62, 82, 102, 120):
        f += cr5(NENO_R, nx, 95, 56, man_d=(nx + 8, 36), boca="sorriso")
    f += cr5(SABELA154, 142, 95, 60, man_e=(130, 38), boca="o")
    return f


def conto_161_s1_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + cartel_votos(46, 16, 68, 46, (0, 0, 0))
    f += cr5(SABELA154, 44, 95, 60, boca="sorriso") + lua_pano(132, 94, 22, ollos="abertos")
    return f


def conto_161_s1_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + cartel_votos(46, 16, 68, 46, (1, 0, 0))
    f += cr5(SABELA154, 36, 95, 60, man_d=(56, 52), boca="sorriso")
    f += cr5(XIAN154, 122, 95, 60, man_d=(118, 76), boca="recta")
    return f


def conto_161_s1_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # EXACTAMENTE 3 raias baixo libro, 2 baixo tobogán, 1 baixo cadro!
    f += cartel_votos(46, 16, 68, 46, (3, 2, 1))
    f += cr5(SABELA154, 34, 95, 60, man_d=(64, 52), boca="aberta", ollos="risa")
    f += cr5(XIAN154, 124, 95, 58, boca="o") + cr5(NOA44, 146, 95, 56, boca="o")
    return f


def conto_161_s1_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + cartel_votos(34, 10, 56, 38, (3, 2, 1))
    f += cr5(SABELA154, 62, 95, 60, man_e=(48, 44), man_d=(76, 44), boca="aberta", ollos="risa", brazos="arriba")
    f += cr5(XIAN154, 98, 95, 58, boca="sorriso") + cr5(NOA44, 124, 95, 56, man_e=(116, 64), man_d=(132, 64), boca="aberta", ollos="risa")
    f += palmas(124, 58, NOA44["pel"], .18)
    return f


def conto_161_s1_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # papel con EXACTAMENTE 3 caras debuxadas
    f += [rrect(52, 22, 56, 32, 2, f=BRANCO, s=LIÑA, sw=1.4),
          elipse(64, 38, 6, 6, f="#f6c39a", s=LIÑA, sw=1.0), elipse(80, 38, 6, 6, f="#efba90", s=LIÑA, sw=1.0), elipse(96, 38, 6, 6, f="#f3c29c", s=LIÑA, sw=1.0)]
    f += cr5(SABELA154, 42, 95, 60, man_d=(58, 52), boca="sorriso")
    f += adulta(PAPA161, 118, 95, 80, ((106, 58), (104, 68)), ((130, 58), (138, 76)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(118, 95, 80)
    f += franxa(cx, cy, e, "#1f1a1a")
    f += lua_pano(144, 95, 22, ollos="abertos")
    return f


def conto_161_s1_8():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # papel coa cara de papá e EXACTAMENTE 3 raias debaixo
    f += [rrect(56, 22, 46, 36, 2, f=BRANCO, s=LIÑA, sw=1.4), elipse(79, 34, 7, 7, f="#efba90", s=LIÑA, sw=1.0),
          ruta("M70 44 L70 54 M79 44 L79 54 M88 44 L88 54", s="#1f2937", sw=2.4)]
    f += adulta(PAPA161, 122, 95, 80, ((110, 58), (106, 66)), ((134, 58), (138, 68)), boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(122, 95, 80)
    f += franxa(cx, cy, e, "#1f1a1a")
    f += cr5(SABELA154, 34, 95, 60, man_d=(62, 50), boca="aberta", ollos="risa")
    return f


# ============================================================ 162 · As tres insignias
def conto_162_s2_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(62, 68, 42, 26, 2, f="#c8925a", s=LIÑA, sw=1.5)]
    f += cr5(IAGO134, 36, 95, 60, man_d=(60, 68), boca="o") + cr5(LIA142, 118, 95, 58, boca="o") + cr5(XURXO, 142, 95, 58, boca="o")
    return f


def conto_162_s2_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(58, 70, 44, 24, 2, f="#c8925a", s=LIÑA, sw=1.5), rrect(54, 64, 52, 6, 1, f="#b9773f", s=LIÑA, sw=1.3)]
    f += cr5(LIA142, 38, 95, 60, man_d=(58, 66), boca="triste")
    f += cr5(XURXO, 122, 95, 60, man_e=(102, 66), boca="triste")
    f += cr5(IAGO134, 80, 74, 52, man_e=(70, 44), man_d=(90, 44), boca="o")
    return f


def conto_162_s2_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr5(XURXO, 98, 95, 62, boca="o") + [rrect(90, 64, 16, 12, 1, f=BRANCO, s=LIÑA, sw=1.1)]
    f += cr5(IAGO134, 48, 95, 60, man_d=(52, 54), boca="o")
    return f


def conto_162_s2_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 78, 22)
    # 3 círculos de cartulina: man vermella, ollo azul, chave verde
    f += insignia(58, 68, "man", 7.2) + insignia(80, 68, "ollo", 7.2) + insignia(102, 68, "chave", 7.2)
    f += cr5(IAGO134, 34, 95, 58, boca="sorriso") + cr5(LIA142, 128, 95, 58, boca="sorriso")
    f += lua_pano(146, 95, 20, ollos="abertos")
    return f


def conto_162_s2_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr5(IAGO134, 38, 95, 60, boca="aberta", ollos="risa") + insignia(38, 70, "ollo", 5.5)
    f += cr5(XURXO, 84, 95, 60, man_e=(70, 74), man_d=(98, 74), boca="aberta", ollos="risa") + insignia(84, 68, "man", 5.5)
    f += [rrect(70, 74, 28, 16, 2, f="#c8925a", s=LIÑA, sw=1.3)]
    f += cr5(LIA142, 128, 95, 60, boca="aberta", ollos="risa") + insignia(128, 70, "chave", 5.5)
    return f


def conto_162_s2_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(58, 70, 36, 22, 2, f="#c8925a", s=LIÑA, sw=1.4)]
    # 2 insignias de MAN nos peitos + 1 de OLLO na mesa
    f += cr5(IAGO134, 48, 95, 60, man_d=(62, 74), boca="aberta", ollos="risa") + insignia(48, 68, "man", 5.8)
    f += cr5(XURXO, 102, 95, 60, man_e=(90, 74), boca="aberta", ollos="risa") + insignia(102, 68, "man", 5.8)
    f += insignia(136, 76, "ollo", 5.6) + cr5(LIA142, 140, 95, 56, boca="sorriso")
    return f


def conto_162_s2_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(64, 72, 34, 20, 2, f="#c8925a", s=LIÑA, sw=1.4)]
    f += cr5(XURXO, 44, 95, 60, man_d=(48, 64), boca="aberta", ollos="risa") + insignia(48, 64, "man", 5.8)
    f += cr5(IAGO134, 82, 95, 58, man_e=(70, 48), man_d=(94, 48), boca="aberta", ollos="risa", brazos="arriba")
    f += adulta(MESTRA121, 128, 95, 80, ((116, 58), (114, 68)), ((140, 58), (142, 68)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(128, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_162_s2_8():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA162, 112, 95, 82, ((100, 58), (98, 68)), ((124, 58), (126, 68)), boca="o")
    cx, cy, e = cabeza_de(112, 95, 82)
    f += franxa(cx, cy, e, "#1f1a1a")
    f += insignia(112, 60, "vasoira", 6.5)
    f += cr5(IAGO134, 48, 95, 60, man_d=(78, 66), boca="aberta", ollos="risa") + [ruta("M76 52 L78 88", s="#92400e", sw=2.6)]
    return f


# ============================================================ 163 · A peza do faro
def conto_163_s3_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(58, 68, 44, 24, 2, f="#dbeafe", s=LIÑA, sw=1.4), rrect(74, 70, 12, 20, 1, f=BRANCO), poli([(72, 70), (88, 70), (80, 62)], f="#94a3b8")]
    f += cr5(NOA44, 38, 95, 60, man_d=(42, 60), boca="o") + cr5(LEO138, 124, 95, 60, boca="o")
    return f


def conto_163_s3_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(116, 48, 22, 16, 1.5, f="#f5c443", s=LIÑA, sw=1.2)]
    f += cr5(NOA44, 56, 95, 60, man_d=(80, 70), boca="o") + [elipse(84, 70, 5.2, 5.2, f="#e0f2fe88", s="#334155", sw=1.5)]
    f += cr5(LEO138, 96, 95, 60, boca="o") + lua_pano(24, 94, 22, ollos="abertos")
    return f


def conto_163_s3_3():
    f = cuarto("#f6f0e1", "#e0caa7", "#a88356", y=68) + [rrect(122, 56, 30, 38, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    # dúas raias paralelas finas no chan ata o estante!
    f += [ruta("M28 84 L120 84 M28 90 L120 90", s="#94a3b8", sw=1.4)]
    f += cr5_s(NOA44, 48, 95, 56, boca="o") + cr5_s(LEO138, 92, 95, 54, boca="o")
    return f


def conto_163_s3_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + coche(80, 88, "#f5c443", 1.15)
    f += cr5(LEO138, 120, 95, 60, man_e=(94, 82), boca="o", ollos="grandes") + cr5(NOA44, 38, 95, 60, man_d=(44, 62), boca="recta")
    return f


def conto_163_s3_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + coche(58, 88, "#f5c443", 1.15)
    f += [elipse(112, 66, 5.2, 5.2, f="#e2574c", s=LIÑA, sw=1.2)] + liñas("M74 82 Q94 72 108 68", "#e2574c", 1.6)
    f += cr5(NOA44, 30, 95, 56, boca="o", ollos="grandes") + cr5(LEO138, 134, 95, 56, boca="o")
    return f


def conto_163_s3_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(58, 68, 44, 24, 2, f="#dbeafe", s=LIÑA, sw=1.4), rrect(74, 70, 12, 20, 1, f=BRANCO), poli([(72, 70), (88, 70), (80, 62)], f="#e2574c")]
    f += cr5(NOA44, 42, 95, 60, man_d=(78, 62), boca="aberta", ollos="risa")
    f += cr5(LEO138, 122, 95, 60, boca="aberta", ollos="risa")
    return f


def conto_163_s3_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(118, 18, 32, 76, 1.5, f="#cfe9fa", s=LIÑA, sw=1.4)]
    for rx, ry, cor in [(88, 88, "#e2574c"), (102, 84, "#3b82f6"), (114, 90, "#f5c443")]:
        f.append(rrect(rx, ry, 8, 5, .8, f=cor))
    f += cr5(LEO138, 42, 95, 60, boca="triste") + cr5(NOA44, 78, 95, 60, man_d=(104, 82), boca="o")
    return f


def conto_163_s3_8():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + [rrect(68, 56, 72, 32, 5, f="#6b8e9b", s=LIÑA, sw=1.6)]
    f += adulta(PAPA163, 102, 95, 82, ((90, 58), (88, 68)), ((114, 58), (116, 68)), boca="aberta", ollos="risa")
    f += [elipse(84, 95, 6.2, 3.2, f="#7a4c21", s=LIÑA, sw=1.1)]
    f += cr5(NOA44, 38, 95, 60, man_d=(78, 90), boca="aberta", ollos="risa")
    return f


# ============================================================ 164 · O reloxo de mazá
def conto_164_s4_1():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + [rrect(66, 74, 28, 12, 3, f="#e2574c", s=LIÑA, sw=1.3), elipse(66, 86, 7, 7, f="#334155"), elipse(94, 86, 6, 6, f="#334155")]
    f += cr5(ROI164, 38, 94, 60, man_d=(68, 72), boca="aberta") + cr5(MENCIA164, 122, 94, 60, man_e=(92, 74), boca="aberta")
    return f


def conto_164_s4_2():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + [rrect(72, 76, 26, 12, 3, f="#e2574c", s=LIÑA, sw=1.3)]
    f += cr5(ROI164, 38, 94, 60, man_d=(52, 60), boca="aberta") + mh((52, 60), ROI164["pel"], 3.2)
    f += cr5(MENCIA164, 118, 94, 60, pe_e=(100, 82), boca="triste")
    return f


def conto_164_s4_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 58, 22) + reloxo_maza(80, 62, 1.2)
    f += cr5(MENCIA164, 48, 95, 60, man_d=(72, 62), boca="aberta", ollos="risa")
    f += adulta(MESTRA121, 126, 95, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_164_s4_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 68, 22)
    # pegadas azul + amarela = mancha verde no medio!
    f += [rrect(58, 58, 44, 16, 1.5, f=BRANCO, s=LIÑA, sw=1.2), elipse(74, 66, 6.2, 5.2, f="#3b82f6"), elipse(86, 66, 6.2, 5.2, f="#f5c443"), elipse(80, 66, 4.5, 4.6, f="#16a34a")]
    f += cr5(ROI164, 34, 95, 58, boca="recta") + cr5(MENCIA164, 126, 95, 58, boca="recta")
    return f


def conto_164_s4_5():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + [rrect(94, 74, 28, 12, 3, f="#e2574c", s=LIÑA, sw=1.3), elipse(94, 86, 7, 7, f="#334155"), elipse(122, 86, 6, 6, f="#334155")]
    f += cr5_s(MENCIA164, 108, 80, 56, boca="aberta", ollos="risa")
    f += cr5_s(ROI164, 42, 94, 56, pe_e=(32, 80), pe_d=(52, 80), boca="aberta", ollos="risa") + lua_pano(142, 94, 20, ollos="abertos")
    return f


def conto_164_s4_6():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + [rrect(72, 22, 4, 48, 1, f="#64748b"), rrect(84, 22, 4, 48, 1, f="#64748b"), rrect(68, 66, 24, 5, 1, f="#e2574c")]
    f += cr5(MENCIA164, 36, 94, 58, man_d=(58, 66), boca="sorriso") + reloxo_maza(60, 62, .95)
    f += cr5(ROI164, 128, 94, 58, boca="sorriso")
    return f


def conto_164_s4_7():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + [rrect(68, 66, 24, 5, 1, f="#e2574c")]
    f += cr5(MENCIA164, 36, 94, 58, man_d=(58, 66), boca="aberta", ollos="risa") + reloxo_maza(60, 62, .95)
    f += cr5(ROI164, 128, 94, 58, man_e=(118, 66), man_d=(138, 66), boca="aberta", ollos="risa") + palmas(128, 60, ROI164["pel"], .18)
    return f


def conto_164_s4_8():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + [rrect(62, 56, 36, 36, 4, f="#3f9a5e", s=LIÑA, sw=1.5)]
    f += adulta(PAPA163, 44, 95, 80, ((32, 58), (30, 68)), ((56, 58), (60, 68)), boca="triste")
    f += adulta(AVO164, 126, 95, 80, ((110, 56), (98, 56)), ((140, 56), (148, 56)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(126, 95, 80)
    f += bigote(cx, cy, e, "#cbd5e1")
    f += cr5(MENCIA164, 82, 95, 56, man_d=(82, 62), boca="sorriso") + reloxo_maza(82, 58, .85)
    return f


# ============================================================ 165 · A bolsa misteriosa
def conto_165_s1_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 62, 22) + bolsa_azul(80, 64, False, 1.1)
    f += cr5(DUARTE165, 38, 95, 62, inclina=8, boca="o", ollos="grandes")
    f += adulta(MESTRA121, 126, 95, 80, ((112, 58), (94, 62)), ((138, 58), (140, 68)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(126, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_165_s1_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 62, 22) + bolsa_azul(80, 64, True, 1.1)
    f += cr5(DUARTE165, 44, 95, 62, man_d=(78, 58), boca="recta", ollos="pechados")
    f += adulta(MESTRA121, 126, 95, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_165_s1_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + bolsa_azul(88, 72, False, 1.0)
    f += cr5(DUARTE165, 48, 95, 62, man_e=(36, 56), man_d=(52, 56), boca="aberta", ollos="risa")
    f += lua_pano(136, 95, 22, ollos="abertos")
    return f


def conto_165_s1_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 62, 22) + bolsa_azul(80, 64, False, 1.15)
    f += [elipse(80, 68, 7.5, 7.0, f=None, s="#93c5fd", sw=1.4)]
    f += cr5(DUARTE165, 38, 95, 60, man_e=(30, 56), man_d=(72, 64), boca="o")
    f += adulta(MESTRA121, 126, 95, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_165_s1_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 62, 22) + bolsa_azul(80, 64, True, 1.1)
    f += liñas("M76 54 Q79 48 76 42 M84 54 Q87 48 84 42", "#f59e0b", 1.5)
    f += cr5(DUARTE165, 48, 95, 60, man_e=(36, 56), boca="sorriso", ollos="pechados")
    return f


def conto_165_s1_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 62, 22) + bolsa_azul(80, 64, False, 1.1)
    f += golpes(80, 56, 8, "#f59e0b", 4, -150, -30)
    f += cr5(DUARTE165, 44, 95, 60, man_e=(34, 56), man_d=(70, 64), boca="aberta", ollos="risa")
    f += adulta(MESTRA121, 126, 95, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(126, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_165_s1_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 62, 22) + bolsa_azul(80, 68, True, 1.1)
    # bolo dourado saíndo da bolsa azul!
    f += [elipse(80, 54, 9.5, 6.2, f="#d4a35a", s=LIÑA, sw=1.3)]
    f += cr5(DUARTE165, 38, 95, 60, man_d=(68, 56), boca="aberta", ollos="risa")
    f += adulta(MESTRA121, 126, 95, 80, ((112, 56), (92, 54)), ((138, 58), (140, 68)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(126, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_165_s1_8():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # bolsa de papel cun calcetín gris asomando!
    f += [rrect(68, 62, 24, 22, 2, f="#d4a35a", s=LIÑA, sw=1.3), elipse(80, 60, 7.5, 5.2, f="#64748b", s=LIÑA, sw=1.1)]
    f += cr5(DUARTE165, 40, 95, 60, man_d=(42, 60), boca="triste")
    f += adulta(PAPA165, 122, 95, 82, ((108, 58), (94, 62)), ((134, 58), (138, 68)), boca="aberta", ollos="risa")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "161_s1": ("Todos berran á vez na aula.", "Xián coas dúas mans en alto e os outros cunha.",
               "Cartel cos tres debuxos: libro, tobogán e cadro.", "Nena pinta unha raia e Xián coa man no peto.",
               "Tres raias baixo o libro, dúas e unha.", "Gaña o libro e todos celebran.",
               "Cartel con tres caras para a cea.", "Papá abraiado coas tres raias baixo a súa cara."),
    "162_s2": ("Iago sinala a caixa pesada.", "Lía e Xurxo tiran da tapa.",
               "Papel con letras pegado no peito de Xurxo.", "Tres insignias: man, ollo e chave.",
               "Cada quen coa súa insignia.", "Dúas insignias de man e o ollo na mesa.",
               "Xurxo bica a súa insignia de man.", "Papá coa insignia de vasoira."),
    "163_s3": ("Puzle do faro sen o tellado vermello.", "Noa mira o peto de Leo coa lupa.",
               "Dúas raias paralelas no chan ata o estante.", "Coche amarelo xunto á alfombra.",
               "Coche amarelo contra o botón vermello.", "Noa encaixa o tellado vermello.",
               "Papel xunto á porta aberta.", "A zapatilla de papá baixo o sofá."),
    "164_s4": ("Roi e Mencía tiran do triciclo vermello.", "Roi conta rápido cos dedos.",
               "Reloxo con forma de mazá vermella.", "Pegadas azul e amarela formando verde.",
               "Mencía pedalea e Roi move os pés no aire.", "Os dous pequenos no bambán.",
               "Promesa co reloxo de mazá.", "Papá cédelle a butaca ao avó."),
    "165_s1": ("Bolsa azul atada con cordón vermello.", "Duarte mete a man cos ollos pechados.",
               "Duarte toca o nariz e a orella.", "Duarte nota a forma redonda na bolsa.",
               "Duarte cheira a bolsa cos ollos pechados.", "Duarte peta na bolsa e escoita.",
               "A mestra saca o bolo dourado.", "Calcetín gris asomando da bolsa do pai."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
