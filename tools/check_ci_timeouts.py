#!/usr/bin/env python3
"""F-20261202-1 (O-20261202-1): ningún paso del CI puede colgarse sin límite.

Pasó tres veces en dos días: el paso «Comprobar el paquete de voz y el tamaño
de descarga» se quedó parado (en un run bueno tarda un minuto) hasta que el
job llegó a su techo de 40 minutos, y Frank tuvo que relanzar a mano. La
descarga de bundletool no tenía tiempo máximo ni reintento, y el paso no tenía
límite propio.

Este gate falla si, en .github/workflows/*.yml:
  - un job no tiene `timeout-minutes`;
  - un paso que usa la red o bundletool (curl, wget, apt-get, `java -jar`) no
    tiene su propio `timeout-minutes`;
  - una llamada a `curl` no lleva `--max-time` y `--retry`.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
# F-20261202-4: sdkmanager también descarga (el NDK llegó corrupto).
RED = re.compile(r"\b(curl|wget|apt-get|java\s+-jar|sdkmanager)\b")


def main() -> int:
    fallos: list[str] = []
    for wf in sorted((RAIZ / ".github" / "workflows").glob("*.yml")):
        d = yaml.safe_load(wf.read_text(encoding="utf-8")) or {}
        for nome_job, job in (d.get("jobs") or {}).items():
            if "timeout-minutes" not in job:
                fallos.append(f"{wf.name} · job «{nome_job}»: sin timeout-minutes")
            for i, paso in enumerate(job.get("steps") or []):
                run = paso.get("run") or ""
                nome = paso.get("name") or f"paso {i + 1}"
                if RED.search(run) and "timeout-minutes" not in paso:
                    fallos.append(f"{wf.name} · «{nome}»: usa la red o bundletool sin timeout-minutes")
                # Cada llamada a curl, con su continuación de línea incluida.
                for m in re.finditer(r"\bcurl\b((?:[^\n]*\\\n)*[^\n]*)", run):
                    orde = m.group(1)
                    for opcion in ("--max-time", "--retry"):
                        if opcion not in orde:
                            fallos.append(f"{wf.name} · «{nome}»: curl sin {opcion}")
    if fallos:
        print("FALLO (F-20261202-1): pasos del CI que pueden colgarse sin límite:")
        for f in fallos:
            print("  " + f)
        return 1
    print("OK: todos los jobs y los pasos de red del CI tienen su límite de tiempo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
