#!/usr/bin/env python3
"""F-20261217-3: el módulo base del AAB no puede pasar de lo que Play deja
descargar (500 MB comprimidos). Las grabaciones .m4a ya van comprimidas, así
que en el AAB pesan lo mismo que en disco; las de Android, en Opus, un tercio.

Suma lo que entra en el módulo base de Android: cada entrada de `assets:` de
pubspec.yaml que no tenga `platforms` o que incluya android. Falla por encima
de UMBRAL, que deja margen para el código, las librerías nativas y las voces
que vengan. El paquete android/voice_pack no cuenta: es de instalación y Play
lo descarga aparte. El tamaño real del AAB lo mide además ci.yml.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
# 440 y no 420 desde el 22/12/2026: el tope de 440 ya estaba escrito para el día
# en que todas las voces inglesas estuvieran grabadas, y ese día es hoy (81253 de
# 81253). ci.yml mide además el AAB de verdad y lo tumba a 450 MB.
UMBRAL = 440 * 1024 * 1024
# O-20261217-4: con las voces inglesas que aún faltan por sintetizar (van al
# módulo base) el total no puede pasar de aquí; ci.yml tumba el AAB real a 450 MB.
UMBRAL_PROYECTADO = 440 * 1024 * 1024


# O-20261222-4: desde el 22/12/2026 las voces van a Android en Opus, al 30 % del
# peso que tienen en el repositorio (medido con tools/voces_android.py --medir).
# Aquí se cuentan al 34 %, para que el error caiga del lado seguro.
OPUS = 0.34


def peso(f: Path) -> float:
    return f.stat().st_size * (OPUS if f.suffix == ".m4a" else 1)


def main() -> int:
    pub = yaml.safe_load((RAIZ / "pubspec.yaml").read_text(encoding="utf-8"))
    total = 0
    detalle: list[tuple[float, str]] = []
    for entrada in pub["flutter"].get("assets", []):
        if isinstance(entrada, dict):
            plataformas = entrada.get("platforms")
            if plataformas and "android" not in plataformas:
                continue
            ruta = entrada["path"]
        else:
            ruta = entrada
        p = RAIZ / ruta
        if p.is_dir():
            # Flutter no entra en subcarpetas: solo los ficheros de esta.
            n = sum(peso(f) for f in p.iterdir() if f.is_file())
        elif p.is_file():
            n = peso(p)
        else:
            n = 0
        total += n
        detalle.append((n, ruta))
    mb = total / 1024 / 1024
    # Las voces inglesas del corpus que todavía no existen irán a assets/voice
    # (módulo base): se estiman con el tamaño medio de las que ya hay.
    voz = RAIZ / "assets" / "voice"
    grabadas = {f.stem: peso(f) for f in voz.glob("*.m4a")}
    if grabadas:
        medio = sum(grabadas.values()) / len(grabadas)
        corpus = json.loads((RAIZ / "voice-corpus.json").read_text(encoding="utf-8"))["corpus"]
        faltan = sum(1 for e in corpus
                     if e["lang"] == "en" and e["id"] not in grabadas)
        proyectado = total + faltan * medio
        print(f"Proyección con {faltan} voces inglesas por sintetizar: "
              f"{proyectado / 1024 / 1024:.0f} MB (tope {UMBRAL_PROYECTADO // 1024 // 1024} MB).")
        if proyectado > UMBRAL_PROYECTADO:
            print("FALLO: con las voces inglesas que faltan el módulo base pasaría del tope; "
                  "mueve lo grande al paquete android/voice_pack.")
            return 1
    if total > UMBRAL:
        print(f"FALLO: el módulo base de Android lleva {mb:.0f} MB de assets, "
              f"más de {UMBRAL // 1024 // 1024} MB; Play no deja pasar de 500 MB.")
        for n, ruta in sorted(detalle, reverse=True)[:5]:
            print(f"  {n / 1024 / 1024:7.1f} MB  {ruta}")
        print("Lo grande va en el paquete de instalación android/voice_pack.")
        return 1
    print(f"OK: el módulo base de Android lleva {mb:.0f} MB de assets "
          f"(tope {UMBRAL // 1024 // 1024} MB).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
