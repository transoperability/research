#!/usr/bin/env python3
"""
Exact rational verifier for the symmetric-stochastic eigenmode extension
of LINGUA_MEDIA_DRIFT_BIFURCATION (Theorem 2, v1.0.3-rc1).

Pure Python 3 standard library using exact fractions.Fraction arithmetic:
zero floats, zero asserts, zero raw '/' division AST nodes, zero eval/exec.
"""
from fractions import Fraction
import sys


def matvec(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def matmul(A, B):
    n = len(A)
    return [
        [sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def jacobian_zero(W, p_M, M_strength):
    """J(0) = ((1 - p_M)/2)(W - I) + (p_M/4)((5M/2) - 1) I."""
    n = len(W)
    c_mix = (Fraction(1) - p_M) * Fraction(1, 2)
    c_med = p_M * Fraction(1, 4) * (Fraction(5, 2) * M_strength - Fraction(1))
    J = []
    for i in range(n):
        row = []
        for j in range(n):
            delta = Fraction(1) if i == j else Fraction(0)
            row.append(c_mix * (W[i][j] - delta) + c_med * delta)
        J.append(row)
    return J


def mode_eigenvalue(lam, p_M, M_strength):
    return p_M * Fraction(1, 4) * (Fraction(5, 2) * M_strength - Fraction(1)) - (
        Fraction(1) - p_M
    ) * Fraction(1, 2) * (Fraction(1) - lam)


def mode_threshold(p_M, lam):
    return Fraction(2, 5) + Fraction(4, 5) * ((Fraction(1) - p_M) * (Fraction(1) - lam)) * Fraction(
        p_M.denominator, p_M.numerator
    )


def two_block_threshold(p_M, rho):
    return Fraction(2, 5) + Fraction(8, 5) * ((Fraction(1) - p_M) * rho) * Fraction(
        p_M.denominator, p_M.numerator
    )


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def run_all():
    gates = 0

    # Gate 1: Exact recovery of 16 two-block thresholds at lambda = 1 - 2*rho
    pM_vals = [Fraction(5, 100), Fraction(10, 100), Fraction(20, 100), Fraction(35, 100)]
    rho_vals = [Fraction(2, 100), Fraction(5, 100), Fraction(10, 100), Fraction(25, 100)]
    for pM in pM_vals:
        require(mode_threshold(pM, Fraction(1)) == Fraction(2, 5), "common mode != 2/5")
        for rho in rho_vals:
            lam = Fraction(1) - Fraction(2) * rho
            m_mode = mode_threshold(pM, lam)
            m_split = two_block_threshold(pM, rho)
            require(m_mode == m_split, "2-block recovery mismatch")
            require(mode_eigenvalue(lam, pM, m_mode) == Fraction(0), "nonzero eig at threshold")
    gates += 1

    # Gate 2: Explicit 2x2 symmetric stochastic matrix W2(rho)
    pM_2 = Fraction(20, 100)
    rho_2 = Fraction(5, 100)
    W2 = [
        [Fraction(1) - rho_2, rho_2],
        [rho_2, Fraction(1) - rho_2],
    ]
    v_plus = [Fraction(1), Fraction(1)]
    v_minus = [Fraction(1), Fraction(-1)]
    require(matvec(W2, v_plus) == v_plus, "W2 v_plus failed")
    lam_minus = Fraction(1) - Fraction(2) * rho_2
    require(matvec(W2, v_minus) == [lam_minus * c for c in v_minus], "W2 v_minus failed")
    m_thr_2 = mode_threshold(pM_2, lam_minus)
    require(m_thr_2 == Fraction(72, 100), "expected M_split = 0.72")
    J2 = jacobian_zero(W2, pM_2, m_thr_2)
    require(matvec(J2, v_minus) == [Fraction(0), Fraction(0)], "J2 v_minus != 0")
    gates += 1

    # Gate 3: 4x4 symmetric stochastic matrix W4 with 4 distinct rational eigenvalues
    W4 = [
        [Fraction(10, 20), Fraction(5, 20), Fraction(3, 20), Fraction(2, 20)],
        [Fraction(5, 20), Fraction(10, 20), Fraction(2, 20), Fraction(3, 20)],
        [Fraction(3, 20), Fraction(2, 20), Fraction(10, 20), Fraction(5, 20)],
        [Fraction(2, 20), Fraction(3, 20), Fraction(5, 20), Fraction(10, 20)],
    ]
    for i in range(4):
        require(sum(W4[i]) == Fraction(1), "W4 row not stochastic")
        for j in range(4):
            require(W4[i][j] == W4[j][i] and W4[i][j] >= Fraction(0), "W4 not symmetric nonneg")
    eigenpairs = [
        (Fraction(1), [Fraction(1), Fraction(1), Fraction(1), Fraction(1)], Fraction(2, 5)),
        (Fraction(1, 2), [Fraction(1), Fraction(1), Fraction(-1), Fraction(-1)], Fraction(2)),
        (Fraction(3, 10), [Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)], Fraction(66, 25)),
        (Fraction(1, 5), [Fraction(1), Fraction(-1), Fraction(-1), Fraction(1)], Fraction(74, 25)),
    ]
    pM_4 = Fraction(1, 5)
    offset = Fraction(1, 20)
    for lam, vec, expected_thr in eigenpairs:
        require(matvec(W4, vec) == [lam * c for c in vec], "W4 eigenpair failed")
        thr = mode_threshold(pM_4, lam)
        require(thr == expected_thr, "W4 threshold mismatch")
        J_thr = jacobian_zero(W4, pM_4, thr)
        require(matvec(J_thr, vec) == [Fraction(0)] * 4, "J_thr v != 0")
        J_lo = jacobian_zero(W4, pM_4, thr - offset)
        mu_lo = mode_eigenvalue(lam, pM_4, thr - offset)
        require(mu_lo < Fraction(0) and matvec(J_lo, vec) == [mu_lo * c for c in vec], "subcritical sign failed")
        J_hi = jacobian_zero(W4, pM_4, thr + offset)
        mu_hi = mode_eigenvalue(lam, pM_4, thr + offset)
        require(mu_hi > Fraction(0) and matvec(J_hi, vec) == [mu_hi * c for c in vec], "supercritical sign failed")
    gates += 1

    # Gate 4: Distinction between mode-by-mode criterion and full-equilibrium stability
    # At M = 1, pM = 1/5, W4 mode lambda = 1/2 decays (mu = -1/8 < 0) while common mode lambda = 1 grows (mu = +3/40 > 0)
    mu_common_at_1 = mode_eigenvalue(Fraction(1), pM_4, Fraction(1))
    mu_mode2_at_1 = mode_eigenvalue(Fraction(1, 2), pM_4, Fraction(1))
    require(mu_common_at_1 == Fraction(3, 40) and mu_common_at_1 > Fraction(0), "common mode not positive")
    require(mu_mode2_at_1 == Fraction(-1, 8) and mu_mode2_at_1 < Fraction(0), "mode 2 not negative")
    gates += 1

    # Gate 5: Negative control 1 — p_M = 0 removes media drift and gives nonpositive eigenvalue for all M
    for lam, _, _ in eigenpairs:
        mu_zero_pM = mode_eigenvalue(lam, Fraction(0), Fraction(10))
        require(mu_zero_pM == -Fraction(1, 2) * (Fraction(1) - lam) <= Fraction(0), "p_M=0 control failed")
    gates += 1

    # Gate 6: Negative control 2 — heterogeneous local media derivatives break commutation [W, D] != 0
    D_het = [[Fraction(1, 10), Fraction(0)], [Fraction(0), Fraction(3, 10)]]
    comm_diff = matmul(W2, D_het)[0][1] - matmul(D_het, W2)[0][1]
    require(comm_diff != Fraction(0), "heterogeneous media control failed: commutator zero")
    J_het = [
        [
            (Fraction(1) - pM_2) * Fraction(1, 2) * (W2[i][j] - (Fraction(1) if i == j else Fraction(0))) + D_het[i][j]
            for j in range(2)
        ]
        for i in range(2)
    ]
    Jv_het = matvec(J_het, v_minus)
    require(Jv_het[0] + Jv_het[1] != Fraction(0), "v_minus unexpectedly remained an eigenvector")
    gates += 1

    print(
        f"EIGENMODE_V3_VERIFIED gates={gates}/6 "
        f"sbm_16_recovery=OK w4_modes=4 boundary_zero_media=OK heterogeneous_derivatives=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(run_all())
