#!/opt/homebrew/bin/python3
"""
Exact Held-Karp (Subtour Elimination Cutting-Plane LP) Lower Bound
for Minimal Superpermutation on n=4 (24 nodes) and n=5 (120 nodes).
"""
import itertools
import time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
from collections import deque

def overlap(a, b, n):
    for k in range(n - 1, 0, -1):
        if a[n - k:] == b[:k]:
            return k
    return 0

def build_atsp(n):
    perms = list(itertools.permutations(range(n)))
    N = len(perms)
    # Edges: i -> j for i!=j (0..N-1) plus dummy root node r = N
    # Cost(r -> v) = n, Cost(v -> r) = 0
    edges = []
    costs = []
    # Map perms by suffix for fast edge generation
    for i, u in enumerate(perms):
        for j, v in enumerate(perms):
            if i == j:
                continue
            ov = overlap(u, v, n)
            edges.append((i, j))
            costs.append(n - ov)
    for v in range(N):
        edges.append((N, v))
        costs.append(n)
        edges.append((v, N))
        costs.append(0)
    return N + 1, edges, np.array(costs, dtype=float), perms

def min_st_cuts(num_nodes, edges, x_vals, root):
    """Find disconnected components and non-trivial min-cuts S with x(delta+(S)) < 1 - 1e-6."""
    adj_pos = [[] for _ in range(num_nodes)]
    # Build positive-support graph for quick connected components
    for (u, v), val in zip(edges, x_vals):
        if val > 1e-7:
            adj_pos[u].append(v)
            adj_pos[v].append(u)
    seen = [False] * num_nodes
    comps = []
    for s in range(num_nodes):
        if not seen[s]:
            q = deque([s])
            seen[s] = True
            comp = []
            while q:
                u = q.popleft()
                comp.append(u)
                for nxt in adj_pos[u]:
                    if not seen[nxt]:
                        seen[nxt] = True
                        q.append(nxt)
            comps.append(comp)
    violated = []
    if len(comps) > 1:
        for c in comps:
            if len(c) < num_nodes:
                violated.append(set(c))
        return violated

    # Edmonds-Karp / Dinic exact min s-t cut from root to every t != root on fractional graph
    # Collect nonzero edges
    nz_adj = [[] for _ in range(num_nodes)]
    for (u, v), val in zip(edges, x_vals):
        if val > 1e-8:
            nz_adj[u].append((v, val))
    # Test min cut root -> t and t -> root
    def maxflow(src, snk):
        # Build residual adj dict
        cap = [dict() for _ in range(num_nodes)]
        for u in range(num_nodes):
            for v, val in nz_adj[u]:
                cap[u][v] = cap[u].get(v, 0.0) + val
                if u not in cap[v]:
                    cap[v][u] = 0.0
        flow = 0.0
        while True:
            parent = [-1] * num_nodes
            parent[src] = src
            q = deque([src])
            while q and parent[snk] == -1:
                u = q.popleft()
                for v, c in cap[u].items():
                    if parent[v] == -1 and c > 1e-9:
                        parent[v] = u
                        q.append(v)
            if parent[snk] == -1:
                break
            aug = 1e18
            v = snk
            while v != src:
                u = parent[v]
                if cap[u][v] < aug:
                    aug = cap[u][v]
                v = u
            v = snk
            while v != src:
                u = parent[v]
                cap[u][v] -= aug
                cap[v][u] += aug
                v = u
            flow += aug
        if flow < 1.0 - 1e-5:
            # Reachable set S from src (src in S, snk not in S) has out-cut == flow < 1
            S = {i for i in range(num_nodes) if parent[i] != -1}
            return flow, S
        return flow, None

    seen_sets = set()
    for t in range(num_nodes):
        if t == root:
            continue
        f, S = maxflow(root, t)
        if S is not None and len(S) < num_nodes:
            key = frozenset(S)
            if key not in seen_sets:
                seen_sets.add(key)
                violated.append(S)
        f2, S2 = maxflow(t, root)
        if S2 is not None and len(S2) < num_nodes:
            key = frozenset(S2)
            if key not in seen_sets:
                seen_sets.add(key)
                violated.append(S2)
    return violated

def held_karp(n):
    t0 = time.time()
    num_nodes, edges, costs, perms = build_atsp(n)
    m = len(edges)
    # Equality constraints: out-deg(u)=1, in-deg(u)=1
    A_eq = lil_matrix((2 * num_nodes, m), dtype=float)
    b_eq = np.ones(2 * num_nodes, dtype=float)
    for eid, (u, v) in enumerate(edges):
        A_eq[u, eid] = 1.0
        A_eq[num_nodes + v, eid] = 1.0
    A_eq = A_eq.tocsc()

    ub_rows = []
    ub_rhs = []
    cuts_added = 0
    it = 0
    while True:
        it += 1
        if ub_rows:
            A_ub = lil_matrix((len(ub_rows), m), dtype=float)
            for r_idx, eids in enumerate(ub_rows):
                for eid in eids:
                    A_ub[r_idx, eid] = -1.0  # -sum_{out(S)} x_e <= -1  <=> sum >= 1
            A_ub = A_ub.tocsc()
            b_ub = np.full(len(ub_rows), -1.0, dtype=float)
        else:
            A_ub, b_ub = None, None
        res = linprog(costs, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, 1), method="highs")
        if not res.success:
            raise RuntimeError(res.message)
        viol = min_st_cuts(num_nodes, edges, res.x, num_nodes - 1)
        if it == 1:
            print(f"  n={n} Assignment LP={res.fun:.6f}")
        if not viol:
            print(f"  n={n} HELD-KARP EXACT={res.fun:.6f} (iters={it}, cuts={cuts_added}, time={time.time()-t0:.2f}s)")
            return res.fun
        for S in viol[:25]:
            out_eids = [eid for eid, (u, v) in enumerate(edges) if (u in S and v not in S)]
            ub_rows.append(out_eids)
            cuts_added += 1

if __name__ == "__main__":
    held_karp(3)
    held_karp(4)
    held_karp(5)
