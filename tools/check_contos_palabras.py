#!/usr/bin/env python3
"""Que el cuento de cada semana lleve las veinte palabras inglesas de su semana.

    python3 tools/check_contos_palabras.py

Nace de un encargo de Frank: «no tiene sentido un cuento que no tenga las
palabras del día». Las cinco palabras del día salen de la semana TPR
(`assets/content/tpr/`) y el cuento de esa semana se lee esos mismos días, así
que el cuento tiene que traerlas. Antes no traía ninguna.

Por cada cuento semanal de `historias_progresivas.json` comprueba:

- que la semana TPR existe y que el cuento lleva sus 20 palabras, ni una más;
- que cada página declara de 1 a 4 (el visor no pinta más de cuatro);
- que todo lo que va entre “…” en el texto gallego y en el castellano es una
  palabra declarada en esa página, y que cada declarada está entre “…” en las
  dos lenguas: el inglés va entre esas comillas porque es lo que la voz lee
  con la voz inglesa;
- que `vocabularioClave` y `vocabularioClaveEs` son el significado de esas
  palabras, en el mismo orden;
- que la frase TPR del cuento es una de las veinte.

Escribe una línea por fallo y sale con 1 si hay alguno.
"""
from __future__ import annotations

import glob
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONTOS = RAIZ / 'assets/content/cuentos/historias_progresivas.json'
TPR = RAIZ / 'assets/content/tpr'
MAX_POR_PAXINA = 4


def clave(texto: str) -> str:
    """La misma clave que el visor (`PalabrasNoConto.clave`)."""
    texto = texto.strip().lower()
    texto = re.sub(r'[\s.!?,;:…]+$', '', texto)
    return re.sub(r'\s+', ' ', texto)


def entre_comiñas(texto: str) -> list[str]:
    return re.findall(r'“([^”]*)”', texto)


def main() -> int:
    semanas = {}
    glosas_validas: dict[str, dict[str, set[str]]] = {}
    for f in sorted(glob.glob(str(TPR / 'curso_*/tpr.*.json'))):
        t = json.loads(Path(f).read_text(encoding='utf-8'))
        for s in t['semanas']:
            semanas[(t['curso'], t['orden'], s['semana'])] = s['palabras']
            for p in s['palabras']:
                k_en = clave(p['en'])
                entry = glosas_validas.setdefault(k_en, {'gl': set(), 'es': set()})
                if p.get('gl'):
                    entry['gl'].add(p['gl'])
                if p.get('es'):
                    entry['es'].add(p['es'])

    # O-20261220-2: las palabras nacidas en 0-2 que salieron de las listas de
    # 2-6 por ser de otra edad siguen siendo de 0-2 (tools/curriculo/archivo_…).
    arch = RAIZ / 'tools/curriculo/archivo_palabras_fuera_de_edad.json'
    if arch.exists():
        for v in json.loads(arch.read_text(encoding='utf-8')).values():
            for p in v:
                if p['id'].startswith('0_2.'):
                    entry = glosas_validas.setdefault(clave(p['en']), {'gl': set(), 'es': set()})
                    if p.get('gl'):
                        entry['gl'].add(p['gl'])
                    if p.get('es'):
                        entry['es'].add(p['es'])

    # O-20261101-1: la página «Y además» (extra) cuenta, además, las palabras
    # nuevas de la lección de esa semana que no son del banco.
    lec = json.loads((RAIZ / 'assets/content/leccions/leccions.json').read_text(encoding='utf-8'))['cursos']
    novas = {}
    for cur, v in lec.items():
        for i, u in enumerate(v['unidades']):
            for l in u['leccions']:
                novas[(cur, i + 1, l['numero'])] = {
                    clave(p['en']): {'gl': {p.get('gl')}, 'es': {p.get('es')}} for p in l['novas']}

    contos = json.loads(CONTOS.read_text(encoding='utf-8'))
    semanais = [c for c in contos if c.get('semanaSugerida')]
    erros: list[str] = []
    for c in semanais:
        k = (c['cursoId'], c['mesNumero'], c['semanaSugerida'])
        tag = f"{c['id']} ({c['cursoId']} m{c['mesNumero']} s{c['semanaSugerida']})"
        palabras = semanas.get(k)
        if palabras is None:
            erros.append(f'{tag}: non hai semana TPR')
            continue
        for p in c['paginas']:
            pt = f"{tag} p{p.get('numero')}"
            extra_map = novas.get((c['cursoId'], c['mesNumero'], c['semanaSugerida']), {}) if p.get('extra') else {}
            declaradas = p.get('palabras') or []
            # El rehecho (O-20270101-2) puede tener páginas sin inglés: sus
            # palabras las mide check_contos_refeitos.py.
            if not (0 if c.get('ensina') else 1) <= len(declaradas) <= MAX_POR_PAXINA:
                erros.append(f'{pt}: {len(declaradas)} palabras; van de 1 a {MAX_POR_PAXINA}')
            claves = [clave(d) for d in declaradas]
            for d, kd in zip(declaradas, claves):
                if kd not in glosas_validas and kd not in extra_map:
                    erros.append(f'{pt}: «{d}» non existe no catálogo TPR')
            for lang in ('gl', 'es'):
                texto = p['texto'].get(lang, '')
                no_texto = [clave(x) for x in entre_comiñas(texto)]
                for x in no_texto:
                    if x not in claves:
                        erros.append(f'{pt} {lang}: “{x}” vai entre comiñas e non está declarada')
                for d, kd in zip(declaradas, claves):
                    if kd not in no_texto:
                        erros.append(f'{pt} {lang}: «{d}» está declarada e non vai entre “…”')
            for campo, lang in (('vocabularioClave', 'gl'), ('vocabularioClaveEs', 'es')):
                actual = p.get(campo) or []
                if len(actual) != len(claves):
                    erros.append(f'{pt}: {campo} ten {len(actual)} elementos; esperados {len(claves)}')
                else:
                    for kd, val in zip(claves, actual):
                        valid = set()
                        if kd in glosas_validas:
                            valid |= glosas_validas[kd][lang]
                        if kd in extra_map:
                            valid |= extra_map[kd][lang]
                        if valid and val not in valid:
                            erros.append(f'{pt}: {campo} «{val}» non está en {sorted(valid)}')
        frase = (c.get('tprOral') or {}).get('fraseEn', '')
        if clave(frase) not in glosas_validas:
            erros.append(f'{tag}: a frase TPR «{frase}» non existe no catálogo TPR')

    for e in erros:
        print(e)
    if erros:
        print(f'FAIL: {len(erros)} fallos en {len(semanais)} contos semanais')
        return 1
    print(f'OK: os {len(semanais)} contos semanais son coherentes co catálogo TPR (gl/es/comiñas/significados)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
