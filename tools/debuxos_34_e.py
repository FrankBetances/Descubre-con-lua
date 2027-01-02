#!/usr/bin/env python3
"""Láminas de los cuentos 114 a 117."""
from debuxos_34_d import *  # noqa: F401,F403
from debuxos_34_a import BRAIS
from contos_figuras import _cara, _pelo

SAMUEL = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#7a4a24", roupa="#f6c39a", pantalon="#f6c39a", zapatos="#f6c39a")
PAPA114 = dict(tipo="adulta", pel="#f4c49c", pelo="curto", cor_pelo="#c2531f", barba=True, roupa="#3f9a5e", pantalon="#3c5a80", zapatos="#5a3a2a", manga_curta=True)
VECINA = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#f4f2ee", roupa="#f59ac0", vestido=True, zapatos="#8e5bc0")
MANU = dict(tipo="adulta", pel="#e9ad84", pelo="curto", cor_pelo="#1f1a1a", roupa="#fbfaf7", mandil="#2f6fc4", pantalon="#4b5563", zapatos="#23232b")
SOFIA115 = dict(SOFIA, roupa="#fbfaf7", pantalon="#4a74b0", mandil="#d8342c", zapatos="#7a4a24")
NENO_A = dict(pel="#b9805a", pelo="curto", cor_pelo="#1f1a1a", roupa="#3f9a5e", pantalon="#5b6270", zapatos="#2f4a7a")
NENA_B = dict(pel="#f6c39a", pelo="cola", cor_pelo="#7a4a24", roupa="#8e5bc0", pantalon="#3c6fb0", zapatos="#d8342c")
NENO_C = dict(pel="#f4c49c", pelo="punta", cor_pelo="#c2531f", roupa="#ffd12e", pantalon="#3c5a80", zapatos="#3f9a5e")
MESTRA115 = dict(tipo="adulta", pel="#eeb58d", pelo="curto", cor_pelo="#1f1a1a", roupa="#ffd12e", abrigo=True, pantalon="#4b5563", zapatos="#5a3a2a")
CLARA = dict(pel="#f6c39a", pelo="melena", cor_pelo="#7a4a24", roupa="#fbfaf7", peto="#2f6fc4", pantalon="#2f6fc4", zapatos="#d8342c")
NEREA = dict(pel="#e9ad84", pelo="coletas", cor_pelo="#1f1a1a", roupa="#f27ba5", pantalon="#5b6270", zapatos="#7a4a24")
MESTRE116 = dict(tipo="adulta", pel="#f0b48f", pelo="curto", cor_pelo="#b9b6b0", barba=True, roupa="#fbf6e6", chaleco="#8a5a34", pantalon="#4b5563", zapatos="#3b2a20")
IVAN = dict(pel="#f8cfa8", pelo="curto", cor_pelo="#f2cb55", roupa="#2f7fe0", chaleco="#f28c28", pantalon="#4b5563", zapatos="#d8342c")
NAI117 = dict(tipo="adulta", pel="#f4c49c", pelo="melena", cor_pelo="#7a4a24", roupa="#fbfaf7", vestido=True, zapatos="#c98f55")


def cabeza_de(asp, cx, cy, R, ollos="abertos", boca="sorriso", mira=(0, 0)):
    """Solo la cabeza de un personaje (reflejos y niños en brazos)."""
    tras, diante = _pelo(asp["pelo"], 20, asp["cor_pelo"], "#ffd23f")
    cara = [elipse(-19, 1, 3.4, 4, f=asp["pel"], s=LIÑA, sw=1.6), elipse(19, 1, 3.4, 4, f=asp["pel"], s=LIÑA, sw=1.6),
            elipse(0, 0, 20, 19.2, f=asp["pel"], s=LIÑA, sw=2)] + _cara(20, ollos, boca, mira, asp["pel"])
    return poner(tras + cara + diante, e=R / 20.0, dx=cx, dy=cy)


# ------------------------------------------------------------ 114 · Samuel
def coroa(x, y, t=1.0):
    """Corona de espuma; (x, y) es el centro de la base."""
    pts = [(-13, -2, 5), (-6, -3, 5.4), (1, -3, 5.4), (8, -3, 5.4), (13, -2, 5),
           (-13, -10, 4), (-14, -16, 2.8), (0, -11, 5), (0, -18, 3.8), (0, -24, 2.6), (13, -10, 4), (14, -16, 2.8)]
    return escuma([(x + a * t, y + b * t, r * t) for a, b, r in pts])


def pato(x, y, t=1.0, coroado=False):
    f = [ruta("M-11 -6 C-14 6 10 8 11 -2 C12 -8 6 -8 4 -6 C-2 -4 -8 -6 -13 -10 Z", f="#ffd12e", s=LIÑA, sw=1.5),
         elipse(5, -12, 7, 6.6, f="#ffd12e", s=LIÑA, sw=1.5), poli([(11, -13), (18, -11), (11, -8.6)], f="#f58a1f", s=LIÑA, sw=1),
         elipse(7, -13.4, 1.2, 1.4, f=NEGRO)]
    f = poner(f, e=t, dx=x, dy=y)
    if coroado:
        f += coroa(x + 5 * t, y - 17 * t, .45 * t)
    return f


def banheira(x0=12, x1=104, y=74):
    f = [ruta(f"M{x0} {y} L{x1} {y} C{x1-2} {y+26} {x1-12} {y+24} {x1-14} {y+22} L{x0+14} {y+22} C{x0+2} {y+24} {x0+2} {y+14} {x0} {y} Z", f="#fbfaf7", s=LIÑA, sw=1.9),
         rrect(x0 - 3, y - 3, x1 - x0 + 6, 6, 3, f="#fbfaf7", s=LIÑA, sw=1.6)]
    for px in (x0 + 16, x1 - 22):
        f.append(rrect(px, y + 21, 7, 5, 2, f="#ffd23f", s=LIÑA, sw=1.2))
    return f


def espuma_borde(x0, x1, y):
    pts, x, k = [], x0 + 5, 0
    while x < x1 - 4:
        pts.append((x, y - 2 - (k % 2) * 1.2, 4 + (k % 3) * .7))
        x += 8.5
        k += 1
    return escuma(pts)


def samuel_banho(x=52, alto=68, chan=101, **kw):
    e = alto / 92.0
    kw.setdefault("pe_e", (x - 5, 90))
    kw.setdefault("pe_d", (x + 5, 90))
    cx, cy = x + kw.get("inclina", 0) + kw.get("cabeza", (0, 0))[0], chan - 71 * e + kw.get("cabeza", (0, 0))[1]
    return neno(SAMUEL, x, chan, alto, **kw), cx, cy, 20 * e


def papa114(x, alto=80, chan=97, **kw):
    return neno(PAPA114, x, chan, alto, **kw)


def champu(x, y):
    return [rrect(x - 5, y - 14, 10, 17, 3, f="#2f9fb8", s=LIÑA, sw=1.5), rrect(x - 2.4, y - 19, 4.8, 6, 1, f="#d8342c", s=LIÑA, sw=1.1)] + redondo(x, y - 6, 2.6, BRANCO, .8)


def burbullas(pts):
    f = []
    for a, b, r in pts:
        f += redondo(a, b, r, "#ffffffaa", 1, "#6f8aa0")
    return f


def conto_114_s2_1():
    f = baño()
    g, cx, cy, r = samuel_banho(52, mira=(1, -.5), ollos="risa", boca="aberta", man_e=(34, 72), man_d=(70, 72))
    f += g + coroa(cx, cy - r * .8, 1.05)
    f += banheira() + espuma_borde(12, 104, 73)
    x = 138
    f += papa114(x, 82, inclina=-13, cabeza=(-4, 6), man_e=(112, 62), man_d=(134, 74), braco=1.2, mira=(-1, 0), ollos="pechados", boca="sorriso")
    f += champu(112, 62) + man((112, 62), PAPA114["pel"], 4)
    f += liña("M150 30 q6 8 2 18", "#6b6478", 1.8)
    return f


def ollos_arriba(g, cx, cy, r):
    f = sin_ollos_boca(poner(g), cx, cy, r)
    for l in (-1, 1):
        f += redondo(cx + l * r * .38, cy + r * .02, r * .24, BRANCO, 1.3) + redondo(cx + l * r * .26, cy - r * .1, r * .12, NEGRO, 0)
    f += [elipse(cx, cy + r * .52, r * .13, r * .15, f="#8f1d2c", s=LIÑA, sw=1.2)]
    return f


def conto_114_s2_2():
    f = baño()
    g, cx, cy, r = samuel_banho(54, 70, 102, man_e=(36, 72), man_d=(80, 70))
    f += ollos_arriba(g, cx, cy, r) + coroa(cx, cy - r * .8, 1.05)
    f += banheira() + espuma_borde(12, 104, 73)
    f += pato(82, 68, 1.25) + man((80, 70), SAMUEL["pel"], 4.2)
    f += papa114(136, 82, man_e=(122, 72), man_d=(150, 72), mira=(-1, 0), ollos="risa", boca="sorriso")
    return f


def espello(x, y, r, dentro=(), mango=(0, 1)):
    mx, my = mango
    f = tubo(f"M{x+mx*r} {y+my*r} L{x+mx*(r+12)} {y+my*(r+12)}", "#a8703c", 4.6)
    f += redondo(x, y, r + 3, "#c98f55", 1.8) + redondo(x, y, r, "#cfe9f7", 1.2)
    f += list(dentro)
    f += liña(f"M{x-r*.75} {y-r*.15} L{x-r*.4} {y-r*.7}", BRANCO, 2)
    return f


def conto_114_s2_3():
    f = baño()
    g, cx, cy, r = samuel_banho(44, man_e=(28, 72), man_d=(72, 62), braco=1.2, mira=(1, 0), ollos="grandes", boca="o")
    f += g + coroa(cx, cy - r * .8, 1.0)
    f += banheira() + espuma_borde(12, 104, 73)
    ex, ey = 100, 40
    dentro = cabeza_de(SAMUEL, ex - 1, ey + 8, 9.5, "grandes", "o", (-1, 0)) + coroa(ex - 1, ey + .5, .62)
    f += espello(ex, ey, 22, dentro, (.6, .8))
    f += papa114(140, 82, man_e=(120, 68), man_d=(152, 72), braco=1.2, mira=(-1, 0), ollos="risa", boca="sorriso")
    f += man((117, 65), PAPA114["pel"], 4.4)
    f += dedo((72, 60), (82, 52), SAMUEL["pel"], 3.6) + man((72, 61), SAMUEL["pel"], 4)
    return f


def conto_114_s2_4():
    f = baño()
    g, cx, cy, r = samuel_banho(46, man_e=(28, 72), man_d=(71, 53), braco=1.3, mira=(1, .7), ollos="risa", boca="aberta")
    f += g + coroa(cx, cy - r * .8, 1.0)
    f += banheira(8, 112) + espuma_borde(8, 112, 73)
    f += pato(80, 72, 1.5)
    f += coroa(87.5, 46.5, .62) + man((72, 47), SAMUEL["pel"], 4) + dedo((72, 48), (80, 44), SAMUEL["pel"], 3.4)
    f += frecha("M100 40 L94 46", [(91, 49), (92, 42), (98, 48)], "#3c8dd9", 1.8)
    f += espello(138, 66, 17, (), (0, 1))
    return f


def conto_114_s2_5():
    f = baño()
    g, cx, cy, r = samuel_banho(36, man_e=(20, 72), man_d=(70, 68), braco=1.3, mira=(1, .5), ollos="risa", boca="aberta")
    f += g + coroa(cx, cy - r * .8, 1.0)
    f += banheira(6, 154) + espuma_borde(6, 154, 73)
    ex, ey = 92, 47
    dentro = pato(ex + 1, ey + 10, 1.05, coroado=True)
    f += espello(ex, ey, 21, [dict(g) for g in dentro], (-.8, .6))
    f += man((70, 65), SAMUEL["pel"], 4.4)
    f += pato(134, 70, 1.5, coroado=True)
    f += escuma([(ex + 15, ey - 17, 4), (ex + 20, ey - 11, 3), (ex + 14, ey + 17, 3.4)])
    f += burbullas([(68, 14, 4), (118, 20, 5), (150, 34, 3.6), (58, 32, 2.6), (126, 8, 2.8)])
    for a, b in ((116, 46), (62, 50), (150, 54)):
        f += pinga(a, b, .45)
    return f


def conto_114_s2_6():
    f = fondo("#fff0c9") + chao(86, "#c9975f", "#8f6236")
    f += [rrect(94, 4, 60, 82, 1, f="#bfe6f5", s="#a8703c", sw=4), poli([(94, 4), (82, 10), (82, 94), (94, 86)], f="#b9773f", s=LIÑA, sw=1.6)]
    x = 52
    cx, cy, e = cara_adulta(x, 97, 76)
    r = 17 * e
    f += papa114(x, 76, man_e=(34, 66), man_d=(64, 72), braco=1.2, mira=(1, 0), ollos="abertos", boca="recta")
    f += coroa(cx, cy - r * .75, .82)
    # Samuel en brazos, envuelto en la toalla
    f += [ruta("M26 56 C22 66 26 76 38 77 L66 78 C74 76 74 66 66 62 L46 54 C38 50 30 50 26 56 Z", f="#ffd12e", s=LIÑA, sw=1.8),
          ruta("M40 56 Q48 66 44 77 M56 60 Q60 68 58 78", s="#e0a51c", sw=1.4)]
    f += cabeza_de(SAMUEL, 30, 46, 11.5, "risa", "aberta", (1, 0))
    f += redondo(32, 54, 4, SAMUEL["pel"], 1.4)
    f += man((38, 73), PAPA114["pel"], 4.4) + man((64, 74), PAPA114["pel"], 4.4)
    f += neno(VECINA, 130, 96, 74, inclina=-15, cabeza=(-5, 10), man_e=(112, 74), man_d=(140, 70), braco=1.2, mira=(-1, .5), ollos="pechados", boca="sorriso", pe_e=(124, 94), pe_d=(138, 94))
    f += liña("M100 36 q-5 8 0 16", "#6b6478", 1.8)
    return f


# ------------------------------------------------------------ 115 · Sofía
def comedor():
    f = fondo("#fff0c9") + chao(72, "#d2a06a", "#9a6c3c")
    f += [rrect(8, 8, 30, 24, 1, f="#bfe6f5", s="#a8703c", sw=3), rrect(122, 8, 30, 24, 1, f="#bfe6f5", s="#a8703c", sw=3)]
    return f


def gorro_cociña(cx, cy, r):
    y = cy - r * .72
    return (redondo(cx - r * .55, y - r * .6, r * .52, BRANCO, 1.5) + redondo(cx + r * .55, y - r * .6, r * .52, BRANCO, 1.5) + redondo(cx, y - r * .85, r * .62, BRANCO, 1.5)
            + [rrect(cx - r * .78, y - r * .45, r * 1.56, r * .6, 1.5, f=BRANCO, s=LIÑA, sw=1.6)])


def manu(x, chan=97, alto=82, **kw):
    cx, cy, e = cara_adulta(x + kw.get("cabeza", (0, 0))[0], chan, alto, kw.get("inclina", 0))
    return neno(MANU, x, chan, alto, **kw) + gorro_cociña(cx, cy, 17 * e)


def arroz(x, y, w=20, h=7):
    f = [ruta(f"M{x-w/2} {y} C{x-w*.3} {y-h*1.5} {x+w*.3} {y-h*1.5} {x+w/2} {y} Q{x} {y+2.4} {x-w/2} {y} Z", f=BRANCO, s="#9c9484", sw=1.2)]
    for k in range(int(w / 3)):
        a = x - w * .32 + k * w * .64 / max(1, int(w / 3) - 1)
        f.append(elipse(a, y - h * .4 - (k % 2) * h * .3, 1.1, .6, f="#d9d2c0"))
    return f


def fonte(x, y, xiro=0, t=1.0, chea=True):
    """Bol hondo; (x, y) es el centro de la boca."""
    f = [ruta("M-19 0 C-18 19 18 19 19 0 Z", f="#3c8dd9", s=LIÑA, sw=1.7), ruta("M-7 13 L7 13", s=LIÑA, sw=3),
         ruta("M-19 0 C-19 -6 19 -6 19 0 C19 6 -19 6 -19 0 Z", f="#2367a8", s=LIÑA, sw=1.6)]
    if chea:
        f += [ruta("M-17 0 C-13 -13 13 -13 17 0 Q0 4 -17 0 Z", f=BRANCO, s="#9c9484", sw=1.2)]
    return xirar(f, xiro, x, y, t)


def sofia(x, chan=97, alto=58, **kw):
    e = alto / 92.0
    cx, cy = x + kw.get("inclina", 0) + kw.get("cabeza", (0, 0))[0], chan - 71 * e + kw.get("cabeza", (0, 0))[1]
    f = neno(SOFIA115, x, chan, alto, **kw)
    for l in (-1, 1):
        for dx, dy in ((.5, .24), (.66, .3), (.6, .16)):
            f.append(elipse(cx + l * 20 * e * dx, cy + 20 * e * dy, .6, .6, f="#a8652c"))
    return f


def grans(pts):
    return [elipse(a, b, 1.6, .9, f=BRANCO, s="#9c9484", sw=.7) for a, b in pts]


def conto_115_s3_1():
    f = comedor()
    f += manu(30, 96, 78, inclina=13, man_e=(34, 62), man_d=(60, 52), braco=1.2, pe_e=(16, 94), pe_d=(46, 86), mira=(1, .6), ollos="grandes", boca="o")
    f += fonte(62, 44, 112, 1.05, chea=False)
    f += grans(((74, 47), (68, 54), (72, 60), (64, 66), (60, 72), (70, 74), (64, 82)))
    for x, asp in zip((110, 130, 150), (NENO_A, NENA_B, NENO_C)):
        f += neno(asp, x, 99, 44, mira=(-1, .5), ollos="preocupado", boca="o")
    f += sofia(89, 99, 46, mira=(-1, .6), ollos="preocupado", boca="o")
    f += mesa_c(76, 162, 80)
    f += arroz(60, 95, 34, 10) + grans(((36, 96), (40, 92), (82, 97), (86, 93), (46, 98), (80, 90)))
    f += [rrect(12, 84, 16, 14, 5, f="#d8342c", s=LIÑA, sw=1.6), rrect(15, 90, 10, 7, 2, f="#f2b92c", s=LIÑA, sw=1.1)] + liña("M15 84 q5 -8 10 0", LIÑA, 2.2)
    return f


def vasoira(a, b):
    f = tubo(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", "#c98f55", 2.4)
    f += [poli([(b[0] - 3, b[1] - 2), (b[0] + 3, b[1] - 2), (b[0] + 7, b[1] + 8), (b[0] - 7, b[1] + 8)], f="#f2b92c", s=LIÑA, sw=1.3)]
    return f + liña(f"M{b[0]-2} {b[1]+2} L{b[0]-4} {b[1]+8} M{b[0]+2} {b[1]+2} L{b[0]+4} {b[1]+8}", "#b9862c", 1)


def conto_115_s3_2():
    f = comedor()
    f += neno(NENO_A, 22, 96, 56, man_e=(28, 70), man_d=(40, 78), braco=1.2, mira=(1, 1), ollos="abertos") + vasoira((24, 64), (46, 88)) + man((29, 70), NENO_A["pel"], 3.6) + man((39, 80), NENO_A["pel"], 3.6)
    f += neno(NENA_B, 102, 96, 56, man_e=(86, 78), man_d=(96, 70), braco=1.2, mira=(-1, 1)) + vasoira((100, 64), (78, 88)) + man((96, 69), NENA_B["pel"], 3.6) + man((86, 80), NENA_B["pel"], 3.6)
    f += sofia(62, 90, 52, man_d=(64, 78), man_e=(50, 70), braco=1.1, mira=(0, 1))
    f += [poli([(52, 88), (72, 88), (76, 97), (48, 97)], f="#3c8dd9", s=LIÑA, sw=1.6)] + tubo("M62 88 L64 78", "#2f6fc4", 2.6) + man((64, 78), SOFIA115["pel"], 3.6) + arroz(62, 93, 18, 5)
    f += manu(138, 97, 80, man_e=(119, 62), man_d=(150, 62), braco=1.2, mira=(-1, .3), ollos="risa", boca="aberta")
    f += fonte(132, 61, 0, 1.0) + man((119, 64), MANU["pel"], 4) + man((148, 64), MANU["pel"], 4)
    for x in (124, 134, 144):
        f += liña(f"M{x} 46 q-4 -4 0 -8 q4 -4 0 -8", "#9aa3b0", 1.6)
    return f


def prato(x, y, t=1.0, arr=False):
    f = [elipse(x, y, 11 * t, 4 * t, f=BRANCO, s=LIÑA, sw=1.5), elipse(x, y, 7 * t, 2.4 * t, s="#3c8dd9", sw=1.2)]
    if arr:
        f += arroz(x, y + .6, 12 * t, 5 * t)
    return f


def culler(x, y, t=1.0, xiro=0):
    """Cuchara; (x, y) es el centro, la pala arriba."""
    a = math.radians(xiro)
    def g(px, py):
        return (x + (px * math.cos(a) - py * math.sin(a)) * t, y + (px * math.sin(a) + py * math.cos(a)) * t)
    p0, p1, c = g(0, -3), g(0, 9), g(0, -6)
    f = tubo(f"M{p0[0]} {p0[1]} L{p1[0]} {p1[1]}", "#aab4c0", 2 * t)
    return f + [elipse(c[0], c[1], 3.2 * t, 4 * t, f="#c9d2de", s=LIÑA, sw=1.3)]


def cadeira_c(x, y=56, w=20):
    return [rrect(x - w / 2, y, w, 34, 3, f="#b9773f", s=LIÑA, sw=1.5), rrect(x - w / 2 + 3, y + 5, w - 6, 8, 2, f="#fff0c9", s=LIÑA, sw=1)]


def conto_115_s3_3():
    f = comedor()
    for x in (62, 94, 126):
        f += cadeira_c(x, 58, 24)
    for x, asp in zip((62, 94, 126), (NENO_A, NENA_B, NENO_C)):
        f += neno(asp, x, 96, 48, mira=(-1, .6), ollos="risa" if x != 94 else "abertos")
    f += [rrect(88, 84, 6, 16, 0, f="#a8652c", s=LIÑA, sw=1.3), elipse(94, 80, 54, 12, f="#d99a5a", s=LIÑA, sw=1.8)]
    f += prato(58, 76) + prato(86, 73.6) + prato(124, 75) + prato(108, 86)
    f += [rrect(128, 72, 4, 28, 1, f="#b9773f", s=LIÑA, sw=1.3), rrect(146, 72, 4, 28, 1, f="#b9773f", s=LIÑA, sw=1.3), rrect(127, 84, 24, 5, 2, f="#b9773f", s=LIÑA, sw=1.5),
          rrect(146, 58, 5, 30, 2, f="#b9773f", s=LIÑA, sw=1.5)]
    f += sofia(24, 96, 62, inclina=6, man_d=(44, 72), man_e=(12, 70), braco=1.2, mira=(1, .6), boca="aberta")
    f += dedo((44, 72), (49, 76), SOFIA115["pel"], 3.4) + man((43, 71), SOFIA115["pel"], 3.8)
    return f


def conto_115_s3_4():
    f = fondo("#fff0c9") + [rrect(46, 4, 112, 92, 8, f="#d99a5a", s=LIÑA, sw=2)]
    for x, y in ((74, 28), (126, 28), (74, 72), (126, 72)):
        f += redondo(x, y, 15, BRANCO, 1.8) + [elipse(x, y, 10, 10, s="#3c8dd9", sw=1.4)]
    for x, y in ((96, 28), (148, 28), (148, 72)):
        f += culler(x, y, 1.5)
    f += [elipse(74, 72, 19, 19, s="#e2231a", sw=2)] if False else []
    f += golpes(74, 72, 18, "#e2574c", 5, 20, 110)
    f += sofia(22, 97, 60, man_d=(44, 68), man_e=(8, 74), braco=1.2, mira=(1, .6), ollos="grandes", boca="o")
    f += dedo((44, 68), (62, 71), SOFIA115["pel"], 3.6) + man((43, 68), SOFIA115["pel"], 3.8)
    return f


def conto_115_s3_5():
    f = comedor()
    for x, asp in zip((80, 114, 148), (NENO_A, NENA_B, NENO_C)):
        f += neno(asp, x, 98, 54, ollos="risa", boca="aberta")
    f += mesa_c(36, 158, 76)
    for x in (52, 82, 112, 142):
        f += prato(x, 75, 1.0, arr=True)
    for x in (95, 125, 155):
        f += culler(x, 73, .7, 30)
    f += sofia(20, 96, 60, inclina=7, man_d=(48, 70), man_e=(8, 74), braco=1.4, mira=(1, .8), boca="aberta")
    f += culler(60, 70, 1.25, 75) + man((48, 70), SOFIA115["pel"], 3.8)
    f += golpes(62, 70, 9, "#f2a51c", 4, -140, -40)
    return f


def cazo(bx, by, a):
    """Cucharón lleno de arroz en (bx, by), con el mango hasta a."""
    f = tubo(f"M{bx+5} {by+2} L{a[0]} {a[1]}", "#aab4c0", 3)
    f += [ruta(f"M{bx-11} {by} C{bx-10} {by+13} {bx+10} {by+13} {bx+11} {by} Z", f="#c9d2de", s=LIÑA, sw=1.6)]
    return f + arroz(bx, by, 22, 8)


def conto_115_s3_6():
    f = comedor()
    x, al = 70, 86
    cx, cy, e = cara_adulta(x, 95, al, sentada=True)
    r = 17 * e
    f += [rrect(54, 66, 5, 30, 1, f="#b9773f", s=LIÑA, sw=1.3), rrect(54, 82, 30, 5, 2, f="#b9773f", s=LIÑA, sw=1.5), rrect(78, 86, 4, 12, 1, f="#b9773f", s=LIÑA, sw=1.3)]
    f += sentado(MESTRA115, x, 95, al, man_e=(56, 74), man_d=(100, 60), braco=1.15, mira=(1, .7), ollos="grandes", boca="o", pe_e=(64, 95), pe_d=(98, 95))
    f += cazo(cx + 9, cy + r * .8, (101, 60)) + man((100, 60), MESTRA115["pel"], 4.2)
    f += grans(((cx + 2, cy + r + 9), (cx + 16, cy + r + 14), (cx + 8, cy + r + 20)))
    f += sofia(118, 97, 54, man_e=(99, 79), man_d=(130, 72), braco=1.25, mira=(-1, -.3), ollos="risa", boca="aberta")
    f += prato(96, 78, 1.15) + man((99, 80), SOFIA115["pel"], 3.6)
    f += neno(NENO_A, 147, 96, 48, ollos="risa", boca="aberta", mira=(-1, 0))
    f += neno(NENO_C, 15, 96, 46, ollos="risa", boca="aberta", mira=(1, 0)) + neno(NENA_B, 38, 98, 46, ollos="risa", boca="aberta", mira=(1, 0))
    return f


# ------------------------------------------------------------ 116 · Clara
def aula116(y=76):
    f = fondo("#e4f0dc") + chao(y, "#d2a06a", "#9a6c3c")
    return f


def clara(x, chan, alto=58, sentada=False, **kw):
    cx, cy, e = cara_de(x, chan, alto, kw.get("inclina", 0), kw.get("cabeza", (0, 0)), sentada)
    r = 20 * e
    f = (sentado if sentada else neno)(CLARA, x, chan, alto, **kw)
    return f + tubo(f"M{cx-r*.92} {cy-r*.34} C{cx-r*.75} {cy-r*1.15} {cx+r*.75} {cy-r*1.15} {cx+r*.92} {cy-r*.34}", "#d8342c", 2.6)


def nerea(x, chan, alto=58, sentada=False, **kw):
    cx, cy, e = cara_de(x, chan, alto, kw.get("inclina", 0), kw.get("cabeza", (0, 0)), sentada)
    r = 20 * e
    f = (sentado if sentada else neno)(NEREA, x, chan, alto, **kw)
    mx, my = kw.get("mira", (0, 0))
    for l in (-1, 1):
        f += [elipse(cx + l * r * .38 + mx * r * .2, cy + r * .03 + my * r * .14, r * .3, r * .29, s="#f2b200", sw=2)]
    return f + liña(f"M{cx-r*.09+mx*r*.2} {cy+my*r*.14} L{cx+r*.09+mx*r*.2} {cy+my*r*.14}", "#f2b200", 2)


def dragon_verde(x, chan, t=1.0, fume=True, frio=False):
    """Dragón de cuento, mirando a la derecha; (x, chan) es el centro de los pies."""
    v, v2 = "#57b94a", "#cfeaa0"
    f = [ruta("M-8 -8 C-24 -4 -30 -16 -24 -24 C-22 -14 -16 -14 -8 -18 Z", f=v, s=LIÑA, sw=1.5),
         ruta("M-8 -30 C-22 -46 -26 -34 -20 -22 C-16 -28 -12 -26 -9 -24 Z", f="#3f8a3a", s=LIÑA, sw=1.4),
         elipse(-2, -17, 13, 15, f=v, s=LIÑA, sw=1.7), elipse(2, -13, 7, 10, f=v2),
         elipse(-8, -2, 6, 3.4, f=v, s=LIÑA, sw=1.4), elipse(6, -2, 6, 3.4, f=v, s=LIÑA, sw=1.4),
         poli([(-3, -50), (0, -60), (4, -50)], f="#ffd23f", s=LIÑA, sw=1.2), poli([(6, -50), (11, -58), (12, -47)], f="#ffd23f", s=LIÑA, sw=1.2),
         elipse(4, -40, 12, 12, f=v, s=LIÑA, sw=1.7), ruta("M6 -42 C18 -46 28 -40 27 -34 C26 -28 14 -28 6 -31 Z", f=v, s=LIÑA, sw=1.6),
         elipse(2, -44, 3.4, 4, f=BRANCO, s=LIÑA, sw=1.1), elipse(3, -43.4, 1.7, 2, f=NEGRO),
         elipse(24, -38, 5.4, 5, f="#e2231a", s=LIÑA, sw=1.3), ruta("M10 -31 Q18 -29 24 -31", s=LIÑA, sw=1.2),
         ruta("M0 -40 C-3 -36 -3 -33 0 -33 C3 -33 2 -37 0 -40 Z", f="#5fb4dc", s=LIÑA, sw=.8)]
    if fume:
        for a, b, r in ((32, -46, 3.4), (37, -53, 4.6), (44, -60, 6)):
            f += redondo(a, b, r, "#c3c8d0", 1.2, "#6b7280")
    return poner(f, e=t, dx=x, dy=chan)


def castelo(x, chan, t=1.0, negro=False):
    c, c2 = ("#3a3940", "#23232b") if negro else ("#d9cdb8", "#d8342c")
    f = [rrect(-14, -26, 28, 26, 0, f=c, s=LIÑA, sw=1.5), rrect(-22, -38, 10, 38, 0, f=c, s=LIÑA, sw=1.5), rrect(12, -38, 10, 38, 0, f=c, s=LIÑA, sw=1.5),
         poli([(-24, -38), (-17, -52), (-10, -38)], f=c2, s=LIÑA, sw=1.4), poli([(10, -38), (17, -52), (24, -38)], f=c2, s=LIÑA, sw=1.4),
         ruta("M-5 0 L-5 -9 C-5 -16 5 -16 5 -9 L5 0 Z", f="#6b4423" if not negro else "#17161c", s=LIÑA, sw=1.2)]
    for px in (-10, -2, 6):
        f += [rrect(px, -31, 5, 6, 0, f=c, s=LIÑA, sw=1.2)]
    return poner(f, e=t, dx=x, dy=chan)


def libro(x0, y0, w, h):
    m = x0 + w / 2
    return [rrect(x0 - 3, y0 - 3, w + 6, h + 6, 3, f="#8e5bc0", s=LIÑA, sw=1.8), rrect(x0, y0, w, h, 1, f="#fffaf0", s=LIÑA, sw=1.2),
            ruta(f"M{m} {y0} L{m} {y0+h}", s="#b9a98c", sw=1.5)]


def mestre116(x, chan=95, alto=82, **kw):
    return sentado(MESTRE116, x, chan, alto, **kw)


def conto_116_s4_1():
    f = aula116()
    f += mestre116(60, 96, 82, man_e=(48, 76), man_d=(82, 62), braco=1.15, mira=(-1, .3), ollos="risa", boca="aberta", pe_e=(46, 96), pe_d=(76, 96))
    f += libro(84, 26, 70, 54) + dragon_verde(103, 74, .68) + castelo(139, 74, .58)
    f += man((82, 62), MESTRE116["pel"], 4.4)
    x, al = 24, 62
    cx, cy, e = cara_de(x, 96, al, sentada=True)
    f += clara(x, 96, al, sentada=True, man_e=(cx - 7, cy + 1), man_d=(cx + 7, cy + 1), braco=1.2, boca="o", pe_e=(10, 95), pe_d=(40, 95))
    for l in (-1, 1):
        f += man_aberta(cx + l * 7, cy + 2, .34, CLARA["pel"])
    return f


def conto_116_s4_2():
    f = aula116()
    f += libro(44, 12, 74, 68) + dragon_verde(60, 78, 1.08, fume=False) + castelo(108, 76, .34)
    f += nerea(24, 96, 60, man_d=(40, 60), man_e=(12, 72), braco=1.4, mira=(1, -.2), boca="aberta")
    f += tubo("M30 66 Q48 62 66 45", NEREA["roupa"], 5.6) + dedo((66, 45), (81, 39), NEREA["pel"], 3.6) + man((66, 45), NEREA["pel"], 4.2)
    x, al = 140, 60
    cx, cy, e = cara_de(x, 96, al)
    f += clara(x, 96, al, mira=(-1, 0), ollos="grandes", boca="o", man_e=(cx - 9, cy + 13), man_d=(cx + 9, cy + 13), braco=1.2)
    for l in (-1, 1):
        for k, (dx, dy) in enumerate(((11, -7), (7, -10), (1.6, -9))):
            f += dedo((cx + l * 10, cy + 11), (cx + l * dx, cy + dy + 2), CLARA["pel"], 2.4) if k != 1 else []
        f += man((cx + l * 10, cy + 12), CLARA["pel"], 4.4)
    return f


def titere(x, y, dir=1, man_p=None):
    """Títere de calcetín; (x, y) es la cabeza, man_p la mano que lo lleva."""
    v = "#57b94a"
    mx, my = man_p if man_p else (x - dir * 4, y + 18)
    f = tubo(f"M{mx} {my} Q{x-dir*8} {y+10} {x} {y}", v, 8.4)
    cab = [ruta("M-9 -6 C-2 -13 14 -8 16 -1 C18 5 8 9 -4 8 C-12 6 -12 -1 -9 -6 Z", f=v, s=LIÑA, sw=1.6),
           ruta("M0 3 Q8 5 15 2", s=LIÑA, sw=1.2), poli([(-6, -8), (-4, -16), (1, -9)], f="#ffd23f", s=LIÑA, sw=1.1),
           elipse(-1, -6, 3.6, 4, f=BRANCO, s=LIÑA, sw=1.1), elipse(0, -5.6, 1.7, 2, f=NEGRO), elipse(15, -3, 3.8, 3.6, f="#e2231a", s=LIÑA, sw=1.2)]
    return f + poner(cab, dx=x, dy=y, espello=True) if dir < 0 else f + poner(cab, dx=x, dy=y)


def conto_116_s4_3():
    f = aula116()
    f += nerea(22, 97, 56, sentada=True, mira=(1, 0), ollos="grandes", boca="sorriso", man_e=(14, 82), man_d=(32, 82), pe_e=(8, 95), pe_d=(38, 95))
    x, al = 66, 66
    cx, cy, e = cara_de(x, 97, al)
    g = clara(x, 97, al, man_d=(94, 66), man_e=(52, 74), braco=1.3, mira=(1, 0), boca="o")
    f += g + redondo(cx + 15.5, cy + 9, 3.6, CLARA["pel"], 1.2) if False else g
    f += titere(100, 46, 1, (94, 66)) + man((94, 66), CLARA["pel"], 4)
    f += liña("M118 40 q8 -3 14 0 M119 47 q9 0 15 2 M117 54 q8 3 13 6", "#6b6478", 1.8)
    f += [rrect(126, 90, 34, 7, 1, f="#c98f55", s=LIÑA, sw=1.3)] + castelo(143, 90, .82, negro=True)
    return f


def conto_116_s4_4():
    f = aula116()
    f += clara(24, 96, 58, mira=(1, -.2), ollos="grandes", boca="sorriso", man_e=(14, 74), man_d=(34, 74))
    f += nerea(108, 97, 68, man_e=(68, 70), man_d=(91, 58), braco=1.35, mira=(-1, -.3), boca="o")
    f += titere(62, 44, 1, (68, 70)) + man((68, 70), NEREA["pel"], 4)
    # el pañuelo, en la nariz roja del títere
    f += [poli([(73, 36), (84, 39), (91, 57), (84, 54), (77, 55)], f=BRANCO, s=LIÑA, sw=1.5)] + man((89, 57), NEREA["pel"], 4.2)
    f += liña("M58 24 l-3 -6 M68 22 l0 -7 M77 24 l4 -6", "#6b6478", 1.6)
    return f


def conto_116_s4_5():
    f = aula116()
    f += clara(28, 95, 64, man_d=(54, 68), man_e=(16, 76), braco=1.3, mira=(1, .6), boca="sorriso")
    f += mesa_c(30, 120, 80)
    f += [rrect(46, 24, 70, 54, 1, f=BRANCO, s=LIÑA, sw=1.6)] + dragon_verde(63, 70, .74, fume=False)
    f += [ruta("M86 62 L108 62 C107 74 88 74 86 62 Z", f="#3c8dd9", s=LIÑA, sw=1.5), elipse(97, 62, 11, 3, f="#f2a51c", s=LIÑA, sw=1.2)]
    f += liña("M83 46 q5 4 8 9 M87 42 q7 5 9 10", "#f28c28", 1.8)
    for x in (94, 102):
        f += liña(f"M{x} 56 q-4 -5 0 -9 q4 -4 0 -9", "#9aa3b0", 1.7)
    f += tubo("M54 68 L60 74", "#d8342c", 2.6) + man((54, 68), CLARA["pel"], 4)
    f += nerea(142, 95, 62, man_e=(134, 68), man_d=(146, 68), braco=1.2, mira=(-1, .2), ollos="risa", boca="aberta")
    f += golpes(140, 66, 11, "#f2a51c", 3, -140, -40)
    return f


def cunca_sopa(x, y):
    return [ruta(f"M{x-12} {y} L{x+12} {y} C{x+11} {y+13} {x-11} {y+13} {x-12} {y} Z", f="#3c8dd9", s=LIÑA, sw=1.6), elipse(x, y, 12, 3.4, f="#f2a51c", s=LIÑA, sw=1.3)]


def fideos(x, y, t=1.0):
    d = "M0 0 C-6 -3 -8 8 -13 5 M0 0 C-3 6 -9 4 -8 13 M0 0 C6 -3 8 8 13 5 M0 0 C3 6 9 4 8 13"
    return poner([ruta(d, s="#8a5a1f", sw=3.6), ruta(d, s="#ffe27a", sw=2)], e=t, dx=x, dy=y)


def conto_116_s4_6():
    f = aula116()
    f += mestre116(30, 96, 82, man_e=(34, 70), man_d=(56, 70), braco=1.15, mira=(1, 0), ollos="risa", boca="aberta", pe_e=(18, 96), pe_d=(48, 96))
    f += cunca_sopa(50, 68) + man((38, 72), MESTRE116["pel"], 4.2) + man((62, 72), MESTRE116["pel"], 4.2)
    f += clara(112, 97, 60, man_e=(90, 70), man_d=(124, 76), braco=1.35, mira=(-1, 0), ollos="risa", boca="aberta")
    f += titere(82, 46, -1, (90, 70)) + fideos(68, 47, 1.05) + man((90, 70), CLARA["pel"], 4)
    x, al = 142, 56
    cx, cy, e = cara_de(x, 96, al)
    f += nerea(x, 96, al, man_e=(cx - 4, cy + 11), man_d=(150, 76), braco=1.2, mira=(-1, 0), ollos="risa", boca="aberta")
    f += man((cx - 2, cy + 10), NEREA["pel"], 5)
    return f


# ------------------------------------------------------------ 117 · Iván
def mar(y=54, illas=True):
    f = fondo("#cfeaf7") + [rrect(0, y, 160, 100 - y, 0, f="#2f7fc4"), ruta(f"M0 {y} L160 {y}", s="#1f5a8f", sw=1.6)]
    if illas:
        f += [ruta(f"M108 {y} C114 {y-14} 128 {y-14} 134 {y} Z", f="#57a05a", s=LIÑA, sw=1.2), ruta(f"M134 {y} C140 {y-9} 150 {y-9} 156 {y} Z", f="#57a05a", s=LIÑA, sw=1.2)]
    return f


def ondiñas(pts, cor=BRANCO):
    f = []
    for a, b in pts:
        f += liña(f"M{a} {b} q4 -3 8 0 q4 3 8 0", cor, 1.4)
    return f


def onda(x, y, h, w=16):
    return [ruta(f"M{x-w/2} {y} C{x-w*.2} {y-h*.2} {x-w*.15} {y-h} {x+w*.12} {y-h} C{x+w*.42} {y-h} {x+w*.36} {y-h*.6} {x+w*.14} {y-h*.66} C{x+w*.2} {y-h*.3} {x+w*.3} {y-h*.1} {x+w/2} {y} Z", f="#6fc0e6", s="#1f5a8f", sw=1.4),
            ruta(f"M{x-w*.1} {y-h*.82} Q{x+w*.1} {y-h*1.06} {x+w*.3} {y-h*.86}", s=BRANCO, sw=2.4)]


def barco(x1=160, y=80, xiro=0, x0=-6, varanda=True):
    f = []
    if varanda:
        f += [rrect(x0, y - 9, x1 - x0 - 6, 3, 1, f=BRANCO, s=LIÑA, sw=1.2)]
        k = x0 + 8
        while k < x1 - 8:
            f += [rrect(k, y - 8, 2.4, 9, 0, f=BRANCO, s=LIÑA, sw=1)]
            k += 13
    f += [poli([(x0, y), (x1, y), (x1 - 12, y + 24), (x0, y + 24)], f=BRANCO, s=LIÑA, sw=1.9), poli([(x0, y + 8), (x1 - 4, y + 8), (x1 - 7, y + 13), (x0, y + 13)], f="#d8342c")]
    if xiro:
        a = math.radians(xiro)
        cx, cy = (x0 + x1) / 2, y
        polis = []
        for g in f:
            if g["t"] == "rrect":
                gx, gy, gw, gh = g["x"], g["y"], g["w"], g["h"]
                g = poli([(gx, gy), (gx + gw, gy), (gx + gw, gy + gh), (gx, gy + gh)], f=g.get("f"), s=g.get("s"), sw=g.get("sw", 1))
            polis.append(g)
        f = xirar([poner([g], dx=-cx, dy=-cy)[0] for g in polis], xiro, cx, cy)
    return f


def ivan(x, chan=96, alto=60, **kw):
    return neno(IVAN, x, chan, alto, **kw)


def nai117(x, chan=96, alto=82, **kw):
    cx, cy, e = cara_adulta(x, chan, alto, kw.get("inclina", 0))
    r = 17 * e
    f = neno(NAI117, x, chan, alto, **kw)
    top = cy - r * .55
    f += [ruta(f"M{cx-r*.8} {top} C{cx-r*.8} {top-r} {cx+r*.8} {top-r} {cx+r*.8} {top} Z", f="#e8c06a", s=LIÑA, sw=1.6),
          elipse(cx, top, r * 1.5, r * .24, f="#e8c06a", s=LIÑA, sw=1.6), rrect(cx - r * .76, top - r * .3, r * 1.52, r * .24, 1, f="#d8342c")]
    f += liña(f"M{cx-r*.9} {top+2} Q{cx-r*1.05} {cy+r*.7} {cx-r*.2} {cy+r*1.1} M{cx+r*.9} {top+2} Q{cx+r*1.05} {cy+r*.7} {cx+r*.2} {cy+r*1.1}", "#d8342c", 1.1)
    return f


def gaivota(x, chan, t=1.0, vira=False, pan=False, voa=False):
    """Gaviota mirando a la derecha (vira: a la izquierda)."""
    f = []
    if voa:
        f += [ruta("M-2 -12 C-8 -30 -22 -30 -30 -22 C-20 -22 -14 -14 -8 -8 Z", f="#c9d2de", s=LIÑA, sw=1.4)]
    else:
        f += [ruta("M-3 -5 L-4 0 M3 -5 L4 0 M-7 0 L-1 0 M1 0 L7 0", s="#f58a1f", sw=1.8)]
    f += [ruta("M-16 -14 C-10 -2 8 -2 10 -12 C10 -16 8 -18 6 -20 C2 -14 -6 -14 -16 -14 Z", f=BRANCO, s=LIÑA, sw=1.6),
          ruta("M-16 -14 C-8 -16 0 -13 4 -9 C-4 -5 -10 -8 -16 -14 Z", f="#aab4c0", s=LIÑA, sw=1.2),
          elipse(8, -20, 6.4, 6, f=BRANCO, s=LIÑA, sw=1.5), poli([(13, -22), (21, -19), (13, -17)], f="#ffb52e", s=LIÑA, sw=1), elipse(9.6, -21.4, 1.2, 1.4, f=NEGRO)]
    if voa:
        f += [ruta("M-2 -11 C-2 -30 -14 -38 -24 -33 C-14 -28 -8 -18 -6 -8 Z", f="#aab4c0", s=LIÑA, sw=1.4)]
    if pan:
        f += [ruta("M16 -21 C22 -26 29 -21 27 -16 C24 -12 17 -13 16 -17 Z", f="#e0a54a", s=LIÑA, sw=1.2)]
    return poner(f, e=t, dx=x, dy=chan, espello=vira)


def conto_117_s1_1():
    f = mar(52)
    f += nai117(42, 92, 78, man_e=(26, 30), man_d=(44, 56), braco=1.3, ollos="grandes", boca="o")
    f += man((26, 30), NAI117["pel"], 3.8)
    f += ivan(66, 94, 60, inclina=-7, man_e=(52, 70), man_d=(52, 74), braco=1.0, mira=(1, 1), ollos="preocupado", boca="o")
    # el abrazo: un brazo pasa por detrás de mamá y el otro por delante
    f += tubo("M57 66 Q42 60 31 66", IVAN["roupa"], 5.4) + man((30, 66), IVAN["pel"], 4.2)
    f += tubo("M60 70 Q52 78 42 70", IVAN["roupa"], 5.4) + man((42, 70), IVAN["pel"], 4.2)
    f += barco(108, 92, -8)
    for a, b in ((114, 80), (120, 72), (126, 84), (132, 76), (112, 66)):
        f += pinga(a, b, .6)
    f += onda(130, 100, 20, 30) + ondiñas(((136, 66), (100, 60))) + liña("M92 40 l0 -10 M100 44 l6 -8", "#6b6478", 1.6)
    return f


def conto_117_s1_2():
    f = mar(46, illas=False)
    for x, y in ((88, 72), (106, 64), (124, 72), (140, 62), (146, 86)):
        f += onda(x, y, 17, 18)
    x = 34
    f += ivan(x, 98, 68, man_d=(68, 54), man_e=(18, 74), braco=1.35, mira=(1, 0), ollos="grandes", boca="aberta")
    f += man_aberta(70, 50, .36, IVAN["pel"])
    f += barco(72, 83)
    f += gaivota(126, 34, .9, vira=True, voa=True)
    return f


def varanda_gaivota():
    return gaivota(100, 71, 1.35, vira=True)


def peto_ivan(x):
    """La mano metida en el bolsillo: pantalón con forma y solo un borde pequeño."""
    p = IVAN["pantalon"]
    f = [poli([(x - 9, 73), (x + 9, 73), (x + 8, 79.5), (x + 2.4, 80.5), (x, 77), (x - 2.4, 80.5), (x - 8, 79.5)], f=p, s=LIÑA, sw=1.5)]
    f += man((x - 6.4, 74.4), IVAN["pel"], 3.4)
    f += [poli([(x - 10, 75), (x - 2.8, 74.6), (x - 3, 79), (x - 8.4, 79.4)], f=p)]
    return f + liña(f"M{x-10} 75 Q{x-6} 77.6 {x-2.6} 74.4", "#ffd23f", 1.3)


def conto_117_s1_3():
    f = mar(50)
    x = 52
    f += ivan(x, 92, 70, man_e=(44, 74), man_d=(70, 70), braco=1.0, mira=(1, .1), ollos="risa", boca="aberta")
    f += peto_ivan(52)
    f += barco(132, 94) + gaivota(100, 85, 1.35, vira=True)
    f += ondiñas(((136, 66), (142, 80), (120, 58)))
    return f


def conto_117_s1_4():
    f = mar(50)
    x = 50
    f += ivan(x, 92, 70, man_e=(42, 74), man_d=(78, 50), braco=1.35, mira=(1, .1), ollos="abertos", boca="sorriso")
    f += peto_ivan(50)
    f += man_aberta(80, 46, .42, IVAN["pel"], dedos=2)
    f += barco(122, 94) + gaivota(110, 85, 1.05, vira=True)
    f += onda(136, 78, 8, 16) + onda(150, 92, 8, 16)
    return f


def conto_117_s1_5():
    f = mar(50, illas=False)
    f += [ruta("M100 100 C104 74 128 58 160 56 L160 100 Z", f="#f2d99a", s=LIÑA, sw=1.4), ruta("M146 66 Q142 44 146 30", s="#8a5a34", sw=4.4)]
    for d in ("M146 30 C136 20 126 24 122 32 C132 28 140 30 146 30 Z", "M146 30 C148 18 158 16 160 22 C154 22 150 26 146 30 Z", "M146 30 C154 30 160 36 160 44 C156 36 150 34 146 30 Z"):
        f += [ruta(d, f="#57a05a", s=LIÑA, sw=1.2)]
    f += ondiñas(((8, 64), (60, 58), (90, 70)))
    f += ivan(46, 98, 68, man_e=(16, 60), man_d=(78, 60), braco=1.4, mira=(1, -.6), ollos="pensa", boca="aberta")
    f += man_aberta(15, 56, .38, IVAN["pel"]) + man_aberta(80, 56, .38, IVAN["pel"], dedos=2)
    f += nai117(116, 98, 78, man_e=(104, 70), man_d=(128, 70), mira=(-1, .3), ollos="risa", boca="sorriso")
    f += barco(94, 84, varanda=False)
    return f


def conto_117_s1_6():
    f = fondo("#cfeaf7") + [rrect(0, 46, 160, 24, 0, f="#2f7fc4"), rrect(0, 66, 160, 34, 0, f="#f2d99a"), ruta("M0 66 Q40 62 80 66 Q120 70 160 66", s=BRANCO, sw=2.4)]
    f += ondiñas(((100, 52), (130, 58), (10, 54)))
    f += nai117(16, 94, 74, man_e=(6, 68), man_d=(24, 68), mira=(1, .3), ollos="risa", boca="aberta")
    f += ivan(50, 97, 62, man_e=(36, 70), man_d=(72, 62), braco=1.3, mira=(1, .3), ollos="grandes", boca="aberta")
    f += bocata(35, 67, -10, .6) + man((36, 72), IVAN["pel"], 3.6)
    f += dedo((72, 62), (82, 64), IVAN["pel"], 3.4) + man((72, 62), IVAN["pel"], 3.6)
    for x, y, pan in ((96, 80, False), (112, 98, False), (136, 75, True), (146, 97, False)):
        f += gaivota(x, y, .78, vira=True, pan=pan)
    return f


# ------------------------------------------------------------ 118 · Laura
LAURA = dict(pel="#e9ad84", pelo="cola", cor_pelo="#1f1a1a", roupa="#d8342c", puntos="#ffffff", pantalon="#e9ad84", zapatos="#e9ad84")
XOAN = dict(pel="#e9ad84", pelo="rizos", cor_pelo="#6b3f1c", roupa="#3f9a5e", pantalon="#e9ad84", zapatos="#e9ad84")
PAPA118 = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#5b3418", roupa="#fbfaf7", pantalon="#2f6fc4", zapatos="#eeb58d", curtas=True, manga_curta=True)
AREA, AREA_S = "#eec56e", "#a8762c"


def praia():
    return fondo("#bfe6f5") + [rrect(0, 40, 160, 16, 0, f="#3c9ad0"), ruta("M0 40 L160 40", s="#1f6a9a", sw=1.4), rrect(0, 56, 160, 44, 0, f="#f7e0a8"), ruta("M0 56 Q40 52 80 56 Q120 60 160 56", s=BRANCO, sw=2.4)]


def parasol(x, y, r, chan):
    f = tubo(f"M{x} {y} L{x} {chan}", "#a8a8b0", 2.4)
    for k, c in enumerate(("#d8342c", "#fbfaf7", "#d8342c", "#fbfaf7")):
        a, b = x - r + k * r / 2, x - r + (k + 1) * r / 2
        f += [ruta(f"M{x} {y-r*.62} Q{a} {y-r*.5} {a} {y} Q{(a+b)/2} {y-r*.16} {b} {y} Q{b} {y-r*.5} {x} {y-r*.62} Z", f=c, s=LIÑA, sw=1.4)]
    return f


def cubo_praia(x, y, xiro=0, t=1.0, cheo=False):
    """Cubo azul; (x, y) es el centro."""
    f = [ruta("M-10 -9 C-10 -22 10 -22 10 -9", s="#6b7280", sw=1.6), poli([(-11, -9), (11, -9), (8, 10), (-8, 10)], f="#2f7fe0", s=LIÑA, sw=1.7)]
    if cheo:
        f += [ruta("M-10 -9 C-7 -17 7 -17 10 -9 Z", f=AREA, s=AREA_S, sw=1.2)]
    f += [poli([(-12, -11), (12, -11), (11.4, -7.6), (-11.4, -7.6)], f="#63a8f0", s=LIÑA, sw=1.2)]
    return xirar(f, xiro, x, y, t)


def torre_area(x, chan, w=11, h=20):
    f = [poli([(x - w / 2, chan - h), (x + w / 2, chan - h), (x + w / 2, chan), (x - w / 2, chan)], f=AREA, s=AREA_S, sw=1.5)]
    d = w / 5
    f += [poli([(x - w / 2 - 1, chan - h), (x - w / 2 - 1, chan - h - 4), (x - w / 2 + d * 1.4, chan - h - 4), (x - w / 2 + d * 1.4, chan - h - 2), (x - d * .7, chan - h - 2), (x - d * .7, chan - h - 4),
                (x + d * .7, chan - h - 4), (x + d * .7, chan - h - 2), (x + w / 2 - d * 1.4, chan - h - 2), (x + w / 2 - d * 1.4, chan - h - 4), (x + w / 2 + 1, chan - h - 4), (x + w / 2 + 1, chan - h)], f=AREA, s=AREA_S, sw=1.3)]
    return f


def castelo_area(x, chan, h=20, w=11, paso=17):
    """Castillo con exactamente cuatro torres."""
    f = [rrect(x - paso * 1.5, chan - h * .5, paso * 3, h * .5, 1, f="#e0b45c", s=AREA_S, sw=1.4)]
    for k in range(4):
        f += torre_area(x + (k - 1.5) * paso, chan, w, h if k in (0, 3) else h + 7)
    return f + [ruta(f"M{x-4} {chan} L{x-4} {chan-6} C{x-4} {chan-11} {x+4} {chan-11} {x+4} {chan-6} L{x+4} {chan} Z", f="#a8762c", s=AREA_S, sw=1)]


def cuncha(x, y, t=1.0):
    f = [ruta("M-9 1 C-11 -12 11 -12 9 1 L3 5 L-3 5 Z", f="#f59ac0", s=LIÑA, sw=1.5), ruta("M0 4 L0 -8 M0 4 L-5 -6 M0 4 L5 -6", s="#c2567f", sw=1.1)]
    return poner(f, e=t, dx=x, dy=y)


def laura(x, chan, alto=62, sent=False, **kw):
    return (sentado if sent else neno)(LAURA, x, chan, alto, **kw)


def xoan(x, chan, alto=50, sent=False, **kw):
    return (sentado if sent else neno)(XOAN, x, chan, alto, **kw)


def xoan_durmindo(x, y, t=1.0):
    """Tumbado sobre una toalla, dormido; (x, y) es el centro del cuerpo."""
    f = [rrect(-30, 4, 60, 9, 3, f="#8fd3f0", s=LIÑA, sw=1.3)]
    f += tubo("M8 2 L26 4", XOAN["pel"], 5.4) + tubo("M8 6 L26 9", XOAN["pel"], 5.4)
    f += [ruta("M-14 -5 C-4 -8 8 -4 13 0 L12 9 C4 9 -8 9 -14 8 Z", f=XOAN["roupa"], s=LIÑA, sw=1.5)]
    f += cabeza_de(XOAN, -21, -2, 11, "pechados", "sorriso") + tubo("M-10 0 Q-2 8 4 5", XOAN["pel"], 4.4)
    return poner(f, e=t, dx=x, dy=y)


def letra_z(x, y, t=1.0):
    return liña(f"M{x} {y} L{x+5*t} {y} L{x} {y+6*t} L{x+5*t} {y+6*t}", "#5b6472", 1.6)


def conto_118_s2_1():
    f = praia()
    f += parasol(142, 36, 22, 84) + xoan_durmindo(134, 80, .85) + letra_z(122, 56) + letra_z(130, 47, .8)
    f += laura(22, 94, 64, inclina=8, man_d=(48, 64), man_e=(14, 74), braco=1.4, mira=(1, .8), ollos="risa", boca="aberta")
    f += castelo_area(62, 96, 22, 10, 15)
    f += man((47, 66), LAURA["pel"], 4.4) + cubo_praia(96, 90, 0, .75)
    f += pinga(40, 38, .5) + pinga(8, 44, .45)
    return f


def conto_118_s2_2():
    f = praia()
    for x, h in ((60, 14), (112, 16)):
        f += torre_area(x, 95, 11, h)
    f += [poli([(66, 96), (74, 82), (82, 88), (90, 80), (98, 90), (108, 96)], f=AREA, s=AREA_S, sw=1.5)]
    f += xirar(torre_area(0, 0, 10, 14), -70, 52, 92) + xirar(torre_area(0, 0, 10, 14), 64, 124, 90)
    f += xoan(88, 87, 54, man_e=(68, 45), man_d=(108, 45), braco=1.3, pe_e=(80, 86), pe_d=(97, 86), ollos="risa", boca="aberta")
    for a, b, r in ((66, 80, 6), (72, 86, 5), (106, 84, 6.4), (114, 78, 4), (60, 74, 3), (120, 68, 2.4), (74, 72, 2.4), (102, 74, 3)):
        f += redondo(a, b, r, "#f2d28a", 1, AREA_S)
    x, al = 26, 64
    cx, cy, e = cara_de(x, 96, al)
    f += laura(x, 96, al, man_e=(20, 70), man_d=(42, 70), braco=1.1, mira=(1, .2), ollos="enfadado", boca="triste")
    f += [elipse(cx, cy + 2, 13, 11.6, f="#e23c3266")] + liña(f"M{cx-18} {cy-16} l4 4 M{cx+18} {cy-16} l-4 4 M{cx} {cy-21} l0 5", "#d8342c", 1.8)
    f += cubo_praia(31, 72, 0, .8) + man((22, 71), LAURA["pel"], 4) + man((40, 71), LAURA["pel"], 4)
    return f


def conto_118_s2_3():
    f = praia()
    f += [elipse(58, 27, 54, 25, f=BRANCO, s="#8b93a7", sw=2), elipse(48, 56, 3.6, 3.6, f=BRANCO, s="#8b93a7", sw=1.5), elipse(40, 63, 2.4, 2.4, f=BRANCO, s="#8b93a7", sw=1.3)]
    f += parasol(40, 22, 20, 40) + xoan_durmindo(36, 35, .7) + letra_z(56, 16, .8)
    f += castelo_area(84, 44, 11, 6, 8) + cabeza_de(LAURA, 94, 20, 8, "abertos", "sorriso", (-.6, 1))
    f += laura(24, 99, 52, man_d=(34, 78), man_e=(14, 82), mira=(.5, -1), ollos="pensa", boca="recta")
    f += xoan(128, 98, 52, man_e=(116, 78), man_d=(140, 78), mira=(-1, 0), ollos="grandes", boca="o")
    return f


def conto_118_s2_4():
    f = praia()
    f += torre_area(86, 96, 24, 34)
    f += laura(40, 97, 68, inclina=8, man_d=(72, 54), man_e=(30, 76), braco=1.5, mira=(1, .6), ollos="risa", boca="aberta")
    f += cuncha(86, 54, 1.0) + man((73, 55), LAURA["pel"], 4.2)
    f += sentado(XOAN, 130, 96, 56, inclina=-6, man_e=(120, 84), man_d=(142, 84), braco=1.1, mira=(-1, -.2), ollos="grandes", boca="o", pe_e=(116, 95), pe_d=(142, 95))
    f += golpes(85, 50, 13, "#f2a51c", 5, -170, -10)
    return f


def conto_118_s2_5():
    f = praia()
    f += castelo_area(74, 97, 34, 11, 13)
    f += laura(28, 96, 60, man_d=(50, 74), man_e=(16, 76), braco=1.3, mira=(1, .4), ollos="risa", boca="aberta")
    f += man((50, 74), LAURA["pel"], 4.2)
    x, al = 132, 52
    cx, cy, e = cara_de(x, 96, al)
    f += xoan(x, 96, al, man_e=(112, 66), man_d=(148, 74), braco=1.35, mira=(-1, .3), ollos="risa", boca="aberta")
    f += cuncha(112, 62, 1.4) + man((113, 68), XOAN["pel"], 4) + cubo_praia(149, 84, 0, .75, cheo=True) + man((148, 73), XOAN["pel"], 3.8)
    cx2, cy2, e2 = cara_de(28, 96, 60)
    for a, b in ((cx, cy + 2), (cx2, cy2 + 2)):
        f += [elipse(a + d, b + h, .9, .9, f="#c99236") for d, h in ((-2, 0), (1, 1), (3, -1), (0, -2))]
    return f


def conto_118_s2_6():
    f = praia()
    f += laura(140, 80, 52, man_e=(128, 62), man_d=(152, 62), mira=(-1, .2), ollos="risa", boca="aberta")
    f += castelo_area(124, 98, 16, 9, 13)
    x = 36
    f += neno(PAPA118, x, 97, 84, man_e=(8, 44), man_d=(66, 38), braco=1.15, pe_e=(28, 95), pe_d=(56, 82), ollos="grandes", boca="o", mira=(-1, -.2), inclina=-4)
    f += cubo_praia(59, 82, -8, 1.05)
    f += liña("M70 86 q4 5 0 10 M72 70 q6 6 2 12", "#6b6478", 1.8)
    f += xoan(86, 96, 50, man_e=(68, 68), man_d=(104, 68), braco=1.35, mira=(-1, -.2), ollos="grandes", boca="aberta")
    return f


# ------------------------------------------------------------ 119 · Cris
def fondo_mar(y=80):
    f = fondo("#8fd0ee") + [rrect(0, y, 160, 100 - y, 0, f="#f2d99a"), ruta(f"M0 {y} Q40 {y-4} 80 {y} Q120 {y+4} 160 {y}", s="#b98f4a", sw=1.6)]
    for x, h in ((8, 30), (152, 36)):
        f += tubo(f"M{x} {y+4} C{x-8} {y-h*.3} {x+8} {y-h*.6} {x} {y-h}", "#3f9a4e", 3.4)
    for x, w in ((24, 12), (138, 10)):
        f += [ruta(f"M{x-w} {y+10} C{x-w} {y} {x+w} {y} {x+w} {y+10} Z", f="#9aa3b0", s=LIÑA, sw=1.3)]
    return f


CR = "#e8392f"


def cangrexo_c(x, y, t=1.0, ollos="abertos", boca="sorriso", mira=(0, 0), pinzas=((-22, -14), (22, -14)), cuncha_az=True, xiro=0):
    """Cris; (x, y) es el centro del cuerpo. La concha azul en la cabeza."""
    f = []
    for l in (-1, 1):
        for k, (dx, dy) in enumerate(((20, 2), (21, 8), (17, 14))):
            f += tubo(f"M{l*10} {3+k*2} Q{l*dx} {-2+k*5} {l*(dx+3)} {dy+4}", CR, 2.6)
    for l, (px, py) in zip((-1, 1), pinzas):
        f += tubo(f"M{l*11} -2 Q{l*20} {0} {px} {py}", CR, 3.2)
        f += [ruta(f"M{px} {py+3} C{px-8} {py+1} {px-7} {py-9} {px-1} {py-9} L{px} {py-3} L{px+2} {py-9} C{px+8} {py-8} {px+8} {py+1} {px} {py+3} Z", f=CR, s=LIÑA, sw=1.4)]
    f += [elipse(0, 2, 15, 11, f=CR, s=LIÑA, sw=1.8)]
    if cuncha_az:
        f += [ruta("M-9 -8 C-10 -19 10 -19 9 -8 Q0 -6 -9 -8 Z", f="#2f7fe0", s=LIÑA, sw=1.5), ruta("M0 -8 L0 -16 M0 -8 L-5 -14 M0 -8 L5 -14", s="#9ed0ee", sw=1)]
    for l in (-1, 1):
        ex, ey = l * 6, -4
        f += [elipse(ex, ey, 4.4, 4.6, f=BRANCO, s=LIÑA, sw=1.2)]
        if ollos == "espiral":
            f += [ruta(f"M{ex} {ey} C{ex+1.4} {ey-1} {ex+1.6} {ey+1.6} {ex-.4} {ey+1.8} C{ex-3} {ey+1.6} {ex-2.6} {ey-2.8} {ex+.4} {ey-2.8} C{ex+3.6} {ey-2.6} {ex+3.6} {ey+3} {ex} {ey+3.2}", s=LIÑA, sw=.9)]
        elif ollos == "risa":
            f += [ruta(f"M{ex-2.6} {ey+1} Q{ex} {ey-2.6} {ex+2.6} {ey+1}", s=LIÑA, sw=1.6)]
        else:
            f += [elipse(ex + mira[0] * 1.6, ey + mira[1] * 1.6, 2, 2.4, f=NEGRO), elipse(ex + mira[0] * 1.6 + .6, ey + mira[1] * 1.6 - .8, .6, .6, f=BRANCO)]
    if boca == "aberta":
        f += [ruta("M-5 4 Q0 13 5 4 Z", f="#8f1d2c", s=LIÑA, sw=1.2)]
    elif boca == "o":
        f += [elipse(0, 6.4, 2.4, 2.8, f="#8f1d2c", s=LIÑA, sw=1)]
    else:
        f += [ruta("M-4 5 Q0 8.4 4 5", s=LIÑA, sw=1.4)]
    f += [elipse(-9.4, 4, 2, 1.3, f="#ff9d8f"), elipse(9.4, 4, 2, 1.3, f="#ff9d8f")]
    return poner(f, e=t, dx=x, dy=y)


def golfinho(x, y, t=1.0, vira=False, boca="sorriso", xiro=0):
    """Delfín mirando a la derecha; (x, y) es el centro."""
    c = "#8d9bb0"
    f = [ruta("M-30 2 L-42 -10 L-36 2 L-42 13 Z", f=c, s=LIÑA, sw=1.6),
         ruta("M-32 3 C-24 -18 8 -22 24 -8 L26 0 C14 14 -14 14 -32 3 Z", f=c, s=LIÑA, sw=1.8),
         ruta("M-22 6 C-8 10 10 8 24 1 C14 13 -10 14 -22 6 Z", f="#e6ecf3"),
         ruta("M-8 -15 C-6 -28 4 -30 8 -28 C2 -24 4 -18 6 -15 Z", f=c, s=LIÑA, sw=1.5),
         ruta("M-2 6 C-4 18 4 22 8 20 C4 16 6 12 8 7 Z", f=c, s=LIÑA, sw=1.4)]
    if boca == "aberta":
        f += [ruta("M22 -7 L40 -10 C40 -7 38 -5 34 -4 L22 -1 Z", f=c, s=LIÑA, sw=1.6),
              poli([(22, -1), (34, -4), (36, 10), (22, 5)], f="#c2506a", s=LIÑA, sw=1.2),
              ruta("M21 3 L36 10 C36 13 32 14 28 12 L18 8 Z", f=c, s=LIÑA, sw=1.6)]
    else:
        f += [ruta("M22 -6 C30 -6 38 -3 40 0 C36 4 28 2 24 1 Z", f=c, s=LIÑA, sw=1.6)]
    f += [elipse(15, -7, 3, 3.4, f=BRANCO, s=LIÑA, sw=1), elipse(16, -6.6, 1.7, 2, f=NEGRO)]
    return poner(f, e=t, dx=x, dy=y, espello=vira)


POLBO = "#9a62c4"


def brazo_polbo(d, g=6):
    return tubo(d, POLBO, g)


def cabeza_polbo(x, y, t=1.0, ollos="abertos", boca="sorriso", mira=(0, 0)):
    f = [ruta("M-16 8 C-24 -30 24 -30 16 8 C8 14 -8 14 -16 8 Z", f=POLBO, s=LIÑA, sw=1.8), elipse(-8, -16, 3, 2, f="#c79ae6"), elipse(-2, -19, 2, 1.4, f="#c79ae6")]
    for l in (-1, 1):
        f += [elipse(l * 6.4, -3, 5, 5.6, f=BRANCO, s=LIÑA, sw=1.2)]
        if ollos == "cruzados":
            f += [elipse(l * 3.6, -2, 2.2, 2.6, f=NEGRO)]
        else:
            f += [elipse(l * 6.4 + mira[0] * 2, -3 + mira[1] * 2, 2.4, 2.8, f=NEGRO), elipse(l * 6.4 + mira[0] * 2 + .8, -4 + mira[1] * 2, .7, .7, f=BRANCO)]
    f += [ruta("M-5 6 Q0 10 5 6", s=LIÑA, sw=1.5)] if boca == "sorriso" else [elipse(0, 7, 3, 3, f="#5a2a55", s=LIÑA, sw=1.1)]
    return poner(f, e=t, dx=x, dy=y)


def conto_119_s3_1():
    f = fondo_mar()
    f += golfinho(102, 28, 1.2, vira=True)
    f += cangrexo_c(48, 70, 1.15, mira=(1, -1), boca="o", pinzas=((-24, -18), (24, -18)))
    f += liña("M32 90 l-2 5 M48 91 l0 6 M64 90 l2 5", "#b98f4a", 2)
    f += burbullas([(76, 56, 2.6), (84, 48, 3.4)])
    return f


def conto_119_s3_2():
    f = fondo_mar()
    f += [ruta("M62 96 C62 84 98 84 98 96 Z", f="#2f7fe0", s=LIÑA, sw=1.6), ruta("M80 96 L80 87 M80 96 L70 89 M80 96 L90 89", s="#9ed0ee", sw=1.2)]
    g = []
    for l in (-1, 1):
        for dx, dy in ((10, 0), (17, 2), (22, 8)):
            g += tubo(f"M{80+l*dx*.7} 68 Q{80+l*(dx+8)} {56+dy} {80+l*(dx+6)} {42+dy*1.6}", CR, 3.4)
        g += tubo(f"M{80+l*17} 74 Q{80+l*32} 76 {80+l*38} 68", CR, 4)
        px = 80 + l * 40
        g += [ruta(f"M{px} 69 C{px-9} 67 {px-8} 55 {px-1} 55 L{px} 62 L{px+2} 55 C{px+9} 56 {px+9} 67 {px} 69 Z", f=CR, s=LIÑA, sw=1.5)]
    f += g + [elipse(80, 74, 22, 14, f=CR, s=LIÑA, sw=2), elipse(80, 70, 15, 7, f="#ffb0a0")]
    # la cara, boca abajo
    for l in (-1, 1):
        f += [elipse(80 + l * 9, 79, 5.6, 5.8, f=BRANCO, s=LIÑA, sw=1.3), elipse(80 + l * 9, 77.4, 2.6, 3, f=NEGRO)]
    f += [elipse(80, 71, 3.4, 3.4, f="#8f1d2c", s=LIÑA, sw=1.2)]
    f += burbullas([(40, 60, 5), (34, 40, 3.4), (52, 26, 4.4), (80, 18, 3), (112, 28, 5), (124, 48, 3.6), (130, 66, 4.6), (64, 34, 2.4), (100, 46, 2.6)])
    f += liña("M46 92 q-6 -4 -4 -12 M114 92 q6 -4 4 -12", "#6b6478", 1.8)
    return f


def conto_119_s3_3():
    f = fondo_mar()
    x, y = 46, 52
    # ocho brazos: siete al fondo y el octavo levanta a Cris
    for d in ("M36 58 C18 60 14 74 6 74", "M38 60 C28 70 28 84 14 88", "M42 62 C40 76 42 86 32 94", "M47 62 C52 76 46 86 54 94",
              "M52 61 C62 72 58 86 70 90", "M34 54 C22 48 16 52 10 44", "M36 48 C28 38 20 36 20 26"):
        f += brazo_polbo(d, 5.4)
    f += brazo_polbo("M56 58 C74 82 108 88 112 62", 6.6)
    f += cabeza_polbo(x, y, 1.3, mira=(1, 0))
    f += cangrexo_c(112, 46, 1.05, ollos="espiral", boca="o", pinzas=((-22, -16), (22, -16)), xiro=0)
    f += frecha("M128 26 C144 30 148 44 144 54", [(142, 61), (139, 52), (149, 53)], "#2367a8", 2.4)
    return f


def pata(x, y, t=1.0):
    f = tubo(f"M{x} {y} L{x+12*t} {y-7*t} L{x+19*t} {y+9*t}", CR, 4.4 * t)
    return f + redondo(x + 12 * t, y - 7 * t, 2.6 * t, CR, 1.2)


def conto_119_s3_4():
    f = fondo_mar()
    f += cangrexo_c(46, 74, 1.4, mira=(1, .8), boca="sorriso", pinzas=((-22, -10), (16, -20)))
    f += tubo("M62 80 L78 70 L88 90", CR, 5) + redondo(78, 70, 3.2, CR, 1.3)
    f += pensa(115, 28, 36, 23, desde=(66, 52), dentro=pata(100, 30, 1.5) + frecha("M100 14 L128 14", [(135, 14), (126, 9), (126, 19)], "#2367a8", 2.4))
    return f


def conto_119_s3_5():
    f = fondo_mar(76)
    f += golfinho(40, 34, 1.15, boca="aberta")
    f += cangrexo_c(112, 72, 1.15, ollos="risa", boca="aberta", pinzas=((-24, -14), (24, -14)))
    for a, b, r in ((70, 90, 6), (80, 86, 4.6), (60, 94, 4), (86, 93, 5), (50, 91, 2.6)):
        f += redondo(a, b, r, "#f7e6bc", 1.1, "#b98f4a")
    f += liña("M56 62 l22 0 M50 72 l28 0 M60 81 l20 0", "#2367a8", 2.2)
    f += frecha("M138 92 L150 92", [(157, 92), (149, 87), (149, 97)], "#2367a8", 2.2)
    return f


def conto_119_s3_6():
    f = fondo_mar()
    f += golfinho(132, 26, .8, vira=True, boca="aberta")
    x, y = 62, 44
    # un gran nudo con las ocho puntas asomando
    puntas = ("M50 72 C36 66 28 72 22 62", "M48 80 C34 82 28 92 16 88", "M58 84 C52 94 44 96 36 95", "M68 86 C70 96 80 98 86 94",
              "M76 82 C88 86 92 96 104 92", "M78 74 C92 76 100 72 104 62", "M72 64 C86 62 88 52 98 48", "M52 64 C38 58 38 48 28 44")
    for d in puntas:
        f += brazo_polbo(d, 5.4)
    for d in ("M46 70 C50 92 84 90 78 70 C74 54 46 62 52 78 C58 90 80 78 70 66", "M56 62 C40 70 48 90 64 86 C84 82 86 64 72 62",
              "M50 78 C62 68 72 80 80 76", "M58 58 C66 70 52 74 62 84"):
        f += brazo_polbo(d, 5.4)
    f += cabeza_polbo(x, y, 1.3, ollos="cruzados", boca="o")
    f += cangrexo_c(134, 74, .95, ollos="risa", boca="aberta", pinzas=((0, 12), (22, -16)))
    f += liña("M118 54 l-4 -4 M152 54 l4 -4", "#6b6478", 1.8)
    return f


# ------------------------------------------------------------ 120 · Brais
MESTRA120 = dict(tipo="adulta", pel="#f6c39a", pelo="mono", cor_pelo="#f2c94c", roupa="#fbfaf7", falda="#d8577a", pantalon="#f6c39a", zapatos="#5a3a2a")


def mestra120(x, chan=96, alto=82, **kw):
    f = neno(MESTRA120, x, chan, alto, **kw)
    e = alto / 130.0
    hy = chan - 44 * e
    for dx, dy in ((-7, 1), (2, 6), (9, 0), (-2, -3), (-10, 9), (8, 9)):
        f += redondo(x + dx * e * 1.3, hy + dy * e * 1.3, 2.6 * e, "#ffd23f", .6) + [elipse(x + dx * e * 1.3, hy + dy * e * 1.3, .9 * e, .9 * e, f=BRANCO)]
    return f


def brais(x, chan, alto=58, **kw):
    return neno(BRAIS, x, chan, alto, **kw)


def postal(x, y, asp, w=20, xiro=0, lentes=False):
    """Postal con la foto de un personaje; (x, y) es su centro."""
    h = w * 1.15
    f = [rrect(x - w / 2, y - h / 2, w, h, 1.2, f=BRANCO, s=LIÑA, sw=1.5), rrect(x - w / 2 + 2, y - h / 2 + 2, w - 4, h - 4, 0, f="#9ed0ee")]
    r = w * .27
    f += cabeza_de(asp, x, y + h * .06, r, "abertos", "sorriso")
    if lentes:
        for l in (-1, 1):
            f.append(elipse(x + l * r * .38, y + h * .06, r * .3, r * .29, s="#f2b200", sw=1.3))
    return f


def bolsa(x, y, t=1.0):
    """Bolsa de tela; (x, y) es el centro de la boca."""
    f = [ruta("M-8 0 C-10 -14 10 -14 8 0", s="#8a6a3a", sw=2.4),
         ruta("M-15 0 L15 0 L18 22 C8 27 -8 27 -18 22 Z", f="#d9b77a", s=LIÑA, sw=1.7), ruta("M-15 3 L15 3", s="#8a6a3a", sw=1.2)]
    return poner(f, e=t, dx=x, dy=y)


def de_costas(asp, x, chan, alto=46):
    """Un niño visto de espaldas."""
    e = alto / 92.0
    cy = chan - 71 * e
    r = 20 * e
    f = neno(asp, x, chan, alto, man_e=(x - 9 * e * 2, chan - 40 * e), man_d=(x + 16 * e, chan - 52 * e))
    if asp["pelo"] == "coletas":
        f += redondo(x - r, cy + r * .2, r * .45, asp["cor_pelo"], 1.5) + redondo(x + r, cy + r * .2, r * .45, asp["cor_pelo"], 1.5)
    return f + redondo(x, cy, r * 1.04, asp["cor_pelo"], 1.8) + liña(f"M{x} {cy-r} Q{x+2} {cy-r*.4} {x} {cy}", LIÑA, .8)


def cabalete(x, y, cor):
    f = tubo(f"M{x-9} {y+26} L{x-4} {y} M{x+9} {y+26} L{x+4} {y}", "#a8703c", 1.8)
    return f + [rrect(x - 11, y - 8, 22, 22, 1, f=BRANCO, s=LIÑA, sw=1.4), elipse(x - 3, y, 5, 4, f=cor), elipse(x + 4, y + 5, 4, 5, f="#ffd23f")]


def aula120():
    return fondo("#fdeecb") + chao(70, "#d2a06a", "#9a6c3c")


def perchero(x, y):
    f = [rrect(x - 14, y, 28, 5, 1.5, f="#a8703c", s=LIÑA, sw=1.3)]
    return f + [ruta(f"M{x+2} {y+6} C{x-10} {y+12} {x-8} {y+28} {x-10} {y+36} L{x+12} {y+36} C{x+10} {y+28} {x+12} {y+12} {x+2} {y+6} Z", f="#8fd3f0", s=LIÑA, sw=1.4)]


def conto_120_s4_1():
    f = aula120()
    f += perchero(14, 30)
    for x, cor in ((50, "#e2574c"), (74, "#3f9a5e"), (98, "#2f7fe0")):
        f += cabalete(x, 34, cor)
    for x, asp in ((50, NEREA), (74, NENO_A), (98, NENA_B)):
        f += de_costas(asp, x, 97, 42)
    f += brais(20, 97, 60, man_d=(30, 74), man_e=(9, 74), mira=(1, -.2), ollos="grandes", boca="o")
    f += mestra120(143, 97, 82, man_e=(128, 62), man_d=(150, 66), braco=1.2, mira=(-1, .6), boca="sorriso")
    f += bolsa(126, 70, .95) + postal(126, 55, BRAIS, 20, 0) + man((127, 66), MESTRA120["pel"], 3.8)
    f += []
    return f


def conto_120_s4_2():
    f = aula120()
    x, al = 52, 76
    cx, cy, e = cara_de(x, 98, al)
    r = 20 * e
    f += brais(x, 98, al, man_e=(cx - 5, cy + r * .68), man_d=(cx + 5, cy + r * .68), braco=1.2, mira=(1, -.2), ollos="grandes", boca="recta")
    f += redondo(cx - r * .72, cy + r * .42, r * .3, BRAIS["pel"], 1.4) + redondo(cx + r * .72, cy + r * .42, r * .3, BRAIS["pel"], 1.4)
    f += bochechas(cx, cy, e)
    f += man((cx - 5.4, cy + r * .68), BRAIS["pel"], 5.6) + man((cx + 5.4, cy + r * .68), BRAIS["pel"], 5.6)
    f += nerea(122, 97, 68, man_e=(98, 70), man_d=(136, 74), braco=1.3, mira=(-1, 0), ollos="pensa", boca="o")
    f += pincel((98, 70), (88, 58)) + man((98, 70), NEREA["pel"], 4)
    return f


def lume(x, chan, t=1.0):
    f = tubo("M-17 -3 L15 -9", "#8a5a34", 5) + tubo("M17 -3 L-15 -9", "#8a5a34", 5)
    f += [ruta("M0 -40 C8 -30 18 -22 12 -10 C8 -2 -8 -2 -12 -10 C-18 -22 -6 -24 -8 -34 C-2 -30 -2 -34 0 -40 Z", f="#f26b1f", s=LIÑA, sw=1.5),
          ruta("M0 -28 C6 -20 10 -14 6 -9 C2 -5 -4 -5 -7 -9 C-10 -15 -1 -18 0 -28 Z", f="#ffd23f")]
    for dx in (-18, -9, 0, 9, 18):
        f += [elipse(dx, 0 - (1 if dx else -1), 6, 4, f="#9aa3b0", s=LIÑA, sw=1.3)]
    for dx in (-14, 14):
        f += [elipse(dx, -6, 4.4, 3, f="#868f9c", s=LIÑA, sw=1.1)]
    return poner(f, e=t, dx=x, dy=chan)


def noite_patio():
    f = fondo("#24315c") + [rrect(0, 72, 160, 28, 0, f="#4f6a4a"), ruta("M0 72 L160 72", s="#2f4530", sw=2)]
    for a, b in ((14, 10), (40, 20), (66, 8), (96, 16), (124, 7), (150, 22), (108, 30)):
        f += estrela(a, b, 2, "#ffe27a")
    return f


def adulto_sentado(asp, x, chan, alto, **kw):
    f = [rrect(x - 11, chan - 16, 22, 4, 1, f="#a8703c", s=LIÑA, sw=1.2), rrect(x - 9, chan - 13, 3, 13, 0, f="#a8703c", s=LIÑA, sw=1), rrect(x + 6, chan - 13, 3, 13, 0, f="#a8703c", s=LIÑA, sw=1)]
    return f + sentado(asp, x, chan, alto, **kw)


def conto_120_s4_3():
    f = noite_patio()
    f += adulto_sentado(PAPA114, 14, 95, 66, man_e=(6, 74), man_d=(26, 72), mira=(1, .3), ollos="abertos", pe_e=(6, 95), pe_d=(24, 95))
    f += adulto_sentado(NAI117, 40, 95, 64, man_e=(32, 74), man_d=(50, 72), mira=(1, .3), pe_e=(34, 95), pe_d=(50, 95))
    f += lume(74, 93, 1.2)
    f += brais(108, 92, 56, inclina=5, man_e=(92, 52), man_d=(122, 60), braco=1.3, pe_e=(94, 84), pe_d=(116, 91), mira=(1, -.1), ollos="grandes", boca="aberta")
    f += mestra120(143, 96, 80, man_e=(131, 60), man_d=(152, 60), braco=1.2, mira=(-1, .3), ollos="risa", boca="sorriso")
    f += bolsa(141, 58, .8) + man((131, 59), MESTRA120["pel"], 3.6) + man((151, 59), MESTRA120["pel"], 3.6)
    f += liña("M88 92 q-5 2 -5 6 M122 96 q5 -1 7 2", BRANCO, 1.6) + nota_m(90, 34, "#ffd23f") + nota_m(118, 26, BRANCO)
    return f


def conto_120_s4_4():
    f = noite_patio()
    f += lume(16, 80, .6)
    f += brais(42, 97, 60, man_d=(68, 60), man_e=(30, 74), braco=1.35, mira=(1, 0), ollos="risa", boca="aberta")
    x, al = 100, 62
    f += nerea(x, 97, al, man_e=(82, 66), man_d=(114, 66), braco=1.25, mira=(-1, 0), ollos="grandes", boca="aberta")
    f += postal(74, 52, NEREA, 24, -6, lentes=True) + man((69, 63), BRAIS["pel"], 4) + man((82, 64), NEREA["pel"], 3.8)
    f += mestra120(140, 97, 82, man_e=(126, 60), man_d=(150, 60), braco=1.2, mira=(-1, .3), ollos="risa", boca="sorriso")
    f += bolsa(138, 60, .95) + postal(134, 55, NENO_A, 10) + bolsa(138, 60, .95)[1:] + man((126, 60), MESTRA120["pel"], 3.6) + man((150, 60), MESTRA120["pel"], 3.6)
    return f


def debuxo_mono(x, y, w, h):
    """El dibujo: la maestra con un moño más alto que las llamas y una postal encima."""
    f = [rrect(x, y, w, h, 1, f=BRANCO, s=LIÑA, sw=1.6)]
    cx = x + w * .36
    base = y + h * .93
    hy = y + h * .66
    f += [poli([(cx - w * .16, base), (cx + w * .16, base), (cx + w * .07, hy + h * .08), (cx - w * .07, hy + h * .08)], f="#d8577a", s=LIÑA, sw=1.1)]
    f += redondo(cx, hy, w * .13, "#f6c39a", 1.1)
    f += [elipse(cx - w * .045, hy, w * .016, w * .022, f=NEGRO), elipse(cx + w * .045, hy, w * .016, w * .022, f=NEGRO), ruta(f"M{cx-w*.06} {hy+w*.05} Q{cx} {hy+w*.1} {cx+w*.06} {hy+w*.05}", s=LIÑA, sw=1)]
    yy = hy - w * .15
    for k, r in enumerate((.14, .125, .11, .095)):
        f += redondo(cx, yy - k * h * .11, w * r, "#f2c94c", 1.1)
    top = yy - 3 * h * .11 - w * .095
    f += [rrect(cx - w * .12, top - h * .09, w * .24, h * .11, .6, f="#9ed0ee", s=LIÑA, sw=1)] + redondo(cx, top - h * .035, w * .025, "#f6c39a", .6)
    f += lume(x + w * .77, base, w / 110.0)
    return f


def conto_120_s4_5():
    f = noite_patio()
    f += lume(146, 94, 1.0)
    f += mestra120(110, 96, 78, man_e=(100, 68), man_d=(122, 62), mira=(1, .3), ollos="grandes", boca="o")
    # la hoja, por detrás de la espalda
    f += [poli([(6, 58), (34, 52), (40, 82), (12, 88)], f=BRANCO, s=LIÑA, sw=1.6)]
    f += redondo(20, 66, 4.6, "#f2c94c", 1) + redondo(21, 74, 4, "#f6c39a", 1) + [poli([(18, 77), (26, 77), (28, 84), (18, 84)], f="#d8577a", s=LIÑA, sw=.8)] + redondo(19, 59.6, 3.4, "#f2c94c", 1)
    x, al = 50, 64
    f += brais(x, 97, al, man_e=(32, 76), man_d=(78, 54), braco=1.35, mira=(-1, 0), ollos="risa", boca="sorriso")
    f += man((32, 76), BRAIS["pel"], 4.2) + dedo((78, 54), (88, 52), BRAIS["pel"], 3.6) + man((78, 54), BRAIS["pel"], 4)
    return f


def conto_120_s4_6():
    f = noite_patio()
    f += mestra120(34, 97, 82, man_e=(50, 70), man_d=(54, 44), braco=1.2, mira=(1, 0), ollos="risa", boca="aberta")
    f += debuxo_mono(52, 8, 60, 80) + man((53, 44), MESTRA120["pel"], 4.2) + man((53, 72), MESTRA120["pel"], 4.2)
    f += liña("M12 30 q-4 5 0 10 M20 18 q-3 3 -1 7", BRANCO, 1.5)
    f += brais(136, 97, 60, man_e=(126, 74), man_d=(146, 74), mira=(-1, -.2), ollos="pechados", boca="sorriso")
    return f


NOTAS = {
    "conto_114_s2": ("Papá fai unha coroa de escuma.", "Samuel non a ve.", "O rei no espello.",
                     "O pato coroado.", "Dous reis na bañeira.", "A veciña fai unha reverencia."),
    "conto_115_s3": ("O arroz cae ao chan.", "Varren entre todos.", "Sofía conta os pratos.",
                     "Falta unha culler.", "A culler no seu sitio.", "A mestra co cazo."),
    "conto_116_s4": ("Clara tapa os ollos.", "O dragón está arrefriado.", "O castelo negro.",
                     "O pano para o dragón.", "O dragón quenta a sopa.", "Bigote de fideos."),
    "conto_117_s1": ("O barco salta.", "Cinco ondas.", "A gaivota na varanda.",
                     "Dúas ondas.", "Cinco e dous.", "As gaivotas e o pan."),
    "conto_118_s2": ("Un castelo de catro torres.", "Xoán salta enriba.", "Xoán durmía.",
                     "Unha cuncha na torre.", "Un castelo máis alto.", "Papá co pé no caldeiro."),
    "conto_119_s3": ("Cris mira o golfiño.", "Cris do revés.", "O polbo dálle a volta.",
                     "As patas dobran de lado.", "Cris corre de lado.", "O polbo faise un nó."),
    "conto_120_s4": ("A mestra garda postais.", "Brais garda o segredo.", "A fogueira e a bolsa.",
                     "A postal de Nerea.", "O debuxo escondido.", "Un moño altísimo."),
}
ESCENAS = {f"{c}_{i}": (globals()[f"{c}_{i}"], n) for c, ns in NOTAS.items() for i, n in enumerate(ns, 1)}
