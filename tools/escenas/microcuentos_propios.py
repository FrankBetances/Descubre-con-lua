#!/usr/bin/env python3
"""Frases propias de cada microcuento de las unidades (tarea 7, O-20261221-1).

Cuando dos microcuentos, o un microcuento y un cuento de la biblioteca, decían
la misma frase inglesa, el posterior la cambia por una frase de su propia
lámina. Formato: curso|unidad|lámina|camino|en. --aplicar la escribe; sin
argumentos comprueba que esté en su sitio.
"""
import json
import sys
from pathlib import Path

UM = Path(__file__).resolve().parents[2] / "assets/content/unidades_mes"

TABLA = """
curso_3_4|01|0|triada/imitar|Can you wave hello to the duck? Hello, duck!
curso_3_4|02|1|triada/achegar|Can you run after the red leaf? Whoosh!
curso_4_5|02|3|recast/silencio|Look, Lúa gives the squirrel a chestnut. Thank you!
curso_4_5|08|0|triada/sinalar|Where is the blue ribbon? Touch the little sheep!
curso_4_5|08|0|recast/sinala|Yes! The little sheep! It has a blue ribbon!
curso_4_5|10|1|triada/sinalar|Where are the waves coming? Touch the fast waves!
curso_5_6|03|2|triada/sinalar|Where is the chestnut inside the spiky shell? Touch it!
curso_5_6|04|2|recast/linguaCasa|The bridge! They cross the little wooden bridge!
curso_5_6|08|1|casa|What is moving in the tall grass?
curso_3_4|05|2|triada/achegar|Do you jump in puddles with your friends?
curso_4_5|02|2|triada/achegar|Can you climb a tree like the squirrel?
curso_2_3|10|1|triada/achegar|Can you swim like the little blue fish?
curso_4_5|09|1|triada/sinalar|Where is the dog with long ears? Touch it!
"""


def main() -> int:
    aplicar = "--aplicar" in sys.argv
    mal = 0
    for linea in TABLA.strip().splitlines():
        curso, n, i, camino, en = linea.split("|")
        f = UM / curso / f"unidade.{n}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        nodo = d["microcuento"]["laminas"][int(i)]
        for c in camino.split("/"):
            nodo = nodo[c]
        if aplicar:
            nodo["en"] = en
            f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        elif nodo.get("en") != en:
            print(f"FALLO: {curso}/unidade.{n} lámina {i} {camino} no dice «{en}»")
            mal += 1
    print("OK: frases propias de los microcuentos" if not mal else f"FALLO: {mal}")
    return 1 if mal else 0


if __name__ == "__main__":
    sys.exit(main())
