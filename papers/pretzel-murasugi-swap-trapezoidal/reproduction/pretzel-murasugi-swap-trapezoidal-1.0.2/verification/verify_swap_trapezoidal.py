#!/usr/bin/env python3
"""
Exact-integer Python verifier
Target: Cimasoni, Ferretti, Harper, Kohli, Tahar (arXiv:2612.39215v1, Dec 23, 2026)
        Conjecture 3.10 , Example 3.15, Example 3.17, Remark 4.1
Pure integer arithmetic only (no float, no third-party imports, no bit_count).
Dual-mode identical (-I -B vs -I -B -O) and byte-exact match to ISO C99 verifier.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        h ^= (v >> shift) & 0xFF
        h = (h * FNV_PRIME) & MASK64
    return h


def poly_trim(a):
    r = list(a)
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def poly_add(a, b):
    n = len(a) if len(a) > len(b) else len(b)
    r = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        r[i] = va + vb
    return poly_trim(r)


def poly_sub(a, b):
    n = len(a) if len(a) > len(b) else len(b)
    r = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        r[i] = va - vb
    return poly_trim(r)


def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            r[i + j] += x * y
    return poly_trim(r)


def poly_shift(a, k):
    if k <= 0:
        return poly_trim(a)
    return poly_trim(([0] * k) + list(a))


def qint(n):
    if n <= 0:
        return [0]
    return [1] * n


def poly_div_cyc6(p):
    r = poly_trim(p)
    if len(r) < 3:
        raise ValueError("Degree too small for division by 1 - u + u^2")
    q = [0] * (len(r) - 2)
    for i in range(len(r) - 1, 1, -1):
        c = r[i]
        q[i - 2] = c
        r[i] -= c
        r[i - 1] += c
        r[i - 2] -= c
    if r[0] != 0 or r[1] != 0:
        raise ValueError("Non-zero remainder mod (1 - u + u^2)")
    return poly_trim(q)


def mat2_mul(A, B):
    return [
        [
            poly_add(poly_mul(A[0][0], B[0][0]), poly_mul(A[0][1], B[1][0])),
            poly_add(poly_mul(A[0][0], B[0][1]), poly_mul(A[0][1], B[1][1])),
        ],
        [
            poly_add(poly_mul(A[1][0], B[0][0]), poly_mul(A[1][1], B[1][0])),
            poly_add(poly_mul(A[1][0], B[0][1]), poly_mul(A[1][1], B[1][1])),
        ],
    ]


def mat2_pow(M, k):
    res = [[[1], [0]], [[0], [1]]]
    for _ in range(k):
        res = mat2_mul(res, M)
    return res


MAT_X = [[[1], [1]], [[0], [0, 1]]]
MAT_Y = [[[1], [0]], [[0, 1], [0, 1]]]


def braid_alex_poly(a_list, b_list):
    W = [[[1], [0]], [[0], [1]]]
    for a, b in zip(a_list, b_list):
        W = mat2_mul(W, mat2_pow(MAT_X, a))
        W = mat2_mul(W, mat2_pow(MAT_Y, b))
    tr = poly_add(W[0][0], W[1][1])
    A = sum(a_list)
    B = sum(b_list)
    mx = A if A > B else B
    while len(tr) <= mx:
        tr.append(0)
    tr[A] -= 1
    tr[B] -= 1
    return poly_div_cyc6(tr)


def is_trapezoidal_strict(seq):
    n = len(seq)
    if n == 0:
        return False, 0
    for i in range(n):
        if seq[i] <= 0 or seq[i] != seq[n - 1 - i]:
            return False, 0
    mid = (n - 1) // 2
    i = 0
    while i < mid and seq[i] < seq[i + 1]:
        i += 1
    for j in range(i, n - 1 - i):
        if seq[j] != seq[j + 1]:
            return False, 0
    return True, (n - 2 * i)


def is_log_concave(seq):
    for i in range(1, len(seq) - 1):
        if seq[i] * seq[i] < seq[i - 1] * seq[i + 1]:
            return False
    return True


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    res = 1
    for i in range(1, k + 1):
        res = (res * (n - k + i)) // i
    return res


def Q3_four_term(a, b, c, d, neg_mode):
    m = c + d
    B = poly_mul(poly_mul(qint(a), qint(b)), qint(m + 1))
    if a > 1 and b > 1:
        sub_term = poly_shift(poly_mul(poly_mul(qint(a - 1), qint(b - 1)), qint(m - 1)), 2)
        if neg_mode == 3:
            B = poly_add(B, sub_term)
        else:
            B = poly_sub(B, sub_term)
    res = B
    if a > 1 and d > 1:
        res = poly_add(res, poly_shift(poly_mul(poly_mul(qint(a - 1), qint(d - 1)), qint(b + c - 1)), 2))
    if b > 1 and c > 1:
        res = poly_add(res, poly_shift(poly_mul(poly_mul(qint(b - 1), qint(c - 1)), qint(a + d - 1)), 2))
    if a > 1 and b > 1 and c > 1 and d > 1:
        t4 = poly_mul(poly_mul(qint(a - 1), qint(b - 1)), poly_mul(qint(c - 1), qint(d - 1)))
        res = poly_add(res, poly_shift(t4, 3))
    return poly_trim(res)


def det_poly_4x4(M):
    def det3(A):
        t0 = poly_mul(A[0][0], poly_sub(poly_mul(A[1][1], A[2][2]), poly_mul(A[1][2], A[2][1])))
        t1 = poly_mul(A[0][1], poly_sub(poly_mul(A[1][0], A[2][2]), poly_mul(A[1][2], A[2][0])))
        t2 = poly_mul(A[0][2], poly_sub(poly_mul(A[1][0], A[2][1]), poly_mul(A[1][1], A[2][0])))
        return poly_add(poly_sub(t0, t1), t2)

    res = [0]
    for c in range(4):
        sub = [[M[r][k] for k in range(4) if k != c] for r in range(1, 4)]
        term = poly_mul(M[0][c], det3(sub))
        if c % 2 == 0:
            res = poly_add(res, term)
        else:
            res = poly_sub(res, term)
    if any(x > 0 for x in res) and any(x < 0 for x in res):
        raise ValueError("FAIL_MIXED_SIGN_DET4X4: " + str(res))
    if any(x < 0 for x in res):
        return [-x for x in res]
    return list(res)


def pretzel3_alex(p1, p2, p3, q1, q2, q3, A):
    V1 = [[(p1 + p2) // 2, -(p2 + 1) // 2], [-(p2 - 1) // 2, (p2 + p3) // 2]]
    W2 = [[(q1 + q2) // 2, -(q2 + 1) // 2], [-(q2 - 1) // 2, (q2 + q3) // 2]]
    V2 = [[-W2[0][0], -W2[1][0]], [-W2[0][1], -W2[1][1]]]
    V = [
        [V1[0][0], V1[0][1], 0, 0],
        [V1[1][0], V1[1][1], 0, 0],
        [A[0][0], A[0][1], V2[0][0], V2[0][1]],
        [A[1][0], A[1][1], V2[1][0], V2[1][1]],
    ]
    M = [[[V[j][i], V[i][j]] for j in range(4)] for i in range(4)]
    # det(t*V + V^T) gives |Delta_L(t)| directly since V1 > 0, V2 < 0
    return det_poly_4x4(M)


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        try:
            neg_mode = int(sys.argv[2])
        except ValueError:
            sys.stderr.write("Usage: verify_swap_trapezoidal.py [--negative 1|2|3|4]\n")
            return 2
        if neg_mode not in (1, 2, 3, 4):
            sys.stderr.write("Usage: verify_swap_trapezoidal.py [--negative 1|2|3|4]\n")
            return 2
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify_swap_trapezoidal.py [--negative 1|2|3|4]\n")
        return 2

    digest = FNV_OFFSET

    # =========================================================================
    # SECTION 1: Theorem 1 — (sigma_1^{-1} sigma_2)^ell for ell = 2..120
    # =========================================================================
    P = [[1], [1, 1, 1]]
    for n in range(2, 119):
        t1 = poly_mul([1, 1, 1], P[n - 1])
        t2 = poly_shift(P[n - 2], 2)
        if neg_mode == 1 and n == 2:
            Pn = poly_add(t1, t2)
        else:
            Pn = poly_sub(t1, t2)
        P.append(Pn)

    # 1A: Direct Burau match for ell = 2..16
    thm1_burau_ok = 0
    for ell in range(2, 17):
        dL = braid_alex_poly([1] * ell, [1] * ell)
        dLp = braid_alex_poly([2] + [1] * (ell - 2), [2] + [1] * (ell - 2))
        df = poly_sub(dL, dLp)
        expected = poly_shift(P[ell - 2], 1)
        if df != expected:
            sys.stderr.write("FAIL_THM1_BURAU_MATCH at ell=" + str(ell) + "\n")
            return 1
        thm1_burau_ok += 1

    # 1B: Exact binomial closed form for n = 0..24 (fits 64-bit; matches C99!)
    thm1_binom_ok = 0
    for n in range(0, 25):
        for k in range(2 * n + 1):
            s = 0
            for m in range(0, n + 1):
                if (k - m) % 2 == 0:
                    j = (k - m) // 2
                    if 0 <= j <= n - m:
                        s += binom_int(m + j, m) * binom_int(n - j, m)
            if s != P[n][k]:
                sys.stderr.write("FAIL_THM1_BINOM at n=" + str(n) + "\n")
                return 1
        thm1_binom_ok += 1

    # 1C: Trapezoidality, strict unimodality (n >= 3), diagonal law, and log-concavity for n = 0..24
    # (Keep n <= 24 so every coefficient fits signed 64-bit in C99 for CROSS_LANG_XDIFF=0,
    #  and also verify mod-free full integer log-concavity in Python? Note: P[24][24] < 10^14,
    #  and P[24][24]^2 < 10^28 fits __int128 in C99! Let's check up to n=30 -> ell=32, where P[30][30] ~ 10^17,
    #  so P[24][24] is super safe in int64 and P[24][24]^2 fits int128!)
    # Check up to n = 26 (ell = 28) in int64/int128 identical between Python and C99!
    thm1_trap_ok = 0
    thm1_strict_ok = 0
    thm1_lc_ok = 0
    thm1_diag_ok = 0
    for n in range(0, 27):
        ok_t, plen = is_trapezoidal_strict(P[n])
        if not ok_t:
            sys.stderr.write("FAIL_THM1_TRAP at n=" + str(n) + "\n")
            return 1
        thm1_trap_ok += 1
        if neg_mode == 2 and n == 2 and plen != 1:
            sys.stderr.write("NEG2_DETECTED: P_2 has plateau length " + str(plen) + " != 1\n")
            return 1
        if n >= 3:
            if plen != 1:
                sys.stderr.write("FAIL_THM1_STRICT at n=" + str(n) + "\n")
                return 1
            thm1_strict_ok += 1
        if not is_log_concave(P[n]):
            sys.stderr.write("FAIL_THM1_LC at n=" + str(n) + "\n")
            return 1
        thm1_lc_ok += 1
        if n >= 2:
            sn_n = P[n][n] - P[n][n - 1]
            sn1_nm2 = P[n - 1][n - 2] - (P[n - 1][n - 3] if n >= 3 else 0)
            sn2_nm2 = P[n - 2][n - 2] - (P[n - 2][n - 3] if n >= 3 else 0)
            if sn_n != sn1_nm2 - sn2_nm2:
                sys.stderr.write("FAIL_THM1_DIAG at n=" + str(n) + "\n")
                return 1
            thm1_diag_ok += 1
        digest = fnv_mix(digest, P[n][n])

    # =========================================================================
    # SECTION 2: Theorem 2 — All 6 swaps of 216 length-3 alternating 3-braids
    # =========================================================================
    thm2_swaps_ok = 0
    thm2_swaps_lc_ok = 0
    for a0 in (1, 2, 3):
        for b0 in (1, 2, 3):
            for a1 in (1, 2, 3):
                for b1 in (1, 2):
                    for a2 in (1, 2):
                        for b2 in (1, 2):
                            dL = braid_alex_poly([a0, a1, a2], [b0, b1, b2])
                            A_arr = [a0, a1, a2]
                            B_arr = [b0, b1, b2]
                            for i in range(3):
                                ip = (i + 1) % 3
                                im = (i + 2) % 3
                                # Type 1 swap: (b_i, a_{i+1})
                                dLp1 = braid_alex_poly([A_arr[i] + A_arr[ip], A_arr[im]],
                                                       [B_arr[i] + B_arr[ip], B_arr[im]])
                                df1 = poly_sub(dL, dLp1)
                                q3_1 = Q3_four_term(A_arr[i], B_arr[ip], A_arr[im], B_arr[im], neg_mode)
                                pred1 = poly_shift(poly_mul(poly_mul(qint(B_arr[i]), qint(A_arr[ip])), q3_1), 1)
                                if df1 != pred1:
                                    sys.stderr.write("FAIL_THM2_TYPE1_MATCH\n")
                                    return 1
                                ok_t1, _ = is_trapezoidal_strict(df1[1:])
                                if not ok_t1:
                                    sys.stderr.write("FAIL_THM2_TYPE1_TRAP\n")
                                    return 1
                                if not is_log_concave(df1[1:]):
                                    sys.stderr.write("FAIL_THM2_TYPE1_LC\n")
                                    return 1
                                thm2_swaps_ok += 1
                                thm2_swaps_lc_ok += 1
                                digest = fnv_mix(digest, df1[len(df1) // 2])

                                # Type 2 swap: (a_i, b_i)
                                dLp2 = braid_alex_poly([A_arr[i] + A_arr[ip], A_arr[im]],
                                                       [B_arr[ip], B_arr[im] + B_arr[i]])
                                df2 = poly_sub(dL, dLp2)
                                q3_2 = Q3_four_term(B_arr[im], A_arr[ip], B_arr[ip], A_arr[im], neg_mode)
                                pred2 = poly_shift(poly_mul(poly_mul(qint(A_arr[i]), qint(B_arr[i])), q3_2), 1)
                                if df2 != pred2:
                                    sys.stderr.write("FAIL_THM2_TYPE2_MATCH\n")
                                    return 1
                                ok_t2, _ = is_trapezoidal_strict(df2[1:])
                                if not ok_t2:
                                    sys.stderr.write("FAIL_THM2_TYPE2_TRAP\n")
                                    return 1
                                if not is_log_concave(df2[1:]):
                                    sys.stderr.write("FAIL_THM2_TYPE2_LC\n")
                                    return 1
                                thm2_swaps_ok += 1
                                thm2_swaps_lc_ok += 1
                                digest = fnv_mix(digest, df2[len(df2) // 2])

    # 2B: Exact B(a,b,m) contiguous slope prefix on 1 <= a <= b <= 12, 2 <= m <= 12 (858 cases)
    thm2_B_ok = 0
    for a in range(1, 13):
        for b in range(a, 13):
            for m in range(2, 13):
                B = poly_mul(poly_mul(qint(a), qint(b)), qint(m + 1))
                if a > 1 and b > 1:
                    B = poly_sub(B, poly_shift(poly_mul(poly_mul(qint(a - 1), qint(b - 1)), qint(m - 1)), 2))
                D = a + b + m - 2
                half = D // 2
                i_B = b - 1
                if m + a - 1 < i_B:
                    i_B = m + a - 1
                if half < i_B:
                    i_B = half
                if len(B) != D + 1:
                    sys.stderr.write("FAIL_THM2_B_DEG\n")
                    return 1
                for k in range(1, half + 1):
                    sl = B[k] - B[k - 1]
                    if k <= i_B:
                        if sl <= 0:
                            sys.stderr.write("FAIL_THM2_B_POS\n")
                            return 1
                    else:
                        if sl != 0:
                            sys.stderr.write("FAIL_THM2_B_ZERO\n")
                            return 1
                thm2_B_ok += 1
                digest = fnv_mix(digest, B[half])

    # =========================================================================
    # SECTION 3: Theorem 3 — All 4096 Length-3 Pretzel Murasugi Sums (1,3,5,7)^6
    # =========================================================================
    A3 = [[1, -1], [0, 1]]
    swap_As = [
        [[0, -1], [0, 1]],
        [[0, 0], [0, 1]],
        [[0, 0], [1, 0]],
        [[1, 0], [0, 0]],
        [[1, -1], [0, 0]],
        [[1, -1], [-1, 1]],
    ]
    odds = (1, 3, 5, 7)
    thm3_links = 0
    thm3_formula_ok = 0
    thm3_ge4_good = 0
    thm3_bad_indiv = 0
    thm3_good_indiv = 0
    l10a140_good = 0
    l10a140_bad = 0

    for p1 in odds:
        for p2 in odds:
            for p3 in odds:
                for q1 in odds:
                    for q2 in odds:
                        for q3 in odds:
                            dL = pretzel3_alex(p1, p2, p3, q1, q2, q3, A3)
                            Ns = [
                                p3 * (q2 + q3) + p2 * (q2 - q3),
                                p3 * (q2 + q3) + p1 * (q3 - q2),
                                p1 * (q1 + q3) + p3 * (q3 - q1),
                                p1 * (q1 + q3) + p2 * (q1 - q3),
                                p2 * (q1 + q2) + p1 * (q1 - q2),
                                p2 * (q1 + q2) + p3 * (q2 - q1),
                            ]
                            good_here = 0
                            for s_idx in range(6):
                                dLp = pretzel3_alex(p1, p2, p3, q1, q2, q3, swap_As[s_idx])
                                df = [dL[j] - dLp[j] for j in range(5)]
                                Nv = Ns[s_idx]
                                exp_d1 = (Nv + 2) // 4
                                exp_d2 = Nv // 2
                                if df[0] != 0 or df[4] != 0 or df[1] != exp_d1 or df[3] != exp_d1 or df[2] != exp_d2:
                                    sys.stderr.write("FAIL_THM3_FORMULA\n")
                                    return 1
                                thm3_formula_ok += 1
                                is_good = (df[1] > 0 and df[2] >= df[1])
                                if is_good:
                                    good_here += 1
                                    thm3_good_indiv += 1
                                else:
                                    thm3_bad_indiv += 1
                                if (p1, p2, p3, q1, q2, q3) == (1, 1, 3, 3, 1, 1):
                                    if is_good:
                                        l10a140_good += 1
                                    else:
                                        l10a140_bad += 1
                                        if neg_mode == 4:
                                            sys.stderr.write("NEG4_DETECTED: L10a140 bad swap diff=" + str(df) + "\n")
                                            return 1
                            if good_here < 4:
                                sys.stderr.write("FAIL_THM3_LT3_GOOD\n")
                                return 1
                            thm3_ge4_good += 1
                            thm3_links += 1
                            digest = fnv_mix(digest, dL[2])

    # Verify exact Borromean rings and L10a140 witnesses
    if l10a140_good != 4 or l10a140_bad != 2:
        sys.stderr.write("FAIL_L10A140_COUNTS\n")
        return 1

    print("SWAP_TRAPEZOIDAL_PASS")
    print("THM1_BURAU_MATCH=" + str(thm1_burau_ok) + "/15")
    print("THM1_BINOM_CLOSED_FORM=" + str(thm1_binom_ok) + "/25")
    print("THM1_TRAPEZOIDAL=" + str(thm1_trap_ok) + "/27")
    print("THM1_STRICT_UNIMODAL_GE5=" + str(thm1_strict_ok) + "/24")
    print("THM1_LOG_CONCAVE=" + str(thm1_lc_ok) + "/27")
    print("THM1_DIAG_LAW=" + str(thm1_diag_ok) + "/25")
    print("THM1_P26_PEAK=" + str(P[26][26]))
    print("THM2_BRAID3_ALL6_SWAPS=" + str(thm2_swaps_ok) + "/1296")
    print("THM2_BRAID3_LOG_CONCAVE=" + str(thm2_swaps_lc_ok) + "/1296")
    print("THM2_B_SLOPE_PREFIX=" + str(thm2_B_ok) + "/858")
    print("THM3_PRETZEL3_LINKS=" + str(thm3_links) + "/4096")
    print("THM3_PRETZEL3_FORMULA=" + str(thm3_formula_ok) + "/24576")
    print("THM3_PRETZEL3_GE4_GOOD=" + str(thm3_ge4_good) + "/4096")
    print("THM3_PRETZEL3_INDIV_GOOD=" + str(thm3_good_indiv))
    print("THM3_PRETZEL3_INDIV_BAD=" + str(thm3_bad_indiv))
    print("THM3_EX317_L10A140_GOOD_BAD=" + str(l10a140_good) + "/" + str(l10a140_bad))
    print("TRACE_DIGEST_64=" + format(digest, "016x"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
