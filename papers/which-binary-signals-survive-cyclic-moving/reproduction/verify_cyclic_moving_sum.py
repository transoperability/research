"""Exact-rational and combinatorial verification for:
'Which Binary Signals Survive a Cyclic Moving Average?
 A gcd Criterion and Its Worst Collisions'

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


def theoretical_image_size(n, w):
    d = gcd(n, w)
    m = n // d
    p = (1 << m) - 1
    return (p ** (d - 1)) * (p + d)


def theoretical_unique_count(n, w):
    d = gcd(n, w)
    m = n // d
    p = (1 << m) - 1
    q = (1 << m) - 2
    return 2 * (p ** d) - (q ** d)


def theoretical_max_fiber(n, w):
    d = gcd(n, w)
    return comb(d, d // 2)


def theoretical_fiber_histogram(n, w):
    d = gcd(n, w)
    m = n // d
    q = (1 << m) - 2
    hist = Counter()
    for s in range(d + 1):
        ways_s = comb(d, s) * (q ** (d - s))
        for a in range(s + 1):
            hist[comb(s, a)] += ways_s
    return hist


def telescoping_inverse_coprime(y, w):
    """Exact O(N) rational/integer inversion of H_{N,W} when gcd(N, W) = 1."""
    n = len(y)
    if gcd(n, w) != 1:
        raise ValueError("telescoping_inverse_coprime requires gcd(N, W) = 1")
    diffs = [0] * n
    cur = 0
    for r in range(1, n):
        idx = ((r - 1) * w) % n
        cur += y[(idx + 1) % n] - y[idx]
        diffs[(r * w) % n] = cur
    total_x = Fraction(sum(y), w)
    x0 = (total_x - sum(diffs)) / Fraction(n, 1)
    return tuple(x0 + diffs[i] for i in range(n))


def run_verification(negative=False):
    failures = []

    def check(cond, label):
        if not cond:
            failures.append(label)

    # ------------------------------------------------------------------
    # Suite 1: Exhaustive enumeration for all 55 pairs (2 <= W < N <= 12)
    # ------------------------------------------------------------------
    pair_count = 0
    coprime_count = 0
    colliding_count = 0
    table = {}
    for n in range(3, 13):
        for w in range(2, n):
            d = gcd(n, w)
            fib = Counter(
                cyclic_window_sum(x, w) for x in product((0, 1), repeat=n)
            )
            im_bf = len(fib)
            max_bf = max(fib.values())
            uniq_bf = sum(1 for v in fib.values() if v == 1)
            hist_bf = Counter(fib.values())

            im_th = theoretical_image_size(n, w)
            max_th = theoretical_max_fiber(n, w)
            uniq_th = theoretical_unique_count(n, w)
            hist_th = theoretical_fiber_histogram(n, w)

            check(im_bf == im_th, f"S1:im_mismatch({n},{w})")
            check(max_bf == max_th, f"S1:max_mismatch({n},{w})")
            check(uniq_bf == uniq_th, f"S1:uniq_mismatch({n},{w})")
            check(hist_bf == hist_th, f"S1:hist_mismatch({n},{w})")
            check((max_bf > 1) == (d > 1), f"S1:gcd_criterion({n},{w})")

            table[(n, w)] = (1 << n, im_bf, uniq_bf, max_bf, hist_bf)
            pair_count += 1
            if d == 1:
                coprime_count += 1
            else:
                colliding_count += 1

    check(pair_count == 55, "S1:pair_count_55")

    # ------------------------------------------------------------------
    # Suite 2: Exact O(N) telescoping inverse for all coprime pairs N <= 10
    # ------------------------------------------------------------------
    inv_pairs = 0
    inv_vectors = 0
    for n in range(3, 11):
        for w in range(2, n):
            if gcd(n, w) != 1:
                continue
            inv_pairs += 1
            for x in product((0, 1), repeat=n):
                y = cyclic_window_sum(x, w)
                x_rec = telescoping_inverse_coprime(y, w)
                if x_rec != tuple(Fraction(v, 1) for v in x):
                    failures.append(f"S2:inv_fail({n},{w},{x})")
                    break
                inv_vectors += 1

    # ------------------------------------------------------------------
    # Suite 3: Canonical table rows, Bayes bounds, and w-independence
    # ------------------------------------------------------------------
    canonical_expected = {
        (4, 2): (16, 15, 14, 2, Fraction(1, 2), Fraction(1, 16)),
        (5, 2): (32, 32, 32, 1, Fraction(0, 1), Fraction(0, 1)),
        (6, 2): (64, 63, 62, 2, Fraction(1, 2), Fraction(1, 64)),
        (6, 3): (64, 54, 46, 3, Fraction(2, 3), Fraction(5, 32)),
        (8, 4): (256, 189, 146, 6, Fraction(5, 6), Fraction(67, 256)),
        (9, 3): (512, 490, 470, 3, Fraction(2, 3), Fraction(11, 256)),
        (10, 5): (1024, 648, 454, 10, Fraction(9, 10), Fraction(47, 128)),
        (12, 4): (4096, 3773, 3506, 6, Fraction(5, 6), Fraction(323, 4096)),
        (12, 6): (4096, 2187, 1394, 20, Fraction(19, 20), Fraction(1909, 4096)),
    }
    for (n, w), (total_in, im, un, mf, emax, eglob) in canonical_expected.items():
        got_tot, got_im, got_un, got_mf, _ = table[(n, w)]
        got_emax = Fraction(got_mf - 1, got_mf)
        got_eglob = Fraction(got_tot - got_im, got_tot)
        check(
            (got_tot, got_im, got_un, got_mf, got_emax, got_eglob)
            == (total_in, im, un, mf, emax, eglob),
            f"S3:canonical({n},{w})",
        )

    # w-independence: same (d, m) gives identical full fiber histogram
    check(table[(12, 4)][4] == table[(12, 8)][4], "S3:w_indep_12_4_vs_8")
    for w_alt in (4, 6, 8):
        check(table[(10, 2)][4] == table[(10, w_alt)][4], f"S3:w_indep_10_2_vs_{w_alt}")

    # ------------------------------------------------------------------
    # Suite 4: Exact regime dichotomy (d=2 vs half-window m=2)
    # ------------------------------------------------------------------
    d2_errors = []
    for m in range(2, 7):
        n = 2 * m
        im = theoretical_image_size(n, 2)
        eglob = Fraction((1 << n) - im, 1 << n)
        check(eglob == Fraction(1, 1 << n), f"S4:d2_exact({n},2)")
        d2_errors.append(str(eglob))

    half_errors = []
    for d in range(2, 7):
        n = 2 * d
        im = theoretical_image_size(n, d)
        eglob = Fraction((1 << n) - im, 1 << n)
        formula = Fraction(1, 1) - Fraction((3 ** (d - 1)) * (d + 3), 4 ** d)
        check(eglob == formula, f"S4:half_exact({n},{d})")
        half_errors.append(str(eglob))

    # ------------------------------------------------------------------
    # Adversarial negative controls (--negative)
    # ------------------------------------------------------------------
    if negative:
        traps_triggered = 0
        # Trap 1: Demand a collision at coprime (5, 2)
        if not (table[(5, 2)][1] < 32):
            traps_triggered += 1
        # Trap 2: Demand max fiber 2 at (6, 3) (true value is 3)
        if not (table[(6, 3)][3] == 2):
            traps_triggered += 1
        # Trap 3: Demand E_global(8, 2) > 1/256 (true value is exactly 1/256)
        eg_8_2 = Fraction(256 - theoretical_image_size(8, 2), 256)
        if not (eg_8_2 > Fraction(1, 256)):
            traps_triggered += 1
        # Trap 4: Demand telescoping inverse fails at (7, 3) on (1,0,1,1,0,0,1)
        x_probe = (1, 0, 1, 1, 0, 0, 1)
        rec = telescoping_inverse_coprime(cyclic_window_sum(x_probe, 3), 3)
        if not (rec != tuple(Fraction(v, 1) for v in x_probe)):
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

    hist_12_6 = sorted(table[(12, 6)][4].items())
    print("VERIFICATION_STATUS: PASS")
    print(
        f"SUITE1_EXHAUSTIVE: pairs={pair_count} coprime={coprime_count} "
        f"colliding={colliding_count} exact_hist_matches=55/55"
    )
    print(
        f"SUITE2_INVERSION: coprime_pairs_N<=10={inv_pairs} "
        f"exact_reconstructions={inv_vectors}"
    )
    print(
        "SUITE3_CANONICAL: (4,2)=15/16_max2 (5,2)=32/32_max1 "
        "(6,3)=54/64_max3 (12,6)=2187/4096_max20 w_indep=OK"
    )
    print(
        f"SUITE4_REGIMES: d2_Eglob={d2_errors} half_Eglob={half_errors} "
        f"hist_12_6={hist_12_6}"
    )
    return 0


def main():
    negative = "--negative" in sys.argv[1:]
    sys.exit(run_verification(negative=negative))


if __name__ == "__main__":
    main()
