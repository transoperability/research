"""Pure-integer dual-solver verification for Weighted Graph Joins."""

import heapq
import sys


INF = 1000000000


def all_pairs_dijkstra(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    dist = [[INF] * n for _ in range(n)]
    for s in range(n):
        dist[s][s] = 0
        pq = [(0, s)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[s][u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[s][v]:
                    dist[s][v] = nd
                    heapq.heappush(pq, (nd, v))
    return dist


def all_pairs_floyd_warshall(n, edges):
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            for j in range(n):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
    return dist


def burn_number_from_dist(n, dist):
    full = (1 << n) - 1
    for b in range(1, n + 1):
        masks = []
        for r in range(b - 1, -1, -1):
            seen = set()
            rm = []
            for v in range(n):
                m = 0
                dv = dist[v]
                for u in range(n):
                    if dv[u] <= r:
                        m |= 1 << u
                if m not in seen:
                    seen.add(m)
                    rm.append(m)
            masks.append(rm)
        memo = {}

        def can(idx, covered):
            if covered == full:
                return True
            if idx == b:
                return False
            key = (idx, covered)
            if key in memo:
                return memo[key]
            for m in masks[idx]:
                if (m | covered) != covered:
                    if can(idx + 1, covered | m):
                        memo[key] = True
                        return True
            memo[key] = False
            return False

        if can(0, 0):
            return b
    return n


def dual_burn_number(n, edges):
    d1 = all_pairs_dijkstra(n, edges)
    d2 = all_pairs_floyd_warshall(n, edges)
    if d1 != d2:
        raise ValueError("Solver distance mismatch")
    b1 = burn_number_from_dist(n, d1)
    b2 = burn_number_from_dist(n, d2)
    if b1 != b2:
        raise ValueError("Solver burning-number mismatch")
    return b1


def make_path(k, w):
    return [(i, i + 1, w) for i in range(k - 1)]


def make_cycle(k, w):
    edges = make_path(k, w)
    edges.append((0, k - 1, w))
    return edges


def make_edgeless(k):
    return []


def make_disjoint(n1, e1, n2, e2):
    edges = list(e1) + [(u + n1, v + n1, w) for u, v, w in e2]
    return n1 + n2, edges


def make_join(n1, e1, n2, e2, attach_w):
    n, edges = make_disjoint(n1, e1, n2, e2)
    for u in range(n1):
        for v in range(n2):
            edges.append((u, n1 + v, attach_w))
    return n, edges


def predict_join_trichotomy(b1, b2, b_dis, attach_w):
    if b_dis <= attach_w:
        return b_dis
    min_b = b1 if b1 <= b2 else b2
    if min_b <= attach_w + 1:
        return attach_w + 1
    return attach_w + 2


def run_verification(negative=False):
    checks = 0
    failures = 0

    families = [
        ("K_2(1)", 2, make_path(2, 1)),
        ("P_3(1)", 3, make_path(3, 1)),
        ("P_3(2)", 3, make_path(3, 2)),
        ("C_4(1)", 4, make_cycle(4, 1)),
        ("P_4(2)", 4, make_path(4, 2)),
        ("E_3", 3, make_edgeless(3)),
        ("E_4", 4, make_edgeless(4)),
        ("P_5(1)", 5, make_path(5, 1)),
    ]

    base_b = {}
    for name, n_g, e_g in families:
        base_b[name] = dual_burn_number(n_g, e_g)

    for name1, n1, e1 in families:
        b1 = base_b[name1]
        for name2, n2, e2 in families:
            b2 = base_b[name2]
            n_dis, e_dis = make_disjoint(n1, e1, n2, e2)
            b_dis = dual_burn_number(n_dis, e_dis)
            for w in [1, 2, 3, 4, 5, 6]:
                n_j, e_j = make_join(n1, e1, n2, e2, w)
                b_j = dual_burn_number(n_j, e_j)
                pred = predict_join_trichotomy(b1, b2, b_dis, w)
                if negative and name1 == "E_3" and name2 == "E_4" and w == 4:
                    pred = pred + 1
                checks += 1
                if b_j != pred:
                    failures += 1
                    print("FAIL", name1, name2, w, b_j, pred)

    print("CHECKS=" + str(checks))
    print("FAILURES=" + str(failures))
    return 0 if failures == 0 else 1


def main(argv):
    args = argv[1:]
    if len(args) == 0:
        return run_verification(negative=False)
    if args == ["--negative"]:
        return run_verification(negative=True)
    print("USAGE_ERROR: unknown argument", args)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
