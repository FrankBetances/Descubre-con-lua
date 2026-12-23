#!/usr/bin/env python3
"""O-20261220-3: las 3417 palabras apartadas el 20/12 entran todas, cada una en su edad.

Frank: «se quedan esas 3417 palabras y entran todas esas no se pueden quedar
fuera, siempre mediante con acciones significativas, de forma escalonada y
adaptadas a su edad, con sus respectivos gráficos y escenas».

Supuesto explícito y reversible (docs/ORDENES.md, O-20261220-3):
  - cada palabra vuelve a la edad, el mes y la semana de su id
    («4_5.abril.s3.seabed» -> 4 a 5 años, abril, semana 3);
  - si su id es de 2 a 3 o de 3 a 4 años y es de nivel A2 (Cambridge Flyers u
    Oxford 3000 A2, y no de Starters, Movers ni Oxford A1), sube a 4 a 5;
  - las nacidas en 0 a 2 vuelven a 0 a 2;
  - si dos se escriben igual en inglés, entra una vez, en la edad menor
    (la otra queda anotada en el registro como fusionada, no se pierde).

Entra al final de su semana con su acción TPR y su lámina; el orden escalonado
lo ponen después tools/curriculo/sincronizar_importancia.py y
tools/curriculo/niveles_por_importancia.py.

  python3 tools/curriculo/devolver_archivadas.py          # aplica
  python3 tools/curriculo/devolver_archivadas.py --check  # falla si alguna falta
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
TPR = RAIZ / "assets" / "content" / "tpr"
ARCHIVO = RAIZ / "tools" / "curriculo" / "archivo_palabras_fuera_de_edad.json"
REGISTRO = RAIZ / "tools" / "curriculo" / "palabras_devueltas_20261220.json"
CSV_PATH = RAIZ / "tools" / "tpr_clasificacion.csv"
FUENTES = RAIZ / "referencias" / "fuentes"
EDADES = ["0_2", "2_3", "3_4", "4_5", "5_6"]
MES = {"setembro": 9, "outubro": 10, "novembro": 11, "decembro": 12, "xaneiro": 1,
       "febreiro": 2, "marzo": 3, "abril": 4, "maio": 5, "xuno": 6}
STOP = {"a", "an", "the", "to", "and", "of", "in", "on", "is", "it", "my", "your", "you",
        "i", "me", "we", "up", "down", "out", "with", "for", "at", "this", "that", "s",
        "let", "lets", "let's", "its", "it's"}


def _sin_imagen() -> set[str]:
    """Las que Frank dejó sin imagen (O-20261119-3 y O-20261119-6)."""
    f = RAIZ / "tools" / "tpr_sin_base_aprobadas.txt"
    return {l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}


SIN_IMAGEN = _sin_imagen()


def clave(en: str) -> str:
    return " ".join(re.sub(r"[^a-z0-9]+", " ", en.lower()).split())


def _lee(f: str) -> set[str]:
    return {l.strip().lower() for l in (FUENTES / f).read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")}


def _bandas():
    a1 = _lee("cambridge_pre_a1_starters.txt") | _lee("cambridge_a1_movers.txt") | _lee("oxford_3000_a1.txt")
    a2 = _lee("cambridge_a2_flyers.txt") | _lee("oxford_3000_a2.txt")
    return a1, a2


def _cubre(en: str, conj: set[str]) -> bool:
    w = en.lower().strip(" .!?…,")
    if w in conj:
        return True
    toks = re.findall(r"[a-z']+", w)

    def ok(t: str) -> bool:
        return (t in conj or t in STOP or t.rstrip("s") in conj
                or (t.endswith("ing") and (t[:-3] in conj or t[:-3] + "e" in conj))
                or (t.endswith("ed") and (t[:-2] in conj or t[:-1] in conj)))
    return bool(toks) and all(ok(t) for t in toks)


def _frase(p: dict) -> bool:
    """Lo que 0 a 2 y 2 a 3 años no llevan (reglas de tools/reordenar_tpr_inplace.py)."""
    sys.path.insert(0, str(RAIZ / "tools"))
    import importancia_tpr as imp  # noqa: E402
    n = len(imp.tokens_en(p["en"]))
    return (p.get("category") == "complex" or n > 2
            or (n > 1 and (p.get("category") == "phrase" or p.get("curriculum_block") == "functional_phrase")))


_ESCENA: dict[str, tuple[str, int, int]] = {}


def _escena() -> dict[str, tuple[str, int, int]]:
    """Palabra -> la primera (edad, mes, semana) cuya escena la nombra."""
    if not _ESCENA:
        orden = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]
        for edad in EDADES:
            ruta = RAIZ / "assets/content/escenas" / f"escenas_curso_{edad}.json"
            if not ruta.exists():
                continue
            for e in sorted(json.loads(ruta.read_text(encoding="utf-8"))["escenas"],
                            key=lambda e: (orden.index(e["mes"]), e["semana"])):
                ks = [e["centro"], *e["satelites"], *e["palabras"].keys()]
                for k in ks:
                    k = (k.get("en") if isinstance(k, dict) else k).lower().strip(" !?.,")
                    _ESCENA.setdefault(k, (f"curso_{edad}", e["mes"], e["semana"]))
    return _ESCENA


# O-20261222-6: las movió Frank el 23/12/2026 («Mueve cuatro y compila»): son
# demasiado abstractas para 0 a 2 años. Cada una va a la semana de 4 a 5 años de
# su tema, y ninguna regla de abajo las devuelve a su sitio de antes.
MOVIDAS_POR_FRANK = {
    "0_2.setembro.s1.greet": ("curso_4_5", 12, 4),
    "0_2.setembro.s4.comfortable": ("curso_4_5", 9, 4),
    "0_2.novembro.s1.discover": ("curso_4_5", 4, 4),
    "0_2.febreiro.s3.surprising": ("curso_4_5", 2, 4),
}


def destino(p: dict, a1: set[str], a2: set[str]) -> tuple[str, int, int]:
    if p["id"] in MOVIDAS_POR_FRANK:
        return MOVIDAS_POR_FRANK[p["id"]]
    # La escena de una semana coloca sus palabras en esa edad y esa semana
    # (tools/gen_escenas.py), salvo una frase en 0 a 2 o 2 a 3.
    esc = _escena().get(p["en"].lower().strip(" !?.,"))
    if esc and not (esc[0] in ("curso_0_2", "curso_2_3") and _frase(p)):
        return esc
    edad, mes, sem = p["id"].split(".")[:3]
    curso = f"curso_{edad}"
    if edad in ("2_3", "3_4") and not _cubre(p["en"], a1) and _cubre(p["en"], a1 | a2):
        curso = "curso_4_5"
    # Una frase de varias palabras no es de 0 a 2 ni de 2 a 3: sube a 3 a 4.
    if curso in ("curso_0_2", "curso_2_3") and _frase(p):
        curso = "curso_3_4"
    return curso, MES[mes], min(4, int(sem.lstrip("s")))


def ficheros() -> dict[tuple[str, int], tuple[Path, dict]]:
    out = {}
    for f in sorted(TPR.glob("curso_*/tpr.*.json")):
        j = json.loads(f.read_text(encoding="utf-8"))
        out[(j["curso"], j["mesCalendario"])] = (f, j)
    return out


def plan(entradas: list[dict], presentes: set[str]):
    """Devuelve [(entrada, destino)] y [(entrada, id con la que se fusiona)]."""
    a1, a2 = _bandas()
    con_destino = sorted(((p, destino(p, a1, a2)) for p in entradas),
                         key=lambda x: (EDADES.index(x[1][0][6:]), x[0]["id"]))
    vistas: dict[str, str] = {}
    entran, fusion = [], []
    for p, d in con_destino:
        k = clave(p["en"])
        if k in presentes:
            fusion.append((p, "lista actual"))
        elif k in vistas:
            fusion.append((p, vistas[k]))
        else:
            vistas[k] = p["id"]
            entran.append((p, d))
    return entran, fusion


def todas_las_archivadas() -> list[dict]:
    fuente = REGISTRO if REGISTRO.exists() else ARCHIVO
    j = json.loads(fuente.read_text(encoding="utf-8"))
    if fuente == REGISTRO:
        return j["entradas"]
    return [p for v in j.values() for p in v]


def recolocar() -> int:
    """Con el registro ya escrito: lleva cada devuelta al destino que dan las reglas."""
    reg = json.loads(REGISTRO.read_text(encoding="utf-8"))
    a1, a2 = _bandas()
    por_id = {p["id"]: p for p in reg["entradas"]}
    fich = ficheros()
    mover = {}
    for wid, d in reg["destinos"].items():
        nuevo = list(destino(por_id[wid], a1, a2))
        if nuevo != d:
            mover[wid] = nuevo
            reg["destinos"][wid] = nuevo
    if not mover:
        print("OK: cada devuelta ya está en su edad.")
        return 0
    sacadas = {}
    for _, j in fich.values():
        for s in j["semanas"]:
            sacadas.update({w["id"]: w for w in s["palabras"] if w["id"] in mover})
            s["palabras"] = [w for w in s["palabras"] if w["id"] not in mover]
    for wid, (curso, mes, sem) in mover.items():
        _, j = fich[(curso, mes)]
        next(s for s in j["semanas"] if int(s["semana"]) == sem)["palabras"].append(sacadas[wid])
    for f, j in fich.values():
        f.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    crudo = CSV_PATH.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in crudo else "\n"
    lineas = crudo.split(nl)
    cab = lineas[0].split(",")
    out = [lineas[0]]
    for l in lineas[1:]:
        if l:
            row = next(csv.reader(io.StringIO(l)))
            if row[0] in mover:
                curso, mes, sem = mover[row[0]]
                row[cab.index("curso_destino")] = curso
                row[cab.index("mes_destino")] = str(mes)
                row[cab.index("semana_destino")] = str(sem)
                b = io.StringIO()
                csv.writer(b, lineterminator="").writerow(row)
                l = b.getvalue()
        out.append(l)
    CSV_PATH.write_bytes(nl.join(out).encode("utf-8"))
    REGISTRO.write_text(json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Recolocadas en su edad: {len(mover)}.")
    return 0


def aplicar() -> int:
    if REGISTRO.exists():
        return recolocar()
    archivo = json.loads(ARCHIVO.read_text(encoding="utf-8"))
    entradas = [p for v in archivo.values() for p in v]
    fich = ficheros()
    presentes = {clave(w["en"]) for _, j in fich.values() for s in j["semanas"] for w in s["palabras"]}
    entran, fusion = plan(entradas, presentes)

    for p, (curso, mes, sem) in entran:
        _, j = fich[(curso, mes)]
        semana = next(s for s in j["semanas"] if int(s["semana"]) == sem)
        w = dict(p)
        w.pop("volve", None)
        semana["palabras"].append(w)
    for (curso, mes), (f, j) in fich.items():
        f.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # CSV: una fila por palabra devuelta, con su destino. Se conserva CRLF.
    crudo = CSV_PATH.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in crudo else "\n"
    cab = crudo.split(nl, 1)[0].split(",")
    buf = io.StringIO()
    wr = csv.DictWriter(buf, fieldnames=cab, lineterminator=nl)
    for p, (curso, mes, sem) in entran:
        imp = float(p.get("importancia", 0))
        wr.writerow({
            "id": p["id"], "en": p["en"], "curso_origen": f"curso_{p['id'].split('.')[0]}",
            "curso_destino": curso, "mes_destino": mes, "semana_destino": sem,
            "curriculum_block": p["curriculum_block"], "steam_pillar": p["steam_pillar"],
            "semantic_field": p["semantic_field"], "importancia": f"{imp:.2f}",
            "nivel": p.get("nivel", "frecuente"),
            "motivo": f"devuelta a su edad (O-20261220-3); nivel {p.get('nivel', 'frecuente')} (imp={imp:.2f})",
        })
    if not crudo.endswith(nl):
        crudo += nl
    CSV_PATH.write_bytes((crudo + buf.getvalue()).encode("utf-8"))

    REGISTRO.write_text(json.dumps({
        "orden": "O-20261220-3",
        "nota": "Las 3417 palabras apartadas el 20/12/2026 vuelven a las listas; aquí queda cada una con su destino.",
        "entradas": entradas,
        "destinos": {p["id"]: list(d) for p, d in entran},
        "fusionadas": {p["id"]: con for p, con in fusion},
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    ARCHIVO.write_text("{}\n", encoding="utf-8")
    print(f"Devueltas {len(entran)}; fusionadas con la misma palabra inglesa {len(fusion)}; total {len(entradas)}.")
    return 0


def comprobar() -> int:
    if not REGISTRO.exists():
        print("FAIL: las palabras apartadas siguen fuera de las listas (O-20261220-3).", file=sys.stderr)
        return 1
    reg = json.loads(REGISTRO.read_text(encoding="utf-8"))
    fich = ficheros()
    en_listas: dict[str, tuple[str, dict]] = {}
    por_en: set[str] = set()
    for (curso, _), (_, j) in fich.items():
        for s in j["semanas"]:
            for w in s["palabras"]:
                en_listas[w["id"]] = (curso, w)
                por_en.add(clave(w["en"]))
    fallos = []
    archivo = json.loads(ARCHIVO.read_text(encoding="utf-8"))
    if any(archivo.values()):
        fallos.append("el archivo de apartadas vuelve a tener palabras fuera de las listas")
    for p in reg["entradas"]:
        if p["id"] in reg["destinos"]:
            if p["id"] not in en_listas:
                fallos.append(f"{p['id']} ({p['en']}) no está en ninguna lista")
                continue
            curso_real, w = en_listas[p["id"]]
            if curso_real != destino(p, *_bandas())[0]:
                fallos.append(f"{p['id']} ({p['en']}) está en {curso_real} y su edad es {destino(p, *_bandas())[0]}")
            if not w.get("tprAction", {}).get("gl") or not w.get("tprAction", {}).get("es"):
                fallos.append(f"{p['id']} sin acción TPR")
            if not w.get("lamina") and clave(w["en"]) not in SIN_IMAGEN and w["en"].lower().strip(" .!?") not in SIN_IMAGEN:
                fallos.append(f"{p['id']} sin lámina y sin decisión de Frank")
        elif clave(p["en"]) not in por_en:
            fallos.append(f"{p['id']} ({p['en']}) fusionada pero su palabra inglesa no está en ninguna lista")
    total = len(reg["entradas"])
    if fallos:
        for f in fallos[:30]:
            print("FAIL:", f, file=sys.stderr)
        print(f"FAIL: {len(fallos)} de {total}", file=sys.stderr)
        return 1
    print(f"OK: las {total} palabras apartadas están en las listas ({len(reg['destinos'])} con su id, "
          f"{len(reg['fusionadas'])} con la misma palabra inglesa ya presente).")
    return 0


if __name__ == "__main__":
    sys.exit(comprobar() if "--check" in sys.argv else aplicar())
