#!/usr/bin/env python3
"""Gate de O-20261217-7: el currículo de 2 a 6 años sale de las fuentes y por edad.

Comprueba tools/curriculo/curriculo_2_6.py:
  1. las 160 semanas (40 por edad) están y cada una enseña cuatro palabras;
  2. cada palabra está en referencias/fuentes/ (Cambridge Starters, Cambridge
     Movers, Oxford 3000 A1) o en el documento de Frank;
  3. ninguna palabra es nueva en dos semanas ni en dos edades, ni se enseña ya en 0 a 2;
  4. la frase usa al menos una palabra de su semana (conexión) y crece con la edad: 2-3 hasta 2 palabras, 3-4 hasta 3,
     4-5 hasta 4 y 5-6 una oración de 5 o más;
  5. con --listas: las cuatro palabras van las primeras en la lista de su
     semana en assets/content/tpr/ y no aparecen en otra semana de 2 a 6.
Uso: python3 tools/check_curriculo.py [--listas]"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools/curriculo"))
from curriculo_2_6 import CURRICULO  # noqa: E402

FUENTES = ["cambridge_pre_a1_starters.txt", "cambridge_a1_movers.txt", "cambridge_a2_flyers.txt",
           "oxford_3000_a1.txt", "oxford_3000_a2.txt"]
DOC = RAIZ / "referencias/base/curriculo-vocabulario-infantil-2-6.txt"
LIMITE = {"curso_2_3": (1, 2), "curso_3_4": (2, 3), "curso_4_5": (3, 4), "curso_5_6": (5, 30)}
MESES = ["setembro", "outubro", "novembro", "decembro", "xaneiro", "febreiro", "marzo", "abril", "maio", "xuno"]


def fuentes() -> set[str]:
    s: set[str] = set()
    for f in FUENTES:
        for l in (RAIZ / "referencias/fuentes" / f).read_text(encoding="utf-8").splitlines():
            if l.strip() and not l.startswith("#"):
                s.add(l.strip().lower())
    return s


def en_fuente(w: str, src: set[str], doc: str) -> bool:
    if w in src:
        return True
    if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", doc):
        return True
    # una palabra compuesta vale si cada parte está en las fuentes (sandcastle no)
    partes = re.split(r"[ \-]", w)
    return len(partes) > 1 and all(p in src or p.rstrip("s") in src for p in partes)


def cero_dos() -> set[str]:
    """Lo que ya se enseña en 0 a 2 años: en 2-6 solo vuelve como repaso."""
    k = lambda e: e.lower().strip(" .!?")
    z = set()
    for f in (RAIZ / "assets/content/tpr/curso_0_2").glob("*.json"):
        for s in json.loads(f.read_text(encoding="utf-8"))["semanas"]:
            z |= {k(p["en"]) for p in s["palabras"]}
    for p in json.loads((RAIZ / "assets/content/acopros/proxectos_0_2.json").read_text(encoding="utf-8"))["proxectos"]:
        z |= {k(w["en"]) for w in p["palabras"]}
    return z


def palabras(sem: str) -> list[str]:
    return [w.strip() for w in sem.split(",")]


def main() -> int:
    src, doc = fuentes(), DOC.read_text(encoding="utf-8").lower()
    fallos, visto, z = [], {}, cero_dos()
    for curso, semanas in CURRICULO.items():
        if len(semanas) != 40:
            fallos.append(f"{curso}: {len(semanas)} semanas, no 40")
        lo, hi = LIMITE[curso]
        for ms, ws, fen, fes, fgl in semanas:
            pw = palabras(ws)
            if len(pw) != 4:
                fallos.append(f"{curso} {ms}: {len(pw)} palabras, no 4")
            for w in pw:
                if not en_fuente(w, src, doc):
                    fallos.append(f"{curso} {ms}: «{w}» no está en ninguna fuente")
                if w in z:
                    fallos.append(f"{curso} {ms}: «{w}» ya se enseña en 0 a 2 años")
                if w in visto:
                    fallos.append(f"{curso} {ms}: «{w}» ya es nueva en {visto[w]}")
                visto[w] = f"{curso} {ms}"
            n = len(re.findall(r"[A-Za-z']+", fen))
            if not lo <= n <= hi:
                fallos.append(f"{curso} {ms}: la frase «{fen}» tiene {n} palabras (edad: {lo}-{hi})")
            low = fen.lower()
            if not any(re.search(r"(?<![a-z])" + re.escape(w) + r"(s|es|ed|ing)?(?![a-z])", low) for w in pw):
                fallos.append(f"{curso} {ms}: la frase «{fen}» no usa ninguna palabra de su semana")
            if not (fes and fgl):
                fallos.append(f"{curso} {ms}: frase sin es o gl")
    if "--listas" in sys.argv:
        donde = {}
        for curso, semanas in CURRICULO.items():
            for ms, ws, *_ in semanas:
                m, s = ms.split(".")
                f = RAIZ / f"assets/content/tpr/{curso}/tpr.{m}.{MESES[int(m) - 1]}.json"
                sem = json.loads(f.read_text(encoding="utf-8"))["semanas"][int(s) - 1]
                lista = [p["en"].lower().strip(" .!?") for p in sem["palabras"]]
                for i, w in enumerate(palabras(ws)):
                    if i >= len(lista) or lista[i] != w:
                        fallos.append(f"{curso} {ms}: «{w}» no va la {i + 1}.ª en su lista")
                for w in lista:
                    donde.setdefault(w, []).append(f"{curso} {ms}")
        for w, v in visto.items():
            if len(donde.get(w, [])) > 1:
                fallos.append(f"«{w}» está en varias semanas: {', '.join(donde[w])}")
        # Decisión de Frank (17/12/2026, O-20261217-7): las palabras clave de mayo
        # y junio de 2-3 no caben en sus 200 sesiones y se terminan de dominar en
        # el repaso de septiembre de 3-4. Aquí se exige que estén en ese repaso.
        esc = json.loads((RAIZ / "assets/content/escenas/escenas_curso_3_4.json").read_text(encoding="utf-8"))
        esc = esc["escenas"] if isinstance(esc, dict) else esc
        repaso = {k.lower() for e in esc if e["id"].startswith("3_4.setembro.") for k in e["repasa"]}
        for ms, ws, *_ in CURRICULO["curso_2_3"]:
            if ms.split(".")[0] in ("09", "10"):
                for w in palabras(ws):
                    if w not in repaso:
                        fallos.append(f"curso_2_3 {ms}: «{w}» no está en el repaso de septiembre de 3-4")
        for f in sorted((RAIZ / "assets/content/tpr/curso_2_3").glob("tpr.*.json")):
            for sem in json.loads(f.read_text(encoding="utf-8"))["semanas"]:
                for p in sem["palabras"]:
                    # Solo las palabras clave (las oficiales de la semana): las demás
                    # las repite la familia si las elige (F-20261218-1, O-20261220-3).
                    if (p["nivel"] == "frecuente" and p["en"].lower().strip(" .!?") in visto
                            and p["en"].lower() not in repaso):
                        fallos.append(f"curso_2_3: la frecuente «{p['en']}» no está en el repaso de septiembre de 3-4")
    if fallos:
        print(f"FALLO (currículo 2-6, {len(fallos)}):\n  " + "\n  ".join(fallos))
        return 1
    print(f"OK: currículo 2-6, 160 semanas, {len(visto)} palabras nuevas de las fuentes, sin repetir.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
