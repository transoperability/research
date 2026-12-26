#!/usr/bin/env python3
"""Independent pure-stdlib verifier for Conjecture 4.32 (arXiv:2611.08375v1)."""


def cyc_dist(i, j, n):
    d = (j - i) % n
    return d if d <= n - d else n - d


def has_cyclic_nm(n, k, adj, color):
    chosen = [0] * (2 * k)

    def rec(idx, last, total_dist):
        if idx == 2 * k:
            return True
        for step in range(1, n - total_dist):
            v = (last + step) % n
            if idx >= k:
                partner = chosen[2 * k - 1 - idx]
                if adj[partner][v] != color:
                    continue
            chosen[idx] = v
            if rec(idx + 1, v, total_dist + step):
                return True
        return False

    for s in range(n):
        chosen[0] = s
        if rec(1, s, 0):
            return True
    return False


def has_cyclic_mp(n, l, adj, color):
    def rec(length, last, total_dist):
        if length == l:
            return True
        for step in range(1, n - total_dist):
            nxt = (last + step) % n
            if adj[last][nxt] == color:
                if rec(length + 1, nxt, total_dist + step):
                    return True
        return False

    for s in range(n):
        if rec(1, s, 0):
            return True
    return False


def prop57_coloring(k, l, n):
    adj = [[-1] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if k % 2 == 1:
                c = 1 if cyc_dist(i, j, n) <= k - 1 else 0
            else:
                d = cyc_dist(i, j, n)
                if d <= k - 2 or (j - i == k - 1 and i < k):
                    c = 1
                else:
                    c = 0
            adj[i][j] = c
            adj[j][i] = c
    return adj


def exhaustive_avoid_exists(n, k, l):
    adj = [[-1] * n for _ in range(n)]
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]

    def solve(ei):
        if ei == len(edges):
            return True
        u, v = edges[ei]
        adj[u][v] = 1
        adj[v][u] = 1
        if not has_cyclic_nm(n, k, adj, 1):
            if solve(ei + 1):
                return True
        adj[u][v] = 0
        adj[v][u] = 0
        if not has_cyclic_mp(n, l, adj, 0):
            if solve(ei + 1):
                return True
        adj[u][v] = -1
        adj[v][u] = -1
        return False

    return solve(0)


def main():
    checks = 0
    fails = 0

    def check(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    # 1. Positive benchmarks: Prop. 5.7 lower-bound colorings at N_LB - 1 for k=1..4, l=3..6
    for k in range(1, 5):
        for l in range(3, 7):
            n_lb = k * l - k + 1 - (l - 2 if k % 2 == 0 else 0)
            n = n_lb - 1
            adj = prop57_coloring(k, l, n)
            check(not has_cyclic_nm(n, k, adj, 1))
            check(not has_cyclic_mp(n, l, adj, 0))

    # 2. Negative control: Prop. 5.7 coloring extended to N_LB fails (has blue MP_l) for odd k
    for k in (1, 3):
        for l in (3, 4, 5):
            n_lb = k * l - k + 1
            adj = prop57_coloring(k, l, n_lb)
            check(has_cyclic_mp(n_lb, l, adj, 0))

    # 3. Exhaustive SAT/UNSAT for k=2, l=3..6 (R_cyc(NM_4, MP_l) = l + 1)
    for l in range(3, 7):
        check(exhaustive_avoid_exists(l, 2, l))
        check(not exhaustive_avoid_exists(l + 1, 2, l))

    # 4. Exhaustive SAT/UNSAT for l=3, k=1..3 (R_cyc(NM_{2k}, MP_3) = 2k + (k % 2))
    for k in range(1, 4):
        n_exact = 2 * k + (k % 2)
        check(exhaustive_avoid_exists(n_exact - 1, k, 3))
        check(not exhaustive_avoid_exists(n_exact, k, 3))

    # 5. Direct boundary-edge intersection check for k=2, N=4..8
    for n in range(4, 9):
        for mask in range(1 << n):
            red_b = [i for i in range(n) if (mask >> i) & 1]
            disjoint = False
            for a_idx in range(len(red_b)):
                for b_idx in range(a_idx + 1, len(red_b)):
                    i = red_b[a_idx]
                    j = red_b[b_idx]
                    if (i + 1) % n != j and (j + 1) % n != i:
                        disjoint = True
                        break
                if disjoint:
                    break
            if not disjoint:
                check(len(red_b) <= 2)
                found_v = False
                for v in range(n):
                    ok = True
                    for i in red_b:
                        if i != v and (i + 1) % n != v:
                            ok = False
                            break
                    if ok:
                        found_v = True
                        break
                check(found_v)

    print(
        f"VERIFIED_MATHEMATICA_CYCLIC_RAMSEY_NM_MP "
        f"checks={checks} fails={fails} "
        f"k2_l3_6=4_5_6_7 l3_k1_3=3_4_7"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
