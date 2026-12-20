"""Reescribe en tools/escenas/dialogo_<curso>.py los pasos del diálogo de Lúa
cuya lámina es una palabra que no es de su edad (orden de Frank, 20/12/2026:
«Las únicas palabras permitidas son las que corresponden por edad»). Cada paso
nuevo usa una palabra de la propia escena que sí es de su edad. Lo de antes
queda en git.

Uso: python3 tools/curriculo/reescribir_dialogo.py curso_2_3 reemplazos.py
"""
import importlib.util, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def cargar(ruta):
    spec = importlib.util.spec_from_file_location("m", ruta)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def main():
    curso, rep = sys.argv[1], cargar(sys.argv[2]).REEMPLAZOS
    ruta = RAIZ / "tools/escenas" / f"dialogo_{curso}.py"
    texto = ruta.read_text(encoding="utf-8")
    D = cargar(ruta).DIALOGO
    for (mes, sem, i), paso in rep.items():
        D[(mes, sem)][i] = paso
    cab = texto[:texto.index("DIALOGO = {")]
    out = [cab + "DIALOGO = {"]
    for k, pasos in D.items():
        out.append(f"    {k!r}: [")
        out += [f"        {p!r}," for p in pasos]
        out.append("    ],")
    out.append("}\n")
    ruta.write_text("\n".join(out), encoding="utf-8")
    print(f"{curso}: {len(rep)} pasos reescritos")


main()
