#!/usr/bin/env python3
"""Standalone Pure Python Verifier — Fractional Clustered Hadwiger Bounds.
Target: David R. Wood, "Hadwiger's Conjecture and Chordal Partitions" (arXiv:2612.31855v1 [math.CO])
Balanced-Core Oriented-Bridge Bound, Exact Star S_r(r-1), and Tree Inversion.
Quadratic Lower Bound & Closed-Form Two-Row Modified Latin Square Construction (r=4..20),
Binary Tree T_r vs Star S_r Topology Inversion, and End-to-End MCS Chordal Partition Verification.
"""
import sys


def verify_balanced_oriented_bound(r, neg_mode):
    worst = 0
    for t in range(2, r + 1):
        b = 2 * t - 3
        u = 3 * t - 6
        u_surv = u - (u // r)
        vc1 = (t - 1 if t == r else t) + u_surv
        vc2 = (t - 1) + u_surv if t >= 3 else 1
        c1_b = 0
        for c in range(r):
            s = 0
            for j in range(b):
                s += (c - j) % r
            if s > c1_b:
                c1_b = s
        c1 = vc1 + c1_b
        c2_b = 0
        for c in range(r):
            for js in range(b):
                s = 0
                for j in range(b):
                    if j != js:
                        s += (c - j) % r
                if s > c2_b:
                    c2_b = s
        c2 = vc2 + (r - 1) + c2_b
        cur = c1 if c1 > c2 else c2
        if cur > worst:
            worst = cur
    closed = r * r + 4 * r - 11 - ((3 * r - 6) // r)
    if neg_mode == 1 and r == 6:
        closed -= 1
    if worst != closed:
        return -1
    if worst >= 2 * r * r - r - 4:
        return -1
    return worst


def verify_star_closed_form(r, neg_mode):
    m = r - 1
    d0 = [c if c < m - 1 else m for c in range(m)]
    D = [[(c - 1 - j) % m for c in range(m)] for j in range(m)]
    if r % 2 == 0:
        k = (r - 2) // 2
        p0 = [0] * m
        p1 = [0] * m
        p0[0] = m - 1
        p1[m - 1] = m - 1
        p1[0] = k
        p0[m - 1] = k - 1
        for i in range(k - 1):
            c = 2 * i + 2
            p0[c] = i
            p1[c] = k + 1 + i
        for j in range(k):
            c = 2 * j + 1
            p0[c] = k + j
            p1[c] = j
        D[0] = p0
        D[m - 1] = p1
    else:
        k = (r - 3) // 2
        p0 = [0] * m
        p1 = [0] * m
        p0[0] = m - 1
        p1[m - 1] = m - 1
        p1[0] = k + 1
        p0[m - 1] = k - 1
        for i in range(k - 1):
            a = i
            b = k + 2 + i
            s = a + b
            c = (s - k) if s < 2 * k else ((s - k + 1) if s > 2 * k else k + 1)
            p0[c] = a
            p1[c] = b
        for j in range(k):
            a = k + j
            b = j + 1
            s = a + b
            c = (s - k) if s < 2 * k else ((s - k + 1) if s > 2 * k else k + 1)
            p0[c] = a
            p1[c] = b
        p0[k] = 2 * k
        p1[k] = 0
        D[0] = p0
        D[m - 1] = p1

    if neg_mode == 2 and r == 6:
        # Swap two entries in row 0 to break optimality
        D[0][1], D[0][4] = D[0][4], D[0][1]

    # Verify every row is a permutation of 0..m-1 with diagonal D[j][j] == m - 1
    for j in range(m):
        if D[j][j] != m - 1:
            return -1
        seen = [0] * m
        for c in range(m):
            v = D[j][c]
            if v < 0 or v >= m or seen[v] != 0:
                return -1
            seen[v] = 1

    # Explicitly reconstruct full Star S_r(r-1) omission array & check actual graph components!
    # Total vertices = 1 + r*(r-1): center 0 omits color 0; arm j (0..r-1) has vertices 1+j*(r-1) .. (j+1)*(r-1)
    # Last vertex of arm j is marked j.
    V = 1 + r * (r - 1)
    omit = [0] * V
    omit[0] = 0
    # Arm 0: internal vertices a = 0..r-3 omit color a+1; leaf omits 0
    for a in range(r - 2):
        omit[1 + a] = a + 1
    omit[1 + (r - 2)] = 0
    # Arm j (1..r-1): D[j-1][c] gives position a in 0..r-3 of color c+1 (for c+1 != j), leaf omits j
    for j in range(1, r):
        base = 1 + j * (r - 1)
        for c in range(m):
            pos = D[j - 1][c]
            if pos < r - 2:
                omit[base + pos] = c + 1
        omit[base + (r - 2)] = j

    # Exact BFS component size check on S_r(r-1) for EVERY color col in 0..r-1!
    max_comp = 0
    for col in range(r):
        vis = [0] * V
        for start in range(V):
            if omit[start] == col or vis[start]:
                continue
            q = [start]
            vis[start] = 1
            head = 0
            while head < len(q):
                u = q[head]
                head += 1
                # Neighbors of u in S_r(r-1)
                if u == 0:
                    for j in range(r):
                        nb = 1 + j * (r - 1)
                        if omit[nb] != col and not vis[nb]:
                            vis[nb] = 1
                            q.append(nb)
                else:
                    arm = (u - 1) // (r - 1)
                    off = (u - 1) % (r - 1)
                    if off == 0:
                        nb = 0
                        if omit[nb] != col and not vis[nb]:
                            vis[nb] = 1
                            q.append(nb)
                    else:
                        nb = u - 1
                        if omit[nb] != col and not vis[nb]:
                            vis[nb] = 1
                            q.append(nb)
                    if off < r - 2:
                        nb = u + 1
                        if omit[nb] != col and not vis[nb]:
                            vis[nb] = 1
                            q.append(nb)
            if len(q) > max_comp:
                max_comp = len(q)

    lb = 1 + (r * (r - 1) * (r - 2) // 2 + 1 + (r - 2)) // (r - 1)
    if max_comp != lb:
        return -1
    return max_comp


def verify_tree_witness(V, adj, marked, omit, r, max_allowed):
    for idx, v in enumerate(marked):
        if omit[v] != idx:
            return -1
    mx = 0
    for col in range(r):
        vis = [0] * V
        for s in range(V):
            if omit[s] == col or vis[s]:
                continue
            q = [s]
            vis[s] = 1
            h = 0
            while h < len(q):
                u = q[h]
                h += 1
                for w in adj[u]:
                    if omit[w] != col and not vis[w]:
                        vis[w] = 1
                        q.append(w)
            if len(q) > mx:
                mx = len(q)
    if mx > max_allowed:
        return -1
    return mx


def verify_end_to_end_graph(n, edges, r, neg_mode):
    # Full r-partition chordal decomposition + Balanced-Core Oriented-Bridge omission + exact MCS chordality + clustering
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    # Build r partitions P_0..P_{r-1} iteratively
    processed = [0] * n
    parts = [[] for _ in range(r)]  # list of vertex sets
    v_part = [[-1] * n for _ in range(r)]
    omit = [-1] * n

    while True:
        # Find an unprocessed component C
        start = -1
        for v in range(n):
            if not processed[v]:
                start = v
                break
        if start == -1:
            break
        # BFS component C of G - S
        C = [start]
        inC = [0] * n
        inC[start] = 1
        h = 0
        while h < len(C):
            u = C[h]
            h += 1
            for w in adj[u]:
                if not processed[w] and not inC[w]:
                    inC[w] = 1
                    C.append(w)
        # Active parts at C for each index i in 0..r-1
        active = [[] for _ in range(r)]
        for i in range(r):
            seen_p = set()
            for u in C:
                for w in adj[u]:
                    if processed[w]:
                        pid = v_part[i][w]
                        if pid not in seen_p:
                            seen_p.add(pid)
                            active[i].append(pid)

        def is_conn(Zset):
            if not Zset:
                return False
            Zlist = list(Zset)
            vis = {Zlist[0]}
            q = [Zlist[0]]
            hh = 0
            while hh < len(q):
                u = q[hh]
                hh += 1
                for w in adj[u]:
                    if w in Zset and w not in vis:
                        vis.add(w)
                        q.append(w)
            return len(vis) == len(Zset)

        def touches_part(Zset, i, pid):
            for u in Zset:
                for w in adj[u]:
                    if processed[w] and v_part[i][w] == pid:
                        return True
            return False

        Z = set(C)
        M_marks = {}  # vertex -> index i
        used_idx = {}  # index i -> pid

        while True:
            # Shrink Z greedily to inclusion-minimal connected subset containing M_marks and touching all unused active parts
            changed = True
            while changed:
                changed = False
                for x in sorted(Z):
                    if x in M_marks or len(Z) <= 1:
                        continue
                    Z2 = Z - {x}
                    if not is_conn(Z2):
                        continue
                    ok = True
                    for i in range(r):
                        if i in used_idx:
                            continue
                        for pid in active[i]:
                            if not touches_part(Z2, i, pid):
                                ok = False
                                break
                        if not ok:
                            break
                    if ok:
                        Z = Z2
                        changed = True
                        break
            if len(Z) == 1:
                break
            # Find an unmarked non-cutvertex of G[Z]
            non_cut = -1
            for x in sorted(Z):
                if x not in M_marks and is_conn(Z - {x}):
                    non_cut = x
                    break
            if non_cut == -1:
                break
            # Find unused index i and active part pid touched uniquely by non_cut
            found_i = -1
            found_pid = -1
            for i in range(r):
                if i in used_idx:
                    continue
                for pid in active[i]:
                    if not touches_part(Z - {non_cut}, i, pid):
                        found_i = i
                        found_pid = pid
                        break
                if found_i != -1:
                    break
            if found_i == -1:
                return -1
            M_marks[non_cut] = found_i
            used_idx[found_i] = found_pid

        # Assign omissions on H = G[Z] via Balanced-Core Oriented-Bridge!
        Zlist = sorted(Z)
        for v in Zlist:
            if v in M_marks:
                omit[v] = M_marks[v]
        # Identify D2 = unmarked vertices of degree 2 in G[Z]
        degZ = {}
        for v in Zlist:
            degZ[v] = sum(1 for w in adj[v] if w in Z)
        D2 = {v for v in Zlist if v not in M_marks and degZ[v] == 2}
        core_verts = [v for v in Zlist if v not in D2]
        # Cyclic omission on unmarked core vertices
        unm_core = [v for v in core_verts if v not in M_marks]
        for idx_u, v in enumerate(unm_core):
            omit[v] = idx_u % r
        # Extract maximal D2-paths and root core at first core vertex (BFS order), orient outward with cyclic shift s_j = j % r
        visited_d2 = set()
        # Compute BFS depth in G[Z] from core_verts[0] to orient paths outward
        depth = {core_verts[0]: 0}
        bq = [core_verts[0]]
        bh = 0
        while bh < len(bq):
            u = bq[bh]
            bh += 1
            for w in adj[u]:
                if w in Z and w not in depth:
                    depth[w] = depth[u] + 1
                    bq.append(w)
        bridge_idx = 0
        for v in sorted(D2):
            if v in visited_d2:
                continue
            # Trace maximal path of D2 vertices
            # Find endpoints in core
            nbs = [w for w in adj[v] if w in Z]
            # Walk left from nbs[0]
            left_path = []
            prev, cur = v, nbs[0]
            while cur in D2:
                left_path.append(cur)
                nxt = [w for w in adj[cur] if w in Z and w != prev][0]
                prev, cur = cur, nxt
            end_left = cur
            right_path = []
            prev, cur = v, nbs[1]
            while cur in D2:
                right_path.append(cur)
                nxt = [w for w in adj[cur] if w in Z and w != prev][0]
                prev, cur = cur, nxt
            end_right = cur
            full_path = list(reversed(left_path)) + [v] + right_path
            for w in full_path:
                visited_d2.add(w)
            if depth[end_left] > depth[end_right]:
                full_path.reverse()
            s_j = bridge_idx % r
            for a, w in enumerate(full_path):
                omit[w] = (s_j + a) % r
            bridge_idx += 1

        # Update S and r partitions
        for v in Zlist:
            processed[v] = 1
        for i in range(r):
            if i in used_idx:
                pid = used_idx[i]
                parts[i][pid].extend(Zlist)
                for v in Zlist:
                    v_part[i][v] = pid
            else:
                pid = len(parts[i])
                parts[i].append(list(Zlist))
                for v in Zlist:
                    v_part[i][v] = pid

    # Verify MCS chordality of EVERY quotient G / P_i (i = 0..r-1) and max clustering!
    max_cl = 0
    for i in range(r):
        np = len(parts[i])
        qadj = [set() for _ in range(np)]
        for u, v in edges:
            pu = v_part[i][u]
            pv = v_part[i][v]
            if pu != pv:
                qadj[pu].add(pv)
                qadj[pv].add(pu)
        # MCS chordality check
        label = [0] * np
        used = [0] * np
        order = []
        for _ in range(np):
            best = -1
            for x in range(np):
                if not used[x] and (best == -1 or label[x] > label[best]):
                    best = x
            used[best] = 1
            order.append(best)
            for y in qadj[best]:
                if not used[y]:
                    label[y] += 1
        pos = [0] * np
        for idx, x in enumerate(order):
            pos[x] = idx
        for x in order:
            earlier = [y for y in qadj[x] if pos[y] < pos[x]]
            if not earlier:
                continue
            pmax = earlier[0]
            for y in earlier[1:]:
                if pos[y] > pos[pmax]:
                    pmax = y
            for y in earlier:
                if y != pmax and y not in qadj[pmax]:
                    return -1
        # Exact part-internal clustering inside each P in P_i intersected with R_i = {v : omit[v] != i} (equals global monochromatic component size for that colour class in G[R_i] restricted to part P)
        for pid in range(np):
            pset = set(parts[i][pid])
            vis = set()
            for u in parts[i][pid]:
                if omit[u] == i or u in vis:
                    continue
                q = [u]
                vis.add(u)
                hh = 0
                while hh < len(q):
                    x = q[hh]
                    hh += 1
                    for y in adj[x]:
                        if y in pset and omit[y] != i and y not in vis:
                            vis.add(y)
                            q.append(y)
                if len(q) > max_cl:
                    max_cl = len(q)

    bound = r * r + 4 * r - 11 - ((3 * r - 6) // r)
    if neg_mode == 4 and r == 4:
        bound = max_cl - 1
    if max_cl > bound:
        return -1
    return max_cl


def run_all(neg_mode):
    # T1: Balanced-Core Oriented-Bridge exact upper bound verified for r = 3..20
    ub_vals = []
    for r in range(3, 21):
        val = verify_balanced_oriented_bound(r, neg_mode)
        if val < 0:
            sys.stderr.write("FAIL_T1_ORIENTED_BOUND\n")
            return 1
        ub_vals.append(val)

    # T2: Exact Star S_r(r-1) closed-form 2-row modified Latin square matching LB to +0 for r = 4..20
    star_vals = []
    for r in range(4, 21):
        val = verify_star_closed_form(r, neg_mode)
        if val < 0:
            sys.stderr.write("FAIL_T2_STAR_SHARP\n")
            return 1
        star_vals.append(val)

    # T3: Core-topology inversion witnesses: T_4(L=4) achieves clustering 4 (< 5 = S_4(4))!
    # Subdivide T_4 (4 marked leaves 0..3, internal 4,5; edges (4,0),(4,1),(4,5),(5,2),(5,3)) with 3 internal vertices per edge (L=4, V=21)
    # Build explicit T_4(L=4)
    edges_T4 = [(4, 0), (4, 1), (4, 5), (5, 2), (5, 3)]
    V_T4 = 6 + 5 * 3
    adj_T4 = [[] for _ in range(V_T4)]
    cur = 6
    for u, v in edges_T4:
        prev = u
        for _ in range(3):
            adj_T4[prev].append(cur)
            adj_T4[cur].append(prev)
            prev = cur
            cur += 1
        adj_T4[prev].append(v)
        adj_T4[v].append(prev)
    # Explicit omission achieving clustering 4 on T_4(L=4) (vs 5 on S_4(4)):
    # Core: o(0)=0, o(1)=1, o(2)=2, o(3)=3, o(4)=3, o(5)=3
    # Edge (4,0): [2, 1, 0]; (4,1): [0, 2, 1]; (4,5): [1, 0, 2]; (5,2): [0, 1, 2]; (5,3): [1, 2, 0]
    omit_T4 = [0, 1, 2, 3, 3, 3, 2, 1, 0, 0, 2, 1, 1, 0, 2, 0, 1, 2, 1, 2, 0]
    if neg_mode == 3:
        omit_T4[4] = 0
    cl_T4 = verify_tree_witness(V_T4, adj_T4, [0, 1, 2, 3], omit_T4, 4, 4)
    if cl_T4 != 4:
        sys.stderr.write("FAIL_T3_T4_INVERSION\n")
        return 1

    # Also verify explicit S_4(4)=5 witness (center o(0)=0; arms of length 4 ending at marked leaves 0..3)
    V_S44 = 1 + 4 * 4
    adj_S44 = [[] for _ in range(V_S44)]
    marked_S44 = []
    for arm_j in range(4):
        prev = 0
        for off in range(4):
            u = 1 + arm_j * 4 + off
            adj_S44[prev].append(u)
            adj_S44[u].append(prev)
            prev = u
        marked_S44.append(prev)
    omit_S44 = [0, 1, 2, 3, 0, 1, 2, 3, 1, 3, 2, 1, 2, 3, 2, 1, 3]
    cl_S44 = verify_tree_witness(V_S44, adj_S44, marked_S44, omit_S44, 4, 5)
    if cl_S44 != 5:
        sys.stderr.write("FAIL_T3_S44_WITNESS\n")
        return 1

    # T4: End-to-end exact MCS chordality + Balanced-Core Oriented-Bridge clustering on Petersen (n=10) & Mycielski4 (n=11) & LCG_24_35 (n=24)
    pet_edges = [
        (0,1),(1,2),(2,3),(3,4),(4,0),
        (5,7),(7,9),(9,6),(6,8),(8,5),
        (0,5),(1,6),(2,7),(3,8),(4,9),
    ]
    myc_edges = [
        (0,1),(1,2),(2,3),(3,4),(4,0),
        (5,1),(5,4),(6,0),(6,2),(7,1),(7,3),(8,2),(8,4),(9,3),(9,0),
        (10,5),(10,6),(10,7),(10,8),(10,9),
    ]
    # Deterministic LCG graph on 24 vertices
    st = 261231855
    lcg_edges = []
    for u in range(24):
        for v in range(u + 1, 24):
            st = (1103515245 * st + 12345) % 2147483648
            if st % 100 < 35:
                lcg_edges.append((u, v))

    e2e_max = []
    for r in (4, 5, 6):
        c_p = verify_end_to_end_graph(10, pet_edges, r, neg_mode)
        c_m = verify_end_to_end_graph(11, myc_edges, r, neg_mode)
        c_l = verify_end_to_end_graph(24, lcg_edges, r, neg_mode)
        if c_p < 0 or c_m < 0 or c_l < 0:
            sys.stderr.write("FAIL_T4_E2E\n")
            return 1
        e2e_max.append((r, c_p, c_m, c_l))

    print("STATUS=PASS_ALL")
    print(f"T1_BALANCED_ORIENTED_R3_TO_R8={ub_vals[0]},{ub_vals[1]},{ub_vals[2]},{ub_vals[3]},{ub_vals[4]},{ub_vals[5]}")
    print(f"T1_BALANCED_ORIENTED_R20={ub_vals[-1]}")
    print(f"T2_STAR_EXACT_R4_TO_R9={star_vals[0]},{star_vals[1]},{star_vals[2]},{star_vals[3]},{star_vals[4]},{star_vals[5]}")
    print(f"T2_STAR_EXACT_R20={star_vals[-1]}")
    print(f"T3_T4_L4_CLUSTER={cl_T4}")
    print(f"T3_S4_L4_WITNESS={cl_S44}")
    print(f"T4_E2E_R4={e2e_max[0][1]},{e2e_max[0][2]},{e2e_max[0][3]}")
    print(f"T4_E2E_R5={e2e_max[1][1]},{e2e_max[1][2]},{e2e_max[1][3]}")
    print(f"T4_E2E_R6={e2e_max[2][1]},{e2e_max[2][2]},{e2e_max[2][3]}")
    return 0


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        neg_mode = int(args[1])
    elif len(args) != 0:
        sys.stderr.write("BAD_ARGS\n")
        sys.exit(2)
    sys.exit(run_all(neg_mode))


if __name__ == "__main__":
    main()
