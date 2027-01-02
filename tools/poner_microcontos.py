#!/usr/bin/env python3
"""Lleva a la app los microcuentos y los cuentos de la biblioteca rehechos.

    python3 tools/poner_microcontos.py <fichero.json>

Las claves son «2_3.06» (curso y unidad) o «HIS-001». Se para si alguno
cambia lo que no puede cambiar: el id, las palabras y las frases de Lúa, o el
número de láminas.
"""
import json
import sys
from pathlib import Path

CONTIDO = Path(__file__).resolve().parent.parent / "assets/content"


def fixo(c: dict) -> list:
    """Lo que tiene que quedar igual que antes."""
    return [c.get("id"), c.get("palabrasDiana"), c.get("fraseLua"),
            [(la.get("lamina"), la.get("imaxe"), la.get("lua"), la.get("onomatopeia")) for la in c["laminas"]]]


def garda(ruta: Path, d) -> None:
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    novos = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    cambios, erros = {}, []
    for clave, novo in novos.items():
        if clave.startswith("HIS-"):
            for ruta in sorted((CONTIDO / "biblioteca").glob("his_*.json")):
                d = cambios.get(ruta) or json.loads(ruta.read_text(encoding="utf-8"))
                lista = d if isinstance(d, list) else next(v for v in d.values() if isinstance(v, list))
                i = next((i for i, c in enumerate(lista) if c["id"] == clave), None)
                if i is not None:
                    break
            else:
                erros.append(f"{clave}: no existe")
                continue
            vello = lista[i]
            lista[i] = novo
        else:
            curso, orde = clave.split(".")
            ruta = CONTIDO / f"unidades_mes/curso_{curso}/unidade.{orde}.json"
            d = json.loads(ruta.read_text(encoding="utf-8"))
            vello = d["microcuento"]
            d["microcuento"] = novo
        cambios[ruta] = d
        if fixo(vello) != fixo(novo):
            erros.append(f"{clave}: cambia el id, las palabras, la frase de Lúa o las láminas")
        if not all(novo.get("ensina", {}).get(k) for k in ("gl", "es")):
            erros.append(f"{clave}: falta lo que enseña")
    if erros:
        print("\n".join(erros))
        return 1
    for ruta, d in cambios.items():
        garda(ruta, d)
    print(f"{len(novos)} puestos en {len(cambios)} ficheros")
    return 0


if __name__ == "__main__":
    sys.exit(main())
