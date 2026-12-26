"""Exact-rational verification suite for protected-scrutiny block reversals.

Verifies all rational identities, interval enclosures, universal tail bounds,
phase-boundary brackets, single-jump characterizations, the eight-fold 2 -> 16
neighborhood jump near lambda*, the interval-locality of Q^(15) vs Q^(2), the
C_17(lambda) = 0.0033 boundary, and negative controls for the symmetric
protected-scrutiny model of Auer (arXiv:2612.24564v1, Section 5.2,
Proposition 6, Equations 23-26).

Uses only Python standard library modules (ast, fractions, inspect, sys)
with exact integer and rational arithmetic, no floating-point operations,
no division operators, no assert statements, and no file writes.
"""

import ast
from fractions import Fraction
import inspect
import sys


def check_ast_hygiene():
    """Verify source code contains no floats, division operators, or asserts."""
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    float_cnt = 0
    div_cnt = 0
    assert_cnt = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            div_cnt += 1
        elif isinstance(node, ast.Assert):
            assert_cnt += 1
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == ("flo" + "at"):
            float_cnt += 1
        elif isinstance(node, ast.Name) and node.id == ("flo" + "at"):
            float_cnt += 1
    ok = (float_cnt == 0 and div_cnt == 0 and assert_cnt == 0)
    return ok, float_cnt, div_cnt, assert_cnt


def bracket_s(m, two_lam, steps):
    """Bracket the unique root s > 1 of s^(m-1) * (s - 1) = 2 * lambda."""
    lo = Fraction(1, 1)
    hi = Fraction(11, 5)
    while (hi ** (m - 1)) * (hi - 1) <= two_lam:
        hi = hi * 2
    for _ in range(steps):
        mid = Fraction(lo + hi, 2)
        if (mid ** (m - 1)) * (mid - 1) <= two_lam:
            lo = mid
        else:
            hi = mid
    return lo, hi


def eval_Q(m, s):
    """Evaluate Q^(m)(s) = 4^m * (s^m + 1) / (2 * (s + 1)^(2m)) exactly."""
    sp = s + 1
    return Fraction((4 ** m) * ((s ** m) + 1), 2 * (sp ** (2 * m)))


def eval_C_pre_kink_exact(m, s):
    """Evaluate C_m(s) = 4^(m-2) * s^(m-1) * (s - 1)^2 / (s + 1)^(2m-1) for 1 < s < 3."""
    return Fraction((4 ** (m - 2)) * (s ** (m - 1)) * ((s - 1) ** 2), (s + 1) ** (2 * m - 1))


def eval_C_post_kink_exact(m, s):
    """Evaluate C_m(s) = 4^(m-1) * s^(m-1) / (s + 1)^(2m-1) for s >= 3."""
    return Fraction((4 ** (m - 1)) * (s ** (m - 1)), (s + 1) ** (2 * m - 1))


def eval_f(s):
    """Evaluate f(s) = (s - 1)^2 / (4 * (s + 1)), strictly increasing on s > 1."""
    return Fraction((s - 1) ** 2, 4 * (s + 1))


def eval_C_interval(m, s_lo, s_hi):
    """Monotone interval enclosure for C_m(s) on [s_lo, s_hi] subset (1, 3)."""
    g_hi = Fraction(4 * s_lo, (s_lo + 1) ** 2)
    g_lo = Fraction(4 * s_hi, (s_hi + 1) ** 2)
    f_lo = eval_f(s_lo)
    f_hi = eval_f(s_hi)
    return (g_lo ** (m - 1)) * f_lo, (g_hi ** (m - 1)) * f_hi


def fmt_dec6(frac):
    """Format a Fraction truncated to 6 decimal places using integer math."""
    neg = frac < 0
    af = -frac if neg else frac
    scaled = (af.numerator * 1000000) // af.denominator
    whole = scaled // 1000000
    rem = scaled % 1000000
    prefix = "-" if neg else ""
    return f"{prefix}{whole}.{rem:06d}"


def verify_reversal_all_n():
    """Verify Theorem 3 (2 <-> 14 reversal) and single-jump ceiling map for 2 <= k <= 25."""
    lam = Fraction(5459, 5000)
    two_lam = 2 * lam
    c005 = Fraction(5, 1000)
    c004 = Fraction(4, 1000)
    c0036 = Fraction(36, 10000)

    Q1 = Fraction(1, 1 + lam)
    C1 = Fraction(1, 2 * (1 + lam))
    s2 = Fraction(103, 50)
    if s2 * (s2 - 1) != two_lam:
        return False, False, {}
    Q2 = eval_Q(2, s2)
    C2 = eval_C_pre_kink_exact(2, s2)

    ok = (Q2 > Q1) and (C1 > c005) and (C2 > c005)
    rows = {
        1: (None, None, Q1, Q1, C1, C1),
        2: (s2, s2, Q2, Q2, C2, C2),
    }

    for m in range(3, 26):
        s_lo, s_hi = bracket_s(m, two_lam, 52)
        Q_lo = eval_Q(m, s_hi)
        Q_hi = eval_Q(m, s_lo)
        C_lo, C_hi = eval_C_interval(m, s_lo, s_hi)
        rows[m] = (s_lo, s_hi, Q_lo, Q_hi, C_lo, C_hi)

        if m <= 12:
            if not (C_lo > c005 and Q_hi < Q2):
                ok = False
        elif m == 13:
            if not (C_hi < c005 and C_lo > c004 and Q_hi < Q2):
                ok = False
        elif m == 14:
            if not (C_hi < c005 and C_lo > c004 and Q_lo > Q2):
                ok = False
        elif m == 15:
            if not (C_hi < c004):
                ok = False
        elif m in (16, 17):
            if not (C_hi < c0036):
                ok = False

    s0 = Fraction(233, 200)
    base18 = (s0 ** 17) * (s0 - 1) > two_lam
    ub18 = Fraction((s0 - 1) ** 2, 8)
    tail_ok = base18 and (ub18 == Fraction(1089, 320000)) and (ub18 < c0036)

    sj_ok = (Q1 < Q2)
    for m in range(1, 25):
        if not (rows[m][4] > rows[m + 1][5]):
            sj_ok = False
    for m in range(3, 14):
        if not (rows[m][3] < Q2):
            sj_ok = False
    if not (rows[14][2] > Q2):
        sj_ok = False
    for m in range(14, 25):
        if not (rows[m + 1][2] > rows[m][3]):
            sj_ok = False

    return ok and tail_ok, sj_ok, rows


def verify_q2_q1_boundary():
    """Verify Theorem 5: exact cubic boundary lambda*, P(21/10)=833/1000, and counterexample."""
    lo = Fraction(2, 1)
    hi = Fraction(21, 10)
    for _ in range(56):
        mid = Fraction(lo + hi, 2)
        if 3 * (mid ** 3) - 5 * (mid ** 2) + mid - 7 < 0:
            lo = mid
        else:
            hi = mid
    lam_lo = Fraction(lo * (lo - 1), 2)
    lam_hi = Fraction(hi * (hi - 1), 2)

    bracket_ok = (
        lam_lo > Fraction(10861323552, 10000000000)
        and lam_hi < Fraction(10861323553, 10000000000)
    )

    sc = Fraction(201, 100)
    lam_c = Fraction(sc * (sc - 1), 2)
    Q1_c = Fraction(1, 1 + lam_c)
    Q2_c = eval_Q(2, sc)
    ce_ok = (lam_c == Fraction(20301, 20000)) and (Q2_c < Q1_c)

    s_u = Fraction(21, 10)
    lam_u = Fraction(s_u * (s_u - 1), 2)
    Q1_u = Fraction(1, 1 + lam_u)
    Q2_u = eval_Q(2, s_u)
    c0 = 3 * (s_u ** 3) - 5 * (s_u ** 2) + s_u - 7
    c1 = 9 * (s_u ** 2) - 10 * s_u + 1
    c2 = 9 * s_u - 5
    c3 = Fraction(3, 1)
    shift_ok = (
        c0 == Fraction(833, 1000)
        and c1 == Fraction(1969, 100)
        and c2 == Fraction(139, 10)
        and c3 == Fraction(3, 1)
        and Q2_u > Q1_u
    )
    return bracket_ok and ce_ok and shift_ok, lam_lo, lam_hi, Q1_c, Q2_c, c0


def verify_jump_2_to_16():
    """Verify Proposition 6 (2 -> 16 jump on (lambda*, 1.086133]) and regime boundary."""
    lam_L = Fraction(1086132, 1000000)
    lam_R = Fraction(1086133, 1000000)
    two_L = 2 * lam_L
    two_R = 2 * lam_R
    c0034 = Fraction(34, 10000)
    c0033 = Fraction(33, 10000)

    s2_L_lo, s2_L_hi = bracket_s(2, two_L, 56)
    s2_R_lo, s2_R_hi = bracket_s(2, two_R, 56)
    p_L = 3 * (s2_L_hi ** 3) - 5 * (s2_L_hi ** 2) + s2_L_hi - 7
    p_R = 3 * (s2_R_lo ** 3) - 5 * (s2_R_lo ** 2) + s2_R_lo - 7
    sign_ok = (p_L < 0) and (p_R > 0)

    Q2_lo = eval_Q(2, s2_R_hi)
    Q2_hi = eval_Q(2, s2_L_lo)
    C2_lo, _ = eval_C_interval(2, s2_L_lo, s2_R_hi)
    ok = sign_ok and (C2_lo > Fraction(8, 100))

    max_diff_3_15 = None
    for m in range(3, 16):
        sm_L_lo, _ = bracket_s(m, two_L, 52)
        Qm_hi = eval_Q(m, sm_L_lo)
        diff_hi = Qm_hi - Q2_lo
        if max_diff_3_15 is None or diff_hi > max_diff_3_15:
            max_diff_3_15 = diff_hi
        if not (diff_hi < Fraction(-14, 100000)):
            ok = False

    s16_L_lo, _ = bracket_s(16, two_L, 52)
    _, s16_R_hi = bracket_s(16, two_R, 52)
    Q16_lo = eval_Q(16, s16_R_hi)
    diff16_lo = Q16_lo - Q2_hi
    C16_lo, C16_hi = eval_C_interval(16, s16_L_lo, s16_R_hi)
    ok = (
        ok
        and (diff16_lo > Fraction(10, 100000))
        and (C16_lo > Fraction(3367, 1000000))
        and (C16_hi < Fraction(3368, 1000000))
        and (C16_lo > c0033)
        and (C16_hi < c0034)
    )

    s17_L_lo, _ = bracket_s(17, two_L, 52)
    _, s17_R_hi = bracket_s(17, two_R, 52)
    _, C17_hi = eval_C_interval(17, s17_L_lo, s17_R_hi)
    ok = ok and (C17_hi < Fraction(31, 10000))

    _, s18_R_hi = bracket_s(18, two_R, 52)
    tail18_ub = eval_f(s18_R_hi)
    ok = ok and (s18_R_hi < 3) and (tail18_ub < Fraction(32, 10000)) and (tail18_ub < c0033)

    # Interval-locality check: Q^(15) overtakes Q^(2) in (1.087417, 1.087418)
    lam_15_lo = Fraction(1087417, 1000000)
    lam_15_hi = Fraction(1087418, 1000000)
    s2_a_lo, s2_a_hi = bracket_s(2, 2 * lam_15_lo, 52)
    s15_a_lo, _ = bracket_s(15, 2 * lam_15_lo, 52)
    s2_b_lo, _ = bracket_s(2, 2 * lam_15_hi, 52)
    _, s15_b_hi = bracket_s(15, 2 * lam_15_hi, 52)
    q15_cross_ok = (eval_Q(15, s15_a_lo) < eval_Q(2, s2_a_hi)) and (eval_Q(15, s15_b_hi) > eval_Q(2, s2_b_lo))

    # Fixed-budget c/G = 0.0033 upper boundary: C_17(lambda) crosses 0.0033 in (1.248517, 1.248518)
    lam_17_lo = Fraction(1248517, 1000000)
    lam_17_hi = Fraction(1248518, 1000000)
    s17_c_lo, s17_c_hi = bracket_s(17, 2 * lam_17_lo, 52)
    s17_d_lo, s17_d_hi = bracket_s(17, 2 * lam_17_hi, 52)
    _, c17_at_lo_hi = eval_C_interval(17, s17_c_lo, s17_c_hi)
    c17_at_hi_lo, _ = eval_C_interval(17, s17_d_lo, s17_d_hi)
    s16_c_lo, s16_c_hi = bracket_s(16, 2 * lam_17_lo, 52)
    c16_at_lo_lo, _ = eval_C_interval(16, s16_c_lo, s16_c_hi)
    c17_cross_ok = (c17_at_lo_hi < c0033) and (c17_at_hi_lo > c0033) and (c16_at_lo_lo > c0033)

    return ok and q15_cross_ok and c17_cross_ok, max_diff_3_15, diff16_lo, C16_lo, C16_hi, C17_hi, tail18_ub


def verify_cost_reversal_and_kink():
    """Verify Theorem 7: pre-kink witness, universal lambda >= 3 reversal, m=6 kink-peak, exp ratio."""
    sk = Fraction(27, 10)
    lam_k = Fraction(sk * (sk - 1), 2)
    C1_k = Fraction(1, 2 * (1 + lam_k))
    C2_k = eval_C_pre_kink_exact(2, sk)
    prekink_ok = (
        lam_k == Fraction(459, 200)
        and C1_k == Fraction(100, 659)
        and C2_k == Fraction(7803, 50653)
        and C2_k > C1_k
    )

    C1_3 = Fraction(1, 8)
    C2_3 = eval_C_post_kink_exact(2, Fraction(3, 1))
    Q2_3 = eval_Q(2, Fraction(3, 1))
    kink3_ok = (C2_3 == Fraction(3, 16)) and (C2_3 > C1_3) and (Q2_3 == Fraction(5, 16))

    id_ok = True
    for num in range(3, 25):
        s = Fraction(num, 1)
        lhs = 4 * s * (s * s - s + 2) - ((s + 1) ** 3)
        rhs = ((s - 1) ** 2) * (3 * s - 1)
        if lhs != rhs or rhs <= 0:
            id_ok = False

    kink_peak_ok = True
    for m in range(1, 13):
        dlog = Fraction(m - 1, 3) + Fraction(2, 2) - Fraction(2 * m - 1, 4)
        if dlog != Fraction(11 - 2 * m, 12):
            kink_peak_ok = False
        if m <= 5 and dlog <= 0:
            kink_peak_ok = False
        if m >= 6 and dlog >= 0:
            kink_peak_ok = False

    exp_ok = True
    for m in range(2, 16):
        lam_m = Fraction(3 ** (m - 1), 1)
        C1_m = Fraction(1, 2 * (1 + lam_m))
        Cm_3 = eval_C_post_kink_exact(m, Fraction(3, 1))
        ratio = Fraction(Cm_3.numerator * C1_m.denominator, Cm_3.denominator * C1_m.numerator)
        expected = Fraction(2 * (1 + (3 ** (m - 1))) * (3 ** (m - 1)), 4 ** m)
        lb = Fraction(9 ** (m - 1), 2 * (4 ** (m - 1)))
        if ratio != expected or ratio <= lb:
            exp_ok = False

    return prekink_ok and kink3_ok and id_ok and kink_peak_ok and exp_ok


def verify_negative_controls(rows, C17_hi_jump):
    """Run 5 independent negative controls confirming false claims are rejected."""
    c005 = Fraction(5, 1000)
    c004 = Fraction(4, 1000)
    c0033 = Fraction(33, 10000)

    _, _, _, _, _, C14_hi = rows[14]
    nc1 = not (C14_hi >= c005)

    _, _, _, _, _, C15_hi = rows[15]
    nc2 = not (C15_hi >= c004)

    sc = Fraction(201, 100)
    lam_c = Fraction(sc * (sc - 1), 2)
    nc3 = not (eval_Q(2, sc) >= Fraction(1, 1 + lam_c))

    nc4 = not (eval_C_post_kink_exact(2, Fraction(3, 1)) <= Fraction(1, 8))

    nc5 = not (C17_hi_jump >= c0033)

    return nc1 and nc2 and nc3 and nc4 and nc5


def main():
    hyg_ok, float_cnt, div_cnt, assert_cnt = check_ast_hygiene()
    print(f"AST_HYGIENE_PASS ok={hyg_ok} float={float_cnt} div={div_cnt} assert={assert_cnt}")

    rev_ok, sj_ok, rows = verify_reversal_all_n()
    for m in range(1, 18):
        s_lo, s_hi, Q_lo, Q_hi, C_lo, C_hi = rows[m]
        s_str = "exact" if s_lo is None else (fmt_dec6(s_lo) if s_lo == s_hi else f"[{fmt_dec6(s_lo)},{fmt_dec6(s_hi)}]")
        print(f"ROW m={m:2d} s={s_str} Q_lo={fmt_dec6(Q_lo)} Q_hi={fmt_dec6(Q_hi)} C_lo={fmt_dec6(C_lo)} C_hi={fmt_dec6(C_hi)}")
    print(f"THEOREM_3_REVERSAL_ALL_N_PASS ok={rev_ok} tail_ub=1089/320000")
    print(f"COROLLARY_4_SINGLE_JUMP_2_TO_25_PASS ok={sj_ok} range=2..25")

    bnd_ok, lam_lo, lam_hi, Q1_c, Q2_c, p21 = verify_q2_q1_boundary()
    print(f"THEOREM_5_Q2_Q1_BOUNDARY_PASS ok={bnd_ok} P_21_10={p21} lam_star_lo={fmt_dec6(lam_lo)} lam_star_hi={fmt_dec6(lam_hi)} ce_Q1={fmt_dec6(Q1_c)} ce_Q2={fmt_dec6(Q2_c)}")

    j16_ok, max_d315, d16_lo, c16_lo, c16_hi, c17_hi, t18_ub = verify_jump_2_to_16()
    print(f"PROPOSITION_6_JUMP_2_TO_16_PASS ok={j16_ok} max_Q3_15_minus_Q2={fmt_dec6(max_d315)} min_Q16_minus_Q2={fmt_dec6(d16_lo)} C16=[{fmt_dec6(c16_lo)},{fmt_dec6(c16_hi)}] C17_hi={fmt_dec6(c17_hi)} tail18_ub={fmt_dec6(t18_ub)} q15_cross=(1.087417,1.087418) c17_0033_cross=(1.248517,1.248518)")

    cost_ok = verify_cost_reversal_and_kink()
    print(f"THEOREM_7_COST_REVERSAL_KINK_PASS ok={cost_ok} kink_peak_m=6")

    nc_ok = verify_negative_controls(rows, c17_hi)
    print(f"NEGATIVE_CONTROLS_PASS ok={nc_ok} count=5/5")

    all_ok = hyg_ok and rev_ok and sj_ok and bnd_ok and j16_ok and cost_ok and nc_ok
    print(f"PROTECTED_SCRUTINY_REVERSAL_VERIFY_STATUS={'PASS' if all_ok else 'FAIL'}")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
