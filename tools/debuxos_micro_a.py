#!/usr/bin/env python3
"""Láminas dos 12 microcontos (42 debuxos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_c import cuarto


# ------------------------------------------------------------ animais propios
def osito_polar(x, y, e=1.0, alas=False, sentado=True):
    f = []
    if alas:
        f += [poli([(x - 6 * e, y - 4 * e), (x - 24 * e, y - 16 * e), (x - 16 * e, y + 6 * e)], f="#38bdf8", s=LIÑA, sw=1.0),
              poli([(x + 6 * e, y - 4 * e), (x + 24 * e, y - 16 * e), (x + 16 * e, y + 6 * e)], f="#38bdf8", s=LIÑA, sw=1.0)]
    f += [elipse(x, y, 11 * e, 10 * e, f=BRANCO, s=LIÑA, sw=1.1),
          elipse(x, y - 13 * e, 9 * e, 8 * e, f=BRANCO, s=LIÑA, sw=1.1),
          elipse(x - 7 * e, y - 19 * e, 3 * e, 3 * e, f=BRANCO, s=LIÑA, sw=1.0),
          elipse(x + 7 * e, y - 19 * e, 3 * e, 3 * e, f=BRANCO, s=LIÑA, sw=1.0),
          elipse(x - 3 * e, y - 14 * e, 1.1 * e, 1.1 * e, f=NEGRO),
          elipse(x + 3 * e, y - 14 * e, 1.1 * e, 1.1 * e, f=NEGRO),
          elipse(x, y - 11 * e, 2 * e, 1.5 * e, f="#1f2937"),
          rrect(x - 7 * e, y - 7 * e, 14 * e, 4 * e, 1.5, f="#ef4444", s=LIÑA, sw=.8),
          rrect(x + 2 * e, y - 6 * e, 4 * e, 10 * e, 1, f="#ef4444", s=LIÑA, sw=.7)]
    if sentado:
        f += [elipse(x - 8 * e, y + 8 * e, 4.5 * e, 3.2 * e, f=BRANCO, s=LIÑA, sw=.9),
              elipse(x + 8 * e, y + 8 * e, 4.5 * e, 3.2 * e, f=BRANCO, s=LIÑA, sw=.9)]
    return f


def gaivota_m(x, y, e=1.0, patas_arriba=False):
    f = [elipse(x, y, 8 * e, 4.5 * e, f=BRANCO, s=LIÑA, sw=.9),
         poli([(x - 2 * e, y - 2 * e), (x - 14 * e, y - 12 * e), (x + 4 * e, y - 7 * e)], f="#cbd5e1", s=LIÑA, sw=.8),
         elipse(x + 7 * e, y - 2 * e, 3.6 * e, 3.2 * e, f=BRANCO, s=LIÑA, sw=.8),
         poli([(x + 10 * e, y - 2.5 * e), (x + 14.5 * e, y - 1.5 * e), (x + 10 * e, y - .5 * e)], f="#f59e0b"),
         elipse(x + 8 * e, y - 2.8 * e, .7 * e, .7 * e, f=NEGRO)]
    if patas_arriba:
        f += [ruta(f"M{x - 2 * e} {y - 4 * e} L{x - 4 * e} {y - 10 * e} M{x + 2 * e} {y - 4 * e} L{x + 4 * e} {y - 10 * e}", s="#f97316", sw=1.4)]
    return f


def peixe_m(x, y, cor="#7dd3fc", e=1.0, raias=None, peluca=False, espello=False):
    f = [elipse(x, y, 10 * e, 6.5 * e, f=cor, s=LIÑA, sw=1.1),
         poli([(x - 8 * e, y), (x - 15 * e, y - 6 * e), (x - 15 * e, y + 6 * e)], f=cor, s=LIÑA, sw=1.0)]
    if raias:
        f.append(ruta(f"M{x - 2 * e} {y - 6 * e} L{x - 2 * e} {y + 6 * e} M{x + 3 * e} {y - 5.5 * e} L{x + 3 * e} {y + 5.5 * e}", s=raias, sw=2.2 * e))
    f += [elipse(x + 5 * e, y - 1.5 * e, 1.4 * e, 1.4 * e, f=BRANCO),
          elipse(x + 5.4 * e, y - 1.5 * e, .8 * e, .8 * e, f=NEGRO)]
    if peluca:
        f.append(ruta(f"M{x} {y - 6 * e} Q{x + 4 * e} {y - 12 * e} {x + 8 * e} {y - 6 * e}", s="#16a34a", sw=3.2 * e))
    return poner(f, espello=True) if espello else f


def caracol_m(x, y, e=1.0, encollido=False):
    f = [elipse(x, y, 9 * e, 4 * e, f="#fde68a", s=LIÑA, sw=.9),
         elipse(x - 2 * e, y - 5 * e, 6.5 * e, 6 * e, f="#22c55e", s=LIÑA, sw=1.1),
         elipse(x - 2 * e, y - 5 * e, 3.8 * e, 3.4 * e, f=None, s="#14532d", sw=1.0)]
    if not encollido:
        f += [ruta(f"M{x + 7 * e} {y - 2 * e} L{x + 11 * e} {y - 9 * e} M{x + 8 * e} {y - 1 * e} L{x + 13 * e} {y - 7 * e}", s="#78350f", sw=1.2),
              elipse(x + 11 * e, y - 9 * e, 1.2 * e, 1.2 * e, f=NEGRO),
              elipse(x + 13 * e, y - 7 * e, 1.2 * e, 1.2 * e, f=NEGRO)]
    return f


def topo_m(x, y, e=1.0, pano=False, patas_arriba=False):
    f = [elipse(x, y, 9 * e, 8 * e, f="#1f2937", s=LIÑA, sw=1.1),
         elipse(x + 5 * e, y - 2 * e, 5 * e, 4 * e, f="#374151", s=LIÑA, sw=.9),
         elipse(x + 9.5 * e, y - 2 * e, 1.6 * e, 1.3 * e, f="#f472b6"),
         elipse(x + 4 * e, y - 4 * e, 2.2 * e, 2.2 * e, f=None, s="#facc15", sw=1.0)]
    if pano:
        f.append(poli([(x - 6 * e, y - 6 * e), (x + 6 * e, y - 6 * e), (x, y - 13 * e)], f="#f472b6", s=LIÑA, sw=.8))
    if patas_arriba:
        f = xiro_formas(f, 160, x, y)
    return f


def can_m(x, y, e=1.0, lingua=False):
    f = [elipse(x, y, 9 * e, 5.5 * e, f=BRANCO, s=LIÑA, sw=1.0),
         elipse(x + 8 * e, y - 4 * e, 5 * e, 4.5 * e, f=BRANCO, s=LIÑA, sw=.9),
         elipse(x + 6 * e, y - 7.5 * e, 2.2 * e, 4 * e, f="#1f2937", s=LIÑA, sw=.7),
         elipse(x + 12 * e, y - 4 * e, 1.3 * e, 1.1 * e, f=NEGRO),
         elipse(x + 9.5 * e, y - 5 * e, .9 * e, .9 * e, f=NEGRO),
         rrect(x - 6 * e, y + 3 * e, 2.5 * e, 6 * e, .5, f=BRANCO, s=LIÑA, sw=.7),
         rrect(x + 3 * e, y + 3 * e, 2.5 * e, 6 * e, .5, f=BRANCO, s=LIÑA, sw=.7),
         ruta(f"M{x - 8 * e} {y - 2 * e} Q{x - 14 * e} {y - 8 * e} {x - 12 * e} {y - 12 * e}", s=BRANCO, sw=2.8 * e)]
    if lingua:
        f.append(elipse(x + 11.5 * e, y - 1.5 * e, 2 * e, 1.4 * e, f="#f472b6"))
    return f


def lontra_m(x, y, e=1.0):
    return [elipse(x, y, 11 * e, 6 * e, f="#78350f", s=LIÑA, sw=1.0),
            elipse(x, y + 1 * e, 6 * e, 3.5 * e, f="#fde68a"),
            elipse(x + 9 * e, y - 4 * e, 5 * e, 4.5 * e, f="#78350f", s=LIÑA, sw=.9),
            elipse(x + 10.5 * e, y - 4.5 * e, .9 * e, .9 * e, f=NEGRO),
            rrect(x - 6 * e, y - 3 * e, 12 * e, 6 * e, 1.5, f="#f97316", s=LIÑA, sw=.8)]


def esquio_m(x, y, e=1.0):
    return [ruta(f"M{x - 6 * e} {y + 2 * e} Q{x - 18 * e} {y - 6 * e} {x - 10 * e} {y - 16 * e}", s="#b45309", sw=6.5 * e),
            elipse(x, y, 7 * e, 5.5 * e, f="#92400e", s=LIÑA, sw=1.0),
            elipse(x + 6 * e, y - 5 * e, 4.8 * e, 4.2 * e, f="#92400e", s=LIÑA, sw=.9),
            elipse(x + 5 * e, y - 9 * e, 1.8 * e, 2.8 * e, f="#78350f"),
            elipse(x + 8 * e, y - 5.5 * e, 1 * e, 1 * e, f=NEGRO)]


def ovella_m(x, y, e=1.0, ollos_pechados=False):
    f = [elipse(x, y, 10 * e, 7 * e, f=BRANCO, s=LIÑA, sw=1.1),
         elipse(x - 4 * e, y - 3 * e, 5 * e, 4 * e, f=BRANCO),
         elipse(x + 4 * e, y - 3 * e, 5 * e, 4 * e, f=BRANCO),
         elipse(x + 9 * e, y - 2 * e, 4.5 * e, 4 * e, f="#fde68a", s=LIÑA, sw=.9),
         rrect(x + 4 * e, y - 5 * e, 4 * e, 8 * e, 1, f="#3b82f6", s=LIÑA, sw=.7),
         rrect(x - 6 * e, y + 5 * e, 2.2 * e, 5.5 * e, .5, f="#334155"),
         rrect(x + 3 * e, y + 5 * e, 2.2 * e, 5.5 * e, .5, f="#334155")]
    if ollos_pechados:
        f.append(ruta(f"M{x + 8 * e} {y - 2.5 * e} Q{x + 10 * e} {y - 1 * e} {x + 12 * e} {y - 2.5 * e}", s=LIÑA, sw=.9))
    else:
        f.append(elipse(x + 10 * e, y - 2.5 * e, .9 * e, .9 * e, f=NEGRO))
    return f


def lobo_m(x, y, e=1.0, durmido=True):
    f = [elipse(x, y, 16 * e, 9 * e, f="#64748b", s=LIÑA, sw=1.2),
         elipse(x + 12 * e, y - 5 * e, 8 * e, 7 * e, f="#64748b", s=LIÑA, sw=1.1),
         elipse(x + 17 * e, y - 3 * e, 5 * e, 3.5 * e, f="#e2e8f0", s=LIÑA, sw=.8),
         poli([(x + 8 * e, y - 10 * e), (x + 11 * e, y - 17 * e), (x + 14 * e, y - 10 * e)], f="#475569", s=LIÑA, sw=.8),
         elipse(x + 21 * e, y - 3.5 * e, 1.5 * e, 1.2 * e, f=NEGRO)]
    if durmido:
        f.append(ruta(f"M{x + 11 * e} {y - 6 * e} Q{x + 13 * e} {y - 4 * e} {x + 15 * e} {y - 6 * e}", s=LIÑA, sw=1.1))
    else:
        f.append(elipse(x + 13 * e, y - 6 * e, 1.3 * e, 1.3 * e, f="#facc15"))
    return f


def rato_m(x, y, e=1.0):
    return [elipse(x, y, 8 * e, 6 * e, f="#94a3b8", s=LIÑA, sw=1.0),
            elipse(x - 3 * e, y - 6 * e, 3.5 * e, 3.5 * e, f="#cbd5e1", s=LIÑA, sw=.8),
            elipse(x + 3 * e, y - 6 * e, 3.5 * e, 3.5 * e, f="#cbd5e1", s=LIÑA, sw=.8),
            elipse(x, y - 8 * e, 6 * e, 3 * e, f="#2563eb", s=LIÑA, sw=.8),
            elipse(x + 4 * e, y - 1 * e, 1 * e, 1 * e, f=NEGRO)]


def luciernaga_farol(x, y, brillando=True, mareada=False):
    f = [rrect(x - 7, y - 10, 14, 18, 2, f="#fef08a" if brillando else "#fde68a", s="#1f2937", sw=1.3),
         rrect(x - 8, y - 13, 16, 4, 1, f="#334155"), rrect(x - 8, y + 7, 16, 4, 1, f="#334155"),
         elipse(x, y - 1, 3.2, 4, f="#facc15", s=LIÑA, sw=.7)]
    if brillando:
        f += liñas(f"M{x - 12} {y - 1} L{x - 17} {y - 1} M{x + 12} {y - 1} L{x + 17} {y - 1} M{x} {y - 16} L{x} {y - 21}", "#facc15", 1.5)
    if mareada:
        f += [ruta(f"M{x - 2} {y - 2} L{x + 2} {y}", s=LIÑA, sw=.8)]
    return f


def curuxa_m(x, y, e=1.0):
    return [elipse(x, y, 12 * e, 13 * e, f="#d6b084", s=LIÑA, sw=1.1),
            elipse(x - 4 * e, y - 5 * e, 3.8 * e, 3.8 * e, f=BRANCO, s=LIÑA, sw=1.0),
            elipse(x + 4 * e, y - 5 * e, 3.8 * e, 3.8 * e, f=BRANCO, s=LIÑA, sw=1.0),
            elipse(x - 4 * e, y - 5 * e, 1.3 * e, 1.3 * e, f=NEGRO),
            elipse(x + 4 * e, y - 5 * e, 1.3 * e, 1.3 * e, f=NEGRO),
            poli([(x - 2 * e, y - 2 * e), (x + 2 * e, y - 2 * e), (x, y + 2 * e)], f="#f59e0b")]


def gorrión_m(x, y, e=1.0, beber=False):
    f = [elipse(x, y, 6 * e, 4.2 * e, f="#92400e", s=LIÑA, sw=.9),
         elipse(x + 4 * e, y - 2.5 * e, 3.4 * e, 3 * e, f="#b45309", s=LIÑA, sw=.8),
         rrect(x + 1.5 * e, y - 1 * e, 5 * e, 2.2 * e, .8, f="#facc15", s=LIÑA, sw=.6),
         poli([(x + 6.5 * e, y - 2.5 * e), (x + 10 * e, y - 1.5 * e), (x + 6.5 * e, y - .5 * e)], f="#f59e0b"),
         elipse(x + 5 * e, y - 3 * e, .7 * e, .7 * e, f=NEGRO)]
    return xiro_formas(f, 22, x, y) if beber else f


def miñoca_m(x, y, e=1.0):
    return [ruta(f"M{x - 6 * e} {y + 6 * e} Q{x - 2 * e} {y - 2 * e} {x + 4 * e} {y - 8 * e}", s="#f472b6", sw=5.5 * e),
            elipse(x + 4 * e, y - 9 * e, 4 * e, 3.5 * e, f="#f9a8d4", s=LIÑA, sw=.8),
            elipse(x + 2.5 * e, y - 9.5 * e, 1.5 * e, 1.5 * e, f=None, s="#111827", sw=.8),
            elipse(x + 5.8 * e, y - 9.5 * e, 1.5 * e, 1.5 * e, f=None, s="#111827", sw=.8)]


def raposo_m(x, y, e=1.0):
    return [elipse(x, y, 12 * e, 7 * e, f="#f97316", s=LIÑA, sw=1.1),
            elipse(x - 13 * e, y + 1 * e, 7 * e, 3.8 * e, f="#ea580c", s=LIÑA, sw=.9),
            elipse(x - 18 * e, y + 1 * e, 3 * e, 2.6 * e, f=BRANCO),
            elipse(x + 11 * e, y - 5 * e, 6 * e, 5.5 * e, f="#f97316", s=LIÑA, sw=1.0),
            poli([(x + 7 * e, y - 9 * e), (x + 10 * e, y - 16 * e), (x + 13 * e, y - 9 * e)], f="#f97316", s=LIÑA, sw=.8),
            poli([(x + 13 * e, y - 9 * e), (x + 16 * e, y - 16 * e), (x + 18 * e, y - 8 * e)], f="#f97316", s=LIÑA, sw=.8),
            elipse(x + 16 * e, y - 4 * e, 1.4 * e, 1.2 * e, f=NEGRO),
            elipse(x + 12 * e, y - 6 * e, 1.0 * e, 1.0 * e, f=NEGRO)]


def serpe_m(x, y, e=1.0, lingua=False):
    f = [ruta(f"M{x - 16 * e} {y} Q{x - 8 * e} {y - 8 * e} {x} {y} Q{x + 8 * e} {y + 8 * e} {x + 16 * e} {y}", s="#16a34a", sw=5.8 * e), ruta(f"M{x - 16 * e} {y} Q{x - 8 * e} {y - 8 * e} {x} {y} Q{x + 8 * e} {y + 8 * e} {x + 16 * e} {y}", s="#4ade80", sw=4.0 * e)]
    for dx in [-10, -2, 6, 12]:
        f.append(elipse(x + dx * e, y, 1.3 * e, 1.3 * e, f="#facc15"))
    f.append(elipse(x + 16 * e, y, 1.0 * e, 1.0 * e, f=NEGRO))
    if lingua:
        f.append(ruta(f"M{x + 18 * e} {y} L{x + 23 * e} {y - 1 * e}", s="#ef4444", sw=1.1))
    return f


# ============================================================ 2_3.06 Osito polar
def m23_06_1():
    f = fondo("#bae6fd") + [rrect(0, 56, 160, 14, 0, f="#0284c7"), rrect(0, 68, 160, 32, 0, f=BRANCO)]
    f += gaivota_m(52, 24, 1.0) + gaivota_m(112, 20, .95)
    f += osito_polar(58, 78, 1.15)
    f += lua_icona(116, 90, 26, pose="de_pe", espello=True) + [rrect(111, 80, 10, 4, 1, f="#9333ea", s=LIÑA, sw=.6)]
    return f


def m23_06_2():
    f = fondo("#bae6fd") + [rrect(0, 56, 160, 14, 0, f="#0284c7"), rrect(0, 68, 160, 32, 0, f=BRANCO)]
    f += [elipse(132, 68, 18, 8, f="#64748b", s=LIÑA, sw=1.0)] + gaivota_m(122, 54, .8) + gaivota_m(142, 56, .75)
    f += [elipse(56, 86, 22, 7, f="#e0f2fe")]
    f += osito_polar(56, 78, 1.15)
    f += lua_icona(98, 90, 26, pose="sentada", espello=True) + [rrect(93, 81, 10, 4, 1, f="#9333ea", s=LIÑA, sw=.6)]
    return f


def m23_06_3():
    f = fondo("#bae6fd") + [rrect(0, 56, 160, 14, 0, f="#0284c7"), rrect(0, 68, 160, 32, 0, f=BRANCO)]
    f += [ruta("M12 16 Q80 28 148 12", s="#ef4444", sw=2.0)] + liñas("M18 32 L46 28 M102 36 L132 30", BRANCO, 1.4)
    f += osito_polar(58, 78, 1.15, alas=True)
    f += gaivota_m(116, 28, .85, patas_arriba=True) + gaivota_m(138, 38, .8, patas_arriba=True)
    f += lua_icona(106, 90, 26, pose="de_pe", espello=True) + [rrect(101, 80, 10, 4, 1, f="#9333ea", s=LIÑA, sw=.6)]
    return f


# ============================================================ 2_3.10 Pececito azul
def m23_10_1():
    f = fondo("#0284c7") + [elipse(120, 88, 12, 7, f="#64748b"), elipse(144, 88, 12, 7, f="#475569"),
                             poli([(128, 86), (138, 78), (138, 92)], f="#7dd3fc", s=LIÑA, sw=.9)]
    f += lua_icona(64, 62, 28, pose="salto", espello=False) + [rrect(60, 44, 12, 5, 1.5, f="#38bdf8", s=LIÑA, sw=.8)]
    return f


def m23_10_2():
    f = fondo("#0284c7") + [ruta("M24 98 Q18 72 26 48", s="#16a34a", sw=4.0), ruta("M138 98 Q144 72 136 48", s="#16a34a", sw=4.0)]
    f += lua_icona(50, 74, 30, pose="de_pe", espello=False) + [rrect(46, 54, 12, 5, 1.5, f="#38bdf8", s=LIÑA, sw=.8)]
    f += peixe_m(104, 56, "#7dd3fc", 1.75, espello=True)
    for by in [40, 30, 20]:
        f.append(elipse(84, by, 2.8, 2.8, f=BRANCO, s="#38bdf8", sw=.8))
    return f


def m23_10_3():
    f = fondo("#0284c7") + [rrect(0, 0, 160, 22, 0, f="#1e3a8a"), ruta("M0 22 Q20 14 40 22 Q60 30 80 22 Q100 14 120 22 Q140 30 160 22", s=BRANCO, sw=2.6)]
    f += [ruta("M116 98 Q122 72 114 48", s="#16a34a", sw=5.5)]
    f += peixe_m(104, 60, "#7dd3fc", 1.35, peluca=True, espello=True)
    f += lua_icona(48, 78, 28, pose="de_pe", espello=False) + [rrect(44, 58, 12, 5, 1.5, f="#38bdf8", s=LIÑA, sw=.8)]
    return f


# ============================================================ 3_4.02 Caracol friolero
def m34_02_1():
    f = fondo("#fef3c7") + chao(74, "#a3e635", "#65a30d") + [rrect(14, 18, 12, 58, 1, f="#78350f"), elipse(20, 14, 24, 16, f="#d97706")]
    f += [elipse(80, 42, 13, 7, f="#ef4444", s=LIÑA, sw=1.1)]
    f += lua_icona(46, 92, 26, pose="de_pe", espello=False) + [rrect(52, 80, 12, 3.5, 1, f="#f97316", s=LIÑA, sw=.6)]
    f += caracol_m(122, 88, 1.25, encollido=True)
    return f


def m34_02_2():
    f = fondo("#fef3c7") + chao(74, "#a3e635", "#65a30d")
    f += liñas("M18 38 L52 38 M22 50 L62 50", BRANCO, 1.6)
    f += lua_icona(36, 92, 26, pose="de_pe", espello=False) + [rrect(42, 80, 12, 3.5, 1, f="#f97316", s=LIÑA, sw=.6)]
    f += [elipse(94, 42, 13, 7, f="#ef4444", s=LIÑA, sw=1.1)]
    f += caracol_m(124, 88, 1.25, encollido=False)
    return f


def m34_02_3():
    f = fondo("#fef3c7") + chao(74, "#a3e635", "#65a30d")
    f += lua_icona(48, 92, 26, pose="sentada", espello=False) + [rrect(43, 81, 10, 3.5, 1, f="#f97316", s=LIÑA, sw=.6)]
    f += caracol_m(112, 88, 1.25, encollido=True)
    f += [elipse(112, 74, 18, 8, f="#ef4444", s=LIÑA, sw=1.1), elipse(112, 65, 4, 4.5, f="#b45309", s=LIÑA, sw=.8)]
    return f


# ============================================================ 3_4.03 Castaña saltarina
def m34_03_1():
    f = fondo("#fef3c7") + [poli([(0, 56), (160, 88), (160, 100), (0, 100)], f="#65a30d")]
    f += lua_icona(32, 78, 24, pose="de_pe", espello=False) + [rrect(27, 68, 10, 3.5, 1, f="#2563eb")]
    f += topo_m(62, 74, 1.1)
    f += [elipse(106, 76, 12, 6, f="#4ade80", s=LIÑA, sw=1.0), elipse(108, 46, 5.5, 5, f="#78350f", s=LIÑA, sw=.9)]
    f += liñas("M108 66 L108 54", "#b45309", 1.5)
    return f


def m34_03_2():
    f = fondo("#fef3c7") + [poli([(0, 52), (160, 88), (160, 100), (0, 100)], f="#65a30d")]
    f += [elipse(132, 76, 14, 12, f="#f97316", s=LIÑA, sw=1.2), elipse(114, 80, 5, 4.5, f="#78350f", s=LIÑA, sw=.8)]
    f += lua_icona(46, 72, 24, pose="salto", espello=False) + [rrect(41, 62, 10, 3.5, 1, f="#2563eb")]
    f += topo_m(82, 78, 1.1)
    return f


def m34_03_3():
    f = fondo("#fef3c7") + [poli([(0, 52), (160, 88), (160, 100), (0, 100)], f="#65a30d")]
    f += [elipse(132, 76, 14, 12, f="#f97316", s=LIÑA, sw=1.2)]
    for cx in [104, 112, 120]:
        f.append(elipse(cx, 84, 4, 3.6, f="#78350f", s=LIÑA, sw=.7))
    f += [poli([(56, 82), (76, 72), (76, 86)], f="#fde68a", s=LIÑA, sw=.9)]
    f += topo_m(90, 82, 1.0, patas_arriba=True)
    f += topo_m(32, 74, 1.15, pano=True)
    f += lua_icona(56, 68, 22, pose="sentada", espello=False)
    return f


# ============================================================ 3_4.05 Perrito y paraguas
def chuvia_m():
    return liñas("M18 14 L14 28 M46 18 L42 32 M78 12 L74 26 M112 20 L108 34 M142 14 L138 28", "#38bdf8", 1.3)


def m34_05_1():
    f = fondo("#cbd5e1") + chao(72, "#94a3b8", "#475569") + chuvia_m()
    f += [rrect(98, 62, 46, 14, 2, f="#92400e", s=LIÑA, sw=1.1), elipse(144, 62, 5, 2.5, f=BRANCO)]
    f += [elipse(74, 88, 14, 5, f="#38bdf8")]
    f += lua_icona(42, 92, 26, pose="de_pe", espello=False) + [rrect(34, 72, 16, 14, 2, f="#facc15", s=LIÑA, sw=.8), rrect(52, 76, 14, 4, 1, f="#2563eb")]
    return f


def m34_05_2():
    f = fondo("#cbd5e1") + chao(72, "#94a3b8", "#475569") + chuvia_m()
    f += [rrect(38, 60, 84, 18, 2, f="#92400e", s=LIÑA, sw=1.1)]
    f += [poli([(42, 46), (118, 46), (80, 22)], f="#2563eb", s=LIÑA, sw=1.3), ruta("M80 46 L80 76", s="#78350f", sw=2.0)]
    f += lua_icona(66, 90, 24, pose="sentada", espello=False) + [rrect(58, 72, 16, 12, 2, f="#facc15", s=LIÑA, sw=.8)]
    f += can_m(96, 84, 1.05)
    return f


def m34_05_3():
    f = fondo("#cbd5e1") + chao(72, "#94a3b8", "#475569") + chuvia_m()
    f += [elipse(80, 90, 32, 7, f="#38bdf8")]
    f += liñas("M54 88 L46 74 M106 88 L114 74 M68 86 L64 72 M92 86 L96 72", "#bae6fd", 1.8)
    f += [poli([(42, 44), (118, 44), (80, 20)], f="#2563eb", s=LIÑA, sw=1.3), ruta("M80 44 L80 72", s="#78350f", sw=2.0)]
    f += lua_icona(64, 82, 24, pose="salto", espello=False) + [rrect(56, 64, 16, 12, 2, f="#facc15", s=LIÑA, sw=.8)]
    f += can_m(98, 76, 1.05, lingua=True)
    return f


# ============================================================ 3_4.10 Concha que no flota
def m34_10_1():
    f = fondo("#bae6fd") + [rrect(0, 52, 160, 48, 0, f="#0284c7"), elipse(132, 52, 22, 8, f="#fde68a")]
    f += [rrect(36, 46, 88, 18, 5, f="#ef4444", s=LIÑA, sw=1.3)]
    f += lua_icona(58, 52, 24, pose="sentada", espello=False) + [rrect(50, 38, 16, 10, 1.5, f="#f97316", s=LIÑA, sw=.7), elipse(64, 48, 4, 3.2, f=BRANCO)]
    f += lontra_m(100, 46, 1.0)
    f += peixe_m(74, 82, "#facc15", 1.1, raias="#f97316")
    return f


def m34_10_2():
    f = fondo("#bae6fd") + [rrect(0, 52, 160, 48, 0, f="#0284c7"), rrect(36, 46, 88, 18, 5, f="#ef4444", s=LIÑA, sw=1.3)]
    f += lua_icona(58, 52, 24, pose="sentada", espello=False) + [rrect(50, 38, 16, 10, 1.5, f="#f97316", s=LIÑA, sw=.7)]
    f += lontra_m(100, 46, 1.0)
    f += [elipse(80, 82, 6, 4.5, f=BRANCO, s=LIÑA, sw=.9), elipse(80, 72, 2.2, 2.2, f=BRANCO), elipse(80, 64, 2, 2, f=BRANCO)]
    return f


def m34_10_3():
    f = fondo("#bae6fd") + [rrect(0, 52, 160, 48, 0, f="#0284c7"), rrect(36, 46, 88, 18, 5, f="#ef4444", s=LIÑA, sw=1.3)]
    f += lua_icona(58, 52, 24, pose="sentada", espello=False) + [rrect(50, 38, 16, 10, 1.5, f="#f97316", s=LIÑA, sw=.7), elipse(58, 36, 4.5, 3.5, f=BRANCO, s=LIÑA, sw=.7)]
    f += lontra_m(100, 46, 1.0)
    f += peixe_m(134, 70, "#facc15", 1.15, raias="#f97316", espello=True)
    return f


# ============================================================ 4_5.02 ¿Quién llega hasta el gorro?
def m45_02_1():
    f = fondo("#fef3c7") + chao(74, "#a3e635", "#65a30d") + [rrect(112, 18, 18, 60, 2, f="#78350f"), elipse(121, 14, 34, 18, f="#d97706")]
    f += [elipse(116, 86, 20, 7, f="#facc15")]
    f += lua_icona(66, 92, 26, pose="de_pe", espello=False) + [rrect(61, 80, 10, 4, 1, f="#2563eb"), elipse(66, 64, 7.5, 4.5, f="#ef4444", s=LIÑA, sw=.8)]
    f += esquio_m(98, 42, 1.05)
    return f


def m45_02_2():
    f = fondo("#fef3c7") + chao(74, "#a3e635", "#65a30d") + [rrect(108, 18, 18, 60, 2, f="#78350f"), ruta("M108 32 L78 24", s="#78350f", sw=5.0)]
    f += liñas("M16 20 L48 20 M24 34 L58 34", BRANCO, 1.6)
    f += [elipse(84, 20, 7, 5, f="#ef4444", s=LIÑA, sw=.8)]
    f += lua_icona(66, 82, 26, pose="salto", espello=False) + [rrect(61, 70, 10, 4, 1, f="#2563eb")]
    f += esquio_m(132, 42, 1.05)
    return f


def m45_02_3():
    f = fondo("#fef3c7") + chao(74, "#a3e635", "#65a30d") + [rrect(76, 12, 28, 74, 2, f="#78350f"), elipse(106, 88, 14, 5, f="#92400e")]
    f += esquio_m(86, 44, 1.15) + [elipse(98, 38, 6.5, 4.5, f="#ef4444", s=LIÑA, sw=.8)]
    f += lua_icona(44, 92, 26, pose="de_pe", espello=False) + [rrect(39, 80, 10, 4, 1, f="#2563eb")]
    return f


def m45_02_4():
    f = fondo("#fef3c7") + chao(74, "#a3e635", "#65a30d") + [rrect(22, 62, 54, 16, 2, f="#92400e", s=LIÑA, sw=1.1),
                                                             elipse(108, 86, 10, 5, f="#1f2937"),
                                                             ruta("M108 84 Q118 68 106 60", s="#b45309", sw=6.5)]
    f += lua_icona(56, 92, 26, pose="de_pe", espello=False) + [rrect(51, 80, 10, 4, 1, f="#2563eb"), elipse(56, 64, 7.5, 4.5, f="#ef4444", s=LIÑA, sw=.8)]
    return f


# ============================================================ 4_5.08 Lobo que gruñía
def m45_08_1():
    f = fondo("#fdba74") + chao(70, "#4ade80", "#16a34a") + [rrect(112, 22, 14, 54, 1, f="#78350f"), elipse(119, 18, 28, 16, f="#15803d")]
    f += liñas("M128 48 L138 44 M128 54 L140 54", "#92400e", 1.4)
    f += lua_icona(46, 92, 24, pose="de_pe", espello=False) + [rrect(50, 74, 10, 12, 2, f="#16a34a", s=LIÑA, sw=.8), elipse(55, 72, 4, 3, f="#facc15")]
    f += ovella_m(82, 84, 1.05)
    return f


def m45_08_2():
    f = fondo("#fdba74") + chao(70, "#4ade80", "#16a34a") + [rrect(116, 18, 16, 56, 1, f="#78350f"), elipse(124, 16, 30, 16, f="#15803d")]
    f += lobo_m(110, 78, 1.15, durmido=True)
    f += lua_icona(44, 92, 24, pose="de_pe", espello=False) + [rrect(48, 74, 10, 12, 2, f="#16a34a")]
    f += ovella_m(72, 84, 1.0, ollos_pechados=True)
    return f


def m45_08_3():
    f = fondo("#fdba74") + chao(70, "#4ade80", "#16a34a") + [rrect(116, 18, 16, 56, 1, f="#78350f"), elipse(124, 16, 30, 16, f="#15803d")]
    f += lobo_m(110, 76, 1.15, durmido=False)
    f += liñas("M98 78 L90 74 M98 84 L90 88", "#ef4444", 1.5)
    f += [ruta("M66 94 L76 92 L82 95", s="#78350f", sw=2.0)]
    f += lua_icona(42, 92, 24, pose="de_pe", espello=False) + [rrect(46, 74, 10, 12, 2, f="#16a34a")]
    f += ovella_m(72, 84, 1.0, ollos_pechados=True)
    return f


def m45_08_4():
    f = fondo("#fdba74") + chao(70, "#4ade80", "#16a34a") + [rrect(116, 18, 16, 56, 1, f="#78350f"), elipse(124, 16, 30, 16, f="#15803d")]
    f += lobo_m(106, 80, 1.2, durmido=True)
    f += ovella_m(106, 66, .95, ollos_pechados=True)
    for mx in [80, 86, 92]:
        f.append(elipse(mx, 90, 1.6, 1.3, f="#facc15"))
    f += lua_icona(42, 92, 24, pose="de_pe", espello=False) + [rrect(46, 74, 10, 12, 2, f="#16a34a"), elipse(51, 72, 4, 3, f="#facc15")]
    f += liñas("M30 82 L22 78 M30 88 L22 92", "#ef4444", 1.4)
    return f


# ============================================================ 5_6.04 Luz más brillante
def m56_04_1():
    f = fondo("#0f172a") + chao(74, "#1e293b", "#334155") + [ruta("M24 88 Q80 96 152 80", s="#ef4444", sw=2.4)]
    f += lua_icona(46, 92, 24, pose="de_pe", espello=False) + luciernaga_farol(76, 64, brillando=True)
    f += rato_m(110, 86, 1.15)
    return f


def m56_04_2():
    f = fondo("#0f172a") + chao(74, "#1e293b", "#334155") + [ruta("M16 88 Q80 94 148 82", s="#ef4444", sw=2.4)]
    f += lua_icona(42, 92, 24, pose="de_pe", espello=False)
    f += rato_m(102, 86, 1.15) + luciernaga_farol(82, 66, brillando=False, mareada=True)
    return f


def m56_04_3():
    f = fondo("#0f172a") + [rrect(0, 74, 160, 26, 0, f="#0284c7"), rrect(26, 66, 108, 10, 2, f="#92400e", s=LIÑA, sw=1.1)]
    f += [rrect(128, 36, 22, 20, 1, f="#fef08a", s=LIÑA, sw=.9), ruta("M124 62 Q136 58 148 54", s="#ef4444", sw=2.0)]
    f += lua_icona(56, 68, 22, pose="de_pe", espello=False) + luciernaga_farol(74, 48, brillando=True)
    f += rato_m(96, 62, 1.05)
    return f


def m56_04_4():
    f = cuarto("#fef3c7", "#d6b084", "#9a734c", y=68) + [rrect(108, 20, 34, 34, 2, f="#0f172a", s="#92400e", sw=1.6)]
    f += curuxa_m(48, 76, 1.25) + lua_icona(68, 92, 24, pose="de_pe", espello=True)
    f += rato_m(102, 86, 1.1) + luciernaga_farol(125, 42, brillando=True)
    return f


# ============================================================ 5_6.05 Agua de los pajaritos
def fonte_xeada(x=118, y=72):
    return [rrect(x - 24, y, 48, 18, 4, f="#94a3b8", s=LIÑA, sw=1.2), elipse(x, y, 24, 6, f="#bae6fd", s="#38bdf8", sw=1.0)]


def m56_05_1():
    f = fondo("#cbd5e1") + chao(70, "#e2e8f0", "#94a3b8") + [ruta("M24 88 L112 88", s=BRANCO, sw=2.6)]
    f += fonte_xeada(120, 72) + gorrión_m(104, 66, .95) + gorrión_m(120, 62, .95) + gorrión_m(136, 66, .95)
    f += lua_icona(34, 92, 24, pose="de_pe", espello=False) + [elipse(52, 88, 9, 3, f="#38bdf8", s=LIÑA, sw=.8), rrect(20, 80, 10, 12, 1.5, f="#60a5fa")]
    return f


def m56_05_2():
    f = fondo("#cbd5e1") + chao(70, "#e2e8f0", "#94a3b8") + [ruta("M16 88 L112 88", s=BRANCO, sw=2.6)]
    f += fonte_xeada(122, 72) + gorrión_m(108, 66, .9) + gorrión_m(122, 62, .9) + gorrión_m(136, 66, .9)
    for cx in [28, 42]:
        f.append(elipse(cx, 88, 4, 2, f="#38bdf8"))
    f += lua_icona(56, 86, 24, pose="salto", espello=False) + [elipse(72, 78, 9, 3, f="#38bdf8", s=LIÑA, sw=.8)]
    return f


def m56_05_3():
    f = fondo("#cbd5e1") + chao(70, "#e2e8f0", "#94a3b8") + [ruta("M16 88 L112 88", s=BRANCO, sw=2.6)]
    f += fonte_xeada(122, 72) + gorrión_m(108, 66, .9) + gorrión_m(122, 62, .9) + gorrión_m(136, 66, .9)
    f += lua_icona(56, 92, 26, pose="de_pe", espello=False) + [elipse(78, 76, 12, 4, f="#38bdf8", s=LIÑA, sw=1.0)]
    return f


def m56_05_4():
    f = fondo("#cbd5e1") + chao(70, "#e2e8f0", "#94a3b8") + fonte_xeada(120, 72)
    f += [elipse(76, 86, 13, 4.5, f="#38bdf8", s=LIÑA, sw=1.0)]
    f += gorrión_m(66, 78, .95, beber=True) + gorrión_m(84, 78, .95, beber=True) + gorrión_m(96, 66, .95)
    f += [ruta("M106 66 L108 78", s="#38bdf8", sw=1.8)]
    f += lua_icona(34, 92, 26, pose="sentada", espello=False)
    return f


# ============================================================ 5_6.07 Brote cabeza caída
def m56_07_1():
    f = fondo("#bae6fd") + chao(72, "#4ade80", "#16a34a") + mesa(80, 95, 96, 22)
    f += [poli([(68, 56), (92, 56), (88, 72), (72, 72)], f="#92400e", s=LIÑA, sw=1.0),
          rrect(108, 56, 20, 18, 2, f="#78350f", s=LIÑA, sw=1.0)]
    f += miñoca_m(118, 52, 1.0)
    f += lua_icona(44, 92, 26, pose="de_pe", espello=False) + [rrect(36, 74, 16, 12, 1.5, f="#facc15", s=LIÑA, sw=.8)]
    return f


def m56_07_2():
    f = fondo("#bae6fd") + chao(72, "#4ade80", "#16a34a") + mesa(80, 95, 96, 22)
    f += [poli([(56, 52), (104, 52), (96, 76), (64, 76)], f="#92400e", s=LIÑA, sw=1.2), elipse(80, 52, 24, 5, f="#78350f")]
    f += miñoca_m(80, 48, 1.15)
    f += lua_icona(32, 92, 24, pose="de_pe", espello=False) + [rrect(24, 74, 16, 12, 1.5, f="#facc15")]
    return f


def m56_07_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + [elipse(118, 16, 9, 9, f="#facc15")]
    f += [poli([(68, 58), (92, 58), (88, 76), (72, 76)], f="#92400e", s=LIÑA, sw=1.0),
          ruta("M80 58 Q74 44 68 48", s="#22c55e", sw=2.2), ruta("M80 58 L82 40", s="#16a34a", sw=2.4)]
    f += lua_icona(44, 92, 24, pose="de_pe", espello=False) + [rrect(36, 74, 16, 12, 1.5, f="#facc15"), rrect(54, 62, 12, 8, 1.5, f="#3b82f6")]
    f += miñoca_m(92, 54, .9)
    return f


def m56_07_4():
    f = fondo("#bae6fd") + chao(72, "#4ade80", "#16a34a")
    f += [ruta("M92 92 L92 28", s="#16a34a", sw=4.0), elipse(82, 56, 12, 7, f="#22c55e"), elipse(104, 64, 12, 7, f="#22c55e"),
          elipse(92, 26, 9, 9, f="#ef4444", s=LIÑA, sw=1.0), elipse(92, 26, 4, 4, f="#facc15")]
    f += lua_icona(44, 92, 26, pose="de_pe", espello=False) + [rrect(36, 74, 16, 12, 1.5, f="#facc15"), rrect(54, 66, 12, 8, 1.5, f="#3b82f6")]
    f += miñoca_m(74, 86, 1.05)
    return f


# ============================================================ 5_6.08 ¿Dónde está la serpiente?
def m56_08_1():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a") + [rrect(16, 22, 14, 52, 1, f="#78350f"), elipse(23, 18, 26, 15, f="#22c55e"), elipse(124, 78, 22, 16, f="#15803d", s=LIÑA, sw=1.1)]
    f += raposo_m(40, 82, 1.15)
    f += lua_icona(98, 92, 24, pose="de_pe", espello=False)
    return f


def m56_08_2():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a") + [elipse(30, 78, 20, 14, f="#15803d")]
    f += serpe_m(116, 84, 1.05, lingua=True)
    f += lua_icona(56, 92, 24, pose="de_pe", espello=False)
    f += raposo_m(84, 80, 1.15)
    return f


def m56_08_3():
    f = fondo("#94a3b8") + chao(70, "#16a34a", "#14532d") + chuvia_m()
    f += [elipse(118, 72, 34, 24, f="#64748b", s=LIÑA, sw=1.3), elipse(118, 84, 22, 12, f="#1f2937")]
    f += raposo_m(62, 82, 1.15) + serpe_m(60, 70, .9)
    f += lua_icona(34, 92, 22, pose="de_pe", espello=False)
    return f


def m56_08_4():
    f = fondo("#475569") + [elipse(80, 70, 64, 42, f="#334155", s=LIÑA, sw=1.4), rrect(12, 84, 136, 16, 0, f="#78350f")]
    f += raposo_m(86, 76, 1.25) + serpe_m(94, 68, .85, lingua=True)
    f += [elipse(114, 84, 7, 5, f="#94a3b8")]
    f += lua_icona(42, 88, 24, pose="sentada", espello=False)
    return f


ESCENAS = {
    "microcuento_2_3_06_1": (m23_06_1, "osito mira gaivotas"),
    "microcuento_2_3_06_2": (m23_06_2, "osito cae neve"),
    "microcuento_2_3_06_3": (m23_06_3, "osito ás azuis"),
    "microcuento_2_3_10_1": (m23_10_1, "cola peixe pedras"),
    "microcuento_2_3_10_2": (m23_10_2, "peixe roza dedos"),
    "microcuento_2_3_10_3": (m23_10_3, "peixe peluca alga"),
    "microcuento_3_4_02_1": (m34_02_1, "folla vermella cae"),
    "microcuento_3_4_02_2": (m34_02_2, "lúa sopra folla"),
    "microcuento_3_4_02_3": (m34_02_3, "folla tellado caracol"),
    "microcuento_3_4_03_1": (m34_03_1, "castaña salta ourizo"),
    "microcuento_3_4_03_2": (m34_03_2, "castaña contra cabaza"),
    "microcuento_3_4_03_3": (m34_03_3, "topo patas arriba"),
    "microcuento_3_4_05_1": (m34_05_1, "rabo baixo chuvia"),
    "microcuento_3_4_05_2": (m34_05_2, "baixo paraugas azul"),
    "microcuento_3_4_05_3": (m34_05_3, "salto no charco"),
    "microcuento_3_4_10_1": (m34_10_1, "barca concha nutria"),
    "microcuento_3_4_10_2": (m34_10_2, "concha afúndese"),
    "microcuento_3_4_10_3": (m34_10_3, "concha no chaleco"),
    "microcuento_4_5_02_1": (m45_02_1, "gorro vermello ardilla"),
    "microcuento_4_5_02_2": (m45_02_2, "gorro na rama"),
    "microcuento_4_5_02_3": (m45_02_3, "ardilla baixa gorro"),
    "microcuento_4_5_02_4": (m45_02_4, "rabo no buraco"),
    "microcuento_4_5_08_1": (m45_08_1, "ovella lúa bolsa"),
    "microcuento_4_5_08_2": (m45_08_2, "lobo durmido"),
    "microcuento_4_5_08_3": (m45_08_3, "lobo rube barriga"),
    "microcuento_4_5_08_4": (m45_08_4, "lobo ovella durmen"),
    "microcuento_5_6_04_1": (m56_04_1, "farol vaga-lume"),
    "microcuento_5_6_04_2": (m56_04_2, "rato frea"),
    "microcuento_5_6_04_3": (m56_04_3, "ponte madeira"),
    "microcuento_5_6_04_4": (m56_04_4, "curuxa abraza lúa"),
    "microcuento_5_6_05_1": (m56_05_1, "fonte xeada"),
    "microcuento_5_6_05_2": (m56_05_2, "lúa corre prato"),
    "microcuento_5_6_05_3": (m56_05_3, "lúa despacio raia"),
    "microcuento_5_6_05_4": (m56_05_4, "pardais beben"),
    "microcuento_5_6_07_1": (m56_07_1, "maceta e miñoca"),
    "microcuento_5_6_07_2": (m56_07_2, "miñoca na terra"),
    "microcuento_5_6_07_3": (m56_07_3, "brote na ventá"),
    "microcuento_5_6_07_4": (m56_07_4, "planta alta flor"),
    "microcuento_5_6_08_1": (m56_08_1, "agóchase arbusto"),
    "microcuento_5_6_08_2": (m56_08_2, "serpe na herba"),
    "microcuento_5_6_08_3": (m56_08_3, "serpe no raposo"),
    "microcuento_5_6_08_4": (m56_08_4, "serpe bufanda"),
}
