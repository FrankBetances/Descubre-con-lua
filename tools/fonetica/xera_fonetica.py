#!/usr/bin/env python3
"""Pronunciación figurada de cada palabra inglesa de la app, sacada de cómo se
dice y no de cómo se escribe.

Fuente: CMU Pronouncing Dictionary (BSD de dos cláusulas; el aviso va en
tools/fonetica/LICENSE-cmudict.txt). Inglés de Estados Unidos, el mismo que la
voz de la app. En cmudict_app.dict está solo lo que la app usa.

    python3 tools/fonetica/xera_fonetica.py                 # genera el .dart
    python3 tools/fonetica/xera_fonetica.py --check         # gate
    python3 tools/fonetica/xera_fonetica.py --dic RUTA      # rehace el recorte
"""
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
CORPUS = RAIZ / 'voice-corpus.json'
RECORTE = AQUI / 'cmudict_app.dict'
PROPIAS = AQUI / 'propias.txt'
SAIDA = RAIZ / 'lib/data/models/fonetica_cmu.dart'

VOGAL = {'AA': 'a', 'AE': 'a', 'AH': 'a', 'AO': 'o', 'AW': 'au', 'AY': 'ai',
         'EH': 'e', 'ER': 'er', 'EY': 'ei', 'IH': 'i', 'IY': 'i', 'OW': 'ou',
         'OY': 'oi', 'UH': 'u', 'UW': 'u'}
CONS = {'B': 'b', 'CH': 'ch', 'D': 'd', 'DH': 'd', 'F': 'f', 'G': 'g',
        'HH': 'j', 'JH': 'Y', 'K': 'k', 'L': 'l', 'M': 'm', 'N': 'n',
        'NG': 'ng', 'P': 'p', 'R': 'r', 'S': 's', 'SH': 'sh', 'T': 't',
        'TH': 'z', 'V': 'v', 'W': 'u', 'Z': 's', 'ZH': 'sh'}
TIL = dict(zip('aeiou', 'áéíóú'))


def grupos(w):
    """Los grupos de vocales de la escritura, sin la e muda del final."""
    s = re.sub(r"[^a-z]", '', w)
    if re.search(r'[^aeiouyl]e$', s) or re.search(r'[aeiou]le$', s):
        s = s[:-1]
    s = re.sub(r'(?<=[^aeioutd])ed$', 'd', s)
    s = re.sub(r'(?<=[^aeiouscgzxh])es$', 's', s)
    s = re.sub(r'^y', '', s)
    s = re.sub(r'qu', 'q', s)
    return re.findall(r'[aeiouy]+', s)


def figurada(w, fon):
    vs = [i for i, f in enumerate(fon) if f[-1].isdigit()]
    gs = grupos(w)
    casa = len(gs) == len(vs)
    out = []
    n = 0
    for i, f in enumerate(fon):
        base = f.rstrip('012')
        if not f[-1].isdigit():
            seg = fon[i + 1].rstrip('012') if i + 1 < len(fon) else ''
            c = 'i' if base == 'Y' and i > 0 else CONS.get(base, 'y')
            if base == 'JH' and i and (
                    i == len(fon) - 1 or fon[i + 1:] == ['D']):
                c = 'ch'
            if base == 'NG' and seg in ('K', 'G'):
                c = 'n'
            if base == 'G' and seg in ('EH', 'EY', 'IH', 'IY', 'ER'):
                c = 'gu'
            out.append(c)
            continue
        letra = gs[n] if casa else ''
        v = VOGAL[base]
        if base == 'AA' and 'a' not in letra and (letra or 'a' not in w):
            v = 'o'
        elif base == 'AA' and out and out[-1] == 'u':
            v = 'o'
        elif base == 'AH' and f[-1] == '0' and out and out[-1] == 'i' \
                and fon[i - 1] == 'Y':
            v = 'u'
        elif base == 'AH' and f[-1] == '0':
            # La vocal neutra se escribe con la letra que la familia ve.
            v = {'a': 'a', 'e': 'e', 'i': 'i', 'o': 'o', 'u': 'a',
                 'y': 'i'}.get(letra[-1:], 'e')
        seg = fon[i + 1].rstrip('012') if i + 1 < len(fon) else ''
        if base in ('IH', 'UH', 'IY') and seg == 'R':
            v += 'e'
        antes = out[-1] if out else ''
        n += 1
        if f[-1] == '1' and (len(vs) > 1 or (len(v) > 1 or base == 'IY') and base != 'ER'
                             or antes in ('u', 'i')):
            v = TIL[v[0]] + v[1:]
        out.append(v)
    s = ''.join(out).replace('uu', 'u')
    return re.sub(r'([a-záéíóú])\1(?=$|[^aeiouáéíóú])', r'\1', s)


def ler_dic(p):
    d = {}
    for l in Path(p).read_text(encoding='utf-8').splitlines():
        l = l.split('#')[0].strip()
        if not l:
            continue
        w, *f = l.split()
        if '(' not in w:
            d.setdefault(w, f)
    return d


def palabras():
    ws = set()
    for t in textos():
        for tk in re.split(r'[\s\-/]+', t.lower().replace('’', "'")):
            a = re.sub(r"[^a-záéíóúñ']", '', tk).strip("'")
            if a:
                ws.add(a)
    return ws


def textos():
    d = json.loads(CORPUS.read_text(encoding='utf-8'))
    return [e['text'] for e in d['corpus'] if e['lang'] == 'en']


def compor(w, d):
    """Plural, posesivo, -ing, -ed, -er y compuestas, desde lo que sí está."""
    if w in d:
        return d[w]
    if w.endswith("'s") and w[:-2] in d:
        b = d[w[:-2]]
        fin = (['IH0', 'Z'] if b[-1] in ('S', 'Z', 'SH', 'CH', 'JH')
               else ['S'] if b[-1] in ('P', 'T', 'K', 'F', 'TH') else ['Z'])
        return b + fin
    for suf, fon in (('ing', ['IH0', 'NG']), ('er', ['ER0']),
                     ('ed', ['D']), ('y', ['IY0']), ('ly', ['L', 'IY0']),
                     ('s', ['Z']), ('es', ['IH0', 'Z'])):
        if w.endswith(suf):
            r = w[:-len(suf)]
            for c in (r, r + 'e', r[:-1] if r[-1:] == r[-2:-1] else r):
                if len(c) > 2 and c in d:
                    return d[c] + fon
    for k in range(len(w) - 3, 2, -1):
        if w[:k] in d and w[k:] in d:
            return d[w[:k]] + [f.replace('1', '2') for f in d[w[k:]]]
    return None


def main():
    ws = palabras()
    propias = {}
    if PROPIAS.exists():
        for l in PROPIAS.read_text(encoding='utf-8').splitlines():
            if l.strip() and not l.startswith('#'):
                a, b = l.split('|')
                propias[a.strip()] = b.strip()
    if '--dic' in sys.argv:
        d = ler_dic(sys.argv[sys.argv.index('--dic') + 1])
        sub = {w: compor(w, d) for w in sorted(ws)}
        RECORTE.write_text(''.join(
            f"{w} {' '.join(f)}\n" for w, f in sub.items() if f),
            encoding='utf-8')
    d = ler_dic(RECORTE)
    faltan = sorted(w for w in ws if w not in d and w not in propias)
    tab = {w: propias.get(w) or figurada(w, d[w]) for w in sorted(ws)
           if w in d or w in propias}
    esc = lambda x: '"%s"' % x if "'" in x else "'%s'" % x
    txt = ('// XERADO por tools/fonetica/xera_fonetica.py. No se edita a mano.\n'
           '// Fuente: CMU Pronouncing Dictionary, (c) 1993-2015 Carnegie Mellon\n'
           '// University, BSD de dos cláusulas (tools/fonetica/LICENSE-cmudict.txt).\n'
           '// «Y» es la j de jump; «j», la h de hand.\n\n'
           'const foneticaCmu = <String, String>{\n'
           + ''.join(f'  {esc(k)}: {esc(v)},\n' for k, v in tab.items())
           + '};\n')
    if '--check' in sys.argv:
        erros = []
        if faltan:
            erros.append(f'{len(faltan)} palabras sin pronunciación: {faltan[:20]}')
        if not SAIDA.exists() or SAIDA.read_text(encoding='utf-8') != txt:
            erros.append('fonetica_cmu.dart no viene del contenido actual: '
                         'python3 tools/fonetica/xera_fonetica.py')
        for e in erros:
            print('FALLO ·', e)
        if not erros:
            print(f'OK · {len(tab)} palabras inglesas con su pronunciación')
        return 1 if erros else 0
    SAIDA.write_text(txt, encoding='utf-8')
    print(len(tab), 'palabras;', len(faltan), 'sin fuente:', ' '.join(faltan))
    return 0


if __name__ == '__main__':
    sys.exit(main())
