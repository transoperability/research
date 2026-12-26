#!/usr/bin/env python3
"""
Standalone pure-stdlib exact verifier (-I -B -O safe, zero assert, zero floats)
for XOR_BN_SCHUR_INFINITE:
1. Symbolic bivariate F_2[x, T] Green's function + 6x6/7x7 Weinstein-Aronszajn determinants
   proving 1-node controllability for ALL directed 5-5-XOR-BNs of:
   - n = 4t + 1 >= 13 via C = [1, 3, 2, 4, 5] (zero exceptions);
   - n = 4t + 3 >= 11 via C = [2, 1, 3, r+3, 4] (zero exceptions, resolving n=111).
2. Explicit F_2 Krylov + k-regularity verification across base cases and extended ranges.
3. Parity-restoring [1, r] + Frobenius-pair family for 4 | k (k = 4, 8, 12), n = 2r == 2 (mod 4),
   eliminating Galois-orbit collapses (A(alpha) = alpha + 1 bijection) and proving
   x^2*(x A'_{s=1}) + (x A'_{s=2}) = (x + 1)^3 across odd r in [k+1..499].
4. 4 adversarial/forensic NEGCTRL checks (W-002 compliance).
"""

import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent


def check(cond, msg, fails):
    if not cond:
        fails.append(msg)
    return cond


def poly_mul(a, b):
    res = 0
    while b:
        lsb = b & -b
        res ^= a << (lsb.bit_length() - 1)
        b ^= lsb
    return res


def poly_divmod(a, b):
    da = a.bit_length() - 1
    db = b.bit_length() - 1
    q = 0
    while da >= db and a:
        sh = da - db
        q ^= 1 << sh
        a ^= b << sh
        da = a.bit_length() - 1
    return q, a


def poly_gcd(a, b):
    while b:
        _, r = poly_divmod(a, b)
        a, b = b, r
    return a


def strip_x(p):
    if p == 0:
        return 0
    while (p & 1) == 0:
        p >>= 1
    return p


def biv_norm(p):
    lst = list(p)
    while lst and lst[-1] == 0:
        lst.pop()
    return tuple(lst)


def biv_add(a, b):
    n = max(len(a), len(b))
    return biv_norm([(a[i] if i < len(a) else 0) ^ (b[i] if i < len(b) else 0) for i in range(n)])


def biv_mul(a, b):
    if not a or not b:
        return ()
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] ^= poly_mul(ai, bj)
    return biv_norm(res)


def biv_div_exact(a, b):
    a = list(a)
    b = list(b)
    db = len(b) - 1
    da = len(a) - 1
    if da < db:
        if any(a):
            raise ValueError("inexact biv division")
        return ()
    q = [0] * (da - db + 1)
    lt_b = b[-1]
    for sh in range(da - db, -1, -1):
        if len(a) - 1 >= sh + db and a[sh + db] != 0:
            cq, rem = poly_divmod(a[sh + db], lt_b)
            if rem != 0:
                raise ValueError("inexact leading division in F_2[x, T]")
            q[sh] = cq
            for j, bj in enumerate(b):
                if bj:
                    a[sh + j] ^= poly_mul(cq, bj)
        while a and a[-1] == 0:
            a.pop()
    if any(a):
        raise ValueError("non-zero remainder in biv_div_exact")
    return biv_norm(q)


def biv_det(mat):
    n = len(mat)
    A = [list(row) for row in mat]
    prev = (1,)
    for k in range(n - 1):
        piv = -1
        for i in range(k, n):
            if A[i][k]:
                piv = i
                break
        if piv == -1:
            return ()
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
        p = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                num = biv_add(biv_mul(A[i][j], p), biv_mul(aik, A[k][j]))
                A[i][j] = biv_div_exact(num, prev)
            A[i][k] = ()
        prev = p
    return A[n - 1][n - 1]


def make_sym_G(is_4t3, K=16):
    m0x_terms = [(0, 0, 3), (1, 0, 1), (2, 0, 1), (0, 1, 1), (2, 1, 1)]

    def get_G(c, s):
        s %= 2
        res = [0, 0, 0]
        for a, sa, coeff in m0x_terms:
            dc = c - a
            ds = (s - sa) % 2
            if not is_4t3:
                if dc % 2 != 0:
                    continue
            else:
                if (dc + ds) % 2 != 0:
                    continue
            exp_x = K - 2 - dc
            term = poly_mul(coeff, 1 << exp_x)
            if ds == 1:
                res[1] ^= term
            elif dc >= 0:
                res[2] ^= term
            else:
                res[0] ^= term
        return biv_norm(res)

    return get_G


def sym_cp_and_cof(is_4t3, C_sym, col_target_sym=None, K=16):
    symG = make_sym_G(is_4t3, K)
    D = (1, 0, 1)
    xK = (1 << K,)
    DK = biv_mul(D, xK)
    x_poly = (2,)
    if col_target_sym is None:
        mat = [[() for _ in range(6)] for _ in range(6)]
        for i in range(5):
            ci, si = C_sym[i]
            for j in range(5):
                val = symG(j - ci, -si)
                if i == j:
                    val = biv_add(val, DK)
                mat[i][j] = val
            mat[i][5] = xK
        for j in range(5):
            val = ()
            for ci, si in C_sym:
                val = biv_add(val, symG(j - ci, -si))
            mat[5][j] = val
        mat[5][5] = biv_mul(x_poly, xK)
        det6 = biv_det(mat)
        D2 = biv_mul(D, D)
        D4 = biv_mul(D2, D2)
        res = biv_div_exact(det6, D4)
        sh = 6 * K - K
        return tuple(c >> sh for c in res)

    mat = [[() for _ in range(7)] for _ in range(7)]
    for i in range(5):
        ci, si = C_sym[i]
        for j in range(5):
            val = symG(j - ci, -si)
            if i == j:
                val = biv_add(val, DK)
            mat[i][j] = val
        mat[i][5] = xK
        mat[i][6] = symG(0 - ci, -si)
    for j in range(5):
        val = ()
        for ci, si in C_sym:
            val = biv_add(val, symG(j - ci, -si))
        mat[5][j] = val
    mat[5][5] = biv_mul(x_poly, xK)
    val56 = ()
    for ci, si in C_sym:
        val56 = biv_add(val56, symG(0 - ci, -si))
    mat[5][6] = val56

    is_n1 = (col_target_sym == "n1")
    ct_c, ct_s = (0, 0) if is_n1 else col_target_sym
    c0, s0 = C_sym[0]
    for j in range(5):
        val = symG(j - c0, -s0)
        if j == 0:
            val = biv_add(val, DK)
        if not is_n1:
            val = biv_add(val, symG(j - ct_c, -ct_s))
        mat[6][j] = val
    mat[6][5] = biv_add(xK if is_n1 else (), xK)
    val66 = symG(0 - c0, -s0)
    if not is_n1:
        val66 = biv_add(val66, symG(0 - ct_c, -ct_s))
    mat[6][6] = val66

    det7 = biv_det(mat)
    D2 = biv_mul(D, D)
    D5 = biv_mul(biv_mul(D2, D2), D)
    res = biv_div_exact(det7, D5)
    sh = 7 * K - K
    return tuple(c >> sh for c in res)


def res_T_biv(A, B):
    a0, a1, a2 = (A + (0, 0, 0))[:3]
    b0, b1 = (B + (0, 0))[:2]
    t1 = poly_mul(poly_mul(b1, b1), a0)
    t2 = poly_mul(poly_mul(b1, b0), a1)
    t3 = poly_mul(poly_mul(b0, b0), a2)
    return t1 ^ t2 ^ t3


def mat_det_f2x(mat):
    n = len(mat)
    A = [list(row) for row in mat]
    prev_piv = 1
    for k in range(n - 1):
        piv = -1
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv == -1:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
        p = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                num = poly_mul(A[i][j], p) ^ poly_mul(aik, A[k][j])
                q, rem = poly_divmod(num, prev_piv)
                if rem != 0:
                    raise ValueError("Bareiss remainder non-zero")
                A[i][j] = q
            A[i][k] = 0
        prev_piv = p
    return A[n - 1][n - 1]


def build_split_rows(n1, r, C):
    rows = [sum(1 << ((i + d) % n1) for d in (0, 1, r, 2, r + 2)) for i in range(n1)]
    rows.append(sum(1 << c for c in C))
    for ri, ci in zip(range(5), C):
        rows[ri] ^= 1 << ci
        rows[ri] |= 1 << n1
    return rows


def check_kk_weights(n, rows, k):
    col_w = [0] * n
    for i in range(n):
        if bin(rows[i]).count("1") != k:
            return False
        for j in range(n):
            if (rows[i] >> j) & 1:
                col_w[j] += 1
    return all(w == k for w in col_w)


def matrix_krylov_rank(n, rows, b_mask=1):
    basis = {}
    cur = b_mask
    for _ in range(n):
        x = cur
        while x:
            lsb = x & -x
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
        if len(basis) == n:
            return n
        nxt = 0
        for i in range(n):
            if bin(rows[i] & cur).count("1") & 1:
                nxt |= 1 << i
        cur = nxt
    return len(basis)


def circulant_krylov_rank(n, shifts):
    mask_all = (1 << n) - 1

    def apply(v):
        res = 0
        for d in shifts:
            d %= n
            res ^= ((v >> d) | ((v << (n - d)) & mask_all)) if d else v
        return res

    basis = {}
    cur = 1
    for _ in range(n):
        x = cur
        while x:
            lsb = x & -x
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
        if len(basis) == n:
            return n
        cur = apply(cur)
    return len(basis)


def eval_biv(p, R, K=16):
    val = 0
    for ti, ci in enumerate(p):
        if ci:
            val ^= ci << (ti * R)
    q, rem = poly_divmod(val, 1 << K)
    return q if rem == 0 else -1


def main():
    t0 = time.time()
    W = json.loads((ROOT / "witnesses" / "vita_schur_witnesses.json").read_text(encoding="utf-8"))
    fails = []

    # 1. Verify algebraic Green's inverse identity (M_0 + xI) G = (x^{2R} + 1) I and match sym_G for t=5..8
    for is_4t3 in (False, True):
        symG = make_sym_G(is_4t3, K=16)
        for t in (5, 6, 7, 8):
            R = 2 * t + 1 if is_4t3 else 2 * t
            n1 = 2 * R
            m0x = [0] * n1
            m0x[0], m0x[1], m0x[2], m0x[R], m0x[R + 2] = 3, 1, 1, 1, 1
            inv_sq = [0] * n1
            for j in range(R):
                inv_sq[(2 * j) % n1] = 1 << (n1 - 2 - 2 * j)
            G_num = [0] * n1
            for a in range(n1):
                if m0x[a]:
                    for b in range(n1):
                        if inv_sq[b]:
                            G_num[(a + b) % n1] ^= poly_mul(m0x[a], inv_sq[b])
            prod = [0] * n1
            for a in range(n1):
                if m0x[a]:
                    for b in range(n1):
                        if G_num[b]:
                            prod[(a + b) % n1] ^= poly_mul(m0x[a], G_num[b])
            check(prod[0] == ((1 << n1) ^ 1) and all(prod[k] == 0 for k in range(1, n1)),
                  f"Green identity failed is_4t3={is_4t3} t={t}", fails)
            for c in range(-5, 6):
                for s in (0, 1):
                    check(eval_biv(symG(c, s), R, 16) == G_num[(c + s * R) % n1],
                          f"symG mismatch is_4t3={is_4t3} t={t} c={c} s={s}", fails)

    # 2. Symbolic F_2[x, T] Bareiss proof for 4t+1 (C=[1,3,2,4,5]) and 4t+3 (C=[2,1,3,r+3,4])
    C1_sym = [(1, 0), (3, 0), (2, 0), (4, 0), (5, 0)]
    cp1 = sym_cp_and_cof(False, C1_sym, None, 16)
    cn1_1 = sym_cp_and_cof(False, C1_sym, "n1", 16)
    c4_1 = sym_cp_and_cof(False, C1_sym, (4, 0), 16)
    check(list(cp1) == W["thm_4t1"]["cp_biv"] and list(cn1_1) == W["thm_4t1"]["cof_n1_biv"] and list(c4_1) == W["thm_4t1"]["cof_4_biv"],
          "4t+1 symbolic bivariate polynomials mismatch", fails)
    r11 = strip_x(res_T_biv(cp1, cn1_1))
    r12 = strip_x(res_T_biv(cp1, c4_1))
    check(r11 == 27947 and r12 == 327 and poly_gcd(r11, r12) == 1, "4t+1 resultant GCD != 1", fails)
    check(poly_gcd(strip_x(cn1_1[0]), strip_x(cn1_1[1])) == 1 and poly_gcd(strip_x(c4_1[0]), strip_x(c4_1[1])) == 1,
          "4t+1 cofactor non-degeneracy failed", fails)
    check(((cn1_1[0] >> 16) & 1) == 1, "4t+1 cof_{0,n1}(0) != 1", fails)

    C2_sym = [(2, 0), (1, 0), (3, 0), (3, 1), (4, 0)]
    cp2 = sym_cp_and_cof(True, C2_sym, None, 16)
    cn1_2 = sym_cp_and_cof(True, C2_sym, "n1", 16)
    c3_2 = sym_cp_and_cof(True, C2_sym, (3, 0), 16)
    check(list(cp2) == W["thm_4t3"]["cp_biv"] and list(cn1_2) == W["thm_4t3"]["cof_n1_biv"] and list(c3_2) == W["thm_4t3"]["cof_3_biv"],
          "4t+3 symbolic bivariate polynomials mismatch", fails)
    r21 = strip_x(res_T_biv(cp2, cn1_2))
    r22 = strip_x(res_T_biv(cp2, c3_2))
    check(r21 == 2383 and r22 == 4081 and poly_gcd(r21, r22) == 7, "4t+3 resultant GCD != x^2+x+1", fails)
    check(poly_gcd(strip_x(c3_2[0]), strip_x(c3_2[1])) == 1, "4t+3 cof_{0,3} non-degeneracy failed", fails)
    check(poly_divmod(c3_2[0], 7)[1] == 3 and poly_divmod(c3_2[1], 7)[1] == 0, "4t+3 cof_{0,3} mod (x^2+x+1) mismatch", fails)
    check(((cp2[0] >> 16) & 1) == 1, "4t+3 cp(0) != 1", fails)

    # Match exact n x n F_2[x] determinants at base/cross-check sizes t=3,4 (4t+1) and t=2,3,4,5 (4t+3)
    for t in (3, 4, 5):
        n = 4 * t + 1
        n1 = 4 * t
        r = 2 * t
        rows = build_split_rows(n1, r, [1, 3, 2, 4, 5])
        mat = [[(1 if (rows[i] >> j) & 1 else 0) ^ (2 if i == j else 0) for j in range(n)] for i in range(n)]
        cp_num = mat_det_f2x(mat)
        sub_n1 = [[mat[i][j] for j in range(n) if j != n1] for i in range(1, n)]
        sub_4 = [[mat[i][j] for j in range(n) if j != 4] for i in range(1, n)]
        cof_n1_num = mat_det_f2x(sub_n1)
        cof_4_num = mat_det_f2x(sub_4)
        check(poly_gcd(cp_num, poly_gcd(cof_n1_num, cof_4_num)) == 1, f"4t+1 direct PBH gcd != 1 at t={t}", fails)
        if t == 5:
            check(eval_biv(cp1, r, 16) == cp_num and eval_biv(cn1_1, r, 16) == cof_n1_num and eval_biv(c4_1, r, 16) == cof_4_num,
                  "4t+1 direct det vs sym_biv mismatch at t=5", fails)

    for t in (2, 3, 4, 5):
        n = 4 * t + 3
        n1 = 4 * t + 2
        r = 2 * t + 1
        rows = build_split_rows(n1, r, [2, 1, 3, r + 3, 4])
        mat = [[(1 if (rows[i] >> j) & 1 else 0) ^ (2 if i == j else 0) for j in range(n)] for i in range(n)]
        cp_num = mat_det_f2x(mat)
        sub_n1 = [[mat[i][j] for j in range(n) if j != n1] for i in range(1, n)]
        sub_3 = [[mat[i][j] for j in range(n) if j != 3] for i in range(1, n)]
        cof_n1_num = mat_det_f2x(sub_n1)
        cof_3_num = mat_det_f2x(sub_3)
        if t == 2:
            sub_0 = [[mat[i][j] for j in range(n) if j != 0] for i in range(1, n)]
            check(poly_gcd(cp_num, mat_det_f2x(sub_0)) == 1, "4t+3 direct PBH j=0 gcd != 1 at t=2", fails)
        else:
            check(poly_gcd(cp_num, poly_gcd(cof_n1_num, cof_3_num)) == 1, f"4t+3 direct PBH gcd != 1 at t={t}", fails)
        if t == 5:
            check(eval_biv(cp2, r, 16) == cp_num and eval_biv(cn1_2, r, 16) == cof_n1_num and eval_biv(c3_2, r, 16) == cof_3_num,
                  "4t+3 direct det vs sym_biv mismatch at t=5", fails)

    # 3. Extended Krylov POSCTRL checks (4t+1: 13..201; 4t+3: 11..199 including n=111)
    cnt_4t1 = 0
    for t in range(3, 51):
        n = 4 * t + 1
        rows = build_split_rows(4 * t, 2 * t, [1, 3, 2, 4, 5])
        check(check_kk_weights(n, rows, 5) and matrix_krylov_rank(n, rows, 1) == n, f"4t+1 Krylov fail n={n}", fails)
        cnt_4t1 += 1

    cnt_4t3 = 0
    for t in range(2, 50):
        n = 4 * t + 3
        r = 2 * t + 1
        rows = build_split_rows(4 * t + 2, r, [2, 1, 3, r + 3, 4])
        check(check_kk_weights(n, rows, 5) and matrix_krylov_rank(n, rows, 1) == n, f"4t+3 Krylov fail n={n}", fails)
        cnt_4t3 += 1

    # 4. 4 | k (k=4, 8, 12) parity-restoring [1, r] + Frobenius-pair family (n = 2r == 2 mod 4)
    # Check universal identity x^2 * p1 + p2 = (x+1)^3 for m in {1, 3, 5, 7, 9}
    for m in (1, 3, 5, 7, 9):
        Q = sum(1 << (2 * j) for j in range(m))
        p1 = 3 ^ (Q << 2)
        p2 = 3 ^ (Q << 4)
        check(((p1 << 2) ^ p2) == 15 and poly_gcd(p1, p2) == 1, f"4|k coprimality fail m={m}", fails)
    # Borderline k=4, n=6 (r=3) witness [0, 1, 2, 4]
    check(circulant_krylov_rank(6, [0, 1, 2, 4]) == 6, "k=4 n=6 witness failed", fails)
    cnt_4k = {}
    for k in (4, 8, 12):
        m = (k - 2) // 2
        c = 0
        for r in range(k + 1, 500, 2):
            n = 2 * r
            found = False
            for s in range(1, 20):
                sh = [1, r] + [x for j in range(m) for x in ((2 * (s + j)) % n, (r + 2 * (s + j)) % n)]
                if len(set(sh)) == k:
                    p_deriv = 3
                    for j in range(m):
                        p_deriv ^= 1 << ((2 * (s + j)) % r)
                    if poly_gcd(p_deriv, (1 << r) ^ 1) == 1:
                        # Direct F_2 Krylov check on first 30 dimensions of each k too
                        if r <= k + 60:
                            check(circulant_krylov_rank(n, sh) == n, f"4|k Krylov fail k={k} r={r}", fails)
                        found = True
                        break
            check(found, f"4|k uncovered k={k} r={r}", fails)
            c += 1
        cnt_4k[k] = c

    # 5. Four forensic W-002 NEGCTRL checks
    neg_ok = 0
    # NEGCTRL-1: old 4t+3 s=1 rule fails at n=111 (r=55=5*11, rk=105 < 111)
    r_old, n_old = 55, 111
    C_old = [r_old, 1, r_old + 4, 4, 6]
    rows_old = build_split_rows(110, r_old, C_old)
    rk_old = matrix_krylov_rank(n_old, rows_old, 1)
    if rk_old == 105:
        neg_ok += 1
    else:
        fails.append(f"NEGCTRL-1 unexpected rank at n=111: {rk_old}")

    # NEGCTRL-2: 4t+3 local C=(1,3,2,4,5) predicted by resultant x^10+x^8+x^4+x^3+1 fails at t=337 (n=1351, rk=1341)
    t_pred = 337
    n_pred = 4 * t_pred + 3
    rows_pred = build_split_rows(4 * t_pred + 2, 2 * t_pred + 1, [1, 3, 2, 4, 5])
    rk_pred = matrix_krylov_rank(n_pred, rows_pred, 1)
    if rk_pred == 1341:
        neg_ok += 1
    else:
        fails.append(f"NEGCTRL-2 unexpected rank at n=1351: {rk_pred}")

    # NEGCTRL-3: 4|k [0,1]+Frobenius parity fail (k=4, n=10, rk=9) & [1,3]+Frobenius Galois collapse at r=7 (k=4, n=14, rk=10)
    if circulant_krylov_rank(10, [0, 1, 2, 7]) == 9 and circulant_krylov_rank(14, [1, 3, 2, 9]) == 10:
        neg_ok += 1
    else:
        fails.append("NEGCTRL-3 4|k obstructions did not trigger as expected")

    # NEGCTRL-4: tampered 1-matching split missing hub incoming edge rejected by check_kk_weights
    bad_rows = build_split_rows(12, 6, [1, 3, 2, 4, 5])
    bad_rows[0] ^= 1 << 12
    if not check_kk_weights(13, bad_rows, 5):
        neg_ok += 1
    else:
        fails.append("NEGCTRL-4 tampered k-regularity accepted")

    if fails:
        print("FAIL:", fails[:5])
        return 1
    dt = time.time() - t0
    print(
        f"SCHUR_INFINITE_VERIFIED_OK sym_biv=True res_4t1_gcd=1 res_4t3_gcd=7_f4_closed=True "
        f"4t1_dims={cnt_4t1}(13..201) 4t3_dims={cnt_4t3}(11..199,n111=OK) "
        f"4divk_dims=({cnt_4k[4]},{cnt_4k[8]},{cnt_4k[12]}) negctrl={neg_ok}/4 time={dt:.2f}s"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
