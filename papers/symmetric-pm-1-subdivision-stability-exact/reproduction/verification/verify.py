#!/usr/bin/env python3
"""Pure-integer dual-solver verifier for symmetric +/-1 single-edge subdivision stability."""

import heapq
import itertools
import json
import sys


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def dijkstra_all_pairs(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        check(isinstance(w, int) and w >= 1, f"Invalid edge weight: {w}")
        adj[u].append((v, w))
        adj[v].append((u, w))

    inf = 10**18
    dist = []
    for s in range(n):
        d = [inf] * n
        d[s] = 0
        pq = [(0, s)]
        while pq:
            du, u = heapq.heappop(pq)
            if du != d[u]:
                continue
            for v, w in adj[u]:
                nd = du + w
                if nd < d[v]:
                    d[v] = nd
                    heapq.heappush(pq, (nd, v))
        check(all(x < inf for x in d), "Disconnected graph")
        dist.append(d)
    return dist


def floyd_warshall(n, edges):
    inf = 10**18
    dist = [[inf] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w
    for k in range(n):
        for i in range(n):
            dik = dist[i][k]
            if dik == inf:
                continue
            for j in range(n):
                nd = dik + dist[k][j]
                if nd < dist[i][j]:
                    dist[i][j] = nd
    return dist


def verify_dual_shortest_paths(n, edges):
    d1 = dijkstra_all_pairs(n, edges)
    d2 = floyd_warshall(n, edges)
    diff = 0
    for i in range(n):
        for j in range(n):
            if d1[i][j] != d2[i][j]:
                diff += 1
    check(diff == 0, f"Dual shortest-path DIFF={diff}")
    return d1


def subdivide_edge(n, edges, u_s, v_s, w1, w2):
    s = n
    new_edges = []
    found = False
    for a, b, w in edges:
        if not found and ((a == u_s and b == v_s) or (a == v_s and b == u_s)):
            check(w == w1 + w2, f"Weight mismatch: {w} != {w1} + {w2}")
            found = True
            new_edges.append((u_s, s, w1))
            new_edges.append((s, v_s, w2))
        else:
            new_edges.append((a, b, w))
    check(found, "Subdivided edge not found")
    return n + 1, new_edges


def ball_masks(n, dist, max_r):
    masks = [[0] * (max_r + 1) for _ in range(n)]
    for v in range(n):
        for r in range(max_r + 1):
            m = 0
            for x in range(n):
                if dist[v][x] <= r:
                    m |= (1 << x)
            masks[v][r] = m
    return masks


def burns_graph(n, masks, schedule):
    full = (1 << n) - 1
    L = len(schedule)
    cov = 0
    for t, b in enumerate(schedule):
        cov |= masks[b][L - 1 - t]
    return cov == full


def perm_hamming(n, x_tuple, y_tuple):
    cx = [0] * n
    cy = [0] * n
    for v in x_tuple:
        cx[v] += 1
    for v in y_tuple:
        cy[v] += 1
    s = 0
    for v in range(n):
        s += abs(cx[v] - cy[v])
    check(s % 2 == 0, "Parity error")
    return s // 2


def compute_bw_exact(n, masks, max_L):
    for L in range(1, max_L + 1):
        for sched in itertools.product(range(n), repeat=L):
            if burns_graph(n, masks, sched):
                return L, sched
    raise AssertionError("max_L too small for bw")


INF = 10**9


def compute_q_exact(n, masks, prefix):
    L = len(prefix)
    best = INF
    for sched in itertools.product(range(n), repeat=L):
        if burns_graph(n, masks, sched):
            d = perm_hamming(n, prefix, sched)
            if d < best:
                best = d
                if best == 0:
                    return 0
    return best


def a_prefix(U, pi, k):
    return tuple(U) + tuple(pi[:k])


def compute_k_star(q_vals, q):
    for k, val in enumerate(q_vals):
        if val <= q:
            return k
    return INF


def verify_theorem1_subdivision(negative=False):
    cases = [
        {
            "name": "P4_w112_subdiv_23",
            "n": 4,
            "edges": [(0, 1, 1), (1, 2, 1), (2, 3, 2)],
            "sub": (2, 3, 1, 1),
            "U": [1],
            "pi": [3, 0, 2, 1, 3, 0],
            "k_max": 2,
        },
        {
            "name": "C3_w112_subdiv_12",
            "n": 3,
            "edges": [(0, 1, 1), (0, 2, 1), (1, 2, 2)],
            "sub": (1, 2, 1, 1),
            "U": [0],
            "pi": [1, 2, 0, 1, 2, 0],
            "k_max": 2,
        },
        {
            "name": "Star4_w113_subdiv_03",
            "n": 4,
            "edges": [(0, 1, 1), (0, 2, 1), (0, 3, 3)],
            "sub": (0, 3, 1, 2),
            "U": [0, 1],
            "pi": [2, 3, 0, 1, 2, 3],
            "k_max": 2,
        },
        {
            "name": "K3_pendant_w2_subdiv",
            "n": 4,
            "edges": [(0, 1, 1), (1, 2, 1), (0, 2, 1), (2, 3, 2)],
            "sub": (2, 3, 1, 1),
            "U": [0],
            "pi": [3, 1, 2, 0, 3, 1],
            "k_max": 2,
        },
    ]

    checks = 0
    rows = []
    for c in cases:
        n = c["n"]
        u_s, v_s, w1, w2 = c["sub"]
        ns, edges_s = subdivide_edge(n, c["edges"], u_s, v_s, w1, w2)

        dg = verify_dual_shortest_paths(n, c["edges"])
        dgs = verify_dual_shortest_paths(ns, edges_s)
        checks += n * n + ns * ns

        for i in range(n):
            for j in range(n):
                check(dg[i][j] == dgs[i][j], f"{c['name']}: non-isometric on ({i},{j})")
                checks += 1

        cr = len(c["U"])
        max_L = cr + c["k_max"] + 2
        mg = ball_masks(n, dg, max_L)
        mgs = ball_masks(ns, dgs, max_L)

        bw_g, _ = compute_bw_exact(n, mg, max_L)
        bw_gs, _ = compute_bw_exact(ns, mgs, max_L)
        check(bw_g - 1 <= bw_gs <= bw_g + 1, f"{c['name']}: +/-1 bw bound violated: {bw_g}, {bw_gs}")
        checks += 2

        qg = [compute_q_exact(n, mg, a_prefix(c["U"], c["pi"], k)) for k in range(c["k_max"] + 2)]
        qgs = [compute_q_exact(ns, mgs, a_prefix(c["U"], c["pi"], k)) for k in range(c["k_max"] + 2)]

        for k in range(c["k_max"] + 1):
            if qg[k] < INF:
                check(qgs[k + 1] <= qg[k] + 1, f"{c['name']}: +1 shift G->Gs failed at k={k}")
                checks += 1
            if qgs[k] < INF:
                check(qg[k + 1] <= qgs[k] + 1, f"{c['name']}: +1 shift Gs->G failed at k={k}")
                checks += 1

        for q in range(cr + 1):
            kg_q = compute_k_star(qg, q)
            kgs_q = compute_k_star(qgs, q)
            kgs_q1 = compute_k_star(qgs, q + 1)
            kg_q1 = compute_k_star(qg, q + 1)
            if kg_q <= c["k_max"]:
                check(kgs_q1 <= kg_q + 1, f"{c['name']}: +1 horizon shift G->Gs failed at q={q}")
                checks += 1
            if kgs_q <= c["k_max"]:
                check(kg_q1 <= kgs_q + 1, f"{c['name']}: +1 horizon shift Gs->G failed at q={q}")
                checks += 1

        rows.append({
            "name": c["name"],
            "n": n,
            "bw_g": bw_g,
            "bw_gs": bw_gs,
            "qg0": qg[0],
            "qgs0": qgs[0],
            "qgs1": qgs[1],
            "qg1": qg[1],
        })

    if negative:
        # Deliberately test a false Claim: bw_gs >= bw_g (violated by T* below)
        t_n = 6
        t_edges = [(0, 4, 2), (0, 5, 2), (0, 3, 3), (0, 1, 3), (1, 2, 2)]
        ts_n, ts_edges = subdivide_edge(t_n, t_edges, 1, 2, 1, 1)
        dt = verify_dual_shortest_paths(t_n, t_edges)
        dts = verify_dual_shortest_paths(ts_n, ts_edges)
        mt = ball_masks(t_n, dt, 4)
        mts = ball_masks(ts_n, dts, 4)
        bw_t, _ = compute_bw_exact(t_n, mt, 4)
        bw_ts, _ = compute_bw_exact(ts_n, mts, 4)
        check(bw_ts >= bw_t, f"NEGATIVE_CONTROL_TRIGGERED: bw(T*_s)={bw_ts} < bw(T*)={bw_t}")

    return rows, checks


def verify_minus1_tightness_tstar():
    # Tree T*: 6 vertices, edges (0,4,2), (0,5,2), (0,3,3), (0,1,3), (1,2,2)
    # Subdivide (1,2) of weight 2 into (1,1) via vertex s=6: bw(T*)=4, bw(T*_s)=3
    t_n = 6
    t_edges = [(0, 4, 2), (0, 5, 2), (0, 3, 3), (0, 1, 3), (1, 2, 2)]
    ts_n, ts_edges = subdivide_edge(t_n, t_edges, 1, 2, 1, 1)
    dt = verify_dual_shortest_paths(t_n, t_edges)
    dts = verify_dual_shortest_paths(ts_n, ts_edges)
    checks = t_n * t_n + ts_n * ts_n
    for i in range(t_n):
        for j in range(t_n):
            check(dt[i][j] == dts[i][j], "T* non-isometric")
            checks += 1

    mt = ball_masks(t_n, dt, 4)
    mts = ball_masks(ts_n, dts, 4)
    # Verify no 3-round schedule burns T*
    has_3_t = any(burns_graph(t_n, mt, sched) for sched in itertools.product(range(t_n), repeat=3))
    check(not has_3_t, "Expected bw(T*) > 3")
    check(burns_graph(t_n, mt, (0, 1, 2, 3)), "Expected (0,1,2,3) to burn T* in 4 rounds")
    bw_t = 4
    # Verify (0, 6, 3) burns T*_s in 3 rounds, and no 2-round schedule burns T*_s
    has_2_ts = any(burns_graph(ts_n, mts, sched) for sched in itertools.product(range(ts_n), repeat=2))
    check(not has_2_ts, "Expected bw(T*_s) > 2")
    check(burns_graph(ts_n, mts, (0, 6, 3)), "Expected (0,6,3) to burn T*_s in 3 rounds")
    bw_ts = 3
    check(bw_ts == bw_t - 1, "Exact -1 shift failed on T*")
    checks += 5
    return {"name": "T_star_subdiv_12", "n": t_n, "bw_g": bw_t, "bw_gs": bw_ts, "sched_gs": [0, 6, 3]}, checks


def verify_theorem2_exactness():
    rows = []
    checks = 0
    for W in [2, 3, 4]:
        n = 4
        edges_g = [(0, 1, 1), (1, 2, 1), (2, 3, W)]
        ns, edges_s = subdivide_edge(n, edges_g, 2, 3, 1, W - 1)
        dg = verify_dual_shortest_paths(n, edges_g)
        dgs = verify_dual_shortest_paths(ns, edges_s)
        checks += n * n + ns * ns
        mg = ball_masks(n, dg, W + 4)
        mgs = ball_masks(ns, dgs, W + 4)

        bw_g, _ = compute_bw_exact(n, mg, 4)
        bw_gs, _ = compute_bw_exact(ns, mgs, 4)

        U = [1, 3]
        pi = [0, 2, 1, 3]
        qg0 = compute_q_exact(n, mg, a_prefix(U, pi, 0))
        qgs0 = compute_q_exact(ns, mgs, a_prefix(U, pi, 0))
        qgs1 = compute_q_exact(ns, mgs, a_prefix(U, pi, 1))
        check(bw_g == 2 and bw_gs == 3, f"Exactness bw mismatch at W={W}")
        check(qg0 == 0 and qgs0 == INF and qgs1 == 0, f"Exactness q* mismatch at W={W}")
        checks += 2
        rows.append({
            "W": W,
            "bw_g": bw_g,
            "bw_gs": bw_gs,
            "qg0": qg0,
            "qgs0": qgs0,
            "qgs1": qgs1,
        })
    return rows, checks


def main():
    args = sys.argv[1:]
    negative = False
    for a in args:
        if a == "--negative":
            negative = True
        else:
            sys.stderr.write(f"Unknown argument: {a}\n")
            sys.exit(2)

    if negative:
        try:
            verify_theorem1_subdivision(negative=True)
        except AssertionError as exc:
            sys.stdout.write(f"NEGATIVE_CONTROL_FAIL: {exc}\n")
            sys.exit(1)
        sys.stderr.write("ERROR: negative control unexpectedly passed\n")
        sys.exit(0)

    t1, c1 = verify_theorem1_subdivision(negative=False)
    tm1, cm1 = verify_minus1_tightness_tstar()
    t2, c2 = verify_theorem2_exactness()
    total_checks = c1 + cm1 + c2
    summary = {
        "theorem1_cases": t1,
        "minus1_tightness": tm1,
        "theorem2_cases": t2,
        "checks": total_checks,
        "failures": 0,
        "all_checks_passed": True,
    }
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
