"""
Companion exact integer verifier for the one-paw three-color characterization (v1.0.1):
  1. Verifies that the 75 labeled simple graphs on 1..4 vertices partition into
     1 + 2 + 4 + 11 = 18 isomorphism classes, and that the 12 universal labeled
     test graphs form exactly 1 isomorphism class (the paw, |Aut(P)| = 2).
  2. Verifies the exact characteristic polynomial of H_*,
     p_{H_*}(x) = det(xI - H_*) = x^3 - 2x^2 - x + 1,
     by both exact minor-sum coefficients (trace = 2, 2x2 principal minor sum = -1 + 0 + 0 = -1,
     det = -1) and direct 3x3 determinant agreement at four distinct points x in {-1, 0, 1, 2}
     (including det(I - H_*) = -1), together with its inertia (2 positive, 1 negative root),
     the closed-neighborhood independence-set formula h_G(H_*) = sum_I 2^{n-|N[I]|}
     on all 75 labeled graphs of order 1..4, and h_{K_s}(H_*) = 2^s + s for s = 1..6.
  3. Verifies the illustrative example matrix H on P_3, K_{1,3}, and paw P.
  4. Verifies that appending a disconnected zero color (zero row and zero column) to any of
     the 64 binary 3x3 matrices multiplies both h_G(H) and b_G(H) by (4/3)^r on every graph
     with r isolated vertices (checked in exact integers via 3^r * h_G(H4) = 4^r * h_G(H3)
     and 3^{r*L} * b_G(H4)^L = 4^{r*L} * b_G(H3)^L, including explicit check on K_1 where
     both values change from 3 to 4), and preserves the truth value of h_G >= b_G across all
     64 x 75 = 4,800 pairs without forming a ratio (avoiding any 0/0 degeneracy).

Contract:
  - Python 3.9+ standard library only
  - Pure integer arithmetic (zero non-integer literals, zero binary division operators,
    zero assert statements, zero dynamic evaluation; deterministic under -I -B and -I -B -O)
"""

import ast
import importlib.util
from itertools import permutations, product
from math import lcm
import os
import sys


def _load_baseline():
    sibling = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify.py")
    spec = importlib.util.spec_from_file_location("verify_baseline", sibling)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_base = _load_baseline()
colorings = _base.colorings
edges_of_clique = _base.edges_of_clique
fails = _base.fails
positive_eigenvalues = _base.positive_eigenvalues


def det3(m):
    """Exact 3x3 integer determinant."""
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def charpoly_coeffs_3x3(h):
    """Exact coefficients (1, -tr, e2, -det) of det(xI - H) for a 3x3 integer matrix H."""
    tr = h[0][0] + h[1][1] + h[2][2]
    m01 = h[0][0] * h[1][1] - h[0][1] * h[1][0]
    m02 = h[0][0] * h[2][2] - h[0][2] * h[2][0]
    m12 = h[1][1] * h[2][2] - h[1][2] * h[2][1]
    e2 = m01 + m02 + m12
    d = det3(h)
    return (1, -tr, e2, -d), (m01, m02, m12)


def eval_det_xI_minus_H(h, x):
    """Direct evaluation of det(xI - H) at integer x."""
    mat = [
        [(x if i == j else 0) - h[i][j] for j in range(3)]
        for i in range(3)
    ]
    return det3(mat)


def eval_cubic(coeffs, x):
    """Exact evaluation of c0*x^3 + c1*x^2 + c2*x + c3."""
    c0, c1, c2, c3 = coeffs
    return ((c0 * x + c1) * x + c2) * x + c3


def canonical_graph(order, edges):
    """Canonical edge tuple up to vertex relabeling."""
    return min(
        tuple(sorted(tuple(sorted((p[u], p[v]))) for u, v in edges))
        for p in permutations(range(order))
    )


def h_star_indep_formula(order, edges):
    """Exact evaluation of sum_{I independent} 2^{order - |N[I]|}."""
    adj = [set() for _ in range(order)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    total = 0
    for mask in range(1 << order):
        verts = [v for v in range(order) if (mask >> v) & 1]
        is_indep = True
        for u, v in edges:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                is_indep = False
                break
        if not is_indep:
            continue
        closed_n = set(verts)
        for v in verts:
            closed_n.update(adj[v])
        total += 1 << (order - len(closed_n))
    return total


def clique_bound_power(order, edges, cliques):
    """Return (L, b_G(H)^L) in exact integers without binary division."""
    deg = [0] * order
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    exps = [d + 1 for d in deg]
    big_l = lcm(*exps)
    # Exact exponent table for d+1 in {1, 2, 3, 4} dividing big_l (which is in {1,2,3,4,6,12})
    rhs = 1
    for e in exps:
        # Find exact integer q with q * e == big_l without '/' or '//'
        q = 0
        while q * e < big_l:
            q += 1
        rhs *= cliques[e] ** q
    isolated = sum(1 for d in deg if d == 0)
    return big_l, rhs, isolated


def self_ast_audit():
    """Verify zero non-integer literals, zero Div/FloorDiv, zero Assert, zero eval/exec."""
    script_path = os.path.abspath(__file__)
    with open(script_path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=script_path)
    non_int = 0
    divs = 0
    asserts = 0
    eval_exec = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and not isinstance(
            node.value, (int, str, bytes, bool, type(None))
        ):
            non_int += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec"):
                eval_exec += 1
    return non_int == 0 and divs == 0 and asserts == 0 and eval_exec == 0


def main():
    fails_count = 0

    # 1. Isomorphism class census on 1..4 vertices (1 + 2 + 4 + 11 = 18)
    iso_counts = {}
    all_graphs = []
    for n in range(1, 5):
        possible = edges_of_clique(n)
        canon_set = set()
        for bits in product((0, 1), repeat=len(possible)):
            edges = tuple(e for e, b in zip(possible, bits) if b)
            all_graphs.append((n, edges))
            canon_set.add(canonical_graph(n, edges))
        iso_counts[n] = len(canon_set)

    if iso_counts != {1: 1, 2: 2, 3: 4, 4: 11} or len(all_graphs) != 75:
        fails_count += 1

    # Paw orbit size = 12, single isomorphism class, |Aut(P)| = 2
    paw = ((0, 1), (0, 2), (0, 3), (1, 2))
    paw_orbit = {
        tuple(sorted(tuple(sorted((p[u], p[v]))) for u, v in paw))
        for p in permutations(range(4))
    }
    paw_aut = sum(
        1
        for p in permutations(range(4))
        if tuple(sorted(tuple(sorted((p[u], p[v]))) for u, v in paw)) == paw
    )
    paw_iso_classes = {canonical_graph(4, e) for e in paw_orbit}
    if len(paw_orbit) != 12 or paw_aut != 2 or len(paw_iso_classes) != 1:
        fails_count += 1

    # 2. H_* exact characteristic polynomial, 4-point determinant check, inertia,
    #    independence-set formula on all 75 graphs, and clique counts
    h_star = ((0, 1, 0), (1, 1, 1), (0, 1, 1))
    # p_{H_*}(x) = det(xI - H_*) = x^3 - 2x^2 - x + 1
    # 2x2 principal minors: (-1, 0, 0) -> sum e2 = -1; det(I - H_*) = -1
    coeffs, minors = charpoly_coeffs_3x3(h_star)
    expected_coeffs = (1, -2, -1, 1)
    if coeffs != expected_coeffs or minors != (-1, 0, 0):
        fails_count += 1

    four_point_ok = 0
    for x_val, want_det in ((-1, -1), (0, 1), (1, -1), (2, -1)):
        d_val = eval_det_xI_minus_H(h_star, x_val)
        p_val = eval_cubic(expected_coeffs, x_val)
        if d_val == want_det and p_val == want_det:
            four_point_ok += 1
        else:
            fails_count += 1

    neg_h_star = tuple(tuple(-x for x in row) for row in h_star)
    if positive_eigenvalues(h_star) != 2 or positive_eigenvalues(neg_h_star) != 1:
        fails_count += 1

    indep_matches = 0
    for n, edges in all_graphs:
        if colorings(h_star, n, edges) == h_star_indep_formula(n, edges):
            indep_matches += 1
        else:
            fails_count += 1

    clique_matches = 0
    for s in range(1, 7):
        if colorings(h_star, s, edges_of_clique(s)) == (1 << s) + s:
            clique_matches += 1
        else:
            fails_count += 1

    # 3. Illustrative example matrix H on P_3, K_{1,3}, and paw P
    h_ex = ((0, 0, 1), (0, 1, 1), (1, 1, 0))
    cliques_ex = [0] + [colorings(h_ex, s, edges_of_clique(s)) for s in range(1, 5)]
    p3 = ((0, 1), (1, 2))
    claw = ((0, 1), (0, 2), (0, 3))
    c_p3 = colorings(h_ex, 3, p3)
    c_claw = colorings(h_ex, 4, claw)
    c_paw = colorings(h_ex, 4, paw)
    example_ok = (
        cliques_ex[2:] == [5, 4, 5]
        and c_p3 == 9
        and c_claw == 17
        and c_paw == 8
        and (not fails(h_ex, 3, p3, cliques_ex))
        and (not fails(h_ex, 4, claw, cliques_ex))
        and fails(h_ex, 4, paw, cliques_ex)
        and (8 ** 12 < (5 ** 9) * (4 ** 8))
    )
    if not example_ok:
        fails_count += 1

    # 4. Disconnected zero-color scaling ((4/3)^r per r isolated vertices) & inequality truth
    #    preservation across all 64 models x 75 graphs = 4,800 pairs (including explicit K_1 check)
    positions = [(i, j) for i in range(3) for j in range(i, 3)]
    zero_pad_truth_ok = 0
    zero_pad_scale_ok = 0
    k1_check_ok = 0
    for bits in product((0, 1), repeat=len(positions)):
        h3 = [[0] * 3 for _ in range(3)]
        for (i, j), val in zip(positions, bits):
            h3[i][j] = h3[j][i] = val
        h3_t = tuple(map(tuple, h3))
        h4_t = tuple(row + (0,) for row in h3_t) + ((0, 0, 0, 0),)
        cl3 = [0] + [colorings(h3_t, s, edges_of_clique(s)) for s in range(1, 5)]
        cl4 = [0] + [colorings(h4_t, s, edges_of_clique(s)) for s in range(1, 5)]

        # Explicit isolated-vertex K_1 check: h_{K_1} and b_{K_1} both scale from 3 to 4 (factor 4/3)
        if cl3[1] == 3 and cl4[1] == 4 and colorings(h3_t, 1, ()) == 3 and colorings(h4_t, 1, ()) == 4:
            k1_check_ok += 1
        else:
            fails_count += 1

        model_truth_ok = True
        model_scale_ok = True
        for n, edges in all_graphs:
            h3_val = colorings(h3_t, n, edges)
            h4_val = colorings(h4_t, n, edges)
            big_l, b3_pow, iso_r = clique_bound_power(n, edges, cl3)
            big_l4, b4_pow, iso_r4 = clique_bound_power(n, edges, cl4)
            # Exact (4/3)^r scaling for both h_G and b_G (cleared denominators, no 0/0 division)
            if (
                big_l != big_l4
                or iso_r != iso_r4
                or (3 ** iso_r) * h4_val != (4 ** iso_r) * h3_val
                or (3 ** (iso_r * big_l)) * b4_pow != (4 ** (iso_r * big_l)) * b3_pow
            ):
                model_scale_ok = False
            if fails(h3_t, n, edges, cl3) != fails(h4_t, n, edges, cl4):
                model_truth_ok = False
        if model_truth_ok:
            zero_pad_truth_ok += 1
        else:
            fails_count += 1
        if model_scale_ok:
            zero_pad_scale_ok += 1
        else:
            fails_count += 1

    # 5. Pure-integer AST hygiene self-audit
    ast_ok = self_ast_audit()
    if not ast_ok:
        fails_count += 1

    if fails_count != 0:
        print(f"ONE_PAW_COMPANION_FAIL fails={fails_count}")
        sys.exit(1)

    print(
        "ONE_PAW_COMPANION_PASS "
        f"iso_classes=1+2+4+11=18 paw_orbit=12(aut=2,iso=1) "
        f"hstar_charpoly=1,-2,-1,1 hstar_4pt_det={four_point_ok}/4 "
        f"hstar_indep={indep_matches}/75 hstar_cliques={clique_matches}/6 "
        f"example_ok=1/1 k1_3to4={k1_check_ok}/64 "
        f"zero_pad_scale={zero_pad_scale_ok}/64 zero_pad_truth={zero_pad_truth_ok}/64 "
        f"ast_clean=1"
    )


if __name__ == "__main__":
    main()
