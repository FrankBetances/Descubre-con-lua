#!/usr/bin/env python3
"""Láminas de los cuentos 106 a 109."""
from debuxos_34_c import *  # noqa: F401,F403
from debuxos_34_a import NOA

# La misma Noa (piel, moños) con la ropa de este cuento: camiseta turquesa y mallas grises.
NOA106 = dict(pel=NOA["pel"], pelo=NOA["pelo"], cor_pelo=NOA["cor_pelo"], roupa="#2fb9b0", pantalon="#8f95a0", zapatos=NOA["zapatos"])
PAPA106 = dict(tipo="adulta", pel="#eeb58d", pelo="curto", cor_pelo="#5b3418", barba=True, roupa="#f7c52e", pantalon="#4b5563", zapatos="#d8342c")
RUBEN = dict(pel="#e9ad84", pelo="rizos", cor_pelo="#6b3f1c", roupa="#f7f3e3", raias="#2f6fc4", pantalon="#d8342c", zapatos="#7a4a24")
FROITEIRO = dict(tipo="adulta", pel="#f0b48f", pelo="calvo", cor_pelo="#5b3418", roupa="#f7f3e3", mandil="#3f9a5e", pantalon="#4b5563", zapatos="#3b2a20")
NAI107 = dict(tipo="adulta", pel="#f4c49c", pelo="melena", cor_pelo="#1f1a1a", roupa="#ee8a2b", pantalon="#3c5a80", zapatos="#7a4a24")
VERA = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#7a4a24", roupa="#ffd12e", pantalon="#4a74b0", falda="#4a74b0", zapatos="#d8342c")
NENO108 = dict(pel="#b9805a", pelo="curto", cor_pelo="#1f1a1a", roupa="#3f9a5e", pantalon="#5b6270", zapatos="#2f4a7a")
NENA108 = dict(pel="#f7c9a4", pelo="coletas", cor_pelo="#c2531f", roupa="#8e5bc0", pantalon="#3c6fb0", zapatos="#7a4a24")
MESTRA = dict(tipo="adulta", pel="#f3c29c", pelo="trenza", cor_pelo="#b9b6b0", roupa="#3f9a5e", vestido=True, zapatos="#5a3a2a")
ANXEL = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#1f1a1a", roupa="#d8342c", pantalon="#4a74b0", zapatos="#f7f3e3")
NAI109 = dict(tipo="adulta", pel="#e9ad84", pelo="rizos", cor_pelo="#5b3418", roupa="#ee8a2b", abrigo=True, pantalon="#4b5563", zapatos="#7a4a24")


# ------------------------------------------------------------ 106 · Noa
ARO = "#e23c32"


def aro(cx, cy, rx, ry, media=None, g=4.6):
    """Todo el aro, o solo la mitad de atrás o de delante (para meter a alguien dentro)."""
    k = .5523
    arriba = f"M{cx-rx} {cy} C{cx-rx} {cy-ry*k} {cx-rx*k} {cy-ry} {cx} {cy-ry} C{cx+rx*k} {cy-ry} {cx+rx} {cy-ry*k} {cx+rx} {cy}"
    abaixo = f"M{cx-rx} {cy} C{cx-rx} {cy+ry*k} {cx-rx*k} {cy+ry} {cx} {cy+ry} C{cx+rx*k} {cy+ry} {cx+rx} {cy+ry*k} {cx+rx} {cy}"
    f = []
    for d in ([arriba] if media == "atras" else [abaixo] if media == "diante" else [arriba, abaixo]):
        f += tubo(d, ARO, g)
    return f


def sala106(y=68):
    f = fondo("#dff0ea") + chao(y, "#d2a06a", "#9a6c3c")
    f += fiestra(10, 12, 30, 28)
    return f


def noa(x, chan_y, alto=62, **kw):
    return neno(NOA106, x, chan_y, alto, **kw)


def conto_106_s2_1():
    f = sala106() + alfombra(124, 90, 30, 8)
    x = 60
    f += noa(x, 95, 68, inclina=6, cabeza=(-3, 0), man_e=(38, 66), man_d=(82, 60), braco=1.2, pe_e=(48, 94), pe_d=(68, 94), ollos="enfadado", boca="triste", mira=(1, .8))
    f += liña("M42 66 q-6 5 0 11 M84 68 q6 5 0 11", "#6b6478", 1.8)
    f += xira(aro(106, 86, 22, 7), 0, 0, 0) if False else aro(112, 86, 24, 8)
    f += golpes(112, 78, 20, "#e2574c", 4, -150, -30) + liña("M100 56 l3 10 M114 52 l0 10", "#6b6478", 1.8)
    return f


def conto_106_s2_2():
    f = sala106(62)
    x, al = 66, 70
    e = al / 92.0
    f += sentado(NOA106, x, 92, al, man_e=(50, 80), man_d=(94, 82), braco=1.5, mira=(1, 1), boca="recta", ollos="abertos", pe_e=(38, 93), pe_d=(58, 95))
    cx, cy, _ = cara_de(x, 92, al, sentada=True)
    f += [ruta(f"M{cx+1} {cy+9*e} q3 5 5 0 Z", f="#ef7f91", s=LIÑA, sw=1)]
    f += aro(72, 85, 27, 12)
    f += dedo((93, 80), (97, 88), NOA106["pel"], 3.6) + man((93, 80), NOA106["pel"], 4) + man((47, 82), NOA106["pel"], 4)
    f += liña("M106 74 q5 9 -4 16", "#6b6478", 1.6) + frecha("M104 88 L102 91", [(98, 94), (99.6, 87), (105, 91)], "#6b6478", 1.4)
    return f


def roda(x, y, r):
    f = redondo(x, y, r, "#23232b", 1.6) + redondo(x, y, r * .55, "#c9ced6", 1.2) + redondo(x, y, r * .15, "#6b7280", 0)
    for k in range(5):
        a = math.tau * k / 5
        f += liña(f"M{x} {y} L{x+math.cos(a)*r*.52} {y+math.sin(a)*r*.52}", "#6b7280", 1.2)
    return f


def conto_106_s2_3():
    f = fondo("#dff0ea") + [poli([(0, 100), (40, 70), (160, 70), (160, 100)], f="#d2a06a", s="#9a6c3c", sw=2)]
    f += [rrect(118, 20, 30, 50, 1, f="#b9773f", s=LIÑA, sw=1.6), elipse(124, 46, 2, 2, f="#ffd23f")]
    f += pensa(34, 22, 28, 18, desde=(52, 40)) + roda(34, 22, 13) + liña("M14 30 l-6 0 M15 23 l-7 0", "#6b6478", 1.4)
    f += noa(62, 96, 62, man_e=(82, 63), man_d=(85, 57), braco=1.35, inclina=5, mira=(1, .3), ollos="risa", boca="aberta")
    f += aro(106, 70, 25, 25) + man((82, 63), NOA106["pel"], 4) + man((84, 56), NOA106["pel"], 4)
    f += liña("M138 84 l12 0 M136 92 l14 0", "#6b6478", 2)
    f += frecha("M118 38 Q136 34 142 46", [(145, 54), (137, 47), (146, 43)], "#3c8dd9", 2.4)
    return f


def conto_106_s2_4():
    f = sala106(60)
    f += aro(68, 88, 36, 9, "atras")
    f += noa(68, 84, 62, man_e=(48, 50), man_d=(88, 50), braco=1.25, pe_e=(60, 83), pe_d=(77, 83), ollos="risa", boca="aberta")
    f += aro(68, 88, 36, 9, "diante")
    f += golpes(54, 88, 7, "#3c8dd9", 3, 150, 230) + golpes(82, 88, 7, "#3c8dd9", 3, -50, 30)
    f += lua_icona(126, 95, 34, brazo_e=-50, ollos="abertos", cabeza=-22)
    f += liña("M108 84 q4 -2 5 1 M106 79 q5 -3 8 0", "#6b6478", 1.3)
    return f


def conto_106_s2_5():
    f = sala106()
    f += alfombra(30, 92, 22, 6)
    x = 82
    f += aro(x, 74, 34, 9, "atras")
    f += noa(x, 95, 68, inclina=9, man_e=(x - 22, 79), man_d=(x + 26, 75), braco=1.2, pe_e=(x - 16, 94), pe_d=(x + 10, 91), ollos="risa", boca="aberta", mira=(1, 0))
    f += aro(x, 74, 34, 9, "diante")
    f += man((x - 22, 81), NOA106["pel"], 4.4) + man((x + 25, 80), NOA106["pel"], 4.4)
    f += liña("M36 66 q-10 10 0 22 M44 70 q-6 7 0 14 M20 58 l12 0", "#6b6478", 2)
    f += frecha("M122 88 Q146 84 142 62", [(141, 52), (137, 63), (147, 62)], "#3c8dd9", 2.4)
    f += nota_m(122, 28, "#e2574c") + nota_m(40, 30)
    return f


def conto_106_s2_6():
    f = fondo("#dff0ea") + chao(70, "#d2a06a", "#9a6c3c")
    f += [rrect(126, 10, 34, 60, 1, f="#e8f3ee", s="#a8703c", sw=4)]
    for y in (24, 40, 56):
        f += liña(f"M128 {y} L158 {y}", "#c5ddd3", 1)
    f += [rrect(132, 50, 22, 20, 1, f="#c98f55", s=LIÑA, sw=1.4), rrect(137, 41, 12, 9, 2, f="#5f7d95", s=LIÑA, sw=1.3)]
    f += aro(76, 72, 62, 10, "atras")
    # piernas de rodillas: muslo hasta la rodilla en el suelo y la espinilla hacia atrás
    for dx in (0, 11):
        f += tubo(f"M{47+dx} 94 L{24+dx} 96", PAPA106["pantalon"], 8)
        f += [elipse(20 + dx, 95.6, 6, 4, f="#d8342c", s=LIÑA, sw=1.4)] + liña(f"M{16+dx} 95.6 L{24+dx} 95.6 M{20+dx} 92.6 L{20+dx} 98.6", "#ffffff", .8)
    x = 50
    g = neno(dict(PAPA106, zapatos=PAPA106["pantalon"]), x, 99, 82, man_e=(34, 78), man_d=(68, 81), braco=1.35, mira=(1, 0), ollos="risa", boca="aberta",
             pe_e=(47, 93), pe_d=(58, 93))
    f += g
    f += noa(110, 95, 60, man_e=(98, 78), man_d=(124, 77), braco=1.35, pe_e=(106, 94), pe_d=(122, 92), ollos="risa", boca="aberta", mira=(1, 0))
    f += aro(76, 72, 62, 10, "diante")
    f += man((34, 78.5), PAPA106["pel"], 4.6) + man((68, 82), PAPA106["pel"], 4.6) + man((98, 81), NOA106["pel"], 4) + man((124, 79), NOA106["pel"], 4)
    f += liña("M8 60 l10 0 M4 68 l12 0", "#6b6478", 1.8)
    return f


# ------------------------------------------------------------ 107 · Rubén
LIMON = "#ffd92e"


def mercado():
    f = fondo("#cfeaf7") + [rrect(0, 82, 160, 18, 0, f="#d8d2c6"), ruta("M0 82 L160 82", s="#9c968a", sw=2)]
    for k in range(8):
        f.append(poli([(k * 20, 0), (k * 20 + 20, 0), (k * 20 + 20, 11), (k * 20 + 10, 16), (k * 20, 11)], f=("#d8342c", "#fbfaf7")[k % 2], s=LIÑA, sw=1.3))
    return f


def mostrador(x0=56, y=68):
    return [rrect(x0, y, 162 - x0, 100 - y, 0, f="#b9773f", s=LIÑA, sw=1.8), rrect(x0 - 2, y, 166 - x0, 6, 1, f="#d99a5a", s=LIÑA, sw=1.5),
            ruta(f"M{x0+2} {y+18} L160 {y+18}", s="#8a5a34", sw=1.2)]


def limon(x, y, t=1.0, xiro=0):
    f = [ruta("M-11 0 C-10 -11 8 -11 11 -2 L14 0 L11 2 C8 11 -10 11 -11 2 L-13 0 Z", f=LIMON, s=LIÑA, sw=1.6),
         ruta("M-5 -5 Q0 -7.6 5 -5", s="#fff6b0", sw=2)]
    return xirar(f, xiro, x, y, t)


def gallo(x, y, t=1.0):
    return poner([ruta("M-11 -2 L11 -2 C10 12 -10 12 -11 -2 Z", f=LIMON, s=LIÑA, sw=1.6), ruta("M-8 0 L8 0 C7 9 -7 9 -8 0 Z", f="#fff6b0"),
                  ruta("M0 0 L0 7 M0 0 L-5 5 M0 0 L5 5", s="#e6c21c", sw=1)], e=t, dx=x, dy=y)


def cereixa(x, y, r=3.4):
    return liña(f"M{x} {y-r} Q{x+1} {y-r*2.4} {x+r} {y-r*2.6}", "#4c7a2f", 1.2) + redondo(x, y, r, "#9c1230", 1.2) + redondo(x - r * .3, y - r * .3, r * .25, "#f29aa8", 0)


def cunco_cereixas(x, y):
    f = []
    for dx, dy in ((-9, -8), (-3, -11), (4, -9), (10, -8), (-6, -4), (1, -5), (7, -3)):
        f += cereixa(x + dx, y + dy, 3.8)
    return f + [ruta(f"M{x-16} {y-4} L{x+16} {y-4} C{x+14} {y+9} {x-14} {y+9} {x-16} {y-4} Z", f="#5fa8b8", s=LIÑA, sw=1.6)]


def amorodo(x, y, t=1.0):
    return poner([ruta("M0 8 C-9 2 -10 -6 -4 -6 C-2 -6 0 -5 0 -5 C0 -5 2 -6 4 -6 C10 -6 9 2 0 8 Z", f="#e23c32", s=LIÑA, sw=1.3),
                  poli([(-4, -7), (-1, -5), (0, -9), (1, -5), (4, -7), (2, -3.6), (-2, -3.6)], f="#3f9a4e", s=LIÑA, sw=.8),
                  elipse(-3, 0, .6, .8, f="#ffe27a"), elipse(3, -1, .6, .8, f="#ffe27a"), elipse(0, 3, .6, .8, f="#ffe27a")], e=t, dx=x, dy=y)


def bigote_gordo(cx, cy, r, arriba=False):
    y = cy + r * .42
    if arriba:
        f = [ruta(f"M{cx} {y} C{cx-r*.6} {y-r*.3} {cx-r*.7} {y+r*.4} {cx-r*1.15} {y-r*.1} C{cx-r*1.5} {y-r*.5} {cx-r*1.15} {y-r*.8} {cx-r*.98} {y-r*.55} "
                  f"C{cx-r*1.5} {y-r*.2} {cx-r*1.25} {y+r*.55} {cx-r*.5} {y+r*.45} C{cx-r*.25} {y+r*.4} {cx} {y+r*.25} {cx} {y+r*.25} "
                  f"C{cx} {y+r*.25} {cx+r*.25} {y+r*.4} {cx+r*.5} {y+r*.45} C{cx+r*1.25} {y+r*.55} {cx+r*1.5} {y-r*.2} {cx+r*.98} {y-r*.55} "
                  f"C{cx+r*1.15} {y-r*.8} {cx+r*1.5} {y-r*.5} {cx+r*1.15} {y-r*.1} C{cx+r*.7} {y+r*.4} {cx+r*.6} {y-r*.3} {cx} {y} Z", f="#5b3418", s=LIÑA, sw=1.1)]
    else:
        f = [ruta(f"M{cx} {y-r*.1} C{cx-r*.4} {y-r*.36} {cx-r} {y-r*.05} {cx-r*1.1} {y+r*.42} C{cx-r*.6} {y+r*.5} {cx-r*.2} {y+r*.35} {cx} {y+r*.14} "
                  f"C{cx+r*.2} {y+r*.35} {cx+r*.6} {y+r*.5} {cx+r*1.1} {y+r*.42} C{cx+r} {y-r*.05} {cx+r*.4} {y-r*.36} {cx} {y-r*.1} Z", f="#5b3418", s=LIÑA, sw=1.1)]
    return f


def froiteiro(x, chan_y=92, alto=86, arriba=False, **kw):
    cx, cy, e = cara_adulta(x, chan_y, alto, kw.get("inclina", 0))
    return neno(FROITEIRO, x, chan_y, alto, **kw) + bigote_gordo(cx, cy, 17 * e, arriba)


def nai107(x, chan_y=97, alto=82, **kw):
    return neno(NAI107, x, chan_y, alto, **kw)


def ruben(x, chan_y, alto=60, **kw):
    return neno(RUBEN, x, chan_y, alto, **kw)


def cesta_man(x, y):
    return liña(f"M{x-9} {y+4} Q{x} {y-10} {x+9} {y+4}", "#8a5a34", 2.6) + [poli([(x - 12, y + 3), (x + 12, y + 3), (x + 9, y + 15), (x - 9, y + 15)], f="#c98f55", s=LIÑA, sw=1.6),
                                                                        ruta(f"M{x-11} {y+8} L{x+11} {y+8}", s="#8a5a34", sw=1.1)]


def conto_107_s3_1():
    f = mercado()
    f += froiteiro(130, 92, 86, man_e=(108, 50), braco=1.15, mira=(-1, .2), boca="sorriso")
    f += mostrador(74, 70) + cereixa(86, 66) + cereixa(94, 67) + amorodo(146, 66) + amorodo(155, 67)
    f += limon(103, 47, .68, -10) + man((108, 50), FROITEIRO["pel"], 4.4)
    f += nai107(22, 97, 80, man_d=(34, 66), mira=(1, .2)) + cesta_man(35, 66) + man((34, 63), NAI107["pel"], 3.6)
    f += ruben(64, 97, 58, man_d=(86, 55), braco=1.35, mira=(1, -.8), ollos="grandes", boca="aberta")
    f += dedo((86, 55), (95, 48.5), RUBEN["pel"], 3.4) + man((86, 55), RUBEN["pel"], 3.6)
    f += golpes(103, 47, 11, "#f2a51c", 5, -170, -10)
    return f


def careta(cx, cy, e):
    """Ojos apretados, nariz arrugada y lengua fuera, sobre una cara de niño."""
    r = 20 * e
    f = []
    for l in (-1, 1):
        f += liña(f"M{cx+l*r*.62} {cy-r*.1} L{cx+l*r*.24} {cy+r*.08} L{cx+l*r*.62} {cy+r*.22}", LIÑA, 1.7)
    f += liña(f"M{cx-r*.16} {cy+r*.22} q{r*.16} {-r*.1} {r*.32} 0 M{cx-r*.12} {cy+r*.33} q{r*.12} {-r*.08} {r*.24} 0", "#a8652c", 1)
    f += [ruta(f"M{cx-r*.24} {cy+r*.48} L{cx+r*.24} {cy+r*.48} C{cx+r*.28} {cy+r} {cx-r*.28} {cy+r} {cx-r*.24} {cy+r*.48} Z", f="#ef7f91", s=LIÑA, sw=1.3),
          ruta(f"M{cx} {cy+r*.56} L{cx} {cy+r*.78}", s="#c94f6a", sw=1)]
    return f


def sin_ollos_boca(formas, cx, cy, r):
    """Quita los ojos y la boca que traía la cara, para pintar otra."""
    def dentro(g):
        if g["t"] == "elipse":
            return abs(g["cx"] - cx) < r * .7 and -r * .35 < g["cy"] - cy < r * .75 and g["rx"] < r * .22 and g.get("f") != MEIXELA
        if g["t"] == "ruta":
            nums = [float(t) for t in g["d"].split() if not t.isalpha()]
            xs, ys = nums[0::2], nums[1::2]
            return all(abs(a - cx) < r * .72 for a in xs) and all(-r * .45 < b - cy < r * .8 for b in ys)
        return False
    return [g for g in formas if not dentro(g)]


def cara_limon(formas, x, chan_y, alto, **kw):
    cx, cy, e = cara_de(x, chan_y, alto, kw.get("inclina", 0), kw.get("cab", (0, 0)))
    return sin_ollos_boca(poner(formas), cx, cy, 20 * e) + careta(cx, cy, e)


def conto_107_s3_2():
    f = mercado()
    f += froiteiro(132, 92, 86, man_d=(118, 60), braco=1.1, mira=(-1, .2))
    f += mostrador(78, 70) + gallo(96, 66, .9)
    f += [poli([(116, 60), (136, 66), (134, 69), (114, 64)], f="#d9dee5", s=LIÑA, sw=1.2)] + tubo("M114 62 L106 58", "#8a5a34", 3) + man((116, 61), FROITEIRO["pel"], 4.4)
    f += nai107(20, 97, 78, mira=(1, .3), ollos="risa", boca="sorriso")
    x, al = 60, 70
    cx, cy, e = cara_de(x, 97, al)
    f += cara_limon(ruben(x, 97, al, man_d=(cx + 20, cy + 13), man_e=(40, 66), braco=1.2), x, 97, al)
    f += gallo(cx + 23, cy + 8, .8) + man((cx + 20, cy + 14), RUBEN["pel"], 4)
    f += liña(f"M{cx-22} {cy-6} l-6 -3 M{cx-22} {cy+2} l-7 1 M{cx-12} {cy-19} l-3 -5", "#e2574c", 1.8)
    return f


def conto_107_s3_3():
    f = mercado()
    f += nai107(34, 97, 82, mira=(1, .4), boca="sorriso", man_d=(44, 72))
    x, al = 74, 66
    cx, cy, e = cara_de(x, 98, al, inclina=7, cab=(4, 3))
    f += ruben(x, 98, al, inclina=7, cabeza=(4, 3), man_d=(102, 66), man_e=(64, 76), braco=1.25, mira=(1, .6), ollos="grandes", boca="recta")
    f += mostrador(94, 68)
    f += cunco_cereixas(112, 60) + gallo(144, 63, 1)
    f += man((101, 64), RUBEN["pel"], 3.8)
    for x0, y0 in ((109, 55), (106, 61)):
        f += liña(f"M{x0} {y0} q-4 -2 -6 1 q-2 3 -6 1", "#c2506a", 1.6)
    return f


def conto_107_s3_4():
    f = mercado() + mostrador(108, 74) + cunco_cereixas(134, 66)
    f += nai107(34, 97, 84, man_d=(57, 64), man_e=(16, 66), braco=1.2, mira=(1, .3), boca="sorriso")
    f += [poli([(8, 62), (22, 60), (26, 70), (12, 74)], f="#fbfaf7", s=LIÑA, sw=1.3)] + redondo(17, 66, 3, "#c98a5a", 1.2) + man((13, 71), NAI107["pel"], 4)
    x, al = 82, 66
    cx, cy, e = cara_de(x, 97, al)
    f += ruben(x, 97, al, man_e=(65, 66), braco=1.2, mira=(-1, .2), ollos="risa", boca="aberta")
    r = 20 * e
    f += [ruta(f"M{cx-r*.55} {cy+r*.34} Q{cx} {cy+r*1.1} {cx+r*.55} {cy+r*.34} Z", f="#8f1d2c", s=LIÑA, sw=1.5),
          ruta(f"M{cx-r*.44} {cy+r*.4} L{cx+r*.44} {cy+r*.4}", s=BRANCO, sw=2)]
    f += redondo(61, 59, 6, "#9c1230", 1.5) + redondo(61, 59, 2.6, "#f29aa8", 0)
    f += man((56, 64), NAI107["pel"], 3.8) + man((65, 66), RUBEN["pel"], 3.8)
    return f


def conto_107_s3_5():
    f = mercado()
    x, al = 50, 70
    cx, cy, e = cara_de(x, 97, al)
    r = 20 * e
    g = sin_ollos_boca(poner(ruben(x, 97, al, man_d=(76, 66), man_e=(28, 72), braco=1.25)), cx, cy, r)
    f += g
    for l in (-1, 1):
        f += liña(f"M{cx+l*r*.62} {cy-r*.1} L{cx+l*r*.24} {cy+r*.08} L{cx+l*r*.62} {cy+r*.22}", LIÑA, 1.7)
    f += liña(f"M{cx-r*.18} {cy+r*.22} q{r*.18} {-r*.14} {r*.36} 0 M{cx-r*.13} {cy+r*.36} q{r*.13} {-r*.1} {r*.26} 0", "#a8652c", 1.2)
    f += liña(f"M{cx-r*.3} {cy+r*.64} q{r*.15} {-r*.16} {r*.3} 0 q{r*.15} {r*.16} {r*.3} 0", "#8f1d2c", 1.6)
    f += limon(80, 63, .68) + man((76, 68), RUBEN["pel"], 4)
    f += mostrador(92, 70)
    f += amorodo(104, 61, 1.1)
    f += cunco_cereixas(134, 62) + limon(155, 65, .6)
    return f


def conto_107_s3_6():
    f = mercado()
    x = 112
    cx, cy, e = cara_adulta(x, 98, 90)
    r = 17 * e
    g = neno(FROITEIRO, x, 98, 90, man_d=(cx + 10, cy + 16), man_e=(cx - 10, cy + 16), braco=1.0)
    g = sin_ollos_boca(poner(g), cx, cy, r * 1.1)
    f += g
    for l in (-1, 1):
        f += liña(f"M{cx+l*9} {cy-6} L{cx+l*3} {cy-2.4} L{cx+l*9} {cy}", LIÑA, 1.8)
    f += limon(cx, cy + 14, .68) + bigote_gordo(cx, cy - 2.5, r * 1.15, arriba=True)
    f += man((cx - 9, cy + 16), FROITEIRO["pel"], 4.4) + man((cx + 9, cy + 16), FROITEIRO["pel"], 4.4)
    f += mostrador(86, 78)
    f += nai107(20, 97, 80, man_d=(32, 66), mira=(1, -.1), ollos="risa", boca="aberta") + man((32, 66), NAI107["pel"], 3.6)
    rx, al = 60, 60
    rcx, rcy, re = cara_de(rx, 97, al)
    f += ruben(rx, 97, al, man_d=(rcx + 5, rcy + 12), mira=(1, -.4), ollos="risa", boca="aberta", braco=1.2)
    f += man((rcx + 4, rcy + 11), RUBEN["pel"], 4.4)
    return f


# ------------------------------------------------------------ 108 · Vera
def aula(y=66):
    f = fondo("#fdeecb") + chao(y, "#d2a06a", "#9a6c3c")
    for xx, yy, c in ((16, 16, "#6b4bb0"), (148, 18, "#e2574c")):
        f += [rrect(xx - 10, yy - 10, 20, 22, 2, f=BRANCO, s=LIÑA, sw=1.3)] + nota_m(xx - 1, yy - 2, c)
    return f


def tambor(x, y, t=1.0):
    """(x, y) es el centro del parche."""
    return poner([ruta("M-16 0 L-16 18 C-16 26 16 26 16 18 L16 0 Z", f="#d8342c", s=LIÑA, sw=1.7),
                  ruta("M-16 3 L-8 20 L0 5 L8 20 L16 3", s="#ffd23f", sw=1.7),
                  elipse(0, 0, 16, 6, f="#fbf2de", s=LIÑA, sw=1.7)], e=t, dx=x, dy=y)


def palillo(a, b):
    return tubo(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", "#c98f55", 1.8) + redondo(b[0], b[1], 2.4, "#e0a54a", 1.2)


def maraca(x, y, xiro=0):
    f = [ruta("M-2 0 L-2 11 L2 11 L2 0 Z", f="#8a5a34", s=LIÑA, sw=1.2), ruta("M0 -14 C8 -14 9 0 0 2 C-9 0 -8 -14 0 -14 Z", f="#f2a51c", s=LIÑA, sw=1.5),
         ruta("M-6 -6 L6 -6", s="#d8342c", sw=2)]
    return xirar(f, xiro, x, y)


def guitarra(x, y, xiro=-30, t=1.0):
    f = [ruta("M4 -3 L30 -3 L30 3 L4 3 Z", f="#8a5a34", s=LIÑA, sw=1.3), ruta("M29 -5 L37 -5 L37 5 L29 5 Z", f="#5a3a2a", s=LIÑA, sw=1.2),
         ruta("M8 0 C8 -9 -2 -9 -4 -6 C-8 -13 -20 -10 -19 0 C-20 10 -8 13 -4 6 C-2 9 8 9 8 0 Z", f="#e0a54a", s=LIÑA, sw=1.6),
         ruta("M-5 -3 C0 -3 0 3 -5 3 C-10 3 -10 -3 -5 -3 Z", f="#5a3a2a"), ruta("M-14 -1 L30 -1 M-14 1.4 L30 1.4", s="#fbf2de", sw=.6)]
    return xirar(f, xiro, x, y, t)


def banqueta(x, y, w=22):
    return [rrect(x - w / 2 + 2, y, 3, 97 - y, 0, f="#a8652c", s=LIÑA, sw=1.1), rrect(x + w / 2 - 5, y, 3, 97 - y, 0, f="#a8652c", s=LIÑA, sw=1.1),
            rrect(x - w / 2, y - 2, w, 5, 2, f="#b9773f", s=LIÑA, sw=1.4)]


def vera(x, chan_y, alto=62, **kw):
    return neno(VERA, x, chan_y, alto, **kw)


def estrondo(x, y, r=20, n=7):
    return golpes(x, y, r, "#e2574c", n, -180, 0) + golpes(x, y, r + 9, "#f2a51c", n - 1, -170, -10)


def conto_108_s4_1():
    f = aula()
    f += neno(NENO108, 24, 96, 54, man_d=(40, 66), braco=1.2, mira=(1, 0), boca="o") + maraca(41, 63, 20) + man((40, 67), NENO108["pel"], 3.4)
    f += neno(NENA108, 136, 96, 54, man_e=(124, 76), man_d=(146, 72), braco=1.1, mira=(-1, 0), boca="o") + guitarra(134, 76, -35, .75) + man((124, 80), NENA108["pel"], 3.4) + man((146, 70), NENA108["pel"], 3.4)
    x = 80
    f += vera(x, 94, 66, man_e=(62, 55), man_d=(98, 55), braco=1.35, ollos="risa", boca="aberta")
    f += mesa_c(60, 100, 82) if False else banqueta(80, 88, 30)
    f += tambor(80, 70, 1.15) + palillo((62, 55), (71, 68)) + palillo((98, 55), (89, 68)) + man((62, 55), VERA["pel"], 3.8) + man((98, 55), VERA["pel"], 3.8)
    f += golpes(80, 70, 27, "#e2574c", 3, 160, 200) + golpes(80, 70, 27, "#e2574c", 3, -20, 20) + estrondo(80, 14, 6, 4)
    return f


def conto_108_s4_2():
    f = aula()
    f += neno(NENO108, 24, 96, 56, man_d=(42, 60), braco=1.25, mira=(1, .2), ollos="preocupado", boca="triste") + maraca(43, 56, 35) + man((42, 61), NENO108["pel"], 3.4)
    f += liña("M52 46 q5 3 3 9 M34 46 q-4 3 -2 8", "#6b6478", 1.4)
    x, al = 70, 62
    cx, cy, e = cara_de(x, 95, al, sentada=True)
    f += banqueta(70, 88, 26)
    f += sentado(NENA108, x, 95, al, man_e=(cx - 14, cy + 1), man_d=(cx + 14, cy + 1), braco=1.2, ollos="pechados", boca="triste")
    f += guitarra(x + 2, 83, -12, .85)
    f += man((cx - 14, cy), NENA108["pel"], 5) + man((cx + 14, cy), NENA108["pel"], 5)
    f += vera(128, 94, 60, man_e=(110, 58), man_d=(144, 55), braco=1.35, ollos="risa", boca="aberta") + banqueta(128, 88, 28)
    f += tambor(126, 72, 1.05) + palillo((110, 58), (118, 70)) + palillo((144, 55), (135, 69)) + man((110, 58), VERA["pel"], 3.6) + man((144, 55), VERA["pel"], 3.6)
    f += estrondo(126, 56, 28, 6) if False else golpes(127, 33, 10, "#e2574c", 5, -180, 0) + golpes(127, 33, 21, "#f2a51c", 5, -170, -10) + golpes(126, 72, 27, "#e2574c", 4, 150, 210)
    return f


def mestra(x, chan_y=97, alto=84, **kw):
    return neno(MESTRA, x, chan_y, alto, lentes=True, **kw)


def conto_108_s4_3():
    f = aula()
    x = 40
    f += mestra(x, 97, 82, man_d=(64, 16), man_e=(28, 68), braco=1.4, mira=(1, .2), boca="aberta")
    f += man_aberta(65, 13, .42, MESTRA["pel"])
    f += frecha("M80 24 L80 8", [(80, 2), (76, 9), (84, 9)], "#3c8dd9", 2)
    f += banqueta(112, 88, 26)
    f += sentado(VERA, 112, 95, 66, man_e=(94, 68), man_d=(130, 68), braco=1.25, mira=(-1, -1), boca="recta", ollos="grandes", pe_e=(94, 95), pe_d=(130, 95))
    f += tambor(112, 76, .95) + palillo((94, 68), (86, 56)) + palillo((130, 68), (138, 56)) + man((94, 68), VERA["pel"], 3.8) + man((130, 68), VERA["pel"], 3.8)
    return f


def conto_108_s4_4():
    f = aula()
    f += mestra(28, 97, 82, man_d=(52, 16), man_e=(16, 68), braco=1.4, mira=(1, .3), boca="sorriso")
    f += man_aberta(53, 13, .42, MESTRA["pel"])
    x, al = 104, 70
    cx, cy, e = cara_de(x, 95, al, cab=(0, 3), sentada=True)
    f += banqueta(104, 88, 28)
    f += sentado(VERA, x, 95, al, cabeza=(0, 3), man_e=(86, 70), man_d=(122, 70), braco=1.25, mira=(0, 1), boca="recta", pe_e=(84, 95), pe_d=(124, 95))
    f += bochechas(cx, cy - 1, e)
    f += tambor(104, 79, .8)
    f += man((86, 70), VERA["pel"], 4) + man((122, 70), VERA["pel"], 4)
    f += dedo((86, 70), (95, 77), VERA["pel"], 3) + dedo((122, 70), (113, 77), VERA["pel"], 3)
    f += liña(f"M{cx-22} {cy+14} q-3 -3 0 -7 M{cx+22} {cy+14} q3 -3 0 -7", "#6b6478", 1.5)
    f += redondo(95, 78, 1.2, "#3c8dd9", 0) + redondo(113, 78, 1.2, "#3c8dd9", 0) + liña("M88 77 q-2 2 0 4 M120 77 q2 2 0 4", "#3c8dd9", 1.2)
    f += pinga(cx + 20, cy - 8, .55)
    return f


def conto_108_s4_5():
    f = aula()
    f += mestra(16, 97, 80, man_d=(34, 48), braco=1.1, mira=(1, .2), ollos="risa", boca="aberta")
    f += man_aberta(36, 45, .34, MESTRA["pel"])
    f += vera(68, 94, 60, man_e=(52, 60), man_d=(84, 60), braco=1.3, ollos="risa", boca="aberta") + banqueta(68, 88, 26)
    f += tambor(68, 72, 1) + palillo((52, 60), (61, 71)) + palillo((84, 60), (75, 71)) + man((52, 60), VERA["pel"], 3.6) + man((84, 60), VERA["pel"], 3.6)
    f += neno(NENO108, 108, 96, 54, man_d=(122, 62), braco=1.2, ollos="risa", boca="aberta") + maraca(123, 58, 30) + man((122, 63), NENO108["pel"], 3.4)
    f += liña("M132 44 q5 3 3 9", "#6b6478", 1.4)
    f += neno(NENA108, 144, 96, 54, man_e=(134, 76), man_d=(154, 70), braco=1.1, ollos="risa", boca="aberta") + guitarra(143, 76, -35, .7) + man((134, 80), NENA108["pel"], 3.4) + man((153, 69), NENA108["pel"], 3.4)
    f += nota_m(50, 22) + nota_m(112, 24, "#3f8a4a") + nota_m(138, 38, "#e2574c") + nota_m(86, 30, "#f2a51c")
    return f


def lentes_baixas(cx, y, r):
    return [elipse(cx - r * .38, y, r * .3, r * .24, f="#dff2ff88", s="#8a5a34", sw=2), elipse(cx + r * .38, y, r * .3, r * .24, f="#dff2ff88", s="#8a5a34", sw=2),
            ruta(f"M{cx-r*.08} {y} Q{cx} {y-r*.08} {cx+r*.08} {y}", s="#8a5a34", sw=2), ruta(f"M{cx-r*.68} {y} L{cx-r*.95} {y-r*.35} M{cx+r*.68} {y} L{cx+r*.95} {y-r*.35}", s="#8a5a34", sw=1.6)]


def conto_108_s4_6():
    f = aula()
    x, al = 62, 88
    cx, cy, e = cara_adulta(x, 95, al, sentada=True)
    r = 17 * e
    f += banqueta(62, 86, 30)
    f += sentado(MESTRA, x, 95, al, man_e=(40, 63), man_d=(85, 56), braco=1.15, mira=(0, -.3), ollos="grandes", boca="o", pe_e=(40, 95), pe_d=(84, 95))
    # la trenza, volando
    for k in range(4):
        f += redondo(cx - r - 5 - k * 6, cy - 2 - k * 4 + (k % 2) * 2, 4.6 - k * .4, MESTRA["cor_pelo"], 1.4)
    f += lentes_baixas(cx, cy + r * .42, r)
    f += tambor(63, 73, 1) + palillo((40, 63), (52, 72)) + palillo((85, 56), (74, 69))
    f += man((40, 63), MESTRA["pel"], 4.2) + man((85, 56), MESTRA["pel"], 4.2)
    f += liña("M92 50 q6 8 2 18 M98 48 q8 10 3 24 M30 56 q-6 7 -3 16", "#6b6478", 1.6)
    f += vera(128, 96, 62, man_d=(148, 36), man_e=(116, 70), braco=1.4, mira=(-1, .2), ollos="risa", boca="aberta") + man_aberta(149, 33, .34, VERA["pel"])
    return f


# ------------------------------------------------------------ 109 · Ánxel
def cometa(x, y, xiro=0, t=1.0, cola=None):
    f = [poli([(0, -17), (12, 0), (0, 0)], f="#2f7fe0", s=LIÑA, sw=1.5), poli([(0, -17), (-12, 0), (0, 0)], f="#ffd23f", s=LIÑA, sw=1.5),
         poli([(-12, 0), (0, 19), (0, 0)], f="#2f7fe0", s=LIÑA, sw=1.5), poli([(12, 0), (0, 19), (0, 0)], f="#ffd23f", s=LIÑA, sw=1.5)]
    return xirar(f, xiro, x, y, t)


def cola(pts, cor="#d8342c"):
    d = f"M{pts[0][0]} {pts[0][1]}"
    for i in range(1, len(pts)):
        a, b = pts[i - 1], pts[i]
        d += f" Q{(a[0]+b[0])/2+(3 if i % 2 else -3)} {(a[1]+b[1])/2} {b[0]} {b[1]}"
    f = [ruta(d, s=LIÑA, sw=1.3)]
    for i, (x, y) in enumerate(pts[1:]):
        c = ("#d8342c", "#3f9a5e", "#8e5bc0")[i % 3]
        f += [poli([(x, y), (x - 5, y - 3.4), (x - 5, y + 3.4)], f=c, s=LIÑA, sw=1), poli([(x, y), (x + 5, y - 3.4), (x + 5, y + 3.4)], f=c, s=LIÑA, sw=1)]
    return f


def chuvia_forte(x0, x1, y0, y1):
    f = []
    j = 0
    y = y0
    while y < y1 - 7:
        x = x0 + 3 + (j % 2) * 4
        while x < x1 - 2:
            f.append(ruta(f"M{x} {y} L{x-2.4} {y+7}", s="#3f6fa8", sw=1.5))
            x += 9
        y += 10
        j += 1
    return f


def nubarron(x, y, t=1.0):
    return poner([elipse(-14, 3, 13, 9, f="#5b6472"), elipse(2, -4, 16, 13, f="#5b6472"), elipse(17, 4, 13, 9, f="#5b6472"), rrect(-16, 3, 34, 9, 4, f="#5b6472")], e=t, dx=x, dy=y)


def sol_g(x, y, r=11):
    return golpes(x, y, r + 2.4, "#f2a51c", 10, 0, 324) + redondo(x, y, r, "#ffd23f", 1.6, "#f2a51c")


def anxel(x, chan_y, alto=62, **kw):
    return neno(ANXEL, x, chan_y, alto, **kw)


def nai109(x, chan_y=97, alto=84, **kw):
    return neno(NAI109, x, chan_y, alto, **kw)


def conto_109_s1_1():
    f = fondo("#f6e3c8") + chao(80, "#c9975f", "#8f6236")
    f += [rrect(96, 6, 52, 74, 1, f="#9fb2c8", s="#a8703c", sw=4)] + chuvia_forte(98, 146, 10, 80)
    f += [poli([(148, 6), (158, 12), (158, 86), (148, 80)], f="#b9773f", s=LIÑA, sw=1.6)]
    x = 78
    f += nai109(28, 97, 84, man_d=(44, 68), man_e=(16, 68), mira=(1, .1), boca="o")
    f += [poli([(14, 64), (46, 64), (42, 80), (18, 80)], f="#c98f55", s=LIÑA, sw=1.6), elipse(23, 63, 8, 5, f="#fbfaf7", s=LIÑA, sw=1.2), elipse(36, 62, 9, 6, f="#8fc8e8", s=LIÑA, sw=1.2)]
    f += man((16, 68), NAI109["pel"], 3.6) + man((44, 68), NAI109["pel"], 3.6)
    f += anxel(x, 97, 60, man_d=(98, 68), man_e=(64, 76), braco=1.25, mira=(1, -.5), ollos="grandes", boca="o")
    f += cometa(104, 58, 12, 1.1) + cola([(108, 78), (114, 86), (106, 92)]) + man((98, 68), ANXEL["pel"], 3.8)
    return f


def fiestra_109(nube_x, molla=True):
    f = fondo("#f6e3c8") + chao(84, "#c9975f", "#8f6236")
    f += [rrect(62, 6, 90, 66, 2, f="#b9c9da", s="#a8703c", sw=4),
          rrect(108, 48, 30, 22, 0, f="#e8c9a0", s=LIÑA, sw=1.3), poli([(104, 49), (123, 34), (142, 49)], f="#c8645c", s=LIÑA, sw=1.3), rrect(118, 55, 10, 15, 0, f="#8a5a34", s=LIÑA, sw=1)]
    f += nubarron(nube_x, 22, 1.05)
    return f


def conto_109_s1_2():
    f = fiestra_109(112)
    f += chuvia_forte(66, 150, 38, 48)
    for x, y in ((70, 12), (84, 44), (76, 62), (146, 14), (142, 40), (94, 56)):
        f += pinga(x, y, .45)
    f += [rrect(56, 72, 102, 7, 1, f="#c98f55", s=LIÑA, sw=1.5)]
    f += lua_icona(140, 74, 30, ollos="abertos", cabeza=-14)
    f += anxel(44, 97, 66, man_d=(80, 40), man_e=(30, 72), braco=1.55, mira=(1, -.8), boca="aberta")
    f += dedo((80, 40), (91, 32), ANXEL["pel"], 3.8) + man((80, 40), ANXEL["pel"], 4)
    f += cometa(16, 66, -14, 1) + cola([(12, 84), (20, 90), (10, 96)])
    return f


def conto_109_s1_3():
    f = fiestra_109(130)
    f += frecha("M100 20 L110 20", [(115, 20), (108, 16), (108, 24)], "#6b6478", 2)
    x, al = 40, 64
    f += anxel(x, 92, al, man_d=(68, 52), man_e=(56, 60), braco=1.35, mira=(1, .8), ollos="abertos", boca="recta")
    f += mesa_c(30, 128, 78)
    f += [poli([(82, 62), (96, 62), (94, 78), (84, 78)], f="#dff2ff", s=LIÑA, sw=1.5), poli([(83.4, 70), (94.6, 70), (94, 77), (84, 77)], f="#5fb4dc")]
    cubo = [poli([(-11, -10), (11, -10), (8, 10), (-8, 10)], f="#d8342c", s=LIÑA, sw=1.7), elipse(0, -10, 11, 3.4, f="#5fb4dc", s=LIÑA, sw=1.5)]
    f += xirar([cubo[0]], 58, 70, 50) + xira([cubo[1]], 90, 0, 0) if False else []
    f += xirar([poli([(-11, -10), (11, -10), (8, 10), (-8, 10)], f="#d8342c", s=LIÑA, sw=1.7), poli([(-11, -10), (11, -10), (10, -6.6), (-10, -6.6)], f="#5fb4dc", s=LIÑA, sw=1.2)], 62, 74, 50)
    f += [ruta("M84 52 Q90 55 89 70", s="#3f7fa0", sw=3.6), ruta("M84 52 Q90 55 89 70", s="#5fb4dc", sw=2.2)]
    f += man((68, 55), ANXEL["pel"], 3.8) + man((70, 44), ANXEL["pel"], 3.8)
    return f


def iris(x, y, r, g=4):
    f = []
    for k, c in enumerate(("#e23c32", "#f28c28", "#ffd23f", "#3f9a5e", "#2f7fe0", "#8e5bc0")):
        q = r - k * g
        f.append(ruta(f"M{x-q} {y} C{x-q} {y-q*1.32} {x+q} {y-q*1.32} {x+q} {y}", s=c, sw=g + .4))
    return f


def xardin(ceo="#bfe6f5", y=72):
    return fondo(ceo) + [rrect(0, y, 160, 100 - y, 0, f="#8cc26a"), ruta(f"M0 {y} L160 {y}", s="#5f8a3f", sw=2)]


def conto_109_s1_4():
    f = xardin() + iris(62, 72, 54, 3.6) + sol_g(20, 18, 10) + nubarron(146, 16, .55) + [rrect(0, 72, 160, 28, 0, f="#8cc26a"), ruta("M0 72 L160 72", s="#5f8a3f", sw=2)]
    for x, y, rx in ((30, 94, 17), (104, 84, 13)):
        f += [elipse(x, y, rx, 3.6, f="#86c4e0", s="#5f8fc0", sw=1.2)]
    f += cometa(126, 24, 28, 1.05)
    f += liña("M119 38 Q96 52 74 68", LIÑA, .9) + cola([(119, 40), (126, 52), (118, 62), (128, 72)])
    f += anxel(58, 95, 62, inclina=5, man_d=(74, 68), man_e=(38, 70), braco=1.3, pe_e=(42, 90), pe_d=(72, 94), mira=(1, -1), ollos="risa", boca="aberta") + man((74, 68), ANXEL["pel"], 3.8)
    f += lua_icona(145, 90, 32, pose="salto", ollos="contentos", espello=True) + [elipse(145, 97, 10, 2, f="#00000033")]
    f += liña("M18 70 l10 0 M16 78 l12 0", "#6b6478", 1.6)
    return f


def sabana(x, y, w=22, h=30):
    return [ruta(f"M{x-w/2} {y} L{x+w/2} {y} L{x+w/2+1} {y+h} Q{x+w/4} {y+h-4} {x} {y+h} Q{x-w/4} {y+h+4} {x-w/2-1} {y+h} Z", f=BRANCO, s=LIÑA, sw=1.5),
            rrect(x - w / 2 + 2, y - 3, 3, 7, 1, f="#c98f55", s=LIÑA, sw=.8), rrect(x + w / 2 - 5, y - 3, 3, 7, 1, f="#c98f55", s=LIÑA, sw=.8)]


def conto_109_s1_5():
    f = xardin() + sol_g(14, 14, 7) + nubarron(134, 18, 1.05)
    f += frecha("M112 30 L100 34", [(95, 36), (101, 30), (103, 38)], "#5b6472", 2.2)
    f += liña("M0 34 Q40 40 82 34", LIÑA, 1.1) + sabana(14, 36, 18, 30) + sabana(66, 37, 20, 30)
    f += nai109(40, 96, 78, man_e=(29, 40), man_d=(54, 40), braco=1.2, mira=(1, 0), boca="sorriso")
    f += sabana(41, 40, 20, 12) + man((30, 40), NAI109["pel"], 3.6) + man((53, 40), NAI109["pel"], 3.6)
    f += cometa(84, 14, -20, .75) + liña("M88 27 L97 66", LIÑA, .9) + cola([(80, 28), (86, 38), (78, 46)])
    f += anxel(108, 96, 60, man_e=(97, 66), man_d=(132, 48), braco=1.4, mira=(1, -1), ollos="grandes", boca="aberta")
    f += man((97, 66), ANXEL["pel"], 3.6) + dedo((132, 48), (137, 40), ANXEL["pel"], 3.4) + man((132, 48), ANXEL["pel"], 3.6)
    return f


def conto_109_s1_6():
    f = xardin("#a9b8ca") + nubarron(36, 12, 1.1) + nubarron(112, 10, 1.25) + chuvia_forte(0, 160, 26, 100)
    # mamá, entera bajo la sábana: solo asoman la manga naranja y los zapatos
    for px in (45, 63):
        f += [elipse(px, 95, 8, 4, f="#7a4a24", s=LIÑA, sw=1.5)]
    f += tubo("M68 60 Q86 64 92 54", "#ee8a2b", 7) + redondo(93, 52, 4, NAI109["pel"], 1.4)
    f += [ruta("M54 16 C36 16 36 36 34 54 C32 70 24 82 28 92 Q36 86 42 92 Q50 86 56 93 Q64 86 70 92 Q76 86 82 90 C80 76 76 66 76 50 C74 32 72 16 54 16 Z", f=BRANCO, s=LIÑA, sw=1.9)]
    f += liña("M46 44 Q44 64 40 80 M64 40 Q66 62 68 78", "#c9d2de", 1.4)
    f += anxel(122, 96, 64, man_e=(107, 70), man_d=(136, 72), braco=1.2, mira=(-1, -.2), ollos="risa", boca="aberta", inclina=-3)
    f += cometa(142, 68, 40, .85) + cola([(134, 82), (144, 88), (136, 95)]) + man((136, 72), ANXEL["pel"], 3.8) + man((107, 70), ANXEL["pel"], 3.8)
    return f


def xira2(formas, graos, x, y, t=1.0):
    """Como xirar, pero admite elipses (se mueve el centro) y rectángulos."""
    a = math.radians(graos)
    f = []
    for g in formas:
        if g["t"] == "elipse":
            f += poner([dict(g, cx=g["cx"] * math.cos(a) - g["cy"] * math.sin(a), cy=g["cx"] * math.sin(a) + g["cy"] * math.cos(a))], e=t, dx=x, dy=y)
        else:
            f += xirar([g], graos, x, y, t)
    return f


# ------------------------------------------------------------ 110 · Xulia
XULIA = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#7a4a24", roupa="#fbfaf7", peto="#8e5bc0", pantalon="#8e5bc0", zapatos="#d8342c")
IRMAN = dict(pel="#f8cfa8", pelo="curto", cor_pelo="#f2cb55", roupa="#9ed0ee", puntos="#2f6fc4", pantalon="#9ed0ee", zapatos="#f8cfa8")
VERDE = "#3f9a4e"


def terraza():
    f = fondo("#cfeaf7") + [rrect(0, 72, 160, 28, 0, f="#d9a67c"), ruta("M0 72 L160 72", s="#9c6b48", sw=2), ruta("M0 86 L160 86", s="#c08d66", sw=1)]
    for x in range(8, 160, 20):
        f += [rrect(x, 50, 3.4, 22, 1, f="#fbfaf7", s="#8a8f99", sw=1)]
    return f + [rrect(0, 46, 160, 5, 1, f="#fbfaf7", s="#8a8f99", sw=1.2)]


def folha(x, y, l, t=1.0):
    return [ruta(f"M{x} {y} C{x+l*4*t} {y-9*t} {x+l*13*t} {y-8*t} {x+l*15*t} {y-3*t} C{x+l*11*t} {y+3*t} {x+l*4*t} {y+3*t} {x} {y} Z", f="#5fbf5a", s=LIÑA, sw=1.2)]


def flor(x, y, r):
    f = []
    for k in range(6):
        a = math.tau * k / 6
        f += redondo(round(x + math.cos(a) * r * .75, 2), round(y + math.sin(a) * r * .75, 2), r * .52, "#e23c32", 1.2)
    return f + redondo(x, y, r * .46, "#ffd23f", 1.1)


def maceta(x, chan, t=1.0, estado="terra"):
    f = []
    y = -22
    if estado == "brote":
        f += [ruta("M0 -22 C0 -32 2 -38 9 -36 C13 -34 12 -30 10 -29", s=LIÑA, sw=4.6), ruta("M0 -22 C0 -32 2 -38 9 -36 C13 -34 12 -30 10 -29", s="#5fbf5a", sw=2.8)]
    elif estado in ("duas", "tres", "flor"):
        alto = {"duas": 40, "tres": 46, "flor": 52}[estado]
        f += [ruta(f"M0 -22 L0 {-alto}", s=LIÑA, sw=4), ruta(f"M0 -22 L0 {-alto}", s=VERDE, sw=2.4)]
        f += folha(0, -31, -1) + folha(0, -34, 1)
        if estado != "duas":
            f += folha(0, -43, -1, .85)
        if estado == "flor":
            f += flor(0, -57, 10)
    elif estado == "chupete":
        f += [elipse(0, -28, 6, 6.4, s=LIÑA, sw=4.6), elipse(0, -28, 6, 6.4, s="#35b558", sw=2.6)]
    f += [ruta("M-16 -20 L16 -20 L11 0 L-11 0 Z", f="#ee8a2b", s=LIÑA, sw=1.7), rrect(-18, -24, 36, 6, 2, f="#f59a3c", s=LIÑA, sw=1.5),
          ruta("M-14 -23.6 Q0 -28 14 -23.6 Z", f="#6b4423", s=LIÑA, sw=1)]
    return poner(f, e=t, dx=x, dy=chan)


def regadeira(x, y, xiro=0, t=1.0):
    f = [ruta("M-9 -8 L9 -8 L9 8 L-9 8 Z", f="#2f9fb8", s=LIÑA, sw=1.6), ruta("M8 2 L21 -7 L23 -3 L9 7 Z", f="#2f9fb8", s=LIÑA, sw=1.4),
         ruta("M-9 -6 C-20 -8 -20 8 -9 6", s=LIÑA, sw=4), ruta("M-9 -6 C-20 -8 -20 8 -9 6", s="#2f9fb8", sw=2)]
    return xirar(f, xiro, x, y, t)


def folio(x, y, estado, w=22, h=30):
    """Un dibujo de la maceta; (x, y) es el centro de arriba."""
    f = [rrect(x - w / 2, y, w, h, 1, f=BRANCO, s=LIÑA, sw=1.4)]
    if estado:
        t = {"terra": .62, "brote": .6, "duas": .52, "tres": .5, "flor": .4}[estado] * w / 22
        f += maceta(x, y + h - 3, t, estado)
    return f


def xulia(x, chan_y, alto=60, **kw):
    return neno(XULIA, x, chan_y, alto, **kw)


def conto_110_s2_1():
    f = terraza()
    f += pensa(122, 24, 29, 21, desde=(74, 42), dentro=flor(122, 20, 13) + liña("M122 32 L122 44", VERDE, 2.4))
    f += maceta(108, 94, 1.15)
    x = 52
    f += xulia(x, 96, 62, inclina=5, man_d=(74, 62), man_e=(38, 72), braco=1.3, mira=(1, .8), boca="sorriso")
    f += regadeira(82, 58, 22) + man((73, 61), XULIA["pel"], 4)
    for a, b in ((103, 56), (106, 61), (101, 63), (108, 66), (104, 69)):
        f += pinga(a, b, .35)
    return f


def conto_110_s2_2():
    f = terraza()
    x, al = 42, 70
    f += xulia(x, 97, al, man_d=(66, 66), man_e=(38, 74), braco=1.3, mira=(1, .9), ollos="enfadado", boca="triste")
    f += mesa_c(16, 112, 76)
    f += folio(76, 42, "terra", 34, 36)
    f += tubo("M64 70 L71 62", "#ffd23f", 2.4) + man((63, 71), XULIA["pel"], 4) + man((56, 74), XULIA["pel"], 4)
    f += maceta(136, 94, 1.3)
    return f


def conto_110_s2_3():
    f = terraza()
    f += folio(122, 14, "terra", 24, 28) + folio(148, 14, "terra", 20, 28)
    f += maceta(100, 97, 1.5, "brote")
    x = 50
    f += xulia(x, 98, 70, inclina=11, cabeza=(6, 4), man_e=(44, 78), man_d=(80, 74), braco=1.3, mira=(1, .8), ollos="grandes", boca="o")
    f += man((79, 74), XULIA["pel"], 4)
    f += golpes(112, 48, 9, "#f2a51c", 4, -110, 20)
    return f


def parede():
    return fondo("#fdeecb") + chao(84, "#d2a06a", "#9a6c3c") + liña("M2 10 L158 10", "#a8703c", 1.6)


def conto_110_s2_4():
    f = parede()
    for x, e in ((13, "terra"), (36, "brote"), (59, "duas"), (82, "tres")):
        f += folio(x, 18, e, 20, 28) + redondo(x, 18, 1.8, "#e23c32", .8)
    f += [rrect(95, 18, 20, 28, 1, f="#fdeecb", s="#a8703c", sw=1.2)]
    for k in range(3):
        f += liña(f"M{99+k*5.4} 18 l2.4 0 M{99+k*5.4} 46 l2.4 0", BRANCO, 2)
    f += xulia(136, 97, 64, man_e=(117, 48), man_d=(148, 74), braco=1.5, mira=(-1, -.6), ollos="pensa", boca="sorriso")
    f += dedo((117, 48), (110, 40), XULIA["pel"], 3.4) + man((117, 48), XULIA["pel"], 4)
    return f


def conto_110_s2_5():
    f = parede()
    for x, e in ((12, "terra"), (33, "brote"), (54, "duas"), (75, "tres")):
        f += folio(x, 18, e, 19, 28) + redondo(x, 18, 1.8, "#e23c32", .8)
    f += folio(102, 18, "flor", 24, 30) + redondo(102, 18, 1.8, "#e23c32", .8)
    f += xulia(136, 97, 64, man_e=(113, 45), man_d=(148, 74), braco=1.6, mira=(-1, -.6), ollos="risa", boca="aberta")
    f += man((113, 45), XULIA["pel"], 4.2)
    f += maceta(50, 99, .74, "flor")
    return f


def conto_110_s2_6():
    f = terraza()
    f += xulia(34, 92, 62, man_e=(24, 72), man_d=(48, 70), mira=(1, .3), ollos="risa", boca="aberta")
    x, al = 80, 58
    f += sentado(IRMAN, x, 95, al, man_e=(66, 78), man_d=(100, 74), braco=1.35, mira=(1, .5), ollos="abertos", boca="recta", pe_e=(60, 95), pe_d=(100, 95))
    f += regadeira(109, 70, 10, .95) + man((99, 72), IRMAN["pel"], 4)
    f += maceta(136, 95, 1.35, "chupete")
    return f


# ------------------------------------------------------------ 111 · Bieito
BIEITO = dict(pel="#f8cfa8", pelo="rizos", cor_pelo="#f2cb55", roupa="#8fd3f0", pantalon="#8a5a34", zapatos="#d8342c", curtas=True)
PAPA111 = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#5b3418", roupa="#f28c28", pantalon="#3f9a5e", zapatos="#7a4a24", curtas=True, manga_curta=True)


def parque():
    return fondo("#bfe6f5") + [rrect(0, 68, 160, 32, 0, f="#8cc26a"), ruta("M0 68 L160 68", s="#5f8a3f", sw=2)]


def floriña(x, y, cor="#ffd23f", t=1.0):
    f = [ruta("M0 0 L0 14", s=VERDE, sw=2)]
    for a, b in ((0, -4), (4, -1), (2.5, 3.5), (-2.5, 3.5), (-4, -1)):
        f += redondo(a, b, 3, cor, 1)
    return poner(f + redondo(0, 0, 2.2, "#e07b1c", .8), e=t, dx=x, dy=y)


def borboleta(x, y, t=1.0, xiro=0):
    f = []
    for l in (-1, 1):
        f += [ruta(f"M0 -2 C{l*6} -14 {l*17} -13 {l*15} -4 C{l*14} 1 {l*7} 2 0 1 Z", f="#f58a1f", s=LIÑA, sw=1.4),
              ruta(f"M0 1 C{l*8} 1 {l*14} 5 {l*10} 11 C{l*6} 14 {l*2} 9 0 3 Z", f="#ffb52e", s=LIÑA, sw=1.4),
              elipse(l * 9.5, -6, 2.4, 2.4, f=BRANCO), elipse(l * 7, 6.4, 1.6, 1.6, f=BRANCO),
              ruta(f"M0 -6 C{l*2} -11 {l*3} -12 {l*5} -13", s=LIÑA, sw=1), elipse(l * 5, -13, 1, 1, f=LIÑA)]
    f += [elipse(0, 2, 1.9, 8.4, f="#4a2d1a", s=LIÑA, sw=.8)]
    return xira2(f, xiro, x, y, t)


def puntos_voo(pts, cor="#6b6478"):
    return [elipse(a, b, 1.1, 1.1, f=cor) for a, b in pts]


def bieito(x, chan_y, alto=62, **kw):
    return neno(BIEITO, x, chan_y, alto, **kw)


def conto_111_s3_1():
    f = parque()
    for x, y in ((132, 66), (145, 72), (154, 63), (122, 76)):
        f += floriña(x, y, t=1.2)
    f += bieito(52, 94, 64, inclina=8, man_e=(82, 62), man_d=(92, 49), braco=1.4, pe_e=(32, 88), pe_d=(66, 94), mira=(1, -.6), ollos="risa", boca="aberta")
    f += man_aberta(94, 48, .26, BIEITO["pel"]) + man_aberta(84, 61, .26, BIEITO["pel"])
    f += liña("M14 68 l12 0 M10 78 l14 0", "#6b6478", 1.8)
    f += puntos_voo(((100, 46), (104, 40), (110, 38), (115, 42), (119, 40), (123, 34))) + borboleta(137, 28, 1.05, 22)
    return f


def conto_111_s3_2():
    f = parque()
    f += [rrect(116, 46, 10, 40, 1, f="#8a5a34", s=LIÑA, sw=1.6)]
    for a, b, r in ((106, 42, 15), (136, 44, 15), (121, 34, 18)):
        f += redondo(a, b, r, "#4f9a45", 1.8)
    f += borboleta(112, 15, .8, 18) + puntos_voo(((86, 30), (91, 25), (95, 21), (100, 19)))
    f += liña("M34 89 q6 3 12 0 M60 89 q6 3 12 0", "#6b6478", 1.6)
    f += bieito(52, 88, 62, man_d=(77, 27), man_e=(36, 66), braco=1.5, pe_e=(46, 87), pe_d=(60, 87), mira=(1, -1), ollos="grandes", boca="o")
    f += man_aberta(78, 25, .28, BIEITO["pel"]) + liña("M89 27 q3 4 0 9 M68 16 q-3 4 0 8", "#6b6478", 1.4)
    return f


def formiga(x, y, t=1.0):
    f = []
    for a in (-6, 0, 6):
        f += [ruta(f"M{a*.6} 0 L{a-2} 7 M{a*.6} 0 L{a+3} 6", s=NEGRO, sw=1.2)]
    f += [elipse(-7, 0, 5.4, 4, f=NEGRO), elipse(0, -.5, 3.2, 2.8, f=NEGRO), elipse(6.5, -2, 3.8, 3.6, f=NEGRO),
          ruta("M8 -5 Q9 -10 13 -10 M6 -5.4 Q5 -10 8 -12", s=NEGRO, sw=1), elipse(8, -2.6, .9, .9, f=BRANCO)]
    return poner(f, e=t, dx=x, dy=y)


def conto_111_s3_3():
    f = parque()
    f += sentado(BIEITO, 42, 95, 66, inclina=8, cabeza=(4, 3), man_e=(34, 82), man_d=(64, 82), braco=1.2, mira=(1, .8), ollos="grandes", boca="sorriso")
    f += [ruta("M68 96 C64 76 80 62 104 60 C132 58 152 74 150 96 Z", f="#aab0ba", s=LIÑA, sw=2), ruta("M86 74 q10 -8 24 -6", s="#c9ced6", sw=3)]
    f += formiga(101, 58, 1.35)
    f += pensa(106, 20, 20, 16, desde=(68, 36), dentro=redondo(106, 16, 8.4, "#ffd23f", 1.5) + [rrect(102.5, 23, 7, 7, 1, f="#9aa3b0", s=LIÑA, sw=1)] + golpes(106, 16, 10.5, "#f2a51c", 5, -180, 0))
    return f


def conto_111_s3_4():
    f = parque()
    x, al = 70, 70
    cx, cy, e = cara_de(x, 92, al)
    f += [elipse(x, 32, 44, 15, s="#6b647866", sw=1.2)]
    f += puntos_voo([(round(x + 46 * math.cos(a / 10), 1), round(33 + 17 * math.sin(a / 10), 1)) for a in range(-2, 36, 4)])
    f += bieito(x, 92, al, man_e=(x - 15, 73), man_d=(x + 15, 73), pe_e=(x - 5, 90), pe_d=(x + 5, 90), mira=(1, -.5), ollos="preocupado", boca="recta")
    f += redondo(cx, cy + 5 * e, 2.4, "#f28f86", 1)
    f += liña(f"M{cx-2.4} {cy+1.6*e} q2.4 -1.6 4.8 0", "#a8652c", 1.1)
    f += liña(f"M{cx+6} {cy+3*e} l5 -2 M{cx+7} {cy+6*e} l5 0 M{cx-6} {cy+3*e} l-5 -2 M{cx-7} {cy+6*e} l-5 0", "#e2574c", 1.2)
    for px in (x - 11, x + 11):
        f += liña(f"M{px-5} {94} l-3 2 M{px} {95.4} l0 2 M{px+5} {94} l3 2", "#6b6478", 1.3)
    f += borboleta(126, 30, 1, 30)
    return f


def conto_111_s3_5():
    f = parque()
    x, al = 80, 100
    f += bieito(x, 114, al, cabeza=(0, 5), man_e=(48, 92), man_d=(112, 92), mira=(0, 1), ollos="abertos", boca="sorriso")
    f += borboleta(x, 76, 1.25)
    f += liña("M58 68 q-4 6 0 13 M102 68 q4 6 0 13", "#6b6478", 1.4)
    return f


def xeado(x, y):
    return [poli([(x - 7, y - 4), (x + 7, y - 4), (x, y + 13)], f="#e0a54a", s=LIÑA, sw=1.5), ruta(f"M{x-4} {y} L{x+3} {y+7} M{x+4} {y} L{x-3} {y+7}", s="#a8652c", sw=.9),
            ruta(f"M{x-9} {y-4} C{x-11} {y-18} {x+11} {y-18} {x+9} {y-4} Q{x+6} {y+3} {x+3} {y-3} Q{x} {y+1} {x-4} {y-3} Q{x-7} {y+4} {x-9} {y-4} Z", f="#f59ac0", s=LIÑA, sw=1.5)]


def conto_111_s3_6():
    f = parque()
    x, al = 100, 90
    cx, cy, e = cara_adulta(x, 97, al)
    r = 17 * e
    f += neno(PAPA111, x, 97, al, man_d=(134, 44), man_e=(82, 72), braco=1.15, pe_e=(92, 95), pe_d=(110, 95), ollos="preocupado", boca="o")
    for a, b in ((-6, 38), (6, 44), (-3, 52), (7, 57), (-8, 60)):
        f += floriña(x + a, b + 6, BRANCO, .55)[1:]
    # gafas de sol
    for l in (-1, 1):
        f += [rrect(cx + l * r * .4 - 4.4, cy - 3.4, 8.8, 6.6, 3, f="#23232b", s=LIÑA, sw=1)]
    f += liña(f"M{cx-r*.4+4} {cy-1} L{cx+r*.4-4} {cy-1}", LIÑA, 1.4)
    f += xeado(135, 36) + man((134, 45), PAPA111["pel"], 4.6)
    d = "M136 40 C132 46 128 45 124 47 C121 49 120 48 118 49"
    f += [ruta(d, s=LIÑA, sw=4.6), ruta(d, s="#f59ac0", sw=3)]
    f += pinga(119, 72, .6).copy() if False else redondo(117, 56, 2.2, "#f59ac0", 1) + redondo(116, 65, 1.8, "#f59ac0", 1)
    f += borboleta(cx - 27, cy + 2, .75, -20) + puntos_voo(((cx - 17, cy - 6), (cx - 11, cy - 10), (cx - 5, cy - 13)))
    bx, bal = 34, 60
    bcx, bcy, be = cara_de(bx, 96, bal)
    f += bieito(bx, 96, bal, man_d=(bcx + 3, bcy + 12), man_e=(22, 74), braco=1.2, mira=(1, -.4), ollos="risa", boca="aberta")
    f += man((bcx + 3, bcy + 11), BIEITO["pel"], 5)
    return f


# ------------------------------------------------------------ 112 · Óscar
OSCAR = dict(pel="#e9ad84", pelo="curto", cor_pelo="#6b3f1c", roupa="#fbfaf7", pantalon="#d8342c", zapatos="#2f4a7a")
CARME = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#1f1a1a", roupa="#8e5bc0", pantalon="#ffd12e", zapatos="#3f9a5e")


def estanque(cx=80, cy=66, rx=46, ry=10):
    return parque_112() + [elipse(cx, cy, rx + 4, ry + 3, f="#c8b48a", s=LIÑA, sw=1.3), elipse(cx, cy, rx, ry, f="#6fc0e6", s="#3f7fa0", sw=1.2),
                           ruta(f"M{cx-18} {cy} q6 -3 12 0 M{cx+6} {cy+3} q6 -3 12 0", s=BRANCO, sw=1.4)]


def parque_112():
    return fondo("#cfeaf7") + [rrect(0, 50, 160, 50, 0, f="#8cc26a"), ruta("M0 50 L160 50", s="#5f8a3f", sw=2)]


def medalla(x, y, t=1.0):
    return poner([poli([(-6, -14), (-1, -14), (2, -2), (-2, 0)], f="#2f7fe0", s=LIÑA, sw=1), poli([(6, -14), (1, -14), (-2, -2), (2, 0)], f="#d8342c", s=LIÑA, sw=1),
                  elipse(0, 4, 7, 7, f="#ffd23f", s=LIÑA, sw=1.5), elipse(0, 4, 4, 4, s="#e0951c", sw=1.2)], e=t, dx=x, dy=y)


def oscar(x, chan_y, alto=60, **kw):
    e = alto / 92.0
    sx = x + kw.get("inclina", 0)
    y = chan_y - 43 * e
    sete = liña(f"M{sx-5*e} {y} L{sx+5*e} {y} L{sx-2*e} {y+14*e}", "#2f6fc4", 2.6)
    return neno(OSCAR, x, chan_y, alto, **kw) + sete


def carme(x, chan_y, alto=60, **kw):
    return neno(CARME, x, chan_y, alto, **kw)


def conto_112_s4_1():
    f = estanque(74, 66, 44, 10)
    f += tubo("M160 8 Q146 6 136 11", "#8a5a34", 4) + redondo(154, 7, 6, "#4f9a45", 1.4) + medalla(140, 25, 1.1)
    f += carme(112, 88, 54, inclina=8, man_e=(100, 70), man_d=(133, 58), braco=1.2, pe_e=(94, 80), pe_d=(126, 88), mira=(1, -.2), ollos="risa", boca="aberta")
    f += oscar(42, 97, 62, inclina=7, man_e=(28, 70), man_d=(62, 72), pe_e=(28, 91), pe_d=(56, 97), mira=(1, -.2), ollos="pechados", boca="recta")
    f += liña("M80 76 l10 0 M76 84 l10 0 M8 76 l12 0 M4 86 l14 0", "#5f7a3f", 1.8) + pinga(26, 38, .6)
    return f


def nido(x, y, t=1.0):
    return poner([ruta("M-18 -4 C-18 10 18 10 18 -4 C10 2 -10 2 -18 -4 Z", f="#d9a441", s=LIÑA, sw=1.6),
                  ruta("M-18 -4 L-23 -7 M18 -4 L23 -8 M-12 5 L-18 7 M10 6 L17 9 M-10 2 L10 4 M-14 0 L4 6 M14 0 L-2 6", s="#8a5a1f", sw=1.1)], e=t, dx=x, dy=y)


def nido_tras(x, y, t=1.0):
    return poner([elipse(0, -4, 18, 6, f="#b9862c", s=LIÑA, sw=1.4)], e=t, dx=x, dy=y)


def ovo(x, y, t=1.0, fendas=0):
    f = [ruta("M0 -18 C8 -18 12 -6 11 2 C10 12 -10 12 -11 2 C-12 -6 -8 -18 0 -18 Z", f=BRANCO, s=LIÑA, sw=1.6)]
    if fendas:
        f += [ruta("M-11 -2 L-6 -6 L-2 -1 L3 -7 L7 -2 L11 -5", s=LIÑA, sw=1.3), poli([(-2, -10), (3, -14), (8, -10), (5, -6), (0, -5)], f="#6b4423", s=LIÑA, sw=1),
              poli([(2, -10), (11, -8), (3, -6)], f="#f58a1f", s=LIÑA, sw=1)]
    return poner(f, e=t, dx=x, dy=y)


def pito(x, chan, t=1.0, casca=True):
    f = [ruta("M-5 -2 L-7 2 M5 -2 L7 2", s="#e07b1c", sw=2), elipse(0, -8, 10, 8.4, f="#ffd84a", s=LIÑA, sw=1.5), elipse(1, -20, 8, 7.6, f="#ffd84a", s=LIÑA, sw=1.5),
         ruta("M-8 -9 Q-13 -7 -10 -3", s="#e0a51c", sw=1.5), elipse(-1.6, -21, 1.3, 1.6, f=NEGRO), elipse(4.4, -21, 1.3, 1.6, f=NEGRO),
         poli([(-1, -18.4), (4.4, -18.4), (1.6, -15)], f="#f58a1f", s=LIÑA, sw=.9), ruta("M-4 -6 L-6 -4 M4 -4 L6 -2 M-3 -27 L-5 -30", s="#c98f1c", sw=1)]
    if casca:
        f += [ruta("M-8 -24 C-8 -36 10 -36 10 -24 L6 -27 L3 -23 L0 -27 L-4 -23 Z", f=BRANCO, s=LIÑA, sw=1.4)]
    return poner(f, e=t, dx=x, dy=chan)


def conto_112_s4_2():
    f = estanque(112, 62, 40, 8)
    f += carme(128, 58, 40, man_e=(116, 30), man_d=(142, 28), braco=1.4, pe_e=(118, 53), pe_d=(138, 53), ollos="risa", boca="aberta") + medalla(128, 44, .55)
    f += liña("M118 61 l-3 3 M138 61 l3 3 M128 62 l0 3", "#3f6f2a", 1.4)
    f += oscar(40, 97, 66, inclina=7, man_e=(28, 70), man_d=(64, 72), pe_e=(28, 96), pe_d=(54, 95), mira=(1, .8), ollos="grandes", boca="o")
    f += nido_tras(100, 88, 1.2) + ovo(100, 83, .95) + nido(100, 88, 1.2)
    f += golpes(100, 66, 7, "#f2a51c", 5, -170, -10)
    return f


def agachado(x=40):
    return sentado(OSCAR, x, 95, 68, inclina=7, man_e=(x - 11, 82), man_d=(x + 17, 82), braco=1.1, mira=(1, .7), ollos="grandes", boca="o",
                   pe_e=(x - 14, 95), pe_d=(x + 18, 95)) + liña(f"M{x+2} 66 l10 0 l-7 11", "#2f6fc4", 0.1)


def sete_agachado(x, y):
    return liña(f"M{x-4} {y} L{x+4} {y} L{x-2} {y+10}", "#2f6fc4", 2.4)


def conto_112_s4_3():
    f = estanque(80, 58, 60, 7)
    x = 44
    f += sentado(OSCAR, x, 95, 70, inclina=6, man_e=(32, 82), man_d=(62, 82), braco=1.1, mira=(1, .7), ollos="grandes", boca="o", pe_e=(30, 95), pe_d=(62, 95))
    f += sete_agachado(x + 5, 68)
    f += nido_tras(112, 82, 1.7) + ovo(112, 74, 1.75, fendas=1) + nido(112, 82, 1.7)
    f += liña("M88 50 q-4 6 0 11 M136 50 q4 6 0 11", "#5f6a7f", 1.5)
    return f


def conto_112_s4_4():
    f = estanque(80, 58, 60, 7)
    x, al = 44, 70
    cx, cy, e = cara_de(x, 95, al, inclina=6, sentada=True)
    f += sentado(OSCAR, x, 95, al, inclina=6, man_e=(32, 82), man_d=(62, 82), braco=1.1, mira=(1, .7), ollos="risa", boca="aberta", pe_e=(30, 95), pe_d=(62, 95))
    f += sete_agachado(x + 5, 68) + bochechas(cx, cy - 1, e)
    f += nido_tras(114, 83, 1.7) + pito(114, 80, 1.45)
    f += [poli([(100, 73), (103, 83), (113, 86), (124, 83), (128, 72), (122, 77), (117, 71), (111, 78), (106, 71)], f=BRANCO, s=LIÑA, sw=1.5)]
    f += nido(114, 83, 1.7)
    return f


def conto_112_s4_5():
    f = estanque(80, 58, 56, 8)
    f += carme(28, 95, 62, man_d=(52, 58), man_e=(16, 72), braco=1.3, mira=(1, .6), ollos="risa", boca="aberta")
    f += medalla(52, 66, 1.15) + man((52, 57), CARME["pel"], 4)
    f += oscar(132, 95, 62, man_e=(110, 68), man_d=(146, 72), braco=1.35, mira=(-1, .8), ollos="risa", boca="aberta")
    f += dedo((110, 68), (101, 76), OSCAR["pel"], 3.4) + man((110, 68), OSCAR["pel"], 3.8)
    f += nido_tras(84, 92, 1.2) + pito(73, 91, .9, casca=False)
    f += [poli([(82, 80), (84, 90), (92, 93), (101, 90), (104, 80), (99, 84), (95, 79), (91, 85), (87, 79)], f=BRANCO, s=LIÑA, sw=1.5)]
    f += nido(84, 92, 1.2)
    return f


def galiña(x, chan, t=1.0):
    f = [ruta("M-5 -8 L-7 0 M5 -8 L7 0 M-11 0 L-4 0 M3 0 L11 0", s="#e07b1c", sw=2),
         ruta("M-18 -34 C-22 -24 -18 -8 0 -8 C16 -8 20 -18 18 -28 L-2 -26 Z", f="#a8652c", s=LIÑA, sw=1.7),
         ruta("M-18 -34 L-24 -40 L-14 -36 L-17 -44 L-8 -32 Z", f="#8f5424", s=LIÑA, sw=1.4),
         elipse(13, -34, 9, 9, f="#a8652c", s=LIÑA, sw=1.6), ruta("M8 -42 Q10 -49 13 -44 Q16 -50 18 -44 Q22 -47 21 -41 Z", f="#e23c32", s=LIÑA, sw=1.1),
         poli([(21, -36), (29, -33), (21, -30)], f="#ffb52e", s=LIÑA, sw=1.1), elipse(15, -36, 1.4, 1.6, f=NEGRO), ruta("M19 -29 Q22 -24 18 -23 Q15 -25 17 -29", f="#e23c32", s=LIÑA, sw=1),
         ruta("M-10 -24 C-6 -14 6 -16 8 -22", s="#6b3f1c", sw=1.6)]
    return poner(f, e=t, dx=x, dy=chan)


def conto_112_s4_6():
    f = estanque(80, 58, 66, 9)
    f += carme(24, 88, 54, man_e=(12, 66), man_d=(40, 64), braco=1.2, pe_e=(18, 87), pe_d=(32, 87), mira=(1, .2), ollos="risa", boca="aberta") + medalla(24, 69, .7)
    f += oscar(66, 88, 54, man_e=(52, 66), man_d=(82, 64), braco=1.2, pe_e=(60, 87), pe_d=(74, 87), mira=(1, .6), ollos="risa", boca="aberta")
    f += liña("M14 91 q5 3 9 0 M28 91 q5 3 9 0 M56 91 q5 3 9 0 M70 91 q5 3 9 0", "#3f6f2a", 1.5)
    f += pito(102, 91, .95, casca=False) + galiña(134, 91, 1.05)
    return f


# ------------------------------------------------------------ 113 · Pablo
PABLO = dict(pel="#f4c49c", pelo="curto", cor_pelo="#7a4a24", roupa="#5fae55", raias="#2f7a3a", pantalon="#3c6fb0", zapatos="#7a4a24")
PAPA113 = dict(tipo="adulta", pel="#f0b48f", pelo="curto", cor_pelo="#1f1a1a", roupa="#9aa0a8", pantalon="#4a74b0", zapatos="#5a3a2a", manga_curta=True)
UNLLA_N, UNLLA_R = "#1f1712", "#ff7fa0"


def baño():
    f = fondo("#dcedf5") + chao(86, "#c9b8a4", "#8f7f6c")
    for x in range(0, 161, 20):
        f += liña(f"M{x} 0 L{x} 86", "#c2dbe8", 1)
    for y in (18, 40, 62):
        f += liña(f"M0 {y} L160 {y}", "#c2dbe8", 1)
    return f


def pia(x0=96, y=70, auga=False, billa=True):
    cx = x0 + 28
    f = [rrect(cx - 7, y + 10, 14, 24, 2, f="#fbfaf7", s=LIÑA, sw=1.5), ruta(f"M{x0} {y} L{x0+56} {y} C{x0+54} {y+18} {x0+2} {y+18} {x0} {y} Z", f="#fbfaf7", s=LIÑA, sw=1.8),
         elipse(cx, y, 28, 4, f="#dff2ff", s=LIÑA, sw=1.5)]
    if not billa:
        return f + liña(f"M{cx-20} {y} q5 -2.4 9 0 M{cx+10} {y+1} q4 -2 8 0", "#3f8fc0", 1.2)
    f += tubo(f"M{cx+18} {y-2} L{cx+18} {y-18} Q{cx+16} {y-24} {cx+6} {y-22} L{cx+4} {y-17}", "#aab4c0", 4.4) + [rrect(cx + 14, y - 28, 9, 4, 1.5, f="#d8342c", s=LIÑA, sw=1)]
    if auga:
        f += [ruta(f"M{cx+4} {y-16} L{cx+4} {y}", s="#5fb4dc", sw=3.6)] + liña(f"M{cx-12} {y} q5 -2.4 9 0 M{cx+9} {y+1} q4 -2 8 0", "#3f8fc0", 1.2)
    return f


def xabon(x, y):
    return [rrect(x - 7, y - 18, 14, 18, 3, f="#f59ac0", s=LIÑA, sw=1.6), rrect(x - 2.4, y - 23, 4.8, 6, 1, f=BRANCO, s=LIÑA, sw=1.2), rrect(x - 8, y - 25, 10, 3.4, 1, f=BRANCO, s=LIÑA, sw=1.2)] + redondo(x, y - 9, 4, "#dff2ff", 1)


def man_g(x, y, t, unlla, pel=PABLO["pel"], xiro=0):
    """Mano abierta grande con las uñas a la vista; (x, y), centro de la palma."""
    f = man_aberta(0, 0, 1, pel)
    for a, b in ((-23.4, -9.2), (-11.6, -26), (0, -30), (11.6, -26), (21.6, -17.8)):
        f += [elipse(a, b, 3.6, 4.2, f=unlla, s=LIÑA, sw=.9)]
    return xira2(f, xiro, x, y, t)


def cuadros(x, chan_y, alto):
    e = alto / 92.0
    f = []
    for dx in (-6, 6):
        f += liña(f"M{x+dx*e} {chan_y-48*e} L{x+dx*e*1.25} {chan_y-23*e}", "#2f7a3a", 1.5)
    return f


def pablo(x, chan_y, alto=68, **kw):
    return neno(PABLO, x, chan_y, alto, **kw) + cuadros(x, chan_y, alto)


def bocata(x, y, xiro=0, t=1.0):
    return xira2([ruta("M-16 2 C-16 -10 16 -10 16 2 Z", f="#e0a54a", s=LIÑA, sw=1.5), poli([(-17, 1), (17, 1), (17, 5), (-17, 5)], f="#e2574c", s=LIÑA, sw=1), poli([(-16, 5), (16, 5), (13, 10), (-13, 10)], f="#e0a54a", s=LIÑA, sw=1.4),
                  poli([(-6, -8), (8, -9), (10, 11), (-4, 12)], f="#ffffffcc", s=LIÑA, sw=1.1)], xiro, x, y, t)


def escuma(pts):
    f = []
    for a, b, r in pts:
        f += redondo(a, b, r + 1, "#8fa8bd", 0)
    for a, b, r in pts:
        f += redondo(a, b, r, BRANCO, 0)
    for a, b, r in pts[::2]:
        f += [elipse(a - r * .3, b - r * .3, r * .22, r * .22, f="#cfe6f5")]
    return f


def conto_113_s1_1():
    f = baño() + pia(100, 66, auga=True) + xabon(109, 66)
    f += lua_icona(87, 66, 32, brazo_d=60, ollos="abertos") if False else []
    f += [rrect(72, 66, 30, 5, 1, f="#b9773f", s=LIÑA, sw=1.4)] + lua_icona(86, 66, 33, brazo_d=80, ollos="abertos")
    f += tubo("M92 52 L103 52", "#2c2a33", 3.6) + redondo(103, 52, 2.8, BRANCO, 1)
    x = 38
    f += pablo(x, 97, 68, man_e=(18, 66), man_d=(58, 66), braco=1.2, mira=(0, 1), ollos="preocupado", boca="o")
    f += man_g(17, 65, .52, UNLLA_N, xiro=-12) + man_g(59, 65, .52, UNLLA_N, xiro=12)
    return f


def conto_113_s1_2():
    f = baño() + pia(104, 68) + xabon(112, 68)
    x = 56
    f += pablo(x, 97, 72, man_e=(38, 78), man_d=(82, 62), braco=1.35, mira=(.6, 1), ollos="preocupado", boca="o")
    f += man_g(44, 80, .55, UNLLA_N, xiro=20)
    f += escuma([(30, 76, 8), (40, 69, 9), (52, 65, 8), (44, 80, 10), (58, 79, 9), (32, 84, 7), (55, 86, 7), (66, 82, 6)])
    f += man((34, 90), PABLO["pel"], 5) + man((60, 91), PABLO["pel"], 5)
    # aparta la espuma con un dedo: debajo, la otra mano con las uñas negras
    f += man_g(48, 76, .52, UNLLA_N, xiro=-8)
    f += escuma([(36, 88, 7), (48, 91, 8), (60, 88, 7), (67, 70, 5.5), (70, 76, 5)])
    f += dedo((78, 63), (64, 70), PABLO["pel"], 4) + man((79, 63), PABLO["pel"], 4.4)
    return f


def conto_113_s1_3():
    f = baño()
    x = 66
    f += pablo(x, 97, 76, man_e=(50, 72), man_d=(82, 72), braco=1.15, mira=(0, 1), ollos="risa", boca="aberta")
    f += pia(38, 85, billa=False)
    f += man_g(57, 70, .48, UNLLA_N, xiro=70) + man_g(74, 73, .48, UNLLA_N, xiro=-75)
    f += escuma([(48, 78, 4), (84, 77, 4.6), (68, 82, 4)])
    for a, b, r, c in ((40, 58, 5, "#b9c0c8"), (92, 56, 6, "#ffffff"), (34, 72, 4, "#ffffff"), (100, 70, 5, "#b9c0c8"), (106, 44, 4, "#ffffff"), (30, 42, 4, "#b9c0c8"), (98, 30, 3.4, "#b9c0c8")):
        f += redondo(a, b, r, c, 1.2, "#6f8aa0") + [elipse(a - r * .3, b - r * .3, r * .25, r * .25, f=BRANCO)]
    f += liña("M38 64 q-5 5 0 11 M94 64 q5 5 0 11", "#6b6478", 1.7)
    return f


def conto_113_s1_4():
    f = baño() + pia(102, 70, auga=True)
    x = 54
    f += pablo(x, 97, 70, man_e=(36, 60), man_d=(76, 58), braco=1.3, mira=(1, -1), ollos="grandes", boca="o")
    f += escuma([(34, 60, 5), (39, 64, 4), (31, 65, 3.6)]) + escuma([(78, 58, 5), (73, 62, 4), (82, 62, 3.6)])
    f += bocata(100, 24, -28, 1.05) + liña("M86 48 l6 -10 M95 48 l4 -9 M81 40 l5 -8", "#6b6478", 1.6)
    f += redondo(112, 38, 2.6, BRANCO, 1) + redondo(86, 20, 2, BRANCO, 1)
    return f


def conto_113_s1_5():
    f = baño()
    f += mesa_c(98, 156, 72) + [elipse(126, 70, 22, 4, f="#fbfaf7", s=LIÑA, sw=1.3)] + bocata(126, 63, 0, 1.1)
    x = 54
    f += pablo(x, 97, 68, man_e=(28, 54), man_d=(80, 54), braco=1.3, mira=(0, 0), ollos="risa", boca="aberta")
    f += [rrect(x + 6, 58, 12, 27, 2, f="#2f7fe0", s=LIÑA, sw=1.5)] + liña(f"M{x+6} 79 L{x+18} 79 M{x+6} 82 L{x+18} 82", BRANCO, 1)
    f += man_g(25, 50, .56, UNLLA_R, xiro=-10) + man_g(83, 50, .56, UNLLA_R, xiro=10)
    return f


def conto_113_s1_6():
    f = baño() + pia(56, 72, auga=True)
    x = 128
    cx, cy, e = cara_adulta(x, 97, 90)
    r = 17 * e
    f += neno(PAPA113, x, 97, 90, man_e=(109, 70), man_d=(146, 70), braco=1.2, mira=(-1, .2), ollos="abertos", boca="sorriso")
    for a, b in ((114, 62), (111, 66), (142, 62), (145, 67), (117, 57)):
        f += [elipse(a, b, 2.2, 2.6, f="#2563c9")]
    f += escuma([(a, b + 4, c) for a, b, c in ((cx - r, cy + 3, 5), (cx - r * .7, cy + r * .75, 6.4), (cx - r * .25, cy + r * 1.15, 7), (cx + r * .3, cy + r * 1.15, 7), (cx + r * .75, cy + r * .75, 6.4), (cx + r, cy + 3, 5),
                 (cx - r * .4, cy + r * .6, 4.4), (cx + r * .4, cy + r * .6, 4.4), (cx, cy + r * 1.55, 5.4))])
    px, pal = 30, 64
    f += pablo(px, 97, pal, man_d=(55, 58), man_e=(18, 72), braco=1.3, mira=(1, 0), ollos="risa", boca="aberta")
    f += [rrect(16, 66, 11, 22, 2, f="#2f7fe0", s=LIÑA, sw=1.5)] + man((18, 72), PABLO["pel"], 4)
    f += dedo((55, 58), (64, 57), PABLO["pel"], 3.6) + man((55, 58), PABLO["pel"], 4.2)
    return f


NOTAS = {
    "conto_106_s2": ("O aro cae ao chan.", "Noa segue o bordo co dedo.", "Noa fai rodar o aro.",
                     "Noa salta dentro e fóra.", "O aro é un volante.", "Papá vai de xeonllos."),
    "conto_107_s3": ("Rubén sinala o limón.", "Que ácido!", "Rubén cheira as cereixas.",
                     "A cereixa é doce.", "Amorodo e limón.", "Ao froiteiro engúrraselle o bigote."),
    "conto_108_s4": ("Vera toca o tambor moi forte.", "A nena tapa as orellas.", "A mestra levanta a man.",
                     "Vera toca moi frouxiño.", "Agora óense todos.", "As lentes na punta do nariz."),
    "conto_109_s1": ("Ánxel e a nai ven a chuvia.", "A nube gorda.", "Ánxel verte a auga no vaso.",
                     "Sol, arco da vella e papaventos.", "Vén outra nube.", "A nai debaixo da saba."),
    "conto_110_s2": ("Xulia rega a semente.", "Debuxa a maceta.", "Un gromo!", "Os debuxos en fila.",
                     "A flor no oco.", "O chupete sementado."),
    "conto_111_s3": ("Bieito corre tras a bolboreta.", "De puntiñas.", "A formiga na pedra.",
                     "Quieto como unha pedra.", "A bolboreta no peito.", "O xeado de papá."),
    "conto_112_s4": ("A carreira arredor do estanque.", "Un niño na herba.", "O ovo racha.",
                     "O pito coa casca.", "A medalla e a casca.", "Carme vai a última."),
    "conto_113_s1": ("As unllas negras.", "A montaña de xabón.", "Fregar as mans.",
                     "O bocadillo escápase.", "As unllas limpas.", "A barba de escuma."),
}
ESCENAS = {f"{c}_{i}": (globals()[f"{c}_{i}"], n) for c, ns in NOTAS.items() for i, n in enumerate(ns, 1)}
