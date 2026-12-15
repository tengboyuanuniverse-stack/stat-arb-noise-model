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

---

## D8 — Research direction: selection-noise benchmark plus a pre-registered null test (proposed 2026-12-10)

> Status: **confirmed 2026-12-11** by the project owner, as amended
> below. Binding from now on; changes only via a new dated entry.
> No benchmark code runs until the public timestamp below is in place.
>
> **Amended 2026-12-10, before confirmation,** after the literature review
> (`docs/LITERATURE.md` §6–7). Five changes:
> 1. an equal-rate random-selection control;
> 2. dBH among the methods, if it can be implemented validly;
> 3. FDR control under pair dependence as a primary Part A outcome;
> 4. Part B reframed as a replication and extension;
> 5. pre-registration must be publicly timestamped.
>
> The text below is the amended version.

**The question:** how much of a pairs-trading backtest comes from
*selecting noise*, meaning pairs that looked related in the training
window but weren't? Part A measures it where the truth is known. Part B
measures it on the 148 real tradables under D2–D5, and compares the
result with Part A's no-real-pairs case.

**Contribution, after the literature review.** The new part is **Part
A**: a known-truth benchmark of pair selection itself. Existing method
comparisons use real data, where false selections can't be counted. The
general overfitting tools aren't built for pair tests that share legs.
The closest injected-truth study (Zheng 2026) evaluates generic
strategies, not pairs. No study was found that checks whether BH keeps
its FDR target in pair screening.

**Part B is not new on its own:** Gatev et al. (2006) compared real pairs
with random pairs, and Chen (2026) ran an FDR-screened S&P 500 pairs test
against a selection-bias null. Part B is presented as a
**pre-registered replication and extension** of that work. References
and caveats are in `docs/LITERATURE.md`.

### Part A — synthetic benchmark (truth known)

**Panels shaped like the real data:** 148 series and 2,247 days, run
through the same walk-forward geometry as D2 (756 training days, 21-day
embargo, 126 test days).

**Data-generating process.** Log prices come from a market factor plus
sector factors plus idiosyncratic noise. Factor loadings and volatilities
are calibrated to the real data **before the holdout only** (up to
2025-12-09). K pairs are planted as truly cointegrated: their spread is a
mean-reverting (Ornstein–Uhlenbeck) process with half-lives drawn from 5
to 60 days. Every other pair is non-cointegrated by construction.

**Scenarios,** each a variant of that process:

| Axis | Values |
|---|---|
| True pairs K | 0 (pure null), 10, 50 |
| Innovations | Gaussian; Student-t (df = 4) with volatility clustering and a calm/stressed regime switch in which factor volatility, and so cross-correlation, rises |
| Stability | Stable; half of the true pairs break (cointegration ends) mid-sample |

K = 0 is the key case. Every selected pair is false there, so any
backtest profit is selection noise by definition.

**Methods compared,** all with D3's strategy and D5's costs:
- **Distance:** the top 20 pairs by sum of squared normalised-price
  differences (the Gatev rule).
- **Correlation:** the top 20 pairs by return correlation.
- **Engle–Granger:** uncorrected p < 0.05, BH at q = 0.10, BY at q = 0.10.
- **Johansen trace test** (bivariate), uncorrected and with BH at
  q = 0.10. It is the other standard cointegration test, and Monte Carlo
  work reports it over-rejects (finds spurious cointegration) under
  heteroskedastic errors more than Engle–Granger does. That bears
  directly on the FDR question.
- **Engle–Granger with dBH** at q = 0.10 (Fithian & Lei 2022), the FDR
  procedure built for dependent tests. **Conditional:** dBH needs a model
  of how the test statistics depend on each other, which the paper gives
  for z- and t-statistics, not for Engle–Granger statistics. It is
  included only if a valid implementation exists, checked by the same
  sanity tests as the others. Otherwise it is dropped in a dated entry
  that gives the reason.
- **Equal-rate random control** (from Zheng 2026). For every method,
  scenario, fold and replication, select at random the same number of
  pairs the method selected. A method **carries information only if its
  false-discovery proportion is below its control's.** Otherwise it is
  just stricter, and a method that simply selects fewer pairs would look
  better than it is. This matters when K > 0; at K = 0 every selection is
  false for both.
- **Not included: copula-based selection.** In the literature (e.g. Rad,
  Low & Faff 2016) the copula method is mostly a trading rule applied to
  pairs chosen another way. It adds a fitting step per pair, which is
  expensive at about 10,900 pairs. It can be added later in a dated entry
  if the main results warrant it.

**Primary outcome — does FDR control hold up for pairs?** For BH, BY and
dBH, the realised false-discovery proportion averaged over replications,
compared with the target q, by scenario. Pair tests share legs and sit
on a factor structure, with fat tails and breaks, so the theory doesn't
settle whether BH stays at or below q. Exceeding q, and by how much, is
the headline result whichever way it goes.

**Also measured, per method, scenario and fold:**
- **False-discovery proportion** of the selected set, beside the random
  control's, and **power** (the share of true pairs found).
- **Out-of-sample survival:** the D4 ADF check, reported separately for
  true and false selected pairs. The survival rate of false pairs under
  K = 0 is the calibrated null that Part B compares with.
- **Selection inflation:** the in-sample Sharpe ratio of the selected pairs
  minus their out-of-sample Sharpe ratio, gross and net of D5 costs.
- **D5's precision and retention** for the baseline strategy.

**Replications:** 100 per scenario, with seeds fixed and recorded. If
compute forces fewer, that goes in a new dated entry before the runs.

**The benchmark has to pass sanity checks first.** On independent
Gaussian random walks with K = 0:
- uncorrected Engle–Granger should select close to 5% of pairs;
- BH should select at least one pair in at most about q of the
  replications.

These checks are the synthetic unit tests promised in D5's follow-up. If
the harness fails them, it is fixed before anything else runs.

### Part B — pre-registered real-data null test (replication and extension)

Builds on Gatev et al. (2006, random-pair comparison) and Chen (2026,
FDR-screened pairs against a selection-bias null); both are cited in any
write-up. **What it adds:**
- rules fixed and dated before any result;
- a mixed universe of ETFs and stocks;
- a comparison with a *known-truth* calibrated null from Part A, rather
  than only a bootstrap null.

- **Protocol:** D2–D5 exactly as written, on the 148 tradables. The D4
  negative controls are reported separately.
- **Primary outcomes, per fold and pooled:**
  1. pairs selected under BH and BY;
  2. the out-of-sample survival share, compared with Part A's K = 0
     survival share calibrated to the same data;
  3. the baseline's out-of-sample net return and D5 precision.
- **Null hypothesis:** the real selected pairs survive out of sample no
  more often than calibrated noise, and the baseline's net return is
  ≤ 0. The result is reported whichever way it goes.
- **The noise filter (D3) isn't defined yet.** It gets its own dated
  entry before any fitting. Until then Part B's primary result is
  baseline against calibrated null, not filter against baseline.
- **Holdout (D2):** opened once, after Parts A and B are final on the
  walk-forward folds. The date it was opened is recorded here.

**Pre-registration must be public to count.** Local commit dates can be
edited, so dating entries in this file isn't evidence on its own.
Before Part A runs, D8 (as confirmed) gets a public timestamp: a push to
a public repository, or a registration on OSF or AsPredicted. Which one
is the project owner's choice, recorded here when made. Results produced
before that timestamp are not described as pre-registered.

*Recorded 2026-12-11:* the owner chose **OSF registration**. The files
are frozen from commit `1a75526` in `docs/preregistration/upload/`, with
steps and summary text in `docs/preregistration/OSF_REGISTRATION.md`.
Registration DOI and date: *pending, to be recorded here.*

**Order of work:** literature note (done 2026-12-10) → confirm D8 (done
2026-12-11) →
public timestamp → harness and sanity tests → Part A runs → Part B on
the walk-forward folds → recheck the literature → holdout, once.

**Data provenance requirement (applies from now):** every result
records the store's build ID, so it can be traced to the exact cached
inputs (see Storage in the README).

---

## D9 — One-day scope for the selection-noise study (decided 2026-12-11; narrows D8, does not replace its question)

> Status: decided by the project owner on 2026-12-11, before any benchmark
> code was written. Reason: finish a first complete result today.

**What is run today.**
- **Part A, reduced:** the D8 data-generating process and all 12 scenarios
  (K = 0/10/50 × Gaussian / fat-tailed with regime switch × stable /
  breaking). Each replication is one independent window: 756 training
  days, 21-day embargo, 126 test days. 100 replications per scenario.
- **Methods:** distance top 20, correlation top 20, Engle–Granger
  uncorrected (p < 0.05), BH and BY at q = 0.10, each with its equal-rate
  random control.
- **Dropped today, with reasons:** Johansen (no time to build and validate
  a vectorised version); dBH (no valid dependence model for Engle–Granger
  statistics, as D8 anticipated). Both can return in a later entry.
- **Part B:** D4 selection (Engle–Granger + BH, q = 0.10) on the real
  tradables over the D2 walk-forward folds, with out-of-sample survival
  compared with Part A's K = 0 null calibrated to the same data, and the
  D3 baseline strategy's gross and net (D5) returns. The D3 noise filter
  is still undefined and is not part of today's result.
- **Engle–Granger implementation:** vectorised in numpy (OLS of log A on
  log B with intercept, ADF with one lag and no constant on the residual,
  as statsmodels does, MacKinnon p-value with N = 2), validated against
  statsmodels `coint`. *Corrected 2026-12-11: this line first said "with
  a constant", which was wrong. The code and statsmodels use none.*
  Each pair is tested in one direction (A on B, alphabetical order).
- **Holdout:** not opened today. It stays closed until Parts A and B are
  final and reviewed.

**Pre-registration.** OSF registration was not submitted before this
code ran. Today's results are therefore **not described as
pre-registered**. The design they follow was fixed in local commits
dated before the code (D8 confirmed 2026-12-11, commit 1a75526). That is
stated as a limitation.

**Recorded after the runs, 2026-12-11:**
- The sanity checks passed before any scenario ran: uncorrected
  Engle–Granger selected 5.14% of pairs on independent random walks, and
  BH selected anything in 8% of 100 panels.
- **Added beyond D9, labelled as robustness:** the whole benchmark rerun
  with 5 and 10 ADF lags, after the false picks were seen to concentrate
  on pairs sharing a leg with a true pair. The 1-lag run remains the
  primary result.
- Part B's out-of-sample survival is compared with the fat-tailed K = 0
  null (closest to the real kurtosis), with the Gaussian null shown
  beside it.

---

## D10 — Release fixes after code review (decided 2026-12-15)

> Status: decided 2026-12-15 before the v1.0 release. Every result in the
> README was regenerated after these changes.

- **Breaks happen after selection.** D8 said "mid-sample"; the first run
  drew break days from day 451, so about 58% of broken pairs broke inside
  the 756-day training window. They were scored as true pairs while not
  cointegrated over training. Breaks are now drawn from the test period
  onward (day 756+), so "true" always means cointegrated over training,
  and a break means the relationship dies after it was selected. The K = 0
  scenarios, the sanity checks and Part B are unaffected.
- **Uncertainty reported.** Part A reports the realised FDR with a 95%
  interval (100 panels per scenario). Part B tests whether real picks
  survive at a different rate from the null's (two-sided binomial test).
- **Reproducibility.** The fitted calibration (parameters only, no
  prices) is saved in `results/calibration.json`. Part A reruns from a
  fresh clone without market data and reproduces the committed results
  exactly.
- **Not changed:** one test direction per pair (alphabetical order), the
  D4 protocol, and the closed holdout. Johansen, dBH, the D3 noise filter
  and a heteroskedasticity-robust test remain future work.
