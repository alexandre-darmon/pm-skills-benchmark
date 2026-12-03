# The edition from config.yaml; read with a plain pattern so it works before `make install`.
EDITION ?= $(shell sed -n 's/^edition: *"\{0,1\}\([^"]*\)"\{0,1\} *$$/\1/p' config.yaml)
PY ?= python3

.PHONY: help install claude-pinned fonts banner lint format test check ci fetch build pilot bench add-repo

help:            ## list targets
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed 's/:.*##/ —/'

install:         ## dev dependencies (pinned)
	$(PY) -m pip install -r requirements-dev.txt

claude-pinned:   ## the edition's own Claude Code into .cache/claude-<version> (run and judge then use it)
	@v=$$($(PY) -c "import json;print(json.load(open('runs/$(EDITION)/edition.json'))['claude_version'])") && \
	mkdir -p .cache/claude-$$v && cd .cache/claude-$$v && \
	npm install --no-audit --no-fund --silent @anthropic-ai/claude-code@$$v && ./node_modules/.bin/claude --version

fonts:           ## Geist TTFs for the figures (outlined text, as in the author's other repos)
	mkdir -p .cache/fonts && cd .cache/fonts && npm pack geist@1.3.1 --silent >/dev/null && \
	tar xzf geist-1.3.1.tgz package/dist/fonts/geist-sans/Geist-Regular.ttf \
	  package/dist/fonts/geist-sans/Geist-Medium.ttf package/dist/fonts/geist-mono/GeistMono-Regular.ttf && \
	mv package/dist/fonts/*/*.ttf . && rm -rf package geist-1.3.1.tgz

banner:          ## docs/assets/banner.svg and methodology.svg for the README
	$(PY) -m harness.plots banner
	$(PY) -m harness.plots methodology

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

add-repo:        ## a repo added to contestants.yaml: runs only its arm, then judges and summarizes (ID=<id>)
	@test -n "$(ID)" || { echo "usage: make add-repo ID=<contestant id>"; exit 2; }
	$(PY) -m harness check
	$(PY) -m harness run --edition $(EDITION) --arms $(ID)
	$(PY) -m harness judge --edition $(EDITION)
	$(PY) -m harness summarize --edition $(EDITION) --readme
