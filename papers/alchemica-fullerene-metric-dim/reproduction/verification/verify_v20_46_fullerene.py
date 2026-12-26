#!/usr/bin/env python3
"""Zero-dependency verifier for the order-20 (4,6)-fullerene counterexample (dim = 4)."""

from collections import deque
from itertools import combinations
import json
import pathlib
import sys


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
    wpath = root.parent / "witnesses" / "v20_46_spherical_faces.json"
    data = json.loads(wpath.read_text(encoding="utf-8"))

    squares = data["spherical_faces"]["squares"]
    hexagons = data["spherical_faces"]["hexagons"]
    require(len(squares) == 6 and len(hexagons) == 6, "Expected 6 squares and 6 hexagons")
    faces = squares + hexagons

    V = 20
    edge_face_count: dict[tuple[int, int], int] = {}
    adj_sets: list[set[int]] = [set() for _ in range(V)]
    vertex_face_count = [0] * V

    for f in faces:
        k = len(f)
        require(len(set(f)) == k, f"Repeated vertex in face {f}")
        for i in range(k):
            u, v = f[i], f[(i + 1) % k]
            require(0 <= u < V and 0 <= v < V and u != v, f"Invalid edge ({u},{v})")
            e = (min(u, v), max(u, v))
            edge_face_count[e] = edge_face_count.get(e, 0) + 1
            adj_sets[u].add(v)
            adj_sets[v].add(u)
            vertex_face_count[u] += 1

    E = len(edge_face_count)
    F = len(faces)
    require(E == 30 and F == 12, f"Unexpected E={E}, F={F}")
    require(V - E + F == 2, f"Euler check failed: {V}-{E}+{F}")
    require(all(c == 2 for c in edge_face_count.values()), "Every edge must lie on exactly 2 faces")
    require(all(cnt == 3 for cnt in vertex_face_count), "Every vertex must lie on exactly 3 faces")

    adj = [sorted(s) for s in adj_sets]
    require(all(len(nb) == 3 for nb in adj), "Graph must be cubic")

    del_checks = 0
    for k in (1, 2):
        for rem in combinations(range(V), k):
            blk = set(rem)
            start = next(x for x in range(V) if x not in blk)
            d = bfs_dist(adj, start, blk)
            reached = sum(1 for x in range(V) if x not in blk and d[x] >= 0)
            require(reached == V - k, f"Disconnected after removing {rem}")
            del_checks += 1

    dist_mat = [bfs_dist(adj, u) for u in range(V)]
    pairs_tested = 0
    for a, b in combinations(range(V), 2):
        pairs_tested += 1
        require(
            len({(dist_mat[a][x], dist_mat[b][x]) for x in range(V)}) < V,
            f"Pair ({a},{b}) unexpectedly resolves",
        )
    triples_tested = 0
    for a, b, c in combinations(range(V), 3):
        triples_tested += 1
        require(
            len({(dist_mat[a][x], dist_mat[b][x], dist_mat[c][x]) for x in range(V)}) < V,
            f"Triple ({a},{b},{c}) unexpectedly resolves",
        )

    w4 = data["resolving_witness_4"]
    require(len(w4) == 4, "Expected 4-vertex witness")
    require(
        len({tuple(dist_mat[w][x] for w in w4) for x in range(V)}) == V,
        f"Witness {w4} does not resolve",
    )

    print(
        f"V20_46_FULLERENE_DIM4_OK faces=6+6 euler=2 deleted_checks={del_checks} "
        f"pairs={pairs_tested} triples={triples_tested} witness={','.join(map(str, w4))}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
