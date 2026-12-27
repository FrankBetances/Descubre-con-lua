#!/usr/bin/env python3
"""O-20261227-5: las voces gallegas y castellanas del AAB, agrupadas en bancos.

Son más de 55.000 ficheros de unos 4 KB, y cada uno paga su sitio en el índice
del paquete y en la firma. Al compilar Android, en la COPIA del servidor y después
de tools/voces_android.py, este script las junta en unos pocos ficheros
(banco_NN.bin) con su índice (banco.idx: nombre, banco, posición y tamaño), como
ya hacen el iPhone (tools/voces_ios.py) y el APK (tools/apk_unico.py). El sonido
no cambia ni en un byte y no falta ninguna. MainActivity.kt las lee de ahí.

    python3 tools/bancos_android.py --agrupar [assets/voice_pack]  # solo en GitHub
    python3 tools/bancos_android.py --comprobar app.aab [dispositivos.apks]
    python3 tools/bancos_android.py --autotest
"""
from __future__ import annotations

import hashlib
import io
import os
import sys
import tempfile
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PAQUETE = RAIZ / "assets" / "voice_pack"
SOLTAS = RAIZ / "build" / "voice_pack_soltas"
TOPE_BANCO = 48 * 1024 * 1024
DENTRO = "assets/voice_pack/"


def agrupar(paquete: Path, soltas: Path) -> int:
    """Escribe los bancos en [paquete] y aparta las sueltas en [soltas]."""
    voces = sorted(paquete.glob("*.m4a"))
    if not voces:
        raise SystemExit(f"FALLO: no hay voces en {paquete}")
    soltas.mkdir(parents=True, exist_ok=True)
    indice, banco, n = [], bytearray(), 0
    for f in voces:
        d = f.read_bytes()
        if banco and len(banco) + len(d) > TOPE_BANCO:
            (paquete / f"banco_{n:02d}.bin").write_bytes(banco)
            banco, n = bytearray(), n + 1
        indice.append(f"{f.name}\t{n:02d}\t{len(banco)}\t{len(d)}")
        banco += d
    (paquete / f"banco_{n:02d}.bin").write_bytes(banco)
    (paquete / "banco.idx").write_text("\n".join(indice) + "\n", encoding="utf-8")
    for f in voces:
        os.replace(f, soltas / f.name)
    return len(voces)


def _do_paquete(z: zipfile.ZipFile) -> dict[str, zipfile.ZipInfo]:
    return {i.filename.split(DENTRO)[1]: i for i in z.infolist() if DENTRO in i.filename}


def comprobar(aab: Path, soltas: Path, apks: Path | None = None) -> list[str]:
    """Cada grabación sale del AAB idéntica a la suelta, y en el móvil los bancos
    van sin comprimir, que es como los abre openFd."""
    fallos = []
    with zipfile.ZipFile(aab) as z:
        p = _do_paquete(z)
        if "banco.idx" not in p:
            return ["el AAB no lleva el índice de los bancos"]
        donde = [linea.split("\t") for linea in z.read(p["banco.idx"]).decode().splitlines()]
        bancos = {b: z.read(p[f"banco_{b}.bin"]) for b in {x[1] for x in donde}}
    vistas = set()
    for nome, b, pos, tam in donde:
        vistas.add(nome)
        f = soltas / nome
        if not f.exists() or f.read_bytes() != bancos[b][int(pos):int(pos) + int(tam)]:
            fallos.append(f"{nome}: no es idéntica")
    faltan = {f.name for f in soltas.glob("*.m4a")} - vistas
    fallos += [f"{x}: falta en el AAB" for x in sorted(faltan)]
    if apks and not fallos:
        vistos = set()
        with zipfile.ZipFile(apks) as z:
            for nome in z.namelist():
                if not nome.endswith(".apk") or "voice_pack" not in nome:
                    continue
                with zipfile.ZipFile(io.BytesIO(z.read(nome))) as a:
                    for k, i in _do_paquete(a).items():
                        if k.endswith(".bin"):
                            vistos.add(k)
                            if i.compress_type != zipfile.ZIP_STORED:
                                fallos.append(f"{nome}: {k} va comprimido y openFd no lo abre")
        if vistos != {f"banco_{b}.bin" for b in bancos}:
            fallos.append(f"en el móvil hay {len(vistos)} bancos y son {len(bancos)}")
    return fallos


def autotest() -> int:
    with tempfile.TemporaryDirectory() as t:
        paq, sol = Path(t) / "voice_pack", Path(t) / "soltas"
        paq.mkdir()
        for i in range(40):
            (paq / f"gl_{i:02d}.m4a").write_bytes(hashlib.sha256(bytes([i])).digest() * (i + 1))
        assert agrupar(paq, sol) == 40
        assert not list(paq.glob("*.m4a")) and len(list(sol.glob("*.m4a"))) == 40

        def paquete(modo: int, cambia: bytes | None = None) -> Path:
            sale = Path(t) / "x.aab"
            with zipfile.ZipFile(sale, "w", modo) as z:
                for f in paq.iterdir():
                    d = f.read_bytes()
                    if cambia and f.suffix == ".bin":
                        d = cambia + d[1:]
                    z.writestr("voice_pack/assets/flutter_assets/assets/voice_pack/" + f.name, d)
            return sale

        def apks(modo: int) -> Path:
            sale = Path(t) / "x.apks"
            dentro = paquete(modo).read_bytes()
            with zipfile.ZipFile(sale, "w") as z:
                z.writestr("splits/voice_pack-master.apk", dentro)
            return sale

        bo = apks(zipfile.ZIP_STORED)
        assert comprobar(paquete(zipfile.ZIP_DEFLATED), sol, bo) == []
        assert comprobar(paquete(zipfile.ZIP_STORED, b"\0"), sol), "no ve una voz cambiada"
        mal = apks(zipfile.ZIP_DEFLATED)
        assert comprobar(paquete(zipfile.ZIP_STORED), sol, mal), "no ve un banco comprimido"
        (sol / "gl_99.m4a").write_bytes(b"x")
        assert comprobar(paquete(zipfile.ZIP_STORED), sol), "no ve una voz que falta"
    print("OK: los bancos de Android salen idénticos y se ve si falta, cambia o se comprime una voz.")
    return 0


def main() -> int:
    a = sys.argv[1:]
    if a == ["--autotest"]:
        return autotest()
    if a[:1] == ["--agrupar"] and os.environ.get("GITHUB_ACTIONS") == "true":
        n = agrupar(PAQUETE, SOLTAS)
        print(f"OK: {n} voces gallegas y castellanas en {len(list(PAQUETE.glob('*.bin')))} bancos.")
        return 0
    if a[:1] == ["--comprobar"] and len(a) in (2, 3):
        fallos = comprobar(Path(a[1]), SOLTAS, Path(a[2]) if len(a) == 3 else None)
        for f in fallos[:20]:
            print(f"::error::{f}")
        if not fallos:
            print(f"OK: las {len(list(SOLTAS.glob('*.m4a')))} voces gallegas y castellanas, idénticas en el AAB.")
        return 1 if fallos else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
