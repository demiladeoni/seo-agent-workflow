#!/usr/bin/env python3
"""Pre-publish gate for Markdown posts. Prints READY or FIX FIRST and exits 1 on any failure.

Each post starts with a small front matter block:
---
title: ...
meta: ...
---
Checks: title 50-60 chars, meta 140-160 chars, one H1, no em dashes, no banned claims,
no [NEEDS FACT] markers, FAQ answers of 1-3 sentences and at most 60 words.
"""
import re
import sys
from pathlib import Path

BANNED = ["cheapest", "best", "guaranteed", "risk-free"]
EM_DASH = "\u2014"


def parse(text: str):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, m.group(2)


def faq_answers(body: str):
    m = re.search(r"^##\s+FAQ.*?$(.*?)(?=^##\s|\Z)", body, re.S | re.M)
    if not m:
        return []
    out = []
    for block in re.split(r"^###\s+", m.group(1), flags=re.M)[1:]:
        q, _, ans = block.partition("\n")
        out.append((q.strip(), " ".join(ans.split())))
    return out


def check(path: Path):
    fm, body = parse(path.read_text(encoding="utf-8"))
    fails = []
    t, d = fm.get("title", ""), fm.get("meta", "")
    if not 50 <= len(t) <= 60:
        fails.append(f"title is {len(t)} chars (want 50-60)")
    if not 140 <= len(d) <= 160:
        fails.append(f"meta is {len(d)} chars (want 140-160)")
    h1 = len(re.findall(r"^#\s+\S", body, re.M))
    if h1 != 1:
        fails.append(f"{h1} H1 headings (want 1)")
    if EM_DASH in body or EM_DASH in t or EM_DASH in d:
        fails.append("contains an em dash")
    low = (t + " " + d + " " + body).lower()
    for w in BANNED:
       if re.search(r"\b" + re.escape(w) + r"\b", low):
            fails.append(f"banned claim word: '{w.strip()}'")
    if "[needs fact]" in low:
        fails.append("unresolved [NEEDS FACT] marker")
    for q, a in faq_answers(body):
        sentences = len(re.findall(r"[.!?](?:\s|$)", a))
        words = len(a.split())
        if sentences > 3 or words > 60:
            fails.append(f"FAQ answer too long ({sentences} sentences, {words} words): {q}")
    return fails


def main() -> int:
    paths = [Path(p) for p in sys.argv[1:]]
    if not paths:
        print(__doc__)
        return 2
    bad = 0
    for p in paths:
        fails = check(p)
        if fails:
            bad += 1
            print(f"FIX FIRST  {p}")
            for f in fails:
                print(f"   - {f}")
        else:
            print(f"READY      {p}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
