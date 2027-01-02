#!/usr/bin/env python3
"""Láminas dos contos 166 a 170 (de 5 a 6 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_23_a import bigote
from debuxos_23_c import armazon_lentes
from debuxos_45_a import lua_pano, MESTRA121, AVO123
from debuxos_45_b import XIANA128
from debuxos_45_c import MARTINO132
from debuxos_56_a import cr5, cr5_s

# ------------------------------------------------------------ personaxes
OLALLA166 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#4a2c1a", roupa=BRANCO, puntos="#e2574c", pantalon="#3c5a80", zapatos="#3f2b1e")
UXIA166 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#4a2c1a", roupa="#4f9b5e", vestido=True, zapatos="#3f2b1e")
BIEITO167 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#4b9c5c", pantalon="#4b9c5c", zapatos="#f6c39a")
SABRINA167 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#6e4426", roupa="#e2574c", pantalon="#7e22ce", zapatos="#f6c39a")
PAPA167 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#60a5fa", raias="#1e3a8a", pantalon="#334155", zapatos="#3f2b1e")
FIZ168 = dict(pel="#f6c39a", pelo="punta", cor_pelo="#1f1a1a", roupa="#3b82f6", pantalon="#3b82f6", zapatos="#f6c39a")
MAMA168 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#4a2c1a", roupa="#f472b6", pantalon="#334155", zapatos="#3f2b1e")
PAPA168 = dict(tipo="adulta", pel="#efba90", pelo="calvo", cor_pelo="#4a2c1a", roupa="#f5c443", pantalon="#334155", zapatos="#3f2b1e")
ICIA169 = dict(pel="#f6c39a", pelo="trenzas", cor_pelo="#1f1a1a", lazo="#ffd23f", roupa="#e2574c", pantalon="#334155", zapatos="#3f2b1e")
PAPA169 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#60a5fa", pantalon="#334155", zapatos="#3f2b1e")
ANXO170 = dict(pel="#f4be94", pelo="rizos", cor_pelo="#1f1a1a", roupa="#e2574c", pantalon="#334155", zapatos="#3f2b1e")
PAPA170 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#4b9c5c", pantalon="#334155", zapatos="#3f2b1e")
AVOA170 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#cbd5e1", roupa="#a855f7", falda="#4b5563", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def balanza_m(x=80, y=58, inclina=0, esq=(), dta=()):
    """Balanza de dous pratos: inclina>0 baixa o esquerdo."""
    dx = 28
    f = [rrect(x - 3, y - 6, 6, 36, 1, f="#7a4c21", s=LIÑA, sw=1.2),
         rrect(x - 16, y + 28, 32, 6, 1.5, f="#92400e", s=LIÑA, sw=1.2),
         ruta(f"M{x-dx} {y+inclina} L{x+dx} {y-inclina}", s="#92400e", sw=3.2),
         elipse(x - dx, y + inclina + 10, 12, 3.8, f="#d4a35a", s=LIÑA, sw=1.2),
         elipse(x + dx, y - inclina + 10, 12, 3.8, f="#d4a35a", s=LIÑA, sw=1.2),
         ruta(f"M{x-dx} {y+inclina} L{x-dx} {y+inclina+9} M{x+dx} {y-inclina} L{x+dx} {y-inclina+9}", s="#7a4c21", sw=1.2)]
    for obj in esq:
        f += poner(obj, dx=x - dx, dy=y + inclina + 6)
    for obj in dta:
        f += poner(obj, dx=x + dx, dy=y - inclina + 6)
    return f


def grupo_5(x, y, n=5, cor="#1f2937"):
    """Grupo de paus de conta con tachado aos 5."""
    f = []
    if n >= 5:
        for i in range(4):
            f.append(ruta(f"M{x+i*4} {y} L{x+i*4} {y+10}", s=cor, sw=1.5))
        f.append(ruta(f"M{x-2} {y+9} L{x+14} {y+1}", s="#e2574c", sw=1.5))
        f += grupo_5(x + 18, y, n - 5, cor)
    else:
        for i in range(n):
            f.append(ruta(f"M{x+i*4} {y} L{x+i*4} {y+10}", s=cor, sw=1.5))
    return f


def castana(x, y, r=2.6):
    return [elipse(x, y, r, r * .88, f="#7c2d12", s=LIÑA, sw=.7)]


# ============================================================ 166 · O tubo dos latexos
def conto_166_s2_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr5_s(OLALLA166, 52, 95, 58, man_d=(52, 68), boca="sorriso")
    f += cr5(UXIA166, 98, 95, 58, man_e=(76, 66), boca="o")
    f += [rrect(56, 66, 28, 6.5, 2, f="#c48a4a", s=LIÑA, sw=1.2)]
    return f


def conto_166_s2_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += [rrect(122, 86, 26, 6, 2, f="#c48a4a", s=LIÑA, sw=1.1)]
    f += cr5(OLALLA166, 54, 88, 58, boca="aberta", ollos="risa")
    f += [poli([(54, 68), (68, 62), (68, 76)], f="#94a3b8", s=LIÑA, sw=1.1)]
    f += cr5(UXIA166, 86, 95, 56, inclina=-10, boca="aberta", ollos="risa")
    return f


def conto_166_s2_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr5(OLALLA166, 54, 95, 60, man_e=(42, 54), boca="recta")
    f += [ruta("M50 66 L58 74 M58 66 L50 74", s="#e2574c", sw=2.0), rrect(34, 62, 14, 5, 1.5, f="#c48a4a")]
    f += cr5(UXIA166, 102, 95, 58, man_e=(60, 70), boca="sorriso")
    return f


def conto_166_s2_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # raias azuis separadas no papel
    f += [rrect(108, 22, 38, 22, 1.5, f=BRANCO, s=LIÑA, sw=1.2)]
    for rx in (116, 128, 140):
        f.append(ruta(f"M{rx} 26 L{rx} 40", s="#2563eb", sw=2.2))
    f += cr5_s(OLALLA166, 48, 95, 58, boca="sorriso")
    f += cr5(UXIA166, 92, 95, 56, man_e=(68, 68), boca="o") + [rrect(52, 66, 26, 6, 2, f="#c48a4a", s=LIÑA, sw=1.1)]
    f += lua_pano(138, 95, 22, ollos="abertos")
    return f


def conto_166_s2_5():
    f = fondo("#cfe9fa") + chao(66, "#d4d9c9", "#9ba38f") + arbore(24, 68, 42)
    f += [rrect(108, 18, 38, 22, 1.5, f=BRANCO, s=LIÑA, sw=1.2)]
    for rx in (113, 118, 123, 128, 133, 138):
        f.append(ruta(f"M{rx} 22 L{rx} 36", s="#dc2626", sw=2.0))
    f += cr5(OLALLA166, 62, 94, 58, boca="aberta") + [elipse(55, 56, 3.6, 2.4, f="#ef4444bb"), elipse(69, 56, 3.6, 2.4, f="#ef4444bb")]
    f += cr5(UXIA166, 104, 94, 56, man_e=(80, 68), boca="o", ollos="grandes") + [rrect(64, 66, 26, 6, 2, f="#c48a4a", s=LIÑA, sw=1.1)]
    return f


def conto_166_s2_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # papel grande: raias azuis separadas arriba vs vermellas moi xuntas abaixo!
    f += [rrect(52, 22, 56, 42, 2, f=BRANCO, s=LIÑA, sw=1.5)]
    for rx in (62, 80, 98):
        f.append(ruta(f"M{rx} 28 L{rx} 39", s="#2563eb", sw=2.4))
    for rx in (59, 66, 73, 80, 87, 94, 101):
        f.append(ruta(f"M{rx} 46 L{rx} 58", s="#dc2626", sw=2.2))
    f += cr5(OLALLA166, 34, 95, 58, man_d=(56, 52), boca="aberta", ollos="risa")
    f += cr5(UXIA166, 128, 95, 58, boca="sorriso")
    return f


def conto_166_s2_7():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + [rrect(72, 72, 62, 12, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    f += adulta(AVO123, 104, 94, 78, ((92, 60), (90, 70)), ((116, 60), (118, 70)), cadeira=(104, 80), boca="aberta", ollos="risa")
    cx, cy, e = cabeza_de(104, 94, 78)
    f += bigote(cx, cy, e, "#cbd5e1")
    f += cr5(OLALLA166, 54, 94, 58, man_d=(84, 60), boca="o") + [rrect(72, 56, 26, 6, 2, f="#c48a4a", s=LIÑA, sw=1.1)]
    return f


def conto_166_s2_8():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a")
    f += adulta(AVO123, 104, 94, 82, ((92, 58), (90, 68)), ((116, 58), (118, 68)), mira=(0, -.6), boca="sorriso")
    cx, cy, e = cabeza_de(104, 94, 82)
    f += bigote(cx, cy, e, "#cbd5e1")
    # billete de autobús asomando do peto do chaleco!
    f += [rrect(108, 62, 10, 12, 1, f="#fef08a", s=LIÑA, sw=1.0)]
    f += cr5(OLALLA166, 48, 94, 58, man_d=(80, 64), boca="recta")
    return f


# ============================================================ 167 · A postura da árbore
def conto_167_s3_1():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68) + [rrect(24, 84, 42, 12, 4, f="#f5c443", s=LIÑA, sw=1.3)]
    f += cr5(SABRINA167, 106, 95, 76, man_e=(94, 24), man_d=(118, 24), pe_e=(106, 94), pe_d=(116, 78), boca="sorriso", brazos="arriba")
    f += cr5_s(BIEITO167, 46, 90, 54, boca="o", ollos="grandes")
    return f


def conto_167_s3_2():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += cr5(SABRINA167, 108, 95, 76, man_e=(96, 24), man_d=(120, 24), pe_e=(108, 94), pe_d=(118, 78), boca="sorriso", brazos="arriba")
    f += cr5(BIEITO167, 48, 95, 58, inclina=10, pe_e=(44, 94), pe_d=(60, 82), boca="o")
    return f


def conto_167_s3_3():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += cr5(SABRINA167, 108, 95, 74, man_e=(88, 62), man_d=(128, 62), pe_d=(122, 82), boca="sorriso")
    f += cr5_s(BIEITO167, 44, 95, 56, boca="recta") + lua_pano(72, 95, 22, ollos="abertos")
    return f


def conto_167_s3_4():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += cr5(BIEITO167, 56, 88, 58, man_e=(44, 30), man_d=(68, 30), boca="o", brazos="arriba")
    f += cr5(SABRINA167, 114, 95, 74, man_e=(96, 52), boca="sorriso") + mh((96, 52), SABRINA167["pel"], 3.2)
    return f


def conto_167_s3_5():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += [elipse(118, 28, 9, 9, f=BRANCO, s=LIÑA, sw=1.4), ruta("M118 28 L118 22 M118 28 L123 28", s=LIÑA, sw=1.1)]
    f += [rrect(16, 48, 32, 22, 2, f="#bae6fd", s=LIÑA, sw=1.3), elipse(32, 59, 5, 3, f="#f97316")]
    f += cr5(SABRINA167, 108, 95, 72, mira=(1, -.6), pe_d=(118, 78), boca="sorriso")
    f += cr5(BIEITO167, 54, 95, 56, inclina=-10, man_e=(34, 62), man_d=(74, 62), boca="o")
    return f


def conto_167_s3_6():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    # cadro coa mazá vermella!
    f += [rrect(18, 34, 24, 24, 2, f=BRANCO, s="#92400e", sw=1.8), elipse(30, 47, 6.2, 5.8, f="#e2574c")]
    f += cr5(BIEITO167, 68, 95, 60, man_e=(56, 36), man_d=(80, 36), pe_e=(68, 94), pe_d=(78, 80), mira=(-1, -.2), boca="sorriso", brazos="arriba")
    f += cr5(SABRINA167, 122, 95, 72, boca="o", ollos="grandes") + lua_pano(144, 95, 20, ollos="abertos")
    return f


def conto_167_s3_7():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += [rrect(18, 34, 24, 24, 2, f=BRANCO, s="#92400e", sw=1.8), elipse(30, 47, 6.2, 5.8, f="#e2574c")]
    f += cr5(BIEITO167, 68, 95, 58, man_e=(56, 36), man_d=(80, 36), pe_e=(68, 94), pe_d=(78, 80), mira=(-1, -.2), boca="aberta", ollos="risa", brazos="arriba")
    f += cr5(SABRINA167, 118, 95, 74, man_e=(106, 24), man_d=(130, 24), pe_e=(118, 94), pe_d=(128, 78), mira=(-1, -.2), boca="aberta", ollos="risa", brazos="arriba")
    return f


def conto_167_s3_8():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA167, 108, 95, 82, ((94, 42), (94, 24)), ((122, 42), (122, 24)), pe_e=(108, 94), pe_d=(120, 78), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(108, 95, 82)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += cr5(BIEITO167, 50, 95, 58, boca="recta") + [elipse(44, 58, 3.6, 2.4, f="#ef4444bb"), elipse(56, 58, 3.6, 2.4, f="#ef4444bb")]
    return f


# ============================================================ 168 · O soño do elefante
def conto_168_s4_1():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68) + [rrect(32, 60, 96, 32, 3, f="#93c5fd", s=LIÑA, sw=1.5)]
    f += cr5_s(FIZ168, 78, 86, 56, boca="recta", ollos="pechados")
    f += [rrect(88, 68, 22, 14, 1.5, f=BRANCO, s="#2563eb", sw=1.4)]
    return f


def conto_168_s4_2():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68) + [rrect(28, 66, 104, 26, 3, f="#93c5fd", s=LIÑA, sw=1.5)]
    f += [rrect(36, 58, 26, 12, 4, f=BRANCO, s=LIÑA, sw=1.2)]
    # Fiz tumbado ao revés cos pés na almofada!
    f += [ruta("M54 68 L104 68", s="#3b82f6", sw=12), elipse(112, 66, 9, 8.5, f=FIZ168["pel"], s=LIÑA, sw=1.4),
          ruta("M48 64 L54 68", s="#f6c39a", sw=5)]
    f += [rrect(86, 86, 18, 8, 1, f=BRANCO, s="#2563eb", sw=1.1)]
    return f


def conto_168_s4_3():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68)
    # 3 debuxos en fila: bañeira, cepillo e libro + reloxo
    f += [rrect(34, 24, 92, 28, 2, f=BRANCO, s=LIÑA, sw=1.4),
          rrect(42, 34, 18, 10, 3, f="#bae6fd", s=LIÑA, sw=.9),
          rrect(72, 36, 18, 4, 1, f="#4ade80", s=LIÑA, sw=.9),
          rrect(100, 30, 18, 14, 1, f="#f5c443", s=LIÑA, sw=.9)]
    f += cr5(FIZ168, 80, 95, 58, man_d=(92, 54), boca="sorriso")
    return f


def conto_168_s4_4():
    f = cuarto("#334155", "#64748b", "#1e293b", y=68) + [rrect(118, 18, 28, 34, 2, f="#fef08a", s=LIÑA, sw=1.4)]
    f += [rrect(32, 64, 78, 28, 3, f="#93c5fd", s=LIÑA, sw=1.4), elipse(48, 66, 9, 8.5, f=FIZ168["pel"], s=LIÑA, sw=1.3)]
    f += [rrect(106, 84, 18, 10, 2, f="#e2574c", s=LIÑA, sw=1.1)] + lua_pano(136, 94, 20, ollos="abertos")
    return f


def conto_168_s4_5():
    f = cuarto("#fef3c7", "#d8b384", "#a88052", y=68) + [rrect(28, 68, 94, 24, 3, f="#93c5fd", s=LIÑA, sw=1.4)]
    # nube de soño cun elefante nun trineo con xeados rosas!
    f += [elipse(84, 28, 38, 18, f=BRANCO, s="#94a3b8", sw=1.3),
          elipse(78, 28, 10, 8, f="#94a3b8", s=LIÑA, sw=1.0), ruta("M88 26 Q94 26 92 34", s="#94a3b8", sw=3.0),
          elipse(102, 22, 4.5, 4.5, f="#f472b6"), ruta("M66 38 L98 38", s="#7a4c21", sw=2.4)]
    f += cr5_s(FIZ168, 72, 86, 54, man_e=(56, 48), man_d=(88, 48), boca="aberta", ollos="risa", brazos="arriba")
    return f


def conto_168_s4_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(68, 56, 24, 16, 1.5, f=BRANCO, s="#2563eb", sw=1.3), elipse(80, 64, 5, 4, f="#94a3b8")]
    f += cr5(FIZ168, 48, 95, 56, man_e=(36, 62), man_d=(60, 62), boca="aberta", ollos="risa")
    f += adulta(MAMA168, 124, 95, 80, ((112, 58), (110, 68)), ((136, 58), (138, 68)), boca="sorriso")
    return f


def conto_168_s4_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += adulta(PAPA168, 108, 95, 82, ((96, 58), (94, 68)), ((120, 58), (122, 68)), boca="o", ollos="pechados")
    cx, cy, e = cabeza_de(108, 95, 82)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += cr5(FIZ168, 46, 95, 58, man_e=(36, 74), man_d=(78, 66), boca="recta")
    return f


def conto_168_s4_8():
    f = cuarto("#e2e8f0", "#cbd5e1", "#94a3b8", y=68) + [rrect(44, 62, 96, 30, 3, f="#93c5fd", s=LIÑA, sw=1.4)]
    f += [elipse(132, 22, 8, 8, f=BRANCO, s=LIÑA, sw=1.2), ruta("M132 22 L132 16 M132 22 L136 22", s=LIÑA, sw=1.0)]
    f += adulta(PAPA168, 108, 90, 74, ((96, 58), (88, 66)), ((120, 58), (124, 66)), cadeira=(108, 76), boca="sorriso")
    cx, cy, e = cabeza_de(108, 90, 74)
    f += franxa(cx, cy, e, "#4a2c1a")
    # polbo debuxado no caderno
    f += [rrect(72, 62, 22, 16, 1.5, f=BRANCO, s="#2563eb", sw=1.2), elipse(83, 68, 4, 4, f="#ec4899")]
    f += cr5(FIZ168, 34, 95, 58, man_e=(18, 60), man_d=(50, 60), boca="aberta", ollos="risa")
    return f


# ============================================================ 169 · A balanza de Icía
def conto_169_s1_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22) + balanza_m(80, 52, 0)
    f += cr5(ICIA169, 44, 95, 58, man_e=(28, 62), man_d=(62, 62), boca="sorriso")
    f += [elipse(24, 58, 9, 5, f="#4ade80", s=LIÑA, sw=1.0)] + castana(64, 62, 3.2)
    return f


def conto_169_s1_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += balanza_m(80, 54, 10, esq=[castana(0, 0, 3.2)], dta=[[elipse(0, -1, 10, 5.2, f="#4ade80", s=LIÑA, sw=1.0)]])
    f += cr5(ICIA169, 32, 95, 56, boca="o", ollos="grandes") + lua_pano(136, 95, 22, ollos="abertos")
    return f


def conto_169_s1_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += balanza_m(80, 54, 12, esq=[[elipse(0, -2, 8, 5, f="#64748b", s=LIÑA, sw=1.0)]], dta=[[elipse(0, -1, 8, 3, f=BRANCO, s=LIÑA, sw=.9)]])
    f += cr5(ICIA169, 32, 95, 56, man_d=(52, 66), boca="aberta", ollos="risa")
    f += lua_pano(132, 95, 22, ollos="abertos")
    return f


def conto_169_s1_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += adulta(MESTRA121, 118, 95, 82, ((102, 56), (92, 60)), ((132, 56), (140, 60)), boca="sorriso")
    cx, cy, e = cabeza_de(118, 95, 82)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    f += [rrect(82, 52, 16, 10, 2, f="#fde047", s=LIÑA, sw=1.1), elipse(142, 60, 4.5, 3.5, f="#64748b", s=LIÑA, sw=1.0)]
    f += cr5(ICIA169, 44, 95, 58, boca="recta", brazos="detras")
    return f


def conto_169_s1_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22) + [elipse(106, 70, 4.5, 3.5, f="#64748b")]
    f += cr5(ICIA169, 58, 95, 58, man_e=(48, 66), man_d=(68, 66), boca="o") + [rrect(49, 62, 18, 10, 2, f="#fde047", s=LIÑA, sw=1.1)]
    f += adulta(MESTRA121, 128, 95, 80, ((116, 58), (114, 68)), ((140, 58), (142, 68)), boca="sorriso")
    cx, cy, e = cabeza_de(128, 95, 80)
    f += armazon_lentes(cx, cy, e, "#d8342c")
    return f


def conto_169_s1_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += balanza_m(80, 54, 12, esq=[[elipse(0, -2, 5.2, 4.0, f="#64748b")]], dta=[[rrect(-8, -4, 16, 9, 2, f="#fde047", s=LIÑA, sw=1.0)]])
    f += cr5(ICIA169, 34, 95, 58, man_e=(22, 46), man_d=(46, 46), boca="aberta", ollos="risa", brazos="arriba")
    return f


def conto_169_s1_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + [rrect(32, 62, 34, 32, 2, f="#c8925a", s=LIÑA, sw=1.4)]
    f += adulta(PAPA169, 118, 95, 82, ((106, 58), (102, 68)), ((130, 58), (132, 68)), boca="sorriso")
    cx, cy, e = cabeza_de(118, 95, 82)
    f += bigote(cx, cy, e, "#4a2c1a")
    f += [rrect(94, 62, 11, 12, 2, f="#f59e0b", s=LIÑA, sw=1.1)]
    f += cr5(ICIA169, 76, 95, 58, boca="recta")
    return f


def conto_169_s1_8():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # caixa enorme sobre a cabeza de Icía vs papá suando co bote de mel xigante!
    f += cr5(ICIA169, 46, 95, 58, man_d=(46, 44), boca="aberta", ollos="risa") + [rrect(26, 20, 40, 28, 2, f="#c8925a", s=LIÑA, sw=1.4)]
    f += adulta(PAPA169, 118, 95, 82, ((104, 58), (102, 66)), ((132, 58), (134, 66)), boca="triste")
    cx, cy, e = cabeza_de(118, 95, 82)
    f += bigote(cx, cy, e, "#4a2c1a")
    f += [rrect(104, 58, 28, 24, 3, f="#f59e0b", s=LIÑA, sw=1.4)]
    return f


# ============================================================ 170 · As castañas de Anxo
def conto_170_s2_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 84, 22)
    # 3 montóns desiguais
    for i in range(6): f += castana(52 + (i % 3) * 5, 70 - (i // 3) * 4)
    for i in range(4): f += castana(78 + (i % 2) * 5, 70 - (i // 2) * 4)
    f += castana(106, 70) + castana(112, 70)
    f += cr5(ANXO170, 32, 95, 56, boca="aberta", ollos="risa") + cr5(MARTINO132, 130, 95, 56, boca="triste")
    return f


def conto_170_s2_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 84, 22)
    for i in range(8): f += castana(52 + i * 7, 70)
    f += cr5(ANXO170, 40, 95, 56, man_d=(66, 68), boca="o") + cr5(XIANA128, 126, 95, 56, boca="aberta", ollos="risa")
    return f


def conto_170_s2_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 76, 22)
    f += [rrect(52, 22, 56, 36, 2, f=BRANCO, s=LIÑA, sw=1.4)] + grupo_5(60, 28, 5)
    f += cr5(ANXO170, 38, 95, 56, boca="recta") + lua_pano(136, 95, 22, ollos="abertos")
    return f


def conto_170_s2_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # 3 columnas exactas: 12 (5+5+2), 10 (5+5), 2!
    f += [rrect(44, 16, 72, 46, 2, f=BRANCO, s=LIÑA, sw=1.5)]
    f += grupo_5(50, 22, 12) + grupo_5(50, 36, 10) + grupo_5(50, 50, 2)
    f += cr5(ANXO170, 28, 95, 56, boca="o") + cr5(MARTINO132, 134, 95, 56, man_e=(76, 54), boca="triste")
    return f


def conto_170_s2_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 84, 22)
    for i in range(4): f += castana(54 + i * 6, 70) + castana(88 + i * 6, 70)
    f += cr5(ANXO170, 34, 95, 56, man_d=(84, 68), boca="sorriso") + cr5(MARTINO132, 128, 95, 56, boca="aberta", ollos="risa")
    return f


def conto_170_s2_6():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # 3 columnas IGUAIS de 8 raias e 3 montóns de 8 castañas!
    f += [rrect(44, 14, 72, 44, 2, f=BRANCO, s=LIÑA, sw=1.5)]
    f += grupo_5(52, 18, 8) + grupo_5(52, 31, 8) + grupo_5(52, 44, 8)
    for gx in (42, 80, 118):
        for i in range(8):
            f += castana(gx - 9 + (i % 4) * 6, 92 - (i // 4) * 5)
    f += cr5(ANXO170, 22, 95, 52, boca="aberta", ollos="risa") + cr5(XIANA128, 138, 95, 52, boca="aberta", ollos="risa")
    return f


def conto_170_s2_7():
    f = cuarto("#f7efe1", "#e0caa7", "#a88356", y=68)
    f += adulta(PAPA170, 96, 95, 82, ((84, 58), (82, 68)), ((108, 58), (110, 68)), boca="triste")
    cx, cy, e = cabeza_de(96, 95, 82)
    f += franxa(cx, cy, e, "#4a2c1a")
    for mx, my in [(90, 56), (98, 60), (102, 54), (94, 64)]:
        f.append(elipse(mx, my, 1.8, 1.5, f="#d4a35a"))
    f += cr5(ANXO170, 42, 95, 56, man_d=(82, 60), boca="aberta", ollos="risa")
    f += adulta(AVOA170, 134, 95, 78, ((124, 58), (122, 68)), ((144, 58), (146, 68)), boca="sorriso")
    return f


def conto_170_s2_8():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += [rrect(58, 22, 36, 26, 1.5, f=BRANCO, s=LIÑA, sw=1.3), ruta("M66 28 L66 42 M76 28 L76 42 M86 28 L86 42", s="#e2574c", sw=2.4)]
    f += adulta(PAPA170, 122, 95, 82, ((110, 58), (108, 68)), ((134, 58), (136, 68)), mandil=BRANCO, boca="triste")
    cx, cy, e = cabeza_de(122, 95, 82)
    f += franxa(cx, cy, e, "#4a2c1a")
    f += cr5(ANXO170, 34, 95, 56, man_d=(56, 48), boca="aberta", ollos="risa")
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "166_s2": ("Uxía escoita o peito de Olalla co tubo.", "Funil de cociña na barriga de Olalla.",
               "Cruz de xiz no peito de Olalla.", "Raias azuis separadas no papel.",
               "Raias vermellas moi xuntas tras correr.", "Comparación de raias azuis e vermellas.",
               "Escoitan o corazón do avó co tubo.", "Billete de autobús no peto do chaleco."),
    "167_s3": ("Sabrina firme e Bieito caendo no coxín.", "Bieito imita o pé de Sabrina.",
               "Sabrina xira o nocello e Bieito observa.", "Bieito de puntiñas e Sabrina conta tres.",
               "Reloxo na parede e peixe no acuario.", "Bieito firme mirando o cadro da mazá.",
               "Os dous na postura da árbore mirando a mazá.", "Papá árbore e Bieito con cara de mazá."),
    "168_s4": ("Fiz sentado co caderno en branco.", "Fiz ao revés cos pés na almofada.",
               "Tres pasos da noite: bañeira, cepillo e libro.", "Fiz tapado mirando a fenda de sol.",
               "Elefante nun trineo vendendo xeados rosas.", "Fiz conta o soño co caderno aberto.",
               "Papá bocexando e Fiz mandándoo á cama.", "Papá debuxa un polbo no caderno."),
    "169_s1": ("Icía coa folla grande e a castaña.", "Baixa a castaña e sobe a folla.",
               "Pedra abaixo e pluma arriba con Lúa.", "Esponxa amarela e pedriña.",
               "Icía aperta a esponxa coas dúas mans.", "Baixa a pedriña e sobe a esponxa.",
               "Caixa grande e bote pequeno de mel.", "Caixa na cabeza de Icía e papá suando."),
    "170_s2": ("Tres montóns desiguais de castañas.", "Anxo confundido contando as castañas.",
               "Grupo de cinco raias no papel.", "Tres columnas: doce, dez e dúas.",
               "Anxo pasa castañas ao montón de Martiño.", "Tres montóns iguais de oito castañas.",
               "Migas no xersei verde de papá.", "Tres raias engadidas para papá."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
