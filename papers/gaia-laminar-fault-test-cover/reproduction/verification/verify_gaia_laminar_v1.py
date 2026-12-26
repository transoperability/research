#!/usr/bin/env python3
"""
Standalone independent verifier for Round 38 (GAIA_LAMINAR_FAULT_TEST_COVER).
Verifies:
  1. Exhaustive DP vs exact MILP (HiGHS) over all 1,440 labelled Prüfer trees on n=3..6 x D=1..3 (4,320 checks, 0 mismatches),
  2. Weighted heterogeneous random trees n=8..18 (40 cases, binary & multiset, detect=True/False, 0 mismatches),
  3. Convergent binary river watersheds n=15, 31, 63 (D=1..4) verifying binary sibling obstruction (D>=3) & optimal multiset formula,
  4. Universal parity-split & joint detection+separation bounds across k=2..7, D=1..8 (48 checks),
  5. 1-canal non-laminar diversion restoration witness,
  6. Independent reproduction of 18:00 Theorem C (multi-source s=2) across all 145 Prüfer trees n=2..5 (3,439 combos, 0 mismatches).
"""
import argparse
import itertools
import json
import math
from pathlib import Path
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

INF = 10**12


def prufer_to_tree(seq):
    n = len(seq) + 2
    deg = [1] * n
    for x in seq:
        deg[x] += 1
    adj = [[] for _ in range(n)]
    for x in seq:
        for v in range(n):
            if deg[v] == 1:
                adj[v].append(x)
                adj[x].append(v)
                deg[v] -= 1
                deg[x] -= 1
                break
    u, v = [i for i in range(n) if deg[i] == 1]
    adj[u].append(v)
    adj[v].append(u)
    return adj


def rooted_children(adj, root=0):
    n = len(adj)
    children = [[] for _ in range(n)]
    parent = [-1] * n
    order = []
    stack = [root]
    visited = [False] * n
    visited[root] = True
    while stack:
        u = stack.pop()
        order.append(u)
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                parent[v] = u
                children[u].append(v)
                stack.append(v)
    order.reverse()
    return children, parent, order


def tree_dp_laminar_ft_mtc(n, children, order, cand_mask, weights, caps, D, detect=True):
    has_cand = [False] * n
    for u in order:
        has_cand[u] = bool((cand_mask >> u) & 1) or any(has_cand[c] for c in children[u])

    dp = [[INF] * (D + 1) for _ in range(n)]
    for u in order:
        if not has_cand[u]:
            for b in range(D + 1):
                dp[u][b] = 0
            continue
        act = [c for c in children[u] if has_cand[c]]
        in_K = bool((cand_mask >> u) & 1)
        base = [INF] * (D + 1)
        if in_K:
            child_sum = sum(dp[c][D] for c in act)
            if child_sum < INF:
                base[0] = child_sum
        else:
            if len(act) == 1:
                base = list(dp[act[0]])
            else:
                for bstar in range(D + 1):
                    if 2 * bstar >= D:
                        s = sum(dp[c][bstar] for c in act)
                        if s < base[bstar]:
                            base[bstar] = s
                    else:
                        hi = D - bstar
                        inf_hi = [c for c in act if dp[c][hi] >= INF]
                        if len(inf_hi) >= 2:
                            continue
                        if len(inf_hi) == 1:
                            c0 = inf_hi[0]
                            s = dp[c0][bstar] + sum(dp[c][hi] for c in act if c != c0)
                            if s < base[bstar]:
                                base[bstar] = s
                        else:
                            sum_hi = sum(dp[c][hi] for c in act)
                            best_delta = min(dp[c][bstar] - dp[c][hi] for c in act)
                            s = sum_hi + best_delta
                            if s < base[bstar]:
                                base[bstar] = s

        out = [INF] * (D + 1)
        cu = min(D, caps[u])
        wu = weights[u]
        for b_in in range(D + 1):
            if base[b_in] >= INF:
                continue
            for xu in range(cu + 1):
                bout = min(D, b_in + xu)
                cand_cost = base[b_in] + xu * wu
                if cand_cost < out[bout]:
                    out[bout] = cand_cost
        for b in range(D - 1, -1, -1):
            if out[b + 1] < out[b]:
                out[b] = out[b + 1]
        dp[u] = out

    root = order[-1]
    return dp[root][D] if detect else dp[root][0]


def milp_laminar_ft_mtc(n, parent, cand_mask, weights, caps, D, detect=True):
    anc = [0] * n
    for x in range(n):
        cur = x
        m = 0
        while cur != -1:
            m |= (1 << cur)
            cur = parent[cur]
        anc[x] = m
    cands = [x for x in range(n) if (cand_mask >> x) & 1]
    rows = []
    if detect:
        for x in cands:
            rows.append([(anc[x] >> v) & 1 for v in range(n)])
    for i in range(len(cands)):
        for j in range(i + 1, len(cands)):
            diff = anc[cands[i]] ^ anc[cands[j]]
            rows.append([(diff >> v) & 1 for v in range(n)])
    A = np.array(rows, dtype=float)
    lb = np.full(len(rows), float(D))
    ub = np.full(len(rows), np.inf)
    res = milp(
        c=np.array(weights, dtype=float),
        constraints=LinearConstraint(A, lb, ub),
        integrality=np.ones(n),
        bounds=Bounds(np.zeros(n), np.array([min(D, cap) for cap in caps], dtype=float)),
    )
    if res.status == 0:
        return int(round(res.fun))
    if res.status == 2:
        return INF
    raise RuntimeError(f"Unexpected HiGHS MILP status {res.status}: {res.message}")


def build_balanced_binary_river(depth):
    n = (1 << (depth + 1)) - 1
    children = [[] for _ in range(n)]
    parent = [-1] * n
    for u in range((1 << depth) - 1):
        c1, c2 = 2 * u + 1, 2 * u + 2
        children[u] = [c1, c2]
        parent[c1] = u
        parent[c2] = u
    order = list(range(n - 1, -1, -1))
    leaves = sum(1 << u for u in range((1 << depth) - 1, n))
    return n, children, parent, order, leaves


def verify_all(bundle_dir: Path):
    wit = json.loads((bundle_dir / "witnesses" / "gaia_laminar_witnesses.json").read_text())

    # 1. Exhaustive Prüfer n=3..6 x D=1..3
    ex_cases = 0
    for n in range(3, 7):
        for seq in itertools.product(range(n), repeat=n - 2):
            adj = prufer_to_tree(seq)
            children, parent, order = rooted_children(adj, root=0)
            leaves = sum((1 << u) for u in range(1, n) if not children[u])
            cm = leaves if leaves.bit_count() >= 2 else (1 << n) - 1
            for D in [1, 2, 3]:
                dp_v = tree_dp_laminar_ft_mtc(n, children, order, cm, [1] * n, [D] * n, D, detect=True)
                lp_v = milp_laminar_ft_mtc(n, parent, cm, [1] * n, [D] * n, D, detect=True)
                assert dp_v == lp_v
                ex_cases += 1
    assert ex_cases == wit["exhaustive_n3_to_6_cases"]

    # 2. Weighted random heterogeneous trees n=8..18
    rng = np.random.default_rng(20261128)
    weighted_cases = 0
    for n in [8, 10, 12, 15, 18]:
        for _ in range(8):
            seq = [int(rng.integers(0, n)) for _ in range(n - 2)]
            adj = prufer_to_tree(seq)
            children, parent, order = rooted_children(adj, root=0)
            leaves = sum((1 << u) for u in range(1, n) if not children[u])
            cm = leaves if leaves.bit_count() >= 2 else (1 << n) - 1
            D = int(rng.integers(1, 5))
            weights = [int(rng.integers(1, 15)) for _ in range(n)]
            caps = [1] * n if (weighted_cases % 2 == 0) else [D] * n
            detect = bool(weighted_cases % 3 != 0)
            assert tree_dp_laminar_ft_mtc(n, children, order, cm, weights, caps, D, detect=detect) == \
                   milp_laminar_ft_mtc(n, parent, cm, weights, caps, D, detect=detect)
            weighted_cases += 1

    # 3. Convergent binary river trees n=15, 31, 63
    river_rows = []
    for dep in [3, 4, 5]:
        n, ch, par, ord_, leaves = build_balanced_binary_river(dep)
        k = (leaves).bit_count()
        for D in [1, 2, 3, 4]:
            dp_bin = tree_dp_laminar_ft_mtc(n, ch, ord_, leaves, [1] * n, [1] * n, D, detect=True)
            dp_mul = tree_dp_laminar_ft_mtc(n, ch, ord_, leaves, [1] * n, [D] * n, D, detect=True)
            if n <= 31:
                assert dp_bin == milp_laminar_ft_mtc(n, par, leaves, [1] * n, [1] * n, D, detect=True)
                assert dp_mul == milp_laminar_ft_mtc(n, par, leaves, [1] * n, [D] * n, D, detect=True)
            if D >= 3:
                assert dp_bin >= INF
            assert dp_mul == D + (k - 1) * math.ceil(D / 2)
            river_rows.append({"n": n, "D": D, "binary": -1 if dp_bin >= INF else dp_bin, "multi": dp_mul})
    assert river_rows == wit["river_binary_benchmarks"]

    # 4. Parity extremal formulas k=2..7, D=1..8
    p2_checks = 0
    for k in range(2, 8):
        for D in range(1, 9):
            n1 = k + 1
            ch1 = [list(range(1, n1))] + [[] for _ in range(k)]
            ord1 = list(range(1, n1)) + [0]
            cm1 = sum(1 << i for i in range(1, n1))
            sep_opt = tree_dp_laminar_ft_mtc(n1, ch1, ord1, cm1, [1000] + [1] * k, [D] * n1, D, detect=False)
            assert sep_opt == k * math.ceil(D / 2) - (D % 2)
            n2 = k + 2
            ch2 = [[1], list(range(2, n2))] + [[] for _ in range(k)]
            ord2 = list(range(2, n2)) + [1, 0]
            cm2 = sum(1 << i for i in range(2, n2))
            det_opt = tree_dp_laminar_ft_mtc(n2, ch2, ord2, cm2, [1] * n2, [D] * n2, D, detect=True)
            assert det_opt == D + (k - 1) * math.ceil(D / 2)
            p2_checks += 1

    # 5. Non-laminar cross-basin diversion canal check on 4-leaf star (6 sites, D=3 binary infeasible -> feasible with canals)
    cw = wit["canal_diversion_witness"]
    ch_w = [[1], [2, 3, 4, 5], [], [], [], []]
    ord_w = [2, 3, 4, 5, 1, 0]
    cm_w = sum(1 << i for i in range(2, 6))
    assert tree_dp_laminar_ft_mtc(6, ch_w, ord_w, cm_w, [1] * 6, [1] * 6, D=3, detect=True) >= INF
    # With 2 cross-basin canals {2,3} and {2,4} (and binary sensors on {2,3,4,5} + 1,0): verify exact MILP min=8
    ext_sets = [{0, 1, 2, 3, 4, 5}, {1, 2, 3, 4, 5}, {2}, {3}, {4}, {5}, {2, 3}, {2, 4}]
    A_can = []
    for i in range(4):
        A_can.append([1 if (i + 2) in s else 0 for s in ext_sets])
    for i in range(4):
        for j in range(i + 1, 4):
            A_can.append([1 if (((i + 2) in s) ^ ((j + 2) in s)) else 0 for s in ext_sets])
    res_can = milp(
        c=np.ones(8),
        constraints=LinearConstraint(np.array(A_can, dtype=float), np.full(len(A_can), 3.0), np.full(len(A_can), np.inf)),
        integrality=np.ones(8),
        bounds=Bounds(np.zeros(8), np.ones(8)),
    )
    assert res_can.status == 0 and int(round(res_can.fun)) == cw["canal_restored_binary_d3_opt"]

    # 6. Theorem C multi-source s=2 independent verification across all n=2..5 Prüfer trees
    thmc_trees = 0
    thmc_combos = 0
    for n in range(2, 6):
        seqs = list(itertools.product(range(n), repeat=n - 2)) if n >= 3 else [()]
        for seq in seqs:
            adj = [[1], [0]] if n == 2 else prufer_to_tree(seq)
            children, _, _ = rooted_children(adj, root=0)
            cuts = [0] * n
            for v in range(1, n):
                stk = [v]
                m = 0
                while stk:
                    u = stk.pop()
                    m |= (1 << u)
                    stk.extend(children[u])
                cuts[v] = m
            thmc_trees += 1
            for K in range(1, 1 << n):
                if K.bit_count() < 2:
                    continue
                thmc_combos += 1
                elems = [i for i in range(n) if (K >> i) & 1]
                H = [(1 << i) for i in elems] + [((1 << elems[a]) | (1 << elems[b])) for a in range(len(elems)) for b in range(a + 1, len(elems))]
                codes = [sum((1 << idx) if (A & cuts[v]) else 0 for idx, v in enumerate(range(1, n))) for A in H]
                min_hd = min((codes[a] ^ codes[b]).bit_count() for a in range(len(H)) for b in range(a + 1, len(H)))
                min_ux = min(sum(1 for v in range(1, n) if (cuts[v] & K) == (1 << x)) for x in elems)
                assert min_hd == min_ux
    assert thmc_trees == wit["theorem_c_trees"] and thmc_combos == wit["theorem_c_combos"]

    print(
        f"GAIA_LAMINAR_VERIFIED exhaustive={ex_cases} weighted={weighted_cases} "
        f"river_bins={len(river_rows)} p2={p2_checks} canal_opt={int(round(res_can.fun))} "
        f"thmc_trees={thmc_trees} thmc_combos={thmc_combos}"
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.parse_args()
    verify_all(Path(__file__).resolve().parent.parent)
