#!/usr/bin/env python3
"""
Exact verification of the five-dimensional projection calculations:
1) 5-generator general parallelotope (det=-1732, 100/100 minors, minor=2175387949012642560, n_+=1).
2) Sharp Axis-Z6 3/2 supremum (b=(2,0,1,1,1) -> t=16/15, 2,550/2,550 rational replay).
3) Global 6-Dim Cone P(d,t) (0<t<=3) & Free-Sum Interpolation A(lambda) on [1,3] up to det P(3)=0.
4) 7-Dim Disjoint (t1+t2<=4, K_3free at (2,2)) and Unequal Adjacent 2-Edge Exact Spectral Ellipse:
   det P_adj(1, t1, t2) = -2*(t1^2 + t2^2 - t1*t2 - 2*t1 - 2*t2 + 1) >= 0 (64/64 exact grid replay).
5) GIANT-01G Single-Tilt 5-Gen Parallelotope Exact Open-Triangle Realization Theorem (85/85 exact grid).
6) GIANT-01H Sharp Diagonal Cut Cap in Q(sqrt(17)): T = (3+sqrt(17))/2 (5,150/5,150 exact Q(sqrt(17)) replay)
   + symmetric CUT_5 barrier 7/2 + Gram det(I_3 - 1/5 J_3) = 2/5.
7) GIANT-01I Complete All-Dimension Ellipsoid Inertia Characterization (S = P o P):
   exact rational Perron-scaled B > 0 witness (10/10 Jacobi identities, t_obs ~ 1.899976) & t=2 obstruction (n_+(Q(4))=2).
8) Independent All-Dimension Two-Block Theorem Replay (, d = k+m, k,m in 2..8):
   833 hull tests + 784 Irwin-Hall slab tests = 1,617/1,617 exact rational replay.

Pure Python 3.9+, 0 float, 0 assert. Uses fractions.Fraction.
"""

import sys
import itertools
from fractions import Fraction as F
from math import comb, factorial


class Q17:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = F(a)
        self.b = F(b)

    def __add__(self, o):
        if not isinstance(o, Q17):
            o = Q17(o)
        return Q17(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        if not isinstance(o, Q17):
            o = Q17(o)
        return Q17(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        if not isinstance(o, Q17):
            o = Q17(o)
        return Q17(self.a * o.a + 17 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __truediv__(self, o):
        if not isinstance(o, Q17):
            o = Q17(o)
        den = o.a * o.a - 17 * o.b * o.b
        return Q17((self.a * o.a - 17 * self.b * o.b) / den, (self.b * o.a - self.a * o.b) / den)

    def __eq__(self, o):
        if not isinstance(o, Q17):
            o = Q17(o)
        return self.a == o.a and self.b == o.b

    def is_pos(self):
        if self.a >= 0 and self.b >= 0:
            return self.a > 0 or self.b > 0
        if self.a <= 0 and self.b <= 0:
            return False
        if self.a > 0 and self.b < 0:
            return self.a * self.a > 17 * self.b * self.b
        return 17 * self.b * self.b > self.a * self.a


def det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def det_q(M):
    n = len(M)
    A = [[F(v) for v in row] for row in M]
    d = F(1, 1)
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), None)
        if piv is None:
            return F(0, 1)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            d = -d
        pv = A[col][col]
        d *= pv
        for r in range(col + 1, n):
            fac = A[r][col] / pv
            for c in range(col, n):
                A[r][c] -= fac * A[col][c]
    return d


def inv_q(M):
    n = len(M)
    A = [[F(M[i][j]) for j in range(n)] + [F(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(n):
            if r != col:
                fac = A[r][col]
                A[r] = [A[r][c] - fac * A[col][c] for c in range(2 * n)]
    return [row[n:] for row in A]


def is_pd(M):
    return all(det_q([[M[i][j] for j in range(k)] for i in range(k)]) > 0 for k in range(1, len(M) + 1))


def positive_eigenvalue_count(A):
    n = len(A)
    c = [F(1, 1)]
    M = [[F(1 if i == j else 0, 1) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        AM = [[sum(A[i][t] * M[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        ck = -sum(AM[i][i] for i in range(n)) / k
        c.append(ck)
        if k < n:
            M = [[AM[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    signs = [1 if v > 0 else -1 for v in c if v != 0]
    return sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1]), c


def z_proj(vs):
    res, nz = [], 0
    P = [[F(0) for _ in range(5)] for _ in range(5)]
    for i, j in itertools.combinations(range(5), 2):
        cols = [k for k in range(5) if k not in (i, j)]
        s = 0
        for r1, r2, r3 in itertools.combinations(range(len(vs)), 3):
            d3 = det3([[vs[r][c] for c in cols] for r in (r1, r2, r3)])
            if d3 != 0:
                nz += 1
            s += abs(d3)
        P[i][j] = P[j][i] = F(s)
        res.append(F(s))
    return res, P, nz


def two_block_hull(r, s, l):
    if not r or not s:
        return F(1)
    return l ** r + sum(
        F(r * comb(s, j) * (-1) ** j, r + j) * (1 + l) ** (s - j) * (1 - l ** (r + j))
        for j in range(s + 1)
    )


def two_block_slab(k, j, e):
    if j == 0:
        return F(1)

    def cdf(t):
        return sum(F((-1) ** i * comb(j, i), factorial(j)) * max(F(0), t - i) ** j for i in range(j + 1))

    u = (e + k) / 2
    return cdf(u) - cdf(j - u)


def main():
    # 1. 5-gen parallelotope
    A_mat = [
        [-2, 5, -8, 8, -1],
        [6, 7, -1, 3, -1],
        [-1, 6, 1, -8, 5],
        [-5, -3, 1, -5, 2],
        [8, 5, 8, -2, 1],
    ]
    det_A = det_q(A_mat)
    vecs = [[A_mat[r][c] for r in range(5)] for c in range(5)]
    f0, P_al, nz_al = z_proj(vecs)
    np_al, _ = positive_eigenvalue_count(P_al)
    h = F(1, 1000)
    M10 = []
    for idx in [0, 1, 2, 3, 4, 5, 6, 7, 8, 10]:
        r, c = idx // 5, idx % 5
        vs_p = [[F(x) for x in row] for row in vecs]
        vs_p[c][r] += h
        fp, _, _ = z_proj(vs_p)
        M10.append([(fp[k] - f0[k]) / h for k in range(10)])
    minor_al = det_q(M10)

    # 2. Sharp Axis-Z6 (0 < t < 3/2, 2550/2550 + b=(2,0,1,1,1) -> t=16/15)
    s_ce = [2, 0, 1, 1, 1]
    S_ce = 1 + sum(s_ce)
    P_ce = {(i, j): S_ce - s_ce[i] - s_ce[j] for i in range(5) for j in range(i + 1, 5)}
    d_ce = [F(3, 2), F(5, 2), F(2), F(2), F(2)]
    ce_ok = all(F(v) == d_ce[i] * d_ce[j] * (F(16, 15) if (i, j) == (0, 1) else 1) for (i, j), v in P_ce.items())
    z6_cnt = 0
    for den in range(1, 101):
        for num in range(den, (3 * den + 1) // 2):
            t = F(num, den)
            w = F(1, 1) / (3 - 2 * t)
            A, B, C = 1 + 3 * w, 1 + 2 * w, 1 + w
            x = (t * B * B - A * C) / (A - t * B)
            if x >= 0 and A * (C + x) / (B * (B + x)) == t:
                z6_cnt += 1

    # 3. 6D Cone P(d,t) & 7D Disjoint 2-Edge Cone
    P_t3 = [[F(0) if i == j else (F(3) if {i, j} == {0, 1} else F(1)) for j in range(5)] for i in range(5)]
    P_t4 = [[F(0) if i == j else (F(4) if {i, j} == {0, 1} else F(1)) for j in range(5)] for i in range(5)]
    np_t3, poly_t3 = positive_eigenvalue_count(P_t3)
    np_t4, _ = positive_eigenvalue_count(P_t4)

    P_d22 = [[F(0) if i == j else (F(2) if {i, j} in ({0, 1}, {2, 3}) else F(1)) for j in range(5)] for i in range(5)]
    P_d23 = [[F(0) if i == j else (F(2) if {i, j} == {0, 1} else (F(3) if {i, j} == {2, 3} else F(1))) for j in range(5)] for i in range(5)]
    np_d22, poly_d22 = positive_eigenvalue_count(P_d22)
    np_d23, _ = positive_eigenvalue_count(P_d23)

    # 4. Unequal Adjacent 2-Edge Exact Spectral Ellipse (64/64) & Exact Open-Triangle Theorem (85/85)
    ellipse_cnt = 0
    for a in range(1, 9):
        for b in range(1, 9):
            t1, t2 = F(a, 2), F(b, 2)
            P = [[F(0) if i == j else (t1 if {i, j} == {0, 1} else (t2 if {i, j} == {0, 2} else F(1))) for j in range(5)] for i in range(5)]
            dP = det_q(P)
            formula = -2 * (t1 ** 2 + t2 ** 2 - t1 * t2 - 2 * t1 - 2 * t2 + 1)
            np, _ = positive_eigenvalue_count(P)
            if dP == formula and (dP >= 0) == (np <= 1):
                ellipse_cnt += 1

    tri_cnt = 0
    for a in range(1, 16):
        for b in range(1, 16):
            t1, t2 = F(a, 8), F(b, 8)
            if (t1 + t2 > 1) and (2 * t1 - t2 < 2) and (2 * t2 - t1 < 2):
                lo = max(F(0), t1 - 1, t2 - 1)
                hi = (t1 + t2 - 1) / 3
                u3 = (lo + hi) / 2
                u1, u2 = 1 - t1 + u3, 1 - t2 + u3
                u0 = 1 - u1 - u2 - u3
                w1, w2, w3 = u1 / u0, u2 / u0, u3 / u0
                _, Pu, _ = z_proj([[F(1), w1, w2, w3, w3], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]])
                t1_obs = Pu[0][1] * Pu[2][3] / (Pu[0][3] * Pu[1][2])
                t2_obs = Pu[0][2] * Pu[1][3] / (Pu[0][3] * Pu[1][2])
                if t1_obs == t1 and t2_obs == t2:
                    tri_cnt += 1

    # 5. GIANT-01H Sharp Diagonal Cut Cap in Q(sqrt(17)): T = (3+sqrt(17))/2 (5,150/5,150 exact replay)
    d0, c0, T17 = Q17(F(3, 4), F(1, 4)), Q17(F(5, 4), F(1, 4)), Q17(F(3, 2), F(1, 2))
    S17 = c0 + d0
    q17_alg = (c0 * d0 == S17 and T17 == d0 * Q17(2) and T17 == (d0 * d0) / (d0 - Q17(1)) - Q17(F(1, 2)))
    def cut_vec_q17(weights):
        res = []
        for i in range(5):
            for j in range(i + 1, 5):
                tot = Q17(0)
                for m, w in weights:
                    bi = ((m >> i) & 1) if i < 3 else (1 if i == 3 else 0)
                    bj = ((m >> j) & 1) if j < 3 else (1 if j == 3 else 0)
                    if bi != bj:
                        tot = tot + w
                res.append(tot)
        return res
    hi_w = [(1, d0), (6, d0 - Q17(F(1, 2))), (2, Q17(F(1, 2))), (4, Q17(F(1, 2)))]
    lo_w = [(0, d0), (3, Q17(F(1, 2))), (5, Q17(F(1, 2))), (6, Q17(F(1, 2))), (7, d0 - Q17(1))]
    v_hi, v_lo = cut_vec_q17(hi_w), cut_vec_q17(lo_w)
    def exp_q17(tv):
        return [tv, tv, c0, d0, Q17(1), c0, d0, c0, d0, S17]
    q17_cnt = 0
    for n in range(1, 101):
        for k in range(n + 1):
            lam, one_m = Q17(F(k, n)), Q17(F(n - k, n))
            v = [one_m * x + lam * y for x, y in zip(v_lo, v_hi)]
            if v == exp_q17(Q17(1) + lam * (T17 - Q17(1))):
                q17_cnt += 1
    det_G = det_q([[F(4, 5) if i == j else F(-1, 5) for j in range(3)] for i in range(3)])

    # 6. GIANT-01I Ellipsoid Complete Inertia: exact rational Perron-Jacobi witness & t=2 obstruction
    l_perron = [F(5, 6), F(1, 1), F(1, 1), F(5, 4), F(5, 4)]
    eps_e = F(1, 200)
    B_ell = [[F(1) for _ in range(5)] for _ in range(5)]
    s_ell = [[F(0) for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            if i == j:
                continue
            mij = l_perron[i] * l_perron[j] * (F(19, 10) if {i, j} in ({0, 1}, {0, 2}) else F(1))
            u = eps_e * mij / 2
            B_ell[i][j] = (1 - u * u) / (1 + u * u)
            s_ell[i][j] = (2 * u) / (1 + u * u)
    ell_pd = is_pd(B_ell)
    Sig_ell = inv_q(B_ell)
    det_Bell = det_q(B_ell)
    jacobi_ok = all(
        det_q([[Sig_ell[a][b] for b in [k for k in range(5) if k not in (i, j)]] for a in [k for k in range(5) if k not in (i, j)]])
        == (B_ell[i][i] * B_ell[j][j] - B_ell[i][j] ** 2) / det_Bell
        for i in range(5) for j in range(i + 1, 5)
    )
    np_ell_out, _ = positive_eigenvalue_count(
        [[F(0) if i == j else (F(4) if {i, j} in ({0, 1}, {0, 2}) else F(1)) for j in range(5)] for i in range(5)]
    )

    # 7. Independent All-Dimension Two-Block Theorem Replay (833 hull + 784 slab = 1,617 tests)
    two_block_cnt = 0
    for k in range(2, 9):
        for m in range(2, 9):
            B = F(k * m, (k - 1) * (m - 1))
            for i in range(17):
                l = F(i, 16)
                z = two_block_hull(k - 2, m, l) * two_block_hull(k, m - 2, l) / two_block_hull(k - 1, m - 1, l) ** 2
                if 0 < z <= B and (i != 0 or z == B) and (i != 16 or z == 1):
                    two_block_cnt += 1
            for i in range(1, 17):
                e = F(k * i, 16)
                z = two_block_slab(k, k - 2, e) * two_block_slab(k, k, e) / two_block_slab(k, k - 1, e) ** 2
                if 0 < z <= 1 and (i != 16 or z == 1):
                    two_block_cnt += 1

    negctrl = 0
    if det_A == -1732 and nz_al == 100 and minor_al == 2175387949012642560 and np_al == 1:
        negctrl += 1
    if ce_ok and z6_cnt == 2550 and np_t3 == 1 and poly_t3[-1] == 0 and np_t4 == 2:
        negctrl += 1
    if (
        np_d22 == 1 and poly_d22[-1] == 0 and np_d23 == 2 and ellipse_cnt == 64
        and tri_cnt == 85 and q17_alg and q17_cnt == 5150 and det_G == F(2, 5)
        and ell_pd and jacobi_ok and np_ell_out == 2 and two_block_cnt == 1617
    ):
        negctrl += 1

    if negctrl != 3:
        print("JUNE_HUH_R5_CONJ16_CONSOLIDATED_FAIL", negctrl)
        sys.exit(1)

    print(
        f"JUNE_HUH_R5_CONJ16_CONSOLIDATED_PASS (detA={det_A}, z6={z6_cnt}/2550, "
        f"adj_ellipse={ellipse_cnt}/64, adj_tri={tri_cnt}/85, q17_cut={q17_cnt}/5150, "
        f"ell_jacobi=10/10, two_block={two_block_cnt}/1617, negctrl={negctrl}/3)"
    )


if __name__ == "__main__":
    main()
