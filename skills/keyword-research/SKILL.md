---
name: keyword-research
description: Finds SEO blog topics for a fictional fintech brand and returns a weekly menu of 10 scored topics to pick 5 from. Use when asked what to write about, for topic ideas, a keyword gap, or a content brief.
---

# Keyword research (demo)

## Read first
`reference/product-facts-example.md` and `reference/compliance-rules-example.md`.

## Workflow
1. Pull current rankings and queries from Search Console (read-only).
2. Pull keyword ideas, volume and difficulty from Semrush for 3 to 5 seed topics.
3. Check existing posts for overlap (cannibalization). Skip a topic if a post already targets it.
4. Score each topic: demand, difficulty, closeness to the product, gap versus competitors.
5. Return a menu of 10 topics with intent, volume, difficulty, score and a one-line reason.

## Rules
- Never invent a number. Every figure needs a source and date range.
- Exclude topics on the negative-keyword list.
- The human picks 5 topics. Do not write posts from this skill.
