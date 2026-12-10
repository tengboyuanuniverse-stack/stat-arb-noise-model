"""Session 2 — cleaning report for every ticker, from the cached CSVs.

Reads data/<TICKER>.csv only (run run_ingest.py first), so it works
offline. Prints the report and writes:
    reports/cleaning_report.md   the same report as text
    reports/cleaning_log.csv     one row per issue: ticker, check, date,
                                 detail, action

Usage:
    python run_cleaning.py
"""

from __future__ import annotations

from pathlib import Path

from src.alignment import align
from src.cleaning import CHECK_ORDER, JUMP_THRESHOLD, issues_frame
from src.pipeline import prepare
from src.universe import TRADABLE, UNIVERSE, group_of, is_environment

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"


def main() -> None:
    prep = prepare()
    raw, calendar, results = prep.raw, prep.calendar, prep.results

    lines = [
        "# Cleaning report",
        "",
        f"Universe: {len(UNIVERSE)} tickers ({len(TRADABLE)} tradable + "
        f"{len(UNIVERSE) - len(TRADABLE)} environment). Trading calendar: NYSE "
        f"sessions, {len(calendar)} days, {calendar[0]:%Y-%m-%d} to "
        f"{calendar[-1]:%Y-%m-%d} (decision D6). Cross-check against the "
        "data's own consensus (a day at least half the tradables traded): "
        + ("no disagreements." if not len(prep.consensus_only)
           and not len(prep.exchange_only) else
           f"data-only days {[f'{d:%Y-%m-%d}' for d in prep.consensus_only]}, "
           f"NYSE-only days {[f'{d:%Y-%m-%d}' for d in prep.exchange_only]}."),
        "",
        "Rules: missing days are left as gaps (never filled); duplicate rows "
        "are dropped keeping the first; NaN or non-positive closes on trading "
        "days are set to NaN with the row kept; blank rows on non-trading "
        "days (FRED holidays) are dropped; one-day moves over "
        f"{JUMP_THRESHOLD:.0%} are flagged and kept. Every action is listed "
        "below.",
        "",
        "## Summary",
        "",
        "| Ticker | Group | Source | Rows pulled | First | Last | "
        + " | ".join(c.capitalize() for c in CHECK_ORDER) + " |",
        "|---|---|---|---:|---|---|" + "---:|" * len(CHECK_ORDER),
    ]
    for r in results:
        lines.append(
            f"| {r.ticker} | {group_of(r.ticker)} | "
            f"{','.join(sorted(raw[r.ticker]['Source'].astype(str).unique()))} | "
            f"{r.raw_rows} | "
            f"{r.first:%Y-%m-%d} | {r.last:%Y-%m-%d} | "
            + " | ".join(str(r.count(c)) for c in CHECK_ORDER) + " |")

    lines += ["", "## Per ticker", ""]
    for r in results:
        lines.append(f"### {r.ticker} ({group_of(r.ticker)})")
        lines.append("")
        src = ", ".join(sorted(raw[r.ticker]["Source"].astype(str).unique()))
        lines.append(f"- Rows pulled: {r.raw_rows} from {src}; date range "
                     f"{r.first:%Y-%m-%d} to {r.last:%Y-%m-%d}")
        if is_environment(r.ticker):
            lines.append("- Environment variable (a level, not a price; "
                         "no volume). Moves over 25% are common for this "
                         "kind of series and are flagged, not treated as "
                         "errors.")
        for note in r.notes:
            lines.append(f"- Note: {note}")
        if not r.issues:
            lines.append("- Issues: none")
        for check in CHECK_ORDER:
            found = [i for i in r.issues if i.check == check]
            if not found:
                continue
            lines.append(f"- **{check.capitalize()}: {len(found)}** "
                         f"— action: {found[0].action}")
            for i in found:
                lines.append(f"  - {i.date:%Y-%m-%d}: {i.detail}")
        lines.append("")

    # Alignment to the trading calendar (DECISIONS.md, D1) ----------------
    close, _, align_log = align(results, calendar)
    lines += [
        "## Alignment to the trading calendar (decision D1)",
        "",
        "Off-calendar values dropped; trading days without a value left as "
        "NaN (no forward- or back-fill). Every action is in "
        "`reports/alignment_log.csv`.",
        "",
        "| Ticker | Off-calendar values dropped | NaN: before first "
        "observation | NaN: after last observation | NaN: no value on "
        "trading day | Usable days |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for t in UNIVERSE:
        sub = align_log[align_log["ticker"] == t]
        n = sub["event"].value_counts()
        lines.append(
            f"| {t} | {n.get('off-calendar value', 0)} | "
            f"{n.get('before first observation', 0)} | "
            f"{n.get('after last observation', 0)} | "
            f"{n.get('no value on trading day', 0)} | "
            f"{int(close[t].notna().sum())} of {len(calendar)} |")
    lines.append("")

    text = "\n".join(lines) + "\n"
    print(text)
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / "cleaning_report.md").write_text(text)
    issues_frame(results).to_csv(REPORTS / "cleaning_log.csv", index=False)
    align_log.to_csv(REPORTS / "alignment_log.csv", index=False)
    print(f"[done] reports/cleaning_report.md + reports/cleaning_log.csv "
          f"({sum(len(r.issues) for r in results)} logged issues) + "
          f"reports/alignment_log.csv ({len(align_log)} logged actions)")


if __name__ == "__main__":
    main()
