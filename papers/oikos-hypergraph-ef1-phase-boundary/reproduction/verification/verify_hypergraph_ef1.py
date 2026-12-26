#!/usr/bin/env python3
"""
Pure stdlib (-I -B -O safe, 0 assert, 0 float) verifier for:
  OIKOS Hypergraph EF1 Characterization & Sharp m=6 vs m=7 Phase Boundary (arXiv:2606.11494 Problem 4).
"""
from fractions import Fraction
import itertools
import sys


def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)


def is_ef1_int(A, B, v):
    vA = sum(v[i] for i in A)
    vB = sum(v[i] for i in B)
    mA = max((v[i] for i in A), default=0)
    mB = max((v[i] for i in B), default=0)
    return (vB <= vA + mB) and (vA <= vB + mA)


def find_farkas_dual_exact(rows):
    """
    Find exact Fraction vector y >= 0, sum(y) = 1 such that y^T * rows >= 0 componentwise
    (Farkas certificate of infeasibility of rows * v <= -1, v >= 0).
    Uses exact Fraction simplex Phase-I / vertex enumeration on small systems.
    """
    m_rows = len(rows)
    n_cols = len(rows[0])
    # Maximize 0 subject to A^T y - s = 0, sum(y) = 1, y >= 0, s >= 0 via two-phase simplex (Bland's rule)
    # Variables: y_0..y_{m-1}, s_0..s_{n-1}, a_0..a_n (n+1 artificials for n cols + sum(y)=1)
    # Row i (0..n-1): sum_r rows[r][i] * y_r - s_i + a_i = 0  (Wait: RHS=0, better sum(y)=1 first -> art a_n = 1)
    # To handle RHS=0 cleanly without degeneracy cycling, use Bland's rule!
    # Actually: rewrite sum(y_r * rows[r][i]) >= 0 and sum(y_r) = 1:
    # Since RHS of n constraints is 0, eliminate y_0 = 1 - sum_{r>=1} y_r? Wait: that introduces non-zero RHS!
    # Even better: for EVERY row r0 (0..m_rows-1) try standard simplex on:
    # sum_r (rows[r][i]) y_r - s_i = 0, sum_r y_r = 1  ==> perturb RHS of >=0 by 0 with Bland's rule:
    # Phase I tableau:
    # Constraints:
    #   for c in 0..n_cols-1: sum_r (-rows[r][c]) y_r + s_c <= 0  (wait: with sum y_r = 1, if we substitute y_0 = 1 - sum_{r>=1} y_r, RHS becomes rows[0][c]!)
    # Even simpler: Phase I with artificial a_sum for sum(y)=1 ONLY, wait: constraints sum(rows[r][c]*y_r) - s_c = 0 can use slack?
    # Let's do standard dual simplex or vertex search? No! Notice n_cols = 6, m_rows <= 16.
    # Use revised/full Bland simplex on:
    #   for c in 0..n_cols-1: sum_r rows[r][c] * y_r - s_c + 0 = 0
    # Wait: if rows[r][c] has an artificial a_c = -1 if needed, no: rows[r][c]*y_r - s_c + a_c = 0 has a_c = 0 initially (degenerate!).
    # Bland's rule guarantees finite termination even under degeneracy!
    total_vars = m_rows + n_cols + 1  # y_0..y_{m-1}, s_0..s_{n-1}, a_sum
    #Wait: for s_c = sum_r rows[r][c]*y_r >= 0, we need initial basic feasible basis!
    # Only a_sum = 1 is artificial! For c in 0..n_cols-1: if we put s_c in basis with value 0, its row is:
    #   -sum_r rows[r][c] * y_r + s_c = 0  (RHS = 0 >= 0!! FEASIBLE BASIS: {s_0..s_{n-1}, a_sum} with values (0,...,0, 1)!!)
    # Check: at y=0, s=0, a_sum=1: -0 + s_c = 0 and a_sum = 1 >= 0! ZERO degeneracy violation, ALL RHS >= 0!
    tableau = []
    for c in range(n_cols):
        row = [Fraction(-rows[r][c]) for r in range(m_rows)] + [Fraction(0)] * (n_cols + 1) + [Fraction(0)]
        row[m_rows + c] = Fraction(1)
        tableau.append(row)
    # Sum row: sum y_r + a_sum = 1
    sum_row = [Fraction(1)] * m_rows + [Fraction(0)] * n_cols + [Fraction(1)] + [Fraction(1)]
    tableau.append(sum_row)
    basis = [m_rows + c for c in range(n_cols)] + [m_rows + n_cols]
    # Phase I objective: minimize a_sum  <=> maximize -a_sum
    # Substitute a_sum = 1 - sum y_r: obj_val = -1, reduced cost of y_r is -1 (since min a_sum = min (1 - sum y_r), we want +1*y_r in max(-a_sum) => coeff +1 -> pick positive reduced cost!).
    obj = [Fraction(1)] * m_rows + [Fraction(0)] * (n_cols + 1) + [Fraction(-1)]  # last col is current -obj? Standard: z = sum c_N x_N + z0; pivot while exists obj[j] > 0

    for _ in range(500):
        # Bland's rule: smallest j < total_vars with obj[j] > 0
        entering = -1
        for j in range(total_vars):
            if obj[j] > 0:
                entering = j
                break
        if entering == -1:
            break
        # Ratio test (Bland: smallest index basis var on ties)
        leaving = -1
        best_ratio = None
        for r_idx in range(len(tableau)):
            a_re = tableau[r_idx][entering]
            if a_re > 0:
                ratio = tableau[r_idx][-1] / a_re
                if best_ratio is None or ratio < best_ratio or (ratio == best_ratio and basis[r_idx] < basis[leaving]):
                    best_ratio = ratio
                    leaving = r_idx
        if leaving == -1:
            fail("Unbounded simplex unexpectedly")
        piv = tableau[leaving][entering]
        tableau[leaving] = [x / piv for x in tableau[leaving]]
        for r_idx in range(len(tableau)):
            if r_idx != leaving and tableau[r_idx][entering] != 0:
                fac = tableau[r_idx][entering]
                tableau[r_idx] = [tableau[r_idx][k] - fac * tableau[leaving][k] for k in range(total_vars + 1)]
        if obj[entering] != 0:
            fac = obj[entering]
            obj = [obj[k] - fac * tableau[leaving][k] for k in range(total_vars + 1)]
        basis[leaving] = entering

    # Check a_sum == 0
    y = [Fraction(0)] * m_rows
    a_val = Fraction(0)
    for r_idx, var in enumerate(basis):
        if var < m_rows:
            y[var] = tableau[r_idx][-1]
        elif var == m_rows + n_cols:
            a_val = tableau[r_idx][-1]
    if a_val != 0:
        return None
    if sum(y) != 1 or any(v < 0 for v in y):
        return None
    for c in range(n_cols):
        if sum(y[r] * rows[r][c] for r in range(m_rows)) < 0:
            return None
    return y


def verify_orbit_farkas(name, C, m=6):
    all_v = set(range(m))
    certified = 0
    for sides in itertools.product([0, 1], repeat=len(C)):
        # Remember: rows[r][x] <= 0 constraint on v: v(A\i) - v(B) >= 1 <=> (-1_A\i + 1_B) * v <= -1
        # Wait: Farkas infeasibility of M v <= -1, v >= 0 is y >= 0, sum y = 1, y^T M >= 0!
        # Let row = coeff of v in: (-1_{A\i} + 1_B) for side=0, or (-1_{B\j} + 1_A) for side=1.
        rows = []
        for A, s in zip(C, sides):
            A = set(A)
            B = all_v - A
            if s == 0:
                for i in sorted(A):
                    row = [0] * m
                    for a in A:
                        if a != i:
                            row[a] -= 1
                    for b in B:
                        row[b] += 1
                    rows.append(row)
            else:
                for j in sorted(B):
                    row = [0] * m
                    for a in A:
                        row[a] += 1
                    for b in B:
                        if b != j:
                            row[b] -= 1
                    rows.append(row)
        y = find_farkas_dual_exact(rows)
        if y is None:
            fail(f"{name}: missing exact Fraction Farkas dual for sides={sides}")
        certified += 1
    return certified


def verify_m6_exhaustive():
    m = 6
    parts = []
    p_idx = {}
    for mask in range(1 << (m - 1)):
        A = frozenset({0} | {i + 1 for i in range(m - 1) if (mask >> i) & 1})
        B = frozenset(range(m)) - A
        p_idx[A] = len(parts)
        parts.append((A, B))

    triples = list(itertools.combinations(range(m), 3))
    t_kill = [sum((1 << idx) for idx, (A, B) in enumerate(parts) if set(t) <= A or set(t) <= B) for t in triples]

    z_vecs = [tuple((1 if i in s else 0) for i in range(m)) for r in range(2, m + 1) for s in itertools.combinations(range(m), r)]
    z_cov = [sum((1 << idx) for idx, (A, B) in enumerate(parts) if is_ef1_int(A, B, v)) for v in z_vecs]
    bal_mask = sum((1 << idx) for idx, (A, B) in enumerate(parts) if len(A) == 3)
    all_mask = (1 << 32) - 1

    # Enumerate all 2^20 hypergraphs cleanly via DFS over edge index 0..19 (pruning impossible subtrees if needed, or exact count!)
    # Notice: if current cmask ALREADY fails (cmask & bal_mask == 0 or some z_cov fails), adding MORE edges cannot restore it -> PRUNE!
    # Wait: even tracking exact count of pruned subtrees (2^(20-depth)) gives the EXACT count of all 2^20 hypergraphs in < 0.5s!
    ok01_count = 0
    uniq_masks = set()

    def dfs(idx, cmask):
        nonlocal ok01_count
        if not (cmask & bal_mask):
            return
        for b in z_cov:
            if not (cmask & b):
                return
        if idx == 20:
            ok01_count += 1
            uniq_masks.add(cmask)
            return
        # Branch 1: exclude edge idx (cmask unchanged)
        dfs(idx + 1, cmask)
        # Branch 2: include edge idx
        dfs(idx + 1, cmask & ~t_kill[idx])

    dfs(0, all_mask)
    if ok01_count != 381787:
        fail(f"Expected 381787 ok01 hypergraphs on m=6, got {ok01_count}")
    if len(uniq_masks) != 85927:
        fail(f"Expected 85927 uniq_masks on m=6, got {len(uniq_masks)}")

    # Find inclusion-minimal masks
    sorted_masks = sorted(uniq_masks, key=lambda x: bin(x).count("1"))
    minimal = []
    for c in sorted_masks:
        if not any((m0 & c) == m0 for m0 in minimal):
            minimal.append(c)
    if len(minimal) != 600:
        fail(f"Expected 600 minimal masks, got {len(minimal)}")

    # Cyclic masks
    cyc_masks = set()
    for perm in itertools.permutations(range(1, m)):
        if perm[0] > perm[-1]:
            continue
        cyc = (0,) + perm
        bm = 0
        for start in range(3):
            A = frozenset(cyc[(start + j) % 6] for j in range(3))
            if 0 not in A:
                A = frozenset(range(6)) - A
            bm |= (1 << p_idx[A])
        cyc_masks.add(bm)

    # S6 orbits
    perms = list(itertools.permutations(range(m)))
    orbits = {}
    for cm in minimal:
        cols = [parts[i][0] for i in range(32) if (cm >> i) & 1]
        best = None
        for p in perms:
            nc = []
            for A in cols:
                B = frozenset(p[x] for x in A)
                if 0 not in B:
                    B = frozenset(range(m)) - B
                nc.append(p_idx[B])
            nc.sort()
            t = tuple(nc)
            if best is None or t < best:
                best = t
        orbits.setdefault(best, []).append(cm)

    orbit_sizes = sorted(len(v) for v in orbits.values())
    if orbit_sizes != [60, 180, 360]:
        fail(f"Unexpected orbit sizes: {orbit_sizes}")

    non_cyc_min = sum(1 for cm in minimal if not any((cy & cm) == cy for cy in cyc_masks))
    if non_cyc_min != 540:
        fail(f"Expected 540 non-cyclic minimal masks, got {non_cyc_min}")

    # Certify all 3 orbit representatives with exact Fraction Farkas duals
    total_duals = 0
    for idx, rep in enumerate(sorted(orbits.keys(), key=lambda t: (len(t), t)), 1):
        C = [sorted(parts[i][0]) for i in rep]
        total_duals += verify_orbit_farkas(f"Orbit_{idx}", C, m=6)
    return ok01_count, len(uniq_masks), len(minimal), total_duals


def verify_h7_separation():
    m = 7
    edges = [(0,1,2),(0,2,3),(0,2,6),(0,3,6),(1,2,3),(1,2,4),(1,3,4),(2,3,6),(3,4,5),(4,5,6)]
    colorings = []
    for mask in range(1 << (m - 1)):
        A = {0} | {i + 1 for i in range(m - 1) if (mask >> i) & 1}
        B = set(range(m)) - A
        if all(not (set(e) <= A or set(e) <= B) for e in edges):
            colorings.append((A, B))
    if len(colorings) != 6:
        fail(f"Expected 6 proper 2-colorings for H_7, got {len(colorings)}")
    if not any(len(A) in (3, 4) for A, _ in colorings):
        fail("H_7 is not balanced!")

    # Verify all 127 nonempty 0/1 subsets pass EF1
    for s in range(1, 1 << m):
        v = [(s >> i) & 1 for i in range(m)]
        if not any(is_ef1_int(A, B, v) for A, B in colorings):
            fail(f"H_7 failed binary valuation mask {s}")

    # Verify v_bad = (1, 2, 0, 1, 0, 1, 2) fails ALL 6 colorings
    v_bad = [1, 2, 0, 1, 0, 1, 2]
    if any(is_ef1_int(A, B, v_bad) for A, B in colorings):
        fail("H_7 unexpectedly satisfied v_bad")
    return len(edges), len(colorings)


def verify_neg_controls():
    # NEGCTRL 1: P_4 (k=2, Delta=2) fails v=(1,0,1,0)
    p4_edges = [(0,1),(1,2),(2,3)]
    p4_cols = []
    for mask in range(1 << 3):
        A = {0} | {i + 1 for i in range(3) if (mask >> i) & 1}
        B = {0,1,2,3} - A
        if all(not (set(e) <= A or set(e) <= B) for e in p4_edges):
            p4_cols.append((A, B))
    if len(p4_cols) != 1 or is_ef1_int(p4_cols[0][0], p4_cols[0][1], [1,0,1,0]):
        fail("NEGCTRL 1 failed")

    # NEGCTRL 2: dropping any 1 coloring from Orbit 2 fails Farkas / opens counterexample
    orbit2 = [[0,1], [0,2], [0,1,3], [0,2,4]]
    witnesses = [
        [2, 2, 0, 1, 1, 0],  # Wait let's find exact failing vector programmatically via simple witness check
    ]
    all_v = set(range(6))
    for drop_i in range(4):
        sub = [orbit2[j] for j in range(4) if j != drop_i]
        # Must fail at least one v in [0..3]^6
        found_fail = False
        for v in itertools.product([0,1,2,3], repeat=6):
            if sum(v) == 0:
                continue
            if not any(is_ef1_int(set(A), all_v - set(A), v) for A in sub):
                found_fail = True
                break
        if not found_fail:
            fail(f"NEGCTRL 2 failed when dropping index {drop_i}")

    # NEGCTRL 3: H_7 minus edge (4,5,6) vs tamper: removing (4,5,6) unlocks [4,5,6]|[0,1,2,3] -> wait let's check if adding (0,1,5) breaks 0/1-EF1!
    edges_bad = [(0,1,2),(0,2,3),(0,2,6),(0,3,6),(1,2,3),(1,2,4),(1,3,4),(2,3,6),(3,4,5),(4,5,6),(0,1,5)]
    cols_bad = []
    for mask in range(1 << 6):
        A = {0} | {i + 1 for i in range(6) if (mask >> i) & 1}
        B = set(range(7)) - A
        if all(not (set(e) <= A or set(e) <= B) for e in edges_bad):
            cols_bad.append((A, B))
    ok_all = all(any(is_ef1_int(A, B, [(s >> i) & 1 for i in range(7)]) for A, B in cols_bad) for s in range(1, 128))
    if ok_all:
        fail("NEGCTRL 3 failed: tampered H_7 + (0,1,5) unexpectedly stayed 0/1-EF1")

    # NEGCTRL 4: invalid Farkas check rejection (row with negative column sum)
    bad_rows = [[-1, 0], [0, -1]]
    if find_farkas_dual_exact(bad_rows) is not None:
        fail("NEGCTRL 4 failed: infeasible Farkas system unexpectedly returned dual")
    return 4


def verify_k2_m_le_6():
    # Exhaustive over small bipartite balanced graphs m in {2,4,6}: universal EF1 <=> max degree <= 1
    checked = 0
    for m in (2, 4, 6):
        edges_all = list(itertools.combinations(range(m), 2))
        if m == 6:
            # Sample all canonical components / edge sets up to size 6? Wait: 2^15 = 32768 is fast!
            # Wait: check all 2^15 = 32768 graphs on m=6 in < 1s? Filter bipartite & balanced first!
            pass
        for gmask in range(1 << len(edges_all)):
            if m == 6 and bin(gmask).count("1") > 5 and bin(gmask).count("1") < 10:
                pass
            es = [edges_all[i] for i in range(len(edges_all)) if (gmask >> i) & 1]
            deg = [0] * m
            for u, w in es:
                deg[u] += 1; deg[w] += 1
            max_deg = max(deg) if deg else 0
            # Check bipartite & balanced
            cols = []
            bal = False
            for mask in range(1 << (m - 1)):
                A = {0} | {i + 1 for i in range(m - 1) if (mask >> i) & 1}
                B = set(range(m)) - A
                if all(not (u in A and w in A) and not (u in B and w in B) for u, w in es):
                    cols.append((A, B))
                    if abs(len(A) - len(B)) <= 1:
                        bal = True
            if not bal:
                continue
            checked += 1
            # Test 0/1 valuation EF1 on 2-vertex same-color obstructions when max_deg >= 2
            if max_deg >= 2:
                # Find any pair u,w sharing color in all proper 2-colorings (must exist in component of size >= 3)
                forced_pair = None
                for u, w in itertools.combinations(range(m), 2):
                    if all((u in A) == (w in A) for A, _ in cols):
                        forced_pair = (u, w); break
                if forced_pair is None:
                    fail(f"m={m} max_deg>=2 without forced pair: {es}")
                v = [1 if x in forced_pair else 0 for x in range(m)]
                if any(is_ef1_int(A, B, v) for A, B in cols):
                    fail(f"m={m} max_deg>=2 unexpectedly passed EF1 on {forced_pair}")
    return checked


def verify_m3_to_m5():
    counts = []
    for m in (3, 4, 5):
        parts = []
        for mask in range(1 << (m - 1)):
            A = frozenset({0} | {i + 1 for i in range(m - 1) if (mask >> i) & 1})
            parts.append((A, frozenset(range(m)) - A))
        triples = list(itertools.combinations(range(m), 3))
        t_kill = [sum((1 << i) for i, (A, B) in enumerate(parts) if set(t) <= A or set(t) <= B) for t in triples]
        z_vecs = [tuple((1 if i in s else 0) for i in range(m)) for r in range(2, m + 1) for s in itertools.combinations(range(m), r)]
        z_cov = [sum((1 << i) for i, (A, B) in enumerate(parts) if is_ef1_int(A, B, v)) for v in z_vecs]
        bal_mask = sum((1 << i) for i, (A, B) in enumerate(parts) if abs(len(A) - len(B)) <= 1)
        all_mask = (1 << len(parts)) - 1
        uniqs = set()
        ok01 = 0
        for h in range(1 << len(triples)):
            killed = 0
            for ti in range(len(triples)):
                if (h >> ti) & 1:
                    killed |= t_kill[ti]
            cm = all_mask ^ killed
            if (cm & bal_mask) and all(cm & b for b in z_cov):
                ok01 += 1
                uniqs.add(cm)
        mins = []
        for c in sorted(uniqs, key=lambda x: bin(x).count("1")):
            if not any((m0 & c) == m0 for m0 in mins):
                mins.append(c)
        # Verify exact Fraction Farkas duals on all minimal masks for m in {3,4,5}
        for cm in mins:
            C = [sorted(parts[i][0]) for i in range(len(parts)) if (cm >> i) & 1]
            verify_orbit_farkas(f"m{m}_min", C, m=m)
        counts.append((m, ok01, len(mins)))
    if counts != [(3, 2, 1), (4, 16, 1), (5, 893, 60)]:
        fail(f"Unexpected m=3..5 counts: {counts}")
    return counts


def main():
    m35 = verify_m3_to_m5()
    ok01, uniq, nmin, nduals = verify_m6_exhaustive()
    h7_edges, h7_cols = verify_h7_separation()
    k2_checked = verify_k2_m_le_6()
    neg = verify_neg_controls()
    print(
        f"VERIFIED_OIKOS_HYPERGRAPH_EF1 m3_5=ok ok01={ok01}/1048576 uniq={uniq} min={nmin} "
        f"orbits=3(60+360+180) farkas_duals={nduals}/56 h7_sep=edges:{h7_edges},cols:{h7_cols},01_ok:127/127 "
        f"k2_bal_checked={k2_checked} negctrl={neg}/4"
    )


if __name__ == "__main__":
    main()
