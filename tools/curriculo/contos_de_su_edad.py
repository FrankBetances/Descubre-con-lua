#!/usr/bin/env python3
"""Cuentos semanales solo con palabras inglesas de su edad.

    python3 tools/curriculo/contos_de_su_edad.py           # aplica
    python3 tools/curriculo/contos_de_su_edad.py --check   # mide, sale 1 si queda algo

Orden de Frank (20/12/2026): «Las únicas palabras permitidas son las que
corresponden por edad, no pueden aparecer ninguna palabra que no corresponda a
su edad». Una palabra es de la edad del cuento si está en las listas TPR de esa
edad o de una menor (las listas ya solo llevan palabras de su edad; lo sacado
está en tools/curriculo/archivo_palabras_fuera_de_edad.json).

Por cada página de un cuento semanal:
- una palabra inglesa de fuera de edad deja de ir entre “…”: si era una glosa
  («a esteira, a “Mat”», «—“Tidy up”—», «(“Mat”)») se quita; si no, queda su
  significado en gallego o castellano entre «…», que la voz lee en su lengua;
- las palabras de la semana TPR que el cuento no traía entran en la página donde
  ya sale su significado, «esteira (“Mat”)», o en una frase corta de Lúa.
- la frase TPR del cuento, si es de fuera de edad, pasa a la primera palabra de
  la semana con gesto.
"""
from __future__ import annotations

import glob
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CONTOS = RAIZ / "assets/content/cuentos/historias_progresivas.json"
ARCHIVO = RAIZ / "tools/curriculo/archivo_palabras_fuera_de_edad.json"
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]
MAX = 4

PLANTILLAS = [
    ("Lúa sinala e di: «{g}», “{w}”.", "Lúa señala y dice: «{e}», “{w}”."),
    ("E todos repiten en inglés: «{g}», “{w}”.", "Y todos repiten en inglés: «{e}», “{w}”."),
    ("Lúa fai o xesto e di: «{g}», “{w}”.", "Lúa hace el gesto y dice: «{e}», “{w}”."),
    ("Mira: «{g}». En inglés, “{w}”.", "Mira: «{e}». En inglés, “{w}”."),
]


def clave(t: str) -> str:
    t = re.sub(r"[\s.!?,;:…]+$", "", t.strip().lower())
    return re.sub(r"\s+", " ", t)


def _novas():
    lec = json.loads((RAIZ / "assets/content/leccions/leccions.json").read_text(encoding="utf-8"))["cursos"]
    out = {}
    for cur, v in lec.items():
        for i, u in enumerate(v["unidades"]):
            for l in u["leccions"]:
                out[(cur, i + 1, l["numero"])] = {clave(p["en"]): {"gl": p.get("gl"), "es": p.get("es")}
                                                  for p in l["novas"]}
    return out


def _glosas():
    g = {}
    for f in glob.glob(str(RAIZ / "assets/content/tpr/curso_*/tpr.*.json")):
        for s in json.loads(Path(f).read_text(encoding="utf-8"))["semanas"]:
            for p in s["palabras"]:
                e = g.setdefault(clave(p["en"]), {"gl": set(), "es": set()})
                e["gl"].add(p.get("gl")); e["es"].add(p.get("es"))
    sys.path.insert(0, str(RAIZ / "tools/curriculo"))
    import archivo_0_2  # noqa: E402
    for p in archivo_0_2.entradas():
        e = g.setdefault(clave(p["en"]), {"gl": set(), "es": set()})
        e["gl"].add(p.get("gl")); e["es"].add(p.get("es"))
    return g


_REG = RAIZ / "tools/curriculo/palabras_devueltas_20261220.json"
DEVUELTAS = set(json.loads(_REG.read_text(encoding="utf-8"))["destinos"]) if _REG.exists() else set()
NOVAS: dict = {}
GLOSAS: dict = {}


def listas():
    por = {c: set() for c in CURSOS}
    semana = {}
    for c in CURSOS:
        for f in sorted(glob.glob(str(RAIZ / f"assets/content/tpr/{c}/tpr.*.json"))):
            j = json.loads(Path(f).read_text(encoding="utf-8"))
            for s in j["semanas"]:
                por[c] |= {clave(p["en"]) for p in s["palabras"]}
                # R-3569 (21/12/2026): el cuento de la semana lleva TODAS sus
                # palabras, también las devueltas por O-20261220-3.
                semana[(c, j["orden"], s["semana"])] = list(s["palabras"])
    sys.path.insert(0, str(RAIZ / "tools/curriculo"))
    import archivo_0_2  # noqa: E402
    cero = {clave(p["en"]) for p in archivo_0_2.entradas()}
    perm, acc = {}, set(cero)
    for c in CURSOS:
        acc |= por[c]
        perm[c] = set(acc)
    return perm, semana


def _raiz(t: str) -> str:
    return re.sub(r"[^a-záéíóúñü ]", "", t.lower()).strip()[:5]


def quitar(texto: str, w: str, signif: str, lang: str) -> str:
    # La forma escrita en el texto puede llevar otra puntuación final.
    for real in re.findall(r"“([^”]*)”", texto):
        if clave(real) == clave(w):
            w = real
            break
    q = re.escape(f"“{w}”")
    art = (r"(?:o|a|os|as|un|unha|o seu|a súa|os seus|as súas|esa|ese|este|esta)"
           if lang == "gl" else r"(?:el|la|los|las|un|una|su|sus|esa|ese|este|esta)")
    for pat in (rf",\s+{art}\s+{q}", rf",\s+{q}(?=[,.:;!?)])", rf"\s*—{q}—", rf"\s*\({q}\)"):
        texto = re.sub(pat, "", texto)
    # «… recollen os xoguetes: “Tidy up”.»: si el significado ya está en lo
    # que va justo antes, la glosa sobra entera.
    r = _raiz(signif.split(",")[0])
    while True:
        m = re.search(rf"([:,]\s*¡?)?{q}", texto)
        if not m:
            break
        antes = texto[max(0, m.start() - 60):m.start()].lower()
        if r and r in antes and m.group(1):
            texto = texto[:m.start()] + texto[m.end():]
        else:
            texto = texto[:m.start()] + (m.group(1) or "") + f"«{signif.split(',')[0]}»" + texto[m.end():]
    return texto


def meter(p: dict, w: str, g: str, e: str, n: int, xesto: tuple | None = None) -> None:
    def dentro(texto, s):
        m = re.search(rf"(?<![\wáéíóúñ]){re.escape(s)}(?![\wáéíóúñ])", texto, re.I) if s else None
        return m
    gc, ec = g.split(",")[0].strip(), e.split(",")[0].strip()
    mg, me = dentro(p["texto"]["gl"], gc), dentro(p["texto"]["es"], ec)
    if mg and me:
        p["texto"]["gl"] = p["texto"]["gl"][:mg.end()] + f" (“{w}”)" + p["texto"]["gl"][mg.end():]
        p["texto"]["es"] = p["texto"]["es"][:me.end()] + f" (“{w}”)" + p["texto"]["es"][me.end():]
    elif xesto:
        xg, xe = xesto
        p["texto"]["gl"] = (p["texto"]["gl"].rstrip() + f" Facemos o xesto, {xg[0].lower() + xg[1:]}: «{gc}», “{w}”.").strip()
        p["texto"]["es"] = (p["texto"]["es"].rstrip() + f" Hacemos el gesto, {xe[0].lower() + xe[1:]}: «{ec}», “{w}”.").strip()
    else:
        tg, te = PLANTILLAS[n % len(PLANTILLAS)]
        p["texto"]["gl"] = p["texto"]["gl"].rstrip() + " " + tg.format(g=gc, w=w)
        p["texto"]["es"] = p["texto"]["es"].rstrip() + " " + te.format(e=ec, w=w)
    p.setdefault("palabras", []).append(w)
    p.setdefault("vocabularioClave", []).append(g)
    p.setdefault("vocabularioClaveEs", []).append(e)


def arreglar(contos, perm, semana):
    cambios = 0
    for c in contos:
        # Los rehechos (O-20270101-2) están escritos a mano y sus palabras van
        # en la historia y en las misiones: aquí solo se miden.
        if not c.get("semanaSugerida") or c.get("ensina"):
            continue
        cur = c["cursoId"]
        ok = perm[cur]
        nov = NOVAS.get((cur, c["mesNumero"], c["semanaSugerida"]), {})
        for p in c["paginas"]:
            ok = perm[cur] | set(nov) if p.get("extra") else perm[cur]
            ws = list(p.get("palabras") or [])
            vg, ve = list(p.get("vocabularioClave") or []), list(p.get("vocabularioClaveEs") or [])
            keep = []
            for i, w in enumerate(ws):
                if clave(w) in ok:
                    keep.append(i)
                    continue
                cambios += 1
                p["texto"]["gl"] = quitar(p["texto"]["gl"], w, vg[i] if i < len(vg) else w, "gl")
                p["texto"]["es"] = quitar(p["texto"]["es"], w, ve[i] if i < len(ve) else w, "es")
            if len(keep) != len(ws):
                p["palabras"] = [ws[i] for i in keep]
                p["vocabularioClave"] = [vg[i] for i in keep if i < len(vg)]
                p["vocabularioClaveEs"] = [ve[i] for i in keep if i < len(ve)]
        sem_toda = semana.get((cur, c["mesNumero"], c["semanaSugerida"]), [])
        sem = sem_toda if cur != "curso_0_2" else []
        ten = {clave(w) for p in c["paginas"] for w in p.get("palabras") or []}
        faltan = [x for x in sem if clave(x["en"]) not in ten and x.get("gl") and x.get("es")]
        paginas = [p for p in c["paginas"] if not p.get("extra")] or c["paginas"]
        n = 0
        for x in faltan:
            libres = [p for p in paginas if len(p.get("palabras") or []) < MAX]
            if not libres:
                # R-3569: si las páginas están llenas (el visor pinta cuatro
                # palabras por página), el cuento crece con una página «E
                # ademais» con la lámina de la palabra y su gesto.
                nova = {"numero": len(c["paginas"]) + 1,
                        "tituloPagina": {"gl": "E ademais", "es": "Y además"},
                        "lamina": x.get("lamina") or c["paginas"][-1].get("lamina", ""),
                        "extra": True, "texto": {"gl": "", "es": ""},
                        "palabras": [], "vocabularioClave": [], "vocabularioClaveEs": []}
                c["paginas"].append(nova)
                paginas.append(nova)
                libres = [nova]
            vacias = [p for p in libres if not p.get("palabras")]
            con_sig = [p for p in libres if x["gl"].lower() in p["texto"]["gl"].lower()
                       and x["es"].lower() in p["texto"]["es"].lower()]
            dest = (vacias or con_sig or sorted(libres, key=lambda p: len(p.get("palabras") or []))
                    )[0]
            tpr = x.get("tprAction") if isinstance(x.get("tprAction"), dict) else {}
            meter(dest, x["en"], x["gl"], x["es"], n + c["mesNumero"],
                  (tpr["gl"], tpr["es"]) if dest.get("extra") and tpr.get("gl") and tpr.get("es") else None)
            n += 1
            cambios += 1
        # Una página sin ninguna palabra repasa una de la semana.
        for p in c["paginas"]:
            if not p.get("palabras") and sem_toda:
                x = sem_toda[(p.get("numero") or 0) % len(sem_toda)]
                meter(p, x["en"], x["gl"], x["es"], p.get("numero") or 0)
                cambios += 1
        # El significado declarado es el del catálogo (o el de la lección).
        for p in c["paginas"]:
            for i, w in enumerate(p.get("palabras") or []):
                k = clave(w)
                for campo, lang in (("vocabularioClave", "gl"), ("vocabularioClaveEs", "es")):
                    vals = p.get(campo) or []
                    validos = GLOSAS.get(k, {}).get(lang, set()) or ({nov[k][lang]} if k in nov and p.get("extra") else set())
                    if i < len(vals) and validos and vals[i] not in validos:
                        vals[i] = sorted(validos)[0]
                        cambios += 1
        ok = perm[cur]
        fr = c.get("tprOral") or {}
        if fr.get("fraseEn") and clave(fr["fraseEn"]) not in ok:
            x = next((x for x in sem_toda if isinstance(x.get("tprAction"), dict)), None)
            if x:
                c["tprOral"] = {"fraseEn": x["en"], "comandoGl": x["tprAction"]["gl"] + ".",
                                "comandoEs": x["tprAction"]["es"] + "."}
                cambios += 1
    return cambios


def medir(contos, perm, semana):
    fuera, faltan = [], []
    for c in contos:
        if not c.get("semanaSugerida"):
            continue
        ok = perm[c["cursoId"]]
        nov = NOVAS.get((c["cursoId"], c["mesNumero"], c["semanaSugerida"]), {})
        for p in c["paginas"]:
            ok = perm[c["cursoId"]] | set(nov) if p.get("extra") else perm[c["cursoId"]]
            for w in p.get("palabras") or []:
                if clave(w) not in ok:
                    fuera.append(f"{c['id']} p{p.get('numero')}: «{w}» no es de {c['cursoId']}")
            for lang in ("gl", "es"):
                for w in re.findall(r"“([^”]*)”", p["texto"][lang]):
                    if clave(w) not in ok:
                        fuera.append(f"{c['id']} p{p.get('numero')} {lang}: “{w}” no es de {c['cursoId']}")
        for m in c.get("misions") or []:
            for w in m["palabras"]:
                if clave(w) not in ok | set(nov):
                    fuera.append(f"{c['id']} misión {m['dia']}: «{w}» no es de {c['cursoId']}")
        fr = (c.get("tprOral") or {}).get("fraseEn", "")
        if fr and clave(fr) not in ok:
            fuera.append(f"{c['id']}: frase TPR «{fr}» no es de {c['cursoId']}")
        ten = {clave(w) for p in c["paginas"] for w in p.get("palabras") or []}
        ten |= {clave(w) for m in c.get("misions") or [] for w in m["palabras"]}
        if c["cursoId"] == "curso_0_2":
            continue  # 0-2 no cambia sus listas
        for x in semana.get((c["cursoId"], c["mesNumero"], c["semanaSugerida"]), []):
            if clave(x["en"]) not in ten:
                faltan.append(f"{c['id']}: «{x['en']}» de su semana no sale en el cuento")
    return fuera, faltan


def main() -> int:
    perm, semana = listas()
    NOVAS.update(_novas())
    GLOSAS.update(_glosas())
    contos = json.loads(CONTOS.read_text(encoding="utf-8"))
    if "--check" not in sys.argv:
        n = arreglar(contos, perm, semana)
        CONTOS.write_text(json.dumps(contos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{n} cambios")
    fuera, faltan = medir(contos, perm, semana)
    for l in (fuera + faltan):
        print(l)
    print(f"fuera de edad: {len(fuera)} · de su semana sin cuento: {len(faltan)}")
    return 1 if fuera or faltan else 0


if __name__ == "__main__":
    sys.exit(main())
