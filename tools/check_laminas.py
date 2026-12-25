#!/usr/bin/env python3
"""Las láminas vectoriales dicen lo que dibujan, o no pasan.

Por qué existe. El formato usaba `w` para dos cosas distintas: el ANCHO de un
rectángulo y el GROSOR del contorno. En un `rrect` eso deja la misma clave dos
veces dentro del mismo objeto, y JSON se queda con la última sin avisar a
nadie. Resultado: la barra de la toalla no se pintaba, el fichero se leía
perfectamente bien y no había forma de saber por qué. Diecisiete formas
estaban afectadas.

Un dibujo que no se pinta es la misma familia de fallo que un asset que no
viaja: silencioso, y solo se ve mirando la pantalla. Aquí se ve antes.

Lo que se comprueba:

  1. Ninguna clave repetida dentro de una forma.
  2. El tipo existe y trae las claves que ese tipo necesita.
  3. Los colores son hexadecimales de 6 u 8 dígitos.
  4. Ninguna forma es INVISIBLE: o tiene relleno, o tiene contorno con grosor.
     Una forma sin ninguno de los dos ocupa sitio en el fichero y no pinta nada.
  5. Nada se sale del lienzo por más de un margen de cortesía, con las X
     contra `vb` y las Y contra `vh`: las del cuento son apaisadas.
  6. O-20261224-1: una frase que nombra a Lúa (la gata) no lleva lámina de
     lobo, zorro ni perro, salvo que la frase también lo nombre; y la lámina de
     las frases de DEBE_ENSINAR declara en «ensina» lo que se pide en ellas.

Uso: python3 tools/check_laminas.py [--autotest]
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAMINAS = ROOT / "assets" / "brand" / "laminas"

CLAVES_POR_TIPO = {
    "elipse": {"cx", "cy", "rx", "ry"},
    "rrect": {"x", "y", "w", "h"},
    "poli": {"p"},
    "ruta": {"d"},
}

HEX = re.compile(r"^#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
NUMERO = re.compile(r"-?\d*\.?\d+")


CONTIDO = ROOT / "assets" / "content"

# Frase (en minúsculas y sin puntuación final) → lo que su lámina tiene que enseñar.
DEBE_ENSINAR = {
    "a cloud floats in the sky. touch the sky": {"cielo", "gris", "nubes"},
    "the sky is all grey. find the sky": {"cielo", "gris", "nubes"},
    "birds fly in the sky. touch the sky": {"cielo", "nubes", "sol", "pájaro"},
    "the sky gets dark. touch the sky": {"cielo", "noche", "estrellas"},
    "the rain makes us wet. who is wet": {"niño mojado"},
    "where is the squirrel": {"ardilla", "árbol"},
    "where's the monkey": {"mono", "árbol"},
    "which one is blue": {"azul"},
    "which is the biggest": {"ratón", "gato", "elefante"},
    "where's the smile": {"sonrisa", "dedo"},
    "where's your nose": {"nariz", "dedo"},
    "simon says touch your nose": {"nariz", "dedo"},
    "this little piggy": {"pie", "dedos"},
    "where are your toes": {"pie", "dedos", "burbujas"},
    "autumn park": {"parque", "árbol", "banco", "hojas"},
    "quiet car": {"coche", "silencio"},
    "all the family": {"abuela", "adultos", "niña", "bebé"},
    "with grandma": {"abuela", "niño", "libro"},
    "here's grandad": {"abuelo", "ventana"},
    "bottom": {"fondo"},
    "can you find something red": {"lupa", "manzana", "rojo"},
    "how many legs has it got": {"araña", "ocho patas"},
    "is it sweet or sour": {"fresa", "limón"},
    "sourer": {"limón"},
    "bitter": {"lima"},
    "what colour is broccoli": {"brócoli", "verde"},
    "gently down the stream": {"barca", "río"},
    "where does the river go": {"río", "monte", "mar"},
    "the town was small, but now it is big": {"casa", "casas"},
    "was the town always big": {"casas", "pensamiento"},
    "my grandma is older than my mum": {"abuela", "madre"},
    "great-grandparents": {"bisabuela", "bisabuelo"},
    "cat and hat rhyme": {"gato", "sombrero"},
    "little pig, let me in": {"cerdito", "puerta"},
    "the brick house is stronger than the straw house": {"casa de ladrillo", "casa de paja"},
    "what if the wolf was kind": {"lobo", "corazón"},
    "hug lúa goodbye": {"Lúa", "gata"},
    "thank you, lúa": {"Lúa", "gata"},
    "which boat is faster": {"barcos", "velocidad"},
    "the stone sinks, but the cork floats": {"corcho", "piedra"},
    "the gull flies higher than the cormorant": {"gaviota", "cormorán"},
    "look at lúa's face. touch the face": {"Lúa", "cara"},
    "lúa the cat has been with us for five years! touch the cat": {"Lúa"},
    "miss": {"corazón"},
    "spotty": {"lunares"},
    "this spotty dress is full of dots. point": {"lunares"},
}

LUA = re.compile(r"\bl[úu]a\b", re.I)
CANINO = re.compile(r"\b(?:lobos?|lobito|lobiño|zorros?|raposos?|raposiño|perros?|perrito|cachorro|wolf|wolves|fox|dog|doggy|puppy)\b", re.I)


def norma(en: str) -> str:
    return en.lower().strip(" .!?")


def frases_con_lamina():
    """(frase en inglés, todo su texto, lámina) de la app."""
    mapa = json.loads((CONTIDO / "laminas" / "palabras_laminas.json").read_text(encoding="utf-8"))["pezas"]
    for k, m in mapa.items():
        yield k, k, m["clave"]
    for f in sorted((CONTIDO / "escenas").glob("escenas_curso_*.json")):
        for e in json.loads(f.read_text(encoding="utf-8"))["escenas"]:
            for q in [*e["cadena"], *(q for d in e.get("dias", []) for q in d["cadena"])]:
                texto = " ".join((q["en"], q["es"], q["gl"]))
                claves = [q["respuesta"]] if q.get("respuesta") else q.get("palabras", [])
                for c in claves:
                    lamina = e["palabras"].get(c, {}).get("lamina")
                    # La respuesta es la que se toca: la de la frase entera.
                    if lamina:
                        yield (q["en"] if q.get("respuesta") else c), texto, lamina


def fallos_de_sentido(frases, leer) -> list[str]:
    """`leer(clave)` da el JSON de la lámina (o None si no es vectorial)."""
    fallos = []
    for en, texto, clave in frases:
        datos = leer(clave) or {}
        visto = " ".join((clave.replace("_", " "), datos.get("nota", ""), *datos.get("ensina", [])))
        if LUA.search(texto) and CANINO.search(visto) and not CANINO.search(texto):
            fallos.append(f"«{en}» nombra a Lúa y lleva {clave}, con un lobo, zorro o perro")
        pide = DEBE_ENSINAR.get(norma(en))
        if pide and (falta := pide - set(datos.get("ensina", []))):
            fallos.append(f"«{en}» lleva {clave}, que no enseña: {', '.join(sorted(falta))}")
    return sorted(set(fallos))


def leer_lamina(clave: str):
    ruta = LAMINAS / f"{clave}.json"
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.is_file() else None


def autotest() -> int:
    laminas = {
        "pal_lobo": {"nota": "Lobito Lúa de peluche.", "ensina": []},
        "pal_gata": {"nota": "La gata.", "ensina": ["Lúa", "gata"]},
        "pal_arbore": {"nota": "Un árbol.", "ensina": ["árbol"]},
    }
    casos = [
        (("hug lúa goodbye", "hug lúa goodbye", "pal_lobo"), 2),
        (("hug lúa goodbye", "hug lúa goodbye", "pal_gata"), 0),
        (("lúa and the wolf", "Lúa and the wolf", "pal_lobo"), 0),
        (("where is the squirrel", "where is the squirrel", "pal_arbore"), 1),
    ]
    mal = [c for c, n in casos if len(fallos_de_sentido([c], laminas.get)) != n]
    if mal:
        print("FAIL: el autotest de láminas no caza:", mal, file=sys.stderr)
        return 1
    print(f"OK: autotest de sentido de las láminas ({len(casos)} casos).")
    return 0


def pares_con_duplicados(pares):
    """Conserva los duplicados que `json.load` tiraría."""
    cuenta = Counter(k for k, _ in pares)
    d = dict(pares)
    repetidas = [k for k, n in cuenta.items() if n > 1]
    if repetidas:
        d["__repetidas__"] = repetidas
    return d



def _corto(v: float) -> str:
    return str(int(v)) if float(v) == int(v) else str(round(float(v), 2))


def _coordenadas(forma: dict, tipo: str) -> tuple[list[float], list[float]]:
    """Las X y las Y que ocupa una forma, con sus extremos.

    Importa el EXTREMO, no el centro: una elipse centrada dentro del lienzo
    puede salirse por el radio, y así se veía cortada en pantalla sin que nada
    lo dijera.
    """
    xs: list[float] = []
    ys: list[float] = []
    if tipo == "elipse":
        cx, cy = float(forma["cx"]), float(forma["cy"])
        rx, ry = abs(float(forma["rx"])), abs(float(forma["ry"]))
        xs += [cx - rx, cx + rx]
        ys += [cy - ry, cy + ry]
    elif tipo == "rrect":
        x, y = float(forma["x"]), float(forma["y"])
        xs += [x, x + abs(float(forma["w"]))]
        ys += [y, y + abs(float(forma["h"]))]
    elif tipo == "poli":
        for par in forma.get("p") or []:
            xs.append(float(par[0]))
            ys.append(float(par[1]))
    elif tipo == "ruta":
        # Todas las órdenes que acepta el painter (M, L, Q, C) toman pares; `Z`
        # no toma ninguno. Así que los números van alternando X e Y.
        numeros = [float(n) for n in NUMERO.findall(str(forma["d"]))]
        xs += numeros[0::2]
        ys += numeros[1::2]
    return xs, ys


def main() -> int:
    if "--autotest" in sys.argv:
        return autotest()
    frases = list(frases_con_lamina())
    fallos: list[str] = fallos_de_sentido(frases, leer_lamina)
    usadas = {norma(en) for en, _, _ in frases}
    fallos += [f"frase de DEBE_ENSINAR que ya no está: «{k}»" for k in sorted(set(DEBE_ENSINAR) - usadas)]
    revisadas = 0
    formas_totales = 0

    for ruta in sorted(LAMINAS.glob("*.json")):
        nombre = ruta.name
        try:
            datos = json.loads(
                ruta.read_text(encoding="utf-8"),
                object_pairs_hook=pares_con_duplicados,
            )
        except json.JSONDecodeError as e:
            fallos.append(f"{nombre}: no es JSON válido: {e}")
            continue

        revisadas += 1
        ancho = datos.get("vb")
        if not isinstance(ancho, (int, float)) or ancho <= 0:
            fallos.append(f"{nombre}: falta `vb` (el ancho del lienzo)")
            ancho = 100
        # `vh` solo lo declaran las láminas apaisadas —las del cuento—; las del
        # vocabulario son cuadradas y se lo callan.
        alto = datos.get("vh", ancho)
        if not isinstance(alto, (int, float)) or alto <= 0:
            fallos.append(f"{nombre}: `vh` no es un alto válido: {alto!r}")
            alto = ancho

        formas = datos.get("formas")
        if not isinstance(formas, list) or not formas:
            fallos.append(f"{nombre}: no tiene formas")
            continue

        for i, forma in enumerate(formas):
            formas_totales += 1
            donde = f"{nombre} forma {i}"
            if not isinstance(forma, dict):
                fallos.append(f"{donde}: no es un objeto")
                continue

            repetidas = forma.get("__repetidas__")
            if repetidas:
                fallos.append(
                    f"{donde}: clave repetida {repetidas}. JSON se queda con la "
                    f"última y la otra desaparece sin decirlo."
                )

            tipo = forma.get("t")
            # El painter solo entiende M, L, Q, C y Z, en mayúsculas: una T o
            # una orden relativa sale sin relleno o torcida en el móvil.
            raras = sorted(set(re.findall(r"[A-Za-z]", str(forma.get("d", "")))) - set("MLQCZ"))
            if raras:
                fallos.append(f"{donde}: órdenes de ruta que la app no pinta: {raras}")
            if tipo not in CLAVES_POR_TIPO:
                fallos.append(f"{donde}: tipo desconocido {tipo!r}")
                continue

            faltan = CLAVES_POR_TIPO[tipo] - set(forma)
            if faltan:
                fallos.append(f"{donde} [{tipo}]: le faltan {sorted(faltan)}")

            for clave in ("f", "s"):
                color = forma.get(clave)
                if color is not None and not HEX.match(str(color)):
                    fallos.append(
                        f"{donde}: `{clave}` no es un color hex de 6 u 8 "
                        f"dígitos: {color!r}"
                    )

            tiene_relleno = forma.get("f") is not None
            grosor = forma.get("sw") or 0
            tiene_trazo = forma.get("s") is not None and grosor > 0
            if not tiene_relleno and not tiene_trazo:
                fallos.append(
                    f"{donde} [{tipo}]: no se pinta. Sin `f` y sin `s`+`sw` la "
                    f"forma existe en el fichero y no aparece en pantalla."
                )

            if "w" in forma and tipo != "rrect":
                fallos.append(
                    f"{donde} [{tipo}]: usa `w`. El grosor del contorno es "
                    f"`sw`; `w` es solo el ancho de un `rrect`."
                )

            # Que el dibujo esté dentro del lienzo. Las X contra el ancho y
            # las Y contra el alto, que en las láminas del cuento NO son lo
            # mismo: son apaisadas. Antes se comparaba todo contra el lado del
            # cuadrado, y en un lienzo de 160×100 eso dejaba pasar cualquier
            # cosa dibujada hasta 60 unidades por debajo del borde inferior.
            # Un margen de 6 perdona el grosor del contorno, que va centrado.
            xs, ys = _coordenadas(forma, tipo)
            fuera = [f"x={_corto(v)}" for v in xs if v < -6 or v > ancho + 6]
            fuera += [f"y={_corto(v)}" for v in ys if v < -6 or v > alto + 6]
            if fuera:
                fallos.append(
                    f"{donde} [{tipo}]: se sale del lienzo de {ancho}×{alto} "
                    f"en {sorted(set(fuera))[:4]}"
                )

    if fallos:
        print("FAIL: las láminas tienen problemas:", file=sys.stderr)
        for linea in fallos:
            print(f"  {linea}", file=sys.stderr)
        return 1

    print(f"OK: {revisadas} láminas, {formas_totales} formas, todas se pintan.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
