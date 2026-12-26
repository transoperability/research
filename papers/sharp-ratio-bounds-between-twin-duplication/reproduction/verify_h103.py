"""Exact pure-integer/rational verifier for the defect ratio D_twin / D_block
on unbalanced blow-ups of C4-free graphs, monotonicity of g_a(d) = W(d, a) / (d - 1),
the sufficient condition k_u <= d_u => D_twin >= D_block, and the exact infimum = 0
on star blow-ups K_{1,s}(k, 1, ..., 1).

Zero floating-point arithmetic: uses only exact integers and fractions.Fraction.
Optimized-mode safe: uses check() helper throughout (no assert statements).
Dual-mode deterministic: byte-identical under `-I -S -B` and `-I -B -O`.
"""
from fractions import Fraction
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


def W(d, a_hat):
    check(d >= 1 and a_hat >= 1, "Invalid arguments to W")
    return comb(a_hat + d - 1, d - 1) - d


def g(d, a_hat):
    """Normalized defect function g_a(d) = W(d, a) / (d - 1) for d >= 2."""
    check(d >= 2 and a_hat >= 2, "Invalid arguments to g")
    return Fraction(W(d, a_hat), d - 1)


def g_from_binomial_sum(d, a_hat):
    """Lemma 1 identity: g_a(d) = (1/(d-1)) * sum_{r=2}^{min(d,a)} C(d,r) C(a-1,r-1)
    = sum_{r=2}^{min(d,a)} (1/(r-1)) * C(d-2, r-2) * (d / r) * C(a-1, r-1).
    """
    return Fraction(
        sum(comb(d, r) * comb(a_hat - 1, r - 1) for r in range(2, min(d, a_hat) + 1)),
        d - 1,
    )


def defect_split(n, edges, ks, a_hat):
    nbrs = open_neighborhoods(n, edges)
    dv_k = [sum(ks[u] for u in s) for s in nbrs]
    d_twin = sum((ks[v] - 1) * W(dv_k[v], a_hat) for v in range(n))
    d_block = sum((len(nbrs[u]) - 1) * W(ks[u], a_hat) for u in range(n))
    return d_twin, d_block


def star_graph(s):
    return s + 1, [(0, i) for i in range(1, s + 1)]


def path_graph(n):
    return n, [(i, i + 1) for i in range(n - 1)]


def cycle_graph(n):
    return n, [(i, (i + 1) % n) for i in range(n)]


def main():
    checks = 0

    # Lemma 1: g_a(d) identity, a_hat=2 exact d/2, and strict monotonicity in d
    for a_hat in range(2, 8):
        prev = None
        for d in range(2, 16):
            val = g(d, a_hat)
            check(val == g_from_binomial_sum(d, a_hat), f"g identity mismatch d={d} a={a_hat}")
            if a_hat == 2:
                check(val == Fraction(d, 2), f"g_2(d) != d/2 at d={d}")
            if prev is not None:
                check(val > prev, f"g not strictly increasing at d={d} a={a_hat}")
            prev = val
            checks += 1

    # Theorem 1: Star blow-ups K_{1,s}(k, 1, ..., 1) give exact ratio g_a(s) / g_a(k)
    for s in [2, 3, 4]:
        n, edges = star_graph(s)
        for k in [2, 3, 4, 5, 6, 8, 12]:
            ks = (k,) + (1,) * s
            for a_hat in [2, 3, 4]:
                dt, db = defect_split(n, edges, ks, a_hat)
                check(db > 0, "Star blow-up should have db > 0")
                ratio = Fraction(dt, db)
                check(ratio == g(s, a_hat) / g(k, a_hat), f"Star ratio mismatch s={s} k={k} a={a_hat}")
                check((ratio < 1) == (k > s), f"Threshold mismatch s={s} k={k} a={a_hat}")
                check((ratio == 1) == (k == s), f"Equality mismatch s={s} k={k} a={a_hat}")
                checks += 1

    # Verify infimum approaches 0: K_{1,2}(k,1,1) at a_hat=2 gives 2/k -> 0
    dt_20, db_20 = defect_split(*star_graph(2), (20, 1, 1), 2)
    check(Fraction(dt_20, db_20) == Fraction(1, 10), "K1,2(20,1,1) at a=2 should be 1/10")
    dt_20_4, db_20_4 = defect_split(*star_graph(2), (20, 1, 1), 4)
    check(Fraction(dt_20_4, db_20_4) == g(2, 4) / g(20, 4), "K1,2(20,1,1) at a=4 mismatch")
    checks += 2

    # Theorem 2: Sufficient condition k_u <= d_u (for all u with d_u >= 2) => D_twin >= D_block
    # Also test sharpness of equality condition.
    sufficient_cases = [
        ("P3", *path_graph(3), (1, 2, 1)),
        ("P4", *path_graph(4), (1, 2, 1, 3)),
        ("C5", *cycle_graph(5), (1, 2, 1, 2, 1)),
        ("Paw", 4, [(0, 1), (1, 2), (0, 2), (2, 3)], (1, 2, 1, 2)),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], (1, 2, 2)),
        ("K1,3", *star_graph(3), (3, 1, 1, 1)),
        ("K1,3", *star_graph(3), (2, 1, 1, 1)),
        ("K1,4", *star_graph(4), (3, 2, 1, 1, 1)),
        ("C5", *cycle_graph(5), (2, 2, 2, 2, 2)),
    ]
    for name, n, edges, ks in sufficient_cases:
        check(not has_c4(n, edges), f"{name} must be C4-free")
        nbrs = open_neighborhoods(n, edges)
        cond_le = all(ks[u] <= len(nbrs[u]) for u in range(n) if len(nbrs[u]) >= 2)
        check(cond_le, f"{name} {ks} should satisfy k_u <= d_u")
        for a_hat in [2, 3, 4, 5]:
            dt, db = defect_split(n, edges, ks, a_hat)
            check(db > 0, f"{name} {ks} should have db > 0")
            check(dt >= db, f"Theorem 2 failed for {name} {ks} a={a_hat}")
            # Exact equality characterization when k_u <= d_u
            cond_eq = True
            for u in range(n):
                du = len(nbrs[u])
                dvk = sum(ks[w] for w in nbrs[u])
                if ks[u] >= 2 and dvk >= 2:
                    if du == 1:
                        cond_eq = False
                    elif ks[u] != du or dvk != du:
                        cond_eq = False
            check((dt == db) == cond_eq, f"Equality condition mismatch for {name} {ks} a={a_hat}")
            checks += 1

    print(f"G2_10={g(10, 2)}")
    print(f"STAR_2_3_A2={Fraction(*defect_split(*star_graph(2), (3, 1, 1), 2))}")
    print(f"STAR_2_3_A4={Fraction(*defect_split(*star_graph(2), (3, 1, 1), 4))}")
    print(f"STAR_2_20_A2={Fraction(dt_20, db_20)}")
    print(f"STAR_2_20_A4={Fraction(dt_20_4, db_20_4)}")
    print(f"STAR_3_2_A4={Fraction(*defect_split(*star_graph(3), (2, 1, 1, 1), 4))}")
    print(f"RATIO_CHECKS={checks}")
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
