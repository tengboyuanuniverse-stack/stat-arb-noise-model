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

``load`` tries the source first and caches the result to
``data/<TICKER>.csv`` (``Date,Close,Volume,Source``). If the source fails it
falls back to that cache, and ``offline=True`` skips the network entirely.
The cache holds the data as the source returned it: no cleaning happens
here, so the cleaning checks see the raw data. A failed or empty download
never overwrites an existing cache file.
"""

from __future__ import annotations

import io
import os
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

import pandas as pd
import requests

from src.universe import FRED_SERIES, source_of

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
COLUMNS = ["Close", "Volume", "Source"]
TIMEOUT = 30
USER_AGENT = "stat-arb-noise-model/0.1 (research script)"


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
    resp = requests.get(
        f"https://api.tiingo.com/tiingo/daily/{ticker.lower()}/prices",
        params=params, timeout=TIMEOUT,
        headers={"Authorization": f"Token {tiingo_key()}",
                 "Content-Type": "application/json",
                 "User-Agent": USER_AGENT})
    if resp.status_code != 200:
        # Tiingo's error bodies are short messages; never include the key.
        raise SourceError(f"Tiingo HTTP {resp.status_code}: "
                          f"{resp.text[:200].strip()}")
    rows = resp.json()
    if not rows:
        return pd.DataFrame(columns=COLUMNS)
    df = pd.DataFrame(rows)
    out = pd.DataFrame({
        "Close": df["adjClose"].astype(float),
        "Volume": df["adjVolume"].astype(float),
        "Source": "tiingo",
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
    out.index = pd.to_datetime(raw[date_col])
    out.index.name = "Date"
    return out


# --- Cache and dispatch -----------------------------------------------------

def read_cache(ticker: str) -> pd.DataFrame:
    df = pd.read_csv(cache_path(ticker), parse_dates=["Date"],
                     index_col="Date")
    if "Source" not in df.columns:
        df["Source"] = "unknown"
    return df[COLUMNS]


def save_cache(ticker: str, df: pd.DataFrame) -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = cache_path(ticker)
    df[COLUMNS].to_csv(path, index_label="Date")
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


def load(ticker: str, start: str, end: str | None = None,
         offline: bool = False) -> LoadResult:
    """Source first (refreshing the cache), else the cached CSV."""
    path = cache_path(ticker)
    if offline:
        reason = "offline mode"
    else:
        try:
            df = download(ticker, start, end)
            if not df.empty:
                save_cache(ticker, df)
                return LoadResult(ticker, df, source_of(ticker))
            reason = f"{source_of(ticker)} returned no rows"
        except SourceError as exc:
            reason = f"{source_of(ticker)} failed ({exc})"

    if path.exists():
        cached = read_cache(ticker)
        src = ",".join(sorted(cached["Source"].astype(str).unique()))
        return LoadResult(ticker, cached, "cache",
                          note=f"{reason}; used cached {path.name} "
                               f"(source: {src})")
    raise RuntimeError(f"{ticker}: {reason}; no cache at data/{path.name}")
