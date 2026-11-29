PYTHON ?= python3
REPO ?=

.PHONY: help test lint setup-dry bench report

help: ## Show available targets
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z0-9_-]+:.*## / {printf "  %-12s %s
", $$1, $$2}' $(MAKEFILE_LIST)

test: ## Run the 26 ea.sh integration tests and the example app tests
	$(PYTHON) -m unittest bench/test_ea.py -v
	cd examples/acme-app && npm test

lint: ## shellcheck the skill script and verify README numbers against the raw benchmark data
	shellcheck skill/flagsmith-early-access/scripts/*.sh
	$(PYTHON) bench/check_readme.py

setup-dry: ## Preview the sample Flagsmith project and GitHub issues without writing
	$(PYTHON) scripts/setup_flagsmith.py --dry-run
	$(if $(REPO),$(PYTHON) scripts/setup_issues.py --repo $(REPO) --dry-run,)

bench: ## Live skill-vs-baseline benchmark (needs .env, GH_REPO, claude)
	$(PYTHON) bench/bench.py --scenarios S1,S2,S3,S4,S5 --baseline

report: ## Rebuild results/tokens.md and results/scenarios.md from the raw runs
	$(PYTHON) bench/bench.py --report
