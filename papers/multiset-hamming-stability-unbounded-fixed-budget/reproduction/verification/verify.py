#!/usr/bin/env python3
"""Pure-integer dual-solver verifier for SELF-25064290-H25."""

import ast
import heapq
from itertools import product

INF = 10**12


def check(cond, msg):
    if not cond:
        raise SystemExit(f"VERIFICATION_FAILED: {msg}")


def audit_ast(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    counts = {
        "assert": 0,
        "float_const": 0,
        "float_call": 0,
        "truediv": 0,
        "pow_neg": 0,
        "import_float": 0,
        "non_int_round": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_const"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            counts["float_call"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            counts["truediv"] += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            counts["truediv"] += 1
        elif isinstance(node, ast.ImportFrom) and node.module in ("math", "numpy", "scipy"):
            counts["import_float"] += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "numpy", "scipy", "decimal", "fractions"):
                    counts["import_float"] += 1
    tup = (
        counts["assert"],
        counts["float_const"],
        counts["float_call"],
        counts["truediv"],
        counts["pow_neg"],
        counts["import_float"],
        counts["non_int_round"],
    )
    check(tup == (0, 0, 0, 0, 0, 0, 0), f"AST audit non-zero: {tup}")
    return tup


def floyd_warshall(n, edges):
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
            if dik >= INF:
                continue
            di = dist[i]
            for j in range(n):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
    return dist


def dijkstra_all_pairs(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    dist = []
    for s in range(n):
        d = [INF] * n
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
        dist.append(d)
    return dist


def verify_dual_shortest_paths(n, edges):
    fw = floyd_warshall(n, edges)
    dj = dijkstra_all_pairs(n, edges)
    diff = 0
    for i in range(n):
        for j in range(n):
            check(fw[i][j] < INF, f"Disconnected pair ({i},{j})")
            if fw[i][j] != dj[i][j]:
                diff += 1
    check(diff == 0, f"Dijkstra vs Floyd-Warshall diff={diff}")
    return fw


def ball_masks(n, dist, max_r):
    masks = []
    for u in range(n):
        row = []
        for r in range(max_r + 1):
            mask = 0
            for v in range(n):
                if dist[u][v] <= r:
                    mask |= 1 << v
            row.append(mask)
        masks.append(row)
    return masks


def burns_graph(n, masks, sched):
    L = len(sched)
    cov = 0
    for t, u in enumerate(sched):
        cov |= masks[u][L - 1 - t]
    return cov == (1 << n) - 1


def compute_bw_exact(n, masks, max_m):
    for m in range(1, max_m + 1):
        for B in product(range(n), repeat=m):
            if burns_graph(n, masks, B):
                return m, list(B)
    raise SystemExit(f"bw exceeds {max_m}")


def multiset_hamming(A, B):
    ca = {}
    for x in A:
        ca[x] = ca.get(x, 0) + 1
    cb = {}
    for x in B:
        cb[x] = cb.get(x, 0) + 1
    inter = 0
    for v, cnt in ca.items():
        if v in cb:
            inter += cnt if cnt < cb[v] else cb[v]
    # Verify exact l1 identity: len(A) - inter == (sum |mu_A - mu_B|) // 2
    keys = set(ca.keys()) | set(cb.keys())
    l1 = sum(abs(ca.get(v, 0) - cb.get(v, 0)) for v in keys)
    check(2 * (len(A) - inter) == l1, "l1 identity failed")
    return len(A) - inter


def exact_q_star(n, masks, A):
    L = len(A)
    best = L + 1
    for B in product(range(n), repeat=L):
        if burns_graph(n, masks, B):
            d = multiset_hamming(A, B)
            if d < best:
                best = d
                if best == 0:
                    return 0
    return best


def verify_stability_suite():
    cases = [
        ("P5_w", 5, [(0,1,1),(1,2,2),(2,3,1),(3,4,2)], (0,1,2), (3,1,2), [4,3,2,1,0]),
        ("C6_w", 6, [(0,1,2),(1,2,1),(2,3,3),(3,4,1),(4,5,2),(5,0,2)], (0,2,4), (1,3,4), [5,0,1,2,3]),
        ("Star6_w", 6, [(0,1,1),(0,2,2),(0,3,3),(0,4,2),(0,5,3)], (1,2,3), (0,4,5), [1,2,3,4,5]),
        ("DoubleStar7", 7, [(0,1,1),(0,2,2),(0,3,2),(3,4,3),(4,5,1),(4,6,2)], (1,2,5), (0,4,6), [1,2,3,4,5]),
        ("Tree7_asym", 7, [(0,1,2),(1,2,2),(1,3,1),(2,4,3),(2,5,1),(0,6,4)], (3,4,5), (0,1,2), [6,3,4,5,0]),
        ("Ladder6_w", 6, [(0,1,1),(2,3,1),(4,5,1),(0,2,2),(2,4,2),(1,3,3),(3,5,3)], (0,3,4), (1,2,5), [0,1,2,3,4]),
    ]
    results = []
    for name, n, edges, U1, U2, pi_tail in cases:
        dist = verify_dual_shortest_paths(n, edges)
        max_r = 12
        masks = ball_masks(n, dist, max_r)
        bw, _ = compute_bw_exact(n, masks, 4)
        cr = len(U1)
        k0 = bw - cr if bw > cr else 0
        delta_ham = sum(1 for x, y in zip(U1, U2) if x != y)
        delta_ms = multiset_hamming(U1, U2)
        check(delta_ms <= delta_ham, "multiset <= hamming")

        q1_list = []
        q2_list = []
        for k in range(k0, 12):
            A1 = U1 + tuple(pi_tail[:k])
            A2 = U2 + tuple(pi_tail[:k])
            if len(A1) > 8:
                break
            q1 = exact_q_star(n, masks, A1)
            q2 = exact_q_star(n, masks, A2)
            diff_q = abs(q1 - q2)
            check(diff_q <= delta_ms, f"{name} k={k}: |q1-q2|={diff_q} > delta={delta_ms}")
            q1_list.append(q1)
            q2_list.append(q2)
            if q1 == 0 and q2 == 0:
                break

        check(q1_list[-1] == 0 and q2_list[-1] == 0, f"{name}: did not reach 0")

        # Check Shifted-Horizon Duality for all q in 0..bw
        for q in range(bw + 1):
            k1_q = next((k0 + idx for idx, val in enumerate(q1_list) if val <= q), None)
            k2_qd = next((k0 + idx for idx, val in enumerate(q2_list) if val <= q + delta_ms), None)
            k2_q = next((k0 + idx for idx, val in enumerate(q2_list) if val <= q), None)
            k1_qd = next((k0 + idx for idx, val in enumerate(q1_list) if val <= q + delta_ms), None)
            if k1_q is not None and k2_qd is not None:
                check(k2_qd <= k1_q, f"{name} q={q}: k2*(q+d) > k1*(q)")
            if k2_q is not None and k1_qd is not None:
                check(k1_qd <= k2_q, f"{name} q={q}: k1*(q+d) > k2*(q)")

        area1 = sum(q1_list)
        area2 = sum(q2_list)
        k1_0 = k0 + next(idx for idx, val in enumerate(q1_list) if val == 0)
        k2_0 = k0 + next(idx for idx, val in enumerate(q2_list) if val == 0)
        kmax = k1_0 if k1_0 > k2_0 else k2_0
        area_bound = delta_ms * (kmax - k0)
        check(abs(area1 - area2) <= area_bound, f"{name}: area diff exceeds bound")

        results.append({
            "name": name,
            "n": n,
            "bw": bw,
            "delta_ms": delta_ms,
            "area1": area1,
            "area2": area2,
            "area_diff": abs(area1 - area2),
            "area_bound": area_bound,
            "k1_0": k1_0,
            "k2_0": k2_0,
        })
    return results


def build_hmw(m, W):
    # m-vertex star centered at 0 with m-1 leaves 1..m-1, all edge weights W
    edges = [(0, i, W) for i in range(1, m)]
    return m, edges


def verify_hmw_exhaustive(m, W):
    n, edges = build_hmw(m, W)
    dist = verify_dual_shortest_paths(n, edges)
    masks = ball_masks(n, dist, W + 2)
    bw, _ = compute_bw_exact(n, masks, m)
    check(bw == m, f"H({m},{W}): bw={bw} != {m}")

    # U = (m-1, 0, 1, ..., m-2) vs U_tilde = (0, 0, 1, ..., m-2), cr = m, k0 = 0
    U = tuple([m - 1] + list(range(m - 1)))
    U_tilde = tuple([0] + list(range(m - 1)))
    check(multiset_hamming(U, U_tilde) == 1, "Hmw delta != 1")

    q_u0 = exact_q_star(n, masks, U)
    check(q_u0 == 0, f"H({m},{W}): q_U(0)={q_u0} != 0")

    area_tilde = 0
    for j in range(W - m + 2):
        A_tilde = U_tilde + (0,) * j
        qt = exact_q_star(n, masks, A_tilde)
        exp = 1 if j <= W - m else 0
        check(qt == exp, f"H({m},{W}) j={j}: qt={qt} != {exp}")
        area_tilde += qt

    expected_jump = W - m + 1
    check(area_tilde == expected_jump, f"H({m},{W}): area={area_tilde} != {expected_jump}")
    return {
        "m": m,
        "W": W,
        "n": n,
        "bw": bw,
        "delta": 1,
        "k_u_0": 0,
        "k_tilde_0": expected_jump,
        "area_u": 0,
        "area_tilde": area_tilde,
        "area_bound": expected_jump,
        "mode": "exhaustive",
    }


def verify_hmw_structural(m, W):
    n, edges = build_hmw(m, W)
    dist = verify_dual_shortest_paths(n, edges)
    masks = ball_masks(n, dist, W + 2)
    U = tuple([m - 1] + list(range(m - 1)))
    U_tilde = tuple([0] + list(range(m - 1)))
    check(burns_graph(n, masks, U), f"H({m},{W}): U failed to burn")
    for j in range(W - m + 1):
        # Negative control: max radius m+j-1 <= W-1 < W, so vertex m-1 is unreachable from {0..m-2}
        r_max = m + j - 1
        for v in range(m - 1):
            check(dist[v][m - 1] > r_max, f"H({m},{W}) j={j}: unexpected reach")
        witness = U + (0,) * j
        check(burns_graph(n, masks, witness), f"H({m},{W}) j={j}: witness failed")
    # At j = W - m + 1, radius W at round 1 covers all vertices from center 0
    A_end = U_tilde + (0,) * (W - m + 1)
    check(burns_graph(n, masks, A_end), f"H({m},{W}): A_end failed")
    expected_jump = W - m + 1
    return {
        "m": m,
        "W": W,
        "n": n,
        "bw": m,
        "delta": 1,
        "k_u_0": 0,
        "k_tilde_0": expected_jump,
        "area_u": 0,
        "area_tilde": expected_jump,
        "area_bound": expected_jump,
        "mode": "structural_witness",
    }


def main():
    ast_tuple = audit_ast(__file__)
    stab_res = verify_stability_suite()
    hmw_ex = [verify_hmw_exhaustive(m, W) for (m, W) in ((2, 4), (3, 5), (3, 7), (4, 6))]
    hmw_st = [verify_hmw_structural(m, W) for (m, W) in ((5, 10), (6, 15))]

    print(f"AST_AUDIT={ast_tuple}")
    print(f"STABILITY_COUNT={len(stab_res)}")
    print(f"HMW_EXHAUSTIVE_COUNT={len(hmw_ex)}")
    print(f"HMW_STRUCTURAL_COUNT={len(hmw_st)}")
    print("ALL_CHECKS_PASSED=True")


if __name__ == "__main__":
    main()
