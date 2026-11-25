# Contributing

```bash
make install     # pinned dev dependencies (pytest, ruff)
make ci          # what CI runs: ruff lint + format check, tests, offline data check
make format      # apply ruff fixes and formatting
```

- **Tests stay offline.** No test calls `claude`, OpenRouter or the network: the runner and the judges take an injectable `call`, and fixtures build a local git repo. A change of behaviour comes with a test.
- **`harness/` stays generic.** Nothing in it may name a PM concept or a contestant. Tasks, rubrics, contestants and settings are data (`tasks/`, `contestants.yaml`, `config.yaml`).
- **Protocol files are frozen per edition.** Briefs, rubrics, judge prompts, thresholds and `contestants.yaml` are committed before an edition's full run and not edited after seeing its results (PRD §5.6, §5.8). A change applies to the next edition.
- **Smoke runs are not results.** Editions named `smoke*` are git-ignored.
- Optional: `pre-commit install` runs the same ruff checks on each commit.
