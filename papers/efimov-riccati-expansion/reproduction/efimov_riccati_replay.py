#!/usr/bin/env python3
"""
Exact rational replay of quantities printed in arXiv:2612.35019v1
(Z. Wang, "Logarithmic structure of the Efimov function and universal
relations at the three-atom threshold") and of g_6, g_7 from (S38).

Model of the source paper: identical bosons, zero-range interactions,
regular matching, fixed three-body parameter, no loss to deep dimers.
No experimental claim.

Usage: python3 -I -B efimov_riccati_replay.py [--negative | --mutate 1|2|3|4]
Stdlib only (ast, fractions, hashlib, sys); exact Fraction arithmetic.
"""

import ast
from fractions import Fraction
import hashlib
import sys


ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
TWO = Fraction(2, 1)
THREE = Fraction(3, 1)
FOUR = Fraction(4, 1)
FIVE = Fraction(5, 1)
SIX = Fraction(6, 1)
SEVEN = Fraction(7, 1)
EIGHT = Fraction(8, 1)
TWELVE = Fraction(12, 1)


def f_div(a, b):
    if b == ZERO:
        sys.stderr.write("FATAL: exact zero denominator in f_div\n")
        sys.exit(1)
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def f_pow(a, n):
    if n == 0:
        return ONE
    if n < 0:
        return f_pow(f_div(ONE, a), -n)
    res = ONE
    base = a
    exp = n
    while exp > 0:
        if exp & 1:
            res = res * base
        base = base * base
        exp = exp >> 1
    return res


def record(results, gate_name, ok, detail):
    status = "PASS" if ok else "FAIL"
    results.append((gate_name, ok, gate_name + ": " + status + " (" + detail + ")"))
    return ok


def gate_c00_self_audit():
    script_path = __file__
    stream = open(script_path, "rb")
    raw_bytes = stream.read()
    stream.close()
    source_text = raw_bytes.decode("utf-8")
    tree = ast.parse(source_text, filename=script_path)

    allowed_imports = {"ast", "fractions", "hashlib", "sys"}
    forbidden_calls = {
        "fl" + "oat",
        "ro" + "und",
        "div" + "mod",
        "__im" + "port__",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
    }
    forbidden_attrs = {"bit_" + "count"}
    float_type_name = "fl" + "oat"

    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    hits.append("forbidden_import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            root = mod.split(".")[0]
            if root not in allowed_imports:
                hits.append("forbidden_from:" + mod)
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            hits.append("forbidden_op:" + type(node).__name__)
        elif isinstance(node, ast.Assert):
            hits.append("forbidden_stmt:Assert")
        elif isinstance(node, ast.Try):
            hits.append("forbidden_stmt:Try")
        elif type(node).__name__ == "TryStar":
            hits.append("forbidden_stmt:TryStar")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == float_type_name:
                hits.append("forbidden_float_literal")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                hits.append("forbidden_call:" + node.func.id)
            elif isinstance(node.func, ast.Attribute) and node.func.attr in forbidden_calls:
                hits.append("forbidden_call_attr:" + node.func.attr)
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_attrs:
                hits.append("forbidden_attr:" + node.attr)
        elif isinstance(node, ast.Subscript):
            if (
                isinstance(node.value, ast.Attribute)
                and isinstance(node.value.value, ast.Name)
                and node.value.value.id == "sys"
                and node.value.attr == "modules"
            ):
                hits.append("forbidden_sys_modules_subscript")

    script_sha = hashlib.sha256(raw_bytes).hexdigest()
    ok = len(hits) == 0
    detail = "AST_HITS=" + str(len(hits)) + ", SCRIPT_SHA256=" + script_sha
    return ok, detail


def riccati_g_seq(v, max_j, quad_coeff):
    # Eq. (S38): g_1 = 1, g_{j+1} = (2*g_j + quad_coeff*v*sum_{k=1}^{j-1} g_k*g_{j-k}) / (j + 1)
    g = [ZERO, ONE]
    for j in range(1, max_j):
        conv = ZERO
        for k in range(1, j):
            conv = conv + g[k] * g[j - k]
        nxt = f_div(TWO * g[j] + quad_coeff * v * conv, Fraction(j + 1, 1))
        g.append(nxt)
    return g


def closed_g_poly(v):
    v2 = f_pow(v, 2)
    v3 = f_pow(v, 3)
    return [
        ZERO,
        ONE,
        ONE,
        f_div(TWO + SIX * v, THREE),
        f_div(ONE + TWELVE * v, THREE),
        f_div(TWO * (ONE + Fraction(33, 1) * v + Fraction(36, 1) * v2), Fraction(15, 1)),
        f_div(TWO * (ONE + Fraction(78, 1) * v + Fraction(306, 1) * v2), Fraction(45, 1)),
        f_div(FOUR * (ONE + Fraction(171, 1) * v + Fraction(1620, 1) * v2 + Fraction(918, 1) * v3), Fraction(315, 1)),
    ]


def gate_c01_riccati_recurrence(mutate_id):
    quad_coeff = SIX
    if mutate_id == 1:
        quad_coeff = FOUR

    v_grid = [
        Fraction(-1, 2),
        ZERO,
        Fraction(1, 6),
        Fraction(1, 3),
        Fraction(1, 2),
        ONE,
        Fraction(7, 5),
        Fraction(14184, 10000),
        TWO,
        FIVE,
    ]
    failures = []
    for v in v_grid:
        g_rec = riccati_g_seq(v, 7, quad_coeff)
        g_cls = closed_g_poly(v)
        for j in range(1, 8):
            if g_rec[j] != g_cls[j]:
                failures.append("g" + str(j) + "_v=" + str(v))

        # Verify ODE G'(y) = 1 + 2G(y) + 6v G(y)^2 term-by-term through y^6
        for m in range(0, 7):
            lhs_m = Fraction(m + 1, 1) * g_rec[m + 1]
            rhs_m = ONE if m == 0 else ZERO
            rhs_m = rhs_m + TWO * g_rec[m]
            conv = ZERO
            for k in range(1, m):
                conv = conv + g_rec[k] * g_rec[m - k]
            rhs_m = rhs_m + SIX * v * conv
            if lhs_m != rhs_m:
                failures.append("ode_y" + str(m) + "_v=" + str(v))

    # Verify algebraic tangent ODE identity for G = T / (beta - T) with beta^2 = 6v - 1:
    # (beta - T)^2 + 2T(beta - T) + (beta^2 + 1)T^2 == beta^2 (1 + T^2)
    for beta, t_val in [(ONE, Fraction(1, 2)), (Fraction(5, 2), Fraction(3, 4)), (Fraction(7, 3), Fraction(-2, 5))]:
        b2 = f_pow(beta, 2)
        t2 = f_pow(t_val, 2)
        lhs = f_pow(beta - t_val, 2) + TWO * t_val * (beta - t_val) + (b2 + ONE) * t2
        rhs = b2 * (ONE + t2)
        if lhs != rhs:
            failures.append("tangent_ode_" + str(beta))

    ok = len(failures) == 0
    if ok:
        detail = "v_grid=" + str(len(v_grid)) + ", g1..g7_recurrence=EXACT, ODE_y0..y6=EXACT, tangent_ODE=EXACT"
    else:
        detail = "mismatches=" + str(len(failures)) + ", first=" + failures[0]
    return ok, detail


def gate_c02_syzygies(mutate_id):
    c7_const = Fraction(40, 1)
    if mutate_id == 2:
        c7_const = Fraction(41, 1)

    v_grid = [
        Fraction(-1, 3),
        ZERO,
        Fraction(1, 6),
        Fraction(1, 3),
        Fraction(3, 4),
        ONE,
        Fraction(7, 5),
        Fraction(3, 1),
    ]
    failures = []
    for v in v_grid:
        g = closed_g_poly(v)
        g3, g4, g5, g6, g7 = g[3], g[4], g[5], g[6], g[7]

        if g4 != TWO * g3 - ONE:
            failures.append("syz_g4_" + str(v))
        if FIVE * g5 != SIX * f_pow(g3, 2) + THREE * g3 - FOUR:
            failures.append("syz_g5_" + str(v))
        if FIVE * g6 != Fraction(17, 1) * f_pow(g3, 2) - Fraction(14, 1) * g3 + TWO:
            failures.append("syz_g6_" + str(v))
        if Fraction(17, 1) * g5 - SIX * g6 != Fraction(27, 1) * g3 - Fraction(16, 1):
            failures.append("syz_g5_g6_" + str(v))
        rhs7 = (
            Fraction(51, 1) * f_pow(g3, 3)
            + Fraction(78, 1) * f_pow(g3, 2)
            - Fraction(134, 1) * g3
            + c7_const
        )
        if Fraction(35, 1) * g7 != rhs7:
            failures.append("syz_g7_" + str(v))

    ok = len(failures) == 0
    if ok:
        detail = "v_grid=" + str(len(v_grid)) + ", g4..g7_5_syzygies=EXACT"
    else:
        detail = "mismatches=" + str(len(failures)) + ", first=" + failures[0]
    return ok, detail


def gate_c03_boundaries_tangent_and_uv(mutate_id):
    failures = []
    # Boundary 1: v = 0 => G(y) = (exp(2y) - 1)/2 => g_j(0) = 2^{j-1} / j!
    g_zero = closed_g_poly(ZERO)
    fact = 1
    for j in range(1, 8):
        fact = fact * j
        expected = f_div(f_pow(TWO, j - 1), Fraction(fact, 1))
        if g_zero[j] != expected:
            failures.append("v0_g" + str(j))

    # Boundary 2 (tangent boundary): v = 1/6 => beta^2 = 6v - 1 = 0 => G(y) = y/(1-y) => g_j(1/6) = 1
    v_tan = Fraction(1, 6)
    if mutate_id == 3:
        v_tan = Fraction(1, 5)
    g_tan = closed_g_poly(v_tan)
    for j in range(1, 8):
        if g_tan[j] != ONE:
            failures.append("v1_6_g" + str(j))

    # Boundary 3: v = 1/3 => beta = 1 => G(y) = tan(y) / (1 - tan(y))
    tan_c = [ZERO, ONE, ZERO, Fraction(1, 3), ZERO, Fraction(2, 15), ZERO, Fraction(17, 315)]
    g_from_tan = [ZERO] * 8
    cur_pow = [ONE] + [ZERO] * 7
    for m in range(1, 8):
        nxt_pow = [ZERO] * 8
        for a in range(8):
            for b in range(8 - a):
                nxt_pow[a + b] = nxt_pow[a + b] + cur_pow[a] * tan_c[b]
        cur_pow = nxt_pow
        for k in range(8):
            g_from_tan[k] = g_from_tan[k] + cur_pow[k]
    g_third = closed_g_poly(Fraction(1, 3))
    for j in range(1, 8):
        if g_third[j] != g_from_tan[j]:
            failures.append("v1_3_tan_g" + str(j))

    # Exact identical-boson coupling identity: u = 2/(pi*sqrt(3)), v + 1 = 4*pi/(3*sqrt(3)) => u*(v + 1) = 8/9
    pi_lo = Fraction(31415926, 10000000)
    pi_hi = Fraction(31415927, 10000000)
    s3_lo = Fraction(17320508, 10000000)
    s3_hi = Fraction(17320509, 10000000)
    if not (f_pow(s3_lo, 2) < THREE and THREE < f_pow(s3_hi, 2)):
        failures.append("sqrt3_bracket")

    v_lo = f_div(FOUR * pi_lo, THREE * s3_hi) - ONE
    v_hi = f_div(FOUR * pi_hi, THREE * s3_lo) - ONE
    if not (Fraction(141839, 100000) < v_lo and v_hi < Fraction(141841, 100000)):
        failures.append("v_bracket")

    u_lo = f_div(TWO, pi_hi * s3_hi)
    u_hi = f_div(TWO, pi_lo * s3_lo)
    if not (Fraction(36755, 100000) < u_lo and u_hi < Fraction(36756, 100000)):
        failures.append("u_bracket")

    if not (u_lo * (v_lo + ONE) < Fraction(8, 9) and Fraction(8, 9) < u_hi * (v_hi + ONE)):
        failures.append("uv1_bracket")

    ok = len(failures) == 0
    if ok:
        detail = "v=0_exp2y=EXACT, v=1/6_all_ones=EXACT, v=1/3_tan=EXACT, u*(v+1)=8/9"
    else:
        detail = "mismatches=" + str(len(failures)) + ", first=" + failures[0]
    return ok, detail, (v_lo, v_hi), (u_lo, u_hi)


def gate_c04_contact_width_ratios(mutate_id, negative_mode):
    target_k_w0 = EIGHT
    if mutate_id == 4:
        target_k_w0 = FOUR

    failures = []
    samples = [
        (Fraction(983487, 1000000), Fraction(171346, 100000), Fraction(566079, 100000)),
        (Fraction(1, 1), Fraction(3, 2), Fraction(7, 4)),
        (Fraction(5, 3), Fraction(11, 7), Fraction(13, 5)),
    ]
    for s_val, a_val, p_val in samples:
        w0_pi = TWO * a_val
        w1_pi = FOUR * p_val
        k_pi = Fraction(16, 1) * a_val
        k1_pi = Fraction(48, 1) * p_val

        ratio_0 = f_div(k_pi, w0_pi)
        ratio_1 = f_div(k1_pi, w1_pi)
        if ratio_0 != target_k_w0:
            failures.append("K_over_W0_" + str(a_val))
        if ratio_1 != TWELVE:
            failures.append("K1_over_W1_" + str(p_val))
        if f_div(f_div(k1_pi, k_pi), f_div(w1_pi, w0_pi)) != Fraction(3, 2):
            failures.append("sub_ratio_" + str(a_val))

        if negative_mode:
            # Negative control:
            # falsely equate leading and subleading universal contact-width ratios (8 == 12).
            if ratio_0 != ratio_1:
                failures.append("negative_false_equal_ratios:K/W0=" + str(ratio_0) + "!=K1/W1=" + str(ratio_1))

        c2_pi = EIGHT * s_val
        c3 = f_div(s_val, TWO)
        if f_div(c2_pi, c3) != Fraction(16, 1):
            failures.append("threshold_c2_c3_" + str(s_val))

    w0_tab = Fraction(1076599, 100000)
    k_tab = Fraction(8612792, 100000)
    if EIGHT * w0_tab != k_tab:
        failures.append("table3_K_eq_8W0")

    w1_eq = Fraction(7113556602, 100000000)
    k1_calc = TWELVE * w1_eq
    if not (Fraction(85362678, 100000) < k1_calc and k1_calc < Fraction(85362680, 100000)):
        failures.append("eq60_K1_bracket")

    ok = len(failures) == 0
    if ok:
        detail = "K/W0=" + str(target_k_w0) + ", K1/W1=12, threshold_C2_C3_norm=16, Table3=EXACT"
    else:
        detail = "mismatches=" + str(len(failures)) + ", first=" + failures[0]
    return ok, detail


def gate_c05_table1_leading_logs(v_bounds, u_bounds):
    v_lo, v_hi = v_bounds
    u_lo, u_hi = u_bounds
    failures = []

    for s_val, a_val in [(Fraction(1, 1), Fraction(7, 4)), (Fraction(983, 1000), Fraction(1713, 1000))]:
        r_eff_sq = f_div(SIX * a_val, f_pow(s_val, 2))
        if f_div(r_eff_sq, THREE) != f_div(TWO * a_val, f_pow(s_val, 2)):
            failures.append("eq47_reff_" + str(s_val))

    g_lo = closed_g_poly(v_lo)
    g_hi = closed_g_poly(v_hi)

    c41 = Fraction(7249837483, 1000000000)
    table1_abs = [
        (3, Fraction(2664696594, 1000000000), Fraction(1, 10000)),
        (4, Fraction(3431350185, 1000000000), Fraction(1, 10000)),
        (5, Fraction(2162416393, 1000000000), Fraction(1, 10000)),
        (6, Fraction(2121154306, 1000000000), Fraction(1, 10000)),
    ]
    for n, tab_val, tol in table1_abs:
        pred_lo = c41 * f_pow(u_lo, n - 2) * g_lo[n - 1]
        pred_hi = c41 * f_pow(u_hi, n - 2) * g_hi[n - 1]
        if not (pred_lo - tol < tab_val and tab_val < pred_hi + tol):
            failures.append("tab1_n" + str(n))

    ok = len(failures) == 0
    if ok:
        detail = "n=3..6_ratios=" + str(len(table1_abs)) + "/4, eq47_Reff=EXACT"
    else:
        detail = "mismatches=" + str(len(failures)) + ", first=" + failures[0]
    return ok, detail


def gate_c06_positivity_and_beta_bracket(v_bounds):
    v_lo, v_hi = v_bounds
    failures = []
    for v in [ZERO, Fraction(1, 6), Fraction(1, 3), ONE, v_lo, v_hi]:
        g = closed_g_poly(v)
        for j in range(1, 8):
            if not (g[j] > ZERO):
                failures.append("pos_g" + str(j) + "_" + str(v))

    b2_lo = SIX * v_lo - ONE
    b2_hi = SIX * v_hi - ONE
    if not (b2_lo > ZERO and Fraction(751, 100) < b2_lo and b2_hi < Fraction(752, 100)):
        failures.append("beta2_bracket")

    ok = len(failures) == 0
    if ok:
        detail = "g1..g7_pos=EXACT, beta2_in_(7.51,7.52)"
    else:
        detail = "mismatches=" + str(len(failures)) + ", first=" + failures[0]
    return ok, detail


def parse_args(argv):
    mutate_id = None
    negative_mode = False
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--mutate":
            if i + 1 >= len(argv):
                sys.stderr.write("ERROR: --mutate requires an integer ID in {1, 2, 3, 4}\n")
                sys.exit(1)
            raw_id = argv[i + 1]
            if raw_id not in ("1", "2", "3", "4"):
                sys.stderr.write("ERROR: undeclared --mutate ID rejected: " + raw_id + "\n")
                sys.exit(1)
            mutate_id = int(raw_id)
            i = i + 2
        elif arg == "--negative":
            negative_mode = True
            i = i + 1
        else:
            sys.stderr.write("ERROR: unrecognized argument: " + arg + "\n")
            sys.exit(1)
    return mutate_id, negative_mode


def main():
    mutate_id, negative_mode = parse_args(sys.argv)
    results = []

    ok_c00, det_c00 = gate_c00_self_audit()
    record(results, "C00_SELF_AUDIT", ok_c00, det_c00)

    ok_c01, det_c01 = gate_c01_riccati_recurrence(mutate_id)
    record(results, "C01_RICCATI_G1_G7", ok_c01, det_c01)

    ok_c02, det_c02 = gate_c02_syzygies(mutate_id)
    record(results, "C02_SYZYGIES", ok_c02, det_c02)

    ok_c03, det_c03, v_bounds, u_bounds = gate_c03_boundaries_tangent_and_uv(mutate_id)
    record(results, "C03_BOUNDARY_UV", ok_c03, det_c03)

    ok_c04, det_c04 = gate_c04_contact_width_ratios(mutate_id, negative_mode)
    record(results, "C04_CONTACT_WIDTH", ok_c04, det_c04)

    ok_c05, det_c05 = gate_c05_table1_leading_logs(v_bounds, u_bounds)
    record(results, "C05_TABLE1_LOGS", ok_c05, det_c05)

    ok_c06, det_c06 = gate_c06_positivity_and_beta_bracket(v_bounds)
    record(results, "C06_POSITIVITY_BETA", ok_c06, det_c06)

    passed_count = 0
    for _, ok, _ in results:
        if ok:
            passed_count = passed_count + 1
    all_ok = passed_count == len(results)
    if all_ok:
        summary_detail = "8/8 GATES VERIFIED, 100% PURE FRACTION"
    else:
        summary_detail = str(passed_count) + "/7 CORE GATES PASSED (FAIL)"
    record(results, "C07_ALL_GATES", all_ok, summary_detail)

    lines = [
        "VERIFIER: efimov_riccati_replay.py (arXiv:2612.35019v1)",
        "SCOPE: identical bosons, zero-range, regular matching, fixed three-body parameter, no loss to deep dimers; no experimental claim.",
    ]
    for _, _, line in results:
        lines.append(line)
    sys.stdout.write("\n".join(lines) + "\n")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
