#!/usr/bin/env python3
"""F-20261225-7: cada palabra con SU gesto y SU dibujo, en las cinco edades.

  1. Ninguna palabra sin gesto en gallego y castellano, ni con el de relleno
     («Señala o coge lo que nombras», «Ten en la mano aquello de lo que hablas»).
  2. Ninguna palabra sin lámina que exista.
  3. Dos palabras distintas de la misma semana no llevan el mismo dibujo: en los
     juegos de tocar, el niño no podría saber cuál es.
  4. En las lecciones y en las rutinas de las escenas, el gesto que acompaña a
     una palabra es el de esa palabra, no el de otra ni su traducción.

Uso: python3 tools/check_palabra_xesto_lamina.py [--autotest]"""
from __future__ import annotations

import collections
import hashlib
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
from xestos import RECHEO, e_recheo, norma, xestos_validos  # noqa: E402

CONTIDO, LAMINAS = RAIZ / "assets/content", RAIZ / "assets/brand/laminas"
# Lo que se dice en un ejercicio y tiene que llevar su gesto en leccions.json.
ENSINA = {"noun", "verb", "adjective", "formula", "estructura", "palabra", "orde"}


def debuxo(clave: str) -> str | None:
    """La huella de lo que se pinta: dos claves con las mismas formas son iguales."""
    j = LAMINAS / f"{clave}.json"
    if j.is_file():
        return hashlib.sha1(json.dumps(json.loads(j.read_text(encoding="utf-8")).get("formas"), sort_keys=True).encode()).hexdigest()
    for ext in ("webp", "png", "jpg"):
        f = LAMINAS / f"{clave}.{ext}"
        if f.is_file():
            return hashlib.sha1(f.read_bytes()).hexdigest()
    return None


def fallos_semana(onde: str, palabras: list[dict], pinta=debuxo) -> list[str]:
    out, iguais = [], collections.defaultdict(dict)
    for w in palabras:
        if e_recheo(w.get("tprAction")):
            out.append(f"{onde}: «{w['en']}» sin gesto propio")
        d = pinta(w["lamina"]) if w.get("lamina") else None
        if d is None:
            out.append(f"{onde}: «{w['en']}» sin lámina")
        else:
            iguais[d][norma(w["en"])] = w["lamina"]
    return out + [f"{onde}: {', '.join(sorted(g))} llevan el mismo dibujo" for g in iguais.values() if len(g) > 1]


def recheos(o, onde: str, out: set) -> None:
    if isinstance(o, dict):
        for v in o.values():
            recheos(v, onde, out)
        if onde == "leccions/leccions.json" and o.get("tipo") in ENSINA and o.get("en") and o.get("gl") and "que" in o \
                and e_recheo(o.get("xesto")):
            out.add(f"{onde}: «{o['en']}» sin gesto propio")
    elif isinstance(o, list):
        for v in o:
            recheos(v, onde, out)
    elif isinstance(o, str) and RECHEO.search(o):
        out.add(f"{onde}: gesto de relleno «{o[:80]}»")


def alleos(o, curso: str, onde: str, out: set, sentido: dict | None = None) -> None:
    """Gestos que no son los de la palabra que acompañan."""
    if isinstance(o, dict):
        if isinstance(o.get("en"), str) and isinstance(o.get("xesto"), dict):
            v = [x["es"] for x in xestos_validos(curso, o["en"])]
            es = o["xesto"].get("es")
            if v and es not in v and es != (sentido or {}).get(norma(o["en"])):
                out.add(f"{onde}: «{o['en']}» lleva el gesto de otra cosa: {es}")
        for v in o.values():
            alleos(v, curso, onde, out, sentido)
    elif isinstance(o, list):
        for v in o:
            alleos(v, curso, onde, out, sentido)


def autotest() -> int:
    x = {"gl": "Tocar os xeonllos", "es": "Tocarse las rodillas"}
    pinta = {"a": "1", "b": "1", "c": "2"}.get
    casos = [
        ([{"en": "Knee", "tprAction": x, "lamina": "a"}, {"en": "Hill", "tprAction": x, "lamina": "c"}], 0),
        ([{"en": "Knee", "tprAction": {"gl": "Sinala ou colle o que nomeas: xeonllo.", "es": "x"}, "lamina": "a"}], 1),
        ([{"en": "Knee", "lamina": "a"}], 1),
        ([{"en": "Knee", "tprAction": x, "lamina": "z"}], 1),
        ([{"en": "Vegetable", "tprAction": x, "lamina": "a"}, {"en": "Broccoli", "tprAction": x, "lamina": "b"}], 1),
    ]
    mal = [i for i, (p, n) in enumerate(casos) if len(fallos_semana("t", p, pinta)) != n]
    propio = xestos_validos("curso_2_3", "Knee")[0]
    for x_, n in ((propio, 0), ({"gl": "x", "es": "Dar una palmada"}, 1)):
        vistos: set = set()
        alleos({"en": "Knee", "xesto": x_}, "curso_2_3", "t", vistos)
        if len(vistos) != n:
            mal.append(f"gesto ajeno {n}")
    print(f"FALLO autotest: casos {mal}" if mal else "OK autotest")
    return bool(mal)


def main() -> int:
    if "--autotest" in sys.argv:
        return autotest()
    out, n = [], 0
    for f in sorted((CONTIDO / "tpr").glob("*/*.json")):
        for s in json.loads(f.read_text(encoding="utf-8")).get("semanas") or []:
            p = s.get("palabras") or []
            n += len(p)
            out += fallos_semana(f"{f.parent.name} {f.stem[4:]} s{s.get('semana')}", p)
    soltos: set[str] = set()
    for f in sorted(CONTIDO.rglob("*.json")):
        recheos(json.loads(f.read_text(encoding="utf-8")), str(f.relative_to(CONTIDO)), soltos)
    for curso, c in json.loads((CONTIDO / "leccions/leccions.json").read_text(encoding="utf-8"))["cursos"].items():
        alleos(c, curso, f"lecciones {curso}", soltos)
        for e in json.loads((CONTIDO / f"escenas/escenas_{curso}.json").read_text(encoding="utf-8"))["escenas"]:
            sentido = {norma(w["en"]): w["xesto"]["es"] for w in e["palabras"].values() if w.get("xesto")}
            for w in e["palabras"].values():
                if e_recheo(w.get("xesto")):
                    soltos.add(f"escenas {curso}: «{w['en']}» sin gesto en EMPEZAR")
            for capa in e["capas"].values():
                alleos(capa.get("rutinas"), curso, f"escenas {curso}", soltos, sentido)
    out += sorted(soltos)
    if out:
        print(f"FALLO: {len(out)}")
        print("\n".join(f"  {x}" for x in out[:60]))
        return 1
    print(f"OK: {n} palabras con su gesto y su dibujo, sin repetir dibujo en la semana; ningún gesto ajeno en lecciones ni rutinas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
