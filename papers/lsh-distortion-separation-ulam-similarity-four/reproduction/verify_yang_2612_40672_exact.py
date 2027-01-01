"""
Ulam LSH Distortion v1.0.0 — Exact Rational Pure Python Independent Verifier
Target: Ming Yang (Fudan University), arXiv:2612.40672v1 [cs.DS] (24 Dec 2026)
"How Much Common Order Can a Hash Preserve? The LSH Distortion of Ulam Similarity"

Zero third-party imports. Zero float arithmetic. Pure Python 3.9+ compatible.
Byte-for-byte matched against verify_yang_2612_40672_c99.c across normal and --negative 1..4 modes.
"""

import sys

PERMS3 = (
    (0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0),
)

PERMS4 = (
    (0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3), (0, 2, 3, 1),
    (0, 3, 1, 2), (0, 3, 2, 1), (1, 0, 2, 3), (1, 0, 3, 2),
    (1, 2, 0, 3), (1, 2, 3, 0), (1, 3, 0, 2), (1, 3, 2, 0),
    (2, 0, 1, 3), (2, 0, 3, 1), (2, 1, 0, 3), (2, 1, 3, 0),
    (2, 3, 0, 1), (2, 3, 1, 0), (3, 0, 1, 2), (3, 0, 2, 1),
    (3, 1, 0, 2), (3, 1, 2, 0), (3, 2, 0, 1), (3, 2, 1, 0),
)

S3_PARTS = (
    (2, (0, 0, 0, 0, 0, 0)),
    (1, (0, 0, 0, 1, 1, 1)),
    (1, (0, 0, 1, 1, 0, 1)),
    (1, (0, 1, 0, 0, 1, 1)),
    (1, (0, 1, 1, 0, 0, 1)),
)

W_VEC = (
    2, -1, 2, -1, -1, -1, -1, 2, -1, -1, 2, -1,
    -1, 2, -1, -1, 2, -1, -1, -1, -1, 2, -1, 2,
)

V_DUAL = (
    (2, 0, -2, 1, 0), (0, -2, 0, 1, -2), (2, 1, 1, -2, 0), (-1, 2, 1, 0, -2),
    (-1, -2, 0, -2, 1), (-2, 1, -2, 0, 1), (0, -2, 0, 1, 2), (2, 0, 2, 1, 0),
    (-1, -2, 0, -2, -1), (-2, 1, 2, 0, -1), (2, 1, -1, -2, 0), (-1, 2, -1, 0, 2),
    (-1, 2, 1, 0, 2), (2, 1, 1, 2, 0), (-2, 1, -2, 0, -1), (-1, -2, 0, 2, -1),
    (2, 0, -2, -1, 0), (0, -2, 0, -1, 2), (-2, 1, 2, 0, 1), (-1, -2, 0, 2, 1),
    (-1, 2, -1, 0, -2), (2, 1, -1, 2, 0), (0, -2, 0, -1, -2), (2, 0, 2, -1, 0),
)

B58 = (
    (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
)

B2 = (
    (0, 0, 0, -1, 0, -1, 0, 0, 0, -1, 0, -1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0),
    (0, -1, 0, 0, -1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, -1, 0, 1, 0, 0, 1, 0),
    (1, 0, 1, 0, 0, 0, 0, -1, 0, 0, -1, 0, 0, -1, 0, 0, -1, 0, 0, 0, 0, 1, 0, 1),
)

B0 = (
    (0, 0, 0, 1, 0, -1, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, -1, 0, 0, -1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0),
    (0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, -1, 0, 1, 0, 0, 0),
    (0, 0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 1, 0),
    (1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1),
)

BM2 = (
    (0, 1, 0, -1, 1, -1, 1, 0, 1, -1, 0, -1, -1, 0, -1, 1, 0, 1, -1, 1, -1, 0, 1, 0),
    (1, 0, 1, -1, 0, -1, 0, 1, 0, -1, 1, -1, -1, 1, -1, 0, 1, 0, -1, 0, -1, 1, 0, 1),
)

B5 = (
    (0, -1, 0, 1, -1, 1, 0, 1, 0, -1, 1, -1, 0, -1, 0, 1, -1, 1, 0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0),
    (0, 0, 0, -1, 2, -1, 0, 0, 0, 1, -2, 1, -1, 2, 1, -2, 0, 0, -1, 0, 1, 0, 0, 0),
    (0, 0, -1, 0, 2, -1, 0, 0, 0, 1, -1, 0, 0, 1, 1, -2, 0, 0, -1, 0, 0, 1, 0, 0),
    (0, 0, 0, -1, 1, 0, -1, 1, 0, 0, -1, 1, 0, 1, 1, -1, -1, 0, -1, 0, 0, 0, 1, 0),
    (-1, 0, 0, 0, 0, 1, 0, 1, 0, -1, 0, 0, 0, 0, 1, 0, -1, 0, -1, 0, 0, 0, 0, 1),
)

B13 = (
    (0, -1, 0, -1, 1, 1, 0, -1, 0, -1, 1, 1, 0, -1, 0, -1, 1, 1, 0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 1, 0, 0, -1, -1, 0, 0, 0, 0, -1, -1, 0, 0, 1, 1, 0, 0, 0, 0),
    (0, 0, 0, -1, 2, 1, 0, 0, 0, -1, 2, 1, -1, -2, -1, -2, 0, 0, 1, 0, 1, 0, 0, 0),
    (0, 0, -1, 0, -2, -1, 0, 0, 0, 1, -1, 0, 0, 1, 1, 2, 0, 0, -1, 0, 0, 1, 0, 0),
    (0, 0, 0, 1, -1, 0, -1, -1, 0, 0, -1, -1, 0, 1, 1, 1, 1, 0, -1, 0, 0, 0, 1, 0),
    (-1, 0, 0, 0, 0, -1, 0, 1, 0, 1, 0, 0, 0, 0, -1, 0, -1, 0, 1, 0, 0, 0, 0, 1),
)


def lcs_len(a, b):
    n = len(a)
    dp = [0] * (n + 1)
    for x in a:
        prev = 0
        for j in range(n):
            cur = dp[j + 1]
            if x == b[j]:
                dp[j + 1] = prev + 1
            elif dp[j] > dp[j + 1]:
                dp[j + 1] = dp[j]
            prev = cur
    return dp[n]


def exact_det_bareiss(mat):
    n = len(mat)
    a = [list(row) for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap_row = -1
            for r in range(k + 1, n):
                if a[r][k] != 0:
                    swap_row = r
                    break
            if swap_row == -1:
                return 0
            a[k], a[swap_row] = a[swap_row], a[k]
            sign = -sign
        piv = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * piv - a[i][k] * a[k][j]) // prev_pivot
            a[i][k] = 0
        prev_pivot = piv
    return sign * a[n - 1][n - 1]


def mat_vec(M, v):
    n = len(M)
    out = [0] * n
    for i in range(n):
        s = 0
        row = M[i]
        for j in range(n):
            s += row[j] * v[j]
        out[i] = s
    return out


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    if k > n - k:
        k = n - k
    res = 1
    for i in range(1, k + 1):
        res = (res * (n - k + i)) // i
    return res


def run_all(neg_mode):
    # Check 1: S_3 exact 5-partition realization
    s3_matches = 0
    for i in range(6):
        for j in range(6):
            lhs = 0
            for idx_p, (wt, part) in enumerate(S3_PARTS):
                use_wt = wt
                if neg_mode == 1:
                    if idx_p == 1:
                        use_wt = 2
                    elif idx_p == 4:
                        use_wt = 0
                if part[i] == part[j]:
                    lhs += use_wt
            rhs = 2 * lcs_len(PERMS3[i], PERMS3[j])
            if lhs == rhs:
                s3_matches += 1
    print("CHECK_1_S3_REALIZATION=%d/36" % s3_matches)
    if s3_matches != 36:
        print("FAIL_CHECK_1")
        return 1

    # Build M4 = 4 * S_4
    M4 = [[lcs_len(PERMS4[i], PERMS4[j]) for j in range(24)] for i in range(24)]

    # Check 2: Exact zero-sum eigenvector w of 4*S_4 and suffix-fixing lifting for n >= 4
    w_sum = sum(W_VEC)
    w_sq = sum(x * x for x in W_VEC)
    mw = mat_vec(M4, W_VEC)
    eig_ok = 1
    for i in range(24):
        expected = -2 * W_VEC[i]
        if neg_mode == 2 and i == 0:
            expected += 1
        if mw[i] != expected:
            eig_ok = 0
    quad = sum(W_VEC[i] * mw[i] for i in range(24))
    print("CHECK_2_S4_EIGENVECTOR_LIFTING=sum:%d,sq:%d,quad:%d,eig_ok:%d" % (w_sum, w_sq, quad, eig_ok))
    if w_sum != 0 or w_sq != 48 or quad != -96 or eig_ok != 1:
        print("FAIL_CHECK_2")
        return 1

    # Check 3: Cayley left-invariance & exact orthogonal eigenspace decomposition of 4*S_4
    perm_to_idx = {PERMS4[i]: i for i in range(24)}
    cayley_ok = 1
    for g in PERMS4:
        g_map = [perm_to_idx[tuple(g[x] for x in p)] for p in PERMS4]
        for i in range(24):
            gi = g_map[i]
            for j in range(24):
                if M4[gi][g_map[j]] != M4[i][j]:
                    cayley_ok = 0
    tr1 = sum(M4[i][i] for i in range(24))
    tr2 = sum(M4[i][j] * M4[i][j] for i in range(24) for j in range(24))

    blocks = (
        ("B58", B58, 24),
        ("B2", B2, 512),
        ("B0", B0, 4096),
        ("BM2", BM2, 192),
        ("B5", B5, 65536),
        ("B13", B13, 65536),
    )
    orth_ok = 1
    for a in range(len(blocks)):
        for b in range(a + 1, len(blocks)):
            for va in blocks[a][1]:
                for vb in blocks[b][1]:
                    if sum(va[k] * vb[k] for k in range(24)) != 0:
                        orth_ok = 0

    det_ok = 1
    poly_ok = 1
    total_dim = 0
    for name, basis, exp_det in blocks:
        d = len(basis)
        total_dim += d
        gram = [[sum(basis[r][k] * basis[c][k] for k in range(24)) for c in range(d)] for r in range(d)]
        det_g = exact_det_bareiss(gram)
        if det_g != exp_det:
            det_ok = 0
        for v in basis:
            mv = mat_vec(M4, v)
            if name == "B58":
                if any(mv[k] != 58 * v[k] for k in range(24)):
                    poly_ok = 0
            elif name == "B2":
                if any(mv[k] != 2 * v[k] for k in range(24)):
                    poly_ok = 0
            elif name == "B0":
                if any(mv[k] != 0 for k in range(24)):
                    poly_ok = 0
            elif name == "BM2":
                if any(mv[k] != -2 * v[k] for k in range(24)):
                    poly_ok = 0
            elif name == "B5":
                m2v = mat_vec(M4, mv)
                if any(m2v[k] - 6 * mv[k] + 4 * v[k] != 0 for k in range(24)):
                    poly_ok = 0
            elif name == "B13":
                m2v = mat_vec(M4, mv)
                if any(m2v[k] - 6 * mv[k] - 4 * v[k] != 0 for k in range(24)):
                    poly_ok = 0

    print("CHECK_3_S4_SPECTRUM=tr1:%d,tr2:%d,dim:%d,cayley:%d,orth:%d,det:%d,poly:%d" % (
        tr1, tr2, total_dim, cayley_ok, orth_ok, det_ok, poly_ok))
    if tr1 != 96 or tr2 != 3600 or total_dim != 24 or cayley_ok != 1 or orth_ok != 1 or det_ok != 1 or poly_ok != 1:
        print("FAIL_CHECK_3")
        return 1

    # Check 4: Pure-integer rank-5 Gram PSD dual witness & strict separation Delta_psd(4) > Delta_vec(4)
    n_pos = 0
    n_neg = 0
    diag_ok = 1
    for i in range(24):
        zii = sum(V_DUAL[i][r] * V_DUAL[i][r] for r in range(5))
        if zii < 0:
            diag_ok = 0
        n_pos += zii * M4[i][i]
        for j in range(24):
            if i == j:
                continue
            zij = sum(V_DUAL[i][r] * V_DUAL[j][r] for r in range(5))
            if zij > 0:
                n_pos += zij * M4[i][j]
            elif zij < 0:
                n_neg += (-zij) * M4[i][j]
    if neg_mode == 3:
        # Substitute rank-2 baseline (960/864 = 10/9) which fails to beat 2693/2400
        n_neg = 960
        n_pos = 864
    sep_rational = 1 if (2693 * n_pos < 2400 * n_neg) else 0
    sep_exact = 1 if (858 * 858 * 13 < 3110 * 3110 and 181 * 181 > 13 * 50 * 50) else 0
    print("CHECK_4_S4_SEPARATION=n_neg:%d,n_pos:%d,diag:%d,sep_rat:%d,sep_exact:%d" % (
        n_neg, n_pos, diag_ok, sep_rational, sep_exact))
    if diag_ok != 1 or sep_rational != 1 or sep_exact != 1 or n_neg != 2568 or n_pos != 2288:
        print("FAIL_CHECK_4")
        return 1

    # Check 5: Rank-2 baseline negative control (explicit 24*Pi_{-2} gives 960/864 = 10/9)
    r2_pos = 0
    r2_neg = 0
    w2 = BM2[0]
    w3 = BM2[1]
    for i in range(24):
        zii = 2 * w2[i] * w2[i] - 2 * w2[i] * w3[i] + 2 * w3[i] * w3[i]
        r2_pos += zii * M4[i][i]
        for j in range(24):
            if i == j:
                continue
            zij = 2 * w2[i] * w2[j] - w2[i] * w3[j] - w3[i] * w2[j] + 2 * w3[i] * w3[j]
            if zij > 0:
                r2_pos += zij * M4[i][j]
            elif zij < 0:
                r2_neg += (-zij) * M4[i][j]
    print("CHECK_5_RANK2_BASELINE=n_neg:%d,n_pos:%d" % (r2_neg, r2_pos))
    if r2_neg != 960 or r2_pos != 864:
        print("FAIL_CHECK_5")
        return 1

    # Check 6: Alternating-binomial tail identity & sharp extrapolation across 1 <= L <= 20, 0 <= r < L
    alt_ok = 1
    extrap_ok = 1
    for L in range(1, 21):
        for r in range(L):
            alt_sum = 0
            for m in range(r + 1):
                term = binom(L, m)
                if m % 2 == 1:
                    alt_sum -= term
                else:
                    alt_sum += term
            expected_alt = binom(L - 1, r) * (-1 if (r % 2 == 1) else 1)
            if alt_sum != expected_alt:
                alt_ok = 0
            sharp = sum(binom(L, s) * binom(L - s - 1, r - s) for s in range(r + 1))
            upper = (1 << r) * binom(L, r)
            if sharp > upper:
                extrap_ok = 0
    sharp_20_4 = sum(binom(20, s) * binom(19 - s, 4 - s) for s in range(5))
    upper_20_4 = 16 * binom(20, 4)
    pow3_20 = 3 ** 20
    print("CHECK_6_SHARP_EXTRAPOLATION=alt:%d,bound:%d,s20_4:%d,u20_4:%d,p3_20:%d" % (
        alt_ok, extrap_ok, sharp_20_4, upper_20_4, pow3_20))
    if alt_ok != 1 or extrap_ok != 1 or sharp_20_4 != 69121 or upper_20_4 != 77520:
        print("FAIL_CHECK_6")
        return 1

    # Check 7: Exact constant collapses (Lower: 180 -> 10; Upper: 8192 -> 348)
    # Certify ln(2) < 7/10 via Taylor lower bound e^(7/10) > sum_{k=0}^5 (7/10)^k / k! > 2
    # Certify e < 876809/322560 via sum_{k=0}^7 1/k! + 9/(8 * 8!)
    ln2_num = 7
    ln2_den = 10
    e07_num = (
        12000000 * 1
        + 1200000 * 7
        + 60000 * 49
        + 2000 * 343
        + 50 * 2401
        + 16807
    )
    ln2_cert_ok = 1 if (e07_num > 2 * 12000000) else 0
    e_num = 109600 * 8 + 9
    e_den = 40320 * 8
    c_low_target = 9 if neg_mode == 4 else 10
    low_ok = 1 if (ln2_cert_ok == 1 and 27 * 48 * ln2_num < (c_low_target ** 3) * ln2_den) else 0
    up_ok = 1 if (128 * e_num < 348 * e_den and 235 * 348 < 10 * 8192) else 0
    print("CHECK_7_CONSTANT_COLLAPSE=low_c:%d,low_ok:%d,up_c:348,up_ok:%d" % (c_low_target, low_ok, up_ok))
    if low_ok != 1 or up_ok != 1:
        print("FAIL_CHECK_7")
        return 1

    print("ALL_CHECKS_PASSED")
    return 0


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        if args[1] not in ("1", "2", "3", "4"):
            print("USAGE_ERROR")
            sys.exit(2)
        neg_mode = int(args[1])
    elif len(args) != 0:
        print("USAGE_ERROR")
        sys.exit(2)
    rc = run_all(neg_mode)
    sys.exit(rc)


if __name__ == "__main__":
    main()
