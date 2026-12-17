#!/usr/bin/env python3
"""O-20261217-7: recicla las 160 escenas de 2 a 6 sobre las palabras nuevas.

No se reescriben: cada escena conserva su cadena de preguntas y los seis pasos
de Lúa. La primera palabra del currículo de su semana pasa a ser el centro (el
centro de antes queda como satélite) y las otras tres entran como satélites,
cada una con su conexión con el centro y su pregunta de tocar. El paso
«nombre» del diálogo de Lúa pregunta por la palabra centro nueva.
Idempotente: una escena que ya tiene su centro nuevo no se toca.

Uso: python3 tools/curriculo/escenas_curriculo.py && python3 tools/gen_escenas.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools"))
sys.path.insert(0, str(RAIZ / "tools/curriculo"))
import gen_escenas as g  # noqa: E402
from curriculo_2_6 import CURRICULO  # noqa: E402

MES = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]


def q(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def limpiar() -> int:
    """Saca de cada escena las palabras viejas que ya no son de su semana (o de
    antes) o que son de una edad mayor: su satélite, sus conexiones, sus
    preguntas y su repaso. La escena se queda con sus palabras nuevas."""
    import csv
    import subprocess
    subprocess.run([sys.executable, str(RAIZ / "tools/gen_escenas.py")], check=True, capture_output=True)
    import check_escenas as ce
    pos = ce.primera_vez()
    curso_de = {}
    with (RAIZ / "tools/tpr_clasificacion.csv").open(encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            curso_de[fila["id"]] = fila["curso_destino"]
    tocadas = 0
    for c in CURRICULO:
        ci = ce.CURSOS.index(c)
        fp = RAIZ / f"tools/escenas/{c}.py"
        src = fp.read_text(encoding="utf-8")
        datos = json.loads((RAIZ / f"assets/content/escenas/escenas_{c}.json").read_text(encoding="utf-8"))
        for e in datos["escenas"]:
            aqui = (ci, ce.MESES.index(e["mes"]), e["semana"] - 1)
            malas = set()
            for k, w in e["palabras"].items():
                p = pos.get(k.lower())
                cd = curso_de.get(w["id"])
                if p is None or p[:3] > aqui or (cd and ce.CURSOS.index(cd) > ci):
                    malas.add(k)
            if not malas:
                continue
            i = src.index(f"dict(mes={e['mes']}, semana={e['semana']}, centro=")
            j = src.find("    dict(mes=", i + 5)
            j = len(src) if j < 0 else j
            blk = src[i:j]
            for campo in ("satelites", "repasa"):
                mm = re.search(campo + r"=\[(.*?)\]", blk)
                if mm:
                    items = [x.strip().strip('"') for x in mm.group(1).split(",") if x.strip()]
                    items = [x for x in items if x not in malas]
                    blk = blk[:mm.start()] + campo + "=[" + ", ".join(q(x) for x in items) + "]" + blk[mm.end():]
            con = re.search(r"conexiones=\[(.*?)\]", blk, re.S)
            cs = re.findall(r'"([^"]*)"', con.group(1))
            cs = [x for x in cs if x.split(">")[0] not in malas and x.split(">")[-1] not in malas]
            blk = blk[:con.start()] + "conexiones=[" + ", ".join(q(x) for x in cs) + "]" + blk[con.end():]
            fuera = []
            for ln in blk.splitlines(keepends=True):
                mt = re.match(r'\s+\("(toca|cuerpo)", (None|"[^"]*"), \[([^\]]*)\]', ln)
                if mt:
                    resp = mt.group(2).strip('"')
                    pals = [x.strip().strip('"') for x in mt.group(3).split(",") if x.strip()]
                    if resp in malas or any(x in malas for x in pals):
                        continue
                fuera.append(ln)
            blk = "".join(fuera)
            src = src[:i] + blk + src[j:]
            tocadas += 1
        fp.write_text(src, encoding="utf-8")
    return tocadas


def main() -> int:
    cat, _ = g.catalogo()
    cambiadas = 0
    for c, semanas in CURRICULO.items():
        fp = RAIZ / f"tools/escenas/{c}.py"
        fd = RAIZ / f"tools/escenas/dialogo_{c}.py"
        src, dsrc = fp.read_text(encoding="utf-8"), fd.read_text(encoding="utf-8")
        for ms, ws, *_ in semanas:
            m, s = MES[int(ms.split(".")[0]) - 1], int(ms.split(".")[1])
            nuevas = [w.strip() for w in ws.split(",")]
            centro = nuevas[0]
            i = src.index(f"dict(mes={m}, semana={s}, centro=")
            j = src.find("    dict(mes=", i + 5)
            j = len(src) if j < 0 else j
            blk = src[i:j]
            viejo = re.search(r'centro="([^"]*)"', blk).group(1)
            if viejo == centro and all(f'("toca", {q(w)}' in blk for w in nuevas):
                continue
            nuevo_centro = viejo != centro
            blk = blk.replace(f'centro="{viejo}"', f'centro="{centro}"', 1)
            sat = re.search(r"satelites=\[(.*?)\]", blk)
            items = [x.strip().strip('"') for x in sat.group(1).split(",") if x.strip()]
            items = [x for x in items if x not in nuevas]
            items = nuevas[1:] + ([viejo] if nuevo_centro else []) + items
            blk = blk[:sat.start()] + "satelites=[" + ", ".join(q(x) for x in items) + "]" + blk[sat.end():]
            con = re.search(r"conexiones=\[(.*?)\]", blk, re.S)
            extra = ([f"{centro}>con>{viejo}"] if nuevo_centro else []) + [
                f"{w}>con>{centro}" for w in nuevas[1:] if f'"{w}>con>{centro}"' not in blk]
            blk = blk[:con.end() - 1] + (", " if con.group(1).strip() else "") + ", ".join(q(x) for x in extra) + blk[con.end() - 1:]
            lineas = ""
            for w in nuevas:
                if f'("toca", {q(w)}' in blk:
                    continue
                p = g.principal(cat[w])
                lineas += (f'             ("toca", {q(w)}, [], {q("Look! Touch the " + w + ".")}, '
                           f'{q("¡Mira! Toca: " + p["es"].lower() + ".")}, {q("Mira! Toca: " + p["gl"].lower() + ".")}),\n')
            k = blk.index("cadena=[\n") + len("cadena=[\n")
            blk = blk[:k] + lineas + blk[k:]
            src = src[:i] + blk + src[j:]
            cambiadas += 1
            if not nuevo_centro:
                continue
            p = g.principal(cat[centro])
            dh = f"    ({m}, {s}): [\n"
            a = dsrc.index(dh) + len(dh)
            l1 = dsrc.index("\n", a) + 1
            l2 = dsrc.index("\n", l1) + 1
            pal = centro[0].upper() + centro[1:]
            paso = (centro, "New word! What do we say?", f"{pal}!", "¡Palabra nueva! ¿Qué decimos?",
                    f"¡{p['es']}!", "Palabra nova! Que dicimos?", f"{p['gl']}!")
            dsrc = dsrc[:l1] + "        (" + ", ".join(q(x) for x in paso) + "),\n" + dsrc[l2:]
        fp.write_text(src, encoding="utf-8")
        fd.write_text(dsrc, encoding="utf-8")
    cambiadas += limpiar()
    print(f"OK: {cambiadas} escenas recicladas sobre las palabras nuevas de su semana.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
