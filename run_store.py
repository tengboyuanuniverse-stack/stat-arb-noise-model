"""Build the storage layer from the cached CSVs (no network).

    python run_store.py

Runs the same cleaning and alignment as run_cleaning.py, then rebuilds
data/market.db (SQLite) and data/parquet/*.parquet from scratch. All of it
is gitignored. See src/storage.py for the tables.
"""

from __future__ import annotations

from src.alignment import align
from src.cleaning import issues_frame
from src.pipeline import prepare
from src.storage import DB_PATH, PARQUET_DIR, parquet_available, write_store


def main() -> None:
    prep = prepare()
    close, volume, align_log = align(prep.results, prep.calendar)
    meta = write_store(
        raw=prep.raw,
        clean={r.ticker: r.data for r in prep.results},
        calendar=prep.calendar,
        cleaning_log=issues_frame(prep.results),
        alignment_log=align_log,
        close=close, volume=volume)

    width = max(len(k) for k in meta)
    for key, value in meta.items():
        print(f"{key:<{width}}  {value}")
    print(f"\n[done] {DB_PATH.relative_to(DB_PATH.parents[1])}"
          + (f" + {PARQUET_DIR.relative_to(PARQUET_DIR.parents[1])}/"
             "{close,volume}.parquet" if parquet_available() else
             " (Parquet skipped: pyarrow not installed)"))


if __name__ == "__main__":
    main()
