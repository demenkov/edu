"""Полная сборка комплекта: отчёт (2 прохода для номеров страниц в содержании),
задание, график, доклад, презентация. Рендер через LibreOffice — для проверки."""

import json
import os
import re
import subprocess
import sys

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
NIR = os.path.dirname(HERE)
PY = sys.executable
SOFFICE = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
RENDER = os.environ.get("RENDER_DIR", os.path.join(HERE, "render"))


def run(*args):
    subprocess.run([PY, *args], cwd=HERE, check=True)


def to_pdf(path):
    os.makedirs(RENDER, exist_ok=True)
    subprocess.run([SOFFICE, "--headless", "--convert-to", "pdf", "--outdir", RENDER, path],
                   check=True, capture_output=True)
    return os.path.join(RENDER, os.path.splitext(os.path.basename(path))[0] + ".pdf")


def norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def find_pages(pdf, toc):
    doc = fitz.open(pdf)
    texts = [norm(p.get_text()) for p in doc]
    pages, start = {}, 2  # после страницы содержания
    for _, title in toc:
        key = norm(title)[:45]
        for i in range(start, len(texts)):
            if key in texts[i]:
                pages[title] = i + 1
                start = i
                break
    return pages, len(doc)


def main():
    from build_report import OUT, TOC
    run("build_forms.py")
    run("build_report.py")
    pages, n = find_pages(to_pdf(OUT), TOC)
    tmp = os.path.join(HERE, "toc.json")
    json.dump(pages, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
    run("build_report.py", tmp)
    pdf = to_pdf(OUT)
    pages2, n = find_pages(pdf, TOC)
    if pages2 != pages:
        json.dump(pages2, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
        run("build_report.py", tmp)
        pdf = to_pdf(OUT)
    os.remove(tmp)
    bib = pages2.get("СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ")
    app = pages2.get("ПРИЛОЖЕНИЕ А. UML- и ER-модели метода")
    print(f"Отчёт: {n} стр. всего; до приложений — {app - 1 if app else '?'} стр.; список источников с {bib} стр.")
    print(json.dumps(pages2, ensure_ascii=False, indent=1))
    run("build_talk.py")
    run("build_slides.py")


if __name__ == "__main__":
    main()
