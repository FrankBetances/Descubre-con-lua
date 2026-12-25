"""F-20261225-7: el gesto propio de cada palabra, de tools/xestos_das_palabras.txt."""
from __future__ import annotations

import functools
import json
import re
import sys
from pathlib import Path

TABOA = Path(__file__).resolve().parent / "xestos_das_palabras.txt"
# Los gestos de relleno que no dicen nada de la palabra. Nunca salen de aquí.
RECHEO = re.compile(r"señala o coge lo que nombras|sinala ou colle o que nomeas|ten en la mano aquello de lo que|ten na man aquilo do que", re.I)


def norma(en: str) -> str:
    return re.sub(r"\s+", " ", en.replace("’", "'").replace("…", "")).strip(" .!?¡¿").lower()


@functools.cache
def taboa() -> dict[tuple[str, str], dict]:
    out = {}
    for n, linea in enumerate(TABOA.read_text(encoding="utf-8").splitlines(), 1):
        if not linea.strip() or linea.startswith("#"):
            continue
        campos = [c.strip() for c in linea.split(" | ")]
        if len(campos) != 4 or not all(campos) or (campos[0], norma(campos[1])) in out:
            raise SystemExit(f"{TABOA.name}:{n}: línea mal escrita o repetida: {linea}")
        out[(campos[0], norma(campos[1]))] = {"gl": campos[2], "es": campos[3]}
    return out


def xesto_de(en: str, curso: str = "*") -> dict | None:
    t = taboa()
    x = t.get((curso, norma(en))) or t.get(("*", norma(en)))
    return dict(x) if x else None


@functools.cache
def _bancos() -> tuple[dict, dict, dict]:
    """(curso, palabra) → sus gestos; palabra → gestos de cualquier edad; frase → gesto."""
    c = TABOA.parent.parent / "assets" / "content"
    propios, todos, frases = {}, {}, {}
    for f in sorted((c / "tpr").glob("curso_*/tpr.*.json")):
        for s in json.loads(f.read_text(encoding="utf-8")).get("semanas") or []:
            for w in s.get("palabras") or []:
                if not e_recheo(w.get("tprAction")):
                    x = {k: w["tprAction"][k] for k in ("gl", "es")}
                    propios.setdefault((f.parent.name, norma(w["en"])), []).append(x)
                    todos.setdefault(norma(w["en"]), []).append(x)
    for fr in json.loads((c / "registro" / "frases.json").read_text(encoding="utf-8"))["frases"]:
        if fr.get("en") and not e_recheo(fr.get("accion")):
            frases.setdefault(norma(fr["en"]), []).append({k: fr["accion"][k] for k in ("gl", "es")})
    return propios, todos, frases


def xestos_validos(curso: str, en: str) -> list[dict]:
    """Los gestos que son de esa palabra en ese curso. Manda la lista de su edad;
    si no está, la tabla, el registro de frases o la lista de otra edad."""
    propios, todos, frases = _bancos()
    k, t = norma(en), xesto_de(en, curso.removeprefix("curso_"))
    if (curso, k) in propios:
        return propios[(curso, k)]
    return ([t] if t else []) + frases.get(k, []) + todos.get(k, [])


def cada_un_co_seu(o, curso: str, en_falta: set) -> None:
    """Recorre el contenido y pone a cada palabra su gesto, nunca el de otra."""
    if isinstance(o, dict):
        if isinstance(o.get("en"), str) and isinstance(o.get("xesto"), dict):
            validos = xestos_validos(curso, o["en"])
            if not validos:
                en_falta.add((curso, o["en"], o["xesto"].get("es", "")))
            elif {k: o["xesto"].get(k) for k in ("gl", "es")} not in validos:
                o["xesto"] = dict(validos[0])
        for v in o.values():
            cada_un_co_seu(v, curso, en_falta)
    elif isinstance(o, list):
        for v in o:
            cada_un_co_seu(v, curso, en_falta)


def e_recheo(x) -> bool:
    return not isinstance(x, dict) or not x.get("gl") or not x.get("es") or bool(RECHEO.search(x["gl"] + x["es"]))


def ou_falta(en: str) -> dict:
    """El gesto de la tabla, o para: nunca uno de relleno."""
    x = xesto_de(en)
    if not x:
        print(f"FALLO: «{en}» no tiene gesto propio: escríbelo en tools/xestos_das_palabras.txt", file=sys.stderr)
        raise SystemExit(1)
    return x
