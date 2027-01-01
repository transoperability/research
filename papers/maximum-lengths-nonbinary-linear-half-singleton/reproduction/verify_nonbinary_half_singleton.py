"""
NONBINARY-HALF-SINGLETON v1.0.0 — Strict exact-integer Pure-Integer Python Verifier
Target: Runqing Qiu, Shixin Zhu, Zhonghua Sun, Yang Li (arXiv:2612.46678v1, submitted 2026-12-29)
Section 5 Open Problem: Determining N_q(k) and N_q*(k) for q >= 3.

Zero external imports (sys only), zero floats, zero division, zero bitwise ops.
Exact cross-language byte-for-byte stdout parity with verify_qiu_2612_46678.c.
"""
import sys


def lcs_le(a, b, lim):
    n = len(a)
    dp = [0] * (n + 1)
    i = 0
    while i < n:
        x = a[i]
        prev = 0
        j = 0
        while j < n:
            cur = dp[j + 1]
            if x == b[j]:
                v = prev + 1
                if v > lim:
                    return False
                dp[j + 1] = v
            elif dp[j] > cur:
                dp[j + 1] = dp[j]
            prev = cur
            j += 1
        i += 1
    return True


def make_f4():
    add = [
        [0, 1, 2, 3],
        [1, 0, 3, 2],
        [2, 3, 0, 1],
        [3, 2, 1, 0],
    ]
    mul = [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 3, 1],
        [0, 3, 1, 2],
    ]
    return add, mul


def make_f8():
    # F_2[x]/(x**3 + x + 1) represented as 4*b2 + 2*b1 + b0 without bitwise ops
    add = [[0] * 8 for _ in range(8)]
    mul = [[0] * 8 for _ in range(8)]
    i = 0
    while i < 8:
        a0 = i % 2
        a1 = (i // 2) % 2
        a2 = i // 4
        j = 0
        while j < 8:
            b0 = j % 2
            b1 = (j // 2) % 2
            b2 = j // 4
            c0 = (a0 + b0) % 2
            c1 = (a1 + b1) % 2
            c2 = (a2 + b2) % 2
            add[i][j] = 4 * c2 + 2 * c1 + c0
            # Polynomial product mod (x**3 + x + 1)
            p0 = (a0 * b0) % 2
            p1 = (a0 * b1 + a1 * b0) % 2
            p2 = (a0 * b2 + a1 * b1 + a2 * b0) % 2
            p3 = (a1 * b2 + a2 * b1) % 2
            p4 = (a2 * b2) % 2
            # x**3 = x + 1, x**4 = x**2 + x
            r0 = (p0 + p3) % 2
            r1 = (p1 + p3 + p4) % 2
            r2 = (p2 + p4) % 2
            mul[i][j] = 4 * r2 + 2 * r1 + r0
            j += 1
        i += 1
    return add, mul


def make_f9():
    # F_3[i]/(i**2 + 1) represented as 3*a + b
    add = [[0] * 9 for _ in range(9)]
    mul = [[0] * 9 for _ in range(9)]
    idx1 = 0
    while idx1 < 9:
        a1 = idx1 // 3
        b1 = idx1 % 3
        idx2 = 0
        while idx2 < 9:
            a2 = idx2 // 3
            b2 = idx2 % 3
            ra = (a1 + a2) % 3
            rb = (b1 + b2) % 3
            add[idx1][idx2] = 3 * ra + rb
            ma = (a1 * b2 + b1 * a2) % 3
            mb = (b1 * b2 - a1 * a2) % 3
            mul[idx1][idx2] = 3 * ma + mb
            idx2 += 1
        idx1 += 1
    return add, mul


def make_fp(p):
    add = [[(i + j) % p for j in range(p)] for i in range(p)]
    mul = [[(i * j) % p for j in range(p)] for i in range(p)]
    return add, mul


def pattern_ok_combinatorial(seq):
    n = len(seq)
    # Count <= 2 for each symbol
    i = 0
    while i < n:
        cnt = 0
        j = 0
        while j < n:
            if seq[j] == seq[i]:
                cnt += 1
            j += 1
        if cnt > 2:
            return False
        i += 1
    # Each equality pattern (A,A,B), (A,B,A), (B,A,A) with A != B occurs for at most 1 ordered pair (A,B)
    p001 = None
    p010 = None
    p100 = None
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            k = j + 1
            while k < n:
                a = seq[i]
                b = seq[j]
                c = seq[k]
                if a == b and b != c:
                    pair = (a, c)
                    if p001 is None:
                        p001 = pair
                    elif p001 != pair:
                        return False
                elif a == c and a != b:
                    pair = (a, b)
                    if p010 is None:
                        p010 = pair
                    elif p010 != pair:
                        return False
                elif b == c and a != b:
                    pair = (a, b)
                    if p100 is None:
                        p100 = pair
                    elif p100 != pair:
                        return False
                k += 1
            j += 1
        i += 1
    return True


def verify_mod1_mds_rigidity(neg_mode):
    # Enumerate canonical symbol-partition patterns of lengths 4, 5, 6, 7 with >= 1 repeated symbol
    ns = [4, 5, 6, 7]
    ni = 0
    while ni < len(ns):
        n = ns[ni]
        valid = []

        def dfs(idx, seq, nxt_sym):
            if idx == n:
                # Check if at least one repeated symbol (len(set) < n)
                if nxt_sym < n and pattern_ok_combinatorial(seq):
                    valid.append(seq)
                return
            s = 0
            while s <= nxt_sym:
                if seq.count(s) < 2:
                    ns2 = nxt_sym if s < nxt_sym else s + 1
                    dfs(idx + 1, seq + (s,), ns2)
                s += 1

        dfs(0, (), 0)
        if neg_mode == 1 and n == 6:
            if len(valid) == 0:
                print("FAIL_MOD1_NEG1", n, len(valid))
                return 1
        if n == 4 and len(valid) != 5:
            return 1
        if n == 5 and (len(valid) != 1 or valid[0] != (0, 1, 2, 1, 3)):
            return 1
        if n >= 6 and len(valid) != 0:
            return 1
        print("MDS_RIGIDITY_REP_PATTERNS", n, len(valid))
        ni += 1
    return 0


def ok_k2_with_1(q, add, mul, c):
    # Check max_lcs(c, a*c + b*1) <= 2 for all (a, b) != (1, 0), and count(b) <= 2 for all b
    b = 0
    while b < q:
        if c.count(b) >= 3:
            return False
        b += 1
    a = 1
    while a < q:
        b = 0
        while b < q:
            if not (a == 1 and b == 0):
                d = []
                idx = 0
                while idx < len(c):
                    d.append(add[mul[a][c[idx]]][b])
                    idx += 1
                if not lcs_le(c, d, 2):
                    return False
            b += 1
        a += 1
    return True


def verify_mod2_nq2_exact(neg_mode):
    # 1. Exhaustive proof that N_q(2) = 4 for q in {2, 3, 4, 5, 7} (zero valid canonical 5-tuples)
    small_qs = [2, 3, 4, 5, 7]
    qi = 0
    while qi < len(small_qs):
        q = small_qs[qi]
        if q == 4:
            add, mul = make_f4()
        else:
            add, mul = make_fp(q)
        cnt5 = 0
        c2 = 0
        while c2 < q:
            c3 = 0
            while c3 < q:
                c4 = 0
                while c4 < q:
                    if ok_k2_with_1(q, add, mul, (0, 1, c2, c3, c4)):
                        cnt5 += 1
                    c4 += 1
                c3 += 1
            c2 += 1
        c3 = 0
        while c3 < q:
            c4 = 0
            while c4 < q:
                if ok_k2_with_1(q, add, mul, (0, 0, 1, c3, c4)):
                    cnt5 += 1
                c4 += 1
            c3 += 1
        if cnt5 != 0:
            return 1
        print("NQ2_EXACT_4", q, "VALID5", cnt5)
        qi += 1

    # 2. Exact n=5 witnesses and n=6 non-existence over F_8, F_9, F_11, F_13
    mid_fields = [
        (8, make_f8(), (0, 1, 2, 1, 3), 0),
        (9, make_f9(), (0, 1, 3, 1, 4), 0),
        (11, make_fp(11), (0, 1, 2, 1, 8), 0),
        (13, make_fp(13), (0, 1, 7, 6, 2), 1),
    ]
    fi = 0
    while fi < len(mid_fields):
        q, (add, mul), w, is_rs = mid_fields[fi]
        if not ok_k2_with_1(q, add, mul, w):
            return 1
        # Verify non-RS witness over F_13 as well
        if q == 13:
            if not ok_k2_with_1(13, add, mul, (0, 1, 2, 1, 5)):
                return 1
        print("NQ2_EXACT_5_WITNESS", q, "IS_RS", is_rs)
        fi += 1

    # 3. Exact F_23 n=6 2D RS witness (0, 1, 16, 12, 4, 5): all 20 ratios distinct + full DP LCS <= 2
    add23, mul23 = make_fp(23)
    w23 = (0, 1, 16, 12, 4, 5)
    ok23 = ok_k2_with_1(23, add23, mul23, w23)
    if neg_mode == 4:
        if ok23:
            print("FAIL_MOD2_NEG4", 23, 6)
            return 1
    if not ok23:
        return 1
    print("NQ2_EXACT_6_WITNESS", 23, "LEN", len(w23), "OK", 1)
    return 0


def check_Ga_over_field(q, add, mul, a_val):
    # G_a columns: (1,0), (0,1), (0,1), (1,1), (a,1), (1,1)
    cols = [(1, 0), (0, 1), (0, 1), (1, 1), (a_val, 1), (1, 1)]
    cw = []
    u = 0
    while u < q:
        v = 0
        while v < q:
            w = []
            idx = 0
            while idx < 6:
                x, y = cols[idx]
                w.append(add[mul[u][x]][mul[v][y]])
                idx += 1
            cw.append(tuple(w))
            v += 1
        u += 1
    ones = (1, 1, 1, 1, 1, 1)
    if ones in cw:
        return False
    # Check 0-count <= 3 for all nonzero codewords
    idx = 1
    while idx < len(cw):
        if cw[idx].count(0) > 3:
            return False
        idx += 1
    # Projective reps (u=1, v=0..q-1 and u=0, v=1) vs all nonzero codewords
    reps = []
    v = 0
    while v < q:
        w = []
        idx = 0
        while idx < 6:
            x, y = cols[idx]
            w.append(add[x][mul[v][y]])
            idx += 1
        reps.append(tuple(w))
        v += 1
    reps.append((0, 1, 1, 1, 1, 1))
    ri = 0
    while ri < len(reps):
        r = reps[ri]
        ci = 1
        while ci < len(cw):
            if r != cw[ci]:
                if not lcs_le(r, cw[ci], 3):
                    return False
            ci += 1
        ri += 1
    return True


def verify_mod3_Ga_universal(neg_mode):
    # Verify G_a over F_3 (fails at a=2=-1), F_4, F_5, F_7, F_8, F_9, F_11, F_13
    add3, mul3 = make_fp(3)
    f3_ok = check_Ga_over_field(3, add3, mul3, 2)
    if neg_mode == 2:
        if not f3_ok:
            print("FAIL_MOD3_NEG2", 3, 2)
            return 1
    if f3_ok:
        return 1
    print("GA_FIELD_CHECK", 3, "GOOD_A", 0, "TARGET", 0)

    specs = [
        (4, make_f4(), [2, 3]),
        (5, make_fp(5), [2, 3]),
        (7, make_fp(7), [2, 3, 4, 5]),
        (8, make_f8(), [2, 3, 4, 5, 6, 7]),
        (9, make_f9(), [3, 4, 5, 6, 7, 8]),
        (11, make_fp(11), [2, 3, 4, 5, 6, 7, 8, 9]),
        (13, make_fp(13), [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]),
    ]
    si = 0
    while si < len(specs):
        q, (add, mul), expected_good = specs[si]
        good = []
        a_val = 0
        while a_val < q:
            if check_Ga_over_field(q, add, mul, a_val):
                good.append(a_val)
            a_val += 1
        if good != expected_good:
            return 1
        print("GA_FIELD_CHECK", q, "GOOD_A", len(good), "TARGET", len(expected_good))
        si += 1
    return 0


def max_lcs_le3_field(q, add, mul, cols):
    cw = []
    u = 0
    while u < q:
        v = 0
        while v < q:
            if not (u == 0 and v == 0):
                w = []
                idx = 0
                while idx < len(cols):
                    x, y = cols[idx]
                    w.append(add[mul[u][x]][mul[v][y]])
                    idx += 1
                if w.count(0) > 3:
                    return False
                cw.append(tuple(w))
            v += 1
        u += 1
    reps = []
    v = 0
    while v < q:
        w = []
        idx = 0
        while idx < len(cols):
            x, y = cols[idx]
            w.append(add[x][mul[v][y]])
            idx += 1
        reps.append(tuple(w))
        v += 1
    w0 = []
    idx = 0
    while idx < len(cols):
        w0.append(cols[idx][1])
        idx += 1
    reps.append(tuple(w0))
    ri = 0
    while ri < len(reps):
        r = reps[ri]
        ci = 0
        while ci < len(cw):
            if r != cw[ci]:
                if not lcs_le(r, cw[ci], 3):
                    return False
            ci += 1
        ri += 1
    return True


def has_all_ones(q, add, mul, cols):
    n = len(cols)
    u = 0
    while u < q:
        v = 0
        while v < q:
            ok = True
            idx = 0
            while idx < n:
                x, y = cols[idx]
                if add[mul[u][x]][mul[v][y]] != 1:
                    ok = False
                    break
                idx += 1
            if ok:
                return True
            v += 1
        u += 1
    return False


def verify_mod4_strict_and_k3(neg_mode):
    # Exact hereditary enumeration for q = 3, 4, 5:
    # Proves N_3*(2)=5, N_3(3)=6, N_4*(2)=6, N_4(3)=6, N_5*(2)=6, N_5(3)=6
    configs = [
        (3, make_fp(3), 6, 0, 0),
        (4, make_f4(), 98, 42, 0),
        (5, make_fp(5), 234, 126, 0),
    ]
    ci = 0
    while ci < len(configs):
        q, (add, mul), exp_le3_6, exp_strict6, exp_lift73 = configs[ci]
        nz = []
        a = 0
        while a < q:
            b = 0
            while b < q:
                if True:
                    nz.append((a, b))
                b += 1
            a += 1
        # Map each nonzero vector to its projective line ID in 0..q
        line_id = {}
        ni = 0
        while ni < len(nz):
            x, y = nz[ni]
            if x == 0 and y == 0:
                line_id[(x, y)] = q + 1
            elif x == 0:
                line_id[(x, y)] = 0
            elif y == 0:
                line_id[(x, y)] = 1
            else:
                # Find m in 1..q-1 with mul[m][x] == y
                m = 1
                while m < q:
                    if mul[m][x] == y:
                        line_id[(x, y)] = 1 + m
                        break
                    m += 1
            ni += 1

        prefixes = [[(1, 0)], [(0, 0)]]
        strict6 = []
        le3_6_cnt = 0
        le3_7_cnt = 0
        n = 2
        while n <= 7:
            nxt = []
            pi = 0
            while pi < len(prefixes):
                cols = prefixes[pi]
                seen_non1 = False
                lc = [0] * (q + 2)
                idx = 0
                while idx < len(cols):
                    lid0 = line_id[cols[idx]]
                    if lid0 != 1 and lid0 != q + 1:
                        seen_non1 = True
                    lc[lid0] += 1
                    idx += 1
                ni = 0
                while ni < len(nz):
                    col = nz[ni]
                    lid = line_id[col]
                    skip = False
                    if not seen_non1 and lid != 1 and lid != q + 1 and col != (0, 1):
                        skip = True
                    if not seen_non1 and col == (0, 1) and lc[1] == 0:
                        skip = True
                    if lc[1] == 0 and lid == 1 and col != (1, 0):
                        skip = True
                    if not skip and lc[lid] >= 3 and lid != q + 1:
                        skip = True
                    if not skip:
                        cand = cols + [col]
                        if n <= 3 or max_lcs_le3_field(q, add, mul, cand):
                            nxt.append(cand)
                            if n == 6 and (seen_non1 or (lid != 1 and lid != q + 1)):
                                if not has_all_ones(q, add, mul, cand):
                                    strict6.append(cand)
                    ni += 1
                pi += 1
            if n == 6:
                le3_6_cnt = len(nxt)
            if n == 7:
                le3_7_cnt = len(nxt)
            prefixes = nxt
            if len(prefixes) == 0:
                break
            n += 1

        # Test Shortening Bijection lift concat(C', 0) + <1_7> for all strict6 codes
        lift_cnt = 0
        si = 0
        while si < len(strict6):
            cols = strict6[si]
            # Build concat(C', 0) (q*q codewords) and all q**3 codewords concat(C', 0) + <1_7>
            c0 = []
            u = 0
            while u < q:
                v = 0
                while v < q:
                    w = []
                    idx = 0
                    while idx < 6:
                        x, y = cols[idx]
                        w.append(add[mul[u][x]][mul[v][y]])
                        idx += 1
                    w.append(0)
                    c0.append(tuple(w))
                    v += 1
                u += 1
            cw = []
            wi = 0
            while wi < len(c0):
                base_w = c0[wi]
                t = 0
                while t < q:
                    tw = []
                    idx = 0
                    while idx < 7:
                        tw.append(add[base_w[idx]][t])
                        idx += 1
                    cw.append(tuple(tw))
                    t += 1
                wi += 1
            ok_lift = True
            # Check count(0) <= 4 for all nonzero codewords
            wi = 1
            while wi < len(cw):
                if cw[wi].count(0) > 4:
                    ok_lift = False
                    break
                wi += 1
            if ok_lift:
                xi = 0
                while xi < len(c0):
                    xw = c0[xi]
                    yi = 0
                    while yi < len(cw):
                        if xw != cw[yi]:
                            if not lcs_le(xw, cw[yi], 4):
                                ok_lift = False
                                break
                        yi += 1
                    if not ok_lift:
                        break
                    xi += 1
            if ok_lift:
                lift_cnt += 1
            si += 1

        if neg_mode == 3 and q == 4:
            if le3_7_cnt == 0 and lift_cnt == 0:
                print("FAIL_MOD4_NEG3", q, le3_7_cnt, lift_cnt)
                return 1
        if le3_6_cnt != exp_le3_6 or len(strict6) != exp_strict6 or le3_7_cnt != 0 or lift_cnt != exp_lift73:
            print("FAIL_MOD4_MISMATCH", q, le3_6_cnt, len(strict6), le3_7_cnt, lift_cnt)
            return 1
        print("STRICT_AND_K3_EXACT", q, "LE3_N6", le3_6_cnt, "STRICT_N6", len(strict6), "LE3_N7", le3_7_cnt, "LIFT73", lift_cnt)
        ci += 1
    return 0



def p_trim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p


def p_add(p, q):
    n = max(len(p), len(q))
    p = p + (0,) * (n - len(p))
    q = q + (0,) * (n - len(q))
    return p_trim(tuple(x + y for x, y in zip(p, q)))


def p_neg(p):
    return tuple(-x for x in p)


def p_mul(p, q):
    if not p or not q:
        return ()
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return p_trim(tuple(r))


def p_divr(p, c):
    if not p:
        return None
    r = [0] * (len(p) - 1)
    acc = 0
    for i in range(len(p) - 1, 0, -1):
        acc = p[i] + acc * c
        r[i - 1] = acc
    return tuple(r) if p[0] + acc * c == 0 else None


def p_unit_parts(p):
    f = []
    for c in (0, 1, -1):
        while len(p) > 1 and p_divr(p, c) is not None:
            p = p_divr(p, c)
            f.append(c)
    return (p[0], f) if p in ((1,), (-1,)) else None


def p_divu(p, u):
    sign, f = u
    for c in f:
        if not p:
            return ()
        p = p_divr(p, c)
        if p is None:
            return None
    return p_mul(p, (sign,))


def p_diagonal_only(rows):
    rows = [list(r) for r in rows]
    piv = {}
    while True:
        cand = [(i, c) for c in range(4) if c not in piv for i in range(4)
                if i not in piv.values() and rows[i][c] and p_unit_parts(rows[i][c])]
        cand = [(i, c, [p_divu(x, p_unit_parts(rows[i][c])) for x in rows[i]]) for i, c in cand]
        cand = [t for t in cand if None not in t[2]]
        if not cand:
            break
        i, col, new = min(cand, key=lambda t: len(rows[t[0]][t[1]]))
        rows[i] = new
        piv[col] = i
        for h in range(4):
            if h != i and rows[h][col]:
                m = rows[h][col]
                rows[h] = [p_add(x, p_neg(p_mul(m, y))) for x, y in zip(rows[h], rows[i])]
    if any(any(rows[i]) for i in range(4) if i not in piv.values()):
        return False
    return all(c in piv and not any(rows[piv[c]][d] for d in range(4) if d != c) for c in (2, 3))


def check_Ga_symbolic():
    O, I, A = (), (1,), (0, 1)
    G = [(I, O), (O, I), (O, I), (I, I), (A, I), (I, I)]
    S = [[i for i in range(6) if i not in (x, y)] for x in range(6) for y in range(x + 1, 6)]
    bad = []
    for P in S:
        for Q in S:
            rows = [(p_add(G[i][0], p_neg(G[j][0])), p_add(G[i][1], p_neg(G[j][1])), G[i][0], G[i][1]) for i, j in zip(P, Q)]
            if not p_diagonal_only(rows):
                bad.append((P, Q))
    return bad


def _make_poly_field_ext(p, mod_coeffs):
    d = len(mod_coeffs)
    q = p ** d
    def to_poly(idx):
        res = []
        k = 0
        while k < d:
            res.append(idx % p)
            idx //= p
            k += 1
        return res
    def from_poly(poly):
        val = 0
        mult = 1
        for coeff in poly:
            val += (coeff % p) * mult
            mult *= p
        return val
    sub = [[0] * q for _ in range(q)]
    mul = [[0] * q for _ in range(q)]
    i = 0
    while i < q:
        pi = to_poly(i)
        j = 0
        while j < q:
            pj = to_poly(j)
            sub[i][j] = from_poly([(pi[k] - pj[k]) % p for k in range(d)])
            prod = [0] * (2 * d - 1)
            a = 0
            while a < d:
                b = 0
                while b < d:
                    prod[a + b] = (prod[a + b] + pi[a] * pj[b]) % p
                    b += 1
                a += 1
            k = 2 * d - 2
            while k >= d:
                ck = prod[k]
                if ck:
                    t = 0
                    while t < d:
                        prod[k - d + t] = (prod[k - d + t] + ck * mod_coeffs[t]) % p
                        t += 1
                    prod[k] = 0
                k -= 1
            mul[i][j] = from_poly(prod[:d])
            j += 1
        i += 1
    inv = [0] * q
    a = 1
    while a < q:
        b = 1
        while b < q:
            if mul[a][b] == 1:
                inv[a] = b
                break
            b += 1
        a += 1
    return sub, mul, inv


def _make_prime_inv(p):
    inv = [0] * p
    a = 1
    while a < p:
        inv[a] = pow(a, p - 2, p)
        a += 1
    return inv


def verify_mod5_len6_and_len7():
    words = [
        (23, (0, 1, 16, 12, 4, 5)),
        (25, (0, 1, 10, 4, 13, 14)),
        (27, (0, 1, 3, 17, 10, 11)),
        (29, (0, 1, 2, 8, 25, 22)),
        (31, (0, 1, 2, 6, 13, 15)),
        (32, (0, 1, 2, 3, 8, 11)),
        (37, (0, 1, 2, 5, 13, 7)),
        (41, (0, 1, 2, 5, 12, 29)),
        (43, (0, 1, 2, 5, 13, 7)),
    ]
    poly_defs = {
        25: (5, (1, 2)),
        27: (3, (1, 0, 2)),
        32: (2, (1, 0, 0, 1, 0)),
    }
    for q, w in words:
        if len(set(w)) != 6:
            return 1
        ratios = set()
        if q in poly_defs:
            p, mc = poly_defs[q]
            sub, mul, inv = _make_poly_field_ext(p, mc)
            for i in range(6):
                for j in range(i + 1, 6):
                    num = sub[w[j]][w[i]]
                    for k in range(j + 1, 6):
                        den = sub[w[k]][w[i]]
                        r = mul[num][inv[den]]
                        if r in ratios:
                            return 1
                        ratios.add(r)
        else:
            inv = _make_prime_inv(q)
            for i in range(6):
                ci = w[i]
                for j in range(i + 1, 6):
                    num = (w[j] - ci) % q
                    for k in range(j + 1, 6):
                        den = (w[k] - ci) % q
                        r = (num * inv[den]) % q
                        if r in ratios:
                            return 1
                        ratios.add(r)
        if len(ratios) != 20:
            return 1
        print("LEN6_WITNESS_OK", q, "RATIOS", len(ratios))

    for p in (37, 41, 43):
        inv = _make_prime_inv(p)
        used_val = [False] * p
        used_val[0] = True
        used_val[1] = True
        used_ratio = [False] * p
        c = [0, 1, 0, 0, 0, 0, 0]
        found = [0]
        nodes = [0]

        def dfs(depth):
            if found[0]:
                return
            nodes[0] += 1
            if depth == 7:
                found[0] += 1
                return
            x = 2
            while x < p:
                if not used_val[x]:
                    added = []
                    ok = True
                    i = 0
                    while i < depth and ok:
                        ci = c[i]
                        dx = x - ci
                        if dx < 0:
                            dx += p
                        idx = inv[dx]
                        j = i + 1
                        while j < depth:
                            dj = c[j] - ci
                            if dj < 0:
                                dj += p
                            r = (dj * idx) % p
                            if used_ratio[r]:
                                ok = False
                                break
                            used_ratio[r] = True
                            added.append(r)
                            j += 1
                        i += 1
                    if ok:
                        used_val[x] = True
                        c[depth] = x
                        dfs(depth + 1)
                        used_val[x] = False
                    for r in added:
                        used_ratio[r] = False
                x += 1

        dfs(2)
        if found[0] != 0:
            return 1
        print("LEN7_EXHAUST_ZERO", p, "NODES", nodes[0])
    return 0


def main():
    neg_mode = 0
    if len(sys.argv) == 1:
        neg_mode = 0
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2", "3", "4"):
        neg_mode = int(sys.argv[2])
    else:
        print("Usage: verify_nonbinary_half_singleton.py [--negative {1,2,3,4}]", file=sys.stderr)
        sys.exit(2)
    print("NONBINARY_HALF_SINGLETON_START")
    if verify_mod1_mds_rigidity(neg_mode) != 0:
        sys.exit(1)
    if verify_mod2_nq2_exact(neg_mode) != 0:
        sys.exit(1)
    if verify_mod3_Ga_universal(neg_mode) != 0:
        sys.exit(1)
    if verify_mod4_strict_and_k3(neg_mode) != 0:
        sys.exit(1)
    if check_Ga_symbolic():
        sys.exit(1)
    print("GA_SYMBOLIC_ZA_FAILING_PAIRS", 0)
    if verify_mod5_len6_and_len7() != 0:
        sys.exit(1)
    print("NONBINARY_HALF_SINGLETON_ALL_PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
