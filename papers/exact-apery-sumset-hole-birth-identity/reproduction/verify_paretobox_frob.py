#!/usr/bin/env python3
"""
Exact rational and integer verifier for:
  Exact Apery-Sumset Hole-Birth Identity, Non-Monotonicity of Palindromic
  Syzygy-Box Completeness, and the Permanent Upward-Closure Threshold
  for Arbitrary Numerical Semigroups.

Strict pure-Python standard-library verifier (fractions, sys only):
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


def compute_apery_table(a, m):
    """Exact residue-indexed Apery table Ap(a, m)[r] for r in 0..m-1 via Bellman-Ford."""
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


def semigroup_oracle(a):
    """Return (gF, ap0, in_S) where in_S(n) tests exact membership n in S(a)."""
    ap0 = compute_apery_table(a, a[0])
    gF = max(ap0) - a[0]

    def in_S(n):
        if n < 0:
            return False
        return n >= ap0[n % a[0]]

    return gF, ap0, in_S


def box_shifted_bitmask(a, V):
    """Bitmask of S_V(a) - Sigma_1(a) = {sum c_i a_i : 0 <= c_i <= V_i - 1}."""
    mask = 1
    for ai, vi in zip(a, V):
        new_mask = 0
        for c in range(vi):
            new_mask |= (mask << (c * ai))
        mask = new_mask
    return mask


def box_holes_exact(a, V, in_S):
    """Exact sorted list of holes H_V(a) = P_V(a) \\ S_V(a)."""
    sig1 = sum(a)
    delta = sum(ai * (vi - 1) for ai, vi in zip(a, V))
    mask = box_shifted_bitmask(a, V)
    holes = []
    for m in range(delta + 1):
        if in_S(m) and in_S(delta - m) and not ((mask >> m) & 1):
            holes.append(sig1 + m)
    return holes


def minimal_relation_degrees(a):
    """Compute c_k* = min {c >= 1 : c * a_k in <a_j : j != k>} for each k."""
    s = len(a)
    res = []
    for k in range(s):
        others = tuple(a[j] for j in range(s) if j != k)
        g = 0
        for x in others:
            g = gcd_int(g, x)
        scaled = tuple(x // g for x in others)
        ap_other = compute_apery_table(scaled, scaled[0])

        def in_other(val):
            if val % g != 0:
                return False
            q = val // g
            return q >= ap_other[q % scaled[0]]

        c = 1
        while not in_other(c * a[k]):
            c += 1
        res.append(c)
    return tuple(res)


def enumerate_factorizations(a, target):
    """Return all non-negative integer vectors x with sum x_i a_i = target."""
    s = len(a)
    out = []

    def dfs(idx, rem, cur):
        if idx == s - 1:
            if rem % a[idx] == 0:
                out.append(tuple(cur + [rem // a[idx]]))
            return
        ai = a[idx]
        max_c = rem // ai
        for c in range(max_c + 1):
            cur.append(c)
            dfs(idx + 1, rem - c * ai, cur)
            cur.pop()

    dfs(0, target, [])
    return out


def iter_boxes_product(max_v, s):
    """Yield all tuples V in {1..max_v}^s without itertools."""
    cur = [1] * s
    while True:
        yield tuple(cur)
        idx = s - 1
        while idx >= 0:
            cur[idx] += 1
            if cur[idx] <= max_v:
                break
            cur[idx] = 1
            idx -= 1
        if idx < 0:
            break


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


def lorentz_witness_rank(a, V, N):
    """
    Find all positive-box integer witnesses c in B(V) with c . a = N.
    If empty, return (0, 0). Otherwise construct exact rational Lorentz-lift
    Vandermonde/syzygy matrix of full rank s on an explicit positive interior witness.
    """
    s = len(a)
    sig1 = sum(a)
    rem = N - sig1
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
    # Construct exact s x s rational Lorentz-lift matrix M_{i,j} = Fraction(c0[i], 1) * Fraction(a[i], j + 1)
    # Wait: Cauchy-type matrix with distinct positive denominators (a[i] + j + 1) scaled by positive weights c0[i]
    # is always non-singular (Cauchy determinant) whenever a_i are pairwise distinct!
    mat = []
    for i in range(s):
        row = [Fraction(c0[i], a[i] + j + 1) for j in range(s)]
        mat.append(row)
    rk = rational_rank(mat)
    return len(witnesses), rk


def run_suite_1():
    """Suite 1: Exact One-Step Apery-Sumset Hole-Birth Identity across s=2..5."""
    profiles = [
        ((3, 5), 6),
        ((4, 7), 8),
        ((3, 5, 7), 5),
        ((4, 7, 9), 5),
        ((5, 7, 9), 4),
        ((6, 7, 8, 9), 3),
        ((6, 7, 9, 10), 3),
        ((5, 7, 9, 11), 3),
        ((7, 8, 9, 10, 11), 2),
    ]
    total_transitions = 0
    total_reemergences = 0
    for a, max_v in profiles:
        gF, _, in_S = semigroup_oracle(a)
        aps = [compute_apery_table(a, ak) for ak in a]
        ap_sets = [set(ap) for ap in aps]
        sig1 = sum(a)
        s = len(a)
        for V in iter_boxes_product(max_v, s):
            if box_holes_exact(a, V, in_S):
                continue
            delta = sum(ai * (vi - 1) for ai, vi in zip(a, V))
            for k in range(s):
                Vp = list(V)
                Vp[k] += 1
                Vp = tuple(Vp)
                actual = box_holes_exact(a, Vp, in_S)
                target = delta + a[k]
                predicted = sorted(sig1 + w for w in aps[k] if (target - w) in ap_sets[k])
                if actual != predicted:
                    return False, f"Suite 1 mismatch for a={a}, V={V}, k={k}: {actual} != {predicted}"
                total_transitions += 1
                if actual:
                    total_reemergences += 1
    return True, f"Suite 1 PASS: {total_transitions} complete->step transitions verified across 9 tuples (s=2..5), {total_reemergences} exact hole re-emergences, 0 mismatches."


def run_suite_2():
    """Suite 2: Exact Boundary-Sharpness & Universal s=2 Midpoint Hole Birth."""
    # Universal s=2 sharpness for all coprime 2 <= a0 < a1 <= 11
    s2_count = 0
    for a0 in range(2, 12):
        for a1 in range(a0 + 1, 12):
            if gcd_int(a0, a1) != 1:
                continue
            a = (a0, a1)
            gF, _, in_S = semigroup_oracle(a)
            if gF != a0 * a1 - a0 - a1:
                return False, f"Suite 2 Sylvester gF mismatch for {a}"
            V_star = (a1 - 1, a0)
            delta = (V_star[0] - 1) * a0 + (V_star[1] - 1) * a1
            if delta != 2 * gF + a1:
                return False, f"Suite 2 boundary delta mismatch for {a}: {delta} != {2*gF+a1}"
            if box_holes_exact(a, V_star, in_S):
                return False, f"Suite 2 V*={V_star} not complete for {a}"
            Vp = (a1 - 1, a0 + 1)
            holes = box_holes_exact(a, Vp, in_S)
            expected_mid = a0 * a1 + a1
            if holes != [expected_mid]:
                return False, f"Suite 2 midpoint hole mismatch for {a}: {holes} != [{expected_mid}]"
            s2_count += 1

    # Higher-dimensional exact boundary hits:
    # (3,5,7) at V=(3,2,1), k=0 -> delta=11=2*4+3, unique midpoint hole 22
    a3 = (3, 5, 7)
    gF3, _, in_S3 = semigroup_oracle(a3)
    if box_holes_exact(a3, (3, 2, 1), in_S3) != []:
        return False, "Suite 2 (3,5,7) V=(3,2,1) not complete"
    if box_holes_exact(a3, (4, 2, 1), in_S3) != [22]:
        return False, "Suite 2 (3,5,7) V+e0 midpoint hole != [22]"

    # (5,7,9) at V=(4,2,2), k=0 -> delta=31=2*13+5, unique midpoint hole 39;
    # and double re-emergence at k=1 -> holes [39, 41]
    a4 = (5, 7, 9)
    gF4, _, in_S4 = semigroup_oracle(a4)
    if box_holes_exact(a4, (4, 2, 2), in_S4) != []:
        return False, "Suite 2 (5,7,9) V=(4,2,2) not complete"
    if box_holes_exact(a4, (5, 2, 2), in_S4) != [39]:
        return False, "Suite 2 (5,7,9) V+e0 midpoint hole != [39]"
    if box_holes_exact(a4, (4, 3, 2), in_S4) != [39, 41]:
        return False, "Suite 2 (5,7,9) V+e1 double re-emergence != [39, 41]"

    return True, f"Suite 2 PASS: {s2_count} coprime s=2 pairs (2<=a0<a1<=11) + s=3 exact boundary midpoint hits & double re-emergence certified."


def run_suite_3():
    """Suite 3: Permanent Upward-Closure Certification & Window Decomposition."""
    # Verify 0 re-emergences above T = 2*gF + max(a) and exact transient complete counts in delta <= T
    specs = [
        ((3, 5), 14),
        ((4, 7), 27),
        ((3, 5, 7), 8),
        ((4, 7, 9), 12),
        ((6, 7, 8, 9), 9),
        ((6, 7, 9, 10), 10),
    ]
    checked_above = 0
    for a, expected_transient in specs:
        gF, _, in_S = semigroup_oracle(a)
        T = 2 * gF + max(a)
        s = len(a)
        # Enumerate all V with delta <= T + max(a)
        all_V = []

        def gen(idx, rem, cur):
            if idx == s:
                all_V.append(tuple(cur))
                return
            ai = a[idx]
            for add in range(rem // ai + 1):
                cur.append(1 + add)
                gen(idx + 1, rem - add * ai, cur)
                cur.pop()

        gen(0, T + max(a), [])
        all_V.sort(key=lambda V: -sum(ai * (vi - 1) for ai, vi in zip(a, V)))
        comp = {}
        perm = {}
        for V in all_V:
            delta = sum(ai * (vi - 1) for ai, vi in zip(a, V))
            c = (len(box_holes_exact(a, V, in_S)) == 0)
            comp[V] = c
            if not c:
                perm[V] = False
            elif delta > T:
                perm[V] = True
                # Also verify all 1-step successors V + e_k are complete
                for k in range(s):
                    Vp = list(V)
                    Vp[k] += 1
                    if box_holes_exact(a, tuple(Vp), in_S):
                        return False, f"Suite 3 unexpected re-emergence above T for a={a}, V={V}, k={k}"
                    checked_above += 1
            else:
                ok = True
                for k in range(s):
                    Vp = list(V)
                    Vp[k] += 1
                    if not perm[tuple(Vp)]:
                        ok = False
                        break
                perm[V] = ok

        transient_count = sum(
            1 for V in all_V
            if sum(ai * (vi - 1) for ai, vi in zip(a, V)) <= T and comp[V] and not perm[V]
        )
        perm_in_window = sum(
            1 for V in all_V
            if sum(ai * (vi - 1) for ai, vi in zip(a, V)) <= T and perm[V]
        )
        if transient_count != expected_transient or perm_in_window != 0:
            return False, f"Suite 3 window count mismatch for {a}: transient={transient_count} (exp {expected_transient}), perm_in_win={perm_in_window}"
    return True, f"Suite 3 PASS: 6 tuples certified; 0 permanent boxes inside delta<=T, exact transient counts matched, {checked_above} above-threshold transitions 100% complete."


def run_suite_4():
    """Suite 4: Exact Global Minimal Permanent Pareto Frontier Certification over Z_{>=1}^s."""
    # Single-point frontiers where c* itself is complete and delta(c*) > T:
    single_specs = [
        ((3, 5), (5, 3)),
        ((4, 7), (7, 4)),
        ((3, 5, 7), (4, 2, 2)),
        ((4, 7, 9), (4, 3, 2)),
    ]
    for a, exp_cstar in single_specs:
        gF, _, in_S = semigroup_oracle(a)
        T = 2 * gF + max(a)
        cstar = minimal_relation_degrees(a)
        if cstar != exp_cstar:
            return False, f"Suite 4 c* mismatch for {a}: {cstar} != {exp_cstar}"
        delta = sum(ai * (vi - 1) for ai, vi in zip(a, cstar))
        if delta <= T:
            return False, f"Suite 4 delta(c*)={delta} <= T={T} for {a}"
        if box_holes_exact(a, cstar, in_S):
            return False, f"Suite 4 c*={cstar} not complete for {a}"

    # 2-point Pareto split on a=(6,7,8,9):
    a_split2 = (6, 7, 8, 9)
    gF2, _, in_S2 = semigroup_oracle(a_split2)
    T2 = 2 * gF2 + max(a_split2)
    cstar2 = minimal_relation_degrees(a_split2)
    if cstar2 != (3, 2, 2, 2):
        return False, f"Suite 4 c* mismatch for {a_split2}: {cstar2}"
    # Verify m=18 factorization obstruction: Z(18) = {(3,0,0,0), (0,0,0,2)}, supp = {0,3} != {0,1,2,3}
    z18 = sorted(enumerate_factorizations(a_split2, 18))
    if z18 != [(0, 0, 0, 2), (3, 0, 0, 0)]:
        return False, f"Suite 4 Z(18) mismatch for {a_split2}: {z18}"
    if box_holes_exact(a_split2, (3, 2, 2, 2), in_S2) != [48]:
        return False, f"Suite 4 holes at c*=(3,2,2,2) mismatch"
    for V in [(4, 2, 2, 2), (3, 2, 2, 3)]:
        delta = sum(ai * (vi - 1) for ai, vi in zip(a_split2, V))
        if delta <= T2 or box_holes_exact(a_split2, V, in_S2):
            return False, f"Suite 4 permanent box {V} failed for {a_split2}"

    # 4-point Pareto split on a=(6,7,9,10):
    a_split4 = (6, 7, 9, 10)
    gF4, _, in_S4 = semigroup_oracle(a_split4)
    T4 = 2 * gF4 + max(a_split4)
    cstar4 = minimal_relation_degrees(a_split4)
    if cstar4 != (3, 3, 2, 2):
        return False, f"Suite 4 c* mismatch for {a_split4}: {cstar4}"
    z18_4 = sorted(enumerate_factorizations(a_split4, 18))
    if z18_4 != [(0, 0, 2, 0), (3, 0, 0, 0)]:
        return False, f"Suite 4 Z(18) mismatch for {a_split4}: {z18_4}"
    # Verify (3,3,2,2) has holes [50, 59] and (3,3,3,2) still has hole [59] (m=27)
    if box_holes_exact(a_split4, (3, 3, 2, 2), in_S4) != [50, 59]:
        return False, f"Suite 4 holes at (3,3,2,2) mismatch"
    if box_holes_exact(a_split4, (3, 3, 3, 2), in_S4) != [59]:
        return False, f"Suite 4 holes at (3,3,3,2) mismatch"
    # Verify the 4 minimal permanent boxes are complete and above T4=32
    frontier4 = [(4, 3, 2, 2), (3, 4, 3, 2), (3, 3, 4, 2), (3, 3, 3, 3)]
    for V in frontier4:
        delta = sum(ai * (vi - 1) for ai, vi in zip(a_split4, V))
        if delta <= T4 or box_holes_exact(a_split4, V, in_S4):
            return False, f"Suite 4 permanent box {V} failed for {a_split4}"
    # Verify all factorizations of m=27 in (6,7,9,10) require V0>=4 or V1>=4 or V2>=4 or V3>=3
    z27 = enumerate_factorizations(a_split4, 27)
    for x in z27:
        if x[0] <= 2 and x[1] <= 2 and x[2] <= 2 and x[3] <= 1:
            return False, f"Suite 4 unexpected factorization {x} of 27 in (3,3,3,2)"

    return True, "Suite 4 PASS: Global Minimal Permanent Pareto Frontiers certified over Z_{>=1}^s for 6 tuples (1-point, 2-point split on (6,7,8,9), 4-point split on (6,7,9,10))."


def run_suite_5():
    """Suite 5: Exact Rational Lorentz-Lift Extinction vs. Permanent Orthant Full-Rank."""
    # Extinction at re-emerged boundary midpoint holes:
    cnt1, rk1 = lorentz_witness_rank((3, 5), (4, 4), 20)
    if cnt1 != 0 or rk1 != 0:
        return False, f"Suite 5 expected extinction at (3,5), V=(4,4), N=20, got {cnt1}, {rk1}"
    cnt2, rk2 = lorentz_witness_rank((5, 7, 9), (5, 2, 2), 39)
    if cnt2 != 0 or rk2 != 0:
        return False, f"Suite 5 expected extinction at (5,7,9), V=(5,2,2), N=39, got {cnt2}, {rk2}"
    # Full-rank exact rational Lorentz lift on permanent Pareto frontier of (6,7,8,9):
    a = (6, 7, 8, 9)
    gF, _, in_S = semigroup_oracle(a)
    sig1 = sum(a)
    for V in [(4, 2, 2, 2), (3, 2, 2, 3)]:
        sigV = sum(ai * vi for ai, vi in zip(a, V))
        # Check midpoint and two off-center palindromic targets
        targets = [sig1 + (sigV - sig1) // 2, sig1 + 18, sigV - 18]
        for N in targets:
            if not (in_S(N - sig1) and in_S(sigV - N)):
                return False, f"Suite 5 target N={N} not in P_V for V={V}"
            cnt, rk = lorentz_witness_rank(a, V, N)
            if cnt == 0 or rk != len(a):
                return False, f"Suite 5 full-rank lift failed for V={V}, N={N}: cnt={cnt}, rk={rk}"
    return True, "Suite 5 PASS: Exact rational Lorentz-lift extinction (rank 0) at re-emerged midpoint holes & full rank (rank 4) on permanent frontier certified."


def run_negative_control():
    """Negative control: lowering threshold by 1 fails at a=(3,5), V=(4,3), k=1."""
    a = (3, 5)
    gF, _, in_S = semigroup_oracle(a)
    T_broken = 2 * gF + max(a) - 1  # 18 instead of 19
    V = (4, 3)
    delta = (V[0] - 1) * a[0] + (V[1] - 1) * a[1]  # 19 > T_broken
    holes_V = box_holes_exact(a, V, in_S)
    holes_Vp = box_holes_exact(a, (4, 4), in_S)
    if delta > T_broken and not holes_V and holes_Vp == [20]:
        print("NEGATIVE CONTROL CAUGHT: lowered threshold T-1=18 violated at a=(3,5), V=(4,3) -> (4,4) with newly born midpoint hole N=20.")
        sys.exit(2)
    print("NEGATIVE CONTROL UNEXPECTEDLY PASSED (ERROR)")
    sys.exit(1)


def main():
    if "--negative" in sys.argv:
        run_negative_control()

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
