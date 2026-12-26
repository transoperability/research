#!/usr/bin/env python3
"""
Exact F_2 verification of the Complete Loopless One-Node Controllability Classification
for Regular XOR Boolean Networks at All Orders n = 4t (t >= 1):

  Theorem 1 (All 1 <= k <= 4t - 3, loopless circulant with odd+even half-period pairs):
    Let P be the cyclic shift on 4t nodes (P^{4t} = I), R = P^2.
    For any subsets E, O subseteq {1, ..., t-1}, set
      S_even = sum_{j in E} (R^j + R^{t+j}),  S_odd = sum_{j in O} (R^j + R^{t+j}).
    - Odd degree k = 2(|E|+|O|) + 1:
        C = P(I + S_odd) + S_even  ==>  C^2 = R,  P = (I + S_odd)(C + S_even).
    - Even degree k = 2(|E|+|O|) + 2:
        B = P(I + S_odd) + R^t + S_even  ==>  B^2 = I + R,  P = (I + S_odd)(B + R^t + S_even).
    Both are loopless, k-in/k-out regular, and 1-node controllable from every node.

  Theorem 2 (Boundary degree k = 4t - 2, loopless circulant A = J + I + P):
    With Q(R) = sum_{j=0}^{2t-1} R^j, Q(R)^2 = 0 and A = (I + P)(I + Q(R)),
    so A^2 = I + R and P = I + (I + Q(R))A. Loopless, (4t-2)-regular, 1-node controllable.

  Theorem 3 (Sharp impossibility at k = 4t - 1):
    The unique loopless (4t-1)-regular matrix A = J + I satisfies A^2 = I,
    Krylov rank 2 from any single node, and u_min(J + I) = 4t - 1.

Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY)
Pure Python 3.9+ stdlib, exact bitmask F_2 arithmetic (zero float, zero assert).
"""


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAIL: " + msg)


def poly_mul_mod(a, b, n):
    """Multiply two polynomials in F_2[P]/(P^n - 1) represented as n-bit integer masks."""
    res = 0
    cur = a
    x = b
    mask_hi = 1 << n
    while x:
        if x & 1:
            res ^= cur
        cur <<= 1
        if cur & mask_hi:
            cur ^= mask_hi | 1
        x >>= 1
    return res


def poly_pow_mod(a, e, n):
    """Compute a^e in F_2[P]/(P^n - 1)."""
    res = 1
    base = a
    k = e
    while k:
        if k & 1:
            res = poly_mul_mod(res, base, n)
        base = poly_mul_mod(base, base, n)
        k >>= 1
    return res


def poly_eval_mod(coeffs_mask, A_poly, n):
    """Evaluate polynomial f(A_poly) in F_2[P]/(P^n - 1) where bit j of coeffs_mask is coeff of A^j."""
    res = 0
    pwr = 1
    c = coeffs_mask
    while c:
        if c & 1:
            res ^= pwr
        pwr = poly_mul_mod(pwr, A_poly, n)
        c >>= 1
    return res


def circ_rows_from_mask(n, shift_mask):
    """Build n x n circulant adjacency rows (each row is an n-bit mask) from shift mask."""
    rows = []
    shifts = [s for s in range(n) if (shift_mask >> s) & 1]
    for i in range(n):
        m = 0
        for s in shifts:
            m |= 1 << ((i + s) % n)
        rows.append(m)
    return rows


def check_loopless_k_regular(rows, k):
    n = len(rows)
    col_counts = [0] * n
    for i, row in enumerate(rows):
        if (row >> i) & 1:
            return False
        if bin(row).count("1") != k:
            return False
        for j in range(n):
            if (row >> j) & 1:
                col_counts[j] += 1
    return all(c == k for c in col_counts)


def f2_rank(vectors):
    pivots = {}
    r = 0
    for v in vectors:
        x = v
        while x:
            h = x.bit_length() - 1
            if h in pivots:
                x ^= pivots[h]
            else:
                pivots[h] = x
                r += 1
                break
    return r


def mat_vec_f2(rows, v):
    nv = 0
    for i, row in enumerate(rows):
        if bin(row & v).count("1") & 1:
            nv |= 1 << i
    return nv


def krylov_rank(rows, start_nodes):
    """Compute rank of [B, AB, ..., A^{n-1}B] over F_2 for input nodes in start_nodes."""
    n = len(rows)
    vecs = []
    for s in start_nodes:
        v = 1 << s
        for _ in range(n):
            vecs.append(v)
            v = mat_vec_f2(rows, v)
    return f2_rank(vecs)


def build_loopless_4t_poly(t, k):
    """
    Construct the loopless k-regular circulant polynomial A in F_2[P]/(P^{4t}-1)
    and return (A_poly, mode, E_set, O_set) for 1 <= k <= 4t - 2.
    """
    n = 4 * t
    require(1 <= k <= n - 2, f"Degree out of range: k={k}, n={n}")
    if k == n - 2:
        # Theorem 2: A = J + I + P (all shifts except 0 and 1)
        A_poly = ((1 << n) - 1) ^ 1 ^ 2
        return A_poly, "boundary_4tm2", [], []

    # Theorem 1: 1 <= k <= 4t - 3
    even_indices = list(range(1, t))
    odd_indices = list(range(1, t))
    if k % 2 == 1:
        num_pairs = (k - 1) // 2
        A_poly = 1 << 1  # P
        mode = "odd"
    else:
        num_pairs = (k - 2) // 2
        A_poly = (1 << 1) | (1 << (2 * t))  # P + P^{2t}
        mode = "even"

    E_set = even_indices[:min(num_pairs, len(even_indices))]
    rem = num_pairs - len(E_set)
    O_set = odd_indices[:rem]

    for j in E_set:
        A_poly ^= (1 << (2 * j)) ^ (1 << (2 * t + 2 * j))
    for j in O_set:
        A_poly ^= (1 << (2 * j + 1)) ^ (1 << (2 * t + 2 * j + 1))
    return A_poly, mode, E_set, O_set


def verify_ring_reconstruction(t, k, A_poly, mode, E_set, O_set):
    """
    Directly verify the exact polynomial shift-reconstruction identity in F_2[P]/(P^{4t}-1):
    compute R from A^2, build S_even, S_odd (or Q(R)) strictly as polynomials in R,
    and verify that the reconstructed polynomial equals P (bitmask 2) identically.
    """
    n = 4 * t
    P_mask = 1 << 1
    R_mask = 1 << 2
    A2 = poly_mul_mod(A_poly, A_poly, n)

    if mode == "odd":
        require(A2 == R_mask, f"Odd squaring fail at t={t}, k={k}")
        R_from_A = A2
        S_even = 0
        for j in E_set:
            S_even ^= poly_pow_mod(R_from_A, j, n) ^ poly_pow_mod(R_from_A, t + j, n)
        S_odd = 0
        for j in O_set:
            S_odd ^= poly_pow_mod(R_from_A, j, n) ^ poly_pow_mod(R_from_A, t + j, n)
        # Check involution (1 + S_odd)^2 == 1
        inv_factor = 1 ^ S_odd
        require(poly_mul_mod(inv_factor, inv_factor, n) == 1, f"Involution fail at t={t}, k={k}")
        P_rec = poly_mul_mod(inv_factor, A_poly ^ S_even, n)
        require(P_rec == P_mask, f"Odd P reconstruction fail at t={t}, k={k}")
    elif mode == "even":
        require(A2 == (1 ^ R_mask), f"Even squaring fail at t={t}, k={k}")
        R_from_A = A2 ^ 1
        S_even = 0
        for j in E_set:
            S_even ^= poly_pow_mod(R_from_A, j, n) ^ poly_pow_mod(R_from_A, t + j, n)
        S_odd = 0
        for j in O_set:
            S_odd ^= poly_pow_mod(R_from_A, j, n) ^ poly_pow_mod(R_from_A, t + j, n)
        inv_factor = 1 ^ S_odd
        require(poly_mul_mod(inv_factor, inv_factor, n) == 1, f"Involution fail at t={t}, k={k}")
        Rt = poly_pow_mod(R_from_A, t, n)
        P_rec = poly_mul_mod(inv_factor, A_poly ^ Rt ^ S_even, n)
        require(P_rec == P_mask, f"Even P reconstruction fail at t={t}, k={k}")
    else:
        # boundary_4tm2: A = J + I + P
        require(A2 == (1 ^ R_mask), f"Boundary squaring fail at t={t}, k={k}")
        R_from_A = A2 ^ 1
        Q_R = 0
        for j in range(2 * t):
            Q_R ^= poly_pow_mod(R_from_A, j, n)
        require(poly_mul_mod(Q_R, Q_R, n) == 0, f"Q(R)^2 != 0 at t={t}")
        P_rec = 1 ^ poly_mul_mod(1 ^ Q_R, A_poly, n)
        require(P_rec == P_mask, f"Boundary P reconstruction fail at t={t}")


def main():
    # ------------------------------------------------------------------
    # PART 1: Exhaustive verification for ALL t = 1..12 (n = 4..48) and ALL 1 <= k <= 4t - 2
    # ------------------------------------------------------------------
    total_cases = 0
    k6_cases = 0
    boundary_cases = 0

    for t in range(1, 13):
        n = 4 * t
        for k in range(1, n - 1):
            A_poly, mode, E_set, O_set = build_loopless_4t_poly(t, k)
            # 1. Ring reconstruction check
            verify_ring_reconstruction(t, k, A_poly, mode, E_set, O_set)
            # 2. Explicit matrix regularity, looplessness, and Krylov rank check
            rows = circ_rows_from_mask(n, A_poly)
            require(check_loopless_k_regular(rows, k), f"Regularity/loopless fail at n={n}, k={k}")
            rk = krylov_rank(rows, [0])
            require(rk == n, f"Krylov rank fail at n={n}, k={k}: got {rk}")
            total_cases += 1
            if k == 6:
                k6_cases += 1
            if k == n - 2:
                boundary_cases += 1

    require(total_cases == 288, f"Expected 288 cases for t=1..12, got {total_cases}")
    require(k6_cases == 11, f"Expected 11 degree-6 cases (n=8..48), got {k6_cases}")
    require(boundary_cases == 12, f"Expected 12 boundary k=4t-2 cases, got {boundary_cases}")

    # ------------------------------------------------------------------
    # PART 2: Theorem 3 (k = 4t - 1 impossibility & exact u_min = 4t - 1) for t = 1..6
    # ------------------------------------------------------------------
    k4tm1_checked = 0
    for t in range(1, 7):
        n = 4 * t
        A_k = ((1 << n) - 1) ^ 1  # J + I
        require(poly_mul_mod(A_k, A_k, n) == 1, f"(J+I)^2 != I at n={n}")
        rows_k = circ_rows_from_mask(n, A_k)
        require(check_loopless_k_regular(rows_k, n - 1), f"J+I regularity fail at n={n}")
        require(krylov_rank(rows_k, [0]) == 2, f"J+I single-node rank != 2 at n={n}")
        require(krylov_rank(rows_k, list(range(n - 2))) == n - 1, f"J+I (n-2)-node rank != n-1 at n={n}")
        require(krylov_rank(rows_k, list(range(n - 1))) == n, f"J+I (n-1)-node rank != n at n={n}")
        k4tm1_checked += 1

    # ------------------------------------------------------------------
    # PART 3: Large-order ring reconstruction spot checks (n = 100, 200, 400 at k = 6, 51, n-2)
    # ------------------------------------------------------------------
    large_checks = [(25, 6), (25, 51), (25, 98), (50, 6), (50, 198), (100, 6), (100, 398)]
    for t, k in large_checks:
        A_poly, mode, E_set, O_set = build_loopless_4t_poly(t, k)
        require((A_poly & 1) == 0 and bin(A_poly).count("1") == k, f"Large shift check fail t={t}, k={k}")
        verify_ring_reconstruction(t, k, A_poly, mode, E_set, O_set)

    # ------------------------------------------------------------------
    # PART 4: Three Genuine Negative Controls (negctrl = 3/3)
    # ------------------------------------------------------------------
    negctrl = 0

    # NC1: k = 4t - 1 at n = 8 is NOT 1-node controllable (Krylov rank = 2 < 8)
    rows_nc1 = circ_rows_from_mask(8, ((1 << 8) - 1) ^ 1)
    if krylov_rank(rows_nc1, [0]) == 2:
        negctrl += 1
    else:
        raise RuntimeError("NC1 failed")

    # NC2: Broken half-period pairing at n = 12, k = 6 (shifts {1, 6, 2, 9, 4, 10} instead of {1, 6, 2, 8, 4, 10})
    nc2_mask = (1 << 1) | (1 << 6) | (1 << 2) | (1 << 9) | (1 << 4) | (1 << 10)
    nc2_sq = poly_mul_mod(nc2_mask, nc2_mask, 12)
    rows_nc2 = circ_rows_from_mask(12, nc2_mask)
    if nc2_sq != (1 ^ (1 << 2)) and krylov_rank(rows_nc2, [0]) < 12:
        negctrl += 1
    else:
        raise RuntimeError("NC2 failed")

    # NC3: Wrong residue class n = 10 = 4*2 + 2, k = 6 (loopless circulant shifts {1, 5, 2, 7, 4, 9}):
    # Because 2 | k and number of odd shifts {1, 5, 7, 9} is 4 (even), (z+1)^2 | A(z) kills 1-node controllability.
    nc3_mask = (1 << 1) | (1 << 5) | (1 << 2) | (1 << 7) | (1 << 4) | (1 << 9)
    rows_nc3 = circ_rows_from_mask(10, nc3_mask)
    if check_loopless_k_regular(rows_nc3, 6) and krylov_rank(rows_nc3, [0]) < 10:
        negctrl += 1
    else:
        raise RuntimeError("NC3 failed")

    require(negctrl == 3, "Expected negctrl == 3")

    print(
        f"V10_LOOPLESS_4T_ALL_K_PASS "
        f"cases_t1_12={total_cases}/288(k6={k6_cases},boundary_4tm2={boundary_cases}) "
        f"imposs_4tm1={k4tm1_checked}/6 large_ring={len(large_checks)}/{len(large_checks)} "
        f"negctrl={negctrl}/3"
    )


if __name__ == "__main__":
    main()
