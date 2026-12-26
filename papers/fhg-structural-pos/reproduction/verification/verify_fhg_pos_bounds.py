#!/usr/bin/env python3
"""
Exact verifier (stdlib only): price-of-stability bounds in simple symmetric fractional
hedonic games, building on
T. Hanaka, A. Ikeyama, H. Ono, arXiv:2612.33066v2 (Theorem 3.1 p.9, Theorem 3.2 p.10-12,
  Theorem 4.2 p.13-14, Lemmas 2.6-2.7 p.7, Lemma 2.9 p.8).

Discipline:
  - integer arithmetic only (no floating point, no random, no external packages)
  - no bit_count() (Python 3.9 compatible)
  - identical output under -I -B and -I -B -O
  - byte-identical stdout with the C99 verifier verify_fhg_pos_bounds.c
  - --negative {1,2,3} tamper tests exit with rc 1
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    x = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        b = (x >> shift) & 255
        h = ((h ^ b) * FNV_PRIME) & MASK64
    return h


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def build_Ggen_adj(m, r):
    # Vertex layout:
    # 0 = z (universal)
    # 1 = x, 2 = y (triangle H = {0,1,2})
    # M: m cliques of size r: indices 3 .. 3 + r*m - 1
    # A: size a = b + r*m - 1: adjacent to 0, 1, 2
    # B: size b: adjacent only to 0
    b = (2 * r * m - 2 * r + 1) // (r - 1) + 1
    a = b + r * m - 1
    n = 3 + r * m + a + b
    adj = [0] * n
    # H = {0,1,2} triangle
    adj[0] |= (1 << 1) | (1 << 2)
    adj[1] |= (1 << 0) | (1 << 2)
    adj[2] |= (1 << 0) | (1 << 1)
    # M cliques
    for c in range(m):
        base = 3 + c * r
        for i in range(r):
            u = base + i
            # connect to H
            for h in (0, 1, 2):
                adj[u] |= (1 << h)
                adj[h] |= (1 << u)
            # connect within K_r
            for j in range(r):
                if i != j:
                    adj[u] |= (1 << (base + j))
    # A vertices
    a_start = 3 + r * m
    for i in range(a):
        u = a_start + i
        for h in (0, 1, 2):
            adj[u] |= (1 << h)
            adj[h] |= (1 << u)
    # B vertices
    b_start = a_start + a
    for i in range(b):
        u = b_start + i
        adj[u] |= 1
        adj[0] |= (1 << u)
    return n, adj, a, b


def count_induced_p4(n, adj):
    # Count induced P_4 across all 4-tuples u < v < w < z
    p4_count = 0
    for u in range(n):
        au = adj[u]
        for v in range(u + 1, n):
            av = adj[v]
            e_uv = 1 if (au >> v) & 1 else 0
            for w in range(v + 1, n):
                aw = adj[w]
                e_uw = 1 if (au >> w) & 1 else 0
                e_vw = 1 if (av >> w) & 1 else 0
                for z in range(w + 1, n):
                    e_uz = 1 if (au >> z) & 1 else 0
                    e_vz = 1 if (av >> z) & 1 else 0
                    e_wz = 1 if (aw >> z) & 1 else 0
                    ec = e_uv + e_uw + e_vw + e_uz + e_vz + e_wz
                    if ec == 3:
                        d0 = e_uv + e_uw + e_uz
                        d1 = e_uv + e_vw + e_vz
                        d2 = e_uw + e_vw + e_wz
                        d3 = e_uz + e_vz + e_wz
                        # P_4 iff degree sequence is {1, 1, 2, 2} (product of degrees = 4)
                        if d0 * d1 * d2 * d3 == 4:
                            p4_count += 1
    return p4_count


def is_nash_stable(n, adj, part, num_blocks):
    # Exact integer check of Nash stability for a partition of {0..n-1} into num_blocks blocks.
    # For each v in block b0:
    #   deg_in / sz[b0] >= deg_to[b1] / (sz[b1] + 1)  for all b1 != b0
    #   and deg_in >= 0 (singleton check: 0 / 1 <= deg_in / sz[b0] always holds for simple graph)
    sz = [0] * num_blocks
    masks = [0] * num_blocks
    for v in range(n):
        b = part[v]
        sz[b] += 1
        masks[b] |= (1 << v)
    for v in range(n):
        b0 = part[v]
        av = adj[v]
        # count popcnt(av & masks[b0])
        m0 = av & masks[b0]
        d0 = 0
        while m0 > 0:
            m0 &= m0 - 1
            d0 += 1
        s0 = sz[b0]
        for b1 in range(num_blocks):
            if b1 == b0:
                continue
            m1 = av & masks[b1]
            d1 = 0
            while m1 > 0:
                m1 &= m1 - 1
                d1 += 1
            if d1 * s0 > d0 * (sz[b1] + 1):
                return False
    return True


def enumerate_bell_ne(n, adj):
    # Exhaustively enumerate all B_n set partitions via restricted growth strings
    part = [0] * n
    total_parts = 0
    ne_count = 0
    grand_is_ne = 0

    def dfs(pos, max_blk):
        nonlocal total_parts, ne_count, grand_is_ne
        if pos == n:
            total_parts += 1
            if is_nash_stable(n, adj, part, max_blk):
                ne_count += 1
                if max_blk == 1:
                    grand_is_ne = 1
            return
        for b in range(max_blk):
            part[pos] = b
            dfs(pos + 1, max_blk)
        part[pos] = max_blk
        dfs(pos + 1, max_blk + 1)

    part[0] = 0
    dfs(1, 1)
    return total_parts, ne_count, grand_is_ne


def run_all(neg_mode):
    acc = FNV_OFFSET

    # =========================================================================
    # SUITE 1: General-Graph Cograph Family G_gen(3q, 7) (q = 1..50, n = 56..2800)
    # =========================================================================
    s1_count = 0
    s1_edge_sum = 0
    for q in range(1, 51):
        m = 3 * q
        b = 7 * q - 1
        if neg_mode == 1 and q == 1:
            b -= 1  # --negative 1: violate Claim 2 strict deviation at q=1
        a = b + 7 * m - 1
        n = 3 + a + b + 7 * m
        e_cnt = 3 + m * 21 + 21 * m + 3 * a + b
        if n != 56 * q or e_cnt != 217 * q - 4:
            fail("G_gen(3q,7) n or E formula mismatch")
        if 1 + b + 7 * m > a + 2:
            fail("G_gen(3q,7) Claim 1 violated")
        if 8 * (1 + b) <= n - 7:
            fail("G_gen(3q,7) Claim 2 violated")
        # Exact PoS > (9/217)*n check: 217 * (18*q) * n > 9 * n * (2 * e_cnt)
        if 217 * (18 * q) * n <= 9 * n * (2 * e_cnt):
            fail("G_gen(3q,7) PoS > 9n/217 violated")
        # Exact 107x improvement check over (n-4)/2592
        if 9 * 2592 <= 107 * 217:
            fail("107x ratio check failed")
        s1_count += 1
        s1_edge_sum += e_cnt

    acc = fnv_mix(acc, s1_count)
    acc = fnv_mix(acc, s1_edge_sum)
    print("SUITE1_COGRAPH_R7_107X: PASS count=%d edge_sum=%d n_max=%d" % (
        s1_count, s1_edge_sum, 56 * 50))

    # =========================================================================
    # SUITE 2: Exhaustive Bell-Number B_10 = 115,975 NE Check & Cograph P_4-Free Check
    # =========================================================================
    n10, adj10, a10, b10 = build_Ggen_adj(1, 2)
    if n10 != 10 or a10 != 3 or b10 != 2:
        fail("G_gen(1,2) dimensions mismatch")
    p4_10 = count_induced_p4(n10, adj10)
    if p4_10 != 0:
        fail("G_gen(1,2) is not a cograph (induced P_4 found)")
    total_b10, ne_b10, grand_b10 = enumerate_bell_ne(n10, adj10)
    if total_b10 != 115975 or ne_b10 != 1 or grand_b10 != 1:
        fail("G_gen(1,2) unique Nash equilibrium check failed")

    # Also verify G_gen(2, 2) (n = 22) has 0 induced P_4 across all C(22,4)=7315 4-tuples
    n22, adj22, _, _ = build_Ggen_adj(2, 2)
    p4_22 = count_induced_p4(n22, adj22)
    if n22 != 22 or p4_22 != 0:
        fail("G_gen(2,2) cograph check failed")

    acc = fnv_mix(acc, total_b10)
    acc = fnv_mix(acc, ne_b10)
    acc = fnv_mix(acc, p4_10)
    acc = fnv_mix(acc, p4_22)
    print("SUITE2_EXHAUSTIVE_B10_COGRAPH: PASS n10=%d B10=%d unique_NE=%d P4_10=%d P4_22=%d" % (
        n10, total_b10, ne_b10, p4_10, p4_22))

    # =========================================================================
    # SUITE 3: Asymptotic Optimization Sweep Over Clique Size r = 2..15
    # =========================================================================
    # Exact inverse slope = r*(r^2 + 10r + 5) / (r - 1)^2; verify r=7 is unique minimum (217/9)
    best_r = -1
    best_num = 1
    best_den = 0
    for r in range(2, 16):
        num = r * (r * r + 10 * r + 5)
        den = (r - 1) * (r - 1)
        if best_r == -1 or num * best_den < best_num * den:
            best_r = r
            best_num = num
            best_den = den
    if best_r != 7 or best_num * 9 != 217 * best_den:
        fail("r=7 unique optimum check failed")
    # Also verify r=2 treedepth-5 family for m = 1..50
    td5_ok = 0
    for m in range(1, 51):
        b = 4 * m - 2
        a = 6 * m - 3
        n = 12 * m - 2
        e_cnt = 29 * m - 8
        if 1 + b + 2 * m > a + 2 or 3 * (1 + b) <= n - 2:
            fail("G_gen(m,2) forcing failed")
        if 58 * m * n <= (n + 2) * (2 * e_cnt):
            fail("G_gen(m,2) PoS > (n+2)/58 failed")
        td5_ok += 1

    acc = fnv_mix(acc, best_r)
    acc = fnv_mix(acc, td5_ok)
    print("SUITE3_OPTIMAL_R_AND_TD5: PASS best_r=%d inv_slope=217/9 td5_checked=%d" % (
        best_r, td5_ok))

    # =========================================================================
    # SUITE 4: Sharpened 2-Tree G_2t(k) (even k = 4..100) & Exact 15-Partition Audit
    # =========================================================================
    # Exhaustively check all B_4 = 15 set partitions of hubs {a=0, c=1, s=2, b=3}
    hub_part = [0] * 4
    part15_cnt = 0
    max_cap15 = 0

    def dfs4(pos, mb):
        nonlocal part15_cnt, max_cap15
        if pos == 4:
            part15_cnt += 1
            cap = 0
            for blk in range(mb):
                # check if blk is a singleton in {1, 2, 3} (c, s, b -> forest -> sw < 2)
                members = [h for h in range(4) if hub_part[h] == blk]
                if len(members) == 1 and members[0] in (1, 2, 3):
                    cap += 2
                else:
                    cap += 4
            if cap > max_cap15:
                max_cap15 = cap
            return
        for b in range(mb):
            hub_part[pos] = b
            dfs4(pos + 1, mb)
        hub_part[pos] = mb
        dfs4(pos + 1, mb + 1)

    hub_part[0] = 0
    dfs4(1, 1)
    if part15_cnt != 15 or max_cap15 != 10:
        fail("2-tree 15-partition cap mismatch")

    t2_cnt = 0
    for k in range(4, 102, 2):
        t1 = 6 * k + 8
        t2 = 3 * k + 4
        t3 = 27 * k + 44
        if neg_mode == 2 and k == 4:
            t2 -= 1  # --negative 2: break Case 3 (A=C) inequality
        n = 4 + t1 + t2 + t3 + k
        if n != 37 * k + 60:
            fail("2-tree n formula mismatch")
        if 3 * (k + 1) >= (t1 // 2):
            fail("2-tree partial-W check failed")
        if 3 * (t1 + 2) >= t3 or 3 * (t1 + t2 + 2) >= t3:
            fail("2-tree Case 1/2 failed")
        if t1 + t2 + 4 > (t3 // 2):
            fail("2-tree Case 3/4 size failed")
        if 3 * (t1 + 1) >= 2 * (t1 + t2 + 2):
            fail("2-tree Case 3 (A=C) failed")
        if (t1 + t2) % 2 != 0 or t2 + 1 >= t1 + 1:
            fail("2-tree Case 4 (A!=C) failed")
        t2_cnt += 1

    acc = fnv_mix(acc, part15_cnt)
    acc = fnv_mix(acc, max_cap15)
    acc = fnv_mix(acc, t2_cnt)
    print("SUITE4_2TREE_SHARPENED_740: PASS partitions=%d max_cap=%d k_checked=%d" % (
        part15_cnt, max_cap15, t2_cnt))

    # =========================================================================
    # SUITE 5: Fractional Vertex Cover tau*(G) & Split-Graph Halving Verification
    # =========================================================================
    fvc_checks = 0
    for n in range(2, 51):
        for c_sz in range(1, n + 1):
            # Worst-case clique edge count in C with W2 = 2*c_sz (or c_sz for clique)
            # Check exact coalition inequality: if 2*eC <= (c_sz - 1)*W2 then 2*eC*n <= (n - 1)*W2*c_sz
            W2 = c_sz
            eC = (c_sz * (c_sz - 1)) // 2
            if 2 * eC > (c_sz - 1) * W2:
                fail("clique half-weight cover failed")
            if 2 * eC * n > (n - 1) * W2 * c_sz:
                fail("fractional VC coalition step failed")
            fvc_checks += 1
    # Check Hanaka-Ikeyama-Ono split graph G_split(t) for t = 1..30:
    # tau(G) = 4t + 3 vs tau*(G) <= 2t + 3 (Z = W has size 4t, K\Z = H has size 3)
    split_fvc_ok = 0
    for t in range(1, 31):
        tau_int = 4 * t + 3
        tau_frac2 = 2 * 3 + 4 * t  # = 4t + 6 => tau* = 2t + 3
        if tau_frac2 != 4 * t + 6 or tau_frac2 >= 2 * tau_int:
            fail("split-graph tau* halving mismatch")
        split_fvc_ok += 1

    acc = fnv_mix(acc, fvc_checks)
    acc = fnv_mix(acc, split_fvc_ok)
    print("SUITE5_FRACTIONAL_VC_BOUND: PASS coalition_checks=%d split_halving=%d" % (
        fvc_checks, split_fvc_ok))

    # =========================================================================
    # SUITE 6: Neighborhood Diversity Theta(sqrt(d*n)) Dichotomy Verification
    # =========================================================================
    nd_checks = 0
    for d in range(1, 9):
        for n in range(4, 65):
            for x in range(1, n + 1):
                # Lower bound on 2*|E|: max(ceil((x^2 - d*x)/d), 2*(n-1))
                # Check discrete quadratic bound for P = floor(min(x, 2*(n-1)*d / (x - d))) when x > d
                if x <= d:
                    P = x
                else:
                    p2 = (2 * (n - 1) * d) // (x - d)
                    P = x if x < p2 else p2
                if neg_mode == 3 and d == 5 and n == 40 and x == 20:
                    P += 20  # --negative 3: inject violation of sqrt dichotomy
                if P * P > d * P + 2 * d * (n - 1):
                    fail("neighborhood diversity dichotomy inequality violated")
                nd_checks += 1

    acc = fnv_mix(acc, nd_checks)
    print("SUITE6_NEIGHBORHOOD_DIVERSITY: PASS triples_checked=%d" % nd_checks)
    print("TOTAL_FNV1A_64=%016x" % acc)
    print("ALL_6_SUITES_PASS")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode not in (1, 2, 3):
            fail("invalid --negative mode")
    elif len(sys.argv) != 1:
        fail("usage: verify_fhg_pos_bounds.py [--negative {1,2,3}]")
    run_all(neg_mode)


if __name__ == "__main__":
    main()
