#!/usr/bin/env python3
"""O-20261216-2 (F-20261216-1): cada semana es una escena conectada.

Falla si, en una edad con escenas:
  - una de sus 40 semanas no tiene escena;
  - una escena tiene menos de cuatro satélites, menos de tres conexiones o
    menos de seis preguntas encadenadas;
  - una pregunta de tocar no tiene respuesta con lámina y tres láminas que elegir,
    o su respuesta no está entre las opciones;
  - una pregunta no trabaja ninguna palabra o le falta el gallego o el castellano;
  - una palabra de la escena está en una edad mayor (vocabulario futuro);
  - la cadena no repasa ninguna palabra que no sea de la propia escena;
  - una pregunta enseña la lámina de una palabra que su frase inglesa no dice,
    o una pregunta de tocar no nombra su respuesta;
  - el JSON no está al día con tools/escenas/ (tools/gen_escenas.py --check).
Dice además qué edades no tienen escenas todavía."""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
from gen_escenas import nombra  # noqa: E402
# Los tipos que la tarjeta de Hoy sabe decir (escena_da_semana_card.dart).
TIPOS = {"accion", "color", "con", "contiene", "contrario", "estacion", "lugar",
         "necesita", "partes", "peso", "protege", "sabor", "sensacion", "sonido",
         "steam", "tamano", "tipo"}
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]


def main() -> int:
    fallos: list[str] = []
    r = subprocess.run([sys.executable, str(RAIZ / "tools" / "gen_escenas.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode:
        fallos.append(r.stdout.strip())
    curso_de: dict[str, str] = {}
    with (RAIZ / "tools" / "tpr_clasificacion.csv").open(encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            curso_de[fila["id"]] = fila["curso_destino"]
    sin = []
    for curso in CURSOS:
        ruta = RAIZ / "assets" / "content" / "escenas" / f"escenas_{curso}.json"
        if not ruta.exists():
            sin.append(curso)
            continue
        datos = json.loads(ruta.read_text(encoding="utf-8"))
        semanas = {(e["mes"], e["semana"]) for e in datos["escenas"]}
        if len(semanas) != 40 or len(datos["escenas"]) != 40:
            fallos.append(f"{curso}: {len(semanas)} semanas con escena, hacen falta 40")
        for e in datos["escenas"]:
            n = e["id"]
            pals = e["palabras"]
            if not (e.get("steam") or {}).get("titulo"):
                fallos.append(f"{n}: no nombra el STEAM de su mes")
            if len(e["satelites"]) < 4:
                fallos.append(f"{n}: {len(e['satelites'])} satélites, al menos 4")
            if len(e["conexiones"]) < 3:
                fallos.append(f"{n}: {len(e['conexiones'])} conexiones, al menos 3")
            for c in e["conexiones"]:
                if c["tipo"] not in TIPOS:
                    fallos.append(f"{n}: conexión de tipo desconocido {c['tipo']}")
            if len(e["cadena"]) < 6:
                fallos.append(f"{n}: {len(e['cadena'])} preguntas, al menos 6")
            propias = {e["centro"], *e["satelites"]}
            if not any(k not in propias for p in e["cadena"] for k in p["palabras"]):
                fallos.append(f"{n}: la cadena no repasa nada de fuera de la escena")
            for i, p in enumerate(e["cadena"], 1):
                if not p["palabras"]:
                    fallos.append(f"{n} pregunta {i}: no trabaja ninguna palabra")
                for k in p["palabras"]:
                    if not nombra(k, p["en"]):
                        fallos.append(f"{n} pregunta {i}: enseña {k} y la frase no lo dice")
                if p["tipo"] == "toca" and not nombra(p.get("respuesta") or "", p["en"]):
                    fallos.append(f"{n} pregunta {i}: no nombra su respuesta {p.get('respuesta')}")
                if not (p.get("es") and p.get("gl") and p.get("en")):
                    fallos.append(f"{n} pregunta {i}: le falta una lengua")
                if p["tipo"] == "toca":
                    ops = p.get("opciones", [])
                    if p.get("respuesta") not in ops or len(ops) != 3 or len(set(ops)) != 3:
                        fallos.append(f"{n} pregunta {i}: hacen falta tres láminas con la respuesta")
                    for k in ops:
                        if not pals[k]["lamina"]:
                            fallos.append(f"{n} pregunta {i}: {k} no tiene lámina")
            for k, w in pals.items():
                c = curso_de.get(w["id"])
                if c is None:
                    fallos.append(f"{n}: {k} ({w['id']}) no está en el catálogo")
                elif CURSOS.index(c) > CURSOS.index(curso):
                    fallos.append(f"{n}: {k} es de {c}, una edad mayor")
    for f in fallos:
        print("FALLO:", f)
    if sin:
        print("Edades sin escenas todavía:", ", ".join(sin))
    if not fallos:
        print("OK: escenas conectadas en", ", ".join(c for c in CURSOS if c not in sin))
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
