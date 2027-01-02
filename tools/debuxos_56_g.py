#!/usr/bin/env python3
"""Láminas dos contos 191, 192, 193, 194 e 195 (de 5 a 6 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de
from debuxos_02_c import adulta as _adulta0, franxa, cuarto
from debuxos_23_a import bigote
from debuxos_45_a import lua_pano
from debuxos_45_f import gaivota_p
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
MATEO191 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#e0f2fe", pantalon="#334155", zapatos="#3f2b1e")
IREA191 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#4a2c1a", lazo="#f472b6", roupa="#f472b6", pantalon="#475569", zapatos="#3f2b1e")
MAMA191 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#4a2c1a", roupa="#10b981", pantalon="#334155", zapatos="#3f2b1e")
PAPA191 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")

NOELA192 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#5c3824", lazo="#facc15", roupa="#ef4444", abrigo=True, pantalon="#334155", zapatos="#facc15")
PAPA192 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e")
PATRON192 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#64748b", gorro="#1d4ed8", roupa="#1e3a8a", pantalon="#334155", zapatos="#0f172a")

BREIXO193 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#1f1a1a", roupa="#22c55e", pantalon="#334155", zapatos="#3f2b1e")
MAMA193 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#334155", zapatos="#3f2b1e")
PAPA193 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")

UXIO194 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", lentes=True, roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e")
CARLA194 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#1f1a1a", lazo="#f472b6", roupa="#a855f7", pantalon="#475569", zapatos="#3f2b1e")
MESTRA194 = dict(tipo="adulta", pel="#f3c29c", pelo="trenza", cor_pelo="#cbd5e1", roupa="#f59e0b", falda="#475569", zapatos="#3f2b1e")
PAPA194 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#5c3824", lentes=True, roupa="#64748b", pantalon="#334155", zapatos="#3f2b1e")

CELIA195 = dict(pel="#f6c39a", pelo="trenzas", cor_pelo="#e8bd55", roupa="#facc15", pantalon="#334155", zapatos="#3f2b1e")
DARIO195 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#94a3b8", pantalon="#334155", zapatos="#3f2b1e")
MESTRA195 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#4a2c1a", roupa="#ec4899", falda="#334155", zapatos="#3f2b1e")
PAPA195 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#5c3824", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
MAMA195 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#5c3824", roupa="#10b981", pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def arbore_cam(x, y):
    return [rrect(x - 1, y + 1, 2, 4, .4, f="#78350f"), elipse(x, y - 1, 3.5, 3, f="#16a34a")]


def bombilla_debuxo(x, y, w=16, h=20, durmida=True):
    f = [rrect(x, y, w, h, 1.5, f=BRANCO, s=LIÑA, sw=1.1),
         elipse(x + w / 2, y + h * .45, w * .3, h * .28, f="#fde047", s=LIÑA, sw=.8),
         rrect(x + w / 2 - 2.5, y + h * .7, 5, 3.5, .6, f="#94a3b8", s=LIÑA, sw=.7)]
    if durmida:
        f.append(ruta(f"M{x + w / 2 - 3} {y + h * .45} Q{x + w / 2 - 1.5} {y + h * .53} {x + w / 2} {y + h * .45} M{x + w / 2 + .5} {y + h * .45} Q{x + w / 2 + 2} {y + h * .53} {x + w / 2 + 3.5} {y + h * .45}", s=LIÑA, sw=.9))
    return f


def golfino(cx, cy, e=1.0, espello=False):
    d = [elipse(cx, cy, 13 * e, 5.5 * e, f="#64748b", s=LIÑA, sw=1.0),
         poli([(cx - 11 * e, cy), (cx - 18 * e, cy - 5 * e), (cx - 16 * e, cy + 4 * e)], f="#64748b", s=LIÑA, sw=.8),
         poli([(cx - 1 * e, cy - 4.5 * e), (cx - 4 * e, cy - 11 * e), (cx + 3 * e, cy - 4.5 * e)], f="#475569", s=LIÑA, sw=.8),
         elipse(cx + 9 * e, cy - 1 * e, 1.2 * e, 1.2 * e, f=NEGRO)]
    return poner(d, espello=True) if espello else d


def bote_calma(cx, cy, axitado=False, w=14, h=20):
    f = [rrect(cx - w / 2, cy - h / 2, w, h, 3, f="#e0f2fe", s=LIÑA, sw=1.1),
         rrect(cx - w / 2 + 1, cy - h / 2 - 3, w - 2, 4, 1, f="#64748b", s=LIÑA, sw=.9)]
    if axitado:
        for dx, dy, c in [(-3, -3, "#facc15"), (3, -2, "#3b82f6"), (-2, 4, "#ef4444"), (2, 3, "#facc15"), (0, 0, "#ef4444"), (4, 5, "#3b82f6"), (-4, 2, "#3b82f6")]:
            f.append(elipse(cx + dx, cy + dy, 1.2, 1.2, f=c))
    else:
        for dx, c in [(-4, "#3b82f6"), (-2, "#facc15"), (0, "#3b82f6"), (2, "#ef4444"), (4, "#3b82f6")]:
            f.append(elipse(cx + dx, cy + h / 2 - 2.5, 1.3, 1.3, f=c))
    return f


def cara_tarxeta(x, y, tipo="alegre", w=16, h=20):
    f = [rrect(x, y, w, h, 1.5, f=BRANCO, s=LIÑA, sw=1.1),
         elipse(x + w / 2, y + h / 2, 5.5, 5.5, f="#fde047", s=LIÑA, sw=.9)]
    cx, cy = x + w / 2, y + h / 2
    if tipo == "alegre":
        f += [elipse(cx - 2, cy - 1.5, .9, .9, f=NEGRO), elipse(cx + 2, cy - 1.5, .9, .9, f=NEGRO),
              ruta(f"M{cx - 2.5} {cy + 1.5} Q{cx} {cy + 4} {cx + 2.5} {cy + 1.5}", s=LIÑA, sw=1.0)]
    elif tipo == "gruñon":
        f += [ruta(f"M{cx - 3.5} {cy - 2.5} L{cx - 1} {cy - 1} M{cx + 3.5} {cy - 2.5} L{cx + 1} {cy - 1}", s=LIÑA, sw=1.0),
              ruta(f"M{cx - 2.5} {cy + 3} Q{cx} {cy + 1} {cx + 2.5} {cy + 3}", s=LIÑA, sw=1.0)]
    else:
        f += [ruta(f"M{cx - 3} {cy - 1} Q{cx - 1.5} {cy + .5} {cx - .5} {cy - 1} M{cx + .5} {cy - 1} Q{cx + 1.5} {cy + .5} {cx + 3} {cy - 1}", s=LIÑA, sw=1.0),
              elipse(cx, cy + 2.2, 1.4, 1.4, f=LIÑA)]
    return f


def bebe_noa(cx, cy, e=1.0):
    return [elipse(cx, cy + 4 * e, 7 * e, 6 * e, f="#f9a8d4", s=LIÑA, sw=.9),
            elipse(cx, cy - 3 * e, 5.5 * e, 5.5 * e, f="#f6c39a", s=LIÑA, sw=.9),
            elipse(cx - 2 * e, cy - 3.5 * e, .9 * e, .9 * e, f=NEGRO),
            elipse(cx + 2 * e, cy - 3.5 * e, .9 * e, .9 * e, f=NEGRO),
            ruta(f"M{cx - 1.5 * e} {cy - 1 * e} Q{cx} {cy + .5 * e} {cx + 1.5 * e} {cy - 1 * e}", s=LIÑA, sw=.8)]


def peixeira(x=54, y=38, w=52, h=30, peixe_x=80, peixe_y=54, escondido=False, burbullas=0):
    f = [rrect(x, y, w, h, 2, f="#bae6fd", s="#0284c7", sw=1.8),
         rrect(x + 2, y + h - 5, w - 4, 4, 0, f="#fde68a"),
         elipse(x + 12, y + h - 9, 6, 5, f="#64748b", s=LIÑA, sw=.8)]
    if not escondido:
        f += [elipse(peixe_x, peixe_y, 7, 4.2, f="#f97316", s=LIÑA, sw=.9),
              poli([(peixe_x + 6, peixe_y), (peixe_x + 11, peixe_y - 4), (peixe_x + 11, peixe_y + 4)], f="#ea580c", s=LIÑA, sw=.8),
              elipse(peixe_x - 3.5, peixe_y - 1, .9, .9, f=NEGRO)]
    else:
        f += [poli([(x + 17, y + h - 10), (x + 22, y + h - 13), (x + 22, y + h - 7)], f="#f97316", s=LIÑA, sw=.7)]
    for i in range(burbullas):
        f.append(elipse(x + w - 12 - (i % 2) * 3, y + 18 - i * 5.5, 2.2, 2.2, f=BRANCO, s="#0284c7", sw=.8))
    return f


def dino_cabeza(cx, cy, cor="#22c55e", e=1.0):
    return [rrect(cx - 10 * e, cy - 8 * e, 22 * e, 14 * e, 4, f=cor, s=LIÑA, sw=1.1),
            elipse(cx - 3 * e, cy - 4 * e, 2 * e, 2 * e, f=BRANCO),
            elipse(cx - 3 * e, cy - 4 * e, .9 * e, .9 * e, f=NEGRO),
            poli([(cx + 6 * e, cy + 1 * e), (cx + 8 * e, cy + 5 * e), (cx + 10 * e, cy + 1 * e)], f=BRANCO)]


# ============================================================ 191 · O muíño de Mateo
def conto_191_s3_1():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(58, 72, 46, 10, 1, f="#b45309", s=LIÑA, sw=1.1)]
    for ang in (0, 120, 240):
        f += xiro_formas([rrect(98, 62, 7, 20, 2, f=BRANCO, s=LIÑA, sw=1.0)], ang, 101.5, 72)
    f += cr5(MATEO191, 34, 95, 62, boca="triste") + arbore_cam(34, 72)
    f += cr5(IREA191, 130, 95, 62, boca="sorriso")
    return f


def conto_191_s3_2():
    f = cuarto("#e0f2fe", "#dbeafe", "#60a5fa", y=68)
    f += [rrect(60, 52, 40, 16, 4, f=BRANCO, s=LIÑA, sw=1.3), ruta("M80 52 L80 42 L88 42", s="#94a3b8", sw=3.2)]
    f += cr5(MATEO191, 44, 95, 62, boca="sorriso", man_d=(78, 42)) + arbore_cam(44, 72)
    f += [ruta("M54 50 L62 46", s="#ef4444", sw=1.6)]
    f += cr5(IREA191, 124, 95, 62, boca="sorriso", man_e=(110, 36))
    return f


def conto_191_s3_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [ruta("M80 0 L80 18", s=LIÑA, sw=1.5), elipse(80, 22, 9, 9, f="#fde047", s=LIÑA, sw=1.1)]
    f += liñas("M66 22 L58 22 M94 22 L102 22 M80 34 L80 40 M70 30 L64 35 M90 30 L96 35", "#f59e0b", 1.6)
    f += cr5(MATEO191, 42, 95, 62, boca="aberta") + arbore_cam(42, 72)
    f += cr5(IREA191, 122, 95, 62, boca="recta", man_e=(92, 28))
    return f


def conto_191_s3_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(72, 42, 10, 14, 1, f=BRANCO, s=LIÑA, sw=1.1), rrect(75, 46, 4, 6, .5, f="#cbd5e1")]
    f += bombilla_debuxo(86, 36, 18, 22, durmida=True)
    f += cr5(MATEO191, 56, 95, 62, boca="sorriso", man_d=(84, 48)) + arbore_cam(56, 72)
    f += lua_pano(126, 95, 24, pose="sentada", espello=True)
    return f


def conto_191_s3_5():
    f = cuarto("#94a3b8", "#64748b", "#334155", y=68)
    f += [rrect(16, 18, 36, 76, 1, f="#fef3c7", s=LIÑA, sw=1.4),
          rrect(72, 42, 10, 14, 1, f=BRANCO, s=LIÑA, sw=1.1)]
    f += bombilla_debuxo(86, 36, 18, 22, durmida=True)
    f += cr5(MATEO191, 52, 95, 62, boca="sorriso", man_d=(74, 48)) + arbore_cam(52, 72)
    return f


def conto_191_s3_6():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(24, 52, 22, 16, 3, f=BRANCO, s=LIÑA, sw=1.1), ruta("M35 52 L35 44", s="#94a3b8", sw=2.4),
          rrect(22, 28, 12, 14, 1, f=BRANCO, s=LIÑA, sw=.9), elipse(28, 35, 3.2, 4.2, f="#38bdf8")]
    f += [rrect(70, 62, 18, 26, 2, f="#64748b", s=LIÑA, sw=1.1),
          rrect(72, 44, 12, 14, 1, f=BRANCO, s=LIÑA, sw=.9), elipse(78, 51, 3.5, 2.5, f="#22c55e")]
    f += bombilla_debuxo(116, 32, 14, 18, durmida=True)
    f += adulta(MAMA191, 114, 95, 84, boca="sorriso", bd=((128, 50), (124, 42)))
    return f


def conto_191_s3_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(16, 18, 42, 74, 2, f="#fef9c3", s=LIÑA, sw=1.5), rrect(54, 18, 14, 74, 1, f=BRANCO, s=LIÑA, sw=1.3)]
    f += adulta(PAPA191, 88, 95, 86, boca="recta")
    cx, cy, e = cabeza_de(88, 95, 86)
    f += bigote(cx, cy, e, "#cbd5e1")
    f += bombilla_debuxo(cx - 7, cy - 15, 14, 16, durmida=True)
    f += cr5(MATEO191, 132, 95, 62, boca="recta") + arbore_cam(132, 72)
    return f


def conto_191_s3_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(24, 16, 56, 78, 2, f="#fef9c3", s=LIÑA, sw=1.5),
          ruta("M24 44 L80 44 M24 68 L80 68", s="#cbd5e1", sw=1.3),
          poli([(36, 42), (56, 42), (56, 30)], f="#facc15", s=LIÑA, sw=.9)]
    f += bombilla_debuxo(58, 24, 16, 20, durmida=True)
    f += adulta(PAPA191, 118, 95, 86, boca="sorriso", ba=((104, 54), (84, 52)))
    cx, cy, e = cabeza_de(118, 95, 86)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


# ============================================================ 192 · Os golfiños de Noela
def conto_192_s4_1():
    f = fondo("#bae6fd") + [rrect(0, 48, 160, 28, 0, f="#0284c7"), rrect(0, 72, 160, 28, 0, f="#94a3b8")]
    for fx in [44, 72, 102]:
        f.append(poli([(fx, 54), (fx + 5, 42), (fx + 10, 54)], f="#475569", s=LIÑA, sw=.8))
    f += cr5(NOELA192, 54, 94, 62, boca="aberta", man_d=(68, 46))
    f += adulta(PAPA192, 118, 94, 86, boca="recta")
    return f


def conto_192_s4_2():
    f = fondo("#bae6fd") + [rrect(0, 54, 160, 46, 0, f="#94a3b8"), rrect(108, 42, 42, 14, 3, f=BRANCO, s=LIÑA, sw=1.1)]
    f += cr5(NOELA192, 48, 92, 62, boca="aberta", man_e=(44, 48), man_d=(52, 48))
    f += liñas("M62 44 L72 38 M64 48 L76 48 M62 52 L72 58", "#ef4444", 1.5)
    f += [elipse(110, 82, 14, 7, f="#b45309", s=LIÑA, sw=1.1), elipse(96, 78, 6, 5, f="#b45309", s=LIÑA, sw=1.0), elipse(94, 77, 1.1, 1.1, f=NEGRO)]
    return f


def conto_192_s4_3():
    f = fondo("#bae6fd") + chao(74, "#d6b084", "#9a734c") + mesa(80, 95, 76, 22)
    f += [rrect(56, 54, 48, 22, 4, f="#2563eb", s=LIÑA, sw=1.3), elipse(80, 54, 24, 5, f="#38bdf8", s=LIÑA, sw=1.0)]
    f += cr5(NOELA192, 34, 95, 60, boca="o", ollos="grandes")
    f += adulta(PAPA192, 128, 95, 86, boca="sorriso", ba=((114, 52), (98, 52)))
    f += liñas("M94 46 L90 40 M102 46 L106 40", "#ef4444", 1.5)
    return f


def conto_192_s4_4():
    f = cuarto("#bae6fd", "#d6b084", "#9a734c", y=74)
    f += cr5(NOELA192, 54, 94, 62, boca="o", man_e=(42, 46), man_d=(66, 46))
    f += [elipse(112, 36, 32, 22, f=BRANCO, s="#0284c7", sw=1.4), elipse(84, 52, 5, 5, f=BRANCO, s="#0284c7", sw=1.1)]
    f += golfino(112, 38, .9)
    f += liñas("M92 26 Q100 20 108 26 M116 26 Q124 20 132 26", "#ef4444", 1.3)
    return f


def conto_192_s4_5():
    f = fondo("#bae6fd") + [rrect(0, 56, 160, 44, 0, f="#0284c7"), rrect(20, 62, 120, 22, 5, f=BRANCO, s=LIÑA, sw=1.4)]
    f += cr5(NOELA192, 54, 78, 56, boca="sorriso")
    f += adulta(PATRON192, 102, 80, 74, boca="sorriso", ba=((88, 48), (80, 40)))
    f += adulta(PAPA192, 130, 80, 74, boca="sorriso")
    return f


def conto_192_s4_6():
    f = fondo("#bae6fd") + [rrect(0, 56, 160, 44, 0, f="#0284c7"), rrect(96, 54, 54, 18, 4, f=BRANCO, s=LIÑA, sw=1.3)]
    f += golfino(52, 66, 1.1) + golfino(44, 78, .65)
    f += cr5(NOELA192, 122, 68, 52, boca="sorriso")
    f += [rrect(116, 38, 12, 6, 1.5, f="#1f2937")]
    return f


def conto_192_s4_7():
    f = fondo("#bae6fd") + [rrect(0, 58, 160, 42, 0, f="#0284c7"), rrect(18, 64, 124, 22, 5, f=BRANCO, s=LIÑA, sw=1.4)]
    f += adulta(PAPA192, 76, 82, 78, boca="o", ba=((62, 48), (72, 34)), bd=((92, 48), (108, 40)))
    f += [rrect(104, 34, 16, 9, 3, f="#fde68a", s=LIÑA, sw=.9)]
    f += gaivota_p(114, 24, 1.15)
    f += cr5(NOELA192, 38, 80, 56, boca="aberta", man_d=(46, 42))
    return f


def conto_192_s4_8():
    f = fondo("#bae6fd") + [rrect(0, 58, 160, 42, 0, f="#0284c7"), rrect(18, 64, 124, 22, 5, f=BRANCO, s=LIÑA, sw=1.4)]
    f += adulta(PAPA192, 54, 82, 78, boca="o", bd=((68, 46), (62, 36)))
    f += gaivota_p(114, 22, 1.0) + [rrect(116, 26, 10, 5, 2, f="#fde68a", s=LIÑA, sw=.7)]
    f += golfino(134, 92, .85)
    f += cr5(NOELA192, 86, 80, 56, boca="sorriso")
    return f


# ============================================================ 193 · O bote da calma de Breixo
def conto_193_s1_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(88, 56, 46, 26, 3, f="#b45309", s=LIÑA, sw=1.3)]
    f += bebe_noa(111, 58, 1.1)
    f += cr5(BREIXO193, 46, 95, 62, boca="aberta", man_d=(62, 58))
    f += [elipse(66, 56, 6, 7, f="#92400e", s=LIÑA, sw=.9), elipse(66, 48, 4.5, 4.5, f="#b45309", s=LIÑA, sw=.9)]
    return f


def conto_193_s1_2():
    f = cuarto("#e0e7ff", "#c9a87c", "#8a623c", y=68)
    f += [rrect(24, 62, 112, 32, 3, f="#60a5fa", s=LIÑA, sw=1.4)]
    f += cr5_s(BREIXO193, 68, 82, 58, boca="recta", man_d=(84, 58))
    f += bote_calma(90, 54, axitado=False, w=16, h=22)
    return f


def conto_193_s1_3():
    f = cuarto("#e0e7ff", "#c9a87c", "#8a623c", y=68)
    f += cr5(BREIXO193, 56, 95, 62, boca="o", ollos="grandes", man_d=(78, 48))
    f += bote_calma(86, 44, axitado=True, w=18, h=24)
    f += liñas("M72 34 L68 28 M100 34 L104 28", "#f59e0b", 1.5)
    f += lua_pano(124, 95, 24, pose="sentada", espello=True)
    return f


def conto_193_s1_4():
    f = cuarto("#e0e7ff", "#c9a87c", "#8a623c", y=68)
    f += [rrect(16, 60, 128, 34, 3, f="#93c5fd", s=LIÑA, sw=1.3)]
    f += cara_tarxeta(42, 48, "alegre", 20, 24)
    f += cara_tarxeta(70, 48, "gruñon", 20, 24)
    f += cara_tarxeta(98, 48, "sono", 20, 24)
    f += cr5(BREIXO193, 30, 95, 58, boca="recta", man_d=(46, 56))
    return f


def conto_193_s1_5():
    f = cuarto("#e0e7ff", "#c9a87c", "#8a623c", y=68)
    f += [rrect(18, 60, 124, 34, 3, f="#60a5fa", s=LIÑA, sw=1.4),
          rrect(32, 62, 68, 18, 6, f="#22c55e", s=LIÑA, sw=1.2),
          elipse(30, 58, 10, 9, f="#f6c39a", s=LIÑA, sw=1.2),
          elipse(66, 54, 8, 6, f="#92400e", s=LIÑA, sw=1.0),
          elipse(74, 52, 5, 5, f="#b45309", s=LIÑA, sw=.9)]
    f += bote_calma(120, 62, axitado=False, w=14, h=20)
    return f


def conto_193_s1_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(24, 56, 112, 38, 4, f="#f472b6", s=LIÑA, sw=1.4)]
    f += adulta(MAMA193, 84, 92, 82, boca="sorriso", ba=((68, 56), (62, 58)), bd=((100, 56), (108, 58)))
    f += bebe_noa(108, 58, 1.0)
    f += cr5_s(BREIXO193, 56, 86, 56, boca="sorriso")
    return f


def conto_193_s1_7():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += adulta(PAPA193, 98, 95, 86, boca="recta", ba=((82, 56), (72, 54)), bd=((114, 56), (124, 56)))
    cx, cy, e = cabeza_de(98, 95, 86)
    f += franxa(cx, cy, e, "#1f1a1a")
    f += bebe_noa(122, 58, .95)
    f += cara_tarxeta(58, 40, "gruñon", 15, 18) + cara_tarxeta(74, 40, "sono", 15, 18)
    f += cr5(BREIXO193, 42, 95, 62, boca="sorriso", man_d=(56, 58)) + bote_calma(58, 58, axitado=False, w=12, h=16)
    return f


def conto_193_s1_8():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += adulta(PAPA193, 86, 95, 86, boca="aberta", ba=((72, 54), (64, 58)), bd=((100, 54), (108, 56)))
    cx, cy, e = cabeza_de(86, 95, 86)
    f += franxa(cx, cy, e, "#1f1a1a")
    f += cr5(BREIXO193, 62, 95, 60, boca="sorriso")
    f += bebe_noa(106, 48, .95)
    f += [ruta(f"M100 44 L{cx + 2} {cy + 2}", s="#f6c39a", sw=3.2)]
    return f


# ============================================================ 194 · O peixe de Uxío e Carla
def conto_194_s2_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 72, 22)
    f += peixeira(54, 42, 52, 28, peixe_x=80, peixe_y=56, burbullas=1)
    f += cr5(UXIO194, 30, 95, 62, boca="aberta", man_d=(44, 54))
    f += cr5(CARLA194, 130, 95, 62, boca="aberta", man_e=(116, 54))
    return f


def conto_194_s2_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 72, 22)
    f += peixeira(54, 42, 52, 28, escondido=True)
    f += cr5(UXIO194, 30, 95, 62, boca="aberta")
    f += cr5(CARLA194, 130, 95, 62, boca="aberta")
    f += lua_pano(80, 94, 20, pose="sentada", espello=True)
    return f


def conto_194_s2_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 56, 22)
    f += peixeira(58, 46, 44, 24, peixe_x=80, peixe_y=58, burbullas=2)
    f += cr5_s(UXIO194, 42, 92, 58, boca="aberta")
    f += cr5_s(CARLA194, 118, 92, 58, boca="recta")
    f += adulta(MESTRA194, 80, 92, 82, boca="sorriso")
    return f


def conto_194_s2_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 60, 22)
    f += peixeira(52, 42, 56, 28, peixe_x=68, peixe_y=56, burbullas=3)
    f += cr5(CARLA194, 30, 95, 60, boca="o")
    f += cr5(UXIO194, 130, 95, 60, boca="o")
    f += liñas("M62 56 L54 56 M64 52 L56 50", "#f59e0b", 1.5)
    return f


def conto_194_s2_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(84, 95, 64, 22)
    f += peixeira(58, 42, 54, 28, peixe_x=86, peixe_y=56, burbullas=3)
    f += cr5_s(UXIO194, 36, 92, 58, boca="sorriso", man_d=(54, 56))
    f += cr5_s(CARLA194, 54, 92, 56, boca="sorriso", man_d=(68, 56))
    f += adulta(MESTRA194, 132, 95, 84, boca="sorriso")
    return f


def conto_194_s2_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += peixeira(42, 26, 76, 44, peixe_x=78, peixe_y=48, burbullas=3)
    f += [rrect(52, 74, 56, 16, 1.5, f=BRANCO, s=LIÑA, sw=1.2),
          poli([(64, 78), (60, 84), (65, 84), (61, 89), (69, 82), (64, 82)], f="#facc15"),
          elipse(94, 84, 3.2, 4, f="#38bdf8")]
    return f


def conto_194_s2_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(44, 95, 58, 22)
    f += peixeira(20, 44, 48, 26, peixe_x=44, peixe_y=56)
    f += [elipse(41, 55, 4, 4, f=None, s="#111827", sw=1.0), elipse(48, 55, 4, 4, f=None, s="#111827", sw=1.0)]
    f += adulta(PAPA194, 118, 95, 84, boca="sorriso")
    f += cr5(UXIO194, 78, 95, 60, boca="recta")
    return f


def conto_194_s2_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(44, 95, 58, 22)
    f += peixeira(20, 44, 48, 26, peixe_x=44, peixe_y=56, burbullas=2)
    f += adulta(PAPA194, 96, 95, 82, boca="o")
    f += cr5(UXIO194, 130, 95, 62, boca="aberta", man_e=(114, 52))
    return f


# ============================================================ 195 · O banco de Celia e Darío
def banco_195():
    return fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a") + [
        rrect(28, 56, 104, 16, 2, f="#f59e0b", s=LIÑA, sw=1.3),
        rrect(28, 70, 104, 6, 1, f="#3b82f6", s=LIÑA, sw=1.1),
        rrect(34, 76, 5, 16, .5, f="#334155"), rrect(121, 76, 5, 16, .5, f="#334155")]


def conto_195_s3_1():
    f = banco_195()
    f += cr5_s(DARIO195, 102, 86, 58, boca="recta")
    f += cr5(CELIA195, 36, 94, 62, boca="sorriso", man_d=(50, 56))
    f += [rrect(48, 50, 12, 16, 2, f="#e0f2fe", s=LIÑA, sw=1.0), elipse(54, 60, 2.5, 2.5, f="#ef4444")]
    return f


def conto_195_s3_2():
    f = banco_195()
    f += cr5_s(DARIO195, 96, 86, 58, boca="triste")
    f += [elipse(74, 68, 3.6, 3.4, f="#ef4444", s=LIÑA, sw=.8)]
    f += cr5(CELIA195, 36, 94, 62, boca="recta", man_d=(48, 58))
    f += lua_pano(136, 94, 24, pose="sentada", espello=True)
    return f


def conto_195_s3_3():
    f = banco_195()
    f += cr5_s(DARIO195, 94, 88, 62, boca="triste", inclina=8)
    f += cr5(CELIA195, 42, 95, 62, boca="recta")
    return f


def conto_195_s3_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(CELIA195, 46, 95, 62, boca="recta")
    f += [elipse(110, 36, 34, 24, f=BRANCO, s="#64748b", sw=1.3), elipse(80, 52, 5, 5, f=BRANCO, s="#64748b", sw=1.0)]
    f += cr5(CELIA195, 110, 54, 34, boca="triste")
    return f


def conto_195_s3_5():
    f = banco_195()
    f += cr5_s(CELIA195, 62, 86, 58, boca="sorriso")
    f += cr5_s(DARIO195, 98, 86, 58, boca="sorriso", man_e=(84, 54))
    f += [rrect(76, 48, 16, 10, 1.5, f="#ef4444", s=LIÑA, sw=.9), elipse(80, 58, 3, 3, f="#1f2937"), elipse(88, 58, 3, 3, f="#1f2937")]
    return f


def conto_195_s3_6():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a")
    for bx, c in [(26, "#d97706"), (52, "#b45309"), (78, "#d97706")]:
        f.append(rrect(bx, 68, 22, 18, 1, f=c, s=LIÑA, sw=1.0))
    f += [rrect(58, 60, 16, 10, 1.5, f="#ef4444", s=LIÑA, sw=.9), elipse(62, 70, 3, 3, f="#1f2937"), elipse(70, 70, 3, 3, f="#1f2937")]
    f += cr5_s(CELIA195, 34, 94, 54, boca="aberta")
    f += cr5_s(DARIO195, 96, 94, 54, boca="aberta")
    f += adulta(MESTRA195, 134, 94, 84, boca="sorriso", ba=((120, 54), (116, 62)))
    f += [rrect(112, 62, 12, 16, 2, f="#e0f2fe", s=LIÑA, sw=1.0)]
    return f


def conto_195_s3_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(22, 56, 116, 38, 4, f="#60a5fa", s=LIÑA, sw=1.4)]
    f += adulta(PAPA195, 68, 92, 84, boca="triste", inclina=6)
    f += cr5_s(CELIA195, 108, 86, 56, boca="sorriso", man_e=(94, 56))
    f += dino_cabeza(90, 54, "#22c55e", .6)
    return f


def conto_195_s3_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(22, 56, 116, 38, 4, f="#60a5fa", s=LIÑA, sw=1.4)]
    f += adulta(PAPA195, 44, 95, 84) + dino_cabeza(44, 28, "#22c55e", 1.1)
    f += adulta(MAMA195, 118, 95, 82) + dino_cabeza(118, 30, "#a855f7", 1.05)
    f += cr5(CELIA195, 80, 95, 62) + dino_cabeza(80, 44, "#f97316", .95)
    f += liñas("M58 26 L66 22 M96 42 L104 38", "#ef4444", 1.4)
    return f


ESCENAS = {
    "conto_191_s3_1": (conto_191_s3_1, "O muíño"),
    "conto_191_s3_2": (conto_191_s3_2, "Algo pequeno"),
    "conto_191_s3_3": (conto_191_s3_3, "Esquece"),
    "conto_191_s3_4": (conto_191_s3_4, "O debuxo"),
    "conto_191_s3_5": (conto_191_s3_5, "Sae"),
    "conto_191_s3_6": (conto_191_s3_6, "Por toda a casa"),
    "conto_191_s3_7": (conto_191_s3_7, "Testa"),
    "conto_191_s3_8": (conto_191_s3_8, "Onde se mira"),
    "conto_192_s4_1": (conto_192_s4_1, "Golfiños!"),
    "conto_192_s4_2": (conto_192_s4_2, "Ensaio"),
    "conto_192_s4_3": (conto_192_s4_3, "O barreño"),
    "conto_192_s4_4": (conto_192_s4_4, "Ser golfiño"),
    "conto_192_s4_5": (conto_192_s4_5, "Lonxe"),
    "conto_192_s4_6": (conto_192_s4_6, "En silencio"),
    "conto_192_s4_7": (conto_192_s4_7, "O pai"),
    "conto_192_s4_8": (conto_192_s4_8, "Sen berrar"),
    "conto_193_s1_1": (conto_193_s1_1, "As visitas"),
    "conto_193_s1_2": (conto_193_s1_2, "O bote"),
    "conto_193_s1_3": (conto_193_s1_3, "Axitar"),
    "conto_193_s1_4": (conto_193_s1_4, "As tarxetas"),
    "conto_193_s1_5": (conto_193_s1_5, "Respirar"),
    "conto_193_s1_6": (conto_193_s1_6, "Aperta"),
    "conto_193_s1_7": (conto_193_s1_7, "O pai"),
    "conto_193_s1_8": (conto_193_s1_8, "Moitas apertas"),
    "conto_194_s2_1": (conto_194_s2_1, "Dous nomes"),
    "conto_194_s2_2": (conto_194_s2_2, "Máis forte"),
    "conto_194_s2_3": (conto_194_s2_3, "A mesa"),
    "conto_194_s2_4": (conto_194_s2_4, "Cambiar"),
    "conto_194_s2_5": (conto_194_s2_5, "Os dous"),
    "conto_194_s2_6": (conto_194_s2_6, "Raio Pingo"),
    "conto_194_s2_7": (conto_194_s2_7, "O pai"),
    "conto_194_s2_8": (conto_194_s2_8, "É el"),
    "conto_195_s3_1": (conto_195_s3_1, "O bote"),
    "conto_195_s3_2": (conto_195_s3_2, "Xa está"),
    "conto_195_s3_3": (conto_195_s3_3, "Mirar"),
    "conto_195_s3_4": (conto_195_s3_4, "O seu primeiro día"),
    "conto_195_s3_5": (conto_195_s3_5, "A invitación"),
    "conto_195_s3_6": (conto_195_s3_6, "Xogar"),
    "conto_195_s3_7": (conto_195_s3_7, "O pai"),
    "conto_195_s3_8": (conto_195_s3_8, "O dinosauro"),
}
