"""Shared evaluation of one panel: select pairs, score against truth,
check out-of-sample survival, and backtest the selection (D4, D8, D9)."""
from __future__ import annotations

import numpy as np

from src.selection import (adf_pvalue, all_pairs, bh, by, correlation_scores,
                           distance_scores, engle_granger, top_k)
from src.simulate import EMBARGO, TEST, TRAIN
from src.strategy import backtest, sharpe

Q = 0.10
METHODS = ["distance_top20", "correlation_top20", "eg_uncorrected",
           "eg_bh", "eg_by"]


def select(logp_train: np.ndarray, pi, pj, lags: int = 1):
    stat, p, beta, alpha = engle_granger(logp_train, pi, pj, lags=lags)
    sel = {
        "distance_top20": top_k(distance_scores(logp_train, pi, pj), 20, largest=False),
        "correlation_top20": top_k(correlation_scores(logp_train, pi, pj), 20, largest=True),
        "eg_uncorrected": p < 0.05,
        "eg_bh": bh(p, Q),
        "eg_by": by(p, Q),
    }
    return sel, p, beta, alpha


def evaluate(logp: np.ndarray, pi, pj, sel: np.ndarray, beta, alpha,
             train_end: int, test_start: int, test_end: int):
    """Survival and backtest for one selection mask on one window."""
    idx = np.nonzero(sel)[0]
    spread = logp[:, pi[idx]] - beta[idx] * logp[:, pj[idx]] - alpha[idx]
    surv = adf_pvalue(spread[test_start:test_end]) < 0.05
    g_in, n_in = backtest(spread, beta[idx], 1 + 20, train_end)
    g_out, n_out = backtest(spread, beta[idx], test_start, test_end)
    return idx, surv, {
        "sharpe_in_gross": sharpe(g_in), "sharpe_in_net": sharpe(n_in),
        "sharpe_out_gross": sharpe(g_out), "sharpe_out_net": sharpe(n_out),
        "ret_out_net_ann": float(np.nanmean(n_out) * 252) if len(idx) else np.nan,
    }


def run_panel(logp: np.ndarray, truth: np.ndarray | None, rng, offset: int = 0,
              lags: int = 1, pairs=None, return_selection: bool = False):
    """All methods on one window starting at `offset`.

    truth: boolean mask over pairs (None for real data).
    """
    pi, pj = all_pairs(logp.shape[1]) if pairs is None else pairs
    tr_end = offset + TRAIN
    te_start, te_end = tr_end + EMBARGO, tr_end + EMBARGO + TEST
    sel, p, beta, alpha = select(logp[offset:tr_end], pi, pj, lags)
    rows = []
    for m in METHODS:
        idx, surv, perf = evaluate(logp, pi, pj, sel[m], beta, alpha,
                                   tr_end, te_start, te_end)
        n = len(idx)
        row = {"method": m, "n_pairs": len(pi), "n_selected": n,
               "survival": surv.mean() if n else np.nan, **perf}
        if truth is not None:
            t = truth[idx]
            k = truth.sum()
            ctrl = rng.choice(len(pi), n, replace=False) if n else np.empty(0, int)
            row.update({
                "n_false": int((~t).sum()),
                "fdp": (~t).mean() if n else 0.0,
                "any_false": bool((~t).any()),
                "power": t.sum() / k if k else np.nan,
                "control_fdp": (~truth[ctrl]).mean() if n else 0.0,
                "survival_true": surv[t].mean() if t.any() else np.nan,
                "survival_false": surv[~t].mean() if (~t).any() else np.nan,
            })
        rows.append(row)
    if return_selection:
        return rows, sel, p
    return rows
