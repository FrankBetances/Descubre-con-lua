#!/usr/bin/env python3
"""O-20261226-2: las actividades de las franjas del día, completas y seguras.

    python3 tools/check_actividades.py              # 80 por curso (8 áreas)
    python3 tools/check_actividades.py --parcial    # admite catálogos a medias
    python3 tools/check_actividades.py --autotest   # cada regla, en rojo
    python3 tools/check_actividades.py --raiz OTRA_CARPETA
"""

from __future__ import annotations

import copy
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
EDADES = ["0-2", "2-3", "3-4", "4-5", "5-6"]
MESES = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]
AREAS = [
    "steam_fenomenos",
    "cuerpo_humano",
    "astronomia",
    "historia_universal",
    "lectura_fonologica",
    "matematicas",
    "escritura",
    "cultura_general",
]
LINGUAS = ["gl", "es", "en"]
# La sesión entera («libre») no enseña actividades: una actividad puesta ahí no
# la vería nadie.
FRANXAS = ["manana", "comida", "tarde", "bano_noche"]
CANAIS = ["escucha_cuento", "accion_tpr", "observacion_entorno", "mini_reto"]
SEMANAS_DO_MES = [1, 1, 2, 2, 3, 3, 4, 4]
POR_CURSO = len(AREAS) * len(MESES)
TEXTOS = ["titulo", "seguridad", "guion_adulto", "accion_nino", "por_que_pasa"]


def _re(*formas: str) -> re.Pattern:
    return re.compile(r"(?<![\w])(?:" + "|".join(formas) + r")(?![\w])", re.I)


# Comida de riesgo y globos: fuera hasta los niveles 1 a 3.
ALIMENTOS_E_GLOBOS = {
    "globo": _re(r"globos?", r"balloons?"),
    "uva": _re(r"uvas?", r"grapes?"),
    "fruto seco": _re(
        r"fr(?:uto|oito)s? secos?", r"nuez", r"nueces", r"noces", r"noz",
        r"almendras?", r"am[eé]ndoas?", r"cacahuetes?", r"avellanas?",
        r"abel[aá]s?", r"nuts?", r"almonds?", r"peanuts?", r"walnuts?",
        r"hazelnuts?",
    ),
    "palomita": _re(r"palomitas?", r"flocos? de millo", r"popcorn"),
    "salchicha": _re(r"salchichas?", r"sausages?", r"hot ?dogs?"),
    "caramelo": _re(r"caramelos?", r"gominolas?", r"cand(?:y|ies)", r"sweets"),
}

# Niveles 1 y 2: además, piezas pequeñas, tóxicos, calor y punzantes.
RISCOS_0_3 = {
    **ALIMENTOS_E_GLOBOS,
    "moneda": _re(r"monedas?", r"moedas?", r"coins?"),
    "canica": _re(r"canicas?", r"marbles?"),
    "botón": _re(r"bot[oó]n", r"botones", r"bot[oó]ns", r"buttons?"),
    "pila suelta": _re(
        r"pilas? sueltas?", r"pilas? soltas?", r"pilas? de bot[oó]n",
        r"loose batter(?:y|ies)", r"button batter(?:y|ies)",
    ),
    "imán": _re(r"im[aá]n", r"imanes", r"imáns", r"magnets?"),
    "cuenta": _re(r"cuentas", r"contas", r"abalorios?", r"beads?"),
    "garbanzo": _re(r"garbanzos?", r"garavanzos?", r"chickpeas?"),
    "lenteja": _re(r"lentejas?", r"lentellas?", r"lentils?"),
    "alubia": _re(
        r"alubias?", r"jud[ií]as?", r"habas?", r"fabas?", r"feix[oó]n",
        r"feix[oó]ns", r"beans?",
    ),
    "miel": _re(r"miel", r"mel", r"honey"),
    "vela": _re(r"velas?", r"candeas?", r"candles?"),
    "cerilla": _re(r"cerillas?", r"mistos?", r"matchsticks?", r"box of matches"),
    "tijera": _re(r"tijeras?", r"tesoiras?", r"scissors"),
    "aguja": _re(r"agujas?", r"agullas?", r"needles?"),
    "alfiler": _re(r"alfiler(?:es)?", r"alfinetes?", r"(?<!rolling )pins?"),
    "chincheta": _re(r"chinchetas?", r"thumbtacks?", r"drawing pins?"),
    "cordel largo": _re(
        r"cordel(?:es)? largos?", r"cord(?:el|óns?) longos?",
        r"cuerdas? largas?", r"cordas? longas?", r"long (?:string|cord|rope)s?",
    ),
    "bolsa de plástico": _re(r"bolsas? de pl[aá]stico", r"plastic bags?"),
    "lejía": _re(r"lej[ií]a", r"lixivia", r"bleach"),
    "detergente": _re(r"deterxentes?", r"detergentes?", r"detergents?"),
    "agua caliente": _re(
        r"agua(?: muy)? caliente", r"auga(?: moi)? quente", r"(?<!not )hot water",
    ),
}

LUME = _re(
    r"llamas?", r"chamas?", r"lume", r"fuego", r"velas?", r"candeas?",
    r"cerillas?", r"mistos?", r"mecheros?", r"chisqueiros?", r"flames?",
    r"candles?", r"matchsticks?", r"lighters?", r"(?:real |camp)fire",
)
ACENDER = _re(
    r"(?:enciende|encended|prende|prended|acende|acendede) (?:una?|la|a|o|unha)? ?"
    r"(?:vela|candea|cerilla|misto|fuego|lume|hoguera|fogueira)",
    r"light (?:a|the) (?:candle|match|fire)",
)
IMANES_PEQUENOS = _re(
    r"imanes? peque[ñn]os?", r"im[aá]n(?:es|s)? peque(?:no|ño)s?",
    r"imanes? sueltos?", r"imáns? soltos?", r"small magnets?", r"loose magnets?",
)
MIRAR_AO_SOL = re.compile(
    r"\b(?:mir\w+|olla\w*|observ\w+|look\w*|watch\w*|star\w+)\b[^.!?]{0,30}?"
    r"\b(?:al|ao|at|o|el|the) (?:sol|sun)\b",
    re.I,
)
AVISO_SOL = re.compile(
    r"(?:\b(?:nunca|never|non|no|not)\b[^.!?]{0,60}\b(?:sol|sun)\b)"
    r"|(?:\b(?:sol|sun)\b[^.!?]{0,60}\b(?:nunca|never|non se|no se)\b)",
    re.I,
)


# En los niveles 1 y 2, escritura es movimiento, huella y garabato.
LETRAS = _re(
    r"letras?", r"letters?", r"abecedario", r"alfabetos?", r"alphabet",
    r"vocal(?:es)?", r"vogais", r"vogal", r"vowels?", r"consonantes?",
    r"consonants?",
    r"(?:escrib\w+|escrebe\w*) (?:su|tu|o seu|o teu|el|o) (?:nombre|nome)",
    r"writ(?:e|es|ing) (?:your|their|his|her|a|the) name",
)
LETRA_SOLTA = re.compile(r"\b(?:[Ll]a|[Uu]na|[Uu]nha|[Ll]etter) [A-ZÑ]\b")


def frases(texto: str) -> int:
    partes = [p for p in re.split(r"[.!?…]+(?=\s|$|[»\"’)])", texto.strip())]
    partes = [p for p in partes if re.search(r"\w", p)]
    return len(partes)


def acaba_en_punto(texto: str) -> bool:
    return re.search(r"[.!?…][»\"’)]?$", texto.strip()) is not None


def ler(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def palabras_tpr(raiz: Path) -> dict:
    """(curso, mes, semana) -> ids de sus palabras."""
    out: dict = {}
    for curso in CURSOS:
        for f in sorted((raiz / "assets/content/tpr" / curso).glob("tpr.*.json")):
            d = ler(f)
            for s in d["semanas"]:
                out[(curso, d["mesCalendario"], s["semana"])] = {
                    w["id"] for w in s["palabras"]
                }
    return out


def steam(raiz: Path) -> dict:
    d = ler(raiz / "assets/content/steam/steam_do_mes.json")
    return {e["id"]: (e["curso"], e["mes"]) for e in d["experimentos"]}


def cargar(raiz: Path) -> tuple[dict, list[str]]:
    catalogos, fallos = {}, []
    for curso in CURSOS:
        f = raiz / f"assets/content/actividades/actividades_{curso}.json"
        try:
            d = ler(f)
            if d.get("version") != 1 or not isinstance(d.get("actividades"), list):
                fallos.append(f"{f.name}: se espera version 1 y actividades")
                continue
            catalogos[curso] = d["actividades"]
        except (OSError, ValueError) as e:
            fallos.append(f"{f.name}: no se puede leer ({e})")
    return catalogos, fallos


def trilingue(v) -> bool:
    return isinstance(v, dict) and all(
        isinstance(v.get(x), str) and v[x].strip() for x in LINGUAS
    )


def revisar_actividade(a: dict, curso: str, tpr: dict, experimentos: dict) -> list[str]:
    ident = a.get("id", "(sin id)")
    nivel = CURSOS.index(curso) + 1
    out: list[str] = []

    def mal(msg: str) -> None:
        out.append(f"{curso} {ident}: {msg}")

    for campo in TEXTOS:
        if not trilingue(a.get(campo)):
            mal(f"«{campo}» no está completo en gl, es y en")
    materiais = a.get("materiales_cotidianos")
    if not (isinstance(materiais, list) and materiais and all(map(trilingue, materiais))):
        mal("«materiales_cotidianos» vacío o sin las tres lenguas")
        materiais = []
    var = a.get("variacion_repeticion_dia")
    if not trilingue(var):
        mal("«variacion_repeticion_dia» sin las tres lenguas")
    var = var if isinstance(var, dict) else {}
    if a.get("area") not in AREAS:
        mal(f"área no válida: {a.get('area')}")
    if a.get("franja_sugerida") not in FRANXAS:
        mal(f"franja no válida: {a.get('franja_sugerida')}")
    if a.get("modalidad") not in CANAIS:
        mal(f"modalidad no válida: {a.get('modalidad')}")
    if var.get("franja") not in FRANXAS:
        mal(f"franja de la variación no válida: {var.get('franja')}")
    if var.get("modalidad") not in CANAIS:
        mal(f"modalidad de la variación no válida: {var.get('modalidad')}")
    if var.get("franja") == a.get("franja_sugerida"):
        mal("la variación no cambia de franja")
    if var.get("modalidad") == a.get("modalidad"):
        mal("la variación no cambia de modalidad")
    if a.get("nivel_evolutivo") != nivel:
        mal(f"nivel_evolutivo debe ser {nivel}")
    if a.get("edad") != EDADES[nivel - 1]:
        mal(f"edad debe ser {EDADES[nivel - 1]}")
    mes, semana = a.get("mes"), a.get("semana")
    if mes not in MESES or semana not in (1, 2, 3, 4):
        mal(f"mes o semana no válidos: {mes}, {semana}")
    forma = re.escape(f"{a.get('area')}.{nivel}.{mes}.{semana}.") + r"[a-z0-9_]+"
    if not re.fullmatch(forma, str(ident)):
        mal("el id no es area.nivel.mes.semana.slug")
    if experimentos.get(a.get("steam_mes")) != (curso, mes):
        mal(f"steam_mes no es del curso y el mes: {a.get('steam_mes')}")
    ps = a.get("palabras")
    if not (isinstance(ps, list) and 1 <= len(ps) <= 3):
        mal("palabras: de 1 a 3")
        ps = []
    for p in ps:
        if p not in tpr.get((curso, mes, semana), set()):
            mal(f"la palabra {p} no está en ese curso, mes y semana")
    d = a.get("duracion_segundos")
    if not (isinstance(d, int) and 60 <= d <= 90):
        mal(f"duracion_segundos de 60 a 90: {d}")
    if "edad_meses" in a:
        m = a["edad_meses"]
        if not (
            curso == "curso_0_2" and isinstance(m, list) and len(m) == 2
            and all(isinstance(x, int) for x in m) and 0 <= m[0] <= m[1] <= 35
        ):
            mal("edad_meses solo en curso_0_2, como [min, max]")
    porque = a.get("por_que_pasa")
    if trilingue(porque):
        for x in LINGUAS:
            if frases(porque[x]) != 2 or not acaba_en_punto(porque[x]):
                mal(f"por_que_pasa ({x}) debe tener dos frases")

    # ── Seguridad ────────────────────────────────────────────────────────
    cosas = " | ".join(m[x] for m in materiais if trilingue(m) for x in LINGUAS)
    lista = RISCOS_0_3 if nivel <= 2 else ALIMENTOS_E_GLOBOS if nivel == 3 else {}
    for nome, patron in lista.items():
        if m := patron.search(cosas):
            mal(f"material de riesgo en el nivel {nivel}: {nome} («{m.group(0)}»)")
    todos = [a.get(c) for c in TEXTOS if c != "seguridad"] + [var] + materiais
    textos = " | ".join(
        t[x] for t in todos if isinstance(t, dict) for x in LINGUAS if isinstance(t.get(x), str)
    )
    if a.get("area") == "escritura" and nivel <= 2:
        todo = textos + " | " + " | ".join(
            a["seguridad"][x] for x in LINGUAS
        ) if trilingue(a.get("seguridad")) else textos
        if m := LETRAS.search(todo) or LETRA_SOLTA.search(todo):
            mal(f"escritura en el nivel {nivel} nombra letras («{m.group(0)}»)")
    if m := LUME.search(cosas):
        mal(f"llama o fuego entre los materiales («{m.group(0)}»)")
    if m := ACENDER.search(textos):
        mal(f"pide encender fuego («{m.group(0)}»)")
    if m := IMANES_PEQUENOS.search(cosas + " | " + textos):
        mal(f"imanes pequeños sueltos («{m.group(0)}»)")
    if MIRAR_AO_SOL.search(textos):
        seg = a.get("seguridad") if trilingue(a.get("seguridad")) else {}
        for x in LINGUAS:
            if not AVISO_SOL.search(seg.get(x, "")):
                mal(f"habla de mirar al Sol sin aviso en seguridad ({x})")
    return out


def revisar(catalogos: dict, tpr: dict, experimentos: dict, parcial: bool) -> list[str]:
    fallos: list[str] = []
    ids: Counter = Counter()
    guions: dict = {}
    for curso, lista in catalogos.items():
        for a in lista:
            fallos += revisar_actividade(a, curso, tpr, experimentos)
            ids[a.get("id")] += 1
            g = a.get("guion_adulto")
            if isinstance(g, dict):
                for x in LINGUAS:
                    if t := " ".join(str(g.get(x, "")).split()).lower():
                        if t in guions:
                            fallos.append(
                                f"{curso} {a.get('id')}: guion_adulto ({x}) repetido "
                                f"con {guions[t]}"
                            )
                        else:
                            guions[t] = a.get("id")
        if not parcial and len(lista) != POR_CURSO:
            fallos.append(
                f"{curso}: {len(lista)} actividades y deben ser {POR_CURSO}"
            )
        celas = Counter((a.get("area"), a.get("mes")) for a in lista)
        for area in AREAS:
            for mes in MESES:
                n = celas[(area, mes)]
                if n > 1 or (not parcial and n == 0):
                    fallos.append(f"{curso}: {area} del mes {mes} tiene {n}")
        for mes in MESES:
            semanas = Counter(a.get("semana") for a in lista if a.get("mes") == mes)
            esperado = Counter(SEMANAS_DO_MES)
            sobran = semanas - esperado
            faltan = esperado - semanas
            if sobran or (not parcial and faltan):
                fallos.append(
                    f"{curso}: las semanas del mes {mes} deben ser 1,1,2,2,3,3,4,4 y son "
                    f"{sorted(semanas.elements(), key=str)}"
                )
    fallos += [f"id repetido: {i}" for i, n in ids.items() if n > 1]
    return fallos


# ── Autotest ─────────────────────────────────────────────────────────────


def _catalogo_bueno(tpr: dict, experimentos: dict) -> dict:
    """Ochenta actividades válidas por curso, hechas para probar el control."""
    por_clave = {v: k for k, v in experimentos.items()}
    out = {}
    for n, curso in enumerate(CURSOS, 1):
        out[curso] = []
        for mes in MESES:
            for area, semana in zip(AREAS, SEMANAS_DO_MES):
                marca = f"{curso} {mes} {area}"
                tri = lambda t: {x: f"{t} {x}" for x in LINGUAS}
                out[curso].append({
                    "id": f"{area}.{n}.{mes}.{semana}.proba",
                    "area": area,
                    "nivel_evolutivo": n,
                    "edad": EDADES[n - 1],
                    "mes": mes,
                    "semana": semana,
                    "steam_mes": por_clave[(curso, mes)],
                    "franja_sugerida": "manana",
                    "modalidad": "mini_reto",
                    "duracion_segundos": 75,
                    "palabras": [sorted(tpr[(curso, mes, semana)])[0]],
                    "titulo": tri("Titulo"),
                    "materiales_cotidianos": [tri("Caja de cartón")],
                    "seguridad": tri("Sitting together."),
                    "guion_adulto": tri(f"Guion {marca}"),
                    "accion_nino": tri("Toca."),
                    "por_que_pasa": {x: f"Una {x}. Dos {x}." for x in LINGUAS},
                    "variacion_repeticion_dia": {
                        "franja": "tarde",
                        "modalidad": "accion_tpr",
                        **tri("Luego."),
                    },
                })
    return out


def autotest(raiz: Path) -> int:
    tpr, experimentos = palabras_tpr(raiz), steam(raiz)
    bueno = _catalogo_bueno(tpr, experimentos)
    base = revisar(bueno, tpr, experimentos, parcial=False)
    if base:
        print("autotest: el catálogo bueno falla:", *base[:5], sep="\n  ")
        return 1

    def primeira(c, curso="curso_0_2"):
        return c[curso][0]

    def mete(campo, valor, curso="curso_0_2"):
        return lambda c: primeira(c, curso).__setitem__(campo, valor)

    def material(texto, curso="curso_0_2"):
        return mete(
            "materiales_cotidianos",
            [{"gl": "Caixa", "es": texto, "en": "Box"}],
            curso,
        )

    def texto(campo, lingua, valor, curso="curso_0_2"):
        return lambda c: primeira(c, curso)[campo].__setitem__(lingua, valor)

    casos = {
        "faltan actividades": (lambda c: c["curso_0_2"].pop(), "deben ser 80"),
        "área repetida en el mes": (mete("area", "matematicas"), "del mes"),
        "semanas del mes": (mete("semana", 4), "1,1,2,2,3,3,4,4"),
        "lengua vacía": (texto("titulo", "en", " "), "no está completo"),
        "material sin lengua": (
            mete("materiales_cotidianos", [{"gl": "a", "es": "a"}]),
            "sin las tres lenguas",
        ),
        "área no válida": (mete("area", "musica"), "área no válida"),
        "franja no válida": (mete("franja_sugerida", "libre"), "franja no válida"),
        "modalidad no válida": (mete("modalidad", "pantalla"), "modalidad no válida"),
        "id mal formado": (mete("id", "x.1"), "area.nivel.mes.semana.slug"),
        "id repetido": (
            lambda c: c["curso_0_2"][1].__setitem__("id", c["curso_0_2"][0]["id"]),
            "id repetido",
        ),
        "steam de otro mes": (mete("steam_mes", "STEAM-0_2-06"), "steam_mes"),
        "palabra ajena": (mete("palabras", ["no.existe"]), "no está en ese curso"),
        "cuatro palabras": (mete("palabras", ["a", "b", "c", "d"]), "de 1 a 3"),
        "tres frases": (
            texto("por_que_pasa", "es", "Una. Dos. Tres."),
            "dos frases",
        ),
        "variación sin cambiar de franja": (
            lambda c: primeira(c)["variacion_repeticion_dia"].__setitem__("franja", "manana"),
            "no cambia de franja",
        ),
        "variación sin cambiar de modalidad": (
            lambda c: primeira(c)["variacion_repeticion_dia"].__setitem__("modalidad", "mini_reto"),
            "no cambia de modalidad",
        ),
        "guion repetido": (
            lambda c: c["curso_0_2"][1].__setitem__(
                "guion_adulto", dict(c["curso_0_2"][0]["guion_adulto"])
            ),
            "repetido",
        ),
        "duración": (mete("duracion_segundos", 120), "de 60 a 90"),
        "globo en el nivel 3": (material("Un globo", "curso_3_4"), "globo"),
        "uva en el nivel 3": (material("Unas uvas", "curso_3_4"), "uva"),
        "llama": (material("Una vela", "curso_5_6"), "llama o fuego"),
        "encender": (
            texto("guion_adulto", "es", "Enciende una vela.", "curso_5_6"),
            "encender fuego",
        ),
        "imanes": (material("Imanes pequeños", "curso_5_6"), "imanes pequeños"),
        "sol sin aviso": (
            texto("accion_nino", "es", "Mira al Sol.", "curso_5_6"),
            "sin aviso",
        ),
    }
    def escritura(curso, valor, lingua="es"):
        def rompe(c):
            a = next(x for x in c[curso] if x["area"] == "escritura")
            a["accion_nino"][lingua] = valor

        return rompe

    casos.update({
        "escritura nombra una letra": (
            escritura("curso_0_2", "Dibuja la letra eme."), "nombra letras"),
        "escritura pide una letra suelta": (
            escritura("curso_2_3", "Traza una A grande."), "nombra letras"),
        "escritura pide escribir el nombre": (
            escritura("curso_2_3", "Escribe su nombre."), "nombra letras"),
        "escritura with letters": (
            escritura("curso_2_3", "Traces letters.", "en"), "nombra letras"),
    })
    for nome, patron in RISCOS_0_3.items():
        exemplo = {
            "botón": "Un botón", "pila suelta": "Pilas sueltas", "imán": "Un imán",
            "fruto seco": "Un fruto seco", "cordel largo": "Un cordel largo",
            "bolsa de plástico": "Una bolsa de plástico", "lejía": "Lejía",
            "agua caliente": "Agua caliente", "alfiler": "Un alfiler",
            "cuenta": "Unas cuentas",
        }.get(nome, f"Un {nome}")
        casos[f"nivel 2: {nome}"] = (material(exemplo, "curso_2_3"), nome)

    # El garabato sí, y las letras desde el nivel 3.
    for curso, valor in (
        ("curso_2_3", "Hace un garabato grande y deja la huella."),
        ("curso_3_4", "Mira la letra eme."),
    ):
        c = copy.deepcopy(bueno)
        escritura(curso, valor)(c)
        if fallos := revisar(c, tpr, experimentos, parcial=False):
            print(f"autotest: «{valor}» en {curso} no debía fallar: {fallos[:3]}")
            return 1

    mal = 0
    for nome, (rompe, pista) in casos.items():
        c = copy.deepcopy(bueno)
        rompe(c)
        fallos = revisar(c, tpr, experimentos, parcial=False)
        if not any(pista in f for f in fallos):
            print(f"autotest: «{nome}» no salió en rojo: {fallos[:3]}")
            mal += 1
    # --parcial admite huecos, pero no errores.
    c = {k: v[:1] for k, v in bueno.items()}
    if revisar(c, tpr, experimentos, parcial=True):
        print("autotest: --parcial no admite un catálogo a medias")
        mal += 1
    if not revisar(c, tpr, experimentos, parcial=False):
        print("autotest: sin --parcial un catálogo a medias sale verde")
        mal += 1
    if mal:
        return 1
    print(f"check_actividades --autotest: {len(casos) + 4} casos bien")
    return 0


def main() -> int:
    raiz = ROOT
    if "--raiz" in sys.argv:
        raiz = Path(sys.argv[sys.argv.index("--raiz") + 1]).resolve()
    if "--autotest" in sys.argv:
        return autotest(raiz)
    parcial = "--parcial" in sys.argv
    catalogos, fallos = cargar(raiz)
    fallos += revisar(catalogos, palabras_tpr(raiz), steam(raiz), parcial)
    for f in fallos:
        print(f"ROJO  {f}")
    total = {c: len(v) for c, v in catalogos.items()}
    if fallos:
        print(f"check_actividades: {len(fallos)} fallos · actividades: {total}")
        return 1
    print(f"check_actividades: bien · actividades: {total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
