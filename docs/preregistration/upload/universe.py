"""The ticker universe: 148 tradable ETFs and stocks plus 2 environment series.

Selection rule (decision D7 in DECISIONS.md):
  * ETFs launched before 2016, liquid today, **one per exposure**: near-
    identical funds (GLD/IAU, BND/AGG, EEM/IEMG, HYG/JNK, MDY/IJH, ...) are
    left out because they are trivially cointegrated and would crowd pair
    selection. SPY/VOO is the one deliberate exception: a negative control
    (D4). XLC (2018) and XLRE (2015) are kept to complete the sector set.
  * Stocks listed well before 2016, large and liquid today, spread across
    all eleven sectors. Names with a ticker change or a large spin-off in
    2018-2026 (GE, MMM, RTX, T, DD, DOW, IBM, LIN) are left out, because
    their adjusted price histories are hard to verify. BK was dropped after
    the pull: Tiingo now maps that ticker to a TSX fund (replaced by TRV).
  * Chosen in 2026 with knowledge of which companies are large now:
    survivorship bias, stated in the README. Point-in-time index
    membership would fix this but isn't available.

Tradables come from Tiingo (adjusted close, split-adjusted volume). The two
environment variables come from FRED and are levels, not prices:
  * VIX   — CBOE Volatility Index close (FRED series VIXCLS)
  * US10Y — 10-year Treasury constant-maturity yield, percent (FRED DGS10)
"""

from __future__ import annotations

START_DATE = "2018-01-01"

ETF_GROUPS: dict[str, list[str]] = {
    "broad market ETF": ["SPY", "VOO", "QQQ", "IWM", "DIA", "MDY", "IJR",
                         "IWD", "IWF", "RSP"],
    "international ETF": ["EFA", "EEM", "EWJ", "EWZ", "FXI", "EWG", "EWU",
                          "INDA"],
    "sector ETF": ["XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE",
                   "XLU", "XLV", "XLY"],
    "industry ETF": ["SMH", "XBI", "IBB", "KRE", "XOP", "XRT", "XHB", "GDX",
                     "VNQ", "OIH", "XME", "IYT", "KIE"],
    "bond ETF": ["BND", "TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "MUB",
                 "EMB", "BNDX"],
    "commodity ETF": ["GLD", "SLV", "USO", "DBC"],
}

STOCK_GROUPS: dict[str, list[str]] = {
    "stock: tech": ["AAPL", "MSFT", "GOOGL", "META", "NVDA", "AVGO", "ORCL",
                    "CSCO", "INTC", "ADBE", "CRM", "TXN", "QCOM", "AMD",
                    "MU"],
    "stock: communication": ["NFLX", "DIS", "CMCSA", "VZ"],
    "stock: consumer disc.": ["AMZN", "HD", "MCD", "NKE", "SBUX", "LOW",
                              "TGT", "BKNG", "TJX", "GM"],
    "stock: consumer staples": ["PG", "KO", "PEP", "WMT", "COST", "PM", "CL",
                                "MDLZ"],
    "stock: health care": ["JNJ", "UNH", "PFE", "MRK", "ABT", "TMO", "LLY",
                           "BMY", "AMGN", "GILD", "MDT", "CVS"],
    "stock: financials": ["JPM", "BAC", "WFC", "C", "GS", "MS", "AXP", "BLK",
                          "SCHW", "USB", "PNC", "TRV"],
    "stock: energy": ["XOM", "CVX", "COP", "SLB", "EOG", "OXY", "PSX", "VLO",
                      "MPC"],
    "stock: industrials": ["CAT", "DE", "BA", "HON", "UNP", "UPS", "LMT",
                           "FDX"],
    "stock: materials": ["APD", "SHW", "NEM", "FCX"],
    "stock: utilities": ["NEE", "DUK", "SO", "D", "AEP", "EXC"],
    "stock: real estate": ["AMT", "PLD", "SPG", "O"],
}

# Tradables known to start after START_DATE (first trading day). Any other
# tradable must cover the whole calendar; the data tests enforce this.
LATE_START = {"XLC": "2018-06-19"}

# Environment variables: our name -> FRED series id.
FRED_SERIES = {"VIX": "VIXCLS", "US10Y": "DGS10"}
ENVIRONMENT = list(FRED_SERIES)

ETFS = [t for group in ETF_GROUPS.values() for t in group]
STOCKS = [t for group in STOCK_GROUPS.values() for t in group]
TRADABLE = ETFS + STOCKS
UNIVERSE = TRADABLE + ENVIRONMENT

# Negative controls (D4): pairs whose right answer is "don't trade".
NEGATIVE_CONTROLS = [("SPY", "VOO"), ("XLK", "AAPL"), ("XLK", "MSFT")]

_GROUP = {t: g for groups in (ETF_GROUPS, STOCK_GROUPS)
          for g, members in groups.items() for t in members}
_GROUP.update({t: "environment" for t in ENVIRONMENT})

assert len(set(UNIVERSE)) == len(UNIVERSE), "duplicate ticker in universe"


def group_of(ticker: str) -> str:
    return _GROUP.get(ticker, "other")


def is_environment(ticker: str) -> bool:
    return ticker in ENVIRONMENT


def source_of(ticker: str) -> str:
    return "fred" if is_environment(ticker) else "tiingo"
