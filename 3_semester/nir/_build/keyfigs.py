"""Ключевые цифры из результатов экспериментов (для доклада и презентации)."""

import json
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
NIR = os.path.dirname(HERE)
RES = os.path.join(NIR, "prototype", "results")

e1 = pd.read_csv(os.path.join(RES, "e1_summary.csv")).set_index("strategy")
e1raw = pd.read_csv(os.path.join(RES, "e1_raw.csv"))
e2 = pd.read_csv(os.path.join(RES, "e2_summary.csv")).set_index("window_s")
e3 = pd.read_csv(os.path.join(RES, "e3_summary.csv"))
env = json.load(open(os.path.join(RES, "environment.json"), encoding="utf-8"))

DI, MX, PR, PM = (e1.loc[k] for k in ["delete_insert", "max_id", "proposed_replace", "proposed_merge"])
GAP = DI["gap_ms_mean_mean"]
INC = DI["incomplete_reads_mean"] / DI["reads_mean"] * 100
MISS = MX["missing_mean"]
STALE = MX["stale_mean"]
OVER_R = (PR["cycle_ms_mean_mean"] / DI["cycle_ms_mean_mean"] - 1) * 100
OVER_M = (PM["cycle_ms_mean_mean"] / DI["cycle_ms_mean_mean"] - 1) * 100
FASTER_MX = (1 - MX["cycle_ms_mean_mean"] / DI["cycle_ms_mean_mean"]) * 100


def first_zero(metric):
    z = e2[e2[metric + "_mean"] == 0]
    return int(z.index.min()) if len(z) else None


W_MISS0 = first_zero("missing")
W_STALE0 = first_zero("stale")
N_RUNS = sum(len(pd.read_csv(os.path.join(RES, f"e{i}_raw.csv"))) for i in range(1, 5))
e4 = pd.read_csv(os.path.join(RES, "e4_summary.csv"))


def e4v(dc, strat, m):
    r = e4[(e4.cycle_s == dc) & (e4.strategy == strat)].iloc[0]
    return r[m + "_mean"]


LAT5 = e4v(300, "proposed_replace", "lat_mean_s") / 60
LAT60 = e4v(3600, "proposed_replace", "lat_mean_s") / 60
PROC5 = e4v(300, "proposed_replace", "proc_s_per_h")
PROC60 = e4v(3600, "proposed_replace", "proc_s_per_h")
AMP5 = e4v(300, "proposed_replace", "read_amp")


def e3v(rate, strat, m):
    r = e3[(e3.rate_per_s == rate) & (e3.strategy == strat)].iloc[0]
    return r[m + "_mean"]


def f(x, d=0):
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


# максимальная надбавка издержек метода к DELETE + INSERT по всем сериям (цикл E1/E3, обработка E4)
OVER_MAX = max([OVER_R]
               + [(e3v(r, "proposed_replace", "cycle_ms_mean") / e3v(r, "delete_insert", "cycle_ms_mean") - 1) * 100 for r in (25, 100, 400)]
               + [(e4v(c, "proposed_replace", "proc_s_per_h") / e4v(c, "delete_insert", "proc_s_per_h") - 1) * 100 for c in (300, 900, 1800, 3600)])


# контрольная серия E5 на BigQuery
e5 = pd.read_csv(os.path.join(RES, "e5_summary.csv")).set_index("strategy")
_e5raw = pd.read_csv(os.path.join(RES, "e5_raw.csv"))
N5 = len(_e5raw)
B_GAP_S = e5.loc["delete_insert", "gap_ms_mean_mean"] / 1000
B_INC = e5.loc["delete_insert", "incomplete_reads_mean"] / e5.loc["delete_insert", "reads_mean"] * 100
B_OVER_R = (e5.loc["proposed_replace", "cycle_ms_mean_mean"] / e5.loc["delete_insert", "cycle_ms_mean_mean"] - 1) * 100
B_OVER_M = (e5.loc["proposed_merge", "cycle_ms_mean_mean"] / e5.loc["delete_insert", "cycle_ms_mean_mean"] - 1) * 100
B_CYCLE_M_S = e5.loc["proposed_merge", "cycle_ms_mean_mean"] / 1000
_gb = _e5raw.groupby("strategy")["gb_billed"].mean()
B_MERGE_GB = (1 - _gb["proposed_merge"] / _gb["proposed_replace"]) * 100
