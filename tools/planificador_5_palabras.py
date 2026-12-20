#!/usr/bin/env python3
"""El inglés del trayecto: cinco palabras nuevas al día, leídas del contenido.

    python3 tools/planificador_5_palabras.py                     # los cinco cursos en números
    python3 tools/planificador_5_palabras.py 10 1                # semana 1 de octubre, primer curso
    python3 tools/planificador_5_palabras.py curso_4_5 10 1      # la misma semana, de 4-5 años
    python3 tools/planificador_5_palabras.py --check             # gate: cada curso cumple el modelo

Son cinco cursos —0-2, 2-3, 3-4, 4-5 y 5-6 años—, 800 palabras cada uno y
4.000 en total, sin que ninguna sea nueva dos veces en todo el trayecto.

Antes este script multiplicaba 5 × 4 × 4 × 10 y enseñaba «800» con veinte
palabras de muestra escritas en él: daba el número bueno aunque el curso no lo
tuviera. Ahora cuenta lo que hay en `assets/content/tpr/`, que es lo que viaja
en la app, y con --check falla si no es el modelo.

El modelo (documento «Modelo de Adquisición Natural y Proyección Anual»):
de lunes a jueves, cinco palabras nuevas al día en bloques A, B, C y D, con
repaso acumulativo; el viernes, ninguna nueva y reto con las veinte. Veinte por
semana, cuatro semanas por mes, diez meses: 800 por curso. Reparto 35/25/20/12/8 %
en CADA curso.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TPR = RAIZ / "assets" / "content" / "tpr"
MODELO = TPR / "modelo.json"

PALABRAS_POR_DIA = 5
DIAS_CON_NOVAS = 4
BLOQUES = ["A", "B", "C", "D"]
SEMANAS_POR_MES = 4
MESES = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6]
CURSOS = ["curso_0_2", "curso_2_3", "curso_3_4", "curso_4_5", "curso_5_6"]

# El reparto del documento del modelo. Es una decisión del programa, no una
# norma del CDI ni de la LDS: el orden de las categorías se inspira en el
# vocabulario temprano que describen, los porcentajes no salen de ellos.
REPARTO = {"noun": 35, "verb": 25, "adjective": 20, "phrase": 12, "complex": 8}

# La lista del linter del documento de arquitectura (`content_linter.py`).
PROHIBIDAS = {
    "sick", "disease", "syndrome", "trauma", "disorder", "infection",
    "fever", "pain", "hospital", "doctor", "medicine", "pill",
    "scared", "fear", "danger", "stranger", "bad", "ugly", "kill",
    "dead", "die", "punish", "sad", "depressed", "anxiety", "clinic",
}

NOMES_DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def plan_da_semana(palabras: list) -> list:
    """Los cinco días de una semana de tamaño variable: reparte en bloques A, B, C y D."""
    total = len(palabras)
    dias = []
    acum: list = []
    for i, bloque in enumerate(BLOQUES):
        inicio = (i * total) // DIAS_CON_NOVAS
        fin = ((i + 1) * total) // DIAS_CON_NOVAS
        nuevas = palabras[inicio:fin]
        dias.append({
            "dia": i + 1,
            "bloque": bloque,
            "nuevas": nuevas,
            "repaso": list(acum),
        })
        acum.extend(nuevas)
    dias.append({"dia": 5, "bloque": "", "nuevas": [], "repaso": list(palabras)})
    return dias


def leer_programa():
    """El modelo y, por curso, sus meses tal como los declara el modelo."""
    modelo = json.loads(MODELO.read_text(encoding="utf-8"))
    cursos = []
    for c in modelo.get("cursos", []):
        meses = [json.loads((RAIZ / ruta).read_text(encoding="utf-8"))
                 for ruta in c.get("meses", [])]
        cursos.append((c, meses))
    return modelo, cursos


def _clave(en: str) -> str:
    return " ".join(re.sub(r"[^a-z0-9]+", " ", en.lower()).split())


def _texto(valor) -> bool:
    return isinstance(valor, str) and valor.strip() != ""


def _bilingue(valor) -> bool:
    return isinstance(valor, dict) and _texto(valor.get("gl")) and _texto(valor.get("es"))


def comprobar() -> list:
    """Todo lo que no cumple el modelo, en frases. Vacío si todo está bien."""
    fallos = []
    try:
        modelo, cursos = leer_programa()
    except (OSError, json.JSONDecodeError) as e:
        return [f"No se puede leer el trayecto: {e}"]

    if modelo.get("ritmoDiario") != PALABRAS_POR_DIA:
        fallos.append(f"modelo.json: ritmoDiario es {modelo.get('ritmoDiario')}, no {PALABRAS_POR_DIA}.")
    if [c.get("id") for c, _ in cursos] != CURSOS:
        fallos.append(f"modelo.json: los cursos no son {CURSOS}.")
    for c, _ in cursos:
        if not _bilingue(c.get("etiqueta")):
            fallos.append(f"modelo.json: al curso {c.get('id')} le falta etiqueta en gl o es.")
    en_disco = {p.relative_to(RAIZ).as_posix() for p in TPR.glob("tpr.*.json")}
    en_disco |= {p.relative_to(RAIZ).as_posix() for p in TPR.glob("curso_*/tpr.*.json")}
    declarados = {ruta for c, _ in cursos for ruta in c.get("meses", [])}
    for sobra in sorted(en_disco - declarados):
        fallos.append(f"{sobra} está en disco pero no en modelo.json: la app no lo lee.")
    for falta in sorted(declarados - en_disco):
        fallos.append(f"modelo.json declara {falta}, que no existe.")
    dias = modelo.get("dias", [])
    if [d.get("bloque") for d in dias] != BLOQUES + [""]:
        fallos.append("modelo.json: los días no son A, B, C, D y el reto del viernes.")
    for d in dias:
        for campo in ("dinamica", "dinamicaFogar"):
            if not _bilingue(d.get(campo)):
                fallos.append(f"modelo.json: al día {d.get('dia')} le falta {campo} en gl o es.")
    if [c.get("clave") for c in modelo.get("categorias", [])] != list(REPARTO):
        fallos.append(f"modelo.json: las categorías no son {list(REPARTO)}.")
    for c in modelo.get("categorias", []):
        if not (_bilingue(c.get("nome")) and _bilingue(c.get("descricion"))):
            fallos.append(f"modelo.json: a la categoría {c.get('clave')} le falta texto en gl o es.")
    if not _bilingue(modelo.get("fontes")):
        fallos.append("modelo.json: falta la nota de fuentes en gl o es.")

    ids, vistas = set(), {}
    en_distintas = set()
    gran_total = 0
    for curso, meses in cursos:
        cid = curso.get("id")
        total = 0
        if sorted(m.get("mesCalendario") for m in meses) != sorted(MESES):
            fallos.append(f"{cid}: los meses no son {MESES}.")
        for m in meses:
            mes = m.get("mesCalendario")
            orden_bueno = MESES.index(mes) + 1 if mes in MESES else None
            if m.get("orden") != orden_bueno:
                fallos.append(f"{cid}, mes {mes}: el orden {m.get('orden')} no es el del curso.")
            semanas = m.get("semanas", [])
            if [s.get("semana") for s in semanas] != list(range(1, SEMANAS_POR_MES + 1)):
                fallos.append(f"{cid}, mes {mes}: las semanas no son 1, 2, 3 y 4.")
            for s in semanas:
                donde = f"{cid}, mes {mes}, semana {s.get('semana')}"
                if not _bilingue(s.get("tema")):
                    fallos.append(f"{donde}: falta el tema en gl o es.")
                palabras = s.get("palabras", [])
                if not palabras:
                    fallos.append(f"{donde}: semana vacía.")
                for p in palabras:
                    total += 1
                    gran_total += 1
                    en = p.get("en", "")
                    en_distintas.add(en.strip().lower())
                    if p.get("id") in ids:
                        fallos.append(f"{donde}: el id {p.get('id')} está repetido.")
                    ids.add(p.get("id"))
                    if not (_texto(en) and _texto(p.get("gl")) and _texto(p.get("es"))):
                        fallos.append(f"{donde}: «{en}» no tiene inglés, gallego y castellano.")
                    if not _bilingue(p.get("tprAction")):
                        fallos.append(f"{donde}: «{en}» no tiene gesto en gl y es.")
                    categoria = p.get("category")
                    if categoria not in REPARTO:
                        fallos.append(f"{donde}: «{en}» tiene la categoría {categoria!r}.")
                    if cid in ("curso_0_2", "curso_2_3") and (
                        categoria == "complex"
                        or (categoria == "phrase" and len(en.split()) > 1)
                    ):
                        fallos.append(f"{donde}: «{en}» ({categoria}) no corresponde a {cid}.")
                    clave = _clave(en)
                    if clave in vistas and not (p.get("volve") and vistas[clave].startswith(p["volve"])):
                        fallos.append(f"{donde}: «{en}» ya era nueva en {vistas[clave]}.")
                    vistas.setdefault(clave, donde)
                    malas = set(re.findall(r"\b[a-z]+\b", en.lower())) & PROHIBIDAS
                    if malas:
                        fallos.append(f"{donde}: «{en}» lleva {sorted(malas)}, que la lista excluye.")
        if total == 0:
            fallos.append(f"{cid}: curso sin palabras.")

    # O-20261217-7: el currículo 2-6 añade palabras de Cambridge/Oxford y quita
    # repeticiones; ninguna de las 3945 palabras de antes se puede perder.
    base = {l.strip() for l in (RAIZ / "tools/curriculo/palabras_base_3945.txt").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")}
    # Orden de Frank (20/12/2026): «Las únicas palabras permitidas son las que
    # corresponden por edad». Las que salieron de las listas de 2-6 están en el
    # archivo de rescate: no se pierden, pero ya no cuentan como huecos.
    archivo = json.loads((RAIZ / "tools/curriculo/archivo_palabras_fuera_de_edad.json").read_text(encoding="utf-8"))
    rescatadas = {p["en"].strip().lower() for v in archivo.values() for p in v}
    # O-20261220-3: las 3417 vuelven a las listas; las 29 que se escriben igual
    # que otra en inglés (salvo signos) entran una vez, con esa otra.
    _reg = RAIZ / "tools/curriculo/palabras_devueltas_20261220.json"
    if _reg.exists():
        _r = json.loads(_reg.read_text(encoding="utf-8"))
        rescatadas |= {p["en"].strip().lower() for p in _r["entradas"] if p["id"] in _r["fusionadas"]}
    perdidas = base - en_distintas - rescatadas
    if perdidas:
        fallos.append(f"Trayecto: se han perdido {len(perdidas)} palabras: {sorted(perdidas)[:10]}.")
    return fallos


def resumen() -> None:
    modelo, cursos = leer_programa()
    gran_total = 0
    for curso, meses in cursos:
        total = sum(len(s["palabras"]) for m in meses for s in m["semanas"])
        gran_total += total
        print(f"{curso['id']}: {len(meses)} meses, {total} palabras nuevas "
              f"({modelo['ritmoDiario']} al día de lunes a jueves).")
        cuenta = {}
        for m in meses:
            for s in m["semanas"]:
                for p in s["palabras"]:
                    cuenta[p["category"]] = cuenta.get(p["category"], 0) + 1
        for c in modelo["categorias"]:
            n = cuenta.get(c["clave"], 0)
            print(f"  {c['nome']['es']}: {n} ({round(100 * n / total) if total else 0} %)")
    print(f"Trayecto: {len(cursos)} cursos, {gran_total} palabras.")


def semana(curso_id: str, mes: int, numero: int) -> int:
    _, cursos = leer_programa()
    for curso, meses in cursos:
        if curso["id"] != curso_id:
            continue
        for m in meses:
            if m["mesCalendario"] != mes:
                continue
            for s in m["semanas"]:
                if s["semana"] != numero:
                    continue
                print(f"{curso_id}, mes {mes}, semana {numero}: {s['tema']['es']}")
                for d in plan_da_semana(s["palabras"]):
                    nuevas = ", ".join(p["en"] for p in d["nuevas"]) or "—"
                    print(f"  {NOMES_DIAS[d['dia'] - 1]:<10} {d['bloque'] or 'reto':<4} "
                          f"nuevas: {nuevas} · repaso: {len(d['repaso'])}")
                return 0
    print(f"No hay semana {numero} en el mes {mes} de {curso_id}.")
    return 1


def main(argv: list) -> int:
    if argv[:1] == ["--check"]:
        fallos = comprobar()
        for f in fallos:
            print(f"FALLO: {f}")
        if fallos:
            return 1
        print("El inglés cumple el modelo: cada semana con sus palabras de su edad "
              "(O-20261220-2), ninguna de las 3945 perdida: las 3417 devueltas a su edad "
              "(O-20261220-3, tools/curriculo/palabras_devueltas_20261220.json).")
        return 0
    if len(argv) == 2:
        return semana(CURSOS[0], int(argv[0]), int(argv[1]))
    if len(argv) == 3:
        return semana(argv[0], int(argv[1]), int(argv[2]))
    resumen()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
