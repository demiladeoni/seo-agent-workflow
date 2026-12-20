#!/usr/bin/env python3
"""Sample size for a two-variant conversion test (two-proportion z-test).

Set this BEFORE launching a test, together with the stopping rule.

Example:
  python3 scripts/sample_size.py --baseline 0.02 --mde 0.20 --daily-visitors 1500
  (2% baseline rate, detect a 20% relative lift, 1500 visitors/day across both variants)
"""
import argparse
import math
from statistics import NormalDist


def per_variant(baseline: float, mde_rel: float, alpha: float = 0.05, power: float = 0.80) -> int:
    p1 = baseline
    p2 = baseline * (1 + mde_rel)
    if not (0 < p1 < 1 and 0 < p2 < 1):
        raise ValueError("baseline and baseline*(1+mde) must be between 0 and 1")
    z_a = NormalDist().inv_cdf(1 - alpha / 2)
    z_b = NormalDist().inv_cdf(power)
    p_bar = (p1 + p2) / 2
    top = (z_a * math.sqrt(2 * p_bar * (1 - p_bar)) + z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(top / (p2 - p1) ** 2)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--baseline", type=float, required=True, help="current conversion rate, e.g. 0.02")
    ap.add_argument("--mde", type=float, required=True, help="smallest relative lift worth detecting, e.g. 0.20")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--power", type=float, default=0.80)
    ap.add_argument("--daily-visitors", type=float, help="visitors per day entering the test (all variants)")
    a = ap.parse_args()
    n = per_variant(a.baseline, a.mde, a.alpha, a.power)
    print(f"Per variant: {n:,} visitors")
    print(f"Total (2 variants): {2 * n:,} visitors")
    if a.daily_visitors:
        days = math.ceil(2 * n / a.daily_visitors)
        print(f"At {a.daily_visitors:,.0f} visitors/day: about {days} days. Run full weeks, and do not stop early.")
    print("Decision rule: if the result is inside the noise at the planned sample, call it INCONCLUSIVE.")


if __name__ == "__main__":
    main()
