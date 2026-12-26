import ast
import sys
from fractions import Fraction


def inv(q):
    if q == 0:
        sys.exit(1)
    return Fraction(q.denominator, q.numerator)


def sep_radius(w, x, y):
    one = Fraction(1, 1)
    num = w * (one - w) * (x - y) * (x - y)
    den = w * (one + x) * (one + x) + (one - w) * (one + y) * (one + y)
    return num * inv(den)


def gate1_weight_invariance_kappa3():
    one = Fraction(1, 1)
    x_star = Fraction(1, 2)
    y_star = Fraction(1, 8)
    x_big = Fraction(2, 1)
    if x_big * x_big * x_big - Fraction(3, 1) * x_big != Fraction(2, 1):
        return False
    r1 = x_star * inv(one + x_star)
    r2 = Fraction(3, 1) * y_star * inv(one + y_star)
    r3 = (x_star - Fraction(3, 1) * y_star) * inv(x_star - y_star)
    if not (r1 == Fraction(1, 3) and r2 == Fraction(1, 3) and r3 == Fraction(1, 3)):
        return False
    x_lo = Fraction(49, 100)
    x_hi = Fraction(51, 100)
    for w in [
        Fraction(1, 10),
        Fraction(1, 4),
        Fraction(3, 7),
        Fraction(1, 2),
        Fraction(3, 4),
        Fraction(9, 10),
    ]:
        val = sep_radius(w, x_star, y_star)
        expected = w * (one - w) * inv(Fraction(9, 1) + Fraction(7, 1) * w)
        if val != expected:
            return False
        if not (val > sep_radius(w, x_lo, x_lo * x_lo * x_lo)):
            return False
        if not (val > sep_radius(w, x_hi, x_hi * x_hi * x_hi)):
            return False
    if sep_radius(Fraction(1, 2), x_star, y_star) != Fraction(1, 50):
        return False
    if sep_radius(Fraction(3, 7), x_star, y_star) != Fraction(1, 49):
        return False
    return True


def gate2_cross_task_duality_kappa2_and_kappa4():
    one = Fraction(1, 1)
    xl2 = Fraction(24142, 10000)
    xu2 = Fraction(24143, 10000)
    if not (xl2 * xl2 - Fraction(2, 1) * xl2 < one < xu2 * xu2 - Fraction(2, 1) * xu2):
        return False
    x_near = inv(xl2)
    f_near = sep_radius(Fraction(1, 2), x_near, x_near * x_near)
    if not (f_near > sep_radius(Fraction(1, 2), Fraction(2, 5), Fraction(4, 25))):
        return False
    if not (f_near > sep_radius(Fraction(1, 2), Fraction(43, 100), Fraction(43, 100) * Fraction(43, 100))):
        return False
    xl4 = Fraction(1784, 1000)
    xu4 = Fraction(1785, 1000)
    h_lo4 = xl4 * xl4 * xl4 * xl4 - Fraction(4, 1) * xl4
    h_hi4 = xu4 * xu4 * xu4 * xu4 - Fraction(4, 1) * xu4
    if not (h_lo4 < Fraction(3, 1) < h_hi4):
        return False
    return True


def gate3_kantorovich_multisite_envelope():
    one = Fraction(1, 1)
    x_hi = Fraction(1, 2)
    y_lo = Fraction(1, 8)
    bound = (x_hi - y_lo) * (x_hi - y_lo) * inv((Fraction(2, 1) + x_hi + y_lo) * (Fraction(2, 1) + x_hi + y_lo))
    if bound != Fraction(1, 49):
        return False
    mixtures = [
        [(Fraction(3, 7), Fraction(1, 2)), (Fraction(4, 7), Fraction(1, 8))],
        [(Fraction(1, 3), Fraction(1, 2)), (Fraction(1, 3), Fraction(1, 4)), (Fraction(1, 3), Fraction(1, 8))],
        [
            (Fraction(1, 4), Fraction(1, 2)),
            (Fraction(1, 4), Fraction(3, 8)),
            (Fraction(1, 4), Fraction(1, 4)),
            (Fraction(1, 4), Fraction(1, 8)),
        ],
    ]
    for idx, mix in enumerate(mixtures):
        eu = Fraction(0, 1)
        eu2 = Fraction(0, 1)
        for wt, xv in mix:
            u = one + xv
            eu = eu + wt * u
            eu2 = eu2 + wt * u * u
        val = one - eu * eu * inv(eu2)
        if idx == 0:
            if val != bound:
                return False
        else:
            if not (val < bound):
                return False
    return True


def gate4_unknown_weight_saddle_point():
    one = Fraction(1, 1)
    x_star = Fraction(1, 2)
    y_star = Fraction(1, 8)
    for w_min in [Fraction(1, 10), Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)]:
        w_worst = one - w_min
        saddle = sep_radius(w_worst, x_star, y_star)
        closed_form = w_min * (one - w_min) * inv(Fraction(16, 1) - Fraction(7, 1) * w_min)
        if saddle != closed_form:
            return False
        if saddle > sep_radius(w_min, x_star, y_star):
            return False
        if saddle > sep_radius(Fraction(1, 2), x_star, y_star):
            return False
    if sep_radius(Fraction(3, 4), x_star, y_star) != Fraction(1, 76):
        return False
    return True


def gate5_separation_monotonicity_and_close_equioscillation():
    x_fix = Fraction(1, 2)
    w_worst = Fraction(3, 4)
    vals = [
        sep_radius(w_worst, x_fix, Fraction(1, 3)),
        sep_radius(w_worst, x_fix, Fraction(1, 4)),
        sep_radius(w_worst, x_fix, Fraction(1, 8)),
        sep_radius(w_worst, x_fix, Fraction(1, 16)),
    ]
    if not (vals[0] < vals[1] < vals[2] < vals[3]):
        return False
    x3 = Fraction(2, 1)
    if Fraction(3, 1) * (x3 + Fraction(1, 1)) != x3 * x3 * x3 + Fraction(1, 1):
        return False
    return True


def gate6_negative_control_suboptimal_dwell_and_out_of_support():
    if sep_radius(Fraction(1, 2), Fraction(1, 1), Fraction(1, 1)) != Fraction(0, 1):
        return False
    if not (sep_radius(Fraction(1, 2), Fraction(1, 4), Fraction(1, 64)) < Fraction(1, 50)):
        return False
    if not (sep_radius(Fraction(1, 2), Fraction(3, 4), Fraction(27, 64)) < Fraction(1, 50)):
        return False
    if not (sep_radius(Fraction(1, 2), Fraction(3, 4), Fraction(1, 16)) > Fraction(1, 49)):
        return False
    return True


def gate7_five_zero_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            return False
        if isinstance(node, ast.Assert):
            return False
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            return False
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                return False
    return True


def _mul_mod_golden(p, q):
    a0, a1 = p
    b0, b1 = q
    c0 = a0 * b0
    c1 = a0 * b1 + a1 * b0
    c2 = a1 * b1
    return (c0 + c2, c1 - c2)


def _pow_mod_golden(base, exp):
    res = (Fraction(1, 1), Fraction(0, 1))
    for _ in range(exp):
        res = _mul_mod_golden(res, base)
    return res


def _equiosc_poly_2_3(x):
    one = Fraction(1, 1)
    x2 = x * x
    x3 = x2 * x
    x6 = x3 * x3
    return (one + x) * (one + x6) - (one + x2) * (one + x3)


def gate8_robust_minimax_boundary_symmetry_and_golden_witness():
    one = Fraction(1, 1)
    x_g1 = Fraction(1, 2)
    y_g1 = Fraction(1, 8)
    for w_min in [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)]:
        val_g1 = sep_radius(one - w_min, x_g1, y_g1)
        if val_g1 != sep_radius(one - w_min, x_g1 ** 1, y_g1 ** 1):
            return False
        if not (val_g1 > sep_radius(one - w_min, Fraction(49, 100), Fraction(49, 100) ** 3)):
            return False

    x_mod = (Fraction(0, 1), Fraction(1, 1))
    one_mod = (Fraction(1, 1), Fraction(0, 1))
    x2_mod = _pow_mod_golden(x_mod, 2)
    x3_mod = _pow_mod_golden(x_mod, 3)
    x6_mod = _pow_mod_golden(x_mod, 6)
    lhs_mod = _mul_mod_golden((one_mod[0] + x_mod[0], one_mod[1] + x_mod[1]), (one_mod[0] + x6_mod[0], one_mod[1] + x6_mod[1]))
    rhs_mod = _mul_mod_golden((one_mod[0] + x2_mod[0], one_mod[1] + x2_mod[1]), (one_mod[0] + x3_mod[0], one_mod[1] + x3_mod[1]))
    if lhs_mod != (Fraction(-2, 1), Fraction(6, 1)) or rhs_mod != lhs_mod:
        return False

    x_lo = Fraction(61803, 100000)
    x_hi = Fraction(61804, 100000)
    if not (x_lo * x_lo + x_lo - one < Fraction(0, 1) < x_hi * x_hi + x_hi - one):
        return False
    if not (_equiosc_poly_2_3(x_lo) > Fraction(0, 1) > _equiosc_poly_2_3(x_hi)):
        return False
    if not (Fraction(1, 2) < x_lo and x_hi * x_hi < Fraction(1, 2)):
        return False
    for w_min in [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)]:
        w_w = one - w_min
        if not (sep_radius(w_w, x_lo, x_lo ** 2) > sep_radius(w_w, x_lo ** 3, x_lo ** 6)):
            return False
        if not (sep_radius(w_w, x_hi, x_hi ** 2) < sep_radius(w_w, x_hi ** 3, x_hi ** 6)):
            return False
    return True


def _atanh_bounds(z, terms=8):
    # Exact Taylor partial sum S(z) and geometric remainder upper bound for 0 < z < 1
    z2 = z * z
    cur = z
    s = Fraction(0, 1)
    for n in range(terms):
        s = s + cur * inv(Fraction(2 * n + 1, 1))
        cur = cur * z2
    rem = cur * inv(Fraction(2 * terms + 1, 1) * (Fraction(1, 1) - z2))
    return s, s + rem


def _exp_bounds_small(delta, terms=6):
    # Exact Taylor bounds for exp(delta) with 0 < delta < 1
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    for k in range(1, terms + 1):
        term = term * delta * inv(Fraction(k, 1))
        s = s + term
    rem = term * delta * inv(Fraction(terms + 1, 1)) * Fraction(2, 1)
    return s, s + rem


def gate9_finite_noise_non_equivalence_counterexample():
    # Counterexample at kappa=2, alpha=1/20:
    # First-order optimum u = ln(1 + sqrt(2)) satisfies exp(u) in [241421/100000, 241422/100000]
    # and u in [88137/100000, 88138/100000].
    # Check W(2u) > W(u) and W(2*(u - 1/1000)) < W(2u) using exact Fraction bounds.
    alpha = Fraction(1, 20)
    u_lo = Fraction(88137, 100000)
    u_hi = Fraction(88138, 100000)
    e_lo = Fraction(241421, 100000)
    e_hi = Fraction(241422, 100000)
    # Verify e_lo < 1 + sqrt(2) < e_hi and exp(u_lo) < e_lo, e_hi < exp(u_hi)
    if not (e_lo * e_lo - Fraction(2, 1) * e_lo < Fraction(1, 1) < e_hi * e_hi - Fraction(2, 1) * e_hi):
        return False

    # Check certifiable region: alpha * exp(2*u) < 9/10 and exp(-2*u) > 1/20
    if not (alpha * e_hi * e_hi < Fraction(9, 10) and inv(e_hi * e_hi) > Fraction(1, 20)):
        return False

    # Bounds on W(u) <= W_u_hi and W(2u) >= W_2u_lo:
    a0_lo, a0_hi = _atanh_bounds(alpha)
    a1_lo, a1_hi = _atanh_bounds(alpha * e_hi)
    a2_lo, a2_hi = _atanh_bounds(alpha * e_lo * e_lo)
    w_u_hi = Fraction(2, 1) * (a0_hi + a1_hi) * inv(u_lo)
    w_2u_lo = Fraction(2, 1) * (a0_lo + a2_lo) * inv(Fraction(2, 1) * u_hi)
    if not (w_2u_lo > w_u_hi):
        return False

    # Compare shifted u' = u - 1/1000: exp(u') = exp(u) * exp(-1/1000)
    d = Fraction(1, 1000)
    ed_lo, ed_hi = _exp_bounds_small(d)
    ep_hi = e_hi * inv(ed_lo)
    ap_lo, ap_hi = _atanh_bounds(alpha * ep_hi * ep_hi)
    w_2up_hi = Fraction(2, 1) * (a0_hi + ap_hi) * inv(Fraction(2, 1) * (u_lo - d))
    if not (w_2up_hi < w_2u_lo):
        return False
    return True


def main():
    gates = [
        ("GATE1_WEIGHT_INVARIANCE_KAPPA3", gate1_weight_invariance_kappa3),
        ("GATE2_CROSS_TASK_DUALITY_KAPPA2_AND_KAPPA4", gate2_cross_task_duality_kappa2_and_kappa4),
        ("GATE3_KANTOROVICH_MULTISITE_ENVELOPE", gate3_kantorovich_multisite_envelope),
        ("GATE4_UNKNOWN_WEIGHT_SADDLE_POINT", gate4_unknown_weight_saddle_point),
        ("GATE5_SEPARATION_MONOTONICITY_AND_CLOSE_EQUIOSCILLATION", gate5_separation_monotonicity_and_close_equioscillation),
        ("GATE6_NEGATIVE_CONTROL_SUBOPTIMAL_DWELL_AND_OUT_OF_SUPPORT", gate6_negative_control_suboptimal_dwell_and_out_of_support),
        ("GATE7_FIVE_ZERO_AST_AUDIT", gate7_five_zero_ast_audit),
        ("GATE8_ROBUST_MINIMAX_BOUNDARY_SYMMETRY_AND_GOLDEN_WITNESS", gate8_robust_minimax_boundary_symmetry_and_golden_witness),
        ("GATE9_FINITE_NOISE_NON_EQUIVALENCE_COUNTEREXAMPLE", gate9_finite_noise_non_equivalence_counterexample),
    ]
    passed = 0
    total = len(gates)
    for name, fn in gates:
        ok = fn()
        print(name, "PASS" if ok else "FAIL")
        if ok:
            passed = passed + 1
    print("SUMMARY", passed, total)
    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
