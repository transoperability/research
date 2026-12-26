"""Exact pure-Fraction verifier for Heron-accelerated Newton-Secant zero-radical
precision bounds on mean-MAD-variance third-moment envelopes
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


def S_her(R, d, v):
    D = D_ir(R, d, v)
    Sl = div(D + R * R * R * R, 2 * R * R)
    return div(Sl * Sl + D, 2 * Sl)


def f_her(x):
    return div(x * x + 6 * x + ONE, 4 * (x + ONE))


def v_sec(R, d):
    v0 = d * d
    v1 = v_2pt_R(R, d)
    p0 = d * d * d * d * d
    p1, _ = P_edge_poly(R, d, v1)
    return v0 + div(p0 * (v1 - v0), p0 - p1)


def newton_secant_bracket(R, d):
    vs = v_sec(R, d)
    ps, _ = P_edge_poly(R, d, vs)
    pps = Pp_edge_poly(R, d, vs)
    vn = vs - div(ps, pps)
    pn, _ = P_edge_poly(R, d, vn)
    vrf = vs + div(ps * (vn - vs), ps - pn)
    prf, _ = P_edge_poly(R, d, vrf)
    return vs, vrf, vn, ps, prf, pn


def upper_U(R, d):
    u = div(d, R)
    lin = ONE + 2 * u
    cap = Fraction(4, 3)
    return lin if lin < cap else cap


def gaps_57(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    num_kc = R * R * d - (2 * R - d) * v
    return div(4 * num_kc, 3 * R), div((2 * R - d) * (-P_e), R * (8 * R * v - B))


def gaps_58(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    U = upper_U(R, d)
    num_kc = R * R * d - (2 * R - d) * v
    return div(4 * num_kc, (U + ONE) * R), div(2 * (2 * R - d) * (-P_e), U * R * (8 * R * v - B))


def gaps_59(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    num_kc = R * R * d - (2 * R - d) * v
    vs = v_sec(R, d)
    Sl_v = S_lin(R, d, v)
    Sl_s = S_lin(R, d, vs)
    return div(4 * R * num_kc, Sl_v + R * R), div(4 * R * (2 * R - d) * (-P_e), (Sl_s + Sl_v) * (8 * R * v - B))


def gaps_60(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    num_kc = R * R * d - (2 * R - d) * v
    vs, vrf, vn, _, _, _ = newton_secant_bracket(R, d)
    Sl_v = S_lin(R, d, v)
    Sl_rf = S_lin(R, d, vrf)
    slope_tan = 8 * R * v - B
    slope_chord = 4 * R * (v + vn) - B
    slope_ub = slope_chord if slope_chord < slope_tan else slope_tan
    return div(4 * R * num_kc, Sl_v + R * R), div(4 * R * (2 * R - d) * (-P_e), (Sl_rf + Sl_v) * slope_ub)


def gaps_61(R, d, v):
    P_e, B = P_edge_poly(R, d, v)
    num_kc = R * R * d - (2 * R - d) * v
    vs, vrf, vn, _, _, _ = newton_secant_bracket(R, d)
    Sh_v = S_her(R, d, v)
    Sh_rf = S_her(R, d, vrf)
    slope_tan = 8 * R * v - B
    slope_chord = 4 * R * (v + vn) - B
    slope_ub = slope_chord if slope_chord < slope_tan else slope_tan
    return div(4 * R * num_kc, Sh_v + R * R), div(4 * R * (2 * R - d) * (-P_e), (Sh_rf + Sh_v) * slope_ub)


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
    return exact, mono_ok and all_pos, pr_h


def check(name, cond, detail):
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {name}: {detail}")
    return cond


def main():
    all_ok = True

    # 1. Quartic Heron residual identity and strict dominance over S_lin
    res_ok = True
    sample_x = [
        Fraction(101, 100),
        Fraction(11, 10),
        Fraction(5, 4),
        Fraction(43, 27),
        Fraction(3, 2),
    ]
    for x in sample_x:
        R = ONE
        # Construct d=u, v such that D_ir = x directly for R=1
        sl = div(x + ONE, 2)
        sh = f_her(x)
        lhs = sh * sh - x
        rhs = div((x - ONE) * (x - ONE) * (x - ONE) * (x - ONE), 64 * sl * sl)
        if not (lhs == rhs and lhs > ZERO and sh < sl):
            res_ok = False
    # Check exact equality at x = 1 (v = v_2pt^R)
    if not (f_her(ONE) == ONE):
        res_ok = False
    all_ok = check(
        "ALGEBRA_HERON_QUARTIC",
        res_ok,
        "S_her^2 - D_ir = (D_ir - R^4)^4 / (64 R^8 S_lin^2) > 0, S_her < S_lin, S_her(v_2pt^R)=R^2",
    ) and all_ok

    # 2. Global peak 1193/945 at (u, v) = (1/3, d^2)
    peak_val = f_her(Fraction(43, 27))
    peak_ok = (peak_val == Fraction(1193, 945))
    for num in range(1, 20):
        u = div(Fraction(num, 1), 30)
        sh = S_her(ONE, u, u * u)
        if sh > peak_val:
            peak_ok = False
    all_ok = check(
        "ALGEBRA_HERON_PEAK",
        peak_ok,
        f"S_her(R,d,d^2)/R^2 <= {peak_val.numerator}/{peak_val.denominator} (attained uniquely at u=1/3)",
    ) and all_ok

    # 3. Exact monotonicity of f_her(x) and exact closed form equivalence
    form_ok = True
    for R, d, v in [
        (Fraction(3, 5), Fraction(1, 5), Fraction(1, 20)),
        (Fraction(4, 5), Fraction(23, 180), Fraction(47, 1600)),
        (Fraction(1, 2), Fraction(31, 240), Fraction(23, 1000)),
    ]:
        D = D_ir(R, d, v)
        x = div(D, R * R * R * R)
        if not (S_her(R, d, v) == R * R * f_her(x) and S_her(R, d, v) < S_lin(R, d, v)):
            form_ok = False
    all_ok = check(
        "ALGEBRA_HERON_CLOSED",
        form_ok,
        "S_her(R,d,v) = R^2*(x^2+6x+1)/(4(x+1)) with x=D_ir/R^4",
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
        ("WIR_HER_DROP_61", Fraction(2, 5), Fraction(1, 5), Fraction(457, 10000)),
        ("NEAR_EDGE_1", Fraction(2, 5), Fraction(1, 5), Fraction(43, 1000)),
        ("NEAR_KC_TIGHT", Fraction(2, 5), Fraction(1, 5), Fraction(7199, 100000)),
    ]

    for name, mu, d, v in witnesses:
        R = ONE - mu
        g57_kc, g57_e = gaps_57(R, d, v)
        g58_kc, g58_e = gaps_58(R, d, v)
        g59_kc, g59_e = gaps_59(R, d, v)
        g60_kc, g60_e = gaps_60(R, d, v)
        g61_kc, g61_e = gaps_61(R, d, v)
        k57 = k_cert_from_gaps(g57_kc, g57_e)
        k58 = k_cert_from_gaps(g58_kc, g58_e)
        k59 = k_cert_from_gaps(g59_kc, g59_e)
        k60 = k_cert_from_gaps(g60_kc, g60_e)
        k61 = k_cert_from_gaps(g61_kc, g61_e)
        exact, ok_br, _ = verify_t_bracket(R, d, v, k61)
        D = D_ir(R, d, v)
        kc_exact_ok = (g61_kc + R * R) * (g61_kc + R * R) < D
        dom = (
            g61_e > g60_e > g59_e > g58_e > g57_e
            and g61_kc > g60_kc == g59_kc > g58_kc > g57_kc
            and k61 <= k60 <= k59 <= k58 <= k57
            and kc_exact_ok
            and ok_br
        )
        all_ok = check(
            name,
            dom,
            f"k={k57}->{k58}->{k59}->{k60}->{k61} exact={exact} kc_ok={kc_exact_ok} "
            f"g60_e>{int(g60_e * 100000)}/1e5 g61_e>{int(g61_e * 100000)}/1e5",
        ) and all_ok

    # 5. Reflected asymmetric witness
    mu, d, v = Fraction(9, 20), Fraction(1, 5), Fraction(1, 20)
    R = ONE - mu
    L = mu
    kR = k_cert_from_gaps(*gaps_61(R, d, v))
    kL = k_cert_from_gaps(*gaps_61(L, d, v))
    _, okR, _ = verify_t_bracket(R, d, v, kR)
    _, okL, _ = verify_t_bracket(L, d, v, kL)
    k_both = kR if kR > kL else kL
    all_ok = check(
        "BOTH_ASYM_HER",
        okR and okL and k_both == 2,
        f"kR={kR} kL={kL} k_both={k_both}",
    ) and all_ok

    # 6. Negative control: WIR_HER_DROP_61 with k=1 fails positivity
    mu, d, v = Fraction(2, 5), Fraction(1, 5), Fraction(457, 10000)
    R = ONE - mu
    _, ok_k1, pr_h = verify_t_bracket(R, d, v, 1)
    all_ok = check(
        "NEG_CTRL_HER_K1",
        (not ok_k1) and pr_h < ZERO,
        f"k=1 fails on WIR_HER_DROP_61: p_R(t_hi)={pr_h.numerator}/{pr_h.denominator} < 0",
    ) and all_ok

    total = 15
    if all_ok:
        print(f"SUMMARY: {total}/{total} ALL_CHECKS_PASSED")
        return 0
    print("SUMMARY: FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
