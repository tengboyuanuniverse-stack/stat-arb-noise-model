"""Part B (scoped by D9): D4 selection on the real tradables, walk-forward.

Folds follow D2 on data before the holdout (2025-12-10 onward is never
read). Each fold uses the tradables with complete prices in its window.
Negative-control pairs (D4) are excluded from the candidates and
reported separately. Results are compared with Part A's K = 0 null.

Usage: python run_real.py [--lags 1]
Writes results/partB_folds.csv, results/partB_controls.csv,
results/partB_vs_null.csv.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from src.experiment import METHODS, evaluate, run_panel
from scipy.stats import binomtest

from src.selection import all_pairs, engle_granger
from src.simulate import EMBARGO, HOLDOUT_START, TEST, TRAIN
from src.storage import build_id
from src.universe import NEGATIVE_CONTROLS, TRADABLE


def folds(n_days: int):
    s = 0
    while s + TRAIN + EMBARGO + TEST <= n_days:
        yield s
        s += TEST


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lags", type=int, default=1)
    a = ap.parse_args()
    close = pd.read_parquet("data/parquet/close.parquet")
    close = close.loc[close.index < HOLDOUT_START, sorted(TRADABLE)]
    logp_all = np.log(close)
    controls = {tuple(sorted(c)) for c in NEGATIVE_CONTROLS}
    rows, ctrl_rows = [], []
    rng = np.random.default_rng(0)
    for f, s in enumerate(folds(len(close))):
        win = logp_all.iloc[s:s + TRAIN + EMBARGO + TEST]
        cols = [c for c in win.columns if win[c].notna().all()]
        lp = win[cols].to_numpy()
        pi, pj = all_pairs(len(cols))
        is_ctrl = np.array([(cols[i], cols[j]) in controls for i, j in zip(pi, pj)])
        out = run_panel(lp, None, rng, lags=a.lags, pairs=(pi[~is_ctrl], pj[~is_ctrl]))
        dates = win.index
        for r in out:
            r.update(fold=f, n_tickers=len(cols),
                     train_start=dates[0].date(), test_start=dates[TRAIN + EMBARGO].date(),
                     test_end=dates[-1].date())
        rows += out
        # negative controls: tested and traded on their own, never in the main set
        ci, cj = pi[is_ctrl], pj[is_ctrl]
        _, cp, cb, ca = engle_granger(lp[:TRAIN], ci, cj, lags=a.lags)
        for k in range(len(ci)):
            one = np.zeros(len(ci), bool); one[k] = True
            _, surv, perf = evaluate(lp, ci, cj, one, cb, ca, TRAIN,
                                     TRAIN + EMBARGO, TRAIN + EMBARGO + TEST)
            ctrl_rows.append(dict(fold=f, pair=f"{cols[ci[k]]}/{cols[cj[k]]}",
                                  eg_p=cp[k], survives=bool(surv[0]), **perf))
    df = pd.DataFrame(rows)
    bid = build_id(Path("data/market.db"))
    df["build_id"] = bid
    df["lags"] = a.lags
    tag = "" if a.lags == 1 else f"_lags{a.lags}"
    Path("results").mkdir(exist_ok=True)
    df.to_csv(f"results/partB_folds{tag}.csv", index=False)
    pd.DataFrame(ctrl_rows).assign(build_id=bid).to_csv(f"results/partB_controls{tag}.csv", index=False)

    # compare with Part A's K = 0 null (fat-tailed scenarios: closest to real kurtosis)
    nullA = pd.read_csv(f"results/partA_replications{tag}.csv")
    nullA = nullA[(nullA.K == 0) & nullA.fat_tails]
    cmp = []
    for m in METHODS:
        real, nul = df[df.method == m], nullA[nullA.method == m]
        cmp.append(dict(
            method=m,
            real_mean_selected=real.n_selected.mean(),
            null_mean_selected=nul.n_selected.mean(),
            real_survival=np.average(real.survival.fillna(0), weights=real.n_selected) if real.n_selected.sum() else np.nan,
            null_survival=np.average(nul.survival.fillna(0), weights=nul.n_selected) if nul.n_selected.sum() else np.nan,
            real_sharpe_in_gross=real.sharpe_in_gross.mean(),
            real_sharpe_out_gross=real.sharpe_out_gross.mean(),
            real_sharpe_out_net=real.sharpe_out_net.mean(),
            null_sharpe_in_gross=nul.sharpe_in_gross.mean(),
            null_sharpe_out_gross=nul.sharpe_out_gross.mean(),
            null_sharpe_out_net=nul.sharpe_out_net.mean(),
            # is the real survival share different from the null's? (two-sided)
            survival_p=(binomtest(int(round((real.n_selected * real.survival.fillna(0)).sum())),
                                  int(real.n_selected.sum()),
                                  np.average(nul.survival.fillna(0), weights=nul.n_selected)).pvalue
                        if real.n_selected.sum() and nul.n_selected.sum() else np.nan),
            real_folds_net_positive=f"{(real.sharpe_out_net > 0).sum()}/{real.sharpe_out_net.notna().sum()}",
        ))
    cmp = pd.DataFrame(cmp).round(4)
    cmp.to_csv(f"results/partB_vs_null{tag}.csv", index=False)
    pd.set_option("display.width", 250)
    print(df[df.method == "eg_bh"][["fold", "train_start", "test_start", "n_tickers", "n_pairs",
                                     "n_selected", "survival", "sharpe_in_gross",
                                     "sharpe_out_gross", "sharpe_out_net"]].round(3).to_string(index=False))
    print()
    print(cmp.to_string(index=False))
    print()
    print(pd.DataFrame(ctrl_rows).round(3).to_string(index=False))


if __name__ == "__main__":
    main()
