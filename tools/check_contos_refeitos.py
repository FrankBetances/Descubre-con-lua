#!/usr/bin/env python3
"""Los cuentos rehechos cuentan una historia que enseña una cosa.

    python3 tools/check_contos_refeitos.py [--autotest]

O-20270101-1 y 2: quienes probaron los cuentos dijeron que eran «una serie de
palabras que pierden sentido». Este control impide que vuelva a pasar en todo
cuento que lleve «ensina» (el rehecho, docs/PLAN_CUENTOS_Y_NIVEL.md):

- dice qué enseña y de qué va, en gallego y en castellano;
- tiene las páginas y el largo de su edad, y cada página su propio dibujo, que
  existe y no se usa en ninguna otra página de ningún cuento;
- lleva en el texto solo las palabras inglesas que mueven la historia (hasta 2,
  2, 3, 4 o 5 según la edad), cada una al menos dos veces, dos por página como
  mucho, y el narrador no las traduce;
- no lleva frases de relleno;
- pregunta en cada página para señalar y para explicar, sin repetir ninguna en
  todos los cuentos rehechos;
- tiene misión de martes a viernes, la del miércoles con el nombre del STEAM del
  mes, y entre el texto y las misiones está cada palabra de su semana, una vez.
"""
from __future__ import annotations

import copy
import glob
import json
import re
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
C = RAIZ / "assets/content"
LAMINAS = RAIZ / "assets/brand/laminas"
# curso: páginas mínimas y máximas, palabras mínimas y máximas por página, inglés
MEDIDAS = {"curso_0_2": (4, 5, 8, 20, 2), "curso_2_3": (5, 6, 12, 24, 2),
           "curso_3_4": (6, 7, 18, 34, 3), "curso_4_5": (6, 8, 22, 38, 4),
           "curso_5_6": (7, 8, 26, 44, 5)}
RECHEO = re.compile(
    r"en inglés|quere dicir|quiere decir|significa|lúa (sinala|señala|fai o xesto|hace el gesto) (e|y) di|"
    r"e todos repiten|y todos repiten|mira: «|e ademais|y además|\( ?“|“ ?\)|colorín|"
    r"aprendeu que|aprendió que|a partir de ent|desde entón|desde entonces", re.I)


# Palabras que solo son de una de las dos lenguas: si aparecen en la otra, es un
# trozo sin traducir («ununha formiga» en el texto en castellano).
ALLEAS = {
    "es": set("""unha unhas ununha dunha nunha dun nun coa coas cos pola polas non neno nenos nena nenas
        formiga formigas unlla unllas moito moita moitos moitas tamén máis pés mans auga ollos cando
        despois chuvia neve calcetíns bágoas xesto xogo xogos amodo paseniño""".split()),
    "gl": set("""una unos unas y los las muy mucho mucha muchos muchas también más pies manos agua ojos
        cuando después lluvia nieve hormiga hormigas explota monstruo monstruos cocodrilo cocodrilos
        columpio columpiarse escoba arena picor mordisco juego juegos hay hace despacio""".split()),
}


def doutra_lingua(x, onde=""):
    """Los trozos de un cuento que llevan palabras de la otra lengua."""
    if isinstance(x, dict):
        for l, alleas in ALLEAS.items():
            if isinstance(x.get(l), str):
                sen_ingles = re.sub(r"“[^”]*”", " ", x[l].lower())
                for w in re.findall(r"[a-záéíóúüñï]+", sen_ingles):
                    if w in alleas:
                        yield l, w, onde
        for k, v in x.items():
            yield from doutra_lingua(v, f"{onde}/{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x, 1):
            yield from doutra_lingua(v, f"{onde}/{i}")


def clave(t: str) -> str:
    t = re.sub(r"[\s.!?,;:…]+$", "", t.strip().lower())
    return re.sub(r"\s+", " ", t)


def ingles(t: str) -> list[str]:
    return [clave(x) for x in re.findall(r"“([^”]*)”", t)]


def mirar(contos, semanas, steam) -> list[str]:
    erros: list[str] = []
    novos = [c for c in contos if c.get("ensina")]
    usos = Counter(p.get("lamina") for c in contos for p in c["paginas"])
    vistas: dict[tuple[str, str], str] = {}
    for c in novos:
        cur, t = c["cursoId"], c["id"]
        pmin, pmax, wmin, wmax, emax = MEDIDAS[cur]
        for l, w, onde in doutra_lingua(c):
            erros.append(f"{t}: «{w}» no es de la lengua «{l}» ({onde[1:]})")
        for campo in ("ensina", "sinopse", "titulo"):
            for l in ("gl", "es"):
                if not (c[campo].get(l) or "").strip():
                    erros.append(f"{t}: falta «{campo}» en {l}")
        if not pmin <= len(c["paginas"]) <= pmax:
            erros.append(f"{t}: {len(c['paginas'])} páginas; de {pmin} a {pmax}")
        no_texto: Counter = Counter()
        for p in c["paginas"]:
            pt = f"{t} p{p['numero']}"
            lam = p.get("lamina") or ""
            if usos[lam] != 1:
                erros.append(f"{pt}: el dibujo «{lam}» no es propio de la página")
            if not (LAMINAS / f"{lam}.json").exists():
                erros.append(f"{pt}: no existe el dibujo «{lam}»")
            decl = Counter(clave(w) for w in p.get("palabras") or [])
            if sum(decl.values()) > 2:
                erros.append(f"{pt}: más de dos palabras inglesas")
            for l in ("gl", "es"):
                txt = p["texto"][l]
                n = len(re.findall(r"[^\W\d_]+", txt))
                if not wmin <= n <= wmax:
                    erros.append(f"{pt} {l}: {n} palabras; de {wmin} a {wmax}")
                if set(ingles(txt)) != set(decl):
                    erros.append(f"{pt} {l}: el inglés del texto no es el declarado")
                if m := RECHEO.search(txt):
                    erros.append(f"{pt} {l}: frase de relleno «{m[0]}»")
                for campo in ("preguntaImaxe", "preguntaExplicar"):
                    q = ((p.get(campo) or {}).get(l) or "").strip()
                    if not q:
                        erros.append(f"{pt} {l}: falta {campo}")
                        continue
                    k = (l, re.sub(r"\W+", " ", q.lower()).strip())
                    if k in vistas:
                        erros.append(f"{pt} {l}: pregunta repetida de {vistas[k]}: «{q}»")
                    vistas.setdefault(k, pt)
            no_texto.update(ingles(p["texto"]["es"]))
        if len(no_texto) > emax:
            erros.append(f"{t}: {len(no_texto)} palabras inglesas en el texto; hasta {emax}")
        for w, n in no_texto.items():
            if n < 2:
                erros.append(f"{t}: “{w}” sale una sola vez")
        dic = {p["en"]: p for p in c.get("dicionario", [])}
        for en in [w for p in c["paginas"] for w in p.get("palabras", [])] + \
                [w for m in c.get("misions", []) for w in m["palabras"]]:
            d = dic.get(en) or {}
            x = d.get("tprAction") or {}
            if not (d.get("gl") and d.get("es") and x.get("gl") and x.get("es")):
                erros.append(f"{c['id']}: «{en}» sale sin significado o sin gesto")
        mis = c.get("misions") or []
        if [m["dia"] for m in mis] != [2, 3, 4, 5]:
            erros.append(f"{t}: las misiones no van de martes a viernes")
        nas = Counter(clave(w) for m in mis for w in m["palabras"])
        for w in {w for w, n in nas.items() if n > 1} | (set(nas) & set(no_texto)):
            erros.append(f"{t}: «{w}» está dos veces entre el texto y las misiones")
        for w in semanas.get((cur, c["mesNumero"], c["semanaSugerida"]), set()) - set(nas) - set(no_texto):
            erros.append(f"{t}: «{w}» es de la semana y no tiene sitio en el cuento")
        mes = c["mesNumero"] + 8 if c["mesNumero"] <= 4 else c["mesNumero"] - 4
        for m in mis:
            for l in ("gl", "es"):
                if not (m["proposta"].get(l) or "").strip():
                    erros.append(f"{t}: misión {m['dia']} sin texto en {l}")
            if m["dia"] == 3:
                for l in ("gl", "es"):
                    nome = steam[(cur, mes)][l]
                    if clave(nome) not in m["proposta"][l].lower():
                        erros.append(f"{t}: la misión del miércoles no nombra el STEAM del mes, «{nome}», en {l}")
    return erros


def datos():
    contos = json.loads((C / "cuentos/historias_progresivas.json").read_text(encoding="utf-8"))
    semanas = {}
    for f in glob.glob(str(C / "tpr/curso_*/tpr.*.json")):
        t = json.loads(Path(f).read_text(encoding="utf-8"))
        for s in t["semanas"]:
            semanas[(t["curso"], t["orden"], s["semana"])] = {clave(p["en"]) for p in s["palabras"]}
    # También las nuevas de la lección de esa semana, aunque no sean del banco.
    lec = json.loads((C / "leccions/leccions.json").read_text(encoding="utf-8"))["cursos"]
    for cur, v in lec.items():
        for i, u in enumerate(v["unidades"], 1):
            for l in u["leccions"]:
                semanas.setdefault((cur, i, l["numero"]), set()).update(
                    clave(p["en"]) for p in l["novas"] if p.get("en"))
    steam = {(e["curso"], e["mes"]): e["titulo"] for e in
             json.loads((C / "steam/steam_do_mes.json").read_text(encoding="utf-8"))["experimentos"]}
    return contos, semanas, steam


def autotest(contos, semanas, steam) -> int:
    """Se rompe a propósito un cuento bueno de cada manera: todas saltan."""
    i = next(i for i, c in enumerate(contos) if c.get("ensina"))

    def relleno(c): c["paginas"][0]["texto"]["es"] += " Mira: «pan»."
    def ingles_de_mais(c):
        for l in ("gl", "es"): c["paginas"][0]["texto"][l] += " “Bread” “Milk” “Cheese”"
        c["paginas"][0]["palabras"] = ["Bread", "Milk", "Cheese"]
    def pregunta(c): c["paginas"][1]["preguntaExplicar"] = c["paginas"][0]["preguntaExplicar"]
    def dibuxo(c): c["paginas"][1]["lamina"] = c["paginas"][0]["lamina"]
    def palabra(c): c["misions"][1]["palabras"].pop(0)
    def significado(c): c["dicionario"][-1]["es"] = ""
    def ensina(c): c["ensina"]["gl"] = ""
    def lingua(c): c["paginas"][0]["texto"]["es"] += " Una formiga."
    def lingua_gl(c): c["sinopse"]["gl"] += " Un monstruo."
    mal = 0
    for rompe in (lingua, lingua_gl, relleno, ingles_de_mais, pregunta, dibuxo, palabra, significado, ensina):
        cs = copy.deepcopy(contos)
        rompe(cs[i])
        if not mirar(cs, semanas, steam):
            print(f"AUTOTEST: no salta con «{rompe.__name__}»")
            mal += 1
    return mal


def main() -> int:
    d = datos()
    novos = sum(1 for c in d[0] if c.get("ensina"))
    if not novos:
        print("FAIL: no hay ningún cuento rehecho")
        return 1
    if "--autotest" in sys.argv:
        mal = autotest(*d)
        print("AUTOTEST", "FAIL" if mal else "OK")
        return 1 if mal else 0
    erros = mirar(*d)
    print("\n".join(erros) if erros else f"OK: {novos} cuentos rehechos cuentan una historia con una enseñanza")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
