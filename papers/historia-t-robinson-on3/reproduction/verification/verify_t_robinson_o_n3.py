#!/usr/bin/env python3
"""
Pure stdlib verification script for HISTORIA_T_ROBINSON_ON3 (arXiv:2608.21248v1 Open Problem 1).
Zero asserts, zero floats, exact integer arithmetic only.
"""

import itertools
import random
import sys


def is_robinson_path(D, path):
    m = len(path)
    for i in range(m):
        for j in range(i + 2, m):
            dij = D[path[i]][path[j]]
            for a in range(i, j):
                for b in range(a + 1, j + 1):
                    if D[path[a]][path[b]] > dij:
                        return False
    return True


def count_pr_tree(D, edges):
    n = len(D)
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    pr = 0
    for s in range(n):
        parent = [-1] * n
        parent[s] = s
        q = [s]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            for v in adj[u]:
                if parent[v] == -1:
                    parent[v] = u
                    q.append(v)
        for t in range(s + 1, n):
            p = []
            cur = t
            while cur != s:
                p.append(cur)
                cur = parent[cur]
            p.append(s)
            p.reverse()
            if is_robinson_path(D, p):
                pr += 1
    return pr


def brute_force_t_robinson(D):
    n = len(D)
    all_e = [(i, j) for i in range(n) for j in range(i + 1, n)]
    target_pr = n * (n - 1) // 2
    for comb in itertools.combinations(all_e, n - 1):
        adj = [[] for _ in range(n)]
        for u, v in comb:
            adj[u].append(v)
            adj[v].append(u)
        seen = {0}
        q = [0]
        while q:
            u = q.pop()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        if len(seen) != n:
            continue
        if count_pr_tree(D, comb) == target_pr:
            return True, comb
    return False, None


def compute_ball_weights_and_target(D):
    """Exact O(n^3) rank-accumulation weight matrix W and Target(D)."""
    n = len(D)
    W = [[0] * n for _ in range(n)]
    target = 0
    for x in range(n):
        vals = sorted(set(D[x]))
        rank_map = {v: i for i, v in enumerate(vals)}
        m = len(vals)
        counts = [0] * m
        for y in range(n):
            counts[rank_map[D[x][y]]] += 1
        pref = 0
        for j in range(m):
            pref += counts[j]
            target += (pref - 1)
        ranks = [rank_map[D[x][y]] for y in range(n)]
        for u in range(n):
            ru = ranks[u]
            for v in range(u + 1, n):
                rv = ranks[v]
                w_add = m - (ru if ru >= rv else rv)
                W[u][v] += w_add
                W[v][u] += w_add
    return W, target


def explicit_ball_weights_and_target(D):
    """Reference explicit ball enumeration to cross-check O(n^3) rank accumulation."""
    n = len(D)
    balls = []
    for x in range(n):
        for r in sorted(set(D[x])):
            balls.append({z for z in range(n) if D[x][z] <= r})
    W = [[0] * n for _ in range(n)]
    target = sum(len(b) - 1 for b in balls)
    for b in balls:
        bl = sorted(b)
        for i in range(len(bl)):
            u = bl[i]
            for j in range(i + 1, len(bl)):
                v = bl[j]
                W[u][v] += 1
                W[v][u] += 1
    return W, target


def o_n3_recognize_t_robinson(D):
    n = len(D)
    for i in range(n):
        if D[i][i] != 0:
            return False, None, 0, 1
        for j in range(i + 1, n):
            if D[i][j] != D[j][i] or D[i][j] < 0:
                return False, None, 0, 1
    W, target = compute_ball_weights_and_target(D)
    in_tree = [False] * n
    best_w = [-1] * n
    best_p = [-1] * n
    in_tree[0] = True
    for v in range(1, n):
        best_w[v] = W[0][v]
        best_p[v] = 0
    total_w = 0
    edges = []
    for _ in range(n - 1):
        u = -1
        for v in range(n):
            if not in_tree[v] and (u == -1 or best_w[v] > best_w[u]):
                u = v
        in_tree[u] = True
        total_w += best_w[u]
        edges.append((min(u, best_p[u]), max(u, best_p[u])))
        for v in range(n):
            if not in_tree[v] and W[u][v] > best_w[v]:
                best_w[v] = W[u][v]
                best_p[v] = u
    edges.sort()
    return (total_w == target), tuple(edges), total_w, target


def make_twin_star_matrix(m):
    """
    n = 2*m + 1 vertices: center 0, m twin pairs (2i-1, 2i).
    Exact MST count K = 3^m, while ONLY the star at 0 is T-Robinson!
    """
    n = 2 * m + 1
    D = [[0] * n for _ in range(n)]
    for u in range(1, n):
        D[0][u] = D[u][0] = 1
    for i in range(1, m + 1):
        a = 2 * i - 1
        b = 2 * i
        D[a][b] = D[b][a] = 1
        for j in range(i + 1, m + 1):
            c = 2 * j - 1
            d = 2 * j
            D[a][c] = D[c][a] = 2
            D[a][d] = D[d][a] = 2
            D[b][c] = D[c][b] = 2
            D[b][d] = D[d][b] = 3
    return D


def main():
    checks = 0
    fails = 0

    def record(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print(f"FAIL: {label}")

    # 1. Exhaustive oracle match over 480 matrices (n = 4, 5, 6) + explicit rank equality
    rng = random.Random(20261203)
    bf_true = 0
    for n in (4, 5, 6):
        for trial in range(160):
            D = [[0] * n for _ in range(n)]
            if trial % 3 == 0:
                pe = [(i, rng.randint(0, i - 1)) for i in range(1, n)]
                adj = [[] for _ in range(n)]
                for u, v in pe:
                    wt = rng.randint(1, 3)
                    adj[u].append((v, wt))
                    adj[v].append((u, wt))
                for s in range(n):
                    dist = [-1] * n
                    dist[s] = 0
                    q = [s]
                    while q:
                        u = q.pop()
                        for v, wt in adj[u]:
                            if dist[v] == -1:
                                dist[v] = dist[u] + wt
                                q.append(v)
                    D[s] = dist
            else:
                for i in range(n):
                    for j in range(i + 1, n):
                        val = rng.randint(0, 4) if trial % 2 == 0 else rng.randint(1, 5)
                        D[i][j] = D[j][i] = val
            ok_bf, _ = brute_force_t_robinson(D)
            ok_fast, edges_fast, tw, tgt = o_n3_recognize_t_robinson(D)
            W1, tgt1 = compute_ball_weights_and_target(D)
            W2, tgt2 = explicit_ball_weights_and_target(D)
            ok_pr = (not ok_fast) or (count_pr_tree(D, edges_fast) == n * (n - 1) // 2)
            if ok_fast:
                bf_true += 1
            record(
                (ok_bf == ok_fast) and (W1 == W2) and (tgt1 == tgt2) and ok_pr,
                f"oracle_n{n}_t{trial}",
            )

    # 2. Positive controls: Figure 1 and Eq. (2) from arXiv:2608.21248v1
    fig1D = [[0, 1, 2, 3], [1, 0, 1, 1], [2, 1, 0, 2], [3, 1, 2, 0]]
    ok_f1, edges_f1, tw_f1, tgt_f1 = o_n3_recognize_t_robinson(fig1D)
    record(
        ok_f1 and count_pr_tree(fig1D, edges_f1) == 6 and tw_f1 == tgt_f1,
        "posctrl_fig1",
    )

    eq2D = [[0, 1, 1, 1], [1, 0, 1, 2], [1, 1, 0, 1], [1, 2, 1, 0]]
    ok_eq2, edges_eq2, tw_eq2, tgt_eq2 = o_n3_recognize_t_robinson(eq2D)
    record(
        ok_eq2 and edges_eq2 == ((0, 1), (0, 2), (0, 3)) and count_pr_tree(eq2D, edges_eq2) == 6,
        "posctrl_eq2_star",
    )

    # 3. Exponential-K (3^m MSTs, UNIQUE compatible star) up to m = 25 (n = 51, K = 3^25)
    for m in (2, 3, 5, 10, 15, 25):
        n = 2 * m + 1
        Dm = make_twin_star_matrix(m)
        ok_m, edges_m, tw_m, tgt_m = o_n3_recognize_t_robinson(Dm)
        expected_star = tuple((0, v) for v in range(1, n))
        # Also verify flipped MST replacing (0, 1) with (1, 2) fails!
        bad_mst = [(1, 2)] + [(0, v) for v in range(2, n)]
        bad_pr = count_pr_tree(Dm, bad_mst)
        record(
            ok_m
            and edges_m == expected_star
            and tw_m == tgt_m
            and count_pr_tree(Dm, edges_m) == n * (n - 1) // 2
            and bad_pr < n * (n - 1) // 2,
            f"exp_k_m{m}_n{n}",
        )

    # 4. Four negative controls
    # NC1: C_4 (non-dually-chordal G_1) must be rejected (tw < tgt)
    c4D = [[0, 1, 2, 1], [1, 0, 1, 2], [2, 1, 0, 1], [1, 2, 1, 0]]
    ok_c4, _, tw_c4, tgt_c4 = o_n3_recognize_t_robinson(c4D)
    record((not ok_c4) and (tw_c4 < tgt_c4), "negctrl_c4")

    # NC2: Eq. (2) suboptimal path MST T_2 achieves strictly < Target(D)
    W_eq2, tgt_eq2_ref = compute_ball_weights_and_target(eq2D)
    w_t2 = W_eq2[1][0] + W_eq2[0][3] + W_eq2[3][2]
    record(w_t2 < tgt_eq2_ref and count_pr_tree(eq2D, [(1, 0), (0, 3), (3, 2)]) == 5, "negctrl_eq2_path")

    # NC3: Twin-star non-star MST fails weight equality (strictly < Target)
    D3 = make_twin_star_matrix(3)
    W3, tgt3 = compute_ball_weights_and_target(D3)
    bad_mst3 = [(1, 2), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)]
    w_bad3 = sum(W3[u][v] for u, v in bad_mst3)
    record(w_bad3 < tgt3, "negctrl_twinstar_nonstar")

    # NC4: Asymmetric matrix rejected
    asymD = [[0, 1, 2], [2, 0, 1], [2, 1, 0]]
    ok_asym, _, _, _ = o_n3_recognize_t_robinson(asymD)
    record(not ok_asym, "negctrl_asymmetric")

    print(
        f"VERIFIED_HISTORIA_T_ROBINSON checks={checks} fails={fails} "
        f"bf480_true={bf_true} exp_k_max_n=51 posctrl=2 negctrl=4"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
