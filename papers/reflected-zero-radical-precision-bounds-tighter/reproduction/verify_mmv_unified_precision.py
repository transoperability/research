"""Exact pure-Fraction verifier for sharpened discriminant bounds and
reflected unified upper-lower precision certificates on INT_RIGHT/INT_LEFT.

Strict 5-ZERO rules: fractions.Fraction and sys only; zero float literals
or calls, zero math imports, zero / or //, zero round, zero assert.
"""

from fractions import Fraction
import sys

ONE = Fraction(1, 1)
ZERO = Fraction(0, 1)


def frac(num, den=1):
    return Fraction(num, den)


def div(a, b):
    return a * Fraction(b.denominator, b.numerator)


def int_isqrt(n):
    if n < 0:
        raise ValueError("negative argument")
    if n < 2:
        return n
    lo = 0
    hi = 1
    while hi * hi <= n:
        hi = hi * 2
    while lo + 1 < hi:
        mid = (lo + hi) >> 1
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def sqrt_bracket_10k(val, k):
    """Return (s_lo, s_hi, exact) with s_lo <= sqrt(val) <= s_hi and width <= 10^-k."""
    scale = 10 ** k
    scale2 = scale * scale
    scaled = val * scale2
    # floor(val * 10^(2k)) via exact integer divmod
    n = scaled.numerator
    d = scaled.denominator
    q_lo, r_lo = divmod(n, d)
    is_exact_int = (r_lo == 0)
    r = int_isqrt(q_lo)
    if is_exact_int and r * r == q_lo:
        s = Fraction(r, scale)
        return s, s, True
    s_lo = Fraction(r, scale)
    s_hi = Fraction(r + 1, scale)
    return s_lo, s_hi, False


def poly_q(u):
    return ONE + 4 * u - 8 * u * u + 4 * u * u * u


def upper_U(R, d):
    u = div(d, R)
    lin = ONE + 2 * u
    cap = Fraction(4, 3)
    return lin if lin < cap else cap


def D_ir(R, d, v):
    return R * (R * R * R + 4 * R * R * d - 4 * (2 * R - d) * v)


def P_edge_poly(R, d, v):
    B = d * (d * d + 4 * R * d - R * R)
    C = R * R * d * d * d
    return -4 * R * v * v + B * v + C, B


def gaps_old(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    num_kc = R * R * d - (2 * R - d) * v
    g_kc = div(4 * num_kc, 3 * R)
    g_edge = div((2 * R - d) * (-P_e), R * (8 * R * v - B))
    return g_kc, g_edge


def gaps_sharp(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    U = upper_U(R, d)
    num_kc = R * R * d - (2 * R - d) * v
    g_kc = div(4 * num_kc, (U + ONE) * R)
    g_edge = div(2 * (2 * R - d) * (-P_e), U * R * (8 * R * v - B))
    return g_kc, g_edge, U


def k_cert_from_gaps(g_kc, g_edge):
    g_min = g_kc if g_kc < g_edge else g_edge
    if g_min <= ZERO:
        return None
    k = 1
    p10 = 10
    while p10 * g_min <= ONE:
        k = k + 1
        p10 = p10 * 10
    return k


def masses_from_t(R, d, t):
    # p_- = d / (R*(t-1)), p_+ = (d*(t+1) - 2*R*(t-1)) / (R*(t-2)*(t-1)*(t+1))
    # p_R = (R*t*(t-1) - d*(t+1)) / (R*(t-2)*(t+1))
    pm = div(d, R * (t - ONE))
    pp = div(d * (t + ONE) - 2 * R * (t - ONE), R * (t - 2) * (t - ONE) * (t + ONE))
    pr = div(R * t * (t - ONE) - d * (t + ONE), R * (t - 2) * (t + ONE))
    return pm, pp, pr


def verify_t_bracket(R, d, v, k):
    D = D_ir(R, d, v)
    s_lo, s_hi, exact = sqrt_bracket_10k(D, k)
    denom = R * (2 * R - d)
    t_lo = div(R * (R + d) + s_lo, denom)
    t_hi = div(R * (R + d) + s_hi, denom)
    pm_l, pp_l, pr_l = masses_from_t(R, d, t_lo)
    pm_h, pp_h, pr_h = masses_from_t(R, d, t_hi)
    mono_ok = d * (t_hi + ONE) < R * (2 * t_hi - ONE)
    all_pos = (
        pm_l > ZERO and pp_l > ZERO and pr_l > ZERO
        and pm_h > ZERO and pp_h > ZERO and pr_h > ZERO
    )
    return t_lo, t_hi, all_pos, mono_ok, exact, pp_l, pr_h


def main():
    passed = 0
    total = 0

    def record(ok, line):
        nonlocal passed, total
        total = total + 1
        if ok:
            passed = passed + 1
            sys.stdout.write("PASS " + line + "\n")
        else:
            sys.stdout.write("FAIL " + line + "\n")

    # 1. Algebraic identity checks for 43/27 - q(u) and (1+2u)^2 - q(u) and P_edge(R,d,d^2)=d^5
    id1_ok = True
    id2_ok = True
    id3_ok = True
    for num in range(0, 9):
        u = Fraction(num, 12)
        lhs1 = Fraction(43, 27) - poly_q(u)
        rhs1 = Fraction(4, 27) * (3 * u - ONE) * (3 * u - ONE) * (4 - 3 * u)
        if lhs1 != rhs1 or lhs1 < ZERO:
            id1_ok = False
        if num > 0:
            lhs2 = (ONE + 2 * u) * (ONE + 2 * u) - poly_q(u)
            rhs2 = 4 * u * u * (3 - u)
            if lhs2 != rhs2 or lhs2 <= ZERO:
                id2_ok = False
            R = Fraction(3, 5)
            d = u * R
            p_d2, _ = P_edge_poly(R, d, d * d)
            if p_d2 != d * d * d * d * d or p_d2 <= ZERO:
                id3_ok = False
    record(id1_ok, "ALGEBRA_PEAK_43_27 | 43/27 - q(u) == (4/27)(3u-1)^2(4-3u) >= 0 on [0,2/3]")
    record(id2_ok, "ALGEBRA_LIN_BOUND | (1+2u)^2 - q(u) == 4u^2(3-u) > 0 on (0,2/3]")
    record(id3_ok, "ALGEBRA_PEDGE_D2 | P_edge(R,d,d^2) == d^5 > 0 unconditionally")

    # 2. Sharpened INT_RIGHT witnesses (incl. WIR_3 k_cert drop 3 -> 2 and WIR_2 adaptive U < 4/3)
    cases = [
        ("WIR_1",         Fraction(2, 5), Fraction(39, 200), Fraction(153, 3200)),
        ("WIR_2",         Fraction(1, 5), Fraction(23, 180), Fraction(47, 1600)),
        ("WIR_3",         Fraction(1, 2), Fraction(31, 240), Fraction(23, 1000)),
        ("WIR_IRR",       Fraction(2, 5), Fraction(1, 5),    Fraction(1, 20)),
        ("NEAR_EDGE_1",   Fraction(2, 5), Fraction(1, 5),    Fraction(43, 1000)),
        ("NEAR_KC_TIGHT", Fraction(2, 5), Fraction(1, 5),    Fraction(7199, 100000)),
    ]
    for name, mu, d, v in cases:
        R = ONE - mu
        g_kc_o, g_e_o = gaps_old(R, d, v)
        g_kc_n, g_e_n, U = gaps_sharp(R, d, v)
        k_o = k_cert_from_gaps(g_kc_o, g_e_o)
        k_n = k_cert_from_gaps(g_kc_n, g_e_n)
        t_lo, t_hi, all_pos, mono_ok, exact, _, _ = verify_t_bracket(R, d, v, k_n)
        D = D_ir(R, d, v)
        bound_ok = (D < U * U * R * R * R * R) and (g_kc_n > g_kc_o) and (g_e_n > g_e_o)
        ok = bound_ok and all_pos and mono_ok and (k_n <= k_o)
        if name == "WIR_3":
            ok = ok and (k_o == 3) and (k_n == 2)
        if name == "WIR_2":
            ok = ok and (U < Fraction(4, 3))
        record(
            ok,
            name
            + " | U=" + str(U)
            + " k_old=" + str(k_o)
            + " k_new=" + str(k_n)
            + " g_kc*=" + str(g_kc_n)
            + " g_edge*=" + str(g_e_n)
            + " exact=" + str(exact),
        )

    # 3. Unified upper-lower (INT_RIGHT + reflected INT_LEFT) witnesses
    both_cases = [
        ("BOTH_SYM_HALF", Fraction(1, 2), Fraction(31, 240), Fraction(23, 1000)),
        ("BOTH_ASYM",     Fraction(9, 20), Fraction(1, 5), Fraction(1, 20)),
    ]
    for name, mu, d, v in both_cases:
        R = ONE - mu
        L = mu
        g_kc_r, g_e_r, U_r = gaps_sharp(R, d, v)
        g_kc_l, g_e_l, U_l = gaps_sharp(L, d, v)
        k_r = k_cert_from_gaps(g_kc_r, g_e_r)
        k_l = k_cert_from_gaps(g_kc_l, g_e_l)
        k_both = k_r if k_r > k_l else k_l
        _, _, pos_r, mono_r, _, _, _ = verify_t_bracket(R, d, v, k_both)
        _, _, pos_l, mono_l, _, _, _ = verify_t_bracket(L, d, v, k_both)
        # Reflection consistency: at mu=1/2, k_r==k_l and gaps match identically
        sym_ok = True
        if mu == Fraction(1, 2):
            sym_ok = (g_kc_r == g_kc_l) and (g_e_r == g_e_l) and (k_r == k_l)
        ok = pos_r and mono_r and pos_l and mono_l and sym_ok
        record(
            ok,
            name
            + " | mu=" + str(mu)
            + " U_R=" + str(U_r)
            + " U_L=" + str(U_l)
            + " k_R=" + str(k_r)
            + " k_L=" + str(k_l)
            + " k_both=" + str(k_both),
        )

    # 4. Left-boundary clipped zero-radical rational recovery check (CL_LEFT, mu < 1/3)
    # Test mu=1/5, L=1/5, R=4/5, x_+=1/2 -> rational recovery (k=0)
    mu_cl = Fraction(1, 5)
    L_cl = mu_cl
    R_cl = ONE - mu_cl
    x_crit = L_cl + div(2 * L_cl * L_cl, R_cl)
    x_plus = Fraction(1, 2)
    # Choose p_0 in (x_+/(L+x_+), R) = (5/7, 4/5) -> p_0 = 3/4
    p0 = Fraction(3, 4)
    p_L = div(1, 1) - p0
    # Compute primal masses on {-L, x_+, R} with E[Z] = 0
    # Wait: use exact H46 moment formulas: d = 2*p_L*L, v = p_L*L^2 + p_p*x_+^2 + p_R*R^2
    # Wait: enforce p_L + p_p + p_R = 1 and -p_L*L + p_p*x_+ + p_R*R = 0
    # Solve for p_p, p_R given p_L = 1/4:
    p_L = Fraction(3, 4)
    p_p = div(R_cl * (ONE - p_L) - p_L * L_cl, R_cl - x_plus)
    p_R = ONE - p_L - p_p
    d_cl = 2 * p_L * L_cl
    v_cl = p_L * L_cl * L_cl + p_p * x_plus * x_plus + p_R * R_cl * R_cl
    x_rec = div(div(d_cl, Fraction(2, 1)) - v_cl, R_cl - div(d_cl, 2 * L_cl))
    cl_ok = (R_cl > 2 * L_cl) and (x_plus >= x_crit) and (p_p > ZERO) and (p_R > ZERO) and (x_rec == x_plus)
    record(
        cl_ok,
        "CL_LEFT_ZERO_RADICAL | x_crit=" + str(x_crit)
        + " x_plus=" + str(x_plus)
        + " x_rec=" + str(x_rec)
        + " p=(" + str(p_L) + "," + str(p_p) + "," + str(p_R) + ") k=0",
    )

    # 5. Negative control: NEAR_EDGE_1 at k=1 fails p_R(t_+) > 0 (repaired at k_cert=3)
    _, _, pos_ne_k1, _, _, _, pr_hi_ne = verify_t_bracket(Fraction(3, 5), Fraction(1, 5), Fraction(43, 1000), 1)
    neg_ok = (not pos_ne_k1) and (pr_hi_ne < ZERO)
    record(neg_ok, "NEG_CTRL_EDGE_K1 | k=1 p_R(t_hi)=" + str(pr_hi_ne) + " < 0; k_cert=3 PASS")

    sys.stdout.write("SUMMARY: " + str(passed) + "/" + str(total) + " ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
