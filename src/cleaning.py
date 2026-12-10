"""Session 2 — cleaning checks. Every issue is logged with the action taken.

Checks, per ticker:

1. **Missing trading days.** The expected calendar is passed in: the NYSE
   session calendar (decision D6; earlier versions used a consensus of the
   data, kept as ``consensus_calendar`` for cross-checking). A ticker is only expected to trade
   between its own first and last date, so a fund that launched after the
   start date (XLC) is reported as a late start, not as hundreds of gaps.
   *Action: left as a gap. Never forward-filled or interpolated.*
2. **Duplicate dates.** *Action: keep the first row, drop the others, and log
   every dropped row's values (and whether they disagreed with the kept row).*
3. **Non-positive or missing prices** (Close <= 0 or NaN) on a trading day.
   *Action: Close set to NaN on that date (the row stays, so the gap is
   visible) and logged.* A blank row on a day that is *not* a trading day
   (FRED lists every weekday and leaves holidays blank) holds no data:
   *action: row dropped and logged.*
4. **One-day moves over 25%** in absolute terms, measured between consecutive
   valid closes. *Action: flagged and kept unchanged.* A move this size can be
   real (March 2020, a VIX spike); deciding that it is an error needs
   evidence, which is a judgement for later, not an automatic fix.

Also logged, not fixed: dates a ticker has that the trading calendar does
not (off-calendar rows), which are kept.

Nothing here writes data to disk; ``clean`` returns the cleaned frame and
the log so a later session can decide how to store them.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

JUMP_THRESHOLD = 0.25

# Every check name used in the log, in report order.
CHECK_ORDER = [
    "missing trading day",
    "duplicate date",
    "missing price",
    "non-positive price",
    "jump > 25%",
    "off-calendar date",
    "empty non-trading-day row",
]


@dataclass
class Issue:
    ticker: str
    check: str
    date: pd.Timestamp | None
    detail: str
    action: str


@dataclass
class CleanResult:
    ticker: str
    raw_rows: int
    first: pd.Timestamp
    last: pd.Timestamp
    data: pd.DataFrame
    issues: list[Issue] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    def count(self, check: str) -> int:
        return sum(1 for i in self.issues if i.check == check)


def consensus_calendar(frames: dict[str, pd.DataFrame],
                       min_share: float = 0.5) -> pd.DatetimeIndex:
    """Dates on which at least ``min_share`` of the given tickers traded."""
    counts = pd.Series(dtype=float)
    for df in frames.values():
        dates = pd.Index(df.index.unique())
        counts = counts.add(pd.Series(1, index=dates), fill_value=0)
    need = int(np.ceil(min_share * len(frames)))
    return pd.DatetimeIndex(sorted(counts.index[counts >= need]))


def _fmt(x: float) -> str:
    return "NaN" if pd.isna(x) else f"{x:,.4f}"


def clean(ticker: str, raw: pd.DataFrame, calendar: pd.DatetimeIndex,
          study_start: pd.Timestamp | None = None,
          jump_threshold: float = JUMP_THRESHOLD) -> CleanResult:
    """Run all checks on one ticker. Returns cleaned data plus the full log."""
    df = raw.sort_index().copy()
    res = CleanResult(ticker, len(raw), df.index.min(), df.index.max(), df)

    # 1. Duplicate dates -------------------------------------------------
    dup_mask = df.index.duplicated(keep="first")
    for date in df.index[dup_mask].unique():
        rows = df.loc[[date]]
        kept = rows.iloc[0]
        for _, dropped in rows.iloc[1:].iterrows():
            same = all((pd.isna(kept[c]) and pd.isna(dropped[c]))
                       or kept[c] == dropped[c] for c in df.columns)
            res.issues.append(Issue(
                ticker, "duplicate date", date,
                f"kept Close={_fmt(kept['Close'])} Vol={_fmt(kept['Volume'])}; "
                f"dropped Close={_fmt(dropped['Close'])} "
                f"Vol={_fmt(dropped['Volume'])}"
                + ("" if same else " (values DISAGREE)"),
                "dropped duplicate row, kept first"))
    df = df[~dup_mask]

    # 2a. Empty rows on non-trading days ------------------------------------
    # FRED lists every weekday and leaves market holidays blank. A blank
    # value on a day that isn't on the trading calendar carries no data.
    empty_off = df["Close"].isna() & ~df.index.isin(calendar)
    for date in df.index[empty_off]:
        res.issues.append(Issue(ticker, "empty non-trading-day row", date,
                                "blank value on a non-trading day",
                                "row dropped"))
    df = df[~empty_off]

    # 2b. Non-positive or missing prices on trading days ------------------
    bad = df["Close"].isna() | (df["Close"] <= 0)
    for date, value in df.loc[bad, "Close"].items():
        kind = "missing price" if pd.isna(value) else "non-positive price"
        res.issues.append(Issue(ticker, kind, date, f"Close={_fmt(value)}",
                                "Close set to NaN; row kept"))
    df.loc[bad, "Close"] = np.nan

    # 3. Missing trading days ---------------------------------------------
    first, last = df.index.min(), df.index.max()
    expected = calendar[(calendar >= first) & (calendar <= last)]
    for date in expected.difference(df.index):
        res.issues.append(Issue(ticker, "missing trading day", date,
                                "no row on a trading day",
                                "left as gap (not filled)"))
    extra = df.index.difference(calendar)
    for date in extra:
        res.issues.append(Issue(ticker, "off-calendar date", date,
                                f"row on a non-trading day, "
                                f"Close={_fmt(df.at[date, 'Close'])}",
                                "kept; flagged only"))
    if study_start is not None:
        first_expected = calendar[calendar >= study_start]
        if len(first_expected) and first > first_expected[0]:
            res.notes.append(
                f"history starts {first:%Y-%m-%d}, after the study start "
                f"({first_expected[0]:%Y-%m-%d}); earlier dates are not "
                "counted as missing")

    # 4. One-day jumps -----------------------------------------------------
    valid = df["Close"].dropna()
    rets = valid.pct_change()
    for date, r in rets[rets.abs() > jump_threshold].items():
        prev_date = valid.index[valid.index.get_loc(date) - 1]
        res.issues.append(Issue(
            ticker, "jump > 25%", date,
            f"{r:+.1%} ({_fmt(valid[prev_date])} on {prev_date:%Y-%m-%d} "
            f"-> {_fmt(valid[date])})",
            "flagged; value kept unchanged"))

    res.data = df
    return res


def issues_frame(results: list[CleanResult]) -> pd.DataFrame:
    """All issues from all tickers as one table (for a log file)."""
    rows = [{"ticker": i.ticker, "check": i.check,
             "date": None if i.date is None else i.date.date(),
             "detail": i.detail, "action": i.action}
            for r in results for i in r.issues]
    return pd.DataFrame(rows, columns=["ticker", "check", "date",
                                       "detail", "action"])
