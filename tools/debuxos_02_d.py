#!/usr/bin/env python3
"""Láminas dos contos 022 a 028 (de 0 a 2 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import nb, cabeza_adulta, liñas, nota_m, CARME
from debuxos_02_b import sentada_chan, tubiño, cesta9
from debuxos_02_c import adulta, osiño, cuarto


# ------------------------------------------------------------ axudas comúns
def mh(p, pel="#f6c39a", r=4.4):
    return [elipse(p[0], p[1], r, r, f=pel, s=LIÑA, sw=1.5)]


def raiolas(d, cor="#6b4bb0", sw=2.2):
    return liñas(d, cor, sw)


def xeonllos(x, y, pel="#f4c49c", falda="#9f76cc", w=15, chan=94):
    """As dúas pernas de quen está de xeonllos, de fronte: da cadeira ao chan."""
    f = []
    for l in (-1, 1):
        f += tubiño(f"M{x+l*6} {y} L{x+l*w} {chan-5}", falda, 12)
        f += [elipse(x + l * (w + 1), chan - 1, 8, 5.4, f=falda, s=LIÑA, sw=1.8)]
    return f


def carme_xeonllos(x, ba, bd, chan=96, alto=92, **kw):
    y = chan - 22
    return xeonllos(x, y, chan=chan) + adulta(CARME, x, chan, alto, ba, bd, cadeira=(x, y), sin_pernas=True, **kw)


def xanela(x, y, w=30, h=24):
    return fiestra(x, y, w, h)


# ============================================================ 022 · Tomé
TOME = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#2f6fc4", pe="#f6c39a")
PUF = "#d8342c"


def aula22():
    f = cuarto("#fdf0c8", "#d2a06a", "#9a6c3c", y=70)
    f += [rrect(4, 40, 30, 30, 2, f="#b9773f", s=LIÑA, sw=1.5), rrect(8, 44, 9, 11, 1, f="#5aa5c0", s=LIÑA, sw=1.2),
          rrect(21, 44, 9, 11, 1, f="#ffd23f", s=LIÑA, sw=1.2), elipse(19, 63, 6, 5, f="#3f9a5e", s=LIÑA, sw=1.2)]
    return f + alfombra(80, 90, 76, 11, "#7cc6b8", "#4e9c8f")


def puf(x, chan=96, t=1.0, lado=0):
    """O puf vermello; lado -1 ou 1: afúndese por ese lado."""
    e, d = (8, 0) if lado < 0 else (0, 8) if lado > 0 else (0, 0)
    f = [ruta(f"M{x-33} {chan-6} C{x-38+e} {chan-24+e} {x-22} {chan-34+e*1.4} {x-8} {chan-27} C{x} {chan-23} {x+8} {chan-27} "
              f"{x+10} {chan-28} C{x+22} {chan-34+d*1.4} {x+38-d} {chan-24+d} {x+33} {chan-6} C{x+28} {chan+4} {x-28} {chan+4} {x-33} {chan-6} Z",
              f=PUF, s=LIÑA, sw=2),
         ruta(f"M{x-24} {chan-8} Q{x} {chan-2} {x+24} {chan-8}", s="#a8231e", sw=1.6)]
    return poner(f, e=t, dx=x * (1 - t), dy=chan * (1 - t))


def tome(x, chan=78, alto=48, **kw):
    return nb(TOME, x, chan, alto, **kw)


def conto_022_s2_1():
    f = aula22() + puf(62)
    f += carme_xeonllos(112, ((92, 70), (47, 66)), ((110, 70), (80, 68)), mira=(-1, .2), boca="sorriso")
    f += tome(62, 82, 48, boca="recta", ollos="abertos", man_e=(46, 76), man_d=(78, 76))
    f += mh((48, 67), CARME["pel"]) + mh((77, 68), CARME["pel"])
    return f


def conto_022_s2_2():
    f = aula22() + puf(92, lado=1)
    f += carme_xeonllos(36, ((30, 72), (78, 68)), ((60, 70), (92, 70)), mira=(1, .2), boca="aberta", ollos="risa")
    f += xiro_formas(tome(92, 82, 48, boca="o", ollos="grandes", mira=(1, .3), man_e=(82, 70), man_d=(112, 66)), 22, 92, 80)
    f += mh((79, 69), CARME["pel"]) + mh((87, 76), CARME["pel"])
    f += liñas("M116 30 q10 8 10 20 M126 24 q14 12 13 30", "#6b4bb0", 2.4) + frecha("M104 18 Q120 14 132 22", [(137, 26), (128, 24), (134, 18)], "#6b4bb0", 2.2)
    f += nota_m(22, 16, "#e2574c") + nota_m(58, 12)
    return f


def conto_022_s2_3():
    f = aula22() + puf(34, 96, .92, -1) + puf(126, 96, .92, 1)
    f += adulta(CARME, 80, 98, 100, ((62, 58), (44, 70)), ((98, 58), (116, 70)), cadeira=(80, 72), sin_pernas=True, mira=(0, .4), boca="aberta")
    f += xiro_formas(tome(34, 82, 44, boca="o", ollos="grandes"), -22, 34, 80)
    f += xiro_formas(tome(126, 82, 44, boca="o", ollos="grandes"), 22, 126, 80)
    f += lua_icona(80, 98, 38, ollos="abertos", cabeza=12)
    f += frecha("M20 24 Q10 30 8 42", [(7, 47), (4, 39), (12, 40)], "#6b4bb0", 2.2) + frecha("M140 24 Q150 30 152 42", [(153, 47), (148, 40), (156, 39)], "#6b4bb0", 2.2)
    return f


def conto_022_s2_4():
    f = aula22() + puf(52, lado=-1)
    f += xiro_formas(tome(52, 82, 50, boca="aberta", ollos="risa", man_e=(32, 72), man_d=(72, 74), pe_e=(32, 70), pe_d=(76, 66)), -12, 52, 78)
    f += adulta(CARME, 120, 97, 90, ((96, 54), (98, 40)), ((146, 54), (144, 40)), **sentada_chan(120, 97, 90, mira=(-1, .4), boca="aberta", ollos="risa"))
    f += man_aberta(98, 37, .3, CARME["pel"]) + man_aberta(144, 37, .3, CARME["pel"])
    f += liñas("M12 60 q-6 8 -2 18 M22 44 q-9 6 -10 14", "#6b4bb0", 2.2) + golpes(52, 26, 24, "#e2a03c", 5, -160, -20)
    return f


def conto_022_s2_5():
    f = aula22()
    f += [ruta("M50 98 C38 60 60 44 72 66 L110 72 C124 42 150 56 142 98 Z", f=PUF, s=LIÑA, sw=2)]
    f += adulta(CARME, 98, 98, 96, ((76, 66), (74, 54)), ((122, 66), (124, 54)), cadeira=(98, 82), sin_pernas=True, ollos="grandes", boca="o")
    for l in (-1, 1):
        f += tubiño(f"M{98+l*8} 82 L{98+l*25} 56", CARME["falda"], 13) + tubiño(f"M{98+l*25} 57 L{98+l*33} 89", CARME["pel"], 8)
        f += [elipse(98 + l * 35, 92, 7.4, 4.6, f=CARME["zapatos"], s=LIÑA, sw=1.6)]
    f += [ruta("M48 98 C52 78 74 74 98 84 C122 74 144 78 146 98 Z", f=PUF, s=LIÑA, sw=2), ruta("M66 92 Q98 99 128 92", s="#a8231e", sw=1.6)]
    f += mh((74, 54), CARME["pel"]) + mh((124, 54), CARME["pel"])
    f += tome(46, 96, 50, pose="de_pe", boca="aberta", ollos="risa", mira=(1, -.3), man_d=(70, 58), man_e=(26, 76), braco=1.3)
    f += mh((72, 57), TOME["pel"], 4)
    f += liñas("M56 20 l-7 -5 M140 20 l7 -5 M146 34 l9 -2", "#6b4bb0", 2.2)
    return f


# ============================================================ 023 · Luz
LUZ = dict(pel="#f7c9a4", pelo="curto", cor_pelo="#6b3f1c", roupa="#4fae5c", pe="#f7c9a4")
PAI_LUZ = dict(tipo="adulta", pel="#f4c49c", pelo="curto", cor_pelo="#d9601e", roupa="#9aa1ac", pantalon="#3c5a80", zapatos="#5a3a2a")
MANTA, MANTA2 = "#4a8fd0", "#2f6fae"


def salon23():
    return cuarto("#fbe8d0", "#c99a68", "#8a5a34", y=70) + xanela(66, 6, 30, 24)


def luz(x, chan=94, alto=46, **kw):
    f = nb(LUZ, x, chan, alto, **kw)
    e = alto / 66
    cy = chan - (49 if kw.get("pose", "sentado") == "sentado" else 61) * e
    cx, R = x + kw.get("cab", (0, 0))[0], 21 * e
    d = f"M{cx-R*.9} {cy-R*.42} Q{cx} {cy-R*1.06} {cx+R*.9} {cy-R*.42}"
    return f + liñas(d, LIÑA, 5.4 * e / .7) + liñas(d, "#e2362c", 3.6 * e / .7)


def cadeira23(x, chan=96, lado=1):
    """Cadeira de madeira vista de lado; lado: cara onde mira o asento."""
    c = "#b9773f"
    f = tubiño(f"M{x} {chan-2} L{x} {chan-52}", c, 5) + tubiño(f"M{x} {chan-24} L{x+lado*24} {chan-24}", c, 5)
    return f + tubiño(f"M{x+lado*22} {chan-22} L{x+lado*22} {chan-2}", c, 5) + tubiño(f"M{x} {chan-40} L{x+lado*10} {chan-40}", c, 4)


def oso(x, y, t=1.0):
    return osiño(x, y, t)


def pai_luz(x, chan=98, alto=92, ba=None, bd=None, **kw):
    return adulta(PAI_LUZ, x, chan, alto, ba, bd, **kw)


def conto_023_s3_1():
    f = salon23() + cadeira23(8, 92, 1) + cadeira23(92, 92, -1)
    f += [ruta("M6 38 C30 40 44 62 62 66 C80 64 94 50 118 46 L122 56 C106 70 100 88 84 90 C60 92 20 84 10 64 Z", f=MANTA, s=LIÑA, sw=2),
          ruta("M20 52 Q40 74 62 78 Q82 74 104 58", s=MANTA2, sw=2.4)]
    f += pai_luz(136, 98, 94, ((114, 56), (116, 47)), ((120, 70), (116, 58)), boca="o", ollos="grandes", mira=(-1, .5))
    f += mh((117, 48), PAI_LUZ["pel"]) + mh((115, 58), PAI_LUZ["pel"])
    f += luz(46, 95, 46, mira=(1, 0), boca="aberta", man_d=(66, 80), man_e=(48, 84), braco=1.2)
    f += oso(74, 82, .85) + mh((66, 81), LUZ["pel"], 3.8)
    f += liñas("M40 30 l0 10 M54 26 l0 12 M68 32 l0 10", "#6b6478", 2.2)
    return f


def sofa23(x=96):
    return sofa(x, 38, 58, 36, "#e0a53c")


def conto_023_s3_2():
    f = cuarto("#fbe8d0", "#c99a68", "#8a5a34", y=70)
    f += [rrect(46, 14, 30, 56, 1, f="#b9773f", s=LIÑA, sw=1.8), rrect(50, 18, 22, 52, 0, f="#dff0f4", s=LIÑA, sw=1.3),
          rrect(54, 44, 16, 26, 1, f="#fbfaf7", s=LIÑA, sw=1.2), elipse(62, 44, 7, 4, f="#9aa1ac", s=LIÑA, sw=1.2)]
    f += [ruta("M2 96 C2 82 18 80 28 86 C36 80 46 90 42 96 Z", f=MANTA, s=LIÑA, sw=1.8)]
    f += xiro_formas(cadeira23(12, 80, 1), -80, 12, 74)
    f += sofa23(100)
    f += pai_luz(112, 97, 86, ((88, 70), (92, 80)), ((140, 48), (136, 36)), cadeira=(114, 76), inclina=-6, pe_e=(100, 95), pe_d=(132, 95), boca="o", ollos="grandes", mira=(1, .5))
    f += [rrect(126, 22, 26, 18, 7, f="#e2574c", s=LIÑA, sw=1.8)] + mh((132, 38), PAI_LUZ["pel"])
    f += luz(50, 96, 50, boca="o", ollos="grandes", man_e=(28, 72), man_d=(72, 72))
    f += man_aberta(28, 71, .26, LUZ["pel"]) + man_aberta(72, 71, .26, LUZ["pel"])
    return f


def manta_chan():
    return [ruta("M30 96 C32 86 52 88 60 84 C64 68 92 66 98 84 C108 90 128 84 132 96 Z", f=MANTA, s=LIÑA, sw=2),
            ruta("M46 93 Q58 92 64 86 M94 86 Q102 94 118 92", s=MANTA2, sw=2.2)]


def conto_023_s3_3():
    f = salon23() + xiro_formas(cadeira23(16, 88, 1), -78, 20, 80) + xiro_formas(cadeira23(146, 88, -1), 78, 142, 80)
    f += pai_luz(124, 97, 88, ((108, 72), (112, 80)), ((142, 70), (138, 82)), **sentada_chan(124, 97, 88, mira=(-1, .3), boca="o", ollos="grandes"))
    f += luz(40, 92, 46, mira=(1, .2), boca="o", ollos="grandes", man_d=(64, 78), man_e=(22, 80), braco=1.2)
    f += manta_chan()
    f += dedo((64, 78), (70, 77), LUZ["pel"], 4)
    f += lua_icona(96, 98, 34, ollos="abertos", cabeza=-14)
    return f


def conto_023_s3_4():
    f = salon23() + cadeira23(140, 88, -1)
    f += pai_luz(122, 97, 90, ((106, 72), (108, 82)), ((142, 72), (138, 82)), **sentada_chan(122, 97, 90, mira=(-1, .4), boca="aberta", ollos="grandes"))
    f += liñas("M111 23 q5 -4 10 -1 M125 22 q5 -3 10 2", LIÑA, 1.8)
    f += [ruta("M30 96 C30 84 50 86 58 88 L100 88 C108 92 114 92 118 96 Z", f=MANTA2, s=LIÑA, sw=1.8)]
    f += oso(78, 76, 1.3)
    f += luz(34, 95, 50, mira=(1, .3), boca="aberta", ollos="grandes", man_d=(55, 52), man_e=(20, 82), braco=1.3)
    f += [ruta("M55 52 C66 60 60 78 66 86 C80 94 96 88 104 96 L50 96 C50 80 46 62 55 52 Z", f=MANTA, s=LIÑA, sw=2)]
    f += mh((56, 53), LUZ["pel"])
    f += golpes(80, 58, 14, "#e2a03c", 5, -160, -20)
    return f


def conto_023_s3_5():
    f = salon23() + xiro_formas(cadeira23(146, 90, -1), 78, 142, 82) + xiro_formas(cadeira23(14, 90, 1), -82, 20, 82)
    f += [ruta("M96 40 C76 46 70 70 62 90 C80 96 100 88 112 94 C126 88 142 96 150 90 C140 70 136 46 118 40 Z", f=MANTA, s=LIÑA, sw=2),
          ruta("M88 52 Q82 70 76 86 M126 52 Q132 70 138 86", s=MANTA2, sw=2.2)]
    f += pai_luz(108, 97, 80, ((90, 60), (86, 72)), ((126, 60), (130, 72)), boca="aberta", ollos="grandes", mira=(-1, .2))
    f += tubiño("M99 48 Q108 55 117 48", MANTA, 6)
    f += oso(108, 16, .6)
    f += luz(38, 96, 46, mira=(1, -.6), boca="aberta", ollos="risa", man_d=(66, 40), man_e=(20, 82), braco=1.4, brazos="arriba")
    f += dedo((66, 40), (72, 33), LUZ["pel"], 4)
    return f


# ============================================================ 024 · Paulo
PAULO = dict(pel="#d99a6c", pelo="rizos", cor_pelo="#1f1a1a", roupa="#ee8a2b", perna="#3c5a80", pe="#7a4a24")
NENA24 = dict(pel="#f7c9a4", pelo="coletas", cor_pelo="#6b3f1c", roupa="#2f6fc4", perna="#2f6fc4", pe="#d8342c", lazo="#ffd23f")
BEBE24 = dict(pel="#f6c39a", pelo="pelusa", cor_pelo="#d9a420", roupa="#3f9a5e", perna="#4b5563", pe="#7a4a24")


def aula24():
    f = cuarto("#dcecf6", "#d2a06a", "#9a6c3c", y=68)
    for x, c in zip(range(12, 160, 27), ("#e2574c", "#ffd23f", "#3f9a5e", "#8e5bc0", "#ee8a2b", "#5aa5c0")):
        f.append(elipse(x, 8, 4, 4, f=c, s=LIÑA, sw=1))
    return f + alfombra(80, 90, 78, 12, "#f2c879", "#c98f55")


def tambor(x, y, w=34, h=20):
    """(x, y): o centro do parche."""
    r = w / 2
    f = [ruta(f"M{x-r} {y} L{x-r} {y+h} Q{x} {y+h+r*.6} {x+r} {y+h} L{x+r} {y} Z", f="#e2362c", s=LIÑA, sw=1.8),
         ruta(f"M{x-r} {y+4} L{x-r*.5} {y+h} L{x} {y+7} L{x+r*.5} {y+h} L{x+r} {y+4}", s="#ffd23f", sw=1.8),
         elipse(x, y, r, r * .3, f="#fbf4e1", s=LIÑA, sw=1.8)]
    return f


def paulo(x, chan=88, alto=48, **kw):
    return nb(PAULO, x, chan, alto, **kw)


def conto_024_s4_1():
    f = aula24()
    f += adulta(CARME, 30, 97, 88, ((6, 62), (17, 34)), ((54, 62), (43, 34)), **sentada_chan(30, 97, 88, ollos="pechados", boca="o"))
    f += mh((18, 35), CARME["pel"]) + mh((42, 35), CARME["pel"])
    f += persoa(134, 97, 62, pel=NENA24["pel"], pelo="coletas", cor_pelo=NENA24["cor_pelo"], roupa="#2f6fc4", vestido=True,
                man_e=(124, 52), man_d=(144, 52), ollos="pechados", boca="o")
    f += paulo(82, 86, 50, boca="aberta", ollos="risa", man_e=(68, 72), man_d=(96, 72))
    f += tambor(82, 74, 34, 18) + man_aberta(71, 72, .24, PAULO["pel"]) + man_aberta(93, 72, .24, PAULO["pel"])
    f += golpes(82, 70, 24, "#e2574c", 2, -185, -170) + golpes(82, 70, 24, "#e2574c", 2, -10, 5)
    f += liñas("M58 24 q-6 10 0 20 M106 24 q6 10 0 20 M52 18 q-10 16 0 32 M112 18 q10 16 0 32", "#e2574c", 2.4)
    return f


def conto_024_s4_2():
    f = aula24()
    f += paulo(44, 90, 52, boca="o", ollos="grandes", mira=(1, .4), man_e=(22, 60), man_d=(66, 60), brazos="arriba")
    f += man_aberta(22, 59, .22, PAULO["pel"]) + man_aberta(66, 59, .22, PAULO["pel"])
    f += adulta(CARME, 116, 98, 100, ((98, 68), (92, 69)), ((136, 68), (130, 80)), **sentada_chan(116, 98, 100, mira=(-1, .6), boca="o"))
    f += tambor(76, 78, 32, 16) + mh((92, 69), CARME["pel"]) + dedo((90, 70), (82, 77), CARME["pel"], 3.8)
    f += liñas("M74 68 l-3 -5 M84 66 l1 -6", "#6b4bb0", 1.8)
    return f


def conto_024_s4_3():
    f = aula24()
    f += adulta(CARME, 128, 98, 96, ((112, 70), (116, 80)), ((148, 70), (144, 80)), **sentada_chan(128, 98, 96, mira=(-1, .5), boca="sorriso", ollos="risa"))
    f += lua_icona(22, 97, 44, ollos="contentos", cabeza=12)
    f += paulo(72, 86, 52, boca="lingua", mira=(0, .7), man_e=(52, 78), man_d=(84, 68))
    f += tambor(76, 78, 34, 15) + mh((84, 68), PAULO["pel"], 4) + dedo((84, 69), (81, 77), PAULO["pel"], 3.8)
    f += liñas("M94 68 q4 -4 2 -8", "#6b4bb0", 1.8) + nota_m(104, 20)
    return f


def conto_024_s4_4():
    f = aula24()
    f += adulta(CARME, 80, 97, 100, ((98, 62), (90, 72)), ((62, 50), (60, 38)), cadeira=(80, 72), sin_pernas=True, mira=(0, .5), boca="aberta", ollos="risa")
    f += man_aberta(60, 35, .26, CARME["pel"])
    f += paulo(54, 92, 46, boca="aberta", ollos="risa", mira=(1, .2), man_d=(72, 74), man_e=(36, 80))
    f += tambor(82, 76, 34, 18) + man_aberta(73, 74, .22, PAULO["pel"]) + man_aberta(89, 73, .24, CARME["pel"])
    f += nb(NENA24, 20, 97, 38, pose="gatea", boca="aberta", man_d=(36, 82))
    f += tubiño("M35 83 L42 70", "#c98f55", 4) + [elipse(43, 67, 4.6, 6, f="#d9a15b", s=LIÑA, sw=1.5)] + mh((36, 82), NENA24["pel"], 3.6)
    b = nb(BEBE24, 0, 97, 38, pose="gatea", boca="aberta", man_d=(18, 80))
    f += poner(b, dx=142, espello=True)
    f += [elipse(123, 76, 10, 8, f="#c3cad6", s=LIÑA, sw=1.8), elipse(123, 74, 3, 2.4, f="#6b6478", s=LIÑA, sw=1)] + mh((124, 81), BEBE24["pel"], 3.6)
    f += golpes(82, 62, 30, "#e2574c", 2, -175, -162) + nota_m(124, 24) + nota_m(30, 26, "#e2574c")
    return f


def conto_024_s4_5():
    f = aula24()
    f += adulta(CARME, 106, 100, 118, ((84, 78), (88, 90)), ((134, 78), (128, 90)), cadeira=(106, 84), sin_pernas=True, ollos="grandes", boca="o", mira=(-1, .1))
    for l in (-1, 1):
        f += [elipse(106 + l * 10.5, 36, 7, 6, f=CARME["pel"], s=LIÑA, sw=1.6), elipse(106 + l * 10, 35, 4, 3, f="#f48fb1aa")]
    f += xeonllos(106, 82, chan=96, w=18)
    f += paulo(56, 96, 54, boca="aberta", ollos="risa", mira=(1, -.4), man_d=(86, 38), man_e=(34, 82), braco=2.0, brazos="arriba")
    f += dedo((86, 38), (103, 30), PAULO["pel"], 4.4)
    f += tambor(142, 80, 26, 14)
    f += liñas("M134 20 l8 -6 M138 30 l11 -2 M136 40 l9 5", "#e2574c", 2.4) + nota_m(74, 10, "#e2574c")
    return f


# ============================================================ 025 · Aldara
ALDARA = dict(pel="#f6c39a", pelo="melena", cor_pelo="#1f1a1a", roupa="#3f9a5e", pe="#f6c39a")
AVOA25 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#c9c6c0", lentes=True, roupa="#fbfaf7", falda="#6b5b95", zapatos="#5a3a2a")
IRMAN25 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#ffd23f", pantalon="#3c5a80", zapatos="#d8342c")
VERMELLO, AMARELO, AZUL25 = "#e2362c", "#ffd23f", "#2f6fc4"


def salon25():
    f = cuarto("#e6e0f4", "#c99a68", "#8a5a34", y=66) + xanela(64, 6, 30, 22)
    return f + alfombra(80, 88, 78, 13, "#f2b8a0", "#c97b6a")


def copo(x, y, cor, xiro=0, w=16, h=15):
    """Un vaso de apilar boca abaixo; (x, y) é o seu centro."""
    f = [poli([(x - w * .36, y - h / 2), (x + w * .36, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], f=cor, s=LIÑA, sw=1.6),
         rrect(x - w * .54, y + h / 2 - 3, w * 1.08, 3.6, 1.4, f=cor, s=LIÑA, sw=1.3)]
    return xiro_formas(f, xiro, x, y)


def dino(x, y, t=1.0):
    f = [ruta("M-7 4 C-6 -4 0 -4 1 -2 L2 -8 C8 -10 9 -6 6 -5 L5 -2 C6 2 4 4 2 4 L2 7 L0 7 L0 4 L-2 4 L-2 7 L-4 7 L-4 4 Z", f="#3f9a5e", s=LIÑA, sw=.9),
         elipse(5, -7, .8, .8, f=NEGRO)]
    return poner(f, e=t, dx=x, dy=y)


def irman(x, chan=96, alto=64, **kw):
    f = persoa(x, chan, alto, **dict(IRMAN25, **kw))
    e = alto / 92
    hy = kw["cadeira"][1] if kw.get("cadeira") else chan - 24 * e
    return f + dino(x, hy - 15 * e, alto / 60)


def aldara(x, chan=94, alto=44, **kw):
    return nb(ALDARA, x, chan, alto, **kw)


def avoa25(x, chan=97, alto=86, ba=None, bd=None, **kw):
    return adulta(AVOA25, x, chan, alto, ba, bd, **sentada_chan(x, chan, alto, **kw))


def conto_025_s1_1():
    f = salon25() + avoa25(134, ba=((114, 72), (116, 80)), bd=((154, 68), (150, 80)), mira=(-1, .2), boca="o", ollos="grandes")
    f += aldara(30, 92, 46, mira=(1, -.4), ollos="grandes", boca="o", man_e=(14, 78), man_d=(46, 78))
    f += irman(92, 95, 66, man_e=(72, 66), man_d=(108, 56), boca="aberta", ollos="risa", mira=(-1, .4))
    f += copo(66, 85, VERMELLO) + copo(63, 66, AMARELO, -28) + copo(52, 44, AZUL25, -60) + copo(44, 22, VERMELLO, -110) + copo(77, 40, "#8e5bc0", 40)
    f += golpes(70, 66, 13, "#6b4bb0", 4, -110, 10) + liñas("M60 34 q6 4 8 12 M52 16 q8 2 12 10", "#6b4bb0", 2)
    return f


def conto_025_s1_2():
    f = salon25()
    f += avoa25(30, 97, 90, ((10, 70), (16, 82)), ((52, 66), (62, 74)), mira=(1, .6), boca="aberta")
    f += dedo((62, 74), (72, 81), AVOA25["pel"], 4)
    f += copo(82, 86, VERMELLO, 0, 19, 18)
    f += aldara(112, 92, 48, mira=(-1, .8), ollos="grandes", boca="o", man_e=(100, 84), man_d=(128, 84), xiro_cab=-12)
    f += irman(145, 96, 58, cadeira=(145, 88), man_e=(134, 88), man_d=(156, 74), mira=(0, .6))
    f += copo(135, 90, AMARELO, -40, 13, 13)
    return f


def conto_025_s1_3():
    f = salon25()
    f += [rrect(92, 46, 64, 7, 2, f="#b9773f", s=LIÑA, sw=1.8), rrect(96, 53, 6, 40, 1, f="#96602f", s=LIÑA, sw=1.5), rrect(146, 53, 6, 40, 1, f="#96602f", s=LIÑA, sw=1.5)]
    f += irman(20, 95, 68, cadeira=(20, 80), man_e=(6, 76), man_d=(42, 70), mira=(1, .5), boca="aberta")
    f += dedo((42, 70), (49, 73), IRMAN25["pel"], 3.8)
    f += aldara(66, 94, 44, pose="gatea", mira=(1, .4), ollos="grandes", boca="aberta")
    f += copo(112, 84, AZUL25, 0, 18, 18) + lua_icona(136, 94, 38, ollos="abertos", cabeza=-8)
    return f


def conto_025_s1_4():
    f = salon25()
    f += avoa25(136, 97, 84, ((118, 72), (130, 62)), ((156, 72), (140, 62)), mira=(-1, .2), boca="aberta", ollos="risa")
    f += liñas("M128 52 l-4 -5 M142 52 l4 -5", "#e2a03c", 2)
    f += irman(104, 96, 62, cadeira=(104, 86), man_e=(87, 83), man_d=(116, 82), mira=(-1, .3), boca="sorriso")
    f += copo(74, 85, VERMELLO, 0, 20, 18) + copo(74, 67, AMARELO, 0, 18, 18) + copo(74, 49, AZUL25, 0, 16, 18)
    f += mh((86, 83), IRMAN25["pel"], 4)
    f += aldara(38, 95, 52, pose="de_pe", mira=(1, -.3), boca="aberta", ollos="grandes", man_d=(66, 50), man_e=(20, 74), braco=1.5)
    f += mh((66, 50), ALDARA["pel"], 4.2)
    return f


def conto_025_s1_5():
    f = salon25() + sofa(40, 34, 76, 44, "#5aa5c0")
    f += adulta(AVOA25, 78, 96, 90, ((58, 60), (52, 70)), ((98, 60), (104, 70)), cadeira=(78, 70), sin_pernas=True, boca="aberta", ollos="risa", mira=(0, .4))
    for l, c in ((-1, AZUL25), (1, VERMELLO)):
        f += tubiño(f"M{78+l*7} 70 L{78+l*22} 76", AVOA25["falda"], 13) + tubiño(f"M{78+l*21} 76 L{78+l*22} 80", AVOA25["pel"], 9)
        f += [ruta(f"M{78+l*16} 76 L{78+l*29} 76 C{78+l*36} 82 {78+l*34} 98 {78+l*24} 98 C{78+l*13} 98 {78+l*11} 84 {78+l*16} 76 Z", f=c, s=LIÑA, sw=2),
              ruta(f"M{78+l*17} 81 L{78+l*31} 81", s="#ffffff", sw=1.8)]
    f += aldara(24, 94, 46, mira=(1, .2), boca="aberta", ollos="risa", man_d=(44, 82), man_e=(10, 82))
    f += dedo((44, 82), (52, 85), ALDARA["pel"], 3.8)
    f += irman(138, 96, 66, man_e=(132, 54), man_d=(144, 55), ollos="risa", mira=(-1, .4))
    f += mh((133, 53), IRMAN25["pel"], 4.2) + mh((141, 54), IRMAN25["pel"], 4.2)
    return f


# ============================================================ 026 · Duarte
DUARTE = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#6b3f1c", roupa="#fbfaf7", perna="#8fb4ee", pe="#f6c39a", babeiro="#4fae5c")
PAI_DU = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#5b3418", roupa="#2f6fc4", pantalon="#4b5563", zapatos="#3b2a20")
PURE, COLLER = "#ffe36e", "#ee8a2b"


def cocina26():
    f = cuarto("#dff0e8", "#c98f66", "#8a5a34", y=72)
    for x in range(0, 161, 20):
        f.append(ruta(f"M{x} 30 L{x} 58", s="#b9ddd0", sw=1))
    f += [ruta("M0 30 L160 30 M0 44 L160 44 M0 58 L160 58", s="#b9ddd0", sw=1)] + xanela(4, 6, 28, 22)
    return f


def trona(x):
    return [rrect(x - 20, 40, 40, 38, 6, f="#e0a53c", s=LIÑA, sw=1.8), rrect(x - 22, 76, 5, 24, 1, f="#c98f30", s=LIÑA, sw=1.4),
            rrect(x + 17, 76, 5, 24, 1, f="#c98f30", s=LIÑA, sw=1.4)]


def bandexa(x, w=66):
    return [rrect(x - w / 2, 74, w, 8, 3, f="#fbf4e1", s=LIÑA, sw=1.8)]


def duarte(x, boca="sorriso", ollos="abertos", mira=(0, 0), man_e=None, man_d=None, **kw):
    f = []
    for l in (-1, 1):
        f += tubiño(f"M{x+l*7} 78 L{x+l*9} 90", DUARTE["perna"], 8) + [elipse(x + l * 10, 92, 5.4, 4.4, f=DUARTE["pel"], s=LIÑA, sw=1.6)]
    return f + nb(DUARTE, x, 80, 52, boca=boca, ollos=ollos, mira=mira, man_e=man_e or (x - 18, 74), man_d=man_d or (x + 18, 74), sin_pernas=True, **kw)


def coller(a, b, pure=True):
    """A culler laranxa: o mango sae de a, o coco está en b."""
    f = tubiño(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", COLLER, 3.6) + [elipse(b[0], b[1], 5.6, 4.6, f=COLLER, s=LIÑA, sw=1.5)]
    if pure:
        f.append(elipse(b[0], b[1] - 2, 4.4, 3, f=PURE, s=LIÑA, sw=1))
    return f


def cunca(x, y, cheo=True):
    f = []
    if cheo:
        f += [elipse(x, y - 1, 11, 4, f=PURE, s=LIÑA, sw=1.3), elipse(x - 4, y - 3, 4, 3, f=PURE)]
    return f + [ruta(f"M{x-13} {y} L{x+13} {y} C{x+11} {y+12} {x-11} {y+12} {x-13} {y} Z", f="#e2574c", s=LIÑA, sw=1.8)]


def mancha(x, y, r=3.6):
    return [elipse(x, y, r, r * .75, f=PURE, s="#c9a227", sw=.9), elipse(x + r * .8, y + r * .5, r * .4, r * .35, f=PURE, s="#c9a227", sw=.7)]


def pai_du(x, chan=98, alto=94, ba=None, bd=None, **kw):
    kw.setdefault("cadeira", (x, 74))
    kw.setdefault("pe_e", (x - 10, 96))
    kw.setdefault("pe_d", (x + 12, 96))
    return adulta(PAI_DU, x, chan, alto, ba, bd, **kw)


def conto_026_s2_1():
    f = cocina26() + trona(54)
    f += pai_du(122, ba=((98, 60), (92, 58)), bd=((142, 62), (134, 72)), mira=(-1, .2), boca="o")
    f += duarte(54, boca="recta", mira=(1, .2), man_d=(76, 58), braco=1.25)
    f += bandexa(54) + coller((94, 58), (78, 48)) + mh((93, 58), PAI_DU["pel"]) + mh((76, 58), DUARTE["pel"])
    f += cunca(86, 76)
    return f


def conto_026_s2_2():
    f = cocina26() + trona(60)
    f += pai_du(124, ba=((102, 66), (100, 74)), bd=((146, 66), (140, 76)), mira=(-1, .2), boca="sorriso")
    f += [rrect(90, 74, 66, 6, 2, f="#b9773f", s=LIÑA, sw=1.5), rrect(148, 80, 5, 20, 1, f="#96602f", s=LIÑA, sw=1.3)]
    f += mh((101, 73), PAI_DU["pel"]) + mh((139, 73), PAI_DU["pel"])
    f += duarte(60, boca="aberta", ollos="grandes", mira=(1, 0), man_d=(86, 62), braco=1.3)
    f += bandexa(60) + mancha(73, 52, 5) + coller((88, 63), (77, 55)) + mh((86, 62), DUARTE["pel"])
    f += cunca(122, 66)
    return f


def conto_026_s2_3():
    f = cocina26() + trona(58)
    f += pai_du(118, ba=((96, 62), (98, 46)), bd=((142, 62), (140, 46)), mira=(-1, .2), boca="aberta", ollos="risa")
    for x in (98, 140):
        f += tubiño(f"M{x} 45 L{x} 36", PAI_DU["pel"], 4.4) + [elipse(x, 46, 6, 5.4, f=PAI_DU["pel"], s=LIÑA, sw=1.6)]
    f += duarte(58, boca="o", ollos="grandes", man_d=(80, 62), braco=1.1)
    f += coller((82, 63), (60, 54), False) + mh((80, 62), DUARTE["pel"])
    f += bandexa(58) + cunca(38, 70)
    f += lua_icona(142, 99, 32, ollos="abertos", cabeza=-8)
    f += golpes(58, 22, 20, "#e2a03c", 5, -160, -20)
    return f


def conto_026_s2_4():
    f = cocina26() + trona(58)
    f += pai_du(124, ba=((104, 66), (104, 74)), bd=((146, 66), (142, 74)), mira=(-1, .2), boca="aberta", ollos="risa")
    f += duarte(58, boca="aberta", ollos="risa", man_e=(34, 70), man_d=(84, 66), braco=1.2)
    f += mancha(58, 49, 3.4) + mancha(46, 53, 5) + mancha(70, 53, 4.4)
    f += bandexa(58, 70) + coller((82, 66), (94, 73)) + mh((84, 66), DUARTE["pel"]) + mancha(34, 69, 4) + mancha(85, 66, 3)
    f += cunca(134, 84, False) + [rrect(112, 94, 46, 5, 2, f="#b9773f", s=LIÑA, sw=1.3)] + mancha(132, 84, 2.6)
    f += golpes(94, 72, 10, "#e2574c", 4, -110, 10) + golpes(22, 74, 6, "#e2574c", 3, 150, 220)
    return f


def conto_026_s2_5():
    f = cocina26() + trona(44)
    f += duarte(44, boca="aberta", ollos="risa", mira=(1, 0), man_d=(68, 62), braco=1.25)
    f += bandexa(44, 60) + cunca(28, 70)
    f += pai_du(118, 98, 112, ((98, 76), (96, 84)), ((142, 76), (140, 84)), cadeira=(120, 84), inclina=-8, pe_e=(102, 96), pe_d=(144, 96), ollos="ningun", boca="aberta", mira=(-1, .1))
    e = 112 / 130
    cx, cy = 112, 84 - 60 * e
    for l in (-1, 1):
        ex = cx - 4 + l * 6.4
        f += [elipse(ex, cy, 4.6, 5.2, f="#ffffff", s=LIÑA, sw=1.2), elipse(ex - l * 2, cy + 1.4, 2.3, 2.6, f=NEGRO)]
    nariz = (cx - 5, cy + 6)
    f += coller((69, 62), (nariz[0] - 3, nariz[1]), False) + mh((68, 62), DUARTE["pel"])
    f += mancha(nariz[0], nariz[1], 5)
    f += golpes(nariz[0], nariz[1] - 6, 20, "#e2574c", 2, -175, -150)
    return f


# ============================================================ 027 · Xandre
XANDRE = dict(pel="#f9d0ae", pelo="curto", cor_pelo="#b98a4e", roupa="#fbfaf7", raias="#e2362c", perna="#3c5a80", pe="#7a4a24")


def aula27():
    f = cuarto("#e3f0d6", "#d9a56b", "#a8703c", y=60) + xanela(8, 8, 30, 24)
    return f + [ruta(f"M0 {y} L160 {y}", s="#b67f48", sw=1) for y in (72, 84, 96)]


def pelota(x, y, r=14):
    return [elipse(x, y, r, r, f="#ffd23f", s=LIÑA, sw=1.9), ruta(f"M{x-r} {y} Q{x} {y+r*.7} {x+r} {y}", s="#ee8a2b", sw=r * .2),
            elipse(x - r * .35, y - r * .45, r * .2, r * .16, f="#fff7cc")]


def xandre(x, chan=94, alto=48, **kw):
    return nb(XANDRE, x, chan, alto, **kw)


def carme27(x, ba, bd, alto=92, **kw):
    return adulta(CARME, x, 98, alto, ba, bd, **sentada_chan(x, 98, alto, **kw))


def conto_027_s3_1():
    f = aula27()
    f += [rrect(100, 20, 58, 7, 1, f="#b9773f", s=LIÑA, sw=1.6), rrect(100, 40, 58, 7, 1, f="#b9773f", s=LIÑA, sw=1.6), rrect(100, 20, 6, 60, 1, f="#96602f", s=LIÑA, sw=1.5),
          rrect(152, 20, 6, 60, 1, f="#96602f", s=LIÑA, sw=1.5), rrect(110, 28, 7, 12, 1, f="#e2574c", s=LIÑA, sw=1), rrect(118, 30, 7, 10, 1, f="#3f9a5e", s=LIÑA, sw=1),
          elipse(140, 34, 7, 6, f="#8e5bc0", s=LIÑA, sw=1.2)]
    f += pelota(130, 68, 11)
    f += xandre(36, 94, 52, mira=(1, -.2), boca="o", ollos="grandes", man_d=(64, 76), man_e=(16, 84), braco=1.2)
    f += liñas("M100 68 l14 0 M96 76 l18 -1 M104 61 l10 0", "#6b4bb0", 2.2)
    f += liñas("M68 84 q8 -10 16 -1 M88 82 q6 -8 12 -1", "#6b4bb0", 1.8)
    return f


def conto_027_s3_2():
    f = aula27()
    f += carme27(122, ((100, 66), (100, 74)), ((146, 68), (142, 76)), mira=(-1, .6), boca="aberta")
    f += man_aberta(99, 74, .26, CARME["pel"]) + man_aberta(143, 76, .26, CARME["pel"])
    f += xandre(32, 94, 50, mira=(1, .4), boca="aberta", man_d=(54, 78), man_e=(48, 70), braco=1.2)
    f += pelota(67, 78, 13) + mh((55, 78), XANDRE["pel"], 4) + mh((57, 70), XANDRE["pel"], 4)
    f += liñas("M82 72 l9 0 M83 82 l11 0", "#6b4bb0", 2.2)
    return f


def conto_027_s3_3():
    f = aula27()
    f += carme27(130, ((110, 66), (102, 68)), ((150, 74), (146, 84)), mira=(-1, .5), boca="aberta", ollos="risa")
    f += man_aberta(101, 68, .24, CARME["pel"])
    f += xandre(40, 94, 54, mira=(1, .3), boca="o", ollos="grandes", man_e=(34, 72), man_d=(70, 66), braco=1.2)
    f += pelota(63, 78, 13) + mh((53, 72), XANDRE["pel"], 4.4) + mh((71, 68), XANDRE["pel"], 4.4)
    f += liñas("M80 72 l11 0 M78 80 l14 0 M80 88 l10 0", "#6b4bb0", 2.2)
    return f


def conto_027_s3_4():
    f = aula27()
    f += carme27(132, ((114, 68), (116, 80)), ((152, 68), (148, 80)), mira=(-1, .5), boca="aberta", ollos="risa")
    f += xandre(30, 94, 52, boca="aberta", ollos="risa", man_e=(27, 70), man_d=(35, 70))
    f += man_aberta(25, 69, .24, XANDRE["pel"]) + man_aberta(37, 69, .24, XANDRE["pel"]) + liñas("M17 60 l-4 -4 M45 60 l4 -4 M31 58 l0 -5", "#e2a03c", 2)
    f += lua_icona(80, 72, 34, ollos="abertos", cabeza=8) + pelota(80, 84, 11)
    f += frecha("M62 94 L96 94", [(102, 94), (95, 90), (95, 98)], "#6b4bb0", 2.4) + frecha("M98 72 L68 72", [(61, 72), (69, 68), (69, 76)], "#6b4bb0", 2.4)
    return f


def conto_027_s3_5():
    f = aula27()
    f += [rrect(14, 78, 120, 18, 8, f="#4a8fd0", s=LIÑA, sw=1.8), ruta("M20 90 L128 90", s="#2f6fae", sw=1.6)]
    f += adulta(CARME, 72, 98, 96, ((44, 62), (48, 76)), ((104, 62), (100, 76)), cadeira=(72, 66), sin_pernas=True, mira=(0, .6), boca="aberta", ollos="risa")
    f += xandre(74, 92, 56, pose="tumbado", boca="aberta", ollos="risa")
    f += mh((50, 76), CARME["pel"], 4.8) + mh((98, 77), CARME["pel"], 4.8)
    f += pelota(146, 86, 11)
    f += frecha("M28 60 C14 66 14 78 24 82", [(29, 85), (21, 85), (25, 78)], "#6b4bb0", 2.4) + frecha("M118 82 C130 76 128 62 116 58", [(111, 56), (119, 54), (117, 62)], "#6b4bb0", 2.4)
    return f


# ============================================================ 028 · Mariña
MARINA = dict(pel="#f9d0ae", pelo="curto", cor_pelo="#f2c94c", roupa="#f48fb1", perna="#f48fb1", pe="#f9d0ae")
AVOA28 = dict(tipo="adulta", pel="#eeb58d", pelo="mono", cor_pelo="#1f1a1a", roupa="#3f9a5e", pantalon="#6b5b95", zapatos="#5a3a2a")


def cocina28():
    f = cuarto("#fff2c4", "#c98f66", "#8a5a34", y=72)
    for x in range(0, 161, 18):
        f.append(ruta(f"M{x} 34 L{x} 72", s="#f0d488", sw=1))
    f.append(ruta("M0 34 L160 34 M0 52 L160 52", s="#f0d488", sw=1))
    return f


def froiteiro(x, y):
    f = [elipse(x - 7, y - 4, 6, 6, f="#ee8a2b", s=LIÑA, sw=1.3), elipse(x + 7, y - 4, 6, 6, f="#3f9a5e", s=LIÑA, sw=1.3), elipse(x, y - 8, 6, 6, f="#e2362c", s=LIÑA, sw=1.3)]
    return f + [ruta(f"M{x-17} {y-3} L{x+17} {y-3} C{x+13} {y+8} {x-13} {y+8} {x-17} {y-3} Z", f="#5aa5c0", s=LIÑA, sw=1.7),
                rrect(x - 20, y + 6, 40, 4, 1, f="#b9773f", s=LIÑA, sw=1.3)]


def mechas(cx, cy, e):
    R = 17 * e
    return liñas(f"M{cx-R*.5} {cy-R*.9} Q{cx-R*.82} {cy-R*.62} {cx-R*.9} {cy-R*.22} M{cx+R*.18} {cy-R*.96} Q{cx+R*.62} {cy-R*.8} {cx+R*.82} {cy-R*.38} "
                 f"M{cx-R*.2} {cy-R*1.56} Q{cx} {cy-R*1.3} {cx+R*.28} {cy-R*1.28}", "#f4f1ea", 2 * e)


def engurras(cx, cy, R, cor="#b0673f"):
    """A cara engurrada: ollos apertados (> <), nariz e fronte con engurras."""
    f = []
    for l in (-1, 1):
        x = cx + l * R * .4
        f += liñas(f"M{x+l*R*.2} {cy-R*.18} L{x-l*R*.14} {cy+R*.02} L{x+l*R*.2} {cy+R*.18}", NEGRO, max(1.6, R * .11))
        f += liñas(f"M{x+l*R*.24} {cy-R*.4} L{x-l*R*.18} {cy-R*.22}", LIÑA, max(1.2, R * .08))
    return f + liñas(f"M{cx-R*.14} {cy+R*.08} l{R*.09} {R*.1} M{cx+R*.14} {cy+R*.08} l{-R*.09} {R*.1} M{cx-R*.08} {cy-R*.38} l0 {R*.16} M{cx+R*.08} {cy-R*.38} l0 {R*.16}", cor, max(1, R * .07))


def boca_frunce(cx, cy, R):
    y = cy + R * .54
    return [elipse(cx, y, R * .17, R * .14, f="#d96b70", s=LIÑA, sw=1.2)] + liñas(f"M{cx-R*.26} {y-R*.12} l{R*.08} {R*.07} M{cx+R*.26} {y-R*.12} l{-R*.08} {R*.07}", "#b0673f", 1)


def gallo(x, y, t=1.0, xiro=0):
    """Un gallo de laranxa."""
    f = [ruta("M-12 -3 C-10 12 10 12 12 -3 C4 0 -4 0 -12 -3 Z", f="#ee8a2b", s=LIÑA, sw=1.7),
         ruta("M-9 -1 C-7 7 7 7 9 -1 C3 1 -3 1 -9 -1 Z", f="#ffb45e"), ruta("M0 1 L0 6 M-4 1 L-5 4 M4 1 L5 4", s="#fde3bd", sw=1)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def pexego(x, y, t=1.0, xiro=0):
    """Un anaco brando de pexego."""
    f = [ruta("M-9 -2 C-10 9 8 11 10 -1 C5 -6 -4 -7 -9 -2 Z", f="#ffc45c", s=LIÑA, sw=1.6), ruta("M-5 -3 C-3 2 3 2 6 -3", s="#e2574c", sw=2)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def limon(x, y, t=1.0):
    f = [elipse(0, 0, 10, 10, f="#ffe23f", s=LIÑA, sw=1.6), elipse(0, 0, 7.4, 7.4, f="#fff7b0"), ruta("M0 -7 L0 7 M-6 -3.6 L6 3.6 M-6 3.6 L6 -3.6", s="#e8cf3a", sw=1.2)]
    return poner(f, e=t, dx=x, dy=y)


def marina(x, **kw):
    """Mariña na trona: a cabeza queda en (x, 80 - 38.6), de raio 16.5."""
    f = []
    for l in (-1, 1):
        f += tubiño(f"M{x+l*7} 78 L{x+l*9} 90", MARINA["perna"], 8) + [elipse(x + l * 10, 92, 5.4, 4.4, f=MARINA["pel"], s=LIÑA, sw=1.6)]
    kw.setdefault("man_e", (x - 18, 74))
    kw.setdefault("man_d", (x + 18, 74))
    return f + nb(MARINA, x, 80, 52, sin_pernas=True, **kw)


CY, RB = 80 - 49 * 52 / 66, 21 * 52 / 66


def avoa28(x, ba=None, bd=None, chan=98, alto=100, torcidas=None, **kw):
    kw.setdefault("cadeira", (x, 74))
    kw.setdefault("pe_e", (x - 11, 96))
    kw.setdefault("pe_d", (x + 12, 96))
    e = alto / 130
    cx, cy = kw["cadeira"][0] + kw.get("inclina", 0), kw["cadeira"][1] - 60 * e
    f = adulta(AVOA28, x, chan, alto, ba, bd, **kw) + mechas(cx, cy, e)
    return f


def lentes28(cx, cy, e, xiro):
    R = 17 * e
    f = [elipse(cx + l * R * .42, cy + R * .02, R * .34, R * .32, s="#8a5a2b", sw=1.8) for l in (-1, 1)]
    f += liñas(f"M{cx-R*.08} {cy} L{cx+R*.08} {cy}", "#8a5a2b", 1.8)
    return xiro_formas(f, xiro, cx, cy)


AY, AE = 74 - 60 * 100 / 130, 100 / 130


def conto_028_s4_1():
    f = cocina28() + froiteiro(148, 24) + trona(56)
    f += avoa28(122, ((100, 62), (104, 72)), ((142, 62), (140, 72)), mira=(-1, .2), boca="o", ollos="grandes") + lentes28(122 - 1.6, AY, AE, 0)
    f += marina(56, ollos="pechados", boca="o", man_e=(40, 62), man_d=(72, 62))
    f += engurras(56, CY, RB)
    f += bandexa(56) + gallo(56, CY + RB * .84, 1.15) + mh((43, CY + RB * .8), MARINA["pel"]) + mh((69, CY + RB * .8), MARINA["pel"])
    f += liñas("M28 24 l-6 -4 M26 38 l-8 0 M84 24 l6 -4", "#ee8a2b", 2.2)
    return f


def conto_028_s4_2():
    f = cocina28() + trona(44)
    f += marina(44, ollos="pechados", boca="o", mira=(1, 0)) + engurras(44, CY, RB) + boca_frunce(44, CY, RB)
    f += avoa28(112, ((92, 72), (90, 80)), ((136, 70), (132, 80)), alto=112, chan=100, cadeira=(112, 82), inclina=-6, ollos="pechados", boca="o",
                pe_e=(98, 96), pe_d=(134, 96))
    ey = 82 - 60 * 112 / 130
    f += engurras(106, ey, 17 * 112 / 130) + boca_frunce(106, ey, 17 * 112 / 130)
    f += bandexa(44, 66) + gallo(62, 72, .9) + froiteiro(148, 24)
    f += liñas("M68 20 q6 -5 12 0 M70 13 q4 -3 8 0", "#e2a03c", 2)
    return f


def conto_028_s4_3():
    f = cocina28() + trona(60)
    f += avoa28(126, ((106, 66), (108, 74)), ((148, 66), (144, 74)), mira=(-1, .2), boca="aberta", ollos="risa") + lentes28(126 - 1.6, AY, AE, 0)
    f += marina(60, ollos="grandes", boca="aberta", man_d=(82, 60), braco=1.15)
    f += bandexa(60) + pexego(86, 58, 1.1, -10) + mh((81, 61), MARINA["pel"])
    f += [rrect(4, 66, 26, 5, 1, f="#b9773f", s=LIÑA, sw=1.4), rrect(6, 71, 4, 25, 1, f="#96602f", s=LIÑA, sw=1.2), rrect(24, 71, 4, 25, 1, f="#96602f", s=LIÑA, sw=1.2)]
    f += lua_icona(17, 68, 38, ollos="contentos", boca="aberta") + golpes(60, 20, 22, "#e2a03c", 5, -160, -20)
    return f


def conto_028_s4_4():
    f = cocina28() + trona(44)
    f += avoa28(118, ((96, 58), (84, 48)), ((144, 66), (96, 72)), mira=(-1, .3), boca="sorriso") + lentes28(118 - 1.6, AY, AE, 0)
    f += marina(44, ollos="grandes", boca="aberta", mira=(1, .8), man_d=(80, 70), braco=1.5)
    f += bandexa(44, 60)
    f += gallo(82, 40, .95) + mh((83, 47), AVOA28["pel"]) + pexego(89, 73, 1.1) + mh((98, 73), AVOA28["pel"])
    f += mh((80, 70), MARINA["pel"]) + liñas("M60 88 l14 -4 M58 95 l18 -5", "#6b4bb0", 2.2)
    return f


def conto_028_s4_5():
    f = cocina28() + trona(46)
    f += avoa28(112, ((94, 74), (92, 80)), ((142, 66), (136, 58)), alto=112, chan=100, cadeira=(112, 82), inclina=-6, ollos="pechados", boca="o",
                pe_e=(98, 96), pe_d=(134, 96))
    e = 112 / 130
    ex, ey, R = 106, 82 - 60 * e, 17 * e
    f += engurras(ex, ey, R) + lentes28(ex, ey + 2, e, 18)
    f += limon(137, 51, 1.05) + mh((135, 60), AVOA28["pel"], 5)
    f += marina(46, ollos="abertos", boca="recta", mira=(1, -.3), man_d=(80, 42), braco=1.6, brazos="arriba")
    f += bandexa(46, 62) + pexego(ex - 13, ey + R * .62, 1.05, -15) + mh((80, 43), MARINA["pel"], 4.6)
    return f


_NOTAS = {
    "022_s2": ("Carme sostén a Tomé quieto no puf.", "Tomé vai cara a diante e o puf tamén.", "Tomé a un lado e ao outro.",
               "Tomé empurra só e Carme ensina as mans.", "Carme afúndese no puf."),
    "023_s3": ("Cae a manta da cabana.", "O osiño non aparece no sofá.", "Hai un vulto debaixo da manta.",
               "Luz levanta a manta e está o osiño.", "Papá leva a cabana e o osiño na cabeza."),
    "024_s4": ("Paulo bota no tambor e tapan as orellas.", "Carme toca cun dedo.", "Paulo toca cun dedo.",
               "Tocan todos o tambor.", "Carme fai pii coa boca cando Paulo lle toca o nariz."),
    "025_s1": ("O irmán tira a torre.", "A avoa sinala o vaso vermello.", "O irmán sinala o vaso azul.",
               "O vaso azul queda arriba.", "A avoa ten un calcetín de cada cor."),
    "026_s2": ("Duarte pecha a boca e pide a culler.", "A culler vai á meixela.", "Duarte mete a culler na boca.",
               "Duarte ri cheo de plátano.", "Duarte dálle a papá no nariz."),
    "027_s3": ("A pelota vaise lonxe.", "Xandre empurra a pelota cara á mestra.", "A pelota volve a Xandre.",
               "Xandre dá palmas e a pelota vai e vén.", "Xandre roda como unha pelota."),
    "028_s4": ("Mariña engurra a cara coa laranxa.", "A avoa engurra a cara como ela.", "Mariña sorrí co pexego.",
               "Mariña escolle o pexego.", "Mariña dálle pexego á avoa."),
}
ESCENAS = {f"conto_{c}_{i}": (globals()[f"conto_{c}_{i}"], n) for c, notas in _NOTAS.items() for i, n in enumerate(notas, 1)}
