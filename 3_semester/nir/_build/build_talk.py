"""Доклад (Word) на 5–7 минут: 600–900 слов."""

import os

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

import keyfigs as N
from talk import slides_text

OUT = os.path.join(N.NIR, "12-25РПмз_Деменков_доклад_НИР.docx")


def main():
    d = docx.Document()
    sec = d.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin, sec.right_margin = Cm(3), Cm(1.5)
    sec.top_margin = sec.bottom_margin = Cm(2)
    st = d.styles["Normal"]
    st.font.name = "Times New Roman"
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    st.font.size = Pt(14)
    st.paragraph_format.line_spacing = 1.5
    st.paragraph_format.space_after = Pt(0)

    def par(t, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=True, size=14, after=0):
        p = d.add_paragraph()
        p.alignment = align
        if indent:
            p.paragraph_format.first_line_indent = Cm(1.25)
        p.paragraph_format.space_after = Pt(after)
        r = p.add_run(t)
        r.bold, r.italic = bold, italic
        r.font.size = Pt(size)
        return p

    par("ДОКЛАД", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    par("по итогам производственной практики (научно-исследовательская работа), 3 семестр",
        align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    par("«Методы оптимизации хранения и обработки данных при синхронизации разнородных источников с аналитическим хранилищем»",
        bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    par("Деменков И.М., группа 12-25 РПмз. Научный руководитель — д.т.н., профессор Гришин И.Ю.",
        align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=12)

    total = 0
    for i, (title, body) in enumerate(slides_text(), 1):
        par(f"Слайд {i}. {title}", italic=True, indent=False, size=12)
        par(body, after=6)
        total += len(body.split())
    zoom = d.settings.element.find(qn("w:zoom"))
    if zoom is not None and zoom.get(qn("w:percent")) is None:
        zoom.set(qn("w:percent"), "100")
    d.save(OUT)
    print(OUT, total, "слов")


if __name__ == "__main__":
    main()
