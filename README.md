# stat-arb-noise-model

Statistical-arbitrage research on liquid US ETFs and stocks. The question
(decision D8): **how much of a pairs-trading backtest comes from selecting
noise?**

- **Part A, the new contribution:** a benchmark on synthetic panels
  where the true pairs are known. It measures how often standard
  selection rules (distance, correlation, Engle–Granger, Johansen) pick
  noise, whether FDR corrections (BH, BY, dBH) keep their promise when
  pair tests share legs, and how much of a backtest's Sharpe ratio is
  selection inflation. Each method is compared with random selection at
  the same rate.
- **Part B, a pre-registered replication and extension of earlier work:**
  the same measures on 148 real ETFs and stocks.

[`docs/LITERATURE.md`](docs/LITERATURE.md) sets out what is already known
and why the new part is Part A.

**Status:** data foundation done: 150 series on the NYSE calendar, logged
cleaning and alignment, a reproducible store, and data tests. D8 (the
research design) is confirmed (2026-12-11) and awaits a public timestamp.
No modelling yet.

Research decisions (calendar alignment, the walk-forward split) are written
down with dates in [`DECISIONS.md`](DECISIONS.md) before the code that
depends on them runs.

## Universe

150 series, daily from 2018-01-01: 148 tradables (56 ETFs, 92 stocks) plus
two environment series. The full list is in `src/universe.py`; the
selection rules are decision D7.

| Group | Count | Examples |
|---|---:|---|
| Broad market ETFs | 10 | SPY, VOO, QQQ, IWM, DIA, MDY, IJR, IWD, IWF, RSP |
| International ETFs | 8 | EFA, EEM, EWJ, EWZ, FXI, EWG, EWU, INDA |
| Sector ETFs | 11 | XLB … XLY (all eleven SPDR sectors) |
| Industry ETFs | 13 | SMH, XBI, IBB, KRE, XOP, XRT, XHB, GDX, VNQ, OIH, XME, IYT, KIE |
| Bond ETFs | 10 | BND, TLT, IEF, SHY, LQD, HYG, TIP, MUB, EMB, BNDX |
| Commodity ETFs | 4 | GLD, SLV, USO, DBC |
| Stocks | 92 | Large caps across all eleven sectors, e.g. AAPL, JPM, XOM, JNJ, PG, CAT, NEE |
| Environment (not traded) | 2 | VIX (FRED `VIXCLS`), US10Y (FRED `DGS10`, 10-year Treasury yield, %) |

- **One ETF per exposure.** Near-identical funds such as GLD/IAU and
  BND/AGG are left out, because they'd crowd pair selection with trivial
  pairs. SPY/VOO is kept on purpose as a negative control (D4).
- **Adjusted prices.** Tradables use Tiingo's adjusted close (splits and
  dividends) and split-adjusted volume. The environment series are levels,
  not prices, and have no volume.

## Session 1 — ingestion

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_ingest.py                 # download, refresh the cache
python run_ingest.py --offline       # cached CSVs only
python run_ingest.py --only SPY VIX  # a subset
```

Each series is cached to `data/<TICKER>.csv` (`Date,Close,Volume,Source`)
exactly as the source returned it, so reruns work offline. Price data isn't
committed. Refreshing is designed around Tiingo's free plan (50 requests an
hour, 1,000 a day, 1 GB a month):

- **Fresh cache** (already has the last completed NYSE session): no request.
- **Stale cache:** only the last two weeks are fetched. If they overlap the
  cache exactly, the new rows are appended. If the overlap differs, a
  dividend or split has re-based the adjusted history, so the full history
  is fetched again.
- **Shared request budget** (`src/rate_limit.py`): 48 an hour and 950 a day,
  tracked across runs. When the budget is used up, the run waits, or with
  `--no-wait` it stops and the next run resumes where it left off.
- Every fetch is recorded in `data/ingest_log.csv`. A failed download never
  overwrites the cache.

The first full pull of all 150 takes about 3 hours on the free plan. Daily
refreshes cost one request per stale ticker.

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
| Missing trading days | Left as a gap, never filled. Expected days are NYSE sessions from `exchange_calendars` (D6); the data's own consensus calendar is a cross-check. |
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

- **All 148 tradables have complete histories:** no missing trading days,
  duplicates or bad prices on the NYSE calendar (2,247 sessions), and the
  data's own consensus calendar agrees on every day. XLC starts
  2018-06-19, its launch date; that's declared in `LATE_START` rather than
  counted as missing.
- **Spin-offs are adjusted.** Tiingo records a spin-off as a split factor
  on the ex-date. Checked against raw closes: PFE/Viatris 2020-11-17 (raw
  −3.5%, adjusted +1.8%), MRK/Organon 2021-06-03 (raw −2.6%, adjusted
  +2.1%), EXC/Constellation 2022-02-02 (raw −25.9%, adjusted +3.9%).
- **A reused ticker was caught and replaced.** Tiingo now maps `BK` to a
  TSX fund with 5 rows of data, not BNY Mellon. It was replaced with TRV,
  and the missing-days test now also checks that each tradable covers
  the whole calendar, which the inside-gap check couldn't see.
- **22 tradable moves over 25% in a day, all real and kept.** They are the
  March 2020 oil crash and rebound (XOP, OIH, USO, SLB, EOG, OXY, MPC,
  COP, FCX, SPG), USO on 2020-04-21 (the negative-oil-futures week),
  the 2020-11-09 vaccine rally (VLO, SPG), OXY 2020-06-05, earnings moves
  (CRM 2020-08, META 2022-02, NFLX 2022-04, INTC 2024-08, ORCL 2025-09),
  silver's crash on 2026-01-30 (SLV), NVDA 2026-11-23 (+31.5%, the
  semiconductor ETF rose 15% the same day) and INTC 2026-10-30 (−28.6% on
  4.4× normal volume). For the 2026 ones, Tiingo's raw fields were checked:
  no split or dividend, and the raw and adjusted returns match.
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

## Storage

```bash
python run_store.py     # rebuilds data/market.db and data/parquet/ from the cache
```

`run_store.py` runs the same cleaning and alignment as `run_cleaning.py`,
then rebuilds everything from scratch (`src/storage.py`):

| Where | What |
|---|---|
| `data/market.db` (SQLite) | `prices_raw` (as pulled), `prices_clean` (after cleaning; primary key `(ticker, date)`), `calendar`, `cleaning_log`, `alignment_log`, `inputs` (SHA-256 of each cached CSV), `meta` (build ID, code commit, build time, row counts) |
| `data/parquet/close.parquet`, `volume.parquet` | The aligned panel (decision D1): one column per ticker on the trading calendar, NaN where there's no value. Written only if `pyarrow` is installed; `read_close()` falls back to SQLite otherwise. |

Price tables hold the adjusted `close` and `volume` the model uses, plus
Tiingo's unadjusted `raw_close`, `raw_volume`, `div_cash` and
`split_factor`. These come in the same response, so they cost no extra
requests. They make corporate actions auditable without new API calls,
and let costs be charged on actual traded prices.

**Build ID.** Each build hashes every input file plus the code commit
into a `build_id` (e.g. `af4f4c758827`), and `storage.build_id()`
returns it. Every result records it (D8), so any number can be traced to
the exact data and code that produced it. If a dividend re-bases a
history, the next build gets a new ID.

Current build (150 tickers): 337,102 raw rows → 336,970 clean rows. The difference is the
132 blank FRED holiday rows, each logged.

**Raw data stays local.** `data/` (CSVs, the database, Parquet files) is
gitignored. The repo holds the code, the decisions and the reports, and
the data is rebuilt from them with `run_ingest.py` then `run_store.py`.

## Data tests

```bash
pytest
```

Three tests run on the stored data (`tests/test_data.py`). Each fails on
anything that happened without a log entry:

| Test | Checks |
|---|---|
| Missing days | The aligned panel is on the trading calendar, and every NaN in it is a logged alignment action. Gaps inside a tradable's history are allowed only if the cleaning checks logged them (D6). Each tradable covers the full calendar, or starts on its declared launch date. |
| Duplicates | No duplicate `(ticker, date)` in clean prices or the calendar. Raw duplicates were logged, and raw − clean row counts equal the logged drops. |
| Price sanity | Closes finite and positive, tradable volumes present and non-negative, environment series have no volume, and every one-day move over 25% was flagged. |

Each test was checked against a deliberately corrupted database (a deleted
row, a doubled price, a negative price, a history cut to 5 rows), and each
caught its case. On a
fresh clone with no `data/market.db`, the tests skip with a message instead
of failing.

## Limitations

- **Survivorship bias in the universe.** All 92 stocks (and the ETFs) were
  chosen in 2026 knowing which are large and liquid now. Without
  point-in-time index membership data this can't be fixed, only stated. It
  matters less for pairs than for trend strategies, but at 150 names it is
  a real bias, not a footnote.
- **Excluded spin-off and ticker-change names** (GE, MMM, RTX, T, DD, DOW,
  IBM, LIN). Leaving them out avoids hard-to-verify adjusted histories, but
  it is also a selection choice (D7).
- **Short history for regime claims.** Eight years hold only a handful of
  distinct market regimes, so VIX and rate conditioning is a robustness
  check, not part of the main model (D5).
- **No market impact.** Costs are 5 bps per side per leg plus 0.5% a year
  borrow on short legs (D5). Positions are assumed small.

## Next steps

- [ ] Unit tests for the cleaning and alignment logic on small synthetic
  data, so the logic is tested even on a fresh clone with no data pulled
  (the current data tests skip there).
- [x] Literature note ([`docs/LITERATURE.md`](docs/LITERATURE.md)); D8
  amended from it.
- [x] Confirm D8 (2026-12-11).
- [ ] Register D8 on OSF before Part A runs (package ready in
  [`docs/preregistration/`](docs/preregistration/OSF_REGISTRATION.md)).
- [ ] Part A: synthetic panel generator and the D8 sanity checks (these
  are also the synthetic unit tests above), then the benchmark runs.
- [ ] Part B: D2–D5 on the walk-forward folds; define the noise filter in
  its own entry before fitting it.
- [ ] Literature follow-ups: full-text read of Rad et al. and Huck &
  Afawubo; citations for cointegration-test size under GARCH and fat
  tails; recheck for new work before release.
- [ ] Open the holdout once, at the end.
