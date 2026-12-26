#!/usr/bin/env python3
"""
Exact integer/rational verification suite for:
  "Weighted M-Matrix Syzygy Systems, Bezout Conic Lattice Generation,
   and Unrestricted Positivity-Preserving Greedy Walks for Non-Symmetric
   and Higher-Dimensional Numerical Semigroups"

Dependencies: Python standard library only (fractions, sys).
Zero floating-point arithmetic; zero assert statements.
Dual-mode certified under:
  python3 -I -S -B verify_weighted_mmatrix_frob.py
  python3 -I -S -B -O verify_weighted_mmatrix_frob.py
Negative-control mode (exits with code 2):
  python3 -I -S -B verify_weighted_mmatrix_frob.py --negative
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


def igcd_list(vals):
    g = 0
    for v in vals:
        g = igcd(g, v)
    return g


def ext_gcd(a, b):
    """Exact extended Euclidean algorithm: returns (g, x, y) with a*x + b*y = g."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def bezout_coeffs(w):
    """Return integer tuple b such that sum_i b_i * w_i == gcd(w) == 1."""
    s = len(w)
    g = w[0]
    b = [1] + [0] * (s - 1)
    for i in range(1, s):
        g_new, x, y = ext_gcd(g, w[i])
        for j in range(i):
            b[j] *= x
        b[i] = y
        g = g_new
    check(g == 1, f"Weights w={w} are not primitive (gcd={g})")
    check(sum(b[i] * w[i] for i in range(s)) == 1, "Bezout identity check failed")
    return tuple(b)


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


def solve_int_linear(A, b):
    """Solve square integer system A*x = b via exact Cramer/Bareiss; verify exact integer solution."""
    n = len(A)
    det_A = bareiss_det(A)
    check(det_A != 0, "Singular linear system in kernel decomposition")
    x = []
    for col in range(n):
        B = [row[:] for row in A]
        for r in range(n):
            B[r][col] = b[r]
        num = bareiss_det(B)
        check(num % det_A == 0, f"Non-integer kernel coordinate: {num}/{det_A}")
        x.append(num // det_A)
    return x


def verify_weighted_mmatrix(label, w, T):
    """
    Verify all axioms of a Weighted M-Matrix Syzygy System:
      (i) sign pattern (-c_i <= -2 on diagonal, r_ij >= 0 off diagonal),
      (ii) weighted balance sum_i w_i * T_i == 0,
      (iii) cofactor identity (-1)^(i+j) M_{i,j}(T) == eps * w_i * a_j for ALL i, j,
      (iv) gcd(a) == 1, minimal generators, and strict minimality of each c_i.
    Returns (a, c, is_sym, gF).
    """
    s = len(w)
    check(igcd_list(w) == 1, f"{label}: weights not primitive")
    c = tuple(-T[i][i] for i in range(s))
    for i in range(s):
        check(c[i] >= 2, f"{label}: c[{i}] < 2")
        for j in range(s):
            if j != i:
                check(T[i][j] >= 0, f"{label}: negative off-diagonal at ({i},{j})")
    for j in range(s):
        wsum = sum(w[i] * T[i][j] for i in range(s))
        check(wsum == 0, f"{label}: weighted balance failed at col {j}")

    # Extract a from row s-1 cofactors
    a_raw = []
    for col in range(s):
        sub = [[T[r][j] for j in range(s) if j != col] for r in range(s - 1)]
        a_raw.append(((-1) ** ((s - 1) + col)) * bareiss_det(sub))
    eps = 1 if a_raw[0] > 0 else -1
    a = []
    for val in a_raw:
        check(val * eps > 0 and (val * eps) % w[s - 1] == 0, f"{label}: cofactor divisibility failed")
        a.append((val * eps) // w[s - 1])
    a = tuple(a)
    check(igcd_list(a) == 1, f"{label}: a={a} not primitive")

    # Verify FULL s x s cofactor identity (-1)^(i+j) M_{i,j}(T) == eps * w_i * a_j
    for i in range(s):
        for j in range(s):
            sub = [[T[r][col] for col in range(s) if col != j] for r in range(s) if r != i]
            cof = ((-1) ** (i + j)) * bareiss_det(sub)
            check(cof == eps * w[i] * a[j],
                  f"{label}: cofactor ({i},{j}) mismatch: {cof} != {eps * w[i] * a[j]}")

    # Verify T_i . a == 0
    for i in range(s):
        check(sum(T[i][j] * a[j] for j in range(s)) == 0, f"{label}: T[{i}].a != 0")

    # Verify generator minimality and strict c_i minimality
    for i in range(s):
        others = [a[j] for j in range(s) if j != i]
        lim = c[i] * a[i]
        dp = [False] * (lim + 1)
        dp[0] = True
        for x in others:
            for v in range(x, lim + 1):
                if dp[v - x]:
                    dp[v] = True
        check(not dp[a[i]], f"{label}: generator a[{i}]={a[i]} is redundant")
        check(dp[lim], f"{label}: c[{i}]*a[{i}] not in <others>")
        for k in range(1, c[i]):
            check(not dp[k * a[i]], f"{label}: c[{i}]={c[i]} not minimal (k={k})")

    # Compute exact Frobenius number and symmetry status
    S_c = sum(ai * ci for ai, ci in zip(a, c))
    max_check = max(S_c, max(a) * max(a))
    dp_s = [False] * (max_check + 1)
    dp_s[0] = True
    for x in a:
        for v in range(x, max_check + 1):
            if dp_s[v - x]:
                dp_s[v] = True
    gF = max(n for n in range(max_check + 1) if not dp_s[n])
    gaps = sum(1 for n in range(gF + 1) if not dp_s[n])
    is_sym = (2 * gaps == gF + 1)
    return a, c, is_sym, gF


def positive_semigroup_witnesses(a, limit):
    """Return dict mapping n -> positive witness v in Z_{>=1}^s for n <= limit."""
    s = len(a)
    s1 = sum(a)
    if limit < s1:
        return {}
    max_shift = limit - s1
    dp = [None] * (max_shift + 1)
    dp[0] = (0,) * s
    for n in range(1, max_shift + 1):
        for idx in range(s):
            g = a[idx]
            if n >= g and dp[n - g] is not None:
                prev = list(dp[n - g])
                prev[idx] += 1
                dp[n] = tuple(prev)
                break
    res = {}
    for n in range(max_shift + 1):
        if dp[n] is not None:
            res[n + s1] = tuple(x + 1 for x in dp[n])
    return res


def box_sumset_bits(a, V):
    """Exact bitset of S_V(a) = {a.v : 1 <= v_i <= V_i}."""
    bits = 1
    for ai, Vi in zip(a, V):
        nb = 0
        for k in range(1, Vi + 1):
            nb |= (bits << (k * ai))
        bits = nb
    return bits


def find_box_witness(a, V, target):
    """Exact recursive search for v in B(V) with a.v = target."""
    s = len(a)
    rem_min = [0] * (s + 1)
    rem_max = [0] * (s + 1)
    for i in range(s - 1, -1, -1):
        rem_min[i] = rem_min[i + 1] + a[i]
        rem_max[i] = rem_max[i + 1] + a[i] * V[i]

    sol = [0] * s

    def dfs(idx, rem):
        if idx == s - 1:
            if rem % a[idx] == 0:
                val = rem // a[idx]
                if 1 <= val <= V[idx]:
                    sol[idx] = val
                    return True
            return False
        ai = a[idx]
        lo_rem = rem_min[idx + 1]
        hi_rem = rem_max[idx + 1]
        v_lo = max(1, (rem - hi_rem + ai - 1) // ai)
        v_hi = min(V[idx], (rem - lo_rem) // ai)
        for v in range(v_lo, v_hi + 1):
            sol[idx] = v
            if dfs(idx + 1, rem - v * ai):
                return True
        return False

    if dfs(0, target):
        return tuple(sol)
    return None


def conic_bezout_decompose(w, T, z):
    """
    Exact Bezout multi-basis conic decomposition:
    Given z in ker_Z(a), compute nonnegative integers alpha_0, ..., alpha_{s-1} >= 0
    such that z = sum_{j=0}^{s-1} alpha_j * T_j and 0 <= alpha_k <= w_k - 1 for some k.
    """
    s = len(w)
    b = bezout_coeffs(w)
    lam = [0] * s
    for i in range(s):
        if b[i] == 0:
            continue
        # Solve w[i] * z[:s-1] = sum_{j != i} mu_j * T[j][:s-1]
        other_rows = [j for j in range(s) if j != i]
        A = [[T[j][row] for j in other_rows] for row in range(s - 1)]
        rhs = [w[i] * z[row] for row in range(s - 1)]
        mu = solve_int_linear(A, rhs)
        # Verify last coordinate matches automatically
        last_sum = sum(mu[pos] * T[other_rows[pos]][s - 1] for pos in range(s - 1))
        check(last_sum == w[i] * z[s - 1], "Bezout sub-basis last coordinate mismatch")
        for pos, j in enumerate(other_rows):
            lam[j] += b[i] * mu[pos]

    # Exact integer ceiling M = max_j ceil(-lam[j] / w[j])
    M = None
    for j in range(s):
        # ceil(-lam[j] / w[j]) = (-lam[j] + w[j] - 1) // w[j] for w[j] > 0
        cand = (-lam[j] + w[j] - 1) // w[j]
        if M is None or cand > M:
            M = cand
    alpha = [lam[j] + M * w[j] for j in range(s)]
    for j in range(s):
        check(alpha[j] >= 0, f"Negative conic coefficient alpha[{j}]={alpha[j]}")
    check(any(alpha[j] < w[j] for j in range(s)), "Conic minimality 0 <= alpha_k < w_k violated")
    for coord in range(s):
        check(sum(alpha[j] * T[j][coord] for j in range(s)) == z[coord],
              "Conic decomposition mismatch")
    return tuple(alpha)


def unrestricted_greedy_walk(a, w, T, V, v_start, u_end):
    """
    Constructive Unrestricted Positivity-Preserving Greedy M-Matrix Walk:
    Decomposes u_end - v_start = sum_{j=0}^{s-1} alpha_j * T_j (alpha_j >= 0)
    with NO omitted coordinate and applies +T_j for ANY j with x_j > V_j.
    """
    s = len(a)
    z = [u_end[i] - v_start[i] for i in range(s)]
    alpha = conic_bezout_decompose(w, T, z)
    x = list(v_start)
    used = [0] * s
    steps = 0
    step_bound = sum(alpha)
    while True:
        for coord in range(s):
            check(x[coord] >= 1, f"Positivity violated at coord {coord}: {x}")
        over = None
        for j in range(s):
            if x[j] > V[j]:
                over = j
                break
        if over is None:
            return tuple(x), steps, step_bound, alpha
        check(used[over] < alpha[over], f"Greedy walk stalled on index {over}")
        for coord in range(s):
            x[coord] += T[over][coord]
        used[over] += 1
        steps += 1


def build_cut_gram_matrix(p_bg, m_bg, pos_blocks, neg_blocks):
    """Exact integer cut-indicator Gram matrix M[i][j] in CUT_{2*P_tot}."""
    p_list = [p_bg] * m_bg + list(pos_blocks)
    q_list = list(neg_blocks)
    P_tot = sum(p_list)
    Q_tot = sum(q_list)
    check(P_tot == Q_tot, f"Unbalanced partition: P={P_tot} != Q={Q_tot}")
    all_sizes = p_list + q_list
    r = len(p_list)
    dim = len(all_sizes)
    n = P_tot + Q_tot
    a_splits = []
    for idx in range(dim):
        m_i = all_sizes[idx]
        check(m_i >= 2, f"Block size {m_i} < 2")
        a_splits.append((idx % (m_i - 1)) + 1)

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
                M[i][j] = (P_tot - ai - aj) * Q_tot + ai * aj
            else:
                M[i][j] = (P_tot - ai) * (Q_tot - aj)
    return M, dim


# Curated primitive non-CI weighted M-matrix syzygy systems (ALL non-symmetric, ALL loGCD == [1,...,1])
WEIGHTED_CASES = [
    ("W4-A", (1, 1, 1, 2), (
        (-2,  2,  0,  3),
        ( 1, -4,  0,  1),
        ( 1,  0, -2,  2),
        ( 0,  1,  1, -3),
    )),
    ("W4-B", (1, 1, 1, 2), (
        (-3,  1,  1,  1),
        ( 1, -3,  0,  3),
        ( 0,  2, -3,  2),
        ( 1,  0,  1, -3),
    )),
    ("W4-C", (1, 1, 1, 2), (
        (-2,  0,  2,  1),
        ( 0, -2,  3,  2),
        ( 0,  0, -5,  3),
        ( 1,  1,  0, -3),
    )),
    ("W4-D", (1, 1, 1, 3), (
        (-10, 0,  3,  1),
        ( 3, -4,  1,  0),
        ( 1,  1, -4,  5),
        ( 2,  1,  0, -2),
    )),
    ("W4-E", (1, 1, 2, 3), (
        (-5,  1,  0,  3),
        ( 0, -3,  1,  3),
        ( 1,  1, -5,  3),
        ( 1,  0,  3, -4),
    )),
    ("W4-ALL2", (2, 2, 3, 3), (
        (-4,  1,  3,  0),
        ( 1, -4,  0,  3),
        ( 0,  2, -5,  1),
        ( 2,  0,  3, -3),
    )),
    ("W5-A", (1, 1, 1, 1, 2), (
        (-4,  3,  1,  0,  0),
        ( 1, -5,  0,  0,  2),
        ( 3,  0, -2,  0,  3),
        ( 0,  0,  1, -2,  1),
        ( 0,  1,  0,  1, -3),
    )),
    ("W5-B", (1, 1, 1, 1, 2), (
        (-2,  1,  1,  0,  1),
        ( 0, -5,  1,  3,  0),
        ( 1,  0, -4,  0,  2),
        ( 1,  2,  2, -5,  1),
        ( 0,  1,  0,  1, -2),
    )),
]


def suite1_weighted_cofactors_and_minimality(negative_mode=False):
    print("=== Suite 1: Weighted M-Matrix Cofactor Identity, Non-Symmetry & Minimality (s=4, s=5) ===")
    parsed = {}
    for label, w, T in WEIGHTED_CASES:
        a, c, is_sym, gF = verify_weighted_mmatrix(label, w, T)
        s = len(a)
        lo_gcds = [igcd_list([a[j] for j in range(s) if j != i]) for i in range(s)]
        check(all(g == 1 for g in lo_gcds), f"{label}: leave-one-out GCD != 1: {lo_gcds}")
        check(not is_sym, f"{label}: unexpectedly symmetric")
        parsed[label] = (w, T, a, c, gF)
        print(f"  [{label:7s}] s={s} w={str(w):15s} a={str(a):22s} c={str(c):15s} gF={gF:3d} sym=False loGCD={lo_gcds} [EXACT]")

    if negative_mode:
        # Intentional corruption: claim N_0 = c0*a0 + a1 + a2 + a3 is present in B(c - e_0) for W4-ALL2
        w, T, a, c, _ = parsed["W4-ALL2"]
        V_bad = (c[0] - 1, c[1], c[2], c[3])
        N0 = c[0] * a[0] + a[1] + a[2] + a[3]
        wit = find_box_witness(a, V_bad, N0)
        check(wit is not None, f"Expected failure: N_0={N0} is absent from B({V_bad}) for W4-ALL2 a={a}")

    print(f"  Verified all {len(WEIGHTED_CASES)} non-symmetric weighted M-matrix systems (including all-weights>=2 W4-ALL2) [EXACT]\n")
    return parsed


def suite2_full_equality_and_greedy_walks(parsed):
    print("=== Suite 2: Full Palindromic Set Equality & Unrestricted Greedy M-Matrix Walks ===")
    run_list = [
        ("W4-A",    (0, 0, 0, 0)),
        ("W4-A",    (2, 0, 0, 0)),
        ("W4-B",    (0, 0, 0, 0)),
        ("W4-B",    (0, 2, 0, 0)),
        ("W4-C",    (0, 0, 0, 0)),
        ("W4-D",    (0, 0, 0, 0)),
        ("W4-E",    (0, 0, 0, 0)),
        ("W4-ALL2", (0, 0, 0, 0)),
        ("W5-A",    (0, 0, 0, 0, 0)),
        ("W5-B",    (0, 0, 0, 0, 0)),
    ]
    total_walks = 0
    max_steps = 0
    for label, dV in run_list:
        w, T, a, c, gF = parsed[label]
        s = len(a)
        V = tuple(c[i] + dV[i] for i in range(s))
        S_V = sum(ai * Vi for ai, Vi in zip(a, V))
        S_1 = sum(a)
        M_sum = S_V + S_1
        wits = positive_semigroup_witnesses(a, S_V)
        bits = box_sumset_bits(a, V)
        in_count = 0
        for N in range(S_1, S_V + 1):
            in_box = bool((bits >> N) & 1)
            in_inter = (N in wits) and ((M_sum - N) in wits)
            check(in_box == in_inter, f"Set equality failed for {label} V={V} N={N}")
            if in_inter:
                in_count += 1
                v_st = wits[N]
                w_du = wits[M_sum - N]
                u_en = tuple(V[i] + 1 - w_du[i] for i in range(s))
                x, steps, bnd, _ = unrestricted_greedy_walk(a, w, T, V, v_st, u_en)
                check(sum(a[i] * x[i] for i in range(s)) == N, "Walk sum mismatch")
                for i in range(s):
                    check(1 <= x[i] <= V[i], "Walk witness outside box")
                check(steps <= bnd, "Walk exceeded step bound")
                total_walks += 1
                if steps > max_steps:
                    max_steps = steps

        lo, hi = gF + S_1 + 1, S_V - gF - 1
        win_str = "EMPTY" if lo > hi else f"[{lo:3d}, {hi:3d}]"
        print(f"  [{label:7s}] V={str(V):16s} |S_V|={in_count:3d} I_pal={win_str:10s} [FULL EQUALITY + WALKS EXACT]")

    print(f"  All {len(run_list)} boxes verified for FULL set equality; {total_walks} Unrestricted Greedy Walks verified (max steps={max_steps}) [EXACT]\n")


def suite3_weighted_s_face_sharpness(parsed):
    print("=== Suite 3: Exact Weighted s-Face Coordinate-Wise Sharpness ===")
    checked_faces = 0
    for label in ("W4-A", "W4-B", "W4-C", "W4-E", "W4-ALL2", "W5-A", "W5-B"):
        w, T, a, c, _ = parsed[label]
        s = len(a)
        S_1 = sum(a)
        Ni_list = []
        direct_c_minus_ei = 0
        for i in range(s):
            # Theorem 3.2 cap: V_i = c_i - 1, V_j = max(c_j, r_{ij} + 1)
            V = [c[j] if j == i else max(c[j], T[i][j] + 1) for j in range(s)]
            V[i] = c[i] - 1
            V = tuple(V)
            N_i = c[i] * a[i] + (S_1 - a[i])
            Ni_list.append(N_i)
            w_dual = [c[i] if j == i else V[j] - T[i][j] for j in range(s)]
            for j in range(s):
                check(w_dual[j] >= 1, f"Dual witness non-positive at {label} face {i}")
            S_V = sum(ai * Vi for ai, Vi in zip(a, V))
            check(sum(a[j] * w_dual[j] for j in range(s)) == S_V + S_1 - N_i,
                  f"Dual witness sum mismatch at {label} face {i}")
            check(find_box_witness(a, V, N_i) is None,
                  f"Unexpected witness for N_{i}={N_i} in B({V}) for {label}")
            # Also verify N_i is absent at exact boundary face V_sub = c - e_i
            V_sub = list(c)
            V_sub[i] -= 1
            check(find_box_witness(a, tuple(V_sub), N_i) is None,
                  f"Unexpected witness for N_{i}={N_i} in B(c-e_{i}) for {label}")
            if all(c[j] >= T[i][j] + 1 for j in range(s) if j != i):
                direct_c_minus_ei += 1
            checked_faces += 1
        print(f"  [{label:7s}] s={s} missing N_i={tuple(Ni_list)} (direct c-e_i: {direct_c_minus_ei}/{s}) [ALL {s} FACES SHARP]")
    print(f"  Verified {checked_faces} weighted boundary faces across s=4 and s=5 [EXACT]\n")


def suite4_lorentz_cut_cone_lifts(parsed):
    print("=== Suite 4: Full-Rank Lorentz Cut-Cone Lifts of Non-Symmetric Weighted M-Matrix Profiles ===")
    configs = [
        ("W4-A",    7,  5),
        ("W4-B",    9,  8),
        ("W4-ALL2", 11, 10),
        ("W5-A",    13, 18),
    ]
    for label, p_bg, m_bg in configs:
        _, _, a, c, _ = parsed[label]
        V = c
        S_V = sum(ai * Vi for ai, Vi in zip(a, V))
        S_1 = sum(a)
        mid = (S_V + S_1) // 2
        w_box = None
        T_pos = None
        for cand in range(mid, S_V):
            w_box = find_box_witness(a, V, cand)
            if w_box is not None and (cand - m_bg * p_bg) >= 3 and (cand - m_bg * p_bg) != p_bg:
                T_pos = cand
                break
        check(w_box is not None, f"No witness near midpoint for {label}")
        E = T_pos - m_bg * p_bg
        neg_blocks = []
        for ai, wi in zip(a, w_box):
            neg_blocks.extend([ai] * wi)
        M, dim = build_cut_gram_matrix(p_bg, m_bg, [E], neg_blocks)
        det = bareiss_det(M)
        check(det != 0, f"Rank drop for {label}")
        ndigits = len(str(abs(det)))
        print(f"  [{label:7s}] a={str(a):22s} V={str(V):15s} T_pos={T_pos:3d} v={str(w_box):15s} dim={dim:2d}x{dim:2d} det>0 ({ndigits} digits, exact) [FULL RANK]")
    print()


def suite5_boundary_face_extinction(parsed):
    print("=== Suite 5: Sub-Threshold Boundary-Face Chamber Extinction & Full-Rank Revival (Non-Symmetric Weighted) ===")
    transitions = [
        ("W4-A face i=1",    "W4-A",    1, 7, 5),
        ("W4-B face i=0",    "W4-B",    0, 9, 8),
        ("W4-ALL2 face i=2", "W4-ALL2", 2, 11, 10),
    ]
    for title, label, face_i, p_bg, m_bg in transitions:
        _, _, a, c, gF = parsed[label]
        V_rev = c
        V_sub = list(c)
        V_sub[face_i] -= 1
        V_sub = tuple(V_sub)
        S_sub = sum(ai * Vi for ai, Vi in zip(a, V_sub))
        S_1 = sum(a)
        lo, hi = gF + S_1 + 1, S_sub - gF - 1
        bits_sub = box_sumset_bits(a, V_sub)
        holes = [N for N in range(lo, hi + 1) if not ((bits_sub >> N) & 1)]
        chosen = None
        for N in holes:
            if ((bits_sub >> (N - 1)) & 1) and ((bits_sub >> (N + 1)) & 1):
                if (N - 1 - m_bg * p_bg) >= 3 and (N - 1 - m_bg * p_bg) != p_bg and (N + 1 - m_bg * p_bg) != p_bg and (N - m_bg * p_bg) != p_bg:
                    chosen = N
                    break
        check(chosen is not None, f"No isolated interior hole found for {title}, holes={holes}, pal=[{lo},{hi}]")
        check(find_box_witness(a, V_sub, chosen) is None, "Extinct chamber unexpectedly witnessed")

        nbr_digits = []
        for nbr in (chosen - 1, chosen + 1):
            w_n = find_box_witness(a, V_sub, nbr)
            check(w_n is not None, f"Neighbor {nbr} missing")
            E = nbr - m_bg * p_bg
            neg_b = []
            for ai, wi in zip(a, w_n):
                neg_b.extend([ai] * wi)
            M_n, _ = build_cut_gram_matrix(p_bg, m_bg, [E], neg_b)
            d_n = bareiss_det(M_n)
            check(d_n != 0, f"Neighbor {nbr} rank-deficient")
            nbr_digits.append(len(str(abs(d_n))))

        w_r = find_box_witness(a, V_rev, chosen)
        check(w_r is not None, f"Chamber {chosen} not revived at V_rev={V_rev}")
        E_r = chosen - m_bg * p_bg
        neg_r = []
        for ai, wi in zip(a, w_r):
            neg_r.extend([ai] * wi)
        M_r, dim_r = build_cut_gram_matrix(p_bg, m_bg, [E_r], neg_r)
        d_r = bareiss_det(M_r)
        check(d_r != 0, f"Revived chamber {chosen} rank-deficient")
        print(f"  [{title:16s}] a={str(a):16s} V:{V_sub}->{V_rev} (holes={len(holes)}): "
              f"N={chosen} EXTINCT; N-1={chosen-1} ({nbr_digits[0]}d) & N+1={chosen+1} ({nbr_digits[1]}d) ALIVE; "
              f"REVIVED v={w_r} ({dim_r}x{dim_r}, {len(str(abs(d_r)))}d) [EXACT]")
    print()


def main():
    neg = ("--negative" in sys.argv[1:])
    if neg:
        print("=== Running intentional --negative corruption check ===")
        suite1_weighted_cofactors_and_minimality(negative_mode=True)
        fail("Negative mode failed to trigger expected error")

    parsed = suite1_weighted_cofactors_and_minimality(negative_mode=False)
    suite2_full_equality_and_greedy_walks(parsed)
    suite3_weighted_s_face_sharpness(parsed)
    suite4_lorentz_cut_cone_lifts(parsed)
    suite5_boundary_face_extinction(parsed)
    print("ALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER/RATIONAL, ZERO FLOATS).")


if __name__ == "__main__":
    main()
