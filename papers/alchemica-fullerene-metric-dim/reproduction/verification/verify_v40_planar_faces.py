#!/usr/bin/env python3
"""Zero-dependency verifier for V=40 Cayley sum graph G(1,4,0):
1. Pure 3-regularity & 3-connectivity (820 vertex/pair deletions via BFS).
2. Explicit spherical face-embedding check (4 triangles + 18 hexagons, Euler 40-60+22=2,
   every edge in exactly 2 faces, every vertex neighborhood cycles cleanly — no external graph library).
3. Exhaustive all 9,880 3-tuples fail to resolve (dim >= 4) and 4-tuple [0,1,2,25] resolves 40/40 (dim = 4).
"""

from __future__ import annotations

import json
import pathlib
import sys
from collections import deque
from itertools import combinations


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def bfs_dist(adj: list[list[int]], src: int, blocked: set[int] | None = None) -> list[int]:
    n = len(adj)
    dist = [-1] * n
    if blocked and src in blocked:
        return dist
    dist[src] = 0
    q = deque([src])
    while q:
        u = q.popleft()
        du = dist[u]
        for v in adj[u]:
            if blocked and v in blocked:
                continue
            if dist[v] == -1:
                dist[v] = du + 1
                q.append(v)
    return dist


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    wpath = root / "v40_spherical_faces.json"
    if not wpath.exists():
        wpath = root.parent / "witnesses" / "v40_spherical_faces.json"
    data = json.loads(wpath.read_text(encoding="utf-8"))

    V = 40
    S = [(3, 0), (0, 9), (3, 9)]
    adj_sets = [set() for _ in range(V)]
    edges = set()
    for a in range(4):
        for b in range(10):
            u = 10 * a + b
            for sa, sb in S:
                va = (sa - a) % 4
                vb = (sb - b) % 10
                v = 10 * va + vb
                require(u != v, f"Self-loop at {u}")
                adj_sets[u].add(v)
                adj_sets[v].add(u)
                edges.add((min(u, v), max(u, v)))
    adj = [sorted(s) for s in adj_sets]
    require(all(len(nb) == 3 for nb in adj), "Graph must be 3-regular")
    require(len(edges) == 60, f"Expected 60 edges, got {len(edges)}")

    # Check 1: Spherical face embedding without external libraries
    tris = data["spherical_faces"]["triangles"]
    hexs = data["spherical_faces"]["hexagons"]
    require(len(tris) == 4 and len(hexs) == 18, "Expected 4 triangles and 18 hexagons")
    edge_face_count = {e: 0 for e in edges}
    vertex_face_pairs = [0] * V
    for f in tris + hexs:
        k = len(f)
        require(len(set(f)) == k, f"Repeated vertex in face {f}")
        for i in range(k):
            u, v = f[i], f[(i + 1) % k]
            e = (min(u, v), max(u, v))
            require(e in edge_face_count, f"Non-graph edge in face {f}: {e}")
            edge_face_count[e] += 1
            vertex_face_pairs[u] += 1
    require(all(c == 2 for c in edge_face_count.values()), "Every edge must lie in exactly 2 faces")
    require(all(cnt == 3 for cnt in vertex_face_pairs), "Every vertex must lie in exactly 3 faces")
    require(V - len(edges) + len(tris) + len(hexs) == 2, "Euler characteristic check failed")

    # Check 2: 3-connectivity (all 40 single + C(40,2)=780 pair deletions leave 1 component)
    for k in range(1, 3):
        for rem in combinations(range(V), k):
            blk = set(rem)
            start = next(x for x in range(V) if x not in blk)
            d = bfs_dist(adj, start, blk)
            reached = sum(1 for x in range(V) if x not in blk and d[x] >= 0)
            require(reached == V - k, f"Disconnected on removing {rem}")

    # Check 3: Exhaustive metric dim == 4
    dist_mat = [bfs_dist(adj, u) for u in range(V)]
    require(
        all(
            len({(dist_mat[a][x], dist_mat[b][x], dist_mat[c][x]) for x in range(V)}) < V
            for a, b, c in combinations(range(V), 3)
        ),
        "Unexpected resolving triple found at V=40",
    )
    w4 = data["resolving_witness_4"]
    require(
        len({tuple(dist_mat[w][x] for w in w4) for x in range(V)}) == V,
        f"Witness {w4} fails to resolve V=40",
    )

    print("V40_PLANAR_3CONN_DIM4_OK faces=4+18 euler=2 deleted_checks=820 triples=9880")
    return 0


if __name__ == "__main__":
    sys.exit(main())
