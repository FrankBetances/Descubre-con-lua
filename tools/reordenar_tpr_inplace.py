#!/usr/bin/env python3
"""Aplica `tools/tpr_clasificacion.csv` in-place sobre `assets/content/tpr/`
conservando los 4000 huecos, las 3945 palabras inglesas distintas, todos los `id`,
textos (`en`, `gl`, `es`), `tprAction`, `category` y `lamina` (O-20261215-1, Paso 2).

Uso:
  python3 tools/reordenar_tpr_inplace.py           # aplica el CSV a assets/content/tpr/
  python3 tools/reordenar_tpr_inplace.py --check   # verifica que JSON y CSV coinciden y cumplen todas las reglas
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import importancia_tpr as imp

RAIZ = Path(__file__).resolve().parent.parent
TPR_DIR = RAIZ / "assets" / "content" / "tpr"
MODELO_PATH = TPR_DIR / "modelo.json"
CSV_PATH = RAIZ / "tools" / "tpr_clasificacion.csv"
STEAM_PATH = RAIZ / "assets" / "content" / "steam" / "steam_do_mes.json"
VOICE_CORPUS_PATH = RAIZ / "voice-corpus.json"
LAMINAS_DIR = RAIZ / "assets" / "brand" / "laminas"

CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
MESES_ORDEN = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]
NIVEL_ORDEN = {"prioritaria": 0, "frecuente": 1, "complementaria": 2}
BLOQUE_ORDEN = {
    "onomatopoeia": 0,
    "core_noun": 1,
    "tpr_verb": 2,
    "adjective_opposite": 3,
    "functional_phrase": 4,
}
PILARES_STEAM_VALIDOS = {
    "science",
    "technology",
    "engineering",
    "arts",
    "maths",
    "core_language",
}
PILARES_CINCO = {"science", "technology", "engineering", "arts", "maths"}


def cargar_csv() -> dict[str, dict]:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Falta {CSV_PATH}")
    filas: dict[str, dict] = {}
    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            rid = row["id"].strip()
            if rid in filas:
                raise ValueError(f"ID duplicado en CSV: {rid}")
            filas[rid] = {
                "id": rid,
                "en": row["en"],
                "curso_origen": row["curso_origen"],
                "curso_destino": row["curso_destino"],
                "mes_destino": int(row["mes_destino"]),
                "semana_destino": int(row["semana_destino"]),
                "curriculum_block": row["curriculum_block"],
                "steam_pillar": row["steam_pillar"],
                "semantic_field": row["semantic_field"],
                "importancia": round(float(row["importancia"]), 2),
                "nivel": row["nivel"],
                "motivo": row["motivo"],
            }
    return filas


def leer_json_actuales() -> tuple[dict, dict[tuple[str, int], tuple[Path, dict]], dict[str, dict]]:
    modelo = json.loads(MODELO_PATH.read_text(encoding="utf-8"))
    meses_archivos: dict[tuple[str, int], tuple[Path, dict]] = {}
    palabras_por_id: dict[str, dict] = {}
    for c in modelo["cursos"]:
        cid = c["id"]
        for ruta in c["meses"]:
            p = RAIZ / ruta
            data = json.loads(p.read_text(encoding="utf-8"))
            mes_cal = int(data["mesCalendario"])
            meses_archivos[(cid, mes_cal)] = (p, data)
            for s in data["semanas"]:
                for w in s["palabras"]:
                    wid = w["id"]
                    if wid in palabras_por_id:
                        raise ValueError(f"ID duplicado en TPR JSON: {wid}")
                    palabras_por_id[wid] = w
    return modelo, meses_archivos, palabras_por_id


def construir_nuevo_estado(
    filas_csv: dict[str, dict],
    meses_archivos: dict[tuple[str, int], tuple[Path, dict]],
    palabras_por_id: dict[str, dict],
) -> dict[tuple[str, int], dict]:
    # Agrupar por (curso_destino, mes_destino, semana_destino)
    por_destino: dict[tuple[str, int, int], list[dict]] = defaultdict(list)

    # Detectar primera aparición de cada palabra inglesa para mantener `volve` coherente
    def _clave_en(texto: str) -> str:
        return " ".join(re.sub(r"[^a-z0-9]+", " ", texto.lower()).split())

    primera_por_en: dict[str, str] = {}
    for wid, meta in sorted(
        filas_csv.items(),
        key=lambda kv: (
            CURSOS.index(kv[1]["curso_destino"]),
            MESES_ORDEN.index(kv[1]["mes_destino"]),
            kv[1]["semana_destino"],
            kv[0],
        ),
    ):
        en_key = _clave_en(meta["en"])
        primera_por_en.setdefault(en_key, meta["curso_destino"])

    for wid, orig in palabras_por_id.items():
        if wid not in filas_csv:
            raise ValueError(f"ID {wid} presente en JSON pero ausente en CSV")
        meta = filas_csv[wid]
        nuevo = dict(orig)
        # Campos obligatorios intactos: id, en, gl, es, tprAction, category, lamina
        nuevo["steam_pillar"] = meta["steam_pillar"]
        nuevo["curriculum_block"] = meta["curriculum_block"]
        nuevo["semantic_field"] = meta["semantic_field"]
        nuevo["importancia"] = meta["importancia"]
        nuevo["nivel"] = meta["nivel"]

        en_key = _clave_en(orig["en"])
        primer_curso = primera_por_en[en_key]
        if meta["curso_destino"] != primer_curso:
            nuevo["volve"] = primer_curso
        else:
            nuevo.pop("volve", None)

        por_destino[(meta["curso_destino"], meta["mes_destino"], meta["semana_destino"])].append(
            nuevo
        )

    # Ordenar dentro de cada semana: prioritaria -> frecuente -> complementaria,
    # y dentro de cada nivel: onomatopoeia/core_noun -> tpr_verb -> adjective_opposite -> functional_phrase.
    # Luego asignar curriculum_order (1..N dentro de cada curso).
    nuevos_meses: dict[tuple[str, int], dict] = {}
    for cid in CURSOS:
        order_in_curso = 0
        for mes in MESES_ORDEN:
            _, orig_mes = meses_archivos[(cid, mes)]
            mes_copia = dict(orig_mes)
            semanas_nuevas = []
            for s in orig_mes["semanas"]:
                sem_num = int(s["semana"])
                lista = list(por_destino.get((cid, mes, sem_num), []))
                lista.sort(
                    key=lambda w: (
                        NIVEL_ORDEN[w["nivel"]],
                        # O-20261216-2: dentro de cada nivel, primero las
                        # palabras de la escena de la semana.
                        0 if filas_csv[w["id"]].get("motivo", "").startswith("escena") else 1,
                        BLOQUE_ORDEN[w["curriculum_block"]],
                        -float(w["importancia"]),
                        w["id"],
                    )
                )
                for w in lista:
                    order_in_curso += 1
                    w["curriculum_order"] = order_in_curso
                sem_copia = dict(s)
                sem_copia["palabras"] = lista
                semanas_nuevas.append(sem_copia)
            mes_copia["semanas"] = semanas_nuevas
            nuevos_meses[(cid, mes)] = mes_copia

    return nuevos_meses


def aplicar() -> int:
    filas_csv = cargar_csv()
    _, meses_archivos, palabras_por_id = leer_json_actuales()
    nuevos_meses = construir_nuevo_estado(filas_csv, meses_archivos, palabras_por_id)

    for key, nuevo_mes in nuevos_meses.items():
        ruta, _ = meses_archivos[key]
        ruta.write_text(
            json.dumps(nuevo_mes, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    print("Aplicado tools/tpr_clasificacion.csv sobre los 50 ficheros de assets/content/tpr/.")
    return comprobar()


def comprobar() -> int:
    errores: list[str] = []
    try:
        filas_csv = cargar_csv()
        _, meses_archivos, palabras_por_id = leer_json_actuales()
    except Exception as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 1

    # 1. Total exacto de huecos (4000) y palabras distintas (3945)
    # O-20261217-7: el currículo 2-6 añade palabras y quita repeticiones; la regla
    # de cero pérdida sigue: ninguna de las 3945 palabras de antes puede faltar.
    if len(palabras_por_id) != len(filas_csv):
        errores.append(f"Huecos en JSON = {len(palabras_por_id)} != filas en CSV = {len(filas_csv)}")

    en_set = {w["en"].strip().lower() for w in palabras_por_id.values()}
    base = {l.strip() for l in (RAIZ / "tools/curriculo/palabras_base_3945.txt").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")}
    # Orden de Frank (20/12/2026): en 2-6 solo palabras de su edad. Las que
    # salieron de las listas no se pierden: están en el archivo de rescate.
    archivo = json.loads((RAIZ / "tools/curriculo/archivo_palabras_fuera_de_edad.json").read_text(encoding="utf-8"))
    rescatadas = {p["en"].strip().lower() for v in archivo.values() for p in v}
    # O-20261220-3: las 3417 vuelven a las listas; las 29 que se escriben igual
    # que otra en inglés (salvo signos) entran una vez, con esa otra.
    _reg = RAIZ / "tools/curriculo/palabras_devueltas_20261220.json"
    if _reg.exists():
        _r = json.loads(_reg.read_text(encoding="utf-8"))
        rescatadas |= {p["en"].strip().lower() for p in _r["entradas"] if p["id"] in _r["fusionadas"]}
    perdidas = base - en_set - rescatadas
    if perdidas:
        errores.append(f"Se han perdido {len(perdidas)} palabras del banco: {sorted(perdidas)[:10]}")

    if set(palabras_por_id.keys()) != set(filas_csv.keys()):
        faltan = set(filas_csv.keys()) - set(palabras_por_id.keys())
        sobran = set(palabras_por_id.keys()) - set(filas_csv.keys())
        errores.append(f"IDs no coinciden entre CSV y JSON (faltan={len(faltan)}, sobran={len(sobran)})")

    # 2. Voces y láminas existentes
    voice_corpus = json.loads(VOICE_CORPUS_PATH.read_text(encoding="utf-8"))["corpus"]
    voice_en = {v["text"].strip().lower() for v in voice_corpus if v.get("lang") == "en"}
    laminas_en_disco = {p.stem for p in LAMINAS_DIR.iterdir() if p.is_file()}

    # 3. STEAM del mes conservado (50 experimentos)
    steam_exps = json.loads(STEAM_PATH.read_text(encoding="utf-8"))["experimentos"]
    steam_keys = {(e["curso"], int(e["mes"])) for e in steam_exps}

    for cid in CURSOS:
        pilares_curso: set[str] = set()
        expected_order = 0
        for mes in MESES_ORDEN:
            if (cid, mes) not in steam_keys:
                errores.append(f"Falta experimento STEAM para ({cid}, mes {mes})")
            _, data = meses_archivos[(cid, mes)]
            for s in data["semanas"]:
                sem_num = int(s["semana"])
                tema = s.get("tema") or {}
                if not tema.get("es") or not tema.get("gl"):
                    errores.append(f"{cid} m{mes} s{sem_num}: semana sin tema en es/gl")
                last_nivel_rank = -1
                for w in s["palabras"]:
                    wid = w["id"]
                    meta = filas_csv.get(wid)
                    if not meta:
                        errores.append(f"{wid}: ausente en CSV")
                        continue
                    if (
                        meta["curso_destino"] != cid
                        or meta["mes_destino"] != mes
                        or meta["semana_destino"] != sem_num
                    ):
                        errores.append(
                            f"{wid}: ubicación JSON ({cid}, m{mes}, s{sem_num}) != "
                            f"CSV ({meta['curso_destino']}, m{meta['mes_destino']}, s{meta['semana_destino']})"
                        )
                    if w["en"] != meta["en"]:
                        errores.append(f"{wid}: texto en cambió ({w['en']} != {meta['en']})")

                    # Sin frases multipalabra ni estructuras complejas en 0-2 ni 2-3, ni
                    # expresiones de >2 palabras en prioritaria/frecuente de 0-3 (Paso 2.5)
                    if cid in ("curso_0_2", "curso_2_3"):
                        n_toks_w = len(imp.tokens_en(w["en"]))
                        if w.get("category") == "complex":
                            errores.append(f"{wid}: category=complex prohibida en {cid}")
                        if w.get("category") == "phrase" and n_toks_w > 1:
                            errores.append(f"{wid}: frase multipalabra '{w['en']}' prohibida en {cid}")
                        if w.get("curriculum_block") == "functional_phrase" and n_toks_w > 1:
                            errores.append(f"{wid}: curriculum_block=functional_phrase multipalabra prohibido en {cid}")
                        if n_toks_w > 2 and w.get("nivel") in ("prioritaria", "frecuente"):
                            errores.append(
                                f"{wid}: expresión de {n_toks_w} palabras '{w['en']}' "
                                f"prohibida en {w.get('nivel')} de {cid}"
                            )

                    # Campos añadidos obligatorios
                    nivel = w.get("nivel")
                    if nivel not in NIVEL_ORDEN:
                        errores.append(f"{wid}: nivel inválido '{nivel}'")
                    else:
                        if NIVEL_ORDEN[nivel] < last_nivel_rank:
                            errores.append(
                                f"{cid} m{mes} s{sem_num}: orden de niveles roto en {wid} ({nivel})"
                            )
                        last_nivel_rank = NIVEL_ORDEN[nivel]

                    pillar = w.get("steam_pillar")
                    if pillar not in PILARES_STEAM_VALIDOS:
                        errores.append(f"{wid}: steam_pillar inválido '{pillar}'")
                    else:
                        pilares_curso.add(pillar)

                    if w.get("curriculum_block") not in BLOQUE_ORDEN:
                        errores.append(f"{wid}: curriculum_block inválido '{w.get('curriculum_block')}'")
                    if not w.get("semantic_field"):
                        errores.append(f"{wid}: falta semantic_field")
                    if w.get("importancia") != meta["importancia"]:
                        errores.append(f"{wid}: importancia JSON != CSV")

                    expected_order += 1
                    if w.get("curriculum_order") != expected_order:
                        errores.append(
                            f"{wid}: curriculum_order={w.get('curriculum_order')}, esperado={expected_order}"
                        )

                    # Audio y lámina intactos
                    if w["en"].strip().lower() not in voice_en:
                        errores.append(f"{wid}: '{w['en']}' sin voz en voice-corpus.json")
                    lam = w.get("lamina")
                    if lam and lam not in laminas_en_disco:
                        errores.append(f"{wid}: lámina '{lam}' no existe en assets/brand/laminas/")

        faltan_pilares = PILARES_CINCO - pilares_curso
        if faltan_pilares:
            errores.append(f"{cid}: faltan pilares STEAM {sorted(faltan_pilares)}")

    # Gate Paso 2.5 (O-20261216-1): toda palabra del núcleo obligatorio 0-3
    # que exista en el catálogo debe estar en curso_0_2 o curso_2_3 y nunca
    # como complementaria.
    por_en: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for wid, meta in filas_csv.items():
        por_en[meta["en"].strip().lower()].append(
            (wid, meta["curso_destino"], meta["nivel"])
        )
    for palabra in imp.NUCLEO_OBLIGATORIO_0_3:
        entradas = por_en.get(palabra)
        if not entradas:
            continue
        for wid, c, n in entradas:
            if c not in ("curso_0_2", "curso_2_3") or n == "complementaria":
                errores.append(
                    f"Paso 2.5: entrada {wid} ('{palabra}') en {c}/{n} (debe estar en curso_0_2/curso_2_3 y no complementaria)"
                )

    if errores:
        for e in errores[:30]:
            print(f"FAIL: {e}", file=sys.stderr)
        print(f"Total errores: {len(errores)}", file=sys.stderr)
        return 1

    print(
        f"OK: reordenar_tpr_inplace verificado ({len(palabras_por_id)} huecos, {len(en_set)} distintas, ninguna de las 3945 perdida, "
        "0 frases/complejas ni >2 palabras en 0-2/2-3, núcleo 0-3 verificado, "
        "5 pilares STEAM por curso, temas/STEAM/audios/láminas intactos)."
    )
    return 0


if __name__ == "__main__":
    if "--check" in sys.argv:
        raise SystemExit(comprobar())
    raise SystemExit(aplicar())
