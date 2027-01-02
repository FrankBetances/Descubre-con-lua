#!/usr/bin/env python3
"""Las personas, los animales y los sitios de los cuentos de la semana.

Una lámina por página: la misma niña tiene que ser la misma niña en las seis
páginas de su cuento, y hacer en cada una lo que dice su texto. Por eso aquí se
describe UNA vez a la persona (pelo, piel, ropa) y cada escena solo le dice
dónde está, adónde mira y qué toca con cada mano: el codo y la rodilla salen
solos.

Lienzo apaisado de 160 x 100, el de `draw_contos.py`, y su mismo formato de
formas. Lúa es la de `draw_contos.lua` con la paleta del icono: `lua_icona`.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_contos as _dc  # noqa: E402
from draw_contos import _n, elipse, lua_en, poli, poner, rrect, ruta  # noqa: E402,F401

LIÑA = "#3b2414"
NEGRO = "#1f1a1a"
MEIXELA = "#f472b688"
BRANCO = "#ffffff"


# ------------------------------------------------------------------ Lúa

# La gata de la app: gris muy oscuro, hocico y panza blancos. La paleta es la
# del icono (`assets/brand/palette.json`), igual que en draw_microcuentos.py.
PALETA_LUA = json.loads((Path(__file__).resolve().parent.parent / "assets" / "brand" / "palette.json").read_text(encoding="utf-8"))
LUA_CORPO, LUA_PERFIL, LUA_CLARO = PALETA_LUA["b"], PALETA_LUA["o"], PALETA_LUA["l"]
_A_ICONO = {_dc.PELO: LUA_CORPO, _dc.PERFIL: LUA_PERFIL, _dc.CREMA: LUA_CLARO,
            _dc.ROSA: PALETA_LUA["p"], _dc.OLLO: PALETA_LUA["u"]}


def gata_icona(formas):
    """Recolorea SOLO formas de la gata, antes de juntarlas con la escena."""
    for f in formas:
        for clave in ("f", "s"):
            if f.get(clave) in _A_ICONO:
                f[clave] = _A_ICONO[f[clave]]
    return formas


def lua_icona(x, chan_y, alto=70, espello=False, pose="sentada", **kw):
    """Lúa con la paleta del icono; mismos argumentos que `lua_en`."""
    return gata_icona(lua_en(x, chan_y, alto, espello=espello, pose=pose, **kw))


# ------------------------------------------------------------------ persoas

MEDIDAS = {  # patas, tronco, cabeza, ancho del tronco, brazo
    "bebe": (12, 26, 21, 27, 24),
    "crianza": (24, 30, 20, 27, 30),
    "maior": (30, 32, 18.5, 27, 33),
    "adulta": (52, 46, 17, 34, 48),
}


def _dobrar(a, b, longo, lado):
    """El codo (o la rodilla) entre a y b, y el punto adonde llega de verdad."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(dx, dy) or 0.01
    if d > longo:
        b = (a[0] + dx * longo / d, a[1] + dy * longo / d)
        dx, dy, d = b[0] - a[0], b[1] - a[1], longo
    h = math.sqrt(max((longo / 2) ** 2 - (d / 2) ** 2, 0))
    m = ((a[0] + b[0]) / 2 - dy / d * h * lado, (a[1] + b[1]) / 2 + dx / d * h * lado)
    return m, b


def _tubo(a, m, b, cor, g, borde=True):
    d = f"M{_n(a[0])} {_n(a[1])} Q{_n(m[0])} {_n(m[1])} {_n(b[0])} {_n(b[1])}"
    return ([ruta(d, s=LIÑA, sw=_n(g + 2.2))] if borde else []) + [ruta(d, s=cor, sw=_n(g))]


def _pelo(estilo, r, cor, lazo):
    """Devuelve (detrás de la cabeza, delante)."""
    tras, diante = [], []
    flequillo = ruta(f"M{-r} {-r*.1} C{-r*1.05} {-r*1.35} {r*1.05} {-r*1.35} {r} {-r*.1} "
                     f"C{r*.75} {-r*.62} {r*.2} {-r*.62} {-r*.05} {-r*.5} "
                     f"C{-r*.4} {-r*.45} {-r*.8} {-r*.45} {-r} {-r*.1} Z", f=cor, s=LIÑA, sw=1.6)
    if estilo == "melena":
        tras.append(ruta(f"M{-r*1.05} {-r*.3} C{-r*1.5} {r*.8} {-r*1.2} {r*1.4} {-r*.6} {r*1.35} "
                         f"L{r*.6} {r*1.35} C{r*1.2} {r*1.4} {r*1.5} {r*.8} {r*1.05} {-r*.3} Z",
                         f=cor, s=LIÑA, sw=1.6))
    elif estilo == "coletas":
        for l in (-1, 1):
            tras += [elipse(_n(l * r * 1.35), _n(r * .1), _n(r * .42), _n(r * .68), f=cor, s=LIÑA, sw=1.6),
                     elipse(_n(l * r * 1.08), _n(-r * .38), 3.1, 3.1, f=lazo, s=LIÑA, sw=1.2)]
    elif estilo == "rizos":
        for k in range(11):
            a = math.pi * (1.02 + .96 * k / 10) if k < 11 else 0
            tras.append(elipse(_n(math.cos(a) * r * 1.02), _n(math.sin(a) * r * .95 - 1), _n(r * .36), _n(r * .36),
                               f=cor, s=LIÑA, sw=1.6))
        for l in (-1, 1):
            tras.append(elipse(_n(l * r * 1.08), _n(r * .12), _n(r * .33), _n(r * .36), f=cor, s=LIÑA, sw=1.6))
        for k in range(6):
            x = -r * .78 + k * r * .312
            y = -r * (.55 + .3 * math.cos(x / r * 1.5))
            diante.append(elipse(_n(x), _n(y), _n(r * .3), _n(r * .27), f=cor))
        return tras, diante
    elif estilo == "mono":
        tras.append(elipse(0, _n(-r * 1.18), _n(r * .48), _n(r * .42), f=cor, s=LIÑA, sw=1.6))
    elif estilo == "trenza":
        for k in range(3):
            tras.append(elipse(_n(r * 1.02 + k), _n(r * (.3 + .5 * k)), _n(r * .32), _n(r * .34), f=cor, s=LIÑA, sw=1.6))
        tras.append(elipse(_n(r * 1.02 + 3), _n(r * 1.72), 2.6, 2.6, f=lazo, s=LIÑA, sw=1.2))
    elif estilo == "flequillo":
        diante.append(ruta(f"M{-r*1.04} {r*.02} C{-r*1.12} {-r*1.42} {r*1.12} {-r*1.42} {r*1.04} {r*.02} "
                           f"L{r*.82} {-r*.06} L{r*.76} {-r*.34} L{-r*.76} {-r*.34} L{-r*.82} {-r*.06} Z", f=cor, s=LIÑA, sw=1.6))
        diante += [ruta(f"M{r*k} {-r*.72} L{r*k} {-r*.42}", s="#6a6466", sw=1.2) for k in (-.5, -.25, 0, .25, .5)]
        return tras, diante
    elif estilo == "calvo":
        for l in (-1, 1):
            tras.append(elipse(_n(l * r * .98), _n(-r * .18), _n(r * .24), _n(r * .34), f=cor, s=LIÑA, sw=1.4))
        diante.append(ruta(f"M{-r*.42} {-r*.74} Q{-r*.2} {-r*.86} {r*.02} {-r*.86}", s="#ffffffcc", sw=2))
        return tras, diante
    elif estilo == "punta":
        pts = [(-r * 1.04, -r * .1), (-r * 1.22, -r * .72), (-r * .82, -r * .72), (-r * .78, -r * 1.34), (-r * .32, -r * 1.04),
               (-r * .04, -r * 1.52), (r * .28, -r * 1.06), (r * .74, -r * 1.36), (r * .78, -r * .76), (r * 1.22, -r * .72), (r * 1.04, -r * .1)]
        tras.append(poli([(_n(a), _n(b)) for a, b in pts], f=cor, s=LIÑA, sw=1.6))
    elif estilo == "monos":
        for l in (-1, 1):
            tras += [elipse(_n(l * r * .86), _n(-r * .92), _n(r * .42), _n(r * .4), f=cor, s=LIÑA, sw=1.6)]
    elif estilo == "trenzas":
        for l in (-1, 1):
            for k in range(4):
                tras.append(elipse(_n(l * r * (1.04 + .03 * k)), _n(r * (.15 + .42 * k)), _n(r * .27), _n(r * .3), f=cor, s=LIÑA, sw=1.6))
            tras.append(elipse(_n(l * r * 1.13), _n(r * 1.8), 2.8, 2.8, f=lazo, s=LIÑA, sw=1.2))
    elif estilo == "cola":
        tras.append(ruta(f"M{-r*.3} {-r*.8} C{-r*1.7} {-r*1.5} {-r*2.1} {r*.2} {-r*1.5} {r*.7} "
                         f"C{-r*1.5} {0} {-r*1.1} {-r*.2} {-r*.6} {-r*.4} Z", f=cor, s=LIÑA, sw=1.6))
    diante.append(flequillo)
    return tras, diante


def _cara(r, ollos, boca, mira, pel):
    mx, my = mira[0] * r * .24, mira[1] * r * .16
    f = []
    for l in (-1, 1):
        ox, oy = l * r * .38 + mx, r * .02 + my
        if ollos == "pechados":
            f.append(ruta(f"M{_n(ox-3)} {_n(oy)} Q{_n(ox)} {_n(oy+3)} {_n(ox+3)} {_n(oy)}", s=NEGRO, sw=1.7))
        elif ollos == "risa":
            f.append(ruta(f"M{_n(ox-3)} {_n(oy+1)} Q{_n(ox)} {_n(oy-3)} {_n(ox+3)} {_n(oy+1)}", s=NEGRO, sw=1.7))
        else:
            g = 1.3 if ollos == "grandes" else 1
            f += [elipse(_n(ox), _n(oy), _n(2.7 * g), _n(3.5 * g), f=NEGRO),
                  elipse(_n(ox + .9 + mira[0] * .5), _n(oy - 1.2 + mira[1] * .5), 1, 1.1, f=BRANCO)]
        cella = {"preocupado": (-1.6 * l, 1.6 * l), "pensa": (0, 0) if l < 0 else (-1.4, -2.4),
                 "enfadado": (1.6 * l, -1.6 * l)}.get(ollos)
        if cella is not None:
            f.append(ruta(f"M{_n(ox-3)} {_n(oy-6.4+cella[0])} L{_n(ox+3)} {_n(oy-6.4+cella[1])}", s=LIÑA, sw=1.5))
        f.append(elipse(_n(l * r * .62 + mx * .8), _n(r * .38 + my * .7), 3.1, 2.1, f=MEIXELA))
    bx, by = mx * 1.1, r * .46 + my * .9
    f.append(ruta(f"M{_n(bx-1)} {_n(by-4.6)} Q{_n(bx+1.4*(1 if mira[0]>=0 else -1))} {_n(by-3.4)} {_n(bx-1)} {_n(by-3)}", s="#3b241466", sw=1.3))
    if boca == "aberta":
        f += [ruta(f"M{_n(bx-4.6)} {_n(by-1)} Q{_n(bx)} {_n(by+.4)} {_n(bx+4.6)} {_n(by-1)} Q{_n(bx)} {_n(by+9)} {_n(bx-4.6)} {_n(by-1)} Z", f="#8f1d2c", s=LIÑA, sw=1.3),
              elipse(_n(bx), _n(by + 2.7), 2, 1.1, f="#f27c8d")]
    elif boca == "o":
        f.append(elipse(_n(bx), _n(by + 1), 2, 2.5, f="#8f1d2c", s=LIÑA, sw=1.2))
    elif boca == "triste":
        f.append(ruta(f"M{_n(bx-3.4)} {_n(by+2)} Q{_n(bx)} {_n(by-1.6)} {_n(bx+3.4)} {_n(by+2)}", s=LIÑA, sw=1.8))
    elif boca == "recta":
        f.append(ruta(f"M{_n(bx-3)} {_n(by+.6)} L{_n(bx+3)} {_n(by+.2)}", s=LIÑA, sw=1.8))
    else:
        f.append(ruta(f"M{_n(bx-4.2)} {_n(by-.8)} Q{_n(bx)} {_n(by+4)} {_n(bx+4.2)} {_n(by-.8)}", s=LIÑA, sw=1.8))
    return f


def persoa(x, chan_y, alto=52, tipo="crianza", pel="#f6c39a", pelo="curto", cor_pelo="#5b3418",
           roupa="#e2574c", pantalon="#3c5a80", zapatos="#7a4a24", raias=None, puntos=None,
           vestido=False, abrigo=False, botas=None, calcetins=None, lazo="#ffd23f", gorro=None,
           bufanda=None, lentes=False, barba=False, mandil=None, pulseira=None,
           man_e=None, man_d=None, pe_e=None, pe_d=None, cadeira=None, inclina=0.0, cabeza=(0, 0),
           mira=(0, 0), ollos="abertos", boca="sorriso", brazos="diante",
           peto=None, chaleco=None, barriga=0, sombreiro=None, zapatos_d="igual", curtas=False,
           manga_curta=False, raias_calcetin=None, falda=None, braco=1.0, sola=None,
           sin_pernas=False):
    """Una persona de pie en (x, chan_y), en coordenadas de la escena.

    man_e, man_d, pe_e, pe_d son puntos DE LA ESCENA (izquierda y derecha de
    quien mira el dibujo): la mano va ahí, o hasta donde llegue el brazo.
    cadeira=(x, y) la sienta o la agacha; inclina desplaza los hombros.
    zapatos_d cambia solo el pie derecho de la lámina (None: descalzo).
    """
    P, T, R, A, B = MEDIDAS[tipo]
    e = alto / (P + T + 2 * R - 2)
    B = B * braco

    def loc(p):
        return ((p[0] - x) / e, (p[1] - chan_y) / e)

    hx, hy = loc(cadeira) if cadeira else (0, -P)
    sx, sy = hx + inclina / e, hy - T
    g = 8 if tipo != "adulta" else 9.5
    f = []
    # Piernas
    for l, p in () if sin_pernas else ((-1, pe_e), (1, pe_d)):
        a = (hx + l * A * .24, hy - 2)
        b = loc(p) if p else (l * A * .27, -3)
        m, b = _dobrar(a, b, P + 3 if p or cadeira else 0.5 + math.dist(a, b), -l if cadeira else l)
        f += _tubo(a, m, b, pel if vestido or curtas or falda else pantalon, g)
        if curtas:
            t = .55
            c1 = (a[0] + (m[0] - a[0]) * t, a[1] + (m[1] - a[1]) * t)
            fin = tuple((1 - t) ** 2 * a[i] + 2 * t * (1 - t) * m[i] + t * t * b[i] for i in (0, 1))
            f += _tubo(a, c1, fin, pantalon, g + 1)
        zap = zapatos if l == -1 or zapatos_d == "igual" else zapatos_d
        if botas:
            k = (b[0] * .55 + m[0] * .45, b[1] * .55 + m[1] * .45)
            f += _tubo(k, ((k[0] + b[0]) / 2, (k[1] + b[1]) / 2), b, botas, g + 1.6)
            f.append(elipse(_n(b[0] + l * 1.8), _n(b[1] + 1), 7, 4.2, f=botas, s=LIÑA, sw=1.6))
        elif calcetins and not (l == 1 and zapatos_d != "igual"):
            k = (b[0] * .7 + m[0] * .3, b[1] * .7 + m[1] * .3)
            f += _tubo(k, ((k[0] + b[0]) / 2, (k[1] + b[1]) / 2), b, calcetins, g)
            f.append(elipse(_n(b[0] + l * 1.6), _n(b[1] + 1), 6, 3.6, f=calcetins, s=LIÑA, sw=1.6))
            if raias_calcetin:
                for t in (.25, .65):
                    px, py = k[0] + (b[0] - k[0]) * t, k[1] + (b[1] - k[1]) * t
                    f.append(ruta(f"M{_n(px-g/2)} {_n(py)} L{_n(px+g/2)} {_n(py)}", s=raias_calcetin, sw=2))
        else:
            f.append(elipse(_n(b[0] + l * 1.6), _n(b[1] + 1), 6.4, 3.8, f=zap or pel, s=LIÑA, sw=1.6))
            if sola and zap == zapatos:
                f.append(ruta(f"M{_n(b[0]+l*1.6-5.4)} {_n(b[1]+2.6)} Q{_n(b[0]+l*1.6)} {_n(b[1]+6)} {_n(b[0]+l*1.6+5.4)} {_n(b[1]+2.6)}", s=sola, sw=1.8))
    # Tronco
    ab = A * (.62 if vestido or abrigo else .5)
    baixo = hy + (9 if vestido or abrigo else 2)
    corpo = (f"M{_n(sx-A*.36)} {_n(sy+2)} Q{_n(sx)} {_n(sy-2)} {_n(sx+A*.36)} {_n(sy+2)} "
             f"Q{_n((sx+hx)/2+A*.52)} {_n((sy+hy)/2)} {_n(hx+ab)} {_n(baixo)} "
             f"Q{_n(hx)} {_n(baixo+4)} {_n(hx-ab)} {_n(baixo)} "
             f"Q{_n((sx+hx)/2-A*.52)} {_n((sy+hy)/2)} {_n(sx-A*.36)} {_n(sy+2)} Z")
    tronco = [ruta(corpo, f=roupa, s=LIÑA, sw=2)]
    if raias:
        for k in range(1, 5):
            t = k / 5
            cx, cy = sx + (hx - sx) * t, sy + 2 + (baixo - sy - 2) * t
            w = A * (.37 + .025 * k) * (1.1 if vestido else 1)
            tronco.append(ruta(f"M{_n(cx-w)} {_n(cy)} Q{_n(cx)} {_n(cy+3)} {_n(cx+w)} {_n(cy)}", s=raias, sw=2.4))
        tronco.append(ruta(corpo, s=LIÑA, sw=2))
    if puntos:
        for px, py in ((-.25, .25), (.2, .18), (0, .5), (-.3, .72), (.3, .62), (.05, .86)):
            tronco.append(elipse(_n(sx + (hx - sx) * py + px * A), _n(sy + 3 + (baixo - sy - 3) * py), 2, 2, f=puntos))
    if abrigo:
        tronco.append(ruta(f"M{_n(sx)} {_n(sy+2)} L{_n(hx)} {_n(baixo+1)}", s=LIÑA, sw=1.3))
        for t in (.3, .55, .8):
            tronco.append(elipse(_n(sx + (hx - sx) * t + 2.6), _n(sy + (baixo - sy) * t), 1.4, 1.4, f="#ffd23f", s=LIÑA, sw=.8))
    if falda:
        tronco.append(ruta(f"M{_n(hx-A*.42)} {_n(hy-7)} L{_n(hx+A*.42)} {_n(hy-7)} L{_n(hx+A*.66)} {_n(hy+17)} "
                           f"Q{_n(hx)} {_n(hy+22)} {_n(hx-A*.66)} {_n(hy+17)} Z", f=falda, s=LIÑA, sw=2))
    if peto:
        tronco.append(ruta(f"M{_n(sx-A*.24)} {_n(sy+12)} L{_n(sx+A*.24)} {_n(sy+12)} L{_n(hx+ab-1)} {_n(baixo-1)} "
                           f"Q{_n(hx)} {_n(baixo+3)} {_n(hx-ab+1)} {_n(baixo-1)} Z", f=peto, s=LIÑA, sw=1.6))
        for l in (-1, 1):
            tronco += [ruta(f"M{_n(sx+l*A*.2)} {_n(sy+13)} L{_n(sx+l*A*.27)} {_n(sy+2)}", s=peto, sw=3.4),
                       elipse(_n(sx + l * A * .18), _n(sy + 14), 1.6, 1.6, f="#ffd23f")]
    if chaleco:
        for l in (-1, 1):
            tronco.append(ruta(f"M{_n(sx+l*3)} {_n(sy+1)} L{_n(sx+l*A*.36)} {_n(sy+2)} "
                               f"Q{_n((sx+hx)/2+l*A*.52)} {_n((sy+hy)/2)} {_n(hx+l*ab)} {_n(baixo)} L{_n(hx+l*3)} {_n(baixo+1)} "
                               f"L{_n(sx+l*3)} {_n(sy+14)} Z", f=chaleco, s=LIÑA, sw=1.6))
    if barriga:
        by = sy + (baixo - sy) * .68
        tronco += [elipse(_n((sx + hx) / 2), _n(by), _n(A * .5 + barriga), _n(A * .36 + barriga * .5), f=chaleco or roupa, s=LIÑA, sw=2),
                   elipse(_n((sx + hx) / 2), _n(by), 1.6, 1.6, f="#ffd23f", s=LIÑA, sw=.8)]
    if mandil:
        tronco.append(ruta(f"M{_n(sx-A*.2)} {_n(sy+10)} L{_n(sx+A*.2)} {_n(sy+10)} L{_n(hx+A*.36)} {_n(baixo+1)} "
                           f"L{_n(hx-A*.36)} {_n(baixo+1)} Z", f=mandil, s=LIÑA, sw=1.4))
    # Brazos
    brz = []
    for l, p in ((-1, man_e), (1, man_d)):
        a = (sx + l * (A * .36 - 1), sy + 5.5)
        b = loc(p) if p else (sx + l * (A * .36 + 6), sy + 5 + B * .9)
        m, b = _dobrar(a, b, B, l if b[1] > a[1] - 4 else -l)
        pun = (b[0] * .86 + m[0] * .14, b[1] * .86 + m[1] * .14)
        if manga_curta:
            brz += _tubo(a, m, pun, pel, g - 2)
            brz += _tubo(a, ((a[0] + m[0]) / 2, (a[1] + m[1]) / 2), ((a[0] + m[0] * 2 + pun[0]) / 4, (a[1] + m[1] * 2 + pun[1]) / 4), roupa, g - .5)
        else:
            brz += _tubo(a, m, pun, roupa, g - 1)
        if pulseira and l == 1:
            brz.append(elipse(_n(pun[0]), _n(pun[1]), 3.9, 3.9, f=pulseira, s=LIÑA, sw=1))
        brz.append(elipse(_n(b[0]), _n(b[1]), 4, 4, f=pel, s=LIÑA, sw=1.6))
    # Cabeza
    cx, cy = sx + cabeza[0] / e, sy - R + 3 + cabeza[1] / e
    tras, diante = _pelo(pelo, R, cor_pelo, lazo)
    cara = [elipse(-R + 1, 1, 3.4, 4, f=pel, s=LIÑA, sw=1.6), elipse(R - 1, 1, 3.4, 4, f=pel, s=LIÑA, sw=1.6),
            elipse(0, 0, R, R * .96, f=pel, s=LIÑA, sw=2)]
    cara += _cara(R, ollos, boca, mira, pel)
    if barba:
        cara.append(ruta(f"M{-R*.92} {R*.15} C{-R*.9} {R*1.25} {R*.9} {R*1.25} {R*.92} {R*.15} "
                         f"C{R*.6} {R*.3} {R*.4} {R*.28} {0} {R*.28} C{-R*.4} {R*.28} {-R*.6} {R*.3} {-R*.92} {R*.15} Z",
                         f=cor_pelo, s=LIÑA, sw=1.3))
        cara.append(ruta(f"M{-4} {R*.55} Q0 {R*.78} 4 {R*.55}", s=BRANCO, sw=1.8))
    if lentes:
        mx, my = mira[0] * R * .24, mira[1] * R * .16
        for l in (-1, 1):
            cara.append(elipse(_n(l * R * .38 + mx), _n(R * .02 + my), 5.6, 5.4, s="#8a5a2b", sw=1.3))
        cara.append(ruta(f"M{_n(-R*.38+5.6+mx)} {_n(my)} L{_n(R*.38-5.6+mx)} {_n(my)}", s="#8a5a2b", sw=1.3))
    testa = []
    if gorro:
        testa += [ruta(f"M{-R*1.02} {-R*.28} C{-R*1.05} {-R*1.5} {R*1.05} {-R*1.5} {R*1.02} {-R*.28} Z", f=gorro, s=LIÑA, sw=1.8),
                  rrect(_n(-R * 1.1), _n(-R * .5), _n(R * 2.2), 6.5, 3, f=BRANCO, s=LIÑA, sw=1.5),
                  elipse(0, _n(-R * 1.28), 4, 4, f=BRANCO, s=LIÑA, sw=1.5)]
    if sombreiro:
        testa += [ruta(f"M{-R*.78} {-R*.6} C{-R*.74} {-R*1.6} {R*.74} {-R*1.6} {R*.78} {-R*.6} Z", f=sombreiro, s=LIÑA, sw=1.8),
                  elipse(0, _n(-R * .62), _n(R * 1.45), _n(R * .22), f=sombreiro, s=LIÑA, sw=1.8)]
    cab_tras = poner(tras, dx=cx, dy=cy)
    cab = poner(cara + diante + testa, dx=cx, dy=cy)
    buf = [rrect(_n(sx - A * .36), _n(sy - 2.5), _n(A * .72), 7, 3.5, f=bufanda, s=LIÑA, sw=1.5),
           rrect(_n(sx + 3), _n(sy + 2), 6, 15, 2.5, f=bufanda, s=LIÑA, sw=1.5)] if bufanda else []
    orde = (cab_tras + f + brz + tronco + buf + cab) if brazos == "detras" else \
        (cab_tras + f + tronco + buf + cab + brz) if brazos == "arriba" else \
        (cab_tras + f + tronco + buf + brz + cab)
    return poner(orde, e=e, dx=x, dy=chan_y)


# ----------------------------------------------------------------- animais

def gatino(x, chan_y, alto=20, cor="#f2a65a", raia="#d97f2e", espello=False, pose="sentado",
           ollos="abertos", colar=None):
    """Un gatito que no es Lúa: pequeño, de otro color. Mira a la derecha."""
    f = []
    if pose == "enroscado":
        f += [elipse(0, -11, 21, 12, f=cor, s=LIÑA, sw=2), ruta("M18 -8 C26 2 4 4 -8 -2", s=LIÑA, sw=8.5),
              ruta("M18 -8 C26 2 4 4 -8 -2", s=cor, sw=6), ruta("M0 -22 L2 -15 M8 -20 L8 -14", s=raia, sw=2.4)]
        hx, hy = -12, -13
    elif pose == "camina":
        f += [ruta("M-16 -18 C-32 -22 -28 -38 -22 -40", s=LIÑA, sw=7.5), ruta("M-16 -18 C-32 -22 -28 -38 -22 -40", s=cor, sw=5)]
        for px, d in ((-12, -3), (-5, 2), (8, -2), (14, 3)):
            f += [ruta(f"M{px} -12 L{px+d} -2", s=LIÑA, sw=8), ruta(f"M{px} -12 L{px+d} -2", s=cor, sw=5.5)]
        f += [elipse(0, -16, 20, 10, f=cor, s=LIÑA, sw=2), ruta("M-6 -25 L-5 -18 M1 -26 L1 -19", s=raia, sw=2.4)]
        hx, hy = 18, -27
    else:
        f += [ruta("M-10 -6 C-30 -2 -26 -22 -20 -24", s=LIÑA, sw=7.5), ruta("M-10 -6 C-30 -2 -26 -22 -20 -24", s=cor, sw=5),
              elipse(0, -13, 13, 14, f=cor, s=LIÑA, sw=2), elipse(2, -9, 7, 9, f="#fff3e0"),
              elipse(-5, -2, 6, 3.4, f="#fff3e0", s=LIÑA, sw=1.6), elipse(7, -2, 6, 3.4, f="#fff3e0", s=LIÑA, sw=1.6)]
        hx, hy = 1, -33
    if colar:
        f.append(ruta(f"M{hx-9} {hy+10} Q{hx} {hy+15} {hx+9} {hy+10}", s=colar, sw=3.4))
    c = [poli([(-13, -5), (-12, -19), (-3, -11)], f=cor, s=LIÑA, sw=2), poli([(13, -5), (12, -19), (3, -11)], f=cor, s=LIÑA, sw=2),
         elipse(0, 0, 14, 12, f=cor, s=LIÑA, sw=2), ruta("M-3 -11 L-2 -6 M3 -11 L2 -6", s=raia, sw=2),
         elipse(0, 5, 6.5, 4.6, f="#fff3e0")]
    for l in (-1, 1):
        if ollos == "pechados":
            c.append(ruta(f"M{l*5.5-2.5} 0 Q{l*5.5} 2.6 {l*5.5+2.5} 0", s=NEGRO, sw=1.6))
        else:
            c += [elipse(l * 5.5, -.5, 2.4, 3, f=NEGRO), elipse(l * 5.5 + .7, -1.6, .9, .9, f=BRANCO)]
        c += [ruta(f"M{l*9} 4 L{l*18} 2", s=LIÑA, sw=1), ruta(f"M{l*9} 6 L{l*18} 7", s=LIÑA, sw=1)]
    c += [poli([(-2, 2.6), (2, 2.6), (0, 4.8)], f="#e5738a"), ruta("M-3 6.4 Q-1.5 8 0 6.2 Q1.5 8 3 6.4", s=LIÑA, sw=1.3)]
    f += poner(c, dx=hx, dy=hy)
    return poner(f, e=alto / 52, dx=x, dy=chan_y, espello=espello)


def cachorro(x, chan_y, alto=22, cor="#c98d57", mancha="#7a4a24", espello=False, pose="sentado",
             ollos="abertos", lingua=False, colar="#3c8dd9", rabo=0):
    """Un cachorro de perro. Mira a la derecha; rabo 1 o 2 lo mueve."""
    f = []
    r = [("M-14 -16 C-24 -20 -24 -28 -20 -32"), ("M-14 -16 C-26 -16 -32 -22 -32 -28"), ("M-14 -16 C-20 -24 -16 -32 -10 -34")][rabo]
    if pose == "camina":
        for px, d in ((-12, -3), (-5, 2), (8, -2), (14, 3)):
            f += [ruta(f"M{px} -12 L{px+d} -2", s=LIÑA, sw=9), ruta(f"M{px} -12 L{px+d} -2", s=cor, sw=6.5)]
        f = [ruta(r, s=LIÑA, sw=7), ruta(r, s=cor, sw=4.6)] + f + [elipse(0, -18, 20, 11, f=cor, s=LIÑA, sw=2), elipse(-6, -21, 7, 5, f=mancha)]
        hx, hy = 18, -31
    elif pose == "deitado":
        f = [ruta("M-18 -8 C-28 -8 -30 -16 -28 -20", s=LIÑA, sw=7), ruta("M-18 -8 C-28 -8 -30 -16 -28 -20", s=cor, sw=4.6),
             elipse(0, -10, 22, 10, f=cor, s=LIÑA, sw=2), elipse(-8, -13, 7, 5, f=mancha), elipse(20, -3, 7, 3.4, f=cor, s=LIÑA, sw=1.6)]
        hx, hy = 15, -18
    else:
        r = ["M-10 -5 C-24 -4 -26 -14 -24 -20", "M-10 -5 C-26 -2 -32 -8 -34 -14", "M-10 -5 C-20 -8 -20 -18 -16 -24"][rabo]
        f = [ruta(r, s=LIÑA, sw=7), ruta(r, s=cor, sw=4.6), elipse(0, -14, 13, 15, f=cor, s=LIÑA, sw=2), elipse(2, -10, 7, 9, f="#fbead2"),
             elipse(-5, -2, 6.4, 3.6, f=cor, s=LIÑA, sw=1.6), elipse(8, -2, 6.4, 3.6, f=cor, s=LIÑA, sw=1.6)]
        hx, hy = 1, -36
    if colar:
        f.append(ruta(f"M{hx-9} {hy+11} Q{hx} {hy+16} {hx+9} {hy+11}", s=colar, sw=3.6))
    c = [elipse(0, 0, 14, 13, f=cor, s=LIÑA, sw=2), elipse(6, -2, 6, 6.5, f=mancha),
         ruta("M-11 -9 C-22 -12 -22 8 -15 9 C-11 8 -11 -2 -11 -9 Z", f=mancha, s=LIÑA, sw=1.8),
         ruta("M11 -9 C22 -12 22 8 15 9 C11 8 11 -2 11 -9 Z", f=mancha, s=LIÑA, sw=1.8), elipse(0, 6, 7.5, 5.6, f="#fbead2")]
    for l in (-1, 1):
        if ollos == "pechados":
            c.append(ruta(f"M{l*5.5-2.5} -2 Q{l*5.5} .6 {l*5.5+2.5} -2", s=NEGRO, sw=1.6))
        else:
            c += [elipse(l * 5.5, -2, 2.4, 3, f=NEGRO), elipse(l * 5.5 + .7, -3, .9, .9, f=BRANCO)]
    c += [elipse(0, 3.4, 2.8, 2.1, f=NEGRO), ruta("M-3.4 7.6 Q-1.7 9.6 0 7.4 Q1.7 9.6 3.4 7.6", s=LIÑA, sw=1.3)]
    if lingua:
        c.append(ruta("M-1.8 9 L2 9 C2.6 14 -2.4 14 -1.8 9 Z", f="#ef7f91", s=LIÑA, sw=1))
    f += poner(c, dx=hx, dy=hy)
    return poner(f, e=alto / 54, dx=x, dy=chan_y, espello=espello)


# -------------------------------------------------------------- sitios e cousas

def fondo(cor):
    return [rrect(0, 0, 160, 100, 0, f=cor)]


def sala(parede="#fdeecb", chan="#d9a56b", y=66, zocalo="#b67f48"):
    f = fondo(parede) + [rrect(0, y, 160, 100 - y, 0, f=chan), rrect(0, y - 2, 160, 3, 0, f=zocalo)]
    return f + [ruta(f"M0 {yy} L160 {yy}", s=zocalo + "55", sw=.8) for yy in (y + 11, y + 23)]


def alfombra(cx, cy, rx=46, ry=10, cor="#7cc6b8", borde="#4e9c8f"):
    return [elipse(cx, cy, rx, ry, f=cor, s=borde, sw=2), elipse(cx, cy, rx - 6, ry - 3, s="#ffffff99", sw=1.2)]


def fiestra(x, y, w, h, ceo="#bfe6f5", marco="#a8703c", noite=False):
    f = [rrect(x, y, w, h, 2, f=ceo, s=marco, sw=3)]
    if not noite:
        f.append(ruta(f"M{x+3} {y+h*.72} Q{x+w*.3} {y+h*.5} {x+w*.55} {y+h*.74} Q{x+w*.8} {y+h*.56} {x+w-3} {y+h*.76} "
                      f"L{x+w-2} {y+h-2} L{x+2} {y+h-2} Z", f="#8cc084"))
    return f + [ruta(f"M{x+w/2} {y+1} L{x+w/2} {y+h-1}", s=marco, sw=2), ruta(f"M{x+1} {y+h/2} L{x+w-1} {y+h/2}", s=marco, sw=2)]


def cesta(x, chan_y, ancho=22, cor="#d9a15b", dentro=()):
    """Cesta de mimbre; `dentro` son formas que asoman por el borde."""
    h = ancho * .55
    f = [elipse(x, chan_y - h, ancho / 2, ancho * .12, f="#8a5a2b", s=LIÑA, sw=1.3)] + list(dentro)
    f.append(ruta(f"M{x-ancho/2} {chan_y-h} L{x-ancho*.4} {chan_y-1} Q{x} {chan_y+2} {x+ancho*.4} {chan_y-1} L{x+ancho/2} {chan_y-h} "
                  f"Q{x} {chan_y-h+ancho*.16} {x-ancho/2} {chan_y-h} Z", f=cor, s=LIÑA, sw=1.5))
    for t in (.35, .62):
        y = chan_y - h + h * t + ancho * .07
        w = ancho * (.5 - .09 * t) - 1
        f.append(ruta(f"M{x-w} {y} Q{x} {y+ancho*.1} {x+w} {y}", s="#a8703c", sw=1.1))
    return f


def sofa(x, y, w=50, h=24, cor="#8fb8de"):
    return [rrect(x, y, w, h, 7, f=cor, s=LIÑA, sw=1.8), rrect(x - 4, y + h * .35, 11, h * .65, 5, f=cor, s=LIÑA, sw=1.8),
            rrect(x + w - 7, y + h * .35, 11, h * .65, 5, f=cor, s=LIÑA, sw=1.8), rrect(x + 6, y + h * .55, w - 12, h * .3, 4, f="#ffffff55", s=LIÑA, sw=1.2)]


def casa(x, chan_y, w=26, h=44, cor="#f4d9a8", tellado="#c8553d", porta="#4f7f5a", galeria=False):
    f = [rrect(x, chan_y - h, w, h, 0, f=cor, s=LIÑA, sw=1.5),
         poli([(x - 2, chan_y - h), (x + w / 2, chan_y - h - w * .36), (x + w + 2, chan_y - h)], f=tellado, s=LIÑA, sw=1.5),
         rrect(x + w * .36, chan_y - 14, w * .28, 14, 1.5, f=porta, s=LIÑA, sw=1.2)]
    if galeria:
        f.append(rrect(x + 2, chan_y - h + 5, w - 4, h * .36, 1, f="#dff3fa", s=BRANCO, sw=1.6))
        for k in range(1, 4):
            xx = x + 2 + (w - 4) * k / 4
            f.append(ruta(f"M{_n(xx)} {chan_y-h+5} L{_n(xx)} {_n(chan_y-h+5+h*.36)}", s=BRANCO, sw=1.4))
    else:
        for k in (.16, .6):
            f.append(rrect(_n(x + w * k), chan_y - h + 7, _n(w * .24), 9, 1, f="#bfe6f5", s=LIÑA, sw=1.1))
    return f


def arbore(x, chan_y, alto=44, copa="#6fae5f", tronco="#8a5a2b"):
    r = alto * .3
    return [rrect(x - alto * .05, chan_y - alto * .45, alto * .1, alto * .45, 1, f=tronco, s=LIÑA, sw=1.3),
            elipse(x - r * .6, chan_y - alto * .55, r * .75, r * .7, f=copa, s=LIÑA, sw=1.5),
            elipse(x + r * .6, chan_y - alto * .55, r * .75, r * .7, f=copa, s=LIÑA, sw=1.5),
            elipse(x, chan_y - alto * .74, r, r * .9, f=copa, s=LIÑA, sw=1.5),
            elipse(x, chan_y - alto * .58, r * .9, r * .55, f=copa)]


def pensa(x, y, rx=24, ry=15, desde=None, dentro=()):
    """Lo que el personaje está pensando, con sus bolitas hasta la cabeza."""
    f = []
    if desde:
        for t, r in ((.78, 1.4), (.5, 2.1)):
            f.append(elipse(_n(x + (desde[0] - x) * t), _n(y + ry + (desde[1] - y - ry) * t), r, r, f=BRANCO, s="#8a94a6", sw=1))
    return f + [elipse(x, y, rx, ry, f=BRANCO, s="#8a94a6", sw=1.4)] + list(dentro)


def golpes(x, y, r=7, cor="#e2574c", n=5, desde=-150, ata=-30):
    """Rayitas de sorpresa, ruido o salto alrededor de un punto."""
    f = []
    for k in range(n):
        a = math.radians(desde + (ata - desde) * k / max(n - 1, 1))
        f.append(ruta(f"M{_n(x+math.cos(a)*r)} {_n(y+math.sin(a)*r)} L{_n(x+math.cos(a)*(r+4))} {_n(y+math.sin(a)*(r+4))}", s=cor, sw=1.6))
    return f


def corazon(x, y, t=5, cor="#e5738a"):
    return [ruta(f"M{x} {y+t*.8} C{x-t*1.6} {y-t*.3} {x-t*.7} {y-t*1.2} {x} {y-t*.3} C{x+t*.7} {y-t*1.2} {x+t*1.6} {y-t*.3} {x} {y+t*.8} Z", f=cor, s=LIÑA, sw=1)]


# --------------------------------------------- piezas que se repiten entre cuentos

def dedo(a, b, pel="#f6c39a", g=2.8):
    """Un dedo que sale de la mano (a) y toca de verdad el punto b."""
    d = f"M{_n(a[0])} {_n(a[1])} L{_n(b[0])} {_n(b[1])}"
    return [ruta(d, s=LIÑA, sw=g + 1.6), ruta(d, s=pel, sw=g)]


def man(p, pel="#f6c39a", r=2.8):
    """La mano, para pintarla otra vez encima de lo que agarra."""
    return [elipse(_n(p[0]), _n(p[1]), r, r, f=pel, s=LIÑA, sw=1)]


def virar(formas, cx, cy):
    """Gira un grupo media vuelta alrededor de (cx, cy): lo que está del revés."""
    fora = []
    for g in poner(formas):  # poner deja las rutas con un espacio entre cada pieza
        if g["t"] == "elipse":
            g["cx"], g["cy"] = _n(2 * cx - g["cx"]), _n(2 * cy - g["cy"])
        elif g["t"] == "rrect":
            g["x"], g["y"] = _n(2 * cx - g["x"] - g["w"]), _n(2 * cy - g["y"] - g["h"])
        elif g["t"] == "poli":
            g["p"] = [[_n(2 * cx - a), _n(2 * cy - b)] for a, b in g["p"]]
        else:
            pezas, par = [], []
            for tok in g["d"].split():
                if tok.isalpha():
                    pezas.append(tok)
                    continue
                par.append(float(tok))
                if len(par) == 2:
                    pezas += [str(_n(2 * cx - par[0])), str(_n(2 * cy - par[1]))]
                    par = []
            g["d"] = " ".join(pezas)
        fora.append(g)
    return fora


def frecha(d, punta, cor="#e2574c", sw=2.2):
    """Una flecha: el camino `d` y los tres puntos de la punta."""
    return [ruta(d, s=cor, sw=sw), poli(punta, f=cor, s=cor, sw=1)]


def cadeira_madeira(x, chan_y, w=28, h=34, cor="#b9773f"):
    a = chan_y - h * .5
    return [rrect(x - w / 2, chan_y - h, 4, h, 1.5, f=cor, s=LIÑA, sw=1.4),
            rrect(x + w / 2 - 4, chan_y - h, 4, h, 1.5, f=cor, s=LIÑA, sw=1.4),
            rrect(x - w / 2, chan_y - h + 2, w, 5, 2, f=cor, s=LIÑA, sw=1.4),
            rrect(x - w / 2 - 2, a - 3, w + 4, 6, 2, f=cor, s=LIÑA, sw=1.5)]


def mesa(x, chan_y, w=30, h=26, cor="#b9773f"):
    return [rrect(x - w * .4, chan_y - h, 4, h, 1, f=cor, s=LIÑA, sw=1.3),
            rrect(x + w * .4 - 4, chan_y - h, 4, h, 1, f=cor, s=LIÑA, sw=1.3),
            rrect(x - w / 2, chan_y - h - 3, w, 5, 2, f=cor, s=LIÑA, sw=1.5)]


def maza(x, y, r=4.5):
    return [elipse(x - r * .4, y, r * .75, r, f="#d8342c", s=LIÑA, sw=1), elipse(x + r * .4, y, r * .75, r, f="#d8342c", s=LIÑA, sw=1),
            elipse(x, y, r * .7, r * .8, f="#d8342c"), ruta(f"M{x} {y-r*.8} L{x+1} {y-r*1.5}", s=LIÑA, sw=1.3),
            elipse(x + 2.8, y - r * 1.3, 2.2, 1.2, f="#5a9e46")]


def sombreiro_palla(x, y, t=1.0):
    return poner([elipse(0, 0, 15, 5, f="#e8c36a", s=LIÑA, sw=1.5),
                  ruta("M-8 -1 C-8 -14 8 -14 8 -1 Z", f="#e8c36a", s=LIÑA, sw=1.5),
                  ruta("M-7.6 -3.4 Q0 -1.4 7.6 -3.4", s="#c8553d", sw=2.4)], e=t, dx=x, dy=y)


def caseta(x, chan_y, w=34, h=32, cor="#5aa5c0"):
    return [ruta(f"M{x-w/2} {chan_y} L{x-w/2} {chan_y-h*.55} Q{x} {chan_y-h*1.25} {x+w/2} {chan_y-h*.55} L{x+w/2} {chan_y} Z", f=cor, s=LIÑA, sw=1.6),
            ruta(f"M{x-w*.24} {chan_y} L{x-w*.24} {chan_y-h*.34} Q{x} {chan_y-h*.72} {x+w*.24} {chan_y-h*.34} L{x+w*.24} {chan_y} Z", f="#3d2a1e", s=LIÑA, sw=1.3),
            ruta(f"M{x-w*.44} {chan_y-h*.6} Q{x} {chan_y-h*1.08} {x+w*.44} {chan_y-h*.6}", s="#ffffffaa", sw=1.4)]


def cunca(x, chan_y, w=16, cor="#3c8dd9", auga=False):
    f = [ruta(f"M{x-w/2} {chan_y-6} L{x-w*.38} {chan_y} L{x+w*.38} {chan_y} L{x+w/2} {chan_y-6} Z", f=cor, s=LIÑA, sw=1.4),
         elipse(x, chan_y - 6, w / 2, 2.4, f="#8fd3f4" if auga else "#dbe4ee", s=LIÑA, sw=1.2)]
    return f


# --- autobús

def bus_interior(parede="#cfe8df", chan="#6b7280", y=74):
    return fondo(parede) + [rrect(0, 0, 160, 8, 0, f="#f7f3e3"), rrect(0, y, 160, 100 - y, 0, f=chan),
                            rrect(0, y - 2, 160, 3, 0, f="#4b5563"), ruta("M0 8 L160 8", s="#9bb8ae", sw=1.5)]


def xanela_bus(x, y, w, h, dentro=(), ceo="#bfe6f5"):
    return [rrect(x, y, w, h, 5, f=ceo)] + list(dentro) + [rrect(x, y, w, h, 5, s="#44606e", sw=3)]


def barra(x, y0, y1, cor="#f2b92c"):
    return [ruta(f"M{x} {y0} L{x} {y1}", s=LIÑA, sw=5), ruta(f"M{x} {y0} L{x} {y1}", s=cor, sw=3)]


def boton_parada(x, y, aceso=False):
    f = [rrect(x - 7, y - 8, 14, 16, 3, f="#f2b92c", s=LIÑA, sw=1.4), elipse(x, y, 4.6, 4.6, f="#e2223a", s=LIÑA, sw=1.3),
         elipse(x - 1.4, y - 1.6, 1.4, 1, f="#ffffffaa")]
    return f + (golpes(x, y, 10, "#e2223a", 8, -180, 135) if aceso else [])


def asento(x, chan_y, w=24, cor="#3f6fb0", h=36):
    return [rrect(x - w / 2, chan_y - h, w, h * .66, 6, f=cor, s=LIÑA, sw=1.6),
            rrect(x - w / 2 - 2, chan_y - h * .42, w + 4, 7, 3, f=cor, s=LIÑA, sw=1.6),
            rrect(x - 2, chan_y - h * .24, 4, h * .24, 1, f="#4b5563", s=LIÑA, sw=1)]


def volante(x, y, r=11):
    return [elipse(x, y, r, r, s=LIÑA, sw=4.6), elipse(x, y, r, r, s="#475569", sw=2.8),
            ruta(f"M{x-r} {y} L{x+r} {y} M{x} {y} L{x} {y+r}", s="#475569", sw=2)]


def limpaparabrisas(x, y, t=1.0):
    return [ruta(f"M{x} {y} L{x-10*t} {y-13*t}", s=NEGRO, sw=2), ruta(f"M{x-13*t} {y-9*t} L{x-6*t} {y-17*t}", s=NEGRO, sw=2.6),
            ruta(f"M{x-16*t} {y-3*t} Q{x-20*t} {y-18*t} {x-6*t} {y-21*t}", s="#ffffffcc", sw=1.2)]


def fonte(x, chan_y, w=40, chorros=1, cor="#b9b3a6", auga="#49a9e0", alto=30):
    f = []
    top = chan_y - 13
    for k in range(chorros):
        cx = x + (k - (chorros - 1) / 2) * w * .34
        d = f"M{_n(cx)} {top-4} L{_n(cx)} {chan_y-alto}"
        f += [ruta(d, s=auga, sw=5)]
        for l in (-1, 1):
            f.append(ruta(f"M{_n(cx)} {chan_y-alto} Q{_n(cx+l*8)} {chan_y-alto-5} {_n(cx+l*10)} {top-2}", s=auga, sw=2.4))
    f += [rrect(x - 3, top - 6, 6, 8, 1, f=cor, s=LIÑA, sw=1.2),
          ruta(f"M{x-w/2} {top} L{x-w*.4} {chan_y} L{x+w*.4} {chan_y} L{x+w/2} {top} Z", f=cor, s=LIÑA, sw=1.6),
          elipse(x, top, w / 2, 3.6, f=auga, s=LIÑA, sw=1.6)]
    return f


def portal(x, chan_y, w=18, h=30, cor="#2f6fd0"):
    return [rrect(x - w / 2 - 3, chan_y - h - 3, w + 6, h + 3, 2, f="#f4e6c8", s=LIÑA, sw=1.3),
            rrect(x - w / 2, chan_y - h, w, h, w * .3, f=cor, s=LIÑA, sw=1.5), elipse(x + w * .24, chan_y - h * .45, 1.4, 1.4, f="#ffd23f")]


def panaderia(x, chan_y, w=34, h=30):
    f = [rrect(x, chan_y - h, w, h, 1, f="#f4d9a8", s=LIÑA, sw=1.4),
         rrect(x + 3, chan_y - h * .62, w - 6, h * .42, 1, f="#fff6df", s=LIÑA, sw=1.2)]
    for k in range(3):
        cx = x + 3 + (w - 6) * (k + .5) / 3
        f.append(elipse(_n(cx), _n(chan_y - h * .34), _n((w - 6) / 7.5), 3, f="#d9933f", s=LIÑA, sw=1))
    for k in range(5):
        f.append(ruta(f"M{_n(x+w*k/5)} {chan_y-h} L{_n(x+w*(k+1)/5)} {chan_y-h} Q{_n(x+w*(k+.5)/5)} {chan_y-h+11} {_n(x+w*k/5)} {chan_y-h} Z",
                      f="#e2574c" if k % 2 == 0 else "#ffffff", s=LIÑA, sw=1))
    return f


# --- ropa

def perna_pantalon(x, y, t=1.0, cor="#50703f"):
    return poner([ruta("M-8 0 L8 0 L10 24 L2 24 L0 8 L-2 24 L-10 24 Z", f=cor, s=LIÑA, sw=1.5),
                  ruta("M-8 3 L8 3", s=LIÑA, sw=1)], e=t, dx=x, dy=y)


def xersei(x, y, t=1.0, cor="#e8793a"):
    return poner([ruta("M-7 0 Q0 4 7 0 L16 6 L13 13 L9 11 L9 22 L-9 22 L-9 11 L-13 13 L-16 6 Z", f=cor, s=LIÑA, sw=1.5),
                  ruta("M-9 19 L9 19", s=LIÑA, sw=1)], e=t, dx=x, dy=y)


def calcetins_rolo(x, y, t=1.0, cor="#e2574c", raia="#ffffff"):
    f = []
    for dx in (-5.5, 5.5):
        f += [elipse(dx, 0, 5.2, 4.8, f=cor, s=LIÑA, sw=1.4),
              ruta(f"M{dx-4} -2 Q{dx} 0 {dx+4} -2 M{dx-4} 2 Q{dx} 4 {dx+4} 2", s=raia, sw=1.6)]
    return poner(f, e=t, dx=x, dy=y)


def bota(x, chan_y, t=1.0, cor="#e2574c", espello=False):
    return poner([ruta("M-6 -20 L5 -20 L5 -9 C10 -9 14 -7 14 -3 C14 0 12 0 10 0 L-6 0 Z", f=cor, s=LIÑA, sw=1.6),
                  ruta("M-6 -17 L5 -17", s="#ffffffaa", sw=2)], e=t, dx=x, dy=chan_y, espello=espello)


def calcetin(x, y, t=1.0, cor="#e2574c", raia="#ffffff", espello=False):
    return poner([ruta("M-4 -14 L4 -14 L4 -5 C9 -4 10 3 4 4 C0 4 -4 2 -4 -3 Z", f=cor, s=LIÑA, sw=1.5),
                  ruta("M-4 -10 L4 -10 M-4 -6 L4 -6", s=raia, sw=1.8)], e=t, dx=x, dy=y, espello=espello)


def abrigo_roupa(x, y, t=1.0, cor="#f2b92c"):
    f = [ruta("M-8 0 L8 0 L17 8 L14 18 L10 15 L11 28 L-11 28 L-10 15 L-14 18 L-17 8 Z", f=cor, s=LIÑA, sw=1.5),
         ruta("M-8 0 L0 6 L8 0 M0 6 L0 28", s=LIÑA, sw=1.2)]
    f += [elipse(3, yy, 1.4, 1.4, f=BRANCO, s=LIÑA, sw=.8) for yy in (11, 17, 23)]
    return poner(f, e=t, dx=x, dy=y)


def percheiro(x, y, w=44, cor="#8a5a2b"):
    f = [rrect(x, y, w, 4, 2, f=cor, s=LIÑA, sw=1.3)]
    for k in range(3):
        f.append(elipse(_n(x + w * (k + .5) / 3), y + 5, 2, 2, f=cor, s=LIÑA, sw=1))
    return f


def gorro_la(x, y, t=1.0, cor="#3c8dd9"):
    return poner([ruta("M-8 0 C-8 -14 8 -14 8 0 Z", f=cor, s=LIÑA, sw=1.5), rrect(-9, -2, 18, 5, 2, f=BRANCO, s=LIÑA, sw=1.3),
                  elipse(0, -12, 3, 3, f=BRANCO, s=LIÑA, sw=1.2)], e=t, dx=x, dy=y)


def bufanda_lunares(x, y, t=1.0, cor="#57b38a"):
    f = [rrect(-5, 0, 8, 24, 3, f=cor, s=LIÑA, sw=1.5), rrect(1, 0, 8, 18, 3, f=cor, s=LIÑA, sw=1.5)]
    f += [elipse(a, b, 1.7, 1.7, f=BRANCO) for a, b in ((-1, 6), (-2, 14), (0, 20), (5, 5), (5, 12))]
    return poner(f, e=t, dx=x, dy=y)


def luvas(x, y, t=1.0, cor="#d8476b"):
    f = []
    for dx, l in ((-6, -1), (6, 1)):
        f += [elipse(dx + l * 4.4, 5, 2.2, 3.4, f=cor, s=LIÑA, sw=1.3), rrect(dx - 4, 0, 8, 12, 4, f=cor, s=LIÑA, sw=1.4),
              rrect(dx - 4, 10, 8, 4, 1, f=BRANCO, s=LIÑA, sw=1.1)]
    return poner(f, e=t, dx=x, dy=y)


# --- calle, mapa y carteles

def peixe(x, y, t=1.0, cor="#e8793a"):
    return poner([poli([(4, 0), (11, -5), (11, 5)], f=cor, s=LIÑA, sw=1.2), elipse(-2, 0, 8, 5, f=cor, s=LIÑA, sw=1.2),
                  elipse(-6, -1.4, 1.3, 1.5, f=NEGRO), ruta("M0 -3 Q2 0 0 3", s=LIÑA, sw=.9)], e=t, dx=x, dy=y)


def estrela(x, y, r=6, cor="#f2b92c"):
    p = []
    for k in range(10):
        a = math.radians(-90 + 36 * k)
        q = r if k % 2 == 0 else r * .45
        p.append((_n(x + math.cos(a) * q), _n(y + math.sin(a) * q)))
    return [poli(p, f=cor, s=LIÑA, sw=1)]


def torre_reloxo(x, chan_y, h=50, w=16, cor="#d9cdb4"):
    t = chan_y - h
    return [rrect(x - w / 2, t, w, h, 0, f=cor, s=LIÑA, sw=1.5),
            poli([(x - w / 2 - 2, t), (x, t - w * .7), (x + w / 2 + 2, t)], f="#c8553d", s=LIÑA, sw=1.5),
            elipse(x, t + w * .55, w * .34, w * .34, f=BRANCO, s=LIÑA, sw=1.3),
            ruta(f"M{x} {_n(t+w*.32)} L{x} {_n(t+w*.55)} L{_n(x+w*.18)} {_n(t+w*.55)}", s=NEGRO, sw=1.1)]


def letreiro(x, y, icono="peixe", w=26, h=16):
    """La placa de la calle, sin letras: un dibujo dentro."""
    f = [rrect(x - w / 2, y - h / 2, w, h, 2.5, f="#f7f3e3", s=LIÑA, sw=1.6), rrect(x - w / 2 + 1.8, y - h / 2 + 1.8, w - 3.6, h - 3.6, 1.5, s="#2f6fd0", sw=1.4)]
    return f + (peixe(x - 1, y, w / 30) if icono == "peixe" else estrela(x, y, h * .36))


def mapa(x, y, w=40, h=28, marca="todo"):
    """El plano del tesoro: camino, pez, torre con reloj y fuente. Papel crema."""
    f = [rrect(x, y, w, h, 2, f="#f9ecc4", s=LIÑA, sw=1.5),
         ruta(f"M{_n(x+w/3)} {y+1} L{_n(x+w/3)} {y+h-1} M{_n(x+2*w/3)} {y+1} L{_n(x+2*w/3)} {y+h-1}", s="#d8c28a", sw=.8)]
    # El camino: del pez (abajo) a la fuente (a la derecha de la lámina).
    pts = [(.24, .74), (.33, .7), (.42, .68), (.5, .66), (.58, .64), (.66, .6), (.72, .52), (.76, .44)]
    f += [elipse(_n(x + w * a), _n(y + h * b), _n(max(w / 55, .7)), _n(max(w / 55, .7)), f="#c8553d") for a, b in pts]
    f += peixe(x + w * .15, y + h * .73, w / 95)
    f += torre_reloxo(x + w * .22, y + h * .48, h * .24, w * .11)
    if marca == "estrela":
        f += estrela(x + w * .5, y + h * .28, w * .09)
    fx, fy = x + w * .8, y + h * .38
    f += [ruta(f"M{_n(fx-w*.1)} {_n(fy-h*.06)} L{_n(fx-w*.06)} {_n(fy+h*.04)} L{_n(fx+w*.06)} {_n(fy+h*.04)} L{_n(fx+w*.1)} {_n(fy-h*.06)} Z", f="#b9b3a6", s=LIÑA, sw=1),
          ruta(f"M{_n(fx)} {_n(fy-h*.06)} L{_n(fx)} {_n(fy-h*.24)} M{_n(fx)} {_n(fy-h*.24)} Q{_n(fx-w*.07)} {_n(fy-h*.3)} {_n(fx-w*.08)} {_n(fy-h*.1)} "
               f"M{_n(fx)} {_n(fy-h*.24)} Q{_n(fx+w*.07)} {_n(fy-h*.3)} {_n(fx+w*.08)} {_n(fy-h*.1)}", s="#2f8fd0", sw=1.4)]
    return f


def bicicleta(x, chan_y, t=1.0, cor="#2f8f7a"):
    f = []
    for cx in (-13, 13):
        f += [elipse(cx, -9, 9, 9, s=NEGRO, sw=2.4), ruta(f"M{cx-9} -9 L{cx+9} -9 M{cx} -18 L{cx} 0", s="#6b7280", sw=.8)]
    f += [ruta("M-13 -9 L-4 -21 L9 -21 L13 -9 M-4 -21 L1 -9 L9 -21 M-13 -9 L1 -9", s=cor, sw=2.4),
          ruta("M-7 -23 L-1 -23 M9 -21 L7 -27 L12 -27", s=LIÑA, sw=2)]
    return poner(f, e=t, dx=x, dy=chan_y)


def nube_ceo(x, y, t=1.0):
    return poner([elipse(-9, 2, 9, 6, f=BRANCO), elipse(2, -2, 11, 9, f=BRANCO), elipse(12, 3, 8, 5, f=BRANCO), rrect(-10, 1, 24, 7, 3, f=BRANCO)], e=t, dx=x, dy=y)


def muro_pedra(x, y, w, h, cor="#c9bda6"):
    f = [rrect(x, y, w, h, 2, f=cor, s=LIÑA, sw=1.5)]
    filas = max(2, int(h // 8))
    for i in range(filas):
        yy = y + h * i / filas
        if i:
            f.append(ruta(f"M{x+1} {_n(yy)} L{x+w-1} {_n(yy)}", s="#9c907a", sw=1))
        xx = x + (9 if i % 2 else 17)
        while xx < x + w - 3:
            f.append(ruta(f"M{_n(xx)} {_n(yy)} L{_n(xx)} {_n(yy+h/filas)}", s="#9c907a", sw=1))
            xx += 17
    return f


def oliveira(x, chan_y, alto=70, olivas=True):
    """El olivo viejo: tronco retorcido y tres ramas gordas bien separadas."""
    f = []
    polas = ["M-2 -32 C-10 -40 -24 -38 -30 -52", "M0 -32 C6 -46 -6 -54 1 -68", "M3 -32 C12 -40 24 -38 31 -53"]
    for d in polas:
        f += [ruta(d, s=LIÑA, sw=10), ruta(d, s="#9a7b52", sw=7.4)]
    f += [ruta("M-11 0 C-4 -8 -14 -18 -7 -26 C-4 -31 -8 -34 -4 -36 L6 -36 C10 -30 2 -26 8 -18 C14 -10 6 -6 13 0 Z", f="#9a7b52", s=LIÑA, sw=1.8),
          ruta("M-4 -6 C2 -12 -6 -18 0 -30 M5 -8 C3 -14 7 -18 4 -24", s="#6f5536", sw=1.5)]
    for cx, cy in ((-31, -57), (1, -74), (32, -58)):
        for dx, dy, rx, ry in ((-8, 2, 10, 8), (8, 2, 10, 8), (0, -4, 11, 9)):
            f.append(elipse(cx + dx, cy + dy, rx, ry, f="#7f9f72", s=LIÑA, sw=1.3))
        f.append(elipse(cx, cy + 2, 12, 7, f="#7f9f72"))
        if olivas:
            f += [elipse(cx + a, cy + b, 2, 2.6, f="#3f5a2a") for a, b in ((-8, 4), (2, -2), (9, 5))]
    return poner(f, e=alto / 85, dx=x, dy=chan_y)


def man_aberta(x, y, t=1.0, pel="#f6c39a", dedos=5):
    """Una mano grande, de frente, con `dedos` extendidos; (x, y) es el centro de la palma."""
    pos = [(-17, -2, -25, -10), (-9, -8, -12, -28), (0, -9, 0, -32), (9, -8, 12, -28), (15, -3, 23, -19)]
    cales = {1: (1,), 2: (1, 2), 3: (1, 2, 3), 4: (1, 2, 3, 4), 5: (0, 1, 2, 3, 4)}[dedos]
    f = []
    for i, (a, b, c, d) in enumerate(pos):
        if i not in cales:
            c, d = a * 1.05, b - .5
        f += [ruta(f"M{a} {b} L{c} {d}", s=LIÑA, sw=10.5), ruta(f"M{a} {b} L{c} {d}", s=pel, sw=8)]
    f += [elipse(0, 2, 15, 14, f=pel, s=LIÑA, sw=1.3)]
    f += [elipse(0, 1, 13.4, 12, f=pel)]
    return poner(f, e=t, dx=x, dy=y)


# --- bocadillos y sus dibujos

def igrexa(x, y, t=1.0):
    return poner([rrect(-9, -8, 18, 14, 0, f="#f4e6c8", s=LIÑA, sw=1.2), poli([(-11, -8), (0, -16), (11, -8)], f="#c8553d", s=LIÑA, sw=1.2),
                  ruta("M0 -23 L0 -16 M-3 -20 L3 -20", s=LIÑA, sw=1.5), ruta("M-3 6 L-3 0 Q0 -4 3 0 L3 6 Z", f="#7a4a24", s=LIÑA, sw=1)], e=t, dx=x, dy=y)


def pola(x, y, t=1.0):
    f = [ruta("M-9 8 C-3 3 2 -3 9 -9", s="#7a5a36", sw=2.6)]
    for a, b, rx, ry in ((-8, 1, 4.5, 2.4), (-1, 5, 4.5, 2.4), (-2, -6, 4.5, 2.4), (6, 0, 4.5, 2.4), (9, -12, 3, 3.6)):
        f.append(elipse(a, b, rx, ry, f="#6f9a5c", s=LIÑA, sw=.9))
    return poner(f, e=t, dx=x, dy=y)


def arborino(x, y, t=1.0):
    return poner([ruta("M-4 8 C-1 4 -4 0 -1 -3 L3 -3 C4 1 1 4 4 8 Z", f="#9a7b52", s=LIÑA, sw=1.1),
                  elipse(-6, -6, 6, 5, f="#7f9f72", s=LIÑA, sw=1.1), elipse(6, -6, 6, 5, f="#7f9f72", s=LIÑA, sw=1.1),
                  elipse(0, -10, 7, 6, f="#7f9f72", s=LIÑA, sw=1.1), elipse(-2, -9, 1.2, 1.6, f="#3f5a2a"), elipse(5, -5, 1.2, 1.6, f="#3f5a2a")], e=t, dx=x, dy=y)


def zapato(x, y, t=1.0, cor="#7a4a24"):
    return poner([ruta("M-11 4 L-11 -5 C-7 -8 -4 -6 -2 -3 C3 -2 11 -2 11 4 Z", f=cor, s=LIÑA, sw=1.4),
                  ruta("M-11 4 L11 4", s="#f7f3e3", sw=1.8), ruta("M-3 -2 L1 -5 M0 -1 L4 -4", s="#f7f3e3", sw=1)], e=t, dx=x, dy=y)


# --- piezas de aula: bloques, carrito, muñeca, caja, conchas y fotos

def bloque(x, y, w=10, h=7, cor="#e2574c"):
    """Un bloque de juguete; (x, y) es el centro de su base."""
    return [rrect(_n(x - w / 2), _n(y - h), w, h, 1.4, f=cor, s=LIÑA, sw=1.2),
            ruta(f"M{_n(x-w/2+2)} {_n(y-h+2)} L{_n(x+w/2-2)} {_n(y-h+2)}", s="#ffffff99", sw=1)]


BLOQUES = ("#e2574c", "#f2b92c", "#3c8dd9", "#57b38a", "#9a6fd4")


def torre(x, chan_y, n, w=11, h=7, paso=0.0, desde=0):
    f = []
    for k in range(n):
        f += bloque(x + (paso if k % 2 else 0), chan_y - k * h, w, h, BLOQUES[(k + desde) % 5])
    return f


def porta_aula(x, chan_y, w=34, h=66, cor="#7fb7a6"):
    """El hueco de la puerta abierta, con el marco; lo que entra se pinta encima."""
    return [rrect(x - w / 2 - 3, chan_y - h - 3, w + 6, h + 3, 2, f="#a8703c", s=LIÑA, sw=1.6),
            rrect(x - w / 2, chan_y - h, w, h, 1, f="#dff1f7", s=LIÑA, sw=1.2),
            poli([(x - w / 2, chan_y - h), (x - w / 2 + 7, chan_y - h + 5), (x - w / 2 + 7, chan_y - 3), (x - w / 2, chan_y)], f=cor, s=LIÑA, sw=1.3)]


def carrito(x, chan_y, w=36, cor="#d8342c", asa=-1, dentro=()):
    """Carrito de juguete: caja baja, dos ruedas y un asa al lado `asa`."""
    ex = x + asa * w / 2
    f = [ruta(f"M{_n(ex)} {chan_y-15} L{_n(ex+asa*7)} {chan_y-31}", s=LIÑA, sw=4.4),
         ruta(f"M{_n(ex)} {chan_y-15} L{_n(ex+asa*7)} {chan_y-31}", s=cor, sw=2.4),
         ruta(f"M{_n(ex+asa*3)} {chan_y-31} L{_n(ex+asa*11)} {chan_y-31}", s=LIÑA, sw=4)]
    f += list(dentro)
    f.append(ruta(f"M{_n(x-w/2)} {chan_y-19} L{_n(x+w/2)} {chan_y-19} L{_n(x+w/2-3)} {chan_y-7} L{_n(x-w/2+3)} {chan_y-7} Z", f=cor, s=LIÑA, sw=1.8))
    for l in (-1, 1):
        cx = _n(x + l * w * .3)
        f += [elipse(cx, chan_y - 5, 5, 5, f="#374151", s=LIÑA, sw=1.4), elipse(cx, chan_y - 5, 1.6, 1.6, f="#f7f3e3")]
    return f


def boneca(x, y, t=1.0, vestido="#b99be6"):
    """Muñeca de trapo; (x, y) es el centro de su base."""
    f = [ruta("M-3 -2 L-4 2 M3 -2 L4 2", s=LIÑA, sw=3.4), ruta("M-3 -2 L-4 2 M3 -2 L4 2", s="#f6c39a", sw=1.8),
         ruta("M-7 -1 L-3 -12 L3 -12 L7 -1 Z", f=vestido, s=LIÑA, sw=1.4),
         ruta("M-3 -10 L-8 -6 M3 -10 L8 -6", s=LIÑA, sw=3.4), ruta("M-3 -10 L-8 -6 M3 -10 L8 -6", s="#f6c39a", sw=1.8),
         elipse(-5.6, -17, 2.6, 3.6, f="#c8521c", s=LIÑA, sw=1), elipse(5.6, -17, 2.6, 3.6, f="#c8521c", s=LIÑA, sw=1),
         elipse(0, -17, 6, 6, f="#ffd9bd", s=LIÑA, sw=1.4), ruta("M-6 -19 C-3 -25 3 -25 6 -19 C2 -21 -2 -21 -6 -19 Z", f="#c8521c", s=LIÑA, sw=1),
         elipse(-2, -17, .9, 1.1, f=NEGRO), elipse(2, -17, .9, 1.1, f=NEGRO), ruta("M-2 -14 Q0 -12.6 2 -14", s=LIÑA, sw=1)]
    return poner(f, e=t, dx=x, dy=y)


def cuncha(x, y, t=1.0, cor="#f49ac1", raia=None):
    """Concha en abanico; (x, y) es la charnela, abajo."""
    f = [ruta("M0 0 L-9 -4 C-12 -10 -7 -14 -4 -12 C-3 -16 3 -16 4 -12 C7 -14 12 -10 9 -4 Z", f=cor, s=LIÑA, sw=1.4),
         ruta("M0 -1 L-6 -10 M0 -1 L0 -12 M0 -1 L6 -10", s=raia or "#ffffffbb", sw=1.8 if raia else 1)]
    return poner(f, e=t, dx=x, dy=y)


def caixa(x, chan_y, w=34, h=16, cor="#c89a62", dentro=()):
    """Caja de cartón abierta; `dentro` asoma por la boca."""
    y = chan_y - h
    f = [poli([(x - w / 2, y), (x - w / 2 - 6, y - 7), (x - w / 2 + 6, y - 8)], f="#dcb27c", s=LIÑA, sw=1.3),
         poli([(x + w / 2, y), (x + w / 2 + 6, y - 7), (x + w / 2 - 6, y - 8)], f="#dcb27c", s=LIÑA, sw=1.3),
         poli([(x - w / 2, y), (x - w / 2 + 5, y - 7), (x + w / 2 - 5, y - 7), (x + w / 2, y)], f="#8a6234", s=LIÑA, sw=1.2)]
    f += list(dentro)
    f += [rrect(_n(x - w / 2), _n(y), w, h, 1.5, f=cor, s=LIÑA, sw=1.6),
          ruta(f"M{x} {_n(y+1)} L{x} {_n(y+6)}", s="#a8783f", sw=2.4)]
    return f


def espiña(x, y, t=1.0):
    return poner([ruta("M-11 0 L8 0 M-6 -5 L-5 0 L-6 5 M-1 -5.6 L0 0 L-1 5.6 M4 -4.4 L5 0 L4 4.4", s=LIÑA, sw=3),
                  ruta("M-11 0 L8 0 M-6 -5 L-5 0 L-6 5 M-1 -5.6 L0 0 L-1 5.6 M4 -4.4 L5 0 L4 4.4", s="#f7f3e3", sw=1.4),
                  poli([(8, 0), (10, -6), (17, 0), (10, 6)], f="#f7f3e3", s=LIÑA, sw=1.3), elipse(12, -1.4, 1.2, 1.2, f=NEGRO),
                  poli([(-11, 0), (-17, -6), (-14, 0), (-17, 6)], f="#f7f3e3", s=LIÑA, sw=1.3)], e=t, dx=x, dy=y)


def carina(x, y, r, quen):
    """Una cara de foto: avoa, nai, pai, bebe, neno, nena."""
    pelo = {"avoa": "#e8e5e0", "nai": "#7a3f1d", "pai": "#3a2418", "bebe": "#c9a05a", "neno": "#6b4423", "nena": "#1f1a1a", "avoa2": "#f1efea"}[quen]
    f = []
    if quen == "avoa":
        f.append(elipse(x, _n(y - r * 1.1), _n(r * .55), _n(r * .48), f=pelo, s=LIÑA, sw=1))
    if quen == "nai":
        f.append(elipse(x, _n(y + r * .2), _n(r * 1.35), _n(r * 1.35), f=pelo, s=LIÑA, sw=1))
    if quen == "nena":
        for l in (-1, 1):
            f.append(elipse(_n(x + l * r * 1.1), _n(y + r * .5), _n(r * .4), _n(r * .8), f=pelo, s=LIÑA, sw=1))
    f.append(elipse(x, y, r, r, f="#f6c39a", s=LIÑA, sw=1.2))
    if quen == "bebe":
        f.append(ruta(f"M{x} {_n(y-r)} q{_n(r*.5)} {_n(-r*.6)} {_n(r*.1)} {_n(-r*.7)}", s=pelo, sw=1.6))
    else:
        f.append(ruta(f"M{_n(x-r)} {_n(y-r*.1)} C{_n(x-r)} {_n(y-r*1.35)} {_n(x+r)} {_n(y-r*1.35)} {_n(x+r)} {_n(y-r*.1)} "
                      f"C{_n(x+r*.4)} {_n(y-r*.7)} {_n(x-r*.4)} {_n(y-r*.5)} {_n(x-r)} {_n(y-r*.1)} Z", f=pelo, s=LIÑA, sw=1))
    for l in (-1, 1):
        f.append(elipse(_n(x + l * r * .36), _n(y + r * .05), _n(r * .11), _n(r * .14), f=NEGRO))
        if quen == "avoa":
            f.append(elipse(_n(x + l * r * .36), _n(y + r * .05), _n(r * .3), _n(r * .28), s="#8a5a2b", sw=1))
    if quen == "pai":
        f.append(ruta(f"M{_n(x-r*.8)} {_n(y+r*.35)} C{_n(x-r*.6)} {_n(y+r*1.2)} {_n(x+r*.6)} {_n(y+r*1.2)} {_n(x+r*.8)} {_n(y+r*.35)} "
                      f"Q{x} {_n(y+r*.75)} {_n(x-r*.8)} {_n(y+r*.35)} Z", f=pelo))
    if quen == "bebe":
        f.append(elipse(x, _n(y + r * .52), _n(r * .24), _n(r * .2), f="#8f1d2c"))
    else:
        f.append(ruta(f"M{_n(x-r*.34)} {_n(y+r*.48)} Q{x} {_n(y+r*.76)} {_n(x+r*.34)} {_n(y+r*.48)}", s="#3b2414" if quen != "pai" else "#ffffff", sw=1.1))
    return f


def foto(x, y, w, h, caras):
    """Foto de familia con marco; `caras` son (dx, dy, radio, quién) desde la esquina."""
    f = [rrect(x, y, w, h, 2.5, f="#f7f3e3", s=LIÑA, sw=1.8), rrect(x + 2.5, y + 2.5, w - 5, h - 5, 1, f="#bfe6f5", s="#a8703c", sw=1.2)]
    for dx, dy, r, quen in caras:
        f += carina(x + dx, y + dy, r, quen)
    return f


# ------------------------------------------------------------------ o bebé (0 a 2 anos)
# Cabeza grande, corpo curto e brazos e pernas gordechos. Posturas: "sentado",
# "de_pe" (os primeiros pasos), "gatea" (cara á dereita) e "tumbado" (de
# costas, coa cabeza á esquerda). En brazos: un sentado ou un tumbado e, por
# riba, o brazo de quen o colle.

def xiro_formas(formas, graos, cx, cy):
    """Xira (no sentido do reloxo) calquera grupo arredor de (cx, cy)."""
    c, s = math.cos(math.radians(graos)), math.sin(math.radians(graos))

    def q(a, b):
        return _n(cx + (a - cx) * c - (b - cy) * s), _n(cy + (a - cx) * s + (b - cy) * c)

    fora = []
    for g in poner(formas):
        g = dict(g)
        if g["t"] == "elipse":
            x, y, rx, ry, k = g.pop("cx"), g.pop("cy"), g.pop("rx"), g.pop("ry"), .5523
            g["t"] = "ruta"
            g["d"] = (f"M {x-rx} {y} C {x-rx} {y-ry*k} {x-rx*k} {y-ry} {x} {y-ry} C {x+rx*k} {y-ry} {x+rx} {y-ry*k} {x+rx} {y} "
                      f"C {x+rx} {y+ry*k} {x+rx*k} {y+ry} {x} {y+ry} C {x-rx*k} {y+ry} {x-rx} {y+ry*k} {x-rx} {y} Z")
        if g["t"] == "rrect":
            x, y, w, h = g.pop("x"), g.pop("y"), g.pop("w"), g.pop("h")
            g.pop("r", None)
            g["t"] = "poli"
            g["p"] = [[x, y], [x + w, y], [x + w, y + h], [x, y + h]]
        if g["t"] == "poli":
            g["p"] = [list(q(*pt)) for pt in g["p"]]
        elif g["t"] == "ruta":
            pezas, par = [], []
            for tok in g["d"].split():
                if tok[0].isalpha():
                    pezas.append(tok[0])
                    tok = tok[1:]
                    if not tok:
                        continue
                par.append(float(tok))
                if len(par) == 2:
                    pezas += [str(v) for v in q(*par)]
                    par = []
            g["d"] = " ".join(pezas)
        else:
            raise ValueError("xiro_formas: só elipses, rutas e polígonos")
        fora.append(g)
    return fora


def cara_bebe(ollos="abertos", boca="sorriso", mira=(0, 0), R=21):
    """Os trazos da cara dun bebé, cos ollos baixos e grandes e as meixelas cheas."""
    mx, my = mira[0] * 4.4, mira[1] * 3
    f = []
    for l in (-1, 1):
        ox, oy = l * 8.4 + mx, 3 + my
        if ollos == "pechados":
            f.append(ruta(f"M{_n(ox-3.6)} {_n(oy)} Q{_n(ox)} {_n(oy+3.6)} {_n(ox+3.6)} {_n(oy)}", s=NEGRO, sw=2))
        elif ollos == "risa":
            f.append(ruta(f"M{_n(ox-3.8)} {_n(oy+1.6)} Q{_n(ox)} {_n(oy-3.8)} {_n(ox+3.8)} {_n(oy+1.6)}", s=NEGRO, sw=2.1))
        else:
            g = 1.18 if ollos == "grandes" else 1
            f += [elipse(_n(ox), _n(oy), _n(3.4 * g), _n(4.1 * g), f=NEGRO),
                  elipse(_n(ox + 1 + mira[0] * .7), _n(oy - 1.5 + mira[1] * .6), 1.35, 1.45, f=BRANCO),
                  elipse(_n(ox - 1.2), _n(oy + 1.7), .6, .6, f=BRANCO)]
        cella = {"preocupado": (-2 * l, 2 * l), "sorpresa": (-2.2, -2.2)}.get(ollos)
        if cella is not None:
            if ollos == "sorpresa":
                cella = (-2.4, -2.4)
            f.append(ruta(f"M{_n(ox-3)} {_n(oy-7.4+cella[0])} L{_n(ox+3)} {_n(oy-7.4+cella[1])}", s=LIÑA, sw=1.4))
        f.append(elipse(_n(l * 13.4 + mx * .7), _n(9.6 + my * .7), 4.2, 2.9, f=MEIXELA))
    bx, by = mx * 1.1, 11.4 + my * .9
    f.append(ruta(f"M{_n(bx-1.3)} {_n(by-3)} Q{_n(bx)} {_n(by-1.6)} {_n(bx+1.3)} {_n(by-3)}", s="#3b241466", sw=1.3))
    if boca == "aberta":
        f += [ruta(f"M{_n(bx-5.4)} {_n(by)} Q{_n(bx)} {_n(by+1.4)} {_n(bx+5.4)} {_n(by)} Q{_n(bx+3.4)} {_n(by+8.6)} {_n(bx)} {_n(by+8.6)} "
                   f"Q{_n(bx-3.4)} {_n(by+8.6)} {_n(bx-5.4)} {_n(by)} Z", f="#8f1d2c", s=LIÑA, sw=1.4),
              elipse(_n(bx), _n(by + 6), 2.8, 1.6, f="#f27c8d"), rrect(_n(bx - 2.2), _n(by + .9), 2, 1.8, .5, f=BRANCO),
              rrect(_n(bx + .2), _n(by + .9), 2, 1.8, .5, f=BRANCO)]
    elif boca == "o":
        f.append(elipse(_n(bx), _n(by + 3), 2.6, 3, f="#8f1d2c", s=LIÑA, sw=1.3))
    elif boca == "pucheiro":
        f += [ruta(f"M{_n(bx-4.6)} {_n(by+5)} Q{_n(bx)} {_n(by-1.6)} {_n(bx+4.6)} {_n(by+5)} Q{_n(bx)} {_n(by+2.8)} {_n(bx-4.6)} {_n(by+5)} Z",
                   f="#e98a93", s=LIÑA, sw=1.5)]
    elif boca == "recta":
        f.append(ruta(f"M{_n(bx-3)} {_n(by+2.4)} L{_n(bx+3)} {_n(by+2.4)}", s=LIÑA, sw=1.9))
    elif boca == "bico":
        f += [elipse(_n(bx), _n(by + 2.6), 4.2, 3.6, f="#e98a93", s=LIÑA, sw=1.4), elipse(_n(bx), _n(by + 2.6), 1.5, 1.7, f="#8f1d2c")]
    elif boca == "lingua":
        f += [ruta(f"M{_n(bx-5.4)} {_n(by)} Q{_n(bx)} {_n(by+2)} {_n(bx+5.4)} {_n(by)}", s=LIÑA, sw=1.8),
              ruta(f"M{_n(bx-3.8)} {_n(by+1)} L{_n(bx+3.8)} {_n(by+1)} C{_n(bx+5.4)} {_n(by+11)} {_n(bx-5.4)} {_n(by+11)} {_n(bx-3.8)} {_n(by+1)} Z", f="#ef7f91", s=LIÑA, sw=1.3),
              ruta(f"M{_n(bx)} {_n(by+2)} L{_n(bx)} {_n(by+6)}", s="#c94f6a", sw=1)]
    elif boca == "media":
        f.append(ruta(f"M{_n(bx-3.6)} {_n(by+2.4)} Q{_n(bx+1)} {_n(by+3.6)} {_n(bx+4.4)} {_n(by+.4)}", s=LIÑA, sw=1.8))
    else:
        f.append(ruta(f"M{_n(bx-4.8)} {_n(by+.6)} Q{_n(bx)} {_n(by+5.8)} {_n(bx+4.8)} {_n(by+.6)}", s=LIÑA, sw=1.9))
    return f


def cabeza_bebe(pel="#f6c39a", pelo="pelusa", cor_pelo="#5b3418", ollos="abertos", boca="sorriso",
                mira=(0, 0), lazo=None, gorro=None):
    """A cabeza enteira, centrada en (0, 0) e de raio 21."""
    R = 21
    tras, diante = [], []
    if pelo == "pelusa":
        diante = [ruta("M-2 -20 C-8 -26 -2 -31 4 -28 C0 -27 -1 -25 1 -22", s=cor_pelo, sw=2.6),
                  ruta("M-12 -15 Q-8 -20 -3 -18 M4 -18.6 Q9 -19.6 13 -14.6", s=cor_pelo, sw=2.2)]
    elif pelo == "cola":
        tras = [ruta("M-3 -19 C-14 -34 6 -39 10 -30 C14 -38 24 -28 13 -24 C10 -22 6 -20 3 -19 Z", f=cor_pelo, s=LIÑA, sw=1.6)]
        diante = [ruta("M-21.4 -1 C-23 -28 23 -28 21.4 -1 C17 -12 8 -15 -1 -11 C-8 -8 -16 -9 -21.4 -1 Z", f=cor_pelo, s=LIÑA, sw=1.6),
                  elipse(3, -20.6, 4.4, 2.8, f=lazo or "#ffd23f", s=LIÑA, sw=1.3)]
    else:
        tras, diante = _pelo(pelo, R, cor_pelo, lazo or "#ffd23f")
    f = [elipse(-R + .6, 4, 4, 4.6, f=pel, s=LIÑA, sw=1.7), elipse(R - .6, 4, 4, 4.6, f=pel, s=LIÑA, sw=1.7),
         elipse(0, 0, R + .6, R * .96, f=pel, s=LIÑA, sw=2)]
    f += cara_bebe(ollos, boca, mira) + diante
    if lazo and pelo != "cola":
        f += [ruta("M3 -21 C-9 -31 -10 -14 3 -20 C16 -14 16 -31 3 -21 Z", f=lazo, s=LIÑA, sw=1.5), elipse(3, -20.5, 2.6, 2.6, f=lazo, s=LIÑA, sw=1.3)]
    if gorro:
        f += [ruta("M-21.6 -6 C-22 -31 22 -31 21.6 -6 Z", f=gorro, s=LIÑA, sw=1.8), rrect(-22.6, -11, 45.2, 7, 3.5, f=gorro, s=LIÑA, sw=1.6),
              elipse(0, -26.5, 4.2, 4.2, f=gorro, s=LIÑA, sw=1.6)]
    return tras, f


def bebe(x, chan_y, alto=42, pose="sentado", pel="#f6c39a", pelo="pelusa", cor_pelo="#5b3418",
         roupa="#3c8dd9", perna=None, pe=None, peto=None, estrelas=None, raias=None, babeiro=None,
         ollos="abertos", boca="sorriso", mira=(0, 0), lazo=None, gorro=None,
         man_e=None, man_d=None, pe_e=None, pe_d=None, cab=(0, 0), braco=1.0,
         barriga=0.0, xiro_cab=None, brazos="diante", sin_cabeza=False, sin_brazos=False, pernas_diante=False, sin_pernas=False):
    """Un bebé apoiado en (x, chan_y). `alto` é o que mide sentado.

    man_e/man_d e pe_e/pe_d son puntos DA ESCENA. perna: cor da perna (None: a
    do peto ou da roupa; a propia pel se vai en body). pe: cor do patuco (None:
    descalzo). barriga arquea a tripa do tumbado cara arriba.
    """
    e = alto / 66.0

    def loc(p):
        return ((p[0] - x) / e, (p[1] - chan_y) / e)

    perna = perna or peto or roupa
    peza = peto or roupa
    if pose == "sentado":
        omb, cadeiras, cabeza = ((-12, -27), (12, -27)), ((-9, -8), (9, -8)), (0, -49)
        mans, pes = ((-21, -11), (21, -11)), ((-26, -5), (26, -5))
    elif pose == "de_pe":
        omb, cadeiras, cabeza = ((-12, -38), (12, -38)), ((-7, -20), (7, -20)), (0, -61)
        mans, pes = ((-23, -24), (23, -24)), ((-10, -4), (10, -4))
    elif pose == "gatea":
        omb, cadeiras, cabeza = ((2, -25), (13, -25)), ((-19, -19), (-13, -19)), (20, -47)
        mans, pes = ((1, -4), (20, -4)), ((-33, -5), (-27, -3))
    else:  # tumbado
        omb, cadeiras, cabeza = ((-4, -20), (4, -14)), ((24, -15), (27, -11)), (-23, -22)
        mans, pes = ((3, -40), (17, -31)), ((40, -30), (47, -18))
    mans = [loc(man_e) if man_e else mans[0], loc(man_d) if man_d else mans[1]]
    pes = [loc(pe_e) if pe_e else pes[0], loc(pe_d) if pe_d else pes[1]]

    def brazo_(i):
        a, b = omb[i], mans[i]
        lado = -1 if i == 0 else 1
        if pose == "gatea":
            lado = 1
        m, b = _dobrar(a, b, 24 * braco, lado if b[1] > a[1] - 4 else -lado)
        pun = (b[0] * .82 + m[0] * .18, b[1] * .82 + m[1] * .18)
        return _tubo(a, m, pun, roupa, 9.4) + [elipse(_n(b[0]), _n(b[1]), 5.2, 5, f=pel, s=LIÑA, sw=1.6)]

    def perna_(i):
        a, b = cadeiras[i], pes[i]
        if pose == "gatea":
            m = (a[0] + 1, -4.5)
        else:
            d = math.dist(a, b)
            lado = (-1 if i == 0 else 1) if pose != "tumbado" else -1
            m, b = _dobrar(a, b, max(d + (7 if pose == "tumbado" else .5), 10), lado)
        f = _tubo(a, m, b, perna, 11.6)
        dx = 0 if pose == "tumbado" or pose == "gatea" else (-1 if i == 0 else 1)
        if pose == "sentado":
            f += [elipse(_n(b[0] + dx * 1.5), _n(b[1]), 6.6, 7, f=pe or pel, s=LIÑA, sw=1.7)]
            if not pe:
                f += [elipse(_n(b[0] + dx * 1.5), _n(b[1] + 1.6), 3.2, 3, f="#e9a178")]
                f += [elipse(_n(b[0] + dx * 1.5 + k * 3), _n(b[1] - 3.8 + abs(k) * .8), 1.2, 1.2, f="#e9a178") for k in (-1, 0, 1)]
        else:
            f += [elipse(_n(b[0] + dx * 2), _n(b[1]), 7, 5.2, f=pe or pel, s=LIÑA, sw=1.7)]
        return f

    if pose in ("sentado", "de_pe"):
        s, h = (omb[0][1] - 5), cadeiras[0][1] + 7
        corpo = (f"M-11 {s+1} Q0 {s-3} 11 {s+1} C18 {s+7} 19 {h-9} 16 {h-3} Q11 {h+3} 0 {h+3} "
                 f"Q-11 {h+3} -16 {h-3} C-19 {h-9} -18 {s+7} -11 {s+1} Z")
        peito = (0, s + (h - s) * .52)
    elif pose == "gatea":
        corpo = "M12 -33 C2 -32 -8 -35 -18 -31 C-29 -27 -29 -11 -18 -10 C-8 -9 2 -14 12 -15 C20 -17 20 -32 12 -33 Z"
        peito = (-8, -22)
    else:
        g = barriga
        corpo = (f"M-8 -25 C2 {-25-g*.3} 8 {-26-g*1.4} 18 {-24-g} C30 {-22-g*.6} 34 -14 31 -8 C27 -1 16 -1 8 {-2-g*.5} "
                 f"C0 {-3-g*.5} -8 -4 -10 -9 C-13 -15 -13 -23 -8 -25 Z")
        peito = (10, -14 - g * .8)
    tronco = [ruta(corpo, f=roupa, s=LIÑA, sw=2)]
    if raias:
        for k in (-7, 2, 11):
            tronco.append(ruta(f"M{peito[0]-13} {peito[1]+k} Q{peito[0]} {peito[1]+k+3} {peito[0]+13} {peito[1]+k}", s=raias, sw=2.6))
    if peto:
        if pose in ("sentado", "de_pe"):
            h = cadeiras[0][1] + 7
            y0 = peito[1] - 3
            tronco += [ruta(f"M-10 {y0} L10 {y0} L11 {y0+6} L16 {h-5} Q11 {h+3} 0 {h+3} Q-11 {h+3} -16 {h-5} L-11 {y0+6} Z", f=peto, s=LIÑA, sw=1.7),
                       ruta(f"M-9 {y0} L-11 {omb[0][1]-4} M9 {y0} L11 {omb[0][1]-4}", s=peto, sw=4),
                       elipse(-7, _n(y0 + 3), 2, 2, f="#ffd23f", s=LIÑA, sw=.8), elipse(7, _n(y0 + 3), 2, 2, f="#ffd23f", s=LIÑA, sw=.8),
                       rrect(-5.5, _n(y0 + 7), 11, 6, 2, s="#ffffff88", sw=1.2)]
        elif pose == "gatea":
            tronco += [ruta("M-3 -33 C-10 -34 -14 -33 -18 -31 C-29 -27 -29 -11 -18 -10 C-12 -9.4 -8 -10 -3 -11 Z", f=peto, s=LIÑA, sw=1.7),
                       ruta("M-3 -31 Q5 -33 9 -30", s=peto, sw=4), elipse(-4, -27, 2, 2, f="#ffd23f", s=LIÑA, sw=.8)]
    if estrelas:
        for dx, dy, r in ((-8, -5, 4), (7, 3, 4.4), (8, -9, 2.8), (-6, 8, 2.8)):
            tronco += estrela(_n(peito[0] + dx), _n(peito[1] + dy), r, estrelas)
    if babeiro:
        tronco.append(ruta(f"M-10 {omb[0][1]-2} Q0 {omb[0][1]+1} 10 {omb[0][1]-2} C14 {omb[0][1]+14} -14 {omb[0][1]+14} -10 {omb[0][1]-2} Z", f=babeiro, s=LIÑA, sw=1.6))

    cx, cy = cabeza[0] + cab[0] / e, cabeza[1] + cab[1] / e
    tras, testa = cabeza_bebe(pel, pelo, cor_pelo, ollos, boca, mira, lazo, gorro)
    tras, testa = poner(tras, dx=cx, dy=cy), poner(testa, dx=cx, dy=cy)
    ang = xiro_cab if xiro_cab is not None else (-24 if pose == "tumbado" else 0)
    if ang:
        tras, testa = xiro_formas(tras, ang, cx, cy), xiro_formas(testa, ang, cx, cy)
    if sin_cabeza:
        tras, testa = [], []
    b0, b1 = ([], []) if sin_brazos else (brazo_(0), brazo_(1))
    pernas = [] if sin_pernas else perna_(0) + perna_(1)
    if pose == "sentado":
        orde = tras + tronco + pernas + ((testa + b0 + b1) if brazos == "arriba" else (b0 + b1 + testa))
    elif pose == "de_pe":
        orde = tras + pernas + tronco + ((testa + b0 + b1) if brazos == "arriba" else (b0 + b1 + testa))
    elif pose == "gatea":
        orde = tras + b0 + perna_(0) + tronco + perna_(1) + ((testa + b1) if brazos == "arriba" else (b1 + testa))
    else:
        orde = (b0 + tras + tronco + pernas) if pernas_diante else (perna_(0) + b0 + tras + tronco + perna_(1))
        orde += testa + b1
    return poner(orde, e=e, dx=x, dy=chan_y)
