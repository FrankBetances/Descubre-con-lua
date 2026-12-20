#!/usr/bin/env python3
"""En 2 a 6 años, las palabras más importantes se repiten más (tarea 2 de
docs/PENDIENTES.md, orden de Frank del 18/12/2026: «centrarse en las palabras
más importantes, las que más se repiten en la vida se repiten más, las demás
menos»).

    python3 tools/curriculo/niveles_por_importancia.py           # aplica
    python3 tools/curriculo/niveles_por_importancia.py --check   # sale 1 si no está al día

Dentro de cada edad de 2 a 6, por importancia (tools/importancia_tpr.py):
la mitad más importante es «prioritaria» (de 30 a 40 exposiciones en casa y
cinco retornos en el aula) y la otra mitad «frecuente» (de 20 a 29 y cuatro
retornos). Las dos entran como nuevas: ninguna se queda fuera (tarea 3). El
corte a la mitad es un supuesto reversible: se cambia en MITAD.
En cada semana van primero las prioritarias, y curriculum_order se renumera.
0 a 2 conserva sus niveles y solo ordena la semana. Las palabras de la escena de
cada semana van primero y son prioritarias (O-20261220-3).
"""
import csv
import io
import json
import math
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
MODELO = RAIZ / "assets/content/tpr/modelo.json"
CSV = RAIZ / "tools/tpr_clasificacion.csv"
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
ESCENAS = RAIZ / "assets/content/escenas"


def oficiales() -> dict[tuple[str, int, int], list[str]]:
    """(curso, mes, semana) -> las cuatro palabras oficiales, en su orden (curriculo_2_6.py)."""
    sys.path.insert(0, str(RAIZ / "tools" / "curriculo"))
    from curriculo_2_6 import CURRICULO  # noqa: E402
    meses = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]
    out = {}
    for curso, semanas in CURRICULO.items():
        for ms, ws, *_ in semanas:
            m, sm = ms.split(".")
            out[(curso, meses[int(m) - 1], int(sm))] = [w.strip().lower() for w in ws.split(",")]
    return out


def foco_de(curso: str) -> dict[tuple[int, int], set[str]]:
    """(mes, semana) -> palabras centro y satélite de su escena (van primero)."""
    ruta = ESCENAS / f"escenas_{curso}.json"
    if not ruta.exists():
        return {}
    out = {}
    for e in json.loads(ruta.read_text(encoding="utf-8"))["escenas"]:
        ks = [e["centro"], *e["satelites"]]
        out[(e["mes"], e["semana"])] = {(k.get("en") if isinstance(k, dict) else k).lower() for k in ks}
    return out
MITAD = 0.5
RANK = {"prioritaria": 0, "frecuente": 1, "complementaria": 2}


def main() -> int:
    check = "--check" in sys.argv
    modelo = json.loads(MODELO.read_text(encoding="utf-8"))
    nivel_de, malos = {}, 0
    ofi = oficiales()
    for c in modelo["cursos"]:
        if c["id"] not in CURSOS:
            continue
        fich = [(RAIZ / r) for r in c["meses"]]
        datos = [(f, f.read_text(encoding="utf-8")) for f in fich]
        js = [json.loads(t) for _, t in datos]
        todas = [p for j in js for s in j["semanas"] for p in s["palabras"]]
        foco = foco_de(c["id"])
        ofi_id = {}
        for j in js:
            for s in j["semanas"]:
                lst = ofi.get((c["id"], j["mesCalendario"], s["semana"]), [])
                for p in s["palabras"]:
                    k = p["en"].lower().strip(" .!?")
                    if k in lst:
                        ofi_id[p["id"]] = lst.index(k)
        en_foco = set(ofi_id) | {p["id"] for j in js for s in j["semanas"] for p in s["palabras"]
                   if p["en"].lower() in foco.get((j["mesCalendario"], s["semana"]), set())}
        if c["id"] == "curso_0_2":
            # 0 a 2 conserva sus niveles; solo se ordena la semana.
            # Las devueltas por O-20261220-3 entran todas como nuevas: ninguna
            # se queda en complementaria (que nunca entra como nueva en casa).
            reg = RAIZ / "tools/curriculo/palabras_devueltas_20261220.json"
            dev = set(json.loads(reg.read_text(encoding="utf-8"))["destinos"]) if reg.exists() else set()
            nivel_de.update({p["id"]: ("frecuente" if p["id"] in dev and p["nivel"] == "complementaria"
                                       else p["nivel"]) for p in todas})
        else:
            orden = sorted(todas, key=lambda p: (-p.get("importancia", 0), p["curriculum_order"]))
            corte = math.ceil(len(orden) * MITAD)
            for i, p in enumerate(orden):
                # La escena de la semana es lo más importante de esa semana.
                nivel_de[p["id"]] = "prioritaria" if i < corte or p["id"] in en_foco else "frecuente"
        n = 0
        for (f, orix), j in zip(datos, js):
            for s in j["semanas"]:
                for p in s["palabras"]:
                    if p["nivel"] != nivel_de[p["id"]]:
                        malos += 1
                        p["nivel"] = nivel_de[p["id"]]
                # Primero las cuatro oficiales de la semana, en su orden; luego la escena.
                s["palabras"].sort(key=lambda p: (RANK[p["nivel"]], ofi_id.get(p["id"], 4),
                                                  p["id"] not in en_foco))
                for p in s["palabras"]:
                    n += 1
                    if p["curriculum_order"] != n:
                        malos += 1
                        p["curriculum_order"] = n
            if not check:
                sangria = len(re.search(r"\n( +)\"", orix).group(1))
                nuevo = json.dumps(j, ensure_ascii=False, indent=sangria) + ("\n" if orix.endswith("\n") else "")
                if nuevo != orix:
                    f.write_text(nuevo, encoding="utf-8")
    lineas = CSV.read_bytes().decode("utf-8").split("\r\n")
    cab = lineas[0].split(",")
    i_niv = cab.index("nivel")
    out = [lineas[0]]
    for l in lineas[1:]:
        if not l:
            out.append(l)
            continue
        row = next(csv.reader(io.StringIO(l)))
        nv = nivel_de.get(row[0])
        if nv and row[i_niv] != nv:
            malos += 1
            row[i_niv] = nv
            row[-1] = re.sub(r"nivel (prioritaria|frecuente|complementaria)", f"nivel {nv}", row[-1])
        b = io.StringIO()
        csv.writer(b, lineterminator="").writerow(row)
        out.append(b.getvalue())
    if check:
        print(f"{malos} diferencias" if malos else "OK: niveles de 2 a 6 por importancia")
        return 1 if malos else 0
    CSV.write_bytes("\r\n".join(out).encode("utf-8"))
    print(f"{malos} cambios")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
