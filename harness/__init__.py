"""Generic harness: run skill repos against a no-skill baseline through `claude plugin eval`,
judge the answers blind, and summarise. Nothing here is specific to product management or to
one repo: the benchmark's data (tasks, contestants, config) lives outside this package.

Derived from the evaluation scripts of the author's ai-pm-skills repo, made generic.
"""

__version__ = "0.1.0"
