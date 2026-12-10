"""Align every series to the trading calendar (decision D1 in DECISIONS.md).

* Values on days that aren't on the calendar are dropped, and each drop is
  logged with its date and value.
* Calendar days with no value stay NaN. Nothing is forward- or back-filled.

Input is the cleaned data from ``src.cleaning.clean``; output is one wide
frame of closes and one of volumes (calendar index, one column per ticker)
plus the log. Nothing is written to disk here except by the caller.
"""

from __future__ import annotations

import pandas as pd

from src.cleaning import CleanResult


def align(results: list[CleanResult], calendar: pd.DatetimeIndex
          ) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Return (close, volume, log) aligned to ``calendar``."""
    closes, volumes, log = {}, {}, []
    for r in results:
        df = r.data
        off = df.index.difference(calendar)
        for date in off:
            log.append({"ticker": r.ticker, "date": date.date(),
                        "event": "off-calendar value",
                        "value": df.at[date, "Close"],
                        "action": "dropped (D1)"})
        on = df.reindex(calendar)
        for date in on.index[on["Close"].isna()]:
            if date < df.index.min():
                reason = "before first observation"
            elif date > df.index.max():
                reason = "after last observation"
            else:
                reason = "no value on trading day"
            log.append({"ticker": r.ticker, "date": date.date(),
                        "event": reason, "value": None,
                        "action": "left as NaN (D1)"})
        closes[r.ticker] = on["Close"]
        volumes[r.ticker] = on["Volume"]
    close = pd.DataFrame(closes, index=calendar)
    volume = pd.DataFrame(volumes, index=calendar)
    close.index.name = volume.index.name = "Date"
    return close, volume, pd.DataFrame(
        log, columns=["ticker", "date", "event", "value", "action"])
