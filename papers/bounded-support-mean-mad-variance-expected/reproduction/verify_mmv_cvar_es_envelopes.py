#!/usr/bin/env python3
"""Exact rational verification for Version 1.0.1 (Concept DOI: 10.5281/zenodo.24961794):
Bounded-Support Mean--MAD--Variance Expected Shortfall (CVaR) Envelopes.
"""

from fractions import Fraction
from operator import truediv


def fdiv(num, den):
    """Exact rational division without '/' operator."""
    return truediv(Fraction(num), Fraction(den))


def check(cond, msg):
    """Fail-closed invariant check safe under python -O."""
    if not cond:
        raise AssertionError(msg)


def discrete_cvar(pts, alpha):
    """Exact lower-tail ES_alpha^-(Y) = (1/alpha) int_0^alpha F^{-1}(u) du for sorted discrete [(x, p)]."""
    pts_sorted = sorted(pts, key=lambda z: z[0])
    rem = alpha
    total = Fraction(0)
    for x, p in pts_sorted:
        take = min(rem, p)
        total += x * take
        rem -= take
        if rem == 0:
            break
    check(rem == 0, "Total mass < alpha")
    return fdiv(total, alpha)


def discrete_moments(pts):
    mass = sum(p for _, p in pts)
    mu = sum(x * p for x, p in pts)
    d = sum(abs(x - mu) * p for x, p in pts)
    v = sum((x - mu) ** 2 * p for x, p in pts)
    return mass, mu, d, v


def khintchine_shortfall(t, t_pts, mu):
    """Exact E[(t - Y)_+] for Y = mu + U*(T - mu), U ~ Unif[0, 1]."""
    total = Fraction(0)
    for T, q in t_pts:
        a = t - mu
        b = T - mu
        if b == 0:
            val = max(Fraction(0), a)
        elif b > 0:
            if a <= 0:
                val = Fraction(0)
            elif a >= b:
                val = a - fdiv(b, 2)
            else:
                val = fdiv(a * a, 2 * b)
        else:
            c = -b
            if a <= -c:
                val = Fraction(0)
            elif a >= 0:
                val = a + fdiv(c, 2)
            else:
                val = fdiv((a + c) * (a + c), 2 * c)
        total += q * val
    return total


def khintchine_moments(t_pts, mu):
    mass = sum(q for _, q in t_pts)
    mu_t = sum(T * q for T, q in t_pts)
    d = fdiv(1, 2) * sum(abs(T - mu) * q for T, q in t_pts)
    v = fdiv(1, 3) * sum((T - mu) ** 2 * q for T, q in t_pts)
    return mass, mu_t, d, v


def unimodal_cvar_lower_bound(mu, d, alpha):
    """Exact Theorem 3 unimodal lower bound on ES_alpha^-(Y)."""
    thresh = fdiv(d, mu)
    if alpha <= thresh:
        return fdiv(alpha * mu * mu, 2 * d)
    return mu - fdiv(d, 2 * alpha)


def main():
    # Case 1: (mu, d, v) = (1/2, 1/5, 1/16)
    mu1, d1, v1 = fdiv(1, 2), fdiv(1, 5), fdiv(1, 16)

    # 1a. General lower witness at alpha in {1/10, 1/5}: 2-point {0, 5/8} with (1/5, 4/5)
    pts1_low = [(Fraction(0), fdiv(1, 5)), (fdiv(5, 8), fdiv(4, 5))]
    m, mu, d, v = discrete_moments(pts1_low)
    check(m == 1 and mu == mu1 and d == d1 and v == v1, "Case 1 2-pt moments")
    check(discrete_cvar(pts1_low, fdiv(1, 10)) == 0, "Case 1 ES(0.1) = 0")
    check(discrete_cvar(pts1_low, fdiv(1, 5)) == 0, "Case 1 ES(0.2) = 0")

    # 1b. General lower witness at alpha = 1/4 attaining mu - d/(2*alpha) = 1/10:
    # Put mass 1/4 at x = 1/10 (so left shortfall = (1/4)*(4/10) = 1/10 = d/2, left v = (1/4)*(16/100) = 1/25).
    # Remaining mass 3/4 on [1/2, 1] needs right shortfall = 1/10 and right v = 1/16 - 1/25 = 9/400.
    # Use 2 points {1/2, 1} + interior? Let's check 2 points {a_r, b_r} on [1/2, 1] with mass 3/4:
    # Conditional mean of (Y - 1/2) is (1/10)/(3/4) = 2/15, cond 2nd moment is (9/400)/(3/4) = 3/100.
    # Actually {1/2, 29/40} with weights (p_m, p_r): if Y = 1/2 + x_r with prob p_r:
    # p_r * x_r = 2/15, p_r * x_r^2 = 3/100 => x_r = (3/100)/(2/15) = 9/40, p_r = (2/15)/(9/40) = 16/27!
    # Total weights: 1/4 at 1/10, (3/4)*(11/27) = 11/36 at 1/2, (3/4)*(16/27) = 4/9 at 1/2 + 9/40 = 29/40!
    pts1_a25 = [(fdiv(1, 10), fdiv(1, 4)), (fdiv(1, 2), fdiv(11, 36)), (fdiv(29, 40), fdiv(4, 9))]
    m, mu, d, v = discrete_moments(pts1_a25)
    check(m == 1 and mu == mu1 and d == d1 and v == v1, "Case 1 alpha=1/4 3-pt moments")
    es1_gen_a25 = discrete_cvar(pts1_a25, fdiv(1, 4))
    check(es1_gen_a25 == fdiv(1, 10), "Case 1 alpha=1/4 gen min ES = 1/10")

    # 1c. General upper witness for alpha <= 4/5: 2-point {3/8, 1} with (4/5, 1/5)
    pts1_high = [(fdiv(3, 8), fdiv(4, 5)), (Fraction(1), fdiv(1, 5))]
    m, mu, d, v = discrete_moments(pts1_high)
    check(m == 1 and mu == mu1 and d == d1 and v == v1, "Case 1 upper 2-pt moments")
    check(discrete_cvar(pts1_high, fdiv(1, 4)) == fdiv(3, 8), "Case 1 upper ES = 3/8")
    check(discrete_cvar(pts1_high, fdiv(1, 2)) == fdiv(3, 8), "Case 1 upper ES(0.5) = 3/8")

    # 1d. Unimodal lower bound & witness for Case 1:
    # q_0 = d/mu = 2/5 at T=0; remaining mass 3/5 on (1/2, 1] needs E[(T-1/2)_+] = 1/5, E[(T-1/2)_+^2] = 3/16 - 1/10 = 7/80.
    # Cond mean = 1/3, cond 2nd moment = 7/48. Use T in {3/4, 1} or {1/2, 1}?
    # If T in {1/2, t_r} with prob (3/5)*(1-w), (3/5)*w: w*(t_r-1/2) = 1/3, w*(t_r-1/2)^2 = 7/48 => t_r-1/2 = 7/16, w = 16/21!
    # So T in {0, 1/2, 15/16} with weights (2/5, (3/5)*(5/21)=1/7, (3/5)*(16/21)=16/35)!
    t1_uni_low = [(Fraction(0), fdiv(2, 5)), (fdiv(1, 2), fdiv(1, 7)), (fdiv(15, 16), fdiv(16, 35))]
    m, mu_t, d, v = khintchine_moments(t1_uni_low, mu1)
    check(m == 1 and mu_t == mu1 and d == d1 and v == v1, "Case 1 unimodal witness moments")
    for alpha in [fdiv(1, 10), fdiv(1, 5), fdiv(1, 4), fdiv(2, 5), fdiv(1, 2)]:
        lb = unimodal_cvar_lower_bound(mu1, d1, alpha)
        # Verify Rockafellar-Uryasev on t1_uni_low at t* = min(mu1, alpha*mu1^2/d1)
        t_star = min(mu1, fdiv(alpha * mu1 * mu1, d1))
        sf = khintchine_shortfall(t_star, t1_uni_low, mu1)
        es_witness = t_star - fdiv(sf, alpha)
        check(es_witness == lb, "Case 1 unimodal witness attains Theorem 3 bound")
    check(unimodal_cvar_lower_bound(mu1, d1, fdiv(1, 5)) == fdiv(1, 8), "Case 1 uni ES(0.2) = 1/8")
    check(unimodal_cvar_lower_bound(mu1, d1, fdiv(1, 4)) == fdiv(5, 32), "Case 1 uni ES(0.25) = 5/32")
    check(unimodal_cvar_lower_bound(mu1, d1, fdiv(2, 5)) == fdiv(1, 4), "Case 1 boundary alpha=d/mu ES(2/5) = 1/4")
    check(fdiv(unimodal_cvar_lower_bound(mu1, d1, fdiv(1, 4)), es1_gen_a25) == fdiv(25, 16), "25/16x separation")

    # Case 2: (mu, d, v) = (1/2, 1/4, 1/12)
    mu2, d2, v2 = fdiv(1, 2), fdiv(1, 4), fdiv(1, 12)
    pts2_low = [(Fraction(0), fdiv(1, 4)), (fdiv(2, 3), fdiv(3, 4))]
    m, mu, d, v = discrete_moments(pts2_low)
    check(m == 1 and mu == mu2 and d == d2 and v == v2, "Case 2 2-pt moments")
    check(discrete_cvar(pts2_low, fdiv(1, 4)) == 0, "Case 2 gen ES(0.25) = 0")
    pts2_high = [(fdiv(1, 3), fdiv(3, 4)), (Fraction(1), fdiv(1, 4))]
    m, mu, d, v = discrete_moments(pts2_high)
    check(m == 1 and mu == mu2 and d == d2 and v == v2, "Case 2 upper 2-pt moments")
    check(discrete_cvar(pts2_high, fdiv(1, 4)) == fdiv(1, 3), "Case 2 upper ES(0.25) = 1/3")
    check(unimodal_cvar_lower_bound(mu2, d2, fdiv(1, 4)) == fdiv(1, 8), "Case 2 uni ES(0.25) = 1/8")

    # Case 3: Variance-tightened regime where a_2pt > 0: (mu, d, v) = (1/2, 1/5, 9/200)
    # 2-pt {1/5, 13/20} with weights (1/3, 2/3)? Wait: 1/3 * 1/5 + 2/3 * 13/20 = 1/15 + 13/30 = 15/30 = 1/2!
    # d = 1/3*(3/10) + 2/3*(3/20) = 1/10 + 1/10 = 1/5!
    # v = 1/3*(9/100) + 2/3*(9/400) = 3/100 + 3/200 = 9/200!
    mu3, d3, v3 = fdiv(1, 2), fdiv(1, 5), fdiv(9, 200)
    pts3 = [(fdiv(1, 5), fdiv(1, 3)), (fdiv(13, 20), fdiv(2, 3))]
    m, mu, d, v = discrete_moments(pts3)
    check(m == 1 and mu == mu3 and d == d3 and v == v3, "Case 3 2-pt moments")
    check(discrete_cvar(pts3, fdiv(1, 10)) == fdiv(1, 5), "Case 3 ES(0.1) = 1/5 > 0")
    # Also note v3 = 9/200 < 4*d3^2/3 = 4/75 = 16/300 (sub-unimodal: no unimodal law exists!)
    check(v3 < fdiv(4 * d3 * d3, 3), "Case 3 is sub-unimodal")

    print("Case 1 (1/2, 1/5, 1/16): alpha=1/5 gen=0 uni=1/8; alpha=1/4 gen=1/10 uni=5/32 (sep=25/16); sup<=3/8")
    print("Case 2 (1/2, 1/4, 1/12): alpha=1/4 gen=0 uni=1/8; sup<=1/3")
    print("Case 3 (1/2, 1/5, 9/200): sub-unimodal, 2-pt {1/5, 13/20} gives ES(0.1)=1/5 > 0")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
