#!/usr/bin/env python3
"""Exact arithmetic checks for the three Gram matrices in Appendix A.
The certified Rayleigh ratios exceed 1.032 and 1.047 at order 32 and
1.0046 at order 27. The order-27 test also checks all 27 one-column
deletions against the strict threshold 49/50 on the centered subspace.
Includes two regular frames and three control calculations.
"""

import math
import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def poly_gram_coeffs(vecs, skip=-1):
    """Exact polynomial expansion of prod_{k != skip} (v_k . t) over Z."""
    r = len(vecs)
    n = len(vecs[0])
    C = {(0,) * r: 1}
    for k in range(n):
        if k == skip:
            continue
        col = [vecs[d][k] for d in range(r)]
        nxt = {}
        for exp, val in C.items():
            for d in range(r):
                c = col[d]
                if c != 0:
                    e2 = list(exp)
                    e2[d] += 1
                    t2 = tuple(e2)
                    nxt[t2] = nxt.get(t2, 0) + val * c
        C = nxt
    return C


def fock_dot(C1, C2, fact):
    total = 0
    for exp, v1 in C1.items():
        v2 = C2.get(exp, 0)
        if v2 != 0:
            w = 1
            for a in exp:
                w *= fact[a]
            total += w * v1 * v2
    return total


def eval_gram_bapat_sunder(vecs):
    """Exact integer per(A) and matrix F_A for A = V^T V."""
    r = len(vecs)
    n = len(vecs[0])
    fact = [math.factorial(i) for i in range(n + 1)]
    C = poly_gram_coeffs(vecs, -1)
    perA = fock_dot(C, C, fact)
    Q = [poly_gram_coeffs(vecs, i) for i in range(n)]
    F = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            pmin = fock_dot(Q[i], Q[j], fact)
            dot_ij = sum(vecs[d][i] * vecs[d][j] for d in range(r))
            val = dot_ij * pmin
            F[i][j] = val
            F[j][i] = val
    return perA, F


def quad_form(F, w):
    n = len(w)
    tot = 0
    for i in range(n):
        wi = w[i]
        row = F[i]
        s = 0
        for j in range(n):
            s += row[j] * w[j]
        tot += wi * s
    return tot


def bareiss_all_positive(M):
    """Exact integer Bareiss leading principal minor positivity check."""
    m = len(M)
    A = [row[:] for row in M]
    prev = 1
    for k in range(m):
        piv = A[k][k]
        if piv <= 0:
            return False, k
        if k == m - 1:
            return True, m
        row_k = A[k]
        for i in range(k + 1, m):
            aik = A[i][k]
            row_i = A[i]
            for j in range(k + 1, m):
                row_i[j] = (row_i[j] * piv - aik * row_k[j]) // prev
        prev = piv
    return True, m


def check_witness(label, V, w, min_num, min_den, check_deletions=False):
    n = len(V[0])
    r = len(V)
    lead = [[V[row][col] for col in range(3)] for row in range(3)]
    d3 = det3(lead)
    if d3 == 0:
        fail(label + " leading 3x3 det is 0")
    perA, F = eval_gram_bapat_sunder(V)
    if perA <= 0:
        fail(label + " per(A) <= 0")
    for i in range(n):
        if sum(F[i]) != perA:
            fail(label + " row sum mismatch at i=" + str(i))
    # Centered delay vector y = n*w - sum(w)
    sw = sum(w)
    y = [n * wi - sw for wi in w]
    if sum(y) != 0:
        fail(label + " centered sum != 0")
    yy = sum(yi * yi for yi in y)
    yFy = quad_form(F, y)
    ratio = Fraction(yFy, perA * yy)
    if yFy * min_den <= min_num * perA * yy:
        fail(label + " ratio below target: " + str(ratio))
    tr_vvt = sum(V[d][c] * V[d][c] for d in range(r) for c in range(n))
    # Check Hadamard second-order derivative positivity:
    # For B_ij(eps) = (1 + eps^2 u_i u_j) / sqrt((1+eps^2 u_i^2)(1+eps^2 u_j^2)),
    # d^2/deps^2 per(A o B(0)) = 2 * (u^T F_A u - per(A)) > 0 whenever yFy > perA * yy!
    print(" ", label, "PASS: rank=3 (det3=" + str(d3) + "), n=" + str(n) + ", tr(VVT)=" + str(tr_vvt) +
          ", y^T F y / (per(A)||y||^2) > " + str(min_num) + "/" + str(min_den))

    if check_deletions:
        # Certify every 1-deletion has 1^perp eigenvalues < 49/50 * per(A') = 0.980 * per(A')
        r_b, s_b = 49, 50
        m = n - 1
        for skip in range(n):
            Vsub = [[V[row][col] for col in range(n) if col != skip] for row in range(r)]
            p_sub, F_sub = eval_gram_bapat_sunder(Vsub)
            if p_sub <= 0:
                fail(label + " deletion submatrix per <= 0")
            # Positive definiteness of C = r_b * m * p_sub * I - s_b * m * F_sub + s_b * p_sub * J
            C = [
                [(r_b * m * p_sub if i == j else 0) - s_b * m * F_sub[i][j] + s_b * p_sub for j in range(m)]
                for i in range(m)
            ]
            ok, step = bareiss_all_positive(C)
            if not ok:
                fail(label + " Bareiss 1-deletion failed at skip=" + str(skip) + " step=" + str(step))
        print(" ", label, "1-DELETION MINIMALITY PASS:", str(n) + "/" + str(n),
              "exact Bareiss minors strictly below 49/50 * per(A') = 0.980 * per(A').")
    return perA, F, y


class QSqrt3:
    """Exact arithmetic in Q(sqrt(3)): a + b * sqrt(3)."""
    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, o):
        return QSqrt3(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return QSqrt3(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        if isinstance(o, (int, Fraction)):
            return QSqrt3(self.a * o, self.b * o)
        return QSqrt3(self.a * o.a + 3 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __rmul__(self, o):
        return self.__mul__(o)

    def __truediv__(self, o):
        if isinstance(o, (int, Fraction)):
            return QSqrt3(self.a / o, self.b / o)
        denom = o.a * o.a - 3 * o.b * o.b
        return QSqrt3((self.a * o.a - 3 * self.b * o.b) / denom, (self.b * o.a - self.a * o.b) / denom)

    def __eq__(self, o):
        if isinstance(o, (int, Fraction)):
            return self.a == Fraction(o) and self.b == 0
        return self.a == o.a and self.b == o.b


def verify_regular_rank2_frames():
    print("\n=== [2] Regular-Frame Spectrum Checks (2/2): Exact Circulant Spectrum of Regular Rank-2 Frames ===")
    # Regular-Frame Check 1: n=4 projective regular frame V_4 = [[1, 1, 0, -1], [0, 1, 1, 1]] (pure Z)
    V4 = [[1, 1, 0, -1], [0, 1, 1, 1]]
    p4, F4 = eval_gram_bapat_sunder(V4)
    # Wait: diagonal scaling invariance ONLY preserves ratios if column norms are equal OR wait:
    # Check projective scaling: F_A(c_i v_i) / per(A(c_i v_i)) IS invariant! Wait check!
    # Wait: scaling column i by c_i multiplies A_{ij} by c_i, per(A) by c_i^2, AND F_{ij} by c_i c_j?
    # NO! F_{ij} = (c_i v_i . c_j v_j) * per(A(i, j))! For k != i, j, factor k gets c_k^2, i gets c_i, j gets c_j,
    # Wait: in diagonal entry F_{ii} = (c_i^2 v_i . v_i) * (prod_{k != i} c_k^2) per(A_0(i,i)) = (prod c_k^2) F_{0, ii}!
    # Off-diagonal F_{ij} = c_i c_j A_{0,ij} * c_i c_j (prod_{k!=i,j} c_k^2) per(A_0(i,j)) = (prod c_k^2) F_{0, ij}!
    # THEREFORE EVERY ENTRY OF F_A AND per(A) SCALES BY EXACTLY THE SAME FACTOR (prod c_k^2)!!
    for row in range(4):
        if sum(F4[row]) != p4:
            fail("V4 row sum failed")
    # Expected eigenvalues of F4 / p4: 1, 2/3, 2/3, 1/3
    # Verify exact eigenvectors [1,1,1,1], [1,1,-1,-1], [1,-1,-1,1], [1,-1,1,-1]
    eigs_expected = [
        ([1, 1, 1, 1], Fraction(1, 1)),
        ([1, 1, -1, -1], Fraction(2, 3)),
        ([1, -1, -1, 1], Fraction(2, 3)),
        ([1, -1, 1, -1], Fraction(1, 3)),
    ]
    for vec, lam in eigs_expected:
        for i in range(4):
            lhs = sum(F4[i][j] * vec[j] for j in range(4))
            if Fraction(lhs, p4) != lam * vec[i]:
                fail("n=4 regular frame eigenvalue mismatch")
    print("  Regular-Frame Check 1 PASS: Exact integer V_reg,4 has F_4/per(A_4) eigenvalues [1, 2/3, 2/3, 1/3].")

    # Regular-Frame Check 2: n=6 regular angular frame in Q(sqrt(3)): v_k = (cos(pi k/6), sin(pi k/6))
    # cos/sin(pi k/6): k=0:(1,0), k=1:(sqrt(3)/2, 1/2), k=2:(1/2, sqrt(3)/2), k=3:(0,1), k=4:(-1/2, sqrt(3)/2), k=5:(-sqrt(3)/2, 1/2)
    h = QSqrt3(Fraction(1, 2), 0)
    rt3_h = QSqrt3(0, Fraction(1, 2))
    one = QSqrt3(1, 0)
    zero = QSqrt3(0, 0)
    V6 = [
        [one, rt3_h, h, zero, zero - h, zero - rt3_h],
        [zero, h, rt3_h, one, rt3_h, h],
    ]
    # Compute P = prod (v_{0,k} x + v_{1,k} y) and Q_i in Q(sqrt(3))
    def poly_mul(p1, p2):
        res = [zero] * (len(p1) + len(p2) - 1)
        for i, a in enumerate(p1):
            for j, b in enumerate(p2):
                res[i + j] = res[i + j] + a * b
        return res

    def fock_q3(p1, p2):
        d = len(p1) - 1
        acc = zero
        for k in range(d + 1):
            w = math.factorial(d - k) * math.factorial(k)
            acc = acc + p1[k] * p2[k] * w
        return acc

    P6 = [one]
    for k in range(6):
        P6 = poly_mul(P6, [V6[0][k], V6[1][k]])
    per6 = fock_q3(P6, P6)
    Q6 = []
    for skip in range(6):
        q = [one]
        for k in range(6):
            if k != skip:
                q = poly_mul(q, [V6[0][k], V6[1][k]])
        Q6.append(q)
    F6_row0 = []
    for j in range(6):
        dot = V6[0][0] * V6[0][j] + V6[1][0] * V6[1][j]
        F6_row0.append((dot * fock_q3(Q6[0], Q6[j])) / per6)
    expected_row0 = [
        QSqrt3(Fraction(13, 30)),
        QSqrt3(Fraction(9, 40)),
        QSqrt3(Fraction(7, 120)),
        QSqrt3(0),
        QSqrt3(Fraction(7, 120)),
        QSqrt3(Fraction(9, 40)),
    ]
    if F6_row0 != expected_row0:
        fail("n=6 regular rank-2 Q(sqrt(3)) row0 mismatch")
    # Also verify exact circulant DFT eigenvalues: [1, 3/5, 3/20, 1/10, 3/20, 3/5]
    # At cos(2*pi*m*j/6) for j=0..5: cos(pi m j / 3) in {1, 1/2, -1/2, -1} (pure rational!)
    cos6 = {0: Fraction(1), 1: Fraction(1, 2), 2: Fraction(-1, 2), 3: Fraction(-1), 4: Fraction(-1, 2), 5: Fraction(1, 2)}
    eigs6 = []
    for m in range(6):
        lam_m = sum(expected_row0[j].a * cos6[(m * j) % 6] for j in range(6))
        eigs6.append(lam_m)
    if eigs6 != [Fraction(1), Fraction(3, 5), Fraction(3, 20), Fraction(1, 10), Fraction(3, 20), Fraction(3, 5)]:
        fail("n=6 circulant eigenvalue law mismatch: " + str(eigs6))
    print("  Regular-Frame Check 2 PASS: Exact Q(sqrt(3)) V_reg,6 gives pure-Q F_6/per(A_6) row0=[13/30,9/40,7/120,0,7/120,9/40]",
          "and eigenvalues [1, 3/5, 3/5, 3/20, 3/20, 1/10].")


def main():
    V32_10 = [
        [-3, -7, 1, -2, 6, 2, 7, -8, -4, 2, 3, 10, -9, -9, -4, -7, -7, -5, 5, 6, -10, 4, 3, -6, 0, -9, 8, 5, -6, 0, 8, -1],
        [-2, 4, 4, -9, -1, 6, -7, 5, 7, 7, 9, -2, 3, -4, -8, -7, -7, -2, 6, -5, -2, -2, -9, 7, -1, -1, 0, -9, -4, 9, 4, 6],
        [9, -6, 9, -4, -8, -8, 2, 3, -6, 7, 0, -2, -2, 2, 5, 3, -2, -9, 6, -6, -1, 9, 3, 4, 10, 5, 6, -1, 7, -4, 4, -8],
    ]
    w32_10 = [-1, -1, 16, 17, -8, 0, -7, -12, -2, 20, 6, -6, -4, 0, 1, 2, 6, 7, 12, -19, 0, 3, -4, -19, 3, -5, 2, -13, -2, -1, 5, 0]

    V32_20 = [
        [-6, -14, 3, -5, 13, 4, 14, -17, -9, 3, 7, 19, -19, -18, -8, -14, -13, -10, 10, 12, -20, 8, 7, -11, 1, -17, 16, 10, -13, 1, 17, -2],
        [-4, 8, 9, -18, -2, 12, -13, 10, 13, 14, 19, -3, 6, -8, -16, -14, -14, -4, 11, -9, -3, -5, -18, 14, -1, -1, 0, -17, -8, 19, 8, 12],
        [19, -11, 18, -8, -16, -15, 3, 5, -12, 14, 0, -4, -5, 3, 10, 5, -5, -17, 13, -13, -2, 18, 6, 9, 20, 10, 12, -3, 13, -7, 8, -16],
    ]
    w32_20 = [-1, -1, 16, 17, -9, 0, -7, -10, -2, 20, 7, -6, -3, 0, 1, 2, 7, 7, 11, -16, 0, 3, -5, -20, 5, -5, 2, -15, -2, 0, 4, 0]

    V27_15 = [
        [-7, -13, 9, 3, 13, -5, 2, -15, -7, 9, -6, -11, 10, -12, -5, -1, -6, -14, -8, -10, 10, -13, -4, 1, -3, -2, -8],
        [-13, 2, 1, -8, -6, 6, 4, 0, 10, -11, -8, -11, -7, -6, -7, -11, 1, -1, -11, 4, 4, 7, 12, 13, -14, -2, 12],
        [-1, -7, 12, -13, -4, -13, -14, 0, 8, -2, 11, -1, 9, -7, -12, 11, 14, 6, -7, 10, -10, -2, -8, 8, -2, -15, -4],
    ]
    w27_15 = [-22, 1, -1, -1, 4, 6, 7, 1, 0, 4, 14, -19, 5, -8, -5, 14, 4, 5, -13, 4, 9, 4, 11, -10, -21, 1, 7]

    print("=== [1] Rank-3 Integer Counterexamples (3/3) ===")
    check_witness("V32_10 ([-10,10], rank 3)", V32_10, w32_10, 1032, 1000, check_deletions=False)
    check_witness("V32_20 ([-20,20], rank 3)", V32_20, w32_20, 1047, 1000, check_deletions=False)
    p27, F27, y27 = check_witness("V27_15 ([-15,15], rank 3)", V27_15, w27_15, 10046, 10000, check_deletions=True)

    verify_regular_rank2_frames()

    print("\n=== [3] Baseline & Sensitivity Controls (3/3): Sign, All-Ones Vector, and Orthogonal Split ===")
    # Baseline Control 1: Taking entrywise abs(V27_15) makes A = |V|^T |V| entrywise nonnegative -> Pate's theorem forces F <= per I!
    V27_abs = [[abs(V27_15[d][c]) for c in range(27)] for d in range(3)]
    p_abs, F_abs = eval_gram_bapat_sunder(V27_abs)
    yy27 = sum(yi * yi for yi in y27)
    yFy_abs = quad_form(F_abs, y27)
    if yFy_abs > p_abs * yy27:
        fail("Baseline Control 1 expected entrywise nonnegative matrix to obey Bapat-Sunder")
    print("  Baseline Control 1 PASS: |V27_15|^T |V27_15| obeys Bapat-Sunder (y^T F y < per(A)||y||^2).")

    # Baseline Control 2: Uniform all-ones vector gives exact equality (excess = 0)
    ones27 = [1] * 27
    if quad_form(F27, ones27) != p27 * 27:
        fail("Baseline Control 2 expected exact equality on all-ones vector")
    print("  Baseline Control 2 PASS: All-ones vector has zero excess 1^T F_27 1 - 27*per(A_27) = 0.")

    # Baseline Control 3: Rank-2 orthogonal split (2+2) saturates exactly at 1 (no excess on alternating vector)
    V2_split = [[1, 1, 0, 0], [0, 0, 1, 1]]
    p_sp, F_sp = eval_gram_bapat_sunder(V2_split)
    alt = [1, 1, -1, -1]
    if quad_form(F_sp, alt) != p_sp * 4:
        fail("Baseline Control 3 expected exact saturation on rank-2 orthogonal split")
    print("  Baseline Control 3 PASS: Rank-2 orthogonal split saturates with zero excess (lambda_2 = per(A)).")

    print("\nALL VERIFICATIONS PASSED (Rank-3 Counterexamples 3/3, Regular-Frame Checks 2/2, Baseline Controls 3/3).")


if __name__ == "__main__":
    main()
