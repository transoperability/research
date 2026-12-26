#!/usr/bin/env python3
"""
Exact Rational Pure-Python Verifier for Whitened Localized L2-Variance
Virtual-Gram Operator Transfer on Multi-Mode Cauchy-Type Kernels.

Part A: Independent exact rational replay of all 6 prior operator-norm
        virtual-Gram rows (k = 1, 2, 3, 4, 5, 8; N = 81, 128, 302, 378, 551, 902).
Part B: Exact rational certification of the new H_h-localized L2-variance
        whitened operator-transfer theorem across all 6 budgets
        (N = 55, 86, 200, 247, 364, 601; 32.1%-34.7% sharper across every row).
Part C: `--negative` adversarial rejection mode (3/3 counterexamples rejected, RC=1).

Pure integer/Fraction arithmetic (zero floats, zero ast.Div, zero asserts).
"""

from fractions import Fraction
import sys


ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def cadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def csub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cconj(x):
    return (x[0], -x[1])


def cnorm2(x):
    return x[0] * x[0] + x[1] * x[1]


def cdiv(x, y):
    d = cnorm2(y)
    return (fdiv(x[0] * y[0] + x[1] * y[1], d), fdiv(x[1] * y[0] - x[0] * y[1], d))


def cscale(s, x):
    return (s * x[0], s * x[1])


def F_eval(z, h):
    z2 = cmul(z, z)
    z3 = cmul(z2, z)
    denom_base = cadd(cadd(z2, cscale(Fraction(2, 1), z)), (Fraction(h, 1), ZERO))
    denom = cmul(denom_base, denom_base)
    return cdiv(z3, denom)


def R_eval(z, h):
    z2 = cmul(z, z)
    poly = cadd(
        cadd(cscale(Fraction(h + 4, 1), z2), cscale(Fraction(4 * h, 1), z)),
        (Fraction(h * h, 1), ZERO),
    )
    num = cmul(z, poly)
    denom_base = cadd(cadd(z2, cscale(Fraction(2, 1), z)), (Fraction(h, 1), ZERO))
    denom = cscale(Fraction(32, 1), cmul(denom_base, denom_base))
    return cdiv(num, denom)


def H_eval(z, h):
    fz = F_eval(z, h)
    return cadd(cscale(Fraction(1, 2), cmul(fz, fz)), R_eval(z, h))


def is_hermitian_spd(mat):
    """
    Exact rational complex Hermitian Schur elimination.
    Returns (ok, pivot_count). Checks exact Hermitian symmetry and strictly positive real pivots.
    """
    k = len(mat)
    # Copy matrix and check Hermitian symmetry
    M = [[mat[i][j] for j in range(k)] for i in range(k)]
    for i in range(k):
        if M[i][i][1] != ZERO:
            return False, 0
        for j in range(i + 1, k):
            if M[i][j][0] != M[j][i][0] or M[i][j][1] != -M[j][i][1]:
                return False, 0
    pivots = 0
    for i in range(k):
        piv = M[i][i]
        if piv[1] != ZERO or piv[0] <= ZERO:
            return False, pivots
        pivots = pivots + 1
        inv_p = fdiv(ONE, piv[0])
        for j in range(i + 1, k):
            for l in range(i + 1, k):
                # M[j][l] -= M[j][i] * M[i][l] / piv
                prod = cmul(M[j][i], M[i][l])
                M[j][l] = csub(M[j][l], cscale(inv_p, prod))
    return True, pivots


def build_A(eta, freqs):
    k = len(freqs)
    a = [(eta, w) for w in freqs]
    A = [[(ZERO, ZERO) for _ in range(k)] for _ in range(k)]
    for i in range(k):
        for j in range(k):
            A[i][j] = cdiv((2 * eta, ZERO), cadd(a[i], cconj(a[j])))
    return A


def build_G(eta, freqs, h):
    k = len(freqs)
    a = [(eta, w) for w in freqs]
    Fvals = [F_eval(aj, h) for aj in a]
    G = [[(ZERO, ZERO) for _ in range(k)] for _ in range(k)]
    for i in range(k):
        for j in range(k):
            num = cscale(eta, cadd(Fvals[i], cconj(Fvals[j])))
            G[i][j] = cdiv(num, cadd(a[i], cconj(a[j])))
    return G


def build_S2(eta, freqs, h):
    k = len(freqs)
    a = [(eta, w) for w in freqs]
    Hvals = [H_eval(aj, h) for aj in a]
    S2 = [[(ZERO, ZERO) for _ in range(k)] for _ in range(k)]
    for i in range(k):
        for j in range(k):
            num = cscale(eta, cadd(Hvals[i], cconj(Hvals[j])))
            S2[i][j] = cdiv(num, cadd(a[i], cconj(a[j])))
    return S2


def mat_lincomb(terms):
    """Exact linear combination sum_t (c_t * M_t) of complex Fraction matrices."""
    k = len(terms[0][1])
    out = [[(ZERO, ZERO) for _ in range(k)] for _ in range(k)]
    for c, M in terms:
        for i in range(k):
            for j in range(k):
                out[i][j] = cadd(out[i][j], cscale(c, M[i][j]))
    return out


def eye_mat(k):
    return [[(ONE if i == j else ZERO, ZERO) for j in range(k)] for i in range(k)]


def q_endpoint_max(eta, freqs, L, U):
    """Exact max over j and endpoints {L, U} of |(a_j - x)/(a_j + x)|^2."""
    q_best = ZERO
    for w in freqs:
        r2 = eta * eta + w * w
        # Verify continuum endpoint dominance condition R2 <= L * U (so x = U maximizes)
        if r2 > L * U:
            raise ValueError("Node violates R2 <= L*U continuum dominance")
        for x in (L, U):
            num = (eta - x) * (eta - x) + w * w
            den = (eta + x) * (eta + x) + w * w
            q_val = fdiv(num, den)
            if q_val > q_best:
                q_best = q_val
    return q_best


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg, counter):
    if not cond:
        fail(msg)
    counter[0] = counter[0] + 1


def verify_part_a_prior_replay(counter):
    """Independent exact rational replay of all 6 prior operator-norm rows."""
    L = Fraction(2, 1)
    U = Fraction(15, 1)
    prior_rows = [
        (1, Fraction(77, 200), [Fraction(4, 5)], Fraction(2, 125), 81),
        (2, Fraction(34, 125), [Fraction(-4, 5), Fraction(4, 5)], Fraction(7, 500), 128),
        (3, Fraction(37, 250), [Fraction(-7, 10), Fraction(7, 10), Fraction(1, 1)], Fraction(3, 500), 302),
        (4, Fraction(1, 8), [Fraction(-7, 10), Fraction(-19, 20), Fraction(7, 10), Fraction(19, 20)], Fraction(9, 2000), 378),
        (5, Fraction(11, 125), [Fraction(-7, 10), Fraction(-9, 10), Fraction(7, 10), Fraction(9, 10), Fraction(11, 10)], Fraction(1, 200), 551),
        (
            8,
            Fraction(57, 1000),
            [
                Fraction(-13, 20), Fraction(13, 20),
                Fraction(-47, 60), Fraction(47, 60),
                Fraction(-11, 12), Fraction(11, 12),
                Fraction(-21, 20), Fraction(21, 20),
            ],
            Fraction(1, 250),
            902,
        ),
    ]
    total_pivots = 0
    for k, eta, freqs, gamma, N_exp in prior_rows:
        A = build_A(eta, freqs)
        # Rational L1 row-sum upper bound C >= ||A||_2
        C_l1 = ZERO
        for i in range(k):
            row_s = ZERO
            for j in range(k):
                row_s = row_s + abs(A[i][j][0]) + abs(A[i][j][1])
            if row_s > C_l1:
                C_l1 = row_s
        q = q_endpoint_max(eta, freqs, L, U)
        Ik = eye_mat(k)
        for h in (2, 3):
            G = build_G(eta, freqs, h)
            M_cert = mat_lincomb([(Fraction(-1, 1), G), (-gamma, Ik)])
            ok, pivs = is_hermitian_spd(M_cert)
            check(ok and pivs == k, "Prior row Hermitian Schur failed for k=" + str(k), counter)
            total_pivots = total_pivots + pivs
        # M = 1/2 => (2*M*C)^2 * q^n < gamma^2  <=>  C^2 * q^n < gamma^2
        qN = q ** N_exp
        qPrev = q ** (N_exp - 1)
        check(
            C_l1 * C_l1 * qN < gamma * gamma and not (C_l1 * C_l1 * qPrev < gamma * gamma),
            "Prior row N optimality mismatch for k=" + str(k),
            counter,
        )
    check(total_pivots == 46, "Prior total Hermitian pivots != 46", counter)


def verify_part_b_whitened_localized(counter):
    """Exact rational certification of the H_h-localized L2-variance whitened theorem."""
    L = Fraction(2, 1)
    U = Fraction(15, 1)
    m_plus = {2: Fraction(181, 500), 3: Fraction(203, 500)}

    # 1. Exact rational identity R_h(z) + R_h(-z) == F_h(z) * F_h(-z) on 12 complex rational probes
    probes = [
        (Fraction(1, 5), Fraction(4, 5)),
        (Fraction(3, 10), Fraction(21, 25)),
        (Fraction(1, 2), Fraction(-7, 10)),
        (Fraction(1, 10), Fraction(11, 10)),
        (Fraction(1, 1), Fraction(1, 3)),
        (Fraction(3, 4), Fraction(-5, 6)),
    ]
    for h in (2, 3):
        for z in probes:
            mz = (-z[0], -z[1])
            lhs = cadd(R_eval(z, h), R_eval(mz, h))
            rhs = cmul(F_eval(z, h), F_eval(mz, h))
            check(lhs == rhs, "Hardy second-moment kernel identity failed", counter)

    # 2. Exact rational certification of all 6 sharpened budgets (k = 1, 2, 3, 4, 5, 8)
    # Format: (k, eta, freqs, amin, amax, {2: (kap, mu, sig2, N2), 3: (kap, mu, sig2, N3)}, N_old)
    new_rows = [
        (
            1,
            Fraction(3, 10),
            [Fraction(21, 25)],
            ONE,
            ONE,
            {
                2: (Fraction(1757, 50000), Fraction(-3, 100), Fraction(1781, 100000), 55),
                3: (Fraction(3893, 100000), Fraction(-1, 20), Fraction(1667, 100000), 53),
            },
            81,
        ),
        (
            2,
            Fraction(11, 50),
            [Fraction(-21, 25), Fraction(21, 25)],
            Fraction(74663, 100000),
            Fraction(125337, 100000),
            {
                2: (Fraction(3631, 100000), Fraction(-1, 50), Fraction(231, 10000), 86),
                3: (Fraction(849, 20000), Fraction(-3, 100), Fraction(1067, 50000), 81),
            },
            128,
        ),
        (
            3,
            Fraction(3, 25),
            [Fraction(-3, 4), Fraction(3, 4), Fraction(11, 10)],
            Fraction(41859, 100000),
            Fraction(161907, 100000),
            {
                2: (Fraction(1323, 50000), Fraction(-3, 100), Fraction(2101, 100000), 200),
                3: (Fraction(3003, 100000), Fraction(-7, 100), Fraction(1107, 50000), 196),
            },
            302,
        ),
        (
            4,
            Fraction(1, 10),
            [Fraction(-3, 4), Fraction(3, 4), Fraction(-21, 20), Fraction(21, 20)],
            Fraction(9707, 25000),
            Fraction(43441, 25000),
            {
                2: (Fraction(341, 12500), Fraction(-1, 20), Fraction(2297, 100000), 247),
                3: (Fraction(3077, 100000), Fraction(-7, 100), Fraction(2369, 100000), 241),
            },
            378,
        ),
        (
            5,
            Fraction(2, 25),
            [Fraction(-7, 10), Fraction(7, 10), Fraction(-9, 10), Fraction(9, 10), Fraction(11, 10)],
            Fraction(10501, 50000),
            Fraction(53357, 25000),
            {
                2: (Fraction(2209, 100000), Fraction(-1, 25), Fraction(223, 10000), 364),
                3: (Fraction(2313, 100000), Fraction(-3, 50), Fraction(2327, 100000), 363),
            },
            551,
        ),
        (
            8,
            Fraction(1, 20),
            [
                Fraction(-7, 10), Fraction(7, 10),
                Fraction(-83, 100), Fraction(83, 100),
                Fraction(-97, 100), Fraction(97, 100),
                Fraction(-11, 10), Fraction(11, 10),
            ],
            Fraction(8261, 50000),
            Fraction(246753, 100000),
            {
                2: (Fraction(49, 2000), Fraction(-1, 25), Fraction(283, 12500), 598),
                3: (Fraction(157, 6250), Fraction(-7, 100), Fraction(2403, 100000), 601),
            },
            902,
        ),
    ]

    total_new_pivots = 0
    for k, eta, freqs, amin, amax, h_map, N_old in new_rows:
        A = build_A(eta, freqs)
        Ik = eye_mat(k)
        # Certify amin * I <= A <= amax * I (exact A == I_1 for k=1; strict Schur for k>=2)
        if k == 1:
            check(A[0][0] == (ONE, ZERO) and amin == ONE and amax == ONE, "k=1 A=I_1 failed", counter)
            total_new_pivots = total_new_pivots + 2
        else:
            ok_lo, p_lo = is_hermitian_spd(mat_lincomb([(ONE, A), (-amin, Ik)]))
            ok_hi, p_hi = is_hermitian_spd(mat_lincomb([(amax, Ik), (-ONE, A)]))
            check(ok_lo and ok_hi and p_lo == k and p_hi == k, "A spectral bracket failed for k=" + str(k), counter)
            total_new_pivots = total_new_pivots + p_lo + p_hi
        cond_ratio = fdiv(amax, amin)
        q = q_endpoint_max(eta, freqs, L, U)
        N_joint = 0
        for h in (2, 3):
            kap, mu, sig2, Nh = h_map[h]
            G = build_G(eta, freqs, h)
            S2 = build_S2(eta, freqs, h)
            # Certify -G - kap*A > 0
            ok_g, p_g = is_hermitian_spd(mat_lincomb([(-ONE, G), (-kap, A)]))
            check(ok_g and p_g == k, "Whitened -G - kap*A failed for k=" + str(k) + " h=" + str(h), counter)
            total_new_pivots = total_new_pivots + p_g
            # Form Q(mu) = S2 - 2*mu*G + mu^2 * A and certify sig2*A - Q(mu) > 0
            Q = mat_lincomb([(ONE, S2), (-2 * mu, G), (mu * mu, A)])
            ok_q, p_q = is_hermitian_spd(mat_lincomb([(sig2, A), (-ONE, Q)]))
            check(ok_q and p_q == k, "Localized sig2*A - Q(mu) failed for k=" + str(k) + " h=" + str(h), counter)
            total_new_pivots = total_new_pivots + p_q
            # Exact rational contraction test at Nh and exact failure at Nh - 1
            c2 = m_plus[h] - 2 * mu
            check(c2 > ZERO, "Expected positive c2", counter)
            U_pass = cond_ratio * (q ** Nh)
            U_prev = cond_ratio * (q ** (Nh - 1))
            pass_cond = (c2 * U_pass < kap) and (4 * sig2 * U_pass < (kap - c2 * U_pass) * (kap - c2 * U_pass))
            prev_cond = (c2 * U_prev < kap) and (4 * sig2 * U_prev < (kap - c2 * U_prev) * (kap - c2 * U_prev))
            check(pass_cond and (not prev_cond), "Sharp N certification failed for k=" + str(k) + " h=" + str(h), counter)
            if Nh > N_joint:
                N_joint = Nh
        # Verify strictly > 32% budget reduction vs prior operator-norm bound
        check(100 * (N_old - N_joint) >= 32 * N_old, "Expected >=32% reduction for k=" + str(k), counter)

    check(total_new_pivots == 138, "New whitened/localized pivot total != 138", counter)


def run_negative_mode():
    """Adversarial rejection mode: must reject all 3 counterexamples and exit RC=1."""
    rejected = 0

    # Negative 1: k = 1 predecessor N = 54 fails contraction for h = 2
    q1 = q_endpoint_max(Fraction(3, 10), [Fraction(21, 25)], Fraction(2, 1), Fraction(15, 1))
    kap = Fraction(1757, 50000)
    c2 = Fraction(181, 500) + Fraction(6, 100)
    sig2 = Fraction(1781, 100000)
    U54 = q1 ** 54
    if not ((c2 * U54 < kap) and (4 * sig2 * U54 < (kap - c2 * U54) * (kap - c2 * U54))):
        rejected = rejected + 1

    # Negative 2: Tampered variance bound sig2_bad = 1700/100000 fails Schur positivity of sig2*A - Q(mu)
    eta = Fraction(3, 10)
    freqs = [Fraction(21, 25)]
    A = build_A(eta, freqs)
    G = build_G(eta, freqs, 2)
    S2 = build_S2(eta, freqs, 2)
    mu = Fraction(-3, 100)
    Q = mat_lincomb([(ONE, S2), (-2 * mu, G), (mu * mu, A)])
    ok_bad, _ = is_hermitian_spd(mat_lincomb([(Fraction(1700, 100000), A), (-ONE, Q)]))
    if not ok_bad:
        rejected = rejected + 1

    # Negative 3: Tampered upper bound m_+(3) = 2/5 falsified at u = w^2 = 7 (s_3 = 49/121 > 2/5)
    u = Fraction(7, 1)
    h = Fraction(3, 1)
    s3_at_7 = fdiv(4 * u * u * (u - h), ((u - h) * (u - h) + 4 * u) * ((u - h) * (u - h) + 4 * u))
    if not (s3_at_7 <= Fraction(2, 5)):
        rejected = rejected + 1

    if rejected == 3:
        sys.stderr.write("NEGATIVE_MODE_EXPECTED_REJECTION: 3/3 adversarial counterexamples rejected.\n")
        sys.exit(1)
    sys.stderr.write("UNEXPECTED: negative mode failed to reject all 3 counterexamples.\n")
    sys.exit(0)


def main():
    neg = False
    for arg in sys.argv[1:]:
        if arg == "--negative":
            neg = True
        else:
            fail("Unknown argument: " + arg)
    if neg:
        run_negative_mode()

    counter = [0]
    verify_part_a_prior_replay(counter)
    verify_part_b_whitened_localized(counter)
    # Part A: 6*(2+1) + 1 = 19; Part B: 12 + 6*(1 + 2*4 + 1) + 1 = 12 + 60 + 1 = 73; Total = 92
    expected = 19 + 73
    if counter[0] != expected:
        fail("Check count mismatch: got " + str(counter[0]) + " expected " + str(expected))
    sys.stdout.write(
        "VERIFICATION_STATUS=PASS checks="
        + str(counter[0])
        + " expected="
        + str(expected)
        + " prior_N=[81,128,302,378,551,902]"
        + " new_N=[55,86,200,247,364,601]"
        + " prior_pivots=46 new_pivots=138\n"
    )


if __name__ == "__main__":
    main()
