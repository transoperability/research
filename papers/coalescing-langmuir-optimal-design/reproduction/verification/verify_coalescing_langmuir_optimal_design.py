#!/usr/bin/env python3
"""verify_coalescing_langmuir_optimal_design.py

pure Python 3.9+ exact verifier for:
- Exact Coalescence Inverse Jacobian, Weight-Invariant Residue Prefactor,
  and Partial-Cluster Dual Functional (Theorems 1-4)
- Global E/A-Optimal Design Over Nonsingular Probability Measures,
  Chebyshev-Clamped Weights, and Pearson Chi-Square Rounding (Theorems 5-7)

Rules: 0 float, 0 assert, 0 ast.Div ('/'), 0 eval/exec, sys.exit(1) on failure.
"""

import ast
import sys
from fractions import Fraction


def f_div(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    if fb.numerator == 0:
        sys.stdout.write("FAIL: division by zero\n")
        sys.exit(1)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def inv_exact(mat):
    n = len(mat)
    A = [
        [mat[r][c] for c in range(n)]
        + [Fraction(1, 1) if r == c else Fraction(0, 1) for c in range(n)]
        for r in range(n)
    ]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv == -1:
            fail("Singular matrix in inv_exact")
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        for c in range(2 * n):
            A[col][c] = f_div(A[col][c], pv)
        for r in range(n):
            if r != col and A[r][col] != 0:
                fac = A[r][col]
                for c in range(2 * n):
                    A[r][c] = A[r][c] - fac * A[col][c]
    return [[A[r][n + c] for c in range(n)] for r in range(n)]


def det_exact(mat):
    n = len(mat)
    A = [[mat[r][c] for c in range(n)] for r in range(n)]
    sgn = Fraction(1, 1)
    det = Fraction(1, 1)
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0, 1)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sgn = -sgn
        pv = A[col][col]
        det = det * pv
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = f_div(A[r][col], pv)
                for c in range(col, n):
                    A[r][c] = A[r][c] - fac * A[col][c]
    return sgn * det


def mat_mul(A, B):
    r_n = len(A)
    c_n = len(B[0])
    k_n = len(B)
    return [
        [sum((A[i][k] * B[k][j] for k in range(k_n)), Fraction(0, 1)) for j in range(c_n)]
        for i in range(r_n)
    ]


def mat_vec(A, v):
    return [sum((row[j] * v[j] for j in range(len(v))), Fraction(0, 1)) for row in A]


def omega_prime(zs, k):
    res = Fraction(1, 1)
    for r in range(len(zs)):
        if r != k:
            res = res * (zs[k] - zs[r])
    return res


def residue_b(zs, k):
    op = omega_prime(zs, k)
    s = Fraction(0, 1)
    for r in range(len(zs)):
        if r != k:
            s = s + f_div(Fraction(1, 1), zs[k] - zs[r])
    return f_div(Fraction(-2, 1) * s, op * op)


def build_C0(zs, ps):
    h = len(zs)
    m = 2 * h - 1
    rows = []
    for ell in range(1, m + 1):
        row = []
        for j in range(h):
            row.append(Fraction(ell, 1) * ps[j] * (zs[j] ** (ell - 1)))
        for j in range(h - 1):
            row.append((zs[j] ** ell) - (zs[h - 1] ** ell))
        rows.append(row)
    return rows


def build_F(ts, x0):
    m = len(ts)
    rows = []
    for t in ts:
        u = f_div(t, Fraction(1, 1) + t * x0)
        w = u * (Fraction(1, 1) - x0 * u)
        row = []
        for ell in range(1, m + 1):
            sgn = Fraction(1, 1) if (ell % 2 == 1) else Fraction(-1, 1)
            row.append(sgn * w * (u ** (ell - 1)))
        rows.append(row)
    return rows


def build_J(xs, ps, ts):
    h = len(xs)
    rows = []
    for t in ts:
        row = []
        for i in range(h):
            row.append(f_div(ps[i] * t, (Fraction(1, 1) + t * xs[i]) ** 2))
        uh = f_div(t * xs[h - 1], Fraction(1, 1) + t * xs[h - 1])
        for i in range(h - 1):
            ui = f_div(t * xs[i], Fraction(1, 1) + t * xs[i])
            row.append(ui - uh)
        rows.append(row)
    return rows


def q_tilde_vec(vs):
    m = len(vs)
    out = []
    for a in range(m):
        den = vs[a] * (Fraction(1, 1) - vs[a])
        for b in range(m):
            if b != a:
                den = den * (vs[a] - vs[b])
        out.append(f_div(Fraction(1, 1), den))
    return out


def qd_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qd_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qd_mul(x, y, d_val):
    return (
        x[0] * y[0] + Fraction(d_val, 1) * x[1] * y[1],
        x[0] * y[1] + x[1] * y[0],
    )


def qd_inv(x, d_val):
    den = x[0] * x[0] - Fraction(d_val, 1) * x[1] * x[1]
    return (f_div(x[0], den), f_div(-x[1], den))


def qd_gt_zero(x, d_val):
    a, b = x
    if a >= 0 and b >= 0:
        return a > 0 or b > 0
    if a <= 0 and b <= 0:
        return False
    if a > 0 and b < 0:
        return a * a > Fraction(d_val, 1) * b * b
    return Fraction(d_val, 1) * b * b > a * a


def phi2_sq(s):
    one_m_s = Fraction(1, 1) - s
    return f_div(Fraction(128, 1), s * s) * (
        f_div(Fraction(1, 1), one_m_s * one_m_s) + Fraction(2, 1)
    )


def build_F_ext_r2_h3(ts, x0, y1):
    rows = []
    for t in ts:
        u = f_div(t, Fraction(1, 1) + t * x0)
        w = u * (Fraction(1, 1) - x0 * u)
        b1 = w
        b2 = -w * u
        b3 = w * u * u
        fp_y = f_div(t, (Fraction(1, 1) + t * y1) ** 2)
        df_y = f_div(t * y1, Fraction(1, 1) + t * y1) - f_div(
            t * x0, Fraction(1, 1) + t * x0
        )
        rows.append([b1, b2, b3, fp_y, df_y])
    return rows


def q_ext_formula_r2_h3(ts, x0, y1):
    us = [f_div(t, Fraction(1, 1) + t * x0) for t in ts]
    diff = y1 - x0
    diff2 = diff * diff
    out = []
    for a in range(len(ts)):
        u = us[a]
        w = u * (Fraction(1, 1) - x0 * u)
        g_val = (Fraction(1, 1) + diff * u) ** 2
        pdiff = Fraction(1, 1)
        for b in range(len(ts)):
            if b != a:
                pdiff = pdiff * (u - us[b])
        out.append(f_div(g_val, diff2 * w * pdiff))
    return out


def build_H_m(vs, mus, m):
    H = [[Fraction(0, 1) for _ in range(m)] for _ in range(m)]
    for v, mu in zip(vs, mus):
        w0 = v * (Fraction(1, 1) - v)
        hv = [w0 * (v ** k) for k in range(m)]
        for r in range(m):
            for c in range(m):
                H[r][c] = H[r][c] + mu * hv[r] * hv[c]
    return H


def build_Fisher_h2(xs, ps, ts, mus):
    M = [[Fraction(0, 1) for _ in range(3)] for _ in range(3)]
    for t, mu in zip(ts, mus):
        g0 = f_div(ps[0] * t, (Fraction(1, 1) + t * xs[0]) ** 2)
        g1 = f_div(ps[1] * t, (Fraction(1, 1) + t * xs[1]) ** 2)
        g2 = f_div(t * xs[0], Fraction(1, 1) + t * xs[0]) - f_div(
            t * xs[1], Fraction(1, 1) + t * xs[1]
        )
        g = [g0, g1, g2]
        for r in range(3):
            for c in range(3):
                M[r][c] = M[r][c] + mu * g[r] * g[c]
    return M


def run_all():
    passed = 0
    total = 15

    # Gate 1: Theorem 1 exact C0^(-1) e_m residue formula (h = 2, 3, 4)
    cases1 = [
        ([Fraction(-1, 1), Fraction(1, 1)], [Fraction(1, 3), Fraction(2, 3)]),
        (
            [Fraction(-1, 1), Fraction(0, 1), Fraction(1, 1)],
            [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)],
        ),
        (
            [Fraction(-2, 1), Fraction(0, 1), Fraction(3, 1)],
            [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)],
        ),
        (
            [Fraction(-2, 1), Fraction(-1, 1), Fraction(1, 1), Fraction(2, 1)],
            [Fraction(1, 10), Fraction(1, 5), Fraction(3, 10), Fraction(2, 5)],
        ),
    ]
    for zs, ps in cases1:
        h = len(zs)
        m = 2 * h - 1
        C0 = build_C0(zs, ps)
        C0_inv = inv_exact(C0)
        y = [C0_inv[r][m - 1] for r in range(m)]
        bs_all = [residue_b(zs, k) for k in range(h)]
        if sum(bs_all, Fraction(0, 1)) != 0:
            fail("Gate 1 residue sum != 0")
        for k in range(h):
            op = omega_prime(zs, k)
            exp_a = f_div(Fraction(1, 1), ps[k] * op * op)
            if y[k] != exp_a:
                fail("Gate 1 a_k mismatch")
        for k in range(h - 1):
            if y[h + k] != bs_all[k]:
                fail("Gate 1 b_k mismatch")
        e_m = [Fraction(1, 1) if r == m - 1 else Fraction(0, 1) for r in range(m)]
        if mat_vec(C0, y) != e_m:
            fail("Gate 1 C0 y = e_m direct check failed")
    passed += 1

    # Gate 2: Theorem 1 exact F^(-1) last row (h = 2, 3) & rank-1 convergence of d^3 J(d)^(-1)
    x0 = Fraction(1, 2)
    for ts_g in (
        [Fraction(1, 2), Fraction(2, 1), Fraction(6, 1)],
        [Fraction(1, 4), Fraction(1, 2), Fraction(2, 1), Fraction(4, 1), Fraction(8, 1)],
    ):
        m = len(ts_g)
        F_inv = inv_exact(build_F(ts_g, x0))
        vs = [f_div(t * x0, Fraction(1, 1) + t * x0) for t in ts_g]
        qt = q_tilde_vec(vs)
        scale = x0 ** m
        for a in range(m):
            if F_inv[m - 1][a] != scale * qt[a]:
                fail("Gate 2 F^(-1) last row mismatch")
    ts2 = [Fraction(1, 2), Fraction(2, 1), Fraction(6, 1)]
    d_small = Fraction(1, 100)
    xs2 = [x0 - d_small, x0 + d_small]
    ps2 = [Fraction(1, 3), Fraction(2, 3)]
    J2_inv = inv_exact(build_J(xs2, ps2, ts2))
    d3 = d_small ** 3
    vs2 = [f_div(t * x0, Fraction(1, 1) + t * x0) for t in ts2]
    q2_exact = [(x0 ** 3) * val for val in q_tilde_vec(vs2)]
    b0_h2 = Fraction(1, 4)
    for a in range(3):
        lim_wt = b0_h2 * q2_exact[a]
        if abs(d3 * J2_inv[2][a] - lim_wt) >= f_div(abs(lim_wt), Fraction(10, 1)):
            fail("Gate 2 rank-1 weight row convergence failed")
        if abs(d3 * J2_inv[0][a]) >= f_div(abs(lim_wt), Fraction(10, 1)):
            fail("Gate 2 location row O(d) decay failed")
    passed += 1

    # Gate 3: Theorem 2 exact Q(sqrt(2)) L_4 equality at h = 2 & L_6 lower bound at h = 3
    s_cheb = (Fraction(2, 1), Fraction(-1, 1))
    one_m_s = (Fraction(-1, 1), Fraction(1, 1))
    q1_c = qd_mul((Fraction(8, 1), Fraction(0, 1)), qd_inv(qd_mul(s_cheb, one_m_s, 2), 2), 2)
    q2_c = qd_mul((Fraction(16, 1), Fraction(0, 1)), qd_inv(s_cheb, 2), 2)
    L4_val = qd_add(qd_add(q1_c, q1_c), q2_c)
    if L4_val != (Fraction(48, 1), Fraction(32, 1)):
        fail("Gate 3 exact L_4 in Q(sqrt(2)) mismatch")
    for vs3 in (
        [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)],
        [Fraction(1, 10), Fraction(3, 10), Fraction(1, 2), Fraction(7, 10), Fraction(9, 10)],
    ):
        l1 = sum((abs(val) for val in q_tilde_vec(vs3)), Fraction(0, 1))
        if l1 <= Fraction(832, 1) or (l1 - Fraction(832, 1)) ** 2 <= Fraction(691200, 1):
            fail("Gate 3 h=3 L_6 Chebyshev lower bound violated")
    passed += 1

    # Gate 4: Theorem 3 exact h = 2 E-optimal cubic & D-optimal comparison
    def f_cubic(s):
        return (
            Fraction(2, 1) * (s ** 3)
            - Fraction(6, 1) * (s ** 2)
            + Fraction(8, 1) * s
            - Fraction(3, 1)
        )

    if not (f_cubic(Fraction(57, 100)) < 0 < f_cubic(Fraction(58, 100))):
        fail("Gate 4 cubic bracket failed")
    if phi2_sq(Fraction(3, 7)) != Fraction(3528, 1):
        fail("Gate 4 D-optimal exact integer 3528 mismatch")
    if not (phi2_sq(Fraction(29, 50)) < Fraction(2919, 1)):
        fail("Gate 4 E-optimal witness improvement failed")
    passed += 1

    # Gate 5: Theorem 4 exact partial-cluster r = 2, h = 3 dual functional q_ext
    ts5 = [Fraction(1, 4), Fraction(1, 2), Fraction(2, 1), Fraction(4, 1), Fraction(8, 1)]
    for y1 in (Fraction(9, 10), Fraction(1, 5)):
        Fext_inv = inv_exact(build_F_ext_r2_h3(ts5, x0, y1))
        q_exp = q_ext_formula_r2_h3(ts5, x0, y1)
        for a in range(5):
            if Fext_inv[2][a] != q_exp[a]:
                fail("Gate 5 partial-cluster q_ext mismatch")
    passed += 1

    # Gate 6: InvalidCase p-invariance & quadratic proximity blow-up
    zs3 = [Fraction(-1, 1), Fraction(0, 1), Fraction(1, 1)]
    C0_A = inv_exact(build_C0(zs3, [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]))
    C0_B = inv_exact(build_C0(zs3, [Fraction(7, 10), Fraction(1, 5), Fraction(1, 10)]))
    if (
        C0_A[3][4] != C0_B[3][4]
        or C0_A[4][4] != C0_B[4][4]
        or C0_A[3][4] != Fraction(3, 4)
        or C0_A[4][4] != Fraction(0, 1)
    ):
        fail("Gate 6 p-invariance or h=3 b_1=3/4 check failed")
    q_far = q_ext_formula_r2_h3(ts5, x0, x0 + Fraction(1, 10))
    q_near = q_ext_formula_r2_h3(ts5, x0, x0 + Fraction(1, 20))
    n2_far = sum((v * v for v in q_far), Fraction(0, 1))
    n2_near = sum((v * v for v in q_near), Fraction(0, 1))
    if f_div(n2_near, n2_far) <= Fraction(12, 1):
        fail("Gate 6 quadratic proximity blow-up check failed")
    passed += 1

    # Gate 7: Theorem 5 over-saturated K = 4 non-uniform Fisher rank-1 convergence at h = 2
    ts4 = [Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(6, 1)]
    mus4 = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 5), Fraction(3, 10)]
    vs4 = [f_div(t * x0, Fraction(1, 1) + t * x0) for t in ts4]
    H3_inv = inv_exact(build_H_m(vs4, mus4, 3))
    c_opt_val = H3_inv[2][2]
    d_val = Fraction(1, 100)
    xs_f = [x0 - d_val, x0 + d_val]
    M_inv = inv_exact(build_Fisher_h2(xs_f, ps2, ts4, mus4))
    tr_scaled = (d_val ** 6) * (M_inv[0][0] + M_inv[1][1] + M_inv[2][2])
    lim_val = (x0 ** 6) * Fraction(1, 16) * c_opt_val
    if abs(tr_scaled - lim_val) >= f_div(lim_val, Fraction(10, 1)):
        fail("Gate 7 over-saturated Fisher convergence failed")
    passed += 1

    # Gate 8: Theorem 6 exact Q(sqrt(2)) h = 2 optimal weights & D-optimal gap
    mu1 = (Fraction(0, 1), Fraction(1, 4))
    mu2 = (Fraction(1, 1), Fraction(-1, 2))
    mu3 = (Fraction(0, 1), Fraction(1, 4))
    if qd_add(qd_add(mu1, mu2), mu3) != (Fraction(1, 1), Fraction(0, 1)):
        fail("Gate 8 h=2 weights sum != 1")
    if not qd_gt_zero(qd_sub(mu1, mu2), 2):
        fail("Gate 8 h=2 U-shape failed")
    q1 = (Fraction(16, 1), Fraction(12, 1))
    q2 = (Fraction(16, 1), Fraction(8, 1))
    V_opt = qd_add(
        qd_add(
            qd_mul(qd_mul(q1, q1, 2), qd_inv(mu1, 2), 2),
            qd_mul(qd_mul(q2, q2, 2), qd_inv(mu2, 2), 2),
        ),
        qd_mul(qd_mul(q1, q1, 2), qd_inv(mu3, 2), 2),
    )
    L4_sq = (Fraction(4352, 1), Fraction(3072, 1))
    if V_opt != L4_sq:
        fail("Gate 8 h=2 exact V_opt != L_4^2")
    d_opt_bound = (f_div(Fraction(822 * 10584, 1), Fraction(1000, 1)), Fraction(0, 1))
    if not qd_gt_zero(qd_sub(d_opt_bound, L4_sq), 2):
        fail("Gate 8 D-optimal 17.8% gap check failed")
    passed += 1

    # Gate 9: Theorem 6 exact Q(sqrt(3)) h = 3 optimal weights & L_6^2
    w1 = (Fraction(1, 12), Fraction(1, 12))
    w2 = (Fraction(-1, 4), Fraction(1, 4))
    w3 = (Fraction(4, 3), Fraction(-2, 3))
    w_sum = qd_add(qd_add(qd_add(w1, w1), qd_add(w2, w2)), w3)
    if w_sum != (Fraction(1, 1), Fraction(0, 1)):
        fail("Gate 9 h=3 weights sum != 1")
    if not (
        qd_gt_zero(qd_sub(w1, w2), 3)
        and qd_gt_zero(qd_sub(w2, w3), 3)
        and qd_gt_zero(w3, 3)
    ):
        fail("Gate 9 h=3 strict U-shape failed")
    L6 = (Fraction(832, 1), Fraction(480, 1))
    L6_sq = qd_mul(L6, L6, 3)
    if L6_sq != (Fraction(1383424, 1), Fraction(798720, 1)):
        fail("Gate 9 L_6^2 exact Q(sqrt(3)) mismatch")
    passed += 1

    # Gate 10: Theorem 6 global lower bound against over-saturated K = 6 (h = 2) and K = 7 (h = 3) designs
    vs6 = [Fraction(k, 7) for k in range(1, 7)]
    mus6 = [Fraction(1, 6) for _ in range(6)]
    val_h2_k6 = inv_exact(build_H_m(vs6, mus6, 3))[2][2]
    if not qd_gt_zero(qd_sub((val_h2_k6, Fraction(0, 1)), L4_sq), 2):
        fail("Gate 10 h=2 K=6 global lower bound violated")
    vs7 = [Fraction(k, 8) for k in range(1, 8)]
    mus7 = [Fraction(1, 7) for _ in range(7)]
    val_h3_k7 = inv_exact(build_H_m(vs7, mus7, 5))[4][4]
    if not qd_gt_zero(qd_sub((val_h3_k7, Fraction(0, 1)), L6_sq), 3):
        fail("Gate 10 h=3 K=7 global lower bound violated")
    passed += 1

    # Gate 11: Theorem 7 exact Pearson chi-square rounding identity in Q(sqrt(2))
    u_wt = (Fraction(1, 3), Fraction(0, 1))
    chi2_unif = qd_add(
        qd_add(
            qd_mul(qd_mul(qd_sub(mu1, u_wt), qd_sub(mu1, u_wt), 2), qd_inv(u_wt, 2), 2),
            qd_mul(qd_mul(qd_sub(mu2, u_wt), qd_sub(mu2, u_wt), 2), qd_inv(u_wt, 2), 2),
        ),
        qd_mul(qd_mul(qd_sub(mu3, u_wt), qd_sub(mu3, u_wt), 2), qd_inv(u_wt, 2), 2),
    )
    if chi2_unif != (Fraction(17, 4), Fraction(-3, 1)):
        fail("Gate 11 uniform chi2 exact Q(sqrt(2)) mismatch")
    w17_1 = (Fraction(6, 17), Fraction(0, 1))
    w17_2 = (Fraction(5, 17), Fraction(0, 1))
    chi2_17 = qd_add(
        qd_add(
            qd_mul(qd_mul(qd_sub(mu1, w17_1), qd_sub(mu1, w17_1), 2), qd_inv(w17_1, 2), 2),
            qd_mul(qd_mul(qd_sub(mu2, w17_2), qd_sub(mu2, w17_2), 2), qd_inv(w17_2, 2), 2),
        ),
        qd_mul(qd_mul(qd_sub(mu3, w17_1), qd_sub(mu3, w17_1), 2), qd_inv(w17_1, 2), 2),
    )
    if chi2_17 != (Fraction(577, 120), Fraction(-17, 5)):
        fail("Gate 11 17-sample chi2 exact Q(sqrt(2)) mismatch")
    eps = (Fraction(1, 10000), Fraction(0, 1))
    if not (qd_gt_zero(chi2_17, 2) and qd_gt_zero(qd_sub(eps, chi2_17), 2)):
        fail("Gate 11 17-sample chi2 < 1/10000 bound failed")
    passed += 1

    # Gate 12: InvalidCase singular 1-point & 2-point designs + strict suboptimality of perturbed weights
    H_sing_1 = build_H_m([Fraction(1, 2)], [Fraction(1, 1)], 3)
    if det_exact(H_sing_1) != 0:
        fail("Gate 12 1-point design should be singular")
    H_sing_2 = build_H_m([Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 2), Fraction(1, 2)], 3)
    if det_exact(H_sing_2) != 0:
        fail("Gate 12 2-point design should be singular")
    p1 = (Fraction(1, 2), Fraction(0, 1))
    p2 = (Fraction(1, 4), Fraction(0, 1))
    p3 = (Fraction(1, 4), Fraction(0, 1))
    V_pert = qd_add(
        qd_add(
            qd_mul(qd_mul(q1, q1, 2), qd_inv(p1, 2), 2),
            qd_mul(qd_mul(q2, q2, 2), qd_inv(p2, 2), 2),
        ),
        qd_mul(qd_mul(q1, q1, 2), qd_inv(p3, 2), 2),
    )
    if not qd_gt_zero(qd_sub(V_pert, L4_sq), 2):
        fail("Gate 12 perturbed weights should strictly exceed L_4^2")
    passed += 1

    # Gate 13: Eq. (3) D_col(d) = diag(I_h, d I_{h-1}) & leading d D_col(d)^{-1} verification
    # Witness 1: h=2, x0=1, t=1, z=(0, 1), d=1/10 -> weight entry is -d / [2(2 + d)] = -1/42
    d_w = Fraction(1, 10)
    J_w = build_J([Fraction(1, 1), Fraction(1, 1) + d_w], [Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 1)])
    wt_entry = J_w[0][2]
    exp_wt = f_div(-d_w, Fraction(2, 1) * (Fraction(2, 1) + d_w))
    if wt_entry != exp_wt or wt_entry != Fraction(-1, 42):
        fail("Gate 13 h=2 weight derivative -d/[2(2+d)] mismatch")

    # Witness 2: h=3, z=(-1, 0, 1), p=(1/3, 1/3, 1/3), x0=2, d=1/100 factorization check
    x0_3 = Fraction(2, 1)
    d_3 = Fraction(1, 100)
    zs_3 = [Fraction(-1, 1), Fraction(0, 1), Fraction(1, 1)]
    ps_3 = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    ts_3 = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(4, 1)]
    xs_3 = [x0_3 + d_3 * z for z in zs_3]
    J_3 = build_J(xs_3, ps_3, ts_3)
    F_3 = build_F(ts_3, x0_3)
    C0_3 = build_C0(zs_3, ps_3)
    D_row = [[(d_3 ** r) if r == c else Fraction(0, 1) for c in range(5)] for r in range(5)]
    D_col = [[(Fraction(1, 1) if r < 3 else d_3) if r == c else Fraction(0, 1) for c in range(5)] for r in range(5)]
    J_lead = mat_mul(mat_mul(F_3, D_row), mat_mul(C0_3, D_col))
    # Relative difference on F^{-1} J(d) D_col^{-1} C0^{-1} D_row^{-1} -> I + O(d)
    D_col_inv = inv_exact(D_col)
    D_row_inv = inv_exact(D_row)
    M_pert = mat_mul(mat_mul(inv_exact(F_3), J_3), mat_mul(D_col_inv, mat_mul(inv_exact(C0_3), D_row_inv)))
    # M_pert[r][c] should be delta_{r,c} + O(d) (strictly within 1/10 of delta_{r,c} for d=1/100)
    for r in range(5):
        for c in range(5):
            target = Fraction(1, 1) if r == c else Fraction(0, 1)
            if abs(M_pert[r][c] - target) >= Fraction(1, 10):
                fail("Gate 13 h=3 J(d) = F D_row (C0 + O(d)) D_col factorization failed")
    # Also check J_lead[0][0] matches J_3[0][0] up to O(d)
    if abs(f_div(J_3[0][0] - J_lead[0][0], J_lead[0][0])) >= Fraction(1, 20):
        fail("Gate 13 J_lead leading term check failed")
    passed += 1

    # Gate 14: Python AST self-audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            fail("Gate 14 AST found assert")
        if isinstance(node, ast.Div):
            fail("Gate 14 AST found ast.Div")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            fail("Gate 14 AST found float literal")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                fail("Gate 14 AST found forbidden call")
    passed += 1


    # the fifteenth: Theorem 5 two-stage x0-scale separation check (h=2, z=(0,1), p=(1/2,1/2), x0=2)
    # Verify d^3 B(d)^{-1} e_3 -> (0, 0, 2) independently of x0, while x0^{2m} comes from S^{-1} e_m = x0^m e_m
    d_15 = Fraction(1, 1000)
    # B(d) for h=2, z=(0,1), p=(1/2,1/2):
    # R_1(s) = 1/2 (1+s)^2 = 1/2 + s + 1/2 s^2 -> Cbar col 1 = (1/2, -1, 1/2)
    # R_2(s) = 1/2 -> Cbar col 2 = (1/2, 0, 0)
    # R_3(s) = -1 - s -> Cbar col 3 = (-1, 1, 0)
    C_bar = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(-1, 1)],
        [Fraction(-1, 1), Fraction(0, 1), Fraction(1, 1)],
        [Fraction(1, 2), Fraction(0, 1), Fraction(0, 1)],
    ]
    D_row_15 = [[(d_15 ** r) if r == c else Fraction(0, 1) for c in range(3)] for r in range(3)]
    D_col_15 = [[(Fraction(1, 1) if r < 2 else d_15) if r == c else Fraction(0, 1) for c in range(3)] for r in range(3)]
    B_15 = mat_mul(mat_mul(D_row_15, C_bar), D_col_15)
    B_inv_15 = inv_exact(B_15)
    # Last column d^3 B(d)^{-1} e_3 should be (2d, 2d, 2)
    d3_col = [(d_15 ** 3) * B_inv_15[r][2] for r in range(3)]
    if d3_col != [2 * d_15, 2 * d_15, Fraction(2, 1)]:
        fail("the fifteenth d^3 B(d)^{-1} e_3 != (2d, 2d, 2)")
    # Separately verify S^{-1} e_3 = x0^3 e_3 for x0 = 2 (m = 3 odd), giving x0^{2m} = 64
    x0_15 = Fraction(2, 1)
    S_15 = [[((Fraction(1, 1) if (r % 2 == 0) else Fraction(-1, 1)) * (x0_15 ** (-(r + 1)))) if r == c else Fraction(0, 1) for c in range(3)] for r in range(3)]
    S_inv_15 = inv_exact(S_15)
    if S_inv_15[2][2] != x0_15 ** 3 or (S_inv_15[2][2] ** 2) * (d3_col[2] ** 2) != Fraction(256, 1):
        fail("the fifteenth x0=2 S^{-1} e_3 or limiting Fisher inverse entry 64 * 4 = 256 mismatch")
    passed += 1

    if passed != total:
        fail("Final count mismatch")
    sys.stdout.write("SUMMARY " + str(passed) + " " + str(total) + "\n")


if __name__ == "__main__":
    run_all()
