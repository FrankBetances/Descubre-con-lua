#!/usr/bin/env python3
"""Escenas conectadas (O-20261216-2): de tools/escenas/curso_*.py al JSON que
lee la app, assets/content/escenas/escenas_<curso>.json.

  python3 tools/gen_escenas.py          # escribe los JSON
  python3 tools/gen_escenas.py --check  # falla si un JSON no está al día

Cada palabra de una escena se resuelve contra el catálogo de
assets/content/tpr/ (id, lámina y significado gl/es). Las tres láminas de
cada pregunta de tocar salen de la propia escena: la respuesta y dos
palabras vecinas, siempre las mismas para que el JSON sea estable.
Las palabras centro y satélite de cada escena colocan su palabra en esa
edad y esa semana (lo aplica tools/generar_clasificacion_tpr.py)."""
from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
from escenas.distraen import debuxo, mapa, parejas, peticion  # noqa: E402
from xestos import cada_un_co_seu, norma, xestos_validos  # noqa: E402
TPR_DIR = RAIZ / "assets" / "content" / "tpr"
SAIDA = RAIZ / "assets" / "content" / "escenas"
LAMINAS = RAIZ / "assets" / "brand" / "laminas"
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
MES_ID = {9: "setembro", 10: "outubro", 11: "novembro", 12: "decembro", 1: "xaneiro",
          2: "febreiro", 3: "marzo", 4: "abril", 5: "maio", 6: "xuno"}
MESES_ORDEN = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]


def clave(en: str) -> str:
    return en.lower().strip(" !?.,")


def catalogo():
    """clave -> lista de entradas (curso, id, lámina, gl, es), y temas por semana."""
    laminas = {p.stem for p in LAMINAS.glob("*")}
    modelo = json.loads((TPR_DIR / "modelo.json").read_text(encoding="utf-8"))
    entradas: dict[str, list[dict]] = {}
    temas: dict[tuple[str, int, int], dict] = {}
    for c in modelo["cursos"]:
        for ruta in c["meses"]:
            mes = json.loads((RAIZ / ruta).read_text(encoding="utf-8"))
            for s in mes["semanas"]:
                temas[(c["id"], mes["mesCalendario"], s["semana"])] = s["tema"]
                for w in s["palabras"]:
                    entradas.setdefault(clave(w["en"]), []).append({
                        "curso": c["id"], "id": w["id"], "en": w["en"],
                        "lamina": w.get("lamina") if w.get("lamina") in laminas else None,
                        "gl": w["gl"], "es": w["es"],
                    })
    return entradas, temas


def principal(entradas: list[dict]) -> dict:
    """La entrada que representa a la palabra: con lámina y de la edad menor;
    a igualdad, el id menor. Es la que una escena coloca."""
    return sorted(entradas, key=lambda e: (e["lamina"] is None, CURSOS.index(e["curso"]), e["id"]))[0]


def cargar_escenas() -> dict[str, list[dict]]:
    out = {}
    for curso in CURSOS:
        try:
            mod = importlib.import_module(f"escenas.{curso}")
        except ModuleNotFoundError:
            continue
        out[curso] = [_cabe_en_la_sesion(e) for e in mod.ESCENAS]
    return out


# La sesión diaria de casa dura cinco minutos y en ellos caben, como mucho, el
# centro y siete satélites nuevos. Los satélites que sobran no se pierden: pasan
# a repaso de la escena, en el mismo orden, y la cadena los sigue preguntando.
MAX_SATELITES = 7


def _cabe_en_la_sesion(esc: dict) -> dict:
    sats = list(dict.fromkeys(s for s in esc["satelites"] if s != esc["centro"]))
    if len(sats) <= MAX_SATELITES and len(sats) == len(esc["satelites"]):
        return esc
    resto = [s for s in sats[MAX_SATELITES:]]
    esc = dict(esc)
    esc["satelites"] = sats[:MAX_SATELITES]
    esc["repasa"] = list(dict.fromkeys([*resto, *esc.get("repasa", [])]))
    return esc


IRREGULARES = {"foot": ["feet"], "leaf": ["leaves"], "mouse": ["mice"],
               "child": ["children"], "tooth": ["teeth"], "fish": ["fish"],
               "sheep": ["sheep"], "knife": ["knives"], "wolf": ["wolves"],
               "catch": ["caught"], "eat": ["ate"], "swim": ["swam", "swims"],
               "go": ["goes", "went"], "fall": ["falls", "fell"]}


def nombra(k: str, en: str) -> bool:
    """La frase inglesa dice la palabra `k` (también en plural o conjugada).
    Una lámina que la frase no nombra no se enseña (O-20261216-2)."""
    texto = " " + " ".join(re.findall(r"[a-z]+", en.lower().replace("'s", ""))) + " "
    k = " ".join(re.findall(r"[a-z]+", k.lower().replace("'s", "")))
    formas = {k, k + "s", k + "es", k + "ing", k + "ed", k + "d"}
    if k.endswith("y"):
        formas |= {k[:-1] + "ies", k[:-1] + "ied"}
    if k.endswith("e"):
        formas |= {k[:-1] + "ing"}
    # dig, digging; swim, swimming: consonante doblada tras vocal breve.
    if re.fullmatch(r"[^aeiou ]*[aeiou][bdgmnprt]", k):
        formas |= {k + k[-1] + "ing", k + k[-1] + "ed"}
    formas |= set(IRREGULARES.get(k, []))
    return any(f" {f} " in texto for f in formas)


RUTINAS = (
    ("bano", "No baño", "En el baño", "mentres botas a auga", "mientras echas el agua"),
    ("comida", "Na comida", "En la comida", "ao sentar á mesa", "al sentar a la mesa"),
    ("coche", "No coche", "En el coche", "mirando pola fiestra na cadeira", "mirando por la ventana en la silla"),
    ("vestirse", "Ao vestirse", "Al vestirse", "mentres pomos a roupa", "mientras ponemos la ropa"),
    ("durmir", "Antes de durmir", "Antes de dormir", "con voz suave antes do conto", "con voz suave antes del cuento"),
    ("parque", "No parque", "En el parque", "ao aire libre co seu xesto", "al aire libre con su gesto"),
)


def capas_da_escena(tema: dict, propias: list[str], repasa: list[str], cadena: list[dict], palabra) -> dict:
    """Núcleo, más y apoyo de la semana desde la escena (O-20261217-2). Cada
    rutina de casa dice una pregunta distinta de la cadena, así que todo lo que
    la familia hace en el día vuelve a las mismas palabras conectadas."""
    def pz(k: str) -> dict:
        w = palabra(k)
        q = {"en": w["en"], "gl": w["significado"]["gl"], "es": w["significado"]["es"]}
        if w["lamina"]:
            q["lamina"] = w["lamina"]
        return q

    def lista(ks: list[str], y: str) -> str:
        n = [palabra(k)["en"] for k in ks]
        return n[0] if len(n) == 1 else ", ".join(n[:-1]) + y + n[-1]

    def rutinas(frases: list[dict], tag_gl: str, tag_es: str) -> dict:
        out = {}
        for i, (rk, lgl, les, agl, aes) in enumerate(RUTINAS):
            f = frases[i % len(frases)]
            out[rk] = {
                "gl": f"{lgl} (escena «{tema['gl']}» · {tag_gl}): \"{f['en']}\", {agl}.",
                "es": f"{les} (escena «{tema['es']}» · {tag_es}): \"{f['en']}\", {aes}.",
                "en": f["en"],
                "xesto": {"gl": f["gl"], "es": f["es"]},
            }
        return out

    centro, sat = propias[0], propias[1:]
    cuerpo = [p for p in cadena if p["tipo"] != "toca"] + [p for p in cadena if p["tipo"] == "toca"]
    primeira = cadena[0]
    ultima = cadena[-1]
    c = palabra(centro)
    dito_centro = {"en": c["en"], "gl": c["significado"]["gl"], "es": c["significado"]["es"]}
    return {
        "nucleo": {
            "gl": f"Escena «{tema['gl']}»: todo xira arredor de «{c['en']}» ({lista(sat, ' e ')}). Pregúntalle: «{primeira['en']}»",
            "es": f"Escena «{tema['es']}»: todo gira alrededor de «{c['en']}» ({lista(sat, ' y ')}). Pregúntale: «{primeira['en']}»",
            "en": primeira["en"],
            "pezas": [pz(k) for k in propias],
            "rutinas": rutinas(cuerpo, "núcleo", "núcleo"),
        },
        "mais": {
            "gl": f"Escena «{tema['gl']}», para quen xa as di: une as de hoxe coas que volven ({lista(repasa, ' e ')}). Pregúntalle: «{ultima['en']}»",
            "es": f"Escena «{tema['es']}», para quien ya las dice: une las de hoy con las que vuelven ({lista(repasa, ' y ')}). Pregúntale: «{ultima['en']}»",
            "en": ultima["en"],
            "pezas": [pz(k) for k in [*repasa, *sat[-2:]]],
            "rutinas": rutinas(list(reversed(cadena)), "máis", "más"),
        },
        "apoio": {
            "gl": f"Escena «{tema['gl']}», para quen empeza: só «{c['en']}», coa lámina, tocándoa xuntos.",
            "es": f"Escena «{tema['es']}», para quien empieza: solo «{c['en']}», con la lámina, tocándola juntos.",
            "en": c["en"],
            "pezas": [pz(centro), *([pz(sat[0])] if sat else [])],
            "rutinas": rutinas([dito_centro], "apoio", "apoyo"),
        },
    }


# O-20261217-3: las seis fases del diálogo de Lúa, en orden.
FASES = ("ancla", "nombre", "cualidad", "accion", "porque", "casa")


def dialogo_de(curso: str) -> dict:
    try:
        return importlib.import_module(f"escenas.dialogo_{curso}").DIALOGO
    except ModuleNotFoundError:
        return {}


def dialogo_escrito() -> dict[tuple[str, int], list[str]]:
    """tools/escenas/dialogo_escrito.txt: escena y paso, y sus seis textos."""
    if not _ESCRITO:
        for l in (RAIZ / "tools/escenas/dialogo_escrito.txt").read_text(encoding="utf-8").splitlines():
            if l.strip() and not l.startswith("#"):
                p = [x.strip() for x in l.split("|")]
                if len(p) != 7:
                    raise SystemExit(f"dialogo_escrito.txt: hacen falta 7 campos: {l}")
                e, n = p[0].split()
                _ESCRITO[(e, int(n))] = p[1:]
    return _ESCRITO


_ESCRITO: dict[tuple[str, int], list[str]] = {}


def solo_de_su_edad(esc: dict, entradas) -> dict:
    """Orden de Frank (20/12/2026): «Las únicas palabras permitidas son las que
    corresponden por edad». Solo llega a la app lo que está en las listas de su
    edad (o de una edad menor, como repaso): un satélite, una conexión, un
    repaso o una pregunta con una palabra de fuera se queda en la fuente, sin
    salir. Las listas ya solo llevan palabras de su edad (archivo de lo sacado:
    tools/curriculo/archivo_palabras_fuera_de_edad.json)."""
    ok = lambda k: clave(k) in entradas
    fuera = {clave(k) for k in [*esc["satelites"], *esc.get("repasa", [])] if not ok(k)}
    for c in esc["conexiones"]:
        fuera |= {clave(k) for k in c.split(">")[::2] if not ok(k)}
    for (_t, resp, extra, *_r) in esc["cadena"]:
        fuera |= {clave(k) for k in ([resp] if resp else []) + list(extra) if not ok(k)}
    if not fuera:
        return esc
    esc = dict(esc)
    esc["satelites"] = [k for k in esc["satelites"] if ok(k)]
    esc["repasa"] = [k for k in esc.get("repasa", []) if ok(k)]
    esc["conexiones"] = [c for c in esc["conexiones"] if all(ok(k) for k in c.split(">")[::2])]
    esc["cadena"] = [p for p in esc["cadena"]
                     if (p[1] is None or ok(p[1])) and all(ok(k) for k in p[2])
                     and not any(nombra(k, p[3]) for k in fuera)]
    return esc


def semana_oficial(curso: str, mes: int, semana: int) -> list[str]:
    """Las palabras de la lista de esa semana (ya solo de su edad), en orden."""
    for f in sorted((TPR_DIR / curso).glob("tpr.*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d["mesCalendario"] == mes:
            for s in d["semanas"]:
                if s["semana"] == semana:
                    return [clave(w["en"]) for w in s["palabras"]]
    return []


def semana_tpr(curso: str, mes: int, semana: int) -> list[dict]:
    """Las palabras de la lista TPR de esa semana, enteras y en su orden."""
    for f in sorted((TPR_DIR / curso).glob("tpr.*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d["mesCalendario"] == mes:
            for s in d["semanas"]:
                if s["semana"] == semana:
                    return list(s["palabras"])
    return []


# R-3569 (21/12/2026): en 2 a 6 años las palabras de la semana entran TODAS en
# su escena. Para no romper la sesión de cinco minutos se reparten de lunes a
# jueves igual que la lista TPR (WeeklyTprScheduler.scheduleWeek): cada día la
# escena suma las palabras de ese día, cada una con su conexión con la escena
# y su pregunta, escritas una a una en tools/escenas/dias_<curso>.txt. La que
# falte sale de un molde y la para tools/check_escenas_sin_plantilla.py.
DIAS_CON_NOVAS = 4


def dias_da_escena(curso: str, esc: dict, propias: list[str], conexiones: list[dict],
                   cadena: list[dict], palabra) -> list[dict]:
    lista = semana_tpr(curso, esc["mes"], esc["semana"])
    total = len(lista)
    conectadas = {k for c in conexiones for k in (c["de"], c["a"])}
    preguntadas = {k for p in cadena for k in p["palabras"]}
    centro = esc["centro"]
    from escenas.dias import escritas, frase
    escrito = escritas(curso).get(esc["_id"], {})
    dias = []
    for i in range(DIAS_CON_NOVAS):
        trozo = lista[(i * total) // DIAS_CON_NOVAS:((i + 1) * total) // DIAS_CON_NOVAS]
        ks = list(dict.fromkeys(clave(w["en"]) for w in trozo))
        conex, preg = [], []
        for n, w in enumerate(trozo):
            k = clave(w["en"])
            cat = w.get("category", "")
            a_mano = escrito.get(k) if k not in preguntadas else None
            # «palabra +»: otra pregunta con el cuerpo para una palabra con dos
            # sentidos, aunque ya se pregunte en la escena (bottom: fondo y culete).
            otra = escrito.get(f"{k} +")
            if otra:
                preg.append({"tipo": "cuerpo", **{l: otra[l] for l in ("en", "es", "gl")}, "palabras": [k, otra["con"]]})
            if a_mano:
                conex.append({"de": k, "tipo": a_mano["tipo"], "a": a_mano["con"],
                              "es": frase(a_mano["es"]), "gl": frase(a_mano["gl"])})
                conectadas.add(k)
                q = {l: a_mano[l] for l in ("en", "es", "gl")}
                q["tipo"] = "cuerpo" if a_mano["modo"] == "c" else "toca"
                q["palabras"] = [k, a_mano["con"]]
                if q["tipo"] == "toca":
                    # Responde la palabra (t) o la conectada (b). La otra de la
                    # frase nunca va de lámina: confundiría.
                    buena = a_mano["con"] if a_mano["modo"] == "b" else k
                    vecinas = [o for o in dict.fromkeys([*ks, *propias])
                               if o not in (k, a_mano["con"]) and palabra(o)["lamina"]]
                    rot = n % max(1, len(vecinas))
                    ops = [buena] + (vecinas[rot:] + vecinas[:rot])[:2]
                    giro = n % 3
                    q["respuesta"], q["opciones"] = buena, ops[giro:] + ops[:giro]
                _USADAS.add(q["en"].lower())
                preguntadas.add(k)
                preg.append({kk: q[kk] for kk in ("tipo", "en", "es", "gl", "palabras", "respuesta", "opciones") if kk in q})
                continue
            if k not in conectadas:
                ancla = centro if k != centro else (propias[1] if len(propias) > 1 else centro)
                if cat == "verb":
                    conex.append({"de": ancla, "tipo": "accion", "a": k})
                elif cat == "adjective":
                    conex.append({"de": ancla, "tipo": "sensacion", "a": k})
                else:
                    conex.append({"de": k, "tipo": "con", "a": ancla})
                conectadas.add(k)
            if k in preguntadas:
                continue
            x = w["en"].strip(" !?.,")
            gesto = w.get("tprAction") or {}
            pal = palabra(k)
            sig = pal["significado"]
            # D3 (check_sin_repetir): ninguna pregunta pide decir ni repetir; un
            # verbo «say …» se trata como frase que Lúa dice y la criatura vive.
            if cat == "verb" and not re.match(r"say\b", x.lower()):
                opciones_en = [f"Can you {x.lower()}? Show me!",
                               f"Let's {x.lower()} together! Can you {x.lower()}?"]
                en = next((o for o in opciones_en if o.lower() not in _USADAS), opciones_en[0])
                q = {"tipo": "cuerpo", "en": en,
                     "es": f"¿Sabes {sig['es'].lower()}? Enséñamelo con el cuerpo: {gesto.get('es', '').rstrip('.').lower()}.",
                     "gl": f"Sabes {sig['gl'].lower()}? Amósamo co corpo: {gesto.get('gl', '').rstrip('.').lower()}."}
            elif cat in ("phrase", "complex", "verb") or not pal["lamina"]:
                dicha = w["en"].strip() if w["en"].strip()[-1:] in "!?." else w["en"].strip() + "!"
                opciones_en = [f"Listen to Lúa: {dicha}", f"Listen once more: {dicha}"]
                en = next((o for o in opciones_en if o.lower() not in _USADAS), opciones_en[0])
                q = {"tipo": "cuerpo", "en": en,
                     "es": f"Escucha a Lúa: «{sig['es']}». {gesto.get('es', '').rstrip('.')}.",
                     "gl": f"Escoita a Lúa: «{sig['gl']}». {gesto.get('gl', '').rstrip('.')}."}
            else:
                en = _toca_en("Where", w["en"])
                es_ = f"Busca y toca: {sig['es'].lower()}."
                gl_ = f"Busca e toca: {sig['gl'].lower()}."
                if en.lower() in _USADAS:
                    for otra in [o for o in [centro, *propias, *ks] if o != k]:
                        nueva = next((v for v in _variantes_toca(k, otra, palabra)
                                      if v[0].lower() not in _USADAS), None)
                        if nueva:
                            en, es_, gl_ = nueva
                            break
                vecinas = list(dict.fromkeys(o for o in [*ks, *propias]
                                             if o != k and palabra(o)["lamina"]))
                rot = n % max(1, len(vecinas))
                vecinas = vecinas[rot:] + vecinas[:rot]
                ops = [k] + vecinas[:2]
                giro = n % 3
                q = {"tipo": "toca", "en": en, "es": es_, "gl": gl_,
                     "respuesta": k, "opciones": ops[giro:] + ops[:giro]}
            q["palabras"] = [k]
            _USADAS.add(q["en"].lower())
            preguntadas.add(k)
            preg.append({kk: q[kk] for kk in ("tipo", "en", "es", "gl", "palabras", "respuesta", "opciones") if kk in q})
        dias.append({"dia": i + 1, "palabras": ks, "conexiones": conex, "cadena": preg})
    return dias


_CATEGORIAS: dict[str, str] | None = None


def _toca_en(modo: str, en: str) -> str:
    """La pregunta de tocar, en inglés correcto según el tipo de palabra
    (tarea 5): «Where is the tree? Touch the tree.» solo con sustantivos."""
    global _CATEGORIAS
    from escenas.corregir_toca import categorias, nueva
    if _CATEGORIAS is None:
        _CATEGORIAS = categorias()
    x = en.lower()
    otra = nueva(x, _CATEGORIAS.get(clave(en), "?"))
    if otra is not None:
        return otra if modo == "Where" else otra.replace("Look!", "Remember?", 1)
    pre = "Remember the" if modo == "Remember" else "Where is the"
    return f"{pre} {x}? Touch the {x}."


def completar(esc: dict, curso: str, entradas, palabra, anteriores: list[str]) -> dict:
    """Al dejar solo palabras de su edad, una escena puede quedarse corta. Se
    completa con palabras de su propia semana (luego de semanas anteriores):
    al menos 4 satélites, 6 preguntas y una pregunta que repasa algo de fuera
    de la escena."""
    esc = dict(esc)
    con_lamina = lambda k: k in entradas and palabra(k)["lamina"]
    usadas = {esc["centro"], *esc["satelites"]}
    orden = [(m, w) for m in MESES_ORDEN for w in range(1, 5)]
    i = orden.index((esc["mes"], esc["semana"])) if (esc["mes"], esc["semana"]) in orden else 0
    candidatas = []
    for (m, w) in [orden[i], *reversed(orden[:i])]:
        candidatas += [k for k in semana_oficial(curso, m, w)
                       if k not in usadas and k not in candidatas and con_lamina(k)]
    sats = list(esc["satelites"])
    while len(sats) < 4 and candidatas:
        sats.append(candidatas.pop(0))
    esc["satelites"] = sats
    cadena = list(esc["cadena"])
    preguntadas = {k for p in cadena for k in ([p[1]] if p[1] else []) + list(p[2]) if nombra(k, p[3])}
    propias = {esc["centro"], *sats}
    if not any(k not in propias for k in preguntadas):
        rep = next((k for k in [*esc["repasa"], *reversed(anteriores)] if con_lamina(k) and k not in propias), None)
        if rep:
            if rep not in esc["repasa"]:
                esc["repasa"] = [*esc["repasa"], rep]
            w = palabra(rep)
            cadena.insert(0, ("toca", rep, [], _toca_en("Remember", w["en"]),
                              f"¿Te acuerdas? Toca: {w['significado']['es'].lower()}.",
                              f"Lémbraste? Toca: {w['significado']['gl'].lower()}."))
    for k in [esc["centro"], *sats]:
        if len(cadena) >= 6:
            break
        if not con_lamina(k):
            continue
        w = palabra(k)
        cadena.append(("toca", k, [], _toca_en("Where", w["en"]),
                       f"¿Dónde está? Toca: {w['significado']['es'].lower()}.",
                       f"Onde está? Toca: {w['significado']['gl'].lower()}."))
    esc["cadena"] = cadena
    return esc


# La sesión de casa la cierra un temporizador a los 300 s: saludo 20, palabra
# nueva 34, cuatro preguntas de escenas anteriores 40, cuento y despedida 75
# (lib/features/rutinas/views/micro_capsule_session_screen.dart). Quedan 131 s:
# 13 preguntas de 10 s. Más preguntas dejarían sin cuento ni premio.
MAX_CADENA = 13


def _toca_forma(en: str) -> str:
    """«the tree» con un sustantivo; «tall» o «sit down» sin artículo."""
    global _CATEGORIAS
    from escenas.corregir_toca import NOMINAL, categorias
    if _CATEGORIAS is None:
        _CATEGORIAS = categorias()
    x = en.lower()
    cat = _CATEGORIAS.get(clave(en), "noun")
    return f"the {x}" if cat == "noun" or x in NOMINAL else x


def asociar(esc: dict, palabra) -> dict:
    """Tarea 6: sustantivo con verbo y con adjetivo, con su frase
    (tools/escenas/asociar.py). Cada asociación es una conexión y una
    pregunta de tocar la palabra que se asocia."""
    from escenas.asociar import asociaciones
    lista = asociaciones().get(esc["_id"], [])
    if not lista:
        return esc
    esc = dict(esc)
    conex = list(esc["conexiones"])
    cadena = list(esc["cadena"])
    # Las asociaciones que no caben en los 13 de la sesión (guardando sitio
    # para las palabras que aún no salen en ninguna pregunta) van juntas en la
    # última pregunta de asociación, que nombra todas sus palabras.
    propias = [esc["centro"], *[x for x in esc["satelites"] if x != esc["centro"]]]
    dichas = {x for t in cadena for x in ([t[1]] if t[1] else []) + list(t[2]) if nombra(x, t[3])}
    sin = sum(1 for x in propias if x not in dichas and palabra(x)["lamina"]
              and x not in {it[0] for it in lista} | {it[2] for it in lista})
    libres = max(1, MAX_CADENA - len(cadena) - sin)
    for i, (n, tipo, w, frase) in enumerate(lista):
        for k in (n, w):
            if not palabra(k)["lamina"]:
                raise SystemExit(f"{esc['_id']}: {k} no tiene lámina (tools/escenas/asociar.py)")
            if not nombra(k, frase):
                raise SystemExit(f"{esc['_id']}: la frase «{frase}» no nombra {k}")
        if not any({c.split(">")[0], c.split(">")[2]} == {n, w} for c in conex):
            conex.append(f"{n}>{tipo}>{w}")
        wn, ww = palabra(n), palabra(w)
        en = f"{frase} Touch {_toca_forma(ww['en'])}."
        es = (f"{wn['significado']['es'].capitalize()}: {ww['significado']['es'].lower()}. "
              f"Toca: {ww['significado']['es'].lower()}.")
        gl = (f"{wn['significado']['gl'].capitalize()}: {ww['significado']['gl'].lower()}. "
              f"Toca: {ww['significado']['gl'].lower()}.")
        if i >= libres:
            t = cadena.pop()
            cadena.append(("toca", w, [*t[2], t[1], n], f"{t[3].rsplit(' Touch ', 1)[0]} {en}",
                           f"{t[4].rsplit(' Toca:', 1)[0]} {es}", f"{t[5].rsplit(' Toca:', 1)[0]} {gl}"))
        else:
            cadena.append(("toca", w, [n], en, es, gl))
    esc["conexiones"] = conex
    esc["cadena"] = cadena
    return esc


def reforzar(esc: dict, palabra) -> dict:
    """Tarea 5 (conexiones significativas obligatorias, más preguntas y más
    repeticiones): cada palabra de la escena queda unida al menos a otra, y
    cada una con lámina sale al menos en dos preguntas. La segunda pregunta
    nace de su conexión: «Leaf and tree go together. Touch the leaf.»"""
    esc = dict(esc)
    propias = [esc["centro"], *[s for s in esc["satelites"] if s != esc["centro"]]]
    conex = list(esc["conexiones"])
    unidas = {x for c in conex for x in (c.split(">")[0], c.split(">")[2])}
    for k in propias:
        if k in unidas:
            continue
        otra = esc["centro"] if k != esc["centro"] else propias[1]
        conex.append(f"{otra}>con>{k}")
        unidas |= {k, otra}
    esc["conexiones"] = conex
    cadena = list(esc["cadena"])

    def trabaja(t) -> set[str]:
        return {x for x in ([t[1]] if t[1] else []) + list(t[2]) if nombra(x, t[3])}

    veces = {k: sum(1 for t in cadena if k in trabaja(t)) for k in propias}
    # Primero las que no salen en ninguna pregunta, luego las que salen en una.
    orden = sorted((k for k in propias if veces[k] < 2 and palabra(k)["lamina"]),
                   key=lambda k: veces[k])
    for k in orden:
        if len(cadena) >= MAX_CADENA:
            break
        pares = [c.split(">") for c in conex if k in (c.split(">")[0], c.split(">")[2])]
        if not pares:
            continue
        de, _, a = pares[0]
        otra = a if de == k else de
        wk, wo = palabra(k), palabra(otra)
        en = f"{wk['en'].capitalize()} and {wo['en'].lower()} go together. Touch {_toca_forma(wk['en'])}."
        es = (f"{wk['significado']['es'].capitalize()} y {wo['significado']['es'].lower()} van juntos. "
              f"Toca: {wk['significado']['es'].lower()}.")
        gl = (f"{wk['significado']['gl'].capitalize()} e {wo['significado']['gl'].lower()} van xuntos. "
              f"Toca: {wk['significado']['gl'].lower()}.")
        cadena.append(("toca", k, [otra], en, es, gl))
        veces[k] += 1
    esc["cadena"] = cadena
    return esc


_USADAS: set[str] = set()
def nucleo_escrito(curso: str, esc: dict, propias: list[str], conexiones: list[dict],
                   cadena: list[dict], palabra) -> None:
    """Cambia cada pregunta de molde de la cadena por la suya, escrita a mano en
    tools/escenas/nucleo_<curso>.txt, y le da a la conexión su frase."""
    from escenas.dias import es_molde, frase, nucleo
    lineas = list(nucleo(curso).get(esc["_id"], []))
    for n, q in enumerate(cadena):
        if not es_molde(q):
            continue
        k = q["respuesta"]
        i = next((i for i, (p, _) in enumerate(lineas) if p == k), None)
        if i is None:
            continue
        m = lineas.pop(i)[1]
        nueva = {"tipo": "cuerpo" if m["modo"] == "c" else "toca",
                 **{l: m[l] for l in ("en", "es", "gl")}, "palabras": [k, m["con"]]}
        if nueva["tipo"] == "toca":
            vecinas = [o for o in dict.fromkeys([*propias, *esc["repasa"]])
                       if o not in (k, m["con"]) and palabra(o)["lamina"]]
            rot = n % max(1, len(vecinas))
            buena = m["con"] if m["modo"] == "b" else k
            ops = [buena] + (vecinas[rot:] + vecinas[:rot])[:2]
            nueva["respuesta"], nueva["opciones"] = buena, ops[n % 3:] + ops[:n % 3]
        cadena[n] = nueva
        _USADAS.add(nueva["en"].lower())
        dicho = {"tipo": m["tipo"], "es": frase(m["es"]), "gl": frase(m["gl"])}
        c = next((c for c in conexiones if {c["de"], c["a"]} == {k, m["con"]}), None)
        if c is None:
            # La que solo decía «va con el centro» deja su sitio a la de verdad.
            c = next((c for c in conexiones if c["tipo"] == "con" and "es" not in c
                      and {c["de"], c["a"]} == {k, esc["centro"]}), None)
            if c is None:
                conexiones.append(c := {})
            c.update({"de": k, "tipo": m["tipo"], "a": m["con"]})
        c.update(dicho)


# O-20261216-2: la frase de cada conexión de 0 a 6 años que no la trae de
# nucleo_escrito ni de dias, escrita a mano en conexiones_escritas.txt.
CONEXIONES_ESCRITAS = RAIZ / "tools" / "escenas" / "conexiones_escritas.txt"
SENTIDOS = Path(__file__).resolve().parent / "escenas" / "sentidos.txt"
_SENTIDOS_USADOS: set[tuple[str, str]] = set()
_CONEXIONES: dict[tuple[str, str, str], tuple[str, str]] = {}
_CONEXIONES_USADAS: set[tuple[str, str, str]] = set()
_CONEXIONES_SIN_FRASE: set[tuple[str, str, str]] = set()


def conexiones_escritas() -> dict[tuple[str, str, str], tuple[str, str]]:
    if not _CONEXIONES:
        for l in CONEXIONES_ESCRITAS.read_text(encoding="utf-8").splitlines():
            if l.strip() and not l.startswith("#"):
                p = [x.strip() for x in l.split("|")]
                # Un sexto campo, la escena: allí la palabra tiene otro sentido.
                if len(p) not in (5, 6) or not all(p):
                    raise SystemExit(f"conexiones_escritas.txt: hacen falta 5 o 6 campos: {l}")
                k = (*p[:3], *p[5:])
                if k in _CONEXIONES:
                    raise SystemExit(f"conexiones_escritas.txt: repetida: {l}")
                _CONEXIONES[k] = (p[3], p[4])
    return _CONEXIONES


def escribir_conexiones(conexiones: list[dict], escena: str) -> None:
    """Solo añade es y gl a las que siguen sin frase: no mueve ninguna."""
    for c in conexiones:
        if "es" in c:
            continue
        k = (c["de"], c["tipo"], c["a"])
        if (*k, escena) in conexiones_escritas():
            k = (*k, escena)
        frases = conexiones_escritas().get(k)
        if frases is None:
            _CONEXIONES_SIN_FRASE.add(k)
            continue
        c["es"], c["gl"] = frases
        _CONEXIONES_USADAS.add(k)


_USADAS_DIALOGO: set[str] = set()
NUEVA_PALABRA = "New word! What do we say?"


def _cap(t: str) -> str:
    return t[:1].upper() + t[1:]


def _variantes_toca(k: str, otra: str, palabra) -> list[tuple[str, str, str]]:
    """Otras maneras de pedir que se toque `k` junto a `otra` (tarea 7)."""
    wk, wo = palabra(k), palabra(otra)
    fk, fo = _toca_forma(wk["en"]), _toca_forma(wo["en"])
    sk, so = ({x: w["significado"][x].lower() for x in ("es", "gl")} for w in (wk, wo))
    return [
        (f"{_cap(wk['en'].lower())} and {wo['en'].lower()} go together. Touch {fk}.",
         f"Pareja: {sk['es']} y {so['es']}. Toca: {sk['es']}.",
         f"Parella: {sk['gl']} e {so['gl']}. Toca: {sk['gl']}."),
        (f"Look at {fo}. Now touch {fk}.",
         f"Mira: {so['es']}. Ahora toca: {sk['es']}.",
         f"Mira: {so['gl']}. Agora toca: {sk['gl']}."),
        (f"First {fo}, then {fk}. Touch {fk}.",
         f"Primero {so['es']}, luego {sk['es']}. Toca: {sk['es']}.",
         f"Primeiro {so['gl']}, despois {sk['gl']}. Toca: {sk['gl']}."),
        (f"Can you find {fk} near {fo}? Touch {fk}.",
         f"Mira: {so['es']}. Busca al lado y toca: {sk['es']}.",
         f"Mira: {so['gl']}. Busca ao lado e toca: {sk['gl']}."),
    ]


def _pregunta_conexion(w: str, c: dict, palabra) -> list[tuple[str, str, str]]:
    """Preguntas del diálogo de Lúa cuya respuesta es `w`, sacadas de una
    conexión de la escena (tarea 7: en vez de «New word! What do we say?»)."""
    de, tipo, a = c["de"], c["tipo"], c["a"]
    o = a if de == w else de
    wo = palabra(o)
    fo = _toca_forma(wo["en"])
    so = {x: wo["significado"][x].lower() for x in ("es", "gl")}
    out = []
    if tipo == "accion" and w == a:
        out.append((f"What do we do with {fo}?", f"Mira: {so['es']}. ¿Qué hacemos?", f"Mira: {so['gl']}. Que facemos?"))
    elif tipo == "accion":
        out.append((f"What can we {wo['en'].lower()}?", f"Acción: {so['es']}. ¿Con qué?", f"Acción: {so['gl']}. Con que?"))
    elif tipo == "partes" and w == a:
        out.append((f"What does {fo} have?", f"Mira: {so['es']}. ¿Qué tiene?", f"Mira: {so['gl']}. Que ten?"))
    elif tipo == "partes":
        out.append((f"What has {fo}?", f"Mira: {so['es']}. ¿De quién es?", f"Mira: {so['gl']}. De quen é?"))
    elif tipo == "lugar" and w == de:
        out.append((f"What is in {fo}?", f"Mira: {so['es']}. ¿Qué hay ahí?", f"Mira: {so['gl']}. Que hai aí?"))
    elif tipo == "lugar":
        out.append((f"Where is {fo}?", f"Mira: {so['es']}. ¿Dónde está?", f"Mira: {so['gl']}. Onde está?"))
    elif tipo == "necesita" and w == a:
        out.append((f"What does {fo} need?", f"Mira: {so['es']}. ¿Qué necesita?", f"Mira: {so['gl']}. Que necesita?"))
    elif tipo == "color" and w == a:
        out.append((f"What colour is {fo}?", f"Mira: {so['es']}. ¿De qué color es?", f"Mira: {so['gl']}. De que cor é?"))
    elif tipo == "contrario":
        out.append((f"What is the opposite of {wo['en'].lower()}?", f"¿Qué es lo contrario de {so['es']}?",
                    f"Que é o contrario de {so['gl']}?"))
    out.append((f"{_cap(wo['en'].lower())} goes with...?", f"{_cap(so['es'])} va con...", f"{_cap(so['gl'])} vai con..."))
    out.append((f"Look at {fo}. What goes with it?", f"Mira: {so['es']}. ¿Qué va con eso?",
                f"Mira: {so['gl']}. Que vai con iso?"))
    return out


def sentidos() -> dict[tuple[str, str], tuple[str, ...]]:
    """(escena, palabra) → (lámina, gl, es, xesto gl, xesto es): el sentido que
    pide esa escena."""
    out = {}
    for linea in SENTIDOS.read_text(encoding="utf-8").splitlines():
        if not linea.strip() or linea.startswith("#"):
            continue
        campos = [c.strip() for c in linea.split("|")]
        if len(campos) != 7 or not all(campos) or (campos[0], campos[1]) in out:
            raise SystemExit(f"sentidos.txt: línea mal escrita o repetida: {linea}")
        if not any((LAMINAS / f"{campos[2]}.{x}").is_file() for x in ("json", "webp", "png")):
            raise SystemExit(f"sentidos.txt: no existe la lámina {campos[2]}")
        out[(campos[0], campos[1])] = tuple(campos[2:])
    return out


def construir(curso: str, escenas: list[dict], entradas, temas) -> dict:
    propios = sentidos()
    escena = [""]

    def palabra(k: str) -> dict:
        e = principal(entradas[k])
        propio = propios.get((escena[0], k))
        lamina, gl, es = propio[:3] if propio else (e["lamina"], e["gl"], e["es"])
        _SENTIDOS_USADOS.add((escena[0], k))
        return {"clave": k, "id": e["id"], "en": e["en"], "lamina": lamina,
                "significado": {"gl": gl, "es": es},
                **({"xesto": {"gl": propio[3], "es": propio[4]}} if propio else {})}

    steam_mes = {
        (x["curso"], x["mes"]): {"id": x["id"], "fenomeno": x["fenomeno"], "titulo": x["titulo"]}
        for x in json.loads((RAIZ / "assets" / "content" / "steam" / "steam_do_mes.json")
                            .read_text(encoding="utf-8"))["experimentos"]
    }
    out = []
    for esc in sorted(escenas, key=lambda e: (MESES_ORDEN.index(e["mes"]), e["semana"])):
        escena[0] = f"{curso[6:]}.{MES_ID[esc['mes']]}.s{esc['semana']}"
        esc = solo_de_su_edad(esc, entradas)
        if not esc["repasa"] and out:
            # Sin repaso de su edad: vuelve el centro de la semana anterior.
            esc = dict(esc, repasa=[out[-1]["centro"]])
        esc = completar(esc, curso, entradas, palabra, [o["centro"] for o in out])
        esc = asociar(dict(esc, _id=f"{curso[6:]}.{MES_ID[esc['mes']]}.s{esc['semana']}"), palabra)
        esc = reforzar(esc, palabra)
        propias = [esc["centro"], *[s for s in esc["satelites"] if s != esc["centro"]]]
        cadena = []
        for n, (tipo, resp, extra, en, es, gl) in enumerate(esc["cadena"]):
            pals = []
            for k in ([resp] if resp else []) + list(extra):
                if k not in pals and nombra(k, en):
                    pals.append(k)
            preg = {"tipo": tipo, "en": en, "es": es, "gl": gl, "palabras": pals}
            if tipo == "toca":
                vecinas = list(dict.fromkeys(k for k in propias + esc["repasa"] if k != resp and palabra(k)["lamina"]))
                rot = n % max(1, len(vecinas))
                vecinas = vecinas[rot:] + vecinas[:rot]
                opciones = [resp] + vecinas[:2]
                giro = n % 3
                preg["respuesta"] = resp
                preg["opciones"] = opciones[giro:] + opciones[:giro]
            # Tarea 7: nada repetido. Una pregunta de tocar que ya salió en otra
            # escena (de cualquier edad, en orden) se pide de otra manera.
            if tipo == "toca" and preg["en"].lower() in _USADAS:
                conex = [c.split(">") for c in esc["conexiones"]]
                otras = [c[2] if c[0] == resp else c[0] for c in conex if resp in (c[0], c[2])]
                otras += [x for x in propias if x != resp and x not in otras]
                for otra in otras:
                    nueva = next((v for v in _variantes_toca(resp, otra, palabra)
                                  if v[0].lower() not in _USADAS), None)
                    if nueva:
                        preg["en"], preg["es"], preg["gl"] = nueva
                        preg["palabras"] = [x for x in dict.fromkeys([resp, otra]) if nombra(x, nueva[0])]
                        break
            _USADAS.add(preg["en"].lower())
            cadena.append(preg)
        conexiones = [dict(zip(("de", "tipo", "a"), c.split(">"))) for c in esc["conexiones"]]
        nucleo_escrito(curso, esc, propias, conexiones, cadena, palabra)
        dialogo = [
            dict(zip(("fase", "palabra", "en", "r_en", "es", "r_es", "gl", "r_gl"), (FASES[n], *paso)))
            for n, paso in enumerate(dialogo_de(curso).get((esc["mes"], esc["semana"]), []))
        ]
        for n, d in enumerate(dialogo):
            # Escritas a mano: ninguna pregunta del diálogo sale de un molde.
            escrita = dialogo_escrito().get((f"{curso[6:]}.{MES_ID[esc['mes']]}.s{esc['semana']}", n))
            if escrita:
                d.update(zip(("en", "r_en", "es", "r_es", "gl", "r_gl"), escrita))
        for d in dialogo:
            if d["en"] == NUEVA_PALABRA or d["en"].lower() in _USADAS_DIALOGO:
                cs = sorted((c for c in conexiones if d["palabra"] in (c["de"], c["a"])),
                            key=lambda c: c["tipo"] == "con")
                for c in cs:
                    nueva = next((v for v in _pregunta_conexion(d["palabra"], c, palabra)
                                  if v[0].lower() not in _USADAS_DIALOGO), None)
                    if nueva:
                        d["en"], d["es"], d["gl"] = nueva
                        break
            _USADAS_DIALOGO.add(d["en"].lower())
        usadas = sorted({k for p in cadena for k in p["palabras"]} | set(propias) | set(esc["repasa"])
                        | {d["palabra"] for d in dialogo})
        dias = [] if curso == "curso_0_2" else dias_da_escena(curso, esc, propias, conexiones, cadena, palabra)
        # También las dos puntas de cada conexión: la app enseña la lámina y la
        # voz de la otra palabra.
        usadas = sorted(set(usadas) | {k for d in dias for k in d["palabras"]}
                        | {k for d in [{"conexiones": conexiones}, *dias]
                           for c in d["conexiones"] for k in (c["de"], c["a"])})
        # Después de nucleo_escrito (mira «es» no puesto) y del diálogo.
        escribir_conexiones(conexiones, escena[0])
        tema = temas[(curso, esc["mes"], esc["semana"])]
        out.append({
            "id": f"{curso[6:]}.{MES_ID[esc['mes']]}.s{esc['semana']}",
            "mes": esc["mes"], "semana": esc["semana"],
            "tema": tema,
            # R-STEAM: cada escena nombra el STEAM de su mes.
            "steam": steam_mes[(curso, esc["mes"])],
            "centro": esc["centro"], "satelites": [s for s in esc["satelites"] if s != esc["centro"]],
            "conexiones": conexiones,
            "repasa": esc["repasa"],
            "cadena": cadena,
            # O-20261217-3: el diálogo escalonado de Lúa (2 a 6 años).
            **({"dialogo": dialogo} if dialogo else {}),
            # R-3569: todas las palabras de la semana, por día, con su conexión
            # y su pregunta.
            **({"dias": dias} if dias else {}),
            "palabras": {k: palabra(k) for k in usadas},
            # O-20261217-2: el núcleo, la capa de más y la de apoyo de la
            # semana, con sus rutinas de casa, salen de la propia escena, como
            # en 0-2 salen del proyecto: sus palabras y sus preguntas.
            "capas": capas_da_escena(tema, propias, esc["repasa"], cadena, palabra),
        })
    def palabra_de(sid: str, k: str) -> dict:
        antes, escena[0] = escena[0], sid
        p = palabra(k)
        escena[0] = antes
        return p

    so_responde_unha(curso, out, palabra_de)
    return {"version": 1, "curso": curso, "escenas": out}


def so_responde_unha(curso: str, construidas: list[dict], palabra_de) -> None:
    """O-20261224-1: cambia las distractoras que también responderían (las de
    tools/escenas/non_distraen.txt, el mismo dibujo o la que nombra la petición)
    por otras palabras de la escena y, si no hay, de las anteriores de su edad.
    No quita preguntas ni palabras (R-3569)."""
    vetos = mapa(parejas())
    del_escenario = [list(dict.fromkeys([e["centro"], *e["satelites"], *e["repasa"],
                                         *(k for d in e.get("dias", []) for k in d["palabras"])]))
                     for e in construidas]
    for i, e in enumerate(construidas):
        for dia in [{"cadena": e["cadena"], "palabras": []}, *e.get("dias", [])]:
            for n, q in enumerate(dia["cadena"]):
                if q["tipo"] != "toca":
                    continue
                resp, pide = q["respuesta"], peticion(q["en"])

                def lamina(k: str) -> str:
                    return (e["palabras"].get(k) or palabra_de(e["id"], k))["lamina"]

                def vale(k: str, postas: list[str]) -> bool:
                    return (k != resp and k not in postas and bool(lamina(k))
                            and not {None, e["id"]} & vetos.get((resp, k), set())
                            and not nombra(k, pide)
                            and debuxo(lamina(k)) not in {debuxo(lamina(o)) for o in [resp, *postas]})

                boas: list[str] = []
                for k in q["opciones"]:
                    if k != resp and vale(k, boas):
                        boas.append(k)
                if len(boas) == len(q["opciones"]) - 1 == 2:
                    continue
                # Primero las del día y la escena; luego las anteriores, de la
                # más cercana a la más lejana. La primera escena mira adelante.
                fuentes = [list(dict.fromkeys([*dia["palabras"], *del_escenario[i]])),
                           *reversed(del_escenario[:i]), *del_escenario[i + 1:]]
                for fuente in fuentes:
                    candidatas = [k for k in fuente if k not in q["palabras"]]
                    xiro = n % max(1, len(candidatas))
                    for k in candidatas[xiro:] + candidatas[:xiro]:
                        if len(boas) < 2 and vale(k, boas):
                            boas.append(k)
                    if len(boas) == 2:
                        break
                if len(boas) < 2:
                    raise SystemExit(f"{e['id']}: «{q['en']}» se queda sin dos distractoras")
                novas = iter([k for k in boas if k not in q["opciones"]])
                ops, postas = [], set()
                for k in q["opciones"]:
                    if k != resp and (k not in boas or k in postas):
                        k = next(novas)
                    ops.append(k)
                    postas.add(k)
                while len(ops) < 3:
                    ops.append(next(novas))
                q["opciones"] = ops
                for k in ops:
                    if k not in e["palabras"]:
                        e["palabras"][k] = palabra_de(e["id"], k)
        e["palabras"] = {k: e["palabras"][k] for k in sorted(e["palabras"])}


def ubicaciones() -> dict[str, tuple[str, int, int, str]]:
    """clave -> (curso, mes, semana, papel) de la primera escena que la usa como
    centro o satélite, en la edad menor. La usa generar_clasificacion_tpr.py."""
    res: dict[str, tuple[str, int, int, str]] = {}
    for curso, escenas in cargar_escenas().items():
        for esc in sorted(escenas, key=lambda e: (MESES_ORDEN.index(e["mes"]), e["semana"])):
            for k, papel in [(esc["centro"], "centro")] + [(s, "satelite") for s in esc["satelites"]]:
                actual = res.get(k)
                if actual is None or CURSOS.index(curso) < CURSOS.index(actual[0]):
                    res[k] = (curso, esc["mes"], esc["semana"], papel)
    return res


def main() -> int:
    check = "--check" in sys.argv
    entradas, temas = catalogo()
    fallos = []
    construidas: list[dict] = []
    _USADAS.clear()
    _USADAS_DIALOGO.clear()
    _CONEXIONES_USADAS.clear()
    _CONEXIONES_SIN_FRASE.clear()
    _SENTIDOS_USADOS.clear()
    for curso, escenas in cargar_escenas().items():
        # El centro y la lámina de cada paso del diálogo de Lúa tienen que ser de
        # su edad; lo demás de fuera lo quita solo_de_su_edad al construir.
        faltan = sorted({k for e in escenas for k in
                         [e["centro"]]
                         + [d[0] for d in dialogo_de(curso).get((e["mes"], e["semana"]), [])]
                         if k not in entradas})
        if faltan:
            fallos.append(f"{curso}: palabras que no están en el catálogo: {faltan}")
            continue
        hechas = construir(curso, escenas, entradas, temas)
        # F-20261225-7: en las rutinas, la palabra suelta lleva su gesto; las
        # preguntas, lo que dicen. Manda el gesto del sentido de la escena.
        for e in hechas["escenas"]:
            do_sentido = {norma(w["en"]): w["xesto"] for w in e["palabras"].values() if w.get("xesto")}
            for w in e["palabras"].values():
                if not w.get("xesto"):
                    x = xestos_validos(curso, w["en"])
                    if not x:
                        fallos.append(f"{curso}: «{w['en']}» sin gesto: escríbelo en tools/xestos_das_palabras.txt")
                    else:
                        w["xesto"] = dict(x[0])
            for capa in e["capas"].values():
                cada_un_co_seu(capa.get("rutinas"), curso, set())
                for r in (capa.get("rutinas") or {}).values():
                    if norma(r["en"]) in do_sentido:
                        r["xesto"] = dict(do_sentido[norma(r["en"])])
        construidas.append(hechas)
        texto = json.dumps(hechas, ensure_ascii=False, indent=1) + "\n"
        ruta = SAIDA / f"escenas_{curso}.json"
        if check:
            if not ruta.exists() or ruta.read_text(encoding="utf-8") != texto:
                fallos.append(f"{ruta.relative_to(RAIZ)} no está al día: corre python3 tools/gen_escenas.py")
        else:
            SAIDA.mkdir(parents=True, exist_ok=True)
            ruta.write_text(texto, encoding="utf-8")
            print(f"Escrito {ruta.relative_to(RAIZ)}: {len(escenas)} escenas")
    fallos += [f"sin frase en conexiones_escritas.txt: {' | '.join(k)}"
               for k in sorted(_CONEXIONES_SIN_FRASE)]
    fallos += [f"línea de conexiones_escritas.txt que no se usa: {' | '.join(k)}"
               for k in sorted(set(conexiones_escritas()) - _CONEXIONES_USADAS)]
    fallos += [f"línea de sentidos.txt que no se usa: {' | '.join(k)}"
               for k in sorted(set(sentidos()) - _SENTIDOS_USADOS)]
    # El significado de cada pregunta, en el diccionario de la app: con él,
    # dos toques en cualquier botón que diga la frase la dicen en gallego o
    # castellano (lo exige test/core/significados_test.dart).
    sig_ruta = RAIZ / "assets" / "content" / "significados" / "significados.json"
    sig = json.loads(sig_ruta.read_text(encoding="utf-8"))
    nuevo = dict(sig["significados"])
    propias = {escena for escena, _ in sentidos()}
    for hechas in construidas:
        for e in hechas["escenas"]:
            if e["id"] in propias:
                # Cambiar el sentido cambia la traducción de una frase ya apuntada.
                for p in [*e["cadena"], *(q for d in e.get("dias", []) for q in d["cadena"])]:
                    nuevo[p["en"]] = {"gl": p["gl"], "es": p["es"]}
            for p in [*e["cadena"], *(q for d in e.get("dias", []) for q in d["cadena"])]:
                nuevo.setdefault(p["en"], {"gl": p["gl"], "es": p["es"]})
            for d in e.get("dialogo", []):
                nuevo.setdefault(d["en"], {"gl": d["gl"], "es": d["es"]})
                nuevo.setdefault(d["r_en"], {"gl": d["r_gl"], "es": d["r_es"]})
    if nuevo != sig["significados"]:
        if check:
            fallos.append("significados.json no tiene el significado de todas las preguntas: corre python3 tools/gen_escenas.py")
        else:
            sig["significados"] = nuevo
            sig_ruta.write_text(json.dumps(sig, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("Escrito significados.json con las preguntas de las escenas")
    for f in fallos:
        print("FALLO:", f)
    if check and not fallos:
        print("OK: escenas al día")
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
