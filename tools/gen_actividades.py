#!/usr/bin/env python3
"""O-20261226-3: monta assets/content/actividades/ desde tools/actividades/.

Cada fuente, tools/actividades/<curso>/<mes>.json, es una lista de ocho
actividades con solo lo que se escribe a mano; el curso, el mes, el nivel, el
id, el STEAM del mes y los ids de las palabras salen de aquí. Los textos van
como [gallego, castellano, inglés].

    python3 tools/gen_actividades.py                  # escribe los catálogos
    python3 tools/gen_actividades.py --check          # falla si no están al día
    python3 tools/gen_actividades.py --mes curso_2_3 9  # revisa un solo mes
    python3 tools/gen_actividades.py --datos curso_2_3 9  # plan, STEAM y palabras
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import gen_xogos

RAIZ = Path(__file__).resolve().parent.parent
FUENTES = RAIZ / "tools" / "actividades"
SALIDA = RAIZ / "assets" / "content" / "actividades"
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
MESES = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]
LENGUAS = ("gl", "es", "en")


def leer(ruta: Path):
    return json.loads(ruta.read_text(encoding="utf-8"))


def palabras_del_mes(curso: str, mes: int) -> dict[int, dict[str, dict]]:
    for f in (RAIZ / "assets/content/tpr" / curso).glob("*.json"):
        d = leer(f)
        if d["mesCalendario"] == mes:
            return {s["semana"]: {p["en"].lower(): p for p in s["palabras"]}
                    for s in d["semanas"]}
    raise SystemExit(f"FALLO: no hay palabras de {curso}, mes {mes}")


def steam_del_mes(curso: str, mes: int) -> dict:
    for e in leer(RAIZ / "assets/content/steam/steam_do_mes.json")["experimentos"]:
        if e["curso"] == curso and e["mes"] == mes:
            return e
    raise SystemExit(f"FALLO: no hay STEAM de {curso}, mes {mes}")


def plan_del_mes(curso: str, mes: int) -> list[tuple[int, str, str]]:
    c = m = None
    out = []
    for l in (RAIZ / "docs/PLAN_400_ACTIVIDADES.md").read_text(encoding="utf-8").splitlines():
        if l.startswith("## "):
            c = l[3:]
        elif l.startswith("### "):
            m = int(l[4:])
        elif l.startswith("- ") and (c, m) == (curso, mes):
            s, a, x = re.match(r"- (\d) (\w+) · (.+)", l).groups()
            out.append((int(s), a, x))
    return out


def tri(v, donde: str) -> dict[str, str]:
    if not (isinstance(v, list) and len(v) == 3 and all(isinstance(x, str) and x.strip() for x in v)):
        raise SystemExit(f"FALLO: {donde} no lleva [gallego, castellano, inglés]")
    return dict(zip(LENGUAS, (x.strip() for x in v)))


def montar(curso: str, mes: int) -> list[dict]:
    ruta = FUENTES / curso / f"{mes}.json"
    # Las que Frank aprobó van tal cual: si el mes aún no está escrito, salen
    # solas; si está, tienen que estar en él sin una letra cambiada.
    aprobadas = [x["actividad"] for x in leer(FUENTES / "aprobadas.json")
                 if (x["curso"], x["mes"]) == (curso, mes)]
    if not ruta.exists() and not aprobadas:
        return []
    pal, steam = palabras_del_mes(curso, mes), steam_del_mes(curso, mes)
    fuente = leer(ruta) if ruta.exists() else aprobadas
    for a in aprobadas:
        if a not in fuente:
            raise SystemExit(f"FALLO: {curso}/{mes} cambia «{a['slug']}», que Frank aprobó tal cual")
    plan = sorted((s, a) for s, a, _ in plan_del_mes(curso, mes))
    if ruta.exists() and sorted((a["semana"], a["area"]) for a in fuente) != plan:
        raise SystemExit(f"FALLO: {curso}/{mes} no sigue las semanas y áreas de docs/PLAN_400_ACTIVIDADES.md")
    nivel = CURSOS.index(curso) + 1
    out = []
    for a in fuente:
        d = f"{curso}/{mes}/{a['slug']}"
        ids = []
        for en in a["palabras"]:
            p = pal[a["semana"]].get(en.lower())
            if p is None:
                raise SystemExit(f"FALLO: {d}: «{en}» no es de la semana {a['semana']}")
            ids.append(p["id"])
        act = {
            "id": f"{a['area']}.{nivel}.{mes}.{a['semana']}.{a['slug']}",
            "area": a["area"], "nivel_evolutivo": nivel,
            "edad": curso.replace("curso_", "").replace("_", "-"),
            "mes": mes, "semana": a["semana"], "steam_mes": steam["id"],
            "franja_sugerida": a["franja"], "modalidad": a["modalidad"],
            "duracion_segundos": a["segundos"], "palabras": ids,
            "titulo": tri(a["titulo"], f"{d} titulo"),
            "materiales_cotidianos": [tri(m, f"{d} materiales") for m in a["materiales"]],
            "seguridad": tri(a["seguridad"], f"{d} seguridad"),
            "guion_adulto": tri(a["guion"], f"{d} guion"),
            "accion_nino": tri(a["accion"], f"{d} accion"),
            "por_que_pasa": tri(a["porque"], f"{d} porque"),
            "variacion_repeticion_dia": {
                "franja": a["var"]["franja"], "modalidad": a["var"]["modalidad"],
                **tri(a["var"]["t"], f"{d} var"),
            },
        }
        if "edad_meses" in a:
            act["edad_meses"] = a["edad_meses"]
        # O-20261227-1: lo que se juega en la pantalla, de tools/xogos/.
        act["xogo"] = gen_xogos.montar(curso, mes, a["slug"], a["area"])
        out.append(act)
    return sorted(out, key=lambda x: x["semana"])


# El dibujo que mejor cuenta la actividad, cuando el primero ya está cogido.
PORTADA = {("curso_5_6", "astronomia", 2): "Upside-down"}


def portadas(curso: str, acts: list[dict]) -> None:
    """El dibujo de cada tarjeta: el primero del juego que no lleve ya otra
    actividad del mismo mes ni de la misma materia."""
    usadas: set[tuple] = set()

    def debuxos(a: dict) -> list[dict]:
        ls = []
        for p in a["xogo"]:
            l = p.get("laminas", [])
            ls += [l[p["resposta"]]] if p["tipo"] == "toca" else l
        fixo = PORTADA.get((curso, a["area"], a["mes"]))
        return [l for l in ls if fixo in (None, l["en"])]

    # Las que tienen menos dibujos eligen antes.
    for a in sorted(acts, key=lambda a: len({l["clave"] for l in debuxos(a)})):
        sitios = lambda l: {("m", a["mes"], l["clave"]), ("a", a["area"], l["clave"])}
        libre = [l for l in debuxos(a) if not sitios(l) & usadas]
        if not libre:
            raise SystemExit(f"FALLO: {curso} {a['id']}: sin dibujo propio para su tarjeta")
        a["portada"] = {k: libre[0][k] for k in ("clave", "en", "gl", "es")}
        usadas |= sitios(libre[0])


def main() -> int:
    args = sys.argv[1:]
    if args[:1] == ["--datos"]:
        curso, mes = args[1], int(args[2])
        s = steam_del_mes(curso, mes)
        print(f"STEAM {s['id']} · {s['titulo']['es']} · {s['asombro']['es']}")
        pal = palabras_del_mes(curso, mes)
        for sem, area, idea in plan_del_mes(curso, mes):
            print(f"\nSemana {sem} · {area} · {idea}")
        for sem, ps in pal.items():
            print(f"\nPalabras de la semana {sem}: " + ", ".join(p["en"] for p in ps.values()))
        return 0
    if args[:1] == ["--mes"]:
        n = len(montar(args[1], int(args[2])))
        print(f"OK: {args[1]}/{args[2]}, {n} actividades." if n == 8 else f"FALLO: {n} actividades")
        return 0 if n == 8 else 1
    mal = 0
    for curso in CURSOS:
        acts = [a for m in MESES for a in montar(curso, m)]
        portadas(curso, acts)
        txt = json.dumps({"version": 1, "actividades": acts}, ensure_ascii=False, indent=1) + "\n"
        destino = SALIDA / f"actividades_{curso}.json"
        if "--check" in args:
            if not destino.exists() or destino.read_text(encoding="utf-8") != txt:
                print(f"FALLO: {destino.relative_to(RAIZ)} no está al día"); mal = 1
        else:
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(txt, encoding="utf-8")
            print(f"{destino.relative_to(RAIZ)}: {len(acts)}")
    if "--check" in args and not mal:
        print("OK: los catálogos de actividades salen de tools/actividades/.")
    return mal


if __name__ == "__main__":
    raise SystemExit(main())
