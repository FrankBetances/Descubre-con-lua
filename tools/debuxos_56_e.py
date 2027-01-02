#!/usr/bin/env python3
"""Láminas dos contos 181, 182, 183, 184 e 185 (de 5 a 6 anos)."""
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
MARINA181 = dict(pel="#f6c39a", pelo="monos", cor_pelo="#5c3824", roupa="#fde047", puntos="#e2574c", vestido=True, zapatos="#3f2b1e")
FIZ181 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", gorro="#1f2937", roupa="#ef4444", pantalon="#334155", zapatos="#3f2b1e")
MESTRA181 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#4a2c1a", roupa="#a855f7", falda="#334155", zapatos="#3f2b1e", lentes=True)
PAPA181 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#5c3824", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")

HUGO182 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#2c211b", roupa="#f97316", pantalon="#334155", zapatos="#3f2b1e")
UXIA182 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#2c211b", roupa="#38bdf8", pantalon="#475569", zapatos="#3f2b1e")
PAPA182 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#4a2c1a", roupa="#10b981", pantalon="#334155", zapatos="#3f2b1e")

XOAN183 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#c2410c", roupa="#60a5fa", raias="#f8fafc", pantalon="#334155", zapatos="#3f2b1e")
NARA183 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#5c3824", roupa="#f472b6", pantalon="#475569", zapatos="#3f2b1e")
BREIXO183 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#4a2c1a", roupa="#facc15", pantalon="#334155", zapatos="#3f2b1e")
DIR183 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f2937", roupa="#1f2937", pantalon="#0f172a", zapatos="#0f172a")
PAPA183 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")
VECINA183 = dict(tipo="adulta", pel="#f3c29c", pelo="rizos", cor_pelo="#cbd5e1", roupa="#f472b6", falda="#ec4899", zapatos="#7a4c21")

IVAN184 = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#e8bd55", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
SIMON184 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#3b2618", roupa="#22c55e", pantalon="#334155", zapatos="#475569")
PAPA184 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#5c3824", roupa="#64748b", pantalon="#334155", zapatos="#92400e")

EREA185 = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#1f1a1a", roupa="#facc15", vestido=True, zapatos="#3f2b1e")
EREA185_PIX = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#1f1a1a", roupa="#f472b6", pantalon="#f472b6", zapatos="#f6c39a")
AVO185 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#10b981", pantalon="#334155", zapatos="#3f2b1e")
PAPA185 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#5c3824", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def tarxeta(x, y, w=20, h=24, debuxo=()):
    return [rrect(x, y, w, h, 1.8, f=BRANCO, s=LIÑA, sw=1.2)] + list(debuxo)


def gato_mini(cx, cy, e=1.0):
    return [elipse(cx, cy + 2 * e, 5.5 * e, 4.5 * e, f="#64748b", s=LIÑA, sw=.9),
            poli([(cx - 4.5 * e, cy - e), (cx - 2 * e, cy - 5 * e), (cx - .5 * e, cy - 1.5 * e)], f="#64748b", s=LIÑA, sw=.7),
            poli([(cx + 4.5 * e, cy - e), (cx + 2 * e, cy - 5 * e), (cx + .5 * e, cy - 1.5 * e)], f="#64748b", s=LIÑA, sw=.7),
            elipse(cx - 2 * e, cy + 1.5 * e, .9 * e, .9 * e, f=NEGRO),
            elipse(cx + 2 * e, cy + 1.5 * e, .9 * e, .9 * e, f=NEGRO),
            elipse(cx, cy + 3.2 * e, .9 * e, .7 * e, f="#f472b6")]


def can_mini(cx, cy, e=1.0):
    return [elipse(cx, cy + 2 * e, 5.5 * e, 4.5 * e, f="#b45309", s=LIÑA, sw=.9),
            elipse(cx - 5.5 * e, cy + 1.5 * e, 2.2 * e, 4.5 * e, f="#92400e", s=LIÑA, sw=.7),
            elipse(cx + 5.5 * e, cy + 1.5 * e, 2.2 * e, 4.5 * e, f="#92400e", s=LIÑA, sw=.7),
            elipse(cx - 2 * e, cy + 1 * e, .9 * e, .9 * e, f=NEGRO),
            elipse(cx + 2 * e, cy + 1 * e, .9 * e, .9 * e, f=NEGRO),
            elipse(cx, cy + 3.5 * e, 1.3 * e, 1 * e, f=NEGRO)]


def abella_mini(cx, cy, e=1.0):
    return [elipse(cx - 2 * e, cy - 3 * e, 3 * e, 2.2 * e, f="#e0f2fe", s=LIÑA, sw=.7),
            elipse(cx + 2 * e, cy - 3 * e, 3 * e, 2.2 * e, f="#e0f2fe", s=LIÑA, sw=.7),
            elipse(cx, cy + e, 5.5 * e, 3.8 * e, f="#facc15", s=LIÑA, sw=.9),
            ruta(f"M{cx - 2 * e} {cy - 2.6 * e} L{cx - 2 * e} {cy + 4.6 * e} M{cx + 1.5 * e} {cy - 2.5 * e} L{cx + 1.5 * e} {cy + 4.5 * e}", s=NEGRO, sw=1.4),
            elipse(cx - 3.5 * e, cy + .5 * e, .8 * e, .8 * e, f=NEGRO)]


def flor_mini(cx, cy, e=1.0):
    f = [ruta(f"M{cx} {cy + 3 * e} L{cx} {cy + 9 * e}", s="#16a34a", sw=1.5)]
    for dx, dy in [(0, -3.5), (3.5, 0), (0, 3.5), (-3.5, 0)]:
        f.append(elipse(cx + dx * e, cy + dy * e, 2.6 * e, 2.6 * e, f="#f472b6", s=LIÑA, sw=.6))
    f.append(elipse(cx, cy, 2.4 * e, 2.4 * e, f="#facc15", s=LIÑA, sw=.6))
    return f


def arbore_mini(cx, cy, e=1.0):
    return [rrect(cx - 1.6 * e, cy + 2 * e, 3.2 * e, 7 * e, .6, f="#92400e", s=LIÑA, sw=.7),
            elipse(cx, cy - e, 5.5 * e, 5 * e, f="#22c55e", s=LIÑA, sw=.9)]


def chapeu_mini(cx, cy, e=1.0):
    return [elipse(cx, cy + 3 * e, 6.5 * e, 2 * e, f="#1d4ed8", s=LIÑA, sw=.8),
            rrect(cx - 4 * e, cy - 3.5 * e, 8 * e, 6.5 * e, 1.4, f="#2563eb", s=LIÑA, sw=.8),
            rrect(cx - 4 * e, cy + .8 * e, 8 * e, 1.5 * e, .3, f="#facc15")]


def avion_papel(x, y, e=1.0, ang=0):
    p = [poli([(x, y), (x + 18 * e, y - 4 * e), (x + 4 * e, y + 6 * e)], f=BRANCO, s=LIÑA, sw=1.0),
         poli([(x, y), (x + 18 * e, y - 4 * e), (x + 6 * e, y + 1.5 * e)], f="#e2e8f0", s=LIÑA, sw=.8),
         ruta(f"M{x + 5 * e} {y + 1.2 * e} L{x + 8 * e} {y + 4.5 * e}", s=LIÑA, sw=.7)]
    return xiro_formas(p, ang, x + 8 * e, y) if ang else p


def claqueta(x, y, aberta=False):
    f = [rrect(x, y, 16, 12, 1.2, f="#1e293b", s=LIÑA, sw=1.0),
         ruta(f"M{x + 2} {y + 5} L{x + 14} {y + 5} M{x + 2} {y + 8.5} L{x + 11} {y + 8.5}", s="#94a3b8", sw=.9)]
    tapa = [rrect(x, y - 4.2, 16, 4.2, .6, f="#0f172a", s=LIÑA, sw=.9)]
    for i in range(3):
        tapa.append(poli([(x + 2 + i * 5, y - 4.2), (x + 4.5 + i * 5, y - 4.2), (x + 3 + i * 5, y), (x + .5 + i * 5, y)], f=BRANCO))
    if aberta:
        tapa = xiro_formas(tapa, -26, x, y)
    return f + tapa


def nota(x, y, cor="#ef4444", e=1.0):
    return [elipse(x, y, 2.2 * e, 1.7 * e, f=cor, s=LIÑA, sw=.6),
            ruta(f"M{x + 2 * e} {y} L{x + 2 * e} {y - 7 * e} L{x + 5.5 * e} {y - 5.5 * e}", s=cor, sw=1.4 * e)]


def mascara_lobo(cx, cy, e=1.0, sorriso=False):
    f = [poli([(cx - 8 * e, cy - 3 * e), (cx - 6 * e, cy - 12 * e), (cx - 2 * e, cy - 6 * e)], f="#64748b", s=LIÑA, sw=1.0),
         poli([(cx + 8 * e, cy - 3 * e), (cx + 6 * e, cy - 12 * e), (cx + 2 * e, cy - 6 * e)], f="#64748b", s=LIÑA, sw=1.0),
         elipse(cx, cy, 9.5 * e, 8 * e, f="#64748b", s=LIÑA, sw=1.2),
         elipse(cx, cy + 3.5 * e, 6 * e, 3.8 * e, f="#cbd5e1", s=LIÑA, sw=.8),
         elipse(cx - 3.5 * e, cy - 2 * e, 2 * e, 1.7 * e, f="#facc15", s=LIÑA, sw=.7),
         elipse(cx + 3.5 * e, cy - 2 * e, 2 * e, 1.7 * e, f="#facc15", s=LIÑA, sw=.7),
         elipse(cx - 3.5 * e, cy - 2 * e, .8 * e, .8 * e, f=NEGRO),
         elipse(cx + 3.5 * e, cy - 2 * e, .8 * e, .8 * e, f=NEGRO),
         elipse(cx, cy + 2 * e, 1.8 * e, 1.3 * e, f=NEGRO)]
    if sorriso:
        f.append(ruta(f"M{cx - 4 * e} {cy + 4.8 * e} Q{cx} {cy + 7.5 * e} {cx + 4 * e} {cy + 4.8 * e}", s=LIÑA, sw=1.1))
    else:
        f += [ruta(f"M{cx - 4.5 * e} {cy + 4.8 * e} L{cx + 4.5 * e} {cy + 4.8 * e}", s=LIÑA, sw=1.1),
              poli([(cx - 3 * e, cy + 4.8 * e), (cx - 1.5 * e, cy + 8.5 * e), (cx - .2 * e, cy + 4.8 * e)], f=BRANCO, s=LIÑA, sw=.6),
              poli([(cx + .2 * e, cy + 4.8 * e), (cx + 1.5 * e, cy + 8.5 * e), (cx + 3 * e, cy + 4.8 * e)], f=BRANCO, s=LIÑA, sw=.6)]
    return f


def serpentinas():
    return [ruta("M12 6 Q24 22 38 10 Q52 2 62 18", s="#ef4444", sw=1.8),
            ruta("M96 4 Q112 20 126 8 Q140 2 152 16", s="#3b82f6", sw=1.8),
            elipse(24, 14, 1.5, 1.5, f="#facc15"), elipse(50, 12, 1.5, 1.5, f="#22c55e"),
            elipse(118, 12, 1.5, 1.5, f="#f472b6"), elipse(142, 10, 1.5, 1.5, f="#facc15")]


def conta_rolo(x, y, cor, w=9, h=12, vertical=True):
    if vertical:
        return [rrect(x - w / 2, y - h / 2, w, h, 2.2, f=cor, s=LIÑA, sw=1.1),
                elipse(x, y - h / 2 + 1.2, w / 2 - .5, 1.6, f="#fef3c7", s=LIÑA, sw=.7)]
    return [rrect(x - h / 2, y - w / 2, h, w, 2.2, f=cor, s=LIÑA, sw=1.1),
            elipse(x + h / 2 - 1.2, y, 1.6, w / 2 - .5, f="#fef3c7", s=LIÑA, sw=.7)]


# ============================================================ 181 · A rima de Mariña
def conto_181_s1_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + serpentinas()
    f += cr5(MARINA181, 80, 95, 62, boca="recta", man_e=(52, 54), man_d=(108, 54))
    f += tarxeta(30, 36, 22, 26, gato_mini(41, 47, 1.2))
    f += tarxeta(108, 36, 22, 26, can_mini(119, 47, 1.2))
    f += [ruta("M72 16 Q76 11 80 15 Q82 18 79 20", s=LIÑA, sw=1.4), elipse(79, 23, 1.1, 1.1, f=LIÑA)]
    return f


def conto_181_s1_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + serpentinas() + mesa(78, 95, 84, 24)
    f += tarxeta(48, 48, 22, 25, abella_mini(59, 60, 1.15))
    f += tarxeta(86, 48, 22, 25, flor_mini(97, 58, 1.15))
    f += cr5(FIZ181, 128, 95, 62, boca="recta", man_e=(108, 46), man_d=(148, 46))
    f += lua_pano(32, 74, 24, pose="sentada", espello=False)
    return f


def conto_181_s1_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + serpentinas() + mesa(84, 95, 76, 22)
    f += cr5(MARINA181, 44, 95, 62, ollos="pechados", boca="o", man_d=(52, 42))
    f += tarxeta(56, 48, 20, 24, gato_mini(66, 59, 1.1))
    f += tarxeta(82, 48, 20, 24, chapeu_mini(92, 60, 1.1))
    f += cr5(FIZ181, 130, 95, 62, boca="aberta", ollos="grandes")
    return f


def conto_181_s1_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 92, 22)
    f += [rrect(44, 66, 14, 10, 1, f="#e0f2fe", s=LIÑA, sw=.8), rrect(98, 66, 14, 10, 1, f="#fce7f3", s=LIÑA, sw=.8), rrect(72, 68, 14, 9, 1, f="#dcfce7", s=LIÑA, sw=.8)]
    f += cr5(MARINA181, 52, 95, 62, boca="aberta", man_e=(32, 48), man_d=(72, 48))
    f += tarxeta(18, 30, 20, 24, abella_mini(28, 42, 1.1))
    f += tarxeta(68, 30, 20, 24, arbore_mini(78, 40, 1.1))
    f += cr5(FIZ181, 128, 95, 62, boca="sorriso", man_e=(118, 52), man_d=(134, 52))
    return f


def conto_181_s1_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 96, 20)
    f += cr5(FIZ181, 36, 95, 62, boca="sorriso", man_d=(56, 48))
    f += [rrect(52, 42, 16, 8, 3, f="#78350f", s=LIÑA, sw=1.0), rrect(58, 37, 6, 7, 1, f="#78350f", s=LIÑA, sw=.9)]
    f += tarxeta(74, 34, 18, 22, can_mini(83, 44, .95))
    f += cr5(MARINA181, 124, 95, 62, boca="sorriso", man_e=(116, 42))
    f += tarxeta(48, 66, 15, 16, [elipse(55.5, 74, 4, 3, f="#facc15", s=LIÑA, sw=.7)])
    f += tarxeta(67, 66, 15, 16, gato_mini(74.5, 73, .7))
    f += tarxeta(86, 66, 15, 16, [elipse(93.5, 74, 4.5, 3, f="#4ade80", s=LIÑA, sw=.7)])
    f += tarxeta(105, 66, 15, 16, [rrect(108, 71, 9, 6, 1, f="#ef4444", s=LIÑA, sw=.7)])
    return f


def conto_181_s1_6():
    f = fondo("#bae6fd") + chao(76, "#d6b084", "#9a734c") + serpentinas()
    f += cr5(MARINA181, 44, 94, 62, boca="aberta", man_d=(72, 40))
    f += avion_papel(78, 24, 1.35, -14)
    f += [ruta("M86 24 L92 22 M88 26 L93 25", s="#334155", sw=.9)]
    f += cr5(FIZ181, 98, 94, 60, boca="aberta", man_e=(80, 40))
    f += adulta(MESTRA181, 134, 94, 82, boca="sorriso", ba=((120, 52), (124, 46)), bd=((146, 52), (140, 46)))
    for cx, cy, cor in [(32, 22, "#ef4444"), (64, 16, "#3b82f6"), (110, 20, "#facc15"), (130, 14, "#22c55e"), (72, 34, "#ec4899"), (118, 36, "#f97316")]:
        f.append(elipse(cx, cy, 1.8, 1.4, f=cor))
    return f


def conto_181_s1_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(102, 95, 58, 24)
    f += [elipse(94, 66, 10, 6, f="#ef4444", s=LIÑA, sw=1.1), rrect(84, 60, 20, 6, 1, f="#b91c1c", s=LIÑA, sw=1.0),
          ruta("M110 66 L122 58", s="#94a3b8", sw=2.2), elipse(123, 57, 3.5, 2.5, f="#94a3b8", s=LIÑA, sw=.8)]
    f += adulta(PAPA181, 76, 95, 86, boca="recta", ollos="pechados", ba=((60, 54), (86, 62)), bd=((92, 54), (108, 60)))
    cx, cy, e = cabeza_de(76, 95, 86)
    f += franxa(cx, cy, e, "#5c3824")
    f += cr5(MARINA181, 46, 95, 62, boca="sorriso", man_d=(72, 28))
    f += lua_pano(136, 95, 24, pose="sentada", espello=True)
    return f


def conto_181_s1_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(94, 52, 52, 42, 2, f="#e2e8f0", s=LIÑA, sw=1.3), rrect(98, 46, 44, 10, 2, f="#cbd5e1", s=LIÑA, sw=1.2)]
    for bx, by, r in [(106, 46, 4.5), (114, 43, 5.5), (124, 45, 5), (132, 47, 4), (118, 48, 4.5)]:
        f.append(elipse(bx, by, r, r * .8, f=BRANCO, s="#94a3b8", sw=.8))
    f += adulta(PAPA181, 104, 95, 84, boca="o", ba=((90, 54), (82, 58)))
    cx, cy, e = cabeza_de(104, 95, 84)
    f += franxa(cx, cy, e, "#5c3824")
    f += [rrect(94, 54, 20, 28, 2, f=BRANCO, s=LIÑA, sw=1.0)]
    f += cr5(MARINA181, 48, 95, 62, boca="sorriso", man_d=(78, 56))
    f += [rrect(74, 51, 11, 7, 1.5, f="#facc15", s=LIÑA, sw=1.0), rrect(74, 51, 11, 2.5, .5, f="#16a34a")]
    return f


# ============================================================ 182 · A obra de Hugo
def palco_182():
    return cuarto("#fef3c7", "#c99a68", "#8a5a34", y=70) + [
        rrect(112, 10, 38, 66, 2, f="#b91c1c", s=LIÑA, sw=1.3),
        ruta("M122 10 L122 76 M132 10 L132 76 M142 10 L142 76", s="#7f1d1d", sw=1.2)]


def conto_182_s2_1():
    f = palco_182() + [rrect(26, 62, 24, 32, 2, f="#92400e", s=LIÑA, sw=1.2)]
    f += cr5_s(HUGO182, 38, 72, 56, boca="aberta", man_d=(62, 42)) + claqueta(58, 36, aberta=True)
    f += cr5(UXIA182, 110, 94, 60, boca="recta")
    f += [rrect(114, 10, 36, 66, 2, f="#b91c1c", s=LIÑA, sw=1.3)]
    return f


def conto_182_s2_2():
    f = palco_182() + [rrect(14, 64, 22, 30, 2, f="#92400e", s=LIÑA, sw=1.2)]
    f += cr5(HUGO182, 58, 86, 62, boca="aberta", man_e=(38, 22), man_d=(78, 22))
    f += lua_pano(84, 94, 22, pose="de_pe", espello=True)
    f += cr5(UXIA182, 132, 94, 60, boca="recta")
    f += [ruta("M48 92 L68 92", s="#94a3b8", sw=1.2)]
    return f


def conto_182_s2_3():
    f = palco_182()
    f += [rrect(16, 44, 34, 42, 1, f="#fde68a", s=LIÑA, sw=1.3),
          poli([(12, 44), (54, 44), (33, 28)], f="#dc2626", s=LIÑA, sw=1.3)]
    f += cr5(HUGO182, 66, 94, 62, boca="recta", gorro="#f9a8d4")
    f += [elipse(56, 36, 4, 4, f="#f9a8d4", s=LIÑA, sw=.8), elipse(76, 36, 4, 4, f="#f9a8d4", s=LIÑA, sw=.8)]
    f += [rrect(110, 62, 24, 32, 2, f="#92400e", s=LIÑA, sw=1.2)]
    f += cr5_s(UXIA182, 122, 72, 56, boca="recta", man_e=(104, 26))
    return f


def conto_182_s2_4():
    f = palco_182()
    f += cr5(HUGO182, 46, 94, 62, boca="o", mira=(1, 0))
    f += [rrect(108, 62, 24, 32, 2, f="#92400e", s=LIÑA, sw=1.2)]
    f += cr5_s(UXIA182, 120, 72, 56, boca="recta", man_e=(106, 20), man_d=(108, 34))
    return f


def conto_182_s2_5():
    f = palco_182()
    f += cr5(HUGO182, 48, 94, 62, boca="aberta", man_d=(72, 46)) + claqueta(66, 38, aberta=False)
    f += liñas("M66 34 L62 28 M76 34 L80 28 M84 40 L90 38", "#ef4444", 1.5)
    f += cr5(UXIA182, 114, 88, 62, boca="aberta", man_e=(96, 36), man_d=(132, 36))
    return f


def conto_182_s2_6():
    f = palco_182()
    for px in [16, 44, 72]:
        f += [rrect(px, 50, 20, 26, 1, f="#fde68a", s=LIÑA, sw=1.0),
              poli([(px - 2, 50), (px + 22, 50), (px + 10, 40)], f="#dc2626", s=LIÑA, sw=.9)]
    f += cr5(HUGO182, 56, 92, 60, boca="sorriso")
    f += [rrect(112, 60, 24, 34, 2, f="#92400e", s=LIÑA, sw=1.2)]
    f += cr5_s(UXIA182, 124, 70, 56, boca="sorriso", man_e=(102, 42)) + claqueta(90, 36, aberta=True)
    for ax, cor in [(24, "#60a5fa"), (46, "#f472b6"), (84, "#4ade80")]:
        f += [elipse(ax, 95, 8, 4, f=cor, s=LIÑA, sw=.8)]
    return f


def conto_182_s2_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(92, 52, 54, 42, 2, f="#e2e8f0", s=LIÑA, sw=1.3), rrect(98, 46, 44, 10, 2, f="#cbd5e1", s=LIÑA, sw=1.2)]
    for bx, by, r in [(106, 46, 4.5), (118, 43, 5.5), (130, 46, 4.5)]:
        f.append(elipse(bx, by, r, r * .8, f=BRANCO, s="#94a3b8", sw=.8))
    f += adulta(PAPA182, 106, 95, 86, boca="aberta", ollos="pechados")
    cx, cy, e = cabeza_de(106, 95, 86)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += [ruta(f"M{cx - 10 * e} {cy} Q{cx} {cy - 14 * e} {cx + 10 * e} {cy}", s="#1f2937", sw=2.4),
          elipse(cx - 10 * e, cy + e, 3.8 * e, 5.2 * e, f="#ef4444", s=LIÑA, sw=1.0),
          elipse(cx + 10 * e, cy + e, 3.8 * e, 5.2 * e, f="#ef4444", s=LIÑA, sw=1.0)]
    f += nota(128, 22, "#3b82f6", 1.1) + nota(88, 20, "#ef4444", 1.0)
    f += cr5(HUGO182, 46, 95, 62, boca="aberta", man_d=(62, 28))
    return f


def conto_182_s2_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += cr5(HUGO182, 46, 95, 62, boca="sorriso", man_d=(70, 44))
    f += [rrect(64, 28, 22, 26, 1.5, f=BRANCO, s=LIÑA, sw=1.2),
          elipse(75, 41, 6, 8, f="#fde68a", s=LIÑA, sw=1.1),
          ruta("M73 37 Q78 41 73 45", s=LIÑA, sw=1.0)]
    f += adulta(PAPA182, 114, 95, 86, boca="o", ba=((100, 52), (96, 36)), bd=((128, 54), (136, 56)))
    cx, cy, e = cabeza_de(114, 95, 86)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += [rrect(132, 54, 14, 18, 1, f="#38bdf8", s=LIÑA, sw=.9),
          elipse(cx - 10 * e, cy + 16 * e, 3.2 * e, 4.5 * e, f="#ef4444", s=LIÑA, sw=.9)]
    return f


# ============================================================ 183 · O coro de Xoán
def conto_183_s3_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(XOAN183, 44, 95, 62, boca="aberta", ollos="pechados")
    f += liñas("M58 46 L68 42 M58 50 L68 50 M58 54 L68 58", "#ef4444", 1.5)
    f += cr5(NARA183, 92, 95, 62, boca="recta")
    f += cr5(BREIXO183, 128, 95, 62, boca="recta")
    return f


def conto_183_s3_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += adulta(DIR183, 30, 95, 86, boca="recta", bd=((46, 50), (54, 66)))
    cx, cy, e = cabeza_de(30, 95, 86)
    f += [poli([(cx - 4, cy + 11), (cx + 4, cy + 15), (cx + 4, cy + 11), (cx - 4, cy + 15)], f="#dc2626", s=LIÑA, sw=.6)]
    f += cr5(XOAN183, 76, 95, 62, boca="aberta", ollos="pechados")
    f += cr5(BREIXO183, 120, 95, 62, boca="triste", man_e=(108, 40), man_d=(132, 40))
    f += lua_pano(144, 95, 22, pose="de_pe", espello=True)
    return f


def conto_183_s3_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(84, 95, 42, 22)
    f += [elipse(84, 62, 10, 10, f="#1f2937", s=LIÑA, sw=1.3), elipse(84, 62, 5, 5, f="#475569", s=LIÑA, sw=.9), elipse(84, 62, 2, 2, f="#94a3b8")]
    f += nota(96, 48, "#ef4444", 1.1) + nota(72, 46, "#ef4444", 1.0)
    f += cr5_s(XOAN183, 42, 86, 58, boca="o", ollos="grandes")
    f += adulta(DIR183, 128, 95, 86, boca="sorriso")
    cx, cy, e = cabeza_de(128, 95, 86)
    f += [poli([(cx - 4, cy + 11), (cx + 4, cy + 15), (cx + 4, cy + 11), (cx - 4, cy + 15)], f="#dc2626", s=LIÑA, sw=.6)]
    return f


def conto_183_s3_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(XOAN183, 56, 95, 62, boca="sorriso", man_d=(72, 42))
    f += cr5(NARA183, 104, 95, 62, boca="sorriso")
    f += nota(92, 46, "#ec4899", 1.1) + nota(78, 38, "#3b82f6", 1.0)
    return f


def conto_183_s3_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += avion_papel(72, 26, 1.35, 18)
    f += [ruta("M56 18 Q64 22 72 26", s="#94a3b8", sw=1.1)]
    f += cr5(XOAN183, 38, 95, 60, boca="o")
    f += cr5(NARA183, 76, 95, 60, boca="o")
    f += cr5(BREIXO183, 112, 95, 60, boca="o")
    f += adulta(DIR183, 140, 95, 82, boca="sorriso")
    return f


def conto_183_s3_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(BREIXO183, 30, 95, 60, boca="sorriso") + nota(36, 30, "#22c55e", 1.15)
    f += cr5(XOAN183, 68, 95, 60, boca="sorriso") + nota(74, 26, "#3b82f6", 1.15)
    f += cr5(NARA183, 106, 95, 60, boca="sorriso") + nota(112, 30, "#ec4899", 1.15)
    f += adulta(DIR183, 138, 95, 84, boca="sorriso", ollos="pechados", ba=((126, 56), (134, 54)))
    return f


def conto_183_s3_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(94, 52, 52, 42, 2, f="#e2e8f0", s=LIÑA, sw=1.3), rrect(98, 46, 44, 10, 2, f="#cbd5e1", s=LIÑA, sw=1.2)]
    f += adulta(PAPA183, 104, 95, 86, boca="aberta", ollos="pechados")
    cx, cy, e = cabeza_de(104, 95, 86)
    f += bigote(cx, cy, e, "#1f1a1a")
    f += nota(128, 22, "#3b82f6", 1.2)
    f += cr5(XOAN183, 46, 95, 62, boca="aberta", man_d=(72, 42))
    f += [ruta("M72 42 L84 30", s="#92400e", sw=2.2), elipse(85, 29, 3.2, 4.2, f="#b45309", s=LIÑA, sw=.8)]
    return f


def conto_183_s3_8():
    f = cuarto("#fef3c7", "#c9a87c", "#8a623c", y=68)
    f += [rrect(16, 20, 38, 60, 1.5, f="#bae6fd", s=LIÑA, sw=1.4), rrect(52, 20, 6, 60, .8, f="#92400e", s=LIÑA, sw=1.1)]
    f += adulta(VECINA183, 34, 95, 82, boca="aberta")
    cx, cy, e = cabeza_de(34, 95, 82)
    for rx, ry in [(-6, -8), (0, -10), (6, -8)]:
        f.append(elipse(cx + rx * e, cy + ry * e, 2.8 * e, 2.4 * e, f="#f472b6", s=LIÑA, sw=.7))
    f += nota(50, 26, "#ec4899", 1.1)
    f += cr5(XOAN183, 82, 95, 62, boca="sorriso", man_e=(56, 44), man_d=(104, 44))
    f += [ruta("M104 44 L112 34", s="#92400e", sw=2.0), elipse(113, 33, 2.8, 3.8, f="#b45309", s=LIÑA, sw=.8)]
    f += adulta(PAPA183, 126, 95, 86, boca="o")
    cx2, cy2, e2 = cabeza_de(126, 95, 86)
    f += bigote(cx2, cy2, e2, "#1f1a1a")
    f += [rrect(116, 54, 20, 28, 2, f=BRANCO, s=LIÑA, sw=1.0)]
    return f


# ============================================================ 184 · O lobo con cordóns verdes
def casitas_184():
    return [rrect(14, 46, 28, 30, 1, f="#fef08a", s=LIÑA, sw=1.1), poli([(11, 46), (45, 46), (28, 32)], f="#f59e0b", s=LIÑA, sw=1.0),
            rrect(64, 46, 28, 30, 1, f="#fed7aa", s=LIÑA, sw=1.1), poli([(61, 46), (95, 46), (78, 32)], f="#b45309", s=LIÑA, sw=1.0),
            rrect(114, 46, 28, 30, 1, f="#fca5a5", s=LIÑA, sw=1.1), poli([(111, 46), (145, 46), (128, 32)], f="#dc2626", s=LIÑA, sw=1.0)]


def conto_184_s4_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + casitas_184()
    f += cr5(SIMON184, 52, 95, 62, roupa="#64748b", pantalon="#475569")
    cx, cy, e = cabeza_de(52, 95, 62)
    f += mascara_lobo(cx, cy, 1.05, sorriso=False)
    f += cr5(IVAN184, 118, 95, 62, boca="o", ollos="grandes", man_e=(96, 48))
    return f


def conto_184_s4_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(50, 95, 62, 26)
    f += cr5_s(IVAN184, 50, 92, 48, boca="o")
    f += cr5(SIMON184, 108, 95, 62, roupa="#64748b", pantalon="#475569")
    cx, cy, e = cabeza_de(108, 95, 62)
    f += mascara_lobo(cx, cy - 3, 1.0, sorriso=False)
    f += liñas("M118 28 L128 24 M120 34 L130 34", "#334155", 1.3)
    f += [rrect(130, 72, 22, 22, 2, f="#92400e", s=LIÑA, sw=1.1)]
    f += lua_pano(141, 72, 22, pose="sentada", espello=True)
    return f


def conto_184_s4_3():
    f = fondo("#fef9c3") + chao(68, "#d6b084", "#9a734c")
    for zx in [62, 102]:
        f += [rrect(zx - 16, 56, 32, 18, 6, f="#475569", s=LIÑA, sw=1.4),
              rrect(zx - 16, 68, 32, 6, 2, f=BRANCO, s=LIÑA, sw=1.1),
              ruta(f"M{zx - 6} 58 L{zx + 4} 62 M{zx - 4} 62 L{zx + 6} 58", s="#22c55e", sw=2.2)]
    f += [ruta("M66 64 Q58 76 48 72", s="#22c55e", sw=2.2), elipse(110, 65, 4, 3, f="#3b82f6")]
    f += cr5_s(IVAN184, 28, 92, 52, boca="sorriso", man_d=(54, 64))
    return f


def conto_184_s4_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(SIMON184, 56, 95, 64, boca="aberta")
    cx, cy, e = cabeza_de(56, 95, 64)
    f += [rrect(cx - 5, cy + 5, 10, 4, 1, f=BRANCO, s=LIÑA, sw=.6), rrect(cx - 1, cy + 5, 2.4, 3.5, .4, f="#1f2937")]
    f += mascara_lobo(cx, cy - 14, .95, sorriso=True)
    f += cr5(IVAN184, 114, 95, 62, boca="aberta", man_e=(86, 50))
    return f


def conto_184_s4_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(58, 52, 44, 34, 1.5, f=BRANCO, s=LIÑA, sw=1.3)]
    f += mascara_lobo(72, 66, .65, sorriso=True)
    f += [elipse(88, 69, 4.5, 4.5, f="#ef4444"), elipse(93, 69, 4.5, 4.5, f="#ef4444"), poli([(84, 71), (97, 71), (90.5, 80)], f="#ef4444")]
    f += cr5_s(IVAN184, 36, 92, 58, boca="sorriso")
    f += cr5_s(SIMON184, 124, 92, 58, boca="sorriso")
    return f


def conto_184_s4_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(SIMON184, 42, 95, 62, roupa="#64748b", pantalon="#475569", man_e=(48, 54), man_d=(48, 54))
    cx, cy, e = cabeza_de(42, 95, 62)
    f += mascara_lobo(cx, cy, .95, sorriso=True)
    for by in [48, 55]:
        f.append(rrect(36, by, 18, 6.5, .8, f="#dc2626", s=LIÑA, sw=.8))
    f += avion_papel(76, 26, 1.2, 8)
    for px, cor in [(100, "#fda4af"), (120, "#f9a8d4"), (140, "#fbcfe8")]:
        f += cr5(dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa=cor, pantalon="#334155", zapatos="#3f2b1e"), px, 95, 52, boca="sorriso")
        cxp, cyp, ep = cabeza_de(px, 95, 52)
        f += [elipse(cxp - 6, cyp - 7, 2.8, 3.2, f="#f9a8d4", s=LIÑA, sw=.7), elipse(cxp + 6, cyp - 7, 2.8, 3.2, f="#f9a8d4", s=LIÑA, sw=.7)]
    return f


def conto_184_s4_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += adulta(PAPA184, 52, 95, 86)
    cx, cy, e = cabeza_de(52, 95, 86)
    f += mascara_lobo(cx, cy, 1.15, sorriso=True)
    for sx in [42, 58]:
        f += [rrect(sx - 6, 88, 13, 8, 2.5, f="#b45309", s=LIÑA, sw=1.1),
              ruta(f"M{sx - 2} 88 L{sx - 2} 96 M{sx + 2} 88 L{sx + 2} 96 M{sx - 6} 92 L{sx + 7} 92", s="#fde68a", sw=.9)]
    f += cr5(IVAN184, 114, 95, 62, boca="recta", man_e=(86, 54))
    f += [ruta("M86 54 L84 94", s="#92400e", sw=2.2), rrect(76, 88, 16, 7, 1.5, f="#e2e8f0", s=LIÑA, sw=.9)]
    return f


def conto_184_s4_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [elipse(84, 86, 26, 7, f="#bae6fd", s="#38bdf8", sw=1.0)]
    f += [rrect(30, 62, 34, 16, 6, f="#64748b", s=LIÑA, sw=1.3),
          rrect(28, 74, 10, 12, 3, f="#334155", s=LIÑA, sw=1.1),
          rrect(52, 74, 10, 12, 3, f="#334155", s=LIÑA, sw=1.1),
          elipse(66, 60, 9.5, 9, f="#efba90", s=LIÑA, sw=1.2)]
    f += mascara_lobo(66, 48, .85, sorriso=True)
    f += liñas("M76 62 L92 66 M76 66 L94 74 M76 58 L90 58", "#38bdf8", 1.5)
    f += cr5(IVAN184, 124, 95, 62, boca="aberta", man_d=(144, 52))
    f += [ruta("M144 52 L144 94", s="#92400e", sw=2.0), rrect(138, 88, 12, 6, 1.2, f="#e2e8f0", s=LIÑA, sw=.8)]
    return f


# ============================================================ 185 · O colar de Erea
def colar_8(cx, cy, cores):
    f = [ruta(f"M{cx - 26} {cy - 8} Q{cx} {cy + 20} {cx + 26} {cy - 8}", s=LIÑA, sw=1.1)]
    pts = [(cx - 23, cy - 2), (cx - 18, cy + 5), (cx - 11, cy + 9), (cx - 4, cy + 12),
           (cx + 4, cy + 12), (cx + 11, cy + 9), (cx + 18, cy + 5), (cx + 23, cy - 2)]
    for (x, y), c in zip(pts, cores):
        f += conta_rolo(x, y, c, 6.5, 8.5, vertical=True)
    return f


def conto_185_s1_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(84, 95, 88, 22)
    f += [rrect(108, 62, 10, 12, 1, f="#ef4444", s=LIÑA, sw=.8), rrect(120, 62, 10, 12, 1, f="#3b82f6", s=LIÑA, sw=.8)]
    f += cr5(EREA185, 60, 95, 62, boca="recta", man_e=(52, 62), man_d=(70, 62))
    f += colar_8(60, 60, ["#ef4444", "#3b82f6", "#ef4444", "#3b82f6", "#ef4444", "#ef4444", "#3b82f6", "#ef4444"])
    return f


def conto_185_s1_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(78, 95, 76, 22)
    f += cr5(EREA185, 58, 95, 62, boca="triste", man_d=(82, 48))
    f += conta_rolo(85, 47, "#ef4444", 7, 9)
    f += colar_8(68, 64, ["#ef4444", "#3b82f6", "#ef4444", "#3b82f6", "#ef4444", "#ef4444", "#3b82f6"])
    f += [rrect(122, 72, 22, 22, 2, f="#92400e", s=LIÑA, sw=1.1)]
    f += lua_pano(133, 72, 22, pose="sentada", espello=True)
    return f


def conto_185_s1_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(74, 95, 96, 22)
    cores = ["#ef4444", "#3b82f6", "#ef4444", "#3b82f6", "#ef4444", "#ef4444", "#3b82f6", "#ef4444"]
    for i, c in enumerate(cores):
        f += conta_rolo(32 + i * 11, 68, c, 7.5, 9.5)
    f += [elipse(81.5, 68, 12, 8.5, f=None, s="#f59e0b", sw=1.6)]
    f += cr5(EREA185, 46, 95, 60, boca="o", man_d=(76, 60))
    f += adulta(AVO185, 130, 95, 86, boca="sorriso")
    cx, cy, e = cabeza_de(130, 95, 86)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def conto_185_s1_4():
    f = fondo("#fef3c7") + [rrect(8, 36, 144, 34, 3, f="#d6b084", s=LIÑA, sw=1.4),
                             ruta("M12 52 L148 52", s=LIÑA, sw=1.6)]
    cores = ["#ef4444", "#3b82f6", "#ef4444", "#3b82f6", "#ef4444", "#ef4444", "#3b82f6", "#ef4444"]
    for i, c in enumerate(cores):
        f += conta_rolo(24 + i * 16, 52, c, 12, 16, vertical=False)
    f += [rrect(79, 39, 35, 26, 3, f=None, s="#111827", sw=2.0),
          poli([(96, 86), (92, 62), (100, 62)], f="#f6c39a", s=LIÑA, sw=1.2)]
    return f


def conto_185_s1_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 108, 22)
    f += [ruta("M28 68 L98 68", s=LIÑA, sw=1.5)]
    for i, c in enumerate(["#ef4444", "#3b82f6", "#ef4444", "#3b82f6", "#ef4444"]):
        f += conta_rolo(36 + i * 11, 68, c, 8, 10, vertical=False)
    f += conta_rolo(96, 62, "#3b82f6", 8, 10, vertical=False)
    for i, c in enumerate(["#ef4444", "#3b82f6", "#ef4444"]):
        f += conta_rolo(116 + i * 10, 74, c, 7, 9, vertical=True)
    f += cr5(EREA185, 76, 95, 62, boca="recta", man_e=(82, 60), man_d=(96, 60))
    return f


def conto_185_s1_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(EREA185, 62, 95, 64, boca="aberta", man_e=(34, 42), man_d=(90, 42))
    f += colar_8(62, 56, ["#ef4444", "#3b82f6", "#ef4444", "#3b82f6", "#ef4444", "#3b82f6", "#ef4444", "#3b82f6"])
    f += adulta(AVO185, 118, 95, 86, boca="sorriso", ba=((104, 54), (110, 48)), bd=((132, 54), (124, 48)))
    cx, cy, e = cabeza_de(118, 95, 86)
    f += bigote(cx, cy, e, "#cbd5e1")
    f += lua_pano(26, 95, 24, pose="sentada", espello=False)
    return f


def conto_185_s1_7():
    f = cuarto("#e0e7ff", "#c9a87c", "#8a623c", y=68)
    f += [rrect(24, 62, 112, 32, 3, f="#f9a8d4", s=LIÑA, sw=1.4), rrect(24, 54, 24, 14, 4, f=BRANCO, s=LIÑA, sw=1.2)]
    f += cr5_s(EREA185_PIX, 54, 78, 54, boca="recta", man_d=(70, 34))
    f += adulta(PAPA185, 108, 92, 86, boca="sorriso", ba=((94, 52), (68, 56)))
    cx, cy, e = cabeza_de(108, 92, 86)
    f += franxa(cx, cy, e, "#5c3824")
    return f


def conto_185_s1_8():
    f = cuarto("#e0e7ff", "#c9a87c", "#8a623c", y=68)
    f += [rrect(24, 62, 112, 32, 3, f="#f9a8d4", s=LIÑA, sw=1.4)]
    f += adulta(PAPA185, 56, 92, 86, boca="recta", ba=((42, 46), (34, 40)), bd=((70, 46), (78, 40)))
    cx, cy, e = cabeza_de(56, 92, 86)
    f += franxa(cx, cy, e, "#5c3824")
    f += liñas("M30 34 Q24 38 30 42 M82 34 Q88 38 82 42", "#3b82f6", 1.6)
    f += cr5_s(EREA185_PIX, 108, 78, 56, boca="aberta", man_e=(90, 42), man_d=(126, 42))
    return f


ESCENAS = {
    "conto_181_s1_1": (conto_181_s1_1, "Sen rima"),
    "conto_181_s1_2": (conto_181_s1_2, "Bonitos xuntos"),
    "conto_181_s1_3": (conto_181_s1_3, "Di en alto"),
    "conto_181_s1_4": (conto_181_s1_4, "Buscar máis"),
    "conto_181_s1_5": (conto_181_s1_5, "Proba en galego"),
    "conto_181_s1_6": (conto_181_s1_6, "Un avión"),
    "conto_181_s1_7": (conto_181_s1_7, "O pai poeta"),
    "conto_181_s1_8": (conto_181_s1_8, "A lei da rima"),
    "conto_182_s2_1": (conto_182_s2_1, "O director"),
    "conto_182_s2_2": (conto_182_s2_2, "Máis forte"),
    "conto_182_s2_3": (conto_182_s2_3, "Cambio"),
    "conto_182_s2_4": (conto_182_s2_4, "Nin idea"),
    "conto_182_s2_5": (conto_182_s2_5, "Un sinal novo"),
    "conto_182_s2_6": (conto_182_s2_6, "Por quendas"),
    "conto_182_s2_7": (conto_182_s2_7, "O pai cantante"),
    "conto_182_s2_8": (conto_182_s2_8, "De fronte"),
    "conto_183_s3_1": (conto_183_s3_1, "O coro"),
    "conto_183_s3_2": (conto_183_s3_2, "Non saben"),
    "conto_183_s3_3": (conto_183_s3_3, "Escoitar"),
    "conto_183_s3_4": (conto_183_s3_4, "A regra"),
    "conto_183_s3_5": (conto_183_s3_5, "Avisos no aire"),
    "conto_183_s3_6": (conto_183_s3_6, "“Harmony”"),
    "conto_183_s3_7": (conto_183_s3_7, "O pai canta"),
    "conto_183_s3_8": (conto_183_s3_8, "A veciña"),
    "conto_184_s4_1": (conto_184_s4_1, "Cairos"),
    "conto_184_s4_2": (conto_184_s4_2, "Buscar a Simón"),
    "conto_184_s4_3": (conto_184_s4_3, "Os cordóns"),
    "conto_184_s4_4": (conto_184_s4_4, "A cara"),
    "conto_184_s4_5": (conto_184_s4_5, "Outro lobo"),
    "conto_184_s4_6": (conto_184_s4_6, "Axudar"),
    "conto_184_s4_7": (conto_184_s4_7, "O pai lobo"),
    "conto_184_s4_8": (conto_184_s4_8, "Soprar"),
    "conto_185_s1_1": (conto_185_s1_1, "O colar"),
    "conto_185_s1_2": (conto_185_s1_2, "A última"),
    "conto_185_s1_3": (conto_185_s1_3, "En voz alta"),
    "conto_185_s1_4": (conto_185_s1_4, "Aí está"),
    "conto_185_s1_5": (conto_185_s1_5, "Volver atrás"),
    "conto_185_s1_6": (conto_185_s1_6, "O colar ben"),
    "conto_185_s1_7": (conto_185_s1_7, "Bicos e cóxegas"),
    "conto_185_s1_8": (conto_185_s1_8, "Desde o bico"),
}
