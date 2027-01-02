#!/usr/bin/env python3
"""Láminas dos contos 196, 197, 198, 199 e 200 (de 5 a 6 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de
from debuxos_02_c import adulta as _adulta0, franxa, cuarto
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
AMARO196 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#e8bd55", roupa="#f8fafc", peto="#2563eb", pantalon="#2563eb", zapatos="#3f2b1e")
PAPA196 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#5c3824", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")

SABELA197 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#5c3824", roupa="#22c55e", vestido=True, zapatos="#3f2b1e")
AVOA197 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", roupa="#a855f7", falda="#475569", zapatos="#3f2b1e")
MESTRA197 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#fde68a", bufanda="#2563eb", falda="#334155", zapatos="#3f2b1e")
PAPA197 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#cbd5e1", roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e")

ADRIAN198 = dict(pel="#f6c39a", pelo="calvo", cor_pelo="#4a2c1a", roupa="#ef4444", pantalon="#334155", zapatos="#3f2b1e")
ALTA198 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#4a2c1a", roupa="#facc15", pantalon="#334155", zapatos="#3f2b1e")
SENORA198 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#64748b", roupa="#f97316", chaleco="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
PAPA198 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#93c5fd", raias="#eff6ff", pantalon="#93c5fd", zapatos="#92400e")
MAMA198 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#334155", zapatos="#3f2b1e")
CARTEIRO198 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", gorro="#facc15", roupa="#1d4ed8", pantalon="#1e3a8a", zapatos="#0f172a")

OLAIA199 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#1f1a1a", lazo="#ef4444", roupa="#facc15", vestido=True, zapatos="#3f2b1e")
MESTRA199 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#4a2c1a", roupa="#10b981", falda="#334155", zapatos="#3f2b1e")
MAMA199 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#334155", zapatos="#3f2b1e")
PAPA199 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")

ANTIA200 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#e8bd55", roupa="#f472b6", pantalon="#334155", zapatos="#3f2b1e")
BRAIS200 = dict(pel="#d99f72", pelo="curto", cor_pelo="#2c211b", gorro="#1d4ed8", roupa="#22c55e", pantalon="#334155", zapatos="#3f2b1e")
MAMA200 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#5c3824", roupa="#a855f7", pantalon="#334155", zapatos="#3f2b1e")
PAPA200 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#5c3824", roupa="#38bdf8", raias=BRANCO, pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def coxin(cx, cy, rx=9, ry=6, cor="#a855f7"):
    return [elipse(cx, cy, rx, ry, f=cor, s=LIÑA, sw=1.0), elipse(cx, cy, rx * .35, ry * .35, f="#e9d5ff")]


def birrete(cx, cy, e=1.0):
    return [poli([(cx - 10 * e, cy - 8 * e), (cx, cy - 13 * e), (cx + 10 * e, cy - 8 * e), (cx, cy - 3 * e)], f="#1e293b", s=LIÑA, sw=.9),
            rrect(cx - 5 * e, cy - 7 * e, 10 * e, 4 * e, .6, f="#0f172a"),
            ruta(f"M{cx + 9 * e} {cy - 8 * e} L{cx + 9 * e} {cy - 2 * e}", s="#facc15", sw=1.2)]


def maleta_v(x, y, w=16, h=20):
    return [rrect(x, y, w, h, 2, f="#ef4444", s=LIÑA, sw=1.2),
            ruta(f"M{x + w / 2} {y} L{x + w / 2} {y - 8} M{x + w / 2 - 4} {y - 8} L{x + w / 2 + 4} {y - 8}", s="#1f2937", sw=1.6),
            elipse(x + 3, y + h + 1, 2.2, 2.2, f="#1f2937"), elipse(x + w - 3, y + h + 1, 2.2, 2.2, f="#1f2937")]


def mapa_viaxe(x, y, w=68, h=42, puntos=(), lia=False):
    f = [rrect(x, y, w, h, 1.8, f="#fef3c7", s=LIÑA, sw=1.3),
         poli([(x + 6, y + 36), (x + 22, y + 18), (x + 38, y + 30), (x + 56, y + 12), (x + 64, y + 36)], f="#bbf7d0", s="#16a34a", sw=.8),
         rrect(x + 2, y + 2, 18, 38, 0, f="#bae6fd"),
         rrect(x + 12, y + 16, 4, 12, .5, f=BRANCO, s=LIÑA, sw=.7),
         poli([(x + 11, y + 16), (x + 17, y + 16), (x + 14, y + 11)], f="#ef4444")]
    if lia and len(puntos) >= 2:
        d = f"M{puntos[0][0]} {puntos[0][1]} " + " ".join(f"L{px} {py}" for px, py in puntos[1:])
        f.append(ruta(d, s="#ef4444", sw=1.6))
    for px, py in puntos:
        f.append(elipse(px, py, 3.2, 3.2, f="#ef4444", s=BRANCO, sw=.9))
    return f


def postal_m(x, y, w=24, h=16, tipo="faro"):
    f = [rrect(x, y, w, h, 1.2, f=BRANCO, s=LIÑA, sw=1.1)]
    if tipo == "faro":
        f += [rrect(x + 2, y + 2, w - 4, h - 4, .5, f="#bae6fd"), rrect(x + 5, y + 5, 4, 9, .4, f=BRANCO, s=LIÑA, sw=.6),
              poli([(x + 4, y + 5), (x + 10, y + 5), (x + 7, y + 2)], f="#ef4444"), elipse(x + 16, y + 10, 4, 3, f=BRANCO, s=LIÑA, sw=.6)]
    elif tipo == "montana":
        f += [poli([(x + 2, y + 13), (x + 9, y + 4), (x + 16, y + 13)], f="#22c55e"), poli([(x + 9, y + 13), (x + 16, y + 5), (x + 22, y + 13)], f="#16a34a"),
              elipse(x + 18, y + 11, 3, 2.5, f="#facc15", s=LIÑA, sw=.5)]
    else:
        f += [rrect(x + 3, y + 3, 7, 7, .5, f="#bae6fd", s=LIÑA, sw=.6), elipse(x + 14, y + 9, 3.5, 3, f="#475569"),
              poli([(x + 18, y + 12), (x + 21, y + 6), (x + 23, y + 12)], f="#f9a8d4")]
    return f


def croqueta(cx, cy, e=1.0):
    return [elipse(cx, cy, 5.5 * e, 3.5 * e, f="#d97706", s="#92400e", sw=1.0),
            elipse(cx - 1.5 * e, cy - .8 * e, 1.8 * e, 1 * e, f="#fde68a")]


def cartel_tarefas(x, y, w=68, h=40, coxin_extra=False, lua=False, pap=False):
    f = [rrect(x, y, w, h, 1.8, f=BRANCO, s=LIÑA, sw=1.3)]
    if lua:
        f += [elipse(x + w / 2, y + 10, 5.5, 4.5, f="#475569"),
              poli([(x + w / 2 - 5, y + 7), (x + w / 2 - 3, y + 2), (x + w / 2 - 1, y + 7)], f="#475569"),
              poli([(x + w / 2 + 5, y + 7), (x + w / 2 + 3, y + 2), (x + w / 2 + 1, y + 7)], f="#475569")]
        for i in range(3):
            f += coxin(x + 14 + i * 20, y + 26, 7.5, 5, "#a855f7")
        return f
    if pap:
        for i, c in enumerate(["#38bdf8", "#facc15", "#22c55e"]):
            f.append(elipse(x + 12 + i * 11, y + 10, 3.2, 3.2, f=c, s=LIÑA, sw=.6))
        f += coxin(x + w / 2, y + 26, 22, 10, "#a855f7")
        return f
    # regadera, peixe, prato, xoguete, tartaruga
    icons = [(x + 10, "#38bdf8"), (x + 22, "#f97316"), (x + 34, "#e2e8f0"), (x + 46, "#ef4444"), (x + 58, "#16a34a")]
    for ix, c in icons:
        f.append(elipse(ix, y + 12, 4, 3.5, f=c, s=LIÑA, sw=.7))
    if coxin_extra:
        f += coxin(x + 34, y + 29, 13, 6.5, "#a855f7")
    return f


# ============================================================ 196 · O cartel de Amaro
def conto_196_s4_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(22, 66, 16, 14, 1, f="#b45309", s=LIÑA, sw=1.0), elipse(30, 62, 7, 5, f="#22c55e"),
          rrect(118, 60, 26, 18, 2, f="#bae6fd", s="#0284c7", sw=1.2), elipse(131, 69, 4, 2.5, f="#f97316"),
          elipse(46, 86, 5, 5, f="#ef4444", s=LIÑA, sw=.8), rrect(108, 86, 10, 6, 1, f="#16a34a", s=LIÑA, sw=.8)]
    f += cr5(AMARO196, 78, 95, 62, boca="sorriso", man_e=(60, 56), man_d=(96, 56))
    f += [rrect(48, 50, 12, 9, 2, f="#22c55e", s=LIÑA, sw=.9), rrect(96, 50, 8, 11, 1, f="#facc15", s=LIÑA, sw=.9)]
    return f


def conto_196_s4_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [elipse(84, 88, 34, 7, f="#e879f9", s="#a21caf", sw=1.0), elipse(84, 88, 18, 4, f="#38bdf8")]
    f += [rrect(62, 68, 16, 14, 1, f="#b45309", s=LIÑA, sw=1.0), elipse(70, 64, 7, 5, f="#22c55e")]
    f += cr5(AMARO196, 42, 95, 62, boca="o", man_d=(58, 56))
    f += [rrect(58, 50, 12, 9, 2, f="#22c55e", s=LIÑA, sw=.9), ruta("M70 58 Q76 70 80 86", s="#38bdf8", sw=2.4)]
    f += lua_pano(124, 95, 24, pose="de_pe", espello=True)
    return f


def conto_196_s4_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cartel_tarefas(46, 22, 68, 40)
    f += cr5(AMARO196, 30, 95, 62, boca="sorriso", man_d=(46, 50))
    f += adulta(PAPA196, 130, 95, 86, boca="sorriso")
    return f


def conto_196_s4_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cartel_tarefas(52, 20, 68, 40)
    f += cr5(AMARO196, 36, 95, 62, boca="o", man_d=(52, 40))
    f += coxin(124, 88, 13, 7, "#a855f7")
    return f


def conto_196_s4_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cartel_tarefas(46, 20, 68, 40, coxin_extra=True)
    f += cr5(AMARO196, 30, 95, 62, boca="sorriso", man_d=(46, 50))
    f += adulta(PAPA196, 132, 95, 86, boca="sorriso")
    return f


def conto_196_s4_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(24, 68, 56, 22, 8, f="#a855f7", s=LIÑA, sw=1.3),
          rrect(36, 62, 34, 12, 4, f="#2563eb", s=LIÑA, sw=1.1),
          elipse(30, 64, 7.5, 7, f="#f6c39a", s=LIÑA, sw=1.1),
          elipse(118, 60, 10, 10, f="#fde047", s=LIÑA, sw=1.0), rrect(114, 70, 8, 12, 1, f="#64748b"),
          rrect(134, 64, 18, 14, 1.5, f="#bae6fd", s="#0284c7", sw=1.0), elipse(143, 71, 3.2, 2, f="#f97316")]
    return f


def conto_196_s4_7():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cartel_tarefas(46, 20, 68, 40, lua=True)
    f += lua_pano(32, 95, 24, pose="sentada", espello=False)
    f += adulta(PAPA196, 130, 95, 86, boca="o")
    return f


def conto_196_s4_8():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cartel_tarefas(42, 48, 72, 42, pap=True)
    f += adulta(PAPA196, 78, 92, 66, boca="o", ollos="pechados", inclina=14)
    f += lua_pano(130, 92, 24, pose="durmida", espello=True)
    f += cr5(AMARO196, 24, 95, 58, boca="sorriso")
    return f


# ============================================================ 197 · O álbum de Sabela
def foto_s(x, y, w=20, h=24, tipo="x"):
    f = [rrect(x, y, w, h, 1.2, f=BRANCO, s=LIÑA, sw=1.1), rrect(x + 2, y + 2, w - 4, h - 6, .5, f="#bae6fd")]
    if tipo == "xelado":
        f += [poli([(x + w / 2 - 4, y + 11), (x + w / 2 + 4, y + 11), (x + w / 2, y + 18)], f="#f59e0b"), elipse(x + w / 2, y + 9, 4.5, 4.5, f="#f472b6")]
    elif tipo == "mochila":
        f += [rrect(x + 4, y + 7, 12, 11, 2, f="#ef4444", s=LIÑA, sw=.7), elipse(x + w / 2, y + 7, 3.5, 3.5, f="#f6c39a")]
    elif tipo == "pano":
        f += [elipse(x + 12, y + 10, 4, 4, f="#efba90"), rrect(x + 8, y + 11, 8, 6, 1, f=BRANCO, s=LIÑA, sw=.6)]
    return f


def conto_197_s1_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(80, 95, 92, 22)
    for fx in [42, 62, 82, 102]:
        f += foto_s(fx, 62, 14, 16)
    f += cr5(SABELA197, 80, 95, 62, boca="recta", man_e=(60, 52), man_d=(100, 52))
    f += foto_s(46, 36, 14, 18) + foto_s(100, 36, 14, 18) + estrela(114, 34, 3.5, "#facc15")
    return f


def conto_197_s1_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += foto_s(62, 24, 36, 42, "xelado")
    f += cr5(SABELA197, 34, 95, 62, boca="recta", man_e=(22, 52), man_d=(46, 52))
    f += adulta(MESTRA197, 128, 95, 86, boca="sorriso")
    return f


def conto_197_s1_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    for fx in [28, 52, 76, 100]:
        f += foto_s(fx, 80, 18, 12)
    f += cr5(SABELA197, 74, 88, 60, boca="sorriso")
    f += adulta(AVOA197, 126, 95, 82, boca="sorriso")
    f += lua_pano(18, 94, 22, pose="de_pe", espello=False)
    return f


def conto_197_s1_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(112, 22, 30, 10, 1, f="#92400e", s=LIÑA, sw=1.1)]
    for hx in [118, 127, 136]:
        f.append(elipse(hx, 32, 2, 2, f="#64748b"))
    f += foto_s(94, 48, 22, 26)
    f += cr5(SABELA197, 52, 95, 62, boca="aberta")
    return f


def conto_197_s1_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += foto_s(54, 24, 34, 42, "mochila")
    f += cr5(SABELA197, 114, 95, 62, boca="sorriso", man_e=(92, 48))
    return f


def conto_197_s1_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(24, 24, 112, 54, 2, f=BRANCO, s=LIÑA, sw=1.4), ruta("M80 24 L80 78", s="#94a3b8", sw=1.2)]
    f += foto_s(34, 34, 26, 32, "mochila") + foto_s(100, 34, 26, 32)
    f += [ruta("M62 50 L96 50 M90 44 L96 50 L90 56", s="#ef4444", sw=2.4)]
    return f


def conto_197_s1_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += foto_s(26, 26, 40, 44, "pano")
    f += adulta(PAPA197, 112, 95, 86, boca="o", ba=((98, 52), (108, 36)), bd=((126, 52), (116, 36)))
    return f


def conto_197_s1_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += foto_s(22, 22, 28, 32, "pano") + foto_s(56, 22, 28, 32, "pano")
    f += adulta(PAPA197, 118, 95, 86, boca="triste", ba=((104, 52), (114, 38)))
    f += [rrect(110, 38, 12, 10, 1.5, f=BRANCO, s=LIÑA, sw=.8)]
    f += cr5(SABELA197, 94, 95, 58, boca="sorriso")
    return f


# ============================================================ 198 · O timbre de Adrián
def conto_198_s2_1():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    f += [elipse(80, 16, 6, 6, f="#facc15", s=LIÑA, sw=1.1)] + liñas("M68 16 L62 12 M92 16 L98 12", "#ef4444", 1.5)
    f += cr5(ADRIAN198, 80, 95, 62, boca="o") + [rrect(84, 72, 7, 9, 1, f="#38bdf8", s=LIÑA, sw=.8)]
    f += cr5(ALTA198, 28, 92, 64, boca="aberta")
    f += cr5(dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#22c55e", pantalon="#334155", zapatos="#3f2b1e"), 132, 92, 58, boca="aberta")
    return f


def conto_198_s2_2():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b") + [rrect(22, 68, 72, 18, 2, f="#92400e", s=LIÑA, sw=1.2)]
    f += cr5_s(ADRIAN198, 58, 90, 60, boca="o", man_d=(72, 54))
    f += [rrect(68, 50, 14, 8, 3, f="#fde68a", s=LIÑA, sw=.9), elipse(81, 54, 3, 3, f="#f472b6")]
    f += adulta(SENORA198, 126, 95, 84, boca="recta", ba=((112, 54), (100, 48)))
    return f


def conto_198_s2_3():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    f += cr5(ALTA198, 118, 95, 66, boca="sorriso")
    f += cr5(dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e"), 92, 95, 58, boca="sorriso")
    f += cr5(dict(pel="#f6c39a", pelo="coletas", cor_pelo="#e8bd55", roupa="#f472b6", pantalon="#334155", zapatos="#3f2b1e"), 68, 95, 56, boca="sorriso")
    f += cr5(ADRIAN198, 28, 95, 60, boca="o")
    return f


def conto_198_s2_4():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    f += [elipse(132, 22, 7, 7, f="#facc15", s=LIÑA, sw=1.1)]
    f += cr5(dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e"), 108, 95, 58)
    f += cr5(ALTA198, 76, 95, 66, boca="sorriso", mira=(-1, 0))
    f += cr5(ADRIAN198, 42, 95, 60, boca="sorriso")
    return f


def conto_198_s2_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(24, 52, 46, 18, 3, f=BRANCO, s=LIÑA, sw=1.3), ruta("M47 52 L47 42 L53 42", s="#94a3b8", sw=2.6)]
    f += [elipse(118, 56, 7, 6, f="#facc15", s=LIÑA, sw=1.1)] + mesa(118, 95, 36, 22)
    f += cr5(dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e"), 46, 95, 58, man_d=(46, 48))
    f += cr5(ADRIAN198, 86, 95, 60, boca="o", man_e=(76, 54), man_d=(96, 54))
    return f


def conto_198_s2_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(78, 95, 76, 22)
    f += [elipse(84, 68, 12, 4, f=BRANCO, s=LIÑA, sw=1.0), rrect(54, 62, 18, 9, 2, f="#38bdf8", s=LIÑA, sw=1.0)]
    f += cr5_s(ADRIAN198, 72, 86, 58, boca="sorriso")
    f += adulta(SENORA198, 130, 95, 84, boca="sorriso")
    return f


def conto_198_s2_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(16, 42, 34, 24, 2, f="#e2e8f0", s=LIÑA, sw=1.3), rrect(20, 46, 20, 14, 1, f="#fef08a")]
    f += liñas("M48 36 L54 30 M52 44 L60 42", "#ef4444", 1.4)
    f += adulta(PAPA198, 74, 95, 86, boca="recta")
    f += cr5(ADRIAN198, 108, 95, 60, boca="aberta")
    f += adulta(MAMA198, 138, 95, 82, boca="sorriso")
    return f


def conto_198_s2_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(12, 44, 28, 20, 2, f="#e2e8f0", s=LIÑA, sw=1.2)]
    f += adulta(PAPA198, 52, 95, 84, boca="sorriso")
    f += adulta(MAMA198, 82, 95, 82, boca="sorriso")
    f += cr5(ADRIAN198, 108, 95, 58, boca="sorriso")
    f += adulta(CARTEIRO198, 136, 95, 84, boca="sorriso", ba=((122, 56), (118, 58)))
    f += [rrect(116, 52, 16, 14, 1, f="#d97706", s=LIÑA, sw=1.0)]
    return f


# ============================================================ 199 · O discurso de Olaia
def conto_199_s3_1():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(110, 18, 30, 52, 3, f="#e0f2fe", s="#92400e", sw=2.4)]
    for cx, cy, cor in [(24, 22, "#ef4444"), (42, 16, "#22c55e"), (62, 20, "#f97316"), (84, 16, "#3b82f6"), (30, 40, "#a855f7"), (52, 36, "#facc15")]:
        f.append(elipse(cx, cy, 5, 4.5, f=cor, s=LIÑA, sw=.7))
    f += cr5(OLAIA199, 80, 95, 62, boca="aberta")
    return f


def conto_199_s3_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + [rrect(36, 76, 88, 18, 1, f="#b45309", s=LIÑA, sw=1.3)]
    f += cr5(OLAIA199, 80, 78, 60, boca="o", ollos="grandes", man_e=(70, 26), man_d=(90, 26))
    for cx in [22, 46, 114, 138]:
        f.append(elipse(cx, 94, 7, 5, f="#60a5fa", s=LIÑA, sw=.8))
    return f


def conto_199_s3_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(dict(pel="#f6c39a", pelo="curto", cor_pelo="#5c3824", roupa="#38bdf8", pantalon="#334155", zapatos="#3f2b1e"), 36, 95, 58, boca="aberta", man_e=(26, 36), man_d=(46, 36))
    f += cr5(OLAIA199, 80, 95, 62, boca="recta", man_e=(70, 36), man_d=(90, 36))
    f += cr5(dict(pel="#f6c39a", pelo="coletas", cor_pelo="#e8bd55", roupa="#f472b6", pantalon="#334155", zapatos="#3f2b1e"), 124, 95, 58, boca="aberta", man_e=(114, 36), man_d=(134, 36))
    f += lua_pano(146, 95, 22, pose="de_pe", espello=True)
    return f


def conto_199_s3_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += [rrect(32, 60, 26, 26, 1.5, f=BRANCO, s=LIÑA, sw=1.2), elipse(45, 73, 6, 5, f="#ef4444"),
          rrect(68, 60, 26, 26, 1.5, f=BRANCO, s=LIÑA, sw=1.2), elipse(80, 76, 4, 3, f="#3b82f6"), ruta("M84 76 L84 66 L90 68", s="#3b82f6", sw=1.8),
          rrect(104, 60, 26, 26, 1.5, f=BRANCO, s=LIÑA, sw=1.2), elipse(113, 73, 4.5, 4.5, f="#f472b6"), elipse(121, 73, 4.5, 4.5, f="#facc15")]
    f += cr5(OLAIA199, 26, 95, 58, boca="sorriso", man_d=(42, 64))
    return f


def conto_199_s3_5():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + [rrect(28, 72, 104, 22, 1, f="#b45309", s=LIÑA, sw=1.3)]
    f += cr5(OLAIA199, 80, 74, 58, boca="sorriso", man_d=(92, 62))
    cx, cy, e = cabeza_de(80, 74, 58)
    f += birrete(cx, cy, 1.0)
    for px in [56, 76, 96]:
        f.append(rrect(px, 68, 14, 10, .8, f=BRANCO, s=LIÑA, sw=.8))
    return f


def conto_199_s3_6():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    for bx, by in [(34, 22), (76, 18), (118, 24)]:
        f += birrete(bx, by, .95)
    f += cr5(OLAIA199, 58, 95, 62, boca="aberta", man_d=(74, 52))
    f += [rrect(68, 46, 28, 20, 1.2, f="#fef3c7", s=LIÑA, sw=1.1), elipse(88, 60, 2, 2, f="#ef4444"), elipse(92, 60, 2, 2, f="#3b82f6"), elipse(84, 60, 2, 2, f="#f472b6")]
    f += adulta(MESTRA199, 126, 95, 84, boca="aberta")
    return f


def conto_199_s3_7():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(80, 95, 92, 22)
    f += adulta(PAPA199, 54, 95, 86, boca="o", bd=((68, 52), (74, 46)))
    f += [rrect(72, 42, 7, 10, 1, f="#e0f2fe", s=LIÑA, sw=.9)]
    f += cr5(OLAIA199, 114, 95, 62, boca="sorriso", man_e=(94, 54))
    for ox in [88, 92, 96]:
        f.append(rrect(ox, 48, 12, 15, .8, f=BRANCO, s=LIÑA, sw=.8))
    return f


def conto_199_s3_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(80, 95, 96, 22)
    for ox in [46, 72, 98]:
        f += [rrect(ox, 50, 20, 20, 1, f=BRANCO, s=LIÑA, sw=1.0)] + croqueta(ox + 10, 60, 1.1)
    f += adulta(PAPA199, 28, 95, 84, boca="aberta", bd=((42, 54), (48, 56)))
    f += cr5(OLAIA199, 134, 95, 58, boca="aberta")
    f += adulta(MAMA199, 116, 95, 80, boca="aberta")
    return f


# ============================================================ 200 · O mapa de Antía e Brais
def conto_200_s4_1():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b") + [rrect(14, 18, 42, 56, 1, f="#fde68a", s=LIÑA, sw=1.4)]
    f += cr5_s(ANTIA200, 44, 88, 58, boca="triste")
    f += cr5(BRAIS200, 112, 94, 62, boca="sorriso", man_d=(126, 62)) + maleta_v(122, 70, 16, 22)
    return f


def conto_200_s4_2():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5_s(ANTIA200, 42, 92, 58, boca="triste")
    f += adulta(MAMA200, 114, 95, 84, boca="sorriso", ba=((98, 54), (86, 52)), bd=((128, 54), (132, 52)))
    f += mapa_viaxe(66, 30, 56, 36)
    f += lua_pano(22, 94, 22, pose="sentada", espello=False)
    return f


def conto_200_s4_3():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(84, 95, 92, 22)
    f += mapa_viaxe(56, 28, 66, 42, [(70, 50)])
    f += postal_m(26, 38, 26, 18, "faro")
    f += cr5(ANTIA200, 40, 95, 62, boca="aberta", man_d=(68, 48))
    return f


def conto_200_s4_4():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68) + mesa(84, 95, 92, 22)
    f += mapa_viaxe(56, 28, 68, 42, [(70, 50), (102, 38)], lia=True)
    f += postal_m(116, 52, 26, 18, "montana")
    f += cr5(ANTIA200, 36, 95, 62, boca="sorriso")
    return f


def conto_200_s4_5():
    f = fondo("#bae6fd") + chao(74, "#cbd5e1", "#64748b")
    f += [rrect(104, 28, 24, 62, 4, f="#facc15", s=LIÑA, sw=1.4), rrect(108, 42, 16, 4, .5, f="#1f2937")]
    f += postal_m(68, 36, 28, 20, "lua")
    f += cr5(ANTIA200, 48, 94, 62, boca="aberta", man_d=(66, 46))
    return f


def conto_200_s4_6():
    f = fondo("#bae6fd") + chao(74, "#4ade80", "#16a34a")
    f += [rrect(18, 24, 10, 52, 1, f="#78350f"), elipse(23, 18, 24, 16, f="#22c55e")]
    f += mapa_viaxe(48, 46, 72, 42, [(62, 68), (82, 56), (104, 64)], lia=True)
    f += cr5_s(ANTIA200, 36, 92, 58, boca="sorriso")
    f += postal_m(126, 62, 22, 15, "faro") + postal_m(126, 80, 22, 15, "montana")
    return f


def conto_200_s4_7():
    f = cuarto("#fef9c3", "#d6b084", "#9a734c", y=68)
    f += cr5(BRAIS200, 56, 95, 62, boca="sorriso", man_d=(74, 52)) + maleta_v(26, 70, 16, 22)
    f += postal_m(72, 42, 26, 18, "lua")
    f += cr5(ANTIA200, 118, 95, 62, boca="o", ollos="grandes")
    return f


def conto_200_s4_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    f += [rrect(18, 16, 44, 78, 2, f=BRANCO, s=LIÑA, sw=1.4), ruta("M18 46 L62 46", s="#94a3b8", sw=1.3)]
    f += postal_m(26, 24, 24, 16, "faro") + [elipse(38, 24, 2.2, 2.2, f="#ef4444")]
    f += adulta(PAPA200, 80, 95, 86, boca="aberta", ba=((66, 52), (48, 34)))
    f += lua_pano(114, 95, 24, pose="de_pe", espello=True)
    f += [rrect(112, 82, 10, 8, 1, f="#b45309", s=LIÑA, sw=.9)]
    f += cr5(ANTIA200, 134, 95, 58, boca="aberta")
    f += cr5(BRAIS200, 150, 95, 58, boca="aberta")
    return f


ESCENAS = {
    "conto_196_s4_1": (conto_196_s4_1, "Todo"),
    "conto_196_s4_2": (conto_196_s4_2, "O bocexo"),
    "conto_196_s4_3": (conto_196_s4_3, "O cartel"),
    "conto_196_s4_4": (conto_196_s4_4, "Baleiro"),
    "conto_196_s4_5": (conto_196_s4_5, "O coxín"),
    "conto_196_s4_6": (conto_196_s4_6, "A lampariña"),
    "conto_196_s4_7": (conto_196_s4_7, "Lúa"),
    "conto_196_s4_8": (conto_196_s4_8, "Cada un"),
    "conto_197_s1_1": (conto_197_s1_1, "A foto"),
    "conto_197_s1_2": (conto_197_s1_2, "A máis grande"),
    "conto_197_s1_3": (conto_197_s1_3, "En fila"),
    "conto_197_s1_4": (conto_197_s1_4, "Atrás"),
    "conto_197_s1_5": (conto_197_s1_5, "O primeiro día"),
    "conto_197_s1_6": (conto_197_s1_6, "A elixida"),
    "conto_197_s1_7": (conto_197_s1_7, "O pai"),
    "conto_197_s1_8": (conto_197_s1_8, "Dous argueiros"),
    "conto_198_s2_1": (conto_198_s2_1, "Escola nova"),
    "conto_198_s2_2": (conto_198_s2_2, "Merenda"),
    "conto_198_s2_3": (conto_198_s2_3, "Mirar"),
    "conto_198_s2_4": (conto_198_s2_4, "Ponse en fila"),
    "conto_198_s2_5": (conto_198_s2_5, "A outra campaíña"),
    "conto_198_s2_6": (conto_198_s2_6, "Preparado"),
    "conto_198_s2_7": (conto_198_s2_7, "O timbre da casa"),
    "conto_198_s2_8": (conto_198_s2_8, "A fila"),
    "conto_199_s3_1": (conto_199_s3_1, "O discurso"),
    "conto_199_s3_2": (conto_199_s3_2, "En branco"),
    "conto_199_s3_3": (conto_199_s3_3, "Cantar"),
    "conto_199_s3_4": (conto_199_s3_4, "Tres"),
    "conto_199_s3_5": (conto_199_s3_5, "A “Graduation”"),
    "conto_199_s3_6": (conto_199_s3_6, "O “Diploma”"),
    "conto_199_s3_7": (conto_199_s3_7, "O pai"),
    "conto_199_s3_8": (conto_199_s3_8, "Croquetas"),
    "conto_200_s4_1": (conto_200_s4_1, "O verán"),
    "conto_200_s4_2": (conto_200_s4_2, "A porta"),
    "conto_200_s4_3": (conto_200_s4_3, "A postal"),
    "conto_200_s4_4": (conto_200_s4_4, "Segunda postal"),
    "conto_200_s4_5": (conto_200_s4_5, "Escribir"),
    "conto_200_s4_6": (conto_200_s4_6, "Lendo"),
    "conto_200_s4_7": (conto_200_s4_7, "A volta"),
    "conto_200_s4_8": (conto_200_s4_8, "O pai"),
}
