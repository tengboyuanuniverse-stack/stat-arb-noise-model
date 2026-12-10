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
