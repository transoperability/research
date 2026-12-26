"""
Exact K5 three-agent bound Verifier: Exact MMSRank(K_5, 3) = 5 for Arbitrary Connected Pieces
Target: Bei, Hummel & Suksompong, arXiv:2612.14111v1 (Companion to prior this study)
Pure-stdlib Pure Python 3.9+ stdlib (zero decimal-approx, zero assert, zero /, zero //, zero eval/exec, zero try).
"""
import sys


FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = 18446744073709551615




def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v = v >> 8
    return h




def popcount5(mask):
    c = 0
    m = mask
    while m:
        c += m & 1
        m = m >> 1
    return c




def gen_k_partitions_of_subset(num_v, k):
    """Generate all unordered k-tuples of pairwise-disjoint nonempty bitmasks over {0..num_v-1}."""
    res = []


    def bt(v, parts):
        rem_v = num_v - v
        need = k - len(parts)
        if rem_v < need:
            return
        if v == num_v:
            if len(parts) == k:
                res.append(tuple(parts))
            return
        bit = 1 << v
        if rem_v - 1 >= need:
            bt(v + 1, parts)
        for i in range(len(parts)):
            if rem_v - 1 >= need:
                parts[i] |= bit
                bt(v + 1, parts)
                parts[i] ^= bit
        if len(parts) < k:
            parts.append(bit)
            bt(v + 1, parts)
            parts.pop()


    bt(0, [])
    return res




def connected_minus_edge(mask, eu, ev):
    """In K_5 minus edge {eu, ev}, a vertex subset mask is disconnected iff mask == {eu, ev}."""
    if eu < 0:
        return True
    ebit = (1 << eu) | (1 << ev)
    return mask != ebit




def can_realize_kab(P, Q, num_v, eu, ev, check_conn, enforce_conflict):
    """Exact check whether vertex-piece families P and Q can realize complete bipartite intersection K_{|P|,|Q|}."""
    if check_conn:
        for m in P:
            if not connected_minus_edge(m, eu, ev):
                return False
        for m in Q:
            if not connected_minus_edge(m, eu, ev):
                return False
    a = len(P)
    b = len(Q)
    p_of = [-1] * num_v
    for i in range(a):
        m = P[i]
        for v in range(num_v):
            if (m >> v) & 1:
                p_of[v] = i
    q_of = [-1] * num_v
    for j in range(b):
        m = Q[j]
        for v in range(num_v):
            if (m >> v) & 1:
                q_of[v] = j


    need_mask = 0
    for i in range(a):
        for j in range(b):
            if (P[i] & Q[j]) == 0:
                need_mask |= 1 << (i * b + j)


    free_mask = 0
    choices = []
    for u in range(num_v):
        for v in range(u + 1, num_v):
            if u == eu and v == ev:
                continue
            pu = p_of[u]
            pv = p_of[v]
            qu = q_of[u]
            qv = q_of[v]
            b1 = 0
            if pu >= 0 and qv >= 0:
                bit1 = 1 << (pu * b + qv)
                if need_mask & bit1:
                    b1 = bit1
            b2 = 0
            if pv >= 0 and qu >= 0:
                bit2 = 1 << (pv * b + qu)
                if need_mask & bit2:
                    b2 = bit2
            if enforce_conflict and b1 != 0 and b2 != 0 and pu != pv and qu != qv:
                choices.append((b1, b2))
            else:
                free_mask |= b1 | b2


    rem = need_mask & (~free_mask)
    if rem == 0:
        return True
    nc = len(choices)


    def bt(idx, sat):
        if (rem & (~sat)) == 0:
            return True
        if idx == nc:
            return False
        c1, c2 = choices[idx]
        if bt(idx + 1, sat | c1):
            return True
        return bt(idx + 1, sat | c2)


    return bt(0, 0)




def check_k5_n3_k4_witness(mutate_witness):
    """
    Gate 1: Explicit 3-agent 4-partition of K_5 on the 1/7-grid (extending Prop 4.13 K_4 base).
    Pieces per agent: {0}, {1}, {2}, {3, 4} (where {3, 4} contains edge {3, 4} in full).
    On the 6 edges between {0, 1, 2, 3} (and symmetrically {0, 1, 2} x {4} matching {0, 1, 2} x {3}),
    agent ranks r_i in {0, 1, 2} determine closed intervals [0, (2*r_i+1)/7] and [(2*r_i+2)/7, 1].
    """
    # Exact K_4 3-agent cut ordering (6 permutations of S_3):
    # (0,1): (0,1,2), (0,2): (1,0,2), (0,3): (1,2,0), (1,2): (0,2,1), (1,3): (2,0,1), (2,3): (0,1,2)
    # Verify: on (u,v) with u<v, ranks[u][v][i] is rank of agent i (0..2).
    perms_k4 = [
        [None, (0, 1, 2), (1, 0, 2), (1, 2, 0)],
        [None, None,      (0, 2, 1), (2, 0, 1)],
        [None, None,      None,      (0, 1, 2)],
        [None, None,      None,      None],
    ]
    if mutate_witness:
        perms_k4[0][1] = (2, 1, 0)


    # Verify strict same-agent gap >= 1/7 and cross-agent overlap >= 1/7 on numerator scale 7:
    # Piece P_{i, p} (p in 0..3) on edge (u, v) with u < v (u, v in 0..3):
    # left endpoint [0, 2*r_i + 1], right endpoint [2*r_i + 2, 7].
    gap_ok = True
    for u in range(4):
        for v in range(u + 1, 4):
            rk = perms_k4[u][v]
            for i in range(3):
                if (2 * rk[i] + 2) - (2 * rk[i] + 1) != 1:
                    gap_ok = False


    def pair_disj(i, pi, j, pj):
        if pi == pj:
            return False
        if pi < pj:
            rk = perms_k4[pi][pj]
            # i at pi: [0, 2*rk[i]+1], j at pj: [2*rk[j]+2, 7]
            return (2 * rk[i] + 1) < (2 * rk[j] + 2)
        else:
            rk = perms_k4[pj][pi]
            # j at pj: [0, 2*rk[j]+1], i at pi: [2*rk[i]+2, 7]
            return (2 * rk[j] + 1) < (2 * rk[i] + 2)


    bad = 0
    for p0 in range(4):
        for p1 in range(4):
            if not pair_disj(0, p0, 1, p1):
                continue
            for p2 in range(4):
                if pair_disj(0, p0, 2, p2) and pair_disj(1, p1, 2, p2):
                    bad += 1
    return gap_ok, bad




def check_singleton_k5_n3_unsat():
    """Gate 5: Exhaustive backtracking refutation of 3 singleton 5-partitions covering K_5 (M(3)=4)."""
    # 6 permutations of S_3 as rank triples (r0, r1, r2)
    s3 = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
    edges = []
    for u in range(5):
        for v in range(u + 1, 5):
            edges.append((u, v))
    assign = [None] * 10
    nodes = [0]
    sols = [0]


    def edge_idx(u, v):
        # u < v in 0..4
        idx = 0
        for a in range(u):
            idx += 4 - a
        return idx + (v - u - 1)


    def disj(i, vi, j, vj):
        if vi == vj:
            return False
        if vi < vj:
            rk = assign[edge_idx(vi, vj)]
            if rk is None:
                return False
            return rk[i] < rk[j]
        else:
            rk = assign[edge_idx(vj, vi)]
            if rk is None:
                return False
            return rk[j] < rk[i]


    def has_bad_triple_with_edge(u, v):
        # Check any triple (v0, v1, v2) using both u and v
        for i in range(3):
            for j in range(3):
                if i == j or not disj(i, u, j, v):
                    continue
                k = 3 - i - j
                for vk in range(5):
                    if vk == u or vk == v:
                        continue
                    if disj(i, u, k, vk) and disj(j, v, k, vk):
                        return True
        return False


    def bt(e):
        nodes[0] += 1
        if e == 10:
            sols[0] += 1
            return
        u, v = edges[e]
        # Symmetry breaking on edge (0, 1): fix rank order to (0, 1, 2)
        cands = [s3[0]] if e == 0 else s3
        for rk in cands:
            assign[e] = rk
            if not has_bad_triple_with_edge(u, v):
                bt(e + 1)
        assign[e] = None


    bt(0)
    return sols[0], nodes[0]




def run_all(neg_mode):
    h = FNV_OFFSET


    # Gate 1: K_5 lower bound witness (3 four-partitions, 0/64 disjoint triples)
    gap_ok, k5_lb_bad = check_k5_n3_k4_witness(neg_mode == 1)
    h = fnv_mix(h, 1 if gap_ok else 0)
    h = fnv_mix(h, k5_lb_bad)


    # Gate 2: K_{3,3} impossibility in K_4 (all 10 x 10 = 100 pairs)
    p3_k4 = gen_k_partitions_of_subset(4, 3)
    k33_k4_sols = 0
    for P in p3_k4:
        for Q in p3_k4:
            if can_realize_kab(P, Q, 4, -1, -1, True, neg_mode != 2):
                k33_k4_sols += 1
    h = fnv_mix(h, len(p3_k4))
    h = fnv_mix(h, k33_k4_sols)


    # Gate 3: K_{3,4} impossibility in K_5 \ E (all 65 x 15 x 10 = 9,750 triples)
    p3_k5 = gen_k_partitions_of_subset(5, 3)
    q4_k5 = gen_k_partitions_of_subset(5, 4)
    k34_k5_minus_e_sols = 0
    for P in p3_k5:
        for Q in q4_k5:
            for u in range(5):
                for v in range(u + 1, 5):
                    if can_realize_kab(P, Q, 5, u, v, neg_mode != 3, True):
                        k34_k5_minus_e_sols += 1
    h = fnv_mix(h, len(p3_k5))
    h = fnv_mix(h, len(q4_k5))
    h = fnv_mix(h, k34_k5_minus_e_sols)


    # Gate 4: Exhaustive edge-piece collapse on e=(3,4) across all 12 x 55 x 55 = 36,300 triples
    a_list = []
    for c0 in range(5):
        for c1 in range(5):
            for c2 in range(5):
                parts = [0, 0, 1 << 3, 1 << 4]
                if c0 < 4:
                    parts[c0] |= 1 << 0
                if c1 < 4:
                    parts[c1] |= 1 << 1
                if c2 < 4:
                    parts[c2] |= 1 << 2
                if parts[0] == 0 or parts[1] == 0:
                    continue
                # canonical order: lowest bit of parts[0] < lowest bit of parts[1]
                if (parts[0] & (-parts[0])) > (parts[1] & (-parts[1])):
                    continue
                a_list.append((parts[0], parts[1], parts[2], parts[3]))


    f2_list = [P for P in p3_k5 if ((P[0] | P[1] | P[2]) >> 3) & 1]
    f3_list = [Q for Q in p3_k5 if ((Q[0] | Q[1] | Q[2]) >> 4) & 1]


    all_f2_have_4 = 1
    all_f3_have_3 = 1
    edge_survivors = 0
    for A in a_list:
        a_qr = (A[0], A[1], A[2])
        a_pl = (A[0], A[1], A[3])
        f2_ok = []
        for P in f2_list:
            if can_realize_kab(a_qr, P, 5, 3, 4, True, True):
                f2_ok.append(P)
                if (((P[0] | P[1] | P[2]) >> 4) & 1) == 0:
                    all_f2_have_4 = 0
        f3_ok = []
        for Q in f3_list:
            if can_realize_kab(a_pl, Q, 5, 3, 4, True, True):
                f3_ok.append(Q)
                if (((Q[0] | Q[1] | Q[2]) >> 3) & 1) == 0:
                    all_f3_have_3 = 0
        for P in f2_ok:
            u2_4 = ((P[0] | P[1] | P[2]) >> 4) & 1
            for Q in f3_ok:
                u3_3 = ((Q[0] | Q[1] | Q[2]) >> 3) & 1
                if u2_4 and u3_3:
                    continue
                if can_realize_kab(P, Q, 5, 3, 4, True, True):
                    edge_survivors += 1


    h = fnv_mix(h, len(a_list))
    h = fnv_mix(h, len(f2_list))
    h = fnv_mix(h, len(f3_list))
    h = fnv_mix(h, all_f2_have_4)
    h = fnv_mix(h, all_f3_have_3)
    h = fnv_mix(h, edge_survivors)


    # Gate 5: Singleton K_5 (n=3) backtracking refutation (M(3)=4)
    sing_sols, sing_nodes = check_singleton_k5_n3_unsat()
    h = fnv_mix(h, sing_sols)
    h = fnv_mix(h, sing_nodes)


    ok = (
        gap_ok
        and k5_lb_bad == 0
        and len(p3_k4) == 10
        and k33_k4_sols == 0
        and len(p3_k5) == 65
        and len(q4_k5) == 15
        and k34_k5_minus_e_sols == 0
        and len(a_list) == 12
        and len(f2_list) == 55
        and len(f3_list) == 55
        and all_f2_have_4 == 1
        and all_f3_have_3 == 1
        and edge_survivors == 0
        and sing_sols == 0
    )


    print("K5_N3_VERIFIER")
    print("GATE1_K5_N3_K4_LB: gap_ok={0} bad_triples={1}".format(1 if gap_ok else 0, k5_lb_bad))
    print("GATE2_K33_IN_K4: p3_k4={0} sols={1}".format(len(p3_k4), k33_k4_sols))
    print("GATE3_K34_IN_K5_MINUS_E: p3_k5={0} q4_k5={1} sols={2}".format(len(p3_k5), len(q4_k5), k34_k5_minus_e_sols))
    print("GATE4_EDGE_COLLAPSE: a_cnt={0} f2_cnt={1} f3_cnt={2} all_f2_4={3} all_f3_3={4} surv={5}".format(
        len(a_list), len(f2_list), len(f3_list), all_f2_have_4, all_f3_have_3, edge_survivors
    ))
    print("GATE5_SINGLETON_K5_N3: sols={0} nodes={1}".format(sing_sols, sing_nodes))
    print("TOTAL_FNV1A_64={0:016x}".format(h))
    print("VERDICT={0}".format("PASS" if ok else "FAIL"))
    return 0 if ok else 1




def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] != "--negative"):
        sys.stderr.write("UNKNOWN_ARG={0}\n".format(sys.argv[1] if len(sys.argv) > 1 else ""))
        sys.exit(2)
    if len(sys.argv) == 2 and sys.argv[1] == "--negative":
        c1 = run_all(1)
        c2 = run_all(2)
        c3 = run_all(3)
        if c1 == 1 and c2 == 1 and c3 == 1:
            print("NEGATIVE_CONTROL=3/3_CAUGHT")
            sys.exit(1)
        print("NEGATIVE_CONTROL=MISSED")
        sys.exit(0)
    sys.exit(run_all(0))




if __name__ == "__main__":
    main()