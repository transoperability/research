#!/usr/bin/env python3
"""
Exact integer/rational verification suite for:
  "Herzog Syzygy-Box Completeness, Monotone Lattice Walks, and Full
   Palindromic Set Equality for Non-Symmetric 3-Generator Numerical Semigroups"

Dependencies: Python standard library only (fractions, sys).
Zero floating-point arithmetic; zero assert statements.
Dual-mode certified under:
  python3 -I -S -B verify_herzogbox_frob.py
  python3 -I -S -B -O verify_herzogbox_frob.py
Negative-control mode (exits with code 2):
  python3 -I -S -B verify_herzogbox_frob.py --negative
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(2)


def check(cond, msg):
    if not cond:
        fail(msg)


def igcd(a, b):
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def igcd3(a, b, c):
    return igcd(igcd(a, b), c)


def apery_set(a):
    """Exact Apéry set Ap(<a0, a1, a2>, a0) via shortest-path relaxation."""
    m = a[0]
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
            for g in (a[1], a[2]):
                nr = (r + g) % m
                nv = dr + g
                if nv < dist[nr]:
                    dist[nr] = nv
                    changed = True
    return dist


def herzog_syzygies(a):
    """Compute unique minimal Herzog syzygies (c0,c1,c2) and r_ij for non-symmetric 3-gen a."""
    def min_rel(i):
        ai = a[i]
        others = [j for j in range(3) if j != i]
        aj, ak = a[others[0]], a[others[1]]
        c = 1
        while True:
            val = c * ai
            sols = []
            for x in range(val // aj + 1):
                rem = val - x * aj
                if rem % ak == 0:
                    sols.append((x, rem // ak))
            if sols:
                return c, sols
            c += 1

    c0, s0 = min_rel(0)
    c1, s1 = min_rel(1)
    c2, s2 = min_rel(2)
    check(len(s0) == 1 and len(s1) == 1 and len(s2) == 1,
          f"Non-unique syzygy for {a}: {s0}, {s1}, {s2}")
    r01, r02 = s0[0]
    r10, r12 = s1[0]
    r20, r21 = s2[0]
    check(min(r01, r02, r10, r12, r20, r21) >= 1,
          f"Symmetric/CI semigroup encountered for {a}")
    return (c0, c1, c2), (r01, r02, r10, r12, r20, r21)


def positive_semigroup_witnesses(a, limit):
    """Return dict mapping n -> a positive witness v in Z_{>=1}^3 for n <= limit."""
    a0, a1, a2 = a
    s1 = a0 + a1 + a2
    if limit < s1:
        return {}
    max_shift = limit - s1
    dp = [None] * (max_shift + 1)
    dp[0] = (0, 0, 0)
    for n in range(1, max_shift + 1):
        if n >= a0 and dp[n - a0] is not None:
            x0, x1, x2 = dp[n - a0]
            dp[n] = (x0 + 1, x1, x2)
        elif n >= a1 and dp[n - a1] is not None:
            x0, x1, x2 = dp[n - a1]
            dp[n] = (x0, x1 + 1, x2)
        elif n >= a2 and dp[n - a2] is not None:
            x0, x1, x2 = dp[n - a2]
            dp[n] = (x0, x1, x2 + 1)
    res = {}
    for n in range(max_shift + 1):
        if dp[n] is not None:
            x0, x1, x2 = dp[n]
            res[n + s1] = (x0 + 1, x1 + 1, x2 + 1)
    return res


def box_sumset_bits(a, V):
    """Exact bitset of S_V(a) = {a.v : 1 <= v_i <= V_i}."""
    bits = 1
    for ai, Vi in zip(a, V):
        new_bits = 0
        for k in range(1, Vi + 1):
            new_bits |= (bits << (k * ai))
        bits = new_bits
    return bits


def find_box_witness(a, V, target):
    """Exhaustive search for a witness v in B(V) with a.v = target."""
    a0, a1, a2 = a
    V0, V1, V2 = V
    for v2 in range(1, V2 + 1):
        rem2 = target - v2 * a2
        if rem2 < a0 + a1:
            break
        for v1 in range(1, V1 + 1):
            rem1 = rem2 - v1 * a1
            if rem1 < a0:
                break
            if rem1 % a0 == 0:
                v0 = rem1 // a0
                if 1 <= v0 <= V0:
                    return (v0, v1, v2)
    return None


def monotone_herzog_walk(a, c, r, V, v_start, u_end):
    """
    Constructive Monotone Herzog Syzygy Walk from v_start in F_+(N)
    to a box witness x in B(V) guided by u_end in F_{<=V}(N).
    Returns (x, steps, alpha_plus_beta).
    """
    c0, c1, c2 = c
    r01, r02, r10, r12, r20, r21 = r
    T = (
        (-c0, r01, r02),
        (r10, -c1, r12),
        (r20, r21, -c2),
    )
    z = (u_end[0] - v_start[0], u_end[1] - v_start[1], u_end[2] - v_start[2])
    # Solve z = x*T0 + y*T1 using exact Cramer's rule on coordinates (0, 1):
    # det([[-c0, r10], [r01, -c1]]) = c0*c1 - r01*r10 = a2
    det = c0 * c1 - r01 * r10
    check(det == a[2], f"Minor det mismatch: {det} != {a[2]}")
    num_x = (-c1) * z[0] - r10 * z[1]
    num_y = (-r01) * z[0] - c0 * z[1]
    check(num_x % det == 0 and num_y % det == 0,
          f"Kernel lattice divisibility failed for z={z}, det={det}")
    cx = num_x // det
    cy = num_y // det
    cz = 0
    # Shift by -min(cx, cy, cz) * (T0 + T1 + T2) = 0 to make all >= 0 with at least one 0
    m = min(cx, cy, cz)
    coeffs = [cx - m, cy - m, cz - m]
    # Identify the two active directions i, j with coeffs[k] == 0
    zero_idx = coeffs.index(0)
    active = [idx for idx in range(3) if idx != zero_idx]
    i, j = active[0], active[1]
    alpha, beta = coeffs[i], coeffs[j]
    # Verify exact decomposition z = alpha*T[i] + beta*T[j]
    for coord in range(3):
        check(alpha * T[i][coord] + beta * T[j][coord] == z[coord],
              "Active syzygy decomposition mismatch")

    # Monotone greedy walk: coordinate zero_idx increases monotonically from v_start >= 1 to u_end <= V
    x = list(v_start)
    p = 0
    q = 0
    steps = 0
    while True:
        check(x[0] >= 1 and x[1] >= 1 and x[2] >= 1, f"Positivity invariant violated: {x}")
        check(1 <= x[zero_idx] <= V[zero_idx], f"Monotone coord violated: {x}")
        if x[i] <= V[i] and x[j] <= V[j]:
            return (x[0], x[1], x[2]), steps, alpha + beta
        if x[i] > V[i]:
            check(p < alpha, f"Stuck at p=alpha with x[{i}]={x[i]} > V[{i}]={V[i]}")
            x[0] += T[i][0]
            x[1] += T[i][1]
            x[2] += T[i][2]
            p += 1
            steps += 1
        else:
            check(x[j] > V[j], "Neither coordinate exceeds cap")
            check(q < beta, f"Stuck at q=beta with x[{j}]={x[j]} > V[{j}]={V[j]}")
            x[0] += T[j][0]
            x[1] += T[j][1]
            x[2] += T[j][2]
            q += 1
            steps += 1


def bareiss_det(mat):
    """Exact fraction-free Bareiss determinant for an integer matrix."""
    n = len(mat)
    M = [[int(x) for x in row] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            swap_row = None
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    swap_row = r
                    break
            if swap_row is None:
                return 0
            M[k], M[swap_row] = M[swap_row], M[k]
            sign = -sign
        pivot = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = M[i][j] * pivot - M[i][k] * M[k][j]
                check(num % prev_pivot == 0, "Bareiss exact division failed")
                M[i][j] = num // prev_pivot
        prev_pivot = pivot
    return sign * M[n - 1][n - 1]


def build_cut_variance_matrix(p_bg, m_bg, pos_blocks, neg_blocks):
    """
    Build the exact integer quadratic cut-variance orbit matrix M for a balanced
    two-sign block partition (m_bg copies of p_bg, pos_blocks, neg_blocks).
    Block sizes: p_list = [p_bg]*m_bg + pos_blocks, q_list = neg_blocks.
    """
    p_list = [p_bg] * m_bg + list(pos_blocks)
    q_list = list(neg_blocks)
    P_tot = sum(p_list)
    Q_tot = sum(q_list)
    check(P_tot == Q_tot, f"Unbalanced partition: P={P_tot} != Q={Q_tot}")
    all_sizes = list(p_list) + list(q_list)
    r = len(p_list)
    s = len(q_list)
    dim = r + s
    # Exact integer cut-indicator Gram matrix M[i][j] = <delta(C_i), delta(C_j)> in CUT_{2*P_tot}
    # for signed offset cuts C_i = P_set \ U_i (i < r) and C_i = Q_set \ U_i (i >= r).
    n = P_tot + Q_tot
    a_splits = []
    for idx in range(dim):
        m_i = all_sizes[idx]
        check(m_i >= 2, f"Block size {m_i} < 2")
        # pick a_i in [1, m_i - 1]
        a_i = (idx % (m_i - 1)) + 1
        a_splits.append(a_i)

    M = [[0] * dim for _ in range(dim)]
    for i in range(dim):
        ai = a_splits[i]
        si_pos = (i < r)
        for j in range(dim):
            aj = a_splits[j]
            sj_pos = (j < r)
            if i == j:
                sz = P_tot - ai
                M[i][j] = sz * (n - sz)
            elif si_pos == sj_pos:
                # Both on same side (e.g. P_set \ U_i and P_set \ U_j, U_i cap U_j = empty)
                ab = P_tot - ai - aj
                ac_bc = Q_tot
                a_minus_b = aj
                b_minus_a = ai
                M[i][j] = ab * ac_bc + a_minus_b * b_minus_a
            else:
                # Opposite sides: P_set \ U_i and Q_set \ U_j -> disjoint!
                # A cap B = empty, A^c cap B^c = U_i union U_j, A\B = A, B\A = B
                M[i][j] = (P_tot - ai) * (Q_tot - aj)
    return M, dim


def suite1_herzog_kernel_and_apery(negative_mode=False):
    print("=== Suite 1: Herzog Parameterization, Primitive Kernel Basis & Johnson-Herzog g_+(a) ===")
    count = 0
    # Generate 120 distinct non-symmetric 3-gen semigroups directly via Herzog parameters
    # plus curated non-AP/non-AAP triples
    seen = set()
    curated = [
        (5, 7, 11), (5, 7, 13), (5, 8, 17), (5, 9, 17), (6, 7, 11),
        (6, 7, 17), (7, 8, 13), (7, 10, 29), (7, 11, 13), (8, 9, 13),
        (8, 11, 15), (9, 11, 16), (11, 13, 17), (11, 14, 19), (13, 17, 23),
        (43, 44, 50),
    ]
    for a in curated:
        c, r = herzog_syzygies(a)
        c0, c1, c2 = c
        r01, r02, r10, r12, r20, r21 = r
        # Verify Herzog balance identities T0 + T1 + T2 = 0
        check(c0 == r10 + r20 and c1 == r01 + r21 and c2 == r02 + r12,
              f"Balance identity failed for {a}")
        # Verify exact 2x2 minors equal (a0, a1, a2)
        m0 = c1 * c2 - r12 * r21
        m1 = c0 * c2 - r02 * r20
        m2 = c0 * c1 - r01 * r10
        check((m0, m1, m2) == a, f"Minor mismatch for {a}: {(m0, m1, m2)}")
        check(igcd3(m0, m1, m2) == 1, f"Not primitive: {a}")
        # Verify Johnson-Herzog g_+(a) against independent Apéry shortest-path relaxation
        ap = apery_set(a)
        gF_apery = max(ap) - a[0]
        g_plus_apery = gF_apery + sum(a)
        g_plus_herzog = max(c1 * a[1] + r02 * a[2], r01 * a[1] + c2 * a[2])
        check(g_plus_apery == g_plus_herzog,
              f"g_+ mismatch for {a}: apery={g_plus_apery} vs herzog={g_plus_herzog}")
        seen.add(a)
        count += 1

    # Add 104 more from systematic Herzog parameter grid
    for r01 in range(1, 5):
        for r02 in range(1, 5):
            for r10 in range(1, 4):
                for r12 in range(1, 4):
                    for r20 in range(1, 4):
                        for r21 in range(1, 4):
                            if count >= 120:
                                break
                            c0 = r10 + r20
                            c1 = r01 + r21
                            c2 = r02 + r12
                            a0 = c1 * c2 - r12 * r21
                            a1 = c0 * c2 - r02 * r20
                            a2 = c0 * c1 - r01 * r10
                            if not (a0 < a1 < a2):
                                continue
                            if igcd3(a0, a1, a2) != 1:
                                continue
                            a = (a0, a1, a2)
                            if a in seen:
                                continue
                            seen.add(a)
                            ap = apery_set(a)
                            g_plus_apery = max(ap) - a0 + a0 + a1 + a2
                            g_plus_herzog = max(c1 * a1 + r02 * a2, r01 * a1 + c2 * a2)
                            check(g_plus_apery == g_plus_herzog, f"g_+ mismatch for {a}")
                            count += 1

    if negative_mode:
        # Intentional corruption: claim (5, 7, 13) has N_0 = c0*a0 + a1 + a2 = 40 inside B((3, 4, 2))
        w = find_box_witness((5, 7, 13), (3, 4, 2), 40)
        check(w is not None, "Expected failure: N_0=40 is absent from B((3,4,2)) for a=(5,7,13)")

    print(f"  Verified {count} non-symmetric 3-gen semigroups: T0+T1+T2=0, 2x2 minors==a, g_+(Herzog)==g_+(Apery) [EXACT]\n")


def suite2_full_set_equality_and_walk():
    print("=== Suite 2: Full Palindromic Set Equality & Constructive Monotone Herzog Walk ===")
    cases = [
        ((5, 7, 11),  (0, 0, 0)),
        ((5, 7, 13),  (0, 0, 0)),
        ((5, 7, 13),  (5, 0, 0)),
        ((5, 8, 17),  (0, 0, 0)),
        ((5, 9, 17),  (0, 0, 0)),
        ((6, 7, 11),  (0, 0, 0)),
        ((6, 7, 17),  (0, 0, 0)),
        ((6, 7, 17),  (0, 4, 0)),
        ((7, 8, 13),  (0, 0, 0)),
        ((7, 10, 29), (0, 0, 0)),
        ((7, 10, 29), (0, 0, 3)),
        ((7, 11, 13), (0, 0, 0)),
        ((8, 9, 13),  (0, 0, 0)),
        ((8, 11, 15), (0, 0, 0)),
        ((9, 11, 16), (0, 0, 0)),
        ((11, 13, 17),(0, 0, 0)),
        ((11, 14, 19),(0, 0, 0)),
        ((13, 17, 23),(0, 0, 0)),
        ((43, 44, 50),(0, 0, 0)),  # empty I_c^pal, yet full set equality STILL holds!
        ((43, 44, 50),(2, 0, 0)),  # bumped -> nonempty hole-free I_V^pal = [609, 616]
    ]
    total_walked = 0
    max_steps_seen = 0
    for a, dV in cases:
        c, r = herzog_syzygies(a)
        V = (c[0] + dV[0], c[1] + dV[1], c[2] + dV[2])
        S_V = sum(ai * Vi for ai, Vi in zip(a, V))
        S_1 = sum(a)
        M_sum = S_V + S_1
        wits = positive_semigroup_witnesses(a, S_V)
        bits = box_sumset_bits(a, V)

        # Check EXACT FULL SET EQUALITY at every integer N in [S_1, S_V]
        in_inter_count = 0
        for N in range(S_1, S_V + 1):
            in_box = bool((bits >> N) & 1)
            in_inter = (N in wits) and ((M_sum - N) in wits)
            check(in_box == in_inter,
                  f"Set equality failed for a={a}, V={V}, N={N}: in_box={in_box}, in_inter={in_inter}")
            if in_inter:
                in_inter_count += 1
                # Run constructive Monotone Herzog Walk on all N for a0 <= 11 (plus all of (43,44,50))
                if a[0] <= 11 or a == (43, 44, 50):
                    v_start = wits[N]
                    w_dual = wits[M_sum - N]
                    u_end = (V[0] + 1 - w_dual[0], V[1] + 1 - w_dual[1], V[2] + 1 - w_dual[2])
                    x, steps, bound = monotone_herzog_walk(a, c, r, V, v_start, u_end)
                    check(a[0] * x[0] + a[1] * x[1] + a[2] * x[2] == N, "Walk sum mismatch")
                    check(1 <= x[0] <= V[0] and 1 <= x[1] <= V[1] and 1 <= x[2] <= V[2], "Walk out of box")
                    check(steps <= bound, "Walk exceeded alpha+beta bound")
                    total_walked += 1
                    if steps > max_steps_seen:
                        max_steps_seen = steps

        # Check I_V^pal(a)
        c0, c1, c2 = c
        r01, r02, r10, r12, r20, r21 = r
        g_plus = max(c1 * a[1] + r02 * a[2], r01 * a[1] + c2 * a[2])
        gF = g_plus - S_1
        lo, hi = g_plus + 1, S_V - gF - 1
        win_str = "EMPTY" if lo > hi else f"[{lo:3d}, {hi:3d}]"
        if lo <= hi:
            for N in range(lo, hi + 1):
                check(bool((bits >> N) & 1), f"Hole in I_V^pal at N={N} for a={a}, V={V}")
        print(f"  a={str(a):14s} c={str(c):10s} V={str(V):11s} |S_V|={in_inter_count:3d} I_pal={win_str:10s} [EXACT EQUALITY]")
    print(f"  All {len(cases)} boxes verified for FULL set equality; {total_walked} constructive Monotone Herzog Walks verified (max steps={max_steps_seen}) [EXACT]\n")


def suite3_coordinate_wise_sharpness():
    print("=== Suite 3: Coordinate-Wise Sharpness on All Three Boundary Faces V = c - e_i ===")
    tuples = [
        (5, 7, 11), (5, 7, 13), (5, 8, 17), (5, 9, 17), (6, 7, 11),
        (6, 7, 17), (7, 8, 13), (7, 10, 29), (7, 11, 13), (8, 9, 13),
        (8, 11, 15), (9, 11, 16), (11, 13, 17), (11, 14, 19), (13, 17, 23),
    ]
    checked_faces = 0
    for a in tuples:
        c, r = herzog_syzygies(a)
        c0, c1, c2 = c
        r01, r02, r10, r12, r20, r21 = r
        r_pairs = ((r01, r02), (r10, r12), (r20, r21))
        for i in range(3):
            others = [j for j in range(3) if j != i]
            j, k = others[0], others[1]
            V = list(c)
            V[i] -= 1
            V = tuple(V)
            N_i = c[i] * a[i] + a[j] + a[k]
            # Verify explicit dual witness for Sigma_V + Sigma_1 - N_i in S_+(a)
            rij, rik = r_pairs[i]
            dual_w = [0, 0, 0]
            dual_w[i] = c[i]
            dual_w[j] = V[j] - rij
            dual_w[k] = V[k] - rik
            check(dual_w[0] >= 1 and dual_w[1] >= 1 and dual_w[2] >= 1,
                  f"Dual witness not positive for a={a}, face i={i}")
            S_V = sum(ai * Vi for ai, Vi in zip(a, V))
            S_1 = sum(a)
            check(a[0] * dual_w[0] + a[1] * dual_w[1] + a[2] * dual_w[2] == S_V + S_1 - N_i,
                  f"Dual witness sum mismatch for a={a}, face i={i}")
            # Verify N_i is strictly ABSENT from B(V)
            w = find_box_witness(a, V, N_i)
            check(w is None, f"Unexpected box witness {w} for N_{i}={N_i} in B({V}) for a={a}")
            checked_faces += 1
    print(f"  Verified {checked_faces} boundary faces (15 tuples x 3 faces): N_i = c_i*a_i + a_j + a_k ALWAYS in mirror-intersection yet ABSENT from B(c - e_i) [EXACT]\n")


def suite4_lorentz_cut_cone_lifts():
    print("=== Suite 4: Full-Rank Lorentz Cut-Cone Lifts of Non-AP, Non-AAP, Non-CI 3-Gen Profiles ===")
    # Pick 4 genuinely non-AP, non-AAP, non-CI 3-gen tuples at V = c (or skewed V >= c)
    # Use odd p_bg so no midpoint collision
    configs = [
        ("non-AP/AAP #1", (5, 7, 13),   (4, 4, 2), 7,  3, 45),
        ("non-AP/AAP #2", (6, 7, 17),   (4, 5, 2), 9,  4, 56),
        ("non-AP/AAP #3", (7, 10, 29),  (7, 5, 2), 11, 5, 92),
        ("non-AP/AAP #4", (11, 13, 17), (7, 3, 4), 13, 6, 112),
    ]
    for label, a, V, p_bg, m_bg, T_pos in configs:
        c, r = herzog_syzygies(a)
        check(V[0] >= c[0] and V[1] >= c[1] and V[2] >= c[2], f"V < c for {label}")
        w = find_box_witness(a, V, T_pos)
        check(w is not None, f"No box witness for T_pos={T_pos} in {a}, V={V}")
        # Negative blocks: w_0 copies of a_0, w_1 copies of a_1, w_2 copies of a_2 -> total T_pos
        # Positive blocks: m_bg copies of p_bg + one remainder block E = T_pos - m_bg * p_bg
        E = T_pos - m_bg * p_bg
        check(E >= 3 and E != p_bg, f"Invalid remainder block E={E}")
        neg_blocks = [a[0]] * w[0] + [a[1]] * w[1] + [a[2]] * w[2]
        M, dim = build_cut_variance_matrix(p_bg, m_bg, [E], neg_blocks)
        det = bareiss_det(M)
        check(det != 0, f"Rank drop (det=0) for {label}")
        print(f"  [{label}] a={str(a):12s} V={str(V):9s} T_pos={T_pos:3d} v={str(w):9s} dim={dim:2d}x{dim:2d} det={det} [FULL RANK]")
    print()


def suite5_subthreshold_chamber_extinction():
    print("=== Suite 5: Sub-Threshold Herzog-Face Chamber Extinction & Full-Rank Revival ===")
    # Each case: drop V_i from c_i to c_i - 1, find an extinct hole N* in I_V^pal(a)
    # whose neighbors N*-1 and N*+1 are alive & full-rank, and show restoring V_i = c_i revives N* at full rank.
    transitions = [
        ("face i=0 drop", (5, 7, 13),  (3, 4, 2), (4, 4, 2), 7, 3),
        ("face i=1 drop", (6, 7, 17),  (4, 4, 2), (4, 5, 2), 9, 4),
        ("face i=2 drop", (5, 8, 17),  (5, 4, 1), (5, 4, 2), 9, 4),
    ]
    for label, a, V_sub, V_rev, p_bg, m_bg in transitions:
        c, r = herzog_syzygies(a)
        c0, c1, c2 = c
        r01, r02, r10, r12, r20, r21 = r
        g_plus = max(c1 * a[1] + r02 * a[2], r01 * a[1] + c2 * a[2])
        S_1 = sum(a)
        gF = g_plus - S_1
        S_sub = sum(ai * Vi for ai, Vi in zip(a, V_sub))
        lo, hi = g_plus + 1, S_sub - gF - 1
        bits_sub = box_sumset_bits(a, V_sub)
        holes = [N for N in range(lo, hi + 1) if not ((bits_sub >> N) & 1)]
        check(len(holes) >= 1, f"No holes found in {label}")
        # Pick first hole whose neighbors N-1 and N+1 are alive in V_sub
        chosen = None
        for N in holes:
            if ((bits_sub >> (N - 1)) & 1) and ((bits_sub >> (N + 1)) & 1):
                chosen = N
                break
        check(chosen is not None, f"No isolated hole in {label}")
        check(find_box_witness(a, V_sub, chosen) is None, "Extinct chamber unexpectedly witnessed")

        # Certify neighbors N-1 and N+1 alive & full-rank in V_sub
        dets_nbr = []
        for nbr in (chosen - 1, chosen + 1):
            w_n = find_box_witness(a, V_sub, nbr)
            check(w_n is not None, f"Neighbor {nbr} missing")
            E = nbr - m_bg * p_bg
            check(E >= 3, f"Invalid E={E}")
            neg_b = [a[0]] * w_n[0] + [a[1]] * w_n[1] + [a[2]] * w_n[2]
            M_n, _ = build_cut_variance_matrix(p_bg, m_bg, [E], neg_b)
            d_n = bareiss_det(M_n)
            check(d_n != 0, f"Neighbor {nbr} rank-deficient")
            dets_nbr.append(d_n)

        # Certify revival at V_rev = c
        w_rev = find_box_witness(a, V_rev, chosen)
        check(w_rev is not None, f"Chamber {chosen} not revived at V_rev={V_rev}")
        E_r = chosen - m_bg * p_bg
        neg_r = [a[0]] * w_rev[0] + [a[1]] * w_rev[1] + [a[2]] * w_rev[2]
        M_r, dim_r = build_cut_variance_matrix(p_bg, m_bg, [E_r], neg_r)
        d_r = bareiss_det(M_r)
        check(d_r != 0, f"Revived chamber {chosen} rank-deficient")

        print(f"  [{label}] a={str(a):10s} V:{V_sub}->{V_rev} (holes={len(holes)}): "
              f"N={chosen} EXTINCT; N-1={chosen-1} (det={dets_nbr[0]}) & N+1={chosen+1} (det={dets_nbr[1]}) ALIVE; "
              f"N={chosen} REVIVED v={w_rev} ({dim_r}x{dim_r}, det={d_r}) [EXACT]")
    print()


def main():
    neg = ("--negative" in sys.argv[1:])
    if neg:
        print("=== Running intentional --negative corruption check ===")
        suite1_herzog_kernel_and_apery(negative_mode=True)
        fail("Negative mode failed to trigger expected error")

    suite1_herzog_kernel_and_apery(negative_mode=False)
    suite2_full_set_equality_and_walk()
    suite3_coordinate_wise_sharpness()
    suite4_lorentz_cut_cone_lifts()
    suite5_subthreshold_chamber_extinction()
    print("ALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER/RATIONAL, ZERO FLOATS).")


if __name__ == "__main__":
    main()
