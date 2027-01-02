#!/usr/bin/env python3
"""Tarea 7 de docs/PENDIENTES.md (O-20261221-1): todo nuevo y original, nada
repetido. Ninguna frase inglesa de cinco palabras o más se dice igual en dos
unidades distintas de assets/content/. La unidad es la edad y el mes: dentro
de una misma semana o mes, que la rutina de casa, la gramática o el registro
repitan la frase es la repetición que pide el método (de 20 a 40 veces), no
contenido repetido. Los índices que solo juntan frases de otros ficheros
(registro/frases.json, significados, corpus) no cuentan.

    python3 tools/check_nada_repetido.py            # falla si hay repetidas
    python3 tools/check_nada_repetido.py --lista    # las enseña todas
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONTENIDO = RAIZ / "assets" / "content"
INDICES = {"registro/frases.json", "significados/significados.json"}
# Fuentes: el currículo de Frank (referencias/base, transcrito) y el registro
# que las unidades citan por id. De ellas se copia a propósito.
FUENTES = ("curriculo/", "registro/")
# Campos que enlazan a propósito con lo ya visto o con lo siguiente: el repaso
# espaciado (xaSabe, repasa, apoio). Son la repetición del método.
# El «dicionario» de un cuento es su índice: cita las palabras del programa de
# su edad para darles voz y significado, no dice nada nuevo.
ENLACES = {"xaSabe", "repasa", "apoio", "gramaticaAntes", "gramaticaDespois", "dicionario"}
MESES = {"setembro": 9, "outubro": 10, "novembro": 11, "decembro": 12, "xaneiro": 1,
         "febreiro": 2, "marzo": 3, "abril": 4, "maio": 5, "xuno": 6, "xuño": 6}
GRUPO = {"0_2_anos": "curso_0_2", "2_3_anos": "curso_2_3", "4_infantil": "curso_3_4",
         "5_infantil": "curso_4_5", "6_infantil": "curso_5_6"}


# Campos de las asambleas que la app lee como LocalizedString, que solo
# resuelve gallego y castellano (lib/core/localization/localized_string.dart):
# su inglés no se ve ni se oye, así que no cuenta para esta orden.
SIN_INGLES_VISIBLE = {"titulo", "consignaDocente", "centroInteres", "modeladoDocente", "momentoDelDia"}


def orden(mes_cal: int) -> int:
    return (mes_cal - 9) % 12 + 1


def unidad_de(rel: str, pila: list) -> str:
    """Edad y mes de la frase, mirando el fichero y sus antepasados."""
    m = re.search(r"asamblea\.\w+\.(\w+)\.(\w+)\.json$", rel)
    if m and m.group(2) in GRUPO and m.group(1) in MESES:
        return f"{GRUPO[m.group(2)]}:{orden(MESES[m.group(1)])}"
    curso = None
    m = re.search(r"curso_\d_\d", rel)
    if m:
        curso = m.group(0)
    mes = None
    for nodo, clave in pila:
        if isinstance(clave, str) and re.fullmatch(r"curso_\d_\d", clave):
            curso = clave
        if isinstance(nodo, dict):
            for k in ("id", "unidade"):
                v = nodo.get(k)
                if isinstance(v, str):
                    u = re.fullmatch(r"unidade\.(curso_\d_\d)\.(\d+)", v)
                    if u:
                        curso, mes = u.group(1), int(u.group(2))
                    e = re.fullmatch(r"(\d_\d)\.(\w+)\.s\d", v)
                    if e and e.group(2) in MESES:
                        curso, mes = f"curso_{e.group(1)}", orden(MESES[e.group(2)])
            # Un cuento de la semana dice su edad y su mes con estos nombres.
            if isinstance(nodo.get("cursoId"), str) and isinstance(nodo.get("mesNumero"), int):
                curso, mes = nodo["cursoId"], nodo["mesNumero"]
            if isinstance(nodo.get("curso"), str) and re.fullmatch(r"curso_\d_\d", nodo["curso"]):
                curso = nodo["curso"]
            if isinstance(nodo.get("mes"), str) and nodo["mes"] in MESES:
                mes = orden(MESES[nodo["mes"]])
            if isinstance(nodo.get("mesCalendario"), int):
                mes = orden(nodo["mesCalendario"])
            if isinstance(nodo.get("mes"), int):
                mes = orden(nodo["mes"])
        if curso and isinstance(clave, str) and re.fullmatch(r"\d{1,2}", clave) and "gramatica" in rel:
            mes = orden(int(clave))
    if curso and mes:
        return f"{curso}:{mes}"
    # Sin edad y mes: cada elemento de la primera lista es su propia unidad
    # (una historia, una tarjeta); sus campos son la misma unidad.
    camino = []
    for _, c in pila[1:]:
        camino.append(str(c))
        if isinstance(c, int):
            break
    return rel + "#" + "/".join(camino)


def frases() -> dict[str, set[tuple[str, str]]]:
    occ: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for f in sorted(CONTENIDO.rglob("*.json")):
        rel = f.relative_to(CONTENIDO).as_posix()
        if rel in INDICES or rel.startswith("corpus/") or rel.startswith(FUENTES):
            continue
        try:
            datos = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue

        def andar(x, pila):
            if isinstance(x, dict):
                for k, v in x.items():
                    if (k == "en" and rel.startswith("asambleas_") and len(pila) > 1
                            and pila[-1][1] in SIN_INGLES_VISIBLE):
                        continue
                    if k == "en" and isinstance(v, str) and len(v.split()) >= 5:
                        occ[" ".join(v.lower().split())].add((unidad_de(rel, pila + [(x, k)]), rel))
                    elif k not in ENLACES:
                        andar(v, pila + [(x, k)])
            elif isinstance(x, list):
                for i, v in enumerate(x):
                    andar(v, pila + [(x, i)])

        andar(datos, [(datos, None)])
    return occ


def repetidas() -> dict[str, set[tuple[str, str]]]:
    return {k: v for k, v in frases().items() if len({u for u, _ in v}) > 1}


def main() -> int:
    rep = repetidas()
    if "--lista" in sys.argv:
        for k, v in sorted(rep.items()):
            print(f"{len({u for u, _ in v})}\t{k}\t{sorted(v)}")
    if rep:
        print(f"FALLO: {len(rep)} frases inglesas repetidas en unidades distintas de assets/content/"
              " (python3 tools/check_nada_repetido.py --lista)")
        return 1
    print("OK: ninguna frase inglesa de cinco palabras o más se repite entre unidades")
    return 0


if __name__ == "__main__":
    sys.exit(main())
