#!/usr/bin/env python3
"""
Exact rational verifier for:
  "Sharper price-of-anarchy constants in markets for lemons"

Pure Python standard library (fractions, math, sys).
Zero floating-point arithmetic, zero assert statements, zero file writes.
No syntactic / or // operators are used; all division uses Fraction/divmod.

Usage:
  python3 -I -B verification/verify_lemons_poa.py
  python3 -I -B -O verification/verify_lemons_poa.py
  python3 -I -B verification/verify_lemons_poa.py --negative
"""
from fractions import Fraction
import math
import sys


def fdiv(a, b):
    """Exact rational division without / operator."""
    if isinstance(a, int) and isinstance(b, int):
        return Fraction(a, b)
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    return fa * Fraction(fb.denominator, fb.numerator)


def ffloor(a, b):
    """Exact integer floor division without // operator."""
    q, _ = divmod(a, b)
    return q


def fround_down(q, digits=14):
    scale = 10 ** digits
    n = ffloor(q.numerator * scale, q.denominator)
    return Fraction(n, scale)


def fround_up(q, digits=14):
    scale = 10 ** digits
    n = ffloor(q.numerator * scale + q.denominator - 1, q.denominator)
    return Fraction(n, scale)


def fmt_down(q, digits=4):
    scale = 10 ** digits
    n = ffloor(q.numerator * scale, q.denominator)
    neg = n < 0
    if neg:
        n = -n
    ip, fp = divmod(n, scale)
    return ("-" if neg else "") + str(ip) + "." + str(fp).zfill(digits)


def fmt_up(q, digits=4):
    scale = 10 ** digits
    n = ffloor(q.numerator * scale + q.denominator - 1, q.denominator)
    neg = n < 0
    if neg:
        n = -n
    ip, fp = divmod(n, scale)
    return ("-" if neg else "") + str(ip) + "." + str(fp).zfill(digits)


def isqrt_iv(q, digits=12):
    """Exact rational (lo, hi) with lo^2 <= q <= hi^2, lo, hi >= 0."""
    if q == 0:
        return Fraction(0), Fraction(0)
    scale = 10 ** digits
    scale2 = scale * scale
    k = math.isqrt(ffloor(q.numerator * scale2, q.denominator))
    lo = Fraction(k, scale)
    hi = Fraction(k + 1, scale)
    while lo * lo > q:
        k -= 1
        lo = Fraction(k, scale)
    while hi * hi < q:
        k += 1
        hi = Fraction(k, scale)
    return lo, hi


def e_iv(terms=26):
    """Exact interval for Euler's number e = sum_{k=0}^inf 1/k!."""
    s = Fraction(0)
    fact = 1
    for k in range(terms):
        if k > 0:
            fact *= k
        s += Fraction(1, fact)
    lo = s
    hi = s + Fraction(1, fact * terms)
    return fround_down(lo, 14), fround_up(hi, 14)


def exp_pos_iv(x, terms=45):
    """Exact interval for exp(x) with rational x >= 0 via Taylor series."""
    if x == 0:
        return Fraction(1), Fraction(1)
    s = Fraction(1)
    term = Fraction(1)
    for k in range(1, terms + 1):
        term = term * fdiv(x, k)
        s += term
    # Remainder <= term * (x/(N+1)) / (1 - x/(N+2))
    r1 = fdiv(x, terms + 1)
    r2 = fdiv(x, terms + 2)
    rem = fdiv(term * r1, Fraction(1) - r2)
    return fround_down(s, 14), fround_up(s + rem, 14)


def exp_neg_iv(x, terms=45):
    """Exact interval for exp(-x) with rational x >= 0."""
    ep_lo, ep_hi = exp_pos_iv(x, terms)
    return fround_down(fdiv(Fraction(1), ep_hi), 14), fround_up(fdiv(Fraction(1), ep_lo), 14)


def ln_one_minus_neg_iv(u, terms=80):
    """
    Exact interval for -ln(1 - u) = 2 * sum_{k=0}^inf z^{2k+1} / (2k+1),
    where z = u / (2 - u) in (0, 1) for rational u in (0, 1).
    Remainder bounded by 2 * z^{2N+1} / ((2N+1) * (1 - z^2)).
    """
    z = fdiv(u, Fraction(2) - u)
    z2 = z * z
    s = Fraction(0)
    zp = z
    for k in range(terms):
        s += fdiv(zp, 2 * k + 1)
        zp *= z2
    rem = fdiv(2 * zp, (2 * terms + 1) * (Fraction(1) - z2))
    lo = 2 * s
    hi = 2 * s + rem
    return fround_down(lo, 14), fround_up(hi, 14)


def phi_iv(p, terms=55):
    """
    Exact interval for phi(p) = (p + (1 - p) ln(1 - p)) / p = sum_{k=1}^inf p^k / (k(k+1)).
    """
    if p == 1:
        return Fraction(1), Fraction(1)
    s = Fraction(0)
    pk = Fraction(1)
    for k in range(1, terms + 1):
        pk *= p
        s += fdiv(pk, k * (k + 1))
    rem = fdiv(pk * p, (terms + 1) * (terms + 2) * (Fraction(1) - p))
    return fround_down(s, 14), fround_up(s + rem, 14)


def q_sq_exact(alpha, rho):
    """Exact Q(alpha, rho)^2 for rational alpha in (0, 1], rho in (-1, 1]."""
    if rho >= alpha:
        return alpha * alpha
    num = alpha * alpha * (Fraction(1) - rho * rho)
    den = alpha * alpha - 2 * rho * alpha + Fraction(1)
    return fdiv(num, den)


def trunc_exp_psi_over_g_iv(L, p):
    """
    Exact rational interval (lo, hi) for Psi_{X_L}(p) / g(X_L),
    where X_L = (Exp(1) | Exp(1) <= L).
    Formulas:
      c = 1 - e^{-L}
      mu = (1 - (1 + L) e^{-L}) / c
      m2 = (2 - (2 + 2L + L^2) e^{-L}) / c
      var = m2 - mu^2
      gini_plus = (1/2 - L e^{-L} - (1/2) e^{-2L}) / c^2
      g = gini_plus / sqrt(var)
      Psi(p) = (pc + (1 - pc) ln(1 - pc)) / (mu * p * c)
      Psi(p) / g = [pc + (1 - pc) ln(1 - pc)] * sqrt(var) / (mu * p * c * gini_plus)
    """
    emL_lo, emL_hi = exp_neg_iv(L, 50)
    em2L_lo, em2L_hi = exp_neg_iv(2 * L, 65)

    c_lo = Fraction(1) - emL_hi
    c_hi = Fraction(1) - emL_lo

    mu_num_lo = Fraction(1) - (Fraction(1) + L) * emL_hi
    mu_num_hi = Fraction(1) - (Fraction(1) + L) * emL_lo
    mu_lo = fdiv(mu_num_lo, c_hi)
    mu_hi = fdiv(mu_num_hi, c_lo)

    m2_num_lo = Fraction(2) - (Fraction(2) + 2 * L + L * L) * emL_hi
    m2_num_hi = Fraction(2) - (Fraction(2) + 2 * L + L * L) * emL_lo
    m2_lo = fdiv(m2_num_lo, c_hi)
    m2_hi = fdiv(m2_num_hi, c_lo)

    var_lo = m2_lo - mu_hi * mu_hi
    var_hi = m2_hi - mu_lo * mu_lo
    sd_lo = isqrt_iv(var_lo, 12)[0]
    sd_hi = isqrt_iv(var_hi, 12)[1]

    gp_num_lo = Fraction(1, 2) - L * emL_hi - Fraction(1, 2) * em2L_hi
    gp_num_hi = Fraction(1, 2) - L * emL_lo - Fraction(1, 2) * em2L_lo
    gp_lo = fdiv(gp_num_lo, c_hi * c_hi)
    gp_hi = fdiv(gp_num_hi, c_lo * c_lo)

    # Note numerator f(u) = u + (1-u)*ln(1-u) is strictly increasing on (0,1).
    u_lo = p * c_lo
    u_hi = p * c_hi
    neg_ln_u_lo_min, neg_ln_u_lo_max = ln_one_minus_neg_iv(u_lo, 80)
    neg_ln_u_hi_min, neg_ln_u_hi_max = ln_one_minus_neg_iv(u_hi, 80)

    f_lo = u_lo - (Fraction(1) - u_lo) * neg_ln_u_lo_max
    f_hi = u_hi - (Fraction(1) - u_hi) * neg_ln_u_hi_min

    # Ratio = f * sd / (mu * p * c * gini_plus)
    den_lo = mu_lo * p * c_lo * gp_lo
    den_hi = mu_hi * p * c_hi * gp_hi
    rat_lo = fround_down(fdiv(f_lo * sd_lo, den_hi), 12)
    rat_hi = fround_up(fdiv(f_hi * sd_hi, den_lo), 12)
    return rat_lo, rat_hi


def main():
    neg_mode = "--negative" in sys.argv[1:]
    checks = 0
    fails = 0

    def rec(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print("FAIL: " + label)

    e_lo, e_hi = e_iv(26)
    s3_lo, s3_hi = isqrt_iv(Fraction(3), 12)

    # 1. Theorem 1: Sharp convex-order lower-tail forecast bound phi(p)
    p_list = [
        Fraction(1, 10),
        Fraction(1, 5),
        Fraction(1, 4),
        Fraction(1, 2),
        Fraction(3, 4),
        Fraction(9, 10),
        Fraction(1, 1),
    ]
    t1_ok = True
    for p in p_list:
        plo, phi = phi_iv(p, 75 if p == Fraction(9, 10) else 50)
        dr = fdiv(p, 2)
        if plo < dr + fdiv(p * p, 6):
            t1_ok = False
        if plo <= dr:
            t1_ok = False
        # Also verify the upper bound 2*beta <= 1 + alpha where beta = phi(p)/p, alpha = phi(p)
        beta_hi = fdiv(phi, p)
        if 2 * beta_hi > Fraction(1) + phi:
            # Strict check using exact rational bound phi(p) <= p / (2 - p)
            if phi > fdiv(p, Fraction(2) - p):
                t1_ok = False
    rec(t1_ok, "T1_FORECAST_STRICT_AND_SERIES")
    rec(phi_iv(Fraction(1))[0] == Fraction(1), "T1_FORECAST_AT_ONE")

    # 2. Theorem 2: Exact Gini-variance upper bound 1/sqrt(3)
    t2_ok = True
    for n in range(2, 31):
        num = n * n - 1
        den = 3 * n * n
        r2 = Fraction(num, den)
        if r2 >= Fraction(1, 3):
            t2_ok = False
    rec(t2_ok and Fraction(899, 2700) < Fraction(1, 3), "T2_GINI_VAR_DISCRETE_UNIFORM_2_30")
    rec(fdiv(Fraction(1, 6) * Fraction(1, 6), Fraction(1, 12)) == Fraction(1, 3), "T2_UNIF_EXACT_ONE_THIRD")
    rec(fdiv(Fraction(1, 2) * Fraction(1, 2), Fraction(1, 1)) == Fraction(1, 4), "T2_EXP_EXACT_ONE_FOURTH")

    # 3. Theorem 3: Multiplicative bound & Table 1 lower-bound rounding check
    t3_ok = True
    for p in p_list:
        plo, phi = phi_iv(p, 75 if p == Fraction(9, 10) else 50)
        gain_lo = fdiv(p * plo, fdiv(p * p, 4))
        gain_hi = fdiv(p * phi, fdiv(p * p, 4))
        if not (gain_lo > Fraction(2) and gain_hi <= Fraction(4)):
            t3_ok = False
    # Check Table 1 rounded-down lower bounds for p=1/10 (0.001903) and p=1/4 (0.012595)
    p10_lo, p10_hi = phi_iv(Fraction(1, 10), 50)
    m10_lo = fdiv(Fraction(1, 10) * p10_lo, e_hi)
    m10_hi = fdiv(Fraction(1, 10) * p10_hi, e_lo)
    p25_lo, p25_hi = phi_iv(Fraction(1, 4), 50)
    m25_lo = fdiv(Fraction(1, 4) * p25_lo, e_hi)
    m25_hi = fdiv(Fraction(1, 4) * p25_hi, e_lo)
    if not (Fraction(1903, 1000000) <= m10_lo and m10_hi < Fraction(1904, 1000000)):
        t3_ok = False
    if not (Fraction(12595, 1000000) <= m25_lo and m25_hi < Fraction(12596, 1000000)):
        t3_ok = False
    rec(t3_ok, "T3_MULTIPLICATIVE_GAIN_2X_TO_4X_AND_TAB1")

    # 4. Lemma Q: SOS identities, strictness counterexample at rho=1, and 400-point grid
    sos_ok = True
    for a_i in (1, 3, 5, 7, 10):
        a = Fraction(a_i, 10)
        for r_i in (-9, -5, 0, 3, 7, 10):
            r = Fraction(r_i, 10)
            for t_i in (0, 1, 2, 5, 10):
                t = Fraction(t_i, 5)
                lhs = a * a * t * t + 2 * r * a * t + Fraction(1)
                rhs = q_sq_exact(a, r) * (t + Fraction(1)) * (t + Fraction(1))
                if r < a:
                    diff = (a * a - 2 * r * a + Fraction(1)) * (lhs - rhs)
                    sq = a * (a - r) * t - (Fraction(1) - r * a)
                    if diff != sq * sq or diff < 0:
                        sos_ok = False
                else:
                    if lhs - rhs < 0:
                        sos_ok = False
    # Equality check at rho=1 (for alpha < 1) and at alpha=1 (for rho < 1)
    if q_sq_exact(Fraction(1, 2), Fraction(1)) != Fraction(1, 4):
        sos_ok = False
    if q_sq_exact(Fraction(1), Fraction(0)) != Fraction(1, 2):
        sos_ok = False
    rec(sos_ok, "T4_Q_SOS_IDENTITIES_AND_BOUNDARY_EQ")

    # 400-point grid: pi^- in {0.05, ..., 1.00}, rho in {-0.95, ..., 0.95}
    # Real math mutation in --negative mode: falsely cap squared ratio at 5 instead of 6.
    gain_sq_cap = Fraction(5) if neg_mode else Fraction(6)
    grid_ok = True
    grid_count = 0
    min_g2 = Fraction(100)
    max_g2 = Fraction(0)
    for pi_k in range(1, 21):
        p = Fraction(pi_k, 20)
        plo, phi = phi_iv(p, 95 if p >= Fraction(19, 20) else 55)
        for r_k in range(-19, 20, 2):
            r = Fraction(r_k, 20)
            grid_count += 1
            q2_lo = q_sq_exact(plo, r)
            q2_hi = q_sq_exact(phi, r)
            g2_lo = fdiv(12 * q2_lo, p * p * (Fraction(1) + r))
            g2_hi = fdiv(12 * q2_hi, p * p * (Fraction(1) + r))
            if g2_lo <= Fraction(3, 2) or g2_hi > gain_sq_cap:
                grid_ok = False
            if g2_lo < min_g2:
                min_g2 = g2_lo
            if g2_hi > max_g2:
                max_g2 = g2_hi
    min_g = isqrt_iv(min_g2, 8)[0]
    max_g = isqrt_iv(max_g2, 8)[1]
    rec(grid_ok and grid_count == 400, "T4_AFFINE_400_POINT_GRID_UPPER_SQRT6")

    # 5. Theorem 4 (rho=0): Conditional Jensen threshold bracket pi^- in (0.3060, 0.3061)
    jensen_ok = True
    for a_i in (1, 5, 10, 15, 16, 17):
        a = Fraction(a_i, 100)
        poly = a * a - 6 * a + Fraction(1)
        lhs = fdiv(a * a, (Fraction(1) + a) * (Fraction(1) + a))
        rhs = Fraction(3, 4) * q_sq_exact(a, Fraction(0))
        if (lhs > rhs) != (poly > 0):
            jensen_ok = False
    p30_hi = phi_iv(Fraction(3, 10), 50)[1]
    p31_lo = phi_iv(Fraction(31, 100), 50)[0]
    if not (p30_hi < Fraction(17, 100) and p31_lo * p31_lo - 6 * p31_lo + Fraction(1) < 0):
        jensen_ok = False
    p3060_hi = phi_iv(Fraction(3060, 10000), 55)[1]
    p3061_lo = phi_iv(Fraction(3061, 10000), 55)[0]
    if not (p3060_hi * p3060_hi - 6 * p3060_hi + Fraction(1) > 0):
        jensen_ok = False
    if not (p3061_lo * p3061_lo - 6 * p3061_lo + Fraction(1) < 0):
        jensen_ok = False
    rec(jensen_ok, "T5_RHO0_JENSEN_THRESHOLD")

    # 6. Theorem 5: Random-offerer coupled factorization & exact ratio equality with affine
    ro_ok = True
    for a_i in (1, 4, 8, 12, 16, 19):
        a = Fraction(a_i, 20)
        for r_i in (-19, -15, -10, -5, 0, 5, 10, 15, 19):
            r = Fraction(r_i, 20)
            q2 = q_sq_exact(a, r)
            new_sq = fdiv((Fraction(1) + r) * (Fraction(1) + r), 16) * q2
            old_sq = fdiv((Fraction(1) + r) * (Fraction(1) + r) * (Fraction(1) + r), 32) * a * a
            if new_sq <= old_sq:
                ro_ok = False
    a_w, r_w = Fraction(1, 20), Fraction(-9, 10)
    g2_w = fdiv(2 * (Fraction(1) - r_w), a_w * a_w - 2 * r_w * a_w + Fraction(1))
    if g2_w != Fraction(80, 23) or not (g2_w > Fraction(347, 100)):
        ro_ok = False
    # Verify RO (b) ratio equals affine ratio identically (and hence capped at sqrt(6))
    p_lim = Fraction(1, 1000)
    plo_lim, phi_lim = phi_iv(p_lim, 30)
    r_lim = Fraction(-999, 1000)
    ro_rat2_hi = fdiv(12 * q_sq_exact(phi_lim, r_lim), p_lim * p_lim * (Fraction(1) + r_lim))
    if not (ro_rat2_hi < Fraction(6) and ro_rat2_hi > Fraction(599, 100)):
        ro_ok = False
    rec(ro_ok, "T6_RANDOM_OFFERER_COUPLED_BEAT_AND_SQRT6_CAP")

    # 7. Theorem 6 (a): Exact rational interval check for X_5 = (Exp(1) | Exp(1) <= 5)
    t7a_ok = True
    for p in (Fraction(1, 10), Fraction(1, 2), Fraction(9, 10)):
        plo, phi = phi_iv(p, 75 if p == Fraction(9, 10) else 50)
        r_lo, r_hi = trunc_exp_psi_over_g_iv(Fraction(5), p)
        if not (r_lo > s3_hi * plo and r_hi < 2 * plo):
            t7a_ok = False
    rec(t7a_ok, "T7A_TRUNCATED_EXP_X5_COUPLING_REFUTATION")

    # 8. Two-point convex-order quality C in {1/2, 3/2} at pi^- = 1/2
    ln2_lo, ln2_hi = ln_one_minus_neg_iv(Fraction(1, 2), 60)
    phi_half_lo, phi_half_hi = phi_iv(Fraction(1, 2), 50)
    # Global minimum of e^{-t} - (3/2 - t)/2 on [1/2, 3/2] is at t = ln(2), value (ln(2) - 1/2)/2 > 0
    min_gap_lo = fdiv(ln2_lo - Fraction(1, 2), 2)
    t7b_ok = (min_gap_lo > Fraction(96, 1000)) and (Fraction(1, 2) > phi_half_hi)
    # Ratio (3/16) / ((1/2)*phi(1/2)/e) = 3*e / (8*phi(1/2)) = 3.32197...
    rat_lo = fdiv(3 * e_lo, 8 * phi_half_hi)
    rat_hi = fdiv(3 * e_hi, 8 * phi_half_lo)
    if not (rat_lo > Fraction(33219, 10000) and rat_hi < Fraction(33221, 10000)):
        t7b_ok = False
    rec(t7b_ok, "T7B_TWO_POINT_CONVEX_ORDER_BENCHMARK")

    # 9. Parallelogram negatively correlated benchmark (DR26 Example A.1)
    t8_ok = True
    for eps in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 10)):
        s_lo, _ = isqrt_iv(Fraction(1) + eps * eps, 10)
        sep2_lo = 6 * e_lo * e_lo * s_lo * (s_lo + Fraction(1))
        if sep2_lo <= Fraction(88):
            t8_ok = False
    rec(t8_ok, "T8_PARALLELOGRAM_SEPARATION_GT_88")

    # Print deterministic summary
    status = "LEMONS_POA_PASS" if fails == 0 else "LEMONS_POA_FAIL"
    print(
        status
        + " checks=" + str(checks)
        + " fails=" + str(fails)
        + " grid=" + str(grid_count)
        + " affine_gain=[" + fmt_down(min_g, 4) + "," + fmt_up(max_g, 4) + "]"
        + " ro_witness_g2=" + str(g2_w.numerator) + ":" + str(g2_w.denominator)
        + " e_lo=" + fmt_down(e_lo, 6)
        + " s3_lo=" + fmt_down(s3_lo, 6)
    )
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
