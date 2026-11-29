# Setup

## Requirements

- Flagsmith CLI v2: `npm install -g @flagsmith/cli`
- `bash` and `jq` (on Windows, use Git Bash)
- `gh`, signed in, for the end-date trail in GitHub issues
- An agent that supports Agent Skills, such as Claude Code

## Install the skill

```bash
cp -r skill/flagsmith-early-access ~/.claude/skills/       # for every project
# or: cp -r skill/flagsmith-early-access .claude/skills/   # for one repository
```

## Connect it to Flagsmith

```bash
export FLAGSMITH_API_KEY=...          # organisation API key
export FLAGSMITH_PROJECT=...          # project id or name
export FLAGSMITH_ENVIRONMENT=...      # client-side environment key of the environment to manage
export GH_REPO=owner/repo             # where follow-up issues go (defaults to the current repo)
```

Customer grants need identities that carry a trait naming the customer, such as `org_id`. An org grant finds that trait in your repository by itself; if your code uses more than one, the skill asks one question (or pass `--trait`). Run `bash skill/flagsmith-early-access/scripts/ea.sh detect` to see which trait your code uses.

## Use it

Ask the agent in plain words:

| You say | The skill runs |
|---|---|
| "Handle issue #12." | `ea issue 12` |
| "Give Acme early access to `new_dashboard` until 2027-01-15." | `ea grant new_dashboard org:acme --expires 2027-01-15` |
| "Give user_42 early access to `ai_summaries` until 2027-02-01." | `ea grant ai_summaries user:user_42 --expires 2027-02-01` |
| "Revoke Acme's `new_dashboard`." | `ea revoke new_dashboard org:acme` |
| "Who has early access? Anything overdue?" | `ea audit` |
| "Expire everything that is overdue." | `ea expire` |
| "`bulk_export` is on for everyone now. Clean up." | `ea graduate bulk_export` |

Each write command prints a plan and an approval code first, and changes nothing until you say yes; the skill then re-runs it with `--approved <code>`. The code is tied to that plan and the Flagsmith state it was made from, so a changed state always gets a fresh plan.

`ea issue <n>` reads the GitHub issue itself and uses only its `Feature:`, `Customer:` (or `User:`) and `End date:` fields; anything else in the issue is not acted on and is reported as `NOTE ignored ...`.

### Lean mode

For the leanest runs, `scripts/ea_tool.py` is a one-tool MCP server that exposes only `ea`. Register it as the agent's only tool (see its docstring for the `claude --strict-mcp-config` example) and a full grant fits in a few thousand tokens.

## Schedule the audit

Copy [`early-access-audit.yml`](../skill/flagsmith-early-access/assets/early-access-audit.yml) into `.github/workflows/`. It runs the read-only audit every weekday with `Flagsmith/setup-cli` and opens one issue when a grant has passed its end date.

## The sample project

The README examples use a small Flagsmith project: three features, six identities in three customers, and one grant past its end date. To create it in an empty project:

```bash
cp .env.example .env                                  # fill in your keys
python scripts/setup_flagsmith.py --dry-run           # preview
python scripts/setup_flagsmith.py --mode live         # create it
python scripts/setup_issues.py --repo owner/repo      # matching GitHub issues
```

[`examples/acme-app`](../examples/acme-app) is a small Express app that reads those flags per user, so you can watch a grant take effect:

```bash
cd examples/acme-app && npm install && npm start
```

## Run the tests and the benchmark

```bash
make test                # 26 integration tests of ea.sh, plus the example app tests
make lint                # shellcheck, and README numbers against the raw runs
make bench               # live benchmark: needs .env, GH_REPO and the claude CLI
make report              # rebuild results/tokens.md and results/scenarios.md
```
