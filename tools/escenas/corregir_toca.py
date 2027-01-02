#!/usr/bin/env python3
"""Corrige las preguntas «Look! Touch the X.» de tools/escenas/curso_*.py
cuando X no es un sustantivo: «Touch the sit down» o «Touch the tall» no son
inglés. Verbo: «Look! Can you sit down? Touch sit down.»; verbo en -ing:
«Look! Who is swimming? Touch swimming.»; adjetivo: «Look! What is tall?
Touch tall.»; posición u orden: «Look! Touch above.». Un grupo nominal
(tall tower, busy port, friends in a circle) se queda con «the».

--check falla si queda alguna. Tarea 5 de docs/PENDIENTES.md.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PAT = re.compile(r'"Look! Touch the ([^"]+?)\."')
POSICION = {"above", "below", "between", "near", "far", "left", "right",
            "opposite", "together", "most", "first", "last", "next to",
            "backwards"}
CON_IT = {"look for": "look for it", "look after": "look after it",
          "pick up": "pick it up", "turn off": "turn it off",
          "take away": "take it away"}
NOMINAL = {"tall tower", "busy port", "friends in a circle"}


def categorias() -> dict[str, str]:
    cat: dict[str, str] = {}
    for f in sorted((RAIZ / "assets" / "content" / "tpr").glob("curso_*/tpr.*.json")):
        for s in json.loads(f.read_text(encoding="utf-8"))["semanas"]:
            for w in s["palabras"]:
                cat.setdefault(w["en"].lower().strip(" !?.,"), w["category"])
    return cat


def nueva(x: str, cat: str) -> str | None:
    k = x.lower()
    if cat == "noun" or k in NOMINAL or cat == "?":
        return None
    if k in POSICION:
        return f"Look! Touch {x}."
    if cat == "adjective":
        return f"Look! What is {x}? Touch {x}."
    if cat in ("verb", "phrase", "complex"):
        if k.endswith("ing") and " " not in k:
            return f"Look! Who is {x}? Touch {x}."
        return f"Look! Can you {CON_IT.get(k, x)}? Touch {x}."
    return None


def main() -> int:
    check = "--check" in sys.argv
    cat = categorias()
    malas = 0
    for f in sorted((RAIZ / "tools" / "escenas").glob("curso_*.py")):
        txt = f.read_text(encoding="utf-8")

        def cambio(m: re.Match) -> str:
            nonlocal malas
            n = nueva(m.group(1), cat.get(m.group(1).lower(), "?"))
            if n is None:
                return m.group(0)
            malas += 1
            return f'"{n}"'

        nuevo = PAT.sub(cambio, txt)
        if not check and nuevo != txt:
            f.write_text(nuevo, encoding="utf-8")
    if check:
        if malas:
            print(f"FALLO: {malas} preguntas «Look! Touch the X.» con X que no es sustantivo")
            return 1
        print("OK: ninguna pregunta «Touch the» con verbo o adjetivo")
        return 0
    print(f"corregidas: {malas}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
