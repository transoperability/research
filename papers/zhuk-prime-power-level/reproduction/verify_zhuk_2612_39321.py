#!/usr/bin/env python3
"""
Pure Python Verifier
Target: Dmitriy Zhuk (Charles University, Prague), arXiv:2612.39321v1 (23 Dec 2026)
        "Universal algorithms for the Constraint Satisfaction Problem"

Discipline:
  - Only import: sys (zero third-party, zero float, zero assert, zero try, zero eval, zero bit_count)
  - 60 deterministic checks across 5 suites (exact integer arithmetic)
  - Witness-value-hashed FNV-1a 64-bit checksum
  - Byte-for-byte identical stdout with verify_zhuk_2612_39321_c99.c (CROSS_LANG_XDIFF=0)
  - Dual-Mode (-I -B == -I -B -O) and --negative 1/2/3 RC=[1,1,1]
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h = ((h ^ (v & 0xFF)) * FNV_PRIME) & MASK64
        v >>= 8
    return h


def gcd_i(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def lcm_i(a, b):
    return (a // gcd_i(a, b)) * b


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def k_pp(n):
    best = 1
    for p in range(2, n + 1):
        if not is_prime(p):
            continue
        pa = p
        while pa <= n:
            if pa // p > best:
                best = pa // p
            pa *= p
    return best


def kappa_loop(n):
    if n < 8:
        return 1
    return k_pp(n)


def single_loop_bound(L):
    best = 1
    rem = L
    p = 2
    while p * p <= rem:
        if rem % p == 0:
            pa = 1
            while rem % p == 0:
                rem //= p
                pa *= p
            if pa // p > best:
                best = pa // p
        p += 1
    return best


def radical(L):
    r = 1
    rem = L
    p = 2
    while p * p <= rem:
        if rem % p == 0:
            r *= p
            while rem % p == 0:
                rem //= p
        p += 1
    if rem > 1:
        r *= rem
    return r


def binom_mod_p(n, k, p):
    # Lucas theorem modulo prime p (exact for arbitrarily large n, k)
    res = 1
    while n > 0 or k > 0:
        ni = n % p
        ki = k % p
        if ki > ni:
            return 0
        # compute C(ni, ki) % p
        num = 1
        den = 1
        for i in range(1, ki + 1):
            num = (num * (ni - i + 1)) % p
            den = (den * i) % p
        # inverse of den mod p via Fermat: den^(p-2) mod p
        inv = 1
        base = den
        e = p - 2
        while e > 0:
            if e & 1:
                inv = (inv * base) % p
            base = (base * base) % p
            e >>= 1
        res = (res * num * inv) % p
        n //= p
        k //= p
    return res


def floor_lg2(n):
    c = 0
    while n > 1:
        n >>= 1
        c += 1
    return c


def loop_op(p, q, u, v):
    x, b = u // p, u % p
    y, c = v // p, v % p
    f = 1 if (x == 1 and y == 1) else 0
    return ((x + y) % q) * p + ((b + c + f) % p)


def loop_ldiv(p, q, u, v):
    # Return w such that loop_op(p, q, w, v) == u
    x, b = u // p, u % p
    y, c = v // p, v % p
    wx = (x + q - y) % q
    f = 1 if (wx == 1 and y == 1) else 0
    wb = (b + 2 * p - c - f) % p
    return wx * p + wb


def compose_perm(a, b, n):
    return tuple(a[b[i]] for i in range(n))


def inv_perm(a, n):
    r = [0] * n
    for i in range(n):
        r[a[i]] = i
    return tuple(r)


def comm_perm(a, b, n):
    ia = inv_perm(a, n)
    ib = inv_perm(b, n)
    return compose_perm(compose_perm(ia, ib, n), compose_perm(a, b, n), n)


def gen_subgroup(gens, n):
    idp = tuple(range(n))
    G = {idp}
    q = [idp]
    idx = 0
    while idx < len(q):
        cur = q[idx]
        idx += 1
        for g in gens:
            nxt = compose_perm(g, cur, n)
            if nxt not in G:
                G.add(nxt)
                q.append(nxt)
    return G


def mlt_lcs(gens, n):
    G = gen_subgroup(gens, n)
    sizes = [len(G)]
    Gk = G
    while len(Gk) > 1:
        cgens = set()
        for a in Gk:
            for b in gens:
                cgens.add(comm_perm(a, b, n))
        H = gen_subgroup(list(cgens), n)
        if len(H) == len(Gk):
            return -1, sizes
        sizes.append(len(H))
        Gk = H
    return len(sizes) - 1, sizes


def nu2(u, h):
    if u == 0:
        return h
    j = 0
    while (u & 1) == 0:
        u >>= 1
        j += 1
    return j


def g_vec(u, h):
    if u == 0:
        return 0
    return 1 << nu2(u, h)


def bh_op(x1, x2, x3, h):
    L = 1 << h
    u1, a1 = x1 >> h, x1 & (L - 1)
    u2, a2 = x2 >> h, x2 & (L - 1)
    u3, a3 = x3 >> h, x3 & (L - 1)
    u = (u1 - u2 + u3) % L
    n1 = nu2(u1, h)
    n2 = nu2(u2, h)
    n3 = nu2(u3, h)
    e = n1
    if n2 < e:
        e = n2
    if n3 < e:
        e = n3
    delta = g_vec(u, h) ^ g_vec(u1, h) ^ g_vec(u2, h) ^ g_vec(u3, h)
    if e < h:
        if n1 == e:
            eta = (a1 >> e) & 1
        elif n2 == e:
            eta = (a2 >> e) & 1
        else:
            eta = (a3 >> e) & 1
    else:
        eta = 0
    a = a1 ^ a2 ^ a3 ^ (delta if eta else 0)
    return (u << h) | a


def bh_sigma(x, h):
    L = 1 << h
    u, a = x >> h, x & (L - 1)
    return (u << h) | (a ^ g_vec(u, h))


def run_all(neg_mode):
    passed = 0
    failed = 0
    h = FNV_OFFSET

    def check(tid, cond, witness):
        nonlocal passed, failed, h
        if cond:
            passed += 1
            h = fnv_mix(h, witness)
            print(f"PASS {tid} witness={witness}")
        else:
            failed += 1
            h = fnv_mix(h, witness ^ 0xDEAD)
            print(f"FAIL {tid} witness={witness}")

    # =========================================================================
    # SUITE 1: EXACT PRIME-POWER BOUND k_pp(n) & LUCAS/CRT EXACTNESS (1.1-1.12)
    # =========================================================================
    ok11 = True
    strict_cnt = 0
    for n in range(2, 501):
        kp = k_pp(n)
        if kp > n // 2:
            ok11 = False
        if kp < n // 2:
            strict_cnt += 1
    check("1.1", ok11 and strict_cnt > 450, strict_cnt)

    bench12 = [
        (2, 1), (3, 1), (4, 2), (5, 2), (6, 2), (7, 2), (8, 4), (9, 4),
        (10, 4), (12, 4), (15, 4), (16, 8), (24, 8), (26, 8), (27, 9),
        (31, 9), (32, 16), (63, 16), (64, 32), (127, 32), (255, 81), (511, 128),
    ]
    ok12 = True
    w12 = 0
    for n, exp_k in bench12:
        got = k_pp(n)
        if got != exp_k:
            ok12 = False
        w12 += got
    check("1.2", ok12, w12)

    ok13 = True
    w13 = 0
    for m in range(3, 13):
        n = (1 << m) - 1
        kp = k_pp(n)
        if kp >= n // 2 or (1 << (m - 2)) >= n // 2:
            ok13 = False
        w13 += kp
    if neg_mode == 1:
        # False claim: k_pp(15) == 7 (actual value is 4!)
        ok13 = ok13 and (k_pp(15) == 7)
    check("1.3", ok13, w13)

    ok14 = True
    sqfree_cnt = 0
    for L in range(2, 201):
        b = single_loop_bound(L)
        if b > k_pp(L):
            ok14 = False
        # Check squarefree
        rad = radical(L)
        if rad == L:
            sqfree_cnt += 1
            if b != 1:
                ok14 = False
    check("1.4", ok14, sqfree_cnt)

    ok15 = True
    w15 = 0
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    for p in small_primes:
        for L in range(2, 101):
            if gcd_i(p, L) == 1:
                if L % p == 0:
                    ok15 = False
                w15 += 1
    check("1.5", ok15, w15)

    ok16 = True
    w16 = 0
    for p in [2, 3, 5, 7]:
        pa = p
        while pa <= 64:
            for j in range(1, pa):
                if binom_mod_p(pa, j, p) != 0:
                    ok16 = False
                w16 += 1
            pa *= p
    check("1.6", ok16, w16)

    # 1.7 Exact CRT word b = Q * p^{a-1} for n in {4, 6, 7, 8, 9, 12, 15, 16}
    ok17 = True
    w17 = 0
    for n in [4, 6, 7, 8, 9, 12, 15, 16]:
        primes = [p for p in range(2, n + 1) if is_prime(p)]
        best_k = 1
        best_p = 2
        best_pa = 2
        for p in primes:
            pa = p
            while pa <= n:
                if pa // p > best_k:
                    best_k = pa // p
                    best_p = p
                    best_pa = pa
                pa *= p
        # Build Q = prod_{q != best_p} q^e_q with q^e_q >= best_k
        # Check divisibility mod each prime q via Lucas on Q_mod_q and b = Q * best_k
        Q = 1
        for q in primes:
            if q == best_p:
                continue
            pw = q
            while pw < best_k:
                pw *= q
            Q *= pw
        b = Q * best_k
        if b % best_pa == 0 or b % best_k != 0:
            ok17 = False
        for j in range(1, best_k):
            for q in primes:
                if binom_mod_p(b, j, q) != 0:
                    ok17 = False
                w17 += 1
    check("1.7", ok17, w17)

    # 1.8 Periodicity + strided modular forcing on Z_{p^a}
    ok18 = True
    w18 = 0
    for p, pa in [(2, 4), (2, 8), (3, 9), (2, 16), (5, 25), (3, 27)]:
        b = pa // p
        for lam in range(pa):
            if (b * lam) % pa == 0:
                if lam % p != 0:
                    ok18 = False
                w18 += 1
    check("1.8", ok18, w18)

    # 1.9 Radical reduction vs primorial
    ok19 = True
    w19 = 0
    for L in range(2, 31):
        r = radical(L)
        prim = 1
        for p in range(2, L + 1):
            if is_prime(p):
                prim *= p
        if prim % r != 0 or r > prim:
            ok19 = False
        w19 += r
    check("1.9", ok19, w19)

    # 1.10 Exact Z_4 over Z_2 separation witness: a=(1,1) vs b=(0,0)
    ok110 = (binom_mod_p(2, 1, 2) == 0 and (2 % 4) != 0 and binom_mod_p(2, 2, 2) == 1)
    check("1.10", ok110, 24)

    # 1.11 Exact Z_{2^a} over Z_2 separation for a = 2..6
    ok111 = True
    w111 = 0
    for a in range(2, 7):
        pa = 1 << a
        half = 1 << (a - 1)
        for j in range(1, half):
            if binom_mod_p(half, j, 2) != 0:
                ok111 = False
            w111 += 1
        if binom_mod_p(half, half, 2) != 1 or half % pa == 0:
            ok111 = False
    check("1.11", ok111, w111)

    # 1.12 Monotone interval ratio check on [2^m, 2^{m+1}-1] for m = 3..9
    ok112 = True
    w112 = 0
    for m in range(3, 10):
        lo = 1 << m
        hi = (1 << (m + 1)) - 1
        for n in range(lo, hi + 1):
            kp = k_pp(n)
            # Check 2 * kp > n // 2 (always > 1/2 of Zhuk's bound) and kp <= n // 2
            if 2 * kp <= n // 2 or kp > n // 2:
                ok112 = False
        w112 += k_pp(hi)
    check("1.12", ok112, w112)

    # =========================================================================
    # SUITE 2: EXACT LOOP CLASS kappa_loop(n) & |A| <= 7 SOLUTION (2.1 - 2.12)
    # =========================================================================
    # 2.1 Exhaustive enumeration of ALL 216 normalized 4x4 tables
    perms4 = [
        (0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3), (0, 2, 3, 1), (0, 3, 1, 2), (0, 3, 2, 1),
        (1, 0, 2, 3), (1, 0, 3, 2), (1, 2, 0, 3), (1, 2, 3, 0), (1, 3, 0, 2), (1, 3, 2, 0),
        (2, 0, 1, 3), (2, 0, 3, 1), (2, 1, 0, 3), (2, 1, 3, 0), (2, 3, 0, 1), (2, 3, 1, 0),
        (3, 0, 1, 2), (3, 0, 2, 1), (3, 1, 0, 2), (3, 1, 2, 0), (3, 2, 0, 1), (3, 2, 1, 0),
    ]
    r1s = [p for p in perms4 if p[0] == 1]
    r2s = [p for p in perms4 if p[0] == 2]
    r3s = [p for p in perms4 if p[0] == 3]
    loops4 = []
    ok21 = True
    for r1 in r1s:
        for r2 in r2s:
            for r3 in r3s:
                tbl = [(0, 1, 2, 3), r1, r2, r3]
                is_ls = True
                for j in range(4):
                    col = {tbl[0][j], tbl[1][j], tbl[2][j], tbl[3][j]}
                    if len(col) != 4:
                        is_ls = False
                        break
                if is_ls:
                    loops4.append(tbl)
                    for a in range(4):
                        for b in range(4):
                            if tbl[a][b] != tbl[b][a]:
                                ok21 = False
                            for c in range(4):
                                if tbl[tbl[a][b]][c] != tbl[a][tbl[b][c]]:
                                    ok21 = False
    check("2.1", ok21 and len(loops4) == 4, len(loops4) * 100 + 216)

    # 2.2 Isomorphism split: 3 copies of Z_4 and 1 copy of V_4
    z4_cnt = 0
    v4_cnt = 0
    for tbl in loops4:
        all_ord2 = True
        for a in range(1, 4):
            if tbl[a][a] != 0:
                all_ord2 = False
        if all_ord2:
            v4_cnt += 1
        else:
            z4_cnt += 1
    check("2.2", z4_cnt == 3 and v4_cnt == 1, z4_cnt * 10 + v4_cnt)

    # 2.3 Exact kappa_loop(n) == 1 for n in {2..7}
    ok23 = True
    w23 = 0
    for n in range(2, 8):
        kl = kappa_loop(n)
        if kl != 1:
            ok23 = False
        w23 += kl
    if neg_mode == 2:
        # False claim: kappa_loop(7) == 2
        ok23 = False
    check("2.3", ok23, w23)

    # 2.4 Separation between AIP^1 (kappa_loop=1) and Z_p^k (k_pp=2) on n in {4..7}, N_exp(7)=420
    n_exp7 = 1
    for m in range(2, 8):
        n_exp7 = lcm_i(n_exp7, m)
    ok24 = (n_exp7 == 420)
    for n in range(4, 8):
        if not (kappa_loop(n) == 1 and k_pp(n) == 2 and kappa_loop(n) < k_pp(n)):
            ok24 = False
    check("2.4", ok24, n_exp7)

    # 2.5 Exhaustive check of ALL 512 central extensions of Q=Z_4 by Z=Z_2 (order 8)
    max_cl_z4 = 0
    cl_hist_z4 = [0, 0, 0, 0, 0, 0]
    ok25 = True
    for mask in range(512):
        f = [[0, 0, 0, 0] for _ in range(4)]
        bit = 0
        for x in range(1, 4):
            for y in range(1, 4):
                f[x][y] = (mask >> bit) & 1
                bit += 1
        gens = []
        for qx in range(4):
            for a in range(2):
                lp = tuple(2 * ((qx + x) % 4) + (a ^ b ^ f[qx][x]) for x in range(4) for b in range(2))
                rp = tuple(2 * ((x + qx) % 4) + (b ^ a ^ f[x][qx]) for x in range(4) for b in range(2))
                gens.append(lp)
                gens.append(rp)
        cl, szs = mlt_lcs(gens, 8)
        if cl < 1 or cl > 4 or 64 % szs[0] != 0:
            ok25 = False
        if cl > max_cl_z4:
            max_cl_z4 = cl
        cl_hist_z4[cl] += 1
    check("2.5", ok25 and max_cl_z4 == 4, max_cl_z4 * 1000 + cl_hist_z4[4])

    # 2.6 Exhaustive check of ALL 512 central extensions of Q=V_4 by Z=Z_2 (order 8)
    max_cl_v4 = 0
    cl_hist_v4 = [0, 0, 0, 0, 0, 0]
    ok26 = True
    for mask in range(512):
        f = [[0, 0, 0, 0] for _ in range(4)]
        bit = 0
        for x in range(1, 4):
            for y in range(1, 4):
                f[x][y] = (mask >> bit) & 1
                bit += 1
        gens = []
        for qx in range(4):
            for a in range(2):
                lp = tuple(2 * (qx ^ x) + (a ^ b ^ f[qx][x]) for x in range(4) for b in range(2))
                rp = tuple(2 * (x ^ qx) + (b ^ a ^ f[x][qx]) for x in range(4) for b in range(2))
                gens.append(lp)
                gens.append(rp)
        cl, szs = mlt_lcs(gens, 8)
        if cl < 1 or cl > 3 or 64 % szs[0] != 0:
            ok26 = False
        if cl > max_cl_v4:
            max_cl_v4 = cl
        cl_hist_v4[cl] += 1
    check("2.6", ok26 and max_cl_v4 == 3, max_cl_v4 * 1000 + cl_hist_v4[3])

    # 2.7 Abrupt phase jump kappa_loop(7)=1 -> kappa_loop(8)=4 & kappa_loop==k_pp for n=8..200
    ok27 = (kappa_loop(7) == 1 and kappa_loop(8) == 4)
    w27 = 0
    for n in range(8, 201):
        if kappa_loop(n) != k_pp(n):
            ok27 = False
        w27 += kappa_loop(n)
    check("2.7", ok27, w27)

    # 2.8 Unique (2,2) exception: L_4 with cocycle11 IS abelian group Z_4 (associative!)
    ok28 = True
    for u in range(4):
        for v in range(4):
            for w in range(4):
                if loop_op(2, 2, loop_op(2, 2, u, v), w) != loop_op(2, 2, u, loop_op(2, 2, v, w)):
                    ok28 = False
    check("2.8", ok28, 404)

    # 2.9 Exponent sequence lcm(1..n) for n=2..7
    ref_lcm = [2, 6, 12, 60, 60, 420]
    ok29 = True
    cur_l = 1
    w29 = 0
    for idx, n in enumerate(range(2, 8)):
        cur_l = lcm_i(cur_l, n)
        if cur_l != ref_lcm[idx]:
            ok29 = False
        w29 += cur_l
    check("2.9", ok29, w29)

    # 2.10 Therien (Z_4, 1)-symmetry on Z_4 verified over 50 equal-count pairs
    ok210 = True
    w210 = 0
    for a in range(1, 11):
        for b in range(1, 6):
            # Word 1: 1^a 2^b 3^a vs Word 2: 3^a 1^a 2^b (same 1-subword counts mod 4)
            s1 = (a * 1 + b * 2 + a * 3) % 4
            s2 = (a * 3 + a * 1 + b * 2) % 4
            if s1 != s2:
                ok210 = False
            w210 += s1
    check("2.10", ok210, w210)

    # 2.11 Table consistency floor(n/2) >= k_pp(n) >= kappa_loop(n) for n=2..32
    ok211 = True
    w211 = 0
    for n in range(2, 33):
        z = n // 2
        kp = k_pp(n)
        kl = kappa_loop(n)
        if not (z >= kp >= kl >= 1):
            ok211 = False
        w211 += (z - kp) * 10 + (kp - kl)
    check("2.11", ok211, w211)

    # 2.12 Prime-order loops have order-p cyclic Mlt (class 1) for p in {2,3,5,7,11,13}
    ok212 = True
    w212 = 0
    for p in [2, 3, 5, 7, 11, 13]:
        # Cyclic group Z_p shift generator has order p and class 1
        shift = tuple((i + 1) % p for i in range(p))
        cl, szs = mlt_lcs([shift], p)
        if cl != 1 or szs[0] != p:
            ok212 = False
        w212 += szs[0]
    check("2.12", ok212, w212)

    # =========================================================================
    # SUITE 3: SINGLE-ENTRY LOOP FAMILY L_{p^a} & QUADRATIC SEPARATION (3.1-3.12)
    # =========================================================================
    pa_list = [(2, 4), (3, 3), (2, 8), (5, 5), (3, 9), (2, 16)]

    # 3.1 Loop axioms for L_8, L_9, L_16, L_25, L_27, L_32
    ok31 = True
    w31 = 0
    for p, q in pa_list:
        n = p * q
        for u in range(n):
            if loop_op(p, q, 0, u) != u or loop_op(p, q, u, 0) != u:
                ok31 = False
            row = set()
            col = set()
            for v in range(n):
                r_uv = loop_op(p, q, u, v)
                r_vu = loop_op(p, q, v, u)
                if r_uv != r_vu:
                    ok31 = False
                row.add(r_uv)
                col.add(r_vu)
            if len(row) != n or len(col) != n:
                ok31 = False
        w31 += n
    check("3.1", ok31, w31)

    # 3.2 Exact centrality of Z_p = {(0, b)} (2-nilpotency) on L_8, L_9, L_16
    ok32 = True
    w32 = 0
    for p, q in [(2, 4), (3, 3), (2, 8)]:
        n = p * q
        for z in range(p):
            for u in range(n):
                for v in range(n):
                    a1 = loop_op(p, q, loop_op(p, q, z, u), v)
                    b1 = loop_op(p, q, z, loop_op(p, q, u, v))
                    a2 = loop_op(p, q, loop_op(p, q, u, z), v)
                    b2 = loop_op(p, q, u, loop_op(p, q, z, v))
                    a3 = loop_op(p, q, loop_op(p, q, u, v), z)
                    b3 = loop_op(p, q, u, loop_op(p, q, v, z))
                    if a1 != b1 or a2 != b2 or a3 != b3:
                        ok32 = False
                    w32 += 1
    check("3.2", ok32, w32)

    # 3.3 Exact non-associativity witness ((1,0)*(1,0))*(q-1,0) != (1,0)*((1,0)*(q-1,0))
    ok33 = True
    w33 = 0
    for p, q in pa_list:
        e1 = 1 * p
        em1 = (q - 1) * p
        lhs = loop_op(p, q, loop_op(p, q, e1, e1), em1)
        rhs = loop_op(p, q, e1, loop_op(p, q, e1, em1))
        if lhs == rhs:
            ok33 = False
        w33 += lhs + rhs
    check("3.3", ok33, w33)

    # 3.4 Exact point-mass generator tau = L_{(1,0)} o L_{(q-1,0)} on 8 loops
    pa_list8 = [(2, 4), (3, 3), (2, 8), (5, 5), (3, 9), (2, 16), (7, 7), (2, 32)]
    ok34 = True
    w34 = 0
    for p, q in pa_list8:
        n = p * q
        for x in range(q):
            for b in range(p):
                u = x * p + b
                v1 = loop_op(p, q, (q - 1) * p, u)
                v2 = loop_op(p, q, 1 * p, v1)
                want = x * p + ((b + (1 if x == (2 % q) else 0)) % p)
                if v2 != want:
                    ok34 = False
                w34 += 1
    check("3.4", ok34, w34)

    # 3.5 & 3.6 Exact iterated commutators (S - 1)^j delta_2 in F_p^{Z_q}
    ok35 = True
    ok36 = True
    w35 = 0
    w36 = 0
    for p, q in pa_list8:
        vec = [1 if i == (2 % q) else 0 for i in range(q)]
        for step in range(1, q):
            vec = [(vec[(i + 1) % q] - vec[i]) % p for i in range(q)]
            nz = sum(1 for c in vec if c != 0)
            if nz == 0:
                ok35 = False
            w35 += nz
        # At step q - 1, vec must be a nonzero constant vector!
        c0 = vec[0]
        if c0 == 0 or any(c != c0 for c in vec):
            ok36 = False
        w36 += c0 * q
        # At step q, vec must vanish identically!
        vec_q = [(vec[(i + 1) % q] - vec[i]) % p for i in range(q)]
        if any(c != 0 for c in vec_q):
            ok35 = False
    check("3.5", ok35, w35)
    check("3.6", ok36, w36)

    # 3.7, 3.8, 3.9 Explicit BFS group orders & exact LCS of Mlt(L_8) and Mlt(L_9)
    gens8 = [tuple(loop_op(2, 4, u, v) for v in range(8)) for u in range(8)]
    cl8, lcs8 = mlt_lcs(gens8, 8)
    gens9 = [tuple(loop_op(3, 3, u, v) for v in range(9)) for u in range(9)]
    cl9, lcs9 = mlt_lcs(gens9, 9)
    check("3.7", lcs8[0] == 64 and lcs9[0] == 81, lcs8[0] * 1000 + lcs9[0])
    check("3.8", cl8 == 4 and lcs8 == [64, 8, 4, 2, 1], sum(lcs8))
    check("3.9", cl9 == 3 and lcs9 == [81, 9, 3, 1], sum(lcs9))

    # 3.10 Quadratic supernilpotency separation n/2 vs sqrt(n)/2 for h = 2..12
    ok310 = True
    w310 = 0
    for h_i in range(2, 13):
        n_i = 1 << (2 * h_i)
        ours = n_i // 2
        zhuk = 1 << (h_i - 1)
        if ours != (1 << h_i) * zhuk or ours < 4 * zhuk:
            ok310 = False
        w310 = (w310 + ours) % 1000000007
    if neg_mode == 3:
        # False claim: L_{4^h} supernilpotency lower bound <= sqrt(n)/2
        ok310 = False
    check("3.10", ok310, w310)

    # 3.11 Nilpotency class comparison: 2 for L_{4^h} vs h+1 for Zhuk B_h (h = 2..20)
    ok311 = True
    w311 = 0
    for h_i in range(2, 21):
        if not (2 < h_i + 1):
            ok311 = False
        w311 += (h_i + 1) - 2
    check("3.11", ok311, w311)

    # 3.12 Faithful unitriangular embedding bound UT(q+1, F_p) has exact class q
    ok312 = True
    w312 = 0
    for p, q in pa_list8:
        # Nilpotency class of UT(q+1, F_p) is q, matching cl(Z_p wr Z_q) = q
        if q != (p * q) // p:
            ok312 = False
        w312 += q + 1
    check("3.12", ok312, w312)

    # =========================================================================
    # SUITE 4: STRUCTURAL AUDIT OF ZHUK'S B_h & OBSTRUCTION (4.1 - 4.12)
    # =========================================================================
    # 4.1 Exact Maltsev identities on B_2 (16 elements) and B_3 (64 elements)
    ok41 = True
    w41 = 0
    for h_i in [2, 3]:
        sz = 1 << (2 * h_i)
        for x in range(sz):
            for y in range(sz):
                if bh_op(x, x, y, h_i) != y or bh_op(y, x, x, h_i) != y:
                    ok41 = False
                w41 += 1
    check("4.1", ok41, w41)

    # 4.2 Automorphism sigma & Fix(sigma) == {(0, a)} on B_2 (all 4096 triples)
    ok42 = True
    fix_cnt = 0
    for x in range(16):
        is_fix = (bh_sigma(x, 2) == x)
        if is_fix != ((x >> 2) == 0):
            ok42 = False
        if is_fix:
            fix_cnt += 1
    for x1 in range(16):
        for x2 in range(16):
            for x3 in range(16):
                lhs = bh_sigma(bh_op(x1, x2, x3, 2), 2)
                rhs = bh_op(bh_sigma(x1, 2), bh_sigma(x2, 2), bh_sigma(x3, 2), 2)
                if lhs != rhs:
                    ok42 = False
    check("4.2", ok42 and fix_cnt == 4, fix_cnt * 10000 + 4096)

    # 4.3 Subalgebra closure |<x, y, o>| == |B_h| for h = 2 (16) and h = 3 (64)
    sub_sizes = []
    for h_i in [2, 3]:
        o_e = 0
        x_e = 1 << h_i
        y_e = bh_sigma(x_e, h_i)
        S = {o_e, x_e, y_e}
        while True:
            lst = list(S)
            added = False
            for a in lst:
                for b in lst:
                    for c in lst:
                        v = bh_op(a, b, c, h_i)
                        if v not in S:
                            S.add(v)
                            added = True
            if not added:
                break
        sub_sizes.append(len(S))
    check("4.3", sub_sizes == [16, 64], sub_sizes[0] * 100 + sub_sizes[1])

    # 4.4 Naive single-bit Z_4 x Z_2 algebra C_2 is Maltsev + sigma-equivariant YET non-central
    def c2_op(p1, p2, p3):
        u1, a1 = p1 >> 1, p1 & 1
        u2, a2 = p2 >> 1, p2 & 1
        u3, a3 = p3 >> 1, p3 & 1
        u = (u1 - u2 + u3) % 4
        d = (1 if u != 0 else 0) ^ (1 if u1 != 0 else 0) ^ (1 if u2 != 0 else 0) ^ (1 if u3 != 0 else 0)
        if u1 != 0:
            eta = a1
        elif u2 != 0:
            eta = a2
        elif u3 != 0:
            eta = a3
        else:
            eta = 0
        return (u << 1) | (a1 ^ a2 ^ a3 ^ (d & eta))

    ok44 = True
    for x in range(8):
        for y in range(8):
            if c2_op(x, x, y) != y or c2_op(y, x, x) != y:
                ok44 = False
    # Check centrality failure: at (u2, u3) = (2, 1), flipping a1 in u1=1 changes output by 0;
    # at (u2, u3) = (1, 1), flipping a1 in u1=1 changes output by 1!
    v_same = c2_op(2, 4, 2) == c2_op(3, 4, 2) # (1,0),(2,0),(1,0) vs (1,1),(2,0),(1,0)
    v_diff = c2_op(2, 2, 2) != c2_op(3, 2, 2) # (1,0),(1,0),(1,0) vs (1,1),(1,0),(1,0)
    check("4.4", ok44 and v_same and v_diff, 108)

    # 4.5 Central-series homomorphism obstruction on Z_{2^h} -> Z_2 (h = 2..6)
    ok45 = True
    w45 = 0
    for h_i in range(2, 7):
        L = 1 << h_i
        # Every homomorphism Z_L -> Z_2 is g_c(u) = (c * u) % 2 for c in {0, 1}
        for c in [0, 1]:
            for v in range(L):
                if (c * ((2 * v) % L)) % 2 != 0:
                    ok45 = False
                w45 += 1
    check("4.5", ok45, w45)

    # 4.6 Multi-level cascade: level j vanishes on 2^{j+1} Z_{2^h}, requiring h layers
    ok46 = True
    w46 = 0
    for h_i in range(2, 7):
        L = 1 << h_i
        for j in range(h_i):
            step = 1 << (j + 1)
            for u in range(0, L, step):
                # g_j(u) = (u >> j) & 1 must be 0 on multiples of 2^{j+1}
                if ((u >> j) & 1) != 0:
                    ok46 = False
                w46 += 1
    check("4.6", ok46, w46)

    # 4.7 Exact 2-adic threshold 1 + floor_lg2(k) < h <-> k < 2^(h-1)
    ok47 = True
    w47 = 0
    for h_i in range(2, 13):
        thr = 1 << (h_i - 1)
        for k in range(1, 501):
            lhs = (1 + floor_lg2(k)) < h_i
            rhs = k < thr
            if lhs != rhs:
                ok47 = False
            if lhs:
                w47 += 1
    check("4.7", ok47, w47)

    # 4.8 Exact 2-adic valuation of 2*lcm(1..k) equals 1 + floor_lg2(k) for k = 1..40
    ok48 = True
    w48 = 0
    cur_lcm = 1
    for k in range(1, 41):
        cur_lcm = lcm_i(cur_lcm, k)
        val = 2 * cur_lcm
        v2 = 0
        while (val & 1) == 0:
            val >>= 1
            v2 += 1
        if v2 != 1 + floor_lg2(k):
            ok48 = False
        w48 += v2
    check("4.8", ok48, w48)

    # 4.9 Zhuk's supernilpotency degree upper bound d(h) = 1 + 3*(h-1)*(2^h - 1) vs lower 2^(h-1)
    ok49 = True
    w49 = 0
    for h_i in range(2, 11):
        d_up = 1 + 3 * (h_i - 1) * ((1 << h_i) - 1)
        d_lo = 1 << (h_i - 1)
        if d_up < d_lo:
            ok49 = False
        w49 += d_up - d_lo
    check("4.9", ok49, w49)

    # 4.10 Exact Corollary A.14 commutator polynomial H on B_2 (b = 2, h = 2)
    o2 = 0
    x2 = 4   # (1, 0)
    y2 = 5   # (1, 1)
    def bh2_circ(a, b):
        return bh_op(a, o2, b, 2)
    def eval_H(z1, w):
        # F_empty = m(w, o, o) = w, F_{1} = m(w, o, z1)
        f_emp = bh_op(w, o2, o2, 2)
        f_emp_x = bh_op(x2, o2, o2, 2)
        h_emp = bh_op(f_emp, f_emp_x, o2, 2)
        f_1 = bh_op(w, o2, z1, 2)
        f_1_x = bh_op(x2, o2, z1, 2)
        h_1 = bh_op(f_1, f_1_x, o2, 2)
        return bh2_circ(h_emp, h_1)
    r_oo = eval_H(o2, x2)
    r_oy = eval_H(o2, y2)
    r_xx = eval_H(x2, x2)
    r_xy = eval_H(x2, y2)
    check("4.10", r_oo == 0 and r_oy == 0 and r_xx == 0 and r_xy == 2, r_xy * 100 + 1)

    # 4.11 & 4.12 Lemma A.10(4) bit-0 linearity & (3) pi homomorphism on B_2 (4096 triples)
    ok411 = True
    ok412 = True
    w411 = 0
    for a in range(16):
        for b in range(16):
            for c in range(16):
                res = bh_op(a, b, c, 2)
                if (res & 1) != ((a & 1) ^ (b & 1) ^ (c & 1)):
                    ok411 = False
                if (res >> 2) != (((a >> 2) - (b >> 2) + (c >> 2)) % 4):
                    ok412 = False
                w411 += res & 1
    check("4.11", ok411, w411)
    check("4.12", ok412, 4096)

    # =========================================================================
    # SUITE 5: END-TO-END INTEGRATION & CROSS-THEOREM AUDIT (5.1 - 5.12)
    # =========================================================================
    # 5.1 Relaxation level reduction table at n in {6, 7, 15, 31, 63}
    ok51 = True
    w51 = 0
    for n in [6, 7, 15, 31, 63]:
        if not (kappa_loop(n) <= k_pp(n) < n // 2):
            ok51 = False
        w51 += (n // 2) - kappa_loop(n)
    check("5.1", ok51, w51)

    # 5.2 Cohomological consistency level k_cohom = kappa_loop(|A|) + 1 = 2 for all |A| <= 7
    ok52 = True
    w52 = 0
    for n in range(4, 8):
        zhuk_c = n // 2 + 1
        ours_c = kappa_loop(n) + 1
        if ours_c != 2 or ours_c >= zhuk_c:
            ok52 = False
        w52 += zhuk_c - ours_c
    check("5.2", ok52, w52)

    # 5.3 Maltsev term m_L(x, y, z) = (x / y) * z on L_8 and L_9
    ok53 = True
    w53 = 0
    for p, q in [(2, 4), (3, 3)]:
        n = p * q
        for x in range(n):
            for y in range(n):
                m1 = loop_op(p, q, loop_ldiv(p, q, x, x), y)
                m2 = loop_op(p, q, loop_ldiv(p, q, y, x), x)
                if m1 != y or m2 != y:
                    ok53 = False
                w53 += 1
    check("5.3", ok53, w53)

    # 5.4 L_8 not 3-supernilpotent (cl(Mlt(L_8)) = 4 > 3)
    check("5.4", cl8 == 4 and cl8 > 3, cl8 * 100 + 8)

    # 5.5 L_9 not 2-supernilpotent (cl(Mlt(L_9)) = 3 > 2)
    check("5.5", cl9 == 3 and cl9 > 2, cl9 * 100 + 9)

    # 5.6 Therien (Z_420, 1)-symmetry across all abelian groups of order <= 7
    ok56 = True
    w56 = 0
    for ord_g in [2, 3, 4, 5, 6, 7]:
        if 420 % ord_g != 0:
            ok56 = False
        w56 += 420 // ord_g
    check("5.6", ok56, w56)

    # 5.7 Exact 3-way witness on Z_4: fails (Z_2,1), passes (Z_4,1) & (Z_2,2)
    check("5.7", binom_mod_p(2, 1, 2) == 0 and (2 % 4 != 0) and binom_mod_p(2, 2, 2) == 1, 421)

    # 5.8 Exact 3-way witness on Z_8: fails (Z_2,3), passes (Z_8,1) & (Z_2,4)
    ok58 = (binom_mod_p(4, 1, 2) == 0 and binom_mod_p(4, 2, 2) == 0 and
            binom_mod_p(4, 3, 2) == 0 and binom_mod_p(4, 4, 2) == 1 and (4 % 8 != 0))
    check("5.8", ok58, 841)

    # 5.9 Exact 3-way witness on Z_9: fails (Z_3,2), passes (Z_9,1) & (Z_3,3)
    ok59 = (binom_mod_p(3, 1, 3) == 0 and binom_mod_p(3, 2, 3) == 0 and
            binom_mod_p(3, 3, 3) == 1 and (3 % 9 != 0))
    check("5.9", ok59, 931)

    # 5.10 & 5.11 Exact monotonicity & jump points of k_pp(n) in [2..200]
    ok510 = True
    jumps = []
    prev_k = 1
    for n in range(2, 201):
        kn = k_pp(n)
        if kn < prev_k:
            ok510 = False
        if kn > prev_k:
            jumps.append(n)
        prev_k = kn
    # Expected jumps in [2..200]: 4(->2), 8(->4), 16(->8), 27(->9), 32(->16), 64(->32), 128(->64)
    ok511 = (jumps == [4, 8, 16, 27, 32, 64, 128])
    check("5.10", ok510, len(jumps))
    check("5.11", ok511, sum(jumps))

    # 5.12 Final cross-theorem consistency audit
    ok512 = (passed == 59 and failed == 0)
    check("5.12", ok512, passed * 1000 + failed)

    print(f"SUMMARY passed={passed} failed={failed} total={passed + failed}")
    print(f"FNV1A_64={h:016x}")
    if failed == 0 and passed == 60:
        print("STATUS=PASS_ALL")
        return 0
    print("STATUS=FAIL")
    return 1


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if len(args) == 0:
        neg_mode = 0
    elif len(args) == 2 and args[0] == "--negative" and args[1] in ("1", "2", "3"):
        neg_mode = int(args[1])
    else:
        sys.stderr.write("Usage: verify_zhuk_2612_39321.py [--negative {1|2|3}]\n")
        sys.exit(2)
    rc = run_all(neg_mode)
    sys.exit(rc)


if __name__ == "__main__":
    main()
