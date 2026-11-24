EDITION ?= $(shell python3 -c "import yaml;print(yaml.safe_load(open('config.yaml'))['edition'])")
PY ?= python3

.PHONY: help install lint format test check ci fetch build pilot bench

help:            ## list targets
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed 's/:.*##/ —/'

install:         ## dev dependencies (pinned)
	$(PY) -m pip install -r requirements-dev.txt

lint:            ## ruff lint and format check, as in CI
	$(PY) -m ruff check .
	$(PY) -m ruff format --check .

format:          ## apply ruff fixes and formatting
	$(PY) -m ruff check --fix .
	$(PY) -m ruff format .

test:            ## offline tests, no model call
	$(PY) -m pytest

check:           ## validate config, contestants and tasks, and the claude version
	$(PY) -m harness check

ci: lint test    ## everything CI runs, locally
	$(PY) -m harness check --offline

fetch:           ## clone every contestant at its pinned commit into .cache/repos
	$(PY) -m harness fetch

build:           ## build every arm's plugin (or proxy) and eval suite
	$(PY) -m harness build --edition $(EDITION)

pilot:           ## reduced set from config.yaml (pilot:)
	$(PY) -m harness run --edition $(EDITION)-pilot --pilot
	$(PY) -m harness judge --edition $(EDITION)-pilot
	$(PY) -m harness summarize --edition $(EDITION)-pilot

bench:           ## full edition: runs, judging, summary
	$(PY) -m harness run --edition $(EDITION)
	$(PY) -m harness judge --edition $(EDITION)
	$(PY) -m harness summarize --edition $(EDITION)
