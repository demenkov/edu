# -*- coding: utf-8 -*-
"""Презентация НИР, 3 семестр: 10 слайдов по табл. 8 методических указаний;
текст не мельче 20 пт, не более 7 строк по 7 слов на слайде."""

import os

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

import keyfigs as N
import ref
from talk import slides_text

NAVY, TEAL, VIOLET, GREEN, RED, AMBER = "0F2A43", "0E8C8B", "6D5BA6", "2E8B6F", "B5473A", "C98A1B"
CARD, MUTED, BODY = "F4F8FB", "5B6B7B", "33475B"
HEAD, SANS = "Century Schoolbook", "Calibri"
OUT = os.path.join(N.NIR, "12-25РПмз_Деменков_презентация_НИР.pptx")

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
NOTES = slides_text()


def rgb(h):
    return RGBColor.from_string(h)


def box(slide, x, y, w, h, fill=None, shape=MSO_SHAPE.RECTANGLE, line=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill)
    else:
        s.fill.background()
    if line:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(0.75)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.06
    return s


def text(slide, x, y, w, h, runs, size=16, color=NAVY, font=SANS, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, italic=False, spacing=6):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, 0)
    paras = runs if isinstance(runs, list) else [runs]
    for i, p in enumerate(paras):
        par = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        par.alignment = align
        par.space_after = Pt(spacing)
        segs = p if isinstance(p, tuple) else ((p, {}),) if isinstance(p, str) else p
        if isinstance(p, str):
            segs = ((p, {}),)
        for seg, opt in segs:
            r = par.add_run()
            r.text = seg
            r.font.name = opt.get("font", font)
            r.font.size = Pt(opt.get("size", size))
            r.font.bold = opt.get("bold", bold)
            r.font.italic = opt.get("italic", italic)
            r.font.color.rgb = rgb(opt.get("color", color))
    return tb


def bullets(slide, x, y, w, h, items, size=16, color=NAVY):
    tb = text(slide, x, y, w, h, items, size=size, color=color, spacing=10)
    for par in tb.text_frame.paragraphs:
        pPr = par._p.get_or_add_pPr()
        pPr.set("marL", str(Inches(0.28)))
        pPr.set("indent", str(-Inches(0.28)))
        from pptx.oxml.ns import qn
        bu = pPr.makeelement(qn("a:buChar"), {"char": "•"})
        pPr.append(bu)
    return tb


def header(slide, n, section, title):
    text(slide, 0.7, 0.42, 12, 0.3, section.upper(), size=12, color=TEAL, bold=True)
    text(slide, 0.7, 0.72, 12, 0.8, title, size=28, font=HEAD, bold=True)
    text(slide, 0.7, 7.08, 9, 0.3, "Деменков И.М. · гр. 12-25 РПмз · НИР, 3 семестр", size=9, color=MUTED)
    text(slide, 12.13, 7.08, 0.5, 0.3, str(n), size=9, color=MUTED, align=PP_ALIGN.RIGHT)


def new_slide(i):
    s = prs.slides.add_slide(BLANK)
    s.notes_slide.notes_text_frame.text = NOTES[i][1]
    return s


def card(slide, x, y, w, h, title, body, color=TEAL, body_size=16):
    box(slide, x, y, w, h, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(slide, x + 0.25, y + 0.18, w - 0.5, 0.35, title, size=14, color=color, bold=True)
    text(slide, x + 0.25, y + 0.6, w - 0.5, h - 0.75, body, size=body_size, color=BODY)


def dark_bg(slide):
    box(slide, 0, 0, 13.333, 7.5, NAVY)
    box(slide, 9.7, -1.2, 5.2, 5.2, TEAL, MSO_SHAPE.OVAL)
    box(slide, 10.8, 3.6, 4.6, 4.6, VIOLET, MSO_SHAPE.OVAL)


def style_chart(ch, size=11):
    ch.font.size = Pt(size)
    ch.font.name = SANS
    ch.font.color.rgb = rgb(BODY)


MIN = 20  # минимальный кегль по методическим указаниям


def header(slide, n, title):
    text(slide, 0.7, 0.45, 12, 0.9, title, size=32, font=HEAD, bold=True)
    text(slide, 11.9, 6.85, 0.75, 0.4, str(n), size=MIN, color=MUTED, align=PP_ALIGN.RIGHT)


def band(slide, y, runs, h=0.95, fill="E6F4F3", size=22):
    box(slide, 0.7, y, 11.9, h, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(slide, 1.0, y, 11.3, h, runs, size=size, anchor=MSO_ANCHOR.MIDDLE)


def card(slide, x, y, w, h, title, body, color=TEAL):
    box(slide, x, y, w, h, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(slide, x + 0.25, y + 0.2, w - 0.5, 0.5, title, size=22, color=color, bold=True)
    text(slide, x + 0.25, y + 0.85, w - 0.5, h - 1.0, body, size=MIN, color=BODY)


def style_chart(ch, size=MIN):
    ch.font.size = Pt(size)
    ch.font.name = SANS
    ch.font.color.rgb = rgb(BODY)


def line_chart(slide, x, y, w, h, cats, vals, color, xt):
    cd = CategoryChartData()
    cd.categories = cats
    cd.add_series("s", vals)
    ch = slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    style_chart(ch)
    ch.has_title = False
    ch.has_legend = False
    ser = ch.plots[0].series[0]
    ser.format.line.color.rgb = rgb(color)
    ser.format.line.width = Pt(3)
    ser.smooth = False
    ser.marker.format.fill.solid()
    ser.marker.format.fill.fore_color.rgb = rgb(color)
    ser.marker.format.line.color.rgb = rgb(color)
    ch.category_axis.has_title = True
    ch.category_axis.axis_title.text_frame.text = xt
    ch.category_axis.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(MIN)
    ch.value_axis.major_gridlines.format.line.color.rgb = rgb("E3E8EE")
    ch.value_axis.format.line.fill.background()
    return ch


# 1 — титульный
s = new_slide(0)
dark_bg(s)
text(s, 0.7, 1.2, 11.5, 0.5, "НИР · 3 семестр · экспериментально-обобщающий этап", size=MIN, color="8FE3D6", bold=True)
text(s, 0.7, 1.9, 9.2, 2.8, "Методы оптимизации хранения и обработки данных при синхронизации разнородных источников с аналитическим хранилищем", size=34, font=HEAD, bold=True, color="FFFFFF")
text(s, 0.7, 5.3, 9.2, 1.4, ["Деменков И.М., группа 12-25 РПмз",
                             "Руководитель: д.т.н., профессор Гришин И.Ю."], size=MIN, color="E4EDF5")

# 2 — актуальность и проблема
s = new_slide(1)
header(s, 2, "Частая синхронизация ломала данные")
card(s, 0.7, 1.8, 3.8, 2.9, "Цикл 60 → 5 мин", "Изменения нужны в аналитике быстрее", TEAL)
card(s, 4.75, 1.8, 3.8, 2.9, "DELETE + INSERT", "Данные пропадали на каждом запуске", RED)
card(s, 8.8, 1.8, 3.8, 2.9, "Курсор по max(id)", "Теряет поздно зафиксированные строки", AMBER)
band(s, 5.1, [(("Задача: ", {"bold": True, "color": TEAL}), ("устранить оба дефекта при частом цикле", {}))])

# 3 — цель, объект, предмет, задачи
s = new_slide(2)
header(s, 3, "Цель, объект, предмет, задачи")
rows = [("Цель", "метод синхронизации без окна и пропусков", 0.6),
        ("Объект", "Процессы хранения и обработки данных при синхронизации с хранилищем", 0.6),
        ("Предмет", "Методы оптимизации хранения и обработки, в т. ч. стратегии инкрементальной загрузки", 0.95),
        ("Задачи", "2 сем.: обзор, постановка, модель метода\n3 сем.: прототип, эксперимент, сравнение, выводы", 0.95)]
y = 1.4
for k, v, h in rows:
    box(s, 0.7, y, 11.9, h, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 0.9, y, 1.5, h, k, size=MIN, color=TEAL, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 2.35, y, 10.15, h, v.split("\n"), size=MIN, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    y += h + 0.1

# 4 — обзор и «зазор»
s = new_slide(3)
header(s, 4, "Обзор: чего не хватает аналогам")
rows = [["Подход", "Окно", "Пропуски", "Ограничение"],
        ["Полная перезагрузка", "есть", "нет", "перечитывает всю таблицу"],
        ["DELETE + INSERT", "есть", "нет", "данные «мигают»"],
        ["Инкремент max(id)", "нет", "есть", "не видит обновлений"],
        ["CDC", "нет", "нет", "нужен журнал транзакций"]]
tbl = s.shapes.add_table(len(rows), 4, Inches(0.7), Inches(1.75), Inches(11.9), Inches(3.5)).table
for ci, w in enumerate([3.6, 1.6, 2.0, 4.7]):
    tbl.columns[ci].width = Inches(w)
for ri, row in enumerate(rows):
    for ci, val in enumerate(row):
        c = tbl.cell(ri, ci)
        c.text = val
        r = c.text_frame.paragraphs[0].runs[0]
        r.font.size = Pt(22)
        r.font.name = SANS
        r.font.bold = ri == 0
        bad = (ci == 1 and val == "есть") or (ci == 2 and val == "есть")
        r.font.color.rgb = rgb("FFFFFF" if ri == 0 else (RED if bad else NAVY))
        c.fill.solid()
        c.fill.fore_color.rgb = rgb(NAVY if ri == 0 else ("FFFFFF" if ri % 2 else CARD))
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
band(s, 5.6, [(("Нужно: ", {"bold": True, "color": TEAL}), ("без окна, без пропусков, без журнала", {}))])

# 5 — метод
s = new_slide(4)
header(s, 5, "Метод: клон, окно W, атомарная замена")
steps = [("1. Клон", "staging — копия целевой таблицы", VIOLET),
         ("2. Граница", "min(id) строк за окно W", TEAL),
         ("3. Загрузка", "строки от границы в staging", TEAL),
         ("4. Замена", "одна транзакция или MERGE", GREEN)]
for i, (t, d, c) in enumerate(steps):
    x = 0.7 + i * 3.05
    box(s, x, 1.8, 2.75, 2.5, c, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.2, 1.95, 2.35, 0.6, t, size=24, color="FFFFFF", bold=True, font=HEAD)
    text(s, x + 0.2, 2.7, 2.35, 1.5, d, size=MIN, color="FFFFFF")
    if i < 3:
        a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + 2.78), Inches(2.85), Inches(0.24), Inches(0.4))
        a.fill.solid(); a.fill.fore_color.rgb = rgb(MUTED); a.line.fill.background()
band(s, 4.75, ["Транзакция → читатели не видят пустых данных",
               "W ≥ Δ + dmax → поздние строки не теряются"], h=1.6)

# 6 — эксперимент
s = new_slide(5)
header(s, 6, "Эксперимент: прототип и методика")
def node(slide, x, y, w, h, label, fill):
    box(slide, x, y, w, h, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(slide, x + 0.1, y, w - 0.2, h, label, size=MIN, color="FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def arrow(slide, x, y, w=0.3, h=0.36, shape=MSO_SHAPE.RIGHT_ARROW):
    a = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    a.fill.solid(); a.fill.fore_color.rgb = rgb(MUTED); a.line.fill.background()


# схема стенда — нативными фигурами, текст 20 пт
for i, (lab, col) in enumerate([("Генератор", VIOLET), ("Источник", NAVY), ("CSV", MUTED), ("Хранилище", TEAL)]):
    x = 0.7 + i * 1.95
    node(s, x, 2.0, 1.75, 1.0, lab, col)
    if i < 3:
        arrow(s, x + 1.77, 2.32, 0.16)
arrow(s, 0.7 + 3 * 1.95 + 0.7, 3.08, 0.36, 0.45, MSO_SHAPE.DOWN_ARROW)
node(s, 0.7 + 1.95, 3.65, 3.65, 1.0, "Стратегии синхронизации", GREEN)
node(s, 0.7 + 3 * 1.95, 3.65, 1.75, 1.0, "Аналитик", AMBER)
node(s, 0.7 + 1.95, 5.0, 5.6, 0.9, "Сверка с эталоном → метрики", RED)
facts = [f"Python {N.env['python'][:3]} + DuckDB {N.env['duckdb'][:3]}",
         "Baseline: DELETE + INSERT, max(id)",
         "100 транз./с, ≈ 720 тыс. строк",
         f"4 серии, {N.N_RUNS} прогонов",
         f"+ {N.N5} прогонов на BigQuery",
         "5 seed (BigQuery — 3): среднее, СКО, 95 % ДИ"]
bullets(s, 8.75, 1.9, 4.1, 4.6, facts, size=MIN, color=NAVY)

# 7 — результаты: сравнение
s = new_slide(6)
header(s, 7, "Ноль дефектов в DuckDB и в BigQuery")
stats = [(f"{N.f(N.GAP)} мс", "окно у DELETE + INSERT", RED),
         (f"{N.f(N.MISS)}", "строк потеряно max(id) за 2 ч", AMBER),
         ("0", "дефектов у метода", GREEN)]
for i, (big, lab, c) in enumerate(stats):
    y = 1.75 + i * 1.45
    box(s, 0.7, y, 5.0, 1.3, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 0.95, y, 1.9, 1.3, big, size=36, font=HEAD, bold=True, color=c, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 2.9, y, 2.7, 1.3, lab, size=MIN, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
text(s, 6.1, 1.7, 6.5, 0.5, "Длительность цикла в DuckDB, мс (n = 5)", size=MIN, color=NAVY, bold=True)
cd = CategoryChartData()
cd.categories = ["DEL+INS", "max(id)", "Замена", "MERGE"]
cd.add_series("Длительность цикла, мс", [round(N.e1.loc[k, "cycle_ms_mean_mean"]) for k in ["delete_insert", "max_id", "proposed_replace", "proposed_merge"]])
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(6.0), Inches(2.2), Inches(6.6), Inches(3.9), cd).chart
style_chart(ch)
ch.has_title = False
ch.has_legend = False
pl = ch.plots[0]
pl.has_data_labels = True
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
pl.data_labels.font.size = Pt(MIN)
pl.gap_width = 60
for idx, c in enumerate([RED, AMBER, TEAL, GREEN]):
    pt = pl.series[0].points[idx]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = rgb(c)
ch.value_axis.has_major_gridlines = True
ch.value_axis.major_gridlines.format.line.color.rgb = rgb("E3E8EE")
ch.value_axis.format.line.fill.background()
band(s, 6.15, [(("BigQuery: ", {"bold": True, "color": TEAL}), (f"окно DEL+INS {N.f(N.B_GAP_S, 1)} с, у метода 0; цикл +{N.f(N.B_OVER_M)}–{N.f(N.B_OVER_R)} %", {}))], h=0.65, size=MIN)

# 8 — результаты: окно W и период цикла
s = new_slide(7)
header(s, 8, "Окно W и частота синхронизации")
ws = [int(w) for w in N.e2.index]
p4 = N.e4[N.e4.strategy == "proposed_replace"].sort_values("cycle_s")
text(s, 0.7, 1.65, 5.9, 0.5, "Пропущено строк за 2 ч", size=MIN, color=NAVY, bold=True)
line_chart(s, 0.6, 2.1, 6.0, 3.4, [str(w) for w in ws], [round(v) for v in N.e2["missing_mean"]], RED, "окно W, с")
text(s, 6.9, 1.65, 5.7, 0.5, "Задержка видимости, мин", size=MIN, color=NAVY, bold=True)
line_chart(s, 6.8, 2.1, 5.8, 3.4, [str(int(c // 60)) for c in p4.cycle_s], [round(v / 60, 1) for v in p4["lat_mean_s_mean"]], TEAL, "период цикла Δ, мин")
band(s, 5.75, [f"Пропусков нет при W ≥ {N.W_MISS0} с",
               f"5-минутный цикл: данные свежее в {N.f(N.LAT60 / N.LAT5, 0)} раз"], h=1.15, size=MIN)

# 9 — выводы
s = new_slide(8)
dark_bg(s)
text(s, 0.7, 0.6, 9, 0.9, "Выводы и связь с ВКР", size=34, font=HEAD, bold=True, color="FFFFFF")
items = ["Метод устраняет окно и пропуски строк",
         f"Издержки: +{N.f(N.OVER_M)}–{N.f(N.OVER_MAX)} % DuckDB, +{N.f(N.B_OVER_M)}–{N.f(N.B_OVER_R)} % BigQuery",
         "Правило окна W ≥ Δ + dmax; режим MERGE",
         f"5-минутный цикл: данные свежее в {N.f(N.LAT60 / N.LAT5, 0)} раз",
         "ВКР: промышленные объёмы, адаптивное W"]
bullets(s, 0.7, 1.9, 9.0, 4.5, items, size=24, color="FFFFFF")

# 10 — заключительный
s = new_slide(9)
dark_bg(s)
text(s, 0.7, 2.6, 9, 1.0, "Спасибо за внимание", size=44, font=HEAD, bold=True, color="FFFFFF")
text(s, 0.7, 3.8, 9, 0.6, "Готов ответить на вопросы", size=24, color="CADCEC")
text(s, 0.7, 5.6, 9, 0.9, ["Деменков И.М., группа 12-25 РПмз"], size=MIN, color="E4EDF5")

prs.save(OUT)
print(OUT)
