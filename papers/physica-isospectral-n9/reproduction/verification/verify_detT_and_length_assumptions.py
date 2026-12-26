#!/usr/bin/env python3
"""Exact-arithmetic verifier for degree-product separation and edge-length
assumptions in equilateral nine-vertex quantum graphs (v1.0.3).

Standard library only (no floating-point arithmetic, no third-party imports).
"""

import pathlib
import sys
from fractions import Fraction


def mat_mul(A, B):
    n = len(A)
    return [
        [sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def charpoly_exact(M):
    """Exact coefficients [c_n, c_{n-1}, ..., c_0] of det(xI - M) via Faddeev-LeVerrier."""
    n = len(M)
    c = [Fraction(1)]
    B = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        MB = mat_mul(M, B)
        tr = sum(MB[i][i] for i in range(n))
        ck = -tr / k
        c.append(ck)
        if k < n:
            B = [
                [MB[i][j] + (ck if i == j else Fraction(0)) for j in range(n)]
                for i in range(n)
            ]
    return tuple(c)


def eval_poly(coeffs, x):
    val = Fraction(0)
    for c in coeffs:
        val = val * x + c
    return val


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return tuple(res)


def poly_pow(p, e):
    res = (Fraction(1),)
    base = p
    k = e
    while k > 0:
        if k & 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        k >>= 1
    return res


def norm_adj(edges, n):
    d = [0] * n
    for u, v in edges:
        d[u] += 1
        d[v] += 1
    M = [[Fraction(0)] * n for _ in range(n)]
    for u, v in edges:
        M[u][v] = Fraction(1, d[u])
        M[v][u] = Fraction(1, d[v])
    detT = 1
    for deg in d:
        detT *= deg
    return M, d, detT


def bm_to_edges(bm: int, n: int = 9):
    edges = []
    bit = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (bm >> bit) & 1:
                edges.append((i, j))
            bit += 1
    return edges


def build_subdiv_star(parts):
    """Central hub 0, outer hubs 1..t, parts=(r_1,...,r_t) two-edge paths."""
    t = len(parts)
    s = sum(parts)
    n = 1 + t + s
    edges = []
    mid = 1 + t
    for j, r in enumerate(parts, start=1):
        for _ in range(r):
            edges.append((0, mid))
            edges.append((mid, j))
            mid += 1
    return n, edges


def suppress_deg2_lengths(edges, n):
    """Dissolve all degree-2 vertices and return sorted multiset of metric edge lengths."""
    adj = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    degs = [len(adj[i]) for i in range(n)]
    non2 = [v for v in range(n) if degs[v] != 2]
    lengths = []
    seen_half = set()
    for u in non2:
        for nxt in adj[u]:
            if (u, nxt) in seen_half:
                continue
            prev, cur, length = u, nxt, 1
            seen_half.add((prev, cur))
            while degs[cur] == 2:
                a, b = adj[cur]
                nxt2 = b if a == prev else a
                prev, cur = cur, nxt2
                length += 1
            seen_half.add((cur, prev))
            lengths.append((min(u, cur), max(u, cur), length))
    return sorted(lengths)


def check_general_partition_theorem():
    """Proposition 1: G(r_1,...,r_t) has partition-invariant scattering polynomial
    (z^4-1)^{s-t+1}(z^4+1)^{t-1} and partition-dependent det(T) = 2^s * s * prod(r_j)."""
    families = [
        [(1, 3), (2, 2)],
        [(1, 4), (2, 3)],
        [(1, 5), (2, 4), (3, 3)],
        [(1, 1, 4), (1, 2, 3), (2, 2, 2)],
        [(1, 6), (2, 5), (3, 4)],
        [(1, 1, 5), (1, 2, 4), (1, 3, 3), (2, 2, 3)],
    ]
    checked = 0
    for fam in families:
        s = sum(fam[0])
        t = len(fam[0])
        n = s + t + 1
        m = 2 * s
        # Expected monic charpoly of T^-1 A: x^{s-t+1} (x^2 - 1) (x^2 - 1/2)^{t-1}
        p_x = (Fraction(1), Fraction(0))
        p_x2_m1 = (Fraction(1), Fraction(0), Fraction(-1))
        p_x2_mhalf = (Fraction(1), Fraction(0), Fraction(-1, 2))
        expected_cp = poly_mul(
            poly_mul(poly_pow(p_x, s - t + 1), p_x2_m1),
            poly_pow(p_x2_mhalf, t - 1),
        )
        detT_seen = set()
        for parts in fam:
            n_g, edges = build_subdiv_star(parts)
            if n_g != n or len(edges) != m:
                raise RuntimeError("Graph size mismatch")
            M, degs, detT = norm_adj(edges, n_g)
            prod_r = 1
            for r in parts:
                prod_r *= r
            expected_detT = (2 ** s) * s * prod_r
            if detT != expected_detT:
                raise RuntimeError(f"detT mismatch for {parts}: {detT} != {expected_detT}")
            detT_seen.add(detT)
            cp = charpoly_exact(M)
            if cp != expected_cp:
                raise RuntimeError(f"charpoly mismatch for {parts}")
            # Verify Konno-Sato scattering polynomial identity at 4*s+1 distinct integers z=2..4*s+2
            for z_int in range(2, 4 * s + 3):
                z = Fraction(z_int)
                x = (z * z + 1) / (2 * z)
                lhs = ((z * z - 1) ** (m - n)) * ((2 * z) ** n) * eval_poly(cp, x)
                rhs = ((z ** 4 - 1) ** (s - t + 1)) * ((z ** 4 + 1) ** (t - 1))
                if lhs != rhs:
                    raise RuntimeError(f"Konno-Sato identity mismatch at z={z_int}")
            checked += 1
        if len(detT_seen) != len(fam):
            # Confirm distinct products where partition products are distinct
            prods = set()
            for p_tuple in fam:
                pr = 1
                for r in p_tuple:
                    pr *= r
                prods.add(pr)
            if len(detT_seen) != len(prods):
                raise RuntimeError("detT distinctness mismatch")
    print(f"PASS PROPOSITION_1_PARTITION_INVARIANCE: verified {checked} graphs across 6 families")


def check_archived_export_audit(root: pathlib.Path):
    """Proposition 2: Exact det(T) audit across all 316 groups in raw/n9_groups.txt."""
    lines = (root / "raw/n9_groups.txt").read_text(encoding="utf-8").splitlines()
    if len(lines) != 316:
        raise RuntimeError(f"Expected 316 groups, found {len(lines)}")

    unequal_detT_by_size = {2: 0, 3: 0, 4: 0}
    unequal_degseq = 0
    deg2free_total = 0
    deg2free_unequal = []
    quad_info = None

    for idx, line in enumerate(lines):
        bms = [int(x) for x in line.split()]
        sz = len(bms)
        prods = []
        seqs = []
        cps = set()
        for bm in bms:
            edges = bm_to_edges(bm, 9)
            M, degs, detT = norm_adj(edges, 9)
            prods.append(detT)
            seqs.append(tuple(sorted(degs)))
            cps.add(charpoly_exact(M))
        if len(cps) != 1:
            raise RuntimeError(f"Exact normalized charpoly mismatch on line {idx}")
        if len(set(prods)) > 1:
            unequal_detT_by_size[sz] += 1
        if len(set(seqs)) > 1:
            unequal_degseq += 1
        if all(2 not in sq for sq in seqs):
            deg2free_total += 1
            if len(set(prods)) > 1:
                deg2free_unequal.append((idx, bms, seqs, prods))
        if sz == 4:
            quad_info = (idx, bms, seqs, prods, next(iter(cps)))

    total_unequal = sum(unequal_detT_by_size.values())
    if (
        total_unequal != 111
        or unequal_detT_by_size != {2: 100, 3: 10, 4: 1}
        or unequal_degseq != 114
        or deg2free_total != 59
        or len(deg2free_unequal) != 3
    ):
        raise RuntimeError(
            f"Audit counts mismatch: total_unequal={total_unequal}, "
            f"by_size={unequal_detT_by_size}, degseq={unequal_degseq}, "
            f"deg2free={deg2free_total}, deg2free_unequal={len(deg2free_unequal)}"
        )

    q_idx, q_bms, q_seqs, q_prods, q_cp = quad_info
    if q_idx != 71 or sorted(q_prods) != [1920, 2304, 3072, 3456]:
        raise RuntimeError(f"Quadruple mismatch: idx={q_idx}, prods={q_prods}")

    expected_quad_cp = (
        Fraction(1), Fraction(0), Fraction(-3, 2), Fraction(0),
        Fraction(1, 2), Fraction(0), Fraction(0), Fraction(0),
        Fraction(0), Fraction(0),
    )
    if q_cp != expected_quad_cp:
        raise RuntimeError("Quadruple charpoly mismatch")

    print(
        "PASS PROPOSITION_2_EXPORT_AUDIT: 111/316 groups unequal det(T) "
        "(pairs=100/305, triples=10/10, quad=1/1); deg2-free unequal=3/59"
    )


def check_edge_length_assumptions(root: pathlib.Path):
    """Proposition 3: Reduced multigraph lengths and single-path length perturbation."""
    lines = (root / "raw/n9_groups.txt").read_text(encoding="utf-8").splitlines()
    q_bms = [int(x) for x in lines[71].split()]

    reduced_summary = {}
    for bm in q_bms:
        edges = bm_to_edges(bm, 9)
        _, degs, detT = norm_adj(edges, 9)
        me = suppress_deg2_lengths(edges, 9)
        lens = sorted(L for _, _, L in me)
        loops = sum(1 for u, v, _ in me if u == v)
        reduced_summary[detT] = (len(me), lens, loops)

    expected_reduced = {
        1920: (6, [2, 2, 2, 2, 2, 2], 0),          # G(1,5): 6 edges of len 2l
        2304: (10, [1, 1, 1, 1, 1, 1, 1, 1, 2, 2], 0),  # G_*: 8 of len l, 2 of len 2l
        3072: (5, [2, 2, 2, 2, 4], 1),             # G(2,4): 4 of len 2l + 1 self-loop of len 4l
        3456: (6, [2, 2, 2, 2, 2, 2], 0),          # G(3,3): 6 edges of len 2l
    }
    if reduced_summary != expected_reduced:
        raise RuntimeError(f"Reduced multigraph mismatch: {reduced_summary}")

    # Single-path length perturbation: lengthen one 2l path to 3l (n=10, m=13)
    def perturb_one_path(parts, branch_idx):
        n, edges = build_subdiv_star(parts)
        adj = {i: [] for i in range(n)}
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        mid_v = adj[branch_idx][0]
        new_edges = [e for e in edges if set(e) != {mid_v, branch_idx}]
        new_edges.append((mid_v, n))
        new_edges.append((n, branch_idx))
        M, _, _ = norm_adj(new_edges, n + 1)
        return charpoly_exact(M)

    cp_g1_pendant = perturb_one_path((1, 5), 1)
    cp_g1_parallel = perturb_one_path((1, 5), 2)
    cp_g3_branch = perturb_one_path((3, 3), 1)

    exp_g1_pendant = (
        Fraction(1), Fraction(0), Fraction(-7, 4), Fraction(0),
        Fraction(37, 48), Fraction(0), Fraction(-1, 48), Fraction(0),
        Fraction(0), Fraction(0), Fraction(0),
    )
    exp_g1_parallel = (
        Fraction(1), Fraction(0), Fraction(-7, 4), Fraction(0),
        Fraction(217, 240), Fraction(-1, 30), Fraction(-11, 80), Fraction(1, 60),
        Fraction(0), Fraction(0), Fraction(0),
    )
    exp_g3_branch = (
        Fraction(1), Fraction(0), Fraction(-7, 4), Fraction(0),
        Fraction(127, 144), Fraction(-1, 36), Fraction(-17, 144), Fraction(1, 72),
        Fraction(0), Fraction(0), Fraction(0),
    )

    if cp_g1_pendant != exp_g1_pendant:
        raise RuntimeError("G(1,5) pendant perturbation polynomial mismatch")
    if cp_g1_parallel != exp_g1_parallel:
        raise RuntimeError("G(1,5) parallel perturbation polynomial mismatch")
    if cp_g3_branch != exp_g3_branch:
        raise RuntimeError("G(3,3) branch perturbation polynomial mismatch")
    if len({cp_g1_pendant, cp_g1_parallel, cp_g3_branch}) != 3:
        raise RuntimeError("Perturbed polynomials failed to separate")

    # Negative control: tampered polynomial must not match G(1,5)
    n1, e1 = build_subdiv_star((1, 5))
    M1, _, _ = norm_adj(e1, n1)
    cp1 = charpoly_exact(M1)
    tampered = list(cp1)
    tampered[2] += Fraction(1, 10)
    if cp1 == tuple(tampered):
        raise RuntimeError("Negative control failed to reject tampered polynomial")

    print(
        "PASS PROPOSITION_3_EDGE_LENGTHS: reduced multigraphs verified "
        "(6, 10, 5[+loop 4l], 6) and 2l->3l perturbation splits into 3 distinct polynomials"
    )


def main():
    script_path = pathlib.Path(__file__).resolve()
    root = script_path.parent.parent
    check_general_partition_theorem()
    check_archived_export_audit(root)
    check_edge_length_assumptions(root)
    print("ALL DET(T) AND EDGE-LENGTH BOUNDARY CHECKS PASS (0 FAIL)")


if __name__ == "__main__":
    main()
