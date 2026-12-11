"""The vectorised tests must reproduce statsmodels exactly. Synthetic data
only, so these run on a fresh clone with no data pulled."""
import numpy as np
import pytest
from statsmodels.tsa.stattools import adfuller, coint

from src.selection import (adf_pvalue, all_pairs, bh, by, engle_granger,
                           mackinnonp)


def _panel(seed=0, T=756, N=12):
    rng = np.random.default_rng(seed)
    logp = np.cumsum(rng.normal(0, 0.01, (T, N)), axis=0)
    # plant two cointegrated pairs so p-values span the whole range
    for a, b in [(0, 1), (2, 5)]:
        s = np.zeros(T)
        for t in range(1, T):
            s[t] = 0.9 * s[t - 1] + rng.normal(0, 0.01)
        logp[:, a] = logp[:, b] + s
    return logp


def test_engle_granger_matches_statsmodels():
    logp = _panel()
    pi, pj = all_pairs(logp.shape[1])
    stat, p, _, _ = engle_granger(logp, pi, pj)
    for k in range(len(pi)):
        ref = coint(logp[:, pi[k]], logp[:, pj[k]], trend="c",
                    maxlag=1, autolag=None)
        assert stat[k] == pytest.approx(ref[0], rel=1e-8, abs=1e-10)
        assert p[k] == pytest.approx(ref[1], rel=1e-8, abs=1e-12)
    assert p.min() < 1e-6 and p.max() > 0.5   # planted pairs found, nulls not


@pytest.mark.parametrize("lags", [5, 10])
def test_engle_granger_more_lags(lags):
    logp = _panel(seed=3)
    pi, pj = all_pairs(logp.shape[1])
    stat, p, _, _ = engle_granger(logp, pi, pj, lags=lags)
    for k in range(0, len(pi), 7):
        ref = coint(logp[:, pi[k]], logp[:, pj[k]], trend="c",
                    maxlag=lags, autolag=None)
        assert stat[k] == pytest.approx(ref[0], rel=1e-8, abs=1e-10)


def test_adf_matches_statsmodels():
    rng = np.random.default_rng(1)
    x = np.cumsum(rng.normal(size=(200, 6)), axis=0)
    x[:, :3] = rng.normal(size=(200, 3))        # three stationary columns
    p = adf_pvalue(x)
    for k in range(6):
        ref = adfuller(x[:, k], maxlag=1, autolag=None, regression="c",
                       result_object=False)
        assert p[k] == pytest.approx(ref[1], rel=1e-8, abs=1e-12)


def test_mackinnonp_edges():
    from statsmodels.tsa.adfvalues import mackinnonp as ref
    for s in [-30, -5, -3.4, -2.0, 0.0, 3.0]:
        assert mackinnonp(np.array([s]), "c", 2)[0] == pytest.approx(ref(s, "c", 2))


def test_bh_and_by():
    p = np.array([0.001, 0.008, 0.039, 0.041, 0.042, 0.06, 0.074, 0.205, 0.212, 0.216])
    assert bh(p, 0.05).sum() == 2          # textbook BH example
    assert by(p, 0.05).sum() <= bh(p, 0.05).sum()
    assert bh(np.ones(5), 0.1).sum() == 0
