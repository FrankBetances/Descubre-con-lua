#!/usr/bin/env python3
"""Unidades del mes de 2 a 6 solo con palabras de su edad (O-20261220-2).

    python3 tools/curriculo/unidades_de_su_edad.py           # aplica
    python3 tools/curriculo/unidades_de_su_edad.py --check   # sale 1 si queda algo

Una unidad cita palabras del banco por su identificador. Si la palabra salió de
las listas por ser de otra edad (tools/curriculo/archivo_palabras_fuera_de_edad.json):
- si la misma palabra inglesa está en una lista de la edad de la unidad o de
  una menor, la cita pasa a esa entrada;
- si no, la palabra sale de la unidad y de las órdenes que la usaban.
"""
import glob
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import contos_de_su_edad as CE  # noqa: E402

CURSOS = CE.CURSOS


def banco():
    por_id, por_clave = {}, {}
    for c in CURSOS:
        for f in sorted(glob.glob(str(RAIZ / f"assets/content/tpr/{c}/tpr.*.json"))):
            for s in json.loads(Path(f).read_text(encoding="utf-8"))["semanas"]:
                for p in s["palabras"]:
                    por_id[p["id"]] = c
                    por_clave.setdefault(CE.clave(p["en"]), []).append((CURSOS.index(c), p["id"]))
    arch = {p["id"]: p for v in json.loads(CE.ARCHIVO.read_text(encoding="utf-8")).values() for p in v}
    return por_id, por_clave, arch


REGISTRO = {f["id"] for f in json.loads((RAIZ / "assets/content/registro/frases.json").read_text(encoding="utf-8"))["frases"]}
import archivo_0_2  # noqa: E402
A02 = {p["id"] for p in archivo_0_2.entradas()}
TAMANO = {"curso_2_3": {"nucleo": 5}, "curso_3_4": {"nucleo": 5, "formulas": 2},
          "curso_4_5": {"nucleo": 5, "descriptivas": 3, "formulas": 2},
          "curso_5_6": {"nucleo": 5, "descriptivas": 3, "formulas": 2}}
SONIDOS = set("bpmtdfslrnvwhjky")


def entradas_lista(c, orden=None):
    """(id, en, category) de las listas de c, del mes `orden` si se da."""
    out = []
    for f in sorted(glob.glob(str(RAIZ / f"assets/content/tpr/{c}/tpr.*.json"))):
        j = json.loads(Path(f).read_text(encoding="utf-8"))
        if orden is not None and j["orden"] != orden:
            continue
        for s in j["semanas"]:
            out += [(p["id"], p["en"], p.get("category")) for p in s["palabras"]]
    return out


def rellenar(u, c):
    """Lo que la unidad pierde se completa con palabras oficiales de su mes y,
    si no hay, de su edad o de una menor. Devuelve los cambios."""
    n = 0
    mes = entradas_lista(c, u["orden"])
    edad = [e for cc in CURSOS[:CURSOS.index(c) + 1][::-1] for e in entradas_lista(cc)]
    usados = {(x if isinstance(x, str) else x.get("ref")) for k in ("nucleo", "descriptivas", "formulas")
              for x in u.get(k) or []}
    claves_usadas = set()
    # Primero, las de su edad que Lúa ya dice en el microcuento de la unidad:
    # así el microcuento sigue hablando de su núcleo (check_microcuentos.py).
    sys.path.insert(0, str(RAIZ / "tools"))
    import check_microcuentos as CM
    frases = {x["id"]: x["en"] for x in json.loads((RAIZ / "assets/content/registro/frases.json").read_text(encoding="utf-8"))["frases"]}
    micro = set()
    for lam in ((u.get("microcuento") or {}).get("laminas") or []):
        for p in CM.palabras(frases.get(((lam.get("lua") or {}).get("ref")), "")):
            if p not in CM.FUNCION:
                micro |= CM.raices(p)
    dice = lambda e: any(CM.raices(p) & micro for p in CM.palabras(e[1]))
    mes = sorted(mes, key=lambda e: not dice(e))
    edad = sorted(edad, key=lambda e: not dice(e))
    for k, quiere in (("nucleo", lambda e: e[2] in ("noun", "verb")),
                      ("descriptivas", lambda e: e[2] == "adjective"),
                      ("formulas", lambda e: e[2] == "phrase")):
        tam = TAMANO[c].get(k)
        if not tam:
            continue
        lista = u.setdefault(k, [])
        for fuente in (mes, edad):
            for e in fuente:
                if len(lista) >= tam:
                    break
                if e[0] in usados or CE.clave(e[1]) in claves_usadas or not quiere(e):
                    continue
                lista.append({"ref": e[0]})
                usados.add(e[0])
                claves_usadas.add(CE.clave(e[1]))
                n += 1
    # Reactivar: cada mes menos septiembre repasa una pieza del núcleo del mes
    # anterior (la asamblea lo enseña y check_unidades.py lo exige si se cita).
    if u["orden"] > 1 and not u.get("reactivar"):
        ant = RAIZ / "assets/content/unidades_mes" / c / f"unidade.{u['orden'] - 1:02d}.json"
        if ant.exists():
            refs = [x if isinstance(x, str) else x.get("ref")
                    for x in json.loads(ant.read_text(encoding="utf-8")).get("nucleo") or []]
            palabras = [r for r in refs if r and not r.startswith("frase.")]
            if palabras or refs:
                u["reactivar"] = [(palabras or refs)[0]]
                n += 1
    if c in ("curso_4_5", "curso_5_6") and not u.get("estructura"):
        reg = [x for x in json.loads((RAIZ / "assets/content/registro/frases.json").read_text(encoding="utf-8"))["frases"]
               if x.get("tipo") == "estructura"]
        uso = {}
        for g in (RAIZ / "assets/content/unidades_mes" / c).glob("unidade.*.json"):
            e = json.loads(g.read_text(encoding="utf-8")).get("estructura")
            r = e if isinstance(e, str) else (e or {}).get("ref")
            uso[r] = uso.get(r, 0) + 1
        x = min(reg, key=lambda x: (uso.get(x["id"], 0), reg.index(x)))
        u["estructura"] = {"ref": x["id"], "nota": x["nota"]}
        n += 1
    nucleo = [x["ref"] if isinstance(x, dict) else x for x in u.get("nucleo") or []]
    for o in u.get("ordenes") or []:
        if not o.get("usa") and nucleo:
            o["usa"] = nucleo[:2]
            n += 1
    if not u.get("contraste"):
        en = {e[0]: e[1] for e in mes + edad}
        palabras = [r for r in nucleo + [e[0] for e in mes] if r in en and " " not in en[r]]
        par = next(((a, b) for a in palabras for b in palabras
                    if en[a][0].lower() in SONIDOS and en[b][0].lower() in SONIDOS
                    and en[a][0].lower() != en[b][0].lower()), None)
        if par:
            a, b = par
            wa, wb = en[a], en[b]
            u["contraste"] = {"a": a, "b": b, "nota": {
                "gl": f"«{wa}» empeza polo son da «{wa[0].lower()}» e «{wb}» polo da «{wb[0].lower()}». Dias ti amodo, unha despois da outra, alongando o primeiro son.",
                "es": f"«{wa}» empieza por el sonido de la «{wa[0].lower()}» y «{wb}» por el de la «{wb[0].lower()}». Dilas tú despacio, una detrás de otra, alargando el primer sonido."}}
            n += 1
    return n


def main() -> int:
    check = "--check" in sys.argv
    por_id, por_clave, arch = banco()
    quedan, cambios = [], 0
    for c in CURSOS[1:]:
        tope = CURSOS.index(c)
        for f in sorted((RAIZ / "assets/content/unidades_mes" / c).glob("unidade.*.json")):
            orix = f.read_text(encoding="utf-8")
            u = json.loads(orix)

            def nuevo(ref):
                """None si la cita vale; el id nuevo; o "" si sale."""
                if not isinstance(ref, str) or ref in por_id or ref in REGISTRO or ref in A02:
                    return None
                en = arch[ref]["en"] if ref in arch else ref.split(".")[-1].replace("-", " ")
                cands = sorted(x for x in por_clave.get(CE.clave(en), []) if x[0] <= tope)
                return cands[0][1] if cands else ""

            def campo_lista(k):
                nonlocal cambios
                out = []
                for x in u.get(k) or []:
                    ref = x if isinstance(x, str) else x.get("ref")
                    n = nuevo(ref)
                    if n is None:
                        out.append(x)
                        continue
                    quedan.append(f"{f.relative_to(RAIZ)}: {k} «{ref}»")
                    cambios += 1
                    if n:
                        out.append(n if isinstance(x, str) else {**x, "ref": n})
                if k in u:
                    u[k] = out

            for k in ("nucleo", "descriptivas", "formulas", "reactivar", "ordenes"):
                campo_lista(k)
            for o in u.get("ordenes") or []:
                if "usa" in o:
                    nu = []
                    for r in o["usa"]:
                        n = nuevo(r)
                        if n is None:
                            nu.append(r)
                        else:
                            cambios += 1
                            if n:
                                nu.append(n)
                    o["usa"] = nu
            e = u.get("estructura")
            if e:
                ref = e if isinstance(e, str) else e.get("ref")
                n = nuevo(ref)
                if n is not None:
                    quedan.append(f"{f.relative_to(RAIZ)}: estructura «{ref}»")
                    cambios += 1
                    u["estructura"] = (n if isinstance(e, str) else {**e, "ref": n}) if n else None
            ct = u.get("contraste")
            if isinstance(ct, dict):
                na, nb = nuevo(ct.get("a")), nuevo(ct.get("b"))
                if na is not None or nb is not None:
                    quedan.append(f"{f.relative_to(RAIZ)}: contraste «{ct.get('a')}»/«{ct.get('b')}»")
                    cambios += 1
                    if na == "" or nb == "":
                        u["contraste"] = None
                    else:
                        ct["a"] = na or ct["a"]
                        ct["b"] = nb or ct["b"]
            if not check:
                cambios += rellenar(u, c)
                texto = json.dumps(u, ensure_ascii=False, indent=2) + ("\n" if orix.endswith("\n") else "")
                if texto != orix:
                    f.write_text(texto, encoding="utf-8")
    if check:
        for l in quedan:
            print(l)
        print(f"{len(quedan)} citas de fuera de edad en las unidades")
        return 1 if quedan else 0
    print(f"{cambios} cambios")
    return 0


if __name__ == "__main__":
    sys.exit(main())
