# OSF registration of D8

> **Not submitted (2026-12-11).** The study was run the same day under
> D9, before any registration, so its results are not described as
> pre-registered. This package is kept as a record of the design as
> frozen at commit `1a75526`.

Purpose: give D8 a public, uneditable timestamp before any benchmark code
runs (D8, "Pre-registration must be public to count"). Prepared
2026-12-11. The project owner creates the account and submits; nothing
here is submitted automatically.

## What gets registered

The four files in [`upload/`](upload/), frozen from commit
`1a75526e37c99dc1d7bfd1f2814f6bfe1588e464` (D8 confirmed):

| File | What it is |
|---|---|
| `DECISIONS.md` | D1–D8. D8 is the design; D2–D5 define the protocol it uses |
| `LITERATURE.md` | Prior work, and why the contribution is narrowed to Part A |
| `universe.py` | The 148 tradables and 2 environment series (D7) |
| `MANIFEST.txt` | Source commit and SHA-256 of each file |

The manifest ties the OSF copy to the git history: anyone can check that
the registered files are byte-identical to that commit.

## Steps (about 15 minutes)

1. Sign in or create a free account at osf.io.
2. Create a project, e.g. *Selection noise in pairs trading*. Keep it
   private.
3. In the project's Files (OSF Storage), upload the four files from
   `docs/preregistration/upload/`.
4. Choose **Registrations → New registration**, and pick the
   **Open-Ended Registration** template (one summary field plus the
   project's files; it fits a design written as a document).
5. Paste the summary below into the summary field.
6. Choose **embargo** (stays private, date fixed now, made public
   automatically at the end, up to 4 years) or **make public
   immediately**. Either one fixes the timestamp.
7. Submit. OSF freezes a copy of the files; the registration can't be
   edited afterwards.
8. Send me the registration's DOI or URL and its date. I'll record it in
   D8; from then on Part A may start.

## Summary text to paste

> **Title:** Selection noise in pairs trading: a known-truth benchmark of
> pair selection under FDR control, with a pre-registered real-data null
> test
>
> This registration freezes the research design (decision D8 in the
> attached DECISIONS.md) before any benchmark or model code has been
> written or run. Only data ingestion, cleaning and storage exist at this
> point; no strategy, selection method or backtest has been applied to
> any data.
>
> **Question.** How much of a pairs-trading backtest comes from selecting
> pairs that looked related in the training window but were not?
>
> **Part A (primary contribution): synthetic benchmark with known truth.**
> Factor-model panels shaped like the real data (148 series, 2,247 days,
> walk-forward folds of 756 training days, 21-day embargo, 126 test
> days), calibrated on pre-holdout data only. K = 0, 10 or 50 pairs are
> planted as cointegrated (OU spreads, half-lives 5–60 days). Scenarios
> cross Gaussian vs Student-t (df = 4) innovations with volatility
> clustering and a calm/stressed regime switch, and stable vs breaking
> pairs. Methods: distance (top 20), correlation (top 20), Engle–Granger
> (uncorrected, BH and BY at q = 0.10), bivariate Johansen trace
> (uncorrected and BH), Engle–Granger with dBH (only if a valid
> implementation exists, otherwise dropped in a dated entry), and an
> equal-rate random-selection control. 100 replications per scenario,
> fixed seeds. Primary outcome: realised false-discovery proportion of
> BH, BY and dBH compared with q, by scenario, reported whichever way it
> goes. Secondary: FDP against the random control, power, out-of-sample
> survival of true vs false pairs, selection inflation of the Sharpe
> ratio, precision and retention. Sanity checks on independent random
> walks must pass before any scenario runs.
>
> **Part B: pre-registered replication and extension** of Gatev et al.
> (2006) and Chen (2026) on 148 US ETFs and large stocks (2018–2026),
> under the protocol in D2–D5. Null hypothesis: real selected pairs
> survive out of sample no more often than Part A's calibrated K = 0
> noise, and the baseline's net return is ≤ 0. The final year is a
> holdout, opened once after Parts A and B are final.
>
> **Deviations** from this design are made only through new dated
> entries in DECISIONS.md and are reported as deviations.
>
> **Integrity.** The attached MANIFEST.txt lists the git commit
> (1a75526e37c99dc1d7bfd1f2814f6bfe1588e464) and the SHA-256 of each
> registered file.

## After registering

Record here, and in D8: the registration DOI/URL, its date, and whether
it is embargoed (and until when).
