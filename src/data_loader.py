"""Download daily data from Tiingo (prices) and FRED (environment), with a
per-ticker CSV cache.

* Tradable tickers come from Tiingo: ``adjClose`` (split- and
  dividend-adjusted close) and ``adjVolume`` (split-adjusted volume).
  Tiingo needs a free API token. It is read from the ``TIINGO_API_KEY``
  environment variable, else the macOS Keychain (service ``tiingo-api``,
  the recommended place), else a gitignored ``.env`` file in the project
  root (``TIINGO_API_KEY=...``). The token is sent in a
  request header, never in a URL, and is never printed or saved.
* Environment variables (VIX, US10Y) come from FRED's public CSV download;
  no key needed. They have no volume.

The cache, ``data/<TICKER>.csv``, holds ``Date,Close,Volume,Source`` plus
the unadjusted fields Tiingo returns in the same response:
``RawClose,RawVolume,DivCash,SplitFactor``. The model uses the adjusted
``Close``. The raw fields are for auditing corporate actions and for
charging costs on actual traded prices. FRED rows leave them blank.

``load`` keeps the cache up to date without wasting requests:

* **Fresh cache** (already has the last completed NYSE session): no request.
* **Stale cache**: fetch only the last few weeks and compare the overlap
  with the cache. If the overlapping adjusted closes match, append the new
  rows. If they don't, a dividend or split has re-based the adjusted
  history since the last pull, so the full history is fetched again.
* **No cache**, or a Tiingo cache written before the raw fields were
  kept: fetch the full history.

Every Tiingo request goes through a shared request budget
(``src/rate_limit.py``) that stays under the free plan's 50/hour and
1,000/day, waiting rather than failing. Every action is appended to
``data/ingest_log.csv``. If a download fails, the cache is used and the
failure is reported. The cache holds data exactly as the source returned
it; a failed or empty download never overwrites it.
"""

from __future__ import annotations

import io
import os
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import requests

from src.rate_limit import RequestBudget
from src.trading_calendar import last_completed_session
from src.universe import FRED_SERIES, source_of

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
COLUMNS = ["Close", "Volume", "Source"]
RAW_COLUMNS = ["RawClose", "RawVolume", "DivCash", "SplitFactor"]
CACHE_COLUMNS = COLUMNS + RAW_COLUMNS
TIMEOUT = 30
USER_AGENT = "stat-arb-noise-model/0.1 (research script)"
INGEST_LOG = DATA_DIR / "ingest_log.csv"
OVERLAP_DAYS = 14          # calendar days re-fetched to check the overlap

BUDGET = RequestBudget(DATA_DIR / ".tiingo_requests.json")


class RateLimited(RuntimeError):
    """Tiingo answered 429 even though the local budget allowed a request."""


class SourceError(RuntimeError):
    pass


def cache_path(ticker: str) -> Path:
    return DATA_DIR / f"{ticker.upper()}.csv"


# --- Tiingo -----------------------------------------------------------------

KEYCHAIN_SERVICE = "tiingo-api"


def _keychain_key() -> str:
    """Token from the macOS login Keychain (service ``tiingo-api``), if any."""
    try:
        out = subprocess.run(
            ["security", "find-generic-password", "-s", KEYCHAIN_SERVICE,
             "-w"], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return ""
    return out.stdout.strip() if out.returncode == 0 else ""


def tiingo_key() -> str:
    """Tiingo token, looked up in order: the TIINGO_API_KEY environment
    variable, the macOS Keychain, then a gitignored .env file."""
    key = os.environ.get("TIINGO_API_KEY", "").strip() or _keychain_key()
    env_file = ROOT / ".env"
    if not key and env_file.exists():
        for line in env_file.read_text().splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "TIINGO_API_KEY":
                key = value.strip().strip('"').strip("'")
    if not key:
        raise SourceError(
            "no Tiingo API key: store it in the macOS Keychain "
            f"(service '{KEYCHAIN_SERVICE}'), set TIINGO_API_KEY, or add it "
            "to .env in the project root")
    return key


def download_tiingo(ticker: str, start: str, end: str | None = None
                    ) -> pd.DataFrame:
    params = {"startDate": start, "format": "json"}
    if end:
        params["endDate"] = end
    BUDGET.acquire()
    resp = requests.get(
        f"https://api.tiingo.com/tiingo/daily/{ticker.lower()}/prices",
        params=params, timeout=TIMEOUT,
        headers={"Authorization": f"Token {tiingo_key()}",
                 "Content-Type": "application/json",
                 "User-Agent": USER_AGENT})
    if resp.status_code == 429:
        BUDGET.penalize()
        raise RateLimited("Tiingo HTTP 429 (rate limit)")
    if resp.status_code != 200:
        # Tiingo's error bodies are short messages; never include the key.
        raise SourceError(f"Tiingo HTTP {resp.status_code}: "
                          f"{resp.text[:200].strip()}")
    rows = resp.json()
    if not rows:
        return pd.DataFrame(columns=CACHE_COLUMNS)
    df = pd.DataFrame(rows)
    out = pd.DataFrame({
        "Close": df["adjClose"].astype(float),
        "Volume": df["adjVolume"].astype(float),
        "Source": "tiingo",
        "RawClose": df["close"].astype(float),
        "RawVolume": df["volume"].astype(float),
        "DivCash": df["divCash"].astype(float),
        "SplitFactor": df["splitFactor"].astype(float),
    })
    out.index = pd.to_datetime(df["date"]).dt.tz_localize(None).dt.normalize()
    out.index.name = "Date"
    return out


# --- FRED -------------------------------------------------------------------

def download_fred(ticker: str, start: str, end: str | None = None
                  ) -> pd.DataFrame:
    series = FRED_SERIES[ticker]
    params = {"id": series, "cosd": start}
    if end:
        params["coed"] = end
    # FRED drops connections that send a custom User-Agent, so this request
    # uses the requests library's default one.
    resp = requests.get("https://fred.stlouisfed.org/graph/fredgraph.csv",
                        params=params, timeout=TIMEOUT)
    if resp.status_code != 200:
        raise SourceError(f"FRED HTTP {resp.status_code}")
    raw = pd.read_csv(io.StringIO(resp.text))
    date_col = raw.columns[0]           # "observation_date" (or "DATE")
    # FRED lists every weekday and leaves holidays blank (or "."). Keep
    # those rows as NaN: the cleaning step decides what to do with them.
    out = pd.DataFrame({
        "Close": pd.to_numeric(raw[series], errors="coerce"),
        "Volume": float("nan"),
        "Source": f"fred:{series}",
    })
    for col in RAW_COLUMNS:
        out[col] = float("nan")
    out.index = pd.to_datetime(raw[date_col])
    out.index.name = "Date"
    return out


# --- Cache and dispatch -----------------------------------------------------

def read_cache(ticker: str) -> pd.DataFrame:
    df = pd.read_csv(cache_path(ticker), parse_dates=["Date"],
                     index_col="Date")
    if "Source" not in df.columns:
        df["Source"] = "unknown"
    for col in RAW_COLUMNS:               # caches from before they were kept
        if col not in df.columns:
            df[col] = float("nan")
    return df[CACHE_COLUMNS]


def save_cache(ticker: str, df: pd.DataFrame) -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = cache_path(ticker)
    df[CACHE_COLUMNS].to_csv(path, index_label="Date")
    return path


@dataclass
class LoadResult:
    ticker: str
    data: pd.DataFrame
    source: str                 # where this run's data came from
    note: str = ""


def download(ticker: str, start: str, end: str | None = None,
             retries: int = 3, pause: float = 2.0) -> pd.DataFrame:
    fetch = download_fred if source_of(ticker) == "fred" else download_tiingo
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            return fetch(ticker, start, end)
        except RateLimited as exc:
            # The budget now counts the hour as used; the next acquire()
            # waits (or raises BudgetExhausted when not waiting).
            last_error = exc
            continue
        except (requests.RequestException, SourceError) as exc:
            last_error = exc
            # A missing key or a 4xx won't fix itself: don't retry.
            msg = str(exc)
            if isinstance(exc, SourceError) and (
                    "no Tiingo API key" in msg
                    or (" HTTP 4" in msg and "429" not in msg)):
                break
            if attempt < retries:
                time.sleep(pause * attempt)
    raise SourceError(str(last_error))


def _log(ticker: str, action: str, rows: int, note: str = "") -> None:
    INGEST_LOG.parent.mkdir(parents=True, exist_ok=True)
    new = not INGEST_LOG.exists()
    line = pd.DataFrame([{
        "time_utc": pd.Timestamp.now(tz="UTC").isoformat(timespec="seconds"),
        "ticker": ticker, "action": action, "rows": rows, "note": note}])
    line.to_csv(INGEST_LOG, mode="a", header=new, index=False)


def _overlap_matches(old: pd.DataFrame, new: pd.DataFrame) -> bool:
    both = old.index.intersection(new.index)
    if len(both) == 0:
        return False
    a, b = old.loc[both, "Close"], new.loc[both, "Close"]
    return bool(np.allclose(a, b, rtol=1e-6, atol=0, equal_nan=True))


def load(ticker: str, start: str, end: str | None = None,
         offline: bool = False) -> LoadResult:
    """Bring data/<TICKER>.csv up to date (see the module docstring)."""
    path = cache_path(ticker)
    cached = read_cache(ticker) if path.exists() else None
    if offline:
        if cached is None:
            raise RuntimeError(f"{ticker}: offline mode; no cache at "
                               f"data/{path.name}")
        return LoadResult(ticker, cached, "cache", note="offline mode")

    target = last_completed_session()
    is_tiingo = source_of(ticker) == "tiingo"
    # A Tiingo cache without the raw fields is refetched once in full.
    upgrade = (is_tiingo and cached is not None
               and cached["RawClose"].isna().all())
    try:
        if upgrade:
            note = "cache upgrade: adding raw close, dividends, splits"
        elif cached is not None and cached.index.max() >= target:
            return LoadResult(ticker, cached, "cache",
                              note=f"fresh to {target:%Y-%m-%d}")

        elif cached is not None and is_tiingo and end is None:
            since = cached.index.max() - pd.Timedelta(days=OVERLAP_DAYS)
            recent = download(ticker, f"{since:%Y-%m-%d}")
            if _overlap_matches(cached, recent):
                added = recent.loc[recent.index > cached.index.max()]
                df = pd.concat([cached, added])
                save_cache(ticker, df)
                _log(ticker, "appended", len(added))
                return LoadResult(ticker, df, "tiingo",
                                  note=f"+{len(added)} rows")
            note = "adjusted history changed (dividend or split); refetched"
        else:
            note = "full history" if cached is None else "refreshed"

        df = download(ticker, start, end)
        if df.empty:
            raise SourceError(f"{source_of(ticker)} returned no rows")
        save_cache(ticker, df)
        _log(ticker, "full fetch", len(df), note)
        return LoadResult(ticker, df, source_of(ticker), note=note)
    except SourceError as exc:
        reason = f"{source_of(ticker)} failed ({exc})"

    _log(ticker, "failed", 0, reason)
    if cached is not None:
        src = ",".join(sorted(cached["Source"].astype(str).unique()))
        return LoadResult(ticker, cached, "cache",
                          note=f"{reason}; used cached {path.name} "
                               f"(source: {src})")
    raise RuntimeError(f"{ticker}: {reason}; no cache at data/{path.name}")
