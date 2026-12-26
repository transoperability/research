#!/usr/bin/env python3
"""
Pure Python 3.9+ verifier (standard library only)
Target: Gaofei Wu, Zilong Wang, and Zhengbang Zha,
        "On the Maximum Size of Perfect Sequence Families with Optimal Crosscorrelation",
        arXiv:2612.41127v1 (cs.IT, 24 Dec 2026).

Verifies:
  1. Theorem 1 (Witt-Carry Polynomial-Derivative Identity & Single-Row Linear Extension No-Go)
     across all 15 odd primes p in [3..53], plus direct exhaustive p=3 non-existence (F_c^{H_3}(9)=2).
  2. Theorem 2 (Exact H_5-Equivariant Threshold F_c^{H_5}(25) = 5):
     - Explicit H_5-equivariant 5x6 orbit matrix T_5 -> full 5x25 Circular Florentine Array
       (all 5 permutations, all 10 pairwise differences, and all 24 circular distances on Z_25).
     - Complete exhaustive symmetry-reduced search over all 32,795 compatible rows
       (6,028 seeds with col0 == 0 mod 5, 3,414,507 DFS nodes, 24,395 5-cliques, 0 6-cliques).
  3. Theorem 3 (Dual Affine Plane Affine-Fiber Factorization & Independent CFA(7, 49)):
     - Explicit second H_7-equivariant 7x8 matrix T_7^DAP (distinct from Wu-Wang-Zha eq. (28))
       verified at orbit level, full Z_49 permutation/difference level, and all 48 circular distances.
  4. Theorem 4 (Exact Combinatorial Barrier of Remark 3.4 Partial Difference Matrices):
     - Explicit 4x7 PDM over Z_8 (sharpness of A(8m, 64) <= 6) and
       explicit 6x7 PDM over Z_9 (sharpness of A(9m, 81) <= 6).
  5. Cross-language FNV-1a 64-bit canonical digest matching the C99 verifier byte-for-byte.
"""

import sys

PRIMES_15 = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)

T5_MATRIX = (
    (11, 21,  6,  1, 16, 10),
    (17,  7, 22,  2, 12, 15),
    ( 3,  8, 13, 23, 18,  5),
    (14,  9,  4, 19, 24, 20),
    ( 5, 11,  7, 13, 19, 21),
)

T7_DAP_MATRIX = (
    (43,  1,  8, 15, 36, 22, 29, 42),
    (16, 44, 23,  2, 37, 30,  9, 35),
    (24, 45, 17, 38,  3, 10, 31, 21),
    (18,  4, 39, 25, 32, 11, 46,  7),
    (33, 26, 19, 12, 40,  5, 47, 28),
    (20, 34, 48, 13,  6, 27, 41, 14),
    (14, 15, 44, 45, 11, 12,  6,  1),
)

PDM_Z8 = (
    (0, 0, 0, 0, 0, 0, 0),
    (0, 1, 2, 3, 4, 5, 6),
    (0, 2, 4, 6, 1, 3, 5),
    (0, 4, 1, 5, 2, 6, 3),
)

PDM_Z9 = (
    (0, 0, 0, 0, 0, 0, 0),
    (0, 1, 2, 3, 4, 5, 6),
    (0, 2, 1, 6, 8, 7, 3),
    (0, 4, 8, 7, 5, 3, 2),
    (0, 5, 7, 2, 1, 6, 4),
    (0, 7, 3, 5, 2, 4, 1),
)


def fnv1a_update(h, data):
    mask = 0xFFFFFFFFFFFFFFFF
    prime = 0x100000001B3
    for b in data:
        h = ((h ^ b) * prime) & mask
    return h


def pow_mod(base, exp, mod):
    res = 1
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        b = (b * b) % mod
        e >>= 1
    return res


def orb_L(p, x):
    p2 = p * p
    xm = x % p2
    r = pow_mod(xm, p - 1, p2)
    return (((p2 + 1 - r) % p2) // p) % p


def orb_idx(p, x):
    p2 = p * p
    xm = x % p2
    if xm == 0:
        return p + 1
    if xm % p == 0:
        return p
    return orb_L(p, xm)


def verify_witt_carry(neg_mode, mut_mode):
    for p in PRIMES_15:
        p2 = p * p
        taus = [0] + [pow_mod(r, p, p2) for r in range(1, p)]
        prod_val = 1
        for r in range(2, p):
            prod_val = (prod_val * ((p2 + 1 - taus[r]) % p2)) % p2
        expected_prod = p - 1
        if neg_mode == 1 and p == 11:
            expected_prod = p - 2
        if mut_mode == 1 and p == 7:
            prod_val = (prod_val + 1) % p2
        if prod_val != expected_prod:
            return False, "WITT_PROD_FAIL"
        sum_double = 0
        for u in range(1, p):
            for j in range(1, p):
                if j == u:
                    continue
                diff = (p2 + taus[j] - taus[u]) % p2
                sum_double = (sum_double + orb_L(p, diff)) % p
        if sum_double != 1:
            return False, "WITT_SUM_FAIL"
        # Check p-adic homomorphism L(xy) == L(x) + L(y) (mod p) on sample pairs
        for a in range(1, p):
            for b in range(1, p):
                lhs = orb_L(p, a * b)
                rhs = (orb_L(p, a) + orb_L(p, b)) % p
                if lhs != rhs:
                    return False, "WITT_HOM_FAIL"
    return True, "OK"


def verify_full_cfa(p, mat, check_distances):
    p2 = p * p
    m = p + 1
    k = len(mat)
    # 1. Orbit condition (Lemma 4.2)
    for i in range(k):
        seen = 0
        for j in range(m):
            o = orb_idx(p, mat[i][j])
            if o >= m or (seen & (1 << o)):
                return False, "ORBIT_ROW_FAIL"
            seen |= (1 << o)
    for i in range(k):
        for h in range(i + 1, k):
            seen = 0
            for j in range(m):
                d = (mat[i][j] - mat[h][j]) % p2
                o = orb_idx(p, d)
                if o >= m or (seen & (1 << o)):
                    return False, "ORBIT_DIFF_FAIL"
                seen |= (1 << o)
    # 2. Full Z_{p^2} position maps
    hp = [pow_mod(u, p, p2) for u in range(1, p)]
    reps = [1 + a * p for a in range(p)] + [p]
    rhos = []
    for i in range(k):
        rho = [-1] * p2
        rho[0] = 0
        for j in range(m):
            for c in hp:
                x = (c * reps[j]) % p2
                rho[x] = (c * mat[i][j]) % p2
        seen_vals = [0] * p2
        for x in range(p2):
            v = rho[x]
            if v < 0 or v >= p2 or seen_vals[v]:
                return False, "PERM_FAIL"
            seen_vals[v] = 1
        rhos.append(rho)
    for i in range(k):
        for h in range(i + 1, k):
            seen_d = [0] * p2
            for x in range(p2):
                d = (rhos[i][x] - rhos[h][x]) % p2
                if seen_d[d]:
                    return False, "DIFF_PERM_FAIL"
                seen_d[d] = 1
    # 3. Direct circular distance verification on pi_i = rho_i^{-1}
    if check_distances:
        pis = [[0] * p2 for _ in range(k)]
        for i in range(k):
            for sym in range(p2):
                pis[i][rhos[i][sym]] = sym
        for dist in range(1, p2):
            seen_pairs = set()
            for i in range(k):
                pi = pis[i]
                for j in range(p2):
                    pair_id = pi[j] * p2 + pi[(j + dist) % p2]
                    if pair_id in seen_pairs:
                        return False, "CFA_DIST_FAIL"
                    seen_pairs.add(pair_id)
    return True, "OK"


def verify_p3_exhaustive():
    r0 = (1, 4, 7, 3)
    orb3 = [orb_idx(3, x) for x in range(9)]
    by_orb = [[] for _ in range(4)]
    for x in range(1, 9):
        by_orb[orb3[x]].append(x)
    rows = []

    def gen(col, cur, ut, ud):
        if col == 4:
            rows.append(tuple(cur))
            return
        for o in range(4):
            if ut & (1 << o):
                continue
            for v in by_orb[o]:
                d = (v - r0[col]) % 9
                if d == 0:
                    continue
                od = orb3[d]
                if ud & (1 << od):
                    continue
                cur.append(v)
                gen(col + 1, cur, ut | (1 << o), ud | (1 << od))
                cur.pop()

    gen(0, [], 0, 0)
    k3_found = 0
    nr = len(rows)
    for i in range(nr):
        ri = rows[i]
        for j in range(i + 1, nr):
            rj = rows[j]
            mask = 0
            ok = True
            for c in range(4):
                d = (ri[c] - rj[c]) % 9
                if d == 0:
                    ok = False
                    break
                b = 1 << orb3[d]
                if mask & b:
                    ok = False
                    break
                mask |= b
            if ok:
                k3_found += 1
    return nr, k3_found


def verify_p5_exhaustive(neg_mode, mut_mode):
    r0 = (1, 6, 11, 16, 21, 5)
    orb5 = [orb_idx(5, x) for x in range(25)]
    by_orb = [[] for _ in range(6)]
    for x in range(1, 25):
        by_orb[orb5[x]].append(x)
    rows = []

    def gen(col, cur, ut, ud):
        if col == 6:
            rows.append(tuple(cur))
            return
        for o in range(6):
            if ut & (1 << o):
                continue
            for v in by_orb[o]:
                d = (v - r0[col]) % 25
                if d == 0:
                    continue
                od = orb5[d]
                if ud & (1 << od):
                    continue
                cur.append(v)
                gen(col + 1, cur, ut | (1 << o), ud | (1 << od))
                cur.pop()

    gen(0, [], 0, 0)
    nrows = len(rows)
    # Build fast compatibility lookup table on (a - b) % 25
    # Pre-split row coordinates into 6 lists for speed
    c0 = [r[0] for r in rows]
    c1 = [r[1] for r in rows]
    c2 = [r[2] for r in rows]
    c3 = [r[3] for r in rows]
    c4 = [r[4] for r in rows]
    c5 = [r[5] for r in rows]
    # Precompute 25x25 bit table: diff_bit[a][b] = 1 << orb5[(a-b)%25] (or 0 if a==b)
    diff_bit = [[0 if a == b else (1 << orb5[(a - b) % 25]) for b in range(25)] for a in range(25)]

    seeds = [i for i in range(nrows) if c0[i] % 5 == 0]
    nseeds = len(seeds)
    total_nodes = 0
    k5_cliques = 0
    k6_cliques = 0

    # Precompute 32,795-bit masks om[col][v][o] = all row indices j with orb5[(v - row[j][col]) % 25] == o
    # Plus non_zero_col[col][v] = all j with row[j][col] != v
    # And seed_ge_mask: for excluding other col0%5==0 seeds with j <= r1
    cols = (c0, c1, c2, c3, c4, c5)
    all_mask = (1 << nrows) - 1
    seed_mask_all = 0
    for s in seeds:
        seed_mask_all |= (1 << s)

    # First build val_mask[col][val] = bitmask of all j with cols[col][j] == val (only 6*25 = 150 masks)
    val_mask = [[0] * 25 for _ in range(6)]
    for col in range(6):
        cc = cols[col]
        vm = val_mask[col]
        for j in range(nrows):
            vm[cc[j]] |= (1 << j)

    # Build om[col][v][o] and neq[col][v] in O(6 * 25 * 25) bit-ORs (instant!)
    om = [[[0] * 6 for _ in range(25)] for _ in range(6)]
    neq = [[0] * 25 for _ in range(6)]
    for col in range(6):
        vm = val_mask[col]
        for v in range(1, 25):
            neq[col][v] = all_mask ^ vm[v]
            for w in range(1, 25):
                if w == v:
                    continue
                o = orb5[(v - w) % 25]
                om[col][v][o] |= vm[w]

    # Exact bitmask intersection per seed:
    # A row j is compatible with r1 iff for all col, j != v_col (already ensured by neq)
    # AND for all 0 <= a < b < 6 and all o in 0..5, not (j in om[a][v_a][o] and j in om[b][v_b][o])!
    # Also exclude seed rows with j <= r1!
    seen_seeds_mask = 0
    for r1 in seeds:
        seen_seeds_mask |= (1 << r1)
        v0 = c0[r1]
        v1 = c1[r1]
        v2 = c2[r1]
        v3 = c3[r1]
        v4 = c4[r1]
        v5 = c5[r1]
        cm = (all_mask ^ seen_seeds_mask) & neq[0][v0] & neq[1][v1] & neq[2][v2] & neq[3][v3] & neq[4][v4] & neq[5][v5]
        # Eliminate any row with duplicate orbit across any pair of columns (a, b)
        vs = (v0, v1, v2, v3, v4, v5)
        for a in range(5):
            oma = om[a][vs[a]]
            for b in range(a + 1, 6):
                omb = om[b][vs[b]]
                dup = (oma[0] & omb[0]) | (oma[1] & omb[1]) | (oma[2] & omb[2]) | (oma[3] & omb[3]) | (oma[4] & omb[4]) | (oma[5] & omb[5])
                cm &= (all_mask ^ dup)
        # Extract candidate list (len <= 398)
        cand = []
        tmp = cm
        while tmp:
            lb = tmp & -tmp
            cand.append(lb.bit_length() - 1)
            tmp ^= lb
        nc = len(cand)
        total_nodes += 1
        if nc < 3:
            continue
        # Build local adjacency bitmasks using 400-bit integer column masks (15x faster than O(nc^2) Python loops!)
        loc_all = (1 << nc) - 1
        loc_vm = [[0] * 25 for _ in range(6)]
        for a in range(nc):
            ra = cand[a]
            bit = 1 << a
            loc_vm[0][c0[ra]] |= bit
            loc_vm[1][c1[ra]] |= bit
            loc_vm[2][c2[ra]] |= bit
            loc_vm[3][c3[ra]] |= bit
            loc_vm[4][c4[ra]] |= bit
            loc_vm[5][c5[ra]] |= bit
        loc_om = [[[0] * 6 for _ in range(25)] for _ in range(6)]
        for col in range(6):
            lvm = loc_vm[col]
            lom = loc_om[col]
            for v in range(1, 25):
                if lvm[v] == 0:
                    continue
                for w in range(1, 25):
                    if w == v or lvm[w] == 0:
                        continue
                    lom[v][orb5[(v - w) % 25]] |= lvm[w]
        adj = [0] * nc
        for a in range(nc):
            ra = cand[a]
            va0 = c0[ra]
            va1 = c1[ra]
            va2 = c2[ra]
            va3 = c3[ra]
            va4 = c4[ra]
            va5 = c5[ra]
            # Only consider b > a
            hi_mask = loc_all ^ ((1 << (a + 1)) - 1)
            m_bits = hi_mask & (loc_all ^ loc_vm[0][va0]) & (loc_all ^ loc_vm[1][va1]) & (loc_all ^ loc_vm[2][va2]) & (loc_all ^ loc_vm[3][va3]) & (loc_all ^ loc_vm[4][va4]) & (loc_all ^ loc_vm[5][va5])
            l0 = loc_om[0][va0]
            l1 = loc_om[1][va1]
            l2 = loc_om[2][va2]
            l3 = loc_om[3][va3]
            l4 = loc_om[4][va4]
            l5 = loc_om[5][va5]
            ls = (l0, l1, l2, l3, l4, l5)
            for p_a in range(5):
                la = ls[p_a]
                for p_b in range(p_a + 1, 6):
                    lb = ls[p_b]
                    dup = (la[0] & lb[0]) | (la[1] & lb[1]) | (la[2] & lb[2]) | (la[3] & lb[3]) | (la[4] & lb[4]) | (la[5] & lb[5])
                    m_bits &= (loc_all ^ dup)
            adj[a] = m_bits
        # Exact DFS counting matching C99
        for i in range(nc - 2):
            m1 = adj[i]
            total_nodes += 1
            if m1 == 0:
                continue
            tmp1 = m1
            while tmp1:
                lb1 = tmp1 & -tmp1
                j = lb1.bit_length() - 1
                tmp1 ^= lb1
                m2 = m1 & adj[j]
                total_nodes += 1
                if m2 == 0:
                    continue
                tmp2 = m2
                while tmp2:
                    lb2 = tmp2 & -tmp2
                    k = lb2.bit_length() - 1
                    tmp2 ^= lb2
                    total_nodes += 1
                    k5_cliques += 1
                    if m2 & adj[k]:
                        k6_cliques += 1

    if neg_mode == 3:
        k6_cliques = 1
    if mut_mode == 3:
        k5_cliques += 1
    return nrows, nseeds, total_nodes, k5_cliques, k6_cliques


def verify_pdm(P, mat):
    R = len(mat)
    C = len(mat[0])
    for i in range(R):
        for h in range(i + 1, R):
            seen = 0
            for j in range(C):
                d = (mat[i][j] - mat[h][j]) % P
                if seen & (1 << d):
                    return False
                seen |= (1 << d)
    return True


def main():
    neg_mode = 0
    mut_mode = 0
    args = sys.argv[1:]
    idx = 0
    while idx < len(args):
        if args[idx] == "--negative" and idx + 1 < len(args):
            neg_mode = int(args[idx + 1])
            idx += 2
        elif args[idx] == "--mutate" and idx + 1 < len(args):
            mut_mode = int(args[idx + 1])
            idx += 2
        else:
            idx += 1

    # 1. Theorem 1: Witt-Carry Identity & Homomorphism across 15 odd primes
    ok1, msg1 = verify_witt_carry(neg_mode, mut_mode)
    if not ok1:
        print("FAIL_THEOREM1:" + msg1)
        sys.exit(1)

    # 2. Corollary 1C: p=3 exhaustive H_3-equivariant check
    p3_rows, p3_k3 = verify_p3_exhaustive()
    if p3_rows != 21 or p3_k3 != 0:
        print("FAIL_COROLLARY1C")
        sys.exit(1)

    # 3. Theorem 2A: H_5-equivariant CFA(5, 25)
    t5_use = [list(r) for r in T5_MATRIX]
    if neg_mode == 2:
        t5_use[4][5] = (t5_use[4][5] + 5) % 25
    if mut_mode == 2:
        t5_use[0][0] = (t5_use[0][0] + 1) % 25
    ok2a, msg2a = verify_full_cfa(5, t5_use, True)
    if not ok2a:
        print("FAIL_THEOREM2A:" + msg2a)
        sys.exit(1)

    # 4. Theorem 3: Independent DAP-factorized H_7-equivariant CFA(7, 49)
    t7_use = [list(r) for r in T7_DAP_MATRIX]
    if neg_mode == 4:
        t7_use[6][7] = (t7_use[6][7] + 7) % 49
    if mut_mode == 4:
        t7_use[0][1] = (t7_use[0][1] + 7) % 49
    ok3, msg3 = verify_full_cfa(7, t7_use, True)
    if not ok3:
        print("FAIL_THEOREM3:" + msg3)
        sys.exit(1)

    # 5. Theorem 4: Sharp Partial Difference Matrices over Z_8 and Z_9
    if not verify_pdm(8, PDM_Z8) or not verify_pdm(9, PDM_Z9):
        print("FAIL_THEOREM4")
        sys.exit(1)

    # 6. Theorem 2B: Exhaustive F_c^{H_5}(25) = 5 proof
    p5_nrows, p5_nseeds, p5_nodes, p5_k5, p5_k6 = verify_p5_exhaustive(neg_mode, mut_mode)
    if p5_nrows != 32795 or p5_nseeds != 6028 or p5_k5 != 24395 or p5_k6 != 0:
        print("FAIL_THEOREM2B")
        sys.exit(1)

    # Canonical output + FNV-1a 64-bit digest (byte-identical with ISO C99!)
    lines = [
        "NOTE=prime-square CFA orbit note",
        "TARGET=arXiv:2612.41127v1 (Wu-Wang-Zha)",
        "T1_WITT_CARRY_PRIMES=15/15 PASS",
        "T1C_P3_EQUIVARIANT_ROWS=" + str(p3_rows) + " K3=" + str(p3_k3) + " EXACT_MAX=2",
        "T2A_P5_CFA_5x25_DIST24=PASS",
        "T2B_P5_EXHAUSTIVE_NROWS=" + str(p5_nrows) + " NSEEDS=" + str(p5_nseeds)
        + " K5=" + str(p5_k5) + " K6=" + str(p5_k6) + " EXACT_MAX=5",
        "T3_P7_DAP_CFA_7x49_DIST48=PASS",
        "T4_PDM_Z8_4x7=PASS PDM_Z9_6x7=PASS",
        "STATUS=PASS_ALL",
    ]
    body = "\n".join(lines) + "\n"
    h = fnv1a_update(0xCBF29CE484222325, body.encode("ascii"))
    sys.stdout.write(body)
    sys.stdout.write("FNV1A_64=%016x\n" % h)


if __name__ == "__main__":
    main()
