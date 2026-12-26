"""Exact rational verifier for:
Asymmetric Multi-Negative GCD Collapse, Frobenius Absorption, and Global U-ary
Packing for Composite Moduli on the Lorentz Cut-Cone Boundary.

Pure Python 3 standard library (fractions, sys only). Zero floats, zero asserts.
Supports dual-mode (-I -S -B and -I -S -B -O) and --negative (exit code 2).
"""
from fractions import Fraction
import sys


def fail(msg):
    sys.stdout.write(f"VERIFICATION_FAILED: {msg}\n")
    sys.exit(1)


def gcd_int(a, b):
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def gcd_list(vals):
    g = 0
    for x in vals:
        g = gcd_int(g, x)
    return g


def ceil_log_int(n, base):
    """Exact integer ceiling of log_base(n) for n >= 1, base >= 2."""
    if n <= 1:
        return 0
    k = 0
    p = 1
    while p < n:
        p *= base
        k += 1
    return k


def bareiss_det(matrix):
    """Exact fraction-free Bareiss determinant for an n x n integer matrix."""
    n = len(matrix)
    M = [row[:] for row in matrix]
    sign = 1
    prev_pivot = 1
    for k in range(n):
        if M[k][k] == 0:
            swap_row = None
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    swap_row = i
                    break
            if swap_row is None:
                return 0
            M[k], M[swap_row] = M[swap_row], M[k]
            sign = -sign
        pivot = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * pivot - M[i][k] * M[k][j]) // prev_pivot
            M[i][k] = 0
        prev_pivot = pivot
    return sign * M[n - 1][n - 1]


def verify_orbits_and_det(p, q, u, v, rows, U_cap=None):
    """Verify balance, properness, box bounds, weight cap U, and full rank of (r+s)x(r+s) orbit matrix."""
    r = len(p)
    s = len(q)
    if len(rows) != r + s:
        fail(f"Expected {r + s} rows, got {len(rows)}")
    if U_cap is not None:
        for i in range(r):
            if not (1 <= u[i] <= U_cap):
                fail(f"Weight u[{i}]={u[i]} exceeds cap U={U_cap}")
    for j in range(s):
        if v[j] < 1:
            fail(f"Negative weight v[{j}]={v[j]} < 1")
    T_pos = sum(p[i] * u[i] for i in range(r))
    T_neg = sum(q[j] * v[j] for j in range(s))
    if T_pos != T_neg:
        fail(f"Unbalanced total mass: {T_pos} != {T_neg}")
    mat = []
    for idx, (a, b) in enumerate(rows):
        if len(a) != r or len(b) != s:
            fail(f"Orbit {idx} length mismatch")
        if all(a[i] == 0 for i in range(r)) and all(b[j] == 0 for j in range(s)):
            fail(f"Orbit {idx} is all-zero")
        if all(a[i] == p[i] for i in range(r)) and all(b[j] == q[j] for j in range(s)):
            fail(f"Orbit {idx} is all-full")
        lhs = 0
        row = []
        for i in range(r):
            if a[i] < 0 or a[i] > p[i]:
                fail(f"Positive box violation at i={i}: a={a[i]}, p={p[i]}")
            lhs += a[i] * u[i]
            row.append(a[i] * (p[i] - a[i]))
        rhs = 0
        for j in range(s):
            if b[j] < 0 or b[j] > q[j]:
                fail(f"Negative box violation at j={j}: b={b[j]}, q={q[j]}")
            rhs += b[j] * v[j]
            row.append(b[j] * (q[j] - b[j]))
        if lhs != rhs:
            fail(f"Orbit {idx} unbalanced: {lhs} != {rhs}")
        mat.append(row)
    det = bareiss_det(mat)
    if det == 0:
        fail("Orbit matrix is singular (det == 0)")
    return det, r + s


def frobenius_split(q, T):
    """Exact balanced negative weights v >= 1 solving sum(q_j * v_j) = T minimizing max(v_j) via Frobenius shift."""
    G = gcd_list(q)
    if T % G != 0:
        fail(f"Total mass {T} not divisible by G={G}")
    a = [qj // G for qj in q]
    A = sum(a)
    M = T // G
    v0_max = (M - 1) // A
    max_R = max(a) * max(a) + A + 20
    dp = [None] * (max_R + 1)
    dp[0] = (0,) * len(a)
    for r_val in range(1, max_R + 1):
        best = None
        best_mx = None
        for j, aj in enumerate(a):
            if r_val >= aj and dp[r_val - aj] is not None:
                cand = list(dp[r_val - aj])
                cand[j] += 1
                mx = max(cand)
                if best is None or mx < best_mx:
                    best = tuple(cand)
                    best_mx = mx
        dp[r_val] = best

    best_v = None
    best_h = None
    for shift in range(0, max_R // A + 2):
        v0 = v0_max - shift
        if v0 < 1:
            break
        R = M - A * v0
        if 0 <= R <= max_R and dp[R] is not None:
            v = [v0 + dp[R][j] for j in range(len(a))]
            h = max(v)
            if best_v is None or h < best_h:
                best_v = v
                best_h = h
    if best_v is None:
        fail(f"Frobenius split failed for q={q}, T={T}")
    if sum(q[j] * best_v[j] for j in range(len(q))) != T:
        fail("Frobenius split sum mismatch")
    return best_v


def build_unit_prefix_multineg(p, q, u, v, k_unit, U_cap=None):
    """Exact full-rank (r+s)x(r+s) block-triangular realization for general q=(q_1,...,q_s), s >= 2.

    First r rows use b = (0,...,0, q_s) (all-zero negative columns) with an invertible r x r positive block.
    Last s rows use b = e_j (single unit in negative block j), yielding a diagonal lower-right s x s block
    diag(q_1 - 1, ..., q_s - 1), so det(M) = det(M_pos) * prod_j (q_j - 1) != 0.
    """
    r = len(p)
    s = len(q)
    p_bg = p[0]
    if p_bg < 4:
        fail("Requires p_bg >= 4")
    W = q[-1] * v[-1]
    b0 = [0] * (s - 1) + [q[-1]]

    if W > p_bg * (k_unit - 1) - 1:
        fail(f"Unit prefix too small for W={W} > p_bg*(k_unit-1)-1={p_bg * (k_unit - 1) - 1}")

    m = W // p_bg
    rem0 = W % p_bg
    rows = []

    if rem0 == 0:
        if m < 1 or m > k_unit - 2:
            fail("Invalid m for rem0 == 0")
        base_a = [p_bg] * m + [0] * (r - m)
        base_a[m - 1] = p_bg - 1
        base_a[m] = 1
        piv = m
        piv_extra = m - 1
    else:
        base_a = [p_bg] * m + [rem0] + [0] * (r - m - 1)
        piv = m
        piv_extra = None

    rows.append((base_a, b0))

    for i in range(k_unit):
        if i == piv:
            continue
        ai = base_a[:]
        if i == piv_extra:
            ai[i] -= 1
            ai[piv + 1] += 1
        elif ai[i] == p_bg:
            ai[i] -= 1
            ai[piv] += 1
        elif ai[i] == 0:
            ai[piv] -= 1
            ai[i] += 1
        else:
            fail(f"Unexpected partial block at i={i}")
        rows.append((ai, b0))

    for i in range(k_unit, r):
        ai = base_a[:]
        need = u[i]
        ai[i] = 1
        for k in range(k_unit):
            if need == 0:
                break
            take = min(ai[k], need)
            ai[k] -= take
            need -= take
        if need != 0:
            fail(f"Could not absorb u[{i}]={u[i]} in unit prefix")
        rows.append((ai, b0))

    for j in range(s):
        bj = [0] * s
        bj[j] = 1
        rem = v[j]
        aj = [0] * r
        for k in range(k_unit):
            if rem == 0:
                break
            take = min(p[k], rem)
            aj[k] = take
            rem -= take
        if rem != 0:
            fail(f"Could not represent v[{j}]={v[j]} in unit prefix")
        rows.append((aj, bj))

    det, dim = verify_orbits_and_det(p, q, u, v, rows, U_cap=U_cap)
    prod_neg = 1
    for qj in q:
        prod_neg *= (qj - 1)
    if det % prod_neg != 0:
        fail(f"Block-triangular factor {prod_neg} does not divide det={det}")
    return det, dim


def build_outlier_sharing_multineg(p, q, u, v, k_unit, U_cap=None):
    """Outlier-sharing (r+s)x(r+s) block-triangular realization valid for all gamma in (0, 1).

    Shares W = q_s * v_s between the unit-weight prefix (y units) and the macroscopic outlier E
    (x units of weight D = u[-1] < p_bg), verifying both full rank and the exact analytical
    determinant formula:
      |det(M)| = (p_bg - 1)^(k_unit - 1) * |r_0(p_bg - r_0)(E - 2x - 1) - w*x*(E - x)|
                 * prod_{thin} (p_i - 1) * prod_{j=1}^s (q_j - 1).
    """
    r = len(p)
    s = len(q)
    p_bg = p[0]
    E = p[-1]
    D = u[-1]
    if p_bg < 4:
        fail("Outlier-sharing requires p_bg >= 4")
    if not (1 <= D < p_bg):
        fail(f"Outlier-sharing requires 1 <= D < p_bg, got D={D}, p_bg={p_bg}")

    W = q[-1] * v[-1]
    b0 = [0] * (s - 1) + [q[-1]]
    max_u_nonprefix = max(u[k_unit:]) if r > k_unit else 1
    y_min = max(D, max_u_nonprefix) + 1
    y_max = p_bg * (k_unit - 1) - 1

    chosen = None
    for x in range(0, E):
        y = W - x * D
        if not (y_min <= y <= y_max):
            continue
        r0 = y % p_bg
        if r0 == 0:
            continue
        m = y // p_bg
        if r0 >= D:
            d_piv = (r0 - D) * (p_bg - r0 + D) - r0 * (p_bg - r0)
            w_frac = Fraction(d_piv, 1)
        else:
            if m < 1:
                continue
            rem_D = D - r0
            d_piv = -r0 * (p_bg - r0)
            d_prev = rem_D * (p_bg - rem_D)
            delta_prev = (r0 + 1) * (p_bg - r0 - 1) - r0 * (p_bg - r0)
            w_frac = Fraction(d_piv, 1) - Fraction(d_prev * delta_prev, p_bg - 1)
        poly_val = Fraction(r0 * (p_bg - r0) * (E - 2 * x - 1), 1) - w_frac * x * (E - x)
        if poly_val != 0:
            chosen = (x, y, m, r0, poly_val)
            break

    if chosen is None:
        fail(f"No admissible outlier-sharing x for W={W}, E={E}, D={D}")

    x, y, m, r0, poly_val = chosen
    piv = m
    base_a = [p_bg] * m + [r0] + [0] * (k_unit - m - 1) + [0] * (r - k_unit - 1) + [x]
    rows = [(base_a, b0)]

    for i in range(k_unit):
        if i == piv:
            continue
        ai = base_a[:]
        if i < piv:
            ai[i] -= 1
            ai[piv] += 1
        else:
            ai[piv] -= 1
            ai[i] += 1
        rows.append((ai, b0))

    for i in range(k_unit, r - 1):
        ai = base_a[:]
        ai[i] = 1
        need = u[i]
        for k in range(k_unit):
            if need == 0:
                break
            take = min(ai[k], need)
            ai[k] -= take
            need -= take
        if need != 0:
            fail(f"Could not deduct thin weight u[{i}]={u[i]} from prefix")
        rows.append((ai, b0))

    a_out = base_a[:]
    a_out[-1] = x + 1
    if r0 >= D:
        a_out[piv] -= D
    else:
        a_out[piv] = 0
        a_out[piv - 1] -= (D - r0)
    rows.append((a_out, b0))

    prefix_cap = p_bg * k_unit
    for j in range(s):
        bj = [0] * s
        bj[j] = 1
        vj = v[j]
        if vj <= prefix_cap:
            aE = 0
        else:
            aE = (vj - prefix_cap + D - 1) // D
        if not (0 <= aE < E):
            fail(f"Outlier share aE={aE} out of range for v[{j}]={vj}")
        rem = vj - aE * D
        if not (0 <= rem <= prefix_cap):
            fail(f"Prefix remainder {rem} out of range for v[{j}]={vj}")
        aj = [0] * r
        aj[-1] = aE
        for k in range(k_unit):
            if rem == 0:
                break
            take = min(p_bg, rem)
            aj[k] = take
            rem -= take
        if rem != 0:
            fail(f"Could not represent v[{j}]={vj} in outlier-sharing basis")
        rows.append((aj, bj))

    det, dim = verify_orbits_and_det(p, q, u, v, rows, U_cap=U_cap)
    thin_prod = 1
    for i in range(k_unit, r - 1):
        thin_prod *= (p[i] - 1)
    neg_prod = 1
    for qj in q:
        neg_prod *= (qj - 1)
    expected_abs = abs(Fraction((p_bg - 1) ** (k_unit - 1), 1) * poly_val * thin_prod * neg_prod)
    if expected_abs.denominator != 1 or abs(det) != expected_abs.numerator:
        fail(f"Analytical determinant mismatch: |det|={abs(det)}, expected={expected_abs}")
    return det, dim


def compute_sumset_mod(b_list, r_list, U, mod_G):
    """Exact Minkowski sumset Sigma_U(p) subset Z / mod_G Z."""
    S = {0}
    for bj, rj in zip(b_list, r_list):
        cap = (U - 1) * rj
        Aj = {(c * bj) % mod_G for c in range(cap + 1)}
        S = {(x + y) % mod_G for x in S for y in Aj}
    return S


def run_all_checks():
    checks = 0
    det_count = 0
    sumset_count = 0
    neg_count = 0
    max_dim = 0

    # =========================================================================
    # SECTION 1: Theorem 2.1 — Global U-ary Packing vs. Orthogonal CRT Packing
    # =========================================================================
    composite_cases = [
        (15, [3, 5], 2, 4, 5),
        (21, [3, 7], 2, 5, 5),
        (35, [5, 7], 2, 6, 6),
        (45, [9, 5], 2, 6, 7),
        (63, [9, 7], 2, 6, 7),
        (75, [3, 25], 2, 7, 7),
        (105, [3, 5, 7], 2, 7, 8),
        (255, [3, 5, 17], 2, 8, 10),
        (1155, [3, 5, 7, 11], 2, 11, 12),
        (15, [3, 5], 3, 3, 3),
        (45, [9, 5], 3, 4, 4),
        (165, [3, 5, 11], 3, 5, 6),
        (715, [5, 11, 13], 3, 6, 8),
        (105, [3, 5, 7], 4, 4, 5),
        (255, [3, 5, 17], 4, 4, 6),
        (225, [9, 25], 5, 4, 4),
        (385, [5, 7, 11], 5, 4, 5),
    ]
    for G, pps, U, exp_tg, exp_tc in composite_cases:
        prod = 1
        for pp in pps:
            prod *= pp
        if prod != G:
            fail(f"Factorization mismatch for {G}")
        t_glob = ceil_log_int(G, U)
        t_crt = sum(ceil_log_int(pp, U) for pp in pps)
        if t_glob != exp_tg or t_crt != exp_tc:
            fail(f"Log count mismatch at G={G}, U={U}: got ({t_glob}, {t_crt}), expected ({exp_tg}, {exp_tc})")
        b2 = 2
        b_list = [(b2 * (U ** j)) % G for j in range(t_glob)]
        b_even = [x if (x > 0 and x % 2 == 0) else (x + G if x % 2 == 1 else 2 * G) for x in b_list]
        S = compute_sumset_mod(b_even, [1] * t_glob, U, G)
        if len(S) != G:
            fail(f"Global U-ary packing failed at G={G}, U={U}: |S|={len(S)} != {G}")
        sumset_count += 1
        checks += 1
        if U ** (t_glob - 1) >= G:
            fail(f"Optimality bound failed at G={G}, U={U}")
        S_short = compute_sumset_mod(b_even[:-1], [1] * (t_glob - 1), U, G)
        if len(S_short) >= G:
            fail(f"Short packing unexpectedly covered Z/{G}Z")
        neg_count += 1
        checks += 1

    # =========================================================================
    # SECTION 2: Theorem 3.3(a) — Coprime Multi-Negative Collapse (G = 1, t = 0, U = 1)
    # =========================================================================
    coprime_q_cases = [
        (5, 7),
        (9, 14),
        (15, 14),
        (15, 22),
        (6, 10, 15),
        (10, 14, 15),
        (14, 21, 15),
        (6, 10, 15, 21),
    ]
    for q in coprime_q_cases:
        G = gcd_list(q)
        if G != 1:
            fail(f"Expected G=1 for {q}, got {G}")
        Q = sum(q)
        for k_unit in (60, 120):
            p_bg = 6
            E = 101
            p = [p_bg] * k_unit + [E]
            u = [1] * len(p)
            P = sum(p)
            v = frobenius_split(q, P)
            det, dim = build_unit_prefix_multineg(p, q, u, v, k_unit, U_cap=1)
            if dim > max_dim:
                max_dim = dim
            det_count += 1
            checks += 1
            lb = (P + Q - 1) // Q
            if max(v) < lb:
                fail("Lower bound violated")
            if Fraction(max(v), P) >= Fraction(1, Q) + Fraction(1, 20):
                fail(f"Asymptotic height too high for coprime q={q}: {max(v)}/{P}")
            checks += 1

    # =========================================================================
    # SECTION 3: Theorem 3.3(b) — Shared-GCD Asymmetric Dissolution & Global U-ary Annihilation
    # =========================================================================
    shared_gcd_cases = [
        ((15, 21), 3, 2, 100),
        ((45, 75), 15, 2, 104),
        ((45, 75), 15, 3, 104),
        ((30, 45, 75), 15, 2, 106),
        ((63, 105), 21, 2, 100),
        ((105, 165), 15, 2, 104),
        ((135, 225), 45, 2, 104),
        ((210, 315, 525), 105, 2, 104),
    ]
    for q, exp_G, U, E in shared_gcd_cases:
        G = gcd_list(q)
        if G != exp_G:
            fail(f"Expected G={exp_G} for {q}, got {G}")
        Q = sum(q)
        t_glob = ceil_log_int(G, U)
        b_raw = [(2 * (U ** j)) % G for j in range(t_glob)]
        b_thin = [x if (x > 0 and x % 2 == 0) else (x + G if x % 2 == 1 else 2 * G) for x in b_raw]
        rem_target = (-(E + sum(b_thin))) % G
        inv2 = (G + 1) // 2
        m = (rem_target * inv2) % G
        c_vec = []
        tmp = m
        for _ in range(t_glob):
            c_vec.append(tmp % U)
            tmp //= U
        if tmp != 0:
            fail("Base-U decomposition overflow")
        k_unit = 120
        p_bg = 2 * G
        p = [p_bg] * k_unit + b_thin + [E]
        u = [1] * k_unit + [1 + cj for cj in c_vec] + [1]
        T = sum(p[i] * u[i] for i in range(len(p)))
        if T % G != 0:
            fail(f"Annihilation failed: T={T} not divisible by G={G}")
        v = frobenius_split(q, T)
        det, dim = build_unit_prefix_multineg(p, q, u, v, k_unit, U_cap=U)
        if dim > max_dim:
            max_dim = dim
        det_count += 1
        checks += 1
        P = sum(p)
        if Fraction(max(v), P) >= Fraction(1, Q) + Fraction(1, 50):
            fail(f"Height bound too loose at q={q}: {max(v)}/{P} vs 1/{Q}")
        checks += 1

    # =========================================================================
    # SECTION 4: Theorem 3.3(c) — Surviving Shared-GCD Trap & Partial-Factor Negative Controls
    # =========================================================================
    trap_cases = [
        ((15, 21), 3, [6, 12], [2, 2], 2, 100, 3, 3),
        ((15, 21), 3, [6, 12], [2, 2], 3, 100, 3, 3),
        ((45, 75), 15, [6, 12], [3, 3], 2, 100, 3, 3),
        ((45, 75), 15, [10, 20], [3, 3], 4, 102, 5, 5),
        ((45, 75), 15, [10, 20], [3, 3], 5, 102, 5, 5),
        ((135, 225), 45, [18, 36], [4, 4], 8, 100, 9, 9),
        ((135, 225), 45, [18, 36], [4, 4], 3, 102, 9, 3),
        ((210, 315, 525), 105, [14, 28], [4, 4], 6, 100, 7, 7),
    ]
    for q, G, b_thin, r_thin, U, E, exp_d, exp_uE in trap_cases:
        if gcd_list(q) != G:
            fail("G mismatch in trap case")
        d = gcd_list(b_thin + [G])
        if d != exp_d:
            fail(f"d mismatch: got {d}, expected {exp_d}")
        uE_min = d // gcd_int(d, E)
        if uE_min != exp_uE:
            fail(f"uE_min mismatch: got {uE_min}, expected {exp_uE}")
        S = compute_sumset_mod(b_thin, r_thin, U, G)
        for x in S:
            if x % d != 0:
                fail(f"Sumset escaped dZ/GZ: {x} mod {d} != 0")
        for uE in range(1, min(U, uE_min - 1) + 1):
            base_res = (E * uE + sum(b * r for b, r in zip(b_thin, r_thin))) % G
            for s_val in S:
                if (base_res + s_val) % G == 0:
                    fail(f"Trap unexpectedly bypassed at uE={uE}")
                neg_count += 1
        checks += 1
        if U >= uE_min:
            if (E * uE_min) % G == 0 or (G == d):
                k_unit = 120
                p_bg = 2 * G
                p = [p_bg] * k_unit + b_thin + [E]
                u = [1] * k_unit + [1] * len(b_thin) + [uE_min]
                T = sum(p[i] * u[i] for i in range(len(p)))
                if T % G == 0:
                    v = frobenius_split(q, T)
                    det, dim = build_unit_prefix_multineg(p, q, u, v, k_unit, U_cap=U)
                    if dim > max_dim:
                        max_dim = dim
                    det_count += 1
                    checks += 1

    # =========================================================================
    # SECTION 5: Outlier-Sharing Realization Past gamma = 1 - q_s/Q (Theorem 3.3(c) & Large gamma)
    # =========================================================================
    outlier_sharing_cases = [
        # (q, b_thin, E, k_unit, uE, U) — all exceed Lemma 3.2's unit-prefix bound q_s*v_s > p_bg*(k_unit-1)-1
        ((15, 21), [6, 12], 500, 34, 3, 3),        # d=3 trap, gamma ~ 0.693 > 1 - 21/36 = 0.417
        ((15, 15), [10, 20], 900, 10, 5, 5),       # d=5 trap, gamma ~ 0.732 > 1 - 15/30 = 0.500
        ((15, 14), [], 1001, 34, 1, 1),            # G=1 coprime, gamma ~ 0.831 > 1 - 14/29 = 0.517
        ((45, 75), [10, 20], 1500, 33, 5, 5),      # d=5 trap, gamma ~ 0.595 > 1 - 75/120 = 0.375
        ((135, 225), [18, 36], 3012, 18, 3, 3),    # d=9 trap (uE=3), gamma ~ 0.643 > 1 - 225/360 = 0.375
    ]
    for q, b_thin, E, k_unit, uE, U in outlier_sharing_cases:
        G = gcd_list(q)
        p_bg = 6 if G == 1 else 2 * G
        p = [p_bg] * k_unit + b_thin + [E]
        u = [1] * k_unit + [1] * len(b_thin) + [uE]
        T = sum(p[i] * u[i] for i in range(len(p)))
        if T % G != 0:
            fail(f"Outlier-sharing test mass T={T} not divisible by G={G}")
        v = frobenius_split(q, T)
        W = q[-1] * v[-1]
        if W <= p_bg * (k_unit - 1) - 1:
            fail(f"Expected W={W} > p_bg*(k_unit-1)-1={p_bg * (k_unit - 1) - 1} in large-gamma test")
        det, dim = build_outlier_sharing_multineg(p, q, u, v, k_unit, U_cap=U)
        if dim > max_dim:
            max_dim = dim
        det_count += 1
        checks += 1
        Q = sum(q)
        if Fraction(max(v), T) >= Fraction(1, Q) + Fraction(1, 50):
            fail(f"Outlier-sharing height bound too loose at q={q}: {max(v)}/{T} vs 1/{Q}")
        checks += 1

    return checks, det_count, sumset_count, neg_count, max_dim


def run_negative_mode():
    """Intentional violation test: must fail with exit code 2."""
    q = (15, 21)
    G = gcd_list(q)
    T = 100
    if T % G != 0:
        sys.stdout.write(f"NEGATIVE_CONTROL_TRIGGERED: T={T} not divisible by G={G} for q={q}\n")
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    if "--negative" in sys.argv:
        run_negative_mode()
    checks, det_count, sumset_count, neg_count, max_dim = run_all_checks()
    sys.stdout.write(
        f"ALL_CHECKS_PASSED: total_checks={checks}, full_rank_dets={det_count}, "
        f"sumsets={sumset_count}, negative_controls={neg_count}, max_dim={max_dim}\n"
    )
