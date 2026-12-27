#!/usr/bin/env python3
"""Shared definition of the offline voice corpus.

Every locution the app can play is derived from the content JSON, never listed
by hand. The identifier of a recording is a hash of the text itself, so editing
a sentence necessarily changes the identifier: the old recording stops being
referenced, the new one does not exist yet, and check_voice_coverage.py says so.
That is what makes it impossible to ship a screen that shows one sentence and
plays another.

The hash is the same FNV-1a used by the earlier pipeline in the house, so an id computed
here, in Dart (lib/core/audio/voice_id.dart) or in JavaScript is identical.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Iterator, NamedTuple

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "assets" / "content"
VOICE_DIR = ROOT / "assets" / "voice"
# Los significados gl/es de las palabras inglesas del curso (dos toques en la
# pastilla). Van en un paquete de recursos de Play aparte, `voice_pack`, para
# que no carguen el módulo base: ver android/voice_pack/.
PACK_DIR = ROOT / "assets" / "voice_pack"
# F-20261217-3: el gallego y el castellano van enteros al paquete de recursos
# de instalación. Con ellos en el módulo base, el AAB pasaba de los 500 MB que
# Play deja descargar al módulo base. La misma regla está en voiceAssetPath de
# lib/core/audio/voice_id.dart.
PACK_LANGS = ("gl", "es")
CORPUS_JSON = ROOT / "voice-corpus.json"

# Las dos lenguas en las que se LEE la app. Toda la prosa bilingüe va en estas.
LANGS = ("gl", "es")

# El inglés no es lengua de interfaz: no hay ni una pantalla en inglés. Entra en
# el corpus como CONTENIDO que se escucha —el léxico, las órdenes TPR y las
# frases de assets/content/calendario/— para que la persona adulta pueda oír la
# pronunciación antes de decirla. Por eso se recoge aparte y no con _localized.
VOICE_LANGS = ("gl", "es", "en")
ALL_LANGS = VOICE_LANGS

# Reading pace passed to the synthesiser, matching Valeria's generate-voice-assets.py
# (`tutor` 1.0, `child` 1.05, `slow` 1.6). There is no `clinical` style because
# nothing here has a health purpose.
LENGTH_SCALE = {"tutor": 1.0, "child": 1.05, "slow": 1.6}

_WHITESPACE = re.compile(r"\s+")

# Pulse markers and syllable splits belong to what the teacher READS, not to
# what the voice SAYS: "* On-das * que veñen" is chanted as "Ondas que veñen".
# The identifier still hashes the displayed text, so changing a marker changes
# the recording — the displayed and the spoken text can never drift apart.
_PULSE_MARKER = re.compile(r"[*]")
_SYLLABLE_SPLIT = re.compile(r"(?<=[^\W\d_])-(?=[^\W\d_])")

# El inglés que vive DENTRO de una frase gallega o castellana va entre comillas
# inglesas: «Di “roll” e solta o tubo». Es la única marca que dice qué trozo
# se lee con la voz inglesa. Sin ella, Celtia o Sharvard leían «roll» con
# fonética gallega o castellana, que es enseñar mal la palabra que la persona
# adulta tiene que repetir.
_ENGLISH_SPAN = re.compile(r"“([^”]*)”")


def speech_text(text: str, lang: str = "gl") -> str:
    """The text as the voice should say it, without the teacher's notation.

    In gl and es a hyphen between letters is a syllable split («On-das») and
    the voice says the word whole. In English it separates words
    («Tail-wagging», «Peek-a-boo»): joining them made the voice say
    «Tailwagging», so there it becomes a space.
    """
    without_markers = _PULSE_MARKER.sub(" ", text)
    joined = _SYLLABLE_SPLIT.sub(" " if lang == "en" else "", without_markers)
    return normalize(joined)


def speech_segments(text: str, lang: str) -> list[list[str]] | None:
    """The pieces of a gl/es locution and the voice that reads each one.

    `None` when the whole text is read by the voice of `lang`, which is almost
    always. Otherwise a list of `[lang, speech]`, in order: the English between
    “…” goes to the English voice and the rest stays with gl or es. A piece
    without a single letter («. », «: ») is dropped: there is nothing to say.
    """
    if lang == "en" or "“" not in text:
        return None
    pieces: list[list[str]] = []
    cursor = 0
    for match in _ENGLISH_SPAN.finditer(text):
        before, english = text[cursor:match.start()], match.group(1)
        if re.search(r"[^\W\d_]", before):
            pieces.append([lang, speech_text(before, lang)])
        if re.search(r"[^\W\d_]", english):
            pieces.append(["en", speech_text(english, "en")])
        cursor = match.end()
    rest = text[cursor:]
    if re.search(r"[^\W\d_]", rest):
        pieces.append([lang, speech_text(rest, lang)])
    return pieces if any(p[0] == "en" for p in pieces) else None


class Locution(NamedTuple):
    id: str
    lang: str
    style: str
    text: str
    speech: str
    source: str
    # Solo cuando una frase gl/es lleva inglés entre “…”: los trozos y la voz
    # de cada uno. `None` en todas las demás.
    segments: list[list[str]] | None = None
    # En el paquete de recursos `voice_pack` y no en el módulo base.
    pack: bool = False

    @property
    def filename(self) -> str:
        return f"{self.id}.m4a"

    @property
    def directory(self) -> Path:
        return PACK_DIR if self.pack else VOICE_DIR

    @property
    def asset_path(self) -> str:
        carpeta = "voice_pack" if self.pack else "voice"
        return f"assets/{carpeta}/{self.filename}"


def normalize(text: str) -> str:
    """Collapses the whitespace that does not change how a sentence is read."""
    return _WHITESPACE.sub(" ", text).strip()


def fnv1a32(value: str) -> str:
    """FNV-1a, 32 bits, over UTF-16 code units (matches the Dart and JS ports)."""
    code_units = value.encode("utf-16-le")
    hash_ = 0x811C9DC5
    for i in range(0, len(code_units), 2):
        unit = code_units[i] | (code_units[i + 1] << 8)
        hash_ ^= unit
        hash_ = (hash_ * 0x01000193) & 0xFFFFFFFF
    return f"{hash_:08x}"


def utf16_length(value: str) -> int:
    """Length in UTF-16 code units, which is what Dart and JS call `.length`."""
    return len(value.encode("utf-16-le")) // 2


def voice_id(style: str, text: str, lang: str) -> str:
    normalized = normalize(text)
    return f"{lang}_{style}_{fnv1a32(normalized)}_{utf16_length(normalized)}"


def _localized(node: object) -> dict[str, str]:
    if isinstance(node, dict):
        return {lang: str(node.get(lang, "")) for lang in LANGS}
    return {lang: "" for lang in LANGS}


def _one(text: str, lang: str, style: str, source: str,
         seen: dict[str, Locution], pack: bool = False) -> None:
    """Una locución suelta en una lengua concreta. La usa el inglés."""
    value = normalize(text)
    if not value:
        return
    entry = Locution(
        id=voice_id(style, value, lang),
        lang=lang,
        style=style,
        text=value,
        speech=speech_text(value.replace("“", "").replace("”", ""), lang),
        source=source,
        segments=speech_segments(value, lang),
        pack=pack or lang in PACK_LANGS,
    )
    # Si el mismo texto ya está en el módulo base, se queda allí: la app busca
    # primero en el paquete y luego en la base.
    seen.setdefault(entry.id, entry)


def _add(text: dict[str, str], style: str, source: str, seen: dict[str, Locution]) -> None:
    for lang in LANGS:
        _one(text.get(lang, ""), lang, style, source, seen)


def estilo_ingles(text: str, para_neno: bool = False) -> str:
    """Una palabra suelta se imita (`slow`), una frase se lee (`tutor` o `child`).

    Para frases inglesas dirigidas al niño (`para_neno=True`, como en Valeria):
    si tiene espacios (frase), `child` (1.05); si es una palabra suelta, `slow` (1.6).
    La MISMA regla está en `estiloIngles` de lib/core/audio/voice_id.dart. Si
    las dos dejaran de coincidir, la app pediría una grabación con otro
    identificador y el botón desaparecería sin que nadie supiera por qué.
    """
    if " " in normalize(text):
        return "child" if para_neno else "tutor"
    return "slow"


# Los de `numerosEn` en lib/features/aprender/xogos/vista_xogo.dart.
NUMEROS_XOGO = ["one", "two", "three", "four", "five", "six",
                "seven", "eight", "nine", "ten", "eleven", "twelve"]


def _one_neno(text: str, source: str, seen: dict[str, Locution]) -> None:
    """Frase o palabra inglesa para el niño (P9.1, stepLines de Valeria):
    - palabra suelta -> `slow` (1.6), como hoy;
    - frase -> `child` (1.05) Y la MISMA frase entera en `slow` (1.6).
    """
    value = normalize(text)
    if not value:
        return
    estilo = estilo_ingles(value, para_neno=True)
    _one(value, "en", estilo, source, seen)
    if estilo == "child":
        _one(value, "en", "slow", f"{source}/slow", seen)


def collect_locutions(content_dir: Path = CONTENT_DIR) -> list[Locution]:
    """Every locution the app can play, read from the content JSON.

    Nothing is invented here: if a screen starts playing something new, it gets
    added to this function first and the coverage gate reports the missing
    recording until it is synthesised.

    The corpus used to cover only the pulse chant and the vocabulary words —
    twelve recordings — so almost every card in the app had no speaker button.
    It now covers every piece of PROSE the adult reads on a card, in both
    languages, which is what a neural Galician voice is actually for: a teacher
    who did not grow up speaking Galician can hear the model pronunciation
    before saying it to the class.

    What is deliberately left out: titles, subtitles, headings and lists of
    materials. They are labels, not sentences, and a synthesised voice reading
    "Grande / Pequeno, Moito / Pouco" out of context is noise. Vocabulary words
    are the exception, and they get the slow pace because they exist to be
    imitated.
    """
    seen: dict[str, Locution] = {}

    # Las canciones con pulso, sueltas desde M4.3: la letra recitada a pulso
    # (una voz neuronal no canta; el pulso se trabaja así con 0-3) y la
    # consigna de la docente.
    cancions = content_dir / "cancions" / "cancions_con_pulso.json"
    if cancions.exists():
        for cancion in json.loads(cancions.read_text(encoding="utf-8"))["cancions"]:
            cid = cancion.get("id", "?")
            if cancion.get("letraConPulsos"):
                _add(_localized(cancion["letraConPulsos"]), "tutor", cid, seen)
            if cancion.get("consignaDocente"):
                _add(_localized(cancion["consignaDocente"]), "tutor",
                     f"{cid}/consigna", seen)

    # Academy. Las cápsulas las lee una familia en casa, muchas veces con las
    # manos ocupadas; que se puedan escuchar no es un adorno.
    for path in sorted((content_dir / "capsulas").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        cap_id = data.get("id", path.stem)

        # `luaDice` es la idea para hoy del cierre, en gl/es: prosa que la
        # familia lee, y si se pudiera leer pero no escuchar sería la única
        # tarjeta del lector sin altavoz. Lo que dice Lúa, `luaEn`, va aparte
        # y en inglés (P4: Lúa solo habla inglés).
        for campo in ("ideaClave", "porQueImporta", "queHacerEnCasa",
                      "ejemploCotidiano", "luaDice"):
            if data.get(campo):
                _add(_localized(data[campo]), "tutor", f"{cap_id}/{campo}", seen)
        if data.get("luaEn"):
            texto = str(data["luaEn"])
            _one(texto, "en", estilo_ingles(texto), f"{cap_id}/luaEn", seen)

        for afirmacion in data.get("afirmaciones") or []:
            if not isinstance(afirmacion, dict):
                continue
            aid = afirmacion.get("id", "?")
            for campo in ("enunciado", "explicacion"):
                if afirmacion.get(campo):
                    _add(_localized(afirmacion[campo]), "tutor",
                         f"{cap_id}/afirmaciones/{aid}/{campo}", seen)

    # ── El inglés del Calendario Escola·Fogar ──────────────────────────────
    # Es la razón de ser de la voz inglesa: una maestra de una escuela infantil
    # de Vigo no tiene por qué pronunciar «Crunch leaves», y aquí lo oye antes
    # de llevarlo a la asamblea. Solo entra lo que una pantalla puede
    # reproducir: las órdenes y la frase del mes, y la frase de cada tramo en
    # la guía de la familia. Nada que no se pueda pulsar viaja en el APK.
    #
    # El léxico de seis palabras por mes que vivía aquí se retiró: el inglés
    # del curso son cinco palabras NUEVAS cada día, y viven en assets/content/tpr/
    # (ver más abajo). Las sesenta de antes siguen todas, cada una en su mes.
    meses_json = content_dir / "calendario" / "meses.json"
    if meses_json.exists():
        data = json.loads(meses_json.read_text(encoding="utf-8"))
        for mes in data.get("meses") or []:
            orden = mes.get("orden", "?")
            ingles = mes.get("ingles") or {}
            for comando in ingles.get("tpr") or []:
                _one(str(comando), "en", "tutor",
                     f"calendario/mes/{orden}/ingles/tpr", seen)
            if ingles.get("frase"):
                _one(str(ingles["frase"]), "en", "tutor",
                     f"calendario/mes/{orden}/ingles/frase", seen)

    # ── Las cinco palabras diarias ──────────────────────────────────────────
    # Diez meses, cuatro semanas, veinte palabras: las 800 del curso. Cada una
    # se pinta como pastilla con altavoz en «Hoxe na aula», en el calendario y
    # en la casa, así que cada una tiene que estar grabada. El estilo lo decide
    # `estilo_ingles`, igual que en la pantalla: la palabra suelta despacio,
    # porque existe para imitarse; la frase a ritmo de tutor.
    #
    # El gesto (`tprAction`) NO entra: es una acotación de lo que se hace con
    # el cuerpo, como los materiales, y no lleva altavoz.
    #
    # Son cinco cursos, uno por directorio (`curso_0_2` … `curso_5_6`): 4.000
    # palabras. El glob mira DENTRO de cada curso; el de antes miraba la raíz
    # de `tpr/`, que ahora solo tiene el modelo, y se habría quedado sin nada.
    tpr_dir = content_dir / "tpr"
    if tpr_dir.exists():
        for path in sorted(tpr_dir.glob("curso_*/tpr.*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            tid = data.get("id", path.stem)
            for semana in data.get("semanas") or []:
                if not isinstance(semana, dict):
                    continue
                numero = semana.get("semana", "?")
                for palabra in semana.get("palabras") or []:
                    if isinstance(palabra, dict) and palabra.get("en"):
                        texto = str(palabra["en"])
                        _one(texto, "en", estilo_ingles(texto),
                             f"{tid}/s{numero}/{palabra.get('id', '?')}", seen)
                        # Dos toques en la pastilla: el significado, para la
                        # familia o la docente que no sabe la palabra.
                        for lang in ("gl", "es"):
                            if palabra.get(lang):
                                _one(str(palabra[lang]), lang, "tutor",
                                     f"{tid}/s{numero}/{palabra.get('id', '?')}"
                                     "/significado", seen, pack=True)

    # ── Los 50 meses del trayecto, de 0-2 a 5-6 años ──────────────────────
    # Cada tarjeta del calendario (aula y casa) enseña la frase inglesa de SU
    # mes y de SU curso, con altavoz. Solo la frase: las órdenes de este
    # fichero no se pintan con altavoz en ninguna pantalla.
    curriculo_json = content_dir / "calendario" / "curriculo_50_meses.json"
    if curriculo_json.exists():
        for mes in json.loads(curriculo_json.read_text(encoding="utf-8")):
            if not isinstance(mes, dict):
                continue
            ingles = mes.get("ingles") or {}
            if ingles.get("frase"):
                texto = str(ingles["frase"])
                _one(texto, "en", estilo_ingles(texto),
                     f"calendario/traxecto/{mes.get('cursoId', '?')}/"
                     f"{mes.get('mesNumero', '?')}/frase", seen)

    atencion_json = content_dir / "calendario" / "atencion.json"
    if atencion_json.exists():
        data = json.loads(atencion_json.read_text(encoding="utf-8"))
        for tramo in data.get("tramos") or []:
            if tramo.get("fraseIngles"):
                _one(str(tramo["fraseIngles"]), "en", "tutor",
                     f"calendario/tramo/{tramo.get('id', '?')}/fraseIngles",
                     seen)

    # La asamblea matinal de segundo ciclo. Nació MUDA: la docente leía la
    # consigna y el inglés de las órdenes TPR sin poder oír cómo suena, que es
    # justo lo que la voz neuronal existe para resolver. Este directorio no lo
    # miraba nadie, así que el gate de cobertura daba OK sin cubrirlo.
    asambleas = content_dir / "asambleas_segundo_ciclo"
    if asambleas.exists():
        for path in sorted(asambleas.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            aid = data.get("id", path.stem)

            for fase in data.get("fases") or []:
                if not isinstance(fase, dict):
                    continue
                orden = fase.get("orden", "?")
                # Lo que la docente dice en voz alta, en las dos lenguas.
                if fase.get("consignaDocente"):
                    _add(_localized(fase["consignaDocente"]), "tutor",
                         f"{aid}/fase/{orden}/consigna", seen)
                # La señal en inglés que abre la fase.
                if fase.get("cueAcustica"):
                    texto = str(fase["cueAcustica"])
                    _one(texto, "en", estilo_ingles(texto),
                         f"{aid}/fase/{orden}/cue", seen)
                for comando in fase.get("comandosL3") or []:
                    if not isinstance(comando, dict):
                        continue
                    cid = comando.get("id", "?")
                    # La orden en inglés: esto es el corazón del TPR y es lo
                    # que nadie tiene por qué saber pronunciar de oído.
                    if comando.get("textoIngles"):
                        texto = str(comando["textoIngles"])
                        _one(texto, "en", estilo_ingles(texto),
                             f"{aid}/fase/{orden}/cmd/{cid}/ingles", seen)
                    for campo in ("accionFisica", "modeladoDocente"):
                        if comando.get(campo):
                            _add(_localized(comando[campo]), "tutor",
                                 f"{aid}/fase/{orden}/cmd/{cid}/{campo}", seen)

            # La micro-rutina de casa la lee la familia, muchas veces con las
            # manos ocupadas, igual que las cápsulas.
            micro = data.get("microRutinaHogar") or {}
            for campo in ("objetivoAutonomia", "escenaCotidiana"):
                if micro.get(campo):
                    _add(_localized(micro[campo]), "tutor",
                         f"{aid}/microRutina/{campo}", seen)
            for i, pauta in enumerate(micro.get("pautasRecast") or []):
                if not isinstance(pauta, dict):
                    continue
                for campo in ("modeladoIndirecto", "consejoEvitar"):
                    if pauta.get(campo):
                        _add(_localized(pauta[campo]), "tutor",
                             f"{aid}/microRutina/pauta/{i}/{campo}", seen)

    # La microcápsula matinal del PRIMER ciclo. Nació muda por el mismo motivo
    # exacto que la de segundo: el directorio es nuevo y esta función no lo
    # miraba, así que el gate de cobertura habría dado OK sobre veinte ficheros
    # sin una sola grabación. Es la segunda vez que pasa; por eso queda escrito.
    primeiro = content_dir / "asambleas_primeiro_ciclo"
    if primeiro.exists():
        for path in sorted(primeiro.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            aid = data.get("id", path.stem)

            for fase in data.get("fases") or []:
                if not isinstance(fase, dict):
                    continue
                orden = fase.get("orden", "?")
                if fase.get("consignaDocente"):
                    _add(_localized(fase["consignaDocente"]), "tutor",
                         f"{aid}/fase/{orden}/consigna", seen)
                # La canción del mes es el título de una canción inglesa, y es
                # justo lo que una educadora que no la conoce necesita oír.
                if fase.get("cueAcustica"):
                    texto = str(fase["cueAcustica"])
                    _one(texto, "en", estilo_ingles(texto),
                         f"{aid}/fase/{orden}/cue", seen)
                for comando in fase.get("comandosL3") or []:
                    if not isinstance(comando, dict):
                        continue
                    cid = comando.get("id", "?")
                    if comando.get("textoIngles"):
                        texto = str(comando["textoIngles"])
                        _one(texto, "en", estilo_ingles(texto),
                             f"{aid}/fase/{orden}/cmd/{cid}/ingles", seen)
                    for campo in ("accionFisica", "modeladoDocente"):
                        if comando.get(campo):
                            _add(_localized(comando[campo]), "tutor",
                                 f"{aid}/fase/{orden}/cmd/{cid}/{campo}", seen)

    # O-20261226-3: lo que la persona adulta le dice al niño en cada actividad
    # (botón de escuchar en «Aprender xogando»), en las tres lenguas. El
    # inglés solo se oye con la actividad puesta en inglés.
    for path in sorted((content_dir / "actividades").glob("actividades_*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for act in data.get("actividades") or []:
            guion = act.get("guion_adulto")
            if not isinstance(guion, dict):
                continue
            ref = f"actividades/{act.get('id', '?')}/guion_adulto"
            _add(_localized(guion), "tutor", ref, seen)
            if guion.get("en"):
                texto = str(guion["en"])
                _one(texto, "en", estilo_ingles(texto), ref, seen)
            # O-20261227-1: en el juego suenan la frase de cada pantalla y los
            # números de contar. El nombre de los demás dibujos ya está grabado:
            # lo comprueba tools/gen_xogos.py.
            for i, paso in enumerate(act.get("xogo") or [], 1):
                ref = f"actividades/{act.get('id', '?')}/xogo/{i}"
                voces = [paso["frase"]["en"]]
                voces += NUMEROS_XOGO[:paso.get("numero") or 0]
                # Los dibujos hechos para los juegos no salen en ninguna lección.
                voces += [l["en"] for l in (paso.get("laminas") or []) + (paso.get("cestos") or [])
                          if l["clave"].startswith("pal_xogo_")]
                for texto in voces:
                    _one(texto, "en", estilo_ingles(texto, para_neno=True), ref, seen)
                # O-20261227-5: el segundo toque dice lo que significa la frase o
                # el dibujo, en la lengua de la app.
                for x in [paso["frase"], *(paso.get("laminas") or []),
                          *(paso.get("cestos") or [])]:
                    _add({"gl": x["gl"], "es": x["es"]}, "tutor",
                         f"{ref}/significado", seen)

    # La formación previa: lo que docente y familia leen ANTES de usar la app.
    # Es prosa de adulto, igual que las cápsulas, y se lee muchas veces con las
    # manos ocupadas.
    formacion = content_dir / "formacion"
    if formacion.exists():
        for path in sorted(formacion.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            gid = data.get("id", path.stem)
            for i, paso in enumerate(data.get("pasos") or []):
                if not isinstance(paso, dict):
                    continue
                for campo in ("corpo", "clave"):
                    if paso.get(campo):
                        _add(_localized(paso[campo]), "tutor",
                             f"{gid}/paso/{i}/{campo}", seen)

    # La progresión diaria: el foco y la consigna de cada uno de los 20 días
    # de cada tramo. Es lo que la docente lee en la fase núcleo en vez de la
    # consigna del mes, así que necesita voz igual que ella.
    progresion = content_dir / "progresion"
    if progresion.exists():
        for path in sorted(progresion.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            pid = data.get("id", path.stem)
            for dia in data.get("dias") or []:
                if not isinstance(dia, dict):
                    continue
                ref = f"{pid}/s{dia.get('semana', '?')}/d{dia.get('dia', '?')}"
                for campo in ("foco", "consigna"):
                    if dia.get(campo):
                        _add(_localized(dia[campo]), "tutor",
                             f"{ref}/{campo}", seen)

    # El inglés de los módulos nuevos. Nacieron MUDOS —es la tercera vez que
    # pasa lo mismo: contenido nuevo en un directorio que esta función no
    # miraba— y el efecto se ve en la pantalla: «Comprensión Auditiva» sin una
    # sola grabación, el entrenador de vocabulario enseñando «water» sin poder
    # decirlo, y la tarjeta de la lámina con su acción TPR en inglés y nadie
    # que la pronuncie.
    ingles = content_dir / "english"
    if ingles.exists():
        corpus_json = ingles / "english_corpus.json"
        if corpus_json.exists():
            data = json.loads(corpus_json.read_text(encoding="utf-8"))
            for palabra in data.get("words") or []:
                if not isinstance(palabra, dict):
                    continue
                wid = palabra.get("id", "?")
                for campo in ("word", "naturalPhrase"):
                    valor = palabra.get(campo)
                    # Diez frases llegan como {en, translation}: con str()
                    # se grababa el diccionario entero, llaves incluidas.
                    if isinstance(valor, dict):
                        valor = valor.get("en")
                    if valor:
                        texto = str(valor)
                        _one(texto, "en", estilo_ingles(texto),
                             f"english/word/{wid}/{campo}", seen)
                tpr = palabra.get("tprAction")
                if isinstance(tpr, dict) and tpr.get("en"):
                    texto = str(tpr["en"])
                    _one(texto, "en", estilo_ingles(texto),
                         f"english/word/{wid}/tpr", seen)
                for colocacion in palabra.get("collocations") or []:
                    texto = str(colocacion)
                    _one(texto, "en", estilo_ingles(texto),
                         f"english/word/{wid}/colocacion", seen)
            for escena in data.get("scenarios") or []:
                if not isinstance(escena, dict):
                    continue
                sid = escena.get("id", "?")
                for i, turno in enumerate(escena.get("turns") or []):
                    if isinstance(turno, dict) and turno.get("en"):
                        texto = str(turno["en"])
                        _one(texto, "en", estilo_ingles(texto),
                             f"english/scenario/{sid}/turn/{i}", seen)

        colocaciones_json = ingles / "collocations_grammar.json"
        if colocaciones_json.exists():
            data = json.loads(colocaciones_json.read_text(encoding="utf-8"))
            for col in data.get("collocations") or []:
                if not isinstance(col, dict):
                    continue
                cid = col.get("id", "?")
                for campo in ("fullCollocation", "naturalContext"):
                    if col.get(campo):
                        texto = str(col[campo])
                        _one(texto, "en", estilo_ingles(texto),
                             f"english/colocacion/{cid}/{campo}", seen)
            for escena in data.get("scenarios") or []:
                if not isinstance(escena, dict):
                    continue
                sid = escena.get("id", "?")
                for i, turno in enumerate(escena.get("turns") or []):
                    if isinstance(turno, dict) and turno.get("en"):
                        texto = str(turno["en"])
                        _one(texto, "en", estilo_ingles(texto),
                             f"english/colocacion/{sid}/turn/{i}", seen)

        fonemas_json = ingles / "phonics_taxonomy.json"
        if fonemas_json.exists():
            data = json.loads(fonemas_json.read_text(encoding="utf-8"))
            for fonema in data.get("phonemes") or []:
                if not isinstance(fonema, dict):
                    continue
                ej = fonema.get("exampleWord")
                if isinstance(ej, dict) and ej.get("en"):
                    texto = str(ej["en"])
                    _one(texto, "en", estilo_ingles(texto),
                         f"english/fonema/{fonema.get('id', '?')}/exemplo", seen)
            for palabra in data.get("decodableWords") or []:
                if isinstance(palabra, dict) and palabra.get("word"):
                    texto = str(palabra["word"])
                    _one(texto, "en", estilo_ingles(texto),
                         f"english/decodable/{palabra.get('id', '?')}", seen)

    # La palabra inglesa de cada lámina y su acción TPR: es lo que la persona
    # adulta dice mientras enseña la tarjeta.
    laminas_json = content_dir / "laminas" / "banco200_laminas.json"
    if laminas_json.exists():
        for lam in json.loads(laminas_json.read_text(encoding="utf-8")):
            if not isinstance(lam, dict):
                continue
            lid = lam.get("id", "?")
            if lam.get("en"):
                texto = str(lam["en"])
                _one(texto, "en", estilo_ingles(texto),
                     f"lamina/{lid}/en", seen)
            tpr = lam.get("tprAccion")
            if isinstance(tpr, dict) and tpr.get("en"):
                texto = str(tpr["en"])
                _one(texto, "en", estilo_ingles(texto),
                     f"lamina/{lid}/tpr", seen)

    # El reto TPR oral de cada cuento del banco.
    cuentos = content_dir / "cuentos"
    if cuentos.exists():
        for path in sorted(cuentos.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, list):
                continue
            for cuento in data:
                if not isinstance(cuento, dict):
                    continue
                tpr = cuento.get("tprOral")
                if isinstance(tpr, dict) and tpr.get("fraseEn"):
                    texto = str(tpr["fraseEn"])
                    _one(texto, "en", estilo_ingles(texto),
                         f"conto/{cuento.get('id', '?')}/tpr", seen)

    # LAS 4.000 SUENAN ENTERAS: la palabra y su frase.
    #
    # Esto lo ordenó Frank: «deben sonar todas porque deben integrarse dentro
    # de la aplicación… necesitamos todas las palabras con frases completas».
    # Después acotó cuáles: «solo deja las 4.000 palabras que usan de forma
    # habitual». Así que suenan las 3.995 del fichero, que son las cuatro
    # primeras bandas de frecuencia menos las doce que mandó quitar.
    #
    # Dos grabaciones por palabra, y las dos hacen falta:
    #
    #   · la PALABRA sola, en estilo `slow`, que es el que existe para imitar
    #     —una palabra suelta dicha a ritmo de frase no se puede repetir—;
    #   · la FRASE entera, en estilo `tutor`, que es comprensión auditiva:
    #     oírla entera, entenderla y poder decirla.
    #
    # El identificador sale del texto EXACTO, así que «Bird» —como aparece en
    # la asamblea— y «bird» —como aparece en la lista— son dos grabaciones
    # distintas, y las dos se graban. No hay lista a mano de nada: lo que está
    # en el fichero del corpus, suena.
    corpus_cefr = content_dir / "corpus" / "ingles_4000_uso_habitual.json"
    if corpus_cefr.exists():
        for palabra in json.loads(corpus_cefr.read_text(encoding="utf-8")):
            if not isinstance(palabra, dict):
                continue
            ref = f"corpus/{palabra.get('id_global', '?')}"
            lema = normalize(str(palabra.get("lemma", "")))
            if lema:
                _one(lema, "en", "slow", f"{ref}/lemma", seen)
            frase = normalize(str(palabra.get("frase", "")))
            if frase:
                _one(frase, "en", "tutor", f"{ref}/frase", seen)

    # «Aprender a Ler». Las palabras de la mesa de letras, los cubos CVC y los
    # pares mínimos: cada una lleva un altavoz en la pantalla, así que cada una
    # tiene que estar grabada. Nacieron MUDAS —es la cuarta vez que pasa lo
    # mismo: contenido nuevo en un sitio que esta función no miraba— y además
    # estaban escritas dentro del widget, donde ni este corpus ni ningún gate
    # de contenido podían verlas.
    #
    # Solo la PALABRA, en estilo `slow`, que es el que existe para imitar. Los
    # materiales, los fonemas y las consignas NO entran: son etiquetas y prosa
    # sin altavoz, y una grabación que ninguna pantalla puede reproducir es
    # peso en el APK. La regla de esta función: lo que no se puede pulsar, no
    # viaja.
    lectura_json = content_dir / "lectura" / "aprender_a_ler.json"
    if lectura_json.exists():
        data = json.loads(lectura_json.read_text(encoding="utf-8"))

        for categoria in data.get("categoriasAlphabot") or []:
            if not isinstance(categoria, dict):
                continue
            cid = categoria.get("id", "?")
            for palabra in categoria.get("palabras") or []:
                if not isinstance(palabra, dict):
                    continue
                if palabra.get("palabra"):
                    _add(_localized(palabra["palabra"]), "slow",
                         f"lectura/alphabot/{cid}/{palabra.get('id', '?')}", seen)

        for cubo in data.get("cubosCvc") or []:
            if not isinstance(cubo, dict):
                continue
            ref = f"lectura/cvc/{cubo.get('id', '?')}"
            # `palabraEn` cuando la palabra es inglesa; `palabra` cuando es una
            # sílaba transparente de galego y castellano. Nunca las dos.
            if cubo.get("palabraEn"):
                _one(str(cubo["palabraEn"]), "en", "slow", ref, seen)
            elif cubo.get("palabra"):
                _add(_localized(cubo["palabra"]), "slow", ref, seen)

        for par in data.get("paresMinimos") or []:
            if not isinstance(par, dict):
                continue
            ref = f"lectura/par/{par.get('id', '?')}"
            for campo in ("palabra1En", "palabra2En"):
                if par.get(campo):
                    _one(str(par[campo]), "en", "slow", f"{ref}/{campo}", seen)

    # STEAM · ciencia con las manos. Nació MUDO —la quinta vez: contenido nuevo
    # en un directorio que esta función no miraba— y con las rutas de audio
    # escritas a mano en el JSON, prestadas de otras palabras del corpus.
    #
    # Entra exactamente lo que la sesión pinta con altavoz, en las dos
    # versiones (aula y casa): el aviso de seguridad, cómo se organizan, los
    # siete textos del ciclo, lo que conviene observar y las órdenes en inglés.
    # No entran el título, el fenómeno, los papeles, los materiales ni el gesto
    # de cada orden: se leen, pero no se pulsan.
    steam_json = content_dir / "steam" / "unidades_steam.json"
    if steam_json.exists():
        for unidad in json.loads(steam_json.read_text(encoding="utf-8")):
            if not isinstance(unidad, dict):
                continue
            uid = unidad.get("id", "?")
            aviso = (unidad.get("seguridad") or {}).get("aviso")
            if aviso:
                _add(_localized(aviso), "tutor", f"steam/{uid}/seguridad", seen)
            for i, obs in enumerate(unidad.get("queObservar") or []):
                _add(_localized(obs), "tutor", f"steam/{uid}/observar/{i}", seen)
            for orden in unidad.get("ordenesIngles") or []:
                if isinstance(orden, dict) and orden.get("en"):
                    texto = str(orden["en"])
                    _one(texto, "en", estilo_ingles(texto),
                         f"steam/{uid}/orden", seen)
            for audiencia in ("aula", "hogar"):
                variante = unidad.get(audiencia) or {}
                if variante.get("agrupamiento"):
                    _add(_localized(variante["agrupamiento"]), "tutor",
                         f"steam/{uid}/{audiencia}/agrupamiento", seen)
                ciclo = variante.get("ciclo") or {}
                for paso, campos in (
                    ("observa", ("planteamiento", "preguntaIndagacion")),
                    ("experimenta", ("consignaAdulto", "pistaN1", "pistaN2")),
                    ("construye", ("retoTangible", "sintesisCierre")),
                ):
                    bloque = ciclo.get(paso) or {}
                    for campo in campos:
                        if bloque.get(campo):
                            _add(_localized(bloque[campo]), "tutor",
                                 f"steam/{uid}/{audiencia}/{paso}/{campo}",
                                 seen)

    # El microcuento de cada unidad (M5): lo que dice la adulta en inglés en
    # cada lámina —la tríada, el guion de recast y la pregunta de casa— lleva
    # su botón de voz en el visor. La frase de Lúa sale del registro, abajo. Lo
    # que dice la criatura (`di`) se lee, no suena.
    for unidade_json in sorted((content_dir / "unidades_mes").glob("curso_*/unidade.*.json")):
        unidade = json.loads(unidade_json.read_text(encoding="utf-8"))
        microcuento = unidade.get("microcuento")
        if not isinstance(microcuento, dict):
            continue
        mid = microcuento.get("id", unidade_json.stem)
        for n, lamina in enumerate(microcuento.get("laminas") or [], start=1):
            triada = lamina.get("triada") or {}
            recast = lamina.get("recast") or {}
            textos = [(f"triada.{k}", (triada.get(k) or {}).get("en", ""))
                      for k in ("sinalar", "imitar", "achegar")]
            textos += [(f"recast.{k}", (recast.get(k) or {}).get("en", ""))
                       for k in ("silencio", "sinala", "linguaCasa",
                                 "unhaPalabra", "formaTorcida")]
            textos.append(("casa", (lamina.get("casa") or {}).get("en", "")))
            for campo, texto in textos:
                _one(str(texto), "en", estilo_ingles(str(texto)),
                     f"{mid}/{n}/{campo}", seen)

    # El registro de frases (M3.2): las unidades del mes citan estas frases por
    # id, así que todas tienen que sonar. Casi todas son el mismo texto que su
    # fuente y comparten grabación con ella; las propias —fórmulas y
    # estructuras que no estaban en ningún sitio— nacen aquí. La acción no
    # entra: se lee, no se pulsa.
    frases_json = content_dir / "registro" / "frases.json"
    if frases_json.exists():
        for frase in json.loads(frases_json.read_text(encoding="utf-8"))["frases"]:
            texto = str(frase.get("en", ""))
            _one(texto, "en", estilo_ingles(texto),
                 f"registro/{frase.get('id', '?')}", seen)

    # El plan curricular de Frank (F11): el inglés de cada unidad lleva voz, y
    # su significado en gl y es también, porque el doble toque lo dice (F7).
    for tramo in ("tramo_18_36.json", "tramo_3_6.json"):
        ruta = content_dir / "curriculo" / tramo
        if not ruta.exists():
            continue
        for unidade in json.loads(ruta.read_text(encoding="utf-8")).get("unidades") or []:
            uid = unidade.get("id", "?")
            for campo in ("vocabulario", "accionsTPR", "formulas",
                          "estructuras", "rimas", "frasesAdulta"):
                for item in unidade.get(campo) or []:
                    if not isinstance(item, dict) or not item.get("en"):
                        continue
                    texto = str(item["en"])
                    _one(texto, "en", estilo_ingles(texto),
                         f"curriculo/{uid}/{campo}", seen)
                    if item.get("gl") and item.get("es"):
                        _add(_localized(item), "tutor",
                             f"curriculo/{uid}/{campo}/significado", seen)

    # La gramática del curso (Frank, 28/10/2026): las frases de cada semana y
    # los ejemplos para la persona adulta, con su significado para el doble
    # toque.
    gram = content_dir / "gramatica" / "gramatica.json"
    if gram.exists():
        g = json.loads(gram.read_text(encoding="utf-8"))
        frases = [(f"gramatica/{c}/{m}", f) for c, ms in g["ruta"].items()
                  for m, x in ms.items() for f in x["frases"]]
        frases += [(f"gramatica/punto/{p['n']}", p["exemplo"])
                   for p in g["puntos"] if p.get("exemplo")]
        for fonte, f in frases:
            texto = str(f["en"])
            _one(texto, "en", estilo_ingles(texto), fonte, seen)
            if f.get("gl") and f.get("es"):
                _add(_localized(f), "tutor", f"{fonte}/significado", seen)

    # Los 100 cuentos dialogados (F12): la frase de Lúa, la tríada CROWD y los
    # recast llevan voz inglesa, y su significado gl/es para el doble toque.
    for ruta in sorted((content_dir / "biblioteca").glob("his_*.json")):
        for conto in json.loads(ruta.read_text(encoding="utf-8")):
            cid = conto.get("id", "?")
            pezas = [conto.get("fraseLua")]
            for lamina in conto.get("laminas") or []:
                pezas.append(lamina.get("lua"))
                pezas += list((lamina.get("crowd") or {}).values())
                pezas += list((lamina.get("recast") or {}).values())
            for peza in pezas:
                if not isinstance(peza, dict) or not peza.get("en"):
                    continue
                texto = str(peza["en"])
                _one(texto, "en", estilo_ingles(texto), f"biblioteca/{cid}", seen)
                if peza.get("gl") and peza.get("es"):
                    _add(_localized(peza), "tutor",
                         f"biblioteca/{cid}/significado", seen)

    # STEAM del mes (F8 + O-20261130-1): órdenes en inglés, significado y asombro gl/es.
    steam_mes = content_dir / "steam" / "steam_do_mes.json"
    if steam_mes.exists():
        for exp in json.loads(steam_mes.read_text(encoding="utf-8")).get("experimentos") or []:
            if isinstance(exp.get("asombro"), dict):
                _add(_localized(exp["asombro"]), "tutor",
                     f"steam/{exp.get('id', '?')}/asombro", seen)
            for orde in exp.get("ordes") or []:
                texto = str(orde.get("en", ""))
                if not texto:
                    continue
                _one(texto, "en", estilo_ingles(texto), f"steam/{exp.get('id', '?')}", seen)
                _add(_localized(orde), "tutor", f"steam/{exp.get('id', '?')}/significado", seen)

    # El diccionario de significados (F7): el doble toque de cualquier frase
    # en inglés que no trae el suyo dice este, en gl y es, con voz.
    significados_json = content_dir / "significados" / "significados.json"
    if significados_json.exists():
        dic = json.loads(significados_json.read_text(encoding="utf-8"))
        for en, sig in (dic.get("significados") or {}).items():
            if sig.get("gl") and sig.get("es"):
                _add(_localized(sig), "tutor", "significados/significado", seen)

    # La sesión de 45 minutos (F3): lo fijo que dice la adulta en cada fase.
    sesion_json = content_dir / "sesion45" / "sesion45.json"
    if sesion_json.exists():
        sesion = json.loads(sesion_json.read_text(encoding="utf-8"))
        for fase in sesion.get("fases") or []:
            for texto in fase.get("ingles") or []:
                _one(str(texto), "en", estilo_ingles(str(texto)),
                     f"sesion45/{fase.get('clave', '?')}", seen)

    # «O modelo» (F2): la frase inglesa de cada ejemplo, de aula y de casa,
    # lleva su botón de voz para que la adulta la oiga antes de decirla.
    modelo_json = content_dir / "modelo" / "o_modelo.json"
    if modelo_json.exists():
        modelo = json.loads(modelo_json.read_text(encoding="utf-8"))
        for seccion in modelo.get("seccions") or []:
            clave = seccion.get("clave", "?")
            for campo in ("exemploAula", "exemploCasa"):
                exemplo = seccion.get(campo) or {}
                if exemplo.get("adulta"):
                    texto = str(exemplo["adulta"])
                    _one(texto, "en", estilo_ingles(texto),
                         f"modelo/{clave}/{campo}", seen)

    # O-20261109-4 (ACOPROS): las rimas tradicionales de 0-2, en inglés y
    # leídas despacio; las palabras de los proyectos ya están en el corpus
    # porque salen de la lección y del banco TPR del mes.
    acopros = content_dir / "acopros" / "proxectos_0_2.json"
    if acopros.exists():
        for p in json.loads(acopros.read_text(encoding="utf-8")).get("proxectos", []):
            mes_c = p.get("mesCalendario", "?")
            rima = (p.get("rima") or {}).get("en", "")
            if rima:
                _one(rima, "en", estilo_ingles(rima), "acopros/rima", seen)
            # O-20261222-5: el título de la canción, que EMPEZAR dice al tocarlo.
            if isinstance(p.get("cancion"), dict):
                _add(_localized(p["cancion"]), "tutor", f"acopros/{mes_c}/cancion", seen)
            for w in p.get("palabras", []):
                en_w = str(w.get("en", "")).strip()
                if en_w:
                    _one_neno(en_w, f"acopros/{mes_c}/palabra", seen)
            mira = p.get("mira_e_nota")
            if isinstance(mira, dict) and mira.get("frase_en"):
                _one_neno(str(mira["frase_en"]), f"acopros/{mes_c}/mira_e_nota", seen)
                sig = mira.get("significado")
                if isinstance(sig, dict):
                    _add(_localized(sig), "tutor", f"acopros/{mes_c}/mira_e_nota/significado", seen)
            for s in p.get("semanas") or []:
                s_num = s.get("semana", "?")
                for cname, cap in (s.get("capas") or {}).items():
                    if not isinstance(cap, dict):
                        continue
                    c_en = str(cap.get("en") or "").strip()
                    if c_en:
                        _one_neno(c_en, f"acopros/{mes_c}/s{s_num}/capa/{cname}", seen)
                    for pz in cap.get("pezas") or []:
                        if not isinstance(pz, dict):
                            continue
                        p_en = str(pz.get("en") or "").strip()
                        if p_en:
                            _one_neno(p_en, f"acopros/{mes_c}/s{s_num}/capa/{cname}/peza", seen)
                        if pz.get("gl") and pz.get("es"):
                            _add(_localized(pz), "tutor", f"acopros/{mes_c}/s{s_num}/capa/{cname}/sig", seen)

    # O-20261119-8: los Juegos de escucha, copiados de Valeria. Cada palabra y
    # cada frase suena en la lengua de su banco; la persona adulta las oye en
    # Na casa → Explorar → Xogos de escoita.
    # Solo gl y es: la pantalla enseña el banco en la lengua de la app. El banco
    # en inglés se conserva como fuente, pero la app no lo reproduce.
    for lang in ("gl", "es"):
        banco = content_dir / "escoita" / f"valeria_{lang}.json"
        if not banco.exists():
            continue
        d = json.loads(banco.read_text(encoding="utf-8"))
        pezas = [x for par in d.get("pares", []) for x in (par["a"], par["b"])]
        for clave, campo in (("progresions", "fases"), ("capsulas", "voltas"),
                             ("escenarios", "items"), ("categorias", "items")):
            for grupo in d.get(clave, []):
                pezas.extend(grupo.get(campo, []))
        for x in pezas:
            for texto in (x.get("palabra", ""), x.get("frase", "")):
                if texto:
                    estilo = estilo_ingles(texto) if lang == "en" else "tutor"
                    _one(texto, lang, estilo, f"escoita/valeria_{lang}", seen)

    # La pieza de escucha del mes (plan_mensual.json): pares, progresiones
    # (palabra y frase), modelo del adulto dicho al niño y momentos de
    # pensamiento STEAM. Cada frase inglesa dirigida al niño se genera en `child`
    # (1.05) Y en `slow` (1.6), como `stepLines` en Valeria (P9.1).
    plan = content_dir / "escoita" / "plan_mensual.json"
    if plan.exists():
        d = json.loads(plan.read_text(encoding="utf-8"))
        for p in d if isinstance(d, list) else (d.get("piezas") or d.get("pezas") or []):
            base = f"escoita/{p['curso']}/{p['mes']}"
            palabras = list(p["progresion"]["fases"])
            if not p["par"].get("pendiente"):
                palabras += [p["par"]["a"], p["par"]["b"]]
            for w in palabras:
                fonte = f"{base}/{w['en']}"
                _one_neno(w["en"], fonte, seen)
                _add({"gl": w.get("gl", ""), "es": w.get("es", "")}, "tutor", f"{fonte}/significado", seen)
                if w.get("frase"):
                    _one_neno(str(w["frase"]), f"{fonte}/frase", seen)
            sig = p["modelo"].get("significado") or []
            for k, frase in enumerate(p["modelo"]["adulto"]):
                fonte = f"{base}/modelo/{k}"
                _one_neno(frase, fonte, seen)
                if k < len(sig):
                    _add(sig[k], "tutor", f"{fonte}/significado", seen)
            pensamiento = p.get("pensamiento")
            if isinstance(pensamiento, dict):
                for momento in ("predice", "proba", "compara", "explica"):
                    m = pensamiento.get(momento)
                    if not isinstance(m, dict):
                        continue
                    fonte = f"{base}/pensamiento/{momento}"
                    if m.get("pregunta_en"):
                        _one_neno(str(m["pregunta_en"]), fonte, seen)
                    if isinstance(m.get("significado"), dict):
                        _add(_localized(m["significado"]), "tutor", f"{fonte}/significado", seen)
                    if m.get("modelo_en"):
                        _one_neno(str(m["modelo_en"]), f"{fonte}/modelo", seen)
                    if isinstance(m.get("modelo_significado"), dict):
                        _add(_localized(m["modelo_significado"]), "tutor", f"{fonte}/modelo/significado", seen)

    # O-20261130-1 (T-04): Xogo simbólico (50 pezas: frase modelo gl e es).
    xogo_json = content_dir / "escoita" / "xogo_simbolico.json"
    if xogo_json.exists():
        x_doc = json.loads(xogo_json.read_text(encoding="utf-8"))
        for p in x_doc.get("piezas") or []:
            if isinstance(p.get("frase_modelo"), dict):
                _add(_localized(p["frase_modelo"]), "tutor",
                     f"escoita/xogo_simbolico/{p.get('curso', '?')}/{p.get('mes', '?')}", seen)

    # P10.4: Realidade aumentada adaptada ao inglés (cámara e espello facial L01/L07).
    ar_json = content_dir / "escoita" / "ar_estimulacion.json"
    if ar_json.exists():
        ar_doc = json.loads(ar_json.read_text(encoding="utf-8"))
        for act in ar_doc.get("actividades_faciais") or []:
            fid = act.get("id", "face")
            if act.get("frase_en"):
                _one_neno(str(act["frase_en"]), f"escoita/ar/face/{fid}", seen)
            _add({"gl": act.get("guia_gl", ""), "es": act.get("guia_es", "")},
                 "tutor", f"escoita/ar/face/{fid}/guia", seen)
            if isinstance(act.get("sig"), dict):
                _add(_localized(act["sig"]), "tutor", f"escoita/ar/face/{fid}/sig", seen)
        for esc in ar_doc.get("escenas") or []:
            eid = esc.get("id", "ar")
            for k, fr in enumerate(esc.get("frases_en") or []):
                _one_neno(str(fr), f"escoita/ar/{eid}/frase/{k}", seen)
            for k, pal in enumerate(esc.get("palabras_en") or []):
                _one_neno(str(pal), f"escoita/ar/{eid}/palabra/{k}", seen)
            if isinstance(esc.get("guia_adulto"), dict):
                _add(_localized(esc["guia_adulto"]), "tutor", f"escoita/ar/{eid}/guia", seen)
            if isinstance(esc.get("frase_cena_sig"), dict):
                _add(_localized(esc["frase_cena_sig"]), "tutor", f"escoita/ar/{eid}/sig", seen)
            spec = esc.get("scene_spec") or {}
            for ev in spec.get("events") or []:
                ep = ev.get("englishPhrase")
                if ep:
                    _one_neno(str(ep), f"escoita/ar/{eid}/ev/{ev.get('id', '?')}", seen)

    # P11.3: Prueba de entrada por curso (2-3 a 5-6 años).
    proba_json = content_dir / "nivel" / "proba_entrada.json"
    if proba_json.exists():
        p_doc = json.loads(proba_json.read_text(encoding="utf-8"))
        for pel in p_doc.get("peldanos") or []:
            _add(_localized(pel.get("titulo") or {}), "tutor",
                 f"nivel/peldano/{pel.get('nivel', '?')}", seen)
        for cid, items in (p_doc.get("cursos") or {}).items():
            for it in items:
                iid = it.get("id", "item")
                if it.get("en"):
                    _one_neno(str(it["en"]), f"nivel/{cid}/{iid}/en", seen)
                if isinstance(it.get("enSignificado"), dict):
                    _add(_localized(it["enSignificado"]), "tutor",
                         f"nivel/{cid}/{iid}/sig", seen)
                if isinstance(it.get("instrucion"), dict):
                    _add(_localized(it["instrucion"]), "tutor",
                         f"nivel/{cid}/{iid}/instrucion", seen)

    # M3 (P11.7): Reto de irmáns (parellas de cursos veciños × 40 semanas).
    reto_json = content_dir / "nivel" / "reto_irmans.json"
    if reto_json.exists():
        r_doc = json.loads(reto_json.read_text(encoding="utf-8"))
        for par_key, items in (r_doc.get("pares") or {}).items():
            for it in items:
                iid = it.get("id", "reto_irmans")
                if it.get("fraseEn"):
                    _one_neno(str(it["fraseEn"]), f"nivel/irmans/{par_key}/{iid}/en", seen)
                if isinstance(it.get("fraseSignificado"), dict):
                    _add(_localized(it["fraseSignificado"]), "tutor",
                         f"nivel/irmans/{par_key}/{iid}/sig", seen)
                if isinstance(it.get("instrucion"), dict):
                    _add(_localized(it["instrucion"]), "tutor",
                         f"nivel/irmans/{par_key}/{iid}/instrucion", seen)

    # P11 (Paso 1): As 3 capas semanais das leccións e as súas pezas con voz child+slow.
    leccions_json = content_dir / "leccions" / "leccions.json"
    if leccions_json.exists():
        lc = json.loads(leccions_json.read_text(encoding="utf-8"))
        for cid, cdata in (lc.get("cursos") or {}).items():
            for u in cdata.get("unidades") or []:
                for l in u.get("leccions") or []:
                    lid = l.get("id", "?")
                    for cname, cap in (l.get("capas") or {}).items():
                        if not isinstance(cap, dict):
                            continue
                        c_en = str(cap.get("en") or "").strip()
                        if c_en:
                            _one_neno(c_en, f"leccions/{cid}/{lid}/capa/{cname}", seen)
                        for pz in cap.get("pezas") or []:
                            if not isinstance(pz, dict):
                                continue
                            p_en = str(pz.get("en") or "").strip()
                            if p_en:
                                _one_neno(p_en, f"leccions/{cid}/{lid}/capa/{cname}/peza", seen)
                            if pz.get("gl") and pz.get("es"):
                                _add(_localized(pz), "tutor", f"leccions/{cid}/{lid}/capa/{cname}/sig", seen)

    # O-20261216-2: las preguntas encadenadas de cada escena. Lúa las dice en
    # inglés al niño (con su versión lenta) y la persona adulta puede oír lo
    # que significan en gallego o castellano.
    for path in sorted((content_dir / "escenas").glob("escenas_*.json")):
        for escena in json.loads(path.read_text(encoding="utf-8"))["escenas"]:
            # O-20261221-12: el sentido propio de la escena (la ola, la roca) no
            # está en el banco: el doble toque de la palabra lo dice igual.
            for clave, palabra in escena["palabras"].items():
                for lang in ("gl", "es"):
                    _one(palabra["significado"][lang], lang, "tutor",
                         f"{escena['id']}/{clave}/significado", seen, pack=True)
            for n, pregunta in enumerate(escena["cadena"], 1):
                fonte = f"{escena['id']}/p{n}"
                _one_neno(pregunta["en"], fonte, seen)
                _add({"gl": pregunta["gl"], "es": pregunta["es"]}, "tutor", f"{fonte}/significado", seen)
            # F-20261223-1: las preguntas propias de cada día de 2 a 6 años.
            for d in escena.get("dias") or []:
                for n, pregunta in enumerate(d.get("cadena") or [], 1):
                    fonte = f"{escena['id']}/dia{d['dia']}/p{n}"
                    _one_neno(pregunta["en"], fonte, seen)
                    _add({"gl": pregunta["gl"], "es": pregunta["es"]}, "tutor",
                         f"{fonte}/significado", seen)
            # O-20261217-3: el diálogo de Lúa de 2 a 6 años. La pregunta y la
            # respuesta ampliada se oyen en inglés (con su versión lenta) y su
            # significado en gallego o castellano.
            for n, paso in enumerate(escena.get("dialogo") or [], 1):
                fonte = f"{escena['id']}/d{n}"
                for en, gl, es, parte in ((paso["en"], paso["gl"], paso["es"], "pregunta"),
                                          (paso["r_en"], paso["r_gl"], paso["r_es"], "respuesta")):
                    _one_neno(en, f"{fonte}/{parte}", seen)
                    _add({"gl": gl, "es": es}, "tutor", f"{fonte}/{parte}/significado", seen)

    return sorted(seen.values(), key=lambda e: (e.lang, e.style, e.id))


def iter_missing(locutions: list[Locution], voice_dir: Path = VOICE_DIR) -> Iterator[Locution]:
    for entry in locutions:
        carpeta = PACK_DIR if entry.pack else voice_dir
        if not (carpeta / entry.filename).exists():
            yield entry
