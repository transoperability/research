# Standalone Pure-Integer Verifier — Even-Degree Douglas-Rachford Adaptation Bounds
# Target: Yuchen Han, Fei Guan, Kenan Lv, Yiguang Bai, and Jing Yuan, arXiv:2612.48343v1
# Imports: sys only; pure integer rational arithmetic (no floating-point).

import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


def qnorm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def qadd(a, b):
    return qnorm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return qnorm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return qnorm(a[0] * b[0], a[1] * b[1])


def qdiv(a, b):
    if b[0] == 0:
        sys.exit(1)
    return qnorm(a[0] * b[1], a[1] * b[0])


def qpow(a, k):
    res = (1, 1)
    for _ in range(k):
        res = qmul(res, a)
    return res


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qeq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def qabs(a):
    return (-a[0], a[1]) if a[0] < 0 else a


def qsolve(mat, rhs):
    n = len(rhs)
    A = [[mat[i][j] for j in range(n)] + [rhs[i]] for i in range(n)]
    for col in range(n):
        piv = -1
        for row in range(col, n):
            if A[row][col][0] != 0:
                piv = row
                break
        if piv < 0:
            sys.exit(1)
        if piv != col:
            tmp = A[col]
            A[col] = A[piv]
            A[piv] = tmp
        pv = A[col][col]
        for j in range(col, n + 1):
            A[col][j] = qdiv(A[col][j], pv)
        for row in range(n):
            if row == col:
                continue
            fac = A[row][col]
            if fac[0] != 0:
                for j in range(col, n + 1):
                    A[row][j] = qsub(A[row][j], qmul(fac, A[col][j]))
    return [A[i][n] for i in range(n)]


def qdet(mat):
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    det = (1, 1)
    for col in range(n):
        piv = -1
        for row in range(col, n):
            if A[row][col][0] != 0:
                piv = row
                break
        if piv < 0:
            return (0, 1)
        if piv != col:
            tmp = A[col]
            A[col] = A[piv]
            A[piv] = tmp
            det = (-det[0], det[1])
        pv = A[col][col]
        det = qmul(det, pv)
        for row in range(col + 1, n):
            fac = qdiv(A[row][col], pv)
            for j in range(col, n):
                A[row][j] = qsub(A[row][j], qmul(fac, A[col][j]))
    return det


def eval_poly(coeffs, x):
    res = (0, 1)
    xp = (1, 1)
    for c in coeffs:
        res = qadd(res, qmul(c, xp))
        xp = qmul(xp, x)
    return res


def eval_F_measure(coeffs, xs, ws):
    tot = (0, 1)
    for i in range(len(xs)):
        v = eval_poly(coeffs, xs[i])
        tot = qadd(tot, qmul(ws[i], qmul(xs[i], qmul(v, v))))
    return tot


def eval_I0_measure(coeffs, xs, ws):
    tot = (0, 1)
    for i in range(len(xs)):
        v = eval_poly(coeffs, xs[i])
        tot = qadd(tot, qmul(ws[i], qmul(v, v)))
    return tot


def Sd_q(d, beta):
    b2 = qmul(beta, beta)
    tot = (0, 1)
    cur = (1, 1)
    for _ in range(d):
        tot = qadd(tot, cur)
        cur = qmul(cur, b2)
    tot = qadd(tot, qmul((d + 1, 1), cur))
    return tot


def cheb_T_q(n, z):
    if n == 0:
        return (1, 1)
    if n == 1:
        return z
    t0 = (1, 1)
    t1 = z
    two_z = qmul((2, 1), z)
    for _ in range(2, n + 1):
        t2 = qsub(qmul(two_z, t1), t0)
        t0 = t1
        t1 = t2
    return t1


def check1_pythagorean_and_gauss(neg_mode):
    # Verify Theorem 1 (Pythagorean decomposition, Gauss extremality, I0 = M0(mu)-M0(mu_G))
    # and Theorem 3(a) hidden-atom bound on exact rational d=2 witness:
    # mu_G = (4/5)*delta_{7/20} + (1/5)*delta_1, M0(mu_G) = 1.
    r1 = (7, 20)
    r2 = (1, 1)
    w1 = (4, 5)
    w2 = (1, 5)
    M0_G = (1, 1)
    M = [M0_G]
    for k in range(1, 6):
        mk = qadd(qmul(w1, qpow(r1, k)), qmul(w2, qpow(r2, k)))
        M.append(mk)

    # Build 3-point finite-b measure mu_2 matching M1..M4 with x1=3/20, b=2.
    x1 = (3, 20)
    b_pt = (2, 1)
    s13 = qadd(x1, b_pt)
    p13 = qmul(x1, b_pt)
    num_x2 = qadd(qsub(M[4], qmul(s13, M[3])), qmul(p13, M[2]))
    den_x2 = qadd(qsub(M[3], qmul(s13, M[2])), qmul(p13, M[1]))
    x2 = qdiv(num_x2, den_x2)
    V = [
        [(1, 1), (1, 1), (1, 1)],
        [x1, x2, b_pt],
        [qmul(x1, x1), qmul(x2, x2), qmul(b_pt, b_pt)],
    ]
    us = qsolve(V, [M[1], M[2], M[3]])
    vs = [qdiv(us[0], x1), qdiv(us[1], x2), qdiv(us[2], b_pt)]
    xs2 = [x1, x2, b_pt]
    M0_2 = qadd(qadd(vs[0], vs[1]), vs[2])
    for k in range(1, 5):
        mk2 = (0, 1)
        for i in range(3):
            mk2 = qadd(mk2, qmul(vs[i], qpow(xs2[i], k)))
        if not qeq(mk2, M[k]):
            sys.exit(1)
    if not qlt(M0_G, M0_2):
        sys.exit(1)

    # Compute p_1 (deg 1 min-residual) and w* (deg 2 min-error).
    p1_c1 = qdiv((-M[2][0], M[2][1]), M[3])
    p1_poly = [(1, 1), p1_c1, (0, 1)]
    H2 = [[M[2], M[3]], [M[3], M[4]]]
    wstar_cs = qsolve(H2, [(-M[1][0], M[1][1]), (-M[2][0], M[2][1])])
    wstar_poly = [(1, 1), wstar_cs[0], wstar_cs[1]]

    # Check I0(w*; mu_2) == M0_2 - M0_G.
    I0_mu2 = eval_I0_measure(wstar_poly, xs2, vs)
    Delta = qsub(M0_2, M0_G)
    if not qeq(I0_mu2, Delta):
        sys.exit(1)

    # Check F_{mu_G}(w*) == 0.
    F_G_wstar = eval_F_measure(wstar_poly, [r1, r2], [w1, w2])
    if F_G_wstar[0] != 0:
        sys.exit(1)

    # Check exact Pythagorean identity across 7 rational tau values (incl negative and >1).
    F2_p1 = eval_F_measure(p1_poly, xs2, vs)
    F2_ws = eval_F_measure(wstar_poly, xs2, vs)
    tau_list = [(-1, 2), (0, 1), (1, 4), (1, 2), (3, 4), (1, 1), (5, 4)]
    checks = 0
    for tau in tau_list:
        omt = qsub((1, 1), tau)
        blend = [qadd(qmul(omt, p1_poly[j]), qmul(tau, wstar_poly[j])) for j in range(3)]
        lhs = eval_F_measure(blend, xs2, vs)
        rhs = qadd(qmul(qmul(omt, omt), F2_p1), qmul(qmul(tau, tau), F2_ws))
        if neg_mode == 1 and qeq(tau, (1, 2)):
            # Negative control 1: inject nonzero cross term -> must fail.
            rhs = qadd(rhs, (1, 1000))
        if not qeq(lhs, rhs):
            sys.exit(1)
        checks += 1

    # Verify Theorem 3(a) hidden-atom bound:
    # F_mu(w*) <= b * Delta * M0(mu_G) / M0(mu), and F_mu(w*) / M0(mu) <= b / 4.
    rhs_atom = qdiv(qmul(b_pt, qmul(Delta, M0_G)), M0_2)
    if not qle(F2_ws, rhs_atom):
        sys.exit(1)
    if not qle(qdiv(F2_ws, M0_2), qdiv(b_pt, (4, 1))):
        sys.exit(1)

    return checks, F2_ws[0]


def check2_lagrange_lebesgue(neg_mode):
    # Verify Theorem 2: Exact Cramer-Lagrange-Lebesgue far-atom limit identity for d = 2, 3, 4.
    # sup_{t>0} A(t) = det(H1)^2 / (4 * det(H2_0) * det(H2_sub)) = 1 / (4 * sum A_k / l_k)
    # where A(t) = lim_{b->inf} t * a_d(b)^2 for mu_b = nu + t * b^{-2d} * delta_b.
    cases = [
        [(1, 4), (1, 1)],
        [(1, 9), (1, 3), (1, 1)],
        [(1, 16), (1, 8), (1, 4), (1, 1)],
    ]
    verified = 0
    for cs in cases:
        d = len(cs)
        L0_abs = []
        for k in range(d):
            prod = (1, 1)
            for j in range(d):
                if j == k:
                    continue
                prod = qmul(prod, qdiv(cs[j], qsub(cs[k], cs[j])))
            L0_abs.append(qabs(prod))
        sum_L0 = (0, 1)
        for v in L0_abs:
            sum_L0 = qadd(sum_L0, v)
        ls = [qdiv(v, sum_L0) for v in L0_abs]
        M = [(0, 1)] * (2 * d + 1)
        for k in range(2 * d + 1):
            tot = (0, 1)
            for j in range(d):
                tot = qadd(tot, qmul(ls[j], qpow(cs[j], k)))
            M[k] = tot
        H1 = [[M[i + j + 1] for j in range(d)] for i in range(d)]
        H2_0 = [[M[i + j + 2] for j in range(d)] for i in range(d)]
        H2_sub = [[M[i + j + 2] for j in range(d - 1)] for i in range(d - 1)]
        det_H1 = qdet(H1)
        det_H2_0 = qdet(H2_0)
        det_H2_sub = qdet(H2_sub)
        cramer_val = qdiv(qmul(det_H1, det_H1), qmul((4, 1), qmul(det_H2_0, det_H2_sub)))
        lagrange_val = qdiv((1, 1), qmul((4, 1), qmul(sum_L0, sum_L0)))
        if neg_mode == 2 and d == 3:
            # Negative control 2: corrupt denominator factor 4 -> 2 -> must fail.
            lagrange_val = qmul((2, 1), lagrange_val)
        if not qeq(cramer_val, lagrange_val):
            sys.exit(1)
        verified += 1

    # Check geometric nodes (1/100)^(d-1-k) for d = 3: sum |L_k(0)| < 103/100.
    cs_geom = [(1, 10000), (1, 100), (1, 1)]
    sum_g = (0, 1)
    for k in range(3):
        prod = (1, 1)
        for j in range(3):
            if j == k:
                continue
            prod = qmul(prod, qdiv(cs_geom[j], qsub(cs_geom[k], cs_geom[j])))
        sum_g = qadd(sum_g, qabs(prod))
    if not qlt(sum_g, (103, 100)):
        sys.exit(1)
    return verified, sum_g[0]


def check3_bernstein_szego(neg_mode):
    # Verify Theorem 3(b): Exact polynomial division P_d(z) - P_d(-z0) = (z + z0) * Q_d(z)
    # and |Q_d(-z0)| = beta^(-(d-1)) * S_d(beta), plus T_n(5/4) = (4^n+1)/(2*2^n).
    def poly_add(A, B):
        n = len(A) if len(A) >= len(B) else len(B)
        res = []
        for i in range(n):
            va = A[i] if i < len(A) else (0, 1)
            vb = B[i] if i < len(B) else (0, 1)
            res.append(qadd(va, vb))
        return res

    def poly_scale(A, c):
        return [qmul(c, a) for a in A]

    def poly_mul_z(A):
        return [(0, 1)] + A

    Ts = [[(1, 1)], [(0, 1), (1, 1)]]
    for k in range(2, 8):
        t_next = poly_add(poly_scale(poly_mul_z(Ts[k - 1]), (2, 1)), poly_scale(Ts[k - 2], (-1, 1)))
        Ts.append(t_next)

    betas = [(1, 2), (1, 3), (19, 31)]
    div_checks = 0
    for beta in betas:
        z0 = qdiv(qadd((1, 1), qmul(beta, beta)), qmul((2, 1), beta))
        neg_z0 = (-z0[0], z0[1])
        for d in range(1, 7):
            P = poly_add(Ts[d], poly_scale(Ts[d + 1], beta))
            val0 = eval_poly(P, neg_z0)
            neg_beta = (-beta[0], beta[1])
            pred_val0 = qmul((1, 2), qmul(qpow(neg_beta, d), qsub((1, 1), qmul(beta, beta))))
            if not qeq(val0, pred_val0):
                sys.exit(1)
            P_shift = P[:]
            P_shift[0] = qsub(P_shift[0], val0)
            deg_p = len(P_shift) - 1
            Q = [(0, 1)] * deg_p
            rem = P_shift[deg_p]
            Q[deg_p - 1] = rem
            for i in range(deg_p - 1, 0, -1):
                rem = qsub(P_shift[i], qmul(z0, rem))
                Q[i - 1] = rem
            final_rem = qsub(P_shift[0], qmul(z0, rem))
            if final_rem[0] != 0:
                sys.exit(1)
            Q0_abs = qabs(eval_poly(Q, neg_z0))
            pred_Q0 = qdiv(Sd_q(d, beta), qpow(beta, d - 1))
            if neg_mode == 3 and d == 4 and qeq(beta, (1, 2)):
                # Negative control 3: perturb S_d -> must fail.
                pred_Q0 = qadd(pred_Q0, (1, 1))
            if not qeq(Q0_abs, pred_Q0):
                sys.exit(1)
            div_checks += 1

    # Check T_n(5/4) == (4^n + 1) / (2 * 2^n) for n = 0..12.
    p2 = 1
    p4 = 1
    for n in range(13):
        tv = cheb_T_q(n, (5, 4))
        pred = qnorm(p4 + 1, 2 * p2)
        if not qeq(tv, pred):
            sys.exit(1)
        p2 *= 2
        p4 *= 4

    return div_checks


def check4_n4_impossibility(neg_mode):
    # Verify Theorem 4: Exact rational n = 4 lower bound L*(4) > 27/25 = 1.08 > 1.
    r1 = (7, 20)
    w1 = (4, 5)
    w2 = (1, 5)
    M = [(1, 1)]
    for k in range(1, 5):
        M.append(qadd(qmul(w1, qpow(r1, k)), qmul(w2, (1, 1))))
    Q1 = qsub(M[1], qdiv(qmul(M[2], M[2]), M[3]))
    if not qeq(Q1, (1183, 11715)):
        sys.exit(1)

    c1 = (3, 20)
    c2 = qdiv(qsub(M[3], qmul(c1, M[2])), qsub(M[2], qmul(c1, M[1])))
    if not qeq(c2, (474, 565)):
        sys.exit(1)
    u2 = qdiv(qsub(M[2], qmul(c1, M[1])), qsub(c2, c1))
    u1 = qsub(M[1], u2)
    l1 = qdiv(u1, c1)
    l2 = qdiv(u2, c2)
    if not qeq(l1, (4732, 4671)) or not qeq(l2, (1442897, 3690090)):
        sys.exit(1)
    M0_nu = qadd(l1, l2)
    M4_nu = qadd(qmul(u1, qpow(c1, 3)), qmul(u2, qpow(c2, 3)))
    alpha = qsub(M[4], M4_nu)
    if not qeq(alpha, (20111, 1130000)):
        sys.exit(1)
    K2_sq = qdiv(qmul((25, 1), alpha), qmul(qmul(r1, r1), M0_nu))
    if not qeq(K2_sq, (20427030, 7896553)):
        sys.exit(1)

    # Exact rational test polynomial q_test(x) = 1 - (16/5)*x + (287/125)*x^2 on [7/20, 1].
    q_test = [(1, 1), (-16, 5), (287, 125)]
    # Derivative factor 1 - (48/5)*x + (1435/125)*x^2 vanishes at x = 5/41 and x = 5/7.
    for rt in [(5, 41), (5, 7)]:
        dv = qadd(qsub((1, 1), qmul((48, 5), rt)), qmul((287, 25), qmul(rt, rt)))
        if dv[0] != 0:
            sys.exit(1)

    def f_eval(x):
        qv = eval_poly(q_test, x)
        return qmul(x, qmul(qv, qv))

    f_left = f_eval((7, 20))
    f_mid = f_eval((5, 7))
    f_right = f_eval((1, 1))
    if not qeq(f_mid, (16, 1715)):
        sys.exit(1)
    if not qle(f_left, f_mid) or not qle(f_right, f_mid):
        sys.exit(1)

    K1_sq = qdiv(Q1, f_mid)
    # 1/K1 + 1/K2 < 1/L iff (1/L^2 - 1/K1^2 - 1/K2^2) > 0 and (1/L^2 - 1/K1^2 - 1/K2^2)^2 > 4/(K1^2*K2^2).
    L_t = (27, 25)
    if neg_mode == 4:
        # Negative control 4: claim false lower bound 11/10 = 1.10 -> must fail.
        L_t = (11, 10)
    inv_L2 = qdiv((1, 1), qmul(L_t, L_t))
    inv_K1_2 = qdiv((1, 1), K1_sq)
    inv_K2_2 = qdiv((1, 1), K2_sq)
    margin = qsub(inv_L2, qadd(inv_K1_2, inv_K2_2))
    if margin[0] <= 0:
        sys.exit(1)
    if not qlt(qmul((4, 1), qmul(inv_K1_2, inv_K2_2)), qmul(margin, margin)):
        sys.exit(1)

    return f_mid[0], f_mid[1]


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode < 1 or neg_mode > 4:
            sys.exit(1)
    elif len(sys.argv) != 1:
        sys.exit(1)

    c1_n, f2_num = check1_pythagorean_and_gauss(neg_mode)
    print(f"CHECK1_PYTHAGOREAN_AND_GAUSS PASS taus={c1_n} f2_num={f2_num}")

    c2_n, sg_num = check2_lagrange_lebesgue(neg_mode)
    print(f"CHECK2_LAGRANGE_LEBESGUE PASS dims={c2_n} geom3_num={sg_num}")

    c3_n = check3_bernstein_szego(neg_mode)
    print(f"CHECK3_BERNSTEIN_SZEGO PASS divs={c3_n} cheb13=OK")

    f_num, f_den = check4_n4_impossibility(neg_mode)
    print(f"CHECK4_N4_IMPOSSIBILITY PASS max_f={f_num}/{f_den} lb=27/25")

    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    main()
