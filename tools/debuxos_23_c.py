#!/usr/bin/env python3
"""Láminas dos contos 055, 056, 058, 059, 060, 061 e 062 (de 2 a 3 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas, cabeza_adulta
from debuxos_02_b import sentada_chan, cabeza_de, tubiño, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh, xeonllos, xanela
from debuxos_02_e import sol_grande, gota_auga
from debuxos_23_a import cr, cr_sentada

# ------------------------------------------------------------ personaxes
NEREA = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#f7f3e3", puntos="#e2574c", pantalon="#4f6d8a", zapatos="#d94f43")
NEREA_XERSEI = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#e2574c", pantalon="#4f6d8a", zapatos="#d94f43")
PAPA_NEREA = dict(tipo="adulta", pel="#efba90", pelo="cola", cor_pelo="#4a2c1a", roupa="#4b9c5c", pantalon="#334155", zapatos="#3f2b1e")

XOEL = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#6e4426", roupa="#4b9c5c", pantalon="#4b9c5c", zapatos="#7a4a24")
AVO_XOEL = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#cbb793", pantalon="#4b5563", zapatos="#3f2b1e", gorro="#1f2937")
PAPA_XOEL = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#8c5b34", pantalon="#334155", zapatos="#3f2b1e", gorro="#3fa3e8")

ROI = dict(pel="#f4be94", pelo="curto", cor_pelo="#1f1a1a", roupa="#f59e0b", pantalon="#2f6fc4", zapatos="#1f2937", gorro="#2f6fc4")
ICIA = dict(pel="#f6c39a", pelo="trenzas", cor_pelo="#5b3418", roupa="#f7f3e3", peto="#f5c443", pantalon="#f5c443", zapatos="#d8342c")
ICIA_CASCO = dict(ICIA, gorro="#2f6fc4")
MESTRA_58 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#5b3418", roupa="#f7f3e3", mandil="#4f9b5e", pantalon="#334155", zapatos="#3f2b1e")

CANDELA = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#b4532b", roupa="#4f9b5e", vestido=True, zapatos="#6b4bb0")
PAPA_CAND = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#94a3b8", pantalon="#374151", zapatos="#3f2b1e")

BREIXO = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#f5c443", abrigo=True, pantalon="#2f6fc4", botas="#2f6fc4", zapatos="#2f6fc4")
MAMA_BREI = dict(tipo="adulta", pel="#f3c29c", pelo="trenza", cor_pelo="#4a2c1a", roupa="#4f9b5e", pantalon="#374151", zapatos="#3f2b1e")
AVO_BREI = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#d1d5db", roupa="#334155", abrigo=True, pantalon="#1f2937", zapatos="#1f2937", gorro="#1e3a8a")

ALDARA = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#f97316", pantalon="#374151", zapatos="#c9433a")
TELMO = dict(pel="#f7c9a4", pelo="rizos", cor_pelo="#e8bd55", roupa="#3b82f6", pantalon="#4b5563", zapatos="#2f6fc4")
PAPA_ALD = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#9ca3af", pantalon="#334155", zapatos="#3f2b1e")

XIAN = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#1f1a1a", roupa="#4f9b5e", pantalon="#7a4c21", zapatos="#3f2b1e")
MESTRA_62 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#5b3418", roupa="#fde68a", pantalon="#475569", zapatos="#3f2b1e", lentes=True)
HIPO = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#e8bd55", roupa="#9ca3af", pantalon="#9ca3af", zapatos="#6b7280")
GORI = dict(pel="#e9ad84", pelo="calvo", cor_pelo="#3b2f2f", roupa="#6b7280", pantalon="#4b5563", zapatos="#374151")
CACHORRA = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5b3418", roupa="#f97316", raias="#9a3412", pantalon="#f97316", zapatos="#fb923c")


# ------------------------------------------------------------ axudas propias
def etiquetiña(x, y, w=6.8, h=4.6, cor=BRANCO):
    return [rrect(x - w / 2, y - h / 2, w, h, .8, f=cor, s=LIÑA, sw=1.1),
            ruta(f"M{x-w/2+1.2} {y-.8} L{x+w/2-1.2} {y-.8} M{x-w/2+1.2} {y+1.0} L{x+w/2-2.0} {y+1.0}",
                 s="#64748b", sw=.9)]


def xersei(x, y, t=1.0, reves=False, etiqueta=True, cremallera=False):
    cor = "#c43f36" if reves else "#e2574c"
    f = [rrect(-11, -8, 22, 18, 3.5, f=cor, s=LIÑA, sw=1.5),
         ruta("M-10 -6 L-18 2 L-13 6 L-8 -1 Z", f=cor, s=LIÑA, sw=1.3),
         ruta("M10 -6 L18 2 L13 6 L8 -1 Z", f=cor, s=LIÑA, sw=1.3),
         elipse(0, -8, 5.2, 2.3, f="#7f1d1d", s=LIÑA, sw=1.0)]
    if reves:
        f += [ruta("M-9 -7 L-9 9 M9 -7 L9 9", s="#f7c1bc", sw=1.2)]
    if cremallera:
        f += [ruta("M0 -6 L0 3", s="#475569", sw=1.4),
              rrect(-1.5, -5, 3, 2.6, .6, f="#e5e7eb", s=LIÑA, sw=.8)]
    if etiqueta:
        f += etiquetiña(0, -3.4, 6.4, 4.2)
    return poner(f, e=t, dx=x, dy=y)


def floco(x, y, r=2.6):
    return [ruta(f"M{x-r} {y} L{x+r} {y} M{x} {y-r} L{x} {y+r} "
                 f"M{x-r*.7} {y-r*.7} L{x+r*.7} {y+r*.7} M{x-r*.7} {y+r*.7} L{x+r*.7} {y-r*.7}",
                 s=BRANCO, sw=1.0)]


def venta_neve(x, y, w=58, h=40):
    f = [rrect(x - 2.5, y - 2.5, w + 5, h + 5, 2.5, f="#e5d5ba", s=LIÑA, sw=1.6),
         rrect(x, y, w, h, 1.5, f="#a7c4dc", s=LIÑA, sw=1.2),
         ruta(f"M{x} {y+h-7} Q{x+w*.3} {y+h-12} {x+w*.6} {y+h-8} Q{x+w*.8} {y+h-6} {x+w} {y+h-9} "
              f"L{x+w} {y+h} L{x} {y+h} Z", f=BRANCO, s="#cbd5e1", sw=.8),
         ruta(f"M{x+w/2} {y} L{x+w/2} {y+h} M{x} {y+h/2} L{x+w} {y+h/2}", s="#e5d5ba", sw=2.1),
         rrect(x - 4, y + h - 1, w + 8, 4.5, 1.5, f="#c9a87e", s=LIÑA, sw=1.2)]
    for fx, fy, fr in [(9, 8, 2.4), (22, 15, 2.0), (40, 8, 2.5), (47, 21, 1.9), (14, 26, 2.1), (34, 27, 2.3)]:
        f += floco(x + fx, y + fy, fr)
    return f


def manta_cadros(x, y, w=34, h=18):
    f = [rrect(x - w / 2, y - h / 2, w, h, 4, f="#d94f43", s=LIÑA, sw=1.4)]
    for dx in range(-int(w / 2) + 6, int(w / 2) - 3, 8):
        f.append(ruta(f"M{x+dx} {y-h/2+1} L{x+dx} {y+h/2-1}", s="#7f1d1d66", sw=2.0))
    for dy in (-3, 3):
        f.append(ruta(f"M{x-w/2+1} {y+dy} L{x+w/2-1} {y+dy}", s="#ffd8a877", sw=1.7))
    return f


def coxin_am(x, y, w=20, h=12):
    return [rrect(x - w / 2, y - h / 2, w, h, 4, f="#f5c443", s=LIÑA, sw=1.3),
            ruta(f"M{x-w/2+4} {y-.5} Q{x} {y+2} {x+w/2-4} {y-.5}", s="#c98e1a", sw=1.0)]


def osito(x, y, t=1.0):
    f = [elipse(-4, -7.5, 2.4, 2.4, f="#b9773f", s=LIÑA, sw=1.0),
         elipse(4, -7.5, 2.4, 2.4, f="#b9773f", s=LIÑA, sw=1.0),
         elipse(0, 3.2, 5.2, 5.6, f="#b9773f", s=LIÑA, sw=1.2),
         elipse(0, -3.5, 4.8, 4.3, f="#b9773f", s=LIÑA, sw=1.2),
         elipse(0, 3.6, 2.8, 3.0, f="#deb281"),
         elipse(-1.6, -4.0, .8, .8, f=NEGRO), elipse(1.6, -4.0, .8, .8, f=NEGRO),
         elipse(0, -2.0, 1.1, .9, f=LIÑA)]
    return poner(f, e=t, dx=x, dy=y)


def radiador(x, y, w=22, h=28):
    f = [rrect(x, y, w, h, 2, f="#f3f4f6", s=LIÑA, sw=1.3)]
    for dx in range(4, w - 2, 5):
        f.append(ruta(f"M{x+dx} {y+2} L{x+dx} {y+h-2}", s="#9ca3af", sw=1.4))
    for dx in (5, 11, 17):
        f.append(ruta(f"M{x+dx} {y-2} Q{x+dx-2.5} {y-5.5} {x+dx} {y-9}", s="#f97316", sw=1.2))
    return f


def reno_pijama(x, y, t=1.0):
    return poner([elipse(0, 0, 2.6, 2.2, f="#92400e"),
                  ruta("M-1.5 -2 L-3 -4.5 M1.5 -2 L3 -4.5", s="#78350f", sw=.9),
                  elipse(0, .6, .9, .9, f="#ef4444")], e=t, dx=x, dy=y)


def triciclo(x, y, t=1.0, espello=False):
    f = [elipse(-11, 8, 6.2, 6.2, f="#374151", s=LIÑA, sw=1.6),
         elipse(-11, 8, 2.7, 2.7, f="#d1d5db", s=LIÑA, sw=.9),
         elipse(11, 9, 4.6, 4.6, f="#374151", s=LIÑA, sw=1.5),
         elipse(11, 9, 2.0, 2.0, f="#d1d5db", s=LIÑA, sw=.8),
         ruta("M-11 8 L-6 -10 M-11 8 L6 1 L11 9 M-5 1 L8 1", s="#e2574c", sw=2.8),
         ruta("M-9 -11 L-2 -11", s=LIÑA, sw=2.2),
         rrect(2, -3.5, 9, 3.8, 1.5, f="#1f2937", s=LIÑA, sw=1.0),
         elipse(-11, 8, 1.3, 1.3, f="#ffd23f")]
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def caracol(x, y, t=1.0, rastro=False):
    f = []
    if rastro:
        f.append(ruta("M-20 2.6 Q-10 1.5 -3 2.6", s="#a7f3d0cc", sw=1.9))
    f += [elipse(0, 1.4, 6.0, 2.3, f="#e8c89e", s=LIÑA, sw=1.0),
          elipse(-2.0, -2.0, 4.2, 4.0, f="#c48a4a", s=LIÑA, sw=1.2),
          elipse(-2.0, -2.0, 2.2, 2.2, f=None, s="#7a4c21", sw=.9),
          ruta("M4.6 .4 L7.2 -3.6 M3.5 .1 L4.9 -4.0", s=LIÑA, sw=.9),
          elipse(7.3, -3.8, .75, .75, f=LIÑA), elipse(5.0, -4.1, .75, .75, f=LIÑA)]
    return poner(f, e=t, dx=x, dy=y)


def paso_cebra(y_ini=74, alto=18, x0=54, ancho=64, n=5):
    f = [rrect(0, y_ini - 3, 160, alto + 10, 0, f="#94a3b8")]
    paso = ancho / n
    for i in range(n):
        f.append(rrect(x0 + i * paso + 1.5, y_ini, paso - 3.6, alto, 1.2, f=BRANCO, s="#e2e8f0", sw=.6))
    return f


def buzon(x, y, t=1.0):
    f = [rrect(-2.8, 12, 5.6, 20, 1, f="#64748b", s=LIÑA, sw=1.3),
         rrect(-10.5, -14, 21, 29, 3, f="#f5c443", s=LIÑA, sw=1.6),
         rrect(-12, -16.5, 24, 5, 1.5, f="#eab308", s=LIÑA, sw=1.3),
         rrect(-6.8, -8, 13.6, 3.6, .8, f="#1f2937", s=LIÑA, sw=1.1),
         rrect(-5.5, 1.5, 11, 8, 1.2, f="#fef3c7", s=LIÑA, sw=.9)]
    return poner(f, e=t, dx=x, dy=y)


def sobre(x, y, t=1.0, xiro=0):
    f = [rrect(-6.5, -4.4, 13, 8.8, 1, f=BRANCO, s=LIÑA, sw=1.1),
         ruta("M-6.5 -4.4 L0 .8 L6.5 -4.4", s=LIÑA, sw=1.0),
         rrect(2.8, -3.2, 2.4, 2.6, .3, f="#e2574c")]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def furgoneta(x, y, t=1.0):
    f = [rrect(-22, -14, 34, 21, 2.5, f=BRANCO, s=LIÑA, sw=1.5),
         ruta("M12 -12.5 L20 -12.5 L25 -3 L25 7 L12 7 Z", f="#f8fafc", s=LIÑA, sw=1.5),
         ruta("M13.5 -10 L19 -10 L22.5 -3 L13.5 -3 Z", f="#bae6fd", s=LIÑA, sw=1.1),
         rrect(-16, -8, 18, 4.8, .8, f="#3fa3e8"),
         elipse(-12, 7.5, 4.8, 4.8, f="#334155", s=LIÑA, sw=1.3),
         elipse(-12, 7.5, 2.0, 2.0, f="#e2e8f0"),
         elipse(16, 7.5, 4.8, 4.8, f="#334155", s=LIÑA, sw=1.3),
         elipse(16, 7.5, 2.0, 2.0, f="#e2e8f0")]
    return poner(f, e=t, dx=x, dy=y)


def gaivota(x, y, t=1.0, voando=False):
    if voando:
        return [ruta(f"M{x-8*t} {y-1.5*t} Q{x-4*t} {y-6.5*t} {x} {y-1*t} Q{x+4*t} {y-6.5*t} {x+8*t} {y-1.5*t}",
                     s=LIÑA, sw=1.4)]
    f = [elipse(0, 0, 6.2, 3.8, f=BRANCO, s=LIÑA, sw=1.2),
         elipse(-4.6, -3.4, 3.0, 2.8, f=BRANCO, s=LIÑA, sw=1.1),
         poli([(-7.4, -3.6), (-10.6, -2.7), (-7.4, -1.9)], f="#f59e0b", s=LIÑA, sw=.8),
         elipse(-5.2, -3.9, .7, .7, f=NEGRO),
         ruta("M-1.5 -.8 Q2.5 -1.6 5.8 .8", s="#94a3b8", sw=1.5),
         ruta("M-1.2 3.5 L-2.0 7.5 M1.6 3.5 L2.0 7.5", s="#f59e0b", sw=1.2)]
    return poner(f, e=t, dx=x, dy=y)


def porto(barco_x=None, grua=False, barco_preto=False):
    f = fondo("#b7d2e6") + [rrect(0, 50, 160, 24, 0, f="#8fa8ba"),
                            ruta("M0 56 Q22 53 44 56 Q66 59 88 56 Q110 53 132 56 Q146 58 160 56", s="#bfd4e3", sw=1.0),
                            ruta("M0 63 Q25 60 50 63 Q75 66 100 63 Q130 60 160 63", s="#bfd4e3", sw=1.0)]
    if grua:
        f += [ruta("M122 72 L122 18 L76 24 M122 18 L142 22 M115 72 L129 72", s="#eab308", sw=3.2),
              ruta("M122 30 L113 40 M122 44 L113 54", s="#ca8a04", sw=1.6),
              ruta("M83 23 L83 36", s=LIÑA, sw=1.1),
              rrect(73, 36, 20, 14, 1.5, f="#c8925a", s=LIÑA, sw=1.4),
              ruta("M73 43 L93 43 M80 36 L80 50 M86 36 L86 50", s="#8c5b2b", sw=.9)]
    if barco_x is not None:
        if barco_preto:
            f += [poli([(barco_x - 24, 54), (barco_x + 26, 54), (barco_x + 21, 68), (barco_x - 21, 68)],
                       f=BRANCO, s=LIÑA, sw=1.4),
                  rrect(barco_x - 16, 40, 30, 14, 1.5, f="#f8fafc", s=LIÑA, sw=1.3),
                  rrect(barco_x - 11, 44, 6, 4, .8, f="#60a5fa"),
                  rrect(barco_x - 2, 44, 6, 4, .8, f="#60a5fa"),
                  rrect(barco_x + 7, 44, 5, 4, .8, f="#60a5fa"),
                  rrect(barco_x - 2, 33, 6.5, 7, 1, f="#e2574c", s=LIÑA, sw=1.0),
                  ruta(f"M{barco_x-17} 54 L{barco_x+20} 54", s="#1d4ed8", sw=2.0)]
        else:
            f += [poli([(barco_x - 15, 50), (barco_x + 17, 50), (barco_x + 13, 56), (barco_x - 13, 56)],
                       f=BRANCO, s=LIÑA, sw=1.2),
                  rrect(barco_x - 9, 42, 18, 8, 1.2, f="#f8fafc", s=LIÑA, sw=1.0),
                  rrect(barco_x - 1, 37.5, 4.5, 4.5, .8, f="#e2574c", s=LIÑA, sw=.8),
                  ruta(f"M{barco_x-10} 50 L{barco_x+11} 50", s="#1d4ed8", sw=1.3),
                  elipse(barco_x + 10, 40, 2.0, 2.0, f="#efba90"),
                  rrect(barco_x + 8, 37.5, 4, 1.8, .6, f="#1e3a8a"),
                  ruta(f"M{barco_x+12} 40.5 L{barco_x+15.5} 36", s="#1f2937", sw=1.3)]
    f += chao(70, "#9ca3af", LIÑA)
    return f


def noray(x, y):
    return [rrect(x - 5, y - 9, 10, 10, 1.5, f="#475569", s=LIÑA, sw=1.2),
            rrect(x - 6.5, y - 11.5, 13, 3.8, 1.2, f="#64748b", s=LIÑA, sw=1.1)]


def diadema_tigre(x, y, e=1.0, posta=True):
    f = []
    if posta:
        f += [ruta(f"M{x-10*e} {y} Q{x} {y-11*e} {x+10*e} {y}", s="#1f2937", sw=1.8)]
    f += [poli([(x - 9 * e, y - 3 * e), (x - 11 * e, y - 11 * e), (x - 2.5 * e, y - 7 * e)],
               f="#f97316", s=LIÑA, sw=1.2),
          poli([(x + 9 * e, y - 3 * e), (x + 11 * e, y - 11 * e), (x + 2.5 * e, y - 7 * e)],
               f="#f97316", s=LIÑA, sw=1.2),
          poli([(x - 7.5 * e, y - 4.5 * e), (x - 8.8 * e, y - 9.0 * e), (x - 4.2 * e, y - 6.6 * e)], f="#fed7aa"),
          poli([(x + 7.5 * e, y - 4.5 * e), (x + 8.8 * e, y - 9.0 * e), (x + 4.2 * e, y - 6.6 * e)], f="#fed7aa")]
    return f


def diadema_coello(x, y, e=1.0):
    return [ruta(f"M{x-9*e} {y} Q{x} {y-10*e} {x+9*e} {y}", s="#ec4899", sw=1.8),
            elipse(x - 5.2 * e, y - 13 * e, 2.8 * e, 8.2 * e, f=BRANCO, s=LIÑA, sw=1.2),
            elipse(x - 5.2 * e, y - 13 * e, 1.4 * e, 5.4 * e, f="#fbcfe8"),
            elipse(x + 5.2 * e, y - 13 * e, 2.8 * e, 8.2 * e, f=BRANCO, s=LIÑA, sw=1.2),
            elipse(x + 5.2 * e, y - 13 * e, 1.4 * e, 5.4 * e, f="#fbcfe8")]


def sofa(x=74, y=54, w=72, h=34):
    return [rrect(x, y, w, h * .58, 5, f="#6b8e9b", s=LIÑA, sw=1.6),
            rrect(x - 5, y + 9, 10, h - 9, 3.5, f="#5a7c89", s=LIÑA, sw=1.4),
            rrect(x + w - 5, y + 9, 10, h - 9, 3.5, f="#5a7c89", s=LIÑA, sw=1.4),
            rrect(x + 2, y + 14, w - 4, h - 14, 3.5, f="#7ea2b0", s=LIÑA, sw=1.4)]


def manta_colgada(x, y, w=36, h=42, cor="#4f9b5e"):
    return [rrect(x - 2.5, y + 12, 5, h - 10, 1.2, f="#b9773f", s=LIÑA, sw=1.2),
            rrect(x + w - 2.5, y + 12, 5, h - 10, 1.2, f="#b9773f", s=LIÑA, sw=1.2),
            ruta(f"M{x-4} {y} Q{x+w*.25} {y+5} {x+w*.5} {y+2} Q{x+w*.75} {y-1} {x+w+4} {y} "
                 f"L{x+w+2} {y+h*.72} Q{x+w*.6} {y+h*.82} {x+w*.3} {y+h*.7} L{x-2} {y+h*.78} Z",
                 f=cor, s=LIÑA, sw=1.4),
            ruta(f"M{x+w*.25} {y+7} Q{x+w*.22} {y+h*.42} {x+w*.26} {y+h*.62} "
                 f"M{x+w*.68} {y+6} Q{x+w*.72} {y+h*.4} {x+w*.66} {y+h*.63}", s="#2f6e3d", sw=1.1)]


def armazon_lentes(cx, cy, e, cor="#d8342c"):
    R = 17 * e
    return [elipse(cx - R * .38, cy - R * .1, R * .3, R * .24, f=None, s=cor, sw=1.5),
            elipse(cx + R * .38, cy - R * .1, R * .3, R * .24, f=None, s=cor, sw=1.5),
            ruta(f"M{cx-R*.08} {cy-R*.1} L{cx+R*.08} {cy-R*.1}", s=cor, sw=1.3)]


# ============================================================ 055 · Soa!
def conto_055_s3_1():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += [rrect(126, 56, 22, 16, 2, f="#b9773f", s=LIÑA, sw=1.3),
          ruta("M128 72 L128 92 M146 72 L146 92", s="#7a4c21", sw=2.6)]
    f += adulta(PAPA_NEREA, 38, 95, 84, ((24, 58), (22, 68)), ((52, 58), (62, 64)), mira=(1, .1), boca="sorriso")
    f += cr(NEREA, 88, 95, 50, man_e=(74, 72), man_d=(102, 68), mira=(1, 0), boca="aberta", ollos="risa")
    f += xersei(110, 68, .92, etiqueta=True) + mh((102, 68), NEREA["pel"], 2.8)
    f += lua_icona(140, 96, 24, ollos="abertos", cabeza=-8)
    return f


def conto_055_s3_2():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA_NEREA, 36, 95, 80, ((26, 62), (24, 74)), ((50, 62), (56, 70)), cadeira=(34, 80), mira=(1, .2), boca="sorriso")
    f += cr(NEREA, 92, 95, 50, man_e=(80, 74), man_d=(104, 74), mira=(0, .1), boca="o", ollos="grandes")
    # xersei posto do revés coa etiqueta ben visible diante
    f += xersei(92, 74, .95, reves=True, etiqueta=True)
    f += [ruta("M77 69 Q71 78 76 83", s="#c43f36", sw=4.0)]
    f += lua_icona(140, 96, 24, ollos="abertos", cabeza=-10)
    return f


def conto_055_s3_3():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA_NEREA, 38, 95, 84, ((24, 58), (22, 68)), ((52, 58), (62, 66)), mira=(1, .2), boca="sorriso")
    # pernas de Nerea, xersei atrapando a cabeza e cabeza asomando por abaixo
    f += [ruta("M86 80 L86 93 M98 80 L98 93", s="#4f6d8a", sw=4.4),
          elipse(84, 94, 4.5, 2.8, f="#d94f43", s=LIÑA, sw=1.2),
          elipse(100, 94, 4.5, 2.8, f="#d94f43", s=LIÑA, sw=1.2)]
    f += xersei(92, 65, 1.05, etiqueta=False)
    f += [elipse(92, 78, 9.2, 8.6, f=NEREA["pel"], s=LIÑA, sw=1.5),
          elipse(88.8, 77, 1.2, 1.3, f=NEGRO), elipse(95.2, 77, 1.2, 1.3, f=NEGRO),
          elipse(92, 81.5, 2.0, 2.2, f="#7f1d1d"),
          ruta("M82 70 L78 65 M87 69 L85 63 M96 69 L98 63 M101 71 L105 66", s="#e8bd55", sw=1.7)]
    f += mh((113, 66), NEREA["pel"], 3.0)
    f += lua_icona(140, 96, 24, ollos="abertos", cabeza=-8)
    return f


def conto_055_s3_4():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA_NEREA, 38, 95, 84, ((50, 56), (62, 54)), ((54, 62), (66, 62)), mira=(1, 0), boca="aberta", ollos="risa")
    f += palmas(66, 56, PAPA_NEREA["pel"], .2)
    f += cr(NEREA, 96, 95, 52, man_e=(82, 72), man_d=(110, 72), mira=(0, 0), boca="aberta", ollos="risa")
    # xersei coma capa sobre os ombreiros, cabeza saíndo polo pescozo
    f += [ruta("M84 68 Q96 64 108 68 L116 84 Q96 88 76 84 Z", f="#e2574c", s=LIÑA, sw=1.4),
          elipse(96, 67.5, 8.2, 2.6, f="#7f1d1d", s=LIÑA, sw=1.0)]
    f += [elipse(96, 56, 9.8, 9.4, f=NEREA["pel"], s=LIÑA, sw=1.6),
          ruta("M86 55 C86 43 106 43 106 55 C103 49 98 49 96 51 C93 50 89 51 86 55 Z", f="#e8bd55", s=LIÑA, sw=1.4),
          ruta("M91 54 Q93 52 95 54 M97 54 Q99 52 101 54", s=LIÑA, sw=1.2),
          ruta("M92 59 Q96 64 100 59 Z", f="#b91c1c", s=LIÑA, sw=1.0)]
    f += lua_icona(140, 96, 24, ollos="abertos", cabeza=-8)
    return f


def conto_055_s3_5():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA_NEREA, 34, 95, 84, ((22, 58), (20, 68)), ((48, 58), (58, 66)), mira=(1, .1), boca="sorriso")
    # Nerea co xersei posto, cremallera diante e as DÚAS mans ben visibles saíndo das mangas
    f += cr(NEREA_XERSEI, 90, 95, 52, man_e=(66, 68), man_d=(114, 68), mira=(0, 0), boca="aberta", ollos="risa")
    f += [ruta("M90 66 L90 80", s="#475569", sw=1.6),
          rrect(88.2, 69, 3.6, 3.0, .6, f="#e5e7eb", s=LIÑA, sw=.8)]
    f += mh((66, 68), NEREA["pel"], 3.4) + mh((114, 68), NEREA["pel"], 3.4)
    f += lua_icona(134, 96, 24, ollos="contentos", cabeza=-10)
    return f


def conto_055_s3_6():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA_NEREA, 56, 95, 86, ((40, 60), (34, 72)), ((72, 60), (78, 72)), mira=(0, .1), boca="o")
    # xersei pequeno encaixado ata media cabeza de papá coas mangas colgando coma orellas
    f += [rrect(41, 18, 30, 18, 4.5, f="#e2574c", s=LIÑA, sw=1.5),
          ruta("M41 26 L26 42 L32 47 L43 34 Z", f="#e2574c", s=LIÑA, sw=1.4),
          ruta("M71 26 L86 42 L80 47 L69 34 Z", f="#e2574c", s=LIÑA, sw=1.4),
          ruta("M45 22 Q56 19 67 22", s="#f7c1bc", sw=1.1)]
    f += cr(NEREA, 118, 95, 50, man_e=(104, 68), man_d=(132, 68), mira=(-1, -.2), boca="aberta", ollos="risa", brazos="arriba")
    f += golpes(118, 52, 8, "#e2574c", 4, -150, -30)
    return f


# ============================================================ 056 · Fóra frío, dentro quente
def conto_056_s4_1():
    f = cuarto("#f4ede0", "#dfd3be", "#a69274", y=68) + venta_neve(82, 14, 66, 44)
    f += adulta(AVO_XOEL, 38, 95, 84, ((24, 58), (22, 70)), ((52, 58), (62, 68)), mira=(1, 0), boca="sorriso")
    cx, cy, e = cabeza_de(38, 95, 84)
    f += franxa(cx, cy, e, "#cbd5e1")
    f += cr(XOEL, 86, 95, 50, man_e=(76, 70), man_d=(98, 60), mira=(1, -.2), boca="o", ollos="grandes")
    f += reno_pijama(86, 76, .9)
    # nariz aplastada contra o cristal
    f += [elipse(95, 56, 3.0, 2.2, f="#f59e9e", s=LIÑA, sw=.9)]
    f += lua_icona(138, 60, 22, ollos="abertos", cabeza=-8)
    return f


def conto_056_s4_2():
    f = cuarto("#f4ede0", "#dfd3be", "#a69274", y=68) + venta_neve(90, 14, 58, 38)
    f += adulta(AVO_XOEL, 36, 95, 84, ((26, 60), (46, 64)), ((48, 60), (54, 64)), mira=(1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(36, 95, 84)
    f += franxa(cx, cy, e, "#cbd5e1")
    f += [rrect(46, 62, 10, 6, 1.5, f="#3b82f6", s=LIÑA, sw=1.0)]
    f += cr(XOEL, 96, 95, 50, man_e=(84, 72), man_d=(108, 72), mira=(0, 0), boca="sorriso", ollos="pechados")
    f += manta_cadros(96, 78, 30, 20)
    f += [elipse(96, 61, 2.6, 2.0, f="#ef4444")]
    return f


def conto_056_s4_3():
    f = cuarto("#f4ede0", "#dfd3be", "#a69274", y=68) + venta_neve(98, 14, 54, 38)
    f += [ruta("M80 6 L80 96", s="#94a3b8", sw=1.3)]
    # esquerda: quente (cunca morniña do avó)
    f += adulta(AVO_XOEL, 22, 95, 80, ((14, 58), (16, 68)), ((34, 58), (42, 62)), mira=(1, .2), boca="sorriso")
    cx, cy, e = cabeza_de(22, 95, 80)
    f += franxa(cx, cy, e, "#cbd5e1")
    f += cr(XOEL, 58, 95, 48, man_e=(44, 64), man_d=(68, 72), mira=(-1, .1), boca="sorriso", ollos="risa")
    f += [rrect(36, 60, 10, 9, 1.5, f="#fef3c7", s=LIÑA, sw=1.2),
          ruta("M39 58 Q41 55 39 52 M43 58 Q45 55 43 52", s="#f97316", sw=1.1)]
    # dereita: frío (dedo no cristal con neve)
    f += cr(XOEL, 108, 95, 48, man_e=(96, 72), man_d=(118, 46), mira=(1, -.3), boca="o", ollos="grandes")
    f += floco(124, 46, 3.0)
    return f


def conto_056_s4_4():
    f = cuarto("#f4ede0", "#dfd3be", "#a69274", y=68) + radiador(132, 58, 22, 30)
    f += adulta(AVO_XOEL, 36, 95, 84, ((24, 58), (22, 70)), ((50, 58), (64, 70)), mira=(1, .2), boca="sorriso")
    cx, cy, e = cabeza_de(36, 95, 84)
    f += franxa(cx, cy, e, "#cbd5e1")
    f += cr(XOEL, 76, 95, 50, man_e=(64, 72), man_d=(94, 78), mira=(1, .2), boca="sorriso")
    f += reno_pijama(76, 76, .85)
    # 3 cousas separadas para contar: manta, coxín amarelo e osiño
    f += manta_cadros(108, 88, 30, 13)
    f += coxin_am(102, 74, 22, 12)
    f += osito(124, 82, .95)
    f += lua_icona(18, 96, 22, ollos="abertos", cabeza=8)
    return f


def conto_056_s4_5():
    f = cuarto("#f4ede0", "#dfd3be", "#a69274", y=68) + venta_neve(82, 12, 68, 38) + radiador(134, 60, 20, 28)
    f += coxin_am(80, 82, 34, 15)
    f += adulta(AVO_XOEL, 48, 95, 80, ((38, 60), (42, 70)), ((60, 60), (68, 68)), cadeira=(46, 80), mira=(1, 0), boca="sorriso")
    cx, cy, e = cabeza_de(48, 95, 80)
    f += franxa(cx, cy, e, "#cbd5e1")
    f += [rrect(62, 64, 9, 8, 1.5, f="#fef3c7", s=LIÑA, sw=1.1)]
    f += cr_sentada(XOEL, 92, 95, 48, man_e=(80, 76), man_d=(104, 76), mira=(0, 0), boca="sorriso", ollos="risa")
    f += manta_cadros(90, 84, 34, 14)
    f += osito(112, 83, .9)
    return f


def conto_056_s4_6():
    f = cuarto("#f4ede0", "#dfd3be", "#a69274", y=68) + radiador(134, 60, 20, 28)
    f += coxin_am(94, 82, 36, 15)
    f += adulta(AVO_XOEL, 74, 95, 76, ((64, 60), (66, 70)), ((84, 60), (90, 70)), cadeira=(72, 80), mira=(-1, .1), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(74, 95, 76)
    f += franxa(cx, cy, e, "#cbd5e1")
    f += cr_sentada(XOEL, 110, 95, 48, man_e=(98, 76), man_d=(122, 76), mira=(-1, 0), boca="aberta", ollos="risa")
    f += manta_cadros(94, 85, 44, 14)
    # papá a catro patas fóra metendo só o nariz vermello
    f += [rrect(10, 68, 30, 17, 6, f="#8c5b34", s=LIÑA, sw=1.4),
          ruta("M16 85 L16 95 M34 85 L34 95", s="#334155", sw=4.2),
          elipse(42, 68, 9.2, 8.6, f="#efba90", s=LIÑA, sw=1.5),
          ruta("M34 64 Q42 56 50 64 Z", f="#3fa3e8", s=LIÑA, sw=1.2),
          elipse(52, 69, 3.4, 2.7, f="#ef4444", s=LIÑA, sw=1.0)]
    f += floco(18, 72, 2.0) + floco(30, 76, 1.8)
    return f


# ============================================================ 058 · O caracol no patio
def conto_058_s2_1():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + paso_cebra(74, 18, 72, 64, 5)
    f += [rrect(8, 56, 30, 10, 2, f="#b9773f", s=LIÑA, sw=1.3)] + lua_icona(22, 57, 20, ollos="abertos", cabeza=8)
    f += cr(ICIA, 116, 90, 48, man_e=(104, 72), man_d=(128, 72), mira=(-1, 0), boca="sorriso")
    f += triciclo(52, 84, 1.0)
    f += cr_sentada(ROI, 54, 84, 46, man_e=(44, 68), man_d=(48, 74), mira=(1, 0), boca="aberta", ollos="risa")
    f += liñas("M18 76 L32 76 M22 82 L34 82", "#3b82f6", 1.5)
    return f


def conto_058_s2_2():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + paso_cebra(74, 18, 72, 64, 5)
    f += triciclo(58, 84, 1.0)
    f += cr_sentada(ROI, 60, 84, 46, man_e=(50, 68), man_d=(54, 74), mira=(1, 0), boca="recta")
    # Icía moi asustada cos ollos ben grandes
    f += cr(ICIA, 108, 90, 52, man_e=(96, 62), man_d=(120, 62), mira=(-1, 0), boca="o", ollos="grandes", brazos="arriba")
    f += golpes(108, 42, 8, "#e2574c", 4, -150, -30)
    return f


def conto_058_s2_3():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + paso_cebra(74, 18, 72, 64, 5)
    f += adulta(MESTRA_58, 22, 82, 62, ((14, 58), (12, 66)), ((30, 58), (34, 66)), mira=(1, .1), boca="recta")
    f += triciclo(58, 84, .92)
    f += cr(ROI, 80, 92, 50, man_e=(68, 72), man_d=(84, 60), mira=(1, 0), boca="recta")
    f += cr(ICIA, 126, 90, 48, man_e=(114, 72), man_d=(138, 72), mira=(-1, 0), boca="triste")
    return f


def conto_058_s2_4():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + paso_cebra(74, 18, 76, 64, 5)
    f += triciclo(44, 84, .96)
    f += cr_sentada(ROI, 46, 84, 46, man_e=(36, 68), man_d=(40, 74), mira=(1, 0), boca="sorriso")
    f += caracol(66, 94, 1.0, rastro=True)
    f += cr(ICIA, 124, 90, 48, man_e=(112, 72), man_d=(136, 72), mira=(-1, 0), boca="sorriso")
    f += lua_icona(144, 92, 22, ollos="abertos", cabeza=-8)
    return f


def conto_058_s2_5():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + paso_cebra(74, 18, 56, 76, 5)
    f += triciclo(86, 84, 1.0)
    f += cr_sentada(ROI, 88, 84, 46, man_e=(78, 68), man_d=(82, 74), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr(ICIA, 138, 90, 50, man_e=(122, 68), man_d=(150, 72), mira=(-1, 0), boca="aberta", ollos="risa")
    f += dedo((122, 68), (112, 68), ICIA["pel"], 2.3)
    return f


def conto_058_s2_6():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + paso_cebra(74, 18, 56, 76, 5)
    f += triciclo(74, 84, .98)
    f += cr_sentada(ICIA_CASCO, 76, 84, 46, man_e=(66, 68), man_d=(70, 74), mira=(1, 0), boca="recta")
    f += caracol(114, 94, 1.15, rastro=True)
    f += cr(ROI, 32, 92, 48, man_e=(20, 72), man_d=(36, 62), mira=(1, 0), boca="aberta", ollos="risa")
    return f


# ============================================================ 059 · O camiño da carta
def conto_059_s3_1():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + paso_cebra(74, 18, 56, 60, 4)
    f += buzon(136, 56, 1.05)
    f += adulta(PAPA_CAND, 34, 95, 84, ((20, 58), (18, 70)), ((48, 58), (56, 66)), mira=(1, 0), boca="sorriso")
    f += cr(CANDELA, 66, 95, 50, man_e=(54, 72), man_d=(80, 70), mira=(1, 0), boca="aberta", ollos="risa")
    f += sobre(84, 70, 1.0, -12) + mh((80, 70), CANDELA["pel"], 2.6)
    return f


def conto_059_s3_2():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8")
    f += adulta(PAPA_CAND, 58, 95, 76, ((46, 60), (44, 70)), ((70, 60), (79, 68)), cadeira=(54, 80), mira=(1, .1), boca="recta")
    f += cr(CANDELA, 94, 92, 48, man_e=(79, 68), man_d=(110, 68), mira=(-1, 0), boca="aberta", ollos="risa")
    # mans xuntas ben visibles
    f += mh((79, 68), PAPA_CAND["pel"], 3.4) + sobre(114, 68, .9, 14)
    f += lua_icona(24, 94, 22, ollos="abertos", cabeza=8)
    return f


def conto_059_s3_3():
    f = fondo("#cfe9fa") + chao(60, "#94a3b8", "#64748b") + [rrect(0, 82, 160, 18, 0, f="#cbd5e1")]
    f += furgoneta(114, 68, 1.05)
    f += adulta(PAPA_CAND, 34, 96, 80, ((22, 60), (20, 70)), ((46, 60), (54, 72)), mira=(1, 0), boca="recta")
    f += cr(CANDELA, 64, 96, 48, man_e=(54, 72), man_d=(74, 70), mira=(1, 0), boca="recta")
    f += sobre(76, 70, .82)
    return f


def conto_059_s3_4():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + paso_cebra(74, 18, 46, 76, 5)
    f += buzon(140, 56, .96)
    f += adulta(PAPA_CAND, 58, 92, 82, ((44, 58), (42, 68)), ((72, 58), (76, 68)), mira=(1, 0), boca="sorriso")
    f += cr(CANDELA, 88, 92, 48, man_e=(76, 68), man_d=(100, 72), mira=(1, 0), boca="aberta", ollos="risa")
    f += lua_icona(34, 94, 22, ollos="abertos", cabeza=8)
    return f


def conto_059_s3_5():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8")
    f += buzon(112, 56, 1.15)
    f += adulta(PAPA_CAND, 50, 95, 82, ((36, 58), (34, 68)), ((64, 58), (74, 66)), mira=(1, 0), boca="sorriso")
    f += cr(CANDELA, 84, 92, 50, man_e=(74, 66), man_d=(100, 48), mira=(1, -.3), boca="aberta", ollos="risa")
    f += sobre(105, 48, .92, -6) + mh((100, 48), CANDELA["pel"], 2.6)
    return f


def conto_059_s3_6():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + paso_cebra(74, 18, 56, 66, 4)
    f += adulta(PAPA_CAND, 58, 95, 84, ((44, 58), (42, 68)), ((72, 58), (78, 68)), mira=(1, 0), boca="sorriso")
    # barra de pan longa debaixo do brazo coma espada
    f += [rrect(32, 48, 42, 8.5, 4, f="#d49449", s=LIÑA, sw=1.4),
          ruta("M40 49 L43 55 M50 49 L53 55 M60 49 L63 55", s="#9c5b22", sw=1.1)]
    f += cr(CANDELA, 92, 95, 50, man_e=(78, 68), man_d=(106, 72), mira=(-1, -.2), boca="aberta", ollos="risa")
    return f


# ============================================================ 060 · O barco do avó
def conto_060_s4_1():
    f = porto(barco_x=None) + noray(136, 82)
    f += lua_icona(136, 72, 22, ollos="abertos", cabeza=-8)
    f += adulta(MAMA_BREI, 46, 94, 82, ((34, 58), (32, 68)), ((58, 58), (66, 68)), mira=(1, 0), boca="sorriso")
    f += cr(BREIXO, 78, 94, 50, man_e=(66, 68), man_d=(92, 68), mira=(1, -.1), boca="o")
    f += gaivota(98, 24, .95, voando=True) + gaivota(128, 18, .8, voando=True)
    return f


def conto_060_s4_2():
    f = porto(barco_x=None)
    f += adulta(MAMA_BREI, 46, 94, 82, ((34, 58), (32, 68)), ((58, 58), (68, 68)), mira=(1, .1), boca="recta")
    f += cr(BREIXO, 82, 90, 50, man_e=(68, 68), man_d=(96, 68), pe_e=(72, 86), pe_d=(92, 94), mira=(0, .1), boca="triste")
    f += liñas("M66 94 L60 98 M96 94 L102 98", "#e2574c", 1.6)
    return f


def conto_060_s4_3():
    f = porto(barco_x=None)
    f += adulta(MAMA_BREI, 32, 94, 82, ((20, 58), (18, 68)), ((44, 58), (52, 68)), mira=(1, .1), boca="sorriso")
    f += cr(BREIXO, 62, 94, 50, man_e=(52, 68), man_d=(78, 70), mira=(1, .1), boca="aberta", ollos="risa")
    f += dedo((78, 70), (88, 76), BREIXO["pel"], 2.3)
    # 3 gaivotas ben separadas para contar
    f += gaivota(94, 84, 1.05) + gaivota(116, 84, 1.05) + gaivota(138, 84, 1.05)
    f += lua_icona(150, 94, 18, ollos="abertos", cabeza=-8)
    return f


def conto_060_s4_4():
    f = porto(barco_x=None, grua=True)
    f += adulta(MAMA_BREI, 32, 94, 82, ((20, 58), (18, 68)), ((44, 58), (52, 68)), mira=(1, -.3), boca="sorriso")
    f += cr(BREIXO, 62, 94, 50, man_e=(52, 68), man_d=(74, 58), mira=(1, -.6), boca="o", ollos="grandes")
    return f


def conto_060_s4_5():
    f = porto(barco_x=118, grua=True, barco_preto=False)
    f += adulta(MAMA_BREI, 34, 94, 82, ((22, 58), (20, 68)), ((46, 58), (54, 70)), mira=(1, -.1), boca="sorriso")
    f += cr_sentada(BREIXO, 64, 94, 48, man_e=(52, 74), man_d=(78, 74), mira=(1, -.2), boca="aberta", ollos="risa")
    return f


def conto_060_s4_6():
    f = porto(barco_x=118, barco_preto=True)
    f += adulta(AVO_BREI, 54, 94, 74, ((44, 60), (46, 70)), ((64, 60), (70, 70)), cadeira=(52, 80), mira=(1, 0), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(54, 94, 74)
    f += franxa(cx, cy, e, BRANCO)
    # gaivota pousada na gorra do avó
    f += gaivota(54, 24, .92)
    f += cr(BREIXO, 96, 94, 48, man_e=(84, 72), man_d=(108, 72), mira=(-1, -.2), boca="aberta", ollos="risa")
    f += adulta(MAMA_BREI, 128, 94, 82, ((116, 58), (114, 68)), ((140, 58), (144, 68)), mira=(-1, 0), boca="aberta", ollos="risa")
    return f


# ============================================================ 061 · O ruxido de Aldara
def conto_061_s1_1():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + sofa(78, 56, 70, 34)
    f += lua_icona(128, 56, 20, ollos="abertos", cabeza=-10)
    f += cr(ALDARA, 42, 92, 50, man_e=(28, 60), man_d=(56, 60), mira=(1, 0), boca="aberta", ollos="risa", brazos="arriba")
    f += diadema_tigre(42, 58, 1.0, posta=True)
    f += cr(TELMO, 94, 95, 48, man_e=(82, 74), man_d=(106, 74), mira=(-1, 0), boca="o", ollos="grandes")
    return f


def conto_061_s1_2():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # Telmo agochado detrás do sofá tapando os ollos
    f += cr(TELMO, 114, 76, 48, man_e=(108, 48), man_d=(120, 48), mira=(0, .1), boca="triste", ollos="pechados")
    f += mh((108, 48), TELMO["pel"], 3.0) + mh((120, 48), TELMO["pel"], 3.0) + gota_auga(109, 53, .65)
    f += sofa(76, 56, 70, 34)
    f += cr(ALDARA, 38, 95, 50, man_e=(26, 74), man_d=(50, 74), mira=(1, 0), boca="recta")
    f += diadema_tigre(38, 61, 1.0, posta=True)
    return f


def conto_061_s1_3():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += cr(TELMO, 124, 76, 46, man_e=(114, 52), man_d=(132, 52), mira=(-1, .1), boca="triste", ollos="pechados")
    f += sofa(76, 56, 70, 34)
    f += cr(ALDARA, 70, 86, 50, man_e=(56, 56), man_d=(84, 56), mira=(1, 0), boca="aberta", brazos="arriba")
    f += diadema_tigre(70, 52, 1.0, posta=True)
    return f


def conto_061_s1_4():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + sofa(80, 56, 68, 34)
    f += cr_sentada(ALDARA, 50, 95, 48, man_e=(38, 76), man_d=(68, 72), mira=(1, 0), boca="sorriso", ollos="pechados")
    # diadema de tigre na man de Aldara (sen ela posta!)
    f += diadema_tigre(74, 72, .85, posta=False) + mh((68, 72), ALDARA["pel"], 2.8)
    f += cr(TELMO, 114, 74, 48, man_e=(102, 56), man_d=(126, 56), mira=(-1, .1), boca="recta")
    return f


def conto_061_s1_5():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + sofa(42, 46, 76, 30)
    f += cr_sentada(ALDARA, 52, 95, 48, man_e=(40, 76), man_d=(66, 76), mira=(1, 0), boca="aberta", ollos="risa")
    f += diadema_tigre(52, 62, .95, posta=True)
    f += cr(TELMO, 108, 92, 50, man_e=(94, 70), man_d=(122, 70), mira=(-1, 0), boca="aberta", ollos="risa")
    f += diadema_coello(108, 56, 1.0)
    return f


def conto_061_s1_6():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + sofa(44, 52, 74, 34)
    f += adulta(PAPA_ALD, 80, 95, 80, ((68, 60), (64, 70)), ((92, 60), (96, 70)), cadeira=(78, 80), mira=(0, 0), boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(80, 95, 80)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += liñas("M62 34 Q56 29 60 24 M98 34 Q104 29 100 24", "#f59e0b", 1.7)
    f += cr(ALDARA, 34, 95, 46, man_e=(22, 76), man_d=(46, 72), mira=(1, -.1), boca="aberta", ollos="risa")
    f += diadema_tigre(34, 64, .9, posta=True)
    f += cr(TELMO, 128, 95, 46, man_e=(116, 72), man_d=(140, 76), mira=(-1, -.1), boca="aberta", ollos="risa")
    f += diadema_coello(128, 62, .9)
    f += lua_icona(144, 56, 18, ollos="abertos", cabeza=-8)
    return f


# ============================================================ 062 · A selva da clase
def conto_062_s2_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += manta_colgada(14, 24, 36, 46, "#4f9b5e") + manta_colgada(106, 22, 40, 48, "#3f874d")
    f += lua_icona(128, 84, 22, ollos="abertos", cabeza=-10)
    f += adulta(MESTRA_62, 82, 95, 82, ((70, 58), (66, 68)), ((94, 58), (98, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(82, 95, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += cr(XIAN, 50, 95, 50, man_e=(38, 74), man_d=(62, 74), mira=(1, 0), boca="sorriso")
    f += coxin_am(84, 92, 20, 9)
    return f


def conto_062_s2_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + manta_colgada(108, 22, 40, 48, "#4f9b5e")
    f += coxin_am(52, 88, 30, 12)
    f += cr_sentada(HIPO, 52, 92, 50, man_e=(38, 74), man_d=(66, 74), mira=(0, 0), boca="o", ollos="pechados")
    f += cr_sentada(XIAN, 98, 95, 48, man_e=(86, 76), man_d=(110, 76), mira=(-1, 0), boca="o", ollos="pechados")
    return f


def conto_062_s2_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + manta_colgada(108, 20, 40, 48, "#4f9b5e")
    f += cr_sentada(GORI, 48, 95, 50, man_e=(40, 74), man_d=(56, 74), mira=(1, 0), boca="aberta")
    f += golpes(48, 70, 7, "#6b7280", 4, -150, -30)
    f += cr(XIAN, 98, 90, 50, man_e=(80, 68), man_d=(116, 68), mira=(1, 0), boca="recta")
    f += liñas("M90 96 L96 96 M100 96 L106 96", LIÑA, 1.3)
    return f


def conto_062_s2_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr_sentada(CACHORRA, 102, 95, 46, man_e=(90, 78), man_d=(114, 78), mira=(-1, 0), boca="aberta", ollos="risa")
    f += diadema_tigre(102, 66, .95, posta=True)
    # manta verde levantada por Xián descubrindo o cachorro
    f += [ruta("M76 48 Q104 34 134 46 L138 72 Q108 66 78 74 Z", f="#4f9b5e", s=LIÑA, sw=1.4)]
    f += cr(XIAN, 50, 95, 50, man_e=(38, 74), man_d=(74, 62), mira=(1, -.1), boca="aberta", ollos="risa")
    return f


def conto_062_s2_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += manta_colgada(10, 20, 32, 42, "#4f9b5e") + manta_colgada(114, 20, 34, 42, "#3f874d")
    f += cr_sentada(HIPO, 36, 95, 44, man_e=(26, 78), man_d=(46, 78), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr_sentada(GORI, 72, 95, 44, man_e=(62, 78), man_d=(82, 78), mira=(0, 0), boca="aberta", ollos="risa")
    f += cr_sentada(CACHORRA, 106, 95, 42, man_e=(96, 78), man_d=(116, 78), mira=(-1, 0), boca="aberta", ollos="risa")
    f += diadema_tigre(106, 68, .85, posta=True)
    f += cr(XIAN, 136, 95, 46, man_e=(124, 72), man_d=(146, 74), mira=(-1, 0), boca="sorriso")
    f += lua_icona(88, 58, 18, ollos="abertos", cabeza=-8)
    return f


def conto_062_s2_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # mestra cos brazos en alto coma palmeira e 3 abrigos colgando
    f += adulta(MESTRA_62, 80, 95, 84, ((62, 46), (48, 38)), ((98, 46), (112, 38)), mira=(0, 0), boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(80, 95, 84)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    for ax, cor in [(54, "#e2574c"), (100, "#3b82f6"), (114, "#4f9b5e")]:
        f += [rrect(ax - 6, 44, 12, 19, 2.5, f=cor, s=LIÑA, sw=1.3),
              ruta(f"M{ax} 40 L{ax} 44", s=LIÑA, sw=1.2)]
    f += cr(XIAN, 28, 95, 46, man_e=(18, 76), man_d=(38, 76), mira=(1, -.2), boca="aberta", ollos="risa")
    f += cr(HIPO, 132, 95, 46, man_e=(122, 76), man_d=(142, 76), mira=(-1, -.2), boca="aberta", ollos="risa")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "055_s3": ("Nerea colle o xersei vermello coa etiqueta visible.", "Nerea co xersei do revés e a etiqueta diante.",
               "A cabeza asoma por abaixo do xersei.", "Nerea asoma a cabeza polo pescozo do xersei.",
               "Dúas mans saen polas mangas e sobe a cremalleira.", "Papá co xersei pequeno na cabeza coma orellas."),
    "056_s4": ("Xoel pega o nariz ao cristal con neve fóra.", "Xoel abraza a manta de cadros co nariz vermello.",
               "Fóra neve fría e dentro cunca morniña.", "Manta, coxín e osiño xunto ao radiador.",
               "Xoel e o avó quentiños mirando nevar.", "Papá mete só o nariz vermello no recuncho."),
    "058_s2": ("Roi pedalea rápido cara a Icía no paso de peóns.", "Icía cos ollos redondos polo susto.",
               "Roi baixa do triciclo e pensa.", "Roi vai amodo coma o caracol.",
               "Icía sorrí e dálle paso a Roi.", "O caracol adianta a Icía no triciclo."),
    "059_s3": ("Candela leva a carta cara ao buzón amarelo.", "Candela dá a man a papá antes de cruzar.",
               "Agardan a que pase a furgoneta branca.", "Cruzan pisando as raias brancas da man.",
               "Candela mete a carta na boca do buzón.", "Papá leva o pan debaixo do brazo coma espada."),
    "060_s4": ("Breixo e mamá agardan no peirao polo barco.", "Breixo patea o chan aburrido.",
               "Tres gaivotas posadas no peirao.", "O guindastre levanta unha caixa grande.",
               "O barco do avó aparece ao lonxe.", "O avó agachado cunha gaivota na gorra."),
    "061_s1": ("Aldara coas orellas de tigre brinca diante de Telmo.", "Telmo chora detrás do sofá tapando os ollos.",
               "Aldara asoma por un lado do sofá ruxindo.", "Aldara sen diadema sostena na man.",
               "Telmo ri coas orellas de coello.", "Papá dá un hipo e todos se rín."),
    "062_s2": ("Mantas verdes coma follas da selva na aula.", "A amiga hipopótamo e Xián bocexan.",
               "Xián pasa de puntiñas xunto ao gorila.", "Asoman as orellas do cachorro baixo a manta.",
               "Todos os animais xogan na selva.", "A mestra palmeira con tres abrigos colgando."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
