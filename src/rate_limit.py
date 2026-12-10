"""A request budget that survives between runs.

Tiingo's free plan allows 50 requests an hour and 1,000 a day (checked on
tiingo.com/about/pricing, 2026-12-10). Every Tiingo request is recorded in
``data/.tiingo_requests.json`` (gitignored), so separate runs share one
budget. Defaults stay a little under the limits.

``acquire()`` either waits until a request is allowed (``wait=True``, for
long background pulls) or raises ``BudgetExhausted`` (``wait=False``).
If the server still answers 429, ``penalize()`` treats the hour as used up.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

HOUR, DAY = 3600.0, 86400.0


class BudgetExhausted(RuntimeError):
    pass


class RequestBudget:
    def __init__(self, state_file: Path, per_hour: int = 48,
                 per_day: int = 950, wait: bool = True,
                 log=print) -> None:
        self.state_file = state_file
        self.per_hour, self.per_day = per_hour, per_day
        self.wait, self.log = wait, log

    # -- state ------------------------------------------------------------
    def _load(self) -> list[float]:
        try:
            stamps = json.loads(self.state_file.read_text())
        except (FileNotFoundError, ValueError):
            stamps = []
        now = time.time()
        return [t for t in stamps if now - t < DAY]

    def _save(self, stamps: list[float]) -> None:
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        self.state_file.write_text(json.dumps(stamps))

    def used(self) -> tuple[int, int]:
        """Requests made in the last hour and the last day."""
        stamps, now = self._load(), time.time()
        return sum(now - t < HOUR for t in stamps), len(stamps)

    # -- use --------------------------------------------------------------
    def acquire(self) -> None:
        while True:
            stamps, now = self._load(), time.time()
            hour = [t for t in stamps if now - t < HOUR]
            if len(hour) < self.per_hour and len(stamps) < self.per_day:
                stamps.append(now)
                self._save(stamps)
                return
            if len(stamps) >= self.per_day:
                delay = min(stamps) + DAY - now
                why = f"daily budget ({self.per_day}) used"
            else:
                delay = min(hour) + HOUR - now
                why = f"hourly budget ({self.per_hour}) used"
            delay = max(delay, 1.0) + 2.0
            if not self.wait:
                raise BudgetExhausted(f"{why}; next request in "
                                      f"{delay / 60:.0f} min")
            self.log(f"  [budget] {why}; waiting {delay / 60:.1f} min")
            time.sleep(delay)

    def penalize(self) -> None:
        """Server said 429: count the whole hourly budget as used now."""
        stamps, now = self._load(), time.time()
        stamps += [now] * self.per_hour
        self._save(stamps)
