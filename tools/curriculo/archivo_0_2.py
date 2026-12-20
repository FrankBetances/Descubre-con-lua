"""Las palabras nacidas en 0-2 que estaban en listas de 2-6 y salieron de
ellas por ser de otra edad (O-20261220-2). Siguen siendo de 0-2: las unidades,
lecciones y cuentos de 0-2 las usan igual que antes. Las de 2-6 archivadas no
vuelven a ningún sitio."""
import json
from pathlib import Path

ARCHIVO = Path(__file__).resolve().parent / "archivo_palabras_fuera_de_edad.json"


def entradas() -> list[dict]:
    if not ARCHIVO.exists():
        return []
    return [p for v in json.loads(ARCHIVO.read_text(encoding="utf-8")).values()
            for p in v if p["id"].startswith("0_2.")]
