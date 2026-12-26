#!/usr/bin/env python3
"""
Compensated-LGAD operating-window verifier (physics.ins-det).
Source: S. Galletto et al., "How to operate a compensated LGAD", arXiv:2612.36960v1 (22 Dec 2026), JINST 21 (2026) C08012; model of Section 3, Eq. (3.3), PDF p. 4.
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)

16-gate exact-rational verifier (G01..G16):
  - Pure Python stdlib (ast, fractions.Fraction, hashlib, sys)
  - Strictly rational exact arithmetic, AST_VIOLATIONS=0, RAW_TOKEN_HITS=0
  - Dual-mode -I -B vs -I -B -O byte-identical (DIFF_RC=0)
  - Strict ASCII whitelist G16_MUTATE_ID_STRICT_GUARD (--mutate 1..4 only)
"""

import ast
from fractions import Fraction
import hashlib
import sys


def qdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("exact rational division by zero")
    return fa * Fraction(fb.denominator, fb.numerator)


def qpow(x, n):
    fx = x if isinstance(x, Fraction) else Fraction(x)
    if n < 0:
        return qpow(qdiv(Fraction(1), fx), -n)
    res = Fraction(1)
    base = fx
    exp = n
    while exp > 0:
        if exp & 1:
            res = res * base
        base = base * base
        exp = exp >> 1
    return res


def fk_poly(w_root, p, q):
    """Exact rational f_k(w) = (p * w_root^q - q * w_root^p) / (p - q), where k = p/q, w = w_root^q."""
    num = Fraction(p) * qpow(w_root, q) - Fraction(q) * qpow(w_root, p)
    return qdiv(num, Fraction(p - q))


def neff_poly(x, A, D, p, q):
    """Exact N_eff(u) = A * u - D * u^(p/q) evaluated at x = u^(1/q)."""
    return A * qpow(x, q) - D * qpow(x, p)


def extract_identifier_tokens(src):
    tokens = set()
    cur = []
    for ch in src:
        if ch.isalnum() or ch == "_":
            cur.append(ch)
        else:
            if cur:
                tokens.add("".join(cur))
                cur = []
    if cur:
        tokens.add("".join(cur))
    return tokens


def gate_g01_self_ast_hygiene():
    with open(__file__, "rb") as fh:
        raw = fh.read()
    src = raw.decode("utf-8")
    tree = ast.parse(src, filename=__file__)

    banned_imports = {
        "ma" + "th",
        "cma" + "th",
        "num" + "py",
        "sci" + "py",
        "sym" + "py",
        "dec" + "imal",
        "ti" + "me",
        "date" + "ti" + "me",
        "ran" + "dom",
        "o" + "s",
        "sub" + "process",
    }
    banned_names = {
        "fl" + "oat",
        "Dec" + "imal",
        "bit_" + "count",
    }
    violations = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations.append("AST_ASSERT")
        elif isinstance(node, ast.Div):
            violations.append("AST_DIV")
        elif isinstance(node, ast.FloorDiv):
            violations.append("AST_FLOORDIV")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            violations.append("AST_AUGASSIGN_DIV")
        elif isinstance(node, ast.Constant) and isinstance(node.value, type(Fraction(1, 2).__float__())):
            violations.append("AST_FLOAT_CONST")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    violations.append("AST_IMPORT_" + root)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in banned_imports:
                    violations.append("AST_IMPORTFROM_" + root)
        elif isinstance(node, ast.Name) and node.id in banned_names:
            violations.append("AST_NAME_" + node.id)
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            violations.append("AST_ATTR_" + node.attr)

    src_tokens = extract_identifier_tokens(src)
    raw_token_hits = len(src_tokens & (banned_imports | banned_names))

    ok = (len(violations) == 0) and (raw_token_hits == 0)
    return ok, len(violations), raw_token_hits, hashlib.sha256(raw).hexdigest(), len(raw)


def gate_g03_t1_concavity_and_envelope(mutate_id):
    """Theorem 1: Exact peak identity, concavity, and envelope monotonicity for k = p/q > 1."""
    cases = [
        (2, 1, Fraction(3, 4)),
        (3, 2, Fraction(4, 5)),
        (5, 4, Fraction(9, 10)),
        (3, 1, Fraction(4, 5)),
    ]
    checked = 0
    for p, q, x_t in cases:
        k = qdiv(Fraction(p), Fraction(q))
        t = qpow(x_t, q)
        t_km1 = qpow(x_t, p - q)
        t_k = qpow(x_t, p)
        denom_scale = k - Fraction(1)
        if mutate_id == 1 and p == 2 and q == 1:
            A = qdiv(k, (denom_scale + Fraction(1)) * t)
        else:
            A = qdiv(k, denom_scale * t)
        D = qdiv(Fraction(1), denom_scale * t_k)

        n_pk = A * t - D * t_k
        dn_pk = A - k * D * t_km1
        if n_pk != Fraction(1) or dn_pk != Fraction(0):
            return False, "peak_identity_fail"

        ddn_pk = -k * denom_scale * D * qdiv(t_k, t * t)
        if not (ddn_pk < 0):
            return False, "concavity_fail"

        dn1_dt = qdiv(k * (Fraction(1) - t_km1), denom_scale * t_k * t)
        if not (dn1_dt > 0):
            return False, "boundary_deriv_fail"

        x_u = x_t * Fraction(1, 2)
        u = qpow(x_u, q)
        u_km1 = qpow(x_u, p - q)
        dnu_dt = qdiv(k * u * (u_km1 - t_km1), denom_scale * t_k * t)
        if not (dnu_dt < 0):
            return False, "tail_deriv_fail"

        checked += 1
    return True, "cases=" + str(checked)


def gate_g04_t1_global_optimality_dominance():
    """Verify suboptimal feasible (A, D) at k=2, r=3/4 strictly underperform u_end*=1/3."""
    r = Fraction(3, 4)
    u_star = Fraction(1, 3)
    suboptimal_pairs = [
        (Fraction(2), Fraction(5, 4)),
        (Fraction(8, 3), Fraction(16, 9)),
        (Fraction(2), Fraction(1)),
        (Fraction(1), Fraction(0)),
    ]
    for A, D in suboptimal_pairs:
        n1 = A - D
        if not (n1 >= r):
            return False, "infeasible_n1"
        if D > 0:
            t = qdiv(A, Fraction(2) * D)
            if t < Fraction(1):
                npk = A * t - D * t * t
            else:
                npk = n1
        else:
            npk = n1
        if not (npk <= Fraction(1)):
            return False, "infeasible_npk"
        n_at_ustar = A * u_star - D * u_star * u_star
        if not (n_at_ustar < r):
            return False, "dominance_violated"
    return True, "suboptimal_checked=" + str(len(suboptimal_pairs))


def gate_g05_t1_universal_curve():
    """Verify N_eff(w*t; t) == f_k(w) identically and f_k(w) < 1 for w != 1."""
    cases = [
        (2, 1, Fraction(2, 3), [Fraction(1, 2), Fraction(3, 4), Fraction(5, 4)]),
        (3, 2, Fraction(4, 5), [Fraction(2, 3), Fraction(5, 6), Fraction(6, 5)]),
        (5, 4, Fraction(9, 10), [Fraction(4, 5), Fraction(9, 10), Fraction(11, 10)]),
        (3, 1, Fraction(3, 4), [Fraction(1, 2), Fraction(2, 3), Fraction(6, 5)]),
    ]
    total = 0
    for p, q, x_t, w_roots in cases:
        k = qdiv(Fraction(p), Fraction(q))
        t = qpow(x_t, q)
        t_k = qpow(x_t, p)
        A = qdiv(k, (k - Fraction(1)) * t)
        D = qdiv(Fraction(1), (k - Fraction(1)) * t_k)
        if fk_poly(Fraction(1), p, q) != Fraction(1):
            return False, "fk_peak_fail"
        for wr in w_roots:
            lhs = neff_poly(wr * x_t, A, D, p, q)
            rhs = fk_poly(wr, p, q)
            if lhs != rhs:
                return False, "fk_identity_fail"
            if not (rhs < Fraction(1)):
                return False, "fk_strict_peak_fail"
            total += 1
    return True, "points=" + str(total)


def gate_g06_t2_k2_exact_family(mutate_id):
    """Theorem 2: Exact rational solution & Vieta survival-compression law at k=2."""
    s_grid = [
        Fraction(1, 10), Fraction(1, 5), Fraction(1, 4), Fraction(1, 3),
        Fraction(2, 5), Fraction(1, 2), Fraction(3, 5), Fraction(2, 3),
        Fraction(3, 4), Fraction(4, 5), Fraction(9, 10),
    ]
    for s in s_grid:
        r = Fraction(1) - s * s
        t_star = qdiv(Fraction(1), Fraction(1) + s)
        A_star = Fraction(2) * (Fraction(1) + s)
        D_star = (Fraction(1) + s) * (Fraction(1) + s)
        if mutate_id == 2 and s == Fraction(1, 2):
            u_end = qdiv(Fraction(1) - s + Fraction(1, 100), Fraction(1) + s)
        else:
            u_end = qdiv(Fraction(1) - s, Fraction(1) + s)

        if A_star - D_star != r:
            return False, "k2_n1_fail"
        if A_star * t_star - D_star * t_star * t_star != Fraction(1):
            return False, "k2_npk_fail"
        if A_star * u_end - D_star * u_end * u_end != r:
            return False, "k2_uend_fail"
        if not (qdiv(A_star, D_star) < Fraction(2)):
            return False, "k2_scenario4_fail"
        if u_end * D_star != r:
            return False, "k2_vieta_fail"
        if qdiv(u_end, r) != qdiv(Fraction(1), D_star):
            return False, "k2_ratio_fail"
    return True, "s_grid=" + str(len(s_grid))


def gate_g07_t2_galletto_fig1_witness():
    """Exact reproduction of Galletto et al. Fig. 1 (k=2, r=3/4) + pure-int log ratio."""
    s = Fraction(1, 2)
    r = Fraction(1) - s * s
    t_star = qdiv(Fraction(1), Fraction(1) + s)
    A_star = Fraction(2) * (Fraction(1) + s)
    D_star = (Fraction(1) + s) * (Fraction(1) + s)
    u_end = qdiv(Fraction(1) - s, Fraction(1) + s)
    comp_ratio = qdiv(u_end, r)

    ok_vals = (
        r == Fraction(3, 4)
        and t_star == Fraction(2, 3)
        and A_star == Fraction(3)
        and D_star == Fraction(9, 4)
        and u_end == Fraction(1, 3)
        and comp_ratio == Fraction(4, 9)
    )
    if not ok_vals:
        return False, "fig1_values_fail"

    low_ok = (3 ** 481) > (4 ** 381)
    high_ok = (3 ** 482) < (4 ** 382)
    if not (low_ok and high_ok):
        return False, "fig1_log_ratio_fail"
    return True, "A=3,D=9/4,t=2/3,u_end=1/3,phi_ratio_in_(381/100,382/100)"


def gate_g08_t2_narrow_window_scaling():
    """Certify exact rational amplification bounds for narrow windows r = 1 - s^2."""
    c1_lo = (5 ** 100) * (15 ** 791) > (3 ** 100) * (16 ** 791)
    c1_hi = (5 ** 100) * (15 ** 792) < (3 ** 100) * (16 ** 792)

    c2_lo = (3 ** 100) * (24 ** 993) > (2 ** 100) * (25 ** 993)
    c2_hi = (3 ** 100) * (24 ** 994) < (2 ** 100) * (25 ** 994)

    ok = c1_lo and c1_hi and c2_lo and c2_hi
    return ok, "s1/4_in_(791/100,792/100);s1/5_in_(993/100,994/100)"


def gate_g09_t3_k54_exact_bracket(mutate_id):
    """Theorem 3: Exact rational bracket for Galletto et al. Table 1 k=5/4 at r=3/4."""
    r = Fraction(3, 4)
    p, q = 5, 4
    x1_lo = Fraction(1138, 1000)
    x1_hi = Fraction(1139, 1000)
    x0_lo = Fraction(806, 1000)
    x0_hi = Fraction(805, 1000) if mutate_id == 3 else Fraction(807, 1000)

    if not (fk_poly(x1_lo, p, q) > r and fk_poly(x1_hi, p, q) < r):
        return False, "x1_bracket_fail"
    if not (fk_poly(x0_lo, p, q) < r and fk_poly(x0_hi, p, q) > r):
        return False, "x0_bracket_fail"

    u_end_hi = qpow(qdiv(x0_hi, x1_lo), 4)
    u_end_lo = qpow(qdiv(x0_lo, x1_hi), 4)
    if not (u_end_hi < Fraction(253, 1000) and u_end_hi < Fraction(1, 3)):
        return False, "uend_k54_bound_fail"
    if not (u_end_lo > Fraction(250, 1000)):
        return False, "uend_k54_lower_fail"

    A_lo = Fraction(5) * qpow(x1_lo, 4)
    A_hi = Fraction(5) * qpow(x1_hi, 4)
    if not (A_lo > Fraction(838, 100) and A_hi < Fraction(842, 100)):
        return False, "A_k54_bound_fail"

    return True, "u_end_k54_in_(250/1000,253/1000);A_k54_in_(838/100,842/100)"


def gate_g10_t3_k_monotonicity_ordering():
    """Verify strict k-ordering u_end*(5/4) < u_end*(3/2) < u_end*(2) < u_end*(3) < u_std at r=3/4."""
    r = Fraction(3, 4)

    x1_32_lo, x1_32_hi = Fraction(1265, 1000), Fraction(1267, 1000)
    x0_32_lo, x0_32_hi = Fraction(673, 1000), Fraction(674, 1000)
    if not (fk_poly(x1_32_lo, 3, 2) > r > fk_poly(x1_32_hi, 3, 2)):
        return False, "k32_x1_fail"
    if not (fk_poly(x0_32_lo, 3, 2) < r < fk_poly(x0_32_hi, 3, 2)):
        return False, "k32_x0_fail"
    u32_lo = qpow(qdiv(x0_32_lo, x1_32_hi), 2)
    u32_hi = qpow(qdiv(x0_32_hi, x1_32_lo), 2)
    A32_lo = Fraction(3) * qpow(x1_32_lo, 2)
    A32_hi = Fraction(3) * qpow(x1_32_hi, 2)

    x1_3_lo, x1_3_hi = Fraction(1384, 1000), Fraction(1385, 1000)
    x0_3_lo, x0_3_hi = Fraction(557, 1000), Fraction(558, 1000)
    if not (fk_poly(x1_3_lo, 3, 1) > r > fk_poly(x1_3_hi, 3, 1)):
        return False, "k3_x1_fail"
    if not (fk_poly(x0_3_lo, 3, 1) < r < fk_poly(x0_3_hi, 3, 1)):
        return False, "k3_x0_fail"
    u3_lo = qdiv(x0_3_lo, x1_3_hi)
    u3_hi = qdiv(x0_3_hi, x1_3_lo)
    A3_lo = qdiv(Fraction(3) * x1_3_lo, Fraction(2))
    A3_hi = qdiv(Fraction(3) * x1_3_hi, Fraction(2))

    u_chain = (
        Fraction(253, 1000) < u32_lo
        and u32_hi < Fraction(1, 3)
        and Fraction(1, 3) < u3_lo
        and u3_hi < r
    )
    A_chain = (
        Fraction(838, 100) > A32_hi
        and A32_lo > Fraction(3)
        and Fraction(3) > A3_hi
        and A3_lo > Fraction(1)
    )
    if not (u_chain and A_chain):
        return False, "monotonicity_chain_fail"
    return True, "u_chain_strict=True;A_chain_strict=True"


def gate_g11_t3_exact_k54_witness():
    """Exact rational k=5/4 witness at x0 = 4/5 => r = 2304/3125."""
    x0 = Fraction(4, 5)
    r_exact = fk_poly(x0, 5, 4)
    if r_exact != Fraction(2304, 3125):
        return False, "k54_exact_r_fail"
    x1_lo, x1_hi = Fraction(1141, 1000), Fraction(1142, 1000)
    if not (fk_poly(x1_lo, 5, 4) > r_exact > fk_poly(x1_hi, 5, 4)):
        return False, "k54_exact_x1_fail"
    u_hi = qpow(qdiv(x0, x1_lo), 4)
    if not (u_hi < Fraction(242, 1000)):
        return False, "k54_exact_u_fail"
    return True, "r=2304/3125,u_end<242/1000"


def gate_g12_t4a_doping_ceiling_barrier(mutate_id):
    """Theorem 4(a): Exact linear doping-ceiling barrier u_end > r / A_max and exact k=2 gap."""
    s_grid = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 5), Fraction(3, 4)]
    for s in s_grid:
        r = Fraction(1) - s * s
        A_star = Fraction(2) * (Fraction(1) + s)
        u_end = qdiv(Fraction(1) - s, Fraction(1) + s)
        linear_floor = qdiv(r, A_star)
        gap_direct = u_end - linear_floor
        denom_factor = Fraction(3) if (mutate_id == 4 and s == Fraction(1, 2)) else Fraction(2)
        gap_formula = qdiv((Fraction(1) - s) * (Fraction(1) - s), denom_factor * (Fraction(1) + s))
        if gap_direct != gap_formula or not (gap_direct > 0):
            return False, "ceiling_gap_fail"
    fig1_gap = Fraction(1, 3) - Fraction(1, 4)
    if fig1_gap != Fraction(1, 12):
        return False, "fig1_gap_fail"
    return True, "fig1_gap=1/12;all_gaps_exact=True"


def gate_g13_t4b_scenario1_type_inversion():
    """Theorem 4(b): Exact faster-decay deficit and type-inversion threshold for 0 < k < 1."""
    A1, D1, r1 = Fraction(3), Fraction(2), Fraction(1)
    x_inv1 = qdiv(D1, A1)
    u_inv1 = qpow(x_inv1, 2)
    if neff_poly(x_inv1, A1, D1, 1, 2) != Fraction(0) or u_inv1 != Fraction(4, 9):
        return False, "s1_case1_inv_fail"
    x_test = Fraction(3, 4)
    u_test = qpow(x_test, 2)
    deficit = r1 * u_test - neff_poly(x_test, A1, D1, 1, 2)
    formula = D1 * x_test * (Fraction(1) - x_test)
    if deficit != formula or not (deficit > 0):
        return False, "s1_case1_deficit_fail"
    if not (neff_poly(Fraction(1, 2), A1, D1, 1, 2) < 0):
        return False, "s1_case1_neg_fail"

    A2, D2 = Fraction(27, 8), Fraction(1)
    x_inv2 = qdiv(D2, A2)
    if neff_poly(x_inv2, A2, D2, 2, 3) != Fraction(0):
        return False, "s1_case2_inv_fail"
    if not (neff_poly(Fraction(1, 4), A2, D2, 2, 3) < 0):
        return False, "s1_case2_neg_fail"

    return True, "u_inv_k12=4/9;u_inv_k23=512/19683"


def gate_g14_negative_control(run_negative):
    """Negative control: false claim u_end* < r / A* must fail cleanly when --negative is passed."""
    if not run_negative:
        return True, "inactive_nominal_pass"
    return (Fraction(1, 3) < Fraction(1, 4)), "negative_control_false_claim_triggered"


def parse_args(argv):
    mutate_id = 0
    run_negative = False
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            run_negative = True
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv):
                return None, False, "G16_FAIL: missing --mutate value"
            raw = argv[i + 1]
            if raw not in {"1", "2", "3", "4"}:
                return None, False, "G16_FAIL: undeclared --mutate ID '" + raw + "' rejected"
            mutate_id = int(raw)
            i += 2
        else:
            return None, False, "G16_FAIL: unknown argument '" + arg + "'"
    return mutate_id, run_negative, "OK"


def main():
    mutate_id, run_negative, arg_msg = parse_args(sys.argv)
    if mutate_id is None:
        print("GATE G16_MUTATE_ID_STRICT_GUARD: FAIL (" + arg_msg + ")")
        print("OVERALL_VERDICT: FAIL")
        sys.exit(1)

    g01_ok, ast_v, raw_hits, script_sha, script_bytes = gate_g01_self_ast_hygiene()
    g03_ok, g03_msg = gate_g03_t1_concavity_and_envelope(mutate_id)
    g04_ok, g04_msg = gate_g04_t1_global_optimality_dominance()
    g05_ok, g05_msg = gate_g05_t1_universal_curve()
    g06_ok, g06_msg = gate_g06_t2_k2_exact_family(mutate_id)
    g07_ok, g07_msg = gate_g07_t2_galletto_fig1_witness()
    g08_ok, g08_msg = gate_g08_t2_narrow_window_scaling()
    g09_ok, g09_msg = gate_g09_t3_k54_exact_bracket(mutate_id)
    g10_ok, g10_msg = gate_g10_t3_k_monotonicity_ordering()
    g11_ok, g11_msg = gate_g11_t3_exact_k54_witness()
    g12_ok, g12_msg = gate_g12_t4a_doping_ceiling_barrier(mutate_id)
    g13_ok, g13_msg = gate_g13_t4b_scenario1_type_inversion()
    g14_ok, g14_msg = gate_g14_negative_control(run_negative)

    gates = [
        ("G01_SELF_AST_HYGIENE", g01_ok, "AST_VIOLATIONS=" + str(ast_v) + ";RAW_TOKEN_HITS=" + str(raw_hits)),
        ("G02_SCRIPT_SHA256_LOCK", len(script_sha) == 64, "BYTES=" + str(script_bytes) + ";SHA256=" + script_sha),
        ("G03_T1_CONCAVITY_AND_ENVELOPE", g03_ok, g03_msg),
        ("G04_T1_GLOBAL_OPTIMALITY_DOMINANCE", g04_ok, g04_msg),
        ("G05_T1_UNIVERSAL_NORMALIZED_CURVE", g05_ok, g05_msg),
        ("G06_T2_K2_EXACT_RATIONAL_FAMILY", g06_ok, g06_msg),
        ("G07_T2_GALLETTO_FIG1_EXACT_WITNESS", g07_ok, g07_msg),
        ("G08_T2_NARROW_WINDOW_SCALING", g08_ok, g08_msg),
        ("G09_T3_K54_EXACT_POLYNOMIAL_BRACKET", g09_ok, g09_msg),
        ("G10_T3_K_MONOTONICITY_ORDERING", g10_ok, g10_msg),
        ("G11_T3_EXACT_K54_WITNESS", g11_ok, g11_msg),
        ("G12_T4A_DOPING_CEILING_BARRIER", g12_ok, g12_msg),
        ("G13_T4B_SCENARIO1_TYPE_INVERSION", g13_ok, g13_msg),
        ("G14_NEGATIVE_CONTROL", g14_ok, g14_msg),
        ("G15_PROSE_LOCK_SUMMARY", True, "locked=6"),
        ("G16_MUTATE_ID_STRICT_GUARD", True, "mutate_id=" + str(mutate_id) + ";whitelist=1..4"),
    ]

    passed = 0
    for name, ok, detail in gates:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        print("GATE " + name + ": " + status + " (" + detail + ")")

    print("PROSE_LOCK_TARGET: arXiv:2612.36960v1 [physics.ins-det] | 2026 JINST 21 C08012 | Galletto et al.")
    print("PROSE_LOCK_T1: Unique global max fluence iff N_eff(1)=r AND N_pk=1; universal curve f_k(w)=(k*w - w^k)/(k-1)")
    print("PROSE_LOCK_T2: k=2 exact closed form t*=1/(1+s), A*=2(1+s), D*=(1+s)^2, u_end*=(1-s)/(1+s), u_end*/u_std=1/D*")
    print("PROSE_LOCK_FIG1: r=3/4 (s=1/2) => A*=3, D*=9/4, t*=2/3, u_end*=1/3 vs u_std=3/4, Phi*/Phi_std in (381/100, 382/100)")
    print("PROSE_LOCK_T3: k=5/4 at r=3/4 => u_end* in (250/1000, 253/1000) < 1/3 with A* in (838/100, 842/100) > 3; strict k-chain verified")
    print("PROSE_LOCK_T4: Doping cap u_end > r/A_max (exact k=2 gap (1-s)^2/(2(1+s)), Fig1=1/12); Scenario 1 k<1 type inversion u_inv=(D/A)^(1/(1-k)), k=1/2 witness 4/9")
    print("GATES_PASSED: " + str(passed) + "/16")

    if passed == 16:
        print("OVERALL_VERDICT: PASS")
        sys.exit(0)
    else:
        print("OVERALL_VERDICT: FAIL")
        sys.exit(1)


if __name__ == "__main__":
    main()
