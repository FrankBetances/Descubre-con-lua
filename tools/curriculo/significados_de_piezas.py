#!/usr/bin/env python3
"""El diccionario de significados lleva también el de cada pieza de las
lecciones, cada frase del reto de hermanos y cada pregunta de los microcuentos:
con él, dos toques en cualquier botón que diga la frase la dicen en gallego o
castellano (lo exige test/core/significados_test.dart).

No añade audio nuevo: el gallego y el castellano de las piezas y del reto ya
estaban en el corpus de voz (fuentes /sig); aquí solo se apuntan en el
diccionario. Solo se añade lo que falta, nunca se cambia lo que ya hay.

  python3 tools/curriculo/significados_de_piezas.py          # escribe
  python3 tools/curriculo/significados_de_piezas.py --check  # solo comprueba
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools"))
from voice_corpus import normalize  # noqa: E402

CONTENIDO = RAIZ / "assets" / "content"
DIC = CONTENIDO / "significados" / "significados.json"

# Preguntas de los microcuentos que no traían traducción propia.
MICROCUENTOS = {
    "Yes! The lost sheep! It has a blue ribbon!": (
        "Si! A ovella perdida! Leva un lazo azul!",
        "¡Sí! ¡La oveja perdida! ¡Lleva un lazo azul!"),
    "Can you swim like the little blue fish?": (
        "Sabes nadar coma o peixiño azul?",
        "¿Sabes nadar como el pececito azul?"),
    "Where is the chestnut inside the spiky shell? Touch it!": (
        "Onde está a castaña dentro do ourizo? Tócaa!",
        "¿Dónde está la castaña dentro del erizo? ¡Tócala!"),
    "Where are the waves coming? Touch the fast waves!": (
        "Por onde veñen as ondas? Toca as ondas rápidas!",
        "¿Por dónde vienen las olas? ¡Toca las olas rápidas!"),
    "What is moving in the tall grass?": (
        "Que se move na herba alta?",
        "¿Qué se mueve en la hierba alta?"),
    "Where is the lost sheep? Touch the little sheep!": (
        "Onde está a ovella perdida? Toca a ovelliña!",
        "¿Dónde está la oveja perdida? ¡Toca la ovejita!"),
    "Can you run after the red leaf? Whoosh!": (
        "Sabes correr tras a folla vermella? Zuuum!",
        "¿Sabes correr tras la hoja roja? ¡Zuuum!"),
    "Can you wave hello to the duck? Hello, duck!": (
        "Sabes saudar o parrulo coa man? Ola, parrulo!",
        "¿Sabes saludar al patito con la mano? ¡Hola, patito!"),
    "The bridge! They cross the little wooden bridge!": (
        "A ponte! Cruzan a ponte de madeira!",
        "¡El puente! ¡Cruzan el puente de madera!"),
    "Look, Lúa gives the squirrel a chestnut. Thank you!": (
        "Mira, Lúa dálle unha castaña ao esquío. Grazas!",
        "Mira, Lúa le da una castaña a la ardilla. ¡Gracias!"),
    "Where is the dog with long ears? Touch it!": (
        "Onde está o can das orellas longas? Tócao!",
        "¿Dónde está el perro de orejas largas? ¡Tócalo!"),
    "Do you jump in puddles with your friends?": (
        "Saltas nos charcos cos teus amigos?",
        "¿Saltas en los charcos con tus amigos?"),
    "Can you climb a tree like the squirrel?": (
        "Sabes subir a unha árbore coma o esquío?",
        "¿Sabes subir a un árbol como la ardilla?"),
}


def candidatos() -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}

    def poner(en: str, gl: str, es: str) -> None:
        en, gl, es = normalize(str(en or "")), str(gl or "").strip(), str(es or "").strip()
        if en and gl and es:
            out.setdefault(en, {"gl": gl, "es": es})

    lc = json.loads((CONTENIDO / "leccions" / "leccions.json").read_text(encoding="utf-8"))
    for cdata in (lc.get("cursos") or {}).values():
        for u in cdata.get("unidades") or []:
            for leccion in u.get("leccions") or []:
                for cap in (leccion.get("capas") or {}).values():
                    if not isinstance(cap, dict):
                        continue
                    for pz in cap.get("pezas") or []:
                        if isinstance(pz, dict):
                            poner(pz.get("en"), pz.get("gl"), pz.get("es"))
    reto = json.loads((CONTENIDO / "nivel" / "reto_irmans.json").read_text(encoding="utf-8"))
    for items in (reto.get("pares") or {}).values():
        for it in items:
            sig = it.get("fraseSignificado")
            if it.get("fraseEn") and isinstance(sig, dict):
                poner(it["fraseEn"], sig.get("gl"), sig.get("es"))
    for en, (gl, es) in MICROCUENTOS.items():
        poner(en, gl, es)
    return out


def main() -> int:
    check = "--check" in sys.argv
    doc = json.loads(DIC.read_text(encoding="utf-8"))
    nuevo = dict(doc["significados"])
    anadidas = 0
    for en, sig in candidatos().items():
        if en not in nuevo:
            nuevo[en] = sig
            anadidas += 1
    if check:
        if anadidas:
            print(f"FALLO: faltan {anadidas} significados de piezas: python3 tools/curriculo/significados_de_piezas.py")
            return 1
        print("OK: significados de las piezas al día")
        return 0
    if anadidas:
        doc["significados"] = nuevo
        DIC.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{anadidas} significados añadidos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
