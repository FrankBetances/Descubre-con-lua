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
  - el JSON no está al día con tools/escenas/ (tools/gen_escenas.py --check);
  - una palabra centro o satélite no está en la lista de su semana entre las
    primeras, ni en una semana anterior (assets/content/tpr/);
  - de 2 a 6 años, una palabra centro se repite en otra escena, de su edad o
    de otra (las edades no se mezclan).
Dice además qué edades no tienen escenas todavía."""
from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
from gen_escenas import nombra  # noqa: E402

IRREG_PASADO = ("was were did had went came fell grew ran saw ate made took gave found flew "
                "swam sang told got built caught drew threw wrote read").split()
TIEMPOS = {"curso_3_4": ["presente continuo"], "curso_4_5": ["pasado"],
           "curso_5_6": ["pasado", "futuro"]}


def tiempo(texto: str, t: str) -> bool:
    tl = texto.lower()
    if t == "presente continuo":
        return bool(re.search(r"\b(is|are|am|'re|'s)\s+\w+ing\b", tl))
    if t == "pasado":
        return bool(re.search(r"\b(%s|yesterday|last year|long ago)\b" % "|".join(IRREG_PASADO), tl)
                    or re.search(r"\b(?!red\b|bed\b)\w{3,}ed\b", tl))
    return bool(re.search(r"\b(will|going to|'ll|tomorrow)\b", tl))


def _categorias() -> dict[str, str]:
    cat: dict[str, str] = {}
    for f in sorted((RAIZ / "assets" / "content" / "tpr").glob("curso_*/tpr.*.json")):
        for s in json.loads(f.read_text(encoding="utf-8"))["semanas"]:
            for w in s["palabras"]:
                cat.setdefault(w["en"].lower().strip(" !?.,"), w["category"])
    return cat


CATEG = _categorias()
from voice_corpus import collect_locutions, estilo_ingles, normalize, voice_id  # noqa: E402
# Los tipos que la tarjeta de Hoy sabe decir (escena_da_semana_card.dart).
TIPOS = {"accion", "color", "con", "contiene", "contrario", "estacion", "lugar",
         "necesita", "partes", "peso", "protege", "sabor", "sensacion", "sonido",
         "steam", "tamano", "tipo"}
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]


MES_ID = {9: "setembro", 10: "outubro", 11: "novembro", 12: "decembro", 1: "xaneiro",
          2: "febreiro", 3: "marzo", 4: "abril", 5: "maio", 6: "xuno"}
MESES = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]


def primera_vez() -> dict[str, tuple[int, int, int, int]]:
    """Palabra inglesa -> (edad, mes, semana, puesto) donde entra por primera vez."""
    pos: dict[str, tuple[int, int, int, int]] = {}
    for ci, c in enumerate(CURSOS):
        for mi, m in enumerate(MESES):
            for f in sorted((RAIZ / "assets" / "content" / "tpr" / c).glob(f"tpr.*.{MES_ID[m]}.json")):
                for si, s in enumerate(json.loads(f.read_text(encoding="utf-8"))["semanas"]):
                    for i, x in enumerate(s["palabras"]):
                        k = (x.get("en") if isinstance(x, dict) else x).lower()
                        pos.setdefault(k, (ci, mi, si, i))
    return pos


def main() -> int:
    fallos: list[str] = []
    pos = primera_vez()
    voces = {loc.id for loc in collect_locutions()}
    r = subprocess.run([sys.executable, str(RAIZ / "tools" / "gen_escenas.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode:
        fallos.append(r.stdout.strip())
    curso_de: dict[str, str] = {}
    with (RAIZ / "tools" / "tpr_clasificacion.csv").open(encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            curso_de[fila["id"]] = fila["curso_destino"]
    sin = []
    vistas: dict[str, str] = {}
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
            aqui = (CURSOS.index(curso), MESES.index(e["mes"]), e["semana"] - 1)
            foco = [e["centro"]] + list(e["satelites"])
            for w in foco:
                k = (w.get("en") if isinstance(w, dict) else w).lower()
                p = pos.get(k)
                if p is None or p[:3] > aqui:
                    fallos.append(f"{n}: {k} no está en la lista de su semana ni antes")
                elif p[:3] == aqui and p[3] >= len(foco) + 2:
                    fallos.append(f"{n}: {k} está en su semana en el puesto {p[3] + 1}, no al principio")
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
            # Tarea 5: conexiones obligatorias y más preguntas, sin pasar de los
            # 5 minutos de la sesión (MAX_CADENA en tools/gen_escenas.py).
            if len(e["cadena"]) > 13:
                fallos.append(f"{n}: {len(e['cadena'])} preguntas, la sesión de 5 minutos admite 13")
            unidas = {x for c in e["conexiones"] for x in (c["de"], c["a"])}
            # Tarea 6: sustantivo unido a un verbo y a un adjetivo, y el tiempo
            # verbal de su edad (Cambridge): 3 a 4 presente continuo; 4 a 5
            # pasado; 5 a 6 pasado y futuro (tools/escenas/asociar.py).
            pares = [{CATEG.get(c["de"]), CATEG.get(c["a"])} for c in e["conexiones"]]
            if not any({"noun", "verb"} <= par for par in pares):
                fallos.append(f"{n}: ningún sustantivo conectado con un verbo")
            if not any({"noun", "adjective"} <= par for par in pares):
                fallos.append(f"{n}: ningún sustantivo conectado con un adjetivo")
            texto = " ".join([p["en"] for p in e["cadena"]]
                             + [d.get("en", "") + " " + d.get("r_en", "") for d in e.get("dialogo", [])])
            for t in TIEMPOS.get(curso, []):
                if not tiempo(texto, t):
                    fallos.append(f"{n}: ninguna frase en {t}")
            for k in [e["centro"], *e["satelites"]]:
                if k not in unidas:
                    fallos.append(f"{n}: {k} no está conectada con ninguna palabra")
                if pals[k]["lamina"] and not any(k in p["palabras"] for p in e["cadena"]):
                    fallos.append(f"{n}: {k} no sale en ninguna pregunta")
            propias = {e["centro"], *e["satelites"]}
            if not any(k not in propias for p in e["cadena"] for k in p["palabras"]):
                fallos.append(f"{n}: la cadena no repasa nada de fuera de la escena")
            # Tarea 7: nada repetido. Ninguna pregunta ni paso del diálogo de Lúa
            # se dice igual en dos escenas, y no queda «New word! What do we say?».
            for t in [p["en"] for p in e["cadena"]] + [d["en"] for d in e.get("dialogo", [])]:
                k = t.strip().lower()
                if k == "new word! what do we say?":
                    fallos.append(f"{n}: el diálogo pregunta «{t}», que no se puede contestar")
                elif k in vistas and vistas[k] != n:
                    fallos.append(f"{n}: «{t}» ya sale en {vistas[k]}")
                vistas.setdefault(k, n)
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
            # O-20261217-3: de 2 a 6 años, la actividad con Lúa es un diálogo
            # escalonado de seis pasos (ancla, nombre, cualidad, acción, qué pasa,
            # casa), con pregunta y respuesta ampliada en las tres lenguas.
            if curso != "curso_0_2":
                dia = e.get("dialogo", [])
                fases = [d["fase"] for d in dia]
                if fases != ["ancla", "nombre", "cualidad", "accion", "porque", "casa"]:
                    fallos.append(f"{n}: el diálogo de Lúa no tiene los seis pasos ({fases})")
                for i, d in enumerate(dia, 1):
                    if not all(d.get(x) for x in ("en", "es", "gl", "r_en", "r_es", "r_gl")):
                        fallos.append(f"{n} paso {i}: le falta pregunta o respuesta en una lengua")
                    if d.get("palabra") not in pals or not pals[d["palabra"]]["lamina"]:
                        fallos.append(f"{n} paso {i}: {d.get('palabra')} no tiene lámina en la escena")
                for i, d in enumerate(dia, 1):
                    for t in (d.get("en", ""), d.get("r_en", "")):
                        v = normalize(t)
                        if v and voice_id(estilo_ingles(v, True), v, "en") not in voces:
                            fallos.append(f"{n} paso {i}: «{t}» no está en el corpus de voz")
            for k, w in pals.items():
                c = curso_de.get(w["id"])
                if c is None:
                    fallos.append(f"{n}: {k} ({w['id']}) no está en el catálogo")
                elif CURSOS.index(c) > CURSOS.index(curso):
                    fallos.append(f"{n}: {k} es de {c}, una edad mayor")
    # F-20261217-5: de 2 a 6 años, cada edad tiene sus propias palabras
    # centro. Una palabra centro que ya fue centro en otra escena (de esa edad
    # o de otra) mezcla las edades: se sustituye por una de la lista de su edad.
    centros: dict[str, str] = {}
    for curso in CURSOS[1:]:
        ruta = RAIZ / "assets" / "content" / "escenas" / f"escenas_{curso}.json"
        if not ruta.exists():
            continue
        for e in json.loads(ruta.read_text(encoding="utf-8"))["escenas"]:
            if e["centro"] in centros:
                fallos.append(f"{e['id']}: la palabra centro {e['centro']} ya es centro en {centros[e['centro']]}")
            else:
                centros[e["centro"]] = e["id"]
    for f in fallos:
        print("FALLO:", f)
    if sin:
        print("Edades sin escenas todavía:", ", ".join(sin))
    if not fallos:
        print("OK: escenas conectadas en", ", ".join(c for c in CURSOS if c not in sin))
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
