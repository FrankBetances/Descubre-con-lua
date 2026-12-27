#!/usr/bin/env python3
"""O-20261227-1: los dibujos que los juegos de Aprender jugando necesitan y que
no estaban en el banco (propios, mismo formato que tools/gen_laminas_claras.py:
lienzo 160×100, sin texto). DEBUXOS es también su nombre en las tres lenguas:
lo lee tools/gen_xogos.py.

Uso: python3 tools/gen_laminas_xogos.py [--check]"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_laminas_palabras import E, F, L, LAMINAS, P, R, tubo  # noqa: E402
from gen_laminas_sentidos import fondo, sin_t, suelo  # noqa: E402

CEO, CREMA, MESA, MESAB = "#e0f2fe", "#fef3c7", "#d6a15e", "#92400e"


def pintura_cova():
    o = fondo("#d6b48a")
    o.append(F("M0 0 L160 0 L160 100 L150 100 C150 60 144 22 118 14 C90 6 50 8 32 20 C14 32 12 70 12 100 L0 100 Z", "#6b4a2f"))
    # un bisonte rojo, como los de las cuevas, y una mano
    o.append(F("M36 62 C34 46 46 32 62 34 C78 36 92 44 104 46 C112 48 114 58 110 66 L108 84 L101 84 L100 70 L70 70 "
               "L66 84 L59 84 L58 68 C50 74 40 74 36 62 Z", "#9a3412", "#451a03", 2.5))
    o += [L("M42 46 Q34 40 38 31", "#451a03", 4), L("M50 40 Q46 32 52 26", "#451a03", 4),
          L("M110 52 Q120 56 118 70", "#451a03", 3), E(46, 54, 2.2, 2.2, "#fde68a")]
    o.append(E(130, 46, 7, 8, "#9a3412"))
    for dx, dy in ((-9, -8), (-4, -14), (2, -15), (7, -12), (11, -3)):
        o.append(L(f"M130 46 L{130 + dx} {46 + dy}", "#9a3412", 3.6))
    return o


def lua_crecente():
    o = fondo("#1e1b4b")
    o.append(F("M92 10 A40 40 0 1 0 116 74 A33 33 0 1 1 92 10 Z".replace("A40 40 0 1 0 116 74", "C40 4 34 92 88 92 C102 92 112 84 118 74")
               .replace("A33 33 0 1 1 92 10", "C84 80 68 30 92 10"), "#fde68a", "#f59e0b", 2.5))
    for x, y, r in ((24, 22, 2.4), (138, 24, 3), (146, 62, 2.2), (18, 70, 2.8), (120, 42, 1.8)):
        o.append(E(x, y, r, r, "#ffffff"))
    return o


def espiga():
    o = fondo("#fef9c3") + suelo(90, "#d6a15e", "#a16207")
    for x, inc in ((50, -8), (80, 0), (110, 8)):
        o.append(L(f"M{x} 92 Q{x} 60 {x + inc} 24", "#a16207", 3.5))
        for i in range(5):
            y = 26 + i * 9
            cx = x + inc * (1 - i * .16)
            for s in (-1, 1):
                o.append(F(f"M{cx:g} {y + 8} C{cx + s * 13:g} {y + 5} {cx + s * 13:g} {y - 7} {cx + s * 4:g} {y - 9} "
                           f"C{cx - s:g} {y - 3} {cx - s:g} {y + 3} {cx:g} {y + 8} Z", "#facc15", "#a16207", 1.8))
        o.append(E(x + inc, 17, 4.2, 7.5, "#facc15", "#a16207", 1.8))
    return o


def vaso(x, ancho, arriba, auga, base=88):
    """Un vaso recto de cristal con su agua azul."""
    e = x - ancho / 2
    return [R(e, arriba, ancho, base - arriba, 4, "#f8fafc", "#334155", 3.5),
            R(e + 3, auga, ancho - 6, base - auga - 3, 3, "#38bdf8"),
            L(f"M{e + 3:g} {auga} L{e + ancho - 3:g} {auga}", "#0369a1", 2.5),
            L(f"M{e + ancho * .2:g} {arriba + 8} L{e + ancho * .2:g} {auga - 5}", "#ffffff", 2.5)]


def vaso_alto():
    return fondo(CEO) + suelo(86, MESA, MESAB) + vaso(80, 30, 8, 26)


def vaso_ancho():
    return fondo(CEO) + suelo(86, MESA, MESAB) + vaso(80, 108, 50, 68)


def cunca(s, cor, borde):
    k = lambda v: round(v * s, 1)
    y = 90 - k(38)
    o = fondo(CREMA) + suelo(84, MESA, MESAB)
    o.append(F(f"M{80 - k(46)} {y} C{80 - k(44)} {y + k(26)} {80 - k(26)} {y + k(38)} 80 {y + k(38)} "
               f"C{80 + k(26)} {y + k(38)} {80 + k(44)} {y + k(26)} {80 + k(46)} {y} Z", cor, borde, 3))
    o.append(E(80, y, k(46), k(10), "#fff7ed", borde, 3))
    o.append(E(80, y + k(1.5), k(37), k(6.5), "#fbbf24"))
    return o


def cunca_pequena():
    return cunca(.42, "#f472b6", "#9d174d")


def cunca_grande():
    return cunca(1.45, "#3b82f6", "#1e3a8a")


def arxila():
    o = fondo("#e0f2fe") + suelo(82, MESA, MESAB)
    o.append(F("M26 84 C22 66 34 52 50 56 C56 44 76 46 80 58 C92 54 100 68 94 84 Z", "#c2703d", "#7c2d12", 3))
    o += [L("M40 68 Q46 63 53 66", "#7c2d12", 2.5), L("M66 62 Q72 60 76 65", "#7c2d12", 2.5)]
    # y lo que se hace con ella: un cuenco
    o.append(F("M104 58 C104 76 112 86 124 86 C136 86 144 76 144 58 Z", "#d98a57", "#7c2d12", 3))
    o.append(E(124, 58, 20, 5.5, "#8a4a26", "#7c2d12", 2.5))
    return o


def farina():
    o = fondo(CREMA) + suelo(84, MESA, MESAB)
    o.append(F("M44 34 C40 54 38 74 42 88 L98 88 C102 74 100 54 96 34 Z", "#f1f5f9", "#475569", 3))
    o.append(F("M42 36 C50 22 60 30 70 20 C80 30 90 22 98 36 Z", "#ffffff", "#475569", 2.5))
    o += [L("M70 48 L70 76", "#ca8a04", 3)]
    for i in range(3):
        y = 52 + i * 7
        for s in (-1, 1):
            o.append(F(f"M70 {y + 6} C{70 + s * 9} {y + 4} {70 + s * 10} {y - 4} {70 + s * 3} {y - 5} Z", "#facc15", "#ca8a04", 1.5))
    o.append(F("M100 90 C106 72 116 66 124 66 C134 66 144 76 150 90 Z", "#ffffff", "#94a3b8", 2.5))
    return o


def reloxo_sol():
    o = fondo("#bae6fd") + suelo(56)
    o.append(E(132, 20, 13, 13, "#fde047", "#f59e0b", 2.5))
    o.append(E(74, 74, 54, 21, "#e7e5e4", "#57534e", 3))
    o.append(E(74, 74, 44, 16, "#f5f5f4", "#a8a29e", 2))
    for i in range(12):
        a = math.radians(i * 30)
        o.append(E(round(74 + 38 * math.cos(a), 1), round(74 + 13 * math.sin(a), 1), 2.2, 1.6, "#57534e"))
    o.append(P([(74, 74), (44, 82), (47, 85)], "#475569"))
    o.append(P([(70, 76), (94, 70), (84, 34)], "#f59e0b", "#92400e", 3))
    return o


def no():
    o = fondo("#dcfce7")
    C, B = "#ef4444", "#7f1d1d"
    # dos cabos que se cruzan: el segundo pasa por encima
    o += tubo([(6, 62), (44, 60)], C, B, 11) + tubo([(154, 62), (116, 60)], C, B, 11)
    for d in ("M44 60 C66 58 104 24 86 16 C70 10 54 36 74 58 C82 68 98 72 116 60",
              "M44 60 C60 72 78 70 90 56"):
        o += [L(d, B, 14), L(d, C, 11)]
    o += [L("M66 48 C60 36 62 24 72 19", "#fca5a5", 3), L("M14 60 L38 58.6", "#fca5a5", 3), L("M122 58.6 L146 60", "#fca5a5", 3)]
    return o


def lince():
    o = fondo("#dcfce7") + suelo(88)
    C, B = "#d97706", "#7c2d12"
    o.append(F("M40 100 C42 80 60 74 80 74 C100 74 118 80 120 100 Z", C, B, 3))
    for s in (-1, 1):
        o.append(P([(80 + s * 14, 28), (80 + s * 40, 6), (80 + s * 37, 44)], C, B, 3))
        o.append(P([(80 + s * 21, 28), (80 + s * 36, 14), (80 + s * 33, 38)], "#fde68a"))
        # los pinceles negros de las orejas y las patillas: lo que lo hace lince
        o.append(L(f"M{80 + s * 40} 8 L{80 + s * 47} 1", "#111827", 5))
        o.append(P([(80 + s * 26, 54), (80 + s * 44, 80), (80 + s * 20, 74)], "#fffbeb", B, 2.5))
    o.append(E(80, 48, 32, 29, C, B, 3))
    o += [E(68, 62, 13, 11, "#fffbeb"), E(92, 62, 13, 11, "#fffbeb")]
    for x, y in ((60, 30), (72, 25), (88, 25), (100, 30), (66, 36), (94, 36)):
        o.append(E(x, y, 2.6, 2.6, B))
    for x in (67, 93):
        o += [E(x, 46, 6.5, 6, "#fde047", "#111827", 2), E(x, 46, 2, 5, "#111827")]
    o.append(P([(75, 56), (85, 56), (80, 62)], "#7f1d1d"))
    o.append(L("M80 62 L80 67 M80 67 Q75 72 70 68 M80 67 Q85 72 90 68", "#111827", 2.5))
    return o


def frauta_oso():
    o = fondo("#1f2937") + suelo(84, "#6b4a2f", "#3f2a18")
    H, B = "#f5ecd7", "#8a6d3b"
    o += tubo([(24, 66), (136, 34)], H, B, 17)
    o += [E(22, 61, 9, 8, H, B, 2.5), E(26, 73, 9, 8, H, B, 2.5), L("M28 65 L40 61", H, 14)]
    for i in range(5):
        o.append(E(56 + i * 15, 56.8 - i * 4.3, 4, 3.6, "#3f2a18"))
    o.append(E(138, 33.5, 4, 6.5, "#3f2a18", B, 2))
    return o


def muino():
    o = fondo("#bae6fd") + suelo(82)
    o.append(P([(62, 40), (98, 40), (108, 92), (52, 92)], "#f8fafc", "#475569", 3))
    o.append(P([(56, 42), (104, 42), (80, 14)], "#dc2626", "#7f1d1d", 3))
    o += [R(72, 70, 16, 22, 3, "#92400e", "#451a03", 2.5), R(74, 52, 12, 10, 2, "#38bdf8", "#475569", 2)]
    for g in (45, 135, 225, 315):
        a = math.radians(g)
        ux, uy = math.cos(a), math.sin(a)
        p = lambda d, l: (round(80 + ux * d - uy * l, 1), round(36 + uy * d + ux * l, 1))
        o.append(L(f"M80 36 L{p(44, 0)[0]} {p(44, 0)[1]}", "#78350f", 3.5))
        o.append(P([p(14, 0), p(44, 0), p(44, 11), p(14, 11)], "#fef3c7", "#78350f", 2.5))
        o.append(L(f"M{p(29, 0)[0]} {p(29, 0)[1]} L{p(29, 11)[0]} {p(29, 11)[1]}", "#78350f", 1.8))
    o.append(E(80, 36, 5, 5, "#78350f"))
    return o


# nombre inglés: (clave, gl, es, dibujo, qué se ve)
def sombra_man():
    """La sombra enorme de una mano en la pared, con su lámpara al lado."""
    o = fondo("#fde68a") + suelo(88, MESA, MESAB)
    o.append(F("M46 74 L104 2 L160 0 L160 88 Z", "#fef9c3"))
    s = "#78716c"
    o.append(R(86, 44, 42, 40, 14, s))
    for x, y in ((91, 20), (101, 12), (111, 14), (121, 22)):
        o.append(L(f"M{x + 1} 54 L{x} {y}", s, 9.5))
    o.append(L("M90 66 L72 48", s, 10))
    o += [R(18, 78, 26, 7, 3, "#475569"), L("M31 78 L31 66", "#475569", 4),
          F("M18 50 L42 58 L38 74 L16 68 Z", "#ef4444", "#7f1d1d", 2.5), E(42, 66, 4, 8, "#fef08a", "#ca8a04", 2)]
    return o


def cara_bebe(x, y, r):
    return [E(x, y, r, r, "#f8c9a0", "#7c4a21", 2.5), L(f"M{x - 3} {y - r + 1} Q{x} {y - r - 7} {x + 5} {y - r - 3}", "#7c4a21", 2.5),
            E(x - r * .36, y - 1, 2.3, 2.8, "#1f2937"), E(x + r * .36, y - 1, 2.3, 2.8, "#1f2937"),
            E(x - r * .6, y + r * .32, 3, 2, "#fb7185"), E(x + r * .6, y + r * .32, 3, 2, "#fb7185"),
            L(f"M{x - r * .32:g} {y + r * .36:g} Q{x} {y + r * .72:g} {x + r * .32:g} {y + r * .36:g}", "#9f1239", 2.5)]


def bebe_espello():
    o = fondo("#fce7f3") + suelo(88, MESA, MESAB)
    o += [E(80, 46, 42, 43, "#f59e0b", "#92400e", 3), E(80, 46, 34, 35, "#cffafe", "#92400e", 2)]
    o.append(F("M62 81 C62 66 70 62 80 62 C90 62 98 66 98 81 Q80 88 62 81 Z", "#a3e635", "#3f6212", 2.5))
    o += cara_bebe(80, 44, 20)
    o += [L("M53 28 L61 20", "#ffffff", 3), L("M54 36 L67 22", "#ffffff", 2.5)]
    return o


def peixe_vento():
    """El pez de papel que vuela colgado de un palo, como los de Japón."""
    o = fondo(CEO) + suelo(90, "#86c96b", "#3f7d2c")
    o += [L("M22 92 L22 8", "#92400e", 5), E(22, 8, 5, 5, "#facc15", "#a16207", 2), L("M22 22 L40 26 M22 48 L40 44", "#475569", 2)]
    o.append(F("M40 20 C66 10 92 20 116 26 L146 14 L138 36 L146 58 L116 46 C92 54 66 60 40 50 Z", "#ef4444", "#7f1d1d", 3))
    o.append(E(40, 35, 5, 15, "#fff7ed", "#7f1d1d", 2.5))
    o += [E(57, 30, 6, 6, "#ffffff", "#1f2937", 2), E(58, 30, 2.6, 2.6, "#1f2937")]
    for x in (74, 90, 106):
        o.append(L(f"M{x} 22 Q{x + 9} 35 {x} 49", "#fecaca", 3.5))
    o += [L("M60 74 Q74 68 88 74 T116 74", "#38bdf8", 3), L("M96 84 Q108 79 120 84 T144 83", "#38bdf8", 3)]
    return o


DEBUXOS = {
    "Cave painting": ("pal_xogo_pintura_cova", "Pintura da cova", "Pintura de la cueva", pintura_cova, "Un bisonte rojo y una mano pintados en la pared de una cueva."),
    "Crescent moon": ("pal_xogo_lua_crecente", "Lúa crecente", "Luna creciente", lua_crecente, "La luna fina, con forma de uña, en la noche."),
    "Wheat": ("pal_xogo_trigo", "Trigo", "Trigo", espiga, "Tres espigas de trigo doradas."),
    "Tall glass": ("pal_xogo_vaso_alto", "Vaso alto", "Vaso alto", vaso_alto, "Un vaso alto y estrecho con agua azul."),
    "Wide glass": ("pal_xogo_vaso_ancho", "Vaso ancho", "Vaso ancho", vaso_ancho, "Un vaso ancho y bajo con agua azul."),
    "Small bowl": ("pal_xogo_cunca_pequena", "Cunca pequena", "Cuenco pequeño", cunca_pequena, "Un cuenco rosa muy pequeño."),
    "Big bowl": ("pal_xogo_cunca_grande", "Cunca grande", "Cuenco grande", cunca_grande, "Un cuenco azul muy grande."),
    "Clay": ("pal_xogo_arxila", "Arxila", "Arcilla", arxila, "Un montón de arcilla y un cuenco hecho con ella."),
    "Flour": ("pal_xogo_farina", "Fariña", "Harina", farina, "Un saco de harina con una espiga y un montón de harina blanca."),
    "Sundial": ("pal_xogo_reloxo_sol", "Reloxo de sol", "Reloj de sol", reloxo_sol, "Un reloj de sol de piedra con su sombra."),
    "Old windmill": ("pal_xogo_muino", "Muíño", "Molino", muino, "Un molino de viento con sus cuatro aspas."),
    "Lynx": ("pal_xogo_lince", "Lince", "Lince", lince, "La cara de un lince con sus pinceles negros en las orejas."),
    "Bone flute": ("pal_xogo_frauta_oso", "Frauta de óso", "Flauta de hueso", frauta_oso, "Una flauta hecha con un hueso, con cinco agujeros."),
    "Hand shadow": ("pal_xogo_sombra_man", "Sombra da man", "Sombra de la mano", sombra_man, "La sombra enorme de una mano en la pared, junto a una lámpara."),
    "Baby in the mirror": ("pal_xogo_bebe_espello", "Bebé no espello", "Bebé en el espejo", bebe_espello, "Un bebé que sonríe dentro de un espejo."),
    "Fish kite": ("pal_xogo_peixe_vento", "Peixe ao vento", "Pez al viento", peixe_vento, "Un pez de papel rojo que vuela atado a un palo."),
    "Knot": ("pal_xogo_no", "Nó", "Nudo", no, "Una cuerda roja con un nudo en el medio."),
}


def textos() -> dict[str, str]:
    return {clave: json.dumps({"vb": 160, "vh": 100, "nota": f"{que} Sen texto.", "ensina": [es],
                               "formas": sin_t(f())}, ensure_ascii=False, indent=1) + "\n"
            for clave, _, es, f, que in DEBUXOS.values()}


def main() -> int:
    check, mal = "--check" in sys.argv, []
    for clave, texto in textos().items():
        ruta = LAMINAS / f"{clave}.json"
        if not check:
            ruta.write_text(texto, encoding="utf-8")
        elif not ruta.is_file() or ruta.read_text(encoding="utf-8") != texto:
            mal.append(ruta.name)
    if mal:
        print("FALLO: dibujos de los juegos sin regenerar:", ", ".join(mal), "→ python3 tools/gen_laminas_xogos.py")
        return 1
    print(f"OK: {len(DEBUXOS)} dibujos propios de los juegos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
