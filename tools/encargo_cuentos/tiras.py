#!/usr/bin/env python3
"""Junta las capturas de las páginas de cada cuento en una tira.

    python3 tools/encargo_cuentos/tiras.py <carpeta con NNN_lingua_pagina.png>
"""
import sys
from collections import defaultdict
from pathlib import Path

from PIL import Image

SAIDA = Path(__file__).resolve().parents[2] / "docs/capturas/cuentos"


def main() -> int:
    SAIDA.mkdir(parents=True, exist_ok=True)
    por = defaultdict(list)
    for f in Path(sys.argv[1]).glob("*.png"):
        n, lingua, p = f.stem.split("_")
        por[n, lingua].append((int(p), f))
    for (n, lingua), fs in sorted(por.items()):
        ims = [Image.open(f).convert("RGB") for _, f in sorted(fs)]
        t = Image.new("RGB", (sum(i.width + 6 for i in ims), max(i.height for i in ims)), "white")
        x = 0
        for i in ims:
            t.paste(i, (x, 0))
            x += i.width + 6
        t.save(SAIDA / f"{n}-{lingua}.webp", quality=70)
    print(f"{len(por)} tiras en {SAIDA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
