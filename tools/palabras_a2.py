#!/usr/bin/env python3
"""F-20261222-7: las palabras de nivel A2 que están entre los 0 y los 4 años.

Una palabra es A2 si está en Cambridge Flyers u Oxford 3000 A2 y no en
Starters, Movers ni Oxford A1. Dice, de cada una, si es de las cuatro
oficiales de su semana, si va en la escena o si está suelta en la lista.
Solo cuenta: no mueve nada. Moverlas lo decide Frank con esta lista delante.

    python3 tools/palabras_a2.py
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools/curriculo"))
import devolver_archivadas as d  # noqa: E402
from curriculo_2_6 import CURRICULO  # noqa: E402


def contar() -> dict[tuple[str, str], list[str]]:
    a1, a2 = d._bandas()
    oficiales = {c: {w.strip().lower() for r in v for w in r[1].split(",")}
                 for c, v in CURRICULO.items()}
    sale = defaultdict(list)
    for (curso, mes), (_, j) in d.ficheros().items():
        if curso not in ("curso_0_2", "curso_2_3", "curso_3_4"):
            continue
        escenas = json.loads((RAIZ / f"assets/content/escenas/escenas_{curso}.json")
                             .read_text(encoding="utf-8"))["escenas"]
        for s in j["semanas"]:
            e = next(x for x in escenas if x["mes"] == mes and x["semana"] == int(s["semana"]))
            for w in s["palabras"]:
                k = w["en"].lower().strip(" .!?…,")
                if k not in a2 or k in a1:
                    continue
                donde = ("oficial de su semana" if k in oficiales.get(curso, ())
                         else "centro de la escena" if k == e["centro"]
                         else "en la escena" if k in e["satelites"] else "suelta")
                sale[curso, donde].append(w["en"])
    return sale


if __name__ == "__main__":
    r = contar()
    print(f"{sum(map(len, r.values()))} palabras A2 entre los 0 y los 4 años")
    for (c, k), v in sorted(r.items()):
        print(f"{c} · {k} · {len(v)}: {', '.join(v)}")
