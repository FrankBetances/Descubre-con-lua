#!/usr/bin/env python3
"""Láminas dos contos 048 a 054 (de 2 a 3 anos)."""
from draw_contos_refeitos import *  # noqa: F401,F403
from contos_figuras import _n, xiro_formas  # noqa: F401
from debuxos_02_a import liñas, nota_m
from debuxos_02_b import sentada_chan, cabeza_de, tubiño, palmas
from debuxos_02_c import adulta, franxa, cuarto
from debuxos_02_d import mh, xeonllos, xanela
from debuxos_02_e import sol_grande, gota_auga, chuvia_xanela
from debuxos_23_a import cr, cr_sentada, bigote


# ------------------------------------------------------------ axudas comúns
def altavoz(x, y, t=1.0, soa=True):
    f = [rrect(x - 7, y - 9, 14, 18, 2.5, f="#374151", s=LIÑA, sw=1.5),
         elipse(x, y + 3, 4.2, 4.2, f="#64748b", s=LIÑA, sw=1.1),
         elipse(x, y - 4, 2.2, 2.2, f="#94a3b8", s=LIÑA, sw=.9)]
    if soa:
        f += nota_m(x + 11, y - 10, "#e2574c") + nota_m(x + 17, y - 2, "#3fa3e8")
    return poner(f, e=t)


def tutu(x, chan_y, alto=50, aberto=False):
    e = alto / 92.0
    yc = chan_y - 24 * e
    w = 24 * e if aberto else 18 * e
    return [ruta(f"M{x-w} {yc+3} Q{x} {yc-6} {x+w} {yc+3} Q{x} {yc+8} {x-w} {yc+3} Z", f="#f472b6", s=LIÑA, sw=1.4),
            ruta(f"M{x-w*.7} {yc+4} L{x-w*.4} {yc-1} M{x+w*.7} {yc+4} L{x+w*.4} {yc-1}", s="#fbcfe8", sw=1.2)]


def pato_pardo(x, y, t=1.0, pico_so=False):
    if pico_so:
        return poner([elipse(3, 0, 5.5, 4.8, f="#8a5a34", s=LIÑA, sw=1.3),
                      poli([(-2, -1), (-9, 1), (-2, 3)], f="#ee8a2b", s=LIÑA, sw=1.1),
                      elipse(1, -1.2, 1.1, 1.2, f=NEGRO)], e=t, dx=x, dy=y)
    return poner([elipse(2, 2, 10, 6.2, f="#8a5a34", s=LIÑA, sw=1.4),
                  elipse(-5, -5, 5.5, 4.8, f="#6b4423", s=LIÑA, sw=1.4),
                  poli([(-10, -5), (-16, -3.5), (-10, -2)], f="#ee8a2b", s=LIÑA, sw=1.1),
                  elipse(-6.5, -5.8, 1.2, 1.3, f=NEGRO),
                  ruta("M-1 1 Q4 -3 8 2", s="#a67246", sw=1.3)], e=t, dx=x, dy=y)


def ourizo(x, chan_y, t=1.0, espertar=False, durmido=True):
    f = [elipse(0, -4, 12, 8.5, f="#7a5234", s=LIÑA, sw=1.5)]
    for k in range(7):
        a = math.radians(-165 + k * 25)
        x0, y0 = _n(math.cos(a) * 10), _n(-4 + math.sin(a) * 7)
        x1, y1 = _n(math.cos(a) * 15), _n(-4 + math.sin(a) * 11.5)
        f.append(ruta(f"M{x0} {y0} L{x1} {y1}", s="#4a2e18", sw=2.0))
    f.append(elipse(-11, -2, 4.6, 3.8, f="#d8b48e", s=LIÑA, sw=1.3))
    f.append(elipse(-15, -2.5, 1.4, 1.2, f=NEGRO))
    if espertar:
        f.append(elipse(-11, -3.5, 1.2, 1.3, f=NEGRO))
    elif durmido:
        f.append(ruta("M-12.5 -3.5 Q-11 -2 -9.5 -3.5", s=NEGRO, sw=1.2))
    return poner(f, e=t, dx=x, dy=chan_y)


def castana(x, y, t=1.0, aberta=False, fume=False):
    f = []
    if aberta:
        f += [ruta("M-8 0 Q-9 -9 -1 -10 L0 5 Z", f="#6b3e1e", s=LIÑA, sw=1.3),
              ruta("M8 0 Q9 -9 1 -10 L0 5 Z", f="#6b3e1e", s=LIÑA, sw=1.3),
              elipse(0, -2, 5.2, 5.2, f="#ffd85c", s=LIÑA, sw=1.2)]
    else:
        f += [ruta("M-8 2 C-8 -8 8 -8 8 2 C8 8 0 10 -8 2 Z", f="#7a4420", s=LIÑA, sw=1.5),
              elipse(0, 4.5, 4.5, 2.2, f="#d8a878")]
    if fume:
        f += [ruta("M-3 -10 Q-5 -15 -2 -20 M3 -10 Q5 -16 2 -21", s="#94a3b8", sw=1.8)]
    return poner(f, e=t, dx=x, dy=y)


def paraugas(x, y, t=1.0, cor="#d8342c", aberto=True):
    if aberto:
        return poner([ruta("M0 0 L0 26 Q0 31 -5 30", s="#5a3a2a", sw=2.4),
                      ruta("M-24 2 C-24 -18 24 -18 24 2 Q16 -2 8 2 Q0 -2 -8 2 Q-16 -2 -24 2 Z", f=cor, s=LIÑA, sw=1.6)], e=t, dx=x, dy=y)
    return poner([ruta("M0 -14 L0 18 Q0 23 -4 22", s="#5a3a2a", sw=2.4),
                  poli([(-4, -12), (4, -12), (2, 12), (-2, 12)], f=cor, s=LIÑA, sw=1.4)], e=t, dx=x, dy=y)


# ============================================================ 048 · Carla
CARLA48 = dict(pel="#f6c39a", pelo="mono", cor_pelo="#c2531f", roupa="#ffffff", pantalon="#f472b6", zapatos="#f472b6")
NENO48 = dict(pel="#e9ad84", pelo="curto", cor_pelo="#2b1c12", roupa="#3f9a5e", pantalon="#4b5563", zapatos="#3b2a20")
NENA48 = dict(pel="#f7c9a4", pelo="coletas", cor_pelo="#6b3f1c", roupa="#3fa3e8", vestido=True, zapatos="#5a3a2a")
MESTRA48 = dict(tipo="adulta", pel="#f3c29c", pelo="rizos", cor_pelo="#1f1a1a", roupa="#ffd23f", falda="#f472b6", zapatos="#5a3a2a")


def aula48():
    return cuarto("#fdf2f8", "#d4a878", "#9e7244", y=68) + alfombra(80, 90, 74, 11, "#fbcfe8", "#db2777")


def conto_048_s4_1():
    f = aula48() + altavoz(142, 58, .9, soa=True)
    f += adulta(MESTRA48, 30, 94, 88, ((16, 56), (26, 56)), ((44, 56), (34, 56)), mira=(1, .1), boca="aberta", ollos="risa")
    f += palmas(30, 56, MESTRA48["pel"], .2)
    f += cr(NENO48, 72, 95, 50, pe_e=(60, 90), pe_d=(84, 95), man_e=(56, 72), man_d=(88, 72), boca="aberta")
    f += golpes(84, 94, 6, "#e2574c", 3, -150, -30)
    f += cr(NENA48, 102, 95, 48, pe_e=(92, 95), pe_d=(112, 90), boca="sorriso")
    f += cr(CARLA48, 130, 94, 50, pe_e=(124, 94), pe_d=(136, 94), man_e=(114, 52), man_d=(146, 52), mira=(-.5, 0), boca="sorriso")
    f += tutu(130, 94, 50, aberto=False)
    return f


def conto_048_s4_2():
    f = aula48() + lua_icona(142, 86, 26, ollos="abertos", cabeza=-8)
    f += cr(CARLA48, 48, 95, 52, mira=(0, .4), boca="triste", ollos="preocupado")
    f += tutu(48, 95, 52) + golpes(48, 95, 7, "#6b4bb0", 3, -150, -30)
    f += cr(NENO48, 98, 95, 52, pe_e=(84, 95), pe_d=(112, 88), man_e=(80, 70), man_d=(116, 70), boca="aberta", ollos="risa")
    f += golpes(84, 94, 8, "#e2574c", 4, -150, -30)
    return f


def conto_048_s4_3():
    f = aula48()
    # barquiño de papel deslizándose polo vento da saia!
    f += [poli([(112, 84), (132, 84), (128, 91), (116, 91)], f=BRANCO, s=LIÑA, sw=1.4),
          poli([(122, 74), (122, 84), (130, 84)], f="#e2e8f0", s=LIÑA, sw=1.2)]
    f += liñas("M92 84 Q102 80 110 86 M90 88 Q100 85 110 90", "#3fa3e8", 1.8)
    f += cr(CARLA48, 66, 94, 54, mira=(0, -.1), boca="aberta", ollos="risa", man_e=(46, 52), man_d=(86, 52))
    f += tutu(66, 94, 54, aberto=True)
    f += cr_sentada(NENO48, 24, 95, 48, mira=(1, -.1), boca="o", ollos="grandes")
    return f


def conto_048_s4_4():
    f = aula48() + altavoz(146, 58, .85, soa=False)
    # EXACTAMENTE 4 estatuas: xigante, ra, puños, Carla ballet
    f += cr(NENA48, 26, 95, 50, man_e=(14, 46), man_d=(38, 46), boca="o")
    f += cr_sentada(dict(pel="#f6c39a", pelo="coletas", cor_pelo="#1f1a1a", roupa="#3fa3e8", vestido=True, zapatos="#5a3a2a"), 58, 96, 44, man_e=(44, 86), man_d=(72, 86), boca="sorriso")
    f += cr(NENO48, 90, 95, 50, man_e=(76, 66), man_d=(104, 66), boca="recta", ollos="enfadado")
    f += cr(CARLA48, 122, 94, 50, man_e=(106, 50), man_d=(138, 56), boca="sorriso") + tutu(122, 94, 50, aberto=True)
    return f


def conto_048_s4_5():
    f = aula48() + lua_icona(144, 92, 26, pose="de_pe", ollos="contentos")
    f += cr(NENO48, 34, 93, 50, man_e=(18, 52), man_d=(50, 52), boca="aberta", ollos="risa")
    f += cr(NENA48, 114, 93, 50, man_e=(98, 52), man_d=(130, 52), boca="aberta", ollos="risa")
    f += cr(CARLA48, 74, 95, 52, pe_e=(60, 95), pe_d=(88, 86), man_e=(56, 70), man_d=(92, 70), boca="aberta", ollos="risa")
    f += tutu(74, 95, 52, aberto=True) + golpes(60, 94, 7, "#e2574c", 3, -150, -30)
    return f


def conto_048_s4_6():
    f = aula48()
    # coxín grande onde caeu a mestra nunha pata!
    f += [elipse(84, 88, 28, 11, f="#c084fc", s=LIÑA, sw=1.6)]
    f += adulta(MESTRA48, 84, 92, 86, ((62, 54), (54, 42)), ((106, 54), (114, 42)),
                cadeira=(84, 76), sin_pernas=True, mira=(0, -.1), boca="aberta", ollos="risa")
    f += tubiño("M76 78 L68 92", MESTRA48["falda"], 10) + tubiño("M92 78 L106 64", MESTRA48["falda"], 10)
    f += [elipse(110, 62, 6, 4, f=MESTRA48["zapatos"], s=LIÑA, sw=1.4)]
    f += cr(CARLA48, 30, 95, 50, mira=(1, -.1), boca="aberta", ollos="risa") + tutu(30, 95, 50)
    f += cr(NENO48, 134, 95, 50, mira=(-1, -.1), boca="aberta", ollos="risa")
    return f


# ============================================================ 049 · Lois
LOIS49 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#5b3418", gorro="#3f9a5e", roupa="#2f6fc4", abrigo=True, pantalon="#3c5a80", zapatos="#5a3a2a")
AVO49 = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#d8d5ce", roupa="#7a5a3c", pantalon="#4b5563", zapatos="#3b2a20")


def estanque(y=60, nevoa=True):
    f = fondo("#cbd5e1" if nevoa else "#dbeafe")
    f += [rrect(0, 42, 160, 26, 0, f="#60a5fa"), rrect(0, y, 160, 100 - y, 0, f="#86efac"), ruta(f"M0 {y} L160 {y}", s="#4d7c0f", sw=1.8)]
    # plantas altas na beira
    for x in (14, 24, 34, 136, 146):
        f.append(ruta(f"M{x} {y+4} Q{x-4} {y-16} {x+2} {y-24}", s="#3f7a38", sw=3.2))
    # banco de madeira
    f += [rrect(58, 70, 56, 7, 2, f="#b9773f", s=LIÑA, sw=1.5), rrect(62, 77, 5, 16, 1, f="#8a5a2b"), rrect(105, 77, 5, 16, 1, f="#8a5a2b")]
    if nevoa:
        f += [elipse(56, 36, 34, 7, f="#ffffff88"), elipse(118, 42, 28, 6, f="#ffffff88")]
    return f


def boina_avo(cx, cy, e, cor="#7a4a24"):
    return [ruta(f"M{cx-18*e} {cy-6*e} C{cx-20*e} {cy-20*e} {cx+20*e} {cy-20*e} {cx+18*e} {cy-6*e} Z", f=cor, s=LIÑA, sw=1.5),
            ruta(f"M{cx} {cy-18*e} L{cx+2*e} {cy-22*e}", s=cor, sw=2.2)]


def conto_049_s1_1():
    f = estanque(60, nevoa=True)
    f += adulta(AVO49, 106, 94, 88, ((88, 62), (76, 72)), ((124, 62), (120, 74)), mira=(-1, .2), boca="sorriso")
    cx, cy, e = cabeza_de(106, 94, 88)
    f += boina_avo(cx, cy, e) + bigote(cx, cy, e, "#d8d5ce")
    f += cr(LOIS49, 58, 94, 50, mira=(-.6, -.2), man_d=(76, 72), boca="o", ollos="grandes")
    return f


def conto_049_s1_2():
    f = estanque(60, nevoa=True)
    f += adulta(AVO49, 86, 94, 86, ((68, 64), (70, 72)), ((104, 64), (102, 72)),
                cadeira=(86, 72), pe_e=(76, 92), pe_d=(96, 92), mira=(-1, .1), boca="sorriso")
    cx, cy, e = cabeza_de(86, 94, 86, cadeira=(86, 72))
    f += boina_avo(cx, cy, e) + bigote(cx, cy, e, "#d8d5ce")
    f += cr(LOIS49, 44, 94, 50, mira=(-.8, -.2), boca="aberta", man_e=(26, 62), man_d=(62, 62))
    f += golpes(34, 48, 8, "#e2574c", 3, -150, -70)
    return f


def conto_049_s1_3():
    f = estanque(60, nevoa=True) + lua_icona(86, 94, 24, pose="durmida")
    f += adulta(AVO49, 96, 94, 86, ((78, 66), (76, 72)), ((114, 66), (112, 74)),
                cadeira=(96, 72), pe_e=(86, 92), pe_d=(106, 92), mira=(-1, .3), boca="sorriso")
    cx, cy, e = cabeza_de(96, 94, 86, cadeira=(96, 72))
    f += boina_avo(cx, cy, e) + bigote(cx, cy, e, "#d8d5ce") + dedo((76, 72), (70, 74), AVO49["pel"], 2.3)
    f += cr(LOIS49, 68, 86, 46, cadeira=(68, 72), pe_e=(60, 92), pe_d=(76, 92), man_e=(60, 76), man_d=(76, 76), boca="recta")
    return f


def conto_049_s1_4():
    f = estanque(60, nevoa=False)
    # pico do pato asomando entre as plantas!
    f += pato_pardo(30, 52, 1.15, pico_so=True) + golpes(22, 46, 6, "#e2a03c", 3, -150, -60)
    f += adulta(AVO49, 98, 94, 86, ((82, 62), (cx := 98 - 2, cy := 44)), ((116, 66), (112, 74)),
                cadeira=(98, 72), pe_e=(88, 92), pe_d=(108, 92), mira=(-1, .1), boca="recta")
    cx0, cy0, e = cabeza_de(98, 94, 86, cadeira=(98, 72))
    f += boina_avo(cx0, cy0, e) + bigote(cx0, cy0, e, "#d8d5ce")
    f += dedo((cx0 - 2, cy0 + 8 * e), (cx0 - 2, cy0 + 2 * e), AVO49["pel"], 2.2)
    f += cr(LOIS49, 68, 86, 46, cadeira=(68, 72), pe_e=(60, 92), pe_d=(76, 92), man_e=(50, 62), mira=(-1, -.2), boca="o", ollos="grandes")
    f += dedo((50, 62), (42, 58), LOIS49["pel"], 2.3)
    return f


def conto_049_s1_5():
    f = estanque(60, nevoa=False) + lua_icona(108, 70, 22, ollos="abertos", cabeza=-10)
    # EXACTAMENTE 3 patos pardos (os dous de diante grandes, o terceiro lonxe pequeno!)
    f += pato_pardo(32, 74, 1.05) + pato_pardo(52, 84, 1.05) + pato_pardo(20, 48, .55)
    f += adulta(AVO49, 94, 94, 86, ((78, 66), (80, 74)), ((112, 66), (110, 74)),
                cadeira=(94, 72), pe_e=(84, 92), pe_d=(104, 92), mira=(-1, .2), boca="sorriso")
    cx, cy, e = cabeza_de(94, 94, 86, cadeira=(94, 72))
    f += boina_avo(cx, cy, e) + bigote(cx, cy, e, "#d8d5ce")
    f += cr(LOIS49, 70, 86, 46, cadeira=(70, 72), pe_e=(62, 92), pe_d=(78, 92), man_e=(54, 68), mira=(-1, .2), boca="aberta", ollos="risa")
    f += dedo((54, 68), (46, 70), LOIS49["pel"], 2.3)
    return f


def conto_049_s1_6():
    f = estanque(60, nevoa=False)
    f += adulta(AVO49, 98, 94, 86, ((80, 66), (82, 74)), ((116, 66), (114, 74)),
                cadeira=(98, 72), pe_e=(84, 92), pe_d=(112, 92), mira=(-1, .4), boca="recta", ollos="grandes")
    cx, cy, e = cabeza_de(98, 94, 86, cadeira=(98, 72))
    f += boina_avo(cx, cy, e) + bigote(cx, cy, e, "#d8d5ce")
    f += [elipse(cx - 5, cy + 4, 3.2, 2.5, f="#f472b6bb"), elipse(cx + 5, cy + 4, 3.2, 2.5, f="#f472b6bb")]
    # pato tirando do cordón do zapato do avó!
    f += pato_pardo(58, 90, 1.0) + liñas("M48 86 L78 92", "#e2574c", 2.0)
    f += cr(LOIS49, 72, 86, 46, cadeira=(72, 72), pe_e=(64, 92), pe_d=(80, 92), man_e=(68, 66), mira=(-1, .3), boca="sorriso", ollos="risa")
    return f


# ============================================================ 050 · Irene
IRENE50 = dict(pel="#f6c39a", pelo="melena", cor_pelo="#1f1a1a", roupa="#3f9a5e", raias="#a7f3d0", vestido=True, zapatos="#5a3a2a")
AVO50 = dict(tipo="adulta", pel="#eeb58d", pelo="calvo", cor_pelo="#d8d5ce", roupa="#4a86d0", raias="#1f4a8a", pantalon="#4b5563", zapatos="#3b2a20", lentes=True)


def horto50():
    f = fondo("#cfeefb") + sol_grande(22, 16, 9) + [rrect(0, 62, 160, 38, 0, f="#8cc96c"), ruta("M0 62 L160 62", s="#5d9444", sw=2)]
    for lx in (20, 44, 118, 142):
        f += [elipse(lx, 88, 8, 5.5, f="#4fb358", s=LIÑA, sw=1.2)]
    return f


def somb_cinta(x, y, t=1.0):
    f = [elipse(0, 2, 16, 5, f="#f2cc6c", s=LIÑA, sw=1.5),
         ruta("M-9 1 C-9 -10 9 -10 9 1 Z", f="#f2cc6c", s=LIÑA, sw=1.4),
         ruta("M-9 -1 Q0 1.5 9 -1", s="#e2574c", sw=2.4)]
    return poner(f, e=t, dx=x, dy=y)


def conto_050_s2_1():
    f = horto50() + somb_cinta(78, 22, 1.05) + liñas("M48 26 Q60 18 68 24", "#4aa3df", 1.8)
    f += cr(IRENE50, 56, 94, 50, mira=(.5, -1.0), boca="o", ollos="grandes", man_d=(74, 72))
    f += [rrect(72, 68, 12, 11, 2, f="#3f9a5e", s=LIÑA, sw=1.3), ruta("M84 72 L92 66", s="#3f9a5e", sw=2.2)]
    f += adulta(AVO50, 122, 94, 88, ((104, 60), (100, 72)), ((140, 60), (136, 72)), mira=(-1, -.6), boca="o", ollos="grandes")
    f += [ruta(f"M{vx} 50 L{vx} 73", s="#1f4a8a", sw=1.3) for vx in (116, 122, 128)]
    return f


def conto_050_s2_2():
    f = horto50() + arbore(82, 74, 62) + somb_cinta(82, 18, .62)
    f += lua_icona(116, 92, 24, ollos="abertos", cabeza=-14)
    f += cr(IRENE50, 58, 94, 50, mira=(.6, -1.1), boca="o", man_d=(72, 48), man_e=(42, 76))
    f += adulta(AVO50, 134, 94, 88, ((116, 46), (124, 34)), ((150, 62), (146, 72)), mira=(-1, -1.0), boca="sorriso")
    f += [ruta(f"M{vx} 50 L{vx} 73", s="#1f4a8a", sw=1.3) for vx in (128, 134, 140)]
    return f


def conto_050_s2_3():
    f = horto50()
    # cobertizo con veleta de galo sinalando á dereita
    f += [rrect(22, 40, 66, 36, 2, f="#d4a36a", s=LIÑA, sw=1.6), poli([(16, 42), (55, 22), (94, 42)], f="#c86b3c", s=LIÑA, sw=1.6)]
    f += [ruta("M55 22 L55 8", s=LIÑA, sw=2.0)] + frecha("M42 12 L74 12", [(80, 12), (71, 8), (71, 16)], "#e2574c", 2.2)
    f += lua_icona(34, 40, 22, ollos="abertos", cabeza=-6)
    f += cr(IRENE50, 88, 94, 50, mira=(-.6, -1.0), boca="o", man_e=(72, 56))
    f += adulta(AVO50, 130, 94, 88, ((112, 50), (104, 38)), ((148, 62), (144, 72)), mira=(-1, -.9), boca="sorriso")
    f += [ruta(f"M{vx} 50 L{vx} 73", s="#1f4a8a", sw=1.3) for vx in (124, 130, 136)]
    return f


def conto_050_s2_4():
    f = horto50()
    # tomateras e espantapáxaros co sombreiro de Irene posto!
    f += [elipse(110, 86, 12, 10, f="#4fb358", s=LIÑA, sw=1.3), elipse(106, 84, 3, 3, f="#e2574c"), elipse(116, 88, 3, 3, f="#e2574c")]
    f += [ruta("M110 92 L110 40 M90 54 L130 54", s="#8a5a2b", sw=4.0),
          rrect(100, 50, 20, 22, 2, f="#3f86c9", s=LIÑA, sw=1.5),
          elipse(110, 40, 9, 8.5, f="#f2d599", s=LIÑA, sw=1.5),
          elipse(107, 39, 1.3, 1.3, f=NEGRO), elipse(113, 39, 1.3, 1.3, f=NEGRO)] + somb_cinta(110, 32, 1.0)
    f += cr(IRENE50, 44, 94, 50, mira=(1, -.3), boca="aberta", ollos="grandes", man_d=(64, 68))
    f += adulta(AVO50, 74, 94, 86, ((56, 62), (60, 72)), ((92, 62), (88, 72)), mira=(1, -.3), boca="sorriso")
    f += [ruta(f"M{vx} 52 L{vx} 73", s="#1f4a8a", sw=1.3) for vx in (68, 74, 80)]
    return f


def conto_050_s2_5():
    f = horto50() + arbore(24, 66, 36)
    f += [ruta("M80 62 L80 48", s=LIÑA, sw=1.6)] + frecha("M72 50 L88 50", [(92, 50), (86, 47), (86, 53)], "#e2574c", 1.8)
    f += [ruta("M138 62 L138 42 M130 48 L146 48", s="#8a5a2b", sw=2.6), elipse(138, 40, 5, 4.5, f="#f2d599", s=LIÑA, sw=1.2)]
    f += cr(IRENE50, 56, 94, 52, mira=(1, -.2), boca="aberta", ollos="risa", man_e=(38, 70), man_d=(74, 62))
    f += somb_cinta(36, 68, .82)
    # 3 dedos levantados para contar
    f += [elipse(74, 61, 3.2, 2.8, f=IRENE50["pel"], s=LIÑA, sw=1.1),
          ruta("M71.5 59 L70 54 M74 58 L74 52.5 M76.5 59 L78 54", s=IRENE50["pel"], sw=2.0)]
    f += adulta(AVO50, 112, 94, 88, ((94, 62), (96, 74)), ((130, 62), (126, 74)), mira=(-1, .2), boca="sorriso")
    f += [ruta(f"M{vx} 50 L{vx} 73", s="#1f4a8a", sw=1.3) for vx in (106, 112, 118)]
    return f


def conto_050_s2_6():
    f = horto50()
    avo_sen = dict(AVO50, lentes=False)
    f += adulta(avo_sen, 110, 94, 88, ((92, 66), (96, 76)), ((128, 66), (124, 76)), mira=(-1, .4), boca="o", ollos="grandes")
    f += [ruta(f"M{vx} 50 L{vx} 73", s="#1f4a8a", sw=1.3) for vx in (104, 110, 116)]
    # gafas redondas subidas na fronte!
    cx, cy, e = cabeza_de(110, 94, 88)
    f += [elipse(cx - 4.5, cy - 8, 4.2, 3.8, s="#8a5a2b", sw=1.5), elipse(cx + 4.5, cy - 8, 4.2, 3.8, s="#8a5a2b", sw=1.5),
          ruta(f"M{cx-.3} {cy-8} L{cx+.3} {cy-8}", s="#8a5a2b", sw=1.5)]
    f += cr(IRENE50, 52, 94, 52, mira=(1, -.5), boca="aberta", ollos="risa", man_d=(74, 52))
    f += somb_cinta(52, 46, .95) + dedo((74, 52), (88, 36), IRENE50["pel"], 2.4) + mh((74, 52), IRENE50["pel"], 3.0)
    return f


# ============================================================ 051 · Rosa
ROSA51 = dict(pel="#f6c39a", pelo="curto", cor_pelo="#6b3f1c", roupa="#9333ea", pantalon="#4b5563", zapatos="#d8342c")
PAI51 = dict(tipo="adulta", pel="#f0b88e", pelo="curto", cor_pelo="#3b2214", roupa="#3f9a5e", pantalon="#4b5563", zapatos="#5a3a2a")


def bosque51():
    f = fondo("#fef3c7") + arbore(20, 68, 52, "#ee8a2b") + arbore(140, 68, 50, "#d8342c")
    f += [rrect(0, 62, 160, 38, 0, f="#b4834e"), ruta("M0 62 L160 62", s="#7a5234", sw=1.8)]
    for hx, hy, c in ((24, 86, "#ee8a2b"), (60, 92, "#ffd23f"), (98, 90, "#d8342c"), (136, 88, "#ee8a2b")):
        f.append(elipse(hx, hy, 5.5, 2.8, f=c, s=LIÑA, sw=1.0))
    return f


def gorra_gris(cx, cy, e):
    return [ruta(f"M{cx-18*e} {cy-6*e} C{cx-19*e} {cy-20*e} {cx+19*e} {cy-20*e} {cx+18*e} {cy-6*e} Z", f="#6b7280", s=LIÑA, sw=1.5),
            rrect(cx - 21 * e, cy - 8 * e, 24 * e, 4.5 * e, 2, f="#4b5563", s=LIÑA, sw=1.3)]


def conto_051_s3_1():
    f = bosque51() + lua_icona(144, 86, 26, pose="salto", ollos="contentos")
    f += cr(ROSA51, 66, 94, 52, pe_e=(48, 94), pe_d=(84, 82), man_e=(46, 68), man_d=(86, 68), boca="aberta", ollos="risa")
    f += golpes(48, 92, 9, "#ee8a2b", 4, -150, -30)
    f += adulta(PAI51, 118, 94, 88, ((100, 62), (96, 72)), ((136, 62), (132, 72)), mira=(-1, .2), boca="sorriso")
    cx, cy, e = cabeza_de(118, 94, 88)
    f += gorra_gris(cx, cy, e) + franxa(cx, cy, e, "#3b2214")
    return f


def conto_051_s3_2():
    f = bosque51() + ourizo(118, 88, .92, durmido=True)
    f += cr(ROSA51, 48, 94, 52, mira=(1, .5), boca="o", ollos="grandes")
    f += [ruta("M114 73 Q118 68 122 73", s="#6b4bb0", sw=1.6)]
    return f


def conto_051_s3_3():
    f = bosque51() + ourizo(108, 88, .98, espertar=True, durmido=False) + golpes(108, 76, 8, "#e2574c", 3, -140, -40)
    f += cr(ROSA51, 58, 94, 52, pe_e=(46, 94), pe_d=(74, 76), boca="o", ollos="grandes")
    f += adulta(PAI51, 138, 94, 88, ((122, 54), (118, 42)), ((154, 62), (150, 72)), mira=(-1, .2), boca="o")
    cx, cy, e = cabeza_de(138, 94, 88)
    f += gorra_gris(cx, cy, e) + franxa(cx, cy, e, "#3b2214")
    return f


def conto_051_s3_4():
    f = bosque51()
    # formiga diminuta sobre unha folla laranxa ben clara
    f += [elipse(84, 89, 10, 4.5, f="#ee8a2b", s=LIÑA, sw=1.2),
          elipse(82, 88, 1.5, 1.2, f=NEGRO), elipse(85, 88, 1.5, 1.2, f=NEGRO), elipse(88, 87.5, 1.2, 1.2, f=NEGRO)]
    f += golpes(84, 82, 6, "#e2a03c", 3, -140, -40)
    f += cr(ROSA51, 46, 94, 52, pe_e=(36, 94), pe_d=(62, 92), mira=(1, .5), boca="sorriso")
    f += adulta(PAI51, 128, 94, 88, ((110, 62), (112, 74)), ((146, 62), (144, 74)), pe_e=(114, 94), pe_d=(140, 88), mira=(-1, .3), boca="sorriso")
    cx, cy, e = cabeza_de(128, 94, 88)
    f += gorra_gris(cx, cy, e) + franxa(cx, cy, e, "#3b2214")
    return f


def conto_051_s3_5():
    f = bosque51() + ourizo(94, 90, 1.38, durmido=True) + lua_icona(138, 93, 26, ollos="abertos", cabeza=-8)
    f += cr_sentada(ROSA51, 42, 94, 52, mira=(1, .3), boca="sorriso", ollos="grandes")
    return f


def conto_051_s3_6():
    f = bosque51() + ourizo(136, 90, .86, durmido=True)
    # papá de puntillas cos brazos coma unha galiña!
    f += adulta(PAI51, 88, 94, 88, ((64, 58), (74, 70)), ((112, 58), (102, 70)),
                pe_e=(76, 94), pe_d=(100, 84), mira=(0, .1), boca="o", ollos="grandes")
    cx, cy, e = cabeza_de(88, 94, 88)
    f += gorra_gris(cx, cy, e) + franxa(cx, cy, e, "#3b2214")
    f += cr(ROSA51, 32, 94, 50, mira=(1, -.1), man_d=(38, 66), boca="sorriso", ollos="risa")
    return f


# ============================================================ 052 · Mateo
MATEO52 = dict(pel="#f6c39a", pelo="rizos", cor_pelo="#6b3f1c", roupa="#3f9a5e", pantalon="#3c5a80", zapatos="#5a3a2a", bufanda="#d8342c")
AVOA52 = dict(tipo="adulta", pel="#f3c29c", pelo="curto", cor_pelo="#e2dfd8", roupa="#ee8a2b", falda="#4b5563", zapatos="#5a3a2a", lentes=True)


def praza52():
    f = fondo("#fef3c7") + [rrect(0, 62, 160, 38, 0, f="#d6c7b2"), ruta("M0 62 L160 62", s="#a89882", sw=1.8)]
    f += [rrect(44, 70, 74, 8, 2, f="#b9773f", s=LIÑA, sw=1.5), rrect(48, 78, 5, 16, 1, f="#8a5a2b"), rrect(108, 78, 5, 16, 1, f="#8a5a2b")]
    return f


def conto_052_s4_1():
    f = praza52() + [elipse(80, 68, 13, 4.2, f=BRANCO, s=LIÑA, sw=1.3)] + castana(80, 63, 1.05, aberta=False)
    f += cr(MATEO52, 48, 94, 52, mira=(1, .1), boca="aberta", ollos="grandes")
    f += adulta(AVOA52, 120, 94, 88, ((102, 62), (104, 74)), ((138, 62), (134, 74)),
                cadeira=(120, 72), pe_e=(108, 92), pe_d=(132, 92), mira=(-1, .2), boca="sorriso")
    return f


def conto_052_s4_2():
    f = praza52() + lua_icona(142, 92, 26, ollos="abertos", cabeza=-8)
    f += [elipse(80, 68, 14, 4.5, f=BRANCO, s=LIÑA, sw=1.3)] + castana(80, 63, 1.1, aberta=True, fume=True)
    f += adulta(AVOA52, 108, 94, 88, ((88, 60), (86, 62)), ((126, 64), (122, 74)),
                cadeira=(108, 72), pe_e=(96, 92), pe_d=(120, 92), mira=(-1, .2), boca="sorriso")
    f += cr(MATEO52, 46, 94, 52, mira=(1, -.1), boca="o", ollos="grandes")
    return f


def conto_052_s4_3():
    f = praza52()
    f += [elipse(86, 62, 14, 4.5, f=BRANCO, s=LIÑA, sw=1.3)] + castana(86, 56, 1.1, aberta=True, fume=True)
    f += cr(MATEO52, 42, 94, 52, mira=(1, -.1), boca="o", ollos="grandes", man_d=(56, 72), man_e=(26, 76))
    f += liñas("M66 64 L58 64", "#e2574c", 2.0)
    f += adulta(AVOA52, 120, 94, 88, ((102, 60), (96, 62)), ((138, 64), (134, 74)),
                cadeira=(120, 72), pe_e=(108, 92), pe_d=(132, 92), mira=(-1, .2), boca="o")
    return f


def conto_052_s4_4():
    f = praza52() + lua_icona(144, 70, 22, ollos="abertos", cabeza=-10)
    f += [rrect(68, 65, 24, 5, 1, f=BRANCO, s=LIÑA, sw=1.2)] + castana(80, 61, 1.05, aberta=True, fume=True)
    f += cr(MATEO52, 48, 94, 52, mira=(1, -.1), boca="o", man_d=(68, 68))
    f += liñas("M58 56 L70 56 M60 60 L72 60", "#4aa3df", 1.7)
    f += adulta(AVOA52, 114, 94, 88, ((96, 64), (98, 74)), ((132, 64), (128, 74)),
                cadeira=(114, 72), pe_e=(102, 92), pe_d=(126, 92), mira=(-1, .2), boca="o")
    f += liñas("M100 54 L88 54 M102 58 L90 58", "#4aa3df", 1.7)
    return f


def conto_052_s4_5():
    f = praza52() + [elipse(84, 68, 12, 3.8, f=BRANCO, s=LIÑA, sw=1.2), elipse(80, 66, 3, 2, f="#6b3e1e"), elipse(88, 66, 3, 2, f="#6b3e1e")]
    f += cr(MATEO52, 62, 86, 48, cadeira=(62, 72), pe_e=(54, 92), pe_d=(70, 92), ollos="pechados", boca="sorriso", man_d=(80, 60))
    # 3 dedos levantados
    f += [elipse(80, 59, 3.0, 2.6, f=MATEO52["pel"], s=LIÑA, sw=1.1),
          ruta("M77.5 57 L76 52 M80 56 L80 51 M82.5 57 L84 52", s=MATEO52["pel"], sw=2.0)]
    f += adulta(AVOA52, 118, 94, 88, ((100, 64), (102, 74)), ((136, 64), (132, 74)),
                cadeira=(118, 72), pe_e=(106, 92), pe_d=(130, 92), mira=(-1, .2), boca="sorriso", ollos="risa")
    return f


def conto_052_s4_6():
    f = praza52()
    avoa_empanada = dict(AVOA52, lentes=False)
    f += adulta(avoa_empanada, 112, 94, 88, ((94, 60), (88, 62)), ((130, 64), (126, 74)),
                cadeira=(112, 72), pe_e=(100, 92), pe_d=(124, 92), mira=(-1, .1), boca="o")
    f += castana(86, 60, 1.0, aberta=True, fume=True)
    # gafas completamente brancas e empañadas!
    cx, cy, e = cabeza_de(112, 94, 88, cadeira=(112, 72))
    f += [elipse(cx - 4.5, cy, 4.6, 4.2, f="#ffffffdd", s="#8a5a2b", sw=1.5),
          elipse(cx + 4.5, cy, 4.6, 4.2, f="#ffffffdd", s="#8a5a2b", sw=1.5)]
    f += cr(MATEO52, 50, 94, 52, mira=(1, -.2), boca="aberta", ollos="risa")
    return f


# ============================================================ 053 · Olalla
OLALLA53 = dict(pel="#f6c39a", pelo="coletas", cor_pelo="#1f1a1a", roupa="#3fa3e8", abrigo=True, pantalon="#3c5a80", zapatos="#f472b6", lazo="#ffd23f")
NAI53 = dict(tipo="adulta", pel="#f3c29c", pelo="melena", cor_pelo="#5b3418", roupa="#9ca3af", abrigo=True, pantalon="#4b5563", zapatos="#3b2a20")
AVO53 = dict(tipo="adulta", pel="#eeb58d", pelo="curto", cor_pelo="#e2dfd8", roupa="#7a5a3c", pantalon="#4b5563", zapatos="#3b2a20")


def rua53():
    return fondo("#b8cde0") + [rrect(0, 64, 160, 36, 0, f="#9aa0a6"), ruta("M0 64 L160 64", s="#6b7280", sw=2),
                               elipse(70, 88, 36, 7.5, f="#5aa5e0", s="#3a7ab0", sw=1.5)]


def conto_053_s1_1():
    f = rua53() + lua_icona(144, 86, 24, ollos="abertos", cabeza=-8)
    f += cr(OLALLA53, 70, 76, 50, boca="aberta", ollos="risa", man_e=(52, 56), man_d=(88, 56))
    f += golpes(70, 88, 12, "#5aa5e0", 5, -150, -30)
    f += adulta(NAI53, 28, 94, 88, ((14, 62), (18, 72)), ((44, 60), (48, 70)), mira=(1, .1), boca="sorriso")
    f += paraugas(50, 76, .75, "#d8342c", aberto=False)
    return f


def conto_053_s1_2():
    f = rua53()
    f += cr(OLALLA53, 68, 94, 52, pe_e=(56, 94), pe_d=(84, 78), boca="triste", ollos="preocupado")
    f += gota_auga(86, 86, .52) + gota_auga(90, 92, .45)
    f += adulta(NAI53, 122, 94, 88, ((104, 62), (100, 72)), ((140, 62), (136, 72)), mira=(-1, .4), boca="o")
    return f


def conto_053_s1_3():
    f = rua53()
    f += cr(OLALLA53, 70, 80, 52, pe_e=(60, 80), pe_d=(80, 80), boca="triste", ollos="enfadado")
    f += golpes(70, 88, 14, "#5aa5e0", 5, -150, -30)
    f += adulta(NAI53, 26, 94, 88, ((12, 62), (16, 72)), ((42, 60), (46, 70)), mira=(1, .1), boca="recta")
    f += paraugas(48, 76, .75, "#d8342c", aberto=False)
    return f


def conto_053_s1_4():
    f = cuarto("#efe4d4", "#c99a68", "#8a5a34", y=70) + lua_icona(142, 92, 26, ollos="abertos", cabeza=-8)
    olalla_botas = dict(OLALLA53, zapatos="#ffd23f")
    f += bota(66, 95, .75, "#ffd23f") + bota(96, 95, .75, "#ffd23f", espello=True)
    f += cr_sentada(olalla_botas, 52, 94, 52, mira=(1, .4), boca="sorriso", man_d=(68, 78))
    f += adulta(NAI53, 114, 95, 88, ((96, 62), (88, 72)), ((132, 62), (128, 72)), mira=(-1, .4), boca="sorriso")
    return f


def conto_053_s1_5():
    f = rua53()
    olalla_botas = dict(OLALLA53, zapatos="#ffd23f")
    f += cr(olalla_botas, 66, 72, 50, boca="aberta", ollos="risa", man_e=(48, 50), man_d=(84, 50))
    f += [ruta("M54 88 Q36 74 28 84 M86 88 Q104 74 112 84", s="#5aa5e0", sw=3.2)]
    f += calcetin(118, 86, .72, BRANCO, "#93c5fd") + golpes(118, 76, 6, "#e2a03c", 3, -140, -40)
    f += adulta(NAI53, 138, 94, 88, ((122, 62), (120, 72)), ((154, 62), (150, 72)), mira=(-1, .1), boca="sorriso", ollos="risa")
    return f


def conto_053_s1_6():
    f = rua53()
    # avó camiñando coma un pingüín coas botiñas amarelas nas puntas!
    f += adulta(AVO53, 102, 94, 88, ((84, 64), (80, 76)), ((120, 64), (124, 76)), mira=(-1, .2), boca="o", ollos="grandes")
    f += bota(88, 95, .48, "#ffd23f") + bota(116, 95, .48, "#ffd23f", espello=True)
    f += cr(OLALLA53, 42, 94, 52, mira=(1, -.1), boca="aberta", ollos="risa")
    return f


# ============================================================ 054 · Hugo
HUGO54 = dict(pel="#f6c39a", pelo="punta", cor_pelo="#6b3f1c", roupa="#ee8a2b", raias="#fed7aa", pantalon="#ee8a2b", zapatos="#5a3a2a")
AVOA54 = dict(tipo="adulta", pel="#f3c29c", pelo="mono", cor_pelo="#d8d5ce", roupa="#2f6fc4", falda="#4b5563", zapatos="#5a3a2a")
PAI54 = dict(tipo="adulta", pel="#f0b88e", pelo="curto", cor_pelo="#1f1a1a", roupa="#1f2937", pantalon="#4b5563", zapatos="#3b2a20", lentes=True)


def salon54():
    f = cuarto("#e2e8f0", "#c99a68", "#8a5a34", y=68) + chuvia_xanela(12, 8, 34, 28)
    f += [ruta("M24 14 L20 22 L26 22 L22 30", s="#ffd23f", sw=2.2)]
    return f


def mesa_mantel(x=64, y=94, w=68, h=40):
    return [rrect(x - w / 2, y - h, w, 10, 2, f="#fef3c7", s=LIÑA, sw=1.5),
            rrect(x - w / 2 + 2, y - h + 10, 6, h - 10, 1, f="#8a5a2b"),
            rrect(x + w / 2 - 8, y - h + 10, 6, h - 10, 1, f="#8a5a2b")]


def conto_054_s2_1():
    f = salon54() + mesa_mantel(66, 94, 70, 42) + lua_icona(86, 94, 24, ollos="abertos", cabeza=-8)
    f += cr_sentada(HUGO54, 56, 95, 44, mira=(0, .1), boca="o", ollos="grandes")
    f += adulta(AVOA54, 128, 94, 88, ((110, 60), (104, 68)), ((146, 62), (142, 72)), mira=(-1, -.2), boca="o")
    return f


def conto_054_s2_2():
    f = salon54() + mesa_mantel(66, 94, 70, 42)
    f += cr_sentada(HUGO54, 66, 95, 48, mira=(0, .1), boca="recta", ollos="enfadado")
    f += golpes(66, 66, 7, "#6b4bb0", 3, -40, 40)
    return f


def conto_054_s2_3():
    f = salon54() + mesa_mantel(46, 94, 58, 40)
    f += caixa(110, 95, 36, 20, "#c89a62")
    f += cr_sentada(HUGO54, 66, 95, 48, mira=(1, .2), boca="o", ollos="grandes")
    return f


def conto_054_s2_4():
    f = salon54() + lua_icona(144, 93, 26, ollos="abertos", cabeza=-8)
    f += caixa(74, 95, 38, 22, "#c89a62") + golpes(74, 70, 14, "#e2574c", 5, -150, -30)
    f += cr(HUGO54, 42, 95, 50, mira=(1, .2), boca="aberta", ollos="risa", man_e=(60, 72), man_d=(68, 72))
    f += adulta(AVOA54, 120, 94, 88, ((102, 50), (112, 42)), ((138, 50), (128, 42)), mira=(-1, .1), boca="o", ollos="grandes")
    return f


def conto_054_s2_5():
    f = salon54() + caixa(40, 95, 34, 18, "#c89a62")
    f += cr(HUGO54, 22, 95, 48, mira=(1, .2), boca="aberta", man_d=(36, 76))
    f += adulta(AVOA54, 122, 94, 86, ((104, 58), (108, 68)), ((140, 62), (136, 72)),
                cadeira=(122, 72), pe_e=(110, 92), pe_d=(134, 92), mira=(-1, .1), boca="sorriso")
    f += paraugas(122, 26, .95, "#d8342c", aberto=True)
    f += adulta(PAI54, 78, 95, 86, ((60, 70), (62, 86)), ((96, 70), (94, 86)),
                cadeira=(78, 76), pe_e=(62, 92), pe_d=(94, 92), mira=(0, .5), boca="sorriso")
    return f


def conto_054_s2_6():
    f = salon54() + caixa(36, 95, 34, 18, "#c89a62")
    f += cr(HUGO54, 18, 95, 48, mira=(1, .2), boca="aberta", man_d=(32, 76)) + golpes(36, 74, 8, "#e2574c", 3, -150, -30)
    f += adulta(PAI54, 80, 94, 88, ((62, 54), (76, 44)), ((98, 62), (94, 74)), mira=(0, 0), boca="recta", ollos="grandes")
    # paraugas diminuto de boneca que só tapa o nariz de papá!
    f += paraugas(80, 38, .32, "#f472b6", aberto=True)
    f += adulta(AVOA54, 130, 94, 86, ((112, 58), (116, 68)), ((148, 62), (144, 72)),
                cadeira=(130, 72), pe_e=(118, 92), pe_d=(142, 92), mira=(-1, .1), boca="aberta", ollos="risa")
    f += paraugas(130, 26, .88, "#d8342c", aberto=True)
    return f


_NOTAS = {
    "048_s4": ("Todos pisan forte e Carla vai de puntillas.", "Carla proba a pisar e prefire as puntillas.",
               "Carla xira e o barquiño de papel voa.", "Catro estatuas quietas cando para a música.",
               "Todos proban as puntillas e Carla dá un pum.", "A mestra cae no coxín a unha pata."),
    "049_s1": ("Estanque con néboa e sen patos.", "Lois corre gritando e non aparece ningún pato.",
               "Lois senta quieto no banco co avó.", "O pico do pato asoma entre as plantas.",
               "Tres patos pardos chegan ao banco.", "Un pato tira do cordón do avó."),
    "050_s2": ("O vento leva o sombreiro de Irene.", "O sombreiro está moi alto na copa da árbore.",
               "A frecha da veleta sinala a horta.", "O espantapáxaros leva o sombreiro.",
               "Irene conta tres sitios cos dedos.", "O avó busca as gafas e lévaas na fronte."),
    "051_s3": ("Rosa pisa follas coas botas vermellas.", "Un ourizo dormido entre as follas.",
               "Con pasos de xigante o ourizo móvese.", "Rosa mira a formiga e vai de puntillas.",
               "Rosa pasa de puntillas xunto ao ourizo grande.", "Papá pasa coma unha galiña."),
    "052_s4": ("Mateo quere morder a castaña con casca.", "A avoa abre a castaña e sae fume.",
               "A castaña queima e Mateo retira a man.", "Mateo e a avoa sopran a castaña.",
               "Mateo come feliz e conta tres pasos.", "O fume empaña as gafas da avoa."),
    "053_s1": ("Olalla salta no charco con zapatillas de tela.", "As zapatillas e os calcetíns empapados.",
               "De puntillas móllase igual.", "Olalla pon as botas amarelas.",
               "Coas botas amarelas os calcetíns están secos.", "O avó camiña coma un pingüín."),
    "054_s2": ("Hugo escóndese debaixo da mesa polo trono.", "Hugo fai brrr pequeniño.",
               "Hugo atopa unha caixa baleira.", "Hugo golpea a caixa coma un trono.",
               "A avoa abre o paraugas no salón.", "Papá leva un paraugas de boneca."),
}
ESCENAS = {f"conto_{c}_{i}": (globals()[f"conto_{c}_{i}"], n) for c, notas in _NOTAS.items() for i, n in enumerate(notas, 1)}
