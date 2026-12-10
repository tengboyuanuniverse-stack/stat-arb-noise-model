"""The ticker universe: liquid ETFs and stocks, plus environment variables.

Tradable instruments are grouped so later sessions can pick pairs within a
group (e.g. a sector ETF and a large holding). They come from Tiingo
(daily adjusted close and volume).

The two environment variables are not traded and are levels, not prices.
They come from FRED (Federal Reserve Economic Data):
  * VIX   — CBOE Volatility Index close (FRED series VIXCLS)
  * US10Y — 10-year Treasury constant-maturity yield, percent (FRED DGS10)
"""

from __future__ import annotations

START_DATE = "2018-01-01"

BROAD_MARKET = ["SPY", "VOO", "QQQ", "IWM"]

SECTOR_ETFS = [
    "XLB",   # materials
    "XLC",   # communication services (launched June 2018)
    "XLE",   # energy
    "XLF",   # financials
    "XLI",   # industrials
    "XLK",   # technology
    "XLP",   # consumer staples
    "XLRE",  # real estate
    "XLU",   # utilities
    "XLV",   # health care
    "XLY",   # consumer discretionary
]

BONDS_AND_GOLD = ["BND", "TLT", "GLD"]

# Large, liquid single stocks, each a top holding of a sector ETF above.
STOCKS = ["AAPL", "MSFT", "AMZN", "JPM", "XOM"]

# Environment variables: our name -> FRED series id.
FRED_SERIES = {"VIX": "VIXCLS", "US10Y": "DGS10"}
ENVIRONMENT = list(FRED_SERIES)

TRADABLE = BROAD_MARKET + SECTOR_ETFS + BONDS_AND_GOLD + STOCKS
UNIVERSE = TRADABLE + ENVIRONMENT


def group_of(ticker: str) -> str:
    for name, members in [("broad market", BROAD_MARKET),
                          ("sector ETF", SECTOR_ETFS),
                          ("bonds/gold", BONDS_AND_GOLD),
                          ("stock", STOCKS),
                          ("environment", ENVIRONMENT)]:
        if ticker in members:
            return name
    return "other"


def is_environment(ticker: str) -> bool:
    return ticker in ENVIRONMENT


def source_of(ticker: str) -> str:
    return "fred" if is_environment(ticker) else "tiingo"
