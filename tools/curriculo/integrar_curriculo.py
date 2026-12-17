#!/usr/bin/env python3
"""O-20261217-7: mete el currículo de 2 a 6 años en las listas semanales.

Recicla: si la palabra ya existe en las listas de 2 a 6, se mueve su entrada
(con su id, significado, gesto, lámina y voz) a su semana; si no existe, se
crea con tools/curriculo/significados_nuevos.py. Las cuatro palabras de la
semana van las primeras, como «prioritaria»; detrás quedan las que ya tenía
la semana. Una palabra del currículo no se queda en ninguna otra semana de
2 a 6 («nada repetido», orden de Frank). Después se recalculan la
importancia y tools/tpr_clasificacion.csv.

Uso: python3 tools/curriculo/integrar_curriculo.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools"))
sys.path.insert(0, str(RAIZ / "tools/curriculo"))
import importancia_tpr as imp  # noqa: E402
from curriculo_2_6 import CURRICULO  # noqa: E402
from significados_nuevos import NUEVOS  # noqa: E402

TPR = RAIZ / "assets/content/tpr"
CSV = RAIZ / "tools/tpr_clasificacion.csv"
MESES = ["setembro", "outubro", "novembro", "decembro", "xaneiro", "febreiro", "marzo", "abril", "maio", "xuno"]
MES_NUM = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]
CURSOS = ["curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
VERBOS = {"put", "blow", "pull", "step", "jump in", "stand up", "wake", "lie", "talk", "rub", "look", "touch", "move",
          "fall", "ring", "turn off", "use", "sit down", "cough", "cover", "score", "stand", "mix", "skate", "add", "need",
          "shout", "buy", "fly away", "swim down", "look for", "work", "play together", "follow", "try", "think",
          "accept", "hear", "beat fast", "burn", "ask", "explain", "tell", "live", "save", "swim together", "disagree",
          "understand", "learn", "stay", "sailing", "singing", "fishing", "swimming"}


def k(en: str) -> str:
    return en.lower().strip(" .!?")


def slug(en: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", en.lower()).strip("-")


def main() -> int:
    ficheros = {}
    for c in CURSOS:
        for i, m in enumerate(MESES):
            f = TPR / c / f"tpr.{i + 1:02d}.{m}.json"
            ficheros[(c, i)] = (f, json.loads(f.read_text(encoding="utf-8")))
    nucleo = {}
    for c, semanas in CURRICULO.items():
        for ms, ws, *_ in semanas:
            m, s = ms.split(".")
            for w in [x.strip() for x in ws.split(",")]:
                nucleo[w] = (c, int(m) - 1, int(s) - 1)
    # entradas existentes de cada palabra del núcleo, prefiriendo la de su semana
    existentes: dict[str, dict] = {}
    for (c, mi), (_, d) in ficheros.items():
        for si, sem in enumerate(d["semanas"]):
            for p in sem["palabras"]:
                kk = k(p["en"])
                if kk in nucleo and (kk not in existentes or nucleo[kk] == (c, mi, si)):
                    existentes[kk] = p
    # quitar las palabras del núcleo de todas las semanas de 2 a 6
    for (_, d) in ficheros.values():
        for sem in d["semanas"]:
            sem["palabras"] = [p for p in sem["palabras"] if k(p["en"]) not in nucleo]
    creadas = 0
    ids_usados = set()
    for f in TPR.rglob("tpr.*.json"):
        for sem in json.loads(f.read_text(encoding="utf-8"))["semanas"]:
            ids_usados |= {p["id"] for p in sem["palabras"]}
    for c, semanas in CURRICULO.items():
        for ms, ws, *_ in semanas:
            m, s = ms.split(".")
            mi, si = int(m) - 1, int(s) - 1
            sem = ficheros[(c, mi)][1]["semanas"][si]
            resto = sem["palabras"]
            pil = Counter(p.get("steam_pillar") for p in resto).most_common(1)
            campo = Counter(p.get("semantic_field") for p in resto).most_common(1)
            cabeza = []
            for w in [x.strip() for x in ws.split(",")]:
                p = existentes.get(w)
                if p is None:
                    gl, es, xgl, xes = NUEVOS[w]
                    edad = c.replace("curso_", "")
                    nid = f"{edad}.{MESES[mi]}.s{si + 1}.{slug(w)}"
                    while nid in ids_usados:
                        nid += "-c"
                    ids_usados.add(nid)
                    p = {"id": nid,
                         "en": w[0].upper() + w[1:], "gl": gl, "es": es,
                         "tprAction": {"gl": xgl, "es": xes},
                         "category": "verb" if w in VERBOS else "noun",
                         "steam_pillar": pil[0][0] if pil else "science",
                         "curriculum_block": "tpr_verb" if w in VERBOS else "core_noun",
                         "semantic_field": campo[0][0] if campo else "everyday_world"}
                    creadas += 1
                p["nivel"] = "prioritaria"
                if p.get("curriculum_block") == "functional_phrase" and c == "curso_2_3":
                    p["curriculum_block"] = "core_noun"
                if p.get("category") in ("phrase", "complex") and c == "curso_2_3":
                    p["category"] = "noun"
                cabeza.append(p)
            sem["palabras"] = cabeza + resto
    # se escriben las listas y luego se recalcula la importancia con ellas
    def escribir(f, d):
        orix = f.read_text(encoding="utf-8")
        sang = len(re.search(r"\n( +)\"", orix).group(1))
        f.write_text(json.dumps(d, ensure_ascii=False, indent=sang) + "\n", encoding="utf-8")
    for (f, d) in ficheros.values():
        for sem in d["semanas"]:
            for p in sem["palabras"]:
                p.setdefault("importancia", 0.0)
        escribir(f, d)
    scores = imp.calcular_importancias(imp.cargar_tpr_completo())
    rank = {"prioritaria": 0, "frecuente": 1, "complementaria": 2}
    for (c, mi), (f, d) in ficheros.items():
        for sem in d["semanas"]:
            n = 4
            cabeza, resto = sem["palabras"][:n], sem["palabras"][n:]
            resto.sort(key=lambda p: rank.get(p.get("nivel"), 2))
            sem["palabras"] = cabeza + resto
        if mi == 0:
            orden = 0  # curriculum_order cuenta seguido en todo el curso
        for sem in d["semanas"]:
            for p in sem["palabras"]:
                orden += 1
                p["curriculum_order"] = orden
                sc = scores.get(imp.clave_en(p["en"]))
                if sc:
                    p["importancia"] = sc["importancia"]
        orix = f.read_text(encoding="utf-8")
        sang = len(re.search(r"\n( +)\"", orix).group(1))
        f.write_text(json.dumps(d, ensure_ascii=False, indent=sang) + "\n", encoding="utf-8")
    # 0-2 también recibe la importancia recalculada
    for f in sorted((TPR / "curso_0_2").glob("tpr.*.json")):
        orix = f.read_text(encoding="utf-8")
        d = json.loads(orix)
        for sem in d["semanas"]:
            for p in sem["palabras"]:
                sc = scores.get(imp.clave_en(p["en"]))
                if sc:
                    p["importancia"] = sc["importancia"]
        sang = len(re.search(r"\n( +)\"", orix).group(1))
        f.write_text(json.dumps(d, ensure_ascii=False, indent=sang) + "\n", encoding="utf-8")
    # CSV desde las listas
    viejas = {}
    with CSV.open(encoding="utf-8", newline="") as fh:
        rd = csv.DictReader(fh)
        campos = rd.fieldnames
        for r in rd:
            viejas[r["id"]] = r
    filas = []
    for c in ["curso_0_2"] + CURSOS:
        for i, m in enumerate(MESES):
            d = json.loads((TPR / c / f"tpr.{i + 1:02d}.{m}.json").read_text(encoding="utf-8"))
            for sem in d["semanas"]:
                for p in sem["palabras"]:
                    v = viejas.get(p["id"], {})
                    es_nucleo = k(p["en"]) in nucleo
                    filas.append({
                        "id": p["id"], "en": p["en"],
                        "curso_origen": v.get("curso_origen", c),
                        "curso_destino": c, "mes_destino": MES_NUM[i], "semana_destino": sem["semana"],
                        "curriculum_block": p["curriculum_block"], "steam_pillar": p["steam_pillar"],
                        "semantic_field": p["semantic_field"], "importancia": p["importancia"],
                        "nivel": p["nivel"],
                        "motivo": ("currículo 2-6 (O-20261217-7): Cambridge/Oxford/documento de Frank, tema de su semana"
                                   if es_nucleo else v.get("motivo", "")),
                    })
    with CSV.open("w", encoding="utf-8", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=campos)
        wr.writeheader()
        wr.writerows(filas)
    print(f"OK: currículo integrado; {len(nucleo)} palabras al frente de su semana, {creadas} creadas, {len(filas)} filas en el CSV.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
