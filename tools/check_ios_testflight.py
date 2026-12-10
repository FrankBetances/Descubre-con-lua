#!/usr/bin/env python3
"""F-20261210-1 (O-20261209-1): cambiar solo el flujo de TestFlight no sube un build.

El 10/12/2026 Claude Code cambió ios-testflight.yml para compilar en macos-26 y
ese push subió el build 7 a TestFlight sin que Frank lo pidiera, porque el flujo
se disparaba con cualquier cambio de su propio fichero.

Falla si, en ios-testflight.yml, la ruta del propio flujo dispara el build:
tiene que ir seguida de su negación `!.github/workflows/ios-testflight.yml`.
"""
from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TF = RAIZ / ".github/workflows/ios-testflight.yml"
RUTA = ".github/workflows/ios-testflight.yml"


def main() -> int:
    t = TF.read_text(encoding="utf-8")
    pos, neg = t.find(f"- '{RUTA}'"), t.find(f"- '!{RUTA}'")
    if pos != -1 and (neg == -1 or neg < pos):
        print("ERROR: ios-testflight.yml sube un build a TestFlight cuando solo cambia el flujo "
              f"(falta «- '!{RUTA}'» después de la ruta positiva)")
        return 1
    print("OK: tocar solo el flujo de TestFlight no sube ningún build.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
