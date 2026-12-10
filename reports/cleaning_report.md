# Cleaning report

Universe: 25 tickers (23 tradable + 2 environment). Consensus trading calendar: 2247 days, 2018-01-02 to 2026-12-09 (a day counts if at least half of the tradable tickers have a row for it).

Rules: missing days are left as gaps (never filled); duplicate rows are dropped keeping the first; NaN or non-positive closes on trading days are set to NaN with the row kept; blank rows on non-trading days (FRED holidays) are dropped; one-day moves over 25% are flagged and kept. Every action is listed below.

## Summary

| Ticker | Group | Source | Rows pulled | First | Last | Missing trading day | Duplicate date | Missing price | Non-positive price | Jump > 25% | Off-calendar date | Empty non-trading-day row |
|---|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| SPY | broad market | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VOO | broad market | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| QQQ | broad market | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IWM | broad market | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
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
| BND | bonds/gold | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TLT | bonds/gold | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GLD | bonds/gold | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AAPL | stock | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MSFT | stock | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMZN | stock | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| JPM | stock | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| XOM | stock | tiingo | 2247 | 2018-01-02 | 2026-12-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VIX | environment | fred:VIXCLS | 2331 | 2018-01-02 | 2026-12-08 | 0 | 0 | 0 | 0 | 36 | 34 | 51 |
| US10Y | environment | fred:DGS10 | 2331 | 2018-01-02 | 2026-12-08 | 0 | 0 | 17 | 0 | 3 | 4 | 81 |

## Per ticker

### SPY (broad market)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### VOO (broad market)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### QQQ (broad market)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### IWM (broad market)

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

### BND (bonds/gold)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### TLT (bonds/gold)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### GLD (bonds/gold)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### AAPL (stock)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### MSFT (stock)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### AMZN (stock)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### JPM (stock)

- Rows pulled: 2247 from tiingo; date range 2018-01-02 to 2026-12-09
- Issues: none

### XOM (stock)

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
  - 2022-05-30: row on a non-consensus day, Close=26.5400
  - 2022-06-20: row on a non-consensus day, Close=31.0300
  - 2022-07-04: row on a non-consensus day, Close=27.5300
  - 2022-09-05: row on a non-consensus day, Close=25.9900
  - 2022-11-24: row on a non-consensus day, Close=20.4200
  - 2023-01-16: row on a non-consensus day, Close=19.4900
  - 2023-02-20: row on a non-consensus day, Close=21.2300
  - 2023-05-29: row on a non-consensus day, Close=17.4600
  - 2023-06-19: row on a non-consensus day, Close=14.1900
  - 2023-07-04: row on a non-consensus day, Close=13.7000
  - 2023-09-04: row on a non-consensus day, Close=13.8200
  - 2023-11-23: row on a non-consensus day, Close=12.8000
  - 2024-01-15: row on a non-consensus day, Close=13.2500
  - 2024-02-19: row on a non-consensus day, Close=14.7100
  - 2024-05-27: row on a non-consensus day, Close=12.3600
  - 2024-06-19: row on a non-consensus day, Close=12.4800
  - 2024-07-04: row on a non-consensus day, Close=12.2600
  - 2024-09-02: row on a non-consensus day, Close=15.5500
  - 2024-11-28: row on a non-consensus day, Close=13.9000
  - 2025-01-09: row on a non-consensus day, Close=18.0700
  - 2025-01-20: row on a non-consensus day, Close=15.8100
  - 2025-02-17: row on a non-consensus day, Close=15.3700
  - 2025-05-26: row on a non-consensus day, Close=20.5700
  - 2025-06-19: row on a non-consensus day, Close=22.1700
  - 2025-07-04: row on a non-consensus day, Close=17.4800
  - 2025-09-01: row on a non-consensus day, Close=16.1200
  - 2025-11-27: row on a non-consensus day, Close=17.2100
  - 2026-01-19: row on a non-consensus day, Close=18.8400
  - 2026-02-16: row on a non-consensus day, Close=21.2000
  - 2026-05-25: row on a non-consensus day, Close=16.5900
  - 2026-06-19: row on a non-consensus day, Close=16.7800
  - 2026-07-03: row on a non-consensus day, Close=15.8100
  - 2026-09-07: row on a non-consensus day, Close=15.3000
  - 2026-11-26: row on a non-consensus day, Close=26.8000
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
  - 2021-04-02: row on a non-consensus day, Close=1.7200
  - 2023-04-07: row on a non-consensus day, Close=3.3900
  - 2025-01-09: row on a non-consensus day, Close=4.6800
  - 2026-04-03: row on a non-consensus day, Close=4.3500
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
| BND | 0 | 0 | 0 | 0 | 2247 of 2247 |
| TLT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| GLD | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AAPL | 0 | 0 | 0 | 0 | 2247 of 2247 |
| MSFT | 0 | 0 | 0 | 0 | 2247 of 2247 |
| AMZN | 0 | 0 | 0 | 0 | 2247 of 2247 |
| JPM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| XOM | 0 | 0 | 0 | 0 | 2247 of 2247 |
| VIX | 34 | 0 | 1 | 0 | 2246 of 2247 |
| US10Y | 4 | 0 | 1 | 17 | 2229 of 2247 |

