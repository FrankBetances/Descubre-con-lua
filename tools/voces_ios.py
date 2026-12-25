#!/usr/bin/env python3
"""O-20261225-3: las voces del build de iPhone, comprimidas y agrupadas como en Android.

Sueltas, las 87347 grabaciones en AAC ocupan 1,5 GB en el iPhone. Al compilar,
en la COPIA del servidor y después de tools/voces_android.py (AAC a Opus), este
script pasa cada Opus a la caja CAF, que es la que abre AVAudioPlayer, sin volver
a comprimir el sonido, y las junta por carpeta en bancos (banco_NN.bin) con su
índice (banco.idx: nombre, banco, posición y tamaño). ios/Runner/BancoDeVoces.swift
las lee de ahí. El repositorio no cambia y no falta ninguna voz.

    python3 tools/voces_ios.py --hacer SALIDA [carpeta assets]   # escribe los bancos
    python3 tools/voces_ios.py --poner SALIDA   # solo en GitHub Actions: los pone en assets/
    python3 tools/voces_ios.py --autotest
"""
from __future__ import annotations

import os
import shutil
import struct
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CARPETAS = ("voice", "voice_pack")
TOPE_BANCO = 48 * 1024 * 1024
# Lo que pueden ocupar todas las voces en el iPhone.
TOPE_VOCES = 440 * 1024 * 1024
HZ = 48000
# Muestras por trama de Opus según los 5 bits altos del primer byte (RFC 6716, 3.1).
MUESTRAS = [480, 960, 1920, 2880] * 3 + [480, 960] * 2 + [120, 240, 480, 960] * 4


def paquetes_ogg(datos: bytes) -> tuple[list[bytes], int]:
    """Paquetes de un Ogg y la posición final en muestras."""
    pos, resto, sale, fin = 0, b"", [], 0
    while pos < len(datos):
        if datos[pos:pos + 4] != b"OggS":
            raise ValueError("no es un Ogg entero")
        g = struct.unpack_from("<q", datos, pos + 6)[0]
        n = datos[pos + 26]
        tamanos = datos[pos + 27:pos + 27 + n]
        pos += 27 + n
        for t in tamanos:
            resto += datos[pos:pos + t]
            pos += t
            if t < 255:
                sale.append(resto)
                resto = b""
        if g >= 0:
            fin = g
    return sale, fin


def _tramas(p: bytes) -> int:
    c = p[0] & 3
    n = 1 if c == 0 else 2 if c in (1, 2) else p[1] & 63
    return n * MUESTRAS[p[0] >> 3]


def _vlq(n: int) -> bytes:
    sale = [n & 127]
    n >>= 7
    while n:
        sale.append(n & 127 | 128)
        n >>= 7
    return bytes(reversed(sale))


def a_caf(ogg: bytes) -> bytes:
    paq, fin = paquetes_ogg(ogg)
    cabeza, audio = paq[0], paq[2:]
    if cabeza[:8] != b"OpusHead" or cabeza[9] != 1 or not audio:
        raise ValueError("no es Opus mono con sonido")
    previo = struct.unpack_from("<H", cabeza, 10)[0]
    por_paquete = {_tramas(p) for p in audio}
    if len(por_paquete) != 1:
        raise ValueError(f"paquetes de distinta duración: {por_paquete}")
    f = por_paquete.pop()
    validas = min(fin, f * len(audio)) - previo
    sobra = f * len(audio) - previo - validas
    tabla = struct.pack(">qqii", len(audio), validas, previo, sobra) + b"".join(_vlq(len(p)) for p in audio)

    def trozo(nome: bytes, d: bytes) -> bytes:
        return nome + struct.pack(">q", len(d)) + d

    return (b"caff" + struct.pack(">HH", 1, 0)
            + trozo(b"desc", struct.pack(">d4sIIIII", float(HZ), b"opus", 0, 0, f, 1, 0))
            + trozo(b"chan", struct.pack(">III", 100 << 16 | 1, 0, 0))
            + trozo(b"pakt", tabla)
            + trozo(b"data", struct.pack(">I", 0) + b"".join(audio)))


def hacer(assets: Path, saida: Path) -> list[str]:
    fallos, total, voces = [], 0, 0
    for carpeta in CARPETAS:
        destino = saida / carpeta
        destino.mkdir(parents=True, exist_ok=True)
        indice, banco, n = [], bytearray(), 0
        for f in sorted((assets / carpeta).glob("*.m4a")):
            try:
                caf = a_caf(f.read_bytes())
            except (ValueError, IndexError, struct.error) as e:
                fallos.append(f"{f.name}: {e}")
                continue
            if banco and len(banco) + len(caf) > TOPE_BANCO:
                (destino / f"banco_{n:02d}.bin").write_bytes(banco)
                n, banco = n + 1, bytearray()
            indice.append(f"{f.name}\t{n:02d}\t{len(banco)}\t{len(caf)}")
            banco += caf
            total += len(caf)
        (destino / f"banco_{n:02d}.bin").write_bytes(banco)
        (destino / "banco.idx").write_text("\n".join(indice) + "\n", encoding="utf-8")
        voces += len(indice)
    if total > TOPE_VOCES:
        fallos.append(f"las voces ocupan {total / 1048576:.0f} MB (tope {TOPE_VOCES / 1048576:.0f} MB)")
    print(f"{voces} voces de iPhone en bancos: {total / 1048576:.0f} MB")
    return fallos


def comprobar(assets: Path, saida: Path) -> list[str]:
    """Cada grabación del repositorio está en su banco, y lo que hay ahí es una CAF."""
    fallos = []
    for carpeta in CARPETAS:
        faltan = {f.name for f in (assets / carpeta).glob("*.m4a")}
        if not faltan:
            fallos.append(f"no hay grabaciones en {carpeta}")
        bancos: dict[str, bytes] = {}
        for l in (saida / carpeta / "banco.idx").read_text(encoding="utf-8").splitlines():
            if not l:
                continue
            nome, b, pos, tam = l.split("\t")
            if b not in bancos:
                bancos[b] = (saida / carpeta / f"banco_{b}.bin").read_bytes()
            d = bancos[b]
            if int(pos) + int(tam) > len(d) or d[int(pos):int(pos) + 4] != b"caff":
                fallos.append(f"{nome}: no está donde dice el índice")
            faltan.discard(nome)
        fallos += [f"{n}: falta en el banco" for n in sorted(faltan)]
    return fallos


def poner(assets: Path, saida: Path, aparte: Path) -> None:
    """Las sueltas pasan enteras a `aparte`; en assets/ quedan los bancos."""
    for carpeta in CARPETAS:
        aparte.mkdir(parents=True, exist_ok=True)
        shutil.move(str(assets / carpeta), str(aparte / carpeta))
        shutil.copytree(saida / carpeta, assets / carpeta)


def autotest() -> int:
    def ogg(paq: list[bytes], fin: int) -> bytes:
        sale = b""
        for i, p in enumerate(paq):
            lac = bytes([255] * (len(p) // 255) + [len(p) % 255])
            g = fin if i == len(paq) - 1 else 0
            sale += b"OggS\0\0" + struct.pack("<qIII", g, 1, i, 0) + bytes([len(lac)]) + lac + p
        return sale

    cab = b"OpusHead" + struct.pack("<BBHIhB", 1, 1, 312, HZ, 0, 0)
    audio = [bytes([11 << 3]) + b"x" * 299, bytes([11 << 3]) + b"y" * 40]
    bo = ogg([cab, b"OpusTags"] + audio, 5000)
    fallos = []
    caf = a_caf(bo)
    i = caf.index(b"pakt") + 12
    if struct.unpack_from(">qqii", caf, i) != (2, 5000 - 312, 312, 5760 - 5000):
        fallos.append("la tabla de paquetes no cuadra")
    if caf[i + 24:i + 27] != b"\x82\x2c\x29" or not caf.endswith(b"".join(audio)):
        fallos.append("los paquetes cambian")
    with tempfile.TemporaryDirectory() as t:
        a, s = Path(t) / "assets", Path(t) / "s"
        for c in CARPETAS:
            (a / c).mkdir(parents=True)
            for n in range(3):
                (a / c / f"{c}_{n}.m4a").write_bytes(bo)
        fallos += hacer(a, s) + comprobar(a, s)
        poner(a, s, Path(t) / "aparte")
        if list(a.rglob("*.m4a")) or len(list((Path(t) / "aparte").rglob("*.m4a"))) != 6:
            fallos.append("quedan grabaciones sueltas o se pierde alguna")
        b = Path(t) / "aparte"
        (b / "voice" / "outra.m4a").write_bytes(bo)
        if not comprobar(b, s):
            fallos.append("no detecta una voz que falta")
        (b / "voice" / "rota.m4a").write_bytes(b"nada")
        if not hacer(b, s):
            fallos.append("no detecta una voz sin convertir")
    sw = (RAIZ / "ios/Runner/BancoDeVoces.swift").read_text(encoding="utf-8")
    fallos += [f"BancoDeVoces.swift ya no lee {p}" for p in ("banco.idx", "banco_") if p not in sw]
    if "BancoDeVoces.datos(" not in (RAIZ / "ios/Runner/AppDelegate.swift").read_text(encoding="utf-8"):
        fallos.append("AppDelegate.swift ya no busca en los bancos")
    for y in ("ios-testflight.yml", "ios.yml"):
        if "voces_ios.py --poner" not in (RAIZ / ".github/workflows" / y).read_text(encoding="utf-8"):
            fallos.append(f"{y} compila con las voces sueltas: 1,8 GB en el iPhone")
    for f in fallos:
        print("FALLO: " + f)
    if not fallos:
        print("OK: las voces de iPhone van comprimidas en bancos y no se pierde ninguna.")
    return 1 if fallos else 0


def main() -> int:
    if sys.argv[1:] == ["--autotest"]:
        return autotest()
    modo, saida = (sys.argv[1:3] + ["", ""])[:2]
    assets = Path(sys.argv[3]) if len(sys.argv) > 3 else RAIZ / "assets"
    if modo == "--hacer" and saida:
        fallos = hacer(assets, Path(saida)) + comprobar(assets, Path(saida))
    elif modo == "--poner" and saida and os.environ.get("GITHUB_ACTIONS") == "true":
        fallos = comprobar(assets, Path(saida))
        if not fallos:
            poner(assets, Path(saida), Path(os.environ["RUNNER_TEMP"]) / "voces_sueltas")
            print("OK: assets/ lleva los bancos y ninguna grabación suelta.")
    else:
        print(__doc__)
        return 2
    for f in fallos[:20]:
        print("FALLO: " + f)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
