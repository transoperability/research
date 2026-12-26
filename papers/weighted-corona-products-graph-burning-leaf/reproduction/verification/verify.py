"""Pure-integer dual-solver verification for Weighted Corona Graph Burning."""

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


def make_path_edges(k, w):
    return [(i, i + 1, w) for i in range(k - 1)]


def make_cycle_edges(k, w):
    edges = make_path_edges(k, w)
    edges.append((0, k - 1, w))
    return edges


def make_star_edges(k, w):
    return [(0, i, w) for i in range(1, k)]


def make_corona_edges(n_base, base_edges, m, attach_w, clique):
    n = n_base * (1 + m)
    edges = list(base_edges)
    for v in range(n_base):
        for j in range(m):
            lid = n_base + v * m + j
            edges.append((v, lid, attach_w))
        if clique:
            for j1 in range(m):
                for j2 in range(j1 + 1, m):
                    u1 = n_base + v * m + j1
                    u2 = n_base + v * m + j2
                    edges.append((u1, u2, 1))
    return n, edges


def k2_closed_form(attach_w, m):
    a = attach_w + 2
    b = attach_w + 1 if attach_w + 1 >= m + 1 else m + 1
    c = 2 * m + 1
    ans = a
    if b < ans:
        ans = b
    if c < ans:
        ans = c
    return ans


def check_retraction_non_expansive(n_base, base_edges, m, attach_w):
    """Verify the module retraction G o K_m -> G o K_2 is 1-Lipschitz."""
    n_m, e_m = make_corona_edges(n_base, base_edges, m, attach_w, True)
    n_2, e_2 = make_corona_edges(n_base, base_edges, 2, attach_w, True)
    d_m = all_pairs_dijkstra(n_m, e_m)
    d_2 = all_pairs_dijkstra(n_2, e_2)

    def retract(x):
        if x < n_base:
            return x
        rel = x - n_base
        v = rel // m
        j = rel % m
        return n_base + v * 2 + (0 if j == 0 else 1)

    for x in range(n_m):
        rx = retract(x)
        for y in range(x + 1, n_m):
            ry = retract(y)
            if d_2[rx][ry] > d_m[x][y]:
                return False
    return True


def run_verification(negative=False):
    checks = 0
    failures = 0

    # 1. Exact K_2 corona verification against closed form and clique stabilization
    k2_edges = make_path_edges(2, 1)
    for w in range(1, 7):
        for m in range(1, 8):
            if 2 * (1 + m) > 16:
                continue
            n_ind, e_ind = make_corona_edges(2, k2_edges, m, w, False)
            b_ind = dual_burn_number(n_ind, e_ind)
            pred = k2_closed_form(w, m)
            if negative and w == 4 and m == 2:
                pred = pred + 1
            checks += 1
            if b_ind != pred:
                failures += 1
                print("FAIL K2_IND", w, m, b_ind, pred)

            n_clq, e_clq = make_corona_edges(2, k2_edges, m, w, True)
            b_clq = dual_burn_number(n_clq, e_clq)
            checks += 1
            if m >= 2:
                expected_clq = 3 if w <= 2 else 4
                if b_clq != expected_clq:
                    failures += 1
                    print("FAIL K2_CLQ", w, m, b_clq, expected_clq)
            else:
                if b_clq != b_ind:
                    failures += 1
                    print("FAIL K2_M1", w, m, b_clq, b_ind)

            if m >= 2 and w <= 5 and m <= 4:
                checks += 1
                if not check_retraction_non_expansive(2, k2_edges, m, w):
                    failures += 1
                    print("FAIL RETRACT_K2", w, m)

    # 2. General base graphs: universal upper bound, saturation at m >= b(G)+W-1, and clique stabilization
    families = [
        ("P_3(w=1)", 3, make_path_edges(3, 1)),
        ("P_3(w=2)", 3, make_path_edges(3, 2)),
        ("P_4(w=1)", 4, make_path_edges(4, 1)),
        ("C_4(w=1)", 4, make_cycle_edges(4, 1)),
        ("K_{1,3}(w=1)", 4, make_star_edges(4, 1)),
        ("P_5(w=1)", 5, make_path_edges(5, 1)),
    ]

    for name, n_b, e_b in families:
        b_base = dual_burn_number(n_b, e_b)
        for w in [1, 2, 3]:
            b_k2_ref = None
            for m in [1, 2, 3, 4]:
                if n_b * (1 + m) > 16:
                    continue
                n_ind, e_ind = make_corona_edges(n_b, e_b, m, w, False)
                b_ind = dual_burn_number(n_ind, e_ind)
                checks += 1
                if b_ind > b_base + w:
                    failures += 1
                    print("FAIL UPPER_IND", name, w, m, b_ind, b_base + w)
                if m >= b_base + w - 1:
                    checks += 1
                    if b_ind != b_base + w:
                        failures += 1
                        print("FAIL SAT_IND", name, w, m, b_ind, b_base + w)

                n_clq, e_clq = make_corona_edges(n_b, e_b, m, w, True)
                b_clq = dual_burn_number(n_clq, e_clq)
                checks += 1
                if b_clq > b_base + w or b_clq > n_b + b_base:
                    failures += 1
                    print("FAIL UPPER_CLQ", name, w, m, b_clq)
                if m == 2:
                    b_k2_ref = b_clq
                elif m > 2 and b_k2_ref is not None:
                    checks += 1
                    if b_clq != b_k2_ref:
                        failures += 1
                        print("FAIL STAB_CLQ", name, w, m, b_clq, b_k2_ref)
                    checks += 1
                    if not check_retraction_non_expansive(n_b, e_b, m, w):
                        failures += 1
                        print("FAIL RETRACT", name, w, m)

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
