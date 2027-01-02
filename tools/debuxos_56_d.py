#!/usr/bin/env python3
"""Láminas dos contos 176, 178, 179 e 180 (de 5 a 6 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_e import sol_grande
from debuxos_45_a import lua_pano
from debuxos_45_f import gaivota_p
from debuxos_56_a import cr5, cr5_s, ROI164

# ------------------------------------------------------------ personaxes
XABIER176 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#1f1a1a", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
RUT176 = dict(pel="#f6c39a", pelo="trenzas", cor_pelo="#4a2c1a", lazo="#d8b4fe", roupa="#a855f7", pantalon="#a855f7", zapatos="#f6c39a")
AVOA_LOLA = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#e2e8f0", roupa="#3f9a5e", falda="#4b5563", zapatos="#3f2b1e")
PAPA176 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#9ca3af", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e", lentes=True)

PAULO178 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6e4426", roupa="#3f9a5e", pantalon="#334155", zapatos="#3f2b1e")
AVO178 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#cbd5e1", roupa="#64748b", pantalon="#334155", zapatos="#3f2b1e", gorro="#94a3b8")

AROA179 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#3c5a80", zapatos="#3f2b1e")
AVOA_CARME = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", roupa="#a855f7", falda="#4b5563", zapatos="#3f2b1e", lentes=True)
PAPA179 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#4a2c1a", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")

LARA180 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#e8bd55", lazo="#ffd23f", roupa="#f7f3e3", peto="#4b9c5c", pantalon="#4b9c5c", zapatos="#3f2b1e")
MAMA180 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#4a2c1a", roupa="#f5c443", pantalon="#334155", zapatos="#3f2b1e")
PAPA180 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#6e4426", roupa="#60a5fa", pantalon="#7a4c21", zapatos="#7a4c21")


# ------------------------------------------------------------ axudas propias
def foto(x, y, w=20, h=16, cor="#bae6fd"):
    return [rrect(x, y, w, h, 1.2, f=BRANCO, s=LIÑA, sw=1.1), rrect(x + 2, y + 2, w - 4, h - 4, .5, f=cor)]


def postal_d(x=48, y=22, w=64, h=40):
    return [rrect(x, y, w, h, 2, f=BRANCO, s=LIÑA, sw=1.5),
            elipse(x + 14, y + 18, 5, 5, f="#f5c443"),
            rrect(x + 24, y + 22, 16, 10, 1, f="#b9773f"),
            ruta(f"M{x+46} {y+20} L{x+54} {y+14} M{x+46} {y+20} L{x+38} {y+14}", s="#3b82f6", sw=2.4),
            elipse(x + 46, y + 22, 4.5, 4.5, f="#f6c39a")]


def storyboard(x=34, y=24, w=92, h=32, f1=False, f2=False, f3=False):
    f = [rrect(x, y, w, h, 2, f=BRANCO, s=LIÑA, sw=1.4),
         ruta(f"M{x+w/3} {y} L{x+w/3} {y+h} M{x+2*w/3} {y} L{x+2*w/3} {y+h}", s=LIÑA, sw=1.2)]
    if f1:
        f += [elipse(x + 10, y + 8, 4.2, 4.2, f="#f5c443"), rrect(x + 2, y + 20, w / 3 - 4, 10, 0, f="#38bdf8")] + gaivota_p(x + 16, y + 16, .65)
    if f2:
        f += [elipse(x + w / 3 + 15, y + 9, 9, 4.5, f="#475569"), ruta(f"M{x+w/3+10} {y+14} L{x+w/3+8} {y+22} M{x+w/3+20} {y+14} L{x+w/3+22} {y+22}", s="#38bdf8", sw=1.3)] + gaivota_p(x + w / 3 + 16, y + 22, .65)
    if f3:
        f += [rrect(x + 2 * w / 3 + 8, y + 12, 16, 14, 1, f="#fde68a", s=LIÑA, sw=.9), poli([(x + 2 * w / 3 + 6, y + 12), (x + 2 * w / 3 + 26, y + 12), (x + 2 * w / 3 + 16, y + 5)], f="#e2574c")] + gaivota_p(x + 2 * w / 3 + 16, y + 21, .6)
    return f


# ============================================================ 176 · A postal de Xabier
def conto_176_s4_1():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(52, 56, 56, 18, 1.5, f=BRANCO, s=LIÑA, sw=1.3), ruta("M62 62 L62 70 M68 62 L74 70 M82 62 L88 62", s="#1f2937", sw=2.0)]
    f += cr5(XABIER176, 38, 95, 58, boca="recta")
    return f


def conto_176_s4_2():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(52, 56, 56, 18, 1.5, f=BRANCO, s=LIÑA, sw=1.3)]
    for lx in range(56, 102, 4):
        f.append(ruta(f"M{lx} 61 L{lx+2} 63 M{lx} 67 L{lx+2} 69", s="#1f2937", sw=.9))
    f += cr5(XABIER176, 36, 95, 58, boca="triste") + cr5(RUT176, 126, 95, 56, man_e=(102, 62), boca="o")
    return f


def conto_176_s4_3():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + postal_d(48, 22, 64, 40)
    f += cr5(XABIER176, 36, 95, 58, man_d=(58, 56), boca="sorriso") + lua_pano(136, 95, 22, ollos="abertos")
    return f


def conto_176_s4_4():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + postal_d(48, 20, 64, 38) + [rrect(62, 62, 36, 9, 1, f="#fef3c7", s=LIÑA, sw=1.0)]
    f += cr5(XABIER176, 34, 95, 58, boca="aberta", ollos="risa") + cr5(RUT176, 128, 95, 56, man_e=(122, 74), man_d=(134, 74), boca="recta")
    return f


def conto_176_s4_5():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + postal_d(52, 22, 56, 36)
    f += adulta(PAPA176, 124, 95, 82, ((112, 58), (108, 48)), ((136, 58), (138, 68)), boca="o")
    cx, cy, e = cabeza_de(124, 95, 82)
    f += franxa(cx, cy, e, "#9ca3af")
    f += cr5(XABIER176, 34, 95, 58, man_d=(54, 48), boca="sorriso") + cr5(RUT176, 76, 95, 52, boca="aberta", ollos="risa")
    return f


def conto_176_s4_6():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68) + [rrect(16, 16, 34, 28, 2, f="#64748b", s=LIÑA, sw=1.4)]
    f += [rrect(58, 56, 40, 26, 2, f=BRANCO, s=LIÑA, sw=1.3), rrect(86, 60, 8, 9, .8, f="#e2574c")]
    f += adulta(AVOA_LOLA, 118, 95, 82, ((104, 58), (96, 64)), ((130, 58), (134, 68)), boca="aberta", ollos="risa")
    return f


def conto_176_s4_7():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # postal con maleta, tren e farol!
    f += [rrect(46, 22, 68, 38, 2, f=BRANCO, s=LIÑA, sw=1.5),
          rrect(52, 34, 16, 14, 2, f="#8c5b2b", s=LIÑA, sw=1.0),
          rrect(74, 34, 22, 12, 2, f="#e2574c", s=LIÑA, sw=1.0),
          elipse(104, 36, 5, 5, f="#f5c443")]
    f += cr5(XABIER176, 30, 84, 56, boca="aberta", ollos="risa", brazos="arriba")
    f += adulta(PAPA176, 132, 95, 80, ((120, 58), (118, 68)), ((144, 58), (146, 68)), boca="recta")
    cx, cy, e = cabeza_de(132, 95, 80)
    f += franxa(cx, cy, e, "#9ca3af")
    return f


def conto_176_s4_8():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + mesa(80, 95, 76, 22)
    # pataca con rodas!
    f += [rrect(56, 50, 48, 24, 1.5, f=BRANCO, s=LIÑA, sw=1.3),
          elipse(80, 60, 12, 6.5, f="#c48a4a", s=LIÑA, sw=1.1),
          elipse(72, 68, 3.0, 3.0, f="#334155"), elipse(88, 68, 3.0, 3.0, f="#334155")]
    f += adulta(PAPA176, 128, 95, 80, ((114, 58), (104, 62)), ((140, 58), (142, 68)), boca="sorriso")
    cx, cy, e = cabeza_de(128, 95, 80)
    f += franxa(cx, cy, e, "#9ca3af")
    f += cr5(XABIER176, 34, 95, 56, boca="o") + cr5(RUT176, 100, 95, 50, boca="o")
    return f


# ============================================================ 178 · O miradoiro de Paulo
def conto_178_s2_1():
    f = fondo("#cfe9fa") + chao(66, "#94a3b8", "#64748b")
    f += [rrect(88, 42, 54, 24, 3, f="#e2574c", s=LIÑA, sw=1.4), rrect(94, 46, 14, 10, 1, f="#bae6fd"), rrect(114, 46, 14, 10, 1, f="#bae6fd"),
          elipse(100, 68, 4.5, 4.5, f="#1f2937"), elipse(128, 68, 4.5, 4.5, f="#1f2937")]
    f += cr5(PAULO178, 34, 94, 58, boca="o")
    f += adulta(AVO178, 72, 94, 80, ((60, 58), (58, 68)), ((84, 58), (86, 68)), boca="sorriso")
    return f


def conto_178_s2_2():
    f = fondo("#cfe9fa") + chao(66, "#94a3b8", "#64748b") + [rrect(58, 18, 86, 56, 1, f="#b4532b", s=LIÑA, sw=1.5)]
    f += cr5(PAULO178, 78, 90, 58, boca="o", ollos="grandes")
    f += adulta(AVO178, 34, 94, 80, ((22, 58), (20, 68)), ((46, 58), (50, 72)), boca="sorriso")
    return f


def conto_178_s2_3():
    f = fondo("#cfe9fa") + [poli([(0, 96), (160, 34), (160, 96)], f="#94a3b8", s=LIÑA, sw=1.3)]
    for i in range(5): f.append(rrect(24 + i * 24, 84 - i * 10, 24, 6, 1, f="#cbd5e1", s=LIÑA, sw=.9))
    f += adulta(AVO178, 66, 78, 76, ((54, 46), (52, 56)), ((78, 46), (86, 56)), boca="sorriso")
    f += cr5(PAULO178, 96, 66, 54, man_e=(84, 56), boca="aberta", ollos="risa")
    f += lua_pano(34, 88, 20, ollos="abertos")
    return f


def conto_178_s2_4():
    f = fondo("#b7dff7") + [rrect(0, 44, 160, 26, 0, f="#3a92c4"), rrect(0, 68, 160, 32, 0, f="#94a3b8")]
    f += [elipse(80, 64, 34, 10, f="#cbd5e1", s="#64748b", sw=2.4)] + casa(66, 66, 10, 12) + casa(84, 66, 10, 12)
    f += [poli([(34, 54), (56, 54), (52, 60), (38, 60)], f="#e2574c", s=LIÑA, sw=.9),
          poli([(112, 52), (132, 52), (128, 58), (116, 58)], f="#f5c443", s=LIÑA, sw=.9)]
    f += cr5(PAULO178, 28, 96, 52, man_d=(54, 56), boca="aberta", ollos="risa")
    return f


def conto_178_s2_5():
    f = fondo("#b7dff7") + [rrect(0, 50, 160, 20, 0, f="#3a92c4"), rrect(78, 56, 36, 20, 1, f="#94a3b8", s=LIÑA, sw=1.4)]
    f += chao(76, "#cbd5e1", "#64748b")
    f += cr5(PAULO178, 38, 96, 54, man_d=(78, 62), boca="sorriso")
    f += adulta(AVO178, 130, 96, 78, ((118, 58), (116, 68)), ((142, 58), (144, 68)), boca="sorriso")
    return f


def conto_178_s2_6():
    f = fondo("#b7dff7") + [elipse(80, 34, 38, 18, f=BRANCO, s="#94a3b8", sw=1.3),
                            rrect(58, 36, 18, 10, 1, f="#94a3b8"), poli([(82, 42), (104, 42), (98, 48), (88, 48)], f="#e2574c")]
    f += cr5(PAULO178, 44, 96, 56, man_d=(62, 52), boca="o")
    f += [rrect(118, 48, 28, 48, 1, f="#64748b", s=LIÑA, sw=1.3)]
    return f


def conto_178_s2_7():
    f = fondo("#b7dff7") + chao(62, "#d4d9c9", "#9ba38f") + casa(62, 86, 26, 22, "#fde68a", "#c8553d")
    # pixama de raias amarelas grande ondeando nunha corda!
    f += [ruta("M96 66 L142 66", s="#4a2c1a", sw=1.4), rrect(108, 66, 22, 18, 2, f="#f5c443", s=LIÑA, sw=1.2),
          ruta("M108 72 L130 72 M108 78 L130 78", s="#2563eb", sw=2.0)]
    f += cr5(PAULO178, 28, 94, 52, man_d=(96, 68), boca="aberta", ollos="risa")
    return f


def conto_178_s2_8():
    f = fondo("#b7dff7") + chao(62, "#d4d9c9", "#9ba38f")
    f += [rrect(104, 68, 22, 18, 2, f="#f5c443", s=LIÑA, sw=1.2), ruta("M104 74 L126 74 M104 80 L126 80", s="#2563eb", sw=2.0)]
    f += adulta(AVO178, 72, 94, 80, ((58, 52), (70, 34)), ((86, 52), (74, 34)), boca="o")
    f += [elipse(65, 36, 3.2, 2.2, f="#ef4444bb"), elipse(79, 36, 3.2, 2.2, f="#ef4444bb")]
    f += cr5(PAULO178, 30, 94, 54, man_d=(96, 72), boca="aberta", ollos="risa")
    return f


# ============================================================ 179 · A árbore de Aroa
def conto_179_s3_1():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + mesa(80, 95, 68, 22)
    f += foto(64, 34, 32, 26, "#dbeafe") + [elipse(80, 46, 7, 7, f="#f6c39a", s=LIÑA, sw=1.0), rrect(78, 49, 4, 3, .5, f=BRANCO)]
    f += cr5(AROA179, 40, 95, 58, boca="o")
    f += adulta(AVOA_CARME, 126, 95, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), boca="sorriso")
    return f


def conto_179_s3_2():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += foto(76, 36, 28, 22, "#fef3c7") + [elipse(90, 48, 2.4, 2.4, f="#7a4c21")]
    f += cr5(AROA179, 46, 95, 58, man_d=(54, 88), boca="aberta", ollos="risa") + [elipse(52, 88, 2.0, 2.0, f="#7a4c21")]
    f += adulta(AVOA_CARME, 128, 95, 80, ((116, 58), (114, 68)), ((140, 58), (142, 68)), boca="sorriso")
    return f


def conto_179_s3_3():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + alfombra(80, 90, 64, 10)
    f += foto(36, 82, 18, 13) + foto(62, 84, 18, 13) + foto(92, 82, 18, 13)
    f += cr5_s(AROA179, 44, 78, 50, boca="sorriso") + lua_pano(104, 86, 22, ollos="abertos")
    return f


def conto_179_s3_4():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # foto grande de bebé vs foto pequena de nena de 4 anos!
    f += foto(44, 34, 42, 34, "#dbeafe") + foto(102, 50, 22, 18, "#fbcfe8")
    f += cr5(AROA179, 32, 95, 54, man_d=(36, 54), boca="o")
    return f


def conto_179_s3_5():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # 4 fotos en fila: bebé, gateo, correndo, praia
    for i, c in enumerate(("#dbeafe", "#fef3c7", "#bbf7d0", "#fde68a")):
        f += foto(24 + i * 28, 42, 24, 18, c)
    f += cr5(AROA179, 80, 95, 56, man_e=(50, 56), man_d=(110, 56), boca="aberta", ollos="risa")
    return f


def conto_179_s3_6():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    for i, c in enumerate(("#e5e7eb", "#d6d3d1", "#cbd5e1", "#e2e8f0")):
        f += foto(20 + i * 26, 40, 22, 18, c)
    f += adulta(AVOA_CARME, 134, 95, 80, ((122, 58), (120, 68)), ((146, 58), (148, 68)), boca="o", ollos="grandes")
    return f


def conto_179_s3_7():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # árbore grande con 3 fotos: avoa arriba, nai no medio, Aroa abaixo!
    f += [rrect(74, 48, 12, 46, 1, f="#7a4c21"), elipse(80, 36, 38, 24, f="#4f9b5e", s=LIÑA, sw=1.4)]
    f += foto(71, 18, 18, 13, "#e9d5ff") + foto(71, 33, 18, 13, "#fce7f3") + foto(71, 48, 18, 13, "#dbeafe")
    f += cr5(AROA179, 32, 95, 56, man_d=(52, 48), boca="aberta", ollos="risa")
    return f


def conto_179_s3_8():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA179, 102, 95, 82, ((88, 56), (76, 58)), ((116, 58), (118, 68)), boca="aberta", ollos="risa")
    # foto con melena rizada enorme!
    f += foto(56, 44, 24, 20, "#dbeafe") + [elipse(68, 52, 8.2, 6.2, f="#4a2c1a")]
    f += cr5(AROA179, 34, 95, 56, man_d=(92, 34), boca="aberta", ollos="risa")
    f += adulta(AVOA_CARME, 138, 95, 78, ((128, 58), (132, 46)), ((148, 58), (150, 68)), boca="aberta", ollos="risa")
    return f


# ============================================================ 180 · A historia ao revés
def conto_180_s4_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + alfombra(80, 90, 64, 10)
    f += cr5_s(LARA180, 48, 94, 56, boca="o") + cr5_s(ROI164, 114, 94, 56, boca="sorriso") + gaivota_p(80, 82, .95)
    return f


def conto_180_s4_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + storyboard(34, 26, 92, 34, f3=True)
    f += cr5_s(LARA180, 56, 95, 54, boca="sorriso") + lua_pano(136, 92, 22, ollos="abertos")
    return f


def conto_180_s4_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + storyboard(34, 26, 92, 34, f2=True, f3=True)
    f += cr5_s(LARA180, 44, 95, 54, boca="recta") + cr5_s(ROI164, 118, 95, 54, man_e=(82, 36), boca="o")
    return f


def conto_180_s4_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + storyboard(34, 26, 92, 34, f1=True, f2=True, f3=True)
    f += cr5_s(LARA180, 42, 95, 54, man_d=(46, 36), boca="aberta", ollos="risa") + cr5_s(ROI164, 122, 95, 54, boca="sorriso")
    return f


def conto_180_s4_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + storyboard(34, 14, 92, 30, f1=True, f2=True, f3=True)
    f += cr5(LARA180, 80, 95, 58, man_e=(66, 56), boca="aberta", ollos="risa")
    f += cr5(ROI164, 34, 95, 54, man_d=(46, 62), boca="aberta", ollos="risa") + [rrect(44, 54, 12, 14, 1, f=BRANCO, s=LIÑA, sw=1.0)]
    return f


def conto_180_s4_6():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    for mx in (32, 54, 76, 98):
        f.append(elipse(mx, 92, 5.2, 2.8, f="#7a4c21"))
    f += adulta(PAPA180, 118, 95, 82, ((106, 58), (104, 68)), ((130, 58), (132, 68)), boca="o")
    f += cr5(LARA180, 38, 95, 56, boca="sorriso")
    return f


def conto_180_s4_7():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + [rrect(120, 18, 30, 76, 1.5, f="#cfe9fa", s=LIÑA, sw=1.4)]
    for mx in (32, 54, 76, 98): f.append(elipse(mx, 92, 4.8, 2.6, f="#7a4c21"))
    f += [elipse(110, 88, 8.2, 8.2, f="#92400e", s=LIÑA, sw=1.3)]
    f += cr5_s(LARA180, 58, 95, 52, boca="aberta", ollos="risa")
    f += adulta(MAMA180, 134, 95, 80, ((124, 58), (122, 68)), ((144, 58), (146, 68)), boca="aberta", ollos="risa")
    return f


def conto_180_s4_8():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + storyboard(34, 14, 92, 28, f1=True, f2=True, f3=True)
    f += adulta(PAPA180, 120, 95, 82, ((106, 58), (102, 72)), ((132, 58), (134, 68)), boca="triste")
    f += [ruta("M102 52 L102 90", s="#92400e", sw=2.4), elipse(102, 92, 7, 3.6, f="#cbd5e1")]
    f += cr5(LARA180, 62, 95, 56, man_e=(48, 62), boca="aberta", ollos="risa")
    f += adulta(MAMA180, 32, 95, 80, ((44, 58), (48, 62)), ((20, 58), (18, 68)), boca="aberta", ollos="risa")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "176_s4": ("Cartolina case baleira con tres letras enormes.", "Formigueiro de letras moi xuntas.",
               "Debuxo de farol, mesa e neno cos brazos abertos.", "Postal co debuxo e unha palabra abaixo.",
               "Papá mira o debuxo ao revés.", "A avoa Lola abre a postal rindo.",
               "Postal con maleta, tren e farol.", "Papá debuxa unha pataca con rodas."),
    "178_s2": ("Rúa con autobús vermello e edificios altos.", "Paulo de puntiñas diante dunha parede.",
               "Subindo as escaleiras da man.", "Porto, barcos e muralla desde arriba.",
               "Paulo segue a muralla co dedo.", "Nube coa vila antiga sen casas novas.",
               "O pixama de raias ondeando nunha corda.", "O avó vermello tapa a cara coa boina."),
    "179_s3": ("Foto dun bebé calvo cun só dente.", "A mesma peca no nocello de Aroa e do bebé.",
               "Lúa pisa unha foto na alfombra.", "Foto grande de bebé e pequena de nena.",
               "Catro fotos en fila por idade.", "Catro fotos antigas da avoa.",
               "Árbore con tres fotos: avoa, nai e Aroa.", "Foto de papá cunha melena rizada enorme."),
    "180_s4": ("Lara calada mirando o debuxo da gaivota.", "Terceiro cadro: gaivota na casa.",
               "Cadro do medio: gaivota baixo a choiva.", "Primeiro cadro: gaivota pescando ao sol.",
               "Historia completa pegada na pizarra.", "Pegadas de lama ata os zapatos de papá.",
               "Balón cuberto de lama xunto á porta.", "Papá limpando coa fregona."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
