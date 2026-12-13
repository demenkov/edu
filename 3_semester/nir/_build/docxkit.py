"""Мини-набор функций для сборки docx в оформлении отчёта 2 семестра
(Times New Roman 14, межстрочный 1,5, абзацный отступ 1,25 см, подписи курсивом 12)."""

import copy
import re

from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_BREAK, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

BULLET_NUM_ID = "74"


TEXT_FILTER = None  # функция str -> str, применяется ко всему тексту, кроме кода


class Builder:
    def __init__(self, doc, anchor_body_end=True):
        self.doc = doc
        self.body = doc.element.body
        self.sectPr = self.body.find(qn("w:sectPr"))

    # --- низкоуровневое -------------------------------------------------
    def _p(self):
        p = OxmlElement("w:p")
        self.sectPr.addprevious(p)
        from docx.text.paragraph import Paragraph
        return Paragraph(p, self.doc._body)

    @staticmethod
    def _fmt(par, line=360, before=0, after=0, first=None, jc="both", style="Normal",
             keep_next=False, left=None):
        pPr = par._p.get_or_add_pPr()
        ps = OxmlElement("w:pStyle")
        ps.set(qn("w:val"), style)
        pPr.insert(0, ps)
        if keep_next:
            pPr.append(OxmlElement("w:keepNext"))
        sp = OxmlElement("w:spacing")
        sp.set(qn("w:lineRule"), "auto")
        sp.set(qn("w:line"), str(line))
        sp.set(qn("w:before"), str(before))
        sp.set(qn("w:after"), str(after))
        pPr.append(sp)
        if first is not None or left is not None:
            ind = OxmlElement("w:ind")
            if left is not None:
                ind.set(qn("w:left"), str(left))
            if first is not None:
                ind.set(qn("w:firstLine"), str(first))
            pPr.append(ind)
        j = OxmlElement("w:jc")
        j.set(qn("w:val"), jc)
        pPr.append(j)

    @staticmethod
    def _runs(par, text, size=14, italic=False, bold=False, font="Times New Roman", markup=True):
        # **жирный**, __курсив__ — простая разметка; для кода (markup=False) текст идёт как есть
        if not markup:
            r = par.add_run(text)
            r.font.name = font
            r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), font)
            r.font.size = Pt(size)
            return
        if TEXT_FILTER and font != "Courier New":
            text = TEXT_FILTER(text)
        text = text.replace(" %", "\u00a0%").replace(" мс", "\u00a0мс")
        for part in re.split(r"(\*\*.+?\*\*|__.+?__)", text):
            if not part:
                continue
            b, i = bold, italic
            if part.startswith("**"):
                part, b = part[2:-2], True
            elif part.startswith("__"):
                part, i = part[2:-2], True
            r = par.add_run(part)
            r.font.name = font
            r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), font)
            r.font.size = Pt(size)
            r.bold = b or None
            r.italic = i or None

    # --- блоки ----------------------------------------------------------
    def h1(self, text, page_break=True, center=False):
        p = self._p()
        # методические указания: заголовки глав — прописными, полужирным, по центру
        self._fmt(p, before=0, after=240, jc="center", style="Heading1", keep_next=True, first=None)
        if page_break:  # «с новой страницы» свойством абзаца — без пустого абзаца-разрыва
            p.paragraph_format.page_break_before = True
        self._runs(p, text, bold=True)
        return p

    def h2(self, text):
        p = self._p()
        self._fmt(p, before=200, after=120, jc="left", style="Heading2", keep_next=True, first=709)
        self._runs(p, text, bold=True)
        return p

    def para(self, text, first=709, jc="both", size=14, line=360, italic=False,
             before=0, after=0, keep_next=False):
        p = self._p()
        self._fmt(p, line=line, first=first, jc=jc, before=before, after=after,
                  keep_next=keep_next)
        self._runs(p, text, size=size, italic=italic)
        return p

    def bullet(self, text):
        p = self._p()
        self._fmt(p, style="ListParagraph", jc="both")
        pPr = p._p.get_or_add_pPr()
        numPr = OxmlElement("w:numPr")
        il = OxmlElement("w:ilvl")
        il.set(qn("w:val"), "0")
        ni = OxmlElement("w:numId")
        ni.set(qn("w:val"), BULLET_NUM_ID)
        numPr.append(il)
        numPr.append(ni)
        pPr.insert(1, numPr)
        self._runs(p, text)
        return p

    def numbered(self, n, text, size=14):
        p = self._p()
        self._fmt(p, first=709, jc="both")
        self._runs(p, f"{n}. {text}", size=size)
        return p

    def caption(self, text, before=60, after=160, keep_next=False):
        p = self._p()
        self._fmt(p, before=before, after=after, jc="center", keep_next=keep_next)
        self._runs(p, text, size=12, italic=True)
        return p

    def table_caption(self, text):
        p = self._p()
        self._fmt(p, before=120, after=60, jc="left", keep_next=True)
        self._runs(p, text, size=12, italic=True)
        return p

    def picture(self, path, width_cm):
        p = self._p()
        self._fmt(p, line=240, before=120, after=20, jc="center", keep_next=True)
        p.add_run().add_picture(path, width=Cm(width_cm))
        return p

    def code(self, text, size=9):
        for line in text.rstrip("\n").split("\n"):
            p = self._p()
            self._fmt(p, line=240, jc="left")
            self._runs(p, line if line else " ", size=size, font="Courier New", markup=False)

    def page_break(self):
        p = self._p()
        self._fmt(p, line=240, jc="left")
        p.add_run().add_break(WD_BREAK.PAGE)

    @staticmethod
    def _fld(p, kind, instr=None):
        r = OxmlElement("w:r")
        if instr is not None:
            t = OxmlElement("w:instrText")
            t.set(qn("xml:space"), "preserve")
            t.text = instr
            r.append(t)
        else:
            c = OxmlElement("w:fldChar")
            c.set(qn("w:fldCharType"), kind)
            r.append(c)
        p._p.append(r)

    def toc_line(self, text, page, level, first=False, last=False):
        """Строка автоматического содержания: поле TOC с готовыми (кешированными) строками;
        в Word обновляется по F9 по стилям заголовков."""
        p = self._p()
        self._fmt(p, line=360, jc="left", left=0 if level == 1 else 284)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(16.5), WD_TAB_ALIGNMENT.RIGHT,
                                                  WD_TAB_LEADER.DOTS)
        if first:
            self._fld(p, "begin")
            self._fld(p, None, ' TOC \\o "1-2" \\h \\z \\u ')
            self._fld(p, "separate")
        self._runs(p, f"{text}\t{page}")
        if last:
            self._fld(p, "end")

    def table(self, rows, widths_cm, size=11, header=True, align=None, keep=None):
        if keep is None:  # небольшие таблицы не разрываются между страницами
            keep = len(rows) <= 8
        t = self.doc.add_table(rows=len(rows), cols=len(rows[0]))
        self.sectPr.addprevious(t._tbl)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblPr = t._tbl.tblPr
        lay = OxmlElement("w:tblLayout")
        lay.set(qn("w:type"), "fixed")
        after = tblPr.find(qn("w:tblCellMar"))
        if after is None:
            after = tblPr.find(qn("w:tblLook"))
        if after is not None:
            after.addprevious(lay)
        else:
            tblPr.append(lay)
        for ri, row in enumerate(rows):
            tr = t.rows[ri]
            trPr0 = tr._tr.get_or_add_trPr()
            cs = OxmlElement("w:cantSplit")
            trPr0.append(cs)
            if ri == 0 and header:
                trPr = tr._tr.get_or_add_trPr()
                th = OxmlElement("w:tblHeader")
                th.set(qn("w:val"), "true")
                trPr.append(th)
            for ci, val in enumerate(row):
                cell = tr.cells[ci]
                cell.width = Cm(widths_cm[ci])
                tcPr = cell._tc.get_or_add_tcPr()
                b = OxmlElement("w:tcBorders")
                for side in ("top", "left", "bottom", "right"):
                    e = OxmlElement(f"w:{side}")
                    e.set(qn("w:val"), "single")
                    e.set(qn("w:sz"), "4")
                    e.set(qn("w:space"), "0")
                    e.set(qn("w:color"), "808080")
                    b.append(e)
                tcPr.append(b)
                if ri == 0 and header:
                    shd = OxmlElement("w:shd")
                    shd.set(qn("w:val"), "clear")
                    shd.set(qn("w:fill"), "D9E2F3")
                    tcPr.append(shd)
                va = OxmlElement("w:vAlign")
                va.set(qn("w:val"), "center")
                tcPr.append(va)
                par = cell.paragraphs[0]
                jc = "center" if (ri == 0 and header) else (align[ci] if align else "left")
                self._fmt(par, line=240, jc=jc, keep_next=keep and ri < len(rows) - 1)
                self._runs(par, str(val), size=size, bold=(ri == 0 and header))
        grid = t._tbl.tblGrid
        for gc, w in zip(grid.findall(qn("w:gridCol")), widths_cm):
            gc.set(qn("w:w"), str(int(w * 567)))
        # отступ после таблицы
        self.para("", line=240)
        return t


def clear_after(doc, keep_paragraphs):
    """Удаляет всё содержимое тела после первых keep_paragraphs абзацев (кроме sectPr)."""
    body = doc.element.body
    kids = [k for k in body.iterchildren() if k.tag != qn("w:sectPr")]
    count = 0
    cut = None
    for i, k in enumerate(kids):
        if k.tag == qn("w:p"):
            count += 1
            if count == keep_paragraphs:
                cut = i
                break
    for k in kids[cut + 1:]:
        body.remove(k)


def set_par_text(par, text):
    runs = par.runs
    if not runs:
        par.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)


def deep(el):
    return copy.deepcopy(el)
