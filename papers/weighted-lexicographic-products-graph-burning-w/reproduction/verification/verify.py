"""Pure-integer dual-solver verification for Weighted Lexicographic Graph Burning."""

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
    return make_path(k, w) + [(0, k - 1, w)]


def make_star(k, w):
    return [(0, i, w) for i in range(1, k)]


def make_scaled_edges(edges, scale_w):
    return [(u, v, scale_w * w) for u, v, w in edges]


def make_lex_edges(n_g, e_g, m, scale_w, clique):
    n = n_g * m
    edges = []
    for u, v, w in e_g:
        sw = scale_w * w
        for x in range(m):
            for y in range(m):
                edges.append((u * m + x, v * m + y, sw))
    if clique:
        for u in range(n_g):
            for x in range(m):
                for y in range(x + 1, m):
                    edges.append((u * m + x, u * m + y, 1))
    return n, edges


def run_verification(negative=False):
    checks = 0
    failures = 0

    families = [
        ("K_2(1)", 2, make_path(2, 1), 1),
        ("P_3(1)", 3, make_path(3, 1), 1),
        ("P_3(2)", 3, make_path(3, 2), 2),
        ("C_4(1)", 4, make_cycle(4, 1), 1),
        ("P_4(1)", 4, make_path(4, 1), 1),
        ("K_{1,3}(1)", 4, make_star(4, 1), 1),
    ]

    for name, n_g, e_g, delta_max in families:
        for scale_w in [1, 2, 3]:
            b_scaled = dual_burn_number(n_g, make_scaled_edges(e_g, scale_w))
            b_clq_ref = None
            for m in [2, 3, 4]:
                if n_g * m > 16:
                    continue
                nc, ec = make_lex_edges(n_g, e_g, m, scale_w, True)
                bc = dual_burn_number(nc, ec)
                checks += 1
                if bc < b_scaled or bc > b_scaled + 1:
                    failures += 1
                    print("FAIL CLQ_SANDWICH", name, scale_w, m, bc, b_scaled)
                if b_clq_ref is None:
                    b_clq_ref = bc
                else:
                    checks += 1
                    if bc != b_clq_ref:
                        failures += 1
                        print("FAIL CLQ_STAB", name, scale_w, m, bc, b_clq_ref)

                ni, ei = make_lex_edges(n_g, e_g, m, scale_w, False)
                bi = dual_burn_number(ni, ei)
                bound = b_scaled + scale_w * delta_max
                if negative and name == "P_3(1)" and scale_w == 3 and m == 4:
                    bound = bi - 1
                checks += 1
                if bi > bound:
                    failures += 1
                    print("FAIL IND_RELAY_BOUND", name, scale_w, m, bi, bound)

    # Verify P_3(w_0) divergence for D = scale_w * w_0 >= 3
    p3_1 = make_path(3, 1)
    for scale_w in [3, 4, 5]:
        nc, ec = make_lex_edges(3, p3_1, 2, scale_w, True)
        bc = dual_burn_number(nc, ec)
        checks += 1
        if bc != 4:
            failures += 1
            print("FAIL P3_CLQ4", scale_w, bc)

    # Check P_3(1) with scale_w=3, m=5 (n=15) reaches D+2 = 5
    ni5, ei5 = make_lex_edges(3, p3_1, 5, 3, False)
    bi5 = dual_burn_number(ni5, ei5)
    checks += 1
    if bi5 != 5:
        failures += 1
        print("FAIL P3_SAT5", bi5)

    # Verify retraction monotonicity check on P_3(1) with W=2, m=2->3
    n2, e2 = make_lex_edges(3, p3_1, 2, 2, False)
    n3, e3 = make_lex_edges(3, p3_1, 3, 2, False)
    checks += 1
    if dual_burn_number(n2, e2) > dual_burn_number(n3, e3):
        failures += 1
        print("FAIL RETRACT_MONO")

    print("CHECKS=" + str(checks))
    print("FAILURES=" + str(failures))
    if failures != 0:
        sys.exit(1)


def main():
    args = sys.argv[1:]
    if not args:
        run_verification(negative=False)
    elif args == ["--negative"]:
        run_verification(negative=True)
    else:
        print("UNKNOWN_ARGS=" + " ".join(args))
        sys.exit(2)


if __name__ == "__main__":
    main()
