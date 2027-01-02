#!/usr/bin/env python3
"""Láminas dos contos 063 a 069 (de 2 a 3 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import gota_auga
from debuxos_23_a import cr, cr_sentada

# ------------------------------------------------------------ personaxes
SABELA = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#5b3418", lazo="#e2574c", roupa="#f5c443", pantalon="#f5c443", zapatos="#c98e1a")
XIRAFA = dict(pel="#f4be94", pelo="curto", cor_pelo="#4a2c1a", roupa="#f6d155", pantalon="#f6d155", zapatos="#8c5b2b")
CEBRA = dict(pel="#f6c39a", pelo="curto", cor_pelo="#1f1a1a", roupa="#f8fafc", raias="#1f1a1a", pantalon="#1f1a1a", zapatos="#334155")
PAVO = dict(pel="#e9ad84", pelo="curto", cor_pelo="#1f1a1a", roupa="#1e6fa8", pantalon="#1e6fa8", zapatos="#2f6fc4")

ADRIAN = dict(pel="#f6c39a", pelo="curto", cor_pelo="#c2531f", roupa="#f7f3e3", peto="#8c5b34", pantalon="#8c5b34", zapatos="#4a2c1a")
AVO_ADR = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#4b9c5c", pantalon="#4b5563", zapatos="#3f2b1e")

ANXELA = dict(pel="#e9ad84", pelo="trenzas", cor_pelo="#1f1a1a", lazo="#ffd23f", roupa="#f7f3e3", peto="#d8342c", pantalon="#d8342c", zapatos="#3f2b1e")
NOA = dict(pel="#f6c39a", pelo="monos", cor_pelo="#e8bd55", roupa="#f7f3e3", peto="#3c5a80", pantalon="#3c5a80", zapatos="#7a4a24")
AVOA_ANX = dict(tipo="adulta", pel="#f3c29c", pelo="rizos", cor_pelo="#d6d3d1", roupa="#60a5fa", mandil="#f7f3e3", falda="#4b5563", zapatos="#5a3a2a")

DANIEL = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#6e4426", roupa="#3b82f6", pantalon="#3b82f6", zapatos="#60a5fa")
PAPA_DAN = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#e2574c", raias=BRANCO, pantalon="#334155", zapatos="#3f2b1e")

IRIA = dict(pel="#f6c39a", pelo="cola", cor_pelo="#e8bd55", roupa="#f5c443", vestido=True, zapatos="#c9433a")
AVOA_IRIA = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", roupa="#4f9b5e", falda="#4b5563", zapatos="#5a3a2a", sombreiro="#e2c275")

MAURO = dict(pel="#f4be94", pelo="rizos", cor_pelo="#1f1a1a", roupa="#f7f3e3", pantalon="#4f9b5e", curtas=True, zapatos="#f4be94")
MAMA_MAU = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#3b82f6", vestido=True, zapatos="#f3c29c")


# ------------------------------------------------------------ axudas 063 (xeo)
def paisaxe_xeo(buraco=None, raia=False, gretas=False):
    f = fondo("#a9d6f2")
    f += [poli([(0, 56), (26, 36), (56, 56)], f="#eaf4fc", s="#b7cfe3", sw=1.1),
          poli([(88, 56), (124, 30), (160, 56)], f="#e1effa", s="#b7cfe3", sw=1.1),
          rrect(0, 54, 160, 12, 0, f="#3a86b8"),
          rrect(0, 64, 160, 36, 0, f="#eef7fd"),
          ruta("M0 64 L160 64", s="#9bbbd4", sw=1.3)]
    if raia:
        f.append(ruta("M72 80 L88 81", s="#476b8a", sw=1.7))
    if buraco == "pequeno":
        f.append(elipse(80, 81, 5.2, 3.0, f="#2d74a8", s="#5d83a1", sw=1.2))
    elif buraco == "grande":
        f.append(elipse(80, 82, 18, 8.5, f="#236a9e", s="#5d83a1", sw=1.6))
    if gretas:
        for dx, dy in [(-18, -5), (18, -4), (-14, 9), (14, 9), (0, -8), (0, 11)]:
            f.append(ruta(f"M80 82 L{80+dx} {82+dy}", s="#3a6b91", sw=1.5))
    return f


def foca(x, y, t=1.0, espello=False, aleta_arriba=False, cansa=False):
    f = [elipse(-2, 2, 14, 7.2, f="#aeb8c2", s=LIÑA, sw=1.5),
         poli([(-14, 2), (-23, -2), (-21, 7)], f="#94a3b8", s=LIÑA, sw=1.3),
         elipse(11, -3, 7.5, 6.2, f="#b8c2cc", s=LIÑA, sw=1.5),
         elipse(-4, 0, 2.2, 1.5, f="#64748b"), elipse(3, 4, 2.0, 1.4, f="#64748b"),
         elipse(17.5, -2.5, 1.8, 1.2, f=NEGRO),
         ruta("M17 -1 L23 -2.5 M17 0 L23 1 M17 -2 L22 -4.5", s=LIÑA, sw=.8),
         elipse(13, -4.5, 1.1, 1.2, f=NEGRO)]
    if cansa:
        f += [ruta("M11.5 -5.8 L14.5 -5.0", s=LIÑA, sw=1.2),
              ruta("M14 -1.5 Q16 0 18 -1.5", s=LIÑA, sw=1.0)]
    if aleta_arriba:
        f.append(poli([(6, 4), (16, -2), (12, 10)], f="#94a3b8", s=LIÑA, sw=1.3))
    else:
        f.append(elipse(5, 7.5, 5.2, 2.2, f="#94a3b8", s=LIÑA, sw=1.2))
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def gaivota_bufanda(x, y, t=1.0, espello=False):
    f = [elipse(0, 0, 6.5, 4.0, f=BRANCO, s=LIÑA, sw=1.2),
         elipse(5, -4, 3.2, 3.0, f=BRANCO, s=LIÑA, sw=1.1),
         poli([(8, -4.2), (11.5, -3.2), (8, -2.2)], f="#f59e0b", s=LIÑA, sw=.9),
         elipse(5.8, -4.6, .75, .75, f=NEGRO),
         ruta("M2 -1.2 L7 -1.2 L9 3.5 L6 3.5 L5 -1", f="#e2574c", s=LIÑA, sw=.9),
         ruta("M-1.5 3.8 L-2 8 M1.8 3.8 L2.2 8", s="#f59e0b", sw=1.2)]
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def raposo_branco(x, y, t=1.0, espello=False):
    f = [poli([(-10, -2), (-20, -6), (-18, 2), (-10, 4)], f=BRANCO, s=LIÑA, sw=1.2),
         elipse(0, 1, 9.5, 5.5, f=BRANCO, s=LIÑA, sw=1.3),
         elipse(8.5, -4, 5.2, 4.5, f=BRANCO, s=LIÑA, sw=1.3),
         poli([(5, -7.5), (6.5, -13), (9, -8)], f=BRANCO, s=LIÑA, sw=1.1),
         poli([(9.5, -7.5), (11.5, -12.5), (12.8, -7)], f=BRANCO, s=LIÑA, sw=1.1),
         elipse(13.2, -3.2, 1.3, 1.0, f=NEGRO),
         elipse(9.8, -4.8, .9, .9, f=NEGRO),
         ruta("M-5 5.5 L-5 10 M5 5.5 L5 10", s="#94a3b8", sw=2.2)]
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def peixe_prata(x, y, t=1.0, xiro=0):
    f = [elipse(0, 0, 5.8, 3.0, f="#cbd5e1", s=LIÑA, sw=1.0),
         poli([(-5.2, 0), (-9.0, -3.0), (-9.0, 3.0)], f="#94a3b8", s=LIÑA, sw=1.0),
         elipse(3.2, -.7, .8, .8, f=NEGRO)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def oso_encaixado(x, y, t=1.0):
    f = [elipse(0, -1, 18, 12, f="#f8fafc", s=LIÑA, sw=1.6),
         # patas dianteiras e traseiras no aire
         elipse(-14, -12, 5.2, 7.8, f="#f8fafc", s=LIÑA, sw=1.5),
         elipse(14, -12, 5.2, 7.8, f="#f8fafc", s=LIÑA, sw=1.5),
         elipse(-14, -17, 3.2, 2.0, f="#cbd5e1"), elipse(14, -17, 3.2, 2.0, f="#cbd5e1"),
         # cabeza asombrada
         elipse(0, -13, 9.2, 8.2, f="#f8fafc", s=LIÑA, sw=1.6),
         elipse(-6.5, -19.5, 2.8, 2.8, f="#f8fafc", s=LIÑA, sw=1.3),
         elipse(6.5, -19.5, 2.8, 2.8, f="#f8fafc", s=LIÑA, sw=1.3),
         elipse(-3.2, -14.2, 1.3, 1.5, f=NEGRO), elipse(3.2, -14.2, 1.3, 1.5, f=NEGRO),
         elipse(0, -10.8, 2.2, 1.8, f=NEGRO),
         elipse(0, -7.8, 2.0, 1.6, f="#7f1d1d")]
    return poner(f, e=t, dx=x, dy=y)


# ------------------------------------------------------------ axudas 064 (disfraces)
def pegadas(puntos):
    f = []
    for px, py in puntos:
        f += [elipse(px, py, 2.2, 1.5, f="#b45309"),
              elipse(px - 1.8, py - 1.8, .9, .9, f="#b45309"),
              elipse(px, py - 2.3, .9, .9, f="#b45309"),
              elipse(px + 1.8, py - 1.8, .9, .9, f="#b45309")]
    return f


def cola_leon(x, y, xiro=0, t=1.0):
    f = [ruta("M0 0 Q10 -4 16 2", s="#d9a120", sw=2.6),
         elipse(17.5, 3, 3.8, 2.8, f="#92400e", s=LIÑA, sw=1.0),
         elipse(17.5, 3, 2.2, 1.6, f="#f59e0b")]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def manchas_xir(cx, cy):
    return [elipse(cx - 4, cy, 2.6, 2.2, f="#92400e"),
            elipse(cx + 4, cy - 5, 2.4, 2.0, f="#92400e"),
            elipse(cx + 2, cy + 7, 2.8, 2.1, f="#92400e")]


def abanico_pavo(cx, cy, r=24):
    f = []
    cores = ("#0e7490", "#16a34a", "#0284c7", "#15803d", "#0e7490")
    for k, cor in enumerate(cores):
        ang = -60 + k * 30
        p = [elipse(0, -r * .75, 5.5, r * .48, f=cor, s=LIÑA, sw=1.0),
             elipse(0, -r * .95, 2.4, 2.6, f="#1d4ed8"),
             elipse(0, -r * .95, 1.1, 1.1, f="#f5c443")]
        f += xiro_formas(poner(p, dx=cx, dy=cy), ang, cx, cy)
    return f


# ------------------------------------------------------------ axudas 065 (formas)
def caixa_formas(x, y, w=54, h=28, estrela_dentro=False):
    f = [rrect(x, y, w, h, 2.5, f="#deb887", s=LIÑA, sw=1.5),
         rrect(x - 2, y - 6, w + 4, 9, 2, f="#c89a64", s=LIÑA, sw=1.4),
         # ocos: cadrado, círculo, triángulo e estrela
         rrect(x + 5, y - 4, 8, 5.5, .6, f="#475569"),
         elipse(x + 21, y - 1.2, 4.2, 2.6, f="#475569"),
         poli([(x + 31, y + 1.4), (x + 35, y - 4.2), (x + 39, y + 1.4)], f="#475569")]
    f += estrela(x + 46, y - 1.2, 4.6, "#334155")
    if estrela_dentro:
        f += estrela(x + 46, y - 9, 5.5, "#f5c443")
    return f


# ------------------------------------------------------------ axudas 066 (batido)
def mango(x, y, t=1.0):
    f = [elipse(0, 0, 7.2, 5.0, f="#f5c443", s=LIÑA, sw=1.2),
         elipse(2.2, -1.2, 3.2, 2.2, f="#fb923c66"),
         ruta("M-6.8 -1 Q-9 -4 -7 -6", s="#3f9a5e", sw=1.3)]
    return poner(f, e=t, dx=x, dy=y)


def prato_uvas(x, y):
    f = [elipse(x, y + 2, 11, 3.8, f=BRANCO, s=LIÑA, sw=1.2)]
    for dx, dy in [(-4, -1), (0, -2), (4, -1), (-2, 1.2), (2, 1.2)]:
        f.append(elipse(x + dx, y + dy, 2.4, 2.0, f="#7e22ce", s=LIÑA, sw=.8))
    return f


def batedora(x, y, cor_batido=None, vibrando=False):
    f = [rrect(x - 10, y + 8, 20, 14, 2.5, f="#e2574c", s=LIÑA, sw=1.4),
         elipse(x, y + 15, 2.6, 2.6, f=BRANCO, s=LIÑA, sw=.9),
         poli([(x - 8, y + 8), (x + 8, y + 8), (x + 11, y - 14), (x - 11, y - 14)],
              f="#dbeafeaa", s=LIÑA, sw=1.4)]
    if cor_batido:
        f.append(poli([(x - 7.5, y + 7.5), (x + 7.5, y + 7.5), (x + 9.2, y - 6), (x - 9.2, y - 6)],
                      f=cor_batido, s="#eab308", sw=.9))
    f.append(rrect(x - 12, y - 18, 24, 5, 2, f="#475569", s=LIÑA, sw=1.2))
    if vibrando:
        f += liñas(f"M{x-16} {y-8} L{x-13} {y-5} M{x+16} {y-8} L{x+13} {y-5} M{x-17} {y} L{x-14} {y}", "#6b4bb0", 1.5)
    return f


# ------------------------------------------------------------ axudas 067 (torre)
def cubo(x, y, s=11, cor="#f5c443"):
    return [rrect(x - s / 2, y - s, s, s, 1.5, f=cor, s=LIÑA, sw=1.3),
            ruta(f"M{x-s/2+2} {y-s+2.5} L{x+s/2-2} {y-s+2.5}", s="#ffffff88", sw=1.2)]


def cilindro(x, y, w=14, h=8, cor="#3b82f6"):
    return [rrect(x - w / 2, y - h, w, h, 3, f=cor, s=LIÑA, sw=1.3),
            elipse(x - w / 2, y - h / 2, 2.2, h / 2, f="#60a5fa", s=LIÑA, sw=1.1)]


def pelota(x, y, r=6.8, cor="#e2574c"):
    return [elipse(x, y - r, r, r, f=cor, s=LIÑA, sw=1.4),
            elipse(x - r * .3, y - r * 1.35, r * .24, r * .18, f="#ffffffaa")]


# ------------------------------------------------------------ axudas 068 (picnic)
def cesta_picnic(x, y, t=1.0):
    f = [ruta("M-12 -2 Q0 -18 12 -2", s="#92400e", sw=2.6),
         rrect(-15, -4, 30, 18, 2.5, f="#d4a35a", s=LIÑA, sw=1.5),
         ruta("M-15 2 L15 2 M-15 8 L15 8 M-6 -4 L-6 14 M6 -4 L6 14", s="#92400e", sw=1.0),
         rrect(-16, -6, 32, 4, 1.5, f="#e3b671", s=LIÑA, sw=1.2)]
    return poner(f, e=t, dx=x, dy=y)


def bocadillo(x, y, t=1.0):
    return poner([poli([(-9, 3), (9, 3), (0, -7)], f="#f5deb3", s=LIÑA, sw=1.2),
                  ruta("M-6 0 L6 0", s="#4f9b5e", sw=2.0),
                  ruta("M-5 1.5 L5 1.5", s="#f59e0b", sw=1.4)], e=t, dx=x, dy=y)


# ------------------------------------------------------------ axudas 069 (prado)
def prado():
    f = fondo("#cfe9fa") + chao(60, "#85c26f", "#5e9c4a")
    for tx, ty in [(22, 82), (48, 88), (110, 84), (138, 89), (78, 92)]:
        f += [elipse(tx - 2, ty, 2.2, 2.2, f="#4f9b5e"), elipse(tx + 2, ty, 2.2, 2.2, f="#4f9b5e"),
              elipse(tx, ty - 2, 2.2, 2.2, f="#4f9b5e")]
    return f


def salton(x, y, t=1.0, saltando=False):
    f = [elipse(0, 0, 8.2, 3.2, f="#65a30d", s=LIÑA, sw=1.1),
         elipse(7.5, -1.5, 3.2, 2.8, f="#65a30d", s=LIÑA, sw=1.1),
         elipse(8.6, -2.2, .85, .85, f=NEGRO),
         ruta("M9.5 -3.5 L14 -7 M8.5 -3.8 L11 -8.5", s="#365314", sw=.9)]
    if saltando:
        f += [ruta("M-3 1 L-12 -6 L-15 4", s="#4d7c0f", sw=2.0),
              ruta("M2 1 L-3 -5 L-6 5", s="#4d7c0f", sw=1.8)]
    else:
        f += [ruta("M-3 1 L-9 -4 L-11 4", s="#4d7c0f", sw=2.0),
              ruta("M3 2 L4 5 M-1 2 L-2 5", s="#4d7c0f", sw=1.3)]
    return poner(f, e=t, dx=x, dy=y)


# ============================================================ 063 · Nuca a foca
def conto_063_s3_1():
    f = paisaxe_xeo()
    f += foca(72, 82, 1.35)
    f += lua_icona(134, 82, 24, ollos="abertos", cabeza=-8)
    f += [ruta("M126 62 Q134 54 142 62 Z", f="#e2574c", s=LIÑA, sw=1.1), elipse(134, 57, 2.2, 2.2, f=BRANCO)]
    return f


def conto_063_s3_2():
    f = paisaxe_xeo(raia=True)
    f += foca(64, 82, 1.35, aleta_arriba=True, cansa=True)
    f += golpes(80, 78, 8, "#94a3b8", 4, -150, -30)
    return f


def conto_063_s3_3():
    f = paisaxe_xeo(buraco="pequeno")
    f += foca(46, 82, 1.25)
    f += gaivota_bufanda(96, 76, 1.25, espello=True)
    f += golpes(80, 78, 5, "#f59e0b", 3, -150, -30)
    return f


def conto_063_s3_4():
    f = paisaxe_xeo(gretas=True)
    f += foca(40, 82, 1.2, aleta_arriba=True)
    f += gaivota_bufanda(80, 70, 1.15)
    f += raposo_branco(122, 78, 1.15, espello=True)
    f += golpes(80, 82, 12, "#3a86b8", 6, -160, -20)
    return f


def conto_063_s3_5():
    f = paisaxe_xeo(buraco="grande")
    f += foca(38, 82, 1.18) + peixe_prata(58, 76, 1.0, -15)
    f += gaivota_bufanda(82, 66, 1.12) + peixe_prata(96, 62, .95, 10)
    f += raposo_branco(128, 78, 1.1, espello=True) + peixe_prata(110, 75, .95, 12)
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_063_s3_6():
    f = paisaxe_xeo(buraco="grande")
    f += oso_encaixado(80, 80, 1.15)
    f += foca(28, 86, 1.05) + gaivota_bufanda(126, 62, 1.0, espello=True) + raposo_branco(134, 88, .95, espello=True)
    return f


# ============================================================ 064 · A cola perdida
def conto_064_s4_1():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += pegadas([(30, 88), (46, 86), (62, 88), (78, 86)])
    f += cr(SABELA, 94, 94, 52, man_e=(80, 72), man_d=(106, 66), mira=(-1, .2), boca="o", ollos="grandes")
    f += lua_icona(46, 94, 22, ollos="abertos", cabeza=10)
    return f


def conto_064_s4_2():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += pegadas([(32, 90), (50, 88), (68, 90), (86, 88)])
    f += cr(XIRAFA, 96, 94, 78, man_e=(82, 58), man_d=(110, 58), mira=(0, .3), boca="sorriso")
    f += manchas_xir(96, 56)
    f += cr(SABELA, 72, 96, 46, man_e=(60, 78), man_d=(84, 74), mira=(1, .1), boca="recta")
    return f


def conto_064_s4_3():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += cr(CEBRA, 102, 94, 54, man_e=(88, 72), man_d=(116, 72), mira=(-1, 0), boca="o")
    # cola de raias da cebra
    f += [ruta("M110 78 Q122 80 126 74", s="#1f1a1a", sw=3.2),
          ruta("M114 78 L116 79 M120 77 L122 76", s=BRANCO, sw=2.0)]
    f += cr(SABELA, 62, 95, 50, man_e=(50, 74), man_d=(86, 76), mira=(1, 0), boca="recta")
    return f


def conto_064_s4_4():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += abanico_pavo(108, 72, 26)
    f += cr(PAVO, 108, 94, 52, man_e=(94, 74), man_d=(122, 74), mira=(-1, 0), boca="sorriso")
    # cola de león con borla amarela asomando entre as plumas
    f += cola_leon(114, 76, -18, 1.1)
    f += cr(SABELA, 54, 95, 50, man_e=(42, 74), man_d=(74, 72), mira=(1, 0), boca="aberta", ollos="grandes")
    f += dedo((74, 72), (96, 72), SABELA["pel"], 2.3)
    return f


def conto_064_s4_5():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += pegadas([(24, 94), (48, 94), (72, 94), (96, 94), (120, 94)])
    f += abanico_pavo(134, 76, 18) + cr(PAVO, 134, 94, 42, boca="sorriso")
    f += cr(CEBRA, 102, 94, 44, boca="sorriso")
    f += cr(XIRAFA, 70, 94, 62, boca="sorriso") + manchas_xir(70, 62)
    f += cola_leon(24, 80, -10, .95)
    f += cr(SABELA, 36, 94, 48, man_e=(24, 74), man_d=(48, 66), mira=(0, 0), boca="aberta", ollos="risa")
    return f


def conto_064_s4_6():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f")
    f += cr(XIRAFA, 80, 94, 82, man_e=(64, 54), man_d=(96, 54), mira=(0, -.3), boca="aberta", ollos="risa")
    f += manchas_xir(80, 52)
    f += cola_leon(88, 34, -45, 1.05)
    f += cr(SABELA, 40, 86, 46, man_e=(28, 62), man_d=(54, 56), mira=(1, -.6), boca="o", brazos="arriba")
    f += cr(CEBRA, 120, 86, 48, man_e=(106, 56), man_d=(134, 62), mira=(-1, -.6), boca="aberta", brazos="arriba")
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-10)
    return f


# ============================================================ 065 · A estrela de Adrián
def conto_065_s1_1():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + caixa_formas(68, 68, 56, 26)
    f += adulta(AVO_ADR, 134, 95, 84, ((120, 58), (116, 68)), ((146, 58), (148, 68)), mira=(-1, .2), boca="sorriso")
    f += cr_sentada(ADRIAN, 42, 95, 50, man_e=(32, 74), man_d=(74, 62), mira=(1, .1), boca="recta")
    f += estrela(77, 60, 7.2, "#f5c443")
    return f


def conto_065_s1_2():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + caixa_formas(68, 68, 56, 26)
    f += adulta(AVO_ADR, 134, 95, 84, ((120, 58), (116, 68)), ((146, 58), (148, 68)), mira=(-1, .2), boca="sorriso")
    f += cr_sentada(ADRIAN, 44, 95, 50, man_e=(66, 62), man_d=(76, 62), mira=(1, .1), boca="triste")
    f += [elipse(38, 68, 3.2, 2.2, f="#ef4444aa"), elipse(50, 68, 3.2, 2.2, f="#ef4444aa")]
    f += estrela(77, 62, 7.5, "#f5c443")
    f += lua_icona(20, 95, 22, ollos="abertos", cabeza=8)
    return f


def conto_065_s1_3():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + alfombra(80, 90, 68, 10) + caixa_formas(96, 70, 52, 24)
    f += cr_sentada(ADRIAN, 52, 95, 54, man_e=(40, 68), man_d=(68, 64), mira=(0, .1), boca="o")
    f += estrela(58, 60, 9.5, "#f5c443") + dedo((68, 64), (63, 56), ADRIAN["pel"], 2.3)
    return f


def conto_065_s1_4():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # caixa de formas moi grande de cerca
    f += caixa_formas(34, 52, 96, 38)
    f += cr(ADRIAN, 126, 95, 48, man_e=(106, 50), man_d=(138, 72), mira=(-1, -.2), boca="o", ollos="grandes")
    f += dedo((106, 50), (114, 48), ADRIAN["pel"], 2.6)
    return f


def conto_065_s1_5():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + caixa_formas(62, 68, 56, 26, estrela_dentro=True)
    f += cr_sentada(ADRIAN, 36, 95, 50, man_e=(28, 68), man_d=(44, 68), mira=(1, 0), boca="aberta", ollos="risa")
    f += palmas(36, 62, ADRIAN["pel"], .18)
    f += adulta(AVO_ADR, 134, 95, 84, ((116, 58), (112, 56)), ((126, 62), (118, 60)), mira=(-1, .1), boca="aberta", ollos="risa")
    f += palmas(114, 56, AVO_ADR["pel"], .18)
    f += lua_icona(18, 95, 20, ollos="contentos", cabeza=8)
    return f


def conto_065_s1_6():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(AVO_ADR, 58, 95, 84, ((44, 52), (44, 34)), ((72, 52), (72, 34)), mira=(0, 0), boca="aberta", ollos="risa")
    # tapa diante da cara cun oco de estrela polo que asoma o ollo
    f += [rrect(36, 22, 44, 24, 3, f="#c89a64", s=LIÑA, sw=1.5)]
    f += estrela(58, 34, 9.0, "#f7f3e3")
    f += [elipse(58, 34, 2.8, 3.0, f=NEGRO), elipse(59, 33, .9, .9, f=BRANCO)]
    f += cr(ADRIAN, 118, 95, 50, man_e=(98, 64), man_d=(132, 74), mira=(-1, -.2), boca="aberta", ollos="risa")
    f += dedo((98, 64), (84, 52), ADRIAN["pel"], 2.3)
    return f


# ============================================================ 066 · Uvas ou mango
def conto_066_s2_1():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 62, 26)
    f += prato_uvas(62, 67)
    f += cr_sentada(ANXELA, 40, 95, 52, man_e=(32, 72), man_d=(56, 68), mira=(1, 0), boca="sorriso")
    f += cr_sentada(NOA, 120, 95, 52, man_e=(104, 66), man_d=(132, 72), mira=(-1, 0), boca="sorriso", ollos="pechados")
    f += mango(100, 62, 1.15)
    f += lua_icona(144, 95, 22, ollos="abertos", cabeza=-8)
    return f


def conto_066_s2_2():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 62, 26) + prato_uvas(60, 67)
    f += cr_sentada(ANXELA, 46, 95, 52, man_e=(36, 72), man_d=(60, 68), inclina=6, mira=(1, 0), boca="o")
    f += cr_sentada(NOA, 118, 95, 52, man_e=(94, 64), man_d=(130, 72), mira=(-1, 0), boca="sorriso")
    f += mango(82, 60, 1.15) + liñas("M72 58 Q74 54 72 50", "#f59e0b", 1.4)
    return f


def conto_066_s2_3():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 68, 26)
    f += batedora(80, 50)
    f += adulta(AVOA_ANX, 124, 95, 84, ((110, 58), (102, 62)), ((136, 58), (138, 68)), mira=(-1, .1), boca="sorriso")
    f += cr_sentada(ANXELA, 44, 95, 52, man_e=(34, 72), man_d=(66, 36), mira=(1, -.3), boca="aberta", ollos="risa")
    # dous anacos de mango entrando no vaso
    f += [elipse(74, 38, 4.2, 3.0, f="#f5c443", s=LIÑA, sw=1.0),
          elipse(84, 42, 4.2, 3.0, f="#f5c443", s=LIÑA, sw=1.0)]
    return f


def conto_066_s2_4():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 68, 26)
    f += batedora(80, 50, cor_batido="#f5c443", vibrando=True)
    f += adulta(AVOA_ANX, 124, 95, 84, ((108, 60), (92, 66)), ((136, 58), (138, 68)), mira=(-1, .1), boca="aberta", ollos="risa")
    f += cr_sentada(ANXELA, 42, 95, 52, man_e=(32, 54), man_d=(52, 54), mira=(1, -.1), boca="aberta", ollos="risa")
    return f


def conto_066_s2_5():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 62, 26) + prato_uvas(80, 67)
    f += cr_sentada(ANXELA, 44, 95, 52, man_e=(34, 72), man_d=(56, 62), mira=(1, 0), boca="sorriso", ollos="risa")
    f += [rrect(55, 56, 9, 12, 1.5, f="#f5c443", s=LIÑA, sw=1.1), ruta("M60 56 L53 49", s="#e2574c", sw=1.6)]
    f += cr_sentada(NOA, 118, 95, 52, man_e=(102, 62), man_d=(130, 72), mira=(-1, 0), boca="sorriso", ollos="risa")
    f += [rrect(97, 56, 9, 12, 1.5, f="#f5c443", s=LIÑA, sw=1.1), ruta("M101 56 L108 49", s="#e2574c", sw=1.6)]
    f += lua_icona(144, 95, 22, ollos="contentos", cabeza=-8)
    return f


def conto_066_s2_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 66, 26)
    f += cr_sentada(NOA, 78, 95, 52, man_e=(64, 72), man_d=(92, 66), mira=(0, .1), boca="o")
    f += [elipse(71, 56, 3.2, 2.2, f="#f472b6bb"), elipse(85, 56, 3.2, 2.2, f="#f472b6bb")]
    f += [rrect(72, 57, 12, 14, 1.5, f="#f5c443", s=LIÑA, sw=1.2), ruta("M78 57 L78 48", s="#e2574c", sw=1.6)]
    # burbullas amarelas medrando: unha ben grande!
    f += [elipse(70, 52, 4.5, 4.5, f="#fde047", s="#ca8a04", sw=1.1),
          elipse(85, 49, 7.5, 7.5, f="#fde047", s="#ca8a04", sw=1.2),
          elipse(88, 60, 4.0, 4.0, f="#fde047", s="#ca8a04", sw=1.0)]
    f += cr_sentada(ANXELA, 34, 95, 46, boca="aberta", ollos="risa")
    f += adulta(AVOA_ANX, 126, 95, 82, ((112, 58), (110, 68)), ((138, 58), (140, 68)), mira=(-1, .1), boca="aberta", ollos="risa")
    return f


# ============================================================ 067 · A torre de Daniel
def conto_067_s3_1():
    f = cuarto("#eef2f6", "#d8c3a5", "#a68a64", y=68)
    f += adulta(PAPA_DAN, 128, 95, 78, ((114, 58), (110, 68)), ((140, 58), (142, 68)), cadeira=(126, 80), mira=(-1, .2), boca="sorriso")
    f += cr_sentada(DANIEL, 46, 95, 52, man_e=(34, 74), man_d=(62, 72), mira=(1, .1), boca="o", ollos="grandes")
    f += pelota(100, 94, 7.5, "#e2574c") + liñas("M80 86 L92 86", "#e2574c", 1.5)
    f += xiro_formas(cubo(82, 78, 12, "#f5c443"), 28, 82, 72)
    return f


def conto_067_s3_2():
    f = cuarto("#eef2f6", "#d8c3a5", "#a68a64", y=68)
    f += cr_sentada(DANIEL, 46, 95, 52, man_e=(34, 78), man_d=(58, 78), mira=(1, .1), boca="triste")
    # bloques caídos polo chan
    f += xiro_formas(cubo(74, 94, 11, "#f5c443"), -18, 74, 88)
    f += xiro_formas(cubo(94, 94, 11, "#3b82f6"), 24, 94, 88)
    f += xiro_formas(cubo(112, 94, 11, "#4f9b5e"), -10, 112, 88)
    f += pelota(132, 94, 6.8, "#e2574c") + lua_icona(144, 92, 22, ollos="abertos", cabeza=-10)
    return f


def conto_067_s3_3():
    f = cuarto("#eef2f6", "#d8c3a5", "#a68a64", y=68)
    f += cr_sentada(DANIEL, 40, 95, 52, man_e=(28, 76), man_d=(58, 78), mira=(1, .2), boca="sorriso")
    f += adulta(PAPA_DAN, 128, 95, 76, ((114, 60), (110, 70)), ((140, 60), (142, 70)), cadeira=(124, 80), mira=(-1, .2), boca="sorriso")
    # pelota roda, cilindro roda, cubo queda quieto
    f += pelota(68, 92, 6.5, "#e2574c") + liñas("M58 84 L65 84", "#e2574c", 1.3)
    f += cilindro(90, 92, 14, 9, "#3b82f6") + liñas("M80 82 L88 82", "#3b82f6", 1.3)
    f += cubo(112, 92, 12, "#f5c443")
    return f


def conto_067_s3_4():
    f = cuarto("#eef2f6", "#d8c3a5", "#a68a64", y=68)
    # torre firme: 2 cubos amarelos + pelota vermella enriba
    f += cubo(94, 94, 15, "#f5c443") + cubo(94, 79, 15, "#f5c443")
    f += pelota(94, 64, 7.2, "#e2574c")
    f += cr_sentada(DANIEL, 52, 95, 52, man_e=(40, 76), man_d=(64, 76), mira=(1, -.1), boca="o", ollos="grandes")
    return f


def conto_067_s3_5():
    f = cuarto("#eef2f6", "#d8c3a5", "#a68a64", y=68)
    f += cubo(80, 94, 15, "#f5c443") + cubo(80, 79, 15, "#f5c443") + pelota(80, 64, 7.2, "#e2574c")
    f += adulta(PAPA_DAN, 122, 95, 76, ((110, 60), (108, 70)), ((134, 60), (138, 70)), cadeira=(118, 80), mira=(-1, .1), boca="o")
    f += liñas("M96 60 L106 60 M95 66 L104 66", "#38bdf8", 1.5)
    f += cr_sentada(DANIEL, 42, 95, 50, man_e=(32, 70), man_d=(52, 70), mira=(1, 0), boca="aberta", ollos="risa")
    f += palmas(42, 62, DANIEL["pel"], .18)
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_067_s3_6():
    f = cuarto("#eef2f6", "#d8c3a5", "#a68a64", y=68)
    f += [rrect(68, 48, 78, 36, 5, f="#6b8e9b", s=LIÑA, sw=1.7),
          rrect(72, 68, 70, 16, 3, f="#7ea2b0", s=LIÑA, sw=1.4)]
    # cilindro azul baixo o sofá e só o cu e pés de papá asomando!
    f += cilindro(106, 94, 14, 8, "#3b82f6")
    f += [elipse(112, 86, 10, 7.5, f="#334155", s=LIÑA, sw=1.4),
          ruta("M106 86 L104 94 M118 86 L120 94", s="#4f9b5e", sw=5.4),
          elipse(103, 95, 4.6, 2.8, f="#4f9b5e", s=LIÑA, sw=1.2),
          elipse(121, 95, 4.6, 2.8, f="#4f9b5e", s=LIÑA, sw=1.2)]
    f += cr_sentada(DANIEL, 38, 95, 50, man_e=(26, 76), man_d=(58, 72), mira=(1, .1), boca="aberta", ollos="risa")
    f += dedo((58, 72), (82, 80), DANIEL["pel"], 2.3)
    return f


# ============================================================ 068 · O bocadillo de Iria
def conto_068_s4_1():
    f = prado() + [rrect(36, 72, 88, 22, 2, f="#fef3c7", s="#d8342c", sw=1.6)]
    f += cesta_picnic(80, 78, 1.0)
    # zume laranxa volcado no mantel
    f += [elipse(108, 86, 11, 4.0, f="#f97316"),
          rrect(94, 76, 9, 10, 1.2, f="#dbeafe", s=LIÑA, sw=1.1)]
    f += cr_sentada(IRIA, 48, 94, 50, man_e=(36, 74), man_d=(66, 72), mira=(1, 0), boca="o", ollos="grandes")
    f += adulta(AVOA_IRIA, 128, 94, 80, ((116, 60), (112, 70)), ((140, 60), (144, 70)), cadeira=(126, 80), mira=(-1, .1), boca="sorriso")
    return f


def conto_068_s4_2():
    f = prado() + [rrect(36, 72, 88, 22, 2, f="#fef3c7", s="#d8342c", sw=1.6)]
    f += cesta_picnic(78, 76, .95)
    f += cr_sentada(IRIA, 48, 94, 50, man_e=(36, 76), man_d=(62, 82), mira=(1, .2), boca="aberta", ollos="risa")
    f += [rrect(58, 79, 9, 7, 1, f=BRANCO, s=LIÑA, sw=.9)]
    f += adulta(AVOA_IRIA, 124, 94, 80, ((108, 62), (96, 80)), ((136, 60), (138, 70)), cadeira=(122, 80), mira=(-1, .2), boca="aberta", ollos="risa")
    f += [rrect(92, 78, 9, 7, 1, f=BRANCO, s=LIÑA, sw=.9)]
    f += lua_icona(106, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_068_s4_3():
    f = prado() + [rrect(36, 72, 88, 22, 2, f="#fef3c7", s="#d8342c", sw=1.6)]
    f += cesta_picnic(76, 76, .95)
    f += cr_sentada(IRIA, 42, 94, 50, man_e=(58, 70), man_d=(66, 72), mira=(1, 0), boca="triste")
    f += lua_icona(92, 92, 24, ollos="abertos", cabeza=8)
    f += adulta(AVOA_IRIA, 128, 94, 80, ((112, 60), (102, 74)), ((140, 60), (144, 70)), cadeira=(126, 80), mira=(-1, .2), boca="sorriso")
    f += [poli([(98, 75), (106, 75), (102, 69)], f="#fde047", s=LIÑA, sw=.9)]
    return f


def conto_068_s4_4():
    f = prado() + [rrect(36, 72, 88, 22, 2, f="#fef3c7", s="#d8342c", sw=1.6)]
    f += cesta_picnic(100, 76, .92)
    f += cr_sentada(IRIA, 48, 94, 50, man_e=(42, 84), man_d=(54, 84), mira=(1, 0), boca="sorriso")
    f += adulta(AVOA_IRIA, 126, 94, 80, ((110, 62), (96, 76)), ((138, 60), (140, 70)), cadeira=(124, 80), mira=(-1, .2), boca="sorriso")
    f += [elipse(84, 82, 10, 3.8, f=BRANCO, s=LIÑA, sw=1.1)] + bocadillo(84, 80, .85)
    return f


def conto_068_s4_5():
    f = prado() + [rrect(36, 72, 88, 22, 2, f="#fef3c7", s="#d8342c", sw=1.6)]
    f += [rrect(86, 72, 8, 12, 1.2, f="#f97316", s=LIÑA, sw=1.1)]
    f += cr_sentada(IRIA, 52, 94, 52, man_e=(40, 74), man_d=(62, 74), mira=(0, 0), boca="aberta", ollos="risa")
    f += [elipse(52, 84, 11, 3.8, f=BRANCO, s=LIÑA, sw=1.1)] + bocadillo(52, 81, 1.0)
    f += adulta(AVOA_IRIA, 124, 94, 80, ((112, 60), (110, 70)), ((136, 60), (140, 70)), cadeira=(122, 80), mira=(-1, .1), boca="sorriso")
    return f


def conto_068_s4_6():
    f = prado() + [rrect(36, 72, 88, 22, 2, f="#fef3c7", s="#d8342c", sw=1.6)]
    # a avoa sostén a cesta enorme diante da cara: só asoman o sombreiro e os cóbados!
    f += adulta(AVOA_IRIA, 106, 94, 82, ((86, 60), (92, 54)), ((126, 60), (120, 54)), cadeira=(106, 80), mira=(0, 0), boca="sorriso")
    f += cesta_picnic(106, 52, 1.38)
    f += cr_sentada(IRIA, 46, 94, 50, man_e=(36, 68), man_d=(56, 68), mira=(1, 0), boca="aberta", ollos="risa")
    f += palmas(46, 62, IRIA["pel"], .18)
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-10)
    return f


# ============================================================ 069 · O saltón de Mauro
def conto_069_s1_1():
    f = prado()
    f += adulta(MAMA_MAU, 124, 94, 78, ((112, 60), (108, 70)), ((136, 60), (140, 70)), cadeira=(122, 80), mira=(-1, .2), boca="sorriso")
    # Mauro descalzo levantando un pé polos cóxegas
    f += cr(MAURO, 58, 94, 52, man_e=(44, 70), man_d=(72, 70), pe_d=(72, 80), mira=(0, .2), boca="o", ollos="grandes")
    f += liñas("M72 88 L76 84 M66 88 L62 84", "#4f9b5e", 1.5)
    return f


def conto_069_s1_2():
    f = prado()
    f += adulta(MAMA_MAU, 126, 94, 78, ((114, 60), (110, 70)), ((138, 60), (142, 70)), cadeira=(124, 80), mira=(-1, .1), boca="sorriso")
    f += cr(MAURO, 62, 88, 52, man_e=(44, 64), man_d=(80, 64), pe_e=(58, 94), pe_d=(74, 80), mira=(0, 0), boca="aberta", ollos="risa")
    return f


def conto_069_s1_3():
    f = prado()
    f += salton(96, 68, 1.35, saltando=True)
    f += cr_sentada(MAURO, 48, 94, 50, man_e=(36, 74), man_d=(62, 76), mira=(1, -.3), boca="o", ollos="grandes")
    f += lua_icona(136, 92, 22, ollos="abertos", cabeza=-10)
    return f


def conto_069_s1_4():
    f = prado()
    f += adulta(MAMA_MAU, 130, 94, 78, ((114, 58), (110, 56)), ((122, 62), (116, 60)), cadeira=(128, 80), mira=(-1, .1), boca="aberta", ollos="risa")
    f += palmas(112, 56, MAMA_MAU["pel"], .18)
    f += salton(92, 64, 1.15, saltando=True)
    f += cr(MAURO, 56, 78, 48, man_e=(42, 52), man_d=(70, 52), pe_e=(44, 72), pe_d=(68, 72), mira=(1, -.2), boca="aberta", ollos="risa", brazos="arriba")
    return f


def conto_069_s1_5():
    f = prado()
    # Mauro tumbado boca arriba sobre trevos rindo cos pés ao aire
    f += [ruta("M42 82 L84 82", s="#f7f3e3", sw=12),
          ruta("M82 82 L94 68 M86 82 L102 72", s="#4f9b5e", sw=5.0),
          elipse(36, 78, 10.5, 9.8, f="#f4be94", s=LIÑA, sw=1.5),
          elipse(34, 75, 1.3, 1.3, f=NEGRO), elipse(40, 75, 1.3, 1.3, f=NEGRO),
          ruta("M34 81 Q38 85 42 81 Z", f="#b91c1c", s=LIÑA, sw=.9)]
    f += salton(24, 70, 1.0)
    f += lua_icona(128, 92, 22, ollos="abertos", cabeza=-10)
    return f


def conto_069_s1_6():
    f = prado()
    f += adulta(MAMA_MAU, 96, 94, 82, ((82, 58), (74, 68)), ((110, 58), (118, 66)), pe_e=(86, 86), pe_d=(108, 86), mira=(-1, .2), boca="aberta", ollos="risa")
    f += cr(MAURO, 56, 94, 50, man_e=(42, 72), man_d=(74, 68), mira=(1, 0), boca="aberta", ollos="risa")
    f += lua_icona(140, 94, 22, ollos="abertos", cabeza=-8)
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "063_s3": ("Nuca a foca busca peixe sobre o xeo liso.", "Nuca dá coa aleta e só deixa unha raiíña.",
               "A gaivota da bufanda vermella fai un furadiño.", "A foca, a gaivota e o raposo rompen o xeo.",
               "Os tres amigos sacan un peixe do buraco.", "O oso polar encaixado polo cu no buraco."),
    "064_s4": ("Sabela sen cola segue as pegadas de pintura.", "Sabela busca baixo as patas longas da xirafa.",
               "A cola da cebra ten raias.", "Asoma a borla amarela entre as plumas do pavo.",
               "Sabela desfila cos tres animais que visitou.", "A cola queda alta na xirafa e non chegan."),
    "065_s1": ("Adrián empuxa a estrela no oco cadrado.", "Adrián ponse vermello empuxando a estrela.",
               "Adrián percorre co dedo as puntas da estrela.", "O dedo de Adrián atopa o oco con puntas.",
               "A estrela cae dentro e todos aplauden.", "O avó mira polo oco da estrela."),
    "066_s2": ("Ánxela come uvas e Noa cheira o mango.", "Ánxela achégase a cheirar o mango.",
               "Ánxela bota dous anacos de mango na batedora.", "A batedora vibra e o batido queda amarelo.",
               "As dúas beben felices o batido amarelo.", "Noa sopra e saen burbullas amarelas grandes."),
    "067_s3": ("A torre cae e a pelota vermella marcha.", "Bloques caídos polo chan e pelota rodando.",
               "Pelota e cilindro rodan; o cubo queda quieto.", "Dous cubos abaixo sosteñen a pelota.",
               "Papá sopra e a torre non cae.", "Só se ven o cu e os pés de papá baixo o sofá."),
    "068_s4": ("Iria tira da cesta e cae o zume laranxa.", "Iria e a avoa limpan o mantel con panos.",
               "Lúa senta quieta e recibe queixo da avoa.", "Iria agarda coas mans quietas nas pernas.",
               "Iria come feliz o bocadillo no prato.", "A cesta tapa a avoa e só se ve o sombreiro."),
    "069_s1": ("Mauro descalzo encolle o pé polas cóxegas.", "Mauro de puntiñas nun pé só.",
               "Un saltón verde grande brinca no prado.", "Mauro brinca coma o saltón detrás del.",
               "Mauro cae rindo nos trevos co saltón.", "Mamá descalza encolle os pés polas cóxegas."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
