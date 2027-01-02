#!/usr/bin/env python3
"""Las láminas de los cuentos rehechos: una escena por página.

Cada escena cuenta SU página. La persona de cada cuento se describe una sola vez
(NELA, ALBA, ROQUE...) y las páginas solo dicen dónde está y qué hace. Las
figuras salen de `contos_figuras.py` y Lúa es la de `draw_contos.py`.

    python3 tools/draw_contos_refeitos.py            # escribe las láminas
    python3 tools/draw_contos_refeitos.py --check    # compara sin escribir
"""
from __future__ import annotations

import json
import re
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from contos_figuras import *  # noqa: E402,F401,F403
from contos_figuras import LIÑA, MEDIDAS, MEIXELA, NEGRO, BRANCO, LUA_CLARO, LUA_CORPO, LUA_PERFIL, _dobrar, _n, _tubo  # noqa: E402
from draw_contos import DESTINO, ROOT, _cabeza  # noqa: E402

AVISOS: list[str] = []


def p(aspecto, x, chan_y, alto, **kw):
    """persoa() con el aspecto fijo del personaje; anota las manos que no llegan."""
    d = dict(aspecto)
    d.update(kw)
    P, T, R, A, B = MEDIDAS[d.get("tipo", "crianza")]
    e = alto / (P + T + 2 * R - 2)
    cad = d.get("cadeira")
    hx, hy = (cad[0], cad[1]) if cad else (x, chan_y - P * e)
    sx, sy = hx + d.get("inclina", 0.0), hy - T * e
    for l, k in ((-1, "man_e"), (1, "man_d")):
        if d.get(k):
            a = (sx + l * (A * .36 - 1) * e, sy + 5.5 * e)
            sobra = math.dist(a, d[k]) - B * e * d.get("braco", 1.0)
            if sobra > 1.5:
                AVISOS.append(f"{sys._getframe(1).f_code.co_name}: {k} se queda a {sobra:.1f}")
    return persoa(x, chan_y, alto, **d)


def lp(x, chan_y, alto, lx, ly, pose="sentada"):
    """Un punto local de Lúa puesto en la escena."""
    e = alto / 132.0
    base = {"sentada": 48, "de_pe": 55, "salto": 52, "durmida": 34}[pose]
    return (_n(x + lx * e), _n(chan_y + (ly - base) * e))


def xirar(formas, graos, dx, dy, t=1.0, espello=False):
    """Escala, gira (en el sentido del reloj) y coloca un grupo dibujado en (0, 0)."""
    c, s = math.cos(math.radians(graos)), math.sin(math.radians(graos))
    m = -1 if espello else 1

    def punto(x, y):
        x, y = x * m * t, y * t
        return _n(x * c - y * s + dx), _n(x * s + y * c + dy)

    fora = []
    for g in poner(formas):  # poner deja las rutas con un espacio entre cada pieza
        if "sw" in g:
            g["sw"] = _n(max(g["sw"] * t, .6))
        if g["t"] == "poli":
            g["p"] = [list(punto(*q)) for q in g["p"]]
        elif g["t"] == "ruta":
            pezas, par = [], []
            for tok in g["d"].split():
                if tok.isalpha():
                    pezas.append(tok)
                    continue
                par.append(float(tok))
                if len(par) == 2:
                    pezas += [str(v) for v in punto(*par)]
                    par = []
            g["d"] = " ".join(pezas)
        else:
            raise ValueError("xirar solo gira rutas y polígonos")
        fora.append(g)
    return fora


BOTA_BASE = [ruta("M-6 -20 L5 -20 L5 -9 C10 -9 14 -7 14 -3 C14 0 12 0 10 0 L-6 0 Z", f="#e2574c", s=LIÑA, sw=2.2),
             ruta("M-6 -17 L5 -17", s="#ffffffaa", sw=2.4)]


def brazo(a, m, b, cor, e, pel=None, curta=False):
    """Un brazo entero pintado encima: hombro, codo y mano."""
    if curta:
        f = _tubo(a, m, b, pel, 6 * e)
        f += _tubo(a, ((a[0] + m[0]) / 2, (a[1] + m[1]) / 2), ((a[0] + 2 * m[0] + b[0]) / 4, (a[1] + 2 * m[1] + b[1]) / 4), cor, 7.5 * e)
    else:
        f = _tubo(a, m, b, cor, 7 * e)
    return f + ([elipse(_n(b[0]), _n(b[1]), _n(4.2 * e), _n(4.2 * e), f=pel, s=LIÑA, sw=1)] if pel else [])


def chao(y, cor, liña):
    return [rrect(0, y, 160, 100 - y, 0, f=cor), ruta(f"M0 {y} L160 {y}", s=liña, sw=2)]


# ============================================================ 017 · Nela
NELA = dict(tipo="bebe", pel="#f0b88e", pelo="rizos", cor_pelo="#241712", roupa="#ffcf3f",
            pantalon="#d8342c", peto="#d8342c", zapatos="#7a4a24")
AVOA = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cfcac4", roupa="#4e9b6a",
            falda="#2b3f73", zapatos="#5a3a2a", lentes=True)


def gatiño_nela(x, chan_y, alto, espello=False, pose="sentado", ollos="abertos"):
    e = alto / 52
    f = gatino(x, chan_y, alto, cor="#e9ecf0", raia="#c3c9d2", espello=espello, pose=pose, ollos=ollos)
    m = -1 if espello else 1
    patas = ((-15, -2), (-3, -2), (6, -2), (17, -2)) if pose == "camina" else ((-5, -2), (7, -2)) if pose == "sentado" else ((-6, -3), (6, -3))
    for px, py in patas:
        f.append(elipse(_n(x + m * px * e), _n(chan_y + py * e), _n(5 * e), _n(3.4 * e), f=BRANCO, s=LIÑA, sw=1))
    return f


def cadelo_nela(x, chan_y, alto, espello=False, pose="sentado", ollos="abertos", lingua=False, rabo=0):
    f = cachorro(x, chan_y, alto, cor="#a86a35", mancha="#704119", espello=espello, pose=pose,
                 ollos=ollos, lingua=lingua, colar="#d8342c", rabo=rabo)
    hx, hy = {"camina": (18, -31), "deitado": (15, -18), "sentado": (1, -36)}[pose]
    orella = [ruta("M-11 -9 C-22 -12 -22 8 -15 9 C-11 8 -11 -2 -11 -9 Z", f="#fdfaf4", s=LIÑA, sw=1.8)]
    return f + poner(poner(orella, dx=hx, dy=hy), e=alto / 54, dx=x, dy=chan_y, espello=espello)


def salon(y=70):
    f = fondo("#ffe0c7")
    for i in range(6):
        for j in range(4):
            f.append(elipse(9 + i * 27 + (j % 2) * 13, 8 + j * 16, 1.4, 1.4, f="#f3bf9d"))
    return f + chao(y, "#c88f5c", "#9c6a3f") + [ruta(f"M0 {y+14} L160 {y+14}", s="#9c6a3f55", sw=.8)]


def cadeira_lado(x, chan_y, w, h, cor="#b9773f"):
    """Silla de perfil: el respaldo a un lado, para que no parezca un estante."""
    a = chan_y - h * .45
    f = [rrect(x + w / 2 - 5, chan_y - h, 5, h, 2, f=cor, s=LIÑA, sw=1.5),
         rrect(x - w / 2 + 1, a, 5, chan_y - a, 1.5, f=cor, s=LIÑA, sw=1.5),
         rrect(x - w / 2 + 11, a, 4, chan_y - a - 5, 1.5, f="#96602f", s=LIÑA, sw=1.2),
         rrect(x - w / 2, a - 3, w, 6.5, 2, f=cor, s=LIÑA, sw=1.6)]
    return f + [rrect(x + w / 2 - 11, chan_y - h + 2, 8, 12, 3, f=cor, s=LIÑA, sw=1.4)]


def conto_017_s1_1():
    f = salon() + sombreiro_palla(24, 24)
    f += mesa(22, 88, 28, 24) + maza(22, 58.5, 5.5)
    f += p(NELA, 66, 93, 58, inclina=6, man_d=(95, 68), man_e=(53, 74), pe_d=(80, 90), mira=(1, .2), boca="aberta", ollos="grandes")
    f += man_aberta(96, 68, .27, NELA["pel"])
    f += gatiño_nela(128, 91, 34, pose="camina")
    for y in (70, 77, 84):
        f.append(ruta(f"M100 {y} L108 {y}", s="#a8703c", sw=1.4))
    return f


def conto_017_s1_2():
    f = salon() + caseta(143, 86, 28, 30) + cunca(142, 95, 17)
    f += cadeira_lado(98, 91, 46, 58)
    f += cadelo_nela(104, 91, 31, espello=True, pose="deitado")
    f += p(NELA, 40, 93, 58, inclina=5, man_e=(34, 66), man_d=(66, 68), pe_e=(27, 89), pe_d=(54, 91), mira=(1, .6), boca="aberta", ollos="risa", brazos="diante")
    f += man_aberta(33, 65, .25, NELA["pel"]) + man_aberta(67, 67, .25, NELA["pel"])
    for y in (72, 79, 86):
        f.append(ruta(f"M8 {y} L18 {y}", s="#a8703c", sw=1.4))
    return f


def conto_017_s1_3():
    f = salon() + fiestra(12, 8, 34, 28)
    f += sofa(100, 46, 48, 40, "#c97b5a")
    f += cadelo_nela(76, 92, 40, espello=True, pose="camina", ollos="pechados")
    f += p(AVOA, 122, 94, 86, cadeira=(120, 72), inclina=-7, pe_e=(106, 92), pe_d=(128, 92), man_e=(83, 71), mira=(-1, .7), cabeza=(-2, 1))
    f += frecha("M66 60 Q80 55 94 64", [(97, 67), (89.5, 65), (94.5, 59.5)])
    f += p(NELA, 34, 93, 56, mira=(1, .5), ollos="grandes", boca="o", man_e=(22, 80), man_d=(38.5, 65), brazos="arriba")
    return f


def conto_017_s1_4():
    f = salon(60) + alfombra(76, 84, 68, 14)
    f += p(AVOA, 136, 84, 78, mira=(-1, .7), cadeira=(136, 58), pe_e=(128, 82), pe_d=(144, 82), man_e=(128, 55), man_d=(144, 55), ollos="risa")
    f += gatiño_nela(95, 92, 42, pose="camina", ollos="pechados")
    f += p(NELA, 52, 94, 62, cadeira=(50, 83), inclina=6, pe_e=(36, 92), pe_d=(68, 92), man_d=(80, 70), man_e=(48, 76), mira=(1, .5), ollos="abertos")
    f += man_aberta(84, 70, .24, NELA["pel"])
    f += golpes(112, 60, 5, "#a8703c", 4, -150, -30)
    return f


def conto_017_s1_5():
    f = salon(72) + fiestra(122, 8, 30, 26)
    f += sofa(94, 40, 52, 46, "#c97b5a")
    av = dict(AVOA, lentes=False)
    f += p(av, 116, 95, 84, cadeira=(114, 76), inclina=-19, pe_e=(104, 93), pe_d=(126, 93), ollos="risa", mira=(-.4, 0), man_d=(112, 72), man_e=(94, 72))
    for cx, cy in ((90.5, 38.5), (100.5, 36.5)):
        f.append(elipse(cx, cy, 4.6, 4.4, s="#8a5a2b", sw=1.2))
    f.append(ruta("M95 38 L96 37", s="#8a5a2b", sw=1.2))
    f += [rrect(44, 82, 40, 10, 5, f="#7cc6b8", s=LIÑA, sw=1.5), rrect(47, 74, 34, 9, 4.5, f="#f2b92c", s=LIÑA, sw=1.5)]
    f += p(NELA, 62, 75, 56, inclina=4, man_d=(86, 45), man_e=(54, 58), mira=(1, 0), ollos="abertos")
    f += man(( 86, 45), NELA["pel"], 3.2)
    f += cunca(38, 96, 16, auga=True) + cadelo_nela(17, 96, 27, pose="deitado", lingua=True)
    f += gatiño_nela(140, 95, 27, espello=True, pose="enroscado", ollos="pechados")
    f += golpes(140, 80, 5, "#a8703c", 3, -130, -50)
    return f


# ============================================================ 057 · Alba
ALBA = dict(pel="#f4c49c", pelo="coletas", cor_pelo="#7a3f1d", roupa="#ffd12e", abrigo=True,
            pantalon="#3c5a80", botas="#3f9a4e", lazo="#e2574c")
PAPA = dict(tipo="adulta", pel="#e9ad84", pelo="curto", cor_pelo="#4a2c1a", barba=True,
            roupa="#2f6fc4", pantalon="#4b5563", zapatos="#3b2a20")
XENTE = (dict(tipo="adulta", pelo="mono", cor_pelo="#6b4a3a", roupa="#b9a7c9", pantalon="#6b7280"),
         dict(tipo="adulta", pel="#b9805a", pelo="curto", cor_pelo="#241712", roupa="#a9bfa0", pantalon="#6b7280"),
         dict(tipo="adulta", pelo="melena", cor_pelo="#c9a05a", roupa="#d9a9a0", pantalon="#6b7280"))
BOTON = (94, 46)


def mochila(x, y, t=1.0):
    return poner([rrect(-12, -2, 24, 26, 8, f="#7c4dbb", s=LIÑA, sw=1.6), rrect(-8, 10, 16, 11, 3, f="#9a6fd4", s=LIÑA, sw=1.3)], e=t, dx=x, dy=y)


def poste(aceso=False):
    return barra(BOTON[0], 8, 88) + boton_parada(*BOTON, aceso)


def conto_057_s1_1():
    f = bus_interior()
    for x in (4, 56, 108):
        f += xanela_bus(x, 14, 46, 34)
    f += p(XENTE[0], 118, 94, 74, mira=(-.5, 0)) + p(XENTE[2], 146, 94, 78, mira=(-1, 0))
    f += poste()
    f += p(PAPA, 30, 94, 84, mira=(1, .6), man_d=(46, 58))
    f += p(ALBA, 64, 95, 57, man_d=(BOTON[0] - 8, 53), braco=1.45, mira=(1, -1), ollos="grandes", boca="aberta")
    f += dedo((BOTON[0] - 8, 53), (BOTON[0] - 2.6, 48), ALBA["pel"])
    f += lua_icona(121, 92, 36, brazo_e=25, brazo_d=-25) + mochila(121, 77, 1.05)
    return f


def conto_057_s1_2():
    f = bus_interior()
    for x in (4, 56, 108):
        f += xanela_bus(x, 14, 46, 34)
    f += barra(152, 8, 88) + boton_parada(152, 22)
    f += p(dict(XENTE[1], chaleco="#8a5a2b", barriga=7), 72, 95, 82, man_e=(62, 66), man_d=(82, 66), mira=(1, -.3))
    f += p(XENTE[0], 106, 95, 74, mira=(1, 0)) + mochila(110, 50, 1.05)
    f += p(XENTE[2], 137, 95, 76, mira=(-1, 0), man_e=(124, 68))
    f += [rrect(119, 52, 7, 26, 3.5, f="#e0a85a", s=LIÑA, sw=1.5), ruta("M120 58 L125 55 M120 64 L125 61", s="#a8703c", sw=1.3),
          rrect(115, 66, 15, 18, 2, f="#f7f3e3", s=LIÑA, sw=1.5)]
    f += man((124, 68), "#f6c39a", 3.2)
    # de puntillas: las punteras en el suelo y los talones levantados
    alba = dict(ALBA, botas=None, zapatos=None, pantalon="#3c5a80")
    f += p(alba, 28, 85, 57, man_d=(32, 62), man_e=(17, 66), mira=(1, -1), ollos="preocupado", boca="o", brazos="detras")
    verde = [dict(g, f=ALBA["botas"]) if g.get("f") == "#e2574c" else g for g in BOTA_BASE]
    f += xirar(verde, 34, 18.5, 91, .68) + xirar(verde, 38, 30, 91, .68)
    f += [ruta("M10 95.5 L46 95.5", s="#4b5563", sw=1.6)]
    f += brazo((34, 55), (58, 54), (54, 33), ALBA["roupa"], .68, ALBA["pel"])
    f += dedo((54, 33), (57, 26), ALBA["pel"])
    return f


def conto_057_s1_3():
    f = bus_interior()
    f += xanela_bus(52, 12, 62, 50, [rrect(52, 48, 62, 14, 0, f="#c9bda6")] + panaderia(68, 58, 40, 38))
    f += xanela_bus(126, 12, 30, 38)
    f += asento(28, 94, 30, h=54)
    f += p(ALBA, 28, 94, 58, cadeira=(30, 76), pe_e=(28, 91), pe_d=(44, 91), man_e=(29, 74), man_d=(40, 75), mira=(1, -.2), ollos="pensa", boca="recta")
    f += lua_icona(61, 72, 32, brazo_e=10, brazo_d=-50) + [rrect(48, 71, 30, 5, 2, f="#44606e", s=LIÑA, sw=1.3)]
    chofer = dict(PAPA, barba=False, cor_pelo="#3a2418", pel="#c98b5e", roupa="#5f7d95")
    f += asento(144, 94, 22, "#374151", 44)
    f += p(chofer, 144, 96, 78, cadeira=(144, 76), pe_e=(134, 93), pe_d=(148, 93), man_e=(126, 66), man_d=(142, 66), inclina=-3, mira=(-1, 0))
    f += [ruta("M130.5 36 C130 24 152 24 151.5 36 Z", f="#24477a", s=LIÑA, sw=1.5), ruta("M131 35.5 L124 38.5 L134 38.5 Z", f="#1b355c", s=LIÑA, sw=1.3),
          elipse(140, 31, 2, 2, f="#ffd23f", s=LIÑA, sw=.8)]
    f += volante(132, 68, 11) + man((123, 64), chofer["pel"], 3) + man((141, 64), chofer["pel"], 3)
    return f


def conto_057_s1_4():
    f = bus_interior()
    f += xanela_bus(4, 12, 74, 54, [rrect(4, 52, 74, 14, 0, f="#c9bda6")] + fonte(28, 64, 42, 1, alto=44))
    f += [rrect(112, 10, 46, 78, 3, f="#bfe6f5", s="#44606e", sw=3), rrect(113, 76, 44, 11, 0, f="#c9bda6")]
    f += p(XENTE[0], 145, 86, 66, mira=(1, 0), man_d=(153, 62))
    f += [rrect(148, 61, 10, 12, 2, f="#e2574c", s=LIÑA, sw=1.4)]
    f += p(XENTE[1], 123, 92, 70, mira=(1, 0), man_d=(134, 66), pe_d=(134, 86))
    f += [rrect(129, 66, 11, 13, 2, f="#f2b92c", s=LIÑA, sw=1.4)]
    f += p(PAPA, 98, 95, 82, mira=(-1, .3))
    f += p(ALBA, 70, 95, 58, man_e=(52, 57), mira=(-1, -.3), ollos="grandes", boca="aberta", inclina=-1)
    # el brazo pasa por delante de la coleta y el dedo llega a la fuente
    f += brazo((64, 64.5), (57, 66), (50, 55), ALBA["roupa"], .68, ALBA["pel"])
    f += dedo((50, 55), (42, 51), ALBA["pel"], 2.8)
    return f


def conto_057_s1_5():
    f = bus_interior()
    luna = [rrect(8, 44, 64, 16, 0, f="#c9bda6")] + fonte(17, 48, 15, 1, alto=20) + portal(35, 60, 17, 32)
    f += xanela_bus(6, 12, 62, 48, [rrect(6, 44, 62, 16, 0, f="#c9bda6")] + fonte(17, 50, 15, 1, alto=20) + portal(35, 60, 17, 32)) + limpaparabrisas(62, 59, 1.0)
    f += xanela_bus(112, 14, 44, 34) + asento(136, 94, 30, h=44)
    f += poste(aceso=True)
    f += p(ALBA, 66, 95, 58, man_d=(BOTON[0] - 8, 53), braco=1.3, mira=(1, -.6), ollos="risa", boca="aberta", inclina=1)
    f += dedo((BOTON[0] - 8, 53), (BOTON[0] - 1.5, 47.5), ALBA["pel"])
    f += p(PAPA, 128, 96, 84, mira=(-1, .5), man_e=(110, 52), ollos="risa")
    f += man((110, 52), PAPA["pel"], 3.6) + dedo((110, 52), (110, 44), PAPA["pel"], 3.4)
    return f


def conto_057_s1_6():
    f = bus_interior()
    fora = [rrect(6, 48, 62, 14, 0, f="#c9bda6")] + panaderia(10, 58, 36, 34) + fonte(59, 47, 12, 1, alto=14)
    f += xanela_bus(6, 14, 62, 48, fora)
    f += xanela_bus(112, 14, 44, 34)
    f += poste()
    f += p(PAPA, 122, 96, 84, man_e=(105, 49), mira=(-1, .7), ollos="grandes", boca="o")
    f += dedo((105, 49), (97, 46), PAPA["pel"], 3.4)
    f += p(ALBA, 68, 95, 58, man_d=(101, 54), braco=1.75, man_e=(58, 78), mira=(1, -.8), ollos="enfadado", boca="recta", inclina=2)
    f += man((105, 49), PAPA["pel"], 3.4) + man((102.5, 52.5), ALBA["pel"], 3.4)
    f += asento(142, 94, 28, h=36) + lua_icona(142, 80, 36, brazo_e=130, brazo_d=-10)
    return f


# ============================================================ 097 · Roque
ROQUE = dict(pel="#f7c9a4", pelo="curto", cor_pelo="#c8521c")
PIXAMA = dict(ROQUE, roupa="#3f86c9", pantalon="#2f6aa6", curtas=True, manga_curta=True, zapatos=None)
VESTIDO = dict(ROQUE, roupa="#e8793a", pantalon="#4f8a4a", zapatos=None)
AMARELO_A = "#f2b92c"
BOTA = "#e2574c"


def cuarto(y=70):
    return fondo("#dfe2f6") + chao(y, "#dcb98f", "#a8825a")


def chuvia(x, y, w, h):
    f = fiestra(x, y, w, h, "#9fb4cc", noite=True)
    for j in range(int((h - 10) // 9) + 1):
        for i in range(int((w - 8) // 11) + 1):
            xx, yy = x + 6 + i * 11 + (j % 2) * 4, y + 3 + j * 9
            if xx < x + w - 2 and yy + 5 < y + h - 8:
                f.append(ruta(f"M{xx} {yy} L{xx-2} {yy+5}", s="#eaf4ff", sw=1.1))
    f += [elipse(_n(x + w * .28), y + h - 5, _n(w * .2), 3, f="#5f8fc0"), elipse(_n(x + w * .72), y + h - 6, _n(w * .18), 2.6, f="#5f8fc0")]
    return f


def cama(x, y, w, chan_y):
    return [rrect(x, y - 16, 7, chan_y - y + 16, 2, f="#9a6a42", s=LIÑA, sw=1.4),
            rrect(x + w - 7, y - 10, 7, chan_y - y + 10, 2, f="#9a6a42", s=LIÑA, sw=1.4),
            rrect(x + 3, y, w - 6, 14, 5, f="#8fa8e0", s=LIÑA, sw=1.6), rrect(x + 3, y + 9, w - 6, 7, 2, f="#f7f3e3", s=LIÑA, sw=1.3)]


def conto_097_s1_1():
    f = cuarto() + chuvia(10, 8, 44, 40)
    f += [rrect(128, 18, 28, 54, 1, f="#c98d57", s=LIÑA, sw=1.6), elipse(133, 46, 2, 2, f="#ffd23f", s=LIÑA, sw=1)]
    f += xersei(22, 68, .8) + perna_pantalon(44, 70, .75) + calcetin(22, 92, .8)
    f += bota(44, 94, .65, BOTA, espello=True)
    f += p(PIXAMA, 72, 94, 62, pe_d=(75, 80), pe_e=(69, 92), man_e=(53, 62), man_d=(90, 62), mira=(1, .8), ollos="risa", boca="aberta", inclina=-2)
    # la pierna derecha dobla la rodilla y baja dentro de la bota; la bota tapa el pie hasta el talón
    f += _tubo((75, 78), (91, 67), (93.5, 84), ROQUE["pel"], 5) + _tubo((75, 78), (80, 74), (84, 72.5), PIXAMA["pantalon"], 6.2)
    f += bota(93, 94, .7, BOTA)
    f += frecha("M108 64 Q104 68 101 74", [(99, 78), (99, 71.5), (105, 74)], "#6b5aa8", 1.6)
    f += lua_icona(136, 92, 38, pose="salto", cola="alta", brazo_e=60, brazo_d=-100)
    for y in (74, 81, 88):
        f.append(ruta(f"M113 {y} L120 {y}", s="#8a7aa8", sw=1.4))
    return f


def conto_097_s1_2():
    f = cuarto(66) + chuvia(8, 8, 34, 30)
    f += [rrect(126, 12, 28, 54, 1, f="#c98d57", s=LIÑA, sw=1.6), elipse(131, 40, 2, 2, f="#ffd23f", s=LIÑA, sw=1)]
    f += alfombra(66, 86, 58, 12, "#b9a7e0", "#8a74c0")
    f += p(PIXAMA, 50, 95, 62, cadeira=(52, 82), inclina=9, pe_e=(32, 90), pe_d=(73, 85), man_e=(88, 89), braco=1.6, man_d=(88, 81), mira=(1, .8), ollos="grandes", boca="o")
    # la misma bota de p1, tumbada: la boca hacia Roque, la puntera arriba y el pie descalzo saliendo
    f += xirar(BOTA_BASE, -90, 99, 85.5, .7)
    f += [elipse(85, 85.5, 2.2, 3.8, f="#9c2f28", s=LIÑA, sw=1), elipse(80, 85.5, 6, 3.2, f=ROQUE["pel"], s=LIÑA, sw=1.2)]
    f += man((89, 81), ROQUE["pel"], 2.7) + man((89, 90), ROQUE["pel"], 2.7)
    f += golpes(94, 72, 7, "#5a4a8a", 5, -140, -20)
    f += lua_icona(140, 94, 36, brazo_d=155, brazo_e=10, ollos="contentos")
    return f


def conto_097_s1_3():
    f = cuarto(78) + chuvia(6, 6, 30, 26)
    f += [rrect(46, 30, 6, 58, 2, f="#9a6a42", s=LIÑA, sw=1.4), rrect(151, 20, 7, 68, 2, f="#9a6a42", s=LIÑA, sw=1.4),
          rrect(49, 44, 104, 36, 5, f="#c3d2f4", s=LIÑA, sw=1.6), rrect(49, 78, 104, 8, 2, f="#8fa8e0", s=LIÑA, sw=1.4),
          rrect(134, 36, 18, 12, 5, f=BRANCO, s=LIÑA, sw=1.4)]
    f += perna_pantalon(62, 50, 1.0, "#4f8a4a") + xersei(84, 51, .68) + calcetins_rolo(104, 64, 1.05)
    f += bota(118, 74, .9, BOTA, espello=True) + bota(127, 74, .9, BOTA) + abrigo_roupa(142, 50, .6, AMARELO_A)
    f += lua_icona(143, 38, 30, brazo_e=10, brazo_d=-10)
    f += p(PIXAMA, 22, 95, 60, man_d=(39, 64), man_e=(12, 74), mira=(1, .2), ollos="risa", boca="aberta")
    f += calcetins_rolo(42, 61, .85) + man((39, 66), ROQUE["pel"], 3)
    return f


def conto_097_s1_4():
    f = cuarto() + chuvia(110, 6, 34, 30)
    f += cama(6, 66, 150, 92)
    f += bota(116, 66, 1.0, BOTA, espello=True) + bota(128, 66, 1.0, BOTA) + abrigo_roupa(94, 46, .75, AMARELO_A)
    f += lua_icona(147, 67, 34, brazo_e=10, brazo_d=-10)
    f += p(VESTIDO, 46, 95, 64, cadeira=(44, 70), inclina=5, pe_e=(30, 91), pe_d=(72, 72), calcetins="#e2574c",
           raias_calcetin=BRANCO, man_e=(66, 68), man_d=(71, 66), braco=1.15, mira=(1, .8), ollos="risa", boca="aberta")
    f += golpes(30, 94, 6, "#a8825a", 3, -170, -110)
    return f


def conto_097_s1_5():
    f = cuarto(72) + cama(100, 58, 58, 88)
    f += percheiro(6, 20, 52) + gorro_la(15, 40, 1.0) + bufanda_lunares(33, 27, 1.0) + luvas(51, 30, 1.0)
    r = dict(VESTIDO, roupa=AMARELO_A)
    f += p(r, 76, 95, 64, man_d=(79, 65), man_e=(69, 76), mira=(0, -.6), ollos="risa", cabeza=(0, -1.5))
    f += [ruta("M76 61 L76 80", s="#6b7280", sw=1.6), rrect(74.4, 62.5, 3.4, 5, 1, f="#9ca3af", s=LIÑA, sw=.9)] + man((80, 66), ROQUE["pel"], 3)
    # los calcetines van por dentro: solo asoma la raya por arriba de la bota
    for x in (71, 81):
        f += [rrect(x - 3.4, 81, 6.8, 4.5, 1, f="#e2574c", s=LIÑA, sw=1), ruta(f"M{x-3} 82.6 L{x+3} 82.6", s=BRANCO, sw=1.3)]
    f += bota(70.5, 96, .65, BOTA, espello=True) + bota(81.5, 96, .65, BOTA)
    f += golpes(76, 31, 6, "#f2b92c", 5, -160, -20)
    return f


def conto_097_s1_6():
    f = cuarto(74)
    rua = [rrect(78, 4, 80, 86, 0, f="#b9cbe0"), ruta("M78 66 L158 40 L158 90 L78 90 Z", f="#b8b0a4", s=LIÑA, sw=1.3),
           elipse(140, 76, 13, 3.6, f="#5f8fc0"), elipse(104, 72, 8, 2.6, f="#5f8fc0"), elipse(136, 58, 8, 2.4, f="#5f8fc0")]
    rua += [rrect(84, 30, 36, 22, 5, f="#d8476b", s=LIÑA, sw=1.5)] + [rrect(87 + k * 11, 34, 8, 8, 1.5, f="#dff3fa", s=LIÑA, sw=1) for k in range(3)]
    rua += [elipse(92, 53, 4, 4, f=NEGRO), elipse(112, 53, 4, 4, f=NEGRO), rrect(126, 22, 2, 30, 1, f="#6b7280"), rrect(122, 18, 10, 8, 2, f="#2f6fc4", s=LIÑA, sw=1)]
    for x, y, c in ((134, 55, "#57b38a"), (143, 52, "#e8793a"), (152, 49, "#7c4dbb")):
        rua += persoa(x, y, 22, tipo="adulta", roupa=c, zapatos="#3b2a20")
    rua += [ruta("M134 22 C134 12 156 12 156 22 Z", f="#ffd12e", s=LIÑA, sw=1.3), ruta("M145 22 L145 37", s=LIÑA, sw=1.4)]
    rua += cachorro(148, 72, 16, espello=True)
    f += rua
    f += [rrect(74, 2, 6, 92, 1, f="#c98d57", s=LIÑA, sw=1.5), rrect(74, 0, 84, 6, 1, f="#c98d57", s=LIÑA, sw=1.5),
          rrect(76, 88, 82, 6, 1, f="#a8703c", s=LIÑA, sw=1.5)]
    r = dict(VESTIDO, roupa=AMARELO_A, abrigo=True, botas=BOTA)
    f += p(r, 18, 95, 60, cadeira=(16, 81), inclina=5, pe_e=(6, 91), pe_d=(27, 93), man_d=(35, 82), man_e=(14, 82), mira=(1, .6), ollos="risa", boca="aberta")
    # la fila de Roque: primero los calcetines verdes de Lúa, después sus botas rojas
    f += calcetin(38, 91, .65, "#57b38a") + calcetin(47, 91, .65, "#57b38a") + man((35, 83), ROQUE["pel"], 3)
    f += bota(57, 94, .55, BOTA) + bota(68, 94, .55, BOTA)
    x, y, a = 110, 90, 54
    f += lua_icona(x, y, a, pose="de_pe", brazo_e=30, brazo_d=-70)
    ax, ay = lp(x, y, a, 10, 28, "de_pe")
    ex, ey = lp(x, y, a, 38, 38, "de_pe")
    f += [ruta(f"M{ax} {ay} L{ex} {ey}", s=LUA_PERFIL, sw=6.4), ruta(f"M{ax} {ay} L{ex} {ey}", s=LUA_CORPO, sw=4.4)]
    # botas puestas y, ENCIMA de las botas, los calcetines
    for bx, by, m in ((lp(x, y, a, -14, 49, "de_pe")[0], 92, True), (ex + 1, ey + 5, False)):
        f += bota(bx, by, .8, BOTA, espello=m)
        f += calcetin(bx + (-.6 if m else .6), by - 3.4, .74, "#57b38a", BRANCO, espello=m)
    return f


# ============================================================ 137 · Xiana
XIANA = dict(tipo="maior", pel="#f1bb90", pelo="trenza", cor_pelo="#2e1d12", roupa="#3f9a5c",
             vestido=True, zapatos="#ffffff", lazo="#f2b92c")
SEÑOR = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#8a8a8a", roupa="#c9956a",
             pantalon="#4b5563", zapatos="#3b2a20", sombreiro="#7a4a24")
GALLETA = "#e0a050"


def rua_vella(y=72):
    f = fondo("#bfe3f2") + chao(y, "#c9c0ae", "#8f8675")
    for j, yy in enumerate((y + 7, y + 16, y + 24)):
        for i in range(7):
            f.append(ruta(f"M{4+i*22+(j%2)*11} {yy} L{14+i*22+(j%2)*11} {yy}", s="#a89f8c", sw=1))
    return f


def casa_pedra(x, w, h, base, cor="#ded3bd"):
    f = [rrect(x, base - h, w, h, 0, f=cor, s=LIÑA, sw=1.5), poli([(x - 2, base - h), (x + w / 2, base - h - 9), (x + w + 2, base - h)], f="#c8553d", s=LIÑA, sw=1.4)]
    for i in range(int(w // 16)):
        f.append(rrect(x + 5 + i * 16, base - h + 8, 8, 11, 2, f="#7fa8c4", s=LIÑA, sw=1.2))
    return f


def sostido(aspecto, x, y):
    """Los dos puños encima de lo que sostienen."""
    return man(x, aspecto["pel"], 3) + man(y, aspecto["pel"], 3)


def banda(p, graos):
    """La pulsera: una banda roja estrecha atravesada en la muñeca."""
    c, s = math.cos(math.radians(graos)), math.sin(math.radians(graos))
    d = f"M{_n(p[0]+s*2.6)} {_n(p[1]-c*2.6)} L{_n(p[0]-s*2.6)} {_n(p[1]+c*2.6)}"
    return [ruta(d, s=LIÑA, sw=2.8), ruta(d, s="#e2223a", sw=1.8)]


def xiana(x, chan_y, alto, **kw):
    """Xiana y, aparte, su brazo izquierdo con la pulsera, para pintarlo encima."""
    corpo = p(XIANA, x, chan_y, alto, **kw)
    P, T, R, A, B = MEDIDAS["maior"]
    e = alto / (P + T + 2 * R - 2)
    sx, sy = x + kw.get("inclina", 0.0), chan_y - (P + T) * e
    B = B * e * kw.get("braco", 1.0)
    a = (sx + (A * .36 - 1) * e, sy + 5.5 * e)
    b = kw.get("man_d") or (sx + (A * .36 + 6) * e, sy + 5 * e + B * .9)
    m, b = _dobrar(a, b, B, 1 if b[1] > a[1] - 4 * e else -1)
    # segunda mitad del brazo (de la curva a-m-b)
    am, mb = ((a[0] + m[0]) / 2, (a[1] + m[1]) / 2), ((m[0] + b[0]) / 2, (m[1] + b[1]) / 2)
    medio = ((am[0] + mb[0]) / 2, (am[1] + mb[1]) / 2)
    dx, dy = b[0] - m[0], b[1] - m[1]
    d = math.hypot(dx, dy) or 1
    dx, dy = dx / d, dy / d
    cx, cy = b[0] - dx * 4, b[1] - dy * 4
    banda = f"M{_n(cx-dy*2.6)} {_n(cy+dx*2.6)} L{_n(cx+dy*2.6)} {_n(cy-dx*2.6)}"
    diante = brazo(medio, mb, b, XIANA["roupa"], e, XIANA["pel"]) + [ruta(banda, s=LIÑA, sw=2.8), ruta(banda, s="#e2223a", sw=1.8)]
    return corpo, diante


def conto_137_s1_1():
    f = rua_vella() + casa_pedra(2, 36, 46, 72) + casa_pedra(126, 32, 52, 72, "#d3c6ac")
    corpo, brazo_e = xiana(66, 95, 64, pe_e=(50, 92), man_e=(47, 73), man_d=(85, 73), mira=(-1, .4), inclina=-4, ollos="pensa", boca="sorriso")
    f += corpo + mapa(45, 62, 40, 27) + man((47, 73), XIANA["pel"], 3) + brazo_e
    f += frecha("M62 66 Q70 63 75 66", [(78.5, 68), (72.5, 68), (75.5, 63)], "#e2574c", 1.6)
    f += frecha("M44 44 Q30 40 22 52", [(20, 56), (19, 49), (26, 52)], "#3f6fb0")
    f += lua_icona(120, 94, 44, brazo_e=10, brazo_d=-100, longo_brazo=44)
    f += frecha("M136 72 L150 72", [(155, 72), (148, 68.5), (148, 75.5)])
    return f


def vasoira(x, y, chan_y):
    return [ruta(f"M{x} {y} L{x} {chan_y-12}", s="#8a5a2b", sw=2.6),
            ruta(f"M{x-6} {chan_y} L{x-3} {chan_y-13} L{x+3} {chan_y-13} L{x+6} {chan_y} Z", f="#e8c36a", s=LIÑA, sw=1.3),
            ruta(f"M{x-2} {chan_y-10} L{x-3} {chan_y-1} M{x+2} {chan_y-10} L{x+3} {chan_y-1}", s="#a8824a", sw=.9)]


def conto_137_s1_2():
    f = rua_vella(76)
    f += [rrect(0, 4, 48, 72, 0, f="#d3c6ac", s=LIÑA, sw=1.5), rrect(8, 30, 34, 46, 2, f="#5a4334", s=LIÑA, sw=1.5),
          rrect(5, 22, 40, 9, 2, f="#e2574c", s=LIÑA, sw=1.4), rrect(118, 2, 42, 74, 0, f="#e6dcc6", s=LIÑA, sw=1.5),
          rrect(130, 12, 16, 20, 2, f="#7fa8c4", s=LIÑA, sw=1.3)]
    for x in (13, 25, 37):
        f += vasoira(x, 34, 74)
    f += [ruta("M48 16 Q84 26 118 18", s=LIÑA, sw=1.1)] + calcetin(100, 34, 1.4, "#e2574c", BRANCO)
    corpo, brazo_e = xiana(78, 95, 64, man_e=(68, 76), man_d=(96, 66), mira=(1, -.2), ollos="preocupado", boca="o")
    f += corpo + brazo_e + virar(mapa(56, 74, 24, 18), 68, 83) + man((68, 75), XIANA["pel"], 3)
    f += cachorro(137, 94, 36, cor="#d99a4e", mancha="#a8703c", espello=True, ollos="pechados", lingua=True)
    f += golpes(126, 66, 5, "#8f8675", 3, -160, -90)
    f += lua_icona(34, 95, 36, brazo_d=40, brazo_e=10, ollos="pechados", cabeza=-6)
    return f


def espiral(x, y, r=4):
    return [elipse(x, y, r, r, f=BRANCO, s=LIÑA, sw=1),
            ruta(f"M{x} {y} Q{x+r*.4} {y-r*.5} {x+r*.6} {y} Q{x+r*.6} {y+r*.8} {x-r*.2} {y+r*.7} Q{x-r} {y+r*.4} {x-r*.8} {y-r*.4} Q{x-r*.3} {y-r} {x+r*.6} {y-r*.7}", s=NEGRO, sw=.9)]


def conto_137_s1_3():
    f = rua_vella() + nube_ceo(138, 14, 1.1)
    f += casa_pedra(2, 40, 40, 72)
    f += [poli([(4, 44), (40, 44), (44, 54), (0, 54)], f="#ffffff", s=LIÑA, sw=1.3)]
    for k in range(4):
        f.append(poli([(6 + k * 9, 44), (10 + k * 9, 44), (9 + k * 10, 54), (4 + k * 10, 54)], f="#e2574c"))
    for x, c in ((110, "#b9a7c9"), (124, "#a9bfa0"), (154, "#d9a9a0")):
        f += persoa(x, 76, 40, tipo="adulta", roupa=c, pantalon="#8a8a96", mira=(-1, 0))
    f += bicicleta(136, 90, 1.0)
    f += virar(mapa(55, 10, 42, 27), 76, 23.5)
    corpo, brazo_e = xiana(76, 92, 64, man_e=(60, 40), man_d=(93, 40), pe_e=(74, 89), pe_d=(86, 82), ollos="risa", boca="aberta", brazos="detras")
    f += corpo + man((60, 37), XIANA["pel"], 3) + man((93, 40), XIANA["pel"], 3) + banda((90.3, 42.6), 45)
    for d in ("M52 70 Q46 80 56 88", "M100 66 Q108 76 98 86", "M60 96 Q76 100 92 96"):
        f.append(ruta(d, s="#5f574a", sw=1.4))
    x, y, a = 30, 95, 38
    f += lua_icona(x, y, a, brazo_e=75, brazo_d=-75, cabeza=7)
    for lx in (-4, 18):
        f += espiral(*lp(x, y, a, lx, -45), 2.8)
    return f


def conto_137_s1_4():
    f = rua_vella(74) + casa_pedra(4, 58, 56, 74)
    f += torre_reloxo(139, 74, 58, 22) + letreiro(34, 38, "peixe", 34, 22)
    corpo, brazo_e = xiana(76, 95, 62, man_e=(57, 54), man_d=(96, 72), mira=(-1, -.9), ollos="grandes", boca="aberta")
    f += corpo
    f += dedo((57, 54), (51, 48), XIANA["pel"])
    f += mapa(94, 60, 56, 37) + brazo_e
    f += lua_icona(28, 95, 36, brazo_e=10, brazo_d=-120, ollos="abertos")
    return f


def conto_137_s1_5():
    f = rua_vella()
    f += casa_pedra(2, 36, 44, 72)
    # medio borde de la fuente, con su chorro, asomando por detrás de la esquina
    f += fonte(128, 78, 34, 1, alto=46) + muro_pedra(128, 8, 32, 70)
    f += [rrect(40, 82, 44, 12, 2, f="#b9b3a6", s=LIÑA, sw=1.4)]
    corpo, brazo_e = xiana(80, 95, 64, man_e=(63, 74), man_d=(100, 53), mira=(1, .2), ollos="abertos", boca="sorriso")
    f += corpo + mapa(26, 62, 52, 33)
    e = 64 / 97
    hombro = (80 - 8.7 * e, 95 - 62 * e + 5.5 * e)
    f += brazo(hombro, (59, 63), (56, 78), XIANA["roupa"], e, XIANA["pel"])
    f += dedo((56, 78.5), (49, 83), XIANA["pel"], 3) + brazo_e
    f += golpes(100, 52, 7, "#e2223a", 4, -120, -10)
    f += frecha("M92 92 Q128 94 138 80", [(141, 75), (134, 79), (141, 84)], "#e2574c", 3)
    return f


def galleta(x, y, t=.55):
    return peixe(x, y, t, GALLETA)


def conto_137_s1_6():
    f = rua_vella(68) + casa_pedra(2, 34, 34, 68) + casa_pedra(126, 32, 40, 68, "#d3c6ac")
    f += fonte(48, 80, 50, 2, alto=44)
    corpo, brazo_e = xiana(90, 92, 64, pe_e=(80, 86), pe_d=(100, 84), man_e=(76, 66), man_d=(106, 68), mira=(0, .8), ollos="risa", boca="aberta")
    f += corpo
    f += [rrect(75, 49 + 4, 30, 5, 1, f="#c98d57", s=LIÑA, sw=1.2)] if False else []
    f += [poli([(74, 60), (78, 52), (102, 52), (106, 60)], f="#a8703c", s=LIÑA, sw=1.3), rrect(74, 60, 32, 14, 2, f="#c98d57", s=LIÑA, sw=1.5)]
    f += galleta(83, 60, .6) + galleta(95, 57, .6) + galleta(99, 63, .5) + man((75, 68), XIANA["pel"], 3) + man((106, 68), XIANA["pel"], 3) + banda((102.3, 68), 0)
    f += golpes(90, 89, 6, "#5f574a", 5, 20, 160)
    x, y, a = 134, 96, 52
    f += lua_icona(x, y, a, brazo_e=130, brazo_d=-20, ollos="contentos")
    for lx, ly in ((-22, -28), (-14, -24), (16, -27), (25, -31), (-28, -33)):
        cx, cy = lp(x, y, a, lx, ly)
        f.append(elipse(cx, cy, 1.5, 1.3, f=GALLETA, s=LIÑA, sw=.7))
    f += galleta(*lp(x, y, a, -38, -32), .6)
    return f


def conto_137_s1_7():
    f = rua_vella(74)
    f += [rrect(0, 18, 30, 56, 0, f="#e6dcc6", s=LIÑA, sw=1.4), poli([(0, 18), (15, 8), (32, 18)], f="#7a8aa8", s=LIÑA, sw=1.4),
          rrect(3, 38, 22, 20, 1, f="#fff6df", s=LIÑA, sw=1.2)]
    for k, c in enumerate(("#e2574c", "#3f86c9", "#57b38a", "#f2b92c", "#7c4dbb")):
        f.append(rrect(5 + k * 3.8, 44 + (k % 2) * 2, 3.4, 13 - (k % 2) * 2, .5, f=c, s=LIÑA, sw=.8))
    f += casa_pedra(126, 32, 44, 74) + [ruta("M142 30 L142 6", s=LIÑA, sw=1.5), ruta("M142 7 L156 10 L142 15 Z", f="#2f6fc4", s=LIÑA, sw=1)]
    for x, c in ((68, "#b9a7c9"), (80, "#a9bfa0")):
        f += persoa(x, 74, 30, tipo="adulta", roupa=c, pantalon="#8a8a96")
    f += bicicleta(76, 95, .75)
    f += [rrect(116, 34, 2.6, 44, 1, f="#6b7280", s=LIÑA, sw=.8)] + letreiro(117, 26, "estrela", 28, 22)
    f += p(SEÑOR, 40, 96, 82, man_e=(24, 66), man_d=(56, 66), mira=(.4, .8), ollos="preocupado", boca="recta")
    f += virar(mapa(18, 56, 44, 29, marca="estrela"), 40, 70.5) + sostido(SEÑOR, (19, 69), (61, 69))
    corpo, brazo_e = xiana(96, 95, 62, man_d=(116, 56), man_e=(82, 76), mira=(-.8, -.2), ollos="risa", boca="aberta")
    f += corpo + brazo_e + dedo((116, 56), (119, 44), XIANA["pel"])
    f += lua_icona(143, 95, 40, brazo_e=-25, brazo_d=25)
    f += [rrect(133, 82, 21, 11, 2, f="#c98d57", s=LIÑA, sw=1.3)] + galleta(139, 82, .5) + galleta(149, 81, .5)
    for px in (134, 153):
        f.append(elipse(px, 84, 3, 2.6, f=LUA_CLARO, s=LIÑA, sw=1.1))
    return f


# ============================================================ 177 · Ánxela
AZUL = "#2f6fd0"
ANXELA = dict(tipo="maior", pel="#f4c49c", pelo="melena", cor_pelo="#1f1a1a", roupa="#d8342c",
              pantalon="#33456b", zapatos="#5a3a2a")
IAGO = dict(tipo="maior", pel="#e9b184", pelo="rizos", cor_pelo="#e0b040", roupa="#3f9a4e",
            manga_curta=True, pantalon="#5a6f9a", zapatos=AZUL, sola=BRANCO, zapatos_d="#ffffff")
GUIA = dict(tipo="adulta", pel="#c98b5e", pelo="cola", cor_pelo="#3a2418", roupa="#f7f3e3",
            chaleco="#2f6fc4", pantalon="#6b6250", zapatos="#3b2a20")


def paseo(y=72):
    return fondo("#ffe6c4") + chao(y, "#a8c080", "#7c9a5c")


def capucha(x, chan_y, alto):
    """El bolsillo de la sudadera de Ánxela."""
    e = alto / 97
    return [ruta(f"M{_n(x-7*e)} {_n(chan_y-38*e)} L{_n(x+7*e)} {_n(chan_y-38*e)} L{_n(x+10*e)} {_n(chan_y-31*e)} L{_n(x-10*e)} {_n(chan_y-31*e)} Z", s=LIÑA, sw=1)]


def calcetin_iago(x, y):
    """La raya del calcetín del pie sin zapato."""
    return [ruta(f"M{x-4} {y} L{x+4} {y}", s="#e8793a", sw=1.6)]


def estatua(x, chan_y):
    c, s = "#b8b6b0", "#6b6963"
    return [rrect(x - 11, chan_y - 14, 22, 14, 1, f="#a8a49a", s=LIÑA, sw=1.4),
            ruta(f"M{x-7} {chan_y-14} L{x-5} {chan_y-34} L{x+5} {chan_y-34} L{x+8} {chan_y-14} Z", f=c, s=s, sw=1.5),
            elipse(x, chan_y - 40, 6, 6.4, f=c, s=s, sw=1.5), ruta(f"M{x-5} {chan_y-31} L{x-11} {chan_y-40}", s=c, sw=3.4)]


def museo(x, chan_y):
    f = [rrect(x, chan_y - 30, 34, 30, 0, f="#eee5d0", s=LIÑA, sw=1.4), poli([(x - 2, chan_y - 30), (x + 17, chan_y - 42), (x + 36, chan_y - 30)], f="#d9cdb4", s=LIÑA, sw=1.4)]
    for k in range(4):
        f.append(rrect(x + 4 + k * 7.6, chan_y - 27, 3.6, 27, 1, f="#c9bda6", s=LIÑA, sw=1))
    return f


def conto_177_s1_1():
    f = paseo() + casa(2, 72, 20, 32) + muro_pedra(52, 58, 108, 16)
    f += oliveira(94, 88, 82)
    f += p(GUIA, 27, 95, 84, man_d=(47, 50), man_e=(20, 66), mira=(1, .1), boca="aberta")
    f += p(ANXELA, 60, 96, 58, mira=(-1, -.6), ollos="grandes", boca="o", man_e=(54, 80), man_d=(68, 80)) + capucha(60, 96, 58)
    f += p(IAGO, 132, 92, 58, pe_d=(150, 78), man_e=(114, 66), man_d=(150, 62), mira=(-1, 0), boca="aberta", ollos="preocupado")
    f += calcetin_iago(147, 77)
    for d in ("M118 94 Q124 99 130 95", "M108 92 Q112 97 117 95"):
        f.append(ruta(d, s="#5a7a40", sw=1.4))
    return f


def _ys(g):
    """Las alturas que ocupa una forma."""
    if g["t"] == "elipse":
        return [g["cy"] - g["ry"], g["cy"] + g["ry"]]
    if g["t"] == "rrect":
        return [g["y"], g["y"] + g["h"]]
    if g["t"] == "poli":
        return [q[1] for q in g["p"]]
    return [float(v) for v in g["d"].replace("M", " ").replace("L", " ").replace("Q", " ").replace("C", " ").replace("Z", " ").split()][1::2]


def señor_plantado(x, y):
    return [ruta(f"M{x-9} {y} Q{x} {y-7} {x+9} {y} Z", f="#8a5a2b", s=LIÑA, sw=1.1)] + poner(
        [rrect(-4, -12, 8, 9, 2, f="#5f7d95", s=LIÑA, sw=1.1), elipse(0, -17, 5, 5, f="#f3c29c", s=LIÑA, sw=1.1),
         elipse(-2, -18, .9, .9, f=NEGRO), elipse(2, -18, .9, .9, f=NEGRO), ruta("M-1.6 -14.6 Q0 -13.4 1.6 -14.6", s=LIÑA, sw=.8),
         ruta("M-4 -10 L-8 -14 M4 -10 L8 -14", s="#5f7d95", sw=2)], dx=x, dy=y - 1)


def conto_177_s1_2():
    f = paseo() + muro_pedra(0, 60, 160, 14) + oliveira(130, 82, 46)
    f += pensa(74, 21, 46, 20)
    f += igrexa(54, 29, .95) + señor_plantado(96, 35)
    f += [poli([(66, 16), (77, 14), (78, 24), (68, 25)], f="#49a9e0", s=LIÑA, sw=1.1), ruta("M77 17 L85 21", s=LIÑA, sw=2),
          ruta("M68 17 Q62 12 66 24", s=LIÑA, sw=1.3), ruta("M87 23 L89 26 M84 24 L85 28 M89 20 L92 23", s="#2f8fd0", sw=1.4)]
    f += [elipse(48, 44, 2.4, 2.4, f=BRANCO, s="#8a94a6", sw=1)]
    f += p(dict(ANXELA, barriga=3), 42, 96, 58, man_d=(59, 60), man_e=(34, 78), cabeza=(0, 1), mira=(1, 0), ollos="pensa", boca="aberta")
    f += dedo((59, 60), (59, 52), ANXELA["pel"])
    f += p(IAGO, 110, 96, 58, mira=(-1, -.3), ollos="grandes", boca="o", man_e=(102, 80), man_d=(119, 80)) + calcetin_iago(115, 93)
    return f


def conto_177_s1_3():
    f = paseo() + oliveira(86, 82, 56) + estatua(146, 86)
    for x in (19, 49, 79):
        f += [elipse(x, 16, 14, 14, f=BRANCO, s="#8a94a6", sw=1.4)]
    f += pola(19, 16, 1.0) + igrexa(49, 20, .8) + zapato(79, 17, 1.0, AZUL)
    f += [elipse(48, 34, 2, 2, f=BRANCO, s="#8a94a6", sw=1)]
    f += p(ANXELA, 48, 96, 60, man_d=(60, 45), man_e=(39, 79), mira=(0, -.9), ollos="pensa", boca="recta", brazos="arriba") + capucha(48, 96, 60)
    f += p(IAGO, 114, 96, 60, man_e=(98, 70), man_d=(131, 70), pe_d=(128, 86), mira=(-1, -.2), boca="o", ollos="grandes")
    f += calcetin_iago(126, 85)
    return f


def conto_177_s1_4():
    f = paseo() + muro_pedra(0, 60, 160, 14)
    for d in ("M22 34 C10 6 64 0 82 14", "M40 38 C36 14 90 10 80 30", "M28 10 C50 2 80 4 96 20"):
        f.append(ruta(d, s="#c9a05a", sw=1.4))
    f += pola(17, 30, 1.1) + igrexa(38, 16, .85) + señor_plantado(62, 24) + pola(84, 14, 1.0) + igrexa(96, 40, .6) + señor_plantado(13, 58)
    f += p(ANXELA, 48, 96, 60, man_e=(30, 56), man_d=(68, 58), mira=(1, 0), boca="aberta", ollos="grandes") + capucha(48, 96, 60)
    f += golpes(29, 55, 6, "#a8703c", 4, 120, 240) + golpes(69, 57, 6, "#a8703c", 4, -60, 60)
    # los brazos de Iago: salen de sus hombros, doblan el codo y llegan a la cabeza
    f += p(IAGO, 104, 96, 60, man_e=(101, 72), man_d=(107, 72), mira=(0, .3), ollos="pechados", boca="o", brazos="detras")
    for l in (-1, 1):
        f += brazo((104 + l * 5, 62), (104 + l * 24, 68), (104 + l * 12.5, 51), IAGO["roupa"], .75, IAGO["pel"], curta=True)
    f += calcetin_iago(109, 93)
    x, y, a = 142, 95, 48
    f += lua_icona(x, y, a, ollos="pechados", mans=False, brazo_e=20, brazo_d=-20)
    for l in (-1, 1):
        ax, ay = lp(x, y, a, l * 19, -2)
        bx, by = lp(x, y, a, l * 25, -55)
        d = f"M{ax} {ay} Q{_n(bx+l*8)} {_n((ay+by)/2)} {bx} {by}"
        f += [ruta(d, s=LUA_PERFIL, sw=4.6), ruta(d, s=LUA_CORPO, sw=3), elipse(bx, by, 3.4, 3.4, f=LUA_CLARO, s=LUA_PERFIL, sw=1.2)]
    return f


def conto_177_s1_5():
    f = paseo(78) + oliveira(108, 92, 88)
    # plano cercano: Ánxela de cintura para arriba (las piernas quedan fuera)
    alto = 130
    e = alto / 97
    grande = p(ANXELA, 43, 100 + 30 * e, alto, man_e=(21, 91), man_d=(70, 90), mira=(.7, 1), ollos="abertos", boca="recta", braco=.9)
    # el cuerpo de la figura se sale por abajo: aquí va cortado a ras de página
    corpo = ruta("M33 58 Q43 53 53 58 L58 103 L28 103 Z", f=ANXELA["roupa"], s=LIÑA, sw=1.6)
    posto = False
    for g in grande:
        if max(_ys(g)) <= 104:
            f.append(g)
        elif not posto:
            f.append(corpo)
            posto = True
    f += man_aberta(78, 83, .9, ANXELA["pel"])
    for x, y in ((66, 58), (78, 54), (90, 58)):
        f += [elipse(x, y, 5.8, 5.8, f="#fff3b0", s="#f2b92c", sw=1.4)]
    f += igrexa(66, 60.5, .32) + pola(78, 54, .45) + arborino(90, 59, .45)
    f += golpes(78, 46, 3, "#f2b92c", 3, -40, 0) + golpes(78, 46, 3, "#f2b92c", 3, -180, -140)
    f += lua_icona(147, 97, 34, brazo_e=10, brazo_d=-10, espello=True)
    return f


def mans_gardando(x, y):
    return pola(x, y - 2, .9) + [ruta(f"M{x-12} {y+2} Q{x-6} {y+13} {x} {y+6} Q{x-5} {y+5} {x-12} {y+2} Z", f="#f4c49c", s=LIÑA, sw=1.1),
                                 ruta(f"M{x+12} {y+2} Q{x+6} {y+13} {x} {y+6} Q{x+5} {y+5} {x+12} {y+2} Z", f="#f4c49c", s=LIÑA, sw=1.1)]


def conto_177_s1_6():
    f = paseo(76)
    for x in (30, 70, 110):
        f += [elipse(x, 19, 18, 17, f=BRANCO, s="#8a94a6", sw=1.4)]
    f += arborino(23, 23, .85) + igrexa(38, 24, .6) + mans_gardando(70, 18) + arborino(110, 23, 1.05)
    f += muro_pedra(98, 72, 60, 18)
    f += p(ANXELA, 50, 96, 60, man_d=(67, 62), man_e=(40, 80), mira=(.5, 0), boca="aberta") + capucha(50, 96, 60)
    f += man_aberta(68, 59, .42, ANXELA["pel"], dedos=3)
    for k, x in enumerate((64, 68, 73)):
        f.append(elipse(x, 44 if k == 1 else 46, 1.3, 1.3, f="#f2b92c"))
    f += p(IAGO, 128, 96, 60, cadeira=(128, 72), pe_e=(116, 92), pe_d=(140, 92), man_e=(121, 72), man_d=(136, 72), mira=(-1, 0), ollos="grandes", boca="sorriso")
    f += calcetin_iago(140, 89)
    return f


def conto_177_s1_7():
    f = paseo(78) + muro_pedra(0, 62, 160, 18) + oliveira(128, 72, 62)
    f += [ruta("M26 84 C4 88 6 60 16 56", s=LUA_PERFIL, sw=7), ruta("M26 84 C4 88 6 60 16 56", s=LUA_CORPO, sw=4.6)]
    f += [rrect(24, 72, 60, 6, 2, f="#b9773f", s=LIÑA, sw=1.5), rrect(29, 78, 5, 17, 1, f="#8a5a2b", s=LIÑA, sw=1.3), rrect(74, 78, 5, 17, 1, f="#8a5a2b", s=LIÑA, sw=1.3)]
    f += p(IAGO, 52, 73, 56, man_d=(69, 40), man_e=(39, 53), mira=(.5, -.1), ollos="grandes", boca="aberta")
    f += man_aberta(71, 37, .42, IAGO["pel"], dedos=3) + calcetin_iago(57, 70)
    f += p(ANXELA, 108, 96, 60, man_e=(106, 66), man_d=(110, 66), mira=(-1, -.5), ollos="risa", boca="aberta") + capucha(108, 96, 60)
    f += golpes(108, 64, 7, "#a8703c", 3, -150, -110) + golpes(108, 64, 7, "#a8703c", 3, -70, -30)
    return f


def conto_177_s1_8():
    f = paseo(70) + museo(2, 70) + oliveira(62, 74, 50) + estatua(146, 76)
    f += p(ANXELA, 124, 92, 60, man_d=(141, 58), man_e=(114, 76), mira=(-1, .7), ollos="risa", boca="aberta") + capucha(124, 92, 60)
    f += man_aberta(142, 55, .38, ANXELA["pel"], dedos=3)
    f += p(IAGO, 30, 92, 60, man_d=(46, 68), man_e=(16, 70), mira=(1, .8), ollos="risa", boca="aberta") + calcetin_iago(35, 89)
    f += dedo((46, 68), (53, 74), IAGO["pel"])
    # el zapato azul de Iago: Lúa mete la cabeza y las patas; el resto duerme fuera, hecho un ovillo
    f += [ruta("M100 84 C122 90 122 97 104 95", s=LUA_PERFIL, sw=6), ruta("M100 84 C122 90 122 97 104 95", s=LUA_CORPO, sw=4),
          elipse(98, 86, 14, 9, f=LUA_CORPO, s=LUA_PERFIL, sw=1.5), elipse(99, 90, 8, 4, f=LUA_CLARO),
          elipse(83, 85, 10, 3.6, f="#173a70", s=LIÑA, sw=1.5)]
    f += poner(gata_icona(_cabeza(ollos="pechados")), e=.3, dx=83, dy=93)
    f += [ruta("M62 95 L62 90 C63 85 69 85 73 85 C76 90 90 90 93 84 C95 86 96 90 96 95 Z", f=AZUL, s=LIÑA, sw=1.7),
          ruta("M62 95 L96 95", s=BRANCO, sw=2.6), ruta("M68 87.5 L72 90.5 M71.5 86.5 L75.5 89.5", s=BRANCO, sw=1.2),
          elipse(78, 88, 3, 2, f=LUA_CLARO, s=LUA_PERFIL, sw=1), elipse(88, 88, 3, 2, f=LUA_CLARO, s=LUA_PERFIL, sw=1)]
    for x, y, t in ((70, 70, 3), (76, 62, 4)):
        f.append(ruta(f"M{x} {y} L{x+t} {y} L{x} {y+t} L{x+t} {y+t}", s="#6b5a8a", sw=1.2))
    return f


# ------------------------------------------------------------------ salida

NOTAS = {
    "017": ("Nela lanza a man e o gatiño marcha.", "Nela corre e o canciño escóndese baixo a cadeira.",
            "A avoa acariña o canciño amodo e Nela mira.", "Nela acariña amodiño o gatiño.",
            "Nela acariña a fazula da avoa."),
    "057": ("Alba ve o botón vermello no bus cheo.", "De puntiñas, a xente non a deixa chegar ao botón.",
            "Alba senta e mira pasar a panadaría.", "Alba coñece a fonte pola xanela.",
            "Na súa parada, Alba preme o botón.", "Alba para o dedo de papá, que vai moi cedo."),
    "097": ("Roque mete o pé espido na bota.", "Roque tira da bota que lle molesta.",
            "Roque pon a roupa en fila sobre a cama.", "Roque ponse os calcetíns.",
            "Roque sobe a cremalleira do abrigo.", "Lúa leva os calcetíns por riba das botas."),
    "137": ("Xiana xira ao revés do que manda a frecha.", "Xiana non atopa a fonte.",
            "Xiana dá voltas co mapa do revés.", "Xiana atopa o peixe e a torre que están no mapa.",
            "Xiana segue o mapa polo lado da pulseira.", "Xiana atopa as galletas na fonte.",
            "Xiana axuda a un señor co mapa do revés."),
    "177": ("A guía conta a historia da oliveira e Iago chega sen un zapato.", "Ánxela conta todo trocado: un señor plantado.",
            "Ánxela mestura a póla, a igrexa e o zapato.", "Ánxela fala tan rápido que ninguén a entende.",
            "Ánxela garda cada parte da historia nun dedo.", "Ánxela conta a historia con tres dedos.",
            "Iago conta a historia cos seus dedos.", "Lúa dorme dentro do zapato de Iago."),
}

ESCENAS = {f"conto_{c}_s1_{i}": (globals()[f"conto_{c}_s1_{i}"], nota)
           for c, notas in NOTAS.items() for i, nota in enumerate(notas, 1)}


def _sumar() -> None:
    """Las escenas de los cuentos de cada edad viven en su propio fichero."""
    import importlib
    for f in sorted(Path(__file__).resolve().parent.glob("debuxos_*.py")):
        ESCENAS.update(importlib.import_module(f.stem).ESCENAS)


def _absoluta(d: str) -> str:
    """La app solo pinta M, L, Q, C y Z en mayúsculas. Una orden relativa se
    escribe en absoluto: en el móvil saldría torcida o no saldría."""
    if not re.search(r"[a-z]", d):
        return d
    pares = {"M": 1, "L": 1, "Q": 2, "C": 3}
    sae, x, y, ini, orde = [], 0.0, 0.0, (0.0, 0.0), None
    pezas = re.findall(r"[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?", d)
    i = 0
    while i < len(pezas):
        if pezas[i].isalpha():
            orde, i = pezas[i], i + 1
            if orde in "Zz":
                sae.append("Z")
                x, y = ini
                continue
        n = pares[orde.upper()]
        nums = [float(v) for v in pezas[i:i + 2 * n]]
        i += 2 * n
        if orde.islower():
            nums = [v + (x if k % 2 == 0 else y) for k, v in enumerate(nums)]
        x, y = nums[-2:]
        if orde.upper() == "M":
            ini = (x, y)
        sae.append(orde.upper() + " ".join(f"{v:.2f}".rstrip("0").rstrip(".") for v in nums))
        if orde in "Mm":
            orde = "L" if orde == "M" else "l"
    return " ".join(sae)


MARXE = (-4.0, -4.0, 164.0, 104.0)


def _puntos(f: dict) -> list[tuple[list, bool]]:
    """Los trazos de una forma como puntos seguidos: [(puntos, cerrado)]."""
    if f["t"] == "elipse":
        return [([(f["cx"] + f["rx"] * math.cos(math.tau * k / 48), f["cy"] + f["ry"] * math.sin(math.tau * k / 48))
                  for k in range(48)], True)]
    if f["t"] == "poli":
        return [([tuple(q) for q in f["p"]], True)]
    if f["t"] == "rrect":
        x, y, w, h, r = f["x"], f["y"], f["w"], f["h"], min(f.get("r", 0), f["w"] / 2, f["h"] / 2)
        pts = []
        for cx, cy, a in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
            pts += [(cx + r * math.cos(math.radians(a + 15 * k)), cy + r * math.sin(math.radians(a + 15 * k))) for k in range(7)]
        return [(pts, True)]
    trazos, act = [], []
    for o, resto in re.findall(r"([MLQCZ])([^MLQCZ]*)", f["d"]):
        v = [float(n) for n in re.findall(r"-?\d*\.?\d+", resto)]
        if o == "Z":
            if act:
                trazos.append((act, True))
            act = act[:1] if act else []
            continue
        ps = list(zip(v[0::2], v[1::2]))
        if o == "M":
            if len(act) > 1:
                trazos.append((act, False))
            act, ps = ps[:1], ps[1:]
            o = "L"
        paso = {"L": 1, "Q": 2, "C": 3}[o]
        for i in range(0, len(ps), paso):
            b = [act[-1], *ps[i:i + paso]]
            for k in range(1, 2 if o == "L" else 13):
                t = k / (1 if o == "L" else 12)
                q = b
                while len(q) > 1:
                    q = [((1 - t) * a[0] + t * c[0], (1 - t) * a[1] + t * c[1]) for a, c in zip(q, q[1:])]
                act.append(q[0])
    if len(act) > 1:
        trazos.append((act, False))
    return trazos


def _dentro(f: dict) -> list[dict]:
    """Lo que se sale del dibujo se recorta: no se vería y el control de
    láminas lo cuenta como un error."""
    x0, y0, x1, y1 = MARXE
    trazos = _puntos(f)
    todos = [q for pts, _ in trazos for q in pts]
    if all(x0 - 2 <= x <= x1 + 2 and y0 - 2 <= y <= y1 + 2 for x, y in todos):
        if f["t"] != "ruta":
            return [f]
        v = [float(n) for n in re.findall(r"-?\d*\.?\d+", f["d"])]
        if all(x0 - 2 <= x <= x1 + 2 for x in v[0::2]) and all(y0 - 2 <= y <= y1 + 2 for y in v[1::2]):
            return [f]
    bordes = ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1))

    def corte(a, b, e, lim):
        t = (lim - a[e]) / (b[e] - a[e])
        return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))

    d = ""
    for pts, cerrado in trazos:
        if cerrado or f.get("f"):
            for e, lim, s in bordes:
                novo = []
                for a, b in zip(pts, pts[1:] + pts[:1]):
                    da, db = (a[e] - lim) * s >= 0, (b[e] - lim) * s >= 0
                    if da:
                        novo.append(a)
                    if da != db:
                        novo.append(corte(a, b, e, lim))
                pts = novo
                if not pts:
                    break
            anacos = [(pts, "Z")] if len(pts) > 2 else []
        else:
            anacos, act = [], []
            for q in pts:
                if x0 <= q[0] <= x1 and y0 <= q[1] <= y1:
                    act.append(q)
                elif act:
                    anacos.append((act, ""))
                    act = []
            anacos = [a for a in [*anacos, (act, "")] if len(a[0]) > 1]
        for ps, fin in anacos:
            d += "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in ps) + fin + " "
    if not d:
        return []
    return [{"t": "ruta", "d": d.strip(), **{k: v for k, v in f.items() if k in ("f", "s", "sw", "fr", "regla", "fillRule")}}]


def texto(clave: str) -> str:
    fabrica, nota = ESCENAS[clave]
    doc = {"vb": 160, "vh": 100, "nota": nota, "generado": "tools/draw_contos_refeitos.py", "formas": [n for f in fabrica() for n in _dentro({**f, "d": _absoluta(f["d"])} if "d" in f else f)]}
    return json.dumps(doc, ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    _sumar()
    comprobar = "--check" in sys.argv
    mal = []
    for clave in ESCENAS:
        destino = DESTINO / f"{clave}.json"
        novo = texto(clave)
        if comprobar:
            if not destino.is_file() or destino.read_text(encoding="utf-8") != novo:
                mal.append(clave)
        else:
            destino.write_text(novo, encoding="utf-8")
    if mal:
        print("FAIL: láminas distintas de su generador:", ", ".join(mal), file=sys.stderr)
        return 1
    print(f"OK: {len(ESCENAS)} láminas de conto {'comprobadas' if comprobar else 'escritas'} en {DESTINO.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
