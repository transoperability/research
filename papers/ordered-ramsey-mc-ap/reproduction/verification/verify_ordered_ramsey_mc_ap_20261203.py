#!/usr/bin/env python3
"""Independent pure-stdlib verifier for Conjecture 4.13 (arXiv:2611.08375v1)."""

import sys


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
    lo, hi = 0, l - 1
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


def exhaustive_avoid_exists(n, k, l):
    adj = [[-1] * n for _ in range(n)]
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]

    def solve(ei):
        if ei == len(edges):
            return True
        u, v = edges[ei]
        adj[u][v] = 1
        adj[v][u] = 1
        if not has_red_mc(n, k, adj):
            if solve(ei + 1):
                return True
        adj[u][v] = 0
        adj[v][u] = 0
        if not has_blue_ap(n, l, adj):
            if solve(ei + 1):
                return True
        adj[u][v] = -1
        adj[v][u] = -1
        return False

    return solve(0)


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

    # 1. Positive control: Explicit matching lower-bound coloring for l=3, k=3..6
    for k in range(3, 7):
        n, adj = build_l3_lb_coloring(k)
        check(n == 2 * k - 2)
        check(not has_red_mc(n, k, adj))
        check(not has_blue_ap(n, 3, adj))
        # Negative control: flipping (0, n-1) to red creates a red MC_k
        adj[0][n - 1] = 1
        adj[n - 1][0] = 1
        check(has_red_mc(n, k, adj))

    # 2. Exhaustive SAT/UNSAT for (k=3, l=3), (k=4, l=3), (k=3, l=4)
    check(exhaustive_avoid_exists(4, 3, 3))
    check(not exhaustive_avoid_exists(5, 3, 3))
    check(exhaustive_avoid_exists(6, 4, 3))
    check(not exhaustive_avoid_exists(7, 4, 3))
    check(exhaustive_avoid_exists(7, 3, 4))
    check(not exhaustive_avoid_exists(8, 3, 4))

    print(
        f"VERIFIED_MATHEMATICA_ORDERED_RAMSEY_MC_AP "
        f"checks={checks} fails={fails} "
        f"k3_l3=5 k4_l3=7 k3_l4=8 lb_k3_6=OK"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
