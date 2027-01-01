#!/usr/bin/env python3
"""O-20270101-1, fase 0: las medidas del plan de los cuentos y del nivel.

    python3 tools/medir_cuentos.py

Solo mide, no cambia nada. Saca las cifras que cita docs/PLAN_CUENTOS_Y_NIVEL.md,
para que cualquiera las repita antes y después de rehacer los cuentos.
"""
from __future__ import annotations

import collections
import json
import re
import statistics as st
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONTOS = RAIZ / "assets/content/cuentos"
MOTOR = RAIZ / "lib/core/curriculum/tpr_importance_repetition_engine.dart"
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
# Las frases que tools/curriculo/contos_de_su_edad.py puso para meter palabras.
COSTURA = re.compile(r"Y todos repiten en inglés|En inglés, “|Lúa (?:hace el gesto|señala) y dice|Hacemos el gesto")


def texto(p: dict) -> str:
    return p["texto"]["es"]


def cuentos() -> None:
    todos = json.loads((CONTOS / "historias_progresivas.json").read_text(encoding="utf-8"))
    semana = [c for c in todos if c.get("semanaSugerida")]
    print(f"Cuentos de la semana: {len(semana)}")
    print("edad       piezas en inglés por cuento   palabras por página (media, máx.)   % del texto en inglés   con frases de relleno")
    for curso in CURSOS:
        q = [c for c in semana if c["cursoId"] == curso]
        piezas = [sum(len(p.get("palabras") or []) for p in c["paginas"]) for c in q]
        pag = [len(texto(p).split()) for c in q for p in c["paginas"]]
        ing = sum(len(m.split()) for c in q for p in c["paginas"] for m in re.findall("“([^”]*)”", texto(p)))
        rel = sum(any(COSTURA.search(texto(p)) for p in c["paginas"]) for c in q)
        print(f"{curso}  {st.mean(piezas):5.1f} (máx. {max(piezas)})            {st.mean(pag):4.0f}, {max(pag)}"
              f"                       {100 * ing / sum(pag):3.0f} %                    {rel} de {len(q)}")
    n = sum(len(COSTURA.findall(texto(p))) for c in semana for p in c["paginas"])
    sueltas = [c for c in semana if any(not p.get("preguntaImaxe") for p in c["paginas"])]
    pags = sum(not p.get("preguntaImaxe") for c in semana for p in c["paginas"])
    print(f"Frases de relleno: {n}. Cuentos con páginas añadidas al final, sin pregunta: {len(sueltas)} ({pags} páginas).")
    lam = {p.get("lamina") for c in semana for p in c["paginas"]}
    print(f"Láminas distintas: {len(lam)} para {sum(len(c['paginas']) for c in semana)} páginas.")
    obx = collections.Counter(q["obxectivo"]["es"] for c in semana for q in c["preguntasGraduadas"])
    print(f"Objetivos distintos en las preguntas: {len(obx)}: " + " / ".join(obx))
    banco = json.loads((CONTOS / "banco100_cuentos.json").read_text(encoding="utf-8"))
    lam = {p.get("lamina") for c in banco for p in c["paginas"]}
    print(f"Banco: {len(banco)} cuentos sin inglés en el texto, {len(lam)} láminas para {sum(len(c['paginas']) for c in banco)} páginas.")


def motor() -> None:
    """Una palabra que el niño ya dice el primer día: cuántas sesiones la ve."""
    d = MOTOR.read_text(encoding="utf-8")

    def num(nome: str) -> int:
        return int(re.search(rf"{nome} = (\d+);", d).group(1))

    for nivel in ("prioritaria", "frecuente"):
        gaps = [int(x) for x in re.search(rf"{nivel}Gaps = \[([^\]]+)\]", d).group(1).split(",")]
        veces = sesiones = 0
        dia = 1
        while True:
            veces, sesiones = veces + 4, sesiones + 1
            if veces >= num(f"{nivel}MinExposures") and sesiones >= num(f"{nivel}MinSessions"):
                break
            i = min(sesiones - 1, -(-veces // 3) - 1, len(gaps) - 1)
            dia += gaps[max(i, 0)]
        print(f"Palabra {nivel} que el niño YA dice el primer día: {sesiones} sesiones y {veces} repeticiones, hasta la sesión {dia}.")


if __name__ == "__main__":
    cuentos()
    motor()
