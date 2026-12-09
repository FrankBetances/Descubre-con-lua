#!/usr/bin/env python3
"""Gate O-20261209-1 (T1): el proyecto iOS dice lo mismo que la privacidad.

Falla si, existiendo ios/:
  - el bundle no es com.earlify.descubreconlua (D1, decidido por Frank el
    9/12/2026) en las tres configuraciones de Runner;
  - falta ITSAppUsesNonExemptEncryption o no es false (D2);
  - aparece UIBackgroundModes (la voz no suena con la pantalla apagada);
  - aparece NSAppTransportSecurity, NSAllowsArbitraryLoads o cualquier clave
    de red o de localización: la app no tiene red;
  - aparece una descripción de uso de cámara, micrófono, fotos o voz mientras
    iOS no tenga RA (D4);
  - el icono de 1024 px tiene canal alfa (App Store lo rechaza).
Sin ios/ (la rama main de Android), no comprueba nada y sale en verde.
"""
from __future__ import annotations

import plistlib
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
IOS = RAIZ / "ios"
BUNDLE = "com.earlify.descubreconlua"
PROHIBIDAS = (
    "UIBackgroundModes",
    "NSAppTransportSecurity",
    "NSAllowsArbitraryLoads",
    "NSLocalNetworkUsageDescription",
    "NSBonjourServices",
    "NSLocationWhenInUseUsageDescription",
    "NSLocationAlwaysAndWhenInUseUsageDescription",
    "NSCameraUsageDescription",
    "NSMicrophoneUsageDescription",
    "NSSpeechRecognitionUsageDescription",
    "NSPhotoLibraryUsageDescription",
    "NSPhotoLibraryAddUsageDescription",
    "NSUserTrackingUsageDescription",
)


def main() -> int:
    if not IOS.is_dir():
        print("OK: sin ios/, nada que comprobar")
        return 0
    fallos: list[str] = []

    pbx = (IOS / "Runner.xcodeproj" / "project.pbxproj").read_text(encoding="utf-8")
    ids = re.findall(r"PRODUCT_BUNDLE_IDENTIFIER = ([^;]+);", pbx)
    runner = [i for i in ids if not i.endswith(".RunnerTests")]
    if len(runner) != 3 or any(i != BUNDLE for i in runner):
        fallos.append(f"bundle de Runner {runner}, se espera {BUNDLE} en Debug, Release y Profile")
    if any(i != f"{BUNDLE}.RunnerTests" for i in ids if i.endswith(".RunnerTests")):
        fallos.append("bundle de RunnerTests distinto de " + BUNDLE + ".RunnerTests")

    plist = plistlib.loads((IOS / "Runner" / "Info.plist").read_bytes())
    if plist.get("ITSAppUsesNonExemptEncryption") is not False:
        fallos.append("ITSAppUsesNonExemptEncryption debe existir y ser false (D2)")
    for clave in PROHIBIDAS:
        if clave in plist:
            fallos.append(f"Info.plist lleva {clave}: la app no tiene red, ni segundo plano, ni RA en iOS")
    if plist.get("CFBundleDisplayName") != "Descubre con Lúa":
        fallos.append("CFBundleDisplayName debe ser «Descubre con Lúa»")
    if not {"gl", "es"} <= set(plist.get("CFBundleLocalizations", [])):
        fallos.append("CFBundleLocalizations debe declarar gl y es")

    icono = IOS / "Runner" / "Assets.xcassets" / "AppIcon.appiconset" / "Icon-App-1024x1024@1x.png"
    try:
        from PIL import Image

        with Image.open(icono) as im:
            if im.size != (1024, 1024) or im.mode != "RGB":
                fallos.append(f"icono 1024 en {im.size} {im.mode}: debe ser 1024×1024 RGB sin alfa")
    except ImportError:
        fallos.append("falta Pillow para comprobar el icono")
    except FileNotFoundError:
        fallos.append("falta el icono de 1024 px")

    if fallos:
        for f in fallos:
            print("FALLO:", f)
        return 1
    print(f"OK: ios/ con bundle {BUNDLE}, sin red, sin segundo plano, sin RA y con icono sin alfa")
    return 0


if __name__ == "__main__":
    sys.exit(main())
