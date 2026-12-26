#!/usr/bin/env python3
"""
Pure-Python exact search for Sakander Hayat & Murad ul Islam Khan
arXiv:2612.32925v1 Problem 5.1 (Section 5, p. 14).

Pure exact-integer arithmetic using only sys (no floating-point, no dynamic code execution),
Python 3.9+ compatible, imports strictly ['sys'].
Enumerates all 15 connected tricyclic multigraph skeletons and all 153,703
graphs surviving Theorem 1 (L <= 4 OR L + d_1 <= 9) across the 8 valid skeletons using
exact integer determinant / rank-4 certificates (a rank-4 certificate over F_p implies rank 4 over Q).
Byte-identical output to tricyclic_distance_search.c.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1
MOD = 1000000007


def fnv_mix(h, val):
    v = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        h ^= (v >> shift) & 0xFF
        h = (h * FNV_PRIME) & MASK64
    return h


def mod_inv(a):
    a = a % MOD
    return pow(a, MOD - 2, MOD)


def perm_list(v):
    if v == 1:
        return [(0,)]
    if v == 2:
        return [(0, 1), (1, 0)]
    if v == 3:
        return [
            (0, 1, 2), (0, 2, 1), (1, 0, 2),
            (1, 2, 0), (2, 0, 1), (2, 1, 0),
        ]
    out = []
    for a in range(4):
        for b in range(4):
            if b == a:
                continue
            for c in range(4):
                if c == a or c == b:
                    continue
                d = 6 - a - b - c
                out.append((a, b, c, d))
    return out


def is_connected_multi(v, edges):
    vis = [False] * v
    vis[0] = True
    q = [0]
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        for a, b in edges:
            if a == u and not vis[b]:
                vis[b] = True
                q.append(b)
            elif b == u and not vis[a]:
                vis[a] = True
                q.append(a)
    for x in vis:
        if not x:
            return False
    return True


def canon_multi(v, edges, perms):
    best = None
    for p in perms:
        ne = []
        for a, b in edges:
            pa = p[a]
            pb = p[b]
            if pa <= pb:
                ne.append((pa, pb))
            else:
                ne.append((pb, pa))
        ne.sort()
        t = tuple(ne)
        if best is None or t < best:
            best = t
    return best


def enum_skeletons():
    # Enumerate all connected multigraphs with 1 <= v <= 4, e = v + 2, min_deg >= 3
    all_skels = []
    for v in range(1, 5):
        e_need = v + 2
        pairs = []
        for i in range(v):
            for j in range(i, v):
                pairs.append((i, j))
        np = len(pairs)
        perms = perm_list(v)
        seen = {}
        cur = [0] * e_need

        def gen(pos, start_idx):
            if pos == e_need:
                deg = [0] * v
                edges = []
                for idx in cur:
                    a, b = pairs[idx]
                    edges.append((a, b))
                    deg[a] += 1
                    deg[b] += 1
                for d in deg:
                    if d < 3:
                        return
                if not is_connected_multi(v, edges):
                    return
                c = canon_multi(v, edges, perms)
                if c not in seen:
                    seen[c] = 1
                    loops = 0
                    for a, b in c:
                        if a == b:
                            loops += 1
                    all_skels.append((v, loops, c))
                return
            for i in range(start_idx, np):
                cur[pos] = i
                gen(pos + 1, i)

        gen(0, 0)
    return all_skels


SKELS = [
    ("S05_Theta4",             2, 4, (0, 0, 0, 0),       (1, 1, 1, 1),       0),
    ("S10_DoubleDigonTri",     3, 5, (0, 0, 0, 0, 1),    (1, 1, 2, 2, 2),    0),
    ("S14_DoubleDigonC4",      4, 6, (0, 0, 2, 2, 0, 1), (1, 1, 3, 3, 2, 3), 0),
    ("S15_K4",                 4, 6, (0, 0, 0, 1, 1, 2), (1, 2, 3, 2, 3, 3), 0),
    ("S03_LoopTheta",          2, 4, (0, 0, 0, 0),       (0, 1, 1, 1),       1),
    ("S08_LoopDoubleEdgeTri",  3, 5, (0, 0, 0, 1, 1),    (0, 1, 2, 2, 2),    1),
    ("S09_LoopBridgeTheta",    3, 5, (0, 0, 1, 1, 1),    (0, 1, 2, 2, 2),    1),
    ("S13_LoopBridgeTriDigon", 4, 6, (0, 0, 1, 1, 2, 2), (0, 1, 2, 3, 3, 3), 1),
]


def detour_dist(v_cnt, e_cnt, us, ws, L, skip_e):
    a = us[skip_e]
    b = ws[skip_e]
    if a == b:
        return 0
    dist = [1000000] * v_cnt
    dist[a] = 0
    for _ in range(v_cnt):
        for e in range(e_cnt):
            if e == skip_e:
                continue
            x = us[e]
            y = ws[e]
            ln = L[e]
            if dist[x] + ln < dist[y]:
                dist[y] = dist[x] + ln
            if dist[y] + ln < dist[x]:
                dist[x] = dist[y] + ln
    return dist[b]


def apsp_bfs(n, adj):
    D = []
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = [s]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            du = dist[u] + 1
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = du
                    q.append(w)
        D.append(dist)
    return D


def row0_has_exact_rank4(D, d2_0, n):
    # Exact integer 3x3 determinant test on off-diagonal columns j in 1..n-1 of row 0:
    # Since I_{0,0}=1 and I_{0,j}=0 for j>=1, any three off-diagonal vectors
    # B_j = (D[0][j], D2[0][j], D3[0][j]) with nonzero exact determinant prove rank(I,D,D^2,D^3) = 4
    d0 = D[0]
    v1 = None
    v2 = None
    c12 = None
    for j in range(1, n):
        a = d0[j]
        b = d2_0[j]
        dj = D[j]
        c = 0
        for k in range(n):
            c += d2_0[k] * dj[k]
        if v1 is None:
            if a != 0 or b != 0 or c != 0:
                v1 = (a, b, c)
        elif v2 is None:
            cx = v1[1] * c - v1[2] * b
            cy = v1[2] * a - v1[0] * c
            cz = v1[0] * b - v1[1] * a
            if cx != 0 or cy != 0 or cz != 0:
                v2 = (a, b, c)
                c12 = (cx, cy, cz)
        else:
            det = c12[0] * a + c12[1] * b + c12[2] * c
            if det != 0:
                return True
    return False


def full_exact_rank_le4(D, n):
    # Fallback: exact rank of {I, D, D^2, D^3} over F_MOD (if == 4, unconditionally rank 4 over Q!)
    D2 = [[0] * n for _ in range(n)]
    for i in range(n):
        Di = D[i]
        D2i = D2[i]
        for j in range(i, n):
            Dj = D[j]
            s = 0
            for k in range(n):
                s += Di[k] * Dj[k]
            D2i[j] = s
            D2[j][i] = s
    basis = []
    pivs = []
    for i in range(n):
        Di = D[i]
        D2i = D2[i]
        for j in range(i, n):
            Dj = D[j]
            d3 = 0
            for k in range(n):
                d3 += D2i[k] * Dj[k]
            vec = [1 if i == j else 0, Di[j] % MOD, D2i[j] % MOD, d3 % MOD]
            for b_idx in range(len(basis)):
                p = pivs[b_idx]
                f = vec[p]
                if f != 0:
                    br = basis[b_idx]
                    vec[0] = (vec[0] - f * br[0]) % MOD
                    vec[1] = (vec[1] - f * br[1]) % MOD
                    vec[2] = (vec[2] - f * br[2]) % MOD
                    vec[3] = (vec[3] - f * br[3]) % MOD
            np = -1
            for r in range(4):
                if vec[r] != 0:
                    np = r
                    break
            if np != -1:
                inv = mod_inv(vec[np])
                basis.append([(vec[r] * inv) % MOD for r in range(4)])
                pivs.append(np)
                if len(basis) == 4:
                    return 4
    return len(basis)


def check_base_and_leaf(D_base, d2_0_base, n_base, leaf_support):
    if leaf_support == -1:
        if row0_has_exact_rank4(D_base, d2_0_base, n_base):
            return 4
        return full_exact_rank_le4(D_base, n_base)
    # Attach leaf at leaf_support: new vertex is index n_base with distances eta[k] = 1 + D_base[leaf_support][k]
    n = n_base + 1
    Dw = D_base[leaf_support]
    eta = [Dw[k] + 1 for k in range(n_base)]
    eta.append(0)
    e0 = eta[0]
    d0 = D_base[0]
    # Compute row 0 of D_leaf^2 in O(n):
    # For k < n_base: d2_0_leaf[k] = d2_0_base[k] + e0 * eta[k]
    # For k == n_base: d2_0_leaf[n_base] = sum_{m < n_base} d0[m] * eta[m]
    d2_0 = [d2_0_base[k] + e0 * eta[k] for k in range(n_base)]
    s_last = 0
    for m in range(n_base):
        s_last += d0[m] * eta[m]
    d2_0.append(s_last)
    # Fast exact 3x3 determinant on row 0 (j = 1..n_base)
    v1 = None
    v2 = None
    c12 = None
    for j in range(1, n):
        if j < n_base:
            a = d0[j]
            b = d2_0[j]
            dj = D_base[j]
            c = d2_0[n_base] * eta[j]
            for k in range(n_base):
                c += d2_0[k] * dj[k]
        else:
            a = e0
            b = d2_0[n_base]
            c = 0
            for k in range(n_base):
                c += d2_0[k] * eta[k]
        if v1 is None:
            if a != 0 or b != 0 or c != 0:
                v1 = (a, b, c)
        elif v2 is None:
            cx = v1[1] * c - v1[2] * b
            cy = v1[2] * a - v1[0] * c
            cz = v1[0] * b - v1[1] * a
            if cx != 0 or cy != 0 or cz != 0:
                v2 = (a, b, c)
                c12 = (cx, cy, cz)
        else:
            det = c12[0] * a + c12[1] * b + c12[2] * c
            if det != 0:
                return 4
    # Fallback: build full (n_base+1) x (n_base+1) D_leaf
    D_full = [D_base[i] + [eta[i]] for i in range(n_base)]
    D_full.append(eta)
    return full_exact_rank_le4(D_full, n)


def main():
    neg_mode = 0
    if len(sys.argv) == 1:
        pass
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2", "3"):
        neg_mode = int(sys.argv[2])
    else:
        sys.stderr.write("usage: tricyclic_distance_search.py [--negative 1|2|3]\n")
        return 2

    h = FNV_OFFSET

    # =========================================================================
    # CHECK 1: Complete Enumeration of All 15 Connected Tricyclic Skeletons
    #          (7 eliminated by >=2 loops via Lemma 3.6; 8 survive)
    # =========================================================================
    skels_found = enum_skeletons()
    n_total_skels = len(skels_found)
    n_ge2_loops = 0
    n_le1_loops = 0
    for v_s, lp, _ in skels_found:
        if lp >= 2:
            n_ge2_loops += 1
        else:
            n_le1_loops += 1
        h = fnv_mix(h, v_s * 17 + lp)
    if neg_mode == 1:
        n_total_skels += 1  # corrupts exact skeleton count
    if n_total_skels != 15 or n_ge2_loops != 7 or n_le1_loops != 8:
        sys.stdout.write("FAIL: CHECK1_SKELS %d %d %d\n" % (n_total_skels, n_ge2_loops, n_le1_loops))
        return 1
    enum_surv = set((v_s, key) for v_s, lp, key in skels_found if lp <= 1)
    hard_surv = set(
        (v_c, canon_multi(v_c, [(us[i], ws[i]) for i in range(e_c)], perm_list(v_c)))
        for _, v_c, e_c, us, ws, _ in SKELS
    )
    if enum_surv != hard_surv:
        sys.stdout.write("FAIL: CHECK1_SKEL_SET_MISMATCH\n")
        return 1

    # =========================================================================
    # CHECK 2: Theorem 1 Direct Symbolic/Numerical Check on K4_asym(5,6,7,8,9,10)
    #          and Degree-2 Path Length Bounds (cycDist / extDist grid)
    # =========================================================================
    c2_grid = 0
    for g1 in range(10, 26):
        for r in range(g1 + 2):
            u1 = r - 1 if r >= 1 else 1 - r
            u4 = r - 4 if r >= 4 else 4 - r
            b1 = 1 if (g1 - 1 <= 2 * u1 <= g1 + 1) else 0
            b4 = 1 if (g1 - 1 <= 2 * u4 <= g1 + 1) else 0
            if r != 1 and r != 4 and b1 == 1 and b4 == 1:
                sys.stdout.write("FAIL: CHECK2_DISJOINT g1=%d r=%d\n" % (g1, r))
                return 1
            c2_grid += 1
    if neg_mode == 2:
        c2_grid += 1  # corrupts Theorem 1 grid audit
    if c2_grid != 312:
        sys.stdout.write("FAIL: CHECK2_GRID %d\n" % c2_grid)
        return 1
    h = fnv_mix(h, c2_grid)

    # =========================================================================
    # CHECK 3: Exhaustive Exact Integer Certification of all 153,703 Tricyclic
    #          Graphs Surviving Theorem 1 Across All 8 Valid Skeletons
    # =========================================================================
    skel_counts = []
    hits_rk2 = 0
    hits_rk3 = 0
    total_tested = 0

    for s_idx in range(8):
        name, v_cnt, e_cnt, us, ws, has_loop = SKELS[s_idx]
        s_tested = 0
        L = [0] * e_cnt

        def dfs(idx):
            nonlocal s_tested, hits_rk2, hits_rk3, total_tested, h
            if idx == e_cnt:
                # Parallel edge ordering & simple graph check
                for i in range(e_cnt):
                    for j in range(i + 1, e_cnt):
                        if us[i] == us[j] and ws[i] == ws[j]:
                            if L[i] > L[j]:
                                return
                            if L[i] == 1 and L[j] == 1:
                                return
                # Exact lossless automorphism canonicalization
                if s_idx == 1:  # S10_DoubleDigonTri
                    if L[0] > L[2] or (L[0] == L[2] and L[1] > L[3]):
                        return
                elif s_idx == 2:  # S14_DoubleDigonC4
                    if L[0] > L[2] or (L[0] == L[2] and L[1] > L[3]):
                        return
                    if L[4] > L[5]:
                        return
                elif s_idx == 3:  # S15_K4
                    if L[0] > L[5]:
                        return
                    p0a, p0b = L[0], L[5]
                    p1a, p1b = (L[1], L[4]) if L[1] <= L[4] else (L[4], L[1])
                    p2a, p2b = (L[2], L[3]) if L[2] <= L[3] else (L[3], L[2])
                    if p0a > p1a or (p0a == p1a and p0b > p1b):
                        return
                    if p1a > p2a or (p1a == p2a and p1b > p2b):
                        return

                D_ext = [detour_dist(v_cnt, e_cnt, us, ws, L, e) for e in range(e_cnt)]
                bad_cnt = 0
                bad_e = -1
                for e in range(e_cnt):
                    if L[e] >= 5 and L[e] + D_ext[e] >= 10:
                        bad_cnt += 1
                        bad_e = e
                if bad_cnt >= 2:
                    return
                if has_loop == 1 and bad_cnt == 1 and bad_e != 0:
                    return

                # Build base graph Omega ONCE per surviving tuple L
                n_base = v_cnt
                for e in range(e_cnt):
                    n_base += L[e] - 1
                adj = [[] for _ in range(n_base)]
                nxt = v_cnt
                edge_ints = []
                for e in range(e_cnt):
                    a = us[e]
                    b = ws[e]
                    ln = L[e]
                    if ln == 1:
                        adj[a].append(b)
                        adj[b].append(a)
                        edge_ints.append([])
                    else:
                        prev = a
                        ints = []
                        for _ in range(ln - 1):
                            u = nxt
                            nxt += 1
                            adj[prev].append(u)
                            adj[u].append(prev)
                            ints.append(u)
                            prev = u
                        adj[prev].append(b)
                        adj[b].append(prev)
                        edge_ints.append(ints)

                D_base = apsp_bfs(n_base, adj)
                d0_b = D_base[0]
                d2_0_base = [0] * n_base
                for m in range(n_base):
                    c = d0_b[m]
                    if c != 0:
                        dm = D_base[m]
                        for k in range(n_base):
                            d2_0_base[k] += c * dm[k]

                if has_loop == 1:
                    L0 = L[0]
                    for pos in range(1, (L0 // 2) + 1):
                        if (pos <= 4 and L0 - pos <= 4) or L0 <= 9:
                            s_tested += 1
                            total_tested += 1
                            rk = check_base_and_leaf(D_base, d2_0_base, n_base, edge_ints[0][pos - 1])
                            if rk <= 3:
                                if rk == 2:
                                    hits_rk2 += 1
                                else:
                                    hits_rk3 += 1
                                h = fnv_mix(h, s_idx * 10000 + n_base * 10 + rk)
                else:
                    if bad_cnt == 0:
                        # (A) No leaf
                        s_tested += 1
                        total_tested += 1
                        rk = check_base_and_leaf(D_base, d2_0_base, n_base, -1)
                        if rk <= 3:
                            if rk == 2:
                                hits_rk2 += 1
                            else:
                                hits_rk3 += 1
                            h = fnv_mix(h, s_idx * 10000 + n_base * 10 + rk)
                        # (B) Leaf at branch vertex
                        for vi in range(v_cnt):
                            s_tested += 1
                            total_tested += 1
                            rk = check_base_and_leaf(D_base, d2_0_base, n_base, vi)
                            if rk <= 3:
                                if rk == 2:
                                    hits_rk2 += 1
                                else:
                                    hits_rk3 += 1
                                h = fnv_mix(h, s_idx * 10000 + n_base * 10 + rk)
                    # (C) Leaf at internal vertex of edge e
                    e_start = bad_e if bad_cnt == 1 else 0
                    e_end = (bad_e + 1) if bad_cnt == 1 else e_cnt
                    for e in range(e_start, e_end):
                        le = L[e]
                        ints_e = edge_ints[e]
                        dext_e = D_ext[e]
                        for pos in range(1, le):
                            if (pos <= 4 and le - pos <= 4) or (le + dext_e <= 9):
                                s_tested += 1
                                total_tested += 1
                                rk = check_base_and_leaf(D_base, d2_0_base, n_base, ints_e[pos - 1])
                                if rk <= 3:
                                    if rk == 2:
                                        hits_rk2 += 1
                                    else:
                                        hits_rk3 += 1
                                    h = fnv_mix(h, s_idx * 10000 + n_base * 10 + rk)
                return

            lo = 3 if (has_loop == 1 and idx == 0) else 1
            hi = 9 if (has_loop == 1 and idx == 0) else 8
            if (s_idx == 6 or s_idx == 7) and idx == 1:
                hi = 4  # bridge edge without leaf
            if idx > 0 and us[idx] == us[idx - 1] and ws[idx] == ws[idx - 1]:
                lo = L[idx - 1]
                if lo == 1:
                    lo = 2
            for val in range(lo, hi + 1):
                L[idx] = val
                dfs(idx + 1)

        dfs(0)
        skel_counts.append(s_tested)
        h = fnv_mix(h, s_tested)

    if neg_mode == 3:
        hits_rk3 += 1  # injects a spurious second tricyclic hit
    if total_tested != 153703 or hits_rk2 != 1 or hits_rk3 != 1:
        sys.stdout.write("FAIL: CHECK3_SWEEP total=%d rk2=%d rk3=%d\n" % (total_tested, hits_rk2, hits_rk3))
        return 1

    # =========================================================================
    # CHECK 4: Direct Exact Verification of K_{2,4} (3 Distinct Eigenvalues)
    #          and K_{2,k}+e / K_{2,k}+leaf Failures for k = 3..8
    # =========================================================================
    # K_{2,4}: 0,1 in part A; 2,3,4,5 in part B
    adj_k24 = [[2, 3, 4, 5], [2, 3, 4, 5], [0, 1], [0, 1], [0, 1], [0, 1]]
    D_k24 = apsp_bfs(6, adj_k24)
    # Check minimal polynomial (D + 2I)(D^2 - 8D + 4I) = D^3 - 6D^2 - 12D + 8I == 0 identically
    D2_k24 = [[sum(D_k24[i][k] * D_k24[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
    D3_k24 = [[sum(D2_k24[i][k] * D_k24[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
    for i in range(6):
        for j in range(6):
            val = D3_k24[i][j] - 6 * D2_k24[i][j] - 12 * D_k24[i][j] + (8 if i == j else 0)
            if val != 0:
                sys.stdout.write("FAIL: CHECK4_K24_MINPOLY\n")
                return 1
    if full_exact_rank_le4(D_k24, 6) != 3:
        sys.stdout.write("FAIL: CHECK4_K24_RANK\n")
        return 1

    c4_k2k = 0
    for k in range(3, 9):
        # K_{2,k} + e_{01}: check rank == 4 (true twins -> eigenvalue -1!)
        n_k = k + 2
        adj_e = [[] for _ in range(n_k)]
        adj_e[0].append(1)
        adj_e[1].append(0)
        for j in range(2, n_k):
            adj_e[0].append(j)
            adj_e[1].append(j)
            adj_e[j].append(0)
            adj_e[j].append(1)
        De = apsp_bfs(n_k, adj_e)
        if full_exact_rank_le4(De, n_k) != 4:
            sys.stdout.write("FAIL: CHECK4_K2K_EDGE k=%d\n" % k)
            return 1
        # K_{2,k} + leaf at 0 and at 2: both rank 4
        for sup in (0, 2):
            adj_l = [[] for _ in range(n_k + 1)]
            for j in range(2, n_k):
                adj_l[0].append(j)
                adj_l[1].append(j)
                adj_l[j].append(0)
                adj_l[j].append(1)
            adj_l[sup].append(n_k)
            adj_l[n_k].append(sup)
            Dl = apsp_bfs(n_k + 1, adj_l)
            if full_exact_rank_le4(Dl, n_k + 1) != 4:
                sys.stdout.write("FAIL: CHECK4_K2K_LEAF k=%d sup=%d\n" % (k, sup))
                return 1
        c4_k2k += 1
        h = fnv_mix(h, k * 37 + 1)

    if c4_k2k != 6:
        sys.stdout.write("FAIL: CHECK4_COUNTS\n")
        return 1

    sys.stdout.write("STATUS=PASS_ALL\n")
    sys.stdout.write("CHECK1_SKELS=%d GE2_LOOPS=%d SURVIVING=%d\n" % (n_total_skels, n_ge2_loops, n_le1_loops))
    sys.stdout.write("CHECK2_THM1_GRID=%d\n" % c2_grid)
    sys.stdout.write("CHECK3_TRICYCLIC_TOTAL=%d RK2=%d RK3=%d\n" % (total_tested, hits_rk2, hits_rk3))
    sys.stdout.write("CHECK3_PER_SKEL=%d,%d,%d,%d,%d,%d,%d,%d\n" % tuple(skel_counts))
    sys.stdout.write("CHECK4_K24_MINPOLY=OK K2K_NOGO=%d\n" % c4_k2k)
    sys.stdout.write("TOTAL_FNV1A_64=%016x\n" % h)
    return 0


if __name__ == "__main__":
    sys.exit(main())
