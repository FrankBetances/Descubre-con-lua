#!/usr/bin/env python3
"""O-20261225-1: el niño toca las imágenes con la persona adulta al lado.

Falla si un texto dice que el niño no usa o no toca la pantalla, o si un texto
público deja de decir que la toca.

    python3 tools/check_neno_toca.py
    python3 tools/check_neno_toca.py --raiz OTRA_CARPETA
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAMILIA = "assets/content/formacion/formacion.familia.json"
SUELTOS = [f"docs/{n}.html" for n in ("privacy", "terms", "index", "manual-casos-de-uso")]

PROHIBIDO = re.compile(
    r"\b(?:no|non|nunca)\s+(?:usa|usan|toca|tocan)\s+(?:nunca\s+)?(?:la|a)\s+pantalla"
    r"|\b(?:sin|sen)\s+que\s+(?:el|la|o|a)\s+(?:menor|niñ[oa]|nen[oa]|criatura|crianza)\b"
    r"[^.]{0,30}?\b(?:use|toque|interactúe)\b[^.]{0,20}?pantalla"
    r"|\bchild(?:ren)?\s+(?:do not|does not|don't|doesn't|never)\s+(?:touch|use)\b[^.]{0,20}?screen"
    r"|\bnever interacting with the screen",
    re.I,
)

EXIGIDO = {
    "docs/privacy.html": ["puede tocar las imágenes de los juegos"],
    "docs/terms.html": [
        "el niño la toca con la persona adulta al lado",
        "o neno ou a nena tócaa coa persoa adulta ao lado",
        "the child touches the picture with the adult beside them",
    ],
    "docs/index.html": ["el niño toca la imagen", "o neno ou a nena toca a imaxe"],
    "docs/manual-casos-de-uso.html": ["el niño toca la imagen"],
}


def plano(texto: str) -> str:
    """Sin marcas de comentario ni etiquetas HTML y con los espacios juntos."""
    texto = re.sub(r"(?m)^\s*//+", " ", texto)
    texto = re.sub(r"</?[a-zA-Z][^<>]*>", " ", texto)
    return " ".join(html.unescape(texto).split())


def revisar(raiz: Path) -> list[str]:
    fallos: list[str] = []
    ficheros = [raiz / f for f in SUELTOS + ["README.md"]]
    for carpeta in ("assets/content", "lib"):
        ficheros += sorted(p for p in (raiz / carpeta).rglob("*") if p.is_file())
    for f in ficheros:
        if not f.is_file():
            fallos.append(f"{f.relative_to(raiz)}: falta el fichero")
            continue
        texto = plano(f.read_text(encoding="utf-8", errors="ignore"))
        for m in PROHIBIDO.finditer(texto):
            frase = texto[max(0, m.start() - 50) : m.end() + 20]
            fallos.append(f"{f.relative_to(raiz)}: dice que no la toca: «{frase}»")

    for nombre, frases in EXIGIDO.items():
        f = raiz / nombre
        texto = plano(f.read_text(encoding="utf-8")) if f.is_file() else ""
        for frase in frases:
            if frase.lower() not in texto.lower():
                fallos.append(f"{nombre}: no dice «{frase}»")

    corpo = json.loads((raiz / FAMILIA).read_text(encoding="utf-8"))["pasos"][0]["corpo"]
    for lingua, frase in (("gl", "toca unha imaxe"), ("es", "toca una imagen")):
        if frase not in corpo[lingua]:
            fallos.append(f"{FAMILIA}: el paso 0 ({lingua}) no dice «{frase}»")
    return fallos


def main() -> int:
    raiz = ROOT
    if "--raiz" in sys.argv:
        raiz = Path(sys.argv[sys.argv.index("--raiz") + 1]).resolve()
    fallos = revisar(raiz)
    for fallo in fallos:
        print(f"ROJO  {fallo}")
    if fallos:
        print(f"check_neno_toca: {len(fallos)} fallos")
        return 1
    print("check_neno_toca: los textos dicen que el niño toca las imágenes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
