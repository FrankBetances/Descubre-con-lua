#!/usr/bin/env python3
"""Lleva a la app los cuentos sueltos del banco que se han rehecho.

    python3 tools/poner_contos_banco.py <fichero.json>

Conserva la identidad del cuento (id, edad, mes, centro de interés y la frase
en inglés que se hace con el cuerpo) y cambia la historia, lo que enseña, las
preguntas y los dibujos. El dibujo de la página n se llama <id>_n. Estos
cuentos no llevan inglés en el texto ni misiones: no son de una semana.
"""
import json
import sys
from pathlib import Path

from poner_contos_refeitos import IDADE, TIPOS

RAIZ = Path(__file__).resolve().parent.parent
BANCO = RAIZ / "assets/content/cuentos/banco100_cuentos.json"


def main() -> int:
    novos = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    contos = json.loads(BANCO.read_text(encoding="utf-8"))
    feitos = 0
    for c in contos:
        n = novos.get(c["id"])
        if not n:
            continue
        feitos += 1
        c["titulo"], c["sinopse"], c["ensina"] = n["titulo"], n["sinopse"], n["ensina"]
        # El centro de interés lleva detrás el título: el de antes ya no es.
        c["centroInteres"] = {k: v.split(" · ")[0] + " · " + n["titulo"][k] for k, v in c["centroInteres"].items()}
        # La historia es nueva y de la casa: ya no viene de donde venía la de antes.
        c["orixeOpenSource"] = "Historia propia"
        c["paginas"] = [{
            "numero": i, "tituloPagina": p["tituloPagina"], "lamina": f"{c['id'].rstrip('_')}_{i}",
            "texto": p["texto"], "preguntaImaxe": p["sinalar"], "preguntaExplicar": p["explicar"],
            "vocabularioClave": p["vocabulario"]["gl"], "vocabularioClaveEs": p["vocabulario"]["es"],
        } for i, p in enumerate(n["paginas"], 1)]
        c["preguntasGraduadas"] = [{
            "nivel": q["nivel"], "rangoIdade": IDADE[q["nivel"]],
            "tipo": dict(zip(("gl", "es"), TIPOS[q["nivel"]])), "enunciado": q["enunciado"],
            "respostaModelo": q["resposta"], "pistaEducadora": q["pista"],
        } for q in n["preguntas"]]
    BANCO.write_text(json.dumps(contos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{feitos} cuentos del banco puestos")
    return 0 if feitos == len(novos) else 1


if __name__ == "__main__":
    sys.exit(main())
