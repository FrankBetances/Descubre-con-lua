#!/usr/bin/env python3
"""Láminas de los cuentos 098 a 105."""
from debuxos_34_b import *  # noqa: F401,F403
from debuxos_34_a import LEO, UXIA

XIANA = dict(pel="#f7c9a4", pelo="melena", cor_pelo="#d9622b", roupa="#ffd12e", abrigo=True, pantalon="#4b5563", botas="#3f9a4e")
LOIS98 = dict(LOIS, roupa="#d8342c", abrigo=True, botas="#2f6fc4")
NAI98 = dict(tipo="adulta", pel="#f4c49c", pelo="melena", cor_pelo="#8a4a24", roupa="#9aa1ad", pantalon="#4b5563", zapatos="#5a3a2a")
NAI99 = dict(tipo="adulta", pel="#e9ad84", pelo="cola", cor_pelo="#241712", roupa="#3f9a5e", abrigo=True, pantalon="#4b5563", zapatos="#5a3a2a")
AVOO99 = dict(tipo="adulta", pel="#eeb58d", pelo="curto", cor_pelo="#c9c6c0", roupa="#8a5a34", abrigo=True, pantalon="#5b6270", zapatos="#3b2a20")
NAI100 = dict(tipo="adulta", pel="#f4c49c", pelo="mono", cor_pelo="#1f1a1a", roupa="#3f9a5e", pantalon="#4b5563", zapatos="#7a4a24")
PAPA100 = dict(tipo="adulta", pel="#e9ad84", pelo="curto", cor_pelo="#5b3418", barba=True, roupa="#ee8a2b", pantalon="#3c5a80", zapatos="#3b2a20")
IREA = dict(pel="#f6c39a", pelo="cola", cor_pelo="#7a4a24", roupa="#3f9a5e", pantalon="#4a74b0", peto="#4a74b0", zapatos="#d8342c")
AVOO101 = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#f4f2ee", roupa="#fbf6e6", chaleco="#8f95a0", pantalon="#4b5563", zapatos="#5a3a2a")


# ------------------------------------------------------------ piezas
def rua(chuvia_=True, casa=True):
    f = fondo("#c3d2e2")
    if casa:
        f += [rrect(0, 4, 46, 72, 0, f="#e8c9a0", s=LIÑA, sw=1.5), rrect(8, 26, 30, 50, 12, f="#8a5a34", s=LIÑA, sw=2)]
    f += [rrect(0, 76, 160, 24, 0, f="#aeb6c2"), ruta("M0 76 L160 76", s="#7d8593", sw=2)]
    for x, y, rx in ((62, 94, 15), (132, 85, 16)):
        f += [elipse(x, y, rx, 3.6, f="#86c4e0", s="#5f8fc0", sw=1.2), elipse(x - 3, y - .4, rx * .4, 1.2, s="#ffffffcc", sw=1)]
    if chuvia_:
        for j in range(4):
            for i in range(9):
                x, y = 8 + i * 19 + (j % 2) * 9, 5 + j * 17
                f.append(ruta(f"M{x} {y} L{x-2} {y+6}", s="#6f95bd", sw=1.2))
    return f


def paraugas(x, y, graos=0, cor="#2f7fe0", reves=False, r=26, l=30):
    """El mango está en (x, y); 0 grados es derecho."""
    t = -l
    if reves:
        f = [ruta(f"M0 0 L0 {t}", s=LIÑA, sw=3),
             ruta(f"M{-r} {t-17} C{-r*.9} {t+4} {r*.9} {t+4} {r} {t-17} Q{r*.66} {t-11} {r*.33} {t-17} Q0 {t-11} {-r*.33} {t-17} Q{-r*.66} {t-11} {-r} {t-17} Z", f=cor, s=LIÑA, sw=1.7),
             ruta(f"M0 {t} Q{-r*.3} {t-6} {-r*.33} {t-17} M0 {t} Q{r*.3} {t-6} {r*.33} {t-17} M0 {t} Q{-r*.7} {t-4} {-r} {t-17} M0 {t} Q{r*.7} {t-4} {r} {t-17}", s=LIÑA, sw=1),
             ruta(f"M0 {t} L0 {t-22}", s=LIÑA, sw=1.6)]
    else:
        f = [ruta(f"M0 0 L0 {t}", s=LIÑA, sw=3),
             ruta(f"M{-r} {t+4} C{-r} {t-r*.95} {r} {t-r*.95} {r} {t+4} Q{r*.66} {t-3} {r*.33} {t+4} Q0 {t-3} {-r*.33} {t+4} Q{-r*.66} {t-3} {-r} {t+4} Z", f=cor, s=LIÑA, sw=1.7),
             ruta(f"M0 {t-r*.64} Q{-r*.38} {t-r*.4} {-r*.33} {t+4} M0 {t-r*.64} Q{r*.38} {t-r*.4} {r*.33} {t+4}", s=LIÑA, sw=1),
             ruta(f"M0 {t-r*.64} L0 {t-r*.82}", s=LIÑA, sw=2.2)]
    f += [ruta("M0 0 L0 4 Q0 8 -4 8 Q-7 8 -7 4", s="#8a5a34", sw=3)]
    return xirar(f, graos, x, y)


def debuxo_sol(x, y, t=1.0):
    f = [rrect(x - 11 * t, y - 9 * t, 22 * t, 18 * t, 1, f="#ffffff", s=LIÑA, sw=1.5), elipse(x, y, 4 * t, 4 * t, f="#ffd23f", s="#f2a51c", sw=1)]
    for k in range(8):
        a = math.pi * k / 4
        f.append(ruta(f"M{x+math.cos(a)*5.4*t} {y+math.sin(a)*5.4*t} L{x+math.cos(a)*7.6*t} {y+math.sin(a)*7.6*t}", s="#f2a51c", sw=1.2))
    return f


def gotas(pts, t=.5):
    f = []
    for x, y in pts:
        f += pinga(x, y, t)
    return f


def xiana(x, chan_y, alto=62, **kw):
    return neno(XIANA, x, chan_y, alto, **kw)


def lois98(x, chan_y, alto=62, **kw):
    return neno(LOIS98, x, chan_y, alto, **kw)


# ------------------------------------------------------------ 098 · Xiana
def conto_098_s2_1():
    f = rua()
    f += neno(NAI98, 24, 82, 66, man_d=(42, 44), braco=1.1, mira=(1, .3), boca="aberta") + man((42, 44), NAI98["pel"], 3.4)
    f += paraugas(104, 62, 12, r=30, l=32)
    f += xiana(88, 96, 62, man_d=(104, 62), man_e=(72, 72), braco=1.15, mira=(1, -.3), boca="aberta")
    f += debuxo_sol(68, 72, 1.15) + man((104, 62), XIANA["pel"], 3.8) + man((76, 74), XIANA["pel"], 3.6)
    return f


def conto_098_s2_2():
    f = rua()
    f += paraugas(104, 64, 14, reves=True, r=30, l=28)
    x = 72
    f += xiana(x, 96, 66, man_d=(104, 64), man_e=(70, 72), braco=1.3, mira=(1, -.5), ollos="preocupado", boca="triste")
    f += debuxo_sol(62, 72, .95)
    f += [poli([(60, 72), (80, 70), (82, 84), (58, 84)], f="#ffd12e", s=LIÑA, sw=1.5)]
    f += man((73, 72), XIANA["pel"], 4) + man((104, 64), XIANA["pel"], 4)
    f += vento(4, 30, 3, 30) + vento(120, 72, 2, 26)
    f += gotas(((58, 50), (89, 52), (64, 39)), .55)
    return f


def conto_098_s2_3():
    f = rua(casa=False)
    f += [rrect(98, 8, 62, 82, 0, f="#e8c9a0", s=LIÑA, sw=1.6), rrect(108, 22, 44, 68, 20, f="#8a5a34", s=LIÑA, sw=2)]
    for i, (x, y, c) in enumerate(((18, 30, "#f28c28"), (36, 54, "#a8652c"), (14, 72, "#d9622b"), (52, 22, "#c98a36"), (58, 70, "#f28c28"))):
        f += folla(x, y, .85, 60 + i * 9, c)
        f += liña(f"M{x-19} {y-2} l9 0 M{x-17} {y+4} l8 0", "#5f7590", 1.5)
    f += [ruta("M40 30 C48 24 60 30 56 40 C64 46 50 54 42 46 C36 42 36 34 40 30 Z", f="#ffffff", s=LIÑA, sw=1.5),
          ruta("M44 31 Q46 22 51 27 M55 35 Q64 34 60 42", s=LIÑA, sw=1.3)] + liña("M22 34 l10 0 M24 42 l9 0", "#5f7590", 1.5)
    f += frecha("M30 90 L66 90", [(75, 90), (65, 85), (65, 95)], "#5f7590", 3)
    f += paraugas(140, 68, 8, r=20, l=28)
    f += xiana(116, 96, 62, man_e=(89, 50), man_d=(140, 68), braco=1.35, mira=(-1, -.2), boca="o", ollos="grandes")
    f += dedo((89, 50), (83, 43), XIANA["pel"], 3.4) + man((89, 50), XIANA["pel"], 3.6) + man((140, 68), XIANA["pel"], 3.6)
    return f


def conto_098_s2_4():
    f = rua(casa=False)
    f += vento(2, 22, 3, 30) + vento(4, 62, 2, 26)
    for i, (x, y, c) in enumerate(((26, 40, "#f28c28"), (14, 82, "#a8652c"), (40, 66, "#d9622b"))):
        f += folla(x, y, .8, 60 + i * 20, c)
    f += frecha("M6 50 L32 50", [(42, 50), (31, 44), (31, 56)], "#e2574c", 3.4)
    x = 106
    f += xiana(x, 95, 62, inclina=-7, man_e=(88, 68), man_d=(97, 74), braco=1.2, pe_e=(94, 94), pe_d=(122, 93), mira=(-1, 0), ollos="enfadado", boca="sorriso")
    f += paraugas(91, 72, -62, r=30, l=24)
    f += man((89, 70), XIANA["pel"], 4) + man((97, 74), XIANA["pel"], 4)
    f += liña("M130 86 l9 0 M128 92 l12 0", "#5f7590", 1.8)
    return f


def conto_098_s2_5():
    f = rua(casa=False)
    for i, (x, y, c) in enumerate(((70, 26, "#f28c28"), (90, 40, "#a8652c"), (64, 48, "#d9622b"))):
        f += folla(x, y, .85, 60 + i * 20, c)
        f += liña(f"M{x-18} {y} l9 0", "#5f7590", 1.5)
    f += paraugas(48, 66, -30, "#3f9a4e", reves=True, r=24, l=26)
    f += lois98(36, 96, 60, man_d=(49, 66), man_e=(44, 72), braco=1.25, mira=(1, -.2), ollos="preocupado", boca="aberta", inclina=-4)
    f += man((48, 66), LOIS["pel"], 3.8) + man((43, 73), LOIS["pel"], 3.8)
    f += gotas(((20, 54), (52, 52), (18, 72), (56, 82), (34, 32)), .55)
    f += paraugas(118, 70, -40, r=24, l=30)
    f += xiana(124, 96, 60, man_d=(118, 70), man_e=(96, 60), braco=1.3, mira=(-1, -.1), boca="aberta")
    f += dedo((96, 60), (89, 53), XIANA["pel"], 3.4) + man((96, 60), XIANA["pel"], 3.6) + man((118, 70), XIANA["pel"], 3.6)
    return f


def conto_098_s2_6():
    f = rua(casa=False)
    f += [rrect(4, 8, 44, 68, 2, f="#8a5a34", s=LIÑA, sw=2), elipse(40, 44, 2.4, 2.4, f="#ffd23f", s=LIÑA, sw=1)]
    f += paraugas(20, 74, -14, "#3f9a4e", r=18, l=30) + paraugas(146, 74, 14, r=18, l=30)
    f += lois98(46, 95, 64, man_e=(47, 70), man_d=(71, 70), braco=1.15, mira=(1, .2), ollos="risa", boca="aberta")
    f += debuxo_sol(59, 70, 1.25) + man((46, 72), LOIS["pel"], 3.8) + man((73, 72), LOIS["pel"], 3.8)
    f += lua_icona(92, 96, 34, ollos="pechados", boca="aberta", cabeza=-16)
    f += gotas(((74, 50), (80, 58), (67, 44), (108, 62), (112, 78), (74, 82)), .55)
    f += golpes(92, 76, 19, "#5f8fc0", 4, -20, 40) + golpes(92, 76, 19, "#5f8fc0", 4, 140, 200)
    f += xiana(128, 95, 60, man_d=(146, 74), mira=(-1, .2), ollos="risa", boca="aberta") + man((146, 74), XIANA["pel"], 3.6)
    return f


# ------------------------------------------------------------ 099 · Leo
def barrio(parque_=False, y=74):
    f = fondo("#cfeaf7")
    if not parque_:
        for x, w, h, c in ((2, 30, 44, "#e8c9a0"), (36, 28, 54, "#d99a8a")):
            f.append(rrect(x, y - h, w, h, 1, f=c, s=LIÑA, sw=1.3))
            f += [rrect(x + 5, y - h + 7, 7, 8, 1, f="#bfe6f5", s="#a8703c", sw=1.5), rrect(x + w - 12, y - h + 7, 7, 8, 1, f="#bfe6f5", s="#a8703c", sw=1.5)]
    return f + [rrect(0, y, 160, 100 - y, 0, f="#d8d2c6"), ruta(f"M0 {y} L160 {y}", s="#9c968a", sw=2)]


def columpios(x, chan_y, t=1.0):
    f = [tubo_ for tubo_ in ()]
    f += tubo("M-22 0 L-14 -42 L14 -42 L22 0", "#d8342c", 3.4)
    for cx in (-6, 7):
        f += [ruta(f"M{cx-3} -42 L{cx-3} -14 M{cx+3} -42 L{cx+3} -14", s=LIÑA, sw=1.2), rrect(cx - 5, -15, 10, 4, 1, f="#3c8dd9", s=LIÑA, sw=1.2)]
    return poner(f, e=t, dx=x, dy=chan_y)


def casco(x, chan_y, alto, inclina=0, cab=(0, 0)):
    cx, cy, e = cara_de(x, chan_y, alto, inclina, cab)
    r = 20 * e
    return [ruta(f"M{cx-r*1.08} {cy-r*.4} C{cx-r*1.15} {cy-r*1.72} {cx+r*1.15} {cy-r*1.72} {cx+r*1.08} {cy-r*.4} Q{cx} {cy-r*.76} {cx-r*1.08} {cy-r*.4} Z", f="#2f7fe0", s=LIÑA, sw=1.5),
            ruta(f"M{cx-r*.4} {cy-r*1.24} L{cx-r*.3} {cy-r*.86} M{cx+r*.4} {cy-r*1.24} L{cx+r*.3} {cy-r*.86}", s="#ffffff", sw=1.8)]


def leo(x, chan_y, alto=56, **kw):
    return neno(LEO, x, chan_y, alto, **kw) + casco(x, chan_y, alto, kw.get("inclina", 0), kw.get("cabeza", (0, 0)))


def bici(x, chan_y, t=1.6):
    return bicicleta(x, chan_y, t, "#f2b400")


def cesta_bici(x, y, k=1.0):
    return poner([poli([(-11, 0), (11, 0), (8, 12), (-8, 12)], f="#b9773f", s=LIÑA, sw=1.5),
                  ruta("M-10 4 L10 4 M-9 8 L9 8", s=LIÑA, sw=.9)], e=k, dx=x, dy=y)


def cesta_lua(bx, chan, t=1.6, **kw):
    """La cesta de la bici, siempre la misma, con Lúa dentro."""
    kw.setdefault("ollos", "abertos")
    return lua_icona(bx + 16.25 * t, chan - 23 * t, 17.5 * t, **kw) + cesta_bici(bx + 16.25 * t, chan - 28 * t, t / 1.6)


def leo_en_bici(bx, chan, t=1.6, alto=52, **kw):
    """Bicicleta de perfil y Leo sentado, con las manos en el manillar."""
    sx, sy = bx - 4 * t - 1, chan - 22 * t
    e = alto / 92.0
    kw.setdefault("man_d", (bx + 10 * t, chan - 27 * t))
    kw.setdefault("man_e", (bx + 7 * t, chan - 27 * t))
    kw.setdefault("pe_e", (bx - 1, chan - 9 * t))
    kw.setdefault("pe_d", (bx + 8, chan - 9 * t))
    f = bici(bx, chan, t)
    f += leo(sx, sy + 20 * e, alto, braco=1.3, **kw)
    f += man(kw["man_d"], LEO["pel"], 3.4)
    return f


def nai99(x, chan_y=96, alto=84, **kw):
    return neno(NAI99, x, chan_y, alto, **kw)


def xiz(y=88, x0=96, x1=104):
    return [poli([(x0, 76), (x1, 76), (x1 - 8, 100), (x0 - 8, 100)], f="#ffffff", s=LIÑA, sw=1)]


def paso():
    """Calzada a la derecha, con paso de peatones."""
    f = [poli([(110, 74), (160, 74), (160, 100), (100, 100)], f="#6b7280", s=LIÑA, sw=1.3)]
    for y in (78, 86, 94):
        f.append(rrect(112, y, 46, 4, 0, f="#f4f2ee"))
    return f


def coche_c(x, chan_y, cor="#d8342c", t=1.0):
    f = [ruta("M-28 -8 L-27 -20 L-16 -22 L-8 -35 L14 -35 L22 -22 L28 -19 L28 -8 Z", f=cor, s=LIÑA, sw=1.8),
         poli([(-12, -23), (-6, -32), (2, -32), (2, -23)], f="#bfe6f5", s=LIÑA, sw=1.2), poli([(6, -23), (6, -32), (12, -32), (18, -23)], f="#bfe6f5", s=LIÑA, sw=1.2)]
    for cx in (-16, 16):
        f += [elipse(cx, -7, 7.4, 7.4, f="#23232b", s=LIÑA, sw=1.5), elipse(cx, -7, 2.8, 2.8, f="#c9ced6")]
    return poner(f, e=t, dx=x, dy=chan_y)


def conto_099_s3_1():
    f = barrio() + columpios(138, 74, .7)
    f += nai99(30, 96, 84, mira=(1, .3), boca="aberta", man_d=(46, 66))
    f += leo_en_bici(82, 95, boca="aberta", ollos="risa")
    f += cesta_lua(82, 95)
    f += man((94, 52), LEO["pel"], 3.4)
    return f


def conto_099_s3_2():
    f = barrio() + paso() + coche_c(134, 88, t=1.05)
    f += liña("M166 62 l-6 0 M108 60 l-8 0 M108 70 l-10 0 M108 79 l-7 0", "#6b6478", 1.8)
    f += nai99(28, 96, 82, mira=(1, .2), boca="o", man_d=(52, 62), braco=1.15)
    f += leo_en_bici(64, 95, ollos="grandes", boca="o", mira=(1, 0)) + cesta_lua(64, 95)
    f += man((52, 62), NAI99["pel"], 3.8)
    return f


def conto_099_s3_3():
    f = barrio() + [poli([(128, 74), (160, 74), (160, 100), (120, 100)], f="#6b7280", s=LIÑA, sw=1.3)]
    f += bici(28, 88, 1.25) + cesta_lua(28, 88, 1.25)
    f += [ruta("M114 74 L98 99", s=LIÑA, sw=8), ruta("M114 74 L98 99", s="#ffffff", sw=5.4)]
    x = 78
    f += sentado(LEO, x, 95, 58, man_d=(100, 88), man_e=(70, 82), braco=1.35, mira=(1, .8), boca="sorriso")
    f += casco(x, 95 - 0, 58) if False else []
    cx, cy, e = cara_de(x, 95, 58, sentada=True)
    f += casco(x, cy + 71 * e, 58)
    f += [poli([(98, 85), (105, 95), (102, 97), (95, 88)], f="#ffffff", s=LIÑA, sw=1.2)] + man((99, 87), LEO["pel"], 3.6)
    ax = 136
    acx, acy, ae = cara_adulta(ax, 97, 84)
    f += nai99(ax, 97, 84, man_e=(acx - 15, acy + 2), mira=(-1, .5), boca="aberta", braco=1.2)
    f += man((acx - 14, acy + 1), NAI99["pel"], 4) + golpes(acx - 20, acy, 5, "#e2574c", 3, 140, 220)
    return f


def conto_099_s3_4():
    f = fondo("#cfeaf7") + [rrect(0, 56, 160, 18, 0, f="#7fbf6a")] + columpios(146, 62, .8)
    f += [rrect(0, 74, 160, 26, 0, f="#d8d2c6"), ruta("M0 74 L160 74", s="#9c968a", sw=2)]
    f += [poli([(134, 62), (160, 62), (160, 100), (128, 100)], f="#6b7280", s=LIÑA, sw=1.3)]
    for y in (78, 88):
        f.append(rrect(136, y, 24, 4, 0, f="#f4f2ee"))
    f += [poli([(119, 74), (130, 74), (122, 100), (111, 100)], f="#ffffff", s=LIÑA, sw=1.6)]
    f += nai99(22, 97, 78, mira=(1, .2), boca="sorriso")
    f += leo_en_bici(72, 95, t=1.4, alto=52, ollos="abertos", boca="recta", mira=(1, .6)) + cesta_lua(72, 95, 1.4)
    f += liña("M46 84 l-8 0 M48 90 l-10 0", "#6b6478", 1.8)
    return f


def conto_099_s3_5():
    f = barrio() + [poli([(104, 74), (160, 74), (160, 100), (92, 100)], f="#6b7280", s=LIÑA, sw=1.3)]
    f += coche_c(112, 78, "#f4f2ee", .85)
    f += [rrect(116, 38, 44, 40, 3, f="#57b38a", s=LIÑA, sw=1.8), rrect(119, 43, 14, 12, 2, f="#bfe6f5", s=LIÑA, sw=1.2)]
    for cx in (126, 150):
        f += [elipse(cx, 79, 7, 7, f="#23232b", s=LIÑA, sw=1.5), elipse(cx, 79, 2.6, 2.6, f="#c9ced6")]
    for r in (6, 11, 16):
        f.append(ruta(f"M{84-r*.5} {60-r} Q{84-r*1.3} 60 {84-r*.5} {60+r}", s="#e2574c", sw=1.9))
    f += [ruta("M98 76 L86 100", s=LIÑA, sw=7), ruta("M98 76 L86 100", s="#ffffff", sw=4.6)]
    x, al = 52, 60
    cx, cy, e = cara_de(x, 96, al)
    f += leo(x, 96, al, man_d=(cx + 24 * e, cy + 4), man_e=(34, 74), braco=1.15, mira=(1, 0), ollos="grandes", boca="recta")
    f += nai99(20, 97, 82, man_d=(34, 74), mira=(1, .1), boca="sorriso", braco=1.1)
    f += man((34, 74), NAI99["pel"], 3.8) + man((cx + 24 * e, cy + 4), LEO["pel"], 4.2)
    return f


def boina(x, chan_y, alto, cor="#3b4a6b"):
    cx, cy, e = cara_adulta(x, chan_y, alto)
    r = 17 * e
    return [elipse(cx, cy - r * .86, r * 1.25, r * .5, f=cor, s=LIÑA, sw=1.5), ruta(f"M{cx} {cy-r*1.34} l1 -3", s=LIÑA, sw=1.8)]


def xornal(x, y, w=30, h=20):
    f = [poli([(x - w / 2, y - h / 2), (x, y - h / 2 + 3), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x, y + h / 2 + 3), (x - w / 2, y + h / 2)], f="#f7f4ea", s=LIÑA, sw=1.5),
         ruta(f"M{x} {y-h/2+3} L{x} {y+h/2+3}", s=LIÑA, sw=1), rrect(x - w / 2 + 3, y - h / 2 + 4, w * .3, 5, 0, f="#8f95a0")]
    for k in range(3):
        f.append(ruta(f"M{x-w/2+3} {y+k*4} L{x-3} {y+1+k*4} M{x+3} {y-3+k*4} L{x+w/2-3} {y-4+k*4}", s="#8f95a0", sw=1))
    return f


def conto_099_s3_6():
    f = barrio() + [poli([(138, 74), (160, 74), (160, 100), (132, 100)], f="#6b7280", s=LIÑA, sw=1.3)]
    f += [ruta("M100 76 L90 100", s=LIÑA, sw=7), ruta("M100 76 L90 100", s="#ffffff", sw=4.6)]
    f += nai99(17, 97, 80, mira=(1, .1), boca="sorriso", ollos="risa")
    f += leo_en_bici(52, 96, t=1.35, alto=52, man_e=(63, 34), mira=(1, -.2), boca="aberta") + cesta_lua(52, 96, 1.35)
    f += man((63, 34), LEO["pel"], 4)
    x = 118
    f += neno(AVOO99, x, 97, 86, man_e=(101, 58), man_d=(135, 58), pe_e=(100, 80), pe_d=(123, 95), braco=1.05, mira=(-1, .1), ollos="grandes", boca="o")
    f += boina(x, 97, 86) + xornal(118, 61, 36, 22) + man((100, 62), AVOO99["pel"], 3.8) + man((136, 62), AVOO99["pel"], 3.8)
    f += liña("M88 74 q-4 4 -1 9 M92 86 l-6 3", "#6b6478", 1.5)
    return f


# ------------------------------------------------------------ 100 · Uxía
def cuarto_u(y=72, cor="#f3e3f0"):
    return fondo(cor) + chao(y, "#c9975f", "#8f6236")


def calcetin(x, y, cor="#3c8dd9", raias="#ffffff", xiro=0, t=1.0):
    f = [ruta("M-4 -10 L4 -10 L4 2 Q10 3 10 7 Q10 10 5 10 L-1 10 Q-5 10 -4 5 Z", f=cor, s=LIÑA, sw=1.4),
         ruta("M-4 -6 L4 -6", s=raias, sw=2.4), ruta("M-4 -1 L4 -1", s=raias, sw=2.4)]
    return xirar(f, xiro, x, y, t)


def raias_c(x, y, xiro=0, t=1.0):
    return calcetin(x, y, "#d8342c", "#ffffff", xiro, t)


def ondas_son(x, y, dx, dy, cor="#7c4dbb", n=3):
    """Arcos que bajan o viajan hacia (dx, dy)."""
    f = []
    d = math.hypot(dx, dy) or 1
    ux, uy = dx / d, dy / d
    for k in range(n):
        cx, cy, w = x + ux * k * 6, y + uy * k * 6, 5 + k * 3
        f.append(ruta(f"M{cx-uy*w} {cy+ux*w} Q{cx+ux*5} {cy+uy*5} {cx+uy*w} {cy-ux*w}", s=cor, sw=2))
    return f


def uxia(x, chan_y, alto=60, **kw):
    return neno(UXIA, x, chan_y, alto, **kw)


def descalza(x, chan_y):
    f = []
    for px in (x - 5, x + 6):
        f += [elipse(px, chan_y - 1.6, 5.4, 3.2, f=UXIA["pel"], s=LIÑA, sw=1.3)]
    return f


def lanterna(x, y, graos, luz=True):
    f = []
    if luz:
        f.append(poli([(9, -3), (40, -13), (40, 13), (9, 3)], f="#fff3b099"))
    f += [poli([(-8, -3), (3, -3), (9, -5), (9, 5), (3, 3), (-8, 3)], f="#6b7280", s=LIÑA, sw=1.3)]
    return xirar(f, graos, x, y)


def nai100(x, chan_y=97, alto=84, **kw):
    return neno(NAI100, x, chan_y, alto, **kw)


def conto_100_s4_1():
    f = cuarto_u()
    f += [rrect(98, 44, 52, 50, 2, f="#b9773f", s=LIÑA, sw=1.8), rrect(102, 72, 44, 18, 1, f="#a8652c", s=LIÑA, sw=1.2),
          rrect(94, 56, 60, 16, 2, f="#c98f55", s=LIÑA, sw=1.8), rrect(98, 58, 52, 7, 1, f="#6f4a28")]
    f += calcetin(138, 58, "#3f9a5e", "#3f9a5e", 70, .7)
    x, al = 66, 66
    cx, cy, e = cara_de(x, 95, al)
    f += uxia(x, 95, al, man_e=(cx - 20 * e, cy + 2), man_d=(96, 66), braco=1.25, mira=(.3, -1), ollos="grandes", boca="o", cabeza=(0, -1))
    f += descalza(x, 96) + man((cx - 20 * e, cy + 1), UXIA["pel"], 4.4) + man((96, 66), UXIA["pel"], 3.8)
    f += ondas_son(22, 8, 1, 1) + ondas_son(112, 8, -1, 1)
    return f


def monstro(x, y):
    """Bola morada con diez pies, cada uno con su calcetín de rayas."""
    cores = ("#d8342c", "#3c8dd9", "#3f9a5e", "#e8890c", "#d24f8f")
    pes = [(x - 29 + k * 14.5, y + 21) for k in range(5)] + [(x - 22 + k * 12.5, y + 36) for k in range(5)]
    f = []
    for px, py in pes:
        f += tubo(f"M{x+(px-x)*.35} {y} L{px} {py-7}", "#8e5bc0", 2)
    for k, (px, py) in enumerate(pes):
        f += [ruta(f"M{px-3} {py-8} L{px+3} {py-8} L{px+3} {py-1} Q{px+7.5} {py-1} {px+7.5} {py+2.5} Q{px+7.5} {py+5} {px+4} {py+5} L{px-1} {py+5} Q{px-4} {py+5} {px-3} {py} Z", f=cores[k % 5], s=LIÑA, sw=1.2),
              ruta(f"M{px-2.4} {py-5} L{px+2.4} {py-5} M{px-2.4} {py-1.4} L{px+2.4} {py-1.4}", s="#ffffff", sw=1.8)]
    f += [elipse(x, y, 18, 13, f="#8e5bc0", s=LIÑA, sw=1.6), elipse(x - 6, y - 3, 4, 4.4, f=BRANCO, s=LIÑA, sw=1), elipse(x + 6, y - 3, 4, 4.4, f=BRANCO, s=LIÑA, sw=1),
          elipse(x - 6, y - 2, 1.7, 2, f=NEGRO), elipse(x + 6, y - 2, 1.7, 2, f=NEGRO), ruta(f"M{x-6} {y+5} Q{x} {y+10} {x+6} {y+5}", s=LIÑA, sw=1.5)]
    return f


def conto_100_s4_2():
    f = cuarto_u(82)
    f += pensa(48, 33, 46, 31, desde=(86, 58))
    f += monstro(48, 17)
    f += pensa(139, 17, 19, 14, desde=(132, 38))
    f += [elipse(146, 12, 8, 6, f="#dbe6f5", s="#5f7590", sw=1.2), elipse(139, 16, 8, 5.4, f="#dbe6f5", s="#5f7590", sw=1.2), elipse(149, 18, 7, 4.4, f="#dbe6f5")]
    f += redondo(143, 14, 1.1, LIÑA, 0) + redondo(149, 14, 1.1, LIÑA, 0) + redondo(140, 19, 1.8, "#5f7590", 0)
    f += liña("M134 18 Q127 17 122 19 M133 23 Q128 23 124 25", "#5f7590", 1.5)
    f += uxia(97, 97, 50, man_e=(82, 76), man_d=(113, 70), braco=1.2, mira=(-1, -.5), boca="aberta", ollos="grandes")
    f += nai100(137, 98, 58, mira=(-1, .3), boca="sorriso", man_e=(126, 74))
    return f


def escaleira():
    f = [poli([(74, 96), (74, 86), (86, 86), (86, 76), (98, 76), (98, 66), (110, 66), (110, 56), (122, 56), (122, 46), (160, 46), (160, 96)], f="#b9773f", s=LIÑA, sw=1.8)]
    for x, y in ((74, 86), (86, 76), (98, 66), (110, 56), (122, 46)):
        f.append(ruta(f"M{x-2} {y} L{x+14} {y}", s="#e3b070", sw=3))
    f += tubo("M72 66 L124 22", "#8a5a34", 2.6) + tubo("M76 64 L76 84", "#8a5a34", 2) + tubo("M122 24 L122 46", "#8a5a34", 2)
    f += [rrect(130, 6, 24, 40, 1, f="#3a3350", s=LIÑA, sw=1.6), poli([(130, 6), (142, 10), (142, 44), (130, 46)], f="#a8652c", s=LIÑA, sw=1.5)]
    return f


def conto_100_s4_3():
    f = cuarto_u(84, "#d9cfe6") + escaleira()
    f += ondas_son(134, 16, -1, .5, "#7c4dbb")
    f += nai100(24, 97, 84, man_d=(40, 66), mira=(1, -.3), boca="sorriso", braco=1.1)
    f += uxia(54, 96, 58, man_e=(40, 66), man_d=(70, 66), braco=1.2, mira=(1, -.8), ollos="preocupado", boca="o")
    f += lanterna(72, 65, -38) + man((70, 66), UXIA["pel"], 3.8) + man((40, 66), NAI100["pel"], 4)
    return f


def conto_100_s4_4():
    f = fondo("#d9cfe6") + chao(80, "#b9773f", "#7a4f2a")
    f += [poli([(0, 0), (64, 0), (0, 30)], f="#8a6a52", s=LIÑA, sw=1.4), poli([(160, 0), (110, 0), (160, 24)], f="#8a6a52", s=LIÑA, sw=1.4)]
    f += fiestra(6, 24, 34, 36, ceo="#bfe6f5")
    f += [ruta("M36 22 C52 20 62 30 78 24 C70 34 72 42 60 44 C50 46 48 56 38 58 Z", f="#f6a6b8", s=LIÑA, sw=1.5)]
    f += vento(2, 44, 2, 20)
    f += [rrect(112, 14, 40, 70, 2, f="#a8652c", s=LIÑA, sw=2), elipse(145, 50, 2.6, 2.6, f="#ffd23f", s=LIÑA, sw=1), rrect(120, 22, 24, 20, 2, f="#b9773f", s=LIÑA, sw=1)]
    # la llave, grande, colgada de un cordón, golpeando la puerta
    f += [ruta("M106 4 Q104 22 108 34", s="#d8342c", sw=1.8)]
    f += redondo(108, 41, 7.4, "#ffd23f", 1.7) + redondo(108, 41, 3, "#d9cfe6", 1.2)
    f += [poli([(105.5, 48), (110.5, 48), (110.5, 66), (118, 66), (118, 70), (110.5, 70), (110.5, 73), (116, 73), (116, 77), (105.5, 77)], f="#ffd23f", s=LIÑA, sw=1.5)]
    f += golpes(119, 66, 6, "#e2574c", 4, -60, 60) + liña("M97 40 q-5 10 0 22", "#6b6478", 1.6)
    f += nai100(54, 97, 78, man_e=(40, 48), man_d=(40, 60), braco=1.15, mira=(1, .2), boca="aberta")
    f += man((40, 48), NAI100["pel"], 3.8) + man((40, 60), NAI100["pel"], 3.8)
    f += uxia(76, 96, 56, man_d=(90, 68), braco=1.25, mira=(1, -.2), ollos="risa", boca="aberta")
    f += lanterna(92, 67, -14) + man((90, 68), UXIA["pel"], 3.8)
    return f


def cesto(x, chan_y, w=36, h=34):
    f = [poli([(x - w / 2, chan_y - h), (x + w / 2, chan_y - h), (x + w * .38, chan_y), (x - w * .38, chan_y)], f="#c98f55", s=LIÑA, sw=1.7),
         rrect(x - w / 2 - 2, chan_y - h - 4, w + 4, 6, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    for k in range(1, 4):
        f.append(ruta(f"M{x-w*.46+k} {chan_y-h+k*8} L{x+w*.46-k} {chan_y-h+k*8}", s="#8a5a34", sw=1.3))
    for k in (-2, -1, 0, 1, 2):
        f.append(ruta(f"M{x+k*w*.18} {chan_y-h+2} L{x+k*w*.15} {chan_y-1}", s="#8a5a34", sw=1))
    return f


def montón_calcetins(x, chan):
    """Un montón redondo, entero dentro del cuadro."""
    f = [ruta(f"M{x-38} {chan} C{x-38} {chan-40} {x+38} {chan-40} {x+38} {chan} Q{x} {chan+6} {x-38} {chan} Z", f="#c9a7d9", s=LIÑA, sw=1.8)]
    cores = ("#3c8dd9", "#f2b92c", "#ee7fae", "#57b38a", "#d8342c", "#ee8a2b")
    sitios = [(-24, -14, 60), (24, -15, -70), (-30, -3, 80), (-14, -6, -75), (2, -3, 80), (17, -6, -65), (31, -3, 75), (-23, 4, -85), (-5, 5, 88), (13, 4, -88), (26, 5, 85)]
    for k, (dx, dy, g) in enumerate(sitios):
        f += calcetin(x + dx, chan + dy - 3, cores[k % 6], "#ffffff", g, .95)
    return f


def conto_100_s4_5():
    f = cuarto_u(68)
    f += cesto(142, 76, 30, 34) + calcetin(138, 40, "#57b38a", "#ffffff", 40, .8)
    f += montón_calcetins(100, 93)
    f += lua_icona(103, 77, 74, pose="durmida", ollos="pechados")
    f += calcetin(76, 82, "#d8342c", "#ffffff", 70, 1.1) + calcetin(127, 83, "#3c8dd9", "#ffffff", -70, 1.1)
    f += liña("M122 24 l7 0 l-7 7 l7 0 M134 14 l5 0 l-5 5 l5 0", "#7c4dbb", 1.6)
    f += uxia(30, 95, 62, man_d=(49, 66), man_e=(16, 70), braco=1.15, mira=(1, .6), ollos="grandes", boca="aberta")
    f += lanterna(50, 67, 16, luz=False) + man((49, 66), UXIA["pel"], 3.8)
    return f


def cocina_u():
    f = fondo("#e8f3ee")
    for x in range(12, 160, 18):
        f.append(ruta(f"M{x} 0 L{x} 70", s="#c5ddd3", sw=1))
    for y in (18, 36, 54):
        f.append(ruta(f"M0 {y} L160 {y}", s="#c5ddd3", sw=1))
    return f + chao(74, "#d9a56b", "#a8703c")


def conto_100_s4_6():
    f = cocina_u()
    f += [rrect(0, 2, 40, 96, 0, f="#dfd2ec", s=LIÑA, sw=1.8)]
    f += lua_icona(149, 97, 30, ollos="abertos", cabeza=-14)
    x = 104
    f += neno(PAPA100, x, 93, 84, man_e=(80, 34), man_d=(130, 44), braco=1.1, pe_e=(92, 91), pe_d=(130, 76), ollos="risa", boca="aberta", inclina=-4)
    f += [elipse(131, 78, 7, 3.6, f=PAPA100["pel"], s=LIÑA, sw=1.3)]
    f += raias_c(91, 87, -8, 1.15)
    f += nota_m(64, 14) + nota_m(138, 16, "#e2574c") + nota_m(70, 40, "#3f8a4a")
    f += nai100(17, 97, 82, mira=(1, .1), ollos="risa", boca="aberta")
    f += uxia(52, 96, 56, man_d=(66, 66), mira=(1, -.3), ollos="risa", boca="aberta")
    f += redondo(68, 63, 3.6, "#ffd23f", 1.3) + [poli([(70, 61.6), (82, 61.6), (82, 68), (79, 68), (79, 65), (76, 65), (76, 68), (73, 68), (73, 64.6), (70, 64.6)], f="#ffd23f", s=LIÑA, sw=1.2)]
    f += man((66, 66), UXIA["pel"], 3.6)
    return f


# ------------------------------------------------------------ 101 · Irea
_LARANXA_G = {LUA_CORPO: "#f29a36", LUA_PERFIL: "#6b3310", LUA_CLARO: "#ffedd0"}


def pintar_gato(formas):
    for g in formas:
        for k in ("f", "s"):
            if g.get(k) in _LARANXA_G:
                g[k] = _LARANXA_G[g[k]]
    return formas


def raias_testa(x, y, t):
    return [ruta(f"M{x} {y} L{x} {y+5*t} M{x-5*t} {y+1*t} L{x-4*t} {y+5*t} M{x+5*t} {y+1*t} L{x+4*t} {y+5*t}", s="#b9600f", sw=1.6)]


def gato(x, chan_y, alto, orellas_atras=False, **kw):
    f = lua_orellas_atras(x, chan_y, alto, **kw) if orellas_atras else lua_icona(x, chan_y, alto, **kw)
    return pintar_gato(f) + raias_testa(x, chan_y - alto * .93, alto / 36)


def cachorro_b(x, chan_y, alto, **kw):
    kw.setdefault("cor", "#fbfaf7")
    kw.setdefault("mancha", "#8a5a34")
    return cachorro(x, chan_y, alto, **kw)


def sala_i(y=70):
    return fondo("#fff0c9") + chao(y, "#d2a06a", "#9a6c3c")


def andel(x=118):
    f = [rrect(x, 30, 4, 66, 0, f="#a8652c", s=LIÑA, sw=1.3), rrect(x + 34, 30, 4, 66, 0, f="#a8652c", s=LIÑA, sw=1.3)]
    for y in (30, 52, 74):
        f.append(rrect(x - 2, y, 42, 5, 1, f="#b9773f", s=LIÑA, sw=1.4))
    for i, c in enumerate(("#d8342c", "#3c8dd9", "#57b38a", "#f2b92c")):
        f += [rrect(x + 6 + i * 6, 59, 5, 15, 0, f=c, s=LIÑA, sw=1), rrect(x + 28 - i * 6, 82, 5, 14, 0, f=c, s=LIÑA, sw=1)]
    return f


def butaca(x, chan_y, t=1.0, cor="#5fa8b8"):
    f = [rrect(-24, -50, 48, 36, 10, f=cor, s=LIÑA, sw=1.8), rrect(-22, -20, 44, 12, 3, f="#7cc0cc", s=LIÑA, sw=1.5),
         rrect(-30, -30, 10, 24, 5, f=cor, s=LIÑA, sw=1.6), rrect(20, -30, 10, 24, 5, f=cor, s=LIÑA, sw=1.6),
         rrect(-26, -8, 4, 8, 0, f="#8a5a34", s=LIÑA, sw=1.2), rrect(22, -8, 4, 8, 0, f="#8a5a34", s=LIÑA, sw=1.2)]
    return poner(f, e=t, dx=x, dy=chan_y)


def pelota(x, y, r=8):
    return redondo(x, y, r, "#e23c32", 1.6) + [ruta(f"M{x-r*.9} {y-r*.3} Q{x} {y+r*.5} {x+r*.9} {y-r*.3}", s="#ffffff", sw=2)]


def pandeireta(x, y, r=10):
    f = redondo(x, y, r, "#b9773f", 1.6) + redondo(x, y, r * .68, "#fff3e0", 1)
    for k in range(6):
        a = math.pi * k / 3 + .5
        f += redondo(x + math.cos(a) * r * .84, y + math.sin(a) * r * .84, r * .16, "#ffd23f", .8)
    return f


def manta(x, y, rx=40, ry=9):
    return alfombra(x, y, rx, ry, cor="#3c8dd9", borde="#2563a8")


def irea(x, chan_y, alto=62, **kw):
    return neno(IREA, x, chan_y, alto, **kw)


def conto_101_s1_1():
    f = sala_i() + andel(4) + butaca(132, 88, 1.0) + gato(132, 70, 30, ollos="abertos")
    f += irea(54, 95, 64, man_d=(70, 66), man_e=(48, 66), braco=1.1, mira=(1, .5), boca="aberta")
    f += pelota(60, 64, 10) + man((70, 68), IREA["pel"], 3.8) + man((50, 69), IREA["pel"], 3.8)
    f += cachorro_b(94, 97, 30, pose="camina", espello=True, lingua=True)
    f += liña("M112 86 l8 0 M112 92 l10 0", "#8a8fa8", 1.8)
    return f


def conto_101_s1_2():
    f = sala_i() + butaca(128, 86, 1.1)
    f += [rrect(110, 77, 37, 10, 0, f="#6b4326", s=LIÑA, sw=1.2)]
    f += tubo("M124 78 C124 96 146 99 150 90 C153 83 145 82 145 88", "#f29a36", 5)
    f += liña("M134 91 l3 -4 M145 94 l-1 -5", "#b9600f", 1.6)
    f += irea(26, 95, 62, man_e=(16, 66), man_d=(44, 64), braco=1.15, mira=(1, .3), ollos="risa", boca="aberta")
    f += pelota(58, 78, 9) + liña("M48 92 q10 -12 10 -4 M52 96 l12 0", "#8a8fa8", 1.6)
    f += cachorro_b(80, 74, 30, lingua=True, rabo=1)
    f += [elipse(80, 95, 13, 2.8, f="#00000033")] + liña("M68 82 l-3 7 M80 82 l0 8 M92 82 l3 7", "#8a8fa8", 1.6)
    f += golpes(86, 49, 8, "#e2574c", 4, -80, 10)
    return f


def conto_101_s1_3():
    f = sala_i() + andel(110)
    f += gato(130, 30, 27, orellas_atras=True, ollos="abertos", boca="aberta")
    f += irea(40, 95, 64, man_e=(47, 62), man_d=(68, 60), braco=1.2, mira=(1, -.5), boca="aberta")
    f += pandeireta(58, 60, 11) + man((47, 63), IREA["pel"], 3.8) + man((69, 60), IREA["pel"], 3.8)
    f += golpes(58, 60, 15, "#7c4dbb", 4, -110, -30) + nota_m(70, 20) + nota_m(20, 24, "#e2574c")
    f += cachorro_b(90, 95, 34, lingua=True, rabo=2)
    f += tubo("M84 82 L74 76", "#fbfaf7", 4.6) + tubo("M96 82 L106 76", "#fbfaf7", 4.6) + redondo(73, 75.5, 3.4, "#fbfaf7", 1.3) + redondo(107, 75.5, 3.4, "#fbfaf7", 1.3)
    f += liña("M72 92 q-5 -4 -2 -9 M108 92 q5 -4 2 -9", "#8a8fa8", 1.6)
    return f


def conto_101_s1_4():
    f = sala_i(60) + manta(66, 88, 56, 12)
    f += sentado(IREA, 62, 92, 68, man_e=(48, 80), man_d=(78, 78), mira=(.2, 1), ollos="abertos", boca="o")
    f += gato(62, 95, 27, ollos="contentos")
    f += man((48, 78), IREA["pel"], 3.8) + man((77, 78), IREA["pel"], 3.8)
    for r in (17, 22):
        f.append(ruta(f"M{62-r} {72} Q{62-r-5} {80} {62-r} {88} M{62+r} {72} Q{62+r+5} {80} {62+r} {88}", s="#b9600f", sw=1.6))
    f += pandeireta(112, 92, 7)
    f += cachorro_b(142, 72, 26, espello=True)
    return f


def conto_101_s1_5():
    f = sala_i() + [ruta("M80 70 L80 100", s="#9a6c3c", sw=2)] + manta(130, 89, 28, 9)
    f += gato(130, 91, 30, pose="durmida", ollos="pechados")
    f += pelota(12, 88, 8) + cachorro_b(38, 95, 30, pose="camina", lingua=True, espello=True, rabo=1)
    f += irea(80, 93, 66, man_e=(52, 54), man_d=(108, 54), braco=1.35, mira=(0, 0), boca="aberta", pe_e=(74, 92), pe_d=(87, 92))
    f += dedo((53, 55), (45, 62), IREA["pel"], 3.4) + man((53, 55), IREA["pel"], 3.6)
    f += dedo((107, 55), (115, 62), IREA["pel"], 3.4) + man((107, 55), IREA["pel"], 3.6)
    return f


def conto_101_s1_6():
    f = sala_i() + butaca(72, 95, 1.25)
    x = 72
    f += sentado(AVOO101, x, 95, 88, man_e=(48, 76), man_d=(96, 76), mira=(0, .8), ollos="grandes", boca="o")
    cx, cy, e = cara_adulta(x, 95, 88, sentada=True)
    f += bigote(x, cy + 112 * e, 88, "#fbfaf7")
    f += xornal(72, 82, 50, 18)
    f += gato(72, 88, 24, ollos="contentos")
    f += man((47, 80), AVOO101["pel"], 4) + man((97, 80), AVOO101["pel"], 4)
    for r in (15, 20):
        f.append(ruta(f"M{72-r} {64} Q{72-r-4} {71} {72-r} {78} M{72+r} {64} Q{72+r+4} {71} {72+r} {78}", s="#b9600f", sw=1.4))
    ix = 132
    icx, icy, ie = cara_de(ix, 96, 62)
    f += irea(ix, 96, 62, man_e=(icx - 5, icy + 14), mira=(-1, .3), boca="o", ollos="risa", braco=1.2)
    f += dedo((icx - 4, icy + 14), (icx - 2, icy + 6), IREA["pel"], 3) + man((icx - 4, icy + 15), IREA["pel"], 3.4)
    f += cachorro_b(18, 96, 28, rabo=2) + liña("M5 86 q-4 3 -2 8 M6 78 q-5 4 -4 9", "#8a8fa8", 1.5)
    return f


# ============================================================ 102 · Carlos
CARLOS = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5b3418", roupa="#f4e3b2", pantalon="#8a5a34", peto="#8a5a34", botas="#f2c230")
AVOA102 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#d8d4cc", roupa="#8e5bc0", vestido=True, mandil="#f4f2ee", zapatos="#a8652c")


def granxa(chuvia_=0, porta=True):
    ceo = "#b9c3cf"
    f = fondo(ceo)
    for x, y, t in ((24, 10, .9), (70, 6, 1.1), (112, 12, .8)):
        f += nube(x, y, t) if False else [elipse(x - 10 * t, y + 2, 10 * t, 6 * t, f="#8d99a8"), elipse(x, y - 1, 12 * t, 9 * t, f="#8d99a8"), elipse(x + 12 * t, y + 3, 9 * t, 5 * t, f="#8d99a8")]
    f += [rrect(0, 68, 160, 32, 0, f="#c9a36a"), ruta("M0 68 L160 68", s="#9a7845", sw=2)]
    if porta:
        f += [rrect(112, 24, 48, 52, 1, f="#c8645c", s=LIÑA, sw=1.8), poli([(108, 28), (136, 8), (164, 28)], f="#8a3f3a", s=LIÑA, sw=1.8),
              rrect(122, 40, 30, 36, 1, f="#3f2a20", s=LIÑA, sw=1.8),
              poli([(122, 40), (114, 44), (114, 80), (122, 76)], f="#e08a7a", s=LIÑA, sw=1.5),
              ruta("M123 74 Q137 68 151 74", s="#f2c94c", sw=5)]
    if chuvia_:
        for j in range(4):
            for i in range(9):
                x, y = 6 + i * 19 + (j % 2) * 9, 20 + j * 20
                if not (porta and 120 < x < 154 and 38 < y < 76):
                    f.append(ruta(f"M{x} {y} L{x-2} {y+chuvia_}", s="#4f7cab", sw=1.3))
    return f


def porco(x, chan, t=1.0, ollos="pechados", boca="sorriso", espello=False, deitado=True):
    """Cerdo rosa gordo; la cabeza a la izquierda."""
    cor, esc = "#f7a8b8", "#e8849a"
    f = [ruta("M24 -20 C34 -24 34 -12 28 -14 C24 -16 30 -22 34 -18", s=LIÑA, sw=3.4), ruta("M24 -20 C34 -24 34 -12 28 -14 C24 -16 30 -22 34 -18", s=cor, sw=1.8)]
    if deitado:
        f += [elipse(4, -16, 27, 17, f=cor, s=LIÑA, sw=1.8), elipse(-8, -2, 7, 3.4, f=esc, s=LIÑA, sw=1.4), elipse(16, -2, 7, 3.4, f=esc, s=LIÑA, sw=1.4)]
    else:
        for px in (-10, 0, 14, 22):
            f.append(rrect(px - 3.4, -10, 7, 10, 2, f=esc, s=LIÑA, sw=1.4))
        f.append(elipse(4, -21, 26, 16, f=cor, s=LIÑA, sw=1.8))
    hy = -19 if deitado else -27
    for l in (-1, 1):
        f.append(poli([(-24 + l * 6, hy - 11), (-24 + l * 14, hy - 21), (-24 + l * 14, hy - 6)], f=esc, s=LIÑA, sw=1.4))
    f.append(elipse(-24, hy, 15, 14, f=cor, s=LIÑA, sw=1.8))
    for l in (-1, 1):
        if ollos == "pechados":
            f.append(ruta(f"M{-24+l*6-2.6} {hy-5} Q{-24+l*6} {hy-2.4} {-24+l*6+2.6} {hy-5}", s=NEGRO, sw=1.5))
        elif ollos == "un" and l == 1:
            f.append(ruta(f"M{-24+6-2.6} {hy-5} Q{-24+6} {hy-2.4} {-24+6+2.6} {hy-5}", s=NEGRO, sw=1.5))
        else:
            f += [elipse(-24 + l * 6, hy - 5, 2, 2.4, f=NEGRO), elipse(-24 + l * 6 + .6, hy - 5.8, .7, .7, f=BRANCO)]
    f += [elipse(-24, hy + 3, 7.6, 5.4, f=esc, s=LIÑA, sw=1.5), elipse(-26.6, hy + 3, 1.2, 1.8, f=LIÑA), elipse(-21.4, hy + 3, 1.2, 1.8, f=LIÑA)]
    if boca == "bocexo":
        f += [elipse(-24, hy + 11.6, 4.4, 4, f="#8f1d2c", s=LIÑA, sw=1.3), elipse(-24, hy + 13.4, 2.6, 1.6, f="#ef7f91")]
    else:
        f.append(ruta(f"M-27 {hy+10} Q-24 {hy+12} -21 {hy+10}", s=LIÑA, sw=1.2))
    return poner(f, e=t, dx=x, dy=chan, espello=espello)


def gorra_v(x, chan_y, al, inclina=0, cab=(0, 0), sentada=False):
    g = gorra(x, chan_y, al, inclina, cab, sentada)
    for p in g:
        p["f"] = "#3f9a4e"
    return g


def carlos(x, chan_y, alto=62, **kw):
    return neno(CARLOS, x, chan_y, alto, **kw) + gorra_v(x, chan_y, alto, kw.get("inclina", 0), kw.get("cabeza", (0, 0)))


def avoa102(x, chan_y=96, alto=82, **kw):
    f = neno(AVOA102, x, chan_y, alto, **kw)
    cx, cy, e = cara_adulta(x, chan_y, alto, kw.get("inclina", 0))
    r = 17 * e
    f += [ruta(f"M{cx-r*1.04} {cy-r*.25} C{cx-r*1.1} {cy-r*1.6} {cx+r*1.1} {cy-r*1.6} {cx+r*1.04} {cy-r*.25} Q{cx} {cy-r*.95} {cx-r*1.04} {cy-r*.25} Z", f="#2f6fc4", s=LIÑA, sw=1.5)]
    hy = chan_y - 52 * e
    for k in (-5, 0, 5):
        f += liña(f"M{x+k*e*1.3} {hy-14*e} L{x+k*e*1.9} {hy+12*e}", "#d8342c", .9)
    for k in (-8, 2, 10):
        f += liña(f"M{x-9*e} {hy+k*e} L{x+9*e} {hy+k*e}", "#d8342c", .9)
    return f


def conto_102_s2_1():
    f = granxa()
    f += liña("M0 30 Q22 36 46 30", LIÑA, 1)
    f += [poli([(2, 32), (13, 34), (12, 48), (1, 46)], f="#8fc8e8", s=LIÑA, sw=1.3), poli([(35, 33), (45, 31), (46, 45), (36, 47)], f="#ffe27a", s=LIÑA, sw=1.3)]
    f += avoa102(22, 95, 80, man_e=(9, 40), man_d=(38, 40), braco=1.2, mira=(1, -.2), boca="o")
    f += man((9, 39), AVOA102["pel"], 3.6) + man((38, 39), AVOA102["pel"], 3.6)
    f += porco(62, 95, .82, ollos="pechados")
    f += carlos(102, 96, 58, man_d=(122, 63), man_e=(88, 76), braco=1.25, mira=(1, -.2), boca="aberta")
    f += dedo((122, 63), (132, 57), CARLOS["pel"], 3.6) + man((122, 63), CARLOS["pel"], 3.8)
    return f


def conto_102_s2_2():
    f = granxa()
    f += [rrect(6, 58, 4, 30, 1, f="#a8652c", s=LIÑA, sw=1.3), rrect(36, 58, 4, 30, 1, f="#a8652c", s=LIÑA, sw=1.3),
          rrect(0, 62, 46, 5, 1, f="#b9773f", s=LIÑA, sw=1.4), rrect(0, 74, 46, 5, 1, f="#b9773f", s=LIÑA, sw=1.4)]
    f += lua_icona(23, 62, 30, ollos="abertos", cabeza=10)
    f += [elipse(94, 95, 52, 5, f="#8a5a34")]
    f += porco(112, 95, .95, ollos="pechados", boca="bocexo")
    x = 62
    f += carlos(x, 95, 60, inclina=8, man_e=(48, 68), man_d=(82, 70), braco=1.3, pe_e=(44, 94), pe_d=(57, 95), ollos="pechados", boca="recta", cabeza=(-2, 0))
    cx, cy, e = cara_de(x, 95, 60, inclina=8, cab=(-2, 0))
    f += bochechas(cx, cy, e)
    f += golpes(cx - 13, cy - 6, 5, "#e2574c", 3, 140, 230) + liña("M38 96 l-8 0 M44 99 l-9 0", "#6b4326", 1.8)
    f += pinga(46, 44, .6)
    return f


def millo(x, y, t=1.0):
    f = [elipse(0, 0, 4, 9, f="#ffd23f", s=LIÑA, sw=1.3), ruta("M-4 0 C-8 6 -4 12 0 10 C4 12 8 6 4 0 C4 7 -4 7 -4 0 Z", f="#57b38a", s=LIÑA, sw=1.1),
         ruta("M-2 -6 L-2 4 M2 -6 L2 4 M-3 -3 L3 -3 M-3 1 L3 1", s="#d89a10", sw=.8)]
    return poner(f, e=t, dx=x, dy=y)


def gran(x, y, r=2.2):
    return [elipse(x, y, r, r * .85, f="#ffd23f", s=LIÑA, sw=.9)]


def conto_102_s2_3():
    f = fondo("#a9b3c0") + [elipse(x, y, 16, 8, f="#7d8897") for x, y in ((14, 10), (32, 6), (146, 8), (128, 14))]
    f += [rrect(0, 76, 160, 24, 0, f="#c9a36a"), ruta("M0 76 L160 76", s="#9a7845", sw=2)]
    f += pensa(104, 36, 50, 30, desde=(56, 44))
    f += porco(110, 58, .82, ollos="aberto", deitado=False)
    f += millo(72, 46, 1.2) + millo(134, 53, .9)
    for a, b in ((86, 39), (90, 36), (95, 40), (82, 45)):
        f += gran(a, b, 1.5)
    f += [rrect(10, 80, 50, 6, 2, f="#a8652c", s=LIÑA, sw=1.5), rrect(14, 86, 4, 12, 0, f="#a8652c", s=LIÑA, sw=1.2), rrect(52, 86, 4, 12, 0, f="#a8652c", s=LIÑA, sw=1.2)]
    x, al = 34, 62
    cx, cy, e = cara_de(x, 90, al, sentada=True)
    f += sentado(CARLOS, x, 90, al, man_d=(cx + 4, cy + 16), man_e=(24, 78), braco=1.2, mira=(1, -.6), ollos="pensa", boca="recta", pe_e=(24, 96), pe_d=(46, 96))
    f += gorra_v(x, 90, al, sentada=True)
    f += man((cx + 4, cy + 15), CARLOS["pel"], 3.8)
    return f


def conto_102_s2_4():
    f = granxa()
    f += porco(40, 88, .8, ollos="pechados", espello=False)
    for i in range(9):
        f += gran(30 + i * 13, 93 - (i % 2) * 1.5 - max(0, i - 6) * 6, 2.8)
    x = 78
    f += sentado(CARLOS, x, 84, 60, man_d=(94, 86), man_e=(64, 72), braco=1.4, mira=(1, .8), boca="sorriso", pe_e=(68, 83), pe_d=(88, 83))
    f += gorra_v(x, 84, 60, sentada=True) + man((94, 86), CARLOS["pel"], 3.8) + gran(96, 89, 2.8)
    return f


def conto_102_s2_5():
    f = granxa(porta=False)
    f += [rrect(0, 0, 104, 100, 0, f="#7a4a34", s=LIÑA, sw=1.8)]
    for x in range(12, 104, 14):
        f += liña(f"M{x} 2 L{x} 66", "#5b3418", 1.2)
    f += [rrect(0, 66, 104, 34, 0, f="#8a6236")]
    f += [ruta("M4 92 Q30 76 56 86 Q82 78 100 92 Q60 101 4 92 Z", f="#f2c94c", s=LIÑA, sw=1.4)]
    f += liña("M14 88 l9 -4 M36 92 l8 -6 M62 86 l10 3 M80 93 l8 -5", "#c99a1c", 1.2)
    f += porco(54, 90, .95, ollos="aberto", deitado=False)
    f += gran(20, 84, 3) + gran(14, 92, 2.6)
    for j in range(6):
        f += [ruta(f"M{150+(j%2)*6} {8+j*13} l-2 7", s="#4f7cab", sw=1.6)]
    f += carlos(126, 96, 62, man_e=(108, 46), man_d=(146, 46), braco=1.35, mira=(-1, .3), ollos="risa", boca="aberta")
    return f


def galleta(x, y, t=1.0):
    return [elipse(x, y, 5 * t, 3.6 * t, f="#d89a4a", s=LIÑA, sw=1.2), elipse(x - 1.6 * t, y - .6 * t, .8, .8, f="#6b3f1c"), elipse(x + 1.6 * t, y + .6 * t, .8, .8, f="#6b3f1c")]


def conto_102_s2_6():
    f = granxa(chuvia_=7, porta=False)
    f += [rrect(118, 14, 42, 70, 1, f="#e8c9a0", s=LIÑA, sw=1.8), rrect(126, 30, 28, 54, 2, f="#ffe9b0", s="#8a5a34", sw=2.6)]
    f += cadeira_madeira(18, 95, 26, 34)
    for i in range(7):
        f += galleta(62 + i * 11, 95 - max(0, i - 3) * 3)
    f += avoa102(40, 95, 80, inclina=6, man_e=(30, 70), man_d=(62, 66), braco=1.1, pe_e=(30, 94), pe_d=(55, 93), mira=(1, .6), ollos="risa", boca="aberta")
    f += lua_icona(80, 93, 30, ollos="contentos", cabeza=16)
    f += carlos(140, 86, 54, man_e=(122, 64), man_d=(152, 70), braco=1.25, mira=(-1, .2), ollos="risa", boca="aberta")
    return f


# ============================================================ 103 · Lolo
MONO_C, MONO_CARA, VERDE_L = "#8a5a34", "#f0c9a0", "#3f9a5e"


def mono(x, chan_y, alto=50, mans=None, pes=None, ollos="abertos", boca="sorriso", mira=(0, 0), tapa=False):
    """Lolo. (x, chan_y) son los pies; mans y pes, puntos de la escena."""
    e = alto / 100.0

    def loc(p):
        return ((p[0] - x) / e, (p[1] - chan_y) / e)

    pes = [loc(p) for p in pes] if pes else [(-12, -4), (12, -4)]
    mans = [loc(p) for p in mans] if mans else [(-27, -22), (27, -22)]
    cauda = "M12 -18 C36 -10 44 -30 34 -38 C26 -44 22 -34 30 -32"
    f = [ruta(cauda, s=LIÑA, sw=8), ruta(cauda, s=MONO_C, sw=5)]
    for (px, py), l in zip(pes, (-1, 1)):
        f += tubo(f"M{l*8} -20 Q{(l*8+px)/2+l*5} {(-20+py)/2} {px} {py}", MONO_C, 7) + [elipse(px + l * 3, py + 1, 8, 4.6, f=MONO_CARA, s=LIÑA, sw=1.5)]
    f += [elipse(0, -33, 15, 19, f=MONO_C, s=LIÑA, sw=1.8), elipse(0, -34, 8, 11, f=MONO_CARA),
          ruta("M-14 -28 L14 -28 L15 -14 L3 -14 L0 -20 L-3 -14 L-15 -14 Z", f=VERDE_L, s=LIÑA, sw=1.6)]
    for (mx, my), l in zip(mans, (-1, 1)):
        f += tubo(f"M{l*11} -45 Q{(l*11+mx)/2+l*8} {(-45+my)/2+6} {mx} {my}", MONO_C, 6.6)
    for l in (-1, 1):
        f += [elipse(l * 24, -72, 10, 11, f=MONO_C, s=LIÑA, sw=1.8), elipse(l * 25, -72, 5.6, 6.6, f=MONO_CARA)]
    f += [elipse(0, -72, 23, 22, f=MONO_C, s=LIÑA, sw=1.8),
          ruta("M0 -82 C6 -92 20 -86 18 -72 C22 -60 12 -53 0 -53 C-12 -53 -22 -60 -18 -72 C-20 -86 -6 -92 0 -82 Z", f=MONO_CARA)]
    f += [ruta("M-5 -93 Q-1 -100 2 -94 Q6 -99 7 -92", f=MONO_C, s=LIÑA, sw=1.4)]
    dx, dy = mira
    for l in (-1, 1):
        if ollos == "risa":
            f.append(ruta(f"M{l*8-4} -73 Q{l*8} -79 {l*8+4} -73", s=NEGRO, sw=2.4))
        else:
            r = 4.4 if ollos == "grandes" else 3.6
            f += [elipse(l * 8 + dx * 2, -74 + dy * 2, r * .85, r, f=NEGRO), elipse(l * 8 + dx * 2 + 1, -75.4 + dy * 2, 1.2, 1.2, f=BRANCO)]
    f += [elipse(-2, -66, 1.1, 1.1, f=LIÑA), elipse(2, -66, 1.1, 1.1, f=LIÑA)]
    if boca == "aberta":
        f.append(ruta("M-8 -62 Q0 -50 8 -62 Z", f="#8f1d2c", s=LIÑA, sw=1.4))
    elif boca == "o":
        f.append(elipse(0, -59, 3.4, 3.8, f="#8f1d2c", s=LIÑA, sw=1.3))
    elif boca == "recta":
        f.append(ruta("M-6 -59 L6 -59", s=LIÑA, sw=1.8))
    else:
        f.append(ruta("M-7 -61 Q0 -55 7 -61", s=LIÑA, sw=1.8))
    for (mx, my) in mans:
        f.append(elipse(mx, my, 5.4, 5, f=MONO_CARA, s=LIÑA, sw=1.5))
    return poner(f, e=e, dx=x, dy=chan_y)


def selva(rio=True, y_rio=66):
    f = fondo("#cdeefb") + [elipse(x, 58, 22, 16, f="#5fa85a") for x in (6, 40, 78, 118, 152)]
    if rio:
        f += [rrect(0, y_rio - 6, 160, 24, 0, f="#5fb4dc", s="#3f7fa0", sw=1.2)]
        f += liña(f"M10 {y_rio} q5 -3 10 0 M60 {y_rio+10} q5 -3 10 0 M130 {y_rio+4} q5 -3 10 0", "#ffffff", 1.4)
        f += [rrect(0, y_rio + 18, 160, 100 - y_rio - 18, 0, f="#8cc26a"), ruta(f"M0 {y_rio+18} L160 {y_rio+18}", s="#5f8a3f", sw=2)]
    else:
        f += [rrect(0, 76, 160, 24, 0, f="#8cc26a"), ruta("M0 76 L160 76", s="#5f8a3f", sw=2)]
    return f


def follas_g(x, y, t=1.0, xiro=0):
    return xirar([ruta("M0 0 C8 -12 24 -12 32 0 C24 10 8 10 0 0 Z", f="#3f8a45", s=LIÑA, sw=1.5), ruta("M2 0 L28 0", s="#b6df8a", sw=1.4)], xiro, x, y, t)


def copa():
    f = []
    for x, y, g in ((-4, 2, 30), (14, -2, 55), (132, -2, 125), (164, 4, 150), (40, -3, 80)):
        f += follas_g(x, y, .9, g)
    return f


def croco(x, y, t=1.0, aberta=False, ollos="abertos", espello=False):
    """Asoma del agua, que queda a la altura y; mira a la izquierda."""
    v, v2 = "#4c9a3f", "#8fc46a"
    f = []
    if aberta:
        f += [poli([(-36, -16), (-34, -30), (-4, -12), (-2, -2), (-36, 0)], f="#c0392f", s=LIÑA, sw=1),
              ruta("M4 -10 C-8 -22 -28 -34 -36 -32 C-42 -30 -40 -24 -34 -25 C-24 -22 -12 -12 -4 -6 Z", f=v, s=LIÑA, sw=1.6),
              ruta("M4 0 L-38 2 C-44 2 -44 -5 -37 -5 L-4 -8 Z", f=v, s=LIÑA, sw=1.6)]
        for a, b, c in ((-32, -24, 1), (-25, -20, 1), (-18, -16, 1), (-32, -5, -1), (-24, -6, -1), (-16, -7, -1)):
            f.append(poli([(a, b), (a + 5, b + (1.5 if c > 0 else -1)), (a + 1.5, b + 5 * c)], f=BRANCO, s=LIÑA, sw=.6))
    else:
        f += [ruta("M4 -12 C-10 -10 -30 -14 -38 -8 C-42 -2 -36 1 -28 0 L4 0 Z", f=v, s=LIÑA, sw=1.6),
              ruta("M-36 -4 L-4 -4", s=LIÑA, sw=1.1), elipse(-34, -9, 2, 2, f=v, s=LIÑA, sw=1)]
        for a in (-28, -20, -12):
            f.append(poli([(a, -4), (a + 4, -4), (a + 2, -.5)], f=BRANCO, s=LIÑA, sw=.6))
    f += [ruta("M-6 0 C-6 -18 20 -22 28 -8 L34 0 Z", f=v, s=LIÑA, sw=1.6)]
    for a in (18, 30, 38):
        f.append(poli([(a, -3), (a + 4, -10), (a + 8, -3)], f=v2, s=LIÑA, sw=1.1))
    for ox in (0, 12):
        f += [elipse(ox, -16, 5.4, 5.8, f=v, s=LIÑA, sw=1.5)]
        if ollos == "risa":
            f.append(ruta(f"M{ox-3} -16 Q{ox} -20 {ox+3} -16", s=NEGRO, sw=1.6))
        else:
            f += [elipse(ox, -17, 3.4, 3.8, f=BRANCO), elipse(ox - 1, -17, 1.8, 2.2, f=NEGRO)]
    f += [ruta("M-40 1 Q-20 4 0 1 Q20 -2 44 2", s="#d8f0fa", sw=2)]
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def leon(x, chan_y, t=1.0, boca="sorriso", ollos="abertos", patas=None, lama=False):
    """León sentado, de frente."""
    c, m = "#f2b94a", "#e8781c"
    f = [ruta("M14 -8 C34 -4 38 -22 30 -26", s=LIÑA, sw=6), ruta("M14 -8 C34 -4 38 -22 30 -26", s=c, sw=3.6), elipse(30, -28, 4, 5, f=m, s=LIÑA, sw=1.2),
         elipse(0, -18, 16, 19, f=c, s=LIÑA, sw=1.8), elipse(-13, -4, 9, 5, f=c, s=LIÑA, sw=1.6), elipse(13, -4, 9, 5, f=c, s=LIÑA, sw=1.6)]
    cy = -48
    pts = []
    for k in range(24):
        a = math.tau * k / 24
        r = 27 if k % 2 == 0 else 22
        pts.append((round(math.cos(a) * r, 1), round(cy + math.sin(a) * r, 1)))
    f.append(poli(pts, f=m, s=LIÑA, sw=1.7))
    for l in (-1, 1):
        f += [elipse(l * 13, cy - 15, 5.4, 5.4, f=c, s=LIÑA, sw=1.4)]
    f += [elipse(0, cy, 17, 17, f=c, s=LIÑA, sw=1.6), elipse(0, cy + 7, 9, 7, f="#fbe3b0")]
    for l in (-1, 1):
        if ollos == "risa":
            f.append(ruta(f"M{l*7-3} {cy-3} Q{l*7} {cy-7.4} {l*7+3} {cy-3}", s=NEGRO, sw=1.8))
        else:
            f += [elipse(l * 7, cy - 4, 2.6, 3.2, f=NEGRO), elipse(l * 7 + .8, cy - 5, .9, .9, f=BRANCO)]
    f.append(poli([(-3.4, cy + 2), (3.4, cy + 2), (0, cy + 5.6)], f=LIÑA))
    if boca == "ruxe":
        f += [elipse(0, cy + 12, 7.6, 7, f="#8f1d2c", s=LIÑA, sw=1.4), elipse(0, cy + 16, 4.4, 2.6, f="#ef7f91")]
        for a in (-4.5, 2):
            f.append(poli([(a, cy + 6.4), (a + 2.8, cy + 6.4), (a + 1.4, cy + 10.4)], f=BRANCO))
    elif boca == "triste":
        f.append(ruta(f"M-6 {cy+12} Q0 {cy+7.6} 6 {cy+12}", s=LIÑA, sw=1.6))
    else:
        f.append(ruta(f"M-6 {cy+9} Q-3 {cy+12} 0 {cy+8} Q3 {cy+12} 6 {cy+9}", s=LIÑA, sw=1.5))
    for p in (patas or ()):
        f += tubo(f"M{-9 if p[0] < 0 else 9} -26 L{p[0]} {p[1]}", c, 6.4) + [elipse(p[0], p[1], 5.4, 5, f=c, s=LIÑA, sw=1.5)]
    if lama:
        for a, b, rx in ((-12, -62, 6), (14, -44, 5), (-8, -18, 5), (10, -10, 6), (18, -62, 3)):
            f.append(elipse(a, b, rx, rx * .7, f="#6b4326"))
    return poner(f, e=t, dx=x, dy=chan_y)


def rocha(x, y, w=40):
    return [ruta(f"M{x-w/2} {y} C{x-w/2+4} {y-16} {x+w/2-6} {y-18} {x+w/2} {y} Z", f="#a9adb8", s=LIÑA, sw=1.6)]


def xirafa(x, chan_y, t=1.0):
    c, mn = "#ffd25a", "#b9773f"
    f = []
    for px in (-9, 9):
        f += tubo(f"M{px} -22 L{px} -1", c, 5)
    f += [elipse(0, -26, 16, 10, f=c, s=LIÑA, sw=1.6)]
    f += tubo("M-8 -30 L-14 -62", c, 7)
    f += [elipse(-17, -68, 10, 8, f=c, s=LIÑA, sw=1.6), elipse(-23, -66, 5.4, 4.4, f="#fbe3b0", s=LIÑA, sw=1.2),
          ruta("M-16 -75 L-17 -82 M-11 -74 L-9 -81", s=LIÑA, sw=1.8), elipse(-17, -82, 2, 2, f=mn), elipse(-9, -81, 2, 2, f=mn),
          elipse(-18, -70, 1.8, 2.2, f=NEGRO)]
    for a, b in ((-9, -39), (-12, -52), (-4, -27), (6, -29), (9, -21)):
        f.append(elipse(a, b, 2.6, 3, f=mn))
    return poner(f, e=t, dx=x, dy=chan_y)


def loro(x, y, t=1.0):
    f = [ruta("M-2 8 L-10 20 L0 14 Z", f="#3c8dd9", s=LIÑA, sw=1.3), elipse(0, 2, 8, 11, f="#d8342c", s=LIÑA, sw=1.5),
         elipse(0, -11, 7.4, 7, f="#d8342c", s=LIÑA, sw=1.5), poli([(-6, -12), (-13, -9), (-6, -6)], f="#ffd23f", s=LIÑA, sw=1.2),
         elipse(-2, -12, 1.6, 1.8, f=NEGRO), elipse(3, 2, 5, 8, f="#3f9a5e", s=LIÑA, sw=1.3)]
    return poner(f, e=t, dx=x, dy=y)


def liana(x0, y0, x1, y1, g=8, curva=0):
    d = f"M{x0} {y0} Q{(x0+x1)/2+curva} {(y0+y1)/2} {x1} {y1}"
    f = tubo(d, "#6f8f2f", g)
    if g > 5:
        f += liña(d, "#a8c45a", 1.4)
    return f + follas_g((x0 * 3 + x1) / 4 + curva * .3, (y0 * 3 + y1) / 4, .4, -30)


def conto_103_s3_1():
    f = selva()
    f += croco(140, 74, .66)
    f += xirafa(20, 98, .66) + palmas_(10, 38)
    f += rocha(54, 97, 46) + leon(54, 84, .66, boca="ruxe")
    f += liña("M76 38 q6 6 0 14 M82 34 q9 10 0 22", "#e2574c", 1.8)
    f += mono(106, 97, 46, mans=[(90, 76), (128, 64)], mira=(1, -.3), boca="aberta")
    f += lua_icona(144, 97, 24, ollos="abertos") + copa()
    f += tubo("M72 30 L100 26", "#8a5a34", 3) + loro(88, 16, .8) + palmas_(74, 16)
    return f


def palmas_(x, y):
    return golpes(x, y, 5, "#f2a51c", 4, -160, -20)


def conto_103_s3_2():
    f = selva() + croco(134, 72, .65) + copa()
    f += tubo("M40 6 L160 4", "#8a5a34", 5)
    f += liana(98, 6, 96, 96, 11, 4) + liana(132, 6, 136, 94, 2.6, -4)
    x = 46
    f += mono(x, 97, 60, mans=[(52, 61), (30, 86)], mira=(1, -.4), boca="recta")
    return f


def conto_103_s3_3():
    f = selva(False)
    f += follas_g(0, 78, 1.3, -40) + follas_g(160, 80, 1.3, 220) + copa()
    f += tubo("M40 6 L160 4", "#8a5a34", 5)
    f += liana(126, 6, 128, 86, 11, 5)
    f += liana(94, 6, 96, 30, 2.6, 2) + golpes(96, 34, 6, "#e2574c", 4, 20, 160)
    f += mono(66, 92, 62, mans=[(46, 76), (88, 70)], pes=[(40, 91), (94, 91)], ollos="risa", boca="aberta")
    d = "M46 76 Q66 90 88 70 Q100 58 104 72"
    f += tubo(d, "#6f8f2f", 2.6) + redondo(46, 76, 3.4, MONO_CARA, 1.3) + redondo(88, 70, 3.4, MONO_CARA, 1.3)
    f += golpes(66, 95, 22, "#6b6478", 3, 180, 210) + golpes(66, 95, 22, "#6b6478", 3, -30, 0)
    return f


def conto_103_s3_4():
    f = selva(False) + copa()
    f += tubo("M40 6 L160 4", "#8a5a34", 5)
    f += liana(82, 6, 82, 74, 10, 0)
    f += mono(82, 82, 56, mans=[(77, 23), (87, 28)], pes=[(74, 81), (92, 80)], ollos="risa", boca="aberta")
    d = "M126 92 Q140 86 152 94"
    f += tubo(d, "#6f8f2f", 2.6) + follas_g(132, 88, .4, -40)
    f += [elipse(82, 92, 13, 2.6, f="#00000033")] + nota_m(48, 34) + nota_m(112, 28, "#e2574c")
    return f


def conto_103_s3_5():
    f = selva(True, 70) + copa()
    f += tubo("M30 4 L140 4", "#8a5a34", 5)
    f += liana(70, 5, 94, 32, 9, -4)
    f += mono(102, 70, 40, mans=[(93, 31), (126, 40)], pes=[(94, 70), (116, 66)], ollos="risa", boca="aberta", mira=(1, .5))
    f += liña("M66 52 l-12 2 M68 60 l-14 5", "#6b6478", 1.8) + golpes(127, 39, 7, "#6b6478", 3, -80, 0)
    f += croco(92, 84, .8, aberta=True)
    f += leon(22, 99, .62, ollos="risa", patas=[(-6, -30), (6, -30)]) + palmas_(22, 70)
    f += lua_icona(145, 98, 30, ollos="abertos", boca="aberta", cabeza=-14)
    return f


def conto_103_s3_6():
    f = selva() + croco(139, 74, .7, ollos="risa") + copa()
    f += [elipse(66, 94, 42, 7, f="#6b4326", s=LIÑA, sw=1.4)]
    f += liana(60, 0, 62, 10, 10, 2) + golpes(62, 12, 7, "#e2574c", 4, 20, 160)
    f += leon(66, 94, .88, boca="triste", patas=[(-22, -20), (22, -22)], lama=True)
    d = "M46 76 Q66 70 86 74 Q100 78 96 90"
    f += tubo(d, "#6f8f2f", 9) + liña(d, "#a8c45a", 1.4) + redondo(47, 76, 5, "#f2b94a", 1.5) + redondo(86, 74, 5, "#f2b94a", 1.5)
    f += [elipse(a, b, 2.4, 2, f="#6b4326") for a, b in ((20, 84), (108, 86), (30, 92), (102, 76))]
    f += mono(128, 98, 46, mans=[(127, 74), (146, 86)], ollos="risa", boca="aberta", mira=(-1, .2))
    return f


# ============================================================ 104 · Mar
MAR = dict(pel="#f6c39a", pelo="melena", cor_pelo="#1f1a1a", roupa="#57b94a", pantalon="#57b94a", zapatos="#2f7a3a")
SOFIA = dict(pel="#f7c9a4", pelo="rizos", cor_pelo="#f2c94c", roupa="#57b94a", pantalon="#57b94a", zapatos="#2f7a3a")
RA_V, RA_B = "#57b94a", "#d6f2a8"


def carapucha(cx, cy, r, posta=True):
    """La capucha con sus dos ojos saltones, sobre la cabeza (cx, cy) de radio r."""
    if not posta:
        cy = cy + r * 1.5
    f = []
    if posta:
        f += [ruta(f"M{cx-r*1.08} {cy-r*.15} C{cx-r*1.15} {cy-r*1.62} {cx+r*1.15} {cy-r*1.62} {cx+r*1.08} {cy-r*.15} Q{cx} {cy-r*1.02} {cx-r*1.08} {cy-r*.15} Z", f=RA_V, s=LIÑA, sw=1.6)]
    for l in (-1, 1):
        ex, ey = cx + l * r * .55, cy - r * 1.2
        f += redondo(ex, ey, r * .36, RA_V, 1.5) + redondo(ex, ey - r * .02, r * .25, BRANCO, 1) + redondo(ex, ey, r * .12, NEGRO, 0)
    return f


def ra_nena(asp, x, chan_y, alto=62, posta=True, capa=False, lentes_sol=False, sentada=False, **kw):
    cx, cy, e = cara_de(x, chan_y, alto, kw.get("inclina", 0), kw.get("cabeza", (0, 0)), sentada)
    r = 20 * e
    f = []
    if capa:
        top = cy + r * .9
        f += [ruta(f"M{cx-r*.7} {top} L{cx+r*.7} {top} L{cx+r*1.75} {chan_y-3} Q{cx} {chan_y-9} {cx-r*1.75} {chan_y-3} Z", f="#2f6fc4", s=LIÑA, sw=1.7)]
        for dx, dy in ((-1.2, -8), (1.25, -10), (-.95, -19), (1.0, -21)):
            f += estrela(cx + dx * r, chan_y + dy * alto / 62, 2.8, "#ffd23f")
    if not posta:
        f += [elipse(cx, cy + r * 1.05, r * .95, r * .45, f=RA_V, s=LIÑA, sw=1.5)] + carapucha(cx, cy, r, False)
    f += sentado(asp, x, chan_y, alto, **kw) if sentada else neno(asp, x, chan_y, alto, **kw)
    if not posta:
        for l in (-1, 1):
            ex, ey = cx + l * r * .95, cy + r * .98
            f += redondo(ex, ey, r * .34, RA_V, 1.5) + redondo(ex, ey, r * .23, BRANCO, 1) + redondo(ex, ey, r * .11, NEGRO, 0)
    hy = chan_y - (8 if sentada else 24) * e
    f += [elipse(x + kw.get("inclina", 0) * .6, hy - 11 * e, 7 * e, 9.4 * e, f=RA_B)]
    if posta:
        f += carapucha(cx, cy, r)
    if asp is SOFIA:
        for l in (-1, 1):
            for dx, dy in ((.5, .24), (.66, .3), (.6, .16)):
                f.append(elipse(cx + l * r * dx, cy + r * dy, .6, .6, f="#a8652c"))
    if lentes_sol:
        for l in (-1, 1):
            f += [rrect(cx + l * r * .42 - r * .34, cy - r * .18, r * .68, r * .46, 3, f="#23232b", s="#d8342c", sw=2)]
        f += liña(f"M{cx-r*.1} {cy} L{cx+r*.1} {cy}", "#d8342c", 2)
    return f


def habitacion(y=70):
    f = fondo("#ffe9f0") + chao(y, "#d2a06a", "#9a6c3c")
    for k in range(17):
        f.append(poli([(k * 10, 2), (k * 10 + 9, 3), (k * 10 + 4.5, 10)], f=("#e2574c", "#3c8dd9", "#57b38a", "#f2b92c")[k % 4], s=LIÑA, sw=.8))
    return f + liña("M0 2 L160 3", LIÑA, 1)


def conto_104_s4_1():
    f = habitacion()
    f += [elipse(124, 48, 25, 38, f="#cfe9f7", s="#a8703c", sw=4), rrect(112, 86, 24, 6, 2, f="#a8703c", s=LIÑA, sw=1.2)]
    f += ra_nena(MAR, 124, 82, 48, man_e=(115, 70), man_d=(133, 70), braco=1.1, ollos="risa", boca="aberta")
    f += liña("M108 30 l8 -10 M106 44 l14 -18", "#ffffff", 2)
    f += ra_nena(MAR, 56, 97, 66, man_e=(45, 78), man_d=(67, 78), braco=1.3, mira=(1, 0), ollos="grandes", boca="aberta")
    f += man((46, 78), MAR["pel"], 3.8) + man((66, 78), MAR["pel"], 3.8)
    f += lua_icona(152, 97, 28, ollos="abertos", cabeza=-14)
    return f


def festa_porta():
    f = habitacion()
    f += [rrect(96, 14, 50, 60, 1, f="#dff0ea", s="#a8703c", sw=4)]
    f += globo(106, 30, "#e2574c", .7, 10) + globo(134, 27, "#3c8dd9", .7, 10)
    return f


def conto_104_s4_2():
    f = festa_porta()
    f += [poli([(146, 14), (158, 20), (158, 80), (146, 74)], f="#b9773f", s=LIÑA, sw=1.6)]
    f += ra_nena(SOFIA, 116, 94, 62, man_d=(134, 58), braco=1.2, mira=(-1, 0), ollos="risa", boca="aberta")
    f += ra_nena(MAR, 50, 97, 66, posta=False, man_e=(57, 74), man_d=(43, 74), braco=1.3, mira=(1, 0), ollos="enfadado", boca="triste")
    f += man((57, 74), MAR["pel"], 3.8) + man((43, 74), MAR["pel"], 3.8)
    return f


def ra_icona(x, y, t=1.0, espello=False):
    f = [elipse(0, 4, 8, 7, f=RA_V, s=LIÑA, sw=1.3), elipse(0, 5, 4.4, 4.4, f=RA_B), elipse(0, -4, 9, 7, f=RA_V, s=LIÑA, sw=1.3),
         elipse(-4, -10, 3.4, 3.4, f=BRANCO, s=LIÑA, sw=1.1), elipse(4, -10, 3.4, 3.4, f=BRANCO, s=LIÑA, sw=1.1), elipse(-4, -10, 1.3, 1.5, f=NEGRO), elipse(4, -10, 1.3, 1.5, f=NEGRO),
         ruta("M-4 -3 Q0 0 4 -3", s=LIÑA, sw=1)]
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def conto_104_s4_3():
    f = habitacion(76)
    f += pensa(34, 34, 28, 19, desde=(50, 55))
    f += ra_icona(22, 36, 1.25) + ra_icona(46, 36, 1.25)
    f += [elipse(34, 34, 28, 19, f="#8a8fa844")]
    f += pensa(126, 34, 28, 19, desde=(110, 55))
    f += ra_icona(114, 38, 1.25) + ra_icona(138, 38, 1.25)
    f += tubo("M119 40 L126 30", RA_V, 2.6) + tubo("M133 40 L126 30", RA_V, 2.6) + golpes(126, 28, 4, "#f2a51c", 5, -170, -10)
    f += ra_nena(MAR, 56, 96, 58, sentada=True, man_e=(47, 84), man_d=(65, 84), mira=(0, .6), ollos="pensa", boca="triste")
    f += ra_nena(SOFIA, 104, 96, 58, sentada=True, man_e=(95, 84), man_d=(113, 84), mira=(-1, 0), ollos="risa", boca="aberta")
    return f


def conto_104_s4_4():
    f = habitacion(76)
    for x, asp, my in ((40, MAR, -1), (102, SOFIA, -1)):
        f += [elipse(x, 95, 17, 3, f="#00000033")]
        f += ra_nena(asp, x, 82, 56, sentada=True, man_e=(x - 20, 66), man_d=(x + 20, 66), braco=1.2, pe_e=(x - 20, 82), pe_d=(x + 20, 82), ollos="risa", boca="aberta")
        f += man((x - 20, 66), asp["pel"], 3.8) + man((x + 20, 66), asp["pel"], 3.8)
        f += golpes(x - 15, 93, 9, "#6b4bb0", 4, 130, 230) + golpes(x + 15, 93, 9, "#6b4bb0", 4, -50, 50)
    f += lua_icona(146, 82, 32, pose="salto", ollos="contentos") + [elipse(146, 95, 11, 2.4, f="#00000033")]
    return f


def conto_104_s4_5():
    f = habitacion(76)
    f += globo(12, 34, "#e2574c", .9, 26) + globo(150, 32, "#3c8dd9", .9, 26) + globo(80, 24, "#f2b92c", .8, 22)
    f += ra_nena(MAR, 50, 95, 62, capa=True, man_e=(34, 78), man_d=(78, 72), braco=1.35, mira=(1, 0), ollos="abertos", boca="aberta")
    f += ra_nena(SOFIA, 110, 95, 62, lentes_sol=True, man_e=(82, 72), man_d=(126, 78), braco=1.35, boca="aberta")
    f += man((79, 72), MAR["pel"], 3.8) + man((82, 72), SOFIA["pel"], 3.8)
    return f


def bigote_p(x, y, r):
    return [ruta(f"M{x} {y} C{x-r*.3} {y-r*.2} {x-r*.7} {y} {x-r*.75} {y+r*.25} C{x-r*.4} {y+r*.3} {x-r*.15} {y+r*.2} {x} {y+r*.1} C{x+r*.15} {y+r*.2} {x+r*.4} {y+r*.3} {x+r*.75} {y+r*.25} C{x+r*.7} {y} {x+r*.3} {y-r*.2} {x} {y} Z", f="#5b3418", s=LIÑA, sw=.9)]


def pai_ra():
    """El padre de pie tras el salto: de espaldas, piernas dobladas y la cabeza vuelta a las niñas."""
    pel, x = "#eeb58d", 108
    f = []
    for l in (-1, 1):
        f += tubo(f"M{x+l*8} 62 L{x+l*19} 77 L{x+l*12} 93", RA_V, 9.6)
        f += [elipse(x + l * 14, 95, 8.4, 3.8, f="#2f7a3a", s=LIÑA, sw=1.5)]
    for l in (-1, 1):
        f += tubo(f"M{x+l*11} 39 Q{x+l*23} 45 {x+l*24} 58", RA_V, 7) + redondo(x + l * 24, 60, 3.6, pel, 1.3)
    f += [ruta(f"M{x-14} 37 Q{x} 31 {x+14} 37 Q{x+13} 52 {x+12} 66 Q{x} 72 {x-12} 66 Q{x-13} 52 {x-14} 37 Z", f=RA_V, s=LIÑA, sw=1.9)]
    # el roto, en medio de la espalda, y la camiseta de lunares debajo
    f += [poli([(x - 8, 40), (x - 2, 44), (x + 3, 39), (x + 5, 45), (x + 10, 46), (x + 6, 51), (x + 9, 58), (x + 3, 57), (x, 64), (x - 3, 56), (x - 9, 57), (x - 6, 50), (x - 10, 45)], f="#fbfaf7", s=LIÑA, sw=1.6)]
    for a, b in ((x - 4, 47), (x + 3, 46), (x, 52), (x - 5, 54), (x + 5, 54), (x, 59)):
        f.append(elipse(a, b, 1.8, 1.8, f="#d8342c"))
    # la cabeza, de perfil hacia la izquierda
    hx, hy, r = x - 4, 27, 11.5
    f += redondo(hx, hy, r, pel, 1.8, LIÑA)
    f += [elipse(hx - r, hy + 2, 2.6, 2.2, f=pel, s=LIÑA, sw=1.2),
          elipse(hx - 5, hy - 1, 1.5, 2, f=NEGRO), ruta(f"M{hx-8} {hy-5} L{hx-2} {hy-6}", s=LIÑA, sw=1.4),
          elipse(hx - 3, hy + 3.4, 2.4, 1.6, f=MEIXELA), elipse(hx - 6.5, hy + 8, 2.2, 2, f="#8f1d2c", s=LIÑA, sw=1)]
    f += bigote_p(hx - 7, hy + 4.4, 7.5)
    f += carapucha(hx + 1, hy, r + .6)
    return f


def conto_104_s4_6():
    f = habitacion(76)
    f += pai_ra()
    f += golpes(108, 40, 19, "#e2574c", 3, -30, 30)
    f += liña("M131 36 l6 8 l-6 2 l7 10", "#e2574c", 2.2)
    f += ra_nena(MAR, 22, 97, 56, capa=True, man_d=(39, 70), mira=(1, -.6), ollos="risa", boca="aberta", braco=1.2)
    f += dedo((39, 70), (49, 63), MAR["pel"], 3.2) + man((39, 70), MAR["pel"], 3.4)
    f += ra_nena(SOFIA, 62, 97, 56, lentes_sol=True, man_e=(53, 82), man_d=(71, 82), boca="aberta")
    return f


# ============================================================ 105 · Paulo
PAULO = dict(pel="#f6c39a", pelo="curto", cor_pelo="#8a5a34", roupa="#f7f3e3", pantalon="#5b6270", mandil="#2f6fc4", zapatos="#7a4a24")
VERM, AMAR, AZUL_P, NOITE_P = "#e23c32", "#ffd23f", "#2f7fe0", "#23232b"


def paulo_mesa(x=34, **kw):
    """Paulo detrás de la mesa de pintar."""
    return neno(PAULO, x, 88, 64, **kw)


def mesa_pintura():
    return [poli([(0, 100), (6, 60), (154, 60), (160, 100)], f="#c98f55", s=LIÑA, sw=1.8)]


def obradoiro():
    return fondo("#fdf0d5") + [rrect(0, 56, 160, 44, 0, f="#d9a56b")]


def folla_p(x0=56, x1=114, cor="#bfe3f7", y0=62, y1=97):
    return [poli([(x0, y0), (x1, y0), (x1 + 3, y1), (x0 - 3, y1)], f=cor, s=LIÑA, sw=1.6)]


def prato_p(x, y, cor, rx=10):
    return [elipse(x, y, rx, rx * .52, f=BRANCO, s=LIÑA, sw=1.5), elipse(x, y - .4, rx * .7, rx * .32, f=cor)]


def tres_pratos(x=138, y=68):
    return prato_p(x, y, VERM) + prato_p(x + 2, y + 13, AMAR) + prato_p(x + 4, y + 26, AZUL_P)


def arcos(x, y, r, cores, g=5):
    """Arcos de fuera hacia dentro, uno bajo otro."""
    f = []
    for k, c in enumerate(cores):
        q = r - k * (g + 1)
        if c:
            f.append(ruta(f"M{x-q} {y} C{x-q} {y-q*1.3} {x+q} {y-q*1.3} {x+q} {y}", s=c, sw=g))
    return f


def tarxeta_iris(x, y, t=1.0):
    return poner([rrect(-15, -20, 30, 22, 2, f=BRANCO, s=LIÑA, sw=1.6)] + arcos(0, -2, 12, (VERM, AMAR, AZUL_P), 3), e=t, dx=x, dy=y)


def pincel(a, b, cor=None):
    f = tubo(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", "#e0a54a", 2.2)
    return f + [elipse(b[0], b[1], 3, 3.6, f=cor or "#f4e3b2", s=LIÑA, sw=1.2)]


def conto_105_s1_1():
    f = obradoiro() + tarxeta_iris(140, 46, 1.15)
    f += paulo_mesa(32, man_d=(56, 66), man_e=(20, 70), braco=1.2, mira=(1, .8), boca="sorriso")
    f += mesa_pintura() + folla_p(54, 112)
    f += redondo(88, 80, 10, AMAR, 1.4, "#f2a51c") + golpes(88, 80, 13, "#f2a51c", 10, 0, 324)
    f += pincel((56, 66), (78, 76), AMAR) + man((56, 66), PAULO["pel"], 4)
    f += tres_pratos(134, 66)
    return f


def bote(x, y, xiro=0):
    f = [rrect(-8, -22, 16, 22, 3, f="#6b7280", s=LIÑA, sw=1.6), rrect(-8, -17, 16, 10, 0, f=NOITE_P), rrect(-9, -26, 18, 5, 2, f="#4b5563", s=LIÑA, sw=1.3)]
    return [rrect(x, y, 1, 1, 0, f="#0000")] if False else poner(f, dx=x, dy=y) if not xiro else f


def conto_105_s1_2():
    f = obradoiro()
    f += paulo_mesa(28, man_d=(50, 44), man_e=(16, 70), braco=1.2, mira=(1, .6), ollos="grandes", boca="o")
    f += pincel((50, 45), (60, 30), AMAR) + man((50, 44), PAULO["pel"], 4)
    f += mesa_pintura() + folla_p(40, 112)
    f += [ruta("M40 62 C60 60 96 66 112 62 C116 74 108 80 115 92 C104 101 80 94 66 98 C48 100 34 98 40 88 C34 76 46 72 40 62 Z", f=NOITE_P, s=LIÑA, sw=1.2)]
    # el bote volcado
    f += [poli([(104, 58), (124, 54), (129, 70), (109, 74)], f="#9aa1ad", s=LIÑA, sw=1.8), elipse(107, 66, 4.6, 8.4, f=NOITE_P, s=LIÑA, sw=1.6),
          poli([(112, 60), (120, 58), (123, 70), (115, 72)], f=NOITE_P)]
    f += lua_icona(145, 82, 40, brazo_e=100, ollos="abertos", boca="aberta")
    f += golpes(112, 52, 8, "#23232b", 4, -160, -40)
    return f


def conto_105_s1_3():
    f = obradoiro()
    f += paulo_mesa(30, man_d=(52, 66), man_e=(18, 70), braco=1.2, mira=(1, .6), boca="sorriso")
    f += mesa_pintura() + folla_p(54, 116, NOITE_P)
    f += tarxeta_iris(85, 74, 1.4)
    f += pincel((52, 68), (60, 46)) + man((52, 66), PAULO["pel"], 4)
    f += tres_pratos(136, 66)
    return f


def conto_105_s1_4():
    f = obradoiro() + tarxeta_iris(138, 46, 1.35)
    x, al = 30, 64
    cx, cy, e = cara_de(x, 88, al)
    f += paulo_mesa(x, man_d=(cx + 13, cy - 11), man_e=(16, 70), braco=1.3, mira=(1, .3), ollos="pensa", boca="o")
    f += man((cx + 12, cy - 11), PAULO["pel"], 3.8)
    f += liña(f"M{cx+18} {cy-17} l3 -4 M{cx+20} {cy-11} l5 -1", "#6b6478", 1.6)
    f += mesa_pintura() + folla_p(52, 132, NOITE_P)
    f += arcos(92, 93, 30, (VERM, AZUL_P), 6)
    return f


def conto_105_s1_5():
    f = obradoiro() + tarxeta_iris(138, 46, 1.35)
    f += paulo_mesa(30, man_d=(51, 66), man_e=(14, 66), braco=1.25, ollos="risa", boca="aberta")
    f += mesa_pintura() + folla_p(44, 108, NOITE_P)
    f += arcos(76, 93, 30, (VERM, AMAR, AZUL_P), 6)
    f += man((50, 68), PAULO["pel"], 4) + tres_pratos(132, 66)
    return f


def pegada(x, y, cor, t=1.0):
    f = [elipse(x, y, 3.4 * t, 2.6 * t, f=cor, s=LIÑA, sw=.8)]
    for dx, dy in ((-3.6, -3), (-1.2, -4.6), (1.6, -4.6), (4, -2.8)):
        f.append(elipse(x + dx * t, y + dy * t, 1.2 * t, 1.4 * t, f=cor))
    return f


def conto_105_s1_6():
    f = obradoiro() + tres_pratos(12, 66)
    f += paulo_mesa(36, man_d=(60, 62), man_e=(24, 70), braco=1.35, mira=(1, .8), ollos="risa", boca="aberta")
    f += dedo((60, 62), (68, 68), PAULO["pel"], 3.4) + man((60, 62), PAULO["pel"], 3.8)
    f += [poli([(30, 70), (156, 70), (159, 99), (27, 99)], f=BRANCO, s=LIÑA, sw=1.6)]
    for fila, cor in enumerate((VERM, AMAR, AZUL_P)):
        for k in range(6 if fila < 2 else 7):
            f += pegada(44 + k * 13 + (k % 2) * 2, 76.5 + fila * 9 + (k % 2) * 2, cor, 1.1)
    f += lua_icona(138, 78, 42, pose="de_pe", ollos="contentos", espello=True)
    f += pegada(152, 84, AZUL_P, 1.1)
    return f


NOTAS = {
    "conto_098_s2": ("Xiana abre o paraugas e sae.", "O paraugas dá a volta.", "Todo voa cara ao mesmo lado.",
                     "O paraugas coma un escudo.", "Xiana sinala as follas.", "Lúa sacúdese e molla a Lois."),
    "conto_099_s3": ("Leo vai na bicicleta con Lúa.", "Pasa un coche vermello.", "Pintan a raia con xiz.",
                     "Leo frea na raia.", "Leo escoita o coche.", "O avó queda á pata coxa."),
    "conto_100_s4": ("Uxía escoita un ruído arriba.", "Un monstro ou o vento.", "Ao pé das escaleiras.",
                     "A chave bate na porta.", "Lúa nun niño de calcetíns.", "Papá baila cun calcetín."),
    "conto_101_s1": ("Irea chama os dous.", "O gato agóchase.", "O gato sobe ao andel.",
                     "O gato ronrona no colo.", "Dous recantos.", "O gato senta no xornal."),
    "conto_102_s2": ("Carlos sinala o establo.", "O porco non se move.", "Carlos pensa no millo.",
                     "Un camiño de millo.", "O porco no establo.", "Un camiño de galletas."),
    "conto_103_s3": ("O león ruxe.", "A liana gorda e a fina.", "A fina rompe.",
                     "A gorda aguanta.", "Lolo voa sobre o río.", "O león no barro."),
    "conto_104_s4": ("Mar mírase no espello.", "Outra ra.", "Unha ri e a outra non.",
                     "Saltan como ras.", "Capa e lentes.", "O disfraz rompe."),
    "conto_105_s1": ("Paulo pinta un sol.", "O bote negro cae.", "A tarxeta do arco.",
                     "O azul no segundo sitio.", "O arco en orde.", "Pegadas de cores."),
}
ESCENAS = {f"{c}_{i}": (globals()[f"{c}_{i}"], n) for c, ns in NOTAS.items() for i, n in enumerate(ns, 1)}
