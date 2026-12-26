"""Exact-rational and combinatorial verification for:
'Exact Fiber Polytopes, Interior Unique Recovery, and Central q-Nomial
 Collisions for q-ary Cyclic Moving Sums'

Standard library only (collections, fractions, itertools, math, sys).
Zero floating-point arithmetic, zero assert statements, read-and-print only.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd
import sys


def cyclic_window_sum(x, w):
    n = len(x)
    return tuple(sum(x[(i + j) % n] for j in range(w)) for i in range(n))


def central_qnomial(d, q):
    """Exact central q-nomial coefficient [t^{floor(d*(q-1)/2)}] (1+t+...+t^{q-1})^d."""
    t_mid = (d * (q - 1)) // 2
    val = 0
    for j in range(t_mid // q + 1):
        term = comb(d, j) * comb(t_mid - q * j + d - 1, d - 1)
        if j % 2 == 1:
            val -= term
        else:
            val += term
    return val


def theoretical_image_size_q(n, w, q):
    d = gcd(n, w)
    m = n // d
    zq = (q ** m) - ((q - 1) ** m)
    return (zq ** (d - 1)) * ((q ** m) + (d - 1) * ((q - 1) ** m))


def theoretical_unique_count_q(n, w, q):
    d = gcd(n, w)
    m = n // d
    zq = (q ** m) - ((q - 1) ** m)
    bq = (q ** m) - 2 * ((q - 1) ** m) + ((q - 2) ** m)
    interior = d * ((q - 2) ** m) * (bq ** (d - 1))
    return 2 * (zq ** d) - (bq ** d) + interior, interior


def theoretical_fiber_histogram_q(n, w, q):
    """Exact fiber-size histogram via slack-vector Laurent product enumeration."""
    d = gcd(n, w)
    m = n // d
    # Number of zero-grounded patterns on m coords with exact slack s in 0..q-1:
    # slack s means max(x_tilde) = (q - 1) - s = k.
    # For k = 0: 1 pattern (all zeros). For k >= 1: (k+1)^m - 2*k^m + (k-1)^m.
    slack_counts = []
    for s in range(q):
        k = (q - 1) - s
        if k == 0:
            cnt = 1
        else:
            cnt = ((k + 1) ** m) - 2 * (k ** m) + ((k - 1) ** m)
        slack_counts.append(cnt)

    hist = Counter()
    for s_vec in product(range(q), repeat=d):
        ways = 1
        for s in s_vec:
            ways *= slack_counts[s]
        if ways == 0:
            continue
        # Polynomial product prod_{r} (1 + t + ... + t^{s_r})
        poly = [1]
        for s in s_vec:
            nxt = [0] * (len(poly) + s)
            for idx, coef in enumerate(poly):
                for step in range(s + 1):
                    nxt[idx + step] += coef
            poly = nxt
        for coef in poly:
            hist[coef] += ways
    return hist


def run_verification(negative=False):
    failures = []

    def check(cond, label):
        if not cond:
            failures.append(label)

    # ------------------------------------------------------------------
    # Suite 1: Exhaustive enumeration across 16 (q, N, W) cases
    # ------------------------------------------------------------------
    cases = [
        (2, 4, 2), (2, 6, 3), (2, 8, 4),
        (3, 4, 2), (3, 5, 2), (3, 6, 2), (3, 6, 3), (3, 8, 4), (3, 9, 3),
        (4, 4, 2), (4, 5, 2), (4, 6, 2), (4, 6, 3),
        (5, 4, 2), (5, 5, 2), (5, 6, 3),
    ]
    results = {}
    for q, n, w in cases:
        d = gcd(n, w)
        fib = Counter(
            cyclic_window_sum(x, w) for x in product(range(q), repeat=n)
        )
        im_bf = len(fib)
        uniq_bf = sum(1 for v in fib.values() if v == 1)
        max_bf = max(fib.values())
        hist_bf = Counter(fib.values())

        im_th = theoretical_image_size_q(n, w, q)
        uniq_th, interior_th = theoretical_unique_count_q(n, w, q)
        max_th = central_qnomial(d, q)
        hist_th = theoretical_fiber_histogram_q(n, w, q)

        check(im_bf == im_th, f"S1:im({q},{n},{w})")
        check(uniq_bf == uniq_th, f"S1:uniq({q},{n},{w})")
        check(max_bf == max_th, f"S1:max({q},{n},{w})")
        check(hist_bf == hist_th, f"S1:hist({q},{n},{w})")
        check((max_bf > 1) == (d > 1), f"S1:gcd({q},{n},{w})")

        results[(q, n, w)] = (q ** n, im_bf, uniq_bf, interior_th, max_bf, hist_bf)

    # ------------------------------------------------------------------
    # Suite 2: Interior uniquely recoverable witness check (q >= 3)
    # ------------------------------------------------------------------
    # At (q=3, N=4, W=2): exactly 4 interior uniquely recoverable inputs
    # (1,0,1,2), (1,2,1,0), (0,1,2,1), (2,1,0,1)
    check(results[(3, 4, 2)][3] == 4, "S2:interior_3_4_2")
    check(results[(3, 6, 3)][3] == 12, "S2:interior_3_6_3")
    check(results[(4, 4, 2)][3] == 16, "S2:interior_4_4_2")
    check(results[(2, 6, 3)][3] == 0, "S2:binary_zero_interior")

    # Explicit witness verification for (3, 4, 2)
    interior_witnesses = [
        (1, 0, 1, 2), (1, 2, 1, 0), (0, 1, 2, 1), (2, 1, 0, 1)
    ]
    fib_342 = Counter(cyclic_window_sum(x, 2) for x in product(range(3), repeat=4))
    for xw in interior_witnesses:
        check(fib_342[cyclic_window_sum(xw, 2)] == 1, f"S2:witness_uniq({xw})")
        # Confirm xw neither touches 0 on both residue classes nor touches 2 on both
        r0 = (xw[0], xw[2])
        r1 = (xw[1], xw[3])
        check(not (0 in r0 and 0 in r1), f"S2:not_zero_grounded({xw})")
        check(not (2 in r0 and 2 in r1), f"S2:not_top_grounded({xw})")

    # ------------------------------------------------------------------
    # Suite 3: Exact d=2 power law E_global = (1 - 1/q)^N & d=3 formula
    # ------------------------------------------------------------------
    d2_checks = []
    for q in (2, 3, 4, 5):
        for m in (2, 3):
            n = 2 * m
            im = theoretical_image_size_q(n, 2, q)
            eglob = Fraction((q ** n) - im, q ** n)
            expected = Fraction(q - 1, q) ** n
            check(eglob == expected, f"S3:d2_law({q},{n})")
            emax = Fraction(central_qnomial(2, q) - 1, central_qnomial(2, q))
            check(emax == Fraction(q - 1, q), f"S3:d2_emax({q})")
        d2_checks.append(f"q={q}:(1-1/{q})^N")

    # Exact d=3 central q-nomial closed form: floor((3*q^2 + 1) / 4)
    d3_vals = []
    for q in range(2, 11):
        cq = central_qnomial(3, q)
        check(cq == (3 * q * q + 1) // 4, f"S3:d3_closed_form(q={q})")
        d3_vals.append(cq)

    # ------------------------------------------------------------------
    # Suite 4: w-independence for q = 3 at (N=6, W=2 vs W=4)
    # ------------------------------------------------------------------
    fib_362 = Counter(cyclic_window_sum(x, 2) for x in product(range(3), repeat=6))
    fib_364 = Counter(cyclic_window_sum(x, 4) for x in product(range(3), repeat=6))
    check(Counter(fib_362.values()) == Counter(fib_364.values()), "S4:w_indep_q3_6_2_vs_4")

    # ------------------------------------------------------------------
    # Adversarial negative controls (--negative)
    # ------------------------------------------------------------------
    if negative:
        traps_triggered = 0
        # Trap 1: Ignore interior unique signals at (3, 4, 2) (claiming 46 instead of 50)
        if not (results[(3, 4, 2)][2] == 46):
            traps_triggered += 1
        # Trap 2: Claim central trinomial at (3, 6, 3) is 6 instead of 7
        if not (results[(3, 6, 3)][4] == 6):
            traps_triggered += 1
        # Trap 3: Claim coprime (4, 5, 2) has collisions
        if not (results[(4, 5, 2)][1] < 1024):
            traps_triggered += 1
        # Trap 4: Claim d=2 error at (q=3, N=4) equals 1/81 (binary-like) instead of 16/81
        eg_342 = Fraction(81 - results[(3, 4, 2)][1], 81)
        if not (eg_342 == Fraction(1, 81)):
            traps_triggered += 1

        if traps_triggered == 4:
            print("NEGATIVE_CONTROL: all 4 adversarial traps triggered as expected")
            return 2
        print(f"NEGATIVE_CONTROL_ERROR: only {traps_triggered}/4 traps triggered")
        return 1

    if failures:
        print("VERIFICATION_STATUS: FAIL")
        for item in failures:
            print(f"FAIL: {item}")
        return 1

    hist_363 = sorted(results[(3, 6, 3)][5].items())
    print("VERIFICATION_STATUS: PASS")
    print(f"SUITE1_EXHAUSTIVE: cases={len(cases)} exact_hist_matches={len(cases)}/{len(cases)}")
    print(
        f"SUITE2_INTERIOR: (3,4,2)_int=4 (3,6,3)_int=12 (4,4,2)_int=16 "
        f"binary_int=0 witnesses=4/4"
    )
    print(f"SUITE3_LAWS: d2={d2_checks} d3_central_q2..10={d3_vals}")
    print(f"SUITE4_HIST_AND_WINDEP: w_indep_q3_6_2_vs_4=OK hist_3_6_3={hist_363}")
    return 0


def main():
    negative = "--negative" in sys.argv[1:]
    sys.exit(run_verification(negative=negative))


if __name__ == "__main__":
    main()
