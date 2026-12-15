"""Figures for the README from results/*.csv (run after run_benchmark.py
with --lags 1 and --lags 10, and run_real.py)."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#9c9c9c"
TEXT, TEXT2 = "#191919", "#666666"
plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": "#d0d0d0", "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#ececec",
    "grid.linewidth": 0.8, "axes.axisbelow": True,
})
OUT = Path("figures")
OUT.mkdir(exist_ok=True)


def fig_fdr():
    a1 = pd.read_csv("results/partA_replications.csv")
    a10 = pd.read_csv("results/partA_replications_lags10.csv")
    rows = []
    for K in [0, 10, 50]:
        for fat in [False, True]:
            lab = f"K = {K}, {'fat tails + regimes' if fat else 'Gaussian'}"
            sub = lambda d, m: d[(d.K == K) & (d.fat_tails == fat) & (d.method == m)].fdp
            pick = lambda d, m: sub(d, m).mean()
            x = sub(a1, "eg_bh")
            ci = 1.96 * x.std(ddof=1) / np.sqrt(len(x))
            rows.append((lab, pick(a1, "eg_bh"), pick(a10, "eg_bh"), pick(a1, "eg_by"), ci))
    rows = rows[::-1]
    y = np.arange(len(rows))
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    ax.axvline(0.10, color=TEXT, lw=1.2, ls=(0, (4, 3)))
    ax.text(0.105, -0.45, "target q = 0.10", color=TEXT, fontsize=9, va="center")
    for k, (name, color, marker) in enumerate([("BH, 1 lag (D4 protocol)", BLUE, "o"),
                                               ("BH, 10 lags", BLUE, "D"),
                                               ("BY, 1 lag", ORANGE, "s")]):
        vals = [r[k + 1] for r in rows]
        face = color if k != 1 else "white"
        ax.scatter(vals, y, s=64, color=face, edgecolor=color, linewidth=2,
                   marker=marker, label=name, zorder=3)
    ax.errorbar([r[1] for r in rows], y, xerr=[r[4] for r in rows], fmt="none",
                ecolor=BLUE, elinewidth=1.2, capsize=3, zorder=2)
    for yi, r in zip(y, rows):
        ax.text(r[1] + r[4] + 0.012, yi, f"{r[1]:.0%}", va="center", fontsize=9, color=TEXT)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.set_xlim(0, 0.62)
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0%}"))
    ax.set_xlabel("realised false discovery rate, mean of 200 panels (bars: 95% CI for BH, 1 lag)")
    ax.grid(axis="y", visible=False)
    ax.set_title("FDR control for pair screening breaks under fat tails and regime switches",
                 loc="left", color=TEXT, fontsize=11, pad=12)
    ax.set_ylim(-0.8, len(rows) - 0.5)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3, frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(OUT / "fdr_vs_target.png", dpi=160)


def fig_real_vs_null():
    b = pd.read_csv("results/partB_folds.csv")
    a = pd.read_csv("results/partA_replications.csv")
    real = b[b.method == "eg_bh"]
    nul_f = a[(a.K == 0) & a.fat_tails & (a.method == "eg_bh")]
    nul_g = a[(a.K == 0) & ~a.fat_tails & (a.method == "eg_bh")]
    w = lambda d, c: np.average(d[c].fillna(0), weights=d.n_selected)
    groups = [("Null\nGaussian", nul_g, GRAY),
              ("Null\nfat tails", nul_f, GRAY),
              ("Real\ndata", real, BLUE)]
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.6))
    panels = [("Pairs selected by BH\n(mean per window)", lambda d: d.n_selected.mean(), "{:.0f}"),
              ("Out-of-sample survival\n(share of picks, ADF p < 0.05)", lambda d: w(d, "survival"), "{:.1%}"),
              ("Sharpe of picks, gross\nin-sample  vs  out-of-sample", None, None)]
    for ax, (title, f, fmt) in zip(axes, panels):
        ax.set_title(title, loc="left", fontsize=10, color=TEXT)
        ax.grid(axis="x", visible=False)
        if f is not None:
            vals = [f(d) for _, d, _ in groups]
            bars = ax.bar(range(3), vals, color=[c for *_, c in groups], width=0.6,
                          edgecolor="white", linewidth=2)
            if "%" in fmt:
                ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0%}"))
            for i, v in enumerate(vals):
                ax.text(i, v, fmt.format(v), ha="center", va="bottom", fontsize=9, color=TEXT)
        else:
            for i, (_, d, c) in enumerate(groups):
                d = d[d.n_selected > 0]
                si, so = d.sharpe_in_gross.mean(), d.sharpe_out_gross.mean()
                ax.plot([i - 0.15, i + 0.15], [si, so], color=c, lw=2)
                ax.scatter([i - 0.15], [si], color=c, s=50, zorder=3)
                ax.scatter([i + 0.15], [so], color="white", edgecolor=c, linewidth=2, s=50, zorder=3)
                ax.text(i - 0.2, si, f"{si:.2f}", ha="right", va="center", fontsize=9, color=TEXT)
                ax.text(i + 0.2, so, f"{so:.2f}", ha="left", va="center", fontsize=9, color=TEXT)
            ax.axhline(0, color="#d0d0d0", lw=1)
            ax.set_xlim(-0.6, 2.6)
        ax.set_xticks(range(3), [g for g, *_ in groups], fontsize=9)
    fig.suptitle("Real pairs picked by Engle-Granger + BH look like picks from pure noise",
                 x=0.01, ha="left", fontsize=11, color=TEXT)
    fig.text(0.01, 0.01, "Null = Part A simulations with no true pairs, calibrated to the real data. "
             "Real = 9 walk-forward windows, 2018-2025 (holdout untouched).", fontsize=8, color=TEXT2)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(OUT / "real_vs_null.png", dpi=160)


if __name__ == "__main__":
    fig_fdr()
    fig_real_vs_null()
    print("wrote figures/fdr_vs_target.png, figures/real_vs_null.png")
