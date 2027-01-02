#!/usr/bin/env python3
"""Láminas dos contos 070 a 076 (de 2 a 3 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import sol_grande, gota_auga, lavabo, baneira, escuma, banquino
from debuxos_23_a import cr, cr_sentada, bigote
from debuxos_23_d import prado

# ------------------------------------------------------------ personaxes
LUCAS = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#3f9a5e", abrigo=True, pantalon="#334155", botas="#e2574c", zapatos="#e2574c")
AVO_LUC = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#f7f3e3", chaleco="#2f6fc4", pantalon="#4b5563", zapatos="#3f2b1e", gorro="#8c5b2b")

MARTINA = dict(pel="#f6c39a", pelo="mono", cor_pelo="#6e4426", roupa="#f5c443", puntos="#e2574c", pantalon="#3c5a80", zapatos="#d94f43")
PAPA_MAR = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#94a3b8", pantalon="#334155", zapatos="#3f2b1e")

SARA = dict(pel="#f6c39a", pelo="monos", cor_pelo="#6e4426", roupa="#f7f3e3", peto="#f472b6", pantalon="#f472b6", zapatos="#9d174d")
MAMA_SAR = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa=BRANCO, pantalon="#3c5a80", zapatos="#5a3a2a", sombreiro="#e2c275")
PAPA_SAR = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#d4a017", roupa="#4b9c5c", pantalon="#334155", zapatos="#3f2b1e")

NELA73 = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#1f1a1a", roupa="#f97316", pantalon="#f97316", zapatos="#c2410c")
AVO_NEL = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#e2e8f0", roupa="#60a5fa", pantalon="#4b5563", zapatos="#3f2b1e")

ANXO = dict(pel="#f6c39a", pelo="punta", cor_pelo="#6e4426", roupa="#3b82f6", raias="#93c5fd", pantalon="#3b82f6", zapatos="#1d4ed8")
LAIA = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#6e4426", roupa="#f472b6", vestido=True, zapatos="#f6c39a")

PAULA = dict(pel="#f4be94", pelo="curto", cor_pelo="#5b3418", roupa="#4f9b5e", vestido=True, zapatos="#f4be94")
AVO_PAU = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa=BRANCO, pantalon="#475569", zapatos="#5a3a2a", gorro="#2f6fc4")

LARA = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#4a2c1a", roupa="#e2574c", puntos=BRANCO, vestido=True, zapatos="#7f1d1d")
PAPA_LAR = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#f7f3e3", mandil="#8c5b2b", pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def pisco(x, y, t=1.0, voando=False, espello=False, as_abertas=False):
    f = [elipse(0, 0, 5.8, 4.4, f="#7a5a42", s=LIÑA, sw=1.1),
         elipse(2.6, .6, 3.6, 3.2, f="#ea580c"),
         elipse(4.6, -2.5, 3.0, 2.8, f="#7a5a42", s=LIÑA, sw=1.1),
         poli([(7.2, -2.7), (10.2, -1.8), (7.2, -1.1)], f="#1f2937"),
         elipse(5.4, -3.0, .75, .75, f=NEGRO)]
    if voando or as_abertas:
        f += [poli([(-2, -1), (-11, -9), (-3, -6)], f="#5c4033", s=LIÑA, sw=1.0),
              poli([(0, -2), (7, -11), (5, -3)], f="#5c4033", s=LIÑA, sw=1.0)]
    else:
        f.append(ruta("M-1.5 4.2 L-2 7.5 M1.8 4.2 L2.2 7.5", s="#3f2b1e", sw=1.1))
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def comedeiro(x, y):
    return [ruta(f"M{x} {y-22} L{x} {y-8}", s="#4a2c1a", sw=1.5),
            poli([(x - 13, y - 4), (x, y - 13), (x + 13, y - 4)], f="#9a3412", s=LIÑA, sw=1.3),
            rrect(x - 10, y - 4, 20, 12, 1, f="#c9a87e", s=LIÑA, sw=1.2),
            rrect(x - 12, y + 6, 24, 3.5, 1, f="#8c5b2b", s=LIÑA, sw=1.2),
            elipse(x - 3, y + 5, 1.5, 1.0, f="#f5c443"), elipse(x + 2, y + 5, 1.5, 1.0, f="#eab308")]


def berce(x, y, w=48, h=28, ollos="pechados", boca="sorriso"):
    f = [rrect(x, y, w, h, 3, f="#deb887", s=LIÑA, sw=1.5),
         rrect(x + 3, y + 10, w - 6, h - 13, 2, f="#dbeafe", s=LIÑA, sw=1.1)]
    for dx in range(8, w - 4, 7):
        f.append(ruta(f"M{x+dx} {y+2} L{x+dx} {y+h-2}", s="#a67c52", sw=1.4))
    # cabeza do bebé no berce
    bx, by = x + 16, y + 10
    f += [elipse(bx, by, 7.2, 6.6, f="#f6c39a", s=LIÑA, sw=1.3)]
    if ollos == "pechados":
        f += [ruta(f"M{bx-3.8} {by-1} Q{bx-2.2} {by+1} {bx-0.6} {by-1} M{bx+0.6} {by-1} Q{bx+2.2} {by+1} {bx+3.8} {by-1}", s=LIÑA, sw=1.1)]
    else:
        f += [elipse(bx - 2.4, by - 1, 1.2, 1.4, f=NEGRO), elipse(bx + 2.4, by - 1, 1.2, 1.4, f=NEGRO)]
    if boca == "triste":
        f.append(ruta(f"M{bx-2.5} {by+4} Q{bx} {by+1.8} {bx+2.5} {by+4}", s=LIÑA, sw=1.2))
    elif boca == "o":
        f.append(elipse(bx, by + 3.2, 1.8, 2.0, f="#7f1d1d"))
    else:
        f.append(ruta(f"M{bx-2.2} {by+2.8} Q{bx} {by+4.2} {bx+2.2} {by+2.8}", s=LIÑA, sw=1.0))
    return f


def nota(x, y, t=1.0, cor="#e2574c"):
    return poner([elipse(-2, 4, 2.8, 2.0, f=cor), ruta("M.5 4 L.5 -6 L5 -4", s=cor, sw=1.6)], e=t, dx=x, dy=y)


def nino(x, y, ovos=3):
    f = [ruta(f"M{x-13} {y} Q{x} {y+11} {x+13} {y} Q{x} {y+4} {x-13} {y} Z", f="#8c5b2b", s=LIÑA, sw=1.4),
         ruta(f"M{x-10} {y+2} Q{x} {y+6} {x+10} {y+2}", s="#5c3a1a", sw=1.0)]
    pos = [(-4.8, -.8), (0, -2.0), (4.8, -.8)][:ovos]
    for dx, dy in pos:
        f.append(elipse(x + dx, y + dy, 3.2, 4.0, f="#7dd3fc", s=LIÑA, sw=.9))
    return f


def pedra(x, y, rx=9, ry=6.5):
    return [elipse(x, y, rx, ry, f="#94a3b8", s=LIÑA, sw=1.3),
            elipse(x - rx * .25, y - ry * .25, rx * .35, ry * .25, f="#cbd5e1")]


def espello_bano(x, y, w=42, h=28):
    return [rrect(x, y, w, h, 3, f="#e0f2fe", s="#94a3b8", sw=2.0),
            ruta(f"M{x+6} {y+22} L{x+18} {y+6} M{x+14} {y+22} L{x+22} {y+11}", s="#ffffffcc", sw=2.0)]


def cepillo(x, y, cor="#3f9a5e", xiro=0, t=1.0):
    f = [rrect(-10, -1.6, 20, 3.2, 1.2, f=cor, s=LIÑA, sw=1.1),
         rrect(5, -5.0, 5.5, 3.6, .6, f=BRANCO, s=LIÑA, sw=.9)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def crocodilo(x, y, w=78):
    f = [rrect(x, y, w, 12, 5, f="#4f9b5e", s=LIÑA, sw=1.4),
         elipse(x + w - 4, y + 4, 14, 7.5, f="#4f9b5e", s=LIÑA, sw=1.4),
         elipse(x + w - 2, y - 1, 2.2, 2.2, f=BRANCO, s=LIÑA, sw=.9),
         elipse(x + w - 1.5, y - 1, .9, .9, f=NEGRO)]
    for dx in range(2, 18, 4):
        f.append(poli([(x + w - 8 + dx, y + 7), (x + w - 6 + dx, y + 11), (x + w - 4 + dx, y + 7)], f=BRANCO, s=LIÑA, sw=.6))
    return f


def roda_muino(x, y, r=14, xiro=0):
    f = [rrect(x - 2, y, 4, 22, 1, f="#8c5b2b", s=LIÑA, sw=1.2)]
    palas = [elipse(0, 0, r * .8, r * .8, f="#f5c443", s=LIÑA, sw=1.3)]
    for k in range(6):
        ang = k * 60 + xiro
        p = [rrect(-2, -r - 3, 4, 7, 1, f="#e2574c", s=LIÑA, sw=1.0)]
        palas += xiro_formas(p, ang, 0, 0)
    palas.append(elipse(0, 0, 3.0, 3.0, f=BRANCO, s=LIÑA, sw=1.0))
    return f + poner(palas, dx=x, dy=y)


def corda_roupa(y=40):
    return [rrect(16, y, 6, 56, 1, f="#b9773f", s=LIÑA, sw=1.3),
            rrect(138, y, 6, 56, 1, f="#b9773f", s=LIÑA, sw=1.3),
            ruta(f"M22 {y+4} Q80 {y+10} 138 {y+4}", s="#4a2c1a", sw=1.5)]


def vestido_boneca(x, y, t=1.0, molhado=False, sucio=False, dobrado=False):
    if dobrado:
        return poner([rrect(-8, -5, 16, 10, 2, f="#60a5fa", s=LIÑA, sw=1.3),
                      ruta("M-8 0 L8 0", s="#1d4ed8", sw=1.1)], e=t, dx=x, dy=y)
    f = [poli([(-6, -9), (6, -9), (11, 9), (-11, 9)], f="#60a5fa", s=LIÑA, sw=1.3),
         elipse(0, -9, 3.8, 1.8, f="#1e40af")]
    if sucio:
        f += [elipse(-4, 4, 3.2, 2.0, f="#8c5b2b"), elipse(4, 2, 2.6, 1.8, f="#8c5b2b")]
    if molhado:
        f += gota_auga(-8, 11, .55) + gota_auga(6, 12, .55)
    return poner(f, e=t, dx=x, dy=y)


def pinza_madeira(x, y, t=1.0):
    return poner([rrect(-3.2, -9, 6.4, 18, 1.5, f="#d4a35a", s=LIÑA, sw=1.2),
                  ruta("M-3.2 0 L3.2 0 M0 -9 L0 9", s="#7a4c21", sw=1.1)], e=t, dx=x, dy=y)


# ============================================================ 070 · O pisco e o comedeiro
def conto_070_s2_1():
    f = prado() + [rrect(94, 10, 12, 84, 2, f="#8a5a2b", s=LIÑA, sw=1.4),
                   ruta("M100 28 L138 22", s="#8a5a2b", sw=5.5)] + comedeiro(126, 44)
    f += pisco(108, 22, 1.0, espello=True)
    f += adulta(AVO_LUC, 36, 94, 84, ((24, 58), (22, 70)), ((50, 58), (62, 66)), mira=(1, .1), boca="sorriso")
    f += [rrect(58, 62, 14, 16, 3, f="#d6c5a3", s=LIÑA, sw=1.2)]
    f += cr(LUCAS, 86, 94, 50, man_e=(72, 68), man_d=(112, 46), mira=(1, -.3), boca="aberta", ollos="risa")
    return f


def conto_070_s2_2():
    f = prado() + [rrect(153, 0, 8, 94, 2, f="#8a5a2b", s=LIÑA, sw=1.4), ruta("M96 22 L156 18", s="#8a5a2b", sw=5.0)] + comedeiro(128, 42)
    f += pisco(110, 26, 1.0, voando=True, espello=True) + pisco(140, 16, .8, voando=True, espello=True)
    f += adulta(AVO_LUC, 30, 94, 84, ((18, 58), (18, 68)), ((42, 56), (34, 34)), mira=(1, 0), boca="recta")
    f += cr(LUCAS, 78, 92, 50, man_e=(64, 62), man_d=(92, 62), mira=(1, -.4), boca="aberta", brazos="arriba")
    f += liñas("M54 84 L42 84 M52 78 L44 78", "#3f9a5e", 1.5)
    return f


def conto_070_s2_3():
    f = prado() + [rrect(153, 0, 8, 94, 2, f="#8a5a2b", s=LIÑA, sw=1.4), ruta("M96 22 L156 18", s="#8a5a2b", sw=5.0)] + comedeiro(128, 42)
    f += pisco(116, 20, 1.0, voando=True, espello=True)
    f += adulta(AVO_LUC, 32, 94, 84, ((20, 58), (18, 68)), ((44, 56), (34, 42)), mira=(1, 0), boca="o")
    f += cr(LUCAS, 78, 88, 50, man_e=(66, 68), man_d=(94, 58), mira=(1, -.3), boca="aberta")
    f += dedo((94, 58), (104, 48), LUCAS["pel"], 2.3) + lua_icona(140, 94, 22, ollos="abertos", cabeza=-8)
    return f


def conto_070_s2_4():
    f = prado() + [rrect(153, 0, 8, 94, 2, f="#8a5a2b", s=LIÑA, sw=1.4), ruta("M96 22 L156 18", s="#8a5a2b", sw=5.0)] + comedeiro(128, 42)
    f += pedra(36, 90, 16, 8) + pedra(78, 90, 14, 7)
    f += adulta(AVO_LUC, 36, 94, 78, ((24, 62), (26, 74)), ((48, 62), (46, 74)), cadeira=(36, 80), mira=(1, 0), boca="recta")
    f += cr_sentada(LUCAS, 78, 94, 48, man_e=(70, 78), man_d=(86, 78), mira=(1, -.2), boca="recta")
    return f


def conto_070_s2_5():
    f = prado() + [rrect(153, 0, 8, 94, 2, f="#8a5a2b", s=LIÑA, sw=1.4), ruta("M96 22 L156 18", s="#8a5a2b", sw=5.0)] + comedeiro(128, 42)
    f += pisco(126, 42, 1.15, espello=True)
    f += pedra(36, 90, 16, 8) + pedra(78, 90, 14, 7)
    f += adulta(AVO_LUC, 36, 94, 78, ((24, 62), (26, 74)), ((48, 62), (46, 74)), cadeira=(36, 80), mira=(1, -.2), boca="sorriso")
    f += cr_sentada(LUCAS, 78, 94, 48, man_e=(70, 78), man_d=(86, 78), mira=(1, -.3), boca="sorriso", ollos="grandes")
    f += lua_icona(128, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_070_s2_6():
    f = prado() + [rrect(153, 0, 8, 94, 2, f="#8a5a2b", s=LIÑA, sw=1.4), ruta("M96 22 L156 18", s="#8a5a2b", sw=5.0)] + comedeiro(128, 42) + pisco(126, 42, .95, espello=True)
    f += pedra(36, 90, 16, 8) + pedra(84, 90, 14, 7)
    f += adulta(AVO_LUC, 36, 94, 78, ((24, 62), (26, 74)), ((48, 62), (46, 74)), cadeira=(36, 80), mira=(1, 0), boca="triste", ollos="pechados")
    f += [elipse(36, 46, 3.0, 2.2, f="#ef4444")]
    f += cr_sentada(LUCAS, 84, 94, 48, man_e=(76, 78), man_d=(92, 78), mira=(-1, -.1), boca="aberta", ollos="risa")
    return f


# ============================================================ 071 · O segredo de Martiña
def conto_071_s3_1():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + berce(84, 66, 48, 28, ollos="abertos", boca="o")
    f += cr(MARTINA, 44, 95, 52, man_e=(28, 62), man_d=(60, 62), mira=(1, 0), boca="aberta", brazos="arriba")
    f += nota(64, 52, 1.15) + nota(74, 42, 1.35)
    f += lua_icona(144, 94, 22, ollos="pechados", cabeza=-8)
    return f


def conto_071_s3_2():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + berce(88, 66, 48, 28, ollos="pechados", boca="triste")
    f += cr(MARTINA, 46, 95, 52, man_e=(38, 68), man_d=(54, 68), mira=(1, 0), boca="aberta")
    f += palmas(46, 62, MARTINA["pel"], .2) + golpes(46, 56, 9, "#e2574c", 4, -150, -30)
    return f


def conto_071_s3_3():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA_MAR, 96, 95, 76, ((84, 60), (82, 70)), ((108, 60), (112, 70)), cadeira=(94, 80), mira=(-1, .1), boca="sorriso")
    f += cr(MARTINA, 60, 95, 50, man_e=(48, 72), man_d=(78, 56), mira=(1, -.3), boca="o")
    f += liñas("M76 50 L82 48", "#3b82f6", 1.5)
    return f


def conto_071_s3_4():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + berce(88, 66, 48, 28, ollos="abertos", boca="sorriso")
    f += cr_sentada(MARTINA, 52, 95, 50, man_e=(40, 76), man_d=(64, 76), mira=(1, 0), boca="sorriso", ollos="pechados")
    f += nota(68, 64, .65, "#3b82f6") + nota(76, 60, .65, "#3b82f6")
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_071_s3_5():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + berce(98, 66, 48, 28, ollos="pechados", boca="sorriso")
    f += cr_sentada(MARTINA, 38, 95, 48, man_e=(28, 76), man_d=(38, 62), mira=(1, 0), boca="o")
    f += dedo((38, 62), (38, 56), MARTINA["pel"], 2.0)
    f += adulta(PAPA_MAR, 74, 95, 76, ((62, 60), (74, 46)), ((86, 60), (88, 70)), cadeira=(74, 80), mira=(1, 0), boca="o")
    return f


def conto_071_s3_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += adulta(PAPA_MAR, 96, 95, 84, ((82, 54), (92, 42)), ((110, 54), (100, 42)), mira=(-1, 0), boca="o", ollos="grandes")
    f += mh((92, 42), PAPA_MAR["pel"], 3.4) + mh((100, 42), PAPA_MAR["pel"], 3.4)
    f += cr(MARTINA, 48, 95, 50, man_e=(36, 74), man_d=(62, 62), mira=(1, -.1), boca="o")
    f += [rrect(58, 66, 13, 15, 2, f="#d4a35a", s=LIÑA, sw=1.2), rrect(57, 63, 15, 4, 1, f="#e2574c", s=LIÑA, sw=1.1)]
    f += lua_icona(140, 94, 22, ollos="abertos", cabeza=-8)
    return f


# ============================================================ 072 · O niño de Sara
def conto_072_s4_1():
    f = prado() + [elipse(118, 60, 26, 18, f="#4f9b5e", s=LIÑA, sw=1.5), elipse(106, 64, 16, 12, f="#3f874d")]
    f += nino(112, 62, ovos=3)
    f += adulta(MAMA_SAR, 34, 94, 84, ((22, 58), (20, 68)), ((46, 58), (52, 68)), mira=(1, .1), boca="sorriso")
    f += cr(SARA, 74, 94, 50, man_e=(62, 72), man_d=(96, 62), mira=(1, -.1), boca="o", ollos="grandes")
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_072_s4_2():
    f = prado() + [elipse(118, 60, 26, 18, f="#4f9b5e", s=LIÑA, sw=1.5)] + nino(112, 62, ovos=3)
    f += pisco(112, 46, 1.25, as_abertas=True, espello=True)
    f += adulta(MAMA_SAR, 42, 94, 84, ((30, 58), (28, 68)), ((54, 58), (64, 68)), mira=(1, 0), boca="o")
    f += cr(SARA, 72, 94, 50, man_e=(58, 68), man_d=(84, 70), mira=(1, -.2), boca="o", ollos="grandes")
    return f


def conto_072_s4_3():
    f = prado() + [elipse(124, 58, 22, 16, f="#4f9b5e", s=LIÑA, sw=1.4)] + nino(120, 60, ovos=2) + pisco(120, 55, 1.05, espello=True)
    # valla baixa de madeira
    for vx in (20, 38, 56, 74):
        f.append(rrect(vx, 72, 6, 22, 1, f="#b9773f", s=LIÑA, sw=1.2))
    f.append(rrect(16, 78, 68, 5, 1, f="#c9a87e", s=LIÑA, sw=1.1))
    f += adulta(MAMA_SAR, 36, 94, 82, ((24, 58), (22, 68)), ((48, 58), (54, 68)), mira=(1, 0), boca="sorriso")
    f += cr(SARA, 62, 94, 48, man_e=(50, 74), man_d=(74, 72), mira=(1, -.1), boca="sorriso")
    return f


def conto_072_s4_4():
    f = prado() + [elipse(126, 56, 20, 14, f="#4f9b5e", s=LIÑA, sw=1.3)] + nino(122, 58, ovos=1) + pisco(122, 53, .9, espello=True)
    f += adulta(MAMA_SAR, 28, 94, 78, ((18, 62), (16, 72)), ((38, 62), (42, 72)), cadeira=(28, 80), mira=(1, .1), boca="sorriso")
    f += cr_sentada(SARA, 60, 94, 50, man_e=(54, 68), man_d=(66, 68), mira=(1, -.1), boca="recta")
    # tres pedras grandes e redondas
    f += pedra(96, 90, 7.5, 5.5) + pedra(112, 90, 7.5, 5.5) + pedra(128, 90, 7.5, 5.5)
    f += lua_icona(146, 92, 20, ollos="abertos", cabeza=-8)
    return f


def conto_072_s4_5():
    f = prado()
    # niño de bufanda de raias coas 3 pedras ben claras
    f += [elipse(80, 88, 28, 9, f="#e2574c", s=LIÑA, sw=1.5),
          elipse(80, 88, 21, 5.8, f="#85c26f", s="#f5c443", sw=1.5)]
    f += pedra(68, 86, 6.8, 5.0) + pedra(80, 85, 6.8, 5.0) + pedra(92, 86, 6.8, 5.0)
    f += cr_sentada(SARA, 80, 78, 48, man_e=(56, 68), man_d=(104, 68), mira=(0, .1), boca="aberta", ollos="risa")
    return f


def conto_072_s4_6():
    f = prado()
    f += [elipse(98, 88, 26, 8.5, f="#e2574c", s=LIÑA, sw=1.4), elipse(98, 88, 19, 5.2, f="#85c26f")]
    f += adulta(PAPA_SAR, 98, 94, 80, ((78, 62), (90, 70)), ((118, 62), (106, 70)), cadeira=(98, 80), mira=(0, 0), boca="o")
    cx, cy, e = cabeza_de(98, 94, 80)
    f += franxa(cx, cy, e, "#d4a017")
    f += pedra(98, 70, 7.2, 5.4)
    f += cr(SARA, 42, 94, 50, man_e=(30, 72), man_d=(54, 68), mira=(1, 0), boca="aberta", ollos="risa")
    return f


# ============================================================ 073 · A escuma de Nela
def conto_073_s1_1():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + espello_bano(58, 14, 46, 30)
    f += lavabo(80, 94, 54, 38) + banquino(80, 96, 32, 14)
    f += adulta(AVO_NEL, 128, 95, 84, ((116, 58), (112, 68)), ((140, 58), (144, 68)), mira=(-1, .1), boca="o")
    cx, cy, e = cabeza_de(128, 95, 84)
    f += bigote(cx, cy, e, "#e2e8f0")
    f += cr(NELA73, 80, 82, 48, man_e=(66, 56), man_d=(94, 56), mira=(0, .1), boca="o", ollos="grandes")
    # montaña de escuma branca ata os cóbados tapando as mans
    f += escuma(66, 56, 1.35) + escuma(80, 54, 1.55) + escuma(94, 56, 1.35)
    f += lua_icona(24, 94, 22, ollos="abertos", cabeza=8)
    return f


def conto_073_s1_2():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + espello_bano(58, 14, 46, 30)
    f += escuma(72, 24, .7) + escuma(92, 30, .65)
    f += lavabo(80, 94, 54, 38) + banquino(80, 96, 32, 14)
    f += adulta(AVO_NEL, 130, 95, 84, ((118, 58), (114, 66)), ((142, 58), (144, 68)), mira=(-1, .1), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(130, 95, 84)
    f += bigote(cx, cy, e, "#e2e8f0")
    f += cr(NELA73, 80, 82, 48, man_e=(60, 52), man_d=(100, 52), mira=(0, 0), boca="aberta", brazos="arriba")
    f += escuma(56, 46, .55) + escuma(104, 46, .55) + escuma(44, 86, .6) + escuma(110, 90, .55)
    return f


def conto_073_s1_3():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + espello_bano(58, 14, 46, 30) + lavabo(80, 94, 54, 38)
    # chorro de auga fino saíndo da billa
    f += [ruta("M80 50 L80 64", s="#38bdf8", sw=2.6)]
    f += banquino(80, 96, 32, 14)
    f += cr(NELA73, 80, 82, 48, man_e=(72, 60), man_d=(88, 60), mira=(0, .2), boca="sorriso")
    f += adulta(AVO_NEL, 128, 95, 84, ((110, 58), (94, 56)), ((140, 58), (144, 68)), mira=(-1, .2), boca="sorriso")
    cx, cy, e = cabeza_de(128, 95, 84)
    f += bigote(cx, cy, e, "#e2e8f0")
    f += gota_auga(88, 56, .65, "#f472b6")
    return f


def conto_073_s1_4():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + espello_bano(58, 14, 46, 30) + lavabo(80, 94, 54, 38) + banquino(80, 96, 32, 14)
    f += cr(NELA73, 80, 82, 48, man_e=(76, 58), man_d=(84, 58), mira=(0, .1), boca="sorriso")
    f += escuma(80, 58, .75)
    f += adulta(AVO_NEL, 128, 95, 84, ((116, 58), (124, 58)), ((140, 58), (132, 58)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(128, 95, 84)
    f += bigote(cx, cy, e, "#e2e8f0")
    f += escuma(128, 58, .65)
    return f


def conto_073_s1_5():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + espello_bano(58, 14, 46, 30) + lavabo(80, 94, 54, 38) + banquino(80, 96, 32, 14)
    f += cr(NELA73, 80, 82, 48, man_e=(64, 54), man_d=(96, 54), mira=(0, 0), boca="aberta", ollos="risa")
    f += mh((64, 54), NELA73["pel"], 3.2) + mh((96, 54), NELA73["pel"], 3.2)
    f += adulta(AVO_NEL, 128, 95, 84, ((112, 60), (102, 62)), ((140, 58), (144, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(128, 95, 84)
    f += bigote(cx, cy, e, "#e2e8f0")
    f += [rrect(94, 62, 16, 12, 2, f="#3b82f6", s=LIÑA, sw=1.2)]
    return f


def conto_073_s1_6():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + baneira(120, 96, 62, 22)
    f += adulta(AVO_NEL, 76, 95, 84, ((60, 54), (56, 44)), ((92, 54), (96, 44)), mira=(1, -.1), boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(76, 95, 84)
    f += bigote(cx, cy, e, "#e2e8f0")
    # pastilla de xabón voando cara á bañeira
    f += [rrect(112, 48, 12, 7.5, 3, f="#f9a8d4", s=LIÑA, sw=1.2)] + liñas("M98 44 Q110 38 118 46", "#38bdf8", 1.5)
    f += cr(NELA73, 30, 95, 48, man_e=(18, 76), man_d=(48, 66), mira=(1, -.2), boca="aberta", ollos="risa")
    f += dedo((48, 66), (62, 60), NELA73["pel"], 2.3)
    return f


# ============================================================ 074 · O tren do cepillo
def conto_074_s2_1():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + espello_bano(58, 14, 46, 30)
    f += cr(ANXO, 52, 95, 50, man_e=(40, 74), man_d=(64, 74), mira=(-1, 0), boca="recta")
    f += cr(LAIA, 102, 95, 62, man_e=(82, 62), man_d=(114, 72), mira=(-1, .1), boca="sorriso")
    f += cepillo(76, 62, "#e2574c", -20, 1.0)
    f += banquino(134, 96, 26, 12) + lua_icona(134, 84, 20, ollos="abertos", cabeza=-8)
    return f


def conto_074_s2_2():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68)
    # zapatilla co cepillo dentro
    f += [rrect(68, 84, 26, 11, 5, f="#f59e0b", s=LIÑA, sw=1.4), rrect(68, 78, 12, 10, 3, f="#fbbf24", s=LIÑA, sw=1.2)]
    f += cepillo(80, 70, "#3f9a5e", -75, 1.0)
    f += cr(ANXO, 42, 95, 50, man_e=(30, 74), man_d=(56, 74), mira=(1, .1), boca="o")
    f += cr(LAIA, 112, 95, 62, man_e=(86, 66), man_d=(124, 72), mira=(-1, .1), boca="o")
    f += lua_icona(140, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_074_s2_3():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + espello_bano(58, 14, 46, 30)
    f += cr(LAIA, 98, 95, 64, man_e=(84, 54), man_d=(112, 72), mira=(-1, 0), boca="aberta", ollos="risa")
    f += cepillo(92, 54, "#e2574c", 0, 1.0) + escuma(94, 55, .45) + nota(76, 42, .85, "#e2574c")
    f += cr(ANXO, 46, 95, 50, man_e=(34, 74), man_d=(58, 74), mira=(1, -.1), boca="o")
    return f


def conto_074_s2_4():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + espello_bano(58, 14, 46, 30)
    f += cr(ANXO, 58, 95, 52, man_e=(46, 74), man_d=(66, 62), mira=(0, 0), boca="aberta")
    f += cepillo(66, 62, "#3f9a5e", 15, 1.05) + escuma(62, 62, .45)
    f += cr(LAIA, 108, 95, 62, man_e=(90, 62), man_d=(120, 72), mira=(-1, 0), boca="sorriso")
    f += dedo((90, 62), (76, 62), LAIA["pel"], 2.3)
    return f


def conto_074_s2_5():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68) + espello_bano(44, 14, 72, 34)
    f += cr(ANXO, 66, 95, 56, man_e=(52, 74), man_d=(82, 64), mira=(0, -.1), boca="sorriso", ollos="risa")
    f += cepillo(84, 64, "#3f9a5e", -35, 1.05) + escuma(66, 66, .4)
    f += cr(LAIA, 114, 95, 62, mira=(-1, 0), boca="sorriso", ollos="risa")
    return f


def conto_074_s2_6():
    f = cuarto("#e0f2fe", "#cbd5e1", "#94a3b8", y=68)
    # crocodilo verde longuísimo con moitos dentes brancos
    f += crocodilo(26, 82, 86)
    f += cr_sentada(ANXO, 94, 84, 48, man_e=(82, 66), man_d=(106, 74), mira=(1, .3), boca="o")
    f += cepillo(108, 76, "#3f9a5e", 10, .95)
    f += cr_sentada(LAIA, 134, 95, 56, boca="aberta", ollos="risa")
    return f


# ============================================================ 075 · O vaso furado
def conto_075_s3_1():
    f = prado() + [rrect(16, 78, 36, 16, 3, f="#60a5fa", s=LIÑA, sw=1.4), elipse(34, 78, 17, 4, f="#38bdf8")]
    f += roda_muino(114, 72, 14)
    f += adulta(AVO_PAU, 30, 94, 82, ((18, 58), (16, 68)), ((42, 58), (48, 68)), mira=(1, .1), boca="sorriso")
    f += cr(PAULA, 76, 94, 50, man_e=(64, 72), man_d=(88, 68), mira=(1, 0), boca="recta")
    f += [rrect(87, 64, 9, 10, 1.2, f="#dbeafe", s=LIÑA, sw=1.1)]
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_075_s3_2():
    f = prado() + [rrect(14, 78, 34, 16, 3, f="#60a5fa", s=LIÑA, sw=1.4)] + roda_muino(124, 72, 14)
    # rastro de pingas no chan desde o barreño ata Paula
    for gx in (54, 64, 74, 84, 94):
        f += gota_auga(gx, 93, .55)
    f += adulta(AVO_PAU, 30, 94, 82, ((18, 58), (16, 68)), ((42, 58), (62, 74)), mira=(1, .3), boca="o")
    f += cr(PAULA, 96, 90, 50, man_e=(84, 70), man_d=(108, 68), mira=(1, 0), boca="aberta")
    f += [rrect(106, 64, 9, 10, 1.2, f="#dbeafe", s=LIÑA, sw=1.1)]
    return f


def conto_075_s3_3():
    f = prado()
    f += cr(PAULA, 74, 94, 54, man_e=(60, 58), man_d=(86, 54), mira=(0, -.3), boca="o", ollos="grandes")
    # vaso transparente á altura dos ollos cun chorriño saíndo por abaixo
    f += [rrect(84, 46, 14, 16, 1.5, f="#dbeafecc", s=LIÑA, sw=1.3),
          ruta("M91 62 L91 92", s="#38bdf8", sw=2.6)]
    f += adulta(AVO_PAU, 122, 94, 76, ((108, 60), (102, 70)), ((134, 60), (138, 70)), cadeira=(120, 80), mira=(-1, .1), boca="o")
    return f


def conto_075_s3_4():
    f = prado() + [elipse(84, 93, 24, 5, f="#93c5fd")]
    # vaso transparente furado no chan; vaso azul bo nas mans
    f += [rrect(94, 82, 10, 11, 1.2, f="#dbeafecc", s=LIÑA, sw=1.2), elipse(99, 93, 1.5, 1.0, f="#1f2937")]
    f += cr(PAULA, 58, 94, 52, man_e=(48, 72), man_d=(72, 66), mira=(1, .1), boca="sorriso")
    f += [rrect(68, 60, 11, 12, 1.4, f="#3b82f6", s=LIÑA, sw=1.2)]
    f += adulta(AVO_PAU, 124, 94, 82, ((112, 58), (110, 68)), ((136, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    return f


def conto_075_s3_5():
    f = prado() + roda_muino(96, 72, 15, xiro=24)
    f += [ruta("M84 52 L96 64", s="#38bdf8", sw=2.8)] + gota_auga(106, 62, .65) + gota_auga(88, 78, .6)
    f += cr(PAULA, 62, 94, 50, man_e=(50, 74), man_d=(80, 52), mira=(1, -.1), boca="aberta", ollos="risa")
    f += [rrect(76, 44, 11, 12, 1.4, f="#3b82f6", s=LIÑA, sw=1.2)]
    f += adulta(AVO_PAU, 130, 94, 82, ((114, 56), (112, 54)), ((122, 60), (116, 58)), mira=(-1, .1), boca="aberta", ollos="risa")
    f += palmas(114, 56, AVO_PAU["pel"], .18) + lua_icona(30, 94, 22, ollos="abertos", cabeza=8)
    return f


def conto_075_s3_6():
    f = prado()
    f += adulta(AVO_PAU, 96, 94, 78, ((82, 56), (92, 26)), ((110, 56), (100, 26)), cadeira=(96, 80), mira=(0, -.3), boca="aberta", ollos="risa")
    # vaso furado riba da cabeza facendo choiva
    f += [rrect(89, 14, 14, 14, 1.5, f="#dbeafecc", s=LIÑA, sw=1.3)]
    for gx in (91, 96, 101):
        f += gota_auga(gx, 32, .45) + gota_auga(gx, 40, .4)
    f += cr(PAULA, 42, 94, 50, man_e=(30, 74), man_d=(54, 72), mira=(1, -.2), boca="aberta", ollos="risa")
    return f


# ============================================================ 076 · A pinza de Lara
def conto_076_s4_1():
    f = cuarto("#fff5e6", "#d4a878", "#a67c52", y=68) + corda_roupa(34)
    f += [rrect(58, 76, 36, 18, 3, f="#60a5fa", s=LIÑA, sw=1.4)] + escuma(76, 76, 1.0)
    f += vestido_boneca(76, 72, .85, molhado=True)
    f += cr(LARA, 42, 95, 50, man_e=(30, 76), man_d=(68, 72), mira=(1, .1), boca="sorriso")
    f += adulta(PAPA_LAR, 124, 95, 84, ((112, 58), (110, 68)), ((136, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_076_s4_2():
    f = cuarto("#fff5e6", "#d4a878", "#a67c52", y=68) + corda_roupa(34)
    # vestido azul sucio no chan e corda baleira arriba
    f += vestido_boneca(82, 90, 1.0, sucio=True)
    f += cr(LARA, 44, 95, 50, man_e=(30, 68), man_d=(58, 68), mira=(1, .2), boca="triste")
    f += adulta(PAPA_LAR, 124, 95, 84, ((110, 56), (96, 42)), ((136, 58), (140, 68)), mira=(-1, -.2), boca="sorriso")
    return f


def conto_076_s4_3():
    f = cuarto("#fff5e6", "#d4a878", "#a67c52", y=68) + corda_roupa(34)
    f += vestido_boneca(66, 48, 1.0)
    f += cr(LARA, 56, 95, 52, man_e=(44, 74), man_d=(66, 44), mira=(0, -.3), boca="triste", brazos="arriba")
    f += adulta(PAPA_LAR, 122, 95, 78, ((110, 62), (108, 72)), ((134, 62), (138, 72)), cadeira=(120, 80), mira=(-1, .1), boca="sorriso")
    return f


def conto_076_s4_4():
    f = cuarto("#fff5e6", "#d4a878", "#a67c52", y=68) + corda_roupa(34)
    f += [rrect(30, 42, 16, 20, 3, f="#f5c443", s=LIÑA, sw=1.2)]
    f += vestido_boneca(78, 48, 1.05) + pinza_madeira(78, 38, 1.25)
    f += cr(LARA, 64, 95, 52, man_e=(56, 44), man_d=(78, 42), mira=(1, -.3), boca="aberta", ollos="risa", brazos="arriba")
    f += adulta(PAPA_LAR, 124, 95, 84, ((112, 58), (110, 68)), ((136, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    return f


def conto_076_s4_5():
    f = cuarto("#fff5e6", "#d4a878", "#a67c52", y=68) + sol_grande(134, 22, 11)
    f += [rrect(62, 68, 36, 12, 2, f="#b9773f", s=LIÑA, sw=1.3), ruta("M66 80 L66 94 M94 80 L94 94", s="#7a4c21", sw=2.6)]
    f += vestido_boneca(80, 64, 1.0, dobrado=True)
    f += cr(LARA, 46, 95, 50, man_e=(34, 72), man_d=(68, 66), mira=(1, 0), boca="aberta", ollos="risa")
    f += pinza_madeira(32, 70, .9)
    f += adulta(PAPA_LAR, 124, 95, 84, ((112, 58), (110, 68)), ((136, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    f += lua_icona(144, 94, 20, ollos="pechados", cabeza=-8)
    return f


def conto_076_s4_6():
    f = cuarto("#fff5e6", "#d4a878", "#a67c52", y=68)
    f += cr(LARA, 56, 95, 52, man_e=(44, 74), man_d=(78, 68), mira=(1, 0), boca="aberta", ollos="risa")
    # boneca de trapo dobrada pola metade: cara xunto aos pés!
    f += [rrect(76, 62, 16, 14, 5, f="#f59e0b", s=LIÑA, sw=1.3),
          elipse(84, 62, 6.2, 5.5, f="#f6c39a", s=LIÑA, sw=1.2),
          elipse(82, 61, .9, .9, f=NEGRO), elipse(86, 61, .9, .9, f=NEGRO),
          elipse(78, 70, 3.0, 2.2, f="#7f1d1d"), elipse(90, 70, 3.0, 2.2, f="#7f1d1d")]
    f += adulta(PAPA_LAR, 122, 95, 84, ((108, 54), (118, 42)), ((136, 58), (140, 68)), mira=(-1, .1), boca="aberta", ollos="risa")
    f += mh((118, 42), PAPA_LAR["pel"], 3.2)
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "070_s2": ("Lucas e o avó enchen o comedeiro; o pisco agarda.", "Lucas berra e os paxaros saen voando.",
               "Lucas vai de puntiñas e o pisco foxe.", "Lucas e o avó sentan quietos coma pedras.",
               "O pisco baixa ao comedeiro.", "Ao avó proelle o nariz e fai caras raras."),
    "071_s3": ("Martiña canta alto e o bebé abre os ollos.", "Dá palmas e o bebé case chora.",
               "Martiña conta un segredo ao oído de papá.", "Martiña canta baixiño xunto ao berce.",
               "O bebé dorme e todos fan chis.", "Papá berra SI e tapa a boca coas dúas mans."),
    "072_s4": ("Sara estira a man cara ao niño con tres ovos.", "A mamá paxaro abre as ás para protexelo.",
               "Miran de lonxe trala valla.", "Sara pensa xunto a tres pedras redondas.",
               "Fai un niño de bufanda coas tres pedras.", "Papá pía e quenta unha pedra."),
    "073_s1": ("Montaña de escuma ata os cóbados.", "Nela sacode as mans e salpica o espello.",
               "Billa aberta e unha pinga de xabón.", "Frotan palmas con escuma pequena.",
               "Mans limpas e toalla azul.", "O xabón voa cara á bañeira."),
    "074_s2": ("Anxo pecha a boca diante do cepillo.", "Laia saca o cepillo da zapatilla.",
               "Laia cepilla coma un tren cantando.", "Anxo abre a boca e lava as moas.",
               "Anxo sorrí ao espello.", "Anxo lava os dentes ao crocodilo de peluche."),
    "075_s3": ("Paula leva o vaso cara á roda quieta.", "Rastro de pingas no chan desde o barreño.",
               "Chorro fino saíndo polo burato do vaso.", "Vaso azul sen burato nas mans de Paula.",
               "A auga fai xirar a roda.", "O avó fai choiva sobre a cabeza co vaso furado."),
    "076_s4": ("Lara lava o vestido azul da boneca.", "O vestido cae ao chan e queda sucio.",
               "Lara suxeita o vestido co brazo canso.", "A pinza grande de madeira suxeita o vestido.",
               "Lara dobra o vestido seco ao sol.", "Lara dobra a boneca pola metade."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
