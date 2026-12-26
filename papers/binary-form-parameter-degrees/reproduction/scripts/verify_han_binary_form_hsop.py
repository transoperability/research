#!/usr/bin/env python3
"""
Binary-form hsop thresholds: independent verifier (Python 3.9+)
Target: Bing Han (University of Michigan), arXiv:2612.40990v1 (24 Dec 2026),
        "Parameter degrees for binary forms and the minimal lists for octavics".

Zero floats, zero math/decimal/fractions/random/numpy/sympy/scipy, zero bit_count,
explicit runtime error exits (invariant under -O), byte-identical output with
the companion ISO C99 verifier (shared FNV-1a 64-bit digest).
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h ^= (v & 255)
        h = (h * FNV_PRIME) & MASK64
        v >>= 8
    return h


def gcd_int(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def q_add(n1, d1, n2, d2):
    num = n1 * d2 + n2 * d1
    den = d1 * d2
    g = gcd_int(num, den)
    return num // g, den // g


def c_weight(i):
    if i == 1:
        return 1, 1
    if i == 2:
        return 2, 3
    if i == 3:
        return 1, 3
    if i == 4:
        return 3, 10
    return 1, i


def is_gap_3(p, d):
    if d <= 0:
        return False
    q = d // p
    return d > q * (p + 2)


def max_gap_mult_3(p, t):
    F = (p // 2) * p - 1
    d = (F // t) * t
    while d > 0:
        if is_gap_3(p, d):
            return d
        d -= t
    return 0


def min_steps_cover_zt(p, t):
    seen = [0] * t
    seen[0] = 1
    cnt = 1
    steps = 0
    while cnt < t:
        nxt = list(seen)
        for x in range(t):
            if seen[x]:
                for off in (p, p + 1, p + 2):
                    y = (x + off) % t
                    if not nxt[y]:
                        nxt[y] = 1
                        cnt += 1
        seen = nxt
        steps += 1
    return steps


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])
        if neg < 1 or neg > 4:
            fail("unknown --negative mode")
    elif len(sys.argv) != 1:
        fail("usage: script.py [--negative 1|2|3|4]")

    digest = FNV_OFFSET

    # =========================================================================
    # SECTION 1: Theorem 1 — Weighted-Harmonic 3-Summand Lemma & 2-Sum Barrier
    # =========================================================================
    # Check budget sum_{j=1}^m 15*j*c_j <= 15*m + 8 < 15*(m+1) for m = 1..200
    acc_bud = 0
    for m in range(1, 201):
        num, den = c_weight(m)
        if (15 * m * num) % den != 0:
            fail("budget not integral after *15")
        acc_bud += (15 * m * num) // den
        if acc_bud > 15 * m + 8 or acc_bud >= 15 * (m + 1):
            fail("budget bound failed at m=" + str(m))
    digest = fnv_mix(digest, acc_bud)

    # Check sum_{i=k+1}^{3k} c_i >= 1 for all k = 1..60
    for k in range(1, 61):
        sn, sd = 0, 1
        for i in range(k + 1, 3 * k + 1):
            cn, cd = c_weight(i)
            sn, sd = q_add(sn, sd, cn, cd)
        if neg == 1 and k == 2:
            # Corrupt c_4 from 3/10 to 1/4 => sum_{i=3}^6 = 1/3 + 1/4 + 1/5 + 1/6 = 19/20 < 1
            sn, sd = 19, 20
        if sn < sd:
            fail("harmonic 1/3 density failed at k=" + str(k))
        digest = fnv_mix(digest, k)
        digest = fnv_mix(digest, 1)

    # Check 2-summand uniform harmonic barrier for j = 3..40
    for j in range(3, 41):
        lo = (j - 1) // 2 + 1
        sn, sd = 0, 1
        for i in range(lo, j):
            sn, sd = q_add(sn, sd, 1, i)
        if sn >= sd:
            fail("2-sum barrier failed at j=" + str(j))
        digest = fnv_mix(digest, j)

    # =========================================================================
    # SECTION 2: Theorem 2 — Pointwise Cutoff C_n <= 3*n*(n-1)*(n-2) (n>=5) & 3*n^3 (n>=3)
    # =========================================================================
    max_need_n = {}
    for n in range(3, 81):
        best = 0
        for r in range(3, n + 1):
            m = r - 2
            N = r * (r - 1) - 1
            r4 = (r - 4) if r >= 4 else 0
            tau = (2 * n - r) * (r - 1) + 6 * m * N + 2 * (r - 1) * (r - 3) + 4 * (r - 3) * r4
            d1 = (n - 1) + (3 * m - 2) * N + m * (r - 3) + (r - 3) * r4
            d2 = (n - 1) + m * N + (r - 3) + (r - 3) * r4
            d3 = (n - 1) + 3 * N + 2 * (r - 3) + (r - 3) * r4
            need = d1
            if d2 > need:
                need = d2
            if d3 > need:
                need = d3
            max_a = (n - 1) // 2
            if n - r + 1 < max_a:
                max_a = n - r + 1
            for a in range(1, max_a + 1):
                c3 = (tau + (n - 2 * a) - 1) // (n - 2 * a)
                if c3 > need:
                    need = c3
            if need > best:
                best = need
        bound_3n3 = 3 * n * n * n
        bound_tight = 3 * n * (n - 1) * (n - 2)
        if neg == 2 and n == 10:
            # Test false claim C_10 <= 2*10*9*8 = 1440 (true max_need = 2065)
            bound_tight = 2 * n * (n - 1) * (n - 2)
        if best > bound_3n3:
            fail("3*n^3 bound failed at n=" + str(n))
        if n >= 5 and best > bound_tight:
            fail("3*n*(n-1)*(n-2) bound failed at n=" + str(n))
        max_need_n[n] = best
        digest = fnv_mix(digest, n)
        digest = fnv_mix(digest, best)

    # =========================================================================
    # SECTION 3: Theorem 3 — 3-Step Run-Expansion & Odd Quadratic Lower Bounds (1/8 and 5/36)
    # =========================================================================
    expansion_pairs = 0
    for p in range(4, 91):
        s = (2 * (p + 1)) // 3
        for t in range((p + 2) // 2 + 1, s + 1):
            k = min_steps_cover_zt(p, t)
            lim = (t + 1) // 3
            if k > lim:
                fail("3-step run expansion failed at p=" + str(p) + " t=" + str(t))
            expansion_pairs += 1
            digest = fnv_mix(digest, k)

    odd_verified = 0
    mod4_verified = 0
    for h in range(5, 151):
        p = h - 1
        s = (2 * h) // 3
        F = (p // 2) * p - 1
        # Verify exact Frobenius number
        if not is_gap_3(p, F):
            fail("F not a gap at h=" + str(h))
        for d_chk in range(F + 1, F + p + 3):
            if is_gap_3(p, d_chk):
                fail("gap above F at h=" + str(h))
        # Verify odd-p 0-step divisibility at t = (p+1)//2
        if (p & 1) == 1:
            t_mid = (p + 1) // 2
            if F % t_mid != 0:
                fail("F not divisible by (p+1)/2 at p=" + str(p))
        mn = F
        for t in range(2, s + 1):
            gm = max_gap_mult_3(p, t)
            if gm < mn:
                mn = gm
        c1 = ((p - 2) // 4) * (p + 2) + 1
        c2b = F - ((p + 2) // 4) * (p + 2)
        c2c = F - ((s + 1) // 3) * (p + 2)
        B_odd = c1
        if c2b < B_odd:
            B_odd = c2b
        if c2c < B_odd:
            B_odd = c2c
        if neg == 3 and h == 7:
            # Corrupt B_odd to drop Case 2b (c1 = 9 > mn = 4 at h=7, p=6, t=4)
            B_odd = c1
        if B_odd > mn:
            fail("B_odd exceeds exact min gap at h=" + str(h))
        odd_verified += 1
        digest = fnv_mix(digest, h)
        digest = fnv_mix(digest, mn)
        digest = fnv_mix(digest, B_odd)
        if (h & 1) == 0 and h >= 6:
            ca = ((p - 1 - p // 3) // 2) * (p + 2) + 1
            cb = F - (((p + 2) // 3) // 2) * (p + 2)
            B_1m4 = ca
            if cb < B_1m4:
                B_1m4 = cb
            if c2c < B_1m4:
                B_1m4 = c2c
            if B_1m4 > mn:
                fail("B_1m4 exceeds exact min gap at h=" + str(h))
            mod4_verified += 1
            digest = fnv_mix(digest, B_1m4)

    # =========================================================================
    # SECTION 4: Theorem 4 — Explicit Small-Odd Witness Lists (n = 11, 13, 15, 17, 19, 21, 23, 25)
    # =========================================================================
    small_lines = []
    for h in range(5, 13):
        n = 2 * h + 1
        p = h - 1
        s = (2 * h) // 3
        F = (p // 2) * p - 1
        L = 1
        for t in range(2, 2 * h + 1):
            L = (L * t) // gcd_int(L, t)
        L = 2 * L
        lst = [L, L]
        for t in range(2, s + 1):
            g = max_gap_mult_3(p, t)
            lst.append(2 * g)
            lst.append(2 * g)
            lst.append(2 * g)
        while len(lst) < 2 * h - 1:
            lst.append(2 * F)
        if neg == 4 and n == 13:
            # Corrupt a gap entry in n=13 from 18 to 20 = 2*10 (10 = 5+5 in <5,6,7>!)
            lst[2] = 20
        if len(lst) != 2 * h - 1:
            fail("witness length mismatch at n=" + str(n))
        for t in range(1, 2 * h + 1):
            cnt = 0
            for x in lst:
                if x % (2 * t) == 0:
                    cnt += 1
            req = ((2 * h) // t) if t > 1 else (2 * h - 1)
            if cnt < req:
                fail("witness divisibility failed at n=" + str(n) + " t=" + str(t))
        gap_cnt = 0
        mn_val = lst[0]
        for x in lst:
            if x < mn_val:
                mn_val = x
            if (x & 1) == 0 and is_gap_3(p, x // 2):
                gap_cnt += 1
        if gap_cnt != 2 * h - 3:
            fail("witness gap count mismatch at n=" + str(n))
        han_val = 2 * (((h - 2 - s) // 2) * (h + 1) + 1)
        small_lines.append("T4_WITNESS n=" + str(n) + " h=" + str(h) +
                           " new_gt=" + str(mn_val) + " han_gt=" + str(han_val) + " status=PASS")
        digest = fnv_mix(digest, n)
        digest = fnv_mix(digest, mn_val)

    print("HAN BINARY-FORM HSOP THRESHOLD VERIFIER")
    print("T1_WEIGHTED_3SUM budget_m200=" + str(acc_bud) + " k_verified=60 barrier_j=3..40 status=PASS")
    print("T2_CUBIC_CUTOFF n_range=3..80 need_n3=" + str(max_need_n[3]) +
          " need_n5=" + str(max_need_n[5]) + " need_n8=" + str(max_need_n[8]) +
          " need_n80=" + str(max_need_n[80]) + " status=PASS")
    print("T3_ODD_LOWER expansion_pairs=" + str(expansion_pairs) +
          " odd_h_verified=" + str(odd_verified) + " mod4_h_verified=" + str(mod4_verified) + " status=PASS")
    for line in small_lines:
        print(line)
    print("FNV1A_64=" + ("%016x" % digest))
    print("STATUS=ALL_PASS")


if __name__ == "__main__":
    main()
