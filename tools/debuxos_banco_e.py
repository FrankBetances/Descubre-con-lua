#!/usr/bin/env python3
"""Láminas dos contos soltos do banco: 084 e 089 (16 debuxos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas
from debuxos_02_b import cabeza_de
from debuxos_02_c import adulta as _adulta0, cuarto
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
ANTIA084 = dict(pel="#f6c39a", pelo="trenza", cor_pelo="#5c3824", roupa="#facc15", pantalon="#334155", zapatos="#3f2b1e")
AVOA084 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#cbd5e1", roupa="#a855f7", falda="#2563eb", zapatos="#3f2b1e")

TOME089 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#e8bd55", roupa="#38bdf8", pantalon="#334155", botas="#16a34a", zapatos="#16a34a")
AVO089 = dict(tipo="adulta", pel="#efba90", pelo="curto", cor_pelo="#cbd5e1", gorro="#1f2937", roupa="#92400e", pantalon="#334155", zapatos="#3f2b1e")


# ------------------------------------------------------------ axudas propias
def landra(x, y, e=1.0):
    return [elipse(x, y, 3.2 * e, 3.8 * e, f="#b45309", s=LIÑA, sw=.8),
            rrect(x - 3.6 * e, y - 4.2 * e, 7.2 * e, 3.2 * e, 1.2, f="#78350f", s=LIÑA, sw=.7)]


def maceta(x, y, w=22, h=18, lazo=None, brotes=0):
    f = [poli([(x - w / 2, y), (x + w / 2, y), (x + w * .38, y + h), (x - w * .38, y + h)], f="#c2410c", s=LIÑA, sw=1.1),
         elipse(x, y, w / 2, 3, f="#78350f", s=LIÑA, sw=.8)]
    if lazo:
        f += [rrect(x - w * .46, y + 6, w * .92, 4, .8, f=lazo), elipse(x, y + 8, 3, 2.2, f=lazo)]
    for i in range(brotes):
        bx = x - 6 + i * 6
        f += [ruta(f"M{bx} {y} L{bx} {y - 10}", s="#16a34a", sw=1.8), elipse(bx - 3, y - 10, 3.2, 2, f="#4ade80"), elipse(bx + 3, y - 10, 3.2, 2, f="#4ade80")]
    return f


def pegada_d(cx, cy, dedos=5, e=1.0, cor="#78350f"):
    import math
    f = [elipse(cx, cy, 4.5 * e, 3.8 * e, f=cor)]
    for i in range(dedos):
        a = -math.pi * .85 + i * math.pi * .7 / max(1, dedos - 1)
        f.append(elipse(cx + math.cos(a) * 6 * e, cy + math.sin(a) * 5.5 * e, 1.4 * e, 1.7 * e, f=cor))
    return f


# ============================================================ 084 · Las bellotas que flotan
def b084_1():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a")
    f += [rrect(16, 16, 28, 60, 2, f="#78350f"), elipse(30, 14, 42, 20, f="#15803d")]
    f += maceta(80, 74, 24, 20)
    f += cr5(ANTIA084, 58, 94, 62, boca="sorriso", man_d=(72, 62)) + landra(74, 62, .9)
    f += adulta(AVOA084, 124, 94, 84, boca="sorriso")
    return f


def b084_2():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a") + maceta(84, 72, 28, 22)
    f += cr5_s(ANTIA084, 46, 94, 58, boca="aberta", man_d=(68, 62))
    f += adulta(AVOA084, 126, 94, 84, boca="sorriso")
    return f


def b084_3():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a") + maceta(98, 72, 28, 22)
    f += [elipse(110, 64, 5, 3.5, f="#b45309"), elipse(114, 64, 2.5, 2.5, f="#ef4444")]
    f += cr5(ANTIA084, 52, 94, 62, boca="aberta", man_d=(68, 52))
    f += [elipse(72, 50, 8, 8, f="#fde68a", s="#92400e", sw=1.4)]
    return f


def b084_4():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a")
    f += [rrect(54, 54, 52, 40, 2, f="#38bdf8", s="#0284c7", sw=1.5), elipse(80, 54, 26, 6, f="#bae6fd", s="#0284c7", sw=1.0)]
    for lx in [66, 80, 94]:
        f += landra(lx, 54, .9)
    for lx in [68, 84, 96]:
        f += landra(lx, 88, .85)
    f += cr5(ANTIA084, 30, 94, 62, boca="o")
    f += adulta(AVOA084, 132, 94, 84, boca="sorriso")
    return f


def b084_5():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a")
    f += [elipse(80, 54, 18, 14, f="#fde68a", s="#78350f", sw=1.8), elipse(80, 54, 7, 6, f="#1f2937")]
    f += cr5(ANTIA084, 36, 94, 62, boca="o", ollos="grandes")
    f += adulta(AVOA084, 128, 94, 84, boca="sorriso")
    return f


def b084_6():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a")
    f += maceta(54, 72, 26, 22, lazo="#ef4444") + maceta(108, 72, 26, 22, lazo="#2563eb")
    f += cr5(ANTIA084, 80, 94, 62, boca="sorriso", man_e=(60, 68), man_d=(102, 68))
    return f


def b084_7():
    f = fondo("#bae6fd") + chao(70, "#4ade80", "#16a34a")
    f += maceta(48, 72, 26, 22, lazo="#ef4444", brotes=0) + maceta(112, 72, 26, 22, lazo="#2563eb", brotes=3)
    f += cr5(ANTIA084, 80, 94, 62, boca="aberta", man_e=(64, 34), man_d=(96, 34))
    return f


def b084_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68) + mesa(80, 95, 86, 22)
    f += adulta(AVOA084, 114, 95, 84, boca="aberta", ba=((100, 56), (94, 62)))
    f += [rrect(80, 58, 22, 12, 4, f=BRANCO, s=LIÑA, sw=1.0), elipse(88, 56, 3.5, 4.5, f="#fef3c7", s=LIÑA, sw=.7), elipse(95, 56, 3.5, 4.5, f="#fef3c7", s=LIÑA, sw=.7)]
    f += cr5(ANTIA084, 42, 95, 62, boca="aberta", man_d=(62, 60)) + [rrect(60, 56, 10, 14, 1.5, f="#bae6fd", s=LIÑA, sw=.9)]
    return f


# ============================================================ 089 · Las huellas de la mañana
def rio_089(noite=False):
    sky = "#1e293b" if noite else "#bae6fd"
    water = "#1e3a8a" if noite else "#38bdf8"
    return fondo(sky) + [rrect(0, 54, 160, 22, 0, f=water), rrect(0, 72, 160, 28, 0, f="#fde68a")]


def b089_1():
    f = rio_089() + [elipse(94, 62, 5.5, 2.8, f="#f59e0b", s="#78350f", sw=.8)]
    f += cr5_s(TOME089, 44, 92, 58, boca="recta")
    f += adulta(AVO089, 76, 92, 78, boca="sorriso")
    cx, cy, e = cabeza_de(76, 92, 78)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def b089_2():
    f = rio_089() + cr5_s(TOME089, 44, 92, 58, boca="o")
    f += adulta(AVO089, 86, 92, 78, boca="recta")
    cx, cy, e = cabeza_de(86, 92, 78)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def b089_3():
    f = rio_089() + [elipse(80, 82, 20, 9, f="#94a3b8", s=LIÑA, sw=1.1),
                     ruta("M68 81 L92 81 M72 77 L72 85 M78 77 L78 85 M84 77 L84 85", s=BRANCO, sw=1.3)]
    f += cr5(TOME089, 42, 95, 62, boca="o", man_d=(68, 78))
    f += adulta(AVO089, 124, 95, 84, boca="sorriso")
    cx, cy, e = cabeza_de(124, 95, 84)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def b089_4():
    f = fondo("#fb923c") + [rrect(0, 54, 160, 22, 0, f="#0284c7"), rrect(0, 72, 160, 28, 0, f="#fcd34d")]
    f += cr5_s(TOME089, 48, 92, 56, boca="sorriso", man_d=(68, 82))
    f += adulta(AVO089, 114, 92, 76, boca="sorriso", ba=((100, 62), (92, 82)))
    cx, cy, e = cabeza_de(114, 92, 76)
    f += bigote(cx, cy, e, "#cbd5e1")
    return f


def b089_5():
    f = rio_089()
    f += pegada_d(68, 82, 5, .95) + pegada_d(96, 86, 5, .95) + pegada_d(124, 80, 5, .95)
    f += [ruta("M60 90 Q94 94 134 86", s="#92400e", sw=2.6)]
    f += cr5_s(TOME089, 34, 92, 56, boca="o", ollos="grandes", man_d=(60, 82))
    return f


def b089_6():
    f = rio_089()
    f += pegada_d(46, 82, 4, .95, "#475569")
    f += pegada_d(96, 82, 5, 1.15, "#78350f") + [ruta("M82 92 L114 90", s="#92400e", sw=2.6)]
    f += lua_pano(136, 94, 24, pose="sentada", espello=True)
    return f


def b089_7():
    f = rio_089(noite=True)
    for jx in [18, 28, 128, 138]:
        f.append(ruta(f"M{jx} 90 Q{jx + 2} 66 {jx - 2} 46", s="#166534", sw=3.2))
    f += [elipse(84, 64, 10, 6, f="#78350f", s=LIÑA, sw=.9), elipse(80, 62, 1.2, 1.2, f=NEGRO), elipse(88, 62, 1.2, 1.2, f=NEGRO),
          elipse(84, 66, 1.8, 1.4, f=NEGRO), elipse(76, 66, 1.5, 1.8, f="#bae6fd"), elipse(92, 66, 1.5, 1.8, f="#bae6fd")]
    f += cr5_s(TOME089, 44, 94, 50, boca="o")
    f += adulta(AVO089, 114, 94, 68, boca="sorriso")
    return f


def b089_8():
    f = cuarto("#e0f2fe", "#c9a87c", "#8a623c", y=68)
    for fx in [28, 44, 60, 76]:
        f.append(elipse(fx, 86, 4.5, 2.5, f=BRANCO, s="#94a3b8", sw=.6))
    f += [rrect(94, 56, 54, 38, 3, f="#60a5fa", s=LIÑA, sw=1.3)]
    f += adulta(AVO089, 118, 92, 72, boca="o", ollos="pechados", ba=((104, 62), (98, 60)))
    cx, cy, e = cabeza_de(118, 92, 72)
    f += bigote(cx, cy, e, "#cbd5e1") + [elipse(98, 60, 5.5, 3, f="#fde68a", s=LIÑA, sw=.8)]
    f += cr5(TOME089, 32, 95, 62, boca="aberta")
    return f


ESCENAS = {
    "conto_084_a_lenda_dos_carballo_1": (b084_1, "landra na man"),
    "conto_084_a_lenda_dos_carballo_2": (b084_2, "maceta baleira"),
    "conto_084_a_lenda_dos_carballo_3": (b084_3, "pandereta e paxaro"),
    "conto_084_a_lenda_dos_carballo_4": (b084_4, "landras flotan"),
    "conto_084_a_lenda_dos_carballo_5": (b084_5, "buraco na landra"),
    "conto_084_a_lenda_dos_carballo_6": (b084_6, "lazo vermello e azul"),
    "conto_084_a_lenda_dos_carballo_7": (b084_7, "tres carballiños"),
    "conto_084_a_lenda_dos_carballo_8": (b084_8, "ovos na cociña"),
    "conto_089_a_lontra_que_xogaba_1": (b089_1, "folla no río"),
    "conto_089_a_lontra_que_xogaba_2": (b089_2, "bostexo na beira"),
    "conto_089_a_lontra_que_xogaba_3": (b089_3, "espiña na pedra"),
    "conto_089_a_lontra_que_xogaba_4": (b089_4, "alisar area"),
    "conto_089_a_lontra_que_xogaba_5": (b089_5, "pegadas cinco dedos"),
    "conto_089_a_lontra_que_xogaba_6": (b089_6, "comparar pegadas"),
    "conto_089_a_lontra_que_xogaba_7": (b089_7, "fociño da lontra"),
    "conto_089_a_lontra_que_xogaba_8": (b089_8, "fariña e filloa"),
}
