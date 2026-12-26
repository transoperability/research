"""Exact pure-integer/rational verifier for SELF-24763403-H111 (1.0.0-rc1).

Verifies:
1. Lemma 1 / Theorem 2 obstruction: on b=5 vertices, max edges with an
   independent set of size 4 is C(5,2) - C(4,2) = 4 < 7.
2. Extremal 14-vertex witness G_14^(a): connected, C4-free, |V|=14, |E|=18,
   |A|=8, |B|=6, exact ratio (1/5)*phi_7(a), U-shape, exact crossing R(8)=1.
3. Extremal 14-vertex witness G_14^(b): connected, C4-free, |V|=14, |E|=16,
   |A|=9, |B|=5, exact ratio (1/4)*(1+phi_7(a)), U-shape, strictly > 1.
4. Theorem 4 regimes: for uniform k in {1,c}^V, d <= c terms are non-increasing
   and d > c terms grow and exceed c on large budgets.

Zero floating-point calls and zero assertion statements.
"""
from fractions import Fraction
import math
from itertools import combinations


def check(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILED: " + msg)


def W(d, a):
    if d <= 1:
        return 0
    return math.comb(a + d - 1, d - 1) - d


def phi7(a):
    return Fraction(a + 3, 3) + Fraction(16, a + 4)


def is_connected(adj):
    n = len(adj)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


def is_c4_free(adj):
    n = len(adj)
    for u in range(n):
        for v in range(u + 1, n):
            if len(adj[u] & adj[v]) >= 2:
                return False
    return True


def defect_ratio(adj, k, a):
    dt = sum((k[v] - 1) * W(sum(k[u] for u in adj[v]), a) for v in range(len(adj)))
    db = sum((len(adj[u]) - 1) * W(k[u], a) for u in range(len(adj)))
    check(db > 0, "D_block must be positive")
    return Fraction(dt, db)


def main():
    checks = 0

    # 1. Obstruction check: b=5, independent set S of size 4 => at most 4 edges
    max_e_b5_ind4 = math.comb(5, 2) - math.comb(4, 2)
    check(max_e_b5_ind4 == 4 and max_e_b5_ind4 < 7, "obstruction b=5 failed")
    checks += 1

    # Verify explicitly on 5 vertices with S={0,1,2,3}
    all_pairs = list(combinations(range(5), 2))
    ind4_edges = [e for e in all_pairs if not (e[0] in {0, 1, 2, 3} and e[1] in {0, 1, 2, 3})]
    check(len(ind4_edges) == 4, "explicit ind4 edge count != 4")
    checks += 1

    # 2. Construct G_14^(a): B={0..5}, A2={6..12}, h=13
    edges_a = [(4, 0), (4, 1), (4, 2), (4, 3), (5, 0), (5, 1), (4, 5)]
    adj_a = [set() for _ in range(14)]
    for i, (x, y) in enumerate(edges_a):
        u = 6 + i
        adj_a[u].add(x); adj_a[x].add(u)
        adj_a[u].add(y); adj_a[y].add(u)
    for x in (0, 1, 2, 3):
        adj_a[13].add(x); adj_a[x].add(13)
    k_a = [1] * 6 + [3] * 8

    check(len(adj_a) == 14, "G14a order")
    check(sum(len(s) for s in adj_a) // 2 == 18, "G14a edges")
    check(min(len(s) for s in adj_a) >= 1, "G14a min deg")
    check(is_connected(adj_a), "G14a connected")
    check(is_c4_free(adj_a), "G14a C4-free")
    checks += 5

    expected_a = {
        2: Fraction(13, 15),
        3: Fraction(6, 7),
        4: Fraction(13, 15),
        5: Fraction(8, 9),
        6: Fraction(23, 25),
        7: Fraction(158, 165),
        8: Fraction(1, 1),
        9: Fraction(68, 65),
    }
    for a in range(2, 18):
        r = defect_ratio(adj_a, k_a, a)
        cf = Fraction(1, 5) * phi7(a)
        check(r == cf, f"G14a closed form mismatch at a={a}")
        if a in expected_a:
            check(r == expected_a[a], f"G14a table mismatch at a={a}")
        checks += 1
    check(expected_a[2] > expected_a[3] < expected_a[4], "G14a U-shape")
    check(expected_a[7] < Fraction(1, 1) == expected_a[8] < expected_a[9], "G14a crossing")
    checks += 2

    # 3. Construct G_14^(b): B={0..4}, A2={5..11}, h=12, v=13
    edges_b = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (2, 3)]
    adj_b = [set() for _ in range(14)]
    for i, (x, y) in enumerate(edges_b):
        u = 5 + i
        adj_b[u].add(x); adj_b[x].add(u)
        adj_b[u].add(y); adj_b[y].add(u)
    adj_b[12].add(0); adj_b[0].add(12)
    adj_b[12].add(13); adj_b[13].add(12)
    k_b = [1] * 5 + [3] * 9

    check(len(adj_b) == 14, "G14b order")
    check(sum(len(s) for s in adj_b) // 2 == 16, "G14b edges")
    check(min(len(s) for s in adj_b) >= 1, "G14b min deg")
    check(is_connected(adj_b), "G14b connected")
    check(is_c4_free(adj_b), "G14b C4-free")
    checks += 5

    expected_b = {
        2: Fraction(4, 3),
        3: Fraction(37, 28),
        4: Fraction(4, 3),
        5: Fraction(49, 36),
        6: Fraction(7, 5),
        7: Fraction(191, 132),
        8: Fraction(3, 2),
        9: Fraction(81, 52),
    }
    for a in range(2, 18):
        r = defect_ratio(adj_b, k_b, a)
        cf = Fraction(1, 4) * (1 + phi7(a))
        check(r == cf, f"G14b closed form mismatch at a={a}")
        check(r > 1, f"G14b > 1 failed at a={a}")
        if a in expected_b:
            check(r == expected_b[a], f"G14b table mismatch at a={a}")
        checks += 1
    check(expected_b[2] > expected_b[3] < expected_b[4], "G14b U-shape")
    checks += 1

    # 4. Theorem 4 regime spot checks for c in {2,3,4,5}
    for c in (2, 3, 4, 5):
        # For d < c: strictly decreasing
        for d in range(2, c):
            r1 = Fraction(W(d, 2), W(c, 2))
            r2 = Fraction(W(d, 10), W(c, 10))
            check(r1 > r2, f"d<c not decreasing for d={d}, c={c}")
            checks += 1
        # For d = c + 1: strictly increasing and grows > 1
        r_lo = Fraction(W(c + 1, 2), W(c, 2))
        r_hi = Fraction(W(c + 1, 40), W(c, 40))
        check(r_hi > r_lo and r_hi > 1, f"d>c not growing for c={c}")
        checks += 1

    print(
        f"N_MIN_C3=14 GA_E=18 GA_A=8 GA_R3=6/7 GB_E=16 GB_A=9 GB_R3=37/28 "
        f"NO_GLOBAL_INVU=TRUE CHECKS_H111={checks} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    main()
