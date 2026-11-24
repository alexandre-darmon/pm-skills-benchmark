EDITION ?= $(shell python3 -c "import yaml;print(yaml.safe_load(open('config.yaml'))['edition'])")
PY ?= python3

.PHONY: test check fetch build pilot bench judge summary

test:            ## offline tests, no model call
	$(PY) -m pytest -q

check:           ## validate config, contestants and tasks, no model call
	$(PY) -m harness check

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
