#!/usr/bin/env python3
"""Exact rational verifier for all five rows of Table 1 (tab:coupling)."""
from fractions import Fraction
from math import comb
import sys

TABLE1 = [
    ((2, 2), Fraction(1, 3), Fraction(1, 4), Fraction(5, 12)),
    ((2, 3), Fraction(5, 12), Fraction(3, 10), Fraction(7, 10)),
    ((2, 4), Fraction(9, 20), Fraction(3, 10), Fraction(14, 15)),
    ((3, 3), Fraction(1, 6), Fraction(1, 10), Fraction(7, 30)),
    ((3, 4), Fraction(7, 30), Fraction(1, 7), Fraction(2, 5)),
]


def pmf_run_length(a: int, b: int) -> list[Fraction]:
    res = []
    mx = max(a, b)
    for t in range(1, mx + 1):
        p_ge_t = Fraction(comb(a, t) + comb(b, t), comb(a + b, t))
        p_ge_t1 = (
            Fraction(comb(a, t + 1) + comb(b, t + 1), comb(a + b, t + 1))
            if t + 1 <= mx
            else Fraction(0)
        )
        res.append(p_ge_t - p_ge_t1)
    return res


def main() -> int:
    unknown = [arg for arg in sys.argv[1:] if arg != "--negative-check"]
    if unknown:
        print(f"ERROR: unrecognized argument(s): {' '.join(unknown)}", file=sys.stderr)
        return 2
    if "--negative-check" in sys.argv[1:]:
        a, b = 2, 3
        p = pmf_run_length(a, b)
        q = pmf_run_length(a - 1, b + 1)
        m = max(len(p), len(q))
        p += [Fraction(0)] * (m - len(p))
        q += [Fraction(0)] * (m - len(q))
        tv = sum(abs(x - y) for x, y in zip(p, q)) / 2
        pinv = Fraction((b - a + 1) * (a + b), a * b * (b + 1))
        if pinv != tv:
            print(f"NEGATIVE_CHECK_REJECTED: pinv({a},{b})={pinv} != tv={tv}", file=sys.stderr)
            return 1
        print(f"FAIL: expected pinv({a},{b}) != tv", file=sys.stderr)
        return 0
    for (a, b), exp_pinv, exp_tv, exp_ed in TABLE1:
        p = pmf_run_length(a, b)
        q = pmf_run_length(a - 1, b + 1)
        m = max(len(p), len(q))
        p += [Fraction(0)] * (m - len(p))
        q += [Fraction(0)] * (m - len(q))
        tv = sum(abs(x - y) for x, y in zip(p, q)) / 2
        ed = sum((i + 1) * (q[i] - p[i]) for i in range(m))
        pinv = Fraction((b - a + 1) * (a + b), a * b * (b + 1))
        if (pinv, tv, ed) != (exp_pinv, exp_tv, exp_ed):
            print(f"FAIL ({a},{b}): got {(pinv, tv, ed)}, expected {(exp_pinv, exp_tv, exp_ed)}")
            return 1
        if not (pinv > tv):
            print(f"FAIL ({a},{b}): expected pinv > TV, got {pinv} vs {tv}")
            return 1
    print("TABLE1_TV_EXACT_PASS rows=5/5")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
