#!/usr/bin/env python3
"""O-20261227-1: las figuras de «Aprender xogando»: lo que se traza con el dedo
y lo que se une punto a punto. Coordenadas de 0 a 100, y hacia abajo.

    python3 tools/gen_figuras.py           # escribe assets/content/xogos/figuras.json
    python3 tools/gen_figuras.py --check
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "assets/content/xogos/figuras.json"


def l(*pts, n=14):
    """Una línea quebrada, con puntos cada poco."""
    out = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        k = max(2, int(math.hypot(x1 - x0, y1 - y0) / 100 * n * 2))
        out += [(x0 + (x1 - x0) * i / k, y0 + (y1 - y0) * i / k) for i in range(1, k + 1)]
    return out


def a(cx, cy, rx, ry, de, ata, n=28):
    """Un arco en grados: 0 a la derecha, 90 abajo."""
    return [(cx + rx * math.cos(math.radians(de + (ata - de) * i / n)),
             cy + ry * math.sin(math.radians(de + (ata - de) * i / n))) for i in range(n + 1)]


def f(fx, fy, n=44):
    return [(fx(i / n), fy(i / n)) for i in range(n + 1)]


T = 2 * math.pi
TRAZOS = {
    "recta": [l((8, 50), (92, 50))],
    "baixada": [l((50, 8), (50, 92))],
    "costa": [l((10, 88), (90, 12))],
    "onda": [f(lambda t: 6 + 88 * t, lambda t: 50 - 22 * math.sin(2 * T * t))],
    "salto": [f(lambda t: 6 + 88 * t, lambda t: 80 - 55 * abs(math.sin(1.5 * T * t)), 60)],
    "montes": [l((6, 80), (28, 25), (50, 80), (72, 25), (94, 80))],
    "escaleira": [l((8, 88), (8, 66), (36, 66), (36, 44), (64, 44), (64, 22), (92, 22))],
    "lazos": [f(lambda t: 12 + 76 * t + 13 * math.sin(3 * T * t), lambda t: 55 + 22 * math.cos(3 * T * t), 80)],
    "espiral": [f(lambda t: 50 + 42 * (1 - t) * math.cos(2.5 * T * t), lambda t: 50 + 42 * (1 - t) * math.sin(2.5 * T * t), 90)],
    "camino": [f(lambda t: 50 + 34 * math.sin(1.5 * T * t), lambda t: 6 + 88 * t, 60)],
    "circulo": [a(50, 50, 40, 40, -90, 270, 48)],
    "arco": [a(50, 78, 42, 56, 180, 360, 40)],
    "chuvia": [l((22, 12), (22, 86)), l((50, 12), (50, 86)), l((78, 12), (78, 86))],
    "cruz": [l((50, 10), (50, 90)), l((10, 50), (90, 50))],
    "sol": [a(50, 50, 20, 20, -90, 270, 30), l((50, 22), (50, 6)), l((78, 50), (94, 50)), l((50, 78), (50, 94)), l((22, 50), (6, 50))],
    "cadrado": [l((14, 14), (14, 86), (86, 86), (86, 14), (14, 14))],
    "triangulo": [l((50, 12), (10, 86), (90, 86), (50, 12))],
    "corazon": [f(lambda t: 50 + 2.55 * 16 * math.sin(T * t) ** 3,
                  lambda t: 46 - 2.55 * (13 * math.cos(T * t) - 5 * math.cos(2 * T * t) - 2 * math.cos(3 * T * t) - math.cos(4 * T * t)), 60)],
    "casa": [l((16, 46), (16, 90), (84, 90), (84, 46)), l((8, 50), (50, 12), (92, 50))],
    "caracol": [f(lambda t: 58 + 32 * t * math.cos(2.2 * T * t), lambda t: 50 + 32 * t * math.sin(2.2 * T * t), 80)],
    # Mayúsculas, en el orden en que se enseñan a trazar.
    "A": [l((50, 10), (16, 90)), l((50, 10), (84, 90)), l((29, 60), (71, 60))],
    "B": [l((24, 10), (24, 90)), l((24, 10), (50, 10)) + a(50, 29, 24, 19, -90, 90) + l((50, 48), (24, 48)),
          l((24, 48), (54, 48)) + a(54, 69, 26, 21, -90, 90) + l((54, 90), (24, 90))],
    "C": [a(54, 50, 36, 40, -45, -315, 40)],
    "D": [l((24, 10), (24, 90)), l((24, 10), (44, 10)) + a(44, 50, 38, 40, -90, 90, 36) + l((44, 90), (24, 90))],
    "E": [l((26, 10), (26, 90)), l((26, 10), (78, 10)), l((26, 50), (68, 50)), l((26, 90), (78, 90))],
    "F": [l((28, 10), (28, 90)), l((28, 10), (80, 10)), l((28, 48), (70, 48))],
    "G": [a(52, 50, 36, 40, -45, -360, 44) + l((88, 50), (60, 50))],
    "H": [l((20, 10), (20, 90)), l((80, 10), (80, 90)), l((20, 50), (80, 50))],
    "I": [l((50, 10), (50, 90))],
    "J": [l((66, 10), (66, 64)) + a(42, 64, 24, 26, 0, 160)],
    "K": [l((24, 10), (24, 90)), l((78, 10), (24, 54)), l((38, 43), (80, 90))],
    "L": [l((28, 10), (28, 90), (80, 90))],
    "M": [l((14, 90), (14, 10)), l((14, 10), (50, 62), (86, 10)), l((86, 10), (86, 90))],
    "N": [l((20, 90), (20, 10)), l((20, 10), (80, 90)), l((80, 90), (80, 10))],
    "Ñ": [l((20, 92), (20, 28)), l((20, 28), (80, 92)), l((80, 92), (80, 28)),
          f(lambda t: 30 + 40 * t, lambda t: 12 - 5 * math.sin(T * t), 20)],
    "O": [a(50, 50, 36, 40, -90, -450, 48)],
    "P": [l((26, 10), (26, 90)), l((26, 10), (52, 10)) + a(52, 31, 26, 21, -90, 90) + l((52, 52), (26, 52))],
    "Q": [a(50, 48, 36, 38, -90, -450, 48), l((58, 66), (88, 94))],
    "R": [l((26, 10), (26, 90)), l((26, 10), (52, 10)) + a(52, 30, 26, 20, -90, 90) + l((52, 50), (26, 50)), l((46, 50), (80, 90))],
    "S": [a(50, 30, 28, 20, -30, -270, 30) + a(50, 70, 28, 20, -90, 150, 30)],
    "T": [l((14, 10), (86, 10)), l((50, 10), (50, 90))],
    "U": [l((20, 10), (20, 58)) + a(50, 58, 30, 32, 180, 0) + l((80, 58), (80, 10))],
    "V": [l((16, 10), (50, 90), (84, 10))],
    "W": [l((8, 10), (28, 90), (50, 30), (72, 90), (92, 10))],
    "X": [l((18, 10), (82, 90)), l((82, 10), (18, 90))],
    "Y": [l((18, 10), (50, 50)), l((82, 10), (50, 50), (50, 90))],
    "Z": [l((18, 10), (82, 10), (18, 90), (82, 90))],
    "0": [a(50, 50, 28, 40, -90, -450, 48)],
    "1": [l((30, 28), (52, 10), (52, 90))],
    "2": [a(50, 34, 27, 24, 190, 390, 30) + l((73, 46), (22, 90), (80, 90))],
    "3": [a(48, 30, 25, 20, 210, 450, 30) + a(48, 70, 29, 20, -90, 150, 30)],
    "4": [l((58, 10), (18, 64), (84, 64)), l((64, 40), (64, 92))],
    "5": [l((74, 10), (32, 10), (29, 46)) + a(48, 64, 29, 26, 225, 500, 34)],
    "6": [f(lambda t: 66 - 42 * math.sin(math.pi / 2 * t), lambda t: 10 + 56 * t ** 1.2, 24) + a(50, 66, 26, 24, 180, -180, 40)],
    "7": [l((20, 10), (80, 10), (42, 90))],
    "8": [a(50, 30, 22, 20, 90, -90, 20) + a(50, 30, 22, 20, -90, -270, 20)[1:] + a(50, 70, 27, 20, -90, 270, 40)[1:]],
    "9": [a(50, 32, 25, 22, 0, -360, 40) + l((75, 32), (68, 90))[1:]],
}

# Punto a punto, en el orden en que se unen. Con «pecha», vuelve al primero.
UNIR = {
    "triangulo": ([(50, 14), (14, 84), (86, 84)], True),
    "cadrado": ([(18, 18), (18, 82), (82, 82), (82, 18)], True),
    "casa": ([(20, 88), (20, 46), (50, 14), (80, 46), (80, 88)], True),
    "cometa": ([(50, 8), (22, 40), (50, 88), (78, 40)], True),
    "barco": ([(50, 10), (50, 60), (10, 60), (28, 88), (72, 88), (90, 60), (50, 60)], False),
    "estrela": ([(50, 8), (24, 90), (92, 38), (8, 38), (76, 90)], True),
    "peixe": ([(8, 50), (34, 26), (62, 40), (90, 22), (90, 78), (62, 60), (34, 74)], True),
    "foguete": ([(50, 6), (32, 34), (32, 68), (16, 90), (50, 78), (84, 90), (68, 68), (68, 34)], True),
    "monte": ([(6, 86), (34, 26), (50, 54), (68, 16), (94, 86)], True),
    "corazon": ([(50, 28), (28, 10), (8, 34), (50, 90), (92, 34), (72, 10)], True),
    "arbore": ([(50, 8), (18, 60), (42, 60), (42, 90), (58, 90), (58, 60), (82, 60)], True),
    "coroa": ([(12, 84), (12, 26), (32, 54), (50, 16), (68, 54), (88, 26), (88, 84)], True),
    "sol": ([(50, 8), (80, 20), (92, 50), (80, 80), (50, 92), (20, 80), (8, 50), (20, 20)], True),
    "bandeira": ([(20, 92), (20, 10), (84, 30), (20, 52)], False),
    # Constelaciones, con sus estrellas principales.
    "osa_maior": ([(6, 34), (22, 24), (37, 31), (52, 41), (56, 64), (88, 68), (92, 34), (52, 41)], False),
    "casiopea": ([(8, 34), (29, 68), (50, 44), (71, 76), (92, 38)], False),
    "orion": ([(40, 53), (28, 12), (70, 18), (60, 45), (50, 49), (40, 53), (32, 90), (76, 84), (60, 45)], False),
}


def main() -> int:
    r = lambda ps: [[round(x, 1), round(y, 1)] for x, y in ps]
    d = {
        "trazos": {k: [r(t) for t in v] for k, v in TRAZOS.items()},
        "unir": {k: {"puntos": r(p), "pecha": c} for k, (p, c) in UNIR.items()},
    }
    for k, v in d["trazos"].items():
        for t in v:
            assert all(0 <= c <= 100 for p in t for c in p), k
    txt = json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n"
    if "--check" in sys.argv:
        if not SAIDA.exists() or SAIDA.read_text(encoding="utf-8") != txt:
            print("FALLO: assets/content/xogos/figuras.json no está al día")
            return 1
        print("OK: las figuras salen de tools/gen_figuras.py.")
        return 0
    SAIDA.write_text(txt, encoding="utf-8")
    print(len(TRAZOS), "trazos,", len(UNIR), "figuras,", len(txt), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
