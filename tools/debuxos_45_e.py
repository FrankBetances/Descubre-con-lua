#!/usr/bin/env python3
"""Láminas dos contos 141 a 145 (de 4 a 5 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta as _adulta0, franxa, cuarto
from debuxos_02_d import mh
from debuxos_23_a import bigote, molinillo
from debuxos_45_a import cr4, cr4_s, lua_pano, BRAIS, XURXO, BRUNO124, NELA123, CARLA124, culler_pau
from debuxos_45_b import DIRECTORA
from debuxos_45_c import MARTINO132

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
UXIA141 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#4a2c1a", roupa="#3b82f6", abrigo=True, pantalon="#334155", zapatos="#3f2b1e")
AVOA141 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#d1d5db", roupa="#3f9a5e", falda="#4b5563", zapatos="#3f2b1e")
SEÑOR141 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e", lentes=True)

LIA142 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#6e4426", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
ESTEFANIA = dict(pel="#e9ad84", pelo="rizos", cor_pelo="#1f1a1a", roupa="#f472b6", pantalon="#4b5563", zapatos="#3f2b1e")
MESTRA_MAGA = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#4a2c1a", roupa="#1e3a8a", abrigo=True, pantalon="#334155", zapatos="#3f2b1e")

LOIS143 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#c2531f", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
MAMA144 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#5b3418", roupa="#e2574c", falda="#334155", zapatos="#3f2b1e")
AVO145 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#f7f3e3", chaleco="#2f6fc4", pantalon="#4b5563", zapatos="#3f2b1e")
PAPA145 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def coroa(x, y, t=1.0, cor="#f5c443"):
    return poner([poli([(-9, 4), (-11, -7), (-4, -1), (0, -9), (4, -1), (11, -7), (9, 4)],
                       f=cor, s=LIÑA, sw=1.2)], e=t, dx=x, dy=y)


def escenario(cor_cortina="#dc2626"):
    return (cuarto("#fef3c7", "#b9773f", "#7a4c21", y=68) +
            [rrect(0, 10, 18, 60, 1, f=cor_cortina, s=LIÑA, sw=1.3),
             rrect(142, 10, 18, 60, 1, f=cor_cortina, s=LIÑA, sw=1.3),
             rrect(0, 0, 160, 12, 0, f=cor_cortina, s=LIÑA, sw=1.3)])


def cesta(x, y, ic="estrela"):
    f = [rrect(x - 18, y - 10, 36, 18, 3, f="#d4a35a", s=LIÑA, sw=1.4),
         ruta(f"M{x-18} {y-4} L{x+18} {y-4} M{x-18} {y+2} L{x+18} {y+2}", s="#92400e", sw=1.0)]
    if ic == "estrela":
        f += estrela(x, y - 1, 5.2, "#f5c443")
    elif ic == "escudo":
        f.append(poli([(x - 5, y - 6), (x + 5, y - 6), (x + 5, y), (x, y + 5), (x - 5, y)], f="#e2574c", s=LIÑA, sw=.9))
    return f


def dado(x, y, n=1, s=11):
    f = [rrect(x - s / 2, y - s / 2, s, s, 2, f=BRANCO, s=LIÑA, sw=1.2)]
    pts = {1: [(0, 0)], 2: [(-2.5, -2.5), (2.5, 2.5)]}.get(n, [(0, 0)])
    for dx, dy in pts:
        f.append(elipse(x + dx, y + dy, 1.3, 1.3, f=NEGRO))
    return f


def calcetin_t(x, y, t=1.0, boca_aberta=False):
    f = [rrect(-7, -14, 14, 24, 5, f="#3b82f6", s=LIÑA, sw=1.3),
         ruta("M-7 -4 L7 -4 M-7 2 L7 2", s="#f5c443", sw=2.4),
         elipse(-3, -10, 2.0, 2.0, f=BRANCO, s=LIÑA, sw=.8), elipse(3, -10, 2.0, 2.0, f=BRANCO, s=LIÑA, sw=.8),
         elipse(-3, -10, .8, .8, f=NEGRO), elipse(3, -10, .8, .8, f=NEGRO)]
    if boca_aberta:
        f.append(elipse(0, -5, 4.2, 3.6, f="#7f1d1d"))
    return poner(f, e=t, dx=x, dy=y)


def ra_trapo(x, y, t=1.0):
    return poner([elipse(0, 0, 8.5, 6.0, f="#4ade80", s=LIÑA, sw=1.2),
                  elipse(-4, -5.5, 2.6, 2.6, f="#4ade80", s=LIÑA, sw=1.0),
                  elipse(4, -5.5, 2.6, 2.6, f="#4ade80", s=LIÑA, sw=1.0),
                  elipse(-4, -5.5, 1.0, 1.0, f=NEGRO), elipse(4, -5.5, 1.0, 1.0, f=NEGRO),
                  elipse(0, 1.5, 4.5, 2.2, f="#dc2626")], e=t, dx=x, dy=y)


# ============================================================ 141 · A coroa de lama
def conto_141_s1_1():
    f = escenario()
    f += cr4(UXIA141, 56, 94, 58, mira=(1, 0), boca="o") + coroa(56, 52, .9, "#92400e")
    f += cr4(BRAIS, 108, 94, 56, man_d=(92, 62), mira=(-1, 0), boca="sorriso") + culler_pau(90, 58, -10, 1.15)
    return f


def conto_141_s1_2():
    f = escenario()
    f += cr4(UXIA141, 80, 74, 48, boca="o", ollos="grandes") + coroa(80, 38, .75, "#92400e")
    # público: avoa, señor e bebé
    f += adulta(AVOA141, 34, 96, 56, cadeira=(34, 84), boca="sorriso")
    f += adulta(SEÑOR141, 80, 96, 56, cadeira=(80, 84), boca="o") + [rrect(76, 62, 8, 6, 1, f=BRANCO)]
    f += [elipse(124, 84, 7.5, 7.0, f="#f6c39a", s=LIÑA, sw=1.2), elipse(122, 83, 1, 1, f=NEGRO), elipse(126, 83, 1, 1, f=NEGRO)]
    return f


def conto_141_s1_3():
    f = escenario()
    f += [elipse(82, 88, 9, 4.2, f="#78350f")]
    f += cr4(UXIA141, 58, 94, 58, inclina=8, mira=(1, .4), boca="recta") + coroa(62, 52, .9, "#92400e")
    f += cr4(BRAIS, 118, 94, 56, man_e=(106, 66), mira=(-1, 0), boca="o") + culler_pau(104, 64, -10, 1.0)
    return f


def conto_141_s1_4():
    f = cuarto("#fef3c7", "#b9773f", "#7a4c21", y=68)
    f += cr4(UXIA141, 80, 62, 42, boca="o", ollos="grandes") + coroa(80, 32, .65, "#92400e")
    f += adulta(AVOA141, 38, 96, 62, cadeira=(38, 82), inclina=10, mira=(1, -.3), boca="o")
    f += adulta(SEÑOR141, 82, 96, 62, cadeira=(82, 82), inclina=10, mira=(0, -.3), boca="o")
    f += [elipse(124, 84, 8, 7.2, f="#f6c39a", s=LIÑA, sw=1.2), elipse(122, 83, 1, 1, f=NEGRO), elipse(126, 83, 1, 1, f=NEGRO)]
    return f


def conto_141_s1_5():
    f = escenario()
    f += cr4(UXIA141, 56, 94, 58, man_d=(68, 48), mira=(1, 0), boca="recta") + coroa(56, 52, .9, "#92400e")
    f += dedo((68, 48), (68, 38), UXIA141["pel"], 2.3)
    f += cr4(BRAIS, 112, 94, 56, man_e=(98, 56), mira=(-1, 0), boca="o", ollos="grandes") + culler_pau(98, 42, 24, 1.1)
    f += lua_pano(142, 94, 22, ollos="abertos", cabeza=-8)
    return f


def conto_141_s1_6():
    f = escenario()
    f += cr4(UXIA141, 66, 94, 56, inclina=14, man_d=(72, 58), mira=(0, .4), boca="sorriso") + coroa(70, 52, .9, "#92400e")
    f += cr4(BRAIS, 110, 94, 54, inclina=12, mira=(-1, .3), boca="sorriso")
    f += adulta(AVOA141, 24, 96, 70, ((14, 58), (12, 56)), ((34, 60), (20, 58)), boca="aberta", ollos="risa")
    f += palmas(16, 56, AVOA141["pel"], .18) + lua_pano(144, 94, 20, ollos="abertos", cabeza=-6)
    return f


def conto_141_s1_7():
    f = escenario()
    f += adulta(DIRECTORA, 86, 94, 82, ((72, 56), (68, 32)), ((100, 56), (104, 66)), mira=(0, -.2), boca="o")
    f += cr4(UXIA141, 34, 94, 54, man_e=(24, 66), man_d=(44, 66), boca="aberta", ollos="risa") + coroa(34, 54, .82, "#92400e")
    f += palmas(34, 60, UXIA141["pel"], .18) + cr4(BRAIS, 134, 94, 54, boca="aberta", ollos="risa")
    return f


# ============================================================ 142 · A fada e o cabaleiro
def conto_142_s2_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # ás de gasa rosa de Martiño
    f += [elipse(36, 68, 9, 13, f="#fbcfe8", s="#ec4899", sw=1.1), elipse(58, 68, 9, 13, f="#fbcfe8", s="#ec4899", sw=1.1)]
    f += cr4(MARTINO132, 47, 95, 58, man_d=(62, 66), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr4(LIA142, 94, 95, 56, boca="sorriso") + [rrect(84, 48, 20, 12, 3, f="#94a3b8", s=LIÑA, sw=1.2)]
    f += cr4(ESTEFANIA, 134, 95, 56, boca="aberta", ollos="risa")
    return f


def conto_142_s2_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cesta(50, 86, "estrela") + cesta(110, 86, "escudo")
    f += adulta(MESTRA_MAGA, 80, 95, 82, ((66, 56), (60, 68)), ((94, 56), (100, 68)), mira=(0, .2), boca="sorriso")
    f += [poli([(71, 20), (89, 20), (80, 2)], f="#1e3a8a", s=LIÑA, sw=1.3)]
    f += cr4(MARTINO132, 22, 95, 52, boca="o") + cr4(LIA142, 138, 95, 52, boca="o")
    return f


def conto_142_s2_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + cesta(42, 88, "estrela") + cesta(118, 88, "escudo")
    # capa vermella de estrelas tirada por Martiño e Estefanía
    f += [rrect(54, 62, 52, 16, 2, f="#e2574c", s=LIÑA, sw=1.3)] + estrela(70, 70, 4.2, "#f5c443") + estrela(90, 70, 4.2, "#f5c443")
    f += cr4(MARTINO132, 38, 95, 56, man_d=(56, 68), mira=(1, 0), boca="aberta")
    f += cr4(ESTEFANIA, 122, 95, 56, man_e=(104, 68), mira=(-1, 0), boca="aberta")
    f += cr4(LIA142, 80, 95, 50, boca="o")
    return f


def conto_142_s2_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + cesta(62, 88, "estrela") + cesta(98, 88, "escudo")
    f += [rrect(56, 72, 48, 12, 2, f="#e2574c", s=LIÑA, sw=1.3)] + estrela(72, 78, 3.8, "#f5c443") + estrela(88, 78, 3.8, "#f5c443")
    f += [elipse(20, 68, 8, 11, f="#fbcfe8", s="#ec4899", sw=1.0), elipse(40, 68, 8, 11, f="#fbcfe8", s="#ec4899", sw=1.0)]
    f += cr4(MARTINO132, 30, 95, 56, man_d=(58, 74), mira=(1, .1), boca="aberta", ollos="risa")
    f += cr4(ESTEFANIA, 130, 95, 56, mira=(-1, 0), boca="recta") + lua_pano(80, 88, 18, ollos="abertos")
    return f


def conto_142_s2_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + cesta(50, 88, "estrela") + cesta(110, 88, "escudo")
    f += cr4(MARTINO132, 62, 92, 56, pe_e=(48, 86), pe_d=(74, 86), boca="aberta", ollos="risa")
    f += cr4(LIA142, 98, 92, 56, pe_e=(86, 86), pe_d=(112, 86), boca="aberta", ollos="risa")
    f += cr4(ESTEFANIA, 140, 95, 54, mira=(-1, 0), boca="o")
    return f


def conto_142_s2_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + cesta(58, 88, "estrela") + cesta(102, 88, "escudo")
    f += cr4(ESTEFANIA, 80, 95, 58, boca="aberta", ollos="risa") + coroa(80, 52, .85)
    f += cr4(MARTINO132, 34, 95, 54, boca="sorriso")
    f += cr4(LIA142, 128, 95, 54, man_e=(118, 66), man_d=(138, 66), boca="aberta", ollos="risa") + palmas(128, 60, LIA142["pel"], .18)
    return f


def conto_142_s2_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + cesta(56, 88, "estrela") + cesta(104, 88, "escudo")
    # mestra cun pé en cada cesta e Lúa pasando por debaixo!
    f += adulta(MESTRA_MAGA, 80, 92, 82, ((64, 56), (60, 66)), ((96, 56), (100, 66)), pe_e=(56, 86), pe_d=(104, 86), mira=(0, .1), boca="aberta", ollos="risa")
    f += lua_pano(80, 94, 20, pose="de_pe", ollos="abertos")
    f += cr4(MARTINO132, 24, 95, 52, boca="aberta", ollos="risa") + cr4(LIA142, 136, 95, 52, boca="aberta", ollos="risa")
    return f


# ============================================================ 143 · A coroa de Nela
def conto_143_s3_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(46, 66, 68, 8, 1, f="#fef3c7", s=LIÑA, sw=1.1)] + coroa(108, 62, .7) + dado(62, 58, 2, 9)
    f += cr4(NELA123, 38, 95, 56, man_d=(56, 66), boca="aberta", ollos="risa")
    f += cr4(LOIS143, 126, 95, 56, man_e=(112, 66), boca="sorriso")
    return f


def conto_143_s3_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(46, 66, 68, 8, 1, f="#fef3c7", s=LIÑA, sw=1.1), elipse(88, 68, 4.2, 4.2, f="#e2574c", s=LIÑA, sw=1.0), elipse(68, 68, 4.2, 4.2, f="#3b82f6", s=LIÑA, sw=1.0)]
    f += cr4(NELA123, 42, 95, 56, man_d=(84, 66), mira=(-1, 0), boca="sorriso")
    f += cr4(LOIS143, 124, 95, 56, mira=(-1, .2), boca="recta")
    f += lua_pano(146, 95, 20, ollos="abertos", cabeza=-8)
    return f


def conto_143_s3_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(46, 66, 68, 8, 1, f="#fef3c7", s=LIÑA, sw=1.1)] + dado(80, 62, 2, 10) + coroa(108, 62, .65)
    f += cr4(LOIS143, 118, 95, 56, man_e=(94, 68), mira=(-1, .1), boca="recta")
    f += cr4(NELA123, 38, 95, 56, man_e=(32, 74), man_d=(44, 74), mira=(-1, 0), boca="triste")
    return f


def conto_143_s3_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(46, 66, 68, 8, 1, f="#fef3c7", s=LIÑA, sw=1.1), elipse(60, 68, 4.2, 4.2, f="#e2574c", s=LIÑA, sw=1.0)] + coroa(108, 62, .65)
    f += cr4(NELA123, 40, 95, 56, man_d=(60, 68), mira=(1, .1), boca="recta")
    f += cr4(LOIS143, 122, 95, 56, mira=(-1, .1), boca="o")
    return f


def conto_143_s3_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(46, 66, 68, 8, 1, f="#fef3c7", s=LIÑA, sw=1.1), elipse(96, 68, 4.0, 4.0, f="#e2574c"), elipse(102, 68, 4.0, 4.0, f="#3b82f6")]
    f += cr4_s(NELA123, 40, 95, 56, man_e=(34, 86), man_d=(46, 86), mira=(1, 0), boca="recta")
    f += cr4(LOIS143, 122, 95, 56, man_e=(102, 68), boca="sorriso")
    return f


def conto_143_s3_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    # fichas vermella e azul xuntas na derradeira casa + dado con 1 punto!
    f += [rrect(46, 66, 68, 8, 1, f="#fef3c7", s=LIÑA, sw=1.1), elipse(104, 68, 4.2, 4.2, f="#e2574c"), elipse(110, 68, 4.2, 4.2, f="#3b82f6")]
    f += dado(66, 60, 1, 11) + coroa(107, 56, .7)
    f += cr4(NELA123, 36, 95, 56, boca="aberta", ollos="risa")
    f += cr4(LOIS143, 128, 95, 56, man_e=(114, 48), man_d=(142, 48), boca="aberta", ollos="risa", brazos="arriba")
    return f


def conto_143_s3_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # Nela e Lois compartindo unha soa coroa nas dúas cabezas!
    f += cr4(NELA123, 66, 95, 58, boca="aberta", ollos="risa")
    f += cr4(LOIS143, 94, 95, 58, boca="aberta", ollos="risa")
    f += coroa(80, 50, 1.55)
    f += lua_pano(140, 95, 22, ollos="abertos", cabeza=-8)
    return f


# ============================================================ 144 · Calcetín o monicreque
def conto_144_s4_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += [rrect(44, 24, 72, 48, 2, f="#b9773f", s=LIÑA, sw=1.5), rrect(50, 30, 60, 28, 1, f="#3f9a5e")]
    f += cr4(BRUNO124, 80, 95, 58, man_d=(96, 56), mira=(0, 0), boca="o")
    f += calcetin_t(98, 52, .95)
    return f


def conto_144_s4_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr4(XURXO, 108, 95, 58, man_e=(86, 62), mira=(-1, 0), boca="sorriso") + ra_trapo(82, 58, 1.1)
    f += cr4(BRUNO124, 46, 95, 58, man_d=(60, 68), mira=(1, 0), boca="o", ollos="grandes") + calcetin_t(62, 62, .85)
    return f


def conto_144_s4_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr4(XURXO, 112, 95, 58, man_e=(88, 60), mira=(-1, 0), boca="recta") + ra_trapo(84, 56, 1.15)
    f += cr4(BRUNO124, 48, 95, 58, man_d=(64, 56), mira=(1, -.1), boca="aberta", ollos="grandes")
    return f


def conto_144_s4_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += [rrect(26, 44, 58, 50, 2, f="#b9773f", s=LIÑA, sw=1.5), rrect(32, 48, 46, 22, 1, f="#3f9a5e")]
    f += calcetin_t(56, 38, 1.05)
    f += adulta(MAMA144, 122, 95, 80, ((106, 56), (96, 46)), ((134, 58), (138, 68)), cadeira=(122, 80), mira=(-1, -.2), boca="aberta", ollos="risa")
    return f


def conto_144_s4_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += [rrect(26, 44, 58, 50, 2, f="#b9773f", s=LIÑA, sw=1.5)]
    f += calcetin_t(56, 34, 1.25, boca_aberta=True) + golpes(56, 22, 9, "#e2574c", 4, -150, -30)
    f += adulta(MAMA144, 120, 95, 80, ((106, 56), (114, 44)), ((134, 58), (138, 68)), cadeira=(120, 80), mira=(-1, -.2), boca="aberta", ollos="risa")
    return f


def conto_144_s4_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += [rrect(44, 40, 72, 46, 2, f="#b9773f", s=LIÑA, sw=1.5)] + calcetin_t(80, 30, 1.2, boca_aberta=True)
    f += adulta(MAMA144, 34, 95, 76, ((22, 58), (20, 56)), ((44, 60), (28, 58)), cadeira=(34, 80), boca="aberta", ollos="risa")
    f += palmas(24, 56, MAMA144["pel"], .18) + lua_pano(136, 95, 22, ollos="abertos", cabeza=-8)
    return f


def conto_144_s4_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # Bruno asomando a fronte e orellas detrás do teatrillo
    f += [elipse(56, 48, 9, 8, f=BRUNO124["pel"], s=LIÑA, sw=1.3), elipse(46, 49, 2.8, 3.0, f=BRUNO124["pel"], s=LIÑA, sw=1.0), elipse(66, 49, 2.8, 3.0, f=BRUNO124["pel"], s=LIÑA, sw=1.0)]
    f += [rrect(26, 48, 58, 46, 2, f="#b9773f", s=LIÑA, sw=1.5)] + calcetin_t(56, 42, 1.0)
    f += adulta(MAMA144, 122, 95, 82, ((110, 58), (114, 68)), ((134, 58), (130, 68)), mira=(-1, -.1), boca="recta")
    return f


# ============================================================ 145 · O sabor secreto
def conto_145_s1_1():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22)
    # 3 cunquiñas tapadas con panos
    for cx in (58, 80, 102):
        f += [rrect(cx - 8, 66, 16, 8, 2, f="#f5c443", s=LIÑA, sw=1.1), ruta(f"M{cx-9} 66 Q{cx} 61 {cx+9} 66", s="#e2574c", sw=2.4)]
    f += cr4(LOIS143, 30, 95, 58, man_d=(30, 72), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr4(CARLA124, 130, 95, 56, man_e=(124, 76), man_d=(136, 76), mira=(-1, 0), boca="recta")
    return f


def conto_145_s1_2():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 68, 22)
    f += cr4_s(LOIS143, 52, 95, 56, mira=(0, 0), boca="recta", ollos="pechados")
    f += adulta(AVO145, 118, 95, 82, ((102, 58), (74, 60)), ((130, 58), (132, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(118, 95, 82)
    f += bigote(cx, cy, e, BRANCO)
    f += [ruta("M72 60 L60 58", s="#94a3b8", sw=2.0)]
    return f


def conto_145_s1_3():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 68, 22)
    f += molinillo(62, 46, .75, xiro=20, rapido=True)
    f += [rrect(94, 58, 14, 14, 2, f="#f59e0b", s=LIÑA, sw=1.2)]
    f += cr4_s(LOIS143, 46, 95, 56, mira=(1, 0), boca="aberta", ollos="pechados")
    f += cr4_s(CARLA124, 120, 95, 56, boca="sorriso")
    return f


def conto_145_s1_4():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 68, 22)
    f += [elipse(94, 68, 8, 6, f="#fde047", s=LIÑA, sw=1.1)]
    f += cr4_s(LOIS143, 52, 95, 58, man_d=(68, 62), mira=(0, 0), boca="triste", ollos="pechados")
    f += lua_pano(136, 95, 22, ollos="pechados", cabeza=-8)
    return f


def conto_145_s1_5():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 68, 22)
    f += [rrect(70, 66, 18, 8, 2, f="#fef3c7", s=LIÑA, sw=1.1)]
    f += cr4_s(CARLA124, 108, 95, 56, man_e=(98, 56), mira=(-1, 0), boca="o", ollos="pechados")
    f += cr4_s(LOIS143, 46, 95, 56, man_d=(84, 58), mira=(1, 0), boca="aberta", ollos="risa")
    return f


def conto_145_s1_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # cortina verde con dous zapatos marróns grandes asomando abaixo!
    f += [rrect(108, 12, 34, 78, 1, f="#3f9a5e", s=LIÑA, sw=1.5),
          elipse(118, 92, 6.2, 3.0, f="#7a4c21", s=LIÑA, sw=1.0), elipse(132, 92, 6.2, 3.0, f="#7a4c21", s=LIÑA, sw=1.0)]
    f += cr4_s(LOIS143, 58, 95, 56, mira=(1, -.1), boca="sorriso", ollos="pechados")
    f += cr4_s(CARLA124, 28, 95, 54, man_d=(34, 62), mira=(1, 0), boca="aberta", ollos="risa")
    return f


def conto_145_s1_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + molinillo(62, 48, .85, xiro=35, rapido=True)
    f += adulta(PAPA145, 114, 95, 82, ((98, 58), (88, 60)), ((126, 58), (128, 68)), mira=(-1, 0), boca="o")
    cx, cy, e = cabeza_de(114, 95, 82)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += [rrect(80, 56, 11, 10, 1.5, f=BRANCO, s=LIÑA, sw=1.1)]
    f += cr4_s(LOIS143, 30, 95, 54, boca="aberta", ollos="risa")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "141_s1": ("Uxía coa coroa de lama e Brais coa culler.", "Público diante do escenario: avoa, señor e bebé.",
               "Uxía camiña amodo mirando a pisada de lama.", "O público inclinado cara adiante atento.",
               "Uxía xira co dedo en alto e a frase volve.", "Uxía fai unha reverencia e aplauden.",
               "A directora camiña amodo cun dedo en alto."),
    "142_s2": ("Martiño con ás rosas e Lía con casco.", "A mestra maga pon dúas cestas no chan.",
               "Tiran da capa vermella de estrelas.", "A capa cobre as dúas cestas á vez.",
               "Martiño e Lía cun pé en cada cesta.", "Estefanía pon a coroa dourada.",
               "A mestra cun pé en cada cesta e Lúa por debaixo."),
    "143_s3": ("Nela pon a coroa ao final do taboleiro.", "Nela adianta a ficha vermella sen mirar.",
               "Lois conta as casas co dedo.", "Nela devolve a ficha atrás.",
               "Nela senta enriba das mans agardando.", "Empate: as dúas fichas xuntas na última casa.",
               "Comparten a coroa coma un rei de dúas cabezas."),
    "144_s4": ("Bruno con Calcetín diante do teatrillo.", "Xurxo ensaia coa ra de trapo verde.",
               "Bruno mira só á ra que canta.", "Bruno agochado levanta só a man co calcetín.",
               "Calcetín coa boca aberta no teatrillo.", "O público aplaude a Calcetín.",
               "Só asoman a fronte e as orellas de Bruno."),
    "145_s1": ("Tres cunquiñas tapadas na mesa.", "Lois cos ollos apertados proba a primeira.",
               "O muíño de papel leva o cheiro a mel.", "Cara engurrada polo sabor ácido do limón.",
               "Carla cheira a culler de pera.", "Zapatos grandes de papá baixo a cortina.",
               "Papá sopra a cunca e xira o muíño."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
