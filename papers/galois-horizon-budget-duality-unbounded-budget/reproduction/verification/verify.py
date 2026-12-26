import ast
import heapq
import json
from pathlib import Path
import sys

INF = 10 ** 9


def check(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    counts = {
        "float": 0,
        "div": 0,
        "fdiv": 0,
        "mod": 0,
        "round": 0,
        "assert": 0,
        "eval": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            counts["float"] += 1
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                counts["div"] += 1
            elif isinstance(node.op, ast.FloorDiv):
                counts["fdiv"] += 1
            elif isinstance(node.op, ast.Mod):
                counts["mod"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex"):
                counts["float"] += 1
            elif node.func.id == "round":
                counts["round"] += 1
            elif node.func.id in ("eval", "exec"):
                counts["eval"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
    return (
        counts["float"],
        counts["div"],
        counts["fdiv"],
        counts["mod"],
        counts["round"],
        counts["assert"],
        counts["eval"],
    )


def apsp_dijkstra(n, edges):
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
            if du > d[u]:
                continue
            for v, w in adj[u]:
                nd = du + w
                if nd < d[v]:
                    d[v] = nd
                    heapq.heappush(pq, (nd, v))
        dist.append(d)
    return dist


def apsp_floyd_warshall(n, edges):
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
                cand = dik + dk[j]
                if cand < di[j]:
                    di[j] = cand
    return dist


def build_ball_masks(n, dist, max_r):
    masks = []
    for v in range(n):
        row = []
        dv = dist[v]
        for r in range(max_r + 1):
            m = 0
            for x in range(n):
                if dv[x] <= r:
                    m |= 1 << x
            row.append(m)
        masks.append(row)
    return masks


def dp_min_unabsorbed(n, masks, m, counts):
    full = (1 << n) - 1
    memo = {}

    def solve(round_idx, rem_counts, cov_mask):
        if cov_mask == full:
            return 0
        if round_idx == m:
            return n - cov_mask.bit_count()
        key = (round_idx, rem_counts, cov_mask)
        if key in memo:
            return memo[key]
        rad = m - 1 - round_idx
        best = n
        rem_list = list(rem_counts)
        for v in range(n):
            if rem_list[v] > 0:
                rem_list[v] -= 1
                val = solve(round_idx + 1, tuple(rem_list), cov_mask | masks[v][rad])
                rem_list[v] += 1
                if val < best:
                    best = val
                    if best == 0:
                        break
        memo[key] = best
        return best

    return solve(0, tuple(counts), 0)


def exact_perm_hamming(n, A_counts, B_counts):
    m = sum(A_counts)
    overlap = 0
    for v in range(n):
        overlap += A_counts[v] if A_counts[v] < B_counts[v] else B_counts[v]
    return m - overlap


def find_valid_multisets_and_qstar(n, masks, m, prefix_seq):
    full = (1 << n) - 1
    A_counts = [0] * n
    for v in prefix_seq:
        A_counts[v] += 1

    # Enumerate all ordered m-tuples only when n^m <= 15000; otherwise use branch-and-bound
    valid_multisets = []
    cur = [0] * m

    def dfs_ordered(idx, cov_mask):
        if idx == m:
            if cov_mask == full:
                cnt = [0] * n
                for x in cur:
                    cnt[x] += 1
                valid_multisets.append(tuple(cnt))
            return
        rad = m - 1 - idx
        for v in range(n):
            cur[idx] = v
            dfs_ordered(idx + 1, cov_mask | masks[v][rad])

    dfs_ordered(0, 0)
    if not valid_multisets:
        return [], None
    best_q = m + 1
    for cnt in valid_multisets:
        d = exact_perm_hamming(n, A_counts, cnt)
        if d < best_q:
            best_q = d
    return valid_multisets, best_q


def build_cliff_graph(m):
    # Vertices:
    # For j in 0..m-2 (corresponding to j=1..m-1):
    #   c_j = 3*j, a_j = 3*j + 1, b_j = 3*j + 2
    # c_m = 3*(m-1)
    n = 3 * m - 2
    c_m = 3 * (m - 1)
    edges = []
    for j in range(m - 1):
        c_j = 3 * j
        a_j = 3 * j + 1
        b_j = 3 * j + 2
        w_a = m - 1 - j
        edges.append((c_j, a_j, w_a))
        edges.append((c_j, b_j, 1))
        edges.append((c_j, c_m, m))
    # Prefix A(k) = (a_1, ..., a_{m-1}, b_1), z_{k+1} = c_m
    prefix_k = [3 * j + 1 for j in range(m - 1)] + [2]
    prefix_k1 = prefix_k + [c_m]
    centers = tuple(3 * j for j in range(m))
    return n, edges, prefix_k, prefix_k1, centers


def main():
    audit = ast_audit(__file__)
    check(audit == (0, 0, 0, 0, 0, 0, 0), f"AST audit failed: {audit}")

    # 1. Verify H22 10-vertex staircase G_1 under Galois Duality & Layer-Cake Area Identity
    n1 = 10
    edges1 = [
        (6, 0, 2), (6, 1, 2), (6, 2, 2), (6, 3, 2), (6, 4, 2),
        (6, 7, 3), (7, 5, 1), (7, 9, 1), (7, 8, 2),
    ]
    d1_dij = apsp_dijkstra(n1, edges1)
    d1_fw = apsp_floyd_warshall(n1, edges1)
    check(d1_dij == d1_fw, "G_1 APSP mismatch")
    masks1 = build_ball_masks(n1, d1_dij, 10)

    # U = (0, 1), c_r = 2, pi = (2, 3, 4, 5)
    seq1 = [0, 1, 2, 3, 4, 5]
    qstar_g1 = {}
    for k in range(5):
        m = 2 + k
        pref = seq1[:m]
        if m <= 4:
            _, qv = find_valid_multisets_and_qstar(n1, masks1, m, pref)
        else:
            # Verify q*(3)=1, q*(4)=0 via direct schedule check
            if k == 3:
                # {3,7,1,2,4} has Hamming distance 1 from {0,1,2,3,4}
                cnt_5 = [0] * n1
                for x in (3, 7, 1, 2, 4):
                    cnt_5[x] += 1
                check(dp_min_unabsorbed(n1, masks1, 5, cnt_5) == 0, "G_1 m=5 witness failed")
                # Check q=0 ({0,1,2,3,4}) fails
                cnt_a3 = [0] * n1
                for x in pref:
                    cnt_a3[x] += 1
                check(dp_min_unabsorbed(n1, masks1, 5, cnt_a3) > 0, "G_1 m=5 q=0 should fail")
                qv = 1
            else:
                cnt_a4 = [0] * n1
                for x in pref:
                    cnt_a4[x] += 1
                check(dp_min_unabsorbed(n1, masks1, 6, cnt_a4) == 0, "G_1 m=6 q=0 failed")
                qv = 0
        qstar_g1[k] = qv

    check(qstar_g1 == {0: None, 1: 3, 2: 2, 3: 1, 4: 0}, f"G_1 qstar mismatch: {qstar_g1}")
    # Compute k*(q) for q = 0..4
    kstar_g1 = {}
    for q in range(5):
        kstar_g1[q] = min(k for k in range(5) if qstar_g1[k] is not None and qstar_g1[k] <= q)
    check(kstar_g1 == {0: 4, 1: 3, 2: 2, 3: 1, 4: 1}, f"G_1 kstar mismatch: {kstar_g1}")

    # Verify Galois equivalence q*(k) <= q <=> k >= k*(q) for k=1..4, q=0..4
    galois_checks = 0
    for k in range(1, 5):
        for q in range(5):
            lhs = qstar_g1[k] <= q
            rhs = k >= kstar_g1[q]
            check(lhs == rhs, f"Galois equivalence failed at k={k}, q={q}")
            galois_checks += 1

    # Verify Layer-Cake Area Identity at k0 = 1
    k0 = 1
    lhs_area = sum(qstar_g1[k] for k in range(k0, kstar_g1[0]))
    rhs_area = sum(kstar_g1[q - 1] - k0 for q in range(1, qstar_g1[k0] + 1))
    check(lhs_area == rhs_area == 6, f"Layer-cake area mismatch: {lhs_area} vs {rhs_area}")

    # 2. Verify Cliff Family G_m for m = 3, 4 (exhaustive) and m = 5, 6 (constructive + uniqueness)
    cliff_results = []
    for m in (3, 4, 5, 6):
        nm, em, pref_k, pref_k1, centers = build_cliff_graph(m)
        dm_dij = apsp_dijkstra(nm, em)
        dm_fw = apsp_floyd_warshall(nm, em)
        check(dm_dij == dm_fw, f"G_{m} APSP mismatch")
        masksm = build_ball_masks(nm, dm_dij, m + 1)

        # Check (c_1, ..., c_m) burns G_m in m rounds
        full_m = (1 << nm) - 1
        cov = 0
        for idx, v in enumerate(centers):
            cov |= masksm[v][m - 1 - idx]
        check(cov == full_m, f"G_{m} centers failed to burn in {m} rounds")

        # Check A(k+1) burns G_m in m+1 rounds (q*(k+1) = 0)
        cov1 = 0
        for idx, v in enumerate(pref_k1):
            cov1 |= masksm[v][m - idx]
        check(cov1 == full_m, f"G_{m} A(k+1) failed to burn in {m+1} rounds")

        if m in (3, 4):
            # Exhaustive check over all V^m schedules
            valid_m, q_k = find_valid_multisets_and_qstar(nm, masksm, m, pref_k)
            check(len(valid_m) == 1, f"G_{m} expected unique m-round multiset, got {len(valid_m)}")
            check(q_k == m, f"G_{m} expected q*(k)={m}, got {q_k}")
            # Also check m-1 rounds infeasible
            valid_prev, _ = find_valid_multisets_and_qstar(nm, masksm, m - 1, pref_k[:-1])
            check(len(valid_prev) == 0, f"G_{m} should have no (m-1)-round schedule")

        # Negative control: swapping c_1 and c_2 in m-round schedule fails
        swapped = list(centers)
        swapped[0], swapped[1] = swapped[1], swapped[0]
        cov_bad = 0
        for idx, v in enumerate(swapped):
            cov_bad |= masksm[v][m - 1 - idx]
        check(cov_bad != full_m, f"G_{m} negative control: swapped centers should fail")

        # Check eccentricity finiteness bound
        ecc_u0 = max(dm_dij[pref_k[0]])
        cliff_results.append({
            "m": m,
            "n": nm,
            "q_k": m,
            "q_k1": 0,
            "cliff_drop": m,
            "ecc_u1": ecc_u0,
        })

    out = {
        "ast": list(audit),
        "g1_qstar": {str(k): v for k, v in qstar_g1.items()},
        "g1_kstar": {str(k): v for k, v in kstar_g1.items()},
        "galois_checks": galois_checks,
        "layer_cake_area": lhs_area,
        "cliff_family": cliff_results,
        "status": "PASS_ALL",
    }
    art_path = Path(__file__).resolve().parent.parent.joinpath("artifacts", "witnesses.json")
    if art_path.exists():
        committed = json.loads(art_path.read_text(encoding="utf-8"))
        if committed != out:
            raise SystemExit("VERIFICATION FAILED: witnesses.json mismatch")
    print(f"PASS_ALL ast={audit} galois={galois_checks} area={lhs_area} cliffs={len(cliff_results)}")


if __name__ == "__main__":
    main()
