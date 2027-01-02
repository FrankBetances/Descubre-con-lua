#!/usr/bin/env python3
"""Láminas de los cuentos 081 a 088 (3-4 años)."""
from draw_contos_refeitos import *  # noqa: F401,F403

# ------------------------------------------------------------ personas
BRAIS = dict(pel="#f6c39a", pelo="punta", cor_pelo="#6b3f1c", roupa="#4fae5c", pantalon="#3c6fb0", zapatos="#7a4a24")
LEO = dict(pel="#e9ad84", pelo="curto", cor_pelo="#241712", roupa="#d8342c", pantalon="#4b5563", zapatos="#2f4a7a", lentes=True)
NOA = dict(pel="#f4c49c", pelo="monos", cor_pelo="#1f1a1a", roupa="#ffd12e", vestido=True, zapatos="#d8342c")
UXIA = dict(pel="#f7c9a4", pelo="coletas", cor_pelo="#f2c94c", roupa="#3c7fd0", vestido=True, zapatos="#d8342c", lazo="#d8342c")
ANTON = dict(pel="#e9ad84", pelo="curto", cor_pelo="#1f1a1a", roupa="#ee8a2b", pantalon="#3c5a80", zapatos="#3b2a20")
IRIA = dict(pel="#f4c49c", pelo="melena", cor_pelo="#7a4a24", roupa="#3f9a5e", pantalon="#6b7280", zapatos="#7a4a24")
MARTIÑO = dict(pel="#f6c39a", pelo="curto", cor_pelo="#7a4a24", roupa="#2f6fc4", pantalon="#9ca3af", zapatos="#d8342c")
SABELA = dict(pel="#d99a6c", pelo="trenzas", cor_pelo="#1f1a1a", roupa="#ee8a2b", vestido=True, zapatos="#5a3a2a", lazo="#57b38a")
OLIVIA = dict(pel="#f7c9a4", pelo="curto", cor_pelo="#f2c94c", roupa="#fff3e0", pantalon="#ee7fae", peto="#ee7fae", zapatos="#8a4a7a")
NICO = dict(pel="#b9805a", pelo="rizos", cor_pelo="#1f1a1a", roupa="#ffcf3f", pantalon="#3f8a4a", zapatos="#3b2a20")


def _e(alto):
    return alto / 92.0


def hombro(x, chan_y, alto, lado, hy=None, inclina=0):
    e = _e(alto)
    hy = chan_y - 24 * e if hy is None else hy
    return (x + inclina * 1 + lado * 8.7 * e, hy - 30 * e + 5.5 * e)


def neno(asp, x, chan_y, alto=58, **kw):
    return p(asp, x, chan_y, alto, **kw)


def sentado(asp, x, chan_y, alto=58, **kw):
    e = _e(alto)
    kw.setdefault("pe_e", (x - 18 * e, chan_y - 2))
    kw.setdefault("pe_d", (x + 18 * e, chan_y - 2))
    return p(asp, x, chan_y, alto, cadeira=(x, chan_y - 8 * e), **kw)


def estrela_peito(x, chan_y, alto, hy=None, inclina=0):
    e = _e(alto)
    hy = chan_y - 24 * e if hy is None else hy
    return estrela(x + inclina * .6, hy - 13 * e, 7 * e, "#ffd23f")


def pequena(asp, x, y, alto, **kw):
    return persoa(x, y, alto, **dict(asp, **kw))


def busto(x, y, quen, roupa):
    return [ruta(f"M{x-14} {y+17} C{x-12} {y+5} {x+12} {y+5} {x+14} {y+17} Z", f=roupa, s=LIÑA, sw=1.5)] + carina(x, y - 2, 10, quen)


# ============================================================ 081 · Brais
def aula1(y=68):
    return fondo("#fdeecb") + chao(y, "#d9a56b", "#b67f48")


def conto_081_s1_1():
    f = aula1() + porta_aula(28, 92, 40, 72)
    f += alfombra(112, 88, 44, 10, "#9ec7e8", "#5f8fbf")
    f += torre(134, 92, 10, 13, 7, 1.2)
    f += neno(LEO, 111, 94, 58, man_d=(127, 48), man_e=(102, 72), mira=(1, -.6), boca="aberta")
    f += man((127, 48), LEO["pel"], 3)
    f.append(rrect(43, 70, 24, 24, 2, f="#b9773f", s=LIÑA, sw=1.6))
    f += neno(BRAIS, 30, 94, 60, mira=(1, .2), ollos="grandes", boca="sorriso", man_d=(42, 68))
    f += lua_icona(55, 70, 34, brazo_d=20, brazo_e=105, cabeza=-14, boca="aberta")
    return f


def conto_081_s1_2():
    f = aula1(60) + alfombra(82, 84, 70, 14, "#9ec7e8", "#5f8fbf")
    f += torre(142, 88, 7, 12, 7, 1.2)
    f += sentado(LEO, 104, 88, 62, man_e=(86, 69), man_d=(125, 66), mira=(1, -.2), boca="aberta")
    f += sentado(BRAIS, 58, 88, 62, man_d=(79, 70), man_e=(68, 76), inclina=4, mira=(1, -.1), ollos="preocupado", boca="recta")
    f += bloque(82.5, 73, 13, 9, "#f2b92c") + man((77, 70), BRAIS["pel"], 3.2) + man((86.5, 69), LEO["pel"], 3.2)
    f += lua_icona(21, 92, 34, cabeza=14, ollos="abertos") + bloque(124, 95, 11, 7, "#3c8dd9")
    return f


def conto_081_s1_3():
    f = aula1(70) + alfombra(76, 90, 66, 9, "#9ec7e8", "#5f8fbf")
    f += torre(146, 88, 4, 11, 7, 1.2) + sentado(LEO, 125, 86, 48, man_d=(142, 66), man_e=(112, 78), mira=(1, -.2))
    f += bloque(142, 63, 11, 7, "#57b38a") + man((137, 65), LEO["pel"], 2.6)
    f += pensa(28, 24, 20, 20, (56, 42), busto(28, 24, "nai", "#9a6fd4"))
    f += pensa(84, 22, 20, 20, (70, 40), busto(84, 23, "avoa", "#4e9b6a"))
    f += sentado(BRAIS, 60, 93, 60, man_d=(67, 72), mira=(-.3, -1), ollos="pensa", boca="recta")
    f += man((67, 72), BRAIS["pel"], 3)
    f += lua_icona(99, 95, 34, brazo_d=75, ollos="abertos")
    return f


def conto_081_s1_4():
    f = aula1(66) + alfombra(80, 86, 72, 13, "#9ec7e8", "#5f8fbf")
    f += sentado(LEO, 108, 90, 60, man_e=(90, 66), man_d=(126, 66), mira=(-1, -.1), ollos="grandes", boca="o")
    f += bloque(90, 66, 11, 9, "#e2574c") + bloque(126, 66, 11, 9, "#3c8dd9") + man((90, 66), LEO["pel"], 3) + man((126, 66), LEO["pel"], 3)
    f += neno(BRAIS, 48, 94, 62, man_e=(35, 51), mira=(1, 0), boca="recta", cabeza=(-1, 0))
    f += man((35, 50), BRAIS["pel"], 4.4)
    for x, y, c in ((139, 94, "#f2b92c"), (148, 88, "#57b38a"), (70, 95, "#9a6fd4")):
        f += bloque(x, y, 11, 7, c)
    f += golpes(146, 82, 5, "#e2574c", 4, -150, -30) + golpes(70, 86, 5, "#e2574c", 4, -150, -30)
    f += lua_icona(16, 92, 32, brazo_e=165, brazo_d=-165, ollos="pechados")
    return f


def conto_081_s1_5():
    f = aula1() + fiestra(8, 8, 30, 24) + alfombra(82, 88, 68, 11, "#9ec7e8", "#5f8fbf")
    f += torre(146, 90, 8, 12, 7, 1.2)
    f += neno(BRAIS, 60, 94, 62, man_e=(61, 70), man_d=(82, 68), mira=(1, -.1), boca="aberta")
    f += neno(LEO, 105, 94, 62, man_e=(87, 68), mira=(-1, -.1), boca="sorriso")
    f += man((61, 70), BRAIS["pel"], 3.4) + man((84, 68), LEO["pel"], 3.4)
    f += lua_icona(26, 82, 34, pose="salto", brazo_e=130, brazo_d=-130, ollos="contentos") + golpes(26, 88, 7, "#b9773f", 4, 30, 150)
    return f


def conto_081_s1_6():
    f = aula1() + porta_aula(132, 92, 38, 72) + alfombra(68, 90, 56, 9, "#9ec7e8", "#5f8fbf")
    f += mochila(144, 62, .8)
    f += neno(NOA, 132, 93, 56, man_d=(144, 60), man_e=(119, 62), mira=(-1, 0), boca="aberta")
    f += neno(BRAIS, 60, 94, 60, man_d=(79, 62), mira=(1, -.1), boca="aberta")
    f += neno(LEO, 95, 94, 60, man_d=(113, 60), mira=(1, -.1))
    f += lua_icona(24, 93, 36, brazo_d=55, boca="aberta")
    return f


# ============================================================ 082 · Uxía
def aula2(y=64):
    return fondo("#d5eee6") + chao(y, "#d8b184", "#a8825a")


def rosa(x, y, t=1.0):
    return cuncha(x, y, t, "#f49ac1")


def raiada(x, y, t=1.0):
    return cuncha(x, y, t, "#fdf6e3", "#8a5a2b")


def grande(x, y, t=1.0):
    return cuncha(x, y, t * 1.55, "#f2a65a")


def conto_082_s2_1():
    f = aula2() + fiestra(6, 8, 30, 24)
    f += neno(ANTON, 30, 93, 56, mira=(1, .1), boca="o", ollos="grandes")
    f += neno(IRIA, 132, 93, 56, mira=(-1, .1))
    f += neno(UXIA, 80, 93, 64, man_e=(57, 84), man_d=(103, 84), braco=1.35, mira=(0, .8), ollos="risa")
    f += caixa(80, 92, 48, 14, dentro=raiada(65, 80, .55) + grande(80, 82, .84) + rosa(96, 80, .55))
    f += man((57, 84), UXIA["pel"], 3.6) + man((103, 84), UXIA["pel"], 3.6)
    f += lua_icona(115, 96, 28, brazo_d=20, brazo_e=60, cabeza=-14)
    return f


def conto_082_s2_2():
    f = aula2() + mesa(80, 94, 64, 24)
    f += neno(UXIA, 80, 86, 62, man_e=(74, 57), man_d=(88, 56), mira=(0, 1), ollos="grandes", boca="o")
    f += neno(ANTON, 47, 95, 60, man_e=(63, 58), man_d=(68, 61), inclina=5, mira=(1, .6), boca="aberta")
    f += neno(IRIA, 113, 95, 60, man_e=(92, 60), man_d=(97, 57), inclina=-5, mira=(-1, .6), boca="aberta")
    f += caixa(80, 70, 38, 10)
    for q, pel in (((63, 58), ANTON["pel"]), ((70, 63), ANTON["pel"]), ((75, 56), UXIA["pel"]), ((86, 56), UXIA["pel"]), ((91, 63), IRIA["pel"]), ((97, 58), IRIA["pel"])):
        f += man(q, pel, 3.1)
    f += raiada(58, 24, .8) + grande(106, 24, .7) + rosa(130, 64, .9)
    f += frecha("M127 36 Q133 42 131 49", [(131, 52), (127.6, 47), (133.6, 47)])
    f += lua_icona(144, 96, 24, pose="durmida" if False else "sentada", ollos="abertos", brazo_e=150, brazo_d=-150)
    return f


def conto_082_s2_3():
    f = aula2() + fiestra(108, 6, 30, 24)
    f += neno(ANTON, 22, 82, 50, mira=(1, .4)) + neno(IRIA, 49, 82, 50, mira=(1, .4))
    f += mesa(108, 92, 60, 36)
    f += caixa(108, 53, 30, 10, dentro=raiada(100, 44, .7) + grande(112, 45, .55))
    f += rosa(112, 90, 1.15)
    f += sentado(UXIA, 70, 93, 60, man_d=(95, 62), man_e=(60, 84), inclina=6, cabeza=(3, 2), mira=(1, .8), ollos="grandes", boca="aberta")
    f += dedo((95, 62), (95, 54), UXIA["pel"]) + man((95, 63), UXIA["pel"], 3)
    f += lua_icona(145, 95, 30, brazo_e=70, ollos="abertos", cabeza=-8)
    return f


def conto_082_s2_4():
    f = aula2(58) + alfombra(80, 82, 74, 16, "#f3c77a", "#c8913f")
    f += sentado(ANTON, 80, 74, 52, mira=(1, .5), boca="sorriso")
    f += sentado(IRIA, 125, 92, 60, man_e=(104, 74), mira=(-1, .5))
    f += sentado(UXIA, 42, 92, 60, man_d=(64, 60), man_e=(54, 80), mira=(1, .1), ollos="preocupado", boca="recta")
    f += dedo((64, 60), (72, 57), UXIA["pel"])
    f += caixa(82, 91, 30, 13, dentro=raiada(75, 78, .7) + grande(87, 79, .55))
    f += brazo((36.5, 72), (42, 82), (54, 80), UXIA["roupa"], .65, UXIA["pel"])
    f += golpes(55, 80, 6, "#e2574c", 3, -120, -40)
    f += rosa(101, 76, .85) + man((104, 76), IRIA["pel"], 3.2)
    f += lua_icona(147, 74, 26)
    return f


def conto_082_s2_5():
    f = aula2(58) + alfombra(80, 84, 74, 15, "#f3c77a", "#c8913f")
    f += sentado(ANTON, 134, 86, 56, mira=(-1, .2), boca="aberta", ollos="risa")
    f += sentado(UXIA, 40, 93, 66, man_e=(30, 90), man_d=(50, 90), mira=(1, 0), boca="recta", ollos="grandes")
    f += man((30, 91), UXIA["pel"], 4) + man((50, 91), UXIA["pel"], 4)
    f.append(ruta("M25 89 Q24 83 30 82 L50 82 Q56 83 55 89 Q40 94 25 89 Z", f=UXIA["roupa"], s=LIÑA, sw=1.5))
    f += sentado(IRIA, 105, 92, 60, man_e=(85, 73), inclina=-4, mira=(-1, .1))
    f += caixa(78, 93, 28, 13, dentro=grande(80, 81, .75) + raiada(70, 80, .6))
    f += rosa(83, 76, .85) + man((85, 72), IRIA["pel"], 3.2)
    f += lua_icona(11, 88, 28)
    return f


def conto_082_s2_6():
    f = aula2() + fiestra(6, 8, 28, 22)
    f += neno(ANTON, 26, 94, 58, mira=(1, .6), ollos="pechados", boca="aberta")
    f += neno(IRIA, 132, 94, 58, mira=(-1, .6), ollos="pechados", boca="aberta")
    f += brazo((31, 63), (43, 64), (28, 55), ANTON["roupa"], .63, ANTON["pel"]) + dedo((28, 55), (25, 52), ANTON["pel"])
    f += brazo((127, 63), (115, 64), (130, 55), IRIA["roupa"], .63, IRIA["pel"]) + dedo((130, 55), (133, 52), IRIA["pel"])
    f += neno(UXIA, 66, 93, 60, man_e=(50, 86), man_d=(82, 86), braco=1.42, ollos="risa", boca="aberta")
    f += caixa(66, 94, 34, 13, dentro=raiada(56, 82, .65) + grande(68, 83, .55) + rosa(79, 82, .65))
    f += man((49, 87), UXIA["pel"], 3.4) + man((83, 87), UXIA["pel"], 3.4)
    f += lua_icona(103, 85, 34, brazo_e=5, brazo_d=-5, ollos="contentos")
    f += espiña(103, 92, .9)
    return f


# ============================================================ 083 · Martiño
FAMILIA = [(9, 13, 6, "avoa"), (24, 14, 6, "nai"), (41, 13, 6, "pai"), (34, 31, 5, "bebe"), (16, 31, 5.6, "neno")]
TRES = [(8, 12, 5.4, "pai"), (20, 20, 5, "nena"), (32, 12, 5.4, "avoa2")]


def aula3(y=66):
    return fondo("#fbe3e8") + chao(y, "#cfa06c", "#a8703c")


def familia(x, y, t=1.0):
    return foto(x, y, 50 * t, 40 * t, [(dx * t, dy * t, r * t, q) for dx, dy, r, q in FAMILIA])


def tres(x, y, t=1.0):
    return foto(x, y, 40 * t, 30 * t, [(dx * t, dy * t, r * t, q) for dx, dy, r, q in TRES])


def martiño(x, chan_y, alto, **kw):
    f = neno(MARTIÑO, x, chan_y, alto, **kw)
    return f + estrela_peito(x, chan_y, alto, inclina=kw.get("inclina", 0))


def martiño_sentado(x, chan_y, alto, **kw):
    e = _e(alto)
    return sentado(MARTIÑO, x, chan_y, alto, **kw) + estrela_peito(x, chan_y, alto, hy=chan_y - 8 * e, inclina=kw.get("inclina", 0))


def conto_083_s3_1():
    f = aula3() + fiestra(6, 8, 28, 22) + alfombra(80, 90, 66, 9, "#b5d8a8", "#7ba96c")
    f += martiño(66, 94, 62, man_e=(50, 70), man_d=(82, 70), mira=(1, 0), boca="aberta")
    f += familia(44, 58, .88) + man((44, 76), MARTIÑO["pel"], 3.4) + man((88, 76), MARTIÑO["pel"], 3.4)
    f += neno(SABELA, 112, 94, 60, mira=(-1, .4), ollos="grandes", boca="o", inclina=-4)
    f += lua_icona(142, 94, 34, brazo_e=95, brazo_d=-95, boca="aberta")
    return f


def conto_083_s3_2():
    f = aula3() + alfombra(80, 90, 66, 9, "#b5d8a8", "#7ba96c")
    f += martiño(54, 94, 64, man_e=(36, 58), man_d=(77, 63), mira=(1, -.2), ollos="preocupado", boca="aberta")
    e = _e(64)
    for l in (-1, 1):
        f.append(elipse(54.5 + l * 8.4, 51, 3.2, 2.3, f="#ef4444aa"))
    f += familia(73, 56, .62) + man((76, 66), MARTIÑO["pel"], 3.4) + golpes(104, 60, 5, "#a8703c", 3, -60, 40) + golpes(36, 58, 6, "#a8703c", 3, -210, -130)
    f.append(ruta("M60 16 C78 2 104 4 96 18 C88 30 66 22 76 10 C88 0 108 20 88 24 C70 28 62 8 84 12 C100 14 92 26 80 20 C72 16 84 6 90 14", s="#6b4bb0", sw=2))
    f.append(ruta("M70 27 L64 32", s="#6b4bb0", sw=2))
    f += neno(SABELA, 125, 94, 60, mira=(-1, -.3), ollos="pensa", boca="recta", cabeza=(4, 2))
    f += lua_icona(149, 95, 28, brazo_d=-160, ollos="pechados")
    return f


def conto_083_s3_3():
    f = aula3(60) + alfombra(80, 86, 74, 14, "#b5d8a8", "#7ba96c")
    f += martiño_sentado(38, 91, 62, man_d=(58, 58), man_e=(28, 82), mira=(1, -.1), inclina=4, boca="o")
    f += familia(60, 35, 1.2)
    f += man((58, 58), MARTIÑO["pel"], 3.4) + dedo((58, 58), (67.5, 55.5), MARTIÑO["pel"], 3.4)
    f += sentado(SABELA, 137, 91, 58, mira=(-1, -.3), boca="sorriso")
    f += lua_icona(108, 97, 22)
    return f


def conta(x, y, n):
    """A marca de contar: de un a catro puntos nunha etiqueta clara."""
    pos = {1: [(0, 0)], 2: [(-2.4, 0), (2.4, 0)], 3: [(-3.6, 0), (0, 0), (3.6, 0)], 4: [(-2.3, -2.3), (2.3, -2.3), (-2.3, 2.3), (2.3, 2.3)]}[n]
    f = [elipse(x, y, 6.6, 5.4, f="#ffffff", s="#6b4bb0", sw=1.2)]
    return f + [elipse(x + dx, y + dy, 1.5, 1.5, f="#4c2f8f") for dx, dy in pos]


def conto_083_s3_4():
    f = aula3(72) + familia(28, 5, 1.9)
    for x, y, n in ((36, 15, 1), (73.6, 13.5, 2), (106, 14, 3), (110, 56, 4)):
        f += conta(x, y, n)
    f += martiño(141, 98, 66, man_e=(107, 70), braco=1.65, mira=(-1, -.1), boca="sorriso", inclina=-5)
    f += dedo((107, 70), (99, 68.5), MARTIÑO["pel"], 3.6)
    f += neno(SABELA, 19, 98, 56, man_d=(33, 66), man_e=(12, 72), mira=(1, -.1), boca="aberta")
    f += man_aberta(34, 63, .24, SABELA["pel"], 4)
    f += lua_icona(58, 99, 26, brazo_e=-55, brazo_d=55, ollos="pechados") + golpes(58, 88, 12, "#a8703c", 2, -185, -165) + golpes(58, 88, 12, "#a8703c", 2, -15, 5)
    return f


def conto_083_s3_5():
    f = aula3(64) + fiestra(66, 6, 28, 22)
    f += martiño(20, 95, 62, man_d=(45, 66), braco=1.3, mira=(1, -.1), boca="aberta", ollos="risa")
    f += neno(SABELA, 143, 95, 60, man_e=(120, 57), braco=1.35, mira=(-1, -.1), boca="aberta")
    f += familia(40, 38, .96) + tres(91, 41, .85)
    f += man((44, 67), MARTIÑO["pel"], 3.4) + dedo((44, 67), (52.5, 71.5), MARTIÑO["pel"], 3.2)
    f += man((121, 57), SABELA["pel"], 3.4) + dedo((121, 57), (114, 55), SABELA["pel"], 3.2)
    f += lua_icona(80, 99, 26)
    return f


def conto_083_s3_6():
    f = aula3(70) + alfombra(80, 90, 72, 10, "#b5d8a8", "#7ba96c")
    f += torre(64, 78, 5, 17, 8.4) + torre(101, 78, 3, 17, 8.4, desde=2)
    f += lua_icona(64, 37, 33, brazo_e=10, brazo_d=120, ollos="pechados", boca="aberta")
    f += familia(51, 77, .52) + tres(89, 79, .6)
    f += martiño(24, 94, 62, man_d=(42, 58), mira=(1, -.2), ollos="risa", boca="aberta")
    f += neno(SABELA, 137, 94, 60, man_e=(119, 66), mira=(-1, -.2), ollos="risa", boca="aberta")
    return f


# ============================================================ 084 · Olivia
def gata_dentro(x):
    return lua_icona(x, 76, 36, brazo_e=10, brazo_d=-150, ollos="contentos", boca="aberta")

def xogos(y=66):
    return fondo("#e6e0f8") + chao(y, "#c9a27a", "#9c744e")


def olivia(x, chan_y, alto=60, **kw):
    return neno(OLIVIA, x, chan_y, alto, **kw)


def conto_084_s4_1():
    f = xogos() + fiestra(8, 8, 30, 24) + alfombra(80, 90, 70, 10, "#f3a6a0", "#c8645c")
    f += sentado(NICO, 140, 74, 44, man_e=(126, 70), mira=(-1, .8)) + bloque(124, 74, 9, 6, "#3c8dd9") + bloque(150, 80, 9, 6, "#57b38a") + bloque(136, 81, 9, 6, "#f2b92c")
    f += carrito(104, 95, 36, asa=-1)
    f += olivia(58, 95, 62, man_e=(45, 69), man_d=(86, 64), mira=(-.8, .1), ollos="pechados", boca="o", braco=1.15, cabeza=(-2, 1))
    f += boneca(39, 74, 1.2) + man((44, 68), OLIVIA["pel"], 3.4) + corazon(38, 34, 5)
    f += man((86, 64), OLIVIA["pel"], 3.2)
    f += lua_icona(16, 95, 30)
    return f


def conto_084_s4_2():
    f = xogos() + alfombra(76, 90, 70, 9, "#f3a6a0", "#c8645c")
    f += carrito(89, 95, 36, asa=1, dentro=boneca(89, 80, 1.1))
    f += olivia(127, 95, 60, man_e=(114, 65), mira=(-1, 0), ollos="grandes", boca="o")
    f += man((114, 64), OLIVIA["pel"], 3.4)
    f += neno(NICO, 42, 95, 62, man_e=(36, 74), man_d=(62, 66), mira=(1, .3), boca="aberta")
    for x, y, c in ((36, 78, "#e2574c"), (47, 78, "#3c8dd9"), (39, 70.5, "#f2b92c"), (50, 70.5, "#57b38a")):
        f += bloque(x, y, 11, 7.5, c)
    f += man((33, 76), NICO["pel"], 3.4) + man((53, 75), NICO["pel"], 3.4) + dedo((62, 66), (70, 69), NICO["pel"]) + man((61, 66), NICO["pel"], 3)
    f += bloque(16, 84, 10, 7, "#e2574c") + bloque(68, 52, 10, 7, "#f2b92c") + golpes(16, 72, 6, "#a8703c", 3, -120, -60) + golpes(68, 42, 5, "#a8703c", 3, -120, -60)
    f += lua_icona(149, 93, 28, pose="salto", ollos="abertos", brazo_e=130, brazo_d=-130)
    return f


def conto_084_s4_3():
    f = xogos() + alfombra(80, 90, 72, 9, "#f3a6a0", "#c8645c")
    f += carrito(80, 93, 34, asa=-1) + carrito(80, 93, 34, asa=1)[:3]
    f += olivia(45, 95, 62, man_e=(52, 62), man_d=(56, 64), inclina=-9, pe_d=(56, 93), pe_e=(34, 93), mira=(1, 0), ollos="enfadado", boca="aberta")
    f += neno(NICO, 115, 95, 62, man_e=(104, 64), man_d=(108, 62), inclina=9, pe_e=(104, 93), pe_d=(126, 93), mira=(-1, 0), ollos="enfadado", boca="aberta")
    f += man((53, 63), OLIVIA["pel"], 3.6) + man((107, 63), NICO["pel"], 3.6)
    f += boneca(80, 33, 1.25) + golpes(80, 16, 13, "#e2574c", 6, -180, 0)
    f.append(ruta("M72 58 Q66 46 70 38 M88 58 Q94 46 90 38", s="#8a8fa8", sw=1.4))
    for x, y, c in ((18, 95, "#f2b92c"), (80, 98, "#3c8dd9"), (143, 92, "#57b38a")):
        f += bloque(x, y, 10, 7, c)
    f += lua_icona(146, 74, 30, cabeza=-16)
    return f


def conto_084_s4_4():
    f = xogos(58) + alfombra(80, 84, 74, 15, "#f3a6a0", "#c8645c")
    f += lua_icona(80, 75, 34, brazo_e=10, brazo_d=-10)
    f += carrito(80, 92, 30, asa=1)
    f += sentado(OLIVIA, 35, 92, 62, man_e=(30, 82), man_d=(42, 82), mira=(1, 0), boca="aberta")
    f += boneca(36, 91, 1.05) + man((31, 82), OLIVIA["pel"], 3.4) + man((41, 82), OLIVIA["pel"], 3.4)
    f += sentado(NICO, 122, 90, 62, man_d=(140, 70), man_e=(104, 72), mira=(-1, 0), boca="aberta")
    for x, y, c in ((145, 88, "#e2574c"), (154, 88, "#3c8dd9"), (149, 81, "#f2b92c"), (142, 95, "#57b38a"), (153, 95, "#9a6fd4")):
        f += bloque(x, y, 10, 7, c)
    f += dedo((140, 70), (146, 74), NICO["pel"])
    return f


def carga(x, y):
    f = []
    for dx, dy, c in ((-10, 0, "#e2574c"), (1, 0, "#3c8dd9"), (12, 0, "#57b38a"), (-5, -6, "#f2b92c"), (7, -6, "#9a6fd4")):
        f += bloque(x + dx, y + dy, 11, 6, c)
    return f


def conto_084_s4_5():
    f = xogos() + fiestra(122, 8, 30, 24) + alfombra(80, 90, 72, 9, "#f3a6a0", "#c8645c")
    f += lua_icona(149, 95, 28, cabeza=14)
    f += carrito(86, 95, 44, asa=1, dentro=carga(86, 77) + boneca(86, 66, 1.15))
    f += olivia(48, 95, 62, man_d=(77, 56), man_e=(68, 62), inclina=7, braco=1.2, mira=(1, -.1), boca="aberta", ollos="risa")
    f += man((79, 55), OLIVIA["pel"], 3.2)
    f += neno(NICO, 128, 93, 60, man_e=(116, 64), man_d=(118, 63), inclina=-3, mira=(-1, 0), boca="aberta")
    f += man((116, 64), NICO["pel"], 3.6)
    return f


def conto_084_s4_6():
    f = xogos() + alfombra(86, 90, 70, 9, "#f3a6a0", "#c8645c")
    f += carrito(108, 95, 52, dentro=gata_dentro(122) + carga(101, 77) + boneca(94, 66, 1.1))[3:]
    barra_ = "M34 63 L82 78"
    f += neno(NICO, 24, 93, 60, man_d=(41, 64), man_e=(36, 66), inclina=6, mira=(1, 0), boca="o")
    f += [ruta(barra_, s=LIÑA, sw=4.6), ruta(barra_, s="#d8342c", sw=2.6)]
    f += man((40, 65), NICO["pel"], 3.6) + man((45, 66.5), NICO["pel"], 3.6)
    f += neno(OLIVIA, 58, 96, 60, man_d=(74, 75.5), man_e=(68, 73.5), inclina=7, mira=(1, 0), boca="o")
    f += man((69, 74), OLIVIA["pel"], 3.6) + man((75, 76), OLIVIA["pel"], 3.6)
    for y in (52, 60, 68):
        f.append(ruta(f"M2 {y} L10 {y}", s="#8a8fa8", sw=1.8))
    return f


# ============================================================ piezas de 085 a 088
ANTIA = dict(pel="#f7c9a4", pelo="flequillo", cor_pelo="#1f1a1a", roupa="#8e5bc0", pantalon="#3c6fb0", calcetins="#ffd12e")
LOLA = dict(pel="#e9ad84", pelo="rizos", cor_pelo="#6b3f1c", roupa="#fbfbf7", pantalon="#3f9a5e", peto="#3f9a5e", zapatos="#7a4a24")
UXIO = dict(pel="#f6c39a", pelo="punta", cor_pelo="#d9622b", roupa="#3f9a5e", pantalon="#5b6270", zapatos="#3b2a20")


def cara_de(x, chan_y, alto, inclina=0, cab=(0, 0), sentada=False):
    """Centro de la cabeza y la medida e, para pintar encima de la cara."""
    e = _e(alto)
    hy = chan_y - (8 if sentada else 24) * e
    return x + inclina + cab[0], hy - 47 * e + cab[1], e


def redondo(x, y, r, cor, sw=1.2, s=LIÑA):
    return [elipse(x, y, r, r, f=cor, s=s, sw=sw)]


# ------------------------------------------------------------ 085 · Antía
def ximnasio(y=66):
    f = fondo("#fff0c9") + chao(y, "#d7a263", "#a8703c")
    f += [ruta(f"M{x} {y} L{x - (80 - x) * .4} 100", s="#b9824a", sw=.8) for x in range(10, 160, 28)]
    f.append(ruta("M0 6 Q40 18 80 6 Q120 18 160 6", s="#8a8fa8", sw=.8))
    for k, x in enumerate((12, 30, 50, 66, 94, 110, 130, 148)):
        yy = 9.5 if x % 80 < 20 or x % 80 > 60 else 12
        f.append(poli([(x - 4, yy), (x + 4, yy), (x, yy + 8)], f=("#e2574c", "#3c8dd9", "#57b38a", "#9a6fd4")[k % 4], s=LIÑA, sw=.8))
    return f


def radio(x, chan_y, t=1.0, son=True):
    f = [ruta("M8 -18 L17 -30", s=LIÑA, sw=1.4), elipse(17, -30, 1.6, 1.6, f="#e2574c"),
         rrect(-9, -22, 8, 5, 2, f="#e2574c", s=LIÑA, sw=1.2),
         rrect(-15, -18, 30, 18, 4, f="#5fb3c9", s=LIÑA, sw=1.6),
         elipse(-6, -9, 6, 6, f="#33424f", s=LIÑA, sw=1), elipse(-6, -9, 2.4, 2.4, f="#8a94a6"),
         rrect(3, -14, 9, 4, 1, f="#f7f3e3", s=LIÑA, sw=.8), elipse(8, -5, 2.2, 2.2, f="#ffd23f", s=LIÑA, sw=.8)]
    f = poner(f, e=t, dx=x, dy=chan_y)
    if son:
        f += nota(x - 12 * t, chan_y - 30 * t) + nota(x + 27 * t, chan_y - 20 * t)
    return f


def nota(x, y, cor="#6b4bb0"):
    return [elipse(x, y + 5, 2.6, 2, f=cor), ruta(f"M{x+2.4} {y+5} L{x+2.4} {y-4} Q{x+7} {y-3} {x+6} {y+1}", s=cor, sw=1.5)]


def mancha(x, y, t=1.0):
    f = [ruta("M-12 -2 C-14 -12 -3 -10 0 -13 C6 -16 9 -8 12 -6 C18 -3 11 4 9 7 C8 14 1 7 -4 10 C-12 13 -8 4 -12 -2 Z", f="#3fae4f", s="#2c7a38", sw=1.4),
         elipse(14, -11, 2.6, 2.6, f="#3fae4f"), elipse(-14, 9, 2, 2, f="#3fae4f"), elipse(3, 15, 1.6, 2.8, f="#3fae4f")]
    return poner(f, e=t, dx=x, dy=y)


def antia(x, chan_y, alto=60, **kw):
    return neno(ANTIA, x, chan_y, alto, **kw)


def conto_085_s1_1():
    f = ximnasio()
    f += neno(NICO, 24, 90, 52, man_e=(8, 52), man_d=(40, 54), pe_e=(10, 84), mira=(1, 0), ollos="risa", boca="aberta", inclina=-4)
    f += antia(72, 94, 64, man_e=(50, 40), man_d=(96, 48), pe_d=(96, 78), pe_e=(66, 93), inclina=-5, ollos="risa", boca="aberta")
    f += golpes(50, 34, 6, "#e2574c", 3, -180, -100) + golpes(98, 42, 6, "#e2574c", 3, -80, 0) + golpes(100, 80, 5, "#e2574c", 3, -40, 40)
    f += radio(133, 99, .8, son=False)
    f += lua_icona(116, 97, 34, brazo_d=-100, ollos="abertos", cabeza=-6)
    f += nota(106, 26) + nota(34, 24, "#e2574c")
    return f


def conto_085_s1_2():
    f = ximnasio()
    f += neno(NICO, 20, 90, 50, man_e=(6, 54), man_d=(34, 54), mira=(1, 0), boca="recta")
    f += neno(NOA, 148, 90, 50, man_e=(136, 70), mira=(-1, 0), boca="recta")
    x, y, al = 60, 95, 70
    cx, cy, e = cara_de(x, y, al)
    nariz = (cx, cy + 5.4 * e)
    f += antia(x, y, al, man_d=(cx + 12, cy + 16), man_e=(32, 62), braco=1.1, pe_d=(84, 80), pe_e=(x - 3, 93), ollos="preocupado", boca="recta")
    f += redondo(nariz[0], nariz[1], 3.2, "#ef4444", 1)
    f += dedo((cx + 12, cy + 15), (nariz[0] + 2.6, nariz[1] + .6), ANTIA["pel"], 3.4) + man((cx + 12, cy + 15.5), ANTIA["pel"], 3.6)
    f += golpes(nariz[0], nariz[1], 19, "#e2574c", 3, 160, 200)
    f += mesa(124, 97, 26, 12) + radio(124, 82, .8, son=False)
    f += lua_icona(100, 97, 32, brazo_e=90, ollos="abertos", boca="aberta")
    return f


def conto_085_s1_3():
    f = ximnasio() + mancha(130, 34) + mesa(128, 82, 34, 16) + radio(128, 63, .85, son=False)
    x, y, al = 68, 95, 68
    f += antia(x, y, al, man_e=(36, 56), man_d=(108, 64), inclina=9, pe_e=(56, 93), pe_d=(82, 93), ollos="pechados", boca="recta", cabeza=(4, 1))
    for x0, d in ((30, -1), (96, 1)):
        for k in (0, 7 * d):
            f.append(ruta(f"M{x0+k} 22 q{5} 6 0 12 q-5 6 0 12 q5 6 0 12", s="#6b4bb0", sw=1.6))
    f += lua_icona(145, 97, 30, ollos="abertos", cabeza=-14, boca="aberta")
    return f


def conto_085_s1_4():
    f = ximnasio() + mesa(132, 94, 40, 26) + radio(134, 65, 1.15, son=False)
    x, y, al = 34, 97, 72
    cx, cy, e = cara_de(x, y, al)
    f += antia(x, y, al, mira=(0, 0), boca="o", man_e=(22, 74), man_d=(46, 74))
    ox, oy = cx - 7.6 * e, cy + .4 * e
    f += [elipse(ox, oy, 4.6, 4.8, f=ANTIA["pel"]), ruta(f"M{ox-3.4} {oy} Q{ox} {oy+3} {ox+3.4} {oy}", s=NEGRO, sw=1.7)]
    f += lua_icona(84, 93, 42, ollos="abertos", cabeza=10)
    # la mirada: puntos desde los ojos de Lúa hasta el botón
    ax, ay, bx, by = 101, 57, 123, 41.5
    for k in range(7):
        t = k / 6
        f.append(elipse(ax + (bx - ax) * t, ay + (by - ay) * t, 1.3, 1.3, f="#e2574c"))
    f += golpes(126, 40, 7, "#e2574c", 4, -170, -40)
    return f


def conto_085_s1_5():
    f = ximnasio() + mancha(136, 34, 1.4)
    f += neno(NICO, 20, 88, 48, mira=(1, -.2), boca="recta")
    x, y, al = 72, 95, 70
    cx, cy, e = cara_de(x, y, al)
    f += antia(x, y, al, man_e=(57, 72), man_d=(87, 72), pe_e=(x - 4, 93), pe_d=(x + 4, 93), ollos="grandes", mira=(1, -.6), boca="recta")
    f += redondo(cx + 2.6, cy + 5.6 * e, 2.6, "#ef4444", 1) + [ruta(f"M{cx+2.6+l*4} {cy+6.4*e} l{l*1.8} -1.6 l{l*1.8} 1.8 l{l*1.8} -1.6", s="#e2574c", sw=1.4) for l in (-1, 1)]
    for k in range(4):
        t = (k + 1) / 5
        f.append(elipse(cx + 18 + (122 - cx - 18) * t, cy - 2 + (36 - cy + 2) * t, 1.3, 1.3, f="#3f8a4a"))
    f += mesa(142, 97, 28, 12) + radio(141, 82, .8, son=False)
    f += lua_icona(114, 97, 30)
    return f


def mariposa(x, y, t=1.0):
    f = [elipse(-6, -4, 6, 5, f="#ff9a2e", s=LIÑA, sw=1.2), elipse(6, -4, 6, 5, f="#ff9a2e", s=LIÑA, sw=1.2),
         elipse(-4.5, 3.5, 4, 3.4, f="#ffc04d", s=LIÑA, sw=1.2), elipse(4.5, 3.5, 4, 3.4, f="#ffc04d", s=LIÑA, sw=1.2),
         elipse(-7, -5, 1.6, 1.4, f=BRANCO), elipse(7, -5, 1.6, 1.4, f=BRANCO),
         ruta("M0 -6 L0 7", s=LIÑA, sw=2.6), ruta("M0 -5 Q-2 -10 -5 -11 M0 -5 Q2 -10 5 -11", s=LIÑA, sw=1)]
    return poner(f, e=t, dx=x, dy=y)


def conto_085_s1_6():
    f = ximnasio()
    f += neno(NICO, 142, 91, 50, mira=(-1, 0), ollos="risa", boca="aberta")
    f += mesa(40, 96, 30, 20) + radio(44, 73, .9, son=False)
    f += antia(19, 95, 60, man_d=(36, 55), braco=1.2, mira=(1, 0), ollos="risa", boca="sorriso")
    f += man((37, 55), ANTIA["pel"], 3.4)
    f += lua_icona(92, 95, 56, ollos="pechados", boca="aberta", cabeza=12, brazo_e=40, brazo_d=-40)
    f += mariposa(121, 36, 1.15)
    f.append(ruta("M105 67 Q118 64 120 48", s="#ff9a2e", sw=1.4))
    f += golpes(101, 65, 5, "#5f8fbf", 5, -40, 60)
    return f


# ------------------------------------------------------------ 086 · Lola
def aula6(y=62):
    f = fondo("#dcebfa") + chao(y, "#c79a6b", "#96683f")
    f += [rrect(0, y - 20, 160, 20, 0, f="#c3dbf2"), ruta(f"M0 {y-20} L160 {y-20}", s="#8fb3d9", sw=1.6)]
    return f


def pechada(x, chan_y, w=40, h=28, burato=(0, 0), r=6):
    """La caja cerrada con tres pegatinas (roja, azul, roja) y el agujero redondo."""
    f = [rrect(x - w / 2, chan_y - h, w, h, 2, f="#c89a62", s=LIÑA, sw=1.8),
         rrect(x - w / 2 - 2, chan_y - h - 5, w + 4, 8, 2, f="#dcb27c", s=LIÑA, sw=1.6)]
    for k, c in ((-1, "#e2574c"), (0, "#3c8dd9"), (1, "#e2574c")):
        f += estrela(x + k * w * .28, chan_y - h - 1, 3.6, c)
    f.append(elipse(x + burato[0], chan_y - h / 2 + 1 + burato[1], r, r, f="#241710", s=LIÑA, sw=1.6))
    return f


def lola(x, chan_y, alto=64, **kw):
    return neno(LOLA, x, chan_y, alto, **kw)


def conto_086_s2_1():
    f = aula6() + fiestra(8, 6, 30, 22)
    f += lola(30, 95, 64, mira=(1, .2), ollos="grandes", boca="o", man_e=(22, 72), man_d=(40, 70))
    f += mesa(102, 96, 96, 26)
    f += pechada(112, 67, 52, 36, burato=(0, 0), r=7.5)
    f += lua_icona(96, 68, 40, cabeza=18, ollos="abertos", brazo_d=-70)
    return f


def prato(x, y):
    f = [elipse(x, y, 14, 4, f=BRANCO, s=LIÑA, sw=1.3)]
    for dx, dy in ((-6, -2), (5, -2), (0, -5)):
        f += redondo(x + dx, y + dy, 4.4, "#d99a4e", 1.1)
        f += [elipse(x + dx - 1.4, y + dy - 1, .8, .8, f="#5a3a2a"), elipse(x + dx + 1.4, y + dy + 1, .8, .8, f="#5a3a2a")]
    return f


def xardin(x, y, w=40, h=28):
    f = [rrect(x, y, w, h, 2, f="#fdfbef", s="#a8703c", sw=2.4), rrect(x + 2, y + h - 9, w - 4, 7, 1, f="#8cc084")]
    for dx, c in ((9, "#e2574c"), (20, "#f2b92c"), (31, "#9a6fd4")):
        f.append(ruta(f"M{x+dx} {y+h-8} L{x+dx} {y+13}", s="#3f8a4a", sw=1.6))
        f += redondo(x + dx, y + 11, 4.4, c, 1) + redondo(x + dx, y + 11, 1.5, "#fff3b0", 0)
    return f


def conto_086_s2_2():
    f = aula6() + xardin(112, 6)
    f += mesa(106, 97, 92, 25)
    x, y, al = 40, 95, 70
    f += lola(x, y, al, cabeza=(3, 1), mira=(1, -.1), ollos="pensa", boca="recta", man_e=(58, 56), man_d=(76, 53), braco=1.25)
    f += pechada(75, 55, 34, 24, burato=(5, 0), r=4.6)
    f += man((58, 52), LOLA["pel"], 3.8) + man((92, 52), LOLA["pel"], 3.8) if False else man((59, 53), LOLA["pel"], 3.8) + man((76, 55), LOLA["pel"], 3.8)
    f += golpes(78, 20, 6, "#e2574c", 3, -130, -50) + golpes(94, 38, 5, "#e2574c", 3, -50, 20) + golpes(59, 30, 5, "#e2574c", 3, -170, -100)
    f += lua_icona(104, 69, 34, cabeza=-18, ollos="pechados", boca="aberta")
    f.append(ruta("M83 52 q3 -3 6 0 q3 3 6 0 M83 58 q3 -3 6 0 q3 3 6 0", s="#3f8a4a", sw=1.4))
    f += prato(139, 67)
    return f


def folla(x, y, t=1.0):
    return poner([ruta("M-12 4 C-8 -10 8 -12 13 -6 C8 8 -4 10 -12 4 Z", f="#57a84a", s=LIÑA, sw=1.4),
                  ruta("M-15 6 L8 -4 M-4 1 L-2 -5 M2 -2 L7 2", s="#2c6a2f", sw=1.2)], e=t, dx=x, dy=y)


def conto_086_s2_3():
    f = aula6() + mesa(104, 96, 84, 28)
    x, y, al = 40, 96, 63
    cx, cy, e = cara_de(x, y, al, inclina=7)
    f += pechada(103, 65, 50, 36, burato=(-13, 0), r=7)
    f += lola(x, y, al, inclina=7, mira=(1, 0), ollos="pechados", boca="o", man_e=(30, 72), man_d=(58, 76))
    for l in (-1, 1):
        f.append(elipse(cx + l * 10 + 2, cy + 8 * e, 4.4, 3.8, f="#f08a8a"))
    f.append(elipse(cx + 2, cy + 10 * e, 2.4, 2.8, f="#8f1d2c", s=LIÑA, sw=1.2))
    for dy in (-4, 0, 4):
        f.append(ruta(f"M{cx+20} {cy+10*e+dy*.5} Q{cx+25} {cy+10*e+dy-2} {cx+32} {cy+10*e+dy}", s="#5f8fbf", sw=1.6))
    f += golpes(128, 40, 6, "#8a8fa8", 3, -60, 30) + golpes(80, 30, 6, "#8a8fa8", 3, -150, -90)
    f += pensa(30, 14, 18, 12, (cx, cy - 15), folla(30, 14, .95))
    f += lua_icona(145, 95, 34, ollos="abertos", cabeza=-6)
    return f


def conto_086_s2_4():
    f = aula6()
    f += lua_icona(135, 62, 36, cabeza=-16, ollos="abertos", boca="aberta")
    f += mesa(96, 96, 88, 28)
    f += pechada(100, 65, 50, 32, burato=(-14, 0), r=7.5)
    x, y, al = 44, 95, 68
    cx, cy, e = cara_de(x, y, al, cab=(0, 3))
    f += lola(x, y, al, mira=(1, .2), ollos="risa", boca="aberta", man_e=(48, 70), man_d=(85, 50), braco=1.6, cabeza=(0, 3))
    f += [elipse(86, 50, 6.4, 5.6, f="#241710"), ruta("M80 46 C82 43 92 43 92 50 C92 57 82 57 80 54", f=LOLA["pel"], s=LIÑA, sw=1.3)]
    for x0, y0 in ((79, 39), (94, 40), (80, 62)):
        f.append(ruta(f"M{x0} {y0} q3 -4 6 0 q3 4 6 0", s="#e2574c", sw=1.6))
    f += golpes(cx, cy, 20, "#e2574c", 3, 160, 200)
    return f


def pluma(a, b, cor="#3c8dd9", k=.5):
    """Una pluma larga desde el cañón (a) hasta la punta (b)."""
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * k, dx / L * k

    def q(t, k):
        return f"{x1+dx*t+nx*k:.1f} {y1+dy*t+ny*k:.1f}"

    return [ruta(f"M{q(.18,0)} C{q(.3,11)} {q(.75,10)} {q(1,0)} C{q(.75,-10)} {q(.3,-11)} {q(.18,0)} Z", f=cor, s=LIÑA, sw=1.5),
            ruta(f"M{q(0,0)} L{q(.9,0)}", s="#fdfbef", sw=1.4),
            ruta(f"M{q(.4,0)} L{q(.52,6)} M{q(.55,0)} L{q(.67,-6)} M{q(.65,0)} L{q(.77,5)}", s="#bfe6f5", sw=1.1)]


def conto_086_s2_5():
    f = aula6() + mesa(114, 96, 72, 26)
    f += caixa(124, 67, 38, 20)
    for dx, c in ((-11, "#e2574c"), (0, "#3c8dd9"), (11, "#e2574c")):
        f += estrela(124 + dx, 57, 3.8, c)
    x, y, al = 40, 95, 70
    cx, cy, e = cara_de(x, y, al)
    punta = (cx + 6.5, cy + 5.4 * e)
    f += lola(x, y, al, mira=(1, 0), ollos="risa", boca="sorriso", man_e=(28, 74), man_d=(70, 66), braco=1.15)
    f += pluma((76, 65), punta) + man((70, 63.5), LOLA["pel"], 3.8)
    f += golpes(72, 34, 6, "#f2b92c", 4, -130, -20)
    f += lua_icona(94, 68, 34, brazo_e=95, ollos="abertos", boca="aberta", cabeza=8)
    return f


def calcetin(x, y, t=1.0, xiro=0):
    f = [ruta("M-7 -14 L7 -14 L7 2 C7 6 12 4 17 7 C22 12 15 18 7 16 C-4 15 -8 10 -7 2 Z", f="#fdfbef", s=LIÑA, sw=1.6),
         ruta("M-7 -8 L7 -8 M-7 -2 L7 -2 M-7 4 L6 4", s="#e2574c", sw=3), ruta("M13 7 Q17 11 13 16", s="#e2574c", sw=3)]
    return xirar(f, xiro, x, y, t)


def conto_086_s2_6():
    f = aula6() + alfombra(76, 90, 70, 9, "#f3c77a", "#c8913f")
    f += pechada(147, 88, 22, 22, burato=(0, 0), r=4.4)
    f += lola(122, 95, 62, mira=(-1, 0), ollos="risa", boca="aberta", man_e=(110, 68), man_d=(132, 72), inclina=-3)
    f += lua_icona(58, 89, 52, pose="salto", ollos="contentos", boca="aberta", brazo_e=120, brazo_d=-60)
    f += calcetin(60, 38, .95, -75)
    for yy in (62, 70, 78):
        f.append(ruta(f"M82 {yy} L96 {yy}", s="#8a8fa8", sw=1.8))
    f += pensa(20, 20, 19, 14, (42, 44))
    f += [elipse(18, 20, 10, 5, f="#a9c3d6", s=LIÑA, sw=1.3), poli([(27, 20), (34, 14), (34, 26)], f="#a9c3d6", s=LIÑA, sw=1.3),
          elipse(12, 19, 1.2, 1.2, f=NEGRO), ruta("M7 9 L33 31 M33 9 L7 31", s="#e2574c", sw=2.4)]
    return f


# ------------------------------------------------------------ 087 · Antía y el esqueleto
OSO = "#fdfcf4"


def cabaza(x, y, t=1.0):
    f = [rrect(-2, -13, 4, 6, 1, f="#5a8a3a", s=LIÑA, sw=1), elipse(-6, 0, 8, 9, f="#ee8a2b", s=LIÑA, sw=1.4),
         elipse(6, 0, 8, 9, f="#ee8a2b", s=LIÑA, sw=1.4), elipse(0, 0, 7, 10, f="#f59a34", s=LIÑA, sw=1.4),
         poli([(-7, -3), (-3, -3), (-5, -6)], f="#5a2a10"), poli([(7, -3), (3, -3), (5, -6)], f="#5a2a10"),
         ruta("M-6 3 L-3 5 L0 3 L3 5 L6 3", s="#5a2a10", sw=1.6)]
    return poner(f, e=t, dx=x, dy=y)


def samain(y=70):
    f = fondo("#b9a8de") + chao(y, "#c9975f", "#8f6236")
    f.append(ruta("M0 5 Q40 14 80 5 Q120 14 160 5", s="#4c3a6b", sw=1))
    for x in (16, 52, 108, 144):
        f += cabaza(x, 12, .45)
    return f


def cranio(x, y, t=1.0):
    f = [elipse(0, -1, 9, 8.6, f=OSO, s=LIÑA, sw=1.4), rrect(-5, 4, 10, 6, 2, f=OSO, s=LIÑA, sw=1.3),
         elipse(-3.6, -1, 2.4, 2.8, f="#3b2a3a"), elipse(3.6, -1, 2.4, 2.8, f="#3b2a3a"), ruta("M-2.6 7 L2.6 7 M0 5.4 L0 9", s=LIÑA, sw=1)]
    return poner(f, e=t, dx=x, dy=y)


def costelas(x, y, t=1.0):
    f = [rrect(-9, 0, 18, 24, 6, f=OSO, s=LIÑA, sw=1.5), ruta("M0 2 L0 22", s="#6b6478", sw=2.2),
         ruta("M-6 6 Q0 3 6 6 M-6 11 Q0 8 6 11 M-6 16 Q0 13 6 16", s="#6b6478", sw=1.6)]
    return poner(f, e=t, dx=x, dy=y)


def oso(a, b, g):
    """Un hueso de cartón de a hasta b."""
    d = f"M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}"
    return [ruta(d, s=LIÑA, sw=g + 2.4), ruta(d, s=OSO, sw=g)]


def _xiro(x, y, xiro, dx, dy):
    c, s = math.cos(math.radians(xiro)), math.sin(math.radians(xiro))
    return (x + dx * c - dy * s, y + dx * s + dy * c)


def oso_brazo(x, y, xiro=0, t=1.0):
    q = lambda dx, dy: _xiro(x, y, xiro, dx * t, dy * t)
    f = oso(q(0, 2), q(0, 10), 5 * t) + oso(q(0, 12.5), q(0, 20), 5 * t)
    m = q(0, 23.5)
    f += oso(q(-1.4, 24), q(-2.6, 27), 1.4 * t) + oso(q(1.4, 24), q(2.6, 27), 1.4 * t)
    return f + redondo(round(m[0], 1), round(m[1], 1), 3.8 * t, OSO, 1.3)


def oso_perna(x, y, xiro=0, t=1.0):
    q = lambda dx, dy: _xiro(x, y, xiro, dx * t, dy * t)
    f = oso(q(0, 2), q(0, 12), 6.2 * t) + oso(q(0, 14.5), q(0, 24), 6.2 * t)
    m = q(0, 27.5)
    return f + [elipse(round(m[0], 1), round(m[1], 1), 6 * t, 3.6 * t, f=OSO, s=LIÑA, sw=1.3)]


def esqueleto(x, y, t=1.0, e=True, d=True, ae=40, ad=-40):
    """(x, y) es el cuello. `e` y `d`: el brazo de la izquierda y el de la derecha del dibujo."""
    f = []
    f += oso_perna(x - 5 * t, y + 22 * t, 8, t) + oso_perna(x + 5 * t, y + 22 * t, -8, t)
    if e:
        f += oso_brazo(x - 8 * t, y + 4 * t, ae, t)
    if d:
        f += oso_brazo(x + 8 * t, y + 4 * t, ad, t)
    f += costelas(x, y, t) + cranio(x, y - 9 * t, t)
    return f


def conto_087_s3_1():
    f = samain() + esqueleto(80, 31, 1.1, d=False)
    f += redondo(80, 10.5, 1.8, "#e2574c", .8)
    f += oso_brazo(110, 54, -65, 1.1)
    f.append(ruta("M92 36 Q106 38 108 49", s="#e2574c", sw=2))
    f += [poli([(108, 54), (104.5, 47.5), (111.5, 47.5)], f="#e2574c")]
    f += golpes(112, 68, 11, "#e2574c", 4, 20, 110)
    f += antia(36, 95, 62, mira=(1, -.2), ollos="grandes", boca="o", man_e=(24, 72), man_d=(52, 66))
    f += lua_icona(134, 97, 34, brazo_e=130, brazo_d=-130, boca="aberta")
    f += cabaza(12, 92, .9) + cabaza(153, 90, .8)
    return f


def conto_087_s3_2():
    f = samain() + esqueleto(62, 26, 1.15, d=False)
    f += oso_brazo(73, 51, -22, 1.15)
    f += golpes(87, 78, 5, "#e2574c", 3, -30, 40)
    f += pensa(134, 28, 22, 24, None, esqueleto(134, 31, .46, d=False) + oso_brazo(134, 23, 180, .46))
    f += redondo(113, 52, 1.6, BRANCO, 1, "#8a94a6") + redondo(117, 47, 2.4, BRANCO, 1, "#8a94a6")
    x, y, al = 100, 96, 58
    cx, cy, e = cara_de(x, y, al)
    f += antia(x, y, al, mira=(-1, -.1), ollos="pensa", boca="recta", man_d=(cx + 10, cy - 6), man_e=(88, 76), braco=1.15)
    f += golpes(cx + 10, cy - 8, 4, "#4c3a6b", 3, -60, 20)
    f += lua_icona(143, 96, 30, ollos="contentos", boca="aberta") + cabaza(16, 90, .9)
    return f


def conto_087_s3_3():
    f = samain(44)
    f += cranio(68, 57, 1.3) + costelas(107, 60, 1.25)
    f += oso_brazo(89, 62, 15, 1.2) + oso_brazo(127, 62, -15, 1.2)
    f += oso_perna(141, 62, 5, 1.15) + oso_perna(153, 62, -5, 1.15)
    x, y, al = 30, 93, 66
    e = _e(al)
    hy = y - 8 * e
    f += sentado(ANTIA, x, y, al, brazos="detras", man_d=(x + 2, hy - 8), man_e=(12, 80), braco=1.15, mira=(1, .3), boca="o")
    f.append(ruta(f"M{x+13} {hy-26} L{x+19} {hy-18} L{x+8} {hy-9}", s=LIÑA, sw=7.6))
    f += [ruta(f"M{x+13} {hy-26} L{x+19} {hy-18} L{x+8} {hy-9}", s=ANTIA["roupa"], sw=5)]
    f += man((x + 7, hy - 8.5), ANTIA["pel"], 3.6) + golpes(x + 10, hy - 8, 12, "#ffd23f", 3, -20, 50)
    f += lua_icona(68, 97, 28, cabeza=8, ollos="pechados")
    f.append(ruta("M66 70 q-3 -2 0 -4 M73 70 q-3 -2 0 -4", s="#4c3a6b", sw=1.3))
    return f


def conto_087_s3_4():
    f = samain(40)
    f += esqueleto(96, 30, 1.25, d=False, ae=55)
    f += [elipse(119, 45, 13, 13, s="#e2574c", sw=2.2), elipse(119, 45, 8, 8, f="#ffffff66")]
    x, y, al = 32, 95, 66
    f += antia(x, y, al, man_e=(25, 78), man_d=(39, 78), mira=(1, .1), ollos="risa", boca="aberta")
    f += golpes(20, 80, 5, "#e2574c", 3, 150, 210) + golpes(44, 80, 5, "#e2574c", 3, -30, 30)
    f += lua_icona(149, 95, 36, brazo_e=80, ollos="abertos", cabeza=-10)
    f += oso_brazo(141, 81, 90, .85)
    return f


def espello(x, chan_y):
    return [rrect(x - 19, chan_y - 74, 38, 74, 10, f="#a8703c", s=LIÑA, sw=1.6), rrect(x - 15, chan_y - 70, 30, 66, 8, f="#cdeefa"),
            ruta(f"M{x-10} {chan_y-56} L{x-3} {chan_y-66} M{x-10} {chan_y-46} L{x+3} {chan_y-64}", s=BRANCO, sw=2)]


def conto_087_s3_5():
    f = samain() + espello(24, 90)
    x, y, al = 66, 95, 66
    f += antia(x, y, al, man_e=(36, 57), man_d=(96, 57), braco=1.15, ollos="risa", boca="aberta")
    f += esqueleto(118, 34, 1.1, ae=82, ad=-82)
    f += frecha("M146 18 Q152 28 142 36", [(138.5, 39), (141, 32.5), (145.5, 37.5)], "#e2574c", 2.6)
    f += golpes(128, 38, 6, "#ffd23f", 4, -120, -20)
    f += lua_icona(145, 97, 30, brazo_e=-40, brazo_d=40, ollos="contentos", boca="aberta") + golpes(145, 72, 8, "#4c3a6b", 2, -180, -150)
    return f


def conto_087_s3_6():
    f = samain(60) + alfombra(86, 90, 66, 10, "#ee9a5a", "#b9652f")
    f += esqueleto(80, 27, 1.05)
    f += antia(38, 78, 56, man_d=(61, 47), braco=1.25, mira=(1, .1), boca="aberta")
    f += dedo((61, 47), (67, 46), ANTIA["pel"], 3.2) + man((60, 47.5), ANTIA["pel"], 3.4)
    f += neno(UXIO, 126, 80, 56, mira=(-1, -.1), ollos="grandes", boca="sorriso")
    f += lua_icona(82, 99, 40, pose="durmida", ollos="contentos", boca="aberta")
    f += golpes(74, 82, 6, "#ffd23f", 3, -150, -90)
    return f


# ------------------------------------------------------------ 088 · Martiño y su sombra
SOMBRA = "#8d8a9e"


def sombra(formas, x, chan_y, sx, sy, t=1.0):
    """La silueta de `formas` (de pie en x, chan_y) llevada a (sx, sy)."""
    fora = []
    for g in poner(formas, e=t, dx=sx - x * t, dy=sy - chan_y * t):
        g = dict(g)
        if g.get("f"):
            g["f"] = SOMBRA
        if g.get("s"):
            g["s"] = SOMBRA
        fora.append(g)
    return fora


def patio(y=72):
    f = fondo("#bfe6f5") + [rrect(0, 14, 160, y - 14, 0, f="#f7e7c1", s="#b99a62", sw=1.4), rrect(0, 11, 160, 5, 0, f="#c8645c", s=LIÑA, sw=1)]
    f += chao(y, "#d9c39a", "#a8895c")
    f += [ruta(f"M{x} {y+12} l8 0 M{x+12} {y+22} l8 0", s="#a8895c", sw=1.2) for x in (10, 60, 120)]
    return f


def sol(x, y, r=7):
    f = golpes(x, y, r + 2, "#f2a51c", 10, 0, 324)
    return f + redondo(x, y, r, "#ffd23f", 1.4, "#f2a51c")


def arbore(x, chan_y, t=1.0):
    f = [rrect(-5, -46, 10, 46, 3, f="#8a5a34", s=LIÑA, sw=1.6)]
    for dx, dy, r in ((-16, -50, 15), (16, -50, 15), (0, -62, 18), (0, -46, 16)):
        f.append(elipse(dx, dy, r, r * .9, f="#57a84a", s=LIÑA, sw=1.4))
    f += [elipse(0, -52, 22, 15, f="#57a84a")]
    return poner(f, e=t, dx=x, dy=chan_y)


def conto_088_s4_1():
    f = patio() + sol(16, 7, 5) + arbore(139, 80, .85)
    m = martiño(52, 94, 58, man_e=(36, 70), man_d=(68, 70), mira=(1, -.2), ollos="grandes", boca="o")
    f += sombra(m, 52, 94, 88, 76, 1.08)
    f += m
    lua = lua_icona(118, 96, 30, brazo_e=95, ollos="abertos", boca="aberta", cabeza=8)
    f += [elipse(100, 94, 13, 4, f=SOMBRA)]
    f += lua
    f += frecha("M114 76 Q106 78 104 86", [(102.5, 91), (101.5, 84), (108, 86)])
    return f


def brinco(x, y, alto):
    return martiño(x, y, alto, man_e=(x - 22, y - 50), man_d=(x + 22, y - 50), pe_e=(x - 12, y - 8), pe_d=(x + 12, y - 8), ollos="risa", boca="aberta", braco=1.15)


def conto_088_s4_2():
    f = patio() + sol(16, 7, 5) + arbore(144, 80, .65)
    m = brinco(50, 80, 60)
    f += sombra(m, 50, 80, 100, 70, .92)
    f += m + [elipse(50, 94, 14, 3, f="#00000033")]
    for x0 in (38, 50, 62, 88, 100, 112):
        yy = 86 if x0 < 75 else 68
        f.append(ruta(f"M{x0} {yy-4} L{x0} {yy+3}", s="#8a6a3a", sw=1.8))
    f += lua_icona(132, 96, 28, ollos="abertos", cabeza=-14, boca="aberta")
    return f


def conto_088_s4_3():
    f = patio() + sol(16, 7, 5)
    x, y, al = 48, 95, 62
    e = _e(al)
    m = martiño_sentado(x, y, al, man_e=(40, 88), man_d=(56, 88), mira=(1, -.1), boca="aberta")
    f += [elipse(96, 64, 15, 11, f=SOMBRA), elipse(96, 52, 7.5, 7, f=SOMBRA)]
    f += m
    f += pensa(28, 25, 17, 12, (40, 45), [elipse(28, 28, 8, 5.4, f=SOMBRA), elipse(28, 21.5, 4, 3.8, f=SOMBRA)])
    f += lua_icona(134, 97, 24, pose="durmida", ollos="abertos")
    f += golpes(96, 42, 6, "#e2574c", 3, -130, -50) + golpes(96, 64, 18, "#e2574c", 2, -25, 5) + golpes(96, 64, 18, "#e2574c", 2, 175, 205)
    return f


def conto_088_s4_4():
    f = patio(64) + sol(146, 8, 6)
    f.append(elipse(48, 88, 44, 11, f="#7d8f66"))
    f += arbore(26, 88, 1.25)
    x, y, al = 62, 94, 60
    cx, cy, e = cara_de(x, y, al)
    f += martiño(x, y, al, man_d=(x + 5, y - 28), man_e=(48, 74), braco=1.2, mira=(1, .2), ollos="preocupado", boca="o")
    f += brazo(hombro(x, y, al, 1), (cx + 22, cy - 1), (cx + 7, cy - 9), MARTIÑO["roupa"], al / 92, MARTIÑO["pel"])
    f += [elipse(cx + 3, cy - 9.5, 6, 2.8, f=MARTIÑO["pel"], s=LIÑA, sw=1.2)]
    f += golpes(cx, cy, 19, "#8a6a3a", 3, -25, 25) + golpes(cx, cy, 19, "#8a6a3a", 3, 155, 205)
    lua = lua_icona(134, 94, 30, pose="durmida", ollos="contentos")
    f += [elipse(137, 96, 19, 4, f=SOMBRA)] + lua
    return f


def baile(x, y, alto):
    return martiño(x, y, alto, man_e=(x - 20, y - 36), man_d=(x + 29, y - 54), inclina=6, pe_e=(x - 14, y - 2), pe_d=(x + 6, y - 2), braco=1.4, ollos="risa", boca="aberta")


def conto_088_s4_5():
    f = patio() + sol(16, 7, 5)
    m = baile(44, 95, 60)
    f += sombra(m, 44, 95, 100, 76, 1.05)
    f += m
    f += nota(70, 24) + nota(128, 30, "#e2574c") + nota(16, 44, "#3f8a4a")
    f += lua_icona(138, 97, 30, pose="salto", brazo_e=130, brazo_d=-130, ollos="contentos", boca="aberta")
    f.append(ruta("M122 94 Q138 100 154 94", s="#8a6a3a", sw=1.6))
    return f


def conto_088_s4_6():
    f = patio() + sol(146, 6, 5)
    nenos = []
    for asp, x in ((MARTIÑO, 24), (SABELA, 66), (UXIO, 108)):
        kw = dict(man_e=(x - 16, 34), man_d=(x + 16, 34), pe_e=(x - 10, 74), pe_d=(x + 10, 74), braco=1.35, ollos="risa", boca="aberta")
        g = neno(asp, x, 82, 50, **kw)
        if asp is MARTIÑO:
            g += estrela_peito(x, 82, 50)
        nenos.append((x, g))
    for x, g in nenos:
        f += sombra(g, x, 82, x + 19, 66, 1.0)
    for x, g in nenos:
        f += g + [elipse(x, 95, 12, 2.8, f="#00000033")]
        f.append(ruta(f"M{x-7} 86 l0 5 M{x} 87 l0 5 M{x+7} 86 l0 5", s="#8a6a3a", sw=1.5))
    f += [elipse(146, 95, 14, 3.4, f=SOMBRA)] + lua_icona(143, 95, 26, pose="durmida", ollos="pechados")
    f.append(ruta("M145 62 l6 0 l-6 6 l6 0 M152 52 l5 0 l-5 5 l5 0", s="#4c3a6b", sw=1.4))
    return f


NOTAS = {
    "conto_081_s1": ("Lúa fala ao oído de Brais mentres Leo fai unha torre.", "Brais dálle un bloque a Leo, que non o mira.",
                     "Brais pensa na nai e na avoa; Leo non ten globo.", "Brais pon a man na orella e os bloques calan.",
                     "Brais toca o peito e Leo dálle a man.", "Brais e Leo chaman por Noa, na porta."),
    "conto_082_s2": ("Uxía aperta a caixa das cunchas.", "Seis mans na caixa e cunchas polo aire.", "Uxía descobre a cuncha rosa baixo a mesa.",
                     "Uxía sinala a Iria e a outra man escápaselle.", "Uxía senta enriba das mans.", "Lúa trae unha espiña de sardiña."),
    "conto_083_s3": ("Martiño trae a foto e Lúa abre os brazos.", "As palabras de Martiño saen enleadas.", "Martiño pon o dedo na avoa.",
                     "Tres caras marcadas e o dedo no bebé.", "Martiño e Sabela comparan as súas fotos.", "A torre de cinco é máis alta, con Lúa enriba."),
    "conto_084_s4": ("Olivia bica a boneca xunto ao carriño.", "Nico chega cargado e quere o carriño.", "Os dous tiran e a boneca voa.",
                     "Cada un explica para que quere o carriño.", "A boneca senta enriba dos bloques.", "Empurran xuntos con Lúa dentro."),
    "conto_085_s1": ("Antía baila e Lúa vai á radio.", "Antía rasca o nariz sendo estatua.", "Antía pecha os ollos e abanea.",
                     "Lúa, quieta, mira o botón.", "Antía mira a mancha verde.", "Unha bolboreta e Lúa esbirra."),
    "conto_086_s2": ("Lúa pega un ollo ao burato.", "Lola axita a caixa e Lúa ule.", "Lola sopra e imaxina unha folla.",
                     "Lola mete a man e ten cóxegas.", "Lola achega a pluma ao nariz.", "Lúa foxe co calcetín na cabeza."),
    "conto_087_s3": ("Cáelle un brazo ao esqueleto.", "O brazo pegado como terceira perna.", "Antía toca as costas diante das pezas.",
                     "No esqueleto queda un oco.", "Antía en cruz e o esqueleto enteiro.", "Antía explícallo a Uxío e Lúa pide rascadas."),
    "conto_088_s4": ("Martiño atopa a súa sombra.", "Martiño e a sombra saltan.", "Martiño encólle e imaxina a sombra pequena.",
                     "Debaixo da árbore non hai sombra.", "Martiño e a sombra bailan.", "Tres saltan e Lúa dorme."),
}
ESCENAS = {f"{c}_{i}": (globals()[f"{c}_{i}"], n) for c, ns in NOTAS.items() for i, n in enumerate(ns, 1)}
