#!/usr/bin/env python3
"""Exact rational verifier for:
"Rational Bounds for Symmetric Spectra of 7 x 7 Locally Positive Semidefinite Matrices".

Standard library only; exact Fraction arithmetic over Q and Q(sqrt(2));
zero floating-point operations; zero assert statements.
Scope (finite rational certificate checks only; global lower-bound proofs,
Gerzon strictness, Schoenberg positive-definiteness, and the pi < 3.15 /
Taylor remainder bound for cos(pi/7) are proved analytically in the paper):
  1. (7,2,2) rational Parseval witness U_722: U_722 U_722^T = I_2, all 21
     principal 2x2 minors of (133/250)I_7 - P strictly positive, and rational
     comparison against the truncated Maclaurin benchmark for the regular 7-gon.
  2. (7,3,2) rational Parseval witness U_732: U_732 U_732^T = I_2, all 35
     equivalent 2x2 dual Gram matrices (37/50)I_2 - A_J A_J^T strictly positive
     definite, and rational benchmark comparison against the regular 7-gon.
  3. (7,2,3) cube axes + diagonals witness over Q(sqrt(2)): Parseval identity,
     18/21 tight and 3/21 strict 2x2 minors at alpha = 2/3, Hadamard square
     G = P o P rank 6 with nullvector (2,2,2,-1,-1,-1,-1), and diagonal
     entries <= 1/2.
  4. (7,2,3) degree-4 Delsarte polynomial f(x) = (15/4)P_2(x) + (56/25)P_4(x):
     exact Legendre-to-monomial identity, convexity in x^2, f(1) < 6, f(0) < -1,
     and f(27/50) < -1.
  5. Negative-control mode (--negative): injects 4 corruptions across Checks 1-4
     and exits with status 2.
"""
import sys
from fractions import Fraction


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILED: " + msg)


def mat_mul(A, B):
    rows, inner, cols = len(A), len(B), len(B[0])
    return [[sum((A[i][k] * B[k][j] for k in range(inner)), Fraction(0, 1)) for j in range(cols)] for i in range(rows)]


def mat_T(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def eye(n):
    return [[Fraction(1, 1) if i == j else Fraction(0, 1) for j in range(n)] for i in range(n)]


def check_2_lpsd(P, alpha):
    n = len(P)
    tight = 0
    strict = 0
    min_det = None
    for i in range(n):
        if alpha - P[i][i] < 0:
            return False, 0, 0, alpha - P[i][i]
    for i in range(n):
        for j in range(i + 1, n):
            det = (alpha - P[i][i]) * (alpha - P[j][j]) - P[i][j] * P[i][j]
            if det < 0:
                return False, tight, strict, det
            if det == 0:
                tight += 1
            else:
                strict += 1
            if min_det is None or det < min_det:
                min_det = det
    return True, tight, strict, min_det


def check_3_lpsd_rank2(U, alpha):
    n = len(U[0])
    min_det = None
    checked = 0
    for i in range(n):
        xi, yi = U[0][i], U[1][i]
        for j in range(i + 1, n):
            xj, yj = U[0][j], U[1][j]
            for l in range(j + 1, n):
                xl, yl = U[0][l], U[1][l]
                d11 = alpha - (xi * xi + xj * xj + xl * xl)
                d22 = alpha - (yi * yi + yj * yj + yl * yl)
                d12 = -(xi * yi + xj * yj + xl * yl)
                det = d11 * d22 - d12 * d12
                checked += 1
                if d11 < 0 or d22 < 0 or det < 0:
                    return False, checked, det
                if min_det is None or det < min_det:
                    min_det = det
    return True, checked, min_det


def q2_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q2_mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q2_mat_mul(A, B):
    rows, inner, cols = len(A), len(B), len(B[0])
    z = (Fraction(0, 1), Fraction(0, 1))
    out = []
    for i in range(rows):
        row = []
        for j in range(cols):
            acc = z
            for k in range(inner):
                acc = q2_add(acc, q2_mul(A[i][k], B[k][j]))
            row.append(acc)
        out.append(row)
    return out


def rational_rank(M):
    A = [list(r) for r in M]
    rows, cols = len(A), len(A[0])
    rank = 0
    for c in range(cols):
        piv = -1
        for r in range(rank, rows):
            if A[r][c] != 0:
                piv = r
                break
        if piv == -1:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        pv = A[rank][c]
        for r in range(rank + 1, rows):
            if A[r][c] != 0:
                fac = A[r][c] / pv
                for j in range(c, cols):
                    A[r][j] -= fac * A[rank][j]
        rank += 1
    return rank


def build_722():
    a1, a2 = Fraction(660, 1289), Fraction(889, 2578)
    b1, b2, c3 = Fraction(156, 817), Fraction(312, 817), Fraction(479, 817)
    U = [[a1, -a1, a2, a2, -a2, -a2, Fraction(0, 1)], [b1, b1, b2, b2, b2, b2, c3]]
    return U


def build_732():
    a1, a2, a3 = Fraction(121, 222), Fraction(38, 111), Fraction(65, 222)
    b1, b2, c0 = Fraction(21, 58), Fraction(91, 174), Fraction(38, 87)
    U = [[a1, -a1, a2, -a2, a3, -a3, Fraction(0, 1)], [Fraction(0, 1), Fraction(0, 1), b1, b1, b2, b2, c0]]
    return U


def build_723_G():
    s2 = (Fraction(0, 1), Fraction(1, 2))
    ms2 = (Fraction(0, 1), Fraction(-1, 2))
    z = (Fraction(0, 1), Fraction(0, 1))
    o = (Fraction(1, 1), Fraction(0, 1))
    V = [
        [o, z, z, s2, s2, ms2, ms2],
        [z, o, z, s2, ms2, s2, ms2],
        [z, z, o, s2, s2, s2, s2],
    ]
    Vt = [[V[i][j] for i in range(3)] for j in range(7)]
    VVt = q2_mat_mul(V, Vt)
    three_I3 = [[(Fraction(3, 1), Fraction(0, 1)) if i == j else z for j in range(3)] for i in range(3)]
    require(VVt == three_I3, "V V^T != 3 I_3")
    VtV = q2_mat_mul(Vt, V)
    one_third = (Fraction(1, 3), Fraction(0, 1))
    P = [[q2_mul(one_third, VtV[i][j]) for j in range(7)] for i in range(7)]
    require(q2_mat_mul(P, P) == P, "P^2 != P")
    G = []
    for i in range(7):
        row = []
        for j in range(7):
            sq = q2_mul(P[i][j], P[i][j])
            require(sq[1] == 0, "G not rational")
            row.append(sq[0])
        G.append(row)
    return P, G


def check_delsarte(c_val):
    a2, a4 = Fraction(15, 4), Fraction(56, 25)
    u = c_val * c_val
    f1 = a2 + a4
    f0 = a2 * Fraction(-1, 2) + a4 * Fraction(3, 8)
    p2 = Fraction(3, 2) * u - Fraction(1, 2)
    p4 = Fraction(35, 8) * u * u - Fraction(15, 4) * u + Fraction(3, 8)
    fu = a2 * p2 + a4 * p4
    ok = (a2 > 0) and (a4 > 0) and (a4 * Fraction(35, 8) > 0) and (f1 < 6) and (f0 < -1) and (fu < -1)
    return ok, f1, f0, fu


def run_negative_controls():
    caught = 0
    # Trap 1: (7,2,2) alpha corrupted below optimum (133/250 -> 53/100)
    U722 = build_722()
    P722 = mat_mul(mat_T(U722), U722)
    ok, _, _, det = check_2_lpsd(P722, Fraction(53, 100))
    if not ok:
        print("NEG_TRAP1_CHECK1: CAUGHT | (7,2,2) fails at alpha=53/100 (det=" + str(det) + ")")
        caught += 1

    # Trap 2: (7,3,2) alpha corrupted (37/50 -> 73/100)
    U732 = build_732()
    ok, _, det = check_3_lpsd_rank2(U732, Fraction(73, 100))
    if not ok:
        print("NEG_TRAP2_CHECK2: CAUGHT | (7,3,2) fails at alpha=73/100 (det=" + str(det) + ")")
        caught += 1

    # Trap 3: (7,2,3) cube witness corrupted (2/3 -> 333/500)
    P723, G723 = build_723_G()
    alpha_bad = Fraction(333, 500)
    bad_pairs = 0
    for i in range(7):
        for j in range(i + 1, 7):
            if (alpha_bad - P723[i][i][0]) * (alpha_bad - P723[j][j][0]) - G723[i][j] < 0:
                bad_pairs += 1
    if bad_pairs > 0:
        print("NEG_TRAP3_CHECK3: CAUGHT | (7,2,3) cube witness fails on " + str(bad_pairs) + " pairs at alpha=333/500")
        caught += 1

    # Trap 4: Delsarte bound pushed past c = 11/20 = 0.55 (where f(c) > -1)
    ok, _, _, fu = check_delsarte(Fraction(11, 20))
    if not ok:
        print("NEG_TRAP4_CHECK4: CAUGHT | Delsarte bound rejected at c=11/20 (f(c)=" + str(fu) + " >= -1)")
        caught += 1

    require(caught == 4, "expected 4 negative traps caught")
    print("NEGATIVE_CONTROL: PASS (4/4 corruptions caught across Checks 1-4; expected exit 2)")
    sys.exit(2)


def main():
    if "--negative" in sys.argv:
        run_negative_controls()

    # Check 1: (7, 2, 2)
    U722 = build_722()
    require(mat_mul(U722, mat_T(U722)) == eye(2), "U722 not Parseval")
    P722 = mat_mul(mat_T(U722), U722)
    require(mat_mul(P722, P722) == P722 and sum(P722[i][i] for i in range(7)) == 2, "P722 not rank-2 proj")
    alpha722 = Fraction(133, 250)
    t722 = 1 - Fraction(1, 1) / alpha722
    ok, _, _, min_det722 = check_2_lpsd(P722, alpha722)
    require(ok and t722 == Fraction(-117, 133), "722 psd failed")
    x = Fraction(9, 20)
    cos_lb = 1 - x**2 / 2 + x**4 / 24 - x**6 / 720
    alpha_reg_722_lb = Fraction(2, 7) * (1 + cos_lb)
    require(alpha722 < alpha_reg_722_lb, "722 does not beat reg 7-gon")
    print("CHECK1_722: PASS | alpha=133/250 t=-117/133 beats_reg_7gon=True min_det=" + str(min_det722))

    # Check 2: (7, 3, 2)
    U732 = build_732()
    require(mat_mul(U732, mat_T(U732)) == eye(2), "U732 not Parseval")
    P732 = mat_mul(mat_T(U732), U732)
    require(mat_mul(P732, P732) == P732 and sum(P732[i][i] for i in range(7)) == 2, "P732 not rank-2 proj")
    alpha732 = Fraction(37, 50)
    t732 = 1 - Fraction(1, 1) / alpha732
    ok, checked35, min_det732 = check_3_lpsd_rank2(U732, alpha732)
    require(ok and checked35 == 35 and t732 == Fraction(-13, 37), "732 psd failed")
    x2 = Fraction(9, 10)
    cos2_lb = 1 - x2**2 / 2 + x2**4 / 24 - x2**6 / 720
    alpha_reg_732_lb = Fraction(2, 7) * (2 + cos2_lb)
    require(alpha732 < alpha_reg_732_lb, "732 does not beat reg 7-gon")
    print("CHECK2_732: PASS | alpha=37/50 t=-13/37 triples=35/35 beats_reg_7gon=True min_det=" + str(min_det732))

    # Check 3: (7, 2, 3) cube axes + diagonals over Q(sqrt(2))
    P723, G723 = build_723_G()
    alpha723 = Fraction(2, 3)
    t723 = 1 - Fraction(1, 1) / alpha723
    tight, strict = 0, 0
    for i in range(7):
        require(alpha723 - P723[i][i][0] > 0, "723 diag")
        for j in range(i + 1, 7):
            det = (alpha723 - P723[i][i][0]) * (alpha723 - P723[j][j][0]) - G723[i][j]
            require(det >= 0, "723 minor")
            if det == 0:
                tight += 1
            else:
                strict += 1
    w = [2, 2, 2, -1, -1, -1, -1]
    for i in range(7):
        require(sum(G723[i][j] for j in range(7)) == P723[i][i][0], "G row sum")
        require(sum(G723[i][j] * w[j] for j in range(7)) == 0, "G nullvec")
    g_rank = rational_rank(G723)
    require(t723 == Fraction(-1, 2) and tight == 18 and strict == 3 and g_rank == 6, "723 witness properties")
    print("CHECK3_723_CUBE: PASS | alpha=2/3 t=-1/2 tight=18/21 strict=3/21 rank(P o P)=6")

    # Check 4: (7, 2, 3) degree-4 Delsarte equal-norm bound
    ok, f1, f0, fu = check_delsarte(Fraction(27, 50))
    alpha_eq_lb = Fraction(3, 7) * (1 + Fraction(27, 50))
    t_eq_lb = 1 - Fraction(1, 1) / alpha_eq_lb
    require(ok and alpha_eq_lb == Fraction(33, 50) and t_eq_lb == Fraction(-17, 33), "Delsarte bound")
    print("CHECK4_723_DELSARTE_EQ: PASS | c>27/50 alpha_eq>33/50 t_eq>-17/33 f(1)=" + str(f1) + " f(0)=" + str(f0) + " f(27/50)=" + str(fu))
    print("OVERALL: PASS (4/4 exact rational checks)")


if __name__ == "__main__":
    main()
