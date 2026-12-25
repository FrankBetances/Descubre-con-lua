#!/usr/bin/env python3
"""O-20261220-1: cada orden cumplida tiene su captura de la app abierta.

Falla si una orden con «Estado: cumplida» no lleva una captura que exista, ni en
docs/ORDENES.md ni en docs/CAPTURAS_POR_ORDEN.md, y tampoco está en la lista de
las que no cambian ninguna pantalla.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CAPTURA = re.compile(r"docs/capturas/[\w./-]+\.png")
FILA = re.compile(r"^\| (O-\d{8}-\d+) \|(.*)$", re.M)


def fallos(ordenes: str, tabla: str, existe) -> tuple[list[str], int]:
    con, _, sen = tabla.partition("## Sin pantalla en la app")
    capturas = {o: CAPTURA.findall(r) for o, r in FILA.findall(con)}
    sen_pantalla = {o for o, _ in FILA.findall(sen)}
    malos, vistas = [], 0
    for bloque in re.split(r"(?m)^(?=## O-\d)", ordenes)[1:]:
        orde = re.match(r"## (O-\d{8}-\d+)", bloque).group(1)
        estado = re.search(r"(?m)^Estado: (.*)$", bloque)
        if not estado or not estado.group(1).strip().lower().startswith("cumplida"):
            continue
        vistas += 1
        if orde in capturas and orde in sen_pantalla:
            malos.append(f"{orde}: está en las dos listas")
        rutas = capturas.get(orde, []) + CAPTURA.findall(bloque)
        if orde in capturas and not all(existe(r) for r in capturas[orde]):
            malos.append(f"{orde}: su captura no existe")
        if orde not in sen_pantalla and not any(existe(r) for r in rutas):
            malos.append(f"{orde}: cumplida y sin captura de la app")
    return malos, vistas


def autotest() -> None:
    o = "## O-20260101-1 · a\nEstado: cumplida\n"
    t = "| O-20260101-1 | x | docs/capturas/a.png |\n"
    assert fallos(o, "", lambda r: True)[0], "sin captura tiene que fallar"
    assert fallos(o, t, lambda r: False)[0], "una captura que no existe tiene que fallar"
    assert not fallos(o, t, lambda r: True)[0]
    assert not fallos(o, "## Sin pantalla en la app\n| O-20260101-1 | regla |\n", lambda r: True)[0]


def main() -> int:
    autotest()
    malos, vistas = fallos(
        (RAIZ / "docs/ORDENES.md").read_text(encoding="utf-8"),
        (RAIZ / "docs/CAPTURAS_POR_ORDEN.md").read_text(encoding="utf-8"),
        lambda r: (RAIZ / r).is_file(),
    )
    if malos:
        print("FALLO (O-20261220-1): órdenes cumplidas sin enseñar en la app:")
        print("\n".join("  " + m for m in malos))
        return 1
    print(f"OK: {vistas} órdenes cumplidas, cada una con su captura o en la lista de las que no tienen pantalla.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
