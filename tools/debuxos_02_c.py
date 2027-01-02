#!/usr/bin/env python3
"""Láminas dos contos 014 a 016 e 018 a 021 (de 0 a 2 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import nb, sen_brazos, cabeza_adulta, liñas, nota_m, CARME, BOINA, boina_formas
from debuxos_02_b import sentada_chan, cabeza_de, tubiño, palmas, cesta9


# ------------------------------------------------------------ axudas comúns
def adulta(asp, x, chan_y, alto, ba=None, bd=None, **kw):
    """Persoa adulta cos brazos á medida: ba e bd son (cóbado, man) na escena."""
    e = alto / 130
    hx, hy = kw["cadeira"] if kw.get("cadeira") else (x, chan_y - 52 * e)
    sx, sy = hx + kw.get("inclina", 0), hy - 46 * e
    f = sen_brazos(asp, x, chan_y, alto, **kw)
    for l, br in ((-1, ba), (1, bd)):
        if br:
            f += brazo((sx + l * 10 * e, sy + 5 * e), br[0], br[1], asp["roupa"], e * 1.1, asp["pel"])
    return f


def franxa(cx, cy, e, cor):
    """Barba: unha franxa curta no queixo, lonxe das orellas."""
    R = 17 * e
    return [ruta(f"M{cx-R*.62} {cy+R*.62} C{cx-R*.34} {cy+R*.86} {cx+R*.34} {cy+R*.86} {cx+R*.62} {cy+R*.62} "
                 f"C{cx+R*.52} {cy+R*1.18} {cx-R*.52} {cy+R*1.18} {cx-R*.62} {cy+R*.62} Z", f=cor, s=LIÑA, sw=1)]


def deitada(asp, hx, y, e=.8, boca="aberta", ollos="risa", perna=None):
    """Persoa adulta deitada boca arriba ou de lado, coa cabeza á esquerda."""
    f = tubiño(f"M{hx+48*e} {y+6} Q{hx+74*e} {y+2} {hx+96*e} {y+9}", perna or asp["pantalon"], 12 * e)
    f += [ruta(f"M{hx+12*e} {y-4} C{hx+22*e} {y-14} {hx+44*e} {y-12} {hx+56*e} {y-4} C{hx+62*e} {y+8} {hx+54*e} {y+16} {hx+44*e} {y+15} "
               f"C{hx+28*e} {y+17} {hx+14*e} {y+16} {hx+10*e} {y+10} Z", f=asp["roupa"], s=LIÑA, sw=2)]
    f += cabeza_adulta(asp, hx, y - 4, e, boca=boca, ollos=ollos)
    return f


def colo(asp, x, cadeira_cor="#b9773f", falda=None, **kw):
    """A persoa adulta sentada de fronte, grande, coas pernas por diante; a criatura vai no colo."""
    f = [rrect(x - 27, 38, 54, 34, 5, f=cadeira_cor, s=LIÑA, sw=1.8), rrect(x - 31, 68, 62, 9, 3, f=cadeira_cor, s=LIÑA, sw=1.6),
         rrect(x - 28, 77, 5, 19, 1, f="#96602f", s=LIÑA, sw=1.4), rrect(x + 23, 77, 5, 19, 1, f="#96602f", s=LIÑA, sw=1.4)]
    f += adulta(asp, x, 98, 100, cadeira=(x, 68), sin_pernas=True, **kw)
    for l in (-1, 1):
        f += tubiño(f"M{x+l*8} 71 L{x+l*23} 79", falda or asp.get("falda") or asp["pantalon"], 12)
        f += tubiño(f"M{x+l*23} 80 L{x+l*24} 94", asp["pel"] if asp.get("falda") else asp["pantalon"], 7.4)
        f += [elipse(x + l * 25, 95.5, 7, 4, f=asp["zapatos"], s=LIÑA, sw=1.6)]
    return f


def cuarto(cor, chan="#c99a68", liña="#8a5a34", y=76):
    return fondo(cor) + chao(y, chan, liña)


def colchon(x, y, w, cor="#8fa8e0"):
    return [rrect(x, y - 2, 8, 100 - y, 2, f="#9a6a42", s=LIÑA, sw=1.4), rrect(x + w - 8, y + 4, 8, 94 - y, 2, f="#9a6a42", s=LIÑA, sw=1.4),
            rrect(x + 4, y, w - 8, 13, 5, f=cor, s=LIÑA, sw=1.6), rrect(x + 4, y + 10, w - 8, 7, 2, f="#f7f3e3", s=LIÑA, sw=1.3)]


def lampada(x, y):
    return [rrect(x - 11, y, 22, 28, 1, f="#b9773f", s=LIÑA, sw=1.5), ruta(f"M{x} {y} L{x} {y-12}", s=LIÑA, sw=2.4),
            elipse(x, y - 20, 17, 14, f="#fff0a855"), ruta(f"M{x-11} {y-11} L{x-7} {y-24} L{x+7} {y-24} L{x+11} {y-11} Z", f="#ffd23f", s=LIÑA, sw=1.6)]


# ============================================================ 014 · Icía
ICIA = dict(pel="#f6c39a", pelo="pelusa", cor_pelo="#3a2418", roupa="#f48fb1", perna="#f48fb1", pe="#f6c39a")
PAI_ICIA = dict(tipo="adulta", pel="#e9ad84", pelo="curto", cor_pelo="#3a2418", roupa="#27407a", pantalon="#6b7280", zapatos="#e9ad84")


def pai_icia(x, chan_y, alto, ba=None, bd=None, **kw):
    kw["mira"] = (0, kw.get("mira", (0, 0))[1])
    return adulta(PAI_ICIA, x, chan_y, alto, ba, bd, **kw) + franxa(*cabeza_de(x, chan_y, alto, **kw), "#6e4630")


def icia(x, chan_y, alto=46, **kw):
    return nb(ICIA, x, chan_y, alto, **kw)


def manta(d):
    return [ruta(d, f="#ffd23f", s=LIÑA, sw=1.8)]


def dormitorio(cor="#cfc8ee"):
    return cuarto(cor) + lampada(16, 66) + fiestra(118, 6, 30, 26, ceo="#3a4a7a", noite=True) + [elipse(137, 13, 4, 4, f="#fff0a8")]


def conto_014_s2_1():
    f = dormitorio() + colchon(36, 70, 118)
    f += manta("M124 70 L150 70 L150 62 Q136 58 122 63 Z") + liñas("M124 66 L148 65", "#d9a420", 1.4)
    f += pai_icia(80, 98, 102, cadeira=(80, 68), sin_pernas=True, ollos="risa", boca="aberta", mira=(0, .5))
    for l in (-1, 1):
        f += tubiño(f"M{80+l*9} 70 L{80+l*30} 76", PAI_ICIA["pantalon"], 12) + tubiño(f"M{80+l*30} 76 L{80+l*32} 94", PAI_ICIA["pantalon"], 8)
        f += [elipse(80 + l * 33, 95.5, 7, 4, f=PAI_ICIA["zapatos"], s=LIÑA, sw=1.6)]
    f += icia(80, 92, 44, ollos="risa", boca="aberta", man_e=(70, 78), man_d=(90, 78))
    f += tubiño("M68 36 Q40 72 72 76", PAI_ICIA["roupa"], 8) + tubiño("M92 36 Q120 72 88 76", PAI_ICIA["roupa"], 8)
    f += [elipse(73, 76, 4.8, 4.8, f=PAI_ICIA["pel"], s=LIÑA, sw=1.5), elipse(87, 76, 4.8, 4.8, f=PAI_ICIA["pel"], s=LIÑA, sw=1.5)]
    return f


def conto_014_s2_2():
    f = dormitorio() + colchon(8, 74, 118)
    f += pai_icia(108, 98, 98, ba=((84, 66), (70, 74)), bd=((136, 60), (137, 46)), cadeira=(108, 72), pe_e=(94, 95), pe_d=(124, 95), boca="o", ollos="grandes", mira=(0, .4))
    f += manta("M130 44 Q146 40 152 48 L150 74 Q140 70 130 74 Z") + man((137, 46), PAI_ICIA["pel"], 4.6)
    f += icia(56, 78, 48, pe_e=(32, 48), pe_d=(80, 48), ollos="risa", boca="aberta", man_e=(40, 72), man_d=(72, 72), pernas_diante=True)
    f += pe_espido(32, 47, .68, ICIA["pel"], -14) + pe_espido(80, 47, .68, ICIA["pel"], 14)
    f += liñas("M18 62 l0 -10 M94 62 l0 -10", "#6b4bb0", 2) + frecha("M18 48 L18 44", [(18, 39), (14, 47), (22, 47)], "#6b4bb0", 2) + frecha("M94 48 L94 44", [(94, 39), (90, 47), (98, 47)], "#6b4bb0", 2)
    return f


def conto_014_s2_3():
    f = cuarto("#cfc8ee") + lampada(16, 66) + alfombra(78, 91, 54, 8, "#e9a3b8", "#b56b83")
    f += pai_icia(84, 96, 90, ollos="risa", boca="o", mira=(0, .3), pe_e=(72, 94), pe_d=(98, 94))
    f += xiro_formas(icia(68, 68, 40, sin_pernas=True, ollos="pechados", boca="sorriso", man_e=(60, 56), man_d=(80, 52)), 22, 68, 60)
    f += manta("M52 60 C62 54 78 62 80 70 C76 82 60 82 52 76 C46 70 47 64 52 60 Z") + liñas("M54 66 Q64 70 76 70", "#d9a420", 1.5)
    f += tubiño("M92 45 Q96 82 66 74", PAI_ICIA["roupa"], 8) + [elipse(65, 74, 4.8, 4.8, f=PAI_ICIA["pel"], s=LIÑA, sw=1.5)]
    f += lua_icona(134, 96, 40, ollos="contentos", cabeza=-4)
    f += liñas("M40 40 q-7 12 0 24 M122 38 q7 12 0 24", "#6b4bb0", 2) + nota_m(46, 18) + nota_m(112, 14, "#e2574c")
    return f


def pe_espido(x, y, t, pel, xiro=0):
    f = [elipse(0, 0, 9, 12, f=pel, s=LIÑA, sw=1.8), elipse(0, 2.5, 4.4, 5, f="#e9a178")]
    f += [elipse(dx, dy, r, r, f=pel, s=LIÑA, sw=1.4) for dx, dy, r in ((-7, -11.5, 3.6), (-1.4, -14, 2.8), (3.6, -13, 2.5), (7.6, -10, 2.2))]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def conto_014_s2_4():
    f = cuarto("#cfc8ee") + colchon(4, 68, 152)
    f += pai_icia(52, 96, 96, ba=((28, 58), (30, 70)), bd=((74, 56), (76, 66)), cadeira=(54, 68), pe_e=(100, 72), pe_d=(102, 87), boca="o", ollos="grandes", mira=(0, .9))
    f += pe_espido(101, 70, 1.05, PAI_ICIA["pel"], 12) + pe_espido(104, 86, 1.05, PAI_ICIA["pel"], 30)
    f += liñas("M92 52 q4 -5 8 0 M114 66 q4 -5 8 0", "#6b4bb0", 1.8)
    f += icia(143, 72, 46, mira=(-1, .6), boca="aberta", ollos="grandes", man_e=(126, 64), man_d=(152, 66), braco=1.2)
    f += dedo((126, 64), (119, 69), ICIA["pel"], 3.8)
    return f


def conto_014_s2_5():
    f = cuarto("#cfc8ee") + fiestra(66, 6, 30, 24, ceo="#3a4a7a", noite=True) + colchon(4, 70, 152)
    f += deitada(PAI_ICIA, 30, 62, .9, boca="aberta", ollos="risa") + franxa(30, 58, .9, "#6e4630")
    f += tubiño("M62 62 Q70 74 82 70", PAI_ICIA["roupa"], 7) + [elipse(83, 70, 4.4, 4.4, f=PAI_ICIA["pel"], s=LIÑA, sw=1.5)]
    f += manta("M106 72 C108 56 128 52 142 60 L146 74 Q126 80 106 72 Z")
    f += [elipse(123, 53, 5.4, 9, f=PAI_ICIA["pel"], s=LIÑA, sw=1.8), elipse(123, 48.6, 2.8, 2.6, f="#f7d0bc", s=LIÑA, sw=.7)]
    f += manta("M108 66 C112 57 134 56 142 62 L146 74 Q126 80 106 72 Z")
    f += golpes(123, 46, 8, "#e2574c", 4, -170, -10)
    f += icia(144, 69, 40, mira=(-1, .4), ollos="abertos", boca="recta", man_e=(130, 62), man_d=(134, 70), braco=1.2)
    f += man((130, 62), ICIA["pel"], 3.8) + man((134, 70), ICIA["pel"], 3.8)
    return f


# ============================================================ 015 · Lía
LIA = dict(pel="#f7c9a4", pelo="monos", cor_pelo="#5b3418", roupa="#2f6fc4", estrelas="#ffffff", perna="#4b5563", pe="#d8342c")


def aula(cor="#e6ecd0"):
    f = cuarto(cor, "#d2a06a", "#9a6c3c")
    for x, c in zip(range(8, 160, 24), ["#e2574c", "#ffd23f", "#5aa5c0", "#3f9a5e", "#8e5bc0", "#e2574c", "#ffd23f"]):
        f.append(poli([(x - 5, 0), (x + 5, 0), (x, 8)], f=c, s=LIÑA, sw=1))
    return f


def pino(x, chan_y=94, t=1.0):
    f = [rrect(-4, -12, 8, 12, 1, f="#8a5a2b", s=LIÑA, sw=1.5)]
    for d in ("M-26 -10 L0 -38 L26 -10 Z", "M-21 -28 L0 -54 L21 -28 Z", "M-15 -45 L0 -68 L15 -45 Z"):
        f.append(ruta(d, f="#3f8a4a", s=LIÑA, sw=1.8))
    f += [elipse(a, b, 2.8, 2.8, f="#b9b6b0", s=LIÑA, sw=1) for a, b in ((-14, -16), (8, -18), (17, -13), (-7, -33), (10, -34), (-5, -49), (4, -57))]
    return poner(f, e=t, dx=x, dy=chan_y)


def lanterna(x, y, xiro=0):
    """Lanterna amarela grande; (x, y) é o centro; a boca mira á esquerda."""
    f = [rrect(x - 10, y - 5, 28, 10, 3, f="#ffd23f", s=LIÑA, sw=1.8), poli([(x - 10, y - 5), (x - 18, y - 9), (x - 18, y + 9), (x - 10, y + 5)], f="#f2b92c", s=LIÑA, sw=1.8),
         elipse(x - 18, y, 2.6, 9, f="#fff7cc", s=LIÑA, sw=1.4), rrect(x + 1, y - 8.6, 9, 4.6, 2, f="#e2574c", s=LIÑA, sw=1.4)]
    return xiro_formas(f, xiro, x, y)


def feixe(a, b1, b2):
    return [poli([a, b1, b2], f="#fff3a066")]


def carme(x, **kw):
    return colo(CARME, x, "#b9773f", **kw)


def lia(x, chan_y=84, alto=42, **kw):
    return nb(LIA, x, chan_y, alto, **kw)


def lia_lanterna(x, acesa, boca, ollos, mira, lx=None, xiro=0, ly=74):
    f = lia(x, boca=boca, ollos=ollos, mira=mira, man_e=(x - 8, ly), man_d=(x + 8, ly))
    f += lanterna(x - 3, ly, xiro) + man((x - 7, ly + 2), LIA["pel"], 4) + man((x + 8, ly + 1), LIA["pel"], 4)
    return f


def conto_015_s3_1():
    f = aula() + pino(30)
    f += feixe((89, 74), (30, 36), (30, 66)) + [elipse(30, 50, 13, 13, f="#fff3a0aa")]
    f += carme(110, ba=((84, 58), (96, 74)), bd=((136, 58), (126, 72)), mira=(-1, .5), boca="aberta")
    f += lia_lanterna(110, True, "aberta", "risa", (-1, .3))
    f += dedo((110, 70), (111, 67), LIA["pel"], 3.6)
    return f


def conto_015_s3_2():
    f = aula("#cfd2c4") + pino(30)
    f += carme(110, ba=((80, 60), (78, 40)), bd=((140, 60), (142, 40)), mira=(-1, .3), boca="o", ollos="grandes")
    f += man_aberta(78, 38, .24, CARME["pel"]) + man_aberta(142, 38, .24, CARME["pel"])
    f += lia_lanterna(110, False, "o", "grandes", (-1, -.2))
    return f


def conto_015_s3_3():
    f = aula() + pino(30)
    f += feixe((89, 74), (30, 36), (30, 66)) + [elipse(30, 50, 14, 14, f="#fff3a0cc", s="#e2a03c", sw=1.4)]
    f += lua_icona(57, 95, 36, ollos="abertos", cabeza=-7)
    f += carme(112, ba=((86, 56), (100, 74)), bd=((140, 54), (143, 38)), mira=(-1, .3), boca="aberta", ollos="risa")
    f += man_aberta(143, 35, .28, CARME["pel"]) + liñas("M132 22 q-5 4 -5 10 M154 22 q5 4 5 10", "#e2a03c", 2)
    f += lia_lanterna(112, True, "aberta", "risa", (-1, .3))
    return f


def conto_015_s3_4():
    f = aula("#c9d0b8") + pino(24, 94, .8)
    f += feixe((80, 55), (50, 30), (78, 12)) + [elipse(62, 22, 17, 17, f="#fff3a0", s="#e2a03c", sw=1.8),
                                                elipse(56, 17, 3, 3, f="#f0d878"), elipse(68, 27, 4, 4, f="#f0d878")]
    f += carme(112, ba=((84, 44), (100, 58)), bd=((142, 58), (130, 72)), mira=(-1, -.8), boca="aberta")
    f += lia(112, boca="o", ollos="grandes", mira=(-1, -1), man_e=(92, 68), man_d=(104, 76), braco=1.35)
    f += lanterna(94, 66, 34) + man((92, 69), LIA["pel"], 4) + man((104, 73), LIA["pel"], 4)
    return f


def sombra(formas, cor="#4a4560cc"):
    return [{**s, **({"f": cor[:7]} if s.get("f") else {}), **({"s": cor[:7]} if s.get("s") else {})} for s in formas]


def conto_015_s3_5():
    f = aula("#f1e3b0")
    f += [elipse(124, 48, 38, 48, f="#fff7cc")] + sombra(lua_icona(126, 86, 78, pose="sentada", cola="alta", boca="aberta"))
    f += feixe((46, 74), (100, 30), (104, 96))
    f += adulta(CARME, 20, 97, 92, ba=((2, 62), (10, 72)), bd=((36, 70), (36, 72)), mira=(1, .3), boca="o", ollos="grandes")
    f += lanterna(32, 73, 180) + man((32, 73), CARME["pel"], 4.4)
    f += lua_icona(92, 95, 34, ollos="abertos", boca="aberta", cola="alta", cabeza=5)
    f += golpes(92, 66, 12, LUA_CORPO, 5, -180, 0)
    f += lia(55, 97, 42, mira=(1, -.5), boca="aberta", ollos="risa", man_d=(76, 58), man_e=(42, 88), braco=1.3)
    f += dedo((76, 58), (82, 54), LIA["pel"], 3.8)
    return f


# ============================================================ 016 · Mateo
MATEO = dict(pel="#f6c39a", pelo="curto", cor_pelo="#2b1c12", roupa="#d8342c", perna="#3c5a80", pe="#7a4a24")
AVOA_M = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#c9c6c0", roupa="#3f8a55", falda="#2f7044", zapatos="#5a3a2a")
TIO_M = dict(tipo="adulta", pel="#e9ad84", pelo="curto", cor_pelo="#2b1c12", roupa="#fbfaf7", pantalon="#4b5563", zapatos="#3b2a20")


def reno(x, y, t=1.0):
    f = liñas("M-3 -4 L-6 -10 M-5 -8 L-9 -8 M3 -4 L6 -10 M5 -8 L9 -8", "#f2d39a", 1.6)
    f += [elipse(0, 0, 5.4, 5, f="#b07a45", s=LIÑA, sw=1), elipse(-2, -1, .9, 1, f="#2b1c12"), elipse(2, -1, .9, 1, f="#2b1c12"), elipse(0, 2.4, 1.8, 1.6, f="#ff4b3a")]
    return poner(f, e=t, dx=x, dy=y)


def mateo(x, chan_y=84, alto=42, **kw):
    f = nb(MATEO, x, chan_y, alto, **kw)
    return f + reno(x, chan_y - alto * .27, alto / 46)


def festa(cor="#fbe3c4"):
    f = cuarto(cor) + liñas("M0 6 Q40 20 80 6 Q120 20 160 6", "#3f8a55", 2)
    for x, y, c in ((16, 11, "#e2574c"), (40, 13, "#ffd23f"), (64, 11, "#5aa5c0"), (96, 11, "#8e5bc0"), (120, 13, "#e2574c"), (144, 11, "#ffd23f")):
        f.append(poli([(x - 4, y), (x + 4, y), (x, y + 8)], f=c, s=LIÑA, sw=1))
    return f


def mesa_festa(x, y, t=1.0):
    f = [rrect(-20, -4, 40, 16, 1, f="#e2574c", s=LIÑA, sw=1.4), rrect(-18, 12, 4, 8, 1, f="#96602f", s=LIÑA, sw=1), rrect(14, 12, 4, 8, 1, f="#96602f", s=LIÑA, sw=1),
         elipse(-9, -7, 7, 3, f="#ffffff", s=LIÑA, sw=1), rrect(2, -12, 6, 9, 1, f="#5aa5c0", s=LIÑA, sw=1), elipse(13, -7, 4, 4, f="#ffd23f", s=LIÑA, sw=1)]
    return poner(f, e=t, dx=x, dy=y)


def cascabel(x, y, r=10):
    return [rrect(x - 3, y - r - 7, 6, 8, 2, f="#e2574c", s=LIÑA, sw=1.4), elipse(x, y, r, r, f="#f2c230", s=LIÑA, sw=1.8),
            ruta(f"M{x-r*.7} {y+r*.3} L{x+r*.7} {y+r*.3}", s=LIÑA, sw=2), elipse(x - r * .35, y - r * .35, r * .2, r * .2, f="#fff3a0"),
            elipse(x, y + r * .3, r * .22, r * .22, f=LIÑA)]


def tio_m(x, chan_y, alto, ba=None, bd=None, **kw):
    kw["mira"] = (0, kw.get("mira", (0, 0))[1])
    f = adulta(TIO_M, x, chan_y, alto, ba, bd, **kw)
    cx, cy, e = cabeza_de(x, chan_y, alto, **kw)
    R = 17 * e
    return f + [ruta(f"M{cx} {cy+R*.38} C{cx-R*.3} {cy+R*.24} {cx-R*.52} {cy+R*.5} {cx-R*.64} {cy+R*.46} C{cx-R*.46} {cy+R*.72} {cx-R*.16} {cy+R*.66} {cx} {cy+R*.52} "
                     f"C{cx+R*.16} {cy+R*.66} {cx+R*.46} {cy+R*.72} {cx+R*.64} {cy+R*.46} C{cx+R*.52} {cy+R*.5} {cx+R*.3} {cy+R*.24} {cx} {cy+R*.38} Z", f=TIO_M["cor_pelo"], s=LIÑA, sw=.8)]


def avoa_colo(x, **kw):
    return colo(AVOA_M, x, "#5a8fc0", **kw)


def abrazo_m(x, lados=(-1, 1)):
    f = []
    for l in lados:
        f += tubiño(f"M{x+l*15} 42 Q{x+l*34} 70 {x+l*11} 75", AVOA_M["roupa"], 7.4) + [elipse(x + l * 11, 75, 4.6, 4.6, f=AVOA_M["pel"], s=LIÑA, sw=1.5)]
    return f


def conto_016_s4_1():
    f = festa() + avoa_colo(52, mira=(1, .5), boca="aberta")
    f += mateo(52, ollos="sorpresa", boca="o", man_e=(36, 62), man_d=(68, 62), mira=(1, 0)) + abrazo_m(52)
    f += tio_m(126, 97, 92, ba=((104, 60), (102, 44)), bd=((146, 64), (142, 74)), boca="aberta", ollos="risa", pe_e=(116, 95), pe_d=(138, 95))
    f += cascabel(100, 42, 11) + man((102, 55), TIO_M["pel"], 4.4)
    f += golpes(100, 42, 16, "#e2a03c", 6, -200, 20) + nota_m(140, 22, "#e2574c")
    return f


def recanto():
    f = cuarto("#d9cdea", "#b98a66", "#7a4a34")
    f += [rrect(12, 60, 22, 30, 1, f="#b9773f", s=LIÑA, sw=1.5), elipse(23, 48, 16, 14, f="#fff0a855"), rrect(18, 56, 10, 4, 1, f="#5aa5c0", s=LIÑA, sw=1.3),
          ruta("M13 56 C13 40 33 40 33 56 Z", f="#ffe27a", s=LIÑA, sw=1.6)]
    return f


def conto_016_s4_2():
    f = recanto() + mesa_festa(146, 66, .55)
    f += avoa_colo(82, mira=(0, .6), boca="o", ollos="pechados")
    f += mateo(82, ollos="abertos", boca="recta", man_e=(74, 74), man_d=(90, 74), mira=(0, -.6)) + abrazo_m(82, (-1,))
    f += tubiño("M97 42 Q116 54 88 40", AVOA_M["roupa"], 7) + [elipse(83, 37.5, 5, 4.6, f=AVOA_M["pel"], s=LIÑA, sw=1.4)]
    f += dedo((82.4, 36.5), (82.3, 28.6), AVOA_M["pel"], 3.4) + nota_m(50, 26) + nota_m(120, 20, "#3f8a55")
    return f


def conto_016_s4_3():
    f = recanto() + avoa_colo(88, mira=(-.5, .5), boca="aberta", ollos="pechados")
    f += mateo(88, ollos="abertos", boca="aberta", man_e=(77, 74), man_d=(99, 74), mira=(.2, -1)) + abrazo_m(88)
    f += lua_icona(136, 96, 38, pose="durmida") + nota_m(52, 26) + nota_m(132, 22, "#3f8a55")
    return f


def conto_016_s4_4():
    f = festa() + mesa_festa(22, 62, .9)
    f += avoa_colo(82, mira=(-1, .3), boca="aberta")
    f += mateo(82, ollos="grandes", boca="aberta", man_e=(56, 55), man_d=(104, 54), mira=(-1, 0), braco=1.3) + abrazo_m(82)
    f += tubiño("M74 66 Q64 66 57 57", MATEO["roupa"], 6) + man((56, 56), MATEO["pel"], 4.4) + dedo((55, 56), (46, 55), MATEO["pel"], 3.8) + liñas("M108 46 q6 3 6 9 M100 44 q4 0 7 3", "#e2a03c", 1.8)
    f += tio_m(138, 97, 88, ba=((116, 66), (118, 52)), bd=((156, 64), (150, 74)), boca="aberta", ollos="risa", pe_e=(132, 95), pe_d=(148, 95))
    f += cascabel(117, 47, 8) + man((118, 58), TIO_M["pel"], 4.2)
    return f


def vaso(x, y, xiro, cor):
    return xiro_formas([poli([(x - 5, y - 6), (x + 5, y - 6), (x + 3.4, y + 6), (x - 3.4, y + 6)], f=cor, s=LIÑA, sw=1.4)], xiro, x, y)


def conto_016_s4_5():
    f = festa()
    f += [elipse(30, 90, 22, 7, f="#c3cad6", s=LIÑA, sw=1.8), elipse(30, 89, 16, 4.6, f="#dde3ec")]
    f += vaso(12, 78, 70, "#5aa5c0") + vaso(52, 93, 100, "#ffd23f") + vaso(140, 91, -80, "#8e5bc0") + golpes(30, 84, 22, "#6b4bb0", 5, -170, -10)
    f += avoa_colo(96, mira=(-1, .6), boca="o", ollos="grandes")
    f += mateo(96, ollos="abertos", boca="aberta", man_e=(85, 74), man_d=(107, 74), mira=(0, -1)) + abrazo_m(96)
    f += nota_m(126, 34, "#e2574c") + nota_m(138, 56)
    return f


# ============================================================ 018 · Bieito
BIEITO = dict(pel="#f9d0ae", pelo="pelusa", cor_pelo="#f7d548", roupa="#f7f3e3", peto="#8a5a2b", pe="#5a3a2a")
AVO_B = dict(tipo="adulta", pel="#eeb58d", pelo="curto", cor_pelo="#c9c6c0", roupa="#f7f3e3", chaleco="#8f959e", pantalon="#4b5563", zapatos="#3b2a20")
AZUL = "#2f5fa8"


def boina_azul(cx, cy, e):
    f = [dict(s, f=AZUL) if s.get("f") == BOINA else s for s in boina_formas(17)]
    return poner(f[:2], e=e, dx=cx, dy=cy)


def avo_b(x, chan_y, alto, ba=None, bd=None, **kw):
    return adulta(AVO_B, x, chan_y, alto, ba, bd, **kw) + boina_azul(*cabeza_de(x, chan_y, alto, **kw))


def avo_colo(x, **kw):
    return colo(AVO_B, x, "#c98a5a", **kw) + boina_azul(x, 68 - 60 * 100 / 130, 100 / 130)


def bieito(x, chan_y=84, alto=42, **kw):
    return nb(BIEITO, x, chan_y, alto, **kw)


def vaca(x, y, t=1.0):
    f = [rrect(-12, 6, 5, 10, 2, f="#fbfaf7", s=LIÑA, sw=1.4), rrect(7, 6, 5, 10, 2, f="#fbfaf7", s=LIÑA, sw=1.4),
         elipse(0, 4, 15, 10, f="#fbfaf7", s=LIÑA, sw=1.8), elipse(-7, 4, 4.4, 3.6, f="#3a3236"), elipse(7, 8, 4, 3, f="#3a3236")]
    f += [ruta("M-7 -17 Q-13 -20 -11 -24 M7 -17 Q13 -20 11 -24", s="#c98f55", sw=3), elipse(-10, -12, 4.6, 2.8, f="#3a3236", s=LIÑA, sw=1), elipse(10, -12, 4.6, 2.8, f="#3a3236", s=LIÑA, sw=1),
          elipse(0, -10, 9.4, 9, f="#fbfaf7", s=LIÑA, sw=1.8), elipse(0, -5, 7, 4.6, f="#f4a7b0", s=LIÑA, sw=1.2),
          elipse(-2.6, -5, 1, 1.2, f=LIÑA), elipse(2.6, -5, 1, 1.2, f=LIÑA), elipse(-3.6, -13, 1.4, 1.7, f=NEGRO), elipse(3.6, -13, 1.4, 1.7, f=NEGRO)]
    return poner(f, e=t, dx=x, dy=y)


def ovella(x, y, t=1.0):
    f = [rrect(-10, 8, 4.4, 9, 2, f="#4b4246", s=LIÑA, sw=1.2), rrect(6, 8, 4.4, 9, 2, f="#4b4246", s=LIÑA, sw=1.2)]
    pts = [(-11, 2), (-6, -5), (3, -6), (11, -2), (12, 6), (5, 10), (-4, 10), (-11, 8), (0, 2)]
    f += [elipse(a, b, 6.4, 6, f="#fbfaf7", s=LIÑA, sw=2.2) for a, b in pts] + [elipse(a, b, 5.6, 5.2, f="#fbfaf7") for a, b in pts]
    f += [elipse(-14, -7, 7, 8, f="#5a5054", s=LIÑA, sw=1.6), elipse(-14, -14, 5, 3.6, f="#fbfaf7", s=LIÑA, sw=1),
          elipse(-16.4, -8, 1.4, 1.6, f=BRANCO), elipse(-11.6, -8, 1.4, 1.6, f=BRANCO)]
    return poner(f, e=t, dx=x, dy=y)


def sala18(cor="#d6ecf0"):
    return cuarto(cor, "#c99a68")


def conto_018_s2_1():
    f = sala18() + cesta9(26, 97, 38)
    f += avo_colo(86, ba=((60, 56), (68, 74)), bd=((116, 56), (128, 52)), mira=(0, .4), boca="aberta", ollos="risa")
    f += bieito(86, 84, 42, boca="aberta", ollos="risa", man_e=(68, 60), man_d=(104, 60))
    f += vaca(132, 46, 1.15) + man((128, 53), AVO_B["pel"], 4.6)
    f += liñas("M48 60 l0 -12 M42 58 l0 -8", "#6b4bb0", 2) + frecha("M54 66 L54 52", [(54, 46), (49.5, 54), (58.5, 54)], "#6b4bb0", 2.4)
    f += nota_m(44, 20, "#e2574c") + nota_m(124, 16)
    return f


def conto_018_s2_2():
    f = sala18("#e9e2c8")
    f += [rrect(62, 6, 34, 26, 2, f="#bfe6f5", s="#8a5a2b", sw=3), rrect(65, 22, 28, 7, 0, f="#8fbf6a"), poli([(70, 22), (70, 16), (76, 12), (82, 16), (82, 22)], f="#e2574c", s=LIÑA, sw=1)]
    f += sofa(2, 46, 52, 36, "#8fb8de") + vaca(26, 58, .9)
    f += bieito(54, 97, 56, mira=(1, -.3), ollos="grandes", boca="recta")
    f += avo_b(118, 100, 108, ba=((96, 78), (88, 86)), bd=((142, 76), (134, 86)), cadeira=(120, 80), inclina=-18, boca="o", ollos="abertos", mira=(-1, .2), pe_e=(100, 96), pe_d=(144, 96))
    cx, cy, e = cabeza_de(118, 100, 108, cadeira=(120, 80), inclina=-18)
    f += [elipse(cx - 1, cy + 9 * e, 5.4 * e, 5 * e, f="#e98a93", s=LIÑA, sw=1.3), elipse(cx - 1, cy + 9 * e, 2.2 * e, 2.4 * e, f="#8f1d2c")]
    f += liñas(f"M{cx-18} {cy+4} l-6 -3 M{cx-18} {cy+9} l-7 0", "#3c8dd9", 1.8)
    return f


def conto_018_s2_3():
    f = sala18()
    f += lua_icona(16, 94, 34, ollos="abertos", cabeza=7)
    f += vaca(86, 76, 1.2)
    f += bieito(46, 93, 56, boca="aberta", ollos="grandes", mira=(1, 0), man_d=(68, 66), man_e=(30, 82), braco=1.15)
    f += dedo((68, 66), (74, 68), BIEITO["pel"], 4)
    f += avo_b(130, 97, 92, ba=((108, 70), (112, 74)), bd=((152, 70), (148, 76)), boca="o", ollos="sorpresa", mira=(-1, .3), pe_e=(118, 95), pe_d=(142, 95))
    f += liñas("M46 14 q-6 6 0 12 M56 10 q-9 10 0 20", "#e2574c", 2.2)
    return f


def conto_018_s2_4():
    f = sala18() + cesta9(28, 97, 44, vaca(28, 72, .85))
    f += avo_colo(92, ba=((66, 56), (76, 74)), bd=((122, 58), (130, 60)), mira=(0, .3), boca="aberta", ollos="risa")
    f += bieito(92, 83, 42, boca="aberta", ollos="risa", man_e=(68, 43), man_d=(116, 43), braco=1.25, brazos="arriba")
    f += man_aberta(69, 43, .2, BIEITO["pel"]) + man_aberta(115, 43, .2, BIEITO["pel"])
    f += ovella(140, 56, 1.1) + man((130, 61), AVO_B["pel"], 4.6)
    f += frecha("M60 70 L60 54", [(60, 48), (55.5, 56), (64.5, 56)], "#6b4bb0", 2.4) + liñas("M54 66 l0 -9", "#6b4bb0", 2)
    return f


def conto_018_s2_5():
    f = sala18("#e9e2c8")
    dentro = lua_icona(80, 88, 58, ollos="abertos", boca="aberta") + vaca(57, 62, .9) + ovella(104, 66, .85)
    f += cesta9(80, 97, 78, dentro)
    f += nota_m(92, 16, "#e2574c")
    f += bieito(24, 95, 52, mira=(1, -.3), ollos="grandes", boca="o", man_d=(44, 76), man_e=(10, 84))
    f += avo_b(138, 96, 90, ba=((116, 68), (132, 66)), bd=((156, 70), (144, 70)), boca="aberta", ollos="risa", mira=(-1, .3), pe_e=(130, 94), pe_d=(148, 94))
    f += liñas("M122 20 l-5 -4 M154 20 l5 -4", "#e2a03c", 2)
    return f


# ============================================================ 019 · Xiana
XIANA = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6b3f1c", roupa="#ffd23f", perna="#f6c39a", pe="#d8342c")
NAI_X = dict(tipo="adulta", pel="#f3c29c", pelo="trenza", cor_pelo="#6b3f1c", roupa="#f7f3e3", peto="#4a74b0", pantalon="#4a74b0", zapatos="#7a4a24", lazo="#e2574c")
AVO_X = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#c9c6c0", roupa="#5a8f6a", pantalon="#6b7280", zapatos="#3b2a20")


def xardin():
    f = fondo("#cbeafa") + chao(68, "#9fc46a", "#6a8f42")
    for x, y in ((14, 80), (60, 96), (100, 82), (150, 94)):
        f += [elipse(x + dx, y + dy, 2, 2, f="#fbfaf7") for dx, dy in ((0, -2.4), (2.4, 0), (0, 2.4), (-2.4, 0))] + [elipse(x, y, 1.6, 1.6, f="#ffd23f")]
    return f


def casiña(x, y, t=1.0, paxaro=False):
    """A casiña de paxaros co tellado vermello, no seu poste."""
    f = [rrect(-3, 16, 6, 44, 1, f="#8a5a2b", s=LIÑA, sw=1.6), rrect(-17, -14, 34, 32, 2, f="#d9a15b", s=LIÑA, sw=1.8),
         poli([(-23, -12), (0, -32), (23, -12)], f="#e2362c", s=LIÑA, sw=2), elipse(0, 2, 9, 9, f="#5a3a22", s=LIÑA, sw=1.5), rrect(-8, 12, 16, 3.4, 1, f="#8a5a2b", s=LIÑA, sw=1)]
    if paxaro:
        f += paporrubio(0, 3, .75)
    return poner(f, e=t, dx=x, dy=y)


def paporrubio(x, y, t=1.0, peito="#f2762b", corpo="#8a5a34"):
    f = [elipse(0, 2, 9, 9, f=corpo, s=LIÑA, sw=1.4), elipse(0, 5, 6.4, 6, f=peito),
         elipse(-3.4, -2, 1.6, 2, f=NEGRO), elipse(3.4, -2, 1.6, 2, f=NEGRO), poli([(-2.4, 1), (2.4, 1), (0, 5)], f="#ffc12e", s=LIÑA, sw=.9)]
    return poner(f, e=t, dx=x, dy=y)


def xiana(x, chan_y=95, alto=52, pose="de_pe", **kw):
    f = nb(XIANA, x, chan_y, alto, pose=pose, **kw)
    e = alto / 66
    cy = chan_y - (61 if pose == "de_pe" else 49) * e
    R = 21 * e
    f += [ruta(f"M{x-R*.78} {cy-R*.62} C{x-R*.7} {cy-R*1.52} {x+R*.7} {cy-R*1.52} {x+R*.78} {cy-R*.62} Z", f="#fbfaf7", s=LIÑA, sw=1.6),
          elipse(x, _n(cy - R * .66), _n(R * 1.28), _n(R * .2), f="#fbfaf7", s=LIÑA, sw=1.6)]
    return f


def nai_x(x, chan_y=97, alto=88, ba=None, bd=None, **kw):
    return adulta(NAI_X, x, chan_y, alto, ba, bd, **sentada_chan(x, chan_y, alto, **kw))


def conto_019_s3_1():
    f = xardin() + casiña(30, 38, 1.05)
    f += [rrect(70, 72, 44, 6, 2, f="#b9773f", s=LIÑA, sw=1.6), rrect(74, 78, 5, 18, 1, f="#96602f", s=LIÑA, sw=1.4), rrect(105, 78, 5, 18, 1, f="#96602f", s=LIÑA, sw=1.4)]
    f += xiana(64, 97, 54, boca="aberta", ollos="grandes", mira=(-1, -.6), man_d=(78, 74), man_e=(50, 74))
    f += nai_x(136, ba=((116, 72), (112, 73)), bd=((154, 72), (150, 84)), mira=(-1, -.3), boca="sorriso")
    f += nota_m(72, 20, "#e2574c")
    return f


def conto_019_s3_2():
    f = xardin() + casiña(30, 40, 1.25, paxaro=True)
    f += xiana(82, 97, 56, boca="recta", ollos="grandes", mira=(-1, -.5), man_d=(94, 72), man_e=(60, 48), braco=1.25)
    f += dedo((60, 48), (53, 45), XIANA["pel"], 4)
    f += nai_x(134, ba=((114, 76), (112, 82)), bd=((152, 72), (148, 84)), mira=(-1, -.3), boca="o", ollos="grandes")
    f += nota_m(54, 16, "#e2574c")
    return f


def conto_019_s3_3():
    f = xardin() + casiña(34, 56, 1.15, paxaro=True)
    f += paporrubio(34, 13, .95, "#c9a06a", "#6b4a2a") + liñas("M31 21 l-1 4 M37 21 l1 4", "#5a3a22", 1.4)
    f += xiana(86, 97, 56, boca="o", ollos="grandes", mira=(-1, -1), man_d=(100, 72), man_e=(63, 40), braco=1.35, brazos="arriba")
    f += dedo((63, 40), (56, 34), XIANA["pel"], 4)
    f += nai_x(126, ba=((104, 78), (102, 88)), bd=((146, 72), (142, 84)), mira=(-1, -1), boca="aberta")
    f += nota_m(62, 8, "#e2574c") + nota_m(8, 20)
    return f


def mata(x, y):
    pts = [(-24, 6, 14), (-8, -6, 17), (12, -4, 16), (26, 8, 13), (-12, 12, 16), (10, 12, 17)]
    f = [elipse(x + a, y + b, r, r * .85, f="#4e8a3a", s=LIÑA, sw=1.8) for a, b, r in pts]
    f += [elipse(x + a, y + b, r - 2, r * .85 - 2, f="#4e8a3a") for a, b, r in pts]
    return f + [elipse(x + a, y + b, 3.4, 2, f="#8fbf6a") for a, b in ((-20, 2), (-4, -10), (14, -8), (24, 10), (-8, 12), (10, 10))]


def conto_019_s3_4():
    f = xardin()
    # o rabo de Lúa, grande, saíndo da mata (o único que se ve)
    rabo = "M44 80 C60 76 64 60 58 46 C53 34 60 24 70 26"
    f += liñas(rabo, LIÑA, 11) + liñas(rabo, LUA_CORPO, 8) + [elipse(70, 26, 4.6, 4.2, f="#fbfaf7", s=LIÑA, sw=1.4)]
    f += lua_icona(26, 82, 58, cola="baixa", ollos="abertos") + mata(30, 82)
    f += xiana(98, 97, 54, boca="o", ollos="grandes", mira=(-1, -.2), man_d=(113, 74), man_e=(76, 54), braco=1.3, brazos="arriba")
    f += dedo((76, 54), (69, 49), XIANA["pel"], 4)
    f += nai_x(138, ba=((118, 72), (116, 80)), bd=((156, 70), (150, 84)), mira=(-1, .3), boca="aberta", inclina=-7)
    return f


def conto_019_s3_5():
    f = xardin() + casiña(22, 30, .75)
    f += [rrect(36, 44, 5, 52, 1, f="#8a5a2b", s=LIÑA, sw=1.6), rrect(124, 44, 5, 52, 1, f="#8a5a2b", s=LIÑA, sw=1.6)]
    f += liñas("M39 50 L56 76 M127 50 L112 76", "#7a4a24", 2)
    f += [ruta("M52 72 C70 96 100 96 116 72 C100 84 70 84 52 72 Z", f="#e2904c", s=LIÑA, sw=1.8)]
    f += tubiño("M86 78 Q100 80 110 74", AVO_X["pantalon"], 9) + [elipse(112, 73, 4.6, 5.6, f=AVO_X["zapatos"], s=LIÑA, sw=1.5)]
    f += [ruta("M64 70 C74 66 88 70 92 78 C86 86 70 84 60 78 Z", f=AVO_X["roupa"], s=LIÑA, sw=1.8)]
    f += cabeza_adulta(AVO_X, 58, 66, .72, boca="o", ollos="pechados")
    f += [elipse(80, 70, 12, 3.6, f="#c99a4a", s=LIÑA, sw=1.5), ruta("M73 69 C73 59 87 59 87 69 Z", f="#c99a4a", s=LIÑA, sw=1.5)]
    f += nota_m(56, 36, "#e2574c") + nota_m(70, 24) + nota_m(88, 40, "#3f8a55")
    f += xiana(20, 97, 48, boca="aberta", ollos="risa", mira=(1, -.2), man_d=(39, 70), man_e=(9, 80), braco=1.2)
    f += dedo((39, 70), (45, 68), XIANA["pel"], 3.8)
    f += adulta(NAI_X, 141, 97, 86, ba=((124, 58), (139, 47)), bd=((154, 60), (150, 70)), ollos="risa", boca="sorriso", pe_e=(134, 95), pe_d=(149, 95))
    return f


# ============================================================ 020 · Antón
ANTON = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5b3418", roupa="#ffffff", raias="#2f6fc4", perna="#8fb4ee", pe="#f6c39a")
NAI_AN = dict(tipo="adulta", pel="#e9ad84", pelo="melena", cor_pelo="#1f1a1a", roupa="#a98bd8", pantalon="#8e6fc0", zapatos="#e9ad84")
PAI_AN = dict(tipo="adulta", pel="#f4c49c", pelo="curto", cor_pelo="#d9601e", roupa="#4fae7a", pantalon="#3f8a62", zapatos="#f4c49c")


def noite():
    f = cuarto("#5b6a9c", "#8a6a52", "#5a3a2a")
    f += [elipse(20, 22, 14, 14, f="#fff0a844"), elipse(20, 22, 9, 9, f="#fff0a8", s=LIÑA, sw=1.4), elipse(24, 19, 7, 7, f="#5b6a9c"),
          rrect(16, 31, 8, 4, 1, f="#b9773f", s=LIÑA, sw=1)]
    return f


def campaíñas(x):
    """Unha campaíña colgada."""
    f = liñas(f"M{x} 0 L{x} 11", "#c9c6c0", 1.4) + [elipse(x, 12, 3, 3, s=LIÑA, sw=1.8), elipse(x, 31, 3.6, 3.6, f="#e2a03c", s=LIÑA, sw=1.3)]
    return f + [ruta(f"M{x-12} 29 C{x-8} 26 {x-9} 14 {x} 14 C{x+9} 14 {x+8} 26 {x+12} 29 Z", f="#f2c230", s=LIÑA, sw=1.8),
                elipse(x - 3.4, 20, 1.6, 3, f="#fff3a0")]


def anton(x, chan_y, alto=44, **kw):
    return nb(ANTON, x, chan_y, alto, **kw)


def pau_chuvia(a, b):
    f = tubiño(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", "#d9a15b", 7)
    for k, c in zip((.2, .4, .6, .8), ("#e2574c", "#3f9a5e", "#5aa5c0", "#ffd23f")):
        x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy)
        f.append(ruta(f"M{_n(x+dy/d*3.4)} {_n(y-dx/d*3.4)} L{_n(x-dy/d*3.4)} {_n(y+dx/d*3.4)}", s=c, sw=4))
    return f


def nai_an(x, ba=None, bd=None, **kw):
    kw.setdefault("cadeira", (x, 76))
    kw.setdefault("pe_e", (x - 18, 94))
    kw.setdefault("pe_d", (x + 18, 94))
    return adulta(NAI_AN, x, 98, 102, ba, bd, **kw)


def conto_020_s4_1():
    f = noite() + campaíñas(86) + colchon(4, 72, 104)
    f += anton(46, 66, 48, ollos="risa", boca="aberta", man_e=(28, 40), man_d=(66, 40), brazos="arriba", braco=1.2)
    f += man_aberta(28, 39, .2, ANTON["pel"]) + man_aberta(66, 39, .2, ANTON["pel"])
    f += liñas("M34 69 l-6 4 M46 71 l0 5 M58 69 l6 4", "#fff0a8", 2.2) + frecha("M80 64 L80 48", [(80, 42), (75.5, 50), (84.5, 50)], "#fff0a8", 2.4)
    f += nai_an(132, ba=((110, 66), (116, 74)), bd=((154, 66), (148, 74)), mira=(-1, .3), boca="o", ollos="risa", pe_e=(118, 95), pe_d=(148, 95))
    f += nota_m(108, 24, "#ffd23f") + nota_m(154, 30, "#ff9d8f") + liñas("M66 26 q-5 5 0 10 M104 22 q5 5 0 10", "#fff0a8", 1.8)
    return f


def conto_020_s4_2():
    f = noite() + colchon(8, 76, 144)
    f += nai_an(96, mira=(-1, .6), boca="sorriso", pe_e=(80, 92), pe_d=(118, 92))
    f += tubiño("M86 47 Q62 84 84 78", NAI_AN["roupa"], 8)
    f += xiro_formas(anton(70, 86, 44, ollos="sorpresa", boca="o", man_e=(60, 70), man_d=(84, 66)), 20, 70, 72)
    f += [elipse(85, 78, 4.8, 4.8, f=NAI_AN["pel"], s=LIÑA, sw=1.5)]
    f += tubiño("M106 47 Q126 56 122 66", NAI_AN["roupa"], 8) + pau_chuvia((108, 82), (144, 40)) + [elipse(123, 65, 5, 5, f=NAI_AN["pel"], s=LIÑA, sw=1.5)]
    f += corazon(50, 42, 6) + corazon(42, 58, 4.4)
    return f


def conto_020_s4_3():
    f = noite() + colchon(4, 76, 152)
    f += lua_icona(16, 76, 32, ollos="abertos", cabeza=8)
    f += pau_chuvia((128, 82), (154, 78))
    f += nai_an(104, ba=((80, 70), (86, 78)), bd=((128, 68), (118, 76)), mira=(-1, .8), boca="o", ollos="risa", pe_e=(96, 92), pe_d=(126, 92))
    f += anton(68, 84, 46, pose="gatea", mira=(1, -.4), boca="aberta", ollos="grandes", man_d=(94, 66), man_e=(70, 80), brazos="arriba", braco=1.2)
    f += man((94, 66), ANTON["pel"], 4.4)
    f += liñas("M22 88 l12 0 M26 95 l12 0", "#fff0a8", 2) + nota_m(132, 20, "#ffd23f") + nota_m(146, 40, "#ff9d8f")
    return f


def conto_020_s4_4():
    f = noite() + colchon(8, 76, 144)
    f += nai_an(96, mira=(-1, .8), boca="sorriso", pe_e=(86, 92), pe_d=(122, 92))
    f += tubiño("M86 47 Q58 88 84 80", NAI_AN["roupa"], 8)
    x, chan, al = 72, 86, 48
    f += anton(x, chan, al, ollos="grandes", boca="sorriso", man_e=(62, 70), man_d=(86, 68))
    e = al / 66
    ox, oy = x - 21 * e * .38, chan - 49 * e + 21 * e * .02
    f += [elipse(ox, oy, 4.6 * e * 1.15, 5.4 * e * 1.15, f=ANTON["pel"]), ruta(f"M{ox-4*e} {oy} Q{ox} {oy+4*e} {ox+4*e} {oy}", s=NEGRO, sw=1.8)]
    f += [elipse(85, 80, 4.8, 4.8, f=NAI_AN["pel"], s=LIÑA, sw=1.5)]
    f += tubiño("M106 47 Q126 56 122 66", NAI_AN["roupa"], 8) + pau_chuvia((108, 82), (144, 40)) + [elipse(123, 65, 5, 5, f=NAI_AN["pel"], s=LIÑA, sw=1.5)]
    f += corazon(48, 40, 6) + corazon(40, 56, 4.4)
    return f


def osiño(x, y, t=1.0):
    c = "#b9773f"
    f = [elipse(-8, 12, 4.4, 5, f=c, s=LIÑA, sw=1.3), elipse(8, 12, 4.4, 5, f=c, s=LIÑA, sw=1.3), elipse(0, 5, 9, 10, f=c, s=LIÑA, sw=1.6),
         elipse(-9, 2, 3.6, 5, f=c, s=LIÑA, sw=1.3), elipse(9, 2, 3.6, 5, f=c, s=LIÑA, sw=1.3), elipse(-7, -16, 4, 4, f=c, s=LIÑA, sw=1.3), elipse(7, -16, 4, 4, f=c, s=LIÑA, sw=1.3),
         elipse(0, -9, 9, 8.4, f=c, s=LIÑA, sw=1.6), elipse(0, -6, 4.6, 3.6, f="#f2d39a"), elipse(0, -7.4, 1.6, 1.2, f=LIÑA), elipse(-3.4, -11, 1.2, 1.4, f=NEGRO), elipse(3.4, -11, 1.2, 1.4, f=NEGRO)]
    return poner(f, e=t, dx=x, dy=y)


def conto_020_s4_5():
    f = noite() + colchon(2, 78, 118)
    f += deitada(PAI_AN, 22, 70, .84, boca="o", ollos="grandes") + franxa(22, 66, .84, PAI_AN["cor_pelo"])
    f += osiño(54, 51, .85)
    f += anton(86, 74, 44, mira=(-1, .7), ollos="sorpresa", boca="o", man_e=(66, 58), man_d=(100, 66))
    f += liñas("M42 50 q-6 7 0 14 M35 46 q-9 11 0 22 M68 48 q6 7 0 14", "#fff0a8", 2.2)
    f += adulta(NAI_AN, 140, 97, 84, ba=((122, 66), (134, 68)), bd=((156, 66), (148, 68)), ollos="risa", boca="aberta", mira=(-1, .2), pe_e=(132, 95), pe_d=(150, 95))
    return f


# ============================================================ 021 · Olalla
OLALLA = dict(pel="#f9d0ae", pelo="coletas", cor_pelo="#f2c94c", roupa="#f7f3e3", peto="#ffd12e", pe="#d8342c", lazo="#e2574c")


def olalla(x, chan_y=94, alto=52, **kw):
    return nb(OLALLA, x, chan_y, alto, **kw)


def aula21():
    f = aula("#d6ecf6") + fiestra(8, 14, 34, 28)
    return f + alfombra(84, 90, 78, 12, "#e9a3b8", "#b56b83")


def nariz(x, y, r):
    return [elipse(x, y, r, r, f="#e2362c", s=LIÑA, sw=1.6), elipse(x - r * .3, y - r * .35, r * .28, r * .22, f="#ff9d8f")]


def perruca(cx, cy, e):
    R = 17 * e
    f = []
    for k in range(7):
        a = math.pi * (1.14 + .72 * k / 6)
        f.append(elipse(_n(cx + math.cos(a) * R * 1.12), _n(cy + math.sin(a) * R * 1.08 - 3), _n(R * .36), _n(R * .36), f="#4fae5c", s=LIÑA, sw=1.4))
    for l in (-1, 1):
        f.append(elipse(_n(cx + l * R * 1.32), _n(cy - R * .02), _n(R * .34), _n(R * .42), f="#4fae5c", s=LIÑA, sw=1.4))
    return f


def carme_chan(x, chan_y=97, alto=96, ba=None, bd=None, nariz_=False, wig=False, **kw):
    d = sentada_chan(x, chan_y, alto, **kw)
    cx, cy, e = cabeza_de(x, chan_y, alto, **d)
    f = adulta(CARME, x, chan_y, alto, ba, bd, **d)
    if wig:
        f += perruca(cx, cy, e)
    if nariz_:
        f += nariz(cx, cy + 17 * e * .52, 17 * e * .3)
    return f


def conto_021_s1_1():
    f = aula21() + carme_chan(114, ba=((92, 70), (98, 82)), bd=((138, 70), (132, 82)), nariz_=True, wig=True, mira=(-.6, .3), boca="sorriso")
    f += olalla(44, 94, 56, mira=(1, -.4), ollos="grandes", boca="recta")
    return f


def conto_021_s1_2():
    f = aula21() + carme_chan(116, ba=((90, 66), (90, 56)), bd=((140, 70), (134, 82)), mira=(-1, .2), boca="aberta", ollos="risa")
    f += nariz(89, 51, 8) + man((90, 59), CARME["pel"], 4.6)
    f += olalla(44, 94, 56, mira=(1, -.3), ollos="risa", boca="aberta", man_e=(56, 72), man_d=(70, 72), braco=1.1)
    f += palmas(63, 71, OLALLA["pel"])
    return f


def conto_021_s1_3():
    f = aula21() + mesa(142, 96, 30, 24) + lua_icona(142, 70, 32, ollos="abertos", cabeza=-8)
    f += carme_chan(100, ba=((76, 70), (82, 82)), bd=((124, 70), (118, 82)), nariz_=True, mira=(-1, .3), boca="o")
    f += olalla(38, 94, 56, mira=(1, 0), ollos="grandes", boca="o", xiro_cab=12, man_e=(22, 80), man_d=(54, 80))
    f += liñas("M68 40 q-5 7 0 14 M76 36 q-8 11 0 22", "#6b4bb0", 2.2)
    return f


def conto_021_s1_4():
    f = aula21()
    d = sentada_chan(116, 97, 98, inclina=-12)
    f += carme_chan(116, 97, 98, ba=((94, 74), (96, 84)), bd=((138, 74), (132, 84)), mira=(0, 0), boca="aberta", ollos="abertos", inclina=-12)
    cx, cy, e = cabeza_de(116, 97, 98, **d)
    R = 17 * e
    for l in (-1, 1):
        f += [elipse(cx + l * R * .38, cy + R * .02, 4.2 * e, 4.8 * e, f=CARME["pel"]), elipse(cx + l * R * .38, cy + R * .02, 3.6 * e, 4.2 * e, f="#ffffff", s=LIÑA, sw=.8),
              elipse(cx + l * R * .24, cy + R * .06, 1.7 * e, 2 * e, f=NEGRO)]
    f += olalla(36, 96, 56, pose="de_pe", mira=(1, .2), ollos="risa", boca="aberta", man_e=(68, 69), man_d=(68, 80), braco=1.4, brazos="arriba")
    f += nariz(76, 74, 10) + man((69, 69), OLALLA["pel"], 4.8) + man((69, 80), OLALLA["pel"], 4.8)
    f += frecha("M94 54 Q86 46 80 48", [(75, 51), (78, 43), (84, 50)], "#3c8dd9", 2.2)
    return f


def conto_021_s1_5():
    f = aula21()
    f += deitada(CARME, 32, 72, .96, boca="aberta", ollos="risa", perna=CARME["pel"]) + [elipse(128, 86, 6, 4.4, f=CARME["zapatos"], s=LIÑA, sw=1.5)]
    f += [ruta("M62 66 C70 58 84 60 88 70 L86 78 L60 78 Z", f=CARME["pel"], s=LIÑA, sw=1.6)]
    f += [ruta("M50 66 Q60 64 64 66 Q58 76 62 90 L48 88 Z", f=CARME["roupa"], s=LIÑA, sw=1.6)]
    f += nariz(74, 55, 9) + [elipse(74, 66, 1.4, 1.4, f="#c9805a")]
    f += liñas("M22 44 l-4 -6 M34 42 l0 -7 M46 44 l4 -6", "#e2a03c", 2)
    f += olalla(134, 80, 54, mira=(-1, .2), ollos="risa", boca="aberta", man_e=(108, 62), man_d=(150, 66), braco=1.1)
    return f


_NOTAS = {
    "014_s2": ("Papá abraza forte a Icía na cama.", "Icía levanta os pés e papá colle a manta.", "Papá abanea a Icía cos pés envoltos na manta.",
               "Icía sinala os pés descalzos de papá.", "Sae o dedo gordo de papá e Icía tápao."),
    "015_s3": ("Lía aprieta o botón e a lanterna alumea o piñeiro.", "A lanterna está apagada e a mestra encolle os ombreiros.", "Volve a luz e a mestra abre e pecha a man.",
               "Lía pon unha lúa redonda no teito.", "Lúa faille fu á súa sombra xigante."),
    "016_s4": ("Mateo abre uns ollos enormes co cascabel do tío.", "A avoa fai chsss no recanto.", "Mateo sorrí e tócalle a meixela á avoa.",
               "Mateo sinala a mesa da festa.", "Cae a bandexa e Mateo cántalle á avoa."),
    "018_s2": ("O avó canta coa vaca na man e Bieito bota.", "Bieito mira a boca do avó que fai muuu.", "Bieito di muuu antes có avó.",
               "Bieito bota só e o avó ensina a ovella.", "Lúa miaña na cesta e Bieito faille muuu."),
    "019_s3": ("Xiana berra cara á casiña baleira.", "Xiana sinala calada o paporrubio.", "Hai dous paxaros e Xiana sinala o tellado.",
               "Entre as matas está Lúa, que movía o rabo.", "O avó asubía durmindo na hamaca."),
    "020_s4": ("Antón bota na cama e mamá canta.", "Antón apoia a orella no peito de mamá.", "Antón gatea ata o peito de mamá.",
               "Antón pecha un ollo e o outro non.", "A tripa de papá ruxe debaixo do osiño."),
    "021_s1": ("Olalla mira seria a señora do nariz vermello.", "Sen nariz é a mestra e Olalla dá palmas.", "Olalla escoita a voz da mestra.",
               "Olalla quítalle o nariz á mestra.", "O nariz vermello está no embigo."),
}
ESCENAS = {f"conto_{c}_{i}": (globals()[f"conto_{c}_{i}"], n) for c, notas in _NOTAS.items() for i, n in enumerate(notas, 1)}
