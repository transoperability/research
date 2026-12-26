"""Exact rational verifier for non-monotone budget crossings in C4-free blow-ups.

Uses pure integer and Fraction arithmetic with explicit check() calls (no bare assert,
no floating-point operations).
"""

from fractions import Fraction
from math import comb


CHECKS = 0


def check(cond, msg):
    global CHECKS
    if not cond:
        raise AssertionError(msg)
    CHECKS += 1


def w_func(d, a):
    return comb(a + d - 1, d - 1) - d


def build_tree_t_h_m(t, h, m):
    """Build the connected tree T_{t,h,m} on 2t + m + 1 vertices."""
    n = 2 * t + m + 1
    adj = [[] for _ in range(n)]
    k = [1] * n
    for i in range(1, t + 1):
        k[i] = h
        leaf = t + i
        adj[0].append(i)
        adj[i].append(0)
        adj[i].append(leaf)
        adj[leaf].append(i)
    center_w = 2 * t + 1
    k[center_w] = 2
    adj[0].append(center_w)
    adj[center_w].append(0)
    for j in range(1, m):
        leaf = center_w + j
        adj[center_w].append(leaf)
        adj[leaf].append(center_w)
    return adj, k


def is_tree_and_c4_free(adj):
    n = len(adj)
    edge_sum = sum(len(nb) for nb in adj)
    check(edge_sum == 2 * (n - 1), f"Edge count {edge_sum // 2} != {n - 1}")
    # Check connectivity via BFS
    seen = {0}
    queue = [0]
    while queue:
        u = queue.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    check(len(seen) == n, f"Graph not connected: {len(seen)} != {n}")
    return True


def defect_split_direct(adj, k, a):
    n = len(adj)
    d = [len(nb) for nb in adj]
    dk = [sum(k[u] for u in nb) for nb in adj]
    dt = sum((k[v] - 1) * w_func(dk[v], a) for v in range(n))
    db = sum((d[u] - 1) * w_func(k[u], a) for u in range(n))
    return dt, db


def defect_split_closed(t, h, m, a):
    dt = t * (h - 1) * w_func(2, a) + w_func(m, a)
    db = t * w_func(h, a) + (m - 1) * w_func(2, a)
    return dt, db


def main():
    # 1. Verify T_{2,7,8} structure and exact defect split vs closed form
    adj, k = build_tree_t_h_m(2, 7, 8)
    check(len(adj) == 13, f"Vertex count {len(adj)} != 13")
    is_tree_and_c4_free(adj)

    expected_table = {
        2: (40, 49, Fraction(40, 49)),
        3: (136, 168, Fraction(17, 21)),
        4: (358, 427, Fraction(358, 427)),
        5: (832, 938, Fraction(416, 469)),
        6: (1768, 1869, Fraction(1768, 1869)),
        7: (3496, 3460, Fraction(874, 865)),
        8: (6511, 6041, Fraction(6511, 6041)),
        9: (11528, 10052, Fraction(2882, 2513)),
        10: (19548, 16065, Fraction(724, 595)),
    }

    for a in range(2, 31):
        dt_dir, db_dir = defect_split_direct(adj, k, a)
        dt_cls, db_cls = defect_split_closed(2, 7, 8, a)
        check(dt_dir == dt_cls and db_dir == db_cls, f"Closed-form mismatch at a={a}")
        if a in expected_table:
            edt, edb, er = expected_table[a]
            check(dt_dir == edt, f"dt mismatch at a={a}: {dt_dir} != {edt}")
            check(db_dir == edb, f"db mismatch at a={a}: {db_dir} != {edb}")
            check(Fraction(dt_dir, db_dir) == er, f"ratio mismatch at a={a}")

    # 2. Verify strict U-turn at a=3 and strict increase on a=3..30
    r = {a: Fraction(*defect_split_closed(2, 7, 8, a)) for a in range(2, 31)}
    check(r[2] > r[3], f"Expected R(2) > R(3), got {r[2]} vs {r[3]}")
    check(r[3] < r[4], f"Expected R(3) < R(4), got {r[3]} vs {r[4]}")
    check(r[2] - r[3] == Fraction(1, 147), "Expected R(2) - R(3) == 1/147")
    check(r[4] - r[3] == Fraction(37, 1281), "Expected R(4) - R(3) == 37/1281")
    for a in range(3, 30):
        check(r[a] < r[a + 1], f"Expected strict increase at a={a}")

    # 3. Verify unique crossing of 1 between a=6 and a=7
    check(r[6] < 1 < r[7], f"Expected R(6) < 1 < R(7), got {r[6]}, {r[7]}")

    # 4. Verify minimal 12-vertex family T_{3,4,5} (|V|=12)
    adj2, k2 = build_tree_t_h_m(3, 4, 5)
    check(len(adj2) == 12, f"Vertex count {len(adj2)} != 12")
    is_tree_and_c4_free(adj2)
    r2 = {a: Fraction(*defect_split_direct(adj2, k2, a)) for a in range(2, 21)}
    check(r2[2] == Fraction(19, 22), f"T_345 R(2)={r2[2]}")
    check(r2[3] == Fraction(6, 7), f"T_345 R(3)={r2[3]}")
    check(r2[4] == Fraction(92, 105), f"T_345 R(4)={r2[4]}")
    check(r2[2] > r2[3] and r2[3] < r2[4], "T_345 not U-shaped at a=3")
    for a in range(3, 20):
        check(r2[a] < r2[a + 1], f"T_345 not strictly increasing at a={a}")

    # 5. Verify asymptotic leading coefficient for T_{2,7,8}: M-H = 1, coeff = (H-1)!/((M-1)! * t) ?
    # Check: W(M,a) ~ a^{M-1}/(M-1)!, t*W(H,a) ~ t * a^{H-1}/(H-1)!
    # So R(a) / a^{M-H} -> (H-1)! / (t * (M-1)!) = 6! / (2 * 7!) = 1 / 14
    asymp = Fraction(1, 14)
    dt100, db100 = defect_split_closed(2, 7, 8, 100)
    scaled100 = Fraction(dt100, 100 * db100)
    dt200, db200 = defect_split_closed(2, 7, 8, 200)
    scaled200 = Fraction(dt200, 200 * db200)
    check(abs(scaled200 - asymp) < abs(scaled100 - asymp), "Asymptotic convergence check failed")

    # 6. Check a family with t(H-1) <= M-1: T_{1,5,6} (1*4=4 <= 5) crosses 1 at most once
    adj3, k3 = build_tree_t_h_m(1, 5, 6)
    is_tree_and_c4_free(adj3)
    crossings_1 = 0
    prev_cmp = None
    for a in range(2, 26):
        dt, db = defect_split_direct(adj3, k3, a)
        cmp_val = 1 if dt > db else (-1 if dt < db else 0)
        if prev_cmp is not None and cmp_val != prev_cmp and prev_cmp != 0 and cmp_val != 0:
            crossings_1 += 1
        if cmp_val != 0:
            prev_cmp = cmp_val
    check(crossings_1 <= 1, f"Expected <= 1 crossing of 1 for T_156, got {crossings_1}")

    print(
        f"TREE_278_N=13 R2=40/49 R3=17/21 R4=358/427 CROSSING_1=(6,7) "
        f"TREE_345_N=12 ASYMP=1/14 CROSS_CHECKS={CHECKS} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    main()
