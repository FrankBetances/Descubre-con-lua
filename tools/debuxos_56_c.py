#!/usr/bin/env python3
"""Láminas dos contos 171 a 175 (de 5 a 6 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_23_a import bigote
from debuxos_23_c import armazon_lentes
from debuxos_45_a import lua_pano, MESTRA121, XURXO, BRAIS
from debuxos_56_a import cr5, cr5_s
from debuxos_56_b import castana

# ------------------------------------------------------------ personaxes
XOANA171 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6e4426", roupa=BRANCO, abrigo=True, pantalon="#3c5a80", zapatos="#3f2b1e")
PAPA171 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#4a2c1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")
ANTON172 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#6e4426", roupa="#f5c443", pantalon="#3c5a80", zapatos="#3f2b1e")
AVOA172 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", roupa="#60a5fa", falda="#4b5563", zapatos="#3f2b1e", gorro="#2f6fc4")
AVO172 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#8c5b34", pantalon="#4b5563", zapatos="#3f2b1e", gorro="#3f9a5e")
PAPA172 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#4b9c5c", pantalon="#334155", zapatos="#3f2b1e")
CARME173 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#1f1a1a", lazo="#ffd23f", roupa="#3b82f6", vestido=True, zapatos="#3f2b1e")
PAPA173 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#94a3b8", pantalon="#334155", zapatos="#3f2b1e")
CIBRAN174 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#e2574c", pantalon="#334155", zapatos="#3f2b1e")
AVO174 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#e2e8f0", roupa="#4b9c5c", pantalon="#4b5563", zapatos="#3f2b1e")
PAPA174 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")
LEDICIA = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#6e4426", roupa="#3b82f6", pantalon="#3b82f6", zapatos="#f6c39a")
LOIS175 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#c2531f", roupa="#4b9c5c", pantalon="#334155", zapatos="#3f2b1e")
MAMA175 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#334155", zapatos="#3f2b1e")
PAPA175 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#f5c443", pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def maza_r(x, y, r=3.6, cor="#dc2626"):
    return [elipse(x, y, r, r * .92, f=cor, s=LIÑA, sw=.8), ruta(f"M{x} {y-r} L{x+1} {y-r-2.5}", s="#713f12", sw=1.0)]


def globo_terra(x, y, r=16, sol_esq=True):
    f = [rrect(x - 8, y + r + 1, 16, 4, 1, f="#7a4c21", s=LIÑA, sw=1.1),
         rrect(x - 2, y + r - 2, 4, 4, .5, f="#7a4c21"),
         elipse(x, y, r, r, f="#3b82f6", s=LIÑA, sw=1.4),
         elipse(x - 4, y - 3, 6, 5, f="#4ade80"), elipse(x + 6, y + 4, 5, 4, f="#4ade80")]
    if sol_esq:
        f.append(elipse(x + r * .4, y, r * .52, r * .95, f="#1e293b66"))
    return f


def cadea_anelas(x, y0, n=12, paso=4.6):
    cores = ("#e2574c", "#f5c443", "#3b82f6", "#4ade80", "#a855f7")
    f = []
    for i in range(n):
        f.append(elipse(x, y0 + i * paso, 4.2, 2.8, f=None, s=cores[i % 5], sw=2.1))
    return f


# ============================================================ 171 · As castañas de Xoana
def conto_171_s3_1():
    f = fondo("#fde68a") + chao(66, "#b89b5e", "#8c703c")
    f += cr5(XOANA171, 56, 94, 60, man_e=(40, 66), man_d=(72, 66), boca="sorriso")
    f += castana(38, 66, 3.8) + castana(74, 66, 3.8)
    f += cr5(XURXO, 118, 94, 60, boca="o", ollos="grandes")
    return f


def conto_171_s3_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr5(XOANA171, 44, 95, 60, man_e=(28, 62), man_d=(60, 62), boca="sorriso")
    f += castana(26, 62, 2.4) + castana(64, 60, 6.2)
    f += cr5(XURXO, 94, 95, 58, man_e=(78, 62), man_d=(110, 62), boca="o")
    f += adulta(MESTRA121, 134, 95, 80, ((122, 58), (120, 68)), ((146, 58), (148, 68)), boca="recta")
    cx, cy, e = cabeza_de(134, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_171_s3_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(72, 58, 28, 16, 3, f="#d4a35a", s=LIÑA, sw=1.2)] + castana(80, 58, 2.8) + castana(88, 58, 2.8)
    f += cr5(XOANA171, 42, 95, 58, man_e=(28, 62), man_d=(56, 62), boca="sorriso", ollos="pechados") + castana(26, 62, 3.4) + castana(58, 62, 3.4)
    f += lua_pano(134, 95, 22, ollos="abertos")
    return f


def conto_171_s3_4():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + [rrect(112, 48, 36, 46, 2, f="#94a3b8", s=LIÑA, sw=1.4), rrect(118, 56, 24, 18, 1, f="#1f2937")]
    f += adulta(MESTRA121, 86, 95, 80, ((74, 58), (72, 66)), ((98, 58), (100, 66)), boca="sorriso")
    cx, cy, e = cabeza_de(86, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += castana(68, 68, 4.4) + castana(80, 68, 4.4)
    f += cr5_s(XOANA171, 38, 95, 56, man_e=(30, 80), man_d=(46, 80), boca="sorriso")
    return f


def conto_171_s3_5():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + [rrect(108, 46, 38, 48, 2, f="#94a3b8", s=LIÑA, sw=1.4), rrect(114, 54, 26, 20, 1, f="#f59e0b")]
    f += cr5(XURXO, 80, 95, 58, man_d=(80, 72), boca="sorriso", ollos="pechados")
    f += cr5(XOANA171, 36, 95, 58, man_d=(50, 68), boca="recta") + [rrect(46, 62, 12, 14, 1, f=BRANCO, s=LIÑA, sw=1.0)]
    return f


def conto_171_s3_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22)
    f += [elipse(80, 70, 22, 5, f=BRANCO, s=LIÑA, sw=1.1)] + castana(68, 66, 5.5) + castana(92, 66, 5.5)
    f += liñas("M66 56 Q69 50 66 44 M72 56 Q75 50 72 44", "#94a3b8", 1.5)
    f += cr5(XOANA171, 36, 95, 58, man_d=(62, 62), boca="o")
    f += adulta(MESTRA121, 128, 95, 80, ((116, 58), (114, 68)), ((140, 58), (142, 68)), boca="sorriso")
    cx, cy, e = cabeza_de(128, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_171_s3_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22)
    f += [elipse(80, 70, 22, 5, f=BRANCO, s=LIÑA, sw=1.1)] + castana(68, 66, 5.5) + castana(92, 66, 5.5)
    f += cr5(XOANA171, 36, 95, 58, man_d=(52, 68), boca="aberta", ollos="risa") + [rrect(46, 62, 12, 14, 1, f=BRANCO, s=LIÑA, sw=1.0)]
    f += cr5(XURXO, 126, 95, 58, boca="o", ollos="grandes")
    return f


def conto_171_s3_8():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + mesa(80, 94, 68, 22)
    # charco de xeado rosa cun pauciño no prato!
    f += [elipse(80, 70, 18, 4.5, f=BRANCO, s=LIÑA, sw=1.1), elipse(80, 69, 13, 3.2, f="#f472b6"), ruta("M74 68 L90 64", s="#d4a35a", sw=2.6)]
    f += adulta(PAPA171, 126, 94, 82, ((114, 58), (112, 68)), ((138, 58), (140, 68)), boca="triste")
    f += cr5(XOANA171, 36, 94, 58, boca="aberta", ollos="risa")
    return f


# ============================================================ 172 · As mazás de Antón
def conto_172_s4_1():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + arbore(80, 72, 54)
    for mx, my, c in [(68, 36, "#dc2626"), (84, 28, "#4ade80"), (94, 42, "#dc2626")]: f += maza_r(mx, my, 3.4, c)
    f += [rrect(26, 78, 28, 16, 2, f="#c8925a", s=LIÑA, sw=1.3)]
    f += cr5(ANTON172, 74, 94, 58, boca="aberta", ollos="risa")
    f += adulta(AVOA172, 134, 94, 78, ((122, 58), (120, 68)), ((146, 58), (148, 68)), boca="sorriso")
    return f


def conto_172_s4_2():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + arbore(80, 72, 54)
    for mx, my in [(62, 62), (96, 68), (58, 92), (102, 92)]: f += maza_r(mx, my, 3.4, "#4ade80")
    f += cr5(ANTON172, 80, 94, 58, man_e=(74, 62), man_d=(86, 62), boca="aberta") + lua_pano(136, 90, 22, pose="salto", ollos="grandes")
    return f


def conto_172_s4_3():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + [rrect(118, 78, 26, 16, 2, f="#c8925a", s=LIÑA, sw=1.2)]
    for mx in (34, 52, 94, 108): f += maza_r(mx, 92, 3.4, "#4ade80")
    f += adulta(AVOA172, 68, 94, 74, ((56, 60), (80, 70)), ((80, 60), (56, 70)), cadeira=(68, 80), boca="sorriso")
    f += cr5(ANTON172, 82, 94, 56, boca="triste")
    return f


def conto_172_s4_4():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + arbore(80, 72, 54)
    f += maza_r(64, 54, 4.4, "#dc2626") + maza_r(92, 46, 4.0, "#4ade80")
    f += cr5(ANTON172, 48, 94, 58, man_d=(64, 54), boca="o", ollos="grandes")
    f += adulta(AVO172, 134, 94, 78, ((122, 58), (120, 68)), ((146, 58), (148, 68)), boca="sorriso")
    return f


def conto_172_s4_5():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + arbore(118, 72, 50)
    f += [rrect(58, 78, 36, 16, 2, f="#c8925a", s=LIÑA, sw=1.3)]
    for i in range(5): f += maza_r(64 + i * 6, 76, 3.0, "#dc2626")
    f += cr5(ANTON172, 40, 94, 58, man_d=(64, 74), boca="sorriso") + lua_pano(104, 94, 20, ollos="abertos")
    f += adulta(AVO172, 136, 94, 78, ((124, 58), (122, 68)), ((148, 58), (150, 68)), boca="sorriso")
    return f


def conto_172_s4_6():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + arbore(96, 72, 52)
    f += [rrect(22, 76, 36, 18, 2, f="#c8925a", s=LIÑA, sw=1.3)]
    for i in range(6): f += maza_r(28 + (i % 3) * 10, 74 - (i // 3) * 6, 3.4, "#dc2626")
    f += maza_r(86, 48, 4.0, "#dc2626") + [elipse(106, 42, 5.2, 3.6, f="#3b82f6"), elipse(110, 39, 2.6, 2.4, f="#3b82f6")]
    f += cr5(ANTON172, 68, 94, 58, man_d=(82, 52), boca="sorriso")
    f += adulta(AVO172, 136, 94, 78, ((124, 56), (118, 44)), ((148, 58), (150, 68)), boca="sorriso")
    return f


def conto_172_s4_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # botella con chorro de zume ata o teito!
    f += [rrect(94, 56, 12, 18, 2, f="#fb923c", s=LIÑA, sw=1.2), ruta("M100 54 Q100 22 100 8", s="#f97316", sw=4.0), elipse(100, 8, 18, 4, f="#f97316")]
    f += adulta(PAPA172, 114, 95, 82, ((102, 58), (100, 68)), ((126, 58), (128, 68)), boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(114, 95, 82)
    f += franxa(cx, cy, e, "#1f1a1a")
    f += cr5(ANTON172, 56, 95, 58, man_d=(92, 68), boca="aberta", ollos="risa")
    return f


def conto_172_s4_8():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + [rrect(36, 88, 22, 6, 2, f="#60a5fa")]
    f += adulta(PAPA172, 102, 95, 82, ((90, 58), (82, 68)), ((114, 58), (122, 68)), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(102, 95, 82)
    f += franxa(cx, cy, e, "#1f1a1a")
    f += [rrect(118, 60, 10, 16, 2, f="#fb923c", s=LIÑA, sw=1.1)]
    f += cr5(ANTON172, 74, 95, 58, man_d=(98, 68), boca="aberta", ollos="risa")
    return f


# ============================================================ 173 · Día e noite
def conto_173_s1_1():
    f = cuarto("#334155", "#64748b", "#1e293b", y=68) + mesa(80, 95, 62, 22)
    f += [rrect(76, 56, 8, 16, 1, f="#475569"), elipse(80, 48, 10, 10, f="#fef08a")]
    f += cr5(CARME173, 40, 95, 58, boca="aberta", ollos="risa") + cr5(BRAIS, 122, 95, 58, boca="o")
    return f


def conto_173_s1_2():
    f = cuarto("#334155", "#64748b", "#1e293b", y=68) + mesa(80, 95, 76, 22)
    f += [elipse(46, 50, 8, 8, f="#fef08a")] + globo_terra(92, 54, 15, False)
    f += [elipse(77, 54, 2.8, 2.8, f="#e2574c"), elipse(107, 54, 2.8, 2.8, f="#f5c443")]
    f += cr5(CARME173, 128, 95, 58, man_e=(106, 54), boca="sorriso")
    return f


def conto_173_s1_3():
    f = cuarto("#0f172a", "#334155", "#020617", y=68) + mesa(80, 95, 76, 22)
    f += [elipse(46, 50, 8, 8, f="#475569")] + globo_terra(92, 54, 15, False)
    f += cr5(CARME173, 128, 95, 56, man_e=(120, 62), boca="o") + cr5(BRAIS, 26, 95, 54, boca="o")
    return f


def conto_173_s1_4():
    f = cuarto("#334155", "#64748b", "#1e293b", y=68) + mesa(80, 95, 76, 22)
    f += [elipse(44, 50, 9, 9, f="#fef08a")] + globo_terra(88, 54, 15, True)
    f += cr5(CARME173, 122, 95, 58, man_e=(102, 54), boca="aberta", ollos="risa") + lua_pano(144, 95, 20, ollos="abertos")
    return f


def conto_173_s1_5():
    f = cuarto("#334155", "#64748b", "#1e293b", y=68) + [elipse(26, 50, 12, 12, f="#fef08a")] + globo_terra(80, 52, 22, True)
    f += [elipse(110, 38, 6.2, 6.2, f="#e2e8f0"), elipse(113, 36, 5.2, 5.2, f="#334155")]
    f += cr5(CARME173, 134, 95, 56, man_e=(108, 48), boca="o", ollos="grandes")
    return f


def conto_173_s1_6():
    f = cuarto("#334155", "#64748b", "#1e293b", y=68) + mesa(80, 95, 76, 22)
    f += [elipse(44, 50, 8, 8, f="#fef08a")] + globo_terra(84, 54, 14, True)
    f += cr5(BRAIS, 26, 95, 54, boca="sorriso") + cr5(CARME173, 110, 95, 54, boca="aberta", ollos="risa")
    f += adulta(MESTRA121, 138, 95, 78, ((126, 58), (124, 68)), ((150, 58), (152, 68)), boca="sorriso")
    cx, cy, e = cabeza_de(138, 95, 78)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_173_s1_7():
    f = cuarto("#1e293b", "#475569", "#0f172a", y=68) + [rrect(112, 18, 34, 30, 2, f="#0f172a", s="#94a3b8", sw=1.4), elipse(129, 32, 7, 7, f="#fef08a")]
    f += adulta(PAPA173, 98, 95, 82, ((86, 58), (84, 68)), ((110, 58), (112, 68)), boca="o", ollos="pechados")
    cx, cy, e = cabeza_de(98, 95, 82)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += cr5(CARME173, 44, 95, 58, boca="sorriso") + globo_terra(58, 70, 9, True)
    return f


def conto_173_s1_8():
    f = cuarto("#334155", "#64748b", "#1e293b", y=68) + [elipse(26, 48, 10, 10, f="#fef08a")]
    f += adulta(PAPA173, 84, 95, 78, ((72, 60), (70, 70)), ((96, 60), (98, 70)), cadeira=(84, 80), mira=(-1, 0), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(84, 95, 78)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += cr5(CARME173, 126, 95, 58, man_e=(100, 66), boca="aberta", ollos="risa")
    return f


# ============================================================ 174 · As sete estrelas
def conto_174_s2_1():
    f = fondo("#0f172a") + chao(68, "#2c553b", "#14532d")
    for sx, sy in [(18, 12), (42, 22), (68, 10), (96, 26), (124, 14), (144, 30), (34, 42), (108, 44)]:
        f += estrela(sx, sy, 3.2, "#fef08a")
    f += cr5(CIBRAN174, 56, 94, 58, boca="o", ollos="grandes")
    f += adulta(AVO174, 114, 94, 80, ((102, 58), (100, 68)), ((126, 58), (128, 68)), boca="sorriso")
    return f


def conto_174_s2_2():
    f = fondo("#1e293b") + [rrect(0, 66, 160, 34, 0, f="#475569"), rrect(0, 64, 160, 4, 1, f="#cbd5e1")]
    # EXACTAMENTE 3 estrelas!
    for sx, sy in [(46, 18), (82, 28), (118, 16)]:
        f += estrela(sx, sy, 4.0, "#fef08a")
    f += cr5(CIBRAN174, 52, 94, 58, boca="o")
    f += adulta(PAPA174, 114, 94, 80, ((102, 58), (100, 68)), ((126, 58), (128, 68)), boca="sorriso")
    return f


def conto_174_s2_3():
    f = fondo("#1e293b") + [rrect(108, 44, 46, 32, 1, f="#7f1d1d", s=LIÑA, sw=1.2)] + chao(68, "#475569", "#1e293b")
    f += [ruta("M54 58 L92 42", s="#e2574c", sw=4.6)]
    f += cr5(CIBRAN174, 44, 94, 58, boca="o") + lua_pano(82, 92, 22, ollos="abertos")
    f += adulta(PAPA174, 126, 94, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), boca="aberta", ollos="risa")
    return f


def conto_174_s2_4():
    f = fondo("#334155") + chao(68, "#475569", "#1e293b")
    f += [elipse(80, 28, 14, 14, f="#fef08a"), rrect(76, 46, 8, 12, 1, f="#cbd5e1")]
    f += cr5(CIBRAN174, 48, 94, 58, man_d=(76, 52), boca="recta")
    f += adulta(PAPA174, 122, 94, 80, ((110, 58), (108, 68)), ((134, 58), (136, 68)), boca="sorriso")
    return f


def conto_174_s2_5():
    f = fondo("#0f172a") + chao(68, "#475569", "#1e293b")
    for sx, sy in [(20, 14), (44, 26), (72, 16), (98, 28), (132, 16), (146, 36)]:
        f += estrela(sx, sy, 3.0, "#fef08a")
    f += estrela(80, 18, 6.2, "#fde047")
    f += cr5(CIBRAN174, 48, 94, 58, man_d=(74, 26), boca="aberta", ollos="risa")
    f += adulta(PAPA174, 122, 94, 80, ((110, 58), (108, 68)), ((134, 58), (136, 68)), boca="o", ollos="grandes")
    return f


def conto_174_s2_6():
    f = fondo("#0f172a") + chao(68, "#475569", "#1e293b")
    # folla coas EXACTAMENTE 7 estrelas en forma de cazo (Carro Maior)!
    pts = [(54, 44), (66, 44), (78, 40), (88, 36), (98, 36), (104, 48), (90, 50)]
    f += [rrect(44, 28, 70, 32, 2, f="#1e293b", s=BRANCO, sw=1.4)]
    for sx, sy in pts: f += estrela(sx, sy, 3.0, "#fde047")
    f += cr5(CIBRAN174, 34, 94, 56, man_d=(46, 56), boca="aberta", ollos="risa")
    f += adulta(PAPA174, 128, 94, 80, ((116, 56), (112, 26)), ((140, 58), (142, 68)), boca="sorriso")
    return f


def conto_174_s2_7():
    f = fondo("#0f172a")
    for sx, sy in [(22, 14), (56, 10), (92, 16), (128, 12), (146, 28)]: f += estrela(sx, sy, 3.4, "#fef08a")
    f += [rrect(26, 38, 108, 62, 2, f="#334155", s=LIÑA, sw=1.4)]
    for wx in (40, 72, 104):
        for wy in (50, 74):
            f.append(rrect(wx, wy, 18, 14, 1, f="#0f172a", s="#64748b", sw=1.0))
    return f


def conto_174_s2_8():
    f = cuarto("#0f172a", "#334155", "#020617", y=68) + [rrect(16, 16, 38, 32, 2, f="#0f172a", s="#64748b", sw=1.4)]
    f += estrela(30, 26, 3.2, "#fef08a") + estrela(44, 36, 3.0, "#fef08a")
    # papá baixo a saba cunha lanterna e dous pés asomando!
    f += [elipse(106, 78, 30, 16, f="#cbd5e1", s=LIÑA, sw=1.4), elipse(106, 78, 10, 8, f="#fef08a88"),
          elipse(138, 86, 5.2, 3.4, f="#efba90"), elipse(144, 80, 5.2, 3.4, f="#efba90")]
    f += cr5(CIBRAN174, 38, 95, 56, boca="aberta", ollos="risa")
    return f


# ============================================================ 175 · A cadea de anelas
def conto_175_s3_1():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += cr5(LEDICIA, 46, 95, 58, boca="aberta", ollos="risa") + [poli([(38, 52), (54, 52), (46, 34)], f="#e2574c", s=LIÑA, sw=1.1)]
    f += adulta(MAMA175, 96, 95, 80, ((84, 58), (82, 68)), ((108, 58), (110, 68)), boca="sorriso")
    f += adulta(PAPA175, 130, 95, 82, ((118, 58), (116, 68)), ((142, 58), (144, 68)), boca="sorriso")
    return f


def conto_175_s3_2():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += adulta(PAPA175, 80, 95, 82, ((64, 56), (58, 42)), ((96, 56), (102, 42)), boca="aberta", ollos="risa")
    f += mh((58, 42), PAPA175["pel"], 3.4) + mh((102, 42), PAPA175["pel"], 3.4)
    f += cr5_s(LEDICIA, 36, 95, 54, boca="o")
    return f


def conto_175_s3_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(108, 18, 36, 76, 1.5, f="#b9773f", s=LIÑA, sw=1.4)]
    # EXACTAMENTE 12 anelas colgando!
    f += cadea_anelas(112, 32, 12, 4.4)
    f += cr5(LEDICIA, 46, 95, 58, boca="sorriso") + lua_pano(104, 92, 22, ollos="abertos")
    return f


def conto_175_s3_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(108, 18, 36, 76, 1.5, f="#b9773f", s=LIÑA, sw=1.4)]
    # EXACTAMENTE 11 anelas + 1 solta con Lúa!
    f += cadea_anelas(112, 32, 11, 4.4)
    f += cr5(LEDICIA, 84, 95, 58, man_d=(110, 74), boca="aberta", ollos="risa")
    f += [elipse(98, 92, 4.2, 2.8, f=None, s="#e2574c", sw=2.1)]
    f += lua_pano(114, 94, 22, ollos="abertos")
    return f


def conto_175_s3_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(108, 18, 36, 76, 1.5, f="#b9773f", s=LIÑA, sw=1.4)] + cadea_anelas(112, 32, 8, 4.4)
    # 3 anelas arrincadas na man de Lois!
    f += cr5(LOIS175, 76, 95, 48, man_e=(62, 68), boca="aberta", ollos="risa")
    f += cadea_anelas(60, 68, 3, 4.4)
    f += cr5(LEDICIA, 36, 95, 58, man_e=(30, 74), man_d=(42, 74), boca="triste")
    return f


def conto_175_s3_6():
    f = cuarto("#1e293b", "#475569", "#0f172a", y=68) + [rrect(104, 18, 38, 76, 1.5, f="#b9773f", s=LIÑA, sw=1.4)]
    # 1 soa anela vermella colgando!
    f += [elipse(110, 56, 4.8, 3.4, f=None, s="#e2574c", sw=2.4)]
    f += cr5_s(LEDICIA, 38, 95, 52, boca="o") + cr5_s(LOIS175, 68, 95, 46, boca="o")
    return f


def conto_175_s3_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 66, 22)
    f += [elipse(26, 20, 6.5, 7.5, f="#e2574c"), elipse(50, 16, 6.5, 7.5, f="#3b82f6"), elipse(132, 18, 6.5, 7.5, f="#f5c443")]
    f += [rrect(68, 64, 24, 6, 1.5, f="#d4a35a", s=LIÑA, sw=1.1)]
    f += cr5(LEDICIA, 36, 84, 54, boca="aberta", ollos="risa", brazos="arriba")
    f += cr5(LOIS175, 68, 86, 48, boca="aberta", ollos="risa", brazos="arriba")
    f += adulta(MAMA175, 126, 95, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), boca="aberta", ollos="risa")
    return f


def conto_175_s3_8():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + cadea_anelas(128, 32, 8, 4.4)
    f += adulta(PAPA175, 108, 95, 82, ((96, 58), (124, 64)), ((120, 58), (122, 68)), boca="o")
    f += cr5(LEDICIA, 48, 95, 58, man_d=(84, 62), boca="recta")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "171_s3": ("Xoana aperta dúas castañas unha en cada man.", "Castaña pequena crúa e grande asada.",
               "Xoana sopesa dúas castañas cos ollos pechados.", "A mestra marca a cruz nas castañas.",
               "Xurxo cheira diante do forno aceso.", "Castaña asada aberta botando vapor.",
               "Dúas castañas abertas no mesmo prato.", "Charco de xeado rosa cun pauciño."),
    "172_s4": ("Horto de mazás coa caixa baleira.", "Antón sacode a árbore e caen mazás verdes.",
               "A avoa agachada abraza a Antón.", "Antón xira unha mazá vermella madura.",
               "Cinco mazás vermellas colocadas na caixa.", "Caixa chea e paxaro na póla.",
               "Zume salpicando ata o teito da cociña.", "Antón abraza a papá manchado de zume."),
    "173_s1": ("Aula en penumbra coa lámpada acesa.", "Globo terráqueo con dúas figuriñas.",
               "Aula escura coa lámpada apagada.", "Carme xira o globo diante da lámpada.",
               "Lúa de papel no lado escuro do globo.", "Brais e Carme xiran o globo coa mestra.",
               "Papá bocexando xunto á lúa na fiestra.", "Papá nunha cadeira xiratoria ante a lámpada."),
    "174_s2": ("Ceo cheo de estrelas na aldea.", "Só tres estrelas no balcón da cidade.",
               "Telescopio apuntando á tella rota.", "Cibrán sinala a lámpada brillante do balcón.",
               "Apagada a lámpada aparecen moitas estrelas.", "Folla coas sete estrelas en forma de cazo.",
               "Veciños mirando o ceo con fiestras apagadas.", "Papá baixo a saba cunha lanterna."),
    "175_s3": ("Ledicia co gorro de festa na cociña.", "Papá abre dez dedos.",
               "Cadea de doce anelas colgando da porta.", "Ledicia quita unha anela e quedan once.",
               "Lois ten tres anelas arrincadas na man.", "Só queda unha anela vermella na porta.",
               "Festa con globos e churros.", "Papá intentando coller unha anela da cadea."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
