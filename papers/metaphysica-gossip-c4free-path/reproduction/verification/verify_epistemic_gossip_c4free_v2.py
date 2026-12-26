"""Standalone exact BFS and Prop 2 verification for METAPHYSICA_GOSSIP_C4FREE_PATH."""
import itertools
import json
from pathlib import Path
import sys
from collections import deque


def init_state(n, max_k):
    levels = []
    for m in range(1, max_k + 1):
        arr = [0] * (n ** m)
        for i in range(n):
            idx = 0
            for _ in range(m):
                idx = idx * n + i
            arr[idx] = 1 << i
        levels.append(tuple(arr))
    return tuple(levels)


def apply_call(state, n, max_k, a, b):
    new_levels = [list(lvl) for lvl in state]
    for m in range(1, max_k + 1):
        old_m = state[m - 1]
        new_m = new_levels[m - 1]
        stride = n ** (m - 1)
        for first in (a, b):
            base = first * stride
            for rest in range(stride):
                idx = base + rest
                val = old_m[idx]
                tmp = idx
                digs = [0] * m
                for pos in range(m - 1, -1, -1):
                    digs[pos] = tmp % n
                    tmp //= n
                for t in range(1, m + 1):
                    if digs[t - 1] not in (a, b):
                        break
                    tail_len = m - t
                    tail_idx = 0
                    for d in digs[t:]:
                        tail_idx = tail_idx * n + d
                    lvl_prev = state[tail_len]
                    st_t = n ** tail_len
                    val |= lvl_prev[a * st_t + tail_idx] | lvl_prev[b * st_t + tail_idx]
                new_m[idx] = val
    return tuple(tuple(lvl) for lvl in new_levels)


def is_goal(state, n, d):
    full = (1 << n) - 1
    return all(x == full for x in state[d - 1])


def prop2_calls(n, d):
    calls = []
    calls += [(i, i + 1) for i in range(n - 2, -1, -1)]
    calls += [(i, i + 1) for i in range(1, n - 1)]
    for p_num in range(2, d + 1):
        if p_num % 2 == 0:
            calls += [(i, i + 1) for i in range(n - 3, -1, -1)]
        else:
            calls += [(i, i + 1) for i in range(1, n - 1)]
    return calls


def bfs_exact_opt(n, edges, d, max_states=350000):
    init = init_state(n, d)
    if is_goal(init, n, d):
        return 0
    visited = {init}
    frontier = [init]
    step = 0
    while frontier:
        step += 1
        nxt_front = []
        for st in frontier:
            for (a, b) in edges:
                nxt = apply_call(st, n, d, a, b)
                if nxt not in visited:
                    if is_goal(nxt, n, d):
                        return step
                    visited.add(nxt)
                    nxt_front.append(nxt)
        if len(visited) > max_states:
            return None
        frontier = nxt_front
    return None


def all_connected_c4_free(n):
    all_edges = list(itertools.combinations(range(n), 2))
    seen_canon = set()
    res = []
    for mask in range(1 << len(all_edges)):
        edges = [all_edges[k] for k in range(len(all_edges)) if (mask >> k) & 1]
        if len(edges) < n - 1:
            continue
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        seen = {0}
        q = deque([0])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        if len(seen) != n:
            continue
        has_c4 = any(len(adj[u] & adj[v]) >= 2 for u in range(n) for v in range(u + 1, n))
        if has_c4:
            continue
        best = None
        for perm in itertools.permutations(range(n)):
            key = tuple(sorted((min(perm[u], perm[v]), max(perm[u], perm[v])) for (u, v) in edges))
            if best is None or key < best:
                best = key
        if best not in seen_canon:
            seen_canon.add(best)
            res.append(edges)
    return res


def check_prop2():
    for n in range(4, 9):
        for d in range(1, 5):
            calls = prop2_calls(n, d)
            assert len(calls) == 1 + (d + 1) * (n - 2)
            st = init_state(n, d)
            for a, b in calls:
                st = apply_call(st, n, d, a, b)
            assert is_goal(st, n, d)


def check_bfs(wit):
    for row in wit["exact_paths"]:
        n, d, exp = row["n"], row["d"], row["exact_opt"]
        assert exp == row["formula_1_plus_dp1_nm2"] == 1 + (d + 1) * (n - 2)
        edges = [(i, i + 1) for i in range(n - 1)]
        assert bfs_exact_opt(n, edges, d) == exp

    c4 = all_connected_c4_free(4)
    c5 = all_connected_c4_free(5)
    assert len(c4) == wit["exhaustive_c4_free_graph_counts"]["n_4_non_isomorphic_connected_c4_free"] == 3
    assert len(c5) == wit["exhaustive_c4_free_graph_counts"]["n_5_non_isomorphic_connected_c4_free"] == 8
    for edges in c4:
        for d in (1, 2):
            assert bfs_exact_opt(4, edges, d) >= 1 + (d + 1) * 2
    for edges in c5:
        for d in (1, 2):
            assert bfs_exact_opt(5, edges, d) >= 1 + (d + 1) * 3
    ctrl = wit["quadrilateral_control"]
    c4_edges = [(0, 1), (1, 2), (2, 3), (0, 3)]
    assert bfs_exact_opt(4, c4_edges, 1) == ctrl["d_1_opt"] == 4
    assert bfs_exact_opt(4, c4_edges, 2) == ctrl["d_2_opt"] == 6


if __name__ == "__main__":
    wit = json.loads(Path("witnesses/gossip_c4free_witnesses.json").read_text())
    mode = sys.argv[1] if len(sys.argv) > 1 else "--all"
    if mode in ("--all", "--prop2"):
        check_prop2()
    if mode in ("--all", "--bfs"):
        check_bfs(wit)
    print("METAPHYSICA_GOSSIP_C4FREE_PASS")
