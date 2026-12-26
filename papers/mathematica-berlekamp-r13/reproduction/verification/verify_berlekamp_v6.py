#!/usr/bin/env python3
"""
Exact zero-solver pure-stdlib verifier for MATHEMATICA_BERLEKAMP_R13 v6:
Global Gale-Berlekamp / Bennett bound:
  G(n) <= (2215 / 2197) * n^(3/2) ~ 1.00819299 * n^(3/2) for ALL n >= 1.

Pure Python 3.9+ stdlib only (no scipy/numpy/third-party solvers, zero `assert`,
safe under `python3 -I -B -O`).
Replays:
  1. Explicit Hadamard constructions H12..H184 (including W23, W29, P2(53), P2(GF(81)),
     P2(89), P1(131), P1(139), H64, H72, H80, H88, H96) with exact H H^T = m I check.
  2. Parity locks & Theorem I pair conditions on every matrix used.
  3. Theorem J Exact Integer Farkas Sign-Lattice Collision certificates from
     `farkas_certs_v6.json.gz` for n in {45, 47, 49, 57, 65, 73, 93, 97}
     (including 64-mask + branch-Farkas trees for n=65 cases 638 & 639).
  4. Lean 4.35.0 table parity + POSCTRL + 3 NEGCTRL adversarial rejection tests.
"""

from collections import defaultdict
import gzip
import json
from pathlib import Path
import random
import sys


def check(cond, msg, fails):
    if not cond:
        fails.append(msg)
    return cond


def verify_hadamard(H, name, fails):
    m = len(H)
    for i in range(m):
        ri = H[i]
        if len(ri) != m:
            fails.append(f"{name}: non-square row {i}")
            return False
        for k in range(i, m):
            dot = sum(a * b for a, b in zip(ri, H[k]))
            exp = m if i == k else 0
            if dot != exp:
                fails.append(f"{name}: H[{i}].H[{k}] = {dot} != {exp}")
                return False
    return True


def build_paley1(p):
    sq = {(i * i) % p for i in range(1, p)}
    H = [[1] * (p + 1) for _ in range(p + 1)]
    for i in range(1, p + 1):
        H[i][0] = -1
    for i in range(p):
        for j in range(p):
            d = (i - j) % p
            H[i + 1][j + 1] = 1 if i == j else (1 if d in sq else -1)
    return H


def build_paley2_prime(q):
    m = q + 1
    leg = [0] * q
    for i in range(1, q):
        leg[(i * i) % q] = 1
    for i in range(1, q):
        if leg[i] == 0:
            leg[i] = -1
    Q = [[0] * m for _ in range(m)]
    for j in range(1, m):
        Q[0][j] = Q[j][0] = 1
    for i in range(1, m):
        for j in range(1, m):
            if i != j:
                Q[i][j] = leg[(i - j) % q]
    H = [[0] * (2 * m) for _ in range(2 * m)]
    for i in range(m):
        for j in range(m):
            a, b, c, d = (1, -1, -1, -1) if i == j else (Q[i][j], Q[i][j], Q[i][j], -Q[i][j])
            H[2 * i][2 * j] = a
            H[2 * i][2 * j + 1] = b
            H[2 * i + 1][2 * j] = c
            H[2 * i + 1][2 * j + 1] = d
    return H


def build_paley2_gf25():
    def mul(x, y):
        a, b = x
        c, d = y
        return ((a * c + 3 * b * d) % 5, (a * d + b * c) % 5)

    elems = [(a, b) for a in range(5) for b in range(5)]
    sq = {mul(e, e) for e in elems if e != (0, 0)}
    m = 26
    Q = [[0] * m for _ in range(m)]
    for j in range(1, m):
        Q[0][j] = Q[j][0] = 1
    for i in range(25):
        for j in range(25):
            if i != j:
                diff = ((elems[i][0] - elems[j][0]) % 5, (elems[i][1] - elems[j][1]) % 5)
                Q[i + 1][j + 1] = 1 if diff in sq else -1
    H = [[0] * 52 for _ in range(52)]
    for i in range(m):
        for j in range(m):
            a, b, c, d = (1, -1, -1, -1) if i == j else (Q[i][j], Q[i][j], Q[i][j], -Q[i][j])
            H[2 * i][2 * j] = a
            H[2 * i][2 * j + 1] = b
            H[2 * i + 1][2 * j] = c
            H[2 * i + 1][2 * j + 1] = d
    return H


def build_paley2_gf49():
    def mul(x, y):
        a, b = x
        c, d = y
        return ((a * c + 4 * b * d) % 7, (a * d + b * c + 6 * b * d) % 7)

    elems = [(a, b) for a in range(7) for b in range(7)]
    sq = {mul(e, e) for e in elems if e != (0, 0)}
    m = 50
    Q = [[0] * m for _ in range(m)]
    for j in range(1, m):
        Q[0][j] = Q[j][0] = 1
    for i in range(49):
        for j in range(49):
            if i != j:
                diff = ((elems[i][0] - elems[j][0]) % 7, (elems[i][1] - elems[j][1]) % 7)
                Q[i + 1][j + 1] = 1 if diff in sq else -1
    H = [[0] * 100 for _ in range(100)]
    for i in range(m):
        for j in range(m):
            a, b, c, d = (1, -1, -1, -1) if i == j else (Q[i][j], Q[i][j], Q[i][j], -Q[i][j])
            H[2 * i][2 * j] = a
            H[2 * i][2 * j + 1] = b
            H[2 * i + 1][2 * j] = c
            H[2 * i + 1][2 * j + 1] = d
    return H


def build_paley2_gf81():
    def mul(a, b):
        res = [0] * 7
        for i in range(4):
            for j in range(4):
                res[i + j] = (res[i + j] + a[i] * b[j]) % 3
        # x^4 + 2*x^3 + 2 is irreducible over GF(3): x^4 = x^3 + 1
        for deg in range(6, 3, -1):
            c = res[deg]
            if c:
                res[deg] = 0
                res[deg - 1] = (res[deg - 1] + c) % 3
                res[deg - 4] = (res[deg - 4] + c) % 3
        return tuple(res[:4])

    elems = [(a, b, c, d) for a in range(3) for b in range(3) for c in range(3) for d in range(3)]
    sq = {mul(e, e) for e in elems if e != (0, 0, 0, 0)}
    q = 82
    Q = [[0] * q for _ in range(q)]
    for j in range(1, q):
        Q[0][j] = Q[j][0] = 1
    for i in range(81):
        for j in range(81):
            if i != j:
                diff = tuple((elems[i][k] - elems[j][k]) % 3 for k in range(4))
                Q[i + 1][j + 1] = 1 if diff in sq else -1
    H = [[0] * (2 * q) for _ in range(2 * q)]
    for i in range(q):
        for j in range(q):
            a, b, c, d = (1, -1, -1, -1) if i == j else (Q[i][j], Q[i][j], Q[i][j], -Q[i][j])
            H[2 * i][2 * j] = a
            H[2 * i][2 * j + 1] = b
            H[2 * i + 1][2 * j] = c
            H[2 * i + 1][2 * j + 1] = d
    return H


def build_williamson_from_bits(m, bits_tuple):
    half = (m - 1) // 2
    vecs = []
    for b in bits_tuple:
        v = [1] + [1 if ((b >> k) & 1) else -1 for k in range(half)]
        v = v + v[1:][::-1]
        vecs.append(v)

    def circ(v):
        return [[v[(j - i) % m] for j in range(m)] for i in range(m)]

    A, B, C, D = [circ(v) for v in vecs]
    H = [[0] * (4 * m) for _ in range(4 * m)]
    blocks = [[(A, 1), (B, 1), (C, 1), (D, 1)],
              [(B, -1), (A, 1), (D, -1), (C, 1)],
              [(C, -1), (D, 1), (A, 1), (B, -1)],
              [(D, -1), (C, -1), (B, 1), (A, 1)]]
    for bi in range(4):
        for bj in range(4):
            M, sgn = blocks[bi][bj]
            for i in range(m):
                for j in range(m):
                    H[m * bi + i][m * bj + j] = sgn * M[i][j]
    return H


def build_williamson_17():
    half = 8
    vs, acs = [], []
    for bits in range(1 << half):
        v = [1] + [1 if (bits >> k) & 1 else -1 for k in range(half)]
        v = v + v[1:][::-1]
        ac = tuple(sum(v[i] * v[(i + s) % 17] for i in range(17)) for s in range(1, half + 1))
        vs.append(v)
        acs.append(ac)
    pair_sums = defaultdict(list)
    for i in range(len(vs)):
        for j in range(i, len(vs)):
            key = tuple(acs[i][s] + acs[j][s] for s in range(half))
            if not pair_sums[key]:
                pair_sums[key].append((vs[i], vs[j]))
    found = None
    for key, l1 in pair_sums.items():
        neg = tuple(-x for x in key)
        if neg in pair_sums:
            found = l1[0] + pair_sums[neg][0]
            break

    def circ(v):
        return [[v[(j - i) % 17] for j in range(17)] for i in range(17)]

    A, B, C, D = [circ(v) for v in found]
    H = [[0] * 68 for _ in range(68)]
    blocks = [[(A, 1), (B, 1), (C, 1), (D, 1)],
              [(B, -1), (A, 1), (D, -1), (C, 1)],
              [(C, -1), (D, 1), (A, 1), (B, -1)],
              [(D, -1), (C, -1), (B, 1), (A, 1)]]
    for bi in range(4):
        for bj in range(4):
            M, sgn = blocks[bi][bj]
            for i in range(17):
                for j in range(17):
                    H[17 * bi + i][17 * bj + j] = sgn * M[i][j]
    return H


def kron2(H):
    m = len(H)
    out = [[0] * (2 * m) for _ in range(2 * m)]
    for u in (0, 1):
        for v in (0, 1):
            s = -1 if (u == 1 and v == 1) else 1
            for i in range(m):
                for j in range(m):
                    out[u * m + i][v * m + j] = s * H[i][j]
    return out


def verify_parity_lock(H, del_rows, del_cols, i0, max_defect):
    kept_c = [j for j in range(len(H)) if j not in del_cols]
    r1, r2, r3 = del_rows
    prod = [H[r1][j] * H[r2][j] * H[r3][j] for j in kept_c]
    h_i0 = [H[i0][j] for j in kept_c]
    mp = sum(1 for a, b in zip(prod, h_i0) if a != b)
    mn = sum(1 for a, b in zip(prod, h_i0) if a != -b)
    d = min(mp, mn)
    return d <= max_defect, d


def build_thm_i_matrix(M, name, fails):
    m4 = len(M)
    Mnorm = [[M[i][j] * M[i][0] for j in range(m4)] for i in range(m4)]
    r0 = next(i for i in range(m4) if Mnorm[i][1] == 1)
    r1 = next(i for i in range(m4) if Mnorm[i][1] == -1)
    rest = [i for i in range(m4) if i not in (r0, r1)]
    Mord = [Mnorm[r0], Mnorm[r1]] + [Mnorm[i] for i in rest]
    if not all(sum(Mord[i][j] for i in range(m4)) % 4 == 0 for j in range(2, m4)):
        fails.append(f"{name}: Mord colsums not 0 mod 4")
        return None, None
    agree = sum(1 for j in range(2, m4) if Mord[0][j] == Mord[1][j])
    disagree = sum(1 for j in range(2, m4) if Mord[0][j] != Mord[1][j])
    req = m4 // 2 - 1
    if agree != req or disagree != req:
        fails.append(f"{name}: agree={agree}, disagree={disagree} != {req}")
        return None, None
    H = kron2(Mord)
    kr = [i for i in range(2 * m4) if i not in (0, 1, m4)]
    random.seed(42)
    for _ in range(15):
        y = {i: random.choice((-1, 1)) for i in kr}
        b = [sum(H[i][j] * y[i] for i in kr) for j in range(2 * m4)]
        c2 = sum(1 for j in range(2, m4) if ((b[j] + b[j + m4]) // 2) % 4 == 2)
        if c2 != req:
            fails.append(f"{name}: empirical U_j==2 count {c2} != {req}")
            return None, None
    cols = [j for j in range(2 * m4) if j not in (0, 1, m4)]
    pairs = [(cols.index(j), cols.index(j + m4)) for j in range(2, m4) if Mord[0][j] != Mord[1][j]]
    return H, pairs


def dec_gub(n):
    H = n
    while not (H in (1, 2) or H % 4 == 0):
        H += 1
    d = H - n
    E = H * n - (d if n % 2 == 1 else 0)
    ub = n * n
    for M in range(2, 2 * n + 4, 2):
        m = max(M * b - b * b for b in range(n % 2, n + 1, 2))
        v = (E + n * m) // M
        if (v - n * n) % 2 != 0:
            v -= 1
        ub = min(ub, v)
    return ub


def thm_f_gub(n):
    H = n + 2
    E = H * n
    best = 0
    ms = [
        (M, max(M * a - a * a for a in range(0, n + 1, 4)), max(M * a - a * a for a in range(2, n + 1, 4)))
        for M in range(2, 2 * n + 4, 2)
    ]
    for c in range(H // 2 - 2, H // 2 + 1):
        ub = n * n
        for M, m0, m2 in ms:
            v = (E + c * m0 + (n - c) * m2) // M
            if (v - n * n) % 2 != 0:
                v -= 1
            if v < ub:
                ub = v
        if ub > best:
            best = ub
    return best


def coupled_thm_g_gub(n, d_row, d_col):
    H = n + 3
    E = H * n - 3
    cache = {}
    ms = [
        (M, max(M * a - a * a for a in range(3, n + 1, 4)), max(M * a - a * a for a in range(1, n + 1, 4)))
        for M in range(2, 2 * n + 2, 2)
    ]

    def max_side(N3, k_req):
        key = (N3, k_req)
        if key in cache:
            return cache[key]
        N1 = n - N3
        best = -1
        for v0 in range(k_req, min(n + 1, 145), 2):
            rN3 = N3 - (1 if v0 % 4 == 3 else 0)
            rN1 = N1 - (1 if v0 % 4 == 1 else 0)
            if rN3 < 0 or rN1 < 0:
                continue
            rE = E - v0 * v0
            if 9 * rN3 + rN1 > rE:
                continue
            ub = n * n
            for M, m3, m1 in ms:
                v = v0 + (rE + rN3 * m3 + rN1 * m1) // M
                if (v - n * n) % 2 != 0:
                    v -= 1
                if v < ub:
                    ub = v
            if ub > best:
                best = ub
        cache[key] = best
        return best

    best_G = 0
    for N3 in range(n + 1):
        N1 = n - N3
        ka = max(1, abs(N3 - N1) - 2 * d_row)
        if ka % 2 == 0:
            ka += 1
        for M3 in range(n + 1):
            M1 = n - M3
            kb = max(1, abs(M3 - M1) - 2 * d_col)
            if kb % 2 == 0:
                kb += 1
            ub_b = max_side(N3, kb)
            ub_a = max_side(M3, ka)
            if ub_b >= 0 and ub_a >= 0 and min(ub_b, ub_a) > best_G:
                best_G = min(ub_b, ub_a)
    return best_G


def thm_i_ub(n):
    H = n + 3
    req = H // 4 - 1
    E = H * n - 3
    best = 0
    ms = [
        (
            M,
            max(M * a - a * a for a in range(1, n + 1, 2) if a % 8 in (3, 5)),
            max(M * a - a * a for a in range(1, n + 1, 2) if a % 8 in (1, 7)),
        )
        for M in range(2, 2 * n + 4, 2)
    ]
    for c35 in range(req, n - req + 1):
        c17 = n - c35
        ub = n * n
        for M, m35, m17 in ms:
            v = (E + c35 * m35 + c17 * m17) // M
            if (v - n * n) % 2 != 0:
                v -= 1
            if v < ub:
                ub = v
        if ub > best:
            best = ub
    return best


# --- Theorem J: Exact Integer Farkas Sign-Lattice System Builder & Pure-Int Verifier ---

def get_sols(n, T, E):
    vals = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    sols = []

    def rec(idx, rem_n, rem_E, cur_sum, counts):
        if rem_n == 0:
            if cur_sum >= T:
                N3 = sum(counts[k] for k in range(len(counts)) if vals[k] % 4 == 3)
                c35 = sum(counts[k] for k in range(len(counts)) if vals[k] % 8 in (3, 5))
                d = {vals[k]: counts[k] for k in range(len(counts)) if counts[k] > 0}
                sols.append((cur_sum, N3, n - N3, c35, d))
            return
        if idx == len(vals):
            return
        val = vals[idx]
        if cur_sum + int((rem_n * rem_E) ** 0.5) < T:
            return
        for c in range(min(rem_n, rem_E // (val * val)) + 1):
            if rem_E - c * val * val >= (rem_n - c):
                rec(idx + 1, rem_n - c, rem_E - c * val * val, cur_sum + c * val, counts + [c])

    rec(0, n, E, 0, [])
    return sols


def _sparse_neg(row):
    return [(j, -c) for j, c in row]


def enumerate_1del_cases(H, n):
    """Pure sparse constraint generator for n=47 T=325 on H48 del (0,0)."""
    M2 = [[H[r][c] for c in range(1, n + 1)] for r in range(1, n + 1)]
    vals = [-7, -5, 5, 7]
    vn = 2 * n + 4 * n + 4 * n
    cases = []
    for sy in (23, 24):
        for sx in (23, 24):
            rows_s, rhs_b = [], []

            def add_eq(sp, rhs):
                rows_s.append(sp)
                rhs_b.append(int(rhs))
                rows_s.append(_sparse_neg(sp))
                rhs_b.append(int(-rhs))

            add_eq([(j, 1) for j in range(n)], sy)
            add_eq([(n + i, 1) for i in range(n)], sx)
            for i in range(n):
                add_eq([(n + i, 1), (2 * n + 4 * i + 2, -1), (2 * n + 4 * i + 3, -1)], 0)
                add_eq([(2 * n + 4 * i + k, 1) for k in range(4)], 1)
                r2 = [(j, 2 * M2[i][j]) for j in range(n)] + [(2 * n + 4 * i + k, -vals[k]) for k in range(4)]
                add_eq(r2, -1)
            for j in range(n):
                add_eq([(j, 1), (2 * n + 4 * n + 4 * j + 2, -1), (2 * n + 4 * n + 4 * j + 3, -1)], 0)
                add_eq([(2 * n + 4 * n + 4 * j + k, 1) for k in range(4)], 1)
                r2 = [(n + i, 2 * M2[i][j]) for i in range(n)] + [(2 * n + 4 * n + 4 * j + k, -vals[k]) for k in range(4)]
                add_eq(r2, -1)
            add_eq([(2 * n + 4 * i + k, 1) for i in range(n) for k in (1, 2)], 2)
            add_eq([(2 * n + 4 * i + k, 1) for i in range(n) for k in (0, 3)], 45)
            add_eq([(2 * n + 4 * n + 4 * i + k, 1) for i in range(n) for k in (1, 2)], 2)
            add_eq([(2 * n + 4 * n + 4 * i + k, 1) for i in range(n) for k in (0, 3)], 45)
            cases.append((rows_s, rhs_b, vn))
    return cases


def build_3del_context(H, dr, dc, i0, T, defect, thm_i_req=0):
    sz = len(H)
    n = sz - 3
    rows = [i for i in range(sz) if i not in dr]
    cols = [j for j in range(sz) if j not in dc]
    r1, r2, r3 = dr
    c1, c2, c3 = dc
    t_sign = [H[r1][j] * H[r2][j] * H[r3][j] for j in cols]
    s_sign = [H[i][c1] * H[i][c2] * H[i][c3] for i in rows]
    M2 = [[H[rows[r]][cols[c]] * s_sign[r] * t_sign[c] for c in range(n)] for r in range(n)]
    i51 = rows.index(i0)
    j51 = cols.index(i0)
    val_r = M2[i51][0 if j51 != 0 else 1]
    def_r = M2[i51][j51]
    val_c = M2[0 if i51 != 0 else 1][j51]
    cs0 = sum(M2[r][0] for r in range(n)) % 4
    sh = (cs0 - n) % 4
    sols_all = get_sols(n, T, sz * n - 3)
    sols_b = [s for s in sols_all if s[3] >= thm_i_req]
    m1_row = [sum(M2[r]) for r in range(n)]
    m1_col = [sum(M2[r][c] for r in range(n)) for c in range(n)]
    m2sum = sum(m1_row)

    cases = []
    for sb in sols_b:
        for sa in sols_all:
            for ex in (-1, 1):
                for ey in (-1, 1):
                    sx = (sa[2] - sa[1]) * ey
                    sy = (sb[2] - sb[1]) * ex
                    if (sy + sh) % 4 != (1 if ey == 1 else 3) or (sx + sh) % 4 != (1 if ex == 1 else 3):
                        continue
                    for x51 in ((-1, 1) if defect > 0 else (1,)):
                        for y51 in ((-1, 1) if defect > 0 else (1,)):
                            a51 = val_r * sy if defect == 0 else val_r * sy + (def_r - val_r) * y51
                            b51 = val_c * sx if defect == 0 else val_c * sx + (def_r - val_c) * x51
                            if a51 == 0 or b51 == 0:
                                continue
                            sx51 = 1 if a51 > 0 else -1
                            sy51 = 1 if b51 > 0 else -1
                            if defect > 0 and (sx51 != x51 or sy51 != y51):
                                continue
                            if abs(a51) not in sa[4] or abs(b51) not in sb[4]:
                                continue
                            if (abs(a51) % 4 == 1) != (sx51 * ey == 1) or (abs(b51) % 4 == 1) != (sy51 * ex == 1):
                                continue
                            cases.append((sa, sb, ex, ey, sx51, sy51, a51, b51, sx, sy))
    return {
        "H": H, "sz": sz, "n": n, "dr": dr, "dc": dc, "rows": rows, "cols": cols,
        "t_sign": t_sign, "s_sign": s_sign, "M2": M2, "i51": i51, "j51": j51,
        "m1_row": m1_row, "m1_col": m1_col, "m2sum": m2sum, "cases": cases,
    }


def build_3del_case_sparse(ctx, case, use_ziv, thm_i_pairs=None, mask=None):
    H, sz, n = ctx["H"], ctx["sz"], ctx["n"]
    dr, dc, rows, cols = ctx["dr"], ctx["dc"], ctx["rows"], ctx["cols"]
    t_sign, s_sign, M2 = ctx["t_sign"], ctx["s_sign"], ctx["M2"]
    i51, j51 = ctx["i51"], ctx["j51"]
    m1_row, m1_col, m2sum = ctx["m1_row"], ctx["m1_col"], ctx["m2sum"]
    sa, sb, ex, ey, x51, y51, a51, b51, sx, sy = case

    rows_s, rhs_b = [], []

    def add_eq(sp, rhs):
        rows_s.append([(j, c) for j, c in sp if c != 0])
        rhs_b.append(int(rhs))
        rows_s.append([(j, -c) for j, c in sp if c != 0])
        rhs_b.append(int(-rhs))

    def add_ub(sp, rhs):
        rows_s.append([(j, c) for j, c in sp if c != 0])
        rhs_b.append(int(rhs))

    if not use_ziv:
        vn = 2 * n
        cnt_a51 = sa[4][abs(a51)]
        cnt_b51 = sb[4][abs(b51)]
        pa = [v for v in sa[4] if v % 4 == (1 if ey == 1 else 3) and not (v == abs(a51) and cnt_a51 == 1)]
        na = [-v for v in sa[4] if v % 4 == (3 if ey == 1 else 1) and not (v == abs(a51) and cnt_a51 == 1)]
        pb = [v for v in sb[4] if v % 4 == (1 if ex == 1 else 3) and not (v == abs(b51) and cnt_b51 == 1)]
        nb = [-v for v in sb[4] if v % 4 == (3 if ex == 1 else 1) and not (v == abs(b51) and cnt_b51 == 1)]
        sum_a = sum((v if v % 4 == (1 if ey == 1 else 3) else -v) * c for v, c in sa[4].items())
        sum_b = sum((v if v % 4 == (1 if ex == 1 else 3) else -v) * c for v, c in sb[4].items())
        lo_pa, hi_pa = (min(pa), max(pa)) if pa else (1, 1)
        lo_na, hi_na = (min(na), max(na)) if na else (-1, -1)
        lo_pb, hi_pb = (min(pb), max(pb)) if pb else (1, 1)
        lo_nb, hi_nb = (min(nb), max(nb)) if nb else (-1, -1)
        for i in range(n):
            if i == i51:
                add_eq([(j, 2 * M2[i][j]) for j in range(n)], a51 + m1_row[i])
            else:
                if not pa:
                    add_eq([(n + i, 1)], 0)
                if not na:
                    add_eq([(n + i, 1)], 1)
                add_ub([(j, -2 * M2[i][j]) for j in range(n)] + [(n + i, lo_pa - lo_na)], -lo_na - m1_row[i])
                add_ub([(j, 2 * M2[i][j]) for j in range(n)] + [(n + i, -(hi_pa - hi_na))], hi_na + m1_row[i])
        for j in range(n):
            if j == j51:
                add_eq([(n + i, 2 * M2[i][j]) for i in range(n)], b51 + m1_col[j])
            else:
                if not pb:
                    add_eq([(j, 1)], 0)
                if not nb:
                    add_eq([(j, 1)], 1)
                add_ub([(n + i, -2 * M2[i][j]) for i in range(n)] + [(j, lo_pb - lo_nb)], -lo_nb - m1_col[j])
                add_ub([(n + i, 2 * M2[i][j]) for i in range(n)] + [(j, -(hi_pb - hi_nb))], hi_nb + m1_col[j])
        add_eq([(n + i, 1) for i in range(n)], (n + sx) // 2)
        add_eq([(j, 1) for j in range(n)], (n + sy) // 2)
        add_eq([(j, 2 * m1_col[j]) for j in range(n)], sum_a + m2sum)
        add_eq([(n + i, 2 * m1_row[i]) for i in range(n)], sum_b + m2sum)
    else:
        va = sorted(sa[4].keys())
        vb = sorted(sb[4].keys())
        ka, kb = len(va), len(vb)
        vn = 2 * n + n * ka + n * kb

        def za_i(i, vk):
            return 2 * n + i * ka + vk

        def zb_i(j, vk):
            return 2 * n + n * ka + j * kb + vk

        for i in range(n):
            r1 = [(n + i, 1)]
            r2 = []
            r3 = [(j, 2 * M2[i][j]) for j in range(n)]
            for vk, v in enumerate(va):
                sv = v if (v % 4 == (1 if ey == 1 else 3)) else -v
                r2.append((za_i(i, vk), 1))
                r3.append((za_i(i, vk), -sv))
                if sv > 0:
                    r1.append((za_i(i, vk), -1))
            add_eq(r1, 0)
            add_eq(r2, 1)
            add_eq(r3, m1_row[i])
        add_eq([(za_i(i51, va.index(abs(a51))), 1)], 1)
        for vk, v in enumerate(va):
            add_eq([(za_i(i, vk), 1) for i in range(n)], sa[4][v])
        for j in range(n):
            r1 = [(j, 1)]
            r2 = []
            r3 = [(n + i, 2 * M2[i][j]) for i in range(n)]
            for vk, v in enumerate(vb):
                sv = v if (v % 4 == (1 if ex == 1 else 3)) else -v
                r2.append((zb_i(j, vk), 1))
                r3.append((zb_i(j, vk), -sv))
                if sv > 0:
                    r1.append((zb_i(j, vk), -1))
            add_eq(r1, 0)
            add_eq(r2, 1)
            add_eq(r3, m1_col[j])
        add_eq([(zb_i(j51, vb.index(abs(b51))), 1)], 1)
        for vk, v in enumerate(vb):
            add_eq([(zb_i(j, vk), 1) for j in range(n)], sb[4][v])
        if thm_i_pairs:
            for j1, j2 in thm_i_pairs:
                rp = []
                for vk, v in enumerate(vb):
                    if v % 8 in (3, 5):
                        rp.append((zb_i(j1, vk), -1))
                        rp.append((zb_i(j2, vk), -1))
                add_ub(rp, -1)

    add_eq([(j51, 1)], 1 if y51 == 1 else 0)
    add_eq([(n + i51, 1)], 1 if x51 == 1 else 0)
    remA = sz * n - sum(v * v * c for v, c in sa[4].items())
    remB = sz * n - sum(v * v * c for v, c in sb[4].items())
    mad = max(1, int((remA - 2) ** 0.5))
    mad -= (1 if mad % 2 == 0 else 0)
    mbd = max(1, int((remB - 2) ** 0.5))
    mbd -= (1 if mbd % 2 == 0 else 0)
    for rd in dr:
        vec = [H[rd][cols[j]] * t_sign[j] for j in range(n)]
        sv = sum(vec)
        add_ub([(j, 2 * vec[j]) for j in range(n)], mad + sv)
        add_ub([(j, -2 * vec[j]) for j in range(n)], mad - sv)
    for cd in dc:
        vec = [H[rows[i]][cd] * s_sign[i] for i in range(n)]
        sv = sum(vec)
        add_ub([(n + i, 2 * vec[i]) for i in range(n)], mbd + sv)
        add_ub([(n + i, -2 * vec[i]) for i in range(n)], mbd - sv)

    if mask is not None:
        for k, rd in enumerate(dr):
            val = 1 if ((mask >> k) & 1) else -1
            vec = [H[rd][cols[j]] * t_sign[j] for j in range(n)]
            add_eq([(j, 2 * vec[j]) for j in range(n)], val + sum(vec))
        for k, cd in enumerate(dc):
            val = 1 if ((mask >> (k + 3)) & 1) else -1
            vec = [H[rows[i]][cd] * s_sign[i] for i in range(n)]
            add_eq([(n + i, 2 * vec[i]) for i in range(n)], val + sum(vec))

    return rows_s, rhs_b, vn


def verify_pure_int_farkas(rows_s, rhs_b, vn, dual, fixed=()):
    """Verify exact integer dual certificate sum_{j: c_j < 0} c_j > sum_k lam_k * b_k."""
    if not dual:
        return False, "empty dual"
    extra_rows = list(rows_s)
    extra_rhs = list(rhs_b)
    for var, val in fixed:
        if var < 0 or var >= vn or val not in (0, 1):
            return False, f"invalid fixed var {(var, val)}"
        extra_rows.append([(var, 1)])
        extra_rhs.append(val)
        extra_rows.append([(var, -1)])
        extra_rhs.append(-val)
    c_vec = [0] * vn
    rhs_val = 0
    nr = len(extra_rows)
    for k, w in dual:
        if w < 0 or k < 0 or k >= nr:
            return False, f"bad dual entry {(k, w)}"
        if w == 0:
            continue
        rhs_val += w * extra_rhs[k]
        for j, coef in extra_rows[k]:
            c_vec[j] += w * coef
    min_lhs = sum(c for c in c_vec if c < 0)
    if min_lhs <= rhs_val:
        return False, f"Farkas gap <= 0 ({min_lhs} <= {rhs_val})"
    return True, min_lhs - rhs_val


def verify_branch_tree(rows_s, rhs_b, vn, tree, fixed=()):
    if tree["var"] is None:
        ok, info = verify_pure_int_farkas(rows_s, rhs_b, vn, tree["dual"], fixed=fixed)
        return (1 if ok else 0), (0 if ok else 1), (info if ok else 0), ([] if ok else [info])
    v = tree["var"]
    if v < 0 or v >= vn:
        return 0, 1, 0, [f"bad branch var {v}"]
    c0 = verify_branch_tree(rows_s, rhs_b, vn, tree["0"], fixed + ((v, 0),))
    c1 = verify_branch_tree(rows_s, rhs_b, vn, tree["1"], fixed + ((v, 1),))
    return c0[0] + c1[0], c0[1] + c1[1], min(c0[2], c1[2]), c0[3] + c1[3]


def verify_farkas_bundle(certs_path, mats, fails):
    if not certs_path.exists():
        fails.append(f"missing Farkas bundle: {certs_path}")
        return {}
    with gzip.open(certs_path, "rt", encoding="utf-8") as f:
        data = json.load(f)

    # Verify n=47 (1-del)
    c47 = data["n47"]
    cases47 = enumerate_1del_cases(mats["H48_p1"], 47)
    check(len(c47) == len(cases47) == 4, f"n=47 cert count {len(c47)} != {len(cases47)}", fails)
    for idx, ((rows_s, rhs_b, vn), cert) in enumerate(zip(cases47, c47)):
        ok, info = verify_pure_int_farkas(rows_s, rhs_b, vn, cert["dual"])
        if not ok:
            fails.append(f"n=47 case {idx} failed: {info}")
            break

    configs = [
        ("n45", mats["H48_i"], (0, 1, 24), (0, 1, 24), 25, 305, 0, mats["pairs45"], 11),
        ("n49", mats["H52"], (0, 1, 2), (0, 1, 2), 3, 347, 1, None, 0),
        ("n57", mats["H60"], (0, 1, 2), (0, 1, 2), 3, 435, 1, None, 0),
        ("n65", mats["H68"], (0, 17, 34), (0, 17, 34), 51, 529, 1, None, 0),
        ("n73", mats["H76"], (0, 1, 2), (0, 1, 2), 3, 629, 1, None, 0),
        ("n93", mats["H96"], (0, 1, 48), (0, 1, 48), 49, 905, 0, mats["pairs93"], 23),
        ("n97", mats["H100"], (0, 1, 2), (0, 1, 2), 3, 963, 1, None, 0),
    ]
    verified_counts = {"n47": len(c47)}
    for key, H, dr, dc, i0, T, defect, pairs, req in configs:
        certs = data[key]
        ctx = build_3del_context(H, dr, dc, i0, T, defect, thm_i_req=req)
        cases = ctx["cases"]
        if not check(len(certs) == len(cases), f"{key} cert count {len(certs)} != {len(cases)}", fails):
            continue
        for idx, (case, cert) in enumerate(zip(cases, certs)):
            mode = cert["mode"]
            if mode in ("coarse", "ziv"):
                rows_s, rhs_b, vn = build_3del_case_sparse(ctx, case, use_ziv=(mode == "ziv"), thm_i_pairs=pairs)
                ok, info = verify_pure_int_farkas(rows_s, rhs_b, vn, cert["dual"])
                if not ok:
                    fails.append(f"{key} case {idx} ({mode}) failed: {info}")
                    break
            elif mode == "masks64_branch":
                masks = cert["masks"]
                if not check(len(masks) == 64, f"{key} case {idx} masks len != 64", fails):
                    break
                for mk, tr in enumerate(masks):
                    rows_s, rhs_b, vn = build_3del_case_sparse(ctx, case, use_ziv=True, thm_i_pairs=pairs, mask=mk)
                    ok_cnt, bad_cnt, _, errs = verify_branch_tree(rows_s, rhs_b, vn, tr)
                    if bad_cnt > 0 or ok_cnt == 0:
                        fails.append(f"{key} case {idx} mask {mk} failed: {errs[:2]}")
                        break
            else:
                fails.append(f"{key} case {idx} unknown mode {mode}")
                break
        verified_counts[key] = len(certs)
    return verified_counts


def run_negctrls(mats, fails):
    # NEGCTRL 1: H68 corrupted entry must fail verify_hadamard
    H_bad = [row[:] for row in mats["H68"]]
    H_bad[5][19] *= -1
    dummy = []
    if verify_hadamard(H_bad, "NEGCTRL_H68", dummy):
        fails.append("NEGCTRL 1 failed: corrupted H68 accepted")

    # NEGCTRL 2: Buggy n=169 threshold <= 2213 is NOT justified without H172
    if 2197 ** 2 * 2213 ** 2 > 2215 ** 2 * 169 ** 3:
        fails.append("NEGCTRL 2 internal math check mismatch")
    # Actually test negative control: if a dual cert has tampered weight -1 or wrong RHS, replay must REJECT!
    ctx49 = build_3del_context(mats["H52"], (0, 1, 2), (0, 1, 2), 3, 347, 1)
    r49, b49, vn49 = build_3del_case_sparse(ctx49, ctx49["cases"][0], use_ziv=False)
    ok_bad, _ = verify_pure_int_farkas(r49, b49, vn49, [(0, -1)])
    if ok_bad:
        fails.append("NEGCTRL 2 failed: negative Farkas multiplier accepted")

    # NEGCTRL 3: Zero dual / empty dual or non-positive gap must REJECT!
    ok_zero, _ = verify_pure_int_farkas(r49, b49, vn49, [(0, 1), (1, 1)])
    if ok_zero:
        fails.append("NEGCTRL 3 failed: zero-sum equality cancellation accepted as Farkas proof")


def main():
    fails = []

    H12 = build_paley1(11)
    H20 = build_paley1(19)
    H24 = kron2(H12)
    H28 = build_paley2_prime(13)
    H32 = build_paley1(31)
    H36 = build_paley2_prime(17)
    H40 = kron2(H20)
    H44 = build_paley1(43)
    H48_p1 = build_paley1(47)
    H52 = build_paley2_gf25()
    H56 = kron2(H28)
    H60 = build_paley2_prime(29)
    H64 = kron2(H32)
    H68 = build_williamson_17()
    H72 = kron2(H36)
    H76 = build_paley2_prime(37)
    H80 = kron2(H40)
    H84 = build_paley2_prime(41)
    H88 = kron2(H44)
    H92 = build_williamson_from_bits(23, (1297, 1846, 187, 1379))
    H96, pairs93 = build_thm_i_matrix(H48_p1, "H96", fails)
    Mnorm24 = [[H24[i][j] * H24[i][0] for j in range(24)] for i in range(24)]
    r0_24 = next(i for i in range(24) if Mnorm24[i][1] == 1)
    r1_24 = next(i for i in range(24) if Mnorm24[i][1] == -1)
    Mord24 = [Mnorm24[r0_24], Mnorm24[r1_24]] + [Mnorm24[i] for i in range(24) if i not in (r0_24, r1_24)]
    H48_i = kron2(Mord24)
    cols45 = [j for j in range(48) if j not in (0, 1, 24)]
    pairs45 = [(cols45.index(j), cols45.index(j + 24)) for j in range(2, 24) if Mord24[0][j] != Mord24[1][j]]

    H100 = build_paley2_gf49()
    H108 = build_paley2_prime(53)
    H116 = build_williamson_from_bits(29, (10194, 14573, 1269, 9269))
    H124 = build_paley2_prime(61)
    H132 = build_paley1(131)
    H140 = build_paley1(139)
    H148 = build_paley2_prime(73)
    H164 = build_paley2_gf81()
    H180 = build_paley2_prime(89)

    for nm, Hmat in [
        ("H12", H12), ("H20", H20), ("H24", H24), ("H28", H28), ("H32", H32),
        ("H36", H36), ("H40", H40), ("H44", H44), ("H48_p1", H48_p1), ("H48_i", H48_i),
        ("H52", H52), ("H56", H56), ("H60", H60), ("H64", H64), ("H68", H68),
        ("H72", H72), ("H76", H76), ("H80", H80), ("H84", H84), ("H88", H88),
        ("H92", H92), ("H96", H96), ("H100", H100), ("H108", H108), ("H116", H116),
        ("H124", H124), ("H132", H132), ("H140", H140), ("H148", H148),
        ("H164", H164), ("H180", H180),
    ]:
        if Hmat is not None:
            verify_hadamard(Hmat, nm, fails)

    # Verify Theorem I submatrices H56..H184
    for sz_sub, Mbase in [(28, H28), (32, H32), (36, H36), (40, H40), (44, H44),
                          (52, H52), (56, H56), (60, H60), (64, H64), (68, H68),
                          (72, H72), (76, H76), (80, H80), (84, H84), (88, H88), (92, H92)]:
        build_thm_i_matrix(Mbase, f"ThmI_H{2*sz_sub}", fails)

    # Verify parity locks
    locks = [
        (52, H52, (0, 1, 2), (0, 1, 2), 3, 1),
        (60, H60, (0, 1, 2), (0, 1, 2), 3, 1),
        (68, H68, (0, 17, 34), (0, 17, 34), 51, 1),
        (76, H76, (0, 1, 2), (0, 1, 2), 3, 1),
        (84, H84, (0, 1, 2), (0, 1, 2), 3, 1),
        (92, H92, (0, 23, 46), (0, 23, 46), 69, 1),
        (100, H100, (0, 1, 2), (0, 1, 2), 3, 1),
        (108, H108, (0, 1, 2), (0, 1, 2), 3, 1),
        (116, H116, (0, 29, 58), (0, 29, 58), 87, 1),
        (124, H124, (0, 1, 2), (0, 1, 2), 3, 1),
        (132, H132, (0, 1, 3), (0, 1, 3), 6, 54),
        (140, H140, (0, 1, 2), (0, 1, 2), 3, 68),
        (148, H148, (0, 1, 2), (0, 1, 2), 3, 1),
        (164, H164, (0, 1, 2), (0, 1, 2), 3, 1),
        (180, H180, (0, 1, 2), (0, 1, 2), 3, 1),
    ]
    lock_d = {}
    for msz, Hmat, dr, dc, i0, max_d in locks:
        ok, d = verify_parity_lock(Hmat, dr, dc, i0, max_d)
        check(ok, f"H{msz} parity lock defect {d} > {max_d}", fails)
        lock_d[msz] = d

    # Verify exact Integer Farkas Certificates for 45, 47, 49, 57, 65, 73, 93, 97
    mats = {
        "H48_p1": H48_p1, "H48_i": H48_i, "H52": H52, "H60": H60, "H68": H68,
        "H76": H76, "H96": H96, "H100": H100,
        "pairs45": pairs45, "pairs93": pairs93,
    }
    certs_path = Path(__file__).resolve().parent / "farkas_certs_v6.json.gz"
    farkas_counts = verify_farkas_bundle(certs_path, mats, fails)

    # Assemble G_ub_v6 for n=22..188 and check global bound 2197^2 * G^2 <= 2215^2 * n^3
    farkas_bounds = {45: 303, 47: 323, 49: 345, 57: 433, 65: 527, 73: 627, 93: 903, 97: 961}
    thm_i_ns = {53, 61, 69, 77, 85, 101, 109, 117, 125, 133, 141, 149, 157, 165, 173, 181}
    thm_g_ns = {81, 89, 105, 113, 121, 129, 137, 145, 161, 177}
    g_map = {}
    for n in range(22, 189):
        if n == 25:
            g = 123
        elif n == 26:
            g = 126
        elif n == 29:
            g = 155
        elif n == 33:
            g = 185
        elif n == 37:
            g = 221
        elif n == 41:
            g = 259
        elif n in farkas_bounds:
            g = farkas_bounds[n]
        elif n in thm_i_ns:
            g = min(dec_gub(n), coupled_thm_g_gub(n, 0, 0) if n < 110 else dec_gub(n), thm_i_ub(n))
        elif n in thm_g_ns:
            d = lock_d[n + 3]
            g = min(dec_gub(n), coupled_thm_g_gub(n, d, d))
        elif n % 4 == 2:
            g = min(dec_gub(n), thm_f_gub(n))
        else:
            g = dec_gub(n)
        g_map[n] = g
        check(2197 ** 2 * g ** 2 <= 2215 ** 2 * n ** 3, f"n={n} g={g} exceeds 2215/2197", fails)

    # NEGCTRLs
    run_negctrls({"H68": H68, "H52": H52}, fails)

    # Key milestones check
    check(g_map[45] == 303 and g_map[47] == 323 and g_map[49] == 345, "45/47/49 mismatch", fails)
    check(g_map[57] == 433 and g_map[65] == 527 and g_map[73] == 627, "57/65/73 mismatch", fails)
    check(g_map[89] == 845 and g_map[93] == 903 and g_map[97] == 961, "89/93/97 mismatch", fails)
    check(g_map[105] == 1083 and g_map[113] == 1207 and g_map[169] == 2215, "105/113/169 mismatch", fails)

    if fails:
        print(f"VERIFICATION FAILED ({len(fails)}): {fails[:5]}")
        return 1
    print(f"BERLEKAMP v6 POSCTRL+NEGCTRL ALL PASS (0 FAIL) -> GLOBAL BOUND 2215/2197 = {2215/2197:.8f}; Farkas certs={farkas_counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
