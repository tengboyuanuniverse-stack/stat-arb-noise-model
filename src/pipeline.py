"""The shared steps: cached raw data -> trading calendar -> cleaned series.

Both run_cleaning.py (the report) and run_store.py (the database) start
here, so they always work from the same calendar and the same cleaning.

The calendar is the NYSE session calendar (decision D6), from the study
start to the latest date any tradable has data for. The old consensus
calendar is still computed, only as a cross-check: any day where the two
disagree is reported.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from src.cleaning import CleanResult, clean, consensus_calendar
from src.data_loader import read_cache
from src.trading_calendar import sessions
from src.universe import START_DATE, TRADABLE, UNIVERSE


@dataclass
class Prepared:
    raw: dict[str, pd.DataFrame]
    calendar: pd.DatetimeIndex
    results: list[CleanResult]
    # Cross-check against the consensus of the data itself:
    consensus_only: pd.DatetimeIndex     # days the data has, NYSE doesn't
    exchange_only: pd.DatetimeIndex      # NYSE sessions most tickers lack


def prepare() -> Prepared:
    raw = {t: read_cache(t) for t in UNIVERSE}
    start = pd.Timestamp(START_DATE)
    end = max(raw[t].index.max() for t in TRADABLE)
    calendar = sessions(start, end)

    consensus = consensus_calendar({t: raw[t] for t in TRADABLE})
    consensus = consensus[(consensus >= start) & (consensus <= end)]

    results = [clean(t, raw[t], calendar, study_start=start)
               for t in UNIVERSE]
    return Prepared(raw, calendar, results,
                    consensus_only=consensus.difference(calendar),
                    exchange_only=calendar.difference(consensus))
