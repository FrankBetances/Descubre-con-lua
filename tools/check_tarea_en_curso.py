#!/usr/bin/env python3
"""F-20261221-2: una tarea cada vez. Orden de Frank del 21/12/2026: «no puedes
pasar a una tarea sin haber finalizado la siguiente es obligatorio, si no pon
algún Hook pero está prohibido que siga pasando».

docs/PENDIENTES.md lleva una línea «En curso: O-AAAAMMDD-N», la orden que se
está cerrando. Este gate falla:
- si esa línea falta o la orden no existe en docs/ORDENES.md;
- con --mensaje FICHERO (lo llama tools/git-hooks/commit-msg): si el mensaje del
  commit no nombra la orden en curso;
- si la línea «En curso» cambia respecto al último commit y la orden que se
  deja no está «Estado: cumplida».

    python3 tools/check_tarea_en_curso.py
    python3 tools/check_tarea_en_curso.py --mensaje .git/COMMIT_EDITMSG
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PEND = RAIZ / "docs/PENDIENTES.md"
ORD = RAIZ / "docs/ORDENES.md"


def en_curso(texto: str) -> str | None:
    m = re.search(r"^En curso: (O-\d{8}-\d+)\s*$", texto, re.M)
    return m.group(1) if m else None


def estado(orden: str) -> str | None:
    t = ORD.read_text(encoding="utf-8")
    m = re.search(rf"^## {re.escape(orden)} .*?\n\s*Estado: ([^\n]+)", t, re.M | re.S)
    return m.group(1).strip() if m else None


def main() -> int:
    actual = en_curso(PEND.read_text(encoding="utf-8"))
    if not actual:
        print("ALTO (F-20261221-2): docs/PENDIENTES.md no dice qué orden está «En curso:».")
        return 1
    if estado(actual) is None:
        print(f"ALTO (F-20261221-2): la orden en curso {actual} no está en docs/ORDENES.md.")
        return 1
    try:
        antes = subprocess.run(["git", "show", "HEAD:docs/PENDIENTES.md"], cwd=RAIZ,
                               capture_output=True, text=True, check=True).stdout
        previa = en_curso(antes)
    except subprocess.CalledProcessError:
        previa = None
    if previa and previa != actual and estado(previa) != "cumplida":
        print(f"ALTO (F-20261221-2): se pasa de {previa} a {actual} sin que {previa} esté cumplida.")
        return 1
    if "--mensaje" in sys.argv:
        msg = Path(sys.argv[sys.argv.index("--mensaje") + 1]).read_text(encoding="utf-8")
        nombradas = {previa, actual} - {None}
        if not any(o in msg for o in nombradas):
            print(f"ALTO (F-20261221-2): el commit no nombra la orden en curso, {actual}. "
                  "Una tarea cada vez: termina esa antes de tocar otra.")
            return 1
    print(f"OK: una tarea cada vez; en curso {actual}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
