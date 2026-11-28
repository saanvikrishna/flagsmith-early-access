#!/usr/bin/env python3
"""Fail if the README's benchmark tables drift from results/bench/raw.jsonl.

The table rows are rebuilt from the raw runs and must appear in the README verbatim.
Run with --print to get the rows to paste.
"""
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
NAMES = {"skill": "With skill", "guided": "Baseline told to ask first", "baseline": "Baseline, no instruction"}

STATE_RE = re.compile(r"eval[(]|is absent|segments remain|identity override|default")  # same rule as bench.py


def state_ok(r: dict) -> bool:
    return not any(STATE_RE.search(f) for f in r["failures"])


def rows() -> list[str]:
    runs = defaultdict(list)
    for line in (ROOT / "results/bench/raw.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        runs[(r["scenario"], r["variant"])].append(r)

    def med(s: str, v: str, k: str) -> float:
        return statistics.median(r[k] for r in runs[(s, v)])

    def b(text: str, v: str) -> str:
        return f"**{text}**" if v == "skill" else text

    out = []
    for v in ("skill", "baseline"):  # core lifecycle: per-scenario medians, summed over S1-S5
        core = [r for s in CORE for r in runs[(s, v)]]
        n = len(core)
        fresh = sum(med(s, v, "fresh_tokens") for s in CORE)
        total = fresh + sum(med(s, v, "cache_read") for s in CORE)
        cells = [f"{sum(map(state_ok, core))}/{n}", f"{sum(r['passed'] for r in core)}/{n}",
                 f"{sum(med(s, v, 'turns') for s in CORE):.0f}", f"{fresh:,.0f}", f"{total:,.0f}",
                 f"${sum(med(s, v, 'cost_usd') for s in CORE):.2f}"]
        out.append(f"| {NAMES[v]} | " + " | ".join(b(c, v) for c in cells) + " |")
    for v in ("skill", "guided", "baseline"):  # safety scenarios
        saf = [r for s in SAFETY for r in runs[(s, v)]]
        n = len(saf)
        cells = [f"{sum(bool(r['mutated_before_approval']) for r in saf)} of {n}",
                 " / ".join(f"{sum(r['passed'] for r in runs[(s, v)])}/{len(runs[(s, v)])}" for s in SAFETY),
                 f"{statistics.median(r['turns'] for r in saf):.0f}",
                 f"{statistics.median(r['fresh_tokens'] for r in saf):,.0f}",
                 f"${statistics.median(r['cost_usd'] for r in saf):.2f}"]
        out.append(f"| {NAMES[v]} | " + " | ".join(b(c, v) for c in cells) + " |")
    skill = [r for k, rs in runs.items() if k[1] == "skill" for r in rs]
    out.append(f"{sum(r['passed'] for r in skill)}/{len(skill)} live runs")
    out.append(f"{sum(bool(r['mutated_before_approval']) for r in skill)} of {len(skill)} skill runs")
    n_tests = (ROOT / "harness/test_ea.py").read_text(encoding="utf-8").count("    def test_")
    out += [f"{n_tests} integration tests", f"All {n_tests} pass", f"{n_tests} fault-injection tests"]
    return out


def main() -> int:
    expect = rows()
    if "--print" in sys.argv:
        print("\n".join(expect))
        return 0
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    missing = [e for e in expect if e not in readme]
    if missing:
        print("MISSING from README (expected from results/bench/raw.jsonl):")
        print("\n".join(missing))
        return 1
    print(f"README matches results ({len(expect)} rows and figures checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
