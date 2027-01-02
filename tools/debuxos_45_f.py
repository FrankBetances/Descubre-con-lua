#!/usr/bin/env python3
"""Láminas dos contos 146 a 150 (de 4 a 5 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh
from debuxos_02_e import sol_grande
from debuxos_23_a import bigote, molinillo
from debuxos_45_a import cr4, cr4_s, lua_pano
from debuxos_45_c import HUGO131
from debuxos_45_e import LIA142, UXIA141

# ------------------------------------------------------------ personaxes
PAPA146 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#4a2c1a", roupa="#60a5fa", pantalon="#334155", zapatos="#7a4c21")
UXIA147 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#4a2c1a", roupa="#f5c443", pantalon="#3c5a80", zapatos="#5a3a2a")
PAPA147 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#e8bd55", roupa="#f7f3e3", mandil="#3f9a5e", pantalon="#334155", zapatos="#3f2b1e")
TELMO148 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#6e4426", roupa="#4b9c5c", pantalon="#334155", zapatos="#5a3a2a")
TENDEIRO = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#9ca3af", roupa="#f7f3e3", mandil="#1f2937", pantalon="#334155", zapatos="#3f2b1e")
PAPA148 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#c2531f", roupa="#94a3b8", pantalon="#334155", zapatos="#3f2b1e")
ALBA149 = dict(pel="#f6c39a", pelo="trenzas", cor_pelo="#c2531f", lazo="#ffd23f", roupa="#f97316", pantalon="#3c5a80", zapatos="#3f2b1e")
AVOA149 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#e2e8f0", roupa="#f7f3e3", pantalon="#4b5563", zapatos="#3f2b1e", gorro="#2f6fc4")
RAMIRO = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#1f1a1a", roupa="#f7f3e3", chaleco="#3f7a4d", pantalon="#2c553b", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def matrioska(x, y, t=1.0, cor="#e2574c"):
    return poner([elipse(0, 0, 5.2, 7.6, f=cor, s=LIÑA, sw=1.1),
                  elipse(0, -6.2, 3.8, 3.8, f="#fde68a", s=LIÑA, sw=1.0),
                  elipse(0, 1.5, 3.2, 3.6, f="#fef3c7")], e=t, dx=x, dy=y)


def brocoli(x, y, t=1.0):
    return poner([rrect(-2.4, 0, 4.8, 7.5, 1, f="#86efac", s=LIÑA, sw=.9),
                  elipse(-3.2, -2, 4.0, 3.6, f="#15803d", s=LIÑA, sw=.9),
                  elipse(3.2, -2, 4.0, 3.6, f="#16a34a", s=LIÑA, sw=.9),
                  elipse(0, -4.5, 4.4, 3.8, f="#22c55e", s=LIÑA, sw=.9)], e=t, dx=x, dy=y)


def moeda(x, y, r=3.0):
    return [elipse(x, y, r, r, f="#f5c443", s="#b45309", sw=1.0)]


def amorodo(x, y, t=1.0):
    return poner([poli([(-3.6, -2), (3.6, -2), (0, 5)], f="#e2574c", s=LIÑA, sw=.9),
                  ruta("M-2.5 -2 L0 -4.5 L2.5 -2", s="#16a34a", sw=1.4)], e=t, dx=x, dy=y)


def maza_v(x, y, t=1.0):
    return poner([elipse(0, 0, 4.0, 3.8, f="#4ade80", s=LIÑA, sw=.9),
                  ruta("M0 -3.6 L1 -6.2", s="#713f12", sw=1.1)], e=t, dx=x, dy=y)


def corvo(x, y, t=1.0, espello=False, alga=False, peixe=False, voando=False):
    f = [elipse(0, 2, 7.2, 5.2, f="#1e293b", s=LIÑA, sw=1.2),
         ruta("M4 0 Q8 -6 7 -11", s="#1e293b", sw=4.6),
         elipse(7.2, -12, 3.2, 2.8, f="#1e293b", s=LIÑA, sw=1.0),
         poli([(9.8, -12.6), (14.5, -11.4), (9.8, -10.4)], f="#eab308"),
         elipse(8.0, -12.6, .7, .7, f="#4ade80")]
    if alga:
        f.append(ruta("M14 -11 Q20 -6 17 2", s="#16a34a", sw=2.4))
    if peixe:
        f.append(elipse(15, -11, 3.6, 1.8, f="#cbd5e1", s=LIÑA, sw=.7))
    if voando:
        f += [poli([(-2, 0), (-15, -12), (-4, -8)], f="#0f172a", s=LIÑA, sw=1.0),
              poli([(0, -1), (10, -15), (6, -5)], f="#0f172a", s=LIÑA, sw=1.0)]
    else:
        f.append(ruta("M-2 7 L-3 12 M2 7 L3 12", s="#0f172a", sw=1.5))
    return poner(f, e=t, dx=x, dy=y, espello=espello)


def gaivota_p(x, y, t=1.0, voando=False, cabeza_baixo=False):
    if cabeza_baixo:
        return poner([elipse(0, 0, 7.2, 4.6, f=BRANCO, s=LIÑA, sw=1.2),
                      poli([(-6, 0), (-14, -4), (-11, 3)], f=BRANCO, s=LIÑA, sw=1.0),
                      ruta("M6 2 L8 10", s="#f59e0b", sw=1.4)], e=t, dx=x, dy=y)
    if voando:
        return [ruta(f"M{x-10*t} {y-2*t} Q{x-5*t} {y-8*t} {x} {y} Q{x+5*t} {y-8*t} {x+10*t} {y-2*t}", s="#64748b", sw=2.2)]
    return poner([elipse(0, 0, 6.4, 4.0, f=BRANCO, s=LIÑA, sw=1.2),
                  elipse(4.8, -4, 3.0, 2.8, f=BRANCO, s=LIÑA, sw=1.1),
                  poli([(7.6, -4.2), (10.8, -3.2), (7.6, -2.2)], f="#f59e0b"),
                  elipse(5.4, -4.5, .7, .7, f=NEGRO),
                  ruta("M-1.5 3.8 L-2 8 M1.5 3.8 L2 8", s="#f59e0b", sw=1.2)], e=t, dx=x, dy=y)


def cangrexo(x, y, t=1.0, pinzas_alto=False):
    f = [elipse(0, 0, 7.2, 4.6, f="#dc2626", s=LIÑA, sw=1.2),
         elipse(-2.5, -5.2, 1.1, 1.1, f=NEGRO), elipse(2.5, -5.2, 1.1, 1.1, f=NEGRO),
         ruta("M-6 2 L-10 5 M-5 3.5 L-8 7 M6 2 L10 5 M5 3.5 L8 7", s="#991b1b", sw=1.2)]
    if pinzas_alto:
        f += [elipse(-8, -7, 3.4, 2.6, f="#dc2626", s=LIÑA, sw=1.0), elipse(8, -7, 3.4, 2.6, f="#dc2626", s=LIÑA, sw=1.0)]
    else:
        f += [elipse(-10, -1, 3.4, 2.6, f="#dc2626", s=LIÑA, sw=1.0), elipse(10, -1, 3.4, 2.6, f="#dc2626", s=LIÑA, sw=1.0)]
    return poner(f, e=t, dx=x, dy=y)


# ============================================================ 146 · As bonecas rusas
def conto_146_s2_1():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr4(LIA142, 54, 95, 48, boca="triste")
    f += cr4(HUGO131, 102, 95, 68, man_e=(86, 62), mira=(-1, .2), boca="sorriso")
    f += [rrect(76, 60, 14, 7, 2, f="#fef3c7", s=LIÑA, sw=1.1)]
    return f


def conto_146_s2_2():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 84, 22)
    # EXACTAMENTE 5 matrioskas de maior a menor!
    for i, (mx, t, cor) in enumerate([(48, .55, "#4ade80"), (62, .72, "#38bdf8"), (78, .92, "#f5c443"), (96, 1.15, "#f97316"), (116, 1.4, "#e2574c")]):
        f += matrioska(mx, 72 - t * 6, t, cor)
    f += cr4(LIA142, 26, 95, 56, man_d=(46, 66), boca="aberta", ollos="risa") + lua_pano(142, 95, 22, ollos="abertos")
    return f


def conto_146_s2_3():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68) + mesa(80, 95, 84, 22)
    f += matrioska(52, 68, .58, "#4ade80") + matrioska(112, 62, 1.45, "#e2574c")
    f += cr4(LIA142, 82, 95, 56, man_d=(82, 62), boca="o", ollos="grandes") + matrioska(82, 62, .95, "#f5c443")
    return f


def conto_146_s2_4():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    f += cr4(HUGO131, 40, 95, 68, boca="sorriso")
    f += cr4(LIA142, 82, 95, 54, boca="aberta", ollos="risa")
    # bebé gateando con pixama amarelo
    f += [rrect(112, 80, 18, 11, 5, f="#f5c443", s=LIÑA, sw=1.2), elipse(108, 79, 6.2, 5.8, f="#f6c39a", s=LIÑA, sw=1.2)]
    return f


def conto_146_s2_5():
    f = cuarto("#f6f0e1", "#dfcfa9", "#a89262", y=68)
    # fila de 4 zapatos de pequeno a grande
    f += [elipse(26, 90, 4.2, 2.5, f="#f472b6", s=LIÑA, sw=1.0),
          elipse(48, 89, 7.2, 3.6, f="#3b82f6", s=LIÑA, sw=1.1),
          elipse(78, 88, 9.5, 4.2, f="#7e22ce", s=LIÑA, sw=1.2),
          elipse(116, 86, 15.0, 6.5, f="#7a4c21", s=LIÑA, sw=1.4)]
    f += adulta(PAPA146, 136, 95, 74, ((124, 62), (118, 78)), ((146, 62), (148, 70)), cadeira=(136, 80), boca="aberta", ollos="risa")
    return f


def conto_146_s2_6():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a") + [rrect(118, 44, 42, 26, 1, f="#b9773f", s=LIÑA, sw=1.4)]
    # Lúa xunto ao caracol pequeno, e can enorme asomando pola valla!
    f += [elipse(38, 90, 4.2, 3.4, f="#c48a4a", s=LIÑA, sw=.9)]
    f += lua_pano(66, 92, 28, ollos="abertos")
    f += [elipse(132, 42, 16, 13, f="#7a4c21", s=LIÑA, sw=1.5), elipse(124, 38, 4, 8, f="#5c3415"), elipse(140, 38, 4, 8, f="#5c3415"),
          elipse(127, 41, 1.8, 1.8, f=NEGRO), elipse(137, 41, 1.8, 1.8, f=NEGRO), elipse(132, 46, 3.2, 2.2, f=NEGRO)]
    f += lua_pano(104, 94, 16, pose="durmida", ollos="grandes")
    return f


def conto_146_s2_7():
    f = fondo("#cfe9fa") + chao(66, "#85c26f", "#5e9c4a")
    f += [rrect(86, 0, 44, 94, 2, f="#7a4c21", s=LIÑA, sw=1.6), elipse(108, 6, 56, 22, f="#4f9b5e")]
    f += adulta(PAPA146, 60, 94, 52, ((52, 70), (50, 76)), ((68, 70), (70, 76)), mira=(1, -.8), boca="o", ollos="grandes")
    f += cr4(LIA142, 26, 94, 42, man_d=(46, 68), mira=(1, -.6), boca="aberta", ollos="risa")
    return f


# ============================================================ 147 · O brócoli de Uxía
def conto_147_s3_1():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 72, 22) + brocoli(80, 62, 1.7)
    f += cr4(UXIA147, 38, 95, 58, boca="sorriso")
    f += adulta(PAPA147, 126, 95, 82, ((114, 58), (110, 68)), ((138, 58), (140, 68)), mira=(-1, .2), boca="triste")
    return f


def conto_147_s3_2():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 86, 22)
    # EXACTAMENTE 12 arboriñas de brócoli!
    for i in range(12):
        bx = 46 + (i % 6) * 13
        by = 62 if i < 6 else 70
        f += brocoli(bx, by, .52)
    f += cr4(UXIA147, 26, 95, 56, man_d=(44, 66), boca="sorriso")
    f += adulta(PAPA147, 134, 95, 82, ((122, 46), (126, 36)), ((146, 46), (142, 36)), mira=(-1, .2), boca="o", ollos="grandes")
    return f


def conto_147_s3_3():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    f += [rrect(58, 60, 48, 34, 2, f="#cbd5e1", s=LIÑA, sw=1.4), rrect(68, 56, 28, 12, 3, f="#94a3b8", s=LIÑA, sw=1.2)]
    f += brocoli(76, 56, .6) + brocoli(88, 56, .6) + [ruta("M82 40 L82 54", s="#38bdf8", sw=2.4)]
    f += cr4(UXIA147, 40, 88, 54, man_d=(68, 56), boca="sorriso")
    f += adulta(PAPA147, 126, 95, 82, ((114, 58), (110, 68)), ((138, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    f += lua_pano(22, 95, 22, ollos="abertos", cabeza=8)
    return f


def conto_147_s3_4():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22)
    f += brocoli(74, 66, .8) + brocoli(82, 62, .9) + brocoli(88, 66, .8)
    f += cr4(UXIA147, 36, 95, 58, man_d=(68, 66), boca="sorriso")
    f += adulta(PAPA147, 126, 95, 78, ((112, 60), (108, 70)), ((138, 60), (140, 70)), cadeira=(124, 80), mira=(-1, .2), boca="o", ollos="grandes")
    return f


def conto_147_s3_5():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22) + brocoli(66, 62, 1.5)
    f += [rrect(94, 54, 22, 18, 3, f="#3b82f6", s=LIÑA, sw=1.3)]
    f += cr4(UXIA147, 34, 95, 58, man_d=(54, 64), boca="aberta", ollos="risa")
    f += adulta(PAPA147, 130, 95, 82, ((118, 56), (124, 38)), ((142, 58), (144, 68)), mira=(-1, .1), boca="o")
    return f


def conto_147_s3_6():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(56, 95, 62, 22)
    f += [rrect(112, 56, 22, 16, 2, f="#3b82f6", s=LIÑA, sw=1.3)]
    f += adulta(PAPA147, 128, 95, 82, ((114, 56), (112, 52)), ((140, 58), (142, 68)), mira=(-1, .1), boca="sorriso")
    f += cr4_s(UXIA147, 46, 95, 56, man_d=(68, 56), boca="o") + molinillo(70, 52, .68, xiro=24, rapido=True)
    return f


def conto_147_s3_7():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68) + mesa(80, 95, 76, 22)
    # 5 arboriñas xuntas nunha soa árbore no prato de papá!
    f += [elipse(94, 70, 14, 4.5, f=BRANCO, s=LIÑA, sw=1.1)]
    for dx, dy in [(-6, -4), (0, -6), (6, -4), (-3, -10), (3, -10)]:
        f += brocoli(94 + dx, 70 + dy, .52)
    f += cr4(UXIA147, 36, 95, 56, man_d=(78, 66), boca="aberta", ollos="risa")
    f += adulta(PAPA147, 126, 95, 82, ((112, 58), (108, 64)), ((138, 58), (140, 68)), mira=(-1, .1), boca="aberta", ollos="risa")
    return f


# ============================================================ 148 · As sete moedas de Telmo
def conto_148_s4_1():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + [rrect(20, 18, 120, 14, 2, f="#e2574c", s=LIÑA, sw=1.3)]
    f += [rrect(46, 58, 76, 36, 2, f="#b9773f", s=LIÑA, sw=1.4), rrect(78, 46, 26, 14, 2, f="#dc2626", s=LIÑA, sw=1.2)]
    f += amorodo(86, 52, .6) + amorodo(95, 52, .6)
    f += adulta(TENDEIRO, 108, 86, 74, ((96, 56), (92, 62)), ((120, 56), (124, 62)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(108, 86, 74)
    f += bigote(cx, cy, e, "#9ca3af")
    f += cr4(TELMO148, 38, 95, 58, man_d=(56, 62), mira=(1, 0), boca="recta")
    return f


def conto_148_s4_2():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + [rrect(36, 60, 96, 34, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    # EXACTAMENTE 7 moedas en fila!
    for i in range(7):
        f += moeda(46 + i * 10, 56, 3.2)
    f += cr4(TELMO148, 36, 95, 56, man_d=(54, 58), mira=(1, .1), boca="triste")
    f += adulta(TENDEIRO, 128, 86, 72, ((116, 56), (112, 62)), ((140, 56), (144, 62)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(128, 86, 72)
    f += bigote(cx, cy, e, "#9ca3af")
    return f


def conto_148_s4_3():
    f = cuarto("#fff5e6", "#d8b384", "#a88052", y=68)
    # cartel con mazá=1 moeda e amorodo=1 moeda
    f += [rrect(68, 22, 56, 34, 2, f="#fef3c7", s=LIÑA, sw=1.4)]
    f += maza_v(82, 32, .85) + moeda(106, 32, 3.2)
    f += amorodo(82, 46, .85) + moeda(106, 46, 3.2)
    f += cr4(TELMO148, 42, 95, 58, mira=(1, -.3), boca="o")
    return f


def conto_148_s4_4():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + [rrect(26, 60, 108, 34, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    # 2 mazás + 2 moedas; 4 amorodos + 4 moedas; 1 moeda solta!
    for mx in (38, 50):
        f += maza_v(mx, 50, .75) + moeda(mx, 59, 2.8)
    for ax in (70, 80, 90, 100):
        f += amorodo(ax, 50, .72) + moeda(ax, 59, 2.8)
    f += moeda(122, 59, 3.2)
    f += cr4(TELMO148, 80, 95, 56, man_e=(64, 58), man_d=(96, 58), boca="aberta", ollos="risa", brazos="arriba")
    return f


def conto_148_s4_5():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8") + [rrect(46, 62, 74, 32, 2, f="#b9773f", s=LIÑA, sw=1.4)]
    f += [rrect(62, 48, 16, 16, 2, f="#d4a35a", s=LIÑA, sw=1.1)]
    f += cr4(TELMO148, 40, 95, 58, man_d=(68, 58), boca="sorriso") + moeda(74, 58, 3.2)
    f += adulta(TENDEIRO, 114, 86, 74, ((102, 56), (78, 58)), ((126, 56), (130, 62)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(114, 86, 74)
    f += bigote(cx, cy, e, "#9ca3af")
    f += lua_pano(142, 95, 22, ollos="abertos", cabeza=-8)
    return f


def conto_148_s4_6():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8")
    f += adulta(PAPA148, 60, 95, 82, ((48, 58), (44, 68)), ((72, 58), (78, 68)), mira=(0, .1), boca="o")
    cx, cy, e = cabeza_de(60, 95, 82)
    f += franxa(cx, cy, e, "#c2531f")
    # botón azul na man de papá
    f += [elipse(80, 68, 4.2, 4.2, f="#2563eb", s=LIÑA, sw=1.1)]
    f += cr4(TELMO148, 28, 95, 56, man_d=(34, 66), boca="aberta", ollos="risa")
    f += adulta(TENDEIRO, 126, 95, 80, ((114, 58), (110, 64)), ((138, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(126, 95, 80)
    f += bigote(cx, cy, e, "#9ca3af")
    return f


def conto_148_s4_7():
    f = fondo("#cfe9fa") + chao(66, "#cbd5e1", "#94a3b8")
    f += adulta(PAPA148, 108, 95, 76, ((96, 60), (92, 62)), ((120, 60), (124, 68)), cadeira=(108, 80), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(108, 95, 76)
    f += franxa(cx, cy, e, "#c2531f")
    f += amorodo(90, 60, .85)
    f += cr4(TELMO148, 42, 95, 56, man_d=(68, 64), boca="aberta", ollos="risa") + moeda(70, 64, 3.0)
    return f


# ============================================================ 149 · Os prismáticos de Alba
def conto_149_s1_1():
    f = fondo("#b7dff7") + [rrect(0, 56, 160, 14, 0, f="#2f80c2")] + chao(68, "#d4a35a", "#92400e")
    f += [rrect(0, 58, 160, 4, 1, f="#7a4c21")]
    f += adulta(AVOA149, 44, 94, 80, ((32, 58), (30, 68)), ((56, 58), (64, 68)), mira=(1, .1), boca="triste")
    f += cr4(ALBA149, 80, 94, 56, man_e=(64, 68), man_d=(92, 72), mira=(1, 0), boca="o")
    return f


def conto_149_s1_2():
    f = fondo("#b7dff7") + chao(66, "#d4a35a", "#92400e")
    # pluma negra brillante na terra
    f += [ruta("M66 90 Q78 82 90 88 Q78 92 66 90 Z", f="#0f172a", s=LIÑA, sw=1.1)]
    f += adulta(RAMIRO, 126, 94, 82, ((112, 58), (94, 82)), ((138, 58), (140, 68)), mira=(-1, .2), boca="sorriso")
    cx, cy, e = cabeza_de(126, 94, 82)
    f += bigote(cx, cy, e, "#1f1a1a")
    f += cr4_s(ALBA149, 48, 94, 54, mira=(1, .2), boca="o", ollos="grandes")
    return f


def conto_149_s1_3():
    f = fondo("#b7dff7") + [poli([(108, 18), (160, 14), (160, 74), (104, 74)], f="#94a3b8", s=LIÑA, sw=1.3),
                            elipse(132, 40, 6, 4, f=BRANCO), elipse(144, 52, 5, 3, f=BRANCO)] + chao(70, "#d4a35a", "#92400e")
    f += corvo(76, 36, 1.0, alga=True, voando=True)
    f += cr4(ALBA149, 36, 94, 56, man_d=(56, 56), mira=(1, -.5), boca="o", ollos="grandes")
    f += adulta(AVOA149, 76, 94, 78, ((64, 58), (62, 68)), ((88, 58), (90, 68)), mira=(1, -.4), boca="o")
    return f


def conto_149_s1_4():
    f = fondo("#b7dff7") + [poli([(112, 18), (160, 14), (160, 74), (108, 74)], f="#94a3b8", s=LIÑA, sw=1.3)] + chao(70, "#d4a35a", "#92400e")
    # Alba conta tres pistas cos dedos!
    f += cr4(ALBA149, 48, 94, 58, man_e=(36, 56), man_d=(66, 56), mira=(1, -.2), boca="aberta", ollos="risa")
    f += mh((36, 56), ALBA149["pel"], 3.2)
    f += adulta(AVOA149, 84, 94, 78, ((72, 56), (76, 44)), ((96, 58), (98, 68)), mira=(1, -.2), boca="o")
    f += adulta(RAMIRO, 126, 94, 80, ((114, 58), (112, 68)), ((138, 58), (140, 68)), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(126, 94, 80)
    f += bigote(cx, cy, e, "#1f1a1a")
    return f


def conto_149_s1_5():
    f = fondo("#1e293b")
    # vista redonda coma prismáticos: corvo mariño nun niño de algas!
    f += [elipse(64, 42, 32, 30, f="#bae6fd", s="#334155", sw=4.0),
          elipse(96, 42, 32, 30, f="#bae6fd", s="#334155", sw=4.0),
          elipse(80, 54, 24, 9, f="#16a34a", s=LIÑA, sw=1.2)] + corvo(80, 48, 1.15)
    f += cr4(ALBA149, 80, 96, 44, man_e=(72, 74), man_d=(88, 74), mira=(0, -.3), boca="aberta", ollos="risa")
    return f


def conto_149_s1_6():
    f = fondo("#b7dff7") + chao(66, "#d4a35a", "#92400e") + [rrect(128, 54, 6, 40, 1, f="#7a4c21", s=LIÑA, sw=1.2)]
    f += gaivota_p(131, 48, .95)
    f += adulta(AVOA149, 44, 94, 80, ((34, 52), (40, 38)), ((54, 52), (48, 38)), mira=(1, -.1), boca="o")
    f += [rrect(36, 36, 16, 7, 2, f="#1f2937")]
    f += cr4(ALBA149, 88, 94, 56, boca="aberta", ollos="risa")
    f += lua_pano(114, 94, 20, ollos="abertos", cabeza=-8)
    return f


def conto_149_s1_7():
    f = fondo("#b7dff7") + chao(66, "#d4a35a", "#92400e")
    f += adulta(RAMIRO, 86, 94, 82, ((74, 56), (72, 36)), ((98, 58), (100, 68)), mira=(0, 0), boca="o")
    cx, cy, e = cabeza_de(86, 94, 82)
    f += bigote(cx, cy, e, "#1f1a1a")
    # correa marrón e segundos prismáticos colgando detrás!
    f += [ruta("M94 52 L106 72", s="#78350f", sw=2.6), rrect(100, 68, 16, 10, 2, f="#1f2937", s=LIÑA, sw=1.1)]
    f += cr4(ALBA149, 42, 94, 56, man_d=(68, 66), boca="aberta", ollos="risa")
    f += adulta(AVOA149, 134, 94, 78, ((124, 58), (126, 68)), ((144, 58), (142, 68)), boca="aberta", ollos="risa")
    return f


# ============================================================ 150 · Negriño o corvo mariño
def conto_150_s2_1():
    f = fondo("#bfe5fb") + sol_grande(134, 16, 8) + [rrect(0, 56, 160, 14, 0, f="#3a92c4")] + chao(68, "#f3d28f", "#c49a52")
    f += gaivota_p(94, 24, 1.25, voando=True)
    f += corvo(62, 80, 1.35)
    return f


def conto_150_s2_2():
    f = fondo("#bfe5fb") + [rrect(0, 54, 160, 14, 0, f="#3a92c4")] + chao(66, "#f3d28f", "#c49a52")
    # dous círculos na area
    f += [elipse(48, 84, 24, 9, f=None, s="#92400e", sw=2.0), elipse(112, 84, 24, 9, f=None, s="#92400e", sw=2.0)]
    f += gaivota_p(48, 78, 1.05) + cangrexo(80, 86, 1.05) + corvo(114, 78, 1.15)
    return f


def conto_150_s2_3():
    f = fondo("#bfe5fb") + [rrect(0, 54, 160, 16, 0, f="#3a92c4")] + chao(68, "#f3d28f", "#c49a52")
    f += [elipse(118, 86, 22, 8, f=None, s="#92400e", sw=1.8)]
    f += corvo(60, 62, 1.2, peixe=True) + cangrexo(106, 84, 1.1, pinzas_alto=True) + gaivota_p(136, 78, .95)
    return f


def conto_150_s2_4():
    f = fondo("#bfe5fb") + [rrect(0, 54, 160, 14, 0, f="#3a92c4")] + chao(66, "#f3d28f", "#c49a52")
    f += corvo(78, 44, 1.2, voando=True)
    f += gaivota_p(44, 48, 1.0) + cangrexo(116, 84, 1.05) + lua_pano(142, 92, 20, ollos="abertos")
    return f


def conto_150_s2_5():
    f = fondo("#bfe5fb") + [rrect(0, 54, 160, 14, 0, f="#3a92c4")] + chao(66, "#f3d28f", "#c49a52")
    f += [elipse(56, 86, 26, 9, f=None, s="#92400e", sw=2.0), elipse(104, 86, 26, 9, f=None, s="#92400e", sw=2.0)]
    f += corvo(80, 74, 1.2) + gaivota_p(34, 80, .95) + cangrexo(130, 84, .95)
    return f


def conto_150_s2_6():
    f = fondo("#bfe5fb") + [rrect(0, 52, 160, 22, 0, f="#3a92c4")] + chao(72, "#f3d28f", "#c49a52")
    # gaivota flotando co cu fóra da auga coma unha cortiza!
    f += gaivota_p(76, 62, 1.25, cabeza_baixo=True) + corvo(128, 70, 1.05, voando=True) + lua_pano(30, 92, 22, ollos="abertos")
    return f


def conto_150_s2_7():
    f = fondo("#bfe5fb") + [rrect(0, 52, 160, 12, 0, f="#3a92c4")] + chao(62, "#f3d28f", "#c49a52")
    # EXACTAMENTE 3 círculos na area!
    for cx in (36, 80, 124):
        f.append(elipse(cx, 84, 20, 8, f=None, s="#92400e", sw=2.0))
    f += corvo(80, 74, 1.15, voando=True) + cangrexo(124, 84, 1.1, pinzas_alto=True) + gaivota_p(36, 78, .95)
    return f


# ------------------------------------------------------------ rexistro
_NOTAS = {
    "146_s2": ("Lía a máis baixa xunto a Hugo alto.", "Cinco bonecas rusas de pequena a grande.",
               "A boneca do medio entre a pequena e a grande.", "Lía entre Hugo alto e o bebé.",
               "Catro zapatos de pequeno a grande.", "Lúa xunto ao caracol e o can grande.",
               "Papá pequeniño ao pé do carballo enorme."),
    "147_s3": ("O brócoli enteiro sobre a táboa.", "Doce arboriñas de brócoli repartidas.",
               "Uxía lava as arboriñas no escorredor.", "Xunta as arboriñas coma un crebacabezas.",
               "O brócoli recomposto xunto á pota.", "Uxía sopra o muíño lonxe do lume.",
               "Cinco arboriñas xuntas nunha soa no prato."),
    "148_s4": ("Telmo coas moedas ante a caixa de amorodos.", "Sete moedas en fila no mostrador.",
               "Cartel con mazá=1 moeda e amorodo=1 moeda.", "Dúas mazás, catro amorodos e unha moeda solta.",
               "O tendeiro dálle unha moeda de cambio.", "Papá atopa só un botón azul no peto.",
               "Papá come un amorodo coma un tesouro."),
    "149_s1": ("Alba e a avoa camiñan da man pola illa.", "Alba mira a pluma negra no sendeiro.",
               "O corvo mariño voa cunha alga no peteiro.", "Alba conta tres pistas cos dedos.",
               "Polos prismáticos vese o corvo no niño.", "A avoa mira e Lúa observa a gaivota.",
               "Os outros prismáticos colgan detrás do garda."),
    "150_s2": ("Pepa voa alto e Negriño mira as súas ás.", "Dous círculos na area feitos por Couto.",
               "Negriño sae da auga cun peixe no peteiro.", "Negriño levanta o voo batendo as ás.",
               "Negriño cunha pata en cada círculo.", "Pepa flota co cu para arriba coma cortiza.",
               "Tres círculos na area con Negriño de lado."),
}

ESCENAS = {f"conto_{k}_{i}": (globals()[f"conto_{k}_{i}"], nota)
           for k, notas in _NOTAS.items() for i, nota in enumerate(notas, 1)}
