"""Exact pure-integer/rational verifier for the O(|V|) collapse law on
unbalanced blow-ups of C4-free graphs, generating function, exact defect
formula, and Euler-characteristic recovery.

Zero floating-point arithmetic: uses only exact integers and fractions.Fraction.
Optimized-mode safe: uses check() helper throughout.
Dual-mode deterministic: byte-identical under `-I -S -B` and `-I -B -O`.
"""
from fractions import Fraction
from itertools import combinations
from math import comb


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def open_neighborhoods(n, edges):
    nbrs = [set() for _ in range(n)]
    for u, v in edges:
        nbrs[u].add(v)
        nbrs[v].add(u)
    return nbrs


def has_c4(n, edges):
    nbrs = open_neighborhoods(n, edges)
    for u in range(n):
        for v in range(u + 1, n):
            if len(nbrs[u] & nbrs[v]) >= 2:
                return True
    return False


def unbalanced_blowup(n, edges, ks):
    offsets = []
    cur = 0
    for k in ks:
        offsets.append(cur)
        cur += k
    new_edges = []
    for u, v in edges:
        for i in range(ks[u]):
            for j in range(ks[v]):
                a, b = offsets[u] + i, offsets[v] + j
                new_edges.append((a, b) if a < b else (b, a))
    return cur, new_edges


def f_vector_direct(n, edges):
    nbrs = open_neighborhoods(n, edges)
    delta = max(len(s) for s in nbrs)
    e = []
    for r in range(1, delta + 1):
        faces = set()
        for s in nbrs:
            if len(s) >= r:
                for sub in combinations(sorted(s), r):
                    faces.add(sub)
        e.append(len(faces))
    return e


def F_direct_from_e(e, a_hat):
    return sum(e[r - 1] * comb(a_hat - 1, r - 1) for r in range(1, len(e) + 1))


def F_at_zero_from_e(e):
    return sum(((-1) ** (r - 1)) * e[r - 1] for r in range(1, len(e) + 1))


def UB_exact(n, edges, a_hat):
    nbrs = open_neighborhoods(n, edges)
    return n + sum(comb(a_hat + len(s) - 1, len(s) - 1) - len(s) for s in nbrs)


def e_c4free_blowup(n, edges, ks):
    """Theorem 1: O(|V|) collapse formula for e_r(G(k)) when G is C4-free."""
    nbrs = open_neighborhoods(n, edges)
    dv_k = [sum(ks[u] for u in s) for s in nbrs]
    delta_k = max(dv_k)
    out = []
    for r in range(1, delta_k + 1):
        val = sum(comb(dv_k[v], r) for v in range(n)) - sum(
            (len(nbrs[u]) - 1) * comb(ks[u], r) for u in range(n)
        )
        out.append(val)
    return out


def F_c4free_blowup(n, edges, ks, a_hat):
    """Theorem 2: O(|V|) closed form for F(G(k), a_hat) when G is C4-free."""
    nbrs = open_neighborhoods(n, edges)
    dv_k = [sum(ks[u] for u in s) for s in nbrs]
    return sum(comb(a_hat + dv_k[v] - 1, dv_k[v] - 1) for v in range(n)) - sum(
        (len(nbrs[u]) - 1) * comb(a_hat + ks[u] - 1, ks[u] - 1) for u in range(n)
    )


def D_c4free_blowup(n, edges, ks, a_hat):
    """Theorem 3: O(|V|) exact defect D(G(k), a_hat) = UB(G(k), a_hat) - F(G(k), a_hat)."""
    nbrs = open_neighborhoods(n, edges)
    dv_k = [sum(ks[u] for u in s) for s in nbrs]
    ub_term = sum(ks) + sum(
        ks[v] * (comb(a_hat + dv_k[v] - 1, dv_k[v] - 1) - dv_k[v]) for v in range(n)
    )
    return ub_term - F_c4free_blowup(n, edges, ks, a_hat)


def gf_series_c4free_blowup(n, edges, ks, max_deg):
    """Theorem 2: generating function sum_v (1-z)^{-d_v(k)} - sum_u (d_u-1)(1-z)^{-k_u} - 2(n-m)."""
    nbrs = open_neighborhoods(n, edges)
    m = len(edges)
    dv_k = [sum(ks[u] for u in s) for s in nbrs]
    out = [0] * (max_deg + 1)
    for d in dv_k:
        for j in range(max_deg + 1):
            out[j] += comb(j + d - 1, d - 1)
    for u in range(n):
        du_m1 = len(nbrs[u]) - 1
        ku = ks[u]
        for j in range(max_deg + 1):
            out[j] -= du_m1 * comb(j + ku - 1, ku - 1)
    out[0] -= 2 * (n - m)
    return out


def path_graph(n):
    return n, [(i, i + 1) for i in range(n - 1)]


def cycle_graph(n):
    return n, [(i, (i + 1) % n) for i in range(n)]


def star_graph(m):
    return m + 1, [(0, i) for i in range(1, m + 1)]


def main():
    checks = 0
    cases = [
        ("K2", 2, [(0, 1)], (2, 3)),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], (1, 2, 2)),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], (1, 2, 3)),
        ("P3", *path_graph(3), (1, 2, 2)),
        ("P4", *path_graph(4), (1, 2, 1, 3)),
        ("K1,3", *star_graph(3), (1, 2, 1, 2)),
        ("C5", *cycle_graph(5), (1, 2, 1, 2, 1)),
        ("C5", *cycle_graph(5), (2, 2, 2, 2, 2)),
        ("C6", *cycle_graph(6), (1, 2, 1, 1, 2, 1)),
        # Petersen-like? Use C3 + pendant edge (paw graph, C4-free!)
        ("Paw", 4, [(0, 1), (1, 2), (0, 2), (2, 3)], (1, 2, 1, 2)),
    ]

    for name, n, edges, ks in cases:
        check(not has_c4(n, edges), f"{name} is not C4-free")
        m = len(edges)
        bn, bedges = unbalanced_blowup(n, edges, ks)
        e_dir = f_vector_direct(bn, bedges)
        e_frm = e_c4free_blowup(n, edges, ks)
        check(e_dir == e_frm, f"e_r mismatch for {name} k={ks}")
        checks += 1

        # Theorem 2: F formula and generating function
        series = gf_series_c4free_blowup(n, edges, ks, 6)
        check(series[0] == 0, f"series[0] nonzero for {name} k={ks}")
        checks += 1
        for a_hat in range(1, 7):
            f_dir = F_direct_from_e(e_dir, a_hat)
            f_frm = F_c4free_blowup(n, edges, ks, a_hat)
            check(f_dir == f_frm == series[a_hat], f"F mismatch for {name} k={ks} a={a_hat}")
            checks += 1

            # Theorem 3: exact defect formula
            d_dir = UB_exact(bn, bedges, a_hat) - f_dir
            d_frm = D_c4free_blowup(n, edges, ks, a_hat)
            check(d_dir == d_frm, f"D mismatch for {name} k={ks} a={a_hat}")
            checks += 1

        # Euler characteristic recovery 2(n - m)
        check(F_at_zero_from_e(e_frm) == 2 * (n - m), f"chi mismatch for {name} k={ks}")
        checks += 1

    # Sharpness counterexample: C4 is NOT C4-free; formula exceeds F(C4, a_hat) by 2(a_hat - 1)
    c4n, c4e = cycle_graph(4)
    check(has_c4(c4n, c4e), "C4 should contain C4")
    c4_e_dir = f_vector_direct(c4n, c4e)
    for a_hat in range(1, 7):
        diff = F_c4free_blowup(c4n, c4e, (1, 1, 1, 1), a_hat) - F_direct_from_e(c4_e_dir, a_hat)
        check(diff == 2 * (a_hat - 1), f"C4 sharpness mismatch at a={a_hat}")
        checks += 1

    # Summary record output
    c5_k = (1, 2, 1, 2, 1)
    c5_e = e_c4free_blowup(*cycle_graph(5), c5_k)
    paw_k = (1, 2, 1, 2)
    paw_e = e_c4free_blowup(4, [(0, 1), (1, 2), (0, 2), (2, 3)], paw_k)
    paw_d4 = D_c4free_blowup(4, [(0, 1), (1, 2), (0, 2), (2, 3)], paw_k, 4)
    print(f"CASES={len(cases)}")
    print(f"C5_12121_E={c5_e}")
    print(f"PAW_1212_E={paw_e}")
    print(f"PAW_1212_D4={paw_d4}")
    print(f"C4_SHARP_A4={F_c4free_blowup(c4n, c4e, (1,1,1,1), 4) - F_direct_from_e(c4_e_dir, 4)}")
    print(f"COLLAPSE_CHECKS={checks}")
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
