#!/usr/bin/env python3
"""Supplementary input checks (stdlib only, read-only): 3-connectivity of each of the 43 input
graphs, and pairwise nonisomorphism of the input graphs within each order.

Invariant per graph: the sorted list, over vertices v, of the sorted tuple of BFS distances
from v to every vertex lying on a 5-cycle. Isomorphisms carry 5-cycles to 5-cycles and
preserve distances, so isomorphic graphs have equal invariants. Pairs of equal order with
equal invariants (if any) get an exact backtracking isomorphism test.
3-connectivity: the graph minus any two vertices is connected.
Usage: python3 -I -B check_inputs_supplement.py <archive_dir>
"""
import csv, json, os, sys, itertools
from collections import deque, defaultdict


def decode_graph6(s):
    s = s.strip()
    if s[0] == "~":
        n = ((ord(s[1]) - 63) << 12) | ((ord(s[2]) - 63) << 6) | (ord(s[3]) - 63); pos = 4
    else:
        n = ord(s[0]) - 63; pos = 1
    bits = [((ord(ch) - 63) >> b) & 1 for ch in s[pos:] for b in range(5, -1, -1)]
    adj = [[] for _ in range(n)]
    bi = 0
    for j in range(1, n):
        for i in range(j):
            if bits[bi]:
                adj[i].append(j); adj[j].append(i)
            bi += 1
    return adj


def bfs(adj, s):
    d = [-1] * len(adj); d[s] = 0; q = deque([s])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if d[w] < 0:
                d[w] = d[u] + 1; q.append(w)
    return d


def five_cycle_vertices(adj):
    sets = [set(a) for a in adj]
    on = set()
    for u in range(len(adj)):
        for a, b in itertools.combinations(adj[u], 2):
            for x in adj[a]:
                if x in (u, b):
                    continue
                for y in adj[b]:
                    if y in (u, a, x):
                        continue
                    if y in sets[x]:
                        on.update((u, a, b, x, y))
    return on


def invariant(adj):
    P = sorted(five_cycle_vertices(adj))
    D = [bfs(adj, p) for p in P]
    return (len(adj), len(P), tuple(sorted(tuple(sorted(Dp[v] for Dp in D)) for v in range(len(adj)))))


def three_connected(adj):
    n = len(adj)
    for a, b in itertools.combinations(range(n), 2):
        s = next(v for v in range(n) if v not in (a, b))
        seen = {a, b, s}; q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w); q.append(w)
        if len(seen) != n:
            return False
    return True


def isomorphic(a1, a2):
    n = len(a1)
    if n != len(a2):
        return False
    s1 = [set(x) for x in a1]; s2 = [set(x) for x in a2]
    order = [v for v in range(n) if bfs(a1, 0)[v] >= 0]
    order.sort(key=lambda v: bfs(a1, 0)[v])
    mp, used = {}, set()

    def dfs(i):
        if i == n:
            return True
        x = order[i]
        for y in range(n):
            if y in used or len(a1[x]) != len(a2[y]):
                continue
            if all(((nx in s1[x]) == (mp[nx] in s2[y])) for nx in mp):
                mp[x] = y; used.add(y)
                if dfs(i + 1):
                    return True
                del mp[x]; used.discard(y)
        return False
    return dfs(0)


def main():
    root = sys.argv[1]
    graphs = []
    for r in json.load(open(os.path.join(root, "witnesses", "ipr_n84_92_d23.json"))):
        graphs.append((r["n"], "json:idx%d" % r["buckygen_idx"], r["adj"]))
    with open(os.path.join(root, "witnesses", "n102_d23.csv")) as f:
        for i, row in enumerate(csv.reader(f), 1):
            if row:
                graphs.append((int(row[0]), "csv:row%d" % i, decode_graph6(row[1])))
    by_n = defaultdict(list)
    for n, name, adj in graphs:
        if len(adj) != n:
            raise SystemExit("order mismatch " + name)
        if not three_connected(adj):
            raise SystemExit("not 3-connected " + name)
        by_n[n].append((name, adj, invariant(adj)))
    # self-check: a relabelled copy must give the same invariant and pass the exact test
    g = graphs[0][2]; perm = list(range(len(g)))[::-1]
    h = [None] * len(g)
    for v in range(len(g)):
        h[perm[v]] = [perm[w] for w in g[v]]
    cut = [[1], [0, 2], [1, 3], [2]]  # path on 4 vertices: not 3-connected
    if invariant(g) != invariant(h) or not isomorphic(g, h) or three_connected(cut):
        raise SystemExit("self-check failed")
    collisions = exact_tests = 0
    for n in sorted(by_n):
        grp = by_n[n]
        for (n1, g1, i1), (n2, g2, i2) in itertools.combinations(grp, 2):
            if i1 == i2:
                collisions += 1; exact_tests += 1
                if isomorphic(g1, g2):
                    raise SystemExit("ISOMORPHIC PAIR %s %s" % (n1, n2))
        print("order %d: %d graphs, %d distinct invariants" % (n, len(grp), len({x[2] for x in grp})))
    print("INPUT_CHECKS_OK graphs=%d three_connected=all orders=%d invariant_collisions=%d exact_tests_nonisomorphic=%d"
          % (len(graphs), len(by_n), collisions, exact_tests))


if __name__ == "__main__":
    main()
