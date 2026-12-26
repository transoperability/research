# VERIFIER_CLAIM: Pauling Chemical Bond Theorems 1-4 and Multi-Component Bond-Order Distortion Theorem 5 | EXPECTED: PASS
import ast
import sys
from fractions import Fraction


def fdiv(num, den):
    if den == 0:
        sys.exit(1)
    fden = Fraction(den)
    return Fraction(num) * Fraction(fden.denominator, fden.numerator)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    div_count = 0
    assert_count = 0
    float_const_count = 0
    bad_builtins = 0
    forbidden = ("fl" + "oat", "ev" + "al", "ex" + "ec", "com" + "pile")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            div_count += 1
        elif isinstance(node, ast.Assert):
            assert_count += 1
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            float_const_count += 1
        elif isinstance(node, ast.Name) and node.id in forbidden:
            if isinstance(node.ctx, ast.Load):
                bad_builtins += 1
    return div_count, assert_count, float_const_count + bad_builtins


def main():
    passed = 0
    overall = True

    def check(cond, label):
        nonlocal passed, overall
        if not cond:
            overall = False
            print("FAIL:", label)
            sys.exit(1)
        passed += 1

    # Gate 0: AST self-audit (zero float, zero ast.Div, zero assert, zero eval/exec)
    d_cnt, a_cnt, f_cnt = ast_self_audit(__file__)
    check(d_cnt == 0 and a_cnt == 0 and f_cnt == 0, "G0_ast_self_audit")

    # Gate 1: Theorem 1 arithmetic-vs-geometric baseline SOS defect
    for x_num in range(1, 8):
        for y_num in range(1, 8):
            x = Fraction(x_num, 3)
            y = Fraction(y_num, 4)
            am = fdiv(x * x + y * y, 2)
            gm = x * y
            diff = am - gm
            expected = fdiv((x - y) ** 2, 2)
            check(diff == expected and diff >= 0, "G1_am_gm_sos")

    # Gate 2: Theorem 1 squared relative discrepancy (AM^2 - GM^2)/GM^2 = (q-1)^2/(4q)
    for q_num in range(1, 15):
        q = Fraction(q_num, 3)
        am_sq_over_gm_sq = fdiv((q + 1) ** 2, 4 * q)
        rel_sq = am_sq_over_gm_sq - 1
        expected = fdiv((q - 1) ** 2, 4 * q)
        check(rel_sq == expected and rel_sq >= 0, "G2_rel_disc")
    check(fdiv((Fraction(4, 1) - 1) ** 2, 4 * Fraction(4, 1)) == Fraction(1, 4) * (2 + Fraction(1, 4)), "G2_q4_exact")

    # Gate 3: Theorem 2 ionic-character rational sandwich gap U(u) - L(u) = u^3 / ((2+u)(2+2u+u^2))
    for n in range(1, 21):
        u = Fraction(n, 8)
        L = fdiv(u * (2 + u), 2 + 2 * u + u * u)
        U = fdiv(2 * u, 2 + u)
        gap_direct = U - L
        gap_formula = fdiv(u ** 3, (2 + u) * (2 + 2 * u + u * u))
        check(gap_direct == gap_formula and gap_direct > 0, "G3_ionic_gap")

    # Gate 4: Theorem 2 inflection bracket (5/13, 2/5) and 50%-ionicity bracket 8/3 < d_50^2 < 3
    u_inf = Fraction(1, 2)
    L_inf = fdiv(u_inf * (2 + u_inf), 2 + 2 * u_inf + u_inf * u_inf)
    U_inf = fdiv(2 * u_inf, 2 + u_inf)
    check(L_inf == Fraction(5, 13) and U_inf == Fraction(2, 5) and U_inf - L_inf == Fraction(1, 65), "G4_inflection")
    u_lo = Fraction(2, 3)
    u_hi = Fraction(3, 4)
    U_lo = fdiv(2 * u_lo, 2 + u_lo)
    L_hi = fdiv(u_hi * (2 + u_hi), 2 + 2 * u_hi + u_hi * u_hi)
    check(U_lo == Fraction(1, 2) and L_hi == Fraction(33, 65) and L_hi > Fraction(1, 2), "G4_d50_bracket")
    check(4 * u_lo == Fraction(8, 3) and 4 * u_hi == Fraction(3, 1), "G4_d50_sq")

    # Gate 5: Theorem 3 two-state resonance mixing-product SOS identity
    for k in range(1, 20):
        r = Fraction(k, 20)
        z = fdiv(1 - r * r, r)
        w_cov = fdiv(1, 1 + r * r)
        w_ion = fdiv(r * r, 1 + r * r)
        check(w_cov + w_ion == 1, "G5_weight_sum")
        prod = w_ion * w_cov
        expected_prod = fdiv(1, z * z + 4)
        check(prod == expected_prod, "G5_weight_prod")
        lhs = Fraction(1, 4) - prod
        rhs1 = fdiv(z * z, 4 * (z * z + 4))
        rhs2 = fdiv((w_cov - w_ion) ** 2, 4)
        check(lhs == rhs1 and lhs == rhs2 and lhs >= 0, "G5_resonance_sos")

    # Gate 6: Theorem 3 rational resonance-energy sandwich 1/(z+1) < r(z) < 2/(z+2)
    for n in range(1, 21):
        z = Fraction(n, 4)
        rL = fdiv(1, z + 1)
        rU = fdiv(2, z + 2)
        fL = rL * rL + z * rL - 1
        fU = rU * rU + z * rU - 1
        check(fL == -fdiv(z, (z + 1) ** 2) and fL < 0, "G6_res_lower")
        check(fU == fdiv(z * z, (z + 2) ** 2) and fU > 0, "G6_res_upper")
        check(rU - rL == fdiv(z, (z + 1) * (z + 2)), "G6_res_gap")

    # Gate 7: Theorem 4 two-bond distortion rational sandwich identities
    for a in range(1, 7):
        for b in range(1, 7):
            n1 = Fraction(a, 2)
            n2 = Fraction(b, 2)
            delta = fdiv((n1 - n2) ** 2, 4 * n1 * n2)
            low_from_delta = fdiv(delta, 2 + delta)
            low_closed = fdiv((n1 - n2) ** 2, n1 * n1 + 6 * n1 * n2 + n2 * n2)
            high_from_delta = fdiv(delta * (2 + delta), 4 * (1 + delta))
            high_closed = fdiv(((n1 - n2) ** 2) * (n1 * n1 + 6 * n1 * n2 + n2 * n2), 16 * n1 * n2 * ((n1 + n2) ** 2))
            check(low_from_delta == low_closed and high_from_delta == high_closed, "G7_bond_closed")
            check(0 <= low_closed <= high_closed, "G7_bond_order")

    # Gate 8: Theorem 4 benzene 2:1 Kekule alternation exact rational bounds
    n1_bz = Fraction(2, 1)
    n2_bz = Fraction(1, 1)
    low_bz = fdiv((n1_bz - n2_bz) ** 2, n1_bz * n1_bz + 6 * n1_bz * n2_bz + n2_bz * n2_bz)
    high_bz = fdiv(((n1_bz - n2_bz) ** 2) * (n1_bz * n1_bz + 6 * n1_bz * n2_bz + n2_bz * n2_bz), 16 * n1_bz * n2_bz * ((n1_bz + n2_bz) ** 2))
    check(low_bz == Fraction(1, 17), "G8_benzene_lower")
    check(high_bz == Fraction(17, 288), "G8_benzene_upper")
    check(high_bz - low_bz == Fraction(1, 4896), "G8_benzene_gap")

    # Gate 9: Theorem 5 multi-component bond-order distortion rational sandwich (4,096 width checks + multi-component weights)
    width_cases = 0
    for num in range(1, 4097):
        x = fdiv(num, 512)
        L_phi = fdiv(3 * ((x - 1) ** 2), 2 * (1 + 2 * x))
        U_phi = fdiv(((x - 1) ** 2) * (1 + fdiv(2, x)), 6)
        width_direct = U_phi - L_phi
        width_formula = fdiv((x - 1) ** 4, 3 * x * (1 + 2 * x))
        check(width_direct == width_formula and width_direct >= 0, "G9_width_4096")
        if x == 1:
            check(L_phi == 0 and U_phi == 0 and width_direct == 0, "G9_eq_at_1")
        else:
            check(L_phi > 0 and U_phi > L_phi and width_direct > 0, "G9_strict_pos")
        width_cases += 1
    check(width_cases == 4096, "G9_count_4096")

    # Multi-component weighted ensembles (m = 3, 4, 5)
    ensembles = [
        ([Fraction(2, 1), Fraction(3, 2), Fraction(1, 1)], [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]),
        ([Fraction(2, 1), Fraction(4, 3), Fraction(5, 4), Fraction(1, 1)], [Fraction(1, 5), Fraction(2, 5), Fraction(1, 5), Fraction(1, 5)]),
        ([Fraction(3, 2), Fraction(3, 2), Fraction(3, 2)], [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]),
    ]
    for ns, ws in ensembles:
        check(sum(ws) == 1, "G9_w_sum_1")
        mu = sum(w * n for w, n in zip(ws, ns))
        xs = [fdiv(n, mu) for n in ns]
        check(sum(w * (x - 1) for w, x in zip(ws, xs)) == 0, "G9_x_centered")
        L_tot = sum(w * fdiv(3 * ((x - 1) ** 2), 2 * (1 + 2 * x)) for w, x in zip(ws, xs))
        U_tot = sum(w * fdiv(((x - 1) ** 2) * (1 + fdiv(2, x)), 6) for w, x in zip(ws, xs))
        W_tot = sum(w * fdiv((x - 1) ** 4, 3 * x * (1 + 2 * x)) for w, x in zip(ws, xs))
        check(U_tot - L_tot == W_tot, "G9_ensemble_width")
        if all(x == 1 for x in xs):
            check(L_tot == 0 and U_tot == 0, "G9_ensemble_eq")
        else:
            check(0 < L_tot < U_tot, "G9_ensemble_strict")

    # Gate 10: equality_check / counterexample_check / gap_check
    check(fdiv(3 * ((Fraction(1, 1) - 1) ** 2), 2 * (1 + 2 * Fraction(1, 1))) == 0, "equality_check_1_phi_eq")
    check(fdiv((Fraction(3, 2) - Fraction(3, 2)) ** 2, 4 * Fraction(3, 2) * Fraction(3, 2)) == 0, "equality_check_2_delta_eq")
    check(not (Fraction(6, 1) < Fraction(5, 1) < Fraction(13, 2)), "counterexample_check_1_sign_anomaly")
    check(Fraction(1, 2) * (Fraction(4, 3) - 1) + Fraction(1, 3) * (Fraction(2, 3) - 1) != 0, "counterexample_check_2_unnormalized_w")
    check(fdiv(3 * ((Fraction(2, 1) - 1) ** 2), 2 * 5) < fdiv(((Fraction(2, 1) - 1) ** 2) * 2, 6), "counterexample_check_3_non_eq_strict")
    check(fdiv(Fraction(1, 8) ** 3, (2 + Fraction(1, 8)) * (2 + 2 * Fraction(1, 8) + Fraction(1, 64))) == Fraction(1, 17 * 145), "gap_check_1_cubic_gap")
    check(fdiv((Fraction(4, 3) - 1) ** 4, 3 * Fraction(4, 3) * (1 + Fraction(8, 3))) == Fraction(1, 1188), "gap_check_2_quartic_width")

    if not overall:
        sys.exit(1)
    print(f"ALL 10 GATES PASSED (exact rational arithmetic; checks={passed}; width_cases={width_cases}; ast={d_cnt}/{a_cnt}/{f_cnt})")


if __name__ == "__main__":
    main()
