"""Рисунок 3.1 — схема экспериментального стенда."""

import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402


def box(ax, x, y, w, h, title, sub, fc):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=fc, ec="#404040", lw=1))
    ax.text(x + w / 2, y + h * 0.66, title, ha="center", va="center", fontsize=9.5, weight="bold")
    ax.text(x + w / 2, y + h * 0.3, sub, ha="center", va="center", fontsize=7.8)


def arrow(ax, x1, y1, x2, y2, label="", dy=0.12):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=12,
                                 lw=1.1, color="#404040"))
    if label:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + dy, label, ha="center", fontsize=7.5)


def main(out):
    fig, ax = plt.subplots(figsize=(10, 3.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.6)
    ax.axis("off")
    box(ax, 0.1, 2.1, 1.9, 1.1, "Генератор нагрузки", "λ, задержки фиксации,\nобновления, seed", "#f2f2f2")
    box(ax, 2.6, 2.1, 2.0, 1.1, "Источник (OLTP)", "DuckDB; строка видна,\nесли commit_ts ≤ T", "#fde9d9")
    box(ax, 5.2, 2.1, 1.4, 1.1, "CSV-файл", "выгрузка\nпорции", "#f2f2f2")
    box(ax, 7.2, 1.6, 2.7, 1.9, "", "", "#dbe5f1")
    ax.text(8.55, 1.95, "Хранилище (DuckDB)", ha="center", fontsize=9.5, weight="bold")
    box(ax, 7.4, 2.45, 1.0, 0.7, "staging", "клон target", "#ffffff")
    box(ax, 8.7, 2.45, 1.0, 0.7, "target", "целевая", "#ffffff")
    arrow(ax, 8.4, 2.8, 8.7, 2.8)
    box(ax, 2.6, 0.2, 2.0, 1.1, "Стратегия", "DELETE+INSERT | max(id) |\nпредложенный (замена/MERGE)", "#e2efda")
    box(ax, 7.2, 0.2, 1.3, 1.1, "Поток-аналитик", "count(*) без пауз", "#fff2cc")
    box(ax, 8.6, 0.2, 1.3, 1.1, "Оценка", "пропуски,\nустаревшие, дубли", "#fff2cc")
    arrow(ax, 2.0, 2.65, 2.6, 2.65, "события")
    arrow(ax, 4.6, 2.65, 5.2, 2.65, "SELECT")
    arrow(ax, 6.6, 2.65, 7.2, 2.65, "COPY")
    arrow(ax, 3.6, 1.3, 3.6, 2.1, "цикл каждые Δ = 300 с", dy=0)
    arrow(ax, 4.6, 0.75, 7.25, 1.75, "")
    arrow(ax, 7.85, 1.3, 7.85, 1.6)
    arrow(ax, 9.25, 1.3, 9.25, 1.6)
    fig.tight_layout()
    fig.savefig(out, dpi=200)


if __name__ == "__main__":
    main(sys.argv[1])
