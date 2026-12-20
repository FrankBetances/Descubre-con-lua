#!/usr/bin/env python3
"""La importancia de cada palabra, recalculada con el contenido de hoy.

    python3 tools/curriculo/sincronizar_importancia.py

La importancia (tools/importancia_tpr.py) cuenta, entre otras cosas, cuántas
veces sale cada palabra en cuentos, lecciones y canciones. Al dejar cada edad
solo con sus palabras (O-20261220-2) esas cuentas cambian; esto escribe la
importancia nueva en tools/tpr_clasificacion.csv (y en su «imp=» del motivo) y
en el campo "importancia" de las listas TPR. No cambia ningún nivel ni orden.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools"))
import importancia_tpr as I  # noqa: E402


def main() -> int:
    scores = I.calcular_importancias(I.cargar_tpr_completo())
    csvp = I.CSV_PATH
    lineas = csvp.read_bytes().decode("utf-8").split("\r\n")
    cab = lineas[0].split(",")
    i_en, i_imp = cab.index("en"), cab.index("importancia")
    n = 0
    import csv
    import io
    out = [lineas[0]]
    for l in lineas[1:]:
        if not l:
            out.append(l)
            continue
        row = next(csv.reader(io.StringIO(l)))
        k = I.clave_en(row[i_en])
        if k in scores:
            nuevo = str(scores[k]["importancia"])
            if row[i_imp] != nuevo:
                row[i_imp] = nuevo
                row[-1] = re.sub(r"imp=[0-9.]+", f"imp={nuevo}", row[-1])
                n += 1
        b = io.StringIO()
        csv.writer(b, lineterminator="").writerow(row)
        out.append(b.getvalue())
    csvp.write_bytes("\r\n".join(out).encode("utf-8"))
    m = 0
    for f in sorted((RAIZ / "assets/content/tpr").glob("curso_*/tpr.*.json")):
        orix = f.read_text(encoding="utf-8")
        d = json.loads(orix)
        cambio = False
        for s in d["semanas"]:
            for p in s["palabras"]:
                k = I.clave_en(p["en"])
                if k in scores and "importancia" in p and p["importancia"] != scores[k]["importancia"]:
                    p["importancia"] = scores[k]["importancia"]
                    cambio = True
                    m += 1
        if cambio:
            sangria = len(re.search(r"\n( +)\"", orix).group(1))
            f.write_text(json.dumps(d, ensure_ascii=False, indent=sangria) + ("\n" if orix.endswith("\n") else ""),
                         encoding="utf-8")
    print(f"importancia al día: {n} filas del CSV, {m} palabras de las listas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
