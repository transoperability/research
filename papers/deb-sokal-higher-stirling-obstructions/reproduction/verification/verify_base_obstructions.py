#!/usr/bin/env python3
"""
Higher-Order Stirling Obstructions — Exact-rational Independent Verifier
Target: Bishal Deb & Alan D. Sokal, arXiv:2507.18959v1
  "Higher-order Stirling cycle and subset triangles:
   Total positivity, continued fractions and real-rootedness"

Exact-rational discipline (Pure Python 3.9+):
  0 float literals/names, 0 assert, 0 try, 0 '/', 0 '//', 0 bit_count().
  Dual-mode parity (-I -B == -I -B -O) and --negative RC=1 control.
"""

import ast
import sys
from fractions import Fraction


def exact_div(num, den):
    q, rem = divmod(num, den)
    if rem != 0:
        sys.stderr.write("FATAL: non-exact division\n")
        sys.exit(2)
    return q


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def self_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    banned_type = "flo" + "at"
    counts = {
        "float": 0,
        "assert": 0,
        "try": 0,
        "div": 0,
        "floordiv": 0,
        "bit_count": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned_type:
            counts["float"] += 1
        elif isinstance(node, ast.Name) and node.id == banned_type:
            counts["float"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.Try):
            counts["try"] += 1
        elif isinstance(node, ast.Div):
            counts["div"] += 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            counts["bit_count"] += 1
    total = (
        counts["float"]
        + counts["assert"]
        + counts["try"]
        + counts["div"]
        + counts["floordiv"]
        + counts["bit_count"]
    )
    if total != 0:
        fail("AST exact-rational violation: " + str(counts))
    return counts


def fact(n):
    res = 1
    i = 2
    while i <= n:
        res *= i
        i += 1
    return res


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    i = 1
    while i <= k:
        num *= (n - k + i)
        den *= i
        i += 1
    return exact_div(num, den)


def build_C(r, N):
    C = [[0] * (N + 1) for _ in range(N + 1)]
    C[0][0] = 1
    fr1 = fact(r - 1)
    n = 1
    while n <= N:
        k = 1
        while k <= n:
            m = n + (r - 1) * k - 1
            C[n][k] = fr1 * binom(m, r - 1) * C[n - 1][k - 1] + m * C[n - 1][k]
            k += 1
        n += 1
    return C


def build_S(r, N):
    S = [[0] * (N + 1) for _ in range(N + 1)]
    S[0][0] = 1
    n = 1
    while n <= N:
        k = 1
        while k <= n:
            m = n + (r - 1) * k - 1
            S[n][k] = binom(m, r - 1) * S[n - 1][k - 1] + k * S[n - 1][k]
            k += 1
        n += 1
    return S


def det_bareiss(mat):
    n = len(mat)
    A = [row[:] for row in mat]
    prev = 1
    sign = 1
    k = 0
    while k < n - 1:
        if A[k][k] == 0:
            r = k + 1
            swapped = False
            while r < n:
                if A[r][k] != 0:
                    A[k], A[r] = A[r], A[k]
                    sign = -sign
                    swapped = True
                    break
                r += 1
            if not swapped:
                return 0
        piv = A[k][k]
        i = k + 1
        while i < n:
            j = k + 1
            while j < n:
                A[i][j] = exact_div(A[i][j] * piv - A[i][k] * A[k][j], prev)
                j += 1
            i += 1
        prev = piv
        k += 1
    return sign * A[n - 1][n - 1]


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        ai = a[i]
        if ai != 0:
            j = 0
            while j < len(b):
                res[i + j] += ai * b[j]
                j += 1
        i += 1
    return res


def poly_add(a, b, sign):
    L = len(a) if len(a) >= len(b) else len(b)
    res = [0] * L
    i = 0
    while i < len(a):
        res[i] += a[i]
        i += 1
    j = 0
    while j < len(b):
        res[j] += sign * b[j]
        j += 1
    return res


def poly_det3(M):
    t1 = poly_mul(M[0][0], poly_add(poly_mul(M[1][1], M[2][2]), poly_mul(M[1][2], M[2][1]), -1))
    t2 = poly_mul(M[0][1], poly_add(poly_mul(M[1][0], M[2][2]), poly_mul(M[1][2], M[2][0]), -1))
    t3 = poly_mul(M[0][2], poly_add(poly_mul(M[1][0], M[2][1]), poly_mul(M[1][1], M[2][0]), -1))
    return poly_add(poly_add(t1, t2, -1), t3, 1)


def main():
    neg_mode = ("--negative" in sys.argv)
    counts = self_ast_audit()
    print("AST_EXACT_COUNTS:", counts)

    # 1. Theorem 1a: Exact counterexample at (r, n) = (3, 3)
    S3 = build_S(3, 60)
    if S3[3][1] != 1 or S3[3][2] != 35 or S3[3][3] != 280:
        fail("S^(3) row 3 mismatch")
    disc_33 = S3[3][2] * S3[3][2] - 4 * S3[3][1] * S3[3][3]
    if disc_33 != 105:
        fail("s_{3,3} discriminant mismatch")
    if neg_mode:
        # Negative control: falsely claim s_{3,3}(x) has non-real roots (disc < 0)
        if not (disc_33 < 0):
            fail("NEGATIVE_CONTROL_TRIGGERED: s_{3,3}(x) has Delta=105>0 (all real roots)")
    print("THM1A_S33_COUNTEREXAMPLE: row=(1,35,280), Delta=105>0 (PASS)")

    # 2. Theorem 1b & 1c: Quadratic real-rootedness (n=3..60) & cubic transition (n=4..900)
    quad_ok = 0
    n = 3
    while n <= 60:
        Aq = binom(n - 1, 2) * S3[n][n]
        Bq = (n - 2) * S3[n][n - 1]
        Cq = S3[n][n - 2]
        if Bq * Bq - 4 * Aq * Cq <= 0:
            fail("Quadratic discriminant not positive at n=" + str(n))
        quad_ok += 1
        n += 1
    cubic_neg = 0
    cubic_pos = 0
    n = 4
    while n <= 900:
        q3 = (
            9 * (n ** 5)
            - 7227 * (n ** 4)
            + 25199 * (n ** 3)
            - 24357 * (n ** 2)
            - 360 * n
            + 6800
        )
        if n <= 799:
            if not (q3 < 0):
                fail("Q3 not negative at n=" + str(n))
            cubic_neg += 1
        else:
            if not (q3 > 0):
                fail("Q3 not positive at n=" + str(n))
            cubic_pos += 1
        n += 1
    # Verify exact cubic discriminant from recurrence matches Q3 sign for n=4..60
    n = 4
    while n <= 60:
        A = binom(n - 1, 3) * S3[n][n]
        B = binom(n - 2, 2) * S3[n][n - 1]
        C = (n - 3) * S3[n][n - 2]
        D = S3[n][n - 3]
        dc = 18 * A * B * C * D - 4 * (B ** 3) * D + (B ** 2) * (C ** 2) - 4 * A * (C ** 3) - 27 * (A ** 2) * (D ** 2)
        if not (dc < 0):
            fail("Recurrence cubic discriminant not negative at n=" + str(n))
        n += 1
    print("THM1BC_DERIV_SPECTRUM: quad_pos=" + str(quad_ok) + "/58, cubic_neg_4..799=" + str(cubic_neg) + "/796, cubic_pos_800..900=" + str(cubic_pos) + "/101 (PASS)")

    # 3. Theorem 1d: Exact Newton power sums from true S^(3) recurrence for n=4..60
    cs_ok = 0
    h3_ok = 0
    p6_ok = 0
    p4_neg_ge25 = 0
    n = 4
    while n <= 60:
        # True e_j = S3[n][n-j] / S3[n][n]
        e = [Fraction(1, 1)]
        j = 1
        while j <= 6:
            if j < n:
                e.append(Fraction(S3[n][n - j], S3[n][n]))
            else:
                e.append(Fraction(0, 1))
            j += 1
        # Verify exact rational formula for e_1..e_4 against true recurrence!
        d1 = 3 * n - 1
        d2 = 3 * n - 2
        d4 = 3 * n - 4
        d5 = 3 * n - 5
        d7 = 3 * n - 7
        e1_f = Fraction(n - 1, 2 * d1)
        e2_f = Fraction((n - 2) * (5 * n - 7), 40 * d2 * d1)
        e3_f = Fraction((n - 3) * (n - 2) * (5 * n * n - 21 * n + 20), 80 * d5 * d4 * d2 * d1)
        e4_f = Fraction((n - 4) * (n - 3) * (175 * (n ** 3) - 1470 * (n ** 2) + 3829 * n - 2990), 22400 * d7 * d5 * d4 * d2 * d1)
        if e[1] != e1_f or e[2] != e2_f or e[3] != e3_f or e[4] != e4_f:
            fail("Closed-form e_1..e_4 mismatch at n=" + str(n))
        # Newton power sums p_0..p_6
        p = [Fraction(n - 1, 1)]
        m = 1
        while m <= 6:
            sgn = 1 if (m % 2 == 1) else -1
            val = Fraction(sgn * m, 1) * e[m]
            j = 1
            while j < m:
                sj = 1 if (j % 2 == 1) else -1
                val = val + Fraction(sj, 1) * e[j] * p[m - j]
                j += 1
            p.append(val)
            m += 1
        cs = p[2] * p[4] - p[3] * p[3]
        pcs_poly = (
            2952 * (n ** 8) - 34632 * (n ** 7) + 165650 * (n ** 6) - 419154 * (n ** 5)
            + 610114 * (n ** 4) - 521117 * (n ** 3) + 256166 * (n ** 2) - 67420 * n + 6975
        )
        cs_f = Fraction(-2 * pcs_poly, 875 * d7 * (d5 ** 2) * (d4 ** 2) * (d2 ** 3) * (d1 ** 4))
        if cs != cs_f or not (cs < 0):
            fail("Cauchy-Schwarz mismatch or non-negative at n=" + str(n))
        cs_ok += 1
        h3 = (
            p[0] * (p[2] * p[4] - p[3] * p[3])
            - p[1] * (p[1] * p[4] - p[2] * p[3])
            + p[2] * (p[1] * p[3] - p[2] * p[2])
        )
        ph3_poly = (
            8280 * (n ** 7) - 90504 * (n ** 6) + 408544 * (n ** 5) - 986056 * (n ** 4)
            + 1359979 * (n ** 3) - 1049052 * (n ** 2) + 401065 * n - 52200
        )
        h3_f = Fraction(-(n - 3) * (n - 2) * ph3_poly, 3500 * d7 * (d5 ** 2) * (d4 ** 2) * (d2 ** 3) * (d1 ** 4))
        if h3 != h3_f or not (h3 < 0):
            fail("Hermite 3x3 mismatch or non-negative at n=" + str(n))
        h3_ok += 1
        if not (p[6] < 0):
            fail("p_6 not negative at n=" + str(n))
        p6_ok += 1
        if n >= 25:
            if not (p[4] < 0):
                fail("p_4 not negative at n=" + str(n))
            p4_neg_ge25 += 1
        n += 1
    print(
        "THM1D_POWER_SUM_OBSTRUCTIONS: cs_neg=" + str(cs_ok) + "/57, hermite3_neg="
        + str(h3_ok) + "/57, p6_neg=" + str(p6_ok) + "/57, p4_neg_25..60="
        + str(p4_neg_ge25) + "/36 (PASS)"
    )

    # 4. Theorem 2: Exact [x^5] of 3x3 Hankel minor of s_{r,n}(x) for r=1..20
    hankel_ok = 0
    r = 1
    while r <= 20:
        Sr = build_S(r, 5)
        H = [[Sr[ni + ki][:ni + ki + 1] for ki in range(3)] for ni in range(1, 4)]
        det_p = poly_det3(H)
        c5 = det_p[5] if len(det_p) > 5 else 0
        B2 = binom(2 * r, r)
        num = -(B2 * B2) * (r - 2) * (r - 1) * (r * r + 11 * r + 6)
        den = 4 * (r + 1) * ((r + 2) ** 2) * (r + 3)
        c5_f = exact_div(num, den)
        if c5 != c5_f:
            fail("Hankel [x^5] mismatch at r=" + str(r))
        if r <= 2 and c5 != 0:
            fail("Hankel [x^5] nonzero for r<=2")
        if r >= 3 and not (c5 < 0):
            fail("Hankel [x^5] not negative at r=" + str(r))
        hankel_ok += 1
        r += 1
    print("THM2_HANKEL_X5_EXACT: matched=" + str(hankel_ok) + "/20 (r=1..2 zero, r=3..20 strictly negative) (PASS)")

    # 5. Theorem 3: Non-TP of C_rev^(r) and S_rev^(r) for all r >= 3
    C3 = build_C(3, 6)
    crev4 = [[C3[ni][ni - j] if j <= ni else 0 for j in range(4)] for ni in range(2, 6)]
    det_c3 = det_bareiss(crev4)
    if det_c3 != -470292480:
        fail("C_rev^(3) 4x4 minor mismatch: " + str(det_c3))
    srev7 = [[S3[ni][ni - j] if j <= ni else 0 for j in range(7)] for ni in range(5, 12)]
    det_s3 = det_bareiss(srev7)
    if det_s3 != -25252003038040307484398192106640032750000000000:
        fail("S_rev^(3) 7x7 minor mismatch: " + str(det_s3))
    nt_r4_ok = 0
    r = 4
    while r <= 20:
        Cr = build_C(r, 3)
        Sr = build_S(r, 3)
        mc = Cr[2][2] * Cr[3][2] - Cr[2][1] * Cr[3][3]
        ms = Sr[2][2] * Sr[3][2] - Sr[2][1] * Sr[3][3]
        if not (mc < 0 and ms < 0):
            fail("2x2 non-TP minor failed at r=" + str(r))
        nt_r4_ok += 1
        r += 1
    print("THM3_NON_TP: C_rev3_4x4=" + str(det_c3) + ", S_rev3_7x7=" + str(det_s3) + ", r4..20_2x2_neg=" + str(nt_r4_ok) + "/17 (PASS)")

    # 6. Theorem 4: Sharpness of r <= 5 log-concavity boundary
    lc_c_ok = 0
    lc_s_ok = 0
    r = 6
    while r <= 20:
        Cr = build_C(r, 3)
        if not (Cr[3][2] * Cr[3][2] - Cr[3][1] * Cr[3][3] < 0):
            fail("C^(r) row 3 LC did not fail at r=" + str(r))
        lc_c_ok += 1
        if r == 6:
            S6 = build_S(6, 4)
            if S6[3][2] * S6[3][2] - S6[3][1] * S6[3][3] != 85800:
                fail("S^(6) row 3 LC value mismatch")
            if S6[4][2] * S6[4][2] - S6[4][1] * S6[4][3] != -1010295:
                fail("S^(6) row 4 LC failure value mismatch")
            lc_s_ok += 1
        else:
            Sr = build_S(r, 3)
            if not (Sr[3][2] * Sr[3][2] - Sr[3][1] * Sr[3][3] < 0):
                fail("S^(r) row 3 LC did not fail at r=" + str(r))
            lc_s_ok += 1
        r += 1
    print("THM4_LC_SHARPNESS: C_r6..20_fail=" + str(lc_c_ok) + "/15, S_r6..20_fail=" + str(lc_s_ok) + "/15 (PASS)")
    print("ALL_CHECKS_PASSED_EXACT_RATIONAL")


if __name__ == "__main__":
    main()
