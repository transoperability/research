# VERIFIER_CLAIM: Van Deemter, Purnell k*=2, Martin-Synge, Golay 11x, and Discrete Integer-Design Variant | EXPECTED: PASS
# STATUS: Pure-Rational Standard Library Verifier (Python 3.9+)
import ast
import sys
from fractions import Fraction as F


def qdiv(num, den):
    n = F(num)
    d = F(den)
    if d == 0:
        sys.exit(1)
    return n * F(d.denominator, d.numerator)


def check(cond, label):
    if not cond:
        print("FAIL:", label)
        sys.exit(1)
    print("PASS:", label)


def cmp_T_less(n1, n2, C_val):
    """Exact float-free, sqrt-free comparison: T(n1) < T(n2) for n1, n2 > C_val > 0."""
    n1 = F(n1)
    n2 = F(n2)
    C_val = F(C_val)
    if n1 == n2:
        return False
    if n1 < n2:
        lhs = C_val * (n1 * n1 * n1 + n2 * n2 * n2) - n1 * n2 * (n2 - n1) * (n2 - n1)
        if lhs <= 0:
            return True
        rhs_coeff = F(2) * C_val * n1 * n2
        return lhs * lhs < rhs_coeff * rhs_coeff * n1 * n2
    lhs = C_val * (n2 * n2 * n2 + n1 * n1 * n1) - n2 * n1 * (n1 - n2) * (n1 - n2)
    if lhs <= 0:
        return False
    rhs_coeff = F(2) * C_val * n2 * n1
    return lhs * lhs > rhs_coeff * rhs_coeff * n2 * n1


def cmp_T_leq(n1, n2, C_val):
    if n1 == n2:
        return True
    return cmp_T_less(n1, n2, C_val)


def floor_frac(q):
    return q.numerator // q.denominator


def ceil_frac(q):
    fl = floor_frac(q)
    if q == F(fl):
        return fl
    return fl + 1


def run_all_gates():
    # Gate 1: Theorem 1A and 1B van Deemter quadratic excess and reciprocal-velocity invariance
    A, B, C = F(1), F(4), F(1)
    sqrt_B, sqrt_C = F(2), F(1)
    u_opt = qdiv(sqrt_B, sqrt_C)
    two_sqrt_BC = F(2) * sqrt_B * sqrt_C
    H_min = A + two_sqrt_BC
    u_plus, u_minus = F(4), F(1)
    H_plus = A + qdiv(B, u_plus) + C * u_plus
    H_minus = A + qdiv(B, u_minus) + C * u_minus
    check(H_min == F(5) and H_plus == F(6) and H_minus == F(6), "G1_vandeemter_equal_H")
    check(u_plus * u_minus == u_opt * u_opt and u_plus * u_minus == qdiv(B, C), "G1_reciprocal_product")
    check(
        H_plus - H_min == qdiv((sqrt_C * u_plus - sqrt_B) * (sqrt_C * u_plus - sqrt_B), u_plus),
        "G1_exact_excess",
    )

    # Gate 2: Theorem 1B and 1C normalized penalty invariance and linear-velocity asymmetry
    lam = F(2)
    inv_lam = qdiv(F(1), lam)
    pen_plus = qdiv(H_plus - H_min, two_sqrt_BC)
    pen_lam = qdiv((lam - F(1)) * (lam - F(1)), F(2) * lam)
    pen_inv = qdiv((inv_lam - F(1)) * (inv_lam - F(1)), F(2) * inv_lam)
    check(pen_plus == pen_lam and pen_lam == pen_inv and pen_plus == F(1, 4), "G2_penalty_duality")
    lin_gap = (u_plus - u_opt) - (u_opt - u_minus)
    check(
        lin_gap == qdiv(u_opt * (lam - F(1)) * (lam - F(1)), lam) and lin_gap == F(1) and lin_gap > 0,
        "G2_linear_asymmetry",
    )

    # Gate 3: Theorem 2A Purnell resolution ceiling and exact retention deficit
    sqrt_N, alpha = F(40), F(5, 4)
    Rs_inf = qdiv(sqrt_N, F(4)) * qdiv(alpha - F(1), alpha)
    k_val = F(2)
    Rs_k = Rs_inf * qdiv(k_val, F(1) + k_val)
    check(Rs_inf == F(2) and Rs_k == F(4, 3), "G3_purnell_values")
    check(Rs_inf - Rs_k == qdiv(Rs_inf, F(1) + k_val) and Rs_inf - Rs_k == F(2, 3), "G3_purnell_deficit")

    # Gate 4: Theorem 2B universal minimum-time retention law k* == 2
    phi_min = F(27, 4)
    phi_ok = True
    for k_test in [F(1), F(3, 2), F(2), F(4)]:
        one_pk = F(1) + k_test
        phi_k = qdiv(one_pk * one_pk * one_pk, k_test * k_test)
        diff_id = qdiv((k_test - F(2)) * (k_test - F(2)) * (F(4) * k_test + F(1)), F(4) * k_test * k_test)
        if not (phi_k - phi_min == diff_id and phi_k >= phi_min):
            phi_ok = False
    check(phi_ok and qdiv(F(3) * F(3) * F(3), F(4)) == phi_min, "G4_phi_cubic_identity_and_k_star_2")

    # Gate 5: Theorem 3A and 3B Martin-Synge binomial variance ceiling and relative narrowing
    n_plates = F(16)
    ms_ok = True
    for k_ms, mu_exp, var_exp in [(F(1), F(8), F(4)), (F(3), F(4), F(3))]:
        p_ms = qdiv(F(1), F(1) + k_ms)
        mu_ms = n_plates * p_ms
        var_ms = n_plates * p_ms * (F(1) - p_ms)
        deficit_ms = qdiv(n_plates, F(4)) - var_ms
        if not (
            mu_ms == mu_exp
            and var_ms == var_exp
            and deficit_ms == n_plates * (p_ms - F(1, 2)) * (p_ms - F(1, 2))
            and deficit_ms == qdiv(n_plates * (k_ms - F(1)) * (k_ms - F(1)), F(4) * (F(1) + k_ms) * (F(1) + k_ms))
            and qdiv(var_ms, mu_ms * mu_ms) == qdiv(k_ms, n_plates)
        ):
            ms_ok = False
    check(ms_ok, "G5_martin_synge_binomial_narrowing")

    # Gate 6: Theorem 4A Golay open-tubular 11-fold mass-transfer ceiling and unretained floor
    f_0, f_inf = F(1, 24), F(11, 24)
    golay_ok = qdiv(f_inf, f_0) == F(11)
    for k_g in [F(0), F(1), F(2), F(5)]:
        denom_g = F(1) + k_g
        fk = qdiv(F(1) + F(6) * k_g + F(11) * k_g * k_g, F(24) * denom_g * denom_g)
        if not (
            f_inf - fk == qdiv(F(5) + F(8) * k_g, F(12) * denom_g * denom_g)
            and fk < f_inf
            and fk - f_0 == qdiv(k_g * (F(2) + F(5) * k_g), F(12) * denom_g * denom_g)
            and fk >= f_0
        ):
            golay_ok = False
    check(golay_ok, "G6_golay_11x_ceiling_and_floor")

    # Gate 7: Theorem 4B Golay strict monotonicity finite-difference identity
    k1, k2 = F(1), F(2)
    f1 = qdiv(F(1) + F(6) * k1 + F(11) * k1 * k1, F(24) * (F(1) + k1) * (F(1) + k1))
    f2 = qdiv(F(1) + F(6) * k2 + F(11) * k2 * k2, F(24) * (F(1) + k2) * (F(1) + k2))
    fd_formula = qdiv(
        (k2 - k1) * (F(2) + F(5) * (k1 + k2) + F(8) * k1 * k2),
        F(12) * (F(1) + k1) * (F(1) + k1) * (F(1) + k2) * (F(1) + k2),
    )
    check(
        f1 == F(3, 16) and f2 == F(19, 72) and f2 - f1 == fd_formula and f2 - f1 == F(11, 144) and f2 > f1,
        "G7_golay_strict_monotonicity",
    )

    # Gate 8: Cross-regime positivity and consistency audit
    check(u_opt > 0 and H_min > 0 and Rs_inf > 0 and phi_min > 0 and f_inf > f_0, "G8_positivity_audit")

    # Gate 9: Conditional discrete integer-design witness at C = 1 (n* = 2, k = 1 + sqrt(2))
    C_one = F(1)
    n_cont_one = qdiv(F(9) * C_one, F(4))
    g9_ok = n_cont_one == F(9, 4) and floor_frac(n_cont_one) == 2 and ceil_frac(n_cont_one) == 3
    for n_hi in range(3, 25):
        if not cmp_T_less(2, n_hi, C_one):
            g9_ok = False
    check(g9_ok, "G9_c1_discrete_winner_n2")

    # Gate 10: Continuous optimum recovery whenever 9C/4 is integral
    g10_ok = True
    for m_int in [1, 2, 4, 9, 15, 25]:
        C_rec = qdiv(F(4 * m_int), F(9))
        if qdiv(F(9) * C_rec, F(4)) != F(m_int) or F(m_int) <= C_rec:
            g10_ok = False
        for n_cand in range(floor_frac(C_rec) + 1, m_int + 15):
            if n_cand != m_int and not cmp_T_less(m_int, n_cand, C_rec):
                g10_ok = False
    check(g10_ok, "G10_integral_9C_over_4_recovery")

    # Gate 11: Systematic 500 rational C values audit (floor/ceil bracket vs all integer candidates > C)
    c_values = []
    seen_c = set()
    for denom in range(1, 25):
        for num in range(1, 200):
            c_q = F(num, denom)
            if c_q not in seen_c:
                seen_c.add(c_q)
                c_values.append(c_q)
            if len(c_values) == 500:
                break
        if len(c_values) == 500:
            break

    total_candidates = 0
    g11_ok = len(c_values) == 500
    for c_q in c_values:
        n_cont = qdiv(F(9) * c_q, F(4))
        n_fl = floor_frac(n_cont)
        n_ce = ceil_frac(n_cont)
        cands_bracket = []
        if F(n_fl) > c_q:
            cands_bracket.append(n_fl)
        if F(n_ce) > c_q and n_ce not in cands_bracket:
            cands_bracket.append(n_ce)
        if not cands_bracket:
            g11_ok = False
            break
        if len(cands_bracket) == 1:
            winner = cands_bracket[0]
        else:
            winner = cands_bracket[0] if cmp_T_less(cands_bracket[0], cands_bracket[1], c_q) else cands_bracket[1]
        n_start = floor_frac(c_q) + 1
        n_end = n_ce + 100
        for n_test in range(n_start, n_end + 1):
            total_candidates += 1
            if not cmp_T_leq(winner, n_test, c_q):
                g11_ok = False
                break
    check(g11_ok and total_candidates > 50000, "G11_500C_sweep_candidates_" + str(total_candidates))

    # Gate 12: AST self-hygiene check (no float/eval/exec/assert/division)
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    hygiene_ok = True
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assert, ast.Div)):
            hygiene_ok = False
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "eval", "exec"}:
                hygiene_ok = False
    check(hygiene_ok, "G12_ast_hygiene")

    print("ALL 12 GATES PASSED (exact rational arithmetic; C_count=500, candidates=" + str(total_candidates) + ")")


if __name__ == "__main__":
    run_all_gates()
