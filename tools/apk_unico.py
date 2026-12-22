#!/usr/bin/env python3
"""F-20261222-2: el APK suelto de Android, con todas las voces dentro.

Un APK no admite más de 65535 ficheros (apksig no firma ZIP64) y la app, con
sus dos carpetas de voz, pasa de 79000. En Google Play no molesta: el módulo
base y el paquete de voz van separados. En un APK suelto, sí.

Parte del APK de `flutter build apk` (sin el paquete gallego y castellano) y:
  - agrupa assets/voice/*.m4a en bancos sin comprimir (banco_NN.bin) con su
    índice (banco.idx: nombre, banco, posición y tamaño);
  - añade assets/voice_pack/*.m4a, uno a uno y sin comprimir.
MainActivity.kt abre la grabación suelta y, si no está, la busca en el banco.

El resultado sale sin firmar: después van zipalign y apksigner. Antes de darlo
por bueno se relee entero: cada grabación tiene que salir idéntica.

    python3 tools/apk_unico.py entrada.apk salida.apk [carpeta_voice_pack]
    python3 tools/apk_unico.py --autotest
"""
from __future__ import annotations

import sys
import tempfile
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FA = "assets/flutter_assets/assets/"
VOZ = FA + "voice/"
PAQUETE = FA + "voice_pack/"
INDICE = VOZ + "banco.idx"
TOPE_FICHEROS = 65535
TOPE_BANCO = 48 * 1024 * 1024


def _info(nome: str, compresion: int) -> zipfile.ZipInfo:
    i = zipfile.ZipInfo(nome, (1981, 1, 1, 1, 1, 2))
    i.compress_type = compresion
    i.external_attr = 0o644 << 16
    return i


def _datos(ze: zipfile.ZipFile, i: zipfile.ZipInfo, voz: Path | None) -> bytes:
    # O-20261222-4: las voces inglesas salen de la carpeta, ya en Opus
    # (tools/voces_android.py), y no del APK, que se compiló antes de convertir.
    if voz and i.filename.startswith(VOZ) and i.filename.endswith(".m4a"):
        return (voz / i.filename[len(VOZ):]).read_bytes()
    return ze.read(i)


def _e_sinatura(nome: str) -> bool:
    return nome.startswith("META-INF/") and (
        nome.endswith((".SF", ".RSA", ".DSA", ".EC")) or nome == "META-INF/MANIFEST.MF"
    )


def construir(entrada: Path, saida: Path, paquete: Path, voz: Path | None = None) -> None:
    indice: list[str] = []
    banco = bytearray()
    n_banco = 0
    with zipfile.ZipFile(entrada) as ze, zipfile.ZipFile(
        saida, "w", zipfile.ZIP_STORED, allowZip64=False
    ) as zs:

        def pechar() -> None:
            nonlocal banco, n_banco
            if banco:
                zs.writestr(_info(f"{VOZ}banco_{n_banco:02d}.bin", zipfile.ZIP_STORED), bytes(banco))
                n_banco += 1
                banco = bytearray()

        for i in ze.infolist():
            if _e_sinatura(i.filename):
                continue
            datos = _datos(ze, i, voz)
            if i.filename.startswith(VOZ) and i.filename.endswith(".m4a"):
                if len(banco) + len(datos) > TOPE_BANCO:
                    pechar()
                indice.append(f"{i.filename[len(VOZ):]}\t{n_banco:02d}\t{len(banco)}\t{len(datos)}")
                banco += datos
            elif not i.filename.startswith(PAQUETE):
                zs.writestr(_info(i.filename, i.compress_type), datos)
        pechar()
        zs.writestr(_info(INDICE, zipfile.ZIP_DEFLATED), "\n".join(indice) + "\n")
        for f in sorted(paquete.glob("*.m4a")):
            zs.writestr(_info(PAQUETE + f.name, zipfile.ZIP_STORED), f.read_bytes())


def comprobar(entrada: Path, saida: Path, paquete: Path, voz: Path | None = None) -> list[str]:
    fallos: list[str] = []
    with zipfile.ZipFile(entrada) as ze, zipfile.ZipFile(saida) as zs:
        nomes = zs.namelist()
        if len(nomes) != len(set(nomes)):
            fallos.append("hay ficheros repetidos")
        if len(nomes) >= TOPE_FICHEROS:
            fallos.append(f"{len(nomes)} ficheros; un APK no admite {TOPE_FICHEROS}")
        for i in zs.infolist():
            if i.filename.endswith((".m4a", ".bin")) and i.filename.startswith((VOZ, PAQUETE)):
                if i.compress_type != zipfile.ZIP_STORED:
                    fallos.append(f"{i.filename}: comprimido, openFd no lo abre")
        donde = {}
        for lina in zs.read(INDICE).decode().splitlines():
            nome, b, pos, tam = lina.split("\t")
            donde[nome] = (b, int(pos), int(tam))
        bancos = {b: zs.read(f"{VOZ}banco_{b}.bin") for b in {v[0] for v in donde.values()}}
        voces = 0
        for i in ze.infolist():
            nome = i.filename
            if _e_sinatura(nome) or nome.startswith(PAQUETE):
                continue
            if nome.startswith(VOZ) and nome.endswith(".m4a"):
                voces += 1
                b, pos, tam = donde.get(nome[len(VOZ):], ("", 0, 0))
                sae = bancos[b][pos:pos + tam] if b else b""
            else:
                sae = zs.read(nome) if nome in zs.NameToInfo else None
            if sae != _datos(ze, i, voz):
                fallos.append(f"{nome}: falta o no es idéntico")
        ficheiros = sorted(paquete.glob("*.m4a"))
        for f in ficheiros:
            nome = PAQUETE + f.name
            if nome not in zs.NameToInfo or zs.read(nome) != f.read_bytes():
                fallos.append(f"{nome}: falta o no es idéntico")
        if not voces or not ficheiros:
            fallos.append("no hay grabaciones de entrada")
        print(f"{len(nomes)} ficheros · {voces} grabaciones en {len(bancos)} bancos · "
              f"{len(ficheiros)} del paquete de voz")
    return fallos


def autotest() -> int:
    with tempfile.TemporaryDirectory() as t:
        d = Path(t)
        (d / "vp").mkdir()
        (d / "vp" / "gl_1.m4a").write_bytes(b"galego")
        with zipfile.ZipFile(d / "a.apk", "w") as z:
            z.writestr(_info("classes.dex", zipfile.ZIP_DEFLATED), b"x" * 99)
            z.writestr(_info("META-INF/A.SF", zipfile.ZIP_DEFLATED), b"s")
            z.writestr(_info("META-INF/services/x", zipfile.ZIP_DEFLATED), b"s")
            for n in range(5):
                z.writestr(_info(f"{VOZ}en_{n}.m4a", zipfile.ZIP_STORED), bytes([n]) * (n + 1))
        global TOPE_BANCO
        antes, TOPE_BANCO = TOPE_BANCO, 6
        try:
            construir(d / "a.apk", d / "b.apk", d / "vp")
        finally:
            TOPE_BANCO = antes
        fallos = comprobar(d / "a.apk", d / "b.apk", d / "vp")
        with zipfile.ZipFile(d / "b.apk") as z:
            if "META-INF/A.SF" in z.namelist() or "META-INF/services/x" not in z.namelist():
                fallos.append("la firma vieja sigue o se perdió otro META-INF")
        # Una grabación que falta tiene que dar fallo.
        (d / "vp" / "gl_2.m4a").write_bytes(b"outra")
        if not comprobar(d / "a.apk", d / "b.apk", d / "vp"):
            fallos.append("no detecta una grabación que falta")
        kt = (RAIZ / "android/app/src/main/kotlin/com/earlify/descubreconlua/MainActivity.kt").read_text(encoding="utf-8")
        for peza in ("banco.idx", "banco_"):
            if peza not in kt:
                fallos.append(f"MainActivity.kt ya no lee {peza}")
    for f in fallos:
        print("FALLO: " + f)
    if not fallos:
        print("OK: el APK suelto agrupa las voces y no pierde ninguna.")
    return 1 if fallos else 0


def main() -> int:
    if sys.argv[1:] == ["--autotest"]:
        return autotest()
    entrada, saida = Path(sys.argv[1]), Path(sys.argv[2])
    paquete = Path(sys.argv[3]) if len(sys.argv) > 3 else RAIZ / "assets" / "voice_pack"
    voz = RAIZ / "assets" / "voice"
    construir(entrada, saida, paquete, voz)
    fallos = comprobar(entrada, saida, paquete, voz)
    for f in fallos[:20]:
        print("FALLO: " + f)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
