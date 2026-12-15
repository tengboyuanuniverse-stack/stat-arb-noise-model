"""Synthetic panels with known truth (D8 Part A, scoped by D9).

Log returns follow a market factor plus one factor per universe group plus
idiosyncratic noise, with loadings and volatilities calibrated on the real
tradables before the holdout. K pairs are then planted as cointegrated:
log P_a = log P_b + c + s_t with s_t an Ornstein-Uhlenbeck spread. Every
other pair is non-cointegrated by construction.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import pandas as pd

HOLDOUT_START = "2025-12-10"   # D2
TRAIN, EMBARGO, TEST = 756, 21, 126  # D2
T_TOTAL = TRAIN + EMBARGO + TEST


@dataclass
class Calibration:
    tickers: list
    group_idx: np.ndarray      # (N,) group id per series
    b_mkt: np.ndarray          # (N,) market loading
    b_grp: np.ndarray          # (N,) group-factor loading
    sig_mkt: float
    sig_grp: np.ndarray        # (G,)
    sig_idio: np.ndarray       # (N,)


def calibrate(close: pd.DataFrame, groups: dict) -> Calibration:
    """Fit the factor model on daily log returns before the holdout."""
    px = close.loc[close.index < HOLDOUT_START, list(groups)]
    r = np.log(px).diff().iloc[1:]
    tickers = list(r.columns)
    names = sorted(set(groups.values()))
    gidx = np.array([names.index(groups[t]) for t in tickers])
    mkt = r.mean(axis=1)
    b_mkt, resid1 = [], {}
    for t in tickers:
        ok = r[t].notna()
        b = np.cov(r[t][ok], mkt[ok])[0, 1] / mkt[ok].var()
        b_mkt.append(b)
        resid1[t] = r[t] - b * mkt
    resid1 = pd.DataFrame(resid1)
    gf = {g: resid1[[t for t in tickers if groups[t] == names[g]]].mean(axis=1)
          for g in range(len(names))}
    b_grp, sig_idio = [], []
    for k, t in enumerate(tickers):
        f = gf[gidx[k]]
        ok = resid1[t].notna()
        b = np.cov(resid1[t][ok], f[ok])[0, 1] / f[ok].var()
        b_grp.append(b)
        sig_idio.append((resid1[t][ok] - b * f[ok]).std())
    return Calibration(tickers, gidx, np.array(b_mkt), np.array(b_grp),
                       float(mkt.std()),
                       np.array([gf[g].std() for g in range(len(names))]),
                       np.array(sig_idio))


def save_calibration(cal: Calibration, path: Path, build_id: str) -> None:
    """Write the fitted parameters (no prices) so Part A runs without data."""
    d = {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in asdict(cal).items()}
    d["build_id"] = build_id
    path.write_text(json.dumps(d, indent=1))


def load_calibration(path: Path) -> tuple[Calibration, str]:
    d = json.loads(path.read_text())
    bid = d.pop("build_id")
    arr = {"group_idx", "b_mkt", "b_grp", "sig_grp", "sig_idio"}
    return Calibration(**{k: (np.array(v) if k in arr else v) for k, v in d.items()}), bid


def _t_unit(rng, shape, df=4):
    """Student-t draws scaled to unit variance."""
    return rng.standard_t(df, shape) / np.sqrt(df / (df - 2))


def _garch_scale(z, alpha=0.08, beta=0.90):
    """GARCH(1,1) volatility path driven by z, unconditional variance 1."""
    omega = 1 - alpha - beta
    h = np.ones(z.shape[1])
    out = np.empty_like(z)
    for t in range(z.shape[0]):
        out[t] = np.sqrt(h) * z[t]
        h = omega + alpha * out[t] ** 2 + beta * h
    return out


def simulate(cal: Calibration, rng: np.random.Generator, K: int,
             fat_tails: bool, breaks: bool, T: int = T_TOTAL):
    """One synthetic panel of log prices (T, N) and its planted pairs.

    Returns (logp, true_pairs, break_day) where true_pairs is a (K, 2)
    array of (i, j) with i < j and break_day[k] is the day pair k stops
    being cointegrated (T if it never does).
    """
    N, G = len(cal.tickers), len(cal.sig_grp)
    if fat_tails:
        # calm/stressed Markov regime: stressed raises factor vol 2.5x
        # (so cross-correlation rises) and idiosyncratic vol 1.5x
        stay = {0: 0.99, 1: 0.95}
        reg = np.empty(T, int)
        reg[0] = 0
        u = rng.random(T)
        for t in range(1, T):
            reg[t] = reg[t - 1] if u[t] < stay[reg[t - 1]] else 1 - reg[t - 1]
        p_st = (1 - stay[0]) / (2 - stay[0] - stay[1])
        f_mult = np.where(reg == 1, 2.5, 1.0) / np.sqrt(1 - p_st + p_st * 2.5 ** 2)
        i_mult = np.where(reg == 1, 1.5, 1.0) / np.sqrt(1 - p_st + p_st * 1.5 ** 2)
        zm = _garch_scale(_t_unit(rng, (T, 1)))[:, 0] * f_mult
        zg = _garch_scale(_t_unit(rng, (T, G))) * f_mult[:, None]
        ze = _garch_scale(_t_unit(rng, (T, N))) * i_mult[:, None]
    else:
        zm, zg, ze = rng.standard_normal(T), rng.standard_normal((T, G)), \
            rng.standard_normal((T, N))
    r = (cal.b_mkt[None, :] * (cal.sig_mkt * zm)[:, None]
         + cal.b_grp[None, :] * (zg * cal.sig_grp[None, :])[:, cal.group_idx]
         + ze * cal.sig_idio[None, :])
    logp = np.cumsum(r, axis=0)

    pairs = np.empty((K, 2), int)
    break_day = np.full(K, T)
    if K:
        chosen = rng.choice(N, 2 * K, replace=False).reshape(K, 2)
        pairs = np.sort(chosen, axis=1)
        if breaks:
            broken = rng.choice(K, K // 2, replace=False)
            # breaks happen after selection: cointegrated through training,
            # then the spread becomes a random walk (D10)
            break_day[broken] = rng.integers(TRAIN, T, len(broken))
        for k, (i, j) in enumerate(pairs):
            half_life = rng.uniform(5, 60)
            phi = 0.5 ** (1 / half_life)
            eta = (ze[:, i] if fat_tails else rng.standard_normal(T)) * cal.sig_idio[i]
            s = np.empty(T)
            s[0] = eta[0] / np.sqrt(1 - phi ** 2)
            for t in range(1, T):
                rho = phi if t < break_day[k] else 1.0
                s[t] = rho * s[t - 1] + eta[t]
            logp[:, i] = logp[:, j] + s
    return logp, pairs, break_day
