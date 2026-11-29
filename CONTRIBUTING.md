# Contributing

Early Access is a Flagsmith Agent Skill for per-customer beta access: grant, verify, track the end date, then revoke, expire or graduate.

## Setup

- Flagsmith CLI v2 (`npm install -g @flagsmith/cli`), `jq`, `shellcheck`, Python 3.10+, Node 20+, and `gh`.
- `cp .env.example .env` for live runs. `.env` is gitignored.

## Checks

```bash
make lint     # shellcheck, and README numbers against the raw benchmark runs
make test     # 26 integration tests of ea.sh, plus the example app tests
make bench    # live benchmark (needs .env, GH_REPO and the claude CLI)
```

## Rules for `ea.sh`

1. **One script.** New behaviour is a new `ea.sh` command or a change to an existing one.
2. **shellcheck-clean.**
3. **Read the result, not the exit code.** Parse the CLI's JSON output and re-read state after every write.
4. **Write safely.** A dry run with a plan first; with `--approved <code>` (bound to the plan and the Flagsmith state), snapshot, make the narrowest change, verify the target and a control user, and undo on any mismatch. Address segments by id. Never change environment defaults.
5. **The trail never blocks.** A GitHub problem is reported and never undoes a verified Flagsmith change.
6. **Every behaviour change gets a test** in `bench/test_ea.py`.

## Editing `SKILL.md`

Keep it short (CI budget 2,000 words; currently ~480). Mechanics belong in `ea.sh`, command shapes in `references/`.

## Pull requests

- `make lint` and `make test` pass.
- Docs reflect the change.
- No secrets staged.
