#!/usr/bin/env python3
"""F-20261218-2: lo terminado no puede quedarse más de 24 horas fuera de main.

Frank compila main. Si el trabajo vive en una rama claude/*, Frank no lo ve ni en
Android ni en TestFlight. Este gate falla (run rojo, aviso a Frank por correo de
GitHub) cuando una rama claude/* activa (con commits de los últimos 7 días) tiene
commits que no están en main y el más viejo de ellos pasa de 24 horas.

Solo biblioteca estándar. Necesita el historial completo (fetch-depth: 0).
"""
import subprocess
import sys
import time

LIMITE_HORAS = 24
ACTIVA_DIAS = 7


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def main() -> int:
    git("fetch", "--quiet", "origin", "+refs/heads/*:refs/remotes/origin/*")
    ahora = time.time()
    ramas = [r.strip() for r in git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/claude/").splitlines() if r.strip()]
    fallos = []
    for rama in ramas:
        fechas = [int(x) for x in git("log", "--format=%ct", f"origin/main..{rama}").split()]
        if not fechas:
            continue
        if ahora - max(fechas) > ACTIVA_DIAS * 86400:
            continue  # rama abandonada: no es trabajo en curso
        horas = (ahora - min(fechas)) / 3600
        if horas > LIMITE_HORAS:
            fallos.append(f"{rama}: {len(fechas)} commits fuera de main, el más viejo de hace {horas:.0f} h")
    if fallos:
        print("FALLO F-20261218-2: hay trabajo terminado que Frank no ve porque no está en main:")
        for f in fallos:
            print("  - " + f)
        print("Súbelo con bash tools/subir_a_main.sh o di a Frank en la primera línea qué lo bloquea.")
        return 1
    print(f"OK: ninguna rama claude/* activa lleva más de {LIMITE_HORAS} h fuera de main ({len(ramas)} ramas miradas).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
