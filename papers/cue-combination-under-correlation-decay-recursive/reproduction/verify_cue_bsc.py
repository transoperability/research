"""Exact rational verifier for inverse-variance cue combination optimality gap,
correlated cue boundary cases, and binary symmetric channel (BSC) cascades.

Runs with stdlib only (python3 -I). Read and print only.
"""
from fractions import Fraction as F
from itertools import product


def var_cue(a, b, c, w):
    return w * w * a + (1 - w) ** 2 * b + 2 * w * (1 - w) * c


def mat_mul_2x2(A, B):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def main():
    # 1. Exact inverse-variance optimality gap under independence (c = 0)
    variances = [F(1, 2), F(1), F(2), F(3), F(5)]
    deltas = [F(-1, 4), F(1, 4), F(1, 7), F(1, 10)]
    n_gap = 0
    for a, b, d in product(variances, variances, deltas):
        w_star = b / (a + b)
        v_star = var_cue(a, b, F(0), w_star)
        v_pert = var_cue(a, b, F(0), w_star + d)
        if v_star != a * b / (a + b):
            raise ValueError(("v_star mismatch", a, b))
        if v_pert - v_star != d * d * (a + b):
            raise ValueError(("gap identity mismatch", a, b, d))
        n_gap += 1

    # 2. Correlated cue grid consistency check (referencing companion paper's theorem)
    rhos = [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]
    sigmas = [1, 2, 3]
    n_corr = 0
    n_zero_gain = 0
    for s1, s2, r in product(sigmas, sigmas, rhos):
        a, b = F(s1 * s1), F(s2 * s2)
        c = r * s1 * s2
        d = a + b - 2 * c
        if d == 0:
            if not (a == b == c):
                raise ValueError(("degenerate mismatch", a, b, c))
            n_zero_gain += 1
        else:
            w = min(F(1), max(F(0), (b - c) / d))
            v = var_cue(a, b, c, w)
            if (v < min(a, b)) != (c < min(a, b)):
                raise ValueError(("strict-gain mismatch", a, b, c))
        n_corr += 1

    # Perfect correlation equal variance counterexample: a=b=c=1, w=1/2 -> Var=1
    if var_cue(F(1), F(1), F(1), F(1, 2)) != F(1):
        raise ValueError("rho=1 equal variance counterexample")

    # 3. Exact BSC(eps) cascade via 2x2 matrix powers
    eps = F(1, 8)
    eta = 1 - 2 * eps
    if eta != F(3, 4):
        raise ValueError("eta mismatch")
    P = ((1 - eps, eps), (eps, 1 - eps))
    Pk = ((F(1), F(0)), (F(0), F(1)))
    rows = []
    for k in range(0, 7):
        pk_exp = (1 + eta ** k) / 2
        ek_exp = (1 - eta ** k) / 2
        if Pk != ((pk_exp, ek_exp), (ek_exp, pk_exp)):
            raise ValueError(("matrix power mismatch", k, Pk))
        # Exact uniform-input Pearson correlation: E[(2X0-1)(2Xk-1)] = p_k - e_k
        corr_k = pk_exp - ek_exp
        if corr_k != eta ** k:
            raise ValueError(("correlation mismatch", k, corr_k))
        rows.append((k, corr_k, pk_exp, ek_exp))
        Pk = mat_mul_2x2(Pk, P)

    if rows[3][1] <= F(1, 3) or rows[4][1] >= F(1, 3):
        raise ValueError("1/3 threshold crossing mismatch")
    if rows[4][1] != F(81, 256) or rows[4][2] != F(337, 512):
        raise ValueError("k=4 values mismatch")
    if rows[5][1] != F(243, 1024) or rows[5][2] != F(1267, 2048):
        raise ValueError("k=5 values mismatch")

    # 4. Boundary collapse at eps = 1/2
    P_half = ((F(1, 2), F(1, 2)), (F(1, 2), F(1, 2)))
    Phk = P_half
    for k in range(1, 6):
        if Phk != P_half:
            raise ValueError(("collapse mismatch", k))
        Phk = mat_mul_2x2(Phk, P_half)

    print("CHECK PASS")
    print(f"gap_checks={n_gap} corr_checks={n_corr} degenerate_zero_gain={n_zero_gain}")
    print(f"rho1_equal_var_combined={var_cue(F(1), F(1), F(1), F(1, 2))}")
    for k, corr_k, pk_exp, ek_exp in rows:
        print(f"BSC_k={k} corr={corr_k} acc={pk_exp} err={ek_exp}")
    print("BSC_collapse_eps=1/2 PASS k=1..5")


if __name__ == "__main__":
    main()
