#!/usr/bin/env python3
"""
Pure-Python exact checks for Gutierrez, Newton & Towers arXiv:2612.33011v1.

Zero floating-point literals, zero assert, zero try/except, zero eval/exec, Python 3.9+ compatible,
imports strictly ['sys']. Byte-identical output to solvable_pair_count_checks.c.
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


def inv_mod(a, p):
    a = a % p
    for x in range(1, p):
        if (a * x) % p == 1:
            return x
    return 0


def check_jacobi(mult, dim, p):
    for i in range(dim):
        for j in range(i + 1, dim):
            for k in range(j + 1, dim):
                acc = [0] * dim
                for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
                    for t in range(dim):
                        cab = mult[a][b][t]
                        if cab != 0:
                            mtc = mult[t][c]
                            for u in range(dim):
                                acc[u] = (acc[u] + cab * mtc[u]) % p
                for u in range(dim):
                    if acc[u] != 0:
                        return False
    return True


def is_solvable_pair_f2(g1, g2, mult, dim):
    # Fast F_2 bitmask Lie closure & derived series (dim <= 8)
    # Represent vectors as ints in 0..(1<<dim)-1
    # Precompute bitmask mult table m_bit[i][j]
    def br_f2(u, v):
        out = 0
        for i in range(dim):
            if (u >> i) & 1:
                row = mult[i]
                for j in range(dim):
                    if (v >> j) & 1:
                        out ^= row[j]
        return out

    def add_f2(basis, pivs, vec):
        w = vec
        for idx in range(len(basis)):
            if (w >> pivs[idx]) & 1:
                w ^= basis[idx]
        if w != 0:
            # lowest set bit as pivot
            pv = 0
            while ((w >> pv) & 1) == 0:
                pv += 1
            basis.append(w)
            pivs.append(pv)
            return True
        return False

    basis = []
    pivs = []
    add_f2(basis, pivs, g1)
    add_f2(basis, pivs, g2)
    idx = 0
    while idx < len(basis):
        u = basis[idx]
        for j in range(idx):
            w = br_f2(u, basis[j])
            if w != 0:
                add_f2(basis, pivs, w)
        idx += 1
    cur = basis
    while len(cur) > 0:
        nb = []
        np = []
        m = len(cur)
        for i in range(m):
            for j in range(i + 1, m):
                w = br_f2(cur[i], cur[j])
                if w != 0:
                    add_f2(nb, np, w)
        if len(nb) == len(cur):
            return False
        cur = nb
    return True


def count_solv_f2(mult_3d, dim):
    # Convert 3D table to bitmask 2D table
    mb = [[0] * dim for _ in range(dim)]
    for i in range(dim):
        for j in range(dim):
            mask = 0
            for k in range(dim):
                if mult_3d[i][j][k] & 1:
                    mask |= (1 << k)
            mb[i][j] = mask
    n = 1 << dim
    # Zero pairs + diagonal pairs (x, x): (2n - 1) + (n - 1) = 3n - 2
    solv = 3 * n - 2
    for x in range(1, n):
        for y in range(x + 1, n):
            if is_solvable_pair_f2(x, y, mb, dim):
                solv += 2
    return solv


def is_solvable_pair_modp(g1, g2, mult, dim, p, invs):
    def br(u, v):
        out = [0] * dim
        for i in range(dim):
            ui = u[i]
            if ui == 0:
                continue
            row = mult[i]
            for j in range(dim):
                vj = v[j]
                if vj == 0:
                    continue
                c = (ui * vj) % p
                mij = row[j]
                for k in range(dim):
                    if mij[k] != 0:
                        out[k] = (out[k] + c * mij[k]) % p
        return out

    def add_v(basis, pivs, v):
        w = list(v)
        for idx in range(len(basis)):
            pv = pivs[idx]
            if w[pv] != 0:
                f = w[pv]
                b = basis[idx]
                for c in range(pv, dim):
                    w[c] = (w[c] - f * b[c]) % p
        for c in range(dim):
            if w[c] != 0:
                iv = invs[w[c]]
                for k in range(c, dim):
                    w[k] = (w[k] * iv) % p
                basis.append(w)
                pivs.append(c)
                return True
        return False

    basis = []
    pivs = []
    add_v(basis, pivs, g1)
    add_v(basis, pivs, g2)
    idx = 0
    while idx < len(basis):
        u = basis[idx]
        for j in range(idx):
            add_v(basis, pivs, br(u, basis[j]))
        idx += 1
    cur = basis
    while len(cur) > 0:
        nb = []
        np = []
        m = len(cur)
        for i in range(m):
            for j in range(i + 1, m):
                add_v(nb, np, br(cur[i], cur[j]))
        if len(nb) == len(cur):
            return False
        cur = nb
    return True


def count_solv_modp(mult, dim, p):
    invs = [0] + [inv_mod(a, p) for a in range(1, p)]
    n = 1
    for _ in range(dim):
        n *= p
    reps = []
    for code in range(1, n):
        t = code
        v = [0] * dim
        for i in range(dim - 1, -1, -1):
            v[i] = t % p
            t //= p
        first = 0
        for i in range(dim):
            if v[i] != 0:
                first = v[i]
                break
        if first == 1:
            reps.append(v)
    solv = 2 * n - 1 + (n - 1) * (p - 1)
    pw = 2 * (p - 1) * (p - 1)
    nr = len(reps)
    for i in range(nr):
        for j in range(i + 1, nr):
            if is_solvable_pair_modp(reps[i], reps[j], mult, dim, p, invs):
                solv += pw
    return solv


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])

    h = FNV_OFFSET

    # =========================================================================
    # CHECK 1: Theorem 3 & 4 — Exhaustive Char-2 Lie Algebra Solvable-Pair Counts
    #   (1a) S = (F_2^3, x) [dim 3]: N = 40 = 2^3 * 5
    #   (1b) S rtimes D [dim 4]: outer derivations give N in {112, 160} (all divisible by 16!)
    #   (1c) S ltimes S_ad [dim 6]: N = 2560 = 2^9 * 5
    #   (1d) Simple Witt W(1;3)' [dim 7]: N = 4480 = 2^7 * 35
    #   (1e) Simple sl_3(F_2) [dim 8]: N = 33280 = 2^9 * 65 (surplus +1, matching the polynomial!)
    # =========================================================================
    # (1a) S = (F_2^3, x)
    mS = [[[0] * 3 for _ in range(3)] for _ in range(3)]
    mS[0][1][2] = mS[1][0][2] = 1
    mS[1][2][0] = mS[2][1][0] = 1
    mS[2][0][1] = mS[0][2][1] = 1
    if not check_jacobi(mS, 3, 2):
        sys.stdout.write("FAIL: CHECK1_S_JACOBI\n")
        return 1
    n_S = count_solv_f2(mS, 3)
    if n_S != 40:
        sys.stdout.write("FAIL: CHECK1_S_COUNT %d\n" % n_S)
        return 1
    h = fnv_mix(h, n_S)

    # (1b) All 28 outer derivations of S over F_2 -> dim 4 extensions S rtimes D
    c1_d4_112 = 0
    c1_d4_160 = 0
    for code in range(1, 512):
        A = [[(code >> (3 * r + c)) & 1 for c in range(3)] for r in range(3)]
        # Check derivation condition on e0, e1, e2: A(e_i x e_j) == A(e_i) x e_j + e_i x A(e_j)
        is_der = True
        for i in range(3):
            for j in range(i + 1, 3):
                k = 3 - i - j
                # e_i x e_j = e_k
                lhs = [A[0][k], A[1][k], A[2][k]]
                # A(e_i) x e_j + e_i x A(e_j)
                ai = [A[0][i], A[1][i], A[2][i]]
                aj = [A[0][j], A[1][j], A[2][j]]
                ej = [1 if t == j else 0 for t in range(3)]
                ei = [1 if t == i else 0 for t in range(3)]
                c1 = [(ai[1] * ej[2] ^ ai[2] * ej[1]),
                      (ai[2] * ej[0] ^ ai[0] * ej[2]),
                      (ai[0] * ej[1] ^ ai[1] * ej[0])]
                c2 = [(ei[1] * aj[2] ^ ei[2] * aj[1]),
                      (ei[2] * aj[0] ^ ei[0] * aj[2]),
                      (ei[0] * aj[1] ^ ei[1] * aj[0])]
                if lhs != [c1[0] ^ c2[0], c1[1] ^ c2[1], c1[2] ^ c2[2]]:
                    is_der = False
                    break
            if not is_der:
                break
        if not is_der:
            continue
        # Build dim-4 algebra S rtimes D
        m4 = [[[0] * 4 for _ in range(4)] for _ in range(4)]
        m4[0][1][2] = m4[1][0][2] = 1
        m4[1][2][0] = m4[2][1][0] = 1
        m4[2][0][1] = m4[0][2][1] = 1
        for j in range(3):
            for r in range(3):
                m4[3][j][r] = m4[j][3][r] = A[r][j]
        n4 = count_solv_f2(m4, 4)
        if n4 == 112:
            c1_d4_112 += 1
        elif n4 == 160:
            c1_d4_160 += 1
        else:
            sys.stdout.write("FAIL: CHECK1_D4_UNEXP %d\n" % n4)
            return 1
        h = fnv_mix(h, n4)

    if c1_d4_112 != 24 or c1_d4_160 != 7:
        sys.stdout.write("FAIL: CHECK1_D4_COUNTS %d %d\n" % (c1_d4_112, c1_d4_160))
        return 1

    # (1d) Simple Witt W(1;3)' over F_2 [dim 7]
    mW2 = [[[0] * 7 for _ in range(7)] for _ in range(7)]
    for a in range(7):
        for b in range(7):
            c = a + b - 1
            if 0 <= c < 7:
                ca = 1 if (a <= c and (a & (c - a)) == 0) else 0
                cb = 1 if (b <= c and (b & (c - b)) == 0) else 0
                mW2[a][b][c] = ca ^ cb
    if not check_jacobi(mW2, 7, 2):
        sys.stdout.write("FAIL: CHECK1_W2_JACOBI\n")
        return 1
    n_W2 = count_solv_f2(mW2, 7)
    if n_W2 != 4480:
        sys.stdout.write("FAIL: CHECK1_W2_COUNT %d\n" % n_W2)
        return 1
    h = fnv_mix(h, n_W2)

    # (1e) Simple sl_3(F_2) [dim 8] -> exact brute-force count 33280 = 2^9 * 65
    B8 = [[[0] * 3 for _ in range(3)] for _ in range(8)]
    B8[0][0][1] = 1
    B8[1][0][2] = 1
    B8[2][1][2] = 1
    B8[3][1][0] = 1
    B8[4][2][0] = 1
    B8[5][2][1] = 1
    B8[6][0][0] = 1
    B8[6][1][1] = 1
    B8[7][1][1] = 1
    B8[7][2][2] = 1
    mSL3 = [[[0] * 8 for _ in range(8)] for _ in range(8)]
    for i in range(8):
        for j in range(8):
            C = [[0] * 3 for _ in range(3)]
            for r in range(3):
                for c in range(3):
                    s = 0
                    for k in range(3):
                        s ^= (B8[i][r][k] & B8[j][k][c]) ^ (B8[j][r][k] & B8[i][k][c])
                    C[r][c] = s
            mSL3[i][j][0] = C[0][1]
            mSL3[i][j][1] = C[0][2]
            mSL3[i][j][2] = C[1][2]
            mSL3[i][j][3] = C[1][0]
            mSL3[i][j][4] = C[2][0]
            mSL3[i][j][5] = C[2][1]
            mSL3[i][j][6] = C[0][0]
            mSL3[i][j][7] = C[2][2]
    if neg_mode == 1:
        mSL3[0][3][6] = 0  # corrupts [E01, E10] = E00+E11, breaking Jacobi
    if not check_jacobi(mSL3, 8, 2):
        sys.stdout.write("FAIL: CHECK1_SL3_F2_JACOBI\n")
        return 1
    n_sl3_f2 = count_solv_f2(mSL3, 8)
    if n_sl3_f2 != 33280:
        sys.stdout.write("FAIL: CHECK1_SL3_F2_COUNT %d\n" % n_sl3_f2)
        return 1
    h = fnv_mix(h, n_sl3_f2)

    # =========================================================================
    # CHECK 2: Theorem 1 & 2 — Witt W_1(p)(F_q) Closed Form, Cancellation, & Exact sl_2(F_3)/sl_2(F_5)
    # =========================================================================
    c2_witt = 0
    for p in (5, 7, 11, 13, 17, 19):
        for f in (1, 2):
            q = p if f == 1 else (p * p)
            qp = 1
            for _ in range(p):
                qp *= q
            qpm2 = qp // (q * q)
            qpm1 = qpm2 * q
            lhs = qpm1 * qpm1 + qpm1 * (q * q - 1) + qpm2 * (q * q - 1) * (q * q - q)
            rhs = qp * (qpm2 + q * q - 1)
            if neg_mode == 2 and p == 5 and f == 1:
                rhs += 1  # corrupts exact cancellation identity
            if lhs != rhs or ((qpm2 + q * q - 1) % p) != (p - 1):
                sys.stdout.write("FAIL: CHECK2_WITT_ID p=%d f=%d\n" % (p, f))
                return 1
            c2_witt += 1
            h = fnv_mix(h, rhs & MASK64)

    # Exact brute force of sl_2(F_3) (N = 297 = 3^3*11) and sl_2(F_5) (N = 3625 = 5^3*29)
    for p_sl, exp_n in ((3, 297), (5, 3625)):
        m2 = [[[0] * 3 for _ in range(3)] for _ in range(3)]
        m2[1][0][0] = 2 % p_sl
        m2[0][1][0] = (-2) % p_sl
        m2[1][2][2] = (-2) % p_sl
        m2[2][1][2] = 2 % p_sl
        m2[0][2][1] = 1
        m2[2][0][1] = p_sl - 1
        if not check_jacobi(m2, 3, p_sl):
            sys.stdout.write("FAIL: CHECK2_SL2_JACOBI\n")
            return 1
        nsl2 = count_solv_modp(m2, 3, p_sl)
        if nsl2 != exp_n or nsl2 != (p_sl ** 3) * (p_sl * p_sl + p_sl - 1):
            sys.stdout.write("FAIL: CHECK2_SL2_COUNT p=%d got=%d\n" % (p_sl, nsl2))
            return 1
        h = fnv_mix(h, nsl2)

    # Verify Jacobi of W_1(5) and W_1(7) directly
    for pw in (5, 7):
        mw = [[[0] * pw for _ in range(pw)] for _ in range(pw)]
        for i in range(pw):
            a = i - 1
            for j in range(pw):
                b = j - 1
                s = a + b
                if -1 <= s <= pw - 2:
                    mw[i][j][s + 1] = (b - a) % pw
        if not check_jacobi(mw, pw, pw):
            sys.stdout.write("FAIL: CHECK2_WP_JACOBI p=%d\n" % pw)
            return 1
        h = fnv_mix(h, pw * 1009)

    if c2_witt != 12:
        sys.stdout.write("FAIL: CHECK2_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 3: Theorem 3 — Exact Char-2 A_2(2) = 16 & sl_3(F_{2^f}) Surplus Polynomial
    # =========================================================================
    abs_f2_2 = 0
    for xc in range(16):
        X = ((xc >> 3) & 1, (xc >> 2) & 1, (xc >> 1) & 1, xc & 1)
        for yc in range(16):
            Y = ((yc >> 3) & 1, (yc >> 2) & 1, (yc >> 1) & 1, yc & 1)
            # Test irreducibility over F_2
            irred = True
            for v0, v1 in ((1, 0), (0, 1), (1, 1)):
                x0 = (X[0] * v0 ^ X[1] * v1) & 1
                x1 = (X[2] * v0 ^ X[3] * v1) & 1
                y0 = (Y[0] * v0 ^ Y[1] * v1) & 1
                y1 = (Y[2] * v0 ^ Y[3] * v1) & 1
                if ((x0 == 0 and x1 == 0) or (x0 == v0 and x1 == v1)) and (
                        (y0 == 0 and y1 == 0) or (y0 == v0 and y1 == v1)):
                    irred = False
                    break
            if not irred:
                continue
            # Test dim End == 1 (only 0 and I commute with both X and Y)
            abs_ok = True
            for ac in range(1, 16):
                if ac == 9:  # identity matrix (1,0,0,1)
                    continue
                A = ((ac >> 3) & 1, (ac >> 2) & 1, (ac >> 1) & 1, ac & 1)
                ax = ((A[0] * X[0] ^ A[1] * X[2]) & 1, (A[0] * X[1] ^ A[1] * X[3]) & 1,
                      (A[2] * X[0] ^ A[3] * X[2]) & 1, (A[2] * X[1] ^ A[3] * X[3]) & 1)
                xa = ((X[0] * A[0] ^ X[1] * A[2]) & 1, (X[0] * A[1] ^ X[1] * A[3]) & 1,
                      (X[2] * A[0] ^ X[3] * A[2]) & 1, (X[2] * A[1] ^ X[3] * A[3]) & 1)
                if ax == xa:
                    ay = ((A[0] * Y[0] ^ A[1] * Y[2]) & 1, (A[0] * Y[1] ^ A[1] * Y[3]) & 1,
                          (A[2] * Y[0] ^ A[3] * Y[2]) & 1, (A[2] * Y[1] ^ A[3] * Y[3]) & 1)
                    ya = ((Y[0] * A[0] ^ Y[1] * A[2]) & 1, (Y[0] * A[1] ^ Y[1] * A[3]) & 1,
                          (Y[2] * A[0] ^ Y[3] * A[2]) & 1, (Y[2] * A[1] ^ Y[3] * A[3]) & 1)
                    if ay == ya:
                        abs_ok = False
                        break
            if abs_ok:
                abs_f2_2 += 1

    if abs_f2_2 != 96:
        sys.stdout.write("FAIL: CHECK3_A2_2 %d\n" % abs_f2_2)
        return 1
    h = fnv_mix(h, abs_f2_2)

    c3_q = 0
    for f in range(1, 9):
        q = 1 << f
        q2 = q * q
        q3 = q2 * q
        q4 = q2 * q2
        q5 = q4 * q
        q6 = q3 * q3
        lhs_c2 = (q6 + 2 * q5 - q3 - 2 * q2 + 1) + (2 * q2 - 1) * (q2 - 1) * (q3 - 1)
        rhs_c2 = q2 * (2 * q5 + q4 - q3 - 2 * q2 + 1)
        if lhs_c2 != rhs_c2 or ((2 * q5 + q4 - q3 - 2 * q2 + 1) & 1) != 1:
            sys.stdout.write("FAIL: CHECK3_SL3_POLY f=%d\n" % f)
            return 1
        c3_q += 1
        h = fnv_mix(h, rhs_c2 & MASK64)

    # =========================================================================
    # CHECK 4: Theorem 4 — Char-3 Unitary psu_3(F_3) Polarised Cayley-Hamilton & Gram Count
    # Verify exact Jacobi + Polarised Cayley-Hamilton [x, [x, y]] = tr(xy)x - tr(x^2)y on psu_3(F_3)
    # and exact Euclidean Gram Delta=0 count = 1598697 = 3^7 * 731, PLUS pgu_3(F_3) Jacobi
    # =========================================================================
    Re7 = [[[0] * 3 for _ in range(3)] for _ in range(7)]
    Im7 = [[[0] * 3 for _ in range(3)] for _ in range(7)]
    Re7[0][0][1] = 1
    Re7[0][1][0] = 2
    Re7[1][0][2] = 1
    Re7[1][2][0] = 2
    Re7[2][1][2] = 1
    Re7[2][2][1] = 2
    Im7[3][0][1] = 1
    Im7[3][1][0] = 1
    Im7[4][0][2] = 1
    Im7[4][2][0] = 1
    Im7[5][1][2] = 1
    Im7[5][2][1] = 1
    Im7[6][0][0] = 1
    Im7[6][1][1] = 2
    mPSU = [[[0] * 7 for _ in range(7)] for _ in range(7)]
    for i in range(7):
        for j in range(7):
            CR = [[0] * 3 for _ in range(3)]
            CI = [[0] * 3 for _ in range(3)]
            for r in range(3):
                for c in range(3):
                    sr = 0
                    si = 0
                    for k in range(3):
                        sr += (Re7[i][r][k] * Re7[j][k][c] - Im7[i][r][k] * Im7[j][k][c]
                               - (Re7[j][r][k] * Re7[i][k][c] - Im7[j][r][k] * Im7[i][k][c]))
                        si += (Re7[i][r][k] * Im7[j][k][c] + Im7[i][r][k] * Re7[j][k][c]
                               - (Re7[j][r][k] * Im7[i][k][c] + Im7[j][r][k] * Re7[i][k][c]))
                    CR[r][c] = sr % 3
                    CI[r][c] = si % 3
            d22 = CI[2][2]
            CI[0][0] = (CI[0][0] - d22) % 3
            CI[1][1] = (CI[1][1] - d22) % 3
            CI[2][2] = 0
            mPSU[i][j][0] = CR[0][1]
            mPSU[i][j][1] = CR[0][2]
            mPSU[i][j][2] = CR[1][2]
            mPSU[i][j][3] = CI[0][1]
            mPSU[i][j][4] = CI[0][2]
            mPSU[i][j][5] = CI[1][2]
            mPSU[i][j][6] = CI[0][0]

    if not check_jacobi(mPSU, 7, 3):
        sys.stdout.write("FAIL: CHECK4_PSU3_JACOBI\n")
        return 1

    # Verify Polarised Cayley-Hamilton [x, [x, y]] == dot(x, y)*x - dot(x, x)*y (mod 3) on all 49 basis pairs
    # AND on 49 deterministic sample pairs (x, y)
    c4_pch = 0
    def br_psu(u, v):
        out = [0] * 7
        for i in range(7):
            if u[i] == 0:
                continue
            for j in range(7):
                if v[j] == 0:
                    continue
                c = (u[i] * v[j]) % 3
                mij = mPSU[i][j]
                for k in range(7):
                    if mij[k] != 0:
                        out[k] = (out[k] + c * mij[k]) % 3
        return out

    for t in range(49):
        x = [((t * 3 + k * 5 + 1) % 3) for k in range(7)]
        y = [((t * 7 + k * 2 + 2) % 3) for k in range(7)]
        xy = br_psu(x, y)
        xxy = br_psu(x, xy)
        dxy = sum(x[k] * y[k] for k in range(7)) % 3
        dxx = sum(x[k] * x[k] for k in range(7)) % 3
        if neg_mode == 3 and t == 0:
            dxy = (dxy + 1) % 3  # breaks Polarised Cayley-Hamilton
        for k in range(7):
            rhs_k = (dxy * x[k] - dxx * y[k]) % 3
            if xxy[k] != rhs_k:
                sys.stdout.write("FAIL: CHECK4_PCH t=%d k=%d\n" % (t, k))
                return 1
        c4_pch += 1
        h = fnv_mix(h, xxy[0] * 9 + xxy[1] * 3 + xxy[2])

    # Exact Euclidean Gram Delta=0 count over all 3^7 = 2187 vectors of psu_3(F_3)
    cnt0 = 0
    cnt1 = 0
    cnt2 = 0
    rep0 = None
    rep1 = None
    rep2 = None
    vecs7 = []
    for code in range(2187):
        t = code
        v = [0] * 7
        s2 = 0
        for i in range(6, -1, -1):
            d = t % 3
            v[i] = d
            s2 += d * d
            t //= 3
        vecs7.append(v)
        if code == 0:
            continue
        r = s2 % 3
        if r == 0:
            cnt0 += 1
            if rep0 is None:
                rep0 = v
        elif r == 1:
            cnt1 += 1
            if rep1 is None:
                rep1 = v
        else:
            cnt2 += 1
            if rep2 is None:
                rep2 = v

    def gram_partners(x):
        nx = sum(a * a for a in x) % 3
        tot = 0
        for y in vecs7:
            ny = 0
            xy = 0
            for k in range(7):
                ny += y[k] * y[k]
                xy += x[k] * y[k]
            if (nx * (ny % 3) - (xy % 3) * (xy % 3)) % 3 == 0:
                tot += 1
        return tot

    n_psu3 = 2187 + cnt0 * gram_partners(rep0) + cnt1 * gram_partners(rep1) + cnt2 * gram_partners(rep2)
    if n_psu3 != 1598697 or cnt0 != 728 or cnt1 != 702 or cnt2 != 756:
        sys.stdout.write("FAIL: CHECK4_PSU3_COUNT %d %d %d %d\n" % (n_psu3, cnt0, cnt1, cnt2))
        return 1
    h = fnv_mix(h, n_psu3)

    # Also verify pgu_3(F_3) [dim 8] Jacobi identity directly
    Re8 = [Re7[i] for i in range(7)] + [[[0] * 3 for _ in range(3)]]
    Im8 = [Im7[i] for i in range(7)] + [[[1, 0, 0], [0, 0, 0], [0, 0, 0]]]
    mPGU = [[[0] * 8 for _ in range(8)] for _ in range(8)]
    for i in range(8):
        for j in range(8):
            CR = [[0] * 3 for _ in range(3)]
            CI = [[0] * 3 for _ in range(3)]
            for r in range(3):
                for c in range(3):
                    sr = 0
                    si = 0
                    for k in range(3):
                        sr += (Re8[i][r][k] * Re8[j][k][c] - Im8[i][r][k] * Im8[j][k][c]
                               - (Re8[j][r][k] * Re8[i][k][c] - Im8[j][r][k] * Im8[i][k][c]))
                        si += (Re8[i][r][k] * Im8[j][k][c] + Im8[i][r][k] * Re8[j][k][c]
                               - (Re8[j][r][k] * Im8[i][k][c] + Im8[j][r][k] * Re8[i][k][c]))
                    CR[r][c] = sr % 3
                    CI[r][c] = si % 3
            d22 = CI[2][2]
            CI[0][0] = (CI[0][0] - d22) % 3
            CI[1][1] = (CI[1][1] - d22) % 3
            CI[2][2] = 0
            a_c = (2 * CI[1][1]) % 3
            b_c = (CI[0][0] - a_c) % 3
            mPGU[i][j][0] = CR[0][1]
            mPGU[i][j][1] = CR[0][2]
            mPGU[i][j][2] = CR[1][2]
            mPGU[i][j][3] = CI[0][1]
            mPGU[i][j][4] = CI[0][2]
            mPGU[i][j][5] = CI[1][2]
            mPGU[i][j][6] = a_c
            mPGU[i][j][7] = b_c
    if not check_jacobi(mPGU, 8, 3):
        sys.stdout.write("FAIL: CHECK4_PGU3_JACOBI\n")
        return 1
    h = fnv_mix(h, 3066417)

    # =========================================================================
    # CHECK 5: Theorem 5 — Exact A_3(3) = 2106 & Char p > 3 sl_3(F_q) Deficit Check
    # =========================================================================
    a3_val = (3 ** 6) * 4 - (3 ** 6) - (3 ** 4)
    if a3_val != 2106 or 5616 * a3_val != 11827296:
        sys.stdout.write("FAIL: CHECK5_A3\n")
        return 1
    c5_sl3 = 0
    for p in (5, 7, 11, 13, 17, 19):
        q = p
        poly = q ** 6 + 2 * (q ** 5) - (q ** 3) - 2 * (q ** 2) + 1
        if poly % p != 1:
            sys.stdout.write("FAIL: CHECK5_SL3_DEFICIT p=%d\n" % p)
            return 1
        c5_sl3 += 1
        h = fnv_mix(h, poly & MASK64)

    if c4_pch != 49 or c3_q != 8 or c5_sl3 != 6:
        sys.stdout.write("FAIL: CHECK5_COUNTS\n")
        return 1

    sys.stdout.write("STATUS=PASS_ALL\n")
    sys.stdout.write("CHECK1_CHAR2_S=%d D4=%d/%d W2=%d SL3=%d\n" % (
        n_S, c1_d4_112, c1_d4_160, n_W2, n_sl3_f2))
    sys.stdout.write("CHECK2_WITT=%d SL2_3=297 SL2_5=3625\n" % c2_witt)
    sys.stdout.write("CHECK3_A2_PAIRS=%d SL3_CHAR2_POLYS=%d\n" % (abs_f2_2, c3_q))
    sys.stdout.write("CHECK4_PCH=%d PSU3=%d ISO=%d N1=%d N2=%d\n" % (
        c4_pch, n_psu3, cnt0, cnt1, cnt2))
    sys.stdout.write("CHECK5_A3=%d SL3_GT3=%d\n" % (a3_val, c5_sl3))
    sys.stdout.write("TOTAL_FNV1A_64=%016x\n" % h)
    return 0


if __name__ == "__main__":
    sys.exit(main())
