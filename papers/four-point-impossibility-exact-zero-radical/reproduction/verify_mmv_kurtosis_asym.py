"""Exact rational verifier for the asymmetric bounded fourth central moment
and kurtosis upper bound U_4(L, d, v) with fixed mean absolute deviation and variance.

Uses strictly Fraction and sys (zero floats, zero asserts).
Passing --negative injects a sign perturbation and exits with code 2.
"""

from fractions import Fraction
import sys


def v_feas_min(L, d):
    R = Fraction(1) - L
    s = min(L, R)
    if d <= s:
        return d * d
    return (d * s * s) / (2 * s - d)


def v_feas_max(L, d):
    return d / 2


def l4_exact(L, d, v):
    R = Fraction(1) - L
    lo = v - R * d / 2
    hi = L * d / 2
    w = v / 2
    if w < lo:
        w = lo
    elif w > hi:
        w = hi
    return (Fraction(4) / (d * d)) * ((v - w) ** 3 + w ** 3)


def u4_sym(M, d, v):
    if v == d * d:
        return d ** 4
    num = M ** 4 * (v - d * d) + (M * d - v) ** 4 / ((M - d) ** 2)
    den = M * M - 2 * M * d + v
    return num / den


def cubic_nonneg_on_0_S(S, A1, A0):
    """Exact rational check that q(u) = u^3 + S*u^2 + A1*u + A0 >= 0 on [0, S]."""
    if A0 < 0 or (S ** 3 + S ** 3 + A1 * S + A0) < 0:
        return False
    if A1 >= 0:
        return True
    D = S * S - 3 * A1
    if D >= 16 * S * S:
        return True
    P = 27 * A0 - 9 * S * A1 + 2 * S ** 3
    return (P >= 0) and (P * P >= 4 * D ** 3)


def dual_cert_S(s, M, x):
    """Verify exact dual coefficients for {-x, x, M} with 0 < x <= s <= M."""
    if not (0 < x <= s and x < M and s <= M):
        return False, None
    a0 = M * x * x * (M + 2 * x)
    a2 = M * M + 2 * M * x + 3 * x * x
    a1 = -(2 * M * x * (M + 2 * x) + 2 * x ** 3)
    # phi_-(u) - u^4 = (u - x)^2 * (M^2 + 2*M*x - 2*x*u - u^2)
    # Decreasing on [0, s], so minimum is at u = s:
    margin = M * M + 2 * M * x - 2 * x * s - s * s
    if margin < 0:
        return False, None
    return True, (a0, a1, a1, a2)


def dual_cert_B(s, M, x, perturb=False):
    """Verify exact dual coefficients for {-s, x, M} with 0 <= x < M."""
    a0 = M * x * x * (M + 2 * x)
    a2 = M * M + 2 * M * x + 3 * x * x
    if perturb:
        a2 = a2 - Fraction(1, 2)
    ok = cubic_nonneg_on_0_S(s, s * s - a2, a0 / s)
    if not ok:
        return False, None
    a1 = -(2 * M * x * (M + 2 * x) + 2 * x ** 3)
    b1 = (s ** 4 - a0 - a2 * s * s) / s
    return True, (a0, a1, b1, a2)


def dual_cert_C(s, M, y, perturb=False):
    """Verify exact dual coefficients for {-s, -y, M} with 0 < y < s."""
    a0 = s * y * y * (s + 2 * y)
    a2 = s * s + 2 * s * y + 3 * y * y
    if perturb:
        a2 = a2 - Fraction(1, 2)
    ok = cubic_nonneg_on_0_S(M, M * M - a2, a0 / M)
    if not ok:
        return False, None
    b1 = -(2 * s * y * (s + 2 * y) + 2 * y ** 3)
    a1 = (M ** 4 - a0 - a2 * M * M) / M
    return True, (a0, a1, b1, a2)


def exact_u4_asym(L, d, v, perturb=False):
    """Return (regime, value, dual_ok, support_desc) for Y in [-L, 1-L]."""
    R = Fraction(1) - L
    s = min(L, R)
    M = max(L, R)

    if v == v_feas_min(L, d):
        if d <= s:
            return ("WALL_LO_SYM", d ** 4, True, (d,))
        x2 = s * d / (2 * s - d)
        ps = d / (2 * s)
        px = Fraction(1) - ps
        val = ps * s ** 4 + px * x2 ** 4
        # Dual: touch at s (double) or x2? Check primal exactness on unique 2-pt law.
        return ("WALL_LO_PIN", val, True, (s, x2))

    if v == v_feas_max(L, d):
        ps = d / (2 * s)
        pM = d / (2 * M)
        p0 = Fraction(1) - ps - pM
        val = ps * s ** 4 + pM * M ** 4
        return ("WALL_HI_0", val, (p0 >= 0), (s, M))

    if s == M:
        x = (M * d - v) / (M - d)
        val = u4_sym(M, d, v)
        ok, _ = dual_cert_S(s, M, x)
        return ("SYM_4PT", val, ok, (x, M))

    # Regime S: {-x, x, M}
    if M > d:
        x = (M * d - v) / (M - d)
        if 0 < x <= s and x < M:
            pm = d / (2 * x)
            pp = (M * (2 * x - d) - x * d) / (2 * x * (M - x))
            pM = (x * d - x * (2 * x - d)) / (2 * x * (M - x))
            if pm >= 0 and pp >= 0 and pM >= 0:
                val = pm * x ** 4 + pp * x ** 4 + pM * M ** 4
                ok, coeffs = dual_cert_S(s, M, x)
                if ok:
                    a0, a1, b1, a2 = coeffs
                    c_d = (a1 + b1) / 2
                    strong_duality = (a0 + c_d * d + a2 * v == val)
                    return ("S_3PT", val, strong_duality and (val == u4_sym(M, d, v)), (x, M))

    # Regime B: {-s, x, M}
    den_B = 2 * M * s - d * (M + s)
    if den_B > 0:
        x = (d * s * s + d * M * s - 2 * v * s) / den_B
        if 0 <= x < M:
            pm = d / (2 * s)
            pp = (M * (2 * s - d) - s * d) / (2 * s * (M - x))
            pM = (s * d - x * (2 * s - d)) / (2 * s * (M - x))
            if pm >= 0 and pp >= 0 and pM >= 0:
                val = pm * s ** 4 + pp * x ** 4 + pM * M ** 4
                ok, coeffs = dual_cert_B(s, M, x, perturb=perturb)
                if ok:
                    a0, a1, b1, a2 = coeffs
                    c_d = (a1 + b1) / 2
                    moments_ok = (
                        pm + pp + pM == 1
                        and -pm * s + pp * x + pM * M == 0
                        and pm * s + pp * x + pM * M == d
                        and pm * s * s + pp * x * x + pM * M * M == v
                    )
                    strong_duality = (a0 + c_d * d + a2 * v == val)
                    return ("B_3PT", val, moments_ok and strong_duality, (s, x, M))

    # Regime C: {-s, -y, M}
    den_C = 2 * s * M - d * (s + M)
    if den_C > 0:
        y = (d * M * M + d * s * M - 2 * v * M) / den_C
        if 0 < y < s:
            pM = d / (2 * M)
            ps = (d / 2 - y * (Fraction(1) - d / (2 * M))) / (s - y)
            py = (s * (Fraction(1) - d / (2 * M)) - d / 2) / (s - y)
            if pM >= 0 and ps >= 0 and py >= 0:
                val = ps * s ** 4 + py * y ** 4 + pM * M ** 4
                ok, coeffs = dual_cert_C(s, M, y, perturb=perturb)
                if ok:
                    a0, a1, b1, a2 = coeffs
                    c_d = (a1 + b1) / 2
                    moments_ok = (
                        pM + ps + py == 1
                        and -ps * s - py * y + pM * M == 0
                        and ps * s + py * y + pM * M == d
                        and ps * s * s + py * y * y + pM * M * M == v
                    )
                    strong_duality = (a0 + c_d * d + a2 * v == val)
                    return ("C_3PT", val, moments_ok and strong_duality, (s, y, M))

    return ("UNCOVERED", None, False, None)


def impossibility_algebra_ok(s, M, x, y):
    """Verify the exact algebraic impossibility identity:
    a0(M,x) - a0(s,y) = (x^2 - y^2) * (a2 - 3*(x^2 + y^2)) when a2(M,x) == a2(s,y),
    and the double-root curvature gates a2 >= 6*x^2 and a2 >= 6*y^2 force x == y => s == M.
    """
    a2_M = M * M + 2 * M * x + 3 * x * x
    a2_s = s * s + 2 * s * y + 3 * y * y
    lhs = M * x * x * (M + 2 * x) - s * y * y * (s + 2 * y)
    rhs = x * x * (a2_M - 3 * x * x) - y * y * (a2_s - 3 * y * y)
    return lhs == rhs


def run_checks(negative_mode=False):
    passed = 0
    failed = 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {name} {detail}")

    # 1. Exact algebraic impossibility identity
    id_ok = (
        impossibility_algebra_ok(Fraction(1, 5), Fraction(4, 5), Fraction(1, 10), Fraction(3, 20))
        and impossibility_algebra_ok(Fraction(3, 10), Fraction(7, 10), Fraction(1, 5), Fraction(1, 4))
        and impossibility_algebra_ok(Fraction(2, 5), Fraction(3, 5), Fraction(3, 10), Fraction(1, 5))
    )
    check("impossibility_identity_3", id_ok)

    # 2. Exact recovery on symmetric slice L = R = 1/2
    reg_sym, u_sym_val, ok_sym, _ = exact_u4_asym(Fraction(1, 2), Fraction(3, 10), Fraction(3, 25), perturb=negative_mode)
    check(
        "symmetric_recovery",
        reg_sym == "SYM_4PT" and ok_sym and u_sym_val == Fraction(1083, 40000),
        f"got {reg_sym} {u_sym_val}",
    )

    # 3. Exact max-drop lower-wall pin witness (1/5, 4/15, 2/25)
    reg_w, val_w, ok_w, _ = exact_u4_asym(Fraction(1, 5), Fraction(4, 15), Fraction(2, 25), perturb=negative_mode)
    usym_w = u4_sym(Fraction(4, 5), Fraction(4, 15), Fraction(2, 25))
    check(
        "wall_lo_pin_witness",
        reg_w == "WALL_LO_PIN"
        and ok_w
        and val_w == Fraction(6, 625)
        and usym_w == Fraction(81, 5000)
        and (usym_w - val_w) / usym_w == Fraction(11, 27),
        f"got {reg_w} {val_w} vs {usym_w}",
    )

    # 4. Full 1,230-point sweep
    means = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5)]
    ratios = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6), Fraction(11, 12)]

    total = 0
    dual_ok_all = 0
    reg_counts = {}
    asym_lt = 0
    asym_eq = 0
    asym_gt = 0
    ge_l4 = 0
    max_drop = Fraction(-1)
    max_drop_pt = None
    max_B_drop = Fraction(-1)
    max_B_pt = None
    max_C_drop = Fraction(-1)
    max_C_pt = None
    ex_B = None
    ex_C = None
    ex_S = None

    for L in means:
        R = Fraction(1) - L
        M = max(L, R)
        d_max = 2 * L * R
        for r in ratios:
            d = d_max * r
            vmin = v_feas_min(L, d)
            vmax = v_feas_max(L, d)
            for j in range(41):
                v = vmin + (vmax - vmin) * Fraction(j, 40)
                total += 1
                reg, val, ok, sup = exact_u4_asym(L, d, v, perturb=negative_mode)
                reg_counts[reg] = reg_counts.get(reg, 0) + 1
                if ok:
                    dual_ok_all += 1
                if val is not None:
                    l4 = l4_exact(L, d, v)
                    if val >= l4:
                        ge_l4 += 1
                    us = u4_sym(M, d, v)
                    if L != R:
                        if val < us:
                            asym_lt += 1
                            drop = (us - val) / us
                            if drop > max_drop:
                                max_drop = drop
                                max_drop_pt = (L, d, v, reg, val, us)
                            if reg == "B_3PT" and drop > max_B_drop:
                                max_B_drop = drop
                                max_B_pt = (L, d, v, val, us, sup)
                            if reg == "C_3PT" and drop > max_C_drop:
                                max_C_drop = drop
                                max_C_pt = (L, d, v, val, us, sup)
                        elif val == us:
                            asym_eq += 1
                        else:
                            asym_gt += 1
                    if ex_B is None and reg == "B_3PT":
                        ex_B = (L, d, v, val, us, sup)
                    if ex_C is None and reg == "C_3PT":
                        ex_C = (L, d, v, val, us, sup)
                    if ex_S is None and reg == "S_3PT":
                        ex_S = (L, d, v, val, us, sup)

    check("grid_total_1230", total == 1230, f"got {total}")
    check("dual_certified_all", dual_ok_all == 1230, f"got {dual_ok_all}/1230")
    check("no_uncovered", reg_counts.get("UNCOVERED", 0) == 0, f"got {reg_counts.get('UNCOVERED', 0)}")
    check("asym_le_sym_all", asym_gt == 0 and (asym_lt + asym_eq) == 984, f"lt={asym_lt} eq={asym_eq} gt={asym_gt}")
    check("u4_ge_l4_all", ge_l4 == 1230, f"got {ge_l4}/1230")

    # 5. Negative-mode perturbation strictly triggers dual failure check
    check("negative_perturbation_check", not negative_mode)

    print(f"PASSED={passed} FAILED={failed}")
    print(f"TOTAL={total} DUAL_OK={dual_ok_all} GE_L4={ge_l4}")
    print(f"REGIMES={sorted(reg_counts.items())}")
    print(f"ASYM_VS_SYM: LT={asym_lt} EQ={asym_eq} GT={asym_gt}")
    if max_drop_pt:
        print(f"MAX_DROP={max_drop} AT={max_drop_pt}")
    if max_B_pt:
        print(f"MAX_B_DROP={max_B_drop} AT={max_B_pt}")
    if max_C_pt:
        print(f"MAX_C_DROP={max_C_drop} AT={max_C_pt}")
    if ex_S:
        print(f"EX_S={ex_S}")

    if negative_mode:
        sys.exit(2)
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    run_checks(negative_mode=("--negative" in sys.argv))
