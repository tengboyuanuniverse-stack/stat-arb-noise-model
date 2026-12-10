"""Storage layer: one SQLite database, plus Parquet copies of the aligned panel.

Everything lives under data/ and is gitignored: the code is versioned, the
data is rebuilt from it (run_ingest.py, then run_store.py).

SQLite — data/market.db
    prices_raw      ticker, date, close, volume, source, raw_close,
                    raw_volume, div_cash, split_factor
                    Exactly what the sources returned (the cached CSVs).
                    close/volume are adjusted; the raw_* fields and the
                    corporate-action fields are Tiingo's unadjusted data
                    (NULL for FRED series).
    prices_clean    same columns, after the cleaning checks. PRIMARY KEY (ticker, date),
                    so a duplicate date can't be stored.
    calendar        date: the NYSE trading calendar (D6).
    inputs          ticker, file, sha256, rows, last_date: the cached CSV
                    each table was built from.
    cleaning_log    every cleaning issue and the action taken.
    alignment_log   every alignment action (decision D1).
    meta            key/value: build ID, code commit, build time, row counts.
                    build_id is a hash of every input file's hash plus the
                    code commit. Results record it (D8), so each one can be
                    traced to exact inputs.

Parquet — data/parquet/ (only if pyarrow is installed)
    close.parquet, volume.parquet
                    Wide frames aligned to the calendar (D1): one column per
                    ticker, NaN where there is no value. Fast to load for
                    modelling.
"""

from __future__ import annotations

import hashlib
import sqlite3
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DB_PATH = DATA_DIR / "market.db"
PARQUET_DIR = DATA_DIR / "parquet"

SCHEMA = """
DROP TABLE IF EXISTS prices_raw;
DROP TABLE IF EXISTS prices_clean;
DROP TABLE IF EXISTS calendar;
DROP TABLE IF EXISTS cleaning_log;
DROP TABLE IF EXISTS alignment_log;
DROP TABLE IF EXISTS meta;
DROP TABLE IF EXISTS inputs;

CREATE TABLE prices_raw (
    ticker TEXT NOT NULL, date TEXT NOT NULL,
    close REAL, volume REAL, source TEXT NOT NULL,
    raw_close REAL, raw_volume REAL, div_cash REAL, split_factor REAL
);
CREATE TABLE prices_clean (
    ticker TEXT NOT NULL, date TEXT NOT NULL,
    close REAL, volume REAL, source TEXT NOT NULL,
    raw_close REAL, raw_volume REAL, div_cash REAL, split_factor REAL,
    PRIMARY KEY (ticker, date)
);
CREATE TABLE inputs (
    ticker TEXT PRIMARY KEY, file TEXT, sha256 TEXT, rows INTEGER,
    last_date TEXT
);
CREATE TABLE calendar (date TEXT PRIMARY KEY);
CREATE TABLE cleaning_log (
    ticker TEXT, check_name TEXT, date TEXT, detail TEXT, action TEXT
);
CREATE TABLE alignment_log (
    ticker TEXT, date TEXT, event TEXT, value REAL, action TEXT
);
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
CREATE INDEX idx_raw_ticker_date ON prices_raw (ticker, date);
"""


def parquet_available() -> bool:
    try:
        import pyarrow  # noqa: F401
    except ImportError:
        return False
    return True


_SQL_NAMES = {"Date": "date", "Close": "close", "Volume": "volume",
              "Source": "source", "RawClose": "raw_close",
              "RawVolume": "raw_volume", "DivCash": "div_cash",
              "SplitFactor": "split_factor"}
PRICE_COLUMNS = ["ticker", *_SQL_NAMES.values()]


def _long(frames: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """{ticker: Date-indexed cache frame} -> long rows for SQL."""
    parts = []
    for ticker, df in frames.items():
        part = df.reset_index().rename(columns=_SQL_NAMES)
        part.insert(0, "ticker", ticker)
        part["date"] = part["date"].dt.strftime("%Y-%m-%d")
        for col in PRICE_COLUMNS:          # older caches lack raw fields
            if col not in part.columns:
                part[col] = float("nan")
        parts.append(part[PRICE_COLUMNS])
    return pd.concat(parts, ignore_index=True)


def code_commit() -> str:
    """Short git commit of the code, with "-dirty" if files are modified."""
    root = DATA_DIR.parent
    try:
        head = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                              cwd=root, capture_output=True, text=True,
                              check=True).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain",
                                "--untracked-files=no"],
                               cwd=root, capture_output=True, text=True,
                               check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"
    return head + ("-dirty" if dirty else "")


def input_manifest(tickers: list[str]) -> pd.DataFrame:
    """SHA-256 of each cached CSV the store is built from."""
    rows = []
    for t in tickers:
        path = DATA_DIR / f"{t}.csv"
        data = path.read_bytes()
        lines = data.decode().strip().splitlines()
        rows.append({"ticker": t, "file": path.name,
                     "sha256": hashlib.sha256(data).hexdigest(),
                     "rows": len(lines) - 1,
                     "last_date": lines[-1].split(",")[0]})
    return pd.DataFrame(rows)


def make_build_id(manifest: pd.DataFrame, commit: str) -> str:
    h = hashlib.sha256()
    for t, digest in sorted(zip(manifest["ticker"], manifest["sha256"])):
        h.update(f"{t}:{digest}\n".encode())
    h.update(f"code:{commit}".encode())
    return h.hexdigest()[:12]


def write_store(raw: dict[str, pd.DataFrame],
                clean: dict[str, pd.DataFrame],
                calendar: pd.DatetimeIndex,
                cleaning_log: pd.DataFrame,
                alignment_log: pd.DataFrame,
                close: pd.DataFrame, volume: pd.DataFrame,
                db_path: Path = DB_PATH,
                parquet_dir: Path = PARQUET_DIR) -> dict[str, str]:
    """Rebuild the database (and Parquet files) from scratch.

    Returns the ``meta`` entries that were written.
    """
    db_path.parent.mkdir(parents=True, exist_ok=True)
    raw_rows, clean_rows = _long(raw), _long(clean)
    manifest = input_manifest(list(raw))
    commit = code_commit()
    with sqlite3.connect(db_path) as con:
        con.executescript(SCHEMA)
        raw_rows.to_sql("prices_raw", con, if_exists="append", index=False)
        # Appending into the PRIMARY KEY table makes SQLite itself reject
        # any duplicate (ticker, date) instead of storing it.
        clean_rows.to_sql("prices_clean", con, if_exists="append",
                          index=False)
        pd.DataFrame({"date": calendar.strftime("%Y-%m-%d")}).to_sql(
            "calendar", con, if_exists="append", index=False)
        log = cleaning_log.rename(columns={"check": "check_name"}).copy()
        log["date"] = log["date"].astype(str)
        log.to_sql("cleaning_log", con, if_exists="append", index=False)
        alog = alignment_log.copy()
        alog["date"] = alog["date"].astype(str)
        alog.to_sql("alignment_log", con, if_exists="append", index=False)

        manifest.to_sql("inputs", con, if_exists="append", index=False)
        meta = {
            "build_id": make_build_id(manifest, commit),
            "code_commit": commit,
            "built_at_utc": datetime.now(timezone.utc).isoformat(
                timespec="seconds"),
            "tickers": str(len(raw)),
            "calendar_days": str(len(calendar)),
            "calendar_first": f"{calendar[0]:%Y-%m-%d}",
            "calendar_last": f"{calendar[-1]:%Y-%m-%d}",
            "prices_raw_rows": str(len(raw_rows)),
            "prices_clean_rows": str(len(clean_rows)),
            "cleaning_log_rows": str(len(log)),
            "alignment_log_rows": str(len(alog)),
            "parquet": "yes" if parquet_available() else "no (pyarrow missing)",
        }
        pd.DataFrame(list(meta.items()), columns=["key", "value"]).to_sql(
            "meta", con, if_exists="append", index=False)

    if parquet_available():
        parquet_dir.mkdir(parents=True, exist_ok=True)
        close.to_parquet(parquet_dir / "close.parquet")
        volume.to_parquet(parquet_dir / "volume.parquet")
    return meta


# --- Reading back ----------------------------------------------------------

def connect(db_path: Path = DB_PATH) -> sqlite3.Connection:
    if not db_path.exists():
        raise FileNotFoundError(
            f"{db_path} not found: run run_ingest.py then run_store.py")
    return sqlite3.connect(db_path)


def read_table(name: str, db_path: Path = DB_PATH) -> pd.DataFrame:
    with connect(db_path) as con:
        return pd.read_sql(f"SELECT * FROM {name}", con)  # noqa: S608 - fixed names


def read_close(parquet_dir: Path = PARQUET_DIR,
               db_path: Path = DB_PATH) -> pd.DataFrame:
    """Aligned close panel: from Parquet if present, else from SQLite."""
    path = parquet_dir / "close.parquet"
    if path.exists() and parquet_available():
        return pd.read_parquet(path)
    with connect(db_path) as con:
        cal = pd.read_sql("SELECT date FROM calendar ORDER BY date", con)
        rows = pd.read_sql("SELECT ticker, date, close FROM prices_clean",
                           con)
    wide = rows.pivot(index="date", columns="ticker", values="close")
    wide = wide.reindex(cal["date"])
    wide.index = pd.to_datetime(wide.index)
    wide.index.name = "Date"
    return wide


def build_id(db_path: Path = DB_PATH) -> str:
    """The build ID of the current store; record it with every result."""
    with connect(db_path) as con:
        row = con.execute(
            "SELECT value FROM meta WHERE key = 'build_id'").fetchone()
    return row[0] if row else "unknown"
