"""Exact integer verifier for the 26-pair equidistant bisector cover of G(1,4,0)."""

from collections import deque
from itertools import combinations


PAIRS_26 = (
    (0, 10, 3276),
    (5, 15, 2716),
    (0, 30, 1296),
    (5, 35, 972),
    (10, 20, 396),
    (15, 25, 312),
    (2, 12, 136),
    (8, 18, 136),
    (2, 32, 108),
    (12, 22, 108),
    (20, 30, 80),
    (2, 22, 68),
    (8, 28, 68),
    (25, 35, 48),
    (3, 13, 24),
    (3, 33, 24),
    (7, 17, 24),
    (13, 23, 24),
    (1, 11, 8),
    (1, 31, 8),
    (4, 14, 8),
    (4, 34, 8),
    (6, 16, 8),
    (9, 19, 8),
    (11, 21, 8),
    (14, 24, 8),
)


def build_g140():
    """Construct G(1,4,0) on Z_4 x Z_10 with sum set {(3,0), (0,9), (3,9)}."""
    sum_set = {(3, 0), (0, 9), (3, 9)}
    adj = [list() for _ in range(40)]
    for u in range(40):
        a1, c1 = divmod(u, 10)
        for v in range(u + 1, 40):
            a2, c2 = divmod(v, 10)
            if ((a1 + a2) % 4, (c1 + c2) % 10) in sum_set:
                adj[u].append(v)
                adj[v].append(u)
    return adj


def bfs_distances(adj, start):
    """Compute shortest-path distances from start using integer BFS."""
    dist = [-1] * 40
    dist[start] = 0
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        next_d = dist[cur] + 1
        for nxt in adj[cur]:
            if dist[nxt] == -1:
                dist[nxt] = next_d
                queue.append(nxt)
    return dist


def is_connected_without(adj, deleted):
    """Check whether G - deleted is connected."""
    remaining = [v for v in range(40) if v not in deleted]
    seen = {remaining[0]}
    queue = deque([remaining[0]])
    while queue:
        cur = queue.popleft()
        for nxt in adj[cur]:
            if nxt not in deleted and nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return len(seen) == len(remaining)


def main():
    adj = build_g140()
    edge_sum = 0
    for u in range(40):
        if len(adj[u]) != 3:
            raise SystemExit(f"Non-cubic vertex {u}: degree={len(adj[u])}")
        edge_sum += len(adj[u])
    if edge_sum != 120:
        raise SystemExit(f"Unexpected degree sum: {edge_sum}")

    deleted_checks = 0
    for u in range(40):
        deleted_checks += 1
        if not is_connected_without(adj, {u}):
            raise SystemExit(f"Disconnected after deleting {u}")
    for u, v in combinations(range(40), 2):
        deleted_checks += 1
        if not is_connected_without(adj, {u, v}):
            raise SystemExit(f"Disconnected after deleting {u},{v}")
    if deleted_checks != 820:
        raise SystemExit(f"Unexpected deleted_checks: {deleted_checks}")

    dist = [bfs_distances(adj, u) for u in range(40)]
    for u in range(40):
        for v in range(40):
            if dist[u][v] < 0:
                raise SystemExit(f"Unreachable pair {u},{v}")

    witness = (0, 1, 2, 25)
    for u, v in combinations(range(40), 2):
        if all(dist[w][u] == dist[w][v] for w in witness):
            raise SystemExit(f"Witness {witness} fails on pair {u},{v}")

    if not (
        dist[0][3] == dist[0][33]
        and dist[1][3] == dist[1][33]
        and dist[2][3] == dist[2][33]
        and dist[25][3] == 4
        and dist[25][33] == 3
    ):
        raise SystemExit("Example pair (3, 33) distance mismatch")

    all_triples_count = sum(1 for _ in combinations(range(40), 3))
    if all_triples_count != 9880:
        raise SystemExit(f"Unexpected total triples: {all_triples_count}")

    covered = set()
    bisector_sizes = []
    for idx, (u, v, expected_new) in enumerate(PAIRS_26):
        bisector = [w for w in range(40) if dist[w][u] == dist[w][v]]
        bisector_sizes.append(len(bisector))
        before = len(covered)
        for triple in combinations(bisector, 3):
            covered.add(triple)
        gained = len(covered) - before
        if gained != expected_new:
            raise SystemExit(
                f"Pair {idx} ({u},{v}) gained {gained}, expected {expected_new}"
            )
        if idx == 24:
            after_25 = len(covered)

    if len(covered) != 9880:
        raise SystemExit(f"Incomplete cover: {len(covered)} != 9880")
    if after_25 != 9872:
        raise SystemExit(f"Unexpected 25-pair coverage: {after_25}")

    print(
        "order=40 edges=60 deleted_checks=820 witness=0,1,2,25 "
        f"pairs=26 bisector0={bisector_sizes[0]} "
        f"covered_25={after_25} covered_26={len(covered)} "
        "control_25pairs_incomplete=True"
    )


if __name__ == "__main__":
    main()
