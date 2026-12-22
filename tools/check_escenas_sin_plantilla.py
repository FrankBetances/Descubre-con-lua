#!/usr/bin/env python3
"""F-20261222-3: ninguna pregunta de escena sale de una plantilla.

El 22/12/2026 las 2668 preguntas de lunes a jueves de 2 a 6 años eran un molde
con la palabra cambiada («Where is the X? Touch the X.») y la mitad larga de sus
conexiones decía solo que la palabra va con el centro. Claude Code las
presentó como conexiones significativas.

Quita de cada pregunta las palabras de su escena y mira el molde que queda. En
cada edad falla si:
  - un mismo molde sale en más de TOPE_MOLDE preguntas;
  - una pregunta de lunes a jueves nombra una sola palabra (no conecta nada);
  - una pregunta del núcleo solo dice «Toca: palabra»;
  - una pregunta del diálogo de Lúa (el juego de hoy) sale del molde de las
    conexiones («Bell goes with...?», «What can we wind?»);
  - una conexión de lunes a jueves es «con» el centro: ir con el centro no es
    una conexión.

    python3 tools/check_escenas_sin_plantilla.py [curso_5_6 …]
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
from escenas.dias import es_molde  # noqa: E402
ESC = RAIZ / "assets/content/escenas"
CURSOS = ["curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
TOPE_MOLDE = 12
MOLDE_DIALOGO = re.compile(r"va con\.\.\.|^Acción: |Qué va con eso|^Mira: .*¿Qué (hacemos|tiene|hay ahí|necesita)\?$")


def molde(en: str, palabras: list[str]) -> str:
    t = " " + re.sub(r"[^\w' ]+", " ", en.lower()) + " "
    for p in sorted(set(palabras), key=len, reverse=True):
        p = re.sub(r"[^\w' ]+", " ", p.lower()).strip()
        if p:
            t = re.sub(rf"(?<=\s){re.escape(p)}(?:e?s)?(?=\s)", "_", t)
    return " ".join(t.split())


def revisar(curso: str) -> tuple[list[str], int]:
    d = json.loads((ESC / f"escenas_{curso}.json").read_text(encoding="utf-8"))
    moldes: collections.Counter = collections.Counter()
    ejemplo: dict[str, str] = {}
    solas = vacias = total = nucleo = 0
    for e in d["escenas"]:
        en = {k: v["en"] for k, v in e["palabras"].items()}
        for dia in e.get("dias", []):
            for q in dia["cadena"]:
                total += 1
                m = molde(q["en"], [en.get(k, k) for k in q["palabras"]])
                moldes[m] += 1
                ejemplo.setdefault(m, q["en"])
                solas += len(q["palabras"]) < 2
        # El núcleo de la semana, que sale detrás de las del día.
        for q in e["cadena"]:
            nucleo += es_molde(q)
        for dia in e.get("dias", []):
            vacias += sum(c["tipo"] == "con" and e["centro"] in (c["de"], c["a"])
                          for c in dia["conexiones"])
    fallos = [f"{curso}: {n} preguntas con el mismo molde, como «{ejemplo[m]}»"
              for m, n in moldes.most_common() if n > TOPE_MOLDE]
    for e in d["escenas"]:
        fallos += [f"{curso}: {e['id']}, el juego de hoy, pregunta de molde: {q['en']}"
                   for q in e.get("dialogo", []) if MOLDE_DIALOGO.search(q["es"])]
    if nucleo:
        fallos.append(f"{curso}: {nucleo} preguntas del núcleo son de molde («Toca: …»)")
    if solas:
        fallos.append(f"{curso}: {solas} de {total} preguntas no conectan dos palabras")
    if vacias:
        fallos.append(f"{curso}: {vacias} conexiones solo dicen «va con» el centro")
    return fallos, total


def main() -> int:
    fallos, total = [], 0
    for c in sys.argv[1:] or CURSOS:
        f, n = revisar(c)
        fallos += f
        total += n
    for f in fallos:
        print("FALLO (F-20261222-3): " + f)
    if not fallos:
        print(f"OK: {total} preguntas de lunes a jueves, sin molde y conectando dos palabras.")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
