#!/usr/bin/env python3
"""Exact rational and numerical verification for SELF-24961794-H44 (1.0.0):
Bounded-Support Mean--MAD--Variance Order-Statistic and Sample-Range Envelopes.
"""

from fractions import Fraction


def fdiv(num, den):
    """Exact rational division without '/' operator."""
    return Fraction(num) / Fraction(den) if isinstance(num, int) and isinstance(den, int) else Fraction(num, 1) / Fraction(den, 1)


def check(cond, msg):
    """Fail-closed invariant check safe under python -O."""
    if not cond:
        raise AssertionError(msg)


def discrete_moments_and_order_stats(pts, n):
    """Given [(x, p)] with Fraction values, return (mass, mu, d, v, E[Y_{n:n}], E[Y_{1:n}], E[R_n])."""
    pts_s = sorted(pts, key=lambda z: z[0])
    mass = sum(p for _, p in pts_s)
    mu = sum(x * p for x, p in pts_s)
    d = sum(abs(x - mu) * p for x, p in pts_s)
    v = sum((x - mu) ** 2 * p for x, p in pts_s)

    # Exact E[Y_{n:n}] = 1 - int_0^1 F(x)^n dx = sum_{k} x_k (F(x_k)^n - F(x_{k-1})^n)
    e_max = Fraction(0)
    e_min = Fraction(0)
    cum = Fraction(0)
    for x, p in pts_s:
        f_prev = cum
        f_curr = cum + p
        e_max += x * (f_curr ** n - f_prev ** n)
        s_prev = 1 - f_prev
        s_curr = 1 - f_curr
        e_min += x * (s_prev ** n - s_curr ** n)
        cum = f_curr
    return mass, mu, d, v, e_max, e_min, e_max - e_min


def order_stat_lower_bound(mu, d, n):
    """Exact Theorem 1 lower bound on E[Y_{n:n}]: mu + (d/2) * sum_{k=0}^{n-2} (d/(2*mu))^k."""
    r = fdiv(d, 2 * mu)
    geom = sum(r ** k for k in range(n - 1))
    return mu + fdiv(d, 2) * geom


def order_stat_upper_min_bound(mu, d, n):
    """Exact symmetric upper bound on E[Y_{1:n}]: mu - (d/2) * sum_{k=0}^{n-2} (d/(2*(1-mu)))^k."""
    r = fdiv(d, 2 * (1 - mu))
    geom = sum(r ** k for k in range(n - 1))
    return mu - fdiv(d, 2) * geom


def main():
    # Case 1: (mu, d, v) = (1/2, 1/5, 1/16)
    mu1, d1, v1 = fdiv(1, 2), fdiv(1, 5), fdiv(1, 16)
    pts1 = [(Fraction(0), fdiv(1, 5)), (fdiv(5, 8), fdiv(4, 5))]

    for n in [2, 3, 4]:
        m, mu, d, v, e_max, e_min, e_rng = discrete_moments_and_order_stats(pts1, n)
        check(m == 1 and mu == mu1 and d == d1 and v == v1, "Case 1 moments mismatch")
        lb_max = order_stat_lower_bound(mu1, d1, n)
        check(e_max == lb_max, "Case 1 2-pt witness must attain Theorem 1 lower bound")
        if n == 3:
            check(e_max == fdiv(31, 50), "Case 1 E[Y_{3:3}] = 31/50")
        if n == 4:
            # E[R_4] for {0, 5/8} with (1/5, 4/5): (5/8)*(1 - (1/5)^4 - (4/5)^4) = (5/8)*(368/625) = 46/125
            check(e_rng == fdiv(46, 125), "Case 1 E[R_4] = 46/125")

    # Upper bound on E[R_4] via Cauchy-Schwarz + H41 GMD bound:
    # Delta <= 322/1125 => E[R_4] <= 2*Delta - (1/2)*Delta^2
    delta1_ub = fdiv(322, 1125)
    r4_ub1 = 2 * delta1_ub - fdiv(1, 2) * (delta1_ub ** 2)
    check(r4_ub1 == fdiv(672658, 1265625), "Case 1 R_4 upper bound check")
    check(r4_ub1 > fdiv(46, 125), "Case 1 R_4 upper > lower")

    # Unimodal mixture at Case 1: p*Unif[1/2-h, 1/2+h] + (1-p)*delta_{1/2}, h=15/32, p=64/75
    # Verify Unif[0, 1] at Case 2: (1/2, 1/4, 1/12)
    mu2, d2, v2 = fdiv(1, 2), fdiv(1, 4), fdiv(1, 12)
    pts2 = [(Fraction(0), fdiv(1, 4)), (fdiv(2, 3), fdiv(3, 4))]
    for n in [2, 3, 4]:
        m, mu, d, v, e_max, e_min, e_rng = discrete_moments_and_order_stats(pts2, n)
        check(m == 1 and mu == mu2 and d == d2 and v == v2, "Case 2 moments mismatch")
        check(e_max == order_stat_lower_bound(mu2, d2, n), "Case 2 2-pt attains Theorem 1")
        # Unimodal unique law Unif[0, 1] has E[Y_{n:n}] = n/(n+1), E[R_n] = (n-1)/(n+1)
        uni_max = fdiv(n, n + 1)
        uni_rng = fdiv(n - 1, n + 1)
        check(uni_max > e_max, "Case 2 unimodal > general lower bound")
        if n == 3:
            check(e_max == fdiv(21, 32) and uni_max == fdiv(3, 4), "Case 2 n=3 values")
            check(fdiv(uni_max, e_max) == fdiv(8, 7), "Case 2 n=3 ratio 8/7")
        if n == 4:
            check(e_rng == fdiv(29, 64) and uni_rng == fdiv(3, 5), "Case 2 n=4 range values")
            check(fdiv(uni_rng, e_rng) == fdiv(192, 145), "Case 2 n=4 range ratio 192/145")

    # Symmetric upper bound on E[Y_{1:3}] at Case 1 using {3/8, 1} with weights (4/5, 1/5)
    pts1_sym = [(fdiv(3, 8), fdiv(4, 5)), (Fraction(1), fdiv(1, 5))]
    m, mu, d, v, e_max_s, e_min_s, _ = discrete_moments_and_order_stats(pts1_sym, 3)
    check(m == 1 and mu == mu1 and d == d1 and v == v1, "Case 1 sym moments")
    check(e_min_s == order_stat_upper_min_bound(mu1, d1, 3) and e_min_s == fdiv(19, 50), "Case 1 E[Y_{1:3}] <= 19/50")

    # Case 3: Asymmetric (mu, d, v) = (1/3, 1/5, 1/15)
    # 2-pt {0, 5/6} with weights (3/5, 2/5): mu = 2/6 = 1/3, d = 3/5*(1/3) + 2/5*(1/2) = 2/5? Wait:
    # Wait: if {0, b} with weights (p, 1-p) has mu=1/3, d=1/5: p*mu = d/2 = 1/10 => p = 3/10, 1-p = 7/10!
    # Then b = (1/3)/(7/10) = 10/21, v = (3/10)*(1/9) + (7/10)*(10/21 - 1/3)^2 = 1/30 + (7/10)*(1/7)^2 = 1/30 + 1/70 = 1/21!
    mu3, d3, v3 = fdiv(1, 3), fdiv(1, 5), fdiv(1, 21)
    pts3 = [(Fraction(0), fdiv(3, 10)), (fdiv(10, 21), fdiv(7, 10))]
    m, mu, d, v, e_max3, _, _ = discrete_moments_and_order_stats(pts3, 3)
    check(m == 1 and mu == mu3 and d == d3 and v == v3, "Case 3 moments")
    check(e_max3 == order_stat_lower_bound(mu3, d3, 3) and e_max3 == fdiv(139, 300), "Case 3 E[Y_{3:3}] = 139/300")

    print("Case 1 (1/2, 1/5, 1/16): E[Y_{3:3}] >= 31/50, E[Y_{1:3}] <= 19/50, E[R_4] in [46/125, 672658/1265625]")
    print("Case 2 (1/2, 1/4, 1/12): E[Y_{3:3}] >= 21/32 vs uni 3/4 (8/7x), E[R_4] >= 29/64 vs uni 3/5 (192/145x)")
    print("Case 3 (1/3, 1/5, 1/21): E[Y_{3:3}] >= 139/300")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
