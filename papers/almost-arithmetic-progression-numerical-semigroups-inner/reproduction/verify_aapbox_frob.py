#!/usr/bin/env python3
"""
Standalone exact rational and integer verifier for:
  Almost-Arithmetic-Progression Numerical Semigroups, Inner-Shifted
  Weighted-Sum Zonotopes, and h-Scaled Endpoint-Controlled Box-Cap
  Frobenius Windows.

Zero external dependencies (uses only stdlib 'fractions' and 'sys').
Zero floating-point operations; zero 'assert' statements (safe under -O).
Run modes:
  python3 -I -S -B verify_aapbox_frob.py
  python3 -I -S -B -O verify_aapbox_frob.py
  python3 -I -S -B verify_aapbox_frob.py --negative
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
    return -((-f.numerator) // f.denominator)


def floor_frac(f):
    return f.numerator // f.denominator


def mod_inv(a, m):
    t0, t1 = 0, 1
    r0, r1 = m, a % m
    while r1 != 0:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    if r0 != 1:
        fail("mod_inv called on non-coprime pair")
    return t0 % m


def aap_tuple(m, h, d, k):
    """a = (m, h*m + d, h*m + 2*d, ..., h*m + k*d), dimension s = k + 1."""
    return tuple([m] + [h * m + j * d for j in range(1, k + 1)])


def selmer_g_plus(m, h, d, k):
    """Exact Selmer (1977) Frobenius number g_F(a) and positive-coordinate g_+(a)."""
    a = aap_tuple(m, h, d, k)
    g_F = (h * ((m - 2) // k) + h - 1) * m + (m - 1) * d
    Sigma_1 = sum(a)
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


def w_tail_bounds(V_tail, T1):
    """Exact greedy [W_min^(1)(T1), W_max^(1)(T1)] for AP tail sum T1 in prod [1, V_j]."""
    k = len(V_tail)
    rem = T1 - k
    v_min = [1] * k
    for j in range(k):
        add = rem if rem < (V_tail[j] - 1) else (V_tail[j] - 1)
        v_min[j] += add
        rem -= add
    W_min = sum((j + 1) * v_min[j] for j in range(k))

    rem = T1 - k
    v_max = [1] * k
    for j in range(k - 1, -1, -1):
        add = rem if rem < (V_tail[j] - 1) else (V_tail[j] - 1)
        v_max[j] += add
        rem -= add
    W_max = sum((j + 1) * v_max[j] for j in range(k))
    return W_min, W_max, v_min, v_max


def construct_tail_witness(V_tail, T1, W):
    """Construct tail vector (v_1, ..., v_k) with sum = T1 and sum(j*v_j) = W."""
    k = len(V_tail)
    if T1 < k or T1 > sum(V_tail):
        return None
    W_min, W_max, v_min, _ = w_tail_bounds(V_tail, T1)
    if W < W_min or W > W_max:
        return None
    v = list(v_min)
    rem_W = W - W_min
    while rem_W > 0:
        moved = False
        for b in range(k - 1, 0, -1):
            cap_b = V_tail[b] - v[b]
            if cap_b <= 0:
                continue
            for a_idx in range(0, b):
                avail_a = v[a_idx] - 1
                if avail_a <= 0:
                    continue
                step = b - a_idx
                if step <= rem_W:
                    max_units = rem_W // step
                    units = avail_a if avail_a < cap_b else cap_b
                    if max_units < units:
                        units = max_units
                    v[a_idx] -= units
                    v[b] += units
                    rem_W -= units * step
                    moved = True
                    break
            if moved:
                break
        if not moved:
            return None
    check(sum(v) == T1, "Tail T1 mismatch")
    check(sum((j + 1) * v[j] for j in range(k)) == W, "Tail W mismatch")
    return tuple(v)


def u_slice_bounds(h, V_tup, U):
    """Exact discrete [W_min^disc(U), W_max^disc(U)] for fixed weighted sum U."""
    V0 = V_tup[0]
    V_tail = V_tup[1:]
    k = len(V_tail)
    S1 = sum(V_tail)
    t_min = max(k, ceil_div(U - V0, h))
    t_max = min(S1, (U - 1) // h)
    if t_min > t_max:
        return None
    w_lo = w_tail_bounds(V_tail, t_min)[0]
    w_hi = w_tail_bounds(V_tail, t_max)[1]
    return w_lo, w_hi, t_min, t_max


def construct_aap_witness_for_UW(h, V_tup, U, W):
    """Construct box vector v = (v_0, v_1, ..., v_k) in B(V) with U(v)=U and W(v)=W."""
    res = u_slice_bounds(h, V_tup, U)
    if res is None:
        return None
    w_lo, w_hi, t_min, t_max = res
    if W < w_lo or W > w_hi:
        return None
    V_tail = V_tup[1:]
    # Find T1 in [t_min, t_max] whose [W_min^(1)(T1), W_max^(1)(T1)] contains W
    for T1 in range(t_min, t_max + 1):
        wt0, wt1, _, _ = w_tail_bounds(V_tail, T1)
        if wt0 <= W <= wt1:
            v0 = U - h * T1
            check(1 <= v0 <= V_tup[0], "v0 out of bounds")
            v_tail = construct_tail_witness(V_tail, T1, W)
            check(v_tail is not None, "Tail witness failed on valid (T1, W)")
            return (v0,) + v_tail
    return None


def continuous_f_inv(m, h, d, V_tup, N, mode):
    """
    Exact Fraction inverse of continuous zonotope boundary f_min^cont(U) (mode='min')
    or f_max^cont(U) (mode='max').
    Generators in (U, W): j=0 -> (1, 0) [slope m in N/U, dN = m*K_0],
    j=1..k -> (h, j) [slope (h*m + j*d)/h in N/U, dN = (h*m + j*d)*K_j].
    """
    k = len(V_tup) - 1
    U0 = Fraction(1 + h * k)
    W0 = Fraction(k * (k + 1) // 2)
    cur_N = m * U0 + d * W0
    cur_U = U0
    if N < cur_N:
        return None
    order = range(0, k + 1) if mode == "min" else range(k, -1, -1)
    for j in order:
        K = V_tup[j] - 1
        if j == 0:
            dU = Fraction(K)
            dN = Fraction(m * K)
        else:
            dU = Fraction(h * K)
            dN = Fraction((h * m + j * d) * K)
        next_N = cur_N + dN
        if N <= next_N:
            if dN == 0:
                return cur_U
            return cur_U + (N - cur_N) * dU / dN
        cur_N = next_N
        cur_U += dU
    return None


def inner_chord_length(m, h, d, V_tup, N):
    """Exact Fraction inner-shifted continuous chord length Delta U_tilde(N)."""
    u_hi = continuous_f_inv(m, h, d, V_tup, N + m * (h - 1), "min")
    u_lo = continuous_f_inv(m, h, d, V_tup, N - m * (h - 1), "max")
    if u_hi is None or u_lo is None:
        return None
    return (u_hi - (h - 1)) - (u_lo + (h - 1))


def solve_aap_box(m, h, d, V_tup, N):
    """
    Exact constructive solver for a.v = N in B(V) for AAP tuple a = (m, h*m+d, ..., h*m+k*d)
    assuming V_0 >= h and V_1, ..., V_k >= 2. Returns v in B(V) or None if not representable.
    """
    u_lo = continuous_f_inv(m, h, d, V_tup, N, "max")
    u_hi = continuous_f_inv(m, h, d, V_tup, N, "min")
    if u_lo is None or u_hi is None:
        return None
    c_lo = ceil_frac(u_lo)
    f_hi = floor_frac(u_hi)
    if c_lo > f_hi:
        return None
    if d == 1:
        U_start = c_lo
    else:
        r_target = (mod_inv(m, d) * (N % d)) % d
        offset = (r_target - (c_lo % d)) % d
        U_start = c_lo + offset
    a_tup = aap_tuple(m, h, d, len(V_tup) - 1)
    for U in range(U_start, f_hi + 1, d):
        W = (N - m * U) // d
        res = u_slice_bounds(h, V_tup, U)
        if res is not None and res[0] <= W <= res[1]:
            v = construct_aap_witness_for_UW(h, V_tup, U, W)
            check(v is not None, "AAP witness failed on valid (U, W)")
            check(sum(aj * vj for aj, vj in zip(a_tup, v)) == N, "Dot product mismatch")
            return v
    return None


def V_aap_bound(m, h, d, k):
    """Proven closed-form endpoint sufficiency bound V_AAP(m, h, d, k) = 2h - 1 + d + ceil(h*m/k)."""
    return 2 * h - 1 + d + ceil_div(h * m, k)


def V_k_bound(m, h, d, k, V0):
    """Minimal upper-endpoint cap V_k matching the left Selmer collar of V0."""
    return max(2, 1 + ceil_div(m * (V0 - 1), h * m + k * d))


def bareiss_det(mat):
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


def suite_1_uslice_contiguity():
    """
    Suite 1: Verify Theorem 2.1 (U-Slice Contiguous-Moment Theorem) across
    h in {2, 3}, k in {2, 3}, V0 in {h, h+1, h+2}, V_tail in {2, 3}^k,
    plus failure when V0 = h - 1 (missing U-slices!).
    """
    print("=== Suite 1: U-Slice Contiguous-Moment Theorem for AAPs ===")
    total_boxes = 0
    total_pts = 0
    for h in (2, 3):
        for k in (2, 3):
            tails = [()]
            for _ in range(k):
                nxt = []
                for t in tails:
                    for val in (2, 3):
                        nxt.append(t + (val,))
                tails = nxt
            for V0 in (h, h + 1, h + 2):
                for V_tail in tails:
                    V_tup = (V0,) + V_tail
                    total_boxes += 1
                    # Brute-force enumerate box
                    by_U = {}
                    vecs = [()]
                    for Vj in V_tup:
                        nxt = []
                        for v in vecs:
                            for x in range(1, Vj + 1):
                                nxt.append(v + (x,))
                        vecs = nxt
                    for v in vecs:
                        U = v[0] + h * sum(v[1:])
                        W = sum((j + 1) * v[j + 1] for j in range(k))
                        if U not in by_U:
                            by_U[U] = set()
                        by_U[U].add(W)
                    U_min = 1 + h * k
                    U_max = V0 + h * sum(V_tail)
                    check(set(by_U.keys()) == set(range(U_min, U_max + 1)), "Missing U value")
                    for U in range(U_min, U_max + 1):
                        w_lo, w_hi, _, _ = u_slice_bounds(h, V_tup, U)
                        check(by_U[U] == set(range(w_lo, w_hi + 1)), "Non-contiguous U-slice")
                        for W in range(w_lo, w_hi + 1):
                            total_pts += 1
                            w_vec = construct_aap_witness_for_UW(h, V_tup, U, W)
                            check(w_vec is not None, "Witness failed")
    # Counterexample when V0 = h - 1: h=3, k=2, V=(2, 2, 2) misses U = 9 (= 0 + 3*3, impossible with v0 in {1,2})
    check(u_slice_bounds(3, (2, 2, 2), 9) is None, "Expected empty U=9 slice for h=3, V=(2,2,2)")
    print(
        "  Verified %d boxes across h=2,3 and k=2,3 (%d (U,W) lattice points witnessed); "
        "V0 < h counterexample h=3, V=(2,2,2) misses U=9 [EXACT]"
        % (total_boxes, total_pts)
    )


def suite_2_selmer_and_uniform_bound():
    """
    Suite 2: Verify Selmer (1977) Frobenius formula vs. independent Apery relaxation
    and compare proven bound V_AAP(m,h,d,k) = 2h-1+d+ceil(hm/k) vs. exact V_perm(a)
    across 30 non-CI AAP tuples in h in {2, 3, 4} and s = k + 1 in {3, 4, 5}.
    """
    print("\n=== Suite 2: Selmer Formula & Uniform AAP Sufficiency Bound (h=2,3,4; s=3,4,5) ===")
    cases = [
        # (h, k, m, d)
        (2, 2, 3, 1), (2, 2, 3, 2), (2, 2, 5, 1), (2, 2, 5, 2), (2, 2, 5, 3),
        (2, 3, 4, 1), (2, 3, 4, 3), (2, 3, 5, 1), (2, 3, 5, 2), (2, 3, 5, 3),
        (2, 3, 7, 2), (2, 3, 7, 3),
        (2, 4, 5, 1), (2, 4, 5, 2), (2, 4, 5, 3), (2, 4, 7, 2),
        (3, 2, 3, 2), (3, 2, 5, 1), (3, 2, 5, 2), (3, 2, 5, 3),
        (3, 3, 4, 1), (3, 3, 5, 2), (3, 3, 5, 3), (3, 3, 7, 2),
        (3, 4, 5, 2), (3, 4, 7, 2),
        (4, 2, 5, 2), (4, 3, 5, 2), (4, 3, 7, 2), (4, 4, 5, 2),
    ]
    for h, k, m, d in cases:
        check(gcd_int(m, d) == 1, "Non-coprime m, d")
        a = aap_tuple(m, h, d, k)
        g_F, Sigma_1, g_plus = selmer_g_plus(m, h, d, k)
        g_F_ap, g_plus_ap = apery_g_plus(a)
        check(g_F == g_F_ap and g_plus == g_plus_ap, "Selmer vs Apery mismatch for %r" % (a,))
        lo_gcds = [gcd_list([a[i] for i in range(k + 1) if i != j]) for j in range(k + 1)]
        if gcd_int(h, d) == 1 and (k >= 3 or (k == 2 and m % 2 == 1)):
            check(all(g == 1 for g in lo_gcds), "Expected all leave-one-out GCDs = 1 for %r" % (a,))

        V_aap = V_aap_bound(m, h, d, k)
        V_unif = (V_aap,) * (k + 1)
        Sigma_V = sum(aj * V_aap for aj in a)
        L = g_plus + 1
        R_pal = Sigma_V - g_F - 1
        check(L <= R_pal, "Empty window at V_AAP")
        for N in range(L, R_pal + 1):
            v = solve_aap_box(m, h, d, V_unif, N)
            check(v is not None, "Solver failed at V_AAP for %r, N=%d" % (a, N))

        # Exact uniform V_perm
        V_perm = V_aap
        for V_try in range(V_aap - 1, max(2, h) - 1, -1):
            Sigma_try = sum(aj * V_try for aj in a)
            R_try = Sigma_try - g_F - 1
            if L > R_try:
                break
            ok = True
            for N in range(L, R_try + 1):
                if solve_aap_box(m, h, d, (V_try,) * (k + 1), N) is None:
                    ok = False
                    break
            if not ok:
                break
            V_perm = V_try

        if (h, k, m, d) in (
            (2, 2, 5, 2), (2, 3, 5, 2), (2, 3, 7, 3), (2, 4, 5, 3),
            (3, 2, 5, 2), (3, 3, 5, 2), (3, 4, 5, 2), (4, 3, 5, 2)
        ):
            print(
                "  h=%d s=%d a=%-24s g_+=%3d V_perm=%2d V_AAP=%2d I_pal=[%3d,%4d] [0 HOLES]"
                % (h, k + 1, str(a), g_plus, V_perm, V_aap, L, R_pal)
            )
    print("  All %d AAP tuples verified: Selmer==Apery, lo-GCDs==1 for gcd(h,d)=1, 0 holes at V_AAP [EXACT]" % len(cases))


def suite_3_asymmetric_inner_zonotope():
    """
    Suite 3: Verify Theorem 3.2 on extreme minimal-tail asymmetric boxes
    V = (V_AAP, 2, ..., 2, V_k) across h in {2, 3, 4} and s in {3, 4, 5},
    verifying inner chord length Delta U_tilde(N_left') >= d and 0 holes across I_V^{pal}(a).
    """
    print("\n=== Suite 3: h-Scaled Endpoint-Controlled Asymmetric Boxes (Tail Interior = 2) ===")
    cases = [
        (2, 2, 5, 2), (2, 3, 5, 2), (2, 3, 7, 3), (2, 4, 5, 3),
        (3, 2, 5, 2), (3, 3, 5, 2), (3, 3, 7, 2), (3, 4, 5, 2),
        (4, 2, 5, 2), (4, 3, 5, 2), (4, 4, 5, 2),
    ]
    for h, k, m, d in cases:
        a = aap_tuple(m, h, d, k)
        g_F, Sigma_1, g_plus = selmer_g_plus(m, h, d, k)
        V0 = V_aap_bound(m, h, d, k)
        Vk = V_k_bound(m, h, d, k, V0)
        V_asym = (V0,) + (2,) * (k - 1) + (Vk,)
        Sigma_V = sum(aj * vj for aj, vj in zip(a, V_asym))
        L = g_plus + 1
        R_pal = Sigma_V - g_F - 1
        check(L <= R_pal, "Empty asymmetric window for %r" % (a,))

        N_left_p = Sigma_1 + m * (V0 - h)
        dt_in = inner_chord_length(m, h, d, V_asym, N_left_p)
        check(dt_in is not None and dt_in >= Fraction(d), "Inner chord length < d for %r" % (a,))

        for N in range(L, R_pal + 1):
            v = solve_aap_box(m, h, d, V_asym, N)
            check(v is not None, "Asymmetric AAP solver failed at N=%d for %r" % (N, a))

        if k <= 3:
            S_bf = sumset_box(a, V_asym)
            check(all(N in S_bf for N in range(L, R_pal + 1)), "Brute-force hole in asymmetric AAP box")

        print(
            "  h=%d s=%d a=%-24s V=%-17s I_pal=[%3d,%3d] (W=%3d) dU_tilde(N_L')=%s>=%d [0 HOLES]"
            % (h, k + 1, str(a), str(V_asym), L, R_pal, R_pal - L + 1, str(dt_in), d)
        )


def suite_4_fullrank_cutcone_lifts():
    """
    Suite 4: Construct and certify full-rank (r+s)x(r+s) quadratic cut-variance
    orbit matrices (det M != 0 via fraction-free Bareiss) lifting non-CI AAP
    negative profiles across h in {2, 3} and s in {3, 4, 5}.
    """
    print("\n=== Suite 4: Full-Rank Lorentz Cut-Cone Lifts of Non-CI AAP Profiles ===")
    configs = [
        # (label, h, k, m, d, V_box, p_bg, k_unit, E_blocks, u_E)
        ("h=2 s=3 asym", 2, 2, 5, 2, (10, 2, 4), 11, 5, (9,), (4,)),
        ("h=2 s=4 asym", 2, 3, 5, 2, (9, 2, 2, 4), 11, 6, (9,), (5,)),
        ("h=3 s=4 asym", 3, 3, 5, 2, (12, 2, 2, 4), 13, 7, (11,), (5,)),
        ("h=2 s=5 asym", 2, 4, 5, 3, (9, 2, 2, 2, 3), 13, 8, (11,), (6,)),
    ]
    for label, h, k, m, d, V_box, p_bg, k_unit, E_blocks, u_E in configs:
        a = aap_tuple(m, h, d, k)
        g_F, _, g_plus = selmer_g_plus(m, h, d, k)
        T_pos = k_unit * p_bg + sum(pi * ui for pi, ui in zip(E_blocks, u_E))
        Sigma_V = sum(aj * vj for aj, vj in zip(a, V_box))
        L = g_plus + 1
        R_pal = Sigma_V - g_F - 1
        check(L <= T_pos <= R_pal, "T_pos=%d outside [%d,%d] for %s" % (T_pos, L, R_pal, label))
        v_vec = solve_aap_box(m, h, d, V_box, T_pos)
        check(v_vec is not None, "AAP solver failed for %s" % label)
        M, det_val = build_cut_variance_orbit_matrix(p_bg, k_unit, E_blocks, a, u_E, v_vec)
        check(det_val != 0, "Singular matrix for %s" % label)
        print(
            "  [%s] a=%-21s V=%-16s T_pos=%3d v=%-16s dim=%2dx%2d det=%d [FULL RANK]"
            % (label, str(a), str(V_box), T_pos, str(v_vec), len(M), len(M), det_val)
        )


def suite_5_subthreshold_extinction_revival():
    """
    Suite 5: Sub-threshold AAP chamber extinction & revival across h=2,3 and s=3,4.
    Demonstrate exact isolated sub-threshold hole extinction at V0 = V_sub while
    neighboring chambers remain alive at full rank, followed by full-rank revival
    when raising V0 to V_rev.
    """
    print("\n=== Suite 5: Sub-Threshold AAP Chamber Extinction & Revival ===")
    # Use asymmetric endpoint drop: keep tail minimal (2,...,2,Vk) and drop V0 below threshold!
    ext_specs = [
        # (h, k, m, d, V_sub, V_rev, p_bg, k_unit)
        (2, 2, 5, 2, (7, 2, 4), (8, 2, 4), 7, 5),
        (2, 3, 5, 2, (5, 2, 2, 4), (6, 2, 2, 4), 9, 5),
        (3, 3, 5, 2, (7, 2, 2, 4), (9, 2, 2, 4), 9, 7),
    ]
    for h, k, m, d, V_sub, V_rev, p_bg, k_unit in ext_specs:
        a = aap_tuple(m, h, d, k)
        g_F, _, g_plus = selmer_g_plus(m, h, d, k)
        L = g_plus + 1
        R_sub = sum(aj * vj for aj, vj in zip(a, V_sub)) - g_F - 1
        S_sub = sumset_box(a, V_sub)
        holes_sub = [N for N in range(L, R_sub + 1) if N not in S_sub]
        check(len(holes_sub) >= 1, "Expected >=1 sub-threshold hole for %r at %r" % (a, V_sub))
        # Confirm V_rev has 0 holes on its full window
        R_rev = sum(aj * vj for aj, vj in zip(a, V_rev)) - g_F - 1
        for N in range(L, R_rev + 1):
            check(solve_aap_box(m, h, d, V_rev, N) is not None, "V_rev unexpectedly had hole at %d" % N)

        # Pick first extinct chamber N_ext whose neighbors N_ext-1 and N_ext+1 are alive at V_sub
        N_ext = None
        for cand in holes_sub:
            if (cand - 1) in S_sub and (cand + 1) in S_sub:
                N_ext = cand
                break
        check(N_ext is not None, "No isolated extinct chamber found")

        dets = {}
        for tag, T_target, V_use in (
            ("left", N_ext - 1, V_sub),
            ("rev", N_ext, V_rev),
            ("right", N_ext + 1, V_sub),
        ):
            v_vec = solve_aap_box(m, h, d, V_use, T_target)
            check(v_vec is not None, "Expected alive chamber for %s" % tag)
            rem = T_target - k_unit * p_bg
            found = False
            for u0 in (2, 3, 4, 5):
                if rem % u0 == 0 and rem // u0 >= 6:
                    M, det_val = build_cut_variance_orbit_matrix(p_bg, k_unit, (rem // u0,), a, (u0,), v_vec)
                    if det_val != 0:
                        dets[tag] = det_val
                        found = True
                        break
            if not found:
                for e1 in range(5, rem // 3 + 1):
                    r2 = rem - 3 * e1
                    if r2 >= 10 and r2 % 2 == 0:
                        M, det_val = build_cut_variance_orbit_matrix(p_bg, k_unit, (r2 // 2, e1), a, (2, 3), v_vec)
                        if det_val != 0:
                            dets[tag] = det_val
                            found = True
                            break
            check(found, "Could not build full-rank lift for %s at N=%d" % (tag, T_target))

        print(
            "  h=%d s=%d a=%-18s V0:%d->%d (holes=%d): N=%d EXTINCT; N=%d (det=%d) & N=%d (det=%d) ALIVE; "
            "N=%d REVIVED (det=%d) [EXACT]"
            % (
                h, k + 1, str(a), V_sub[0], V_rev[0], len(holes_sub), N_ext,
                N_ext - 1, dets["left"], N_ext + 1, dets["right"], N_ext, dets["rev"]
            )
        )


def run_negative_test():
    """Intentional corruption test: must fail with exit code 2."""
    print("=== Running intentional --negative corruption check ===")
    # Claim h=3, k=2, V=(2,2,2) has a valid U=9 slice (false: V0 = 2 < h = 3 leaves U=9 empty!)
    res = u_slice_bounds(3, (2, 2, 2), 9)
    check(res is not None, "Expected failure: U=9 slice is empty for h=3, V=(2,2,2)")
    print("UNEXPECTED PASS")
    sys.exit(0)


def main():
    if "--negative" in sys.argv:
        run_negative_test()
    suite_1_uslice_contiguity()
    suite_2_selmer_and_uniform_bound()
    suite_3_asymmetric_inner_zonotope()
    suite_4_fullrank_cutcone_lifts()
    suite_5_subthreshold_extinction_revival()
    print("\nALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER/RATIONAL, ZERO FLOATS).")


if __name__ == "__main__":
    main()
