---
name: technical-seo-audit
description: Technical SEO audit from crawl data. Separates confirmed defects from judgment calls, compares with the last audit and returns a top 10 fix list plus engineering tickets.
---

# Technical SEO audit (demo)

## Workflow
1. Read the latest crawl export (Semrush Site Audit or Screaming Frog) and the previous audit.
2. Group issues: indexability, canonicals, redirects and status codes, sitemap and robots, metadata, structured data, internal links, speed.
3. Mark each as **Confirmed defect** (evidence: URL, status code, tag) or **Judgment call** (explain the trade-off).
4. Rank by pages affected and likely impact on organic traffic.
5. Output a top 10 fix list and one engineering ticket per fix: title, why it matters, URLs affected (count and 5 examples), exact fix, how to verify.

## Rules
- Compare with the last audit: new, fixed, still open.
- No ticket without evidence. Do not report an issue that the crawl did not find.
