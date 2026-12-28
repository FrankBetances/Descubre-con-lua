# -*- coding: utf-8 -*-
"""Genera docs/Descubre-con-Lua-Manual-Casos-de-Uso.docx A PARTIR del HTML.

    pip install python-docx lxml
    python3 docs/build-docx.py

Portado del constructor del proyecto anterior de la casa, incluida su lección:
allí el script llevaba el texto del manual DUPLICADO dentro, el HTML avanzó y el
Word se quedó describiendo una versión anterior sin que nada avisara.

Aquí hay una sola fuente, docs/manual-casos-de-uso.html, y de ella salen los tres
formatos: HTML, PDF (docs/build-pdf.js) y este Word. Lo que no se puede
representar en Word —los degradados, el redondeo de las tarjetas— se sustituye
por su equivalente sobrio; el texto es el mismo, siempre.
"""
import os
import re
from contextlib import contextmanager

import lxml.html
from docx import Document
from docx.image.image import Image as DocxImage
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.paragraph import Paragraph

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
SRC = os.path.join(DOCS, 'manual-casos-de-uso.html')
OUT = os.path.join(DOCS, 'Descubre-con-Lua-Manual-Casos-de-Uso.docx')

# Los colores de la app, los mismos que el HTML: tinta, petróleo y seis campos.
INK = RGBColor(0x0A, 0x1E, 0x2E)
PRIMARY = RGBColor(0x0F, 0x6B, 0x7A)
SLATE = PRIMARY
INK2 = INK
MUTED = RGBColor(0x47, 0x55, 0x69)

FILL_HEAD = 'E3F6F3'
FILL_ZEBRA = 'F7FCFB'
CALLOUT_FILL = {'': 'F0FDF9', 'warn': 'FFF0EB', 'ok': 'EEF9EA', 'violet': 'F1ECFF'}
CALLOUT_INK = {'': INK, 'warn': INK, 'ok': INK, 'violet': INK}
CAMPO = {'menta': '86E3D4', 'coral': 'FFB3A0', 'ceo': 'A3D3FF',
         'verde': 'AEE39A', 'lila': 'CDB8FF', 'rosa': 'FFB5D2'}

# Una pantalla de móvil: alto entre ancho. Lo que mida más se recorta por
# abajo, igual que en el HTML (object-fit: cover, desde arriba).
MOVIL = 915 / 412


# --------------------------------------------------------------------------- util
def shade(cell_or_par, hexcolor):
    el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear')
    el.set(qn('w:fill'), hexcolor)
    target = cell_or_par._tc.get_or_add_tcPr() if hasattr(cell_or_par, '_tc') \
        else cell_or_par._p.get_or_add_pPr()
    target.append(el)


def numeracion_nueva(doc):
    """Una numeración propia para una lista numerada, que empieza en 1.

    El estilo 'List Number' lleva UNA sola numeración para todo el documento:
    sin esto, la segunda lista numerada seguía contando donde acabó la primera,
    y los pasos de la sesión STEAM salían del 6 al 12. Cada <ol> abre la suya,
    sobre la misma lista abstracta del estilo, con el primer nivel en 1.
    """
    numbering = doc.part.numbering_part.element
    del_estilo = doc.styles['List Number'].element.pPr.numPr.numId.val
    abstracta = numbering.num_having_numId(del_estilo).abstractNumId.val
    num = numbering.add_num(abstracta)
    num.add_lvlOverride(ilvl=0).add_startOverride(1)
    return num.numId


def numerar(par, num_id):
    num_pr = par._p.get_or_add_pPr().get_or_add_numPr()
    num_pr.get_or_add_ilvl().val = 0
    num_pr.get_or_add_numId().val = num_id


def no_borders(table):
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement('w:' + edge)
        e.set(qn('w:val'), 'none')
        borders.append(e)
    # El esquema de OOXML fija el ORDEN de los hijos de <w:tblPr>: con un
    # `append` el elemento cae detrás de w:tblLook y el documento deja de
    # validar contra el XSD (Word puede ofrecer «reparar» el fichero).
    tbl_pr = table._tbl.tblPr
    tbl_pr.insert_element_before(
        borders,
        'w:shd', 'w:tblLayout', 'w:tblCellMar', 'w:tblLook',
        'w:tblCaption', 'w:tblDescription', 'w:tblPrChange',
    )


def lineas(table):
    """Solo rayas finas entre filas, como en el HTML."""
    no_borders(table)
    for edge in table._tbl.tblPr.find(qn('w:tblBorders')):
        if edge.tag in (qn('w:bottom'), qn('w:insideH')):
            edge.set(qn('w:val'), 'single')
            edge.set(qn('w:sz'), '4')
            edge.set(qn('w:color'), 'BFD9D4')


def sin_partir(table, entera=False):
    """El `page-break-inside: avoid` del HTML, en Word.

    Ninguna fila se parte entre dos páginas (w:cantSplit): así el pie no se
    separa de su captura ni un recuadro deja el título en una hoja y el texto
    en la otra. Con `entera`, además, cada fila sigue con la siguiente y la
    tabla va junta, como en el PDF.
    """
    for i, row in enumerate(table.rows):
        tr_pr = row._tr.get_or_add_trPr()
        if tr_pr.find(qn('w:cantSplit')) is None:
            tr_pr.append(OxmlElement('w:cantSplit'))
        if entera and i < len(table.rows) - 1:
            for cell in row.cells:
                for par in cell.paragraphs:
                    par.paragraph_format.keep_with_next = True


def write_stamp(kind):
    """Deja constancia de QUÉ versión del HTML produjo este fichero.

    Es la salvaguarda contra un fallo ya visto: que la fuente avance y el
    documento generado se quede atrás sin que nada avise.
    tools/check_manual_build.py compara este sello con el HTML.
    """
    import hashlib
    import json
    digest = hashlib.sha256(open(SRC, 'rb').read()).hexdigest()
    path = os.path.join(DOCS, '.manual-build-stamp.json')
    data = {}
    if os.path.exists(path):
        data = json.loads(open(path, encoding='utf-8').read())
    data[kind] = digest
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(data, fh, indent=1, sort_keys=True)
        fh.write('\n')


def siguiente(el):
    """El elemento hermano que sigue a `el`, saltando comentarios."""
    sig = el.getnext()
    while sig is not None and not isinstance(sig.tag, str):
        sig = sig.getnext()
    return sig


def classes(el):
    return (el.get('class') or '').split()


def campo(el):
    """El color de fondo de un bloque, por su clase campo-X."""
    nombre = next(c[6:] for c in classes(el) if c.startswith('campo-'))
    return CAMPO[nombre]


def anchos(table, medidas):
    """Ancho fijo por columna: Word lo lee de cada celda, LibreOffice de la rejilla."""
    table.autofit = False
    for col, cm in zip(table.columns, medidas):
        col.width = Cm(cm)
        for cell in col.cells:
            cell.width = Cm(cm)


def clean(text):
    """Colapsa el espacio en blanco del HTML como haría el navegador."""
    return re.sub(r'\s+', ' ', text or '')


class Builder:
    def __init__(self, doc):
        self.doc = doc
        self.dest = doc  # dónde se escribe: el documento o una celda

    # ---------------------------------------------------------------- runs
    def runs(self, par, el, bold=False, italic=False, color=None, size=None, mono=False):
        """Vuelca el contenido en línea de `el` (texto + hijos + colas) en `par`."""
        def emit(txt, **kw):
            if not txt:
                return
            r = par.add_run(txt)
            r.bold = kw.get('bold', bold)
            r.italic = kw.get('italic', italic)
            c = kw.get('color', color)
            if c is not None:
                r.font.color.rgb = c
            s = kw.get('size', size)
            if s is not None:
                r.font.size = Pt(s)
            if kw.get('mono', mono):
                r.font.name = 'Consolas'

        emit(clean(el.text))
        for child in el:
            if not isinstance(child.tag, str):
                continue
            tag = child.tag
            cls = classes(child)
            if tag == 'br':
                par.add_run().add_break()
            elif tag in ('strong', 'b'):
                self.runs(par, child, bold=True, italic=italic, color=color, size=size)
            elif tag in ('em', 'i'):
                self.runs(par, child, bold=bold, italic=True, color=color, size=size)
            elif tag == 'code':
                self.runs(par, child, bold=bold, italic=italic, color=color,
                          size=size, mono=True)
            elif tag == 'span' and ('small' in cls or 'muted' in cls):
                self.runs(par, child, bold=bold, italic=italic,
                          color=MUTED if 'muted' in cls else color, size=8.5)
            else:
                self.runs(par, child, bold=bold, italic=italic, color=color, size=size)
            emit(clean(child.tail))

    @contextmanager
    def dentro(self, cell):
        """Todo lo que se escriba dentro de este bloque va a la celda."""
        antes, self.dest = self.dest, cell
        vacio = cell.paragraphs[0]
        yield
        self.dest = antes
        # La celda nace con un párrafo vacío; si ya tiene contenido, sobra.
        if len(cell.paragraphs) > 1 and not vacio.text and not vacio._p.xpath('.//w:drawing'):
            vacio._p.getparent().remove(vacio._p)

    def titulo(self, el, nivel):
        p = self.dest.add_paragraph(style='Heading %d' % nivel)
        p.add_run(clean(el.text_content()).strip())
        return p

    def imagen(self, par, src, cm, alto_cm=None):
        """Una imagen de docs/ con ese ancho. Las pantallas, a tamaño de móvil."""
        ruta = os.path.join(DOCS, src or '')
        if not src or not os.path.exists(ruta):
            # Nunca en silencio: si falta el PNG hay que verlo.
            raise SystemExit('build-docx: falta la imagen %s. El Word no puede '
                             'salir sin ella.' % (src or '(sin src)'))
        im = DocxImage.from_file(ruta)
        razon = im.px_height / im.px_width
        if alto_cm is not None:
            par.add_run().add_picture(ruta, height=Cm(min(alto_cm, cm * razon)))
            return
        recorte = src.startswith('capturas/') and razon > MOVIL * 1.01
        alto = cm * (MOVIL if recorte else razon)
        dib = par.add_run().add_picture(ruta, width=Cm(cm), height=Cm(alto))
        if recorte:
            relleno = dib._inline.graphic.graphicData.pic.blipFill
            rect = OxmlElement('a:srcRect')
            rect.set('b', str(int(100000 * (1 - MOVIL / razon))))
            relleno.find(qn('a:blip')).addnext(rect)

    def pantalla(self, cell, fig, cm):
        par = cell.paragraphs[0]
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.paragraph_format.space_before = Pt(5)
        par.paragraph_format.space_after = Pt(2)
        self.imagen(par, (fig.xpath('./img/@src') or [None])[0], cm)
        for pie in fig.xpath('./figcaption'):
            p = cell.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(4)
            self.runs(p, pie, bold=True, size=8)

    def aire(self, pt=4):
        """El hueco entre dos bloques: Word pega las tablas seguidas."""
        p = self.dest.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = Pt(pt + 2)
        p.add_run().font.size = Pt(1)

    def cap(self, el):
        """La cabecera del capítulo: su campo de color y su número grande."""
        t = self.doc.add_table(rows=1, cols=2)
        no_borders(t)
        anchos(t, (14.2, 2.8))
        for cell in t.rows[0].cells:
            shade(cell, campo(el))
        num = el.xpath('./*[contains(@class, "cap-num")]')[0]
        with self.dentro(t.cell(0, 0)):
            for hijo in el:
                if not isinstance(hijo.tag, str) or hijo is num:
                    continue
                if hijo.tag == 'h2':
                    self.titulo(hijo, 1)
                else:
                    kicker = 'chapter-kicker' in classes(hijo)
                    p = self.para(hijo, size=8.5 if kicker else 11, bold=kicker,
                                  space_after=0 if kicker else 8)
                    p.paragraph_format.space_before = Pt(8 if kicker else 0)
        p = t.cell(0, 1).paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        self.runs(p, num, italic=True, size=40)
        p.runs[0].font.name = 'Georgia'
        sin_partir(t)
        for cell in t.rows[0].cells:
            for par in cell.paragraphs:
                par.paragraph_format.keep_with_next = True
        self.aire()

    def ficha(self, el):
        """La explicación a la izquierda y la pantalla en las dos lenguas."""
        texto = el.xpath('./*[contains(@class, "ficha-texto")]')[0]
        figs = el.xpath('.//figure')
        cm = 3.6 if 'baixa' in classes(el) else 4.1
        t = self.doc.add_table(rows=1, cols=1 + len(figs))
        no_borders(t)
        anchos(t, [17 - len(figs) * (cm + .5)] + [cm + .5] * len(figs))
        for cell in t.rows[0].cells:
            shade(cell, campo(el))
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        with self.dentro(t.cell(0, 0)):
            self.walk(texto)
        for i, fig in enumerate(figs):
            self.pantalla(t.cell(0, i + 1), fig, cm)
        sin_partir(t)
        self.aire()

    def par_suelto(self, el):
        figs = el.xpath('./figure')
        ancho = min(17 / len(figs), 5.2)
        t = self.doc.add_table(rows=1, cols=len(figs))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        no_borders(t)
        anchos(t, [ancho] * len(figs))
        for i, fig in enumerate(figs):
            self.pantalla(t.cell(0, i), fig, ancho - .45)
        sin_partir(t)
        self.aire()

    def tres(self, el):
        tarjetas = el.xpath('./*[contains(@class, "tarxeta")]')
        t = self.doc.add_table(rows=1, cols=len(tarjetas))
        no_borders(t)
        for cell, tar in zip(t.rows[0].cells, tarjetas):
            shade(cell, campo(tar))
            with self.dentro(cell):
                self.walk(tar)
        sin_partir(t)
        self.aire()

    def para(self, el, style=None, space_after=6, **kw):
        p = self.dest.add_paragraph(style=style)
        p.paragraph_format.space_after = Pt(space_after)
        self.runs(p, el, **kw)
        return p

    def text_para(self, txt, bold=False, size=None, color=None, space_after=6,
                  italic=False):
        p = self.dest.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        r = p.add_run(txt)
        r.bold, r.italic = bold, italic
        if size:
            r.font.size = Pt(size)
        if color is not None:
            r.font.color.rgb = color
        return p

    # ------------------------------------------------------------- bloques
    def table(self, el):
        rows = el.xpath('./tr | ./tbody/tr | ./thead/tr')
        if not rows:
            return
        ncols = max(len(r.xpath('./td | ./th')) for r in rows)
        t = self.doc.add_table(rows=0, cols=ncols)
        t.style = 'Table Grid'
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, tr in enumerate(rows):
            cells = tr.xpath('./td | ./th')
            row = t.add_row()
            for j in range(ncols):
                cell = row.cells[j]
                cell.paragraphs[0].paragraph_format.space_after = Pt(2)
                if j >= len(cells):
                    continue
                header = cells[j].tag == 'th'
                self.runs(cell.paragraphs[0], cells[j], bold=header,
                          color=PRIMARY if header else None, size=9.5)
                if header:
                    shade(cell, FILL_HEAD)
                elif i % 2 == 0:
                    shade(cell, FILL_ZEBRA)
        # Cada columna, según lo que lleva; las cortas no se quedan con media hoja.
        largo = [max([len(clean(c[j].text_content())) for c in
                      (r.xpath('./td | ./th') for r in rows) if j < len(c)] + [1])
                 for j in range(ncols)]
        peso = [min(max(n, 11), 60) for n in largo]
        anchos(t, [17 * n / sum(peso) for n in peso])
        lineas(t)
        sin_partir(t, entera=True)
        self.aire(8)

    def callout(self, el):
        variant = next((c for c in classes(el) if c in ('warn', 'ok', 'violet')), '')
        t = self.doc.add_table(rows=1, cols=1)
        cell = t.rows[0].cells[0]
        shade(cell, CALLOUT_FILL[variant])
        no_borders(t)
        first = True
        for child in el:
            if not isinstance(child.tag, str):
                continue
            p = cell.paragraphs[0] if first else cell.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            if 'lbl' in classes(child):
                self.runs(p, child, bold=True, color=CALLOUT_INK[variant], size=9)
            else:
                self.runs(p, child, size=10)
            first = False
        sin_partir(t)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def uc(self, el):
        head = next((c for c in el if 'uc-head' in classes(c)), None)
        if head is not None:
            slate = 'violet' in classes(head)
            t = self.doc.add_table(rows=1, cols=1)
            cell = t.rows[0].cells[0]
            shade(cell, '3D5A80' if slate else '1B4965')
            no_borders(t)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            for div in head:
                if 'id' in classes(div):
                    self.runs(p, div, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF), size=9)
                elif 'title' in classes(div):
                    p2 = cell.add_paragraph()
                    p2.paragraph_format.space_after = Pt(0)
                    self.runs(p2, div, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF), size=13)
            self.doc.add_paragraph().paragraph_format.space_after = Pt(2)
        body = next((c for c in el if 'uc-body' in classes(c)), None)
        if body is not None:
            self.walk(body)

    def uc_grid(self, el):
        pairs = []
        pending = None
        for child in el:
            cls = classes(child)
            if 'k' in cls:
                pending = child
            elif 'v' in cls and pending is not None:
                pairs.append((pending, child))
                pending = None
        if not pairs:
            return
        t = self.doc.add_table(rows=0, cols=2)
        t.style = 'Table Grid'
        for k, v in pairs:
            row = t.add_row()
            for cell, el2, bold, color in ((row.cells[0], k, True, MUTED),
                                           (row.cells[1], v, False, None)):
                p = cell.paragraphs[0]
                p.paragraph_format.space_after = Pt(1)
                self.runs(p, el2, bold=bold, color=color, size=9)
            shade(row.cells[0], FILL_ZEBRA)
        t.columns[0].width = Cm(4.2)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def flowmap(self, el):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_after = Pt(8)
        # El mapa va entre el título y el texto de su sección: si se quedaba
        # al pie con el título, la sección empezaba de verdad en la otra hoja.
        p.paragraph_format.keep_with_next = True
        parts = [clean(n.text_content()).strip() for n in el if 'node' in classes(n)]
        r = p.add_run('  →  '.join(parts))
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = PRIMARY

    def toc(self, el):
        for li in el:
            if 'section-label' in classes(li):
                self.text_para(clean(li.text_content()).strip(), bold=True,
                               size=10, color=PRIMARY, space_after=3
                               ).paragraph_format.space_before = Pt(12)
                continue
            num = li.find('.//span[@class="num"]')
            txt = li.find('.//span[@class="txt"]')
            p = self.doc.add_paragraph()
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.tab_stops.add_tab_stop(Cm(1.2))
            if num is not None:
                r = p.add_run(clean(num.text_content()).strip() + '\t')
                r.bold = True
                r.font.color.rgb = PRIMARY
            if txt is not None:
                p.add_run(clean(txt.text_content()).strip())

    def cover(self, el):
        def first(cls):
            found = el.xpath('.//*[contains(concat(" ", @class, " "), " %s ")]' % cls)
            return found[0] if found else None

        t = self.doc.add_table(rows=2, cols=3)
        no_borders(t)
        anchos(t, (5.7, 5.6, 5.7))
        arriba = t.cell(0, 0).merge(t.cell(0, 2))
        for cell in [arriba] + list(t.rows[1].cells):
            shade(cell, CAMPO['menta'])
        with self.dentro(arriba):
            p = self.dest.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            # Word no pinta SVG: Lúa sale del icono de la app.
            self.imagen(p, 'app_icon.png', 2.6)
            for cls, size, color, bold, space in (('brand', 10, PRIMARY, True, 4),
                                                  ('title', 36, INK, True, 6),
                                                  ('subtitle', 13, INK, False, 10)):
                p = self.para(first(cls), size=size, color=color, bold=bold,
                              space_after=space)
                if cls == 'title':
                    for run in p.runs:
                        run.font.name = 'Georgia'
        for cell, src in zip(t.rows[1].cells, first('pantallas').xpath('./img/@src')):
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(12)
            self.imagen(p, src, 4.3)
        self.aire(8)
        for node in el.xpath('.//p[contains(@class, "meta")]'):
            self.para(node, size=9.5, color=MUTED, space_after=8)
        figs = first('marcas').xpath('./figure')
        t = self.doc.add_table(rows=1, cols=len(figs))
        no_borders(t)
        for cell, fig in zip(t.rows[0].cells, figs):
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            self.imagen(p, fig.xpath('./img/@src')[0], 3.6, alto_cm=1.5)
            p = cell.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            self.runs(p, fig.xpath('./figcaption')[0], size=7.5, color=MUTED)

    # -------------------------------------------------------------- recorrido
    def shots(self, el):
        """Las capturas, en la misma pareja gallego/castellano que el HTML.

        Word no tiene flex: cada par va en una tabla de dos columnas sin
        bordes, que es lo que más se le parece. Sin esto las imágenes se
        perdían EN SILENCIO —el constructor no miraba los `img`— y el Word
        habría pasado el gate del manual describiendo un documento con
        capturas sin llevar ninguna.
        """
        # La nota pequeña que sigue a las capturas habla de ellas («En cada
        # pareja de imágenes…») y viaja con la última pareja. Sin esto, cuando
        # la figura llenaba la hoja, la nota caía sola en la siguiente: una
        # página con una línea.
        sig = siguiente(el)
        con_nota = (sig is not None and sig.tag == 'p'
                    and 'small' in classes(sig))
        parejas = [p for p in el.xpath('.//div[contains(@class, "pair")]')
                   if p.xpath('./figure')]
        for n, pair in enumerate(parejas):
            figuras = pair.xpath('./figure')
            table = self.doc.add_table(rows=1, cols=len(figuras))
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            no_borders(table)
            for i, fig in enumerate(figuras):
                cell = table.cell(0, i)
                cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                src = (fig.xpath('./img/@src') or [None])[0]
                ruta = os.path.join(DOCS, src) if src else None
                if ruta and os.path.exists(ruta):
                    # Manda la ALTURA. Estas capturas son pantallas de móvil, muy
                    # altas: a 6,4 cm de ancho una de ellas mide 34 cm de alto y
                    # se sale de la hoja. Se escala por lo que no cabe.
                    im = DocxImage.from_file(ruta)
                    ancho, alto = Cm(6.4), int(Cm(6.4) * im.px_height / im.px_width)
                    if alto > Cm(15.5):
                        alto = Cm(15.5)
                        ancho = int(Cm(15.5) * im.px_width / im.px_height)
                    cell.paragraphs[0].add_run().add_picture(
                        ruta, width=ancho, height=alto)
                else:
                    # Nunca en silencio: si falta el PNG hay que verlo.
                    raise SystemExit(
                        'build-docx: falta la captura %s. El Word no puede '
                        'salir sin ella.' % (src or '(sin src)'))
                pie = fig.xpath('./figcaption')
                if pie:
                    par = cell.add_paragraph()
                    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    par.paragraph_format.space_after = Pt(8)
                    run = par.add_run(clean(pie[0].text_content()).strip())
                    run.font.size = Pt(8.5)
                    run.font.color.rgb = MUTED
            separador = self.doc.add_paragraph()
            separador.paragraph_format.space_after = Pt(4)
            if con_nota and n == len(parejas) - 1:
                # Aquí se ata con «mantener con el siguiente» en cada párrafo
                # y no con w:cantSplit: con los dos, LibreOffice deja de
                # llevar la tabla con lo que sigue y la nota vuelve a caer
                # sola en la hoja siguiente.
                for celda in table.rows[0].cells:
                    for par in celda.paragraphs:
                        par.paragraph_format.keep_with_next = True
                separador.paragraph_format.keep_with_next = True
            else:
                sin_partir(table)

    def walk(self, root):
        for el in root:
            if not isinstance(el.tag, str):
                continue  # comentarios
            cls = classes(el)
            tag = el.tag

            if 'cover' in cls:
                self.cover(el)
            elif 'cap' in cls:
                self.cap(el)
            elif 'ficha' in cls:
                self.ficha(el)
            elif 'tres' in cls:
                self.tres(el)
            elif 'pair' in cls:
                self.par_suelto(el)
            elif 'lbl' in cls:
                self.para(el, bold=True, color=PRIMARY, space_after=2
                          ).paragraph_format.keep_with_next = True
            elif 'chapter-kicker' in cls:
                self.text_para(clean(el.text_content()).strip().upper(),
                               bold=True, size=8.5, color=PRIMARY, space_after=1)
            elif tag == 'h2':
                self.titulo(el, 1)
            elif tag == 'h3':
                self.titulo(el, 2)
            elif tag == 'h4':
                self.titulo(el, 3)
            elif 'toc' in cls:
                self.toc(el)
            elif 'shots' in cls:
                self.shots(el)
            elif 'flowmap' in cls:
                self.flowmap(el)
            elif 'callout' in cls:
                self.callout(el)
            elif 'uc-grid' in cls:
                self.uc_grid(el)
            elif 'uc' in cls:
                self.uc(el)
            elif 'footer-note' in cls:
                self.para(el, size=8.5, color=MUTED, italic=True, space_after=2)
            elif tag == 'table':
                self.table(el)
            elif tag == 'p':
                small = 'small' in cls
                p = self.para(el, size=9 if small else None,
                              color=MUTED if 'muted' in cls else None)
                # El párrafo que presenta una tabla («Las otras tres
                # pestañas:») va con ella. La tabla no se parte, y cuando
                # pasa entera a la hoja siguiente su entrada no puede
                # quedarse sola al pie de la anterior.
                sig = siguiente(el)
                if sig is not None and sig.tag == 'table':
                    p.paragraph_format.keep_with_next = True
            elif tag in ('ul', 'ol'):
                style = 'List Number' if tag == 'ol' else 'List Bullet'
                num_id = numeracion_nueva(self.doc) if tag == 'ol' else None
                for li in el:
                    if not isinstance(li.tag, str):
                        continue
                    nested = [c for c in li if isinstance(c.tag, str)
                              and c.tag in ('ul', 'ol')]
                    p = self.dest.add_paragraph(style=style)
                    if num_id is not None:
                        numerar(p, num_id)
                    p.paragraph_format.space_after = Pt(2)
                    self.runs(p, li)
                    for sub in nested:
                        for subli in sub:
                            sp = self.dest.add_paragraph(style=style)
                            if num_id is not None:
                                numerar(sp, num_id)
                            sp.paragraph_format.left_indent = Cm(1.6)
                            sp.paragraph_format.space_after = Pt(1)
                            self.runs(sp, subli)
            elif tag == 'section':
                # El salto va como «salto antes» del primer párrafo de la
                # sección, no como un párrafo con un salto dentro: cuando la
                # sección anterior llena justo su página, ese párrafo caía
                # solo en la siguiente y dejaba una página en blanco.
                cuerpo = self.doc.element.body
                antes = len(cuerpo)
                self.walk(el)
                nuevos = [e for e in cuerpo[max(antes - 1, 0):]
                          if e.tag in (qn('w:p'), qn('w:tbl'))]
                if nuevos and ('page-break' in cls or 'indice' in cls):
                    # El capítulo abre con una tabla: el salto va en su
                    # primer párrafo, que está dentro de la celda.
                    p = next(nuevos[0].iter(qn('w:p')))
                    Paragraph(p, None).paragraph_format.page_break_before = True
            elif tag == 'img':
                raise SystemExit('build-docx: imagen sin sitio en el Word: %s'
                                 % el.get('src'))
            elif tag in ('div', 'figure'):
                self.walk(el)


def build():
    doc = Document()
    doc.core_properties.title = 'Descubre con Lúa · Manual de uso'
    doc.core_properties.author = 'Descubre con Lúa'
    doc.core_properties.language = 'es-ES'

    # La plantilla de python-docx trae <w:zoom> sin el atributo w:percent, que
    # el esquema exige. Sale en la validación XSD, así que se completa aquí.
    zoom = doc.settings.element.find(qn('w:zoom'))
    if zoom is not None and zoom.get(qn('w:percent')) is None:
        zoom.set(qn('w:percent'), '100')

    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.0)
    sec.top_margin, sec.bottom_margin = Cm(1.6), Cm(1.6)

    normal = doc.styles['Normal']
    normal.font.name = 'Calibri'
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = INK
    normal.paragraph_format.space_after = Pt(6)
    normal.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')

    for name, size, color, before in (('Heading 1', 22, INK, 0),
                                      ('Heading 2', 14, INK, 10),
                                      ('Heading 3', 12, INK, 6)):
        st = doc.styles[name]
        st.font.name = 'Georgia'
        for atributo in ('asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme'):
            st.element.rPr.rFonts.attrib.pop(qn('w:' + atributo), None)
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = color
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(5)

    html = lxml.html.parse(SRC).getroot()
    b = Builder(doc)
    b.walk(html.find('body'))
    doc.save(OUT)
    write_stamp('docx')
    print('escrito %s' % os.path.relpath(OUT, ROOT))


if __name__ == '__main__':
    build()
