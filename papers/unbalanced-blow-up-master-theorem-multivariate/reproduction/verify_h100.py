"""Exact pure-integer/rational verifier for the unbalanced blow-up master
theorem: f-vector transformation, multivariate substitution law, universal
Euler-characteristic invariance, and weighted asymptotic ratio.

Zero floating-point arithmetic: uses only exact integers and fractions.Fraction.
Optimized-mode safe: uses check() so -I -B -O executes every verification.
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


def all_nonempty_faces(n, edges):
    nbrs = open_neighborhoods(n, edges)
    faces = set()
    for s in nbrs:
        sl = sorted(s)
        for r in range(1, len(sl) + 1):
            for sub in combinations(sl, r):
                faces.add(sub)
    return sorted(faces, key=lambda t: (len(t), t))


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


def unbalanced_blowup(n, edges, ks):
    """Build G(k) where vertex v becomes an independent set of size ks[v]."""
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


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def c_poly_for_face(face, ks):
    """Product_{u in face} ((1+x)^{k_u} - 1)."""
    p = [1]
    for u in face:
        ku = ks[u]
        fac = [0] + [comb(ku, j) for j in range(1, ku + 1)]
        p = poly_mul(p, fac)
    return p


def e_unbalanced_formula(n, edges, ks):
    """Theorem 1: e_r(G(k)) = sum_{T in N(G), T != empty} c_k(r, T)."""
    nbrs = open_neighborhoods(n, edges)
    delta_k = max(sum(ks[u] for u in s) for s in nbrs)
    out = [0] * delta_k
    for face in all_nonempty_faces(n, edges):
        poly = c_poly_for_face(face, ks)
        for r in range(1, len(poly)):
            if r <= delta_k:
                out[r - 1] += poly[r]
    return out


def gf_series_unbalanced(n, edges, ks, max_deg):
    """Theorem 2: power series of sum_{T in N(G)} prod_{u in T} ((1-z)^{-k_u} - 1)."""
    out = [0] * (max_deg + 1)
    u_cache = {}
    for ku in set(ks):
        u_cache[ku] = [0] + [comb(j + ku - 1, ku - 1) for j in range(1, max_deg + 1)]
    for face in all_nonempty_faces(n, edges):
        p = [1] + [0] * max_deg
        for u in face:
            fu = u_cache[ks[u]]
            nxt = [0] * (max_deg + 1)
            for i in range(max_deg + 1):
                if p[i] == 0:
                    continue
                for j in range(1, max_deg + 1 - i):
                    nxt[i + j] += p[i] * fu[j]
            p = nxt
        for i in range(max_deg + 1):
            out[i] += p[i]
    return out


def rho_inf_direct(n, edges):
    nbrs = open_neighborhoods(n, edges)
    delta = max(len(s) for s in nbrs)
    n_delta = sum(1 for s in nbrs if len(s) == delta)
    distinct = {frozenset(s) for s in nbrs if len(s) == delta}
    return Fraction(len(distinct), n_delta)


def rho_inf_formula(n, edges, ks):
    """Theorem 4: c / sum_{v in M_k} k_v."""
    nbrs = open_neighborhoods(n, edges)
    degs = [sum(ks[u] for u in s) for s in nbrs]
    delta_k = max(degs)
    m_k = [v for v in range(n) if degs[v] == delta_k]
    distinct_classes = {frozenset(nbrs[v]) for v in m_k}
    return Fraction(len(distinct_classes), sum(ks[v] for v in m_k))


def complete_graph(n):
    return n, [(u, v) for u in range(n) for v in range(u + 1, n)]


def path_graph(n):
    return n, [(i, i + 1) for i in range(n - 1)]


def cycle_graph(n):
    return n, [(i, (i + 1) % n) for i in range(n)]


def main():
    checks = 0
    cases = [
        ("K2", *complete_graph(2), (2, 3)),
        ("K3", *complete_graph(3), (1, 2, 2)),
        ("K3", *complete_graph(3), (1, 2, 3)),
        ("K4", *complete_graph(4), (1, 1, 2, 2)),
        ("P3", *path_graph(3), (1, 2, 2)),
        ("P4", *path_graph(4), (1, 2, 1, 3)),
        ("C4", *cycle_graph(4), (1, 2, 1, 2)),
        ("C4", *cycle_graph(4), (2, 1, 2, 2)),
        ("C5", *cycle_graph(5), (1, 2, 1, 2, 1)),
    ]

    for name, n, edges, ks in cases:
        e_base = f_vector_direct(n, edges)
        chi_base = F_at_zero_from_e(e_base)
        e_pred = e_unbalanced_formula(n, edges, ks)
        bn, bedges = unbalanced_blowup(n, edges, ks)

        # Theorem 1: exact f-vector transformation
        e_dir = f_vector_direct(bn, bedges)
        check(e_dir == e_pred, f"f-vector mismatch for {name} k={ks}")
        checks += 1

        # Theorem 2: multivariate substitution law through z^6
        series = gf_series_unbalanced(n, edges, ks, 6)
        check(series[0] == 0, f"series[0] nonzero for {name} k={ks}")
        checks += 1
        for a_hat in range(1, 7):
            check(
                series[a_hat] == F_direct_from_e(e_pred, a_hat),
                f"series mismatch for {name} k={ks} a={a_hat}",
            )
            checks += 1

        # Theorem 3: universal Euler-characteristic invariance
        check(
            F_at_zero_from_e(e_pred) == chi_base,
            f"chi mismatch for {name} k={ks}",
        )
        checks += 1

        # Theorem 4: weighted twin-class asymptotic ratio
        check(
            rho_inf_direct(bn, bedges) == rho_inf_formula(n, edges, ks),
            f"rho mismatch for {name} k={ks}",
        )
        checks += 1

    # Corollary 5: complete multipartite K_{p_1,...,p_k} = K_k(p_1,...,p_k)
    mp_cases = [(1, 2, 2), (2, 2, 3), (1, 1, 2, 2)]
    for parts in mp_cases:
        k = len(parts)
        n, edges = complete_graph(k)
        chi_pred = 1 + ((-1) ** k)
        e_pred = e_unbalanced_formula(n, edges, parts)
        check(F_at_zero_from_e(e_pred) == chi_pred, f"MP chi failed for {parts}")
        check(
            rho_inf_formula(n, edges, parts) == Fraction(1, min(parts)),
            f"MP rho failed for {parts}",
        )
        checks += 2

    # Summary record output
    c5_e = e_unbalanced_formula(*cycle_graph(5), (1, 2, 1, 2, 1))
    c4_rho = rho_inf_formula(*cycle_graph(4), (1, 2, 1, 2))
    c4_e = e_unbalanced_formula(*cycle_graph(4), (1, 2, 1, 2))
    k3_e = e_unbalanced_formula(*complete_graph(3), (1, 2, 3))
    print(f"CASES={len(cases)}")
    print(f"C5_12121_E={c5_e}")
    print(f"C5_12121_CHI={F_at_zero_from_e(c5_e)}")
    print(f"C4_1212_RHO={c4_rho}")
    print(f"C4_1212_CHI={F_at_zero_from_e(c4_e)}")
    print(f"K3_123_E={k3_e}")
    print(f"UNBALANCED_CHECKS={checks}")
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
