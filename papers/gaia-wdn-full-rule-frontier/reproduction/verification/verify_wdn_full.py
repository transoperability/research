#!/usr/bin/env python3
"""
Standalone (-I -B -O immune, zero assert, pure stdlib) verifier for
GAIA_WDN_FULL_RULE_FRONTIER: full-rule EWC & ALL_STAR strong structural
observability via zero forcing Z(S(G)).
"""
import collections
import itertools
import json
import os
import sys
from fractions import Fraction


def fail(msg):
    print("VERIFICATION FAILURE:", msg)
    sys.exit(1)


def full_colorable(adj, diagonal, sensors):
    n = len(adj)
    black = [False] * n
    for s in sensors:
        if not (0 <= s < n):
            fail(f"sensor out of range: {s}")
        black[s] = True
    while True:
        forced = []
        for u in range(n):
            nbrs = adj[u]
            wh = [v for v in nbrs if not black[v]]
            if not black[u] and diagonal[u] != "0":
                wh.append(u)
            if len(wh) == 1 and (wh[0] != u or diagonal[u] == "*"):
                forced.append(wh[0])
        if not forced:
            return all(black)
        changed = False
        for w in forced:
            if not black[w]:
                black[w] = True
                changed = True
        if not changed:
            return all(black)


def fast_zf_check(adj, sensors):
    n = len(adj)
    black = [False] * n
    wh = [len(adj[u]) for u in range(n)]
    q = collections.deque()
    cnt = 0
    for s in sensors:
        if not black[s]:
            black[s] = True
            cnt += 1
            for v in adj[s]:
                wh[v] -= 1
                if black[v] and wh[v] == 1:
                    q.append(v)
            if wh[s] == 1:
                q.append(s)
    while q:
        u = q.popleft()
        if wh[u] != 1:
            continue
        for x in adj[u]:
            if not black[x]:
                black[x] = True
                cnt += 1
                if wh[x] == 1:
                    q.append(x)
                for v in adj[x]:
                    wh[v] -= 1
                    if black[v] and wh[v] == 1:
                        q.append(v)
                break
    return cnt == n


def contract_deg2_k2(adj):
    n = len(adj)
    deg = [len(adj[u]) for u in range(n)]
    non2 = sorted(u for u in range(n) if deg[u] != 2)
    visited = set()
    chains = []
    for u in non2:
        for v in adj[u]:
            e = (u, v) if u < v else (v, u)
            if e in visited:
                continue
            path = [u, v]
            visited.add(e)
            cur, prev = v, u
            while deg[cur] == 2:
                nxt = adj[cur][0] if adj[cur][1] == prev else adj[cur][1]
                e2 = (cur, nxt) if cur < nxt else (nxt, cur)
                visited.add(e2)
                path.append(nxt)
                prev, cur = cur, nxt
            chains.append(path)
    id_map = {u: i for i, u in enumerate(non2)}
    new_adj = [[] for _ in range(len(non2))]
    for path in chains:
        u_end, v_end = id_map[path[0]], id_map[path[-1]]
        internal = path[1:-1]
        if len(internal) == 0:
            new_adj[u_end].append(v_end)
            new_adj[v_end].append(u_end)
        elif len(internal) == 1:
            nid = len(new_adj)
            new_adj.append([u_end, v_end])
            new_adj[u_end].append(nid)
            new_adj[v_end].append(nid)
        else:
            n1 = len(new_adj)
            new_adj.append([u_end])
            n2 = len(new_adj)
            new_adj.append([n1, v_end])
            new_adj[n1].append(n2)
            new_adj[u_end].append(n1)
            new_adj[v_end].append(n2)
    original_edges = {tuple(sorted((u, v))) for u, row in enumerate(adj) for v in row}
    covered_edges = [tuple(sorted((u, v))) for path in chains for u, v in zip(path, path[1:])]
    if set(covered_edges) != original_edges or len(covered_edges) != len(original_edges):
        fail("Hanoi chains do not partition the uncontracted edges")
    return new_adj, chains, non2


def exact_incidence_rank_q(m, n, adj):
    rows = [[Fraction(0)] * m for _ in range(n)]
    for p in range(m):
        u, v = adj[p][0] - m, adj[p][1] - m
        rows[u][p] = Fraction(1)
        rows[v][p] = Fraction(-1)
    rank = 0
    for col in range(m):
        piv = -1
        for r in range(rank, n):
            if rows[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = Fraction(1) / rows[rank][col]
        for c in range(col, m):
            rows[rank][c] *= inv
        for r in range(n):
            if r != rank and rows[r][col] != 0:
                fac = rows[r][col]
                for c in range(col, m):
                    rows[r][c] -= fac * rows[rank][c]
        rank += 1
        if rank == n - 1:
            break
    return rank


def dfs_alg12_extreme_nodes(adj):
    n = len(adj)
    vis = [False] * n
    tadj = [[] for _ in range(n)]
    stack = [(0, iter(adj[0]))]
    vis[0] = True
    while stack:
        u, it = stack[-1]
        try:
            v = next(it)
            if not vis[v]:
                vis[v] = True
                tadj[u].append(v)
                tadj[v].append(u)
                stack.append((v, iter(adj[v])))
        except StopIteration:
            stack.pop()
    return [i for i in range(n) if len(tadj[i]) < 2]


def validate_subdivision(name, adjacency, pipes):
    size = len(adjacency)
    for u, neighbors in enumerate(adjacency):
        if len(set(neighbors)) != len(neighbors):
            fail(f"{name}: duplicate neighbors at {u}")
        if u < pipes and len(neighbors) != 2:
            fail(f"{name}: pipe {u} must join two pressure vertices")
        for v in neighbors:
            if not 0 <= v < size or (u < pipes) == (v < pipes) or u not in adjacency[v]:
                fail(f"{name}: invalid state-graph edge {(u, v)}")
    seen = {0}
    pending = [0]
    for u in pending:
        for v in adjacency[u]:
            if v not in seen:
                seen.add(v)
                pending.append(v)
    if len(seen) != size:
        fail(f"{name}: disconnected state graph")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(here, "wdn_full_witnesses.json")
    if not os.path.isfile(wpath):
        wpath = os.path.join(os.path.dirname(here), "witnesses", "wdn_full_witnesses.json")
    canonical = os.path.join(os.path.dirname(here), "witnesses", "wdn_full_witnesses.json")
    if os.path.isfile(canonical) and canonical != wpath:
        with open(wpath, "rb") as duplicate, open(canonical, "rb") as witness:
            if duplicate.read() != witness.read():
                fail("The two archived witness copies differ")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)["benchmarks"]
    for name, benchmark in data.items():
        validate_subdivision(name, benchmark["adj"], benchmark["m_pipes"])
        sensors = benchmark["full_rule"]["sensors"]
        if len(sensors) != len(set(sensors)) or not all(0 <= k < benchmark["nx"] for k in sensors):
            fail(f"{name}: invalid sensor indices")

    # 1. Verify star family c=0 non-attainment (K_{1,3} min=2, K_{1,4} min=3)
    for d in (3, 4):
        m = d
        n = d + 1
        nx = m + n
        adj = [[] for _ in range(nx)]
        for p in range(m):
            adj[p] = [m, m + 1 + p]
            adj[m].append(p)
            adj[m + 1 + p].append(p)
        for k in range(1, d - 1):
            for comb in itertools.combinations(range(nx), k):
                if full_colorable(adj, "?" * nx, comb):
                    fail(f"Star K_1,{d} unexpectedly forced at k={k}")
        wit = list(range(d - 2)) + [m + d]
        if not (full_colorable(adj, "?" * nx, wit) and full_colorable(adj, "*" * m + "?" * n, wit)):
            fail(f"Star K_1,{d} optimal witness failed")

    # 2. Verify Hanoi k=4 exhaustive UNSAT on exact red2 (n=29)
    han = data["Hanoi"]
    han_r2, chains, branch_vertices = contract_deg2_k2(han["adj"])
    map_path = os.path.join(os.path.dirname(here), "witnesses", "hanoi_chain_map.json")
    with open(map_path, "r", encoding="utf-8") as f:
        chain_map = json.load(f)
    if chain_map != {"branch_vertices": branch_vertices, "chains": chains, "reduced_adj": han_r2}:
        fail("Hanoi reduction differs from the archived chain map")
    if len(han_r2) != 29:
        fail(f"Expected 29 reduced Hanoi vertices, got {len(han_r2)}")
    for comb in itertools.combinations(range(len(han_r2)), 4):
        if fast_zf_check(han_r2, comb):
            fail(f"Hanoi red2 unexpectedly forced at k=4: {comb}")

    # 3. Verify all 6 benchmark networks: connectedness / Q-rank, full-rule EWC & ALL_STAR witnesses,
    #    and the ordered DFS examples on the archived D-town and L-TOWN graphs
    expected_counts = {}
    for nm, b in data.items():
        m, n, nx = b["m_pipes"], b["n_nodes"], b["nx"]
        adj = b["adj"]
        fr = b["full_rule"]
        sensors = fr["sensors"]
        if len(adj) != nx or m + n != nx:
            fail(f"{nm} dimension mismatch")
        if n <= 100:
            rk = exact_incidence_rank_q(m, n, adj)
            if rk != n - 1:
                fail(f"{nm} Q-rank {rk} != {n-1}")
        ewc_a = "*" * m + "?" * n
        ewc_b = "?" * nx
        all_star = "*" * nx
        if not fast_zf_check(adj, sensors):
            fail(f"{nm} fast_zf_check failed on witness")
        if nx <= 250:
            if not (full_colorable(adj, ewc_b, sensors)
                    and full_colorable(adj, ewc_a, sensors)
                    and full_colorable(adj, all_star, sensors)):
                fail(f"{nm} full_colorable failed")
        else:
            # Verify full_colorable on ewc_b directly (all ?), which implies ewc_a and all_star
            if not full_colorable(adj, ewc_b, sensors):
                fail(f"{nm} full_colorable ewc_b failed")
        expected_counts[nm] = len(sensors)

    if expected_counts != {
        "Hanoi": 5,
        "AnyTown_base": 22,
        "AnyTown_exeter": 24,
        "Net3": 38,
        "D-town": 131,
        "L-TOWN": 181,
    }:
        fail(f"unexpected counts: {expected_counts}")

    # Check these archived-graph DFS leaf sets, independent of the placements in the paper.
    for nm in ("D-town", "L-TOWN"):
        b = data[nm]
        dfs_ext = dfs_alg12_extreme_nodes(b["adj"])
        if len(dfs_ext) != b["paper_table1_sensors"]:
            fail(f"{nm} DFS len mismatch")
        if fast_zf_check(b["adj"], dfs_ext):
            fail(f"{nm} DFS unexpectedly passed full ewc_b")

    # 4. Three strict NEGCTRLs
    # NEGCTRL 1: Drop 1 sensor from Hanoi (size 5 -> 4) fails full_colorable
    if full_colorable(han["adj"], "?" * han["nx"], han["full_rule"]["sensors"][:-1]):
        fail("NEGCTRL 1 failed: Hanoi k=4 passed")
    # NEGCTRL 2: Drop 1 sensor from Net3 (size 38 -> 37) fails full_colorable
    net3 = data["Net3"]
    if full_colorable(net3["adj"], "?" * net3["nx"], net3["full_rule"]["sensors"][:-1]):
        fail("NEGCTRL 2 failed: Net3 k=37 passed")
    # NEGCTRL 3: Corrupt D-town witness by dropping 1 sensor fails full ewc_b
    dtown = data["D-town"]
    if fast_zf_check(dtown["adj"], dtown["full_rule"]["sensors"][:-1]):
        fail("NEGCTRL 3 failed: D-town k=130 greedy passed")

    print("GAIA WDN FULL-RULE VERIFIED (-O IMMUNE): stars=2,3 hanoi=5(red2_k4=0) anytown_b=22 anytown_e=24 net3=38 dtown=131 ltown=181 dfs_fail=2/2 negctrl=3/3")


if __name__ == "__main__":
    main()
