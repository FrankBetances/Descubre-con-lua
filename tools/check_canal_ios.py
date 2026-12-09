#!/usr/bin/env python3
"""Gate O-20261209-1 (T2): el canal com.earlify.descubreconlua/audio tiene los
mismos métodos en iOS que en Android.

Falla si, existiendo ios/, un método que MainActivity.kt atiende («"x" ->») no
lo atiende AppDelegate.swift («case "x"»), o al revés, o si Swift no devuelve
los mismos códigos de error (EMPTY_ASSET, ASSET_UNAVAILABLE) ni avisa con
onCompleted. Sin el canal en iOS, la app sale muda y no guarda premios,
progreso ni crianzas.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
KT = RAIZ / "android/app/src/main/kotlin/com/earlify/descubreconlua/MainActivity.kt"
SW = RAIZ / "ios/Runner/AppDelegate.swift"


def main() -> int:
    if not (RAIZ / "ios").is_dir():
        print("OK: sin ios/, nada que comprobar")
        return 0
    kt, sw = KT.read_text(encoding="utf-8"), SW.read_text(encoding="utf-8")
    android = set(re.findall(r'^\s*"(\w+)" ->', kt, re.M))
    ios = set()
    for grupo in re.findall(r'^\s*case ((?:"\w+"(?:,\s*)?)+):', sw, re.M):
        ios.update(re.findall(r'"(\w+)"', grupo))
    fallos = []
    if not android:
        fallos.append("no encuentro los métodos del canal en MainActivity.kt")
    if android - ios:
        fallos.append("faltan en iOS: " + ", ".join(sorted(android - ios)))
    if ios - android:
        fallos.append("sobran en iOS (no existen en Android): " + ", ".join(sorted(ios - android)))
    for clave in ("com.earlify.descubreconlua/audio", "EMPTY_ASSET", "ASSET_UNAVAILABLE",
                  '"onCompleted"', "isExcludedFromBackup"):
        if clave in kt or clave == "isExcludedFromBackup":
            if clave not in sw:
                fallos.append(f"AppDelegate.swift no lleva {clave}")
    if fallos:
        print("FALLO (canal de audio iOS ≠ Android):\n  " + "\n  ".join(fallos))
        return 1
    print(f"OK: canal de audio con los mismos {len(android)} métodos en iOS y Android: "
          + ", ".join(sorted(android)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
