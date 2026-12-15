"""Part A: synthetic selection-noise benchmark (D8, scoped by D9).

12 scenarios x 100 replications. Each replication is one independent
window (756 train, 21 embargo, 126 test) simulated from the factor model
calibrated on the real tradables before the holdout.

Usage: python run_benchmark.py [--reps 100] [--workers 12]
Writes results/partA_replications.csv and results/partA_summary.csv.
"""
from __future__ import annotations

import argparse
import itertools
import os
import time
from pathlib import Path
from multiprocessing import Pool

import numpy as np
import pandas as pd

from src.experiment import run_panel
from src.selection import all_pairs
from src.simulate import calibrate, load_calibration, save_calibration, simulate
from src.storage import build_id
from src.universe import TRADABLE, group_of

SEED = 20261211
SCENARIOS = [dict(K=K, fat_tails=f, breaks=b)
             for K, f, b in itertools.product([0, 10, 50], [False, True], [False, True])]
SANITY = dict(K=0, fat_tails=False, breaks=False)  # on independent random walks
_CAL = None
_LAGS = 1


def _init(cal, lags=1):
    global _CAL, _LAGS
    _CAL, _LAGS = cal, lags


def _job(args):
    s, rep, seed = args
    sc = SANITY if s == -1 else SCENARIOS[s]
    rng = np.random.default_rng(seed)
    logp, pairs, _ = simulate(_CAL, rng, **sc)
    n = logp.shape[1]
    truth = np.zeros(n * (n - 1) // 2, bool)
    if len(pairs):
        pi, pj = all_pairs(n)
        lookup = {(a, b): k for k, (a, b) in enumerate(zip(pi, pj))}
        truth[[lookup[(a, b)] for a, b in pairs]] = True
    rows = run_panel(logp, truth, rng, lags=_LAGS)
    for r in rows:
        r.update(scenario=s, rep=rep, seed=seed, **sc)
    return rows


CAL_FILE = Path("results/calibration.json")


def get_calibration():
    """Calibrate from the local store if it exists (and refresh the
    snapshot); otherwise use the committed snapshot, so a fresh clone
    reproduces Part A without market data or an API key."""
    parquet = Path("data/parquet/close.parquet")
    if parquet.exists():
        cal = calibrate(pd.read_parquet(parquet), {t: group_of(t) for t in TRADABLE})
        bid = build_id(Path("data/market.db"))
        CAL_FILE.parent.mkdir(exist_ok=True)
        save_calibration(cal, CAL_FILE, bid)
        return cal, bid
    print(f"No local data: using the calibration snapshot {CAL_FILE}")
    return load_calibration(CAL_FILE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=100)
    ap.add_argument("--sanity", action="store_true",
                    help="D8 sanity check: independent Gaussian random walks, K = 0")
    ap.add_argument("--lags", type=int, default=1,
                    help="ADF lags in Engle-Granger (D9: 1; others are robustness runs)")
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 2))
    a = ap.parse_args()
    cal, bid = get_calibration()
    if a.sanity:
        return sanity(cal, a)
    seeds = np.random.SeedSequence(SEED).generate_state(len(SCENARIOS) * a.reps)
    jobs = [(s, r, int(seeds[s * a.reps + r]))
            for s in range(len(SCENARIOS)) for r in range(a.reps)]
    t0 = time.time()
    with Pool(a.workers, initializer=_init, initargs=(cal, a.lags)) as pool:
        rows = [r for out in pool.imap_unordered(_job, jobs, chunksize=4) for r in out]
    df = pd.DataFrame(rows).sort_values(["scenario", "rep", "method"])
    df["build_id"] = bid
    df["lags"] = a.lags
    tag = "" if a.lags == 1 else f"_lags{a.lags}"
    os.makedirs("results", exist_ok=True)
    df.to_csv(f"results/partA_replications{tag}.csv", index=False)
    summ = summarise(df)
    summ.to_csv(f"results/partA_summary{tag}.csv", index=False)
    print(summ.to_string(index=False))
    print(f"\n{len(jobs)} panels in {time.time() - t0:.0f}s; build_id {df.build_id.iat[0]}")


def sanity(cal, a):
    """Independent random walks (no factors), so every pair is a true null."""
    from dataclasses import replace
    iid = replace(cal, b_mkt=cal.b_mkt * 0, b_grp=cal.b_grp * 0)
    seeds = np.random.SeedSequence(SEED + 1).generate_state(a.reps)
    with Pool(a.workers, initializer=_init, initargs=(iid,)) as pool:
        rows = [r for out in pool.imap_unordered(_job, [(-1, r, int(x)) for r, x in enumerate(seeds)])
                for r in out]
    df = pd.DataFrame(rows)
    eg = df[df.method == "eg_uncorrected"]
    share = (eg.n_selected / eg.n_pairs).mean()
    p_bh = (df[df.method == "eg_bh"].n_selected > 0).mean()
    p_by = (df[df.method == "eg_by"].n_selected > 0).mean()
    se = np.sqrt(0.1 * 0.9 / a.reps)
    ok1, ok2 = abs(share - 0.05) < 0.01, p_bh <= 0.10 + 2 * se
    os.makedirs("results", exist_ok=True)
    pd.DataFrame([dict(reps=a.reps, eg_uncorrected_share=round(share, 4),
                       bh_any_selection=p_bh, by_any_selection=p_by,
                       pass_eg=ok1, pass_bh=ok2)]).to_csv("results/sanity.csv", index=False)
    print(f"uncorrected EG selects {share:.2%} of pairs (target ~5%): {'PASS' if ok1 else 'FAIL'}")
    print(f"BH selects anything in {p_bh:.0%} of reps (target <= 10%, +2 s.e.): {'PASS' if ok2 else 'FAIL'}")
    print(f"BY selects anything in {p_by:.0%} of reps")


def summarise(df: pd.DataFrame) -> pd.DataFrame:
    g = df.groupby(["K", "fat_tails", "breaks", "method"], sort=True)
    return g.agg(
        reps=("rep", "size"),
        mean_selected=("n_selected", "mean"),
        fdr=("fdp", "mean"),
        fdr_se=("fdp", lambda x: x.std(ddof=1) / np.sqrt(len(x))),
        p_any_false=("any_false", "mean"),
        control_fdr=("control_fdp", "mean"),
        power=("power", "mean"),
        survival_true=("survival_true", "mean"),
        survival_false=("survival_false", "mean"),
        sharpe_in_gross=("sharpe_in_gross", "mean"),
        sharpe_out_gross=("sharpe_out_gross", "mean"),
        sharpe_out_net=("sharpe_out_net", "mean"),
    ).reset_index().round(4)


if __name__ == "__main__":
    main()
