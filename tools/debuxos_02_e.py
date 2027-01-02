#!/usr/bin/env python3
"""Láminas dos contos 029 a 035 (de 0 a 2 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import nb, liñas, nota_m, CARME
from debuxos_02_b import sentada_chan, cabeza_de, tubiño, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh, xeonllos, carme_xeonllos, xanela


# ------------------------------------------------------------ axudas comúns
def chuvia_xanela(x, y, w=32, h=26):
    f = fiestra(x, y, w, h, "#9db8d4", noite=True)
    for j in range(int((h - 8) // 8) + 1):
        for i in range(int((w - 8) // 9) + 1):
            xx, yy = x + 5 + i * 9 + (j % 2) * 3, y + 4 + j * 8
            if xx < x + w - 3 and yy + 4 < y + h - 3:
                f.append(ruta(f"M{xx} {yy} L{xx-2} {yy+4.5}", s="#eef6ff", sw=1.1))
    return f


def gota_auga(x, y, t=1.0, cor="#3fa3e8"):
    return poner([ruta("M0 -6 C3.5 -1 4.5 2 4 4 C3.5 6.5 -3.5 6.5 -4 4 C-4.5 2 -3.5 -1 0 -6 Z", f=cor, s=LIÑA, sw=1.1),
                  elipse(-1.2, 2.2, 1, 1.5, f="#ffffffbb")], e=t, dx=x, dy=y)


def sol_grande(x, y, r=13):
    f = [elipse(x, y, r, r, f="#ffd83d", s="#e29a1e", sw=1.8)]
    for k in range(8):
        a = math.radians(k * 45)
        x0, y0 = _n(x + math.cos(a) * (r + 3)), _n(y + math.sin(a) * (r + 3))
        x1, y1 = _n(x + math.cos(a) * (r + 8)), _n(y + math.sin(a) * (r + 8))
        f.append(ruta(f"M{x0} {y0} L{x1} {y1}", s="#e29a1e", sw=2.4))
    return f


def pe_dedos(x, y, t=1.0, pel="#f6c39a", xiro=0):
    """Un pé descalzo con cinco dediños claros e contables."""
    f = [elipse(0, 2, 8.6, 10.5, f=pel, s=LIÑA, sw=1.6),
         elipse(0, 4.5, 4.2, 4.6, f="#e9a178")]
    dedos = ((-6.8, -8.5, 2.8), (-3.2, -11.4, 2.3), (.4, -12.0, 2.1), (3.8, -10.8, 1.9), (6.6, -8.4, 1.7))
    for dx, dy, r in dedos:
        f.append(elipse(dx, dy, r, r * 1.1, f=pel, s=LIÑA, sw=1.3))
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def xardín(y=68):
    f = fondo("#cfeefb") + [rrect(0, y, 160, 100 - y, 0, f="#8cc96c"), ruta(f"M0 {y} L160 {y}", s="#5d9444", sw=2)]
    for x in (14, 38, 122, 148):
        f += [elipse(x, y + 3, 9, 4, f="#79b859")]
    return f


# ============================================================ 029 · Candela
CANDELA = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#1f1a1a", roupa="#ee8a2b", perna="#ee8a2b", pe="#f6c39a", lazo="#ffd23f")
AVOA29 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#e2dfd8", roupa="#f7f3e3", falda="#5b7a5a", mandil="#3f9a5e", zapatos="#5a3a2a", lentes=True)


def sombreiro_avoa(cx, cy, e):
    R = 17 * e
    return sombreiro_palla(_n(cx), _n(cy - R * .95), _n(e * 1.25))


def avoa29(x, chan=97, alto=94, ba=None, bd=None, **kw):
    cx, cy, e = cabeza_de(x, chan, alto, **kw)
    return adulta(AVOA29, x, chan, alto, ba, bd, **kw) + sombreiro_avoa(cx, cy, e)


def tulipan(x, chan_y, estado="pechado", t=1.0):
    """Tulipán vermello; 'aberto' ten seis pétalos contables e centro negro."""
    f = [ruta("M0 0 Q-2 -14 0 -28", s="#3f8a4a", sw=3.6),
         ruta("M-1 -9 Q-14 -14 -12 -25 Q-4 -20 -1 -12 Z", f="#52a85c", s=LIÑA, sw=1.4),
         ruta("M1 -10 Q14 -16 12 -26 Q4 -21 1 -13 Z", f="#52a85c", s=LIÑA, sw=1.4)]
    if estado == "pechado":
        f += [ruta("M0 -24 C-11 -26 -11 -44 0 -52 C11 -44 11 -26 0 -24 Z", f="#d8342c", s=LIÑA, sw=1.8),
              ruta("M-4 -27 Q0 -42 0 -50 Q2 -40 4 -27", s="#a8231e", sw=1.4)]
    elif estado == "medio":
        f += [ruta("M-2 -25 C-17 -31 -18 -46 -9 -50 C-5 -42 -4 -33 -2 -25 Z", f="#e2433b", s=LIÑA, sw=1.7),
              ruta("M2 -25 C17 -31 18 -46 9 -50 C5 -42 4 -33 2 -25 Z", f="#e2433b", s=LIÑA, sw=1.7),
              ruta("M0 -24 C-9 -29 -7 -45 0 -52 C7 -45 9 -29 0 -24 Z", f="#d8342c", s=LIÑA, sw=1.7)]
    else:
        # 6 pétalos ben separados arredor do centro negro
        f = [ruta("M0 0 Q-2 -14 0 -24", s="#3f8a4a", sw=3.6),
             ruta("M-1 -8 Q-14 -13 -12 -22 Q-4 -18 -1 -11 Z", f="#52a85c", s=LIÑA, sw=1.4),
             ruta("M1 -9 Q14 -14 12 -23 Q4 -19 1 -12 Z", f="#52a85c", s=LIÑA, sw=1.4)]
        for k in range(6):
            a = k * 60
            pet = [ruta("M0 -37 C-5.8 -41 -5.8 -51 0 -55 C5.8 -51 5.8 -41 0 -37 Z", f="#e2362c", s=LIÑA, sw=1.5)]
            f += xiro_formas(pet, a, 0, -34)
        f += [elipse(0, -34, 5.2, 5.2, f="#1f1a1a", s=LIÑA, sw=1.3),
              elipse(-1.8, -35.2, .9, .9, f="#ffd23f"), elipse(1.8, -35.2, .9, .9, f="#ffd23f"), elipse(0, -32.2, .9, .9, f="#ffd23f")]
    return poner(f, e=t, dx=x, dy=chan_y)


def conto_029_s1_1():
    f = xardín(68) + arbore(18, 70, 46)
    f += tulipan(80, 88, "pechado", 1.15)
    f += nb(CANDELA, 40, 94, 48, mira=(1, .2), boca="o", ollos="grandes", man_d=(55, 75), man_e=(22, 82), braco=1.2)
    f += dedo((55, 75), (64, 66), CANDELA["pel"], 2.8) + mh((55, 75), CANDELA["pel"], 3.6)
    f += avoa29(122, 96, 94, ((102, 70), (96, 78)), ((144, 70), (140, 80)), **sentada_chan(122, 96, 94, mira=(-1, .5), boca="sorriso"))
    return f


def conto_029_s1_2():
    f = xardín(68) + nube_ceo(136, 14, .95)
    f += tulipan(88, 90, "pechado", 1.12)
    f += lua_icona(15, 92, 32, ollos="abertos", cabeza=8)
    f += nb(CANDELA, 44, 94, 48, mira=(1, .2), boca="sorriso", man_e=(42, 74), man_d=(47, 74), braco=1.15)
    f += [ruta("M41 75 C38 67 43 62 45 66 C47 62 52 67 49 75 Z", f=CANDELA["pel"], s=LIÑA, sw=1.4)]
    f += avoa29(128, 96, 94, ((106, 70), (114, 67)), ((146, 70), (120, 67)), **sentada_chan(128, 96, 94, mira=(-1, .5), boca="sorriso", ollos="risa"))
    f += [ruta("M112 69 C108 59 114 53 117 58 C120 53 126 59 122 69 Z", f=AVOA29["pel"], s=LIÑA, sw=1.4)]
    return f


def conto_029_s1_3():
    f = xardín(68) + sol_grande(24, 20, 12) + nube_ceo(134, 16, .9)
    f += tulipan(80, 90, "medio", 1.2)
    f += nb(CANDELA, 40, 94, 48, mira=(1, .1), boca="aberta", ollos="grandes", man_d=(55, 73), man_e=(22, 82), braco=1.2)
    f += dedo((55, 73), (64, 64), CANDELA["pel"], 2.8) + mh((55, 73), CANDELA["pel"], 3.6)
    f += avoa29(124, 96, 92, ((102, 70), (96, 76)), ((144, 70), (138, 78)), inclina=-8, **sentada_chan(124, 96, 92, mira=(-1, .4), boca="o", ollos="grandes"))
    f += golpes(80, 42, 16, "#e29a1e", 5, -150, -30)
    return f


def conto_029_s1_4():
    f = xardín(74) + sol_grande(138, 18, 10)
    # primeiro plano do tulipán aberto cos 6 pétalos e o centro negro moi claro
    f += tulipan(80, 98, "aberto", 1.48)
    f += nb(CANDELA, 36, 96, 52, mira=(1, -.3), boca="aberta", ollos="grandes", man_d=(53, 70), man_e=(18, 84), braco=1.25)
    f += dedo((53, 70), (62, 62), CANDELA["pel"], 2.8) + mh((53, 70), CANDELA["pel"], 3.6)
    f += avoa29(128, 97, 94, ((106, 70), (104, 80)), ((148, 70), (144, 80)), **sentada_chan(128, 97, 94, mira=(-1, .2), boca="sorriso", ollos="risa"))
    return f


def conto_029_s1_5():
    f = xardín(68)
    f += tulipan(142, 92, "aberto", .88)
    # viñeta pequena arriba á esquerda: a avoa cos labios pechados
    f += [elipse(26, 20, 16, 15, f=BRANCO, s="#8a94a6", sw=1.6),
          elipse(26, 22, 9, 9, f=AVOA29["pel"], s=LIÑA, sw=1.4),
          elipse(26, 11.5, 4.5, 3.6, f=AVOA29["cor_pelo"], s=LIÑA, sw=1.2),
          ruta("M17 20 C17 10 35 10 35 20 C31 16 21 16 17 20 Z", f=AVOA29["cor_pelo"], s=LIÑA, sw=1.2),
          elipse(22.6, 21, 1.4, 1.7, f=NEGRO), elipse(29.4, 21, 1.4, 1.7, f=NEGRO),
          ruta("M22.5 26 L29.5 26", s=LIÑA, sw=1.8)]
    # avoa grande bocexando: boca moi aberta, ollos despexados
    f += avoa29(102, 96, 102, ((82, 70), (84, 80)), ((122, 70), (120, 80)), cadeira=(102, 74), sin_pernas=True, ollos="pechados", boca="recta")
    f += xeonllos(102, 74, falda=AVOA29["falda"], chan=96, w=16)
    cx, cy, e = 102, 74 - 60 * 102 / 130, 102 / 130
    f += [elipse(cx, cy + 9.2 * e, 5.4 * e, 5.8 * e, f="#8f1d2c", s=LIÑA, sw=1.5),
          elipse(cx, cy + 11.6 * e, 3.2 * e, 1.8 * e, f="#f27c8d")]
    f += golpes(cx - 17, cy + 4, 4, "#ee8a2b", 3, 150, 210) + golpes(cx + 17, cy + 4, 4, "#ee8a2b", 3, -30, 30)
    f += nb(CANDELA, 48, 96, 50, mira=(1, -.5), boca="aberta", ollos="risa", man_d=(66, 67), man_e=(30, 82), braco=1.25)
    f += dedo((66, 67), (74, 59), CANDELA["pel"], 2.8) + mh((66, 67), CANDELA["pel"], 3.6)
    return f


# ============================================================ 030 · Uxío
UXIO_BASE = dict(pel="#f7c9a4", pelo="curto", cor_pelo="#f2c94c", roupa="#fff2c2", perna="#fff2c2", pe=None)
UXIO_CHUVA = dict(pel="#f7c9a4", pelo="curto", cor_pelo="#f2c94c", roupa="#3f9a5e", perna="#3f9a5e", pe="#ffd23f")
PAI30 = dict(tipo="adulta", pel="#f0b88e", pelo="curto", cor_pelo="#6b3f1c", roupa="#d8342c", pantalon="#3c5a80", zapatos="#5a3a2a")


def manchas_xirafa(x, chan_y, alto=46, pose="sentado"):
    e = alto / 66.0
    if pose == "gatea":
        pts = ((-16, -24), (-8, -19), (2, -23), (-11, -13))
    else:
        pts = ((-6, -22), (5, -20), (-2, -13), (7, -11))
    return [elipse(_n(x + dx * e), _n(chan_y + dy * e), _n(2.6 * e), _n(2.0 * e), f="#c9853b") for dx, dy in pts]


def uxio(x, chan_y, alto=46, chuva=False, **kw):
    asp = UXIO_CHUVA if chuva else UXIO_BASE
    f = nb(asp, x, chan_y, alto, **kw)
    if not chuva and not kw.get("sin_corpo"):
        f += manchas_xirafa(x, chan_y, alto, kw.get("pose", "sentado"))
    return f


def pai30(x, chan=96, alto=92, ba=None, bd=None, capucha=False, **kw):
    kw["mira"] = (0, kw.get("mira", (0, 0))[1])
    cx, cy, e = cabeza_de(x, chan, alto, **kw)
    f = adulta(PAI30, x, chan, alto, ba, bd, **kw) + franxa(cx, cy, e, "#6b3f1c")
    if capucha:
        R = 17 * e
        f += [ruta(f"M{cx-R*1.12} {cy+R*.25} C{cx-R*1.3} {cy-R*1.4} {cx+R*1.3} {cy-R*1.4} {cx+R*1.12} {cy+R*.25} "
                   f"C{cx+R*.9} {cy-R*.85} {cx-R*.9} {cy-R*.85} {cx-R*1.12} {cy+R*.25} Z", f="#d8342c", s=LIÑA, sw=1.7)]
    return f


def carrino(x, chan_y=94, con_plastico=True, gotas=False, dentro=()):
    """Carriño de paseo con capota e plástico transparente opcional."""
    f = [ruta(f"M{x-20} {chan_y-44} L{x-13} {chan_y-16}", s="#475569", sw=3.2),
         ruta(f"M{x-24} {chan_y-44} L{x-17} {chan_y-44}", s=LIÑA, sw=4)]
    f += list(dentro)
    f += [ruta(f"M{x-16} {chan_y-28} L{x+18} {chan_y-28} L{x+15} {chan_y-12} L{x-12} {chan_y-12} Z", f="#3f6fb0", s=LIÑA, sw=1.7)]
    for lx in (x - 10, x + 13):
        f += [elipse(lx, chan_y - 6, 5.5, 5.5, f="#374151", s=LIÑA, sw=1.4), elipse(lx, chan_y - 6, 1.8, 1.8, f="#f7f3e3")]
    if con_plastico:
        f += [ruta(f"M{x-17} {chan_y-24} C{x-20} {chan_y-56} {x+22} {chan_y-56} {x+20} {chan_y-22} Z", f="#d8f0ff55", s="#4a90c2", sw=1.8),
              ruta(f"M{x-13} {chan_y-44} Q{x-6} {chan_y-50} {x+4} {chan_y-50}", s="#ffffffcc", sw=1.8)]
        if gotas:
            for gx, gy in ((x - 15, chan_y - 36), (x - 11, chan_y - 51), (x + 8, chan_y - 50), (x + 16, chan_y - 40), (x + 16, chan_y - 29)):
                f += gota_auga(gx, gy, .52, "#2f8fd0")
    return f


def conto_030_s2_1():
    f = cuarto("#efe4d4", "#c99a68", "#8a5a34", y=70) + chuvia_xanela(10, 8, 34, 28)
    f += carrino(128, 94, con_plastico=True)
    f += pai30(72, 95, 92, ((52, 56), (48, 66)), ((90, 56), (94, 66)), boca="sorriso")
    f += bota(47, 79, .62, "#ffd23f") + bota(93, 79, .62, "#ffd23f", espello=True)
    f += mh((48, 66), PAI30["pel"], 4) + mh((94, 66), PAI30["pel"], 4)
    f += uxio(28, 95, 44, mira=(1, -.3), boca="o", ollos="grandes", man_d=(42, 82), man_e=(14, 84))
    return f


def conto_030_s2_2():
    f = fondo("#b8cde0") + chao(70, "#9aa0a6", "#6b7280")
    # choiva fóra
    for x, y in ((18, 12), (44, 8), (74, 16), (108, 10), (138, 18), (28, 30), (126, 36), (150, 26)):
        f.append(ruta(f"M{x} {y} L{x-3} {y+8}", s="#eef6ff", sw=1.4))
    f += [elipse(118, 86, 26, 6.5, f="#5aa5e0", s="#3a7ab0", sw=1.5)]
    f += pai30(118, 92, 92, ((98, 56), (90, 44)), ((138, 58), (146, 52)), capucha=True, pe_e=(106, 90), pe_d=(122, 84), boca="aberta", ollos="risa")
    f += golpes(122, 84, 9, "#5aa5e0", 5, -140, -40)
    bebe_c = uxio(54, 76, 34, chuva=True, boca="o", ollos="grandes", mira=(1, .1), man_e=(43, 66), man_d=(65, 66))
    f += carrino(54, 94, con_plastico=True, gotas=True, dentro=bebe_c)
    return f


def conto_030_s2_3():
    f = cuarto("#efe4d4", "#c99a68", "#8a5a34", y=70) + porta_aula(136, 74, 30, 62, "#5f8c7b")
    f += pai30(30, 95, 92, ((12, 56), (18, 66)), ((48, 56), (56, 64)), boca="o", ollos="grandes")
    f += bota(18, 75, .58, "#ffd23f") + bota(56, 73, .58, "#ffd23f", espello=True)
    f += mh((18, 66), PAI30["pel"], 3.8) + mh((56, 64), PAI30["pel"], 3.8)
    f += uxio(76, 95, 44, pose="gatea", boca="aberta", ollos="risa", mira=(1, 0))
    f += liñas("M48 80 l-8 0 M46 87 l-10 0", "#6b4bb0", 2)
    f += lua_icona(128, 96, 32, ollos="abertos", cabeza=-8)
    return f


def conto_030_s2_4():
    f = cuarto("#efe4d4", "#c99a68", "#8a5a34", y=70) + porta_aula(142, 74, 26, 58, "#5f8c7b")
    # cadeira co plástico transparente dobrado
    f += cadeira_madeira(114, 94, 28, 38)
    f += [rrect(103, 65, 22, 9, 3, f="#d8f0ffaa", s="#4a90c2", sw=1.7), ruta("M106 69 L122 69", s="#4a90c2", sw=1.3)]
    f += bota(80, 95, .60, "#ffd23f", espello=True) + bota(91, 95, .60, "#ffd23f")
    f += pai30(28, 95, 92, ((12, 58), (16, 70)), ((42, 60), (44, 70)), boca="aberta", ollos="risa")
    f += uxio(64, 94, 46, pe_e=(54, 91), pe_d=(47, 75), man_d=(82, 72), man_e=(50, 82), braco=1.25, mira=(1, -.2), boca="aberta", ollos="risa")
    f += mh((82, 72), UXIO_BASE["pel"], 3.4) + dedo((82, 72), (94, 68), UXIO_BASE["pel"], 2.8)
    return f


def conto_030_s2_5():
    f = cuarto("#efe4d4", "#c99a68", "#8a5a34", y=70)
    # papá sentado no chan rindo, cun pé sen bota e outro coa súa bota verde
    f += adulta(PAI30, 118, 96, 92, ((98, 66), (100, 76)), ((138, 66), (136, 76)),
                **sentada_chan(118, 96, 92, mira=(0, .4), boca="aberta", ollos="risa", zapatos_d=None, zapatos="#3f8a4a"))
    cx, cy, e = cabeza_de(118, 96, 92, **sentada_chan(118, 96, 92))
    f += franxa(cx, cy, e, "#6b3f1c")
    # Uxío de pé dentro da bota verde xigante de papá (ata a barriga)
    f += uxio(56, 86, 52, pose="de_pe", sin_pernas=True, boca="aberta", ollos="risa", man_e=(36, 56), man_d=(76, 56), brazos="arriba")
    f += [ruta("M40 66 L72 66 L72 86 C82 86 90 90 88 96 L38 96 L38 66 Z", f="#3f8a4a", s=LIÑA, sw=2.1),
          ruta("M39 71 L71 71", s="#ffffffaa", sw=2.2)]
    f += golpes(56, 22, 18, "#e2a03c", 5, -160, -20)
    return f


# ============================================================ 031 · Rut
RUT = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6b3f1c", roupa="#fff3e0", peto="#3c8dd9", pe=None)
AVOA31 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#d8d5ce", roupa="#7c4dbb", pantalon="#4b5563", zapatos="#5a3a2a", lentes=True)


def pano_rut(x, chan_y, alto=46, pose="sentado", cab=(0, 0)):
    e = alto / 66.0
    cy = chan_y - (49 if pose == "sentado" else 61) * e + cab[1]
    cx = x + cab[0]
    R = 21 * e
    return [ruta(f"M{cx-R*1.04} {cy-R*.28} C{cx-R*1.1} {cy-R*1.25} {cx+R*1.1} {cy-R*1.25} {cx+R*1.04} {cy-R*.28} "
                 f"Q{cx} {cy-R*.55} {cx-R*1.04} {cy-R*.28} Z", f="#ffd23f", s=LIÑA, sw=1.6),
            elipse(_n(cx + R * .95), _n(cy - R * .6), _n(4 * e), _n(4 * e), f="#ffd23f", s=LIÑA, sw=1.3)]


def rut(x, chan_y, alto=46, **kw):
    return nb(RUT, x, chan_y, alto, **kw) + pano_rut(x, chan_y, alto, kw.get("pose", "sentado"), kw.get("cab", (0, 0)))


def testo(x, chan_y, w=48, h=30, terra=True):
    top = chan_y - h
    f = [ruta(f"M{x-w/2} {top} L{x+w/2} {top} L{x+w*.38} {chan_y} L{x-w*.38} {chan_y} Z", f="#c86b3c", s=LIÑA, sw=1.8),
         rrect(x - w * .55, top - 4, w * 1.1, 7, 2.5, f="#d97b4c", s=LIÑA, sw=1.8)]
    if terra:
        f.append(elipse(x, top - 1, w * .48, 5.2, f="#6b4423", s=LIÑA, sw=1.5))
    return f


def feixon(x, y, t=1.0, rabo=False):
    f = []
    if rabo:
        f += [ruta("M4 2 C10 6 12 12 7 15 C5 16 4 19 6 22", s=LIÑA, sw=4.6),
              ruta("M4 2 C10 6 12 12 7 15 C5 16 4 19 6 22", s=BRANCO, sw=2.6)]
    f += [ruta("M-6 -2 C-6 -8 6 -8 6 -2 C7 4 3 7 -2 6 C-7 5 -7 1 -6 -2 Z", f="#f5e6c8", s=LIÑA, sw=1.5),
          elipse(-1.5, -1, 1.4, 2.2, f="#d8be8f")]
    return poner(f, e=t, dx=x, dy=y)


def regadeira(x, y, t=1.0, xiro=0, auga=False, espello=False):
    """Regadeira verde pequena; bico cara á esquerda por defecto."""
    f = [ruta("M7 -5 C15 -5 15 6 7 6", s="#2f7a45", sw=2.8),
         ruta("M-7 0 L-16 -7 L-17 -5 L-8 3 Z", f="#3f9a5e", s=LIÑA, sw=1.3),
         elipse(-17, -6.5, 2.4, 3.2, f="#57b38a", s=LIÑA, sw=1.2),
         rrect(-8, -7, 16, 15, 3, f="#3f9a5e", s=LIÑA, sw=1.7)]
    if auga:
        f += [ruta("M-20 -4 L-26 6 M-18 -2 L-22 10 M-21 -1 L-29 4", s="#3fa3e8", sw=1.8)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y, espello=espello), xiro, x, y)


def terraza(y=66):
    f = fondo("#cfeefb") + sol_grande(140, 18, 10) + [rrect(0, y, 160, 100 - y, 0, f="#e6c8a2"), ruta(f"M0 {y} L160 {y}", s="#b99068", sw=2)]
    for x in range(18, 160, 26):
        f.append(ruta(f"M{x} {y} L{x} 100", s="#d1ae84", sw=.9))
    return f


def conto_031_s3_1():
    f = terraza() + testo(80, 94, 48, 28)
    f += rut(36, 94, 46, mira=(1, .1), boca="sorriso", man_d=(60, 68), man_e=(18, 82), braco=1.3)
    f += feixon(69, 64, 1.05) + mh((59, 68), RUT["pel"], 3.8)
    f += adulta(AVOA31, 126, 95, 92, ((106, 64), (94, 62)), ((144, 66), (138, 76)), **sentada_chan(126, 95, 92, mira=(-1, .5), boca="sorriso"))
    f += [elipse(88, 66, 6, 3.6, f="#6b4423", s=LIÑA, sw=1.1)] + mh((94, 62), AVOA31["pel"], 4)
    return f


def conto_031_s3_2():
    f = terraza() + testo(80, 94, 52, 28)
    f += rut(36, 94, 46, mira=(1, .2), boca="o", ollos="grandes", man_d=(56, 60), man_e=(18, 82), braco=1.35)
    cx, cy, e = cabeza_de(124, 96, 94, **sentada_chan(124, 96, 94))
    f += adulta(AVOA31, 124, 96, 94, ((106, 66), (cx - 3.5 * e, cy + 16.5 * e)), ((142, 66), (136, 76)), **sentada_chan(124, 96, 94, mira=(-1, .4), boca="recta"))
    # regadeira verde vertendo auga
    f += regadeira(68, 55, .90, 24, auga=True, espello=True) + mh((56, 60), RUT["pel"], 3.5)
    # chsss: dedo de pé, recto, diante dos beizos da avoa (sen cruzar os lentes nin o nariz)
    f += mh((cx - 3.5 * e, cy + 16.5 * e), AVOA31["pel"], 3.2) + dedo((cx - 3.5 * e, cy + 15.5 * e), (cx - 3.5 * e, cy + 9.5 * e), AVOA31["pel"], 2.4)
    return f


def conto_031_s3_3():
    f = terraza(76)
    # primeiro plano do testo: o feixón inchado e a raíz branca dentro da terra apartada
    f += rut(26, 84, 52, mira=(1, .2), boca="o", ollos="grandes", man_d=(44, 66), man_e=(12, 76))
    f += testo(82, 99, 86, 42, terra=False)
    f += [elipse(82, 60, 40, 12, f="#6b4423", s=LIÑA, sw=1.6),
          elipse(78, 60, 22, 8.5, f="#3d230e")]
    f += feixon(72, 59, 1.22, rabo=False)
    f += [ruta("M78 60 C84 57 89 60 86 64 C84 66 90 66 94 62", s=LIÑA, sw=4.6),
          ruta("M78 60 C84 57 89 60 86 64 C84 66 90 66 94 62", s=BRANCO, sw=2.6)]
    f += adulta(AVOA31, 136, 96, 96, ((116, 62), (100, 60)), ((152, 68), (146, 78)), **sentada_chan(136, 96, 96, mira=(-1, .4), boca="aberta", ollos="risa"))
    f += dedo((100, 60), (94, 60), AVOA31["pel"], 3.0) + mh((100, 60), AVOA31["pel"], 3.6)
    f += golpes(78, 44, 11, "#e2a03c", 4, -150, -30)
    return f


def conto_031_s3_4():
    f = terraza() + testo(82, 94, 50, 28)
    f += lua_icona(18, 94, 34, ollos="abertos", cabeza=10)
    f += rut(48, 94, 46, mira=(1, .1), boca="sorriso", ollos="risa", man_d=(80, 65), man_e=(32, 82), braco=1.55)
    # man aberta plana apoiada enriba da terra (dando palmadiñas)
    f += [elipse(80, 65.5, 5.4, 2.8, f=RUT["pel"], s=LIÑA, sw=1.4),
          ruta("M76 63.5 L75 61 M79 63 L79 60 M82 63 L83 60 M84.5 64 L86 62", s=RUT["pel"], sw=2.1)]
    f += golpes(80, 56, 6, "#e2a03c", 3, -135, -45)
    f += adulta(AVOA31, 126, 96, 92, ((104, 64), (92, 64)), ((144, 68), (138, 76)), **sentada_chan(126, 96, 92, mira=(-1, .5), boca="sorriso", ollos="risa"))
    f += mh((92, 64), AVOA31["pel"], 4)
    return f


def conto_031_s3_5():
    f = terraza()
    # xardineira baixa chea de terra
    f += [rrect(16, 72, 74, 24, 3, f="#c86b3c", s=LIÑA, sw=1.8), elipse(53, 73, 35, 6, f="#6b4423", s=LIÑA, sw=1.5)]
    f += rut(50, 82, 46, sin_pernas=True, mira=(0, .4), boca="sorriso", ollos="risa", man_d=(81, 57), man_e=(32, 68), braco=1.5)
    # pernas entrando na terra e pés tapados por montículos de terra mollada
    f += tubiño("M44 68 L39 76", RUT["peto"], 8.5) + tubiño("M56 68 L61 76", RUT["peto"], 8.5)
    f += [elipse(39, 76, 8.5, 4.2, f="#523217", s=LIÑA, sw=1.3),
          elipse(61, 76, 8.5, 4.2, f="#523217", s=LIÑA, sw=1.3)]
    f += regadeira(76, 56, .88, -28, auga=True) + mh((81, 57), RUT["pel"], 3.6)
    f += [rrect(16, 77, 74, 19, 2, f="#c86b3c", s=LIÑA, sw=1.8)]
    # a avoa rindo coa man preto da boca sen tapar os lentes nin os ollos
    f += adulta(AVOA31, 128, 96, 94, ((106, 66), (119, 52)), ((146, 68), (140, 78)), **sentada_chan(128, 96, 94, mira=(-1, .2), boca="aberta", ollos="risa"))
    return f


# ============================================================ 032 · Mar
MAR = dict(pel="#f4c49c", pelo="curto", cor_pelo="#1f1a1a", roupa="#2bb3a8", perna="#2bb3a8", pe="#f4c49c")


def aula32():
    f = cuarto("#e8f2ec", "#d2a06a", "#9a6c3c", y=68) + xanela(12, 8, 28, 22)
    return f + alfombra(80, 90, 74, 12, "#f2c879", "#c98f55")


def ra_titere(x, y, t=1.0, aberta=True, xiro=0):
    """Títere de luva de ra verde; substitúe a man (ou o pé) sen engadir outro."""
    f = [ruta("M-9 12 L-10 -2 C-10 -12 10 -12 10 -2 L9 12 Z", f="#4fb358", s=LIÑA, sw=1.7),
         elipse(-5.5, -11, 4.2, 4.2, f="#4fb358", s=LIÑA, sw=1.5), elipse(5.5, -11, 4.2, 4.2, f="#4fb358", s=LIÑA, sw=1.5),
         elipse(-5.5, -11, 1.8, 2.2, f=NEGRO), elipse(5.5, -11, 1.8, 2.2, f=NEGRO),
         elipse(-5, -12, .7, .7, f=BRANCO), elipse(6, -12, .7, .7, f=BRANCO)]
    if aberta:
        f += [ruta("M-8 -1 Q0 -3 8 -1 Q6 8 0 8 Q-6 8 -8 -1 Z", f="#e55a70", s=LIÑA, sw=1.5),
              elipse(0, 5.2, 3.6, 1.6, f="#f79bb0")]
    else:
        f.append(ruta("M-7 1 Q0 3 7 1", s=LIÑA, sw=1.9))
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def conto_032_s4_1():
    f = aula32()
    # mans escondidas detrás das costas (non se ven!)
    f += tubiño("M35 74 Q30 78 34 82", MAR["roupa"], 7) + tubiño("M53 74 Q58 78 54 82", MAR["roupa"], 7)
    f += nb(MAR, 44, 94, 48, sin_brazos=True, mira=(1, -.1), boca="o", ollos="grandes")
    # Carme leva a ra na man dereita da escena (sen man extra debaixo!)
    f += carme_xeonllos(120, ((96, 62), (90, 50)), ((138, 68), (132, 78)), mira=(-1, .2), boca="aberta", ollos="risa")
    f += ra_titere(89, 46, 1.15, aberta=True, xiro=-16)
    return f


def conto_032_s4_2():
    f = aula32()
    f += nb(MAR, 44, 94, 48, brazos="diante", man_e=(48, 80), man_d=(66, 68), mira=(1, -.1), boca="aberta", ollos="grandes", braco=1.2)
    f += man_aberta(67, 66, .3, MAR["pel"])
    f += liñas("M60 54 q6 -6 14 0 M60 79 q6 5 14 0", "#6b4bb0", 2.0)
    f += carme_xeonllos(120, ((96, 62), (92, 54)), ((138, 68), (132, 78)), mira=(-1, .2), boca="sorriso", ollos="risa")
    f += ra_titere(91, 50, 1.15, aberta=True, xiro=-18)
    return f


def conto_032_s4_3():
    f = aula32()
    f += lua_icona(18, 92, 34, brazo_e=10, brazo_d=-125, ollos="contentos")
    f += nb(MAR, 56, 94, 48, man_e=(38, 72), man_d=(74, 58), braco=1.3, mira=(1, -.2), boca="aberta", ollos="risa")
    f += man_aberta(75, 56, .28, MAR["pel"]) + liñas("M84 48 q4 4 3 10", "#6b4bb0", 1.8)
    f += carme_xeonllos(122, ((98, 62), (94, 52)), ((140, 68), (134, 78)), mira=(-1, .2), boca="aberta", ollos="risa")
    f += ra_titere(93, 47, 1.12, aberta=True, xiro=-32)
    return f


def conto_032_s4_4():
    f = aula32()
    f += nb(MAR, 46, 94, 50, man_e=(26, 62), man_d=(66, 62), braco=1.3, boca="aberta", ollos="risa", mira=(1, -.1))
    f += man_aberta(26, 59, .3, MAR["pel"]) + man_aberta(66, 59, .3, MAR["pel"])
    f += carme_xeonllos(120, ((98, 62), (94, 52)), ((138, 68), (132, 78)), mira=(-1, .2), boca="aberta", ollos="risa")
    f += ra_titere(93, 48, 1.15, aberta=True, xiro=-18)
    f += golpes(46, 22, 16, "#e2a03c", 4, -150, -30)
    return f


def conto_032_s4_5():
    f = aula32()
    # Carme sentada no chan, ra calzada no pé levantado (substitúe o pé!)
    f += adulta(CARME, 114, 96, 92, ((94, 68), (94, 80)), ((136, 68), (134, 80)),
                cadeira=(114, 80), sin_pernas=True, mira=(-1, .4), boca="aberta", ollos="risa")
    # perna dereita dobrada co zapato
    f += tubiño("M122 82 L134 90", CARME["falda"], 11) + [elipse(138, 92, 6.5, 4, f=CARME["zapatos"], s=LIÑA, sw=1.5)]
    # perna esquerda levantada coa ra no pé (2 pernas en total!)
    f += tubiño("M106 82 L88 64", CARME["pel"], 8.6)
    f += ra_titere(84, 56, 1.1, aberta=True, xiro=-26)
    # zapato quitado á vista, enteiro e separado no chan
    f += zapato(82, 94, .92, CARME["zapatos"])
    # Mar levantando tamén o seu pé e rindo
    f += nb(MAR, 42, 94, 48, pe_e=(26, 90), pe_d=(62, 68), man_e=(24, 78), man_d=(48, 80), mira=(1, .1), boca="aberta", ollos="risa")
    f += golpes(42, 24, 14, "#e2a03c", 4, -150, -30)
    return f


# ============================================================ 033 · Cibrán
CIBRAN = dict(pel="#f7c9a4", pelo="curto", cor_pelo="#f2c94c", roupa="#f7c9a4", peto="#2f6fc4", perna="#f7c9a4", pe=None)


def patio33():
    f = fondo("#cbeeff") + sol_grande(22, 18, 10) + [rrect(0, 62, 160, 38, 0, f="#a8cf82"), ruta("M0 62 L160 62", s="#6f9a4c", sw=2)]
    return f + arbore(78, 62, 36)


def bandexa_auga(x, chan_y=94, w=92, h=14):
    top = chan_y - h
    return [rrect(x - w / 2, top, w, h, 3, f="#89d0f0", s=LIÑA, sw=1.8),
            rrect(x - w / 2 + 2, top + 2, w - 4, h * .45, 2, f="#bfeaff"),
            ruta(f"M{x-w/2+10} {top+5} q8 -3 16 0 M{x+w/2-30} {top+5} q8 -3 16 0", s="#ffffffcc", sw=1.5)]


def pato_goma(x, y, t=1.0, xiro=0):
    f = [elipse(0, 2, 10, 6.5, f="#ffd83d", s=LIÑA, sw=1.5),
         elipse(6, -6, 6, 5.5, f="#ffd83d", s=LIÑA, sw=1.5),
         poli([(11, -7), (17, -5.5), (11, -3.5)], f="#ee8a2b", s=LIÑA, sw=1.2),
         elipse(8, -7, 1.3, 1.4, f=NEGRO),
         ruta("M-5 1 Q0 -3 4 2", s="#d9a420", sw=1.4)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def xerra(x, y, t=1.0, xiro=0, chea=True):
    f = [ruta("M6 -6 C14 -6 14 7 6 7", s="#cc5f14", sw=2.6),
         ruta("M-7 -8 L7 -8 L8 9 Q0 11 -8 9 Z", f="#ee8a2b", s=LIÑA, sw=1.6),
         poli([(-7, -8), (-13, -10), (-7, -4)], f="#ee8a2b", s=LIÑA, sw=1.4)]
    if chea:
        f.append(elipse(0, -6.8, 6.2, 2.1, f="#5aa5e0"))
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def conto_033_s1_1():
    f = patio33()
    f += adulta(CARME, 134, 92, 86, ((116, 62), (114, 72)), ((150, 62), (146, 72)), **sentada_chan(134, 92, 86, mira=(-1, .5), boca="sorriso"))
    f += bandexa_auga(72, 95, 86, 13)
    f += pato_goma(102, 80, .95)
    f += nb(CIBRAN, 22, 94, 46, mira=(1, .2), boca="o", ollos="grandes", man_d=(46, 80), man_e=(8, 84), braco=1.4)
    f += golpes(48, 80, 7, "#3fa3e8", 3, -140, -40)
    return f


def conto_033_s1_2():
    f = patio33()
    f += bandexa_auga(82, 95, 86, 13) + pato_goma(110, 80, .95)
    f += adulta(CARME, 136, 92, 86, ((120, 62), (108, 68)), ((152, 64), (148, 74)), **sentada_chan(136, 92, 86, mira=(-1, .5), boca="sorriso"))
    f += mh((108, 68), CARME["pel"], 3.8)
    f += nb(CIBRAN, 28, 94, 46, mira=(1, .3), boca="o", ollos="grandes", man_d=(52, 80), man_e=(40, 82), braco=1.35)
    f += xerra(56, 81, .92, chea=True) + mh((52, 80), CIBRAN["pel"], 3.6) + mh((49, 83), CIBRAN["pel"], 3.6)
    return f


def conto_033_s1_3():
    f = patio33() + lua_icona(92, 63, 24, ollos="abertos", cabeza=-8)
    f += bandexa_auga(78, 95, 86, 13)
    f += pato_goma(106, 79, 1.0, xiro=-12) + liñas("M96 70 q10 -6 20 0", "#3fa3e8", 1.8)
    f += adulta(CARME, 138, 94, 86, ((122, 64), (126, 58)), ((152, 64), (146, 58)), **sentada_chan(138, 94, 86, mira=(-1, .4), boca="o", ollos="grandes"))
    f += nb(CIBRAN, 24, 94, 46, mira=(1, .1), boca="aberta", ollos="risa", man_d=(46, 66), man_e=(10, 84), braco=1.35)
    f += xerra(52, 63, .95, xiro=-52, chea=True) + mh((46, 66), CIBRAN["pel"], 3.8)
    # chorro longo ata o pato
    f += [ruta("M60 64 Q83 62 102 78", s="#3fa3e8", sw=4.2), ruta("M60 64 Q83 62 102 78", s="#bfeaff", sw=1.4)]
    return f


def conto_033_s1_4():
    f = patio33()
    # viñeta pequena arriba: encher a xerra (sen duplicar a Cibrán)
    f += [elipse(26, 20, 17, 14, f=BRANCO, s="#8a94a6", sw=1.5),
          rrect(12, 22, 28, 6, 2, f="#89d0f0", s=LIÑA, sw=1.2)] + xerra(26, 19, .62, chea=True)
    f += frecha("M45 20 Q58 26 60 40", [(60, 45), (55, 38), (64, 38)], "#6b4bb0", 2.0)
    f += bandexa_auga(80, 95, 86, 13) + pato_goma(106, 79, 1.0, xiro=14)
    f += liñas("M96 86 q10 4 20 0", "#3fa3e8", 1.8)
    f += nb(CIBRAN, 26, 94, 46, mira=(1, .1), boca="aberta", ollos="risa", man_d=(48, 64), man_e=(12, 82), braco=1.35)
    f += xerra(54, 61, .95, xiro=-54, chea=True) + mh((48, 64), CIBRAN["pel"], 3.8)
    f += [ruta("M62 62 Q86 60 102 76", s="#3fa3e8", sw=4.2)]
    f += adulta(CARME, 136, 94, 86, ((116, 62), (126, 64)), ((150, 62), (138, 64)), **sentada_chan(136, 94, 86, mira=(-1, .2), boca="aberta", ollos="risa"))
    f += palmas(132, 64, CARME["pel"], .2)
    return f


def conto_033_s1_5():
    f = patio33()
    f += bandexa_auga(62, 95, 68, 12) + pato_goma(72, 81, .86)
    f += nb(CIBRAN, 18, 94, 44, mira=(1, .1), boca="aberta", ollos="risa", man_d=(38, 68), man_e=(6, 84), braco=1.35)
    f += xerra(44, 65, .9, xiro=-48, chea=True) + mh((38, 68), CIBRAN["pel"], 3.6)
    # Carme descalza cos dediños mollados movéndose
    f += adulta(CARME, 134, 94, 88, ((116, 62), (114, 74)), ((150, 62), (146, 74)),
                cadeira=(134, 80), sin_pernas=True, mira=(-1, .4), boca="o", ollos="grandes")
    f += tubiño("M126 82 L106 90", CARME["falda"], 11) + tubiño("M142 82 L148 92", CARME["falda"], 11)
    f += pe_dedos(104, 89, .78, CARME["pel"], -24) + pe_dedos(148, 91, .72, CARME["pel"], 18)
    f += [ruta("M52 66 Q80 68 100 84", s="#3fa3e8", sw=3.6)]
    f += golpes(102, 80, 9, "#3fa3e8", 4, -150, -30)
    return f


# ============================================================ 034 · Lara
LARA = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6b3f1c", roupa="#f6c39a", perna="#f6c39a", pe=None)
PAI34 = dict(tipo="adulta", pel="#f0b88e", pelo="curto", cor_pelo="#1f1a1a", roupa="#ffd23f", pantalon="#3c5a80", zapatos="#3b2a20", manga_curta=True)


def bano34():
    f = cuarto("#ddf0f7", "#c6dce6", "#8eaab8", y=68)
    for x in range(0, 161, 20):
        f.append(ruta(f"M{x} 30 L{x} 68", s="#b9d8e6", sw=1))
    return f + [ruta("M0 30 L160 30 M0 49 L160 49", s="#b9d8e6", sw=1)]


def baneira(x, chan_y=96, w=78, h=24):
    top = chan_y - h
    return [rrect(x - w / 2, top, w, h, 8, f="#f7f3e3", s=LIÑA, sw=1.9),
            elipse(x, top + 2, w * .45, 4.5, f="#89d0f0", s="#4a90c2", sw=1.4)]


def escuma(x, y, t=1.0):
    f = [elipse(-10, 0, 7, 5.5, f=BRANCO, s="#9fb4cc", sw=1.1),
         elipse(0, -3, 8.5, 6.5, f=BRANCO, s="#9fb4cc", sw=1.1),
         elipse(10, 0, 7, 5.5, f=BRANCO, s="#9fb4cc", sw=1.1),
         elipse(-4, 2, 6, 4.5, f=BRANCO), elipse(5, 2, 6, 4.5, f=BRANCO)]
    return poner(f, e=t, dx=x, dy=y)


def vaso_azul(x, y, t=1.0, xiro=0, auga=False):
    f = [ruta("M-6 -7 L6 -7 L5 7 L-5 7 Z", f="#3f86c9", s=LIÑA, sw=1.5),
         elipse(0, -7, 6, 2, f="#89d0f0" if auga else "#2f6fae", s=LIÑA, sw=1.2)]
    if auga:
        f += [ruta("M-7 -5 Q-14 4 -14 14 M-5 -4 Q-11 6 -10 16", s="#3fa3e8", sw=2.6)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def conto_034_s2_1():
    f = bano34() + baneira(52, 96, 76, 24)
    f += nb(LARA, 52, 86, 48, sin_pernas=True, ollos="pechados", boca="pucheiro", brazos="arriba", man_e=(32, 62), man_d=(72, 62))
    # cellas tensas de protesta + mans diante dicindo non + movemento de cabeza
    f += [ruta("M43 47 L49 49 M61 47 L55 49", s=LIÑA, sw=1.6)]
    f += man_aberta(31, 60, .24, LARA["pel"]) + man_aberta(73, 60, .24, LARA["pel"])
    f += escuma(52, 34, 1.05) + liñas("M27 42 Q23 48 27 54 M77 42 Q81 48 77 54", "#e2574c", 2.0)
    f += [rrect(14, 74, 76, 22, 8, f="#f7f3e3", s=LIÑA, sw=1.9)]
    f += adulta(PAI34, 122, 96, 94, ((102, 56), (92, 52)), ((140, 62), (134, 72)), **sentada_chan(122, 96, 94, mira=(-1, .2), boca="sorriso"))
    f += vaso_azul(88, 48, .95, auga=False) + mh((92, 52), PAI34["pel"], 3.8)
    return f


def conto_034_s2_2():
    f = bano34() + baneira(52, 96, 78, 24)
    # auga baixando pola caluga e polas costas (detrás da cabeza, cara seca!)
    f += [ruta("M63 44 Q67 56 64 70 M66 48 Q70 58 67 70", s="#3fa3e8", sw=2.6)]
    f += nb(LARA, 52, 86, 48, sin_pernas=True, ollos="abertos", boca="o", mira=(0, .9), man_e=(34, 70), man_d=(70, 70))
    f += escuma(52, 34, .95)
    # os dediños asomando da auga
    f += pe_dedos(38, 72, .65, LARA["pel"], -12) + pe_dedos(66, 72, .65, LARA["pel"], 12)
    f += [rrect(13, 76, 78, 20, 8, f="#f7f3e3", s=LIÑA, sw=1.9)]
    f += adulta(PAI34, 114, 96, 94, ((94, 38), (75, 25)), ((132, 62), (126, 72)), **sentada_chan(114, 96, 94, mira=(-1, .3), boca="sorriso"))
    # vaso azul vertendo xusto enriba da parte de atrás da cabeza de Lara
    f += vaso_azul(70, 22, .92, xiro=-52, auga=False) + mh((75, 25), PAI34["pel"], 3.8)
    f += [ruta("M64 26 Q56 27 56 34 M66 28 Q61 30 61 38", s="#3fa3e8", sw=2.8)]
    return f


def conto_034_s2_3():
    f = bano34() + porta_aula(146, 68, 22, 48, "#7fb7a6") + lua_icona(146, 72, 28, ollos="abertos", cabeza=-8)
    f += baneira(50, 96, 76, 24)
    f += nb(LARA, 50, 86, 48, sin_pernas=True, cab=(0, 6), ollos="abertos", boca="sorriso", mira=(0, 1.0), man_e=(32, 72), man_d=(68, 72))
    f += escuma(50, 40, .98)
    f += pe_dedos(38, 73, .62, LARA["pel"], -10) + pe_dedos(62, 73, .62, LARA["pel"], 10)
    f += [rrect(12, 76, 76, 20, 8, f="#f7f3e3", s=LIÑA, sw=1.9)]
    f += adulta(PAI34, 114, 96, 92, ((94, 42), (96, 26)), ((132, 60), (126, 70)), **sentada_chan(114, 96, 92, mira=(-1, .4), boca="o", ollos="grandes"))
    f += vaso_azul(96, 21, .95, auga=False) + mh((96, 26), PAI34["pel"], 3.8)
    return f


def conto_034_s2_4():
    f = bano34() + baneira(52, 96, 84, 24)
    # auga e escuma baixando pola caluga e polas costas
    f += [ruta("M63 42 Q68 56 65 70 M67 46 Q71 58 68 70", s="#3fa3e8", sw=2.6)]
    f += escuma(64, 54, .34) + escuma(67, 65, .36)
    # sen escuma na cabeza: pelo limpo e mollado; 10 dediños ben claros e contables
    f += nb(LARA, 52, 86, 50, sin_pernas=True, ollos="risa", boca="aberta", mira=(0, .7), man_e=(24, 60), man_d=(74, 68))
    f += pe_dedos(36, 71, .84, LARA["pel"], -12) + pe_dedos(68, 71, .84, LARA["pel"], 12)
    f += escuma(26, 73, .30) + escuma(80, 73, .32)
    f += dedo((24, 60), (31, 65), LARA["pel"], 2.1)
    f += [rrect(10, 77, 84, 19, 8, f="#f7f3e3", s=LIÑA, sw=1.9)]
    f += adulta(PAI34, 116, 96, 94, ((96, 38), (76, 25)), ((134, 62), (128, 72)), **sentada_chan(116, 96, 94, mira=(-1, .2), boca="aberta", ollos="risa"))
    f += vaso_azul(71, 22, .92, xiro=-52, auga=False) + mh((76, 25), PAI34["pel"], 3.8)
    f += [ruta("M65 26 Q56 27 56 34 M67 28 Q61 30 61 38", s="#3fa3e8", sw=2.8)]
    f += golpes(52, 20, 13, "#3fa3e8", 4, -150, -30)
    return f


def conto_034_s2_5():
    f = bano34() + baneira(46, 96, 76, 24)
    # papá de xeonllos ao lado da bañeira, mirando abaixo os seus pés descalzos
    f += xeonllos(114, 78, falda=PAI34["pantalon"], chan=96, w=17)
    f += pe_dedos(92, 93, .66, PAI34["pel"], -25) + pe_dedos(136, 93, .66, PAI34["pel"], 25)
    f += adulta(PAI34, 114, 96, 92, ((90, 68), (96, 78)), ((138, 68), (132, 78)),
                cadeira=(114, 78), sin_pernas=True, cabeza=(0, 4), mira=(0, 1.35), boca="o", ollos="abertos")
    # Lara rindo agarra o vaso azul e vérteo sobre o pelo negro de papá
    f += nb(LARA, 46, 86, 48, sin_pernas=True, ollos="risa", boca="aberta", mira=(1, -.3), man_d=(69, 44), man_e=(28, 72), braco=1.65)
    f += [rrect(8, 76, 76, 20, 8, f="#f7f3e3", s=LIÑA, sw=1.9)]
    f += vaso_azul(72, 42, .92, xiro=48, auga=False) + mh((69, 44), LARA["pel"], 3.6)
    f += [ruta("M78 36 Q96 18 112 27", s="#3fa3e8", sw=4.0)] + gota_auga(109, 29, .55) + gota_auga(118, 28, .5)
    return f


# ============================================================ 035 · Tiago
TIAGO = dict(pel="#e6aa7c", pelo="curto", cor_pelo="#241712", roupa="#3f9a5e", perna="#3c5a80", pe="#5a3a2a")


def bano35():
    f = cuarto("#e3f2ed", "#d0b38e", "#9a7c58", y=68)
    for x in range(0, 161, 20):
        f.append(ruta(f"M{x} 32 L{x} 68", s="#c4dfd6", sw=1))
    return f + [ruta("M0 32 L160 32 M0 50 L160 50", s="#c4dfd6", sw=1)]


def lavabo(x, chan_y=94, w=54, h=38):
    top = chan_y - h
    return [rrect(x - 7, top + 12, 14, h - 12, 2, f="#eef3f5", s=LIÑA, sw=1.5),
            ruta(f"M{x-w/2} {top} L{x+w/2} {top} L{x+w*.38} {top+15} L{x-w*.38} {top+15} Z", f=BRANCO, s=LIÑA, sw=1.8),
            # billa pechada
            ruta(f"M{x+w*.36} {top} L{x+w*.36} {top-10} Q{x+w*.36} {top-14} {x+w*.2} {top-14}", s="#8a94a6", sw=3.2)]


def xabon(x, y, t=1.0, xiro=0):
    f = [rrect(-9, -6, 18, 12, 4, f="#4a9fe0", s=LIÑA, sw=1.5),
         ruta("M-5 -2 L4 -2", s="#ffffffbb", sw=1.8)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def banquino(x, chan_y=96, w=32, h=14):
    return [rrect(x - w / 2, chan_y - h, w, 5, 2, f="#e0a53c", s=LIÑA, sw=1.5),
            rrect(x - w / 2 + 2, chan_y - h + 5, 5, h - 5, 1, f="#b9773f", s=LIÑA, sw=1.3),
            rrect(x + w / 2 - 7, chan_y - h + 5, 5, h - 5, 1, f="#b9773f", s=LIÑA, sw=1.3)]


def conto_035_s3_1():
    f = bano35() + lavabo(122, 95, 56, 38) + banquino(64, 96, 34, 14)
    f += nb(TIAGO, 64, 83, 46, pose="de_pe", mira=(1, -.1), boca="o", ollos="grandes", man_d=(84, 58), man_e=(48, 66), braco=1.2)
    f += xabon(116, 46, .95, -24)
    f += frecha("M88 54 Q102 36 112 42", [(116, 45), (108, 45), (112, 38)], "#6b4bb0", 2.0)
    f += adulta(CARME, 26, 96, 92, ((8, 62), (16, 72)), ((40, 62), (48, 66)), mira=(1, .1), boca="o", ollos="grandes")
    return f


def conto_035_s3_2():
    f = bano35() + lavabo(126, 95, 48, 36) + banquino(68, 96, 34, 14)
    f += nb(TIAGO, 68, 83, 46, pose="de_pe", mira=(0, .4), boca="aberta", ollos="risa", man_e=(60, 66), man_d=(76, 66))
    # dúas mans cubertas de escuma branca co xabón azul no medio + burbullas
    f += escuma(60, 66, .68) + escuma(76, 66, .68) + xabon(68, 64, .78, 14)
    f += [elipse(53, 56, 2.2, 2.2, f=BRANCO, s="#9fb4cc", sw=1), elipse(83, 58, 2.6, 2.6, f=BRANCO, s="#9fb4cc", sw=1), elipse(79, 51, 1.8, 1.8, f=BRANCO, s="#9fb4cc", sw=1)]
    f += adulta(CARME, 28, 96, 92, ((12, 58), (22, 56)), ((44, 58), (34, 56)), mira=(1, .2), boca="aberta", ollos="risa")
    f += palmas(28, 56, CARME["pel"], .2) + nota_m(47, 13, "#e2574c") + nota_m(55, 22)
    return f


def conto_035_s3_3():
    f = bano35() + porta_aula(142, 68, 24, 50, "#7fb7a6") + lua_icona(142, 74, 30, ollos="abertos", cabeza=-8)
    f += banquino(70, 96, 38, 14)
    f += nb(TIAGO, 70, 81, 52, pose="de_pe", mira=(0, .3), boca="o", ollos="grandes", man_e=(54, 70), man_d=(86, 70))
    # montaña enorme de escuma branca e o xabón azul asomando arriba sen tocar a cara
    f += escuma(70, 74, 1.75) + escuma(70, 66, 1.25) + escuma(70, 61, .78) + xabon(70, 56, .74, -8)
    f += golpes(40, 68, 8, "#e2a03c", 3, -160, -80) + golpes(100, 68, 8, "#e2a03c", 3, -100, -20)
    return f


def conto_035_s3_4():
    f = bano35()
    # mesa baixa de comer á dereita con dous pratos e dúas culleres ben visibles
    f += mesa(130, 74, 48, 16)
    f += [elipse(120, 56, 7.5, 2.8, f=BRANCO, s=LIÑA, sw=1.2), elipse(140, 56, 7.5, 2.8, f=BRANCO, s=LIÑA, sw=1.2),
          ruta("M130 59 L130 51", s="#8a94a6", sw=1.8), elipse(130, 50, 2.2, 3.0, f="#cbd5e1", s="#64748b", sw=1),
          ruta("M150 59 L150 51", s="#8a94a6", sw=1.8), elipse(150, 50, 2.2, 3.0, f="#cbd5e1", s="#64748b", sw=1)]
    f += nb(TIAGO, 40, 96, 48, pose="de_pe", mira=(1, -.2), boca="aberta", ollos="risa", man_e=(60, 64), man_d=(72, 60), braco=1.35)
    f += man_aberta(60, 62, .26, TIAGO["pel"]) + man_aberta(73, 58, .26, TIAGO["pel"])
    f += gota_auga(56, 70, .42) + gota_auga(77, 66, .42)
    # Carme axeonllada e inclinada cara ás mans limpas, cheirándoas cos ollos pechados
    f += xeonllos(108, 78, falda=CARME["falda"], chan=96, w=15)
    f += adulta(CARME, 108, 96, 94, ((88, 68), (92, 80)), ((116, 68), (118, 80)),
                cadeira=(108, 78), sin_pernas=True, inclina=-16, cabeza=(-2, -1), mira=(-1, .4), ollos="pechados", boca="sorriso")
    f += liñas("M76 52 q4 -4 8 0 M78 46 q4 -3 8 0", "#e2a03c", 1.8)
    return f


def conto_035_s3_5():
    f = bano35()
    # xaboneira coa pastilla azul
    f += [rrect(126, 68, 28, 6, 2, f=BRANCO, s=LIÑA, sw=1.4)] + xabon(140, 64, .82)
    # Carme sentada en cadeira baixa coas mans feitas luvas xigantes de escuma (sen mans extra!)
    f += cadeira_madeira(104, 96, 34, 42)
    f += adulta(CARME, 104, 96, 92, ((84, 62), (76, 56)), ((124, 62), (130, 56)),
                cadeira=(104, 74), pe_e=(92, 94), pe_d=(116, 94), mira=(-1, .2), boca="aberta", ollos="grandes")
    f += escuma(74, 54, .92) + escuma(132, 54, .92)
    # Tiago rindo fregando a escuma das mans da mestra
    f += nb(TIAGO, 48, 96, 48, pose="de_pe", mira=(1, -.3), boca="aberta", ollos="risa", man_d=(68, 60), man_e=(32, 78), braco=1.35)
    f += mh((68, 59), TIAGO["pel"], 3.8) + golpes(104, 18, 16, "#e2a03c", 4, -150, -30)
    return f


_NOTAS = {
    "029_s1": ("Candela e a avoa miran o tulipán pechado.", "Xuntan as mans coma o gomo da flor.", "Sae o sol e a flor abre un pouco.",
               "O tulipán aberto cos seus seis pétalos.", "A avoa bocexa coma a flor."),
    "030_s2": ("Papá ensina as botas amarelas e o plástico.", "Fóra chove e papá pisa o charco.", "Uxío gatea á porta ao ver as botas.",
               "Uxío ergue o pé e sinala o plástico.", "Uxío mete as dúas pernas na bota de papá."),
    "031_s3": ("Rut pon o feixón na terra coa avoa.", "Regan a terra e a avoa fai chsss.", "O feixón ten un rabiño branco.",
               "Tapan o feixón e Rut dá palmadiñas.", "Rut mete os pés na terra e régaos."),
    "032_s4": ("Mar esconde as mans e a ra abre a boca.", "Mar saca unha man e ábrea coma a ra.", "A ra, Mar e Lúa saúdan.",
               "Mar abre as dúas mans e a ra séguelle.", "Carme pon a ra no pé."),
    "033_s1": ("O pato está lonxe e seco.", "Cibrán enche a xerra laranxa na bandexa.", "O chorro da xerra chega ao pato.",
               "Enche e bota: o pato baila.", "Cibrán molla os dedos dos pés da mestra."),
    "034_s2": ("Lara ten escuma no pelo e di que non.", "Lara mira os dediños e a auga cae por detrás.", "Lara agacha a cabeza antes do vaso.",
               "Lara sinala os dez dediños sen escuma.", "Lara molla o pelo de papá."),
    "035_s3": ("A pastilla de xabón salta ao lavabo.", "Tiago frega o xabón e sae escuma.", "Unha montaña de escuma nas mans de Tiago.",
               "Tiago ensina as mans limpas antes de comer.", "As mans da mestra parecen luvas brancas."),
}
ESCENAS = {f"conto_{c}_{i}": (globals()[f"conto_{c}_{i}"], n) for c, notas in _NOTAS.items() for i, n in enumerate(notas, 1)}
