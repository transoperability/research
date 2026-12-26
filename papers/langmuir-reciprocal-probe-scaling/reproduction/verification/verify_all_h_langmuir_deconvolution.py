import ast
import sys
from fractions import Fraction


def f_div(a, b):
    if b == 0:
        sys.stdout.write("FAIL: division by zero\n")
        sys.exit(1)
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def det_exact(mat):
    n = len(mat)
    A = [[row[j] for j in range(n)] for row in mat]
    sign = Fraction(1, 1)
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
            sign = -sign
        pv = A[col][col]
        det = det * pv
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = f_div(A[r][col], pv)
                for c in range(col, n):
                    A[r][c] = A[r][c] - fac * A[col][c]
    return sign * det


def U_h(xs, ps, t):
    tot = Fraction(0, 1)
    for x, p in zip(xs, ps):
        tot = tot + f_div(p * t * x, Fraction(1, 1) + t * x)
    return tot


def D_h(xs, t):
    prod = Fraction(1, 1)
    for x in xs:
        prod = prod * (Fraction(1, 1) + t * x)
    return prod


def poly_mul(a, b):
    res = [Fraction(0, 1)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            res[i + j] = res[i + j] + ai * bj
    return res


def coeffs_theta(xs, ps):
    h = len(xs)
    D_poly = [Fraction(1, 1)]
    for x in xs:
        D_poly = poly_mul(D_poly, [Fraction(1, 1), x])
    N_poly = [Fraction(0, 1)] * (h + 1)
    for i in range(h):
        sub = [Fraction(0, 1), ps[i] * xs[i]]
        for r in range(h):
            if r != i:
                sub = poly_mul(sub, [Fraction(1, 1), xs[r]])
        for k in range(h + 1):
            N_poly[k] = N_poly[k] + sub[k]
    if N_poly[h] != D_poly[h]:
        fail("Leading identity c_h != e_h")
    return N_poly[1:h] + D_poly[1:h + 1]


def build_M_h(xs, ps, ts):
    h = len(xs)
    rows = []
    for t in ts:
        u = U_h(xs, ps, t)
        row = []
        for k in range(h - 1):
            row.append(t ** k)
        for k in range(h - 1):
            row.append(-(t ** k) * u)
        row.append((t ** (h - 1)) * (Fraction(1, 1) - u))
        rows.append(row)
    return rows


def hankel_det(xs, ps):
    h = len(xs)
    ms = [sum((p * (x ** k) for x, p in zip(xs, ps)), Fraction(0, 1)) for k in range(2 * h - 1)]
    H = [[ms[r + s] for s in range(h)] for r in range(h)]
    return det_exact(H)


def prod_diff(vals):
    res = Fraction(1, 1)
    n = len(vals)
    for i in range(n):
        for j in range(i + 1, n):
            res = res * (vals[j] - vals[i])
    return res


def build_J_h(xs, ps, ts):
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


def psi_h_val(ts, xs):
    num = prod_diff(ts)
    for t in ts:
        num = num * t
    den = Fraction(1, 1)
    for t in ts:
        d = D_h(xs, t)
        den = den * d * d
    return f_div(num, den)


def params_h2(x1, x2, p):
    m1 = p * x1 + (Fraction(1, 1) - p) * x2
    sig = x1 + x2
    pi = x1 * x2
    var = p * (Fraction(1, 1) - p) * ((x2 - x1) ** 2)
    return m1, sig, pi, var


def psi_tilde(s1, s2, s3, alpha):
    num = s1 * s2 * s3 * (s2 - s1) * (s3 - s1) * (s3 - s2)
    den = Fraction(1, 1)
    for s in (s1, s2, s3):
        d = Fraction(1, 1) + Fraction(2, 1) * alpha * s + s * s
        den = den * d * d
    return f_div(num, den)


def psi_tilde_2(s1, s2, alpha):
    num = (s1 * s1) * (s2 * s2) * (s2 - s1)
    d1 = Fraction(1, 1) + Fraction(2, 1) * alpha * s1 + s1 * s1
    d2 = Fraction(1, 1) + Fraction(2, 1) * alpha * s2 + s2 * s2
    return f_div(num, (d1 * d1) * (d2 * d2))


def run_all():
    passed = 0
    total = 14

    # Check 1: Theorem 1 (A16.1) at h = 3 (including x_1 = 0 boundary)
    ts3 = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(4, 1)]
    cases3 = [
        ([Fraction(1, 8), Fraction(1, 2), Fraction(1, 1)], [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]),
        ([Fraction(0, 1), Fraction(1, 3), Fraction(3, 4)], [Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)]),
    ]
    for xs, ps in cases3:
        _ = coeffs_theta(xs, ps)
        Hdet = hankel_det(xs, ps)
        pprod = ps[0] * ps[1] * ps[2]
        v2 = prod_diff(xs) ** 2
        if Hdet != pprod * v2:
            fail("Check 1 h=3 Hankel formula mismatch")
        M = build_M_h(xs, ps, ts3)
        den = Fraction(1, 1)
        for t in ts3:
            den = den * D_h(xs, t)
        exp_det = f_div(-Hdet * prod_diff(ts3), den)
        if det_exact(M) != exp_det:
            fail("Check 1 h=3 det M_3 mismatch")
    passed += 1

    # Check 2: Theorem 1 (A16.1) at h = 4 (7-probe system, sign +1)
    xs4 = [Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(1, 1)]
    ps4 = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 5), Fraction(3, 10)]
    ts4 = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1), Fraction(5, 1)]
    _ = coeffs_theta(xs4, ps4)
    Hdet4 = hankel_det(xs4, ps4)
    pprod4 = ps4[0] * ps4[1] * ps4[2] * ps4[3]
    if Hdet4 != pprod4 * (prod_diff(xs4) ** 2):
        fail("Check 2 h=4 Hankel formula mismatch")
    M4 = build_M_h(xs4, ps4, ts4)
    den4 = Fraction(1, 1)
    for t in ts4:
        den4 = den4 * D_h(xs4, t)
    exp_det4 = f_div(Hdet4 * prod_diff(ts4), den4)
    if det_exact(M4) != exp_det4:
        fail("Check 2 h=4 det M_4 mismatch")
    passed += 1

    # Check 3: Theorem 2 (A16.2) universal quartic Jacobian at h = 3 and h = 4
    xs3_j = [Fraction(1, 8), Fraction(1, 2), Fraction(1, 1)]
    ps3_j = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    J3 = build_J_h(xs3_j, ps3_j, ts3)
    exp_J3 = (ps3_j[0] * ps3_j[1] * ps3_j[2]) * (prod_diff(xs3_j) ** 4) * psi_h_val(ts3, xs3_j)
    if abs(det_exact(J3)) != exp_J3:
        fail("Check 3 h=3 quartic Jacobian mismatch")
    J4 = build_J_h(xs4, ps4, ts4)
    exp_J4 = pprod4 * (prod_diff(xs4) ** 4) * psi_h_val(ts4, xs4)
    if abs(det_exact(J4)) != exp_J4:
        fail("Check 3 h=4 quartic Jacobian mismatch")
    passed += 1

    # Check 4: Theorem 2 (A16.2) reciprocal duality across h = 2, 3, 4 & palindromic center-probe stationarity
    duality_cases = [
        ([Fraction(1, 4), Fraction(3, 4)], [Fraction(1, 2), Fraction(3, 2), Fraction(7, 1)]),
        ([Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)], [Fraction(1, 3), Fraction(1, 2), Fraction(1, 1), Fraction(3, 1), Fraction(5, 1)]),
        ([Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5)], [Fraction(1, 4), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(5, 1), Fraction(7, 1)]),
    ]
    for xs_d, ts_d in duality_cases:
        h_d = len(xs_d)
        m_d = 2 * h_d - 1
        if -2 - (m_d - 1) + 2 * h_d != 0:
            fail("Check 4 probe exponent != 0")
        ts_inv = [f_div(Fraction(1, 1), t) for t in reversed(ts_d)]
        xs_inv = [f_div(Fraction(1, 1), x) for x in reversed(xs_d)]
        xprod = Fraction(1, 1)
        for x in xs_d:
            xprod = xprod * x
        if psi_h_val(ts_inv, xs_inv) != (xprod ** (2 * m_d)) * psi_h_val(ts_d, xs_d):
            fail("Check 4 reciprocal duality failed")
    for x_pal, s_sym in (
        ([Fraction(1, 2), Fraction(1, 1), Fraction(2, 1)], [Fraction(1, 5), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(5, 1)]),
        ([Fraction(1, 4), Fraction(1, 2), Fraction(2, 1), Fraction(4, 1)], [Fraction(1, 7), Fraction(1, 3), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(7, 1)]),
    ):
        h_c = len(x_pal)
        sc = Fraction(1, 1)
        deriv = f_div(Fraction(1, 1), sc)
        for j in range(len(s_sym)):
            if j != h_c - 1:
                deriv = deriv + f_div(Fraction(1, 1), sc - s_sym[j])
        d_log_D = sum((f_div(x, Fraction(1, 1) + x) for x in x_pal), Fraction(0, 1))
        deriv = deriv - Fraction(2, 1) * d_log_D
        if deriv != 0:
            fail("Check 4 palindromic center-probe stationarity failed")
    passed += 1

    # Check 5: Theorem 3 (A16.3) exact global finite-difference perturbation identity (h = 3 and h = 4)
    xs3_Q = [Fraction(1, 6), Fraction(1, 3), Fraction(5, 6)]
    ps3_Q = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    thP3 = coeffs_theta(xs3_j, ps3_j)
    thQ3 = coeffs_theta(xs3_Q, ps3_Q)
    dth3 = [a - b for a, b in zip(thP3, thQ3)]
    MP3 = build_M_h(xs3_j, ps3_j, ts3)
    for j in range(5):
        lhs = sum((MP3[j][k] * dth3[k] for k in range(5)), Fraction(0, 1))
        rhs = f_div(D_h(xs3_Q, ts3[j]) * (U_h(xs3_j, ps3_j, ts3[j]) - U_h(xs3_Q, ps3_Q, ts3[j])), ts3[j])
        if lhs != rhs:
            fail("Check 5 h=3 global perturbation identity failed")
    xs4_Q = [Fraction(1, 10), Fraction(3, 10), Fraction(7, 10), Fraction(9, 10)]
    ps4_Q = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]
    thP4 = coeffs_theta(xs4, ps4)
    thQ4 = coeffs_theta(xs4_Q, ps4_Q)
    dth4 = [a - b for a, b in zip(thP4, thQ4)]
    MP4 = build_M_h(xs4, ps4, ts4)
    for j in range(7):
        lhs = sum((MP4[j][k] * dth4[k] for k in range(7)), Fraction(0, 1))
        rhs = f_div(D_h(xs4_Q, ts4[j]) * (U_h(xs4, ps4, ts4[j]) - U_h(xs4_Q, ps4_Q, ts4[j])), ts4[j])
        if lhs != rhs:
            fail("Check 5 h=4 global perturbation identity failed")
    passed += 1

    # Check 6: Theorem 4 (A16.4) coalescence check h = 3 coalescence (delta^6 Hankel & delta^12 Jacobian collapse)
    p_eq = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    if hankel_det([Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)], p_eq) != 0:
        fail("Check 6 degenerate Hankel != 0")
    da = Fraction(1, 10)
    db = Fraction(1, 20)
    xa = [Fraction(1, 2) - da, Fraction(1, 2), Fraction(1, 2) + da]
    xb = [Fraction(1, 2) - db, Fraction(1, 2), Fraction(1, 2) + db]
    Ha = hankel_det(xa, p_eq)
    Hb = hankel_det(xb, p_eq)
    if Ha != Fraction(4, 27) * (da ** 6) or Hb != Fraction(4, 27) * (db ** 6) or f_div(Ha, Hb) != Fraction(64, 1):
        fail("Check 6 delta^6 Hankel scaling failed")
    Ja = abs(det_exact(build_J_h(xa, p_eq, ts3)))
    Jb = abs(det_exact(build_J_h(xb, p_eq, ts3)))
    ratio_J = f_div(Ja, Jb)
    if not (Fraction(3000, 1) < ratio_J < Fraction(5500, 1)):
        fail("Check 6 delta^12 Jacobian collapse failed")
    passed += 1

    # Check 7: Specialization h = 2 (Theorem A15.1) rational form & 3-probe / 2-probe determinant factorizations
    cases_h2 = [
        (Fraction(1, 4), Fraction(3, 4), Fraction(1, 3)),
        (Fraction(1, 10), Fraction(4, 5), Fraction(2, 5)),
        (Fraction(0, 1), Fraction(1, 2), Fraction(1, 4)),
        (Fraction(1, 16), Fraction(1, 1), Fraction(3, 7)),
    ]
    triples_h2 = [
        (Fraction(1, 2), Fraction(2, 1), Fraction(8, 1)),
        (Fraction(1, 3), Fraction(1, 1), Fraction(5, 1)),
    ]
    for x1, x2, p in cases_h2:
        m1, sig, pi, var = params_h2(x1, x2, p)
        if var != sig * m1 - m1 * m1 - pi:
            fail("Check 7 h=2 variance identity failed")
        for t1, t2, t3 in triples_h2:
            for t in (t1, t2, t3):
                u_dir = U_h([x1, x2], [p, Fraction(1, 1) - p], t)
                u_rat = f_div(m1 * t + pi * t * t, Fraction(1, 1) + sig * t + pi * t * t)
                if u_dir != u_rat:
                    fail("Check 7 h=2 rational form mismatch")
            M = build_M_h([x1, x2], [p, Fraction(1, 1) - p], [t1, t2, t3])
            D1 = D_h([x1, x2], t1)
            D2 = D_h([x1, x2], t2)
            D3 = D_h([x1, x2], t3)
            exp_det3 = f_div(-var * (t2 - t1) * (t3 - t1) * (t3 - t2), D1 * D2 * D3)
            if det_exact(M) != exp_det3:
                fail("Check 7 h=2 det M_2(3-probe) mismatch")
            M2 = [
                [-U_h([x1, x2], [p, Fraction(1, 1) - p], t1), t1 * (Fraction(1, 1) - U_h([x1, x2], [p, Fraction(1, 1) - p], t1))],
                [-U_h([x1, x2], [p, Fraction(1, 1) - p], t2), t2 * (Fraction(1, 1) - U_h([x1, x2], [p, Fraction(1, 1) - p], t2))],
            ]
            exp_det2 = f_div(-var * t1 * t2 * (t2 - t1), D1 * D2)
            if det_exact(M2) != exp_det2:
                fail("Check 7 h=2 det M_2(2-probe) mismatch")
    passed += 1

    # Check 8: Specialization h = 2 (Theorem A15.1) exact non-iterative Cramer recovery
    x1_c, x2_c, p_c = Fraction(1, 4), Fraction(3, 4), Fraction(1, 3)
    ts_c = [Fraction(1, 2), Fraction(2, 1), Fraction(8, 1)]
    Mc = build_M_h([x1_c, x2_c], [p_c, Fraction(1, 1) - p_c], ts_c)
    yc = [f_div(U_h([x1_c, x2_c], [p_c, Fraction(1, 1) - p_c], t), t) for t in ts_c]
    dMc = det_exact(Mc)
    m1_rec = f_div(det_exact([[yc[i], Mc[i][1], Mc[i][2]] for i in range(3)]), dMc)
    sig_rec = f_div(det_exact([[Mc[i][0], yc[i], Mc[i][2]] for i in range(3)]), dMc)
    pi_rec = f_div(det_exact([[Mc[i][0], Mc[i][1], yc[i]] for i in range(3)]), dMc)
    var_rec = sig_rec * m1_rec - m1_rec * m1_rec - pi_rec
    if (m1_rec, sig_rec, pi_rec, var_rec) != (Fraction(7, 12), Fraction(1, 1), Fraction(3, 16), Fraction(1, 18)):
        fail("Check 8 h=2 Cramer recovery mismatch")
    passed += 1

    # Check 9: Specialization h = 2 (Theorem A15.2) global perturbation & 2-probe mean-anchored recovery
    P_t = ([Fraction(1, 5), Fraction(4, 5)], [Fraction(1, 2), Fraction(1, 2)])
    Q_t = ([Fraction(1, 10), Fraction(9, 10)], [Fraction(1, 2), Fraction(1, 2)])
    m1P, sigP, piP, varP = params_h2(P_t[0][0], P_t[0][1], P_t[1][0])
    m1Q, sigQ, piQ, varQ = params_h2(Q_t[0][0], Q_t[0][1], Q_t[1][0])
    dtheta2 = [m1P - m1Q, sigP - sigQ, piP - piQ]
    ts3_h2 = [Fraction(1, 2), Fraction(3, 2), Fraction(6, 1)]
    MP2 = build_M_h(P_t[0], P_t[1], ts3_h2)
    for j in range(3):
        t = ts3_h2[j]
        lhs = MP2[j][0] * dtheta2[0] + MP2[j][1] * dtheta2[1] + MP2[j][2] * dtheta2[2]
        rhs = f_div(D_h(Q_t[0], t) * (U_h(P_t[0], P_t[1], t) - U_h(Q_t[0], Q_t[1], t)), t)
        if lhs != rhs:
            fail("Check 9 global 3-probe identity failed")
    t1_a, t2_a = Fraction(1, 2), Fraction(3, 1)
    u1P, u2P = U_h(P_t[0], P_t[1], t1_a), U_h(P_t[0], P_t[1], t2_a)
    du1 = u1P - U_h(Q_t[0], Q_t[1], t1_a)
    du2 = u2P - U_h(Q_t[0], Q_t[1], t2_a)
    D1P, D2P = D_h(P_t[0], t1_a), D_h(P_t[0], t2_a)
    D1Q, D2Q = D_h(Q_t[0], t1_a), D_h(Q_t[0], t2_a)
    pref = f_div(D1P * D2P, varP * t1_a * t2_a * (t2_a - t1_a))
    r1 = f_div(D1Q * du1, t1_a)
    r2 = f_div(D2Q * du2, t2_a)
    dsig_rec = pref * (-t2_a * (Fraction(1, 1) - u2P) * r1 + t1_a * (Fraction(1, 1) - u1P) * r2)
    dpi_rec = pref * (-u2P * r1 + u1P * r2)
    dvar_rec = m1P * dsig_rec - dpi_rec
    if dsig_rec != sigP - sigQ or dpi_rec != piP - piQ or dvar_rec != varP - varQ:
        fail("Check 9 2-probe mean-anchored recovery failed")
    passed += 1

    # Check 10: Specialization h = 2 (Theorem A15.3) exact 3x3 Jacobian determinant
    x1_j, x2_j, p_j = Fraction(1, 6), Fraction(5, 6), Fraction(2, 5)
    ts_j2 = [Fraction(1, 2), Fraction(2, 1), Fraction(7, 1)]
    J2 = build_J_h([x1_j, x2_j], [p_j, Fraction(1, 1) - p_j], ts_j2)
    D1_j, D2_j, D3_j = [D_h([x1_j, x2_j], t) for t in ts_j2]
    exp_detJ2 = f_div(
        -p_j * (Fraction(1, 1) - p_j) * ((x2_j - x1_j) ** 4) * ts_j2[0] * ts_j2[1] * ts_j2[2] * prod_diff(ts_j2),
        (D1_j * D2_j * D3_j) ** 2,
    )
    if det_exact(J2) != exp_detJ2:
        fail("Check 10 h=2 Jacobian determinant mismatch")
    passed += 1

    # Check 11: Specialization h = 2 (Theorem A15.3) D-optimal reciprocal symmetry & rational witnesses
    if psi_tilde(Fraction(1, 3), Fraction(4, 5), Fraction(5, 1), Fraction(17, 8)) != psi_tilde(
        Fraction(1, 5), Fraction(5, 4), Fraction(3, 1), Fraction(17, 8)
    ):
        fail("Check 11 h=2 3-probe reciprocal symmetry failed")
    a_w1 = Fraction(17, 8)
    w_w1 = Fraction(7, 1)
    if w_w1 * w_w1 - (Fraction(2, 1) * a_w1 + Fraction(1, 1)) * w_w1 - (Fraction(2, 1) * a_w1 + Fraction(8, 1)) != 0:
        fail("Check 11 integer w*=7 root failed")
    a_w2 = Fraction(173, 155)
    rho = Fraction(5, 1)
    s1, s2, s3 = f_div(Fraction(1, 1), rho), Fraction(1, 1), rho
    d1 = f_div(Fraction(1, 1), s1) - f_div(Fraction(1, 1), s2 - s1) - f_div(Fraction(1, 1), s3 - s1) - f_div(
        Fraction(4, 1) * (a_w2 + s1), Fraction(1, 1) + Fraction(2, 1) * a_w2 * s1 + s1 * s1
    )
    d2 = f_div(Fraction(1, 1), s2) + f_div(Fraction(1, 1), s2 - s1) - f_div(Fraction(1, 1), s3 - s2) - f_div(
        Fraction(4, 1) * (a_w2 + s2), Fraction(1, 1) + Fraction(2, 1) * a_w2 * s2 + s2 * s2
    )
    d3 = f_div(Fraction(1, 1), s3) + f_div(Fraction(1, 1), s3 - s2) + f_div(Fraction(1, 1), s3 - s1) - f_div(
        Fraction(4, 1) * (a_w2 + s3), Fraction(1, 1) + Fraction(2, 1) * a_w2 * s3 + s3 * s3
    )
    if d1 != 0 or d2 != 0 or d3 != 0:
        fail("Check 11 3-variable stationarity failed")
    val_opt = psi_tilde(s1, s2, s3, a_w2)
    neighbors = [
        (s1 + Fraction(1, 50), s2, s3),
        (s1 - Fraction(1, 50), s2, s3),
        (s1, s2 + Fraction(1, 50), s3),
        (s1, s2 - Fraction(1, 50), s3),
        (s1, s2, s3 + Fraction(1, 5)),
        (s1, s2, s3 - Fraction(1, 5)),
    ]
    for ns1, ns2, ns3 in neighbors:
        if psi_tilde(ns1, ns2, ns3, a_w2) >= val_opt:
            fail("Check 11 strict local max failed")
    passed += 1

    # Check 12: Specialization h = 2 (Theorem A15.4) coalescence check coalescing quartic collapse
    ts_deg = [Fraction(1, 2), Fraction(2, 1), Fraction(6, 1)]
    M_deg = build_M_h([Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)], ts_deg)
    if det_exact(M_deg) != 0:
        fail("Check 12 degenerate det M != 0")
    d_a = Fraction(1, 10)
    d_b = Fraction(1, 100)
    M_a = build_M_h([Fraction(1, 2) - d_a, Fraction(1, 2) + d_a], [Fraction(1, 2), Fraction(1, 2)], ts_deg)
    M_b = build_M_h([Fraction(1, 2) - d_b, Fraction(1, 2) + d_b], [Fraction(1, 2), Fraction(1, 2)], ts_deg)
    if not (Fraction(90, 1) < f_div(abs(det_exact(M_a)), abs(det_exact(M_b))) < Fraction(110, 1)):
        fail("Check 12 quadratic det M collapse failed")
    passed += 1

    # Check 13: Corrected Theorem A15.4 2-probe symmetry-breaking scaling law 1/(s1*s2)
    # Specifically verifies non-unit product pairs including (1/2, 4) -> ratio 1/2
    for s1_t, s2_t, alpha_t in [
        (Fraction(1, 2), Fraction(4, 1), Fraction(17, 8)),
        (Fraction(1, 3), Fraction(5, 1), Fraction(173, 155)),
        (Fraction(2, 5), Fraction(7, 2), Fraction(3, 2)),
    ]:
        p2_lhs = psi_tilde_2(f_div(Fraction(1, 1), s2_t), f_div(Fraction(1, 1), s1_t), alpha_t)
        p2_rhs = f_div(Fraction(1, 1), s1_t * s2_t) * psi_tilde_2(s1_t, s2_t, alpha_t)
        if p2_lhs != p2_rhs:
            fail("Check 13 2-probe 1/(s1*s2) scaling law failed")
    passed += 1

    # Check 14: five-condition AST self-audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            fail("Check 14 AST found assert")
        if isinstance(node, ast.Div):
            fail("Check 14 AST found ast.Div")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            fail("Check 14 AST found float literal")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                fail("Check 14 AST found forbidden call")
    passed += 1

    if passed != total:
        fail("Final count mismatch")
    sys.stdout.write("Langmuir deconvolution checks PASS " + str(passed) + " of " + str(total) + "\n")


if __name__ == "__main__":
    run_all()
