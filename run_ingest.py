"""Session 1 — ingestion: daily adjusted close + volume (Tiingo) and
environment variables (FRED) for the universe.

Usage:
    python run_ingest.py               # source first, cached CSV as fallback
    python run_ingest.py --offline     # cached CSVs only, no network
"""

from __future__ import annotations

import argparse
import time

from src.data_loader import BUDGET, cache_path, load
from src.rate_limit import BudgetExhausted
from src.universe import START_DATE, UNIVERSE, group_of


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", default=START_DATE)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--only", nargs="+", metavar="TICKER",
                        help="load just these tickers")
    parser.add_argument("--pause", type=float, default=0.5,
                        help="seconds between requests")
    parser.add_argument("--no-wait", action="store_true",
                        help="stop when the hourly Tiingo budget is used "
                             "up instead of waiting (rerun later to resume)")
    args = parser.parse_args()

    tickers = [t.upper() for t in args.only] if args.only else UNIVERSE
    print(f"Loading {len(tickers)} of {len(UNIVERSE)} tickers, "
          f"from {args.start}\n")
    BUDGET.wait = not args.no_wait
    hour, day = BUDGET.used()
    print(f"Tiingo requests already used: {hour} this hour, {day} today "
          f"(budget {BUDGET.per_hour}/hour, {BUDGET.per_day}/day)\n")
    print(f"{'Ticker':<7} {'Group':<13} {'Source':<7} {'Rows':>5}  "
          f"{'First':<10}  {'Last':<10}  File")
    failed, not_reached = [], []
    for i, ticker in enumerate(tickers):
        try:
            res = load(ticker, args.start, offline=args.offline)
        except BudgetExhausted as exc:
            not_reached = tickers[i:]
            print(f"\nStopped: {exc}. Not reached ({len(not_reached)}): "
                  f"{', '.join(not_reached)}. Rerun to resume; fresh "
                  "tickers are skipped.")
            break
        except RuntimeError as exc:
            print(f"{ticker:<7} {group_of(ticker):<13} FAILED  {exc}")
            failed.append(ticker)
            continue
        df = res.data
        print(f"{ticker:<7} {group_of(ticker):<13} {res.source:<7} "
              f"{len(df):>5}  {df.index.min():%Y-%m-%d}  "
              f"{df.index.max():%Y-%m-%d}  data/{cache_path(ticker).name}"
              + (f"  ({res.note})" if res.note else ""))
        if not args.offline and res.source != "cache":
            time.sleep(args.pause)

    hour, day = BUDGET.used()
    print(f"\nTiingo requests used: {hour} this hour, {day} today")
    if failed:
        print(f"{len(failed)} ticker(s) failed: {', '.join(failed)}")
        raise SystemExit(1)
    if not_reached:
        raise SystemExit(2)
    print("\nAll tickers loaded.")


if __name__ == "__main__":
    main()
