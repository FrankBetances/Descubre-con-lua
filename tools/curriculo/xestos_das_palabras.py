#!/usr/bin/env python3
"""F-20261225-7: pone en las listas del banco (assets/content/tpr/) el gesto
propio de tools/xestos_das_palabras.txt: donde falta o es de relleno, y donde la
tabla nombra el curso.

Uso: python3 tools/curriculo/xestos_das_palabras.py [--check]"""
from __future__ import annotations

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools"))
from xestos import e_recheo, norma, ou_falta, taboa  # noqa: E402


def main() -> int:
    check, mal, n = "--check" in sys.argv, [], 0
    for f in sorted((RAIZ / "assets/content/tpr").glob("*/*.json")):
        curso, orix = f.parent.name.removeprefix("curso_"), f.read_text(encoding="utf-8")
        d, cambio = json.loads(orix), False
        for s in d.get("semanas") or []:
            for w in s.get("palabras") or []:
                propio = taboa().get((curso, norma(w["en"])))
                if not propio and e_recheo(w.get("tprAction")):
                    propio = ou_falta(w["en"])
                if propio and w.get("tprAction") != propio:
                    w["tprAction"], cambio, n = dict(propio), True, n + 1
        if cambio:
            mal.append(f"{curso}/{f.name}")
            if not check:
                f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + ("\n" if orix.endswith("\n") else ""), encoding="utf-8")
    if check and mal:
        print(f"FALLO: {n} gestos sin poner en {', '.join(mal)} → python3 tools/curriculo/xestos_das_palabras.py")
        return 1
    print(f"OK: listas con su gesto propio ({n} cambiados)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
