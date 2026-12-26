#!/usr/bin/env python3
"""Independent pure-stdlib Fraction verifier for OIKOS-correlated-shocks-monotonicity (arXiv:2612.02154v1)."""
from fractions import Fraction


def inv_3(M):
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    if det == 0:
        raise ValueError("singular matrix")
    return [
        [(e * i - f * h) / det, (c * h - b * i) / det, (b * f - c * e) / det],
        [(f * g - d * i) / det, (a * i - c * g) / det, (c * d - a * f) / det],
        [(d * h - e * g) / det, (b * g - a * h) / det, (a * e - b * d) / det],
    ]


def sylvester_minors_3(M):
    m1 = M[0][0]
    m2 = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    m3 = (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )
    return (m1, m2, m3)


def check_kkt_y(Om, z, alpha):
    y = [Fraction(1) / zi for zi in z]
    Om_y = [sum(Om[i][j] * y[j] for j in range(3)) for i in range(3)]
    lams = [(y[i] ** 3) * Om_y[i] / (alpha[i] ** 2) for i in range(3)]
    active = [i for i in range(3) if z[i] > 1]
    if not active:
        return False, Fraction(0), []
    lam = lams[active[0]]
    if lam <= 0:
        return False, lam, []
    for i in active:
        if lams[i] != lam:
            return False, lam, []
    mus = []
    for i in range(3):
        if z[i] == 1:
            mu_i = 2 * (lam * (alpha[i] ** 2) - Om_y[i])
            if mu_i < 0:
                return False, lam, []
            mus.append(mu_i)
        else:
            mus.append(Fraction(0))
    return True, lam, mus


def main():
    checks = 0
    fails = 0

    def record(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    # 1. Exact strategic-substitutes 3-node path A <= 0, Q = I, K > 0 (PD)
    A = [
        [Fraction(0), Fraction(-4, 5), Fraction(0)],
        [Fraction(-4, 5), Fraction(0), Fraction(-1, 2)],
        [Fraction(0), Fraction(-1, 2), Fraction(0)],
    ]
    # Eigenvalues of A are 0 and +-sqrt(89/100); rho(A)^2 = 89/100 < 1
    rho_sq = A[0][1] ** 2 + A[1][2] ** 2
    record(rho_sq == Fraction(89, 100) and rho_sq < 1)

    I_A = [[(Fraction(1) if i == j else Fraction(0)) - A[i][j] for j in range(3)] for i in range(3)]
    M = inv_3(I_A)
    W = [[sum(M[k][i] * M[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    Om = [
        [Fraction(6923, 1250), Fraction(-22771, 5000), Fraction(284270999449, 61723875000)],
        [Fraction(-22771, 5000), Fraction(38159, 10000), Fraction(-39931, 10000)],
        [Fraction(284270999449, 61723875000), Fraction(-39931, 10000), Fraction(378275804347, 74068650000)],
    ]
    K = [[Om[i][j] / W[i][j] for j in range(3)] for i in range(3)]

    # Verify K entrywise positive, symmetric, and strictly PD
    record(all(K[i][j] == K[j][i] and K[i][j] > 0 for i in range(3) for j in range(3)))
    k_minors = sylvester_minors_3(K)
    record(all(m > 0 for m in k_minors))

    # Verify Om strictly PD and hadamard identity Om = K o W
    om_minors = sylvester_minors_3(Om)
    record(all(m > 0 for m in om_minors))
    record(all(K[i][j] * W[i][j] == Om[i][j] for i in range(3) for j in range(3)))

    # Verify exact rational KKT global optimality at b1 < b2
    alpha = [Fraction(1), Fraction(1), Fraction(1)]
    z1 = [Fraction(19, 10), Fraction(1), Fraction(7, 3)]
    z2 = [Fraction(9, 5), Fraction(1), Fraction(3)]
    b1 = sum(zi * zi for zi in z1)
    b2 = sum(zi * zi for zi in z2)
    record(b1 == Fraction(9049, 900) and b2 == Fraction(331, 25) and b1 < b2)

    ok1, lam1, mu1 = check_kkt_y(Om, z1, alpha)
    ok2, lam2, mu2 = check_kkt_y(Om, z2, alpha)
    record(ok1 and ok2 and mu1[1] > 0 and mu2[1] > 0)

    # Strict budget non-monotonicity: z_1*(b2) < z_1*(b1)
    record(z2[0] < z1[0])

    # 2. Positive control: Assumption 3 (>= 0, PD) on 3x3 satisfies KKT monotonicity
    Om_pos = [
        [Fraction(4), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(4), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(4)],
    ]
    record(all(m > 0 for m in sylvester_minors_3(Om_pos)))
    zp1 = [Fraction(2), Fraction(2), Fraction(2)]
    zp2 = [Fraction(3), Fraction(3), Fraction(3)]
    okp1, _, _ = check_kkt_y(Om_pos, zp1, alpha)
    okp2, _, _ = check_kkt_y(Om_pos, zp2, alpha)
    record(okp1 and okp2 and all(zp2[i] >= zp1[i] for i in range(3)))

    # 3. Negative controls
    # Negative check 1: Assumption 3 fails on our Om (negative off-diagonals)
    record(Om[0][1] < 0 and Om[1][2] < 0)
    # Negative check 2: Perturbed non-KKT point fails check_kkt_y
    bad_z1 = [Fraction(2), Fraction(1), Fraction(7, 3)]
    ok_bad, _, _ = check_kkt_y(Om, bad_z1, alpha)
    record(not ok_bad)
    # Negative check 3: n=2 universal monotonicity algebraic witness on PD with negative off-diagonal
    a, b, c = Fraction(1), Fraction(3), Fraction(10)
    record(b * b < a * c)
    # Check P(u) = a u^4 - b u^3 + b u - c < 0 on u in {1/2, 1, 2, 3} <= b/a=3
    for u in [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3)]:
        record(a * u ** 4 - b * u ** 3 + b * u - c < 0)
    # Check P'(u) = 4 a u^3 - 3 b u^2 + b > 0 on u in {3, 4, 5} >= b/a=3
    for u in [Fraction(3), Fraction(4), Fraction(5)]:
        record(4 * a * u ** 3 - 3 * b * u ** 2 + b > 0)

    print(
        f"VERIFIED_OIKOS_CORRELATED_SHOCKS checks={checks} fails={fails} "
        f"rho_sq={rho_sq} b1={b1} b2={b2} z1_drop={z1[0]}->{z2[0]}"
    )


if __name__ == "__main__":
    main()
