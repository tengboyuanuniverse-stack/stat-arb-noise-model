# Literature note: what is known, and what this project adds

Written 2026-12-10, before any benchmark or model code, as D8 requires.
It answers one question: **is the contribution planned in D8 actually
new, and if only partly, which part?**

**How it was checked.** Every reference below was verified against at
least one bibliographic record (publisher, DOI resolver, RePEc/IDEAS or
arXiv). The "Read" column says how much was read: *full* (the whole text),
*abstract* (the abstract or a summary, because the paper is paywalled), or
*README* (a project page only). Summaries are written for this note, not
quoted. Where a summary rests on an abstract, treat it as that, not as a
reading of the paper.

---

## 1. Pairs trading: does it work?

| Reference | Read | What it establishes |
|---|---|---|
| Gatev, Goetzmann & Rouwenhorst (2006). Pairs trading: performance of a relative-value arbitrage rule. *Review of Financial Studies* 19(3), 797–827. [doi:10.1093/rfs/hhj020](https://doi.org/10.1093/rfs/hhj020) | abstract | The founding study. Pairs are matched by minimum distance between normalised prices, and a simple rule earned excess returns of up to about 11% a year in 1962–2002, above conservative cost estimates. **It also compares the real pairs with randomly matched ones**, which earn much less. That is an early form of the "compare against a null" idea this project uses. |
| Do & Faff (2010). Does simple pairs trading still work? *Financial Analysts Journal* 66(4), 83–95. [doi:10.2469/faj.v66.n4.1](https://doi.org/10.2469/faj.v66.n4.1) | abstract | Extends Gatev et al. to 2009. Profits declined; the authors attribute much of the decline to rising arbitrage risk, not only to markets becoming more efficient. The strategy held up comparatively well in the 2000–02 and 2007–09 crises. |
| Krauss (2017). Statistical arbitrage pairs trading strategies: review and outlook. *Journal of Economic Surveys* 31(2), 513–545. [doi:10.1111/joes.12153](https://doi.org/10.1111/joes.12153) | abstract | The standard survey. It sorts the literature into distance, cointegration, time-series, stochastic-control and other approaches, and reviews profitability once frictions are included. |

**Takeaway:** profitability of plain pairs trading is well documented and
known to be fading. A study whose result is only "pairs trading on recent
US data earns about nothing after costs" would not be new.

## 2. Comparing ways to select pairs

| Reference | Read | What it establishes |
|---|---|---|
| Huck & Afawubo (2015). Pairs trading and selection methods: is cointegration superior? *Applied Economics* 47(6), 599–613. [doi:10.1080/00036846.2014.975417](https://doi.org/10.1080/00036846.2014.975417) | abstract | On S&P 500 stocks, the distance method's excess returns become insignificant after risk and costs, while cointegration-based selection is reported as higher and more stable. |
| Rad, Low & Faff (2016). The profitability of pairs trading strategies: distance, cointegration and copula methods. *Quantitative Finance* 16(10), 1541–1558. [doi:10.1080/14697688.2016.1164337](https://doi.org/10.1080/14697688.2016.1164337) | abstract | Compares three selection methods on US equities over a long sample. Distance and cointegration perform similarly before costs, copula lower; all shrink substantially after costs. |
| Smith & Xu (2017). A good pair: alternative pairs-trading strategies. *Financial Markets and Portfolio Management* 31(1), 1–26. [doi:10.1007/s11408-016-0280-x](https://doi.org/10.1007/s11408-016-0280-x) | abstract | Distance versus cointegration on US equities 1980–2014. The choice of parameters matters a lot for measured profitability. |
| Clegg & Krauss (2018). Pairs trading with partial cointegration. *Quantitative Finance* 18(1), 121–138. [doi:10.1080/14697688.2017.1370122](https://doi.org/10.1080/14697688.2017.1370122) | abstract | Proposes a relaxed model in which the spread has both a mean-reverting and a random-walk part, with an estimator and a test. It is benchmarked on survivor-bias-free S&P 500 data. |

**Takeaway:** method comparisons exist, but **all are on real data, where
nobody knows which pairs were truly related.** So they rank methods by
profit, and profit mixes selection quality with trading rules, costs
and the regime. None of them reports how many selected pairs were
false, because on real data that is unobservable. (This rests on
abstracts; reading the full texts is a follow-up, see §6.)

## 3. Data snooping, multiple testing and backtest overfitting

| Reference | Read | What it establishes |
|---|---|---|
| Benjamini & Hochberg (1995). Controlling the false discovery rate. *JRSS B* 57(1), 289–300. [doi:10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) | known method | The BH procedure: controls the expected share of false discoveries. |
| Benjamini & Yekutieli (2001). FDR control under dependency. *Annals of Statistics* 29(4), 1165–1188. [doi:10.1214/aos/1013699998](https://doi.org/10.1214/aos/1013699998) | known method | BH remains valid under positive regression dependence; the BY variant is valid under any dependence but is more conservative. |
| Fithian & Lei (2022). Conditional calibration for FDR control under dependence. *Annals of Statistics* 50(6), 3091–3118. [doi:10.1214/21-AOS2137](https://doi.org/10.1214/21-AOS2137) | abstract | The dependence-adjusted BH (dBH). It is at least as powerful as BH under positive dependence and as BY in general, while keeping FDR control. |
| White (2000). A reality check for data snooping. *Econometrica* 68(5), 1097–1126. [doi:10.1111/1468-0262.00152](https://doi.org/10.1111/1468-0262.00152) | known method | Bootstrap test of whether the best of many strategies beats a benchmark once the search is accounted for. |
| Sullivan, Timmermann & White (1999). Data-snooping, technical trading rule performance, and the bootstrap. *Journal of Finance* 54(5), 1647–1691. [doi:10.1111/0022-1082.00163](https://doi.org/10.1111/0022-1082.00163) | abstract | The Reality Check applied to thousands of technical rules: much apparent profitability disappears once the search is accounted for. |
| Hansen (2005). A test for superior predictive ability. *JBES* 23(4), 365–380. [doi:10.1198/073500105000000063](https://doi.org/10.1198/073500105000000063) | known method | The SPA test: a refinement of the Reality Check that is less affected by poor strategies in the set. |
| Barras, Scaillet & Wermers (2010). False discoveries in mutual fund performance. *Journal of Finance* 65(1), 179–216. [doi:10.1111/j.1540-6261.2009.01527.x](https://doi.org/10.1111/j.1540-6261.2009.01527.x) | abstract | Brings FDR estimation into finance to separate skill from luck among many funds. |
| Harvey, Liu & Zhu (2016). …and the cross-section of expected returns. *Review of Financial Studies* 29(1), 5–68. [doi:10.1093/rfs/hhv059](https://doi.org/10.1093/rfs/hhv059) | abstract | After hundreds of factors tried, a new factor should clear a t-ratio of about 3, not 2; many published findings are likely false. |
| Bailey & López de Prado (2014). The deflated Sharpe ratio. *Journal of Portfolio Management* 40(5), 94–107. [doi:10.3905/jpm.2014.40.5.094](https://doi.org/10.3905/jpm.2014.40.5.094) | abstract | Adjusts a Sharpe ratio for the number of trials, non-normal returns and sample length. |
| Bailey, Borwein, López de Prado & Zhu (2017). The probability of backtest overfitting. *Journal of Computational Finance* 20(4). [doi:10.21314/JCF.2016.322](https://doi.org/10.21314/JCF.2016.322) | abstract | Estimates how likely the best in-sample configuration underperforms out of sample (combinatorially symmetric cross-validation). |
| Psaradellis, Laws, Pantelous & Sermpinis (2023). Technical analysis, spread trading, and data snooping control. *International Journal of Forecasting* 39(1), 178–191. [doi:10.1016/j.ijforecast.2021.10.002](https://doi.org/10.1016/j.ijforecast.2021.10.002) | abstract | The closest published finance work that combines spreads and FDR. It applies Barras-style FDR to about 18,000 technical rules on 15 fixed spreads. **The spreads are chosen in advance, so pair selection isn't the thing being tested.** |

**Takeaway:** the tools are mature and general. They measure snooping
over a set of *strategies* or *funds*. None is specific to pair
selection's structure: about N²/2 tests that share legs and are
therefore correlated, with non-stationary inputs.

## 4. Do the statistical tests behave on realistic data?

- Monte Carlo studies of cointegration tests under GARCH-type errors
  report size distortions that depend on the volatility process. Engle–Granger
  holds up better than some alternatives, while near-integrated or
  non-stationary variance and variance breaks distort it more. The
  evidence is mixed and differs by design. *Read: search summaries only;
  the specific papers to cite are a follow-up (§6).*
- For BH under dependence, general theory covers positive regression
  dependence, and BY or dBH cover the rest. **No study was found that checks
  whether BH actually holds its FDR target when the tests are pairs
  sharing legs, under factor structure, fat tails and breaks.**

## 5. Closest work, read in detail

**Zheng (2026). On the boundary of admission gates: an injected-truth
study of falsification-first selection in quantitative strategy research.
arXiv:2610.07701 [cs.AI]. [doi:10.48550/arXiv.2610.07701](https://doi.org/10.48550/arXiv.2610.07701).**
*Read: full text (HTML, v1). Preprint, not peer-reviewed.*
- **What it does:** plants known signals among candidate strategies on
  synthetic and real-calibrated panels (29 Chinese ETFs), then tests
  whether "admission gates" (deflated Sharpe ratio, sub-period
  stability and similar) reduce false adoptions.
- **Its key device is a random-admission control:** a rule that adopts
  at the same rate as the gate, but by coin flip. A gate carries
  information only if it beats that control; otherwise it is merely
  stricter.
- **Its findings:** gates help only when signals are weak, and they
  cut adoption sharply. Criteria computed on absolute rather than excess
  returns silently reject everything.
- **Overlap with D8:** the injected-truth idea is shared. Its candidates
  are generic strategies, not pairs. It doesn't study cointegration
  screening, distance or correlation selection, BH/BY under pair
  dependence, or relationships that break.
- **What to adopt:** the equal-rate random control. Without it, a
  method that simply selects fewer pairs would look "better" (D8
  amendment 1 below).

**Chen (2026). us-equity-pairs: does classic statistical arbitrage
survive costs? GitHub, [SiyanChen929/us-equity-pairs](https://github.com/SiyanChen929/us-equity-pairs),
with a 10-page report in `paper/`.** *Read: README only. Informal, not
peer-reviewed.*
- **What it does:** screens all 13,917 within-sector S&P 500 pairs with
  Engle–Granger in both orientations plus within-sector BH, then adds
  further filters, borrow costs, next-day execution, purged nested
  walk-forward validation and a block-bootstrap null that repeats the
  winner-selection step.
- **Its findings:** no edge after costs (−0.46% net a year over a
  3-year held-out window). Only 7 of 110 slots passed every strict
  filter. The "best ten pairs" curve is reproduced by the
  selection-under-null bootstrap. Some edge remains, but it is episodic
  and cross-sectional.
- **Overlap with D8 Part B: large.** Same question (does selection
  survive costs and a selection-bias null?), same tools (Engle–Granger
  with BH, walk-forward, borrow costs), and a null result.
- **Differences:** this project pre-registers its rules with dates
  before results; its universe mixes ETFs and stocks; and it compares
  the real data with a *known-truth* calibrated null rather than a
  bootstrap one. Chen also works from current S&P 500 constituents,
  so it shares this project's survivorship limitation.

## 6. Verdict: is the gap real?

**Partly. The novelty is narrower than D8 states, and it sits in Part A.**

1. **Part B is not new on its own.** A real-data test of FDR-screened
   pairs against a selection-bias null, with costs, already exists
   (Chen 2026, informal). Its ancestor, comparing against random pairs,
   goes back to Gatev et al. (2006). Part B is worth doing as a
   **pre-registered replication and extension**, and it should be
   described that way.
2. **Part A has a defensible gap:** *a known-truth benchmark of pair
   selection itself.* It measures how many selected pairs are false
   (false-discovery proportion), how many true pairs are found, and how
   much selection inflates the Sharpe ratio. It covers distance,
   correlation and Engle–Granger with no correction, BH, BY and dBH,
   under pair-structured dependence, fat tails, volatility clustering and
   relationship breaks, against an equal-rate random control.
   - The real-data comparisons (§2) can't measure false selections.
   - The overfitting tools (§3) aren't built for pair structure.
   - The injected-truth preprint (§5) studies generic strategies.
   - Nothing found checks whether **BH holds its FDR target in pair
     screening** (§4).
3. **The sharpest one-sentence claim** this supports: *"On synthetic
   panels with known pairs, we measure how often standard pair-selection
   rules pick noise, whether FDR procedures keep their promise when pair
   tests share legs, and how much of a pairs backtest's Sharpe ratio is
   selection inflation, then check the same quantities against a
   pre-registered real-data test."*
4. **Not claimed:** a profitable strategy; results outside US large
   caps and ETFs; anything intraday; survivorship-free results.

**Limits of this review, and what to do about them:**
- **It was a targeted search, not a systematic review.** The method
  comparisons in §2 were read at abstract level; a full-text read of
  Rad et al. and Huck & Afawubo is needed to confirm they report nothing
  on false selection rates.
- **§4 needs specific citations** for cointegration-test size under GARCH
  and fat tails.
- **Recheck before release:** search again at publication time (arXiv
  q-fin, SSRN, GitHub), since this area is active. Both closest works
  appeared in autumn 2026.

## 7. Amendments to D8 this implies (applied to D8 on 2026-12-10, before confirmation)

1. **Add an equal-rate random-selection control to Part A** (from Zheng
   2026). For each method, randomly select the same number of pairs;
   the method carries information only if its false-discovery
   proportion is lower than the control's.
2. **Add dBH (Fithian & Lei 2022) to the methods compared,** next to BH
   and BY. It is the method designed for exactly this kind of dependence.
3. **Make "does BH control FDR under pair dependence?" an explicit
   primary Part A outcome:** the realised false-discovery proportion
   against q, by scenario.
4. **Reframe Part B** as a pre-registered replication and extension of
   Gatev et al. (2006) and Chen (2026), not as the novel part. Cite both.
5. **Pre-registration must be publicly timestamped to count.** Local
   commit dates can be edited. Before running Part A, either push
   `DECISIONS.md` to a public repository or register it on OSF or
   AsPredicted. This is the user's call, since the project is not pushed
   at present.
