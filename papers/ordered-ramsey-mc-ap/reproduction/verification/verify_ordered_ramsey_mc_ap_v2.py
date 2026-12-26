#!/usr/bin/env python3
"""Independent pure-integer verifier for ordered Ramsey numbers
R_ord(MC_k, AP_l) at (3,3), (4,3), (3,4) and matching lower bounds l=3, k=3..6."""

import json
import sys
from pathlib import Path


def has_red_mc(n, k, adj):
    chosen = [0] * k

    def rec(idx, start):
        if idx == k:
            return adj[chosen[0]][chosen[k - 1]] == 1
        for v in range(start, n - (k - idx) + 1):
            if idx > 0 and adj[chosen[idx - 1]][v] != 1:
                continue
            chosen[idx] = v
            if rec(idx + 1, v + 1):
                return True
        return False

    return rec(0, 0)


def ap_order(l):
    lo = 0
    hi = l - 1
    out = []
    while lo <= hi:
        out.append(lo)
        lo += 1
        if lo <= hi:
            out.append(hi)
            hi -= 1
    return out


def has_blue_ap(n, l, adj):
    order = ap_order(l)
    chosen = [0] * l

    def rec(idx, start):
        if idx == l:
            for i in range(l - 1):
                if adj[chosen[order[i]]][chosen[order[i + 1]]] != 0:
                    return False
            return True
        for v in range(start, n - (l - idx) + 1):
            chosen[idx] = v
            if rec(idx + 1, v + 1):
                return True
        return False

    return rec(0, 0)


def build_l3_lb_coloring(k):
    n = 2 * k - 2
    adj = [[1] * n for _ in range(n)]
    for i in range(n):
        adj[i][i] = -1
    blue_edges = [(0, n - 1)]
    for i in range(1, k - 1):
        blue_edges.append((2 * i - 1, 2 * i))
    for u, v in blue_edges:
        adj[u][v] = 0
        adj[v][u] = 0
    return n, adj


def build_adj_from_blue_edges(n, blue_edges):
    adj = [[1] * n for _ in range(n)]
    for i in range(n):
        adj[i][i] = -1
    for u, v in blue_edges:
        adj[u][v] = 0
        adj[v][u] = 0
    return adj


def exhaustive_search(n, k, l, collect_all):
    adj = [[-1] * n for _ in range(n)]
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    stats = {"nodes": 0, "pruned_red": 0, "pruned_blue": 0, "solutions": []}

    def solve(ei):
        stats["nodes"] += 1
        if ei == len(edges):
            blue = [[i, j] for i in range(n) for j in range(i + 1, n) if adj[i][j] == 0]
            stats["solutions"].append(blue)
            return not collect_all
        u, v = edges[ei]
        adj[u][v] = 1
        adj[v][u] = 1
        if has_red_mc(n, k, adj):
            stats["pruned_red"] += 1
        else:
            if solve(ei + 1) and not collect_all:
                return True
        adj[u][v] = 0
        adj[v][u] = 0
        if has_blue_ap(n, l, adj):
            stats["pruned_blue"] += 1
        else:
            if solve(ei + 1) and not collect_all:
                return True
        adj[u][v] = -1
        adj[v][u] = -1
        return False

    solve(0)
    return stats


def main():
    if sys.argv[1:]:
        print("usage: no arguments", file=sys.stderr)
        return 2
    checks = 0
    fails = 0

    def check(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    # 1. positive and negative control for explicit matching M_k (l=3, k=3..6)
    for k in range(3, 7):
        n, adj = build_l3_lb_coloring(k)
        check(n == 2 * k - 2)
        check(not has_red_mc(n, k, adj))
        check(not has_blue_ap(n, 3, adj))
        adj[0][n - 1] = 1
        adj[n - 1][0] = 1
        check(has_red_mc(n, k, adj))

    # 2. Exhaustive lower-bound counts & upper-bound pruning certificates
    s33_lo = exhaustive_search(4, 3, 3, True)
    s33_hi = exhaustive_search(5, 3, 3, False)
    check(len(s33_lo["solutions"]) == 7)
    check(min(len(sol) for sol in s33_lo["solutions"]) == 2)
    check(len(s33_hi["solutions"]) == 0)
    check(s33_hi["nodes"] == 142 and s33_hi["pruned_red"] == 61 and s33_hi["pruned_blue"] == 82)

    s43_lo = exhaustive_search(6, 4, 3, True)
    s43_hi = exhaustive_search(7, 4, 3, False)
    check(len(s43_lo["solutions"]) == 27)
    check(min(len(sol) for sol in s43_lo["solutions"]) == 3)
    check(len(s43_hi["solutions"]) == 0)
    check(s43_hi["nodes"] == 6141 and s43_hi["pruned_red"] == 1934 and s43_hi["pruned_blue"] == 4208)

    s34_lo = exhaustive_search(7, 3, 4, True)
    s34_hi = exhaustive_search(8, 3, 4, False)
    check(len(s34_lo["solutions"]) == 12)
    check(all(len(sol) == 11 for sol in s34_lo["solutions"]))
    check(len(s34_hi["solutions"]) == 0)
    check(s34_hi["nodes"] == 22869 and s34_hi["pruned_red"] == 12151 and s34_hi["pruned_blue"] == 10719)

    # 3. Verify explicit witnesses in witnesses/ordered_witnesses.json
    repo_root = Path(__file__).resolve().parent.parent
    wpath = repo_root.joinpath("witnesses", "ordered_witnesses.json")
    data = json.loads(wpath.read_text(encoding="utf-8"))
    for case_key, (n_lo, k_val, l_val) in [
        ("k3_l3", (4, 3, 3)),
        ("k4_l3", (6, 4, 3)),
        ("k3_l4", (7, 3, 4)),
    ]:
        entry = data["finite_cases"][case_key]
        blue_edges = [tuple(e) for e in entry["representative_blue_edges"]]
        wadj = build_adj_from_blue_edges(n_lo, blue_edges)
        check(not has_red_mc(n_lo, k_val, wadj))
        check(not has_blue_ap(n_lo, l_val, wadj))
        # Negative control: flipping first blue edge to red creates a red MC_k (for M_3, M_4)
        if l_val == 3:
            u, v = blue_edges[0]
            wadj[u][v] = 1
            wadj[v][u] = 1
            check(has_red_mc(n_lo, k_val, wadj))

    print(
        f"VERIFIED_MATHEMATICA_ORDERED_RAMSEY_MC_AP_V2 "
        f"checks={checks} fails={fails} "
        f"k3_l3=5 k4_l3=7 k3_l4=8 "
        f"sols={len(s33_lo['solutions'])},{len(s43_lo['solutions'])},{len(s34_lo['solutions'])} "
        f"ub_nodes={s33_hi['nodes']},{s43_hi['nodes']},{s34_hi['nodes']}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
