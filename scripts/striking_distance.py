#!/usr/bin/env python3
"""List 'striking distance' queries (positions 4 to 20) from a Search Console CSV export.

Input columns: query,page,clicks,impressions,ctr,position  (ctr as 0.034 or 3.4%)
Output: a ranked table and, with --out, a CSV.

The extra-click figure is an ESTIMATE based on an assumed CTR at position 3 (default 10%).
"""
import argparse
import csv


def to_float(v: str) -> float:
    v = v.strip()
    return float(v[:-1]) / 100 if v.endswith("%") else float(v)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv_file")
    ap.add_argument("--min-impressions", type=int, default=100)
    ap.add_argument("--top3-ctr", type=float, default=0.10, help="assumed CTR at position 3 (estimate)")
    ap.add_argument("--exclude", action="append", default=[], help="skip queries containing this text (e.g. brand)")
    ap.add_argument("--out")
    a = ap.parse_args()

    rows = []
    with open(a.csv_file, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            q = r["query"].strip().lower()
            if any(x.lower() in q for x in a.exclude):
                continue
            pos, imp, ctr = float(r["position"]), int(float(r["impressions"])), to_float(r["ctr"])
            if 4 <= pos <= 20 and imp >= a.min_impressions:
                extra = max(0.0, imp * (a.top3_ctr - ctr))
                rows.append({"query": r["query"], "page": r["page"], "position": round(pos, 1),
                             "impressions": imp, "ctr": round(ctr, 4), "est_extra_clicks": round(extra)})
    rows.sort(key=lambda x: x["est_extra_clicks"], reverse=True)

    print(f"{'query':45} {'pos':>5} {'impr':>7} {'ctr':>7} {'est extra clicks':>17}")
    for r in rows:
        print(f"{r['query'][:45]:45} {r['position']:>5} {r['impressions']:>7} {r['ctr']:>7.2%} {r['est_extra_clicks']:>17}")
    print(f"\n{len(rows)} queries. Extra clicks are estimates (assumes {a.top3_ctr:.0%} CTR at position 3).")
    if a.out and rows:
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
