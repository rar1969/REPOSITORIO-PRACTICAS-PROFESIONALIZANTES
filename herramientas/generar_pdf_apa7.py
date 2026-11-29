# -*- coding: utf-8 -*-
"""
Motor nativo en Python puro (sin dependencias externas salvo Pillow) para generar
PMI_Mariano_Ramos_Practica_II_v4_Mejorado.pdf con formato académico APA 7.ª edición:
- Tamaño A4 (595.28 x 841.89 pt), márgenes de 2,54 cm (72 pt) en los 4 lados
- Numeración de página en extremo superior derecho (APA 7)
- Portada institucional con logo del Ministerio de Educación de Tucumán
- Tipografía Times-Roman, Times-Bold y Times-Italic 12 pt, interlineado doble (24 pt)
- Sangría de primera línea de 1,27 cm (36 pt) en párrafos de texto
- Tablas APA 7 con filetes horizontales superior, de encabezado e inferior, título en cursiva y Nota.
- Bibliografía con sangría francesa de 1,27 cm (36 pt)
"""

import zlib
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
PDF_OUT = BASE_DIR / "PMI_Mariano_Ramos_Practica_II_Mejorado.pdf"
PDF_OUT_V4 = BASE_DIR / "PMI_Mariano_Ramos_Practica_II_v4_Mejorado.pdf"
LOGO_PATH = BASE_DIR / "img" / "logo_tucuman.png"

# Anchos exactos AFM (Adobe Font Metrics) de Times-Roman / Times-Bold / Times-Italic en 1/1000 em
TIMES_ROMAN_W = {
    ' ': 250, '!': 333, '"': 408, '#': 500, '$': 500, '%': 833, '&': 778, "'": 333,
    '(': 333, ')': 333, '*': 500, '+': 564, ',': 250, '-': 333, '.': 250, '/': 278,
    '0': 500, '1': 500, '2': 500, '3': 500, '4': 500, '5': 500, '6': 500, '7': 500,
    '8': 500, '9': 500, ':': 278, ';': 278, '<': 564, '=': 564, '>': 564, '?': 444,
    '@': 921, 'A': 722, 'B': 667, 'C': 667, 'D': 722, 'E': 611, 'F': 556, 'G': 722,
    'H': 722, 'I': 333, 'J': 389, 'K': 722, 'L': 611, 'M': 889, 'N': 722, 'O': 722,
    'P': 556, 'Q': 722, 'R': 667, 'S': 556, 'T': 611, 'U': 722, 'V': 722, 'W': 944,
    'X': 722, 'Y': 722, 'Z': 611, '[': 333, '\\': 278, ']': 333, '_': 500,
    'a': 444, 'b': 500, 'c': 444, 'd': 500, 'e': 444, 'f': 333, 'g': 500, 'h': 500,
    'i': 278, 'j': 278, 'k': 500, 'l': 278, 'm': 778, 'n': 500, 'o': 500, 'p': 500,
    'q': 500, 'r': 333, 's': 389, 't': 278, 'u': 500, 'v': 500, 'w': 722, 'x': 500,
    'y': 500, 'z': 444, 'á': 444, 'é': 444, 'í': 278, 'ó': 500, 'ú': 500, 'ñ': 500,
    'ü': 500, 'Á': 722, 'É': 611, 'Í': 333, 'Ó': 722, 'Ú': 722, 'Ñ': 722, 'Ü': 722,
    '«': 500, '»': 500, '¿': 444, '¡': 333, 'º': 310, '°': 400, '•': 350, '·': 250,
}

TIMES_BOLD_W = {
    ' ': 250, '!': 333, '"': 555, '#': 500, '$': 500, '%': 1000, '&': 833, "'": 333,
    '(': 333, ')': 333, '*': 500, '+': 570, ',': 250, '-': 333, '.': 250, '/': 278,
    '0': 500, '1': 500, '2': 500, '3': 500, '4': 500, '5': 500, '6': 500, '7': 500,
    '8': 500, '9': 500, ':': 333, ';': 333, '<': 570, '=': 570, '>': 570, '?': 500,
    '@': 930, 'A': 722, 'B': 667, 'C': 722, 'D': 722, 'E': 667, 'F': 611, 'G': 778,
    'H': 778, 'I': 389, 'J': 500, 'K': 778, 'L': 667, 'M': 944, 'N': 722, 'O': 778,
    'P': 611, 'Q': 778, 'R': 722, 'S': 556, 'T': 667, 'U': 722, 'V': 722, 'W': 1000,
    'X': 722, 'Y': 722, 'Z': 667, '[': 333, '\\': 278, ']': 333, '_': 500,
    'a': 500, 'b': 556, 'c': 444, 'd': 556, 'e': 444, 'f': 333, 'g': 500, 'h': 556,
    'i': 278, 'j': 333, 'k': 556, 'l': 278, 'm': 833, 'n': 556, 'o': 500, 'p': 556,
    'q': 556, 'r': 444, 's': 389, 't': 333, 'u': 556, 'v': 500, 'w': 722, 'x': 500,
    'y': 500, 'z': 444, 'á': 500, 'é': 444, 'í': 278, 'ó': 500, 'ú': 556, 'ñ': 556,
    'ü': 556, 'Á': 722, 'É': 667, 'Í': 389, 'Ó': 778, 'Ú': 722, 'Ñ': 722, 'Ü': 722,
    '«': 500, '»': 500, '¿': 500, '¡': 333, 'º': 330, '°': 400, '•': 350, '·': 250,
}

TIMES_ITALIC_W = {
    **TIMES_ROMAN_W,
    'a': 500, 'f': 278, 'g': 500, 'r': 389, 'v': 444, 'w': 667, 'x': 444, 'y': 444, 'z': 389,
    'á': 500, 'N': 667, 'O': 722,
}


def char_width_em(ch, fkey="F1"):
    if fkey in ("F2", "F4", "F6"):
        return TIMES_BOLD_W.get(ch, 500) / 1000.0
    if fkey == "F3":
        return TIMES_ITALIC_W.get(ch, 480) / 1000.0
    return TIMES_ROMAN_W.get(ch, 480) / 1000.0


def measure_text(text, font_size, fkey="F1"):
    return sum(char_width_em(c, fkey) for c in text) * font_size


def wrap_spans(spans, max_width, font_size, first_line_indent=0.0, hanging_indent=0.0):
    words = []
    for fkey, txt in spans:
        parts = txt.split(' ')
        for idx, p in enumerate(parts):
            if p:
                words.append((fkey, p, measure_text(p, font_size, fkey)))
            if idx < len(parts) - 1:
                words.append((fkey, ' ', measure_text(' ', font_size, fkey)))

    lines = []
    curr_indent = first_line_indent
    curr_line = []
    curr_w = 0.0
    avail = max_width - curr_indent

    i = 0
    while i < len(words):
        fkey, tok, w = words[i]
        if tok == ' ' and not curr_line:
            i += 1
            continue
        if curr_w + w <= avail or not curr_line:
            if w > avail and not curr_line:
                chunk = ""
                for ch in tok:
                    cw = char_width_em(ch, fkey) * font_size
                    if measure_text(chunk, font_size, fkey) + cw > avail and chunk:
                        lines.append((curr_indent, [(fkey, chunk)]))
                        curr_indent = hanging_indent
                        avail = max_width - curr_indent
                        chunk = ch
                    else:
                        chunk += ch
                if chunk:
                    curr_line.append((fkey, chunk))
                    curr_w = measure_text(chunk, font_size, fkey)
                i += 1
            else:
                curr_line.append((fkey, tok))
                curr_w += w
                i += 1
        else:
            if curr_line and curr_line[-1][1] == ' ':
                curr_line.pop()
            lines.append((curr_indent, curr_line))
            curr_indent = hanging_indent
            avail = max_width - curr_indent
            curr_line = []
            curr_w = 0.0

    if curr_line:
        if curr_line[-1][1] == ' ':
            curr_line.pop()
        if curr_line:
            lines.append((curr_indent, curr_line))

    return lines


def pdf_escape_win1252(s):
    s = (s.replace("−", "-")
          .replace("–", "-")
          .replace("—", "--")
          .replace("×", "x")
          .replace("≥", ">=")
          .replace("≤", "<="))
    b = s.encode("cp1252", errors="replace")
    out = bytearray()
    for byte in b:
        if byte in (40, 41, 92):
            out.append(92)
            out.append(byte)
        elif 32 <= byte <= 126:
            out.append(byte)
        else:
            out.extend(f"\\{byte:03o}".encode("ascii"))
    return out.decode("ascii")


class APA7PDFBuilder:
    def __init__(self):
        self.page_w = 595.28
        self.page_h = 841.89
        self.margin = 72.0  # 2.54 cm
        self.content_w = self.page_w - 2 * self.margin
        self.pages = []
        self.curr_cmds = []
        self.y = self.page_h - self.margin
        self.has_logo = False
        self.logo_w = 0
        self.logo_h = 0
        self.logo_rgb_compressed = b""
        self._prepare_logo()

    def _prepare_logo(self):
        if LOGO_PATH.exists():
            im = Image.open(LOGO_PATH).convert("RGBA")
            bg = Image.new("RGB", im.size, (255, 255, 255))
            bg.paste(im, mask=im.split()[3])
            self.logo_w, self.logo_h = bg.size
            self.logo_rgb_compressed = zlib.compress(bg.tobytes())
            self.has_logo = True

    def new_page(self):
        if self.curr_cmds:
            self.pages.append("\n".join(self.curr_cmds))
        self.curr_cmds = []
        self.y = self.page_h - self.margin
        page_num = len(self.pages) + 1
        num_str = str(page_num)
        nw = measure_text(num_str, 12, "F1")
        px = self.page_w - self.margin - nw
        py = self.page_h - 42.0
        self.curr_cmds.append(f"BT /F1 12 Tf 0 0 0 rg {px:.2f} {py:.2f} Td ({num_str}) Tj ET")

    def ensure_space(self, needed_h):
        if self.y - needed_h < self.margin:
            self.new_page()

    def draw_rule(self, y_pos, thickness=1.0, color=(0.11, 0.21, 0.36)):
        r, g, b = color
        self.curr_cmds.append(
            f"{thickness:.2f} w {r:.3f} {g:.3f} {b:.3f} RG "
            f"{self.margin:.2f} {y_pos:.2f} m {self.page_w - self.margin:.2f} {y_pos:.2f} l S 0 0 0 RG"
        )

    def draw_filled_circle(self, cx, cy, r=2.3):
        # Aproximación Bézier de círculo relleno
        k = 0.55228475 * r
        self.curr_cmds.append(
            f"0 0 0 rg {cx + r:.2f} {cy:.2f} m "
            f"{cx + r:.2f} {cy + k:.2f} {cx + k:.2f} {cy + r:.2f} {cx:.2f} {cy + r:.2f} c "
            f"{cx - k:.2f} {cy + r:.2f} {cx - r:.2f} {cy + k:.2f} {cx - r:.2f} {cy:.2f} c "
            f"{cx - r:.2f} {cy - k:.2f} {cx - k:.2f} {cy - r:.2f} {cx:.2f} {cy - r:.2f} c "
            f"{cx + k:.2f} {cy - r:.2f} {cx + r:.2f} {cy - k:.2f} {cx + r:.2f} {cy:.2f} c f"
        )

    def add_centered_line(self, text, font_key="F1", font_size=12, line_h=20, color=(0, 0, 0), space_after=0):
        self.ensure_space(line_h + space_after)
        lines = wrap_spans([(font_key, text)], self.content_w, font_size)
        r, g, b = color
        for _, spans in lines:
            self.ensure_space(line_h)
            full_txt = "".join(t for _, t in spans)
            tw = measure_text(full_txt, font_size, font_key)
            x = self.margin + max(0.0, (self.content_w - tw) / 2.0)
            self.curr_cmds.append(
                f"BT /{font_key} {font_size} Tf {r:.3f} {g:.3f} {b:.3f} rg "
                f"{x:.2f} {self.y:.2f} Td ({pdf_escape_win1252(full_txt)}) Tj ET"
            )
            self.y -= line_h
        self.y -= space_after

    def add_paragraph(self, spans, font_size=12, line_h=24, first_indent=36.0, hanging_indent=0.0, space_before=0.0, space_after=0.0):
        if isinstance(spans, str):
            spans = [("F1", spans)]
        self.y -= space_before
        lines = wrap_spans(spans, self.content_w, font_size, first_indent, hanging_indent)
        for indent, l_spans in lines:
            self.ensure_space(line_h)
            merged = []
            for fk, tk in l_spans:
                if merged and merged[-1][0] == fk:
                    merged[-1] = (fk, merged[-1][1] + tk)
                else:
                    merged.append((fk, tk))
            x = self.margin + indent
            for fk, tk in merged:
                self.curr_cmds.append(
                    f"BT /{fk} {font_size} Tf 0 0 0 rg {x:.2f} {self.y:.2f} Td ({pdf_escape_win1252(tk)}) Tj ET"
                )
                x += measure_text(tk, font_size, fk)
            self.y -= line_h
        self.y -= space_after

    def add_heading_1(self, title):
        self.ensure_space(56)
        self.y -= 10
        self.add_centered_line(title, font_key="F2", font_size=12, line_h=24, space_after=4)

    def add_heading_2(self, title):
        self.ensure_space(48)
        self.y -= 8
        self.add_paragraph([("F2", title)], font_size=12, line_h=24, first_indent=0.0, space_after=2)

    def add_bullet(self, bold_prefix, text):
        spans = [("F1", "•  ")]
        if bold_prefix:
            spans.append(("F2", bold_prefix + " "))
        spans.append(("F1", text))
        self.add_paragraph(spans, font_size=12, line_h=24, first_indent=18.0, hanging_indent=30.0)

    def add_numbered(self, num_label, bold_prefix, text):
        spans = [("F1", f"{num_label}.  ")]
        if bold_prefix:
            spans.append(("F2", bold_prefix + " "))
        spans.append(("F1", text))
        self.add_paragraph(spans, font_size=12, line_h=24, first_indent=18.0, hanging_indent=30.0)

    def add_apa_table(self, num_label, title, headers, col_ratios, rows, note, bold_last_row=False):
        self.ensure_space(135)
        self.y -= 6
        self.add_paragraph([("F2", num_label)], font_size=11.5, line_h=18, first_indent=0.0)
        self.add_paragraph([("F3", title)], font_size=11.5, line_h=18, first_indent=0.0, space_after=4)

        col_widths = [r * self.content_w for r in col_ratios]
        font_sz = 9.5
        row_lh = 12.5

        top_y = self.y + 8
        self.draw_rule(top_y, thickness=1.2, color=(0, 0, 0))

        header_wrapped = []
        max_h_lines = 1
        for c_idx, h_text in enumerate(headers):
            w_lines = wrap_spans([("F2", h_text)], col_widths[c_idx] - 6, font_sz)
            header_wrapped.append(w_lines)
            if len(w_lines) > max_h_lines:
                max_h_lines = len(w_lines)

        for l_idx in range(max_h_lines):
            cx = self.margin
            for c_idx, w_lines in enumerate(header_wrapped):
                if l_idx < len(w_lines):
                    txt = "".join(t for _, t in w_lines[l_idx][1])
                    self.curr_cmds.append(
                        f"BT /F2 {font_sz} Tf 0 0 0 rg {cx + 3:.2f} {self.y:.2f} Td ({pdf_escape_win1252(txt)}) Tj ET"
                    )
                cx += col_widths[c_idx]
            self.y -= row_lh

        self.draw_rule(self.y + 7, thickness=0.75, color=(0, 0, 0))
        self.y -= 4

        for r_idx, row in enumerate(rows):
            is_bold_row = (bold_last_row and r_idx == len(rows) - 1) or (str(row[0]).startswith("Subtotal") or str(row[0]).startswith("Total"))
            fk = "F2" if is_bold_row else "F1"

            cell_wrapped = []
            max_r_lines = 1
            for c_idx, cell_val in enumerate(row):
                w_lines = wrap_spans([(fk, str(cell_val))], col_widths[c_idx] - 6, font_sz)
                cell_wrapped.append(w_lines)
                if len(w_lines) > max_r_lines:
                    max_r_lines = len(w_lines)

            needed_row_h = max_r_lines * row_lh + 6
            if self.y - needed_row_h < self.margin:
                self.draw_rule(self.y + 7, thickness=0.75, color=(0, 0, 0))
                self.new_page()
                self.draw_rule(self.y + 8, thickness=1.0, color=(0, 0, 0))

            if str(row[0]).startswith("Subtotal") or str(row[0]).startswith("Total"):
                self.draw_rule(self.y + 8, thickness=0.5, color=(0, 0, 0))

            for l_idx in range(max_r_lines):
                cx = self.margin
                for c_idx, w_lines in enumerate(cell_wrapped):
                    if l_idx < len(w_lines):
                        txt = "".join(t for _, t in w_lines[l_idx][1])
                        if txt.strip() == "●":
                            self.draw_filled_circle(cx + col_widths[c_idx] * 0.35, self.y + 3.0, r=2.4)
                        else:
                            self.curr_cmds.append(
                                f"BT /{fk} {font_sz} Tf 0 0 0 rg {cx + 3:.2f} {self.y:.2f} Td ({pdf_escape_win1252(txt)}) Tj ET"
                            )
                    cx += col_widths[c_idx]
                self.y -= row_lh
            self.y -= 2.5

        self.draw_rule(self.y + 7, thickness=1.2, color=(0, 0, 0))
        self.y -= 6

        if "●" in note:
            parts = note.split("●")
            self.add_paragraph([("F3", "Nota. "), ("F1", parts[0] + "Circulo relleno" + parts[1])], font_size=9.5, line_h=14.5, first_indent=0.0, space_after=10)
        else:
            self.add_paragraph([("F3", "Nota. "), ("F1", note)], font_size=9.5, line_h=14.5, first_indent=0.0, space_after=10)

    def build_cover_page(self):
        self.new_page()
        if self.has_logo:
            disp_w = 185.0
            disp_h = disp_w * (self.logo_h / self.logo_w)
            lx = (self.page_w - disp_w) / 2.0
            ly = self.y - disp_h + 6
            self.curr_cmds.append(f"q {disp_w:.2f} 0 0 {disp_h:.2f} {lx:.2f} {ly:.2f} cm /ImLogo Do Q")
            self.y = ly - 16

        self.add_centered_line("MINISTERIO DE EDUCACIÓN DE TUCUMÁN", font_key="F6", font_size=11, line_h=16, color=(0.11, 0.21, 0.36))
        self.add_centered_line("Res. Min. N.º 1400/5 MEd", font_key="F3", font_size=10, line_h=15, color=(0.35, 0.40, 0.46), space_after=8)
        self.draw_rule(self.y + 6, thickness=1.5)
        self.y -= 14

        self.add_centered_line("PROYECTO DE MEJORA EN LA ETP - ISET", font_key="F6", font_size=11.5, line_h=18, color=(0.11, 0.26, 0.20))
        self.add_centered_line("Práctica II: Proyectos de Mejora en la Educación Técnico Profesional", font_key="F6", font_size=12.5, line_h=18, space_after=12)

        self.add_centered_line("TRABAJO FINAL INTEGRADOR", font_key="F6", font_size=11.5, line_h=17, color=(0.11, 0.21, 0.36))
        self.add_centered_line("PROYECTO DE MEJORA INSTITUCIONAL (PMI)", font_key="F6", font_size=10.5, line_h=16, color=(0.11, 0.21, 0.36), space_after=12)

        self.add_centered_line("Fortalecimiento y sistematización de las", font_key="F6", font_size=19, line_h=24)
        self.add_centered_line("Prácticas Profesionalizantes", font_key="F6", font_size=19, line_h=24, space_after=4)
        self.add_centered_line("en la Escuela Agrotécnica Mariano Ramos", font_key="F6", font_size=13.5, line_h=20, color=(0.28, 0.32, 0.36), space_after=12)

        self.draw_rule(self.y + 6, thickness=1.5)
        self.y -= 14

        self.add_centered_line("INTEGRANTES", font_key="F6", font_size=9.5, line_h=15, color=(0.11, 0.21, 0.36))
        for member in [
            "María Milagro Gálvez Palermo",
            "Lucas Ramiro García Martínez",
            "Rodolfo Aldo Rodríguez",
            "Ricardo Darío Toloza",
            "Andrés Gustavo Inga",
        ]:
            self.add_centered_line(member, font_key="F5", font_size=11, line_h=15.5)

        self.y -= 8
        self.add_centered_line("DOCENTES", font_key="F6", font_size=9.5, line_h=15, color=(0.11, 0.21, 0.36))
        self.add_centered_line("Prof. Federico Ysla  ·  Prof. Noelia Mercado", font_key="F5", font_size=11, line_h=16, space_after=10)

        self.add_centered_line("Escuela asociada: Escuela Agrotécnica Mariano Ramos (CUE 900063400 / ID DETyFP ESC-11)", font_key="F5", font_size=9.5, line_h=14)
        self.add_centered_line("Domicilio: 24 de Septiembre S/N.°, La Ramada, Depto. Burruyacú, Tucumán (Circuito I)", font_key="F5", font_size=9.5, line_h=14)
        self.add_centered_line("Orientación: Técnico en Producción Agropecuaria (Res. Min. N.º 106/5) · Directora: Prof. María Paula Orse", font_key="F5", font_size=9.5, line_h=14)
        self.add_centered_line("Implementación prevista: ciclo lectivo 2027 · Cohorte: 2026", font_key="F5", font_size=9.5, line_h=14, space_after=10)

        self.draw_rule(self.y + 6, thickness=1.5)
        self.y -= 10
        self.add_centered_line("San Miguel de Tucumán, noviembre de 2026", font_key="F5", font_size=9.5, line_h=14, color=(0.35, 0.40, 0.46))

    def save(self, out_path: Path):
        if self.curr_cmds:
            self.pages.append("\n".join(self.curr_cmds))
            self.curr_cmds = []

        objects = []

        def add_obj(content_bytes):
            objects.append(content_bytes)
            return len(objects)

        f1 = add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Times-Roman /Encoding /WinAnsiEncoding >>")
        f2 = add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Times-Bold /Encoding /WinAnsiEncoding >>")
        f3 = add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Times-Italic /Encoding /WinAnsiEncoding >>")
        f4 = add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Times-BoldItalic /Encoding /WinAnsiEncoding >>")
        f5 = add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
        f6 = add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")

        logo_obj_id = None
        if self.has_logo:
            hdr = (
                f"<< /Type /XObject /Subtype /Image /Width {self.logo_w} /Height {self.logo_h} "
                f"/ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /FlateDecode "
                f"/Length {len(self.logo_rgb_compressed)} >>\nstream\n"
            ).encode("ascii")
            logo_obj_id = add_obj(hdr + self.logo_rgb_compressed + b"\nendstream")

        xobj_str = f"/XObject << /ImLogo {logo_obj_id} 0 R >>" if logo_obj_id else ""
        res_id = add_obj(
            f"<< /Font << /F1 {f1} 0 R /F2 {f2} 0 R /F3 {f3} 0 R /F4 {f4} 0 R /F5 {f5} 0 R /F6 {f6} 0 R >> {xobj_str} >>".encode("ascii")
        )

        pages_tree_id = add_obj(b"")
        page_ids = []

        for p_content in self.pages:
            stream_bytes = p_content.encode("ascii")
            c_id = add_obj(f"<< /Length {len(stream_bytes)} >>\nstream\n".encode("ascii") + stream_bytes + b"\nendstream")
            p_id = add_obj(
                f"<< /Type /Page /Parent {pages_tree_id} 0 R /MediaBox [0 0 {self.page_w:.2f} {self.page_h:.2f}] "
                f"/Resources {res_id} 0 R /Contents {c_id} 0 R >>".encode("ascii")
            )
            page_ids.append(p_id)

        kids_str = " ".join(f"{pid} 0 R" for pid in page_ids)
        objects[pages_tree_id - 1] = f"<< /Type /Pages /Kids [{kids_str}] /Count {len(page_ids)} >>".encode("ascii")

        catalog_id = add_obj(f"<< /Type /Catalog /Pages {pages_tree_id} 0 R >>".encode("ascii"))

        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = [0]
        for idx, obj_bytes in enumerate(objects, start=1):
            offsets.append(len(out))
            out.extend(f"{idx} 0 obj\n".encode("ascii"))
            out.extend(obj_bytes)
            out.extend(b"\nendobj\n")

        xref_pos = len(out)
        out.extend(f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode("ascii"))
        for off in offsets[1:]:
            out.extend(f"{off:010d} 00000 n \n".encode("ascii"))

        out.extend(
            f"trailer\n<< /Size {len(objects) + 1} /Root {catalog_id} 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii")
        )
        out_path.write_bytes(bytes(out))


def build_complete_pmi_pdf():
    pdf = APA7PDFBuilder()
    pdf.build_cover_page()

    # Página 2: Sección 1 y 2
    pdf.new_page()
    pdf.add_heading_1("1. Tema a abordar")
    pdf.add_paragraph(
        [("F2", "Fortalecimiento y sistematización de las Prácticas Profesionalizantes como puente entre la escuela y el territorio productivo en la Escuela Agrotécnica Mariano Ramos.")],
        first_indent=0.0, space_after=6
    )
    pdf.add_paragraph(
        "El proyecto aborda la organización institucional de las Prácticas Profesionalizantes (PP) del ciclo superior de la orientación Técnico en Producción Agropecuaria (Resolución Ministerial N.º 106/5). Se propone convertir los vínculos territoriales y proyectos formativos existentes en un dispositivo institucional planificado, formalizado mediante convenios y actas acuerdo, articulado con los espacios curriculares de aulas y talleres, soportado por una aplicación digital de gestión y sistemáticamente evaluado."
    )

    pdf.add_heading_1("2. Fundamentación y antecedentes")
    pdf.add_heading_2("2.1 Marco normativo")
    pdf.add_paragraph(
        "Las PP son estrategias y actividades formativas que forman parte de la propuesta curricular y buscan que los estudiantes consoliden, integren y amplíen las capacidades y saberes propios del perfil profesional. Son organizadas por la institución educativa, pueden desarrollarse dentro o fuera de ella y se referencian en situaciones reales de trabajo (Consejo Federal de Educación [CFE], 2008, 2014)."
    )
    pdf.add_paragraph(
        "Este encuadre se apoya en la Ley N.º 26.058 de Educación Técnico Profesional (2005), que establece la vinculación de la modalidad con el mundo del trabajo y la producción. Las PP se distinguen del régimen de pasantías regulado por la Ley N.º 26.427 (2008): no constituyen una relación laboral ni reemplazan puestos de trabajo, sino que configuran un espacio curricular bajo responsabilidad pedagógica e institucional de la escuela. La Resolución CFE N.º 283/16 (CFE, 2016) enmarca, además, las líneas de mejora continua de la modalidad en las que se inscriben los planes institucionales como el presente."
    )
    pdf.add_paragraph(
        "En el plano jurisdiccional, la Resolución Ministerial N.º 0071/5 (MEd)-19 del Ministerio de Educación de Tucumán regula las PP en las escuelas técnicas y agrotécnicas de la provincia. Fija una carga obligatoria de 200 horas reloj como requisito para la titulación, exige cobertura de seguro escolar provincial y establece una relación máxima de un docente tutor cada 20 estudiantes (Ministerio de Educación de Tucumán, 2019). Es la norma que da marco directo a este proyecto: la formalización de la red de entidades receptoras, el circuito de planificación curricular, la articulación entre proyectos internos y externos y el sistema digital de registro y evaluación que se proponen se ajustan a sus requisitos."
    )

    pdf.add_heading_2("2.2 Marco teórico")
    pdf.add_paragraph(
        "La práctica docente en la escuela técnica transcurre en lo que Schön (1992) llama «zonas de pantano»: situaciones inciertas, singulares y conflictivas que no se resuelven aplicando técnicas previamente establecidas. El Proyecto de Mejora Institucional (PMI) se concibe como un dispositivo reflexivo y participativo para leer esas zonas y actuar sobre ellas de manera colegiada."
    )
    pdf.add_paragraph(
        "Para su diseño se adopta la planificación estratégica situacional de Matus (1987), que organiza la acción en cuatro momentos encadenados. El documento sigue esa lógica metodológica, como se resume en la Tabla 1."
    )

    pdf.add_apa_table(
        "Tabla 1",
        "Momentos de la planificación estratégica situacional y apartados del PMI",
        ["Momento", "Pregunta que orienta", "Apartado del PMI"],
        [0.24, 0.42, 0.34],
        [
            ["Explicativo", "¿Qué es, qué fue y qué tiende a ser?", "3. Diagnóstico y 4. Problema"],
            ["Normativo", "¿Qué debe ser?", "5. Objetivos"],
            ["Estratégico", "¿Qué puede ser y con quiénes?", "6. Estrategia y mapa de actores"],
            ["Táctico-operacional", "¿Qué hacer y cómo verificarlo?", "6.c Monitoreo y 7. Cronograma"],
        ],
        "Elaboración propia a partir de Matus (1987)."
    )

    pdf.add_paragraph(
        "Los estudios sobre inserción laboral de jóvenes egresados de la secundaria técnica destacan el peso de las experiencias formativas en ambientes reales de trabajo y de las redes institucionales en sus trayectorias (Jacinto, 2018). En un territorio donde la producción agrícola de alto rendimiento no generó oportunidades proporcionales para los jóvenes (Del Castillo y Garay, 2023), las PP pueden funcionar como puente efectivo entre la escuela y ese tejido productivo."
    )

    pdf.add_heading_2("2.3 Antecedentes institucionales y registros de la DETyFP")
    pdf.add_bullet(
        "Vínculos territoriales relevados en trabajo de campo.",
        "En la observación realizada por el equipo el 23 de septiembre de 2026, en el marco de Práctica I (entrevista al Ing. Jorge Latife), la escuela informó que desarrolla experiencias de PP con APRONOR, el INTA, la Estación Experimental Agroindustrial Obispo Colombres (EEAOC) y la Cooperativa Unión y Progreso Ltda. de La Ramada."
    )
    pdf.add_bullet(
        "Expo Apronor 2025.",
        "Estudiantes del ciclo superior participaron de la exposición agroindustrial en La Ramada de Abajo, y la conducción institucional valoró el evento como una vía estratégica de contacto con productores y empresas de servicios agrícolas para futuras prácticas (Ministerio de Educación de Tucumán, 2025a)."
    )
    pdf.add_bullet(
        "Estado real de formalización en los registros 2026 de la DETyFP.",
        "El cruce del trabajo de campo con el Informe de Actas Acuerdo Firmadas 2026 de PP Externas y el Relevamiento de Proyectos Internos de PP 2026 de la Dirección de Educación Técnica y Formación Profesional (DETyFP, 2026a) permitió verificar empíricamente tres hallazgos fundamentales: (a) en PP Externas (Orden N.º 75 del padrón provincial), la Escuela Agrotécnica Mariano Ramos sí registra una (1) Acta Acuerdo firmada por la Secretaría de Estado de Educación (SEE) en 2026 con la Cooperativa Unión y Progreso Ltda. de La Ramada (Ruta Provincial 317 Km 7,5, La Ramada de Abajo, coordenadas -26.681762, -64.934997, a 1,26 km de la escuela) para 10 estudiantes; (b) en cambio, los vínculos informados con APRONOR, el INTA y la EEAOC no figuran con actas acuerdo externas registradas para la E.A. Mariano Ramos en el padrón 2026 de la DETyFP (mientras que la EEAOC sí registra acta firmada por autoridad ministerial con las Escuelas Agrotécnicas Ing. Agr. Jorge Palacios de Famaillá y Los Sarmiento); y (c) en PP Internas (Orden N.º 12 de escuelas agrotécnicas), la escuela registra cuatro (4) proyectos internos de PP en su predio productivo «La Agronomía», sobre un total de 62 proyectos internos en las agrotécnicas de Tucumán y 179 en toda la ETP provincial."
    )
    pdf.add_bullet(
        "Marco jurisdiccional.",
        "La DETyFP del Ministerio de Educación de Tucumán coordina las PP a nivel provincial, provee modelos estandarizados de convenios, actas acuerdo, seguros escolares y bitácoras, y está facultada para refrendar los acuerdos con entidades del sector socioproductivo."
    )

    # Sección 3
    pdf.add_heading_1("3. Diagnóstico, caracterización de la institución y su entorno")
    pdf.add_paragraph(
        "El diagnóstico sigue el esquema de la clase «Análisis del entorno socio productivo, económico, laboral y educativo» (Universidad Pedagógica Nacional, 2022): caracterización de la institución (incluyendo su matrícula real y repitencia por año de estudio), población y territorio, estructura y cobertura del sistema educativo (y posición en la red provincial de 39 escuelas de ETP), nivel educativo de la población y mercado de trabajo."
    )
    pdf.add_paragraph(
        "Cada dato se presenta con su nivel geográfico (provincia, departamento, municipio, localidad o establecimiento escolar), su año y su fuente oficial. La base territorial es el Censo Nacional de Población, Hogares y Viviendas 2022 en sus resultados definitivos por departamento (INDEC, 2023a, 2023b, 2024), complementada con estadísticas educativas provinciales y con los padrones oficiales 2025/2026 de Oferta Educativa y de Prácticas Profesionalizantes de la DETyFP."
    )

    pdf.add_heading_2("3.1 Caracterización de la institución y matrícula por año de estudio")
    pdf.add_paragraph(
        "La Escuela Agrotécnica Mariano Ramos es una escuela secundaria técnica de gestión estatal (CUE 900063400 / código padrón DETyFP ESC-11), perteneciente al Circuito I de Supervisión, que forma Técnicos en Producción Agropecuaria (Resolución Ministerial N.º 106/5). Su edificio escolar se ubica en calle 24 de Septiembre S/N.°, en la localidad de La Ramada (código Georef 90007050), Comuna Rural La Ramada y La Cruz, departamento Burruyacú (coordenadas exactas sobre el edificio: latitud -26.687221, longitud -64.946104), a unos 31 km al noreste de San Miguel de Tucumán. Su dirección está a cargo de la Prof. María Paula Orse (DETyFP, 2026b)."
    )
    pdf.add_paragraph(
        "La observación de campo en Práctica I y los registros institucionales de la DETyFP permiten destacar los siguientes rasgos:"
    )
    pdf.add_bullet(
        "Organización.",
        "Funciona en jornada completa (doble escolaridad), con servicio de comedor; buena parte de los estudiantes llega en colectivo desde localidades y parajes vecinos."
    )
    pdf.add_bullet(
        "Entornos formativos.",
        "A media cuadra del edificio escolar se encuentra el predio productivo «La Agronomía», con parcelas de cultivo, invernadero, pañol de herramientas y un galpón donde se dictan espacios del ciclo básico y se ejecutan los cuatro proyectos internos de PP registrados en la DETyFP."
    )
    pdf.add_bullet(
        "Articulación interna y comunitaria.",
        "Docentes de aula e instructores de taller sostienen el trabajo conjunto pese a la separación física entre ambos predios, e impulsan proyectos sociocomunitarios como «La mesa de mi tierra»."
    )
    pdf.add_paragraph(
        "A partir del Relevamiento de Oferta Educativa de la DETyFP (2026b), fue posible incorporar la matrícula oficial de la escuela desagregada de 1.º a 7.º año junto con sus indicadores de repitencia por curso, lo que resuelve uno de los principales vacíos de las bases nacionales anonimizadas (Tabla 2)."
    )

    pdf.add_apa_table(
        "Tabla 2",
        "Matrícula y repitencia por ciclo y año de estudio en la Escuela Agrotécnica Mariano Ramos (CUE 9000634)",
        ["Ciclo / Orientación", "Año", "Promov. / Ingreso", "Repitentes", "Matrícula total", "Repit. (%)", "Peso (%)"],
        [0.27, 0.13, 0.16, 0.12, 0.13, 0.10, 0.09],
        [
            ["Ciclo Básico", "1.º año", "58", "12", "70", "17,1", "30,4"],
            ["Ciclo Básico", "2.º año", "49", "9", "58", "15,5", "25,2"],
            ["Ciclo Básico", "3.º año", "36", "7", "43", "16,3", "18,7"],
            ["Subtotal Ciclo Básico", "1.º a 3.º", "143", "28", "171", "16,4", "74,3"],
            ["Ciclo Superior (Res. 106/5)", "4.º año", "25", "0", "25", "0,0", "10,9"],
            ["Ciclo Superior (Res. 106/5)", "5.º año", "12", "0", "12", "0,0", "5,2"],
            ["Ciclo Superior (Res. 106/5)", "6.º año", "12", "1", "13", "7,7", "5,7"],
            ["Ciclo Superior (Res. 106/5)", "7.º año (PP)", "9", "0", "9", "0,0", "3,9"],
            ["Subtotal Ciclo Superior", "4.º a 7.º", "58", "1", "59", "1,7", "25,7"],
            ["Total Institucional", "1.º a 7.º", "201", "29", "230", "12,6", "100,0"],
        ],
        "Elaboración propia a partir del Relevamiento de Oferta Educativa de la Dirección de Educación Técnica y Formación Profesional (DETyFP, 2026b).",
        bold_last_row=True
    )

    pdf.add_paragraph(
        "Los datos de la Tabla 2 muestran con claridad dónde se produce la pérdida de estudiantes en la institución: el Ciclo Básico concentra el 74,3% de la matrícula total (171 alumnos) con una alta tasa de repitencia del 16,4% (casi cuatro veces el promedio provincial de escuelas técnicas del 4,5%). Al pasar al Ciclo Superior, la matrícula cae un 41,9% entre 3.º y 4.º año (de 43 a 25 estudiantes) y vuelve a caer un 52,0% entre 4.º y 5.º año (de 25 a 12 estudiantes). A 7.º año llegan únicamente 9 estudiantes (el 12,9% del volumen de 1.º año), mientras que 6.º año cuenta con 13 estudiantes que integrarán la cohorte de practicantes en el ciclo lectivo 2027."
    )

    pdf.add_heading_2("3.2 Población y territorio")
    pdf.add_paragraph(
        "Burruyacú creció más rápido que la provincia entre 2010 y 2022 y tiene una población más joven: el 26,4% de sus habitantes tiene menos de 15 años, frente al 23,2% provincial (INDEC, 2023a). La Tabla 3 resume los principales indicadores demográficos."
    )

    pdf.add_apa_table(
        "Tabla 3",
        "Indicadores demográficos de Burruyacú y de la provincia de Tucumán",
        ["Indicador", "Burruyacú", "Tucumán", "Año", "Fuente"],
        [0.38, 0.14, 0.15, 0.12, 0.21],
        [
            ["Población (hab.)", "36.951", "1.448.188", "2010", "INDEC"],
            ["Población (hab.)", "45.476", "1.731.820", "2022", "INDEC"],
            ["Variación intercensal (%)", "23,1", "19,6", "2010-2022", "Elaboración propia"],
            ["Crecimiento anual medio (por mil)", "18,0", "15,5", "2010-2022", "Elaboración propia"],
            ["Población de 0 a 14 años (%)", "26,4", "23,2", "2022", "Elaboración propia s/INDEC"],
            ["Población de 65 años y más (%)", "8,5", "10,5", "2022", "Elaboración propia s/INDEC"],
            ["Población de 12 a 17 años (edad secundaria, %)", "10,8", "9,7", "2022", "Elaboración propia s/INDEC"],
            ["Edad mediana (años)", "27", "30", "2022", "INDEC"],
            ["Índice de dependencia potencial", "54", "51", "2022", "INDEC"],
            ["Índice de envejecimiento (65+ c/100 de 0-14)", "32,2", "45,4", "2022", "Elaboración propia s/INDEC"],
            ["Índice de masculinidad (varones c/100 mujeres)", "101,6", "94,2", "2022", "Elaboración propia s/INDEC"],
        ],
        "El total provincial de 1.731.820 habitantes incluye a la población en situación de calle; los cuadros por edad la excluyen (1.731.738), y sobre ellos se calcularon los porcentajes. Variación = (P2022 / P2010 - 1) x 100. Crecimiento anual medio = ln(P2022 / P2010) / t x 1000, con t = 11,56 años. Elaboración propia a partir de INDEC (2023a)."
    )

    pdf.add_paragraph(
        "En Burruyacú viven 4.933 personas de 12 a 17 años, la edad teórica de la secundaria. La localidad de La Ramada pasó de 1.409 habitantes en 2010 a 2.293 en 2022, un 62,7% más (City Population, s.f.). En lo productivo, Burruyacú concentró el 44,3% de los granos cosechados en Tucumán en la campaña 2016/17 y lidera la producción provincial de soja, maíz y trigo (Bolsa de Comercio de Rosario, 2018), además de su fuerte actividad citrícola. Sin embargo, las explotaciones agropecuarias se redujeron de 1.416 en 1988 a 624 en 2002 y a 238 en 2018 (Del Castillo y Garay, 2023), consolidando un modelo intensivo en capital y tecnología que demanda alta calificación técnica."
    )

    pdf.add_heading_2("3.3 Estructura y cobertura del sistema educativo y posición en la red ETP provincial")
    pdf.add_paragraph(
        "Las escuelas técnicas de Tucumán egresan a la mitad de sus alumnos, diez puntos menos que el conjunto de la secundaria provincial (Ministerio de Educación de Tucumán, 2025b), con picos de abandono en 3.º año (10,2%) y 4.º año (14,4%), como muestra la Tabla 4."
    )

    pdf.add_apa_table(
        "Tabla 4",
        "Indicadores educativos del nivel secundario y de las escuelas técnicas de Tucumán, ciclo 2023/2024",
        ["Indicador", "Secundaria Tucumán (%)", "Escuelas técnicas (%)"],
        [0.44, 0.28, 0.28],
        [
            ["Promoción efectiva", "87,75", "85,5"],
            ["Repitencia", "5,13", "4,5"],
            ["Abandono interanual", "7,12", "10,0"],
            ["Sobreedad (2024)", "12,92", "10,3"],
            ["Tasa de egreso", "59,94", "50,0"],
        ],
        "Adaptado de Ministerio de Educación de Tucumán (2025b)."
    )

    pdf.add_paragraph(
        "En Burruyacú, el abandono interanual en secundaria supera el 12% desde 2015-2016 (Del Castillo y Garay, 2023). Entre 2013 y 2023, la matrícula secundaria del departamento se mantuvo estable (4.876 a 4.836 alumnos, 94,7% en el sector estatal), mientras que la superior no universitaria casi se triplicó (128 a 365 alumnos; Tabla 5)."
    )

    pdf.add_apa_table(
        "Tabla 5",
        "Evolución de la matrícula en el departamento Burruyacú, 2013-2023",
        ["Indicador", "2013", "2023", "Variación"],
        [0.52, 0.16, 0.16, 0.16],
        [
            ["Matrícula secundaria (alumnos)", "4.876", "4.836", "-0,8%"],
            ["Matrícula secundaria en el sector estatal (%)", "93,3", "94,7", "+1,4 pp"],
            ["Matrícula superior no universitaria (alumnos)", "128", "365", "x 2,85"],
        ],
        "Relevamiento Anual al 30 de abril de cada año. Elaboración propia a partir de Departamento de Estadística Educativa (s.f.)."
    )

    pdf.add_paragraph(
        "Asimismo, el padrón oficial 2026 de la DETyFP (39 escuelas secundarias de ETP: 23 técnicas y 16 agrotécnicas, que reúnen a 1.735 alumnos en 7.º año, de los cuales 366 pertenecen a escuelas agrotécnicas) permite dimensionar la posición relativa de la Escuela Agrotécnica Mariano Ramos en el sistema provincial (Tabla 6)."
    )

    pdf.add_apa_table(
        "Tabla 6",
        "Posicionamiento de la E.A. Mariano Ramos en la red provincial de ETP y de Prácticas Profesionalizantes (2026)",
        ["Dimensión comparada (DETyFP 2026)", "Total ETP Tucumán", "Escuelas Agrotécnicas", "E.A. Mariano Ramos"],
        [0.43, 0.18, 0.19, 0.20],
        [
            ["Establecimientos secundarios de ETP", "39", "16", "1 (única en Burruyacú)"],
            ["Matrícula en 7.º año (alumnos en PP)", "1.735", "366", "9 (2,5% del sector agro)"],
            ["Promedio de alumnos de 7.º año por escuela", "46,9", "26,1", "9,0 (menor cohorte agro)"],
            ["Proyectos internos de PP registrados (2026)", "179", "62", "4 (en «La Agronomía»)"],
            ["Actas acuerdo de PP externas en SEE (2026)", "98", "8", "1 (Coop. Unión y Progreso)"],
        ],
        "Elaboración propia a partir del Padrón Oficial de Oferta Educativa y del Informe de Actas Acuerdo y Proyectos Internos de PP 2026 de la DETyFP (2026a, 2026b)."
    )

    pdf.add_paragraph(
        "La Tabla 6 evidencia que la E.A. Mariano Ramos es la única escuela técnica o agrotécnica de todo el departamento Burruyacú, pero cuenta con la cohorte de 7.º año más pequeña entre las 14 agrotécnicas consolidadas de la provincia (9 alumnos frente a una media sectorial de 26,1). En la misma localidad de La Ramada funciona además la Misión Monotécnica y de Extensión Cultural Rural y Doméstica N.º 11 (CUE 9001567, dirigida por la Prof. María Casuchelli), y en Villa Burruyacú el Instituto Superior «Integración de las Américas» dicta la Tecnicatura en Administración Agropecuaria (Del Castillo y Garay, 2023; DETyFP, 2026b). Por otra parte, Tucumán registró en 2025 el menor gasto educativo por alumno del país, con $2,46 millones (La Voz de San Justo, 2026)."
    )

    pdf.add_heading_2("3.4 Nivel educativo de la población")
    pdf.add_paragraph(
        "Burruyacú registra el valor más alto de privación social de la provincia en el Índice de Contexto Social de la Educación (ICSE 2022): 0,396, seguido por Graneros con 0,371, frente a Capital (0,230) y Yerba Buena (0,159) (Secretaría de Educación y Organización de Estados Iberoamericanos, 2025). La asistencia escolar es similar a la provincial en primaria, pero cae al 77,1% entre los 15 y 17 años (-8,9 pp) y se desploma al 26,5% entre los 18 y 24 años (-19,6 pp; Tabla 7)."
    )

    pdf.add_apa_table(
        "Tabla 7",
        "Tasa de asistencia escolar por grupo de edad, Burruyacú y Tucumán, 2022",
        ["Grupo de edad", "Burruyacú (%)", "Tucumán (%)", "Diferencia (pp)"],
        [0.34, 0.22, 0.22, 0.22],
        [
            ["4 y 5 años", "94,4", "93,6", "+0,8"],
            ["6 a 11 años", "95,1", "96,5", "-1,4"],
            ["12 a 17 años", "84,4", "90,2", "-5,8"],
            ["15 a 17 años", "77,1", "86,0", "-8,9"],
            ["18 a 24 años", "26,5", "46,1", "-19,6"],
        ],
        "Tasa de asistencia en viviendas particulares. Elaboración propia a partir de INDEC (2023b), cuadros 1.24 y 1.24.1."
    )

    pdf.add_paragraph(
        "En la población adulta (25 años y más), solo el 23,0% de los habitantes de Burruyacú completó el secundario o nivel superior, menos de la mitad que en la provincia (47,2%; Tabla 8). Tres de cada cuatro adultos del departamento no finalizaron la educación secundaria."
    )

    pdf.add_apa_table(
        "Tabla 8",
        "Máximo nivel educativo alcanzado por la población de 25 años y más, Burruyacú y Tucumán, 2022",
        ["Máximo nivel alcanzado", "Burruyacú (%)", "Tucumán (%)"],
        [0.56, 0.22, 0.22],
        [
            ["Hasta secundario incompleto (incluye nunca asistió)", "77,0", "52,8"],
            ["Secundario completo", "16,1", "21,9"],
            ["Superior o universitario (incompleto o completo)", "6,9", "25,3"],
            ["Secundario completo o más", "23,0", "47,2"],
        ],
        "Población de 25 años y más en viviendas particulares que ya no asiste; se excluye «ignorado». Elaboración propia a partir de INDEC (2023b), cuadros 1.24, 1.24.1, 3.24 y 3.24.1.",
        bold_last_row=True
    )

    pdf.add_heading_2("3.5 Mercado de trabajo")
    pdf.add_paragraph(
        "El Censo 2022 permite caracterizar el mercado laboral del departamento, que la EPH no cubre. Burruyacú presenta menor tasa de actividad que la provincia, mayor proporción de asalariados (60,9%) y una marcada especialización agropecuaria: el 32,3% de los ocupados con rama declarada trabaja en agricultura, ganadería, caza y silvicultura, cinco veces el registro provincial del 6,1% (Tabla 9)."
    )

    pdf.add_apa_table(
        "Tabla 9",
        "Indicadores laborales de la población de 14 años y más, Burruyacú y Tucumán, 2022",
        ["Indicador", "Burruyacú (%)", "Tucumán (%)"],
        [0.58, 0.21, 0.21],
        [
            ["Tasa de actividad", "55,6", "60,0"],
            ["Tasa de empleo", "51,2", "54,1"],
            ["Tasa de desocupación", "7,9", "9,8"],
            ["Ocupados asalariados (empleados u obreros)", "60,9", "53,4"],
            ["Ocupados por cuenta propia", "22,1", "30,4"],
            ["Ocupados en servicio doméstico", "7,5", "6,8"],
            ["Ocupados en agricultura, ganadería, caza y silvicultura*", "32,3", "6,1"],
            ["Ocupados en comercio*", "12,1", "23,2"],
            ["Ocupados en actividades de los hogares (servicio doméstico)*", "11,8", "9,4"],
            ["Ocupados en industria manufacturera*", "8,5", "9,7"],
            ["Ocupados en construcción*", "7,7", "10,9"],
            ["Ocupados en administración pública*", "7,7", "6,7"],
        ],
        "Población de 14 años y más en viviendas particulares. *Porcentajes sobre los ocupados con rama declarada (36,7% en Burruyacú y 28,0% en Tucumán sin rama informada). Elaboración propia a partir de INDEC (2024), cuadros 1, 3 y 6."
    )

    pdf.add_paragraph(
        "El agro ocupa a 3.586 personas en el departamento y el 82,6% de ellas trabaja en relación de dependencia (INDEC, 2024). Sin embargo, para los jóvenes sin calificación técnica predomina el empleo estacional (como la cosecha del limón durante cuatro meses, seguida de migraciones temporarias a Río Negro, Mendoza o Neuquén), una informalidad laboral urbana del 44,6% (Dirección de Estadística de la Provincia de Tucumán, s.f.) y una emigración femenina temprana desde los 15-19 años (Del Castillo y Garay, 2023)."
    )

    pdf.add_heading_2("3.6 Estado de los datos institucionales: registros incorporados y relevamiento en terreno")
    pdf.add_paragraph(
        "Si bien las Bases de Datos por Escuela del Relevamiento Anual nacional reemplazan el CUE por un identificador ficticio para resguardar el secreto estadístico (Secretaría de Educación de la Nación, s.f.), el cruce con los padrones internos de Oferta Educativa y de Prácticas Profesionalizantes 2026 de la DETyFP (2026a, 2026b) permitió incorporar en esta versión del PMI la matrícula y repitencia por año de estudio (1.º a 7.º año), los proyectos internos de PP y el estado de las actas acuerdo externas. La Tabla 10 sintetiza qué datos quedaron resueltos y cuáles se completarán en terreno al inicio del ciclo 2027."
    )

    pdf.add_apa_table(
        "Tabla 10",
        "Estado de situación de los datos institucionales de la Escuela Agrotécnica Mariano Ramos",
        ["Dimensión / Dato", "Estado actual en el PMI", "Valor verificado / Acción en 2027"],
        [0.30, 0.24, 0.46],
        [
            ["Matrícula actual y repitencia por año (1.º a 7.º)", "Incorporado (DETyFP 2026b)", "230 alumnos (171 Ciclo Básico con 16,4% repitencia; 59 Ciclo Superior; 9 en 7.º año y 13 en 6.º año)"],
            ["Proyectos internos de PP (2026)", "Incorporado (DETyFP 2026a)", "4 proyectos internos activos en el predio productivo «La Agronomía»"],
            ["Actas acuerdo de PP externas (2026)", "Incorporado (DETyFP 2026a)", "1 Acta Acuerdo firmada por SEE con Coop. Unión y Progreso (10 cupos); APRONOR, INTA y EEAOC pendientes de firma"],
            ["Serie histórica 2019-2024 de salidos sin pase y sobreedad", "A relevar en línea de base (Feb-Mar 2027)", "Solicitud a Secretaría de la Escuela y Departamento de Estadística Educativa"],
            ["Horas reloj efectivas por alumno y destino de egresados", "A relevar con la App Institucional (2027)", "Bitácora digital de las 200 hs reloj y primera encuesta a egresados de las últimas cohortes"],
        ],
        "Elaboración propia a partir de DETyFP (2026a, 2026b)."
    )

    pdf.add_heading_2("3.7 Síntesis diagnóstica")
    pdf.add_paragraph("Seis hallazgos empíricos fundamentan el nudo problemático:")
    pdf.add_numbered(1, "Demanda sostenida y joven.", "Burruyacú creció un 23,1% entre 2010 y 2022 (y La Ramada un 62,7%), con 4.933 adolescentes de 12 a 17 años (10,8% de su población). La E.A. Mariano Ramos es la única escuela secundaria técnica o agrotécnica de todo el departamento.")
    pdf.add_numbered(2, "Brecha socioeducativa profunda.", "Solo el 23,0% de los adultos completó el secundario (vs. 47,2% provincial), la asistencia cae al 77,1% entre los 15 y 17 años y el departamento registra el ICSE más crítico de Tucumán (0,396).")
    pdf.add_numbered(3, "Desgranamiento agudo en el Ciclo Superior de la propia escuela.", "De los 230 estudiantes de la E.A. Mariano Ramos, 171 cursan el Ciclo Básico (con 16,4% de repitencia) y solo 59 el Ciclo Superior. La matrícula cae de 43 alumnos en 3.º año a 25 en 4.º, 12 en 5.º, 13 en 6.º y apenas 9 en 7.º año (la cohorte de 7.º año más reducida entre las agrotécnicas consolidadas de Tucumán).")
    pdf.add_numbered(4, "Empleo agropecuario asalariado y concentrado.", "El agro concentra el 32,3% de los ocupados con rama declarada (cinco veces la proporción provincial) y el 82,6% de ellos son asalariados, en un territorio donde las explotaciones se redujeron de 1.416 a 238 y exigen competencias técnicas certificadas.")
    pdf.add_numbered(5, "Formalización asimétrica de las PP.", "Mientras la escuela desarrolla 4 proyectos internos en «La Agronomía» y cuenta con 1 Acta Acuerdo firmada en la SEE con la Cooperativa Unión y Progreso (10 cupos), los vínculos con APRONOR, INTA y EEAOC aún no cuentan con acta acuerdo externa registrada para la institución en el padrón 2026 de la DETyFP.")
    pdf.add_numbered(6, "Escala óptima para la sistematización digital.", "Con 9 alumnos en 7.º año en 2026 y 13 proyectados para 2027 (dentro de la proporción 1 tutor cada 20 estudiantes de la Res. Min. N.º 0071/5 MEd-19), la escuela reúne condiciones ideales para implementar una aplicación digital de planificación, bitácora de 200 horas reloj, evaluación conjunta y seguimiento de egresados.")

    # Sección 4
    pdf.add_heading_1("4. Identificación del problema")
    pdf.add_paragraph(
        [("F2", "Problema central: "), ("F1", "las Prácticas Profesionalizantes de la Escuela Agrotécnica Mariano Ramos se apoyan en cuatro proyectos internos en «La Agronomía», un acta acuerdo externa con la Cooperativa Unión y Progreso y vínculos valiosos con actores científicos y productivos del territorio (APRONOR, INTA y EEAOC), pero no cuentan con un dispositivo institucional integral que formalice la totalidad de la red externa, articule las prácticas con los espacios curriculares del ciclo superior y con el calendario agroproductivo, y sistematice digitalmente el registro de las 200 horas reloj, la evaluación de capacidades y el seguimiento de egresados.")]
    )
    pdf.add_paragraph(
        "En términos de Matus (1987), este es un nudo crítico de alta gobernabilidad: un punto del problema sobre el que la institución puede actuar junto con la DETyFP y cuya modificación tiene efectos sobre el conjunto de las trayectorias del Ciclo Superior (Tabla 11)."
    )

    pdf.add_apa_table(
        "Tabla 11",
        "Causas probables y efectos esperables del problema central",
        ["Causas probables", "Efectos esperables"],
        [0.50, 0.50],
        [
            ["Formalización parcial de la red externa: solo 1 entidad con acta acuerdo registrada en SEE (Coop. Unión y Progreso), mientras APRONOR, INTA y EEAOC dependen de gestiones personales", "Fragilidad y eventual pérdida de espacios de práctica de alta complejidad técnica ante cambios de referentes en la escuela o en las entidades"],
            ["Ausencia de un referente institucional con tiempo y herramientas asignadas para coordinar las PP", "Desarticulación entre los 4 proyectos internos de «La Agronomía» y las rotaciones externas"],
            ["Escasa articulación programática entre los espacios curriculares del ciclo superior y lo que se hace en la entidad", "Aprendizajes fragmentados y menor motivación estudiantil en el tramo crítico de desgranamiento (3.º a 5.º año)"],
            ["Calendario escolar que no contempla los ciclos biológicos y productivos (siembra, zafra citrícola, cosecha de granos, heladas)", "Prácticas que llegan tarde o a destiempo respecto de la labor productiva o ensayo agrícola real"],
            ["Falta de un sistema digital unificado de registro de las 200 horas reloj, bitácoras, rúbricas conjuntas y seguimiento de egresados", "Dificultad para certificar capacidades, auditar el cumplimiento de la Res. Min. N.º 0071/5 (MEd)-19 y valorar la inserción de egresados"],
            ["Restricciones de transporte rural y financiamiento propias del contexto departamental", "Menor cantidad de horas efectivas de práctica externa si no se consolidan circuitos locales (Ruta Prov. 317) y apoyo comunal"],
        ],
        "Elaboración propia a partir de la observación de campo y los registros 2026 de la DETyFP."
    )

    # Sección 5
    pdf.add_heading_1("5. Objetivos")
    pdf.add_heading_2("Objetivo general")
    pdf.add_paragraph(
        "Fortalecer y sistematizar las Prácticas Profesionalizantes de la Escuela Agrotécnica Mariano Ramos mediante un dispositivo institucional y una aplicación digital de gestión que formalicen la totalidad de los vínculos con el entorno socioproductivo, articulen los proyectos internos y externos con la enseñanza del ciclo superior y el calendario agrícola, y garanticen el seguimiento de las 200 horas reloj y su evaluación durante el ciclo lectivo 2027."
    )
    pdf.add_heading_2("Objetivos específicos")
    pdf.add_numbered(1, "Formalizar y ampliar", "la red de entidades del territorio que reciben estudiantes en PP, consolidando el acta acuerdo vigente con la Cooperativa Unión y Progreso, suscribiendo los convenios y actas acuerdo pendientes con APRONOR, INTA y EEAOC a través de la DETyFP, e incorporando al menos dos nuevos actores locales.")
    pdf.add_numbered(2, "Diseñar e implementar,", "junto con el equipo docente e instructores de «La Agronomía», un circuito institucional de planificación de las PP que articule los cuatro proyectos internos y las prácticas externas con los espacios curriculares del ciclo superior y con el calendario agroproductivo de Burruyacú.")
    pdf.add_numbered(3, "Construir e implementar", "un sistema digital e institucional de registro de las 200 horas reloj, bitácora del estudiante, evaluación conjunta por rúbricas y seguimiento de egresados —integrado al Portal Provincial de PP de la DETyFP— que produzca información útil para las decisiones institucionales.")

    # Sección 6
    pdf.add_heading_1("6. Descripción de la estrategia y actividades")
    pdf.add_heading_2("6.a Actividades por objetivo")
    pdf.add_paragraph("Las actividades operativas y responsables para cada objetivo específico se detallan en la Tabla 12.")

    pdf.add_apa_table(
        "Tabla 12",
        "Actividades y responsables por objetivo específico",
        ["Objetivo específico", "Actividades principales", "Responsables"],
        [0.24, 0.54, 0.22],
        [
            ["1. Formalizar y ampliar la red de entidades", "Validación de la línea de base con la dirección escolar. Actualización georreferenciada del mapa de actores en el eje Ruta Prov. 317 y Burruyacú. Renovación del Acta Acuerdo en SEE con la Cooperativa Unión y Progreso (10 cupos) y firma de actas acuerdo con APRONOR, INTA y EEAOC. Vinculación con Comuna Rural La Ramada y La Cruz, productores, empacadoras citrícolas y Misión Monotécnica N.º 11 (CUE 9001567). Gestión de seguro escolar y ART.", "Equipo directivo (Prof. M. P. Orse), referente de PP, Supervisión Circuito I y DETyFP"],
            ["2. Circuito institucional de planificación", "Designación del referente institucional de PP y asignación de docentes tutores (relación 1:20 de la Res. Min. N.º 0071/5 MEd-19 para la cohorte 2027 de 13 alumnos de 7.º año). Jornada institucional de articulación entre asignaturas de 4.º a 7.º año y talleres. Diseño estandarizado de proyectos formativos (4 internos en «La Agronomía» + rotaciones externas) y Calendario Agroproductivo-Escolar 2027.", "Referente de PP, docentes del ciclo superior e instructores de «La Agronomía»"],
            ["3. Sistema de registro, seguimiento y evaluación", "Puesta en marcha de la Aplicación Web Institucional de Gestión de PP de la E.A. Mariano Ramos (conectada al Portal Provincial de PP de la DETyFP). Registro nominal de practicantes y carga semanal en Bitácora Digital hasta acreditar las 200 horas reloj. Evaluación conjunta mediante rúbricas (docente tutor y referente externo). Encuesta de satisfacción, primer relevamiento digital de egresados e informe anual en jornada de socialización.", "Referente de PP, equipo directivo, docentes tutores y estudiantes de 7.º año"],
        ],
        "Elaboración propia."
    )

    pdf.add_heading_2("6.b Propuesta metodológica, instrumentos y mapa de actores")
    pdf.add_paragraph(
        "El proyecto adopta un enfoque participativo: los instrumentos y acuerdos se co-diseñan con el equipo docente, los instructores, los estudiantes y las entidades receptoras, y quedan operativos en la Aplicación Web Institucional del proyecto:"
    )
    pdf.add_bullet("Entrevistas semiestructuradas", "a directivos, docentes del ciclo superior, instructores de «La Agronomía» y referentes de las entidades.")
    pdf.add_bullet("Formularios estandarizados de Proyecto Formativo y Acta Acuerdo", "alineados con los modelos del Repositorio Pedagógico de la DETyFP.")
    pdf.add_bullet("Bitácora Digital del Estudiante y Planilla de Trazabilidad Horaria", "para el seguimiento auditado de las 200 horas reloj (PP internas y externas).")
    pdf.add_bullet("Rúbrica Conjunta de Evaluación de Capacidades", "aplicada de manera compartida entre el docente tutor y el referente de la entidad.")
    pdf.add_bullet("Matriz de actores según interés e influencia", "para orientar las estrategias de formalización y alianza territorial (Tabla 13).")

    pdf.add_apa_table(
        "Tabla 13",
        "Mapa de actores vinculados a las Prácticas Profesionalizantes de la E.A. Mariano Ramos",
        ["Actor", "Rol en el proyecto", "Interés", "Influencia", "Estado 2026 y aporte esperado en 2027"],
        [0.21, 0.19, 0.09, 0.11, 0.40],
        [
            ["Equipo directivo (Prof. M. P. Orse)", "Conducción y aval institucional", "Alto", "Alta", "Designación del referente de PP, firma de actas acuerdo, seguros y organización de tiempos"],
            ["Docentes del ciclo superior e instructores", "Co-diseño y tutoría (relación 1:20)", "Alto", "Alta", "Dirección de los 4 proyectos internos en «La Agronomía», articulación curricular y rúbricas"],
            ["Estudiantes de 6.º y 7.º año", "Destinatarios (9 en 2026; 13 en 2027)", "Alto", "Media", "Cumplimiento de las 200 hs reloj, bitácoras de campo y valoración de la experiencia"],
            ["Familias", "Acompañamiento", "Medio", "Media", "Autorizaciones para prácticas externas y sostén de la permanencia escolar"],
            ["DETyFP y Supervisión Circuito I", "Marco jurisdiccional", "Alto", "Alta", "Refrendo de convenios marco y actas acuerdo en SEE e integración con Portal Provincial"],
            ["Cooperativa Unión y Progreso Ltda.", "Entidad receptora (a 1,26 km)", "Alto", "Alta", "Acta Acuerdo firmada en SEE (2026, 10 cupos). Prácticas en acopio y gestión cooperativa"],
            ["APRONOR (La Ramada de Abajo)", "Entidad receptora gremial-productiva", "Alto", "Alta", "Vínculo activo (Expo Apronor). Firma de acta acuerdo 2027 y red de productores socios"],
            ["INTA y EEAOC", "Entidades técnico-científicas", "Medio", "Alta", "Vínculo activo sin acta registrada en 2026. Firma de actas 2027 para ensayos y sanidad vegetal"],
            ["Comuna Rural La Ramada y La Cruz", "Actor territorial", "Medio", "Media", "Apoyo logístico y de transporte hacia predios y exposiciones"],
            ["Productores y empacadoras citrícolas", "Entidades potenciales", "A relevar", "Media", "Incorporación de al menos 2 nuevas plazas de práctica externa"],
            ["Inst. «Integración de las Américas» y Misión N.º 11", "Articulación superior y FP", "Medio", "Baja", "Continuidad en Tecnicatura Agropecuaria (Villa Burruyacú) y oficios en La Ramada"],
        ],
        "Elaboración propia a partir de la observación institucional y los padrones 2026 de la DETyFP."
    )

    pdf.add_heading_2("6.c Estrategias de evaluación y monitoreo")
    pdf.add_paragraph(
        "La evaluación se organiza en tres momentos: inicial, apoyada en la línea de base 2026 verificada con los registros de la DETyFP (230 alumnos, 9 practicantes en 2026 y 13 en 2027, 4 proyectos internos y 1 acta acuerdo externa firmada en SEE); de proceso, con reuniones mensuales apoyadas en el tablero de la Aplicación Institucional e informes cuatrimestrales; y final, con el informe anual, el relevamiento de egresados y la jornada de socialización con las entidades (Tabla 14)."
    )

    pdf.add_apa_table(
        "Tabla 14",
        "Matriz de indicadores de monitoreo y evaluación con línea de base 2026 y metas 2027",
        ["Indicador", "Línea de base 2026 (DETyFP)", "Meta 2027", "Fuente", "Frecuencia"],
        [0.25, 0.25, 0.23, 0.14, 0.13],
        [
            ["Entidades con convenio o acta acuerdo firmada en SEE", "1 acta firmada (Coop. Unión y Progreso) + 3 vínculos sin acta (APRONOR, INTA, EEAOC)", "Las 4 actuales formalizadas en SEE + al menos 2 nuevas (>= 6)", "Registro DETyFP / App", "Cuatrimestral"],
            ["Estudiantes del último año con PP registrada y >= 200 hs", "9 alumnos en 7.º año (10 cupos externos + 4 proyectos internos)", "100% de la cohorte 2027 de 7.º año (13 alumnos) con >= 200 hs", "Bitácora digital en App", "Mensual / Cuatrim."],
            ["Proyectos formativos articulados con espacios curriculares", "4 proyectos internos en «La Agronomía» y 1 externo", "100% articulados con al menos 2 espacios curriculares", "Proyectos formativos", "Cuatrimestral"],
            ["PP con evaluación conjunta docente-referente externo", "Sin registro estandarizado de co-evaluación", "Al menos 85% evaluados con rúbrica conjunta", "Rúbricas digitales", "Al cierre de cada PP"],
            ["Valoración de estudiantes y entidades receptoras", "Sin medición sistemática previa", "Promedio de 4,0 o más sobre 5,0", "Encuesta anual", "Anual"],
            ["Retención interanual en el Ciclo Superior (4.º a 7.º)", "59 alumnos en Ciclo Superior (caída de 25 en 4.º a 12 en 5.º y 9 en 7.º)", "Descenso del desgranamiento en al menos 5 pp respecto de 2026", "Relevamiento Anual", "Anual (med. plazo)"],
        ],
        "Elaboración propia a partir de los registros de la DETyFP (2026a, 2026b)."
    )

    # Sección 7
    pdf.add_heading_1("7. Cronograma")
    pdf.add_paragraph(
        "El proyecto se desarrollará durante los seis bimestres del ciclo lectivo 2027, sincronizando los hitos institucionales con el calendario agroproductivo de Burruyacú (Tabla 15)."
    )

    pdf.add_apa_table(
        "Tabla 15",
        "Cronograma de actividades del PMI, ciclo lectivo 2027",
        ["Actividad", "Feb-Mar", "Abr-May", "Jun-Jul", "Ago-Sep", "Oct-Nov", "Dic"],
        [0.42, 0.10, 0.10, 0.10, 0.10, 0.10, 0.08],
        [
            ["1. Presentación del PMI, designación del referente y lanzamiento de la App", "●", "", "", "", "", ""],
            ["2. Validación de línea de base (13 alumnos de 7.º año 2027) y vínculos", "●", "●", "", "", "", ""],
            ["3. Mapa de actores, participación en Expo Apronor y mesas con entidades", "●", "●", "", "", "", ""],
            ["4. Firma y registro en SEE de convenios y actas acuerdo (Coop., APRONOR, INTA, EEAOC)", "", "●", "●", "", "", ""],
            ["5. Jornada institucional de articulación curricular (Ciclo Superior y «La Agronomía»)", "", "●", "", "", "", ""],
            ["6. Diseño de proyectos formativos (4 internos + externos) y Calendario Agroproductivo", "", "●", "●", "", "", ""],
            ["7. Desarrollo de las PP con seguimiento tutorial (200 hs reloj por alumno)", "", "●", "●", "●", "●", ""],
            ["8. Registro semanal en Bitácora Digital y monitoreo mensual en la App", "", "●", "●", "●", "●", ""],
            ["9. Evaluación conjunta con rúbricas y encuestas de valoración", "", "", "", "●", "●", ""],
            ["10. Primera encuesta digital de seguimiento a egresados", "", "", "", "●", "●", ""],
            ["11. Informe anual de evaluación y jornada de socialización con entidades", "", "", "", "", "●", "●"],
        ],
        "Elaboración propia. ● = bimestre de ejecución programada."
    )

    # Sección 8
    pdf.add_heading_1("8. Resultados y productos")
    pdf.add_heading_2("Productos")
    pdf.add_bullet("Mapa georreferenciado de actores del territorio", "actualizado para el corredor La Ramada – Burruyacú.")
    pdf.add_bullet("Convenios marco y actas acuerdo firmados y registrados en la SEE/DETyFP", "(consolidando la Cooperativa Unión y Progreso, formalizando APRONOR, INTA y EEAOC, y sumando al menos dos nuevas entidades).")
    pdf.add_bullet("Protocolo institucional de PP:", "circuito operativo, roles de tutoría bajo relación 1:20, seguro escolar y calendario agroproductivo sincronizado.")
    pdf.add_bullet("Banco de proyectos formativos de PP", "(4 internos en «La Agronomía» y rotaciones externas) y rúbrica conjunta de evaluación de capacidades.")
    pdf.add_bullet("Aplicación Web Institucional de Gestión de PP de la E.A. Mariano Ramos", "(integrada al Portal Provincial de PP de la DETyFP), con bitácora digital de las 200 horas reloj, matriz de actores, calendario agroproductivo, rúbricas y seguimiento de egresados.")
    pdf.add_bullet("Línea de base institucional verificada", "(matrícula y repitencia de 1.º a 7.º año) y primer relevamiento de egresados.")
    pdf.add_bullet("Informe anual de evaluación 2027", "socializado con la comunidad educativa y las entidades receptoras.")

    pdf.add_heading_2("Resultados esperados")
    pdf.add_bullet("", "El 100% de las PP del último año (cohorte de 13 estudiantes en 2027) planificadas, articuladas con la enseñanza del ciclo superior, registradas digitalmente (200 horas reloj) y co-evaluadas.")
    pdf.add_bullet("", "Vínculos con las entidades socioproductivas formalizados ante la SEE/DETyFP e independientes de las gestiones personales.")
    pdf.add_bullet("", "Evidencia institucional disponible en tiempo real para fortalecer la retención en el Ciclo Superior y acompañar la inserción laboral o continuidad de estudios superiores de los egresados.")
    pdf.add_bullet("", "Un dispositivo físico y digital replicable en las otras 15 escuelas agrotécnicas de la provincia de Tucumán.")

    # Sección 9: Bibliografía
    pdf.add_heading_1("9. Bibliografía")
    bibs = [
        [("F1", "Bolsa de Comercio de Rosario. (2018, 6 de julio). "), ("F3", "Tucumán y su potencial agrícola y agroindustrial."), ("F1", " https://bcr.com.ar/es/print/pdf/node/72684")],
        [("F1", "City Population. (s.f.). "), ("F3", "La Ramada (Burruyacú, Tucumán)"), ("F1", " [A partir de datos del INDEC]. Recuperado el 31 de octubre de 2026, de https://citypopulation.de/en/argentina/tucuman/burruyacú/90007050__la_ramada/")],
        [("F1", "Consejo Federal de Educación. (2008). "), ("F3", "Resolución CFE N.º 47/08: Lineamientos y criterios para la organización institucional y curricular de la educación técnico profesional correspondiente a la educación secundaria y la educación superior."), ("F1", " https://unipe.edu.ar/jctedesco/images/47-08.pdf")],
        [("F1", "Consejo Federal de Educación. (2014). "), ("F3", "Resolución CFE N.º 229/14: Criterios federales para la organización institucional y lineamientos curriculares de la educación técnico profesional de nivel secundario y superior."), ("F1", " https://des-juj.infd.edu.ar/sitio/upload/229-14_01.pdf")],
        [("F1", "Consejo Federal de Educación. (2016). "), ("F3", "Resolución CFE N.º 283/16: Mejora continua de la educación técnico profesional.")],
        [("F1", "Contexto Tucumán. (2026). "), ("F3", "La tasa de informalidad entre asalariados es del 44,8% en Tucumán."), ("F1", " https://www.contextotucuman.com/nota/411995/la-tasa-de-informalidad-entre-asalariados-es-del-44-8_por_ciento-en-tucuman.html")],
        [("F1", "Contexto Tucumán. (s.f.). "), ("F3", "El mercado laboral en Tucumán: Preocupan la informalidad y el porcentaje de jóvenes sin empleo."), ("F1", " Recuperado el 31 de octubre de 2026, de https://www.contextotucuman.com/nota/348783/el-mercado-laboral-en-tucuman-preocupan-la-informalidad-y-el-porcentaje-de-jovenes-sin-empleo.html")],
        [("F1", "Del Castillo, A. y Garay, A. (2023). Situación educativa y laboral de las juventudes rurales de Burruyacu (Tucumán, Argentina). "), ("F3", "Folia Histórica del Nordeste,"), ("F1", " (46), 89-114. https://doi.org/10.30972/fhn.4605903")],
        [("F1", "Departamento de Estadística Educativa. (s.f.). "), ("F3", "Evolución de la matrícula según departamento."), ("F1", " Dirección de Planeamiento y Calidad Educativa, Ministerio de Educación de Tucumán. Recuperado el 31 de octubre de 2026, de https://estadistica.educaciontuc.gov.ar/sistema/sistemas/pdfs/Evolucion-de-Matricula-por-departamento.pdf")],
        [("F1", "Dirección de Educación Técnica y Formación Profesional. (2026a). "), ("F3", "Informe de Actas Acuerdo Firmadas 2026 de Prácticas Profesionalizantes Externas y Relevamiento de Proyectos Internos de Prácticas Profesionalizantes"), ("F1", " [Base de datos institucional]. Ministerio de Educación de Tucumán.")],
        [("F1", "Dirección de Educación Técnica y Formación Profesional. (2026b). "), ("F3", "Relevamiento de Oferta Educativa, Matrícula por Especialidad y Padrón Georreferenciado de Escuelas Técnicas, Agrotécnicas y Centros de Formación Profesional de Tucumán"), ("F1", " [Base de datos institucional]. Ministerio de Educación de Tucumán.")],
        [("F1", "Dirección de Estadística de la Provincia de Tucumán. (s.f.). "), ("F3", "Encuesta de Condiciones de Vida de Tucumán 2023: Municipio de Burruyacú."), ("F1", " Recuperado el 27 de noviembre de 2026, de https://estadistica.tucuman.gov.ar/archivos/EncuestaCondicionesVida/2023/Burruyacu_2023.pdf")],
        [("F1", "Economis. (s.f.). "), ("F3", "Censo"), ("F1", " [Etiqueta de noticias]. Recuperado el 31 de octubre de 2026, de https://economis.com.ar/tag/censo/")],
        [("F1", "Gobierno de la República Argentina. (s.f.). "), ("F3", "Servicio de Normalización de Datos Geográficos de Argentina (Georef): Localidades del departamento Burruyacú"), ("F1", " [API]. Recuperado el 27 de noviembre de 2026, de https://apis.datos.gob.ar/georef/api/v2.0/localidades?provincia=tucuman&departamento=burruyacu")],
        [("F1", "Instituto Nacional de Estadística y Censos. (2023a). "), ("F3", "Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos: Indicadores demográficos, por sexo y edad"), ("F1", " [Cuadros 4.24 y 9.24, provincia de Tucumán]. INDEC. https://www.indec.gob.ar/indec/web/Nivel4-Tema-2-41-165")],
        [("F1", "Instituto Nacional de Estadística y Censos. (2023b). "), ("F3", "Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos: Educación"), ("F1", " [Cuadros 1.24, 2.24 y 3.24, provincia de Tucumán]. INDEC. https://censo.gob.ar/index.php/datos_definitivos_tucuman/")],
        [("F1", "Instituto Nacional de Estadística y Censos. (2024). "), ("F3", "Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos: Características económicas de la población"), ("F1", " [Cuadros 1, 3 y 6, provincia de Tucumán]. INDEC; Dirección de Estadística de la Provincia de Tucumán. https://estadistica.tucuman.gov.ar/index.php/censo-2022?id=394")],
        [("F1", "Jacinto, C. (Comp.). (2018). "), ("F3", "El secundario vale: Saberes, certificados y títulos técnicos en la inserción laboral de jóvenes."), ("F1", " Miño y Dávila.")],
        [("F1", "La Voz de San Justo. (2026). "), ("F3", "La crisis de la educación argentina, en números: Los chicos aprenden menos y el abandono crece en la secundaria."), ("F1", " https://www.lavozdesanjusto.com.ar/la-crisis-de-la-educacion-argentina-en-numeros-los-chicos-aprenden-menos-y-el-abandono-crece-en-la-secundaria")],
        [("F1", "Ley N.º 26.058 de Educación Técnico Profesional. (2005). "), ("F3", "Boletín Oficial de la República Argentina.")],
        [("F1", "Ley N.º 26.427 de Pasantías Educativas. (2008). "), ("F3", "Boletín Oficial de la República Argentina.")],
        [("F1", "Matus, C. (1987). "), ("F3", "Política, planificación y gobierno."), ("F1", " Fundación Altadir.")],
        [("F1", "Ministerio de Educación de Tucumán. (2019). "), ("F3", "Resolución Ministerial N.º 0071/5 (MEd)-19: Prácticas Profesionalizantes.")],
        [("F1", "Ministerio de Educación de Tucumán. (2025a, 7 de abril). "), ("F3", "Estudiantes de la Escuela Agrotécnica Mariano Ramos participaron en la Expo Apronor 2025."), ("F1", " https://www.educaciontuc.gov.ar/2025/04/07/estudiantes-de-la-escuela-agrotecnica-mariano-ramos-participaron-en-la-expo-apronor-2025/")],
        [("F1", "Ministerio de Educación de Tucumán. (2025b). "), ("F3", "Situación diagnóstica: Escuelas técnicas y agrotécnicas de Tucumán (Informe abril 2025)."), ("F1", " Dirección de Planeamiento y Calidad Educativa. https://estadistica.educaciontuc.gov.ar/sistema/sistemas/pdfs/SITUACION_DIAGNOSTICA_ESCUELAS_TECNICAS_Y_AGROTECNICAS_DE_TUCUMAN_Informe_Abril_2025_Boletin_Red.pdf")],
        [("F1", "Schön, D. A. (1992). "), ("F3", "La formación de profesionales reflexivos: Hacia un nuevo diseño de la enseñanza y el aprendizaje en las profesiones."), ("F1", " Paidós.")],
        [("F1", "Secretaría de Educación de la Nación. (s.f.). "), ("F3", "Base de datos por escuela 2024"), ("F1", " [Conjunto de datos]. Datos Argentina. Recuperado el 27 de noviembre de 2026, de https://datos.gob.ar/dataset/educacion-base-datos-por-escuela-2024")],
        [("F1", "Secretaría de Educación y Organización de Estados Iberoamericanos. (2025). "), ("F3", "Provincia de Tucumán: Tendencias demográficas recientes e impactos en las ofertas del nivel inicial de la educación común."), ("F1", " https://oei.int/wp-content/uploads/2026/02/tucuman.pdf")],
        [("F1", "Universidad Pedagógica Nacional. (2022). "), ("F3", "Análisis del entorno socio productivo, económico, laboral y educativo"), ("F1", " [Clase del curso La ETP en Argentina: Problemas, debates, perspectiva comparada]. Unipe Digital.")],
    ]
    for b in bibs:
        pdf.add_paragraph(b, font_size=12, line_h=24, first_indent=0.0, hanging_indent=36.0)

    pdf.save(PDF_OUT)
    try:
        pdf.save(PDF_OUT_V4)
    except PermissionError:
        pass
    print(f"PDF APA 7 generado con éxito: {PDF_OUT} ({len(pdf.pages)} páginas)")


if __name__ == "__main__":
    build_complete_pmi_pdf()
