#!/usr/bin/env python3
"""Láminas dos contos 001 a 006 (de 0 a 2 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, _cara, _pelo, xiro_formas  # noqa: F401

# ------------------------------------------------------------ personas
CARME = dict(tipo="adulta", pel="#f4c49c", pelo="trenza", cor_pelo="#c2531f", roupa="#b38ddb", falda="#9f76cc", zapatos="#5a3a2a", lazo="#ffd23f")
UXIA = dict(pel="#f7c9a4", pelo="cola", cor_pelo="#7a4a24", roupa="#fff3e0", peto="#3f9a5e", pe="#d8342c")
NAI_UXIA = dict(tipo="adulta", pel="#f6c39a", pelo="melena", cor_pelo="#f2c94c", roupa="#2f6fc4", abrigo=True, pantalon="#4b5563", zapatos="#3b2a20")
BRAIS = dict(pel="#f7c9a4", pelo="curto", cor_pelo="#f2c94c", roupa="#f7f3e3", raias="#2f6fc4", perna="#3c5a80", pe="#7a4a24")
AVOA = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#eeebe6", roupa="#d8342c", falda="#4b5563", zapatos="#5a3a2a")
AVO = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#b9b6b0", roupa="#3f9a5e", pantalon="#6b7280", zapatos="#3b2a20")
BOINA = "#7d8491"
NOA = dict(pel="#f6c39a", pelo="pelusa", cor_pelo="#5b3418", roupa="#ffd12e", lazo="#ffffff")
PAI_NOA = dict(tipo="adulta", pel="#e9ad84", pelo="curto", cor_pelo="#1f1a1a", barba=True, roupa="#ee8a2b", pantalon="#3c5a80", zapatos="#3b2a20")
IAGO = dict(pel="#f9d0ae", pelo="pelusa", cor_pelo="#d9601e", roupa="#f7f3e3", peto="#4a74b0", pe="#7a4a24")
PAI_IAGO = dict(tipo="adulta", pel="#f4c49c", pelo="rizos", cor_pelo="#6b3f1c", roupa="#4a86d0", raias="#1f4a8a", pantalon="#4b5563", zapatos="#7a4a24")
MARTIÑO = dict(pel="#eeb58d", pelo="curto", cor_pelo="#2b1c12", roupa="#2f4a9a", estrelas="#ffd23f")
NAI_MARTIÑO = dict(tipo="adulta", pel="#e9ad84", pelo="cola", cor_pelo="#2b1c12", roupa="#f2766b", pantalon="#4b5563", zapatos="#7a4a24")
SABELA = dict(pel="#f6c39a", pelo="pelusa", cor_pelo="#2b1c12", roupa="#ffffff", perna="#f6c39a")
PAI_SABELA = dict(tipo="adulta", pel="#eeb58d", pelo="curto", cor_pelo="#5b3418", lentes=True, roupa="#3f9a5e", pantalon="#4b5563", zapatos="#7a4a24")


def nb(asp, x, chan_y, alto=42, **kw):
    """Un bebé co seu aspecto fixo."""
    return bebe(x, chan_y, alto, **dict(asp, **kw))


def sentada_a(asp, x, chan_y, alto=84, banco=40, **kw):
    """Persoa adulta sentada de fronte; `banco` é a altura do asento en unidades propias."""
    e = alto / 130
    kw.setdefault("pe_e", (x - 13 * e, chan_y - 2))
    kw.setdefault("pe_d", (x + 13 * e, chan_y - 2))
    return p(asp, x, chan_y, alto, cadeira=(x, chan_y - banco * e), **kw)


def brazo_por_riba(a, b, asp, e=.62, dobra=7):
    m = ((a[0] + b[0]) / 2, max(a[1], b[1]) + dobra)
    return brazo(a, m, b, asp["roupa"], e, asp["pel"])


def liñas(d, cor="#6b6478", sw=1.8):
    return [ruta(d, s=cor, sw=sw)]


def parede(cor, y, chan, borde):
    return fondo(cor) + chao(y, chan, borde)


def boneco(x, y, t=1.0, xiro=0):
    """O boneco de trapo: gorro branco, ollos de botón; (x, y) é o centro."""
    pel = "#f3d3a8"
    f = []
    for d in ("M-6 12 L-10 25", "M6 12 L10 25", "M-8 3 L-18 10", "M8 3 L18 10"):
        f += [ruta(d, s=LIÑA, sw=8), ruta(d, s=pel, sw=5.4)]
    f += [ruta("M-8 0 L8 0 L12 16 Q0 20 -12 16 Z", f="#e2574c", s=LIÑA, sw=1.6), elipse(0, 7, 1.5, 1.5, f="#ffd23f"), elipse(0, 13, 1.5, 1.5, f="#ffd23f"),
          elipse(0, -10, 12, 11.4, f=pel, s=LIÑA, sw=1.8)]
    for l in (-1, 1):
        f += [elipse(l * 4.6, -8, 2.2, 2.2, f=NEGRO), elipse(l * 7.4, -4, 2.2, 1.5, f=MEIXELA)]
    f += [ruta("M-3.4 -3.6 Q0 -.8 3.4 -3.6", s=LIÑA, sw=1.3),
          ruta("M-12 -12 C-13 -31 13 -31 12 -12 C5 -16 -5 -16 -12 -12 Z", f=BRANCO, s=LIÑA, sw=1.7), elipse(0, -27, 3.6, 3.6, f=BRANCO, s=LIÑA, sw=1.4)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


# ============================================================ 001 · Uxía
def escola(y=68):
    f = parede("#fdeecb", y, "#d9a56b", "#a8703c")
    for x in range(12, 160, 26):
        f.append(elipse(x, 7, 2, 2, f="#f2c879"))
    return f


def percheiro_baixo(x, y):
    f = percheiro(x, y, 34)
    f += [ruta(f"M{x+17} {y+5} L{x+17} {y+9}", s=LIÑA, sw=1.4)]
    return f + abrigo_roupa(x + 17, y + 9, .62, "#e2574c")


def conto_001_s1_1():
    f = escola() + porta_aula(14, 70, 24, 60) + percheiro_baixo(62, 10)
    f += [rrect(107, 60, 40, 6, 2, f="#b9773f", s=LIÑA, sw=1.6), rrect(110, 66, 5, 24, 1, f="#b9773f", s=LIÑA, sw=1.4), rrect(139, 66, 5, 24, 1, f="#b9773f", s=LIÑA, sw=1.4)]
    f += sentada_a(CARME, 127, 95, 86, man_e=(116, 70), man_d=(138, 70), mira=(-1, .4), boca="aberta", braco=.9)
    f += man_aberta(115.5, 70, .22, CARME["pel"]) + man_aberta(138.5, 70, .22, CARME["pel"])
    f += golpes(110, 70, 6, "#e2574c", 3, 140, 220) + golpes(144, 70, 6, "#e2574c", 3, -40, 40)
    f += p(NAI_UXIA, 44, 95, 88, mira=(.8, .8), man_d=(59, 50))
    f += nb(UXIA, 63, 95, 39, pose="de_pe", man_e=(43, 72), man_d=(52, 66), mira=(1, -.2), boca="pucheiro", ollos="preocupado", braco=1.3, brazos="detras")
    # o abrazo á perna de mamá
    f += brazo((58, 73), (48, 80), (38, 74), UXIA["roupa"], .55, UXIA["pel"])
    return f


def conto_001_s1_2():
    f = escola() + fiestra(132, 14, 24, 24)
    f += nb(UXIA, 39, 95, 37, pose="de_pe", mira=(1, -.2), boca="recta", ollos="grandes", man_e=(27, 70), man_d=(42, 74))
    f += p(NAI_UXIA, 20, 95, 86, mira=(1, .3), man_d=(27, 66))
    f += [rrect(70, 66, 36, 6, 2, f="#b9773f", s=LIÑA, sw=1.6), rrect(73, 72, 5, 20, 1, f="#b9773f", s=LIÑA, sw=1.4), rrect(98, 72, 5, 20, 1, f="#b9773f", s=LIÑA, sw=1.4)]
    f += sen_brazos(CARME, 88, 95, 90, cadeira=(88, 95 - 40 * 90 / 130), pe_e=(79, 93), pe_d=(97, 93), mira=(.1, .9), boca="aberta", ollos="risa")
    f += brazo((80, 50), (68, 66), (80, 68), CARME["roupa"], .75)
    f += brazo((96, 50), (110, 66), (98, 68), CARME["roupa"], .75)
    f += boneco(89, 59, .95, xiro=-72)
    f += man((78, 66), CARME["pel"], 3.8) + man((97, 68), CARME["pel"], 3.8)
    f += frecha("M68 78 Q88 88 108 78", [(112, 75), (104, 77), (109, 84)], "#3c8dd9", 2.2) + poli_ponta()
    f += lua_icona(136, 92, 46, cola="alta", ollos="contentos", brazo_e=-20, brazo_d=20)
    f += liñas("M148 66 q6 4 5 11 M146 60 q11 5 10 17", "#e2574c", 1.7)
    f += nota_m(118, 20) + nota_m(62, 16, "#e2574c")
    return f


def poli_ponta():
    return [poli([(64, 75), (72, 77), (67, 84)], f="#3c8dd9", s="#3c8dd9", sw=1)]


def nota_m(x, y, c="#6b4bb0"):
    return [elipse(x, y + 5, 2.6, 2, f=c), ruta(f"M{x+2.4} {y+5} L{x+2.4} {y-4} Q{x+7} {y-3} {x+6} {y+1}", s=c, sw=1.5)]


def conto_001_s1_3():
    f = escola() + percheiro_baixo(12, 12)
    f += p(NAI_UXIA, 24, 93, 76, cadeira=(24, 74), pe_e=(12, 90), pe_d=(38, 90), man_d=(40, 66), man_e=(18, 72), mira=(1, .2), ollos="risa")
    f += [rrect(112, 64, 40, 6, 2, f="#b9773f", s=LIÑA, sw=1.6), rrect(115, 70, 5, 22, 1, f="#b9773f", s=LIÑA, sw=1.4), rrect(144, 70, 5, 22, 1, f="#b9773f", s=LIÑA, sw=1.4)]
    f += sentada_a(CARME, 131, 95, 86, man_e=(105, 58), man_d=(140, 72), inclina=-5, mira=(-1, .4), boca="aberta", ollos="risa")
    f += man_aberta(104, 57, .24, CARME["pel"])
    f += boneco(152, 79, .62)
    f += nb(UXIA, 73, 94, 48, pose="de_pe", man_e=(55, 45), man_d=(93, 45), braco=1.3, mira=(1, -.4), boca="aberta", ollos="grandes", pe_e=(64, 90), pe_d=(83, 92))
    f += liñas("M40 88 l8 0 M38 95 l12 0", "#8a6234", 1.8)
    return f


def conto_001_s1_4():
    f = escola(72) + porta_aula(22, 74, 28, 62)
    f += p(NAI_UXIA, 25, 78, 66, man_d=(40, 30), mira=(1, .3), boca="aberta")
    f += man_aberta(41, 27, .24, NAI_UXIA["pel"]) + liñas("M47 20 q4 3 4 8 M49 15 q8 5 7 14", "#6b6478", 1.4)
    f += sofa(72, 46, 70, 42, "#7cc6b8")
    f += sen_brazos(CARME, 104, 98, 98, cadeira=(104, 98 - 40 * 98 / 130), pe_e=(92, 96), pe_d=(116, 96), mira=(.7, .8), boca="aberta", ollos="risa", cabeza=(-3, 0))
    bb = nb(UXIA, 108, 84, 47, boca="aberta", ollos="risa", man_e=(92, 63), man_d=(124, 62), pe_e=(93, 78), pe_d=(125, 77))
    f += brazo((93, 50), (72, 72), (96, 82), CARME["roupa"], .82)
    f += brazo((114, 50), (140, 66), (127, 78), CARME["roupa"], .82)
    f += xiro_formas(bb, -34, 108, 66)
    f += man((96, 81), CARME["pel"], 4.6) + man((127, 77), CARME["pel"], 4.6)
    f += boneco(54, 75, .72)
    f += liñas("M62 36 q-7 6 -2 13 M146 40 q7 6 2 13", "#3c8dd9", 2)
    return f


def conto_001_s1_5():
    f = escola(60) + alfombra(68, 88, 64, 12)
    f += sentada_a(CARME, 138, 92, 78, banco=22, man_e=(124, 74), man_d=(152, 74), mira=(-1, .4), ollos="risa", boca="aberta")
    f += golpes(138, 24, 10, "#e2a03c", 4, -140, -40)
    u = dict(UXIA, man_e=(30, 74), man_d=(94, 75))
    f += nb(u, 60, 94, 58, brazos="diante", mira=(.8, .6), ollos="grandes", boca="aberta", braco=1.5, sin_brazos=True)
    f += boneco(35, 70, .85, xiro=-28)
    f += brazo((50, 69), (24, 80), (34, 82), UXIA["roupa"], .86, UXIA["pel"])
    f += brazo((70, 69), (80, 94), (100, 84), UXIA["roupa"], .86, UXIA["pel"])
    lua_f = lua_icona(94, 88, 55, ollos="contentos", brazo_e=55, brazo_d=55, cola="baixa", pose="de_pe")
    f += xiro_formas(lua_f, 55, 90, 72)
    f += man((88, 84), UXIA["pel"], 5)
    f += corazon(82, 34, 5)
    return f


# ============================================================ 002 · Brais
def salon2(y=72):
    f = parede("#dcecf6", y, "#c99a68", "#8a5a34")
    for x in range(8, 160, 20):
        f.append(ruta(f"M{x} 0 L{x} {y}", s="#c6ddec", sw=3))
    return f


def retrato(x, y, w, h, quen):
    """Unha foto grande do álbum; (x, y) é a esquina."""
    f = [rrect(x, y, w, h, 2, f=BRANCO, s=LIÑA, sw=1.4), rrect(x + 2, y + 2, w - 4, h - 4, 1, f={"avo": "#ffe3a8", "nai": "#cdeccf", "lua": "#ffd3dc"}[quen])]
    cx, cy, r = x + w / 2, y + h * .46, min(w, h) * .25
    if quen == "lua":
        return f + lua_icona(cx, y + h - 2.5, h * .86, ollos="abertos", brazo_e=10, brazo_d=-10)
    roupa = "#3f9a5e" if quen == "avo" else "#ee8a2b"
    base = y + h - 2
    f.append(ruta(f"M{cx-r*1.5} {base} C{cx-r*1.5} {base-r*1.7} {cx+r*1.5} {base-r*1.7} {cx+r*1.5} {base} Z", f=roupa, s=LIÑA, sw=1.3))
    if quen == "nai":
        for dx, dy in ((-1.05, -.5), (1.05, -.5), (-1.2, .15), (1.2, .15), (-1.1, .8), (1.1, .8), (-.6, -1), (.6, -1), (0, -1.15)):
            f.append(elipse(_n(cx + dx * r), _n(cy + dy * r), _n(r * .5), _n(r * .5), f=NEGRO, s=LIÑA, sw=1))
    cara = [elipse(0, 0, 20, 19.4, f="#f4c49c", s=LIÑA, sw=2.2)] + _cara(20, "abertos", "aberta" if quen == "nai" else "sorriso", (0, 0), "#f4c49c")
    if quen == "nai":
        cara += [ruta("M-19 -4 C-20 -26 20 -26 19 -4 C8 -16 -8 -12 -19 -4 Z", f=NEGRO, s=LIÑA, sw=1.6)]
    else:
        cara += boina_formas()
    f += poner(cara, e=r / 20, dx=cx, dy=cy)
    if quen == "nai":
        f += man_aberta(cx + r * 1.75, cy + r * .5, r / 40, "#f4c49c")
    return f


def boina_formas(R=20):
    return [ruta(f"M{-R*1.05} {-R*.48} C{-R*1.35} {-R*1.5} {R*.9} {-R*1.75} {R*1.25} {-R*.8} C{R*1.3} {-R*.5} {R*1.1} {-R*.4} {R*.95} {-R*.5} Q0 {-R*.9} {-R*1.05} {-R*.48} Z", f=BOINA, s=LIÑA, sw=1.8),
            ruta(f"M{R*.1} {-R*1.44} L{R*.18} {-R*1.68}", s=LIÑA, sw=3),
            ruta(f"M-9 {R*.34} Q-4 {R*.2} 0 {R*.3} Q4 {R*.2} 9 {R*.34}", s="#b9b6b0", sw=3.2)]


def avo(x, chan_y, alto, **kw):
    e = alto / 130
    hy = kw["cadeira"][1] if kw.get("cadeira") else chan_y - 52 * e
    hx = kw["cadeira"][0] if kw.get("cadeira") else x
    cx, cy = hx + kw.get("inclina", 0), hy - (46 + 14) * e
    return p(AVO, x, chan_y, alto, **kw) + poner(boina_formas(17), e=e, dx=cx, dy=cy)


def album(x, y, w, h, esq, dta):
    """O álbum aberto: dúas follas; `esq` e `dta` son o que vai en cada unha."""
    f = [rrect(x - 3, y - 2, w + 6, h + 5, 3, f="#8a3b2e", s=LIÑA, sw=1.8), rrect(x, y, w / 2, h, 1.5, f="#fbf4e1", s=LIÑA, sw=1.2),
         rrect(x + w / 2, y, w / 2, h, 1.5, f="#fbf4e1", s=LIÑA, sw=1.2)]
    return f + esq + dta


def conto_002_s2_1():
    f = salon2() + sofa(14, 34, 132, 52, "#e0a53c")
    f += sentada_a(AVOA, 112, 96, 92, banco=36, man_d=(136, 74), inclina=-4, mira=(-1, .7), boca="aberta")
    f += nb(BRAIS, 47, 78, 44, mira=(1, .8), ollos="grandes", boca="o", man_e=(36, 72), man_d=(62, 70))
    f += album(52, 67, 78, 30, retrato(57, 70, 28, 24, "avo"), retrato(97, 70, 28, 24, "nai"))
    f += brazo((107, 52), (112, 70), (92, 74), AVOA["roupa"], .66, AVOA["pel"]) + dedo((92, 74), (80, 78), AVOA["pel"], 3.4)
    f += golpes(71, 66, 5, "#e2574c", 3, -130, -50)
    return f


def conto_002_s2_2():
    f = salon2(66) + sofa(6, 24, 150, 56, "#e0a53c")
    f += nb(BRAIS, 33, 82, 48, mira=(1, .6), ollos="grandes", boca="aberta", man_e=(18, 72), man_d=(50, 74))
    f += sentada_a(AVOA, 141, 100, 100, banco=34, man_e=(141, 90), man_d=(150, 84), mira=(-1, .7), boca="aberta", brazos="detras")
    f += lua_icona(72, 46, 34, ollos="abertos", cabeza=5, mans=False)
    f += album(50, 44, 80, 52, retrato(54, 49, 30, 24, "avo"), retrato(92, 47, 36, 46, "nai"))
    f += [rrect(55, 79, 28, 12, 1.5, f="#e9d9b6")]
    f += brazo((137, 49), (150, 80), (132, 74), AVOA["roupa"], .8, AVOA["pel"]) + dedo((132, 74), (123, 72), AVOA["pel"], 4.4)
    f += golpes(121, 72, 5, "#e2574c", 3, 130, 230)
    return f


def conto_002_s2_3():
    f = salon2(60) + sofa(70, 14, 90, 56, "#e0a53c")
    f += p(AVOA, 128, 148, 130, mira=(-1, .8), ollos="grandes", boca="o", man_e=(96, 100), man_d=(150, 100))
    f += nb(BRAIS, 27, 78, 50, mira=(1, .8), ollos="grandes", boca="aberta", sin_brazos=True)
    f += album(32, 60, 110, 38, retrato(40, 63, 44, 32, "lua"), retrato(96, 63.5, 38, 31, "nai"))
    f += brazo((18, 59), (10, 74), (22, 82), BRAIS["roupa"], .8, BRAIS["pel"])
    f += brazo((36, 59), (29, 78), (34, 81), BRAIS["roupa"], .9, BRAIS["pel"])
    f += dedo((34, 81), (41.5, 81), BRAIS["pel"], 4.6)
    f += golpes(43, 81, 5, "#e2574c", 3, 70, 130)
    return f


def conto_002_s2_4():
    f = salon2(72) + porta_aula(131, 74, 38, 70, "#c98f55")
    f += avo(133, 82, 76, man_d=(152, 32), man_e=(122, 56), mira=(-1, .2), boca="aberta", ollos="risa")
    f += man_aberta(153, 29, .25, AVO["pel"])
    f += sofa(2, 52, 66, 40, "#e0a53c")
    f += sen_brazos(AVOA, 22, 97, 90, mira=(1, .2), boca="aberta", ollos="grandes")
    f += nb(BRAIS, 45, 82, 40, mira=(1, -.3), ollos="grandes", boca="aberta", man_d=(66, 60), man_e=(34, 70), braco=1.25)
    f += dedo((66, 60), (72, 57), BRAIS["pel"], 3.6)
    f += brazo((15, 39), (14, 78), (46, 82), AVOA["roupa"], .8, AVOA["pel"])
    f += [rrect(68, 84, 62, 5, 1.5, f="#b9773f", s=LIÑA, sw=1.6), rrect(72, 89, 4, 11, 1, f="#b9773f", s=LIÑA, sw=1.2), rrect(122, 89, 4, 11, 1, f="#b9773f", s=LIÑA, sw=1.2)]
    f += album(74, 62, 50, 23, retrato(77, 63, 22, 21, "avo"), retrato(102, 65, 19, 17, "nai"))
    return f


def conto_002_s2_5():
    f = salon2(68) + alfombra(76, 90, 68, 11)
    f += sofa(2, 36, 46, 40, "#e0a53c")
    f += p(AVOA, 23, 84, 68, mira=(1, .3), ollos="risa", boca="aberta", man_e=(18, 60), man_d=(30, 60))
    e = 100 / 130
    f += avo(104, 120, 100, cadeira=(104, 86), pe_e=(82, 95), pe_d=(130, 95), man_e=(80, 76), man_d=(128, 76), mira=(-.6, .4), ollos="risa", boca="recta")
    cx, cy = 104, 86 - 60 * e
    f += [ruta(f"M{cx-5} {cy+7} Q{cx} {cy+9} {cx+5} {cy+7} C{cx+7} {cy+19} {cx-7} {cy+19} {cx-5} {cy+7} Z", f="#ef7f91", s=LIÑA, sw=1.3), ruta(f"M{cx} {cy+9} L{cx} {cy+14}", s="#c94f6a", sw=1.1)]
    f += album(78, 63, 54, 30, retrato(81, 66, 23, 24, "nai"), retrato(106, 66, 23, 24, "avo"))
    f += man((78, 72), AVO["pel"], 4.4) + man((132, 72), AVO["pel"], 4.4)
    f += nb(BRAIS, 58, 95, 43, pose="de_pe", man_d=(80, 63), man_e=(44, 78), mira=(1, -.6), boca="aberta", ollos="risa", braco=1.25)
    f += man((80, 63.5), BRAIS["pel"], 3.4)
    f += frecha("M146 40 L146 62", [(146, 69), (142, 60), (150, 60)], "#3c8dd9", 2.4)
    return f


# ============================================================ 003 · Noa
def cuarto3(y=72):
    f = parede("#e7defa", y, "#c99a68", "#8a5a34")
    return f


def mobil(x=80, y=0):
    f = [ruta(f"M{x} {y} L{x} {y+6} M{x-24} {y+6} L{x+24} {y+6}", s="#8a5a34", sw=1.8)]
    for dx, l, c in ((-24, 9, "#f2b92c"), (0, 5, "#f2766b"), (24, 11, "#5aa5c0")):
        f += [ruta(f"M{x+dx} {y+6} L{x+dx} {y+l+4}", s="#8a5a34", sw=.9)] + estrela(x + dx, y + l + 9, 6, c)
    return f


def randeeira(x, chan_y=96, t=1.0):
    """A cadeira de abanear, de fronte e de lado: respaldo, asento e os patíns curvos."""
    cor = "#b9773f"
    f = [ruta("M-24 -58 Q0 -72 24 -58 L22 -22 L-22 -22 Z", f=cor, s=LIÑA, sw=1.8)]
    f += [ruta(f"M{dx} -57 L{dx} -24", s="#8a5a34", sw=2) for dx in (-12, 0, 12)]
    for l in (-1, 1):
        f += [ruta(f"M{l*23} -22 L{l*25} -6", s=LIÑA, sw=6.4), ruta(f"M{l*23} -22 L{l*25} -6", s=cor, sw=4)]
    f += [ruta("M-38 -11 Q0 8 38 -11", s=LIÑA, sw=7), ruta("M-38 -11 Q0 8 38 -11", s=cor, sw=4.4),
          rrect(-27, -24, 54, 10, 4, f="#5aa5c0", s=LIÑA, sw=1.8)]
    return poner(f, e=t, dx=x, dy=chan_y)


def bracos_randeeira(x, chan_y=96, t=1.0):
    f = []
    for l in (-1, 1):
        d = f"M{l*20} -40 Q{l*31} -40 {l*30} -26 L{l*29} -14"
        f += [ruta(d, s=LIÑA, sw=6.4), ruta(d, s="#b9773f", sw=4)]
    return poner(f, e=t, dx=x, dy=chan_y)


def pai_n(x, chan_y, alto, **kw):
    return p(PAI_NOA, x, chan_y, alto, **kw)


def sen_brazos(asp, x, chan_y, alto, **kw):
    """Persoa sen os brazos de serie, para pintarlle outros."""
    e = alto / 130
    hx, hy = kw["cadeira"] if kw.get("cadeira") else (x, chan_y - 52 * e)
    sx, sy = hx + kw.get("inclina", 0), hy - 46 * e
    return p(asp, x, chan_y, alto, man_e=(sx - 4 * e, sy + 12 * e), man_d=(sx + 4 * e, sy + 12 * e), braco=.06, brazos="detras", **kw)


def pai_barba(x, chan_y, alto, brazos_=(), **kw):
    """O papá de Noa: barba curta que deixa ver a boca. `brazos_`: (cóbado_e, man_e, cóbado_d, man_d) en unidades propias."""
    e = alto / 130
    hx, hy = kw["cadeira"] if kw.get("cadeira") else (x, chan_y - 52 * e)
    sx, sy = hx + kw.get("inclina", 0), hy - 46 * e
    asp = dict(PAI_NOA, barba=False)
    if kw.get("pelo"):
        asp["pelo"] = kw.pop("pelo")
    kw["mira"] = (0, kw.get("mira", (0, 0))[1])  # a boca no centro da barba
    f = sen_brazos(asp, x, chan_y, alto, **kw)
    cab = kw.get("cabeza", (0, 0))
    cx, cy, R, mx = sx + cab[0], sy - 14 * e + cab[1], 17 * e, 0
    barba = (f"M{cx-R*.6} {cy+R*.7} C{cx-R*.35} {cy+R*.86} {cx+R*.35} {cy+R*.86} {cx+R*.6} {cy+R*.7} "
             f"C{cx+R*.6} {cy+R*1.36} {cx-R*.6} {cy+R*1.36} {cx-R*.6} {cy+R*.7} Z")
    f += [ruta(barba, f="#2b1c12", s=LIÑA, sw=1)]
    if brazos_:
        ee, me, ed, md = brazos_
        for l, cb, mn in ((-1, ee, me), (1, ed, md)):
            a = (sx + l * 11 * e, sy + 8 * e)
            b = (sx + cb[0] * e, sy + cb[1] * e)
            c = (sx + mn[0] * e, sy + mn[1] * e)
            d = f"M{a[0]} {a[1]} L{b[0]} {b[1]} L{c[0]} {c[1]}"
            f += [ruta(d, s=LIÑA, sw=12 * e), ruta(d, s=PAI_NOA["roupa"], sw=9 * e), elipse(c[0], c[1], 5.6 * e, 5.6 * e, f=PAI_NOA["pel"], s=LIÑA, sw=1)]
    return f


def bico(cx, cy):
    return [elipse(cx, cy, 5.4, 4.4, f="#e98a93", s=LIÑA, sw=1.4), elipse(cx, cy, 1.8, 2, f="#8f1d2c")]


def conto_003_s3_1():
    f = cuarto3() + mobil(108, 0) + alfombra(78, 91, 70, 9)
    f += randeeira(111, 96, 1.05)
    f += nb(NOA, 111, 74, 47, boca="recta", mira=(-1, .1), man_e=(98, 66), man_d=(124, 66))
    f += bracos_randeeira(111, 96, 1.05)
    f += pai_barba(40, 104, 104, cadeira=(38, 86), inclina=13, cabeza=(4, 2), pe_e=(16, 96), pe_d=(60, 96), mira=(1, .1), boca="recta", ollos="grandes", brazos_=((-16, 30), (2, 50), (22, 28), (38, 36)))
    e = 104 / 130
    cx, cy = 38 + 13 + 4, 86 - 60 * e + 2  # cellas levantadas
    f += liñas(f"M{cx-7} {cy-7} q4 -4 8 -2 M{cx+4} {cy-9} q5 -2 8 2", LIÑA, 1.8)
    return f


def conto_003_s3_2():
    f = cuarto3() + mobil(112, 0) + alfombra(78, 91, 70, 9)
    f += randeeira(119, 96, .98)
    f += nb(NOA, 119, 75, 44, boca="media", mira=(-1, -.2), ollos="grandes", man_e=(108, 66), man_d=(130, 66))
    f += bracos_randeeira(119, 96, .98)
    f += pai_barba(47, 95, 88, mira=(1, .2), boca="recta", ollos="risa", brazos_=((-38, 16), (-9, 32), (38, 16), (9, 32)))
    e = 88 / 130
    cy = 95 - 112 * e
    f += poner(bico(0, 0), dx=47, dy=cy + 7)
    f += liñas("M18 38 q-6 6 0 13 M12 34 q-9 10 0 21 M76 38 q6 6 0 13 M82 34 q9 10 0 21", "#e2574c", 2)
    f += lua_icona(84, 96, 30, ollos="abertos", cabeza=-5)
    return f


def conto_003_s3_3():
    f = fondo("#e7defa") + mobil(80, 0)
    f += randeeira(112, 112, 1.3)
    f += nb(NOA, 112, 88, 64, boca="media", mira=(-1, 0), ollos="grandes", man_e=(96, 74), man_d=(128, 74))
    for dx in (-16, 16):
        f += liñas(f"M{112+dx-1.6} 52 q2 2.4 0 4.8", "#c0605a", 1.6)
    f += bracos_randeeira(112, 112, 1.3)
    f += pai_barba(38, 132, 128, mira=(1, 0), boca="o", ollos="grandes", brazos_=((-34, 16), (-9, 30), (34, 16), (9, 30)))
    f += golpes(142, 30, 5, "#e2a03c", 4, -110, 20)
    return f


def conto_003_s3_4():
    f = cuarto3() + mobil(112, 0) + alfombra(78, 91, 70, 9)
    f += randeeira(118, 96, .98)
    f += nb(NOA, 118, 74, 45, boca="aberta", ollos="risa", man_e=(101, 68), man_d=(135, 68), pe_e=(91, 49), pe_d=(147, 49), braco=1.0)
    f += bracos_randeeira(118, 96, .98)
    f += liñas("M88 52 q-5 5 -2 11 M148 52 q5 5 2 11", "#3c8dd9", 2)
    f += pai_barba(50, 95, 88, pelo="punta", mira=(1, -.3), boca="aberta", ollos="risa", pe_e=(38, 93), pe_d=(68, 86), inclina=3,
                   brazos_=((-34, 4), (-46, -24), (34, 22), (48, 2)))
    e = 88 / 130
    cx, cy = 53, 95 - 112 * e
    f += [ruta(f"M{cx-2.6} {cy+7.4} L{cx+2.6} {cy+7.4} C{cx+4} {cy+16} {cx-4} {cy+16} {cx-2.6} {cy+7.4} Z", f="#ef7f91", s=LIÑA, sw=1.1),
          ruta(f"M{cx} {cy+8.4} L{cx} {cy+11.6}", s="#c94f6a", sw=.9)]
    f += frecha("M30 92 Q50 100 72 92", [(77, 89), (69, 91), (73, 97)], "#6b4bb0", 2)
    f += lua_icona(10, 94, 24, ollos="contentos", cabeza=5)
    return f


def conto_003_s3_5():
    f = cuarto3() + mobil(80, 0) + alfombra(78, 91, 74, 10)
    f += randeeira(30, 94, .95)
    f += nb(NOA, 31, 74, 45, boca="aberta", mira=(1, .2), ollos="grandes", man_d=(58, 58), man_e=(18, 64), braco=1.35)
    f += dedo((58, 58), (65, 58), NOA["pel"], 3.4)
    f += bracos_randeeira(30, 94, .95)
    f += lua_icona(85, 92, 54, ollos="pechados", boca="aberta", cola="alta")
    mx, my = lp(85, 92, 54, 0, -23)
    f += [elipse(mx, my + 2, 6.4, 7, f="#8f1d2c", s=LIÑA, sw=1.3), elipse(mx, my + 5.4, 4.4, 3, f="#f27c8d")]
    f += pai_barba(134, 95, 88, mira=(-1, .4), boca="aberta", ollos="risa", brazos_=((-36, 16), (-9, 32), (32, 16), (9, 32)))
    f += liñas("M112 44 q-6 6 0 13 M156 44 q6 6 0 13", "#e2574c", 2)
    return f


# ============================================================ 004 · Iago
def salon4(y=66):
    f = parede("#dff0d8", y, "#d2a06a", "#9a6c3c")
    return f


def alfombra_cores(cx, cy, rx, ry):
    return [elipse(cx, cy, rx, ry, f="#e2574c", s=LIÑA, sw=1.4), elipse(cx, cy, rx * .78, ry * .76, f="#f2b92c"),
            elipse(cx, cy, rx * .55, ry * .52, f="#5aa5c0"), elipse(cx, cy, rx * .3, ry * .27, f="#9a6fd4")]


def cambiador(x, chan_y, t=1.0):
    f = [rrect(-20, -36, 4, 36, 1, f="#b9773f", s=LIÑA, sw=1.4), rrect(16, -36, 4, 36, 1, f="#b9773f", s=LIÑA, sw=1.4),
         rrect(-19, -18, 38, 4, 1, f="#b9773f", s=LIÑA, sw=1.4), rrect(-22, -40, 44, 6, 2, f="#b9773f", s=LIÑA, sw=1.6),
         rrect(-20, -46, 40, 7, 3.5, f="#bfe6f5", s=LIÑA, sw=1.6), rrect(-22, -50, 5, 11, 2.4, f="#8fcbe0", s=LIÑA, sw=1.4),
         rrect(17, -50, 5, 11, 2.4, f="#8fcbe0", s=LIÑA, sw=1.4)]
    return poner(f, e=t, dx=x, dy=chan_y)


def coello(x, y, t=1.0, xiro=0):
    """O coello de peluche; (x, y) é o centro da cabeza."""
    g, r = "#b7bcc6", "#f2a9b8"
    f = []
    for l in (-1, 1):
        f += [ruta(f"M{l*3} -8 C{l*1} -38 {l*17} -40 {l*13} -6 Z", f=g, s=LIÑA, sw=1.7), ruta(f"M{l*6} -11 C{l*5} -29 {l*13} -31 {l*10} -10 Z", f=r)]
    for d in ("M-7 13 L-16 22", "M7 13 L16 22", "M-5 26 L-9 38", "M5 26 L9 38"):
        f += [ruta(d, s=LIÑA, sw=8.6), ruta(d, s=g, sw=6)]
    f += [elipse(0, 20, 11, 13, f=g, s=LIÑA, sw=1.8), elipse(0, 22, 6, 8, f="#eef0f4"), elipse(0, 0, 13, 12, f=g, s=LIÑA, sw=1.8), elipse(0, 5, 7, 5, f="#eef0f4")]
    f += [elipse(-5, -2, 1.9, 2.3, f=NEGRO), elipse(5, -2, 1.9, 2.3, f=NEGRO), poli([(-2, 2.4), (2, 2.4), (0, 4.6)], f=r), ruta("M-3 7 Q-1.4 8.6 0 6.4 Q1.4 8.6 3 7", s=LIÑA, sw=1.1)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def orella(x, y, t=1.0, xiro=0):
    f = [ruta("M-6 2 C-12 -34 12 -36 6 2 Z", f="#b7bcc6", s=LIÑA, sw=1.8), ruta("M-3 0 C-6 -24 6 -25 3 0 Z", f="#f2a9b8")]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def cochecito(x, chan_y, t=1.0, asoma=()):
    """O cochecito azul coa manta amarela; `asoma` queda entre a caixa e a manta."""
    f = [ruta("M22 -36 L34 -52 L40 -52", s=LIÑA, sw=5), ruta("M22 -36 L34 -52 L40 -52", s="#6b7280", sw=2.8)]
    f += [ruta("M-16 -18 L10 -8 M16 -18 L-10 -8", s=LIÑA, sw=4), ruta("M-16 -18 L10 -8 M16 -18 L-10 -8", s="#6b7280", sw=2)]
    for cx in (-15, 15):
        f += [elipse(cx, -7, 7, 7, f="#374151", s=LIÑA, sw=1.6), elipse(cx, -7, 2.4, 2.4, f="#e5e7eb")]
    f += [ruta("M-28 -38 L28 -38 C28 -20 16 -15 0 -15 C-16 -15 -28 -20 -28 -38 Z", f="#3c7fd0", s=LIÑA, sw=2),
          ruta("M8 -38 C8 -62 30 -62 30 -38 Z", f="#2f66ad", s=LIÑA, sw=1.8)]
    f = poner(f, e=t, dx=x, dy=chan_y)
    manta = [ruta("M-27 -39 Q-18 -50 -6 -45 Q6 -51 16 -41 L16 -34 Q0 -30 -27 -34 Z", f="#ffd12e", s=LIÑA, sw=1.8),
             ruta("M-22 -38 Q-8 -41 12 -37", s="#e2a81c", sw=1.4)]
    return f + list(asoma) + poner(manta, e=t, dx=x, dy=chan_y)


def coxin(x, y, t=1.0, xiro=0):
    f = [ruta("M-17 -10 Q0 -6 17 -10 Q13 0 17 10 Q0 6 -17 10 Q-13 0 -17 -10 Z", f="#f2766b", s=LIÑA, sw=1.8), elipse(0, 0, 3, 3, f="#ffd23f", s=LIÑA, sw=1)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def pai_i(x, chan_y, alto, **kw):
    return p(PAI_IAGO, x, chan_y, alto, **kw)


def conto_004_s4_1():
    f = salon4() + cambiador(20, 68, .8) + cochecito(100, 66, .55) + alfombra_cores(72, 88, 64, 12)
    f += pai_i(134, 96, 88, cadeira=(134, 76), inclina=-8, pe_e=(118, 93), pe_d=(150, 93), man_e=(110, 64), man_d=(150, 72), mira=(-1, .5), boca="aberta")
    f += man_aberta(109, 63, .23, PAI_IAGO["pel"])
    f += [elipse(94, 90, 18, 4.4, f="#00000033")]
    f += nb(IAGO, 55, 93, 52, pose="gatea", man_d=(85, 72), man_e=(68, 90), mira=(1, .8), boca="o", ollos="grandes", braco=1.2, brazos="arriba")
    f += coxin(96, 73, 1.05, -32)
    f += man((85, 72), IAGO["pel"], 4.2) + man((83, 80), IAGO["pel"], 4.2)
    return f


def conto_004_s4_2():
    f = salon4(70) + cambiador(122, 94, 1.2)
    f += golpes(122, 30, 5, "#6b6478", 3, -130, -50)
    f += pai_i(48, 95, 88, man_e=(46, 68), man_d=(78, 68), mira=(1, .2), boca="recta", ollos="preocupado", brazos="detras")
    f += nb(IAGO, 66, 70, 42, mira=(1, .1), boca="o", ollos="preocupado", man_e=(44, 46), man_d=(89, 46), braco=1.35)
    f += man_aberta(42, 44, .2, IAGO["pel"]) + man_aberta(91, 44, .2, IAGO["pel"])
    f += brazo_por_riba((41, 49), (74, 72), PAI_IAGO, .66, 10)
    f += coxin(94, 87, .9, 8)
    return f


def conto_004_s4_3():
    f = salon4(68) + alfombra_cores(88, 92, 66, 8)
    f += cochecito(98, 94, 1.15, orella(82, 50, 1.1, -14))
    f += lua_icona(60, 94, 48, ollos="abertos", cabeza=18, brazo_e=10, brazo_d=-10)
    f += pai_i(146, 97, 88, man_e=(135, 70), man_d=(146, 39), mira=(-1, .5), boca="o", brazos="arriba", braco=.8)
    e = 88 / 130
    f += dedo((146, 39), (144, 31), PAI_IAGO["pel"], 3)
    f += nb(IAGO, 130, 71, 34, mira=(-1, .3), boca="aberta", ollos="grandes", man_e=(104, 47), man_d=(142, 62), braco=1.7)
    f += dedo((104, 47), (95, 41), IAGO["pel"], 3)
    f += brazo_por_riba((140, 50), (122, 72), PAI_IAGO, .62, 7)
    f += golpes(80, 22, 6, "#e2a03c", 5, -170, -10)
    return f


def conto_004_s4_4():
    f = salon4(70) + alfombra_cores(76, 92, 70, 8)
    f += pai_i(26, 95, 84, cadeira=(24, 78), inclina=8, pe_e=(10, 92), pe_d=(42, 92), man_e=(42, 74), man_d=(54, 74), mira=(1, -.2), boca="o", ollos="grandes", brazos="detras")
    f += cochecito(119, 94, 1.05)
    f += [ruta("M108 54 Q96 60 94 74 Q104 74 118 58 Z", f="#ffd12e", s=LIÑA, sw=1.6)]
    f += coello(116, 42, .95, -110)
    f += nb(IAGO, 70, 94, 48, pose="de_pe", man_d=(96, 51), man_e=(58, 74), braco=1.4, mira=(1, -.6), boca="aberta", ollos="risa", pe_e=(64, 90), pe_d=(78, 90), brazos="arriba")
    f += man((96, 51), IAGO["pel"], 4.4)
    f += brazo((31, 55), (46, 86), (66, 76), PAI_IAGO["roupa"], .6, PAI_IAGO["pel"])
    f += frecha("M146 50 Q128 70 108 66", [(102, 65), (111, 61), (110, 70)], "#3c8dd9", 2.4)
    return f


def papa_gatas(asp):
    """O papá a catro patas, de costas, coa cabeza baixo a punta da alfombra."""
    f = []
    for d in ("M118 52 L112 90 L90 94", "M132 54 L130 91 L108 97"):
        f += [ruta(d, s=LIÑA, sw=13), ruta(d, s=asp["pantalon"], sw=10.6)]
    f += [elipse(88, 94, 7, 4.6, f=asp["zapatos"], s=LIÑA, sw=1.6), elipse(106, 96.4, 7, 4, f=asp["zapatos"], s=LIÑA, sw=1.6)]
    return f


def cabeza_adulta(asp, cx, cy, e, mira=(0, 0), boca="sorriso", ollos="abertos"):
    R = 17
    tras, diante = _pelo(asp["pelo"], R, asp["cor_pelo"], "#ffd23f")
    cara = [elipse(-R + 1, 1, 3.4, 4, f=asp["pel"], s=LIÑA, sw=1.6), elipse(R - 1, 1, 3.4, 4, f=asp["pel"], s=LIÑA, sw=1.6),
            elipse(0, 0, R, R * .96, f=asp["pel"], s=LIÑA, sw=2)] + _cara(R, ollos, boca, mira, asp["pel"])
    return poner(tras + cara + diante, e=e, dx=cx, dy=cy)


def conto_004_s4_5():
    f = salon4(62)
    f += cochecito(28, 82, .92, orella(21, 43, .95, -14))
    f += nb(IAGO, 55, 95, 46, mira=(1, .6), boca="aberta", ollos="risa", sin_brazos=True)
    f += brazo((47, 77), (38, 86), (50, 76), IAGO["roupa"], .7, IAGO["pel"])
    f += brazo((63, 77), (74, 86), (60, 76), IAGO["roupa"], .7, IAGO["pel"])
    ax = PAI_IAGO
    # alfombra coa punta levantada
    f += [poli([(104, 94), (150, 92), (158, 100), (100, 100)], f="#e2574c", s=LIÑA, sw=1.8),
          poli([(126, 94), (150, 92), (155, 70)], f="#f2b92c", s=LIÑA, sw=1.8)]
    # papá a gatas, de perfil, cara á dereita
    for d in ("M96 72 L90 93 L76 95", "M108 66 L122 80 L124 93"):
        cor = ax["pantalon"] if d.startswith("M96") else ax["roupa"]
        f += [ruta(d, s=LIÑA, sw=12), ruta(d, s=cor, sw=9.6)]
    f += [elipse(74, 94.5, 6, 4.4, f=ax["zapatos"], s=LIÑA, sw=1.6), elipse(124, 94, 4.4, 4, f=ax["pel"], s=LIÑA, sw=1.6)]
    corpo = "M92 66 C96 54 112 54 124 60 C132 66 128 78 118 78 C108 76 100 80 92 80 C86 78 88 70 92 66 Z"
    f += [ruta(corpo, f=ax["roupa"], s=LIÑA, sw=2), ruta("M104 58 L103 76 M114 58 L114 76", s=ax["raias"], sw=2),
          ruta("M92 66 C96 60 102 60 104 62 L101 79 C96 80 92 80 92 80 C86 78 88 70 92 66 Z", f=ax["pantalon"], s=LIÑA, sw=1.6)]
    f += cabeza_adulta(ax, 129, 56, .76, mira=(1, 1), boca="o", ollos="grandes")
    d = "M117 70 Q136 90 154 74"
    f += [ruta(d, s=LIÑA, sw=9.6), ruta(d, s=ax["roupa"], sw=7.2), elipse(154.5, 73, 4, 4, f=ax["pel"], s=LIÑA, sw=1.5)]
    return f


# ============================================================ 005 · Martiño
def cuarto5(y=68):
    f = parede("#ffe2cc", y, "#c99a68", "#8a5a34")
    return f + fiestra(8, 8, 26, 24)


def nai_m(x, chan_y, alto, **kw):
    return p(NAI_MARTIÑO, x, chan_y, alto, **kw)


def conto_005_s1_1():
    f = cuarto5() + alfombra(80, 89, 72, 11)
    f += nai_m(120, 96, 90, cadeira=(122, 74), inclina=-12, cabeza=(-2, 1), pe_e=(108, 93), pe_d=(146, 93), man_d=(132, 74), man_e=(84, 78), braco=1.3, mira=(-1, .2), boca="recta", ollos="pensa")
    m = dict(MARTIÑO)
    f += nb(m, 62, 94, 60, ollos="risa", boca="aberta", sin_brazos=True)
    f += dedo((84, 78), (71, 80), NAI_MARTIÑO["pel"], 4)
    f += golpes(70, 80, 4, "#e2574c", 3, 60, 130)
    for l in (-1, 1):
        x = 62 + l * 10
        f += brazo((62 + l * 11, 70), (62 + l * 27, 72), (x, 53), MARTIÑO["roupa"], .85)
        f += man_aberta(x, 52, .36, MARTIÑO["pel"])
    return f


def conto_005_s1_2():
    f = cuarto5() + alfombra(80, 90, 74, 10)
    f += nai_m(126, 100, 94, cadeira=(126, 82), inclina=-14, cabeza=(-6, 4), pe_e=(110, 96), pe_d=(152, 96), man_e=(87, 68), man_d=(97, 78), braco=1.25, mira=(-1, .4), boca="recta", ollos="preocupado")
    f += nb(MARTIÑO, 50, 93, 60, pe_d=(87, 69), pe_e=(28, 88), mira=(1, .4), ollos="grandes", boca="aberta", sin_brazos=True)
    # unha man aínda tapa; a outra abre un burato entre os dedos
    f += brazo((39, 69), (24, 70), (40, 52), MARTIÑO["roupa"], .85) + man_aberta(40, 51, .36, MARTIÑO["pel"])
    f += brazo((61, 69), (80, 60), (70, 53), MARTIÑO["roupa"], .85) + man_aberta(70, 52, .3, MARTIÑO["pel"], 3)
    f += man((90, 74), NAI_MARTIÑO["pel"], 4) + dedo((98, 60), (92, 65), NAI_MARTIÑO["pel"], 3.6) + man((99, 60), NAI_MARTIÑO["pel"], 3.6)
    f += liñas("M80 56 q3 -4 7 -3 M94 54 q4 0 5 4", "#6b6478", 1.6)
    return f


def conto_005_s1_3():
    f = cuarto5(64) + alfombra(80, 89, 76, 11)
    f += lua_icona(89, 89, 48, pose="de_pe", ollos="contentos", cola="alta", brazo_e=20, brazo_d=-10)
    tx, ty = lp(89, 89, 48, 34, -26, "de_pe")
    f += nai_m(138, 96, 88, cadeira=(138, 74), inclina=-8, pe_e=(124, 93), pe_d=(154, 93), man_e=(tx + 12, ty - 2), man_d=(146, 74), mira=(-1, .5), boca="o", ollos="pensa", braco=1.2)
    f += dedo((tx + 12, ty - 2), (tx + 1, ty), NAI_MARTIÑO["pel"], 3.6)
    f += nb(MARTIÑO, 38, 94, 56, ollos="risa", boca="aberta", man_e=(14, 76), braco=1.2, man_d=(48, 52), cab=(-2, 0), sin_brazos=True)
    f += brazo((28, 72), (16, 80), (14, 66), MARTIÑO["roupa"], .8, MARTIÑO["pel"])
    f += brazo((48, 72), (68, 66), (52, 54), MARTIÑO["roupa"], .8) + man_aberta(50, 52, .3, MARTIÑO["pel"])
    f += liñas("M10 40 q-5 5 -1 11 M20 22 l3 7 M58 22 l-4 7", "#e2a03c", 2)
    return f


def ollos_bizcos(cx, cy, e):
    """Pinta os dous ollos mirando cara ao nariz."""
    f = []
    for l in (-1, 1):
        x, y = cx + l * 8.4 * e, cy + 3 * e
        f += [elipse(_n(x), _n(y), _n(5 * e), _n(5.4 * e), f=BRANCO, s=LIÑA, sw=1.3),
              elipse(_n(x - l * 2.2 * e), _n(y + 1.4 * e), _n(3 * e), _n(3.4 * e), f=NEGRO),
              elipse(_n(x - l * 1.4 * e), _n(y), _n(1 * e), _n(1 * e), f=BRANCO)]
    return f


def conto_005_s1_4():
    f = fondo("#ffe2cc")
    for x, y in ((14, 14), (80, 10), (146, 16), (10, 58), (150, 62)):
        f += corazon(x, y, 3.4, "#f7b39a")
    f += nai_m(120, 168, 152, man_e=(100, 130), man_d=(150, 130), inclina=-10, mira=(-1, .7), ollos="abertos", boca="sorriso")
    alto = 100
    e = alto / 66
    x, y = 52, 118
    f += nb(MARTIÑO, x, y, alto, mira=(0, 0), boca="aberta", sin_brazos=True)
    cx, cy = x, y - 49 * e
    f += ollos_bizcos(cx, cy, e)
    nx, ny = cx, cy + 9 * e
    f += [elipse(nx, ny - 1, 3.6, 3, f="#d98c66")]
    f += brazo((32, 84), (2, 102), (13, ny + 10), MARTIÑO["roupa"], 1.3, MARTIÑO["pel"])
    f += dedo((14, ny + 8), (nx - 2.6, ny - .6), MARTIÑO["pel"], 5.6)
    f += golpes(nx, ny - 2, 5, "#e2574c", 3, -120, -60)
    return f


def conto_005_s1_5():
    f = fondo("#ffe2cc")
    alto = 132
    e = alto / 130
    x, chan = 110, 166
    f += nai_m(x, chan, alto, man_e=(90, 130), man_d=(136, 130), mira=(-.3, .3), ollos="risa", boca="aberta")
    nx, ny = x - 2, chan - 112 * e + 5.6
    f += [elipse(nx, ny, 3.6, 3, f="#e2916c", s=LIÑA, sw=1.3)]
    f += nb(MARTIÑO, 54, 92, 62, mira=(1, -.2), ollos="grandes", boca="aberta", sin_brazos=True)
    f += brazo((43, 67), (32, 80), (34, 84), MARTIÑO["roupa"], .85, MARTIÑO["pel"])
    f += brazo((65, 68), (76, 72), (91, ny + 5), MARTIÑO["roupa"], .95, MARTIÑO["pel"])
    f += dedo((92, ny + 5), (nx - 3.4, ny + .8), MARTIÑO["pel"], 4.4)
    f += golpes(nx, ny, 6, "#e2574c", 3, -120, -60) + nota_m(140, 22, "#e2574c") + nota_m(150, 56)
    f += lua_icona(76, 99, 27, ollos="abertos", boca="aberta", cabeza=-4)
    return f


# ============================================================ 006 · Sabela
def cuarto6(y=62):
    f = parede("#d9f0ee", y, "#d9a56b", "#9a6c3c")
    return f


def toalla(x=12, y=78, w=136, h=20):
    f = [rrect(x, y, w, h, 5, f="#f7c948", s=LIÑA, sw=1.8)]
    for k in (10, 18, w - 22, w - 14):
        f.append(rrect(x + k, y + 1, 4, h - 2, 1, f="#ffffff"))
    return f


def pai_s(x, chan_y, alto, **kw):
    return p(PAI_SABELA, x, chan_y, alto, **kw)


def volta(cx, cy, r=8, cor="#e2574c"):
    """Unha frecha en círculo: a volta que debuxa o dedo."""
    k = .5523 * r
    return frecha(f"M{cx+r} {cy} C{cx+r} {cy+k} {cx+k} {cy+r} {cx} {cy+r} C{cx-k} {cy+r} {cx-r} {cy+k} {cx-r} {cy} C{cx-r} {cy-k} {cx-k} {cy-r} {cx} {cy-r} C{cx+k*.8} {cy-r} {cx+r*.8} {cy-r*.8} {cx+r*.9} {cy-r*.5}",
                  [(cx + r * 1.18, cy - r * .1), (cx + r * .45, cy - r * .5), (cx + r * 1.15, cy - r * .8)], cor, 2)


def conto_006_s2_1():
    f = cuarto6() + fiestra(10, 10, 28, 26) + toalla()
    f += pai_s(108, 108, 100, cadeira=(110, 86), inclina=-8, cabeza=(-6, 2), man_e=(82, 68), man_d=(138, 84), pe_e=(92, 96), pe_d=(136, 96), mira=(-1, .8), boca="aberta", brazos="detras")
    f += nb(SABELA, 66, 91, 62, pose="tumbado", boca="aberta", ollos="risa")
    f += volta(76, 74, 8)
    f += brazo((99, 60), (101, 77), (86, 66), PAI_SABELA["roupa"], .74, PAI_SABELA["pel"]) + dedo((86, 66), (79, 73), PAI_SABELA["pel"], 4)
    f += nota_m(132, 16) + nota_m(62, 18, "#e2574c")
    return f


def conto_006_s2_2():
    f = cuarto6(58) + toalla(4, 76, 152, 22)
    f += pai_s(104, 120, 118, cadeira=(104, 94), inclina=-6, cabeza=(-6, 2), man_e=(70, 66), man_d=(140, 86), mira=(-1, .8), boca="o", ollos="risa", brazos="detras")
    f += nb(SABELA, 54, 92, 66, pose="tumbado", boca="o", ollos="grandes", mira=(.9, -.2), xiro_cab=-18)
    f += volta(65, 73, 9)
    f += brazo((94, 60), (98, 78), (76, 64), PAI_SABELA["roupa"], .82, PAI_SABELA["pel"]) + dedo((76, 64), (68, 72), PAI_SABELA["pel"], 4.4)
    f += lua_icona(142, 94, 34, ollos="abertos", cabeza=-10)
    f += nota_m(54, 14) + nota_m(132, 14, "#e2574c") + nota_m(40, 26, "#3f8a4a")
    return f


def conto_006_s2_3():
    f = fondo("#d9a56b")
    for y in (20, 44, 68, 92):
        f.append(ruta(f"M0 {y} L160 {y}", s="#9a6c3c55", sw=.9))
    f += [rrect(16, 4, 80, 93, 8, f="#f7c948", s=LIÑA, sw=1.8)]
    for y in (10, 17, 82, 89):
        f.append(rrect(17, y, 78, 3.6, 1, f="#ffffff"))
    f += pai_s(132, 118, 106, cadeira=(132, 92), inclina=-4, cabeza=(-3, 0), man_d=(150, 86), pe_e=(118, 98), pe_d=(150, 98), mira=(-1, .4), boca="aberta", ollos="grandes", brazos="detras")
    x, y, al = 56, 84, 62
    e = al / 66
    f += nb(SABELA, x, y, al, boca="aberta", ollos="risa", man_e=(x - 27, 55), man_d=(x + 27, 55), sin_pernas=True, braco=1.1)
    for l in (-1, 1):
        d = f"M{x+l*9} {y-7} L{x+l*27} {y-20} L{x+l*8} {y-9}"
        f += [ruta(d, s=LIÑA, sw=12.6), ruta(d, s=SABELA["pel"], sw=10)]
        f += [elipse(x + l * 7.5, y - 7, 6.4, 7, f=SABELA["pel"], s=LIÑA, sw=1.6), elipse(x + l * 7.5, y - 5.6, 3, 3, f="#e9a178")]
        f += [elipse(x + l * 7.5 + k * 2.8, y - 11 + abs(k) * .7, 1.1, 1.1, f="#e9a178") for k in (-1, 0, 1)]
    f += brazo((119, 56), (102, 72), (103, 46), PAI_SABELA["roupa"], .8, PAI_SABELA["pel"]) + dedo((103, 46), (99, 39), PAI_SABELA["pel"], 4)
    f += volta(98, 28, 9)
    return f


def conto_006_s2_4():
    f = cuarto6() + toalla()
    f += pai_s(118, 108, 100, cadeira=(120, 86), inclina=-9, cabeza=(-4, 0), man_e=(90, 44), man_d=(144, 84), pe_e=(102, 96), pe_d=(148, 96), mira=(-1, .6), boca="recta", ollos="pensa", brazos="detras")
    f += nb(SABELA, 60, 91, 62, pose="tumbado", boca="media", ollos="grandes", mira=(1, -.4), barriga=15, pe_e=(88, 84), pe_d=(100, 86), man_e=(54, 84), man_d=(78, 86), xiro_cab=-14)
    f += brazo((110, 55), (96, 62), (91, 38), PAI_SABELA["roupa"], .74, PAI_SABELA["pel"]) + dedo((91, 38), (80, 44), PAI_SABELA["pel"], 4.4)
    f += frecha("M68 62 L71 52", [(72.6, 47), (67, 53), (74.6, 55)], "#3c8dd9", 2.4)
    return f


def conto_006_s2_5():
    f = cuarto6(60) + toalla(4, 80, 152, 18)
    f += pai_s(114, 108, 104, cadeira=(116, 84), mira=(-.8, .8), boca="aberta", ollos="risa", man_d=(140, 84), pe_e=(100, 97), pe_d=(136, 97), brazos="detras")
    f += nb(SABELA, 27, 92, 48, pose="sentado", boca="aberta", ollos="risa", man_e=(12, 76), man_d=(46, 74))
    x, y, al = 66, 95, 56
    nx, cy = 116 - 60 * 0, 84 - 60 * .8
    d = f"M{x+6} {y-8} C{x+26} {y-18} {x+12} {y-48} {nx-5} {cy+14}"
    f += [ruta(d, s=LUA_PERFIL, sw=7.4), ruta(d, s=LUA_CORPO, sw=4.6)]
    f += lua_icona(x, y, al, ollos="contentos", boca="aberta", brazo_e=40, brazo_d=40)[2:]  # sen a cola curta: é a longa de arriba
    f += brazo((105, 52), (102, 86), (82, 84), PAI_SABELA["roupa"], .76, PAI_SABELA["pel"]) + dedo((82, 84), (70, 81), PAI_SABELA["pel"], 4)
    f += volta(x, y - 15, 8)
    return f


ESCENAS = {
    "conto_001_s1_1": (conto_001_s1_1, "Uxía agárrase á perna de mamá mentres a mestra Carme palmea o seu colo."),
    "conto_001_s1_2": (conto_001_s1_2, "A mestra arrola o boneco, Lúa move o rabo e Uxía mira desde mamá."),
    "conto_001_s1_3": (conto_001_s1_3, "Uxía camiña soa cara á mestra cos brazos en alto."),
    "conto_001_s1_4": (conto_001_s1_4, "A mestra arrola a Uxía, que ri, e mamá di adeus desde a porta."),
    "conto_001_s1_5": (conto_001_s1_5, "Uxía arrola á vez o boneco e a Lúa, e a mestra ri."),
    "conto_002_s2_1": (conto_002_s2_1, "A avoa pon o dedo na foto do avó e Brais mira."),
    "conto_002_s2_2": (conto_002_s2_2, "Brais mira o dedo da avoa sobre a foto grande de mamá."),
    "conto_002_s2_3": (conto_002_s2_3, "O dedo de Brais toca a foto de Lúa e a avoa sorpréndese."),
    "conto_002_s2_4": (conto_002_s2_4, "Brais, no colo da avoa, sinala o avó que entra pola porta."),
    "conto_002_s2_5": (conto_002_s2_5, "Brais baixa o álbum e o avó sácalle a lingua."),
    "conto_003_s3_1": (conto_003_s3_1, "Noa está seria na randeeira e papá míraa de preto."),
    "conto_003_s3_2": (conto_003_s3_2, "Noa empeza a sorrir e papá fai a pomba cos cóbados."),
    "conto_003_s3_3": (conto_003_s3_3, "Papá queda quieto e o sorriso de Noa volve."),
    "conto_003_s3_4": (conto_003_s3_4, "Noa ri cos pés no aire e papá aletea."),
    "conto_003_s3_5": (conto_003_s3_5, "Lúa bocexa, Noa sinálaa e papá fai de pomba con cara de gato."),
    "conto_004_s4_1": (conto_004_s4_1, "Iago levanta o coxín e debaixo non hai nada."),
    "conto_004_s4_2": (conto_004_s4_2, "No colo de papá, Iago ve o cambiador baleiro."),
    "conto_004_s4_3": (conto_004_s4_3, "No cochecito asoma unha orella; Lúa cheira e Iago sinala."),
    "conto_004_s4_4": (conto_004_s4_4, "Iago tira da orella e sae o coello enteiro."),
    "conto_004_s4_5": (conto_004_s4_5, "O coello está no cochecito e papá búscao baixo a alfombra."),
    "conto_005_s1_1": (conto_005_s1_1, "Martiño tapa a cara e mamá sinálalle a barriga."),
    "conto_005_s1_2": (conto_005_s1_2, "Mamá busca o nariz no pé e Martiño mira polo burato."),
    "conto_005_s1_3": (conto_005_s1_3, "Mamá sinala o rabo de Lúa e Martiño ri."),
    "conto_005_s1_4": (conto_005_s1_4, "Martiño toca o seu nariz e mamá mira o mesmo sitio."),
    "conto_005_s1_5": (conto_005_s1_5, "Martiño aperta o nariz de mamá, que pita."),
    "conto_006_s2_1": (conto_006_s2_1, "Papá debuxa voltas na barriga de Sabela, que ri."),
    "conto_006_s2_2": (conto_006_s2_2, "Papá canta e Sabela e Lúa seguen o dedo."),
    "conto_006_s2_3": (conto_006_s2_3, "Sabela encolle as pernas antes de que chegue o dedo."),
    "conto_006_s2_4": (conto_006_s2_4, "Papá para e Sabela ergue a barriga cara ao dedo."),
    "conto_006_s2_5": (conto_006_s2_5, "Papá fai voltas na panza de Lúa e o rabo faille cóxegas."),
}
