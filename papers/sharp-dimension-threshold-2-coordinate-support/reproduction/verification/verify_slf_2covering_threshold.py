"""Exact zero-dependency verifier for the sharp n=6 threshold of 2-coordinate
support separability in self-loop-free asynchronous Boolean networks.

Checks:
  1. Exact-integer static AST audit (no float literals, no float() calls,
     no assert statements, no '/' or '//', no eval/exec).
  2. Exhaustive Q_4 vertex-isoperimetric profile mu_4(m) over all 65,536
     subsets and exact equality counts (including m=5: 16 closed 1-balls).
  3. Codimension-1 elimination of all |A| >= 11 in Q_5 (|N_1[A]| >= 24 > 22).
  4. Complete enumeration of all extremal 10-sets in Q_5 with |N_1[A]| <= 22:
     - Along a fixed coordinate: 80 (8,2) sets, 80 (2,8) sets, 80 (5,5) sets.
     - Across Q_5: exactly 240 distinct subsets, all with |N_1[A]| = 22,
       partitioned into exactly 80 edge-balls B_1(x) U B_1(y) (d_H(x,y)=1,
       2-edge-connected, missing 6 coordinate pairs) and 160 distance-2 double
       1-balls (d_H(x,y)=2, 6 degree-1 leaves, missing 3 coordinate pairs).
     - Zero of the 240 extremal sets are 2-covering.
  5. Cross-language pure-Python verification of the Projection Hull Exclusion
     Theorem for n = 2 (7 subsets), n = 3 (63 subsets), and n = 4 (4,095 subsets)
     (n = 5 is exhaustively verified across all 16,777,215 subsets by the
     companion C++20 verifier verify_projection_hull_exclusion.cpp).
  6. Sharp all-n >= 6 realization (n = 6..9) via twisted Gray 2n-cycle C_{2n}
     and 3-bit alternating shift s = e_0 ^ e_2 ^ e_4 (mask 21), including
     explicit self-loop-free asynchronous network construction and Tarjan
     BSCC verification at n = 6, 7.
  7. Spanning-tree cut bounds and connectivity ceilings for (2,2), (3,2),
     (4,2), (5,2), (5,3), and (6,2).
  8. Boundary flip when self-loops are permitted at n = 5 (C_10, C_10 ^ 5)
     with d_H = 1, plus negative and tampered controls.
"""

import ast
import hashlib
from itertools import combinations
import sys


def require(cond, msg):
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def popcount(x):
    return bin(x).count("1")


def proj_mask(states, coords):
    mask = 0
    for x in states:
        v = 0
        for idx, c in enumerate(coords):
            if (x >> c) & 1:
                v |= 1 << idx
        mask |= 1 << v
    return mask


def is_k_covering(states, n, k):
    full = (1 << (1 << k)) - 1
    for coords in combinations(range(n), k):
        if proj_mask(states, coords) != full:
            return False
    return True


def is_k_iso(A, B, n, k):
    for coords in combinations(range(n), k):
        if proj_mask(A, coords) != proj_mask(B, coords):
            return False
    return True


def twisted_gray_cycle(n):
    cyc = []
    for a in range(n + 1):
        cyc.append((1 << a) - 1)
    full = (1 << n) - 1
    for a in range(1, n):
        cyc.append(full ^ ((1 << a) - 1))
    return cyc


def min_hamming_dist(A, B):
    best = 999
    for u in A:
        for v in B:
            d = popcount(u ^ v)
            if d < best:
                best = d
    return best


def is_induced_cycle(cyc):
    L = len(cyc)
    if len(set(cyc)) != L:
        return False
    for idx in range(L):
        u = cyc[idx]
        nbrs = [v for v in cyc if popcount(u ^ v) == 1]
        if set(nbrs) != {cyc[(idx - 1) % L], cyc[(idx + 1) % L]}:
            return False
    return True


def build_async_bn_from_cycles(A, B, n):
    N = 1 << n
    setA = set(A)
    setB = set(B)
    AB = setA | setB
    succ = {}
    for cyc in (A, B):
        L = len(cyc)
        for idx in range(L):
            succ[cyc[idx]] = cyc[(idx + 1) % L]
    dist = [-1] * N
    q = []
    for x in sorted(AB):
        dist[x] = 0
        q.append(x)
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        for i in range(n):
            v = u ^ (1 << i)
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    F = [0] * n
    for i in range(n):
        bit = 1 << i
        for u in range(N):
            if (u >> i) & 1:
                continue
            v = u ^ bit
            if (u in setA and v in setB) or (u in setB and v in setA):
                # Self-loop required on cross-component edges: keep u at 0, v at 1
                F[i] |= 1 << v
                continue
            if u in AB and v in AB:
                val = 1 if succ[u] == v else 0
            elif u in AB and v not in AB:
                val = 0
            elif v in AB and u not in AB:
                val = 1
            else:
                if dist[u] > dist[v]:
                    val = 1
                elif dist[u] < dist[v]:
                    val = 0
                else:
                    # Equal BFS distance: orient max(u, v) -> min(u, v)
                    val = 0
            if val:
                F[i] |= (1 << u) | (1 << v)
    return tuple(F)


def is_self_loop_free(F, n):
    N = 1 << n
    for i in range(n):
        bit = 1 << i
        for x in range(N):
            if ((F[i] >> x) & 1) != ((F[i] >> (x ^ bit)) & 1):
                return False
    return True


def get_bsccs(F, n):
    N = 1 << n
    adj = [[] for _ in range(N)]
    for x in range(N):
        for i in range(n):
            if ((F[i] >> x) & 1) != ((x >> i) & 1):
                adj[x].append(x ^ (1 << i))
    idx_cnt = 0
    stack = []
    low = [-1] * N
    ind = [-1] * N
    on_st = [False] * N
    sccs = []
    for s in range(N):
        if ind[s] != -1:
            continue
        call_st = [(s, 0)]
        ind[s] = idx_cnt
        low[s] = idx_cnt
        idx_cnt += 1
        stack.append(s)
        on_st[s] = True
        while call_st:
            v, ei = call_st[-1]
            if ei < len(adj[v]):
                call_st[-1] = (v, ei + 1)
                w = adj[v][ei]
                if ind[w] == -1:
                    ind[w] = idx_cnt
                    low[w] = idx_cnt
                    idx_cnt += 1
                    stack.append(w)
                    on_st[w] = True
                    call_st.append((w, 0))
                elif on_st[w] and ind[w] < low[v]:
                    low[v] = ind[w]
            else:
                call_st.pop()
                if call_st:
                    p = call_st[-1][0]
                    if low[v] < low[p]:
                        low[p] = low[v]
                if low[v] == ind[v]:
                    scc = []
                    while True:
                        w = stack.pop()
                        on_st[w] = False
                        scc.append(w)
                        if w == v:
                            break
                    sccs.append(scc)
    bsccs = []
    for scc in sccs:
        sset = set(scc)
        if all(w in sset for v in scc for w in adj[v]):
            bsccs.append(sorted(scc))
    bsccs.sort()
    return bsccs


def spanning_tree_cut_bound(n, k):
    num = (1 << k) - 1
    ceil_val = divmod(num + k - 1, k)[0]
    return (1 << k) + (n - k) * ceil_val


def n1_q4_mask(mask):
    n1 = mask
    n1 |= ((mask & 0x5555) << 1) | ((mask & 0xAAAA) >> 1)
    n1 |= ((mask & 0x3333) << 2) | ((mask & 0xCCCC) >> 2)
    n1 |= ((mask & 0x0F0F) << 4) | ((mask & 0xF0F0) >> 4)
    n1 |= ((mask & 0x00FF) << 8) | ((mask & 0xFF00) >> 8)
    return n1


def closed_ball_q5(center):
    res = {center}
    for i in range(5):
        res.add(center ^ (1 << i))
    return res


def n1_q5_count(A_iter):
    N1 = set(A_iter)
    for u in A_iter:
        for i in range(5):
            N1.add(u ^ (1 << i))
    return len(N1)


def is_2_edge_connected(S_iter, n):
    S = sorted(S_iter)
    m = len(S)
    if m < 2:
        return False
    idx_map = {u: i for i, u in enumerate(S)}
    adj = [[] for _ in range(m)]
    edges = []
    for i, u in enumerate(S):
        for b in range(n):
            v = u ^ (1 << b)
            if v in idx_map and idx_map[v] > i:
                j = idx_map[v]
                adj[i].append(j)
                adj[j].append(i)
                edges.append((i, j))

    def is_conn(skip):
        vis = [False] * m
        st = [0]
        vis[0] = True
        cnt = 1
        while st:
            u = st.pop()
            for w in adj[u]:
                if skip is not None and ((u == skip[0] and w == skip[1]) or (u == skip[1] and w == skip[0])):
                    continue
                if not vis[w]:
                    vis[w] = True
                    cnt += 1
                    st.append(w)
        return cnt == m

    if not is_conn(None):
        return False
    for e in edges:
        if not is_conn(e):
            return False
    return True


def count_missing_2pairs(S_iter, n):
    full = 15
    missing = 0
    for pair in combinations(range(n), 2):
        if proj_mask(S_iter, pair) != full:
            missing += 1
    return missing


def verify_projection_hull_py(n):
    N = 1 << n
    pairs = list(combinations(range(n), 2))
    ball1 = [0] * N
    vsig = [0] * N
    punion = [[0] * 16 for _ in pairs]
    for x in range(N):
        b = 1 << x
        for i in range(n):
            b |= 1 << (x ^ (1 << i))
        ball1[x] = b
        sig = 0
        for p, (i, j) in enumerate(pairs):
            pat = ((x >> i) & 1) | (((x >> j) & 1) << 1)
            sig |= 1 << (4 * p + pat)
            for m in range(16):
                if (m >> pat) & 1:
                    punion[p][m] |= 1 << x
        vsig[x] = sig
    D = [x for x in range(N) if (x & 3) != 3]
    k = len(D)
    full_mask = (1 << N) - 1
    checked = 0
    hits = 0
    for s in range(1, 1 << k):
        checked += 1
        n1 = 0
        sigA = 0
        for idx in range(k):
            if (s >> idx) & 1:
                v = D[idx]
                n1 |= ball1[v]
                sigA |= vsig[v]
        H = full_mask
        for p in range(len(pairs)):
            pat4 = (sigA >> (4 * p)) & 15
            H &= punion[p][pat4]
        M = H & (~n1 & full_mask)
        if M:
            sigM = 0
            for x in range(N):
                if (M >> x) & 1:
                    sigM |= vsig[x]
            if sigM == sigA:
                hits += 1
    return checked, hits


def audit_5zero_ast(src_path):
    with open(src_path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=src_path)
    counts = {
        "float_lit": 0,
        "float_call": 0,
        "assert": 0,
        "div": 0,
        "floordiv": 0,
        "eval_exec": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_lit"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.Div):
            counts["div"] += 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                counts["float_call"] += 1
            elif node.func.id in ("eval", "exec"):
                counts["eval_exec"] += 1
    for k, v in counts.items():
        require(v == 0, "AST violation: " + k + "=" + str(v))
    return counts, hashlib.sha256(source.encode("utf-8")).hexdigest()



def is_connected_subset(mask: int, n: int) -> bool:
    """Return True iff the induced subgraph Q_n[mask] is connected (nonempty)."""
    if mask == 0:
        return False
    lsb = mask & -mask
    visited = lsb
    frontier = lsb
    while frontier:
        nxt = 0
        f = frontier
        while f:
            bit = f & -f
            f ^= bit
            v = bit.bit_length() - 1
            for j in range(n):
                nb = 1 << (v ^ (1 << j))
                if (mask & nb) and not (visited & nb):
                    visited |= nb
                    nxt |= nb
        frontier = nxt
    return visited == mask


def pair_support_signature(mask: int, n: int) -> int:
    """Bitmask of all 2-coordinate projection patterns present in mask."""
    sig = 0
    bit_pos = 0
    for i in range(n):
        for j in range(i + 1, n):
            seen = 0
            m = mask
            while m:
                b = m & -m
                m ^= b
                x = b.bit_length() - 1
                pat = ((x >> i) & 1) | (((x >> j) & 1) << 1)
                seen |= 1 << pat
            sig |= seen << bit_pos
            bit_pos += 4
    return sig


def verify_unrestricted_n2_n3() -> tuple:
    """Exhaustive check of unordered nonempty disjoint pairs {A,B} in Q_2 and Q_3."""
    res = []
    for n in (2, 3):
        full = (1 << (1 << n)) - 1
        sigs = [pair_support_signature(m, n) for m in range(full + 1)]
        conns = [is_connected_subset(m, n) for m in range(full + 1)]
        same_sup = 0
        both_conn = 0
        for a in range(1, full + 1):
            comp = full ^ a
            b = comp
            while b:
                if a < b and sigs[a] == sigs[b]:
                    same_sup += 1
                    if conns[a] and conns[b]:
                        both_conn += 1
                b = (b - 1) & comp
        res.append((n, same_sup, both_conn))
    return tuple(res)


def run_all_checks():
    counts, script_sha = audit_5zero_ast(__file__)
    print("AST_AUDIT_PASS:", counts)
    print("SCRIPT_SHA256:", script_sha)

    # 1. Spanning-tree cut bounds & connectivity ceilings
    require(spanning_tree_cut_bound(2, 2) == 4, "cut bound (2,2)")
    require(spanning_tree_cut_bound(3, 2) == 6, "cut bound (3,2)")
    require(spanning_tree_cut_bound(4, 2) == 8, "cut bound (4,2)")
    require(spanning_tree_cut_bound(5, 2) == 10, "cut bound (5,2)")
    require(spanning_tree_cut_bound(5, 3) == 14, "cut bound (5,3)")
    require(spanning_tree_cut_bound(6, 2) == 12, "cut bound (6,2)")
    require(2 * spanning_tree_cut_bound(2, 2) > (1 << 2) - 2, "ceil (2,2)")
    require(2 * spanning_tree_cut_bound(3, 2) > (1 << 3) - 3, "ceil (3,2)")
    require(2 * spanning_tree_cut_bound(4, 2) > (1 << 4) - 4, "ceil (4,2)")
    require(2 * spanning_tree_cut_bound(5, 3) > (1 << 5) - 5, "ceil (5,3)")
    print("BOUNDS_PASS: (2,2)=4 [8>2], (3,2)=6 [12>5], (4,2)=8 [16>12], (5,2)=10 [20<=27], (5,3)=14 [28>27], (6,2)=12")

    # 2. Exhaustive Q_4 vertex-isoperimetric profile (65,536 subsets)
    mu4 = [99] * 17
    eq_counts = [0] * 17
    size5_n1_11 = []
    for mask in range(1 << 16):
        m = popcount(mask)
        c = popcount(n1_q4_mask(mask))
        if c < mu4[m]:
            mu4[m] = c
            eq_counts[m] = 1
        elif c == mu4[m]:
            eq_counts[m] += 1
        if m == 5 and c == 11:
            size5_n1_11.append(mask)
    expected_mu4 = [0, 5, 8, 10, 11, 11, 13, 14, 14, 15, 15, 15, 16, 16, 16, 16, 16]
    require(mu4 == expected_mu4, "mu4 mismatch")
    require(len(size5_n1_11) == 16 and eq_counts[5] == 16, "size-5 balls count")
    require(eq_counts[2] == 80, "size-2 pairs count")
    print("Q4_HARPER_PASS: 65536 subsets checked, mu4 exact, eq(2)=80, eq(5)=16")

    # 3. Codimension-1 elimination of |A| >= 11 in Q_5
    for m in range(11, 33):
        for a0 in range(m + 1):
            a1 = m - a0
            if a0 > 16 or a1 > 16 or a0 < a1:
                continue
            lb = max(mu4[a0], a1) + max(mu4[a1], a0)
            require(lb >= 24, "expected lb >= 24 for |A|>=11")
    print("CODIM1_GE11_PASS: all |A|>=11 force |N_1[A]|>=24 (>22)")

    # 4. Complete extremal classification for |A| = 10, |N_1[A]| <= 22 in Q_5
    for a0 in range(5, 11):
        a1 = 10 - a0
        lb = max(mu4[a0], a1) + max(mu4[a1], a0)
        if a0 in (8, 5):
            require(lb == 22, "expected lb == 22 for (8,2) and (5,5)")
        else:
            require(lb >= 24, "expected lb >= 24 for non-extremal split")

    sets_82 = set()
    for u, v in combinations(range(16), 2):
        m1 = (1 << u) | (1 << v)
        m0 = n1_q4_mask(m1)
        if popcount(m0) == 8 and popcount(n1_q4_mask(m0)) == 14:
            A = frozenset([x for x in range(16) if (m0 >> x) & 1] + [16 + u, 16 + v])
            if n1_q5_count(A) <= 22:
                sets_82.add(A)

    sets_28 = set(frozenset(x ^ 16 for x in A) for A in sets_82)

    sets_55 = set()
    for m0 in size5_n1_11:
        for m1 in size5_n1_11:
            A = frozenset(
                [x for x in range(16) if (m0 >> x) & 1]
                + [16 + x for x in range(16) if (m1 >> x) & 1]
            )
            if n1_q5_count(A) <= 22:
                sets_55.add(A)

    require(len(sets_82) == 80 and len(sets_28) == 80 and len(sets_55) == 80, "split counts")
    all_ext = sets_82 | sets_28 | sets_55
    require(len(all_ext) == 240, "total extremal 10-sets must be 240")

    edge_balls = set()
    dist2_balls = set()
    for x, y in combinations(range(32), 2):
        d = popcount(x ^ y)
        if d == 1:
            edge_balls.add(frozenset(closed_ball_q5(x) | closed_ball_q5(y)))
        elif d == 2:
            dist2_balls.add(frozenset(closed_ball_q5(x) | closed_ball_q5(y)))

    require(len(edge_balls) == 80 and len(dist2_balls) == 160, "double-ball orbit sizes")
    require((edge_balls | dist2_balls) == all_ext, "exact double-ball classification")
    require(len(edge_balls & dist2_balls) == 0, "disjoint orbits")

    for A in edge_balls:
        require(n1_q5_count(A) == 22, "edge-ball N1 == 22")
        require(is_2_edge_connected(A, 5), "edge-ball is 2-edge-connected")
        require(count_missing_2pairs(A, 5) == 6, "edge-ball misses 6 pairs")
        require(not is_k_covering(A, 5, 2), "edge-ball not 2-covering")

    for A in dist2_balls:
        require(n1_q5_count(A) == 22, "dist2-ball N1 == 22")
        leaves = [u for u in A if sum(1 for b in range(5) if (u ^ (1 << b)) in A) == 1]
        require(len(leaves) == 6, "dist2-ball has 6 leaves")
        require(not is_2_edge_connected(A, 5), "dist2-ball not 2-edge-connected")
        require(count_missing_2pairs(A, 5) == 3, "dist2-ball misses 3 pairs")
        require(not is_k_covering(A, 5, 2), "dist2-ball not 2-covering")

    print("EXTREMAL_240_PASS: 240 extremal 10-sets = 80 edge-balls (miss 6 pairs) + 160 dist-2 balls (6 leaves, miss 3 pairs); 0 are 2-covering")

    # 5. Pure-Python cross-check of Projection Hull Exclusion for n = 2, 3, 4
    for n_dim, exp_cnt in ((2, 7), (3, 63), (4, 4095)):
        cnt, hits = verify_projection_hull_py(n_dim)
        require(cnt == exp_cnt and hits == 0, "projection hull py check failed for n=" + str(n_dim))
    print("PROJECTION_HULL_PY_N2_4_PASS: n=2 (7/7, 0 hits), n=3 (63/63, 0 hits), n=4 (4095/4095, 0 hits)")

    # 6. Sharp all-n >= 6 realization (n = 6..9) and explicit BSCC check (n = 6, 7)
    for n in (6, 7, 8, 9):
        A = twisted_gray_cycle(n)
        B = [x ^ 21 for x in A]
        require(len(A) == 2 * n and len(B) == 2 * n, "cycle size 2n")
        require(is_induced_cycle(A) and is_induced_cycle(B), "induced cycles")
        require(min_hamming_dist(A, B) == 2, "exact d_H == 2")
        require(is_k_covering(A, n, 2) and is_k_covering(B, n, 2), "2-covering")
        if n <= 7:
            F = build_async_bn_from_cycles(A, B, n)
            require(is_self_loop_free(F, n), "self-loop-free check")
            require(get_bsccs(F, n) == sorted([sorted(A), sorted(B)]), "exact BSCCs")
            if n == 6:
                require(not is_k_iso(A, B, 6, 3), "3-separable at n=6")
    print("REALIZATION_N6_9_PASS: C_{2n} and C_{2n}^21 verified for n=6..9; explicit self-loop-free BSCCs verified for n=6,7")

    # 7. Boundary flip with self-loops allowed at n = 5 (d_H = 1)
    A10 = twisted_gray_cycle(5)
    B10 = [x ^ 5 for x in A10]
    require(min_hamming_dist(A10, B10) == 1, "boundary d_H == 1")
    F5_loop = build_async_bn_from_cycles(A10, B10, 5)
    require(not is_self_loop_free(F5_loop, 5), "boundary requires self-loops")
    require(get_bsccs(F5_loop, 5) == sorted([sorted(A10), sorted(B10)]), "boundary BSCCs")
    require(is_k_covering(A10, 5, 2) and is_k_covering(B10, 5, 2), "boundary 2-covering")
    print("BOUNDARY_SELF_LOOP_PASS: n=5 with self-loops realizes (C_10, C_10^5) at d_H=1")

    # 7b. Unrestricted (self-loops allowed) impossibility at n = 2 and n = 3
    n23_res = verify_unrestricted_n2_n3()
    require(n23_res == ((2, 0, 0), (3, 1, 0)), "unrestricted n=2,3 check failed: " + str(n23_res))
    print("UNRESTRICTED_N2_N3_PASS: n=2 (same_support=0, both_connected=0), n=3 (same_support=1 [parity], both_connected=0)")

    # 8. Negative and tampered controls
    A14 = [1, 6, 8, 9, 11, 13, 18, 20, 21, 22, 23, 25, 29, 30]
    leaves14 = [u for u in A14 if sum(1 for v in A14 if popcount(u ^ v) == 1) <= 1]
    require(len(leaves14) == 6 and not is_2_edge_connected(A14, 5), "A14 fails 2-edge-connectivity")
    F6 = build_async_bn_from_cycles(twisted_gray_cycle(6), [x ^ 21 for x in twisted_gray_cycle(6)], 6)
    F6_tampered = (F6[0] ^ 1,) + F6[1:]
    require(not is_self_loop_free(F6_tampered, 6), "tampered F6 caught")
    print("CONTROLS_PASS: A14 leaves=6 (not 2-edge-connected); tampered F6 caught")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    run_all_checks()
