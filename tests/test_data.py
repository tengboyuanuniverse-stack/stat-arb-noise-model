"""Data tests on the stored data: missing days, duplicates, price sanity.

They check data/market.db (built by run_store.py). That file is gitignored,
so on a fresh clone these tests skip with a message until the data is
pulled and stored:

    python run_ingest.py && python run_store.py && pytest

The rule throughout: every gap, drop or oddity must be either absent or
logged. A test fails on anything that happened without a log entry.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from src.cleaning import JUMP_THRESHOLD
from src.storage import DB_PATH, read_close, read_table
from src.universe import ENVIRONMENT, LATE_START, TRADABLE, UNIVERSE

pytestmark = pytest.mark.skipif(
    not DB_PATH.exists(),
    reason="no data/market.db: run run_ingest.py then run_store.py")


@pytest.fixture(scope="module")
def tables():
    return {name: read_table(name) for name in
            ["prices_raw", "prices_clean", "calendar", "cleaning_log",
             "alignment_log"]}


def _logged(log: pd.DataFrame, column: str, values: set[str]) -> set[tuple]:
    rows = log[log[column].isin(values)]
    return set(zip(rows["ticker"], rows["date"]))


def test_no_unlogged_missing_trading_days(tables):
    """Every NaN in the aligned panel is a logged alignment action, and any
    gap inside a tradable's own history was also flagged by the cleaning
    checks. Gaps are allowed (halts happen); unlogged gaps are not."""
    close = read_close()
    cal = pd.to_datetime(tables["calendar"]["date"])

    assert list(close.index) == list(cal), "panel not on the trading calendar"
    assert set(close.columns) == set(UNIVERSE)

    nan_cells = {(t, f"{d:%Y-%m-%d}") for t in close.columns
                 for d in close.index[close[t].isna()]}
    logged = _logged(tables["alignment_log"], "action", {"left as NaN (D1)"})
    assert nan_cells == logged, (
        f"unlogged gaps: {sorted(nan_cells - logged)[:10]}; "
        f"logged but not NaN: {sorted(logged - nan_cells)[:10]}")

    # Coverage: a short history is a gap at the edges, which the inside-gap
    # check can't see (a reused ticker once returned 5 rows of another
    # company). Each tradable must span the calendar, or start on its
    # known launch date.
    short = []
    for t in TRADABLE:
        s = close[t]
        want_first = pd.Timestamp(LATE_START.get(t, close.index[0]))
        if s.first_valid_index() != want_first or \
                s.last_valid_index() != close.index[-1]:
            short.append((t, f"{s.first_valid_index():%Y-%m-%d}",
                          f"{s.last_valid_index():%Y-%m-%d}"))
    assert not short, f"tradables not covering the calendar: {short}"

    flagged = _logged(tables["cleaning_log"], "check_name",
                      {"missing trading day", "missing price",
                       "non-positive price"})
    inside_gaps = set()
    for t in TRADABLE:
        s = close[t]
        inside = s.loc[s.first_valid_index():s.last_valid_index()]
        inside_gaps |= {(t, f"{d:%Y-%m-%d}")
                        for d in inside.index[inside.isna()]}
    assert inside_gaps <= flagged, (
        f"gaps inside history not flagged by cleaning: "
        f"{sorted(inside_gaps - flagged)[:10]}")


def test_no_duplicate_dates(tables):
    """No (ticker, date) appears twice in the clean prices or the calendar,
    and any duplicates in the raw data were logged when dropped."""
    clean = tables["prices_clean"]
    assert not clean.duplicated(["ticker", "date"]).any()
    assert tables["calendar"]["date"].is_unique

    raw = tables["prices_raw"]
    raw_dups = raw[raw.duplicated(["ticker", "date"], keep="first")]
    logged = _logged(tables["cleaning_log"], "check_name", {"duplicate date"})
    assert set(zip(raw_dups["ticker"], raw_dups["date"])) <= logged
    assert len(raw) - len(raw_dups) - len(clean) == (
        tables["cleaning_log"]["check_name"]
        .eq("empty non-trading-day row").sum()), \
        "raw and clean row counts differ by more than the logged drops"


def test_price_sanity(tables):
    """Closes are finite and positive, volumes non-negative, and every
    one-day move over the threshold was flagged in the cleaning log."""
    clean = tables["prices_clean"]
    prices = clean["close"].dropna()
    assert np.isfinite(prices).all()
    assert (prices > 0).all(), "non-positive close survived cleaning"

    tradable = clean[clean["ticker"].isin(TRADABLE)]
    assert (tradable["volume"].dropna() >= 0).all()
    assert tradable["volume"].notna().all(), "tradable row missing volume"
    env = clean[clean["ticker"].isin(ENVIRONMENT)]
    assert env["volume"].isna().all(), "environment series has volume"

    jumps = set()
    for t, rows in clean.dropna(subset=["close"]).groupby("ticker"):
        rows = rows.sort_values("date")
        ret = rows["close"].pct_change()
        big = rows.loc[ret.abs() > JUMP_THRESHOLD, "date"]
        jumps |= {(t, d) for d in big}
    flagged = _logged(tables["cleaning_log"], "check_name",
                      {f"jump > {JUMP_THRESHOLD:.0%}"})
    assert jumps == flagged, (
        f"unflagged jumps: {sorted(jumps - flagged)[:10]}; "
        f"flagged but not found: {sorted(flagged - jumps)[:10]}")
