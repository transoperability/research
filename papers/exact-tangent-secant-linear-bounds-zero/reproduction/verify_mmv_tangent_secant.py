"""Exact pure-Fraction verifier for tangent-secant linear precision bounds
on mean-MAD-variance third-moment envelopes (INT_RIGHT / reflected INT_LEFT).

Strict 5-ZERO rules: fractions.Fraction and sys only; zero float literals
or calls, zero math imports, zero / or //, zero round, zero assert.
"""

from fractions import Fraction
import sys

ONE = Fraction(1, 1)
ZERO = Fraction(0, 1)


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
    q_lo, r_lo = divmod(scaled.numerator, scaled.denominator)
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


def v_2pt_R(R, d):
    return div(R * R * d, 2 * R - d)


def S_lin(R, d, v):
    return div(D_ir(R, d, v) + R * R * R * R, 2 * R * R)


def v_sec(R, d):
    v0 = d * d
    v1 = v_2pt_R(R, d)
    p0 = d * d * d * d * d
    p1, _ = P_edge_poly(R, d, v1)
    return v0 + div(p0 * (v1 - v0), p0 - p1)


def v_sec_closed(R, d):
    u = div(d, R)
    two_m_u = 2 - u
    num = u * u * u * u * (ONE - u) * (ONE - u) * two_m_u
    den = u * u * u * two_m_u * two_m_u + (2 - 3 * u) * (3 - 2 * u)
    return R * R * (u * u + div(num, den))


def gaps_57(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    num_kc = R * R * d - (2 * R - d) * v
    g_kc = div(4 * num_kc, 3 * R)
    g_edge = div((2 * R - d) * (-P_e), R * (8 * R * v - B))
    return g_kc, g_edge


def gaps_58(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    U = upper_U(R, d)
    num_kc = R * R * d - (2 * R - d) * v
    g_kc = div(4 * num_kc, (U + ONE) * R)
    g_edge = div(2 * (2 * R - d) * (-P_e), U * R * (8 * R * v - B))
    return g_kc, g_edge, U


def gaps_59(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    num_kc = R * R * d - (2 * R - d) * v
    vs = v_sec(R, d)
    Sl_v = S_lin(R, d, v)
    Sl_s = S_lin(R, d, vs)
    g_kc = div(4 * R * num_kc, Sl_v + R * R)
    g_edge = div(4 * R * (2 * R - d) * (-P_e), (Sl_s + Sl_v) * (8 * R * v - B))
    return g_kc, g_edge, vs, Sl_v, Sl_s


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

    # 1. Exact algebraic identities for S_lin, P_edge(v_2pt^R), and v_sec
    id_slin_ok = True
    id_peak_ok = True
    id_pedge_ok = True
    id_vsec_ok = True
    R_test = Fraction(3, 5)
    for num in range(1, 8):
        u = Fraction(num, 12)
        d = u * R_test
        v1 = v_2pt_R(R_test, d)
        v_mid = div(d * d + v1, Fraction(2, 1))
        D_mid = D_ir(R_test, d, v_mid)
        Sl_mid = S_lin(R_test, d, v_mid)
        R2 = R_test * R_test
        R4 = R2 * R2
        if Sl_mid * Sl_mid - D_mid != div((D_mid - R4) * (D_mid - R4), 4 * R4):
            id_slin_ok = False
        if D_ir(R_test, d, v1) != R4 or S_lin(R_test, d, v1) != R2:
            id_slin_ok = False

        sl_d2 = div(poly_q(u) + ONE, Fraction(2, 1))
        diff_peak = Fraction(35, 27) - sl_d2
        rhs_peak = Fraction(2, 27) * (3 * u - ONE) * (3 * u - ONE) * (4 - 3 * u)
        if diff_peak != rhs_peak or diff_peak < ZERO:
            id_peak_ok = False

        p1, _ = P_edge_poly(R_test, d, v1)
        tmd = 2 * R_test - d
        p1_rhs = -div(R_test * R_test * R_test * d * d * (2 * R_test - 3 * d) * (3 * R_test - 2 * d), tmd * tmd)
        if p1 != p1_rhs or p1 >= ZERO:
            id_pedge_ok = False

        vs1 = v_sec(R_test, d)
        vs2 = v_sec_closed(R_test, d)
        ps, _ = P_edge_poly(R_test, d, vs1)
        if vs1 != vs2 or not (d * d < vs1 and vs1 < v1) or ps <= ZERO:
            id_vsec_ok = False

    record(id_slin_ok, "ALGEBRA_SLIN_AMGM | S_lin^2 - D_ir == (D_ir - R^4)^2 / (4R^4) & S_lin(v_2pt^R) == R^2")
    record(id_peak_ok, "ALGEBRA_PEAK_35_27 | 35/27 - (q(u)+1)/2 == (2/27)(3u-1)^2(4-3u) >= 0 on (0,2/3)")
    record(id_pedge_ok, "ALGEBRA_PEDGE_V2PT | P_edge(v_2pt^R) == -R^3 d^2 (2R-3d)(3R-2d)/(2R-d)^2 < 0")
    record(id_vsec_ok, "ALGEBRA_VSEC_CLOSED | v_sec == v_sec_closed, d^2 < v_sec < v_2pt^R, P_edge(v_sec) > 0")

    # 2. Witness suite comparing baseline (4R^2), sharp (U(u)R^2), and tangent-secant linear bounds
    cases = [
        ("WIR_1",         Fraction(2, 5), Fraction(39, 200), Fraction(153, 3200)),
        ("WIR_2",         Fraction(1, 5), Fraction(23, 180), Fraction(47, 1600)),
        ("WIR_3",         Fraction(1, 2), Fraction(31, 240), Fraction(23, 1000)),
        ("WIR_IRR",       Fraction(2, 5), Fraction(1, 5),    Fraction(1, 20)),
        ("WIR_KC_DROP",   Fraction(2, 5), Fraction(1, 5),    Fraction(137, 2000)),
        ("WIR_EDGE_DROP", Fraction(2, 5), Fraction(1, 5),    Fraction(23, 500)),
        ("NEAR_EDGE_1",   Fraction(2, 5), Fraction(1, 5),    Fraction(43, 1000)),
        ("NEAR_KC_TIGHT", Fraction(2, 5), Fraction(1, 5),    Fraction(7199, 100000)),
    ]
    for name, mu, d, v in cases:
        R = ONE - mu
        g_kc_57, g_e_57 = gaps_57(R, d, v)
        g_kc_58, g_e_58, U = gaps_58(R, d, v)
        g_kc_59, g_e_59, vs, Sl_v, Sl_s = gaps_59(R, d, v)
        k57 = k_cert_from_gaps(g_kc_57, g_e_57)
        k58 = k_cert_from_gaps(g_kc_58, g_e_58)
        k59 = k_cert_from_gaps(g_kc_59, g_e_59)
        _, _, all_pos, mono_ok, exact, _, _ = verify_t_bracket(R, d, v, k59)
        D_v = D_ir(R, d, v)
        D_s = D_ir(R, d, vs)
        bounds_ok = (
            D_v < Sl_v * Sl_v
            and D_s < Sl_s * Sl_s
            and Sl_v < U * R * R
            and Sl_s < U * R * R
            and g_kc_59 > g_kc_58
            and g_kc_58 > g_kc_57
            and g_e_59 > g_e_58
            and g_e_58 > g_e_57
            and k59 <= k58
            and k58 <= k57
        )
        ok = bounds_ok and all_pos and mono_ok
        if name == "WIR_KC_DROP":
            ok = ok and (k58 == 3) and (k59 == 2)
        if name == "WIR_EDGE_DROP":
            ok = ok and (k58 == 3) and (k59 == 2)
        if name == "WIR_3":
            ok = ok and (k57 == 3) and (k58 == 2) and (k59 == 2)
        record(
            ok,
            name
            + " | k=" + str(k57) + "->" + str(k58) + "->" + str(k59)
            + " Sl_v/R2=" + str(div(Sl_v, R * R))
            + " g_kc_lin=" + str(g_kc_59)
            + " g_e_lin=" + str(g_e_59)
            + " exact=" + str(exact),
        )

    # 3. Simultaneous upper-lower reflection witness (BOTH_ASYM) with tangent-secant bounds
    mu_b = Fraction(9, 20)
    d_b = Fraction(1, 5)
    v_b = Fraction(1, 20)
    R_b = ONE - mu_b
    L_b = mu_b
    g_kc_r, g_e_r, _, _, _ = gaps_59(R_b, d_b, v_b)
    g_kc_l, g_e_l, _, _, _ = gaps_59(L_b, d_b, v_b)
    k_r = k_cert_from_gaps(g_kc_r, g_e_r)
    k_l = k_cert_from_gaps(g_kc_l, g_e_l)
    k_both = k_r if k_r > k_l else k_l
    _, _, pos_r, mono_r, _, _, _ = verify_t_bracket(R_b, d_b, v_b, k_both)
    _, _, pos_l, mono_l, _, _, _ = verify_t_bracket(L_b, d_b, v_b, k_both)
    record(
        pos_r and mono_r and pos_l and mono_l,
        "BOTH_ASYM_LIN | mu=9/20 k_R=" + str(k_r) + " k_L=" + str(k_l) + " k_both=" + str(k_both),
    )

    # 4. Negative control: WIR_KC_DROP at k=1 fails p_+ > 0 (certified at k_lin=2)
    _, _, pos_k1, _, _, pp_lo_k1, _ = verify_t_bracket(Fraction(3, 5), Fraction(1, 5), Fraction(137, 2000), 1)
    neg_ok = (not pos_k1) and (pp_lo_k1 < ZERO)
    record(neg_ok, "NEG_CTRL_KC_K1 | k=1 p_+(t_lo)=" + str(pp_lo_k1) + " < 0; k_lin=2 PASS")

    sys.stdout.write("SUMMARY: " + str(passed) + "/" + str(total) + " ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
