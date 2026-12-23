#!/usr/bin/env python3
"""O-20261222-4: las voces del build de Android, en Opus y a un tercio del peso.

El repositorio guarda las grabaciones en AAC y no se tocan. Al compilar Android,
este script escribe en la COPIA del servidor la misma grabación en Opus (14 kbps,
mono), con el MISMO nombre: la app no cambia y no falta ninguna voz. Android
reconoce el formato por el contenido, no por la extensión.

Opus a este tamaño apaga las eses y las efes (de 4 a 8 kHz), que es justo lo que
peor le llega a un niño con audífono o implante. Por eso se realzan antes de
codificar, y `--medir` falla si alguna banda de la voz se aparta de la original.

    python3 tools/voces_android.py --en-el-servidor   # convierte assets/voice*
    python3 tools/voces_android.py --medir [n]        # mide sin tocar nada
"""
from __future__ import annotations

import io
import os
import random
import sys
import zlib
from multiprocessing import Pool
from pathlib import Path

import av
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
CARPETAS = (RAIZ / "assets" / "voice", RAIZ / "assets" / "voice_pack")
HZ = 48000
KBPS = 14
# Realce en dB por frecuencia: devuelve lo que el códec se lleva.
REALCE = ((0, 0.0), (2000, 0.5), (3000, 1.0), (5000, 1.0), (7000, 2.5),
          (9500, 1.0), (11000, 1.0), (12000, 0.0), (24000, 0.0))
BANDAS = ((300, 2000), (2000, 4000), (4000, 6000), (6000, 8000))
# Cuánto puede cambiar cada banda, en dB, en la media de cada lengua.
MARGEN_DB = 2.0
# O-20261222-4: todo el AAB por debajo de 500 MB. RESTO es lo que no es voz
# (código de tres procesadores, láminas, textos y el índice de 81887 ficheros):
# 133 MB medidos en el run 51064621559, menos los 42 de símbolos de depuración que
# quita tools/aab_sin_simbolos.py.
# El tope son 500 millones de bytes, la lectura más estricta de los 500 MB.
TOPE_MB = 476
RESTO_MB = 93
# Lo ya convertido en runs anteriores (caché de GitHub), por nombre y contenido.
CACHE = Path(os.environ.get("VOCES_CACHE", Path.home() / "voces_opus"))


def pcm(datos: bytes) -> np.ndarray:
    trozos = []
    with av.open(io.BytesIO(datos)) as c:
        r = av.AudioResampler(format="flt", layout="mono", rate=HZ)
        for f in c.decode(audio=0):
            trozos += [x.to_ndarray()[0] for x in r.resample(f)]
        trozos += [x.to_ndarray()[0] for x in r.resample(None)]
    return np.concatenate(trozos)


def realzar(x: np.ndarray, tope: float = 0.72) -> np.ndarray:
    n = len(x)
    # Potencia de dos: la FFT de un largo cualquiera tarda hasta diez veces más.
    m = 1 << (n + 4096).bit_length()
    f = np.fft.rfftfreq(m, 1 / HZ)
    g = 10 ** (np.interp(f, *zip(*REALCE)) / 20)
    y = np.fft.irfft(np.fft.rfft(x, m) * g, m)[:n]
    pico = float(np.abs(y).max() or 1)
    return (y * min(1.0, tope / pico)).astype(np.float32)


def _opus(datos: bytes, tope: float) -> bytes:
    x = realzar(pcm(datos), tope)
    sale = io.BytesIO()
    with av.open(sale, "w", format="ogg") as c:
        s = c.add_stream("libopus", rate=HZ, layout="mono")
        s.codec_context.bit_rate = KBPS * 1000
        s.codec_context.options = {"application": "voip", "frame_duration": "60",
                                   "compression_level": "5"}
        f = av.AudioFrame.from_ndarray(
            np.clip(x * 32767, -32768, 32767).astype(np.int16)[None], format="s16", layout="mono")
        f.sample_rate = HZ
        for p in s.encode(f):
            c.mux(p)
        for p in s.encode(None):
            c.mux(p)
    return sale.getvalue()


def _pico(datos: bytes) -> float:
    return float(np.abs(pcm(datos)).max() or 0)


def a_opus(datos: bytes) -> bytes:
    """Opus sin saturar: si al volver a leerla la voz se pasa, se baja y se repite."""
    for tope in (0.72, 0.62, 0.52, 0.42):
        sale = _opus(datos, tope)
        if _pico(sale) <= 0.98:
            break
    return sale


def _uno(ruta: str) -> tuple[int, int]:
    p = Path(ruta)
    antes = p.read_bytes()
    if antes[:4] == b"OggS":
        return len(antes), len(antes)
    gardada = CACHE / f"{p.stem}.{zlib.crc32(antes):08x}.{KBPS}b.opus"
    if gardada.exists():
        despois = gardada.read_bytes()
    if not gardada.exists() or _pico(despois) > 0.98:
        despois = a_opus(antes)
        gardada.write_bytes(despois)
    d0 = len(pcm(antes)) / HZ
    d1 = len(pcm(despois)) / HZ
    if abs(d0 - d1) > 0.15:
        raise ValueError(f"{p.name}: duraba {d0:.2f} s y sale de {d1:.2f} s")
    tmp = p.with_suffix(".tmp")
    tmp.write_bytes(despois)
    os.replace(tmp, p)
    return len(antes), len(despois)


def _enerxia(x: np.ndarray) -> np.ndarray:
    n = 960
    k = len(x) // n
    e = np.abs(np.fft.rfft(x[:k * n].reshape(k, n) * np.hanning(n))) ** 2
    f = np.fft.rfftfreq(n, 1 / HZ)
    return np.array([e[:, (f >= a) & (f < b)].sum() for a, b in BANDAS])


def _medir_un(ruta: str):
    a = Path(ruta).read_bytes()
    b = a_opus(a)
    x, y = pcm(a), pcm(b)
    return Path(ruta).name[:2], len(a), len(b), _enerxia(x), _enerxia(y), float(np.abs(y).max())


def ficheiros() -> list[str]:
    return [str(f) for c in CARPETAS for f in sorted(c.glob("*.m4a"))]


def main() -> int:
    if sys.argv[1:2] == ["--medir"]:
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 240
        todos = [f for f in ficheiros() if Path(f).read_bytes()[:4] != b"OggS"]
        with Pool() as p:
            r = p.map(_medir_un, random.Random(7).sample(todos, min(n, len(todos))), 8)
        mal = 0
        for lingua in ("gl", "es", "en"):
            q = [t for t in r if t[0] == lingua]
            db = 10 * np.log10(sum(t[4] for t in q) / sum(t[3] for t in q))
            ok = bool(np.abs(db).max() <= MARGEN_DB) and max(t[5] for t in q) <= 1.0
            mal += not ok
            print(f"{'OK' if ok else 'FALLO'} {lingua}: {len(q)} voces, al "
                  f"{100 * sum(t[2] for t in q) / sum(t[1] for t in q):.0f} % del peso; "
                  f"cambio por banda {np.round(db, 1).tolist()} dB; pico {max(t[5] for t in q):.2f}")
        pesos = {l: sum(t[2] for t in r if t[0] == l) / sum(t[1] for t in r if t[0] == l)
                 for l in ("gl", "es", "en")}
        total = sum(Path(f).stat().st_size * pesos[Path(f).name[:2]] for f in todos) / 1048576 + RESTO_MB
        print(f"{'OK' if total <= TOPE_MB else 'FALLO'}: el AAB de Android sale de unos "
              f"{total:.0f} MB (tope {TOPE_MB} MB).")
        return 1 if mal or total > TOPE_MB else 0
    if sys.argv[1:] != ["--en-el-servidor"] or os.environ.get("GITHUB_ACTIONS") != "true":
        print("Uso: --medir [n], o --en-el-servidor (solo en GitHub Actions: cambia los ficheros).")
        return 2
    todos = ficheiros()
    CACHE.mkdir(parents=True, exist_ok=True)
    with Pool() as p:
        r = p.map(_uno, todos, 32)
    print(f"OK: {len(r)} voces en Opus, de {sum(a for a, _ in r) / 1048576:.0f} MB a "
          f"{sum(b for _, b in r) / 1048576:.0f} MB. No falta ninguna.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
