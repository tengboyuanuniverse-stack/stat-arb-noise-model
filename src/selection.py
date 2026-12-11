"""Pair-selection methods, vectorised across all candidate pairs (D4, D8, D9).

Every function works on a (T, N) array of log prices and an explicit list
of pairs (i, j), so the same code runs on synthetic panels and on the real
data. The Engle-Granger and ADF tests reproduce statsmodels exactly
(``coint(..., trend="c", maxlag=1, autolag=None)`` and
``adfuller(..., maxlag=1, autolag=None, regression="c")``); this is
checked in tests/test_selection.py.
"""
from __future__ import annotations

import numpy as np
from scipy.stats import norm
from statsmodels.tsa.adfvalues import (_tau_largeps, _tau_maxs, _tau_mins,
                                       _tau_smallps, _tau_stars)

CHUNK = 4000  # pairs per block, bounds memory at T*CHUNK floats


def all_pairs(n: int) -> tuple[np.ndarray, np.ndarray]:
    i, j = np.triu_indices(n, k=1)
    return i, j


def mackinnonp(stat: np.ndarray, regression: str = "c", N: int = 1) -> np.ndarray:
    """Vectorised statsmodels.tsa.adfvalues.mackinnonp."""
    stat = np.asarray(stat, dtype=float)
    small = np.asarray(_tau_smallps[regression][N - 1])[::-1]
    large = np.asarray(_tau_largeps[regression][N - 1])[::-1]
    p = np.where(stat <= _tau_stars[regression][N - 1],
                 norm.cdf(np.polyval(small, stat)),
                 norm.cdf(np.polyval(large, stat)))
    p = np.where(stat > _tau_maxs[regression][N - 1], 1.0, p)
    p = np.where(stat < _tau_mins[regression][N - 1], 0.0, p)
    return np.where(np.isnan(stat), np.nan, p)


def _adf_lag1(e: np.ndarray, const: bool, lags: int = 1) -> np.ndarray:
    """ADF t-statistic with `lags` lagged differences, per column of e (T, M)."""
    d = np.diff(e, axis=0)
    y = d[lags:]                                   # delta e_t
    regs = [e[lags:-1]]                            # e_{t-1}
    regs += [d[lags - k:-k] for k in range(1, lags + 1)]   # delta e_{t-k}
    if const:
        regs.append(np.ones_like(y))
    k = len(regs)
    X = np.stack(regs, axis=-1)                     # (n, M, k)
    XtX = np.einsum("nmk,nml->mkl", X, X)           # (M, k, k)
    Xty = np.einsum("nmk,nm->mk", X, y)             # (M, k)
    inv = np.linalg.inv(XtX)
    b = np.einsum("mkl,ml->mk", inv, Xty)
    resid = y - np.einsum("nmk,mk->nm", X, b)
    n = y.shape[0]
    s2 = (resid ** 2).sum(axis=0) / (n - k)
    return b[:, 0] / np.sqrt(s2 * inv[:, 0, 0])


def engle_granger(logp: np.ndarray, pi: np.ndarray, pj: np.ndarray, lags: int = 1):
    """Engle-Granger test of logp[:, i] on logp[:, j] for every pair.

    Returns (stat, pvalue, beta, alpha), each of length len(pi).
    """
    mu = logp.mean(axis=0)
    xc = logp - mu
    var = (xc ** 2).sum(axis=0)
    stat = np.empty(len(pi))
    beta = np.empty(len(pi))
    alpha = np.empty(len(pi))
    for s in range(0, len(pi), CHUNK):
        a, b = pi[s:s + CHUNK], pj[s:s + CHUNK]
        bt = (xc[:, a] * xc[:, b]).sum(axis=0) / var[b]
        al = mu[a] - bt * mu[b]
        e = logp[:, a] - al - bt * logp[:, b]
        stat[s:s + CHUNK] = _adf_lag1(e, const=False, lags=lags)
        beta[s:s + CHUNK], alpha[s:s + CHUNK] = bt, al
    return stat, mackinnonp(stat, "c", N=2), beta, alpha


def adf_pvalue(spread: np.ndarray) -> np.ndarray:
    """ADF (constant, one lag) p-value per column of a (T, M) spread array."""
    if spread.shape[1] == 0:
        return np.empty(0)
    return mackinnonp(_adf_lag1(spread, const=True), "c", N=1)


def bh(p: np.ndarray, q: float) -> np.ndarray:
    """Benjamini-Hochberg: boolean mask of rejected hypotheses."""
    m = len(p)
    order = np.argsort(p)
    ok = p[order] <= q * np.arange(1, m + 1) / m
    keep = np.zeros(m, bool)
    if ok.any():
        keep[order[: np.nonzero(ok)[0].max() + 1]] = True
    return keep


def by(p: np.ndarray, q: float) -> np.ndarray:
    """Benjamini-Yekutieli: BH at q / sum(1/k), valid under any dependence."""
    return bh(p, q / np.sum(1.0 / np.arange(1, len(p) + 1)))


def distance_scores(logp: np.ndarray, pi, pj) -> np.ndarray:
    """Gatev et al. distance: sum of squared differences of normalised prices."""
    norm_p = np.exp(logp - logp[0])
    sq = (norm_p ** 2).sum(axis=0)
    gram = norm_p.T @ norm_p
    return sq[pi] + sq[pj] - 2 * gram[pi, pj]


def correlation_scores(logp: np.ndarray, pi, pj) -> np.ndarray:
    return np.corrcoef(np.diff(logp, axis=0), rowvar=False)[pi, pj]


def top_k(scores: np.ndarray, k: int, largest: bool) -> np.ndarray:
    keep = np.zeros(len(scores), bool)
    idx = np.argsort(-scores if largest else scores)[:k]
    keep[idx] = True
    return keep
