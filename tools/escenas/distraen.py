"""O-20261224-1: en una pregunta de tocar solo una imagen responde.

Las parejas están en non_distraen.txt. Lo usan gen_escenas.py, que no las
ofrece, y check_escenas_sin_plantilla.py, que lo comprueba."""
from __future__ import annotations

import json
import re
from pathlib import Path

FICHERO = Path(__file__).resolve().parent / "non_distraen.txt"
LAMINAS = Path(__file__).resolve().parent.parent.parent / "assets" / "brand" / "laminas"
_DEBUXOS: dict[str, str] = {}


def parejas(texto: str | None = None) -> list[tuple[str | None, str, str, str]]:
    """(escena o None, respuesta, distractora, motivo)."""
    out = []
    for l in (FICHERO.read_text(encoding="utf-8") if texto is None else texto).splitlines():
        if not l.strip() or l.startswith("#"):
            continue
        c = [x.strip() for x in l.split("|")]
        if len(c) == 3:
            c = [None, *c]
        if len(c) != 4 or not all(c[1:]):
            raise SystemExit(f"non_distraen.txt: línea mal escrita: {l}")
        out.append(tuple(c))
    return out


def mapa(lista) -> dict[tuple[str, str], set[str | None]]:
    out: dict[tuple[str, str], set[str | None]] = {}
    for escena, resp, distr, _ in lista:
        out.setdefault((resp, distr), set()).add(escena)
    return out


def debuxo(lamina: str) -> str:
    """El dibujo, para saber si dos claves enseñan la misma imagen."""
    if lamina not in _DEBUXOS:
        ruta = LAMINAS / f"{lamina}.json"
        _DEBUXOS[lamina] = (json.dumps(json.loads(ruta.read_text(encoding="utf-8"))["formas"], sort_keys=True)
                            if ruta.is_file() else lamina)
    return _DEBUXOS[lamina]


def peticion(en: str) -> str:
    """La última frase: lo que se pide."""
    frases = [f for f in re.split(r"(?<=[.!?])\s+", en.strip()) if f]
    return frases[-1] if frases else ""
