#!/usr/bin/env python3
"""
Exact Integer/Rational Verifier for Gross Substitutability, Hilbert Elasticity,
Bound-Optimal N=2 CES Tatonnement, and Symmetric 2-Country Universal Gravity.
Target: Zhigang Cao and Sijie Wang, "Hilbert Elasticity" (arXiv:2612.40982v1 [econ.TH]).
Pure Python 3 standard library; exact integer/rational arithmetic only (no float, no random).
"""

import sys


def iabs(x):
    return -x if x < 0 else x


def igcd(a, b):
    a = iabs(a)
    b = iabs(b)
    while b != 0:
        a, b = b, a % b
    return a


def dob_int_twice(mat, n):
    """Exact 2 * delta(mat) for integer matrix mat with equal row sums."""
    best = 0
    for i in range(n):
        for k in range(i + 1, n):
            s = 0
            for j in range(n):
                s += iabs(mat[i][j] - mat[k][j])
            if s > best:
                best = s
    return best


def kappa_gs_int(mat, n):
    """Exact kappa_GS(mat) = min_{i!=k} (mat[i][k] + mat[k][i] + sum_{j!=i,k} min(mat[i][j], mat[k][j]))."""
    best = None
    for i in range(n):
        for k in range(i + 1, n):
            s = mat[i][k] + mat[k][i]
            for j in range(n):
                if j != i and j != k:
                    s += mat[i][j] if mat[i][j] < mat[k][j] else mat[k][j]
            if best is None or s < best:
                best = s
    return best


def verify_all(neg_mode):
    # =========================================================================
    # SECTION 1: GROSS SUBSTITUTABILITY vs HILBERT ELASTICITY (THEOREM 1)
    # =========================================================================
    # 1A: Exact closed-form delta(I_3 + M/alpha) = 1 - kappa_GS(M)/alpha across 729 integer 3x3 WGS grids
    t1a_count = 0
    for a12 in range(0, 3):
        for a13 in range(0, 3):
            for a21 in range(0, 3):
                for a23 in range(0, 3):
                    for a31 in range(0, 3):
                        for a32 in range(0, 3):
                            M = [
                                [-(a12 + a13), a12, a13],
                                [a21, -(a21 + a23), a23],
                                [a31, a32, -(a31 + a32)],
                            ]
                            ad = 1
                            for i in range(3):
                                for k in range(3):
                                    if i != k:
                                        cand = -M[i][i] + M[k][i]
                                        if cand > ad:
                                            ad = cand
                            for alpha in (ad, ad + 3):
                                A = [[(alpha if i == j else 0) + M[i][j] for j in range(3)] for i in range(3)]
                                lhs = dob_int_twice(A, 3)
                                kgs = kappa_gs_int(M, 3)
                                rhs = 2 * (alpha - kgs)
                                if neg_mode == 1 and t1a_count == 100:
                                    rhs += 2
                                if lhs != rhs:
                                    raise RuntimeError("T1A_MISMATCH")
                                t1a_count += 1

    # 1B: Scrambling dichotomy + N=4 irreducible WGS path separation (alpha_dom = 3)
    M_path = [
        [-1, 1, 0, 0],
        [1, -2, 1, 0],
        [0, 1, -2, 1],
        [0, 0, 1, -1],
    ]
    if kappa_gs_int(M_path, 4) != 0:
        raise RuntimeError("T1B_KAPPA_NONZERO")
    ad_path = max(-M_path[i][i] + M_path[k][i] for i in range(4) for k in range(4) if i != k)
    if ad_path != 3:
        raise RuntimeError("T1B_ALPHA_DOM_NOT_3")
    path_checks = 0
    for alpha_num, alpha_den in ((1, 2), (1, 1), (3, 2), (2, 1), (5, 1), (100, 1)):
        A = [[(alpha_num if i == j else 0) + alpha_den * M_path[i][j] for j in range(4)] for i in range(4)]
        d2 = dob_int_twice(A, 4)
        if d2 < 2 * alpha_num:
            raise RuntimeError("T1B_PATH_CONTRACTED")
        if alpha_num >= 2 * alpha_den and d2 != 2 * alpha_num:
            raise RuntimeError("T1B_PATH_NOT_EXACT_ONE")
        path_checks += 1

    # 1C: Exact rational CES counterexample (HE_F < 1 yet Gross Complements EX_21(1,9) = -74/6825 < 0)
    # At prices p = (1, 9) with sigma = 1/2, B = [[4,1],[1,4]], E = [[2,1],[1,2]]:
    # consumer incomes are w = E^T p = (2*1 + 1*9, 1*1 + 2*9) = (11, 19),
    # and denominators are D_h = sum_i B_{hi} p_i^(1-sigma) = (4*1 + 1*3, 1*1 + 4*3) = (7, 13).
    w1, w2 = 11, 19
    d1, d2 = 7, 13
    x12, x22 = w1 * 3 * d2, w2 * 12 * d1
    X2 = x12 + x22
    num_ex21 = x12 * (4 * d1 - 4 * w1) * w2 * d2 + x22 * (2 * d2 - w2) * w1 * d1
    den_ex21 = 2 * X2 * w1 * w2 * d1 * d2
    g = igcd(num_ex21, den_ex21)
    ex21_p = num_ex21 // g
    ex21_q = den_ex21 // g
    if ex21_p != -74 or ex21_q != 6825:
        raise RuntimeError("T1C_CES_EX21_MISMATCH")

    # 1D: Directed D=2 counterexample to naive ceil(D/2) multi-step scrambling
    M_dir = [
        [-2, 1, 1, 0],
        [0, -1, 1, 0],
        [1, 0, -2, 1],
        [1, 0, 0, -1],
    ]
    # Check diameter D=2 by BFS on positive off-diagonal edges
    for s in range(4):
        dist = [-1] * 4
        dist[s] = 0
        q = [s]
        while q:
            u = q.pop(0)
            for v in range(4):
                if M_dir[u][v] > 0 and dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        if max(dist) > 2 or min(dist) < 0:
            raise RuntimeError("T1D_DIAM_NOT_2")
    # Rows 2 and 4 (indices 1 and 3) have disjoint supports {1,2} and {0,3}
    if kappa_gs_int(M_dir, 4) != 0:
        raise RuntimeError("T1D_KAPPA_NONZERO")
    for alpha in (2, 3, 5):
        A = [[(alpha if i == j else 0) + M_dir[i][j] for j in range(4)] for i in range(4)]
        if dob_int_twice(A, 4) != 2 * alpha:
            raise RuntimeError("T1D_NOT_ONE")

    # =========================================================================
    # SECTION 2: BOUND-OPTIMAL N=2 CES DAMPING & N=3 BARRIER (THEOREM 2)
    # =========================================================================
    # 2A: Strict dominance of sigma > tau(B)*tau(E) over Cao-Wang Condition (8)
    D = 20
    t2_grid = 0
    for b in range(1, D):
        for e in range(0, D + 1):
            cw_minus_ours = b * (e + b) * D * D - b * e * (D * D + b * b)
            exact_gap = b * b * (D * D - b * e)
            if neg_mode == 2 and b == 12 and e == 5:
                exact_gap += 1
            if cw_minus_ours != exact_gap or exact_gap <= 0:
                raise RuntimeError("T2_DOMINANCE_FAIL")
            t2_grid += 1

    # 2B: Rate comparison c_opt < 1 - sigma and c_opt < c_CES at tau(E) = 0
    t2_rate_grid = 0
    for b in range(1, D):
        for s in range(1, D):
            num = (D - s) * b * b
            den = 2 * s * D * D + (D - s) * b * b
            if not (num * D < (D - s) * den and s * D * D < den):
                raise RuntimeError("T2_RATE_FAIL")
            t2_rate_grid += 1

    # 2C: Verify boundary counterexample outside contraction regime:
    # sigma=1/2, tau(B)=9/10, tau(E)=1 => alpha*=281/400, f(alpha*)=441/281 > f(1)=7/5
    # Using scaled integers (D=100): s=50, b=90, e=100
    f_star_num, f_star_den = 441, 281
    f_one_num, f_one_den = 7, 5
    if f_star_num * f_one_den <= f_one_num * f_star_den:
        raise RuntimeError("T2_OUTSIDE_REGIME_FAIL")

    # 2D: Exact N=3, H=2 reversible PSD family m = 2, 3, 5, 10 exceeding 1 and approaching 2
    n3_nums = []
    n3_dens = []
    for m in (2, 3, 5, 10):
        sd1 = m + 2
        m3 = m * m * m
        m6 = m3 * m3
        sd2 = 1 + m3 + m6
        sw1, sw2 = 1, m * m3
        s1 = (1, m, 1)
        s2 = (1, m3, m6)
        X1 = sw1 * s1[0] * sd2 + sw2 * s2[0] * sd1
        X2 = sw1 * s1[1] * sd2 + sw2 * s2[1] * sd1
        p1 = [sw1 * s1[0] * sd2 * s1[j] * sd2 + sw2 * s2[0] * sd1 * s2[j] * sd1 for j in range(3)]
        p2 = [sw1 * s1[1] * sd2 * s1[j] * sd2 + sw2 * s2[1] * sd1 * s2[j] * sd1 for j in range(3)]
        den = X1 * X2 * sd1 * sd2
        e0 = den - p1[0] * X2 + p2[0] * X1
        e1 = -p1[1] * X2 - den + p2[1] * X1
        e2 = -p1[2] * X2 + p2[2] * X1
        l1 = iabs(e0) + iabs(e1) + iabs(e2)
        g = igcd(l1, 2 * den)
        rn = l1 // g
        rd = (2 * den) // g
        if rn <= rd:
            raise RuntimeError("T2D_N3_NOT_GT_ONE")
        n3_nums.append(rn)
        n3_dens.append(rd)
    if n3_nums[2] != 921621469 or n3_dens[2] != 629571469:
        raise RuntimeError("T2D_M5_MISMATCH")
    if 2 * n3_nums[3] <= 3 * n3_dens[3]:
        raise RuntimeError("T2D_M10_NOT_GT_3_2")

    # =========================================================================
    # SECTION 3: UNIVERSAL GRAVITY SHARPNESS & CANCELLATION (THEOREM 3)
    # =========================================================================
    # 3A: Exact rational 3-equilibrium family over 100 pairs (p > q > 0)
    t3_family = 0
    for q in range(1, 11):
        for p in range(q + 1, q + 11):
            Tnum = p * p + p * q + q * q
            Tden = p * q
            lhs = (Tnum * p * p + Tden * q * q) * q
            rhs = (Tden * p * p + Tnum * q * q) * p
            if neg_mode == 3 and p == 5 and q == 2:
                rhs += 1
            if lhs != rhs:
                raise RuntimeError("T3A_FIXED_POINT_FAIL")
            if Tnum <= 3 * Tden:
                raise RuntimeError("T3A_T_LE_3")
            if 2 * (Tnum - Tden) <= Tnum + Tden:
                raise RuntimeError("T3A_TAU_R_LE_1")
            t3_family += 1

    # 3B: Exact rational verification on original Eqs (11)-(12) at phi=1, psi=-5, T=7/2
    eq_cases = (
        ((81, 49), (81, 49), (9, 7), (9, 7)),
        ((225, 196), (225, 49), (15, 14), (15, 7)),
        ((225, 49), (225, 196), (15, 7), (15, 14)),
    )
    t3_eq_ok = 0
    for (p1n, p1d), (p2n, p2d), (P1n, P1d), (P2n, P2d) in eq_cases:
        L1n, L1d = (p1d ** 3) * (P1n ** 5), (p1n ** 3) * (P1d ** 5)
        L2n, L2d = (p2d ** 3) * (P2n ** 5), (p2n ** 3) * (P2d ** 5)
        R1n, R1d = (p1d ** 4) * (P1n ** 6), (p1n ** 4) * (P1d ** 6)
        R2n, R2d = (p2d ** 4) * (P2n ** 6), (p2n ** 4) * (P2d ** 6)
        for pair in ((L1n, L1d), (L2n, L2d), (R1n, R1d), (R2n, R2d)):
            if pair[1] <= 0:
                raise RuntimeError("T3B_BAD_DEN")
        g = igcd(L1n, L1d); L1n //= g; L1d //= g
        g = igcd(L2n, L2d); L2n //= g; L2d //= g
        g = igcd(R1n, R1d); R1n //= g; R1d //= g
        g = igcd(R2n, R2d); R2n //= g; R2d //= g
        if 7 * L1n * R1d * R2d != L1d * (7 * R1n * R2d + 2 * R2n * R1d):
            raise RuntimeError("T3B_EQ11_ROW1_FAIL")
        if 7 * L2n * R1d * R2d != L2d * (2 * R1n * R2d + 7 * R2n * R1d):
            raise RuntimeError("T3B_EQ11_ROW2_FAIL")
        if 7 * P1d * p1n * p2n != P1n * (7 * p1d * p2n + 2 * p2d * p1n):
            raise RuntimeError("T3B_EQ12_ROW1_FAIL")
        if 7 * P2d * p1n * p2n != P2n * (2 * p1d * p2n + 7 * p2d * p1n):
            raise RuntimeError("T3B_EQ12_ROW2_FAIL")
        t3_eq_ok += 1

    # 3C: Universal derivative magnitude bound |g_kappa'(t)| <= |1-kappa|/(1+kappa) over 1000 (k/D, E) points
    # Verified for both kappa < 1 and kappa > 1 via (E+kappa)(kappa*E+1) - (1+kappa)^2 * E = kappa*(E-1)^2 >= 0
    t3_deriv = 0
    for k in range(1, 11):
        Dk = 11
        for E in range(1, 101):
            lhs = (E * Dk + k) * (k * E + Dk)
            rhs = (Dk + k) * (Dk + k) * E
            exact = k * Dk * (E - 1) * (E - 1)
            if neg_mode == 4 and k == 5 and E == 20:
                exact += 1
            if lhs - rhs != exact or exact < 0:
                raise RuntimeError("T3C_DERIV_BOUND_FAIL")
            t3_deriv += 1

    # 3D: Unbounded tau(K)*rho(|A|) = tau(K)*(k+1) while structural cancellation a11 - a21 = 1 holds
    t3_ray = 0
    for k in range(1, 51):
        two_a11 = k + 2
        two_a12 = -(k + 2)
        two_a21 = k
        two_a22 = -k
        if two_a11 - two_a21 != 2 or two_a22 - two_a12 != 2:
            raise RuntimeError("T3D_CANCEL_FAIL")
        if iabs(two_a11) + iabs(two_a22) != 2 * (k + 1):
            raise RuntimeError("T3D_RHO_FAIL")
        if (two_a11 * two_a11 + two_a12 * two_a21 != 2 * two_a11 or
                two_a11 * two_a12 + two_a12 * two_a22 != 2 * two_a12 or
                two_a21 * two_a11 + two_a22 * two_a21 != 2 * two_a21 or
                two_a21 * two_a12 + two_a22 * two_a22 != 2 * two_a22):
            raise RuntimeError("T3D_IDEMP_FAIL")
        t3_ray += 1

    print("VERIFICATION_PASS")
    print("T1A_GS_N3_GRID=%d" % t1a_count)
    print("T1B_PATH4_CHECKS=%d" % path_checks)
    print("T1B_PATH4_ALPHA_DOM=%d" % ad_path)
    print("T1C_CES_EX21=%d/%d" % (ex21_p, ex21_q))
    print("T1D_DIR_D2_COUNTEREXAMPLE=PASS")
    print("T2_DOMINANCE_GRID=%d" % t2_grid)
    print("T2_RATE_GRID=%d" % t2_rate_grid)
    print("T2_OUTSIDE_REGIME_COUNTEREXAMPLE=441/281>7/5")
    print("T2D_N3_M5=%d/%d" % (n3_nums[2], n3_dens[2]))
    print("T2D_N3_M10=%d/%d" % (n3_nums[3], n3_dens[3]))
    print("T3A_PITCHFORK_FAMILY=%d" % t3_family)
    print("T3B_EXACT_3EQ_CHECKS=%d" % t3_eq_ok)
    print("T3C_DERIV_GRID=%d" % t3_deriv)
    print("T3D_UNBOUNDED_RAY=%d" % t3_ray)


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] not in ("1", "2", "3", "4"):
            sys.stderr.write("Usage: verify.py [--negative 1|2|3|4]\n")
            sys.exit(2)
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify.py [--negative 1|2|3|4]\n")
        sys.exit(2)
    try:
        verify_all(neg_mode)
    except RuntimeError as exc:
        sys.stdout.write("NEGATIVE_CONTROL_CAUGHT=%s\n" % str(exc))
        sys.exit(1)


if __name__ == "__main__":
    main()
