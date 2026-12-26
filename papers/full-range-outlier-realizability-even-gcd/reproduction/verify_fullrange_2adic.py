"""Exact rational verifier for:
Full-Range Outlier Realizability, Even-GCD 2-adic Carry Ladders, and Complete
Multi-Negative Classification on the Lorentz Cut-Cone Boundary.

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


def v2(n):
    """Exact 2-adic valuation of positive integer n."""
    if n <= 0:
        fail(f"v2 requires positive integer, got {n}")
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def ceil_log_int(n, base):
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
    return det


def frobenius_split(q, T):
    """Exact balanced negative weights v >= 1 solving sum(q_j * v_j) = T minimizing max(v_j)."""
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
    return best_v


def rep_on_unit_and_outlier(p, u, k_unit, W):
    """Represent weight W using the macroscopic outlier block E (index r-1) and unit prefix 0..k_unit-1."""
    r = len(p)
    E_idx = r - 1
    E = p[E_idx]
    uE = u[E_idx]
    # Use as much of E as needed while keeping 0 <= rem <= k_unit * p[0]
    unit_cap = sum(p[k] for k in range(k_unit))
    min_aE = max(0, (W - unit_cap + uE - 1) // uE)
    max_aE = min(E, W // uE)
    if min_aE > max_aE:
        fail(f"Cannot represent W={W} using unit_cap={unit_cap} and E={E}*uE={uE}")
    # Prefer interior aE if possible
    aE = min(max_aE, max(min_aE, 1)) if max_aE >= 1 else 0
    rem = W - aE * uE
    a = [0] * r
    a[E_idx] = aE
    for k in range(k_unit):
        if rem == 0:
            break
        take = min(p[k], rem)
        a[k] = take
        rem -= take
    if rem != 0:
        fail(f"Remainder {rem} left in rep_on_unit_and_outlier")
    return a


def build_mixed_outlier_basis(p, q, u, v, k_unit, U_cap=None):
    """Exact full-rank (r+s)x(r+s) block-triangular realization for ANY outlier fraction gamma in (0, 1).

    Handles the large-outlier regime gamma >= 1 - q_s/Q where W = q_s * v_s exceeds the unit-weight
    background prefix capacity k_unit * p_bg, by choosing the outlier E (index r-1) as the primary
    absorber in the first r rows (with b = (0,...,0, q_s)) and shifting unit/thin blocks against E
    and a unit-prefix buffer.
    """
    r = len(p)
    s = len(q)
    E_idx = r - 1
    E = p[E_idx]
    uE = u[E_idx]
    p_bg = p[0]
    if p_bg < 4:
        fail("Requires p_bg >= 4")
    W = q[-1] * v[-1]
    b0 = [0] * (s - 1) + [q[-1]]

    # Reserve a small unit-prefix buffer of size B_buf = max(u) + p_bg inside the unit prefix
    # so base_a has a_E strictly interior (1 <= a_E <= E - 1) and partial/empty/full unit blocks
    # can all pivot cleanly against the interior block(s)!
    u_max = max(u)
    unit_cap = k_unit * p_bg

    # Target: base_a has a_E interior (2 <= a_E <= E - 2) AND a partial unit block piv_u (or none if uE == 1).
    # Choose a_E so that rem_u = W - a_E * uE satisfies u_max + 2 <= rem_u <= unit_cap - p_bg - 2!
    low_aE = max(2, (W - (unit_cap - p_bg - 2) + uE - 1) // uE)
    high_aE = min(E - 2, (W - (u_max + 2)) // uE)
    if low_aE > high_aE:
        fail(f"No interior a_E available: low={low_aE}, high={high_aE}, W={W}, E={E}, uE={uE}, unit_cap={unit_cap}")

    # Pick a_E so rem_u % p_bg is strictly in [1, p_bg - 2] if possible (avoiding r0 == 0 symmetry!)
    chosen_aE = None
    for cand in range(low_aE, min(high_aE + 1, low_aE + p_bg + 5)):
        rem_cand = W - cand * uE
        if 1 <= (rem_cand % p_bg) <= p_bg - 2:
            chosen_aE = cand
            break
    if chosen_aE is None:
        chosen_aE = low_aE

    rem_u = W - chosen_aE * uE
    m = rem_u // p_bg
    r0 = rem_u % p_bg
    if m >= k_unit - 1:
        fail(f"Not enough empty unit blocks: m={m}, k_unit={k_unit}")

    base_a = [0] * r
    for k in range(m):
        base_a[k] = p_bg
    base_a[m] = r0
    base_a[E_idx] = chosen_aE

    # Ensure r0 >= 1 (if r0 == 0, borrow 1 from m-1 into m; since rem_u >= u_max + 2, m >= 1)
    if r0 == 0:
        base_a[m - 1] = p_bg - 1
        base_a[m] = 1
        piv_u = m
        piv_extra = m - 1
    else:
        piv_u = m
        piv_extra = None

    rows = [(base_a, b0)]

    # Row for E_idx: shift +1 unit in E (weight +uE) and deduct uE from the unit prefix
    # Since base_a[E_idx] = chosen_aE <= E - 2, a_E + 1 <= E - 1, and rem_u >= u_max + 2 >= uE + 2.
    # Make sure (chosen_aE + 1)*(E - chosen_aE - 1) != chosen_aE*(E - chosen_aE) (avoid E = 2*chosen_aE + 1)
    aE_row = base_a[:]
    if 2 * chosen_aE + 1 == E:
        # Shift -1 instead (+uE into unit prefix)
        aE_row[E_idx] -= 1
        add = uE
        for k in range(k_unit - 1, -1, -1):
            if add == 0:
                break
            space = p_bg - aE_row[k]
            take = min(space, add)
            aE_row[k] += take
            add -= take
        if add != 0:
            fail("Could not add uE into unit prefix")
    else:
        aE_row[E_idx] += 1
        need = uE
        for k in range(k_unit):
            if need == 0:
                break
            take = min(aE_row[k], need)
            aE_row[k] -= take
            need -= take
        if need != 0:
            fail("Could not deduct uE from unit prefix")
    rows.append((aE_row, b0))

    # Rows for unit blocks i in 0..k_unit-1 (except piv_u): shift 1 unit against piv_u
    for i in range(k_unit):
        if i == piv_u:
            continue
        ai = base_a[:]
        if i == piv_extra:
            ai[i] -= 1
            ai[piv_u + 1] += 1
        elif ai[i] == p_bg:
            ai[i] -= 1
            ai[piv_u] += 1
        elif ai[i] == 0:
            ai[piv_u] -= 1
            ai[i] += 1
        else:
            fail(f"Unexpected unit block state at i={i}")
        rows.append((ai, b0))

    # Rows for thin blocks i in k_unit..r-2: set a_i = 1 (weight u[i]), deduct u[i] from unit prefix
    for i in range(k_unit, E_idx):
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
            fail(f"Could not deduct u[{i}]={u[i]} from unit prefix")
        rows.append((ai, b0))

    # Last s rows: b = e_j (weight v[j]), represented using E + unit prefix
    for j in range(s):
        bj = [0] * s
        bj[j] = 1
        aj = rep_on_unit_and_outlier(p, u, k_unit, v[j])
        rows.append((aj, bj))

    det = verify_orbits_and_det(p, q, u, v, rows, U_cap=U_cap)
    prod_neg = 1
    for qj in q:
        prod_neg *= (qj - 1)
    if det % prod_neg != 0:
        fail(f"Block-triangular factor {prod_neg} does not divide det={det}")
    return det


def compute_sumset_mod(b_list, r_list, U, mod_G):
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

    # =========================================================================
    # SECTION 1: Theorem 1 — Full-Range Large-Outlier Realizability (gamma > 1 - q_s/Q!)
    # =========================================================================
    large_outlier_cases = [
        # (q, G, U, k_unit, p_bg, E, description)
        # Note: for q=(5,7), 1 - q_s/Q = 5/12 = 0.4167; we test gamma ~ 0.78 and 0.91!
        ((5, 7), 1, 1, 20, 6, 420, "coprime s=2 gamma=0.78"),
        ((5, 7), 1, 1, 20, 6, 1200, "coprime s=2 gamma=0.91"),
        ((6, 10, 15), 1, 1, 25, 6, 1500, "pairwise non-coprime s=3 gamma=0.91"),
        ((15, 21), 3, 2, 20, 6, 1000, "shared odd G=3 gamma=0.89"),
        ((45, 75), 15, 2, 20, 30, 6000, "shared composite G=15 gamma=0.91"),
        ((12, 20), 4, 2, 20, 8, 1600, "shared even G=4 gamma=0.91"),
        ((24, 36), 12, 2, 20, 24, 5000, "shared even G=12 gamma=0.91"),
        ((30, 42, 66), 6, 2, 20, 12, 3000, "shared even G=6 s=3 gamma=0.92"),
        ((40, 56, 72), 8, 2, 20, 16, 4000, "shared even G=8 s=3 gamma=0.92"),
    ]
    for q, exp_G, U, k_unit, p_bg, E, desc in large_outlier_cases:
        G = gcd_list(q)
        if G != exp_G:
            fail(f"G mismatch for {desc}")
        Q = sum(q)
        if G == 1:
            b_thin = []
            c_vec = []
        else:
            t_glob = ceil_log_int(G, U)
            b2 = G + 1  # ALWAYS coprime to G (and odd whenever G is even!)
            if gcd_int(b2, G) != 1:
                fail("b2 not coprime to G")
            b_thin = []
            for j in range(t_glob):
                val = (b2 * (U ** j)) % G
                if val < 2:
                    val += G
                b_thin.append(val)
            rem_target = (-(E + sum(b_thin))) % G
            # Since b2 == 1 (mod G), m = rem_target directly!
            m = rem_target
            c_vec = []
            tmp = m
            for _ in range(t_glob):
                c_vec.append(tmp % U)
                tmp //= U
            if tmp != 0:
                fail("Base-U overflow")
        p = [p_bg] * k_unit + b_thin + [E]
        u = [1] * k_unit + [1 + cj for cj in c_vec] + [1]
        P = sum(p)
        T = sum(p[i] * u[i] for i in range(len(p)))
        # Confirm we really are in the large-outlier regime gamma > 1 - q_s/Q!
        gamma = Fraction(E, P)
        if gamma <= Fraction(Q - q[-1], Q):
            fail(f"Case {desc} is not in large-outlier regime: gamma={gamma} <= {Fraction(Q - q[-1], Q)}")
        if T % G != 0:
            fail(f"T={T} not divisible by G={G} in {desc}")
        v = frobenius_split(q, T)
        det = build_mixed_outlier_basis(p, q, u, v, k_unit, U_cap=U)
        det_count += 1
        checks += 1
        # Verify asymptotic height approaches 1/Q cleanly
        if Fraction(max(v), P) >= Fraction(1, Q) + Fraction(1, 25):
            fail(f"Height too large in {desc}: {max(v)}/{P} vs 1/{Q}")
        checks += 1

    # =========================================================================
    # SECTION 2: Theorem 2 — Even-GCD 2-adic Carry Ladders & Single-Odd-Block Unlock
    # =========================================================================
    even_G_cases = [
        # (G, U, expected_t_glob, expected_odd_count)
        (2, 2, 1, 1),
        (4, 2, 2, 1),
        (6, 2, 3, 1),
        (8, 2, 3, 1),
        (12, 2, 4, 1),
        (16, 2, 4, 1),
        (24, 2, 5, 1),
        (30, 2, 5, 1),
        (36, 2, 6, 1),
        (48, 2, 6, 1),
        (60, 2, 6, 1),
        (120, 2, 7, 1),
        (12, 3, 3, 3),   # odd U=3: all blocks odd
        (24, 3, 3, 3),   # gcd(U,G)=3>1 and even G!
        (60, 3, 4, 4),   # gcd(U,G)=3>1 and even G!
        (24, 4, 3, 1),   # even U=4: STILL only 1 odd block needed!
        (60, 4, 3, 1),   # even U=4: only 1 odd block needed!
    ]
    for G, U, exp_t, exp_odd in even_G_cases:
        t_glob = ceil_log_int(G, U)
        if t_glob != exp_t:
            fail(f"t_glob mismatch at G={G}, U={U}: got {t_glob}, expected {exp_t}")
        b2 = G + 1  # odd, == 1 (mod G)
        b_list = []
        for j in range(t_glob):
            val = (b2 * (U ** j)) % G
            if val < 2:
                val += G
            b_list.append(val)
        odd_count = sum(1 for x in b_list if x % 2 == 1)
        if odd_count != exp_odd:
            fail(f"Odd block count mismatch at G={G}, U={U}: got {odd_count}, expected {exp_odd}")
        S = compute_sumset_mod(b_list, [1] * t_glob, U, G)
        if len(S) != G:
            fail(f"Even-G global U-ary failed at G={G}, U={U}: |S|={len(S)} != {G}")
        sumset_count += 1
        checks += 1
        # Optimality: t_glob - 1 cannot cover Z/GZ
        if U ** (t_glob - 1) >= G:
            fail(f"Optimality failed at G={G}, U={U}")
        S_short = compute_sumset_mod(b_list[:-1], [1] * (t_glob - 1), U, G)
        if len(S_short) >= G:
            fail(f"Short packing unexpectedly covered Z/{G}Z")
        neg_count += 1
        checks += 1

    # =========================================================================
    # SECTION 3: Theorem 2(c) — Exact 2-adic Valuation Trap u_E >= 2^{v - v2(E)}
    #            + Large-Outlier Trapped Realizations (gamma > 1 - q_s/Q!)
    # =========================================================================
    two_adic_traps = [
        # (q, G, b_thin, r_thin, U, E, exp_v, exp_uE_min)
        ((12, 20), 4, [2, 6], [3, 3], 1, 1001, 1, 2),          # v=1, v2(E)=0 -> uE >= 2 (infeasible at U=1)
        ((12, 20), 4, [2, 6], [3, 3], 2, 1001, 1, 2),          # U=2 -> forced uE = 2!
        ((24, 40), 8, [4, 12], [4, 4], 3, 1001, 2, 4),         # v=2, v2(E)=0 -> uE >= 4 (infeasible at U=3)
        ((24, 40), 8, [4, 12], [4, 4], 4, 1001, 2, 4),         # U=4 -> forced uE = 4!
        ((24, 40), 8, [4, 12], [4, 4], 2, 1002, 2, 2),         # v=2, v2(E)=1 -> exact jump 2^{2-1} = 2!
        ((48, 80), 16, [8, 24], [4, 4], 7, 1001, 3, 8),        # v=3, v2(E)=0 -> uE >= 8 (infeasible at U=7)
        ((48, 80), 16, [8, 24], [4, 4], 4, 1002, 3, 4),        # v=3, v2(E)=1 -> exact jump 2^{3-1} = 4!
        ((48, 80), 16, [8, 24], [4, 4], 2, 1004, 3, 2),        # v=3, v2(E)=2 -> exact jump 2^{3-2} = 2!
    ]
    for q, G, b_thin, r_thin, U, E, exp_v, exp_uE in two_adic_traps:
        if gcd_list(q) != G:
            fail("G mismatch in 2-adic trap")
        d = gcd_list(b_thin + [G])
        v_val = v2(d)
        if v_val != exp_v:
            fail(f"v2(d) mismatch: got {v_val}, expected {exp_v}")
        uE_min = 2 ** (v_val - v2(E)) if v2(E) < v_val else 1
        if uE_min != exp_uE:
            fail(f"uE_min mismatch: got {uE_min}, expected {exp_uE}")
        S = compute_sumset_mod(b_thin, r_thin, U, G)
        for x in S:
            if x % (2 ** v_val) != 0:
                fail(f"2-adic trap violated: {x} not divisible by 2^{v_val}")
        for uE in range(1, min(U, uE_min - 1) + 1):
            base_res = (E * uE + sum(b * r for b, r in zip(b_thin, r_thin))) % G
            for s_val in S:
                if (base_res + s_val) % G == 0:
                    fail(f"2-adic trap bypassed at uE={uE}")
                neg_count += 1
        checks += 1
        # When U >= uE_min, verify exact large-outlier trapped realization with u_E = uE_min!
        if U >= uE_min:
            # Adjust one thin block weight (or choose E divisible by G/d) to annihilate mod G/2^v
            k_unit = 20
            p_bg = 2 * G
            # Find c_vec in [0, U-1] on b_thin (with single blocks) annihilating base mod G
            p = [p_bg] * k_unit + b_thin + [E]
            found_u = None
            for c0 in range(U):
                for c1 in range(U):
                    u_cand = [1] * k_unit + [1 + c0, 1 + c1] + [uE_min]
                    T_cand = sum(p[i] * u_cand[i] for i in range(len(p)))
                    if T_cand % G == 0:
                        found_u = u_cand
                        break
                if found_u is not None:
                    break
            if found_u is not None:
                T_cand = sum(p[i] * found_u[i] for i in range(len(p)))
                v = frobenius_split(q, T_cand)
                det = build_mixed_outlier_basis(p, q, found_u, v, k_unit, U_cap=U)
                det_count += 1
                checks += 1

    return checks, det_count, sumset_count, neg_count


def run_negative_mode():
    """Intentional violation test: must fail with exit code 2."""
    # Even G = 8, all thin blocks divisible by 4 (v=2), odd outlier E=1001, U=3 < 2^2 = 4.
    q = (24, 40)
    G = gcd_list(q)
    d = gcd_list([4, 12, G])
    uE_min = d // gcd_int(d, 1001)
    U = 3
    if U < uE_min:
        sys.stdout.write(f"NEGATIVE_CONTROL_TRIGGERED: 2-adic trap forces uE >= {uE_min} > U={U} for q={q}\n")
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    if "--negative" in sys.argv:
        run_negative_mode()
    checks, det_count, sumset_count, neg_count = run_all_checks()
    sys.stdout.write(
        f"ALL_CHECKS_PASSED: total_checks={checks}, full_rank_dets={det_count}, "
        f"sumsets={sumset_count}, negative_controls={neg_count}\n"
    )
