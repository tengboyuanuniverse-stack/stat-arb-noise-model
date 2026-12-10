# Cleaning report

Universe: 150 tickers (148 tradable + 2 environment). Trading calendar: NYSE sessions, 2247 days, 2018-01-02 to 2026-12-09 (decision D6). Cross-check against the data's own consensus (a day at least half the tradables traded): no disagreements.

Rules: missing days are left as gaps (never filled); duplicate rows are dropped keeping the first; NaN or non-positive closes on trading days are set to NaN with the row kept; blank rows on non-trading days (FRED holidays) are dropped; one-day moves over 25% are flagged and kept. Every action is listed below.

## Summary

| Ticker | Group | Source | Rows pulled | First | Last | Missing trading day | Duplicate date | Missing price | Non-positive price | Jump > 25% | Off-calendar date | Empty non-trading-day row |
|---|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| SPY | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VOO | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| QQQ | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IWM | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DIA | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MDY | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IJR | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IWD | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IWF | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RSP | broad market ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EFA | international ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EEM | international ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EWJ | international ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EWZ | international ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FXI | international ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EWG | international ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EWU | international ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| INDA | international ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLB | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLC | sector ETF | tiingo | 2131 | 2018-06-19 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLE | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLF | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLI | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLK | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLP | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLRE | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLU | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLV | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XLY | sector ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SMH | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XBI | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IBB | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KRE | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XOP | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| XRT | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XHB | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GDX | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VNQ | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| OIH | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| XME | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IYT | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KIE | industry ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BND | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TLT | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IEF | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SHY | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LQD | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HYG | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TIP | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MUB | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EMB | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BNDX | bond ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GLD | commodity ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SLV | commodity ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| USO | commodity ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| DBC | commodity ETF | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AAPL | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MSFT | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GOOGL | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| META | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| NVDA | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| AVGO | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ORCL | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| CSCO | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| INTC | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| ADBE | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CRM | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| TXN | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| QCOM | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMD | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MU | stock: tech | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NFLX | stock: communication | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| DIS | stock: communication | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CMCSA | stock: communication | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VZ | stock: communication | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMZN | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HD | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MCD | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NKE | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SBUX | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LOW | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TGT | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BKNG | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TJX | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GM | stock: consumer disc. | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PG | stock: consumer staples | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KO | stock: consumer staples | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PEP | stock: consumer staples | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WMT | stock: consumer staples | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| COST | stock: consumer staples | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PM | stock: consumer staples | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CL | stock: consumer staples | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MDLZ | stock: consumer staples | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| JNJ | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UNH | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PFE | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MRK | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ABT | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TMO | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LLY | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BMY | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMGN | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GILD | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MDT | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CVS | stock: health care | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| JPM | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BAC | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WFC | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GS | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MS | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AXP | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BLK | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SCHW | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| USB | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PNC | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TRV | stock: financials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XOM | stock: energy | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CVX | stock: energy | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| COP | stock: energy | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| SLB | stock: energy | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| EOG | stock: energy | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| OXY | stock: energy | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| PSX | stock: energy | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VLO | stock: energy | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| MPC | stock: energy | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| CAT | stock: industrials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DE | stock: industrials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BA | stock: industrials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HON | stock: industrials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UNP | stock: industrials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UPS | stock: industrials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LMT | stock: industrials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FDX | stock: industrials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| APD | stock: materials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SHW | stock: materials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NEM | stock: materials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FCX | stock: materials | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| NEE | stock: utilities | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DUK | stock: utilities | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SO | stock: utilities | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D | stock: utilities | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AEP | stock: utilities | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EXC | stock: utilities | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMT | stock: real estate | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLD | stock: real estate | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SPG | stock: real estate | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| O | stock: real estate | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VIX | environment | fred:VIXCLS | 2331 | 2018-01-02 | 2026-12-08 | 0 | 0 | 0 | 0 | 36 | 34 | 51 |
| US10Y | environment | fred:DGS10 | 2331 | 2018-01-02 | 2026-12-08 | 0 | 0 | 17 | 0 | 3 | 4 | 81 |

## Per ticker

### SPY (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### VOO (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### QQQ (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### IWM (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### DIA (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MDY (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### IJR (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### IWD (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### IWF (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### RSP (broad market ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### EFA (international ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### EEM (international ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### EWJ (international ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### EWZ (international ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### FXI (international ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### EWG (international ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### EWU (international ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### INDA (international ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLB (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLC (sector ETF)

- Rows pulled: 2131 from tiingo; date range 2018-06-19 to 2026-12-09
- Note: history starts 2018-06-19, after the study start (2018-01-02); earlier dates are not counted as missing
- Issues: none

### XLE (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLF (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLI (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLK (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLP (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLRE (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLU (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLV (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XLY (sector ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### SMH (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XBI (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### IBB (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### KRE (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XOP (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2020-03-09: -36.9% (43.8634 on 2020-03-06 -> 27.6907)

### XRT (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XHB (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### GDX (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### VNQ (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### OIH (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2020-03-09: -32.2% (135.1838 on 2020-03-06 -> 91.5939)

### XME (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### IYT (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### KIE (industry ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### BND (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### TLT (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### IEF (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### SHY (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### LQD (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### HYG (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### TIP (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MUB (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### EMB (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### BNDX (bond ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### GLD (commodity ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### SLV (commodity ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2026-01-30: -28.5% (105.5700 on 2026-01-29 -> 75.4400)

### USO (commodity ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 2** — action: flagged; value kept unchanged
  - 2020-03-09: -25.3% (69.8400 on 2020-03-06 -> 52.1600)
  - 2020-04-21: -25.1% (30.0000 on 2020-04-20 -> 22.4800)

### DBC (commodity ETF)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### AAPL (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MSFT (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### GOOGL (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### META (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2022-02-03: -26.4% (319.9995 on 2022-02-02 -> 235.5513)

### NVDA (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2026-11-23: +31.5% (125.3235 on 2026-11-20 -> 164.7785)

### AVGO (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### ORCL (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2025-09-10: +35.9% (237.9389 on 2025-09-09 -> 323.4752)

### CSCO (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### INTC (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 2** — action: flagged; value kept unchanged
  - 2024-08-02: -26.1% (28.8600 on 2024-08-01 -> 21.3395)
  - 2026-10-30: -28.6% (92.0700 on 2026-10-29 -> 65.7600)

### ADBE (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### CRM (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2020-08-26: +26.0% (211.9318 on 2020-08-25 -> 267.1292)

### TXN (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### QCOM (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### AMD (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MU (stock: tech)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### NFLX (stock: communication)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2022-04-20: -35.1% (34.8610 on 2022-04-19 -> 22.6190)

### DIS (stock: communication)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### CMCSA (stock: communication)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### VZ (stock: communication)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### AMZN (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### HD (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MCD (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### NKE (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### SBUX (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### LOW (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### TGT (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### BKNG (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### TJX (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### GM (stock: consumer disc.)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### PG (stock: consumer staples)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### KO (stock: consumer staples)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### PEP (stock: consumer staples)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### WMT (stock: consumer staples)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### COST (stock: consumer staples)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### PM (stock: consumer staples)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### CL (stock: consumer staples)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MDLZ (stock: consumer staples)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### JNJ (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### UNH (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### PFE (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MRK (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### ABT (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### TMO (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### LLY (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### BMY (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### AMGN (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### GILD (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MDT (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### CVS (stock: health care)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### JPM (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### BAC (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### WFC (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### C (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### GS (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MS (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### AXP (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### BLK (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### SCHW (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### USB (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### PNC (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### TRV (stock: financials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XOM (stock: energy)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### CVX (stock: energy)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### COP (stock: energy)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2020-03-24: +25.2% (19.2832 on 2020-03-23 -> 24.1452)

### SLB (stock: energy)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2020-03-09: -27.4% (20.5550 on 2020-03-06 -> 14.9185)

### EOG (stock: energy)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2020-03-09: -32.0% (40.9677 on 2020-03-06 -> 27.8550)

### OXY (stock: energy)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 2** — action: flagged; value kept unchanged
  - 2020-03-09: -50.5% (23.4346 on 2020-03-06 -> 11.6039)
  - 2020-06-05: +33.7% (14.4237 on 2020-06-04 -> 19.2841)

### PSX (stock: energy)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### VLO (stock: energy)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2020-11-09: +31.2% (30.6047 on 2020-11-06 -> 40.1542)

### MPC (stock: energy)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2020-03-12: -27.0% (25.8767 on 2020-03-11 -> 18.8877)

### CAT (stock: industrials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### DE (stock: industrials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### BA (stock: industrials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### HON (stock: industrials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### UNP (stock: industrials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### UPS (stock: industrials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### LMT (stock: industrials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### FDX (stock: industrials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### APD (stock: materials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### SHW (stock: materials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### NEM (stock: materials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### FCX (stock: materials)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 1** — action: flagged; value kept unchanged
  - 2020-03-24: +29.7% (5.0289 on 2020-03-23 -> 6.5216)

### NEE (stock: utilities)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### DUK (stock: utilities)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### SO (stock: utilities)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### D (stock: utilities)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### AEP (stock: utilities)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### EXC (stock: utilities)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### AMT (stock: real estate)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### PLD (stock: real estate)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### SPG (stock: real estate)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- **Jump > 25%: 2** — action: flagged; value kept unchanged
  - 2020-03-16: -26.7% (62.9848 on 2020-03-13 -> 46.1599)
  - 2020-11-09: +27.9% (45.1496 on 2020-11-06 -> 57.7325)

### O (stock: real estate)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### VIX (environment)

- Rows pulled: 2331 from fred:VIXCLS; date range 2018-01-02 to 2026-12-08
- Environment variable (a level, not a price; no volume). Moves over 25% are common for this kind of series and are flagged, not treated as errors.
- **Jump > 25%: 36** — action: flagged; value kept unchanged
  - 2018-02-02: +28.5% (13.4700 on 2018-02-01 -> 17.3100)
  - 2018-02-05: +115.6% (17.3100 on 2018-02-02 -> 37.3200)
  - 2018-03-22: +30.7% (17.8600 on 2018-03-21 -> 23.3400)
  - 2018-05-29: +28.7% (13.2200 on 2018-05-25 -> 17.0200)
  - 2018-06-25: +25.9% (13.7700 on 2018-06-22 -> 17.3300)
  - 2018-10-10: +43.9% (15.9500 on 2018-10-09 -> 22.9600)
  - 2018-12-04: +26.2% (16.4400 on 2018-12-03 -> 20.7400)
  - 2019-05-07: +25.1% (15.4400 on 2019-05-06 -> 19.3200)
  - 2019-05-13: +28.1% (16.0400 on 2019-05-10 -> 20.5500)
  - 2019-08-05: +39.6% (17.6100 on 2019-08-02 -> 24.5900)
  - 2019-08-14: +26.1% (17.5200 on 2019-08-13 -> 22.1000)
  - 2020-01-27: +25.2% (14.5600 on 2020-01-24 -> 18.2300)
  - 2020-02-24: +46.5% (17.0800 on 2020-02-21 -> 25.0300)
  - 2020-02-27: +42.1% (27.5600 on 2020-02-26 -> 39.1600)
  - 2020-03-09: +29.9% (41.9400 on 2020-03-06 -> 54.4600)
  - 2020-03-12: +40.0% (53.9000 on 2020-03-11 -> 75.4700)
  - 2020-03-16: +43.0% (57.8300 on 2020-03-13 -> 82.6900)
  - 2020-06-11: +48.0% (27.5700 on 2020-06-10 -> 40.7900)
  - 2020-09-03: +26.5% (26.5700 on 2020-09-02 -> 33.6000)
  - 2021-01-27: +61.6% (23.0200 on 2021-01-26 -> 37.2100)
  - 2021-02-25: +35.4% (21.3400 on 2021-02-24 -> 28.8900)
  - 2021-05-12: +26.3% (21.8400 on 2021-05-11 -> 27.5900)
  - 2021-11-26: +54.0% (18.5800 on 2021-11-24 -> 28.6200)
  - 2024-08-02: +25.8% (18.5900 on 2024-08-01 -> 23.3900)
  - 2024-08-05: +64.9% (23.3900 on 2024-08-02 -> 38.5700)
  - 2024-08-06: -28.2% (38.5700 on 2024-08-05 -> 27.7100)
  - 2024-09-03: +33.2% (15.5500 on 2024-09-02 -> 20.7200)
  - 2024-12-18: +74.0% (15.8700 on 2024-12-17 -> 27.6200)
  - 2025-04-03: +39.6% (21.5100 on 2025-04-02 -> 30.0200)
  - 2025-04-04: +50.9% (30.0200 on 2025-04-03 -> 45.3100)
  - 2025-04-09: -35.8% (52.3300 on 2025-04-08 -> 33.6200)
  - 2025-10-10: +31.8% (16.4300 on 2025-10-09 -> 21.6600)
  - 2026-06-05: +39.7% (15.4000 on 2026-06-04 -> 21.5100)
  - 2026-11-05: +69.7% (16.6100 on 2026-11-04 -> 28.1800)
  - 2026-11-20: +26.2% (28.4400 on 2026-11-19 -> 35.8900)
  - 2026-11-23: -25.8% (35.8900 on 2026-11-20 -> 26.6200)
- **Off-calendar date: 34** — action: kept; flagged only
  - 2022-05-30: row on a non-trading day, Close=26.5400
  - 2022-06-20: row on a non-trading day, Close=31.0300
  - 2022-07-04: row on a non-trading day, Close=27.5300
  - 2022-09-05: row on a non-trading day, Close=25.9900
  - 2022-11-24: row on a non-trading day, Close=20.4200
  - 2023-01-16: row on a non-trading day, Close=19.4900
  - 2023-02-20: row on a non-trading day, Close=21.2300
  - 2023-05-29: row on a non-trading day, Close=17.4600
  - 2023-06-19: row on a non-trading day, Close=14.1900
  - 2023-07-04: row on a non-trading day, Close=13.7000
  - 2023-09-04: row on a non-trading day, Close=13.8200
  - 2023-11-23: row on a non-trading day, Close=12.8000
  - 2024-01-15: row on a non-trading day, Close=13.2500
  - 2024-02-19: row on a non-trading day, Close=14.7100
  - 2024-05-27: row on a non-trading day, Close=12.3600
  - 2024-06-19: row on a non-trading day, Close=12.4800
  - 2024-07-04: row on a non-trading day, Close=12.2600
  - 2024-09-02: row on a non-trading day, Close=15.5500
  - 2024-11-28: row on a non-trading day, Close=13.9000
  - 2025-01-09: row on a non-trading day, Close=18.0700
  - 2025-01-20: row on a non-trading day, Close=15.8100
  - 2025-02-17: row on a non-trading day, Close=15.3700
  - 2025-05-26: row on a non-trading day, Close=20.5700
  - 2025-06-19: row on a non-trading day, Close=22.1700
  - 2025-07-04: row on a non-trading day, Close=17.4800
  - 2025-09-01: row on a non-trading day, Close=16.1200
  - 2025-11-27: row on a non-trading day, Close=17.2100
  - 2026-01-19: row on a non-trading day, Close=18.8400
  - 2026-02-16: row on a non-trading day, Close=21.2000
  - 2026-05-25: row on a non-trading day, Close=16.5900
  - 2026-06-19: row on a non-trading day, Close=16.7800
  - 2026-07-03: row on a non-trading day, Close=15.8100
  - 2026-09-07: row on a non-trading day, Close=15.3000
  - 2026-11-26: row on a non-trading day, Close=26.8000
- **Empty non-trading-day row: 51** — action: row dropped
  - 2018-01-15: blank value on a non-trading day
  - 2018-02-19: blank value on a non-trading day
  - 2018-03-30: blank value on a non-trading day
  - 2018-05-28: blank value on a non-trading day
  - 2018-07-04: blank value on a non-trading day
  - 2018-09-03: blank value on a non-trading day
  - 2018-11-22: blank value on a non-trading day
  - 2018-12-05: blank value on a non-trading day
  - 2018-12-25: blank value on a non-trading day
  - 2019-01-01: blank value on a non-trading day
  - 2019-01-21: blank value on a non-trading day
  - 2019-02-18: blank value on a non-trading day
  - 2019-04-19: blank value on a non-trading day
  - 2019-05-27: blank value on a non-trading day
  - 2019-07-04: blank value on a non-trading day
  - 2019-09-02: blank value on a non-trading day
  - 2019-11-28: blank value on a non-trading day
  - 2019-12-25: blank value on a non-trading day
  - 2020-01-01: blank value on a non-trading day
  - 2020-01-20: blank value on a non-trading day
  - 2020-02-17: blank value on a non-trading day
  - 2020-04-10: blank value on a non-trading day
  - 2020-05-25: blank value on a non-trading day
  - 2020-07-03: blank value on a non-trading day
  - 2020-09-07: blank value on a non-trading day
  - 2020-11-26: blank value on a non-trading day
  - 2020-12-25: blank value on a non-trading day
  - 2021-01-01: blank value on a non-trading day
  - 2021-01-18: blank value on a non-trading day
  - 2021-02-15: blank value on a non-trading day
  - 2021-04-02: blank value on a non-trading day
  - 2021-05-31: blank value on a non-trading day
  - 2021-07-05: blank value on a non-trading day
  - 2021-09-06: blank value on a non-trading day
  - 2021-11-25: blank value on a non-trading day
  - 2021-12-24: blank value on a non-trading day
  - 2022-01-17: blank value on a non-trading day
  - 2022-02-21: blank value on a non-trading day
  - 2022-04-15: blank value on a non-trading day
  - 2022-12-26: blank value on a non-trading day
  - 2023-01-02: blank value on a non-trading day
  - 2023-04-07: blank value on a non-trading day
  - 2023-12-25: blank value on a non-trading day
  - 2024-01-01: blank value on a non-trading day
  - 2024-03-29: blank value on a non-trading day
  - 2024-12-25: blank value on a non-trading day
  - 2025-01-01: blank value on a non-trading day
  - 2025-04-18: blank value on a non-trading day
  - 2025-12-25: blank value on a non-trading day
  - 2026-01-01: blank value on a non-trading day
  - 2026-04-03: blank value on a non-trading day

### US10Y (environment)

- Rows pulled: 2331 from fred:DGS10; date range 2018-01-02 to 2026-12-08
- Environment variable (a level, not a price; no volume). Moves over 25% are common for this kind of series and are flagged, not treated as errors.
- **Missing price: 17** — action: Close set to NaN; row kept
  - 2018-10-08: Close=NaN
  - 2018-11-12: Close=NaN
  - 2019-10-14: Close=NaN
  - 2019-11-11: Close=NaN
  - 2020-10-12: Close=NaN
  - 2020-11-11: Close=NaN
  - 2021-10-11: Close=NaN
  - 2021-11-11: Close=NaN
  - 2022-10-10: Close=NaN
  - 2022-11-11: Close=NaN
  - 2023-10-09: Close=NaN
  - 2024-10-14: Close=NaN
  - 2024-11-11: Close=NaN
  - 2025-10-13: Close=NaN
  - 2025-11-11: Close=NaN
  - 2026-10-12: Close=NaN
  - 2026-11-11: Close=NaN
- **Jump > 25%: 3** — action: flagged; value kept unchanged
  - 2020-03-09: -27.0% (0.7400 on 2020-03-06 -> 0.5400)
  - 2020-03-10: +40.7% (0.5400 on 2020-03-09 -> 0.7600)
  - 2020-03-17: +39.7% (0.7300 on 2020-03-16 -> 1.0200)
- **Off-calendar date: 4** — action: kept; flagged only
  - 2021-04-02: row on a non-trading day, Close=1.7200
  - 2023-04-07: row on a non-trading day, Close=3.3900
  - 2025-01-09: row on a non-trading day, Close=4.6800
  - 2026-04-03: row on a non-trading day, Close=4.3500
- **Empty non-trading-day row: 81** — action: row dropped
  - 2018-01-15: blank value on a non-trading day
  - 2018-02-19: blank value on a non-trading day
  - 2018-03-30: blank value on a non-trading day
  - 2018-05-28: blank value on a non-trading day
  - 2018-07-04: blank value on a non-trading day
  - 2018-09-03: blank value on a non-trading day
  - 2018-11-22: blank value on a non-trading day
  - 2018-12-05: blank value on a non-trading day
  - 2018-12-25: blank value on a non-trading day
  - 2019-01-01: blank value on a non-trading day
  - 2019-01-21: blank value on a non-trading day
  - 2019-02-18: blank value on a non-trading day
  - 2019-04-19: blank value on a non-trading day
  - 2019-05-27: blank value on a non-trading day
  - 2019-07-04: blank value on a non-trading day
  - 2019-09-02: blank value on a non-trading day
  - 2019-11-28: blank value on a non-trading day
  - 2019-12-25: blank value on a non-trading day
  - 2020-01-01: blank value on a non-trading day
  - 2020-01-20: blank value on a non-trading day
  - 2020-02-17: blank value on a non-trading day
  - 2020-04-10: blank value on a non-trading day
  - 2020-05-25: blank value on a non-trading day
  - 2020-07-03: blank value on a non-trading day
  - 2020-09-07: blank value on a non-trading day
  - 2020-11-26: blank value on a non-trading day
  - 2020-12-25: blank value on a non-trading day
  - 2021-01-01: blank value on a non-trading day
  - 2021-01-18: blank value on a non-trading day
  - 2021-02-15: blank value on a non-trading day
  - 2021-05-31: blank value on a non-trading day
  - 2021-07-05: blank value on a non-trading day
  - 2021-09-06: blank value on a non-trading day
  - 2021-11-25: blank value on a non-trading day
  - 2021-12-24: blank value on a non-trading day
  - 2022-01-17: blank value on a non-trading day
  - 2022-02-21: blank value on a non-trading day
  - 2022-04-15: blank value on a non-trading day
  - 2022-05-30: blank value on a non-trading day
  - 2022-06-20: blank value on a non-trading day
  - 2022-07-04: blank value on a non-trading day
  - 2022-09-05: blank value on a non-trading day
  - 2022-11-24: blank value on a non-trading day
  - 2022-12-26: blank value on a non-trading day
  - 2023-01-02: blank value on a non-trading day
  - 2023-01-16: blank value on a non-trading day
  - 2023-02-20: blank value on a non-trading day
  - 2023-05-29: blank value on a non-trading day
  - 2023-06-19: blank value on a non-trading day
  - 2023-07-04: blank value on a non-trading day
  - 2023-09-04: blank value on a non-trading day
  - 2023-11-23: blank value on a non-trading day
  - 2023-12-25: blank value on a non-trading day
  - 2024-01-01: blank value on a non-trading day
  - 2024-01-15: blank value on a non-trading day
  - 2024-02-19: blank value on a non-trading day
  - 2024-03-29: blank value on a non-trading day
  - 2024-05-27: blank value on a non-trading day
  - 2024-06-19: blank value on a non-trading day
  - 2024-07-04: blank value on a non-trading day
  - 2024-09-02: blank value on a non-trading day
  - 2024-11-28: blank value on a non-trading day
  - 2024-12-25: blank value on a non-trading day
  - 2025-01-01: blank value on a non-trading day
  - 2025-01-20: blank value on a non-trading day
  - 2025-02-17: blank value on a non-trading day
  - 2025-04-18: blank value on a non-trading day
  - 2025-05-26: blank value on a non-trading day
  - 2025-06-19: blank value on a non-trading day
  - 2025-07-04: blank value on a non-trading day
  - 2025-09-01: blank value on a non-trading day
  - 2025-11-27: blank value on a non-trading day
  - 2025-12-25: blank value on a non-trading day
  - 2026-01-01: blank value on a non-trading day
  - 2026-01-19: blank value on a non-trading day
  - 2026-02-16: blank value on a non-trading day
  - 2026-05-25: blank value on a non-trading day
  - 2026-06-19: blank value on a non-trading day
  - 2026-07-03: blank value on a non-trading day
  - 2026-09-07: blank value on a non-trading day
  - 2026-11-26: blank value on a non-trading day

## Alignment to the trading calendar (decision D1)

Off-calendar values dropped; trading days without a value left as NaN (no forward- or back-fill). Every action is in `reports/alignment_log.csv`.

| Ticker | Off-calendar values dropped | NaN: before first observation | NaN: after last observation | NaN: no value on trading day | Usable days |
|---|---:|---:|---:|---:|---:|
| SPY | 0 | 0 | 0 | 0 | 2247 of 2247 |
| VOO | 0 | 0 | 0 | 0 | 2247 of 2247 |
| QQQ | 0 | 0 | 0 | 0 | 2247 of 2247 |
| IWM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| DIA | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MDY | 0 | 0 | 0 | 0 | 2247 of 2247 |
| IJR | 0 | 0 | 0 | 0 | 2247 of 2247 |
| IWD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| IWF | 0 | 0 | 0 | 0 | 2247 of 2247 |
| RSP | 0 | 0 | 0 | 0 | 2247 of 2247 |
| EFA | 0 | 0 | 0 | 0 | 2247 of 2247 |
| EEM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| EWJ | 0 | 0 | 0 | 0 | 2247 of 2247 |
| EWZ | 0 | 0 | 0 | 0 | 2247 of 2247 |
| FXI | 0 | 0 | 0 | 0 | 2247 of 2247 |
| EWG | 0 | 0 | 0 | 0 | 2247 of 2247 |
| EWU | 0 | 0 | 0 | 0 | 2247 of 2247 |
| INDA | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLB | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLC | 0 | 116 | 0 | 0 | 2131 of 2247 |
| XLE | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLF | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLI | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLK | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLP | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLRE | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLU | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLV | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XLY | 0 | 0 | 0 | 0 | 2247 of 2247 |
| SMH | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XBI | 0 | 0 | 0 | 0 | 2247 of 2247 |
| IBB | 0 | 0 | 0 | 0 | 2247 of 2247 |
| KRE | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XOP | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XRT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XHB | 0 | 0 | 0 | 0 | 2247 of 2247 |
| GDX | 0 | 0 | 0 | 0 | 2247 of 2247 |
| VNQ | 0 | 0 | 0 | 0 | 2247 of 2247 |
| OIH | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XME | 0 | 0 | 0 | 0 | 2247 of 2247 |
| IYT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| KIE | 0 | 0 | 0 | 0 | 2247 of 2247 |
| BND | 0 | 0 | 0 | 0 | 2247 of 2247 |
| TLT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| IEF | 0 | 0 | 0 | 0 | 2247 of 2247 |
| SHY | 0 | 0 | 0 | 0 | 2247 of 2247 |
| LQD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| HYG | 0 | 0 | 0 | 0 | 2247 of 2247 |
| TIP | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MUB | 0 | 0 | 0 | 0 | 2247 of 2247 |
| EMB | 0 | 0 | 0 | 0 | 2247 of 2247 |
| BNDX | 0 | 0 | 0 | 0 | 2247 of 2247 |
| GLD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| SLV | 0 | 0 | 0 | 0 | 2247 of 2247 |
| USO | 0 | 0 | 0 | 0 | 2247 of 2247 |
| DBC | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AAPL | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MSFT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| GOOGL | 0 | 0 | 0 | 0 | 2247 of 2247 |
| META | 0 | 0 | 0 | 0 | 2247 of 2247 |
| NVDA | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AVGO | 0 | 0 | 0 | 0 | 2247 of 2247 |
| ORCL | 0 | 0 | 0 | 0 | 2247 of 2247 |
| CSCO | 0 | 0 | 0 | 0 | 2247 of 2247 |
| INTC | 0 | 0 | 0 | 0 | 2247 of 2247 |
| ADBE | 0 | 0 | 0 | 0 | 2247 of 2247 |
| CRM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| TXN | 0 | 0 | 0 | 0 | 2247 of 2247 |
| QCOM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AMD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MU | 0 | 0 | 0 | 0 | 2247 of 2247 |
| NFLX | 0 | 0 | 0 | 0 | 2247 of 2247 |
| DIS | 0 | 0 | 0 | 0 | 2247 of 2247 |
| CMCSA | 0 | 0 | 0 | 0 | 2247 of 2247 |
| VZ | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AMZN | 0 | 0 | 0 | 0 | 2247 of 2247 |
| HD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MCD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| NKE | 0 | 0 | 0 | 0 | 2247 of 2247 |
| SBUX | 0 | 0 | 0 | 0 | 2247 of 2247 |
| LOW | 0 | 0 | 0 | 0 | 2247 of 2247 |
| TGT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| BKNG | 0 | 0 | 0 | 0 | 2247 of 2247 |
| TJX | 0 | 0 | 0 | 0 | 2247 of 2247 |
| GM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| PG | 0 | 0 | 0 | 0 | 2247 of 2247 |
| KO | 0 | 0 | 0 | 0 | 2247 of 2247 |
| PEP | 0 | 0 | 0 | 0 | 2247 of 2247 |
| WMT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| COST | 0 | 0 | 0 | 0 | 2247 of 2247 |
| PM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| CL | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MDLZ | 0 | 0 | 0 | 0 | 2247 of 2247 |
| JNJ | 0 | 0 | 0 | 0 | 2247 of 2247 |
| UNH | 0 | 0 | 0 | 0 | 2247 of 2247 |
| PFE | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MRK | 0 | 0 | 0 | 0 | 2247 of 2247 |
| ABT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| TMO | 0 | 0 | 0 | 0 | 2247 of 2247 |
| LLY | 0 | 0 | 0 | 0 | 2247 of 2247 |
| BMY | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AMGN | 0 | 0 | 0 | 0 | 2247 of 2247 |
| GILD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MDT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| CVS | 0 | 0 | 0 | 0 | 2247 of 2247 |
| JPM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| BAC | 0 | 0 | 0 | 0 | 2247 of 2247 |
| WFC | 0 | 0 | 0 | 0 | 2247 of 2247 |
| C | 0 | 0 | 0 | 0 | 2247 of 2247 |
| GS | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MS | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AXP | 0 | 0 | 0 | 0 | 2247 of 2247 |
| BLK | 0 | 0 | 0 | 0 | 2247 of 2247 |
| SCHW | 0 | 0 | 0 | 0 | 2247 of 2247 |
| USB | 0 | 0 | 0 | 0 | 2247 of 2247 |
| PNC | 0 | 0 | 0 | 0 | 2247 of 2247 |
| TRV | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XOM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| CVX | 0 | 0 | 0 | 0 | 2247 of 2247 |
| COP | 0 | 0 | 0 | 0 | 2247 of 2247 |
| SLB | 0 | 0 | 0 | 0 | 2247 of 2247 |
| EOG | 0 | 0 | 0 | 0 | 2247 of 2247 |
| OXY | 0 | 0 | 0 | 0 | 2247 of 2247 |
| PSX | 0 | 0 | 0 | 0 | 2247 of 2247 |
| VLO | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MPC | 0 | 0 | 0 | 0 | 2247 of 2247 |
| CAT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| DE | 0 | 0 | 0 | 0 | 2247 of 2247 |
| BA | 0 | 0 | 0 | 0 | 2247 of 2247 |
| HON | 0 | 0 | 0 | 0 | 2247 of 2247 |
| UNP | 0 | 0 | 0 | 0 | 2247 of 2247 |
| UPS | 0 | 0 | 0 | 0 | 2247 of 2247 |
| LMT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| FDX | 0 | 0 | 0 | 0 | 2247 of 2247 |
| APD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| SHW | 0 | 0 | 0 | 0 | 2247 of 2247 |
| NEM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| FCX | 0 | 0 | 0 | 0 | 2247 of 2247 |
| NEE | 0 | 0 | 0 | 0 | 2247 of 2247 |
| DUK | 0 | 0 | 0 | 0 | 2247 of 2247 |
| SO | 0 | 0 | 0 | 0 | 2247 of 2247 |
| D | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AEP | 0 | 0 | 0 | 0 | 2247 of 2247 |
| EXC | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AMT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| PLD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| SPG | 0 | 0 | 0 | 0 | 2247 of 2247 |
| O | 0 | 0 | 0 | 0 | 2247 of 2247 |
| VIX | 34 | 0 | 1 | 0 | 2246 of 2247 |
| US10Y | 4 | 0 | 1 | 17 | 2229 of 2247 |

