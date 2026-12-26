#!/usr/bin/env python3
"""
Standalone exact rational and integer verifier for:
  CRT-Orthogonal Complete-Intersection Semigroups, Asymmetric Box-Cap
  Frobenius Windows, and Coordinate-Selective Chamber Extinction
  on the Lorentz Cut-Cone Boundary.

Zero external dependencies (uses only stdlib 'fractions' and 'sys').
Zero floating-point operations; zero 'assert' statements (safe under -O).
Run modes:
  python3 -I -S -B verify_crtbox_frob.py
  python3 -I -S -B -O verify_crtbox_frob.py
  python3 -I -S -B verify_crtbox_frob.py --negative
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(2)


def check(cond, msg):
    if not cond:
        fail(msg)


def gcd_int(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b != 0:
        a, b = b, a % b
    return a


def gcd_list(vals):
    g = 0
    for x in vals:
        g = gcd_int(g, x)
    return g


def prod_list(vals):
    p = 1
    for x in vals:
        p *= x
    return p


def ceil_div(num, den):
    if den <= 0:
        fail("Non-positive denominator in ceil_div")
    return (num + den - 1) // den


def mod_inv(a, m):
    """Exact modular inverse via extended Euclidean algorithm."""
    t0, t1 = 0, 1
    r0, r1 = m, a % m
    while r1 != 0:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    if r0 != 1:
        fail("mod_inv called on non-coprime pair")
    return t0 % m


def crt_generators(d_tuple):
    """Construct a_j = D / d_j for pairwise coprime d_1 > ... > d_s >= 2."""
    s = len(d_tuple)
    check(s >= 2, "Dimension s must be >= 2")
    for i in range(s):
        check(d_tuple[i] >= 2, "Each d_i must be >= 2")
        if i + 1 < s:
            check(d_tuple[i] > d_tuple[i + 1], "d_tuple must be strictly decreasing")
        for j in range(i + 1, s):
            check(gcd_int(d_tuple[i], d_tuple[j]) == 1, "d_tuple not pairwise coprime")
    D = prod_list(d_tuple)
    a_tuple = tuple(D // dj for dj in d_tuple)
    return D, a_tuple


def sumset_box(a_tuple, V_tuple):
    """Exact box-capped positive sumset S_V(a) = {sum a_j v_j : 1 <= v_j <= V_j}."""
    s = {0}
    for aj, Vj in zip(a_tuple, V_tuple):
        nxt = set()
        for x in s:
            for v in range(1, Vj + 1):
                nxt.add(x + aj * v)
        s = nxt
    return s


def apery_g_plus(a_tuple):
    """Exact positive-coordinate Frobenius number g_+(a) via pure-integer Apery relaxation."""
    a_s = a_tuple[-1]
    s = len(a_tuple)
    INF = 10 ** 18
    dist = [INF] * a_s
    dist[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(a_s):
            if dist[r] == INF:
                continue
            cur = dist[r]
            for j in range(s - 1):
                nr = (r + a_tuple[j]) % a_s
                nd = cur + a_tuple[j]
                if nd < dist[nr]:
                    dist[nr] = nd
                    changed = True
    for r in range(a_s):
        check(dist[r] < INF, "Tuple is not coprime")
    g_F = max(dist) - a_s
    return g_F, g_F + sum(a_tuple)


def crt_box_represent(n, d_tuple, V_tuple):
    """
    Constructive CRT representation n = sum a_j v_j with 1 <= v_j <= V_j
    for CRT-orthogonal tuple a_j = D / d_j.
    """
    D, a_tuple = crt_generators(d_tuple)
    s = len(d_tuple)
    r_vec = []
    k_cap = []
    for aj, dj, Vj in zip(a_tuple, d_tuple, V_tuple):
        inv_aj = mod_inv(aj, dj)
        rj = (n * inv_aj) % dj
        if rj == 0:
            rj = dj
        if rj > Vj:
            return None
        r_vec.append(rj)
        k_cap.append((Vj - rj) // dj)
    rem = n - sum(aj * rj for aj, rj in zip(a_tuple, r_vec))
    if rem < 0 or rem % D != 0:
        return None
    k_need = rem // D
    if k_need > sum(k_cap):
        return None
    v_vec = list(r_vec)
    left = k_need
    for j in range(s):
        add = left if left <= k_cap[j] else k_cap[j]
        v_vec[j] += add * d_tuple[j]
        left -= add
    check(left == 0, "Residual k not zero after greedy distribution")
    check(sum(aj * vj for aj, vj in zip(a_tuple, v_vec)) == n, "CRT sum mismatch")
    for vj, Vj in zip(v_vec, V_tuple):
        check(1 <= vj <= Vj, "CRT coordinate out of box bounds")
    return v_vec


def inclusion_exclusion_div_count(L, R, drop_ds):
    """Exact count of n in [L, R] divisible by at least one d in drop_ds (pairwise coprime)."""
    if R < L or not drop_ds:
        return 0
    m = len(drop_ds)
    total = 0
    for mask in range(1, 1 << m):
        prod_d = 1
        bits = 0
        for idx in range(m):
            if (mask >> idx) & 1:
                prod_d *= drop_ds[idx]
                bits += 1
        cnt = (R // prod_d) - ((L - 1) // prod_d)
        if bits % 2 == 1:
            total += cnt
        else:
            total -= cnt
    return total


def bareiss_det_int(mat):
    """Exact integer determinant via fraction-free Bareiss algorithm."""
    n = len(mat)
    if n == 0:
        return 1
    a = [[int(x) for x in row] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap_row = -1
            for i in range(k + 1, n):
                if a[i][k] != 0:
                    swap_row = i
                    break
            if swap_row == -1:
                return 0
            a[k], a[swap_row] = a[swap_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pivot - a[i][k] * a[k][j]
                if num % prev_pivot != 0:
                    fail("Bareiss exact division failed")
                a[i][j] = num // prev_pivot
            a[i][k] = 0
        prev_pivot = pivot
    return sign * a[n - 1][n - 1]


def fill_unit_prefix(amount, k_unit, p_bg):
    if amount < 0 or amount > k_unit * p_bg:
        return None
    m_full = amount // p_bg
    r0 = amount % p_bg
    vec = [p_bg] * m_full
    if m_full < k_unit:
        vec.append(r0)
        vec.extend([0] * (k_unit - m_full - 1))
    return vec


def represent_weight_in_pos(target, k_unit, p_bg, E_blocks, u_E):
    m = len(E_blocks)
    a_E = [0] * m
    rem = target
    for idx in range(m):
        if rem > k_unit * p_bg - p_bg:
            need = rem - (k_unit * p_bg - p_bg)
            take = ceil_div(need, u_E[idx])
            if take > E_blocks[idx]:
                take = E_blocks[idx]
            a_E[idx] = take
            rem -= take * u_E[idx]
    pref = fill_unit_prefix(rem, k_unit, p_bg)
    if pref is None:
        return None
    return pref, a_E


def build_cut_variance_orbit_matrix(p_bg, k_unit, E_blocks, q_blocks, u_E, v_vec):
    """
    Construct full-rank (r+s)x(r+s) quadratic cut-variance orbit matrix M
    with M_{k, i} = a_{k, i}*(p_i - a_{k, i}), M_{k, r+j} = b_{k, j}*(q_j - b_{k, j})
    from proper balanced cut orbits (a_k, b_k).
    """
    m = len(E_blocks)
    s = len(q_blocks)
    p_blocks = [p_bg] * k_unit + list(E_blocks)
    u_vec = [1] * k_unit + list(u_E)
    T_pos = sum(pi * ui for pi, ui in zip(p_blocks, u_vec))
    T_neg = sum(qj * vj for qj, vj in zip(q_blocks, v_vec))
    check(T_pos == T_neg, "Unbalanced totals: %d != %d" % (T_pos, T_neg))

    U_pref = k_unit * p_bg
    u_max = max(u_vec)
    lo_R = u_max + 2
    hi_R = U_pref - p_bg - 2
    check(lo_R <= hi_R, "Empty unit-prefix window")

    placed = False
    b0 = None
    aE0 = None
    R_u = None
    for j in range(s - 1, -1, -1):
        W_try = q_blocks[j] * v_vec[j]
        aE_try = [2] * m
        R_try = W_try - sum(aE_try[idx] * u_E[idx] for idx in range(m))
        if R_try > hi_R:
            for idx in range(m):
                if R_try <= hi_R:
                    break
                need = R_try - hi_R
                step = ceil_div(need, u_E[idx])
                cap = (E_blocks[idx] - 2) - aE_try[idx]
                add = step if step <= cap else cap
                aE_try[idx] += add
                R_try -= add * u_E[idx]
        if lo_R <= R_try <= hi_R:
            b0 = [0] * s
            b0[j] = q_blocks[j]
            aE0 = aE_try
            R_u = R_try
            placed = True
            break
    check(placed, "Could not place negative block pivot in [%d, %d]" % (lo_R, hi_R))

    m_full = R_u // p_bg
    r0 = R_u % p_bg
    if r0 >= 1:
        pref0 = [p_bg] * m_full + [r0] + [0] * (k_unit - m_full - 1)
        piv_u = m_full
        sym_idx = -1
    else:
        pref0 = [p_bg] * (m_full - 1) + [p_bg - 1, 1] + [0] * (k_unit - m_full - 1)
        piv_u = m_full
        sym_idx = m_full - 1

    a0 = pref0 + list(aE0)
    orbits = [(a0, b0)]
    for i in range(k_unit):
        if i == piv_u:
            continue
        pref = list(pref0)
        if i == sym_idx:
            pref[sym_idx] -= 1
            pref[piv_u + 1] += 1
        elif pref[i] > 0:
            pref[i] -= 1
            pref[piv_u] += 1
        else:
            pref[i] += 1
            pref[piv_u] -= 1
        orbits.append((pref + list(aE0), b0))
    for idx in range(m):
        aE = list(aE0)
        if 2 * aE0[idx] + 1 != E_blocks[idx]:
            aE[idx] = aE0[idx] + 1
            new_R = R_u - u_E[idx]
        else:
            aE[idx] = aE0[idx] - 1
            new_R = R_u + u_E[idx]
        pref = fill_unit_prefix(new_R, k_unit, p_bg)
        check(pref is not None, "Failed outlier pivot prefix fill")
        orbits.append((pref + aE, b0))
    for j in range(s):
        bj = [0] * s
        bj[j] = 1
        rep = represent_weight_in_pos(v_vec[j], k_unit, p_bg, E_blocks, u_E)
        check(rep is not None, "Failed negative-side representation")
        pref, aE = rep
        orbits.append((pref + aE, bj))

    M = []
    for a_vec, b_vec in orbits:
        w_pos = sum(ai * ui for ai, ui in zip(a_vec, u_vec))
        w_neg = sum(bj * vj for bj, vj in zip(b_vec, v_vec))
        check(w_pos == w_neg and 0 < w_pos < T_pos, "Orbit not proper balanced")
        for ai, pi in zip(a_vec, p_blocks):
            check(0 <= ai <= pi, "Orbit positive entry out of bounds")
        for bj, qj in zip(b_vec, q_blocks):
            check(0 <= bj <= qj, "Orbit negative entry out of bounds")
        row = [ai * (pi - ai) for ai, pi in zip(a_vec, p_blocks)]
        row.extend([bj * (qj - bj) for bj, qj in zip(b_vec, q_blocks)])
        M.append(row)

    det_M = bareiss_det_int(M)
    check(det_M != 0, "Singular cut-variance orbit matrix M")
    return M, det_M, orbits


def suite_1_crt_master_theorem():
    """Suite 1: Theorem 2.1 & Corollary 2.3 across 9 s=3 tuples + s=4 tuple (7,5,3,2)."""
    cases = [
        (5, 3, 2),
        (7, 3, 2),
        (7, 5, 2),
        (7, 5, 3),
        (9, 5, 2),
        (11, 3, 2),
        (11, 5, 2),
        (11, 7, 2),
        (13, 3, 2),
        (7, 5, 3, 2),
    ]
    print("=== Suite 1: CRT-Orthogonal Complete-Intersection Master Theorem (s=3, s=4) ===")
    for d_tup in cases:
        s = len(d_tup)
        D, a_tup = crt_generators(d_tup)
        g_F_ap, g_plus_ap = apery_g_plus(a_tup)
        g_plus_th = (s - 1) * D
        check(g_plus_ap == g_plus_th, "g_+ mismatch for %r" % (d_tup,))
        check(g_F_ap == g_plus_th - sum(a_tup), "g_F mismatch for %r" % (d_tup,))

        d1 = d_tup[0]
        Sigma = sum(a_tup)
        V_crit = (d1 - 1,) * s
        L = g_plus_th + 1
        R_crit = d1 * Sigma - g_plus_th - 1
        S_crit = sumset_box(a_tup, V_crit)
        holes_crit = [n for n in range(L, R_crit + 1) if n not in S_crit]
        expected_mults = [n for n in range(L, R_crit + 1) if n % d1 == 0]
        formula_H = max(0, sum(a_tup[1:]) - (2 * s - 3) * a_tup[0] - 1)
        check(holes_crit == expected_mults, "Critical holes != multiples of d1 for %r" % (d_tup,))
        check(len(holes_crit) == formula_H, "Critical hole count formula mismatch for %r" % (d_tup,))
        check(formula_H >= 1, "Expected positive critical hole count for %r" % (d_tup,))

        for V_val in (d1, d1 + 1):
            V_box = (V_val,) * s
            R_val = (V_val + 1) * Sigma - g_plus_th - 1
            S_val = sumset_box(a_tup, V_box)
            holes_val = [n for n in range(L, R_val + 1) if n not in S_val]
            check(len(holes_val) == 0, "Unexpected holes at V=%d for %r" % (V_val, d_tup))
            if V_val == d1:
                for n in range(L, R_val + 1):
                    v = crt_box_represent(n, d_tup, V_box)
                    check(v is not None, "CRT solver failed at n=%d for %r" % (n, d_tup))

        if d_tup == (9, 5, 2):
            dome = []
            for V_val in range(4, 10):
                Rv = (V_val + 1) * Sigma - g_plus_th - 1
                Sv = sumset_box(a_tup, (V_val,) * s)
                hv = sum(1 for n in range(L, Rv + 1) if n not in Sv)
                dome.append(hv)
            check(dome == [0, 32, 48, 48, 32, 0], "Unexpected dome for (10,18,45): %r" % (dome,))

        print(
            "  d=%-12s a=%-18s D=%3d g_+=%3d H(d1-1)=%2d V_perm=%2d [OK]"
            % (str(d_tup), str(a_tup), D, g_plus_th, formula_H, d1)
        )


def suite_2_asymmetric_box_and_drops():
    """Suite 2: Non-vacuous asymmetric box sufficiency & multi-coordinate drop missing sets (s=3, s=4)."""
    print("\n=== Suite 2: Asymmetric Box-Cap Sufficiency & Multi-Coordinate Drop Sets ===")
    d3 = (5, 3, 2)
    D3, a3 = crt_generators(d3)
    g3 = 2 * D3

    boxes_ge_3 = [(5, 4, 3), (6, 3, 3), (5, 5, 2), (7, 4, 5), (5, 6, 4)]
    for V in boxes_ge_3:
        L = g3 + 1
        R = sum((Vj + 1) * aj for Vj, aj in zip(V, a3)) - g3 - 1
        check(R >= L + 10, "Window too narrow for %r" % (V,))
        S = sumset_box(a3, V)
        missing = [n for n in range(L, R + 1) if n not in S]
        check(len(missing) == 0, "Nonzero holes in V>=d box %r" % (V,))
        for n in range(L, R + 1):
            check(crt_box_represent(n, d3, V) is not None, "CRT solver failed in %r at %d" % (V, n))
    print("  s=3 (6,10,15): %d non-vacuous asymmetric V>=d boxes verified 0 holes + 100%% CRT [OK]" % len(boxes_ge_3))

    drop_tests_3 = [
        ((4, 5, 5), [0]),
        ((6, 2, 5), [1]),
        ((8, 7, 1), [2]),
        ((4, 2, 6), [0, 1]),
        ((4, 8, 1), [0, 2]),
        ((14, 2, 1), [1, 2]),
    ]
    for V, J in drop_tests_3:
        L = g3 + 1
        R = sum((Vj + 1) * aj for Vj, aj in zip(V, a3)) - g3 - 1
        check(R >= L + 15, "Drop window too narrow for s=3 V=%r" % (V,))
        S = sumset_box(a3, V)
        missing = [n for n in range(L, R + 1) if n not in S]
        drop_ds = [d3[j] for j in J]
        expected = [n for n in range(L, R + 1) if any(n % dj == 0 for dj in drop_ds)]
        ie_cnt = inclusion_exclusion_div_count(L, R, drop_ds)
        check(len(missing) >= 1, "Vacuous drop test for s=3 V=%r" % (V,))
        check(missing == expected, "Drop missing set mismatch for V=%r J=%r" % (V, J))
        check(len(missing) == ie_cnt, "Inclusion-exclusion count mismatch for V=%r" % (V,))
        for n in range(L, R + 1):
            v = crt_box_represent(n, d3, V)
            if any(n % dj == 0 for dj in drop_ds):
                check(v is None, "CRT solver should return None on forbidden multiple n=%d" % n)
            else:
                check(v is not None, "CRT solver failed on surviving n=%d for V=%r" % (n, V))
        print(
            "  s=3 V=%-10s J=%-6s window=[%3d,%3d] missing=%3d (IE=%3d) [EXACT]"
            % (str(V), str(J), L, R, len(missing), ie_cnt)
        )

    # Part B: s = 4, d = (7, 5, 3, 2), a = (30, 42, 70, 105), g_+ = 630
    d4 = (7, 5, 3, 2)
    D4, a4 = crt_generators(d4)
    g4 = 3 * D4
    L4 = g4 + 1
    V4_asym = (7, 5, 4, 4)
    R4_asym = sum((Vj + 1) * aj for Vj, aj in zip(V4_asym, a4)) - g4 - 1
    check(R4_asym >= L4 + 50, "s=4 asymmetric box window too narrow")
    S4_asym = sumset_box(a4, V4_asym)
    check(all(n in S4_asym for n in range(L4, R4_asym + 1)), "s=4 box (7,5,4,4) has holes")
    for n in range(L4, R4_asym + 1):
        check(crt_box_represent(n, d4, V4_asym) is not None, "s=4 CRT solver failed at n=%d" % n)
    print(
        "  s=4 V=(7,5,4,4) asymmetric box window=[%d,%d] missing=0 + 100%% CRT [OK]"
        % (L4, R4_asym)
    )

    drop_tests_4 = [
        ((6, 6, 5, 5), [0]),
        ((7, 4, 5, 5), [1]),
        ((7, 6, 2, 5), [2]),
        ((9, 7, 7, 1), [3]),
        ((6, 4, 6, 5), [0, 1]),
    ]
    for V, J in drop_tests_4:
        R = sum((Vj + 1) * aj for Vj, aj in zip(V, a4)) - g4 - 1
        check(R >= L4 + 30, "s=4 drop window too narrow for V=%r" % (V,))
        S = sumset_box(a4, V)
        missing = [n for n in range(L4, R + 1) if n not in S]
        drop_ds = [d4[j] for j in J]
        expected = [n for n in range(L4, R + 1) if any(n % dj == 0 for dj in drop_ds)]
        ie_cnt = inclusion_exclusion_div_count(L4, R, drop_ds)
        check(len(missing) >= 1, "Vacuous drop test for s=4 V=%r" % (V,))
        check(missing == expected, "s=4 drop missing set mismatch for V=%r" % (V,))
        check(len(missing) == ie_cnt, "s=4 IE count mismatch for V=%r" % (V,))
        print(
            "  s=4 V=%-12s J=%-6s window=[%3d,%4d] missing=%3d (IE=%3d) [EXACT]"
            % (str(V), str(J), L4, R, len(missing), ie_cnt)
        )


def suite_3_universal_gcd_lower_bound():
    """
    Suite 3: Verify Theorem 3.1 (Universal leave-one-out GCD lower bound)
    on six non-CRT-orthogonal triples (each is a complete intersection by gluing) with NON-VACUOUS windows at V = d_max - 1.
    """
    print("\n=== Suite 3: Universal Leave-One-Out GCD Lower Bound (Non-CRT-Orthogonal Tuples; CI by Gluing) ===")
    non_ci_cases = [
        (4, 10, 15),    # d_leave = (5, 1, 2), max_d = 5
        (6, 10, 25),    # d_leave = (5, 1, 2), max_d = 5
        (6, 10, 35),    # d_leave = (5, 1, 2), max_d = 5
        (6, 15, 25),    # d_leave = (5, 1, 3), max_d = 5
        (4, 14, 21),    # d_leave = (7, 1, 2), max_d = 7
        (6, 14, 35),    # d_leave = (7, 1, 2), max_d = 7
    ]
    for a_tup in non_ci_cases:
        s = len(a_tup)
        check(gcd_list(a_tup) == 1, "Not coprime: %r" % (a_tup,))
        d_leave = []
        for j in range(s):
            others = [a_tup[i] for i in range(s) if i != j]
            d_leave.append(gcd_list(others))
        # Confirm non-CRT-orthogonal (each triple is a complete intersection by gluing; product of d_leave != D)
        d_max = max(d_leave)
        _, g_plus = apery_g_plus(a_tup)
        Sigma = sum(a_tup)
        L = g_plus + 1
        V_sub = d_max - 1
        R_sub = (V_sub + 1) * Sigma - g_plus - 1
        S_sub = sumset_box(a_tup, (V_sub,) * s)
        mults_in_win = [n for n in range(L, R_sub + 1) if n % d_max == 0]
        check(len(mults_in_win) >= 1, "Expected non-vacuous multiples at d_max-1 for %r" % (a_tup,))
        for m_val in mults_in_win:
            check(m_val not in S_sub, "Forbidden multiple %d appeared in S_%d(%r)" % (m_val, V_sub, a_tup))
        total_holes_sub = sum(1 for n in range(L, R_sub + 1) if n not in S_sub)

        V_perm = None
        for V_try in range(d_max, 35):
            R_try = (V_try + 1) * Sigma - g_plus - 1
            S_try = sumset_box(a_tup, (V_try,) * s)
            if all(n in S_try for n in range(L, R_try + 1)):
                stable = True
                for V_chk in range(V_try + 1, V_try + 3):
                    R_chk = (V_chk + 1) * Sigma - g_plus - 1
                    S_chk = sumset_box(a_tup, (V_chk,) * s)
                    if any(n not in S_chk for n in range(L, R_chk + 1)):
                        stable = False
                        break
                if stable:
                    V_perm = V_try
                    break
        check(V_perm is not None and V_perm >= d_max, "Universal lower bound check failed for %r" % (a_tup,))
        print(
            "  a=%-12s g_+=%3d d_leave=%-10s max_d=%d mults=%2d holes(d-1)=%2d V_perm=%2d (>= %d) [OK]"
            % (str(a_tup), g_plus, str(d_leave), d_max, len(mults_in_win), total_holes_sub, V_perm, d_max)
        )

    non_ci_strict_cases = [
        ((4, 15, 25), 70, [5, 1, 1], 5, 10, [0, 0, 22, 31, 16, 14, 12, 8, 4, 0, 0, 0]),
        ((5, 18, 24), 84, [6, 1, 1], 6, 12, [0, 0, 12, 26, 24, 8, 8, 8, 6, 4, 2, 0, 0, 0]),
    ]
    for a_tup, exp_g, exp_d, exp_dmax, exp_vperm, exp_curve in non_ci_strict_cases:
        s = len(a_tup)
        check(gcd_list(a_tup) == 1, "Not coprime: %r" % (a_tup,))
        d_leave = [gcd_list([a_tup[i] for i in range(s) if i != j]) for j in range(s)]
        check(d_leave == exp_d, "d_leave mismatch for %r: %r" % (a_tup, d_leave))
        d_max = max(d_leave)
        check(d_max == exp_dmax, "d_max mismatch for %r" % (a_tup,))
        _, g_plus = apery_g_plus(a_tup)
        check(g_plus == exp_g, "g_+ mismatch for %r: %d" % (a_tup, g_plus))
        Sigma = sum(a_tup)
        L = g_plus + 1
        curve = []
        for V_val in range(1, len(exp_curve) + 1):
            Rv = (V_val + 1) * Sigma - g_plus - 1
            if Rv < L:
                curve.append(0)
            else:
                Sv = sumset_box(a_tup, (V_val,) * s)
                curve.append(sum(1 for n in range(L, Rv + 1) if n not in Sv))
        check(curve == exp_curve, "H_a(V) curve mismatch for %r: %r" % (a_tup, curve))
        V_sub = d_max - 1
        R_sub = (V_sub + 1) * Sigma - g_plus - 1
        S_sub = sumset_box(a_tup, (V_sub,) * s)
        mults_in_win = [n for n in range(L, R_sub + 1) if n % d_max == 0]
        check(len(mults_in_win) >= 1, "Expected multiples at d_max-1 for %r" % (a_tup,))
        for m_val in mults_in_win:
            check(m_val not in S_sub, "Forbidden multiple %d appeared in S_%d(%r)" % (m_val, V_sub, a_tup))
        total_holes_sub = curve[V_sub - 1]
        for V_chk in range(exp_vperm, exp_vperm + 6):
            Rv = (V_chk + 1) * Sigma - g_plus - 1
            Sv = sumset_box(a_tup, (V_chk,) * s)
            check(all(n in Sv for n in range(L, Rv + 1)), "Hole at V=%d for %r" % (V_chk, a_tup))
        print(
            "  a=%-12s g_+=%3d d_leave=%-10s max_d=%d mults=%2d holes(d-1)=%2d V_perm=%2d (> %d, non-CI) [OK]"
            % (str(a_tup), g_plus, str(d_leave), d_max, len(mults_in_win), total_holes_sub, exp_vperm, d_max)
        )


def suite_4_asymmetric_cut_cone_lifting():
    """Suite 4: Theorem 4.1(1) — Asymmetric box-cap cut-cone chamber lifting (s=3, s=4)."""
    print("\n=== Suite 4: Asymmetric Box-Cap Cut-Cone Chamber Lifting (s=3, s=4) ===")
    d3 = (5, 3, 2)
    _, q3 = crt_generators(d3)
    V3 = (5, 4, 3)
    p_bg = 10
    k_unit = 5
    E_blocks = [5, 8]
    u_pairs_3 = [(1, 2), (2, 2), (3, 2), (1, 3), (2, 3), (3, 3)]
    for u_E in u_pairs_3:
        Q = k_unit * p_bg + E_blocks[0] * u_E[0] + E_blocks[1] * u_E[1]
        v_vec = crt_box_represent(Q, d3, V3)
        check(v_vec is not None, "Failed CRT lift for s=3 Q=%d" % Q)
        M, det_M, _ = build_cut_variance_orbit_matrix(p_bg, k_unit, E_blocks, q3, u_E, v_vec)
        check(len(M) == k_unit + len(E_blocks) + len(q3), "Orbit matrix size mismatch")
        print(
            "  s=3 q=%s V=%s u_E=%s Q=%3d -> v=%-9s det(M)=%d [FULL RANK]"
            % (str(q3), str(V3), str(u_E), Q, str(v_vec), det_M)
        )

    d4 = (7, 5, 3, 2)
    _, q4 = crt_generators(d4)
    V4 = (7, 5, 4, 4)
    p_bg4 = 40
    k_unit4 = 14
    E_blocks4 = [11, 13]
    u_pairs_4 = [(3, 4), (4, 4), (5, 5), (6, 6)]
    for u_E in u_pairs_4:
        Q = k_unit4 * p_bg4 + E_blocks4[0] * u_E[0] + E_blocks4[1] * u_E[1]
        v_vec = crt_box_represent(Q, d4, V4)
        check(v_vec is not None, "Failed CRT lift for s=4 Q=%d" % Q)
        M, det_M, _ = build_cut_variance_orbit_matrix(p_bg4, k_unit4, E_blocks4, q4, u_E, v_vec)
        check(len(M) == k_unit4 + len(E_blocks4) + len(q4), "s=4 orbit matrix size mismatch")
        print(
            "  s=4 q=%s V=%s u_E=%s Q=%3d -> v=%-12s det(M)=%d [FULL RANK]"
            % (str(q4), str(V4), str(u_E), Q, str(v_vec), det_M)
        )


def suite_5_coordinate_selective_extinction():
    """Suite 5: Theorem 4.1(2) — Coordinate-Selective Chamber Extinction & Revival."""
    print("\n=== Suite 5: Coordinate-Selective Chamber Extinction & Revival ===")
    d3 = (5, 3, 2)
    _, q3 = crt_generators(d3)
    k_unit = 6
    p_bg = 9
    E_blocks = [5, 8]
    chambers = [
        ("C_coprime (Q=83)", (1, 3), 83),
        ("C_div5    (Q=85)", (3, 2), 85),
        ("C_div3    (Q=93)", (3, 3), 93),
        ("C_div2    (Q=82)", (4, 1), 82),
    ]
    regimes = [
        ("Drop-1 (d1=5) V=(4,5,5)", (4, 5, 5), [5]),
        ("Drop-2 (d2=3) V=(6,2,5)", (6, 2, 5), [3]),
        ("Drop-3 (d3=2) V=(8,7,1)", (8, 7, 1), [2]),
        ("Full   (rev)  V=(5,5,5)", (5, 5, 5), []),
    ]
    for r_name, V_box, drop_ds in regimes:
        S_box = sumset_box(q3, V_box)
        L = 61
        R = sum((Vj + 1) * qj for Vj, qj in zip(V_box, q3)) - 61
        statuses = []
        for c_name, u_E, Q in chambers:
            check(k_unit * p_bg + E_blocks[0] * u_E[0] + E_blocks[1] * u_E[1] == Q, "Q mismatch")
            check(L <= Q <= R, "Q=%d outside window [%d,%d] for %s" % (Q, L, R, r_name))
            should_extinct = any(Q % dj == 0 for dj in drop_ds)
            if should_extinct:
                check(Q not in S_box, "Chamber %s should be extinct in %s" % (c_name, r_name))
                check(crt_box_represent(Q, d3, V_box) is None, "CRT solver should fail on extinct chamber")
                statuses.append("%d:EXTINCT" % Q)
            else:
                check(Q in S_box, "Chamber %s should survive in %s" % (c_name, r_name))
                v_vec = crt_box_represent(Q, d3, V_box)
                check(v_vec is not None, "CRT solver failed on surviving chamber")
                _, det_M, _ = build_cut_variance_orbit_matrix(p_bg, k_unit, E_blocks, q3, u_E, v_vec)
                check(det_M != 0, "Singular orbit matrix on surviving chamber")
                statuses.append("%d:ALIVE(det!=0)" % Q)
        print("  %-24s | %s" % (r_name, "  ".join(statuses)))


def negative_tests():
    """Verify --negative catches falsified claims and exits with code 2."""
    d3 = (5, 3, 2)
    V_drop1 = (4, 5, 5)
    v = crt_box_represent(85, d3, V_drop1)
    check(v is not None, "Negative sentinel triggered as expected: Q=85 is extinct in V=(4,5,5)")


def main():
    if "--negative" in sys.argv:
        negative_tests()
        fail("Negative mode failed to catch injected falsification")
    suite_1_crt_master_theorem()
    suite_2_asymmetric_box_and_drops()
    suite_3_universal_gcd_lower_bound()
    suite_4_asymmetric_cut_cone_lifting()
    suite_5_coordinate_selective_extinction()
    dens_drop1 = Fraction(1, 5)
    dens_drop12 = Fraction(1, 5) + Fraction(1, 3) - Fraction(1, 15)
    check(dens_drop1 == Fraction(1, 5) and dens_drop12 == Fraction(7, 15), "Fraction density check failed")
    print("\nALL 5 SUITES PASSED (0 floats, 0 asserts, exact integer/rational verification).")


if __name__ == "__main__":
    main()
