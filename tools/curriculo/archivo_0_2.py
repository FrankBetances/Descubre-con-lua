"""Las palabras nacidas en 0-2 que viven en las listas de otra edad.

Hasta el 20/12/2026 eran las apartadas de las listas de 2-6 (O-20261220-2).
Desde O-20261220-3 todas vuelven a las listas; las frases de varias palabras
nacidas en 0-2 viven en 3-4 años porque las listas de 0-2 no llevan frases,
pero las unidades, lecciones y cuentos de 0-2 las siguen usando como antes.
"""
import json
from pathlib import Path

ARCHIVO = Path(__file__).resolve().parent / "archivo_palabras_fuera_de_edad.json"
REGISTRO = Path(__file__).resolve().parent / "palabras_devueltas_20261220.json"


# O-20261222-6: estas cuatro salieron de 0 a 2 años por orden de Frank; no
# vuelven a sus cuentos, unidades ni lecciones.
SALIERON_DE_0_2 = {
    "0_2.setembro.s1.greet", "0_2.setembro.s4.comfortable",
    "0_2.novembro.s1.discover", "0_2.febreiro.s3.surprising",
}


def entradas() -> list[dict]:
    out = []
    if ARCHIVO.exists():
        out += [p for v in json.loads(ARCHIVO.read_text(encoding="utf-8")).values()
                for p in v if p["id"].startswith("0_2.")]
    if REGISTRO.exists():
        r = json.loads(REGISTRO.read_text(encoding="utf-8"))
        out += [p for p in r["entradas"] if p["id"].startswith("0_2.")
                and r["destinos"].get(p["id"], ["curso_0_2"])[0] != "curso_0_2"]
    return [p for p in out if p["id"] not in SALIERON_DE_0_2]
