# How this repo maps to an SEO automation and CRO role

This table shows where each responsibility is demonstrated in the repo, and what is **not** shown here.

| Responsibility | Where it is shown |
|---|---|
| Automate technical SEO: crawl, indexation, Search Console monitoring and alerts | `skills/technical-seo-audit`, `skills/seo-monitor` (CRITICAL, WARNING, INFO alerts with evidence) |
| Schema checks after every release, ranking protection when a site changes | `skills/seo-monitor` (after-release and launch-protection modes), `skills/refresh-and-aeo` (schema drafts) |
| Dashboards from Search Console, GA4 and AI visibility data | `skills/dashboard`, `skills/daily-seo-report`, `skills/refresh-and-aeo` (AI visibility check) |
| Automate page building, pre-publish checks and the refresh queue | `skills/seo-writer`, `skills/prepublish-checker`, `scripts/prepublish_check.py`, `.github/workflows/seo-checks.yml`, `skills/refresh-and-aeo` |
| Decide what to build or test by likely impact | `skills/quick-wins`, `skills/keyword-research`, `skills/weekly-action-plan` (one ranked list, capped per week) |
| Run tests with a hypothesis, sample size before launch, and call inconclusive results | `skills/experiment-planner`, `scripts/sample_size.py` |
| Signup and conversion focus | `skills/cro-analyst` (measurement check first), `skills/site-structure` |
| Scripts, APIs and Python | `scripts/` (three small Python tools, standard library only) |
| AI tools with a human review step | Every skill has approval gates. See `docs/safety-rules.md` |
| Git-based workflow | GitHub Actions workflow that blocks a post that fails the pre-publish checks |

## Not shown in this public repo

- Live connectors (Search Console, GA4, Semrush). The private version uses them, and they hold company data.
- Real analytics and real results. The numbers in `examples/` are fictional.
