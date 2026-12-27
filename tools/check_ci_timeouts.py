#!/usr/bin/env python3
"""F-20261202-1 (O-20261202-1): ningún paso del CI puede colgarse sin límite.

Pasó tres veces en dos días: el paso «Comprobar el paquete de voz y el tamaño
de descarga» se quedó parado (en un run bueno tarda un minuto) hasta que el
job llegó a su techo de 40 minutos, y Frank tuvo que relanzar a mano. La
descarga de bundletool no tenía tiempo máximo ni reintento, y el paso no tenía
límite propio.

Este gate falla si, en .github/workflows/*.yml:
  - un job no tiene `timeout-minutes`;
  - un paso que usa la red o bundletool (curl, wget, apt-get, `java -jar`) no
    tiene su propio `timeout-minutes`;
  - una llamada a `curl` no lleva `--max-time` y `--retry`;
  - bundletool corre sin tope de memoria (`-Xmx`) o sin que un paso anterior
    del mismo job haya parado el demonio de Gradle (F-20261222-1: la máquina se
    quedó sin responder y ni el límite del paso la paró);
  - aab_sin_simbolos.py corre con el demonio de Gradle vivo (F-20261224-1);
  - ffmpeg se instala sin la segunda fuente de tools/instalar_ffmpeg.sh, o el
    AAB se compila o se mide sin las voces comprimidas (F-20261225-3);
  - un workflow que despierta tras otro (`workflow_run`) cancela runs a nivel de
    workflow o no pregunta antes si hace falta correr (F-20261225-4);
  - las voces de Android se comprimen en fila con los gates, o el techo del job
    no da para hacerlo desde cero (F-20261227-4);
  - el AAB se compila con el demonio de Gradle vivo o sin límite (F-20261227-5).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
# F-20261202-4: sdkmanager también descarga (el NDK llegó corrupto).
RED = re.compile(r"\b(curl|wget|apt-get|java\s+(?:-\S+\s+)*-jar|sdkmanager|instalar_ffmpeg\.sh)\b")
BUNDLETOOL = re.compile(r"\bjava\s+((?:-\S+\s+)*)-jar\s+\S*bundletool")


def main() -> int:
    fallos: list[str] = []
    for wf in sorted((RAIZ / ".github" / "workflows").glob("*.yml")):
        d = yaml.safe_load(wf.read_text(encoding="utf-8")) or {}
        # YAML lee la clave `on` como True.
        if "workflow_run" in (d.get(True) or d.get("on") or {}):
            if "concurrency" in d:
                fallos.append(f"{wf.name}: tras otro workflow, la concurrencia va en el job, no en el workflow")
            for nome_job, job in (d.get("jobs") or {}).items():
                if nome_job != "fai_falta" and "fai_falta" not in str(job.get("if") or ""):
                    fallos.append(f"{wf.name} · job «{nome_job}»: se repite tras otro workflow sin preguntar si hace falta")
        for nome_job, job in (d.get("jobs") or {}).items():
            if "timeout-minutes" not in job:
                fallos.append(f"{wf.name} · job «{nome_job}»: sin timeout-minutes")
            # F-20261227-4: gates (64 min), voces desde cero (hasta 75) y el AAB.
            todo = " ".join(p.get("run") or "" for p in job.get("steps") or [])
            if "voces_android.py --en-el-servidor" in todo and "gates.sh" in todo:
                if job.get("timeout-minutes", 0) < 155:
                    fallos.append(f"{wf.name} · job «{nome_job}»: no le cabe comprimir las voces desde cero")
                if not any(n != nome_job and "voces_android.py --en-el-servidor" in " ".join(
                        p.get("run") or "" for p in j.get("steps") or []) for n, j in d["jobs"].items()):
                    fallos.append(f"{wf.name}: las voces de Android no se comprimen en paralelo a los gates")
            gradle_parado = False
            for i, paso in enumerate(job.get("steps") or []):
                run = paso.get("run") or ""
                nome = paso.get("name") or f"paso {i + 1}"
                if RED.search(run) and "timeout-minutes" not in paso:
                    fallos.append(f"{wf.name} · «{nome}»: usa la red o bundletool sin timeout-minutes")
                if re.search(r"\bapt-get\b[^\n]*\bffmpeg\b", run):
                    fallos.append(f"{wf.name} · «{nome}»: ffmpeg sin segunda fuente; usa tools/instalar_ffmpeg.sh")
                # tools/voces_android.py y voces_ios.py importan av: sin él los gates
                # del flujo de iPhone caían después de 40 minutos.
                if re.search(r"pip install[^\n]*\bpyyaml\b", run) and not re.search(r"pip install[^\n]*\bav\b", run):
                    fallos.append(f"{wf.name} · «{nome}»: los gates necesitan av y no lo instala")
                if "app-release.aab" in run and "always()" in str(paso.get("if") or "") \
                        and "steps.opus.outcome == 'success'" not in str(paso.get("if")):
                    fallos.append(f"{wf.name} · «{nome}»: toca el AAB aunque las voces no se hayan comprimido")
                for m in BUNDLETOOL.finditer(run):
                    if "-Xmx" not in m.group(1):
                        fallos.append(f"{wf.name} · «{nome}»: bundletool sin -Xmx")
                    if not gradle_parado:
                        fallos.append(f"{wf.name} · «{nome}»: bundletool con el demonio de Gradle vivo")
                # F-20261227-5: compilar el AAB con el demonio del APK aún vivo.
                m = re.search(r"\bflutter build appbundle\b", run)
                if m and "pkill -f GradleDaemon" not in run[:m.start()]:
                    fallos.append(f"{wf.name} · «{nome}»: compila el AAB sin parar antes el demonio de Gradle")
                if m and "timeout-minutes" not in paso:
                    fallos.append(f"{wf.name} · «{nome}»: compila el AAB sin timeout-minutes")
                # F-20261224-1: reescribir el AAB (medio giga) con el demonio vivo
                # apagó la máquina de main. Compilar lo vuelve a abrir.
                for linea in run.splitlines():
                    if re.search(r"\bflutter build\b|\bgradlew\b", linea):
                        gradle_parado = False
                    elif "pkill -f GradleDaemon" in linea:
                        gradle_parado = True
                    elif "aab_sin_simbolos.py" in linea and not gradle_parado:
                        fallos.append(f"{wf.name} · «{nome}»: reescribe el AAB con el demonio de Gradle vivo")
                # Cada llamada a curl, con su continuación de línea incluida.
                for m in re.finditer(r"\bcurl\b((?:[^\n]*\\\n)*[^\n]*)", run):
                    orde = m.group(1)
                    for opcion in ("--max-time", "--retry"):
                        if opcion not in orde:
                            fallos.append(f"{wf.name} · «{nome}»: curl sin {opcion}")
    if fallos:
        print("FALLO (F-20261202-1): pasos del CI que pueden colgarse sin límite:")
        for f in fallos:
            print("  " + f)
        return 1
    print("OK: todos los jobs y los pasos de red del CI tienen su límite de tiempo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
