# -*- coding: utf-8 -*-
"""Convierte el PMI v5.1 (.docx) en la página APA 7 que muestra la app.

Uso: python3 docx_a_apa7.py PMI.docx pagina_actual.html salida.html
Reutiliza el bloque <style> de la página actual y arma portada + cuerpo
recorriendo párrafos y tablas en el orden del documento.
"""
import re
import sys
from html import escape

import docx
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

src, old_html, out = sys.argv[1:4]
d = docx.Document(src)
css = re.search(r"<style>.*?</style>", open(old_html, encoding="utf-8").read(), re.S).group(0)
css = css.replace("</style>", """
    table.apa-table td.gantt-on { background: #8EA9DB; }
    table.apa-table td.gantt-hito { background: #F4CCCC; font-weight: bold; text-align: center; }
    table.apa-table td.gantt-cell { text-align: center; padding: 2px; }
    table.apa-table.gantt td:first-child { min-width: 7.5cm; }
    .cover-page p { text-indent: 0 !important; text-align: center !important; }
  </style>""")

# --- numeración de listas (ordenada o con viñetas) ---------------------------
num_fmt = {}
try:
    numbering = d.part.numbering_part.element
    abs_fmt = {}
    for a in numbering.findall(qn("w:abstractNum")):
        lvl = a.find(qn("w:lvl"))
        f = lvl.find(qn("w:numFmt")) if lvl is not None else None
        abs_fmt[a.get(qn("w:abstractNumId"))] = f.get(qn("w:val")) if f is not None else "bullet"
    for n in numbering.findall(qn("w:num")):
        num_fmt[n.get(qn("w:numId"))] = abs_fmt.get(n.find(qn("w:abstractNumId")).get(qn("w:val")), "bullet")
except Exception:
    pass


def list_kind(p):
    pPr = p._p.pPr
    numPr = pPr.find(qn("w:numPr")) if pPr is not None else None
    if numPr is None:
        return None
    nid = numPr.find(qn("w:numId")).get(qn("w:val"))
    return "ol" if num_fmt.get(nid, "bullet") not in ("bullet", "none") else "ul"


def runs_html(p):
    out = []
    for r in p.runs:
        t = escape(r.text)
        if not t:
            continue
        if r.bold:
            t = f"<strong>{t}</strong>"
        if r.italic:
            t = f"<em>{t}</em>"
        out.append(t)
    html = "".join(out)
    return html.replace("</strong><strong>", "").replace("</em><em>", "")


def all_bold(p):
    rs = [r for r in p.runs if r.text.strip()]
    return bool(rs) and all(r.bold for r in rs)


def all_italic(p):
    rs = [r for r in p.runs if r.text.strip()]
    return bool(rs) and all(r.italic for r in rs)


def cell_fill(tc):
    pr = tc.tcPr
    s = pr.find(qn("w:shd")) if pr is not None else None
    return s.get(qn("w:fill")) if s is not None else None


def table_html(t: Table, gantt=False):
    rows = t._tbl.findall(qn("w:tr"))
    h = ['<table class="apa-table gantt">' if gantt else '<table class="apa-table">']
    for i, tr in enumerate(rows):
        cells = []
        for tc in tr.findall(qn("w:tc")):
            pr = tc.tcPr
            span = 1
            if pr is not None and pr.find(qn("w:gridSpan")) is not None:
                span = int(pr.find(qn("w:gridSpan")).get(qn("w:val")))
            paras = [Paragraph(p, t) for p in tc.findall(qn("w:p"))]
            body = "<br>".join(x for x in (runs_html(p) for p in paras) if x)
            cells.append((tc, span, body, paras))
        first_txt = re.sub("<[^>]+>", "", cells[0][2]) if cells else ""
        cls = ""
        if i > 0 and re.match(r"(Subtotal)", first_txt):
            cls = ' class="subtotal-row"'
        elif i > 0 and re.match(r"Total", first_txt):
            cls = ' class="total-row"'
        tag = "th" if i == 0 else "td"
        if i == 0:
            h.append("<thead>")
        elif i == 1:
            h.append("<tbody>")
        h.append(f"<tr{cls}>")
        for j, (tc, span, body, _) in enumerate(cells):
            attrs = f' colspan="{span}"' if span > 1 else ""
            if gantt and i > 0 and 0 < j < len(cells) - 1:
                f = cell_fill(tc)
                k = "gantt-on" if f == "8EA9DB" else "gantt-hito" if f == "F4CCCC" else ""
                attrs += f' class="gantt-cell {k}"'
            elif tag == "td" and re.fullmatch(r"[-+x>=<\d.,%\s()pp]+", re.sub("<[^>]+>", "", body) or "a"):
                attrs += ' class="num-col"'
            h.append(f"<{tag}{attrs}>{body}</{tag}>")
        h.append("</tr>")
        if i == 0:
            h.append("</thead>")
    h.append("</tbody></table>")
    return "\n".join(h)


# --- recorrido del cuerpo -----------------------------------------------------
items = []
for el in d.element.body.iterchildren():
    if el.tag == qn("w:p"):
        items.append(Paragraph(el, d))
    elif el.tag == qn("w:tbl"):
        items.append(Table(el, d))

start = next(i for i, x in enumerate(items) if isinstance(x, Paragraph) and x.text.strip() == "1. Tema a abordar")
body = []
open_list = None
in_biblio = False
table_open = False
pending_title = False
current_table_num = 0


def close_list():
    global open_list
    if open_list:
        body.append(f"</{open_list}>")
        open_list = None


H3 = re.compile(r"^(\d+\.\d+|\d+\.[a-z])\s")
H2 = re.compile(r"^\d+\.\s")

for x in items[start:]:
    if isinstance(x, Table):
        close_list()
        body.append(table_html(x, gantt=(current_table_num == 19)))
        continue
    txt = x.text.strip()
    if not txt:
        continue
    kind = list_kind(x) if x.style.name == "List Paragraph" else None
    if kind:
        if open_list != kind:
            close_list()
            body.append(f'<{kind} class="apa-list">')
            open_list = kind
        body.append(f"<li>{runs_html(x)}</li>")
        continue
    close_list()
    centered = x.alignment == 1
    if table_open and txt.startswith("Nota."):
        body.append(f'<p class="apa-table-note">{runs_html(x)}</p></div>')
        table_open = False
        continue
    if table_open and not pending_title and not txt.startswith("Nota."):
        body.append("</div>")
        table_open = False
    if pending_title:
        body.append(f'<p class="apa-table-title">{runs_html(x)}</p>')
        pending_title = False
        continue
    m = re.fullmatch(r"Tabla (\d+)", txt)
    if m and all_bold(x):
        current_table_num = int(m.group(1))
        body.append(f'<div class="apa-table-block"><p class="apa-table-num">{escape(txt)}</p>')
        table_open = True
        pending_title = True
        continue
    if all_bold(x) and centered and H2.match(txt):
        in_biblio = txt.startswith("9.")
        body.append(f'<h2 class="apa-level-1">{escape(txt)}</h2>')
        continue
    if all_bold(x) and centered:
        body.append(f'<p class="centered-bold">{escape(txt)}</p>')
        continue
    if all_bold(x) and H3.match(txt):
        body.append(f'<h3 class="apa-level-2">{escape(txt)}</h3>')
        continue
    if all_bold(x) and len(txt) < 90:
        body.append(f'<h4 class="apa-level-3">{escape(txt)}</h4>')
        continue
    if in_biblio:
        body.append(f'<p class="apa-bib-item">{runs_html(x)}</p>')
        continue
    body.append(f"<p>{runs_html(x)}</p>")
close_list()
if table_open:
    body.append("</div>")

cover = """
    <div class="cover-page">
      <div>
        <img src="img/logo_tucuman.png" alt="Ministerio de Educación de Tucumán" class="cover-logo">
        <p class="cover-ministry">Ministerio de Educación de Tucumán</p>
        <p class="cover-res"><em>Res. Min. N.º 1400/5 MEd</em></p>
        <hr class="cover-rule">
      </div>
      <div>
        <p class="cover-header-iset">Proyecto de Mejora en la ETP - ISET</p>
        <p class="cover-subject">Práctica II: Proyectos de Mejora en la Educación Técnico Profesional</p>
        <p class="cover-tfi">Trabajo Final Integrador</p>
        <p class="cover-tfi" style="font-size: 10pt; margin-top: 2px;">Proyecto de Mejora Institucional (PMI)</p>
        <h1 class="cover-title">Fortalecimiento y sistematización de las Prácticas Profesionalizantes</h1>
        <p class="cover-subtitle">en la Escuela Agrotécnica Mariano Ramos</p>
      </div>
      <div>
        <hr class="cover-rule">
        <p class="cover-section-label">Integrantes</p>
        <p class="cover-names">María Milagro Gálvez Palermo<br>Lucas Ramiro García Martínez<br>Rodolfo Aldo Rodríguez<br>Ricardo Darío Toloza<br>Andrés Gustavo Inga</p>
        <p class="cover-section-label">Docentes</p>
        <p class="cover-names" style="margin-bottom: 6px;">Prof. Federico Ysla · Prof. Noelia Mercado</p>
        <div class="cover-meta-box">
          <strong>Escuela asociada:</strong> Escuela Agrotécnica Mariano Ramos (CUE 900063400 / ID DETyFP ESC-11)<br>
          <strong>Domicilio:</strong> 24 de Septiembre S/N.°, La Ramada, Depto. Burruyacú, Tucumán (Circuito I)<br>
          <strong>Orientación:</strong> Técnico en Producción Agropecuaria (Res. Min. N.º 106/5) · <strong>Directora:</strong> Prof. María Paula Orse<br>
          <strong>Implementación prevista:</strong> ciclo lectivo 2027 · <strong>Cohorte:</strong> 2026
        </div>
        <hr class="cover-rule">
        <p class="cover-footer">San Miguel de Tucumán, noviembre de 2026</p>
      </div>
    </div>
"""

page = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Proyecto de Mejora en la ETP - ISET | PMI Escuela Agrotécnica Mariano Ramos (v5.1)</title>
  {css}
</head>
<body>
  <div class="page-container">
{cover}
{chr(10).join(body)}
  </div>
</body>
</html>
"""
open(out, "w", encoding="utf-8").write(page)
print("ok", out, len(page), "tablas:", page.count('<table class="apa-table'))
