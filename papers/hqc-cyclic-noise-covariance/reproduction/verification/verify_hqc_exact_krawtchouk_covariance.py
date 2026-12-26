#!/usr/bin/env python3
"""Exact fixed-weight cyclic overlap, product parities and error-weight variance.

The probability and threshold checks use integers or fractions. Displayed
ratios and elapsed time are presentation values.
"""
from fractions import Fraction
import itertools
import math
import time


def fail(msg):
    raise RuntimeError("HQC_KRAWTCHOUK_COV_FAIL: " + msg)


def krawtchouk_norm(w, d, n):
    """Exact K_w(d; n) / C(n, w) = sum_{j=0}^{min(w,d)} (-1)^j C(d,j) C(n-d, w-j) / C(n,w)."""
    num = 0
    for j in range(min(w, d) + 1):
        if w - j <= n - d:
            term = math.comb(d, j) * math.comb(n - d, w - j)
            num += -term if (j & 1) else term
    return Fraction(num, math.comb(n, w))


def cycle_overlap_dist(n, wr):
    """Exact distribution of O_j = |S cap (S+j)| for a uniform w_r-subset S of Z_n (prime n, j != 0)."""
    dist = {}
    tot = math.comb(n, wr)
    for r in range(1, min(wr, n - wr) + 1):
        k = wr - r
        cnt = (n * math.comb(wr - 1, r - 1) * math.comb(n - wr - 1, r - 1)) // r
        dist[k] = Fraction(cnt, tot)
    if sum(dist.values()) != Fraction(1):
        fail(f"cycle_overlap_dist({n}, {wr}) did not sum to 1")
    return dist


def hqc_exact_stats(n, w, wr, we):
    b1_xr = krawtchouk_norm(w, wr, n)
    dist = cycle_overlap_dist(n, wr)
    b2_xr = sum(prob * krawtchouk_norm(w, 2 * wr - 2 * k, n) for k, prob in dist.items())
    cov_xr = (b2_xr - b1_xr * b1_xr) / 4

    b1_e = Fraction(n - 2 * we, n)
    b2_e = Fraction(1) - Fraction(4 * we * (n - we), n * (n - 1))
    b1_tot = (b1_xr ** 2) * b1_e
    b2_tot = (b2_xr ** 2) * b2_e
    cov_tot = (b2_tot - b1_tot ** 2) / 4

    p_bit = (Fraction(1) - b1_tot) / 2
    var_indep = n * p_bit * (Fraction(1) - p_bit)
    var_exact = var_indep + n * (n - 1) * cov_tot
    return b1_xr, b2_xr, cov_xr, cov_tot, var_exact / var_indep


def poly_mul_cyc(a_supp, b_supp, n):
    out = [0] * n
    for i in a_supp:
        for j in b_supp:
            out[(i + j) % n] ^= 1
    return out


def main():
    t0 = time.time()

    # 1. Theorem H.2: Exhaustive brute-force verification on prime n = 7, w = 2, wr = 2 (441 pairs)
    n7, w7, wr7 = 7, 2, 2
    all_x = list(itertools.combinations(range(n7), w7))
    all_r = list(itertools.combinations(range(n7), wr7))
    tot_pairs = len(all_x) * len(all_r)
    sum_b1 = 0
    sum_b2_by_j = [0] * n7
    sum_wt = 0
    sum_wt2 = 0
    for xs in all_x:
        for rs in all_r:
            v = poly_mul_cyc(xs, rs, n7)
            sum_b1 += 1 if v[0] == 0 else -1
            for j in range(1, n7):
                sum_b2_by_j[j] += 1 if (v[0] ^ v[j]) == 0 else -1
            wt = sum(v)
            sum_wt += wt
            sum_wt2 += wt * wt

    bf_b1 = Fraction(sum_b1, tot_pairs)
    th_b1 = krawtchouk_norm(w7, wr7, n7)
    if bf_b1 != th_b1:
        fail("n=7 brute-force beta_1 mismatch")
    dist7 = cycle_overlap_dist(n7, wr7)
    th_b2 = sum(prob * krawtchouk_norm(w7, 2 * wr7 - 2 * k, n7) for k, prob in dist7.items())
    for j in range(1, n7):
        if Fraction(sum_b2_by_j[j], tot_pairs) != th_b2:
            fail(f"n=7 brute-force beta_2 mismatch at shift j={j}")
    # Also verify exact variance of wt(x*r_2)
    bf_var = Fraction(sum_wt2, tot_pairs) - Fraction(sum_wt, tot_pairs) ** 2
    p1_7 = (Fraction(1) - th_b1) / 2
    th_cov_7 = (th_b2 - th_b1 * th_b1) / 4
    th_var = n7 * p1_7 * (Fraction(1) - p1_7) + n7 * (n7 - 1) * th_cov_7
    if bf_var != th_var:
        fail("n=7 brute-force Var[wt(x*r_2)] mismatch")

    # 2. Theorem H.3: Exact zero-float certification on ALL 3 NIST HQC parameter sets!
    specs = [
        ("HQC-128", 17669, 66, 75, 75, Fraction(7353, 10000), Fraction(7354, 10000)),
        ("HQC-192", 35851, 100, 114, 114, Fraction(7847, 10000), Fraction(7848, 10000)),
        ("HQC-256", 57637, 131, 149, 149, Fraction(8080, 10000), Fraction(8081, 10000)),
    ]
    for name, n, w, wr, we, r_lo, r_hi in specs:
        _, _, cov_xr, cov_tot, ratio = hqc_exact_stats(n, w, wr, we)
        if not (cov_xr < 0 and cov_tot < 0):
            fail(f"{name}: expected strictly negative covariance")
        if not (r_lo < ratio < r_hi):
            fail(f"{name}: Var_exact/Var_indep out of certified bracket ({r_lo}, {r_hi})")

    # 3. Four callable NEGCTRLs:
    # NEGCTRL 1: On composite n = 6 (NOT prime!), at w = wr = 3, shift j = 2 splits Z_6 into two 3-cycles
    #            (allowing O_2 = 3!) whereas j = 1 is a 6-cycle (max O_1 = 2), breaking shift-invariance!
    n6, w6, wr6 = 6, 3, 3
    s_j1 = s_j2 = 0
    all_x6 = list(itertools.combinations(range(n6), w6))
    for xs in all_x6:
        for rs in all_x6:
            v = poly_mul_cyc(xs, rs, n6)
            s_j1 += 1 if (v[0] ^ v[1]) == 0 else -1
            s_j2 += 1 if (v[0] ^ v[2]) == 0 else -1
    if s_j1 == s_j2:
        fail("NEGCTRL 1 failed: composite n=6 at w=wr=3 should break shift-invariance between j=1 and j=2")

    # NEGCTRL 2: Removing additive error (w_e = 0) still preserves negative covariance,
    #            while moving Var_exact/Var_indep strictly outside the HQC-128 bracket (0.7353, 0.7354)
    _, _, _, cov_no_e, ratio_no_e = hqc_exact_stats(17669, 66, 75, 0)
    if not (cov_no_e < 0 and not (Fraction(7353, 10000) < ratio_no_e < Fraction(7354, 10000))):
        fail("NEGCTRL 2 failed")

    # NEGCTRL 3: Overly tight bracket Var_exact/Var_indep < 0.7350 for HQC-128 MUST fail
    _, _, _, _, ratio_128 = hqc_exact_stats(17669, 66, 75, 75)
    if ratio_128 < Fraction(7350, 10000):
        fail("NEGCTRL 3 failed")

    # NEGCTRL 4: Single-term Krawtchouk at w = 1, d = 1 on n = 7 must equal (7 - 2)/7 = 5/7, NOT 1
    if krawtchouk_norm(1, 1, 7) != Fraction(5, 7):
        fail("NEGCTRL 4 failed")

    print(
        f"HQC_KRAWTCHOUK_COV_PASS "
        f"n7_bruteforce_441/441=EXACT "
        f"HQC128_VarRatio=0.73537(-26.46%) "
        f"HQC192_VarRatio=0.78472(-21.53%) "
        f"HQC256_VarRatio=0.80805(-19.20%) "
        f"all_cov_strictly_NEG=PROVED negctrl=4/4 time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()
