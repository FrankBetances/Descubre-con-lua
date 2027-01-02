#!/usr/bin/env python3
"""Láminas dos contos 007 a 013 (de 0 a 2 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import nb, sentada_a, sen_brazos, cabeza_adulta, liñas, nota_m

# ------------------------------------------------------------ personas
ANXO = dict(pel="#f6c39a", pelo="pelusa", cor_pelo="#f2c230", roupa="#4fae5c", pe="#2f7a45")
NAI_ANXO = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#1f1a1a", roupa="#d9a420", pantalon="#4b5563", zapatos="#7a4a24")
LOIS = dict(pel="#e9ad84", pelo="curto", cor_pelo="#5b3418", roupa="#d8342c", perna="#3c5a80", pe="#7a4a24")
AVOA_L = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#c9c6c0", lentes=True, roupa="#5aa5c0", falda="#4b5563", zapatos="#5a3a2a")
IRIA = dict(pel="#f7c9a4", pelo="coletas", cor_pelo="#6b3f1c", roupa="#fff3e0", peto="#8e5bc0", pe="#8e5bc0", lazo="#ffd23f")
AVO_I = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#b9b6b0", roupa="#f7f3e3", chaleco="#8a5a2b", pantalon="#4b5563", zapatos="#3b2a20")
ROI = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5b3418", gorro="#ee8a2b", roupa="#4fae5c", pe="#7a4a24")
TIO = dict(tipo="adulta", pel="#e9ad84", pelo="curto", cor_pelo="#7a4a24", roupa="#3c7fd0", pantalon="#4b5563", zapatos="#3b2a20")
ALBA = dict(pel="#f4c49c", pelo="pelusa", cor_pelo="#3a2418", roupa="#9c1f45", perna="#f4c49c", lazo="#ffd23f")
AVOA_A = dict(tipo="adulta", pel="#f3c29c", pelo="rizos", cor_pelo="#c9c6c0", roupa="#5aa5c0", falda="#4b5563", mandil="#ffd12e", lentes=True, zapatos="#5a3a2a")
AVO_A = dict(tipo="adulta", pel="#eeb58d", pelo="curto", cor_pelo="#f2f0ea", roupa="#2f6fc4", pantalon="#6b7280", zapatos="#3b2a20")
XOAN = dict(pel="#f6c39a", pelo="punta", cor_pelo="#7a4a24", roupa="#ee8a2b", perna="#3c5a80", pe="#f6c39a")
TIA = dict(tipo="adulta", pel="#e9ad84", pelo="cola", cor_pelo="#1f1a1a", roupa="#f7f3e3", mandil="#3f9a5e", pantalon="#4b5563", zapatos="#7a4a24")
BREIXO = dict(pel="#f7c9a4", pelo="pelusa", cor_pelo="#5b3418", roupa="#3c7fd0", pe="#2f4a7a")
PAI_B = dict(tipo="adulta", pel="#f0b48f", pelo="rizos", cor_pelo="#4a2c1a", roupa="#9aa1ad", pantalon="#3c5a80", zapatos="#3b2a20")


def barba(cx, cy, e, cor="#4a2c1a"):
    return []  # o papá de Breixo vai sen barba


def cabeza_de(x, chan_y, alto, **kw):
    """O centro da cabeza dunha persoa adulta e a súa escala."""
    e = alto / 130
    hx, hy = kw["cadeira"] if kw.get("cadeira") else (x, chan_y - 52 * e)
    cab = kw.get("cabeza", (0, 0))
    return hx + kw.get("inclina", 0) + cab[0], hy - 60 * e + cab[1], e


def sentada_chan(x, chan_y, alto, **kw):
    """Os argumentos de quen senta no chan coas pernas abertas."""
    e = alto / 130
    d = dict(cadeira=(x, chan_y - 14 * e), pe_e=(x - 26 * e, chan_y - 2), pe_d=(x + 26 * e, chan_y - 2))
    d.update(kw)
    return d


def pai(x, chan_y, alto, **kw):
    kw["mira"] = (0, kw.get("mira", (0, 0))[1])
    cx, cy, e = cabeza_de(x, chan_y, alto, **kw)
    return p(PAI_B, x, chan_y, alto, **kw) + barba(cx, cy, e)


def lingua_adulta(cx, cy, e):
    return [ruta(f"M{cx-4.4*e} {cy+9*e} L{cx+4.4*e} {cy+9*e} C{cx+6*e} {cy+21*e} {cx-6*e} {cy+21*e} {cx-4.4*e} {cy+9*e} Z", f="#ef7f91", s=LIÑA, sw=1.1),
            ruta(f"M{cx} {cy+10*e} L{cx} {cy+15*e}", s="#c94f6a", sw=.9)]


def bico_adulta(cx, cy, e):
    return [elipse(cx, cy + 9.6 * e, 5 * e, 4.4 * e, f="#e98a93", s=LIÑA, sw=1.2), elipse(cx, cy + 9.6 * e, 1.8 * e, 2 * e, f="#8f1d2c")]


def tubiño(d, cor, g):
    return [ruta(d, s=LIÑA, sw=g + 2.4), ruta(d, s=cor, sw=g)]


def palmas(x, y, pel, t=.22):
    return (man_aberta(x - 3.6, y, t, pel) + man_aberta(x + 3.6, y, t, pel) + golpes(x - 5, y, 7, "#e2a03c", 3, 150, 210) + golpes(x + 5, y, 7, "#e2a03c", 3, -30, 30))


# ============================================================ 007 · Anxo
def cuarto7():
    f = fondo("#ffe6d6") + chao(76, "#c99a68", "#8a5a34")
    for x in range(10, 160, 24):
        f.append(elipse(x, 10 + (x % 48) / 6, 2, 2, f="#f5b99a"))
    return f


def espello(x, y, w, h):
    return [rrect(x - 4, y - 4, w + 8, h + 8, 6, f="#3c7fd0", s=LIÑA, sw=2), rrect(x, y, w, h, 3, f="#dff4fb", s=LIÑA, sw=1.4),
            ruta(f"M{x+4} {y+14} L{x+14} {y+4} M{x+4} {y+24} L{x+24} {y+4}", s="#ffffff", sw=2.6)]


def anxo(x, chan_y, alto=50, **kw):
    return nb(ANXO, x, chan_y, alto, **kw)


def nai_a(x, chan_y, alto=86, lingua=False, **kw):
    if lingua:
        kw["mira"] = (0, kw.get("mira", (0, 0))[1])
        kw["boca"] = "aberta"
    f = p(NAI_ANXO, x, chan_y, alto, **kw)
    if lingua:
        f += lingua_adulta(*cabeza_de(x, chan_y, alto, **kw))
    return f


def nai_sentada(x=142, **kw):
    d = sentada_chan(x, 96, 84, pe_e=(x - 14, 93), pe_d=(x + 14, 93))
    d.update(kw)
    return nai_a(x, 96, 84, **d)


def conto_007_s3_1():
    f = cuarto7() + espello(62, 8, 58, 80)
    f += anxo(91, 82, 46, boca="recta", mira=(-1, .1), ollos="grandes")
    f += anxo(32, 95, 54, boca="recta", mira=(1, 0), ollos="grandes")
    f += nai_sentada(man_e=(126, 60), man_d=(150, 82), mira=(-1, 0), boca="aberta")
    f += dedo((126, 60), (117, 57), NAI_ANXO["pel"], 3.4)
    return f


def conto_007_s3_2():
    f = cuarto7() + espello(64, 8, 54, 80)
    f += lua_icona(13, 92, 34, ollos="abertos", cabeza=5)
    f += anxo(91, 82, 46, boca="lingua", ollos="risa")
    f += anxo(42, 95, 52, boca="lingua", ollos="risa")
    f += nai_sentada(x=142, lingua=True, ollos="risa", man_e=(124, 84), man_d=(160, 84))
    return f


def conto_007_s3_3():
    f = cuarto7() + espello(62, 8, 56, 80)
    f += anxo(90, 82, 46, boca="aberta", ollos="risa", man_e=(84, 71), man_d=(96, 71))
    f += palmas(90, 71, ANXO["pel"], .18)
    f += anxo(32, 95, 54, boca="aberta", ollos="risa", man_e=(25, 82), man_d=(39, 82))
    f += palmas(32, 82, ANXO["pel"])
    f += nai_sentada(x=142, man_e=(137, 70), man_d=(148, 70), ollos="risa", boca="aberta", mira=(-1, .3))
    f += palmas(142.5, 69, NAI_ANXO["pel"])
    return f


def conto_007_s3_4():
    f = cuarto7() + espello(38, 16, 34, 62) + espello(90, 16, 34, 62)
    f.append(ruta("M80 2 L80 98", s="#8a5a34", sw=1.6))
    # á esquerda: Anxo vaise gateando e o espello queda baleiro
    g = anxo(26, 97, 44, pose="gatea", boca="sorriso", mira=(1, 0))
    f += poner(g, dx=60, espello=True)
    f += liñas("M46 82 l11 0 M48 89 l13 0", "#6b6478", 1.8)
    # á dereita: volve asomar coa lingua fóra, e no espello tamén
    f += anxo(107, 74, 36, boca="lingua", ollos="risa")
    f += anxo(138, 97, 46, boca="lingua", ollos="risa", mira=(-1, 0))
    return f


def conto_007_s3_5():
    f = cuarto7() + espello(54, 6, 100, 84)
    d = sentada_chan(132, 89, 94, pe_e=(117, 86), pe_d=(147, 86), man_e=(112, 84), man_d=(151, 84))
    f += nai_a(132, 89, 94, lingua=True, ollos="risa", **d)
    f += anxo(87, 86, 50, boca="lingua", ollos="risa", man_e=(76, 74), man_d=(100, 74))
    f += lua_icona(108, 88, 30, ollos="abertos")
    lx, ly = lp(108, 88, 30, 0, -22)
    f += [ruta(f"M{lx-2.2} {ly} L{lx+2.2} {ly} C{lx+3} {ly+6} {lx-3} {ly+6} {lx-2.2} {ly} Z", f="#f27c8d", s=LIÑA, sw=.8)]
    f += anxo(25, 97, 50, boca="sorriso", ollos="grandes", mira=(1, -.6), man_d=(49, 60), man_e=(12, 82), braco=1.2)
    f += dedo((49, 60), (54.5, 53), ANXO["pel"], 4)
    return f


# ============================================================ 008 · Lois
def cocina8():
    f = fondo("#fff2c4")
    for x in range(0, 161, 16):
        f.append(ruta(f"M{x} 40 L{x} 76", s="#f0d488", sw=1))
    for y in (40, 52, 64):
        f.append(ruta(f"M0 {y} L160 {y}", s="#f0d488", sw=1))
    f += chao(76, "#c98f66", "#8a5a34")
    f += [rrect(0, 52, 26, 38, 1, f="#7fb7a6", s=LIÑA, sw=1.6), rrect(-1, 48, 30, 6, 1, f="#b9773f", s=LIÑA, sw=1.4),
          elipse(20, 70, 1.8, 1.8, f="#ffd23f"), rrect(5, 37, 14, 11, 2, f="#e2574c", s=LIÑA, sw=1.4), ruta("M19 40 q6 1 4 6", s=LIÑA, sw=1.6)]
    return f


def cadeira8(x, chan=97):
    return [rrect(x - 19, 40, 38, 30, 4, f="#b9773f", s=LIÑA, sw=1.8), rrect(x - 12, 46, 24, 18, 2, f="#fff2c4", s=LIÑA, sw=1.2),
            rrect(x - 18, chan - 24, 5, 24, 1, f="#96602f", s=LIÑA, sw=1.4), rrect(x + 13, chan - 24, 5, 24, 1, f="#96602f", s=LIÑA, sw=1.4),
            rrect(x - 21, chan - 28, 42, 7, 2, f="#b9773f", s=LIÑA, sw=1.6)]


def avoa_l(x=100, dobre=True, **kw):
    """A avoa sentada de fronte, grande, coas dúas pernas baixando por diante; Lois vai no colo."""
    f = [rrect(x - 27, 38, 54, 34, 5, f="#b9773f", s=LIÑA, sw=1.8), rrect(x - 30, 68, 60, 8, 2, f="#96602f", s=LIÑA, sw=1.6),
         rrect(x - 28, 76, 5, 20, 1, f="#96602f", s=LIÑA, sw=1.4), rrect(x + 23, 76, 5, 20, 1, f="#96602f", s=LIÑA, sw=1.4)]
    f += p(AVOA_L, x, 98, 100, cadeira=(x, 68), sin_pernas=True, **kw)
    m = [rrect(x - 13, 40, 26, 30, 2, f="#fbfaf7", s=LIÑA, sw=1.4)]
    m += [ruta(f"M{x-13+k*6.5} 40 L{x-13+k*6.5} 70", s="#e2574c", sw=1.2) for k in (1, 2, 3)]
    m += [ruta(f"M{x-13} {40+k*7.5} L{x+13} {40+k*7.5}", s="#e2574c", sw=1.2) for k in (1, 2, 3)]
    f += m
    for l in (-1, 1):
        f += tubiño(f"M{x+l*8} 71 L{x+l*23} 79", AVOA_L["falda"], 12)
        f += tubiño(f"M{x+l*23} 80 L{x+l*24} 94", AVOA_L["pel"], 7.4)
        f += [elipse(x + l * 25, 95.5, 7, 4, f=AVOA_L["zapatos"], s=LIÑA, sw=1.6)]
    return f


def lois(x, chan_y, alto=46, **kw):
    return nb(LOIS, x, chan_y, alto, **kw)


def lampada8(x=112):
    return [ruta(f"M{x-10} 9 C{x-9} -2 {x+9} -2 {x+10} 9 Z", f="#e2574c", s=LIÑA, sw=1.6),
            elipse(x, 10, 4, 2.2, f="#fff0a8", s=LIÑA, sw=1)]


def colo(**kw):
    return lois(100, 84, 42, **kw)


def conto_008_s4_1():
    f = cocina8() + fiestra(6, 6, 30, 26)
    f += avoa_l(man_e=(70, 13), man_d=(130, 13), mira=(0, .5), boca="aberta", ollos="risa", brazos="arriba")
    f += man_aberta(69, 12, .28, AVOA_L["pel"]) + man_aberta(131, 12, .28, AVOA_L["pel"])
    f += colo(mira=(-.4, -1), boca="o", ollos="grandes")
    return f


def conto_008_s4_2():
    f = cocina8() + fiestra(126, 6, 28, 24)
    f += avoa_l(man_e=(72, 12), man_d=(128, 12), mira=(0, .4), boca="aberta", brazos="arriba")
    f += man_aberta(71, 11, .28, AVOA_L["pel"]) + man_aberta(129, 11, .28, AVOA_L["pel"])
    f += liñas("M58 6 l-5 -2 M57 13 l-6 0 M142 6 l5 -2 M143 13 l6 0", "#e2a03c", 1.8)
    f += colo(mira=(.6, -1), ollos="grandes", boca="recta", man_e=(94, 74), man_d=(106, 74))
    return f


def conto_008_s4_3():
    f = cocina8() + fiestra(126, 6, 28, 24)
    f += cadeira_madeira(28, 97, 28, 46) + lua_icona(28, 73, 36, ollos="abertos", cabeza=4)
    f += avoa_l(man_e=(74, 60), man_d=(126, 60), mira=(-.2, .5), boca="o", ollos="grandes")
    f += liñas("M80 12 l5 5 M120 12 l-5 5", "#e2a03c", 2)
    f += colo(man_d=(117, 55), man_e=(88, 74), braco=1.15, mira=(1, -.2), ollos="abertos", boca="sorriso")
    f += man_aberta(117.5, 54, .22, LOIS["pel"])
    return f


def conto_008_s4_4():
    f = cocina8() + fiestra(6, 4, 36, 30, ceo="#cfeeff")
    f += avoa_l(man_e=(82, 66), man_d=(136, 30), mira=(0, .3), boca="aberta", ollos="risa", brazos="detras")
    f += man_aberta(137, 28, .28, AVOA_L["pel"])
    f += colo(man_e=(76, 46), man_d=(122, 48), braco=1.25, brazos="arriba", boca="aberta", ollos="risa")
    f += man_aberta(76, 45, .22, LOIS["pel"]) + man_aberta(122, 47, .22, LOIS["pel"])
    f += tubiño("M88 40 Q68 66 86 76", AVOA_L["roupa"], 7) + [elipse(87, 76, 4.4, 4.4, f=AVOA_L["pel"], s=LIÑA, sw=1.4)]
    f += golpes(137, 28, 11, "#e2a03c", 4, -110, 10)
    return f


def conto_008_s4_5():
    f = cocina8() + alfombra(70, 90, 66, 10, "#5aa5c0", "#2f6f8a")
    f += lois(34, 93, 50, man_e=(13, 49), man_d=(55, 49), braco=1.3, brazos="arriba", mira=(1, -.6), boca="o", ollos="grandes")
    f += man_aberta(14, 51.5, .22, LOIS["pel"]) + man_aberta(54, 52, .22, LOIS["pel"])
    f += lua_icona(89, 93, 68, pose="de_pe", brazo_e=160, brazo_d=160, longo_brazo=48, ollos="contentos", cola="baixa")
    d = sentada_chan(136, 97, 82, pe_e=(124, 94), pe_d=(150, 94), man_e=(124, 80), man_d=(149, 80), mira=(-1, .2), ollos="risa", boca="aberta")
    f += p(AVOA_L, 136, 97, 82, **d)
    return f


# ============================================================ 009 · Iria
def salon9(y=62):
    f = fondo("#e3f0d6") + chao(y, "#d2a06a", "#9a6c3c")
    return f + alfombra(80, 86, 82, 17, "#c97b8a", "#8f4a5a")


def bola(x, y, r=13, cor="#f2766b"):
    f = []
    for k in range(12):
        a = math.tau * k / 12
        f.append(poli([(x + math.cos(a - .2) * r * .92, y + math.sin(a - .2) * r * .92), (x + math.cos(a) * r * 1.36, y + math.sin(a) * r * 1.36),
                       (x + math.cos(a + .2) * r * .92, y + math.sin(a + .2) * r * .92)], f=cor, s=LIÑA, sw=1.3))
    f += [elipse(x, y, r, r, f=cor, s=LIÑA, sw=1.4)]
    for dx, dy in ((-5, -5), (5, -3), (-2, 5), (7, 6), (-8, 3)):
        f.append(poli([(x + (dx - 2) * r / 13, y + (dy + 1.6) * r / 13), (x + dx * r / 13, y + (dy - 3) * r / 13), (x + (dx + 2) * r / 13, y + (dy + 1.6) * r / 13)], f="#ffc0b8", s=LIÑA, sw=.9))
    return f


def musgo(x, y, t=1.0):
    f = [elipse(a, b, r, r * .85, f="#5f9a3f", s=LIÑA, sw=1.4) for a, b, r in ((-12, 0, 8), (12, 0, 8), (-5, -5, 9), (6, -5, 9), (0, 1, 10))]
    f += [elipse(0, -1, 13, 7, f="#5f9a3f")]
    f += [elipse(a, b, 1.5, 1.5, f="#a6d175") for a, b in ((-12, -2), (-6, -8), (1, -4), (7, -9), (12, -1), (-3, 3), (6, 3))]
    return poner(f, e=t, dx=x, dy=y)


def cesta9(x, chan_y, w=56, dentro=()):
    h = w * .34
    f = [elipse(x, chan_y - h, w / 2, w * .11, f="#8a5a2b", s=LIÑA, sw=1.6)] + list(dentro)
    f.append(ruta(f"M{x-w/2} {chan_y-h} L{x-w*.4} {chan_y-1} Q{x} {chan_y+3} {x+w*.4} {chan_y-1} L{x+w/2} {chan_y-h} Q{x} {chan_y-h+w*.2} {x-w/2} {chan_y-h} Z", f="#d9a15b", s=LIÑA, sw=1.8))
    for t in (.4, .7):
        y = chan_y - h + h * t + 4
        f.append(ruta(f"M{x-w*(.5-.09*t)+1} {y} Q{x} {y+w*.08} {x+w*(.5-.09*t)-1} {y}", s="#a8703c", sw=1.4))
    return f


def iria(x, chan_y, alto=50, **kw):
    return nb(IRIA, x, chan_y, alto, **kw)


def avo_i(x, chan_y=97, alto=84, **kw):
    return p(AVO_I, x, chan_y, alto, **sentada_chan(x, chan_y, alto, **kw))


def conto_009_s1_1():
    f = salon9()
    f += avo_i(21, pe_e=(6, 94), pe_d=(36, 95), man_e=(10, 82), man_d=(40, 80), mira=(1, .5), boca="aberta")
    f += iria(66, 92, 46, mira=(1, .8), ollos="grandes", boca="o", man_d=(86, 72), man_e=(49, 83), braco=1.15)
    f += man((43, 79), AVO_I["pel"], 4.4)
    f += cesta9(123, 96, 60, bola(116, 70, 13) + musgo(141, 74, .75))
    f += dedo((86, 72), (94, 71), IRIA["pel"], 4)
    return f


def conto_009_s1_2():
    f = salon9()
    f += iria(30, 93, 52, mira=(1, .8), ollos="grandes", boca="o", man_d=(52, 74), man_e=(16, 84), braco=1.1)
    f += dedo((52, 74), (60, 75), IRIA["pel"], 4)
    f += avo_i(134, pe_e=(118, 95), pe_d=(152, 95), man_e=(108, 72), man_d=(148, 84), inclina=-9, mira=(-1, .8), boca="o", ollos="grandes")
    f += cesta9(80, 97, 56, bola(80, 73, 13))
    f += dedo((108, 72), (100, 73), AVO_I["pel"], 3.6)
    f += liñas("M76 48 l-2 -7 M84 48 l3 -7 M91 53 l6 -4", "#e2574c", 1.8)
    return f


def conto_009_s1_3():
    f = salon9()
    f += iria(35, 93, 54, ollos="pechados", boca="sorriso", man_d=(59, 74), man_e=(19, 84), braco=1.15)
    f += avo_i(132, pe_e=(116, 95), pe_d=(152, 95), man_e=(118, 82), man_d=(146, 82), inclina=-7, cabeza=(-3, 2), mira=(-1, .9), boca="aberta")
    f += cesta9(84, 97, 58, musgo(75, 75, 1.15) + bola(101, 72, 9))
    f += man_aberta(63, 72, .22, IRIA["pel"])
    return f


def conto_009_s1_4():
    f = salon9(56)
    f += iria(27, 93, 54, ollos="sorpresa", boca="o", man_d=(48, 73), man_e=(12, 66), braco=1.1)
    f += avo_i(140, pe_e=(124, 95), pe_d=(156, 95), man_e=(117, 79), man_d=(150, 82), inclina=-6, ollos="risa", boca="aberta", mira=(-1, .6))
    f += bola(70, 83, 13) + musgo(104, 86, 1.1)
    f += dedo((48, 73), (55.5, 77), IRIA["pel"], 4.2)
    f += golpes(57, 72, 5, "#e2574c", 3, -150, -50)
    f += man_aberta(112, 79, .22, AVO_I["pel"])
    return f


def cola_ourizo(x0, y0, x1, y1, cx, cy):
    """O rabo de Lúa esponxado: unha soa cola gorda, de bordo en ondas redondas."""
    pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1, 5.5 + 3 * t) for t in [k / 7 for k in range(8)]]
    f = [elipse(_n(px), _n(py), _n(r), _n(r), f=LUA_CORPO, s=LUA_PERFIL, sw=2.6) for px, py, r in pts]
    return f + [elipse(_n(px), _n(py), _n(r - 1.2), _n(r - 1.2), f=LUA_CORPO) for px, py, r in pts]


def conto_009_s1_5():
    f = salon9()
    f += cola_ourizo(104, 87, 78, 62, 74, 92)
    f += lua_icona(108, 95, 54, ollos="abertos", cabeza=5)[2:]
    f += bola(140, 89, 9)
    f += iria(32, 93, 52, mira=(1, -.2), ollos="grandes", boca="o", man_d=(57, 69), man_e=(15, 82), braco=1.15)
    f += dedo((57, 69), (70, 67), IRIA["pel"], 4.4)
    f += avo_i(147, 72, 62, pe_e=(136, 70), pe_d=(157, 70), man_e=(133, 65), man_d=(158, 65), ollos="risa", boca="aberta", mira=(-1, .3))
    return f


# ============================================================ 010 · Roi
def patio10():
    f = fondo("#cbeafa") + chao(68, "#9fc46a", "#6a8f42")
    f += [rrect(132, 24, 13, 58, 3, f="#8a5a2b", s=LIÑA, sw=1.8)]
    for cx, cy, r in ((120, 16, 18), (146, 8, 22), (158, 28, 15), (132, 30, 14)):
        f.append(elipse(cx, cy, r, r * .85, f="#d99a3a", s=LIÑA, sw=1.6))
    f.append(elipse(140, 18, 20, 14, f="#d99a3a"))
    for x, y, c in ((12, 94, "#d9762b"), (92, 96, "#c2531f"), (112, 88, "#d9762b"), (150, 92, "#c2531f")):
        f += folla10(x, y, .35, 70, c)
    return f


def folla10(x, y, t=1.0, xiro=0, cor="#ffd12e"):
    f = [ruta("M0 -14 C4 -8 10 -11 13 -8 C11 -3 15 -1 16 2 C9 4 10 10 4 10 C2 8 0 8 0 8 C0 8 -2 8 -4 10 C-10 10 -9 4 -16 2 C-15 -1 -11 -3 -13 -8 C-10 -11 -4 -8 0 -14 Z", f=cor, s=LIÑA, sw=1.6),
         ruta("M0 -9 L0 15 M0 1 L8 -4 M0 1 L-8 -4", s="#a8651c", sw=1.4)]
    return xirar(f, xiro, x, y, t)


def vento(x, y):
    f = []
    for k in range(3):
        f += liñas(f"M{x+k*3} {y+k*8} Q{x+14+k*3} {y-5+k*8} {x+26+k*3} {y+k*8} q5 2 6 -3", "#5f93b8", 1.9)
    return f


def angazo(a, b):
    """O angazo de xoguete, do mango (a) á cabeza (b)."""
    f = tubiño(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", "#e2362c", 3.4)
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    nx, ny = -uy, ux
    e1, e2 = (b[0] + nx * 10, b[1] + ny * 10), (b[0] - nx * 10, b[1] - ny * 10)
    f += tubiño(f"M{_n(e1[0])} {_n(e1[1])} L{_n(e2[0])} {_n(e2[1])}", "#e2362c", 4)
    for k in range(5):
        px, py = b[0] + nx * (k - 2) * 5, b[1] + ny * (k - 2) * 5
        f += tubiño(f"M{_n(px)} {_n(py)} L{_n(px+ux*7)} {_n(py+uy*7)}", "#e2362c", 2)
    return f


def bufanda_raias(cx, cy, e):
    """A bufanda a raias do tío, no pescozo e cunha punta colgando."""
    y = cy + 17 * e
    f = [rrect(cx - 13 * e, y - 2 * e, 26 * e, 10 * e, 4 * e, f="#f7f3e3", s=LIÑA, sw=1.4),
         rrect(cx + 3 * e, y + 6 * e, 9 * e, 24 * e, 3 * e, f="#f7f3e3", s=LIÑA, sw=1.4)]
    for k in (-8, -1, 6):
        f.append(rrect(cx + k * e, y - 1.6 * e, 3.6 * e, 9.2 * e, 0, f="#e2574c"))
    for k in (11, 18, 25):
        f.append(rrect(cx + 3.4 * e, y + k * e, 8.2 * e, 3.4 * e, 0, f="#e2574c"))
    return f


def tio(x, chan_y=88, alto=82, bufanda=True, **kw):
    d = sentada_chan(x, chan_y, alto, **kw)
    f = p(TIO, x, chan_y, alto, **d)
    if bufanda:
        f += bufanda_raias(*cabeza_de(x, chan_y, alto, **d))
    return f


def roi(x, chan_y, alto=52, **kw):
    return nb(ROI, x, chan_y, alto, **kw)


def conto_010_s2_1():
    f = patio10()
    f += tio(23, 84, 82, man_d=(45, 36), man_e=(12, 70), mira=(1, -.2), boca="aberta")
    f += dedo((45, 36), (53, 33), TIO["pel"], 3.6)
    f += vento(82, 32)
    f += folla10(122, 52, 1.1, 30)
    f += roi(74, 96, 52, man_d=(100, 68), man_e=(57, 85), braco=1.25, mira=(1, -.3), ollos="grandes", boca="o")
    f += man_aberta(101, 67, .22, ROI["pel"])
    return f


def conto_010_s2_2():
    f = patio10()
    f += tio(24, 82, 80, man_e=(12, 68), man_d=(36, 68), mira=(1, .4), boca="o", ollos="grandes")
    f += roi(63, 96, 56, man_d=(82, 78), man_e=(71, 74), braco=1.1, mira=(1, .6), boca="aberta", ollos="risa")
    f += angazo((68, 72), (125, 86))
    f += folla10(137, 82, 1.0, -20)
    f += man((73, 73.5), ROI["pel"], 4.6) + man((83, 76.5), ROI["pel"], 4.6)
    f += frecha("M134 62 Q120 54 100 62", [(94, 66), (99, 57), (104, 65)], "#6b4bb0", 2.4)
    return f


def conto_010_s2_3():
    f = patio10() + vento(96, 12)
    f += tio(27, 90, 82, man_e=(22, 70), man_d=(34, 70), mira=(1, .2), boca="aberta", ollos="risa")
    f += palmas(28, 69, TIO["pel"])
    f += angazo((104, 82), (128, 34))
    f += roi(82, 96, 58, man_e=(56, 49), man_d=(110, 70), braco=1.25, brazos="arriba", boca="aberta", ollos="risa")
    f += folla10(53, 39, .9, -15)
    f += man((56, 49), ROI["pel"], 4.6) + man((110, 70), ROI["pel"], 4.6)
    return f


def conto_010_s2_4():
    f = patio10()
    f += tio(22, 78, 76, man_e=(10, 66), man_d=(36, 66), mira=(1, .3), boca="o", ollos="grandes")
    f += folla10(136, 84, .95, 15)
    f += roi(66, 95, 56, pose="gatea", man_d=(92, 78), mira=(1, .5), ollos="abertos", boca="sorriso", braco=1.2, brazos="arriba")
    f += angazo((89, 78), (123, 79))
    f += man((92, 78), ROI["pel"], 4.8)
    f += liñas("M22 90 l10 0 M26 96 l12 0", "#6b6478", 1.8)
    return f


def conto_010_s2_5():
    f = patio10()
    # o tío rodando polas follas, agarrado á outra punta da bufanda
    for d in ("M136 82 L146 64 L157 66", "M134 86 L150 78 L156 62"):
        f += tubiño(d, TIO["pantalon"], 8)
    f += [elipse(158, 66, 4.4, 5, f=TIO["zapatos"], s=LIÑA, sw=1.6), elipse(155, 58, 4, 5.4, f=TIO["zapatos"], s=LIÑA, sw=1.6)]
    f += [ruta("M114 76 C122 72 134 74 142 80 C146 86 140 94 130 94 C122 94 114 92 110 88 Z", f=TIO["roupa"], s=LIÑA, sw=2)]
    d = "M62 82 C72 94 82 74 94 84 C100 90 106 88 110 84"
    f += tubiño(d, "#f7f3e3", 7.4)
    f.append(ruta("M68 83 l-2 7.4 M78 80 l2 7.4 M87 79 l-1 7.4 M96 82 l-3 7 M104 84 l0 7.4", s="#e2574c", sw=3.4))
    f += cabeza_adulta(TIO, 118, 62, .82, boca="aberta", ollos="risa")
    f += tubiño("M118 80 Q106 76 105 85", TIO["roupa"], 7) + tubiño("M130 82 Q124 96 112 87", TIO["roupa"], 7)
    f += [elipse(106, 85.5, 4.4, 4.4, f=TIO["pel"], s=LIÑA, sw=1.5), elipse(111, 86.5, 4.4, 4.4, f=TIO["pel"], s=LIÑA, sw=1.5)]
    f += angazo((38, 72), (62, 80))
    f += roi(28, 95, 54, man_d=(45, 73), man_e=(36, 71), mira=(1, .2), boca="aberta", ollos="risa")
    f += man((38, 72), ROI["pel"], 4.4) + man((46, 74.5), ROI["pel"], 4.4)
    f += liñas("M134 56 q-10 -6 -20 -2 M146 96 q8 0 10 -6", "#6b6478", 1.8) + folla10(86, 96, .45, 40, "#c2531f")
    return f


# ============================================================ 011 · Alba
def comedor11(y=74):
    f = fondo("#d9ecf4") + chao(y, "#c99a68", "#8a5a34")
    f += [rrect(0, y - 20, 160, 3, 0, f="#a8c8d8")]
    return f + fiestra(66, 4, 30, 24)


def trona(x, chan_y=97):
    """A trona: respaldo e patas; a bandexa vai á parte, por diante."""
    f = [rrect(x - 17, 40, 34, 36, 6, f="#f2b92c", s=LIÑA, sw=1.8)]
    for l in (-1, 1):
        f += tubiño(f"M{x+l*13} 76 L{x+l*20} {chan_y}", "#b9773f", 4)
    return f + tubiño(f"M{x-17} 89 L{x+17} 89", "#b9773f", 3)


def bandexa(x):
    return [rrect(x - 27, 74, 54, 8, 3, f="#ffd86b", s=LIÑA, sw=1.8)]


def prato(x, y=74):
    return [elipse(x, y - 1, 10, 2.6, f="#ffffff", s=LIÑA, sw=1.3), ruta(f"M{x-6} {y-2} C{x-5} {y-8} {x+5} {y-8} {x+6} {y-2} Z", f="#d9a15b", s=LIÑA, sw=1.1)]


def culler(a, b):
    """A culleriña: do mango (a) á cunca (b), con castaña esmagada."""
    return tubiño(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", "#d3d9e2", 2.6) + [
        elipse(b[0], b[1], 6, 4, f="#d3d9e2", s=LIÑA, sw=1.4), ruta(f"M{b[0]-4.4} {b[1]-1} C{b[0]-4} {b[1]-7} {b[0]+4} {b[1]-7} {b[0]+4.4} {b[1]-1} Z", f="#b9773f", s=LIÑA, sw=1.1)]


def alba(x=40, **kw):
    kw.setdefault("man_e", (x - 17, 73))
    kw.setdefault("man_d", (x + 17, 73))
    return trona(x) + nb(ALBA, x, 78, 50, sin_pernas=True, babeiro="#ffffff", **kw) + bandexa(x)


def avoa_a(x=122, chan=97, alto=88, **kw):
    e = alto / 130
    d = dict(cadeira=(x, chan - 40 * e), pe_e=(x - 10, chan - 2), pe_d=(x + 12, chan - 2))
    d.update(kw)
    return p(AVOA_A, x, chan, alto, **d), cabeza_de(x, chan, alto, **d)


def sopro(x0, y, sentido=-1):
    return liñas(f"M{x0} {y-4} l{sentido*8} -2 M{x0} {y} l{sentido*10} 0 M{x0} {y+4} l{sentido*8} 2", "#3c8dd9", 1.7)


def conto_011_s3_1():
    f = comedor11()
    av, (cx, cy, e) = avoa_a(122, inclina=-13, man_e=(94, 54), man_d=(126, 74), mira=(0, .5), boca="recta", ollos="abertos")
    f += alba(42, boca="aberta", ollos="grandes", mira=(1, 0))
    f += prato(60) + av + bico_adulta(cx, cy, e)
    f += culler((94, 54), (81, 44))
    f += man((94, 54), AVOA_A["pel"], 3.8)
    f += sopro(cx - 13, cy + 10)
    return f


def conto_011_s3_2():
    f = comedor11()
    av, _ = avoa_a(120, inclina=-14, man_e=(88, 66), man_d=(126, 74), mira=(-1, .4), boca="aberta", ollos="risa")
    f += alba(45, boca="o", ollos="grandes", mira=(1, .1), man_e=(28, 72), man_d=(62, 72))
    f += av
    f += culler((88, 65), (52, 55.5))
    f += man((88, 65), AVOA_A["pel"], 3.8)
    f += lua_icona(84, 97, 32, ollos="abertos", cabeza=-5)
    f += golpes(30, 30, 5, "#e2a03c", 3, 180, 260) + liñas("M72 36 q3 -4 6 0 q3 4 6 0", "#a8703c", 1.6)
    return f


def conto_011_s3_3():
    f = comedor11()
    av, (cx, cy, e) = avoa_a(118, inclina=-15, man_e=(90, 56), man_d=(124, 74), mira=(0, .6), boca="recta", ollos="abertos")
    f += alba(38, boca="bico", ollos="abertos", mira=(1, .2), man_e=(20, 72), man_d=(54, 72))
    f += av + bico_adulta(cx, cy, e)
    f += culler((90, 56), (75, 46))
    f += man((90, 56), AVOA_A["pel"], 3.8)
    for bx, by, r in ((53, 50, 2.6), (58, 45, 1.8), (57, 55, 1.4), (63, 49, 1.2)):
        f.append(elipse(bx, by, r, r, f="#ffffffcc", s="#3c8dd9", sw=1))
    f += sopro(cx - 13, cy + 10)
    f += [ruta(f"M{cx+12} {cy-9} q4 5 0 7 q-4 -2 0 -7 Z", f="#b9773f", s=LIÑA, sw=.8)]
    return f


def conto_011_s3_4():
    f = comedor11()
    av, (cx, cy, e) = avoa_a(126, man_e=(97, 66), man_d=(132, 76), mira=(-1, .2), boca="recta", ollos="abertos")
    f += alba(46, boca="bico", ollos="abertos", mira=(1, .2), man_e=(28, 73), man_d=(64, 73))
    f += av
    f += liñas(f"M{cx-9} {cy-9} q4 -4 8 -1 M{cx+2} {cy-10} q4 -3 8 1", LIÑA, 1.8)
    f += culler((97, 66), (80, 60))
    f += man((97, 66), AVOA_A["pel"], 3.8)
    f += sopro(62, 58, 1)
    return f


def conto_011_s3_5():
    f = comedor11()
    av, _ = avoa_a(142, 80, 78, braco=.06, brazos="detras", mira=(-1, .2), boca="aberta", ollos="risa")
    f += av
    for s_, c in ((135, 129), (149, 156)):
        f += brazo((s_, 31), (c, 50), (142.5 + (-3 if s_ < 142 else 3), 47), AVOA_A["roupa"], .7, AVOA_A["pel"])
    f += palmas(142.5, 46, AVOA_A["pel"])
    f += alba(36, boca="bico", ollos="abertos", mira=(1, .1), man_e=(18, 72), man_d=(52, 72))
    d = sentada_chan(104, 97, 86, pe_e=(88, 95), pe_d=(122, 95), inclina=-6)
    f += p(AVO_A, 104, 97, 86, man_e=(78, 70), man_d=(116, 82), boca="aberta", ollos="risa", mira=(0, .3), **d)
    cx, cy, e = cabeza_de(104, 97, 86, **d)
    f += [rrect(70, 66, 13, 11, 2, f="#ffffff", s=LIÑA, sw=1.6), elipse(76.5, 66.5, 6, 2, f="#8a5a34", s=LIÑA, sw=1), ruta("M70 69 q-5 2 0 5", s=LIÑA, sw=1.6)]
    f += man((81, 73), AVO_A["pel"], 4)
    f += [elipse(cx, cy + 4.4 * e, 2, 2, f="#8a5a34", s=LIÑA, sw=1)]
    for bx, by, r in ((77, 58, 2), (81, 51, 1.6), (86, 47, 1.3)):
        f.append(elipse(bx, by, r, r, f="#8a5a34", s=LIÑA, sw=.8))
    f += sopro(54, 61, 1)
    return f


# ============================================================ 012 · Xoán
MASA = "#fbf1d8"


def cocina12():
    f = fondo("#d8e9c8") + chao(56, "#d2a06a", "#9a6c3c")
    for x in (4, 40):
        f += [rrect(x, 22, 34, 34, 1, f="#e2574c", s=LIÑA, sw=1.6), elipse(x + 28, 38, 1.8, 1.8, f="#ffd23f")]
    f += [rrect(2, 16, 76, 7, 1, f="#f7f3e3", s=LIÑA, sw=1.4), rrect(12, 6, 18, 10, 2, f="#5aa5c0", s=LIÑA, sw=1.4), rrect(40, 4, 11, 12, 2, f="#fbfaf7", s=LIÑA, sw=1.4)]
    return f + [poli([(22, 66), (140, 66), (156, 99), (4, 99)], f="#8fc4e0", s=LIÑA, sw=1.6)]


def masa(x, y, rx=34, ry=11):
    return [elipse(x, y + 3, rx, ry, f="#e6d5ac", s=LIÑA, sw=1.8), elipse(x, y, rx, ry, f=MASA, s=LIÑA, sw=1.8)]


def pegada(x, y, t=1.0):
    """A pegada dunha man afundida na masa: palma e cinco dedos."""
    f = [elipse(0, 3, 9, 5.6, f="#d9c290", s="#a8854c", sw=1.4)]
    for a, b, c, d in ((-8, 3, -14, -1), (-5, -1, -9, -8), (0, -2, 0, -10), (5, -1, 9, -8), (8, 2, 14, -3)):
        f += [ruta(f"M{a} {b} L{c} {d}", s="#a8854c", sw=5.4), ruta(f"M{a} {b} L{c} {d}", s="#d9c290", sw=3.4)]
    f.append(elipse(0, 3, 8.2, 4.8, f="#d9c290"))
    return poner(f, e=t, dx=x, dy=y)


def culler_pau(a, b):
    return tubiño(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", "#c98f55", 4) + [elipse(b[0], b[1], 7.6, 5.4, f="#c98f55", s=LIÑA, sw=1.6), elipse(b[0], b[1], 4.4, 2.8, f="#a8703c")]


def xoan(x, chan_y, alto=52, **kw):
    return nb(XOAN, x, chan_y, alto, **kw)


def tia(x, chan_y=86, alto=80, **kw):
    return p(TIA, x, chan_y, alto, **sentada_chan(x, chan_y, alto, **kw))


def conto_012_s4_1():
    f = cocina12()
    f += tia(128, 84, 80, man_e=(112, 62), man_d=(144, 68), mira=(-1, .6), boca="aberta")
    f += masa(100, 84, 40, 12) + [elipse(106, 84, 10, 4.6, f="#d9c290", s="#a8854c", sw=1.6)]
    f += xoan(48, 93, 54, man_d=(71, 70), man_e=(32, 82), braco=1.1, mira=(1, .8), boca="aberta", ollos="grandes")
    f += culler_pau((70, 68), (102, 81))
    f += man((72, 70), XOAN["pel"], 5)
    f += golpes(108, 78, 7, "#e2574c", 4, -110, 0)
    return f


def conto_012_s4_2():
    f = cocina12()
    f += tia(138, 82, 78, man_e=(124, 72), man_d=(153, 72), mira=(-1, .5), boca="aberta", ollos="risa")
    f += masa(92, 84, 40, 13) + pegada(94, 83, 1.15)
    f += xoan(34, 91, 54, man_d=(57, 48), man_e=(18, 80), braco=1.2, mira=(1, .8), boca="o", ollos="grandes", brazos="arriba")
    f += man_aberta(59, 45, .34, XOAN["pel"]) + [elipse(x_, y_, 1.6, 1.4, f="#ffffff") for x_, y_ in ((57, 44), (61, 47), (60, 41), (55, 40), (65, 43))]
    f += culler_pau((9, 90), (28, 93))
    return f


def conto_012_s4_3():
    f = cocina12()
    f += tia(126, 82, 80, man_e=(104, 72), man_d=(144, 66), inclina=-8, mira=(-1, .7), boca="aberta")
    f += masa(86, 84, 40, 13)
    f += man_aberta(108, 72, .3, TIA["pel"])
    f += liñas("M88 70 l-6 -3 M92 64 l-3 -5 M117 68 l5 -5", "#e2a03c", 1.8)
    f += xoan(32, 91, 54, man_d=(60, 66), man_e=(16, 80), braco=1.2, mira=(1, .8), ollos="abertos", boca="sorriso")
    f += man_aberta(63, 66, .3, XOAN["pel"])
    f += frecha("M68 52 L72 66", [(74, 72), (67.5, 66), (75.5, 63.5)], "#3c8dd9", 2.2)
    f += culler_pau((8, 91), (31, 93))
    return f


def conto_012_s4_4():
    f = cocina12()
    f += masa(112, 85, 40, 13) + [elipse(112, 85, 22, 8.4, f="#d9c290", s="#a8854c", sw=1.6), ruta("M112 79 L112 91", s="#a8854c", sw=1.6)]
    f += tia(30, 86, 82, man_d=(50, 66), man_e=(13, 70), mira=(1, .6), boca="aberta", ollos="risa")
    f += xoan(72, 94, 44, pose="de_pe", man_e=(52, 66), man_d=(88, 74), mira=(1, .8), boca="o", ollos="grandes", braco=1.1)
    f += man((51, 66), TIA["pel"], 4.6)
    for dx, dy in ((-11, -12), (-6, -8), (-12, -6), (9, -11), (12, -6), (6, -7)):
        f.append(elipse(72 + dx, 94 + dy, 2, 1.7, f="#ffffff", s="#c9bda6", sw=.6))
    f += frecha("M96 62 Q108 64 111 74", [(112, 80), (106.5, 73), (115, 72.5)], "#e2574c", 2)
    return f


def conto_012_s4_5():
    f = cocina12()
    f += tia(144, 76, 74, man_e=(131, 68), man_d=(157, 68), mira=(-1, .5), ollos="risa", boca="aberta")
    f += masa(88, 85, 44, 13)
    for x, y in ((104, 87), (120, 83)):
        f += [elipse(x, y + 1, 5.4, 3.4, f="#d9c290", s="#a8854c", sw=1.3)]
        f += [elipse(x + dx, y + dy, 1.9, 1.7, f="#d9c290", s="#a8854c", sw=1) for dx, dy in ((-5, -3), (-1.6, -4.6), (2.4, -4.4), (5.6, -2.4))]
    f += lua_icona(84, 86, 50, pose="de_pe", brazo_d=75, brazo_e=10, ollos="abertos")
    f += liñas("M106 62 q5 2 4 7 M110 57 q8 3 7 11", "#6b6478", 1.6)
    f += xoan(29, 94, 54, man_d=(48, 72), man_e=(15, 82), mira=(1, .2), boca="aberta", ollos="risa", braco=1.1)
    f += culler_pau((45, 74), (63, 62))
    f += man((48, 72), XOAN["pel"], 5)
    return f


# ============================================================ 013 · Breixo
def recibidor13():
    f = fondo("#f6dcc0") + chao(70, "#b9805a", "#7a4a24")
    f += [rrect(8, 8, 46, 40, 2, f="#cfe6f5", s="#8a5a2b", sw=3), ruta("M10 38 Q24 30 34 38 Q46 32 52 37 L52 46 L10 46 Z", f="#ffffff"),
          ruta("M31 9 L31 47 M9 28 L53 28", s="#8a5a2b", sw=2)]
    for x, y in ((16, 16), (26, 22), (40, 14), (47, 23), (20, 34), (44, 33)):
        f.append(elipse(x, y, 1.4, 1.4, f="#ffffff"))
    return f


def manopla(x, y, t=1.0, xiro=0):
    """Manopla vermella; (x, y) é o centro, o puño cara abaixo."""
    f = [ruta("M-8 8 C-11 -2 -10 -13 0 -13 C10 -13 11 -2 8 8 Z", f="#e2362c", s=LIÑA, sw=1.8),
         ruta("M7 -1 C15 -6 17 3 8 5", f="#e2362c", s=LIÑA, sw=1.8), rrect(-9, 6, 18, 6, 2.4, f="#ffffff", s=LIÑA, sw=1.6)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def breixo(x, chan_y, alto=56, **kw):
    return nb(BREIXO, x, chan_y, alto, **kw)


def conto_013_s1_1():
    f = recibidor13()
    d = sentada_chan(124, 94, 84, pe_e=(108, 92), pe_d=(144, 92), inclina=-6)
    f += pai(124, 94, 84, man_e=(108, 78), man_d=(140, 82), mira=(0, .6), boca="aberta", **d)
    f += manopla(106, 75, .85, -40) + man((109, 79), PAI_B["pel"], 4)
    f += breixo(58, 93, 58, man_d=(87, 56), man_e=(42, 83), braco=1.25, mira=(1, -.3), ollos="sorpresa", boca="o")
    f += manopla(91, 53, 1.05, 55)
    f += golpes(92, 53, 15, "#6b4bb0", 3, -120, -30)
    return f


def conto_013_s1_2():
    f = recibidor13()
    d = sentada_chan(132, 96, 86, pe_e=(116, 94), pe_d=(150, 94))
    f += pai(132, 96, 86, braco=.06, brazos="detras", mira=(0, .5), boca="o", ollos="grandes", **d)
    f += brazo((125, 59), (106, 57), (119, 41), PAI_B["roupa"], .8, PAI_B["pel"]) + brazo((139, 59), (158, 57), (145, 41), PAI_B["roupa"], .8, PAI_B["pel"])
    f += breixo(62, 95, 62, man_e=(34, 74), man_d=(88, 72), braco=1.15, mira=(.8, .4), ollos="grandes", boca="aberta")
    f += manopla(33, 72, 1.0, -50)
    f += man_aberta(91, 71, .3, BREIXO["pel"])
    f += manopla(100, 89, .85, 125) + liñas("M92 80 q6 0 8 4 M90 86 q4 0 5 3", "#6b4bb0", 1.8)
    f += golpes(92, 70, 13, "#e2a03c", 4, -100, 30)
    return f


def conto_013_s1_3():
    f = recibidor13()
    f += pai(138, 82, 78, man_e=(123, 70), man_d=(154, 70), mira=(0, .4), boca="aberta", ollos="risa", **sentada_chan(138, 82, 78))
    f += nota_m(112, 14) + nota_m(126, 6, "#e2574c") + nota_m(100, 26, "#3f8a4a")
    f += breixo(46, 94, 58, man_d=(71, 66), man_e=(57, 72), braco=1.2, mira=(1, .3), boca="aberta", ollos="risa")
    f += man((72, 65), BREIXO["pel"], 5.4) + manopla(82, 57, 1.0, 50)
    f += frecha("M92 46 Q84 38 74 44", [(70, 47), (73.5, 40), (78, 47)], "#3c8dd9", 2) + frecha("M80 70 Q90 74 96 64", [(98, 59), (99, 67.5), (92, 64)], "#3c8dd9", 2)
    f += lua_icona(110, 94, 40, ollos="abertos", cabeza=-5)
    return f


def xardin13():
    f = fondo("#c8dbea") + [ruta("M0 66 Q40 58 80 66 Q120 58 160 64 L160 100 L0 100 Z", f="#eef6fa", s="#9db8cc", sw=1.8)]
    for x in range(8, 160, 13):
        y = 78 + (x * 7) % 20
        f.append(ruta(f"M{x-3} {y} L{x-1} {y-6} M{x} {y} L{x} {y-8} M{x+3} {y} L{x+2} {y-5}", s="#7fa88f", sw=1.4))
    f += tubiño("M22 72 L22 36 M22 50 L10 38 M22 46 L34 32", "#8a6a4a", 3.4)
    for x, y in ((10, 37), (34, 31), (22, 35), (52, 12), (126, 16), (146, 34), (108, 8)):
        f.append(elipse(x, y, 2, 2, f="#ffffff"))
    return f


def conto_013_s1_4():
    f = xardin13()
    asp = dict(PAI_B, roupa="#3f7f52", abrigo=True)
    x, chan, al = 106, 98, 94
    f += p(asp, x, chan, al, mira=(0, .3), boca="o", ollos="risa", man_e=(98, 70), man_d=(116, 70), brazos="detras")
    cx, cy, e = cabeza_de(x, chan, al)
    f += barba(cx, cy, e)
    f += tubiño("M98 40 Q104 86 74 82", asp["roupa"], 7.4)
    f += breixo(74, 82, 50, man_e=(49, 45), man_d=(99, 45), braco=1.35, brazos="arriba", boca="aberta", ollos="risa", mira=(-.3, 0))
    f += manopla(47, 42, 1.0, -25) + manopla(101, 42, 1.0, 25)
    f += [elipse(72, 82, 4.6, 4.6, f=PAI_B["pel"], s=LIÑA, sw=1.5)]
    for bx, by, r in ((cx + 19, cy + 9, 4), (cx + 27, cy + 6, 5.4), (cx + 37, cy + 3, 6.4)):
        f.append(elipse(bx, by, r, r * .8, f="#ffffffdd", s="#9db8cc", sw=1.1))
    f += liñas("M42 26 q-6 3 -7 9 M106 26 q6 3 7 9", "#e2a03c", 2)
    return f


def conto_013_s1_5():
    f = xardin13()
    f += [rrect(12, 78, 60, 7, 2, f="#b9773f", s=LIÑA, sw=1.8), rrect(17, 85, 5, 13, 1, f="#96602f", s=LIÑA, sw=1.4), rrect(62, 85, 5, 13, 1, f="#96602f", s=LIÑA, sw=1.4)]
    asp = dict(PAI_B, roupa="#3f7f52", abrigo=True)
    x, chan, al = 94, 112, 110
    d = dict(cadeira=(x, chan - 30 * al / 130), pe_e=(x - 8, 96), pe_d=(x + 24, 95), inclina=-13)
    f += p(asp, x, chan, al, man_e=(82, 90), man_d=(112, 84), mira=(0, .3), boca="o", ollos="sorpresa", **d)
    cx, cy, e = cabeza_de(x, chan, al, **d)
    ny = cy + 6 * e
    f += breixo(42, 80, 54, man_d=(cx - 11, ny + 4), man_e=(20, 76), braco=1.3, mira=(1, -.2), boca="aberta", ollos="risa")
    f += manopla(cx - 2, ny + 2.4, .64, 90) + [elipse(cx - 11, ny + 3, 4.6, 4.6, f=BREIXO["pel"], s=LIÑA, sw=1.5)]
    return f


_NOTAS = {
    "007_s3": ("Anxo mira moi serio o bebé do espello e mamá sinálao.", "Anxo, o bebé do espello e mamá sacan a lingua.", "Anxo e o bebé do espello dan palmas.",
               "Anxo vaise e o espello queda baleiro; volve e alí está.", "No espello vense tres linguas e Anxo sinala a mamá."),
    "008_s4": ("A avoa sobe os brazos e Lois mírao abraiado.", "Lois mira os brazos moi arriba coas mans quietas.", "Lois levanta unha man e a avoa sorpréndese.",
               "Lois levanta as dúas mans e a avoa celébrao.", "Lúa estírase e é máis longa ca Lois."),
    "009_s1": ("Iria mira a cesta do avó e sinala a bóla con picos.", "Iria e o avó sinalan a bóla sen tocala.", "Iria acaricia o musgo e o avó mira alí.",
               "Iria toca a bóla cun dedo e o avó o musgo.", "Iria toca o rabo eriçado de Lúa."),
    "010_s2": ("O vento leva a folla e Roi non chega.", "Roi tira da folla co angazo.", "Roi ensina a folla na man.", "Roi gatea e engancha a folla co angazo.",
               "Roi tira da bufanda e o tío vén rodando."),
    "011_s3": ("A avoa sopra a culler e Alba abre a boca.", "Alba proba a castaña e abre os ollos.", "Alba e a avoa sopran á vez.", "Alba sopra soa mentres a avoa agarda.",
               "Alba sopra o café e sáltalle ao nariz do avó."),
    "012_s4": ("Xoán bate na masa coa culler de pau.", "Na masa queda a pegada da man de Xoán.", "A tía aplana a masa e Xoán baixa a man.",
               "Xoán mira a pegada redonda que deixou sentando.", "Lúa pisa a masa e Xoán ofrécelle a culler."),
    "013_s1": ("A man de Breixo desaparece na manopla.", "Breixo tira coa boca e sae unha man.", "Breixo mete e saca a man da manopla mentres Lúa mira.",
               "No xardín Breixo move as dúas manoplas.", "Breixo ponlle a manopla no nariz a papá."),
}
ESCENAS = {f"conto_{c}_{i}": (globals()[f"conto_{c}_{i}"], n) for c, notas in _NOTAS.items() for i, n in enumerate(notas, 1)}
