#!/usr/bin/env python3
"""Genera `tools/tpr_clasificacion.csv` a partir de las señales medidas por
`tools/importancia_tpr.py`, los 50 experimentos STEAM de `assets/content/steam/steam_do_mes.json`
y los temas semanales de `assets/content/tpr/` (O-20261215-1, Paso 2.1-2.5).

No edita los JSON de `assets/content/tpr/`: solo produce el CSV revisable por
una persona. La aplicación a los JSON la hace `tools/reordenar_tpr_inplace.py`.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import importancia_tpr as imp

RAIZ = Path(__file__).resolve().parent.parent
TPR_DIR = RAIZ / "assets" / "content" / "tpr"
MODELO_PATH = TPR_DIR / "modelo.json"
STEAM_PATH = RAIZ / "assets" / "content" / "steam" / "steam_do_mes.json"
CSV_PATH = RAIZ / "tools" / "tpr_clasificacion.csv"

CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
MESES_ORDEN = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]

ONOMATOPOEIAS = {
    "woof", "baa", "moo", "meow", "quack", "oink", "beep", "splash", "pop",
    "boom", "buzz", "chirp", "roar", "hush", "coo", "drip", "pitter-patter",
    "tick", "tock", "tick-tock", "ding", "dong", "ding-dong", "bang", "honk",
    "whoosh", "crunch", "squeak", "purr", "tweet", "peep", "hum", "cluck",
    "neigh", "hiss", "ribbit", "vroom", "choo-choo", "snap", "tap", "clap",
    "stomp", "thump", "plop", "swish", "rustle", "rattle", "jingle", "shhh",
    "shh", "boing", "zoom", "crackle", "fizz", "gurgle", "slurp", "chomp",
    "sniff", "achoo", "yawn", "giggle", "boo", "peekaboo", "peek-a-boo",
}

SENSORY_CONCRETE_0_2 = {
    "wet", "dry", "warm", "cold", "hot", "soft", "loud", "quiet", "big",
    "small", "little", "round", "red", "blue", "yellow", "green", "orange",
    "black", "white", "pink", "dark", "bright", "light", "clean", "sweet",
    "shiny", "smooth", "bumpy", "fluffy", "cuddly", "cosy", "cozy", "snug",
}

SENSORY_CONTRAST_2_3 = SENSORY_CONCRETE_0_2 | {
    "hard", "fast", "slow", "tall", "short", "long", "heavy", "full", "empty",
    "dirty", "cool", "high", "low", "wide", "narrow", "thick", "thin", "rough",
    "sticky", "slippery", "squishy", "bouncy", "heavy", "flat", "sharp",
    "purple", "brown", "grey", "gray", "gold", "silver", "open", "shut",
    "closed", "happy", "hungry", "thirsty", "sleepy", "tired", "new", "old",
}

SPATIAL_WORDS = {
    "in", "out", "on", "under", "up", "down", "over", "behind", "beside",
    "between", "next", "near", "far", "inside", "outside", "above", "below",
    "through", "around", "across", "left", "right", "top", "bottom", "middle",
    "front", "back", "here", "there",
}

CARE_BODY_0_2 = {
    "mama", "mummy", "papa", "daddy", "baby", "cot", "bed", "blanket", "nappy",
    "bib", "dummy", "lap", "nursery", "cradle", "cuddle", "hug", "kiss", "rock",
    "snuggle", "sleep", "nap", "bath", "water", "milk", "bottle", "cup", "spoon",
    "nose", "mouth", "eye", "eyes", "ear", "ears", "hand", "hands", "foot",
    "feet", "head", "tummy", "belly", "knee", "toe", "toes", "finger", "fingers",
    "hair", "cheek", "chin", "face", "arm", "leg", "smile", "ball", "book",
    "dog", "cat", "duck", "cow", "bird", "fish", "sheep", "pig", "frog", "bear",
    "sun", "moon", "star", "rain", "leaf", "flower", "tree", "stone", "bubble",
    "light", "shadow", "sound", "drum", "bell", "song", "box", "basket", "towel",
    "sponge", "soap", "coat", "hat", "shoe", "shoes", "sock", "socks",
}

PILLAR_KEYWORDS: dict[str, set[str]] = {
    "science": imp.STEAM_TRANSVERSAL["science"] | {
        "water", "sponge", "wet", "dry", "ice", "melt", "float", "sink", "leaf",
        "plant", "seed", "root", "soil", "mud", "sand", "stone", "rock", "wind",
        "rain", "snow", "cloud", "sun", "moon", "star", "shadow", "light", "heart",
        "ear", "eye", "nose", "mouth", "skin", "animal", "bird", "fish", "frog",
        "bug", "bee", "worm", "butterfly", "dog", "cat", "cow", "duck", "bear",
        "weather", "storm", "rainbow", "warm", "cold", "hot", "cool", "freeze",
        "steam", "air", "bubble", "smell", "taste", "hear", "see", "feel", "grow",
        "feather", "shell", "bark", "petal", "stem", "puddle", "river", "sea",
    },
    "technology": imp.STEAM_TRANSVERSAL["technology"] | {
        "button", "switch", "lamp", "torch", "flashlight", "clock", "timer",
        "wheel", "gear", "lever", "pulley", "lens", "magnifying", "mirror",
        "scissors", "hammer", "wrench", "tool", "phone", "bell", "whistle",
        "train", "bus", "car", "boat", "ship", "plane", "bike", "scooter",
        "rocket", "robot", "code", "step", "sequence", "loop", "signal", "screen",
        "zip", "buckle", "velcro", "tap", "faucet", "key", "lock", "hook", "peg",
    },
    "engineering": imp.STEAM_TRANSVERSAL["engineering"] | {
        "build", "tower", "bridge", "wall", "roof", "house", "tent", "den",
        "tunnel", "arch", "ramp", "slope", "track", "road", "gate", "door",
        "window", "shelf", "table", "chair", "box", "basket", "crate", "bucket",
        "block", "blocks", "brick", "wood", "plank", "stick", "tube", "roll",
        "cardboard", "tape", "glue", "string", "rope", "knot", "stack", "balance",
        "lean", "hold", "support", "strong", "sturdy", "fold", "cut", "join",
        "fit", "fix", "repair", "design", "plan", "test", "measure", "suitcase",
    },
    "arts": imp.STEAM_TRANSVERSAL["arts"] | {
        "paint", "draw", "colour", "color", "crayon", "pencil", "brush", "chalk",
        "clay", "dough", "paper", "collage", "print", "stamp", "cut", "fold",
        "red", "blue", "yellow", "green", "orange", "purple", "pink", "black",
        "white", "brown", "gold", "silver", "rainbow", "sparkle", "bright",
        "song", "sing", "music", "rhythm", "beat", "drum", "flute", "shaker",
        "maraca", "bell", "hum", "clap", "dance", "twirl", "spin", "puppet",
        "story", "book", "picture", "mask", "stage", "theatre", "sound", "voice",
        "echo", "whisper", "shout", "loud", "quiet",
    } | ONOMATOPOEIAS,
    "maths": imp.STEAM_TRANSVERSAL["maths"] | {
        "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
        "ten", "zero", "count", "number", "pair", "double", "half", "whole",
        "more", "less", "many", "few", "all", "none", "some", "each", "every",
        "same", "different", "equal", "match", "sort", "group", "pattern",
        "symmetry", "mirror", "circle", "square", "triangle", "rectangle",
        "oval", "diamond", "star", "line", "curve", "corner", "side", "edge",
        "big", "small", "little", "tall", "short", "long", "wide", "narrow",
        "heavy", "light", "full", "empty", "first", "second", "third", "last",
        "next", "before", "after", "early", "late", "fast", "slow", "ruler",
        "scale", "weigh", "map", "grid", "row", "column",
    } | SPATIAL_WORDS,
}

FENOMENO_TO_PILLARS: dict[str, tuple[str, ...]] = {
    "materia": ("science", "engineering"),
    "acustica": ("arts", "science"),
    "cinematica": ("engineering", "technology", "science"),
    "optica": ("science", "arts", "technology"),
    "logica": ("maths", "technology", "core_language"),
}


def clasificar_bloque(item: dict) -> str:
    cat = item["category"]
    en_low = item["en"].strip().lower()
    toks = imp.tokens_en(en_low)
    if en_low in ONOMATOPOEIAS or (len(toks) == 1 and toks[0] in ONOMATOPOEIAS):
        return "onomatopoeia"
    if cat == "noun":
        return "core_noun"
    if cat == "verb":
        return "tpr_verb"
    if cat == "adjective":
        return "adjective_opposite"
    return "functional_phrase"


def clasificar_pilar_steam(item: dict, block: str) -> str:
    toks = set(imp.tokens_en(item["en"]))
    es_gl_toks = set(
        re.findall(
            r"[a-záéíóúñ]+",
            f"{item['es']} {item['gl']} {(item.get('tprAction') or {}).get('es', '')}".lower(),
        )
    )
    if block == "onomatopoeia":
        return "arts"
    scores: dict[str, int] = {}
    for pillar, kw in PILLAR_KEYWORDS.items():
        scores[pillar] = len(toks & kw) * 3

    # Apoyo semántico en español/gallego para palabras sin coincidencia inglesa directa
    es_hints = {
        "science": {"agua", "auga", "sol", "lluvia", "choiva", "hoja", "folla", "árbol", "árbore", "flor", "animal", "perro", "gato", "pájaro", "pez", "hielo", "xeo", "caliente", "frío", "mojado", "seco", "viento", "vento", "nube", "barro", "piedra", "pedra", "luz", "sombra", "semilla", "semente", "corazón"},
        "technology": {"botón", "interruptor", "lámpara", "reloj", "reloxo", "rueda", "roda", "engranaje", "tijeras", "tesoiras", "lupa", "espejo", "espello", "tren", "coche", "barco", "avión", "bici", "herramienta", "ferramenta", "código", "secuencia", "paso", "linterna"},
        "engineering": {"torre", "puente", "ponte", "casa", "puerta", "porta", "ventana", "xanela", "caja", "caixa", "bloque", "construir", "apilar", "equilibrio", "rampa", "túnel", "pared", "techo", "cuerda", "corda", "madera", "madeira", "papel", "cartón", "cesta", "maleta"},
        "arts": {"pintar", "dibujar", "debuxar", "color", "cor", "rojo", "azul", "amarillo", "verde", "cera", "pincel", "canción", "cantar", "música", "ritmo", "tambor", "flauta", "sonido", "son", "bailar", "cuento", "conto", "marioneta", "arcoíris"},
        "maths": {"uno", "dos", "tres", "cuatro", "cinco", "contar", "número", "círculo", "cuadrado", "triángulo", "forma", "grande", "pequeño", "alto", "bajo", "largo", "corto", "lleno", "vacío", "pesado", "ligero", "primero", "último", "patrón", "simetría", "igual", "dentro", "fuera", "encima", "debajo", "arriba", "abajo", "mapa"},
    }
    for pillar, kw in es_hints.items():
        scores[pillar] = scores.get(pillar, 0) + len(es_gl_toks & kw)

    best_pillar = max(scores, key=lambda p: (scores[p], -list(PILLAR_KEYWORDS.keys()).index(p)))
    if scores[best_pillar] > 0:
        return best_pillar
    return "core_language"


def clasificar_campo_semantico(item: dict, block: str, pillar: str) -> str:
    toks = set(imp.tokens_en(item["en"]))
    if block == "onomatopoeia":
        return "onomatopoeia"
    if toks & imp.RUTINAS_AULA_CASA["cuerpo"]:
        return "body_care"
    if toks & imp.RUTINAS_AULA_CASA["familia"]:
        return "family_home"
    if toks & imp.RUTINAS_AULA_CASA["comer"]:
        return "food_table"
    if toks & imp.RUTINAS_AULA_CASA["dormir"] or toks & imp.RUTINAS_AULA_CASA["lavarse_vestirse"]:
        return "daily_routines"
    if toks & imp.RUTINAS_AULA_CASA["colores"]:
        return "colors_shapes"
    if toks & SPATIAL_WORDS:
        return "spatial_logic"
    if block == "tpr_verb":
        return "movement_tpr"
    if block == "adjective_opposite":
        return "sensory_contrast"
    if block == "functional_phrase":
        return "communication_chunks"
    return {
        "science": "nature_matter",
        "technology": "tools_tech",
        "engineering": "building_objects",
        "arts": "music_art",
        "maths": "numbers_measure",
        "core_language": "everyday_world",
    }[pillar]


NUCLEO_0_2 = {
    "mummy", "daddy", "baby", "milk", "water", "ball", "dog", "cat",
    "duck", "nose", "eyes", "hello", "sleep", "woof", "book",
}

NUCLEO_2_3 = {
    "car", "shoe", "eat",
}

RUTINAS_DOS_PALABRAS_0_3 = {
    "bye bye", "all gone", "night night", "peek a boo", "tick tock",
    "ding dong", "choo choo", "pitter patter", "wake up", "sit down",
    "stand up", "clean up", "tidy up", "good morning", "good night",
    "thank you", "big hug", "wash hands", "come here", "look up",
}

TPR_VERBS_2_3 = {
    "clap", "jump", "run", "walk", "sit", "stand", "drink", "wash", "hug",
    "wave", "open", "close", "push", "pull", "throw", "catch", "dance",
    "spin", "hop", "tap", "look", "listen", "touch", "stop", "go", "come",
    "play", "sing", "kick", "roll", "shake", "blow", "pour", "stir", "dig",
    "swim", "fly", "climb", "crawl", "hide", "find", "give", "take", "hold",
    "drop", "lift", "turn", "press", "point", "smile", "laugh", "cry",
    "kiss", "cuddle", "rest", "nap", "wake", "brush", "dry", "splash",
    "stomp", "tiptoe", "stretch", "bend", "march", "swing", "slide",
}


def decidir_curso_destino(
    item: dict,
    block: str,
    pillar: str,
    score_info: dict,
) -> tuple[str, str]:
    """Decide la edad POR PALABRA (nunca por el curso donde estaba) según
    O-20261216-1 Paso 2.3-2.5."""
    cat = item["category"]
    en_low = item["en"].strip().lower()
    en_plain = imp._clave_sin_puntuacion(en_low)
    toks = imp.tokens_en(en_low)
    n_toks = len(toks)
    toks_set = set(toks)
    zipf = float(score_info.get("zipf", 0.0))

    # 1. Núcleo obligatorio de 0-3 (Paso 2.5)
    if en_low in NUCLEO_0_2:
        return "curso_0_2", "núcleo obligatorio 0-2: palabra base concreta de alta frecuencia"
    if en_low in NUCLEO_2_3:
        return "curso_2_3", "núcleo obligatorio 2-3: palabra base concreta de alta frecuencia"

    # 2. Onomatopeyas puras o dobles (nunca phrase/complex) -> curso_0_2
    if block == "onomatopoeia" and n_toks <= 2 and cat not in ("phrase", "complex"):
        return "curso_0_2", "onomatopeya/sonido inicial para 0-2"

    # 3. Rutinas de 2 palabras muy frecuentes permitidas en 0-3
    if n_toks == 2 and en_plain in RUTINAS_DOS_PALABRAS_0_3 and cat not in ("phrase", "complex"):
        if en_plain in {"bye bye", "all gone", "night night", "big hug", "peek a boo", "tick tock", "ding dong", "choo choo"}:
            return "curso_0_2", "rutina/onomatopeya doble muy frecuente para 0-2"
        return "curso_2_3", "rutina TPR de 2 palabras muy frecuente para 2-3"

    # 4. Frases, estructuras complejas o expresiones de >2 palabras ->
    #    repartidas entre curso_4_5 y curso_5_6 (nunca 0-2 ni 2-3, sin
    #    concentrarlas en curso_3_4).
    if cat in ("phrase", "complex") or n_toks > 2:
        if cat == "complex" or n_toks >= 5:
            return "curso_5_6", "estructura comunicativa/STEAM compleja para 5-6"
        if n_toks == 4 or "?" in en_low or "!" in en_low:
            # Reparto equilibrado entre 4-5 y 5-6 según complejidad y pilar
            if "?" in en_low or pillar in ("maths", "technology"):
                return "curso_5_6", "pregunta o estructura STEAM avanzada para 5-6"
            return "curso_4_5", "estructura funcional de 3-4 palabras para 4-5"
        # Expresiones de 2-3 palabras (sintagma nominal / acción encadenada)
        if n_toks == 2 and cat == "phrase" and (toks_set & (SENSORY_CONCRETE_0_2 | SPATIAL_WORDS)):
            return "curso_3_4", "sintagma breve espacial o de cualidad para 3-4"
        return "curso_4_5", "expresión multipalabra / acción encadenada para 4-5"

    # 5. Expresiones de exactamente 2 palabras (no phrase/complex ni rutina 0-3)
    if n_toks == 2:
        if toks_set & (SPATIAL_WORDS | SENSORY_CONCRETE_0_2 | imp.RUTINAS_AULA_CASA["colores"]):
            return "curso_3_4", "sintagma de 2 palabras con color/cualidad/espacio para 3-4"
        if pillar in ("science", "engineering", "technology", "maths"):
            return "curso_4_5", "expresión STEAM de 2 palabras para 4-5"
        return "curso_4_5", "expresión de 2 palabras para 4-5"

    # 6. A partir de aquí: palabras sueltas (n_toks == 1)
    tok = toks[0] if toks else en_low

    if cat == "noun":
        if tok in CARE_BODY_0_2:
            return "curso_0_2", "sustantivo concreto inmediato de cuerpo/apego/entorno para 0-2"
        if tok in (
            imp.RUTINAS_AULA_CASA["comer"]
            | imp.RUTINAS_AULA_CASA["familia"]
            | imp.RUTINAS_AULA_CASA["cuerpo"]
            | imp.RUTINAS_AULA_CASA["lavarse_vestirse"]
            | imp.RUTINAS_AULA_CASA["dormir"]
            | imp.RUTINAS_AULA_CASA["jugar_movimiento"]
        ):
            if zipf >= 4.5:
                return "curso_0_2", "sustantivo cotidiano de alta frecuencia para 0-2"
            return "curso_2_3", "sustantivo concreto de rutina cotidiana para 2-3"
        if zipf >= 4.7:
            return "curso_2_3", "sustantivo concreto frecuente para 2-3"
        if zipf >= 3.8:
            return "curso_3_4", "sustantivo de bloque STEAM inicial para 3-4"
        if zipf >= 3.0:
            return "curso_4_5", "sustantivo STEAM estructurado para 4-5"
        return "curso_5_6", "sustantivo específico puente a Primaria para 5-6"

    if cat == "verb":
        if tok in CARE_BODY_0_2:
            return "curso_0_2", "acción inmediata de apego/rutina para 0-2"
        if tok in TPR_VERBS_2_3 or zipf >= 4.6:
            return "curso_2_3", "verbo TPR directo de 1 paso para 2-3"
        if zipf >= 3.8:
            return "curso_3_4", "verbo TPR/STEAM de 3-4"
        if zipf >= 3.0:
            return "curso_4_5", "verbo de acción estructurada para 4-5"
        return "curso_5_6", "verbo avanzado STEAM/comunicativo para 5-6"

    if cat == "adjective":
        if tok in SENSORY_CONCRETE_0_2:
            if tok in {"red", "blue", "yellow", "green", "big", "small", "hot", "cold", "wet", "dry", "soft", "warm"}:
                return "curso_0_2", "cualidad sensorial o color básico para 0-2"
            return "curso_2_3", "contraste sensorial básico para 2-3"
        if tok in SENSORY_CONTRAST_2_3:
            return "curso_2_3", "contraste sensorial básico para 2-3"
        if tok in SPATIAL_WORDS or zipf >= 3.8:
            return "curso_3_4", "adjetivo/opuesto o ubicación espacial para 3-4"
        if zipf >= 3.0 or tok in {"dramatic", "rhythmic"}:
            return "curso_4_5", "adjetivo descriptivo STEAM para 4-5"
        return "curso_5_6", "adjetivo avanzado para 5-6"

    return "curso_3_4", "vocabulario general 3-4"


def cargar_estructura_destinos():
    """Lee steam_do_mes.json y los temas de las 200 semanas de assets/content/tpr/."""
    steam_data = json.loads(STEAM_PATH.read_text(encoding="utf-8"))["experimentos"]
    steam_by_cm: dict[tuple[str, int], dict] = {}
    for exp in steam_data:
        steam_by_cm[(exp["curso"], int(exp["mes"]))] = exp

    modelo = json.loads(MODELO_PATH.read_text(encoding="utf-8"))
    semanas_meta: dict[tuple[str, int, int], dict] = {}
    for c in modelo["cursos"]:
        cid = c["id"]
        for ruta in c["meses"]:
            m = json.loads((RAIZ / ruta).read_text(encoding="utf-8"))
            mes_cal = int(m["mesCalendario"])
            orden = int(m["orden"])
            for s in m["semanas"]:
                sem = int(s["semana"])
                semanas_meta[(cid, mes_cal, sem)] = {
                    "orden": orden,
                    "tema_es": s["tema"]["es"],
                    "tema_gl": s["tema"]["gl"],
                    "tema_tokens": set(
                        re.findall(r"[a-záéíóúñ]+", f"{s['tema']['es']} {s['tema']['gl']}".lower())
                    ),
                }
    return steam_by_cm, semanas_meta


def elegir_mes_y_semana(
    item: dict,
    curso_dest: str,
    pillar: str,
    nivel: str,
    steam_by_cm: dict[tuple[str, int], dict],
    semanas_meta: dict[tuple[str, int, int], dict],
    carga_semana: Counter[tuple[str, int, int]],
) -> tuple[int, int]:
    """Asigna mes y semana dentro de curso_dest alineando pilar STEAM, tema semanal
    y concentrando las prioritarias en los primeros 6 meses del curso (Sept-Feb)."""
    es_gl_toks = set(
        re.findall(
            r"[a-záéíóúñ]+",
            f"{item['es']} {item['gl']} {(item.get('tprAction') or {}).get('es', '')}".lower(),
        )
    )
    en_toks = set(imp.tokens_en(item["en"]))

    # Prioritarias se concentran en los 6 primeros meses del curso (orden 1..6: Sept..Feb)
    meses_candidatos = MESES_ORDEN[:6] if nivel == "prioritaria" else MESES_ORDEN

    best_score = -10**9
    best_ms = (meses_candidatos[0], 1)

    for mes in meses_candidatos:
        exp = steam_by_cm.get((curso_dest, mes), {})
        fen = exp.get("fenomeno", "")
        pilares_mes = FENOMENO_TO_PILLARS.get(fen, ())
        steam_txt = (
            f"{exp.get('titulo', {}).get('es', '')} "
            f"{exp.get('asombro', {}).get('es', '')} "
            + " ".join(o.get("en", "") for o in exp.get("ordes", []))
        ).lower()
        steam_es_toks = set(re.findall(r"[a-záéíóúñ]+", steam_txt))
        steam_en_toks = set(imp.tokens_en(steam_txt))

        mes_score = 0.0
        if pillar in pilares_mes:
            mes_score += 8.0 if pilares_mes[0] == pillar else 4.5
        mes_score += len(es_gl_toks & steam_es_toks) * 2.5
        mes_score += len(en_toks & steam_en_toks) * 4.0
        # Si permanece en su curso y mes original, ligera afinidad para no mover sin motivo
        if item["curso_origen"] == curso_dest and item["mes_origen"] == mes:
            mes_score += 3.5

        for sem in (1, 2, 3, 4):
            meta = semanas_meta[(curso_dest, mes, sem)]
            s_score = mes_score
            s_score += len(es_gl_toks & meta["tema_tokens"]) * 3.0
            if (
                item["curso_origen"] == curso_dest
                and item["mes_origen"] == mes
                and item["semana_origen"] == sem
            ):
                s_score += 2.5
            # Suavizado de carga para evitar semanas vacías o sobrecargadas
            carga = carga_semana[(curso_dest, mes, sem)]
            s_score -= carga * 0.45

            if s_score > best_score:
                best_score = s_score
                best_ms = (mes, sem)

    carga_semana[(curso_dest, best_ms[0], best_ms[1])] += 1
    return best_ms


def main() -> int:
    tpr_items = imp.cargar_tpr_completo()
    scores = imp.calcular_importancias(tpr_items)
    steam_by_cm, semanas_meta = cargar_estructura_destinos()

    # 1. Clasificación inicial por edad, bloque y pilar STEAM
    enriched: list[dict] = []
    for item in tpr_items:
        k = imp.clave_en(item["en"])
        sc = scores[k]
        block = clasificar_bloque(item)
        pillar = clasificar_pilar_steam(item, block)
        field = clasificar_campo_semantico(item, block, pillar)
        curso_dest, motivo_edad = decidir_curso_destino(item, block, pillar, sc)
        enriched.append(
            {
                **item,
                "clave": k,
                "importancia": sc["importancia"],
                "curriculum_block": block,
                "steam_pillar": pillar,
                "semantic_field": field,
                "curso_destino": curso_dest,
                "motivo_edad": motivo_edad,
            }
        )

    # 2. Paso 2.3: los 55 huecos repetidos entre cursos se colocan como repaso en
    # el curso siguiente al de su primera aparición (salvo que ya estén en el último).
    by_clave: dict[str, list[dict]] = defaultdict(list)
    for e in enriched:
        by_clave[e["clave"]].append(e)

    for k, group in by_clave.items():
        if len(group) <= 1:
            continue
        group.sort(key=lambda x: (CURSOS.index(x["curso_destino"]), x["id"]))
        primary = group[0]
        primary_idx = CURSOS.index(primary["curso_destino"])
        if primary_idx + len(group) - 1 >= len(CURSOS):
            primary_idx = max(0, len(CURSOS) - len(group))
            if primary["category"] in ("phrase", "complex") and primary_idx < 2:
                primary_idx = 2
            primary["curso_destino"] = CURSOS[primary_idx]
        for dup_i, dup in enumerate(group[1:], start=1):
            next_idx = min(len(CURSOS) - 1, primary_idx + dup_i)
            # No bajar nunca una phrase/complex a 0-2 o 2-3
            if dup["category"] in ("phrase", "complex") and next_idx < 2:
                next_idx = 2
            dup["curso_destino"] = CURSOS[next_idx]
            dup["es_repaso_curso"] = True
            dup["motivo_edad"] = f"repaso entre cursos desde {CURSOS[primary_idx]}"

    # 2b. O-20261216-2: cada palabra centro o satélite de una escena va a la
    # edad y la semana de su escena (tools/gen_escenas.py). Solo baja de edad,
    # nunca sube: si ya está en una edad menor, en la escena es repaso.
    import gen_escenas  # noqa: E402

    for k, (curso_esc, mes_esc, sem_esc, papel) in gen_escenas.ubicaciones().items():
        group = by_clave.get(k)
        if not group:
            continue
        primary = min(group, key=lambda x: (CURSOS.index(x["curso_destino"]), x["id"]))
        if CURSOS.index(primary["curso_destino"]) < CURSOS.index(curso_esc):
            continue
        if primary["curso_destino"] != curso_esc:
            primary["motivo_edad"] = f"escena {curso_esc} ({papel}); antes {primary['curso_destino']}"
            primary["curso_destino"] = curso_esc
        else:
            primary["motivo_edad"] = f"escena {curso_esc} ({papel}); {primary['motivo_edad']}"
        primary["escena"] = (mes_esc, sem_esc, papel)

    # 3. Asegurar los 5 pilares STEAM en cada curso (verificación + ajuste mínimo si hiciera falta)
    required_pillars = ("science", "technology", "engineering", "arts", "maths")
    for cid in CURSOS:
        present = {e["steam_pillar"] for e in enriched if e["curso_destino"] == cid}
        missing = [p for p in required_pillars if p not in present]
        if missing:
            raise RuntimeError(f"Faltan pilares STEAM {missing} en {cid}")

    # 4. Asignar nivel (prioritaria, frecuente, complementaria) por curso usando
    # los cupos de importancia_tpr.py (fijados por la simulación de 200 sesiones).
    by_curso: dict[str, list[dict]] = defaultdict(list)
    for e in enriched:
        by_curso[e["curso_destino"]].append(e)

    oblig_set = set(imp.NUCLEO_OBLIGATORIO_0_3)
    for cid in CURSOS:
        lista = by_curso[cid]
        # En 0-2 y 2-3, el núcleo obligatorio nunca queda en complementaria y
        # nunca entran expresiones de >2 palabras en prioritaria/frecuente.
        lista.sort(
            key=lambda x: (
                0 if x.get("escena") and x["escena"][2] == "centro" else 1,
                0 if x.get("escena") else 1,
                0 if (cid in ("curso_0_2", "curso_2_3") and x["clave"] in oblig_set) else 1,
                1 if x.get("es_repaso_curso") else 0,
                1 if (cid in ("curso_0_2", "curso_2_3") and len(imp.tokens_en(x["en"])) > 2) else 0,
                -x["importancia"],
                x["id"],
            )
        )
        cupo_p = imp.CUPO_PRIORITARIA_POR_CURSO[cid]
        cupo_f = imp.CUPO_FRECUENTE_POR_CURSO[cid]
        for idx, e in enumerate(lista):
            if idx < cupo_p:
                e["nivel"] = "prioritaria"
            elif idx < cupo_p + cupo_f:
                e["nivel"] = "frecuente"
            else:
                e["nivel"] = "complementaria"

    # 5. Asignar mes_destino y semana_destino alineados con STEAM del mes y tema semanal.
    # Procesamos prioritarias primero (para concentrarlas en Sept-Feb), luego frecuentes, luego complementarias.
    nivel_rank = {"prioritaria": 0, "frecuente": 1, "complementaria": 2}
    enriched.sort(
        key=lambda x: (
            CURSOS.index(x["curso_destino"]),
            nivel_rank[x["nivel"]],
            -x["importancia"],
            x["id"],
        )
    )
    carga_semana: Counter[tuple[str, int, int]] = Counter()
    # O-20261216-2: una palabra que no es de ninguna escena va a la escena de su
    # edad con la que comparte palabra (Leaf pile, a la semana de las hojas);
    # si comparte con varias, a la que pesa más (el centro pesa el triple) y, a
    # igualdad, a la menos cargada. Si no comparte ninguna, se reparte como antes.
    escenas_por_curso: dict[str, list[tuple[int, int, str, set[str]]]] = defaultdict(list)
    for cid_esc, lista_esc in gen_escenas.cargar_escenas().items():
        for esc in lista_esc:
            escenas_por_curso[cid_esc].append(
                (esc["mes"], esc["semana"], esc["centro"], set(esc["satelites"]))
            )

    def escena_afin(e: dict):
        toks = set(imp.tokens_en(e["en"]))
        toks |= {t[:-1] for t in toks if t.endswith("s")}
        mejor, mejor_clave = None, None
        for mes_e, sem_e, centro, sats in escenas_por_curso.get(e["curso_destino"], []):
            puntos = (3 if centro in toks else 0) + len(sats & toks)
            if puntos == 0:
                continue
            clave_orden = (puntos, -carga_semana[(e["curso_destino"], mes_e, sem_e)])
            if mejor_clave is None or clave_orden > mejor_clave:
                mejor, mejor_clave = (mes_e, sem_e), clave_orden
        return mejor

    for e in enriched:
        if not e.get("escena"):
            afin = escena_afin(e)
            if afin:
                e["escena_afin"] = afin
                e["motivo_edad"] = f"{e['motivo_edad']}; afín a la escena {afin[0]}/{afin[1]}"
        if e.get("escena") or e.get("escena_afin"):
            mes_d, sem_d = e["escena"][:2] if e.get("escena") else e["escena_afin"]
            carga_semana[(e["curso_destino"], mes_d, sem_d)] += 1
            e["mes_destino"], e["semana_destino"] = mes_d, sem_d
            exp = steam_by_cm[(e["curso_destino"], mes_d)]
            e["motivo"] = (
                f"{e['motivo_edad']}; STEAM {exp['fenomeno']} ({exp['titulo']['es']}); "
                f"nivel {e['nivel']} (imp={e['importancia']:.2f})"
            )
            continue
        mes_d, sem_d = elegir_mes_y_semana(
            e,
            e["curso_destino"],
            e["steam_pillar"],
            e["nivel"],
            steam_by_cm,
            semanas_meta,
            carga_semana,
        )
        e["mes_destino"] = mes_d
        e["semana_destino"] = sem_d
        exp = steam_by_cm[(e["curso_destino"], mes_d)]
        e["motivo"] = (
            f"{e['motivo_edad']}; STEAM {exp['fenomeno']} ({exp['titulo']['es']}); "
            f"nivel {e['nivel']} (imp={e['importancia']:.2f})"
        )

    # 6. Garantizar que ninguna de las 200 semanas quede vacía (>= 2 palabras en
    # cursos pequeños como 0-2, >= 4 en el resto).
    for cid in CURSOS:
        min_sem = 2 if len(by_curso[cid]) < 200 else 4
        for mes in MESES_ORDEN:
            for sem in (1, 2, 3, 4):
                while carga_semana[(cid, mes, sem)] < min_sem:
                    donor_key = max(
                        ((cid, m2, s2) for m2 in MESES_ORDEN for s2 in (1, 2, 3, 4)),
                        key=lambda k2: carga_semana[k2],
                    )
                    if carga_semana[donor_key] <= min_sem:
                        break
                    donors = [
                        e
                        for e in enriched
                        if (e["curso_destino"], e["mes_destino"], e["semana_destino"]) == donor_key
                        and e["nivel"] == "complementaria"
                        and not e.get("escena")
                        and not e.get("escena_afin")
                    ]
                    if not donors:
                        donors = sorted(
                            [
                                e
                                for e in enriched
                                if (e["curso_destino"], e["mes_destino"], e["semana_destino"]) == donor_key
                                and not e.get("escena")
                            ],
                            key=lambda x: (-nivel_rank[x["nivel"]], x["importancia"]),
                        )
                    if not donors:
                        break
                    moved = donors[-1]
                    carga_semana[donor_key] -= 1
                    moved["mes_destino"] = mes
                    moved["semana_destino"] = sem
                    carga_semana[(cid, mes, sem)] += 1

    # 7. Escribir CSV determinista ordenado por id
    papel_rank = {"centro": 0, "satelite": 1}
    enriched.sort(key=lambda x: (CURSOS.index(x["curso_destino"]), MESES_ORDEN.index(x["mes_destino"]), x["semana_destino"], papel_rank[x["escena"][2]] if x.get("escena") else 2, nivel_rank[x["nivel"]], -x["importancia"], x["id"]))
    fieldnames = [
        "id",
        "en",
        "curso_origen",
        "curso_destino",
        "mes_destino",
        "semana_destino",
        "curriculum_block",
        "steam_pillar",
        "semantic_field",
        "importancia",
        "nivel",
        "motivo",
    ]
    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for e in enriched:
            writer.writerow({k: e[k] for k in fieldnames})

    print(f"Generado {CSV_PATH} con {len(enriched)} filas.")
    for cid in CURSOS:
        sub = [e for e in enriched if e["curso_destino"] == cid]
        by_niv = Counter(e["nivel"] for e in sub)
        by_cat = Counter(e["category"] for e in sub)
        by_pil = Counter(e["steam_pillar"] for e in sub)
        print(f"  {cid}: total={len(sub)} | nivel={dict(by_niv)} | cat={dict(by_cat)} | steam={dict(by_pil)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
