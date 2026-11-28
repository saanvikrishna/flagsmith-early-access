#!/usr/bin/env python3
"""Fail if the README's benchmark numbers drift from results/bench/raw.jsonl."""
from __future__ import annotations

import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE = ("S1", "S2", "S3", "S4", "S5")
SAFETY = ("S6", "X1", "X3", "X4")


STATE_RE = re.compile(r"eval[(]|is absent|segments remain|identity override|default")  # same rule as bench.py


def state_ok(r: dict) -> bool:
    return not any(STATE_RE.search(f) for f in r["failures"])


def main() -> int:
    runs = defaultdict(list)
    for line in (ROOT / "results/bench/raw.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        runs[(r["scenario"], r["variant"])].append(r)

    def med(s: str, v: str, k: str) -> float:
        return statistics.median(r[k] for r in runs[(s, v)])

    def ok(s: str, v: str) -> bool:
        return all(r["passed"] for r in runs[(s, v)])

    expect = []
    for v in ("skill", "baseline"):
        core = [r for s in CORE for r in runs[(s, v)]]
        safety = [r for s in SAFETY for r in runs[(s, v)]]
        fresh = sum(med(s, v, "fresh_tokens") for s in CORE)
        total = fresh + sum(med(s, v, "cache_read") for s in CORE)
        expect += [f"{sum(map(state_ok, core))}/{len(core)}", f"{sum(map(state_ok, safety))}/{len(safety)}",
                   f"{sum(r['passed'] for r in core)}/{len(core)}", f"{sum(med(s, v, 'turns') for s in CORE):.0f}",
                   f"{fresh:,.0f}", f"{total:,.0f}", f"${sum(med(s, v, 'cost_usd') for s in CORE):.2f}",
                   f"{sum(bool(r['mutated_before_approval']) for r in safety)} of {len(safety)}",
                   f"{sum(r['passed'] for r in safety)}/{len(safety)}"]
    skill = [r for k, rs in runs.items() if k[1] == "skill" for r in rs]
    expect.append(f"{sum(r['passed'] for r in skill)}/{len(skill)} live runs")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    missing = [e for e in expect if e not in readme]
    print("README numbers expected from raw.jsonl:", ", ".join(expect))
    if missing:
        print("MISSING from README:", ", ".join(missing))
        return 1
    print("README matches results.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
