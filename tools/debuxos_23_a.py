#!/usr/bin/env python3
"""Láminas dos contos 041 a 047 (de 2 a 3 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import sentada_chan, cabeza_de, tubiño, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh, xeonllos, xanela
from debuxos_02_e import sol_grande, gota_auga


# ------------------------------------------------------------ axudas comúns
def cr(asp, x, chan_y, alto=50, **kw):
    """Criatura de 2 a 3 anos con cabeza grande e estilo aprobado."""
    return persoa(x, chan_y, alto, **dict(asp, **kw))


def cr_sentada(asp, x, chan_y, alto=50, **kw):
    e = alto / 92.0
    kw.setdefault("pe_e", (x - 16 * e, chan_y - 2))
    kw.setdefault("pe_d", (x + 16 * e, chan_y - 2))
    return persoa(x, chan_y, alto, cadeira=(x, chan_y - 8 * e), **dict(asp, **kw))


def peixe_tag(x, y, t=1.0, cor="#ee8a2b"):
    f = [elipse(-1, 0, 5.2, 3.2, f=cor, s=LIÑA, sw=1.1),
         poli([(3.5, 0), (7.2, -3), (7.2, 3)], f=cor, s=LIÑA, sw=1.0),
         elipse(-3.5, -.6, .8, .9, f=NEGRO)]
    return poner(f, e=t, dx=x, dy=y)


def vaca_tag(x, y, t=1.0):
    f = [elipse(0, 0, 5.2, 4.4, f=BRANCO, s=LIÑA, sw=1.1),
         elipse(-2.8, -1.6, 1.8, 1.4, f="#1f1a1a"), elipse(2.6, -.8, 1.5, 1.5, f="#1f1a1a"),
         elipse(0, 2.0, 3.2, 1.8, f="#f9a8d4", s=LIÑA, sw=.9),
         elipse(-1.8, -1.2, .7, .7, f=NEGRO), elipse(1.8, -1.2, .7, .7, f=NEGRO)]
    return poner(f, e=t, dx=x, dy=y)


def mochila(x, y, cor="#3f9a5e", debuxo="peixe", t=1.0):
    f = [rrect(-9, -11, 18, 21, 5, f=cor, s=LIÑA, sw=1.6),
         rrect(-6.5, -5, 13, 9, 2.5, f="#f7f3e3", s=LIÑA, sw=1.2)]
    if debuxo == "peixe":
        f += peixe_tag(0, -.5, .72)
    elif debuxo == "vaca":
        f += vaca_tag(0, -.5, .75)
    return poner(f, e=t, dx=x, dy=y)


def bloque(x, y, w=11, h=11, cor="#e2574c"):
    return [rrect(x - w / 2, y - h / 2, w, h, 2, f=cor, s=LIÑA, sw=1.4),
            ruta(f"M{x-w/2+2} {y-h/2+2.5} L{x+w/2-2} {y-h/2+2.5}", s="#ffffff66", sw=1.4)]


def cera(x, y, cor="#2f6fc4", xiro=0, t=1.0):
    f = [rrect(-2.2, -7, 4.4, 14, 1, f=cor, s=LIÑA, sw=1.1),
         poli([(-2.2, -7), (2.2, -7), (0, -11.5)], f=cor, s=LIÑA, sw=1.1),
         ruta("M-2.2 -1 L2.2 -1 M-2.2 3 L2.2 3", s="#ffffffaa", sw=1.0)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def coche(x, y, cor="#e2574c", t=1.0):
    f = [rrect(-10, -4, 20, 8, 3, f=cor, s=LIÑA, sw=1.4),
         ruta("M-6 -4 L-3 -9 L4 -9 L7 -4 Z", f=cor, s=LIÑA, sw=1.3),
         rrect(-3, -8, 6, 3.5, 1, f="#bfeaff"),
         elipse(-6, 4.2, 2.8, 2.8, f="#374151", s=LIÑA, sw=1.1),
         elipse(6, 4.2, 2.8, 2.8, f="#374151", s=LIÑA, sw=1.1)]
    return poner(f, e=t, dx=x, dy=y)


def libro_p(x, y, w=20, h=6, cor="#3fa3e8"):
    return [rrect(x - w / 2, y - h / 2, w, h, 1.5, f=cor, s=LIÑA, sw=1.3),
            ruta(f"M{x-w/2+2} {y} L{x+w/2-2} {y}", s="#f7f3e3", sw=1.6)]


def ra_verde(x, y, t=1.0, saltando=False):
    f = [elipse(0, 0, 8.5, 6, f="#4fb358", s=LIÑA, sw=1.4),
         elipse(-4, -5.5, 2.6, 2.6, f="#4fb358", s=LIÑA, sw=1.2), elipse(4, -5.5, 2.6, 2.6, f="#4fb358", s=LIÑA, sw=1.2),
         elipse(-4, -5.5, 1.1, 1.3, f=NEGRO), elipse(4, -5.5, 1.1, 1.3, f=NEGRO),
         ruta("M-4 1 Q0 3 4 1", s=LIÑA, sw=1.2)]
    if saltando:
        f += [ruta("M-6 3 Q-14 8 -10 12 M6 3 Q14 8 10 12", s="#3a8a43", sw=3.0)]
    else:
        f += [elipse(-7.5, 4, 3.6, 2.2, f="#4fb358", s=LIÑA, sw=1.2), elipse(7.5, 4, 3.6, 2.2, f="#4fb358", s=LIÑA, sw=1.2)]
    return poner(f, e=t, dx=x, dy=y)


def molinillo(x, y, t=1.0, xiro=0, rapido=False):
    f = [ruta("M0 0 L0 26", s="#b9773f", sw=2.6)]
    palas = []
    for k, cor in enumerate(("#e2574c", "#ffd23f", "#3fa3e8", "#57b38a")):
        ang = k * 90 + xiro
        pala = [poli([(0, 0), (11, -3), (7, -11)], f=cor, s=LIÑA, sw=1.2)]
        palas += xiro_formas(pala, ang, 0, 0)
    palas.append(elipse(0, 0, 2.5, 2.5, f=BRANCO, s=LIÑA, sw=1.1))
    if rapido:
        palas += [ruta("M-14 -4 Q-15 8 -8 12 M14 4 Q15 -8 8 -12", s="#6b4bb0", sw=1.7)]
    return poner(f + palas, e=t, dx=x, dy=y)


def cono(x, chan_y=90, t=1.0):
    f = [rrect(-9, -3, 18, 4, 1.5, f="#ee8a2b", s=LIÑA, sw=1.3),
         poli([(-6.5, -2), (6.5, -2), (2, -20), (-2, -20)], f="#ee8a2b", s=LIÑA, sw=1.4),
         ruta("M-4.6 -8 L4.6 -8 M-3.2 -14 L3.2 -14", s=BRANCO, sw=2.2)]
    return poner(f, e=t, dx=x, dy=chan_y)


def bigote(cx, cy, e, cor="#3b2414"):
    return [ruta(f"M{cx-6*e} {cy+4.5*e} Q{cx-2*e} {cy+2*e} {cx} {cy+4.2*e} Q{cx+2*e} {cy+2*e} {cx+6*e} {cy+4.5*e}", s=cor, sw=2.4)]


# ============================================================ 041 · Xiana
XIANA = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#6b3f1c", roupa="#f472b6", pantalon="#4b5563", zapatos="#7a4a24")
ROI41 = dict(pel="#e9ad84", pelo="curto", cor_pelo="#1f1a1a", roupa="#fff3e0", peto="#2f6fc4", pantalon="#2f6fc4", zapatos="#3b2a20")
MESTRE41 = dict(tipo="adulta", pel="#f0b88e", pelo="curto", cor_pelo="#c2531f", roupa="#3f9a5e", pantalon="#4b5563", zapatos="#3b2a20")


def percheiro_4(y=38, tags=("estrela", "corazon", "sol", None)):
    """Catro perchas iguais en fila coas súas etiquetas."""
    f = [rrect(22, y - 4, 118, 8, 2, f="#c99a68", s=LIÑA, sw=1.6)]
    for i, tag in enumerate(tags):
        px = 38 + i * 28
        f += [elipse(px, y + 7, 3.2, 3.2, f="#6b4423", s=LIÑA, sw=1.2)]
        f += [rrect(px - 9, y - 24, 18, 18, 2.5, f="#fff8dc", s=LIÑA, sw=1.4)]
        if tag == "estrela":
            f += estrela(px, y - 15, 5.2, "#ffd23f")
        elif tag == "corazon":
            f += [ruta(f"M{px} {y-11} C{px-6} {y-15} {px-5} {y-21} {px} {y-17} C{px+5} {y-21} {px+6} {y-15} {px} {y-11} Z", f="#e2574c", s=LIÑA, sw=1.0)]
        elif tag == "sol":
            f += [elipse(px, y - 15, 4.2, 4.2, f="#ffd23f", s="#e29a1e", sw=1.2)]
        elif tag == "peixe":
            f += peixe_tag(px, y - 15, .82)
    return f


def conto_041_s1_1():
    f = cuarto("#fdeecb", "#d9a56b", "#a8703c", y=68) + percheiro_4(42, ("estrela", "corazon", "sol", None))
    f += cr(XIANA, 52, 95, 52, man_d=(68, 72), man_e=(36, 76), mira=(.8, -.6), boca="o", ollos="grandes")
    f += mochila(72, 76, "#3f9a5e", "peixe", .88) + mh((68, 72), XIANA["pel"], 3.0)
    return f


def conto_041_s1_2():
    f = cuarto("#fdeecb", "#d9a56b", "#a8703c", y=68) + percheiro_4(42, ("estrela", "corazon", "sol", None))
    # abrigo vermello na percha de Roi
    f += [ruta("M57 49 L75 49 L78 72 L54 72 Z", f="#d8342c", s=LIÑA, sw=1.5), ruta("M66 49 L66 72", s=LIÑA, sw=1.1)]
    f += cr(XIANA, 42, 95, 52, man_d=(58, 66), man_e=(26, 78), mira=(1, -.3), boca="triste", ollos="preocupado")
    f += mochila(62, 78, "#3f9a5e", "peixe", .85) + liñas("M62 63 L62 68", "#6b4bb0", 1.8)
    f += cr(ROI41, 122, 95, 50, man_e=(98, 62), man_d=(138, 78), mira=(-1, -.2), boca="recta")
    f += dedo((98, 62), (79, 60), ROI41["pel"], 2.4) + mh((98, 62), ROI41["pel"], 3.0)
    return f


def conto_041_s1_3():
    f = cuarto("#fdeecb", "#d9a56b", "#a8703c", y=68) + percheiro_4(42, ("estrela", "corazon", "sol", None))
    f += [rrect(112, 82, 34, 6, 2, f="#b9773f", s=LIÑA, sw=1.4), rrect(115, 88, 4, 8, 1, f="#b9773f"), rrect(139, 88, 4, 8, 1, f="#b9773f")]
    f += lua_icona(128, 96, 24, ollos="abertos", cabeza=-8)
    # Xiana sinalando o sol e comparando co peixe da mochila, meixelas inchadas
    f += cr(XIANA, 66, 95, 52, man_d=(88, 34), man_e=(50, 74), mira=(.8, -.8), boca="recta")
    f += [elipse(58, 70, 3.6, 2.8, f="#f472b6bb"), elipse(74, 70, 3.6, 2.8, f="#f472b6bb")]
    f += dedo((88, 34), (92, 29), XIANA["pel"], 2.3) + mh((88, 34), XIANA["pel"], 3.0)
    f += mochila(44, 78, "#3f9a5e", "peixe", .88) + mh((50, 74), XIANA["pel"], 3.0)
    return f


def conto_041_s1_4():
    f = cuarto("#fdeecb", "#d9a56b", "#a8703c", y=68) + lua_icona(132, 93, 28, ollos="abertos", cabeza=-8)
    f += cr_sentada(XIANA, 46, 94, 54, man_d=(68, 74), man_e=(28, 78), mira=(1, .3), boca="o", ollos="grandes")
    # os dous peixes laranxas iguais, lado a lado!
    f += mochila(94, 78, "#3f9a5e", "peixe", 1.15)
    f += [rrect(62, 63, 20, 20, 2.5, f="#fff8dc", s=LIÑA, sw=1.5)] + peixe_tag(72, 73, 1.0)
    f += golpes(83, 55, 9, "#e2a03c", 4, -150, -30)
    return f


def conto_041_s1_5():
    f = cuarto("#fdeecb", "#d9a56b", "#a8703c", y=68) + percheiro_4(42, ("estrela", "corazon", "sol", "peixe"))
    f += [ruta("M29 49 L47 49 L49 69 L27 69 Z", f="#3fa3e8", s=LIÑA, sw=1.4),
          ruta("M57 49 L75 49 L77 69 L55 69 Z", f="#d8342c", s=LIÑA, sw=1.4),
          ruta("M85 49 L103 49 L105 69 L83 69 Z", f="#ffd23f", s=LIÑA, sw=1.4)]
    f += mochila(122, 62, "#3f9a5e", "peixe", .88)
    f += cr(XIANA, 122, 96, 52, man_e=(106, 70), man_d=(138, 70), mira=(0, -.8), boca="aberta", ollos="risa")
    f += golpes(122, 16, 10, "#e2a03c", 4, -150, -30)
    return f


def conto_041_s1_6():
    f = cuarto("#fdeecb", "#d9a56b", "#a8703c", y=68)
    # mestre alto de costas/tres cuartos co cartel da vaca pegado no culete!
    f += adulta(MESTRE41, 108, 95, 92, ((88, 60), (80, 68)), ((128, 60), (132, 72)), mira=(-1, .2), boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(108, 95, 92)
    f += franxa(cx, cy, e, "#c2531f")
    # vaca 1 na mochila da man, vaca 2 pegada no pantalón
    f += mochila(76, 78, "#2f6fc4", "vaca", .88) + mh((80, 68), MESTRE41["pel"], 3.6)
    f += [rrect(99, 64, 18, 18, 2.5, f="#fff8dc", s=LIÑA, sw=1.5)] + vaca_tag(108, 73, .9)
    f += cr(XIANA, 42, 95, 52, man_d=(62, 68), man_e=(24, 78), mira=(1, -.1), boca="aberta", ollos="risa")
    f += mh((62, 68), XIANA["pel"], 3.0) + dedo((62, 68), (72, 69), XIANA["pel"], 2.3)
    return f


# ============================================================ 042 · Antón
ANTON42 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#f2c94c", roupa="#ffd23f", pantalon="#3c5a80", zapatos="#7a4a24")
NELA42 = dict(pel="#e9ad84", pelo="trenzas", cor_pelo="#1f1a1a", roupa="#3f9a5e", vestido=True, zapatos="#5a3a2a", lazo="#ffd23f")
BRAIS42 = dict(pel="#f7c9a4", pelo="curto", cor_pelo="#6b3f1c", roupa="#d8342c", pantalon="#4b5563", zapatos="#3b2a20", lentes=True)
MESTRA42 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#b9b6b0", roupa="#4a86d0", falda="#4b5563", zapatos="#5a3a2a")


def conto_042_s2_1():
    f = cuarto("#f2f6ff", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#f6d690", "#d49b50")
    f += cr_sentada(ANTON42, 42, 94, 52, man_e=(32, 74), man_d=(52, 74), mira=(1, 0), boca="recta", ollos="enfadado")
    for bx, by, cor in ((34, 86, "#e2574c"), (46, 86, "#3fa3e8"), (40, 78, "#ffd23f"), (28, 79, "#57b38a"), (52, 79, "#9333ea")):
        f += bloque(bx, by, 9, 9, cor)
    f += cr_sentada(NELA42, 98, 94, 50, man_e=(84, 78), man_d=(112, 78), mira=(-1, .1), boca="triste")
    f += cr_sentada(BRAIS42, 134, 94, 50, man_e=(120, 78), man_d=(148, 78), mira=(-1, .1), boca="triste")
    return f


def conto_042_s2_2():
    f = cuarto("#f2f6ff", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#f6d690", "#d49b50")
    # torre baixiña de EXACTAMENTE 2 bloques
    f += bloque(82, 86, 12, 12, "#e2574c") + bloque(82, 74, 12, 12, "#3fa3e8")
    f += cr_sentada(ANTON42, 48, 94, 52, man_e=(38, 74), man_d=(66, 70), mira=(1, .1), boca="o", ollos="preocupado")
    f += bloque(34, 85, 9, 9, "#57b38a") + bloque(46, 85, 9, 9, "#9333ea") + bloque(68, 82, 9, 9, "#ffd23f")
    f += liñas("M68 68 L68 72", "#6b4bb0", 1.8)
    f += cr_sentada(NELA42, 122, 94, 50, man_e=(102, 74), man_d=(136, 78), mira=(-1, .1), boca="sorriso")
    return f


def conto_042_s2_3():
    f = cuarto("#f2f6ff", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#f6d690", "#d49b50")
    f += cadeira_madeira(128, 94, 28, 34) + bloque(128, 89, 10, 10, "#e2574c")
    f += bloque(72, 90, 10, 10, "#3fa3e8") + bloque(88, 91, 10, 10, "#ffd23f") + bloque(100, 88, 10, 10, "#57b38a")
    f += lua_icona(86, 90, 26, ollos="abertos", cabeza=10)
    # Antón enfadado feito unha bola
    f += cr_sentada(ANTON42, 36, 95, 52, man_e=(26, 76), man_d=(46, 76), mira=(0, .5), boca="triste", ollos="enfadado")
    f += golpes(36, 40, 10, "#e2574c", 3, -140, -40)
    return f


def conto_042_s2_4():
    f = cuarto("#f2f6ff", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#f6d690", "#d49b50")
    f += cr_sentada(ANTON42, 78, 94, 52, man_e=(56, 74), man_d=(100, 74), mira=(-.5, 0), boca="sorriso", ollos="abertos")
    f += bloque(54, 72, 10, 10, "#3fa3e8") + bloque(102, 72, 10, 10, "#e2574c")
    f += cr_sentada(NELA42, 34, 94, 50, man_d=(50, 74), man_e=(20, 78), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr_sentada(BRAIS42, 124, 94, 50, man_e=(106, 74), man_d=(140, 78), mira=(-1, 0), boca="aberta", ollos="risa")
    return f


def conto_042_s2_5():
    f = cuarto("#f2f6ff", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#f6d690", "#d49b50")
    # torre moi alta (máis alta ca Antón sentado!)
    cores = ("#e2574c", "#3fa3e8", "#ffd23f", "#57b38a", "#9333ea", "#ee8a2b")
    for i, cor in enumerate(cores):
        f += bloque(80, 88 - i * 11, 13, 11, cor)
    f += cr_sentada(ANTON42, 34, 94, 48, mira=(1, -.6), boca="aberta", ollos="risa", man_d=(52, 72))
    f += cr_sentada(NELA42, 104, 94, 50, mira=(-1, -.8), boca="sorriso", man_e=(84, 34), man_d=(116, 76))
    f += bloque(80, 22, 11, 11, "#f472b6") + mh((84, 34), NELA42["pel"], 3.0)
    f += cr_sentada(BRAIS42, 136, 94, 50, mira=(-1, -.4), boca="sorriso", man_e=(122, 76))
    f += bloque(121, 76, 9, 9, "#3fa3e8")
    return f


def conto_042_s2_6():
    f = cuarto("#f2f6ff", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#f6d690", "#d49b50")
    f += adulta(MESTRA42, 82, 95, 90, ((64, 64), (66, 76)), ((100, 64), (98, 76)),
                **sentada_chan(82, 95, 90, mira=(0, -1.1), boca="o", ollos="grandes"))
    # bloque amarelo en equilibrio na cabeza da mestra!
    cx, cy, e = cabeza_de(82, 95, 90, **sentada_chan(82, 95, 90))
    f += bloque(cx, cy - 17 * e, 12, 11, "#ffd23f") + golpes(cx, cy - 22 * e, 8, "#e2a03c", 4, -155, -25)
    f += cr_sentada(ANTON42, 26, 95, 48, mira=(1, -.8), boca="aberta", ollos="risa", man_d=(44, 68))
    f += cr_sentada(NELA42, 132, 95, 48, mira=(-1, -.8), boca="aberta", ollos="risa", man_e=(114, 68))
    f += lua_icona(148, 94, 24, ollos="abertos", cabeza=-12)
    return f


# ============================================================ 043 · Martiño
MARTINO43 = dict(pel="#f4c49c", pelo="punta", cor_pelo="#1f1a1a", roupa="#2f4a9a", pantalon="#2f4a9a", zapatos="#3b2a20", raias="#60a5fa")
IRMA43 = dict(tipo="maior", pel="#f4c49c", pelo="cola", cor_pelo="#1f1a1a", roupa="#9333ea", pantalon="#4b5563", zapatos="#5a3a2a")
PAI43 = dict(tipo="adulta", pel="#f0b88e", pelo="curto", cor_pelo="#3b2214", roupa="#2f6fc4", pantalon="#2f6fc4", zapatos="#3b2a20")


def bandexa_mad(x, chan_y=92, w=58, h=11):
    return [rrect(x - w / 2, chan_y - h, w, h, 2, f="#d4a36a", s=LIÑA, sw=1.6),
            rrect(x - w / 2 + 3, chan_y - h + 2, w - 6, h - 4, 1, f="#b9864c")]


def conto_043_s3_1():
    f = cuarto("#fff1e0", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#93c5fd", "#4a86d0")
    # montón grande cunha cera AZUL ben visible e ningún coche vermello
    f += libro_p(86, 86, 22, 6, "#57b38a") + coche(98, 84, "#ffd23f", .9) + bloque(76, 84, 10, 10, "#ee8a2b")
    f += cera(68, 88, "#2f6fc4", -55, 1.15) + cera(92, 91, "#e2574c", 70, .95)
    f += cr_sentada(MARTINO43, 38, 95, 50, mira=(1, .5), boca="triste", ollos="preocupado", man_d=(56, 78))
    f += persoa(132, 95, 66, **dict(IRMA43, mira=(-1, .3), boca="sorriso"))
    return f


def conto_043_s3_2():
    f = cuarto("#fff1e0", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#93c5fd", "#4a86d0")
    f += bandexa_mad(126, 94, 42, 9)
    f += cr_sentada(MARTINO43, 46, 95, 50, mira=(0, -.3), boca="aberta", ollos="enfadado", man_e=(30, 68), man_d=(62, 68))
    # 3 ceras voando polo aire
    f += cera(56, 48, "#2f6fc4", -28, 1.1) + cera(74, 42, "#e2574c", 35, 1.1) + cera(86, 54, "#ffd23f", -14, 1.1)
    f += golpes(70, 48, 14, "#6b4bb0", 4, -150, -30)
    f += persoa(128, 95, 66, **dict(IRMA43, mira=(-.4, .6), man_e=(114, 78), boca="recta"))
    f += dedo((114, 78), (118, 84), IRMA43["pel"], 2.3)
    return f


def conto_043_s3_3():
    f = cuarto("#fff1e0", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#93c5fd", "#4a86d0")
    # caixa baleira boca abaixo + montón enorme
    f += [rrect(44, 66, 34, 24, 2, f="#c89a62", s=LIÑA, sw=1.6), rrect(48, 70, 26, 16, 1, f="#8a6238")]
    f += libro_p(84, 88, 22, 6, "#57b38a") + bloque(76, 82, 10, 10, "#e2574c") + bloque(92, 82, 10, 10, "#ffd23f") + coche(98, 90, "#3fa3e8", .9)
    f += cr_sentada(MARTINO43, 28, 95, 48, mira=(1, .3), boca="recta", ollos="pechados", man_e=(16, 78), man_d=(40, 78))
    f += persoa(132, 95, 66, **dict(IRMA43, mira=(-1, .2), boca="recta", man_e=(122, 66), man_d=(140, 66)))
    return f


def conto_043_s3_4():
    f = cuarto("#fff1e0", "#d4a878", "#9e7244", y=68) + lua_icona(140, 94, 26, ollos="abertos", cabeza=-8)
    # bote amarelo con ceras + EXACTAMENTE 3 libros apilados
    f += [rrect(58, 72, 18, 22, 3, f="#ffd23f", s=LIÑA, sw=1.5)] + cera(63, 66, "#2f6fc4", -8) + cera(67, 65, "#e2574c", 4) + cera(71, 67, "#57b38a", 12)
    f += libro_p(98, 90, 24, 6, "#e2574c") + libro_p(98, 84, 22, 6, "#3fa3e8") + libro_p(98, 78, 20, 6, "#57b38a")
    f += cr_sentada(MARTINO43, 34, 95, 50, mira=(1, .2), boca="sorriso", man_d=(56, 68))
    f += cera(56, 66, "#9333ea", -18, 1.0)
    f += persoa(120, 95, 66, **dict(IRMA43, mira=(-1, .3), boca="sorriso", man_e=(106, 70)))
    return f


def conto_043_s3_5():
    f = cuarto("#fff1e0", "#d4a878", "#9e7244", y=68) + lua_icona(144, 94, 26, ollos="abertos", cabeza=-8)
    # bandexa con 3 coches en fila: verde, amarelo e VERMELLO
    f += bandexa_mad(86, 94, 72, 11)
    f += coche(64, 81, "#3f9a5e", .92) + coche(86, 81, "#ffd23f", .92) + coche(108, 72, "#d8342c", 1.0)
    f += golpes(108, 61, 8, "#e2a03c", 4, -150, -30)
    f += cr_sentada(MARTINO43, 30, 95, 50, mira=(1, -.1), boca="aberta", ollos="grandes", man_d=(50, 74))
    return f


def conto_043_s3_6():
    f = cuarto("#fff1e0", "#d4a878", "#9e7244", y=68)
    # bandexa xigante con cousas AZUIS: papá de azul, cunca azul e calcetín azul!
    f += bandexa_mad(102, 95, 86, 12)
    f += adulta(PAI43, 102, 94, 88, ((84, 62), (86, 74)), ((120, 62), (118, 74)),
                **sentada_chan(102, 94, 88, mira=(-1, .2), boca="aberta", ollos="risa"))
    f += [rrect(64, 76, 10, 12, 2, f="#2f6fc4", s=LIÑA, sw=1.4), ruta("M74 79 Q79 79 79 83 Q79 86 74 86", s="#2f6fc4", sw=2.0)]
    f += calcetin(136, 82, .92, "#2f6fc4", "#93c5fd")
    f += cr_sentada(MARTINO43, 32, 95, 50, mira=(1, -.1), boca="aberta", ollos="risa", man_d=(52, 70))
    f += dedo((52, 70), (62, 72), MARTINO43["pel"], 2.3) + mh((52, 70), MARTINO43["pel"], 3.0)
    return f


# ============================================================ 044 · Tomé
TOME44 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#ee8a2b", pantalon="#4b5563", zapatos="#3b2a20")
NOA44 = dict(pel="#f4c49c", pelo="monos", cor_pelo="#f2c94c", roupa="#fff3e0", peto="#3c6fb0", pantalon="#3c6fb0", zapatos="#7a4a24")
MESTRA44 = dict(tipo="adulta", pel="#f3c29c", pelo="rizos", cor_pelo="#c2531f", roupa="#f7f3e3", falda="#4b5563", zapatos="#5a3a2a")


def mural_fotos(oco=True):
    f = [rrect(36, 10, 96, 38, 3, f="#fde68a", s="#b9773f", sw=1.8)]
    cores = ("#f472b6", "#3fa3e8", "#57b38a")
    for i, cor in enumerate(cores):
        fx = 54 + i * 24
        f += [elipse(fx, 29, 9.5, 9.5, f=BRANCO, s=LIÑA, sw=1.3), elipse(fx, 31, 6, 4.5, f=cor), elipse(fx, 26, 4.5, 4.5, f="#f6c39a", s=LIÑA, sw=1.0)]
    if oco:
        f += [elipse(118, 29, 9.5, 9.5, f="#fffbeb", s="#9ca3af", sw=1.6)]
    else:
        f += [elipse(118, 29, 9.5, 9.5, f=BRANCO, s="#ee8a2b", sw=1.8), elipse(118, 31, 6, 4.5, f="#ee8a2b"), elipse(118, 26, 4.5, 4.5, f="#f6c39a", s=LIÑA, sw=1.0)]
    return f


def conto_044_s4_1():
    f = cuarto("#eef7f2", "#d4a878", "#9e7244", y=68) + porta_aula(136, 70, 28, 56, "#7fb7a6")
    f += alfombra(58, 90, 50, 10, "#9ec7e8", "#5f8fbf")
    f += cr_sentada(NOA44, 72, 92, 48, mira=(1, .1), boca="sorriso", man_e=(58, 76), man_d=(84, 76))
    f += cr_sentada(dict(pel="#e9ad84", pelo="curto", cor_pelo="#6b3f1c", roupa="#3f9a5e", pantalon="#4b5563", zapatos="#3b2a20"), 34, 92, 48, mira=(1, .1), boca="sorriso")
    # Tomé lonxe xunto á porta, moi serio abrazando a mochila azul
    f += cr_sentada(TOME44, 130, 95, 48, mira=(-1, .2), boca="triste", ollos="preocupado", man_e=(122, 78), man_d=(138, 78))
    f += mochila(130, 80, "#2f6fc4", None, .78)
    return f


def conto_044_s4_2():
    f = cuarto("#eef7f2", "#d4a878", "#9e7244", y=68) + porta_aula(138, 70, 26, 56, "#7fb7a6")
    f += lua_icona(86, 93, 28, ollos="abertos", cabeza=-8)
    f += cr_sentada(NOA44, 42, 94, 52, mira=(1, .1), boca="sorriso", man_d=(66, 72), man_e=(26, 78))
    f += man_aberta(68, 72, .24, NOA44["pel"])
    f += cr_sentada(TOME44, 128, 95, 50, mira=(-.4, .9), boca="recta", ollos="preocupado", man_e=(120, 78), man_d=(136, 78))
    return f


def conto_044_s4_3():
    f = cuarto("#eef7f2", "#d4a878", "#9e7244", y=68) + mural_fotos(oco=True)
    f += cr(NOA44, 88, 95, 52, mira=(.8, -.8), boca="o", ollos="grandes", man_d=(110, 42), man_e=(72, 74))
    f += dedo((110, 42), (114, 36), NOA44["pel"], 2.3) + mh((110, 42), NOA44["pel"], 3.0)
    f += cr_sentada(TOME44, 34, 95, 48, mira=(1, .1), boca="recta")
    return f


def conto_044_s4_4():
    f = cuarto("#eef7f2", "#d4a878", "#9e7244", y=68) + mural_fotos(oco=False)
    f += lua_icona(24, 94, 28, ollos="abertos", cabeza=8)
    f += cr(NOA44, 96, 95, 52, mira=(.6, -.9), boca="sorriso", ollos="risa", man_d=(112, 42), man_e=(80, 74))
    f += cr(TOME44, 134, 95, 52, mira=(-.6, -.9), boca="sorriso", ollos="abertos", man_e=(122, 42), man_d=(148, 74))
    f += golpes(118, 16, 8, "#e2a03c", 4, -150, -30)
    return f


def conto_044_s4_5():
    f = cuarto("#eef7f2", "#d4a878", "#9e7244", y=68) + mural_fotos(oco=False)
    f += alfombra(118, 90, 42, 10, "#9ec7e8", "#5f8fbf")
    f += cr_sentada(dict(pel="#e9ad84", pelo="curto", cor_pelo="#6b3f1c", roupa="#3f9a5e", pantalon="#4b5563", zapatos="#3b2a20"), 126, 93, 48, mira=(-1, .1), boca="aberta", ollos="risa")
    # Noa e Tomé da man camiñando contentos cara ao corro!
    f += cr(NOA44, 42, 95, 52, mira=(1, 0), boca="aberta", ollos="risa", man_d=(58, 74), man_e=(26, 76))
    f += cr(TOME44, 74, 95, 52, mira=(1, 0), boca="aberta", ollos="risa", man_e=(58, 74), man_d=(90, 76))
    f += mh((58, 74), TOME44["pel"], 3.2)
    return f


def conto_044_s4_6():
    f = cuarto("#eef7f2", "#d4a878", "#9e7244", y=68)
    # mestra cos brazos cheos de botes de pintura levantando un pé con calcetín a raias!
    f += adulta(MESTRA44, 114, 95, 88, ((96, 62), (98, 70)), ((132, 62), (130, 70)),
                cadeira=(114, 80), sin_pernas=True, mira=(-1, .3), boca="aberta", ollos="risa")
    f += [rrect(94, 62, 10, 12, 2, f="#e2574c", s=LIÑA, sw=1.2), rrect(120, 62, 10, 12, 2, f="#3fa3e8", s=LIÑA, sw=1.2)]
    f += tubiño("M122 82 L134 90", MESTRA44["falda"], 11) + [elipse(138, 92, 6.5, 4, f=MESTRA44["zapatos"], s=LIÑA, sw=1.4)]
    f += tubiño("M106 82 L82 68", "#f7f3e3", 8.5) + calcetin(78, 66, .92, "#3f9a5e", "#ffd23f")
    f += cr(TOME44, 58, 95, 52, mira=(1, .2), boca="aberta", ollos="risa", man_d=(76, 68), man_e=(40, 76))
    f += cr_sentada(NOA44, 24, 95, 48, mira=(1, -.1), boca="aberta", ollos="risa")
    return f


# ============================================================ 045 · Iago
IAGO45 = dict(pel="#f6c39a", pelo="punta", cor_pelo="#f2c94c", roupa="#e2574c", raias="#ffffff", pantalon="#3c5a80", zapatos="#3b2a20")
PAI45 = dict(tipo="adulta", pel="#f0b88e", pelo="curto", cor_pelo="#5b3418", roupa="#3f9a5e", pantalon="#4b5563", zapatos="#3b2a20", lentes=True)


def cama_elastica(x=64, y=82, w=76):
    return [elipse(x, y, w / 2, 10, f="#374151", s=LIÑA, sw=1.8),
            elipse(x, y, w / 2 - 5, 7, f="#1f2937"),
            ruta(f"M{x-w/2+4} {y+6} L{x-w/2+4} {y+14} M{x+w/2-4} {y+6} L{x+w/2-4} {y+14}", s=LIÑA, sw=3.2)]


def xardin45():
    return fondo("#cbeeff") + sol_grande(138, 16, 10) + [rrect(0, 62, 160, 38, 0, f="#8cc96c"), ruta("M0 62 L160 62", s="#5d9444", sw=2)]


def conto_045_s1_1():
    f = xardin45() + cama_elastica(60, 84, 76)
    f += cr_sentada(IAGO45, 60, 86, 52, pe_e=(36, 84), pe_d=(84, 84), mira=(0, .1), boca="o", ollos="grandes")
    f += adulta(PAI45, 130, 94, 90, ((112, 58), (104, 66)), ((148, 58), (142, 70)), mira=(-1, .2), boca="sorriso")
    return f


def conto_045_s1_2():
    f = xardin45() + cama_elastica(58, 84, 76) + lua_icona(144, 92, 26, ollos="abertos", cabeza=-8)
    f += cr_sentada(IAGO45, 58, 86, 52, pe_e=(34, 84), pe_d=(82, 84), mira=(0, .2), boca="triste", ollos="enfadado")
    f += golpes(58, 34, 8, "#e2574c", 3, -140, -40)
    f += adulta(PAI45, 122, 94, 90, ((104, 58), (94, 66)), ((140, 58), (136, 70)), mira=(-1, .2), boca="o")
    return f


def conto_045_s1_3():
    f = xardin45() + cama_elastica(48, 84, 64)
    # pedra plana e ra verde saltando coas patas dobradas!
    f += [elipse(114, 88, 16, 6, f="#9ca3af", s=LIÑA, sw=1.5)]
    f += ra_verde(114, 64, 1.15, saltando=True) + liñas("M96 76 Q104 60 112 62", "#6b4bb0", 1.8)
    f += cr_sentada(IAGO45, 48, 84, 50, mira=(1, -.1), boca="o", ollos="grandes")
    f += adulta(PAI45, 140, 92, 88, ((124, 58), (120, 68)), ((154, 60), (150, 72)), mira=(-1, .3), boca="sorriso")
    return f


def conto_045_s1_4():
    f = xardin45() + cama_elastica(56, 84, 72)
    f += cr(IAGO45, 56, 84, 48, pe_e=(42, 82), pe_d=(70, 82), mira=(1, .1), boca="aberta", ollos="grandes", man_e=(38, 72), man_d=(74, 72))
    f += adulta(PAI45, 126, 94, 88, ((108, 66), (104, 80)), ((144, 66), (140, 80)),
                cadeira=(126, 76), pe_e=(106, 92), pe_d=(146, 92), mira=(-1, .1), boca="aberta", ollos="risa")
    return f


def conto_045_s1_5():
    f = xardin45() + cama_elastica(56, 86, 74) + lua_icona(144, 84, 24, pose="salto", ollos="contentos")
    # Iago en pleno salto contentísimo!
    f += cr(IAGO45, 56, 62, 50, mira=(0, -.1), boca="aberta", ollos="risa", man_e=(38, 36), man_d=(74, 36))
    f += liñas("M48 72 L48 79 M64 72 L64 79", "#6b4bb0", 2.0)
    f += adulta(PAI45, 118, 94, 90, ((100, 62), (112, 62)), ((136, 62), (124, 62)), mira=(-1, -.3), boca="aberta", ollos="risa")
    f += palmas(118, 62, PAI45["pel"], .2)
    return f


def conto_045_s1_6():
    f = xardin45() + cama_elastica(38, 86, 56)
    f += cr_sentada(IAGO45, 38, 84, 48, mira=(1, .2), boca="aberta", ollos="risa")
    f += adulta(PAI45, 102, 94, 86, ((86, 74), (88, 90)), ((118, 74), (116, 90)),
                cadeira=(102, 82), pe_e=(80, 92), pe_d=(124, 92), mira=(1, .1), boca="aberta", ollos="grandes")
    f += ra_verde(142, 88, 1.0, saltando=False)
    return f


# ============================================================ 046 · Pío
PIO46 = dict(pel="#e6aa7c", pelo="rizos", cor_pelo="#1f1a1a", roupa="#fff3e0", peto="#ffd23f", pantalon="#ffd23f", zapatos="#5a3a2a")
AVOA46 = dict(tipo="adulta", pel="#e6aa7c", pelo="mono", cor_pelo="#e2dfd8", roupa="#b38ddb", falda="#4b5563", zapatos="#5a3a2a")
PAI46 = dict(tipo="adulta", pel="#e6aa7c", pelo="melena", cor_pelo="#6b3f1c", roupa="#4a86d0", raias="#1f4a8a", pantalon="#4b5563", zapatos="#3b2a20")


def sala46():
    f = cuarto("#fdf6e8", "#d4a878", "#9e7244", y=68)
    # sofá e planta
    f += [rrect(94, 52, 54, 24, 5, f="#57b38a", s=LIÑA, sw=1.6), rrect(90, 64, 62, 16, 3, f="#3f9a5e", s=LIÑA, sw=1.6)]
    f += [rrect(16, 62, 14, 16, 2, f="#c86b3c", s=LIÑA, sw=1.4), elipse(23, 52, 10, 12, f="#4fb358", s=LIÑA, sw=1.5)]
    return f + alfombra(66, 91, 56, 10, "#f2c879", "#c98f55")


def conto_046_s2_1():
    f = sala46() + lua_icona(144, 72, 24, ollos="abertos", cabeza=-10)
    f += adulta(AVOA46, 118, 92, 86, ((102, 62), (104, 72)), ((134, 62), (130, 72)),
                cadeira=(118, 72), pe_e=(106, 90), pe_d=(128, 90), mira=(-1, .2), boca="sorriso")
    f += cr(PIO46, 56, 94, 50, mira=(1, -.1), boca="o", man_d=(74, 68), man_e=(38, 76))
    f += molinillo(78, 52, .95, 18, rapido=True) + mh((74, 68), PIO46["pel"], 3.0)
    return f


def conto_046_s2_2():
    f = sala46()
    f += liñas("M16 42 Q8 54 18 68 M148 48 Q156 60 144 74 M36 22 Q80 12 124 22", "#6b4bb0", 2.0)
    f += adulta(AVOA46, 118, 92, 86, ((102, 62), (104, 72)), ((134, 62), (130, 72)),
                cadeira=(118, 72), pe_e=(106, 90), pe_d=(128, 90), mira=(-1, .2), boca="o")
    f += cr(PIO46, 58, 94, 50, mira=(0, 0), boca="o", ollos="pechados", man_e=(32, 66), man_d=(82, 66))
    f += molinillo(86, 50, .95, 42, rapido=True) + mh((82, 66), PIO46["pel"], 3.0)
    return f


def conto_046_s2_3():
    f = sala46() + liñas("M18 46 Q12 56 20 66 M142 46 Q148 56 140 66", "#6b4bb0", 1.8)
    f += adulta(AVOA46, 118, 92, 86, ((102, 62), (104, 72)), ((134, 62), (130, 72)),
                cadeira=(118, 72), pe_e=(106, 90), pe_d=(128, 90), mira=(-1, .2), boca="sorriso")
    f += cr_sentada(PIO46, 56, 94, 50, mira=(0, .1), boca="o", ollos="pechados")
    f += golpes(56, 36, 9, "#6b4bb0", 4, -150, -30)
    # molinillo caído á vista ao lado de Pío!
    f += molinillo(84, 88, .92, 70, rapido=False)
    return f


def conto_046_s2_4():
    f = sala46() + lua_icona(144, 72, 24, ollos="abertos", cabeza=-10)
    f += adulta(AVOA46, 118, 92, 86, ((102, 62), (104, 72)), ((134, 62), (130, 72)),
                cadeira=(118, 72), pe_e=(106, 90), pe_d=(128, 90), mira=(-1, .2), boca="sorriso")
    f += cr(PIO46, 58, 94, 50, mira=(1, 0), boca="sorriso", ollos="risa", man_d=(76, 68), man_e=(40, 76))
    f += molinillo(80, 52, .95, 10, rapido=False) + mh((76, 68), PIO46["pel"], 3.0)
    return f


def conto_046_s2_5():
    # dúas viñetas: esquerda rápido, dereita amodo
    f = [rrect(0, 0, 80, 100, 0, f="#fdf6e8"), rrect(80, 0, 80, 100, 0, f="#fdf6e8"),
         rrect(0, 72, 160, 28, 0, f="#d4a878")]
    f += cr(PIO46, 28, 94, 48, mira=(1, -.1), boca="o", man_d=(46, 68))
    f += molinillo(56, 50, .92, 15, rapido=True) + golpes(56, 50, 16, "#3fa3e8", 5, -160, 20)
    f += cr(PIO46, 106, 94, 48, mira=(1, -.1), boca="sorriso", man_d=(124, 68))
    f += molinillo(134, 50, .92, 0, rapido=False)
    f += [ruta("M80 0 L80 100", s=LIÑA, sw=2.4)]
    return f


def conto_046_s2_6():
    f = sala46()
    f += adulta(PAI46, 114, 94, 88, ((96, 62), (98, 72)), ((132, 62), (128, 72)),
                cadeira=(114, 74), pe_e=(100, 92), pe_d=(128, 92), mira=(-1, .1), boca="o", ollos="grandes")
    # camisa de cadros + pelo longo de papá completamente de punta!
    f += [ruta(f"M{vx} 52 L{vx} 73", s="#1f4a8a", sw=1.3) for vx in (108, 114, 120)]
    cx, cy, e = cabeza_de(114, 94, 88, cadeira=(114, 74))
    f += [ruta(f"M{cx-11} {cy-10} Q{cx-17} {cy-17} {cx-15} {cy-23} M{cx-6} {cy-12} Q{cx-10} {cy-20} {cx-7} {cy-26} M{cx} {cy-13} Q{cx+2} {cy-21} {cx+1} {cy-27} M{cx+6} {cy-12} Q{cx+10} {cy-20} {cx+8} {cy-26} M{cx+11} {cy-10} Q{cx+17} {cy-17} {cx+15} {cy-23}", s="#6b3f1c", sw=2.2)]
    f += cr(PIO46, 52, 94, 50, mira=(1, -.2), boca="o", man_d=(72, 64))
    f += molinillo(80, 48, .92, 30, rapido=True) + mh((72, 64), PIO46["pel"], 3.0)
    return f


# ============================================================ 047 · Bruno
BRUNO47 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6b3f1c", roupa="#2f6fc4", raias="#ffffff", pantalon="#2f6fc4", zapatos="#3b2a20")
NAI47 = dict(tipo="adulta", pel="#f3c29c", pelo="cola", cor_pelo="#3b2214", roupa="#d8342c", pantalon="#4b5563", zapatos="#3b2a20")
PAI47 = dict(tipo="adulta", pel="#f0b88e", pelo="calvo", cor_pelo="#b9b6b0", roupa="#ffd23f", pantalon="#4b5563", zapatos="#3b2a20")


def parque47():
    return fondo("#cbeeff") + sol_grande(22, 16, 9) + [rrect(0, 62, 160, 38, 0, f="#8cc96c"), ruta("M0 62 L160 62", s="#5d9444", sw=2)]


def conto_047_s3_1():
    f = parque47() + cono(48, 92, 1.0) + cono(84, 92, 1.0)
    f += cr(BRUNO47, 108, 94, 50, mira=(1, 0), boca="aberta", ollos="grandes", man_e=(92, 72), man_d=(124, 72))
    f += liñas("M88 80 L76 80 M88 86 L74 86", "#6b4bb0", 2.0)
    f += adulta(NAI47, 24, 94, 88, ((10, 60), (14, 70)), ((40, 58), (44, 68)), mira=(1, .1), boca="o")
    f += [rrect(40, 58, 9, 13, 1.5, f="#e2574c", s=LIÑA, sw=1.2), rrect(8, 58, 9, 13, 1.5, f="#3f9a5e", s=LIÑA, sw=1.2)]
    return f


def conto_047_s3_2():
    f = parque47() + lua_icona(140, 92, 26, ollos="abertos", cabeza=-8)
    f += adulta(NAI47, 94, 94, 88, ((74, 58), (66, 56)), ((114, 58), (122, 56)), mira=(-1, .2), boca="sorriso")
    f += [rrect(56, 42, 14, 20, 2, f="#e2574c", s=LIÑA, sw=1.6), rrect(118, 42, 14, 20, 2, f="#3f9a5e", s=LIÑA, sw=1.6)]
    f += cr(BRUNO47, 36, 94, 50, mira=(1, -.1), boca="o", ollos="grandes")
    return f


def conto_047_s3_3():
    f = parque47() + cono(118, 92, 1.0)
    f += adulta(NAI47, 132, 92, 86, ((114, 46), (112, 34)), ((148, 60), (144, 72)), mira=(-1, .1), boca="o")
    f += [rrect(105, 18, 13, 19, 2, f="#e2574c", s=LIÑA, sw=1.5)]
    f += cr(BRUNO47, 56, 94, 50, mira=(1, -.1), boca="o", ollos="grandes", man_e=(36, 62), man_d=(76, 62))
    f += liñas("M34 86 L20 86 M36 92 L18 92", "#6b4bb0", 2.0)
    return f


def conto_047_s3_4():
    f = parque47() + cono(112, 92, 1.0)
    f += adulta(NAI47, 132, 92, 86, ((114, 54), (108, 42)), ((148, 60), (144, 72)), mira=(-1, .1), boca="sorriso")
    f += [rrect(101, 26, 13, 19, 2, f="#e2574c", s=LIÑA, sw=1.5)]
    # Bruno quieto coma unha estatua mirando a tarxeta vermella
    f += cr(BRUNO47, 52, 94, 52, pe_e=(40, 94), pe_d=(66, 94), mira=(1, -.2), boca="recta", ollos="grandes")
    return f


def conto_047_s3_5():
    f = parque47() + cono(84, 92, 1.05) + lua_icona(106, 93, 24, pose="de_pe", ollos="abertos")
    f += cr(BRUNO47, 64, 94, 52, mira=(1, 0), boca="aberta", ollos="risa")
    f += adulta(NAI47, 134, 92, 86, ((116, 48), (112, 36)), ((150, 60), (146, 72)), mira=(-1, .1), boca="sorriso")
    f += [rrect(105, 20, 13, 19, 2, f="#e2574c", s=LIÑA, sw=1.5), rrect(136, 66, 9, 9, 1, f="#3f9a5e", s=LIÑA, sw=1.1)]
    return f


def conto_047_s3_6():
    f = parque47()
    # banco do parque + papá calvo con bigote e xersei amarelo con culler de iogur!
    f += [rrect(68, 68, 68, 8, 2, f="#b9773f", s=LIÑA, sw=1.5), rrect(72, 76, 6, 18, 1, f="#8a5a2b"), rrect(126, 76, 6, 18, 1, f="#8a5a2b")]
    f += adulta(PAI47, 102, 94, 88, ((84, 62), (82, 56)), ((120, 62), (116, 72)),
                cadeira=(102, 70), pe_e=(90, 92), pe_d=(114, 92), mira=(-1, .1), boca="aberta", ollos="grandes")
    cx, cy, e = cabeza_de(102, 94, 88, cadeira=(102, 70))
    f += bigote(cx, cy, e)
    # culler de iogur conxelada no aire
    f += [ruta("M82 56 L88 46", s="#8a94a6", sw=2.0), elipse(89, 44, 3.0, 2.2, f=BRANCO, s="#64748b", sw=1.1)]
    f += cr(BRUNO47, 46, 94, 52, mira=(1, -.3), boca="aberta", ollos="risa", man_d=(68, 56))
    f += [rrect(66, 40, 13, 19, 2, f="#e2574c", s=LIÑA, sw=1.5)]
    f += adulta(NAI47, 142, 94, 86, ((126, 60), (132, 50)), ((156, 62), (150, 72)), mira=(-1, .1), boca="aberta", ollos="risa")
    return f


_NOTAS = {
    "041_s1": ("Catro perchas e unha sen etiqueta para Xiana.", "A mochila esvara na percha do abrigo vermello de Roi.",
               "Xiana compara o sol co peixe da súa mochila.", "Os dous peixes laranxas xuntos.",
               "A mochila do peixe na súa percha.", "O mestre leva a vaca pegada no culete."),
    "042_s2": ("Antón abraza todos os bloques e Nela e Brais miran.", "A torre queda baixiña con dous bloques.",
               "Todo ao chan e un bloque debaixo da cadeira.", "Antón reparte un bloque a Nela e outro a Brais.",
               "Torre altísima traballando por quendas.", "A mestra pon o bloque na cabeza."),
    "043_s3": ("Martiño busca o coche vermello no montón.", "Tres ceras voan e a irmá sinala a bandexa.",
               "A caixa baleira boca abaixo e máis montón.", "Ceras no bote e tres libros apilados.",
               "Os tres coches na bandexa co vermello.", "Papá, cunca e calcetín azuis na bandexa."),
    "044_s4": ("Tomé está lonxe e serio xunto á porta.", "Noa tende a man e Tomé mira o chan.",
               "O oco baleiro no mural de fotos.", "Pegan a foto de Tomé no mural.",
               "Tomé e Noa entran da man no corro.", "A mestra chea de botes dálle o pé."),
    "045_s1": ("Iago cae de cu coas pernas tesas.", "Outra vez de cu e morro arrugado.",
               "A ra dobra as patas ao saltar.", "Iago e papá dobran os xeonllos.",
               "Iago salta feliz na cama elástica.", "Papá fai de ra no céspede."),
    "046_s2": ("Pío sopra o molinillo e xira.", "Toda a sala baila arredor de Pío.",
               "Pío mareado co molinillo caído.", "Todo quieto xirando amodo.",
               "Soprar rápido e soprar amodo.", "O pelo longo de papá ponse de punta."),
    "047_s3": ("Bruno pásase do cono correndo.", "Mamá ensina as tarxetas vermella e verde.",
               "Bruno patina coa tarxeta vermella.", "Bruno queda de estatua.",
               "Para xunto ao cono do final.", "Papá coa boca aberta diante da tarxeta vermella."),
}
ESCENAS = {f"conto_{c}_{i}": (globals()[f"conto_{c}_{i}"], n) for c, notas in _NOTAS.items() for i, n in enumerate(notas, 1)}
