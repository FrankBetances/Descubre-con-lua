#!/usr/bin/env python3
"""F-20261202-2 (O-20261202-2): lo que se toca se prueba tocándolo.

Pasó el 01/12/2026: las cuatro tarjetas de los caminos de Estimulación solo se
marcaban al tocarlas y su contenido quedaba fuera de la pantalla. Los tests de
Claude Code miraban el orden de los bloques, no qué pasa al tocar. Frank: «una
selección por seleccionar es una tontería».

Este gate mira cada elemento tocable con clave (InkWell, GestureDetector,
botones, ChoiceChip, ListTile…) que un cambio AÑADE o MODIFICA en lib/, y
falla si ningún test de test/ lo pulsa (`tap(` con esa clave). Que el test
exija además que su destino aparezca en pantalla es la regla 1d de CLAUDE.md
(«Lo que se toca se prueba tocándolo»); este gate garantiza al menos que el
toque se ensaya.

La base es origin/main (o, sin ella, el último commit de main que haya): en el
pre-push se comparan los cambios que se van a empujar. Sin historia (CI con
clon superficial) se salta y lo dice, como check_registro_commits.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TOCABLE = re.compile(
    r"\b(InkWell|GestureDetector|ElevatedButton|OutlinedButton|TextButton|"
    r"FilledButton|IconButton|ChoiceChip|FilterChip|ActionChip|ListTile|"
    r"InkResponse)\b")
CLAVE = re.compile(r"""(?:Value)?Key\(\s*['"]([^'"$]+)""")
ACCION = re.compile(r"\b(onTap|onPressed|onSelected|onChanged)\s*:")


def git(*a: str) -> str | None:
    r = subprocess.run(["git", *a], cwd=RAIZ, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def base() -> str | None:
    for ref in ("origin/main", "main"):
        b = git("merge-base", "HEAD", ref)
        if b:
            return b.strip()
    return None


def claves_tocables_cambiadas(b: str) -> dict[str, str]:
    """Claves de elementos tocables en las líneas añadidas o cambiadas."""
    out: dict[str, str] = {}
    diff = git("diff", "-U12", b, "--", "lib/") or ""
    fichero = ""
    trozo: list[tuple[bool, str]] = []

    def revisar() -> None:
        # Una clave cuenta si su línea es nueva y, en el mismo trozo cercano,
        # hay un widget tocable y una acción de toque.
        for i, (nova, linea) in enumerate(trozo):
            if not nova:
                continue
            for m in CLAVE.finditer(linea):
                ventana = " ".join(l for _, l in trozo[max(0, i - 12):i + 12])
                if TOCABLE.search(ventana) and ACCION.search(ventana):
                    out.setdefault(m.group(1), fichero)

    for linea in diff.splitlines():
        if linea.startswith("+++ b/"):
            revisar()
            trozo = []
            fichero = linea[6:]
        elif linea.startswith("@@"):
            revisar()
            trozo = []
        elif linea.startswith("+") and not linea.startswith("+++"):
            trozo.append((True, linea[1:]))
        elif linea.startswith(" "):
            trozo.append((False, linea[1:]))
    revisar()
    out.update(_callbacks_cambiados(diff))
    return out


def _callbacks_cambiados(diff: str) -> dict[str, str]:
    """Una línea añadida que cambia lo que hace un toque (`onAlgo: …`) en la
    llamada a un componente propio (`_Cuadricula(…)`): cuentan las claves
    tocables de ese componente, aunque la clave no esté en la línea cambiada.
    Así se ve el caso que hubo: el toque de las tarjetas cambió en la llamada
    y la tarjeta, con su clave, vive en otra clase."""
    out: dict[str, str] = {}
    fichero = ""
    previas: list[str] = []
    for linea in diff.splitlines():
        if linea.startswith("+++ b/"):
            fichero, previas = linea[6:], []
            continue
        if linea.startswith("@@"):
            previas = []
            continue
        texto = linea[1:] if linea[:1] in "+ " else ""
        if linea.startswith("+") and re.search(r"\bon[A-Z]\w*\s*:", texto):
            for anterior in reversed(previas[-25:]):
                m = re.search(r"\b(_?[A-Z]\w+)\(", anterior)
                if m:
                    out.update(_claves_tocables_da_clase(fichero, m.group(1)))
                    break
        previas.append(texto)
    return out


def _claves_tocables_da_clase(fichero: str, clase: str) -> dict[str, str]:
    ruta = RAIZ / fichero
    if not ruta.exists():
        return {}
    fonte = ruta.read_text(encoding="utf-8")
    i = fonte.find(f"class {clase} ")
    if i < 0:
        return {}
    j = fonte.find("\nclass ", i + 1)
    corpo = fonte[i:j if j > 0 else len(fonte)]
    if not (TOCABLE.search(corpo) and ACCION.search(corpo)):
        return {}
    return {m.group(1): fichero for m in CLAVE.finditer(corpo)
            if re.search(r"InkWell|Button|Chip|GestureDetector|ListTile",
                         corpo[max(0, m.start() - 400):m.start() + 50])}


def main() -> int:
    b = base()
    if b is None:
        print("OK (sin historia): no hay main con que comparar; se salta.")
        return 0
    claves = claves_tocables_cambiadas(b)
    tests = "\n".join(
        p.read_text(encoding="utf-8", errors="ignore")
        for p in (RAIZ / "test").rglob("*.dart"))
    sen_toque = []
    for clave, fichero in sorted(claves.items()):
        # El test pulsa la clave: tap( ... 'clave …  (en la misma orden o
        # guardada antes en una variable que luego se pulsa).
        if clave not in tests:
            sen_toque.append((clave, fichero))
            continue
        usado = False
        for m in re.finditer(re.escape(clave), tests):
            ventana = tests[m.start():m.start() + 1500]
            # `tocar(` es el ayudante de los tests que baja hasta la clave y
            # hace el `tap(`.
            if "tap(" in ventana or "tocar(" in ventana:
                usado = True
                break
        if not usado:
            sen_toque.append((clave, fichero))
    if sen_toque:
        print("FALLO (F-20261202-2): elementos que se tocan y ningún test toca:")
        for clave, fichero in sen_toque:
            print(f"  {fichero}: «{clave}»")
        print("Cada uno necesita un test que lo pulse y exija que su destino "
              "aparezca en pantalla (CLAUDE.md, regla 1d).")
        return 1
    print(f"OK: los {len(claves)} elementos tocables cambiados desde main "
          "tienen un test que los pulsa.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
