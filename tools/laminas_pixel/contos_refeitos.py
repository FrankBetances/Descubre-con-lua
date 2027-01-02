#!/usr/bin/env python3
"""Pinta as 10 láminas en píxeles de HIS-001, HIS-019 e HIS-083 (192x120, sen azar).

Execución:
    python3 tools/laminas_pixel/contos_refeitos.py
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[1]
SAIDA = ROOT / "assets" / "brand" / "contos"
sys.path.insert(0, str(AQUI))

import motor  # noqa: E402
from motor import CONTORNO, H, W, Lenzo, aclarar, de_reixa, hx  # noqa: E402

# ------------------------------------------------------------ paletas
MAR = [hx(c) for c in ("#163b6e", "#1b4d8a", "#2162a3", "#2b7cb8", "#3d99cb", "#62b7d9")]
MAR_CLARO = [hx(c) for c in ("#1a5c8a", "#2278a8", "#3096be", "#4ab6ce", "#74d0d9", "#a4e5e0")]
AREA = [hx(c) for c in ("#9e7342", "#bc8d52", "#d6ad6e", "#e8c88c", "#f6e0ae")]
ALGA = [hx(c) for c in ("#1d4a2a", "#2f7a3a", "#4fa64a", "#7bc95b")]
ROCHA = [hx(c) for c in ("#3b3948", "#555264", "#726e82", "#9490a3")]
BRANCO = hx("#ffffff")
AGUA_LUZ = hx("#d8f4ff")


# ------------------------------------------------------------ sprites novos
CABALINO_FILAS = [
    "....oo....",
    "...oOOo...",
    "..oOwKOo..",
    ".ooOOOOooo",
    "..oOOOoo..",
    "...oOOo...",
    "...oOOo...",
    "...oOoO...",
    "..oOOOoo..",
    "..oOOoo...",
    "...oOo....",
    "....oo....",
    "...oo.....",
    "..o.o.....",
    "..oo......",
]
CABALINO_PAL = {"o": "#b84414", "O": "#ff8a2a", "w": "#ffffff", "K": "#141220"}

CABALINO_AGARRADO_FILAS = [
    "....oo....",
    "...oOOo...",
    "..oOwKOo..",
    ".ooOOOOooo",
    "..oOOOoo..",
    "...oOOo...",
    "...oOOo...",
    "..oOOOOo..",
    "..oOOoo...",
    "...oOog...",
    "...ogog...",
    "..ooggo...",
    "...ggo....",
]
CABALINO_AGARRADO_PAL = {**CABALINO_PAL, "g": "#4fa64a"}

CUNCHA_ROSA_FILAS = [
    "......pppppp......",
    "....ppPlllPPpp....",
    "..ppPlPlllPlPPpp..",
    ".pPllPlPPllPlPPpp.",
    "pPllPllPPllPllPPpp",
    "pPllPllPPllPllPPpp",
    ".pPPPllPPllPPPPpp.",
    "..pPPPPPPPPPpppp..",
    "....ppPPPPpppp....",
    "......pppppp......",
]
CUNCHA_ROSA_PAL = {"p": "#b84472", "P": "#e878a2", "l": "#ffbfd6"}

MONTON_FOLLAS_FILAS = [
    "............ooOOoo............",
    ".........oooOllOOlooo.........",
    "......oooOllOvvOllOOlooo......",
    "....ooOvvOllOOloOvOllOOloo....",
    "..ooOllOOlOvvOllOvvOllOOlloo..",
    ".oOvvOllOvvOOlOllOOlOvvOllOlo.",
    "oOOlOvvOllOvvOllOvvOllOOlOvvOo",
    "ooOllOOlOvvOllOvvOllOvvOllOOoo",
    ".oooooooooooooooooooooooooooo.",
]
MONTON_FOLLAS_PAL = {"o": "#a64a12", "O": "#e27826", "l": "#ff9f3a", "v": "#d94326"}

PEIXE_CELESTE_FILAS = [
    "......wwww..............",
    ".....wLLLLw.............",
    "....wLLsssww.........ww.",
    "...wLssssssww.......wLw.",
    "..wLssssssssssw....wLsw.",
    ".wLsswwKsssssssw..wLsbw.",
    ".wLswwKKssxsxsbswwLssbw.",
    "wLssswKKsssxsxsbbsssbbw.",
    "wLssssssssxsxsxsbbsbbbw.",
    "wPssssssssssssssbbbbbbw.",
    ".wPsssssssssssbbbbbbbw..",
    ".wPPssssssbbbbbbddwLbw..",
    "..wPPsbbbbbbbbddww.wLbw.",
    "...wwPbbbbdddww.....wLw.",
    ".....wwdddwww........ww.",
    "........www.............",
]
PEIXE_CELESTE_PAL = {
    "w": "#ffffff", "L": "#dcf6ff", "s": "#82d8f7", "x": "#5bc4ed",
    "b": "#389fd4", "d": "#2672a6", "K": "#141220", "P": "#ffb5c2",
}


# ------------------------------------------------------------ Lúa con gafas
def lua_gafas(pose: str = "sentada", escala: int = 2) -> Image.Image:
    """Lúa desde lua_art.json cunha máscara de mergullo transparente sobre os ollos."""
    im = motor.lua(pose, escala=escala).copy()
    px = im.load()
    w, h = im.size
    # Coordenadas exactas dos ollos (escala=2 + pad=1): cols 10..12 e 20..22, filas 14..16
    x0, x1, y0, y1 = 17, 49, 25, 38
    marco = hx("#1b3554")
    cinta = hx("#e2483d")
    tinte = (130, 224, 255)
    # cinta vermella aos lados
    for y in range(30, 34):
        for x in range(11, x0):
            if 0 <= x < w and px[x, y][3] > 0:
                px[x, y] = cinta
        for x in range(x1 + 1, min(w, x1 + 7)):
            if px[x, y][3] > 0:
                px[x, y] = cinta
    # cristal semitransparente para que brillen os ollos de Lúa por detrás
    for y in range(y0 + 2, y1 - 1):
        for x in range(x0 + 2, x1 - 1):
            if 0 <= x < w and 0 <= y < h:
                r, g, b, a = px[x, y]
                if a > 0:
                    px[x, y] = (int(r * 0.55 + tinte[0] * 0.45),
                                int(g * 0.55 + tinte[1] * 0.45),
                                int(b * 0.55 + tinte[2] * 0.45), 255)
    # brillo no cristal
    for (bx, by) in ((x0 + 4, y0 + 3), (x0 + 5, y0 + 3), (x1 - 7, y0 + 3), (x1 - 6, y0 + 3)):
        px[bx, by] = BRANCO
    # marco da máscara
    for x in range(x0, x1 + 1):
        for t in (0, 1):
            px[x, y0 + t] = marco
            px[x, y1 - t] = marco
    for y in range(y0, y1 + 1):
        for t in (0, 1):
            px[x0 + t, y] = marco
            px[x1 - t, y] = marco
    # ponte central entre os dous ollos
    for y in range(y0 + 4, y1 - 3):
        px[32, y] = marco
        px[33, y] = marco
    return im


# ------------------------------------------------------------ fondos sen azar
def debuxa_area(l: Lenzo, y0: int):
    for x in range(W):
        top = y0 + int(2 * math.sin(x / 13.0) + math.cos(x / 6.0))
        l.put(x, top - 1, AREA[2])
        for y in range(top, H):
            d = y - top
            if d == 0:
                c = AREA[4]
            elif d == 1:
                c = AREA[3]
            elif (x + y * 3) % 29 == 0:
                c = AREA[4]
            elif (x + y * 5) % 31 == 0:
                c = AREA[1]
            else:
                c = AREA[2] if d < 9 else AREA[1]
            l.put(x, y, c)


def fondo_mar(claro: bool = False, ondas_escuras: bool = False) -> Lenzo:
    l = Lenzo()
    pal = MAR_CLARO if claro else MAR
    l.degradado(0, 102, pal[::-1])
    if ondas_escuras:
        for y in range(0, 14):
            for x in range(W):
                wave = 6 + int(3.5 * math.sin(x / 8.0) + 1.5 * math.cos(x / 4.5))
                if y < wave:
                    l.put(x, y, hx("#113355") if y < wave - 2 else hx("#d8f4ff"))
    else:
        for x in range(W):
            for y in range(0, 4):
                if (x + y * 4) % 9 < 3:
                    l.put(x, y, aclarar(l.px[x, y], 35))
    debuxa_area(l, 99)
    return l


def rocha_d(l: Lenzo, cx: int, cy: int, rx: int, ry: int):
    for y in range(cy - ry, cy + 2):
        for x in range(cx - rx, cx + rx + 1):
            e = ((x - cx) / max(1, rx)) ** 2 + ((y - cy) / max(1, ry)) ** 2
            if e <= 1:
                if e > 0.84:
                    c = CONTORNO
                else:
                    luz = -((x - cx) / rx) * 0.5 - ((y - cy) / ry) * 0.7
                    c = ROCHA[3] if luz > 0.55 else ROCHA[2] if luz > 0.1 else ROCHA[1] if luz > -0.4 else ROCHA[0]
                l.put(x, y, c)


def alga_curva(l: Lenzo, x0: int, base: int, alto: int, inclina: float = 0.0, ancho: int = 3, fase: float = 0.0):
    for y in range(alto):
        t = y / max(1, alto)
        x = int(x0 + inclina * (t ** 1.4) + 2.2 * math.sin(y / 5.0 + fase))
        for dx in range(ancho):
            c = ALGA[0] if dx == 0 else ALGA[2] if dx == ancho - 1 else ALGA[1]
            l.put(x + dx, base - y, c)


def burbulla_grande(l: Lenzo, cx: int, cy: int, r: int):
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            d = math.hypot(x - cx, y - cy)
            if r - 1.1 <= d <= r + 0.4:
                l.put(x, y, AGUA_LUZ)
            elif d < r - 1.1 and (x + y) % 7 == 0 and x < cx and y < cy:
                l.put(x, y, hx("#a8e8ff"))
    l.rect(cx - r // 2, cy - r // 2, cx - r // 2 + 2, cy - r // 2 + 2, BRANCO)
    l.put(cx + r // 2 - 1, cy + r // 2 - 1, hx("#b8ecff"))


def estalido_pop(l: Lenzo, cx: int, cy: int, r: int = 7, cor=AGUA_LUZ):
    for a in range(0, 360, 45):
        ra = math.radians(a)
        for k in range(3, r + 1):
            l.put(int(cx + k * math.cos(ra)), int(cy + k * math.sin(ra)), cor)


def estrelas_pop(l: Lenzo, cx: int, cy: int):
    for dx, dy in ((0, -4), (0, -3), (0, -2), (0, -1), (0, 1), (0, 2), (0, 3), (0, 4),
                   (-4, 0), (-3, 0), (-2, 0), (-1, 0), (1, 0), (2, 0), (3, 0), (4, 0)):
        l.put(cx + dx, cy + dy, AGUA_LUZ)
    for dx, dy in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
        l.put(cx + dx, cy + dy, hx("#a8e8ff"))
    l.put(cx, cy, BRANCO)


def fondo_parque_outono() -> Lenzo:
    l = Lenzo()
    l.degradado(0, 72, [hx("#6fb8ea"), hx("#9cd2f2"), hx("#cceafb")])
    for cx, cy in ((34, 18), (118, 14), (164, 24)):
        l.elipse(cx, cy, 10, 5, BRANCO)
        l.elipse(cx + 8, cy - 2, 11, 6, BRANCO)
        l.elipse(cx + 16, cy, 8, 5, BRANCO)
    l.degradado(70, H, [hx("#78b84a"), hx("#5c9c3a"), hx("#49822e")])
    l.degradado(88, H, [hx("#b58958"), hx("#9c7040")])
    for x in range(4, W, 11):
        for y in range(74, 87, 5):
            l.put((x + y * 3) % W, y, hx("#98d468"))
    l.rect(144, 24, 158, 92, hx("#6b4423"))
    l.rect(148, 24, 152, 92, hx("#875931"))
    for cx, cy, rx, ry, col in (
        (132, 26, 22, 18, "#d6681e"),
        (168, 28, 24, 18, "#c24e18"),
        (150, 14, 28, 19, "#f09026"),
        (140, 22, 14, 10, "#ffad3a"),
        (160, 20, 14, 9, "#e87822"),
    ):
        l.elipse(cx, cy, rx, ry, hx(col))
    return l


def folla_solta(l: Lenzo, x: int, y: int, cor="#f08222"):
    im = de_reixa([
        "...oo",
        ".ooOo",
        "oOOOo",
        "ooo..",
        "o....",
    ], {"o": "#a64a12", "O": cor}, escala=2, contorno=True)
    l.pegar(im, x, y)


def orellas_e_rabo_lua(l: Lenzo, cx: int, cy: int):
    orella_e = de_reixa([
        "..k..",
        ".kpk.",
        ".kpk.",
        "kkpkk",
        "kkkkk",
    ], {"k": "#2b2833", "p": "#ff9ec0"}, escala=2, contorno=True)
    rabo = de_reixa([
        "..kk",
        ".kk.",
        "kk..",
        "kk..",
        "kk..",
        "kk..",
    ], {"k": "#2b2833"}, escala=2, contorno=True)
    l.pegar(orella_e, cx - 18, cy - 20)
    l.pegar(orella_e, cx + 6, cy - 20)
    l.pegar(rabo, cx + 22, cy - 10)


# ------------------------------------------------------------ HIS-001
def his001_1() -> Lenzo:
    l = fondo_mar(claro=False)
    # Dúas pedras na esquina inferior dereita e a aleta do peixe celeste entre elas
    rocha_d(l, 150, 104, 14, 11)
    cola = [f[14:] for f in PEIXE_CELESTE_FILAS]
    l.pegar(de_reixa(cola, PEIXE_CELESTE_PAL, escala=2, contorno=False), 160, 72)
    rocha_d(l, 178, 105, 13, 13)
    # Lúa con gafas de mergullo e unha burbulla grande saíndo da boca cara á dereita
    l.pegar(lua_gafas("sentada", escala=2), 18, 42)
    burbulla_grande(l, 82, 74, 3)
    burbulla_grande(l, 104, 58, 11)
    return l


def his001_2() -> Lenzo:
    l = fondo_mar(claro=False)
    rocha_d(l, 166, 104, 16, 12)
    # Lúa á esquerda soprando outra burbulla
    l.pegar(lua_gafas("sentada", escala=2), 8, 42)
    burbulla_grande(l, 74, 70, 5)
    # No centro, burbulla estoupando en risquiños («pop») e peixe celeste sorprendido
    estalido_pop(l, 106, 62, 11, BRANCO)
    peixe_im = de_reixa(PEIXE_CELESTE_FILAS, PEIXE_CELESTE_PAL, escala=2, contorno=False)
    l.pegar(peixe_im, 114, 46)
    return l


def his001_3() -> Lenzo:
    l = fondo_mar(claro=False)
    # Tres estrelliñas de burbullas estouradas arredor
    estrelas_pop(l, 74, 28)
    estrelas_pop(l, 126, 26)
    estrelas_pop(l, 138, 86)
    # Lúa e peixe fronte a fronte, nariz con nariz (sen tapar ollos nin orellas)
    l.pegar(lua_gafas("sentada", escala=2), 24, 42)
    peixe_im = de_reixa(PEIXE_CELESTE_FILAS, PEIXE_CELESTE_PAL, escala=2, contorno=False)
    l.pegar(peixe_im, 82, 58)
    return l


# ------------------------------------------------------------ HIS-019
def his019_1() -> Lenzo:
    l = fondo_parque_outono()
    # Folla laranxa grande debaixo de Lúa para que se vexa ben que senta nela
    l.elipse(78, 106, 26, 6, hx("#d6681e"), borde=hx("#8a3a0e"))
    l.elipse(78, 105, 19, 3, hx("#ff9933"))
    motor.sombra(l, 78, 104, 16)
    l.pegar(motor.lua("sentada", escala=2), 45, 34)
    # pequenos risquiños de «chan duro» aos lados
    for dx in (-26, 26):
        l.rect(78 + dx, 94, 78 + dx + 2, 100, hx("#2a2440"))
    return l


def his019_2() -> Lenzo:
    l = fondo_parque_outono()
    for yy in (18, 30, 44):
        motor.liñas_vento(l, yy, 10, 128)
    for fx, fy in ((28, 26), (52, 40), (88, 22), (108, 48), (124, 62), (72, 60)):
        folla_solta(l, fx, fy, "#ff9933")
    monton = de_reixa(MONTON_FOLLAS_FILAS, MONTON_FOLLAS_PAL, escala=2, contorno=True)
    l.pegar(monton, 98, 86)
    motor.sombra(l, 56, 108, 18)
    l.pegar(motor.lua("brazos", escala=2), 24, 36)
    return l


def his019_3() -> Lenzo:
    l = fondo_parque_outono()
    orellas_e_rabo_lua(l, 88, 84)
    monton = de_reixa(MONTON_FOLLAS_FILAS, MONTON_FOLLAS_PAL, escala=3, contorno=True)
    l.pegar(monton, 42, 74)
    for i in range(28):
        t = i / 27.0
        px = int(34 + 36 * t)
        py = int(18 + 44 * t + 6 * math.sin(t * math.pi * 2))
        if i % 3 != 2:
            l.put(px, py, BRANCO)
    folla_solta(l, 66, 58, "#ffb347")
    return l


# ------------------------------------------------------------ HIS-083
def his083_1() -> Lenzo:
    l = fondo_mar(claro=True, ondas_escuras=True)
    alga_curva(l, 12, 102, 54, 0, 4, 0.2)
    alga_curva(l, 174, 102, 58, 0, 4, 0.8)
    cuncha = de_reixa(CUNCHA_ROSA_FILAS, CUNCHA_ROSA_PAL, escala=3, contorno=True)
    l.pegar(cuncha, 84, 80)
    l.pegar(lua_gafas("sentada", escala=2), 16, 40)
    cab = de_reixa(CABALINO_FILAS, CABALINO_PAL, escala=3, contorno=True)
    l.pegar(cab, 132, 42)
    return l


def his083_2() -> Lenzo:
    l = fondo_mar(claro=True, ondas_escuras=True)
    for x0, alto, f in ((14, 52, 0.1), (36, 48, 0.7), (120, 56, 1.3), (148, 46, 2.0)):
        alga_curva(l, x0, 102, alto, inclina=28, ancho=4, fase=f)
    for yy in (32, 52, 74):
        motor.liñas_vento(l, yy, 12, W - 12, AGUA_LUZ)
    # Gafas postas sobre Lúa ANTES de rotala para que xiren con ela
    lua_im = lua_gafas("salto", escala=2).rotate(155, expand=True, resample=Image.NEAREST)
    l.pegar(lua_im, 56, 24)
    return l


def his083_3() -> Lenzo:
    l = fondo_mar(claro=True, ondas_escuras=True)
    # Alga robusta á que se agarran os dous
    alga_curva(l, 114, 102, 70, inclina=3, ancho=5, fase=0.2)
    # Cabaliño á dereita da alga co rabo enroscado nela
    cab = de_reixa(CABALINO_AGARRADO_FILAS, CABALINO_AGARRADO_PAL, escala=3, contorno=True)
    l.pegar(cab, 120, 44)
    # Lúa á esquerda da alga, agarrada coas dúas mans, pés flotando
    l.pegar(lua_gafas("brazos", escala=2), 48, 30)
    # Cuncha rosa grande diante á esquerda (sen tapar a cara de Lúa)
    cuncha = de_reixa(CUNCHA_ROSA_FILAS, CUNCHA_ROSA_PAL, escala=3, contorno=True)
    l.pegar(cuncha, 8, 78)
    return l


def his083_4() -> Lenzo:
    l = fondo_mar(claro=True, ondas_escuras=False)
    alga_curva(l, 18, 102, 56, 0, 4, 0.3)
    alga_curva(l, 42, 102, 66, 0, 5, 0.9)
    cuncha = de_reixa(CUNCHA_ROSA_FILAS, CUNCHA_ROSA_PAL, escala=3, contorno=True)
    l.pegar(cuncha, 134, 78)
    # Lúa agarrada á alga esquerda e un dedo estirado ata o rabo do cabaliño
    l.pegar(lua_gafas("brazos", escala=2), 34, 34)
    l.rect(92, 64, 112, 67, hx("#3f404d"))
    l.rect(108, 64, 113, 67, hx("#ffffff"))
    cab = de_reixa(CABALINO_AGARRADO_FILAS, CABALINO_AGARRADO_PAL, escala=3, contorno=True)
    l.pegar(cab, 114, 42)
    burbulla_grande(l, 138, 28, 4)
    burbulla_grande(l, 30, 26, 3)
    return l


LAMINAS = {
    "his001_1.png": his001_1,
    "his001_2.png": his001_2,
    "his001_3.png": his001_3,
    "his019_1.png": his019_1,
    "his019_2.png": his019_2,
    "his019_3.png": his019_3,
    "his083_1.png": his083_1,
    "his083_2.png": his083_2,
    "his083_3.png": his083_3,
    "his083_4.png": his083_4,
}


def main(destino: Path | None = None) -> int:
    dest = destino or SAIDA
    dest.mkdir(parents=True, exist_ok=True)
    for nome, fn in LAMINAS.items():
        l = fn()
        l.gardar(dest / nome)
    print(f"OK: {len(LAMINAS)} láminas en píxeles escritas en {dest}")
    return 0


if __name__ == "__main__":
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else SAIDA
    raise SystemExit(main(dest))
