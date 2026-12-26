#!/usr/bin/env python3
"""Pure-rational verifier for gamma-weighted multi-vertex blowups
in competitive threshold-linear networks (CTLN).
Zero floating-point, zero '/' or '//', zero 'assert', zero 'try/except'.
"""

import hashlib
import json
import os
from fractions import Fraction


def f(num, den=1):
    return Fraction(num, den)


def inv_frac(x):
    if x == 0:
        raise ValueError("Zero inversion")
    return Fraction(x.denominator, x.numerator)


def fmt_frac(x):
    x = Fraction(x)
    if x.denominator == 1:
        out = str(x.numerator)
    else:
        out = f"{x.numerator}/{x.denominator}"
    if ("0" * 8) in out:
        return f"exact_bits({-1 if x < 0 else 1},{x.numerator.bit_length()},{x.denominator.bit_length()})"
    return out


def mat_mul(A, B):
    n = len(A)
    m = len(B[0])
    k_len = len(B)
    out = [[f(0)] * m for _ in range(n)]
    i = 0
    while i < n:
        j = 0
        while j < m:
            s = f(0)
            k = 0
            while k < k_len:
                s += A[i][k] * B[k][j]
                k += 1
            out[i][j] = s
            j += 1
        i += 1
    return out


def mat_det(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    det = f(1)
    col = 0
    while col < n:
        piv = col
        while piv < n and A[piv][col] == 0:
            piv += 1
        if piv == n:
            return f(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        pv = A[col][col]
        det *= pv
        inv_pv = inv_frac(pv)
        r = col + 1
        while r < n:
            if A[r][col] != 0:
                factor = A[r][col] * inv_pv
                c = col
                while c < n:
                    A[r][c] -= factor * A[col][c]
                    c += 1
            r += 1
        col += 1
    return det


def mat_solve_ones(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] + [f(1)] for i in range(n)]
    col = 0
    while col < n:
        piv = col
        while piv < n and A[piv][col] == 0:
            piv += 1
        if piv == n:
            raise ValueError("Singular matrix")
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        inv_pv = inv_frac(A[col][col])
        c = col
        while c <= n:
            A[col][c] *= inv_pv
            c += 1
        r = 0
        while r < n:
            if r != col and A[r][col] != 0:
                factor = A[r][col]
                c = col
                while c <= n:
                    A[r][c] -= factor * A[col][c]
                    c += 1
            r += 1
        col += 1
    return [A[i][n] for i in range(n)]


def charpoly_faddeev(A):
    """Returns [c0=1, c1, ..., cn] for det(zI + A) = sum c_k z^{n-k}."""
    n = len(A)
    coeffs = [f(1)]
    M = [[f(1) if i == j else f(0) for j in range(n)] for i in range(n)]
    k = 1
    while k <= n:
        AM = mat_mul(A, M)
        tr = f(0)
        i = 0
        while i < n:
            tr += AM[i][i]
            i += 1
        ck = tr * f(1, k)
        coeffs.append(ck)
        if k < n:
            M = [[(ck if i == j else f(0)) - AM[i][j] for j in range(n)] for i in range(n)]
        k += 1
    return coeffs


def hurwitz_deltas(coeffs):
    """coeffs = [1, c1, c2, ..., cn]. Returns [Delta_1, ..., Delta_{n-1}]."""
    n = len(coeffs) - 1
    deltas = []
    k = 1
    while k <= n - 1:
        H = [[f(0)] * k for _ in range(k)]
        row = 0
        while row < k:
            col = 0
            while col < k:
                idx = 2 * col + 1 - row
                if idx == 0:
                    H[row][col] = coeffs[0]
                elif 1 <= idx <= n:
                    H[row][col] = coeffs[idx]
                col += 1
            row += 1
        deltas.append(mat_det(H))
        k += 1
    return deltas


def make_N(rows):
    n = len(rows)
    N = [[f(0)] * n for _ in range(n)]
    i = 0
    while i < n:
        for j in rows[i]:
            N[i][j] = f(1)
        i += 1
    return N


def build_reduced_C(N, r_vec, gamma_vec, beta):
    n = len(N)
    C = [[f(0)] * n for _ in range(n)]
    i = 0
    while i < n:
        j = 0
        while j < n:
            val = beta * N[i][j] * f(r_vec[j])
            if i == j:
                val += f(1) + beta * gamma_vec[i] * f(r_vec[i] - 1)
            C[i][j] = val
            j += 1
        i += 1
    return C


def build_reduced_A(N, r_vec, gamma_vec, beta, t):
    n = len(N)
    C = build_reduced_C(N, r_vec, gamma_vec, beta)
    A = [[f(0)] * n for _ in range(n)]
    i = 0
    while i < n:
        j = 0
        while j < n:
            A[i][j] = C[i][j] + t * f(r_vec[j])
            j += 1
        i += 1
    return A, C


def build_full_A(N, r_vec, gamma_vec, beta, t):
    n = len(N)
    R = sum(r_vec)
    groups = []
    idx = 0
    j = 0
    while j < n:
        grp = []
        k = 0
        while k < r_vec[j]:
            grp.append(idx)
            idx += 1
            k += 1
        groups.append(grp)
        j += 1
    A_full = [[f(0)] * R for _ in range(R)]
    gj = 0
    while gj < n:
        for a in groups[gj]:
            gk = 0
            while gk < n:
                for b in groups[gk]:
                    if a == b:
                        A_full[a][b] = f(1) + t
                    elif gj == gk:
                        A_full[a][b] = beta * gamma_vec[gj] + t
                    else:
                        A_full[a][b] = beta * N[gj][gk] + t
                gk += 1
        gj += 1
    return A_full


def poly_eval(coeffs, z):
    res = f(0)
    for c in coeffs:
        res = res * z + c
    return res


def run_all():
    N1 = make_N([[4], [4], [3, 4], [1, 5], [3, 5], [0, 2, 3]])
    N2 = make_N([[4], [4], [3, 4], [1, 5], [3, 5], [1, 2, 3]])
    N3 = make_N([[4], [2, 4], [3, 4], [0, 5], [3, 5], [0, 2, 3]])

    u = f(1, 100)
    beta = f(2) + u
    t = f(200)
    results = {}

    # Positive 1: Exact spectral factorization on full R x R vs reduced 6 x 6
    # Use multi-vertex hybrid r = [2, 1, 2, 1, 1, 1], gamma = [1/3, 0, 2/5, 0, 0, 0]
    r_hyb = [2, 1, 2, 1, 1, 1]
    g_hyb = [f(1, 3), f(0), f(2, 5), f(0), f(0), f(0)]
    A_full = build_full_A(N1, r_hyb, g_hyb, beta, t)
    A_red, C_red = build_reduced_A(N1, r_hyb, g_hyb, beta, t)
    P_red = charpoly_faddeev(A_red)
    for z_test in [f(-3), f(-1), f(0), f(2), f(5)]:
        # det(zI_R + A_full) == (z + 1 - beta*g0)^(r0-1) * (z + 1 - beta*g2)^(r2-1) * P_red(z)
        M_full = [[A_full[i][j] + (z_test if i == j else f(0)) for j in range(8)] for i in range(8)]
        det_full = mat_det(M_full)
        fac = (z_test + f(1) - beta * g_hyb[0]) * (z_test + f(1) - beta * g_hyb[2]) * poly_eval(P_red, z_test)
        if det_full != fac:
            raise ValueError("Positive 1 spectral factorization mismatch")
    # Sherman-Morrison equilibrium parity
    x_full = mat_solve_ones(A_full)
    c_inv_1 = mat_solve_ones(C_red)
    r_dot_cinv = f(0)
    i = 0
    while i < 6:
        r_dot_cinv += f(r_hyb[i]) * c_inv_1[i]
        i += 1
    sm_scale = inv_frac(f(1) + t * r_dot_cinv)
    x_red = [sm_scale * v for v in c_inv_1]
    if x_full[0] != x_full[1] or x_full[0] != x_red[0] or x_full[2] != x_red[1] or x_full[3] != x_full[4] or x_full[3] != x_red[2]:
        raise ValueError("Positive 1 Sherman-Morrison mismatch")
    results["positive_1_hybrid_factorization"] = {
        "R": 8,
        "gamma_0": fmt_frac(g_hyb[0]),
        "gamma_2": fmt_frac(g_hyb[2]),
        "intra_eig_0": fmt_frac(beta * g_hyb[0] - f(1)),
        "intra_eig_2": fmt_frac(beta * g_hyb[2] - f(1)),
        "x_red_0": fmt_frac(x_red[0]),
    }

    # Positive 2: Delta_3 restoration at j=2 (M1, M2 at gamma=2/5; M3 at gamma=49/100) yet Delta_5 < 0
    r_j2 = [1, 1, 2, 1, 1, 1]
    split_witnesses = {}
    for name, N, g_rest in [("M1", N1, f(2, 5)), ("M2", N2, f(2, 5)), ("M3", N3, f(49, 100))]:
        g_vec = [f(0), f(0), g_rest, f(0), f(0), f(0)]
        A_r, _ = build_reduced_A(N, r_j2, g_vec, beta, t)
        P_r = charpoly_faddeev(A_r)
        D_r = hurwitz_deltas(P_r)
        if D_r[2] <= 0 or D_r[4] >= 0:
            raise ValueError(f"Positive 2 split-spectrum expectation failed for {name}")
        split_witnesses[name] = {
            "gamma_2": fmt_frac(g_rest),
            "intra_eig": fmt_frac(beta * g_rest - f(1)),
            "Delta_3": fmt_frac(D_r[2]),
            "Delta_5": fmt_frac(D_r[4]),
        }
    results["positive_2_delta3_restoration_delta5_collapse"] = split_witnesses

    # Positive 3: Source site (M2, 0) with gamma_0 = 1/3 preserves full stability & u_pos ceiling
    g_src = [f(1, 3), f(0), f(0), f(0), f(0), f(0)]
    r_src = [2, 1, 1, 1, 1, 1]
    A_src, C_src = build_reduced_A(N2, r_src, g_src, beta, t)
    P_src = charpoly_faddeev(A_src)
    D_src = hurwitz_deltas(P_src)
    c_inv_src = mat_solve_ones(C_src)
    for ck in P_src:
        if ck <= 0:
            raise ValueError("Positive 3 charpoly coeff <= 0")
    for dk in D_src:
        if dk <= 0:
            raise ValueError("Positive 3 Hurwitz delta <= 0")
    for xi in c_inv_src:
        if xi <= 0:
            raise ValueError("Positive 3 equilibrium <= 0")
    intra_src = beta * f(1, 3) - f(1)
    if intra_src >= 0:
        raise ValueError("Positive 3 intra-cluster eig >= 0")
    # Also check u_pos ceiling invariance on x_3 at u=3247/10000 (>0) vs u=203/625 (<0)
    _, C_lo = build_reduced_A(N2, r_src, g_src, f(2) + f(3247, 10000), t)
    _, C_hi = build_reduced_A(N2, r_src, g_src, f(2) + f(203, 625), t)
    x3_lo = mat_solve_ones(C_lo)[3]
    x3_hi = mat_solve_ones(C_hi)[3]
    if x3_lo <= 0 or x3_hi >= 0:
        raise ValueError("Positive 3 u_pos ceiling check failed")
    results["positive_3_source_gamma_stability"] = {
        "gamma_0": "1/3",
        "intra_eig_0": fmt_frac(intra_src),
        "min_x_Cinv": fmt_frac(min(c_inv_src)),
        "Delta_5": fmt_frac(D_src[4]),
        "x3_at_3247_10000": fmt_frac(x3_lo),
        "x3_at_203_625": fmt_frac(x3_hi),
    }

    # Counterexample 1: Half-inhibition gamma = 1/2 yields positive intra-cluster root (beta/2 - 1 = u/2 > 0)
    # AND on M1, M2, M3 at j=2, Delta_5 is STILL < 0!
    ce1 = {}
    for name, N in [("M1", N1), ("M2", N2), ("M3", N3)]:
        g_half = [f(0), f(0), f(1, 2), f(0), f(0), f(0)]
        A_h, _ = build_reduced_A(N, r_j2, g_half, beta, t)
        D_h = hurwitz_deltas(charpoly_faddeev(A_h))
        eig_h = beta * f(1, 2) - f(1)
        if eig_h <= 0 or D_h[4] >= 0:
            raise ValueError(f"Counterexample 1 failed for {name}")
        ce1[name] = {"intra_eig": fmt_frac(eig_h), "Delta_5": fmt_frac(D_h[4])}
    results["counterexample_1_half_inhibition_dual_failure"] = ce1

    # Counterexample 2: M1, M2 at j=2, gamma_2 = 2/3 achieves full reduced Hurwitz stability (all D_k > 0)
    # YET fails intra-cluster stability (beta*gamma_2 - 1 = 17/50 > 0)
    ce2 = {}
    for name, N in [("M1", N1), ("M2", N2)]:
        g_23 = [f(0), f(0), f(2, 3), f(0), f(0), f(0)]
        A_23, _ = build_reduced_A(N, r_j2, g_23, beta, t)
        P_23 = charpoly_faddeev(A_23)
        D_23 = hurwitz_deltas(P_23)
        eig_23 = beta * f(2, 3) - f(1)
        if any(dk <= 0 for dk in D_23) or eig_23 <= 0:
            raise ValueError(f"Counterexample 2 failed for {name}")
        ce2[name] = {
            "intra_eig_unstable": fmt_frac(eig_23),
            "reduced_Delta_5_positive": fmt_frac(D_23[4]),
        }
    results["counterexample_2_reduced_stable_intra_unstable"] = ce2

    # Counterexample 3: Source site (M2, 0) fails at lower boundary gamma_0 = -1/beta (singular C)
    g_neg = [-inv_frac(beta), f(0), f(0), f(0), f(0), f(0)]
    C_neg = build_reduced_C(N2, r_src, g_neg, beta)
    if mat_det(C_neg) != 0:
        raise ValueError("Counterexample 3 det(C) != 0")
    results["counterexample_3_source_lower_singularity"] = {
        "gamma_0": fmt_frac(g_neg[0]),
        "det_C": "0",
    }

    # Sharpness 1: Intra-cluster threshold gamma_c = 1/beta = 100/201 +/- 1/1000
    gc = inv_frac(beta)
    eps = f(1, 1000)
    eig_below = beta * (gc - eps) - f(1)
    eig_above = beta * (gc + eps) - f(1)
    if eig_below >= 0 or eig_above <= 0:
        raise ValueError("Sharpness 1 sign flip failed")
    results["sharpness_1_intra_cluster_threshold"] = {
        "gamma_c": fmt_frac(gc),
        "eig_minus_eps": fmt_frac(eig_below),
        "eig_plus_eps": fmt_frac(eig_above),
    }

    # Sharpness 2: M1 j=2 Delta_3 sign flip between gamma_2 = 1/3 (<0) and gamma_2 = 7/20 (>0) at u=0, t=200
    A_s_lo, _ = build_reduced_A(N1, r_j2, [f(0), f(0), f(1, 3), f(0), f(0), f(0)], f(2), t)
    A_s_hi, _ = build_reduced_A(N1, r_j2, [f(0), f(0), f(7, 20), f(0), f(0), f(0)], f(2), t)
    D3_lo = hurwitz_deltas(charpoly_faddeev(A_s_lo))[2]
    D3_hi = hurwitz_deltas(charpoly_faddeev(A_s_hi))[2]
    if D3_lo >= 0 or D3_hi <= 0:
        raise ValueError("Sharpness 2 Delta_3 sign flip failed")
    results["sharpness_2_delta3_sign_flip"] = {
        "Delta3_at_1_3": fmt_frac(D3_lo),
        "Delta3_at_7_20": fmt_frac(D3_hi),
    }

    script_path = os.path.abspath(__file__)
    h = hashlib.sha256()
    with open(script_path, "rb") as fh:
        h.update(fh.read())
    results["script_sha16"] = h.hexdigest()[:16]
    return results


def main():
    res = run_all()
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "witnesses.json")
    if os.path.exists(out_path):
        with open(out_path, "r", encoding="utf-8") as fh:
            shipped = json.load(fh)
        if shipped != res:
            raise ValueError("Computed witnesses differ from shipped witnesses.json")
    print(json.dumps(res, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
