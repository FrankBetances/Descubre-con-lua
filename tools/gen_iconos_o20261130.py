#!/usr/bin/env python3
"""Genera las 24 láminas vectoriales de iconos propios (O-20261130-1 · Fase 2)
y la hoja de contactos `docs/capturas/hoja_iconos_o20261130.png`.

Mismo formato y familia visual que `assets/brand/laminas/ico_estimulacion.json`:
  - Lienzo 100x100 (`vb: 100`, `vh: 100`)
  - Tarjeta base `rrect` (x=6, y=6, w=88, h=88, r=22, sw=3)
  - Formas `elipse`, `rrect`, `poli`, `ruta` (solo M, L, Q, C, Z absolutos)
  - Trazo grueso (`sw` 2.5-3.5) y colores planos coherentes con `palette.json`
    y la armonía de `ico_estimulacion.json`.
  - 100% creación geométrica propia (sin emoji, sin activos NC/ND).

Uso:
  python3 tools/gen_iconos_o20261130.py          # escribe los 24 JSON y la hoja PNG
  python3 tools/gen_iconos_o20261130.py --check  # falla si algún JSON no coincide o falta la hoja
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
LAMINAS_DIR = ROOT / "assets" / "brand" / "laminas"
HOJA_PNG = ROOT / "docs" / "capturas" / "hoja_iconos_o20261130.png"

# Paleta coherente con ico_estimulacion.json y assets/brand/palette.json
AMBER_BG = "#FFF4DF"
AMBER_STROKE = "#D97706"
AMBER_DARK = "#B45309"
AMBER_FILL = "#F59E0B"

TEAL_BG = "#E6FAF6"
TEAL_LIGHT = "#CCFBF1"
TEAL_STROKE = "#0F766E"
TEAL_MID = "#14B8A6"

BLUE_BG = "#E8F4F8"
BLUE_LIGHT = "#BAE6FD"
BLUE_STROKE = "#1B4965"
BLUE_MID = "#0284C7"

CORAL_BG = "#FFF0F3"
CORAL_LIGHT = "#F4A9B6"
CORAL_FILL = "#EF8296"
CORAL_STROKE = "#BE185D"

PLUM_BG = "#F3EEFF"
PLUM_LIGHT = "#DDD6FE"
PLUM_STROKE = "#6D28D9"
PLUM_MID = "#8B5CF6"

INK = "#141220"
SLATE = "#3D3949"
WHITE = "#FFFFFF"


def base_card(bg: str, stroke: str) -> dict[str, Any]:
    return {
        "t": "rrect",
        "x": 6,
        "y": 6,
        "w": 88,
        "h": 88,
        "r": 22,
        "f": bg,
        "s": stroke,
        "sw": 3,
    }


def star4(cx: float, cy: float, r_out: float, r_in: float, f: str, s: str, sw: float = 2.5) -> dict[str, Any]:
    pts = []
    for i in range(8):
        ang = -math.pi / 2 + i * math.pi / 4
        r = r_out if i % 2 == 0 else r_in
        pts.append([round(cx + r * math.cos(ang), 1), round(cy + r * math.sin(ang), 1)])
    return {"t": "poli", "p": pts, "f": f, "s": s, "sw": sw}


def star5(cx: float, cy: float, r_out: float, r_in: float, f: str, s: str, sw: float = 2.5) -> dict[str, Any]:
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = r_out if i % 2 == 0 else r_in
        pts.append([round(cx + r * math.cos(ang), 1), round(cy + r * math.sin(ang), 1)])
    return {"t": "poli", "p": pts, "f": f, "s": s, "sw": sw}


def build_icons() -> dict[str, dict[str, Any]]:
    """Define exactamente 24 iconos propios (20 de módulos + 4 de secciones)."""
    icons: dict[str, list[dict[str, Any]]] = {}

    # =========================================================================
    # A. COMPARTIDOS EXPLORAR + RECURSOS (5)
    # =========================================================================

    # 1. ico_ingles: globo de diálogo con ondas de voz + estrella de palabra
    icons["ico_ingles"] = [
        base_card(BLUE_BG, BLUE_STROKE),
        {"t": "elipse", "cx": 44, "cy": 48, "rx": 25, "ry": 21, "f": WHITE, "s": BLUE_STROKE, "sw": 3.5},
        {"t": "poli", "p": [[30, 64], [22, 79], [40, 68]], "f": WHITE, "s": BLUE_STROKE, "sw": 3},
        {"t": "elipse", "cx": 44, "cy": 48, "rx": 21, "ry": 17, "f": WHITE},
        {"t": "ruta", "d": "M32 48 Q44 37 56 48", "s": TEAL_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M36 55 Q44 47 52 55", "s": BLUE_MID, "sw": 3},
        {"t": "ruta", "d": "M70 34 Q78 44 70 54", "s": AMBER_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M77 27 Q88 44 77 61", "s": AMBER_FILL, "sw": 3},
        star4(74, 72, 10, 4, AMBER_FILL, AMBER_DARK, 2.5),
    ]

    # 2. ico_ciencia: matraz Erlenmeyer con líquido verde-azulado y burbujas
    icons["ico_ciencia"] = [
        base_card(TEAL_BG, TEAL_STROKE),
        {"t": "rrect", "x": 41, "y": 21, "w": 18, "h": 18, "r": 4, "f": WHITE, "s": TEAL_STROKE, "sw": 3},
        {"t": "poli", "p": [[41, 37], [59, 37], [77, 74], [23, 74]], "f": WHITE, "s": TEAL_STROKE, "sw": 3.5},
        {"t": "rrect", "x": 38, "y": 18, "w": 24, "h": 7, "r": 3.5, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3},
        {"t": "poli", "p": [[31, 59], [69, 59], [75, 72], [25, 72]], "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 43, "cy": 66, "rx": 4.5, "ry": 4.5, "f": WHITE, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 57, "cy": 63, "rx": 3.5, "ry": 3.5, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
        {"t": "elipse", "cx": 50, "cy": 49, "rx": 4, "ry": 4, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        star4(75, 29, 9, 3.5, AMBER_FILL, AMBER_DARK, 2.5),
    ]

    # 3. ico_contos_dialogados: dos bocadillos dialogando sobre libro cerrado
    icons["ico_contos_dialogados"] = [
        base_card(CORAL_BG, CORAL_STROKE),
        {"t": "rrect", "x": 22, "y": 58, "w": 56, "h": 20, "r": 6, "f": WHITE, "s": BLUE_STROKE, "sw": 3},
        {"t": "ruta", "d": "M28 65 L72 65", "s": AMBER_STROKE, "sw": 3},
        {"t": "ruta", "d": "M28 72 L60 72", "s": BLUE_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 38, "cy": 38, "rx": 18, "ry": 14, "f": AMBER_BG, "s": AMBER_DARK, "sw": 3},
        {"t": "poli", "p": [[28, 49], [24, 57], [36, 51]], "f": AMBER_BG, "s": AMBER_DARK, "sw": 2.5},
        {"t": "elipse", "cx": 64, "cy": 44, "rx": 16, "ry": 13, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 3},
        {"t": "poli", "p": [[70, 54], [75, 61], [63, 55]], "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 34, "cy": 38, "rx": 3, "ry": 3, "f": AMBER_DARK},
        {"t": "elipse", "cx": 42, "cy": 38, "rx": 3, "ry": 3, "f": AMBER_DARK},
        {"t": "elipse", "cx": 64, "cy": 44, "rx": 3.5, "ry": 3.5, "f": WHITE, "s": CORAL_STROKE, "sw": 2.5},
    ]

    # 4. ico_steam_do_ano: rueda dentada STEAM con brote/hoja y chispa
    icons["ico_steam_do_ano"] = [
        base_card(TEAL_BG, TEAL_STROKE),
        {"t": "rrect", "x": 44, "y": 17, "w": 12, "h": 66, "r": 4, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "rrect", "x": 17, "y": 44, "w": 66, "h": 12, "r": 4, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "poli", "p": [[25, 31], [31, 25], [75, 69], [69, 75]], "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "poli", "p": [[69, 25], [75, 31], [31, 75], [25, 69]], "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 50, "cy": 50, "rx": 22, "ry": 22, "f": WHITE, "s": TEAL_STROKE, "sw": 3.5},
        {"t": "elipse", "cx": 50, "cy": 50, "rx": 10, "ry": 10, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 3},
        star4(77, 23, 8, 3, AMBER_FILL, AMBER_DARK, 2.5),
    ]

    # 5. ico_ra: marco de cámara RA + cubo/silueta de Lúa con orejas
    icons["ico_ra"] = [
        base_card(BLUE_BG, BLUE_STROKE),
        {"t": "ruta", "d": "M20 34 L20 20 L34 20", "s": BLUE_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M66 20 L80 20 L80 34", "s": BLUE_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M20 66 L20 80 L34 80", "s": BLUE_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M66 80 L80 80 L80 66", "s": BLUE_STROKE, "sw": 3.5},
        {"t": "poli", "p": [[33, 42], [38, 25], [46, 37]], "f": CORAL_LIGHT, "s": SLATE, "sw": 3},
        {"t": "poli", "p": [[67, 42], [62, 25], [54, 37]], "f": CORAL_LIGHT, "s": SLATE, "sw": 3},
        {"t": "elipse", "cx": 50, "cy": 53, "rx": 20, "ry": 17, "f": WHITE, "s": SLATE, "sw": 3.5},
        {"t": "elipse", "cx": 43, "cy": 51, "rx": 3, "ry": 3.5, "f": INK},
        {"t": "elipse", "cx": 57, "cy": 51, "rx": 3, "ry": 3.5, "f": INK},
        {"t": "poli", "p": [[47, 57], [53, 57], [50, 61]], "f": CORAL_FILL, "s": SLATE, "sw": 2.5},
    ]

    # =========================================================================
    # B. SOLO EXPLORAR (5)
    # =========================================================================

    # 6. ico_contos: libro abierto con estrella mágica encima
    icons["ico_contos"] = [
        base_card(AMBER_BG, AMBER_STROKE),
        {"t": "rrect", "x": 18, "y": 40, "w": 32, "h": 38, "r": 6, "f": WHITE, "s": BLUE_STROKE, "sw": 3},
        {"t": "rrect", "x": 50, "y": 40, "w": 32, "h": 38, "r": 6, "f": WHITE, "s": BLUE_STROKE, "sw": 3},
        {"t": "ruta", "d": "M25 50 L43 50", "s": TEAL_STROKE, "sw": 3},
        {"t": "ruta", "d": "M25 59 L43 59", "s": TEAL_STROKE, "sw": 2.5},
        {"t": "ruta", "d": "M57 50 L75 50", "s": AMBER_DARK, "sw": 3},
        {"t": "ruta", "d": "M57 59 L75 59", "s": AMBER_DARK, "sw": 2.5},
        {"t": "ruta", "d": "M50 40 L50 78", "s": BLUE_STROKE, "sw": 3},
        star5(50, 26, 13, 5.5, AMBER_FILL, AMBER_DARK, 2.5),
    ]

    # 7. ico_movemento: arco de salto con estela y balón/cuerpo en movimiento
    icons["ico_movemento"] = [
        base_card(CORAL_BG, CORAL_STROKE),
        {"t": "ruta", "d": "M20 70 Q42 26 74 44", "s": TEAL_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M22 78 Q46 56 76 68", "s": AMBER_FILL, "sw": 3},
        {"t": "elipse", "cx": 26, "cy": 68, "rx": 7, "ry": 7, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 48, "cy": 42, "rx": 8, "ry": 8, "f": AMBER_BG, "s": AMBER_DARK, "sw": 2.5},
        {"t": "elipse", "cx": 72, "cy": 42, "rx": 12, "ry": 12, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 3},
        {"t": "elipse", "cx": 69, "cy": 39, "rx": 3.5, "ry": 3.5, "f": WHITE},
    ]

    # 8. ico_ler: tres cubos de letras encajados (A · B · C)
    icons["ico_ler"] = [
        base_card(BLUE_BG, BLUE_STROKE),
        {"t": "rrect", "x": 18, "y": 48, "w": 30, "h": 30, "r": 7, "f": WHITE, "s": BLUE_STROKE, "sw": 3},
        {"t": "rrect", "x": 52, "y": 48, "w": 30, "h": 30, "r": 7, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3},
        {"t": "rrect", "x": 35, "y": 18, "w": 30, "h": 30, "r": 7, "f": AMBER_BG, "s": AMBER_DARK, "sw": 3},
        {"t": "ruta", "d": "M44 39 L50 25 L56 39", "s": AMBER_DARK, "sw": 3},
        {"t": "ruta", "d": "M46 35 L54 35", "s": AMBER_DARK, "sw": 2.5},
        {"t": "ruta", "d": "M28 57 L28 70 L38 70", "s": BLUE_STROKE, "sw": 3},
        {"t": "elipse", "cx": 67, "cy": 63, "rx": 6.5, "ry": 6.5, "f": WHITE, "s": TEAL_STROKE, "sw": 3},
    ]

    # 9. ico_laminas: doble tarjeta ilustrada con paisaje (sol y monte)
    icons["ico_laminas"] = [
        base_card(TEAL_BG, TEAL_STROKE),
        {"t": "rrect", "x": 26, "y": 19, "w": 54, "h": 48, "r": 10, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3},
        {"t": "rrect", "x": 18, "y": 27, "w": 56, "h": 52, "r": 10, "f": WHITE, "s": BLUE_STROKE, "sw": 3.5},
        {"t": "elipse", "cx": 33, "cy": 42, "rx": 7, "ry": 7, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
        {"t": "poli", "p": [[23, 72], [40, 49], [54, 72]], "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3},
        {"t": "poli", "p": [[43, 72], [57, 54], [69, 72]], "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 2.5},
    ]

    # 10. ico_xogos_escoita: oreja amable + ondas concéntricas de escucha
    icons["ico_xogos_escoita"] = [
        base_card(PLUM_BG, PLUM_STROKE),
        {"t": "elipse", "cx": 42, "cy": 50, "rx": 18, "ry": 24, "f": WHITE, "s": PLUM_STROKE, "sw": 3.5},
        {"t": "elipse", "cx": 42, "cy": 48, "rx": 9, "ry": 14, "f": CORAL_BG, "s": CORAL_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 40, "cy": 54, "rx": 4.5, "ry": 5.5, "f": CORAL_FILL},
        {"t": "ruta", "d": "M65 38 Q74 50 65 62", "s": TEAL_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M73 30 Q86 50 73 70", "s": AMBER_STROKE, "sw": 3.5},
    ]

    # =========================================================================
    # C. SOLO RECURSOS (10)
    # =========================================================================

    # 11. ico_asembleas: corro circular alrededor de la estrella central
    icons["ico_asembleas"] = [
        base_card(TEAL_BG, TEAL_STROKE),
        {"t": "elipse", "cx": 50, "cy": 52, "rx": 24, "ry": 24, "f": WHITE, "s": TEAL_STROKE, "sw": 3},
        star4(50, 52, 11, 4.5, AMBER_FILL, AMBER_DARK, 2.5),
        {"t": "elipse", "cx": 50, "cy": 24, "rx": 7, "ry": 7, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 76, "cy": 46, "rx": 7, "ry": 7, "f": BLUE_LIGHT, "s": BLUE_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 66, "cy": 75, "rx": 7, "ry": 7, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 34, "cy": 75, "rx": 7, "ry": 7, "f": AMBER_BG, "s": AMBER_DARK, "sw": 2.5},
        {"t": "elipse", "cx": 24, "cy": 46, "rx": 7, "ry": 7, "f": PLUM_LIGHT, "s": PLUM_STROKE, "sw": 2.5},
    ]

    # 12. ico_dinamicas: red de conexiones activas entre piezas
    icons["ico_dinamicas"] = [
        base_card(BLUE_BG, BLUE_STROKE),
        {"t": "ruta", "d": "M30 68 L50 28 L72 68 Z", "s": BLUE_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M50 28 L50 56", "s": TEAL_STROKE, "sw": 3},
        {"t": "elipse", "cx": 50, "cy": 28, "rx": 10, "ry": 10, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 3},
        {"t": "elipse", "cx": 30, "cy": 68, "rx": 10, "ry": 10, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3},
        {"t": "elipse", "cx": 72, "cy": 68, "rx": 10, "ry": 10, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 3},
        {"t": "elipse", "cx": 50, "cy": 56, "rx": 6, "ry": 6, "f": WHITE, "s": BLUE_STROKE, "sw": 3},
    ]

    # 13. ico_cancions: corchea doble con puntos de pulso visual
    icons["ico_cancions"] = [
        base_card(CORAL_BG, CORAL_STROKE),
        {"t": "rrect", "x": 36, "y": 24, "w": 36, "h": 11, "r": 5, "f": CORAL_FILL, "s": CORAL_STROKE, "sw": 3},
        {"t": "ruta", "d": "M38 35 L38 64", "s": CORAL_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M70 35 L70 59", "s": CORAL_STROKE, "sw": 3.5},
        {"t": "elipse", "cx": 31, "cy": 66, "rx": 10, "ry": 8, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 3},
        {"t": "elipse", "cx": 63, "cy": 61, "rx": 10, "ry": 8, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 3},
        {"t": "elipse", "cx": 26, "cy": 81, "rx": 4, "ry": 4, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
        {"t": "elipse", "cx": 42, "cy": 81, "rx": 4, "ry": 4, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "elipse", "cx": 58, "cy": 81, "rx": 4, "ry": 4, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
        {"t": "elipse", "cx": 74, "cy": 81, "rx": 4, "ry": 4, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
    ]

    # 14. ico_programacion: cuadrícula de planificación mensual
    icons["ico_programacion"] = [
        base_card(BLUE_BG, BLUE_STROKE),
        {"t": "rrect", "x": 20, "y": 24, "w": 60, "h": 54, "r": 10, "f": WHITE, "s": BLUE_STROKE, "sw": 3.5},
        {"t": "rrect", "x": 20, "y": 24, "w": 60, "h": 15, "r": 8, "f": BLUE_LIGHT, "s": BLUE_STROKE, "sw": 3},
        {"t": "rrect", "x": 31, "y": 17, "w": 7, "h": 12, "r": 3.5, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
        {"t": "rrect", "x": 62, "y": 17, "w": 7, "h": 12, "r": 3.5, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
        {"t": "rrect", "x": 28, "y": 46, "w": 12, "h": 10, "r": 3, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "rrect", "x": 44, "y": 46, "w": 12, "h": 10, "r": 3, "f": AMBER_BG, "s": AMBER_DARK, "sw": 2.5},
        {"t": "rrect", "x": 60, "y": 46, "w": 12, "h": 10, "r": 3, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "rrect", "x": 28, "y": 61, "w": 12, "h": 10, "r": 3, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 2.5},
        {"t": "rrect", "x": 44, "y": 61, "w": 12, "h": 10, "r": 3, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "rrect", "x": 60, "y": 61, "w": 12, "h": 10, "r": 3, "f": BLUE_LIGHT, "s": BLUE_STROKE, "sw": 2.5},
    ]

    # 15. ico_repaso: rayo de memoria activa + flecha curva de retorno espaciado
    icons["ico_repaso"] = [
        base_card(AMBER_BG, AMBER_STROKE),
        {"t": "ruta", "d": "M24 50 Q26 24 52 24 Q74 24 76 46", "s": TEAL_STROKE, "sw": 3.5},
        {"t": "poli", "p": [[70, 42], [82, 42], [76, 53]], "f": TEAL_STROKE},
        {"t": "ruta", "d": "M76 56 Q72 78 48 78 Q28 78 25 58", "s": BLUE_STROKE, "sw": 3.5},
        {"t": "poli", "p": [[54, 30], [40, 52], [51, 52], [45, 71], [63, 47], [51, 47]], "f": AMBER_FILL, "s": AMBER_DARK, "sw": 3},
    ]

    # 16. ico_escoita: auriculares con almohadillas y onda suave
    icons["ico_escoita"] = [
        base_card(TEAL_BG, TEAL_STROKE),
        {"t": "ruta", "d": "M25 54 Q25 22 50 22 Q75 22 75 54", "s": BLUE_STROKE, "sw": 4},
        {"t": "rrect", "x": 18, "y": 48, "w": 14, "h": 26, "r": 7, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3},
        {"t": "rrect", "x": 68, "y": 48, "w": 14, "h": 26, "r": 7, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3},
        {"t": "ruta", "d": "M39 58 Q50 48 61 58", "s": AMBER_STROKE, "sw": 3.5},
        {"t": "elipse", "cx": 50, "cy": 65, "rx": 4, "ry": 4, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
    ]

    # 17. ico_colocacions: dos piezas de puzle / palabras encajadas
    icons["ico_colocacions"] = [
        base_card(CORAL_BG, CORAL_STROKE),
        {"t": "rrect", "x": 18, "y": 33, "w": 32, "h": 34, "r": 8, "f": WHITE, "s": BLUE_STROKE, "sw": 3.5},
        {"t": "rrect", "x": 50, "y": 33, "w": 32, "h": 34, "r": 8, "f": AMBER_BG, "s": AMBER_DARK, "sw": 3.5},
        {"t": "elipse", "cx": 50, "cy": 50, "rx": 8, "ry": 8, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 3},
        {"t": "ruta", "d": "M26 45 L39 45", "s": BLUE_STROKE, "sw": 3},
        {"t": "ruta", "d": "M26 55 L36 55", "s": TEAL_STROKE, "sw": 2.5},
        {"t": "ruta", "d": "M61 45 L74 45", "s": AMBER_DARK, "sw": 3},
        {"t": "ruta", "d": "M61 55 L71 55", "s": AMBER_DARK, "sw": 2.5},
    ]

    # 18. ico_sons: cuatro barras fonéticas de sonido equilibradas
    icons["ico_sons"] = [
        base_card(PLUM_BG, PLUM_STROKE),
        {"t": "rrect", "x": 22, "y": 42, "w": 11, "h": 24, "r": 5.5, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3},
        {"t": "rrect", "x": 37, "y": 24, "w": 11, "h": 52, "r": 5.5, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 3},
        {"t": "rrect", "x": 52, "y": 33, "w": 11, "h": 38, "r": 5.5, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 3},
        {"t": "rrect", "x": 67, "y": 28, "w": 11, "h": 46, "r": 5.5, "f": WHITE, "s": PLUM_STROKE, "sw": 3},
    ]

    # 19. ico_vocabulario: tres renglones ordenados con viñetas de color
    icons["ico_vocabulario"] = [
        base_card(BLUE_BG, BLUE_STROKE),
        {"t": "rrect", "x": 19, "y": 21, "w": 62, "h": 58, "r": 11, "f": WHITE, "s": BLUE_STROKE, "sw": 3.5},
        {"t": "elipse", "cx": 31, "cy": 35, "rx": 5, "ry": 5, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
        {"t": "ruta", "d": "M42 35 L71 35", "s": BLUE_STROKE, "sw": 3.5},
        {"t": "elipse", "cx": 31, "cy": 50, "rx": 5, "ry": 5, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "ruta", "d": "M42 50 L71 50", "s": TEAL_STROKE, "sw": 3.5},
        {"t": "elipse", "cx": 31, "cy": 65, "rx": 5, "ry": 5, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 2.5},
        {"t": "ruta", "d": "M42 65 L65 65", "s": SLATE, "sw": 3.5},
    ]

    # 20. ico_estratexias: bombilla cálida de idea pedagógica con rayos
    icons["ico_estratexias"] = [
        base_card(AMBER_BG, AMBER_STROKE),
        {"t": "elipse", "cx": 50, "cy": 43, "rx": 20, "ry": 20, "f": WHITE, "s": AMBER_DARK, "sw": 3.5},
        {"t": "elipse", "cx": 50, "cy": 43, "rx": 13, "ry": 13, "f": AMBER_FILL},
        {"t": "rrect", "x": 40, "y": 61, "w": 20, "h": 14, "r": 5, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3},
        {"t": "ruta", "d": "M43 79 L57 79", "s": BLUE_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M50 14 L50 20", "s": AMBER_STROKE, "sw": 3},
        {"t": "ruta", "d": "M24 27 L29 31", "s": AMBER_STROKE, "sw": 3},
        {"t": "ruta", "d": "M76 27 L71 31", "s": AMBER_STROKE, "sw": 3},
    ]

    # =========================================================================
    # D. CUATRO SECCIONES DE ESTIMULACIÓN (4)
    # =========================================================================

    # 21. ico_est_imitacion: dos caras espejo en sintonía (adulto y niño/Lúa)
    icons["ico_est_imitacion"] = [
        base_card(AMBER_BG, AMBER_STROKE),
        {"t": "elipse", "cx": 35, "cy": 50, "rx": 16, "ry": 18, "f": WHITE, "s": AMBER_DARK, "sw": 3.5},
        {"t": "elipse", "cx": 65, "cy": 54, "rx": 15, "ry": 16, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M29 48 Q35 43 41 48", "s": AMBER_DARK, "sw": 2.5},
        {"t": "ruta", "d": "M29 55 Q35 61 41 55", "s": TEAL_STROKE, "sw": 3},
        {"t": "ruta", "d": "M59 51 Q65 46 71 51", "s": TEAL_STROKE, "sw": 2.5},
        {"t": "ruta", "d": "M59 58 Q65 64 71 58", "s": AMBER_DARK, "sw": 3},
        star4(50, 24, 9, 3.5, AMBER_FILL, AMBER_DARK, 2.5),
    ]

    # 22. ico_est_expresiva: bocadillo luminoso con barras que crecen (palabras)
    icons["ico_est_expresiva"] = [
        base_card(CORAL_BG, CORAL_STROKE),
        {"t": "elipse", "cx": 48, "cy": 48, "rx": 27, "ry": 22, "f": WHITE, "s": CORAL_STROKE, "sw": 3.5},
        {"t": "poli", "p": [[31, 65], [23, 81], [42, 69]], "f": WHITE, "s": CORAL_STROKE, "sw": 3},
        {"t": "elipse", "cx": 48, "cy": 48, "rx": 23, "ry": 18, "f": WHITE},
        {"t": "rrect", "x": 31, "y": 50, "w": 8, "h": 11, "r": 3, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "rrect", "x": 44, "y": 43, "w": 8, "h": 18, "r": 3, "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
        {"t": "rrect", "x": 57, "y": 35, "w": 8, "h": 26, "r": 3, "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 2.5},
        star4(78, 24, 8, 3, AMBER_FILL, AMBER_DARK, 2.5),
    ]

    # 23. ico_est_receptiva: oreja atenta + ondas entrantes y estrella guía
    icons["ico_est_receptiva"] = [
        base_card(TEAL_BG, TEAL_STROKE),
        {"t": "elipse", "cx": 38, "cy": 52, "rx": 16, "ry": 22, "f": WHITE, "s": TEAL_STROKE, "sw": 3.5},
        {"t": "elipse", "cx": 38, "cy": 50, "rx": 8, "ry": 12, "f": TEAL_LIGHT, "s": TEAL_STROKE, "sw": 2.5},
        {"t": "ruta", "d": "M61 40 Q69 51 61 62", "s": BLUE_STROKE, "sw": 3.5},
        {"t": "ruta", "d": "M69 32 Q81 51 69 70", "s": AMBER_STROKE, "sw": 3.5},
        star4(76, 25, 8, 3, AMBER_FILL, AMBER_DARK, 2.5),
    ]

    # 24. ico_est_simbolico: caja de juego abierta de la que brotan una estrella y una corona
    icons["ico_est_simbolico"] = [
        base_card(PLUM_BG, PLUM_STROKE),
        {"t": "rrect", "x": 24, "y": 48, "w": 52, "h": 31, "r": 7, "f": WHITE, "s": PLUM_STROKE, "sw": 3.5},
        {"t": "poli", "p": [[24, 48], [17, 38], [44, 38], [50, 48]], "f": PLUM_LIGHT, "s": PLUM_STROKE, "sw": 3},
        {"t": "poli", "p": [[50, 48], [56, 38], [83, 38], [76, 48]], "f": CORAL_LIGHT, "s": CORAL_STROKE, "sw": 3},
        {"t": "poli", "p": [[38, 66], [38, 54], [45, 60], [50, 52], [55, 60], [62, 54], [62, 66]], "f": AMBER_FILL, "s": AMBER_DARK, "sw": 2.5},
        star5(50, 27, 11, 4.5, AMBER_FILL, AMBER_DARK, 2.5),
    ]

    assert len(icons) == 24, f"Se esperaban 24 iconos, hay {len(icons)}"
    return {
        k: {"vb": 100, "vh": 100, "formas": v}
        for k, v in icons.items()
    }


# ---------------------------------------------------------------------------
# Renderizador Pillow fiel a LaminaEscena (para hoja_iconos_o20261130.png)
# ---------------------------------------------------------------------------

_TOKEN_RE = re.compile(r"[MLQCZmlqcz]|-?\d*\.?\d+")


def _hex_to_rgba(color: str | None) -> tuple[int, int, int, int] | None:
    if not color:
        return None
    h = color.lstrip("#")
    if len(h) == 6:
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255
    if len(h) == 8:
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16)
    return None


def _eval_quad(p0: tuple[float, float], p1: tuple[float, float], p2: tuple[float, float], steps: int = 16):
    pts = []
    for i in range(1, steps + 1):
        t = i / steps
        mt = 1 - t
        x = mt * mt * p0[0] + 2 * mt * t * p1[0] + t * t * p2[0]
        y = mt * mt * p0[1] + 2 * mt * t * p1[1] + t * t * p2[1]
        pts.append((x, y))
    return pts


def _eval_cubic(
    p0: tuple[float, float],
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    steps: int = 20,
):
    pts = []
    for i in range(1, steps + 1):
        t = i / steps
        mt = 1 - t
        x = mt**3 * p0[0] + 3 * mt**2 * t * p1[0] + 3 * mt * t**2 * p2[0] + t**3 * p3[0]
        y = mt**3 * p0[1] + 3 * mt**2 * t * p1[1] + 3 * mt * t**2 * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def _parse_ruta(d: str) -> list[tuple[list[tuple[float, float]], bool]]:
    tokens = _TOKEN_RE.findall(d)
    subpaths: list[tuple[list[tuple[float, float]], bool]] = []
    cur: list[tuple[float, float]] = []
    pos = (0.0, 0.0)
    cmd = ""
    i = 0

    def num() -> float:
        nonlocal i
        v = float(tokens[i])
        i += 1
        return v

    while i < len(tokens):
        t = tokens[i]
        if t.isalpha():
            cmd = t.upper()
            i += 1
            if cmd == "Z":
                if cur:
                    subpaths.append((cur, True))
                    cur = []
                continue
        if cmd == "M":
            if cur:
                subpaths.append((cur, False))
            pos = (num(), num())
            cur = [pos]
            cmd = "L"
        elif cmd == "L":
            pos = (num(), num())
            cur.append(pos)
        elif cmd == "Q":
            p1 = (num(), num())
            p2 = (num(), num())
            cur.extend(_eval_quad(pos, p1, p2))
            pos = p2
        elif cmd == "C":
            p1 = (num(), num())
            p2 = (num(), num())
            p3 = (num(), num())
            cur.extend(_eval_cubic(pos, p1, p2, p3))
            pos = p3
        else:
            i += 1
    if cur:
        subpaths.append((cur, False))
    return subpaths


def render_lamina_png(data: dict[str, Any], size: int = 160) -> Image.Image:
    # Supersampling 2x para bordes suaves
    ss = size * 2
    vb = float(data.get("vb", 100))
    vh = float(data.get("vh", vb))
    scale = ss / max(vb, vh)
    img = Image.new("RGBA", (ss, ss), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img, "RGBA")

    for forma in data.get("formas", []):
        t = forma.get("t", "")
        fill = _hex_to_rgba(forma.get("f"))
        stroke = _hex_to_rgba(forma.get("s"))
        sw = max(1, int(round(float(forma.get("sw", 0)) * scale))) if stroke else 0

        if t == "rrect":
            x0 = float(forma["x"]) * scale
            y0 = float(forma["y"]) * scale
            x1 = (float(forma["x"]) + float(forma["w"])) * scale
            y1 = (float(forma["y"]) + float(forma["h"])) * scale
            r = float(forma.get("r", 0)) * scale
            draw.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill, outline=stroke, width=sw)
        elif t == "elipse":
            cx, cy = float(forma["cx"]) * scale, float(forma["cy"]) * scale
            rx, ry = float(forma["rx"]) * scale, float(forma["ry"]) * scale
            draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=stroke, width=sw)
        elif t == "poli":
            pts = [(float(px) * scale, float(py) * scale) for px, py in forma["p"]]
            if len(pts) >= 2:
                draw.polygon(pts, fill=fill)
                if stroke and sw > 0:
                    draw.line(pts + [pts[0]], fill=stroke, width=sw, joint="curve")
        elif t == "ruta":
            for pts, closed in _parse_ruta(str(forma.get("d", ""))):
                spts = [(x * scale, y * scale) for x, y in pts]
                if closed and fill and len(spts) >= 3:
                    draw.polygon(spts, fill=fill)
                if stroke and sw > 0 and len(spts) >= 2:
                    draw.line(spts + ([spts[0]] if closed else []), fill=stroke, width=sw, joint="curve")

    return img.resize((size, size), Image.Resampling.LANCZOS)


def build_contact_sheet(icons: dict[str, dict[str, Any]]) -> Image.Image:
    ref_path = LAMINAS_DIR / "ico_estimulacion.json"
    ref_data = json.loads(ref_path.read_text(encoding="utf-8"))
    items: list[tuple[str, dict[str, Any]]] = [("ico_estimulacion [REF]", ref_data)] + list(icons.items())

    cols = 5
    rows = math.ceil(len(items) / cols)
    cell_w, cell_h = 220, 210
    pad = 24
    header_h = 64
    w = cols * cell_w + pad * 2
    h = header_h + rows * cell_h + pad * 2

    sheet = Image.new("RGBA", (w, h), (251, 249, 245, 255))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    draw.text((pad, 20), "O-20261130-1 · Hoja de contactos: ico_estimulacion [REF] + 24 iconos propios (100x100)", fill=(20, 18, 32, 255), font=font)

    for idx, (label, data) in enumerate(items):
        r = idx // cols
        c = idx % cols
        x = pad + c * cell_w
        y = header_h + pad + r * cell_h
        if idx == 0:
            draw.rounded_rectangle([x + 8, y + 4, x + cell_w - 8, y + cell_h - 8], radius=14, fill=(255, 244, 223, 255), outline=(217, 119, 6, 255), width=2)
        else:
            draw.rounded_rectangle([x + 8, y + 4, x + cell_w - 8, y + cell_h - 8], radius=14, fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), width=1)
        icon_img = render_lamina_png(data, size=144)
        sheet.alpha_composite(icon_img, (x + (cell_w - 144) // 2, y + 14))
        draw.text((x + 18, y + 170), label, fill=(27, 73, 101, 255) if idx > 0 else (180, 83, 9, 255), font=font)

    return sheet.convert("RGB")


def serialize(data: dict[str, Any]) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    icons = build_icons()

    if args.check:
        errors: list[str] = []
        for clave, data in icons.items():
            path = LAMINAS_DIR / f"{clave}.json"
            if not path.exists():
                errors.append(f"Falta {path.relative_to(ROOT)}")
                continue
            expected = serialize(data)
            actual = path.read_text(encoding="utf-8")
            if actual != expected:
                errors.append(f"Desfasado {path.relative_to(ROOT)} (ejecuta python3 tools/gen_iconos_o20261130.py)")
        if not HOJA_PNG.exists():
            errors.append(f"Falta {HOJA_PNG.relative_to(ROOT)}")
        if errors:
            print("FALLO gen_iconos_o20261130:")
            for e in errors:
                print(f"  - {e}")
            return 1
        print(f"OK: {len(icons)} iconos propios al día y hoja de contactos en {HOJA_PNG.relative_to(ROOT)}.")
        return 0

    for clave, data in icons.items():
        path = LAMINAS_DIR / f"{clave}.json"
        path.write_text(serialize(data), encoding="utf-8")

    HOJA_PNG.parent.mkdir(parents=True, exist_ok=True)
    sheet = build_contact_sheet(icons)
    sheet.save(HOJA_PNG)
    print(f"Generados {len(icons)} iconos en {LAMINAS_DIR.relative_to(ROOT)} y hoja en {HOJA_PNG.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
