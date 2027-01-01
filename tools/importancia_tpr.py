#!/usr/bin/env python3
"""Mide de forma determinista la importancia de cada una de las 3945 palabras
inglesas de `assets/content/tpr/` usando cuatro señales extraídas del propio
repositorio (O-20261215-1, Paso 1).

Señales medidas:
  a) Frecuencia de uso habitual del inglés (`zipf` y `banda_frecuencia` en
     `assets/content/corpus/ingles_4000_uso_habitual.json`).
  b) Repetición dentro de la app: apariciones en cuentos (`biblioteca/` y
     `cuentos/`), lecciones (`leccions/`), asambleas (`asambleas_*` y
     `progresion/`), canciones (`cancions/`) y `tprAction` de otras palabras.
  c) Repetición entre cursos: en cuántos cursos distintos aparece hoy.
  d) Utilidad transversal: si sirve para varios pilares STEAM y para la rutina
     diaria del aula y de casa (saludar, pedir, comer, dormir, lavarse, jugar,
     cuerpo, familia, colores, números).

Uso:
  python3 tools/importancia_tpr.py             # imprime resumen y top por curso
  python3 tools/importancia_tpr.py --check     # verifica determinismo y coherencia con tpr_clasificacion.csv
"""

from __future__ import annotations

import csv
import glob
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TPR_DIR = RAIZ / "assets" / "content" / "tpr"
MODELO_PATH = TPR_DIR / "modelo.json"
CORPUS_PATH = RAIZ / "assets" / "content" / "corpus" / "ingles_4000_uso_habitual.json"
CSV_PATH = RAIZ / "tools" / "tpr_clasificacion.csv"

# ---------------------------------------------------------------------------
# PESOS DE LAS 4 SEÑALES (editables por una persona; suma máxima = 100.0)
# ---------------------------------------------------------------------------
# a) Frecuencia de uso habitual en inglés (zipf en ingles_4000_uso_habitual.json)
PESO_FRECUENCIA_CORPUS = 35.0
# b) Repetición real dentro de los contenidos de la app (cuentos, lecciones,
#    asambleas, canciones y tprAction de otras palabras)
PESO_REPETICION_APP = 30.0
# c) Presencia en más de un curso del trayecto 0-6
PESO_ENTRE_CURSOS = 10.0
# d) Utilidad transversal (múltiples pilares STEAM + rutinas aula/casa)
PESO_UTILIDAD_TRANSVERSAL = 25.0

# ---------------------------------------------------------------------------
# CORTES DE NIVEL POR CURSO (fijados por la simulación de 200 sesiones del Paso 4:
# caben exactamente las palabras que se dominan de verdad en un curso escolar
# manteniendo sesiones <= 300 s y sin cola creciente de repasos vencidos).
# ---------------------------------------------------------------------------
CUPO_PRIORITARIA_POR_CURSO: dict[str, int] = {
    "curso_0_2": 45,
    "curso_2_3": 45,
    "curso_3_4": 55,
    "curso_4_5": 55,
    "curso_5_6": 55,
}

CUPO_FRECUENTE_POR_CURSO: dict[str, int] = {
    "curso_0_2": 75,
    "curso_2_3": 75,
    "curso_3_4": 95,
    "curso_4_5": 95,
    "curso_5_6": 95,
}

# Umbrales mínimos orientativos (documentados para revisión manual)
UMBRAL_MIN_PRIORITARIA = 35.0
UMBRAL_MIN_FRECUENTE = 18.0

# ---------------------------------------------------------------------------
# LÉXICO DE UTILIDAD TRANSVERSAL (rutinas aula/casa + ejes STEAM transversales)
# ---------------------------------------------------------------------------
RUTINAS_AULA_CASA: dict[str, set[str]] = {
    "saludar_pedir": {
        "hello", "hi", "bye", "goodbye", "please", "thank", "thanks", "sorry",
        "yes", "no", "more", "again", "help", "wait", "stop", "go", "look",
        "listen", "come", "here", "there", "welcome", "friend", "teacher",
    },
    "comer": {
        "water", "milk", "eat", "drink", "apple", "banana", "bread", "cheese",
        "soup", "spoon", "fork", "cup", "bowl", "plate", "table", "chair",
        "hungry", "thirsty", "breakfast", "lunch", "dinner", "snack", "fruit",
        "bib", "bottle", "jug", "food", "cake", "egg", "rice", "juice",
    },
    "dormir": {
        "sleep", "bed", "cot", "blanket", "pillow", "night", "moon", "star",
        "quiet", "hush", "soft", "warm", "rest", "nap", "dream", "yawn",
        "dark", "lamp", "light", "calm", "rock", "cradle", "snuggle",
    },
    "lavarse_vestirse": {
        "wash", "soap", "towel", "bath", "brush", "clean", "dirty", "wet",
        "dry", "splash", "bubble", "nappy", "coat", "hat", "shoes", "socks",
        "boots", "shirt", "scarf", "gloves", "dress", "zip", "button",
    },
    "jugar_movimiento": {
        "play", "ball", "book", "toy", "block", "blocks", "box", "doll",
        "drum", "puzzle", "game", "jump", "clap", "walk", "run", "sit",
        "stand", "dance", "spin", "hop", "tiptoe", "wave", "hug", "touch",
        "push", "pull", "open", "close", "throw", "catch", "climb", "roll",
        "shake", "tap", "freeze", "stomp", "stretch", "bend", "turn",
    },
    "cuerpo": {
        "hand", "hands", "foot", "feet", "nose", "mouth", "eye", "eyes",
        "ear", "ears", "head", "hair", "face", "arm", "leg", "knee", "finger",
        "fingers", "toe", "toes", "tummy", "belly", "back", "heart", "cheek",
        "chin", "shoulder", "elbow", "body", "smile",
    },
    "familia": {
        "mama", "mummy", "mom", "papa", "daddy", "dad", "baby", "grandma",
        "grandad", "sister", "brother", "family", "home", "house", "room",
        "door", "window", "lap", "kiss", "love",
    },
    "colores": {
        "red", "blue", "yellow", "green", "orange", "black", "white", "pink",
        "purple", "brown", "grey", "gray", "gold", "silver", "colour", "color",
        "rainbow", "bright", "dark",
    },
    "numeros_medida": {
        "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
        "ten", "zero", "count", "first", "second", "last", "next", "big",
        "small", "little", "tall", "short", "long", "heavy", "light", "full",
        "empty", "fast", "slow", "high", "low", "many", "few", "half", "whole",
        "more", "less", "same", "different", "in", "out", "on", "under", "up",
        "down", "near", "far", "left", "right", "circle", "square", "triangle",
        "line", "round", "shape", "size", "measure", "pattern", "sort", "match",
    },
}

STEAM_TRANSVERSAL: dict[str, set[str]] = {
    "science": {
        "water", "sun", "rain", "wind", "snow", "cloud", "sky", "tree", "leaf",
        "flower", "seed", "plant", "root", "soil", "earth", "stone", "rock",
        "sand", "ice", "steam", "air", "fire", "hot", "cold", "warm", "cool",
        "wet", "dry", "melt", "freeze", "float", "sink", "grow", "living",
        "animal", "bird", "fish", "frog", "dog", "cat", "bee", "bug", "worm",
        "butterfly", "shadow", "light", "magnet", "gravity", "mix", "dissolve",
        "observe", "smell", "taste", "feel", "hear", "see", "nature", "weather",
        "season", "spring", "summer", "autumn", "winter", "garden", "forest",
        "river", "sea", "moon", "star", "day", "night",
    },
    "technology": {
        "switch", "button", "lamp", "clock", "wheel", "gear", "tool", "hammer",
        "scissors", "magnifying", "lens", "mirror", "screen", "robot", "code",
        "step", "order", "sequence", "start", "stop", "repeat", "loop", "signal",
        "beep", "click", "turn", "press", "push", "pull", "on", "off", "machine",
        "car", "train", "bus", "boat", "plane", "bike", "camera", "flashlight",
    },
    "engineering": {
        "build", "tower", "bridge", "wall", "roof", "house", "block", "blocks",
        "brick", "wood", "paper", "cardboard", "tape", "glue", "string", "rope",
        "stick", "box", "tube", "ramp", "balance", "strong", "soft", "hard",
        "heavy", "light", "tall", "short", "wide", "narrow", "fit", "join",
        "stack", "fold", "cut", "fix", "design", "test", "plan", "structure",
        "tunnel", "arch", "gate", "door", "window", "shelf", "cup", "spoon",
    },
    "arts": {
        "draw", "paint", "colour", "color", "red", "blue", "yellow", "green",
        "orange", "purple", "pink", "black", "white", "brush", "crayon", "pencil",
        "paper", "clay", "song", "sing", "music", "drum", "bell", "rhythm",
        "beat", "clap", "dance", "hum", "loud", "quiet", "soft", "sound",
        "voice", "story", "book", "picture", "shadow", "puppet", "mask",
        "sparkle", "rainbow", "art", "craft", "create", "imagine", "shape",
        "woof", "baa", "chirp", "roar", "buzz", "boom", "pop", "splash",
    },
    "maths": {
        "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
        "ten", "zero", "count", "number", "add", "plus", "more", "less", "equal",
        "same", "different", "pair", "double", "half", "whole", "circle",
        "square", "triangle", "rectangle", "star", "line", "point", "corner",
        "side", "round", "flat", "big", "small", "tall", "short", "long",
        "heavy", "light", "full", "empty", "first", "second", "third", "last",
        "before", "after", "pattern", "symmetry", "sort", "group", "measure",
        "ruler", "clock", "time", "in", "out", "on", "under", "up", "down",
        "left", "right", "near", "far", "top", "bottom", "middle", "between",
    },
}

TOKEN_RE = re.compile(r"[a-z]+")


STOPWORDS_EN = {
    "a", "an", "the", "it", "is", "are", "am", "be", "to", "of", "for",
    "with", "at", "by", "from", "this", "that", "my", "your", "our", "his",
    "her", "i", "me", "you", "we", "they", "and", "or", "so", "do", "does",
    "can", "let", "s", "t", "re", "ve", "ll",
}


def clave_en(texto: str) -> str:
    return texto.strip().lower()


def tokens_en(texto: str) -> list[str]:
    return TOKEN_RE.findall(texto.lower())


def _clave_sin_puntuacion(texto: str) -> str:
    return " ".join(re.sub(r"[^a-z0-9]+", " ", texto.lower()).split())


def cargar_corpus_zipf() -> dict[str, tuple[float, str, int]]:
    """Devuelve lemma -> (zipf, banda_frecuencia, id_global)."""
    datos = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
    out: dict[str, tuple[float, str, int]] = {}
    for item in datos:
        lemma = str(item.get("lemma", "")).strip().lower()
        if not lemma:
            continue
        zipf = float(item.get("zipf", 0.0))
        banda = str(item.get("banda_frecuencia", "4k"))
        id_global = int(item.get("id_global", 4000))
        if lemma not in out or zipf > out[lemma][0]:
            out[lemma] = (zipf, banda, id_global)
    return out


# Penalización progresiva por longitud para expresiones de varias palabras
# (O-20261216-1, Paso 2.1): evita que frases largas hereden la frecuencia alta
# de palabras sueltas y desplacen a sustantivos/verbos básicos de 1 palabra.
PENALIZACION_LONGITUD_STEP = 0.14
PENALIZACION_LONGITUD_MIN = 0.35

# Núcleo obligatorio que, si existe en el catálogo, debe vivir en curso_0_2 o
# curso_2_3 y nunca como complementaria (O-20261216-1, Paso 2.5).
NUCLEO_OBLIGATORIO_0_3: tuple[str, ...] = (
    "mummy", "daddy", "baby", "milk", "water", "ball", "dog", "cat",
    "duck", "car", "nose", "eyes", "shoe", "book", "hello", "eat",
    "sleep", "woof",
)

# Claves JSON que contienen texto real en inglés (nunca gl/es ni tprAction).
CLAVES_TEXTO_INGLES = {
    "en", "palabras", "frase_en", "ingles", "texto_en", "titulo_en",
    "word", "words", "prompt_en", "enunciado_en", "audio_en",
}

COMILLAS_EN_RE = re.compile(r"“([^”]+)”")


def _extraer_textos_en_json(obj) -> list[str]:
    """Extrae exclusivamente textos en inglés de los JSON de la app.
    En cuentos/asambleas, los campos en gl/es solo aportan citas explícitas en
    inglés entre comillas tipográficas “...”."""
    textos: list[str] = []
    if isinstance(obj, list):
        for el in obj:
            textos.extend(_extraer_textos_en_json(el))
    elif isinstance(obj, dict) and "misions" in obj:
        # Un cuento rehecho: sus palabras pesan lo mismo estén en el texto o en
        # una misión (en gallego, en castellano y en la lista), y su ficha de
        # significados no cuenta. Así rehacer un cuento no le quita
        # importancia a ninguna palabra.
        suyas = dict.fromkeys(
            w for p in obj["paginas"] + obj["misions"] for w in p["palabras"]
        )
        textos.extend(w for w in suyas for _ in range(3))
    elif isinstance(obj, dict):
        if obj.get("lang") == "en":
            for k in ("text", "speech"):
                v = obj.get(k)
                if isinstance(v, str) and v.strip():
                    textos.append(v)
        for k, v in obj.items():
            if k in CLAVES_TEXTO_INGLES:
                if isinstance(v, str) and v.strip():
                    textos.append(v)
                elif isinstance(v, list):
                    for item in v:
                        if isinstance(item, str) and item.strip():
                            textos.append(item)
                        else:
                            textos.extend(_extraer_textos_en_json(item))
                elif isinstance(v, dict):
                    textos.extend(_extraer_textos_en_json(v))
            elif k in ("texto", "texto_gl", "texto_es", "gl", "es"):
                if isinstance(v, str) and "“" in v:
                    textos.extend(COMILLAS_EN_RE.findall(v))
                elif isinstance(v, (dict, list)):
                    textos.extend(_extraer_textos_en_json(v))
            elif isinstance(v, (dict, list)):
                textos.extend(_extraer_textos_en_json(v))
    return textos


def contar_apariciones_app(tpr_items: list[dict]) -> tuple[Counter[str], Counter[str]]:
    """Cuenta apariciones de frases exactas y tokens SOLO en textos en inglés
    de la app (biblioteca, cuentos, lecciones, asambleas, progresión, canciones
    y órdenes en inglés de steam_do_mes.json). No trocea gl, es ni tprAction."""
    exact_counts: Counter[str] = Counter()
    token_counts: Counter[str] = Counter()

    def registrar_texto(txt: str) -> None:
        if not txt:
            return
        k = _clave_sin_puntuacion(txt)
        if k:
            exact_counts[k] += 1
        for tok in tokens_en(txt):
            token_counts[tok] += 1

    for pat in (
        "assets/content/biblioteca/*.json",
        "assets/content/cuentos/*.json",
        "assets/content/leccions/*.json",
        "assets/content/asambleas_primeiro_ciclo/*.json",
        "assets/content/asambleas_segundo_ciclo/*.json",
        "assets/content/progresion/*.json",
        "assets/content/cancions/*.json",
        "assets/content/steam/steam_do_mes.json",
    ):
        for ruta in sorted(glob.glob(str(RAIZ / pat))):
            try:
                data = json.loads(Path(ruta).read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            for txt in _extraer_textos_en_json(data):
                registrar_texto(txt)

    return exact_counts, token_counts


def cargar_tpr_completo() -> list[dict]:
    """Lee las 4000 entradas de assets/content/tpr/ en orden determinista."""
    modelo = json.loads(MODELO_PATH.read_text(encoding="utf-8"))
    items: list[dict] = []
    for curso in modelo["cursos"]:
        cid = curso["id"]
        for ruta in curso["meses"]:
            mes_data = json.loads((RAIZ / ruta).read_text(encoding="utf-8"))
            mes_cal = int(mes_data["mesCalendario"])
            orden_mes = int(mes_data["orden"])
            for sem in mes_data["semanas"]:
                sem_num = int(sem["semana"])
                for p in sem["palabras"]:
                    items.append(
                        {
                            "id": p["id"],
                            "en": p["en"],
                            "gl": p.get("gl", ""),
                            "es": p.get("es", ""),
                            "category": p.get("category", "noun"),
                            "tprAction": p.get("tprAction", {}),
                            "lamina": p.get("lamina"),
                            "volve": p.get("volve"),
                            "curso_origen": cid,
                            "mes_origen": mes_cal,
                            "orden_mes_origen": orden_mes,
                            "semana_origen": sem_num,
                        }
                    )
    return items


def calcular_importancias(tpr_items: list[dict] | None = None) -> dict[str, dict]:
    """Calcula las 4 señales y la puntuación final para cada palabra inglesa única (3945)."""
    if tpr_items is None:
        tpr_items = cargar_tpr_completo()

    corpus_zipf = cargar_corpus_zipf()
    exact_counts, token_counts = contar_apariciones_app(tpr_items)

    cursos_por_clave: dict[str, set[str]] = defaultdict(set)
    rep_en_by_clave: dict[str, str] = {}
    for item in tpr_items:
        k = clave_en(item["en"])
        cursos_por_clave[k].add(item["curso_origen"])
        rep_en_by_clave.setdefault(k, item["en"])

    resultados: dict[str, dict] = {}
    for k in sorted(cursos_por_clave.keys()):
        en_text = rep_en_by_clave[k]
        toks = tokens_en(en_text)
        content_toks = [t for t in toks if t not in STOPWORDS_EN] or toks
        k_plain = _clave_sin_puntuacion(en_text)
        n_toks = max(1, len(toks))
        len_factor = (
            1.0
            if n_toks == 1
            else max(
                PENALIZACION_LONGITUD_MIN,
                1.0 - PENALIZACION_LONGITUD_STEP * (n_toks - 1),
            )
        )

        # Señal (a): frecuencia propia en ingles_4000_uso_habitual.json o la
        # más baja de sus palabras de contenido, con penalización por longitud.
        zipf_vals = [corpus_zipf[t][0] for t in content_toks if t in corpus_zipf]
        if k_plain in corpus_zipf:
            zipf_val = corpus_zipf[k_plain][0] * len_factor
            banda = corpus_zipf[k_plain][1]
        elif zipf_vals:
            zipf_val = min(zipf_vals) * len_factor
            banda = max(
                (corpus_zipf[t][1] for t in content_toks if t in corpus_zipf),
                default="4k",
            )
        else:
            zipf_val = 0.0
            banda = "fuera"
        norm_corpus = max(0.0, min(1.0, (zipf_val - 2.2) / 5.0)) if zipf_val > 0 else 0.0
        pts_corpus = round(norm_corpus * PESO_FRECUENCIA_CORPUS, 2)

        # Señal (b): repetición dentro de la app (solo textos en inglés)
        if n_toks == 1:
            app_hits = token_counts.get(toks[0], 0)
        else:
            app_hits = exact_counts.get(k_plain, 0) * 3
        norm_app = min(1.0, math.log1p(app_hits) / math.log1p(120))
        pts_app = round(norm_app * PESO_REPETICION_APP, 2)

        # Señal (c): repetición entre cursos (1..5 cursos hoy)
        n_cursos = len(cursos_por_clave[k])
        norm_cursos = min(1.0, (n_cursos - 1) / 2.0) if n_cursos > 1 else 0.0
        pts_cursos = round(norm_cursos * PESO_ENTRE_CURSOS, 2)

        # Señal (d): utilidad transversal (rutinas aula/casa + múltiples pilares STEAM)
        rutinas_hit = sum(
            1 for vocab in RUTINAS_AULA_CASA.values() if any(t in vocab for t in content_toks)
        )
        steam_hit = sum(
            1 for vocab in STEAM_TRANSVERSAL.values() if any(t in vocab for t in content_toks)
        )
        raw_transv = min(1.0, (rutinas_hit * 0.45 + steam_hit * 0.28))
        norm_transversal = raw_transv * (1.0 if n_toks <= 2 else len_factor)
        pts_transversal = round(norm_transversal * PESO_UTILIDAD_TRANSVERSAL, 2)

        total = round(pts_corpus + pts_app + pts_cursos + pts_transversal, 2)

        resultados[k] = {
            "clave": k,
            "en": en_text,
            "zipf": round(zipf_val, 2),
            "banda": banda,
            "app_hits": app_hits,
            "cursos_hoy": n_cursos,
            "rutinas_hit": rutinas_hit,
            "steam_hit": steam_hit,
            "pts_corpus": pts_corpus,
            "pts_app": pts_app,
            "pts_cursos": pts_cursos,
            "pts_transversal": pts_transversal,
            "importancia": total,
        }

    return resultados


def comprobar_contra_csv() -> int:
    tpr_items = cargar_tpr_completo()
    scores = calcular_importancias(tpr_items)
    # Orden de Frank (20/12/2026): en 2-6 solo palabras de su edad; las demás
    # están en el archivo de rescate y, sumadas, siguen siendo las 3945.
    archivo = json.loads((RAIZ / "tools/curriculo/archivo_palabras_fuera_de_edad.json").read_text(encoding="utf-8"))
    rescatadas = {clave_en(p["en"]) for v in archivo.values() for p in v}
    if len(set(scores) | rescatadas) < 3945:
        print(f"FAIL: se esperaban al menos 3945 palabras distintas entre listas y archivo y hay {len(set(scores) | rescatadas)}", file=sys.stderr)
        return 1

    if not CSV_PATH.exists():
        print(f"FAIL: no existe {CSV_PATH}", file=sys.stderr)
        return 1

    errores: list[str] = []
    vistas = 0
    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            vistas += 1
            k = clave_en(row["en"])
            if k not in scores:
                errores.append(f"{row['id']}: palabra '{row['en']}' no encontrada en TPR")
                continue
            esperado = scores[k]["importancia"]
            actual = float(row["importancia"])
            if abs(esperado - actual) > 0.011:
                errores.append(
                    f"{row['id']} ({row['en']}): importancia CSV={actual} != calculada={esperado}"
                )
            if row["nivel"] not in ("prioritaria", "frecuente", "complementaria"):
                errores.append(f"{row['id']}: nivel inválido '{row['nivel']}'")

    if vistas != len(tpr_items):
        errores.append(f"CSV tiene {vistas} filas; las listas tienen {len(tpr_items)} huecos")

    if errores:
        for e in errores[:20]:
            print(f"FAIL: {e}", file=sys.stderr)
        print(f"Total errores: {len(errores)}", file=sys.stderr)
        return 1

    print(
        f"OK: importancia_tpr verificada en {len(tpr_items)} huecos / {len(scores)} palabras distintas "
        f"(coincidencia exacta con {CSV_PATH.name})."
    )
    return 0


def main() -> int:
    if "--check" in sys.argv:
        return comprobar_contra_csv()

    tpr_items = cargar_tpr_completo()
    scores = calcular_importancias(tpr_items)
    ordered = sorted(scores.values(), key=lambda r: (-r["importancia"], r["clave"]))
    print(f"Total huecos: {len(tpr_items)} | Palabras distintas: {len(scores)}")
    print(
        f"Pesos: corpus={PESO_FRECUENCIA_CORPUS}, app={PESO_REPETICION_APP}, "
        f"cursos={PESO_ENTRE_CURSOS}, transversal={PESO_UTILIDAD_TRANSVERSAL}"
    )
    print("Top 20 global:")
    for r in ordered[:20]:
        print(
            f"  {r['en']:20s} imp={r['importancia']:5.2f} "
            f"(zipf={r['zipf']}, app={r['app_hits']}, cursos={r['cursos_hoy']}, "
            f"rut={r['rutinas_hit']}, steam={r['steam_hit']})"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
