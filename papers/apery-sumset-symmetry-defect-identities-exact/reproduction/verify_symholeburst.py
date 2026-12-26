#!/usr/bin/env python3
"""
Exact integer and rational verifier for:
  Apery-Sumset Symmetry-Defect Identities, Exact Characterization of Symmetric
  and Pseudo-Symmetric Numerical Semigroups, and the Realizable One-Step
  Hole-Burst Ceiling on Positive Syzygy Boxes (Version 1.0.2).

Pure Python standard-library verifier (fractions, sys only):
  - Zero floating-point arithmetic
  - Zero assert statements (safe under python3 -I -S -B and -I -S -B -O)
  - Strict CLI flag guard: unknown flags exit with status code 2
  - Negative control (--negative) exits with status code 2
"""

from fractions import Fraction
import sys


def gcd_int(x, y):
    while y:
        x, y = y, x % y
    return x


def compute_apery_table(a, m):
    """Exact residue-indexed Apery table Ap(a, m)[r] for r in 0..m-1."""
    inf = 10**18
    dist = [inf] * m
    dist[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(m):
            dr = dist[r]
            if dr == inf:
                continue
            for x in a:
                nr = (r + x) % m
                nd = dr + x
                if nd < dist[nr]:
                    dist[nr] = nd
                    changed = True
    return dist


def semigroup_invariants(a):
    """Return (gF, genus, gaps, defect_set, pf_set, in_S)."""
    ap0 = compute_apery_table(a, a[0])
    gF = max(ap0) - a[0]

    def in_S(n):
        if n < 0:
            return False
        return n >= ap0[n % a[0]]

    gaps = [x for x in range(1, gF + 1) if not in_S(x)]
    genus = len(gaps)
    defect_set = {x for x in gaps if not in_S(gF - x)}
    pf_set = {x for x in gaps if all(in_S(x + ai) for ai in a)}
    return gF, genus, gaps, defect_set, pf_set, in_S


def apery_sumset_multiplicity(apk, D):
    """Exact count |{(w, u) in Ap(a, m)^2 : w + u = D}|."""
    apset = set(apk)
    return sum(1 for w in apk if (D - w) in apset)


def box_holes_exact(a, V, in_S):
    """Exact sorted list of holes H_V(a) = P_V(a) \\ S_V(a)."""
    sig1 = sum(a)
    delta = sum(ai * (vi - 1) for ai, vi in zip(a, V))
    mask = 1
    for ai, vi in zip(a, V):
        nm = 0
        for c in range(vi):
            nm |= (mask << (c * ai))
        mask = nm
    holes = []
    for m in range(delta + 1):
        if in_S(m) and in_S(delta - m) and not ((mask >> m) & 1):
            holes.append(sig1 + m)
    return holes


def find_complete_box_for_span(a, target_delta, in_S):
    """Exhaustively search for any complete box V in C(a) with delta(V) = target_delta."""
    s = len(a)
    found = [None]

    def dfs(idx, rem, cur):
        if found[0] is not None:
            return
        if idx == s - 1:
            if rem % a[idx] == 0:
                q = rem // a[idx]
                V = tuple(cur + [q + 1])
                if box_holes_exact(a, V, in_S) == []:
                    found[0] = V
            return
        ai = a[idx]
        max_d = rem // ai
        for d in range(max_d + 1):
            cur.append(d + 1)
            dfs(idx + 1, rem - d * ai, cur)
            cur.pop()
            if found[0] is not None:
                return

    dfs(0, target_delta, [])
    return found[0]


def rational_rank(matrix):
    """Exact rank over Q using Fraction Gaussian elimination."""
    if not matrix:
        return 0
    rows = [[Fraction(val) for val in row] for row in matrix]
    nrows = len(rows)
    ncols = len(rows[0])
    r = 0
    for c in range(ncols):
        pivot = None
        for i in range(r, nrows):
            if rows[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(nrows):
            if i != r and rows[i][c] != 0:
                factor = rows[i][c]
                rows[i] = [rows[i][j] - factor * rows[r][j] for j in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


def cauchy_witness_rank(a, V, N):
    """Find positive-box witness count and exact row-scaled Cauchy matrix rank."""
    s = len(a)
    rem = N - sum(a)
    if rem < 0:
        return 0, 0
    witnesses = []

    def dfs(idx, r, cur):
        if idx == s - 1:
            if r % a[idx] == 0:
                q = r // a[idx]
                if 0 <= q <= V[idx] - 1:
                    witnesses.append(tuple(cur + [q + 1]))
            return
        ai = a[idx]
        max_c = min(V[idx] - 1, r // ai)
        for c in range(max_c + 1):
            cur.append(c + 1)
            dfs(idx + 1, r - c * ai, cur)
            cur.pop()

    dfs(0, rem, [])
    if not witnesses:
        return 0, 0
    c0 = witnesses[0]
    mat = [[Fraction(c0[i], a[i] + j + 1) for j in range(s)] for i in range(s)]
    return len(witnesses), rational_rank(mat)


TEST_TUPLES = [
    (3, 5),            # symmetric (s=2)
    (4, 7),            # symmetric (s=2)
    (4, 6, 9),         # symmetric (complete intersection s=3)
    (5, 7, 11),        # symmetric (s=3)
    (3, 5, 7),         # pseudo-symmetric
    (4, 5, 7),         # pseudo-symmetric
    (4, 7, 9),         # pseudo-symmetric
    (5, 6, 7),         # defect=2, single-coord counterexample at k=2
    (5, 7, 9),         # defect=2
    (5, 8, 11),        # general
    (6, 7, 8, 9),      # defect=2, s=4
    (6, 7, 9, 10),     # almost symmetric, defect=2, type=3, s=4
    (5, 7, 9, 11),     # s=4
    (8, 12, 18, 27),   # symmetric CI, s=4
]


def run_suite_1():
    """Suite 1: Exact Apery-Sumset Symmetry-Defect Identity, Genus Corollary & PF Intersection."""
    pair_checks = 0
    large_m_checks = 0
    for a in TEST_TUPLES:
        gF, genus, _, defect_set, pf_set, in_S = semigroup_invariants(a)
        if len(defect_set) != 2 * genus - gF - 1:
            return False, f"Suite 1 defect cardinality identity failed for {a}"
        inter = None
        for ak in a:
            apk = compute_apery_table(a, ak)
            mu = apery_sumset_multiplicity(apk, gF + ak)
            dk = {z for z in defect_set if in_S(z + ak)}
            if mu != ak - len(dk):
                return False, f"Suite 1 mu_k mismatch for a={a}, ak={ak}: {mu} != {ak - len(dk)}"
            if not (len(pf_set) - 1 <= ak - mu <= len(defect_set)):
                return False, f"Suite 1 type-defect sandwich failed for a={a}, ak={ak}"
            inter = dk if inter is None else (inter & dk)
            pair_checks += 1
        if inter != (pf_set - {gF}):
            return False, f"Suite 1 PF intersection failed for {a}: {inter} != {pf_set - {gF}}"
        # Verify m > gF formula and genus readout using m = gF + 1 (always in S(a))
        m_large = gF + 1
        ap_large = compute_apery_table(a, m_large)
        mu_large = apery_sumset_multiplicity(ap_large, gF + m_large)
        if mu_large != m_large - len(defect_set):
            return False, f"Suite 1 large-m identity failed for {a}, m={m_large}"
        if 2 * genus != gF + 1 + m_large - mu_large:
            return False, f"Suite 1 genus readout failed for {a}, m={m_large}"
        large_m_checks += 1
    return True, f"Suite 1 PASS: {pair_checks} generator-defect identities + {large_m_checks} PF intersections & m>gF genus identities verified across 14 semigroups."


def run_suite_2():
    """Suite 2: Exact Symmetric, Pseudo-Symmetric & Almost-Symmetric Checks + Counterexample."""
    sym_count = 0
    psym_count = 0
    almost_sym_count = 0
    for a in TEST_TUPLES:
        gF, genus, _, defect_set, pf_set, _ = semigroup_invariants(a)
        is_sym = (len(defect_set) == 0)
        is_psym = (len(defect_set) == 1)
        is_almost_sym = (2 * genus == gF + len(pf_set))
        mus = []
        for ak in a:
            apk = compute_apery_table(a, ak)
            mu_gF = apery_sumset_multiplicity(apk, gF + ak)
            if (mu_gF == ak) != is_sym:
                return False, f"Suite 2 symmetry equivalence failed for {a}, ak={ak}"
            counts = {}
            for w in apk:
                for u in apk:
                    counts[w + u] = counts.get(w + u, 0) + 1
            if (max(counts.values()) == ak) != is_sym:
                return False, f"Suite 2 max_D symmetry equivalence failed for {a}, ak={ak}"
            mus.append(mu_gF)
        all_ak_minus_1 = all(mu == ak - 1 for mu, ak in zip(mus, a))
        if all_ak_minus_1 != is_psym:
            return False, f"Suite 2 pseudo-symmetry equivalence failed for {a}"
        all_eq_t_minus_1 = all(ak - mu == len(pf_set) - 1 for mu, ak in zip(mus, a))
        if is_almost_sym and not all_eq_t_minus_1:
            return False, f"Suite 2 almost-symmetry implication failed for {a}"
        if is_sym:
            sym_count += 1
        if is_psym:
            psym_count += 1
        if is_almost_sym:
            almost_sym_count += 1

    # Verify explicit single-coordinate counterexample a=(5,6,7)
    a_ce = (5, 6, 7)
    gF_ce, _, _, def_ce, _, _ = semigroup_invariants(a_ce)
    ap7 = compute_apery_table(a_ce, 7)
    mu7 = apery_sumset_multiplicity(ap7, gF_ce + 7)
    if def_ce != {1, 8} or mu7 != 6:
        return False, f"Suite 2 counterexample (5,6,7) mismatch: defect={def_ce}, mu7={mu7}"

    return True, f"Suite 2 PASS: {sym_count} symmetric, {psym_count} pseudo-symmetric, & {almost_sym_count} almost-symmetric semigroups verified with 0 exceptions; counterexample (5,6,7) certified."


def run_suite_3():
    """Suite 3: Universal Realizable Ceiling a_k - 1, Hole-Birth Identity & Attainment in s=2,3."""
    s2_both = 0
    for a0 in range(2, 12):
        for a1 in range(a0 + 1, 12):
            if gcd_int(a0, a1) != 1:
                continue
            a = (a0, a1)
            _, _, _, _, _, in_S = semigroup_invariants(a)
            # Coordinate 1 ceiling: V=(1, a0) -> (1, a0+1) births a1 - 1 holes
            if box_holes_exact(a, (1, a0), in_S) != []:
                return False, f"Suite 3 (1,{a0}) not complete for {a}"
            h1 = box_holes_exact(a, (1, a0 + 1), in_S)
            if len(h1) != a1 - 1:
                return False, f"Suite 3 coord-1 ceiling failed for {a}: {len(h1)} != {a1 - 1}"
            # Coordinate 0 ceiling: V=(a1, 1) -> (a1+1, 1) births a0 - 1 holes
            if box_holes_exact(a, (a1, 1), in_S) != []:
                return False, f"Suite 3 ({a1},1) not complete for {a}"
            h0 = box_holes_exact(a, (a1 + 1, 1), in_S)
            if len(h0) != a0 - 1:
                return False, f"Suite 3 coord-0 ceiling failed for {a}: {len(h0)} != {a0 - 1}"
            s2_both += 1

    # s=3 exact ceiling attainment + direct hole-birth identity check
    s3_cases = [
        ((3, 5, 7), (1, 1, 2), 2, 6),
        ((4, 7, 9), (1, 3, 1), 1, 6),
        ((5, 7, 9), (1, 1, 3), 2, 8),
    ]
    for a, V, k, exp_cnt in s3_cases:
        _, _, _, _, _, in_S = semigroup_invariants(a)
        if box_holes_exact(a, V, in_S) != []:
            return False, f"Suite 3 s=3 box {V} not complete for {a}"
        Vp = list(V)
        Vp[k] += 1
        holes = box_holes_exact(a, tuple(Vp), in_S)
        delta_V = sum(ai * (vi - 1) for ai, vi in zip(a, V))
        apk = compute_apery_table(a, a[k])
        apset = set(apk)
        expected_set = sorted(
            sum(a) + w for w in apk if (delta_V + a[k] - w) in apset
        )
        if holes != expected_set or len(holes) != exp_cnt or exp_cnt != a[k] - 1:
            return False, f"Suite 3 s=3 ceiling/identity mismatch for {a}: {len(holes)} != {exp_cnt}"

    return True, f"Suite 3 PASS: {s2_both} coprime s=2 pairs (both coordinates) + 3 s=3 ceiling-attaining complete boxes & hole-birth identities certified."


def run_suite_4():
    """Suite 4: Forbidden Peak, Full Table 1 (Semigroup-Span & Global Complete-Box Maxima)."""
    table1_all = [
        ((3, 5), [3, 5], [2, 4], [2, 4], [(5, 1), (1, 3)]),
        ((4, 7), [4, 7], [3, 6], [3, 6], [(7, 1), (1, 4)]),
        ((4, 6, 9), [4, 6, 9], [2, 4, 7], [2, 4, 7], [(3, 1, 2), (1, 2, 2), (1, 2, 2)]),
        ((8, 12, 18, 27), [8, 12, 18, 27], [4, 8, 14, 23], [4, 8, 14, 23],
         [(3, 1, 2, 2), (1, 2, 2, 2), (1, 2, 2, 2), (1, 2, 2, 2)]),
        ((3, 5, 7), [2, 4, 6], [2, 3, 6], [2, 3, 6], [(4, 1, 1), (1, 1, 2), (1, 1, 2)]),
        ((4, 7, 9), [3, 6, 8], [2, 6, 6], [2, 6, 6], [(3, 1, 2), (1, 3, 1), (1, 3, 1)]),
        ((5, 6, 7), [3, 4, 6], [4, 3, 6], [4, 3, 6], [(4, 1, 1), (1, 1, 3), (1, 1, 3)]),
        ((5, 7, 9), [3, 5, 8], [4, 4, 8], [4, 4, 8], [(5, 1, 1), (1, 1, 3), (1, 1, 3)]),
        ((6, 7, 9, 10), [4, 5, 7, 8], [4, 5, 6, 8], [2, 5, 5, 8],
         [(2, 1, 2, 1), (1, 2, 1, 2), (2, 1, 2, 1), (1, 2, 1, 2)]),
    ]
    for a, exp_mu_gF, exp_max_S, exp_max_C, witness_Vs in table1_all:
        gF, _, _, defect_set, _, in_S = semigroup_invariants(a)
        for k, ak in enumerate(a):
            apk = compute_apery_table(a, ak)
            mu_gF = apery_sumset_multiplicity(apk, gF + ak)
            if mu_gF != exp_mu_gF[k]:
                return False, f"Suite 4 Table 1 mu(gF+ak) mismatch for {a}, k={k}: {mu_gF} != {exp_mu_gF[k]}"
            if len(defect_set) == 0 and (mu_gF != ak or in_S(gF)):
                return False, f"Suite 4 forbidden symmetric peak check failed for {a}, k={k}"
            counts = {}
            for w in apk:
                for u in apk:
                    delta = w + u - ak
                    if in_S(delta):
                        counts[delta] = counts.get(delta, 0) + 1
            best_S = max(counts.values()) if counts else 0
            if best_S != exp_max_S[k] or best_S > ak - 1:
                return False, f"Suite 4 Table 1 max_S mismatch for {a}, k={k}: {best_S} != {exp_max_S[k]}"
            # Verify witness complete box V attains exp_max_C[k]
            Vk = witness_Vs[k]
            if box_holes_exact(a, Vk, in_S) != []:
                return False, f"Suite 4 witness box {Vk} not complete for {a}"
            Vp = list(Vk)
            Vp[k] += 1
            h_cnt = len(box_holes_exact(a, tuple(Vp), in_S))
            if h_cnt != exp_max_C[k]:
                return False, f"Suite 4 witness box hole count mismatch for {a}, k={k}: {h_cnt} != {exp_max_C[k]}"
            # If exp_max_C[k] < exp_max_S[k], exhaustively certify no complete box exceeds exp_max_C[k]
            if exp_max_C[k] < exp_max_S[k]:
                for delta_cand, cnt_cand in counts.items():
                    if cnt_cand > exp_max_C[k]:
                        V_hit = find_complete_box_for_span(a, delta_cand, in_S)
                        if V_hit is not None:
                            return False, f"Suite 4 unexpected complete box {V_hit} for {a}, k={k} at delta={delta_cand}"
    return True, "Suite 4 PASS: Forbidden symmetric peaks & all 9 Table 1 rows (both max_S and exact global max_C, incl. (6,7,9,10) separation (2,5,5,8) < (4,5,6,8)) certified."


def run_suite_5():
    """Suite 5: Empty Hole Fibers vs. Full-Rank Row-Scaled Cauchy Witnesses."""
    cases = [
        ((3, 5), (1, 4), [11, 14, 17, 20]),
        ((4, 7, 9), (1, 4, 1), [24, 28, 29, 32, 33, 37]),
    ]
    total_holes = 0
    total_survivors = 0
    for a, Vp, exp_holes in cases:
        _, _, _, _, _, in_S = semigroup_invariants(a)
        sig1 = sum(a)
        sigV = sum(ai * vi for ai, vi in zip(a, Vp))
        holes = box_holes_exact(a, Vp, in_S)
        if holes != exp_holes:
            return False, f"Suite 5 hole list mismatch for {a}, {Vp}: {holes} != {exp_holes}"
        hole_set = set(holes)
        for N in range(sig1, sigV + 1):
            if not (in_S(N - sig1) and in_S(sigV - N)):
                continue
            cnt, rk = cauchy_witness_rank(a, Vp, N)
            if N in hole_set:
                if cnt != 0 or rk != 0:
                    return False, f"Suite 5 expected empty fiber at {a}, {Vp}, N={N}"
                total_holes += 1
            else:
                if cnt == 0 or rk != len(a):
                    return False, f"Suite 5 expected full rank at {a}, {Vp}, N={N}: cnt={cnt}, rk={rk}"
                total_survivors += 1
    return True, f"Suite 5 PASS: {total_holes} simultaneous ceiling holes certified empty-fiber; {total_survivors} palindromic survivors certified exact full rank."


def run_negative_control():
    """Negative control: false single-coordinate pseudo-symmetry claim fails on (5,6,7)."""
    a = (5, 6, 7)
    gF, _, _, defect_set, _, _ = semigroup_invariants(a)
    ap7 = compute_apery_table(a, 7)
    mu7 = apery_sumset_multiplicity(ap7, gF + 7)
    if mu7 == 7 - 1 and len(defect_set) == 2:
        print("NEGATIVE CONTROL CAUGHT: a=(5,6,7) satisfies mu_7(gF+7)=6=7-1 yet |D(a)|=2 (not pseudo-symmetric).")
        sys.exit(2)
    print("NEGATIVE CONTROL UNEXPECTEDLY PASSED (ERROR)")
    sys.exit(1)


def main():
    args = sys.argv[1:]
    if not args:
        pass
    elif args == ["--negative"]:
        run_negative_control()
    else:
        sys.stderr.write(f"Error: unrecognized arguments: {' '.join(args)}\n")
        sys.stderr.write("Usage: verify_symholeburst.py [--negative]\n")
        sys.exit(2)

    suites = [run_suite_1, run_suite_2, run_suite_3, run_suite_4, run_suite_5]
    all_ok = True
    for fn in suites:
        ok, msg = fn()
        print(msg)
        if not ok:
            all_ok = False

    if all_ok:
        print("ALL 5 SUITES PASSED (0 MISMATCHES, PURE INTEGER/FRACTION).")
        sys.exit(0)
    else:
        print("VERIFICATION FAILED.")
        sys.exit(1)


if __name__ == "__main__":
    main()
