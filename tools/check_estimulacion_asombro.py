#!/usr/bin/env python3
"""Gate O-20261130-1: iconos propios en Explorar y Recursos, asombro STEAM en
los 50 experimentos, 50 piezas de xogo simbólico, 200 bloques en 4 secciones
atados ao experimento e á idade, e sen textos á man en EstimulacionScreen."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

CURSOS = ("curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6")
SECCIONS_ORDE = ["imitacion", "expresiva", "receptiva", "simbolico"]
ICONOS_SECCION = {
    "imitacion": "ico_est_imitacion",
    "expresiva": "ico_est_expresiva",
    "receptiva": "ico_est_receptiva",
    "simbolico": "ico_est_simbolico",
}
GRADUACION_ESPERADA = {
    "curso_0_2": ("real",),
    "curso_2_3": ("bonec", "muñec"),
    "curso_3_4": ("outro", "otro"),
    "curso_4_5": ("papel", "secuenci"),
    "curso_5_6": ("papel", "secuenci"),
}


def _nonempty_loc(val: object, ctx: str, fallos: list[str]) -> None:
    if not isinstance(val, dict):
        fallos.append(f"{ctx}: debe ser obxecto gl/es")
        return
    for lang in ("gl", "es"):
        txt = val.get(lang)
        if not isinstance(txt, str) or not txt.strip():
            fallos.append(f"{ctx}.{lang}: baleiro ou ausente")


def main() -> int:
    fallos: list[str] = []

    # 1. 50 experimentos STEAM con asombro en gl e es.
    steam_raw = json.loads(
        (RAIZ / "assets/content/steam/steam_do_mes.json").read_text(encoding="utf-8")
    )
    exps = steam_raw.get("experimentos", [])
    steam_map: dict[tuple[str, int], dict] = {}
    if len(exps) != 50:
        fallos.append(f"steam_do_mes.json: agardaba 50 experimentos, hai {len(exps)}")
    for e in exps:
        key = (e.get("curso", ""), int(e.get("mes", 0)))
        steam_map[key] = e
        _nonempty_loc(e.get("asombro"), f"{e.get('id', key)}.asombro", fallos)

    # 2. 50 pezas de xogo_simbolico.json graduadas por idade.
    xogo_raw = json.loads(
        (RAIZ / "assets/content/escoita/xogo_simbolico.json").read_text(encoding="utf-8")
    )
    piezas = xogo_raw.get("piezas", [])
    if len(piezas) != 50:
        fallos.append(f"xogo_simbolico.json: agardaba 50 pezas, hai {len(piezas)}")
    vistos_xogo: set[tuple[str, int]] = set()
    for p in piezas:
        curso = p.get("curso", "")
        mes = int(p.get("mes", 0))
        mes_cal = int(p.get("mes_calendario", 0))
        vistos_xogo.add((curso, mes))
        exp = steam_map.get((curso, mes_cal))
        if exp is None:
            fallos.append(f"xogo_simbolico ({curso}, m{mes}): sen experimento STEAM en mes_cal={mes_cal}")
        else:
            if p.get("steam_id") != exp.get("id"):
                fallos.append(
                    f"xogo_simbolico ({curso}, m{mes}): steam_id={p.get('steam_id')} != {exp.get('id')}"
                )
            for lang in ("gl", "es"):
                if p.get("steam_titulo", {}).get(lang) != exp.get("titulo", {}).get(lang):
                    fallos.append(
                        f"xogo_simbolico ({curso}, m{mes}): steam_titulo.{lang} non coincide con {exp.get('id')}"
                    )
        for campo in (
            "steam_titulo",
            "parte_steam",
            "graduacion",
            "asombro",
            "espera_adulto",
            "que_fai_adulto",
            "que_fai_neno",
            "frase_modelo",
        ):
            _nonempty_loc(p.get(campo), f"xogo_simbolico({curso},m{mes}).{campo}", fallos)
        grad_txt = (
            str(p.get("graduacion", {}).get("gl", ""))
            + " "
            + str(p.get("graduacion", {}).get("es", ""))
        ).lower()
        esperadas = GRADUACION_ESPERADA.get(curso, ())
        if esperadas and not any(tok in grad_txt for tok in esperadas):
            fallos.append(
                f"xogo_simbolico ({curso}, m{mes}): graduacion «{grad_txt.strip()}» fóra de etapa"
            )
    for c in CURSOS:
        for m in range(1, 11):
            if (c, m) not in vistos_xogo:
                fallos.append(f"xogo_simbolico.json: falta ({c}, mes {m})")

    # 3. 50 x 4 = 200 bloques en seccions_asombro.json atados ao STEAM e ao asombro.
    sec_raw = json.loads(
        (RAIZ / "assets/content/escoita/seccions_asombro.json").read_text(encoding="utf-8")
    )
    entradas = sec_raw.get("entradas", [])
    if len(entradas) != 50:
        fallos.append(f"seccions_asombro.json: agardaba 50 entradas, hai {len(entradas)}")
    vistos_sec: set[tuple[str, int]] = set()
    for ent in entradas:
        curso = ent.get("curso", "")
        mes = int(ent.get("mes", 0))
        mes_cal = int(ent.get("mes_calendario", 0))
        vistos_sec.add((curso, mes))
        exp = steam_map.get((curso, mes_cal))
        seccions = ent.get("seccions", {})
        if set(seccions.keys()) != set(SECCIONS_ORDE):
            fallos.append(f"seccions_asombro ({curso}, m{mes}): seccións={list(seccions.keys())}")
            continue
        for sec_k in SECCIONS_ORDE:
            b = seccions[sec_k]
            ctx = f"seccions_asombro({curso},m{mes}).{sec_k}"
            for campo in ("steam_titulo", "parte_steam", "asombro", "espera_adulto", "accion"):
                _nonempty_loc(b.get(campo), f"{ctx}.{campo}", fallos)
            if exp is not None:
                if b.get("steam_id") != exp.get("id"):
                    fallos.append(f"{ctx}: steam_id={b.get('steam_id')} != {exp.get('id')}")
                for lang in ("gl", "es"):
                    if b.get("steam_titulo", {}).get(lang) != exp.get("titulo", {}).get(lang):
                        fallos.append(f"{ctx}.steam_titulo.{lang} non coincide con {exp.get('id')}")
                    if b.get("asombro", {}).get(lang) != exp.get("asombro", {}).get(lang):
                        fallos.append(f"{ctx}.asombro.{lang} non coincide con {exp.get('id')}")
    for c in CURSOS:
        for m in range(1, 11):
            if (c, m) not in vistos_sec:
                fallos.append(f"seccions_asombro.json: falta ({c}, mes {m})")

    # 4. estimulacion_ui.json: 4 seccións na orde exacta e iconas existentes.
    ui_raw = json.loads(
        (RAIZ / "assets/content/escoita/estimulacion_ui.json").read_text(encoding="utf-8")
    )
    for k in ("asombro_mes", "seccions_titulo", "seccions_subtitulo", "etiquetas_seccion"):
        if k not in ui_raw:
            fallos.append(f"estimulacion_ui.json: falta clave «{k}»")
    secs_ui = ui_raw.get("seccions", [])
    if [s.get("clave") for s in secs_ui] != SECCIONS_ORDE:
        fallos.append(
            f"estimulacion_ui.json: orde de seccións {[s.get('clave') for s in secs_ui]} != {SECCIONS_ORDE}"
        )
    for idx, s in enumerate(secs_ui):
        clave = s.get("clave", "")
        esp_ico = ICONOS_SECCION.get(clave)
        if s.get("icono") != esp_ico:
            fallos.append(f"estimulacion_ui.json[{idx}]: icono={s.get('icono')} != {esp_ico}")
        if s.get("numero") != str(idx + 1):
            fallos.append(f"estimulacion_ui.json[{idx}]: numero={s.get('numero')} != {idx + 1}")
        _nonempty_loc(s.get("titulo"), f"estimulacion_ui.seccions[{clave}].titulo", fallos)
        _nonempty_loc(s.get("espera_adulto"), f"estimulacion_ui.seccions[{clave}].espera_adulto", fallos)

    # 5. Iconos propios en Explorar e Recursos + existencia de todas as láminas ico_*.json.
    explorar = (RAIZ / "lib/features/familias/views/explorar_familias_screen.dart").read_text(encoding="utf-8")
    recursos = (RAIZ / "lib/features/docentes/views/recursos_docentes_screen.dart").read_text(encoding="utf-8")

    if re.search(r"_Modulo\([\s\S]*?Icons\.", explorar):
        fallos.append("explorar_familias_screen.dart: algún _Modulo aínda usa Icons.*")
    if re.search(r"\bicona\s*:\s*Icons\.", explorar):
        fallos.append("explorar_familias_screen.dart: queda un campo icona: Icons.*")
    if re.search(r"'\s*recurso_[a-z0-9_]+'\s*,\s*Icons\.", recursos):
        fallos.append("recursos_docentes_screen.dart: algún recurso aínda usa Icons.*")

    iconos_explorar = re.findall(r"laminaClave:\s*'(ico_[a-z0-9_]+)'", explorar)
    iconos_recursos = re.findall(r"'(ico_[a-z0-9_]+)'", recursos)
    if len(iconos_explorar) != 11:
        fallos.append(f"explorar_familias_screen.dart: agardaba 11 láminas ico_*, atopadas {len(iconos_explorar)}")
    if len(iconos_recursos) != 16:
        fallos.append(f"recursos_docentes_screen.dart: agardaba 16 láminas ico_*, atopadas {len(iconos_recursos)}")

    todos_icos = set(iconos_explorar) | set(iconos_recursos) | set(ICONOS_SECCION.values())
    for ico in sorted(todos_icos):
        ruta = RAIZ / "assets/brand/laminas" / f"{ico}.json"
        if not ruta.is_file():
            fallos.append(f"falta a lámina vectorial {ruta.relative_to(RAIZ)}")

    # 6. EstimulacionScreen sen textos gl/es escritos á man en Dart.
    est_screen = (RAIZ / "lib/features/estimulacion/views/estimulacion_screen.dart").read_text(encoding="utf-8")
    if "LocalizedString(" in est_screen:
        fallos.append("estimulacion_screen.dart: contén LocalizedString(...) á man en Dart")

    # 7. Xerador determinista dos 24 iconos novos en verde.
    gen = subprocess.run(
        [sys.executable, str(RAIZ / "tools/gen_iconos_o20261130.py"), "--check"],
        capture_output=True,
        text=True,
    )
    if gen.returncode != 0:
        fallos.append(f"gen_iconos_o20261130.py --check fallou: {(gen.stdout + gen.stderr).strip()}")

    if fallos:
        print("FALLO (O-20261130-1):")
        for f in fallos:
            print(f"  - {f}")
        return 1

    print(
        f"OK: O-20261130-1 verificado — 50 experimentos con asombro, 50 pezas de xogo simbólico, "
        f"200 bloques en 4 seccións, {len(todos_icos)} láminas ico_* propias sen Icons.* de módulo."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
