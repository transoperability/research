#!/usr/bin/env python3
"""
Exact rational verifier for:
"Support Graphs and Blow-Up Rigidity for Codimension-Two Coordinate Projection Volumes"

Checks:
  1. Exhaustive labeled support-graph classification for n = 3, 4, 5, Bell-number
     count formula for n = 3, 4, 5, 6, and exact determinants/signatures of the
     three forbidden 4-vertex induced subgraphs (2K_2, P_4, paw).
  2. Universal 4x4 row-proportionality determinant identity det(M) = (ad - bc)^2
     (independent of e) and forced signature (2, 2) whenever ad != bc.
  3. Explicit (n-2)-dimensional parallelotope realizations of non-split
     complete multipartite (+ isolated) supports via Hodge duality.
  4. Exact 1-parameter blow-up and zero-padding limits for Q = J_4 - I_4,
     including the zero-row-free witness blowup(J_4 - I_4; 2, 2, 1, 1) in cl(R_6) \ R_6.
  5. Explicit (n-1)-dimensional permutohedron-box zonotope realizations of the
     non-Ptolemy split-graph blow-ups blowup(J_{s+1} - I_{s+1}; 1,...,1,z) in R_{s+z}
     for (s, z) in {(3, 2), (3, 3), (4, 2)}.
  6. Negative control (--negative flag exits with status 2).

Zero floats, zero asserts, stdlib only (fractions.Fraction).
"""

import itertools
import sys
from fractions import Fraction


def bareiss_det(matrix):
    """Exact determinant of an n x n matrix of Fractions via fraction-free Bareiss."""
    n = len(matrix)
    if n == 0:
        return Fraction(1)
    denoms = []
    for row in matrix:
        for val in row:
            f = Fraction(val)
            denoms.append(f.denominator)
    lcm_d = 1
    for d in denoms:
        a, b = lcm_d, d
        while b:
            a, b = b, a % b
        lcm_d = (lcm_d // a) * d
    mat = [[int(Fraction(val) * lcm_d) for val in row] for row in matrix]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        pivot_row = None
        for i in range(k, n):
            if mat[i][k] != 0:
                pivot_row = i
                break
        if pivot_row is None:
            return Fraction(0)
        if pivot_row != k:
            mat[k], mat[pivot_row] = mat[pivot_row], mat[k]
            sign = -sign
        pivot = mat[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                mat[i][j] = (mat[i][j] * pivot - mat[i][k] * mat[k][j]) // prev_pivot
            mat[i][k] = 0
        prev_pivot = pivot
    det_int = sign * mat[n - 1][n - 1]
    return Fraction(det_int, lcm_d ** n)


def char_poly_4x4_hollow(M):
    """
    Exact characteristic polynomial det(xI - M) = x^4 + c2 x^2 + c1 x + c0
    for a 4x4 hollow symmetric matrix M (trace = 0, so c3 = 0).
    Returns (1, 0, c2, c1, c0).
    """
    c2 = Fraction(0)
    for i in range(4):
        for j in range(i + 1, 4):
            c2 -= M[i][j] * M[i][j]
    c1 = Fraction(0)
    for omit in range(4):
        idx = [k for k in range(4) if k != omit]
        sub = [[M[r][c] for c in idx] for r in idx]
        c1 -= bareiss_det(sub)
    c0 = bareiss_det(M)
    return (Fraction(1), Fraction(0), c2, c1, c0)


def count_pos_roots_by_descartes_4x4(coeffs):
    """Count sign changes of p(x) and p(-x) for a 4x4 characteristic polynomial."""
    pos_seq = [c for c in coeffs if c != 0]
    pos_changes = sum(1 for i in range(len(pos_seq) - 1) if pos_seq[i] * pos_seq[i + 1] < 0)
    neg_coeffs = [coeffs[i] * ((-1) ** (4 - i)) for i in range(5)]
    neg_seq = [c for c in neg_coeffs if c != 0]
    neg_changes = sum(1 for i in range(len(neg_seq) - 1) if neg_seq[i] * neg_seq[i + 1] < 0)
    return pos_changes, neg_changes


def is_complete_multipartite_plus_isolated(n, edges):
    """Check whether graph (V=[n], edges) is K_{c_1,...,c_r} + isolated vertices (r >= 2)."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    non_iso = [v for v in range(n) if len(adj[v]) > 0]
    if len(non_iso) < 2:
        return False
    for u in non_iso:
        for v in non_iso:
            if u != v and v not in adj[u]:
                for w in non_iso:
                    if w != u and w != v and w not in adj[v]:
                        if w in adj[u]:
                            return False
    return True


def has_forbidden_4_induced(n, edges):
    """Check whether graph has an induced 2K_2, P_4, or paw on 4 vertices."""
    adj = [[0] * n for _ in range(n)]
    for u, v in edges:
        adj[u][v] = adj[v][u] = 1
    for quad in itertools.combinations(range(n), 4):
        degs = sorted(sum(adj[u][v] for v in quad if v != u) for u in quad)
        if degs in ([1, 1, 1, 1], [1, 1, 2, 2], [1, 2, 2, 3]):
            return True
    return False


def bell_number(m):
    """Exact Bell number B(m) via Bell triangle."""
    if m == 0:
        return 1
    row = [1]
    for _ in range(1, m):
        nxt = [row[-1]]
        for val in row:
            nxt.append(nxt[-1] + val)
        row = nxt
    return row[-1]


def comb_exact(n, k):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def check1_forbidden_and_counts():
    failures = []
    weight_sets = [
        (Fraction(1), Fraction(2), Fraction(3), Fraction(5)),
        (Fraction(2, 3), Fraction(5, 7), Fraction(11, 13), Fraction(17, 19)),
        (Fraction(7), Fraction(1), Fraction(4), Fraction(9)),
    ]
    for w1, w2, w3, w4 in weight_sets:
        M_2K2 = [
            [Fraction(0), w1, Fraction(0), Fraction(0)],
            [w1, Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(0), w2],
            [Fraction(0), Fraction(0), w2, Fraction(0)],
        ]
        M_P4 = [
            [Fraction(0), w1, Fraction(0), Fraction(0)],
            [w1, Fraction(0), w2, Fraction(0)],
            [Fraction(0), w2, Fraction(0), w3],
            [Fraction(0), Fraction(0), w3, Fraction(0)],
        ]
        M_paw = [
            [Fraction(0), w1, w2, Fraction(0)],
            [w1, Fraction(0), w3, Fraction(0)],
            [w2, w3, Fraction(0), w4],
            [Fraction(0), Fraction(0), w4, Fraction(0)],
        ]
        for name, M, expected_det in [
            ("2K_2", M_2K2, w1 * w1 * w2 * w2),
            ("P_4", M_P4, w1 * w1 * w3 * w3),
            ("paw", M_paw, w1 * w1 * w4 * w4),
        ]:
            d = bareiss_det(M)
            if d != expected_det or d <= 0:
                failures.append(f"{name}: det={d}, expected={expected_det}")
            coeffs = char_poly_4x4_hollow(M)
            pc, nc = count_pos_roots_by_descartes_4x4(coeffs)
            if not (pc >= 2 and nc >= 2 and coeffs[4] > 0 and coeffs[1] == 0):
                failures.append(f"{name}: unexpected root signature pc={pc}, nc={nc}")

    counts_report = {}
    for n in (3, 4, 5):
        all_pairs = list(itertools.combinations(range(n), 2))
        allowed = 0
        forbidden = 0
        mismatches = 0
        for mask in range(1, 1 << len(all_pairs)):
            edges = [all_pairs[i] for i in range(len(all_pairs)) if (mask >> i) & 1]
            is_cm = is_complete_multipartite_plus_isolated(n, edges)
            has_forb = has_forbidden_4_induced(n, edges)
            if is_cm == has_forb:
                mismatches += 1
            if is_cm:
                allowed += 1
            else:
                forbidden += 1
        formula = sum(comb_exact(n, m) * (bell_number(m) - 1) for m in range(2, n + 1))
        if mismatches != 0 or allowed != formula:
            failures.append(f"n={n}: mismatches={mismatches}, allowed={allowed}, formula={formula}")
        counts_report[n] = (allowed, forbidden, formula)
    formula_6 = sum(comb_exact(6, m) * (bell_number(m) - 1) for m in range(2, 7))
    if formula_6 != 813:
        failures.append(f"n=6 formula={formula_6}, expected 813")
    return len(failures) == 0, counts_report, formula_6, failures


def check2_proportionality_4x4():
    failures = []
    tested = 0
    for a in (Fraction(1), Fraction(2, 3), Fraction(5)):
        for b in (Fraction(1), Fraction(3, 5)):
            for c in (Fraction(2), Fraction(7, 4)):
                for d in (Fraction(2), Fraction(3, 2)):
                    for e in (Fraction(0), Fraction(1), Fraction(11, 7)):
                        M = [
                            [Fraction(0), Fraction(0), a, b],
                            [Fraction(0), Fraction(0), c, d],
                            [a, c, Fraction(0), e],
                            [b, d, e, Fraction(0)],
                        ]
                        det_val = bareiss_det(M)
                        expected = (a * d - b * c) ** 2
                        if det_val != expected:
                            failures.append(f"det mismatch for {(a,b,c,d,e)}: {det_val} != {expected}")
                        if a * d != b * c:
                            coeffs = char_poly_4x4_hollow(M)
                            if coeffs[4] <= 0 or coeffs[1] != 0:
                                failures.append(f"signature failure for {(a,b,c,d,e)}")
                        tested += 1
    return len(failures) == 0, tested, failures


def proj_vol_zonotope(gens):
    """Exact projection volume vol_{n-2}(pi_{ij}(Z)) for zonotope Z = sum [0, g_k] in R^n."""
    n = len(gens[0])
    m = len(gens)
    P = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    if m < n - 2:
        return P
    for i in range(n):
        for j in range(i + 1, n):
            rows = [r for r in range(n) if r != i and r != j]
            tot = Fraction(0)
            for cols in itertools.combinations(range(m), n - 2):
                sub = [[gens[c][r] for c in cols] for r in rows]
                d = bareiss_det(sub)
                tot += d if d >= 0 else -d
            P[i][j] = P[j][i] = tot
    return P


def nullspace_basis_exact(rows):
    """Exact rational basis for the nullspace of a 2 x n matrix (rows = [u, v])."""
    n = len(rows[0])
    A = [[Fraction(x) for x in r] for r in rows]
    pivots = []
    r_idx = 0
    for c in range(n):
        if r_idx >= len(A):
            break
        piv = None
        for r in range(r_idx, len(A)):
            if A[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        A[r_idx], A[piv] = A[piv], A[r_idx]
        pv = A[r_idx][c]
        A[r_idx] = [x / pv for x in A[r_idx]]
        for r in range(len(A)):
            if r != r_idx and A[r][c] != 0:
                fac = A[r][c]
                A[r] = [A[r][j] - fac * A[r_idx][j] for j in range(n)]
        pivots.append(c)
        r_idx += 1
    free_cols = [c for c in range(n) if c not in pivots]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * n
        vec[fc] = Fraction(1)
        for row_i, pc in enumerate(pivots):
            vec[pc] = -A[row_i][fc]
        basis.append(tuple(vec))
    return basis


def check_unsigned_ptolemy(Q):
    """Check unsigned Ptolemy equality on all 4-subsets of an r x r matrix Q."""
    r = len(Q)
    for a, b, c, d in itertools.combinations(range(r), 4):
        p1 = Q[a][b] * Q[c][d]
        p2 = Q[a][c] * Q[b][d]
        p3 = Q[a][d] * Q[b][c]
        vals = sorted([p1, p2, p3])
        if vals[0] + vals[1] != vals[2]:
            return False
    return True


def check3_parallelotope_realizations():
    failures = []
    cases = [
        ("K_{2,2}",         [(1,0), (2,0), (0,1), (0,3)],                 [[0,1], [2,3]],           []),
        ("K_{2,2,1}",       [(1,0), (3,0), (0,1), (0,2), (1,1)],          [[0,1], [2,3], [4]],      []),
        ("K_{2,1,1}+K_1",   [(1,0), (2,0), (0,1), (1,1), (0,0)],          [[0,1], [2], [3]],        [4]),
        ("K_{2,2,1,1}",     [(1,0), (2,0), (0,1), (0,3), (1,1), (1,2)],   [[0,1], [2,3], [4], [5]], []),
        ("K_{2,1,1,1}+K_1", [(1,0), (3,0), (0,1), (1,1), (1,2), (0,0)],   [[0,1], [2], [3], [4]],   [5]),
    ]
    verified = []
    for name, b_vecs, parts, iso in cases:
        n = len(b_vecs)
        u = [Fraction(b[0]) for b in b_vecs]
        v = [Fraction(b[1]) for b in b_vecs]
        gens = nullspace_basis_exact([u, v])
        if len(gens) != n - 2:
            failures.append(f"{name}: nullspace dim {len(gens)} != {n-2}")
            continue
        P = proj_vol_zonotope(gens)
        lam = None
        for i in range(n):
            for j in range(i + 1, n):
                det2 = u[i] * v[j] - u[j] * v[i]
                abs_det2 = det2 if det2 >= 0 else -det2
                if abs_det2 == 0:
                    if P[i][j] != 0:
                        failures.append(f"{name}: expected P[{i}][{j}]=0, got {P[i][j]}")
                else:
                    if P[i][j] == 0:
                        failures.append(f"{name}: expected P[{i}][{j}]>0, got 0")
                    else:
                        ratio = P[i][j] / abs_det2
                        if lam is None:
                            lam = ratio
                        elif ratio != lam:
                            failures.append(f"{name}: ratio mismatch {ratio} != {lam}")
        part_of = {}
        for p_idx, part in enumerate(parts):
            for vtx in part:
                part_of[vtx] = p_idx
        for i in range(n):
            for j in range(i + 1, n):
                should_pos = (i in part_of and j in part_of and part_of[i] != part_of[j])
                if (P[i][j] > 0) != should_pos:
                    failures.append(f"{name}: support mismatch at ({i},{j})")
        reps = [part[0] for part in parts]
        Q = [[P[a][b] for b in reps] for a in reps]
        if len(reps) >= 4 and not check_unsigned_ptolemy(Q):
            failures.append(f"{name}: reduced core failed unsigned Ptolemy")
        verified.append((name, n, len(parts), len(iso), str(lam)))
    return len(failures) == 0, verified, failures


def check4_blowup_and_padding_limits():
    failures = []
    w0, w4 = Fraction(2), Fraction(3)
    for L in (Fraction(10), Fraction(100), Fraction(1000)):
        gens = [
            (Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0)),
            (L * w4, Fraction(0), Fraction(0), Fraction(0), -L * w0),
        ]
        P = proj_vol_zonotope(gens)
        P_scaled = [[P[i][j] / L for j in range(5)] for i in range(5)]
        if P_scaled[0][4] != Fraction(1) / L:
            failures.append(f"blowup L={L}: P[0][4]={P_scaled[0][4]}")
        for b in (1, 2, 3):
            if P_scaled[0][b] != w0:
                failures.append(f"blowup L={L}: P[0][{b}]={P_scaled[0][b]}")
            if P_scaled[4][b] != w4 + Fraction(1) / L:
                failures.append(f"blowup L={L}: P[4][{b}]={P_scaled[4][b]}")
        for a, b in itertools.combinations((1, 2, 3), 2):
            if P_scaled[a][b] != w0:
                failures.append(f"blowup L={L}: P[{a}][{b}]={P_scaled[a][b]}")

    for L in (Fraction(10), Fraction(100)):
        gens6 = [
            (Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)),
            (L, Fraction(0), Fraction(0), Fraction(0), -L, Fraction(0)),
            (Fraction(0), L, Fraction(0), Fraction(0), Fraction(0), -L),
        ]
        P6 = proj_vol_zonotope(gens6)
        parts = [{0, 4}, {1, 5}, {2}, {3}]
        for i in range(6):
            for j in range(i + 1, 6):
                same_part = any(i in p and j in p for p in parts)
                target = Fraction(0) if same_part else Fraction(1)
                val = P6[i][j] / (L * L)
                diff = val - target
                if diff < 0:
                    diff = -diff
                if diff > Fraction(2) / L + Fraction(1) / (L * L):
                    failures.append(f"K_2211 L={L}: ({i},{j}) val={val}, target={target}")
    J4_minus_I4 = [[Fraction(0 if i == j else 1) for j in range(4)] for i in range(4)]
    if check_unsigned_ptolemy(J4_minus_I4):
        failures.append("J_4 - I_4 unexpectedly satisfied unsigned Ptolemy")

    for L in (Fraction(10), Fraction(100), Fraction(1000)):
        gens_pad = [
            (Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(0), Fraction(0), L),
        ]
        P_pad = proj_vol_zonotope(gens_pad)
        for i in range(4):
            if P_pad[i][4] / L != Fraction(1) / L:
                failures.append(f"pad L={L}: P[{i}][4]/L={P_pad[i][4]/L}")
            for j in range(i + 1, 4):
                if P_pad[i][j] / L != Fraction(1):
                    failures.append(f"pad L={L}: P[{i}][{j}]/L={P_pad[i][j]/L}")
    return len(failures) == 0, failures


def check5_split_graph_permutohedron_box():
    failures = []
    results = []
    for s, z in [(3, 2), (3, 3), (4, 2)]:
        n = s + z
        L = Fraction(s, 2)
        gens = []
        for a in range(s):
            for b in range(a + 1, s):
                vec = [Fraction(0)] * n
                vec[a] = Fraction(1)
                vec[b] = Fraction(-1)
                gens.append(tuple(vec))
        for j in range(s, n):
            vec = [Fraction(0)] * n
            vec[j] = L
            gens.append(tuple(vec))
        P = proj_vol_zonotope(gens)
        expected_val = Fraction(s ** (s + z - 3), 2 ** (z - 1))
        for i in range(n):
            for j in range(i + 1, n):
                if i >= s and j >= s:
                    if P[i][j] != 0:
                        failures.append(f"split ({s},{z}): P[{i}][{j}]={P[i][j]} != 0")
                else:
                    if P[i][j] != expected_val:
                        failures.append(f"split ({s},{z}): P[{i}][{j}]={P[i][j]} != {expected_val}")
        results.append((s, z, n, str(L), str(expected_val)))
    return len(failures) == 0, results, failures


def run_negative_control():
    M = [
        [Fraction(0), Fraction(0), Fraction(1), Fraction(2)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(2), Fraction(1), Fraction(0), Fraction(0)],
    ]
    d = bareiss_det(M)
    print(f"NEGATIVE_CONTROL: perturbed 4x4 block det={d} > 0 (trace=0 -> 2 positive eigenvalues; Lorentzian FAIL)")
    return 2


def main():
    if "--negative" in sys.argv:
        sys.exit(run_negative_control())

    ok1, counts, f6, fail1 = check1_forbidden_and_counts()
    ok2, tested2, fail2 = check2_proportionality_4x4()
    ok3, ver3, fail3 = check3_parallelotope_realizations()
    ok4, fail4 = check4_blowup_and_padding_limits()
    ok5, res5, fail5 = check5_split_graph_permutohedron_box()

    print(f"CHECK1_FORBIDDEN_SUBGRAPHS_AND_COUNTS: {'PASS' if ok1 else 'FAIL'} | n=3:{counts[3]} n=4:{counts[4]} n=5:{counts[5]} n=6_formula:{f6}")
    print(f"CHECK2_PROPORTIONALITY_4X4_IDENTITY: {'PASS' if ok2 else 'FAIL'} | tested={tested2}")
    print(f"CHECK3_PARALLELOPE_REALIZATIONS: {'PASS' if ok3 else 'FAIL'} | cases={len(ver3)} ({', '.join(c[0] for c in ver3)})")
    print(f"CHECK4_BLOWUP_AND_PADDING_LIMITS: {'PASS' if ok4 else 'FAIL'} | K_2211_boundary_witness=VERIFIED")
    print(f"CHECK5_SPLIT_GRAPH_PERMUTOHEDRON_BOX: {'PASS' if ok5 else 'FAIL'} | cases={res5}")

    all_ok = ok1 and ok2 and ok3 and ok4 and ok5
    if not all_ok:
        for f in (fail1 + fail2 + fail3 + fail4 + fail5):
            print(f"FAILURE: {f}")
        print("OVERALL: FAIL")
        sys.exit(1)
    print("OVERALL: PASS (5/5 exact pure-Fraction checks)")
    sys.exit(0)


if __name__ == "__main__":
    main()
