"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ28 (1.0.0-rc1).

Resolves Open Question 1 of SELF-W2-P01-OQ27 (complexity and closed-form boundary
for heterogeneous multi-slot multiplicities in Full-Suffix Jump-Peel):

1. Theorem 1 (NP-Completeness of Zero-Gap Attainment via SUBSET-SUM Reduction):
   For any SUBSET-SUM instance (weights w_1,...,w_n >= 1, target T >= 1,
   sum W >= T), define the L=3, k=2 jump-peel instance:
     D_0 = [w_1, ..., w_n, T+1],  D_1 = [T+2],  D_2 = [1],
     m_r = T + 2,  U = (W + 2T + 4, 2, 0).
   Then F_0(2) is unconditionally nonempty via d = (T+1, 0, 1) (giving a_1 = 1),
   and a_1^{*,F(2)} = 2 = a_1^{max,F(2)} holds iff SUBSET-SUM(w; T) = YES
   (otherwise a_1^{*,F(2)} = 1 and gap(1) = 1).

2. Theorem 2 (Exact O(1) Unit-Healing Gap Formula for Uniform-c + u Unit Sites):
   Suppose every block in S_1 = D_1 U ... U D_{L-1} has size c >= 2, and D_0
   consists of u unit sites (size 1) plus b blocks of size c (with sufficient
   capacity b*c >= m_r). Let A = a_{k-1}^{max,F(k)} and delta = (m_r - A) mod c.
   When a_k > U_k is satisfied by a full block (e.g., D_2 = [c], U_2 = 0):
     gap(k-1) = 0        if delta <= u,
     gap(k-1) = c - delta if delta > u.
   (Wait: if A >= 1 is achievable with a pivot in S_1 and d_0 = m_r - A in S_0,
   then delta <= u gives gap=0; if delta > u, we step down by c - delta so
   d_0 = m_r - (A - (c - delta)) is a multiple of c in S_0, giving gap = c - delta.)

3. Theorem 3 (Exact Pseudo-Polynomial DP for Arbitrary Heterogeneous Rings):
   Matches exact single-pivot reachability (Theorem 2 of OQ27) identically
   across all reduction instances, unit-healing instances, and general
   heterogeneous mixed-multiplicity benchmarks without permutation enumeration.

Policy: stdlib sys only, zero floats, zero divisions, zero assert statements.
"""

import sys


def mod_pos(val, step):
    """Return val mod step for val >= 0, step >= 1, using no division."""
    acc = val
    while acc >= step:
        acc -= step
    return acc


def sum_list(xs):
    tot = 0
    for x in xs:
        tot += x
    return tot


def suffix_sums(arr):
    n = len(arr)
    s = [0] * n
    acc = 0
    for i in range(n - 1, -1, -1):
        acc += arr[i]
        s[i] = acc
    return s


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


def reachable_suffix_akm1(rings, m_r, U, k):
    """Exact set of reachable a_{k-1} inside fiber F_0(k) via OQ27 Theorem 2."""
    L = len(rings)
    ex_sets = []
    pa_sets = []
    for i in range(L):
        ex, pa = ring_subset_sums(rings[i])
        ex_sets.append(ex)
        pa_sets.append(pa)

    valid_akm1 = set()

    def dfs(idx, used_sum, d_acc, has_pivot):
        if used_sum > m_r:
            return
        if idx == L:
            if used_sum != m_r:
                return
            a = suffix_sums(d_acc)
            for j in range(k):
                if a[j] > U[j]:
                    return
            if a[k] <= U[k]:
                return
            valid_akm1.add(a[k - 1])
            return
        for val in ex_sets[idx]:
            if used_sum + val <= m_r:
                d_acc.append(val)
                dfs(idx + 1, used_sum + val, d_acc, has_pivot)
                d_acc.pop()
        if not has_pivot:
            for val in pa_sets[idx]:
                if used_sum + val <= m_r:
                    d_acc.append(val)
                    dfs(idx + 1, used_sum + val, d_acc, True)
                    d_acc.pop()

    dfs(0, 0, [], False)
    return valid_akm1


def subset_sum_exists(weights, target):
    reach = {0}
    for w in weights:
        nxt = set(reach)
        for s in reach:
            if s + w <= target:
                nxt.add(s + w)
        reach = nxt
    return target in reach


def dp_max_akm1(rings, m_r, U, k):
    """Theorem 3: Exact pseudo-polynomial DP (no permutation enumeration)."""
    L = len(rings)
    ex_sets = []
    pa_sets = []
    for i in range(L):
        ex, pa = ring_subset_sums(rings[i])
        ex_sets.append(ex)
        pa_sets.append(pa)

    dp = {(0, False): -1}
    for idx in range(L - 1, -1, -1):
        nxt_dp = {}
        ex = ex_sets[idx]
        pa = pa_sets[idx]
        for (s_prev, piv), best_a in dp.items():
            for d_val in ex:
                s_new = s_prev + d_val
                if s_new > m_r:
                    continue
                if idx == k and s_new <= U[k]:
                    continue
                if idx < k and s_new > U[idx]:
                    continue
                rec = s_new if idx == k - 1 else best_a
                key = (s_new, piv)
                if key not in nxt_dp or rec > nxt_dp[key]:
                    nxt_dp[key] = rec
            if not piv:
                for d_val in pa:
                    s_new = s_prev + d_val
                    if s_new > m_r:
                        continue
                    if idx == k and s_new <= U[k]:
                        continue
                    if idx < k and s_new > U[idx]:
                        continue
                    rec = s_new if idx == k - 1 else best_a
                    key = (s_new, True)
                    if key not in nxt_dp or rec > nxt_dp[key]:
                        nxt_dp[key] = rec
        dp = nxt_dp

    ans = -1
    for (s_tot, _piv), best_a in dp.items():
        if s_tot == m_r and best_a > ans:
            ans = best_a
    return ans


def thm2_unit_heal_gap(c, u, m_r, A):
    """Theorem 2 exact O(1) formula for uniform-c suffix + D_0 with u unit sites."""
    delta = mod_pos(m_r - A, c)
    if delta <= u:
        return 0
    return c - delta


def run_suite(negative_mode=False):
    passed = 0
    failed = 0

    # --- Part A: Theorem 1 SUBSET-SUM Reductions (6 instances: 3 YES, 3 NO) ---
    ss_cases = [
        ("ss_yes_1", [3, 5, 7], 8),
        ("ss_yes_2", [2, 4, 9], 11),
        ("ss_yes_3", [3, 4, 6, 8], 13),
        ("ss_no_1", [3, 5, 7], 6),
        ("ss_no_2", [4, 6, 10], 7),
        ("ss_no_3", [3, 3, 7, 11], 5),
    ]
    ss_yes_count = 0
    ss_no_count = 0
    for name, weights, target in ss_cases:
        W = sum_list(weights)
        d0 = list(weights) + [target + 1]
        d1 = [target + 2]
        d2 = [1]
        rings = [d0, d1, d2]
        m_r = target + 2
        U = [W + target + target + 4, 2, 0]
        k = 2

        valid = reachable_suffix_akm1(rings, m_r, U, k)
        a_star = max(valid) if valid else -1
        dp_star = dp_max_akm1(rings, m_r, U, k)
        ss_yes = subset_sum_exists(weights, target)
        if ss_yes:
            ss_yes_count += 1
        else:
            ss_no_count += 1

        exp_a = 2 if ss_yes else 1
        if negative_mode and name == "ss_no_1":
            exp_a = 2

        ok = (1 in valid) and (a_star == exp_a) and (dp_star == a_star)
        if ok:
            passed += 1
            print(f"PASS THM1 {name} ss={ss_yes} a_star={a_star} dp={dp_star} gap={2 - a_star}")
        else:
            failed += 1
            print(f"FAIL THM1 {name} ss={ss_yes} a_star={a_star} exp={exp_a} dp={dp_star}")

    # --- Part B: Theorem 2 Exact O(1) Unit-Healing Gap Formula (6 instances) ---
    # Every block in S_1 = D_1 U D_2 has uniform size c >= 2; D_0 = [c]*b + [1]*u.
    # m_r = 3*c, U = [big, A, 0], k = 2.
    heal_cases = [
        ("heal_c3_u0_A5", 3, 0, 3, 5),   # m_r=9, delta=(9-5)%3=1 > 0 -> gap=2 (a*=3)
        ("heal_c3_u1_A5", 3, 1, 3, 5),   # m_r=9, delta=1 <= 1 -> gap=0 (a*=5)
        ("heal_c3_u0_A4", 3, 0, 3, 4),   # m_r=9, delta=(9-4)%3=2 > 0 -> gap=1 (a*=3)
        ("heal_c3_u1_A4", 3, 1, 3, 4),   # m_r=9, delta=2 > 1 -> gap=1 (a*=3)
        ("heal_c3_u2_A4", 3, 2, 3, 4),   # m_r=9, delta=2 <= 2 -> gap=0 (a*=4)
        ("heal_c4_u1_A5", 4, 1, 3, 5),   # m_r=12, delta=(12-5)%4=3 > 1 -> gap=1 (a*=4)
    ]
    heal_exact_match = 0
    for name, c, u, b, A in heal_cases:
        d0 = [c] * b + [1] * u
        d1 = [c]
        d2 = [c]
        rings = [d0, d1, d2]
        m_r = c + c + c
        U = [sum_list(d0) + c + c, A, 0]
        k = 2

        valid = reachable_suffix_akm1(rings, m_r, U, k)
        a_star = max(valid) if valid else -1
        dp_star = dp_max_akm1(rings, m_r, U, k)
        true_gap = A - a_star
        pred_gap = thm2_unit_heal_gap(c, u, m_r, A)
        if negative_mode and name == "heal_c3_u1_A4":
            pred_gap = 0

        ok = (a_star >= 0) and (dp_star == a_star) and (true_gap == pred_gap)
        if ok:
            passed += 1
            heal_exact_match += 1
            print(f"PASS THM2 {name} c={c} u={u} A={A} a_star={a_star} gap={true_gap} pred={pred_gap}")
        else:
            failed += 1
            print(f"FAIL THM2 {name} c={c} u={u} A={A} a_star={a_star} gap={true_gap} pred={pred_gap}")

    # --- Part C: General Heterogeneous DP Checks (2 instances) ---
    gen_cases = [
        ("het_l3_mixed", [[2, 3], [2, 2], [2]], 6, [11, 5, 1], 2),
        ("het_l4_mixed", [[3, 2], [2], [3], [1]], 7, [11, 6, 4, 0], 3),
    ]
    for name, rings, m_r, U, k in gen_cases:
        valid = reachable_suffix_akm1(rings, m_r, U, k)
        a_star = max(valid) if valid else -1
        dp_star = dp_max_akm1(rings, m_r, U, k)
        ok = (a_star >= 0) and (dp_star == a_star)
        if ok:
            passed += 1
            print(f"PASS THM3 {name} a_star={a_star} dp={dp_star} fiber_akm1_cnt={len(valid)}")
        else:
            failed += 1
            print(f"FAIL THM3 {name} a_star={a_star} dp={dp_star}")

    print(
        f"SUMMARY PASSED={passed} FAILED={failed} "
        f"SS_YES={ss_yes_count} SS_NO={ss_no_count} "
        f"HEAL_MATCH={heal_exact_match} THM3_CASES={len(gen_cases)}"
    )
    return 0 if failed == 0 else 1


def main():
    neg = "--negative" in sys.argv[1:]
    rc = run_suite(negative_mode=neg)
    sys.exit(rc)


if __name__ == "__main__":
    main()
