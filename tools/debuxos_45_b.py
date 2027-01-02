#!/usr/bin/env python3
"""Láminas dos contos 126 a 130 (de 4 a 5 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import sol_grande
from debuxos_23_a import bigote
from debuxos_23_d import IRIA
from debuxos_45_a import cr4, cr4_s, lua_pano, BRAIS

# ------------------------------------------------------------ personaxes
MARTIN = dict(pel="#f6c39a", pelo="curto", cor_pelo="#c2531f", roupa="#94a3b8", pantalon="#3c5a80", zapatos="#5a3a2a")
AVO126 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#e2e8f0", roupa="#4b5563", pantalon="#334155", zapatos="#3f2b1e", gorro="#2f6fc4")
PIO = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#1f1a1a", roupa="#f472b6", pantalon="#3c5a80", zapatos="#3f2b1e")
XIANA128 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#4a2c1a", roupa="#4f9b5e", vestido=True, pulseira="#e2574c", zapatos="#3f2b1e")
DIRECTORA = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#9ca3af", roupa="#7e22ce", falda="#581c87", zapatos="#3f2b1e")
TOME129 = dict(pel="#f4be94", pelo="curto", cor_pelo="#1f1a1a", roupa="#f7f3e3", chaleco="#f97316", pantalon="#4b5563", zapatos="#3f2b1e")
AVO129 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#8c5b34", pantalon="#4b5563", zapatos="#3f2b1e", gorro="#3f9a5e")
BREIXO130 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#6e4426", roupa="#f5c443", abrigo=True, pantalon="#334155", botas="#3f9a5e", zapatos="#3f9a5e")
SABELA_G = dict(tipo="adulta", pel="#f3c29c", pelo="cola", cor_pelo="#4a2c1a", roupa="#3f7a4d", pantalon="#2c553b", zapatos="#3f2b1e", sombreiro="#2c553b")
AVO130 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#e2e8f0", roupa="#60a5fa", pantalon="#4b5563", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def banco_mad(x=54, y=72, w=48):
    return [rrect(x, y, w, 10, 2, f="#b9773f", s=LIÑA, sw=1.4),
            rrect(x - 2, y + 10, w + 4, 6, 1.5, f="#c9a87e", s=LIÑA, sw=1.3),
            rrect(x + 3, y + 16, 4.5, 10, 1, f="#7a4c21", s=LIÑA, sw=1.1),
            rrect(x + w - 7.5, y + 16, 4.5, 10, 1, f="#7a4c21", s=LIÑA, sw=1.1)]


def metronomo(x, y, ang=0, t=1.0):
    f = [poli([(-10, 14), (10, 14), (5, -14), (-5, -14)], f="#b9773f", s=LIÑA, sw=1.4),
         rrect(-6.5, -10, 13, 18, 1, f="#fef3c7", s=LIÑA, sw=1.0)]
    p = [ruta("M0 10 L0 -12", s="#334155", sw=1.8), rrect(-2.5, -7, 5, 4, .8, f="#e2574c")]
    f += xiro_formas(p, ang, 0, 10)
    return poner(f, e=t, dx=x, dy=y)


def landra(x, y, t=1.0):
    return poner([elipse(0, 2, 4.5, 5.2, f="#a16207", s=LIÑA, sw=1.2),
                  ruta("M-5.2 -1 Q0 -6.5 5.2 -1 Z", f="#713f12", s=LIÑA, sw=1.2),
                  ruta("M0 -5 L1.5 -8.5", s="#451a03", sw=1.4)], e=t, dx=x, dy=y)


def cabra(x, y, t=1.0, espello=False):
    f = [elipse(0, 2, 11, 7, f=BRANCO, s=LIÑA, sw=1.4),
         elipse(11, -5, 5.5, 4.2, f=BRANCO, s=LIÑA, sw=1.3),
         ruta("M9 -9 L7 -14 M13 -9 L15 -14", s="#92400e", sw=1.6),
         elipse(13, -5.5, .9, .9, f=NEGRO),
         ruta("M-6 8 L-6 15 M-2 8 L-2 15 M4 8 L4 15 M8 8 L8 15", s="#64748b", sw=2.4),
         poli([(-11, 0), (-15, -4), (-11, 3)], f=BRANCO, s=LIÑA, sw=1.0)]
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def corte_aneis(x, y, r=14):
    f = [elipse(x, y, r, r * .85, f="#deb887", s="#7a4c21", sw=2.2)]
    for k in (1, 2, 3, 4, 5):
        rr = r * k / 6
        f.append(elipse(x, y, rr, rr * .82, f=None, s="#a67c52", sw=.9))
    return f


def tambor(x, y, t=1.0):
    return poner([rrect(-8, -5, 16, 10, 1.5, f="#e2574c", s=LIÑA, sw=1.2),
                  elipse(0, -5, 8, 2.8, f="#fef3c7", s=LIÑA, sw=1.1),
                  ruta("M-7 -3 L-2 4 L2 -3 L7 4", s="#f5c443", sw=1.0)], e=t, dx=x, dy=y)


# ============================================================ 126 · O escondedoiro de Martín
def conto_126_s2_1():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + arbore(134, 68, 42) + banco_mad(54, 70, 50)
    f += lua_pano(78, 96, 20, ollos="abertos", cabeza=8)
    f += cr4(MARTIN, 96, 92, 56, man_e=(84, 72), man_d=(108, 70), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr4(IRIA, 60, 92, 56, man_e=(48, 72), man_d=(84, 64), mira=(1, 0), boca="aberta", ollos="risa")
    return f


def conto_126_s2_2():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + arbore(136, 68, 42)
    # pelo roibo de Martín asomando detrás do banco!
    f += [elipse(94, 64, 9.2, 6.2, f="#c2531f", s=LIÑA, sw=1.3)]
    f += banco_mad(70, 68, 52)
    f += cr4(IRIA, 38, 94, 56, man_e=(26, 74), man_d=(62, 64), mira=(1, -.1), boca="aberta", ollos="risa")
    f += dedo((62, 64), (78, 62), IRIA["pel"], 2.3)
    return f


def conto_126_s2_3():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + banco_mad(44, 68, 40) + [rrect(120, 26, 18, 68, 2, f="#8a5a2b", s=LIÑA, sw=1.5)]
    f += cr4(IRIA, 30, 94, 56, man_e=(22, 62), man_d=(38, 62), mira=(-1, 0), boca="o", ollos="pechados")
    f += cr4_s(MARTIN, 96, 94, 48, man_e=(86, 76), man_d=(110, 76), mira=(1, 0), boca="sorriso")
    f += lua_pano(76, 94, 20, ollos="abertos", cabeza=8)
    return f


def conto_126_s2_4():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + banco_mad(34, 68, 44)
    # Martín asomando un ollo tras o tronco groso e tapando a boca
    f += cr4(MARTIN, 118, 94, 58, man_e=(110, 62), man_d=(130, 74), mira=(-1, 0), boca="aberta", ollos="risa")
    f += mh((110, 62), MARTIN["pel"], 3.0)
    f += [rrect(122, 20, 22, 74, 2, f="#8a5a2b", s=LIÑA, sw=1.6)]
    f += cr4(IRIA, 56, 90, 56, man_e=(44, 70), man_d=(68, 70), mira=(-1, 0), boca="o")
    return f


def conto_126_s2_5():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + banco_mad(30, 68, 42) + [rrect(124, 22, 20, 72, 2, f="#8a5a2b", s=LIÑA, sw=1.5)]
    f += cr4_s(IRIA, 50, 94, 52, man_e=(38, 78), man_d=(64, 78), mira=(0, .3), boca="o", ollos="grandes")
    f += cr4(MARTIN, 106, 78, 56, man_e=(90, 44), man_d=(122, 44), pe_e=(96, 74), pe_d=(116, 74), mira=(-1, 0), boca="aberta", ollos="risa", brazos="arriba")
    return f


def conto_126_s2_6():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + banco_mad(54, 62, 52)
    f += cr4_s(MARTIN, 66, 94, 54, man_e=(54, 76), man_d=(78, 76), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr4_s(IRIA, 94, 94, 54, man_e=(82, 76), man_d=(106, 76), mira=(-1, 0), boca="aberta", ollos="risa")
    f += golpes(80, 66, 6, "#e2574c", 4, -150, -30)
    return f


def conto_126_s2_7():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + [rrect(128, 22, 18, 72, 2, f="#8a5a2b", s=LIÑA, sw=1.5)]
    f += banco_mad(42, 68, 54)
    # avó sentado no banco cun xornal asomando sorrindo!
    f += adulta(AVO126, 68, 94, 74, ((56, 62), (58, 54)), ((80, 62), (78, 54)), cadeira=(68, 78), mira=(0, 0), boca="sorriso")
    f += [rrect(54, 56, 28, 18, 1, f="#e5e7eb", s=LIÑA, sw=1.2)]
    f += cr4(IRIA, 26, 82, 54, man_e=(14, 56), man_d=(38, 56), mira=(1, 0), boca="o", ollos="grandes", brazos="arriba")
    f += cr4(MARTIN, 120, 94, 54, man_e=(108, 74), man_d=(132, 74), mira=(-1, 0), boca="aberta", ollos="risa")
    return f


# ============================================================ 127 · O flamenco Pío
def conto_127_s3_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(36, 84, 88, 12, 3, f="#60a5fa", s=LIÑA, sw=1.4)]
    f += cr4(PIO, 68, 90, 56, inclina=12, man_e=(56, 62), man_d=(88, 72), pe_e=(64, 88), pe_d=(88, 78), mira=(1, .2), boca="o", ollos="grandes")
    f += cr4(IRIA, 122, 95, 56, boca="aberta", ollos="risa")
    f += lua_pano(20, 95, 22, ollos="abertos", cabeza=8)
    return f


def conto_127_s3_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(36, 84, 88, 12, 3, f="#60a5fa", s=LIÑA, sw=1.4)]
    f += cr4(PIO, 68, 92, 56, man_e=(54, 70), man_d=(82, 70), pe_e=(62, 90), pe_d=(84, 80), mira=(0, 0), boca="recta")
    f += [elipse(61, 58, 3.8, 2.8, f="#ef4444bb"), elipse(75, 58, 3.8, 2.8, f="#ef4444bb")]
    f += cr4(IRIA, 122, 95, 56, man_e=(112, 62), man_d=(132, 74), mira=(-1, 0), boca="aberta", ollos="risa")
    return f


def conto_127_s3_3():
    f = cuarto("#f8fafc", "#dfcfa9", "#a89262", y=68) + [rrect(36, 84, 88, 12, 3, f="#60a5fa", s=LIÑA, sw=1.4)]
    # mancha azul na parede branca á altura dos ollos
    f += [elipse(26, 52, 4.5, 4.2, f="#2563eb")]
    f += cr4(PIO, 72, 92, 58, man_e=(60, 72), man_d=(84, 72), pe_e=(68, 90), pe_d=(86, 80), mira=(-1, -.1), boca="recta")
    f += cr4(IRIA, 124, 95, 56, mira=(-1, 0), boca="o")
    return f


def conto_127_s3_4():
    f = cuarto("#f8fafc", "#dfcfa9", "#a89262", y=68) + [rrect(36, 84, 88, 12, 3, f="#60a5fa", s=LIÑA, sw=1.4), elipse(24, 52, 4.5, 4.2, f="#2563eb")]
    # Pío nun pé cos brazos abertos coma ás de avión
    f += cr4(PIO, 72, 92, 58, man_e=(42, 60), man_d=(102, 60), pe_e=(68, 90), pe_d=(86, 78), mira=(-1, -.1), boca="sorriso")
    f += cr4(IRIA, 128, 95, 56, man_e=(116, 68), man_d=(140, 74), mira=(-1, 0), boca="o", ollos="grandes")
    return f


def conto_127_s3_5():
    f = cuarto("#f8fafc", "#dfcfa9", "#a89262", y=68) + [rrect(36, 84, 88, 12, 3, f="#60a5fa", s=LIÑA, sw=1.4), elipse(24, 52, 4.5, 4.2, f="#2563eb")]
    f += cr4(PIO, 68, 92, 58, man_e=(38, 60), man_d=(98, 60), pe_e=(64, 90), pe_d=(82, 78), mira=(-1, -.1), boca="sorriso")
    f += cr4(IRIA, 126, 95, 56, man_e=(112, 60), man_d=(140, 60), mira=(-1, 0), boca="aberta", ollos="risa")
    f += mh((112, 60), IRIA["pel"], 3.0) + mh((140, 60), IRIA["pel"], 3.0)
    return f


def conto_127_s3_6():
    f = cuarto("#f8fafc", "#dfcfa9", "#a89262", y=68) + [rrect(36, 84, 88, 12, 3, f="#60a5fa", s=LIÑA, sw=1.4)]
    f += cr4(PIO, 72, 92, 58, man_e=(42, 60), man_d=(102, 60), pe_e=(68, 90), pe_d=(86, 78), mira=(0, 0), boca="sorriso")
    f += cr4(IRIA, 98, 95, 56, man_e=(84, 72), man_d=(112, 74), mira=(-1, 0), boca="o")
    f += golpes(74, 68, 6, "#e2574c", 4, -150, -30) + lua_pano(138, 95, 22, ollos="abertos", cabeza=-8)
    return f


def conto_127_s3_7():
    f = cuarto("#f8fafc", "#dfcfa9", "#a89262", y=68) + [rrect(36, 84, 88, 12, 3, f="#60a5fa", s=LIÑA, sw=1.4)]
    # mosca voando en círculos
    f += [ruta("M60 30 Q84 18 96 34 Q82 48 60 30", s="#94a3b8", sw=1.1), elipse(96, 34, 2.2, 1.8, f=NEGRO)]
    f += cr4(PIO, 74, 92, 58, inclina=-8, man_e=(46, 56), man_d=(102, 62), pe_e=(68, 90), pe_d=(88, 78), mira=(1, -.6), boca="o", ollos="grandes")
    f += cr4_s(IRIA, 124, 95, 54, boca="aberta", ollos="risa")
    return f


# ============================================================ 128 · O metrónomo de Xiana
def conto_128_s4_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr4(XIANA128, 52, 95, 58, man_e=(42, 66), man_d=(62, 66), mira=(0, 0), boca="aberta", ollos="pechados")
    f += palmas(52, 60, XIANA128["pel"], .2) + golpes(52, 56, 9, "#e2574c", 5, -160, -20)
    f += cr4(BRAIS, 112, 95, 58, man_e=(102, 78), man_d=(122, 78), mira=(-1, 0), boca="recta")
    return f


def conto_128_s4_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # caracol debuxado na parede
    f += [elipse(132, 34, 8, 6.5, f="#c48a4a", s=LIÑA, sw=1.2), ruta("M132 34 m-3 0 a3 3 0 1 0 6 0", s="#7a4c21", sw=1.0)]
    f += cr4(XIANA128, 46, 95, 58, man_e=(36, 76), man_d=(56, 76), mira=(1, 0), boca="triste")
    f += cr4(BRAIS, 108, 95, 58, man_e=(96, 70), man_d=(126, 48), mira=(1, -.3), boca="recta")
    f += lua_pano(78, 95, 22, ollos="abertos", cabeza=-6)
    return f


def conto_128_s4_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 62, 22) + metronomo(80, 59, 18, 1.05)
    f += cr4(XIANA128, 40, 95, 58, man_e=(28, 74), man_d=(64, 58), mira=(1, -.1), boca="sorriso")
    f += cr4_s(BRAIS, 122, 95, 56, man_e=(110, 74), man_d=(134, 74), mira=(-1, 0), boca="sorriso")
    return f


def conto_128_s4_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # pizarra con 4 raias de xiz e Xiana contando dedos
    f += [rrect(58, 18, 44, 24, 2, f="#2f5e3d", s="#b9773f", sw=1.8)]
    for rx in (68, 76, 84, 92):
        f.append(ruta(f"M{rx} 24 L{rx} 36", s=BRANCO, sw=2.0))
    f += metronomo(80, 78, -14, .95)
    f += cr4(XIANA128, 40, 95, 58, man_e=(26, 60), man_d=(54, 60), mira=(0, -.1), boca="o", ollos="grandes")
    f += mh((26, 60), XIANA128["pel"], 3.0) + mh((54, 60), XIANA128["pel"], 3.0)
    f += cr4(BRAIS, 124, 95, 58, boca="sorriso")
    return f


def conto_128_s4_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 52, 22) + metronomo(80, 59, -18, 1.0)
    f += cr4(XIANA128, 42, 95, 58, man_e=(34, 66), man_d=(50, 66), mira=(1, -.1), boca="sorriso")
    f += palmas(42, 62, XIANA128["pel"], .18)
    f += cr4(BRAIS, 118, 95, 58, man_e=(110, 66), man_d=(126, 66), mira=(-1, 0), boca="aberta", ollos="risa")
    f += lua_pano(144, 95, 20, ollos="abertos", cabeza=-8)
    return f


def conto_128_s4_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + metronomo(30, 64, 0, .9)
    # porta pechada con 2 zapatos grandes asomando pola fenda de abaixo
    f += [rrect(98, 18, 42, 76, 1.5, f="#b9773f", s=LIÑA, sw=1.6), elipse(106, 56, 2.2, 2.2, f="#f5c443"),
          elipse(112, 95, 6.2, 3.0, f="#3f2b1e", s=LIÑA, sw=1.0), elipse(126, 95, 6.2, 3.0, f="#3f2b1e", s=LIÑA, sw=1.0)]
    f += cr4(XIANA128, 54, 95, 58, man_e=(46, 68), man_d=(62, 68), mira=(1, 0), boca="o")
    f += cr4(BRAIS, 80, 95, 56, man_e=(72, 68), man_d=(88, 68), mira=(1, 0), boca="aberta", ollos="risa")
    return f


def conto_128_s4_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(94, 18, 44, 76, 1.5, f="#fef3c7", s=LIÑA, sw=1.4)]
    f += adulta(DIRECTORA, 114, 95, 82, ((98, 56), (92, 60)), ((130, 56), (132, 60)), mira=(-1, .1), boca="triste")
    # caixa chea de tambores
    f += [rrect(88, 56, 48, 20, 2, f="#c8925a", s=LIÑA, sw=1.4)] + tambor(100, 52, .85) + tambor(118, 52, .85)
    f += cr4(XIANA128, 46, 95, 58, man_e=(34, 74), man_d=(64, 56), mira=(1, -.1), boca="recta")
    f += dedo((64, 56), (76, 52), XIANA128["pel"], 2.3)
    return f


# ============================================================ 129 · Os dez pasos de Tomé
def conto_129_s1_1():
    f = fondo("#cfe9fa") + [poli([(0, 96), (160, 24), (160, 96)], f="#78b85c", s=LIÑA, sw=1.3)]
    for i in range(6):
        f.append(rrect(22 + i * 18, 86 - i * 9, 18, 6, 1, f="#cbd5e1", s=LIÑA, sw=.9))
    # miradoiro de madeira alá arriba
    f += [rrect(128, 16, 26, 16, 1.5, f="#b9773f", s=LIÑA, sw=1.3)]
    f += cr4(TOME129, 70, 74, 54, man_e=(56, 52), man_d=(84, 50), mira=(1, -.4), boca="aberta", ollos="risa")
    f += adulta(AVO129, 26, 94, 76, ((14, 60), (14, 70)), ((38, 60), (46, 72)), mira=(1, -.3), boca="sorriso")
    f += [ruta("M46 68 L48 92", s="#7a4c21", sw=2.6)]
    return f


def conto_129_s1_2():
    f = fondo("#cfe9fa") + [poli([(0, 96), (160, 24), (160, 96)], f="#78b85c", s=LIÑA, sw=1.3)]
    for i in range(5):
        f.append(rrect(28 + i * 20, 86 - i * 9, 20, 7, 1, f="#cbd5e1", s=LIÑA, sw=1.0))
    f += cr4_s(TOME129, 74, 86, 56, man_e=(62, 68), man_d=(86, 68), mira=(1, .1), boca="triste")
    f += [elipse(67, 52, 3.2, 2.2, f="#ef4444bb"), elipse(81, 52, 3.2, 2.2, f="#ef4444bb")]
    f += adulta(AVO129, 36, 94, 78, ((24, 58), (22, 68)), ((48, 58), (54, 70)), mira=(1, .2), boca="sorriso")
    f += [ruta("M54 68 L56 92", s="#7a4c21", sw=2.6)]
    return f


def conto_129_s1_3():
    f = fondo("#cfe9fa") + [poli([(0, 96), (160, 30), (160, 96)], f="#78b85c", s=LIÑA, sw=1.3)]
    f += [elipse(94, 62, 10, 7, f="#f8fafc", s=LIÑA, sw=1.3)] + arbore(134, 54, 34)
    f += cr4_s(TOME129, 60, 92, 54, man_e=(48, 74), man_d=(82, 64), mira=(1, -.2), boca="sorriso")
    f += adulta(AVO129, 28, 94, 76, ((16, 60), (14, 70)), ((40, 60), (46, 70)), mira=(1, .1), boca="sorriso")
    f += lua_pano(112, 72, 20, ollos="abertos", cabeza=-8)
    return f


def conto_129_s1_4():
    f = fondo("#cfe9fa") + chao(66, "#78b85c", "#528c39")
    f += [elipse(26, 76, 8, 5.5, f="#f8fafc", s=LIÑA, sw=1.1)] + arbore(54, 70, 28)
    # cruz de madeira ao bordo do carreiro
    f += [rrect(120, 40, 5, 42, 1, f="#7a4c21", s=LIÑA, sw=1.2), rrect(112, 48, 21, 5, 1, f="#7a4c21", s=LIÑA, sw=1.2)]
    f += cr4(TOME129, 92, 94, 58, man_e=(80, 74), man_d=(104, 74), mira=(1, 0), boca="aberta", ollos="risa")
    f += adulta(AVO129, 36, 94, 76, ((24, 60), (22, 70)), ((48, 60), (52, 70)), mira=(1, 0), boca="sorriso")
    return f


def conto_129_s1_5():
    f = fondo("#b7dff7") + [rrect(0, 58, 160, 42, 0, f="#8cc275")]
    # aldea diminuta abaixo
    f += casa(32, 78, 10, 12, "#f4d9a8", "#c8553d") + casa(46, 78, 10, 12, "#fde68a", "#c8553d")
    f += [rrect(0, 46, 160, 6, 1, f="#b9773f", s=LIÑA, sw=1.3)]
    f += banco_mad(54, 70, 64)
    f += adulta(AVO129, 98, 94, 76, ((86, 60), (84, 70)), ((110, 60), (112, 70)), cadeira=(98, 80), mira=(-1, .1), boca="sorriso")
    f += cr4_s(TOME129, 68, 94, 54, man_e=(48, 62), man_d=(78, 76), mira=(-1, .1), boca="aberta", ollos="risa")
    return f


def conto_129_s1_6():
    f = fondo("#b7dff7") + chao(66, "#8cc275", "#5e9c4a") + banco_mad(52, 70, 64)
    # cabra branca lambendo a calva do avó!
    f += cabra(112, 58, 1.15, espello=True)
    f += adulta(AVO129, 86, 94, 76, ((74, 62), (72, 72)), ((98, 62), (104, 70)), cadeira=(86, 80), mira=(0, 0), boca="sorriso", ollos="pechados")
    f += [rrect(100, 64, 14, 7, 3, f="#3f9a5e", s=LIÑA, sw=1.1)]
    f += cr4_s(TOME129, 44, 94, 54, man_e=(32, 74), man_d=(64, 60), mira=(1, -.3), boca="aberta", ollos="risa")
    return f


def conto_129_s1_7():
    f = fondo("#cfe9fa") + [poli([(0, 32), (160, 96), (0, 96)], f="#78b85c", s=LIÑA, sw=1.3)]
    for i in range(5):
        f.append(rrect(22 + i * 22, 46 + i * 9, 20, 6, 1, f="#cbd5e1", s=LIÑA, sw=1.0))
    f += adulta(AVO129, 54, 74, 72, ((42, 42), (40, 52)), ((66, 42), (72, 52)), mira=(1, .2), boca="o")
    f += cr4(TOME129, 98, 92, 54, man_e=(88, 76), man_d=(108, 76), mira=(-1, -.2), boca="aberta")
    f += cabra(22, 48, .9)
    return f


# ============================================================ 130 · Os aneis do carballo
def conto_130_s2_1():
    f = fondo("#cfe9fa") + chao(66, "#78b85c", "#528c39")
    f += [rrect(94, 12, 34, 82, 2, f="#7a4c21", s=LIÑA, sw=1.6), elipse(111, 14, 48, 22, f="#4f9b5e", s=LIÑA, sw=1.4)]
    f += cr4(BREIXO130, 64, 94, 56, man_e=(52, 74), man_d=(84, 56), mira=(1, -.2), boca="aberta", ollos="risa")
    f += landra(86, 54, 1.15)
    f += adulta(SABELA_G, 28, 94, 82, ((16, 58), (14, 68)), ((40, 58), (44, 68)), mira=(1, .1), boca="sorriso")
    return f


def conto_130_s2_2():
    f = fondo("#cfe9fa") + chao(66, "#78b85c", "#528c39")
    f += [rrect(62, 0, 38, 94, 2, f="#7a4c21", s=LIÑA, sw=1.6)]
    f += cr4(BREIXO130, 81, 94, 58, man_e=(52, 68), man_d=(110, 68), mira=(0, -.5), boca="o", ollos="grandes")
    f += adulta(SABELA_G, 28, 94, 82, ((16, 58), (14, 68)), ((40, 58), (48, 66)), mira=(1, .1), boca="sorriso")
    f += [rrect(44, 62, 10, 12, 1.5, f="#fef3c7", s=LIÑA, sw=1.1)]
    return f


def conto_130_s2_3():
    f = fondo("#cfe9fa") + chao(66, "#78b85c", "#528c39")
    # póla cortada mostrando os aneis concéntricos!
    f += [rrect(58, 70, 54, 24, 4, f="#8a5a2b", s=LIÑA, sw=1.5)] + corte_aneis(62, 82, 14)
    f += cr4_s(BREIXO130, 36, 95, 52, man_e=(24, 78), man_d=(50, 76), mira=(1, .2), boca="o", ollos="grandes")
    f += lua_pano(132, 92, 22, ollos="abertos", cabeza=-10)
    return f


def conto_130_s2_4():
    f = fondo("#cfe9fa") + chao(66, "#78b85c", "#528c39")
    f += corte_aneis(80, 78, 19)
    f += cr4_s(BREIXO130, 40, 95, 54, man_e=(28, 76), man_d=(72, 76), mira=(1, .1), boca="o")
    f += adulta(SABELA_G, 122, 95, 76, ((106, 60), (88, 76)), ((134, 60), (136, 70)), cadeira=(120, 80), mira=(-1, .2), boca="sorriso")
    return f


def conto_130_s2_5():
    f = fondo("#cfe9fa") + chao(66, "#78b85c", "#528c39")
    f += [rrect(92, 0, 38, 94, 2, f="#7a4c21", s=LIÑA, sw=1.6)] + corte_aneis(58, 86, 10)
    f += cr4(BREIXO130, 78, 94, 58, man_e=(66, 74), man_d=(94, 66), mira=(1, -.3), boca="o", ollos="grandes")
    f += adulta(SABELA_G, 28, 94, 82, ((16, 58), (14, 68)), ((40, 58), (52, 74)), mira=(1, .2), boca="sorriso")
    return f


def conto_130_s2_6():
    f = fondo("#cfe9fa") + chao(66, "#78b85c", "#528c39")
    f += [elipse(80, 92, 22, 7, f="#7a4c21")] + landra(80, 86, 1.0)
    f += cr4_s(BREIXO130, 50, 95, 54, man_e=(38, 78), man_d=(76, 86), mira=(1, .2), boca="sorriso")
    f += adulta(SABELA_G, 122, 95, 82, ((108, 58), (104, 66)), ((134, 58), (136, 68)), mira=(-1, .2), boca="sorriso")
    f += [rrect(98, 62, 11, 13, 1.5, f="#fef3c7", s=LIÑA, sw=1.1)]
    return f


def conto_130_s2_7():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(AVO130, 96, 95, 82, ((84, 60), (82, 70)), ((108, 60), (112, 70)), cadeira=(94, 80), mira=(-1, 0), boca="recta")
    cx, cy, e = cabeza_de(96, 95, 82)
    f += bigote(cx, cy, e, "#e2e8f0")
    # engurras na fronte do avó!
    f += [ruta(f"M{cx-6} {cy-9} Q{cx} {cy-11} {cx+6} {cy-9} M{cx-5} {cy-6} Q{cx} {cy-8} {cx+5} {cy-6}", s="#8c5b34", sw=1.3)]
    f += cr4(BREIXO130, 54, 95, 56, man_e=(42, 74), man_d=(84, 34), mira=(1, -.4), boca="aberta", ollos="risa")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "126_s2": ("Iria pilla a Martín no patio.", "O pelo roibo de Martín asoma detrás do banco.",
               "Martín escórrese cara á árbore grosa.", "Martín asoma un ollo tras o tronco.",
               "Martín salta desde a árbore e Iria abre a boca.", "Senta escoitando os corazóns.",
               "O avó le o xornal sentado no banco."),
    "127_s3": ("Pío cae de lado facendo o flamenco.", "Pío aperta forte coa cara vermella.",
               "Pío mira a mancha azul da parede.", "Brazos abertos coma ás de avión.",
               "Pío aguanta dez segundos e Iria conta dez dedos.", "Iria escoita o corazón de Pío.",
               "Pío xira seguindo a mosca."),
    "128_s4": ("Xiana dá palmas moi rápido.", "Brais sinala o caracol na parede.",
               "Xiana sinala o metrónomo na mesa.", "Catro raias na pizarra e sete dedos.",
               "Xiana e Brais van ao ritmo do metrónomo.", "Dous zapatos grandes baixo a porta pechada.",
               "A directora cansa cunha caixa de tambores."),
    "129_s1": ("Tomé corre cara ao miradoiro arriba.", "Tomé cansado e vermello nos chanzos.",
               "Tomé conta dez chanzos ata a pedra branca.", "Tomé pasa xunto á cruz de madeira.",
               "Desde o miradoiro a aldea é diminuta.", "A cabra lambe a calva do avó.",
               "O avó para aos tres chanzos de baixar."),
    "130_s2": ("Breixo regálalle unha landra ao carballo.", "Breixo intenta rodear o tronco enorme.",
               "Póla caída cos aneis á vista.", "Breixo e Sabela contan os aneis.",
               "Breixo toca o tronco enorme respectuoso.", "Breixo planta a landra na terra.",
               "Breixo conta as engurras da fronte do avó."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
