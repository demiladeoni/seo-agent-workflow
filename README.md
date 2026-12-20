# SEO Agent Workflow (demo with a fictional brand)

A human-in-the-loop workflow that uses Claude skills, Search Console, GA4 and Semrush to run an SEO blog: weekly topic menu, outline approval, drafting, pre-publish checks, one weekly action plan, and monitoring. I also set up GA4 event tracking with Google Tag Manager. That work is separate from this repo.

> **Important note.** I built the real version of this workflow for a fintech employer. It uses private product facts, compliance rules, competitor research and live analytics, so **it is not published here**. This repo shows the same structure using a **fictional fintech brand and made-up data only**.

## The idea in one picture

```mermaid
flowchart LR
  A[Mon: keyword research skill gives a menu of 10 topics] --> B[Human picks 5]
  B --> C[Tue: writer skill drafts outlines]
  C --> D{Human approves outlines}
  D --> E[Wed-Thu: writer drafts posts]
  E --> F[Pre-publish checker: READY or FIX FIRST]
  F --> G{Human fact-checks and publishes}
  G --> H[Fri: monitor skill checks results]
  H --> I[Weekly action plan: one list, one owner per task]
  I --> A
```

## What is in this repo

| Folder | What it holds |
|---|---|
| `skills/` | 15 example skills, each with a `SKILL.md`: keyword research, SEO writer, pre-publish checker, SEO monitor, weekly action plan, daily SEO report, quick wins, refresh and AEO, technical SEO audit, site structure, CRO analyst, experiment planner, dashboard, backlink analyst, repurposer |
| `scripts/` | Three small Python tools (standard library only): pre-publish gate, striking-distance finder, test sample-size calculator |
| `.github/workflows/` | A GitHub Actions workflow that runs the pre-publish gate and the scripts on every push |
| `content/` | A sample post that passes the gate |
| `reference/` | Example reference docs the skills read every run (fake facts and rules for a fictional fintech brand) |
| `examples/` | Example outputs with fake numbers: a topic menu and a weekly plan |
| `docs/` | The weekly rhythm, the safety rules, and a map from a typical SEO automation role to the parts of this repo |

## Design choices

1. **Human approval gates.** Nothing is published without a person approving the outline and fact-checking the draft.
2. **One weekly plan.** Every skill's findings are merged into one list, one job per page, with an owner for each task (the agent, the marketer, engineering, or a team lead).
3. **Facts live in reference docs, not in prompts.** Skills read approved facts and rules from a private folder each run, so a fact is corrected in one place.
4. **Read-only analytics.** Search Console, GA4 and Semrush are only read. The only writes are approved CMS edits, one page at a time, logged with before and after text.
5. **No invented numbers.** Every figure needs a source and a date range, and estimates are labelled.
6. **Evidence over opinion.** Wins are checked 14 and 28 days later against a baseline and labelled "indicative, not proof".

## Safety

See [docs/safety-rules.md](docs/safety-rules.md). No company data, credentials or real analytics belong in this repo.

## Status

Demo structure, 15 example skills and 3 working scripts. The numbers in `examples/` are fictional.

## Try the scripts

```bash
python3 scripts/prepublish_check.py content/sample-post.md
python3 scripts/sample_size.py --baseline 0.02 --mde 0.20 --daily-visitors 1500
python3 scripts/striking_distance.py examples/gsc-export-example.csv --exclude "brandname"
```
