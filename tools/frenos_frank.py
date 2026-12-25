#!/usr/bin/env python3
"""F-20261222-3: frenos pedidos por Frank el 22/12/2026: «Antes de continuar
necesito que se generen frenos y hooks para evitar que esto vuelva a pasar».

Claude Code escribía el criterio, el test y la evidencia, y los gates solo
miraban que hubiera algo escrito. Aquí lo que decide son las palabras de Frank:

  (sin opciones)  Gate. Ninguna orden desde O-20261222-1 está «cumplida» sin
                  una línea «Visto por Frank: «…» (fecha)», y ninguna orden
                  cumplida, de la fecha que sea, lleva una evidencia que diga
                  que no se ha visto en la app.
  --commit        Hook commit-msg. Cada cita de Frank que se añade a
                  docs/ORDENES.md o a docs/VISTO_BUENO.md tiene que estar,
                  palabra por palabra, en un mensaje suyo de esta sesión.
  --build         Hook pre-push a main y primer paso de los flujos que
                  compilan para el móvil. Sin permiso de Frank para ESTE código
                  (docs/VISTO_BUENO.md), y sin la captura que él ha visto antes
                  de darlo, no hay build. Frank, 22/12/2026: «antes del lanzar
                  el build quiero ver una captura que me demuestre que el
                  trabajo está hecho».
  --huella        La huella del código actual, para apuntar el permiso.
  --autotest      Comprueba que cada freno frena.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORDENES = RAIZ / "docs/ORDENES.md"
VISTO = RAIZ / "docs/VISTO_BUENO.md"
DESDE = "O-20261222-1"
# Lo que llega al móvil: si cambia algo de esto, el permiso anterior no vale.
DEL_MOVIL = ["lib", "assets", "ios", "android", "pubspec.yaml"]
PIDE_BUILD = re.compile(r"\b(build|builds|compila\w*|testflight|lanza\w*|sube\w*|main)\b", re.I)
SIN_VER = re.compile(r"no (?:lo|la|los|las) he (?:visto|abierto)|sin (?:abrir|ver) la app|"
                     r"no se ha (?:visto|abierto)", re.I)
VISTO_POR = re.compile(r"^Visto por Frank: «(.+?)» \(\d{2}/\d{2}/\d{4}\)", re.M)


def _git(*a: str) -> str:
    return subprocess.run(["git", *a], cwd=RAIZ, capture_output=True, text=True, check=True).stdout


def _limpio(t: str) -> str:
    return re.sub(r"\s+", " ", t.replace("«", "").replace("»", "")).strip().lower()


def mensajes_de_frank(carpeta: Path | None = None) -> str | None:
    """Todo lo que Frank ha escrito en esta máquina, o None si no hay registro."""
    carpeta = carpeta or Path.home() / ".claude" / "projects"
    ficheros = list(carpeta.glob("*/*.jsonl")) if carpeta.is_dir() else []
    if not ficheros:
        return None
    out: list[str] = []

    def textos(c) -> list[str]:
        if isinstance(c, str):
            return [c]
        return [b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text"]

    for f in ficheros:
        with f.open(encoding="utf-8", errors="replace") as fh:
            for l in fh:
                humano = '"human"' in l and '"type":"user"' in l
                if not humano and '"queued_command"' not in l:
                    continue
                try:
                    j = json.loads(l)
                except json.JSONDecodeError:
                    continue
                if j.get("type") == "user" and (j.get("origin") or {}).get("kind") == "human":
                    out += textos((j.get("message") or {}).get("content"))
                a = j.get("attachment") or {}
                if a.get("type") == "queued_command":
                    out += [t for t in textos(a.get("prompt"))
                            if "<task-notification>" not in t and "[SYSTEM NOTIFICATION" not in t]
    return "\n".join(_limpio(t) for t in out)


def cita_es_real(cita: str, dicho: str) -> bool:
    """La cita, entera; un recorte se marca con «[…]» y cada trozo es literal."""
    trozos = [_limpio(t) for t in re.split(r"\[?(?:…|\.\.\.)\]?", cita)]
    trozos = [t for t in trozos if t]
    return bool(trozos) and all(t in dicho for t in trozos)


def citas_de(linea: str) -> list[str]:
    if linea.startswith((">", "Visto por Frank:", "- permiso ")):
        a, b = linea.find("«"), linea.rfind("»")
        if a != -1 and b > a:
            return [linea[a + 1:b]]
    return []


def freno_citas() -> list[str]:
    dif = _git("diff", "--cached", "-U0", "--", "docs/ORDENES.md", "docs/VISTO_BUENO.md")
    nuevas = [c for l in dif.splitlines() if l.startswith("+") and not l.startswith("+++")
              for c in citas_de(l[1:])]
    if not nuevas:
        return []
    dicho = mensajes_de_frank()
    if dicho is None:
        return ["no encuentro los mensajes de Frank en esta máquina; no se puede citar lo que no se comprueba"]
    return [f"Frank no ha escrito esto: «{c[:140]}»" for c in nuevas if not cita_es_real(c, dicho)]


def ordenes(texto: str) -> list[tuple[str, str]]:
    return [(b.split(" · ")[0].strip(), b) for b in re.split(r"^## (?=O-\d)", texto, flags=re.M)[1:]]


def freno_cumplidas(texto: str) -> list[str]:
    fallos = []
    for o, b in ordenes(texto):
        if not re.search(r"^Estado: cumplida\s*$", b, re.M):
            continue
        if SIN_VER.search("\n".join(l for l in b.splitlines() if "videncia:" in l)):
            fallos.append(f"{o}: está «cumplida» y su evidencia dice que no se ha visto en la app")
        clave = lambda x: tuple(int(n) for n in re.findall(r"\d+", x))
        if clave(o) >= clave(DESDE) and not VISTO_POR.search(b):
            fallos.append(f"{o}: está «cumplida» sin «Visto por Frank: «…» (dd/mm/aaaa)»; solo Frank da una orden por cumplida")
    return fallos


def huella(ref: str = "HEAD") -> str:
    ids = [_git("rev-parse", f"{ref}:{p}").strip() for p in DEL_MOVIL]
    return hashlib.sha1("".join(ids).encode()).hexdigest()[:12]


def freno_build(texto: str, h: str, raiz: Path = RAIZ) -> list[str]:
    for l in texto.splitlines():
        m = re.match(r"- permiso ([0-9a-f]{12}) · captura (docs/capturas/\S+\.png) · "
                     r"\d{2}/\d{2}/\d{4} · «(.+)»\s*$", l)
        if (m and m.group(1) == h and PIDE_BUILD.search(m.group(3))
                and (raiz / m.group(2)).is_file()):
            return []
    return [f"Frank no ha dado permiso para compilar este código (huella {h}). "
            "Sin la captura que ha visto y su frase en docs/VISTO_BUENO.md no se sube a main ni se lanza ningún build."]


def freno_sin_terminar(ordenes: str, defectos: str) -> list[str]:
    """F-20261225-6: un único build, con todo terminado. Un defecto abierto o un
    criterio sin cerrar lo para. Solo pasa el criterio que lleva escrito a qué
    espera de fuera del código: «· espera: …»."""
    # «(vacío mientras no la haya)» es la plantilla de ORDENES.md, no una orden.
    faltan = [l[6:90] for l in ordenes.splitlines()
              if l.startswith("- [ ] ") and "(vacío mientras" not in l and not re.search(r"· espera: \S", l)]
    faltan += [l[2:90] for l in defectos.splitlines() if l.startswith("- ")]
    return [f"Queda trabajo sin terminar y no se lanza ningún build: {f}" for f in faltan]


def autotest() -> int:
    mal = []
    if not freno_sin_terminar("\n## O-1\n- [ ] falta algo", ""):
        mal.append("deja compilar con un criterio abierto")
    if not freno_sin_terminar("\n## O-1\n- [x] a", "Abiertos:\n- un defecto"):
        mal.append("deja compilar con un defecto abierto")
    if freno_sin_terminar("\n## O-1\n- [x] a\n- [ ] b · espera: el build", "Abiertos: ninguno."):
        mal.append("no deja compilar con todo terminado")
    ord_ = "## O-20261222-1 · x\n\nEstado: cumplida\n{}\n- [x] a · evidencia: b {}\n"
    if not freno_cumplidas(ord_.format("", "")):
        mal.append("deja cerrar una orden sin Frank")
    if not freno_cumplidas(ord_.format("Visto por Frank: «vale» (22/12/2026)", "No lo he visto en la app.")):
        mal.append("deja cerrar lo que no se ha visto")
    if freno_cumplidas(ord_.format("Visto por Frank: «vale» (22/12/2026)", "")):
        mal.append("no deja cerrar lo que Frank ha visto")
    h, dia = "0123456789ab", "22/12/2026"
    with tempfile.TemporaryDirectory() as t:
        r = Path(t)
        (r / "docs/capturas").mkdir(parents=True)
        (r / "docs/capturas/a.png").write_bytes(b"x")
        linea = "- permiso {} · captura docs/capturas/{}.png · " + dia + " · «{}»"
        for caso, texto in {
            "sin permiso": "",
            "con un «vale» que no nombra el build": linea.format(h, "a", "vale"),
            "con un permiso de otro código": linea.format("f" * 12, "a", "lanza el build"),
            "sin la captura": linea.format(h, "falta", "lanza el build"),
            "sin nombrar la captura": f"- permiso {h} · {dia} · «lanza el build»",
        }.items():
            if not freno_build(texto, h, r):
                mal.append("deja compilar " + caso)
        if freno_build(linea.format(h, "a", "lanza el build"), h, r):
            mal.append("no deja compilar con captura y permiso")
    dicho = _limpio("No no y no haz lo que pedí con lo que hay ahora")
    if not cita_es_real("haz lo que pedí […] hay ahora", dicho) or cita_es_real("lanza el build", dicho):
        mal.append("no distingue una cita real de una inventada")
    for m in mal:
        print("FALLO: " + m)
    return 1 if mal else 0


def main() -> int:
    op = sys.argv[1] if len(sys.argv) > 1 else ""
    if op == "--huella":
        print(huella())
        return 0
    if op == "--autotest":
        r = autotest()
        print("OK: los frenos frenan." if r == 0 else "")
        return r
    if op == "--commit":
        fallos = freno_citas() + freno_cumplidas(ORDENES.read_text(encoding="utf-8"))
    elif op == "--build":
        fallos = freno_build(VISTO.read_text(encoding="utf-8") if VISTO.exists() else "", huella())
        fallos += freno_sin_terminar(
            ORDENES.read_text(encoding="utf-8"),
            (RAIZ / "docs/DEFECTOS_ABIERTOS.md").read_text(encoding="utf-8"))
    else:
        fallos = freno_cumplidas(ORDENES.read_text(encoding="utf-8"))
        if autotest():
            fallos.append("autotest en rojo")
    for f in fallos:
        print("ALTO (F-20261222-3): " + f, file=sys.stderr)
    if not fallos:
        print("OK: frenos de Frank en su sitio.")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
