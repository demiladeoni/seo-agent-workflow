---
name: experiment-planner
description: Plans and reads simple SEO and CRO tests and keeps an experiment log. Modes: design a test, read a finished test (keep, revert or inconclusive), log rows.
---

# Experiment planner (demo)

## Design a test
- **Hypothesis:** "If we change X on pages Y, then metric Z will move by at least D, because R."
- **Metric and guardrail:** primary metric (for example CTR or signup rate) and a guardrail (for example clicks must not fall).
- **Sample size and duration set before launch:** use `scripts/sample_size.py`. SEO tests use test and control page groups of similar traffic.
- **Decision rule written in advance:** keep, revert or inconclusive, and the thresholds for each.

## Read a test
Compare equal date ranges against the control. If the interval includes zero or the sample was too small, the answer is **inconclusive**. Say what the result does and does not prove.

## Log
Every test gets a row: date, pages, change, hypothesis, metric, baseline, result, decision.
