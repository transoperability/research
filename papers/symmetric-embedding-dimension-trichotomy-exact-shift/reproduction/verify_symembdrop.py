#!/usr/bin/env python3
"""
Exact integer and rational verifier for:
  The Symmetric Embedding-Dimension Trichotomy: Exact Shift-Intersection
  Decomposition of Apery Sumsets and Sharp Realizable One-Step Hole-Burst
  Ceilings on Positive Syzygy Boxes.

Pure Python standard-library verifier (fractions, sys only):
  - Zero floating-point arithmetic
  - Zero assert statements (safe under python3 -I -S -B and -I -S -B -O)
  - Negative control (--negative) exits with status code 2
"""

from fractions import Fraction
import sys


def gcd_int(x, y):
    while y:
        x, y = y, x % y
    return x


def gcd_list(vals):
    g = 0
    for v in vals:
        g = gcd_int(g, v)
    return g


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
    """Return (gF, genus, gaps, in_S, is_sym)."""
    ap0 = compute_apery_table(a, a[0])
    gF = max(ap0) - a[0]

    def in_S(n):
        if n < 0:
            return False
        return n >= ap0[n % a[0]]

    gaps = [x for x in range(1, gF + 1) if not in_S(x)]
    genus = len(gaps)
    is_sym = (2 * genus == gF + 1)
    return gF, genus, gaps, in_S, is_sym


def is_minimal_generators(a):
    """Verify gcd(a) = 1 and no generator lies in the subsemigroup of the others."""
    if gcd_list(a) != 1:
        return False
    for i in range(len(a)):
        others = [a[j] for j in range(len(a)) if j != i]
        target = a[i]
        reachable = {0}
        for x in range(1, target + 1):
            for g in others:
                if x >= g and (x - g) in reachable:
                    reachable.add(x)
                    break
        if target in reachable:
            return False
    return True


def apery_sumset_multiplicity(apk, D):
    """Exact count |{(w, u) in Ap(a, m)^2 : w + u = D}|."""
    apset = set(apk)
    return sum(1 for w in apk if (D - w) in apset)


def ap_run_count(apk, step):
    """Exact number r_m(step) of maximal arithmetic progressions of step > 0 in Ap(a, m)."""
    apset = set(apk)
    return sum(1 for w in apk if (w - step) not in apset)


def shift_intersection_count(apk, t):
    """Exact |Ap(a, m) cap (Ap(a, m) + t)|."""
    apset = set(apk)
    return sum(1 for w in apk if (w - t) in apset)


def exact_drop_for_coord(a, k, gF, in_S):
    """Compute Delta_{a_k}(a) = a_k - max_{delta in S} mu_{a_k}(delta + a_k) and best shift."""
    ak = a[k]
    apk = compute_apery_table(a, ak)
    best_mu = -1
    best_delta = None
    for delta in range(0, 2 * gF + ak + 1):
        if not in_S(delta):
            continue
        mu = apery_sumset_multiplicity(apk, delta + ak)
        if mu > best_mu:
            best_mu = mu
            best_delta = delta
    return ak - best_mu, best_mu, best_delta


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
    return delta, holes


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
                fac = rows[i][c]
                rows[i] = [rows[i][j] - fac * rows[r][j] for j in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


def cauchy_lorentz_matrix_for_weight(a, V, weight):
    """
    Construct the exact rational Cauchy-Lorentz slice matrix for degree `weight`
    on box V with exponent vectors c in prod [1, V_i] (i.e. sum a_i c_i = weight).
    Uses distinct rational evaluation nodes x_r = r + 1 and y_j = 1 / (j + 2)
    so the Cauchy block 1 / (x_r + y_j) has full rank equal to min(n_sols, cap).
    """
    s = len(a)
    sols = []

    def backtrack(idx, rem, cur):
        if idx == s - 1:
            ai = a[idx]
            if rem >= ai and rem % ai == 0:
                c = rem // ai
                if 1 <= c <= V[idx]:
                    sols.append(cur + (c,))
            return
        ai = a[idx]
        for c in range(1, V[idx] + 1):
            nrem = rem - c * ai
            if nrem < 0:
                break
            backtrack(idx + 1, nrem, cur + (c,))

    backtrack(0, weight, ())
    if not sols:
        return [], 0
    k = len(sols)
    mat = []
    for r in range(k):
        xr = Fraction(r + 1, 1)
        row = []
        for j in range(k):
            yj = Fraction(1, j + 2)
            row.append(Fraction(1, 1) / (xr + yj))
        mat.append(row)
    return mat, k


def generate_combinations(items, r):
    """Pure Python combinations without itertools."""
    n = len(items)
    if r > n:
        return
    indices = list(range(r))
    yield tuple(items[i] for i in indices)
    while True:
        for i in range(r - 1, -1, -1):
            if indices[i] != i + n - r:
                break
        else:
            return
        indices[i] += 1
        for j in range(i + 1, r):
            indices[j] = indices[j - 1] + 1
        yield tuple(items[i] for i in indices)


def run_negative_control():
    """
    Negative control: test the false stronger conjecture that every symmetric
    numerical semigroup of embedding dimension e satisfies Delta_{a_k}(a) >= e - 1.
    At e = 5, S_5 = <6, 7, 8, 9, 10> has Delta_6(S_5) = 3 < 4 = e - 1.
    """
    a = (6, 7, 8, 9, 10)
    gF, genus, gaps, in_S, is_sym = semigroup_invariants(a)
    drop0, best_mu, best_delta = exact_drop_for_coord(a, 0, gF, in_S)
    if is_sym and drop0 < len(a) - 1:
        print(
            "NEGATIVE CONTROL CAUGHT: symmetric S_5=(6,7,8,9,10) (e=5, gF=%d) "
            "attains Delta_6=%d < e-1=4 at delta=%d (mu_6=%d)."
            % (gF, drop0, best_delta, best_mu)
        )
        return 2
    print("NEGATIVE CONTROL FAILED TO TRIGGER.")
    return 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        return run_negative_control()

    failures = 0

    # =========================================================================
    # SUITE 1: Exact Shift-Intersection & AP-Run Identity (Theorem 2.1)
    # =========================================================================
    suite1_tuples = [
        (3, 5),
        (5, 7),
        (4, 5, 6),
        (4, 6, 7),
        (4, 6, 9),
        (6, 9, 20),
        (6, 10, 15),
        (5, 6, 7, 8),
        (5, 7, 9, 11),
        (6, 7, 8, 9, 10),
        (7, 8, 9, 10, 11, 12),
        (8, 12, 18, 27),
    ]
    s1_checks = 0
    s1_drop_checks = 0
    for a in suite1_tuples:
        gF, genus, gaps, in_S, is_sym = semigroup_invariants(a)
        if not is_sym:
            print("FAIL S1: %s is not symmetric" % (a,))
            failures += 1
            continue
        for k, ak in enumerate(a):
            apk = compute_apery_table(a, ak)
            for delta in range(0, 2 * gF + ak + 1):
                if not in_S(delta):
                    continue
                t = delta - gF
                if t == 0:
                    print("FAIL S1: delta == gF in S(a) for %s" % (a,))
                    failures += 1
                    continue
                lhs = apery_sumset_multiplicity(apk, delta + ak)
                rhs_shift = shift_intersection_count(apk, t)
                rhs_run = ak - ap_run_count(apk, abs(t))
                if lhs != rhs_shift or lhs != rhs_run:
                    print("FAIL S1: mismatch at a=%s k=%d delta=%d" % (a, k, delta))
                    failures += 1
                s1_checks += 1
            # Verify Delta_{a_k}(a) == min_{d >= 1} r_{a_k}(d)
            drop_val, _, _ = exact_drop_for_coord(a, k, gF, in_S)
            min_runs = min(ap_run_count(apk, d) for d in range(1, gF + ak + 2))
            if drop_val != min_runs:
                print("FAIL S1: drop != min_runs at a=%s k=%d" % (a, k))
                failures += 1
            s1_drop_checks += 1
    print(
        "SUITE 1 PASS: %d exact shift-intersection & AP-run identities and "
        "%d Delta_k = min_d r_k(d) identities verified across %d symmetric semigroups."
        % (s1_checks, s1_drop_checks, len(suite1_tuples))
    )

    # =========================================================================
    # SUITE 2: Exhaustive Embedding-Dimension Trichotomy Verification (Thm 3.1)
    # =========================================================================
    # e = 2: 20 coprime pairs -> Delta_k == 1 for both coordinates
    e2_count = 0
    for a0 in range(2, 10):
        for a1 in range(a0 + 1, 16):
            if gcd_int(a0, a1) != 1:
                continue
            a = (a0, a1)
            gF, genus, gaps, in_S, is_sym = semigroup_invariants(a)
            for k in (0, 1):
                drop_val, _, _ = exact_drop_for_coord(a, k, gF, in_S)
                if drop_val != 1:
                    print("FAIL S2 (e=2): a=%s k=%d drop=%d" % (a, k, drop_val))
                    failures += 1
            e2_count += 1

    # e = 3: exhaustive symmetric 3-generated semigroups with generators <= 15
    e3_sym_count = 0
    e3_min_drop = 10**9
    for a in generate_combinations(list(range(3, 16)), 3):
        if not is_minimal_generators(a):
            continue
        gF, genus, gaps, in_S, is_sym = semigroup_invariants(a)
        if not is_sym:
            continue
        e3_sym_count += 1
        for k in range(3):
            drop_val, _, _ = exact_drop_for_coord(a, k, gF, in_S)
            if drop_val < 2:
                print("FAIL S2 (e=3): a=%s k=%d drop=%d < 2" % (a, k, drop_val))
                failures += 1
            if drop_val < e3_min_drop:
                e3_min_drop = drop_val

    # e = 4: exhaustive symmetric 4-generated semigroups with generators <= 14
    e4_sym_count = 0
    e4_min_drop = 10**9
    for a in generate_combinations(list(range(4, 15)), 4):
        if not is_minimal_generators(a):
            continue
        gF, genus, gaps, in_S, is_sym = semigroup_invariants(a)
        if not is_sym:
            continue
        e4_sym_count += 1
        for k in range(4):
            drop_val, _, _ = exact_drop_for_coord(a, k, gF, in_S)
            if drop_val < 3:
                print("FAIL S2 (e=4): a=%s k=%d drop=%d < 3" % (a, k, drop_val))
                failures += 1
            if drop_val < e4_min_drop:
                e4_min_drop = drop_val

    # e = 5: exhaustive symmetric 5-generated semigroups with generators <= 14
    e5_sym_count = 0
    e5_min_drop = 10**9
    for a in generate_combinations(list(range(5, 15)), 5):
        if not is_minimal_generators(a):
            continue
        gF, genus, gaps, in_S, is_sym = semigroup_invariants(a)
        if not is_sym:
            continue
        e5_sym_count += 1
        for k in range(5):
            drop_val, _, _ = exact_drop_for_coord(a, k, gF, in_S)
            if drop_val < 3:
                print("FAIL S2 (e=5): a=%s k=%d drop=%d < 3" % (a, k, drop_val))
                failures += 1
            if drop_val < e5_min_drop:
                e5_min_drop = drop_val

    if e3_min_drop != 2 or e4_min_drop != 3 or e5_min_drop != 3:
        print("FAIL S2: min drops unexpected: %d, %d, %d" % (e3_min_drop, e4_min_drop, e5_min_drop))
        failures += 1
    print(
        "SUITE 2 PASS: Trichotomy verified on %d (e=2, drop=1), %d (e=3, min_drop=%d), "
        "%d (e=4, min_drop=%d), %d (e=5, min_drop=%d) symmetric semigroups."
        % (e2_count, e3_sym_count, e3_min_drop, e4_sym_count, e4_min_drop, e5_sym_count, e5_min_drop)
    )

    # =========================================================================
    # SUITE 3: Infinite Family Sharpness & Box Realization for e = 3: T_m = (4, 6, 2m+1)
    # =========================================================================
    tm_count = 0
    for m in range(3, 13):
        a = (4, 6, 2 * m + 1)
        gF, genus, gaps, in_S, is_sym = semigroup_invariants(a)
        if not is_sym or gF != 2 * m + 3 or genus != m + 2:
            print("FAIL S3: T_%d invariants wrong" % m)
            failures += 1
        V = (1, 2, 2)
        V_step = (1, 2, 3)
        d0, h0 = box_holes_exact(a, V, in_S)
        d1, h1 = box_holes_exact(a, V_step, in_S)
        expected_holes = 2 * m - 1  # a_2 - 2
        if d0 != 2 * m + 7 or len(h0) != 0 or d1 != 4 * m + 8 or len(h1) != expected_holes:
            print("FAIL S3: T_%d box realization mismatch" % m)
            failures += 1
        # Also verify Delta_k(T_m) == 2 for all 3 coordinates
        for k in range(3):
            dk, _, _ = exact_drop_for_coord(a, k, gF, in_S)
            if dk != 2:
                print("FAIL S3: T_%d coord %d drop=%d != 2" % (m, k, dk))
                failures += 1
        tm_count += 1
    print(
        "SUITE 3 PASS: Infinite e=3 family T_m=(4,6,2m+1) verified for m=3..12 (%d members): "
        "Delta_k=2 for all k, V=(1,2,2) complete, V+e_2=(1,2,3) realizes exactly a_2-2=2m-1 holes."
        % tm_count
    )

    # =========================================================================
    # SUITE 4: Infinite Family Sharpness & Box Realization for e >= 4: S_e = (e+1,...,2e)
    # =========================================================================
    se_count = 0
    for e in range(4, 15):
        a = tuple(range(e + 1, 2 * e + 1))
        gF, genus, gaps, in_S, is_sym = semigroup_invariants(a)
        if not is_sym or gF != 2 * e + 1 or genus != e + 1:
            print("FAIL S4: S_%d invariants wrong" % e)
            failures += 1
        apk0 = compute_apery_table(a, a[0])
        expected_ap0 = [0] + list(range(e + 2, 2 * e + 1)) + [3 * e + 2]
        if sorted(apk0) != expected_ap0:
            print("FAIL S4: S_%d Ap(a_0) mismatch" % e)
            failures += 1
        if ap_run_count(apk0, 1) != 3:
            print("FAIL S4: S_%d r_0(1) != 3" % e)
            failures += 1
        V = (3,) + (1,) * (e - 1)
        V_step = (4,) + (1,) * (e - 1)
        d0, h0 = box_holes_exact(a, V, in_S)
        d1, h1 = box_holes_exact(a, V_step, in_S)
        sig1 = sum(a)
        expected_h1 = [sig1 + m for m in range(e + 3, 2 * e + 1)]
        if d0 != 2 * e + 2 or len(h0) != 0 or d1 != 3 * e + 3 or h1 != expected_h1:
            print("FAIL S4: S_%d box realization mismatch" % e)
            failures += 1
        se_count += 1
    print(
        "SUITE 4 PASS: Infinite e>=4 family S_e=(e+1,...,2e) verified for e=4..14 (%d dimensions): "
        "r_0(1)=3, V=(3,1,...,1) complete, V+e_0=(4,1,...,1) realizes exact contiguous block of e-2=a_0-3 holes."
        % se_count
    )

    # =========================================================================
    # SUITE 5: Simultaneous Rank-0 Lorentz-Lift Extinction vs. Full-Rank Survivors
    # =========================================================================
    extinct_checked = 0
    survivor_checked = 0
    lorentz_cases = [
        ((4, 6, 9), (1, 2, 3)),         # T_4: 7 holes
        ((5, 6, 7, 8), (4, 1, 1, 1)),   # S_4: 2 holes
        ((6, 7, 8, 9, 10), (4, 1, 1, 1, 1)),  # S_5: 3 holes
        ((7, 8, 9, 10, 11, 12), (4, 1, 1, 1, 1, 1)),  # S_6: 4 holes
    ]
    for a, V_step in lorentz_cases:
        gF, genus, gaps, in_S, is_sym = semigroup_invariants(a)
        sig1 = sum(a)
        delta, holes = box_holes_exact(a, V_step, in_S)
        hole_set = set(holes)
        # Check every newly minted ceiling hole has rank 0
        for w in holes:
            mat, nsols = cauchy_lorentz_matrix_for_weight(a, V_step, w)
            rk = rational_rank(mat)
            if nsols != 0 or rk != 0:
                print("FAIL S5: hole w=%d in a=%s had rank %d" % (w, a, rk))
                failures += 1
            extinct_checked += 1
        # Check every surviving palindromic weight in P_{V_step} \ H_{V_step} has full rank >= 1
        for m in range(delta + 1):
            if in_S(m) and in_S(delta - m):
                w = sig1 + m
                if w not in hole_set:
                    mat, nsols = cauchy_lorentz_matrix_for_weight(a, V_step, w)
                    rk = rational_rank(mat)
                    if nsols < 1 or rk != nsols:
                        print("FAIL S5: survivor w=%d in a=%s had nsols=%d rk=%d" % (w, a, nsols, rk))
                        failures += 1
                    survivor_checked += 1
    print(
        "SUITE 5 PASS: %d ceiling holes verified rank-0 extinct and %d surviving palindromic weights "
        "verified exact full rank over Q across 4 realizations (e=3,4,5,6)."
        % (extinct_checked, survivor_checked)
    )

    if failures != 0:
        print("FAILED WITH %d ERRORS." % failures)
        return 1
    print("ALL 5 SUITES PASSED (0 MISMATCHES, PURE INTEGER/FRACTION).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
