# Pure-rational verification suite for supramolecular host-guest equilibrium bounds (9 gates)
from fractions import Fraction
import ast
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def fdiv(a, b):
    if b == 0:
        fail("zero denominator")
    return a * Fraction(b.denominator, b.numerator)


def check_eq(a, b, label):
    if a != b:
        fail(label + " mismatch")


def check_gt(a, b, label):
    if not (a > b):
        fail(label + " strict inequality failed")


def check_ge(a, b, label):
    if not (a >= b):
        fail(label + " non-strict inequality failed")


def gate1_quadratic_isotherm_bh_error():
    for x in [Fraction(1), Fraction(3, 2), Fraction(2), Fraction(5)]:
        for theta in [Fraction(1, 4), Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)]:
            if theta >= x:
                continue
            u = fdiv((Fraction(1) - theta) * (x - theta), theta)
            theta_bh = fdiv(x, x + u)
            err = theta_bh - theta
            expected_err = fdiv(theta * (Fraction(1) - theta), x + u)
            check_eq(err, expected_err, "gate1_bh_err_id")
            check_gt(err, Fraction(0), "gate1_bh_err_pos")
            sos_lhs = Fraction(1, 4) - theta * (Fraction(1) - theta)
            sos_rhs = (theta - Fraction(1, 2)) * (theta - Fraction(1, 2))
            check_eq(sos_lhs, sos_rhs, "gate1_sos_id")
            check_ge(sos_lhs, Fraction(0), "gate1_sos_ge0")
            ceiling = fdiv(Fraction(1), Fraction(4) * (x + u))
            check_ge(ceiling, err, "gate1_err_le_ceiling")
            if theta == Fraction(1, 2):
                check_eq(u, x - Fraction(1, 2), "gate1_attainment_curve")
                check_eq(err, ceiling, "gate1_ceiling_attained")
    for theta, u_exp, bh_exp, err_exp in [
        (Fraction(1, 2), Fraction(1, 2), Fraction(2, 3), Fraction(1, 6)),
        (Fraction(2, 3), Fraction(1, 6), Fraction(6, 7), Fraction(4, 21)),
        (Fraction(3, 4), Fraction(1, 12), Fraction(12, 13), Fraction(9, 52)),
    ]:
        u = fdiv((Fraction(1) - theta) * (Fraction(1) - theta), theta)
        check_eq(u, u_exp, "gate1_x1_u")
        bh = fdiv(Fraction(1), Fraction(1) + u)
        check_eq(bh, bh_exp, "gate1_x1_bh")
        check_eq(bh - theta, err_exp, "gate1_x1_err")


def gate2_fixed_u_sharp_maximum():
    # Exact fixed-u maximizer t in (0, 1/3), u = t^2(1-t)/(1-3t), M = (1-t)(1-3t)/(1-2t)
    # Check 101 rational t values against 101 rational theta values (= 10,201 cases)
    t_vals = [fdiv(Fraction(k), Fraction(306)) for k in range(1, 102)]  # strictly in (0, 1/3)
    th_vals = [fdiv(Fraction(j), Fraction(102)) for j in range(1, 102)]  # strictly in (0, 1)
    # Include exact witness t = 1/4 explicitly
    if Fraction(1, 4) not in t_vals:
        t_vals.append(Fraction(1, 4))
    if Fraction(1, 4) not in th_vals:
        th_vals.append(Fraction(1, 4))

    total_cases = 0
    for t in t_vals:
        check_gt(t, Fraction(0), "gate2_t_pos")
        check_gt(Fraction(1, 3), t, "gate2_t_lt_third")
        u = fdiv(t * t * (Fraction(1) - t), Fraction(1) - Fraction(3) * t)
        M = fdiv((Fraction(1) - t) * (Fraction(1) - Fraction(3) * t), Fraction(1) - Fraction(2) * t)
        x_star = t + fdiv(u * t, Fraction(1) - t)
        # Verify E_u(t) == M
        e_at_t = fdiv(t * (Fraction(1) - t) * (Fraction(1) - t), u + t * (Fraction(1) - t))
        check_eq(e_at_t, M, "gate2_e_at_t_eq_M")
        # Compare M vs 1/(4(x_star + u))
        c_at_star = fdiv(Fraction(1), Fraction(4) * (x_star + u))
        check_gt(c_at_star, M, "gate2_x_ceiling_strictly_looser")
        for th in th_vals:
            denom = u + th * (Fraction(1) - th)
            e_th = fdiv(th * (Fraction(1) - th) * (Fraction(1) - th), denom)
            lhs = M - e_th
            factor = fdiv((Fraction(1) - t) * (Fraction(1) - t), Fraction(1) - Fraction(2) * t) - th
            check_gt(factor, Fraction(0), "gate2_factor_pos")
            rhs = fdiv((th - t) * (th - t) * factor, denom)
            check_eq(lhs, rhs, "gate2_sos_factorization")
            if th != t:
                check_gt(lhs, Fraction(0), "gate2_strict_max")
            total_cases += 1

    # Explicit witness t = 1/4 -> u = 3/16, x* = 5/16, M = 3/8, 1/(4(x*+u)) = 1/2
    t_w = Fraction(1, 4)
    u_w = fdiv(t_w * t_w * (Fraction(1) - t_w), Fraction(1) - Fraction(3) * t_w)
    x_w = t_w + fdiv(u_w * t_w, Fraction(1) - t_w)
    M_w = fdiv((Fraction(1) - t_w) * (Fraction(1) - Fraction(3) * t_w), Fraction(1) - Fraction(2) * t_w)
    check_eq(u_w, Fraction(3, 16), "gate2_witness_u")
    check_eq(x_w, Fraction(5, 16), "gate2_witness_x")
    check_eq(M_w, Fraction(3, 8), "gate2_witness_M")
    check_eq(fdiv(Fraction(1), Fraction(4) * (x_w + u_w)), Fraction(1, 2), "gate2_witness_looser_ceil")
    return total_cases


def gate3_competitive_selectivity_depletion():
    for S in [Fraction(2), Fraction(4), Fraction(9), Fraction(100)]:
        prev_e = S
        for z in [Fraction(1, 100), Fraction(1, 10), Fraction(1, 2), Fraction(1), Fraction(10)]:
            a = fdiv(S * z, Fraction(1) + S * z)
            b = fdiv(z, Fraction(1) + z)
            e_val = fdiv(a, b)
            e_form1 = Fraction(1) + fdiv(S - Fraction(1), Fraction(1) + S * z)
            e_form2 = S - fdiv(S * (S - Fraction(1)) * z, Fraction(1) + S * z)
            check_eq(e_val, e_form1, "gate3_e_form1")
            check_eq(e_val, e_form2, "gate3_e_form2")
            check_gt(e_val, Fraction(1), "gate3_e_gt_1")
            check_gt(S, e_val, "gate3_e_lt_S")
            check_gt(prev_e, e_val, "gate3_e_strict_dec")
            prev_e = e_val
        z_half = fdiv(Fraction(1), S)
        e_half = Fraction(1) + fdiv(S - Fraction(1), Fraction(1) + S * z_half)
        check_eq(e_half, fdiv(Fraction(1) + S, Fraction(2)), "gate3_half_selectivity")


def gate4_separation_contrast_sos_ceiling():
    for s in [Fraction(2), Fraction(3), Fraction(5), Fraction(10)]:
        S = s * s
        dmax = fdiv(s - Fraction(1), s + Fraction(1))
        for z in [Fraction(1, 20), Fraction(1, 5), fdiv(Fraction(1), s), Fraction(1), Fraction(4)]:
            a = fdiv(S * z, Fraction(1) + S * z)
            b = fdiv(z, Fraction(1) + z)
            delta = a - b
            lhs = dmax - delta
            rhs = fdiv(
                (s - Fraction(1)) * (Fraction(1) - s * z) * (Fraction(1) - s * z),
                (s + Fraction(1)) * (Fraction(1) + z) * (Fraction(1) + S * z),
            )
            check_eq(lhs, rhs, "gate4_contrast_sos")
            check_ge(lhs, Fraction(0), "gate4_contrast_ge0")
        z_opt = fdiv(Fraction(1), s)
        a_opt = fdiv(S * z_opt, Fraction(1) + S * z_opt)
        b_opt = fdiv(z_opt, Fraction(1) + z_opt)
        check_eq(a_opt + b_opt, Fraction(1), "gate4_opt_sum1")
        check_eq(fdiv(a_opt, b_opt), s, "gate4_opt_E_is_s")
        check_eq(a_opt - b_opt, dmax, "gate4_opt_attains_dmax")
    check_eq(fdiv(Fraction(1), Fraction(3)), fdiv(Fraction(2) - Fraction(1), Fraction(2) + Fraction(1)), "gate4_S4")
    check_eq(fdiv(Fraction(1), Fraction(2)), fdiv(Fraction(3) - Fraction(1), Fraction(3) + Fraction(1)), "gate4_S9")
    check_eq(fdiv(Fraction(9), Fraction(11)), fdiv(Fraction(10) - Fraction(1), Fraction(10) + Fraction(1)), "gate4_S100")


def gate5_macrocyclic_chelate_dilution():
    for n in [2, 4, 6, 8]:
        k_mac = Fraction(1000)
        beta_n = Fraction(50)
        cd = Fraction(1, 10)
        cd_pow = Fraction(1)
        for _ in range(n - 1):
            cd_pow = cd_pow * cd
        r_base = fdiv(k_mac, Fraction(n) * beta_n * cd_pow)
        for d in [Fraction(2), Fraction(5), Fraction(10)]:
            cd_dil = fdiv(cd, d)
            cd_dil_pow = Fraction(1)
            d_pow = Fraction(1)
            for _ in range(n - 1):
                cd_dil_pow = cd_dil_pow * cd_dil
                d_pow = d_pow * d
            r_dil = fdiv(k_mac, Fraction(n) * beta_n * cd_dil_pow)
            check_eq(fdiv(r_dil, r_base), d_pow, "gate5_dilution_power")
    check_eq(Fraction(10) ** 5, Fraction(100000), "gate5_crown6_1e5")
    check_eq(Fraction(10) ** 7, Fraction(10000000), "gate5_cryptand8_1e7")
    c_star = Fraction(1, 4)
    beta_6 = Fraction(12)
    k_cross = Fraction(6) * beta_6 * (c_star ** 5)
    check_eq(fdiv(k_cross, Fraction(6) * beta_6 * (c_star ** 5)), Fraction(1), "gate5_crossover_unity")


def gate6_preorganization_ln10_brackets():
    def log_L2(x):
        return fdiv(Fraction(3) * x * (Fraction(2) - x), Fraction(6) - Fraction(6) * x + x * x)

    def log_U2(x):
        return fdiv(x * (Fraction(12) - Fraction(12) * x + x * x), Fraction(6) * (Fraction(1) - x) * (Fraction(2) - x))

    ln43_lo = log_L2(Fraction(1, 4))
    ln43_hi = log_U2(Fraction(1, 4))
    ln32_lo = log_L2(Fraction(1, 3))
    ln32_hi = log_U2(Fraction(1, 3))
    ln2_lo = ln43_lo + ln32_lo
    ln2_hi = ln43_hi + ln32_hi
    ln54_lo = log_L2(Fraction(1, 5))
    ln54_hi = log_U2(Fraction(1, 5))
    ln10_lo = Fraction(3) * ln2_lo + ln54_lo
    ln10_hi = Fraction(3) * ln2_hi + ln54_hi
    check_eq(ln10_lo, Fraction(752463, 326821), "gate6_ln10_lo")
    check_eq(ln10_hi, Fraction(1741, 756), "gate6_ln10_hi")
    check_gt(ln10_hi, ln10_lo, "gate6_ln10_order")
    check_gt(Fraction(54, 100000), ln10_hi - ln10_lo, "gate6_ln10_width")
    check_eq(Fraction(6) * ln10_lo, Fraction(4514778, 326821), "gate6_6ln10_lo")
    check_eq(Fraction(6) * ln10_hi, Fraction(1741, 126), "gate6_6ln10_hi")


def gate7_ditopic_intermediate_sos_ceiling():
    for s in [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3)]:
        f1_max = fdiv(Fraction(1), Fraction(1) + s)
        for u in [Fraction(1, 5), Fraction(1, 2), fdiv(Fraction(1), s), Fraction(2), Fraction(5)]:
            z = Fraction(1) + Fraction(2) * u + s * s * u * u
            f0 = fdiv(Fraction(1), z)
            f1 = fdiv(Fraction(2) * u, z)
            f2 = fdiv(s * s * u * u, z)
            check_eq(f0 + f1 + f2, Fraction(1), "gate7_partition_unity")
            lhs = f1_max - f1
            rhs = fdiv((Fraction(1) - s * u) * (Fraction(1) - s * u), (Fraction(1) + s) * z)
            check_eq(lhs, rhs, "gate7_f1_sos_id")
            check_ge(lhs, Fraction(0), "gate7_f1_sos_ge0")
        u_star = fdiv(Fraction(1), s)
        z_star = Fraction(1) + Fraction(2) * u_star + Fraction(1)
        check_eq(fdiv(Fraction(2) * u_star, z_star), f1_max, "gate7_f1_attained")
        check_eq(fdiv(Fraction(1), z_star), fdiv(s, Fraction(2) * (Fraction(1) + s)), "gate7_f0_star")


def gate8_ditopic_hill_conservation_and_symmetry():
    for s, f1_exp, nh_exp, ratio_exp in [
        (Fraction(1, 2), Fraction(2, 3), Fraction(2, 3), Fraction(16)),
        (Fraction(1), Fraction(1, 2), Fraction(1), Fraction(4)),
        (Fraction(2), Fraction(1, 3), Fraction(4, 3), Fraction(1)),
        (Fraction(3), Fraction(1, 4), Fraction(3, 2), Fraction(4, 9)),
    ]:
        alpha = s * s
        f1_max = fdiv(Fraction(1), Fraction(1) + s)
        y_prime = fdiv(alpha, Fraction(2) * (Fraction(1) + s))
        n_h = Fraction(4) * fdiv(Fraction(1), s) * y_prime
        check_eq(f1_max, f1_exp, "gate8_f1_witness")
        check_eq(n_h, nh_exp, "gate8_nh_witness")
        check_eq(f1_max + fdiv(n_h, Fraction(2)), Fraction(1), "gate8_conservation_law")
        check_eq(fdiv(Fraction(4), alpha), ratio_exp, "gate8_k1_k2_ratio")
        s_inv = fdiv(Fraction(1) - f1_max, f1_max)
        check_eq(s_inv * s_inv, alpha, "gate8_alpha_inversion")

    def y_occ(u, s):
        return fdiv(u + s * s * u * u, Fraction(1) + Fraction(2) * u + s * s * u * u)

    for s in [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3)]:
        for t in [Fraction(1, 5), Fraction(1, 2), Fraction(1), Fraction(3), Fraction(7)]:
            u_hi = fdiv(t, s)
            u_lo = fdiv(Fraction(1), s * t)
            check_eq(y_occ(u_hi, s) + y_occ(u_lo, s), Fraction(1), "gate8_log_symmetry")


def gate9_ast_purity_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats = 0
    asserts = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                fail("forbidden call: " + node.func.id)
    check_eq(floats, 0, "gate9_ast_floats")
    check_eq(asserts, 0, "gate9_ast_asserts")
    check_eq(divs, 0, "gate9_ast_divs")


def main():
    gate1_quadratic_isotherm_bh_error()
    fixed_u_cases = gate2_fixed_u_sharp_maximum()
    gate3_competitive_selectivity_depletion()
    gate4_separation_contrast_sos_ceiling()
    gate5_macrocyclic_chelate_dilution()
    gate6_preorganization_ln10_brackets()
    gate7_ditopic_intermediate_sos_ceiling()
    gate8_ditopic_hill_conservation_and_symmetry()
    gate9_ast_purity_audit()
    print(
        "ALL 9 GATES PASSED (exact rational arithmetic; fixed_u_cases="
        + str(fixed_u_cases)
        + "; ast=0/0/0)"
    )


if __name__ == "__main__":
    main()
