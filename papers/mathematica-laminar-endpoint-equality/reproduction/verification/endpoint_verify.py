"""Exhaustive endpoint counts for packed simple graphs on six vertices."""
import itertools


N = 6
T = 2


def partitions(n):
    a = [0] * n

    def rec(i, m):
        if i == n:
            yield list(a)
            return
        for v in range(m + 2):
            a[i] = v
            yield from rec(i + 1, max(m, v))
    yield from rec(0, -1)


def cut_edges(n, adj, S):
    return sum(bin(adj[u] & ~S & ((1 << n) - 1)).count("1")
               for u in range(n) if (S >> u) & 1)


def packed(n, adj, parts, t):
    for p in parts:
        k = max(p) + 1
        if k < 2:
            continue
        masks = [0] * k
        for v, g in enumerate(p):
            masks[g] |= 1 << v
        delta = sum(cut_edges(n, adj, m) for m in masks) // 2
        if delta < t * (k - 1):
            return False
    return True


def crossing(a, b, n):
    full = (1 << n) - 1
    return bool(a & b) and bool(a & ~b) and bool(b & ~a) and bool(~(a | b) & full)


def exhaustive():
    n = N
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    parts = list(partitions(n))
    graphs = packed_count = cuts_total = pairs = 0
    for mask in range(1 << len(edges)):
        adj = [0] * n
        for b, (i, j) in enumerate(edges):
            if (mask >> b) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
        graphs += 1
        if not packed(n, adj, parts, T):
            continue
        packed_count += 1
        cuts = [S for S in range(1, (1 << n) - 1)
                if not (S & 1) and cut_edges(n, adj, S) <= 3 * T // 2]
        cuts_total += len(cuts)
        pairs += sum(1 for a, b in itertools.combinations(cuts, 2) if crossing(a, b, n))
    return graphs, packed_count, cuts_total, pairs


if __name__ == "__main__":
    graphs, packed_count, cuts, pairs = exhaustive()
    good = (graphs, packed_count, cuts, pairs) == (32768, 4608, 14160, 0)
    print(f"SUMMARY: graphs={graphs} packed={packed_count} cuts={cuts} crossings={pairs}")
    raise SystemExit(0 if good else 1)
