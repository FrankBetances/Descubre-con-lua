#!/usr/bin/env python3
"""F-20261209-1: el prompt vigente para Antigravity no pide nada en el
ordenador de Frank ni nada a mano.

Antigravity corre en el ordenador de Frank. Frank, 9/12/2026: «Yo no quiero
nada en mi ordenador, no quiero nada mano todo tiene que automatizarse». Falla
si el bloque del prompt vigente de docs/PROMPTS_ANTIGRAVITY.md (o el fichero
que se pase como argumento) manda instalar algo, correr gates, analyze o tests
en local, o lanzar un workflow a mano.
"""
import re
import sys
from pathlib import Path

PROMPTS = Path(__file__).resolve().parent.parent / "docs/PROMPTS_ANTIGRAVITY.md"
PROHIBIDO = (
    (r"\binstal(a|ar|e)\s+(flutter|xcode|el sdk|android studio|dart)", "manda instalar un SDK"),
    (r"\b(corre|correr|ejecuta|ejecutar|comprueba)\b[^.\n]{0,80}\ben local\b", "manda correr algo en local"),
    (r"\ben local\b[^.\n]{0,40}\b(gates|analyze|flutter test|tests)\b", "manda correr gates o tests en local"),
    (r"\bsolo con `?workflow_dispatch`?", "deja un workflow solo a mano"),
    (r"\blanza(r)?\s+a mano\b", "manda lanzar algo a mano"),
)


def texto() -> str:
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).read_text(encoding="utf-8")
    t = PROMPTS.read_text(encoding="utf-8")
    vigentes = re.findall(r"^## [^\n]*vigente[^\n]*\n(.*?)(?=^## |\Z)", t, re.M | re.S)
    bloques = [re.search(r"```text\n(.*?)```", v, re.S) for v in vigentes]
    return "\n".join(b.group(1) for b in bloques if b)


def main() -> int:
    t = texto()
    fallos = [f"{motivo}: «{m.group(0)}»" for patron, motivo in PROHIBIDO
              for m in [re.search(patron, t, re.I)] if m]
    if fallos:
        print("FALLO (F-20261209-1, nada en el ordenador de Frank ni a mano):\n  " + "\n  ".join(fallos))
        return 1
    print("OK: el prompt vigente no pide nada en el ordenador de Frank ni a mano.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
