#!/usr/bin/env python3
"""O-20261224-1: cada acierto se celebra y nada señala al que no acierta.

Falla, con fichero, línea y motivo, si:

  1. Una pregunta de tocar imagen (`.esToca`, `tocaImaxe`, `paso.toca`) se
     pinta sin la pieza común `TocaECelebra`, o una de las tres pantallas que
     las enseñan deja de usar `TocaECelebra` y `FelicitacionAcertos`.
  2. En esas pantallas o en la pieza común vuelve el rojo o el naranja de
     alarma, o un icono de aspa, de cancelar o de error.
  3. En lo que se le enseña al niño se habla de fallos, de errores, de
     intentos o se cuenta «N de M aciertos».
  4. El botón de seguir vuelve a depender de haber acertado.
  5. Las láminas de una pregunta de hacer con el cuerpo, o las del par de
     «Escucha y señala», vuelven a pintarse sueltas, sin poder tocarlas, o las
     preguntas de Lúa (EMPEZAR y juego de hoy) dejan de celebrar al tocar.

    python3 tools/check_celebracion.py
    python3 tools/check_celebracion.py --raiz OTRA_CARPETA
    python3 tools/check_celebracion.py --autotest
"""

from __future__ import annotations

import colorsys
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PEZA = "lib/core/widgets/toca_e_celebra.dart"
PANTALLAS = [
    "lib/features/familias/widgets/learn_duolingo.dart",
    "lib/features/rutinas/views/micro_capsule_session_screen.dart",
    "lib/features/familias/views/xogos_escoita_screen.dart",
]
ANIMOS = "assets/content/premios/animos.json"

LECCION, SESION = PANTALLAS[0], PANTALLAS[1]
PASO_PAR = "lib/features/familias/widgets/paso_escoita.dart"
ESTIMULACION = "lib/features/estimulacion/views/estimulacion_screen.dart"
XOGO = "lib/features/familias/views/xogo_de_hoxe_screen.dart"
HOXE = "lib/features/familias/views/hoxe_familias_screen.dart"
# Fichero y bloque donde no puede haber una lámina de pregunta sin tocar.
BLOQUES_QUE_TOCAN = [
    (SESION, r"\bWidget _buildSceneQuestion\b"),
    (ESTIMULACION, r"\bclass _BloqueEscoita\b"),
    (XOGO, r"\bclass _DialogoLuaXogoState\b"),
    (HOXE, r"\bclass _PasoEscalonado\b"),
]

LE_TOCAR = re.compile(r"\.esToca\b|\btocaImaxe\b|\b(?:paso|p)\.toca\b")

PROHIBIDOS = re.compile(
    r"\bColors\.(?:red|orange|deepOrange|amber)\w*"
    r"|\bAppTheme\.(?:error|errorBg|errorInk|warning|warningBg)\b"
    r"|\bcolorScheme\.error\w*"
    r"|\bIcons\.(?:close|cancel|error)\w*"
)
HEX = re.compile(r"\bColor\(\s*0x([0-9A-Fa-f]{8})\s*\)")
HEX_DE_ALARMA = {"C62828", "FFEBEE", "E65100", "BF360C", "FFF4D6"}

# Tonos cálidos saturados que ya son de la marca. Cada uno con su motivo: uno
# nuevo entra aquí a la vista, no por la puerta de atrás.
PERMITIDOS = {
    "B23A1E": "texto de los temas coral del camino (O-20261222-3, marca)",
    "B0215F": "texto de los temas rosa del camino (O-20261222-3, marca)",
    "F3B34C": "la gata Lúa dibujada en la escena del cuento",
}

PALABRAS = re.compile(
    r"\b(?:fallos?|fallaste(?:is)?|fallaches|fallou|fall[oó]|errores|erros?|"
    r"error|mal|incorrect[oa]s?|intentos)\b",
    re.IGNORECASE,
)
_N = r"(?:\d+|\$\{[^}]*\}|\$\w+|\{\w+\}|\bN\b|\bM\b)"
RECUENTO = re.compile(
    rf"{_N}\s+de\s+{_N}\s+(?:aciertos|acertos|respuestas|respostas)"
    rf"|\b(?:aciertos|acertos)\s*:\s*{_N}",
    re.IGNORECASE,
)


def lexa(fonte: str) -> tuple[str, list[tuple[int, int, str]]]:
    """El Dart sin comentarios (mismas líneas) y sus cadenas como
    (línea, posición, texto)."""
    codigo = list(fonte)
    cadenas: list[tuple[int, int, str]] = []
    i, n = 0, len(fonte)

    def baleira(a: int, b: int) -> None:
        for k in range(a, b):
            if codigo[k] != "\n":
                codigo[k] = " "

    while i < n:
        c = fonte[i]
        if fonte.startswith("//", i):
            fin = fonte.find("\n", i)
            fin = n if fin < 0 else fin
            baleira(i, fin)
            i = fin
        elif fonte.startswith("/*", i):
            fin = fonte.find("*/", i + 2)
            fin = n if fin < 0 else fin + 2
            baleira(i, fin)
            i = fin
        elif c in "'\"":
            raw = i > 0 and fonte[i - 1] == "r"
            comiña = c * 3 if fonte.startswith(c * 3, i) else c
            j = i + len(comiña)
            chaves = 0
            while j < n:
                if not raw and fonte[j] == "\\":
                    j += 2
                    continue
                if not raw and fonte.startswith("${", j):
                    chaves += 1
                    j += 2
                    continue
                if chaves and fonte[j] == "}":
                    chaves -= 1
                elif not chaves and fonte.startswith(comiña, j):
                    break
                j += 1
            cadenas.append(
                (fonte.count("\n", 0, i) + 1, i, fonte[i + len(comiña):j]))
            i = j + len(comiña)
        else:
            i += 1
    return "".join(codigo), cadenas


def linea(texto: str, pos: int) -> int:
    return texto.count("\n", 0, pos) + 1


def alarma(argb: str) -> bool:
    """Rojo o naranja opaco y saturado."""
    argb = argb.upper()
    rgb = argb[2:]
    if rgb in HEX_DE_ALARMA:
        return True
    if argb[:2] != "FF" or rgb in PERMITIDOS:
        return False
    r, g, b = (int(rgb[k:k + 2], 16) / 255 for k in (0, 2, 4))
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return s >= 0.5 and v >= 0.5 and (h * 360 <= 48 or h * 360 >= 330)


def expresion(codigo: str, pos: int) -> str:
    """El valor de un parámetro desde [pos] hasta su coma o su cierre."""
    fondo = 0
    for k in range(pos, len(codigo)):
        c = codigo[k]
        if c in "([{":
            fondo += 1
        elif c in ")]}":
            if fondo == 0:
                return codigo[pos:k]
            fondo -= 1
        elif c == "," and fondo == 0:
            return codigo[pos:k]
    return codigo[pos:]


def bloque(codigo: str, patron: str) -> tuple[int, str] | None:
    """Desde [patron] hasta la llave que cierra lo que abre."""
    m = re.search(patron, codigo)
    if not m:
        return None
    ini = codigo.find("{", m.end())
    fondo = 0
    for k in range(ini, len(codigo)):
        fondo += {"{": 1, "}": -1}.get(codigo[k], 0)
        if not fondo:
            return m.start(), codigo[m.start():k + 1]
    return m.start(), codigo[m.start():]


def revisar(raiz: Path) -> list[str]:
    fallos: list[str] = []

    def apunta(ruta: str, n: int, regra: int, motivo: str) -> None:
        fallos.append(f"{ruta}:{n}: regla {regra}: {motivo}")

    fontes: dict[str, tuple[str, list[tuple[int, int, str]]]] = {}
    for f in sorted((raiz / "lib").rglob("*.dart")):
        fontes[f.relative_to(raiz).as_posix()] = lexa(
            f.read_text(encoding="utf-8"))

    # 1. Toda pregunta de tocar, con la pieza común.
    if PEZA not in fontes:
        apunta(PEZA, 1, 1, "falta la pieza común de tocar y celebrar")
    for ruta in PANTALLAS:
        if ruta not in fontes:
            apunta(ruta, 1, 1, "no existe la pantalla que hay que vigilar")
            continue
        for peza in ("TocaECelebra", "FelicitacionAcertos"):
            if not re.search(rf"\b{peza}\(", fontes[ruta][0]):
                apunta(ruta, 1, 1, f"no usa {peza}")
    for ruta, (codigo, _) in fontes.items():
        if ruta == PEZA or ruta in PANTALLAS:
            continue
        m = LE_TOCAR.search(codigo)
        pinta = re.search(r"\bWidget\s+\w+\(|\bonTap\b", codigo)
        if m and pinta and not re.search(r"\bTocaECelebra\(", codigo):
            apunta(ruta, linea(codigo, m.start()), 1,
                   f"pinta una pregunta de tocar ({m.group(0)}) sin "
                   "TocaECelebra")

    vixiadas = [r for r in [*PANTALLAS, PEZA] if r in fontes]
    for ruta in vixiadas:
        codigo, cadenas = fontes[ruta]

        # 2. Ni rojo, ni naranja, ni aspas.
        for m in PROHIBIDOS.finditer(codigo):
            # El aspa que cierra la pantalla no juzga ninguna respuesta.
            if m.group(0).startswith("Icons.close") and re.search(
                    r"\.(?:maybePop|pop)\(", codigo[m.end():m.end() + 320]):
                continue
            apunta(ruta, linea(codigo, m.start()), 2,
                   f"{m.group(0)} es de alarma")
        for m in HEX.finditer(codigo):
            if alarma(m.group(1)):
                apunta(ruta, linea(codigo, m.start()), 2,
                       f"color 0x{m.group(1)}: rojo o naranja de alarma")

        # 3. Lo que se enseña.
        for n, pos, texto in cadenas:
            antes = codigo[max(0, pos - 24):pos]
            if re.search(r"(?:\bimport\s+|\bexport\s+|Key\(\s*r?)$", antes):
                continue
            for patron in (PALABRAS, RECUENTO):
                m = patron.search(texto)
                if m:
                    apunta(ruta, n, 3, f"texto a la vista: «{m.group(0)}»")

        # 4. Seguir no depende de acertar.
        for m in re.finditer(r"\b(_choiceAnsweredCorrectly|requiresChoice)\b",
                             codigo):
            apunta(ruta, linea(codigo, m.start()), 4,
                   f"vuelve {m.group(1)}: seguir dependería de acertar")
        for m in re.finditer(r"\bonPressed\s*:", codigo):
            e = expresion(codigo, m.end())
            cabeza = e.split("=>")[0].split("{")[0]
            if re.search(r"(?i)acert|correct|\.respuesta\b", cabeza) and (
                    re.search(r"\?(?![.?])|\bnull\b|&&|\|\|", cabeza)):
                apunta(ruta, linea(codigo, m.start()), 4,
                       "un onPressed depende del acierto")
        for m in re.finditer(
                r"\bbool\s+(?:get\s+)?_?(?:can|puede|pode)\w*[^;{=]*"
                r"(\{|=>)", codigo):
            fin = m.end()
            if m.group(1) == "{":
                fondo = 1
                while fin < len(codigo) and fondo:
                    fondo += {"{": 1, "}": -1}.get(codigo[fin], 0)
                    fin += 1
            else:
                fin = codigo.find(";", fin)
            if re.search(r"(?i)acert|correct", codigo[m.end():fin]):
                apunta(ruta, linea(codigo, m.start()), 4,
                       "poder seguir depende del acierto")

    # 5. Las de cuerpo y las del par, tocables.
    for ruta, patron in BLOQUES_QUE_TOCAN:
        codigo = fontes.get(ruta, ("",))[0]
        b = bloque(codigo, patron)
        if b is None:
            apunta(ruta, 1, 5, "no está el bloque que hay que vigilar")
            continue
        if "TocaECelebra(" not in b[1]:
            apunta(ruta, linea(codigo, b[0]), 5, "no usa TocaECelebra")
        for m in re.finditer(r"\bLaminaPalabra\(", b[1]):
            apunta(ruta, linea(codigo, b[0] + m.start()), 5,
                   "LaminaPalabra suelta: esa imagen no responde")
    codigo = fontes.get(LECCION, ("",))[0]
    if not re.search(r"\bdialogo:\s*d,.{0,600}?\btoca:", codigo, re.S):
        apunta(LECCION, 1, 5,
               "la imagen de las preguntas de Lúa no llega a TocaECelebra")
    codigo = fontes.get(PASO_PAR, ("",))[0]
    if "TocaECelebra(" not in codigo:
        apunta(PASO_PAR, 1, 5, "el par no usa TocaECelebra")
    for m in re.finditer(r"\b(?:_palabra\(\s*p\.[ab]\b|"
                         r"LaminaPalabra\(\s*clave:\s*p\.[ab]\b)", codigo):
        apunta(PASO_PAR, linea(codigo, m.start()), 5,
               "el par pinta su lámina suelta")
    codigo = fontes.get(LECCION, ("",))[0]
    for patron, motivo in (
            (r"!q\.esToca\)\s*return null", "las de cuerpo vuelven a no tocarse"),
    ):
        for m in re.finditer(patron, codigo):
            apunta(LECCION, linea(codigo, m.start()), 5, motivo)
    if not re.search(r"q\.esToca\s*\?\s*q\.opciones\s*:\s*q\.palabras[^;]*"
                     r"OpcionToca\(", codigo):
        apunta(LECCION, 1, 5,
               "las láminas de las de cuerpo no llegan a TocaECelebra")

    # 3 (bis). Los textos de Lúa.
    animos = raiz / ANIMOS
    if not animos.is_file():
        apunta(ANIMOS, 1, 3, "faltan los textos de ánimo")
    else:
        fonte = animos.read_text(encoding="utf-8")
        for clave, lista in json.loads(fonte).items():
            if not isinstance(lista, list):
                continue
            for item in lista:
                for texto in item.values():
                    for patron in (PALABRAS, RECUENTO):
                        m = patron.search(texto)
                        if m:
                            pos = fonte.find(
                                json.dumps(texto, ensure_ascii=False))
                            apunta(ANIMOS, linea(fonte, max(pos, 0)), 3,
                                   f"{clave}: «{m.group(0)}»")
    return fallos


# ------------------------------------------------------------------ autotest

_BOA_PANTALLA = """
import '../toca_e_celebra.dart';
// Un fallo en un comentario, Colors.red y requiresChoice no cuentan.
Widget build(BuildContext context) => Column(children: [
  TocaECelebra(prefixoClave: 'x'),
  FelicitacionAcertos(acertos: acertos),
  IconButton(icon: const Icon(Icons.close_rounded),
      onPressed: () => Navigator.of(context).maybePop()),
  Text(par.misionFallo, style: const TextStyle(color: Color(0xFF047857))),
  TextButton(onPressed: _oida ? _seguinte : null,
      child: const Text('¡Buen intento! Seguinte')),
]);
"""
_BOA_LECCION = _BOA_PANTALLA + """
final o = [for (final k in q.esToca ? q.opciones : q.palabras) OpcionToca(id: k)];
"""
_BOA_LECCION += "PasoLeccion(dialogo: d, toca: unha(d));\n"
_BOA_XOGO = ("class _DialogoLuaXogoState {\n  Widget b() => "
             "TocaECelebra(prefixoClave: 'x');\n}\n")
_BOA_HOXE = _BOA_XOGO.replace("_DialogoLuaXogoState", "_PasoEscalonado")
_BOA_SESION = _BOA_PANTALLA + """
Widget _buildSceneQuestion(step) { return TocaECelebra(prefixoClave: 'x'); }
"""
_BOA_PAR = "Widget b(c) => TocaECelebra(prefixoClave: 'x');\n"
_BOA_ESTIMULACION = ("class _BloqueEscoita {\n  Widget b() => "
                     "TocaECelebra(prefixoClave: 'x');\n}\n")
_BOAS = {
    PEZA: "Widget build(BuildContext c) => const SizedBox();\n",
    ANIMOS: '{"comentario": "nada de fallo", "acerto": '
            '[{"gl": "Cada acerto, unha alegría.", "es": "¡Buen intento!"}]}',
    **{r: _BOA_PANTALLA for r in PANTALLAS},
    LECCION: _BOA_LECCION,
    SESION: _BOA_SESION,
    PASO_PAR: _BOA_PAR,
    ESTIMULACION: _BOA_ESTIMULACION,
    XOGO: _BOA_XOGO,
    HOXE: _BOA_HOXE,
}


def autotest() -> int:
    nova = "lib/features/nova/nova_screen.dart"
    s = SESION
    nova_mala = (
        "Widget build(BuildContext c) => p.esToca\n"
        "    ? InkWell(onTap: () {}) : const SizedBox();\n")
    casos: list[tuple[str, int, dict[str, str]]] = [
        ("pantalla nueva sin la pieza", 1, {nova: nova_mala}),
        ("paso.toca pintado a mano", 1,
         {nova: "Widget build(c) => X(paso.toca);\n"}),
        ("pantalla sin TocaECelebra", 1,
         {s: _BOA_SESION.replace("TocaECelebra(", "Otra(")}),
        ("pantalla sin felicitación", 1,
         {s: _BOA_SESION.replace("FelicitacionAcertos(", "Otra(")}),
        ("Colors.redAccent", 2, {s: _BOA_SESION + "var a = Colors.redAccent;"}),
        ("Colors.orange", 2, {PEZA: "var a = Colors.orange.shade100;"}),
        ("error del tema", 2, {s: _BOA_SESION + "var a = AppTheme.errorInk;"}),
        ("hex de la lista", 2,
         {s: _BOA_SESION + "var a = Color(0xFFFFF4D6);"}),
        ("otro rojo saturado", 2,
         {s: _BOA_SESION + "var a = Color(0xFFD32F2F);"}),
        ("otro naranja saturado", 2,
         {s: _BOA_SESION + "var a = Color(0xFFFF7A00);"}),
        ("aspa que no cierra", 2,
         {s: _BOA_SESION + "var a = Icon(Icons.close_rounded);"}),
        ("icono de cancelar", 2,
         {s: _BOA_SESION + "var a = Icons.cancel_outlined;"}),
        ("palabra fallo", 3, {s: _BOA_SESION + "var a = '¡Has fallado! Fallo';"}),
        ("recuento", 3,
         {s: _BOA_SESION + "var a = '$n de ${l.length} aciertos';"}),
        ("intentos", 3, {s: _BOA_SESION + "var a = 'Quedan intentos';"}),
        ("erro en animos", 3,
         {ANIMOS: '{"animo": [{"gl": "Un erro", "es": "Vaya"}]}'}),
        ("recuento en animos", 3,
         {ANIMOS: '{"final": [{"gl": "Ben", "es": "8 de 10 aciertos"}]}'}),
        ("requiresChoice", 4,
         {s: _BOA_SESION + "if (step.requiresChoice) return false;"}),
        ("_choiceAnsweredCorrectly", 4,
         {s: _BOA_SESION + "bool _choiceAnsweredCorrectly = false;"}),
        ("onPressed mira el acierto", 4,
         {s: _BOA_SESION + "var b = F(onPressed: _acertado ? s : null);"}),
        ("poder seguir mira el acierto", 4,
         {s: _BOA_SESION + "bool get _canAdvance { return _acertado; }"}),
        ("lámina suelta en la de cuerpo", 5,
         {s: _BOA_SESION.replace(
             "return TocaECelebra(prefixoClave: 'x');",
             "return TocaECelebra(a: LaminaPalabra(clave: c));")}),
        ("cuerpo sin tocar en EMPEZAR", 5,
         {LECCION: _BOA_LECCION + "if (!q.esToca) return null;"}),
        ("láminas de cuerpo fuera de las opciones", 5,
         {LECCION: _BOA_PANTALLA}),
        ("par con lámina suelta", 5,
         {PASO_PAR: _BOA_PAR + "var a = _palabra(p.a);"}),
        ("par sin la pieza", 5, {PASO_PAR: "var a = 1;\n"}),
        ("par de estimulación suelto", 5,
         {ESTIMULACION: _BOA_ESTIMULACION.replace(
             "TocaECelebra(prefixoClave: 'x')", "LaminaPalabra(clave: c)")}),
        ("pregunta de Lúa sin tocar en EMPEZAR", 5,
         {LECCION: _BOA_LECCION.replace("toca: unha(d)", "outra: d")}),
        ("pregunta de Lúa sin tocar en el juego de hoy", 5,
         {XOGO: _BOA_XOGO.replace("TocaECelebra(prefixoClave: 'x')",
                                  "LaminaPalabra(clave: c)")}),
        ("pregunta de Lúa sin tocar en el tablero de Hoy", 5,
         {HOXE: _BOA_HOXE.replace("TocaECelebra(prefixoClave: 'x')",
                                  "LaminaPalabra(clave: c)")}),
    ]

    def proba(cambios: dict[str, str]) -> list[str]:
        with tempfile.TemporaryDirectory() as d:
            for ruta, texto in {**_BOAS, **cambios}.items():
                f = Path(d) / ruta
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(texto, encoding="utf-8")
            return revisar(Path(d))

    mal = 0
    boa = proba({})
    if boa:
        print("FAIL autotest: el ejemplo bueno no pasa:", *boa, sep="\n  ")
        mal += 1
    for nome, regra, cambios in casos:
        r = proba(cambios)
        if not any(f": regla {regra}:" in x for x in r):
            print(f"FAIL autotest: «{nome}» no salta por la regla {regra}: {r}")
            mal += 1
    if mal:
        return 1
    print(f"OK autotest: el ejemplo bueno pasa y {len(casos)} malos saltan, "
          "en las cinco reglas.")
    return 0


def main(argv: list[str]) -> int:
    if "--autotest" in argv:
        return autotest()
    raiz = Path(argv[argv.index("--raiz") + 1]) if "--raiz" in argv else ROOT
    fallos = revisar(raiz)
    if fallos:
        print("FAIL: la celebración de los aciertos (O-20261224-1):",
              file=sys.stderr)
        for f in fallos:
            print(f"  {f}", file=sys.stderr)
        return 1
    print("OK: toda pregunta de tocar celebra con la pieza común, sin rojo, "
          "sin recuento y sin bloquear el seguir.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
