"""
Exact Rational Verification Suite:
Sharp Pair-Blind Obstruction Phase Diagram on [0, 1/5] x {0, 1}.

Zero-float, zero-division-operator, dual-mode (-I -B vs -I -B -O) pure-Python
exact rational verifier covering:
  Suite 1: Even n >= 16 five-form uniform bounds, shifted pair-safety U/V,
           and exact pole-residue structural identities.
  Suite 2: Direct raw double-sum replay of n = 16 across 4 node geometries x
           4 epsilon values x 2 delta conventions (80 five-form checks,
           32 original-matrix negative witnesses, 3,840 positive pair minors).
  Suite 3: Exact finite 15-node SPD witnesses resolving sharpness of 16 on
           [0, 1/1000], [0, 1/100], [0, 1/20], [0, 2/25], and delta = 0 at 1/5.
  Suite 4: Exact 15x15 confluent crossover brackets at x_0 = 15 for
           delta = 1 (0.080709 < eps_* < 0.080710) and
           delta = 0 (0.255425 < eps_* < 0.255426).
  Suite 5: Exact odd n = 15 symbolic 33-monomial identity (zero S = r^-1 terms)
           and direct original-matrix replay across 6 node geometries x 3 eps
           at delta = 1 (18 negative witnesses, 1,890 positive pair minors).
  Suite 6: Unconditional continuum Bernstein certificate on [97/1000, 1/5] and
           [1/10, 1/5] for delta = 1 (all 120 exact rational Bernstein coeffs < 0)
           plus 14-node strict SPD witnesses proving sharp 15 on [97/1000, 1/5].
  Suite 7: Adversarial --negative <1|2|3> failure controls (must exit RC = 1).
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb == 0:
        fail("Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def icomb(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def eval_F(x, e, delta):
    a = e * e - Fraction(1)
    b = e + e * e
    d = e * e + e * e * e + Fraction(delta) * (e * e * e * e)
    D = x * x + b * x + d
    return fdiv(x * x * (x + a), D * D)


def build_K(xs, e, delta):
    fs = [eval_F(x, e, delta) for x in xs]
    n = len(xs)
    return [[fdiv(fs[i] + fs[j], xs[i] + xs[j]) for j in range(n)] for i in range(n)]


def build_H(xs, e, delta):
    a = e * e - Fraction(1)
    b = e + e * e
    d = e * e + e * e * e + Fraction(delta) * (e * e * e * e)
    g = [Fraction(1) + fdiv(a, x) for x in xs]
    h = [
        x + Fraction(2) * b + fdiv(b * b + Fraction(2) * d, x)
        + fdiv(Fraction(2) * b * d, x * x) + fdiv(d * d, x * x * x)
        for x in xs
    ]
    n = len(xs)
    return [[fdiv(g[i] * h[j] + g[j] * h[i], xs[i] + xs[j]) for j in range(n)] for i in range(n)]


def quad_form(M, w):
    n = len(w)
    tot = Fraction(0)
    for i in range(n):
        wi = w[i]
        row = M[i]
        s = Fraction(0)
        for j in range(n):
            s += row[j] * w[j]
        tot += wi * s
    return tot


def ldl_pivots(M):
    n = len(M)
    A = [row[:] for row in M]
    pivs = []
    for k in range(n):
        p = A[k][k]
        pivs.append(p)
        if p == 0:
            break
        for i in range(k + 1, n):
            fac = fdiv(A[i][k], p)
            for j in range(k + 1, n):
                A[i][j] = A[i][j] - fac * A[k][j]
    return pivs


def count_pos_pair_minors(K):
    n = len(K)
    cnt = 0
    for i in range(n):
        check(K[i][i] > 0, "Diagonal entry not strictly positive")
        for j in range(i + 1, n):
            minor = K[i][i] * K[j][j] - K[i][j] * K[i][j]
            check(minor > 0, "Pair principal minor not strictly positive")
            cnt += 1
    return cnt


def solve_cauchy(xs, rhs):
    n = len(xs)
    P = []
    for i in range(n):
        num = Fraction(1)
        den = Fraction(1)
        for k in range(n):
            num *= (xs[i] + xs[k])
            if k != i:
                den *= (xs[i] - xs[k])
        P.append(fdiv(num, den))
    res = []
    for i in range(n):
        s = Fraction(0)
        for j in range(n):
            s += fdiv(P[i] * P[j], xs[i] + xs[j]) * rhs[j]
        res.append(s)
    return res


def even_residue_weights(xs):
    n = len(xs)
    S = sum(xs, Fraction(0))
    r = fdiv(Fraction(1), S)
    w = []
    for i in range(n):
        prod = Fraction(1)
        for j in range(n):
            if j != i:
                prod *= fdiv(xs[i] + xs[j], xs[i] - xs[j])
        w.append(-(Fraction(1) - r * xs[i]) * prod)
    return w


def even_five_bounds(t0):
    A0 = Fraction(24, 25)
    u = Fraction(1, 256)
    b1 = Fraction(1) - A0 * t0 * (Fraction(1) - u)
    b0 = Fraction(1) - A0 * t0 + u
    bm1 = Fraction(1) - A0 * ((Fraction(4, 3) - Fraction(2) * u) * t0 - fdiv(Fraction(1), Fraction(12) * t0))
    bm2 = Fraction(2, 3) - A0 * (Fraction(1) - Fraction(2) * u) * t0 + fdiv(Fraction(1), Fraction(12) * t0 * t0)
    bm3 = (
        Fraction(1, 3)
        - (fdiv(Fraction(8) * A0, Fraction(15)) - fdiv(Fraction(4) * u, Fraction(3))) * t0
        + fdiv(u, Fraction(6) * t0)
        + fdiv(Fraction(1), Fraction(80) * t0 * t0 * t0)
    )
    return [b1, b0, bm1, bm2, bm3]


def suite_1_uniform_bounds_and_pair_safety(neg_mode):
    t0 = Fraction(1, 1) if neg_mode == 1 else Fraction(16, 15)
    bounds = even_five_bounds(t0)
    for idx, bval in enumerate(bounds):
        check(bval < 0, "Uniform bound index " + str(idx) + " failed strict negativity at t0=" + str(t0))

    expected_bounds = [
        Fraction(-1, 50),
        Fraction(-643, 32000),
        Fraction(-847, 3000),
        Fraction(-106019, 384000),
        Fraction(-72376717, 368640000),
    ]
    check(bounds == expected_bounds, "Uniform bounds at t0=16/15 mismatch exact values")

    # Shifted pair-safety polynomials U_bound(2 + X) and V_bound(2 + X)
    E = Fraction(1, 5)
    Bmax = E + E * E
    Dmax = E * E + E * E * E + E * E * E * E
    # U_bound(x) = -2 x^3 + 3 x^2 + (2 Dmax + Bmax) x at x = 2 + X
    cU0 = Fraction(-2) * 8 + Fraction(3) * 4 + (Fraction(2) * Dmax + Bmax) * 2
    cU1 = Fraction(-2) * 12 + Fraction(3) * 4 + (Fraction(2) * Dmax + Bmax)
    cU2 = Fraction(-2) * 6 + Fraction(3)
    cU3 = Fraction(-2)
    U_coeffs = [cU0, cU1, cU2, cU3]
    check(
        U_coeffs == [Fraction(-2076, 625), Fraction(-7288, 625), Fraction(-9, 1), Fraction(-2, 1)],
        "U_bound(2+X) coefficients mismatch",
    )
    for c in U_coeffs:
        check(c < 0, "U_bound coefficient not negative")

    # V_bound(x) = (1 - E^2) x^2 - Bmax x - 3 Dmax at x = 2 + X
    A0 = Fraction(1) - E * E
    cV0 = A0 * 4 - Bmax * 2 - Fraction(3) * Dmax
    cV1 = A0 * 4 - Bmax
    cV2 = A0
    V_coeffs = [cV0, cV1, cV2]
    check(
        V_coeffs == [Fraction(2007, 625), Fraction(18, 5), Fraction(24, 25)],
        "V_bound(2+X) coefficients mismatch",
    )
    for c in V_coeffs:
        check(c > 0, "V_bound coefficient not positive")

    # Structural pole-residue identity D(A) = 1 + e + delta*e^4 and c_0 = (1+e)^2
    id_checks = 0
    for e_num in [0, 1, 5, 10, 17, 20]:
        e = Fraction(e_num, 100)
        A = Fraction(1) - e * e
        b = e + e * e
        for delta in (0, 1):
            d = e * e + e * e * e + Fraction(delta) * (e * e * e * e)
            check(A * A + b * A + d == Fraction(1) + e + Fraction(delta) * (e * e * e * e), "D(A) identity mismatch")
            check(Fraction(2) * b + A == (Fraction(1) + e) * (Fraction(1) + e), "c0 identity mismatch")
            id_checks += 2
    return 5 + 4 + 3 + id_checks


def suite_2_even16_direct_replay():
    arrays = [
        [Fraction(2) + Fraction(13 * i, 15) for i in range(16)],
        [Fraction(15) - Fraction(i, 100000) for i in range(16)],
        [Fraction(2) + Fraction(13 * i * i, 225) for i in range(16)],
        [Fraction(2) + Fraction(i, 100000) for i in range(16)],
    ]
    eps_list = [Fraction(0), Fraction(1, 100), Fraction(1, 20), Fraction(1, 5)]
    form_checks = 0
    neg_witnesses = 0
    pair_minors = 0

    for xs in arrays:
        n = 16
        w = even_residue_weights(xs)
        S = sum(xs, Fraction(0))
        T = sum((fdiv(Fraction(1), x) for x in xs), Fraction(0))
        Q = sum((fdiv(Fraction(1), x * x * x) for x in xs), Fraction(0))
        R = sum((fdiv(Fraction(1), x * x * x * x * x) for x in xs), Fraction(0))
        r = fdiv(Fraction(1), S)
        # Verify sum w = 1 and sum x_i w_i = 0
        check(sum(w, Fraction(0)) == Fraction(1), "sum(w) != 1")
        check(sum((xs[i] * w[i] for i in range(n)), Fraction(0)) == Fraction(0), "sum(x*w) != 0")

        C = [[fdiv(Fraction(1), xs[i] + xs[j]) for j in range(n)] for i in range(n)]
        for e in eps_list:
            a = e * e - Fraction(1)
            b = e + e * e
            g = [Fraction(1) + fdiv(a, x) for x in xs]
            # Exact five-form predictions
            L1_pred = Fraction(1) + a * (T - r)
            L0_pred = a * T * T + T + r
            Lm1_pred = T * T + a * (fdiv(Fraction(4) * T * T * T - Q, Fraction(3)) - Fraction(2) * T * T * r + T * r * r)
            Lm2_pred = (
                fdiv(Q, Fraction(3)) + a * T * T * T * T - Fraction(2) * a * T * T * T * r
                + fdiv(Fraction(2) * T * T * T, Fraction(3)) + r * r * (a * T * T - T)
            )
            Lm3_pred = (
                fdiv(Fraction(2) * Q * T * (Fraction(1) + a * T), Fraction(3))
                - fdiv(a * R, Fraction(5))
                + fdiv(Fraction(8) * a * T * T * T * T * T, Fraction(15))
                + fdiv(T * T * T * T, Fraction(3))
                + r * r * (fdiv(a * Q, Fraction(3)) + fdiv(Fraction(2) * a * T * T * T, Fraction(3)) - T * T)
                - r * (fdiv(Fraction(2) * a * Q * T, Fraction(3)) + fdiv(Fraction(4) * a * T * T * T * T, Fraction(3)))
            )
            preds = {1: L1_pred, 0: L0_pred, -1: Lm1_pred, -2: Lm2_pred, -3: Lm3_pred}
            # Direct raw double-sum computation for L_k = 2 w^T diag(g) C diag(x^k) w
            direct_Ls = {}
            for k in (1, 0, -1, -2, -3):
                if k == 1:
                    xk = xs
                elif k == 0:
                    xk = [Fraction(1) for _ in xs]
                elif k == -1:
                    xk = [fdiv(Fraction(1), x) for x in xs]
                elif k == -2:
                    xk = [fdiv(Fraction(1), x * x) for x in xs]
                else:
                    xk = [fdiv(Fraction(1), x * x * x) for x in xs]
                val = Fraction(0)
                for i in range(n):
                    wi_gi = w[i] * g[i]
                    rowC = C[i]
                    s = Fraction(0)
                    for j in range(n):
                        s += rowC[j] * xk[j] * w[j]
                    val += wi_gi * s
                val *= Fraction(2)
                check(val == preds[k], "Five-form identity mismatch for k=" + str(k))
                check(val < 0, "Scalar form L_k not negative for k=" + str(k))
                direct_Ls[k] = val
                form_checks += 1

            for delta in (0, 1):
                d = e * e + e * e * e + Fraction(delta) * (e * e * e * e)
                K = build_K(xs, e, delta)
                pair_minors += count_pos_pair_minors(K)
                # Original-matrix negative vector Pw: P_i = D(x_i)^2 / x_i^3
                Pw = []
                for i in range(n):
                    D_i = xs[i] * xs[i] + b * xs[i] + d
                    P_i = fdiv(D_i * D_i, xs[i] * xs[i] * xs[i])
                    Pw.append(P_i * w[i])
                q_orig = quad_form(K, Pw)
                q_combo = (
                    direct_Ls[1]
                    + Fraction(2) * b * direct_Ls[0]
                    + (b * b + Fraction(2) * d) * direct_Ls[-1]
                    + Fraction(2) * b * d * direct_Ls[-2]
                    + d * d * direct_Ls[-3]
                )
                check(q_orig == q_combo, "Congruence identity (Pw)^T K (Pw) == sum L_k failed")
                check(q_orig < 0, "Original-matrix quadratic form not strictly negative")
                neg_witnesses += 1

    check(form_checks == 80, "Expected 80 five-form checks")
    check(neg_witnesses == 32, "Expected 32 negative witnesses")
    check(pair_minors == 3840, "Expected 3840 pair minors")
    return form_checks + neg_witnesses + pair_minors


def suite_3_finite_15node_spd_witnesses(neg_mode):
    # Explicit finite distinct 15-node SPD witnesses
    cases = [
        ("eps=1/1000 d=0", Fraction(1, 1000), 0, 1000000000),
        ("eps=1/1000 d=1", Fraction(1, 1000), 1, 1000000000),
        ("eps=1/100 d=0", Fraction(1, 100), 0, 10000000),
        ("eps=1/100 d=1", Fraction(1, 100), 1, 10000000),
        ("eps=1/20 d=0", Fraction(1, 20), 0, 100000),
        ("eps=1/20 d=1", Fraction(1, 20), 1, 100000),
        ("eps=2/25 d=0", Fraction(2, 25), 0, 10000000),
        ("eps=2/25 d=1", Fraction(2, 25), 1, 10000000),
        ("eps=1/5 d=0", Fraction(1, 5), 0, 10000000),
    ]
    if neg_mode == 2:
        # Adversarial control: claim 15-node SPD at eps = 1/5, delta = 1 (must fail!)
        cases.append(("ADVERSARIAL eps=1/5 d=1", Fraction(1, 5), 1, 10000000))

    total_pivs = 0
    for label, e, delta, step_den in cases:
        xs = [Fraction(15) - Fraction(i, step_den) for i in range(15)]
        K = build_K(xs, e, delta)
        pivs = ldl_pivots(K)
        check(len(pivs) == 15, "LDL terminated early on " + label)
        for idx, p in enumerate(pivs):
            check(p > 0, "Non-positive LDL pivot " + str(idx) + " on " + label)
            total_pivs += 1
    return total_pivs


def poly_mul_trunc(a, b, N):
    res = [Fraction(0)] * N
    for i in range(N):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(N - i):
            res[i + j] += ai * b[j]
    return res


def poly_inv_trunc(a, N):
    inv0 = fdiv(Fraction(1), a[0])
    res = [Fraction(0)] * N
    res[0] = inv0
    for k in range(1, N):
        s = Fraction(0)
        for j in range(1, k + 1):
            s += a[j] * res[k - j]
        res[k] = -s * inv0
    return res


def confluent_K_matrix(x0, e, delta, n):
    N = 2 * n
    a = e * e - Fraction(1)
    b = e + e * e
    d = e * e + e * e * e + Fraction(delta) * (e * e * e * e)
    p1 = [Fraction(0)] * N
    p1[0], p1[1], p1[2] = x0 * x0, Fraction(2) * x0, Fraction(1)
    p2 = [Fraction(0)] * N
    p2[0], p2[1] = x0 + a, Fraction(1)
    num = poly_mul_trunc(p1, p2, N)
    D = [Fraction(0)] * N
    D[0], D[1], D[2] = x0 * x0 + b * x0 + d, Fraction(2) * x0 + b, Fraction(1)
    D2 = poly_mul_trunc(D, D, N)
    F_ser = poly_mul_trunc(num, poly_inv_trunc(D2, N), N)
    two_x0 = Fraction(2) * x0
    inv_pows = [fdiv(Fraction(1), two_x0 ** (m + 1)) for m in range(2 * n + 2)]
    M = [[Fraction(0)] * n for _ in range(n)]
    for p in range(n):
        for q in range(n):
            val = Fraction(0)
            for r in range(p + 1):
                m = (p - r) + q
                sgn = Fraction(-1) if (m % 2 == 1) else Fraction(1)
                val += F_ser[r] * sgn * Fraction(icomb(m, q)) * inv_pows[m]
            for s in range(q + 1):
                m = p + (q - s)
                sgn = Fraction(-1) if (m % 2 == 1) else Fraction(1)
                val += F_ser[s] * sgn * Fraction(icomb(m, p)) * inv_pows[m]
            M[p][q] = val
    return M


def suite_4_confluent_crossover_brackets():
    checks = 0
    # delta = 1 bracket: 80709/1000000 (SPD) vs 80710/1000000 (14 pos, 1 neg)
    p_lo1 = ldl_pivots(confluent_K_matrix(Fraction(15), Fraction(80709, 1000000), 1, 15))
    check(len(p_lo1) == 15 and all(p > 0 for p in p_lo1), "delta=1 lower confluent bracket not SPD")
    p_hi1 = ldl_pivots(confluent_K_matrix(Fraction(15), Fraction(80710, 1000000), 1, 15))
    check(len(p_hi1) == 15 and all(p > 0 for p in p_hi1[:14]) and p_hi1[14] < 0, "delta=1 upper confluent bracket not indefinite")
    checks += 30

    # delta = 0 bracket: 255425/1000000 (SPD, > 1/5) vs 255426/1000000 (14 pos, 1 neg)
    p_lo0 = ldl_pivots(confluent_K_matrix(Fraction(15), Fraction(255425, 1000000), 0, 15))
    check(len(p_lo0) == 15 and all(p > 0 for p in p_lo0), "delta=0 lower confluent bracket not SPD")
    p_hi0 = ldl_pivots(confluent_K_matrix(Fraction(15), Fraction(255426, 1000000), 0, 15))
    check(len(p_hi0) == 15 and all(p > 0 for p in p_hi0[:14]) and p_hi0[14] < 0, "delta=0 upper confluent bracket not indefinite")
    checks += 30
    return checks


# Exact 6-variable symbolic polynomial arithmetic in (T, Q, R, U7, r, e)
def sp_add(A, B, scale=Fraction(1)):
    res = dict(A)
    for k, v in B.items():
        nv = res.get(k, Fraction(0)) + v * scale
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def sp_mul(A, B):
    res = {}
    for k1, v1 in A.items():
        for k2, v2 in B.items():
            k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2], k1[3] + k2[3], k1[4] + k2[4], k1[5] + k2[5])
            nv = res.get(k, Fraction(0)) + v1 * v2
            if nv == 0:
                res.pop(k, None)
            else:
                res[k] = nv
    return res


def sp_const(val):
    v = val if isinstance(val, Fraction) else Fraction(val)
    return {(0, 0, 0, 0, 0, 0): v} if v != 0 else {}


def build_odd15_symbolic_Q15_delta1():
    P_T = {(1, 0, 0, 0, 0, 0): Fraction(1)}
    P_Q = {(0, 1, 0, 0, 0, 0): Fraction(1)}
    P_R = {(0, 0, 1, 0, 0, 0): Fraction(1)}
    P_U = {(0, 0, 0, 1, 0, 0): Fraction(1)}
    P_r = {(0, 0, 0, 0, 1, 0): Fraction(1)}
    P_S = {(0, 0, 0, 0, -1, 0): Fraction(1)}
    P_e = {(0, 0, 0, 0, 0, 1): Fraction(1)}

    p_deriv = {
        0: sp_mul(sp_const(-2), P_T),
        2: sp_mul(sp_const(-2), P_Q),
        4: sp_mul(sp_const(-2), P_R),
        6: sp_mul(sp_const(-2), P_U),
    }
    c = [{} for _ in range(8)]
    c[0] = sp_const(1)
    for k in range(1, 8):
        s = {}
        for j, val in p_deriv.items():
            if k - 1 - j >= 0:
                s = sp_add(s, sp_mul(val, c[k - 1 - j]))
        c[k] = sp_mul(sp_const(Fraction(1, k)), s)

    e2 = sp_mul(P_e, P_e)
    e3 = sp_mul(e2, P_e)
    e4 = sp_mul(e3, P_e)
    P_a = sp_add(e2, sp_const(-1))
    P_b = sp_add(P_e, e2)
    P_d = sp_add(sp_add(e2, e3), e4)
    al = sp_mul(sp_const(3), e2)
    be = sp_mul(sp_const(-1), sp_mul(P_r, e2))

    def m_w(k):
        if k == -1:
            m1 = sp_mul(sp_const(2), sp_mul(P_S, P_S))
            m2 = sp_mul(sp_const(2), P_S)
            m3 = sp_add(sp_mul(sp_const(4), sp_mul(P_T, P_S)), sp_const(-2))
        elif k == 0:
            m1 = sp_mul(sp_const(2), P_S)
            m2 = sp_const(2)
            m3 = sp_mul(sp_const(2), P_T)
        else:
            j = k - 1
            m1 = sp_const(2) if j == 0 else sp_mul(sp_const((-1) ** j), c[j])
            m2 = sp_mul(sp_const((-1) ** (j + 1)), c[j + 1])
            m3 = sp_mul(sp_const((-1) ** (j + 1)), sp_add(c[j + 2], sp_mul(sp_const(2), sp_mul(P_T, c[j + 1]))))
        return sp_add(sp_add(m2, sp_mul(al, m3)), sp_mul(be, m1))

    Cw = {0: be, 1: sp_const(1), 2: al}
    Cxw = {0: m_w(0)}
    for pv, coeff in Cw.items():
        npv = pv - 1
        Cxw[npv] = sp_add(Cxw.get(npv, {}), coeff, Fraction(-1))
    Cvk = {1: Cxw, 0: Cw}
    cur = Cw
    for s in (1, 2, 3):
        nxt = {1: m_w(s)}
        for pv, coeff in cur.items():
            npv = pv + 1
            nxt[npv] = sp_add(nxt.get(npv, {}), coeff, Fraction(-1))
        Cvk[-s] = nxt
        cur = nxt

    Ls = {}
    for k in (1, 0, -1, -2, -3):
        tot = {}
        for pv, coeff in Cvk[k].items():
            term = sp_add(m_w(pv), sp_mul(P_a, m_w(pv + 1)))
            tot = sp_add(tot, sp_mul(coeff, term))
        Ls[k] = sp_mul(sp_const(2), tot)

    weights = {
        1: sp_const(1),
        0: sp_mul(sp_const(2), P_b),
        -1: sp_add(sp_mul(P_b, P_b), sp_mul(sp_const(2), P_d)),
        -2: sp_mul(sp_const(2), sp_mul(P_b, P_d)),
        -3: sp_mul(P_d, P_d),
    }
    total = {}
    for k, wt in weights.items():
        total = sp_add(total, sp_mul(wt, Ls[k]))
    return total


def eval_sp(P, T, Q, R, U, r, e):
    s = Fraction(0)
    for (pT, pQ, pR, pU, pr, pe), v in P.items():
        check(pr >= 0, "Negative exponent of r detected in Q15")
        s += v * (T ** pT) * (Q ** pQ) * (R ** pR) * (U ** pU) * (r ** pr) * (e ** pe)
    return s


def suite_5_odd15_symbolic_and_direct_replay(total_Q15):
    by_mon = {}
    for (pT, pQ, pR, pU, pr, pe), v in total_Q15.items():
        check(pr >= 0, "S = r^-1 failed to cancel identically")
        key = (pT, pQ, pR, pU, pr)
        if key not in by_mon:
            by_mon[key] = {}
        by_mon[key][pe] = by_mon[key].get(pe, Fraction(0)) + v
    check(len(by_mon) == 33, "Expected exactly 33 (T,Q,R,U,r) monomials in Q15")

    arrays = [
        [Fraction(15) - Fraction(i, 10000000) for i in range(15)],
        [Fraction(15) - Fraction(i, 1000) for i in range(15)],
        [Fraction(14) + Fraction(i, 14) for i in range(15)],
        [Fraction(2) + Fraction(13 * i, 14) for i in range(15)],
        [Fraction(2) + Fraction(13 * i * i, 196) for i in range(15)],
        [Fraction(2) + Fraction(i, 100000) for i in range(15)],
    ]
    eps_list = [Fraction(97, 1000), Fraction(1, 10), Fraction(1, 5)]
    checks = 1
    pair_minors = 0

    for xs in arrays:
        b1 = solve_cauchy(xs, [Fraction(1) for _ in xs])
        b2 = solve_cauchy(xs, [fdiv(Fraction(1), x) for x in xs])
        b3 = solve_cauchy(xs, [fdiv(Fraction(1), x * x) for x in xs])
        S = sum(xs, Fraction(0))
        T = sum((fdiv(Fraction(1), x) for x in xs), Fraction(0))
        Q = sum((fdiv(Fraction(1), x * x * x) for x in xs), Fraction(0))
        R = sum((fdiv(Fraction(1), x * x * x * x * x) for x in xs), Fraction(0))
        U = sum((fdiv(Fraction(1), x * x * x * x * x * x * x) for x in xs), Fraction(0))
        r = fdiv(Fraction(1), S)

        for e in eps_list:
            b = e + e * e
            d = e * e + e * e * e + e * e * e * e
            w = [b2[i] + Fraction(3) * e * e * b3[i] - r * e * e * b1[i] for i in range(15)]
            q_sym = eval_sp(total_Q15, T, Q, R, U, r, e)
            H = build_H(xs, e, 1)
            q_H = quad_form(H, w)
            check(q_sym == q_H, "Symbolic Q15 != w^T H w on n=15")

            K = build_K(xs, e, 1)
            pair_minors += count_pos_pair_minors(K)
            Pw = []
            for i in range(15):
                D_i = xs[i] * xs[i] + b * xs[i] + d
                Pw.append(fdiv(D_i * D_i, xs[i] * xs[i] * xs[i]) * w[i])
            q_K = quad_form(K, Pw)
            check(q_K == q_sym, "Original-matrix (Pw)^T K (Pw) != Q15 on n=15")
            check(q_K < 0, "Odd n=15 original-matrix quadratic form not strictly negative")
            checks += 3

    check(pair_minors == 1890, "Expected 1890 odd-15 pair minors")
    return checks + pair_minors, by_mon


def poly_e_to_bernstein(pe_dict, e0, e1, D):
    du = e1 - e0
    u_coeffs = [Fraction(0)] * (D + 1)
    for k, ck in pe_dict.items():
        for j in range(k + 1):
            u_coeffs[j] += ck * Fraction(icomb(k, j)) * (e0 ** (k - j)) * (du ** j)
    b_coeffs = [Fraction(0)] * (D + 1)
    for i in range(D + 1):
        for j in range(i + 1):
            b_coeffs[i] += u_coeffs[j] * Fraction(icomb(i, j), icomb(D, j))
    return b_coeffs


def p1_mul(A, B):
    res = [Fraction(0)] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            res[i + j] += a * b
    return res


def p1_pow(A, k):
    res = [Fraction(1)]
    for _ in range(k):
        res = p1_mul(res, A)
    return res


def certify_bernstein_interval(by_mon, e0, e1):
    D = 14
    T_X = [Fraction(1), Fraction(1)]
    Q_hi = [Fraction(1, 225), fdiv(Fraction(1, 8) - Fraction(1, 15 ** 3), Fraction(1, 2) - Fraction(1, 15))]
    Q_lo = [Fraction(1, 225), Fraction(1, 75)]
    R_hi = [Fraction(1, 15 ** 4), fdiv(Fraction(1, 32) - Fraction(1, 15 ** 5), Fraction(1, 2) - Fraction(1, 15))]
    R_lo = [Fraction(1, 15 ** 4), Fraction(5, 15 ** 4)]
    U_hi = [Fraction(1, 15 ** 6), fdiv(Fraction(1, 128) - Fraction(1, 15 ** 7), Fraction(1, 2) - Fraction(1, 15))]
    U_lo = [Fraction(1, 15 ** 6), Fraction(7, 15 ** 6)]
    r_hi = [Fraction(1, 225), Fraction(1, 225)]
    r_lo = [Fraction(1, 225)]

    X_bern = [[Fraction(0)] * (D + 1) for _ in range(8)]
    for (pT, pQ, pR, pU, pr), pe_dict in by_mon.items():
        bc = poly_e_to_bernstein(pe_dict, e0, e1, D)
        pX_hi = p1_mul(
            p1_pow(T_X, pT),
            p1_mul(p1_pow(Q_hi, pQ), p1_mul(p1_pow(R_hi, pR), p1_mul(p1_pow(U_hi, pU), p1_pow(r_hi, pr)))),
        )
        pX_lo = p1_mul(
            p1_pow(T_X, pT),
            p1_mul(p1_pow(Q_lo, pQ), p1_mul(p1_pow(R_lo, pR), p1_mul(p1_pow(U_lo, pU), p1_pow(r_lo, pr)))),
        )
        for i in range(D + 1):
            bi = bc[i]
            if bi > 0:
                for kx, vx in enumerate(pX_hi):
                    X_bern[kx][i] += bi * vx
            elif bi < 0:
                for kx, vx in enumerate(pX_lo):
                    X_bern[kx][i] += bi * vx

    cnt = 0
    max_per_X = []
    for kx in range(8):
        m = X_bern[kx][0]
        for i in range(D + 1):
            val = X_bern[kx][i]
            check(val < 0, "Bernstein coeff non-negative at X^" + str(kx) + " B_" + str(i) + " on [" + str(e0) + "," + str(e1) + "]")
            if val > m:
                m = val
            cnt += 1
        max_per_X.append(m)
    return cnt, max_per_X


def suite_6_continuum_reentrant_and_14node_spd(by_mon, neg_mode):
    e0 = Fraction(9, 100) if neg_mode == 3 else Fraction(97, 1000)
    cnt1, max1 = certify_bernstein_interval(by_mon, e0, Fraction(1, 5))
    cnt2, max2 = certify_bernstein_interval(by_mon, Fraction(1, 10), Fraction(1, 5))
    check(cnt1 == 120 and cnt2 == 120, "Expected 120 Bernstein coefficients per interval")

    # 14-node strict SPD witnesses proving sharp 15 on [97/1000, 1/5] for delta = 1
    xs14 = [Fraction(15) - Fraction(i, 1000000) for i in range(14)]
    piv_checks = 0
    for e in (Fraction(97, 1000), Fraction(1, 10), Fraction(3, 20), Fraction(1, 5)):
        K14 = build_K(xs14, e, 1)
        pivs = ldl_pivots(K14)
        check(len(pivs) == 14 and all(p > 0 for p in pivs), "14-node SPD witness failed at e=" + str(e))
        piv_checks += 14
    return cnt1 + cnt2 + piv_checks, max1[0], max2[0]


def parse_neg_mode(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 3 and argv[1] == "--negative":
        if argv[2] in ("1", "2", "3"):
            return int(argv[2])
    fail("Usage: verify_sharp_pair_blind_obstruction_phase_diagram.py [--negative 1|2|3]")


def main():
    neg_mode = parse_neg_mode(sys.argv)
    c1 = suite_1_uniform_bounds_and_pair_safety(neg_mode)
    c2 = suite_2_even16_direct_replay()
    c3 = suite_3_finite_15node_spd_witnesses(neg_mode)
    c4 = suite_4_confluent_crossover_brackets()
    total_Q15 = build_odd15_symbolic_Q15_delta1()
    c5, by_mon = suite_5_odd15_symbolic_and_direct_replay(total_Q15)
    c6, max_b0_97, max_b0_10 = suite_6_continuum_reentrant_and_14node_spd(by_mon, neg_mode)
    total = c1 + c2 + c3 + c4 + c5 + c6

    sys.stdout.write("SUITE_1_BOUNDS_PAIR_SAFETY_STRUCTURAL: " + str(c1) + " PASS\n")
    sys.stdout.write("SUITE_2_EVEN16_DIRECT_REPLAY: " + str(c2) + " PASS (80 forms, 32 witnesses, 3840 pair minors)\n")
    sys.stdout.write("SUITE_3_FINITE_15NODE_SPD_WITNESSES: " + str(c3) + " PASS (9x15 positive LDL pivots; [0,1/1000],[0,1/100],[0,1/20],[0,2/25],d=0@1/5)\n")
    sys.stdout.write("SUITE_4_CONFLUENT_CROSSOVER_BRACKETS: " + str(c4) + " PASS (d=1:(0.080709,0.080710), d=0:(0.255425,0.255426))\n")
    sys.stdout.write("SUITE_5_ODD15_SYMBOLIC_AND_DIRECT: " + str(c5) + " PASS (33 monomials, 18 witnesses, 1890 pair minors)\n")
    sys.stdout.write("SUITE_6_CONTINUUM_REENTRANT_SHARP15: " + str(c6) + " PASS (240/240 Bernstein coeffs < 0; 4x14 SPD pivots)\n")
    sys.stdout.write("MAX_X0_BERNSTEIN_0.097_0.200_SIGN: NEG (" + str(max_b0_97.numerator < 0) + ")\n")
    sys.stdout.write("MAX_X0_BERNSTEIN_0.100_0.200_SIGN: NEG (" + str(max_b0_10.numerator < 0) + ")\n")
    sys.stdout.write("TOTAL_EXACT_CHECKS: " + str(total) + " / " + str(total) + " PASS\n")


if __name__ == "__main__":
    main()
