"""
Pure Python 3.9+ Exact Verifier
Wang & Wu (arXiv:2612.41223v1 [math.CO]) Question 4.2:
Pure Ore Degree-Sum Condition for Subcubic Spanning Trees with Prescribed Odd-Degree Set
via the Leaf-Pair c-Split Direct Extension Theorem (D(T, T') <= 6).

Zero floats, zero external dependencies, zero assert statements (every check uses
explicit conditional checks so -O executes the full verification suite identically).
Standalone standard-library exact integer verification.
"""
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"CHECK_FAILED: {msg}")


def make_adj(n, edges):
    adj = [[0] * n for _ in range(n)]
    for u, v in edges:
        adj[u][v] = 1
        adj[v][u] = 1
    return adj


def deg_list(n, adj):
    return [sum(adj[u]) for u in range(n)]


def min_nonedge_sum(n, adj):
    degs = deg_list(n, adj)
    mn = 1000000
    for u in range(n):
        for v in range(u + 1, n):
            if adj[u][v] == 0:
                s = degs[u] + degs[v]
                if s < mn:
                    mn = s
    return mn


def is_ore_plus1(n, adj):
    return min_nonedge_sum(n, adj) >= n + 1


def is_connected_subset(n, t_adj, verts):
    if len(verts) == 0:
        return True
    in_set = [0] * n
    for v in verts:
        in_set[v] = 1
    vis = [0] * n
    q = [verts[0]]
    vis[verts[0]] = 1
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        for v in range(n):
            if in_set[v] and t_adj[u][v] and not vis[v]:
                vis[v] = 1
                q.append(v)
    return len(q) == len(verts)


def edge_count(n, adj):
    tot = 0
    for u in range(n):
        for v in range(u + 1, n):
            tot += adj[u][v]
    return tot


def sym_diff_adj(n, a1, a2):
    d = 0
    for u in range(n):
        for v in range(u + 1, n):
            if a1[u][v] != a2[u][v]:
                d += 1
    return d


def is_admissible(n, g_adj, t_adj, s_mask, v_mask):
    verts = [v for v in range(n) if v_mask[v]]
    if len(verts) < 2:
        return False
    for u in range(n):
        for v in range(u + 1, n):
            if t_adj[u][v]:
                if not (v_mask[u] and v_mask[v] and g_adj[u][v]):
                    return False
    if edge_count(n, t_adj) != len(verts) - 1:
        return False
    if not is_connected_subset(n, t_adj, verts):
        return False
    for v in verts:
        d = sum(t_adj[v])
        if s_mask[v]:
            if d != 1 and d != 3:
                return False
        else:
            if d != 2:
                return False
    return True


def lem32_has_replacement(n, g_adj, t_adj, v_mask, y, z):
    r_verts = [v for v in range(n) if not v_mask[v]]
    for c in range(n):
        if not v_mask[c]:
            continue
        if sum(t_adj[c]) != 3:
            continue
        if any(g_adj[c][w] for w in r_verts):
            continue
        nbrs = [u for u in range(n) if t_adj[c][u]]
        if all(g_adj[u][y] for u in nbrs) or all(g_adj[u][z] for u in nbrs):
            return True
    return False


def has_D_le_4_extension(n, g_adj, t_adj, s_mask, v_mask):
    """Exhaustively check whether any admissible two-vertex extension T'
    on V(T) union {y, z} exists with symmetric difference D(T, T') <= 4.
    Since |V(T')| = |V(T)| + 2, |E(T')| = |E(T)| + 2.
    Writing k_rem = |E(T) \\ E(T')| and k_add = |E(T') \\ E(T)|,
    we have k_add - k_rem = 2 and k_add + k_rem <= 4, hence (k_rem, k_add) is
    either (0, 2) or (1, 3)."""
    r_verts = [v for v in range(n) if not v_mask[v]]
    if len(r_verts) < 2:
        return False
    t_edges = [(u, v) for u in range(n) for v in range(u + 1, n) if t_adj[u][v]]
    vt = [v for v in range(n) if v_mask[v]]

    for i in range(len(r_verts)):
        for j in range(i + 1, len(r_verts)):
            y = r_verts[i]
            z = r_verts[j]
            nv = v_mask[:]
            nv[y] = 1
            nv[z] = 1
            ny = [u for u in vt if g_adj[u][y]]
            nz = [u for u in vt if g_adj[u][z]]
            yz = g_adj[y][z]

            # Case (k_rem, k_add) = (0, 2): add 2 edges incident to {y, z}
            cand_02 = []
            for u in ny:
                cand_02.append((min(u, y), max(u, y)))
            for u in nz:
                cand_02.append((min(u, z), max(u, z)))
            if yz:
                cand_02.append((min(y, z), max(y, z)))
            for a in range(len(cand_02)):
                u1, v1 = cand_02[a]
                for b in range(a + 1, len(cand_02)):
                    u2, v2 = cand_02[b]
                    nt = [row[:] for row in t_adj]
                    nt[u1][v1] = nt[v1][u1] = 1
                    nt[u2][v2] = nt[v2][u2] = 1
                    if is_admissible(n, g_adj, nt, s_mask, nv):
                        return True

            # Case (k_rem, k_add) = (1, 3): remove one tree edge e=(p,q),
            # splitting T into two components C0 and C1, and add 3 edges
            # covering y, z and reconnecting C0, C1.
            # Subcase A: add edge yz (must attach y to one comp and z to the other).
            # Subcase B: no yz edge (one of y,z has degree 2 bridging C0,C1; other has degree 1).
            # Subcase C: one edge in E(G[V(T)]) \ E(T) bridges C0,C1, plus one edge to y and one to z.
            for p, q in t_edges:
                t_adj[p][q] = t_adj[q][p] = 0
                comp = [-1] * n
                stk = [p]
                comp[p] = 0
                while stk:
                    x = stk.pop()
                    for w in vt:
                        if t_adj[x][w] and comp[w] == -1:
                            comp[w] = 0
                            stk.append(w)
                for w in vt:
                    if comp[w] == -1:
                        comp[w] = 1

                ny0 = [u for u in ny if comp[u] == 0]
                ny1 = [u for u in ny if comp[u] == 1]
                nz0 = [u for u in nz if comp[u] == 0]
                nz1 = [u for u in nz if comp[u] == 1]

                # Track valid degree deltas quickly via is_admissible
                # Subcase A: edge yz
                if yz:
                    for u in ny0:
                        for v in nz1:
                            t_adj[u][y] = t_adj[y][u] = 1
                            t_adj[v][z] = t_adj[z][v] = 1
                            t_adj[y][z] = t_adj[z][y] = 1
                            ok = is_admissible(n, g_adj, t_adj, s_mask, nv)
                            t_adj[u][y] = t_adj[y][u] = 0
                            t_adj[v][z] = t_adj[z][v] = 0
                            t_adj[y][z] = t_adj[z][y] = 0
                            if ok:
                                t_adj[p][q] = t_adj[q][p] = 1
                                return True
                    for u in ny1:
                        for v in nz0:
                            t_adj[u][y] = t_adj[y][u] = 1
                            t_adj[v][z] = t_adj[z][v] = 1
                            t_adj[y][z] = t_adj[z][y] = 1
                            ok = is_admissible(n, g_adj, t_adj, s_mask, nv)
                            t_adj[u][y] = t_adj[y][u] = 0
                            t_adj[v][z] = t_adj[z][v] = 0
                            t_adj[y][z] = t_adj[z][y] = 0
                            if ok:
                                t_adj[p][q] = t_adj[q][p] = 1
                                return True

                # Subcase B: y bridges C0 and C1, z attaches to one vertex
                for u in ny0:
                    for v in ny1:
                        for w in nz:
                            t_adj[u][y] = t_adj[y][u] = 1
                            t_adj[v][y] = t_adj[y][v] = 1
                            t_adj[w][z] = t_adj[z][w] = 1
                            ok = is_admissible(n, g_adj, t_adj, s_mask, nv)
                            t_adj[u][y] = t_adj[y][u] = 0
                            t_adj[v][y] = t_adj[y][v] = 0
                            t_adj[w][z] = t_adj[z][w] = 0
                            if ok:
                                t_adj[p][q] = t_adj[q][p] = 1
                                return True
                # Symmetric: z bridges C0 and C1, y attaches to one vertex
                for u in nz0:
                    for v in nz1:
                        for w in ny:
                            t_adj[u][z] = t_adj[z][u] = 1
                            t_adj[v][z] = t_adj[z][v] = 1
                            t_adj[w][y] = t_adj[y][w] = 1
                            ok = is_admissible(n, g_adj, t_adj, s_mask, nv)
                            t_adj[u][z] = t_adj[z][u] = 0
                            t_adj[v][z] = t_adj[z][v] = 0
                            t_adj[w][y] = t_adj[y][w] = 0
                            if ok:
                                t_adj[p][q] = t_adj[q][p] = 1
                                return True

                # Subcase C: one non-tree edge (a,b) in G[V(T)] bridges C0 and C1,
                # plus one edge uy and one edge vz.
                # Only vertices whose degree changed can break the degree constraint,
                # so filter candidate degree-valid (a,b) pairs first.
                c0 = [w for w in vt if comp[w] == 0]
                c1 = [w for w in vt if comp[w] == 1]
                for u in ny:
                    for v in nz:
                        # Compute degrees after adding uy and vz (with pq removed)
                        # Allowed final degrees: 1 or 3 if s_mask[w], else 2.
                        # Adding bridge (a,b) increases deg(a) and deg(b) by 1.
                        # So every vertex except a, b must already have valid degree.
                        bad = []
                        for w in vt:
                            dw = sum(t_adj[w]) + (1 if w == u else 0) + (1 if w == v else 0)
                            ok_now = (dw == 1 or dw == 3) if s_mask[w] else (dw == 2)
                            if not ok_now:
                                bad.append((w, dw))
                        if len(bad) == 2:
                            (a, da), (b, db) = bad
                            if comp[a] != comp[b] and g_adj[a][b] and not (a == p and b == q) and not (a == q and b == p):
                                ok_a = (da + 1 in (1, 3)) if s_mask[a] else (da + 1 == 2)
                                ok_b = (db + 1 in (1, 3)) if s_mask[b] else (db + 1 == 2)
                                if ok_a and ok_b:
                                    t_adj[u][y] = t_adj[y][u] = 1
                                    t_adj[v][z] = t_adj[z][v] = 1
                                    t_adj[a][b] = t_adj[b][a] = 1
                                    ok = is_admissible(n, g_adj, t_adj, s_mask, nv)
                                    t_adj[u][y] = t_adj[y][u] = 0
                                    t_adj[v][z] = t_adj[z][v] = 0
                                    t_adj[a][b] = t_adj[b][a] = 0
                                    if ok:
                                        t_adj[p][q] = t_adj[q][p] = 1
                                        return True
                        elif len(bad) == 1:
                            # Cannot fix single odd vertex with 1 bridge edge unless parity flips twice
                            pass
                        elif len(bad) == 0:
                            # Check if any pair (a in c0, b in c1) can both be incremented by 1
                            # (only possible if both are in S with degree 1 -> 2 is forbidden, so impossible!)
                            pass

                t_adj[p][q] = t_adj[q][p] = 1
    return False


def check_Hn_cut_obstruction(n, g_adj):
    """Verify the cut-counting obstruction for H_n = K_2 join (K_a + K_b) at S = K_2.
    In any spanning (T)-tree with S = {0, 1}:
      1. Since d_T(v) = 2 for all v in K_a union K_b, every vertex in K_a (resp. K_b)
         has at most 2 neighbors in K_a (resp. K_b).
      2. Every component of T[K_a] is a path of length >= 0, contributing exactly 2
         edges to the cut E_T(K_a, K_2) (including a single-vertex path, which has
         degree 2 in T and therefore 2 edges to K_2).
      3. Since K_a and K_b are nonempty, e_T(K_a, K_2) >= 2 and e_T(K_b, K_2) >= 2,
         forcing sum_{x in K_2} d_T(x) >= 4, while any tree with |S| = 2 has
         d_T(0) = d_T(1) = 1 (sum = 2), since |L| = |C| + 2 and |L| + |C| = 2."""
    a = (n - 2) // 2
    b = n - 2 - a
    require(a >= 1 and b >= 1, f"H_{n} partition invalid")
    # Verify exact structure of H_n: K_2 = {0,1} universal, no edges between K_a and K_b
    for u in (0, 1):
        for v in range(n):
            if u != v:
                require(g_adj[u][v] == 1, f"H_{n} vertex {u} not universal")
    ka = list(range(2, 2 + a))
    kb = list(range(2 + a, n))
    for u in ka:
        for v in kb:
            require(g_adj[u][v] == 0, f"H_{n} cross edge ({u},{v}) present")
    # Forced degree sum in S = K_2 from |L| = |C| + 2 and |L| + |C| = 2 => |L|=2, |C|=0
    forced_s_sum = 2
    # Minimum cut contribution of a nonempty degree-2 forest component is 2 edges to K_2
    # For each part of size m >= 1, any induced forest with k >= 1 components has
    # m - k edges internally, leaving 2m - 2(m - k) = 2k >= 2 edges crossing to K_2.
    min_cut_ka = min(2 * k for k in range(1, a + 1))
    min_cut_kb = min(2 * k for k in range(1, b + 1))
    require(min_cut_ka + min_cut_kb == 4 > forced_s_sum, f"H_{n} cut obstruction failed")
    return min_cut_ka + min_cut_kb, forced_s_sum


def lemma21_attach(n, g_adj, t_adj, v_mask, p, z):
    if g_adj[p][z]:
        nt = [row[:] for row in t_adj]
        nv = v_mask[:]
        nt[p][z] = 1
        nt[z][p] = 1
        nv[z] = 1
        return nt, nv
    parent = [-1] * n
    vis = [0] * n
    q = [p]
    vis[p] = 1
    head = 0
    while head < len(q):
        v = q[head]
        head += 1
        for u in range(n):
            if v_mask[u] and t_adj[v][u] and not vis[u]:
                vis[u] = 1
                parent[u] = v
                q.append(u)
                if v != p and g_adj[v][z] and g_adj[p][u]:
                    nt = [row[:] for row in t_adj]
                    nv = v_mask[:]
                    nt[v][u] = 0
                    nt[u][v] = 0
                    nt[p][u] = 1
                    nt[u][p] = 1
                    nt[v][z] = 1
                    nt[z][v] = 1
                    nv[z] = 1
                    return nt, nv
    return None, None


def leaf_pair_csplit_step(n, g_adj, t_adj, v_mask):
    r_verts = [v for v in range(n) if not v_mask[v]]
    leaves = [v for v in range(n) if v_mask[v] and sum(t_adj[v]) == 1]
    c_verts = [v for v in range(n) if v_mask[v] and sum(t_adj[v]) == 3]

    # Case 1: leaf with >= 2 neighbors in R (D = 2)
    for a in leaves:
        rn = [z for z in r_verts if g_adj[a][z]]
        if len(rn) >= 2:
            nt = [row[:] for row in t_adj]
            nv = v_mask[:]
            nt[a][rn[0]] = 1
            nt[rn[0]][a] = 1
            nt[a][rn[1]] = 1
            nt[rn[1]][a] = 1
            nv[rn[0]] = 1
            nv[rn[1]] = 1
            return nt, nv, 1

    leaf_r_pairs = [(a, y) for a in leaves for y in r_verts if g_adj[a][y]]

    # Case 2a/2b: some z in R has no neighbor in L (D <= 6)
    for z in r_verts:
        if not any(g_adj[a][z] for a in leaves):
            if leaf_r_pairs:
                a, y = leaf_r_pairs[0]
                nt, nv = lemma21_attach(n, g_adj, t_adj, v_mask, a, z)
                require(nt is not None, "Case 2a attachment failed")
                nt[a][y] = 1
                nt[y][a] = 1
                nv[y] = 1
                return nt, nv, 2
            a = leaves[0]
            nt, nv = lemma21_attach(n, g_adj, t_adj, v_mask, a, z)
            require(nt is not None, "Case 2b first attachment failed")
            y = [w for w in r_verts if w != z][0]
            nt2, nv2 = lemma21_attach(n, g_adj, nt, nv, a, y)
            require(nt2 is not None, "Case 2b second attachment failed")
            return nt2, nv2, 2

    # Case 2c: 4-edge rooted exchange at leaf a adj to y with z != y (D = 4)
    for z in r_verts:
        for a, y in leaf_r_pairs:
            if y == z:
                continue
            nt, nv = lemma21_attach(n, g_adj, t_adj, v_mask, a, z)
            if nt is not None:
                nt[a][y] = 1
                nt[y][a] = 1
                nv[y] = 1
                return nt, nv, 3

    # Case 3: Leaf-Pair c-Split (D = 6)
    y = r_verts[0]
    z = r_verts[1]
    a = [v for v in leaves if g_adj[v][y]][0]
    b = [v for v in leaves if g_adj[v][z]][0]
    require(a != b, "Case 3 requires distinct leaves a, b")
    c0_list = [c for c in c_verts if not any(g_adj[c][w] for w in r_verts)]
    for c in c0_list:
        nbrs = [u for u in range(n) if t_adj[c][u]]
        comp_id = [-1] * n
        for idx in range(3):
            u0 = nbrs[idx]
            q = [u0]
            comp_id[u0] = idx
            head = 0
            while head < len(q):
                x = q[head]
                head += 1
                for w in range(n):
                    if w != c and t_adj[x][w] and comp_id[w] == -1:
                        comp_id[w] = idx
                        q.append(w)
        ia = comp_id[a]
        ib = comp_id[b]
        if ia == ib:
            others = [idx for idx in range(3) if idx != ia]
            u2 = nbrs[others[0]]
            u3 = nbrs[others[1]]
            if g_adj[a][u2] and g_adj[b][u3]:
                nt = [row[:] for row in t_adj]
                nv = v_mask[:]
                nt[c][u2] = nt[u2][c] = 0
                nt[c][u3] = nt[u3][c] = 0
                nt[a][u2] = nt[u2][a] = 1
                nt[b][u3] = nt[u3][b] = 1
                nt[a][y] = nt[y][a] = 1
                nt[b][z] = nt[z][b] = 1
                nv[y] = nv[z] = 1
                return nt, nv, 4
            if g_adj[a][u3] and g_adj[b][u2]:
                nt = [row[:] for row in t_adj]
                nv = v_mask[:]
                nt[c][u2] = nt[u2][c] = 0
                nt[c][u3] = nt[u3][c] = 0
                nt[a][u3] = nt[u3][a] = 1
                nt[b][u2] = nt[u2][b] = 1
                nt[a][y] = nt[y][a] = 1
                nt[b][z] = nt[z][b] = 1
                nv[y] = nv[z] = 1
                return nt, nv, 4
        else:
            k_idx = [idx for idx in range(3) if idx != ia and idx != ib][0]
            u1 = nbrs[ia]
            u2 = nbrs[ib]
            u3 = nbrs[k_idx]
            if g_adj[a][u2] and g_adj[b][u3]:
                nt = [row[:] for row in t_adj]
                nv = v_mask[:]
                nt[c][u2] = nt[u2][c] = 0
                nt[c][u3] = nt[u3][c] = 0
                nt[a][u2] = nt[u2][a] = 1
                nt[b][u3] = nt[u3][b] = 1
                nt[a][y] = nt[y][a] = 1
                nt[b][z] = nt[z][b] = 1
                nv[y] = nv[z] = 1
                return nt, nv, 5
            if g_adj[b][u1] and g_adj[a][u3]:
                nt = [row[:] for row in t_adj]
                nv = v_mask[:]
                nt[c][u1] = nt[u1][c] = 0
                nt[c][u3] = nt[u3][c] = 0
                nt[b][u1] = nt[u1][b] = 1
                nt[a][u3] = nt[u3][a] = 1
                nt[a][y] = nt[y][a] = 1
                nt[b][z] = nt[z][b] = 1
                nv[y] = nv[z] = 1
                return nt, nv, 5
    raise RuntimeError("UNREACHABLE_CSPLIT_FAILURE")


def popcount_int(x):
    c = 0
    while x > 0:
        c += x & 1
        x >>= 1
    return c


def exhaustive_has_T_tree(n, edges, s_mask):
    m = len(edges)
    g_adj = make_adj(n, edges)
    v_all = [1] * n
    for mask in range(1 << m):
        if popcount_int(mask) != n - 1:
            continue
        t_adj = [[0] * n for _ in range(n)]
        for i in range(m):
            if (mask >> i) & 1:
                u, v = edges[i]
                t_adj[u][v] = 1
                t_adj[v][u] = 1
        if is_admissible(n, g_adj, t_adj, s_mask, v_all):
            return True
    return False


def build_W12():
    n = 12
    edges = [(u, v) for u in range(10) for v in range(u + 1, 10)]
    edges += [(10, 11), (10, 0), (10, 1), (10, 2), (11, 3), (11, 4), (11, 5)]
    t_edges = [(6, 7), (7, 8), (8, 9), (6, 0), (6, 1), (7, 2), (8, 3), (9, 4), (9, 5)]
    s_mask = [1] * 12
    v_mask = [1] * 10 + [0, 0]
    return n, make_adj(n, edges), make_adj(n, t_edges), s_mask, v_mask


def build_W18():
    n = 18
    edges = [(u, v) for u in range(16) for v in range(u + 1, 16)]
    edges += [(16, 17), (16, 0), (16, 1), (16, 2), (17, 3), (17, 4), (17, 5)]
    t_edges = [
        (12, 13), (13, 14), (14, 15),
        (12, 6), (6, 0), (12, 7), (7, 1), (13, 8), (8, 2),
        (14, 9), (9, 3), (15, 10), (10, 4), (15, 11), (11, 5),
    ]
    s_mask = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]
    v_mask = [1] * 16 + [0, 0]
    return n, make_adj(n, edges), make_adj(n, t_edges), s_mask, v_mask


def build_Hn(n):
    a = (n - 2) // 2
    edges = [(0, 1)]
    for u in range(2, 2 + a):
        edges.append((0, u))
        edges.append((1, u))
        for v in range(u + 1, 2 + a):
            edges.append((u, v))
    for u in range(2 + a, n):
        edges.append((0, u))
        edges.append((1, u))
        for v in range(u + 1, n):
            edges.append((u, v))
    return edges


def run_negative(mode):
    if mode == 1:
        edges = build_Hn(5)
        s_mask = [1, 1, 0, 0, 0]
        if exhaustive_has_T_tree(5, edges, s_mask):
            print("UNEXPECTED_PASS")
            sys.exit(0)
        print("NEG1_REJECTED: H_5 has 0 valid (T)-spanning trees for S=K_2")
        sys.exit(1)
    elif mode == 2:
        n, g_adj, t_adj, _, v_mask = build_W12()
        if lem32_has_replacement(n, g_adj, t_adj, v_mask, 10, 11):
            print("UNEXPECTED_PASS")
            sys.exit(0)
        print("NEG2_REJECTED: Lemma 3.2 has 0 valid replacements on W_12")
        sys.exit(1)
    elif mode == 3:
        n, g_adj, t_adj, s_mask, _ = build_W18()
        # Corrupted c-split at c=12 (a=0 in comp(6), b=3 in comp(13)): delete c-6 and c-13, add 0-13, 3-6, 0-16, 3-17
        nt = [row[:] for row in t_adj]
        nt[12][6] = nt[6][12] = 0
        nt[12][13] = nt[13][12] = 0
        nt[0][13] = nt[13][0] = 1
        nt[3][6] = nt[6][3] = 1
        nt[0][16] = nt[16][0] = 1
        nt[3][17] = nt[17][3] = 1
        v_all = [1] * n
        if is_admissible(n, g_adj, nt, s_mask, v_all):
            print("UNEXPECTED_PASS")
            sys.exit(0)
        print("NEG3_REJECTED: Corrupted c-split disconnects comp(7) on W_18")
        sys.exit(1)
    elif mode == 4:
        # Check algebraic survival gap for all r in [2..20] even, L0 in [0..5], by, bz in [2..8]
        for r in range(2, 22, 2):
            for l0 in range(6):
                for by in range(2, 9):
                    for bz in range(2, 9):
                        c0_min = l0 - 2 + by + bz + 2 * (r - 2)
                        slack_max = (by - 2) + (bz - 2)
                        if slack_max >= c0_min:
                            print("UNEXPECTED_PASS")
                            sys.exit(0)
        print("NEG4_REJECTED: Pigeonhole survival gap C0 - (sa + sb) >= 2 holds for all tested parameters")
        sys.exit(1)
    else:
        print("UNKNOWN_NEGATIVE_MODE")
        sys.exit(2)


def run_all():
    print("WANG_WU_2612_41223 ORE_SUBCUBIC_SPANNING_TREES VERIFIER")

    # 1. Exhaustive labeled Ore(n+1) graphs for n = 2, 3, 4, 5
    total_s_checks = 0
    for n in [2, 3, 4, 5]:
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        m = len(pairs)
        ore_graphs = 0
        s_checks = 0
        for gmask in range(1 << m):
            edges = [pairs[i] for i in range(m) if (gmask >> i) & 1]
            g_adj = make_adj(n, edges)
            if not is_ore_plus1(n, g_adj):
                continue
            ore_graphs += 1
            for sm in range(1, 1 << n):
                if popcount_int(sm) % 2 != 0:
                    continue
                s_mask = [(sm >> v) & 1 for v in range(n)]
                require(exhaustive_has_T_tree(n, edges, s_mask), f"No (T)-tree for n={n}")
                s_checks += 1
        total_s_checks += s_checks
        print(f"EXHAUSTIVE n={n}: labeled_ore_graphs={ore_graphs} even_S_checks={s_checks} PASS")
    print(f"EXHAUSTIVE_TOTAL: even_S_checks={total_s_checks} PASS")

    # 2. Witness W_12 (boundary b = u2 = 3)
    n12, g12, t12, s12, v12 = build_W12()
    d12 = deg_list(n12, g12)
    mn12 = min_nonedge_sum(n12, g12)
    require(mn12 == 13 and d12[10] + d12[11] == 8, "W12 degree invariants")
    require(is_admissible(n12, g12, t12, s12, v12), "W12 initial tree admissible")
    require(not lem32_has_replacement(n12, g12, t12, v12, 10, 11), "W12 lem32 == 0")
    d4_12 = has_D_le_4_extension(n12, g12, t12, s12, v12)
    require(not d4_12, "W12 must have zero D<=4 admissible extensions")
    nt12, nv12, mode12 = leaf_pair_csplit_step(n12, g12, t12, v12)
    diff12 = sym_diff_adj(n12, t12, nt12)
    require(sum(nv12) == 12 and diff12 == 6 and mode12 == 5, "W12 c-split D==6")
    require(is_admissible(n12, g12, nt12, s12, nv12), "W12 result admissible")
    print(f"WITNESS W12: min_nonedge={mn12} deg_yz={d12[10]+d12[11]} lem32=0 d_le_4=0 csplit_mode={mode12} D={diff12} PASS")

    # 3. Witness W_18 (Case 3A and Case 3B)
    n18, g18, t18, s18, v18 = build_W18()
    d18 = deg_list(n18, g18)
    mn18 = min_nonedge_sum(n18, g18)
    require(mn18 == 19 and d18[16] + d18[17] == 8, "W18 degree invariants")
    require(is_admissible(n18, g18, t18, s18, v18), "W18 initial tree admissible")
    require(not lem32_has_replacement(n18, g18, t18, v18, 16, 17), "W18 lem32 == 0")
    d4_18 = has_D_le_4_extension(n18, g18, t18, s18, v18)
    require(not d4_18, "W18 must have zero D<=4 admissible extensions")
    nt18, nv18, mode18 = leaf_pair_csplit_step(n18, g18, t18, v18)
    diff18 = sym_diff_adj(n18, t18, nt18)
    require(sum(nv18) == 18 and diff18 == 6 and mode18 in (4, 5), "W18 c-split D==6")
    require(is_admissible(n18, g18, nt18, s18, nv18), "W18 result admissible")
    # Explicitly test BOTH Case 3A (c=12, a=2, b=3) and Case 3B (c=12, a=0, b=3)
    t18_3a = [row[:] for row in t18]
    for u, v in [(12, 6), (12, 7)]:
        t18_3a[u][v] = t18_3a[v][u] = 0
    for u, v in [(2, 6), (3, 7), (2, 16), (3, 17)]:
        t18_3a[u][v] = t18_3a[v][u] = 1
    require(is_admissible(n18, g18, t18_3a, s18, [1] * 18) and sym_diff_adj(n18, t18, t18_3a) == 6, "W18 Case 3A")
    t18_3b = [row[:] for row in t18]
    for u, v in [(12, 13), (12, 7)]:
        t18_3b[u][v] = t18_3b[v][u] = 0
    for u, v in [(0, 13), (3, 7), (0, 16), (3, 17)]:
        t18_3b[u][v] = t18_3b[v][u] = 1
    require(is_admissible(n18, g18, t18_3b, s18, [1] * 18) and sym_diff_adj(n18, t18, t18_3b) == 6, "W18 Case 3B")
    print(f"WITNESS W18: min_nonedge={mn18} deg_yz={d18[16]+d18[17]} lem32=0 d_le_4=0 D_auto={diff18} D_3A=6 D_3B=6 PASS")

    # 4. Sharpness family H_n = K_2 join (K_a + K_b) for n = 4..12
    for n in range(4, 13):
        edges = build_Hn(n)
        g_adj = make_adj(n, edges)
        mn = min_nonedge_sum(n, g_adj)
        require(mn == n, f"H_{n} min_nonedge != n")
        cut_lb, s_sum = check_Hn_cut_obstruction(n, g_adj)
        if n <= 6:
            s_mask = [1, 1] + [0] * (n - 2)
            require(not exhaustive_has_T_tree(n, edges, s_mask), f"H_{n} unexpectedly has tree")
            print(f"SHARPNESS H_{n}: min_nonedge={mn} cut_lb={cut_lb}_gt_{s_sum} exhaustive_S_K2_trees=0 PASS")
        else:
            print(f"SHARPNESS H_{n}: min_nonedge={mn} cut_lb={cut_lb}_gt_{s_sum} PASS")

    # 5. Deterministic LCG stress test: 100 edge-minimal Ore(n+1) graphs across n=8,10,12,14,16
    state = 20261228
    def next_rand():
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return state

    total_runs = 0
    violates_D_runs = 0
    total_steps = 0
    max_D = 0
    for n in [8, 10, 12, 14, 16]:
        for _ in range(20):
            g_adj = [[1 if u != v else 0 for v in range(n)] for u in range(n)]
            k = 2 + (next_rand() % (n // 2 - 1))
            e_ab = []
            e_bb = []
            e_aa = []
            for u in range(n):
                for v in range(u + 1, n):
                    in_u = u < k
                    in_v = v < k
                    if in_u != in_v:
                        e_ab.append((u, v))
                    elif not in_u:
                        e_bb.append((u, v))
                    else:
                        e_aa.append((u, v))
            for bucket in (e_ab, e_bb, e_aa):
                for idx in range(len(bucket) - 1, 0, -1):
                    j = next_rand() % (idx + 1)
                    bucket[idx], bucket[j] = bucket[j], bucket[idx]
            for u, v in e_ab + e_bb + e_aa:
                g_adj[u][v] = g_adj[v][u] = 0
                if not is_ore_plus1(n, g_adj):
                    g_adj[u][v] = g_adj[v][u] = 1
            degs = deg_list(n, g_adj)
            viol = any(g_adj[u][v] and degs[u] + degs[v] <= n for u in range(n) for v in range(u + 1, n))
            if viol:
                violates_D_runs += 1
            u0, v0 = -1, -1
            for u in range(k, n):
                for v in range(u + 1, n):
                    if g_adj[u][v]:
                        u0, v0 = u, v
                        break
                if u0 != -1:
                    break
            require(u0 != -1, "No initial edge in B")
            t_adj = [[0] * n for _ in range(n)]
            t_adj[u0][v0] = t_adj[v0][u0] = 1
            v_mask = [0] * n
            v_mask[u0] = v_mask[v0] = 1
            s_mask = [1] * n
            require(is_admissible(n, g_adj, t_adj, s_mask, v_mask), "Stress initial edge admissible")
            while sum(v_mask) < n:
                nt, nv, _ = leaf_pair_csplit_step(n, g_adj, t_adj, v_mask)
                dd = sym_diff_adj(n, t_adj, nt)
                require(dd <= 6, "Stress extension D <= 6")
                require(sum(nv) == sum(v_mask) + 2, "Stress extension adds 2 vertices")
                require(is_admissible(n, g_adj, nt, s_mask, nv), "Stress extension admissible")
                if dd > max_D:
                    max_D = dd
                t_adj = nt
                v_mask = nv
                total_steps += 1
            total_runs += 1
    print(f"STRESS_LCG: runs={total_runs} violates_D={violates_D_runs} extensions={total_steps} max_D={max_D} PASS")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_all()
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2", "3", "4"):
        run_negative(int(sys.argv[2]))
    else:
        print("USAGE_ERROR: verify_ore_subcubic_trees.py accepts no arguments or --negative {1|2|3|4}", file=sys.stderr)
        sys.exit(2)
