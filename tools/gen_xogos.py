#!/usr/bin/env python3
"""O-20261227-1: los pasos de juego de cada actividad de «Aprender xogando».

Fuente: tools/xogos/<curso>/<mes>.json, {slug: [paso, …]}. Cada paso:

  t  el juego          f  la frase corta [gallego, castellano, inglés]
  l  las palabras inglesas de sus dibujos (las de tools/gen_xogos.py --busca)
  r  toca: cuál responde (0 es la primera)      n  conta: cuántas hay
  c  clasifica: las palabras de los dos cestos  v  a qué cesto va cada una
  figura  traza y une: de tools/gen_figuras.py

    python3 tools/gen_xogos.py --busca moon       # dibujos con esa palabra
    python3 tools/gen_xogos.py --datos curso_2_3 9  # las actividades del mes
    python3 tools/gen_xogos.py --mes curso_2_3 9  # revisa un mes
    python3 tools/gen_xogos.py                    # revisa todo
"""
from __future__ import annotations

import functools
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_laminas_xogos import DEBUXOS  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
FUENTES = RAIZ / "tools" / "xogos"
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
MESES = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]
XOGOS = {"mira", "toca", "conta", "ordena", "parella", "clasifica", "une",
         "traza", "pinta", "rasca", "destapa", "fai"}
# Los que piden pensar la respuesta.
PREGUNTA = {"toca", "conta", "ordena", "parella", "clasifica"}
# Hasta dónde llega cada edad.
# Dibujos que enseñan más de uno: no sirven para contar.
VARIOS = {"giant shoe", "tiny shoe", "stone", "stones", "socks", "footprint", "step", "blocks", "grapes", "feet", "hands",
          "fingers", "boots", "rain boots", "cherry", "bones", "teeth", "leaves", "crayon pot"}

TOPE = {
    "curso_0_2": dict(toca=2, conta=3, ordena=0, parella=0, clasifica=0, une=3, frase=7),
    "curso_2_3": dict(toca=3, conta=4, ordena=3, parella=4, clasifica=4, une=4, frase=8),
    "curso_3_4": dict(toca=3, conta=6, ordena=3, parella=6, clasifica=4, une=7, frase=9),
    "curso_4_5": dict(toca=4, conta=10, ordena=4, parella=6, clasifica=6, une=9, frase=10),
    "curso_5_6": dict(toca=4, conta=12, ordena=4, parella=6, clasifica=6, une=9, frase=11),
}
# El juego propio de cada materia: al menos uno de estos en cada actividad.
PROPIOS = {
    "escritura": {"traza", "pinta"},
    "matematicas": {"conta", "clasifica", "ordena", "traza", "parella"},
    "astronomia": {"une", "rasca", "traza", "destapa"},
    "historia_universal": {"ordena", "clasifica", "parella", "destapa"},
    "cultura_general": {"parella", "clasifica", "destapa", "une"},
    "steam_fenomenos": {"clasifica", "ordena", "rasca", "destapa"},
    "cuerpo_humano": {"parella", "clasifica", "ordena", "conta", "destapa"},
    "lectura_fonologica": {"clasifica", "parella", "destapa", "conta"},
}


def leer(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


@functools.lru_cache(None)
def dibujos() -> dict[str, dict]:
    """Palabra inglesa en minúsculas -> su lámina y lo que quiere decir en
    cada curso. Solo las que tienen lámina, significado y voz."""
    pezas = {k.lower(): v for k, v in leer(
        RAIZ / "assets/content/laminas/palabras_laminas.json")["pezas"].items()}
    out: dict[str, dict] = {}
    for curso in CURSOS:
        for f in sorted((RAIZ / "assets/content/tpr" / curso).glob("*.json")):
            for s in leer(f)["semanas"]:
                for p in s["palabras"]:
                    k = p["en"].lower()
                    if k not in pezas:
                        continue
                    d = out.setdefault(k, {
                        "en": p["en"], "clave": pezas[k]["clave"],
                        "que": pezas[k].get("porque", ""), "sig": {},
                    })
                    d["sig"].setdefault(curso, (p["gl"], p["es"]))
    # Los propios de los juegos; su voz la pide tools/voice_corpus.py.
    for en, (clave, gl, es, _, que) in DEBUXOS.items():
        assert en.lower() not in out, en
        out[en.lower()] = {"en": en, "clave": clave, "que": que, "sig": {c: (gl, es) for c in CURSOS}}
    return out


@functools.lru_cache(None)
def figuras() -> dict:
    return leer(RAIZ / "assets/content/xogos/figuras.json")


@functools.lru_cache(None)
def fuente(curso: str, mes: int) -> dict:
    r = FUENTES / curso / f"{mes}.json"
    return leer(r) if r.exists() else {}


@functools.lru_cache(None)
def con_voz() -> set[str]:
    return {e["text"].lower() for e in leer(RAIZ / "voice-corpus.json")["corpus"] if e["lang"] == "en"}


def lamina(en: str, curso: str, donde: str) -> dict:
    d = dibujos().get(en.lower())
    if d is None or d["en"] not in DEBUXOS and d["en"].lower() not in con_voz():
        raise SystemExit(f"FALLO: {donde}: «{en}» no tiene dibujo con voz")
    gl, es = d["sig"].get(curso) or next(iter(d["sig"].values()))
    return {"clave": d["clave"], "en": d["en"], "gl": gl, "es": es}


def montar(curso: str, mes: int, slug: str, area: str) -> list[dict]:
    donde = f"{curso}/{mes}/{slug}"
    pasos = fuente(curso, mes).get(slug)
    if not pasos:
        return []  # Lo echa en falta la revisión, no el generador.
    tope = TOPE[curso]

    def exige(ok: bool, que: str) -> None:
        if not ok:
            raise SystemExit(f"FALLO: {donde}: {que}")

    out = []
    for i, p in enumerate(pasos, 1):
        t, f, l = p.get("t"), p.get("f"), p.get("l", [])
        d = f"paso {i} ({t})"
        exige(t in XOGOS, f"{d}: juego desconocido")
        exige(isinstance(f, list) and len(f) == 3 and all(isinstance(x, str) and x.strip() for x in f),
              f"{d}: la frase va en [gallego, castellano, inglés]")
        exige(len(f[2].split()) <= tope["frase"], f"{d}: «{f[2]}» pasa de {tope['frase']} palabras")
        exige(all(len(x) <= 64 for x in f), f"{d}: frase de más de 64 letras")
        exige(not re.search(r"\b(repite|repetid|repetide|traduce|traducid|traducide)\b", " ".join(f[:2]).lower()),
              f"{d}: al niño no se le pide repetir ni traducir")
        ls = [lamina(x, curso, f"{donde} {d}") for x in l]
        if t != "parella":
            exige(len({x["clave"] for x in ls}) == len(ls), f"{d}: dibujos repetidos")
        s = {"tipo": t, "frase": dict(zip(("gl", "es", "en"), (x.strip() for x in f))), "laminas": ls}
        if t == "toca":
            exige(2 <= len(ls) <= tope["toca"], f"{d}: de 2 a {tope['toca']} dibujos")
            exige(p.get("r") in range(len(ls)), f"{d}: falta r")
            s["resposta"] = p["r"]
        elif t == "conta":
            exige(len(ls) == 1 and 1 <= p.get("n", 0) <= tope["conta"], f"{d}: un dibujo y n hasta {tope['conta']}")
            exige(ls[0]["en"].lower() not in VARIOS, f"{d}: el dibujo de «{ls[0]['en']}» ya enseña varios")
            s["numero"] = p["n"]
        elif t == "ordena":
            exige(3 <= len(ls) <= tope["ordena"], f"{d}: de 3 a {tope['ordena']} dibujos, en orden")
        elif t == "parella":
            exige(len(ls) in (4, 6) and len(ls) <= tope["parella"], f"{d}: 4 o 6 dibujos, de dos en dos")
            exige(len({x["clave"] for x in ls[::2]}) == len(ls) // 2 == len({x["clave"] for x in ls[1::2]}),
                  f"{d}: hay dos parejas iguales")
        elif t == "clasifica":
            c = [lamina(x, curso, f"{donde} {d}") for x in p.get("c", [])]
            exige(len(c) == 2 and c[0]["clave"] != c[1]["clave"], f"{d}: dos cestos distintos")
            exige(3 <= len(ls) <= tope["clasifica"], f"{d}: de 3 a {tope['clasifica']} dibujos")
            exige(len(p.get("v", [])) == len(ls) and set(p["v"]) == {0, 1}, f"{d}: v dice el cesto de cada uno, y los dos se usan")
            exige(not {x["clave"] for x in ls} & {x["clave"] for x in c}, f"{d}: un dibujo está también de cesto")
            s["cestos"], s["cesto"] = c, p["v"]
        elif t == "une":
            u = figuras()["unir"].get(p.get("figura"))
            exige(u is not None and len(ls) == 1, f"{d}: una figura de unir y un dibujo")
            exige(len(u["puntos"]) <= tope["une"], f"{d}: esa figura tiene más de {tope['une']} puntos")
            s["figura"] = p["figura"]
        elif t == "traza":
            exige(p.get("figura") in figuras()["trazos"] and len(ls) in (0, 1, 2), f"{d}: una figura de trazar y hasta dos dibujos")
            exige(CURSOS.index(curso) >= 2 or not re.fullmatch(r"[A-ZÑ0-9]", p["figura"]), f"{d}: sin letras ni cifras antes de los 3 años")
            s["figura"] = p["figura"]
        elif t == "destapa":
            exige(1 <= len(ls) <= 4, f"{d}: de 1 a 4 dibujos")
        elif t in ("rasca", "fai"):
            exige(len(ls) == 1, f"{d}: un dibujo")
        elif t == "pinta":
            exige(len(ls) <= 1, f"{d}: uno o ningún dibujo")
        else:
            exige(1 <= len(ls) <= 3, f"{d}: de 1 a 3 dibujos")
        out.append(s)
    tipos = [s["tipo"] for s in out]
    exige(4 <= len(out) <= 7, f"son {len(out)} pasos, y van de 4 a 7")
    exige(tipos[-1] == "fai" and tipos.count("fai") == 1, "acaba con «fai», y solo uno")
    exige(bool(out[0]["laminas"]), "el primer paso lleva dibujo")
    exige(sum(t in PREGUNTA for t in tipos) >= (1 if curso == "curso_0_2" else 2),
          "faltan preguntas que se contesten tocando")
    exige("toca" in tipos, "falta una pregunta con tarjetas (toca)")
    exige(bool(PROPIOS[area] & set(tipos)), f"falta un juego de su materia: {', '.join(sorted(PROPIOS[area]))}")
    exige(len(set(tipos)) >= 4, "al menos cuatro juegos distintos")
    ens = [s["frase"]["en"] for s in out]
    exige(len(set(ens)) == len(ens), "frases repetidas")
    return out


def revisar(curso: str, mes: int) -> int:
    fonte = leer(RAIZ / "tools/actividades" / curso / f"{mes}.json")
    for a in fonte:
        if not montar(curso, mes, a["slug"], a["area"]):
            raise SystemExit(f"FALLO: {curso}/{mes}/{a['slug']} no tiene juego en tools/xogos/")
    sobran = set(fuente(curso, mes)) - {a["slug"] for a in fonte}
    if sobran:
        raise SystemExit(f"FALLO: {curso}/{mes}: no hay actividad para {', '.join(sorted(sobran))}")
    return len(fonte)


def main() -> int:
    args = sys.argv[1:]
    if args[:1] == ["--busca"]:
        for b in args[1:]:
            for k, d in sorted(dibujos().items()):
                if re.search(rf"\b{re.escape(b.lower())}", k) or any(
                        re.search(rf"\b{re.escape(b.lower())}", x.lower()) for v in d["sig"].values() for x in v):
                    gl, es = next(iter(d["sig"].values()))
                    print(f"{d['en']} | {gl} | {es} | {d['que'][:110]}")
        return 0
    if args[:1] == ["--datos"]:
        for a in leer(RAIZ / "tools/actividades" / args[1] / f"{args[2]}.json"):
            print(f"\n{a['slug']} · {a['area']} · palabras: {', '.join(a['palabras'])}\n  {' / '.join(a['titulo'])}"
                  f"\n  Hace: {a['accion'][1]}\n  Por qué: {a['porque'][1]}\n  Para: {'; '.join(m[1] for m in a['materiales'])}")
        return 0
    if args[:1] == ["--mes"]:
        print(f"OK: {args[1]}/{args[2]}, {revisar(args[1], int(args[2]))} juegos.")
        return 0
    n = sum(revisar(c, m) for c in CURSOS for m in MESES)
    print(f"OK: {n} actividades con su juego.")
    return 0 if n == 400 else 1


if __name__ == "__main__":
    raise SystemExit(main())
