# stat-arb-noise-model

Statistical-arbitrage research on liquid US ETFs and stocks: estimate fair
value, measure mispricing, and separate noise from information.

**Status:** sessions 1–2 of the build. Data ingestion, cleaning checks and
calendar alignment only. No storage layer, tests, or modelling yet.

Research decisions (calendar alignment, the walk-forward split) are written
down with dates in [`DECISIONS.md`](DECISIONS.md) before the code that
depends on them runs.

## Universe

25 series, daily from 2018-01-01 (`src/universe.py`):

| Group | Tickers | Source |
|---|---|---|
| Broad market | SPY, VOO, QQQ, IWM | Tiingo |
| Sector ETFs | XLB, XLC, XLE, XLF, XLI, XLK, XLP, XLRE, XLU, XLV, XLY | Tiingo |
| Bonds / gold | BND, TLT, GLD | Tiingo |
| Stocks | AAPL, MSFT, AMZN, JPM, XOM | Tiingo |
| Environment (not traded) | VIX (FRED `VIXCLS`), US10Y (FRED `DGS10`, 10-year Treasury yield, %) | FRED |

Tradables use Tiingo's adjusted close (splits and dividends) and
split-adjusted volume. The environment series are levels, not prices, and
have no volume.

## Session 1 — ingestion

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_ingest.py                 # download, refresh the cache
python run_ingest.py --offline       # cached CSVs only
python run_ingest.py --only SPY VIX  # a subset
```

Each series is cached to `data/<TICKER>.csv` (`Date,Close,Volume,Source`)
exactly as the source returned it, so reruns work offline. A failed download
never overwrites the cache. Price data isn't committed.

**Tiingo API key.** Tiingo needs a free token
([tiingo.com/account/api/token](https://www.tiingo.com/account/api/token)).
The loader looks for it in this order: the `TIINGO_API_KEY` environment
variable, the macOS Keychain (service `tiingo-api`), then a gitignored `.env`
file. The Keychain is the recommended place:

```bash
security add-generic-password -a "$USER" -s tiingo-api -w   # prompts for the token
```

The token is sent in a request header, never in a URL, and is never printed
or written to disk by the code.

## Session 2 — cleaning checks

```bash
python run_cleaning.py          # reads the cache only; works offline
```

| Check | How it's handled |
|---|---|
| Missing trading days | Left as a gap, never filled. Expected days come from a consensus calendar (a day counts if at least half the tradable tickers traded). |
| Duplicate dates | First row kept, the rest dropped. Every dropped row is logged, including whether its values disagreed. |
| Missing or non-positive prices on a trading day | Close set to NaN, row kept. |
| Blank rows on non-trading days | Dropped. FRED lists every weekday and leaves holidays blank. |
| One-day moves over 25% | Flagged, value kept unchanged. |
| Off-calendar dates | Kept, flagged. |

The full report is in [`reports/cleaning_report.md`](reports/cleaning_report.md),
and every logged issue with its action is in
[`reports/cleaning_log.csv`](reports/cleaning_log.csv). Nothing is filled or
dropped silently.

### What the checks found

- **All 23 tradables are clean:** no missing days, duplicates, bad prices or
  25% jumps. XLC starts 2018-06-19, its launch date, and that's noted rather
  than counted as missing. The consensus calendar (2,247 days) was
  cross-checked independently: the weekdays with no SPY row match the NYSE
  holiday schedule each year, including the one-off closures on 2018-12-05
  and 2025-01-09.
- **Unexpected: FRED's VIX has values on US market holidays from mid-2022
  onwards** (34 days, e.g. Memorial Day, July 4, Thanksgiving). Before that,
  holidays are blank. They're not stale copies: none equals the previous
  close. The likely cause is Cboe calculating VIX during its extended trading
  hours, but that isn't verified. They're kept and flagged. Any model aligning
  VIX to the stock calendar needs to decide whether to use them.
- **US10Y follows the bond-market calendar,** not the stock market's. It's
  blank on Columbus Day and Veterans Day when stocks trade (17 days, left as
  NaN). It has values on 4 days when stocks were closed: Good Friday in 2021,
  2023 and 2026, and 2025-01-09.
- **Large moves in the environment series are normal:** 36 VIX days and 3
  US10Y days (2020, when yields were near 0.5%) moved over 25% in a day. All
  are flagged and kept.

### Alignment (decision D1)

Every series is aligned to the 2,247-day trading calendar. Off-calendar
values are dropped (34 VIX, 4 US10Y). Trading days without a value stay NaN,
with no forward- or back-fill: 17 US10Y bond-market holidays, XLC's 116
days before launch, and 2026-12-09 for both FRED series, whose data ends a
day earlier. Each of the 173 actions is in
[`reports/alignment_log.csv`](reports/alignment_log.csv).
