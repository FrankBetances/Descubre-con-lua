#!/usr/bin/env python3
"""Pinta los dibujos de los cuentos, hace sus hojas y pone en la app lo completo.

    python3 tools/encargo_cuentos/montar.py [--todas]

Lo corre GitHub (.github/workflows/cuentos.yml) en cada subida que toca los
dibujos. Hace una hoja por cuento en docs/capturas/hojas (solo las que cambian,
o todas con --todas) y un estado.txt con lo que falta. Un grupo de cuentos
entra en la app cuando no le falta ni un dibujo: nunca a medias.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
LAM = RAIZ / "assets/brand/laminas"
CONTOS = RAIZ / "assets/content/cuentos"
HOJAS = RAIZ / "docs/capturas/hojas"
sys.path[:0] = [str(AQUI), str(RAIZ / "tools")]
from svg import svg  # noqa: E402

GRUPOS = {"0 a 2 años": ["f02_a", "f02_b"], "2 a 3 años": ["f23_a", "f23_b"],
          "4 a 5 años": ["f45_a", "f45_b"], "5 a 6 años": ["f56_a", "f56_b"]}
SOLTOS = "Cuentos sueltos"


def corre(*orde):
    print("+", *orde, flush=True)
    subprocess.run(orde, cwd=RAIZ, check=True)


def le(nome):
    return json.loads((AQUI / f"textos/{nome}.json").read_text(encoding="utf-8"))


def debuxado(clave):
    return (LAM / f"{clave}.json").is_file()


def chrome():
    for c in (os.environ.get("CHROME"), "google-chrome", "/opt/pw-browsers/chromium"):
        if c and shutil.which(c):
            return shutil.which(c)
    sys.exit("No hay Chrome para hacer las hojas")


def folla(nome, claves, cr, tmp):
    filas = (len(claves) + 1) // 2
    html, png = tmp / f"{nome}.html", tmp / f"{nome}.png"
    corpo = "".join(f"<div>{svg(json.loads((LAM / f'{k}.json').read_text(encoding='utf-8')), 4)}</div>" for k in claves)
    html.write_text('<meta charset="utf-8"><body style="margin:0;background:#fff;display:grid;'
                    f'grid-template-columns:640px 640px;gap:6px">{corpo}</body>', encoding="utf-8")
    subprocess.run([cr, "--headless", "--no-sandbox", "--hide-scrollbars", f"--window-size=1286,{filas * 406}",
                    f"--screenshot={png}", html.as_uri()], check=True, capture_output=True, timeout=120)
    Image.open(png).convert("RGB").save(HOJAS / f"{nome}.webp", quality=82)


def copia_app(cartafol):
    """Las pantallas y pruebas que entran con ese grupo, guardadas como .txt."""
    base = AQUI / cartafol
    for f in sorted(base.rglob("*.txt")):
        rel = f.relative_to(base).with_suffix("")
        if cartafol == "app_0_2":
            rel = Path("test/features") / ("" if rel.name.startswith("ux_") else "cuentos") / rel.name
        destino = RAIZ / rel
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(f.read_text(encoding="utf-8"), encoding="utf-8")


def main() -> int:
    HOJAS.mkdir(parents=True, exist_ok=True)
    antes = {f.name: f.read_bytes() for f in LAM.glob("*conto_*.json")}
    antes.update({f.name: f.read_bytes() for f in LAM.glob("microcuento_*.json")})
    corre(sys.executable, "tools/draw_contos_refeitos.py")
    pixel = RAIZ / "tools/laminas_pixel/contos_refeitos.py"
    if pixel.is_file():
        corre(sys.executable, str(pixel))

    import draw_contos_refeitos as dcr
    dcr._sumar()
    meus = set(dcr.ESCENAS)
    cambiou = {k for k in meus if antes.get(f"{k}.json") != (LAM / f"{k}.json").read_bytes()}

    # Los cuentos: nombre de la hoja, sus dibujos y su grupo.
    lista = []
    for g, fs in GRUPOS.items():
        for f in fs:
            lista += [(k, [f"{k}_{i}" for i in range(1, len(c["paginas"]) + 1)], g) for k, c in le(f).items()]
    # Algún id del banco acaba en guion bajo; la lámina lleva uno solo.
    lista += [(k.rstrip("_"), [f"{k.rstrip('_')}_{i}" for i in range(1, len(c["paginas"]) + 1)], SOLTOS)
              for k, c in le("fbanco").items()]
    micro = le("fmicro")
    lista += [("microcuento_" + k.replace(".", "_"), [la["lamina"] for la in c["laminas"]], SOLTOS)
              for k, c in micro.items() if not k.startswith("HIS-")]

    faltan, tmp, cr = {}, Path(tempfile.mkdtemp()), None
    for nome, claves, g in lista:
        # Los microcuentos ya tenían dibujo: cuenta solo el nuevo.
        novos = [k for k in claves if k in meus]
        faltan.setdefault(g, []).extend(k for k in claves if k not in meus)
        if novos and ("--todas" in sys.argv or cambiou & set(novos) or not (HOJAS / f"{nome}.webp").is_file()):
            cr = cr or chrome()
            folla(nome, novos, cr, tmp)
    if not pixel.is_file():
        faltan[SOLTOS] += [la["imaxe"] for k, c in micro.items() if k.startswith("HIS-") for la in c["laminas"]]

    entran = []
    historias = {c["id"]: c for c in json.loads((CONTOS / "historias_progresivas.json").read_text(encoding="utf-8"))}
    banco = {c["id"]: c for c in json.loads((CONTOS / "banco100_cuentos.json").read_text(encoding="utf-8"))}
    for g, fs in GRUPOS.items():
        if not faltan[g] and not all(historias[k].get("ensina") for f in fs for k in le(f)):
            for f in fs:
                corre(sys.executable, "tools/poner_contos_refeitos.py", f"{AQUI}/textos/{f}.json")
            if g == "0 a 2 años":
                copia_app("app_0_2")
            entran.append(g)
    if not faltan[SOLTOS] and not all(banco[k].get("ensina") for k in le("fbanco")):
        corre(sys.executable, "tools/poner_contos_banco.py", f"{AQUI}/textos/fbanco.json")
        corre(sys.executable, "tools/poner_microcontos.py", f"{AQUI}/textos/fmicro.json")
        copia_app("app_sueltos")
        # El microcuento de la oveja cambia de historia: su frase propia también.
        t = RAIZ / "tools/escenas/microcuentos_propios.py"
        t.write_text(t.read_text(encoding="utf-8")
                     .replace("Where is the lost sheep? Touch the little sheep!", "Where is the blue ribbon? Touch the little sheep!")
                     .replace("Yes! The lost sheep! It has a blue ribbon!", "Yes! The little sheep! It has a blue ribbon!"), encoding="utf-8")
        entran.append(SOLTOS)
    if entran:
        for o in ("gen_leccions", "curriculo/sincronizar_importancia", "curriculo/niveles_por_importancia",
                  "gen_leccions", "gen_escenas", "export_voice_corpus", "fonetica/xera_fonetica",
                  "xera_ponte_ao_dia"):
            corre(sys.executable, f"tools/{o}.py")

    total = sum(map(len, faltan.values()))
    (HOJAS / "estado.txt").write_text(
        f"Faltan {total} dibujos.\n" + "".join(
            f"{g}: faltan {len(v)}{'. Siguiente: ' + v[0] if v else ', grupo completo'}\n" for g, v in faltan.items()),
        encoding="utf-8")
    print((HOJAS / "estado.txt").read_text(encoding="utf-8"))
    if os.environ.get("GITHUB_OUTPUT"):
        # Se capturan los que entran y los que ya estaban y cambian de dibujo.
        nums = ",".join(sorted({k[6:9] for g in entran if g in GRUPOS for f in GRUPOS[g] for k in le(f)}
                               | {n[6:9] for n, cl, g in lista if g in GRUPOS and not faltan[g] and cambiou & set(cl)}))
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as s:
            s.write(f"entran={'si' if entran else 'no'}\ncontos={nums}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
