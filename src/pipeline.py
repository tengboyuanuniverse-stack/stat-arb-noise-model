"""The shared steps: cached raw data -> trading calendar -> cleaned series.

Both run_cleaning.py (the report) and run_store.py (the database) start
here, so they always work from the same calendar and the same cleaning.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from src.cleaning import CleanResult, clean, consensus_calendar
from src.data_loader import read_cache
from src.universe import START_DATE, TRADABLE, UNIVERSE


@dataclass
class Prepared:
    raw: dict[str, pd.DataFrame]
    calendar: pd.DatetimeIndex
    results: list[CleanResult]


def prepare() -> Prepared:
    raw = {t: read_cache(t) for t in UNIVERSE}
    start = pd.Timestamp(START_DATE)
    calendar = consensus_calendar({t: raw[t] for t in TRADABLE})
    calendar = calendar[calendar >= start]
    results = [clean(t, raw[t], calendar, study_start=start)
               for t in UNIVERSE]
    return Prepared(raw, calendar, results)
