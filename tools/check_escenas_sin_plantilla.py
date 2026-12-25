#!/usr/bin/env python3
"""F-20261222-3: ninguna pregunta de escena sale de una plantilla.

El 22/12/2026 las 2668 preguntas de lunes a jueves de 2 a 6 años eran un molde
con la palabra cambiada («Where is the X? Touch the X.») y la mitad larga de sus
conexiones decía solo que la palabra va con el centro. Claude Code las
presentó como conexiones significativas.

Quita de cada pregunta las palabras de su escena y mira el molde que queda. En
cada edad falla si:
  - un mismo molde sale en más de TOPE_MOLDE preguntas;
  - una pregunta de lunes a jueves nombra una sola palabra (no conecta nada);
  - una pregunta del núcleo solo dice «Toca: palabra»;
  - una pregunta del diálogo de Lúa (el juego de hoy) sale del molde de las
    conexiones («Bell goes with...?», «What can we wind?»);
  - una conexión de lunes a jueves es «con» el centro: ir con el centro no es
    una conexión.

O-20261216-2, las conexiones entre palabras de 2 a 6 años (la app, sin frase,
montaba «Balloon ten Party»):
  - falla si una conexión no tiene es y gl, o si su frase lleva la palabra
    inglesa sin traducir (salvo que se escriba igual en es o en gl);
  - en las escritas en tools/escenas/conexiones_escritas.txt falla además si la
    frase no tiene de 4 a 11 palabras, si no nombra las dos palabras (por raíz)
    o si un mismo molde sale en más de TOPE_MOLDE.
Las frases de nucleo_<curso>.txt y dias_<curso>.txt no pasan por este último
grupo: muchas nombran la cosa con otra palabra («bici», «peluche»).
O-20261221-12, «Toca la ola» con una mano que saluda: en las cinco edades falla
si una pregunta de tocar no dice en es o en gl el significado de su respuesta y
no está, con la palabra que sí dice, en tools/escenas/sinonimos_toca.txt.
Y en las cinco edades falla si la lista de una semana (assets/content/tpr) y la
escena de esa misma semana dan a la misma palabra otro significado gl/es u otra
lámina: «Palabras del día» y la pregunta enseñarían cosas distintas.
O-20261224-1, en cada pregunta de tocar responde una sola imagen: falla si
ofrece una distractora de una pareja de tools/escenas/non_distraen.txt, si dos
opciones enseñan el mismo dibujo, si la petición (la última frase) nombra una
distractora o si una línea del fichero no se usa (no existe ninguna de sus dos
palabras).
Cada ejecución comprueba antes que la guarda salta con ejemplos malos.

    python3 tools/check_escenas_sin_plantilla.py [curso_5_6 …]
"""
from __future__ import annotations

import collections
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
from escenas.dias import es_molde  # noqa: E402
from escenas.distraen import debuxo, mapa, parejas, peticion  # noqa: E402
from gen_escenas import nombra  # noqa: E402
ESC = RAIZ / "assets/content/escenas"
CURSOS = ["curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
TOPE_MOLDE = 12
MOLDE_DIALOGO = re.compile(r"va con\.\.\.|^Acción: |Qué va con eso|^Mira: .*¿Qué (hacemos|tiene|hay ahí|necesita)\?$")


ESCRITAS = RAIZ / "tools/escenas/conexiones_escritas.txt"
SINONIMOS = RAIZ / "tools/escenas/sinonimos_toca.txt"
VACIAS = frozenset("de del da do dos das la el los las o a os as un una unha con coa co en na no al ao lo".split())
# Excepciones: formas que la raíz no alcanza.
FORMAS = {
    "san": {"sa", "sas", "sans"},  # gl: «sa» es el femenino de «san»
    "oco": {"oca", "ocos", "ocas"},  # gl: raíz de tres letras, femenino de «oco»
}
HOMOGRAFAS = frozenset({"plan"})  # también es palabra castellana y gallega
# La frase enseña una rima inglesa (cat, hat): el inglés va a propósito.
INGLES_A_PROPOSITO = frozenset({("cat and hat rhyme", "accion", "hat")})


def palabras_de(t: str) -> list[str]:
    llano = unicodedata.normalize("NFD", t.lower().replace("ñ", "#"))
    return re.findall(r"[a-z#]+", "".join(c for c in llano if unicodedata.category(c) != "Mn"))


def raiz(w: str) -> str:
    m = re.match(r"(.{2,}?)(ar|er|ir)(se)?$", w)
    if m and len(w) > 3:
        return m.group(1)
    return w if len(w) <= 3 else w[:-1] if len(w) <= 5 else w[:-2]


def _es_forma(t: str, w: str) -> bool:
    return t == w or t in FORMAS.get(w, ()) or (len(raiz(w)) >= 3 and t.startswith(raiz(w)))


def nombradas(frase: str, significado: str) -> set[str]:
    """Las palabras de la frase que dicen el significado; vacío si no lo dice.
    «Amigo, amiga» vale con una de las dos; «Fuerte (sonido)» es «fuerte»."""
    dichas = palabras_de(frase)
    out: set[str] = set()
    for alt in re.sub(r"\(.*?\)", "", significado).split(","):
        ws = [w for w in palabras_de(alt) if w not in VACIAS] or palabras_de(alt)
        hay = [{t for t in dichas if _es_forma(t, w)} for w in ws]
        if ws and all(hay):
            out |= set().union(*hay)
    return out


def sin_traducir(frase: str, en: str, significado: str) -> bool:
    patron = rf"\b{re.escape(en.lower().strip(' !?.,'))}\b"
    return bool(re.search(patron, frase.lower())) and not re.search(patron, significado.lower())


def revisar_frase(c: dict, palabras: dict, escrita: bool) -> list[str]:
    """Lo que le falla a una conexión."""
    nome = f"{c['de']} | {c['tipo']} | {c['a']}"
    if not (c.get("es") and c.get("gl")):
        return [f"{nome}: sin frase es y gl"]
    out = []
    for lg in ("es", "gl"):
        frase = c[lg]
        for k in (c["de"], c["a"]):
            sig = palabras[k]["significado"][lg]
            en = palabras[k]["en"]
            if (en.lower() not in HOMOGRAFAS and (c["de"], c["tipo"], c["a"]) not in INGLES_A_PROPOSITO
                    and sin_traducir(frase, en, sig)):
                out.append(f"{nome} ({lg}): «{palabras[k]['en']}» sin traducir en «{frase}»")
            if escrita and not nombradas(frase, sig):
                out.append(f"{nome} ({lg}): no nombra «{sig}» en «{frase}»")
        if escrita and not 4 <= len(palabras_de(frase)) <= 11:
            out.append(f"{nome} ({lg}): {len(palabras_de(frase))} palabras, van de 4 a 11: «{frase}»")
    return out


def molde_frase(c: dict, palabras: dict, lg: str) -> str:
    dichas = set().union(*(nombradas(c[lg], palabras[k]["significado"][lg]) for k in (c["de"], c["a"])))
    return " ".join("_" if t in dichas else t for t in palabras_de(c[lg]))


def moldes_repetidos(frases: list[tuple[dict, dict]]) -> list[str]:
    out = []
    for lg in ("es", "gl"):
        n: collections.Counter = collections.Counter(molde_frase(c, p, lg) for c, p in frases)
        out += [f"{k} conexiones ({lg}) con el mismo molde: {m}" for m, k in n.most_common() if k > TOPE_MOLDE]
    return out


def revisar_conexiones(cursos: list[str]) -> tuple[list[str], int]:
    escritas = set()
    for l in ESCRITAS.read_text(encoding="utf-8").splitlines():
        if l.strip() and not l.startswith("#"):
            escritas.add(tuple(x.strip() for x in l.split("|"))[:5])
    fallos: dict[str, None] = {}
    unicas: dict[tuple, tuple[dict, dict]] = {}
    total = 0
    for curso in cursos:
        d = json.loads((ESC / f"escenas_{curso}.json").read_text(encoding="utf-8"))
        for e in d["escenas"]:
            for c in [*e["conexiones"], *(c for dia in e.get("dias", []) for c in dia["conexiones"])]:
                total += 1
                k = (c["de"], c["tipo"], c["a"], c.get("es"), c.get("gl"))
                mia = k in escritas
                for f in revisar_frase(c, e["palabras"], mia):
                    fallos[f"{curso}: {f}"] = None
                if mia:
                    unicas[k] = (c, e["palabras"])
    return list(fallos) + moldes_repetidos(list(unicas.values())), total


def revisar_unha(e: dict, vetos: dict) -> list[str]:
    """Las preguntas de tocar de una escena en las que responde más de una."""
    out = []
    for q in [*e["cadena"], *(q for dia in e.get("dias", []) for q in dia["cadena"])]:
        if q["tipo"] != "toca":
            continue
        resp, ops = q["respuesta"], q["opciones"]
        nome = f"{e['id']}: «{q['en']}»"
        if len({debuxo(e["palabras"][k]["lamina"]) for k in ops}) != len(ops):
            out.append(f"{nome}: dos opciones con el mismo dibujo ({', '.join(ops)})")
        for d in ops:
            if d == resp:
                continue
            if {None, e["id"]} & vetos.get((resp, d), set()):
                out.append(f"{nome}: «{d}» también responde (non_distraen.txt)")
            if nombra(d, peticion(q["en"])):
                out.append(f"{nome}: la petición nombra la distractora «{d}»")
    return out


def lineas_sin_uso(lista: list[tuple], palabras: set[str]) -> list[str]:
    return [f"línea de non_distraen.txt que no se usa: {r} | {d}"
            for _, r, d, _ in lista if r not in palabras and d not in palabras]


def revisar_distractoras() -> list[str]:
    lista = parejas()
    vetos, out, palabras = mapa(lista), [], set()
    for curso in ["curso_0_2", *CURSOS]:
        for e in json.loads((ESC / f"escenas_{curso}.json").read_text(encoding="utf-8"))["escenas"]:
            out += revisar_unha(e, vetos)
            palabras |= set(e["palabras"])
    return list(dict.fromkeys(out + lineas_sin_uso(lista, palabras)))


def probar_guarda() -> None:
    """La guarda salta con lo que tiene que parar."""
    p = {k: {"en": en, "significado": {"es": es, "gl": gl}} for k, en, es, gl in
         (("balloon", "Balloon", "Globo", "Globo"), ("party", "Party", "Fiesta", "Festa"))}
    c = {"de": "balloon", "tipo": "partes", "a": "party"}
    bien = dict(c, es="En la fiesta hay globos de colores.", gl="Na festa hai globos de cores.")
    assert not revisar_frase(bien, p, True)
    for malo in (c, dict(bien, es="Balloon tiene Party y nada más."),
                 dict(bien, gl="Na casa hai globos de cores."), dict(bien, es="Globo y fiesta.")):
        assert revisar_frase(malo, p, True), f"la guarda no salta con {malo}"
    assert moldes_repetidos([(bien, p)] * (TOPE_MOLDE + 1)), "la guarda no salta con un molde repetido"
    mano = {"id": "0_2.xuno.s1", "palabras": {"wave": {"significado": {"es": "Saludar con la mano", "gl": "Acenar"}}},
            "cadena": [{"tipo": "toca", "respuesta": "wave", "es": "Toca la ola.", "gl": "Toca a onda."}]}
    assert revisar_toca(mano, [], set()), "la guarda no salta con «Toca la ola» y la mano que saluda"
    assert revisar_toca(mano, [("0_2.xuno.s1", "wave", "olita", "ondiña")], set())
    assert not revisar_toca(mano, [("0_2.xuno.s1", "wave", "ola", "onda")], set())
    ola = {"id": "0_2.xuno.s1", "palabras": {"wave": {"significado": {"es": "Ola", "gl": "Onda"}, "lamina": "pal_sentido_ola"}}}
    lista = {"en": "Wave", "es": "Ola", "gl": "Onda", "lamina": "pal_sentido_ola"}
    assert not revisar_semana(ola, [lista])
    for malo in (dict(lista, es="Saludar con la mano"), dict(lista, gl="Acenar"), dict(lista, lamina="pal_wave")):
        assert revisar_semana(ola, [malo]), f"la guarda no salta con la lista {malo}"
    vetos = mapa(parejas("sky | night | tamén é ceo\nz.z | sun | moon | só aí\n"))
    ceo = {"id": "x.x", "palabras": {k: {"lamina": f"non_hai_{k}"} for k in ("sky", "night", "sun", "moon")},
           "cadena": [{"tipo": "toca", "en": "Look up. Touch the sky.", "respuesta": "sky",
                       "opciones": ["sky", "sun", "moon"]}]}
    q = ceo["cadena"][0]
    assert not revisar_unha(ceo, vetos)
    assert revisar_unha(dict(ceo, cadena=[dict(q, opciones=["sky", "night", "sun"])]), vetos), "pareja"
    assert revisar_unha(dict(ceo, cadena=[dict(q, en="Sun or sky? Touch the sky, not the sun.")]), vetos), "nombrada"
    igual = dict(ceo, palabras=dict(ceo["palabras"], moon={"lamina": "non_hai_sun"}))
    assert revisar_unha(igual, vetos), "mismo dibujo"
    soa = dict(ceo, id="z.z", cadena=[dict(q, respuesta="sun", en="Touch the sun.", opciones=["sun", "moon", "sky"])])
    assert revisar_unha(soa, vetos) and not revisar_unha(dict(soa, id="x.x"), vetos), "pareja de una escena"
    assert lineas_sin_uso(parejas("a | b | c\n"), {"sky"}) and not lineas_sin_uso(parejas("a | b | c\n"), {"b"})


def molde(en: str, palabras: list[str]) -> str:
    t = " " + re.sub(r"[^\w' ]+", " ", en.lower()) + " "
    for p in sorted(set(palabras), key=len, reverse=True):
        p = re.sub(r"[^\w' ]+", " ", p.lower()).strip()
        if p:
            t = re.sub(rf"(?<=\s){re.escape(p)}(?:e?s)?(?=\s)", "_", t)
    return " ".join(t.split())


def dice(frase: str, palabra: str) -> bool:
    return f" {' '.join(palabras_de(palabra))} " in f" {' '.join(palabras_de(frase))} "


def revisar_toca(e: dict, sinonimos: list[tuple], usados: set) -> list[str]:
    """Las preguntas de tocar de una escena que piden otra cosa que su lámina."""
    out = []
    for q in [*e["cadena"], *(q for dia in e.get("dias", []) for q in dia["cadena"])]:
        if q["tipo"] != "toca":
            continue
        sig = e["palabras"][q["respuesta"]]["significado"]
        faltan = [lg for lg in ("es", "gl") if not nombradas(q[lg], sig[lg])]
        if not faltan:
            continue
        valen = [s for s in sinonimos if s[:2] == (e["id"], q["respuesta"])
                 and all(dice(q[lg], s[2 + ("es", "gl").index(lg)]) for lg in faltan)]
        usados.update(valen)
        if not valen:
            out += [f"{e['id']}: «{q[lg]}» no dice «{sig[lg]}» ({q['respuesta']}, {lg})" for lg in faltan]
    return out


def revisar_sentidos(cursos: list[str]) -> list[str]:
    sinonimos = [tuple(x.strip() for x in l.split("|"))
                 for l in SINONIMOS.read_text(encoding="utf-8").splitlines()
                 if l.strip() and not l.startswith("#")]
    out, usados = [], set()
    for curso in cursos:
        for e in json.loads((ESC / f"escenas_{curso}.json").read_text(encoding="utf-8"))["escenas"]:
            out += revisar_toca(e, sinonimos, usados)
    edades = {c[6:] for c in cursos}
    out += [f"línea de sinonimos_toca.txt que no se usa: {' | '.join(s)}"
            for s in sinonimos if s[0].split(".")[0] in edades and s not in usados]
    return list(dict.fromkeys(out))


TPR = RAIZ / "assets/content/tpr"


def clave(en: str) -> str:
    return en.lower().strip(" !?.,")


def revisar_semana(e: dict, lista: list[dict]) -> list[str]:
    """Las palabras de la escena que su lista de la semana enseña de otro modo."""
    out = []
    for w in lista:
        p = e["palabras"].get(clave(w["en"]))
        if p is None:
            continue
        escena = (p["significado"]["gl"], p["significado"]["es"], p["lamina"])
        banco = (w["gl"], w["es"], w.get("lamina"))
        if escena != banco:
            out.append(f"{e['id']} | {clave(w['en'])}: la lista enseña {banco} y la escena {escena}")
    return out


def revisar_listas(cursos: list[str]) -> list[str]:
    out = []
    for curso in cursos:
        semanas = {}
        for f in (TPR / curso).glob("tpr.*.json"):
            mes = json.loads(f.read_text(encoding="utf-8"))
            for s in mes["semanas"]:
                semanas[(mes["mesCalendario"], s["semana"])] = s["palabras"]
        for e in json.loads((ESC / f"escenas_{curso}.json").read_text(encoding="utf-8"))["escenas"]:
            out += revisar_semana(e, semanas.get((e["mes"], e["semana"]), []))
    return out


def revisar(curso: str) -> tuple[list[str], int]:
    d = json.loads((ESC / f"escenas_{curso}.json").read_text(encoding="utf-8"))
    moldes: collections.Counter = collections.Counter()
    ejemplo: dict[str, str] = {}
    solas = vacias = total = nucleo = 0
    for e in d["escenas"]:
        en = {k: v["en"] for k, v in e["palabras"].items()}
        for dia in e.get("dias", []):
            for q in dia["cadena"]:
                total += 1
                m = molde(q["en"], [en.get(k, k) for k in q["palabras"]])
                moldes[m] += 1
                ejemplo.setdefault(m, q["en"])
                solas += len(q["palabras"]) < 2
        # El núcleo de la semana, que sale detrás de las del día.
        for q in e["cadena"]:
            nucleo += es_molde(q)
        for dia in e.get("dias", []):
            vacias += sum(c["tipo"] == "con" and e["centro"] in (c["de"], c["a"])
                          for c in dia["conexiones"])
    fallos = [f"{curso}: {n} preguntas con el mismo molde, como «{ejemplo[m]}»"
              for m, n in moldes.most_common() if n > TOPE_MOLDE]
    for e in d["escenas"]:
        fallos += [f"{curso}: {e['id']}, el juego de hoy, pregunta de molde: {q['en']}"
                   for q in e.get("dialogo", []) if MOLDE_DIALOGO.search(q["es"])]
    if nucleo:
        fallos.append(f"{curso}: {nucleo} preguntas del núcleo son de molde («Toca: …»)")
    if solas:
        fallos.append(f"{curso}: {solas} de {total} preguntas no conectan dos palabras")
    if vacias:
        fallos.append(f"{curso}: {vacias} conexiones solo dicen «va con» el centro")
    return fallos, total


def main() -> int:
    probar_guarda()
    cursos = sys.argv[1:] or CURSOS
    conex, n_conex = revisar_conexiones(sys.argv[1:] or ["curso_0_2", *CURSOS])
    for f in conex:
        print("FALLO (O-20261216-2): " + f)
    if not conex:
        print(f"OK: {n_conex} conexiones de 0 a 6 años con su frase en es y gl.")
    fallos, total = [], 0
    for c in cursos:
        f, n = revisar(c)
        fallos += f
        total += n
    sentido = revisar_sentidos(sys.argv[1:] or ["curso_0_2", *CURSOS])
    for f in sentido:
        print("FALLO (O-20261221-12): " + f)
    if not sentido:
        print("OK: cada pregunta de tocar dice lo que enseña su lámina.")
    listas = revisar_listas(sys.argv[1:] or ["curso_0_2", *CURSOS])
    for f in listas:
        print("FALLO (O-20261221-12): " + f)
    if not listas:
        print("OK: la lista de cada semana enseña lo mismo que su escena.")
    unha = revisar_distractoras()
    for f in unha:
        print("FALLO (O-20261224-1): " + f)
    if not unha:
        print("OK: en cada pregunta de tocar responde una sola imagen.")
    for f in fallos:
        print("FALLO (F-20261222-3): " + f)
    if not fallos:
        print(f"OK: {total} preguntas de lunes a jueves, sin molde y conectando dos palabras.")
    return 1 if fallos or conex or sentido or listas or unha else 0


if __name__ == "__main__":
    sys.exit(main())
