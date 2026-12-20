---
name: prepublish-checker
description: Checks a finished draft against the reference docs and returns READY or FIX FIRST with a table of exact fixes. Use before any post goes live.
---

# Pre-publish checker (demo)

## Checks
- Every fee, limit and feature matches the product facts doc.
- Compliance rules pass (no "best", "cheapest", "guaranteed"; competitor claims have a dated source).
- Title 50 to 60 characters. Meta description 140 to 160 characters.
- One H1, clear H2s, FAQ answers of 1 to 3 sentences.
- Internal links point to real pages. No broken links.

## Output
`READY` or `FIX FIRST`, then a table: location, problem, exact fix, rule. Never edit the draft silently.
