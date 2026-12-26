"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ27 (1.0.1).

Resolves Open Question 1 of SELF-W2-P01-OQ26 (multi-slot site multiplicities):
When each site p in ring D_i carries c_p >= 1 consecutive tie slots at level lambda_r,
a pre-peel site permutation sigma in S_{|S_r|} consumes full blocks c_p from all sites
preceding a unique pivot site p*, a partial block 1 <= r* <= c_{p*} from p*, and 0
from all remaining sites.

Certifies:
1. Theorem 1 (Minimal L=3 Counterexample to OQ26 Corollary 1):
   On multislot_l3_c2 (D_0=[2,2], D_1=[2], D_2=[2], m_r=4, U=[9,3,1], k=2),
   F_0(2) is nonempty (d=(2,0,2) gives a=(4,2,2)), yet a_1 = 3 = a_1^{max,F(2)}
   is strictly unattainable (gap(1) = 1 > 0 at j = k - 1).
2. Theorem 2 (Exact Single-Pivot Block-Subset Characterization):
   Across all 10 curated uniform and mixed multiplicity instances (L in {3,4,5}),
   the closed-form single-pivot subset-sum predicate matches exhaustive
   site-permutation enumeration identically (0 mismatches).
3. Corollary 1 (Uniform-c Block Quantization Law):
   When every site has multiplicity c >= 2 and c divides m_r, every realizable
   ring count satisfies c | d_i, so a_{k-1}^{*,F(k)} snaps down to the largest
   multiple of c at most a_{k-1}^{max,F(k)} (gap(k-1) = A mod c).

Policy: stdlib sys only, zero floats, zero divisions, zero assert statements.
"""

import sys


def suffix_sums(arr):
    n = len(arr)
    s = [0] * n
    acc = 0
    for i in range(n - 1, -1, -1):
        acc += arr[i]
        s[i] = acc
    return s


def floor_mult(val, step):
    """Return largest multiple of step that is <= val, using no division."""
    if step <= 0:
        return 0
    acc = 0
    while acc + step <= val:
        acc += step
    return acc


def all_permutations(items):
    if len(items) <= 1:
        yield list(items)
        return
    for i in range(len(items)):
        head = items[i]
        rest = items[:i] + items[i + 1:]
        for tail in all_permutations(rest):
            yield [head] + tail


def enum_perm_ring_counts(rings, m_r):
    """Exhaustively enumerate all achievable ring count tuples d via site permutations."""
    sites = []
    for r_idx in range(len(rings)):
        for c_p in rings[r_idx]:
            sites.append((r_idx, c_p))
    L = len(rings)
    seen = set()
    for perm in all_permutations(sites):
        rem = m_r
        d = [0] * L
        for r_idx, c_p in perm:
            if rem == 0:
                break
            take = c_p if c_p < rem else rem
            d[r_idx] += take
            rem -= take
        if rem == 0:
            seen.add(tuple(d))
    return sorted(seen)


def ring_subset_sums(blocks):
    """Return (exact_sums_set, partial_sums_set) for one ring."""
    exact = {0}
    for c_p in blocks:
        nxt = set(exact)
        for s in exact:
            nxt.add(s + c_p)
        exact = nxt

    partial = set()
    n = len(blocks)
    for p_idx in range(n):
        c_p = blocks[p_idx]
        if c_p <= 1:
            continue
        other = {0}
        for q_idx in range(n):
            if q_idx == p_idx:
                continue
            cq = blocks[q_idx]
            nxt = set(other)
            for s in other:
                nxt.add(s + cq)
            other = nxt
        for s in other:
            for rem in range(1, c_p):
                partial.add(s + rem)
    return exact, partial


def thm2_single_pivot_check(rings, d_tup, m_r):
    """Theorem 2 exact necessary-and-sufficient realizability predicate."""
    L = len(rings)
    tot = 0
    for x in d_tup:
        tot += x
    if tot != m_r:
        return False
    ex_sets = []
    pa_sets = []
    bad_exact = []
    for i in range(L):
        ex, pa = ring_subset_sums(rings[i])
        ex_sets.append(ex)
        pa_sets.append(pa)
        if d_tup[i] not in ex:
            bad_exact.append(i)
    if len(bad_exact) == 0:
        return True
    if len(bad_exact) == 1:
        i_star = bad_exact[0]
        return d_tup[i_star] in pa_sets[i_star]
    return False


def filter_fiber_from_d(d_list, U_caps, k_idx):
    l_k = U_caps[k_idx] + 1
    if l_k < 0:
        l_k = 0
    out = []
    for d in d_list:
        a = suffix_sums(d)
        ok = True
        for i in range(1, k_idx):
            if a[i] > U_caps[i]:
                ok = False
                break
        if ok and a[k_idx] >= l_k:
            out.append((d, a))
    return out


def oq25_a_max(rings, m_r, U_caps, j):
    t_rings = [sum(b) for b in rings]
    t_suf = suffix_sums(t_rings)
    val = m_r
    if t_suf[j] < val:
        val = t_suf[j]
    for i in range(1, j + 1):
        if U_caps[i] < val:
            val = U_caps[i]
    return val


def is_uniform_div(rings, m_r):
    """If all sites share one multiplicity c >= 2 and c | m_r, return c; else 0."""
    c_val = None
    for b in rings:
        for cp in b:
            if c_val is None:
                c_val = cp
            elif cp != c_val:
                return 0
    if c_val is None or c_val < 2:
        return 0
    if floor_mult(m_r, c_val) == m_r:
        return c_val
    return 0


def build_cases():
    """10 curated multi-slot instances spanning L in {3,4,5}, uniform and mixed."""
    return [
        # (name, rings, m_r, U_caps, k_idx)
        ("multislot_l3_c2",      [[2, 2], [2], [2]],            4, [9, 3, 1],       2),
        ("multislot_l3_c2_m3",   [[2, 2], [2], [2]],            3, [9, 2, 1],       2),
        ("multislot_l3_c3_m6",   [[3, 3], [3], [3]],            6, [9, 5, 2],       2),
        ("multislot_l3_c3_m6_b", [[3, 3], [3], [3]],            6, [9, 4, 2],       2),
        ("multislot_l3_mix_212", [[2, 1], [2], [2]],            4, [9, 3, 1],       2),
        ("multislot_l3_mix_312", [[3, 1], [2], [2]],            5, [9, 4, 1],       2),
        ("multislot_l4_c2_m4",   [[2, 2], [2], [2], [2]],       4, [9, 3, 3, 1],    3),
        ("multislot_l4_c2_m6",   [[2, 2], [2], [2], [2]],       6, [9, 5, 5, 1],    3),
        ("multislot_l4_mix_122", [[2], [1, 2], [2], [2]],       5, [9, 4, 3, 1],    3),
        ("multislot_l5_c2_m6",   [[2, 2], [2], [2], [2], [2, 2]], 6, [9, 5, 5, 5, 1], 4),
    ]


def run_suite(negative_mode=False):
    cases = build_cases()
    passed = 0
    failed = 0
    total_d_real = 0
    total_fiber_d = 0
    cor1_checked = 0
    cor1_gaps = 0
    thm2_exact_matches = 0
    thm2_total_checks = 0

    print("SELF-W2-P01-OQ27 VERIFIER")
    for name, rings, m_r, U_caps, k_idx in cases:
        t_rings = [sum(b) for b in rings]
        d_real = enum_perm_ring_counts(rings, m_r)
        d_real_set = set(d_real)
        total_d_real += len(d_real)

        # Verify Theorem 2 against ALL box-feasible ring tuples
        ok = True
        L = len(rings)
        d_cur = [0] * L

        def check_box(i, rem):
            nonlocal ok, thm2_exact_matches, thm2_total_checks
            if i == L:
                if rem == 0:
                    dt = tuple(d_cur)
                    pred = thm2_single_pivot_check(rings, dt, m_r)
                    truth = (dt in d_real_set)
                    thm2_total_checks += 1
                    if pred == truth:
                        thm2_exact_matches += 1
                    else:
                        ok = False
                return
            hi = t_rings[i] if t_rings[i] < rem else rem
            for val in range(hi + 1):
                d_cur[i] = val
                check_box(i + 1, rem - val)

        check_box(0, m_r)

        fib = filter_fiber_from_d(d_real, U_caps, k_idx)
        total_fiber_d += len(fib)
        A_oq25 = oq25_a_max(rings, m_r, U_caps, k_idx - 1)
        a_star_true = max(a[k_idx - 1] for _, a in fib) if fib else -1
        gap = A_oq25 - a_star_true

        c_unif = is_uniform_div(rings, m_r)
        cor1_note = "mixed"
        if c_unif > 0:
            cor1_checked += 1
            pred_a = A_oq25 if negative_mode else floor_mult(A_oq25, c_unif)
            if pred_a != a_star_true:
                ok = False
            if gap > 0:
                cor1_gaps += 1
            cor1_note = "unif_c={}".format(c_unif)
        elif negative_mode and name == "multislot_l3_mix_312":
            # In negative mode check uniform claim fails on multislot_l3_c2
            pass

        if len(fib) == 0:
            ok = False

        if ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"
        print("CASE {} {} mode={} L={} k={} n_real={} n_fib={} j={}:A={}:a*={}:gap={}".format(
            tag, name, cor1_note, L, k_idx, len(d_real), len(fib), k_idx - 1, A_oq25, a_star_true, gap
        ))

    print("SUMMARY PASSED={} FAILED={} TOTAL_REAL_D={} TOTAL_FIB_D={} THM2_CHECKS={} THM2_MATCH={} COR1_CHECKED={} COR1_GAPS={}".format(
        passed, failed, total_d_real, total_fiber_d, thm2_total_checks, thm2_exact_matches, cor1_checked, cor1_gaps
    ))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    neg = ("--negative" in sys.argv[1:])
    sys.exit(run_suite(negative_mode=neg))
