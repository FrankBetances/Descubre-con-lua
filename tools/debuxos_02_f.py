#!/usr/bin/env python3
"""Láminas dos contos 036 a 040 (de 0 a 2 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import nb, liñas, CARME, UXIA
from debuxos_02_b import sentada_chan, cabeza_de, tubiño, palmas
from debuxos_02_c import adulta, cuarto
from debuxos_02_d import mh, xeonllos, xanela
from debuxos_02_e import sol_grande, pe_dedos, gota_auga, pato_goma, bano34, baneira


# ------------------------------------------------------------ axudas comúns
def pompa(x, y, r=10, pop=False):
    """Pompa de xabón brillante; se `pop=True`, debúxase rebentando en gotiñas."""
    if pop:
        f = [elipse(x, y, r * .88, r * .88, s="#5eaee6", sw=1.3)]
        for k in range(6):
            a = math.radians(k * 60 + 18)
            x0, y0 = _n(x + math.cos(a) * r * .7), _n(y + math.sin(a) * r * .7)
            x1, y1 = _n(x + math.cos(a) * r * 1.45), _n(y + math.sin(a) * r * 1.45)
            f.append(ruta(f"M{x0} {y0} L{x1} {y1}", s="#4a9ee0", sw=1.6))
        f.append(elipse(_n(x + r * .9), _n(y + r * .5), 1.4, 1.8, f="#7fd0ff"))
        return f
    return [elipse(x, y, r, r, f="#bfeaff88", s="#5eaee6", sw=1.5),
            ruta(f"M{_n(x-r*.55)} {_n(y-r*.25)} Q{_n(x-r*.45)} {_n(y-r*.6)} {_n(x-r*.12)} {_n(y-r*.62)}", s="#ffffffdd", sw=max(1.2, r * .13)),
            elipse(_n(x + r * .36), _n(y + r * .34), _n(max(1.0, r * .18)), _n(max(.8, r * .13)), f="#f9a8d488"),
            elipse(_n(x - r * .28), _n(y + r * .46), _n(max(.9, r * .14)), _n(max(.7, r * .1)), f="#fde68a88")]


def varita_pompas(x, y, t=1.0, xiro=0):
    f = [ruta("M0 10 L0 -4", s="#e2574c", sw=2.4),
         elipse(0, -10, 4.6, 5.8, f="#d8f0ff88", s="#e2574c", sw=2.0)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def manta_chan(x=80, y=91, w=116, h=14, cor="#f8d88a", bordo="#e2874c"):
    return [elipse(x, y, w / 2, h / 2, f=cor, s=bordo, sw=1.7),
            ruta(f"M{x-w*.36} {y} Q{x} {y+h*.22} {x+w*.36} {y}", s="#ffffff88", sw=1.4)]


def onda_vento(x, y, w=22, cor="#4aa3df"):
    return [ruta(f"M{x} {y} Q{x+w*.45} {y-4} {x+w} {y-1}", s=cor, sw=1.7),
            ruta(f"M{x+2} {y+5} Q{x+w*.5} {y+2} {x+w*.9} {y+6}", s="#8fd0f8", sw=1.4)]


# ============================================================ 036 · Noela
NOELA = dict(pel="#f6c39a", pelo="curto", cor_pelo="#3b2214", roupa="#fff8ec", perna="#f6c39a", pe=None)
PAI36 = dict(tipo="adulta", pel="#f0b88e", pelo="curto", cor_pelo="#6b3f1c", roupa="#3f9a5e", pantalon="#3c5a80", zapatos="#7a4a24", manga_curta=True)


def lunares_noela(x, chan_y, alto=46, pose="sentado"):
    e = alto / 66.0
    yc = chan_y - (20 if pose == "sentado" else 31) * e
    cores = ("#f472b6", "#3fa3e8", "#ffd23f", "#57b38a", "#ee8a2b")
    pts = ((-6, -3), (5, -2), (0, 5), (-7, 6), (6, 7))
    return [elipse(_n(x + dx * e), _n(yc + dy * e), _n(2.1 * e), _n(2.1 * e), f=c) for (dx, dy), c in zip(pts, cores)]


def horquilla_noela(x, chan_y, alto=46, pose="sentado", cab=(0, 0)):
    e = alto / 66.0
    cy = chan_y - (49 if pose == "sentado" else 61) * e + cab[1]
    cx = x + cab[0]
    return [rrect(_n(cx + 6 * e), _n(cy - 14 * e), _n(10 * e), _n(4.2 * e), 2, f="#f472b6", s=LIÑA, sw=1.2),
            elipse(_n(cx + 15 * e), _n(cy - 12 * e), _n(2.6 * e), _n(2.6 * e), f="#f472b6", s=LIÑA, sw=1.1)]


def noela(x, chan_y, alto=46, **kw):
    pose = kw.get("pose", "sentado")
    cab = kw.get("cab", (0, 0))
    return nb(NOELA, x, chan_y, alto, **kw) + lunares_noela(x, chan_y, alto, pose) + horquilla_noela(x, chan_y, alto, pose, cab)


def patio36():
    f = fondo("#cbeeff") + sol_grande(20, 16, 9) + nube_ceo(132, 16, .85)
    return f + [rrect(0, 64, 160, 36, 0, f="#8cc96c"), ruta("M0 64 L160 64", s="#5d9444", sw=2)]


def conto_036_s4_1():
    f = patio36() + manta_chan(70, 92, 108, 12)
    f += pompa(20, 42, 7.5, pop=False) + pompa(30, 58, 5.5, pop=True) + pompa(63, 56, 5.8, pop=True)
    f += pompa(86, 40, 17, pop=False)
    f += noela(44, 93, 46, mira=(.6, -.5), boca="aberta", ollos="risa", man_e=(32, 64), man_d=(56, 68), braco=1.25)
    f += mh((32, 64), NOELA["pel"], 3.2) + mh((56, 68), NOELA["pel"], 3.2)
    f += adulta(PAI36, 128, 94, 90, ((110, 52), (106, 44)), ((144, 58), (138, 70)),
                **sentada_chan(128, 94, 90, mira=(-1, -.1), boca="o"))
    f += varita_pompas(106, 38, .92, -32) + mh((106, 44), PAI36["pel"], 3.6)
    return f


def conto_036_s4_2():
    f = patio36() + manta_chan(70, 92, 108, 12)
    f += pompa(78, 44, 21, pop=False)
    f += noela(34, 94, 48, mira=(1, -.6), boca="o", ollos="grandes", man_d=(49, 62), man_e=(16, 80), braco=1.25)
    f += mh((49, 62), NOELA["pel"], 3.2) + dedo((49, 62), (55, 57), NOELA["pel"], 2.3)
    f += adulta(PAI36, 128, 94, 90, ((110, 58), (106, 68)), ((144, 58), (138, 70)),
                **sentada_chan(128, 94, 90, mira=(-1, .1), boca="sorriso", ollos="abertos"))
    f += varita_pompas(106, 64, .85, -18) + mh((106, 68), PAI36["pel"], 3.5)
    return f


def conto_036_s4_3():
    f = patio36() + manta_chan(78, 92, 118, 12)
    f += pompa(78, 22, 18, pop=False) + golpes(78, 22, 23, "#e2a03c", 4, -150, -30)
    f += lua_icona(134, 90, 29, ollos="abertos", cabeza=-18)
    f += noela(42, 94, 48, mira=(.8, -1.2), boca="o", ollos="grandes", man_d=(62, 54), man_e=(24, 80), braco=1.35)
    f += mh((62, 54), NOELA["pel"], 3.2) + dedo((62, 54), (67, 45), NOELA["pel"], 2.3)
    f += adulta(PAI36, 84, 94, 88, ((66, 62), (68, 74)), ((102, 62), (98, 74)),
                **sentada_chan(84, 94, 88, mira=(0, -1.2), boca="sorriso", ollos="abertos"))
    return f


def conto_036_s4_4():
    f = patio36() + arbore(124, 68, 46)
    # pompa moi pequeniña arriba no ceo despexado
    f += pompa(124, 12, 3.6, pop=False) + golpes(124, 12, 8, "#e2a03c", 4, -155, -25)
    f += manta_chan(58, 92, 92, 11)
    f += noela(44, 94, 46, mira=(1, -1.0), boca="aberta", ollos="risa", man_e=(22, 62), man_d=(62, 54), braco=1.35, brazos="arriba")
    f += man_aberta(22, 60, .24, NOELA["pel"]) + liñas("M16 54 q-4 4 -3 10", "#6b4bb0", 1.7)
    f += mh((62, 54), NOELA["pel"], 3.0) + dedo((62, 54), (70, 46), NOELA["pel"], 2.2)
    f += adulta(PAI36, 94, 94, 88, ((76, 46), (82, 36)), ((112, 62), (108, 74)),
                **sentada_chan(94, 94, 88, mira=(.6, -1.1), boca="sorriso", ollos="abertos"))
    f += tubiño("M76 46 L84 36", PAI36["pel"], 5.6) + [rrect(82, 34, 15, 4.0, 2, f=PAI36["pel"], s=LIÑA, sw=1.4)]
    return f


def conto_036_s4_5():
    f = patio36()
    # papá sentado coas pernas estiradas e o zapato marrón en primeiro plano
    f += adulta(PAI36, 112, 94, 90, ((92, 66), (92, 78)), ((134, 66), (132, 78)),
                cadeira=(112, 80), sin_pernas=True, mira=(-1, 1.0), cabeza=(-2, -1), boca="o", ollos="grandes")
    f += tubiño("M106 82 L80 90", PAI36["pantalon"], 11.5) + tubiño("M120 82 L134 91", PAI36["pantalon"], 11.5)
    f += [elipse(75, 90, 9.5, 5.2, f=PAI36["zapatos"], s=LIÑA, sw=1.7),
          elipse(137, 91, 8.2, 4.8, f=PAI36["zapatos"], s=LIÑA, sw=1.6)]
    # pompa grande posada xusto no zapato marrón estalando en gotiñas
    f += pompa(74, 77, 13, pop=True)
    f += noela(34, 94, 48, mira=(1, .2), boca="aberta", ollos="risa", man_d=(53, 75), man_e=(16, 82), braco=1.25)
    f += mh((53, 75), NOELA["pel"], 3.2) + dedo((53, 75), (61, 74), NOELA["pel"], 2.3)
    return f


# ============================================================ 037 · Aroa
AROA = dict(pel="#f7c9a4", pelo="rizos", cor_pelo="#f2c94c", roupa="#d8342c", perna="#f7c9a4", pe=None)
NAI37 = dict(tipo="adulta", pel="#f0b88e", pelo="melena", cor_pelo="#3b2214", roupa="#2f6fc4", falda="#2f6fc4", zapatos="#f0b88e", manga_curta=True)


def sombreiro_aroa(x, chan_y, alto=42, pose="sentado", cab=(0, 0)):
    e = alto / 66.0
    cy = chan_y - (49 if pose == "sentado" else 61) * e + cab[1]
    cx = x + cab[0]
    return [ruta(f"M{_n(cx-15*e)} {_n(cy-15*e)} C{_n(cx-14*e)} {_n(cy-31*e)} {_n(cx+14*e)} {_n(cy-31*e)} {_n(cx+15*e)} {_n(cy-15*e)} Z",
                 f=BRANCO, s=LIÑA, sw=1.5),
            elipse(_n(cx), _n(cy - 15 * e), _n(22 * e), _n(4.5 * e), f=BRANCO, s=LIÑA, sw=1.5),
            ruta(f"M{_n(cx-13*e)} {_n(cy-18*e)} Q{_n(cx)} {_n(cy-15*e)} {_n(cx+13*e)} {_n(cy-18*e)}", s="#d8342c", sw=2.0)]


def aroa(x, chan_y, alto=42, **kw):
    return nb(AROA, x, chan_y, alto, **kw) + sombreiro_aroa(x, chan_y, alto, kw.get("pose", "sentado"), kw.get("cab", (0, 0)))


def praia(y=56, calmo=False):
    f = fondo("#c4ecff") + sol_grande(138, 16, 10)
    f += [rrect(0, 38, 160, 26, 0, f="#3fa3e8"), ruta("M0 38 L160 38", s="#2a7ab8", sw=1.6)]
    if calmo:
        f.append(ruta("M12 46 L48 46 M66 49 L110 49 M122 45 L148 45", s="#8ed4ff", sw=1.5))
    else:
        f.append(ruta("M10 46 q14 -4 28 0 M68 48 q16 -4 32 0 M118 45 q14 -4 28 0", s="#ffffffaa", sw=1.6))
    f += [rrect(0, y, 160, 100 - y, 0, f="#f2d599"), ruta(f"M0 {y} L160 {y}", s="#c9a566", sw=1.5)]
    # area mollada na beira
    f += [rrect(0, y, 160, 14, 0, f="#d8b474")]
    return f


def ola_escuma(y=64, x0=0, x1=160, amp=5):
    pts = [f"M{x0} {y}"]
    step = 16
    for x in range(x0, x1, step):
        pts.append(f"Q{x+step/2} {y-amp} {min(x+step, x1)} {y}")
    pts.append(f"L{x1} {y+10} L{x0} {y+10} Z")
    return [ruta(" ".join(pts), f=BRANCO, s="#4aa3df", sw=1.5)]


def conto_037_s1_1():
    f = praia(62)
    # auga pouco fonda translúcida con escuma arredor (sen tapar os pés!)
    f += [rrect(0, 77, 160, 14, 0, f="#89d0f088")]
    f += [ruta("M0 78 Q12 73 24 78 Q36 73 48 78 Q60 73 72 78 Q84 73 96 78 Q108 73 120 78 Q132 73 144 78 Q152 74 160 78", s=BRANCO, sw=2.8)]
    f += adulta(NAI37, 86, 92, 88, ((64, 58), (62, 66)), ((106, 58), (94, 66)),
                pe_e=(76, 89), pe_d=(96, 89), mira=(-.3, .6), boca="aberta", ollos="risa")
    f += aroa(72, 81, 42, sin_pernas=True, man_e=(56, 70), man_d=(88, 70), mira=(0, 1.0), boca="o", ollos="grandes")
    f += pe_dedos(60, 82, .62, AROA["pel"], -12) + pe_dedos(84, 82, .62, AROA["pel"], 12)
    f += golpes(56, 86, 6, "#3fa3e8", 3, 140, 220) + golpes(88, 86, 6, "#3fa3e8", 3, -40, 40)
    return f


def conto_037_s1_2():
    # primeiro plano dos pés na espuma da ola
    f = praia(48) + ola_escuma(70, 0, 160, 6)
    f += adulta(NAI37, 126, 92, 92, ((106, 54), (92, 58)), ((144, 60), (140, 72)),
                pe_e=(114, 90), pe_d=(134, 90), mira=(-1, .6), boca="sorriso", ollos="risa")
    f += aroa(58, 86, 54, sin_pernas=True, mira=(0, 1.1), boca="aberta", ollos="risa", man_e=(36, 72), man_d=(80, 72))
    f += pe_dedos(42, 82, .95, AROA["pel"], -10) + pe_dedos(74, 82, .95, AROA["pel"], 10)
    # salpicaduras xunto aos pés (nunca preto dos ollos!)
    f += golpes(42, 74, 8, "#3fa3e8", 3, -155, -105) + golpes(74, 74, 8, "#3fa3e8", 3, -75, -25)
    f += gota_auga(28, 79, .42) + gota_auga(88, 79, .42)
    return f


def conto_037_s1_3():
    f = praia(62, calmo=True)
    # ola curva natural con cresta de escuma e base fundida no mar
    f += [ruta("M106 56 C116 44 134 40 144 48 C139 48 136 52 146 56 Z", f="#2a86d0"),
          ruta("M110 51 C119 42 134 40 143 47 C137 47 135 50 138 52", s=BRANCO, sw=3.2),
          elipse(118, 43, 1.6, 1.6, f=BRANCO), elipse(128, 40, 1.8, 1.8, f=BRANCO)]
    f += golpes(128, 37, 6, "#3fa3e8", 3, -135, -45)
    f += adulta(NAI37, 54, 94, 88, ((36, 58), (44, 64)), ((74, 58), (66, 64)),
                pe_e=(44, 90), pe_d=(64, 90), mira=(.8, .3), boca="o", ollos="grandes")
    # Aroa xa ergue as dúas pernas ben altas rindo!
    f += aroa(60, 78, 42, pe_e=(40, 62), pe_d=(82, 62), man_e=(42, 66), man_d=(78, 64), mira=(1, -.1), boca="aberta", ollos="risa")
    return f


def conto_037_s1_4():
    f = praia(62, calmo=True)
    # toalla seca á dereita con Lúa mirando
    f += [rrect(112, 76, 40, 18, 4, f="#ffd85c", s="#d99a1e", sw=1.6)] + lua_icona(132, 87, 26, ollos="abertos", cabeza=-8)
    f += adulta(NAI37, 46, 94, 88, ((28, 58), (38, 66)), ((66, 58), (62, 66)),
                pe_e=(36, 90), pe_d=(56, 90), mira=(1, .3), boca="sorriso", ollos="abertos")
    f += aroa(66, 78, 42, pe_e=(54, 82), pe_d=(78, 82), man_d=(88, 64), man_e=(48, 66), braco=1.35, mira=(1, .2), boca="sorriso", ollos="abertos")
    f += man_aberta(90, 63, .26, AROA["pel"]) + liñas("M98 58 q4 -5 8 0 M98 68 q4 4 8 0", "#6b4bb0", 1.7)
    return f


def conto_037_s1_5():
    f = praia(60)
    # ola curva natural que riza e molla o cu de mamá (sen bordes rectos!)
    f += [ruta("M160 44 C132 36 108 42 90 60 C102 60 104 69 86 76 C110 86 138 86 160 80 Z", f="#4fa3e0"),
          ruta("M92 59 C110 43 132 39 160 46", s=BRANCO, sw=3.4),
          elipse(95, 58, 3.5, 2.5, f=BRANCO), elipse(106, 51, 2.5, 2.0, f=BRANCO)]
    # mamá sentada cara á esquerda, cara de susto 100% despexada
    f += adulta(NAI37, 68, 92, 88, ((48, 56), (52, 66)), ((86, 56), (82, 66)),
                cadeira=(68, 68), pe_e=(48, 86), pe_d=(26, 84), mira=(-.8, .1), boca="o", ollos="grandes")
    # espuma e gotas golpeando o cu de mamá
    f += [elipse(82, 72, 7.5, 5.2, f=BRANCO, s="#4aa3df", sw=1.2), elipse(88, 66, 5.2, 3.8, f=BRANCO, s="#4aa3df", sw=1.1)]
    f += golpes(89, 61, 11, "#3fa3e8", 4, -95, 15)
    # Aroa máis baixa e á esquerda: as dúas caras enteiras!
    f += aroa(42, 82, 40, pe_e=(24, 66), pe_d=(54, 64), man_d=(66, 62), man_e=(28, 70), braco=1.4, mira=(1, .1), boca="aberta", ollos="risa")
    f += mh((66, 62), AROA["pel"], 3.0) + dedo((66, 62), (76, 60), AROA["pel"], 2.2)
    return f


# ============================================================ 038 · Pedro
PEDRO = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6b3f1c", roupa="#ee8a2b", perna="#3c5a80", pe="#7a4a24")
NAI38 = dict(tipo="adulta", pel="#f3c29c", pelo="cola", cor_pelo="#c2531f", roupa="#f7f3e3", pantalon="#3c5a80", zapatos="#5a3a2a")


def remolino(x, chan_y, alto=48, pose="de_pe", cab=(0, 0)):
    e = alto / 66.0
    cy = chan_y - (49 if pose == "sentado" else 61) * e + cab[1]
    cx = x + cab[0]
    return [ruta(f"M{_n(cx-3*e)} {_n(cy-19*e)} C{_n(cx-1*e)} {_n(cy-29*e)} {_n(cx+7*e)} {_n(cy-27*e)} {_n(cx+5*e)} {_n(cy-21*e)}", s="#6b3f1c", sw=2.6)]


def pedro(x, chan_y, alto=48, **kw):
    return nb(PEDRO, x, chan_y, alto, **kw) + remolino(x, chan_y, alto, kw.get("pose", "sentado"), kw.get("cab", (0, 0)))


def peixe_amarelo(x, y, t=1.0, espello=False, boca_aberta=True):
    """Peixe amarelo do acuario; mira cara á esquerda por defecto."""
    f = [elipse(0, 0, 14, 9.5, f="#ffd23f", s=LIÑA, sw=1.7),
         poli([(12, 0), (22, -8), (22, 8)], f="#f5b420", s=LIÑA, sw=1.6),
         poli([(-2, -9), (5, -15), (9, -8)], f="#f5b420", s=LIÑA, sw=1.3),
         elipse(-6, -2.5, 2.2, 2.5, f=NEGRO), elipse(-5.4, -3.3, .8, .9, f=BRANCO),
         ruta("M1 -5 Q4 0 1 5", s="#d99416", sw=1.4)]
    if boca_aberta:
        f.append(elipse(-14.2, 1.4, 3.0, 3.6, f="#8f1d2c", s=LIÑA, sw=1.5))
    else:
        f.append(ruta("M-14 1 L-10 1", s=LIÑA, sw=1.6))
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def burbullas(x, y, n=3):
    pts = ((0, 0, 2.4), (-3, -8, 1.9), (2, -16, 1.5))[:n]
    return [elipse(x + dx, y + dy, r, r, f="#d8f4ffaa", s="#7dd3fc", sw=1.2) for dx, dy, r in pts]


def acuario_fondo(cx=88):
    f = fondo("#254a73") + [rrect(0, 76, 160, 24, 0, f="#3a6085"), ruta("M0 76 L160 76", s="#1d3857", sw=2)]
    # cristal do acuario á dereita
    f += [rrect(cx, 6, 156 - cx, 72, 3, f="#38bdf866", s="#cbd5e1", sw=2.6),
          ruta(f"M{cx+8} 12 L{cx+22} 34 M{cx+6} 26 L{cx+14} 38", s="#ffffff66", sw=2.0),
          ruta(f"M{cx+14} 76 Q{cx+12} 62 {cx+18} 54 M{cx+48} 76 Q{cx+52} 60 {cx+46} 50", s="#22c55e", sw=3.2)]
    return f


def conto_038_s2_1():
    f = acuario_fondo(86)
    f += peixe_amarelo(122, 44, .95, boca_aberta=True) + burbullas(106, 40, 2)
    f += adulta(NAI38, 24, 94, 88, ((10, 58), (16, 70)), ((40, 58), (34, 70)), mira=(1, .1), boca="sorriso")
    f += pedro(60, 94, 50, pose="de_pe", mira=(1, -.3), boca="aberta", ollos="grandes", man_e=(84, 50), man_d=(84, 62), braco=1.45)
    f += man_aberta(85, 50, .24, PEDRO["pel"]) + man_aberta(85, 62, .24, PEDRO["pel"])
    f += golpes(86, 56, 7, "#ffd23f", 3, 140, 220)
    return f


def conto_038_s2_2():
    # primeiro plano cara a cara co peixe amarelo de boca redonda aberta
    f = fondo("#254a73") + [rrect(76, 4, 80, 92, 3, f="#38bdf877", s="#cbd5e1", sw=3.0),
                            ruta("M86 12 L102 36", s="#ffffff66", sw=2.4)]
    f += peixe_amarelo(118, 48, 1.55, boca_aberta=True) + burbullas(92, 44, 3)
    f += adulta(NAI38, 20, 94, 88, ((8, 60), (14, 72)), ((36, 60), (32, 72)), mira=(1, -.1), boca="sorriso")
    f += pedro(52, 96, 58, pose="de_pe", mira=(1.1, -.2), boca="sorriso", ollos="grandes", man_e=(36, 78), man_d=(68, 78))
    return f


def conto_038_s2_3():
    f = acuario_fondo(82)
    f += peixe_amarelo(112, 52, 1.25, boca_aberta=True) + burbullas(91, 46, 3)
    f += adulta(NAI38, 22, 94, 88, ((8, 58), (14, 70)), ((36, 58), (34, 70)), mira=(1, .1), boca="sorriso", ollos="risa")
    f += pedro(58, 94, 52, pose="de_pe", mira=(1.0, -.1), boca="o", ollos="grandes", man_e=(40, 76), man_d=(74, 76))
    f += golpes(82, 48, 10, "#ffd23f", 4, -135, -45)
    return f


def conto_038_s2_4():
    # dous momentos separados por barra branca no medio
    f = [rrect(0, 0, 80, 100, 0, f="#254a73"), rrect(80, 0, 80, 100, 0, f="#254a73"),
         rrect(44, 8, 34, 70, 2, f="#38bdf866", s="#cbd5e1", sw=2.0),
         rrect(118, 8, 38, 70, 2, f="#38bdf866", s="#cbd5e1", sw=2.0),
         rrect(0, 78, 160, 22, 0, f="#3a6085")]
    # esquerda: mamá fai blub e o peixe marcha de costas
    f += adulta(NAI38, 24, 94, 78, ((12, 60), (16, 70)), ((36, 60), (32, 70)), mira=(1, -.1), boca="o", ollos="grandes")
    f += peixe_amarelo(62, 44, .78, espello=True, boca_aberta=False) + liñas("M48 44 L54 44 M49 48 L54 48", "#fde68a", 1.5)
    # dereita: Pedro fai blub e o peixe volve cara a el
    f += pedro(99, 94, 48, pose="de_pe", mira=(1, -.2), boca="o", ollos="risa", man_e=(86, 78), man_d=(112, 78))
    f += peixe_amarelo(136, 48, .82, espello=False, boca_aberta=True) + burbullas(124, 44, 2)
    f += [ruta("M80 0 L80 100", s=BRANCO, sw=3.2)]
    return f


def conto_038_s2_5():
    pedro_bano = dict(PEDRO, roupa=PEDRO["pel"], perna=PEDRO["pel"], pe=None)
    f = bano34() + baneira(52, 96, 82, 24)
    f += nb(pedro_bano, 40, 84, 48, sin_pernas=True, mira=(1, .3), boca="o", ollos="grandes", man_e=(24, 72), man_d=(56, 72))
    f += remolino(40, 84, 48, "sentado")
    # auga azul ata o peito de Pedro
    f += [rrect(13, 69, 78, 9, 3, f="#89d0f0cc", s="#4aa3df", sw=1.3)]
    f += pato_goma(72, 68, 1.0)
    f += [rrect(11, 76, 82, 20, 8, f="#f7f3e3", s=LIÑA, sw=1.9)]
    # mamá tapa o riso coa man por debaixo dos ollos
    f += adulta(NAI38, 124, 96, 92, ((106, 66), (118, 52)), ((142, 66), (138, 76)),
                **sentada_chan(124, 96, 92, mira=(-1, .2), boca="aberta", ollos="risa"))
    return f


# ============================================================ 039 · Sira
SIRA = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#1f1a1a", roupa="#fff8ec", perna="#f6c39a", pe=None)
AVOA39 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#d8d5ce", roupa="#b38ddb", falda="#4b5563", zapatos="#5a3a2a", manga_curta=True)
AVO39 = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#c8c4bc", roupa="#4a86d0", raias="#1f4a8a", pantalon="#4b5563", zapatos="#3b2a20")


def cereixas_sira(x, chan_y, alto=46, pose="sentado"):
    e = alto / 66.0
    yc = chan_y - (20 if pose == "sentado" else 31) * e
    return [ruta(f"M{_n(x-3*e)} {_n(yc+2*e)} Q{_n(x)} {_n(yc-6*e)} {_n(x+4*e)} {_n(yc-4*e)}", s="#3f9a5e", sw=1.5),
            ruta(f"M{_n(x+4*e)} {_n(yc+3*e)} L{_n(x+4*e)} {_n(yc-4*e)}", s="#3f9a5e", sw=1.5),
            elipse(_n(x - 3 * e), _n(yc + 3 * e), _n(3.2 * e), _n(3.2 * e), f="#d8342c", s=LIÑA, sw=1.1),
            elipse(_n(x + 4 * e), _n(yc + 4 * e), _n(3.2 * e), _n(3.2 * e), f="#d8342c", s=LIÑA, sw=1.1)]


def flequillo_voando(x, chan_y, alto=46, pose="sentado", cab=(0, 0)):
    """Levanta o propio flequillo deixando a fronte á vista."""
    e = alto / 66.0
    cy = chan_y - (49 if pose == "sentado" else 61) * e + cab[1]
    cx = x + cab[0]
    # fronte despexada (cobre o flequillo baixo)
    f = [elipse(_n(cx), _n(cy - 9.2 * e), _n(16.8 * e), _n(8.0 * e), f=SIRA["pel"]),
         # contorno superior da cabeza (coronilla) sen tapar a fronte
         ruta(f"M{_n(cx-19*e)} {_n(cy-4*e)} C{_n(cx-22*e)} {_n(cy-22*e)} {_n(cx+22*e)} {_n(cy-22*e)} {_n(cx+19*e)} {_n(cy-4*e)}", s=LIÑA, sw=1.8),
         # masa do flequillo levantada cara arriba e á esquerda polo vento
         ruta(f"M{_n(cx-17*e)} {_n(cy-10*e)} C{_n(cx-24*e)} {_n(cy-22*e)} {_n(cx-12*e)} {_n(cy-30*e)} {_n(cx+4*e)} {_n(cy-26*e)} "
              f"C{_n(cx+14*e)} {_n(cy-24*e)} {_n(cx+18*e)} {_n(cy-16*e)} {_n(cx+17*e)} {_n(cy-10*e)} "
              f"C{_n(cx+8*e)} {_n(cy-18*e)} {_n(cx-8*e)} {_n(cy-19*e)} {_n(cx-17*e)} {_n(cy-10*e)} Z",
              f="#1f1a1a", s=LIÑA, sw=1.4),
         ruta(f"M{_n(cx-13*e)} {_n(cy-18*e)} Q{_n(cx-21*e)} {_n(cy-24*e)} {_n(cx-17*e)} {_n(cy-29*e)}", s="#1f1a1a", sw=2.6),
         ruta(f"M{_n(cx-5*e)} {_n(cy-20*e)} Q{_n(cx-13*e)} {_n(cy-29*e)} {_n(cx-6*e)} {_n(cy-32*e)}", s="#1f1a1a", sw=2.4),
         ruta(f"M{_n(cx+4*e)} {_n(cy-20*e)} Q{_n(cx-3*e)} {_n(cy-28*e)} {_n(cx+4*e)} {_n(cy-31*e)}", s="#1f1a1a", sw=2.2)]
    return f


def sira(x, chan_y, alto=46, voando=False, **kw):
    base = dict(SIRA, pelo="curto") if voando else SIRA
    f = nb(base, x, chan_y, alto, **kw) + cereixas_sira(x, chan_y, alto, kw.get("pose", "sentado"))
    if voando:
        f += flequillo_voando(x, chan_y, alto, kw.get("pose", "sentado"), kw.get("cab", (0, 0)))
    return f


def abanico_vermello(x, y, t=1.0, xiro=0):
    f = [ruta("M0 10 L-16 -6 C-8 -16 8 -16 16 -6 Z", f="#d8342c", s=LIÑA, sw=1.6),
         ruta("M0 10 L-8 -10 M0 10 L0 -12 M0 10 L8 -10", s="#ffd23f", sw=1.3)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def sombreiro_palla(x, y, t=1.0, xiro=0):
    f = [elipse(0, 2, 18, 6, f="#f2cc6c", s=LIÑA, sw=1.7),
         ruta("M-10 1 C-10 -12 10 -12 10 1 Z", f="#f2cc6c", s=LIÑA, sw=1.6),
         ruta("M-10 -1 Q0 2 10 -1", s="#e2574c", sw=2.4)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def xardin39():
    f = fondo("#dff5d8") + sol_grande(140, 14, 9) + [rrect(0, 62, 160, 38, 0, f="#8cc96c"), ruta("M0 62 L160 62", s="#5d9444", sw=2)]
    f += arbore(24, 68, 52, "#5ea04d")
    return f + [elipse(66, 90, 56, 10, f="#70ab52")]


def conto_039_s3_1():
    f = xardin39() + manta_chan(74, 92, 118, 12, "#fff3d1", "#e29a1e")
    f += sira(48, 93, 46, voando=True, ollos="pechados", boca="sorriso", man_e=(32, 80), man_d=(64, 80))
    f += onda_vento(68, 52, 22)
    f += adulta(AVOA39, 122, 94, 90, ((102, 58), (94, 54)), ((140, 64), (134, 74)),
                **sentada_chan(122, 94, 90, mira=(-1, .2), boca="sorriso", ollos="abertos"))
    f += abanico_vermello(90, 50, 1.0, -30) + mh((94, 54), AVOA39["pel"], 3.6)
    return f


def conto_039_s3_2():
    f = xardin39() + manta_chan(74, 92, 118, 12, "#fff3d1", "#e29a1e")
    f += sira(48, 93, 46, mira=(1, -.1), boca="aberta", ollos="risa", man_e=(66, 68), man_d=(72, 68), braco=1.35)
    f += abanico_vermello(74, 64, 1.0, 28) + mh((66, 68), SIRA["pel"], 3.4) + mh((72, 68), SIRA["pel"], 3.4)
    f += onda_vento(84, 48, 22)
    f += adulta(AVOA39, 122, 94, 90, ((102, 64), (104, 74)), ((140, 64), (134, 74)),
                **sentada_chan(122, 94, 90, ollos="pechados", boca="sorriso"))
    # pelo gris da avoa levantado polo vento (con perfil para verse ben no ceo)
    cx, cy, e = cabeza_de(122, 94, 90, **sentada_chan(122, 94, 90))
    f += [ruta(f"M{cx-6} {cy-11} Q{cx+2} {cy-22} {cx+10} {cy-17}", s=LIÑA, sw=5.0),
          ruta(f"M{cx-6} {cy-11} Q{cx+2} {cy-22} {cx+10} {cy-17}", s=AVOA39["cor_pelo"], sw=3.0),
          ruta(f"M{cx+2} {cy-11} Q{cx+10} {cy-22} {cx+16} {cy-15}", s=LIÑA, sw=4.6),
          ruta(f"M{cx+2} {cy-11} Q{cx+10} {cy-22} {cx+16} {cy-15}", s=AVOA39["cor_pelo"], sw=2.6)]
    return f


def conto_039_s3_3():
    f = xardin39() + manta_chan(66, 92, 108, 12, "#fff3d1", "#e29a1e")
    f += lua_icona(134, 92, 26, pose="durmida")
    f += sira(44, 93, 46, voando=True, ollos="pechados", boca="sorriso", man_e=(28, 76), man_d=(64, 81), braco=1.3)
    # abanico abaixo e ao lado: a cara e o queixo de Sira 100% despexados!
    f += abanico_vermello(66, 78, .85, -24) + mh((64, 81), SIRA["pel"], 3.4)
    f += onda_vento(54, 58, 16)
    f += adulta(AVOA39, 98, 94, 88, ((80, 64), (82, 74)), ((116, 64), (112, 74)),
                **sentada_chan(98, 94, 88, mira=(-1, .2), boca="sorriso", ollos="abertos"))
    return f


def conto_039_s3_4():
    f = xardin39() + manta_chan(74, 92, 118, 12, "#fff3d1", "#e29a1e")
    f += abanico_vermello(78, 90, .82, 14)
    f += sira(44, 93, 46, voando=True, mira=(.4, -.1), boca="aberta", ollos="risa", man_e=(26, 78), man_d=(64, 72), braco=1.35)
    f += sombreiro_palla(68, 70, .92, 22) + mh((64, 72), SIRA["pel"], 3.5)
    f += onda_vento(52, 54, 16)
    f += adulta(AVOA39, 122, 94, 90, ((102, 62), (112, 64)), ((140, 62), (132, 64)),
                **sentada_chan(122, 94, 90, mira=(-1, .2), boca="aberta", ollos="risa"))
    f += palmas(122, 64, AVOA39["pel"], .2)
    return f


def conto_039_s3_5():
    f = xardin39()
    f += cadeira_madeira(110, 94, 34, 40)
    f += adulta(AVO39, 110, 94, 90, ((92, 62), (94, 74)), ((128, 62), (124, 74)),
                cadeira=(110, 74), pe_e=(98, 92), pe_d=(122, 92), mira=(-.3, -.3), boca="o", ollos="grandes")
    # camisa de CADROS (liñas verticais e cruce claro sobre as horizontais)
    f += [ruta(f"M{vx} 51 L{vx} 73", s="#1f4a8a", sw=1.4) for vx in (104, 110, 116)]
    f += [ruta(f"M101 {hy} L119 {hy}", s="#93c5fd88", sw=1.1) for hy in (56, 62, 68)]
    # o único pelo longo do avó de pé, enteiro dentro do debuxo!
    cx, cy, e = cabeza_de(110, 94, 90, cadeira=(110, 74))
    f += [ruta(f"M{cx} {cy-11} C{cx-2} {cy-17} {cx+4} {cy-21} {cx+1} {cy-26}", s="#4a4745", sw=2.6)]
    f += golpes(cx, cy - 20, 7, "#e2a03c", 4, -155, -25)
    f += sira(54, 94, 48, pose="de_pe", mira=(1, -.5), boca="aberta", ollos="risa", man_e=(36, 76), man_d=(80, 66), braco=1.45)
    f += sombreiro_palla(82, 60, .86, 26) + mh((80, 66), SIRA["pel"], 3.4) + onda_vento(84, 38, 18)
    f += adulta(AVOA39, 142, 94, 86, ((126, 62), (132, 68)), ((156, 62), (150, 70)),
                mira=(-1, .1), boca="aberta", ollos="risa")
    return f


# ============================================================ 040 · Uxía
NAI40 = dict(tipo="adulta", pel="#f6c39a", pelo="curto", cor_pelo="#f2c94c", roupa="#2f6fc4", falda="#2f6fc4", zapatos="#3b2a20", manga_curta=True)


def pegada_man(x, y, t=1.0, cor="#2f6fc4"):
    """Pegada clara de man humana: palma, polgar lateral e catro dedos xuntos."""
    f = [rrect(-5, -2, 10, 8.5, 4.2, f=cor),
         ruta("M-4.6 3 C-8.2 1.8 -9.2 -1.2 -7.4 -2.2 C-6 -3 -4.6 -.8 -4.0 1.4 Z", f=cor)]
    for dx, h in ((-3.5, 6.2), (-1.2, 7.6), (1.2, 7.2), (3.5, 5.6)):
        f.append(rrect(dx - 1.15, -2 - h + 1.2, 2.3, h, 1.15, f=cor))
    return poner(f, e=t, dx=x, dy=y)


def pegada_pe(x, y, t=1.0, cor="#2f6fc4"):
    f = [elipse(0, 3, 4.4, 6.2, f=cor)]
    for dx, dy, r in ((-3.5, -4.8, 1.5), (-1.4, -5.8, 1.2), (.7, -5.6, 1.1), (2.4, -4.8, 1.0), (3.8, -3.6, .9)):
        f.append(elipse(dx, dy, r, r * 1.1, f=cor))
    return poner(f, e=t, dx=x, dy=y)


def caixa_recordos(x, chan_y=94, w=32, h=18, aberta=False):
    top = chan_y - h
    f = [rrect(x - w / 2, top, w, h, 2, f="#ffd23f", s=LIÑA, sw=1.7),
         elipse(x - 7, top + h * .55, 2.4, 2.4, f="#e2574c"),
         elipse(x + 7, top + h * .55, 2.4, 2.4, f="#3fa3e8")]
    if aberta:
        f.append(rrect(x - w / 2 - 2, top - 11, w + 4, 6, 2, f="#ee8a2b", s=LIÑA, sw=1.5))
    else:
        f.append(rrect(x - w / 2 - 2, top - 5, w + 4, 6, 2, f="#ee8a2b", s=LIÑA, sw=1.6))
    return f


def aula40():
    f = cuarto("#fff4dc", "#d9a56b", "#a8703c", y=68)
    for bx, by, cor in ((20, 14, "#e2574c"), (38, 18, "#3fa3e8"), (126, 14, "#57b38a"), (144, 18, "#f472b6")):
        f += [ruta(f"M{bx} {by+7} L{bx} {by+20}", s="#9ca3af", sw=1.0), elipse(bx, by, 5.5, 6.8, f=cor, s=LIÑA, sw=1.2)]
    return f


def conto_040_s4_1():
    f = aula40() + caixa_recordos(138, 94, 28, 17, aberta=True)
    # cartolina branca coa pegada da man azul + prato de pintura azul
    f += [rrect(52, 62, 54, 30, 2, f=BRANCO, s=LIÑA, sw=1.6)] + pegada_man(81, 79, 1.32, "#2f6fc4")
    f += [elipse(58, 86, 7.5, 2.8, f="#2f6fc4", s=LIÑA, sw=1.2)]
    f += nb(UXIA, 32, 95, 50, pose="de_pe", mira=(1, .3), boca="aberta", ollos="risa", man_d=(58, 76), man_e=(16, 80), braco=1.38)
    f += mh((58, 76), "#2f6fc4", 3.5)
    f += adulta(CARME, 122, 95, 88, ((104, 62), (96, 68)), ((140, 62), (134, 72)), mira=(-1, .3), boca="sorriso", ollos="risa")
    return f


def conto_040_s4_2():
    f = aula40() + lua_icona(148, 93, 24, ollos="abertos", cabeza=-8)
    # cartolina despexada no medio coa man azul e a pegada do pé azul 100% visibles!
    f += [rrect(54, 67, 50, 27, 2, f=BRANCO, s=LIÑA, sw=1.6)] + pegada_man(68, 82, .95, "#2f6fc4") + pegada_pe(90, 81, 1.12, "#2f6fc4")
    # Uxía en cadeira baixa co pé estendido recibindo cóxegas do pincel azul
    f += cadeira_madeira(28, 95, 25, 36)
    f += nb(UXIA, 28, 82, 48, pe=None, pe_e=(18, 90), pe_d=(50, 74), man_e=(12, 70), man_d=(44, 68), mira=(1, .3), boca="aberta", ollos="risa")
    f += adulta(CARME, 122, 95, 86, ((98, 56), (72, 68)), ((138, 64), (132, 74)),
                cadeira=(122, 76), sin_pernas=True, mira=(-1, .3), boca="sorriso", ollos="risa")
    f += xeonllos(122, 76, falda=CARME["falda"], chan=95, w=13)
    # pincel gordo azul tocando a planta do pé de Uxía
    f += [ruta("M72 68 L53 74", s="#b9773f", sw=2.6), elipse(52, 74, 2.8, 2.0, f="#2f6fc4", s=LIÑA, sw=1.0)]
    f += golpes(49, 64, 7, "#e2a03c", 3, -145, -45)
    return f


def conto_040_s4_3():
    f = cuarto("#fff4dc", "#d9a56b", "#a8703c", y=68) + porta_aula(136, 70, 32, 60, "#5f8c7b")
    f += adulta(NAI40, 128, 95, 88, ((110, 58), (104, 66)), ((146, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    f += adulta(CARME, 26, 95, 86, ((10, 60), (14, 70)), ((44, 56), (50, 46)),
                cadeira=(26, 74), sin_pernas=True, mira=(1, .2), boca="sorriso")
    f += xeonllos(26, 74, falda=CARME["falda"], chan=95, w=13)
    f += man_aberta(51, 44, .24, CARME["pel"]) + liñas("M58 40 q4 4 3 9", "#6b4bb0", 1.6)
    # caixa pechada no chan e Uxía de pé ao lado moi seria mirándoa
    f += caixa_recordos(54, 95, 24, 15, aberta=False)
    f += nb(UXIA, 86, 95, 50, pose="de_pe", mira=(-1, .5), boca="pucheiro", ollos="preocupado", man_e=(70, 78), man_d=(102, 78))
    return f


def conto_040_s4_4():
    f = aula40() + caixa_recordos(24, 95, 26, 16, aberta=False)
    # aperta de grupo: as tres caras 100% despexadas e sorrindo!
    f += xeonllos(58, 78, falda=CARME["falda"], chan=95, w=14) + xeonllos(112, 78, falda=NAI40["falda"], chan=95, w=14)
    f += adulta(CARME, 58, 95, 86, ((42, 64), (48, 74)), ((74, 60), (80, 70)),
                cadeira=(58, 78), sin_pernas=True, mira=(1, .2), boca="aberta", ollos="risa")
    f += adulta(NAI40, 112, 95, 86, ((96, 60), (90, 70)), ((128, 64), (122, 74)),
                cadeira=(112, 78), sin_pernas=True, mira=(-1, .2), boca="aberta", ollos="risa")
    f += nb(UXIA, 85, 95, 50, pose="de_pe", mira=(0, -.1), boca="aberta", ollos="risa", man_e=(68, 72), man_d=(102, 72), braco=1.3)
    f += golpes(85, 28, 12, "#e2a03c", 4, -150, -30)
    return f


def conto_040_s4_5():
    f = aula40()
    # Carme axeonllada co mandilón lila marcado cunha man azul ben grande!
    f += xeonllos(58, 78, falda=CARME["falda"], chan=95, w=14)
    f += adulta(CARME, 58, 95, 88, ((40, 62), (46, 72)), ((74, 62), (72, 74)),
                cadeira=(58, 78), sin_pernas=True, mira=(1, .2), boca="sorriso", ollos="risa")
    f += pegada_man(57, 73, 1.15, "#2f6fc4")
    # Uxía abrazando a Carme coa man aínda azul (sen tapar a cara de Carme!)
    f += nb(UXIA, 84, 95, 50, pose="de_pe", mira=(-1, -.2), boca="aberta", ollos="risa", man_e=(66, 62), man_d=(100, 72), braco=1.35)
    f += mh((66, 62), "#2f6fc4", 3.5)
    # mamá á dereita levándose as mans á cabeza rindo
    f += adulta(NAI40, 130, 95, 88, ((110, 48), (113, 35)), ((150, 48), (147, 35)),
                mira=(-1, .1), boca="aberta", ollos="risa")
    f += mh((113, 35), NAI40["pel"], 3.8) + mh((147, 35), NAI40["pel"], 3.8)
    f += golpes(130, 20, 11, "#e2a03c", 4, -150, -30)
    return f


_NOTAS = {
    "036_s4": ("Noela toca as pompas pequenas e papá sopla unha enorme.", "Noela sinala a pompa grande sen tocala.",
               "Noela e papá miran a pompa subindo.", "A pompa pequena no ceo por riba da árbore.",
               "A pompa grande pousada no zapato marrón de papá."),
    "037_s1": ("A ola molla os pés de Aroa.", "Os dediños de Aroa móvense na escuma.",
               "Aroa xa ergue os pés ao ver a ola de lonxe.", "Aroa chama a ola co mar en calma.",
               "A ola grande molla o cu de mamá."),
    "038_s2": ("Pedro tenta abrazar o peixe detrás do cristal.", "O peixe amarelo coa boca redonda aberta.",
               "Pedro e o peixe fan boca de peixe á vez.", "O peixe marcha con mamá e volve con Pedro.",
               "Pedro fai blub ao pato de goma no baño."),
    "039_s3": ("A avoa abanica a Sira e voa o flequillo.", "Sira abanica a avoa co abanico vermello.",
               "Sira abanícase a si mesma na sombra.", "Sira fai vento co sombreiro de palla.",
               "O único pelo do avó ponse de pé."),
    "040_s4": ("Uxía deixa a pegada da man azul na cartolina.", "Carme pinta o pé de Uxía e queda a pegada.",
               "Uxía queda moi seria ao dicir adeus.", "Aperta de grupo de Carme, mamá e Uxía.",
               "Uxía deixa a man azul no mandilón de Carme."),
}
ESCENAS = {f"conto_{c}_{i}": (globals()[f"conto_{c}_{i}"], n) for c, notas in _NOTAS.items() for i, n in enumerate(notas, 1)}
