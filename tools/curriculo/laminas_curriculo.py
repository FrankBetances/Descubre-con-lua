#!/usr/bin/env python3
"""O-20261217-7: lámina para cada palabra del currículo 2-6 que no la tenía.

Cada palabra lleva la imagen del banco Fluent Emoji (Flat, MIT, mismo SHA que
el resto del banco) que enseña esa palabra o su gesto. Las convierte al formato
vectorial del set con tools/banco_a_lamina.py y las anota en
assets/content/laminas/palabras_laminas.json; gen_laminas_palabras.py las
conserva y pone el campo "lamina" en las listas.

Necesita los originales en /tmp/banco_src/fluentui-emoji (sparse checkout del
SHA fijado). Uso: python3 tools/curriculo/laminas_curriculo.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools"))
import banco_a_lamina as bal  # noqa: E402

SHA = "1ffb34c752ecf5d402f04cfb4b392c77f57c54bc"
FLUENT = Path("/tmp/banco_src/fluentui-emoji/assets")
MAPA = RAIZ / "assets/content/laminas/palabras_laminas.json"
LAMINAS = RAIZ / "assets/brand/laminas"

IMAXE = {
    "girl": "Girl", "shorts": "Shorts", "jeans": "Jeans", "coconut": "Coconut", "onion": "Onion", "swan": "Swan",
    "chicken": "Chicken", "t-shirt": "T-shirt", "lizard": "Lizard", "alien": "Alien", "lime": "Lime",
    "glasses": "Glasses", "skateboard": "Skateboard", "chopsticks": "Chopsticks", "hole": "Hole", "shark": "Shark",
    "helicopter": "Helicopter", "mechanic": "Mechanic", "salt": "Salt", "carrot": "Carrot", "fog": "Fog",
    "factory": "Factory", "child": "Child", "singer": "Singer", "violin": "Violin",
    "bag": "Backpack", "play": "Yo-yo", "cupboard": "File cabinet", "put": "Package", "away": "Card file box",
    "hi": "Waving hand", "around": "Cyclone", "again": "Repeat button", "ground": "Brick", "gray": "Rock",
    "step": "Footprints", "trainers": "Running shoe", "more": "Plus", "room": "Couch and lamp", "road": "Motorway",
    "sailing": "Sailboat", "passenger": "Seat", "engine": "Gear", "lie": "Person in bed", "shh": "Shushing face",
    "quietly": "Speaker low volume", "mother": "Woman", "by myself": "Raising hands", "toy boat": "Canoe",
    "pool": "Water wave", "clothes": "Womans clothes", "shirt": "Running shirt", "river": "Water wave",
    "flag": "Triangular flag", "coast": "Desert island", "swimming": "Person swimming", "treasure": "Gem stone",
    "bye": "Waving hand", "children": "Children crossing", "name": "Name badge", "eraser": "Pencil",
    "mum": "Woman", "dad": "Man", "game": "Game die", "moustache": "Man beard", "curly": "Person curly hair",
    "arm": "Flexed biceps", "singing": "Microphone", "under": "Down arrow", "slowly": "Snail", "fruit": "Red apple",
    "grape": "Grapes", "sweater": "Coat", "glove": "Gloves", "bedroom": "Bed", "trousers": "Jeans",
    "skirt": "Dress", "behind": "Back arrow", "next to": "Left-right arrow", "living room": "Couch and lamp",
    "pet": "Dog face", "monster": "Alien monster", "noise": "Loudspeaker", "band": "Musical notes",
    "beautiful": "Sparkles", "wild": "Herb", "creature": "Bug", "before": "Reverse button",
    "after": "Play button", "lunch": "Fork and knife with plate", "use": "Hammer", "bathroom": "Bathtub",
    "knife": "Kitchen knife", "dinner": "Pot of food", "letter": "Envelope", "word": "Speech balloon",
    "swimsuit": "One-piece swimsuit", "net": "Goal net", "bottom": "Downwards button", "trip": "Luggage",
    "see you": "Waving hand", "rule": "Straight ruler", "hand up": "Raised hand", "cough": "Face with medical mask",
    "cover": "Face with hand over mouth", "fresh air": "Wind face", "angry": "Angry face",
    "unhappy": "Frowning face", "afraid": "Fearful face", "quickly": "Dashing away", "lose": "Thumbs down",
    "score": "Goal net", "carefully": "Pinching hand", "time": "Hourglass not done", "village": "Houses",
    "field": "Sheaf of rice", "strong": "Flexed biceps", "insect": "Lady beetle", "dark green": "Evergreen tree",
    "light green": "Seedling", "ice skates": "Ice skate", "skate": "Roller skate", "add": "Plus", "few": "Pinching hand",
    "many": "Hundred points", "electricity": "High voltage", "need": "Palms up together", "polite": "Folded hands",
    "city": "Cityscape", "building": "Office building", "upstairs": "Up arrow", "nurse": "Health worker",
    "dentist": "Tooth", "theatre": "Performing arts", "actor": "Performing arts", "actress": "Performing arts",
    "clown": "Clown face", "queen": "Crown", "character": "Joker", "player": "Soccer ball", "prize": "Trophy",
    "voice": "Speaking head", "shout": "Megaphone", "sugar": "Candy", "narrow": "Straight ruler",
    "vegetable": "Broccoli", "salad": "Green salad", "buy": "Shopping cart", "money": "Coin",
    "price": "Label", "across": "Right arrow", "sea bird": "Bird", "fly away": "Dove", "swim down": "Diving mask",
    "under water": "Tropical fish", "look for": "Magnifying glass tilted left", "guess": "Red question mark",
    "lake": "National park", "river bank": "National park", "fishing": "Fishing pole", "work": "Hammer and wrench",
    "sea food": "Oyster", "job": "Briefcase", "remember": "Thought balloon", "year": "Tear-off calendar",
    "young": "Baby chick", "age": "Birthday cake", "camp": "Camping", "outside": "Sun behind small cloud",
    "play together": "People hugging", "meeting": "Busts in silhouette", "plan": "Clipboard",
    "choose": "Check box with check", "answer": "Check mark button", "try": "Crossed fingers",
    "think": "Thinking face", "promise": "Handshake", "decide": "Balance scale", "accept": "Thumbs up",
    "notice": "Eyes", "beat fast": "Beating heart", "blood": "Drop of blood", "alive": "Seedling",
    "life": "Herb", "exercise": "Person lifting weights", "sport": "Sports medal", "gym": "Person lifting weights",
    "asleep": "Sleeping face", "than": "Bar chart", "hundred": "Hundred points", "metre": "Straight ruler",
    "burn": "Fire", "oven": "Cooking", "heat": "Hot face", "cooker": "Cooking", "nut": "Peanuts",
    "food": "Pot of food", "enough": "Raised hand", "world": "Globe showing europe-africa",
    "night sky": "Night with stars", "week": "Calendar", "season": "Fallen leaf", "festival": "Party popper",
    "concert": "Musical score", "machine": "Gear", "worker": "Construction worker", "history": "Scroll",
    "past": "Hourglass done", "long ago": "Sauropod", "old days": "Old key", "grandparent": "Older person",
    "born": "Baby", "end": "Chequered flag", "then": "Right arrow", "joke": "Face with tears of joy",
    "funny song": "Musical note", "same sound": "Speaker medium volume", "ask": "White question mark",
    "partner": "Handshake", "explain": "Left speech bubble", "tell": "Speaking head", "musician": "Saxophone",
    "wrong": "Cross mark", "silly": "Zany face", "mistake": "Red exclamation mark", "repeat": "Repeat button",
    "next": "Next track button", "both": "Two hearts", "thousand": "Sparkles", "shell pattern": "Spiral shell",
    "flower shape": "Hibiscus", "dirty water": "Non-potable water", "pollution": "Factory",
    "ocean floor": "Coral", "sea animal": "Seal", "live": "House with garden", "cave": "Mountain",
    "save": "Money bag", "energy": "Battery", "swim together": "Dolphin", "worried": "Worried face",
    "excited": "Star-struck", "nervous": "Anxious face with sweat", "opinion": "Thought balloon",
    "because": "Link", "disagree": "Person gesturing no", "sorry": "Pleading face", "feeling": "Red heart",
    "other": "Busts in silhouette", "health": "Green apple", "safe": "Shield", "look after": "Heart hands",
    "care": "Hugging face", "learn": "Open book", "proud": "Smiling face with sunglasses", "future": "Rocket",
    "memory": "Framed picture", "new school": "School", "primary": "Notebook", "speech": "Studio microphone",
    "important": "Double exclamation mark", "special": "Glowing star", "adventure": "Compass",
    "abroad": "Airplane",
}


def svg_de(nome: str) -> Path:
    d = FLUENT / nome
    for p in (d / "Flat", d / "Default" / "Flat"):
        if p.is_dir():
            return next(p.glob("*.svg"))
    raise KeyError(nome)


def slug(en: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", en.lower()).strip("_")[:48]


def main() -> int:
    mapa = json.loads(MAPA.read_text(encoding="utf-8"))
    pezas = mapa["pezas"]
    feitas = 0
    for en, nome in IMAXE.items():
        if en in pezas:
            continue
        lam = bal.svg_a_lamina(svg_de(nome).read_text(encoding="utf-8"), paleta="exacta")
        clave = f"pal_cur_{slug(en)}"
        err = bal.validar_lamina_dict(lam, clave)
        if err:
            raise RuntimeError(f"{clave}: {err}")
        (LAMINAS / f"{clave}.json").write_text(json.dumps(lam, ensure_ascii=False, separators=(",", ":")) + "\n",
                                               encoding="utf-8")
        pezas[en] = {"clave": clave, "orixe": "banco",
                     "porque": f"Fluent «{nome}»: enseña «{en}» o su gesto (currículo 2-6, O-20261217-7).",
                     "fuente": "fluent-flat", "asset": f"fluentui-emoji:assets/{nome}/Flat", "sha": SHA,
                     "licencia": "MIT", "revisado": True}
        feitas += 1
    mapa["pezas"] = dict(sorted(pezas.items()))
    MAPA.write_text(json.dumps(mapa, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"OK: {feitas} láminas nuevas del currículo 2-6.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
