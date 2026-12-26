#!/usr/bin/env python3
"""Fast pure-Python standard-library certificate verifier for fullerene metric dimension (< 1s).

Verifies:
1. All 16 3-connected (3,6)-fullerene counterexamples in witnesses/fullerene_witnesses.json
   (constructing CayS(Gamma, S) from signature (s,b,f) via exact 2x2 Smith normal form),
   plus exact dim >= 4 check on V=40 (1,4,0) over all C(40,3)=9,880 triples.
2. Minimal 2-connected counterexample V=12 (0,2,0) with exact dim=4 check over C(12,3)=220 triples (stdout label conn2_v16 is historical).
3. Explicit (0,b,0) resolving sets of size b+2 for b=2..24 and Theorem 2 interior-ring blindness (b=5..15).
4. Histogram consistency (total_iso=132, dim=3: 93, dim>=4: 39, conn3>=4: 16) and negative controls.
"""
from collections import deque
from itertools import combinations
import json
import os


def snf_2x2(p, r, q, s):
    A = [[p, r], [q, s]]
    U = [[1, 0], [0, 1]]
    while True:
        nz = [(abs(A[i][j]), i, j) for i in (0, 1) for j in (0, 1) if A[i][j] != 0]
        _, bi, bj = min(nz)
        if bi == 1:
            A[0], A[1] = A[1], A[0]
            U[0], U[1] = U[1], U[0]
        if bj == 1:
            for row in A:
                row[0], row[1] = row[1], row[0]
        if A[0][0] < 0:
            A[0] = [-A[0][0], -A[0][1]]
            U[0] = [-U[0][0], -U[0][1]]
        if A[1][0] != 0:
            q0, _ = divmod(A[1][0], A[0][0])
            A[1] = [A[1][0] - q0 * A[0][0], A[1][1] - q0 * A[0][1]]
            U[1] = [U[1][0] - q0 * U[0][0], U[1][1] - q0 * U[0][1]]
            continue
        if A[0][1] != 0:
            q0, _ = divmod(A[0][1], A[0][0])
            A[0][1] -= q0 * A[0][0]
            A[1][1] -= q0 * A[1][0]
            continue
        if A[1][1] < 0:
            A[1] = [-A[1][0], -A[1][1]]
            U[1] = [-U[1][0], -U[1][1]]
        if A[0][0] > 0 and A[1][1] % A[0][0] != 0:
            A[0] = [A[0][0] + A[1][0], A[0][1] + A[1][1]]
            U[0] = [U[0][0] + U[1][0], U[0][1] + U[1][1]]
            continue
        break
    return A[0][0], A[1][1], U


def build_cays(s, b, f):
    m, n, U = snf_2x2(2 * (s + 1), 2 * f, 0, 2 * (b + 1))
    u = (U[0][0] % m, U[1][0] % n)
    v = (U[0][1] % m, U[1][1] % n)
    S = [((-u[0]) % m, (-u[1]) % n), ((-v[0]) % m, (-v[1]) % n), ((-u[0] - v[0]) % m, (-u[1] - v[1]) % n)]
    if len(set(S)) != 3:
        raise SystemExit(f"Degenerate generator set for ({s},{b},{f})")
    V = m * n
    adj = [set() for _ in range(V)]
    for i in range(m):
        for j in range(n):
            ix = i * n + j
            for sx, sy in S:
                yx = ((sx - i) % m) * n + ((sy - j) % n)
                if yx == ix:
                    raise SystemExit("Self-loop in CayS")
                adj[ix].add(yx)
                adj[yx].add(ix)
    adj_list = [sorted(nbrs) for nbrs in adj]
    for nbrs in adj_list:
        if len(nbrs) != 3:
            raise SystemExit("Non-cubic graph")
    return adj_list, (m, n), S


def apsp_dists(adj):
    V = len(adj)
    D = [None] * V
    for src in range(V):
        dist = [-1] * V
        dist[src] = 0
        q = deque([src])
        while q:
            u = q.popleft()
            du = dist[u] + 1
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = du
                    q.append(w)
        if -1 in dist:
            raise SystemExit("Disconnected graph")
        D[src] = dist
    return D


def is_resolving(D, W):
    V = len(D)
    return len({tuple(D[w][u] for w in W) for u in range(V)}) == V


def has_resolving_le3(D):
    V = len(D)
    for c in combinations(range(V), 3):
        if is_resolving(D, c):
            return True
    return False


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    wit_path = os.path.join(root, "witnesses", "fullerene_witnesses.json")
    with open(wit_path, "r") as f:
        saved = json.load(f)

    if saved.get("total_iso_v4_100") != 132 or saved.get("dim_3_count") != 93 or saved.get("dim_ge4_count") != 39:
        raise SystemExit("Census summary mismatch")
    hist = saved.get("exact_conn_dim_histogram", {})
    if sum(hist.values()) != 132:
        raise SystemExit("Histogram total != 132")

    # 1. Verify all 16 3-connected counterexamples
    c3 = saved.get("conn3_counterexamples_v4_100", [])
    if len(c3) != 16:
        raise SystemExit(f"Expected 16 conn3 counterexamples, got {len(c3)}")
    d40 = None
    for ent in c3:
        s, b, f = ent["rep"]
        adj, grp, _ = build_cays(s, b, f)
        if len(adj) != ent["V"] or list(grp) != ent["grp"]:
            raise SystemExit(f"Group/order mismatch for {ent['rep']}")
        D = apsp_dists(adj)
        if not is_resolving(D, ent["witness"]):
            raise SystemExit(f"Witness fails for {ent['rep']}")
        if ent["V"] == 40:
            if has_resolving_le3(D):
                raise SystemExit("V=40 has resolving set of size <= 3")
            d40 = (D, ent["witness"])

    # 2. Verify minimal 2-connected counterexample V=12 (0,2,0)
    m2 = saved["minimal_conn2_counterexample"]
    adj2, grp2, _ = build_cays(*m2["rep"])
    D2 = apsp_dists(adj2)
    if not is_resolving(D2, m2["witness"]) or has_resolving_le3(D2):
        raise SystemExit("Minimal conn2 counterexample check failed")

    # 3. Verify explicit (0,b,0) witnesses of size b+2 for b=2..24 and Theorem 2 interior-ring blindness
    for b in range(2, 25):
        adj_b, (m, n), _ = build_cays(0, b, 0)
        D_b = apsp_dists(adj_b)
        W = [0, b + 1] + [n + j for j in range(1, b + 1)]
        if not is_resolving(D_b, W):
            raise SystemExit(f"(0,{b},0) witness failed")
    for b in (5, 7, 9, 11, 13, 15):
        adj_t2, (m, n), _ = build_cays(1, b, 0)
        D_t2 = apsp_dists(adj_t2)
        for j in range(3, b - 1):
            win = {
                w for w in range(m * n)
                if min((w % n - j) % n, (j - w % n) % n,
                       (w % n - (n - j)) % n, ((n - j) - w % n) % n) <= 2
            }
            for w in range(m * n):
                dists = {D_t2[w][a * n + j] for a in range(m)}
                if len(dists) > 3:
                    raise SystemExit(f"Theorem 2 class count > 3 at b={b}, j={j}")
                if w not in win and len(dists) != 1:
                    raise SystemExit(f"Theorem 2 blindness failed at b={b}, j={j}")

    # 4. Negative controls: dropping one vertex from V=40 and V=12 witnesses fails
    if d40 is None or is_resolving(d40[0], d40[1][:-1]):
        raise SystemExit("Negative control failed on V=40")
    if is_resolving(D2, m2["witness"][:-1]):
        raise SystemExit("Negative control failed on V=12")

    print("FULLERENE_CERT_PASS conn3_16=16 v40_exact_dim=4 conn2_v16_exact_dim=4 ob0_b2_24=23 neg_controls=2")


if __name__ == "__main__":
    main()
