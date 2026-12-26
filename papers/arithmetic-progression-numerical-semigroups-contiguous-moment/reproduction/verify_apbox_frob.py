#!/usr/bin/env python3
"""
Standalone exact rational and integer verifier for:
  Arithmetic-Progression Numerical Semigroups, Contiguous-Moment Zonotopes,
  and Endpoint-Controlled Box-Cap Frobenius Windows (Version 1.0.2).

Zero external dependencies (uses only stdlib 'fractions' and 'sys').
Zero floating-point operations; zero 'assert' statements (safe under -O).
Run modes:
  python3 -I -S -B verify_apbox_frob.py
  python3 -I -S -B -O verify_apbox_frob.py
  python3 -I -S -B verify_apbox_frob.py --negative
Any unrecognized CLI argument exits with code 2.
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


def ceil_div(num, den):
    if den <= 0:
        fail("Non-positive denominator in ceil_div")
    return (num + den - 1) // den


def ceil_frac(f):
    """Exact ceiling of a Fraction without floats."""
    return -((-f.numerator) // f.denominator)


def floor_frac(f):
    """Exact floor of a Fraction without floats."""
    return f.numerator // f.denominator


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


def ap_tuple(m, d, s):
    return tuple(m + j * d for j in range(s))


def roberts_g_plus(m, d, s):
    """Exact Roberts (1956) Frobenius number g_F(a) and positive-coordinate g_+(a)."""
    g_F = ((m - 2) // (s - 1)) * m + (m - 1) * d
    Sigma_1 = s * m + (s * (s - 1) // 2) * d
    return g_F, Sigma_1, g_F + Sigma_1


def apery_g_plus(a_tup):
    """Independent pure-integer Apery relaxation for g_F(a) and g_+(a)."""
    a_max = max(a_tup)
    others = [x for x in a_tup if x != a_max]
    INF = 10 ** 18
    dist = [INF] * a_max
    dist[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(a_max):
            if dist[r] == INF:
                continue
            cur = dist[r]
            for x in others:
                nr = (r + x) % a_max
                nd = cur + x
                if nd < dist[nr]:
                    dist[nr] = nd
                    changed = True
    for r in range(a_max):
        check(dist[r] < INF, "Tuple is not coprime")
    g_F = max(dist) - a_max
    return g_F, g_F + sum(a_tup)


def sumset_box(a_tup, V_tup):
    """Exact brute-force box-capped positive sumset S_V(a)."""
    s = {0}
    for aj, Vj in zip(a_tup, V_tup):
        nxt = set()
        for x in s:
            for v in range(1, Vj + 1):
                nxt.add(x + aj * v)
        s = nxt
    return s


def w_bounds(V_tup, T):
    """Exact greedy [W_min(T), W_max(T)] for fixed coordinate sum T in box B(V)."""
    s = len(V_tup)
    rem = T - s
    v_min = [1] * s
    for j in range(s):
        add = rem if rem < (V_tup[j] - 1) else (V_tup[j] - 1)
        v_min[j] += add
        rem -= add
    W_min = sum(j * v_min[j] for j in range(s))

    rem = T - s
    v_max = [1] * s
    for j in range(s - 1, -1, -1):
        add = rem if rem < (V_tup[j] - 1) else (V_tup[j] - 1)
        v_max[j] += add
        rem -= add
    W_max = sum(j * v_max[j] for j in range(s))
    return W_min, W_max, v_min, v_max


def construct_box_witness_for_TW(V_tup, T, W):
    """
    Construct an explicit box vector v in prod [1, V_j] with sum(v_j) = T
    and sum(j * v_j) = W, assuming V_1,...,V_{s-2} >= 2 and W in [W_min(T), W_max(T)].
    Uses exact greedy right-shift from v_min.
    """
    s = len(V_tup)
    if T < s or T > sum(V_tup):
        return None
    W_min, W_max, v_min, _ = w_bounds(V_tup, T)
    if W < W_min or W > W_max:
        return None
    v = list(v_min)
    rem_W = W - W_min
    while rem_W > 0:
        moved = False
        for k in range(s - 1, 0, -1):
            cap_k = V_tup[k] - v[k]
            if cap_k <= 0:
                continue
            for j in range(0, k):
                avail_j = v[j] - 1
                if avail_j <= 0:
                    continue
                step = k - j
                if step <= rem_W:
                    max_units = rem_W // step
                    units = avail_j if avail_j < cap_k else cap_k
                    if max_units < units:
                        units = max_units
                    v[j] -= units
                    v[k] += units
                    rem_W -= units * step
                    moved = True
                    break
            if moved:
                break
        if not moved:
            return None
    check(sum(v) == T, "Witness T mismatch")
    check(sum(j * v[j] for j in range(s)) == W, "Witness W mismatch")
    for j in range(s):
        check(1 <= v[j] <= V_tup[j], "Witness out of box bounds")
    return tuple(v)


def piecewise_f_inv(m, d, V_tup, N, mode):
    """Exact Fraction inverse of f_min(T) (mode='min') or f_max(T) (mode='max')."""
    s = len(V_tup)
    T0 = Fraction(s)
    W0 = Fraction(s * (s - 1) // 2)
    cur_N = m * T0 + d * W0
    cur_T = T0
    if N < cur_N:
        return None
    order = range(s) if mode == "min" else range(s - 1, -1, -1)
    for j in order:
        K = V_tup[j] - 1
        slope = m + j * d
        next_N = cur_N + K * slope
        if N <= next_N:
            return cur_T + Fraction(N - cur_N, slope)
        cur_N = next_N
        cur_T += K
    return None


def solve_ap_box(m, d, V_tup, N):
    """
    Exact constructive solver for a.v = N in B(V) for AP tuple a = (m, ..., m+(s-1)d)
    with V_1, ..., V_{s-2} >= 2. Returns v in B(V) or None if N is not representable.
    """
    t_lo = piecewise_f_inv(m, d, V_tup, N, "max")
    t_hi = piecewise_f_inv(m, d, V_tup, N, "min")
    if t_lo is None or t_hi is None:
        return None
    c_lo = ceil_frac(t_lo)
    f_hi = floor_frac(t_hi)
    if c_lo > f_hi:
        return None
    if d == 1:
        T_cand = c_lo
    else:
        r_target = (mod_inv(m, d) * (N % d)) % d
        offset = (r_target - (c_lo % d)) % d
        T_cand = c_lo + offset
    if T_cand > f_hi:
        return None
    W_cand = (N - m * T_cand) // d
    check(m * T_cand + d * W_cand == N, "Lattice line arithmetic mismatch")
    v = construct_box_witness_for_TW(V_tup, T_cand, W_cand)
    check(v is not None, "Constructive witness failed on valid lattice point")
    a_tup = ap_tuple(m, d, len(V_tup))
    check(sum(aj * vj for aj, vj in zip(a_tup, v)) == N, "Dot product mismatch")
    return v


def V_ap_bound(m, d, s):
    """Closed-form endpoint-cap sufficiency threshold V_AP(m, d, s) = 1 + d + ceil(m / (s-1))."""
    return 1 + d + ceil_div(m, s - 1)


def V_last_bound(m, d, s, V0):
    """Minimal upper-endpoint cap V_{s-1} = 1 + ceil(m*(V0-1)/(m+(s-1)*d)) (automatically >= 2 for V0 >= 2)."""
    check(V0 >= 2, "V0 must be at least 2 in V_last_bound")
    return 1 + ceil_div(m * (V0 - 1), m + (s - 1) * d)


def bareiss_det(mat):
    """Exact fraction-free Bareiss integer determinant."""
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
    m_e = len(E_blocks)
    a_E = [0] * m_e
    rem = target
    for idx in range(m_e):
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
    """Construct (r+s)x(r+s) quadratic cut-variance orbit matrix M via unit-prefix pivot."""
    m_e = len(E_blocks)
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
        aE_try = [2] * m_e
        R_try = W_try - sum(aE_try[idx] * u_E[idx] for idx in range(m_e))
        if R_try > hi_R:
            for idx in range(m_e):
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
        elif pref[i] == p_bg:
            pref[i] -= 1
            if pref[piv_u] < p_bg:
                pref[piv_u] += 1
            else:
                pref[piv_u + 1] += 1
        else:
            pref[i] += 1
            if pref[piv_u] > 1:
                pref[piv_u] -= 1
            else:
                pref[piv_u - 1] -= 1
        orbits.append((pref + list(aE0), list(b0)))

    for idx in range(m_e):
        aE_pert = list(aE0)
        aE_pert[idx] += 1
        rem_u = R_u - u_E[idx]
        pref_p = fill_unit_prefix(rem_u, k_unit, p_bg)
        check(pref_p is not None, "Failed positive outlier perturbation")
        orbits.append((pref_p + aE_pert, list(b0)))

    for j in range(s):
        b_j = [0] * s
        b_j[j] = 1
        rep = represent_weight_in_pos(v_vec[j], k_unit, p_bg, E_blocks, u_E)
        check(rep is not None, "Failed negative block representation for j=%d" % j)
        pref_j, aE_j = rep
        orbits.append((pref_j + aE_j, b_j))

    r_tot = k_unit + m_e
    dim = r_tot + s
    check(len(orbits) == dim, "Orbit count mismatch")
    M = []
    for a_vec, b_vec in orbits:
        lhs = sum(ai * ui for ai, ui in zip(a_vec, u_vec))
        rhs = sum(bj * vj for bj, vj in zip(b_vec, v_vec))
        check(lhs == rhs, "Orbit cut not balanced: %d != %d" % (lhs, rhs))
        for i in range(r_tot):
            check(0 <= a_vec[i] <= p_blocks[i], "Positive orbit entry out of range")
        for j in range(s):
            check(0 <= b_vec[j] <= q_blocks[j], "Negative orbit entry out of range")
        row = [a_vec[i] * (p_blocks[i] - a_vec[i]) for i in range(r_tot)]
        row.extend([b_vec[j] * (q_blocks[j] - b_vec[j]) for j in range(s)])
        M.append(row)
    det_val = bareiss_det(M)
    return M, det_val


def suite_1_tslice_zonotope():
    """
    Suite 1: Verify Theorem 2.1 (T-Slice Contiguous-Moment Zonotope Theorem) and
    constructive witness solver across all boxes V in {2, 3, 4}^s for s = 3, 4, 5,
    plus counterexample when an interior capacity drops to V_j = 1.
    """
    print("=== Suite 1: T-Slice Contiguous-Moment Zonotope Theorem ===")
    total_boxes = 0
    total_lattice_pts = 0
    for s in (3, 4, 5):
        boxes = [()]
        for _ in range(s):
            nxt = []
            for b in boxes:
                for val in (2, 3, 4):
                    nxt.append(b + (val,))
            boxes = nxt
        for V_tup in boxes:
            total_boxes += 1
            if s <= 4:
                by_T = {}
                vecs = [()]
                for Vj in V_tup:
                    nxt = []
                    for v in vecs:
                        for x in range(1, Vj + 1):
                            nxt.append(v + (x,))
                    vecs = nxt
                for v in vecs:
                    T = sum(v)
                    W = sum(j * v[j] for j in range(s))
                    if T not in by_T:
                        by_T[T] = set()
                    by_T[T].add(W)
                for T in range(s, sum(V_tup) + 1):
                    wmin, wmax, _, _ = w_bounds(V_tup, T)
                    check(by_T[T] == set(range(wmin, wmax + 1)), "T-slice non-contiguous")
                    for W in range(wmin, wmax + 1):
                        total_lattice_pts += 1
                        w_vec = construct_box_witness_for_TW(V_tup, T, W)
                        check(w_vec is not None, "Witness failed")
            else:
                for T in range(s, sum(V_tup) + 1):
                    wmin, wmax, _, _ = w_bounds(V_tup, T)
                    for W in range(wmin, wmax + 1):
                        total_lattice_pts += 1
                        w_vec = construct_box_witness_for_TW(V_tup, T, W)
                        check(w_vec is not None, "Witness failed for s=5")

    check(total_boxes == 351, "Expected 351 boxes, got %d" % total_boxes)
    check(total_lattice_pts == 26703, "Expected 26703 lattice points, got %d" % total_lattice_pts)

    by_T_bad = {}
    for v0 in range(1, 4):
        for v1 in range(1, 2):
            for v2 in range(1, 4):
                T = v0 + v1 + v2
                W = v1 + 2 * v2
                by_T_bad.setdefault(T, set()).add(W)
    check(by_T_bad[4] == {3, 5}, "Expected non-contiguous slice {3, 5} for V=(3,1,3) at T=4")
    print(
        "  Verified %d boxes across s=3,4,5 (%d lattice points constructively witnessed); "
        "interior V_1=1 counterexample V=(3,1,3) misses W=4 at T=4 [EXACT]"
        % (total_boxes, total_lattice_pts)
    )


# Hardcoded Table 1 reference values (manuscript-code drift guard)
EXPECTED_TABLE_1 = {
    (3, 5, 2): (34, 5, 6, (6, 2, 4), (35, 66), Fraction(20, 9)),
    (3, 7, 3): (62, 7, 8, (8, 2, 5), (63, 108), Fraction(42, 13)),
    (4, 5, 2): (45, 4, 5, (5, 2, 2, 3), (46, 76), Fraction(24, 11)),
    (4, 7, 3): (71, 6, 7, (7, 2, 2, 4), (72, 133), Fraction(27, 8)),
    (5, 5, 3): (67, 5, 6, (6, 2, 2, 2, 3), (68, 134), Fraction(60, 17)),
    (5, 7, 2): (74, 4, 5, (5, 2, 2, 2, 3), (75, 126), Fraction(32, 15)),
    (6, 7, 3): (112, 5, 6, (6, 2, 2, 2, 2, 3), (113, 198), Fraction(75, 22)),
    (6, 11, 2): (127, 5, 6, (6, 2, 2, 2, 2, 4), (128, 246), Fraction(50, 21)),
}


def suite_2_uniform_ap_bound():
    """
    Suite 2: Verify closed-form uniform sufficiency bound V_AP(m,d,s) = 1 + d + ceil(m/(s-1))
    vs. exact V_perm(a) across 35 non-CI AP semigroups in s = 3, 4, 5, 6,
    with hardcoded Table 1 assertions.
    """
    print("\n=== Suite 2: Uniform AP Sufficiency Bound V_AP vs. Exact V_perm (s=3,4,5,6) ===")
    cases = [
        (3, 3, 2), (3, 5, 1), (3, 5, 2), (3, 5, 3), (3, 5, 4),
        (3, 7, 2), (3, 7, 3), (3, 7, 4), (3, 9, 2), (3, 9, 4),
        (4, 4, 1), (4, 4, 3), (4, 5, 1), (4, 5, 2), (4, 5, 3),
        (4, 5, 4), (4, 7, 2), (4, 7, 3), (4, 8, 3), (4, 9, 2),
        (5, 5, 1), (5, 5, 2), (5, 5, 3), (5, 5, 4), (5, 7, 2),
        (5, 7, 3), (5, 8, 3), (5, 9, 2), (5, 10, 3), (5, 11, 2),
        (6, 6, 1), (6, 7, 2), (6, 7, 3), (6, 8, 3), (6, 11, 2),
    ]
    max_gap = 0
    for s, m, d in cases:
        check(gcd_int(m, d) == 1, "Non-coprime AP parameters")
        a = ap_tuple(m, d, s)
        g_F, Sigma_1, g_plus = roberts_g_plus(m, d, s)
        g_F_ap, g_plus_ap = apery_g_plus(a)
        check(g_F == g_F_ap and g_plus == g_plus_ap, "Roberts vs Apery mismatch for %r" % (a,))

        lo_gcds = [gcd_list([a[i] for i in range(s) if i != j]) for j in range(s)]
        check(all(g == 1 for g in lo_gcds), "Expected all leave-one-out GCDs = 1 for %r" % (a,))

        V_ap = V_ap_bound(m, d, s)
        V_vec = (V_ap,) * s
        Sigma_V = sum(aj * V_ap for aj in a)
        L = g_plus + 1
        R_pal = Sigma_V - g_F - 1
        check(L <= R_pal, "Empty window at V_AP for %r" % (a,))
        for N in range(L, R_pal + 1):
            v = solve_ap_box(m, d, V_vec, N)
            check(v is not None, "Solver failed at V_AP for %r, N=%d" % (a, N))

        V_perm = V_ap
        for V_try in range(V_ap - 1, 1, -1):
            Sigma_try = sum(aj * V_try for aj in a)
            R_try = Sigma_try - g_F - 1
            if L > R_try:
                break
            ok = True
            for N in range(L, R_try + 1):
                if solve_ap_box(m, d, (V_try,) * s, N) is None:
                    ok = False
                    break
            if not ok:
                break
            V_perm = V_try
        gap = V_ap - V_perm
        if gap > max_gap:
            max_gap = gap
        check(gap == 1, "Expected V_AP - V_perm == 1 for %r, got %d" % (a, gap))
        if (s, m, d) in EXPECTED_TABLE_1:
            exp_gp, exp_vp, exp_vap, _, _, _ = EXPECTED_TABLE_1[(s, m, d)]
            check(g_plus == exp_gp, "Table 1 g_+ mismatch for %r" % (a,))
            check(V_perm == exp_vp, "Table 1 V_perm mismatch for %r" % (a,))
            check(V_ap == exp_vap, "Table 1 V_AP mismatch for %r" % (a,))
            print(
                "  s=%d a=%-24s g_+=%3d V_perm=%d V_AP=%d (gap=%d) I_pal=[%3d,%4d] [0 HOLES]"
                % (s, str(a), g_plus, V_perm, V_ap, gap, L, R_pal)
            )
    check(max_gap == 1, "Expected max_gap == 1")
    print("  All %d non-CI AP tuples verified: 0 holes at V_AP, V_AP - V_perm = 1 on all %d cases [EXACT]" % (len(cases), len(cases)))


def suite_3_asymmetric_endpoint_control():
    """
    Suite 3: Verify Theorem 3.2 (Endpoint-Controlled Asymmetric Box-Cap Sufficiency) on
    extreme minimal-interior boxes V = (V_AP, 2, ..., 2, V_last) across s = 3, 4, 5, 6,
    with hardcoded Table 1 assertions, plus interior-mobility failure check.
    """
    print("\n=== Suite 3: Endpoint-Controlled Asymmetric Boxes (Interior V_j = 2) ===")
    cases = [
        (3, 5, 2), (3, 7, 3), (3, 9, 4),
        (4, 5, 2), (4, 7, 3), (4, 9, 2),
        (5, 5, 3), (5, 7, 2), (5, 9, 4),
        (6, 7, 3), (6, 11, 2),
    ]
    for s, m, d in cases:
        a = ap_tuple(m, d, s)
        g_F, Sigma_1, g_plus = roberts_g_plus(m, d, s)
        V0 = V_ap_bound(m, d, s)
        Vlast = V_last_bound(m, d, s, V0)
        V_asym = (V0,) + (2,) * (s - 2) + (Vlast,)
        Sigma_V = sum(aj * vj for aj, vj in zip(a, V_asym))
        L = g_plus + 1
        R_pal = Sigma_V - g_F - 1
        check(L <= R_pal, "Empty asymmetric window for %r" % (a,))

        N_left = Sigma_1 + m * (V0 - 1)
        t_lo = piecewise_f_inv(m, d, V_asym, N_left, "max")
        t_hi = piecewise_f_inv(m, d, V_asym, N_left, "min")
        delta_t = t_hi - t_lo
        check(delta_t >= Fraction(d), "Chord length at N_left < d for %r" % (a,))

        for N in range(L, R_pal + 1):
            v = solve_ap_box(m, d, V_asym, N)
            check(v is not None, "Asymmetric solver failed at N=%d for %r" % (N, a))

        if s <= 4:
            S_bf = sumset_box(a, V_asym)
            check(all(N in S_bf for N in range(L, R_pal + 1)), "Brute-force hole in asymmetric box")

        if (s, m, d) in EXPECTED_TABLE_1:
            _, _, _, exp_vasym, exp_ipal, exp_dt = EXPECTED_TABLE_1[(s, m, d)]
            check(V_asym == exp_vasym, "Table 1 V_asym mismatch for %r" % (a,))
            check((L, R_pal) == exp_ipal, "Table 1 I_pal mismatch for %r" % (a,))
            check(delta_t == exp_dt, "Table 1 DeltaT(N_left) mismatch for %r" % (a,))

        print(
            "  s=%d a=%-24s V_asym=%-20s I_pal=[%3d,%3d] (W=%3d) DeltaT(N_L)=%s>=%d [0 HOLES]"
            % (s, str(a), str(V_asym), L, R_pal, R_pal - L + 1, str(delta_t), d)
        )

    a_test = (5, 7, 9)
    g_F, _, g_plus = roberts_g_plus(5, 2, 3)
    V_bad = (6, 1, 4)
    S_bad = sumset_box(a_test, V_bad)
    Sigma_bad = sum(aj * vj for aj, vj in zip(a_test, V_bad))
    L_bad = g_plus + 1
    R_bad = Sigma_bad - g_F - 1
    holes_bad = [N for N in range(L_bad, R_bad + 1) if N not in S_bad]
    check(len(holes_bad) == 9 and holes_bad[:5] == [37, 38, 42, 43, 47], "Interior V_1=1 hole list mismatch")
    print(
        "  Interior-mobility failure: a=(5,7,9), V=(6,1,4) -> %d holes in [%d,%d] (first 5: %s) [CONFIRMED]"
        % (len(holes_bad), L_bad, R_bad, str(holes_bad[:5]))
    )


def suite_4_fullrank_cutcone_lifts():
    """
    Suite 4: Construct and certify full-rank (r+s)x(r+s) quadratic cut-variance
    orbit matrices (det M != 0 via exact Bareiss) for non-CI AP profiles in Table 2,
    plus verify the singular unit-prefix pivot counterexample (det M == 0).
    """
    print("\n=== Suite 4: Full-Rank Orbit Matrices of Non-CI AP Profiles (Table 2 Top) ===")
    configs = [
        # (label, s, m, d, V_box, p_bg, k_unit, E_blocks, u_E, exp_T, exp_v, exp_dim, exp_det)
        ("s=3 asym", 3, 5, 2, (6, 2, 4), 9, 4, (7,), (3,), 57, (5, 2, 2), 8, -21233664),
        ("s=4 asym", 4, 5, 2, (5, 2, 2, 3), 9, 4, (7,), (4,), 64, (3, 1, 1, 3), 9, -11796480),
        ("s=5 asym", 5, 5, 3, (6, 2, 2, 2, 3), 11, 5, (9,), (4,), 91, (2, 1, 1, 2, 2), 11, 293529600000),
        ("s=5 unif", 5, 5, 3, (5, 5, 5, 5, 5), 11, 6, (9,), (5,), 111, (2, 1, 1, 1, 4), 12, -838656000000),
    ]
    for label, s, m, d, V_box, p_bg, k_unit, E_blocks, u_E, exp_T, exp_v, exp_dim, exp_det in configs:
        a = ap_tuple(m, d, s)
        g_F, _, g_plus = roberts_g_plus(m, d, s)
        T_pos = k_unit * p_bg + sum(pi * ui for pi, ui in zip(E_blocks, u_E))
        check(T_pos == exp_T, "Table 2 T_pos mismatch for %s" % label)
        Sigma_V = sum(aj * vj for aj, vj in zip(a, V_box))
        L = g_plus + 1
        R_pal = Sigma_V - g_F - 1
        check(L <= T_pos <= R_pal, "T_pos=%d outside window [%d,%d] for %s" % (T_pos, L, R_pal, label))
        v_vec = solve_ap_box(m, d, V_box, T_pos)
        check(v_vec == exp_v, "Table 2 witness v mismatch for %s" % label)
        M, det_val = build_cut_variance_orbit_matrix(p_bg, k_unit, E_blocks, a, u_E, v_vec)
        check(len(M) == exp_dim, "Table 2 dim mismatch for %s" % label)
        check(det_val == exp_det and det_val != 0, "Table 2 det mismatch for %s: got %d" % (label, det_val))
        print(
            "  [%s] a=%-19s V=%-17s (p_bg=%d,k=%d,E=%s,u_E=%s) T_pos=%3d v=%-17s dim=%2dx%2d det=%d [FULL RANK]"
            % (label, str(a), str(V_box), p_bg, k_unit, str(E_blocks), str(u_E), T_pos, str(v_vec), len(M), len(M), det_val)
        )

    # Verify singular fixed unit-prefix pivot counterexample cited in Theorem 4.1
    v_sing = solve_ap_box(5, 2, (6, 2, 4), 57)
    check(v_sing == (5, 2, 2), "Singular counterexample witness mismatch")
    M_sing, det_sing = build_cut_variance_orbit_matrix(7, 5, (11,), (5, 7, 9), (2,), v_sing)
    check(len(M_sing) == 9 and det_sing == 0, "Expected singular 9x9 matrix with det == 0")
    print(
        "  [singular pivot] a=(5, 7, 9) V=(6, 2, 4) (p_bg=7,k=5,E=(11,),u_E=(2,)) T_pos=57 dim=9x9 det=0 [CONFIRMED]"
    )


def suite_5_subthreshold_extinction_revival():
    """
    Suite 5: Sub-threshold AP chamber extinction & revival across s = 3, 4, 5,
    with hardcoded Table 2 parameter and determinant assertions.
    """
    print("\n=== Suite 5: Sub-Threshold AP Chamber Extinction & Revival (Table 2 Bottom) ===")
    ext_cases = [
        # (s, m, d, V_sub, V_rev, N_ext, p_bg, k_unit, exp_left, exp_rev, exp_right)
        # where each exp_* = (p_bg, k_use, E_use, u_use, det_val)
        (
            3, 5, 2, 4, 5, 41, 7, 3,
            (7, 2, (13,), (2,), 69120),
            (7, 3, (10,), (2,), 124416),
            (7, 3, (7,), (3,), -138240),
        ),
        (
            4, 5, 2, 3, 4, 47, 9, 3,
            (9, 2, (14,), (2,), -276480),
            (9, 3, (10,), (2,), -3194880),
            (9, 3, (7,), (3,), 3932160),
        ),
        (
            5, 5, 3, 4, 5, 75, 9, 5,
            (9, 4, (19,), (2,), -14432337920),
            (9, 5, (15,), (2,), -84924170240),
            (9, 4, (20,), (2,), -15386542080),
        ),
    ]
    for s, m, d, V_sub, V_rev, N_ext, p_bg, k_unit, exp_left, exp_rev, exp_right in ext_cases:
        a = ap_tuple(m, d, s)
        g_F, _, g_plus = roberts_g_plus(m, d, s)
        V_sub_tup = (V_sub,) * s
        V_rev_tup = (V_rev,) * s

        Sigma_sub = sum(aj * V_sub for aj in a)
        L = g_plus + 1
        R_sub = Sigma_sub - g_plus - 1
        check(L <= N_ext <= R_sub, "N_ext outside sub-threshold window")
        holes_sub = [N for N in range(L, R_sub + 1) if solve_ap_box(m, d, V_sub_tup, N) is None]
        check(holes_sub == [N_ext], "Expected unique hole [%d], got %r" % (N_ext, holes_sub))

        dets = {}
        for tag, T_target, V_use, exp_row in (
            ("left_alive ", N_ext - 1, V_sub_tup, exp_left),
            ("revived    ", N_ext, V_rev_tup, exp_rev),
            ("right_alive", N_ext + 1, V_sub_tup, exp_right),
        ):
            v_vec = solve_ap_box(m, d, V_use, T_target)
            check(v_vec is not None, "Expected alive chamber for %s at N=%d" % (tag, T_target))
            rem = T_target - k_unit * p_bg
            found_eu = False
            k_used = k_unit
            for u0 in (2, 3, 4, 5):
                if rem % u0 == 0 and rem // u0 >= 6:
                    E_use, u_use = (rem // u0,), (u0,)
                    M, det_val = build_cut_variance_orbit_matrix(p_bg, k_unit, E_use, a, u_use, v_vec)
                    if det_val != 0:
                        found_eu = True
                        k_used = k_unit
                        break
            if not found_eu:
                for u0, u1 in ((2, 3), (3, 4)):
                    for e1 in range(6, rem // u1 + 1):
                        r2 = rem - u1 * e1
                        if r2 >= 6 * u0 and r2 % u0 == 0:
                            E_use, u_use = (r2 // u0, e1), (u0, u1)
                            M, det_val = build_cut_variance_orbit_matrix(p_bg, k_unit, E_use, a, u_use, v_vec)
                            if det_val != 0:
                                found_eu = True
                                k_used = k_unit
                                break
                    if found_eu:
                        break
            if not found_eu:
                rem2 = T_target - (k_unit - 1) * p_bg
                for u0 in (2, 3, 4, 5):
                    if rem2 % u0 == 0 and rem2 // u0 >= 6:
                        E_use, u_use = (rem2 // u0,), (u0,)
                        M, det_val = build_cut_variance_orbit_matrix(p_bg, k_unit - 1, E_use, a, u_use, v_vec)
                        if det_val != 0:
                            found_eu = True
                            k_used = k_unit - 1
                            break
                if not found_eu:
                    for e1 in range(6, rem2 // 3 + 1):
                        r2 = rem2 - 3 * e1
                        if r2 >= 12 and r2 % 2 == 0:
                            E_use, u_use = (r2 // 2, e1), (2, 3)
                            M, det_val = build_cut_variance_orbit_matrix(p_bg, k_unit - 1, E_use, a, u_use, v_vec)
                            if det_val != 0:
                                found_eu = True
                                k_used = k_unit - 1
                                break
            check(found_eu, "Could not construct full-rank lift for %s at N=%d" % (tag, T_target))
            check(
                (p_bg, k_used, E_use, u_use, det_val) == exp_row,
                "Table 2 Suite 5 mismatch for %s at N=%d: got %r vs %r"
                % (tag, T_target, (p_bg, k_used, E_use, u_use, det_val), exp_row),
            )
            dets[tag] = (len(M), det_val, v_vec)

        check(solve_ap_box(m, d, V_sub_tup, N_ext) is None, "Extinct chamber unexpectedly solved")
        print(
            "  s=%d a=%-19s V=%d->%d: N=%d EXTINCT at V=%d; N=%d (det=%d) & N=%d (det=%d) ALIVE; "
            "N=%d REVIVED at V=%d (det=%d) [EXACT]"
            % (
                s, str(a), V_sub, V_rev, N_ext, V_sub,
                N_ext - 1, dets["left_alive "][1],
                N_ext + 1, dets["right_alive"][1],
                N_ext, V_rev, dets["revived    "][1],
            )
        )


def run_negative_test():
    """Intentional corruption test: must fail with exit code 2."""
    print("=== Running intentional --negative corruption check ===")
    v = solve_ap_box(5, 2, (4, 4, 4), 41)
    check(v is not None, "Expected failure: N=41 is extinct in B((4,4,4)) for a=(5,7,9)")
    print("UNEXPECTED PASS")
    sys.exit(0)


def main():
    args = sys.argv[1:]
    if len(args) == 1 and args[0] == "--negative":
        run_negative_test()
    elif len(args) != 0:
        fail("Unrecognized CLI argument(s): %r" % (args,))
    suite_1_tslice_zonotope()
    suite_2_uniform_ap_bound()
    suite_3_asymmetric_endpoint_control()
    suite_4_fullrank_cutcone_lifts()
    suite_5_subthreshold_extinction_revival()
    print("\nALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER/RATIONAL, ZERO FLOATS).")


if __name__ == "__main__":
    main()
