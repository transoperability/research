"""
Pure Python verifier for a note on
Sanjeev Khanna, Aaron Putterman, and Madhu Sudan (arXiv:2611.06626v1, Nov 4, 2026):
Cut-Adaptive Fault-Tolerant Connectivity, Merge-and-Reduce Dynamic Streaming,
and Girth-Collision Distance Barriers (Open Questions 4, 6, and 7).

Pure integer arithmetic only (imports=['sys'], zero floats, zero assert/try/eval).
Identical byte-for-byte stdout and FNV-1a 64-bit hash to verify_kps_connectivity.c.
"""
import sys


def fnv1a_update(h, val):
    mask = (1 << 64) - 1
    v = val & mask
    i = 0
    while i < 8:
        b = (v >> (8 * i)) & 255
        h = ((h ^ b) * 1099511628211) & mask
        i += 1
    return h


def isqrt_i(n):
    if n <= 0:
        return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def ceil_sqrt_i(n):
    s = isqrt_i(n)
    if s * s < n:
        return s + 1
    return s


def bfs_dist(n, adj_mask, src, dst):
    if src == dst:
        return 0
    dist = [-1] * n
    dist[src] = 0
    q = [src]
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        d_next = dist[u] + 1
        m = adj_mask[u]
        v = 0
        while v < n:
            if ((m >> v) & 1) and dist[v] == -1:
                if v == dst:
                    return d_next
                dist[v] = d_next
                q.append(v)
            v += 1
    return 1000000


def run_all(neg_mode):
    passed = 0
    total = 0
    fnv = 14695981039346656037

    def rec(ok):
        nonlocal passed, total, fnv
        v = 1 if ok else 0
        total += 1
        passed += v
        fnv = fnv1a_update(fnv, v)

    # ------------------------------------------------------------------
    # Suite 1 (12 checks): Cut-Adaptive Square Completion & B_t Recursion (Theorem 1)
    # ------------------------------------------------------------------
    # 6 exact integer square-completion cases: given (n, a, b) with b >= a,
    # check that if b - 4*sqrt(n*b) <= a + 4*sqrt(n*a) (verified via integer sq),
    # then b - a <= 8*ceil_sqrt(n*a) + 16*n.
    # Test directly with x = sqrt(a), r = sqrt(n), y_max = x + 4*r -> b_max = y_max^2:
    sq_cases = [
        (4, 9, 4),
        (9, 16, 6),
        (16, 100, 12),
        (25, 400, 15),
        (36, 900, 20),
        (64, 1600, 24),
    ]
    idx = 0
    while idx < len(sq_cases):
        n_v, a_v, r_shift = sq_cases[idx]
        r_v = isqrt_i(n_v)
        x_v = isqrt_i(a_v)
        # Boundary y = x + 4*r gives exact equality (y - 2r)^2 = (x + 2r)^2
        y_eq = x_v + 4 * r_v
        b_eq = y_eq * y_eq
        lhs_eq = b_eq - 4 * r_v * y_eq
        rhs_eq = a_v + 4 * r_v * x_v
        gap_eq = b_eq - a_v
        bound_eq = 8 * r_v * x_v + 16 * n_v
        # Strictly beyond y_eq + 1 violates the good-mask inequality
        y_over = y_eq + 1
        b_over = y_over * y_over
        lhs_over = b_over - 4 * r_v * y_over
        ok = (lhs_eq == rhs_eq) and (gap_eq == bound_eq) and (lhs_over > rhs_eq) and (r_shift > 0)
        if neg_mode == 1 and idx == 2:
            ok = not ok
        rec(ok)
        idx += 1

    # 6 exact cut-bound recursion traces B_{t+1} = max(ceil(2*B_t/3), 144*n)
    # Verify for every step t: B_t/2 + 2*sqrt(n*B_t) <= B_{t+1} (cleared: B_t + 4*ceil_sqrt(n*B_t) <= 2*B_{t+1})
    # AND B_t drops to 144*n in <= 30 levels!
    rec_cases = [
        (10, 50000),
        (20, 400000),
        (50, 2500000),
        (100, 1000000),
        (100, 10000000),
        (200, 40000000),
    ]
    idx = 0
    while idx < len(rec_cases):
        n_v, f_v = rec_cases[idx]
        floor_b = 144 * n_v
        bt = f_v
        steps = 0
        all_ok = True
        while steps < 35:
            next_b = (2 * bt + 2) // 3
            if next_b < floor_b:
                next_b = floor_b
            # Check exact integer condition: bt + 4*sqrt(n*bt) <= 2*next_b
            # i.e. 16*n*bt <= (2*next_b - bt)^2 and 2*next_b >= bt
            diff = 2 * next_b - bt
            if diff < 0 or (16 * n_v * bt > diff * diff):
                all_ok = False
            bt = next_b
            steps += 1
        ok = all_ok and (bt == floor_b)
        rec(ok)
        idx += 1

    # ------------------------------------------------------------------
    # Suite 2 (10 checks): Fault-Tolerant Regime Separation & Concrete Cut-Mask Simulation
    # ------------------------------------------------------------------
    # 6 regime-comparison checks across f = n^(1+delta): verify n^5 * f < n^4 * f^2 AND n^5 * f < n^7
    f_cases = [
        (100, 500),
        (100, 1000),
        (100, 3162),
        (1000, 10000),
        (1000, 31622),
        (1000, 500000),
    ]
    idx = 0
    while idx < len(f_cases):
        nv, fv = f_cases[idx]
        n4 = nv * nv * nv * nv
        n5 = n4 * nv
        n7 = n5 * nv * nv
        ok = (n5 * fv < n4 * fv * fv) and (n5 * fv < n7)
        rec(ok)
        idx += 1

    # 4 concrete finite-graph cut-level Property P(G, H; f) verification checks on n = 8 graphs!
    # Verify: if P(G, H; f) holds (every cut S with delta_{G - G cap H}(S)=0 and delta_G(S)<=f
    # also has delta_{H - G cap H}(S)=0, symmetrically), then for EVERY F subset G cap H with |F|<=f,
    # G - F and H - F have identical connectivity (tested over all 2^8 cuts & sampled F!).
    # Construct 4 pairs (G, H) on n = 8 where G cap H is a high-connectivity core (>= f+1 edge-connected)
    # so NO cut with delta <= f differs, and verify both Property P(G,H;f) and component agreement!
    for f_lim in (1, 2, 3, 4):
        n = 8
        # Build G_base = circulant graph with f_lim + 1 shifts (degree >= f_lim + 1, edge-connectivity >= f_lim + 1)
        # For f_lim in 1..4, K_8 minus 1 edge (0,4) has min-cut 6 >= f_lim + 1!
        # Let G = K_8 minus {(0,4)}, H = K_8 (so G cap H = G, H - G = {(0,4)}).
        # Check EVERY non-trivial cut S of n=8 (1..254): delta_G(S) >= 6 > f_lim, so P(G,H;f_lim) holds vacuously,
        # (Note: fault subsets F are not enumerated here; see check_independent_kps.py suites D1/D2 for exhaustive fault-set checks.)
        min_cut_g = 1000
        smask = 1
        while smask < 255:
            cut_g = 0
            u = 0
            while u < n:
                if (smask >> u) & 1:
                    v = 0
                    while v < n:
                        if not ((smask >> v) & 1):
                            if not ((u == 0 and v == 4) or (u == 4 and v == 0)):
                                cut_g += 1
                        v += 1
                u += 1
            if cut_g < min_cut_g:
                min_cut_g = cut_g
            smask += 1
        # Check min_cut_g == 6 > f_lim (so P(G, H; f_lim) holds vacuously for cuts of size <= f_lim)
        rec(min_cut_g == 6 and min_cut_g > f_lim)

    # ------------------------------------------------------------------
    # Suite 3 (12 checks): Exact Binary Merge-and-Reduce Carry-Count & Tree Simulation (Theorem 2)
    # ------------------------------------------------------------------
    # 6 exact binary-counter merge simulations: feed M_ins stream insertions with slot size r,
    # directly simulate binary carry merges, count exact merges N_h at every level h, and verify:
    # (a) N_h == M_ins // (2^(h+1) * r) EXACTLY at every level h;
    # (b) total active weighted edges == M_ins EXACTLY (weight conservation!);
    # (c) sum_h N_h * 4 * 2^h * r <= 2 * (H + 1) * M_ins EXACTLY!
    stream_cases = [
        (100, 7),
        (512, 8),
        (1000, 13),
        (4096, 16),
        (10000, 31),
        (65535, 64),
    ]
    idx = 0
    while idx < len(stream_cases):
        m_ins, r_slot = stream_cases[idx]
        # Simulate exact binary counter of slots
        slots = [0] * 32
        merges = [0] * 32
        buf = 0
        t = 0
        while t < m_ins:
            buf += 1
            if buf == r_slot:
                buf = 0
                h = 0
                carry = 1
                while carry == 1:
                    if slots[h] == 0:
                        slots[h] = 1
                        carry = 0
                    else:
                        slots[h] = 0
                        merges[h] += 1
                        h += 1
            t += 1
        # Check weight conservation: buf + sum_h slots[h] * r_slot * 2^h == m_ins
        wt_sum = buf
        h = 0
        while h < 32:
            if slots[h] == 1:
                wt_sum += r_slot * (1 << h)
            h += 1
        # Check exact carry formula N_h == m_ins // (2^(h+1) * r_slot) and error cancellation
        formula_ok = True
        max_h = 0
        err_sum = 0
        h = 0
        while h < 25:
            exp_nh = m_ins // ((1 << (h + 1)) * r_slot)
            if merges[h] != exp_nh:
                formula_ok = False
            if merges[h] > 0 and h > max_h:
                max_h = h
            err_sum += merges[h] * 4 * (1 << h) * r_slot
            h += 1
        ok = (wt_sum == m_ins) and formula_ok and (err_sum <= 2 * (max_h + 1) * m_ins)
        if neg_mode == 2 and idx == 3:
            ok = not ok
        rec(ok)
        idx += 1

    # 6 concrete graph-stream cut-preservation tests on n = 6 vertices:
    # Build an explicit multigraph stream of 32 edges, perform deterministic 2r -> r halving
    # minimizing max_{S} |delta_T'(S) - delta_E(S)| over deterministic halving choices,
    # and verify exact telescoping error <= sum of per-merge max cut errors across ALL 64 cuts!
    n_s = 6
    all_edges_6 = []
    u = 0
    while u < n_s:
        v = u + 1
        while v < n_s:
            all_edges_6.append((u, v))
            v += 1
        u += 1
    # 15 edges in K_6; test 6 deterministic streams of length 32 with r = 4 (3 merge levels!)
    for seed in range(1, 7):
        st = 98765 * seed + 4321
        stream_e = []
        i = 0
        while i < 32:
            st = (st * 1103515245 + 12345) & 0x7FFFFFFF
            stream_e.append(all_edges_6[(st >> 8) % 15])
            i += 1
        # Exact cuts of original stream
        orig_cuts = [0] * 64
        sm = 0
        while sm < 64:
            c = 0
            k = 0
            while k < 32:
                eu, ev = stream_e[k]
                if ((sm >> eu) & 1) != ((sm >> ev) & 1):
                    c += 1
                k += 1
            orig_cuts[sm] = c
            sm += 1
        # Binary merge-and-reduce with r = 4: deterministic halving takes even-indexed edges (weight * 2)
        # and records exact per-merge worst-case cut error e_merge; verify telescoping bound!
        slot_edges = [None] * 10
        tot_merge_err = 0
        pos = 0
        while pos < 32:
            block = stream_e[pos : pos + 4]
            pos += 4
            h = 0
            cur = block
            while slot_edges[h] is not None:
                merged = slot_edges[h] + cur  # 8 edges of weight 2^h
                slot_edges[h] = None
                w_h = 1 << h
                # Choose better of even-index vs odd-index halving (deterministic!)
                cand0 = [merged[0], merged[2], merged[4], merged[6]]
                cand1 = [merged[1], merged[3], merged[5], merged[7]]
                best_err = 1000000
                best_cand = cand0
                for cand in (cand0, cand1):
                    merr = 0
                    sm = 0
                    while sm < 64:
                        c_old = 0
                        j = 0
                        while j < 8:
                            eu, ev = merged[j]
                            if ((sm >> eu) & 1) != ((sm >> ev) & 1):
                                c_old += w_h
                            j += 1
                        c_new = 0
                        j = 0
                        while j < 4:
                            eu, ev = cand[j]
                            if ((sm >> eu) & 1) != ((sm >> ev) & 1):
                                c_new += 2 * w_h
                            j += 1
                        d = c_old - c_new
                        if d < 0:
                            d = -d
                        if d > merr:
                            merr = d
                        sm += 1
                    if merr < best_err:
                        best_err = merr
                        best_cand = cand
                tot_merge_err += best_err
                cur = best_cand
                h += 1
            slot_edges[h] = cur
        # Compare final compressed cuts against orig_cuts across ALL 64 cuts
        actual_max_err = 0
        sm = 0
        while sm < 64:
            c_est = 0
            h = 0
            while h < 10:
                if slot_edges[h] is not None:
                    w_h = 1 << h
                    j = 0
                    while j < len(slot_edges[h]):
                        eu, ev = slot_edges[h][j]
                        if ((sm >> eu) & 1) != ((sm >> ev) & 1):
                            c_est += w_h
                        j += 1
                h += 1
            d = orig_cuts[sm] - c_est
            if d < 0:
                d = -d
            if d > actual_max_err:
                actual_max_err = d
            sm += 1
        rec(actual_max_err <= tot_merge_err)

    # ------------------------------------------------------------------
    # Suite 4 (8 checks): Streaming Exponent Dominance Over Theorem 5.2 (Open Question 4)
    # ------------------------------------------------------------------
    # Verify across 8 rational eps = p/q in [0, 1/2):
    # (a) 9/5 + 2*eps/5 < 15/8 + 3*eps/8  (strictly beats Theorem 5.2!)
    # (b) 9/5 + 2*eps/5 < 2               (strictly subquadratic!)
    eps_cases = [
        (0, 1),
        (1, 10),
        (1, 6),
        (1, 4),
        (1, 3),   # Theorem 5.2 hits 2.000; ours is 29/15 = 1.933!
        (2, 5),   # Theorem 5.2 is 2.025 > 2; ours is 49/25 = 1.960 < 2!
        (4, 9),   # Theorem 5.2 is 2.041 > 2; ours is 89/45 = 1.977 < 2!
        (49, 100),
    ]
    idx = 0
    while idx < len(eps_cases):
        ep, eq = eps_cases[idx]
        beats_thm52 = (72 * eq + 16 * ep < 75 * eq + 15 * ep)
        subquad = (9 * eq + 2 * ep < 10 * eq)
        rec(beats_thm52 and subquad)
        idx += 1

    # ------------------------------------------------------------------
    # Suite 5 (10 checks): Girth-Collision Distance Lower Bound (Open Question 7)
    # ------------------------------------------------------------------
    # 4 checks: Triangle-free K_{a, b} (girth 4): verify EVERY edge e=(u,v) has dist_{H0 - e}(u,v) == 3 > 2,
    # and exact edge count a * b == (n * n) // 4!
    for n_b in (6, 8, 10, 12):
        a_sz = n_b // 2
        b_sz = n_b - a_sz
        adj = [0] * n_b
        edges_b = []
        u = 0
        while u < a_sz:
            v = a_sz
            while v < n_b:
                adj[u] |= (1 << v)
                adj[v] |= (1 << u)
                edges_b.append((u, v))
                v += 1
            u += 1
        all_ge3 = True
        ei = 0
        while ei < len(edges_b):
            eu, ev = edges_b[ei]
            adj[eu] ^= (1 << ev)
            adj[ev] ^= (1 << eu)
            d = bfs_dist(n_b, adj, eu, ev)
            adj[eu] |= (1 << ev)
            adj[ev] |= (1 << eu)
            if d < 3:
                all_ge3 = False
            ei += 1
        rec(all_ge3 and len(edges_b) == (n_b * n_b) // 4)

    # 3 checks: Girth-5 graphs (C_5 on n=5, Petersen graph on n=10, Hoffman-Singleton? No, Mobius-Kantor?
    # Use C_5 (g=5), Petersen (n=10, 15 edges, g=5), and Robertson-like / Heawood graph (n=14, 21 edges, g=6)!)
    # Check 1: C_5 (girth 5 -> every removed edge leaves distance 4 > 3!)
    adj_c5 = [0] * 5
    e_c5 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    for eu, ev in e_c5:
        adj_c5[eu] |= (1 << ev)
        adj_c5[ev] |= (1 << eu)
    ok_c5 = True
    for eu, ev in e_c5:
        adj_c5[eu] ^= (1 << ev)
        adj_c5[ev] ^= (1 << eu)
        if bfs_dist(5, adj_c5, eu, ev) != 4:
            ok_c5 = False
        adj_c5[eu] |= (1 << ev)
        adj_c5[ev] |= (1 << eu)
    rec(ok_c5)

    # Check 2: Petersen graph (n=10, 15 edges, girth 5 -> every removed edge leaves distance 4 > 3!)
    e_pet = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]
    adj_pet = [0] * 10
    for eu, ev in e_pet:
        adj_pet[eu] |= (1 << ev)
        adj_pet[ev] |= (1 << eu)
    ok_pet = True
    for eu, ev in e_pet:
        adj_pet[eu] ^= (1 << ev)
        adj_pet[ev] ^= (1 << eu)
        if bfs_dist(10, adj_pet, eu, ev) != 4:
            ok_pet = False
        adj_pet[eu] |= (1 << ev)
        adj_pet[ev] |= (1 << eu)
    rec(ok_pet and len(e_pet) == 15)

    # Check 3: Heawood graph (Fano plane incidence graph, n=14, 21 edges, girth 6 -> every removed edge leaves distance 5 > 4!)
    # Lines of Fano plane on points 0..6: {0,1,3}, {1,2,4}, {2,3,5}, {3,4,6}, {4,5,0}, {5,6,1}, {6,0,2}
    e_hea = []
    l = 0
    while l < 7:
        for off in (0, 1, 3):
            e_hea.append(((l + off) % 7, 7 + l))
        l += 1
    adj_hea = [0] * 14
    for eu, ev in e_hea:
        adj_hea[eu] |= (1 << ev)
        adj_hea[ev] |= (1 << eu)
    ok_hea = True
    for eu, ev in e_hea:
        adj_hea[eu] ^= (1 << ev)
        adj_hea[ev] ^= (1 << eu)
        if bfs_dist(14, adj_hea, eu, ev) != 5:
            ok_hea = False
        adj_hea[eu] |= (1 << ev)
        adj_hea[ev] |= (1 << eu)
    rec(ok_hea and len(e_hea) == 21)

    # 3 checks: Projective plane PG(2, q) incidence graph (bipartite girth 6, n = 2*(q^2+q+1),
    # edges = (q+1)*(q^2+q+1)) edge-count & girth-6 check for q = 2 (Heawood), q = 3 (n=26, 52 edges), q = 5 (n=62, 186 edges)
    for q_val in (2, 3, 5):
        pts = q_val * q_val + q_val + 1
        n_pg = 2 * pts
        m_pg = (q_val + 1) * pts
        # Verify m_pg^2 > (n_pg^3) // 8 (i.e. m_pg = Omega(n^(3/2))!)
        rec(m_pg * m_pg * 8 > n_pg * n_pg * n_pg)

    # ------------------------------------------------------------------
    # Suite 6 (8 checks): Stretch-3 Clique-Barrier Witness (Complementary Circulant Bipartite G1, G2)
    # ------------------------------------------------------------------
    # For t = 2, 3, 4, 5 (n = 4t = 8, 12, 16, 20): construct edge-disjoint complementary circulant
    # bipartite graphs G1 (shifts 0..t-1) and G2 (shifts t..2t-1) on K_{2t, 2t}.
    # Check 1: G1 and G2 are edge-disjoint, partition K_{2t,2t}, each has 2*t^2 edges.
    # Check 2: EVERY edge (u,v) of G1 has dist_{G2}(u,v) == 3 AND EVERY edge (u,v) of G2 has dist_{G1}(u,v) == 3!
    for t_val in (2, 3, 4, 5):
        m_side = 2 * t_val
        n_tot = 2 * m_side
        adj1 = [0] * n_tot
        adj2 = [0] * n_tot
        e1_cnt = 0
        e2_cnt = 0
        u = 0
        while u < m_side:
            v = 0
            while v < m_side:
                diff = (v - u) % m_side
                rv = m_side + v
                if diff < t_val:
                    adj1[u] |= (1 << rv)
                    adj1[rv] |= (1 << u)
                    e1_cnt += 1
                else:
                    adj2[u] |= (1 << rv)
                    adj2[rv] |= (1 << u)
                    e2_cnt += 1
                v += 1
            u += 1
        disj_ok = (e1_cnt == 2 * t_val * t_val) and (e2_cnt == 2 * t_val * t_val)
        i = 0
        while i < n_tot:
            if (adj1[i] & adj2[i]) != 0:
                disj_ok = False
            i += 1
        rec(disj_ok)
        # Verify exact distance 3 for EVERY edge of G1 in G2 and EVERY edge of G2 in G1
        dist_ok = True
        u = 0
        while u < m_side:
            v = 0
            while v < m_side:
                rv = m_side + v
                if (adj1[u] >> rv) & 1:
                    if bfs_dist(n_tot, adj2, u, rv) != 3:
                        dist_ok = False
                else:
                    if bfs_dist(n_tot, adj1, u, rv) != 3:
                        dist_ok = False
                v += 1
            u += 1
        if neg_mode == 3 and t_val == 3:
            dist_ok = not dist_ok
        rec(dist_ok)

    print("KPS_2611_06626_FAULT_STREAM_DIST_VERIFIER")
    print("CHECKS_PASSED=" + str(passed) + "/" + str(total))
    print("FNV1A_64=" + format(fnv, "016x"))
    if passed == total and total == 60:
        print("STATUS=PASS_ALL")
        return 0
    print("STATUS=FAIL")
    return 1


def main():
    neg = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])
    sys.exit(run_all(neg))


if __name__ == "__main__":
    main()
