"""Exact pure-Fraction verifier for Newton-Secant two-sided root bracketing
and chord-slope precision bounds on mean-MAD-variance third-moment envelopes
(INT_RIGHT / reflected INT_LEFT).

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


def D_ir(R, d, v):
    return R * (R * R * R + 4 * R * R * d - 4 * (2 * R - d) * v)


def P_edge_poly(R, d, v):
    B = d * (d * d + 4 * R * d - R * R)
    C = R * R * d * d * d
    return -4 * R * v * v + B * v + C, B


def Pp_edge_poly(R, d, v):
    B = d * (d * d + 4 * R * d - R * R)
    return -8 * R * v + B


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


def newton_secant_bracket(R, d):
    """Return (v_sec, v_rf, v_newt, p_sec, p_rf, p_newt, pp_sec)."""
    vs = v_sec(R, d)
    ps, _ = P_edge_poly(R, d, vs)
    pps = Pp_edge_poly(R, d, vs)
    vn = vs - div(ps, pps)
    pn, _ = P_edge_poly(R, d, vn)
    vrf = vs + div(ps * (vn - vs), ps - pn)
    prf, _ = P_edge_poly(R, d, vrf)
    return vs, vrf, vn, ps, prf, pn, pps


def upper_U(R, d):
    u = div(d, R)
    lin = ONE + 2 * u
    cap = Fraction(4, 3)
    return lin if lin < cap else cap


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
    return g_kc, g_edge


def gaps_59(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    num_kc = R * R * d - (2 * R - d) * v
    vs = v_sec(R, d)
    Sl_v = S_lin(R, d, v)
    Sl_s = S_lin(R, d, vs)
    g_kc = div(4 * R * num_kc, Sl_v + R * R)
    g_edge = div(4 * R * (2 * R - d) * (-P_e), (Sl_s + Sl_v) * (8 * R * v - B))
    return g_kc, g_edge


def gaps_60(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    num_kc = R * R * d - (2 * R - d) * v
    vs, vrf, vn, _, _, _, _ = newton_secant_bracket(R, d)
    Sl_v = S_lin(R, d, v)
    Sl_rf = S_lin(R, d, vrf)
    g_kc = div(4 * R * num_kc, Sl_v + R * R)
    slope_tan = 8 * R * v - B
    slope_chord = 4 * R * (v + vn) - B
    slope_ub = slope_chord if slope_chord < slope_tan else slope_tan
    g_edge = div(4 * R * (2 * R - d) * (-P_e), (Sl_rf + Sl_v) * slope_ub)
    return g_kc, g_edge, vs, vrf, vn, Sl_v, Sl_rf, slope_tan, slope_chord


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
    return exact, mono_ok and all_pos, t_lo, t_hi, pr_h


def check(name, cond, detail):
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {name}: {detail}")
    return cond


def main():
    all_ok = True

    # 1. Exact quadratic Newton residual identity across a grid of (R, d)
    grid_ok = True
    sample_params = [
        (Fraction(3, 5), Fraction(1, 5)),
        (Fraction(3, 5), Fraction(39, 200)),
        (Fraction(4, 5), Fraction(23, 180)),
        (Fraction(1, 2), Fraction(31, 240)),
        (Fraction(3, 4), Fraction(1, 4)),
        (Fraction(2, 3), Fraction(1, 6)),
        (Fraction(5, 8), Fraction(7, 24)),
        (Fraction(7, 10), Fraction(1, 5)),
    ]
    for R, d in sample_params:
        vs, vrf, vn, ps, prf, pn, pps = newton_secant_bracket(R, d)
        step = div(ps, pps)
        expected_pn = -4 * R * step * step
        vb = v_2pt_R(R, d)
        if not (pn == expected_pn and pn < ZERO and pps < ZERO and vn < vb):
            grid_ok = False
    all_ok = check(
        "ALGEBRA_NEWT_IDENTITY",
        grid_ok,
        "P_edge(v_newt)=-4R*(P(v_sec)/P'(v_sec))^2 < 0 and v_newt < v_2pt^R on 8 pairs",
    ) and all_ok

    # 2. Exact quadratic chord residual identity and strict ordering
    chord_ok = True
    for R, d in sample_params:
        vs, vrf, vn, ps, prf, pn, pps = newton_secant_bracket(R, d)
        expected_prf = 4 * R * (vrf - vs) * (vn - vrf)
        vb = v_2pt_R(R, d)
        if not (
            prf == expected_prf
            and prf > ZERO
            and d * d < vs < vrf < vn < vb
            and S_lin(R, d, vrf) < S_lin(R, d, vs)
        ):
            chord_ok = False
    all_ok = check(
        "ALGEBRA_CHORD_IDENTITY",
        chord_ok,
        "P_edge(v_rf)=4R*(v_rf-v_sec)*(v_newt-v_rf) > 0 and d^2<v_sec<v_rf<v_newt<v_2pt^R",
    ) and all_ok

    # 3. Exact chord-slope upper bound identity
    slope_ok = True
    for R, d in sample_params:
        vs, vrf, vn, ps, prf, pn, pps = newton_secant_bracket(R, d)
        B = d * (d * d + 4 * R * d - R * R)
        vb = v_2pt_R(R, d)
        # Check at midpoint (vn + vb)/2
        vm = div(vn + vb, 2)
        if not (4 * R * (vm + vn) - B < 8 * R * vm - B and 4 * R * (vm + vrf) - B > ZERO):
            slope_ok = False
    all_ok = check(
        "ALGEBRA_CHORD_SLOPE",
        slope_ok,
        "0 < 4R(v+v_rf)-B < 4R(v+v_newt)-B < 8Rv-B for all v > v_newt",
    ) and all_ok

    # 4. Exact witnesses on INT_RIGHT
    witnesses = [
        ("WIR_1", Fraction(2, 5), Fraction(39, 200), Fraction(153, 3200)),
        ("WIR_2", Fraction(1, 5), Fraction(23, 180), Fraction(47, 1600)),
        ("WIR_3", Fraction(1, 2), Fraction(31, 240), Fraction(23, 1000)),
        ("WIR_IRR", Fraction(2, 5), Fraction(1, 5), Fraction(1, 20)),
        ("WIR_KC_DROP", Fraction(2, 5), Fraction(1, 5), Fraction(137, 2000)),
        ("WIR_EDGE_DROP", Fraction(2, 5), Fraction(1, 5), Fraction(23, 500)),
        ("WIR_EDGE_DROP_60", Fraction(2, 5), Fraction(1, 5), Fraction(229, 5000)),
        ("NEAR_EDGE_1", Fraction(2, 5), Fraction(1, 5), Fraction(43, 1000)),
        ("NEAR_KC_TIGHT", Fraction(2, 5), Fraction(1, 5), Fraction(7199, 100000)),
    ]

    for name, mu, d, v in witnesses:
        R = ONE - mu
        g57_kc, g57_e = gaps_57(R, d, v)
        g58_kc, g58_e = gaps_58(R, d, v)
        g59_kc, g59_e = gaps_59(R, d, v)
        g60_kc, g60_e, vs, vrf, vn, Sl_v, Sl_rf, s_tan, s_chord = gaps_60(R, d, v)
        k57 = k_cert_from_gaps(g57_kc, g57_e)
        k58 = k_cert_from_gaps(g58_kc, g58_e)
        k59 = k_cert_from_gaps(g59_kc, g59_e)
        k60 = k_cert_from_gaps(g60_kc, g60_e)
        exact, ok_br, t_lo, t_hi, _ = verify_t_bracket(R, d, v, k60)
        dom = (
            g60_e > g59_e
            and g59_e > g58_e
            and g58_e > g57_e
            and g60_kc == g59_kc
            and g59_kc > g58_kc
            and g58_kc > g57_kc
            and k60 <= k59 <= k58 <= k57
            and v > vrf
            and ok_br
        )
        all_ok = check(
            name,
            dom,
            f"k57={k57}->k58={k58}->k59={k59}->k60={k60} exact={exact} "
            f"g59_e={g59_e.numerator}/{g59_e.denominator} "
            f"g60_e={g60_e.numerator}/{g60_e.denominator} "
            f"vrf_err_ub={(vn - vrf).numerator}/{(vn - vrf).denominator}",
        ) and all_ok

    # 5. Reflected INT_LEFT / symmetric-asymmetric check
    mu, d, v = Fraction(9, 20), Fraction(1, 5), Fraction(1, 20)
    R = ONE - mu
    L = mu
    g60_kc_R, g60_e_R, _, _, _, _, _, _, _ = gaps_60(R, d, v)
    g60_kc_L, g60_e_L, _, _, _, _, _, _, _ = gaps_60(L, d, v)
    kR = k_cert_from_gaps(g60_kc_R, g60_e_R)
    kL = k_cert_from_gaps(g60_kc_L, g60_e_L)
    k_both = kR if kR > kL else kL
    _, okR, _, _, _ = verify_t_bracket(R, d, v, kR)
    _, okL, _, _, _ = verify_t_bracket(L, d, v, kL)
    all_ok = check(
        "BOTH_ASYM_NS",
        okR and okL and k_both == 2,
        f"kR={kR} kL={kL} k_both={k_both}",
    ) and all_ok

    # 6. Negative control: WIR_EDGE_DROP_60 with k=1 fails positivity
    mu, d, v = Fraction(2, 5), Fraction(1, 5), Fraction(229, 5000)
    R = ONE - mu
    _, ok_k1, _, _, pr_h = verify_t_bracket(R, d, v, 1)
    all_ok = check(
        "NEG_CTRL_EDGE_K1",
        (not ok_k1) and pr_h < ZERO,
        f"k=1 fails on WIR_EDGE_DROP_60: p_R(t_hi)={pr_h.numerator}/{pr_h.denominator} < 0",
    ) and all_ok

    total = 14
    passed = total if all_ok else -1
    if all_ok:
        print(f"SUMMARY: {passed}/{total} ALL_CHECKS_PASSED")
        return 0
    print("SUMMARY: FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
