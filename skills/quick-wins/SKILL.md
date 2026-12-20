---
name: quick-wins
description: Finds pages ranking just off page 1 (positions 4 to 20) and says exactly what to change, with new titles and metas, internal links and an upside estimate. Use for "low-hanging fruit", striking-distance pages or low CTR pages.
---

# Quick wins (demo)

## Workflow
1. Pull queries and pages from Search Console for the last 28 days (read-only). `scripts/striking_distance.py` does this step from a CSV export.
2. Keep queries at positions 4 to 20 with enough impressions to matter.
3. Tag intent (how-to, product, comparison, trust) and check the page actually answers it.
4. For each page, propose: new title (50 to 60 chars), new meta (140 to 160 chars), one added section or FAQ, 2 to 3 internal links from stronger pages.
5. Estimate extra clicks if the page reached position 3. Label it an **estimate** and state the CTR assumption.
6. Save a dated sheet with a wins log, so results can be checked at 14 and 28 days.

## Rules
- Only confirmed facts in new copy. No invented numbers.
- One job per page, so each page is edited once.
