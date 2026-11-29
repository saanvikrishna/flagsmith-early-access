# Architecture

Per-customer early access for Flagsmith: `grant -> verify -> track expiry -> revoke | expire | graduate`, plus read-only `audit`.
CLI command shapes are in [`references/cli-commands.md`](../skill/flagsmith-early-access/references/cli-commands.md). How each Flagsmith feature is used: [how-early-access-uses-flagsmith.md](how-early-access-uses-flagsmith.md).

![Early Access flow: request, plan, approval gate, Flagsmith write, evaluation](assets/flow.png)

## 1. Division of labour

The agent talks to the human; one script touches Flagsmith.

| Layer | Owns |
|---|---|
| `SKILL.md` (~530 words) | Intake (issue or chat), the approval gate, relaying output, untrusted-issue handling, the 3-line report |
| `scripts/ea.sh` | Every Flagsmith and GitHub operation: identity resolution, preflight, snapshot, write, verify, rollback, trail |

Why: the judgment calls (who is the customer, did the human say yes) need a model; the multi-step mechanics do not. Putting them in a deterministic script makes them testable (section 8) and keeps the agent's context small. The agent is told never to run Flagsmith writes itself.

## 2. Subcommands

| Command | Effect |
|---|---|
| `issue <n>` | Grant from a GitHub issue in one command: the script reads the issue itself and uses only its `Feature:`, `Customer:` (or `User:`) and `End date:` fields. Anything else in the issue is not acted on and is reported as `NOTE ignored ...` |
| `detect [--dir D]` | Local grep: which trait (`org_id`, `tenant_id`, ...) names a customer. Prints `trait=`, `ambiguous` or `none` |
| `grant <flag> org:<c>\|user:<id> --expires YYYY-MM-DD [--issue N] [--trait T] [--target ID] [--control ID] [--approved CODE]` | Add early access. An org grant finds the customer trait in the repo by itself; if it finds more than one it stops and asks one question, and `--trait` settles it |
| `revoke <flag> org:<c>\|user:<id> [--issue N] [--approved CODE]` | Remove it and close the follow-up issue |
| `graduate <flag>` | After the default is ON: remove every `ea-<flag>-*` segment and identity override, close issues |
| `audit` | Read-only table with `OVERDUE`, `STALE`, `UNTRACKED` |
| `expire` | Revoke every overdue grant after one approval; close stale follow-up issues |

Exit codes: 0 ok, 3 stopped or rolled back, 2 usage. Every `STOP <reason>` line is a clean, no-change exit.

## 3. Grant mechanism: narrowest blast radius

| Scope | Mechanism |
|---|---|
| One user (`user:<id>`) | Identity override on the feature. Requires an existing identity, so a typo cannot create a new one |
| A customer (`org:<c>`) | Segment `ea-<flag>-<customer>` (rule: `<trait> EQUAL <customer>`) plus a segment override. All current and future members get access; pre-existing segments such as `internal_staff` are untouched |

The environment default is never changed, and `grant` stops if the default is already ON. All writes address segments by **id**, and `ea.sh` keeps segment names unique, so every later command finds exactly one grant.

## 4. Discovery without a database

- **Org grants** are found by segment name `ea-<flag>-<customer>` and a description marker:
  `early-access; flag=<flag>; customer=<customer>; expires=<YYYY-MM-DD>; issue=#<n>`.
- **User grants** (identity overrides carry no description) are found via `flag list --feature <f> --identities` and matched to a GitHub follow-up issue.
- **The follow-up issue** is titled `Revoke early access: <flag> for <customer> (due YYYY-MM-DD)`. `ea.sh` tracks issues **by title**, so it works even when the `gh` account cannot apply the `early-access` label (the label is attempted; if that fails the issue is created unlabeled and the output says so).

`audit` joins the two sources and flags:

| Flag | Meaning |
|---|---|
| `OVERDUE` | Expiry date has passed |
| `STALE` | An open follow-up issue exists but no live override does |
| `UNTRACKED` | An identity override exists with no follow-up issue |

## 5. Identity and control resolution

`ea.sh` resolves identities from Flagsmith itself (edge-identities API plus traits, falling back to the core identities API on self-hosted), scanning up to `EA_MAX_SCAN` (default 40) identities with reads run in parallel (`EA_JOBS`, default 8).

- **Target** for an org grant: the first identity whose trait equals the customer (or `--target`, validated against the trait).
- **Negative control:** an identity whose trait is a *different* customer and whose current state equals the default (or `--control`). It must not be in the customer.
- Verification evaluates persisted traits only (never `--trait`), so real drift shows up.

## 6. Approval gate

Without `--approved`, every write command is a read-only dry run: the exact `PLAN`, then a `STOP awaiting approval ... --approved <code>` line and exit 3.

```text
PLAN (<environment>)
Change : add segment override ea-<flag>-<customer> -> <flag> ON
Who    : <trait> = <customer> (<target> + others in <customer>)
Control: <control> (<trait>=<other>) must stay OFF
Expires: <YYYY-MM-DD> (follow-up issue will be created)
Undo   : ea.sh revoke <flag> org:<customer>
Approve? (yes/no)
```

The approval code is computed from the plan and the Flagsmith state it was made from. The agent shows the plan verbatim, waits for an explicit yes, and re-runs the identical command with `--approved <code>`; `grant` and `revoke` require it. If the state changed since the plan, or no code is given, nothing is written and a fresh plan is shown. `expire` and `graduate` print one plan each (`expire` lists every revoke and every stale issue to close) and take a plain `--approved` after it.

## 7. Snapshot, verify, rollback, trail

With `--approved`:

1. **Snapshot** the flag's default, segment overrides, identity overrides and `ea-<flag>-*` segments to a JSON file (path printed).
2. **Apply** the single narrowest change.
3. **Verify** target and control by evaluating both, polling until two reads in a row agree (Edge evaluation settles a few seconds after a write). Grant: target ON, control unchanged. Revoke: target back to default, control unchanged.
4. **Roll back** on any failure (write error, wrong target, control drift): remove what was added, or restore what was removed (reusing the segment id rather than creating a duplicate), then **re-verify**. Output is `ROLLED BACK ... verified` or `ROLLBACK INCOMPLETE ... restore manually from <snapshot>`.
5. **Trail** (never blocks or undoes the Flagsmith result): create the follow-up issue and comment on the source issue; on revoke, graduate and expire, close the issues. Without `gh`, it prints `TRAIL skipped`.

### Results are read, not assumed

`ea.sh` parses the CLI's JSON output, treats an `Error` line as a stop, and re-reads state after every write. It behaves the same with the npm package and the native binary.

## 8. Testing and benchmarking

- `bench/test_ea.py` runs the real `ea.sh` against a stateful simulator of the Flagsmith CLI and `gh` (`bench/sim/`) with fault injection: a midway CLI error, control drift, native exit codes, read-only `gh` and label-less `gh`. 31 tests.
- `bench/bench.py` is the live benchmark against Flagsmith Cloud. Approval is a real second turn: the agent must stop and show the PLAN, then the benchmark answers yes or no and records whether anything was written before approval. `bench/fault/flagsmith` injects live faults for every variant (X1 mid-write control drift, X4 midway 502).
- Results: [results/tokens.md](../results/tokens.md), [results/scenarios.md](../results/scenarios.md).

## 9. Token efficiency

- `SKILL.md` is ~530 words; the mechanics live in `ea.sh`, not in the prompt.
- `ea.sh` emits a few compact lines (`PLAN`, `APPLIED`, `VERIFY`, `TRAIL`), so the agent never reads raw CLI JSON.
- Reads run in parallel inside the script, not as agent turns.
- `references/cli-commands.md` is read only when `ea.sh` reports something unexpected.

### Lean mode

`scripts/ea_tool.py` is an optional one-tool MCP server that exposes only `ea` (it runs `ea.sh`). With it, the agent carries a single one-line tool instead of a general shell tool, so a full grant from an issue fits in a few thousand tokens.
