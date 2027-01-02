#!/usr/bin/env python3
"""Láminas dos contos 131 a 135 (de 4 a 5 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta as _adulta0, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import gota_auga
from debuxos_23_a import bigote
from debuxos_23_c import armazon_lentes
from debuxos_45_a import cr4, cr4_s, lua_pano, MESTRA121, NELA123, AVO123, XURXO, BRUNO124, venda

def adulta(asp, x, chan_y, alto, ba=None, bd=None, **kw):
    e = alto / 130
    hx, hy = kw["cadeira"] if kw.get("cadeira") else (x, chan_y - 52 * e)
    sx, sy = hx + kw.get("inclina", 0), hy - 46 * e
    if ba is None:
        ba = ((sx - 15 * e, sy + 28 * e), (sx - 17 * e, sy + 48 * e))
    if bd is None:
        bd = ((sx + 15 * e, sy + 28 * e), (sx + 17 * e, sy + 48 * e))
    return _adulta0(asp, x, chan_y, alto, ba, bd, **kw)


# ------------------------------------------------------------ personaxes
HUGO131 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5b3418", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
MARTINO132 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#c4b998", roupa="#2c553b", pantalon="#334155", zapatos="#5a3a2a")
ROSA132 = dict(pel="#f4be94", pelo="curto", cor_pelo="#1f1a1a", roupa="#f5c443", pantalon="#3c5a80", zapatos="#7a4a24")
PAPA132 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#3b82f6", pantalon="#1f2937", zapatos="#e2574c")

LUCIA133 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#1f1a1a", lazo="#d8b4fe", roupa="#a855f7", pantalon="#4b5563", zapatos="#581c87")
MAMA133 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#3f9a5e", abrigo=True, pantalon="#334155", zapatos="#3f2b1e")

IAGO134 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6e4426", roupa="#f7f3e3", raias="#2f6fc4", pantalon="#334155", zapatos="#3f2b1e")
SARA134 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#e8bd55", roupa="#f7f3e3", peto="#e2574c", pantalon="#e2574c", zapatos="#7f1d1d")
MAMA134 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#4a2c1a", roupa="#f7f3e3", mandil="#3b82f6", falda="#4b5563", zapatos="#5a3a2a")
PAPA134 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#4b9c5c", pantalon="#334155", zapatos="#3f2b1e")

AVOA135 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#d1d5db", roupa="#7e22ce", abrigo=True, pantalon="#4b5563", zapatos="#3f2b1e")
SEÑOR135 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#f7f3e3", chaleco="#f97316", pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def bicho_bola(x, y, t=1.0, feito_bola=False):
    if feito_bola:
        return poner([elipse(0, 0, 5.2, 5.0, f="#64748b", s=LIÑA, sw=1.2),
                      ruta("M-3.5 -1 Q0 -3.5 3.5 -1 M-4 1.5 Q0 -1 4 1.5", s="#cbd5e1", sw=.9)], e=t, dx=x, dy=y)
    f = [elipse(0, 0, 8.2, 4.2, f="#64748b", s=LIÑA, sw=1.2),
         ruta("M-4 -3.6 L-4 3.6 M0 -4 L0 4 M4 -3.6 L4 3.6", s="#cbd5e1", sw=.9)]
    for dx in (-6, -4, -2, 0, 2, 4, 6):
        f.append(ruta(f"M{dx} 3.6 L{dx-.6} 6.6", s="#334155", sw=1.0))
    return poner(f, e=t, dx=x, dy=y)


def hotel_bichos(x=54, y=56, w=54, h=38, pina=True, hospedes=False):
    f = [rrect(x, y, w, h, 2, f="#b9773f", s=LIÑA, sw=1.5),
         rrect(x + 3, y + 3, w - 6, h - 6, 1, f="#6b4423"),
         # canas
         elipse(x + 12, y + 12, 3.2, 3.2, f="#d6c5a3", s=LIÑA, sw=.8),
         elipse(x + 19, y + 12, 3.2, 3.2, f="#d6c5a3", s=LIÑA, sw=.8),
         elipse(x + 15, y + 18, 3.2, 3.2, f="#d6c5a3", s=LIÑA, sw=.8)]
    if pina:
        f += [elipse(x + 38, y + 16, 6.5, 8.5, f="#7a4c21", s=LIÑA, sw=1.1),
              ruta(f"M{x+34} {y+14} L{x+42} {y+18} M{x+34} {y+18} L{x+42} {y+14}", s="#4a2c1a", sw=1.0)]
    if hospedes:
        # 2 caracois, 1 araña e 1 bicho feito bola
        f += [elipse(x + 14, y + 30, 4.0, 3.6, f="#c48a4a", s=LIÑA, sw=.9),
              elipse(x + 28, y + 30, 4.0, 3.6, f="#c48a4a", s=LIÑA, sw=.9),
              elipse(x + 42, y + 29, 2.2, 2.0, f=NEGRO),
              ruta(f"M{x+42} {y+29} L{x+42} {y+10}", s="#e2e8f0", sw=.7)]
        f += bicho_bola(x + 15, y + 18, .55, feito_bola=True)
    return f


def folla(x, y, t=1.0, cor="#dc2626", xiro=0):
    f = [ruta("M0 8 C-10 2 -10 -10 0 -14 C10 -10 10 2 0 8 Z", f=cor, s=LIÑA, sw=1.2),
         ruta("M0 11 L0 -11", s="#7f1d1d", sw=1.0)]
    return xiro_formas(poner(f, e=t, dx=x, dy=y), xiro, x, y)


def cubino(x, y, s=11):
    return [rrect(x - s / 2, y - s / 2, s, s, 2, f="#bae6fd", s="#0284c7", sw=1.3),
            ruta(f"M{x-s/2+2} {y-s/2+3} L{x+s/2-3} {y-s/2+3}", s=BRANCO, sw=1.5)]


def lupa(x, y, t=1.0):
    return poner([ruta("M4 4 L12 12", s="#7a4c21", sw=2.6),
                  elipse(0, 0, 6.2, 6.2, f="#e0f2fe88", s="#334155", sw=1.6)], e=t, dx=x, dy=y)


def percha_balanza(x, y, inclina=0, esq=(), dta=()):
    """Percha con dous vasos colgando."""
    dx = 28
    dy = inclina
    f = [ruta(f"M{x} {y-16} L{x} {y-6}", s="#475569", sw=1.6),
         ruta(f"M{x-dx} {y+dy} L{x} {y-8} L{x+dx} {y-dy} Z", f=None, s="#8c5b2b", sw=2.2),
         ruta(f"M{x-dx} {y+dy} L{x-dx} {y+dy+16} M{x+dx} {y-dy} L{x+dx} {y-dy+16}", s="#64748b", sw=1.1),
         rrect(x - dx - 7, y + dy + 16, 14, 12, 1.5, f="#fef3c7", s=LIÑA, sw=1.2),
         rrect(x + dx - 7, y - dy + 16, 14, 12, 1.5, f="#fef3c7", s=LIÑA, sw=1.2)]
    for obj in esq:
        f += poner(obj, dx=x - dx, dy=y + dy + 18)
    for obj in dta:
        f += poner(obj, dx=x + dx, dy=y - dy + 18)
    return f


def feira_noite():
    f = fondo("#1e293b") + chao(66, "#334155", "#0f172a")
    cores = ("#fde047", "#f472b6", "#38bdf8", "#4ade80", "#f97316")
    for i in range(9):
        f.append(elipse(12 + i * 17, 10 + (i % 2) * 4, 2.8, 2.8, f=cores[i % 5]))
    f.append(ruta("M0 10 Q80 18 160 10", s="#94a3b8", sw=.9))
    return f


def noria(cx, cy, r=28):
    f = [ruta(f"M{cx} {cy} L{cx-18} {cy+r+12} M{cx} {cy} L{cx+18} {cy+r+12}", s="#94a3b8", sw=2.2),
         elipse(cx, cy, r, r, f=None, s="#e2e8f0", sw=2.0)]
    for k in range(8):
        a = k * 45
        p = [ruta(f"M0 0 L0 {-r}", s="#cbd5e1", sw=.9),
             rrect(-4.5, -r - 3.5, 9, 7, 1.5, f="#3b82f6" if k % 2 else "#f5c443", s=LIÑA, sw=.9)]
        f += xiro_formas(poner(p, dx=cx, dy=cy), a, cx, cy)
    return f


# ============================================================ 131 · O hotel de bichos
def conto_131_s3_1():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a")
    # dúas follas de papel: moitas patas vs bóla
    f += [rrect(44, 72, 32, 20, 1.5, f=BRANCO, s=LIÑA, sw=1.2)] + bicho_bola(60, 82, .9, False)
    f += [rrect(88, 72, 32, 20, 1.5, f=BRANCO, s=LIÑA, sw=1.2)] + bicho_bola(104, 82, .95, True)
    f += cr4(NELA123, 26, 94, 56, man_e=(16, 74), man_d=(44, 78), mira=(1, .2), boca="sorriso")
    f += cr4(HUGO131, 134, 94, 56, boca="o")
    return f


def conto_131_s3_2():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a")
    f += [elipse(80, 84, 18, 8, f="#a16207", s=LIÑA, sw=1.1)] + bicho_bola(80, 82, 1.45, False)
    f += cr4_s(NELA123, 44, 95, 56, man_e=(32, 76), man_d=(64, 78), mira=(1, .2), boca="aberta", ollos="risa")
    f += cr4_s(HUGO131, 120, 95, 54, mira=(-1, .2), boca="o")
    return f


def conto_131_s3_3():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a")
    f += [elipse(80, 84, 18, 8, f="#a16207", s=LIÑA, sw=1.1)] + bicho_bola(80, 82, 1.55, True)
    f += cr4(NELA123, 42, 94, 56, man_e=(30, 74), man_d=(62, 68), mira=(1, .2), boca="o", ollos="grandes")
    f += lupa(66, 68, 1.05)
    f += cr4(HUGO131, 122, 94, 56, man_e=(102, 76), man_d=(134, 76), mira=(-1, .2), boca="o")
    return f


def conto_131_s3_4():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a")
    # dúas follas superpostas co bicho no medio!
    f += [rrect(40, 68, 46, 24, 1.5, f="#fef3c7", s=LIÑA, sw=1.3),
          rrect(74, 68, 46, 24, 1.5, f="#dbeafe", s=LIÑA, sw=1.3),
          rrect(74, 68, 12, 24, 0, f="#bbf7d0", s=LIÑA, sw=1.1)] + bicho_bola(80, 80, .85, False)
    f += cr4_s(NELA123, 28, 95, 54, boca="aberta", ollos="risa")
    f += cr4_s(HUGO131, 134, 95, 54, boca="o", ollos="grandes")
    f += lua_pano(80, 96, 18, ollos="abertos", cabeza=-8)
    return f


def conto_131_s3_5():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + hotel_bichos(52, 54, 56, 40, pina=True)
    f += cr4(NELA123, 30, 94, 56, man_e=(18, 74), man_d=(48, 82), mira=(1, .2), boca="sorriso")
    f += cr4(HUGO131, 132, 94, 56, man_e=(122, 68), man_d=(142, 68), mira=(-1, 0), boca="aberta", ollos="risa")
    f += palmas(132, 62, HUGO131["pel"], .18)
    return f


def conto_131_s3_6():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + hotel_bichos(50, 50, 60, 44, pina=True, hospedes=True)
    f += cr4_s(NELA123, 32, 95, 52, man_e=(20, 76), man_d=(48, 72), mira=(1, -.1), boca="o")
    f += lupa(50, 70, .95)
    f += cr4_s(HUGO131, 130, 95, 52, mira=(-1, 0), boca="sorriso")
    return f


def conto_131_s3_7():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += [rrect(20, 72, 24, 18, 1.5, f=BRANCO, s=LIÑA, sw=1.2)] + estrela(32, 81, 5.5, "#f5c443")
    f += adulta(MESTRA121, 86, 95, 72, ((70, 66), (76, 78)), ((102, 66), (96, 78)), cadeira=(86, 84), mira=(0, .1), boca="triste")
    cx, cy, e = cabeza_de(86, 95, 72)
    # (lentes xa debuxadas en MESTRA121)
    f += golpes(86, 88, 8, "#e2574c", 4, -150, -30)
    f += cr4(NELA123, 32, 95, 54, boca="sorriso") + cr4(HUGO131, 134, 95, 56, boca="aberta", ollos="risa")
    return f


# ============================================================ 132 · A folla máis vermella
def conto_132_s4_1():
    f = fondo("#fde68a") + chao(66, "#b89b5e", "#8c703c") + arbore(24, 68, 44, "#d97706") + arbore(140, 68, 42, "#ea580c")
    f += cr4(MARTINO132, 52, 94, 58, man_e=(40, 74), man_d=(68, 48), mira=(1, -.1), boca="aberta", ollos="risa")
    f += folla(70, 42, 1.35, "#f87171", -12)
    f += cr4(ROSA132, 112, 94, 56, man_e=(94, 62), man_d=(124, 74), mira=(-1, 0), boca="sorriso")
    f += folla(92, 58, .72, "#991b1b", 12)
    return f


def conto_132_s4_2():
    f = fondo("#fde68a") + chao(66, "#b89b5e", "#8c703c")
    f += cr4(MARTINO132, 56, 94, 58, man_e=(26, 62), man_d=(86, 62), mira=(1, 0), boca="aberta", ollos="risa")
    f += folla(56, 42, 1.35, "#f87171")
    f += cr4(ROSA132, 116, 94, 56, man_e=(106, 78), man_d=(126, 78), mira=(-1, 0), boca="recta")
    f += folla(98, 72, .65, "#991b1b")
    return f


def conto_132_s4_3():
    f = fondo("#fde68a") + chao(66, "#b89b5e", "#8c703c")
    # pedra coa folla pequena vermella escura enriba da grande rosada
    f += [elipse(80, 86, 26, 10, f="#94a3b8", s=LIÑA, sw=1.4)]
    f += folla(80, 80, 1.45, "#fda4af", -75) + folla(80, 78, .78, "#991b1b", 75)
    f += cr4_s(MARTINO132, 42, 94, 54, mira=(1, .2), boca="o", ollos="grandes")
    f += cr4_s(ROSA132, 118, 94, 54, mira=(-1, .2), boca="sorriso")
    f += lua_pano(142, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_132_s4_4():
    f = fondo("#fde68a") + chao(66, "#b89b5e", "#8c703c")
    # papel branco coa fila de follas de amarela a vermella escura
    f += [rrect(32, 72, 96, 20, 1.5, f=BRANCO, s=LIÑA, sw=1.3)]
    for fx, cor, t in [(46, "#fde047", .75), (64, "#fb923c", .8), (82, "#f87171", .85), (100, "#dc2626", .72), (114, "#7f1d1d", .62)]:
        f += folla(fx, 82, t, cor)
    f += cr4(MARTINO132, 126, 94, 54, man_e=(114, 76), man_d=(138, 76), mira=(-1, .3), boca="aberta", ollos="risa")
    f += cr4(ROSA132, 24, 94, 54, mira=(1, .2), boca="sorriso")
    return f


def conto_132_s4_5():
    f = fondo("#fde68a") + chao(66, "#9c7b56", "#6e5334")
    # pegada de paxaro (3 dedos) e pegada de can (4 dedos)
    f += [ruta("M54 88 L54 78 M54 88 L46 80 M54 88 L62 80", s="#451a03", sw=2.4)]
    f += [elipse(104, 86, 6.2, 4.6, f="#451a03"),
          elipse(96, 78, 2.2, 2.2, f="#451a03"), elipse(101, 75, 2.2, 2.2, f="#451a03"),
          elipse(107, 75, 2.2, 2.2, f="#451a03"), elipse(112, 78, 2.2, 2.2, f="#451a03")]
    f += cr4_s(MARTINO132, 32, 95, 54, mira=(1, .2), boca="aberta", ollos="risa")
    f += cr4_s(ROSA132, 132, 95, 52, mira=(-1, .2), boca="o")
    return f


def conto_132_s4_6():
    f = fondo("#fde68a") + chao(66, "#b89b5e", "#8c703c") + [rrect(36, 74, 88, 12, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    f += cr4_s(MARTINO132, 58, 94, 54, man_e=(48, 70), man_d=(68, 70), mira=(0, .1), boca="recta")
    f += folla(58, 82, .45, "#991b1b")
    f += [elipse(48, 70, 3.6, 3.2, f="#92400e", s=LIÑA, sw=.9), elipse(68, 70, 3.6, 3.2, f="#451a03", s=LIÑA, sw=.9)]
    f += cr4_s(ROSA132, 102, 94, 54, mira=(-1, 0), boca="sorriso")
    return f


def conto_132_s4_7():
    f = fondo("#fde68a") + chao(66, "#b89b5e", "#8c703c")
    f += adulta(PAPA132, 104, 94, 82, ((90, 56), (86, 66)), ((118, 56), (122, 66)), inclina=-8, mira=(-1, .1), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(104, 94, 82)
    f += franxa(cx, cy, e, "#4a2c1a")
    # meixelas ben vermellas de papá!
    f += [elipse(cx - 7, cy + 2, 4.2, 3.0, f="#dc2626"), elipse(cx + 5, cy + 2, 4.2, 3.0, f="#dc2626")]
    f += cr4(MARTINO132, 52, 94, 56, man_e=(40, 74), man_d=(84, 38), mira=(1, -.3), boca="aberta", ollos="risa")
    f += folla(86, 36, .68, "#dc2626", -20)
    f += cr4(ROSA132, 22, 94, 54, boca="aberta", ollos="risa")
    return f


# ============================================================ 133 · O cubiño de Lucía
def conto_133_s1_1():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 62, 22)
    f += cr4(LUCIA133, 52, 95, 58, man_e=(40, 74), man_d=(68, 48), mira=(1, -.1), boca="aberta", ollos="risa")
    f += cubino(68, 46, 12) + golpes(68, 46, 10, "#38bdf8", 5, -160, -20)
    f += cr4(XURXO, 114, 95, 58, mira=(-1, -.2), boca="o", ollos="grandes")
    return f


def conto_133_s1_2():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += cr4(LUCIA133, 48, 95, 58, man_e=(36, 74), man_d=(68, 66), mira=(1, .1), boca="o", ollos="grandes")
    f += [elipse(70, 68, 6.2, 2.2, f="#38bdf8")] + gota_auga(70, 76, .55)
    f += cr4(XURXO, 112, 95, 58, man_e=(96, 68), man_d=(128, 68), mira=(-1, 0), boca="sorriso")
    f += lua_pano(84, 95, 22, ollos="abertos", cabeza=-8)
    return f


def conto_133_s1_3():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8")
    f += [elipse(80, 86, 28, 8, f="#bae6fd", s="#0284c7", sw=1.6)]
    f += cr4_s(LUCIA133, 40, 95, 54, man_e=(28, 76), man_d=(64, 72), mira=(1, .2), boca="o")
    f += lupa(66, 72, .95)
    f += cr4_s(XURXO, 122, 95, 54, man_e=(100, 82), man_d=(134, 76), mira=(-1, .2), boca="sorriso")
    f += [ruta("M104 82 L88 86", s="#7a4c21", sw=2.0)]
    return f


def conto_133_s1_4():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # neveira / conxelador aberto
    f += [rrect(100, 22, 42, 72, 2.5, f="#e2e8f0", s=LIÑA, sw=1.5), rrect(104, 26, 34, 28, 1.5, f="#bae6fd")]
    f += adulta(AVO123, 128, 95, 82, ((112, 54), (104, 42)), ((140, 56), (144, 66)), mira=(-1, 0), boca="sorriso")
    cx, cy, e = cabeza_de(128, 95, 82)
    f += bigote(cx, cy, e, "#cbd5e1")
    f += [rrect(58, 70, 26, 8, 1.2, f="#93c5fd", s=LIÑA, sw=1.2)]
    f += cr4(LUCIA133, 44, 95, 56, man_e=(32, 74), man_d=(62, 58), mira=(1, .1), boca="sorriso")
    f += [ruta("M64 60 L66 70", s="#38bdf8", sw=2.0)]
    f += cr4(XURXO, 86, 95, 56, boca="o")
    return f


def conto_133_s1_5():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += [rrect(94, 22, 46, 72, 2.5, f="#e2e8f0", s=LIÑA, sw=1.5), rrect(98, 26, 38, 28, 1.5, f="#bae6fd")]
    f += [rrect(104, 40, 26, 8, 1.2, f="#93c5fd", s=LIÑA, sw=1.1)] + cubino(117, 38, 10)
    f += cr4(LUCIA133, 42, 95, 56, man_e=(30, 74), man_d=(82, 48), mira=(1, -.3), boca="aberta", ollos="risa")
    f += cr4(XURXO, 72, 95, 54, boca="aberta", ollos="risa")
    f += adulta(AVO123, 140, 95, 80, ((130, 58), (128, 68)), ((150, 58), (152, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(140, 95, 80)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def conto_133_s1_6():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + [rrect(12, 18, 36, 76, 1.5, f="#b9773f", s=LIÑA, sw=1.4)]
    f += cr4(LUCIA133, 62, 95, 58, man_e=(50, 74), man_d=(82, 64), mira=(1, -.1), boca="aberta", ollos="risa")
    f += [elipse(84, 66, 9, 3.2, f=BRANCO, s=LIÑA, sw=1.0)] + cubino(84, 60, 9)
    f += adulta(MAMA133, 118, 95, 84, ((106, 56), (102, 66)), ((130, 56), (134, 68)), mira=(-1, .1), boca="o", ollos="grandes")
    return f


def conto_133_s1_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += [rrect(58, 18, 60, 76, 2.5, f="#e2e8f0", s=LIÑA, sw=1.5), rrect(62, 22, 52, 34, 1.5, f="#bae6fd")]
    # bolsas verdes de chícharos e cabeza sorrinte de boneco de neve!
    f += [rrect(66, 36, 14, 18, 3, f="#4f9b5e", s=LIÑA, sw=1.0), rrect(96, 36, 14, 18, 3, f="#4f9b5e", s=LIÑA, sw=1.0),
          elipse(88, 42, 9.5, 9.0, f=BRANCO, s=LIÑA, sw=1.3),
          elipse(85, 39, 1.1, 1.2, f=NEGRO), elipse(91, 39, 1.1, 1.2, f=NEGRO),
          poli([(88, 41), (96, 43), (88, 45)], f="#f97316"),
          ruta("M84 46 Q88 49 92 46", s=LIÑA, sw=1.0)]
    f += adulta(MAMA133, 134, 95, 82, ((122, 54), (118, 44)), ((146, 56), (148, 66)), mira=(-1, -.1), boca="o", ollos="grandes")
    f += cr4(LUCIA133, 30, 95, 56, boca="aberta", ollos="risa")
    return f


# ============================================================ 134 · A balanza de percha
def conto_134_s2_1():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(54, 64, 18, 9, 2, f="#d4a35a", s=LIÑA, sw=1.2), rrect(88, 60, 12, 13, 2, f="#d4a35a", s=LIÑA, sw=1.2)]
    f += cr4(IAGO134, 34, 95, 58, man_e=(22, 74), man_d=(84, 62), mira=(1, 0), boca="aberta")
    f += cr4(SARA134, 126, 95, 58, man_e=(74, 62), man_d=(138, 74), mira=(-1, 0), boca="aberta")
    f += adulta(MAMA134, 80, 90, 74, ((68, 56), (66, 62)), ((92, 56), (94, 62)), mira=(0, .2), boca="sorriso")
    return f


def conto_134_s2_2():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22)
    # un anaco longo e fino vs outro curto e gordo
    f += [rrect(50, 67, 26, 6, 1.5, f="#d4a35a", s=LIÑA, sw=1.2), rrect(92, 58, 12, 15, 1.5, f="#d4a35a", s=LIÑA, sw=1.2)]
    f += cr4_s(IAGO134, 32, 95, 52, mira=(1, 0), boca="o")
    f += cr4(SARA134, 126, 90, 56, mira=(-1, .2), boca="o")
    return f


def conto_134_s2_3():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += cr4(SARA134, 58, 95, 58, man_e=(34, 62), man_d=(82, 72), mira=(0, 0), boca="o")
    f += [rrect(26, 56, 18, 5.5, 1.2, f="#d4a35a", s=LIÑA, sw=1.1), rrect(76, 62, 10, 11, 1.2, f="#d4a35a", s=LIÑA, sw=1.1)]
    f += cr4(IAGO134, 120, 95, 58, mira=(-1, 0), boca="recta")
    f += lua_pano(142, 95, 22, ollos="abertos", cabeza=-8)
    return f


def conto_134_s2_4():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += percha_balanza(80, 44, inclina=0)
    f += cr4(IAGO134, 42, 95, 58, man_e=(30, 74), man_d=(74, 34), mira=(1, -.3), boca="sorriso")
    f += cr4(SARA134, 122, 95, 58, man_e=(106, 58), man_d=(134, 74), mira=(-1, -.2), boca="sorriso")
    f += [rrect(100, 56, 10, 6, 1.2, f="#d4a35a", s=LIÑA, sw=1.0)]
    return f


def conto_134_s2_5():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # percha totalmente recta cos dous vasos iguais!
    f += percha_balanza(80, 48, inclina=0, esq=[[rrect(-5, -2, 10, 4, 1, f="#d4a35a")]], dta=[[rrect(-4, -3, 8, 6, 1, f="#d4a35a")]])
    f += cr4(IAGO134, 36, 95, 58, mira=(1, -.2), boca="o", ollos="grandes")
    f += cr4(SARA134, 124, 95, 58, mira=(-1, -.2), boca="o", ollos="grandes")
    f += lua_pano(146, 95, 20, ollos="abertos", cabeza=-8)
    return f


def conto_134_s2_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + percha_balanza(80, 32, 0)
    f += cr4_s(IAGO134, 52, 95, 56, man_e=(40, 74), man_d=(64, 70), mira=(1, 0), boca="aberta", ollos="risa")
    f += cr4_s(SARA134, 108, 95, 56, man_e=(96, 70), man_d=(114, 78), mira=(-1, 0), boca="aberta", ollos="risa")
    return f


def conto_134_s2_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # percha inclinada coa zapatilla de papá dentro dun vaso!
    f += percha_balanza(76, 46, inclina=10, esq=[[elipse(0, -4, 9, 4.5, f="#3f2b1e", s=LIÑA, sw=1.1)]], dta=[[rrect(-4, -3, 8, 5, 1, f="#d4a35a")]])
    f += adulta(PAPA134, 126, 95, 82, ((114, 58), (112, 68)), ((138, 58), (140, 68)), mira=(-1, .2), boca="o")
    cx, cy, e = cabeza_de(126, 95, 82)
    f += franxa(cx, cy, e, "#1f1a1a")
    f += cr4(SARA134, 24, 95, 54, boca="aberta", ollos="risa") + cr4(IAGO134, 100, 95, 52, boca="aberta", ollos="risa")
    return f


# ============================================================ 135 · A bufanda na noria
def conto_135_s3_1():
    f = feira_noite() + noria(120, 44, 24)
    f += cr4(BRUNO124, 52, 94, 58, man_e=(40, 74), man_d=(52, 62), mira=(0, 0), boca="o", ollos="grandes")
    f += adulta(AVOA135, 102, 94, 82, ((90, 58), (88, 68)), ((114, 58), (118, 68)), mira=(-1, .1), boca="o")
    return f


def conto_135_s3_2():
    f = feira_noite() + noria(118, 42, 26)
    f += [rrect(26, 74, 62, 12, 2, f="#b9773f", s=LIÑA, sw=1.3)]
    f += cr4_s(BRUNO124, 44, 94, 54, man_e=(36, 62), man_d=(52, 62), mira=(0, 0), boca="o", ollos="pechados")
    f += adulta(AVOA135, 72, 94, 78, ((60, 60), (58, 70)), ((84, 60), (88, 70)), cadeira=(72, 80), mira=(-1, .1), boca="sorriso")
    return f


def conto_135_s3_3():
    f = feira_noite()
    # abaixo: toldo vermello e globo vermello
    f += [rrect(20, 78, 38, 12, 2, f="#e2574c", s=LIÑA, sw=1.2), elipse(118, 76, 8, 9.5, f="#e2574c", s=LIÑA, sw=1.2), ruta("M118 86 L118 96", s=BRANCO, sw=1.0)]
    # cabina pechada da noria arriba
    f += [rrect(48, 22, 64, 38, 4, f="#3b82f6", s=LIÑA, sw=1.6), rrect(54, 28, 52, 22, 2, f="#dbeafe")]
    f += cr4_s(BRUNO124, 68, 58, 38, boca="o") + adulta(AVOA135, 92, 58, 50, cadeira=(92, 48), mira=(-1, .2), boca="sorriso")
    return f


def conto_135_s3_4():
    f = feira_noite() + [rrect(128, 22, 5, 72, 1, f="#64748b"), elipse(130.5, 22, 8, 6, f="#fef08a")]
    f += [rrect(86, 46, 26, 20, 3, f="#3b82f6", s=LIÑA, sw=1.4),
          ruta("M112 52 Q120 60 116 74", s="#e2574c", sw=4.2)]
    f += [rrect(22, 24, 48, 34, 3, f="#3b82f6", s=LIÑA, sw=1.5), rrect(26, 28, 40, 20, 2, f="#dbeafe")]
    f += cr4_s(BRUNO124, 42, 56, 36, man_d=(64, 38), mira=(1, 0), boca="aberta", ollos="risa")
    f += adulta(AVOA135, 58, 56, 44, cadeira=(58, 48), boca="sorriso")
    return f


def conto_135_s3_5():
    f = feira_noite() + [rrect(108, 38, 32, 26, 3, f="#3b82f6", s=LIÑA, sw=1.5)]
    f += adulta(SEÑOR135, 118, 94, 82, ((102, 58), (88, 62)), ((130, 58), (134, 68)), mira=(-1, .1), boca="sorriso")
    f += [ruta("M86 60 Q78 72 84 82", s="#e2574c", sw=4.2)]
    f += adulta(AVOA135, 70, 94, 80, ((58, 58), (56, 68)), ((82, 58), (86, 62)), mira=(1, .1), boca="aberta", ollos="risa")
    f += cr4(BRUNO124, 34, 94, 58, man_e=(22, 74), man_d=(52, 64), mira=(1, 0), boca="aberta")
    return f


def conto_135_s3_6():
    f = feira_noite()
    f += [ruta("M44 64 L118 64", s="#e2574c", sw=6.2),
          elipse(74, 64, 2, 2, f="#fde047"), elipse(88, 64, 2, 2, f="#38bdf8"), elipse(80, 64, 2, 2, f="#4ade80")]
    f += cr4(BRUNO124, 54, 94, 58, man_e=(42, 74), man_d=(72, 64), mira=(1, 0), boca="o", ollos="grandes")
    f += lupa(78, 64, 1.15)
    f += adulta(AVOA135, 122, 94, 80, ((110, 58), (114, 64)), ((134, 58), (138, 68)), mira=(-1, .1), boca="sorriso")
    f += lua_pano(144, 94, 22, ollos="abertos", cabeza=-8)
    return f


def conto_135_s3_7():
    f = feira_noite()
    f += adulta(AVOA135, 102, 94, 82, ((86, 56), (78, 62)), ((118, 56), (126, 66)), mira=(-1, .1), boca="o", ollos="grandes")
    # dúas luvas na mesma man esquerda!
    f += [rrect(72, 56, 11, 13, 4, f="#3b82f6", s=LIÑA, sw=1.2), rrect(75, 52, 11, 13, 4, f="#f5c443", s=LIÑA, sw=1.2)]
    f += cr4(BRUNO124, 46, 94, 58, man_e=(34, 74), man_d=(68, 64), mira=(1, -.1), boca="aberta", ollos="risa", bufanda="#e2574c")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "131_s3": ("Nela pon dúas follas: moitas patas e bóla.", "Bicho de moitas patas sobre a folla.",
               "O bicho faise unha boliña.", "Nela superpón os dous papeis.",
               "Hotel de bichos con canas e piñas.", "Dous caracois, araña e boliña no hotel.",
               "A mestra en cuclillas tentando facerse bóla."),
    "132_s4": ("Martiño coa folla grande e Rosa coa pequena.", "Martiño presume cos brazos abertos.",
               "A folla pequena escura sobre a grande clara.", "Fila de follas de clara a escura.",
               "Pegada de paxaro e pegada de can.", "Martiño compara dúas castañas.",
               "Papá coas meixelas vermellas gaña."),
    "133_s1": ("Lucía aperta o cubiño coma un diamante.", "Abre a man e só queda un charco.",
               "Lucía mira coa lupa a poza con xeo.", "Lucía verte a auga no molde do conxelador.",
               "Un cubiño novo brilla no molde.", "Lucía ensina o cubiño a mamá.",
               "Cabeza de boneco de neve entre chícharos."),
    "134_s2": ("Iago e Sara discuten polos dous anacos.", "Un anaco longo e outro curto e gordo.",
               "Sara fai de balanza coas mans.", "Percha con dous vasos de papel.",
               "A percha queda totalmente recta.", "Comen felices e Sara toca a barriga.",
               "A zapatilla de papá no vaso da percha."),
    "135_s3": ("Bruno sen bufanda na feira de noite.", "Bruno pecha os ollos lembrando a noria.",
               "Desde a cabina ven un toldo e un globo.", "A bufanda vermella abanea xunto ao farol.",
               "Un señor devolve a bufanda.", "Bruno mira os brillos coa lupa.",
               "A avoa leva dúas luvas na mesma man."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
