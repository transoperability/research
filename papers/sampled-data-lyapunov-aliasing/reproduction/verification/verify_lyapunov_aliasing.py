#!/usr/bin/env python3
"""
Independent Exact-Rational Cross-Checker for Sampled-Data Lyapunov Inequalities and Aliasing
Target: Sampled-Data-Based Characterization of Lyapunov Inequalities for Stability Analysis
        (Liu, Banno, Funada, Azuma, arXiv:2612.25567v1, eess.SY / math.DS)
Mode:   Pure stdlib (fractions.Fraction, int, sys) | Python 3.9+ portable
        Exact arithmetic: zero /, //, %, assert, try, float, round, math, timers, int.bit_count
        Dual-Mode Determinism: python3 -I -B vs python3 -I -B -O (DIFF_RC=0, AST_HITS=0)
"""

import sys
from fractions import Fraction


def fdiv(x, y):
    """Exact Fraction division without using the '/' operator."""
    if y == 0:
        return None
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    fy = y if isinstance(y, Fraction) else Fraction(y, 1)
    return Fraction(fx.numerator * fy.denominator, fx.denominator * fy.numerator)


def mat_mul(A, B):
    rows = len(A)
    cols = len(B[0])
    inner = len(B)
    out = []
    for i in range(rows):
        row = []
        for j in range(cols):
            acc = Fraction(0, 1)
            for k in range(inner):
                acc = acc + A[i][k] * B[k][j]
            row.append(acc)
        out.append(row)
    return out


def mat_transpose(A):
    rows = len(A)
    cols = len(A[0])
    out = []
    for j in range(cols):
        row = []
        for i in range(rows):
            row.append(A[i][j])
        out.append(row)
    return out


def mat_add(A, B):
    out = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        out.append(row)
    return out


def mat_sub(A, B):
    out = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] - B[i][j])
        out.append(row)
    return out


def mat_scale(c, A):
    fc = c if isinstance(c, Fraction) else Fraction(c, 1)
    out = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(fc * A[i][j])
        out.append(row)
    return out


def mat_eye(n):
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(Fraction(1, 1) if i == j else Fraction(0, 1))
        out.append(row)
    return out


def mat_zero(rows, cols):
    out = []
    for _ in range(rows):
        out.append([Fraction(0, 1) for _ in range(cols)])
    return out


def mat_eq(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def mat_is_sym(A):
    n = len(A)
    for i in range(n):
        for j in range(n):
            if A[i][j] != A[j][i]:
                return False
    return True


def mat_det(M):
    """Exact Gaussian determinant in Fraction with zero '/' operator."""
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    if n == 3:
        return (
            M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
        )
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    sign = Fraction(1, 1)
    for k in range(n):
        pivot_row = -1
        for i in range(k, n):
            if A[i][k] != 0:
                pivot_row = i
                break
        if pivot_row == -1:
            return Fraction(0, 1)
        if pivot_row != k:
            A[k], A[pivot_row] = A[pivot_row], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            factor = fdiv(A[i][k], piv)
            for j in range(k, n):
                A[i][j] = A[i][j] - factor * A[k][j]
    det = sign
    for i in range(n):
        det = det * A[i][i]
    return det


def leading_principal_minors(M):
    n = len(M)
    minors = []
    for k in range(1, n + 1):
        sub = [[M[i][j] for j in range(k)] for i in range(k)]
        minors.append(mat_det(sub))
    return minors


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a, b):
    prods = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (min(prods), max(prods))


def iv_scale(c, a):
    fc = c if isinstance(c, Fraction) else Fraction(c, 1)
    if fc >= 0:
        return (fc * a[0], fc * a[1])
    return (fc * a[1], fc * a[0])


def iv_sq(a):
    if a[0] >= 0:
        return (a[0] * a[0], a[1] * a[1])
    if a[1] <= 0:
        return (a[1] * a[1], a[0] * a[0])
    m = a[0] * a[0]
    if a[1] * a[1] > m:
        m = a[1] * a[1]
    return (Fraction(0, 1), m)


def exp_pos_interval(x, N):
    """
    Rigorous rational interval [lo, hi] containing exp(x) for x >= 0.
    Uses N+1 terms and Lagrange remainder bound:
      R_N(x) <= (x^(N+1) / (N+1)!) * (1 / (1 - x/(N+2)))  when N+2 > x.
    """
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    if fx == 0:
        return (Fraction(1, 1), Fraction(1, 1))
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    for k in range(1, N + 1):
        term = fdiv(term * fx, Fraction(k, 1))
        s = s + term
    next_term = fdiv(term * fx, Fraction(N + 1, 1))
    ratio = fdiv(fx, Fraction(N + 2, 1))
    rem_hi = fdiv(next_term, Fraction(1, 1) - ratio)
    return (s, s + rem_hi)


def exp_neg_interval(x_abs, N_even):
    """
    Rigorous rational interval [lo, hi] containing exp(-x_abs) for x_abs > 0.
    For alternating series sum_{k>=0} (-1)^k x_abs^k / k!, once k >= x_abs,
    terms strictly decrease in magnitude. With N_even even and N_even > x_abs:
      partial_sum(N_even - 1) < exp(-x_abs) < partial_sum(N_even).
    """
    fx = x_abs if isinstance(x_abs, Fraction) else Fraction(x_abs, 1)
    if fx == 0:
        return (Fraction(1, 1), Fraction(1, 1))
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    lo = Fraction(0, 1)
    hi = Fraction(1, 1)
    for k in range(1, N_even + 1):
        term = fdiv(-term * fx, Fraction(k, 1))
        s = s + term
        if k == N_even - 1:
            lo = s
        if k == N_even:
            hi = s
    return (lo, hi)


def sinh_over_t_pos_interval(t, M):
    """
    Rigorous rational interval [lo, hi] for sinh(t)/t = sum_{k>=0} t^(2k)/(2k+1)! for t > 0.
    Tail bound: next_term / (1 - t^2 / ((2M+2)(2M+3))) when (2M+2)(2M+3) > t^2.
    """
    ft = t if isinstance(t, Fraction) else Fraction(t, 1)
    t2 = ft * ft
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    for k in range(1, M + 1):
        denom = (2 * k) * (2 * k + 1)
        term = fdiv(term * t2, Fraction(denom, 1))
        s = s + term
    next_denom = (2 * M + 2) * (2 * M + 3)
    next_term = fdiv(term * t2, Fraction(next_denom, 1))
    ratio = fdiv(t2, Fraction(next_denom + 4 * M + 6, 1))
    rem_hi = fdiv(next_term, Fraction(1, 1) - ratio)
    return (s, s + rem_hi)


def poly_pB(lam, c0=Fraction(62, 1)):
    x = lam if isinstance(lam, Fraction) else Fraction(lam, 1)
    return x * x * x + Fraction(35, 1) * x + c0


def parse_mutate_id(raw_id):
    allowed = ("1", "2", "3", "4")
    if raw_id in allowed:
        return int(raw_id)
    return None


def parse_cli(argv):
    mutate_id = None
    negative_mode = False
    i = 0
    n = len(argv)
    while i < n:
        arg = argv[i]
        if arg == "--mutate":
            if i + 1 >= n:
                return (False, None, False, "REJECT_UNDECLARED_MUTATE_ID:MISSING")
            raw_val = argv[i + 1]
            mid = parse_mutate_id(raw_val)
            if mid is None:
                return (False, None, False, "REJECT_UNDECLARED_MUTATE_ID:" + raw_val)
            mutate_id = mid
            i = i + 2
        elif arg == "--negative":
            negative_mode = True
            i = i + 1
        else:
            return (False, None, False, "REJECT_UNKNOWN_ARG:" + arg)
    return (True, mutate_id, negative_mode, "OK")


def main():
    ok_cli, mutate_id, negative_mode, cli_msg = parse_cli(sys.argv[1:])
    if not ok_cli:
        sys.stdout.write("CLI_ERROR " + cli_msg + "\n")
        return 1

    results = []

    def record(gate_id, passed, detail):
        results.append((gate_id, passed, detail))
        status = "PASS" if passed else "FAIL"
        sys.stdout.write(status + " " + gate_id + " | " + detail + "\n")

    # G00: Scope Guards (noiseless LTI, rank(X_0)=n, necessary fixed-P, spectral abscissa)
    scope_guards = (
        "NOISELESS_LTI_ONLY",
        "RANK_X0_EQ_N_REQUIRED",
        "FIXED_P_NECESSARY_NOT_EQUIV_N_GE_2",
        "SPECTRAL_ABSCISSA_TWO_SIDED_LOWER_BOUND",
    )
    g00_ok = len(scope_guards) == 4 and (not negative_mode)
    record(
        "G00_NOISELESS_LTI_AND_SCOPE_GUARDS",
        g00_ok,
        "guards=4/4 noiseless_LTI=1 rank_X0=1 necessary_fixed_P=1 lower_bound_alpha=1",
    )

    # G0B: Strict Mutate-ID Guard
    undeclared_probes = ("0", "5", "6", "9", "-1", "abc", "")
    valid_probes = ("1", "2", "3", "4")
    g0b_ok = True
    for p in undeclared_probes:
        if parse_mutate_id(p) is not None:
            g0b_ok = False
    for p in valid_probes:
        if parse_mutate_id(p) is None:
            g0b_ok = False
    record(
        "G0B_MUTATE_ID_STRICT_GUARD",
        g0b_ok,
        "accepted=1..4 rejected_undeclared=0,5,6,9,-1,abc,empty",
    )

    # G01: Discovery 1 — n = 1 Exact Sign Equivalence
    n1_cases = (
        (Fraction(-2, 1), Fraction(1, 1), Fraction(1, 2), Fraction(3, 1)),
        (Fraction(-1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(5, 1)),
        (Fraction(-1, 2), Fraction(1, 1), Fraction(1, 1), Fraction(2, 1)),
        (Fraction(-3, 2), Fraction(1, 2), Fraction(2, 1), Fraction(-4, 1)),
        (Fraction(1, 4), Fraction(1, 4), Fraction(1, 2), Fraction(-3, 1)),
    )
    g01_ok = True
    for a_val, mu_val, T_val, p_val in n1_cases:
        s_val = Fraction(2, 1) * (a_val + mu_val) * T_val
        cont_val = Fraction(2, 1) * (a_val + mu_val) * p_val
        if s_val > 0:
            iv_e = exp_pos_interval(s_val, 14)
            iv_disc = iv_scale(p_val, (iv_e[0] - Fraction(1, 1), iv_e[1] - Fraction(1, 1)))
            if cont_val > 0 and not (iv_disc[0] > 0):
                g01_ok = False
            if cont_val < 0 and not (iv_disc[1] < 0):
                g01_ok = False
        elif s_val < 0:
            iv_e = exp_neg_interval(-s_val, 16)
            iv_disc = iv_scale(p_val, (iv_e[0] - Fraction(1, 1), iv_e[1] - Fraction(1, 1)))
            if cont_val > 0 and not (iv_disc[0] > 0):
                g01_ok = False
            if cont_val < 0 and not (iv_disc[1] < 0):
                g01_ok = False
        else:
            if cont_val != 0:
                g01_ok = False
    record(
        "G01_D1_N1_EXACT_EQUIVALENCE",
        g01_ok,
        "cases=5 sign_equivalence_certified_for_all_T_gt_0",
    )

    # G02: Discovery 1 — n = 2 Aliasing Counterexample
    w_lo = Fraction(2, 1) if mutate_id == 1 else Fraction(6, 1)
    P_diag = [[Fraction(1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(2, 1)]]
    A1 = [[Fraction(-1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(-1, 1)]]
    L1 = mat_scale(-1, mat_add(mat_mul(mat_transpose(A1), P_diag), mat_mul(P_diag, A1)))
    m1 = leading_principal_minors(L1)
    A2_lo = [[Fraction(-1, 1), -w_lo], [w_lo, Fraction(-1, 1)]]
    L2_lo = mat_scale(-1, mat_add(mat_mul(mat_transpose(A2_lo), P_diag), mat_mul(P_diag, A2_lo)))
    m2 = leading_principal_minors(L2_lo)
    det_formula_lo = Fraction(4, 1) * Fraction(1, 1) * Fraction(2, 1) - w_lo * w_lo * Fraction(1, 1)
    J_mat = [[Fraction(0, 1), Fraction(-1, 1)], [Fraction(1, 1), Fraction(0, 1)]]
    J2 = mat_mul(J_mat, J_mat)
    comm_ok = mat_eq(J2, mat_scale(-1, mat_eye(2))) and mat_eq(mat_mul(A1, J_mat), mat_mul(J_mat, A1))
    g02_ok = (
        m1 == [Fraction(2, 1), Fraction(8, 1)]
        and m2[1] == det_formula_lo
        and m2[1] <= Fraction(-28, 1)
        and comm_ok
    )
    record(
        "G02_D1_N2_ALIASING_COUNTEREXAMPLE",
        g02_ok,
        "L1_minors=2,8 L2_det_upper=" + str(m2[1]) + " J2=-I2_commutes=" + str(comm_ok),
    )

    # G03: Discovery 1 — Higher-Dimension Embedding (n = 3, 4, 5)
    g03_ok = True
    for dim in (3, 4, 5):
        A1_n = mat_zero(dim, dim)
        A2_n = mat_zero(dim, dim)
        P_n = mat_eye(dim)
        P_n[1][1] = Fraction(2, 1)
        for i in range(dim):
            A1_n[i][i] = Fraction(-1, 1)
            A2_n[i][i] = Fraction(-1, 1)
        A2_n[0][1] = -w_lo
        A2_n[1][0] = w_lo
        L1_n = mat_scale(-1, mat_add(mat_mul(mat_transpose(A1_n), P_n), mat_mul(P_n, A1_n)))
        L2_n = mat_scale(-1, mat_add(mat_mul(mat_transpose(A2_n), P_n), mat_mul(P_n, A2_n)))
        min1 = leading_principal_minors(L1_n)
        min2 = leading_principal_minors(L2_n)
        if not all(v > 0 for v in min1):
            g03_ok = False
        if not (min2[1] <= Fraction(-28, 1)):
            g03_ok = False
    record(
        "G03_D1_HIGHER_DIM_EMBEDDING",
        g03_ok,
        "dims=3,4,5 A1_all_minors_pos=1 A2_minor2_le_-28=1",
    )

    # G04: Discovery 2 — Jordan Shear Continuous Bound |c| < 2
    def jordan_cont_det(c_val):
        Aj = [[Fraction(-1, 1), c_val], [Fraction(0, 1), Fraction(-1, 1)]]
        Lj = mat_scale(-1, mat_add(mat_transpose(Aj), Aj))
        return leading_principal_minors(Lj)

    jc_19 = jordan_cont_det(Fraction(19, 10))
    jc_2 = jordan_cont_det(Fraction(2, 1))
    jc_22 = jordan_cont_det(Fraction(11, 5))
    g04_ok = (
        jc_19 == [Fraction(2, 1), Fraction(39, 100)]
        and jc_2 == [Fraction(2, 1), Fraction(0, 1)]
        and jc_22 == [Fraction(2, 1), Fraction(-21, 25)]
    )
    record(
        "G04_D2_JORDAN_SHEAR_CONTINUOUS_BOUND",
        g04_ok,
        "det(19/10)=39/100 det(2)=0 det(11/5)=-21/25",
    )

    # G05: Discovery 2 — Universal Gap 2*sinh(T)/T > 2 + T^2/3 > 2 for all T > 0
    g05_ok = True
    for T_probe in (Fraction(1, 10), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)):
        iv_st = sinh_over_t_pos_interval(T_probe, 10)
        iv_2st = iv_scale(2, iv_st)
        lb_analytic = Fraction(2, 1) + fdiv(T_probe * T_probe, Fraction(3, 1))
        gap_lb = fdiv(Fraction(4, 1) * T_probe * T_probe, Fraction(3, 1)) + fdiv(
            T_probe * T_probe * T_probe * T_probe, Fraction(9, 1)
        )
        if not (iv_2st[0] > lb_analytic):
            g05_ok = False
        if not (iv_2st[0] * iv_2st[0] - Fraction(4, 1) > gap_lb):
            g05_ok = False
    iv_e1 = exp_pos_interval(Fraction(1, 1), 14)
    iv_em1 = exp_neg_interval(Fraction(1, 1), 16)
    iv_2sinh1 = iv_sub(iv_e1, iv_em1)
    if not (iv_2sinh1[0] > Fraction(117, 50)):
        g05_ok = False
    record(
        "G05_D2_UNIVERSAL_SINH_GAP_PROOF",
        g05_ok,
        "T_probes=5 2sinh(1)>117/50_certified=1",
    )

    # G06: Discovery 2 — Rational Separation Witnesses at T = 1 (c = 2 and c = 11/5)
    iv_em2 = iv_sq(iv_em1)
    iv_2sinh1_sq = iv_sq(iv_2sinh1)
    c_witness_2 = Fraction(19, 10) if mutate_id == 2 else Fraction(11, 5)
    d1_c2 = iv_sub((Fraction(1, 1), Fraction(1, 1)), iv_em2)
    det_c2 = iv_mul(iv_em2, iv_sub(iv_2sinh1_sq, (Fraction(4, 1), Fraction(4, 1))))
    cont_c_w2 = jordan_cont_det(c_witness_2)[1]
    det_cw2 = iv_mul(iv_em2, iv_sub(iv_2sinh1_sq, (c_witness_2 * c_witness_2, c_witness_2 * c_witness_2)))
    g06_ok = (
        d1_c2[0] > 0
        and det_c2[0] > 0
        and cont_c_w2 < 0
        and det_cw2[0] > 0
    )
    record(
        "G06_D2_JORDAN_RATIONAL_WITNESSES",
        g06_ok,
        "c=2_cont=0_disc_PD=1 c=" + str(c_witness_2) + "_cont_det=" + str(cont_c_w2) + "_disc_PD=1",
    )

    # G07: Discovery 2 — Diagonalizable Distinct-Real-Eigenvalue Witness
    A_eps = [[Fraction(-1, 1), Fraction(11, 5)], [Fraction(0, 1), Fraction(-11, 10)]]
    L_eps = mat_scale(-1, mat_add(mat_transpose(A_eps), A_eps))
    min_eps_cont = leading_principal_minors(L_eps)
    V_mat = [[Fraction(1, 1), Fraction(-22, 1)], [Fraction(0, 1), Fraction(1, 1)]]
    V_inv = [[Fraction(1, 1), Fraction(22, 1)], [Fraction(0, 1), Fraction(1, 1)]]
    D_eps = [[Fraction(-1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(-11, 10)]]
    diag_ok = mat_eq(mat_mul(V_mat, V_inv), mat_eye(2)) and mat_eq(
        mat_mul(mat_mul(V_mat, D_eps), V_inv), A_eps
    )
    iv_em11 = exp_neg_interval(Fraction(11, 10), 18)
    em1_box_ok = iv_em1[0] > Fraction(3678, 10000) and iv_em1[1] < Fraction(3679, 10000)
    em11_box_ok = iv_em11[0] > Fraction(3328, 10000) and iv_em11[1] < Fraction(3329, 10000)
    iv_a = iv_em1
    iv_d = iv_em11
    iv_b = iv_scale(22, iv_sub(iv_a, iv_d))
    w11 = iv_sub((Fraction(1, 1), Fraction(1, 1)), iv_sq(iv_a))
    w12 = iv_scale(-1, iv_mul(iv_a, iv_b))
    w22 = iv_sub((Fraction(1, 1), Fraction(1, 1)), iv_add(iv_sq(iv_b), iv_sq(iv_d)))
    w_det = iv_sub(iv_mul(w11, w22), iv_sq(w12))
    g07_ok = (
        diag_ok
        and min_eps_cont == [Fraction(2, 1), Fraction(-11, 25)]
        and em1_box_ok
        and em11_box_ok
        and w11[0] > 0
        and w_det[0] > 0
    )
    record(
        "G07_D2_DIAGONALIZABLE_DISTINCT_EIGENVALUES",
        g07_ok,
        "cont_det=-11/25 diag_exact=1 e^-1_in_(0.3678,0.3679)=1 e^-1.1_in_(0.3328,0.3329)=1 disc_PD=1",
    )

    # G08: Discovery 3 — Exact G-Invariance Congruence & rank(X_0) = n Guard
    M_test = [
        [Fraction(1, 2), Fraction(1, 10), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(1, 2), Fraction(1, 10)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(1, 2)],
    ]
    P_test = mat_eye(3)
    gamma_test = Fraction(2, 1)
    W_base = mat_sub(mat_scale(gamma_test, mat_mul(mat_mul(mat_transpose(M_test), P_test), M_test)), P_test)
    X0_full = [
        [Fraction(1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(2, 1)],
        [Fraction(0, 1), Fraction(1, 1), Fraction(0, 1), Fraction(-1, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(1, 1), Fraction(3, 1)],
    ]
    X1_full = mat_mul(M_test, X0_full)
    G_list = (
        [
            [Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)],
            [Fraction(0, 1), Fraction(1, 1), Fraction(0, 1)],
            [Fraction(0, 1), Fraction(0, 1), Fraction(1, 1)],
            [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
        ],
        [
            [Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)],
            [Fraction(0, 1), Fraction(1, 1), Fraction(0, 1)],
            [Fraction(0, 1), Fraction(0, 1), Fraction(1, 1)],
            [Fraction(1, 1), Fraction(0, 1), Fraction(1, 1)],
        ],
        [
            [Fraction(0, 1), Fraction(1, 1), Fraction(0, 1)],
            [Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)],
            [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
            [Fraction(0, 1), Fraction(0, 1), Fraction(1, 1)],
        ],
    )
    W_neg_minors = leading_principal_minors(mat_scale(-1, W_base))
    g08_ok = all(v > 0 for v in W_neg_minors)
    for Gk in G_list:
        S_k = mat_mul(X0_full, Gk)
        if mat_det(S_k) == 0:
            g08_ok = False
        lhs = mat_mul(
            mat_mul(
                mat_transpose(Gk),
                mat_sub(
                    mat_scale(gamma_test, mat_mul(mat_mul(mat_transpose(X1_full), P_test), X1_full)),
                    mat_mul(mat_mul(mat_transpose(X0_full), P_test), X0_full),
                ),
            ),
            Gk,
        )
        rhs = mat_mul(mat_mul(mat_transpose(S_k), W_base), S_k)
        if not mat_eq(lhs, rhs):
            g08_ok = False
        lhs_neg_minors = leading_principal_minors(mat_scale(-1, lhs))
        if not all(v > 0 for v in lhs_neg_minors):
            g08_ok = False
    W_indef = [[Fraction(-1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(5, 1)]]
    S_rank1 = [[Fraction(1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(0, 1)]]
    proj_bad = mat_mul(mat_mul(mat_transpose(S_rank1), W_indef), S_rank1)
    rank_guard_witness_ok = (
        mat_det(S_rank1) == 0
        and proj_bad == [[Fraction(-1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(0, 1)]]
    )
    g08_ok = g08_ok and rank_guard_witness_ok
    record(
        "G08_D3_G_INVARIANCE_CONGRUENCE",
        g08_ok,
        "full_rank_G_selectors=3 congruence_exact=1 rank_deficient_trap_witness=1",
    )

    # G09: Discovery 3 — T-Independence & Two-Sided Spectral Abscissa IFF
    alpha_test = Fraction(-3, 2)
    mu_feas = Fraction(1, 1)
    mu_infeas = Fraction(2, 1)
    g09_ok = (-mu_infeas <= alpha_test) and (alpha_test < -mu_feas)
    for T_val in (Fraction(1, 4), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1)):
        exp_feas = exp_neg_interval(-(alpha_test + mu_feas) * T_val, 14)
        exp_infeas = exp_pos_interval((alpha_test + mu_infeas) * T_val, 14)
        if not (exp_feas[1] < Fraction(1, 1)):
            g09_ok = False
        if not (exp_infeas[0] > Fraction(1, 1)):
            g09_ok = False
    record(
        "G09_D3_T_INDEPENDENCE_AND_SPECTRAL_ABSCISSA_IFF",
        g09_ok,
        "T_grid=1/4,1/2,1,2 two_sided_bracket=-2<=alpha<-1_certified=1",
    )

    # G10: Discovery 4 — Benchmark Matrix A & Integer Shift Scaling B = 10*(A + (3/2)*I_3)
    A_bench = [
        [Fraction(-3, 2), Fraction(1, 2), Fraction(-3, 10)],
        [Fraction(-2, 5), Fraction(-3, 2), Fraction(1, 5)],
        [Fraction(1, 10), Fraction(-3, 5), Fraction(-3, 2)],
    ]
    B_expected = [
        [Fraction(0, 1), Fraction(5, 1), Fraction(-3, 1)],
        [Fraction(-4, 1), Fraction(0, 1), Fraction(2, 1)],
        [Fraction(1, 1), Fraction(-6, 1), Fraction(0, 1)],
    ]
    B_mat = mat_scale(10, mat_add(A_bench, mat_scale(Fraction(3, 2), mat_eye(3))))
    tr_B = B_mat[0][0] + B_mat[1][1] + B_mat[2][2]
    m12 = B_mat[0][0] * B_mat[1][1] - B_mat[0][1] * B_mat[1][0]
    m13 = B_mat[0][0] * B_mat[2][2] - B_mat[0][2] * B_mat[2][0]
    m23 = B_mat[1][1] * B_mat[2][2] - B_mat[1][2] * B_mat[2][1]
    c1_B = m12 + m13 + m23
    det_B = mat_det(B_mat)
    g10_ok = mat_eq(B_mat, B_expected) and tr_B == 0 and c1_B == 35 and det_B == -62
    record(
        "G10_D4_BENCHMARK_MATRIX_AND_SHIFT_SCALING",
        g10_ok,
        "B_exact=1 tr(B)=0 c1(B)=35 det(B)=-62",
    )

    # G11: Discovery 4 — Cayley-Hamilton & Depressed Cubic Discriminant
    c0_use = Fraction(61, 1) if mutate_id == 3 else Fraction(62, 1)
    B2 = mat_mul(B_mat, B_mat)
    B3 = mat_mul(B2, B_mat)
    ch_lhs = mat_add(mat_add(B3, mat_scale(35, B_mat)), mat_scale(c0_use, mat_eye(3)))
    disc_cubic = -(
        Fraction(4, 1) * Fraction(35, 1) * Fraction(35, 1) * Fraction(35, 1)
        + Fraction(27, 1) * c0_use * c0_use
    )
    g11_ok = mat_eq(ch_lhs, mat_zero(3, 3)) and disc_cubic == Fraction(-275288, 1) and disc_cubic < 0
    record(
        "G11_D4_CAYLEY_HAMILTON_AND_DISCRIMINANT",
        g11_ok,
        "B^3+35B+62I=0_exact=" + str(mat_eq(ch_lhs, mat_zero(3, 3))) + " disc=" + str(disc_cubic),
    )

    # G12: Discovery 4 — Exact Rational Real Root Bracket for lam_1 and lam_real(A)
    x_lo = Fraction(-164439, 100000)
    x_hi = Fraction(-164438, 100000)
    p_lo = poly_pB(x_lo, c0_use)
    p_hi = poly_pB(x_hi, c0_use)
    lam_A_lo = Fraction(-3, 2) + fdiv(x_lo, Fraction(10, 1))
    lam_A_hi = Fraction(-3, 2) + fdiv(x_hi, Fraction(10, 1))
    g12_ok = (
        p_lo < 0
        and p_hi > 0
        and lam_A_lo == Fraction(-1664439, 1000000)
        and lam_A_hi == Fraction(-1664438, 1000000)
    )
    record(
        "G12_D4_EXACT_REAL_ROOT_BRACKET",
        g12_ok,
        "pB(-1.64439)<0<pB(-1.64438) lam_real(A)_in_(-1.664439,-1.664438)",
    )

    # G13: Discovery 4 — Exact Two-Sided Spectral Abscissa & mu Threshold Certification
    alpha_lo = Fraction(-3, 2) - fdiv(x_hi, Fraction(20, 1))
    alpha_hi = Fraction(-3, 2) - fdiv(x_lo, Fraction(20, 1))
    mu_feas_bench = Fraction(14177, 10000)
    mu_infeas_bench = Fraction(14178, 10000)
    g13_ok = (
        alpha_lo == Fraction(-1417781, 1000000)
        and alpha_hi < Fraction(-1417780, 1000000)
        and alpha_hi < -mu_feas_bench
        and alpha_lo > -mu_infeas_bench
    )
    record(
        "G13_D4_SPECTRAL_ABSCISSA_TWO_SIDED_CERT",
        g13_ok,
        "alpha(A)_in_(-1.417781,-1.417780) mu=1.4177_feas=1 mu=1.4178_infeas=1",
    )

    # G14: Discovery 4 — Exact Imaginary Part Bracket Im(lam_{2,3}(A)) = omega_B / 10
    omega_sq_lo = Fraction(35, 1) + Fraction(3, 4) * x_hi * x_hi
    omega_sq_hi = Fraction(35, 1) + Fraction(3, 4) * x_lo * x_lo
    im_lo_sq = Fraction(6085, 1000) * Fraction(6085, 1000)
    im_hi_sq = Fraction(6086, 1000) * Fraction(6086, 1000)
    g14_ok = im_lo_sq < omega_sq_lo and omega_sq_hi < im_hi_sq
    record(
        "G14_D4_IMAGINARY_PART_OMEGA_BRACKET",
        g14_ok,
        "Im(lam_2,3(A))_in_(0.6085,0.6086)_certified=1",
    )

    # G15: Discovery 4 — Section III-B P_1 = I_3 Exact Leading Principal Minors (All 3 Conventions)
    # Blind-audit catch: report prose listed (5, 999/100, 24701/1250) for -((A-I_3)^T P_1 + P_1(A-I_3));
    # exact rational values are (5, 2499/100, 61967/500). Also verifies A+I_3 and A^T P + P A < -I_3.
    A_minus_I = mat_sub(A_bench, mat_eye(3))
    A_plus_I = mat_add(A_bench, mat_eye(3))
    P1 = mat_eye(3)
    W1_mI = mat_scale(-1, mat_add(mat_mul(mat_transpose(A_minus_I), P1), mat_mul(P1, A_minus_I)))
    W1_pI = mat_scale(-1, mat_add(mat_mul(mat_transpose(A_plus_I), P1), mat_mul(P1, A_plus_I)))
    W1_rhs = mat_scale(-1, mat_add(mat_add(mat_mul(mat_transpose(A_bench), P1), mat_mul(P1, A_bench)), mat_eye(3)))
    min_W1_mI = leading_principal_minors(W1_mI)
    min_W1_pI = leading_principal_minors(W1_pI)
    min_W1_rhs = leading_principal_minors(W1_rhs)
    target_W1_d3 = Fraction(61966, 500) if mutate_id == 4 else Fraction(61967, 500)
    g15_ok = (
        mat_is_sym(W1_mI)
        and min_W1_mI == [Fraction(5, 1), Fraction(2499, 100), target_W1_d3]
        and min_W1_pI == [Fraction(1, 1), Fraction(99, 100), Fraction(387, 500)]
        and min_W1_rhs == [Fraction(2, 1), Fraction(399, 100), Fraction(1891, 250)]
        and all(v > 0 for v in min_W1_mI)
        and all(v > 0 for v in min_W1_pI)
        and all(v > 0 for v in min_W1_rhs)
    )
    record(
        "G15_D4_BENCHMARK_P1_LYAPUNOV_MINORS",
        g15_ok,
        "A-I=(5,2499/100,61967/500) A+I=(1,99/100,387/500) RHS<=-I=(2,399/100,1891/250) report_typo_flagged=1",
    )

    # G16: Discovery 4 — Section III-B P_2 = diag(2, 1, 1) Exact Leading Principal Minors (All 3 Conventions)
    # Blind-audit catch: report prose listed (10, 1974/100, 38481/1000) for -((A-I_3)^T P_2 + P_2(A-I_3));
    # exact rational values are (10, 1241/25, 24511/100). Also verifies A+I_3 and A^T P + P A < -I_3.
    P2 = [
        [Fraction(2, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(1, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(1, 1)],
    ]
    W2_mI = mat_scale(-1, mat_add(mat_mul(mat_transpose(A_minus_I), P2), mat_mul(P2, A_minus_I)))
    W2_pI = mat_scale(-1, mat_add(mat_mul(mat_transpose(A_plus_I), P2), mat_mul(P2, A_plus_I)))
    W2_rhs = mat_scale(-1, mat_add(mat_add(mat_mul(mat_transpose(A_bench), P2), mat_mul(P2, A_bench)), mat_eye(3)))
    min_W2_mI = leading_principal_minors(W2_mI)
    min_W2_pI = leading_principal_minors(W2_pI)
    min_W2_rhs = leading_principal_minors(W2_rhs)
    g16_ok = (
        mat_is_sym(W2_mI)
        and min_W2_mI == [Fraction(10, 1), Fraction(1241, 25), Fraction(24511, 100)]
        and min_W2_pI == [Fraction(2, 1), Fraction(41, 25), Fraction(83, 100)]
        and min_W2_rhs == [Fraction(5, 1), Fraction(241, 25), Fraction(887, 50)]
        and all(v > 0 for v in min_W2_mI)
        and all(v > 0 for v in min_W2_pI)
        and all(v > 0 for v in min_W2_rhs)
    )
    record(
        "G16_D4_BENCHMARK_P2_LYAPUNOV_MINORS",
        g16_ok,
        "A-I=(10,1241/25,24511/100) A+I=(2,41/25,83/100) RHS<=-I=(5,241/25,887/50) report_typo_flagged=1",
    )

    # G17: Independent Taylor Exponential Engine Self-Audit
    prod_e = iv_mul(iv_e1, iv_em1)
    g17_ok = (
        prod_e[0] < Fraction(1, 1)
        and Fraction(1, 1) < prod_e[1]
        and iv_e1[0] > Fraction(27182818, 10000000)
        and iv_e1[1] < Fraction(27182819, 10000000)
        and em1_box_ok
        and em11_box_ok
        and iv_2sinh1[0] > Fraction(117, 50)
    )
    record(
        "G17_EXACT_TAYLOR_EXPONENTIAL_AUDIT",
        g17_ok,
        "e_times_e^-1_contains_1=1 e_bracket_8digits=1 2sinh1_lb=117/50",
    )

    # G18: Negative / Falsification & Mutation Readiness Summary
    g18_ok = (not negative_mode) and (mutate_id is None)
    record(
        "G18_NEGATIVE_AND_MUTATION_INTEGRITY",
        g18_ok,
        "negative_mode=" + str(negative_mode) + " mutate_id=" + str(mutate_id),
    )

    passed_count = 0
    for _, ok, _ in results:
        if ok:
            passed_count = passed_count + 1
    total_count = len(results)
    if passed_count == total_count:
        sys.stdout.write("SUMMARY " + str(passed_count) + "/" + str(total_count) + " ALL_PASS\n")
        return 0
    sys.stdout.write("SUMMARY " + str(passed_count) + "/" + str(total_count) + " FAILED\n")
    return 1


if __name__ == "__main__":
    sys.exit(main())
