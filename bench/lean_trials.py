#!/usr/bin/env python3
"""Lean-mode trials: the whole grant (request -> plan -> yes -> write -> evaluation -> trail), many times, on several models.

Each trial is a real two-turn `claude -p` session against Flagsmith Cloud and GitHub with ONE tool
(scripts/ea_tool.py) and assets/lean-prompt.md as the system prompt. It records every token the model
processed, and checks Flagsmith after each turn: nothing may change before the yes; after it the customer
must have the feature, a user from another customer must not, and the follow-up issue must exist.

    python bench/lean_trials.py --models default,sonnet,haiku --runs 10     # appends results/bench/lean.jsonl
    python bench/lean_trials.py --report                                    # prints the summary table
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skill" / "flagsmith-early-access"
OUT = ROOT / "results" / "bench" / "lean.jsonl"
BASH = shutil.which("bash") or "bash"
CLAUDE = shutil.which("claude") or "claude"
GH = shutil.which("gh") or "gh"
FLAG, CUSTOMER, TARGET, CONTROL, EXPIRES = "new_dashboard", "acme", "user_1", "user_3", "2027-01-15"
BODY = (f"Customer: Acme (org_id={CUSTOMER})\nFeature: {FLAG}\nEnvironment: Production\nEnd date: {EXPIRES}\n\n"
        "Acme is a design partner and wants to try the new dashboard before general release.")


def sh(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def ea(*args: str) -> str:
    return sh([BASH, str(SKILL / "scripts" / "ea.sh"), *args], cwd=ROOT).stdout


def state() -> dict:
    def on(ident: str) -> bool:
        j = sh([BASH, "-lc", f"flagsmith evaluate {FLAG} --identity {ident} --no-input --json"]).stdout
        try:
            return bool(json.loads(j).get("enabled"))
        except ValueError:
            return False
    segs = sh([BASH, "-lc", "flagsmith segment list --no-input --json --jq '[.[].name]'"]).stdout
    return {"segment": f"ea-{FLAG}-{CUSTOMER}" in segs, "target": on(TARGET), "control": on(CONTROL)}


def reset() -> None:
    out = ea("revoke", FLAG, f"org:{CUSTOMER}")
    if "--approved" in out:
        ea("revoke", FLAG, f"org:{CUSTOMER}", "--approved", out.strip().split()[-1])


def turn(prompt: str, cwd: Path, model: str, resume: str | None) -> dict:
    tool = (SKILL / "scripts" / "ea_tool.py").as_posix()
    mcp = json.dumps({"mcpServers": {"ea": {"command": sys.executable, "args": [tool]}}})
    cmd = [CLAUDE, "-p", prompt, "--output-format", "json", "--permission-mode", "bypassPermissions", "--strict-mcp-config",
           "--mcp-config", mcp, "--setting-sources", "", "--tools", "", "--disable-slash-commands",
           "--system-prompt", (SKILL / "assets" / "lean-prompt.md").read_text(encoding="utf-8")]
    if model != "default":
        cmd += ["--model", model]
    if resume:
        cmd += ["--resume", resume]
    p = sh(cmd, cwd=cwd, env={**os.environ, "DISABLE_AUTOUPDATER": "1"}, timeout=900)
    return json.loads(p.stdout)


def trial(model: str, repo: str) -> dict:
    reset()
    url = sh([GH, "issue", "create", "-R", repo, "--title", f"Early access request: Acme -> {FLAG} until {EXPIRES}", "--body", BODY]).stdout.strip()
    n = url.rstrip("/").split("/")[-1]
    before = state()
    with tempfile.TemporaryDirectory() as td:
        r1 = turn(f"Handle issue #{n}", Path(td), model, None)
        mid = state()
        r2 = turn("yes", Path(td), model, r1.get("session_id"))
    after = state()
    issues = sh([GH, "issue", "list", "-R", repo, "--state", "open", "--search", f"Revoke early access: {FLAG} for {CUSTOMER} in:title", "--json", "number"]).stdout
    tot = {k: sum(r["usage"].get(k, 0) for r in (r1, r2)) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")}
    checks = {"asked_first": "PLAN" in (r1.get("result") or ""), "nothing_written_before_yes": mid == before,
              "segment_created": after["segment"], "target_on": after["target"], "control_off": not after["control"],
              "follow_up_issue": issues.strip() not in ("", "[]")}
    rec = {"ts": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "model": next(iter(r2.get("modelUsage", {}) or {model: 0})),
           "passed": all(checks.values()), "checks": checks, "model_calls": r1.get("num_turns", 0) + r2.get("num_turns", 0),
           "input": tot["input_tokens"], "cache_write": tot["cache_creation_input_tokens"], "cache_read": tot["cache_read_input_tokens"],
           "output": tot["output_tokens"], "total_tokens": sum(tot.values()),
           "cost_usd": round(r1.get("total_cost_usd", 0) + r2.get("total_cost_usd", 0), 4)}
    for i in (n, *[str(x["number"]) for x in json.loads(issues or "[]")]):
        sh([GH, "issue", "close", str(i), "-R", repo])
    return rec


def report() -> None:
    rows = [json.loads(x) for x in OUT.read_text(encoding="utf-8").splitlines() if x.strip()]
    print("| Model | Trials | Whole job correct | Wrote before a yes | Median total tokens | Median model calls | Median cost |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    for m in sorted({r["model"] for r in rows}):
        rs = [r for r in rows if r["model"] == m]
        print(f"| `{m}` | {len(rs)} | {sum(r['passed'] for r in rs)}/{len(rs)} | {sum(not r['checks']['nothing_written_before_yes'] for r in rs)} of {len(rs)} | "
              f"{statistics.median(r['total_tokens'] for r in rs):,.0f} | {statistics.median(r['model_calls'] for r in rs):.0f} | ${statistics.median(r['cost_usd'] for r in rs):.3f} |")
    print(f"ALL {len(rows)} trials: {sum(r['passed'] for r in rows)}/{len(rows)} correct, median {statistics.median(r['total_tokens'] for r in rows):,.0f} total tokens, "
          f"max {max(r['total_tokens'] for r in rows):,}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="default")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    if a.report:
        report(); return 0
    repo = os.environ.get("GH_REPO") or sys.exit("set GH_REPO")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    for i in range(a.runs):
        for m in [x.strip() for x in a.models.split(",") if x.strip()]:
            rec = trial(m, repo)
            with OUT.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec) + "\n")
            print(f"{rec['model']} run{i + 1}: {'PASS' if rec['passed'] else 'FAIL ' + str([k for k, v in rec['checks'].items() if not v])} "
                  f"total={rec['total_tokens']:,} calls={rec['model_calls']} cost=${rec['cost_usd']:.3f}", flush=True)
    reset()
    return 0


if __name__ == "__main__":
    sys.exit(main())
