#!/usr/bin/env python3
"""O-20261221-4: las piezas del plan curricular entran en la lista TPR de la
edad que usa su unidad.

Frank, 21/12/2026: «Añadir al plan». El plan (assets/content/curriculo/
tramo_3_6.json) pide enseñar estas piezas en la edad que usa la unidad
(calendario_curricular.json), pero no estaban en ninguna lista TPR, así que ni
el cuento ni la lección podían enseñarlas. Cada una entra en la semana que el
plan le da (la que reparte tools/gen_leccions.py), con su significado del plan,
su gesto y su lámina (la pone tools/gen_laminas_palabras.py). Después
contos_de_su_edad.py la mete en el cuento de esa semana y gen_leccions.py la
enseña como nueva.

No entran aquí block, tall, build, still, delicious, empty, full y pour: son
también palabras oficiales de semana de 4 a 5 (tools/curriculo/curriculo_2_6.py)
y lo decide Frank. Tampoco «doctor / vet» ni «Why a bandage? The cat is sick.»:
llevan doctor y sick, que el documento del modelo prohíbe
(test/data/tpr_curriculum_scheduler_test.dart); también lo decide Frank.

    python3 tools/curriculo/integrar_plan_unidades.py          # aplica
    python3 tools/curriculo/integrar_plan_unidades.py --check  # falla si falta alguna
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
TPR = RAIZ / "assets/content/tpr"
TRAMO = RAIZ / "assets/content/curriculo/tramo_3_6.json"
MESES = ["setembro", "outubro", "novembro", "decembro", "xaneiro", "febreiro", "marzo", "abril", "maio", "xuno"]
MES_NUM = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]

# curso, mes del calendario, semana, pieza del plan, categoría, gesto gl, gesto es
ENTRADAS = [
    ("curso_3_4", 9, 1, "make", "verb", "Facer cos dedos coma quen molda barro", "Hacer con los dedos como quien moldea barro"),
    ("curso_3_4", 10, 3, "Help me, please", "phrase", "Estender as mans cara a outra persoa", "Tender las manos hacia otra persona"),
    ("curso_3_4", 11, 1, "broken", "adjective", "Partir un pau imaxinario en dous", "Partir un palo imaginario en dos"),
    ("curso_3_4", 11, 3, "Look at this!", "phrase", "Sinalar algo cos ollos moi abertos", "Señalar algo con los ojos muy abiertos"),
    ("curso_3_4", 12, 3, "The car is on the block.", "complex", "Pousar unha man enriba do puño", "Poner una mano encima del puño"),
    ("curso_3_4", 1, 2, "Put it under the bridge.", "complex", "Pasar unha man por debaixo do outro brazo", "Pasar una mano por debajo del otro brazo"),
    ("curso_3_4", 1, 3, "I push and it falls.", "complex", "Empurrar co dedo e deixar caer a man", "Empujar con el dedo y dejar caer la mano"),
    ("curso_3_4", 2, 3, "What do you want?", "phrase", "Abrir as mans cara arriba e preguntar coa cara", "Abrir las manos hacia arriba y preguntar con la cara"),
    ("curso_3_4", 3, 2, "Here you are", "phrase", "Ofrecer algo coas dúas mans", "Ofrecer algo con las dos manos"),
    ("curso_3_4", 4, 3, "You are welcome", "phrase", "Sorrir e levar a man ao peito", "Sonreír y llevarse la mano al pecho"),
    ("curso_3_4", 6, 1, "More juice in my cup.", "complex", "Suxeitar unha cunca e sinalar dentro", "Sujetar una taza y señalar dentro"),
    ("curso_3_4", 6, 2, "A full plate on the table.", "complex", "Pousar un prato imaxinario coas dúas mans", "Dejar un plato imaginario con las dos manos"),
    ("curso_4_5", 9, 2, "Can I help you?", "phrase", "Achegarse e estender unha man", "Acercarse y tender una mano"),
    ("curso_4_5", 9, 3, "Where does it hurt?", "phrase", "Sinalar con coidado distintas partes do corpo", "Señalar con cuidado distintas partes del cuerpo"),
    ("curso_4_5", 10, 2, "hurt", "verb", "Agarrar o xeonllo con cara de dor", "Agarrarse la rodilla con cara de dolor"),
    ("curso_4_5", 11, 2, "Wait for me", "phrase", "Estirar o brazo cara a adiante e camiñar ás présas", "Estirar el brazo hacia delante y andar deprisa"),
    ("curso_4_5", 12, 1, "bandage", "noun", "Enrolar unha venda arredor do brazo", "Enrollar una venda alrededor del brazo"),
    ("curso_4_5", 12, 2, "Do not worry, be gentle", "phrase", "Acariñar o aire amodo", "Acariciar el aire despacio"),
    ("curso_4_5", 1, 1, "First the heart, then the bandage.", "complex", "Tocar o peito e despois enrolar unha venda", "Tocarse el pecho y después enrollar una venda"),
    ("curso_4_5", 2, 1, "Look outside!", "phrase", "Facer visera coa man e mirar lonxe", "Hacer visera con la mano y mirar lejos"),
    ("curso_4_5", 3, 1, "It is raining hard", "phrase", "Baixar os dedos rápido coma choiva forte", "Bajar los dedos deprisa como lluvia fuerte"),
    ("curso_4_5", 3, 2, "Come under my umbrella", "phrase", "Suxeitar un paraugas e facer sitio", "Sujetar un paraguas y hacer sitio"),
    ("curso_4_5", 4, 1, "Are you ready?", "phrase", "Levantar o polgar e mirar a todos", "Levantar el pulgar y mirar a todos"),
    ("curso_4_5", 6, 1, "When it rains, we need boots.", "complex", "Choiva cos dedos e logo sinalar os pés", "Lluvia con los dedos y luego señalar los pies"),
    ("curso_4_5", 6, 2, "Put your feet into the boots.", "complex", "Tirar dunha bota imaxinaria cara arriba", "Tirar de una bota imaginaria hacia arriba"),
    ("curso_5_6", 9, 2, "paper", "noun", "Alisar unha folla enriba da mesa", "Alisar una hoja encima de la mesa"),
    ("curso_5_6", 9, 3, "Can we trade?", "phrase", "Ofrecer unha cousa e sinalar a do outro", "Ofrecer una cosa y señalar la del otro"),
    ("curso_5_6", 10, 1, "scissors", "noun", "Abrir e pechar dous dedos coma tesoiras", "Abrir y cerrar dos dedos como unas tijeras"),
    ("curso_5_6", 10, 2, "I am not finished yet", "phrase", "Dicir que non co dedo e seguir traballando", "Decir que no con el dedo y seguir trabajando"),
    ("curso_5_6", 11, 1, "It is fair to share", "phrase", "Partir algo en dous e dar unha metade", "Partir algo en dos y dar una mitad"),
    ("curso_5_6", 11, 3, "cut", "verb", "Cortar unha liña no aire cos dedos en tesoira", "Cortar una línea en el aire con los dedos en tijera"),
    ("curso_5_6", 12, 1, "I feel proud of our work", "phrase", "Inchar o peito e sinalar o traballo", "Hinchar el pecho y señalar el trabajo"),
    ("curso_5_6", 12, 3, "Yellow and blue make green!", "complex", "Xuntar as dúas mans e abrilas con sorpresa", "Juntar las dos manos y abrirlas con sorpresa"),
    ("curso_5_6", 1, 1, "The brush is between the cup and paper.", "complex", "Pór unha man entre os dous puños", "Poner una mano entre los dos puños"),
    ("curso_5_6", 2, 3, "Welcome aboard!", "phrase", "Abrir os brazos e invitar a entrar", "Abrir los brazos e invitar a entrar"),
    ("curso_5_6", 3, 2, "May I see your ticket?", "phrase", "Estender a man coa palma cara arriba", "Tender la mano con la palma hacia arriba"),
    ("curso_5_6", 4, 1, "Fasten your seatbelts", "phrase", "Cruzar un cinto imaxinario e facer clic", "Cruzar un cinturón imaginario y hacer clic"),
    ("curso_5_6", 5, 1, "Have a safe trip!", "phrase", "Dicir adeus coa man", "Decir adiós con la mano"),
    ("curso_5_6", 5, 2, "dangerous", "adjective", "Pór as mans diante e recuar", "Poner las manos delante y echarse atrás"),
    ("curso_5_6", 6, 1, "Hurry, the train is leaving!", "complex", "Correr no sitio movendo os brazos", "Correr en el sitio moviendo los brazos"),
]
BLOQUE = {"verb": "tpr_verb", "noun": "core_noun", "adjective": "adjective_opposite",
          "phrase": "functional_phrase", "complex": "functional_phrase"}


def k(en: str) -> str:
    return en.lower().strip(" .!?")


def slug(en: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", en.lower()).strip("-")


def significados() -> dict[str, tuple[str, str]]:
    out = {}

    def andar(n):
        if isinstance(n, dict):
            for c in ("vocabulario", "accionsTPR", "formulas", "estructuras"):
                for x in n.get(c) or []:
                    if isinstance(x, dict) and isinstance(x.get("en"), str):
                        out.setdefault(k(x["en"]), (x["gl"], x["es"]))
            for v in n.values():
                andar(v)
        elif isinstance(n, list):
            for v in n:
                andar(v)
    andar(json.loads(TRAMO.read_text(encoding="utf-8")))
    return out


def main() -> int:
    check = "--check" in sys.argv
    sig = significados()
    todas = {}
    ids = set()
    for f in TPR.rglob("tpr.*.json"):
        for sem in json.loads(f.read_text(encoding="utf-8"))["semanas"]:
            for p in sem["palabras"]:
                ids.add(p["id"])
                todas.setdefault(k(p["en"]), []).append(str(f.relative_to(TPR)))
    faltan, cambiados = [], {}
    for curso, mes, s, en, cat, xgl, xes in ENTRADAS:
        mi = MES_NUM.index(mes)
        f = TPR / curso / f"tpr.{mi + 1:02d}.{MESES[mi]}.json"
        if f not in cambiados:
            cambiados[f] = json.loads(f.read_text(encoding="utf-8"))
        sem = cambiados[f]["semanas"][s - 1]
        if any(k(p["en"]) == k(en) for p in sem["palabras"]):
            continue
        if k(en) in todas:
            print(f"ERROR: «{en}» ya está en {todas[k(en)]}: no se repite", file=sys.stderr)
            return 1
        faltan.append(f"{curso} {MESES[mi]} s{s}: {en}")
        if check:
            continue
        gl, es = sig[k(en)]
        gl, es = gl[0].upper() + gl[1:], es[0].upper() + es[1:]
        nid = f"{curso.replace('curso_', '')}.{MESES[mi]}.s{s}.{slug(en)}"
        while nid in ids:
            nid += "-p"
        ids.add(nid)
        pil = Counter(p.get("steam_pillar") for p in sem["palabras"]).most_common(1)
        campo = "communication_chunks" if cat in ("phrase", "complex") else \
            (Counter(p.get("semantic_field") for p in sem["palabras"]).most_common(1) or [("everyday_world",)])[0][0]
        sem["palabras"].append({
            "id": nid, "en": en[0].upper() + en[1:], "gl": gl, "es": es,
            "tprAction": {"gl": xgl, "es": xes}, "category": cat,
            "steam_pillar": pil[0][0] if pil else "core_language",
            "curriculum_block": BLOQUE[cat], "semantic_field": campo,
            "importancia": 0.0, "nivel": "frecuente", "curriculum_order": 0,
        })
    if check:
        # Y cada una sale en el cuento de su semana y su lección la enseña
        # como nueva.
        C = RAIZ / "assets/content"
        lec = json.loads((C / "leccions/leccions.json").read_text(encoding="utf-8"))["cursos"]
        contos = {(h["cursoId"], int(h["mesNumero"]), int(h["semanaSugerida"])): h
                  for h in json.loads((C / "cuentos/historias_progresivas.json").read_text(encoding="utf-8"))
                  if h.get("semanaSugerida")}
        for curso, mes, s, en, *_ in ENTRADAS:
            novas = {k(p["en"]) for u in lec[curso]["unidades"] for le in u["leccions"] for p in le.get("novas") or []}
            if k(en) not in novas:
                faltan.append(f"{curso} {mes}/{s}: «{en}» sin lección que la enseñe como nueva")
            h = contos.get((curso, MES_NUM.index(mes) + 1, s)) or {}
            if not any(k(en) == k(w) for pg in h.get("paginas", []) + h.get("misions", []) for w in pg.get("palabras", [])):
                faltan.append(f"{curso} {mes}/{s}: «{en}» no sale en el cuento de su semana")
        for x in faltan:
            print(f"FALTA: {x}")
        print("OK: todas las piezas del plan están en su semana TPR." if not faltan else
              f"ERROR: faltan {len(faltan)} piezas del plan en su semana TPR.")
        return 1 if faltan else 0
    for f, d in cambiados.items():
        orix = f.read_text(encoding="utf-8")
        sang = len(re.search(r"\n( +)\"", orix).group(1))
        nuevo = json.dumps(d, ensure_ascii=False, indent=sang) + "\n"
        if nuevo != orix:
            f.write_text(nuevo, encoding="utf-8")
    # Cada pieza nueva, con su fila en tools/tpr_clasificacion.csv; la
    # importancia y el nivel los pone después sincronizar_importancia.py.
    csv_f = RAIZ / "tools/tpr_clasificacion.csv"
    with csv_f.open(encoding="utf-8", newline="") as fh:
        rd = csv.DictReader(fh)
        campos, filas = rd.fieldnames, list(rd)
    en_csv = {r["id"] for r in filas}
    nuevas = 0
    for curso, mes, s, en, *_ in ENTRADAS:
        mi = MES_NUM.index(mes)
        d = json.loads((TPR / curso / f"tpr.{mi + 1:02d}.{MESES[mi]}.json").read_text(encoding="utf-8"))
        for p in d["semanas"][s - 1]["palabras"]:
            if k(p["en"]) == k(en) and p["id"] not in en_csv:
                filas.append({
                    "id": p["id"], "en": p["en"], "curso_origen": curso, "curso_destino": curso,
                    "mes_destino": mes, "semana_destino": s, "curriculum_block": p["curriculum_block"],
                    "steam_pillar": p["steam_pillar"], "semantic_field": p["semantic_field"],
                    "importancia": p["importancia"], "nivel": p["nivel"],
                    "motivo": "plan curricular (O-20261221-4): pieza de la unidad en la edad que la usa",
                })
                en_csv.add(p["id"])
                nuevas += 1
    if nuevas:
        with csv_f.open("w", encoding="utf-8", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=campos)
            wr.writeheader()
            wr.writerows(filas)
    print(f"OK: {len(faltan)} piezas del plan añadidas a su semana TPR; {nuevas} filas nuevas en el CSV.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
