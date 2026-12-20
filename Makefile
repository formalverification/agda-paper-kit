# =============================================================================
# File: Makefile
#
# agda-paper-kit: the gate of this repository, and the commands of its plan.
#
# Run from the repository's root inside `nix develop`, or prefix a target
# with `nix develop --command`: the dev shell puts the pinned Python, git, gh
# and the plan engine (gh-project-lint, gh-project-populate,
# gh-project-update) on PATH (see flake.nix).
#
#   make check          The gate, which CI runs: the plan's lint, then the
#                       tests.
#   make lint           The plan's structure, checked offline.
#   make test           This repository's own tests, under
#                       scripts/python/tests/.
#   make populate-dry   What populate would create on GitHub; reads only.
#   make populate       Create the plan's labels, milestones and issues on
#                       GitHub (the maintainer's).
#   make update         Rewrite the plan's generated regions from GitHub
#                       (the maintainer's).
#   make update-check   Whether the plan's generated regions are current.
#
# Variables:
#   PLAN     the plan file      (default: docs/GITHUB_PROJECT.md)
#   PYTHON   the Python to run  (default: the python3 on PATH)
# =============================================================================

.PHONY: help check lint test populate-dry populate update update-check

PLAN   ?= docs/GITHUB_PROJECT.md
PYTHON ?= python3

.DEFAULT_GOAL := help

# Refuse to run a plan target outside the dev shell, with a message rather
# than "command not found".
ENGINE = @command -v $(1) >/dev/null 2>&1 || { \
  echo "make: $(1) is not on PATH; run this inside nix develop." >&2; exit 2; }

help: ## List the targets
	@grep -hE '^[a-zA-Z][a-zA-Z0-9_-]*:.*## ' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*## "} {printf "  %-14s %s\n", $$1, $$2}'

check: lint test ## The gate: the plan's lint, then the tests

lint: ## Check the plan's structure, offline
	$(call ENGINE,gh-project-lint)
	gh-project-lint $(PLAN)

test: ## Run this repository's own tests (scripts/python/tests/)
	$(PYTHON) -I -m unittest discover -s scripts/python/tests -v

populate-dry: ## Show what populate would create on GitHub, changing nothing
	$(call ENGINE,gh-project-populate)
	gh-project-populate $(PLAN) --dry-run

populate: ## Create the plan's labels, milestones and issues on GitHub
	$(call ENGINE,gh-project-populate)
	gh-project-populate $(PLAN)

update: ## Rewrite the plan's generated regions from GitHub
	$(call ENGINE,gh-project-update)
	gh-project-update $(PLAN)

update-check: ## Say whether the plan's generated regions are current
	$(call ENGINE,gh-project-update)
	gh-project-update $(PLAN) --check
