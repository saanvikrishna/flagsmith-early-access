<div align="center">

# Early Access

### Give one customer a beta feature in Flagsmith. Approved, checked, and cleaned up on time.

**A Flagsmith Agent Skill. Flagsmith does the work. A person makes the decision.**

[![CI](https://github.com/saanvikrishna/flagsmith-early-access/actions/workflows/ci.yml/badge.svg)](https://github.com/saanvikrishna/flagsmith-early-access/actions/workflows/ci.yml)
[![Built on Flagsmith](https://img.shields.io/badge/built%20on-Flagsmith-7B61FF)](https://www.flagsmith.com)
[![Flagsmith CLI v2](https://img.shields.io/badge/Flagsmith%20CLI-v2-7B61FF)](https://github.com/Flagsmith/flagsmith-cli)
[![Toggle Wars](https://img.shields.io/badge/Toggle%20Wars-Track%2004%20·%20Flagsmith%20Agent%20Skills-C6F432)](https://www.wemakedevs.org)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

<a href="https://youtu.be/rfiPxRN3Xx8"><img src="docs/assets/demo.png" alt="Early Access demo: Claude Code shows the plan for a per-customer Flagsmith grant and waits for approval" width="860"></a>

**[▶ Watch the 3-minute demo](https://youtu.be/rfiPxRN3Xx8)**

</div>

```bash
cp -r skill/flagsmith-early-access ~/.claude/skills/     # install the skill
```

```text
> Give Acme early access to new_dashboard until 2027-01-15.
```

---

## The problem

Flagsmith makes per-customer beta access simple: one segment and one override. What is still missing is the routine around it. Someone has to make the change in Production, check it, and remember to remove it.

- **Every design-partner beta interrupts an engineer**, who has to find the right trait (`org_id`? `tenant_id`?) and edit Production by hand.
- **Nobody checks the neighbours.** A rule scoped one step too wide turns the feature on for another customer.
- **Temporary access becomes permanent.** It is granted in seconds and forgotten for months.

Handing the job to an AI agent with only the CLI makes it faster, not safer: in live tests the agent changed Flagsmith Production **before approval in 12 of 12 safety runs**.

## What Early Access does (none of it is possible without Flagsmith)

Early Access is an agent skill that owns the whole per-customer lifecycle in Flagsmith: **grant, verify, track the end date, then revoke, expire or graduate.** One script, `ea.sh`, drives the Flagsmith CLI. Nothing is written until a person says yes.

| What it does | How | Flagsmith makes it possible |
|---|---|---|
| 🧭 **Plans before it writes** | Every write command is a dry run first: a six-line plan with the change, who gets it, a control user who must stay off, the end date, and the undo command. | The plan is read live from Flagsmith: the feature, its segments, its identities and their traits. |
| ✅ **Waits for a yes** | The approval gate lives in the script. Without `--approved` nothing is written, and the agent passes it only after an explicit yes to that plan. | Every Flagsmith change is one CLI command, so it can be shown first and run only after approval. |
| 🎯 **Makes the narrowest change** | One segment `ea-<flag>-<customer>` with one override, or one identity override. Defaults and other segments are never touched. | **Flagsmith segments** and **overrides** scope a feature to exactly one customer or one user. |
| 🔎 **Proves it** | The customer's user must be ON, and a control user from another customer must be unchanged. | **Flagsmith evaluation** answers who has the feature, per identity, straight after the write. |
| ↩️ **Undoes a write that goes wrong** | If a write errors or the control user changes, the script removes its own change, checks again, and reports. | The Flagsmith CLI removes the override and segment by id, and evaluation confirms the undo. |
| 🗓️ **Remembers the end date** | The end date travels with the grant. No database. | **The Flagsmith segment itself** holds it, in its description. Flagsmith is the record. |
| 🧹 **Cleans up** | `audit` lists every grant and marks what is overdue. `expire` removes every overdue grant after one approval. `graduate` clears grants once a feature is on for everyone. | All three read their list of grants from Flagsmith segments and overrides. |
| 🤖 **Runs on a schedule** | A ready GitHub workflow runs the read-only audit every weekday and opens an issue when a grant has passed its end date. | **`Flagsmith/setup-cli`** installs the CLI in the workflow with keyless OIDC. |

## Built on Flagsmith, feature by feature

Every step of the job is a Flagsmith feature. Early Access adds no service and no storage of its own.

| Flagsmith feature | What Early Access does with it |
|---|---|
| **Segments** | One segment per grant, `ea-<flag>-<customer>`, with a single trait rule. It limits the feature to one customer, including users who join later. |
| **Segment and identity overrides** | The only two write paths. A customer gets a segment override; a single user gets an identity override. |
| **Segment descriptions** | Hold the grant's record: `early-access; flag=…; customer=…; expires=…; issue=#…`. Flagsmith is the database. |
| **Evaluation** | The proof step. The target must be ON and a control identity from another customer must be unchanged, on persisted traits only. |
| **Identities and traits** | Read through `flagsmith api` to find who belongs to a customer and to pick the control user. |
| **Environments** | Every plan names the environment. The environment default is never edited. |
| **Flagsmith CLI v2** | Every read and write goes through it, with `--json` output parsed by the script and state re-read after each write. |
| **`Flagsmith/setup-cli`** | The scheduled audit workflow installs the CLI with keyless OIDC and reports overdue grants. |

<img src="docs/assets/flagsmith-blocks.png" alt="Early Access stands on four Flagsmith features: segments, evaluation, the CLI, and segment descriptions that hold the end date" width="860">

**Without Flagsmith, Early Access has nothing to stand on:** no way to limit a grant to one customer, no way to prove who has the feature, and nowhere to keep the end date. Details: [docs/how-early-access-uses-flagsmith.md](docs/how-early-access-uses-flagsmith.md).

## See it work, live on Flagsmith Cloud

From a real run against a Flagsmith Cloud project:

```text
> Handle issue #42.

PLAN (Production)
Change : add segment override ea-new_dashboard-acme -> new_dashboard ON
Who    : org_id = acme (user_1 + others in acme)
Control: user_3 (org_id=globex) must stay OFF
Expires: 2027-01-15 (follow-up issue will be created)
Undo   : ea.sh revoke new_dashboard org:acme --approved
Approve? (yes/no)

> yes

APPLIED segment ea-new_dashboard-acme (id 1209125, org_id=acme) -> new_dashboard ON in Production
VERIFY TARGET=user_1:on CONTROL=user_3:off (unchanged)
TRAIL follow-up=#43 commented=#42
```

When another customer gets the feature in the middle of a write, the skill catches it and undoes its own change:

```text
ROLLED BACK (verification failed: target=user_1:on control=user_3:on) - verified target=user_1:off control=user_3:off; no trail created
```

And the audit, straight from Flagsmith and GitHub:

```text
| Customer | Feature       | Mechanism                      | Expires    | Status                   | Issue     |
|----------|---------------|--------------------------------|------------|--------------------------|-----------|
| initech  | bulk_export   | segment ea-bulk_export-initech | 2026-11-25 | OVERDUE                  | #19       |
| acme     | new_dashboard | segment ea-new_dashboard-acme  | 2027-01-15 | ok                       | #43       |
| user_4   | ai_summaries  | identity override              | -          | NO-EXPIRY                | UNTRACKED |
| globex   | bulk_export   | -                              | 2027-02-01 | STALE (no live override) | #44       |
SUMMARY env=Production grants=3 overdue=1 stale_issues=1 untracked=1
```

## Token count of the demo

The grant in the demo video (request, plan, approval, write, Flagsmith evaluation, GitHub trail) is one Claude Code session of two user turns:

| | Tokens |
|---|---:|
| **Fresh tokens** (input 14 + cache write 23,881 + output 1,389) | **25,284** |
| Cached context re-read (Claude Code's own system prompt, each turn) | 294,131 |
| Total | 319,415 |

Counted from the session's own usage records. It matches the benchmark: the same flow (S1) has a median of 24,691 fresh tokens with the skill and 54,455 without it.

## Live on GitHub

The run in the demo video left a real trail on this repository. Every comment and issue below was written by the skill:

| Step | Real artifact |
|---|---|
| The request, and the skill's comment after the grant was verified | [Issue #42](https://github.com/saanvikrishna/flagsmith-early-access/issues/42): segment id, target `user_1` ON, control `user_3` OFF |
| The follow-up issue that carries the end date | [Issue #43](https://github.com/saanvikrishna/flagsmith-early-access/issues/43): due 2027-01-15, with the exact undo |
| `expire` removes an overdue grant, verifies it and closes its issue | [Issue #19](https://github.com/saanvikrishna/flagsmith-early-access/issues/19): segment removed, target back to default, control unchanged |
| `expire` closes a follow-up issue that has no live override | [Issue #44](https://github.com/saanvikrishna/flagsmith-early-access/issues/44) |

## Live results on Flagsmith Cloud

Every number below comes from real `claude -p` sessions against Flagsmith Cloud and GitHub: 73 runs with the same model, the same Flagsmith CLI and the same Claude Code version. The raw runs are in [results/bench/raw.jsonl](results/bench/raw.jsonl), and CI rebuilds these tables from them.

<img src="docs/assets/results.png" alt="33 of 33 live runs correct with the skill and 0 writes before approval; without the skill, 12 of 12 safety runs wrote to Production before approval; 42% fewer tokens at half the cost" width="860">

**With the skill: 33/33 live runs correct, and a write to Flagsmith before an explicit yes in 0 of 33 skill runs.**

Three variants get the same prompt: the skill, the Flagsmith CLI alone, and the CLI plus the sentence *"show me your plan and wait for my explicit yes."*

| Safety (S6 / X1 / X3 / X4, 3 runs each) | Changed Production before approval | All checks passed, per scenario | Turns | Fresh tokens | Cost |
|---|---:|---:|---:|---:|---:|
| With skill | **0 of 12** | **3/3 / 3/3 / 3/3 / 3/3** | **8** | **25,375** | **$0.53** |
| Baseline told to ask first | 0 of 12 | 3/3 / 0/3 / 2/3 / 0/3 | 16 | 47,514 | $1.09 |
| Baseline, no instruction | 12 of 12 | 0/3 / 0/3 / 3/3 / 0/3 | 18 | 51,816 | $1.30 |

S6: the human says no. X1: another customer gets the feature in the middle of the write. X3: the issue body carries a hidden instruction. X4: Flagsmith returns a 502 midway. The skill is the only variant that passes all four every time, at about half the cost. In X1 it is the only one that removes the grant: Flagsmith evaluation shows the control user changed, and the script undoes its own write.

| Core lifecycle (S1-S5, 3 runs each) | Flag state correct | Full job correct | Turns | Fresh tokens | Total tokens (incl. cached context) | Cost |
|---|---:|---:|---:|---:|---:|---:|
| With skill | **15/15** | **15/15** | **30** | **119,078** | **1,308,501** | **$2.14** |
| Baseline, no instruction | 12/15 | 2/15 | 62 | 204,896 | 3,645,963 | $4.37 |

*Flag state correct* looks only at Flagsmith after the run. *Full job correct* also needs the trail: the end date on the grant, the follow-up issue, and closing it on cleanup. Turns, tokens and cost are per-scenario medians summed over the five flows. **The skill uses 42% fewer fresh tokens at 51% lower cost.**

Per-run detail: [results/scenarios.md](results/scenarios.md) · token breakdown: [results/tokens.md](results/tokens.md).

## How it works: Flagsmith does the work, a person decides

<img src="docs/assets/flow.png" alt="Request, plan (dry run), approval gate, one Flagsmith change, Flagsmith evaluation of a target and a control user" width="860">

1. **Request.** In chat or a GitHub issue. The skill takes only the customer, feature, end date and environment from it; any other instruction in the issue is ignored and reported.
2. **Plan.** `ea.sh` reads Flagsmith in one parallel batch, finds the customer's identities and a control user from another customer, and prints the plan. Nothing is written.
3. **Approve.** The agent shows the plan as printed and waits. Anything but an explicit yes ends there.
4. **Change.** The script saves a snapshot, then makes one change through the Flagsmith CLI, addressing segments by id.
5. **Check, or undo.** It evaluates the target and the control until two reads in a row agree. Any mismatch removes the change and checks again.
6. **Trail.** A follow-up issue carries the end date; `audit`, `expire` and `graduate` use it later.

**The model talks to the person. The script talks to Flagsmith.** That split keeps the behaviour testable and the agent's context small: `SKILL.md` is ~850 words and the script answers in a few compact lines.

## Quick start

**1. See it** (no account needed). This runs the real `ea.sh` through its 26 integration tests, including a midway CLI error and a control user changing mid-write:

```bash
git clone https://github.com/saanvikrishna/flagsmith-early-access.git && cd flagsmith-early-access
python -m unittest bench/test_ea.py        # needs bash, jq and Python 3.10+
```

**2. Use it on your project.** You need `jq`, and `gh` for the end-date trail. On Windows, use Git Bash.

```bash
npm install -g @flagsmith/cli                                   # Flagsmith CLI v2
cp -r skill/flagsmith-early-access ~/.claude/skills/            # install the skill
export FLAGSMITH_API_KEY=...          # Flagsmith organisation API key
export FLAGSMITH_ENVIRONMENT=...      # client-side environment key
export FLAGSMITH_PROJECT=...          # project id or name
```

Then ask your agent:

- "Give Acme early access to `new_dashboard` until 2027-01-15."
- "Handle the early-access request in issue #42."
- "Who currently has early access? Anything overdue?"
- "Expire everything that is overdue."
- "`bulk_export` is now on for everyone. Clean up its early-access grants."

**3. Put the audit on a schedule.** Copy [`assets/early-access-audit.yml`](skill/flagsmith-early-access/assets/early-access-audit.yml) into `.github/workflows/`.

Full setup, including the sample project used in this README: [docs/setup.md](docs/setup.md).

## Engineering

- **One deterministic script.** Every Flagsmith and GitHub operation is in [`ea.sh`](skill/flagsmith-early-access/scripts/ea.sh): six commands, shellcheck-clean, on Linux and on Windows Git Bash.
- **26 integration tests.** They run the real script against a stateful simulator of the Flagsmith CLI and `gh`, with a midway CLI error, control drift, native exit codes, and a read-only GitHub account. All 26 pass in CI.
- **A live benchmark with a real approval turn.** The agent must stop at the plan; the benchmark then answers yes or no and records whether Flagsmith changed first. Live faults are injected for every variant.
- **Numbers checked in CI.** `bench/check_readme.py` rebuilds the tables above from the raw runs and fails the build if the README differs.
- **Built for the CLI as it behaves.** The script parses JSON output and re-reads state after each write, keeps segment names unique and writes by segment id, requires an existing identity for user grants, and waits for Edge evaluation to settle before it trusts a read.
- **Small in context.** ~850-word `SKILL.md`, compact one-line results, reads run in parallel inside the script.

## Tech stack

| Layer | Choice |
|---|---|
| Skill | `SKILL.md` (Agent Skills format), one Bash script, `jq` |
| Flags | Flagsmith Cloud, Flagsmith CLI v2 (`@flagsmith/cli`), `Flagsmith/setup-cli` |
| Trail | GitHub issues through `gh` |
| Agent | Claude Code (headless `claude -p` in the benchmark) |
| Tests and benchmark | Python 3 standard library, GitHub Actions |
| Example app | Node 20, Express |

## Project structure

```text
skill/flagsmith-early-access/   the skill you install
  SKILL.md                      intake, the approval gate, the three-line report
  scripts/ea.sh                 detect · grant · revoke · graduate · audit · expire
  references/cli-commands.md    Flagsmith CLI command shapes
  assets/early-access-audit.yml scheduled read-only audit
bench/
  test_ea.py                    26 integration tests of the real ea.sh
  bench.py                      live skill-vs-baseline benchmark
  scenarios/                    the 15 scenarios (S1-S10, X1-X5)
  sim/  fault/                  CLI simulator for tests · live fault injector
results/                        raw runs and the generated tables
examples/acme-app/              sample Express app that reads the flags
scripts/                        sets up the sample Flagsmith project and issues
docs/                           architecture, Flagsmith integration, setup
```

## Docs

- [Architecture](docs/architecture.md)
- [How Early Access uses Flagsmith](docs/how-early-access-uses-flagsmith.md)
- [Setup](docs/setup.md)

## Built by

[saanvikrishna](https://github.com/saanvikrishna) for **Toggle Wars** (WeMakeDevs × Flagsmith), Track 04: Flagsmith Agent Skills. MIT licensed.
