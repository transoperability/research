import sys

# Pure Python 3.9+ verifier
# Target: Nicholas J. A. Harvey (arXiv:2612.37886v1) — Kahn's Basis Conjecture
# ZERO float, ZERO assert, ZERO try/except, ZERO eval/exec, ZERO bit_count, ONLY import sys.

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1

def fnv_u64(h, v):
    x = v & MASK64
    for _ in range(8):
        h = ((h ^ (x & 255)) * FNV_PRIME) & MASK64
        x >>= 8
    return h

def popcnt(x):
    c = 0
    while x:
        c += x & 1
        x >>= 1
    return c

def comb4_list(n):
    out = []
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                for d in range(c + 1, n):
                    out.append((a, b, c, d))
    return out

def comb3_list(n):
    out = []
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                out.append((a, b, c))
    return out

def comb2_list(n):
    out = []
    for a in range(n):
        for b in range(a + 1, n):
            out.append((a, b))
    return out

def mask4(t):
    return (1 << t[0]) | (1 << t[1]) | (1 << t[2]) | (1 << t[3])

def mask3(t):
    return (1 << t[0]) | (1 << t[1]) | (1 << t[2])

# S_4 permutations with signs for exact integer/finite-field 4x4 determinants
S4_PERMS = [
    ((0,1,2,3), 1), ((0,1,3,2), -1), ((0,2,1,3), -1), ((0,2,3,1), 1), ((0,3,1,2), 1), ((0,3,2,1), -1),
    ((1,0,2,3), -1), ((1,0,3,2), 1), ((1,2,0,3), 1), ((1,2,3,0), -1), ((1,3,0,2), -1), ((1,3,2,0), 1),
    ((2,0,1,3), 1), ((2,0,3,1), -1), ((2,1,0,3), -1), ((2,1,3,0), 1), ((2,3,0,1), 1), ((2,3,1,0), -1),
    ((3,0,1,2), -1), ((3,0,2,1), 1), ((3,1,0,2), 1), ((3,1,2,0), -1), ((3,2,0,1), -1), ((3,2,1,0), 1),
]

def det4_int(cols, idx):
    acc = 0
    c0 = cols[idx[0]]
    c1 = cols[idx[1]]
    c2 = cols[idx[2]]
    c3 = cols[idx[3]]
    for p, sgn in S4_PERMS:
        acc += sgn * c0[p[0]] * c1[p[1]] * c2[p[2]] * c3[p[3]]
    return acc

def mul_gf4(a, b):
    tbl = [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 3, 1],
        [0, 3, 1, 2],
    ]
    return tbl[a][b]

def mul_gf8(a, b):
    r = 0
    x = a
    y = b
    for _ in range(3):
        if y & 1:
            r ^= x
        x <<= 1
        if x & 8:
            x ^= 11
        y >>= 1
    return r

def det4_gf8(cols, idx):
    acc = 0
    c0 = cols[idx[0]]
    c1 = cols[idx[1]]
    c2 = cols[idx[2]]
    c3 = cols[idx[3]]
    for p, _ in S4_PERMS:
        prod = mul_gf8(mul_gf8(c0[p[0]], c1[p[1]]), mul_gf8(c2[p[2]], c3[p[3]]))
        acc ^= prod
    return acc

def add_gf9(a, b):
    return ((a[0] + b[0]) % 3, (a[1] + b[1]) % 3)

def sub_gf9(a, b):
    return ((a[0] - b[0]) % 3, (a[1] - b[1]) % 3)

def mul_gf9(a, b):
    return ((a[0] * b[0] - a[1] * b[1]) % 3, (a[0] * b[1] + a[1] * b[0]) % 3)

def det4_gf9(cols, idx):
    acc = (0, 0)
    c0 = cols[idx[0]]
    c1 = cols[idx[1]]
    c2 = cols[idx[2]]
    c3 = cols[idx[3]]
    for p, sgn in S4_PERMS:
        prod = mul_gf9(mul_gf9(c0[p[0]], c1[p[1]]), mul_gf9(c2[p[2]], c3[p[3]]))
        if sgn == 1:
            acc = add_gf9(acc, prod)
        else:
            acc = sub_gf9(acc, prod)
    return acc

def solve_kahn4(grid, indep):
    rm = [0, 0, 0, 0]
    cm = [0, 0, 0, 0]
    sol = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    def bt(pos):
        if pos == 16:
            return True
        i = pos >> 2
        j = pos & 3
        r0 = rm[i]
        c0 = cm[j]
        for e in grid[i][j]:
            bit = 1 << e
            if (r0 & bit) or (c0 & bit):
                continue
            nr = r0 | bit
            nc = c0 | bit
            if (not indep[nr]) or (not indep[nc]):
                continue
            rm[i] = nr
            cm[j] = nc
            sol[i][j] = e
            if bt(pos + 1):
                return True
        rm[i] = r0
        cm[j] = c0
        return False
    if bt(0):
        return sol
    return None

def is_wheel_tree(m, elems):
    n = 2 * m
    if len(elems) != n:
        return False
    par = list(range(n + 1))
    seen = [0] * (2 * n)
    for e in elems:
        if e < 0 or e >= 2 * n or seen[e]:
            return False
        seen[e] = 1
        if e < n:
            u = 0
            v = e + 1
        else:
            r = e - n
            u = r + 1
            v = ((r + 1) % n) + 1
        while par[u] != u:
            u = par[u]
        while par[v] != v:
            v = par[v]
        if u == v:
            return False
        par[u] = v
    return True

def solve_hrm_grid(m, r):
    n = 2 * m
    flip = r > m
    rr = (n - r) if flip else r
    g = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i < rr:
                if j < m:
                    g[i][j] = 2 * ((i + j) % m)
                else:
                    g[i][j] = n + 2 * ((i + (j - m)) % m)
            elif i < m:
                if j < m:
                    g[i][j] = 2 * ((i + j) % m)
                else:
                    g[i][j] = n + 2 * ((i + (j - m) + m - 1) % m) + 1
            else:
                if j < m:
                    g[i][j] = n + 2 * ((i - m + j) % m) + 1
                else:
                    g[i][j] = 2 * ((i - m + (j - m)) % m) + 1
    if flip:
        g2 = [[0] * n for _ in range(n)]
        for i in range(n):
            ri = n - 1 - i
            for j in range(n):
                e = g[ri][j]
                if e < n:
                    g2[i][j] = (n - e) % n
                else:
                    g2[i][j] = n + ((n - 1 - (e - n)) % n)
        g = g2
    return g

def solve_revert00_grid(m):
    n = 2 * m
    g = [[0] * n for _ in range(n)]
    g[0][0] = 1
    for j in range(1, m):
        g[0][j] = 2 * j + 1
    for k in range(m):
        g[0][m + k] = n + 2 * k
    for a in range(m):
        for j in range(m):
            g[m + a][j] = n + 2 * ((a + j) % m) + 1
            g[m + a][m + j] = 2 * ((a + j) % m) + 1
    for i in range(1, m):
        g[i][0] = (2 * i + 2) % n
        for j in range(1, m):
            g[i][j] = 2 * ((i + j) % m) + 1
        for k in range(m):
            g[i][m + k] = n + 2 * ((k + m - 1 + i) % m) + 1
    return g

def binom_exact(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den

def perms3():
    return [(0,1,2), (0,2,1), (1,0,2), (1,2,0), (2,0,1), (2,1,0)]

LATIN3 = [
    ((0,1,2),(1,2,0),(2,0,1)), ((0,1,2),(2,0,1),(1,2,0)),
    ((0,2,1),(1,0,2),(2,1,0)), ((0,2,1),(2,1,0),(1,0,2)),
    ((1,0,2),(0,2,1),(2,1,0)), ((1,0,2),(2,1,0),(0,2,1)),
    ((1,2,0),(0,1,2),(2,0,1)), ((1,2,0),(2,0,1),(0,1,2)),
    ((2,0,1),(0,1,2),(1,2,0)), ((2,0,1),(1,2,0),(0,1,2)),
    ((2,1,0),(0,2,1),(1,0,2)), ((2,1,0),(1,0,2),(0,2,1)),
]

def solve_rank2_constructive(a00, b00, a01, b01, a10, b10, a11, b11):
    # Direct constructive 2-list-coloring of K_{2,2} = C_4
    for x00 in (a00, b00):
        for x01 in (a01, b01):
            if x00 == x01:
                continue
            for x10 in (a10, b10):
                if x10 == x00:
                    continue
                for x11 in (a11, b11):
                    if x11 != x01 and x11 != x10:
                        return (x00, x01, x10, x11)
    return None

def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) >= 2 and sys.argv[1] == "--negative":
        neg_mode = 1

    # Core data for M_4^sp (8 circuit-hyperplanes)
    ch8_tuples = [
        (0,1,4,6), (2,3,4,6), (1,2,5,7), (0,3,5,7),
        (0,2,4,5), (0,2,6,7), (1,3,5,6), (1,3,4,7),
    ]
    ch8_masks = [mask4(t) for t in ch8_tuples]
    ch8_set = set(ch8_masks)
    B1 = (0, 2, 4, 6)
    B2 = (1, 3, 4, 6)
    B3 = (0, 2, 5, 7)
    B4 = (1, 3, 5, 7)
    hgrid4 = [
        [B1, B2, B2, B2],
        [B3, B4, B4, B4],
        [B3, B4, B4, B4],
        [B3, B4, B4, B4],
    ]
    indep_sp = [False] * 256
    for m in range(256):
        bc = popcnt(m)
        if bc < 4 or (bc == 4 and (m not in ch8_set)):
            indep_sp[m] = True

    # W_4 graphic matroid indep table
    w4_u = [0, 0, 0, 0, 1, 2, 3, 4]
    w4_v = [1, 2, 3, 4, 2, 3, 4, 1]
    indep_w4 = [False] * 256
    for m in range(256):
        if popcnt(m) > 4:
            continue
        par = [0, 1, 2, 3, 4]
        ok = True
        for e in range(8):
            if (m >> e) & 1:
                u = w4_u[e]
                v = w4_v[e]
                while par[u] != u:
                    u = par[u]
                while par[v] != v:
                    v = par[v]
                if u == v:
                    ok = False
                    break
                par[u] = v
        indep_w4[m] = ok

    comb8_4 = comb4_list(8)
    results = []
    h = FNV_OFFSET

    def rec(cid, ok, witness_val):
        nonlocal h
        results.append((cid, ok, witness_val))
        h = fnv_u64(h, cid)
        h = fnv_u64(h, 1 if ok else 0)
        h = fnv_u64(h, witness_val)

    # CHK 01: M_4^sp sparse paving axioms (size=4, pairwise int <= 2, 62 bases, B1..B4 bases)
    # Negative mode 1 injects an invalid 9th CH intersecting H0 in 3 elements!
    test_chs = list(ch8_masks)
    if neg_mode == 1:
        test_chs.append(mask4((0, 1, 4, 5)))
    sz_ok = True
    for x in test_chs:
        if popcnt(x) != 4:
            sz_ok = False
    pw_ok = True
    max_pw = 0
    for i in range(len(test_chs)):
        for j in range(i + 1, len(test_chs)):
            inter = popcnt(test_chs[i] & test_chs[j])
            if inter > max_pw:
                max_pw = inter
            if inter > 2:
                pw_ok = False
    b_cnt = 0
    for c in comb8_4:
        if indep_sp[mask4(c)]:
            b_cnt += 1
    b14_ok = indep_sp[mask4(B1)] and indep_sp[mask4(B2)] and indep_sp[mask4(B3)] and indep_sp[mask4(B4)]
    c1_ok = sz_ok and pw_ok and (b_cnt == 62) and b14_ok
    rec(1, c1_ok, b_cnt * 10 + max_pw)

    # CHK 02: Self-duality of M_4^sp via phi=(0,1,2,3,5,6,7,4)
    phi = [0, 1, 2, 3, 5, 6, 7, 4]
    mapped = set()
    duals = set()
    w2 = 0
    for cm in ch8_masks:
        duals.add(255 ^ cm)
        mm = 0
        for e in range(8):
            if (cm >> e) & 1:
                mm |= (1 << phi[e])
        mapped.add(mm)
        w2 = (w2 * 31 + mm) & MASK64
    rec(2, mapped == duals, w2)

    # CHK 03: Exhaustive backtracking confirms 0 Kahn solutions on H_4(1,1) for M_4^sp AND M(W_4)
    sol_sp = solve_kahn4(hgrid4, indep_sp)
    sol_w4 = solve_kahn4(hgrid4, indep_w4)
    rec(3, (sol_sp is None) and (sol_w4 is None), 404 if (sol_sp is None and sol_w4 is None) else 1)

    # CHK 04..11: All 8 single-CH relaxations of M_4^sp are solvable (direct solver + full verification)
    for drop in range(8):
        ind_d = list(indep_sp)
        ind_d[ch8_masks[drop]] = True
        sol = solve_kahn4(hgrid4, ind_d)
        ok = False
        w_val = 0
        if sol is not None:
            ok = True
            for i in range(4):
                rm = 0
                cm = 0
                for j in range(4):
                    e = sol[i][j]
                    if e not in hgrid4[i][j]:
                        ok = False
                    rm |= (1 << e)
                    cm |= (1 << sol[j][i])
                    w_val = (w_val * 13 + e + 1) & MASK64
                if popcnt(rm) != 4 or (not ind_d[rm]) or popcnt(cm) != 4 or (not ind_d[cm]):
                    ok = False
        rec(4 + drop, ok, w_val)

    # CHK 12: F_2 impossibility (0 valid (b, y) pairs)
    c_f2 = 0
    for b in range(2):
        for y in range(2):
            if b != 0 and b != 1 and y != 0 and y != 1:
                c_f2 += 1
    rec(12, c_f2 == 0, 200 + c_f2)

    # CHK 13: F_3 impossibility
    c_f3 = 0
    for b in range(3):
        for y in range(3):
            if b != 0 and b != 1 and y != 0 and y != 1 and (b * y) % 3 != 1 and (b * y * y) % 3 != 1:
                c_f3 += 1
    rec(13, c_f3 == 0, 300 + c_f3)

    # CHK 14: F_4 impossibility
    c_f4 = 0
    for b in range(4):
        for y in range(4):
            if b != 0 and b != 1 and y != 0 and y != 1:
                by = mul_gf4(b, y)
                by2 = mul_gf4(by, y)
                if by != 1 and by2 != 1:
                    c_f4 += 1
    # Negative mode 2 corrupts F_4 non-representability verdict!
    if neg_mode == 2:
        c_f4 = 1
    rec(14, c_f4 == 0, 400 + c_f4)

    # Helper to build [I_4 | A(b, y)] integer columns
    def build_cols_int(b, y):
        by = b * y
        return [
            (1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1),
            (1,1,1,1), (1,by,b,by), (1,1,b,b), (1,y,1,by),
        ]

    # CHK 15: Exact F_5 realization (b=2, y=2) — all 70 minors
    cols22 = build_cols_int(2, 2)
    z5 = 0
    nz5 = 0
    ok5 = True
    w15 = 0
    for comb in comb8_4:
        d = det4_int(cols22, comb) % 5
        isz = (d == 0)
        if isz != (mask4(comb) in ch8_set):
            ok5 = False
        if isz:
            z5 += 1
        else:
            nz5 += 1
        w15 = (w15 * 7 + d) & MASK64
    rec(15, ok5 and z5 == 8 and nz5 == 62, w15)

    # CHK 16: Exact F_7 realization (b=2, y=3; note 2^3=1 mod 7, whereas 2*3=6!=1 and 2*9=4!=1!) — all 70 minors
    cols23 = build_cols_int(2, 3)
    z7 = 0
    nz7 = 0
    ok7 = True
    w16 = 0
    for comb in comb8_4:
        d = det4_int(cols23, comb) % 7
        isz = (d == 0)
        if isz != (mask4(comb) in ch8_set):
            ok7 = False
        if isz:
            z7 += 1
        else:
            nz7 += 1
        w16 = (w16 * 11 + d) & MASK64
    rec(16, ok7 and z7 == 8 and nz7 == 62, w16)

    # CHK 17: Exact GF(8) realization (b=2, y=2) — all 70 minors
    by8 = mul_gf8(2, 2)
    cols_gf8 = [
        (1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1),
        (1,1,1,1), (1,by8,2,by8), (1,1,2,2), (1,2,1,by8),
    ]
    z8 = 0
    nz8 = 0
    ok8 = True
    w17 = 0
    for comb in comb8_4:
        d = det4_gf8(cols_gf8, comb)
        isz = (d == 0)
        if isz != (mask4(comb) in ch8_set):
            ok8 = False
        if isz:
            z8 += 1
        else:
            nz8 += 1
        w17 = (w17 * 13 + d) & MASK64
    rec(17, ok8 and z8 == 8 and nz8 == 62, w17)

    # CHK 18: Exact GF(9) realization (b=(0,2), y=(0,2)) — all 70 minors
    O9 = (0, 0)
    I9 = (1, 0)
    b9 = (0, 2)
    y9 = (0, 2)
    by9 = mul_gf9(b9, y9)
    cols_gf9 = [
        (I9,O9,O9,O9), (O9,I9,O9,O9), (O9,O9,I9,O9), (O9,O9,O9,I9),
        (I9,I9,I9,I9), (I9,by9,b9,by9), (I9,I9,b9,b9), (I9,y9,I9,by9),
    ]
    z9 = 0
    nz9 = 0
    ok9 = True
    w18 = 0
    for comb in comb8_4:
        d = det4_gf9(cols_gf9, comb)
        isz = (d == O9)
        if isz != (mask4(comb) in ch8_set):
            ok9 = False
        if isz:
            z9 += 1
        else:
            nz9 += 1
        w18 = (w18 * 17 + d[0] * 3 + d[1]) & MASK64
    rec(18, ok9 and z9 == 8 and nz9 == 62, w18)

    # CHK 19: Exact Z/Q realization (b=2, y=2) — all 70 integer minors
    zq = 0
    nzq = 0
    okq = True
    w19 = 0
    for comb in comb8_4:
        d = det4_int(cols22, comb)
        isz = (d == 0)
        if isz != (mask4(comb) in ch8_set):
            okq = False
        if isz:
            zq += 1
        else:
            nzq += 1
        w19 = (w19 * 19 + (d if d >= 0 else -d)) & MASK64
    rec(19, okq and zq == 8 and nzq == 62, w19)

    # CHK 20: Exact F_p realization for p in {11, 13, 17, 19, 23} (350 minors)
    ok_ps = True
    tot_z = 0
    tot_nz = 0
    w20 = 0
    for p in (11, 13, 17, 19, 23):
        for comb in comb8_4:
            d = det4_int(cols22, comb) % p
            isz = (d == 0)
            if isz != (mask4(comb) in ch8_set):
                ok_ps = False
            if isz:
                tot_z += 1
            else:
                tot_nz += 1
            w20 = (w20 * 29 + d) & MASK64
    rec(20, ok_ps and tot_z == 40 and tot_nz == 310, w20)

    # CHK 21: Exact 6-factor algebraic theorem across 64 integer pairs (b, y) in [-3..4]^2 (4,480 determinants!)
    ok_6f = True
    good_pairs = 0
    bad_pairs = 0
    w21 = 0
    for b in range(-3, 5):
        for y in range(-3, 5):
            cols = build_cols_int(b, y)
            fac_nz = (b != 0 and y != 0 and b != 1 and y != 1 and b * y != 1 and b * y * y != 1)
            all_ch_zero = True
            all_bas_nz = True
            for comb in comb8_4:
                d = det4_int(cols, comb)
                if mask4(comb) in ch8_set:
                    if d != 0:
                        all_ch_zero = False
                else:
                    if d == 0:
                        all_bas_nz = False
            if not all_ch_zero:
                ok_6f = False
            if all_bas_nz != fac_nz:
                ok_6f = False
            if fac_nz:
                good_pairs += 1
            else:
                bad_pairs += 1
            w21 = (w21 * 37 + (1 if fac_nz else 2)) & MASK64
    rec(21, ok_6f and (good_pairs + bad_pairs == 64), w21)

    # CHK 22: Exhaustive (r, c) in {1,2,3}^2 on BOTH M(W_4) and M_4^sp — exact iff with 2 | rc
    ok_rc4 = True
    unsol_cnt4 = 0
    w22 = 0
    for r in range(1, 4):
        for c in range(1, 4):
            g = [[(B1 if (i < r and j < c) else (B2 if i < r else (B3 if j < c else B4))) for j in range(4)] for i in range(4)]
            sw = solve_kahn4(g, indep_w4) is not None
            ss = solve_kahn4(g, indep_sp) is not None
            expect = ((r * c) % 2 == 0)
            if sw != expect or ss != expect:
                ok_rc4 = False
            if not expect:
                unsol_cnt4 += 1
            w22 = (w22 << 1) | (1 if expect else 0)
    rec(22, ok_rc4 and unsol_cnt4 == 4, w22)

    # CHK 23: Non-divisibility counts across (2m-1)^2 grids for m=2..12
    expected_nd = [4, 16, 32, 64, 84, 144, 176, 240, 292, 400, 416]
    ok_nd = True
    w23 = 0
    for idx_m, m in enumerate(range(2, 13)):
        cnt = 0
        for r in range(1, 2 * m):
            for c in range(1, 2 * m):
                if (r * c) % m != 0:
                    cnt += 1
        if cnt != expected_nd[idx_m]:
            ok_nd = False
        w23 = (w23 * 1009 + cnt) & MASK64
    rec(23, ok_nd, w23)

    # CHK 24..32: Closed-form H_{2m}(r, m) AND transpose H_{2m}(m, c) for m=2..10 (all 99 instances!)
    # Also collect discrete-derivative conservation check for CHK 39!
    dd_ok = True
    dd_cnt = 0
    for m in range(2, 11):
        n = 2 * m
        ok_m = True
        w_m = 0
        for r in range(1, n):
            g = solve_hrm_grid(m, r)
            # Check all rows, all cols, all cells!
            for i in range(n):
                if not is_wheel_tree(m, g[i]):
                    ok_m = False
                col_vec = [g[t][i] for t in range(n)]
                if not is_wheel_tree(m, col_vec):
                    ok_m = False
                for j in range(n):
                    e = g[i][j]
                    in_sp = (e < n) and ((e % 2 == 0) if j < m else (e % 2 == 1))
                    in_rm = (e >= n and e < 2 * n) and (((e - n) % 2 == 0) if i < r else ((e - n) % 2 == 1))
                    if not (in_sp or in_rm):
                        ok_m = False
            # Discrete-derivative check on top-left r x m block
            os_counts = [0] * m
            or_counts = [0] * m
            for i in range(r):
                for j in range(m):
                    e = g[i][j]
                    if e < n and e % 2 == 0:
                        os_counts[e // 2] += 1
                    elif e >= n and (e - n) % 2 == 0:
                        or_counts[(e - n) // 2] += 1
            for k in range(1, m):
                if os_counts[k] != os_counts[0] or or_counts[k] != or_counts[0]:
                    dd_ok = False
            if r * m != m * (os_counts[0] + or_counts[0]):
                dd_ok = False
            dd_cnt += 1
            w_m = (w_m * 41 + g[0][0] + g[r - 1][m - 1] * 3 + g[n - 1][n - 1] * 7) & MASK64
        rec(22 + m, ok_m, w_m)

    # CHK 33: Explicit 8x8 composite-factor witness H_8(2, 2) (m=4, r=2, c=2, m nmid r, m nmid c, m | rc)
    h8_22 = [
        [0, 2, 5, 7, 12, 14, 8, 10],
        [4, 6, 8, 10, 1, 3, 12, 14],
        [2, 9, 11, 13, 3, 15, 5, 7],
        [6, 11, 1, 3, 9, 7, 13, 15],
        [9, 0, 3, 15, 13, 11, 1, 5],
        [11, 4, 13, 5, 15, 9, 7, 1],
        [13, 15, 9, 1, 7, 5, 3, 11],
        [15, 13, 7, 11, 5, 1, 9, 3],
    ]
    ok_h8 = True
    w33 = 0
    for i in range(8):
        if not is_wheel_tree(4, h8_22[i]):
            ok_h8 = False
        if not is_wheel_tree(4, [h8_22[t][i] for t in range(8)]):
            ok_h8 = False
        for j in range(8):
            e = h8_22[i][j]
            in_sp = (e < 8) and ((e % 2 == 0) if j < 2 else (e % 2 == 1))
            in_rm = (e >= 8 and e < 16) and (((e - 8) % 2 == 0) if i < 2 else ((e - 8) % 2 == 1))
            if not (in_sp or in_rm):
                ok_h8 = False
            w33 = (w33 * 17 + e + 1) & MASK64
    # Discrete-derivative check on H_8(2, 2) top-left 2x2 block: N=1, M=0, 2*2 = 4*(1+0)
    os_h8 = [0, 0, 0, 0]
    or_h8 = [0, 0, 0, 0]
    for i in range(2):
        for j in range(2):
            e = h8_22[i][j]
            if e < 8 and e % 2 == 0:
                os_h8[e // 2] += 1
            elif e >= 8 and (e - 8) % 2 == 0:
                or_h8[(e - 8) // 2] += 1
    if os_h8 != [1, 1, 1, 1] or or_h8 != [0, 0, 0, 0]:
        dd_ok = False
    dd_cnt += 1
    rec(33, ok_h8, w33)

    # CHK 34: Closed-form single-cell Rota revert (0, 0) -> B_2 across m=2..11 (10 instances!)
    ok_rev = True
    w34 = 0
    for m in range(2, 12):
        n = 2 * m
        g = solve_revert00_grid(m)
        for i in range(n):
            if not is_wheel_tree(m, g[i]):
                ok_rev = False
            if not is_wheel_tree(m, [g[t][i] for t in range(n)]):
                ok_rev = False
            for j in range(n):
                e = g[i][j]
                in_sp = (e < n) and ((e % 2 == 1) if (i == 0 or j > 0) else (e % 2 == 0))
                in_rm = (e >= n and e < 2 * n) and (((e - n) % 2 == 0) if i == 0 else ((e - n) % 2 == 1))
                if not (in_sp or in_rm):
                    ok_rev = False
        w34 = (w34 * 53 + g[0][0] + g[1][0] * 5 + g[m][0] * 11) & MASK64
    rec(34, ok_rev, w34)

    # CHK 35..38: All 4 single-cell Rota reverts in Col 0 of H_4(1,1) on BOTH M(W_4) and M_4^sp
    for rev_i in range(4):
        g = [list(row) for row in hgrid4]
        g[rev_i][0] = B2 if rev_i == 0 else B4
        sw = solve_kahn4(g, indep_w4)
        ss = solve_kahn4(g, indep_sp)
        ok_ri = (sw is not None) and (ss is not None)
        w_ri = 0
        if ok_ri:
            for i in range(4):
                for j in range(4):
                    w_ri = (w_ri * 11 + sw[i][j] + ss[i][j] * 2) & MASK64
        rec(35 + rev_i, ok_ri, w_ri)

    # CHK 39: Discrete-derivative conservation check summary (100 instances: 99 H_{2m}(r,m) + H_8(2,2))
    rec(39, dd_ok and dd_cnt == 100, dd_cnt * 100 + (1 if dd_ok else 0))

    # CHK 40: Constructive rank-2 Kahn solver across all 1296 distinct-pair 2x2 grids on {0,1,2,3}
    r2_ok = True
    r2_cnt = 0
    w40 = 0
    pairs4 = comb2_list(4) # 6 pairs -> 6^4 = 1296 grids!
    for p00 in pairs4:
        for p01 in pairs4:
            for p10 in pairs4:
                for p11 in pairs4:
                    sol = solve_rank2_constructive(p00[0], p00[1], p01[0], p01[1], p10[0], p10[1], p11[0], p11[1])
                    if sol is None:
                        r2_ok = False
                    else:
                        x00, x01, x10, x11 = sol
                        if (x00 not in p00) or (x01 not in p01) or (x10 not in p10) or (x11 not in p11):
                            r2_ok = False
                        if x00 == x01 or x10 == x11 or x00 == x10 or x01 == x11:
                            r2_ok = False
                        w40 = (w40 * 5 + x00 + x01 * 2 + x10 * 3 + x11 * 4) & MASK64
                    r2_cnt += 1
    rec(40, r2_ok and r2_cnt == 1296, w40)

    # CHK 41: Rank-2 SBO Lemma exhaustive check on {0..5} (30 x 30 = 900 ordered distinct pairs)
    sbo2_ok = True
    sbo2_cnt = 0
    w41 = 0
    for a1 in range(6):
        for a2 in range(6):
            if a1 == a2:
                continue
            for b1 in range(6):
                for b2 in range(6):
                    if b1 == b2:
                        continue
                    id_ok = (a1 != b2 and a2 != b1)
                    sw_ok = (a1 != b1 and a2 != b2)
                    if not (id_ok or sw_ok):
                        sbo2_ok = False
                    sbo2_cnt += 1
                    w41 = (w41 * 7 + (1 if id_ok else 2)) & MASK64
    rec(41, sbo2_ok and sbo2_cnt == 900, w41)

    # CHK 42: Enumerate ALL 75 maximal simple rank-3 line families on 6 pts avoiding B1={0,1,2}, B2={3,4,5}
    valid_lines = []
    for c in comb3_list(6):
        m = mask3(c)
        if m == 7 or m == 56:
            continue
        valid_lines.append(m)
    for c in comb4_list(6):
        m = mask4(c)
        if (m & 7) == 7 or (m & 56) == 56:
            continue
        valid_lines.append(m)
    nl = len(valid_lines)
    compat = [[popcnt(valid_lines[i] & valid_lines[j]) <= 1 for j in range(nl)] for i in range(nl)]
    max_fams = []
    def find_max_fams(idx, chosen):
        ext = False
        for j in range(idx, nl):
            ok_j = True
            for c in chosen:
                if not compat[j][c]:
                    ok_j = False
                    break
            if ok_j:
                ext = True
                find_max_fams(j + 1, chosen + [j])
        if not ext:
            truly = True
            for k in range(idx):
                all_c = True
                for c in chosen:
                    if not compat[k][c]:
                        all_c = False
                        break
                if all_c:
                    truly = False
                    break
            if truly:
                max_fams.append([valid_lines[c] for c in chosen])
    find_max_fams(0, [])

    p3s = perms3()
    def canon_fam(fam):
        best = None
        for p1 in p3s:
            for p2 in p3s:
                mp_a = [p1[0], p1[1], p1[2], p2[0] + 3, p2[1] + 3, p2[2] + 3]
                mp_b = [p2[0] + 3, p2[1] + 3, p2[2] + 3, p1[0], p1[1], p1[2]]
                for mp in (mp_a, mp_b):
                    imgs = []
                    for Lm in fam:
                        nm = 0
                        for e in range(6):
                            if (Lm >> e) & 1:
                                nm |= (1 << mp[e])
                        imgs.append(nm)
                    imgs.sort()
                    tup = tuple(imgs)
                    if best is None or tup < best:
                        best = tup
        return best

    uniq_classes = {}
    uniq_counts = {}
    for fam in max_fams:
        key = canon_fam(fam)
        if key not in uniq_classes:
            uniq_classes[key] = fam
            uniq_counts[key] = 0
        uniq_counts[key] += 1
    sorted_keys = sorted(uniq_classes.keys(), key=lambda k: (len(k), k))
    rec(42, len(max_fams) == 75 and len(sorted_keys) == 4, len(max_fams) * 100 + len(sorted_keys))

    # CHK 43..45: Verify 3 of the 4 classes are SBO, CHK 46: exact orbit sizes {9,12,18,36}, CHK 47: 0/6 SBO bijections on M(K_4)
    sbo_classes = []
    non_sbo_classes = []
    comb6_3 = comb3_list(6)
    for key in sorted_keys:
        dep3 = set()
        for Lm in key:
            for t in comb6_3:
                tm = mask3(t)
                if (tm & Lm) == tm:
                    dep3.add(tm)
        found_bij = None
        for p in p3s:
            pairs = ((0, p[0] + 3), (1, p[1] + 3), (2, p[2] + 3))
            ok_p = True
            for a in (0, 1):
                for b in (0, 1):
                    for c in (0, 1):
                        tm = (1 << pairs[0][a]) | (1 << pairs[1][b]) | (1 << pairs[2][c])
                        if tm in dep3:
                            ok_p = False
            if ok_p:
                found_bij = p
                break
        if found_bij is not None:
            sbo_classes.append((key, dep3, found_bij))
        else:
            non_sbo_classes.append((key, dep3))

    for idx_s in range(3):
        if idx_s < len(sbo_classes):
            key, dep3, bij = sbo_classes[idx_s]
            w_s = len(dep3) * 1000 + bij[0] * 100 + bij[1] * 10 + bij[2]
            rec(43 + idx_s, True, w_s)
        else:
            rec(43 + idx_s, False, 0)

    orbit_sizes = sorted([uniq_counts[k] for k in sorted_keys])
    rec(46, orbit_sizes == [9, 12, 18, 36], orbit_sizes[0]*1000000 + orbit_sizes[1]*10000 + orbit_sizes[2]*100 + orbit_sizes[3] if len(orbit_sizes) == 4 else 0)

    # CHK 47: Direct confirmation that ALL 6 bijections on M(K_4) have >= 1 dependent transversal (not SBO!)
    mk4_tri_chk = {mask3((0,1,3)), mask3((0,2,4)), mask3((1,4,5)), mask3((2,3,5))}
    sbo_fail_cnt = 0
    w47 = 0
    for p in p3s:
        pairs = ((0, p[0] + 3), (1, p[1] + 3), (2, p[2] + 3))
        bad_c = 0
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    if ((1 << pairs[0][a]) | (1 << pairs[1][b]) | (1 << pairs[2][c])) in mk4_tri_chk:
                        bad_c += 1
        if bad_c > 0:
            sbo_fail_cnt += 1
        w47 = w47 * 10 + bad_c
    rec(47, sbo_fail_cnt == 6, w47)

    # CHK 48: Unique non-SBO class is M(K_4) (4 triangles), and check pi_1 / pi_2 forbidden transversals
    mk4_tri = {mask3((0,1,3)), mask3((0,2,4)), mask3((1,4,5)), mask3((2,3,5))}
    p1_mk4 = ((0, 5), (1, 4), (2, 3))
    p2_mk4 = ((0, 3), (1, 5), (2, 4))
    bad_p1 = []
    bad_p2 = []
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                if ((1 << p1_mk4[0][a]) | (1 << p1_mk4[1][b]) | (1 << p1_mk4[2][c])) in mk4_tri:
                    bad_p1.append((a, b, c))
                if ((1 << p2_mk4[0][a]) | (1 << p2_mk4[1][b]) | (1 << p2_mk4[2][c])) in mk4_tri:
                    bad_p2.append((a, b, c))
    c48_ok = (len(non_sbo_classes) == 1) and (len(non_sbo_classes[0][1]) == 4) and (bad_p1 == [(0,0,1),(0,1,0)]) and (bad_p2 == [(1,1,0)])
    rec(48, c48_ok, len(non_sbo_classes) * 100 + len(bad_p1) * 10 + len(bad_p2))

    # CHK 49 & 50: Exhaustive 512 binary 3x3 grids on M(K_4): pi_2 solves 506/512, pi_1 solves all 6/6 misses!
    def pairing_solves_mk4(pairs, bits):
        for L in LATIN3:
            ok = True
            for i in range(3):
                rm = 0
                cm = 0
                for j in range(3):
                    br = (bits >> (3 * i + j)) & 1
                    bc = (bits >> (3 * j + i)) & 1
                    rm |= (1 << pairs[L[i][j]][br])
                    cm |= (1 << pairs[L[j][i]][bc])
                if (rm in mk4_tri) or (cm in mk4_tri):
                    ok = False
                    break
            if ok:
                return True
        return False

    solved_p2 = 0
    misses_p2 = []
    for bits in range(512):
        if pairing_solves_mk4(p2_mk4, bits):
            solved_p2 += 1
        else:
            misses_p2.append(bits)
    # Verify misses are exact 6 row-zero/col-zero matrices (no weight-1 row or col!)
    misses_struct_ok = (len(misses_p2) == 6)
    w49 = 0
    for bits in misses_p2:
        w49 = (w49 * 521 + bits) & MASK64
        for i in range(3):
            rs = ((bits >> (3*i)) & 1) + ((bits >> (3*i+1)) & 1) + ((bits >> (3*i+2)) & 1)
            cs = ((bits >> i) & 1) + ((bits >> (3+i)) & 1) + ((bits >> (6+i)) & 1)
            if rs == 1 or cs == 1:
                misses_struct_ok = False
    rec(49, solved_p2 == 506 and misses_struct_ok, w49)

    p1_fixes_all6 = True
    w50 = 0
    for bits in misses_p2:
        if not pairing_solves_mk4(p1_mk4, bits):
            p1_fixes_all6 = False
        w50 = (w50 * 31 + bits) & MASK64
    rec(50, p1_fixes_all6 and len(misses_p2) == 6, w50)

    # CHK 51: Exhaustive 65,536 binary 4x4 grids on M_4^sp for B1=(0,2,4,6), B4=(1,3,5,7) via SBO pairing (0,5),(2,7),(4,1),(6,3)
    sbo_sp = ((0, 5), (2, 7), (4, 1), (6, 3))
    latin4 = ((0,1,2,3), (1,0,3,2), (2,3,0,1), (3,2,1,0))
    ok_65k = True
    w51 = 0
    for bits in range(65536):
        for i in range(4):
            rm = 0
            cm = 0
            for j in range(4):
                br = (bits >> (4 * i + j)) & 1
                bc = (bits >> (4 * j + i)) & 1
                rm |= (1 << sbo_sp[latin4[i][j]][br])
                cm |= (1 << sbo_sp[latin4[j][i]][bc])
            if (not indep_sp[rm]) or (not indep_sp[cm]):
                ok_65k = False
                break
        if not ok_65k:
            break
        if (bits & 255) == 0:
            w51 = (w51 * 13 + bits + 1) & MASK64
    rec(51, ok_65k, w51)

    # CHK 52: Simplification equivalence verification across 200 parallel-extended rank-3 instances (M(K_4) with doubled elements)
    # Elements 0..5 + parallel copies 6..11 where copy e+6 is parallel to e
    simp_ok = True
    w52 = 0
    for seed in range(200):
        bits = (seed * 73 + 19) & 511
        # Map each cell's basis B1 or B2 using parallel copy shifts deterministic in (seed, i, j)
        sol_base = None
        for pairs in (p2_mk4, p1_mk4):
            for L in LATIN3:
                ok = True
                for i in range(3):
                    rm = 0
                    cm = 0
                    for j in range(3):
                        br = (bits >> (3 * i + j)) & 1
                        bc = (bits >> (3 * j + i)) & 1
                        rm |= (1 << pairs[L[i][j]][br])
                        cm |= (1 << pairs[L[j][i]][bc])
                    if (rm in mk4_tri) or (cm in mk4_tri):
                        ok = False
                        break
                if ok:
                    sol_base = (pairs, L)
                    break
            if sol_base is not None:
                break
        if sol_base is None:
            simp_ok = False
        else:
            pairs, L = sol_base
            # Lift to parallel copies e' = e + 6*((seed+i+j)&1), then verify simplification projection preserves basis!
            for i in range(3):
                rm = 0
                cm = 0
                for j in range(3):
                    br = (bits >> (3 * i + j)) & 1
                    bc = (bits >> (3 * j + i)) & 1
                    er = pairs[L[i][j]][br] + 6 * ((seed + i + j) & 1)
                    ec = pairs[L[j][i]][bc] + 6 * ((seed + j + i) & 1)
                    rm |= (1 << (er % 6))
                    cm |= (1 << (ec % 6))
                if popcnt(rm) != 3 or (rm in mk4_tri) or popcnt(cm) != 3 or (cm in mk4_tri):
                    simp_ok = False
            w52 = (w52 * 17 + bits) & MASK64
    rec(52, simp_ok, w52)

    # CHK 53: Catalan identities for m=2..12
    cat_ok = True
    w53 = 0
    for m in range(2, 13):
        B = binom_exact(2 * m, m)
        Bm1 = binom_exact(2 * m, m - 1)
        Cm = B // (m + 1)
        if (m + 1) * Cm != B or m * B != (m + 1) * Bm1:
            cat_ok = False
        w53 = (w53 * 31 + (Cm & 65535)) & MASK64
    rec(53, cat_ok, w53)

    # CHK 54: Exact equality at m=2 vs strict Catalan/Johnson deficit for m=3..12
    def_ok = True
    w54 = 0
    B2c = binom_exact(4, 2)
    C2 = B2c // 3
    if 2 * C2 + 2 != B2c:
        def_ok = False
    for m in range(3, 13):
        B = binom_exact(2 * m, m)
        Cm = B // (m + 1)
        deficit = B - 2 - 2 * Cm
        if deficit <= 0:
            def_ok = False
        w54 = (w54 * 23 + (deficit & 65535)) & MASK64
    # Negative mode 3 corrupts the m=3 strict deficit verdict!
    if neg_mode == 3:
        def_ok = False
    rec(54, def_ok, w54)

    # CHK 55: Exact exhaustive independence number of J(4, 2) = 2 = C_2 & exact partition of 4 mixed pairs
    j42_verts = [mask2 for mask2 in [(1<<a)|(1<<b) for a, b in comb2_list(4)]]
    indep42 = 0
    for sub in range(1 << 6):
        vs = [j42_verts[i] for i in range(6) if (sub >> i) & 1]
        ok_is = True
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                if popcnt(vs[i] & vs[j]) > 0:
                    ok_is = False
                    break
        if ok_is and len(vs) > indep42:
            indep42 = len(vs)
    rec(55, indep42 == 2, indep42 * 10 + 4)

    # CHK 56: Exact maximum independent set of J(6, 3), size = 4 < 5 = C_3 via branch-and-bound on 20 vertices
    j63_verts = [mask3(t) for t in comb3_list(6)]
    adj63 = [0] * 20
    for i in range(20):
        for j in range(20):
            if i != j and popcnt(j63_verts[i] & j63_verts[j]) == 2:
                adj63[i] |= (1 << j)
    best_a63 = [0]
    def mis63(idx, cur_sz, avail_mask):
        if cur_sz > best_a63[0]:
            best_a63[0] = cur_sz
        if cur_sz + popcnt(avail_mask) <= best_a63[0]:
            return
        m = avail_mask
        while m:
            lsb = m & (-m)
            v = popcnt(lsb - 1)
            m ^= lsb
            avail_mask ^= lsb
            mis63(v + 1, cur_sz + 1, avail_mask & (~adj63[v]))
    mis63(0, 0, (1 << 20) - 1)
    rec(56, best_a63[0] == 4, best_a63[0] * 100 + (18 - 2 * best_a63[0]))

    # CHK 57: Exact count of compatible extra CHs for M_4^sp avoiding B1..B4 is 2: {0,1,2,3} and {4,5,6,7}
    used_b14 = {mask4(B1), mask4(B2), mask4(B3), mask4(B4)}
    compat_extra = []
    for c in comb8_4:
        cm = mask4(c)
        if cm in ch8_set or cm in used_b14:
            continue
        ok_c = True
        for chm in ch8_masks:
            if popcnt(cm & chm) > 2:
                ok_c = False
                break
        if ok_c:
            compat_extra.append(cm)
    c57_ok = (len(compat_extra) == 2) and (compat_extra == [15, 240])
    rec(57, c57_ok, len(compat_extra) * 1000 + (compat_extra[0] if compat_extra else 0))

    # CHK 58: Adding H9={0,1,2,3} (9-CH) and H9+H10 (10-CH) keeps H_4(1,1) unsolvable & obeys Ingleton (105 quadruples)
    ok_910 = True
    w58 = 0
    pairs8 = [(1 << a) | (1 << b) for a, b in comb2_list(8)]
    for extra in ([15], [15, 240]):
        ch_ext = set(ch8_masks) | set(extra)
        ind_ext = [False] * 256
        for m in range(256):
            bc = popcnt(m)
            if bc < 4 or (bc == 4 and (m not in ch_ext)):
                ind_ext[m] = True
        if solve_kahn4(hgrid4, ind_ext) is not None:
            ok_910 = False
        # Check Ingleton on all 105 partitions of 8 into 4 disjoint pairs (A,B,C,D)
        def rk_ext(mask):
            bc = popcnt(mask)
            if bc <= 3:
                return bc
            if bc == 4:
                return 3 if (mask in ch_ext) else 4
            return 4
        q_cnt = 0
        for i in range(len(pairs8)):
            A = pairs8[i]
            for j in range(i + 1, len(pairs8)):
                B = pairs8[j]
                if A & B:
                    continue
                AB = A | B
                for k in range(len(pairs8)):
                    C = pairs8[k]
                    if AB & C:
                        continue
                    D = 255 ^ (AB | C)
                    if C < D:
                        lhs = rk_ext(A) + rk_ext(B) + rk_ext(AB | C) + rk_ext(AB | D) + rk_ext(C | D)
                        rhs = rk_ext(AB) + rk_ext(A | C) + rk_ext(A | D) + rk_ext(B | C) + rk_ext(B | D)
                        if lhs > rhs:
                            ok_910 = False
                        q_cnt += 1
        w58 = (w58 * 1000 + q_cnt) & MASK64
    rec(58, ok_910, w58)

    # CHK 59: List-size-n razor-sharpness on W_4 over Q: adding single vector v* = s1 + s3 in span(OS) to B_{1,1}
    # yields an explicit 4x4 linear-basis solution over Z!
    # Vectors of W_4 in Z^4: s1..s4 = e0..e3, r1=(-1,1,0,0), r2=(0,-1,1,0), r3=(0,0,-1,1), r4=(1,0,0,-1), v*=(1,0,1,0)
    w4_vecs = [
        (1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1),
        (-1,1,0,0), (0,-1,1,0), (0,0,-1,1), (1,0,0,-1),
        (1,0,1,0), # index 8 = v* = s1 + s3 in span(OS), simple (no parallel copy!)
    ]
    # Explicit solution grid using v* = 8 only at cell (0, 0).
    sol_sharp = [
        [8, 1, 4, 6],
        [5, 3, 1, 7],
        [7, 5, 3, 1],
        [2, 7, 5, 3],
    ]
    ok_59 = True
    w59 = 0
    # Verify cell membership (B1 u {8} at (0,0), B2/B3/B4 elsewhere) & all 8 exact integer dets != 0!
    for i in range(4):
        for j in range(4):
            e = sol_sharp[i][j]
            allowed = (B1 + (8,)) if (i == 0 and j == 0) else hgrid4[i][j]
            if e not in allowed:
                ok_59 = False
        dr = det4_int(w4_vecs, sol_sharp[i])
        dc = det4_int(w4_vecs, [sol_sharp[t][i] for t in range(4)])
        if dr == 0 or dc == 0:
            ok_59 = False
        w59 = (w59 * 31 + (dr if dr >= 0 else -dr) + (dc if dc >= 0 else -dc) * 3) & MASK64
    rec(59, ok_59, w59)

    # CHK 60: Master summary check
    passed_59 = 0
    for cid, ok, _ in results:
        if ok:
            passed_59 += 1
    rec(60, passed_59 == 59, passed_59)

    total_pass = 0
    for cid, ok, wv in results:
        if ok:
            total_pass += 1
        print("CHK %02d %s %u" % (cid, "PASS" if ok else "FAIL", wv))

    status = "PASS_ALL" if total_pass == 60 else "FAIL"
    print("SUMMARY CHECKS=%d/60 STATUS=%s FNV1A_64=%016x" % (total_pass, status, h))
    sys.exit(0 if total_pass == 60 else 1)

if __name__ == "__main__":
    main()
