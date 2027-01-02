"""Preguntas de lunes a jueves de 2 a 6 años, escritas una a una (O-20261222-1).

Cada edad tiene su fichero tools/escenas/dias_<curso>.txt:

    # 5_6.decembro.s4
    hang ornaments | lugar | new year | c | en | es | gl

palabra | tipo de conexión | otra palabra de la escena | t (tocar: responde la
palabra), b (tocar: responde la otra, la conectada) o c (con el cuerpo) | y la pregunta en inglés, castellano y gallego. La pregunta
tiene dos partes: una frase que une las dos palabras y, al final, lo que se
pide. La primera parte es la conexión que la app enseña con la palabra.

    python3 tools/escenas/dias.py --faltan curso_5_6 [mes]   # lo que queda por escribir
    python3 tools/escenas/dias.py --revisa curso_5_6         # errores de lo escrito
"""
from __future__ import annotations

import functools
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
TIPOS = {"accion", "partes", "lugar", "contiene", "sensacion", "sonido", "color",
         "contrario", "tipo", "necesita", "protege", "come", "con"}
# Palabras de enlace del inglés: no son vocabulario de ninguna lista.
ENLACE = set("""a an the and or but so because if when then than as too also not no yes
i you he she it we they me him her us them my your his its our their this that these those
is are am was were be been do does did has have had can could will would let's let us
in on at to of for from with by up down out off into over under near next behind after before
what who where why how which one ones two three here there now all some any every each more
very just only again together still always never please oh wow look touch show find point
it's we're you're i'm that's don't can't isn't goes go going get gets make makes made
like likes want wants need needs see hear feel feels way lúa about around through until while
someone something everyone friend friends other another own first last
ding dong shh brrr splash boom plop bzzz woof meow moo quack tick tock whoosh pop crunch
click clack ring ha mmm yum ouch atishoo toot choo woo hooray""".split())


def fichero(curso: str) -> Path:
    return RAIZ / "tools/escenas" / f"dias_{curso}.txt"


@functools.lru_cache(maxsize=None)
def escritas(curso: str) -> dict[str, dict[str, dict]]:
    f, out, esc = fichero(curso), {}, None
    if not f.exists():
        return out
    for n, l in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        l = l.strip()
        if not l:
            continue
        if l.startswith("#"):
            esc = l[1:].strip()
            out.setdefault(esc, {})
            continue
        p = [x.strip() for x in l.split("|")]
        if len(p) != 7:
            raise SystemExit(f"{f.name}:{n}: hacen falta 7 campos y hay {len(p)}")
        out[esc][p[0]] = dict(zip(("tipo", "con", "modo", "en", "es", "gl"), p[1:]))
    return out


# Las preguntas del núcleo de la semana (la cadena) que salían de un molde: su
# castellano no une nada, solo dice «Toca: palabra».
MOLDE_ES = re.compile(r"(?:^|[ ¡])[Tt]oca: |^Pareja: |van juntos\.")


def es_molde(q: dict) -> bool:
    return q.get("tipo") == "toca" and bool(MOLDE_ES.search(q["es"]))


@functools.lru_cache(maxsize=None)
def nucleo(curso: str) -> dict[str, tuple]:
    """tools/escenas/nucleo_<curso>.txt: igual que dias_<curso>.txt, pero una
    palabra puede tener dos líneas, cada una con otra palabra distinta."""
    f, out, esc = RAIZ / "tools/escenas" / f"nucleo_{curso}.txt", {}, None
    if not f.exists():
        return out
    for n, l in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        l = l.strip()
        if not l:
            continue
        if l.startswith("#"):
            esc = l[1:].strip()
            out.setdefault(esc, [])
            continue
        p = [x.strip() for x in l.split("|")]
        if len(p) != 7:
            raise SystemExit(f"{f.name}:{n}: hacen falta 7 campos y hay {len(p)}")
        out[esc].append((p[0], dict(zip(("tipo", "con", "modo", "en", "es", "gl"), p[1:]))))
    return out


def frase(t: str) -> str:
    """La parte que une las dos palabras: todo menos la última frase."""
    partes = re.findall(r"[^.!?…]+[.!?…]+", t)
    return "".join(partes[:-1]).strip() if len(partes) > 1 else ""


def _json(curso: str) -> dict:
    return json.loads((RAIZ / f"assets/content/escenas/escenas_{curso}.json").read_text(encoding="utf-8"))


def _semanas(curso: str) -> dict[str, dict]:
    out = {}
    for f in sorted((RAIZ / "assets/content/tpr" / curso).glob("tpr.*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for s in d["semanas"]:
            for w in s["palabras"]:
                out[w["en"].lower().strip(" !?.,")] = w
    return out


def _raiz(x: str) -> set[str]:
    r = {x}
    for fin in ("'s", "s", "es", "ed", "d", "ing", "er", "ly"):
        if x.endswith(fin) and len(x) - len(fin) > 1:
            b = x[:-len(fin)]
            r |= {b, b + "e"}
            if len(b) > 2 and b[-1] == b[-2]:
                r.add(b[:-1])
    if x.endswith(("ies", "ied")):
        r.add(x[:-3] + "y")
    return r


@functools.lru_cache(maxsize=None)
def vocabulario(curso: str) -> frozenset[str]:
    v = set()
    for c in CURSOS[:CURSOS.index(curso) + 1]:
        for k in _semanas(c):
            v |= set(re.findall(r"[a-z']+", k))
    return frozenset(v)


def fuera_de_edad(curso: str, en: str) -> list[str]:
    v = vocabulario(curso) | ENLACE
    irregulares = json.loads((RAIZ / "tools/escenas/irregulares.json").read_text(encoding="utf-8"))
    return [x for x in re.findall(r"[a-zú']+", en.lower())
            if not (_raiz(x) | {irregulares.get(x, x)}) & v]


def faltan(curso: str, mes: str | None) -> None:
    lista = _semanas(curso)
    hechas = escritas(curso)
    for e in _json(curso)["escenas"]:
        if mes and f".{mes}." not in e["id"]:
            continue
        quedan = [k for d in e["dias"] for q in d["cadena"] for k in q["palabras"][:1]
                  if k not in hechas.get(e["id"], {})]
        if not quedan:
            continue
        print(f"\n# {e['id']} · {e['tema']['es']} · STEAM {e['steam']['titulo']['es']}")
        print("escena:", ", ".join([e["centro"], *e["satelites"], *e["repasa"]]))
        for k in quedan:
            w = lista.get(k, {})
            pal = e["palabras"][k]
            print(f"{k} [{w.get('category', '')}{'' if pal.get('lamina') else ', sin lámina'}] "
                  f"{pal['significado']['es']} / {pal['significado']['gl']}")


def faltan_nucleo(curso: str, mes: str | None) -> None:
    """Cada pregunta de molde de la cadena que aún no tiene su línea."""
    for e in _json(curso)["escenas"]:
        if mes and f".{mes}." not in e["id"]:
            continue
        hechas = [k for k, _ in nucleo(curso).get(e["id"], [])]
        quedan = []
        for q in e["cadena"]:
            if not es_molde(q):
                continue
            if q["respuesta"] in hechas:
                hechas.remove(q["respuesta"])
            else:
                quedan.append(q)
        if not quedan:
            continue
        print(f"\n# {e['id']} · {e['tema']['es']} · STEAM {e['steam']['titulo']['es']}")
        print("escena:", ", ".join([e["centro"], *e["satelites"], *e["repasa"]]))
        for q in quedan:
            pal = e["palabras"][q["respuesta"]]
            print(f"{q['respuesta']} · {pal['significado']['es']} / {pal['significado']['gl']}")


def revisa(curso: str, de_nucleo: bool = False) -> list[str]:
    from gen_escenas import nombra
    fallos, vistas = [], {}
    esc = {e["id"]: e for e in _json(curso)["escenas"]}
    fuente = nucleo(curso) if de_nucleo else {i: list(qs.items()) for i, qs in escritas(curso).items()}
    for i, qs in (escritas(curso) if de_nucleo else {}).items():
        vistas.update({q["en"].lower(): f"{i} · {k} (dias)" for k, q in qs.items()})
    for i, qs in fuente.items():
        if i not in esc:
            fallos.append(f"{i}: no existe esa escena")
            continue
        pal = esc[i]["palabras"]
        pares = [frozenset((k, q["con"])) for k, q in qs]
        for k, q in qs:
            donde = f"{i} · {k}"
            k = k.removesuffix(" +")  # «palabra +»: su otra pregunta, la del otro sentido
            if k not in pal or q["con"] not in pal or k == q["con"]:
                fallos.append(f"{donde}: «{k}» y «{q['con']}» tienen que ser dos palabras de la escena")
                continue
            if de_nucleo and [x[0] for x in qs].count(k) > 1 and pares.count(frozenset((k, q["con"]))) > 1:
                fallos.append(f"{donde}: sus dos preguntas la unen a la misma palabra")
            if q["tipo"] not in TIPOS:
                fallos.append(f"{donde}: tipo «{q['tipo']}»")
            if q["tipo"] == "con" and q["con"] == esc[i]["centro"]:
                fallos.append(f"{donde}: «con» el centro no es una conexión")
            for x in (k, q["con"]):
                if not nombra(x, q["en"]):
                    fallos.append(f"{donde}: la frase no dice «{x}»: {q['en']}")
            tocada = {"t": k, "b": q["con"]}.get(q["modo"])
            if q["modo"] not in ("t", "b", "c") or (tocada and not pal[tocada].get("lamina")):
                fallos.append(f"{donde}: modo «{q['modo']}» (sin lámina va con c)")
            for l in ("en", "es", "gl"):
                if not frase(q[l]):
                    fallos.append(f"{donde}: en {l} falta la frase que une o la pregunta")
            if re.search(r"\b(say|repeat|di|repite|repetid)\b", " ".join((q["en"].lower(), q["es"].lower()))) \
                    and "say" not in k:
                fallos.append(f"{donde}: no se pide decir ni repetir")
            f = fuera_de_edad(curso, q["en"])
            if f:
                fallos.append(f"{donde}: palabras de fuera de la edad: {', '.join(f)}")
            if q["en"].lower() in vistas:
                fallos.append(f"{donde}: repetida de {vistas[q['en'].lower()]}")
            vistas[q["en"].lower()] = donde
    return fallos


if __name__ == "__main__":
    sys.path.insert(0, str(RAIZ / "tools"))
    if sys.argv[1] == "--faltan-nucleo":
        faltan_nucleo(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    elif sys.argv[1] == "--revisa-nucleo":
        fs = revisa(sys.argv[2], True)
        print("\n".join(fs[:80]))
        print(f"{len(fs)} errores en {sum(map(len, nucleo(sys.argv[2]).values()))} preguntas del núcleo")
        sys.exit(1 if fs else 0)
    elif sys.argv[1] == "--faltan":
        faltan(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        fs = revisa(sys.argv[2])
        print("\n".join(fs[:80]))
        print(f"{len(fs)} errores en {sum(map(len, escritas(sys.argv[2]).values()))} preguntas")
        sys.exit(1 if fs else 0)
