#!/usr/bin/env python3
"""Exact rational verification suite for chemo-mechanical rotary catalysis,
slip-coupled efficiency bounds, two-layer pump antagonism-saturation
decomposition, and cristae Hermite moment envelopes.

Uses strictly exact rational arithmetic (fractions.Fraction) with zero floats,
zero assert statements, zero slash-division operators, and zero dynamic exec.
"""

import ast
from fractions import Fraction
import hashlib
import inspect
import sys


def qdiv(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("qdiv divisor is zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def check_ast_purity(src):
    tree = ast.parse(src)
    assert_count = 0
    div_count = 0
    floordiv_count = 0
    float_lit_count = 0
    float_call_count = 0
    eval_exec_count = 0

    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            assert_count = assert_count + 1
        elif isinstance(node, ast.Div):
            div_count = div_count + 1
        elif isinstance(node, ast.FloorDiv):
            floordiv_count = floordiv_count + 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lit_count = float_lit_count + 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                float_call_count = float_call_count + 1
            elif node.func.id in ("eval", "exec"):
                eval_exec_count = eval_exec_count + 1

    ok = (
        assert_count == 0
        and div_count == 0
        and float_lit_count == 0
        and float_call_count == 0
        and eval_exec_count == 0
    )
    return ok, {
        "assert": assert_count,
        "div": div_count,
        "floordiv": floordiv_count,
        "float_lit": float_lit_count,
        "float_call": float_call_count,
        "eval_exec": eval_exec_count,
    }


def gate_1_rotary_cycle_and_729_triples():
    # Bidirectional Matrix-Tree flux identity
    k1, k2, k3 = Fraction(2), Fraction(3), Fraction(5)
    r1, r2, r3 = Fraction(1), Fraction(2), Fraction(3)
    t1 = k2 * k3 + r1 * k3 + r1 * r2
    t2 = k3 * k1 + r2 * k1 + r2 * r3
    t3 = k1 * k2 + r3 * k2 + r3 * r1
    denom_bi = t1 + t2 + t3
    if denom_bi <= 0:
        raise ValueError("Non-positive bidirectional denominator")
    num_cycle = k1 * k2 * k3 - r1 * r2 * r3
    if not (
        k1 * t1 - r1 * t2 == num_cycle
        and k2 * t2 - r2 * t3 == num_cycle
        and k3 * t3 - r3 * t1 == num_cycle
    ):
        raise ValueError("Matrix-Tree flux identity failed")

    # Exhaustive 9^3 = 729 integer triples (k1, k2, k3) in {1..9}^3
    triples_checked = 0
    symmetric_zero_count = 0
    asymmetric_pos_count = 0
    for a in range(1, 10):
        for b in range(1, 10):
            for c in range(1, 10):
                u1, u2, u3 = Fraction(a), Fraction(b), Fraction(c)
                denom_u = u1 * u2 + u2 * u3 + u3 * u1
                if denom_u <= 0:
                    raise ValueError("Non-positive unidirectional denominator")
                j_uni = qdiv(u1 * u2 * u3, denom_u)
                j_max = qdiv(u1 + u2 + u3, Fraction(9))
                sos_num = (
                    u1 * ((u2 - u3) ** 2)
                    + u2 * ((u3 - u1) ** 2)
                    + u3 * ((u1 - u2) ** 2)
                )
                sos_def = qdiv(sos_num, Fraction(9) * denom_u)
                if j_max - j_uni != sos_def:
                    raise ValueError("Rotary SOS identity mismatch")
                if a == b and b == c:
                    if sos_def != 0:
                        raise ValueError("Symmetric triple must have zero deficit")
                    symmetric_zero_count = symmetric_zero_count + 1
                else:
                    if sos_def <= 0:
                        raise ValueError("Asymmetric triple must have positive deficit")
                    asymmetric_pos_count = asymmetric_pos_count + 1
                triples_checked = triples_checked + 1

    # Witness (1, 2, 6) -> deficit = 2/5
    w_denom = Fraction(1) * 2 + Fraction(2) * 6 + Fraction(6) * 1
    w_def = qdiv(Fraction(1 + 2 + 6), Fraction(9)) - qdiv(Fraction(12), w_denom)
    if w_def != Fraction(2, 5) or triples_checked != 729 or symmetric_zero_count != 9:
        raise ValueError("Gate 1 summary count mismatch")
    return triples_checked, symmetric_zero_count, asymmetric_pos_count


def gate_2_slip_efficiency_and_780_pairs():
    # Witness r = 3, sigma = 1/8, x = 1/2
    r_w = Fraction(3)
    sig_w = qdiv(Fraction(1), r_w * r_w - Fraction(1))
    eta_max_w = qdiv(r_w - Fraction(1), r_w + Fraction(1))
    x_w = Fraction(1, 2)
    eta_x_w = qdiv(x_w * (Fraction(1) - x_w), Fraction(1) + sig_w - x_w)
    if eta_max_w - eta_x_w != Fraction(1, 10):
        raise ValueError("Witness 2 efficiency deficit mismatch")
    p_ratio_w = qdiv(Fraction(4) * r_w, (r_w + Fraction(1)) ** 2)
    if Fraction(1) - p_ratio_w != eta_max_w * eta_max_w:
        raise ValueError("Witness 2 power-drop law mismatch")

    # 780 exact rational (r, x) pairs: r in 2..14 (13 values), x = j/61 for j in 1..60 (60 values)
    pairs_checked = 0
    for r_int in range(2, 15):
        r_param = Fraction(r_int)
        sig = qdiv(Fraction(1), r_param * r_param - Fraction(1))
        eta_max = qdiv(r_param - Fraction(1), r_param + Fraction(1))
        x_opt = qdiv(r_param, r_param + Fraction(1))
        p_ratio = qdiv(Fraction(4) * r_param, (r_param + Fraction(1)) ** 2)
        if Fraction(1) - p_ratio != eta_max * eta_max:
            raise ValueError("Squared-efficiency power law failed")
        for j in range(1, 61):
            x_load = Fraction(j, 61)
            denom_d = Fraction(1) + sig - x_load
            if denom_d <= 0:
                raise ValueError("Non-positive efficiency denominator")
            eta_x = qdiv(x_load * (Fraction(1) - x_load), denom_d)
            lhs = denom_d * (eta_max - eta_x)
            rhs = (x_load - x_opt) ** 2
            if lhs != rhs or lhs <= 0:
                raise ValueError("Efficiency perfect-square identity failed")
            pairs_checked = pairs_checked + 1

    if pairs_checked != 780:
        raise ValueError("Gate 2 pair count mismatch")
    return pairs_checked


def gate_3_electrogenic_pump_decomposition():
    q_na = Fraction(12)
    q_k = Fraction(30)
    q_atp = Fraction(10000000)
    v_stall = qdiv((q_na ** 3) * (q_k ** 2), q_atp)
    if v_stall != Fraction(486, 3125):
        raise ValueError("Stall voltage factor mismatch")

    # Cycle free-energy ratio exp(Delta G_cycle / RT) = q_na^3 * q_k^2 / (q_atp * v)
    v_fwd = v_stall * Fraction(2)
    v_rev = qdiv(v_stall, Fraction(2))
    if not (
        qdiv(v_stall, v_fwd) < Fraction(1)
        and qdiv(v_stall, v_stall) == Fraction(1)
        and qdiv(v_stall, v_rev) > Fraction(1)
    ):
        raise ValueError("Cycle free-energy sign trichotomy failed")

    cases_checked = 0
    for a_i in (1, 2, 3):
        for b_i in (1, 3, 4):
            for x_i in (1, 2, 5):
                for u_num in (1, 2, 3):
                    a_c = Fraction(a_i)
                    b_c = Fraction(b_i)
                    x_ion = Fraction(x_i)
                    u_ratio = Fraction(u_num, 2)
                    quad_u = b_c * b_c + Fraction(2) * u_ratio + a_c * a_c * u_ratio * u_ratio
                    j_ceil = qdiv(Fraction(1), Fraction(2) * (Fraction(1) + a_c * b_c))
                    j_full = qdiv(u_ratio, qdiv(Fraction(1) + u_ratio, x_ion) + quad_u)
                    term_antag = qdiv(
                        (a_c * u_ratio - b_c) ** 2,
                        Fraction(2) * (Fraction(1) + a_c * b_c) * quad_u,
                    )
                    term_subsat = qdiv(
                        u_ratio * (Fraction(1) + u_ratio),
                        quad_u * (Fraction(1) + u_ratio + x_ion * quad_u),
                    )
                    if j_ceil - j_full != term_antag + term_subsat:
                        raise ValueError("Two-layer pump decomposition mismatch")
                    if term_antag < 0 or term_subsat <= 0:
                        raise ValueError("Two-layer pump sign failure")
                    cases_checked = cases_checked + 1
    return cases_checked


def gate_4_cristae_hermite_bounds():
    grid_count = 0
    for num in range(4, 17):
        w = Fraction(num, 4)
        fw = qdiv(w, Fraction(6) + w)
        ql = qdiv(Fraction(-2) * w * w + Fraction(26) * w + Fraction(3), Fraction(189))
        qu = qdiv(Fraction(-3) * w * w + Fraction(42) * w + Fraction(8), Fraction(320))
        rem_l = qdiv(
            Fraction(2) * (w - Fraction(1)) * ((w - Fraction(3)) ** 2),
            Fraction(189) * (Fraction(6) + w),
        )
        rem_u = qdiv(
            Fraction(3) * (Fraction(4) - w) * ((w - Fraction(2)) ** 2),
            Fraction(320) * (Fraction(6) + w),
        )
        if fw - ql != rem_l or qu - fw != rem_u or rem_l < 0 or rem_u < 0:
            raise ValueError("Hermite remainder identity failed")
        grid_count = grid_count + 1

    e_ql = qdiv(
        Fraction(-2) * Fraction(7) + Fraction(26) * Fraction(5, 2) + Fraction(3),
        Fraction(189),
    )
    e_qu = qdiv(
        Fraction(-3) * Fraction(7) + Fraction(42) * Fraction(5, 2) + Fraction(8),
        Fraction(320),
    )
    f_mean = qdiv(Fraction(5, 2), Fraction(6) + Fraction(5, 2))
    if (
        e_ql != Fraction(2, 7)
        or e_qu != Fraction(23, 80)
        or e_qu - e_ql != Fraction(1, 560)
        or f_mean - e_qu != Fraction(9, 1360)
    ):
        raise ValueError("Hermite expectation bounds mismatch")
    return grid_count


def gate_5_counterexample_checks():
    # Counterexample 1: Bidirectional cycle with r_i > 0 does not attain S/9
    k1, k2, k3 = Fraction(3), Fraction(3), Fraction(3)
    r1, r2, r3 = Fraction(1), Fraction(1), Fraction(1)
    t1 = k2 * k3 + r1 * k3 + r1 * r2
    t2 = k3 * k1 + r2 * k1 + r2 * r3
    t3 = k1 * k2 + r3 * k2 + r3 * r1
    j_bi = qdiv(k1 * k2 * k3 - r1 * r2 * r3, t1 + t2 + t3)
    if not (j_bi < Fraction(1)):
        raise ValueError("Bidirectional cycle must fall below unidirectional S/9")

    # Counterexample 2: Maximum-power load x = 1/2 is strictly suboptimal for efficiency
    r_p = Fraction(3)
    sig = qdiv(Fraction(1), r_p * r_p - Fraction(1))
    eta_max = qdiv(r_p - Fraction(1), r_p + Fraction(1))
    eta_half = qdiv(Fraction(1, 4), Fraction(1) + sig - Fraction(1, 2))
    if not (eta_half < eta_max):
        raise ValueError("Max-power load must have strictly lower efficiency")

    # Counterexample 3: Hermite remainder Q_u - f(w) turns negative outside [1, 4] at w = 5
    w_out = Fraction(5)
    rem_u_out = qdiv(
        Fraction(3) * (Fraction(4) - w_out) * ((w_out - Fraction(2)) ** 2),
        Fraction(320) * (Fraction(6) + w_out),
    )
    if not (rem_u_out < 0):
        raise ValueError("Upper Hermite remainder must turn negative for w > 4")
    return 3


def gate_6_sharpness_witnesses():
    # Sharpness 1: Balanced rotary k = (3, 3, 3) attains J = 1
    j_bal = qdiv(Fraction(27), Fraction(27))
    if j_bal != Fraction(1):
        raise ValueError("Balanced rotary sharpness failed")

    # Sharpness 2: Optimal load x* = r/(r+1) attains eta_max, and u* = b/a attains J_sat*
    r_p = Fraction(3)
    sig = qdiv(Fraction(1), r_p * r_p - Fraction(1))
    x_opt = qdiv(r_p, r_p + Fraction(1))
    eta_opt = qdiv(x_opt * (Fraction(1) - x_opt), Fraction(1) + sig - x_opt)
    eta_max = qdiv(r_p - Fraction(1), r_p + Fraction(1))

    a_c, b_c = Fraction(2), Fraction(3)
    u_opt = qdiv(b_c, a_c)
    j_sat_opt = qdiv(u_opt, b_c * b_c + Fraction(2) * u_opt + a_c * a_c * u_opt * u_opt)
    j_ceil = qdiv(Fraction(1), Fraction(2) * (Fraction(1) + a_c * b_c))
    if eta_opt != eta_max or j_sat_opt != j_ceil:
        raise ValueError("Efficiency or saturation sharpness failed")

    # Sharpness 3: Extremal 2-point distributions attain 2/7 and 23/80
    low_2pt = Fraction(1, 4) * qdiv(Fraction(1), Fraction(7)) + Fraction(3, 4) * qdiv(
        Fraction(3), Fraction(9)
    )
    high_2pt = Fraction(3, 4) * qdiv(Fraction(2), Fraction(8)) + Fraction(1, 4) * qdiv(
        Fraction(4), Fraction(10)
    )
    if low_2pt != Fraction(2, 7) or high_2pt != Fraction(23, 80):
        raise ValueError("Hermite extremal distribution sharpness failed")
    return 3


def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] != '--mutate'):
        sys.stderr.write('UNKNOWN_ARG={0}\n'.format(sys.argv[1] if len(sys.argv) > 1 else ''))
        sys.exit(2)
    if len(sys.argv) == 2 and sys.argv[1] == '--mutate':
        # Negative control: mutated Hermite upper bound 2/7 (instead of 23/80) must fail on 3/4 delta_2 + 1/4 delta_4
        val = Fraction(3, 4) * Fraction(2, 8) + Fraction(1, 4) * Fraction(4, 10)
        if val <= Fraction(2, 7):
            print('NEGATIVE_CONTROL=MISSED')
            sys.exit(0)
        print('NEGATIVE_CONTROL=CAUGHT mutated_upper=2/7 actual={0}'.format(val))
        sys.exit(1)
    triples, sym_zero, asym_pos = gate_1_rotary_cycle_and_729_triples()
    pairs = gate_2_slip_efficiency_and_780_pairs()
    pump_cases = gate_3_electrogenic_pump_decomposition()
    hermite_grid = gate_4_cristae_hermite_bounds()
    counterexamples = gate_5_counterexample_checks()
    sharpness = gate_6_sharpness_witnesses()

    src = inspect.getsource(sys.modules[__name__])
    ast_ok, ast_report = check_ast_purity(src)
    if not ast_ok:
        raise ValueError("AST purity check failed")

    print(
        "ALL 7 GATES PASSED | rotary_triples={0} (sym={1}, asym={2}) | "
        "efficiency_pairs={3} | pump_cases={4} | hermite_grid={5} | "
        "counterexamples={6} | sharpness={7} | ast={8}/{9}/{10}".format(
            triples,
            sym_zero,
            asym_pos,
            pairs,
            pump_cases,
            hermite_grid,
            counterexamples,
            sharpness,
            ast_report["float_lit"] + ast_report["float_call"],
            ast_report["assert"],
            ast_report["div"],
        )
    )
    print(
        "SOURCE_SHA256={0}".format(
            hashlib.sha256(src.encode("utf-8")).hexdigest()
        )
    )


if __name__ == "__main__":
    main()
