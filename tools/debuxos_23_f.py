#!/usr/bin/env python3
"""Láminas dos contos 077 a 080 (de 2 a 3 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import sol_grande
from debuxos_23_a import cr, cr_sentada, NOA44

# ------------------------------------------------------------ personaxes
NOEL = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#f7f3e3", raias="#2f6fc4", pantalon="#334155", zapatos="#7a4a24")
TIO_NOEL = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#c2531f", roupa="#4f9b5e", pantalon="#334155", zapatos="#3f2b1e", gorro=BRANCO)

DUARTE = dict(pel="#c98a5f", pelo="rizos", cor_pelo="#1f1a1a", roupa="#f5c443", curtas=True, pantalon="#f5c443", zapatos="#c98a5f", gorro="#2f6fc4")
PAPA_DUA = dict(tipo="adulta", pel="#c4855a", pelo="calvo", cor_pelo="#1f1a1a", roupa="#60a5fa", curtas=True, pantalon="#334155", zapatos="#c4855a", lentes=True)

RUT = dict(pel="#f6c39a", pelo="cola", cor_pelo="#6e4426", roupa="#7e22ce", curtas=True, pantalon="#7e22ce", zapatos="#f6c39a")
TIA_RUT = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#4a2c1a", roupa="#f7f3e3", pantalon="#3c5a80", zapatos="#f3c29c", gorro="#3f9a5e")

TOME = dict(pel="#f4be94", pelo="curto", cor_pelo="#1f1a1a", roupa="#f7f3e3", chaleco="#f97316", pantalon="#4b5563", zapatos="#3f2b1e")
MESTRE_80 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#e2e8f0", roupa="#3b82f6", pantalon="#334155", zapatos="#3f2b1e")
NENO_A = dict(pel="#f6c39a", pelo="flequillo", cor_pelo="#6e4426", roupa="#4f9b5e", pantalon="#3c5a80", zapatos="#7a4a24")
NENA_B = dict(pel="#e9ad84", pelo="trenzas", cor_pelo="#1f1a1a", lazo="#ffd23f", roupa="#f472b6", vestido=True, zapatos="#5a3a2a")


# ------------------------------------------------------------ axudas propias
def lago_fondo():
    return (fondo("#bfe5fb") + sol_grande(138, 18, 9) +
            [rrect(0, 56, 160, 44, 0, f="#3a92c4"),
             ruta("M0 64 Q24 61 48 64 Q72 67 96 64 Q120 61 144 64 Q152 65 160 64", s="#7dd3fc", sw=1.1),
             ruta("M0 78 Q30 75 60 78 Q90 81 120 78 Q140 76 160 78", s="#7dd3fc", sw=1.0)])


def praia_fondo():
    return (fondo("#bfe5fb") + sol_grande(138, 18, 9) +
            [rrect(0, 54, 160, 18, 0, f="#38bdf8"),
             ruta("M0 64 Q26 60 52 64 Q78 68 104 64 Q132 60 160 64", s=BRANCO, sw=1.8),
             rrect(0, 70, 160, 30, 0, f="#f3d28f")])


def peirao(x0=0, x1=68, y=72):
    f = [rrect(x0, y, x1 - x0, 8, 1.5, f="#b9773f", s=LIÑA, sw=1.4)]
    for px in range(x0 + 8, x1 - 4, 18):
        f.append(rrect(px, y + 8, 5, 20, 1, f="#7a4c21", s=LIÑA, sw=1.1))
    return f


def barca(x, y, w=66):
    return [poli([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 10, y + 14), (x - w / 2 + 10, y + 14)],
                 f="#b9773f", s=LIÑA, sw=1.6),
            ruta(f"M{x-w/2+4} {y+5} L{x+w/2-4} {y+5}", s="#7a4c21", sw=1.3)]


def chaleco(x, y, cor="#f97316", t=1.0):
    f = [rrect(-7.5, -8, 15, 16, 2.5, f=cor, s=LIÑA, sw=1.3),
         elipse(0, -8, 3.4, 2.0, f=cor, s=LIÑA, sw=.9),
         ruta("M0 -6 L0 8 M-7.5 1 L7.5 1", s=LIÑA, sw=1.2),
         rrect(-1.8, -.4, 3.6, 2.8, .5, f="#1f2937")]
    return poner(f, e=t, dx=x, dy=y)


def can_peluche(x, y, t=1.0):
    f = [elipse(0, 3, 6.2, 5.2, f="#c48a4a", s=LIÑA, sw=1.2),
         elipse(0, -4, 5.2, 4.6, f="#c48a4a", s=LIÑA, sw=1.2),
         elipse(-5, -3, 2.0, 4.0, f="#8c5b2b", s=LIÑA, sw=.9),
         elipse(5, -3, 2.0, 4.0, f="#8c5b2b", s=LIÑA, sw=.9),
         elipse(-1.8, -4.5, .8, .8, f=NEGRO), elipse(1.8, -4.5, .8, .8, f=NEGRO),
         elipse(0, -2.5, 1.3, 1.0, f=NEGRO)]
    return poner(f, e=t, dx=x, dy=y)


def molde_flan(x, y, cor="#e2574c", volta=False, t=1.0):
    if volta:
        f = [poli([(-9, 6), (9, 6), (6, -6), (-6, -6)], f=cor, s=LIÑA, sw=1.3)]
    else:
        f = [poli([(-6, 6), (6, 6), (9, -6), (-9, -6)], f=cor, s=LIÑA, sw=1.3)]
    return poner(f, e=t, dx=x, dy=y)


def flan_area(x, y, raias=True, cor="#b68a52"):
    f = [poli([(x - 10, y), (x + 10, y), (x + 6.5, y - 12), (x - 6.5, y - 12)], f=cor, s=LIÑA, sw=1.3)]
    if raias:
        f += [ruta(f"M{x-4} {y-11} L{x-6} {y-1} M{x} {y-11} L{x} {y-1} M{x+4} {y-11} L{x+6} {y-1}",
                   s="#8a6434", sw=1.1)]
    return f


def bigaro(x, y, t=1.0, cor="#334155"):
    f = [elipse(0, 0, 6.2, 4.8, f=cor, s=LIÑA, sw=1.2),
         elipse(-2, -1, 2.0, 2.0, f=None, s="#94a3b8", sw=.9),
         ruta("M5 -1 L8 -5.5 M3.5 -2 L5.5 -6.5", s="#1f2937", sw=1.1)]
    return poner(f, e=t, dx=x, dy=y)


def camara(x, y, t=1.0):
    return poner([rrect(-9, -6, 18, 12, 2, f="#334155", s=LIÑA, sw=1.3),
                  rrect(-4, -8.5, 8, 3, 1, f="#475569", s=LIÑA, sw=1.0),
                  elipse(0, 0, 4.2, 4.2, f="#94a3b8", s=LIÑA, sw=1.2),
                  elipse(0, 0, 2.2, 2.2, f="#0ea5e9")], e=t, dx=x, dy=y)


# ============================================================ 077 · O chaleco salvavidas
def conto_077_s1_1():
    f = lago_fondo() + peirao(0, 74, 74) + barca(114, 68, 66)
    f += adulta(TIO_NOEL, 114, 72, 74, ((102, 42), (98, 52)), ((126, 42), (130, 52)), mira=(-1, .2), boca="sorriso")
    cx, cy, e = cabeza_de(114, 72, 74)
    f += franxa(cx, cy, e, "#c2531f")
    f += cr(NOEL, 34, 74, 48, man_e=(22, 54), man_d=(52, 56), mira=(1, .1), boca="triste")
    f += chaleco(60, 62, "#f97316", .95)
    f += lua_icona(16, 74, 20, ollos="abertos", cabeza=8)
    return f


def conto_077_s1_2():
    f = lago_fondo() + peirao(0, 68, 74) + barca(106, 68, 68)
    f += chaleco(24, 68, "#f97316", .9)
    f += cr(NOEL, 62, 74, 48, man_e=(50, 54), man_d=(74, 52), pe_d=(78, 70), mira=(1, 0), boca="o")
    f += adulta(TIO_NOEL, 116, 72, 76, ((98, 42), (84, 46)), ((128, 42), (132, 52)), mira=(-1, .1), boca="recta")
    cx, cy, e = cabeza_de(116, 72, 76)
    f += franxa(cx, cy, e, "#c2531f")
    return f


def conto_077_s1_3():
    f = lago_fondo() + peirao(0, 64, 74) + barca(110, 68, 70)
    f += adulta(TIO_NOEL, 120, 72, 76, ((108, 42), (104, 52)), ((132, 42), (136, 52)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(120, 72, 76)
    f += franxa(cx, cy, e, "#c2531f")
    f += chaleco(120, 46, "#e2574c", 1.25)
    f += can_peluche(92, 62, 1.0) + chaleco(92, 64, "#f5c443", .55)
    f += cr(NOEL, 38, 74, 48, man_e=(26, 54), man_d=(50, 54), mira=(1, -.1), boca="o")
    return f


def conto_077_s1_4():
    f = lago_fondo() + peirao(0, 160, 74)
    # poste con tres chalecos: grande vermello, pequeno laranxa, diminuto amarelo
    f += [rrect(92, 24, 6, 52, 1, f="#7a4c21", s=LIÑA, sw=1.3),
          rrect(58, 28, 74, 5, 1, f="#8c5b2b", s=LIÑA, sw=1.2)]
    f += chaleco(68, 46, "#e2574c", 1.25)
    f += chaleco(95, 48, "#f97316", .95)
    f += chaleco(122, 46, "#f5c443", .6)
    f += cr(NOEL, 74, 76, 48, man_e=(64, 54), man_d=(92, 48), mira=(1, -.2), boca="aberta", ollos="risa")
    f += adulta(TIO_NOEL, 30, 76, 78, ((18, 44), (16, 54)), ((44, 44), (56, 52)), mira=(1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(30, 76, 78)
    f += franxa(cx, cy, e, "#c2531f")
    return f


def conto_077_s1_5():
    f = lago_fondo() + peirao(0, 36, 72) + lua_icona(18, 72, 20, ollos="abertos", cabeza=8)
    f += barca(98, 66, 86)
    # tres chalecos visibles na barca
    f += adulta(TIO_NOEL, 118, 70, 68, ((108, 46), (98, 56)), ((128, 46), (132, 56)), cadeira=(118, 60), mira=(-1, 0), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(118, 70, 68)
    f += franxa(cx, cy, e, "#c2531f")
    f += chaleco(118, 49, "#e2574c", 1.1) + [ruta("M96 54 L84 82", s="#7a4c21", sw=2.6)]
    f += cr_sentada(NOEL, 88, 70, 44, man_e=(78, 58), man_d=(98, 58), mira=(0, 0), boca="aberta", ollos="risa")
    f += chaleco(88, 58, "#f97316", .8)
    f += can_peluche(68, 60, .95) + chaleco(68, 62, "#f5c443", .55)
    return f


def conto_077_s1_6():
    f = lago_fondo() + peirao(0, 160, 74)
    # chaleco amarelo no peirao co bico laranxa do pato de goma asomando
    f += chaleco(86, 66, "#f5c443", 1.1)
    f += [poli([(82, 55), (90, 55), (86, 49)], f="#f97316", s=LIÑA, sw=1.1)]
    f += cr(NOEL, 48, 76, 48, man_e=(36, 56), man_d=(68, 58), mira=(1, .1), boca="aberta", ollos="risa")
    f += chaleco(48, 60, "#f97316", .85)
    f += adulta(TIO_NOEL, 128, 76, 78, ((116, 44), (112, 54)), ((140, 44), (144, 54)), mira=(-1, .1), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(128, 76, 78)
    f += franxa(cx, cy, e, "#c2531f")
    return f


# ============================================================ 078 · O flan de area
def conto_078_s2_1():
    f = praia_fondo()
    f += adulta(PAPA_DUA, 126, 94, 82, ((114, 58), (110, 68)), ((138, 58), (142, 68)), mira=(-1, .2), boca="sorriso")
    f += cr_sentada(DUARTE, 48, 94, 50, man_e=(36, 76), man_d=(68, 66), mira=(1, .1), boca="o")
    f += molde_flan(76, 66, "#e2574c", volta=True, t=1.0)
    # monte de area seca desfeito
    f += [poli([(64, 94), (92, 94), (78, 81)], f="#e5c17d", s="#c49a52", sw=1.2)]
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_078_s2_2():
    f = praia_fondo()
    f += adulta(PAPA_DUA, 126, 94, 82, ((114, 58), (110, 68)), ((138, 58), (142, 68)), mira=(-1, .2), boca="sorriso")
    f += cr_sentada(DUARTE, 48, 94, 50, man_e=(40, 78), man_d=(56, 78), mira=(1, .2), boca="triste")
    f += [poli([(66, 94), (102, 94), (84, 79)], f="#e5c17d", s="#c49a52", sw=1.2)]
    f += molde_flan(96, 86, "#e2574c", volta=False, t=.95)
    return f


def conto_078_s2_3():
    f = praia_fondo() + [rrect(0, 68, 160, 12, 0, f="#c49a52")]
    f += adulta(PAPA_DUA, 118, 90, 74, ((106, 58), (102, 68)), ((130, 58), (132, 68)), cadeira=(116, 78), mira=(-1, .1), boca="sorriso")
    f += cr_sentada(DUARTE, 56, 90, 50, man_e=(46, 70), man_d=(66, 70), mira=(0, .1), boca="aberta", ollos="risa")
    f += [elipse(56, 70, 6.2, 6.2, f="#966f33", s=LIÑA, sw=1.2)]
    return f


def conto_078_s2_4():
    f = praia_fondo() + [rrect(0, 68, 160, 12, 0, f="#c49a52")]
    f += molde_flan(78, 86, "#e2574c", volta=False, t=1.2)
    f += [elipse(78, 79, 8.5, 2.8, f="#966f33")]
    f += cr_sentada(DUARTE, 46, 94, 50, man_e=(36, 76), man_d=(72, 76), mira=(1, .1), boca="sorriso")
    f += adulta(PAPA_DUA, 118, 94, 76, ((102, 60), (84, 76)), ((130, 60), (132, 70)), cadeira=(116, 78), mira=(-1, .1), boca="sorriso")
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_078_s2_5():
    f = praia_fondo()
    f += flan_area(80, 92, raias=True, cor="#a87e42")
    f += molde_flan(80, 60, "#e2574c", volta=True, t=1.0)
    f += cr_sentada(DUARTE, 46, 94, 52, man_e=(34, 74), man_d=(70, 60), mira=(1, -.1), boca="o", ollos="grandes")
    f += adulta(PAPA_DUA, 126, 94, 82, ((110, 56), (108, 54)), ((120, 60), (114, 58)), mira=(-1, .1), boca="aberta", ollos="risa")
    f += palmas(110, 56, PAPA_DUA["pel"], .18)
    return f


def conto_078_s2_6():
    f = praia_fondo()
    f += adulta(PAPA_DUA, 114, 94, 78, ((102, 60), (100, 70)), ((126, 60), (130, 70)), cadeira=(114, 78), mira=(-1, .2), boca="aberta", ollos="risa")
    # flan de area mollada riba do pé de papá con 5 dedos asomando!
    f += flan_area(78, 94, raias=False, cor="#a87e42")
    for dx in (-8, -5, -2, 1, 4):
        f.append(elipse(70 + dx * .7, 92, 1.8, 3.0, f=PAPA_DUA["pel"], s=LIÑA, sw=.8))
    f += cr_sentada(DUARTE, 40, 94, 50, man_e=(28, 76), man_d=(54, 74), mira=(1, .1), boca="aberta", ollos="risa")
    return f


# ============================================================ 079 · O bígaro da charca
def conto_079_s3_1():
    f = praia_fondo() + [elipse(84, 88, 36, 9, f="#64748b", s=LIÑA, sw=1.4), elipse(84, 88, 28, 6.2, f="#7dd3fc")]
    f += bigaro(84, 86, 1.35)
    f += cr(RUT, 42, 94, 50, man_e=(30, 74), man_d=(58, 74), mira=(1, .2), boca="o", ollos="grandes")
    f += adulta(TIA_RUT, 126, 94, 82, ((114, 58), (110, 68)), ((138, 58), (142, 68)), mira=(-1, .2), boca="sorriso")
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_079_s3_2():
    f = praia_fondo() + [elipse(84, 88, 36, 9, f="#64748b", s=LIÑA, sw=1.4), elipse(84, 88, 28, 6.2, f="#7dd3fc")]
    f += bigaro(84, 88, 1.25)
    f += cr(RUT, 44, 94, 50, man_e=(32, 74), man_d=(68, 74), mira=(1, .2), boca="recta")
    f += adulta(TIA_RUT, 118, 94, 82, ((100, 58), (74, 72)), ((130, 58), (132, 68)), mira=(-1, .2), boca="sorriso")
    f += mh((72, 72), TIA_RUT["pel"], 3.0)
    return f


def conto_079_s3_3():
    f = praia_fondo() + [elipse(118, 86, 20, 6, f="#7dd3fc", s="#64748b", sw=1.2)]
    f += cr(RUT, 60, 94, 52, man_e=(40, 68), man_d=(82, 68), mira=(0, .1), boca="o")
    # cuncha nunha man e pau longo na outra
    f += [elipse(38, 66, 6.2, 4.5, f="#fecdd3", s=LIÑA, sw=1.1),
          ruta("M78 72 L104 54", s="#7a4c21", sw=3.4)]
    f += adulta(TIA_RUT, 132, 94, 80, ((120, 58), (118, 68)), ((144, 58), (146, 68)), mira=(-1, .1), boca="sorriso")
    return f


def conto_079_s3_4():
    f = praia_fondo()
    # pedra grande lisa gris con dous corniños pintados con cera negra
    f += [elipse(80, 86, 15, 10, f="#94a3b8", s=LIÑA, sw=1.5),
          ruta("M76 76 L72 68 M84 76 L88 68", s=NEGRO, sw=2.2)]
    f += cr_sentada(RUT, 46, 94, 50, man_e=(34, 74), man_d=(72, 70), mira=(1, .1), boca="sorriso")
    f += adulta(TIA_RUT, 120, 94, 76, ((106, 60), (94, 78)), ((132, 60), (134, 70)), cadeira=(118, 80), mira=(-1, .1), boca="sorriso")
    f += lua_icona(144, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_079_s3_5():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # pano azul estendido con pedras arredor e o bígaro de pedra no medio
    f += [elipse(82, 88, 38, 10, f="#3b82f6", s="#1d4ed8", sw=1.4),
          elipse(52, 88, 7, 5, f="#64748b", s=LIÑA, sw=1.1),
          elipse(112, 88, 7, 5, f="#64748b", s=LIÑA, sw=1.1),
          elipse(82, 86, 12, 8, f="#94a3b8", s=LIÑA, sw=1.3),
          ruta("M78 78 L75 71 M86 78 L89 71", s=NEGRO, sw=2.0)]
    f += cr_sentada(RUT, 38, 94, 50, man_e=(26, 76), man_d=(50, 76), mira=(1, .1), boca="aberta", ollos="risa")
    return f


def conto_079_s3_6():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # a tía encollida baixo toalla de raias sacando 2 dedos coma corniños!
    f += [elipse(98, 82, 24, 15, f="#f5c443", s=LIÑA, sw=1.6),
          ruta("M80 76 Q98 72 116 76 M76 85 Q98 81 120 85", s="#3b82f6", sw=2.8),
          ruta("M94 66 L91 55 M102 66 L105 55", s=TIA_RUT["pel"], sw=3.8),
          elipse(91, 55, 2.2, 2.4, f=TIA_RUT["pel"], s=LIÑA, sw=.9),
          elipse(105, 55, 2.2, 2.4, f=TIA_RUT["pel"], s=LIÑA, sw=.9)]
    f += cr_sentada(RUT, 40, 94, 50, man_e=(28, 76), man_d=(54, 72), mira=(1, -.1), boca="aberta", ollos="risa")
    return f


# ============================================================ 080 · A foto da clase
def conto_080_s4_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(24, 78, 88, 12, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    f += cr_sentada(NENO_A, 38, 82, 42, boca="aberta", ollos="risa")
    f += cr_sentada(TOME, 64, 82, 46, boca="recta")
    f += cr_sentada(NOA44, 90, 82, 44, boca="aberta", ollos="risa")
    f += adulta(MESTRE_80, 134, 95, 82, ((120, 56), (114, 48)), ((146, 58), (148, 68)), mira=(-1, 0), boca="sorriso")
    f += camara(112, 46, 1.0) + lua_icona(18, 95, 20, ollos="abertos", cabeza=8)
    return f


def conto_080_s4_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(20, 74, 120, 12, 2, f="#b9773f", s=LIÑA, sw=1.2)]
    f += cr(NOA44, 56, 95, 52, man_e=(48, 64), man_d=(64, 64), mira=(1, 0), boca="o", ollos="risa")
    f += cr(TOME, 102, 95, 52, man_e=(90, 74), man_d=(114, 74), mira=(0, .3), boca="triste")
    return f


def conto_080_s4_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr_sentada(NOA44, 62, 95, 52, man_e=(50, 76), man_d=(84, 70), mira=(1, 0), boca="sorriso")
    f += cr_sentada(TOME, 96, 95, 52, man_e=(84, 76), man_d=(108, 76), mira=(-1, .1), boca="triste")
    return f


def conto_080_s4_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # tarxeta grande de despedida con 2 nenos en 2 randeeiras baixo un sol
    f += [rrect(52, 62, 56, 30, 2, f=BRANCO, s=LIÑA, sw=1.4),
          elipse(98, 68, 4.0, 4.0, f="#f5c443"),
          ruta("M62 66 L62 82 M74 66 L74 82 M84 66 L84 82 M96 66 L96 82", s="#64748b", sw=1.0),
          rrect(60, 82, 16, 2.5, .8, f="#e2574c"), rrect(82, 82, 16, 2.5, .8, f="#3b82f6"),
          elipse(68, 78, 3.0, 3.0, f="#f4be94"), elipse(90, 78, 3.0, 3.0, f="#f6c39a")]
    f += cr_sentada(TOME, 32, 95, 48, man_e=(22, 76), man_d=(50, 74), mira=(1, .1), boca="sorriso")
    f += cr_sentada(NOA44, 128, 95, 48, man_e=(110, 74), man_d=(138, 76), mira=(-1, .1), boca="sorriso")
    f += lua_icona(144, 95, 18, ollos="abertos", cabeza=-8)
    return f


def conto_080_s4_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + [rrect(24, 78, 88, 12, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    f += cr_sentada(NENO_A, 38, 82, 42, boca="aberta", ollos="risa")
    f += cr_sentada(TOME, 64, 82, 48, man_e=(54, 62), man_d=(74, 52), boca="aberta", ollos="risa")
    f += [rrect(66, 38, 18, 12, 1, f=BRANCO, s=LIÑA, sw=1.1), elipse(75, 44, 2.5, 2.5, f="#f5c443")]
    f += cr_sentada(NOA44, 90, 82, 44, boca="aberta", ollos="risa")
    f += adulta(MESTRE_80, 134, 95, 82, ((120, 56), (114, 48)), ((146, 58), (148, 68)), mira=(-1, 0), boca="sorriso")
    f += camara(112, 46, 1.0)
    return f


def conto_080_s4_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # foto grande cun dedo enorme tapando media clase
    f += [rrect(48, 28, 64, 42, 2, f=BRANCO, s=LIÑA, sw=1.6),
          rrect(52, 32, 56, 34, 1, f="#e0f2fe"),
          elipse(66, 50, 5, 5, f="#f6c39a"), elipse(80, 50, 5, 5, f="#f4be94"),
          ruta("M82 70 Q86 38 98 38 Q110 38 106 70 Z", f="#efba90", s=LIÑA, sw=1.5)]
    f += cr(NOA44, 30, 95, 46, man_e=(20, 76), man_d=(48, 66), mira=(1, -.2), boca="aberta", ollos="risa")
    f += cr(TOME, 68, 95, 46, man_e=(56, 76), man_d=(80, 76), mira=(0, -.3), boca="aberta", ollos="risa")
    f += adulta(MESTRE_80, 130, 95, 82, ((116, 56), (110, 48)), ((142, 58), (144, 68)), mira=(-1, .2), boca="o", ollos="grandes")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "077_s1": ("Noel aparta o chaleco laranxa xunto á barca.", "O tío párao cando quere subir sen chaleco.",
               "O tío leva chaleco vermello e o can un amarelo.", "Noel colle o chaleco laranxa do seu tamaño.",
               "Os tres na barca cos tres chalecos postos.", "O pato de goma baixo o chaleco amarelo."),
    "078_s2": ("Duarte volca o molde e só cae un monte de area.", "Bota máis area seca e volve caer.",
               "Na beira aperta area mollada nunha bóla.", "Papá e Duarte apertan area mollada no molde.",
               "Sae un flan perfecto coas súas raias.", "O flan sobre o pé de papá con dedos que se moven."),
    "079_s3": ("Rut mira o bígaro na charca das rochas.", "A tía suxeita a man de Rut para deixalo na charca.",
               "Rut ten unha cuncha nunha man e un pau na outra.", "Rut pinta dous corniños nunha pedra lisa.",
               "Casa de pano azul e pedras para o bígaro.", "A tía baixo a toalla sacando dous dedos."),
    "080_s4": ("Foto de clase: todos sorrín agás Tomé.", "Noa fai unha cara graciosa e Tomé segue serio.",
               "Noa e Tomé falan sentados xuntos.", "Debuxan dous nenos nas randeeiras.",
               "Tomé sorrí levantando a tarxeta na foto.", "Un dedo enorme do mestre tapa media foto."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
