#!/usr/bin/env python3
"""Láminas de los cuentos 089 a 092 (3-4 años)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _cara
from debuxos_34_a import UXIO, cara_de, redondo, neno, sentado

IKER = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#ffd12e", abrigo=True, pantalon="#7a4a24", botas="#d8342c")
ALMA = dict(pel="#f4c49c", pelo="mono", cor_pelo="#6b3f1c", roupa="#ee8a2b", falda="#3c6fb0", zapatos="#7a4a24")
BREIXO = dict(pel="#e9ad84", pelo="curto", cor_pelo="#5b3418", roupa="#8a8fa0", pantalon="#3f8a4a", zapatos="#3b2a20")
ABOA = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cfcac4", roupa="#8e5bc0", vestido=True, zapatos="#5a3a2a", lentes=True)

LARANXA, MARRON = "#f28c28", "#a8652c"


def liña(d, cor=LIÑA, sw=1.4):
    return [ruta(d, s=cor, sw=sw)]


def tubo(d, cor, g):
    return [ruta(d, s=LIÑA, sw=g + 2), ruta(d, s=cor, sw=g)]


def folla(x, y, t=1.0, xiro=0, cor=LARANXA):
    f = [ruta("M0 -10 C3 -5 7 -8 10 -6 C8 -2 11 0 12 2 C6 3 7 7 3 8 C2 6 0 6 0 6 C0 6 -2 6 -3 8 C-7 7 -6 3 -12 2 C-11 0 -8 -2 -10 -6 C-7 -8 -3 -5 0 -10 Z", f=cor, s=LIÑA, sw=1.3),
         ruta("M0 -6 L0 12 M0 0 L6 -3 M0 0 L-6 -3", s="#7a3f12", sw=1.1)]
    return xirar(f, xiro, x, y, t)


def vento(x, y, n=3, w=22):
    f = []
    for k in range(n):
        yy = y + k * 7
        f += liña(f"M{x+k*4} {yy} Q{x+w*.5+k*4} {yy-4} {x+w+k*4} {yy} q4 2 5 -2", "#7f9bb3", 1.7)
    return f


# ============================================================ 089 · Iker
def parque(y=70, banco=True, pato=True):
    f = fondo("#cfe8f2") + chao(y, "#cdb46a", "#9a8240")
    if pato:
        f += [elipse(26, y + 8, 24, 7, f="#86c4e0", s="#4f90b0", sw=1.4)] + pato_(20, y + 6) + pato_(36, y + 9)
    if banco:
        f += [rrect(4, y - 14, 30, 4, 1.5, f=MARRON, s=LIÑA, sw=1.2), rrect(4, y - 8, 30, 4, 1.5, f=MARRON, s=LIÑA, sw=1.2),
              rrect(7, y - 5, 3, 7, 1, f=MARRON, s=LIÑA, sw=1), rrect(28, y - 5, 3, 7, 1, f=MARRON, s=LIÑA, sw=1)]
    return f


def pato_(x, y):
    return [elipse(x, y, 6, 3.8, f="#fdfbef", s=LIÑA, sw=1.1)] + redondo(x + 4.5, y - 4.5, 3, "#fdfbef", 1.1) + [
        poli([(x + 7, y - 5), (x + 11, y - 4), (x + 7, y - 3)], f=LARANXA, s=LIÑA, sw=.7), elipse(x + 5, y - 5.4, .7, .7, f=NEGRO)]


def arbore_pelada(x=142, chan=86, ponta=(112, 12)):
    px, py = ponta
    f = tubo(f"M{x} {chan} L{x} 30", "#8a5a34", 11)
    f += tubo(f"M{x} 42 Q{x-14} 24 {px} {py-7}", "#8a5a34", 4.5) + tubo(f"M{x} 34 Q{x+4} 16 {x-8} 4", "#8a5a34", 4)
    f += tubo(f"M{x} 46 Q{x+10} 38 {x+16} 22", "#8a5a34", 3.5) + tubo(f"M{x-12} 27 L{x-22} 28", "#8a5a34", 2)
    return f


def follas_chan(pts):
    f = []
    for i, (x, y) in enumerate(pts):
        f += folla(x, y, .45, (i * 67) % 360, ("#a8652c", "#c98b3a", "#8f5424")[i % 3])
    return f


SOLO = [(46, 95), (62, 90), (100, 96), (118, 91), (154, 94), (86, 98), (8, 95), (132, 97)]


def iker(x, chan_y, alto=60, **kw):
    return neno(IKER, x, chan_y, alto, **kw)


def conto_089_s1_1():
    f = parque() + arbore_pelada(138, 88, (104, 14)) + folla(104, 16, .95, 10) + follas_chan(SOLO)
    x, y, al = 66, 95, 60
    f += iker(x, y, al, man_d=(90, 42), braco=1.4, man_e=(54, 74), mira=(1, -1), boca="o", ollos="grandes")
    f += dedo((89, 43), (95, 35), IKER["pel"], 3.4) + man((89, 43), IKER["pel"], 3.6)
    f += golpes(104, 16, 13, "#e2574c", 3, 100, 170)
    return f


def oso(x, y, t=1.0):
    c, c2 = "#a8702f", "#e3bd8a"
    f = [elipse(-6, 12, 4.4, 6, f=c, s=LIÑA, sw=1.3), elipse(6, 12, 4.4, 6, f=c, s=LIÑA, sw=1.3),
         elipse(-10, 0, 3.4, 7, f=c, s=LIÑA, sw=1.3), elipse(10, 0, 3.4, 7, f=c, s=LIÑA, sw=1.3),
         elipse(0, 2, 10, 11, f=c, s=LIÑA, sw=1.4), elipse(0, 4, 5.5, 6.5, f=c2),
         elipse(-6.5, -18, 3.4, 3.4, f=c, s=LIÑA, sw=1.3), elipse(6.5, -18, 3.4, 3.4, f=c, s=LIÑA, sw=1.3),
         elipse(0, -11, 8.5, 8, f=c, s=LIÑA, sw=1.4), elipse(0, -8, 4.4, 3.4, f=c2),
         elipse(-3, -13, 1.1, 1.3, f=NEGRO), elipse(3, -13, 1.1, 1.3, f=NEGRO), elipse(0, -9, 1.6, 1.1, f=NEGRO)]
    return poner(f, e=t, dx=x, dy=y)


def conto_089_s1_2():
    f = parque(banco=False) + arbore_pelada(146, 88, (116, 10)) + folla(116, 12, .8, -8)
    f += follas_chan([(8, 95), (100, 96), (118, 91), (154, 94), (132, 97), (86, 98)])
    x, y, al = 48, 80, 56
    f += iker(x, y, al, man_d=(68, 30), braco=1.45, man_e=(32, 60), pe_e=(38, 73), pe_d=(60, 73), mira=(1, -1), boca="aberta")
    f += pensa(90, 29, 17, 24, None, oso(90, 31, .95))
    f += redondo(70, 47, 1.5, BRANCO, 1, "#8a94a6") + redondo(75, 42, 2.2, BRANCO, 1, "#8a94a6")
    f += [elipse(48, 94, 13, 2.8, f="#00000033")]
    for xx, yy, g in ((24, 82, 30), (76, 84, 200), (18, 91, 120), (80, 93, 300)):
        f += folla(xx, yy, .5, g, "#c98b3a")
    f += golpes(48, 88, 13, "#8a6a3a", 3, 20, 70) + golpes(48, 88, 13, "#8a6a3a", 3, 110, 160)
    return f


def conto_089_s1_3():
    f = parque(banco=False, pato=False) + arbore_pelada(146, 86, (116, 16)) + folla(118, 19, .9, 45)
    x, y, al = 42, 93, 66
    cx, cy, e = cara_de(x, y, al, sentada=True)
    f += sentado(IKER, x, y, al, man_d=(cx + 5, cy + 17 * e), man_e=(30, 84), mira=(1, -.1), boca="recta", ollos="pensa")
    f += man((cx + 5, cy + 16 * e), IKER["pel"], 3.8)
    for i, (xx, yy) in enumerate(((76, 92), (90, 86), (105, 94), (122, 88), (142, 93))):
        f += folla(xx, yy, .6, 70 + i * 55, ("#a8652c", "#c98b3a", "#8f5424")[i % 3])
        f += liña(f"M{xx-14} {yy-1} l8 0 M{xx-13} {yy+3} l5 0", "#7f9bb3", 1.6)
    f += lua_icona(92, 86, 34, pose="de_pe", ollos="abertos", boca="aberta")
    f += liña("M97 61 q9 -2 16 2 M97 64 q10 1 15 6 M96 58 q8 -5 16 -4", LIÑA, 1)
    f += vento(52, 16, 3, 26) + vento(124, 40, 2, 20)
    return f


def nube(x, y, t=1.0):
    return poner([elipse(-8, 2, 9, 6, f=BRANCO), elipse(3, -2, 10, 8, f=BRANCO), elipse(13, 3, 8, 5, f=BRANCO)], e=t, dx=x, dy=y)


def conto_089_s1_4():
    f = parque(76, banco=False, pato=False) + nube(30, 14, 1.1) + nube(84, 10, .8)
    f += arbore_pelada(146, 90, (108, 26)) + folla(108, 29, 1.25, 15)
    f += golpes(108, 29, 16, "#e2574c", 3, -200, -140) + golpes(108, 29, 16, "#e2574c", 3, 20, 80)
    f += vento(66, 22, 3, 18)
    x, y, al = 54, 97, 68
    f += iker(x, y, al, man_d=(82, 50), braco=1.2, man_e=(40, 74), mira=(1, -1), ollos="grandes", boca="sorriso")
    f += dedo((82, 50), (83, 39), IKER["pel"], 3.6) + man((82, 51), IKER["pel"], 3.8)
    f += follas_chan(SOLO[:4])
    return f


def conto_089_s1_5():
    f = parque(banco=False) + arbore_pelada(146, 88, (92, 10)) + follas_chan(SOLO[1:])
    x, y, al = 80, 95, 60
    f += iker(x, y, al, man_e=(73, 66), man_d=(87, 66), mira=(0, -1), ollos="grandes", boca="o")
    f += [ruta("M68 63 Q70 73 80 73 Q90 73 92 63 Q86 68 80 68 Q74 68 68 63 Z", f=IKER["pel"], s=LIÑA, sw=1.4),
          ruta("M80 68 L80 72.5", s=LIÑA, sw=1)]
    # la espiral por la que baja, de la rama a las manos
    d = "M92 13 C130 8 138 26 116 30 C98 34 104 50 124 48 C142 48 124 64 92 66"
    f += liña(d, "#e2574c", 1.3) + [poli([(87, 66), (93, 62), (93.5, 69)], f="#e2574c")]
    f += folla(122, 46, 1.1, 120)
    return f


def montón(x, y, w, h):
    f = [ruta(f"M{x-w/2} {y} C{x-w*.4} {y-h*1.25} {x+w*.4} {y-h*1.25} {x+w/2} {y} Z", f="#b9742f", s=LIÑA, sw=1.6)]
    cores = ("#f28c28", "#a8652c", "#c98b3a", "#8f5424", "#e0722a")
    i = 0
    for fila, n in enumerate((9, 7, 5, 3)):
        for k in range(n):
            xx = x - w * (.4 - fila * .07) + (w * (.8 - fila * .14)) * k / max(n - 1, 1)
            f += folla(round(xx, 1), y - 5 - fila * h * .22, .68, (i * 73) % 360, cores[i % 5])
            i += 1
    return f


def bota(x, y, xiro):
    f = [ruta("M-5 12 L-5 -8 L5 -8 L5 2 C12 3 14 7 13 12 Z", f="#d8342c", s=LIÑA, sw=1.6), ruta("M-5 12 L13 12", s="#6b1c18", sw=2.6),
         ruta("M-5 -4 L5 -4", s="#ffffff99", sw=1.4)]
    return xirar(f, xiro, x, y)


def conto_089_s1_6():
    f = parque(banco=False, pato=False) + arbore_pelada(148, 86, (120, 12))
    f += vento(8, 20, 3, 30) + vento(82, 30, 2, 24)
    # las botas salen por un lado; las orejas y la pata, por arriba
    f += bota(35, 72, -62) + bota(36, 90, -100)
    f += lua_icona(86, 78, 44, brazo_d=145, ollos="abertos", boca="aberta")
    f += montón(82, 96, 86, 46)
    f += folla(76, 55, .6, 20) + folla(97, 57, .6, -50, "#a8652c")
    for xx, yy, g in ((24, 40, 20), (52, 30, 140), (126, 52, 250), (140, 74, 70), (64, 12, 300), (108, 22, 190)):
        f += folla(xx, yy, .6, g)
    f += golpes(30, 80, 20, "#8a6a3a", 3, 150, 210)
    return f


# ============================================================ 090 · Alma y Breixo
def castañar(y=70):
    f = fondo("#fbeccb") + chao(y, "#b98f57", "#85622f")
    for xx, yy, r in ((14, 4, 16), (40, -2, 18), (70, 2, 14), (150, 4, 20)):
        f.append(elipse(xx, yy, r, r * .7, f="#f2c94c"))
    for i, (xx, yy) in enumerate(((12, 96), (44, 92), (92, 98), (154, 93), (70, 95))):
        f += folla(xx, yy, .42, i * 80, ("#f2c94c", "#e0a02a")[i % 2])
    return f


def tronco(x=128, w=30, chan=84, rama=True, ponta=52):
    f = [ruta(f"M{x-w/2} 0 L{x+w/2} 0 L{x+w/2+1} {chan-10} Q{x+w/2+3} {chan-2} {x+w/2+12} {chan+2} Q{x+6} {chan-3} {x} {chan+2} "
              f"Q{x-8} {chan-3} {x-w/2-12} {chan+2} Q{x-w/2-3} {chan-2} {x-w/2-1} {chan-10} Z", f="#8a5a34", s=LIÑA, sw=1.8)]
    f += liña(f"M{x-6} 8 q-3 12 0 24 M{x+7} 30 q3 12 0 24 M{x-4} 52 q-2 8 0 16", "#5f3a1e", 1.6)
    if rama:
        f += tubo(f"M{x-w/2+2} 30 Q{x-34} 40 {x-ponta} 36", "#8a5a34", 6)
        for xx, yy in ((x - ponta - 4, 32), (x - ponta + 2, 43)):
            f += folla(xx, yy, .6, 30, "#f2c94c")
    return f


def esquio(x, y, t=1.0, espello=False, noz=False, asubia=False):
    """Ardilla de perfil mirando a la izquierda; (x, y) donde apoya."""
    c = "#c8542a"
    f = [ruta("M6 -4 C28 0 32 -20 22 -28 C14 -34 18 -44 27 -42 C22 -54 2 -50 5 -34 C7 -22 16 -20 5 -10 Z", f=c, s=LIÑA, sw=1.6),
         ruta("M10 -7 C22 -8 24 -22 15 -30 C10 -38 16 -46 22 -45", s="#f08a4a", sw=2.4),
         elipse(1, -10, 9, 11, f=c, s=LIÑA, sw=1.5), elipse(-2, -8, 4.5, 7, f="#f7ddb8"),
         elipse(-3, -1, 5, 2.4, f=c, s=LIÑA, sw=1.2), elipse(8, -1, 5, 2.4, f=c, s=LIÑA, sw=1.2),
         poli([(-7, -28), (-5, -37), (-1, -28)], f=c, s=LIÑA, sw=1.3), poli([(0, -28), (5, -36), (6, -26)], f=c, s=LIÑA, sw=1.3),
         elipse(-3, -23, 9, 8.4, f=c, s=LIÑA, sw=1.5), elipse(-8, -20, 4.6, 3.8, f="#f7ddb8"),
         elipse(-5, -25, 1.9, 2.2, f=NEGRO), elipse(-4.5, -25.8, .7, .7, f=BRANCO), elipse(-12, -22, 1.6, 1.4, f=NEGRO)]
    if noz:
        f += castaña_formas(-14, -17, .55)
    f += [elipse(-7, -12, 3.2, 2.4, f=c, s=LIÑA, sw=1.2)]
    f = poner(f, e=t, dx=x, dy=y, espello=espello)
    if asubia:
        s = -1 if espello else 1
        f += [elipse(x - s * 14 * t, y - 22 * t, 1.4, 1.8, f="#8f1d2c")]
        for dx, dy in ((-24, -28), (-31, -38)):
            f += [elipse(x + s * dx * t, y + dy * t + 5, 2.2, 1.7, f="#6b4bb0")] + liña(f"M{x+s*dx*t+2} {y+dy*t+5} l0 -8 l3 2", "#6b4bb0", 1.4)
    return f


def castaña_formas(x, y, t=1.0):
    f = [ruta("M0 -13 C4 -8 14 -6 13 3 C12 12 -12 12 -13 3 C-14 -6 -4 -8 0 -13 Z", f="#8a4620", s=LIÑA, sw=1.6),
         ruta("M-11 7 C-5 2 5 2 11 7 C6 11 -6 11 -11 7 Z", f="#e3bd8a", s=LIÑA, sw=1), ruta("M-8 -2 Q-6 -6 -2 -7", s="#ffffffaa", sw=1.8)]
    return poner(f, e=t, dx=x, dy=y)


def gorra(x, chan_y, al, inclina=0, cab=(0, 0), sentada=False):
    cx, cy, e = cara_de(x, chan_y, al, inclina, cab, sentada)
    r = 20 * e
    return [ruta(f"M{cx-r*.98} {cy-r*.5} C{cx-r*.9} {cy-r*1.45} {cx+r*.9} {cy-r*1.45} {cx+r*.98} {cy-r*.5} Q{cx} {cy-r*.8} {cx-r*.98} {cy-r*.5} Z", f="#2f6fc4", s=LIÑA, sw=1.5),
            ruta(f"M{cx+r*.2} {cy-r*.68} Q{cx+r*1.3} {cy-r*.82} {cx+r*1.55} {cy-r*.4} Q{cx+r*.9} {cy-r*.55} {cx+r*.2} {cy-r*.68} Z", f="#2f6fc4", s=LIÑA, sw=1.4),
            elipse(cx, cy - r * 1.22, 1.6, 1.4, f="#2f6fc4", s=LIÑA, sw=1)]


def alma(x, chan_y, alto=58, **kw):
    return neno(ALMA, x, chan_y, alto, **kw)


def breixo(x, chan_y, alto=60, gorro=True, **kw):
    f = neno(BREIXO, x, chan_y, alto, **kw)
    return f + (gorra(x, chan_y, alto, kw.get("inclina", 0), kw.get("cabeza", (0, 0))) if gorro else [])


def conto_090_s2_1():
    f = castañar() + tronco(138, 30, 84, ponta=80) + esquio(66, 35, .68)
    f += alma(30, 95, 58, man_d=(47, 76), man_e=(18, 72), mira=(1, -.7), boca="o", braco=1.15)
    f += breixo(98, 95, 60, man_e=(79, 76), man_d=(110, 72), mira=(0, -.9), boca="sorriso", braco=1.15)
    f += cesta(63, 92, 32, dentro=castaña_formas(63, 70, 1.05))
    f += man((47, 76), ALMA["pel"], 3.6) + man((79, 76), BREIXO["pel"], 3.6)
    return f


def conto_090_s2_2():
    f = castañar() + esquio(141, 88, .8, espello=True, noz=True) + tronco(124, 28, 84, rama=False)
    d = "M60 78 Q92 104 132 90"
    for k in range(9):
        t = k / 8
        f.append(elipse(round((1 - t) ** 2 * 62 + 2 * t * (1 - t) * 96 + t * t * 140, 1), round((1 - t) ** 2 * 84 + 2 * t * (1 - t) * 104 + t * t * 94, 1), 1.4, 1.4, f="#e2574c"))
    x, y, al = 48, 95, 64
    cx, cy, e = cara_de(x, y, al, inclina=5, cab=(2, 12))
    f += breixo(x, y, al, gorro=False, inclina=5, cabeza=(2, 12), man_e=(cx - 17, cy + 6), man_d=(cx + 17, cy + 6), braco=1.2)
    f += cesta(cx, cy + 16, 36)
    f += man((cx - 17, cy + 5), BREIXO["pel"], 3.8) + man((cx + 17, cy + 5), BREIXO["pel"], 3.8)
    f += alma(90, 90, 58, mira=(1, .6), boca="aberta", ollos="grandes", man_d=(102, 66), man_e=(76, 70))
    f += golpes(146, 56, 6, "#e2574c", 3, -130, -50)
    return f


def toco(x, chan_y, w=24, h=20):
    return [rrect(x - w / 2, chan_y - h, w, h, 2, f="#8a5a34", s=LIÑA, sw=1.6), elipse(x, chan_y - h, w / 2, 3.6, f="#d9a96c", s=LIÑA, sw=1.4),
            elipse(x, chan_y - h, w / 4, 1.6, s="#8a5a34", sw=1)]


def conto_090_s2_3():
    f = castañar()
    f += esquio(144, 84, .8)
    f += tronco(132, 24, 84, rama=False)
    x, y, al = 74, 96, 62
    cx, cy, e = cara_de(x, y, al)
    f += breixo(x, y, al, gorro=False, man_d=(x + 6, y - 23), man_e=(58, 70), mira=(.5, 1), boca="o", ollos="preocupado")
    f += [rrect(x + 2, y - 27, 10, 9, 1.5, f="#a9aebd", s=LIÑA, sw=1.3)] + man((x + 6, y - 27), BREIXO["pel"], 3.2)
    f += virar(cesta(cx, cy - 9, 30), cx, cy - 16)
    f += alma(26, 95, 58, mira=(1, -.3), boca="recta", ollos="pensa", cabeza=(2, 1), man_e=(14, 70), man_d=(38, 70))
    f += toco(106, 96, 22, 36)
    f += lua_icona(106, 60, 32, cabeza=-18, ollos="pechados", boca="aberta")
    f += liña("M92 35 q-3 -3 0 -5 q3 -2 0 -5 M98 33 q-3 -3 0 -5", "#3f8a4a", 1.4)
    return f


def conto_090_s2_4():
    f = castañar(74)
    # lo que Alma recuerda: él con la cabeza dentro y la ardilla detrás
    mini = neno(BREIXO, 66, 46, 30, man_e=(56, 30), man_d=(77, 30), braco=1.3) + cesta(66, 29, 19)
    mini += esquio(100, 42, .6, espello=True, noz=True) + liña("M84 38 l5 0 M83 43 l6 0", "#8a8fa8", 1.4)
    f += pensa(82, 27, 36, 25, (44, 42), mini)
    x, y, al = 28, 96, 62
    cx, cy, e = cara_de(x, y, al)
    f += alma(x, y, al, man_d=(cx + 7, cy + 16), man_e=(15, 72), braco=1.15, mira=(1, -.8), ollos="pensa", boca="recta")
    f += dedo((cx + 7, cy + 15), (cx + 1.5, cy + 8.5 * e), ALMA["pel"], 3.6) + man((cx + 7, cy + 15), ALMA["pel"], 3.8)
    f += breixo(130, 97, 58, inclina=-10, cabeza=(-3, 4), man_e=(112, 80), man_d=(124, 82), mira=(-1, 1), boca="recta", ollos="preocupado")
    f += cesta(110, 97, 24)
    return f


def conto_090_s2_5():
    f = castañar() + tronco(112, 28, 82, rama=False) + tubo("M122 30 Q140 32 156 27", "#8a5a34", 6)
    f += esquio(136, 27, .6, espello=True, asubia=True)
    f += breixo(24, 95, 60, man_d=(43, 70), mira=(1, .3), ollos="grandes", boca="o")
    f += alma(60, 95, 58, man_e=(43, 70), man_d=(86, 70), braco=1.25, mira=(1, .6), boca="aberta")
    f += man((43, 70), ALMA["pel"], 4.4)
    f += dedo((86, 70), (94, 74), ALMA["pel"], 3.6) + man((86, 70), ALMA["pel"], 3.8)
    f += castaña_formas(104, 86, .95)
    f += golpes(104, 86, 15, "#f2a51c", 7, -185, 5)
    return f


def conto_090_s2_6():
    f = castañar() + tronco(98, 24, 84, rama=False)
    f += esquio(108, 31, .7, noz=True)
    f += liña("M110 37 l0 8 M116 35 l0 8", "#e2574c", 1.6)
    x, y, al = 52, 95, 62
    cx, cy, e = cara_de(x, y, al)
    f += alma(x, y, al, man_e=(cx - 17, cy + 5), man_d=(cx + 17, cy + 5), braco=1.25, mira=(.6, -.8), ollos="grandes", boca="o")
    f += man((cx - 17, cy + 4), ALMA["pel"], 4) + man((cx + 17, cy + 4), ALMA["pel"], 4)
    f += breixo(136, 95, 60, man_e=(121, 46), man_d=(146, 72), braco=1.35, mira=(-1, -.8), ollos="risa", boca="aberta")
    f += dedo((121, 46), (118, 39), BREIXO["pel"], 3.6) + man((121, 46), BREIXO["pel"], 3.6)
    f += lua_icona(20, 95, 30, ollos="abertos", boca="aberta", cabeza=12) + golpes(20, 66, 6, "#e2574c", 3, -130, -50)
    return f


# ============================================================ 091 · Tito
RATO, RATO2 = "#c49a6c", "#f0dcc0"


def bufanda(x, y, voa=False):
    f = [ruta(f"M{x-17} {y-2} Q{x} {y+8} {x+17} {y-2} L{x+16} {y+6} Q{x} {y+15} {x-16} {y+6} Z", f="#d8342c", s=LIÑA, sw=1.6)]
    if voa:
        f.append(ruta(f"M{x-13} {y+6} C{x-30} {y+2} {x-36} {y+12} {x-52} {y+5} L{x-50} {y+15} C{x-36} {y+21} {x-28} {y+12} {x-12} {y+14} Z", f="#d8342c", s=LIÑA, sw=1.6))
    else:
        f.append(ruta(f"M{x+6} {y+8} L{x+15} {y+7} L{x+17} {y+27} L{x+8} {y+28} Z", f="#d8342c", s=LIÑA, sw=1.6))
    return f


def rato(x, chan_y, alto, ollos="abertos", boca="sorriso", mira=(0, 0), mans=None, pes=None, voa=False,
         roupa=None, mandil=None, lazo=None, cachecol=True):
    """Ratón de pie en (x, chan_y). mans y pes: puntos de la escena."""
    e = alto / 100.0

    def loc(p):
        return ((p[0] - x) / e, (p[1] - chan_y) / e)

    pes = [loc(p) for p in pes] if pes else [(-12, -3), (12, -3)]
    mans = [loc(p) for p in mans] if mans else [(-27, -20), (27, -20)]
    corpo = roupa or RATO
    f = [ruta("M10 -10 C36 -2 44 -20 36 -32", s=LIÑA, sw=5.6), ruta("M10 -10 C36 -2 44 -20 36 -32", s="#e8a7a0", sw=3.4)]
    for (px, py), l in zip(pes, (-1, 1)):
        f += tubo(f"M{l*8} -14 L{px} {py}", RATO, 7) + [elipse(px + l * 3, py + 1, 8, 4.4, f="#e8a7a0", s=LIÑA, sw=1.6)]
    f.append(elipse(0, -24, 17, 19, f=corpo, s=LIÑA, sw=1.8))
    if not roupa:
        f.append(elipse(0, -21, 9.5, 12, f=RATO2))
    if mandil:
        f.append(ruta("M-10 -30 L10 -30 L15 -8 Q0 -3 -15 -8 Z", f=mandil, s=LIÑA, sw=1.5))
    for (mx, my), l in zip(mans, (-1, 1)):
        f += tubo(f"M{l*13} -33 Q{(l*13+mx)/2+l*5} {(-33+my)/2+3} {mx} {my}", corpo, 6) + [elipse(mx, my, 4.6, 4.6, f="#e8a7a0", s=LIÑA, sw=1.5)]
    for l in (-1, 1):
        f += [elipse(l * 23, -84, 15, 15, f=RATO, s=LIÑA, sw=1.8), elipse(l * 23, -84, 9, 9, f="#f4a9b6")]
    f.append(elipse(0, -62, 25, 23, f=RATO, s=LIÑA, sw=1.8))
    f.append(elipse(0, -52, 13, 10, f=RATO2))
    cara = poner(_cara(23, ollos, boca, mira, RATO), e=1, dx=0, dy=-62)
    f += cara
    nx, ny = mira[0] * 5, -55.5 + mira[1] * 3
    f.append(elipse(nx, ny, 4, 3, f="#e5738a", s=LIÑA, sw=1.2))
    f += liña(f"M{nx-7} {ny+1} L{nx-23} {ny-2} M{nx-7} {ny+3} L{nx-22} {ny+5} M{nx+7} {ny+1} L{nx+23} {ny-2} M{nx+7} {ny+3} L{nx+22} {ny+5}", LIÑA, 1)
    if lazo:
        f += [poli([(-2, -85), (-13, -92), (-13, -78)], f=lazo, s=LIÑA, sw=1.3), poli([(-2, -85), (9, -92), (9, -78)], f=lazo, s=LIÑA, sw=1.3)]
    if cachecol:
        f += bufanda(0, -42, voa)
    return poner(f, e=e, dx=x, dy=chan_y)


def landra(x, y, t=1.0, xiro=0):
    f = [ruta("M-6 -2 C-7 8 -2 11 0 12 C2 11 7 8 6 -2 Z", f="#e0a54a", s=LIÑA, sw=1.3),
         ruta("M-7 -2 C-7 -9 7 -9 7 -2 Q0 1 -7 -2 Z", f="#7a4a24", s=LIÑA, sw=1.3), ruta("M0 -7 L1 -10", s=LIÑA, sw=1.4)]
    return xirar(f, xiro, x, y, t)


def noite(y=72, lua=(22, 16)):
    f = fondo("#33406e") + chao(y, "#3f5a46", "#2a3d30")
    for x, h, w in ((8, 66, 26), (44, 52, 20), (122, 58, 22), (152, 70, 28)):
        f += [rrect(x - 2.5, y - 12, 5, 14, 1, f="#221b33"), poli([(x - w / 2, y - 8), (x, y - h), (x + w / 2, y - 8)], f="#253055", s="#1c2444", sw=1.4)]
    if lua:
        f += redondo(lua[0], lua[1], 9, "#fff3b0", 1.4, "#e8d267")
    for x, yy in ((40, 8), (70, 18), (100, 7), (138, 14), (62, 34), (150, 34)):
        f.append(elipse(x, yy, 1, 1, f="#fff3b0"))
    return f


def tronco_caido(x, y):
    return [rrect(x - 22, y - 12, 40, 13, 6, f="#8a5a34", s=LIÑA, sw=1.6), elipse(x + 18, y - 5.5, 5, 6.5, f="#d9a96c", s=LIÑA, sw=1.5),
            elipse(x + 18, y - 5.5, 2, 3, s="#8a5a34", sw=1)]


def conto_091_s3_1():
    f = noite(72) + tronco_caido(130, 78)
    f += lua_icona(142, 70, 30, brazo_e=110, ollos="abertos", boca="aberta")
    f += golpes(134, 44, 6, "#fff3b0", 3, -180, -110)
    x, y, al = 58, 95, 66
    f += rato(x, y, al, mans=[(36, 85), (80, 85)], ollos="abertos", boca="sorriso", mira=(0, .5))
    # montón grande en los brazos, de la barbilla para abajo
    for dx, yy, g in ((-16, 90, -20), (-8, 91, 6), (0, 91, -6), (8, 91, 12), (16, 90, 24), (-13, 84, 12), (-4, 84, -10),
                      (5, 84, 8), (13, 84, -14), (-8, 78, -12), (0, 78, 4), (8, 78, 14)):
        f += landra(x + dx, yy, .85, g)
    f += man((38, 86), "#e8a7a0", 3.6) + man((78, 86), "#e8a7a0", 3.6)
    for xx, yy in ((20, 95), (32, 96), (94, 96)):
        f += landra(xx, yy - 5, .65, 70)
    return f


def pedra(x, y):
    return [ruta(f"M{x-17} {y} C{x-17} {y-14} {x-6} {y-19} {x+3} {y-17} C{x+15} {y-15} {x+19} {y-6} {x+17} {y} Z", f="#a9aebd", s=LIÑA, sw=1.6),
            ruta(f"M{x-9} {y-11} q4 -4 9 -3", s="#ffffff99", sw=1.6)]


def conto_091_s3_2():
    f = noite(60, (80, 14))
    f += [elipse(132, 84, 23, 8, f="#86c4e0", s="#4f90b0", sw=1.6), elipse(128, 83, 9, 2.4, s="#ffffffaa", sw=1.2)]
    f += pedra(24, 82)
    d = "M30 86 C40 104 130 104 136 86 C146 60 100 46 70 52 C40 56 16 58 26 66"
    f.append(ruta(d, s="#fff3b0", sw=1.3))
    f += [poli([(27, 70), (21.5, 61.5), (30.5, 63)], f="#fff3b0")]
    f += rato(80, 90, 56, ollos="grandes", boca="o", mira=(-1, 0), mans=[(60, 58), (101, 62)], pes=[(62, 86), (97, 82)], voa=True)
    f += landra(106, 44, .8, 50) + landra(54, 38, .8, -60) + landra(96, 30, .7, 120)
    f += golpes(80, 56, 27, "#e2574c", 3, -140, -110) + golpes(80, 56, 27, "#e2574c", 3, -70, -40)
    return f


def ra(x, y):
    f = [elipse(x, y + 7, 14, 3.4, f="#6aa84f", s=LIÑA, sw=1.2), elipse(x, y, 8, 6.4, f="#7cc142", s=LIÑA, sw=1.4)]
    for l in (-1, 1):
        f += redondo(x + l * 4.4, y - 6, 3.2, "#7cc142", 1.2) + [elipse(x + l * 4.4, y - 6, 1.3, 1.6, f=NEGRO),
                                                                elipse(x + l * 7, y + 5, 3.4, 1.8, f="#7cc142", s=LIÑA, sw=1)]
    return f + liña(f"M{x-4} {y+1} Q{x} {y+4} {x+4} {y+1}", LIÑA, 1)


def ondas(x, y, n=3, cor="#fff3b0", esq=True, r0=6, dr=7, sw=2):
    f = []
    s = -1 if esq else 1
    for k in range(n):
        r = r0 + k * dr
        f += liña(f"M{x+s*r*.7} {y-r} Q{x+s*r*1.5} {y} {x+s*r*.7} {y+r}", cor, sw)
    return f


def conto_091_s3_3():
    f = noite(72)
    x, y, al = 66, 95, 68
    orella = (x + 21 * .68, y - 78 * .68)
    f += rato(x, y, al, mans=[(x - 6, y - 26), (orella[0] + 9, orella[1] + 5)], ollos="abertos", boca="recta", mira=(1, -.3))
    f += man((x - 6, y - 26), "#e8a7a0", 3.6) + man((orella[0] + 8, orella[1] + 4), "#e8a7a0", 3.8)
    f += ra(24, 84) + liña("M10 66 q4 -4 8 0 M8 60 q6 -6 12 0", "#fff3b0", 1.4)
    f += ondas(152, 44, 4, r0=7, dr=8)
    f += folla(112, 88, .6, 40, "#6aa84f") + folla(126, 94, .6, 200, "#6aa84f")
    return f


def bufo(x, y, t=1.0, canta=False):
    c, c2 = "#8f6236", "#e3bd8a"
    f = [poli([(-11, -14), (-13, -25), (-3, -18)], f=c, s=LIÑA, sw=1.3), poli([(11, -14), (13, -25), (3, -18)], f=c, s=LIÑA, sw=1.3),
         elipse(0, -2, 14, 18, f=c, s=LIÑA, sw=1.6), elipse(0, 5, 8.5, 10, f=c2),
         elipse(-12, 1, 4, 10, f="#7a4f2a", s=LIÑA, sw=1.2), elipse(12, 1, 4, 10, f="#7a4f2a", s=LIÑA, sw=1.2)]
    for l in (-1, 1):
        f += redondo(l * 5.6, -9, 5.6, "#fdfbef", 1.2) + [elipse(l * 5.6, -9, 2.6, 2.9, f=NEGRO), elipse(l * 5.6 + .8, -10, .8, .8, f=BRANCO)]
    f += [poli([(-2.6, -4), (2.6, -4), (0, 2 if canta else 0)], f=LARANXA, s=LIÑA, sw=.9)]
    f += [elipse(-5, 16, 3, 2, f=LARANXA, s=LIÑA, sw=.9), elipse(5, 16, 3, 2, f=LARANXA, s=LIÑA, sw=.9)]
    return poner(f, e=t, dx=x, dy=y)


def porta(x, chan_y, r, luz=False, aberta=False):
    cy = chan_y - r
    f = [elipse(x, cy, r + 2.4, r + 2.4, f="#d8342c", s=LIÑA, sw=1.6)]
    if aberta:
        f += [elipse(x, cy, r, r, f="#ffdf8a", s=LIÑA, sw=1.4)]
    elif luz:
        f += [elipse(x, cy, r, r, f="#ffd23f", s=LIÑA, sw=1.4), ruta(f"M{x} {cy-r} L{x} {cy+r} M{x-r} {cy} L{x+r} {cy}", s="#d8342c", sw=1.8)]
    else:
        f += [elipse(x, cy, r, r, f="#c0302a", s=LIÑA, sw=1.4), elipse(x + r * .45, cy, 1.4, 1.4, f="#ffd23f")]
    return f


def arbore_casa(x, chan_y, w, h):
    f = [ruta(f"M{x-w/2} {chan_y-h} L{x+w/2} {chan_y-h} L{x+w/2+2} {chan_y-14} Q{x+w/2+4} {chan_y-3} {x+w/2+12} {chan_y} "
              f"L{x-w/2-12} {chan_y} Q{x-w/2-4} {chan_y-3} {x-w/2-2} {chan_y-14} Z", f="#6b4a30", s=LIÑA, sw=1.8)]
    return f


def conto_091_s3_4():
    f = noite(72, (148, 14))
    mini = arbore_casa(74, 45, 15, 34) + tubo("M76 22 Q88 24 100 21", "#6b4a30", 3.6) + bufo(91, 13, .6) + porta(74, 45, 6)
    f += pensa(82, 25, 33, 24, (52, 44), mini)
    x, y, al = 36, 96, 64
    f += rato(x, y, al, ollos="grandes", boca="o", mira=(.6, -.6), mans=[(18, 78), (54, 78)])
    f += ondas(154, 54, 3)
    return f


def conto_091_s3_5():
    f = noite(72, (18, 14))
    f.append(ruta("M0 100 C30 88 80 96 118 78 L140 78 C110 100 50 100 36 100 Z", f="#a89068"))
    f += arbore_casa(134, 82, 30, 90) + tubo("M122 34 Q106 36 88 32", "#6b4a30", 5)
    f += porta(134, 81, 11, luz=True) + bufo(98, 19, .85, canta=True)
    f += ondas(80, 24, 3, r0=6, dr=7, sw=2.4)
    for x, y in ((14, 97), (24, 93), (82, 91), (94, 87), (106, 84)):
        f += [elipse(x, y, 2.2, 1.4, f="#6b5236")] + [elipse(x + k, y - 2.2, .7, .7, f="#6b5236") for k in (-1.6, 0, 1.6)]
    f += rato(52, 93, 52, ollos="risa", boca="aberta", mira=(1, -.6), mans=[(38, 72), (72, 56)], pes=[(42, 91), (64, 88)], voa=True)
    f += vento(4, 38, 2, 18)
    return f


def conto_091_s3_6():
    f = noite(72, None) + arbore_casa(52, 96, 88, 100)
    f += porta(52, 91, 34, aberta=True)
    f += rato(38, 88, 50, roupa="#6aa0d8", mandil=BRANCO, lazo="#ee7fae", cachecol=False, ollos="pechados", boca="sorriso",
              mans=[(20, 76), (60, 70)])
    f += rato(61, 88, 38, ollos="risa", boca="aberta", mans=[(50, 72), (72, 76)])
    f += redondo(55, 69, 3.4, "#e8a7a0", 1.4)
    f += [elipse(20, 95, 16, 4, f=BRANCO, s=LIÑA, sw=1.3)]
    for dx in (-8, 0, 8):
        f += castaña_formas(20 + dx, 91, .45)
    f += liña("M16 83 q-2 -3 0 -5 M25 83 q-2 -3 0 -5", "#ffffff", 1.4)
    f += lua_icona(97, 100, 64, pose="durmida", ollos="abertos", boca="sorriso")
    return f


# ============================================================ 092 · Uxío
def cociña(y=66):
    f = fondo("#e9f3ee")
    f += [ruta(f"M0 {yy} L160 {yy}", s="#c4dbd1", sw=.9) for yy in range(12, 66, 12)]
    f += [ruta(f"M{x} 0 L{x} {y}", s="#c4dbd1", sw=.9) for x in range(12, 160, 14)]
    return f + chao(y + 14, "#d9a56b", "#a8703c")


def estante(x, y):
    f = [rrect(x, y, 36, 3, 1, f="#a8703c", s=LIÑA, sw=1)]
    for dx, c in ((3, "#d8342c"), (14, "#3c8dd9"), (25, "#f2b92c")):
        f += [rrect(x + dx, y - 9, 8, 9, 2, f=c, s=LIÑA, sw=1.1), rrect(x + dx - 1, y - 11, 10, 3, 1, f=c, s=LIÑA, sw=1)]
    return f


def mesa_c(x0=4, x1=156, y=72):
    return [rrect(x0 + 6, y + 4, 5, 100 - y - 6, 1, f="#a8652c", s=LIÑA, sw=1.3), rrect(x1 - 11, y + 4, 5, 100 - y - 6, 1, f="#a8652c", s=LIÑA, sw=1.3),
            rrect(x0, y, x1 - x0, 7, 2, f="#b9773f", s=LIÑA, sw=1.7)]


def ola(x, y, w=30, h=20, vapor=False):
    f = [rrect(x - w / 2 - 4, y - h + 4, 6, 4, 2, f="#4b5563", s=LIÑA, sw=1.2), rrect(x + w / 2 - 2, y - h + 4, 6, 4, 2, f="#4b5563", s=LIÑA, sw=1.2),
         rrect(x - w / 2, y - h, w, h, 4, f="#5f7d95", s=LIÑA, sw=1.8), elipse(x, y - h, w / 2, 3.4, f="#33424f", s=LIÑA, sw=1.5),
         ruta(f"M{x-w/2+4} {y-h+7} l0 {h-12}", s="#ffffff66", sw=2)]
    if vapor:
        for dx in (-7, 2, 11):
            f += liña(f"M{x+dx} {y-h-5} q-3 -4 0 -7 q3 -3 0 -7", "#8fa8b8", 1.8)
    return f


def cunca(x, y, cor="#3c8dd9", dentro="#d9e06a"):
    return [elipse(x, y - 7, 11, 2.8, f=dentro, s=LIÑA, sw=1.3),
            ruta(f"M{x-11} {y-7} Q{x-9} {y+1} {x} {y+1} Q{x+9} {y+1} {x+11} {y-7} Q{x} {y-3} {x-11} {y-7} Z", f=cor, s=LIÑA, sw=1.4)]


def prato_c(x, y, w=16):
    return [elipse(x, y - 2, w, 4, f=BRANCO, s=LIÑA, sw=1.4), elipse(x, y - 2.4, w * .65, 2.4, s="#b9c4d0", sw=1)]


def pure(x, y, t=1.0):
    f = [ruta("M-13 0 C-13 -6 -8 -5 -7 -9 C-6 -14 -2 -10 0 -17 C2 -11 7 -13 7 -9 C8 -5 13 -6 13 0 Z", f="#ffe27a", s=LIÑA, sw=1.4),
         ruta("M-7 -3 Q-4 -6 0 -5 M1 -10 Q3 -8 5 -8", s="#e0b83a", sw=1.2)]
    return poner(f, e=t, dx=x, dy=y)


def pataca(x, y, t=1.0):
    f = [ruta("M-11 -2 C-11 -10 -2 -11 5 -9 C13 -7 14 3 8 7 C2 11 -12 8 -11 -2 Z", f="#d9a96c", s=LIÑA, sw=1.5),
         elipse(-4, -3, 1, .8, f="#8a5a34"), elipse(4, 2, 1, .8, f="#8a5a34"), elipse(5, -4, .8, .7, f="#8a5a34")]
    return poner(f, e=t, dx=x, dy=y)


def culler(a, b, cor="#d9dee5"):
    return tubo(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", cor, 1.6) + [elipse(b[0], b[1], 3.6, 2.8, f=cor, s=LIÑA, sw=1.1)]


def garfo(a, b):
    """Del mango (a) a los dientes, que acaban en b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    m = (b[0] - ux * 7, b[1] - uy * 7)
    f = tubo(f"M{a[0]} {a[1]} L{m[0]:.1f} {m[1]:.1f}", "#d9dee5", 2)
    for k in (-3, 0, 3):
        f += tubo(f"M{m[0]:.1f} {m[1]:.1f} L{m[0]+nx*k:.1f} {m[1]+ny*k:.1f} L{b[0]+nx*k:.1f} {b[1]+ny*k:.1f}", "#d9dee5", 1.1)
    return f


def cara_aboa(x, chan_y, alto, inclina=0, cab=(0, 0)):
    e = alto / 130.0
    return x + inclina + cab[0], chan_y - 112 * e + cab[1], e


def aboa(x, chan_y=98, alto=84, **kw):
    return neno(ABOA, x, chan_y, alto, **kw)


def uxio(x, chan_y=96, alto=60, **kw):
    return neno(UXIO, x, chan_y, alto, **kw)


def conto_092_s4_1():
    f = cociña() + estante(62, 20)
    x = 40
    cx, cy, e = cara_aboa(x, 98, 84)
    boca = (cx + 3, cy + 7.5)
    f += aboa(x, man_d=(60, 46), man_e=(28, 66), ollos="risa", boca="o", braco=1.1)
    f += uxio(124, 94, 62, mira=(1, .2), cabeza=(3, 0), ollos="enfadado", boca="triste", man_e=(108, 66), man_d=(120, 67), braco=1.15)
    f += mesa_c() + ola(80, 72, 28, 20) + cunca(36, 72) + prato_c(104, 72, 13)
    f += [elipse(104, 69, 7, 2.4, f="#d9e06a")]
    f += culler((60, 46), boca) + man((60, 46), ABOA["pel"], 3.8)
    f += man((108, 68), UXIO["pel"], 3.8) + man((119, 69), UXIO["pel"], 3.8)
    f += liña("M92 64 l-6 0 M93 60 l-5 -2", "#e2574c", 1.6)
    f += corazon(62, 26, 5)
    return f


def berza(x, y):
    f = [elipse(x - 6, y - 4, 8, 7, f="#57a84a", s=LIÑA, sw=1.4), elipse(x + 6, y - 4, 8, 7, f="#4e9b42", s=LIÑA, sw=1.4),
         elipse(x, y - 7, 8, 8, f="#6ab85a", s=LIÑA, sw=1.4)]
    return f + liña(f"M{x} {y-13} L{x} {y-2} M{x} {y-7} l-4 -3 M{x} {y-7} l4 -3", "#2c6a2f", 1)


def mandil_longo(x, chan_y, alto):
    e = alto / 92.0
    y0 = chan_y - 46 * e
    return [ruta(f"M{x-7*e} {y0} L{x+7*e} {y0} L{x+9*e} {y0+14*e} L{x+19*e} {chan_y+3} Q{x} {chan_y+7} {x-19*e} {chan_y+3} L{x-9*e} {y0+14*e} Z", f=BRANCO, s=LIÑA, sw=1.6),
            ruta(f"M{x-7*e} {y0} L{x-3*e} {y0-6*e} M{x+7*e} {y0} L{x+3*e} {y0-6*e} M{x-9*e} {y0+14*e} L{x+9*e} {y0+14*e}", s="#b9c4d0", sw=1.4)]


def conto_092_s4_2():
    f = cociña() + estante(8, 18)
    f += aboa(128, man_e=(107, 66), man_d=(140, 66), mira=(-1, .3), boca="sorriso", braco=1.1)
    # la banqueta, y él de pie encima
    f += [rrect(36, 82, 36, 6, 2, f="#b9773f", s=LIÑA, sw=1.6), rrect(40, 88, 4, 11, 1, f="#a8652c", s=LIÑA, sw=1.2), rrect(64, 88, 4, 11, 1, f="#a8652c", s=LIÑA, sw=1.2)]
    x, y, al = 54, 80, 60
    f += uxio(x, y, al, man_d=(82, 38), man_e=(40, 56), braco=1.2, mira=(1, .6), boca="aberta", ollos="risa")
    f += mandil_longo(x, y, al)
    f += mesa_c(74, 156, 72) + ola(94, 72, 32, 24) + berza(146, 72)
    f += man((107, 62), ABOA["pel"], 3.6)
    f += man((82, 38), UXIO["pel"], 3.8) + pataca(94, 34, 1.15)
    f += liña("M88 22 l0 -7 M97 21 l2 -7", "#8a8fa8", 1.8)
    for xx, yy in ((78, 44), (112, 42), (82, 34), (108, 32)):
        f.append(ruta(f"M{xx} {yy} q-3 5 0 6.4 q3 -1.4 0 -6.4 Z", f="#86c4e0", s="#4f90b0", sw=1))
    return f


def conto_092_s4_3():
    f = cociña() + estante(66, 16)
    # el fogón, detrás y lejos de él
    f += [rrect(122, 58, 36, 40, 2, f="#d9dee5", s=LIÑA, sw=1.6), rrect(127, 70, 26, 18, 2, f="#4b5563", s=LIÑA, sw=1.2),
          ruta("M130 58 q3 -6 6 0 q3 -6 6 0 q3 -6 6 0", s=LARANXA, sw=2)]
    f += ola(140, 54, 28, 20, vapor=True)
    f += aboa(106, 96, 78, man_e=(94, 66), man_d=(119, 48), mira=(-1, .2), boca="sorriso")
    x, y, al = 58, 97, 66
    cx, cy, e = cara_de(x, y, al)
    f += uxio(x, y, al, ollos="pechados", boca="aberta", man_d=(78, 64), man_e=(44, 72))
    f += [ruta(f"M{cx-4} {cy+8} Q{cx-5} {cy+17} {cx} {cy+17} Q{cx+5} {cy+17} {cx+4} {cy+8} Z", f="#f27c8d", s=LIÑA, sw=1.3), ruta(f"M{cx} {cy+10} L{cx} {cy+14}", s="#b9455a", sw=1)]
    f += mesa_c(34, 100, 74) + cunca(86, 74) + culler((78, 64), (86, 55)) + man((78, 64), UXIO["pel"], 3.8)
    f += golpes(cx, cy, 20, "#3f8a4a", 3, 160, 200)
    f += cadeira_madeira(18, 97, 26, 40)
    f += lua_icona(18, 76, 34, brazo_d=160, ollos="pechados")
    return f


def conto_092_s4_4():
    f = cociña() + estante(8, 18)
    x = 128
    cx, cy, e = cara_aboa(x, 98, 82, inclina=-6, cab=(-3, 4))
    f += aboa(x, 98, 82, inclina=-6, cabeza=(-3, 4), mira=(-1, .9), ollos="grandes", boca="o", man_e=(112, 70), man_d=(136, 70))
    ux = 48
    f += uxio(ux, 95, 66, man_d=(70, 50), man_e=(32, 68), braco=1.15, mira=(1, .8), ollos="grandes", boca="aberta")
    f += mesa_c(4, 156, 72) + prato_c(86, 72, 24) + pure(88, 70, 1.35)
    f += garfo((69, 49), (85, 62)) + man((70, 50), UXIO["pel"], 4)
    for a, b in ((62, 60), (110, 58), (106, 49), (67, 66)):
        f += redondo(a, b, 2, "#ffe27a", 1)
    f += golpes(88, 66, 26, "#e0a02a", 3, -50, -15)
    return f


def conto_092_s4_5():
    f = cociña()
    x = 30
    cx, cy, e = cara_aboa(x, 98, 82)
    boca = (cx + 5, cy + 7)
    f += aboa(x, 98, 82, man_d=(53, 48), man_e=(20, 68), mira=(1, .2), ollos="risa", boca="o")
    ux = 128
    ux_, uy, ue = cara_de(ux, 95, 66)
    f += uxio(ux, 95, 66, man_e=(104, 66), man_d=(144, 70), mira=(-1, .2), ollos="risa", boca="aberta", braco=1.15)
    f += mesa_c(4, 156, 72) + ola(80, 72, 26, 18, vapor=True) + cunca(40, 72) + prato_c(108, 72, 15) + pure(110, 70, .8)
    f += culler((53, 48), boca) + man((53, 48), ABOA["pel"], 3.8)
    f += culler((104, 66), (ux_ - 8, uy + 12)) + pure(ux_ - 8, uy + 12, .22) + man((104, 66), UXIO["pel"], 3.8)
    f += corazon(66, 22, 5) + corazon(92, 16, 6) + corazon(80, 34, 4)
    return f


def conto_092_s4_6():
    f = cociña() + estante(120, 18)
    x = 72
    cx, cy, e = cara_aboa(x, 98, 84, inclina=3)
    f += aboa(x, inclina=3, man_d=(91, 56), man_e=(58, 66), braco=1.05, mira=(0, 0), ollos="grandes", boca="o")
    f += uxio(136, 94, 60, man_e=(122, 66), man_d=(148, 70), mira=(-1, -.4), ollos="risa", boca="aberta")
    f += [rrect(41, 60, 4, 38, 1, f="#a8652c", s=LIÑA, sw=1.2), rrect(60, 60, 4, 38, 1, f="#a8652c", s=LIÑA, sw=1.2),
          rrect(37, 59, 31, 5, 2, f="#b9773f", s=LIÑA, sw=1.6)]
    f += mesa_c(46, 156, 72) + ola(112, 72, 18, 13) + prato_c(82, 72, 17) + pure(82, 70, .85)
    f += garfo((91, 55), (84, 66)) + man((91, 56), ABOA["pel"], 4)
    f += golpes(84, 68, 16, "#e2574c", 3, 150, 200) + golpes(84, 68, 16, "#e2574c", 3, -20, 30)
    nariz = (cx, cy + 5)
    f += lua_icona(51, 61, 40, cabeza=16, ollos="contentos")
    f += tubo(f"M55.5 38.5 Q64 37 {nariz[0]-2.4} {nariz[1]+1}", "#f27c8d", 2.6)
    f += [elipse(nariz[0] + .4, nariz[1], 3.2, 2.5, f="#ffe27a", s=LIÑA, sw=1.1)]
    return f


# ============================================================ piezas de 093 a 096
def cara_adulta(x, chan_y, alto, inclina=0, cab=(0, 0), sentada=False):
    e = alto / 130.0
    return x + inclina + cab[0], chan_y - (68 if sentada else 112) * e + cab[1], e


def xira(formas, graos, cx, cy):
    """Gira 90 o -90 grados alrededor de (cx, cy) un grupo de elipses, polígonos y rutas absolutas."""
    k = 1 if graos > 0 else -1

    def q(a, b):
        return (round(cx - k * (b - cy), 2), round(cy + k * (a - cx), 2))

    fora = []
    for g in poner(formas):
        g = dict(g)
        if g["t"] == "elipse":
            g["cx"], g["cy"] = q(g["cx"], g["cy"])
            g["rx"], g["ry"] = g["ry"], g["rx"]
        elif g["t"] == "poli":
            g["p"] = [list(q(a, b)) for a, b in g["p"]]
        else:
            pezas, par = [], []
            for tok in g["d"].split():
                if tok.isalpha():
                    pezas.append(tok)
                    continue
                par.append(float(tok))
                if len(par) == 2:
                    pezas += [str(v) for v in q(*par)]
                    par = []
            g["d"] = " ".join(pezas)
        fora.append(g)
    return fora


def bochechas(cx, cy, e, r=20):
    """Los carrillos hinchados de quien sopla."""
    return [elipse(cx + l * r * .52 * e, cy + r * .42 * e, r * .24 * e, r * .2 * e, f="#f08a8a") for l in (-1, 1)]


# ------------------------------------------------------------ 093 · Pedro
PEDRO = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6b3f1c", roupa="#2f6fc4", abrigo=True, pantalon="#4b5563", botas="#23232b")
AVOA93 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#e0dcd6", roupa="#8a5a34", abrigo=True, pantalon="#5b6270",
              botas="#3b2a20", bufanda="#f2c230")
VERDE_LUVA = "#3f9a4e"
SOMBRA_NEVE = "#b9cdea"


def gorro_la(x, chan_y, al, inclina=0, cab=(0, 0), sentada=False):
    cx, cy, e = cara_de(x, chan_y, al, inclina, cab, sentada)
    r = 20 * e
    return [ruta(f"M{cx-r*1.02} {cy-r*.48} C{cx-r*1.05} {cy-r*1.6} {cx+r*1.05} {cy-r*1.6} {cx+r*1.02} {cy-r*.48} Z", f="#d8342c", s=LIÑA, sw=1.5),
            rrect(cx - r * 1.08, cy - r * .74, r * 2.16, r * .32, 2, f="#b52a23", s=LIÑA, sw=1.3)] + redondo(cx, cy - r * 1.42, r * .26, BRANCO, 1.2)


def pedro(x, chan_y, alto=60, **kw):
    f = neno(PEDRO, x, chan_y, alto, **kw) + gorro_la(x, chan_y, alto, kw.get("inclina", 0), kw.get("cabeza", (0, 0)))
    return f


def luva(p, r=4):
    return man(p, VERDE_LUVA, r)


def neve(y=70, casa=True):
    f = fondo("#d6e6f5")
    if casa:
        f += [rrect(122, 28, 40, y - 28, 1, f="#e8c9a0", s=LIÑA, sw=1.5), poli([(116, 30), (142, 8), (166, 30)], f="#c8645c", s=LIÑA, sw=1.5),
              ruta("M116 30 L142 8 L166 30 L160 30 L142 15 L122 30 Z", f=BRANCO, s=LIÑA, sw=1.2), rrect(134, 42, 16, 14, 1, f="#bfe6f5", s="#a8703c", sw=2)]
    f += [rrect(0, y, 160, 100 - y, 0, f="#fbfdff"), ruta(f"M0 {y} Q40 {y-4} 80 {y} Q120 {y+3} 160 {y-1}", s="#b9cdea", sw=2)]
    for xx, yy in ((14, 14), (38, 30), (62, 9), (90, 22), (108, 44), (8, 48)):
        f.append(elipse(xx, yy, 1.3, 1.3, f=BRANCO))
    return f


def cenoria(x, y, cara=-1, t=1.0):
    return [poli([(x, y - 3.2 * t), (x + cara * 15 * t, y + .6 * t), (x, y + 3.2 * t)], f=LARANXA, s=LIÑA, sw=1.2),
            ruta(f"M{x+cara*4*t} {y-1.6*t} l0 2", s="#b9601a", sw=1), ruta(f"M{x+cara*8*t} {y-.6*t} L{x+cara*8*t} {y+1*t}", s="#b9601a", sw=1)]


def cabeza_neve(x, y, r=13, cara=-1, nariz=True):
    f = redondo(x, y, r, BRANCO, 1.6, "#7f9bc4") + redondo(x - r * .3 + cara * 1.5, y - r * .25, 1.9, "#23232b", 0) + redondo(x + r * .34 + cara * 1.5, y - r * .25, 1.9, "#23232b", 0)
    for k in (-1, 0, 1):
        f += redondo(x + k * 3.6, y + r * .55 - k * k * 1.4, 1, "#23232b", 0)
    return f + (cenoria(x + cara * 1.5, y + r * .08, cara, r / 13) if nariz else [])


def boneco(x, chan_y, t=1.0, cabeza=True, cara=-1, nariz=True):
    f = redondo(x, chan_y - 22 * t, 22 * t, BRANCO, 1.6, "#7f9bc4")
    f += tubo(f"M{x-19*t} {chan_y-32*t} L{x-34*t} {chan_y-42*t}", "#8a5a34", 2.2) + tubo(f"M{x+19*t} {chan_y-32*t} L{x+34*t} {chan_y-42*t}", "#8a5a34", 2.2)
    for yy in (30, 20, 11):
        f += redondo(x, chan_y - yy * t, 1.8 * t, "#23232b", 0)
    if cabeza:
        f += cabeza_neve(x, chan_y - 53 * t, 13.5 * t, cara, nariz)
    return f


def pinga(x, y, t=1.0):
    return poner([ruta("M0 -6 C3 -1 5 2 4 4 C3 7 -3 7 -4 4 C-5 2 -3 -1 0 -6 Z", f="#86c4e0", s="#3f7fa0", sw=1.2)], e=t, dx=x, dy=y)


def sombra_casa(pts):
    return [poli(pts, f=SOMBRA_NEVE, s="#9db6dc", sw=1)]


def mancha_sol(x, y, rx, ry):
    return [elipse(x, y, rx, ry, f="#ffe27a", s="#f2c230", sw=1.4)]


def conto_093_s1_1():
    f = neve() + sol(20, 42, 9)
    f += boneco(100, 94, 1.0, nariz=False)
    f += pedro(48, 96, 62, man_d=(76, 44), braco=1.55, man_e=(32, 70), mira=(1, -.6), boca="aberta")
    f += cenoria(98.5, 42, -1, 1.25) + luva((79, 43)) + luva((32, 70))
    f += lua_icona(140, 95, 32, ollos="abertos", cabeza=-14)
    return f


def sol(x, y, r=8):
    return golpes(x, y, r + 2, "#f2a51c", 10, 0, 324) + redondo(x, y, r, "#ffd23f", 1.4, "#f2a51c")


def conto_093_s1_2():
    f = neve() + sombra_casa([(122, 70), (160, 70), (160, 96), (108, 96)]) + sol(22, 18, 12)
    f += boneco(100, 94, 1.05)
    f += pedro(46, 96, 62, man_d=(75, 68), braco=1.3, man_e=(20, 58), mira=(1, -.5), ollos="grandes", boca="o")
    f += dedo((75, 68), (83, 69), VERDE_LUVA, 3.4) + luva((75, 68)) + luva((20, 58))
    f += golpes(20, 58, 7, "#3f7fa0", 5, 100, 260)
    f += pinga(85, 51, 1.15)
    f += liña("M80 45 l-3 -3 M79 50 l-5 0", "#3f7fa0", 1.4)
    return f


def conto_093_s1_3():
    f = neve() + sombra_casa([(122, 70), (160, 70), (160, 96), (130, 96)])
    f += sol(14, 12, 9) + mancha_sol(52, 88, 40, 10)
    f += xira(lua_icona(52, 100, 44, brazo_e=130, brazo_d=-130, ollos="contentos", boca="aberta"), -90, 52, 82)
    x, y, al = 106, 95, 58
    cx, cy, e = cara_de(x, y, al)
    f += pedro(x, y, al, man_e=(cx - 4, cy + 16 * e), man_d=(x + 12, 74), mira=(-1, .7), boca="recta", ollos="pensa")
    f += dedo((cx - 4, cy + 15 * e), (cx - 2, cy + 11 * e), VERDE_LUVA, 3) + luva((cx - 4, cy + 16 * e)) + luva((x + 12, 74))
    f += boneco(146, 93, .6)
    return f


def conto_093_s1_4():
    f = neve() + mancha_sol(30, 88, 24, 8) + sombra_casa([(122, 70), (160, 70), (160, 98), (96, 98)]) + sol(16, 14, 10)
    f += boneco(106, 74, .6)
    x, y, al = 74, 92, 64
    f += sentado(PEDRO, x, y, al, man_e=(44, 82), man_d=(106, 82), braco=1.6, mira=(-1, .7), boca="aberta") + gorro_la_s(x, y, al)
    for bx in (32, 120):
        f += redondo(bx, 82, 10, BRANCO, 1.6, "#7f9bc4")
    f += luva((43, 82), 4.6) + luva((107, 82), 4.6)
    f += frecha("M30 48 L31 64", [(31.4, 70), (27.6, 63), (34.6, 62.6)], "#e2574c", 2.4)
    f += frecha("M122 48 L121 64", [(120.6, 70), (117.4, 62.6), (124.4, 63)], "#e2574c", 2.4)
    return f


def gorro_la_s(x, chan_y, al):
    return gorro_la(x, chan_y, al, sentada=True)


def conto_093_s1_5():
    f = neve() + mancha_sol(34, 89, 28, 9) + sombra_casa([(122, 70), (160, 70), (160, 98), (96, 98)]) + sol(14, 12, 9)
    f += [elipse(34, 90, 19, 5.4, f="#86c4e0", s="#3f7fa0", sw=1.3), elipse(28, 89, 7, 1.6, s="#ffffffcc", sw=1.2)]
    f += redondo(130, 84, 11, BRANCO, 1.6, "#7f9bc4")
    x, y, al = 80, 86, 60
    f += pedro(x, y, al, man_e=(56, 72), man_d=(104, 56), braco=1.3, pe_e=(68, 80), pe_d=(94, 78), ollos="risa", boca="aberta")
    f += luva((56, 72)) + dedo((104, 56), (112, 64), VERDE_LUVA, 3.4) + luva((104, 56))
    f += [ruta("M48 70 Q50 63 58 65 Q64 68 62 76 L50 77 Z", f="#e0a54a", s=LIÑA, sw=1.4)] + luva((56, 75), 3.4)
    f += [elipse(80, 94, 13, 2.8, f=SOMBRA_NEVE)] + golpes(80, 88, 14, "#7f9bc4", 3, 20, 70) + golpes(80, 88, 14, "#7f9bc4", 3, 110, 160)
    return f


def conto_093_s1_6():
    f = neve() + sombra_casa([(116, 70), (160, 70), (160, 99), (100, 99)]) + sol(16, 14, 10)
    x = 36
    f += neno(AVOA93, x, 97, 82, man_e=(54, 56), man_d=(78, 55), braco=1.15, mira=(1, .2), ollos="pechados", boca="o", inclina=3)
    f += cabeza_neve(66, 54, 12.5, 1)
    f += man((55, 60), "#8a5a34", 4) + man((77, 60), "#8a5a34", 4)
    f += liña("M72 40 l4 -5 l2 4 l4 -5 M52 40 l-4 -5 l-2 4 l-4 -5", "#3f7fa0", 1.3)
    f += boneco(132, 95, .78, cabeza=False)
    f += pedro(94, 97, 60, man_e=(115, 66), man_d=(116, 74), inclina=7, mira=(-1, -.4), ollos="risa", boca="aberta")
    f += luva((115, 66)) + luva((116, 75))
    f += liña("M72 78 l-9 0 M74 85 l-9 0", "#8a8fa8", 1.8)
    return f


# ------------------------------------------------------------ 094 · Lía
LIA = dict(pel="#f7c9a4", pelo="trenza", cor_pelo="#f2c94c", roupa="#d8342c", pantalon="#8a8fa0", zapatos="#7a4a24", lazo="#3c8dd9")
AVOO94 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#eeeae4", roupa="#f7f3e3", chaleco="#3f8a4a", pantalon="#5b6270", zapatos="#5a3a2a")
AVOA94 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#f4f2ee", roupa="#9a5f9e", vestido=True, lentes=True, zapatos="#ee8fb0")
OURO, VERMELLO_P, VERDE_P, AZUL_F = "#ffc928", "#d8342c", "#3f9a5e", "#2f8fe0"


def salon(y=68):
    f = fondo("#f6e3c8") + chao(y, "#c9975f", "#8f6236")
    f += [ruta(f"M{x} 0 L{x} {y}", s="#eed3ae", sw=3) for x in range(10, 160, 20)]
    return f


def abeto(x, chan_y, t=1.0):
    f = [rrect(-4, -10, 8, 10, 1, f="#8a5a34", s=LIÑA, sw=1.4)]
    for y0, w in ((-8, 24), (-24, 20), (-40, 15)):
        f.append(poli([(-w, y0), (0, y0 - 26), (w, y0)], f="#2f7a46", s=LIÑA, sw=1.5))
    for dx, dy, c in ((-10, -14, "#d8342c"), (8, -18, "#ffd23f"), (-4, -32, "#3c8dd9"), (9, -30, "#d8342c"), (0, -48, "#ffd23f"), (12, -11, "#3c8dd9")):
        f.append(elipse(dx, dy, 2.6, 2.6, f=c, s=LIÑA, sw=.9))
    return poner(f, e=t, dx=x, dy=chan_y)


def estrela_ouro(x, y, r=16):
    return [poli([(round(x + math.cos(math.radians(-90 + 36 * k)) * (r if k % 2 == 0 else r * .46), 1),
                   round(y + math.sin(math.radians(-90 + 36 * k)) * (r if k % 2 == 0 else r * .46), 1)) for k in range(10)], f=OURO, s=LIÑA, sw=1.6),
            ruta(f"M{x} {y-r*.62} L{x} {y-r*.2}", s="#fff3b0", sw=1.8)]


def tesoiras(x, y, xiro=0, t=1.0):
    f = [ruta("M-2 0 L12 -6 L13 -3 L0 2 Z", f="#d9dee5", s=LIÑA, sw=1), ruta("M-2 0 L12 6 L13 3 L0 -2 Z", f="#d9dee5", s=LIÑA, sw=1),
         ruta("M-1 -1 C-5 -10 -14 -8 -11 -3 C-8 0 -4 0 -1 -1 Z", s="#d8342c", sw=2.6), ruta("M-1 1 C-5 10 -14 8 -11 3 C-8 0 -4 0 -1 1 Z", s="#d8342c", sw=2.6)]
    return xirar(f, xiro, x, y, t)


def fita(d, g=2.6):
    return tubo(d, AZUL_F, g)


def lazo_g(x, y, t=1.0):
    f = [ruta("M0 0 C-8 -14 -26 -10 -22 0 C-26 10 -8 12 0 0 Z", f=AZUL_F, s=LIÑA, sw=1.5), ruta("M0 0 C8 -14 26 -10 22 0 C26 10 8 12 0 0 Z", f=AZUL_F, s=LIÑA, sw=1.5),
         ruta("M-3 3 L-14 18 L-8 17 L-6 22 L1 5 Z", f=AZUL_F, s=LIÑA, sw=1.4), ruta("M3 3 L14 18 L8 17 L6 22 L-1 5 Z", f=AZUL_F, s=LIÑA, sw=1.4),
         elipse(0, 0, 5, 4.4, f="#1f6fc0", s=LIÑA, sw=1.4)]
    return poner(f, e=t, dx=x, dy=y)


def rolo(x, y, l=34):
    return [rrect(x - l / 2, y - 9, l, 9, 3, f=VERDE_P, s=LIÑA, sw=1.5), elipse(x + l / 2 - 1, y - 4.5, 3, 4.5, f="#8fd0a8", s=LIÑA, sw=1.3),
            elipse(x + l / 2 - 1, y - 4.5, 1, 1.6, f=LIÑA)]


def lia(x, chan_y, alto=62, **kw):
    return neno(LIA, x, chan_y, alto, **kw)


def conto_094_s2_1():
    f = salon() + abeto(144, 82, 1.0)
    f += lia(40, 95, 64, man_d=(62, 38), braco=1.35, man_e=(26, 70), mira=(1, -.6), ollos="grandes", boca="aberta")
    f += estrela_ouro(68, 28, 18) + man((62, 39), LIA["pel"], 3.8)
    f += mesa_c(62, 138, 72) + [poli([(68, 72), (72, 64), (86, 64), (84, 72)], f=VERMELLO_P, s=LIÑA, sw=1.4)] + rolo(108, 72, 36)
    f += fita("M88 70 q4 -8 8 -2 q-4 6 -8 2 q-2 -10 6 -10", 2) + tesoiras(128, 68, -20)
    return f


def roto(x, y):
    f = estrela_ouro(x, y - 14, 17)
    f += [ruta(f"M{x-17} {y} L{x-18} {y-19} L{x-9} {y-17} L{x-6} {y-25} L{x+2} {y-19} L{x+6} {y-22} L{x+9} {y-16} L{x+18} {y-18} L{x+17} {y} Z", f=VERMELLO_P, s=LIÑA, sw=1.6),
          ruta(f"M{x-8} {y-12} L{x-3} {y-7} L{x-7} {y-3} M{x+8} {y-10} L{x+3} {y-5}", s="#8f1d1c", sw=1.4)]
    return f


def conto_094_s2_2():
    f = salon() + abeto(147, 72, .8)
    f += lia(52, 95, 66, man_e=(44, 67), man_d=(66, 65), mira=(.4, .8), ollos="preocupado", boca="triste")
    f += mesa_c(46, 138, 74) + roto(100, 74) + golpes(100, 44, 8, "#e2574c", 3, -140, -40)
    f += fita("M44 67 C50 58 66 75 68 64 C70 55 50 62 56 73 C62 80 74 69 66 65 C60 60 40 75 46 79 C52 85 70 74 82 72 L84 92", 2)
    f += man((44, 67), LIA["pel"], 4) + man((66, 65), LIA["pel"], 4)
    f += liña("M46 63 l3 7 M62 62 l5 6", AZUL_F, 2.4)
    f += lua_icona(22, 95, 32, brazo_d=-40, ollos="abertos", cabeza=12, boca="aberta")
    return f


def conto_094_s2_3():
    f = salon(60)
    x, y, al = 34, 88, 66
    cx, cy, e = cara_de(x, y, al)
    f += lia(x, y, al, man_d=(cx + 8, cy + 16), man_e=(18, 62), braco=1.15, mira=(1, .8), ollos="pensa", boca="recta")
    # el tablero, visto desde arriba
    f += [poli([(2, 100), (14, 56), (158, 56), (160, 100)], f="#c98f55", s=LIÑA, sw=1.8)]
    f += dedo((cx + 8, cy + 15), (cx + 3, cy + 13 * e), LIA["pel"], 3.6) + man((cx + 8, cy + 15), LIA["pel"], 3.8)
    f += [rrect(69, 57, 26, 42, 1, f=VERMELLO_P, s=LIÑA, sw=1.6)] + estrela_ouro(82, 80, 22)
    f += golpes(59, 72, 5, "#23232b", 3, 150, 230) + golpes(105, 72, 5, "#23232b", 3, -50, 30)
    f += [rrect(116, 62, 38, 34, 1, f=VERDE_P, s=LIÑA, sw=1.6)]
    return f


def nota_m(x, y, c="#6b4bb0"):
    return [elipse(x, y + 5, 2.6, 2, f=c), ruta(f"M{x+2.4} {y+5} L{x+2.4} {y-4} Q{x+7} {y-3} {x+6} {y+1}", s=c, sw=1.5)]


def conto_094_s2_4():
    f = salon() + abeto(143, 84, 1.05)
    f += lia(76, 94, 66, man_e=(55, 68), man_d=(97, 68), braco=1.15, ollos="risa", boca="aberta")
    f += mesa_c(28, 126, 76)
    f += [rrect(48, 66, 56, 10, 1, f=VERDE_P, s=LIÑA, sw=1.6),
          poli([(50, 66), (74, 66), (68, 74), (52, 73)], f="#63b884", s=LIÑA, sw=1.4), poli([(102, 66), (78, 66), (84, 74), (100, 73)], f="#63b884", s=LIÑA, sw=1.4)]
    f += man((56, 68), LIA["pel"], 4) + man((96, 68), LIA["pel"], 4)
    f += [poli([(6, 98), (10, 88), (18, 92), (22, 85), (28, 94), (36, 91), (34, 98)], f=VERMELLO_P, s=LIÑA, sw=1.4)]
    f += nota_m(42, 30) + nota_m(108, 22, "#e2574c") + nota_m(30, 48, "#3f8a4a")
    return f


def paquete(x, chan_y, w=34, h=26, cor=VERDE_P):
    return [rrect(x - w / 2, chan_y - h, w, h, 2, f=cor, s=LIÑA, sw=1.7), rrect(x - 3, chan_y - h, 6, h, 0, f=AZUL_F, s=LIÑA, sw=1.1)]


def conto_094_s2_5():
    f = salon() + abeto(148, 66, .75)
    x = 30
    f += neno(AVOO94, x, 97, 84, man_e=(20, 70), man_d=(52, 64), braco=1.05, mira=(1, .3), boca="sorriso")
    f += bigote(x, 97, 84, "#fbfaf7")
    f += lia(128, 95, 62, man_e=(100, 66), man_d=(142, 72), braco=1.55, mira=(-1, .2), boca="aberta")
    f += mesa_c(44, 124, 78) + paquete(82, 78, 34, 12) + lazo_g(82, 65, .85)
    f += fita("M51 64 Q66 58 80 64", 2.4) + tesoiras(94, 63, 188, 1.1)
    f += man((52, 64), AVOO94["pel"], 4) + man((101, 65), LIA["pel"], 3.8)
    f += lua_icona(147, 96, 28, ollos="abertos", cabeza=-14)
    return f


def bigote(x, chan_y, alto, cor, inclina=0, cab=(0, 0)):
    cx, cy, e = cara_adulta(x, chan_y, alto, inclina, cab)
    r = 17 * e
    y = cy + r * .42
    return [ruta(f"M{cx} {y-r*.08} C{cx-r*.3} {y-r*.24} {cx-r*.62} {y} {cx-r*.68} {y+r*.2} C{cx-r*.35} {y+r*.26} {cx-r*.1} {y+r*.2} {cx} {y+r*.08} "
                 f"C{cx+r*.1} {y+r*.2} {cx+r*.35} {y+r*.26} {cx+r*.68} {y+r*.2} C{cx+r*.62} {y} {cx+r*.3} {y-r*.24} {cx} {y-r*.08} Z", f=cor, s=LIÑA, sw=.9)]


def conto_094_s2_6():
    f = salon() + abeto(150, 66, .6)
    x = 28
    cx, cy, e = cara_adulta(x, 97, 82)
    f += neno(AVOA94, x, 97, 82, man_d=(52, 52), man_e=(14, 70), braco=1.05, mira=(1, 0), ollos="risa", boca="aberta")
    for px in (x - 7, x + 8):
        f += [elipse(px, 95.5, 7, 3.8, f="#ee8fb0", s=LIÑA, sw=1.4), elipse(px + 2, 93.6, 2.8, 2, f=BRANCO, s=LIÑA, sw=.9)]
    f += lazo_g(cx - 7.5, cy - 11, .42)
    f += estrela_ouro(58, 42, 12) + man((52, 52), AVOA94["pel"], 4)
    # el abuelo, con el paraguas largo y el papelito que solo tapa el mango
    f += neno(AVOO94, 102, 97, 84, man_e=(82, 62), man_d=(124, 62), braco=1.05, mira=(-.3, .8), ollos="pensa", boca="recta")
    f += bigote(102, 97, 84, "#fbfaf7")
    f += [poli([(72, 62), (118, 57), (126, 61), (118, 67)], f="#23232b", s=LIÑA, sw=1.5), ruta("M72 62 L66 63", s=LIÑA, sw=2)]
    f += tubo("M126 61 L134 61 Q142 61 141 69 Q140 74 135 72", "#8a5a34", 3)
    f += [poli([(128, 54), (141, 56), (139, 66), (127, 64)], f=VERMELLO_P, s=LIÑA, sw=1.3)]
    f += man((82, 63), AVOO94["pel"], 4) + man((122, 62), AVOO94["pel"], 4)
    f += lia(146, 97, 52, man_e=(132, 76), mira=(-1, -.5), ollos="risa", boca="aberta")
    f += dedo((132, 76), (127, 72), LIA["pel"], 3.2) + man((132, 76), LIA["pel"], 3.4)
    return f


# ------------------------------------------------------------ 095 · Xan
XAN = dict(pel="#e9ad84", pelo="rizos", cor_pelo="#1f1a1a", roupa="#ee8a2b", pantalon="#3c6fb0", zapatos="#7a4a24")
XAN_P = dict(pel="#e9ad84", pelo="rizos", cor_pelo="#1f1a1a", roupa="#5a9fe0", pantalon="#5a9fe0")
NAI95 = dict(tipo="adulta", pel="#f4c49c", pelo="melena", cor_pelo="#6b3f1c", roupa="#f7c52e", pantalon="#4b5563", zapatos="#7a4a24")


def cuarto(y=70, fiestra_x=8):
    f = fondo("#5b6aa0") + chao(y, "#a8764a", "#7a4f2a")
    if fiestra_x is not None:
        f += fiestra(fiestra_x, 8, 32, 28, ceo="#1f2a55", noite=True)
        f += redondo(fiestra_x + 9, 16, 5.4, "#fff3b0", 1.2, "#e8d267") + redondo(fiestra_x + 11.4, 14.4, 4.6, "#1f2a55", 0)
        f += redondo(fiestra_x + 24, 28, 1, "#fff3b0", 0) + redondo(fiestra_x + 26, 14, .8, "#fff3b0", 0)
    return f


def cama(x0, x1, y):
    """Colchón a la altura y, cabecero a la derecha."""
    return [rrect(x1 - 5, y - 24, 8, 100 - y + 20, 2, f="#a8652c", s=LIÑA, sw=1.5), rrect(x0, y + 8, x1 - x0, 8, 1, f="#a8652c", s=LIÑA, sw=1.5),
            rrect(x0 + 2, y + 16, 4, 100 - y - 18, 1, f="#a8652c", s=LIÑA, sw=1.2),
            rrect(x0, y, x1 - x0 - 4, 11, 4, f="#fbfaf7", s=LIÑA, sw=1.6), rrect(x1 - 30, y - 7, 26, 10, 5, f="#fbfaf7", s=LIÑA, sw=1.6)]


def tarxeta(x, y, que, t=1.0, xiro=0):
    f = [rrect(x - 9 * t, y - 11 * t, 18 * t, 22 * t, 2, f="#fdfbef", s=LIÑA, sw=1.5)]
    if que == "pixama":
        f += [poli([(x + a * t, y + b * t) for a, b in ((-4, -7), (4, -7), (7, -3), (5, -1), (4, -2), (4, 2), (-4, 2), (-4, -2), (-5, -1), (-7, -3))], f="#5a9fe0", s=LIÑA, sw=1),
              poli([(x + a * t, y + b * t) for a, b in ((-4, 2.5), (4, 2.5), (5, 9), (1, 9), (0, 5), (-1, 9), (-5, 9))], f="#5a9fe0", s=LIÑA, sw=1),
              elipse(x, y - 4 * t, .9 * t, .9 * t, f=BRANCO), elipse(x, y - .8 * t, .9 * t, .9 * t, f=BRANCO)]
    elif que == "libro":
        f += [poli([(x + a * t, y + b * t) for a, b in ((-7, -4), (0, -2), (7, -4), (7, 5), (0, 7), (-7, 5))], f="#d8342c", s=LIÑA, sw=1),
              poli([(x + a * t, y + b * t) for a, b in ((-6, -5), (0, -3), (0, 5), (-6, 3))], f=BRANCO, s=LIÑA, sw=.8),
              poli([(x + a * t, y + b * t) for a, b in ((6, -5), (0, -3), (0, 5), (6, 3))], f=BRANCO, s=LIÑA, sw=.8)]
    else:
        f += [elipse(x + 2.4 * t, y - 5 * t, 4.4 * t, 3 * t, f="#bfe0f5", s="#5f8fbf", sw=.9), elipse(x - 1 * t, y - 4 * t, 3 * t, 2.2 * t, f="#bfe0f5"),
              rrect(x - 7 * t, y + 4 * t, 14 * t, 5 * t, 2, f="#9a6fd4", s=LIÑA, sw=.9), elipse(x - 2 * t, y + 2 * t, 4 * t, 4 * t, f="#e9ad84", s=LIÑA, sw=.9),
              ruta(f"M{x-4*t} {y+2*t} Q{x-3*t} {y+3*t} {x-2*t} {y+2*t} M{x-1*t} {y+2*t} Q{x} {y+3*t} {x+1*t} {y+2*t}", s=LIÑA, sw=.9)]
    return f


def xan(x, chan_y, alto=62, **kw):
    return neno(XAN, x, chan_y, alto, **kw)


def nai(x, chan_y=97, alto=84, **kw):
    return neno(NAI95, x, chan_y, alto, **kw)


def conto_095_s3_1():
    f = cuarto() + cama(92, 152, 72)
    f += lua_icona(132, 68, 30, ollos="pechados", boca="aberta", cabeza=8)
    f += nai(82, 97, 82, man_d=(108, 70), man_e=(70, 68), braco=1.05, mira=(1, .5), boca="aberta")
    f += dedo((108, 70), (113, 73), NAI95["pel"], 3.6) + man((108, 70), NAI95["pel"], 3.8)
    x, y, al = 36, 84, 58
    f += xan(x, y, al, man_e=(16, 34), man_d=(56, 34), braco=1.25, pe_e=(22, 76), pe_d=(50, 76), ollos="risa", boca="aberta")
    f += [elipse(36, 95, 13, 2.8, f="#00000033")] + golpes(36, 90, 14, "#fff3b0", 3, 20, 70) + golpes(36, 90, 14, "#fff3b0", 3, 110, 160)
    return f


def conto_095_s3_2():
    f = cuarto() + cama(110, 158, 74)
    x, y, al = 60, 95, 68
    f += xan(x, y, al, man_e=(40, 70), man_d=(80, 70), braco=1.15, mira=(.2, 1), boca="recta", ollos="abertos")
    f += tarxeta(41, 66, "pixama", 1.05) + tarxeta(79, 66, "sono", 1.05) + tarxeta(60, 78, "libro", 1.1)
    f += man((40, 74), XAN["pel"], 4) + man((80, 74), XAN["pel"], 4)
    f += sentado(NAI95, 126, 95, 80, man_e=(100, 76), mira=(-1, .3), boca="sorriso")
    return f


def conto_095_s3_3():
    f = cuarto() + cama(110, 158, 74)
    x, y, al = 58, 86, 64
    cx, cy, e = cara_de(x, y, al, inclina=8, cab=(4, 1))
    f += xan(x, y, al, man_e=(28, 54), man_d=(90, 60), inclina=8, cabeza=(4, 1), pe_e=(48, 83), pe_d=(70, 83), ollos="pechados", boca="triste")
    f += liña(f"M{cx-12} {cy-2} l3 1.6 l-3 1.6 M{cx+12} {cy-2} l-3 1.6 l3 1.6", LIÑA, 1.3)
    f += liña("M30 28 q4 5 0 10 q-4 5 0 10 M92 28 q4 5 0 10 q-4 5 0 10", "#fff3b0", 1.7)
    for xx, que in ((30, "sono"), (58, "pixama"), (86, "libro")):
        f += tarxeta(xx, 93, que, .62)
    return f


def conto_095_s3_4():
    f = cuarto(76, None)
    for xx, que in ((66, "pixama"), (98, "libro"), (130, "sono")):
        f += tarxeta(xx, 36, que, 1.45) + [rrect(xx - 5, 18, 10, 5, 1, f="#f2c94ccc")]
    f += frecha("M54 60 L136 60", [(145, 60), (135, 55), (135, 65)], "#fff3b0", 3)
    f += xan(28, 96, 64, man_d=(52, 46), braco=1.4, man_e=(14, 70), mira=(1, -.3), boca="aberta")
    f += man((53, 45), XAN["pel"], 4)
    return f


def botons(x, y):
    return redondo(x, y, 1.8, BRANCO, .9) + redondo(x, y + 6, 1.8, BRANCO, .9)


def conto_095_s3_5():
    f = cuarto(74, None)
    for i, (xx, que) in enumerate(((20, "pixama"), (42, "libro"), (64, "sono"))):
        f += tarxeta(xx, 22, que, .95)
    f += redondo(27, 31, 5.4, "#3fae4f", 1.2) + liña("M24 31 L26.4 33.6 L30.4 28.6", BRANCO, 1.8)
    f += cama(52, 154, 72)
    x, y, al = 104, 82, 64
    e = _e_(al)
    hy = y - 8 * e
    f += sentado(XAN_P, x, y, al, man_e=(91, 72), man_d=(117, 72), mira=(-.6, .2), ollos="risa", boca="aberta")
    f += botons(104, hy - 20)
    f += [rrect(70, 72, 76, 20, 5, f="#d8342c", s=LIÑA, sw=1.7), ruta("M72 78 L144 78", s="#ffffff99", sw=2)]
    f += [poli([(90, 66), (104, 70), (118, 66), (118, 79), (104, 83), (90, 79)], f="#3f9a5e", s=LIÑA, sw=1.4),
          poli([(92, 64), (104, 68), (104, 80), (92, 76)], f=BRANCO, s=LIÑA, sw=1), poli([(116, 64), (104, 68), (104, 80), (116, 76)], f=BRANCO, s=LIÑA, sw=1)]
    f += man((90, 73), XAN["pel"], 3.8) + man((118, 73), XAN["pel"], 3.8)
    f += sentado(NAI95, 38, 95, 80, man_d=(68, 72), mira=(1, .1), boca="sorriso")
    return f


def _e_(alto):
    return alto / 92.0


def dino(x, chan_y, t=1.0):
    v, v2 = "#5fae4a", "#b6df8a"
    f = [ruta("M8 -6 C26 -4 30 -12 34 -20 C30 0 20 4 4 2 Z", f=v, s=LIÑA, sw=1.5), elipse(0, -13, 13, 14, f=v, s=LIÑA, sw=1.6), elipse(-2, -10, 7, 9, f=v2)]
    for dx, dy in ((7, -26), (12, -19), (13, -10)):
        f.append(poli([(dx - 3, dy), (dx + 5, dy - 4), (dx + 3, dy + 4)], f="#ee8a2b", s=LIÑA, sw=1.1))
    f += [elipse(-6, -1, 6, 3.6, f=v, s=LIÑA, sw=1.4), elipse(9, -1, 6, 3.6, f=v, s=LIÑA, sw=1.4),
          elipse(-2, -31, 13, 11, f=v, s=LIÑA, sw=1.6), elipse(-9, -27, 9, 6, f=v, s=LIÑA, sw=1.4), elipse(-13, -28, .9, .9, f=LIÑA),
          ruta("M-16 -25 Q-9 -22 -3 -25", s=LIÑA, sw=1.2),
          elipse(-6, -36, 4.6, 5, f=BRANCO, s=LIÑA, sw=1.3), elipse(4, -36, 4.6, 5, f=BRANCO, s=LIÑA, sw=1.3),
          elipse(-6, -36, 2, 2.4, f=NEGRO), elipse(4, -36, 2, 2.4, f=NEGRO),
          # el calcetín, a rayas, por pijama
          rrect(-12, -21, 24, 18, 6, f=BRANCO, s=LIÑA, sw=1.5), ruta("M-11 -16 L11 -16 M-11 -11 L11 -11 M-11 -6 L11 -6", s="#d8342c", sw=2.4)]
    return poner(f, e=t, dx=x, dy=chan_y)


def conto_095_s3_6():
    f = cuarto() + cama(16, 154, 72)
    x, y, al = 112, 80, 60
    e = _e_(al)
    cx, cy, _ = cara_de(x, y, al, inclina=5, cab=(3, 3), sentada=True)
    f += sentado(XAN_P, x, y, al, inclina=5, cabeza=(3, 3), ollos="pechados", boca="o", man_e=(100, 74), man_d=(126, 74))
    f += [rrect(86, 72, 60, 20, 5, f="#d8342c", s=LIÑA, sw=1.7), ruta("M88 78 L144 78", s="#ffffff99", sw=2)]
    # el libro se le queda en la barbilla, con los ojos cerrados a la vista
    by = cy + 12 * e
    f += [poli([(cx - 14, by), (cx, by + 3), (cx + 14, by), (cx + 13, by + 7), (cx, by + 10), (cx - 13, by + 7)], f="#3f9a5e", s=LIÑA, sw=1.5),
          ruta(f"M{cx} {by+3} L{cx} {by+10}", s=LIÑA, sw=1.3)]
    f += man((cx - 13, by + 5), XAN["pel"], 3.6) + man((cx + 13, by + 5), XAN["pel"], 3.6)
    f += redondo(cx, by + 13.4, 1.6, BRANCO, .8) + redondo(cx, by + 18, 1.6, BRANCO, .8)
    f += liña(f"M{cx+18} {cy-14} l6 0 l-6 6 l6 0 M{cx+28} {cy-23} l5 0 l-5 5 l5 0", "#fff3b0", 1.5)
    f += dino(70, 76, .85)
    f += lua_icona(34, 74, 34, ollos="abertos", cabeza=14)
    return f


# ------------------------------------------------------------ 096 · Ana
ANA = dict(pel="#b9805a", pelo="rizos", cor_pelo="#1f1a1a", roupa="#ffcf2e", vestido=True, zapatos="#d8342c")
LOIS = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6b3f1c", roupa="#d8342c", pantalon="#4b5563", zapatos="#2f4a7a")
SARA = dict(pel="#f4c49c", pelo="coletas", cor_pelo="#7a3f1d", roupa="#f7f3e3", pantalon="#4a74b0", peto="#4a74b0", zapatos="#7a4a24", lazo="#57b38a")
AVOO96 = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#a9a6a0", roupa="#8a5a34", pantalon="#5b6270", zapatos="#3b2a20")


def festa(y=68, cor="#dff0ea"):
    f = fondo(cor) + chao(y, "#d2a06a", "#9a6c3c")
    for x0 in (0, 80):
        for k in range(9):
            t = k / 8
            xx, yy = x0 + 80 * t, 5 + 22 * t * (1 - t)
            f.append(elipse(round(xx, 1), round(yy, 1), 5, 3.2, s=("#e2574c", "#3c8dd9", "#57b38a", "#f2b92c")[k % 4], sw=2.2))
    return f


def globo(x, y, cor, t=1.0, corda=22):
    f = [elipse(x, y, 10 * t, 12 * t, f=cor, s=LIÑA, sw=1.6), poli([(x - 2.4 * t, y + 14 * t), (x, y + 11 * t), (x + 2.4 * t, y + 14 * t)], f=cor, s=LIÑA, sw=1.1),
         elipse(x - 3.6 * t, y - 5 * t, 2.4 * t, 3.4 * t, f="#ffffff88")]
    if corda:
        f += liña(f"M{x} {y+14*t} q4 {corda*.3} 0 {corda*.6} q-4 {corda*.2} 0 {corda*.4}", "#6b6478", 1.2)
    return f


def gorro_festa(cx, cy, e, xiro=0):
    r = 20 * e
    f = [ruta(f"M{-r*.62} 0 L0 {-r*1.25} L{r*.62} 0 Q0 {r*.22} {-r*.62} 0 Z", f="#8e5bc0", s=LIÑA, sw=1.4),
         ruta(f"M{-r*.36} {-r*.42} L{r*.28} {-r*.62} M{-r*.16} {-r*.86} L{r*.14} {-r*.92}", s="#ffd23f", sw=2)]
    return xirar(f, xiro, cx, cy - r * .82) + redondo(cx + math.sin(math.radians(xiro)) * r * 1.25, cy - r * .82 - math.cos(math.radians(xiro)) * r * 1.25, r * .18, "#ffd23f", 1)


def lois(x, chan_y, alto=60, gorro=True, **kw):
    f = neno(LOIS, x, chan_y, alto, **kw)
    if gorro:
        f += gorro_festa(*cara_de(x, chan_y, alto, kw.get("inclina", 0), kw.get("cabeza", (0, 0))))
    return f


def ana(x, chan_y, alto=60, **kw):
    return neno(ANA, x, chan_y, alto, **kw)


def sara(x, chan_y, alto=60, **kw):
    return neno(SARA, x, chan_y, alto, **kw)


def torta(x, y, acesas=True):
    f = [elipse(x, y, 20, 3.6, f=BRANCO, s=LIÑA, sw=1.4), rrect(x - 16, y - 16, 32, 16, 3, f="#f49ac1", s=LIÑA, sw=1.7),
         ruta(f"M{x-16} {y-12} q4 6 8 0 q4 6 8 0 q4 6 8 0 q4 6 8 0 L{x+16} {y-16} L{x-16} {y-16} Z", f="#fff3e0", s=LIÑA, sw=1.2)] if False else [
        elipse(x, y, 20, 3.6, f=BRANCO, s=LIÑA, sw=1.4), rrect(x - 16, y - 16, 32, 16, 3, f="#f49ac1", s=LIÑA, sw=1.7),
        ruta(f"M{x-16} {y-16} L{x+16} {y-16} L{x+16} {y-11} Q{x+12} {y-7} {x+8} {y-11} Q{x+4} {y-7} {x} {y-11} Q{x-4} {y-7} {x-8} {y-11} Q{x-12} {y-7} {x-16} {y-11} Z", f="#fff3e0", s=LIÑA, sw=1.2)]
    for k, dx in enumerate((-11, -4, 4, 11)):
        f.append(rrect(x + dx - 1.2, y - 23, 2.4, 8, .8, f=("#3c8dd9", "#57b38a", "#ffd23f", "#8e5bc0")[k], s=LIÑA, sw=.8))
        if acesas:
            f.append(ruta(f"M{x+dx} {y-29} C{x+dx+3} {y-25} {x+dx+1} {y-23.5} {x+dx} {y-23.5} C{x+dx-1} {y-23.5} {x+dx-3} {y-25} {x+dx} {y-29} Z", f="#ffb52e", s="#d8342c", sw=.8))
    return f


def bocadillos(x, y):
    f = [elipse(x, y, 17, 3.4, f=BRANCO, s=LIÑA, sw=1.3)]
    for dx, dy in ((-8, 0), (6, 0), (-1, -5)):
        f += [poli([(x + dx - 7, y + dy - 1), (x + dx + 7, y + dy - 1), (x + dx, y + dy - 10)], f="#f2d08a", s=LIÑA, sw=1.2),
              ruta(f"M{x+dx-4} {y+dy-3.6} L{x+dx+4} {y+dy-3.6}", s="#d8342c", sw=1.8)]
    return f


def anacos(pts):
    f = []
    for i, (x, y) in enumerate(pts):
        f += xirar([poli([(-4, -2), (3, -4), (1, 0), (5, 3), (-2, 3)], f="#e23c32", s=LIÑA, sw=.9)], i * 70, x, y)
    return f


def conto_096_s4_1():
    f = festa(60) + mesa_c(92, 162, 70) + torta(114, 70) + bocadillos(144, 69)
    f += globo(86, 22, "#e2574c", .8, 14) + globo(146, 26, "#3c8dd9", .8, 14)
    f += lois(15, 97, 52, man_d=(29, 82), man_e=(4, 70), braco=1.2, mira=(1, -.1), ollos="risa", boca="aberta", inclina=2)
    f += sara(75, 97, 52, man_e=(61, 82), man_d=(87, 70), braco=1.2, mira=(-1, -.1), ollos="risa", boca="aberta", inclina=-2)
    f += ana(45, 98, 54, man_e=(29, 82), man_d=(61, 82), braco=1.25, ollos="risa", boca="aberta")
    f += man((29, 82), ANA["pel"], 3.8) + man((61, 82), SARA["pel"], 3.8)
    f += nota_m(30, 24) + nota_m(66, 28, "#e2574c")
    return f


def lua_orellas_atras(x, chan_y, alto, **kw):
    f = lua_icona(x, chan_y, alto, **kw)
    tops = [g for g in f if g["t"] == "poli" and len(g["p"]) == 3 and max(p[1] for p in g["p"]) < chan_y - alto * .7]
    f = [g for g in f if g not in tops]
    hy, w = chan_y - alto * .72, alto * .2
    orellas = []
    for l in (-1, 1):
        orellas += [poli([(x + l * w * .5, hy - w * .55), (x + l * w * 1.75, hy - w * .15), (x + l * w * .85, hy + w * .35)], f="#3d3949", s="#141220", sw=.9)]
    return orellas + f


def conto_096_s4_2():
    f = festa() + globo(150, 24, "#3c8dd9", .8)
    f += mesa_c(2, 44, 62) + lua_orellas_atras(23, 97, 32, ollos="abertos", boca="aberta")
    f += ana(64, 96, 60, man_e=(53, 78), man_d=(75, 78), ollos="grandes", boca="o", cabeza=(0, 3))
    f += liña("M50 58 q-3 -3 -1 -7 M78 58 q3 -3 1 -7", "#6b6478", 1.5)
    f += lois(106, 95, 60, man_e=(92, 74), man_d=(122, 74), braco=1.1, mira=(.4, .2), ollos="risa", boca="aberta")
    f += golpes(107, 75, 7, "#e2574c", 12, 0, 330) + golpes(107, 75, 13, "#f2b92c", 8, -20, 295)
    f += anacos(((86, 44), (126, 46), (86, 82), (127, 84), (108, 88), (107, 75)))
    f += man((92, 74), LOIS["pel"], 3.8) + man((122, 74), LOIS["pel"], 3.8)
    f += sara(145, 96, 58, man_e=(138, 76), man_d=(154, 72), ollos="risa", boca="aberta", inclina=-4, mira=(-1, 0))
    return f


def conto_096_s4_3():
    f = festa(60) + mesa_c(112, 158, 58) + torta(135, 58)
    x, y, al = 44, 90, 64
    e = _e_(al)
    f += sentado(ANA, x, y, al, man_e=(38, 74), man_d=(51, 74), mira=(1, -.1), boca="aberta", ollos="abertos")
    f += man((38, 74), ANA["pel"], 4) + man((51, 74), ANA["pel"], 4)
    f += lois(98, 95, 58, man_e=(94, 72), man_d=(114, 76), mira=(-1, 0), ollos="risa", boca="aberta")
    f += man((95, 73), LOIS["pel"], 3.8) + liña("M88 66 q3 3 0 6 M86 74 q3 3 0 6", "#e2574c", 1.4)
    f += sara(136, 96, 56, mira=(-1, -.1), boca="o", ollos="grandes")
    f += anacos(((16, 94), (66, 97), (76, 89), (118, 97), (24, 85)))
    return f


def matasogras(a, b, cor="#3f9a5e"):
    """Desde la boca (a) hasta donde acaba (b), con la punta todavía enrollada."""
    d = f"M{a[0]} {a[1]} L{b[0]} {b[1]}"
    s = 1 if b[0] >= a[0] else -1
    f = [ruta(f"M{a[0]} {a[1]} l{s*5} 0", s=LIÑA, sw=5), ruta(d, s=LIÑA, sw=6.4), ruta(d, s=cor, sw=4.4),
         ruta(f"M{a[0]} {a[1]} L{(a[0]+b[0])/2} {(a[1]+b[1])/2}", s="#8fd0a8", sw=1.2)]
    f += tubo(f"M{b[0]} {b[1]} C{b[0]+s*9} {b[1]} {b[0]+s*9} {b[1]+11} {b[0]+s*2} {b[1]+9} C{b[0]-s*2} {b[1]+8} {b[0]} {b[1]+3} {b[0]+s*3} {b[1]+5}", cor, 3)
    return f


def conto_096_s4_4():
    f = festa() + mesa_c(2, 58, 58)
    f += lua_icona(30, 97, 34, brazo_d=-110, ollos="contentos", cabeza=10)
    x, y, al = 66, 95, 62
    cx, cy, e = cara_de(x, y, al)
    boca = (round(cx + 3, 1), round(cy + 13 * e, 1))
    f += ana(x, y, al, man_d=(boca[0] + 12, boca[1] + 3), man_e=(52, 72), braco=1.1, mira=(.6, .3), ollos="risa", boca="o")
    f += bochechas(cx + 2, cy, e)
    f += matasogras(boca, (104, boca[1] + 6)) + man((boca[0] + 12, boca[1] + 3), ANA["pel"], 3.6)
    f += tubo("M42 76 Q48 74 52 72", "#3d3949", 3.4) + redondo(53, 71.5, 2.4, BRANCO, 1) if False else []
    f += globo(146, 34, "#3c8dd9", 1.2, 0) + liña("M146 51 Q142 58 136 66", "#6b6478", 1.3)
    f += lois(134, 96, 60, man_e=(136, 66), mira=(-1, 0), ollos="grandes", boca="sorriso") + man((136, 66), LOIS["pel"], 3.6)
    f += liña("M112 44 q4 -4 8 0 M116 52 l7 -2", "#3f9a5e", 1.5)
    return f


def conto_096_s4_5():
    f = festa()
    f += [rrect(2, 20, 30, 50, 1, f="#6b6478", s="#a8703c", sw=3), poli([(2, 20), (12, 24), (12, 68), (2, 70)], f="#b9773f", s=LIÑA, sw=1.4)]
    f += anacos(((18, 64), (26, 58), (22, 69)))
    x, y, al = 70, 94, 64
    cx, cy, e = cara_de(x, y, al, inclina=4, cab=(3, 2))
    f += ana(x, y, al, inclina=4, cabeza=(3, 2), man_e=(56, 72), man_d=(80, 72), mira=(1, .6), ollos="risa", boca="o")
    f += bochechas(cx + 3, cy + 1, e)
    f += lois(40, 95, 54, man_e=(48, 66), man_d=(52, 66), mira=(1, 0), ollos="risa", boca="aberta")
    f += sara(142, 95, 54, man_e=(128, 66), man_d=(132, 66), mira=(-1, 0), ollos="risa", boca="aberta")
    f += mesa_c(24, 156, 74) + torta(104, 74)
    for dy in (-3, 2, 7):
        f += liña(f"M{cx+13} {cy+11*e+dy*.5} Q{cx+18} {cy+11*e+dy} {cx+23} {cy+11*e+dy*1.5+2}", "#5f8fbf", 1.5)
    for p, pel in (((50, 66), LOIS["pel"]), ((130, 66), SARA["pel"])):
        f += man(p, pel, 4) + golpes(p[0], p[1], 7, "#f2b92c", 3, -130, -50)
    return f


def conto_096_s4_6():
    f = festa() + mesa_c(122, 158, 64) + bocadillos(140, 63)
    x = 38
    cx, cy, e = cara_adulta(x, 97, 84)
    r = 17 * e
    boca = (round(cx + 3, 1), round(cy + r * .66, 1))
    f += neno(AVOO96, x, 97, 84, man_d=(boca[0] + 13, boca[1] + 7), man_e=(20, 68), mira=(1, .2), ollos="pechados", boca="o")
    f += bochechas(cx + 1.5, cy - 1, e * 1.25, 17)
    f += bigote(x + 2, 97, 84, "#a9a6a0", cab=(0, -1.6))
    f += liña(f"M{cx-r*.9} {cy-r*.3} q{-r*.15} {-r*.4} {r*.05} {-r*.6}", "#a9a6a0", 2.4)
    f += matasogras(boca, (80, boca[1] + 1)) + man((boca[0] + 13, boca[1] + 3), AVOO96["pel"], 4)
    f += lois(108, 96, 58, gorro=False, mira=(-1, -.4), ollos="grandes", boca="o", man_e=(92, 66), man_d=(124, 66))
    f += gorro_festa(103, 40, .95, -30)
    f += liña("M98 30 q6 -8 14 -8 M94 40 q2 -6 6 -9", "#8a8fa8", 1.6)
    f += ana(142, 97, 54, man_e=(130, 62), mira=(-1, -.2), ollos="risa", boca="aberta")
    f += globo(128, 30, "#ffd23f", .85, 0) + liña("M128 42 Q126 52 130 62", "#6b6478", 1.3) + man((130, 63), ANA["pel"], 3.4)
    return f


NOTAS = {
    "conto_089_s1": ("Iker sinala a última folla.", "Iker salta e non chega.", "O vento leva as follas secas.",
                     "Iker ve tremer a folla e ten unha idea.", "A folla baixa xirando ás súas mans.", "Só asoman as botas e as orellas."),
    "conto_090_s2": ("Un esquío mira a castaña.", "Breixo mete a cabeza na cesta.", "Breixo leva a cesta de sombreiro.",
                     "Alma lembra que el non viu nada.", "Alma leva a Breixo detrás do tronco.", "O esquío sobe coa castaña."),
    "conto_091_s3": ("Tito carga landras e Lúa chámao.", "Tito corre en círculo.", "Tito para e escoita.",
                     "Tito lembra a curuxa e a súa porta.", "Tito chega polo carreiro.", "Lúa só mete o fociño pola porta."),
    "conto_092_s4": ("A avoa sorbe e Uxío aparta o prato.", "Uxío bota a pataca na ola.", "Uxío proba e saca a lingua.",
                     "Uxío esmaga a pataca.", "Os dous comen contentos.", "Lúa lambe o puré do nariz da avoa."),
    "conto_093_s1": ("Pedro ponlle a cenoria ao boneco.", "Cae unha pinga do nariz.", "Lúa, barriga arriba ao sol.",
                     "Unha bóla ao sol e outra á sombra.", "Un charco ao sol e a bóla enteira.", "A avoa atrapa a cabeza."),
    "conto_094_s2": ("Lía ensina a estrela.", "O papel rompe e a fita enlea.", "A estrela non colle no papel.",
                     "Lía dobra o papel grande.", "O avó suxeita e Lía corta.", "O paraugas non colle no papeliño."),
    "conto_095_s3": ("Xan salta e a nai sinala a cama.", "Tres debuxos revoltos.", "Xan intenta soñar de pé.",
                     "Os tres debuxos en fila.", "Xan na cama co libro.", "O dinosauro non pecha os ollos."),
    "conto_096_s4": ("Os tres bailan en corro.", "O globo estoura.", "Ana coas mans na barriga.",
                     "Ana sopra o asubío de festa.", "Ana sopra as velas.", "O avó fai voar o gorro."),
}
ESCENAS = {f"{c}_{i}": (globals()[f"{c}_{i}"], n) for c, ns in NOTAS.items() for i, n in enumerate(ns, 1)}
