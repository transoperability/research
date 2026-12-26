"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ29 (1.0.0-rc1).

Resolves Open Question 1 of SELF-W2-P01-OQ28 (fixed-parameter / Frobenius
coin-threshold regime avoiding pseudo-polynomial DP when outer-ring block
sizes are bounded by small constants):

1. Theorem 1 (Bounded-Multiplicity Coprime Frobenius Window):
   Let a, b >= 2 be coprime integers with G = (a - 1)(b - 1), and let
   D_0 = [a]*n_a + [b]*n_b with total capacity C_0 = n_a*a + n_b*b.
   If n_a >= b - 1 and n_b >= a - 1, then EVERY integer x in [G, C_0 - G]
   belongs to the subset-sum set S_0.

2. Corollary 1 (O(1) Zero-Gap Attainment in Full-Suffix Jump-Peel):
   For any L-level multi-slot Full-Suffix Jump-Peel instance whose outer ring
   D_0 contains at least b-1 blocks of size a and a-1 blocks of size b
   (gcd(a,b)=1), whenever the residual outer load d_0 = m_r - A satisfies
   G <= d_0 <= C_0 - G and the suffix union S_1 admits A in S(S_1) U P(S_1)
   within the fiber constraints, gap(k-1) = 0 unconditionally in O(1) time.

3. Theorem 2 (Exact Sharpness of Thresholds G, n_a >= b-1, and n_b >= a-1):
   - G - 1 = ab - a - b is strictly excluded from S_0 for every coprime pair.
   - Dropping n_a to b - 2 (with n_b >= a) always leaves the unique-rep hole
     x* = (b - 1)a strictly inside [G, C_0 - G]; symmetrically, dropping n_b
     to a - 2 (with n_a >= b) leaves y* = (a - 1)b strictly inside [G, C_0 - G].

Policy: stdlib sys only, zero floats, zero divisions, zero assert statements.
"""

import sys


def gcd_int(x, y):
    a = x
    b = y
    while b != 0:
        r = a
        while r >= b:
            r -= b
        a = b
        b = r
    return a


def suffix_sums(arr):
    n = len(arr)
    s = [0] * n
    acc = 0
    for i in range(n - 1, -1, -1):
        acc += arr[i]
        s[i] = acc
    return s


def subset_sums(blocks):
    reach = {0}
    for c_p in blocks:
        nxt = set(reach)
        for s in reach:
            nxt.add(s + c_p)
        reach = nxt
    return reach


def ring_subset_sums(blocks):
    exact = subset_sums(blocks)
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


def run_suite(negative_mode=False):
    passed = 0
    failed = 0

    # --- Part A: Theorem 1 Bounded-Multiplicity Frobenius Window (8 pairs) ---
    frob_cases = [
        (2, 3, 2, 1),   # exact threshold: G=2, C0=7
        (2, 3, 3, 2),   # above threshold: G=2, C0=12
        (2, 5, 4, 1),   # exact threshold: G=4, C0=13
        (3, 4, 3, 2),   # exact threshold: G=6, C0=17
        (3, 5, 4, 2),   # exact threshold: G=8, C0=22
        (3, 7, 6, 2),   # exact threshold: G=12, C0=32
        (4, 5, 4, 3),   # exact threshold: G=12, C0=31
        (5, 7, 6, 4),   # exact threshold: G=24, C0=58
    ]
    window_ints_checked = 0
    for a, b, na, nb in frob_cases:
        g_ab = gcd_int(a, b)
        G = (a - 1) * (b - 1)
        C0 = na * a + nb * b
        S0 = subset_sums([a] * na + [b] * nb)

        missing = []
        for x in range(G, C0 - G + 1):
            window_ints_checked += 1
            if x not in S0:
                missing.append(x)

        g_minus_1_absent = (G - 1) not in S0
        if negative_mode and a == 2 and b == 3 and na == 2 and nb == 1:
            g_minus_1_absent = False

        ok = (g_ab == 1) and (len(missing) == 0) and g_minus_1_absent
        if ok:
            passed += 1
            print(f"PASS THM1 ({a},{b}) n=({na},{nb}) G={G} C0={C0} win=[{G},{C0 - G}] Gm1_absent=True")
        else:
            failed += 1
            print(f"FAIL THM1 ({a},{b}) n=({na},{nb}) G={G} C0={C0} missing={missing} Gm1_absent={g_minus_1_absent}")

    # --- Part B: Corollary 1 O(1) Zero-Gap Attainment in Jump-Peel (6 cases) ---
    jp_cases = [
        ("jp_23_het_l3a", 2, 3, 2, 1, [[4], [2]], 7, [13, 5, 1], 2),
        ("jp_23_het_l3b", 2, 3, 3, 2, [[5], [3]], 10, [20, 6, 2], 2),
        ("jp_25_het_l3", 2, 5, 4, 1, [[6], [2]], 11, [21, 5, 1], 2),
        ("jp_34_het_l3", 3, 4, 3, 2, [[7], [3]], 15, [27, 7, 2], 2),
        ("jp_35_het_l3", 3, 5, 4, 2, [[9], [4]], 19, [35, 8, 3], 2),
        ("jp_23_het_l4", 2, 3, 3, 2, [[3], [4], [2]], 12, [21, 10, 5, 1], 3),
    ]
    jp_healed = 0
    for name, a, b, na, nb, suf_rings, m_r, U, k in jp_cases:
        d0 = [a] * na + [b] * nb
        rings = [d0] + suf_rings
        G = (a - 1) * (b - 1)
        C0 = na * a + nb * b
        A = U[k - 1]
        d0_req = m_r - A

        valid = reachable_suffix_akm1(rings, m_r, U, k)
        a_star = max(valid) if valid else -1
        gap = A - a_star
        in_window = (G <= d0_req) and (d0_req <= C0 - G)
        ok = in_window and (gap == 0)
        if ok:
            passed += 1
            jp_healed += 1
            print(f"PASS COR1 {name} d0_req={d0_req} in [{G},{C0 - G}] A={A} a_star={a_star} gap={gap}")
        else:
            failed += 1
            print(f"FAIL COR1 {name} d0_req={d0_req} in [{G},{C0 - G}] A={A} a_star={a_star} gap={gap}")

    # --- Part C: Theorem 2 Sharpness — Exact Canonical Hole (4 cases) ---
    sharp_cases = [
        ("sharp_23_drop_na", 2, 3, 1, 2, 4),    # (b-1)a = 4
        ("sharp_35_drop_na", 3, 5, 3, 3, 12),   # (b-1)a = 12
        ("sharp_35_drop_nb", 3, 5, 5, 1, 10),   # (a-1)b = 10
        ("sharp_45_drop_na", 4, 5, 3, 4, 16),   # (b-1)a = 16
    ]
    sharp_holes = 0
    for name, a, b, na, nb, exp_hole in sharp_cases:
        G = (a - 1) * (b - 1)
        C0 = na * a + nb * b
        S0 = subset_sums([a] * na + [b] * nb)
        holes = [x for x in range(G, C0 - G + 1) if x not in S0]
        ok = (holes == [exp_hole])
        if negative_mode and name == "sharp_35_drop_na":
            ok = (len(holes) == 0)
        if ok:
            passed += 1
            sharp_holes += 1
            print(f"PASS THM2 {name} ({a},{b}) n=({na},{nb}) win=[{G},{C0 - G}] hole={holes}")
        else:
            failed += 1
            print(f"FAIL THM2 {name} ({a},{b}) n=({na},{nb}) win=[{G},{C0 - G}] holes={holes} exp={[exp_hole]}")

    print(
        f"SUMMARY PASSED={passed} FAILED={failed} "
        f"FROB_PAIRS={len(frob_cases)} WIN_INTS={window_ints_checked} "
        f"JP_ZERO_GAP={jp_healed} SHARP_HOLES={sharp_holes}"
    )
    return 0 if failed == 0 else 1


def main():
    neg = "--negative" in sys.argv[1:]
    rc = run_suite(negative_mode=neg)
    sys.exit(rc)


if __name__ == "__main__":
    main()
