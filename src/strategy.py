"""D3 baseline z-score strategy with D5 costs, vectorised across pairs.

Spread = log A - beta * log B, beta from training OLS. z uses a rolling
L = 20 day mean and standard deviation (past and current day only). A
signal is a day |z| first reaches 2.0; entry is at the next day's close,
against the deviation; exit at |z| <= 0.5 or after H = 10 days held.
Costs: 5 bps per side per leg; borrow 0.5% a year on the short leg.
Returns are per unit of gross notional (1 + |beta|), equal-weighted
across the selected pairs, with capital allocated even while flat.
"""
from __future__ import annotations

import numpy as np

L, ENTRY, EXIT, H = 20, 2.0, 0.5, 10
COST_SIDE, BORROW_YEAR = 0.0005, 0.005


def rolling_z(spread: np.ndarray) -> np.ndarray:
    T = spread.shape[0]
    c1 = np.cumsum(np.vstack([np.zeros((1, spread.shape[1])), spread]), axis=0)
    c2 = np.cumsum(np.vstack([np.zeros((1, spread.shape[1])), spread ** 2]), axis=0)
    z = np.full_like(spread, np.nan)
    s1 = c1[L:] - c1[:-L]
    s2 = c2[L:] - c2[:-L]
    mean = s1 / L
    var = (s2 - L * mean ** 2) / (L - 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        z[L - 1:] = (spread[L - 1:] - mean) / np.sqrt(var)
    return z


def backtest(spread: np.ndarray, beta: np.ndarray, start: int, end: int):
    """Daily gross and net portfolio returns over days [start, end).

    spread is (T, M); days before start are used only as z lookback.
    Positions are flat at start and forced flat (with exit cost) at end-1.
    """
    T, M = spread.shape
    if M == 0:
        return np.full(end - start, np.nan), np.full(end - start, np.nan)
    z = rolling_z(spread)
    gross_notional = 1 + np.abs(beta)
    side_cost = COST_SIDE * gross_notional
    borrow_day = BORROW_YEAR / 252
    pos = np.zeros(M)
    held = np.zeros(M, int)
    pending = np.zeros(M)
    gross = np.zeros((end - start, M))
    cost = np.zeros((end - start, M))
    for k, t in enumerate(range(start, end)):
        gross[k] = pos * (spread[t] - spread[t - 1])
        short_notional = np.where(pos > 0, np.abs(beta), np.where(pos < 0, 1.0, 0.0))
        cost[k] += short_notional * borrow_day
        zt = z[t]
        enter = (pending != 0) & (pos == 0)
        pos = np.where(enter, pending, pos)
        cost[k] += np.where(enter, side_cost, 0.0)
        held = np.where(enter, 0, held)
        pending[:] = 0
        live = (pos != 0) & ~enter
        held = np.where(live, held + 1, held)
        leave = live & ((np.abs(zt) <= EXIT) | (held >= H) | (t == end - 1))
        cost[k] += np.where(leave, side_cost, 0.0)
        pos = np.where(leave, 0.0, pos)
        fresh = (pos == 0) & (np.abs(zt) >= ENTRY) & (np.abs(z[t - 1]) < ENTRY) \
            & (t < end - 2)
        pending = np.where(fresh, -np.sign(zt), 0.0)
    gross_r = (gross / gross_notional).mean(axis=1)
    net_r = ((gross - cost) / gross_notional).mean(axis=1)
    return gross_r, net_r


def sharpe(r: np.ndarray) -> float:
    r = r[~np.isnan(r)]
    if len(r) < 2 or r.std() == 0:
        return np.nan
    return float(r.mean() / r.std() * np.sqrt(252))
