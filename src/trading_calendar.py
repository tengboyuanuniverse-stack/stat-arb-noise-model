"""The trading calendar: NYSE sessions from the `exchange_calendars` package.

This replaced the consensus calendar (a day counted if half the tickers
traded) when the universe grew, because with many late-listed tickers a
consensus can silently drop real trading days. See DECISIONS.md, D6.

The NYSE calendar includes one-off closures such as the national days of
mourning on 2018-12-05 and 2025-01-09; it was checked against SPY's trading
history (an exact match over 2018-2026).
"""

from __future__ import annotations

import pandas as pd

EXCHANGE = "XNYS"
# Tiingo publishes end-of-day prices some time after the close; treat a
# session as available only this long after its close.
EOD_LAG = pd.Timedelta(hours=3)


def _calendar():
    import exchange_calendars as xc
    return xc.get_calendar(EXCHANGE)


def sessions(start: str | pd.Timestamp, end: str | pd.Timestamp
             ) -> pd.DatetimeIndex:
    """NYSE trading days from ``start`` to ``end`` inclusive (tz-naive)."""
    cal = _calendar()
    start, end = pd.Timestamp(start), pd.Timestamp(end)
    start = max(start, cal.first_session)
    end = min(end, cal.last_session)
    out = cal.sessions_in_range(start, end)
    return pd.DatetimeIndex(out.tz_localize(None) if out.tz else out)


def last_completed_session(now: pd.Timestamp | None = None) -> pd.Timestamp:
    """The latest session whose end-of-day data should be published by now."""
    cal = _calendar()
    now = pd.Timestamp.now(tz="UTC") if now is None else now
    if now.tzinfo is None:
        now = now.tz_localize("UTC")
    recent = cal.sessions_in_range(now.normalize().tz_localize(None)
                                   - pd.Timedelta(days=14),
                                   now.normalize().tz_localize(None))
    for session in reversed(recent):
        if cal.session_close(session) + EOD_LAG <= now:
            return pd.Timestamp(session).tz_localize(None) \
                if pd.Timestamp(session).tzinfo else pd.Timestamp(session)
    raise RuntimeError("no completed session in the last two weeks")
