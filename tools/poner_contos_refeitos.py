#!/usr/bin/env python3
"""Lleva a la app los cuentos rehechos, escritos en un fichero aparte.

    python3 tools/poner_contos_refeitos.py <fichero.json>

Del cuento que ya está conserva su identidad (id, mes, semana, edad, título y
licencia); cambia el texto, las preguntas, las misiones, el reto y los dibujos.
El dibujo de la página n del cuento conto_017_s1 se llama conto_017_s1_n.
"""
import glob
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONTOS = RAIZ / "assets/content/cuentos/historias_progresivas.json"
TIPOS = {1: ("Comprensión literal", "Comprensión literal"), 2: ("Por que pasa", "Por qué pasa"),
         3: ("E se…?", "¿Y si…?")}
IDADE = {1: "0 a 3 anos", 2: "3 a 5 anos", 3: "4 a 6 anos"}


def clave(t):
    return re.sub(r"\s+", " ", re.sub(r"[\s.!?,;:…]+$", "", t.strip().lower()))


def main() -> int:
    novos = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    contos = json.loads(CONTOS.read_text(encoding="utf-8"))
    cat = {}
    for f in sorted(glob.glob(str(RAIZ / "assets/content/tpr/curso_*/tpr.*.json"))):
        t = json.loads(Path(f).read_text(encoding="utf-8"))
        for s in t["semanas"]:
            for p in s["palabras"]:
                cat.setdefault(clave(p["en"]), {})[(t["curso"], t["orden"], s["semana"])] = p
    # Las de la lección que no están en el banco TPR («Take it off!»).
    lec = json.loads((RAIZ / "assets/content/leccions/leccions.json").read_text(encoding="utf-8"))["cursos"]
    for cur, v in lec.items():
        for m, u in enumerate(v["unidades"], 1):
            for le in u["leccions"]:
                for p in le["novas"]:
                    if p.get("en") and clave(p["en"]) not in cat:
                        cat[clave(p["en"])] = {(cur, m, le["numero"]): {**p, "id": p["lamina"], "tprAction": p["xesto"]}}
    for c in contos:
        n = novos.get(c["id"])
        if not n:
            continue
        sem = (c["cursoId"], c["mesNumero"], c["semanaSugerida"])

        def pal(en):
            e = cat[clave(en)]
            return e.get(sem) or next((v for k, v in e.items() if k[0] == sem[0]), None) or next(iter(e.values()))
        c["sinopse"] = n["sinopse"]
        c["ensina"] = n["ensina"]
        c["misions"] = n["misions"]
        todas = [w for p in n["paginas"] for w in p["palabras"]] + [w for m in n["misions"] for w in m["palabras"]]
        # Significado, gesto y lámina de cada palabra: algunas son de otra semana.
        c["dicionario"] = [{k: v for k, v in {"en": en, **{k: pal(en).get(k) for k in
                            ("id", "gl", "es", "tprAction", "category", "lamina")}}.items() if v is not None}
                           for en in dict.fromkeys(todas)]
        r = pal(n["reto"])
        c["tprOral"] = {"fraseEn": r["en"], "comandoGl": r["tprAction"]["gl"], "comandoEs": r["tprAction"]["es"]}
        c["paginas"] = [{
            "numero": i, "tituloPagina": p["tituloPagina"], "lamina": f"{c['id']}_{i}", "texto": p["texto"],
            "preguntaImaxe": p["sinalar"], "preguntaExplicar": p["explicar"],
            "vocabularioClave": [pal(w)["gl"] for w in p["palabras"]],
            "vocabularioClaveEs": [pal(w)["es"] for w in p["palabras"]],
            "palabras": p["palabras"],
        } for i, p in enumerate(n["paginas"], 1)]
        c["preguntasGraduadas"] = [{
            "nivel": q["nivel"], "rangoIdade": IDADE[q["nivel"]],
            "tipo": dict(zip(("gl", "es"), TIPOS[q["nivel"]])), "enunciado": q["enunciado"],
            "respostaModelo": q["resposta"], "pistaEducadora": q["pista"],
        } for q in n["preguntas"]]
    CONTOS.write_text(json.dumps(contos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(novos)} cuentos puestos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
