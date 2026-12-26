#!/usr/bin/env python3
"""Exact rational verification for Version 1.0.3 (Record DOI: 10.5281/zenodo.25322834):
Bounded-Support Mean--MAD--Variance Gini Mean Difference Envelopes.
Pure fractions.Fraction arithmetic (zero floats, zero asserts, dual-mode identical).
"""

from fractions import Fraction
import sys


def check(cond, msg):
    """Fail-closed invariant check safe under python -O."""
    if not cond:
        raise ValueError(msg)


def discrete_moments_and_gmd(pts):
    """Given list of (x, p) with Fraction values, return (mass, mu, d, v, delta)."""
    mass = sum((p for _, p in pts), Fraction(0))
    mu = sum((x * p for x, p in pts), Fraction(0))
    d = sum((abs(x - mu) * p for x, p in pts), Fraction(0))
    v = sum(((x - mu) ** 2 * p for x, p in pts), Fraction(0))
    delta = Fraction(0)
    for x1, p1 in pts:
        for x2, p2 in pts:
            delta += abs(x1 - x2) * p1 * p2
    return mass, mu, d, v, delta


def khintchine_kernel(t1, t2, mu):
    """Exact E[|U*(t1-mu) - U'*(t2-mu)|] for independent U, U' ~ Unif[0, 1]."""
    a = t1 - mu
    b = t2 - mu
    if a * b <= 0:
        return Fraction(1, 2) * (abs(a) + abs(b))
    m = min(abs(a), abs(b))
    M = max(abs(a), abs(b))
    if M == 0:
        return Fraction(0)
    return Fraction(1, 2) * (M - m) + (m * m) / (3 * M)


def khintchine_moments_and_gmd(t_pts, mu):
    """Given Khintchine mixing law T in [0,1] as [(t, q)], compute (mass, mu_t, d, v, delta)."""
    mass = sum((q for _, q in t_pts), Fraction(0))
    if mass != 1 or any(t < 0 or t > 1 or q < 0 for t, q in t_pts):
        raise ValueError("Invalid mixing law")
    mu_t = sum((t * q for t, q in t_pts), Fraction(0))
    if mu_t != mu:
        raise ValueError("The mixture must be centered at its mode")
    d = Fraction(1, 2) * sum((abs(t - mu) * q for t, q in t_pts), Fraction(0))
    v = Fraction(1, 3) * sum(((t - mu) ** 2 * q for t, q in t_pts), Fraction(0))
    delta = Fraction(0)
    for t1, q1 in t_pts:
        for t2, q2 in t_pts:
            delta += q1 * q2 * khintchine_kernel(t1, t2, mu)
    return mass, mu_t, d, v, delta


def khintchine_cdf_integral_gmd(t_pts, mu):
    """Independent piecewise-linear CDF tail-integral verification of GMD = 2d - 2*int(H_+^2 + H_-^2)."""
    mass = sum((q for _, q in t_pts), Fraction(0))
    if mass != 1 or any(t < 0 or t > 1 or q < 0 for t, q in t_pts):
        raise ValueError("Invalid mixing law")
    mu_t = sum((t * q for t, q in t_pts), Fraction(0))
    if mu_t != mu:
        raise ValueError("The mixture must be centered at its mode")
    d = Fraction(1, 2) * sum((abs(t - mu) * q for t, q in t_pts), Fraction(0))
    v = Fraction(1, 3) * sum(((t - mu) ** 2 * q for t, q in t_pts), Fraction(0))
    squared = Fraction(0)
    for sign in (-1, 1):
        side = [(sign * (t - mu), q) for t, q in t_pts if sign * (t - mu) > 0]
        knots = [Fraction(0)] + sorted({reach for reach, _ in side})
        for left, right in zip(knots, knots[1:]):
            a = sum((q * max(Fraction(0), 1 - left / reach) for reach, q in side), Fraction(0))
            b = sum((q * max(Fraction(0), 1 - right / reach) for reach, q in side), Fraction(0))
            squared += (right - left) * (a * a + a * b + b * b) / 3
    return d, v, 2 * d - 2 * squared


def main():
    # 1. Case A: (mu, d, v) = (1/2, 1/5, 1/16)
    mu_a = Fraction(1, 2)
    d_a = Fraction(1, 5)
    v_a = Fraction(1, 16)

    # 1a. General lower bound witness: 2-point {0, 5/8} with weights (1/5, 4/5)
    pts_a_low = [(Fraction(0), Fraction(1, 5)), (Fraction(5, 8), Fraction(4, 5))]
    m, mu, d, v, delta = discrete_moments_and_gmd(pts_a_low)
    check(m == 1 and mu == mu_a and d == d_a and v == v_a, "Case A 2-pt moments mismatch")
    check(delta == d_a, "Case A 2-pt GMD must equal d")

    # 1b. Global & Unimodal upper bound witness: p*Unif[mu-h, mu+h] + (1-p)*delta_mu
    h_a = (3 * v_a) / (2 * d_a)
    p_a = (4 * d_a * d_a) / (3 * v_a)
    check(h_a == Fraction(15, 32) and p_a == Fraction(64, 75), "Case A unimodal maximizer params")
    t_a_max = [
        (mu_a - h_a, p_a / 2),
        (mu_a, 1 - p_a),
        (mu_a + h_a, p_a / 2),
    ]
    m, mu_t, d, v, delta_max_a = khintchine_moments_and_gmd(t_a_max, mu_a)
    d_i, v_i, delta_max_a_cdf = khintchine_cdf_integral_gmd(t_a_max, mu_a)
    check(m == 1 and mu_t == mu_a and d == d_a and v == v_a, "Case A unimodal max moments mismatch")
    check(d_i == d_a and v_i == v_a and delta_max_a_cdf == delta_max_a, "Case A max CDF integral mismatch")
    expected_sup_a = 2 * d_a - (8 * (d_a ** 3)) / (9 * v_a)
    check(delta_max_a == expected_sup_a and expected_sup_a == Fraction(322, 1125), "Case A sup GMD formula")

    # 1c. Feasible unimodal witness (upper bound on inf_U): T in {0, 3/8, 1}, weights (1/3, 4/15, 2/5)
    t_a_wit = [(Fraction(0), Fraction(1, 3)), (Fraction(3, 8), Fraction(4, 15)), (Fraction(1), Fraction(2, 5))]
    m, mu_t, d, v, delta_wit_ua = khintchine_moments_and_gmd(t_a_wit, mu_a)
    d_iw, v_iw, delta_wit_ua_cdf = khintchine_cdf_integral_gmd(t_a_wit, mu_a)
    check(m == 1 and mu_t == mu_a and d == d_a and v == v_a, "Case A unimodal witness moments mismatch")
    check(d_iw == d_a and v_iw == v_a and delta_wit_ua_cdf == delta_wit_ua, "Case A witness CDF integral mismatch")
    check(delta_wit_ua == Fraction(17, 60), "Case A unimodal witness GMD must be 17/60")

    # 1d. Independent universal unimodal lower bound 4d/3 = 4/15 and reach obstruction in Case A
    uni_floor_a = Fraction(4, 3) * d_a
    check(uni_floor_a == Fraction(4, 15), "Case A 4d/3 floor must be 4/15")
    check(uni_floor_a < delta_wit_ua, "Strict ordering 4/15 < 17/60")
    # Equality requires reaches a, b > 0 with a+b = 3v/d = 15/16 and ab = d(a+b) = 3/16.
    # Discriminant: (a+b)^2 - 4ab = 225/256 - 192/256 = 33/256.
    # Larger reach is (15 + sqrt(33))/32 > 1/2 iff sqrt(33) > 1 iff 33 > 1.
    s_ab = (3 * v_a) / d_a
    p_ab = d_a * s_ab
    disc = s_ab * s_ab - 4 * p_ab
    check(s_ab == Fraction(15, 16) and p_ab == Fraction(3, 16) and disc == Fraction(33, 256), "Case A reach quadratic")
    check(33 > 1, "Larger reach (15 + sqrt(33))/32 strictly exceeds 1/2")

    # Separation & range compression interval bounds for Case A:
    # inf_U in (4/15, 17/60], so separation in (4/3, 17/12] and compression in (97/22, 388/13]
    sep_low_lo = uni_floor_a / d_a
    sep_low_hi = delta_wit_ua / d_a
    check(sep_low_lo == Fraction(4, 3) and sep_low_hi == Fraction(17, 12), "Case A lower separation interval")
    width_gen_a = delta_max_a - d_a
    width_uni_lo = delta_max_a - delta_wit_ua
    width_uni_hi = delta_max_a - uni_floor_a
    check(width_gen_a == Fraction(97, 1125), "Case A general width")
    check(width_uni_lo == Fraction(13, 4500) and width_uni_hi == Fraction(22, 1125), "Case A uni width bounds")
    comp_lo = width_gen_a / width_uni_hi
    comp_hi = width_gen_a / width_uni_lo
    check(comp_lo == Fraction(97, 22) and comp_hi == Fraction(388, 13), "Case A compression bounds")

    # 2. Case B: (mu, d, v) = (1/2, 1/4, 1/12) — equality attained at 4d/3 = 1/3
    mu_b = Fraction(1, 2)
    d_b = Fraction(1, 4)
    v_b = Fraction(1, 12)
    pts_b_low = [(Fraction(0), Fraction(1, 4)), (Fraction(2, 3), Fraction(3, 4))]
    m, mu, d, v, delta_b_low = discrete_moments_and_gmd(pts_b_low)
    check(m == 1 and mu == mu_b and d == d_b and v == v_b and delta_b_low == d_b, "Case B 2-pt check")
    t_b_uni = [(Fraction(0), Fraction(1, 2)), (Fraction(1), Fraction(1, 2))]
    m, mu_t, d, v, delta_b_uni = khintchine_moments_and_gmd(t_b_uni, mu_b)
    d_ib, v_ib, delta_b_uni_cdf = khintchine_cdf_integral_gmd(t_b_uni, mu_b)
    check(m == 1 and mu_t == mu_b and d == d_b and v == v_b, "Case B Unif[0,1] moments")
    check(delta_b_uni == Fraction(1, 3) and delta_b_uni == Fraction(4, 3) * d_b, "Case B attains 4d/3")
    check(d_ib == d_b and v_ib == v_b and delta_b_uni_cdf == delta_b_uni, "Case B CDF integral mismatch")
    check(delta_b_uni / delta_b_low == Fraction(4, 3), "Case B unimodal separation 4/3")

    # 3. Case C: Sub-unimodal bimodal regime (mu, d, v) = (1/2, 1/4, 7/100)
    d_c = Fraction(1, 4)
    v_c = Fraction(7, 100)
    h_c = Fraction(2, 5)
    c_c = Fraction(1, 10)
    check((c_c + h_c) / 2 == d_c, "Case C MAD check")
    check((h_c * h_c + h_c * c_c + c_c * c_c) / 3 == v_c, "Case C variance check")
    delta_c_max = c_c + Fraction(2, 3) * (h_c - c_c)
    check(delta_c_max == Fraction(3, 10), "Case C exact bimodal GMD must be 3/10")

    # 4. Case D: Unimodal boundary law (mu, d, v) = (1/2, 3/20, 1/20)
    mu_d = Fraction(1, 2)
    d_d = Fraction(3, 20)
    v_d = Fraction(1, 20)
    t_d_uni = [(Fraction(0), Fraction(3, 10)), (Fraction(1, 2), Fraction(2, 5)), (Fraction(1), Fraction(3, 10))]
    m, mu_t, d, v, delta_d_uni = khintchine_moments_and_gmd(t_d_uni, mu_d)
    d_id, v_id, delta_d_uni_cdf = khintchine_cdf_integral_gmd(t_d_uni, mu_d)
    check(m == 1 and mu_t == mu_d and d == d_d and v == v_d and delta_d_uni == Fraction(6, 25), "Case D unimodal check")
    check(d_id == d_d and v_id == v_d and delta_d_uni_cdf == delta_d_uni, "Case D CDF integral mismatch")
    pts_d_low = [(Fraction(0), Fraction(3, 20)), (Fraction(4, 7), Fraction(49, 60)), (Fraction(1), Fraction(1, 30))]
    m_dl, mu_dl, d_dl, v_dl, delta_d_low = discrete_moments_and_gmd(pts_d_low)
    check(m_dl == 1 and mu_dl == mu_d and d_dl == d_d and v_dl == v_d, "Case D 3-pt witness moments mismatch")
    check(delta_d_low == Fraction(13, 75), "Case D 3-pt witness GMD must be 13/75")
    sep_d_lo = delta_d_uni / delta_d_low
    check(sep_d_lo == Fraction(18, 13), "Case D lower-bound separation ratio must be 18/13")

    # 5. Degenerate sub-unimodal endpoint v = d^2 at (mu, d, v) = (1/2, 1/5, 1/25)
    pts_deg = [(Fraction(3, 10), Fraction(1, 2)), (Fraction(7, 10), Fraction(1, 2))]
    m_deg, mu_deg, d_deg, v_deg, delta_deg = discrete_moments_and_gmd(pts_deg)
    check(m_deg == 1 and mu_deg == Fraction(1, 2) and d_deg == Fraction(1, 5), "Degenerate endpoint mu/d")
    check(v_deg == d_deg * d_deg and delta_deg == d_deg, "Degenerate v=d^2 gives Delta=d")

    # 6. Algebraic dual certificate check outside support for Case A
    x_test = Fraction(1, 100)
    check(mu_a - x_test > h_a, "x_test below support")
    rhs_slope = 2 * (1 - p_a) + (2 * p_a) / h_a * (mu_a - x_test)
    check(2 < rhs_slope, "Dual inequality outside support")

    # 7. Negative control: reject noncentered Khintchine mixing law
    neg_rejected = False
    try:
        khintchine_cdf_integral_gmd(
            [(Fraction(3, 8), Fraction(1, 2)), (Fraction(3, 4), Fraction(1, 2))],
            Fraction(1, 2),
        )
    except ValueError as err:
        check(str(err) == "The mixture must be centered at its mode", "Unexpected error message")
        neg_rejected = True
    check(neg_rejected, "Noncentered mixing law must be rejected")

    print("Case A (1/2, 1/5, 1/16): gen=[%s, %s], inf_U in (%s, %s], sup_U=%s, sep in (%s, %s], comp in (%s, %s]" % (
        d_a, delta_max_a, uni_floor_a, delta_wit_ua, delta_max_a, sep_low_lo, sep_low_hi, comp_lo, comp_hi))
    print("Case B (1/2, 1/4, 1/12): gen_low=%s, uni_unique=%s (=4d/3), sep=%s" % (
        delta_b_low, delta_b_uni, delta_b_uni / delta_b_low))
    print("Case C (1/2, 1/4, 7/100): sub-unimodal bimodal max=%s" % (delta_c_max,))
    print("Case D (1/2, 3/20, 1/20): gen_low<=%s (witness 13/75), unimodal unique=%s, sep>=%s" % (delta_d_low, delta_d_uni, sep_d_lo))
    print("Degenerate (1/2, 1/5, 1/25): two-atom GMD=%s (=d)" % (delta_deg,))
    print("NEG_CONTROL=REJECTED")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
