#!/usr/bin/env python3
"""O-20261222-5: quita del AAB los símbolos de depuración y lo vuelve a firmar.

Son 44 MB que Google Play cuenta en el tope de subida y que nunca llegan al
móvil: solo sirven para leer fallos de las librerías nativas en Play Console.
Flutter obliga a que estén al compilar, por eso se quitan después. Lo demás se
relee y tiene que ser idéntico, byte a byte. Repetirlo no cambia nada.

    python3 tools/aab_sin_simbolos.py app-release.aab [android/key.properties]
    python3 tools/aab_sin_simbolos.py --autotest
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

SIMBOLOS = "BUNDLE-METADATA/com.android.tools.build.debugsymbols/"


def _sobra(nome: str) -> bool:
    return nome.startswith(SIMBOLOS) or (
        nome.startswith("META-INF/") and nome.count("/") == 1
        and nome.endswith((".SF", ".RSA", ".DSA", ".EC", "MANIFEST.MF")))


def quitar(aab: Path) -> int:
    """Reescribe el AAB sin símbolos ni firma. Devuelve los bytes quitados."""
    with zipfile.ZipFile(aab) as ze:
        fora = sum(i.compress_size for i in ze.infolist() if i.filename.startswith(SIMBOLOS))
        if not fora:
            return 0
        novo = aab.with_suffix(".novo")
        with zipfile.ZipFile(novo, "w", allowZip64=True) as zs:
            for i in ze.infolist():
                if not _sobra(i.filename):
                    zs.writestr(i, ze.read(i), i.compress_type)
        with zipfile.ZipFile(novo) as zs:
            antes = [i for i in ze.infolist() if not _sobra(i.filename)]
            despois = zs.infolist()
            iguais = [(i.filename, i.CRC, i.file_size) for i in antes] == [
                (i.filename, i.CRC, i.file_size) for i in despois]
            if not iguais or zs.testzip():
                raise SystemExit("FAIL: el AAB sin símbolos no es idéntico en lo demás")
    os.replace(novo, aab)
    return fora


def asinar(aab: Path, props: Path) -> None:
    p = dict(x.strip().split("=", 1) for x in props.read_text(encoding="utf-8").splitlines() if "=" in x)
    clave = Path(p["storeFile"])
    if not clave.is_absolute():
        clave = props.parent / "app" / clave
    entorno = {**os.environ, "CLAVE_ALMACEN": p["storePassword"], "CLAVE_CHAVE": p["keyPassword"]}
    subprocess.run(["jarsigner", "-keystore", str(clave), "-storepass:env", "CLAVE_ALMACEN",
                    "-keypass:env", "CLAVE_CHAVE", "-digestalg", "SHA-256", "-sigalg",
                    "SHA256withRSA", str(aab), p["keyAlias"]],
                   check=True, env=entorno, stdout=subprocess.DEVNULL)
    r = subprocess.run(["jarsigner", "-verify", str(aab)], capture_output=True, text=True)
    if "jar verified" not in r.stdout:
        raise SystemExit("FAIL: la firma del AAB no se verifica")


def autotest() -> int:
    with tempfile.TemporaryDirectory() as t:
        a = Path(t) / "a.aab"
        with zipfile.ZipFile(a, "w") as z:
            z.writestr("base/voz.m4a", b"voz")
            z.writestr(SIMBOLOS + "x86_64/libapp.so.sym", b"s" * 500)
            z.writestr("META-INF/A.SF", b"f")
            z.writestr("base/root/META-INF/services/x", b"s")
        assert quitar(a) > 0
        with zipfile.ZipFile(a) as z:
            assert z.namelist() == ["base/voz.m4a", "base/root/META-INF/services/x"]
            assert z.read("base/voz.m4a") == b"voz"
        assert quitar(a) == 0
    print("OK: aab_sin_simbolos")
    return 0


def main() -> int:
    if sys.argv[1:] == ["--autotest"]:
        return autotest()
    aab = Path(sys.argv[1])
    props = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("android/key.properties")
    fora = quitar(aab)
    if not fora:
        print("OK: el AAB ya no lleva símbolos")
        return 0
    if props.exists():
        asinar(aab, props)
    print(f"OK: quitados {fora / 1e6:.1f} MB de símbolos; el AAB pesa {aab.stat().st_size / 1e6:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
