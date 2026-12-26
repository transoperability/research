#!/usr/bin/env python3
"""
Exact rational verifier for:
  "Exact Quartic Factorization and Z[1/2]-Integrality of the Galois-Invariant
   Half of the Odd-Cycle Luce-Mixture Laurent Tower"

Certifies unconditionally (via exact polynomial arithmetic in Z[r, a, b, t]
and Z[X, t]) and to order N = 30 (0 <= k <= 29) in Q[[t]]/(t^30) and
Q(sqrt(6))[[t]]/(t^30):
  (1) Exact symbolic reduction of F(r, a, b, t) modulo (a^2 - (4r^2-2t), b^2 - (4-2t)):
        F = 64*(t - r^2)*(t - 1)*((r^4 - 2*(t+1)*r^2 + t^2) - r^2*a*b),
      and squaring yields the monic quartic
        Q(X, t) = X^4 + (4t - 20)*X^3 + (2t^2 + 16t + 4)*X^2 - 4t^2*(t+1)*X + t^4.
  (2) Exact 4-line Hensel recursion producing Q(X, t) = Q0(X, t)*Q1(X, t) mod t^30
      with Q0 = X^2 + p0(t)*X + r0(t), Q1 = X^2 - P(t)*X + R(t), verifying
      exact identity for all 0 <= j <= 4, 0 <= k < 30 and pure power-of-2
      denominators (membership in Z[1/2]) for every coefficient.
  (3) Exact term-by-term match against the independent Q(sqrt(6))[[t]]/(t^30)
      Laurent tower solution (r, a, b) of F(r, a, b, t) == 0 mod t^30:
        - r^(a)(t) = sqrt((P - 2*rho)/4) in Z[1/2][[t]]  (0 <= k < 30);
        - c^(a)(t) = P(t)/2 in Z[1/2][[t]]               (0 <= k < 30);
        - -r(t)*rbar(t) = rho(t) = sqrt(R(t)) in Z[1/2][[t]] (0 <= k < 30);
        - 6*(r^(b)(t))^2 = S(t) = (P + 2*rho)/4 in Z[1/2][[t]] (0 <= k < 30);
        - r_k^(b) in Z[1/6] and 3^k * r_k^(b) in Z[1/2]  (0 <= k < 30).
  (4) Reports exact 3-adic and 2-adic valuation tables for 0 <= k < 30.

Zero floating-point operations, zero assertions, zero filesystem writes.
Standard library only: fractions, sys. Python 3.9+.
"""

from fractions import Fraction
import sys


def is_pow2(n):
    n = abs(n)
    return n > 0 and (n & (n - 1)) == 0


def is_in_z_half(q):
    return is_pow2(q.denominator)


def is_in_z_sixth(q):
    d = q.denominator
    while d % 2 == 0:
        d //= 2
    while d % 3 == 0:
        d //= 3
    return d == 1


def v_p(q, p):
    if q == 0:
        return None
    n, d = abs(q.numerator), q.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


# ---------------------------------------------------------------------------
# Part 1: Exact symbolic polynomial arithmetic in Z[X, t] and Z[r, t]
# ---------------------------------------------------------------------------
def bpoly_add(p, q, sgn=1):
    res = dict(p)
    for k, val in q.items():
        nv = res.get(k, 0) + sgn * val
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def bpoly_mul(p, q):
    res = {}
    for (i1, j1), c1 in p.items():
        for (i2, j2), c2 in q.items():
            k = (i1 + i2, j1 + j2)
            nv = res.get(k, 0) + c1 * c2
            if nv == 0:
                res.pop(k, None)
            else:
                res[k] = nv
    return res


def bpoly_const(c):
    return {(0, 0): c} if c != 0 else {}


def qpoly_mul_mod_t(p, q, N):
    res = [Fraction(0)] * N
    for i in range(N):
        if p[i] == 0:
            continue
        for j in range(N - i):
            if q[j] == 0:
                continue
            res[i + j] += p[i] * q[j]
    return res


# ---------------------------------------------------------------------------
# Part 2: Exact Q(sqrt(6)) arithmetic for independent Laurent tower
# ---------------------------------------------------------------------------
ZERO_Q = (Fraction(0), Fraction(0))
ONE_Q = (Fraction(1), Fraction(0))


def qadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def qsub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def qmul(u, v):
    return (u[0] * v[0] + 6 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def qinv(u):
    d = u[0] * u[0] - 6 * u[1] * u[1]
    return (u[0] / d, -u[1] / d)


def qpmul(p, q, m):
    res = [ZERO_Q] * m
    for i in range(m):
        if p[i] == ZERO_Q:
            continue
        for j in range(m - i):
            if q[j] == ZERO_Q:
                continue
            res[i + j] = qadd(res[i + j], qmul(p[i], q[j]))
    return res


def qpmul_k(p, q, k):
    s = ZERO_Q
    for i in range(k + 1):
        s = qadd(s, qmul(p[i], q[k - i]))
    return s


def compute_tower(N):
    r = [(Fraction(2), Fraction(1))] + [ZERO_Q] * (N - 1)
    a = [(Fraction(4), Fraction(2))] + [ZERO_Q] * (N - 1)
    b = [(Fraction(2), Fraction(0))] + [ZERO_Q] * (N - 1)
    for k in range(1, N):
        s = ZERO_Q
        for i in range(1, k):
            s = qadd(s, qmul(b[i], b[k - i]))
        rhs = (Fraction(-2), Fraction(0)) if k == 1 else ZERO_Q
        b[k] = qmul(qsub(rhs, s), (Fraction(1, 4), Fraction(0)))

    def eval_F_k(r_arr, a_arr, b_arr, k):
        m = k + 1
        r2 = qpmul(r_arr, r_arr, m)
        a2 = qpmul(a_arr, a_arr, m)
        ab = qpmul(a_arr, b_arr, m)
        a2b = qpmul(a2, b_arr, m)
        T1 = [(2 * r2[i][0], 2 * r2[i][1]) for i in range(m)]
        T1[0] = qadd(T1[0], (Fraction(2), Fraction(0)))
        if m > 1:
            T1[1] = qsub(T1[1], (Fraction(2), Fraction(0)))
        T2 = list(a2b)
        for i in range(m - 1):
            tmp = qadd((2 * a_arr[i][0], 2 * a_arr[i][1]), b_arr[i])
            T2[i + 1] = qadd(T2[i + 1], (2 * tmp[0], 2 * tmp[1]))
        T3 = [(4 * r2[i][0], 4 * r2[i][1]) for i in range(m)]
        T4 = [qadd(a2[i], (2 * ab[i][0], 2 * ab[i][1])) for i in range(m)]
        if m > 1:
            T4[1] = qadd(T4[1], (Fraction(2), Fraction(0)))
        return qsub(
            qpmul_k(T1, qpmul(T2, T2, m), k),
            qpmul_k(T3, qpmul(T4, T4, m), k),
        )

    inv_2a0 = qinv((Fraction(8), Fraction(4)))
    for k in range(1, N):
        sa = ZERO_Q
        for i in range(1, k):
            sa = qadd(sa, qmul(a[i], a[k - i]))

        def set_rk(val):
            r[k] = val
            sr = ZERO_Q
            for i in range(k + 1):
                sr = qadd(sr, qmul(r[i], r[k - i]))
            rhs = (4 * sr[0], 4 * sr[1])
            if k == 1:
                rhs = qsub(rhs, (Fraction(2), Fraction(0)))
            a[k] = qmul(qsub(rhs, sa), inv_2a0)

        set_rk(ZERO_Q)
        f0 = eval_F_k(r, a, b, k)
        set_rk(ONE_Q)
        f1 = eval_F_k(r, a, b, k)
        set_rk(qmul(qsub(ZERO_Q, f0), qinv(qsub(f1, f0))))

    c = qpmul(r, r, N)
    return r, a, b, c


def main():
    passed = 0
    total = 0

    def check(label, cond):
        nonlocal passed, total
        total += 1
        if cond:
            passed += 1
        else:
            print("FAIL:", label)

    # -----------------------------------------------------------------------
    # 1. Exact symbolic reduction of F(r, a, b, t) -> Q(X, t)
    # -----------------------------------------------------------------------
    X = {(1, 0): 1}
    t = {(0, 1): 1}
    a2 = bpoly_add(bpoly_mul(bpoly_const(4), X), bpoly_mul(bpoly_const(2), t), -1)
    b2 = bpoly_add(bpoly_const(4), bpoly_mul(bpoly_const(2), t), -1)

    # F = 16 * [2*(X + 1 - t)*(t*a + X*b)^2 - X*(2*X + a*b)^2] = A_part + B_part * a*b
    X1t = bpoly_add(bpoly_add(X, bpoly_const(1)), t, -1)
    t2 = bpoly_mul(t, t)
    X2 = bpoly_mul(X, X)
    A_part = bpoly_mul(
        bpoly_const(16),
        bpoly_add(
            bpoly_mul(
                bpoly_mul(bpoly_const(2), X1t),
                bpoly_add(bpoly_mul(t2, a2), bpoly_mul(X2, b2)),
            ),
            bpoly_mul(X, bpoly_add(bpoly_mul(bpoly_const(4), X2), bpoly_mul(a2, b2))),
            -1,
        ),
    )
    B_part = bpoly_mul(
        bpoly_const(16),
        bpoly_add(
            bpoly_mul(bpoly_mul(bpoly_const(4), X1t), bpoly_mul(t, X)),
            bpoly_mul(bpoly_const(4), X2),
            -1,
        ),
    )

    fac = bpoly_mul(
        bpoly_const(64),
        bpoly_mul(bpoly_add(t, X, -1), bpoly_add(t, bpoly_const(1), -1)),
    )
    L_poly = bpoly_add(
        bpoly_add(X2, bpoly_mul(bpoly_const(2), bpoly_mul(bpoly_add(t, bpoly_const(1)), X)), -1),
        t2,
    )
    check("symbolic_F_A_part", A_part == bpoly_mul(fac, L_poly))
    check("symbolic_F_B_part", B_part == bpoly_mul(fac, bpoly_mul(bpoly_const(-1), X)))

    Q_expected = bpoly_add(
        bpoly_add(
            bpoly_add(
                bpoly_add(
                    bpoly_mul(X2, X2),
                    bpoly_mul(bpoly_add(bpoly_mul(bpoly_const(4), t), bpoly_const(20), -1), bpoly_mul(X2, X)),
                ),
                bpoly_mul(
                    bpoly_add(bpoly_add(bpoly_mul(bpoly_const(2), t2), bpoly_mul(bpoly_const(16), t)), bpoly_const(4)),
                    X2,
                ),
            ),
            bpoly_mul(bpoly_const(-4), bpoly_mul(t2, bpoly_mul(bpoly_add(t, bpoly_const(1)), X))),
        ),
        bpoly_mul(t2, t2),
    )
    Q_from_sq = bpoly_add(bpoly_mul(L_poly, L_poly), bpoly_mul(X2, bpoly_mul(a2, b2)), -1)
    check("symbolic_Q_quartic_identity", Q_from_sq == Q_expected)

    # Check Q(X, 0) = X^2 * (X^2 - 20X + 4)
    Q_at_0 = {(i, 0): c for (i, j), c in Q_expected.items() if j == 0}
    Q0_0 = X2
    Q1_0 = bpoly_add(bpoly_add(X2, bpoly_mul(bpoly_const(20), X), -1), bpoly_const(4))
    check("symbolic_Q_at_t0", Q_at_0 == bpoly_mul(Q0_0, Q1_0))

    # -----------------------------------------------------------------------
    # 2. Exact 4-line Hensel recursion to order N = 30
    # -----------------------------------------------------------------------
    N = 30
    p0 = [Fraction(0)] * N
    r0 = [Fraction(0)] * N
    P = [Fraction(20)] + [Fraction(0)] * (N - 1)
    R = [Fraction(4)] + [Fraction(0)] * (N - 1)

    c3 = {1: Fraction(4)}
    c2 = {1: Fraction(16), 2: Fraction(2)}
    c1 = {2: Fraction(-4), 3: Fraction(-4)}
    c0 = {4: Fraction(1)}

    for k in range(1, N):
        rhs0 = c0.get(k, Fraction(0)) - sum(r0[i] * R[k - i] for i in range(1, k))
        r0[k] = rhs0 / 4
        rhs1 = c1.get(k, Fraction(0)) - sum(
            p0[i] * R[k - i] - r0[i] * P[k - i] for i in range(1, k)
        )
        p0[k] = (rhs1 + 20 * r0[k]) / 4
        P[k] = p0[k] - c3.get(k, Fraction(0))
        rhs2 = c2.get(k, Fraction(0)) + sum(p0[i] * P[k - i] for i in range(1, k))
        R[k] = rhs2 - r0[k] + 20 * p0[k]

    # Verify exact factorization Q(X, t) == (X^2 + p0*X + r0)*(X^2 - P*X + R) mod t^N
    coeff_X3 = [p0[k] - P[k] for k in range(N)]
    coeff_X2 = [r0[k] + R[k] - qpoly_mul_mod_t(p0, P, N)[k] for k in range(N)]
    coeff_X1 = [qpoly_mul_mod_t(p0, R, N)[k] - qpoly_mul_mod_t(r0, P, N)[k] for k in range(N)]
    coeff_X0 = qpoly_mul_mod_t(r0, R, N)

    exp_X3 = [Fraction(-20) if k == 0 else (Fraction(4) if k == 1 else Fraction(0)) for k in range(N)]
    exp_X2 = [Fraction(4) if k == 0 else (Fraction(16) if k == 1 else (Fraction(2) if k == 2 else Fraction(0))) for k in range(N)]
    exp_X1 = [Fraction(-4) if k in (2, 3) else Fraction(0) for k in range(N)]
    exp_X0 = [Fraction(1) if k == 4 else Fraction(0) for k in range(N)]

    check("hensel_X3_exact_mod_t30", coeff_X3 == exp_X3)
    check("hensel_X2_exact_mod_t30", coeff_X2 == exp_X2)
    check("hensel_X1_exact_mod_t30", coeff_X1 == exp_X1)
    check("hensel_X0_exact_mod_t30", coeff_X0 == exp_X0)

    # Leading-vanishing structure and Z[1/2] membership
    check("r0_vanishes_k0_to_3", all(r0[k] == 0 for k in range(4)))
    check("p0_vanishes_k0_to_1", all(p0[k] == 0 for k in range(2)))
    check("P_equals_p0_for_k_ge_2", all(P[k] == p0[k] for k in range(2, N)))

    for name, arr in (("p0", p0), ("r0", r0), ("P", P), ("R", R)):
        for k in range(N):
            check(f"{name}_{k}_in_Z_half", is_in_z_half(arr[k]))

    # -----------------------------------------------------------------------
    # 3. Exact derived series rho, U2, U = r^(a), c^(a) = P/2, S = 6*(r^(b))^2
    # -----------------------------------------------------------------------
    rho = [Fraction(2)] + [Fraction(0)] * (N - 1)
    for k in range(1, N):
        s = sum(rho[i] * rho[k - i] for i in range(1, k))
        rho[k] = (R[k] - s) / 4

    U2 = [(P[k] - 2 * rho[k]) / 4 for k in range(N)]
    S = [(P[k] + 2 * rho[k]) / 4 for k in range(N)]
    U = [Fraction(2)] + [Fraction(0)] * (N - 1)
    for k in range(1, N):
        s = sum(U[i] * U[k - i] for i in range(1, k))
        U[k] = (U2[k] - s) / 4
    ca_from_P = [P[k] / 2 for k in range(N)]

    for name, arr in (("rho", rho), ("U2", U2), ("U_ra", U), ("ca", ca_from_P), ("S", S)):
        for k in range(N):
            check(f"{name}_{k}_in_Z_half", is_in_z_half(arr[k]))

    # -----------------------------------------------------------------------
    # 4. Independent Q(sqrt(6))[[t]]/(t^30) Laurent tower cross-check
    # -----------------------------------------------------------------------
    r, a, b, c = compute_tower(N)
    rb = [r[k][1] for k in range(N)]
    rb_sq = qpoly_mul_mod_t(rb, rb, N)
    # r * rbar = r^(a)^2 - 6 * r^(b)^2
    ra = [r[k][0] for k in range(N)]
    norm_r = [qpoly_mul_mod_t(ra, ra, N)[k] - 6 * rb_sq[k] for k in range(N)]

    for k in range(N):
        check(f"match_ra_{k}", ra[k] == U[k])
        check(f"match_ca_{k}", c[k][0] == ca_from_P[k])
        check(f"match_norm_{k}", -norm_r[k] == rho[k])
        check(f"match_6rbsq_{k}", 6 * rb_sq[k] == S[k])
        check(f"rb_in_Z_sixth_{k}", is_in_z_sixth(rb[k]))
        check(f"3k_rb_in_Z_half_{k}", is_in_z_half((3 ** k) * rb[k]))

    # Confirm Theorem 2/3 summary facts
    v3_ra = [v_p(ra[k], 3) for k in range(N)]
    v3_ca = [v_p(c[k][0], 3) for k in range(N)]
    v3_S = [v_p(S[k], 3) for k in range(N)]
    v2_P = [v_p(P[k], 2) for k in range(N)]
    v2_R = [v_p(R[k], 2) for k in range(N)]
    v2_ra = [v_p(ra[k], 2) for k in range(N)]
    v2_S = [v_p(S[k], 2) for k in range(N)]

    print(f"CHECKS_PASSED: {passed}/{total}")
    print(f"P_0..5: {[str(P[k]) for k in range(6)]}")
    print(f"R_0..5: {[str(R[k]) for k in range(6)]}")
    print(f"rho_0..5: {[str(rho[k]) for k in range(6)]}")
    print(f"S_0..5: {[str(S[k]) for k in range(6)]}")
    print(f"r0_4..7: {[str(r0[k]) for k in range(4, 8)]}")
    print(f"v3_ra_0..29: {v3_ra}")
    print(f"v3_ca_0..29: {v3_ca}")
    print(f"v3_S_0..29: {v3_S}")
    print(f"v2_P_0..11: {v2_P[:12]}")
    print(f"v2_R_0..11: {v2_R[:12]}")
    print(f"v2_ra_0..11: {v2_ra[:12]}")
    print(f"v2_S_0..11: {v2_S[:12]}")
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()
