#!/usr/bin/env python3
"""F-20261221-3: docs/PENDIENTES.md nombra TODAS las órdenes abiertas de
docs/ORDENES.md. «Termina todas las tareas pendientes» es todo lo abierto,
no un trozo de la lista. Falla si una orden abierta no sale en PENDIENTES."""
import re, sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
ordenes = (raiz / "docs/ORDENES.md").read_text(encoding="utf-8")
pend = (raiz / "docs/PENDIENTES.md").read_text(encoding="utf-8")
abiertas = []
for bloque in re.split(r"(?m)^## ", ordenes)[1:]:
    m = re.match(r"(O-\d{8}-\d+)", bloque)
    if m and re.search(r"(?m)^Estado: abierta", bloque):
        abiertas.append(m.group(1))
faltan = [o for o in abiertas if not re.search(re.escape(o) + r"\b", pend)]
if faltan:
    print("FALLO: órdenes abiertas que no están en docs/PENDIENTES.md: " + ", ".join(faltan))
    sys.exit(1)
print(f"OK: las {len(abiertas)} órdenes abiertas están en docs/PENDIENTES.md.")
