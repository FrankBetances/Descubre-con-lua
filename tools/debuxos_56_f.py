#!/usr/bin/env python3
"""Láminas dos contos 186, 187, 188, 189 e 190 (de 5 a 6 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de
from debuxos_02_c import adulta as _adulta0, franxa, cuarto
from debuxos_23_a import bigote
from debuxos_45_a import lua_pano
from debuxos_56_a import cr5, cr5_s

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
GAEL186 = dict(pel="#f6c39a", pelo="punta", cor_pelo="#5c3824", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
ALDARA186 = dict(pel="#f6c39a", pelo="trenzas", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#475569", zapatos="#3f2b1e")
PAPA186 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")

CANDELA187 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#5c3824", roupa="#a855f7", pantalon="#334155", zapatos="#3f2b1e")
MAMA187 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#4a2c1a", roupa="#facc15", pantalon="#334155", zapatos="#3f2b1e")
PAPA187 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#5c3824", roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e")

ROQUE188 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#f8fafc", mandil="#16a34a", pantalon="#334155", zapatos="#3f2b1e")
IRIA188 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#e8bd55", lazo="#ec4899", roupa="#f472b6", pantalon="#475569", zapatos="#3f2b1e")
PAPA188 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#94a3b8", pantalon="#2563eb", zapatos="#3f2b1e")

SARA189 = dict(pel="#f6c39a", pelo="cola", cor_pelo="#1f1a1a", roupa="#facc15", pantalon="#334155", zapatos="#3f2b1e")
PEDRO189 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#c2410c", roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e")
MESTRA189 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#5c3824", sombreiro="#fde68a", roupa="#10b981", pantalon="#334155", zapatos="#3f2b1e")
PAPA189 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")

XIAN190 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#3b82f6", raias="#f8fafc", pantalon="#334155", zapatos="#3f2b1e")
TIA190 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#2c211b", roupa="#0f172a", pantalon="#1e293b", zapatos="#0f172a")
PAPA190 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#22c55e", pantalon="#334155", zapatos="#3f2b1e", lentes=True)


# ------------------------------------------------------------ axudas propias
def bolboreta(cx, cy, r1=10, r2=10, esq_cor="#ef4444", der_cor="#ef4444", dobra=False):
    f = [elipse(cx - r1 * .9, cy - 1, r1, r1 * .75, f="#fde047", s=LIÑA, sw=1.0),
         elipse(cx + r2 * .9, cy - 1, r2, r2 * .75, f="#fde047", s=LIÑA, sw=1.0),
         elipse(cx - r1 * .9, cy - 1, r1 * .45, r1 * .45, f=esq_cor),
         elipse(cx + r2 * .9, cy - 1, r2 * .45, r2 * .45, f=der_cor),
         elipse(cx, cy, 2.2, 8, f="#1f2937")]
    if dobra:
        f.append(ruta(f"M{cx} {cy - 12} L{cx} {cy + 12}", s="#64748b", sw=1.0))
    return f


def flor_5(cx, cy, r=6.5, cor=BRANCO):
    import math
    f = []
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        f.append(elipse(cx + math.cos(a) * r, cy + math.sin(a) * r, r * .55, r * .55, f=cor, s=LIÑA, sw=.8))
    f.append(elipse(cx, cy, r * .45, r * .45, f="#facc15", s=LIÑA, sw=.7))
    return f


def xoanina_7(cx, cy, e=1.0):
    f = [elipse(cx, cy, 9 * e, 7 * e, f="#ef4444", s=LIÑA, sw=1.1),
         elipse(cx - 8.5 * e, cy, 3.8 * e, 3.5 * e, f="#111827", s=LIÑA, sw=.8),
         ruta(f"M{cx - 6 * e} {cy} L{cx + 9 * e} {cy}", s="#111827", sw=1.2)]
    for dx, dy in [(-2, -3.5), (2.5, -4), (5.5, -2), (-2, 3.5), (2.5, 4), (5.5, 2), (0, 0)]:
        f.append(elipse(cx + dx * e, cy + dy * e, 1.3 * e, 1.3 * e, f="#111827"))
    return f


def hexagono(cx, cy, r=9, f_cor="#fde047"):
    import math
    pts = [(cx + math.cos(i * math.pi / 3) * r, cy + math.sin(i * math.pi / 3) * r) for i in range(6)]
    return [poli(pts, f=f_cor, s="#b45309", sw=1.1)]


def espiral_q(cx, cy, r=8, cor="#92400e"):
    return [elipse(cx, cy, r, r, f=cor, s=LIÑA, sw=1.1),
            elipse(cx, cy, r * .68, r * .68, f=None, s="#fde68a", sw=1.3),
            elipse(cx, cy, r * .36, r * .36, f=None, s="#fde68a", sw=1.2),
            elipse(cx, cy, r * .12, r * .12, f="#fde68a")]


def vaso_pintura(x, y, cor, w=12, h=14):
    return [rrect(x, y, w, h, 1.5, f="#e0f2fe", s=LIÑA, sw=1.1),
            rrect(x + 1.2, y + 4, w - 2.4, h - 5, 1, f=cor)]


def herbas_mar(x0, x1, y_base=82, n=7):
    f = []
    for i in range(n):
        hx = x0 + (x1 - x0) * i / max(1, n - 1)
        f.append(ruta(f"M{hx} {y_base} Q{hx - 5} {y_base - 14} {hx + 2} {y_base - 26} Q{hx + 6} {y_base - 36} {hx - 1} {y_base - 44}", s="#16a34a", sw=3.0))
    return f


def centolla(cx, cy, e=1.0):
    f = [elipse(cx, cy, 8 * e, 6.5 * e, f="#ea580c", s=LIÑA, sw=1.0)]
    for dx in (-1, 1):
        for dy, lx in [(-3, 14), (0, 16), (3, 14), (5, 11)]:
            f.append(ruta(f"M{cx + dx * 6 * e} {cy + dy * e} L{cx + dx * lx * e} {cy + (dy + 3) * e}", s="#c2410c", sw=1.4 * e))
    f += [elipse(cx - 3 * e, cy - 5 * e, 1.2 * e, 1.2 * e, f=NEGRO), elipse(cx + 3 * e, cy - 5 * e, 1.2 * e, 1.2 * e, f=NEGRO)]
    return f


def vieira(cx, cy, e=1.0):
    f = [poli([(cx, cy + 5 * e), (cx - 8 * e, cy - 3 * e), (cx - 4 * e, cy - 7 * e), (cx + 4 * e, cy - 7 * e), (cx + 8 * e, cy - 3 * e)], f="#f9a8d4", s=LIÑA, sw=.9)]
    for dx in [-4, 0, 4]:
        f.append(ruta(f"M{cx} {cy + 4 * e} L{cx + dx * e} {cy - 6 * e}", s="#be185d", sw=.8 * e))
    return f


# ============================================================ 186 · A bolboreta de Gael
def conto_186_s2_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(58, 30, 44, 34, 1.5, f=BRANCO, s=LIÑA, sw=1.3)]
    f += bolboreta(80, 47, r1=12, r2=6.5)
    f += cr5(GAEL186, 36, 95, 62, boca="recta", man_d=(60, 48))
    f += cr5(ALDARA186, 126, 95, 62, boca="recta")
    return f


def conto_186_s2_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 86, 22)
    f += [elipse(128, 22, 10, 10, f=BRANCO, s=LIÑA, sw=1.3), ruta("M128 22 L128 15 M128 22 L134 22", s=LIÑA, sw=1.3)]
    f += [rrect(54, 46, 52, 28, 1.5, f=BRANCO, s=LIÑA, sw=1.3)]
    f += bolboreta(80, 60, r1=12, r2=7)
    f += [elipse(94, 52, 4, 4, f="#ef4444"), ruta("M66 56 Q80 68 96 54", s="#92400e", sw=1.6)]
    f += cr5(GAEL186, 40, 95, 62, boca="recta", man_d=(70, 58))
    return f


def conto_186_s2_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(ALDARA186, 108, 95, 62, boca="sorriso", man_e=(86, 54), man_d=(126, 54))
    f += [rrect(88, 52, 36, 14, 1.5, f="#60a5fa", s=LIÑA, sw=1.1), ruta("M88 59 L124 59", s=BRANCO, sw=2.0), ruta("M106 52 L106 66", s="#1e3a8a", sw=1.2)]
    f += cr5(GAEL186, 48, 95, 62, boca="o", ollos="grandes", man_d=(70, 48))
    f += [rrect(22, 50, 18, 22, 1, f=BRANCO, s=LIÑA, sw=1.0)]
    return f


def conto_186_s2_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 92, 22)
    f += [rrect(58, 50, 44, 24, 1.5, f=BRANCO, s=LIÑA, sw=1.3), ruta("M80 50 L80 74", s="#475569", sw=1.5),
          elipse(70, 62, 7, 5.5, f="#ef4444")]
    f += cr5(GAEL186, 52, 95, 62, boca="recta", man_d=(80, 58))
    f += lua_pano(110, 74, 24, pose="sentada", espello=True)
    return f


def conto_186_s2_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 84, 22)
    f += [rrect(56, 30, 48, 34, 1.5, f=BRANCO, s=LIÑA, sw=1.3)]
    f += bolboreta(80, 47, r1=11, r2=11, dobra=True)
    f += cr5(GAEL186, 34, 88, 62, boca="aberta", man_e=(16, 30), man_d=(52, 30))
    f += cr5(ALDARA186, 128, 95, 62, boca="sorriso", man_e=(120, 50), man_d=(134, 50))
    return f


def conto_186_s2_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [ruta("M12 24 Q80 34 148 24", s="#92400e", sw=1.5)]
    for i, px in enumerate([26, 62, 98, 130]):
        f += [rrect(px - 10, 29, 22, 22, 1, f=BRANCO, s=LIÑA, sw=1.0)]
        if i % 2 == 0:
            f += bolboreta(px + 1, 40, r1=6, r2=6, dobra=True)
        else:
            f += estrela(px - 4, 40, 4.5, "#facc15") + estrela(px + 6, 40, 4.5, "#facc15") + [ruta(f"M{px + 1} 29 L{px + 1} 51", s="#64748b", sw=.9)]
    f += cr5(GAEL186, 52, 95, 62, boca="sorriso", man_d=(64, 44))
    f += cr5(ALDARA186, 114, 95, 62, boca="sorriso", man_e=(102, 36))
    return f


def conto_186_s2_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(58, 28, 42, 46, 1.5, f=BRANCO, s=LIÑA, sw=1.4),
          elipse(79, 48, 11, 13, f="#efba90", s=LIÑA, sw=1.0),
          elipse(75, 45, 1.4, 1.4, f=NEGRO), elipse(83, 45, 1.4, 1.4, f=NEGRO),
          ruta("M79 34 L79 68", s="#64748b", sw=.8)]
    f += bigote(79, 48, 1.4, "#2563eb")
    f += adulta(PAPA186, 124, 95, 86, boca="o", ollos="grandes")
    f += cr5(GAEL186, 36, 95, 62, boca="aberta", man_d=(60, 48))
    return f


def conto_186_s2_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(16, 18, 26, 48, 3, f="#e0f2fe", s="#92400e", sw=2.4)]
    f += adulta(PAPA186, 62, 95, 86, boca="recta", ba=((48, 52), (56, 44)), bd=((76, 54), (86, 52)))
    f += [rrect(80, 42, 26, 30, 1.2, f=BRANCO, s=LIÑA, sw=1.2),
          ruta("M82 58 Q90 48 94 58 Q100 66 105 52", s="#2563eb", sw=3.2)]
    f += cr5(GAEL186, 116, 95, 58, boca="aberta")
    f += cr5(ALDARA186, 142, 95, 58, boca="aberta")
    return f


# ============================================================ 187 · Os números do parque
def parque_187():
    return fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + [
        rrect(16, 56, 38, 18, 2, f="#15803d", s=LIÑA, sw=1.2),
        rrect(20, 74, 4, 12, .5, f="#78350f"), rrect(46, 74, 4, 12, .5, f="#78350f"),
        elipse(124, 72, 16, 6, f="#94a3b8", s=LIÑA, sw=1.1),
        elipse(124, 68, 10, 4, f="#38bdf8")]


def conto_187_s3_1():
    f = parque_187() + [elipse(84, 34, 16, 16, f="#22c55e", s=LIÑA, sw=1.1), rrect(80, 48, 8, 26, 1, f="#78350f")]
    f += cr5_s(CANDELA187, 58, 92, 54, boca="recta")
    return f


def conto_187_s3_2():
    f = parque_187()
    f += cr5_s(CANDELA187, 56, 92, 58, boca="aberta", man_d=(78, 52))
    f += flor_5(84, 52, 8, BRANCO)
    f += adulta(MAMA187, 116, 95, 76, boca="sorriso")
    return f


def conto_187_s3_3():
    f = fondo("#bae6fd") + [rrect(10, 34, 140, 44, 14, f="#a855f7", s=LIÑA, sw=1.6)]
    f += xoanina_7(74, 54, 2.2)
    f += lua_pano(126, 90, 30, pose="sentada", espello=True)
    return f


def conto_187_s3_4():
    f = parque_187() + [rrect(68, 26, 68, 48, 2, f="#fef3c7", s=LIÑA, sw=1.4)]
    for cx, cy in [(88, 42), (104, 42), (96, 56), (112, 56)]:
        f += hexagono(cx, cy, 9, "#fde047")
    f += hexagono(96, 56, 9, "#f59e0b")
    f += cr5(CANDELA187, 48, 95, 62, boca="o", man_d=(86, 54))
    return f


def conto_187_s3_5():
    f = fondo("#bae6fd") + [rrect(0, 52, 160, 48, 0, f="#94a3b8", s=LIÑA, sw=1.3),
                             ruta("M0 70 L160 70 M40 52 L40 70 M100 52 L100 70 M70 70 L70 100", s="#64748b", sw=1.2)]
    f += [elipse(112, 50, 12, 4.5, f="#fde68a", s=LIÑA, sw=1.0), elipse(123, 46, 3.2, 3.2, f="#fde68a", s=LIÑA, sw=.8)]
    f += espiral_q(104, 40, 11, "#92400e")
    f += cr5(CANDELA187, 48, 95, 62, boca="sorriso", man_d=(84, 42))
    return f


def conto_187_s3_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(84, 95, 92, 22)
    f += [rrect(46, 26, 76, 46, 2, f=BRANCO, s=LIÑA, sw=1.4)]
    f += flor_5(60, 38, 4.5, "#f472b6")
    f += xoanina_7(94, 38, .65)
    f += hexagono(60, 58, 6.5, "#fde047")
    f += espiral_q(94, 58, 6, "#92400e")
    f += [ruta("M73 34 L68 34 L68 38 L72 38 L72 42 L68 42", s="#111827", sw=1.4),  # 5 pétalos
          ruta("M106 34 L112 34 L107 43", s="#111827", sw=1.5),
          ruta("M73 53 Q68 53 68 58 Q68 63 72 63 Q75 63 75 59 Q75 56 68 57", s="#111827", sw=1.4),
          ruta("M105 53 L111 53 L109 57 L112 61 L105 62", s="#111827", sw=1.4)]
    f += cr5(CANDELA187, 30, 95, 60, boca="sorriso", man_d=(52, 56))
    return f


def conto_187_s3_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += adulta(PAPA187, 94, 95, 92, boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(94, 95, 92)
    f += franxa(cx, cy, e, "#5c3824")
    for dx in [-6, -3, -1, 2, 4, 7, 0]:
        f.append(ruta(f"M{cx + dx * e} {cy + 7 * e} L{cx + dx * e} {cy + 14 * e}", s=BRANCO, sw=1.3))
    f += cr5(CANDELA187, 46, 95, 62, boca="sorriso", man_d=(76, 38))
    f += [elipse(78, 36, 7.5, 7.5, f="#e0f2fe", s="#1e293b", sw=1.8), ruta("M72 42 L66 48", s="#1e293b", sw=2.2)]
    return f


def conto_187_s3_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(16, 18, 28, 48, 3, f="#e0f2fe", s="#92400e", sw=2.4)]
    f += adulta(PAPA187, 68, 95, 86, boca="o", ba=((54, 50), (64, 34)), bd=((82, 50), (72, 34)))
    f += cr5(CANDELA187, 114, 95, 60, boca="sorriso", man_e=(92, 52))
    f += [rrect(78, 48, 22, 18, 1, f=BRANCO, s=LIÑA, sw=1.0), ruta("M86 53 L92 53 L87 62", s="#111827", sw=1.5)]
    f += adulta(MAMA187, 142, 95, 82, boca="aberta")
    return f


# ============================================================ 188 · O mosaico de Roque
def conto_188_s4_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(84, 95, 92, 22)
    f += [rrect(44, 62, 38, 14, 1, f=BRANCO, s=LIÑA, sw=1.1)]
    f += vaso_pintura(92, 58, "#2563eb") + vaso_pintura(110, 58, "#facc15")
    f += cr5(ROQUE188, 56, 95, 62, boca="recta", man_d=(80, 48))
    f += [ruta("M80 48 L88 38", s="#92400e", sw=2.0)]
    return f


def conto_188_s4_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 88, 22)
    f += vaso_pintura(72, 54, "#14532d", 16, 18)
    f += cr5(ROQUE188, 42, 95, 62, boca="triste")
    f += cr5(IRIA188, 120, 95, 62, boca="sorriso", man_e=(96, 48), man_d=(104, 42))
    f += [elipse(94, 47, 4, 2.5, f="#2563eb", s=LIÑA, sw=.7), elipse(104, 41, 4, 2.5, f="#facc15", s=LIÑA, sw=.7)]
    return f


def conto_188_s4_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 92, 22)
    f += vaso_pintura(58, 56, "#166534", 14, 16) + vaso_pintura(84, 56, "#052e16", 14, 16)
    f += cr5(ROQUE188, 36, 95, 62, boca="o", man_d=(62, 46))
    f += [elipse(64, 45, 4, 2.5, f="#2563eb", s=LIÑA, sw=.7)]
    f += lua_pano(120, 74, 24, pose="sentada", espello=True)
    return f


def conto_188_s4_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 96, 22)
    f += vaso_pintura(52, 56, "#14532d", 14, 16) + vaso_pintura(74, 56, "#16a34a", 14, 16)
    f += [elipse(98, 66, 4, 2.5, f="#2563eb", s=LIÑA, sw=.7),
          elipse(110, 66, 4, 2.5, f="#facc15", s=LIÑA, sw=.7),
          elipse(120, 66, 4, 2.5, f="#facc15", s=LIÑA, sw=.7)]
    f += cr5(ROQUE188, 34, 95, 62, boca="sorriso")
    return f


def conto_188_s4_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(36, 16, 88, 42, 2, f="#bae6fd", s="#92400e", sw=2.4),
          rrect(36, 38, 88, 20, 0, f="#4ade80")]
    f += mesa(80, 95, 86, 22)
    f += vaso_pintura(48, 56, "#4ade80", 14, 16)
    f += vaso_pintura(73, 56, "#16a34a", 14, 16)
    f += vaso_pintura(98, 56, "#14532d", 14, 16)
    f += cr5(ROQUE188, 28, 95, 60, boca="aberta")
    return f


def conto_188_s4_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 92, 24)
    tons = ["#4ade80", "#22c55e", "#16a34a", "#14532d"]
    for row, c in enumerate(tons):
        for col in range(5):
            f.append(rrect(52 + col * 11, 36 + row * 9, 10, 8, .8, f=c, s=LIÑA, sw=.7))
    f += cr5(ROQUE188, 28, 95, 60, boca="sorriso", man_d=(52, 54))
    f += cr5(IRIA188, 132, 95, 60, boca="sorriso", man_e=(106, 54))
    return f


def conto_188_s4_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(36, 66, 26, 28, 2, f="#92400e", s=LIÑA, sw=1.2), elipse(49, 64, 10, 4, f="#facc15", s=LIÑA, sw=.8)]
    f += adulta(PAPA188, 86, 95, 86, boca="o")
    f += [elipse(90, 68, 7, 5, f="#22c55e")]
    f += cr5(ROQUE188, 128, 95, 62, boca="aberta", man_e=(98, 66))
    return f


def conto_188_s4_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += adulta(PAPA188, 80, 95, 86, boca="sorriso", ba=((66, 52), (56, 46)), bd=((94, 52), (104, 46)))
    f += [elipse(74, 70, 6.5, 5.5, f="#14532d"), elipse(86, 70, 6.5, 5.5, f="#4ade80")]
    f += cr5(ROQUE188, 32, 95, 60, boca="aberta", man_e=(24, 50), man_d=(38, 50))
    f += cr5(IRIA188, 128, 95, 60, boca="aberta", man_e=(120, 50), man_d=(134, 50))
    return f


# ============================================================ 189 · A praia limpa de Sara
def praia_189():
    return fondo("#bae6fd") + [rrect(0, 52, 160, 18, 0, f="#38bdf8"), rrect(0, 68, 160, 32, 0, f="#fde68a")]


def conto_189_s1_1():
    f = praia_189()
    f += cr5(SARA189, 54, 94, 62, boca="aberta", man_e=(36, 46), man_d=(72, 46))
    f += [rrect(94, 72, 10, 18, 3, f="#38bdf8", s=LIÑA, sw=1.1), rrect(112, 74, 18, 16, 4, f=BRANCO, s=LIÑA, sw=1.1)]
    return f


def conto_189_s1_2():
    f = fondo("#bae6fd") + [rrect(0, 44, 160, 56, 0, f="#fde68a")]
    f += vieira(94, 68, 1.5)
    for px, py, c in [(72, 62, "#ef4444"), (80, 74, "#3b82f6"), (108, 62, "#ef4444"), (114, 76, "#2563eb"), (88, 82, BRANCO), (102, 84, "#3b82f6"), (76, 54, "#3b82f6"), (116, 56, BRANCO)]:
        f.append(elipse(px, py, 2.2, 1.8, f=c, s=LIÑA, sw=.4))
    f += cr5_s(SARA189, 40, 92, 58, boca="o", ollos="grandes")
    return f


def conto_189_s1_3():
    f = praia_189()
    f += cr5(SARA189, 54, 94, 62, boca="recta")
    f += cr5(PEDRO189, 114, 94, 62, boca="aberta", man_e=(94, 42), man_d=(134, 42))
    f += estrela(92, 34, 3.5, "#facc15") + estrela(136, 34, 3.5, "#facc15")
    return f


def conto_189_s1_4():
    f = praia_189()
    for px, py, c in [(58, 86, "#ef4444"), (68, 90, "#3b82f6"), (80, 84, "#ef4444"), (90, 92, "#2563eb"), (100, 86, BRANCO), (74, 94, "#3b82f6")]:
        f.append(elipse(px, py, 2.0, 1.6, f=c, s=LIÑA, sw=.3))
    f += cr5_s(SARA189, 40, 92, 56, boca="o", man_d=(66, 80))
    f += lua_pano(120, 90, 26, pose="sentada", espello=True)
    return f


def conto_189_s1_5():
    f = praia_189()
    f += cr5(SARA189, 56, 94, 62, boca="o", ollos="grandes", man_d=(78, 48))
    f += [elipse(80, 46, 8, 8, f="#e0f2fe", s="#1e293b", sw=1.8), ruta("M74 52 L68 58", s="#1e293b", sw=2.2),
          elipse(78, 45, 1.5, 1.5, f="#ef4444"), elipse(82, 47, 1.5, 1.5, f="#3b82f6")]
    f += adulta(MESTRA189, 118, 94, 84, boca="sorriso")
    return f


def conto_189_s1_6():
    f = praia_189()
    f += [rrect(72, 74, 16, 18, 1.5, f=BRANCO, s=LIÑA, sw=1.1),
          elipse(77, 82, 1.6, 1.4, f="#ef4444"), elipse(82, 85, 1.6, 1.4, f="#3b82f6")]
    f += cr5_s(SARA189, 32, 92, 52, boca="sorriso", man_d=(68, 74))
    f += cr5_s(PEDRO189, 108, 92, 52, boca="sorriso", man_e=(88, 74))
    f += adulta(MESTRA189, 138, 94, 72, boca="sorriso")
    return f


def conto_189_s1_7():
    f = fondo("#fb923c") + [rrect(0, 52, 160, 18, 0, f="#0284c7"), rrect(0, 68, 160, 32, 0, f="#fcd34d")]
    f += [rrect(62, 66, 36, 20, 3, f=BRANCO, s=LIÑA, sw=1.3), elipse(80, 76, 8, 8, f="#e0f2fe", s=LIÑA, sw=1.0),
          ruta("M80 76 L85 71", s="#ef4444", sw=1.6),
          rrect(58, 52, 16, 14, 3, f="#cbd5e1", s=LIÑA, sw=1.0),
          rrect(88, 54, 12, 12, 1, f=BRANCO, s=LIÑA, sw=.9)]
    f += cr5(SARA189, 34, 94, 60, boca="sorriso")
    f += cr5(PEDRO189, 126, 94, 60, boca="o")
    return f


def conto_189_s1_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(16, 48, 86, 26, 4, f="#64748b", s=LIÑA, sw=1.4), rrect(16, 68, 86, 22, 0, f="#1f2937")]
    for sx in [28, 42, 56]:
        f.append(rrect(sx, 78, 8, 8, 2, f="#f472b6", s=LIÑA, sw=.7))
    f += [ruta("M68 82 L80 82", s="#94a3b8", sw=2.0), elipse(82, 82, 3.2, 2.2, f="#94a3b8"),
          elipse(94, 82, 4.5, 4.5, f="#ef4444", s=LIÑA, sw=.8)]
    f += adulta(PAPA189, 114, 95, 76, boca="o", ollos="grandes")
    f += cr5(SARA189, 142, 95, 60, boca="aberta")
    return f


# ============================================================ 190 · As fotos da tía de Xián
def conto_190_s2_1():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += cr5(XIAN190, 48, 95, 62, boca="aberta")
    f += [poli([(34, 92), (48, 92), (40, 99), (26, 99)], f="#facc15", s=LIÑA, sw=.9),
          poli([(48, 92), (62, 92), (70, 99), (56, 99)], f="#facc15", s=LIÑA, sw=.9)]
    f += adulta(TIA190, 114, 95, 86, boca="sorriso", ba=((100, 56), (86, 56)))
    f += [rrect(72, 50, 18, 13, 1, f="#fef3c7", s=LIÑA, sw=1.0)]
    return f


def conto_190_s2_2():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(84, 95, 88, 22)
    f += [rrect(62, 26, 48, 36, 2, f=BRANCO, s=LIÑA, sw=1.3), rrect(65, 29, 42, 30, 1, f="#38bdf8")]
    f += herbas_mar(70, 102, 59, 6)
    f += [rrect(108, 60, 16, 12, 1.5, f="#1f2937", s=LIÑA, sw=1.0), elipse(116, 66, 4, 4, f="#94a3b8")]
    f += cr5(XIAN190, 38, 95, 62, boca="recta")
    return f


def conto_190_s2_3():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(80, 95, 96, 22)
    f += [rrect(48, 40, 56, 36, 2, f=BRANCO, s=LIÑA, sw=1.3), rrect(51, 43, 50, 30, 1, f="#0284c7")]
    f += herbas_mar(56, 94, 73, 6)
    f += [elipse(74, 58, 2.2, 2.2, f=BRANCO), elipse(80, 58, 2.2, 2.2, f=BRANCO),
          elipse(74, 58, 1.0, 1.0, f=NEGRO), elipse(80, 58, 1.0, 1.0, f=NEGRO)]
    f += cr5(XIAN190, 32, 95, 60, boca="o")
    f += lua_pano(120, 74, 24, pose="sentada", espello=True)
    return f


def conto_190_s2_4():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(80, 95, 92, 22)
    f += [rrect(46, 26, 72, 46, 2, f=BRANCO, s=LIÑA, sw=1.4), rrect(49, 29, 66, 40, 1, f="#0284c7")]
    f += herbas_mar(54, 108, 69, 7)
    f += centolla(72, 54, 1.05) + vieira(98, 60, 1.05)
    f += cr5(XIAN190, 30, 95, 60, boca="aberta", man_d=(62, 54))
    return f


def conto_190_s2_5():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(80, 95, 92, 22)
    f += [rrect(46, 28, 68, 44, 2, f=BRANCO, s=LIÑA, sw=1.4)]
    f += herbas_mar(54, 70, 68, 3) + centolla(78, 56, .85) + vieira(100, 56, .95)
    f += cr5(XIAN190, 30, 95, 60, boca="sorriso", man_d=(56, 56))
    f += adulta(TIA190, 132, 95, 84, boca="sorriso")
    return f


def conto_190_s2_6():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(78, 95, 76, 22)
    f += [rrect(48, 34, 60, 38, 2, f=BRANCO, s=LIÑA, sw=1.3),
          elipse(66, 50, 5, 5, f="#0f172a"), rrect(73, 47, 10, 7, 1, f="#64748b"),
          ] + vieira(94, 56, 1.0)
    f += cr5(XIAN190, 32, 95, 60, boca="sorriso")
    f += adulta(TIA190, 128, 95, 84, boca="sorriso", ba=((114, 52), (108, 38)))
    return f


def conto_190_s2_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(58, 26, 48, 36, 2, f=BRANCO, s=LIÑA, sw=1.4), rrect(61, 29, 42, 30, 1, f="#0284c7"),
          elipse(82, 46, 16, 12, f="#f472b6", s=LIÑA, sw=.8)]
    f += adulta(PAPA190, 128, 95, 86, boca="aberta", ollos="grandes", ba=((114, 50), (108, 42)))
    f += cr5(XIAN190, 36, 95, 62, boca="sorriso", man_d=(66, 48))
    return f


def conto_190_s2_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(58, 26, 42, 32, 2, f=BRANCO, s=LIÑA, sw=1.3), rrect(61, 29, 36, 26, 1, f="#0284c7")]
    f += centolla(79, 44, 1.05)
    f += adulta(PAPA190, 124, 95, 86, boca="aberta")
    f += [poli([(116, 52), (132, 52), (124, 68)], f=BRANCO, s=LIÑA, sw=.9)]
    f += cr5(XIAN190, 36, 95, 62, boca="recta", man_d=(68, 56))
    f += [rrect(66, 50, 18, 14, 1, f=BRANCO, s=LIÑA, sw=1.0)]
    return f


ESCENAS = {
    "conto_186_s2_1": (conto_186_s2_1, "Dúas ás"),
    "conto_186_s2_2": (conto_186_s2_2, "Con cordel"),
    "conto_186_s2_3": (conto_186_s2_3, "Unha cousa"),
    "conto_186_s2_4": (conto_186_s2_4, "Unha á"),
    "conto_186_s2_5": (conto_186_s2_5, "Abrir"),
    "conto_186_s2_6": (conto_186_s2_6, "Máis bolboretas"),
    "conto_186_s2_7": (conto_186_s2_7, "Bigote"),
    "conto_186_s2_8": (conto_186_s2_8, "Espello"),
    "conto_187_s3_1": (conto_187_s3_1, "Sen cifras"),
    "conto_187_s3_2": (conto_187_s3_2, "Unha flor"),
    "conto_187_s3_3": (conto_187_s3_3, "Xoaniña"),
    "conto_187_s3_4": (conto_187_s3_4, "Buscar máis"),
    "conto_187_s3_5": (conto_187_s3_5, "Caracol"),
    "conto_187_s3_6": (conto_187_s3_6, "O mapa"),
    "conto_187_s3_7": (conto_187_s3_7, "O pai"),
    "conto_187_s3_8": (conto_187_s3_8, "Abonda!"),
    "conto_188_s4_1": (conto_188_s4_1, "Sen verde"),
    "conto_188_s4_2": (conto_188_s4_2, "Escuro"),
    "conto_188_s4_3": (conto_188_s4_3, "Máis azul"),
    "conto_188_s4_4": (conto_188_s4_4, "Unha soa cousa"),
    "conto_188_s4_5": (conto_188_s4_5, "Tres"),
    "conto_188_s4_6": (conto_188_s4_6, "Baldosas"),
    "conto_188_s4_7": (conto_188_s4_7, "O pai"),
    "conto_188_s4_8": (conto_188_s4_8, "Dous tons"),
    "conto_189_s1_1": (conto_189_s1_1, "Xa está"),
    "conto_189_s1_2": (conto_189_s1_2, "Unha cuncha"),
    "conto_189_s1_3": (conto_189_s1_3, "De pé"),
    "conto_189_s1_4": (conto_189_s1_4, "De xeonllos"),
    "conto_189_s1_5": (conto_189_s1_5, "A lupa"),
    "conto_189_s1_6": (conto_189_s1_6, "Todos agachados"),
    "conto_189_s1_7": (conto_189_s1_7, "Pesar"),
    "conto_189_s1_8": (conto_189_s1_8, "Debaixo do sofá"),
    "conto_190_s2_1": (conto_190_s2_1, "Quero mergullarme"),
    "conto_190_s2_2": (conto_190_s2_2, "A cámara"),
    "conto_190_s2_3": (conto_190_s2_3, "Mirar ben"),
    "conto_190_s2_4": (conto_190_s2_4, "Patas"),
    "conto_190_s2_5": (conto_190_s2_5, "O mapa"),
    "conto_190_s2_6": (conto_190_s2_6, "Só fotos"),
    "conto_190_s2_7": (conto_190_s2_7, "O monstro"),
    "conto_190_s2_8": (conto_190_s2_8, "A cea"),
}
