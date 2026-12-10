# Research decisions

Decisions that affect results are written here **before** the code that
depends on them runs, with the date they were made. A decision is changed
only by adding a new dated entry that says what changed and why, never by
editing an old one.

---

## D1 — Calendar alignment (decided 2026-12-10)

**Rule:** every series is aligned to the consensus trading calendar (2,247
days, 2018-01-02 to 2026-12-09, built from the 23 tradables; see
`src/cleaning.py`).

| Case | Action |
|---|---|
| Environment value on a day that isn't a trading day (VIX on US holidays from mid-2022; US10Y on Good Friday 2021/2023/2026 and 2025-01-09) | **Dropped.** Each drop is logged with its date and value. |
| Trading day with no value (US10Y on Columbus Day and Veterans Day; any gap a tradable might have) | **Left as NaN.** No forward-fill. |
| Gap before a series' first date (XLC before 2018-06-19) | **Left as NaN.** No backfill. |

**Why:** the model trades on the stock calendar, so a value from a day the
market was closed has nothing to trade against. Forward-filling a yield on
Columbus Day would invent a reading that never happened.

**What this leaves for later:** a feature that needs a value on every day
(e.g. the yield level in a regression) must handle the NaN explicitly:
either drop that day for that feature or carry the last value with an
explicit, logged `ffill(limit=1)`. That choice belongs to the feature, not
to the data layer, and gets its own entry here when it's made.

Implemented in `src/alignment.py`. Every action is written to
`reports/alignment_log.csv`.

---

## D2 — Walk-forward split (decided 2026-12-10)

> Status: proposed and confirmed on 2026-12-10, before any model was
> fitted. Binding from that date; changes only via a new dated entry.

**Final holdout:** the last 12 months, **2025-12-10 to 2026-12-09**. It is
never used for fitting, tuning, threshold choice or feature selection. It's
run once, at the end, and the result is reported whatever it is.

**Walk-forward on the rest (2018-01-02 to 2025-12-09):**

| Setting | Value |
|---|---|
| Training window | Rolling, 3 years (756 trading days) |
| Test window | 6 months (126 trading days) |
| Step | 6 months: test windows don't overlap |
| Embargo | 21 trading days between the end of training and the start of testing |
| First test window | Starts ~2021-02 (after 3 years of training plus the embargo) |
| Number of test folds | About 9 (Feb 2021 to Dec 2025) |

**Rules that go with it:**
- Every parameter (z-score thresholds, lookbacks, the noise filter's cutoff)
  is chosen using training data only, inside each fold.
- The embargo is at least as long as the longest lookback or holding
  period. If a later feature uses a longer window, the embargo grows to
  match, recorded as a new entry here.
- Results are reported per fold as well as pooled, so one good regime
  (e.g. 2022) can't carry the average.
- The number of configurations tried is recorded, so the final result can
  be read against how much searching went into it.

**Why rolling, not expanding:** stat-arb relationships drift, and a 2018
spread relationship may not describe 2025. A rolling window tests whether
the method keeps working on recent data. An expanding-window run can be
added as a robustness check, labelled as such.

---

## D3 — Hypothesis, label, embargo, baseline (decided 2026-12-10)

**Hypothesis (one sentence):** a spread deviation that passes the noise
filter reverts within H days more often than one that does not, out of
sample, after costs.

**Spread and signal.** For a selected pair (A, B), the hedge ratio β comes
from an OLS fit of log A on log B over the training window only. The spread
is `log A − β·log B`. Its z-score uses a rolling mean and standard deviation
over **L = 20 trading days**, so every value uses only past data. A
*signal* is a day when |z| first reaches **2.0**.

**Label.** A signal is **good (1)** if, within **H trading days** of entry
(entry at the next day's close, after the signal day), |z| falls to **0.5**
or below *and* the reversion's gross profit covers the round-trip costs in
D5. Otherwise it is **bad (0)**, a false signal. Reverting by less than the
costs counts as bad.

**H = 10 trading days.** It is fixed before looking at any spread data,
because tuning H on results would defeat the test. Reasoning: two weeks is
long enough for a liquid ETF/stock pair to revert if the deviation is
temporary, and short enough that a move that hasn't reverted is plausibly
a real change rather than noise. H = 5 and H = 20 are reported as a
robustness check only and are never used to choose H.

**Leakage control.**
- **Purging (the essential part):** any training-window signal whose
  label window (entry + H days) extends past the end of training is
  dropped from training, so no training label uses test-period prices.
- **Embargo:** the gap between training and testing is max(L, H) = 20
  trading days. That fits within D2's 21-day embargo, so D2 stands as
  written. Feature lookback alone doesn't leak (reading past data is
  legitimate at test time), so taking the max is a conservative rule, not
  a requirement. It is kept for simplicity.

**Baseline.** An unfiltered z-score strategy on the same selected pairs:
take every signal (|z| ≥ 2.0), exit at |z| ≤ 0.5 or after H days, whichever
comes first. Its thresholds are fixed above and never tuned. The filter has
to beat this baseline, not zero.

---

## D4 — Pair selection and controls (decided 2026-12-10)

**Selection happens inside each training window only.** Every candidate
pair gets an Engle–Granger cointegration test on log prices over the
training window. Pairs are kept by **Benjamini–Hochberg at q = 0.10**
across all candidates in that window.

**Why Benjamini–Hochberg, not Bonferroni.** The goal is a *set* of pairs
to trade, so the right quantity to control is the expected share of false
pairs in that set (the false discovery rate). Bonferroni controls the
chance of even one false pair. With ~250 tests that is so strict it would
likely select almost nothing, leaving no signals to evaluate. Caveat: pair
tests share legs, so they are correlated. BH is valid under positive
dependence, which is plausible here but not guaranteed. Benjamini–Yekutieli
(valid under any dependence, more conservative) is reported as a robustness
check.

**Out-of-sample survival is reported per fold:** pairs tested, pairs
selected, and pairs whose spread, using the *training* β, is still
stationary in the test window (ADF p < 0.05). The share that survives is
itself a measure of how much of the selection was noise.

**Negative controls:** SPY/VOO, XLK/AAPL, XLK/MSFT.
- SPY and VOO track the same index. Their spread is tracking noise, smaller
  than trading costs. XLK/AAPL and XLK/MSFT are mechanically linked, since
  both stocks are large XLK holdings.
- These pairs will almost certainly *pass* cointegration selection. They
  test the **noise filter plus costs**, not the selection step.
- They are **excluded from the main pair set** and from the main results.
  They are run in parallel, through the same filter, and reported
  separately.
- Expected outcome: the filter takes no trades on them, or only trades
  whose labels are good after costs. Any trade the filter takes on a
  control and labels bad is reported as a **filter failure**, not averaged
  away.

---

## D5 — Costs, success metric, scope limits (decided 2026-12-10; clarifies D2, does not change it)

**Costs.**
- Trading: 5 bps of notional per side per leg (entry and exit, both legs).
- Borrow: **0.5% a year** on the short leg's notional for every day held,
  a general-collateral rate for liquid large caps and ETFs. Rerun at 2% a
  year as a sensitivity check.
- No market impact is modelled; positions are assumed small. That is a
  stated limitation, not a claim.

**Primary success metric: signal quality versus the D3 baseline**, on the
same out-of-sample signals:
- **Precision:** share of signals taken that are good (label 1). The
  filter must raise it relative to the baseline.
- **Retention:** share of the baseline's good signals that the filter
  keeps. Without this, a filter that rejects everything would score
  perfectly on false signals. Both numbers are always reported together.
- A filter keeping fewer than 20% of the baseline's good signals is
  reported as too sparse to judge, whatever its precision.
- Uncertainty: precision difference with a bootstrap confidence interval
  resampled by fold.
- Net return after costs is a **secondary** metric.

**How to read D2's final holdout.** The split is unchanged. The holdout
(about 250 trading days) is a **sanity check, not proof**: a year of data
cannot statistically confirm a Sharpe ratio near 0.5. It is run once and
reported whatever the result. Conclusions rest on the walk-forward folds.

**VIX and rate conditioning** is a robustness check only, not part of the
main model. Eight years contain only a handful of distinct regimes (2018,
2020, 2022, after), too few to fit regime rules reliably.

**Universe limitation:** the five single stocks (AAPL, MSFT, AMZN, JPM,
XOM) were picked in 2026 knowing they are large and liquid now. That is
survivorship bias. It matters less for pairs than for trend strategies, but
it is stated in the README.

**Follow-up (not done yet):** unit tests for the cleaning and alignment
logic on small synthetic data, so the logic is tested even where the real
data hasn't been pulled. Tracked in the README under "Next steps".

---

## D6 — Trading calendar source and the gap rule (decided 2026-12-10; replaces D1's calendar source, keeps D1's rules)

**Calendar:** the NYSE session calendar from the `exchange_calendars`
package (`XNYS`), from the study start to the latest date any tradable has
data. It replaces the consensus calendar (a day counted if at least half of
the tradables had a row).

**Why:** with a larger universe that includes later listings, a consensus
can fall below 50% on real early trading days and silently drop them. An
exchange calendar doesn't depend on the data. It was checked against SPY's
history before switching: an exact match over 2018-01-02 to 2026-12-09,
including the one-off closures on 2018-12-05 and 2025-01-09. The consensus
is still computed, but only as a cross-check, and any disagreement is
printed in the cleaning report.

**Gap rule (applies to D1 and the data tests):** gaps are allowed, but
unlogged gaps are not. A day missing inside a tradable's history (a trading
halt, for example) passes the tests if the cleaning checks logged it. The
earlier test asserted that tradables had *no* gaps; that held for 23 liquid
names but isn't a reasonable expectation at 150+.

D1's alignment rules are unchanged: off-calendar values are dropped and
logged, and missing values stay NaN with no filling.

---

## D7 — Universe expansion to 150 (decided 2026-12-10)

**Size:** 148 tradables (56 ETFs, 92 stocks) plus VIX and US10Y. The code
is built to scale to about 200. See `src/universe.py` for the list.

**Selection rules:**
- **ETFs:** launched before 2016 and liquid today, with **one fund per
  exposure**. Near-identical funds (GLD/IAU, BND/AGG, EEM/IEMG, HYG/JNK,
  MDY/IJH, ...) are left out, because they are trivially cointegrated and
  would crowd pair selection, the same problem as SPY/VOO. SPY/VOO stays
  as the deliberate negative control (D4). XLC (2018) and XLRE (2015) are
  kept to complete the sector set; XLC's late start is logged, not a gap.
- **Stocks:** listed well before 2016, large and liquid today, spread
  across all eleven sectors.
- **Excluded:** names with a ticker change or a large spin-off in
  2018–2026 (GE, MMM, RTX, T, DD, DOW, IBM, LIN), whose adjusted histories
  are hard to verify. This exclusion is itself a selection choice and is
  stated as such. Smaller spin-offs remain (PFE 2020, MRK 2021, EXC
  2022). Checked after the pull: Tiingo adjusts them through a split
  factor on the ex-date.
- **Amended after the pull (same day):** BK was replaced by TRV. Tiingo
  now maps the `BK` ticker to a TSX-listed fund with 5 rows, so BNY
  Mellon falls under the ticker-change exclusion above. The data tests
  now require every tradable to cover the full calendar unless its late
  start is declared (`LATE_START`: XLC only).

**Survivorship bias:** every name was picked in 2026 knowing it is large
now. There is no point-in-time index membership data, so this can't be
fixed, only stated (README Limitations). It applies with more force at
150 names than at 23.

**Effect on D4:** about 10,900 candidate pairs per training window instead
of ~250. Benjamini–Hochberg stays the method. With this many correlated
tests, the Benjamini–Yekutieli robustness check matters more and is
reported alongside, not optionally.

**Data budget:** Tiingo's free plan allows 50 requests an hour, 1,000 a
day and 1 GB a month. Ingestion skips fresh caches, appends only new rows
when the adjusted history is unchanged, and paces requests under a shared
hourly budget. The first full pull of the new names takes about 3 hours.
