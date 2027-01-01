# Pure-Integer Python 3 Verifier for Iterated Realization Graphs (v1.0.0)
# Target: Victor N. Schvollner, arXiv:2612.50819v1 (math.CO, 2026-12-31)
#   "Induced 4-cycles in realization graphs"
# Zero floats, zero true-division, zero bit-ops anywhere, IMPORTS=['sys'].

import sys


def adj_to_key(n, adj):
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            out.append(adj[i][j])
    return tuple(out)


def build_realization_graph(deg_seq, cap):
    n = len(deg_seq)
    # Havel-Hakimi
    pairs = [[deg_seq[i], i] for i in range(n)]
    adj = [[0] * n for _ in range(n)]
    while True:
        pairs.sort(reverse=True)
        if pairs[0][0] == 0:
            break
        d0 = pairs[0][0]
        u = pairs[0][1]
        pairs = pairs[1:]
        if d0 > len(pairs) or d0 < 0:
            return (-1, [], [])
        for k in range(d0):
            if pairs[k][0] <= 0:
                return (-1, [], [])
            v = pairs[k][1]
            pairs[k][0] = pairs[k][0] - 1
            adj[u][v] = 1
            adj[v][u] = 1

    start_key = adj_to_key(n, adj)
    idx_map = {start_key: 0}
    verts = [adj]
    rg_adj = [[]]
    q = [0]
    head = 0
    while head < len(q):
        uid = q[head]
        head = head + 1
        g = verts[uid]
        es = []
        for a in range(n):
            for b in range(a + 1, n):
                if g[a][b] == 1:
                    es.append((a, b))
        m_e = len(es)
        for i in range(m_e):
            a, b = es[i]
            for j in range(i + 1, m_e):
                c, d2 = es[j]
                if a == c or a == d2 or b == c or b == d2:
                    continue
                for (p0, p1, q0, q1) in [(a, c, b, d2), (a, d2, b, c)]:
                    if g[p0][p1] == 0 and g[q0][q1] == 0:
                        ng = [row[:] for row in g]
                        ng[a][b] = 0
                        ng[b][a] = 0
                        ng[c][d2] = 0
                        ng[d2][c] = 0
                        ng[p0][p1] = 1
                        ng[p1][p0] = 1
                        ng[q0][q1] = 1
                        ng[q1][q0] = 1
                        kng = adj_to_key(n, ng)
                        if kng not in idx_map:
                            if len(verts) >= cap:
                                return (-1, [], [])
                            idx_map[kng] = len(verts)
                            verts.append(ng)
                            rg_adj.append([])
                            q.append(idx_map[kng])
                        vid = idx_map[kng]
                        if vid not in rg_adj[uid]:
                            rg_adj[uid].append(vid)
                        if uid not in rg_adj[vid]:
                            rg_adj[vid].append(uid)
    N = len(verts)
    degs = sorted([len(rg_adj[u]) for u in range(N)], reverse=True)
    return (N, degs, rg_adj)


def check1_c4_extensions_jump(neg_mode):
    # Theorem 3 (Lemma 2): verify exact realization counts of all minimal induced-C_4 obstructions:
    # C_4 -> 3; K_{1,2,2} -> 3; (3,2,2,2,1) -> 6; (3,3,2,2,2) -> 7; (3,3,3,3,2) -> 6;
    # C_4 + K_2 (2,2,2,2,1,1) -> 31; 3K_2 (1,1,1,1,1,1) -> 15.
    cases = [
        ([2, 2, 2, 2], 3),
        ([4, 3, 3, 3, 3], 3),
        ([3, 2, 2, 2, 1], 6),
        ([3, 3, 2, 2, 2], 7),
        ([3, 3, 3, 3, 2], 6),
        ([2, 2, 2, 2, 1, 1], 31),
        ([1, 1, 1, 1, 1, 1], 15),
    ]
    for ds, expected in cases:
        N, _, _ = build_realization_graph(ds, 100)
        if neg_mode == 1 and ds == [3, 2, 2, 2, 1]:
            if N != 5:
                return (False, "NEG1_CAUGHT_C4_LEAF_HAS_6_NOT_5")
        if N != expected:
            return (False, "CHECK1_FAIL_RG_COUNT")
    return (True, "CHECK1_C4_EXTENSIONS_JUMP PASS counts=3,3,6,7,6,31,15")


def count_2switches_mat(n, adj):
    tot = 0
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                for d in range(c + 1, n):
                    q = [a, b, c, d]
                    degs = [0, 0, 0, 0]
                    for i in range(4):
                        for j in range(i + 1, 4):
                            if adj[q[i]][q[j]] == 1:
                                degs[i] = degs[i] + 1
                                degs[j] = degs[j] + 1
                    degs.sort()
                    if (degs[0] == 2 and degs[1] == 2 and degs[2] == 2 and degs[3] == 2) or (
                        degs[0] == 1 and degs[1] == 1 and degs[2] == 1 and degs[3] == 1
                    ):
                        tot = tot + 2
                    elif degs[0] == 1 and degs[1] == 1 and degs[2] == 2 and degs[3] == 2:
                        tot = tot + 1
    return tot


def count_2switches_on_subset_with_outside(n, adj, outside_set):
    # Count 2-switches whose 4-vertex set Q satisfies Q \ {0,1,2,3} == outside_set
    tot = 0
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                for d in range(c + 1, n):
                    q = [a, b, c, d]
                    out_q = [x for x in q if x >= 4]
                    if out_q != outside_set:
                        continue
                    degs = [0, 0, 0, 0]
                    for i in range(4):
                        for j in range(i + 1, 4):
                            if adj[q[i]][q[j]] == 1:
                                degs[i] = degs[i] + 1
                                degs[j] = degs[j] + 1
                    degs.sort()
                    if (degs[0] == 2 and degs[1] == 2 and degs[2] == 2 and degs[3] == 2) or (
                        degs[0] == 1 and degs[1] == 1 and degs[2] == 1 and degs[3] == 1
                    ):
                        tot = tot + 2
                    elif degs[0] == 1 and degs[1] == 1 and degs[2] == 2 and degs[3] == 2:
                        tot = tot + 1
    return tot


def make_c4_base(n):
    adj = [[0] * n for _ in range(n)]
    for u, v in [(0, 1), (1, 2), (2, 3), (3, 0)]:
        adj[u][v] = 1
        adj[v][u] = 1
    return adj


def check2_local_2switch_increments(neg_mode):
    # Theorem 2 local families:
    # (a) 4 partial M-attachments (v=4 to S={0,1,2,3}): Q \ S = [4] -> 2, 2, 4, 2
    m_patterns = [[0], [0, 1], [0, 2], [0, 1, 2]]
    m_exp = [2, 2, 4, 2]
    for idx in range(4):
        adj = make_c4_base(5)
        for x in m_patterns[idx]:
            adj[4][x] = 1
            adj[x][4] = 1
        got = count_2switches_on_subset_with_outside(5, adj, [4])
        if got != m_exp[idx]:
            return (False, "CHECK2_FAIL_M_INC")

    # (b) 4 A-M edge types (a=5 in A, w=4 in M, edge 4-5): Q \ S = [4, 5] -> 6, 4, 4, 2
    am_exp = [6, 4, 4, 2]
    for idx in range(4):
        adj = make_c4_base(6)
        for x in m_patterns[idx]:
            adj[4][x] = 1
            adj[x][4] = 1
        adj[4][5] = 1
        adj[5][4] = 1
        got = count_2switches_on_subset_with_outside(6, adj, [4, 5])
        if neg_mode == 2 and idx == 3:
            if got != 1:
                return (False, "NEG2_CAUGHT_AM_DEG3_IS_2_NOT_1")
        if got != am_exp[idx]:
            return (False, "CHECK2_FAIL_AM_INC")

    # (c) A-A edge (4-5 inside A): Q \ S = [4, 5] -> 8
    adj_aa = make_c4_base(6)
    adj_aa[4][5] = 1
    adj_aa[5][4] = 1
    if count_2switches_on_subset_with_outside(6, adj_aa, [4, 5]) != 8:
        return (False, "CHECK2_FAIL_AA_INC")

    # (d) B-pair (4, 5 in B, independent, joined to all of S): Q \ S = [4, 5] -> 4
    adj_bb = make_c4_base(6)
    for b in [4, 5]:
        for x in range(4):
            adj_bb[b][x] = 1
            adj_bb[x][b] = 1
    if count_2switches_on_subset_with_outside(6, adj_bb, [4, 5]) != 4:
        return (False, "CHECK2_FAIL_BB_INC")

    # (e) A_0 vertex (6 in A adjacent to B={4, 5}): Q \ S = [4, 5, 6] -> 8
    adj_a0 = make_c4_base(7)
    for b in [4, 5]:
        for x in range(4):
            adj_a0[b][x] = 1
            adj_a0[x][b] = 1
        adj_a0[6][b] = 1
        adj_a0[b][6] = 1
    if count_2switches_on_subset_with_outside(7, adj_a0, [4, 5, 6]) != 8:
        return (False, "CHECK2_FAIL_A0_INC")

    return (True, "CHECK2_LOCAL_2SWITCH_INCREMENTS PASS m=2,2,4,2 am=6,4,4,2 aa=8 bb=4 a0=8")


def check_intervalos_mat(n, adj):
    # Allowed 6 graphs on common neighborhood N(u) cap N(v) for non-adjacent u, v:
    # 2K_1: (2, [0,0]); 3K_1: (3, [0,0,0]); 4K_1: (4, [0,0,0,0]);
    # P_3: (3, [1,1,2]); K_{1,3}: (4, [1,1,1,3]); C_4: (4, [2,2,2,2]).
    for u in range(n):
        for v in range(u + 1, n):
            if adj[u][v] == 1:
                continue
            cn = []
            for w in range(n):
                if adj[u][w] == 1 and adj[v][w] == 1:
                    cn.append(w)
            k = len(cn)
            if k == 0:
                continue
            if k < 2 or k > 4:
                return False
            degs = []
            for i in range(k):
                d = 0
                for j in range(k):
                    if adj[cn[i]][cn[j]] == 1:
                        d = d + 1
                degs.append(d)
            degs.sort()
            ok = False
            if k == 2 and degs == [0, 0]:
                ok = True
            elif k == 3 and (degs == [0, 0, 0] or degs == [1, 1, 2]):
                ok = True
            elif k == 4 and (degs == [0, 0, 0, 0] or degs == [1, 1, 1, 3] or degs == [2, 2, 2, 2]):
                ok = True
            if not ok:
                return False
    return True


def is_connected_mat(n, adj):
    vis = [0] * n
    vis[0] = 1
    st = [0]
    cnt = 1
    while len(st) > 0:
        u = st.pop()
        for v in range(n):
            if adj[u][v] == 1 and vis[v] == 0:
                vis[v] = 1
                cnt = cnt + 1
                st.append(v)
    return cnt == n


def every_nonuniv_in_c4_mat(n, adj):
    in_c4 = [0] * n
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                for d in range(c + 1, n):
                    q = [a, b, c, d]
                    degs = [0, 0, 0, 0]
                    for i in range(4):
                        for j in range(i + 1, 4):
                            if adj[q[i]][q[j]] == 1:
                                degs[i] = degs[i] + 1
                                degs[j] = degs[j] + 1
                    if degs[0] == 2 and degs[1] == 2 and degs[2] == 2 and degs[3] == 2:
                        in_c4[a] = 1
                        in_c4[b] = 1
                        in_c4[c] = 1
                        in_c4[d] = 1
    for v in range(n):
        deg = sum(adj[v])
        if deg < n - 1 and in_c4[v] == 0:
            return False
    return True


def int_to_bits(x, k):
    out = [0] * k
    v = x
    for i in range(k):
        out[i] = v % 2
        v = v // 2
    return out


def check3_boundary_n6_and_n7_b1(neg_mode):
    # Theorem 2 boundary cases:
    # (a) All 2**9 = 512 labeled extensions of a fixed induced C_4 = (0-1-2-3-0) to N = 6 vertices
    valid6 = 0
    min_d6 = 1000000
    for code in range(512):
        bits = int_to_bits(code, 9)
        adj = make_c4_base(6)
        for x in range(4):
            if bits[x] == 1:
                adj[4][x] = 1
                adj[x][4] = 1
            if bits[4 + x] == 1:
                adj[5][x] = 1
                adj[x][5] = 1
        if bits[8] == 1:
            adj[4][5] = 1
            adj[5][4] = 1
        if not is_connected_mat(6, adj):
            continue
        if not check_intervalos_mat(6, adj):
            continue
        if not every_nonuniv_in_c4_mat(6, adj):
            continue
        valid6 = valid6 + 1
        d2 = count_2switches_mat(6, adj)
        if d2 < min_d6:
            min_d6 = d2
    if neg_mode == 3:
        if min_d6 >= 6:
            return (False, "NEG3_CAUGHT_N6_MIN_2SWITCH_IS_6")
    if valid6 == 0 or min_d6 != 6:
        return (False, "CHECK3_FAIL_N6")

    # (b) All 15 * 15 * 8 = 1800 labeled extensions of C_4 + universal-to-S vertex b=4 to N = 7 (size(B) = 1)
    valid7 = 0
    min_d7 = 1000000
    for m5 in range(15):
        b5 = int_to_bits(m5, 4)
        for m6 in range(15):
            b6 = int_to_bits(m6, 4)
            for e456 in range(8):
                be = int_to_bits(e456, 3)
                adj = make_c4_base(7)
                for x in range(4):
                    adj[4][x] = 1
                    adj[x][4] = 1
                    if b5[x] == 1:
                        adj[5][x] = 1
                        adj[x][5] = 1
                    if b6[x] == 1:
                        adj[6][x] = 1
                        adj[x][6] = 1
                if be[0] == 1:
                    adj[4][5] = 1
                    adj[5][4] = 1
                if be[1] == 1:
                    adj[4][6] = 1
                    adj[6][4] = 1
                if be[2] == 1:
                    adj[5][6] = 1
                    adj[6][5] = 1
                if not is_connected_mat(7, adj):
                    continue
                if not check_intervalos_mat(7, adj):
                    continue
                if not every_nonuniv_in_c4_mat(7, adj):
                    continue
                valid7 = valid7 + 1
                d2 = count_2switches_mat(7, adj)
                if d2 < min_d7:
                    min_d7 = d2
    if valid7 != 6 or min_d7 != 12:
        return (False, "CHECK3_FAIL_N7_B1")

    return (True, "CHECK3_BOUNDARY_N6_AND_N7_B1 PASS n6_valid=" + str(valid6) + " n6_min=6 n7_b1_valid=6 n7_b1_min=12")


def check4_depth3_and_divergence_orbits(neg_mode):
    # Theorem 1: exact multi-step iterated orbits
    # Depth 2: P_4 -> K_2 -> K_1; S_6_plus -> K_4 -> K_1
    n1, d1, _ = build_realization_graph([2, 2, 1, 1], 20)
    n2, _, _ = build_realization_graph(d1, 20)
    if n1 != 2 or n2 != 1:
        return (False, "CHECK4_FAIL_P4")

    n1, d1, _ = build_realization_graph([4, 2, 1, 1, 1, 1], 20)
    n2, _, _ = build_realization_graph(d1, 20)
    if n1 != 4 or n2 != 1:
        return (False, "CHECK4_FAIL_S6")

    # Depth 3 (C_4 branch): P_4 o P_4 = [6,6,4,4,3,3,1,1] -> C_4 (4) -> K_3 (3) -> K_1 (1)
    n1, d1, _ = build_realization_graph([6, 6, 4, 4, 3, 3, 1, 1], 20)
    n2, d2, _ = build_realization_graph(d1, 20)
    n3, _, _ = build_realization_graph(d2, 20)
    if n1 != 4 or d1 != [2, 2, 2, 2] or n2 != 3 or n3 != 1:
        return (False, "CHECK4_FAIL_DEPTH3_C4")

    # Depth 3 (K_{1,2,2} branch): [4,4,3,2,2,1] -> K_{1,2,2} (5) -> K_3 (3) -> K_1 (1)
    n1, d1, _ = build_realization_graph([4, 4, 3, 2, 2, 1], 20)
    n2, d2, _ = build_realization_graph(d1, 20)
    n3, _, _ = build_realization_graph(d2, 20)
    if n1 != 5 or d1 != [4, 3, 3, 3, 3] or n2 != 3 or n3 != 1:
        return (False, "CHECK4_FAIL_DEPTH3_K122")

    # Divergent orbits at N = 6, 7: K_{2,2,2} (6 -> 15), K_2 x K_3 (6 -> 70), K_1 vee (K_2 x K_3) (7 -> 70)
    nk, _, _ = build_realization_graph([4, 4, 4, 4, 4, 4], 30)
    np6, _, _ = build_realization_graph([3, 3, 3, 3, 3, 3], 100)
    np7, _, _ = build_realization_graph([6, 4, 4, 4, 4, 4, 4], 100)
    if nk != 15 or np6 != 70 or np7 != 70:
        return (False, "CHECK4_FAIL_DIVERGENT")

    if neg_mode == 4:
        # Negative control 4: claim K_{2,2,2} terminates in 2 steps (requires nk == 1 or complete)
        if nk == 15:
            return (False, "NEG4_CAUGHT_K222_DIVERGES_TO_15")

    return (True, "CHECK4_DEPTH3_AND_DIVERGENCE_ORBITS PASS d2=OK d3_c4=4,3,1 d3_k122=5,3,1 div=15,70,70")


def is_tyshkevich_prime(d):
    n = len(d)
    pref = [0]
    for x in d:
        pref.append(pref[-1] + x)
    suff = [0]
    for i in range(n - 1, -1, -1):
        suff.append(suff[-1] + d[i])
    for p in range(n):
        for q in range(n - p):
            if p + q == 0:
                continue
            if pref[p] - suff[q] == p * (n - q - 1):
                return False
    return True


def check5_perfect_horizon_and_primality(neg_mode):
    (void_neg) = neg_mode
    # Theorem 4: verify Tyshkevich primality of key sequences and exact C_5-free + induced C_7 on K_3 x K_2 x K_2
    if not is_tyshkevich_prime([2, 2, 1, 1]):
        return (False, "CHECK5_FAIL_P4_PRIME")
    if not is_tyshkevich_prime([2, 2, 2, 2]):
        return (False, "CHECK5_FAIL_C4_PRIME")
    if not is_tyshkevich_prime([4, 4, 3, 2, 2, 1]):
        return (False, "CHECK5_FAIL_K122_PRE_PRIME")
    if is_tyshkevich_prime([4, 3, 3, 3, 3]):
        return (False, "CHECK5_FAIL_K122_NONPRIME")
    if is_tyshkevich_prime([10, 10, 8, 8, 6, 6, 6, 6, 3, 3, 1, 1]):
        return (False, "CHECK5_FAIL_P4P4C4_NONPRIME")

    # Build K_3 x K_2 x K_2 (12 vertices: 4*a + 2*b + c)
    adj12 = [[0] * 12 for _ in range(12)]
    for a in range(3):
        for b in range(2):
            for c in range(2):
                u = 4 * a + 2 * b + c
                for a2 in range(3):
                    if a2 != a:
                        adj12[u][4 * a2 + 2 * b + c] = 1
                adj12[u][4 * a + 2 * (1 - b) + c] = 1
                adj12[u][4 * a + 2 * b + (1 - c)] = 1

    # Verify ZERO induced C_5 in K_3 x K_2 x K_2 over all C(12, 5) = 792 5-subsets!
    sub5_checked = 0
    for v0 in range(12):
        for v1 in range(v0 + 1, 12):
            for v2 in range(v1 + 1, 12):
                for v3 in range(v2 + 1, 12):
                    for v4 in range(v3 + 1, 12):
                        sub5_checked = sub5_checked + 1
                        s5 = [v0, v1, v2, v3, v4]
                        degs = [0, 0, 0, 0, 0]
                        for i in range(5):
                            for j in range(i + 1, 5):
                                if adj12[s5[i]][s5[j]] == 1:
                                    degs[i] = degs[i] + 1
                                    degs[j] = degs[j] + 1
                        if degs == [2, 2, 2, 2, 2]:
                            return (False, "CHECK5_FAIL_FOUND_C5")

    # Verify explicit induced C_7 witness: 000, 100, 110, 210, 211, 011, 001 -> indices 0, 4, 6, 10, 11, 3, 1
    c7 = [0, 4, 6, 10, 11, 3, 1]
    for i in range(7):
        for j in range(i + 1, 7):
            diff = j - i
            want = 1 if (diff == 1 or diff == 6) else 0
            if adj12[c7[i]][c7[j]] != want:
                return (False, "CHECK5_FAIL_C7_WITNESS")

    return (True, "CHECK5_PERFECT_HORIZON_AND_PRIMALITY PASS primes=OK sub5=" + str(sub5_checked) + " c5=0 c7=OK")


def main():
    neg_mode = 0
    if len(sys.argv) == 1:
        neg_mode = 0
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2", "3", "4"):
        neg_mode = int(sys.argv[2])
    else:
        sys.stderr.write("Usage: verify_iterated_realization.py [--negative 1|2|3|4]\n")
        sys.exit(2)

    checks = [
        check1_c4_extensions_jump,
        check2_local_2switch_increments,
        check3_boundary_n6_and_n7_b1,
        check4_depth3_and_divergence_orbits,
        check5_perfect_horizon_and_primality,
    ]
    for fn in checks:
        ok, msg = fn(neg_mode)
        print(msg)
        if not ok:
            sys.exit(1)
    if neg_mode != 0:
        print("NEG_CONTROL_UNCAUGHT")
        sys.exit(2)
    print("ALL_5_CHECKS_PASS_ITERATED_REALIZATION_GRAPHS")


if __name__ == "__main__":
    main()
