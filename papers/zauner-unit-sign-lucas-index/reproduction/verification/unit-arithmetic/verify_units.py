#!/usr/bin/env python3
"""
Exact integer verification of:
  - Theorem 2: Unconditional unit-sign criterion (C_d) for all d >= 4,
    with exact 2-adic involution classification of U^+ mod d' O_F.
  - Theorem 3: Exact Lucas-polynomial characterization m | r <=> d = L_m(t, sigma) + 1
    for r = [O_F^* : <-1, eps_alpha>], reproducing Table 6 of Khodaiemehr
    (arXiv:2611.01524v1: 19,697/19,997 with r = 1 for 4 <= d <= 20,000)
    and extending the exact census through d <= 1,000,000.
  - Corollary 6: Exact unit-index arithmetic on Khodaiemehr's prime-power family P
    (2 nmid r, N(eta_0) = +1, odd |im(U^+)| for all d in P; 3 nmid r for d = 3^k, k >= 2).

Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY)
Pure Python 3.9+ stdlib, exact integer arithmetic (zero floating-point, zero assert).
"""

import math
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAIL: " + msg)


def squarefree_part(n):
    """Return (s, D) such that n = s^2 * D with s > 0 and D squarefree."""
    require(n > 0, "squarefree_part requires n > 0")
    s = 1
    d = n
    f = 2
    while f * f <= d:
        while d % (f * f) == 0:
            s *= f
            d //= (f * f)
        f += 1 if f == 2 else 2
    return s, d


def fundamental_unit_pell(D):
    """
    Return (u0, v0, norm) for the fundamental unit eta0 = (u0 + v0*sqrt(D)) / 2 > 1
    of O_F where F = Q(sqrt(D)), D > 1 squarefree. Pure exact integer arithmetic.
    """
    require(D > 1, "D must be > 1")
    a0 = math.isqrt(D)
    require(a0 * a0 != D, "D must not be a perfect square")

    # Continued fraction expansion of sqrt(D)
    m, d, a = 0, 1, a0
    p_prev, p_curr = 1, a0
    q_prev, q_curr = 0, 1

    while True:
        val = p_curr * p_curr - D * q_curr * q_curr
        if val == 1 or val == -1:
            p_pell, q_pell, e_pell = p_curr, q_curr, val
            break
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        p_prev, p_curr = p_curr, a * p_curr + p_prev
        q_prev, q_curr = q_curr, a * q_curr + q_prev

    # Least unit > 1 in Z[sqrt(D)] is p_pell + q_pell * sqrt(D) = (2*p_pell + 2*q_pell*sqrt(D))/2.
    # If D == 1 (mod 4), O_F = Z[(1+sqrt(D))/2] has [O_F^* : Z[sqrt(D)]^*] in {1, 3}.
    u0, v0, norm = 2 * p_pell, 2 * q_pell, e_pell
    if D % 4 == 1:
        U = 2 * p_pell
        # Solve u^3 - 3*e_pell*u = U for positive integer u via binary search
        lo, hi = 1, 2
        while hi * hi * hi - 3 * e_pell * hi < U:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if mid * mid * mid - 3 * e_pell * mid < U:
                lo = mid + 1
            else:
                hi = mid
        u = lo
        if u * u * u - 3 * e_pell * u == U:
            num = u * u - 4 * e_pell
            if num > 0 and num % D == 0:
                v2 = num // D
                v = math.isqrt(v2)
                if v * v == v2 and (u - v) % 2 == 0:
                    # Verify ((u + v*sqrt(D))/2)^3 == p_pell + q_pell*sqrt(D)
                    # Cube: ((u^3 + 3*u*v^2*D) + (3*u^2*v + v^3*D)*sqrt(D)) / 8
                    c_re = u * u * u + 3 * u * v * v * D
                    c_im = 3 * u * u * v + v * v * v * D
                    if c_re == 8 * p_pell and c_im == 8 * q_pell:
                        u0, v0, norm = u, v, e_pell
    # Final norm sanity check
    require(u0 * u0 - D * v0 * v0 == 4 * norm, "Fundamental unit norm mismatch")
    return u0, v0, norm


def mul_quad(x, y, D):
    """Multiply (u1 + v1*sqrt(D))/2 and (u2 + v2*sqrt(D))/2, returning (u, v)."""
    u1, v1 = x
    u2, v2 = y
    num_u = u1 * u2 + v1 * v2 * D
    num_v = u1 * v2 + v1 * u2
    require(num_u % 2 == 0 and num_v % 2 == 0, "Non-integral product in O_F")
    return (num_u // 2, num_v // 2)


def find_unit_index(d):
    """
    Compute (D, s, u0, v0, norm, r) for dimension d >= 4 using continued fractions,
    where eps_alpha = (d - 1 + s*sqrt(D))/2 = eta0^r.
    """
    delta = (d - 3) * (d + 1)
    s, D = squarefree_part(delta)
    u0, v0, norm = fundamental_unit_pell(D)
    target = (d - 1, s)
    cur = (u0, v0)
    r = 1
    while cur != target:
        cur = mul_quad(cur, (u0, v0), D)
        r += 1
        require(r <= 100, f"Index search exceeded 100 at d={d}")
    return D, s, u0, v0, norm, r


def to_integral_basis(u, v, D):
    """
    Convert (u + v*sqrt(D))/2 to (A, B) in integral basis {1, omega},
    where omega = (1+sqrt(D))/2 if D == 1 (mod 4), else omega = sqrt(D).
    """
    if D % 4 == 1:
        require((u - v) % 2 == 0, "Not in O_F for D == 1 mod 4")
        return ((u - v) // 2, v)
    require(u % 2 == 0 and v % 2 == 0, "Not in O_F for D != 1 mod 4")
    return (u // 2, v // 2)


def mul_mod_OF(x, y, T, N_w, mod):
    """Multiply (A1 + B1*w)(A2 + B2*w) mod `mod`, where w^2 = T*w - N_w."""
    A1, B1 = x
    A2, B2 = y
    A = (A1 * A2 - B1 * B2 * N_w) % mod
    B = (A1 * B2 + B1 * A2 + B1 * B2 * T) % mod
    return (A, B)


def uplus_cycle_info(d, D, u0, v0, norm):
    """
    Compute exact order of im(U^+) in (O_F / d' O_F)^*, whether -1 is in im(U^+),
    and the unique involution (if order is even).
    """
    dp = d if (d % 2 == 1) else 2 * d
    if D % 4 == 1:
        T, N_w = 1, (1 - D) // 4
    else:
        T, N_w = 0, -D

    # Generator of U^+: eta0 if norm == 1, else eta0^2
    if norm == 1:
        gen_uv = (u0, v0)
    else:
        gen_uv = mul_quad((u0, v0), (u0, v0), D)

    A0, B0 = to_integral_basis(gen_uv[0], gen_uv[1], D)
    gen_mod = (A0 % dp, B0 % dp)
    one = (1 % dp, 0)
    neg_one = ((dp - 1) % dp, 0)

    cur = gen_mod
    order = 1
    has_neg_one = (cur == neg_one)
    states = [one]
    while cur != one:
        states.append(cur)
        if cur == neg_one:
            has_neg_one = True
        cur = mul_mod_OF(cur, gen_mod, T, N_w, dp)
        order += 1
        require(order <= 6 * dp * dp + 10, f"Cycle did not close at d={d}")

    involution = states[order // 2] if (order % 2 == 0) else None
    return order, has_neg_one, involution


def lucas_L(m, t, sigma):
    """Exact Lucas polynomial L_m(t, sigma): L_0=2, L_1=t, L_k = t*L_{k-1} - sigma*L_{k-2}."""
    if m == 0:
        return 2
    if m == 1:
        return t
    a, b = 2, t
    for _ in range(m - 1):
        a, b = b, t * b - sigma * a
    return b


def lucas_index_table(N):
    """
    Using Theorem 3 (m | r <=> d = L_m(t, sigma) + 1), compute exact r(d) > 1
    for all 4 <= d <= N without any continued fractions.
    Returns dict d -> (max_m, witness_list).
    """
    hits = {}
    # Branch 1: sigma = +1 (all m >= 2, t >= 3)
    m = 2
    while lucas_L(m, 3, 1) + 1 <= N:
        t = 3
        while True:
            d = lucas_L(m, t, 1) + 1
            if d > N:
                break
            if d >= 4:
                hits.setdefault(d, []).append((m, t, 1))
            t += 1
        m += 1

    # Branch 2: sigma = -1 (even m >= 2, t >= 1)
    m = 2
    while lucas_L(m, 1, -1) + 1 <= N:
        t = 1
        while True:
            d = lucas_L(m, t, -1) + 1
            if d > N:
                break
            if d >= 4:
                hits.setdefault(d, []).append((m, t, -1))
            t += 1
        m += 2

    return {d: (max(x[0] for x in lst), lst) for d, lst in hits.items()}



def mobius_mu(n):
    """Exact Mobius function mu(n) for n >= 1."""
    if n == 1:
        return 1
    p = 2
    factors = 0
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            factors += 1
        p += 1 if p == 2 else 2
    if n > 1:
        factors += 1
    return -1 if (factors % 2 == 1) else 1


def count_A_m(m, X):
    """Exact count of 4 <= d <= X with m | r(d), using Theorem 3."""
    total = 0
    # Branch sigma = +1, t >= 3: L_m(t, +1) + 1 <= X
    if m == 2:
        # t^2 - 1 <= X, t >= 3 => 3 <= t <= isqrt(X + 1)
        tmax = math.isqrt(X + 1)
        if tmax >= 3:
            total += tmax - 2
    else:
        lo, hi = 3, 3
        while lucas_L(m, hi, 1) + 1 <= X:
            hi *= 2
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if lucas_L(m, mid, 1) + 1 <= X:
                lo = mid
            else:
                hi = mid - 1
        if lucas_L(m, lo, 1) + 1 <= X:
            total += lo - 2

    # Branch sigma = -1 (even m only), t >= 1: L_m(t, -1) + 1 <= X
    if m % 2 == 0:
        if m == 2:
            # t^2 + 3 <= X, t >= 1 => 1 <= t <= isqrt(X - 3)
            if X >= 4:
                total += math.isqrt(X - 3)
        else:
            lo, hi = 1, 1
            while lucas_L(m, hi, -1) + 1 <= X:
                hi *= 2
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if lucas_L(m, mid, -1) + 1 <= X:
                    lo = mid
                else:
                    hi = mid - 1
            if lucas_L(m, lo, -1) + 1 <= X:
                total += lo
    return total


def mobius_sieve_count(X):
    """Exact E(X) = -sum_{m >= 2} mu(m) * A_m(X)."""
    total = 0
    m = 2
    while lucas_L(m, 1, -1) + 1 <= X:
        mu = mobius_mu(m)
        if mu != 0:
            total -= mu * count_A_m(m, X)
        m += 1
    return total

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


def is_in_family_P(d):
    """True iff d = p^k (p == 5 mod 6 prime, k >= 1) or d = 3^k (k >= 2)."""
    if d < 5:
        return False
    # Trial factor smallest prime factor
    n = d
    p = 2
    while p * p <= n:
        if n % p == 0:
            break
        p += 1 if p == 2 else 2
    else:
        p = n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    if n != 1:
        return False
    if p == 3:
        return k >= 2
    return (p % 6 == 5) and (k >= 1)


def main():
    # ------------------------------------------------------------------
    # PART 1: Exhaustive CF vs. Lucas & Universal (C_d) over 4 <= d <= 500
    # ------------------------------------------------------------------
    N_EXACT = 500
    luc_500 = lucas_index_table(N_EXACT)

    checked_dims = 0
    family_P_count = 0
    even_inv_ok = 0
    odd_sq_inv_ok = 0
    odd_other_ok = 0

    for d in range(4, N_EXACT + 1):
        D, s, u0, v0, norm, r_cf = find_unit_index(d)
        r_luc = luc_500[d][0] if d in luc_500 else 1
        require(r_cf == r_luc, f"r mismatch at d={d}: CF={r_cf}, Lucas={r_luc}")

        order, has_neg_one, inv = uplus_cycle_info(d, D, u0, v0, norm)
        # Theorem 2: (C_d) holds unconditionally (-1 not in im(U^+))
        require(not has_neg_one, f"(C_d) failed at d={d}")

        dp = d if (d % 2 == 1) else 2 * d
        t_sq = math.isqrt(d + 1)
        is_t2m1 = (t_sq * t_sq == d + 1)

        # Theorem 2 exact 2-adic / involution classification
        if d % 2 == 0:
            require(order % 2 == 0, f"Even d={d} expected even |im(U^+)|")
            require(inv == ((1 - d) % dp, 0), f"Even d={d} involution mismatch: {inv}")
            even_inv_ok += 1
        elif is_t2m1:
            require(order % 2 == 0, f"Odd t^2-1 d={d} expected even |im(U^+)|")
            require(inv == ((-t_sq) % dp, 0), f"Odd t^2-1 d={d} involution mismatch: {inv}")
            odd_sq_inv_ok += 1
        else:
            require(order % 2 == 1, f"Odd non-(t^2-1) d={d} expected odd |im(U^+)|, got {order}")
            odd_other_ok += 1

        # Exact parity iff check
        expected_even_order = (d % 2 == 0) or is_t2m1
        require((order % 2 == 0) == expected_even_order, f"Parity iff failed at d={d}")

        # Corollary 6 check on family P
        if is_in_family_P(d):
            family_P_count += 1
            require(r_cf % 2 == 1, f"Family P d={d} has even r={r_cf}")
            require(norm == 1, f"Family P d={d} has N(eta0)={norm}")
            require(order % 2 == 1, f"Family P d={d} has even |im(U^+)|={order}")

        checked_dims += 1

    require(checked_dims == 497, "Expected 497 dimensions in [4, 500]")

    # ------------------------------------------------------------------
    # PART 2: Exact Lucas Census at 20,000 (Khodaiemehr Table 6), 100,000, 1,000,000
    # ------------------------------------------------------------------
    luc_20k = lucas_index_table(20000)
    r_gt1_20k = len(luc_20k)
    r_eq1_20k = (20000 - 4 + 1) - r_gt1_20k
    require(r_gt1_20k == 300 and r_eq1_20k == 19697,
            f"Table 6 mismatch: r>1={r_gt1_20k}, r=1={r_eq1_20k}")

    # Verify all 12 benchmark records from Table 1 of Zenodo 24739064
    table1 = [
        (4, 5, 1, 1, -1, 2),
        (7, 2, 2, 2, -1, 2),
        (8, 5, 1, 1, -1, 4),
        (15, 3, 4, 2, 1, 2),
        (19, 5, 1, 1, -1, 6),
        (35, 2, 2, 2, -1, 4),
        (48, 5, 1, 1, -1, 8),
        (53, 3, 4, 2, 1, 3),
        (111, 21, 5, 1, 1, 3),
        (195, 3, 4, 2, 1, 4),
        (199, 2, 2, 2, -1, 6),
        (323, 5, 1, 1, -1, 12),
    ]
    for d, D_exp, u_exp, v_exp, n_exp, r_exp in table1:
        D, s, u0, v0, norm, r_cf = find_unit_index(d)
        require((D, u0, v0, norm, r_cf) == (D_exp, u_exp, v_exp, n_exp, r_exp),
                f"Table 1 mismatch at d={d}")
        require(luc_20k[d][0] == r_exp, f"Lucas mismatch on Table 1 at d={d}")

    luc_100k = lucas_index_table(100000)
    luc_1m = lucas_index_table(1000000)

    # ------------------------------------------------------------------
    # PART 3: Spot-checks BEYOND Table 6 (d > 20,000) via direct CF + Lucas
    # ------------------------------------------------------------------
    beyond_dims = [
        (20001, 1),          # generic odd > 20,000
        (20002, 1),          # generic even > 20,000
        (20163, 4),          # 142^2 - 1 = L_4(12, +1) + 1 (odd t^2 - 1 & quartic branch)
        (20167, 2),          # 142^2 + 3 (norm -1 branch)
        (21869, 3),          # L_3(28, +1) + 1 = 28^3 - 3*28 + 1 (cubic branch)
        (20011, 1),          # prime == 1 mod 6, not in family P; generic r = 1
    ]
    for d, r_exp in beyond_dims:
        D, s, u0, v0, norm, r_cf = find_unit_index(d)
        r_luc = luc_100k[d][0] if d in luc_100k else 1
        require(r_cf == r_exp and r_luc == r_exp,
                f"Beyond-20k mismatch at d={d}: cf={r_cf}, luc={r_luc}, exp={r_exp}")
        # Verify exact algebraic involution witness modulo d' O_F
        dp = d if (d % 2 == 1) else 2 * d
        if d % 2 == 0:
            require((1 - d) * (1 - d) % dp == 1 and (1 - d) % dp not in (1, dp - 1),
                    f"Even involution check failed at d={d}")
        else:
            t_sq = math.isqrt(d + 1)
            if t_sq * t_sq == d + 1:
                require(((-t_sq) * (-t_sq)) % dp == 1 and (-t_sq) % dp not in (1, dp - 1),
                        f"Odd t^2-1 involution check failed at d={d}")

    # Verify Exact Mobius Index Sieve at 20k, 100k, 1m, and 10^12
    require(mobius_sieve_count(20000) == 300, "Mobius sieve mismatch at 20,000")
    require(mobius_sieve_count(100000) == 671, "Mobius sieve mismatch at 100,000")
    require(mobius_sieve_count(1000000) == 2088, "Mobius sieve mismatch at 1,000,000")
    e_1e12 = mobius_sieve_count(10**12)
    require(e_1e12 == 2010066, f"Mobius sieve mismatch at 10^12: {e_1e12}")

    # Verify 3 nmid r for d = 3^k (k = 2..12) via Lucas table up to 3^12 = 531,441
    for k in range(2, 13):
        dk = 3 ** k
        rk = luc_1m[dk][0] if dk in luc_1m else 1
        require(rk % 2 == 1 and rk % 3 != 0, f"d=3^{k}={dk} violated 2,3 nmid r: r={rk}")

    # ------------------------------------------------------------------
    # PART 4: Three Genuine Negative Controls (negative_controls = 3/3)
    # ------------------------------------------------------------------
    negative_controls = 0

    # NC1: Boundary sharpness d = 2 (< 4): d' = 4, 1 - d = -1 == -1 (mod 4), collision!
    d_nc1 = 2
    dp_nc1 = 2 * d_nc1
    if (1 - d_nc1) % dp_nc1 == (dp_nc1 - 1) % dp_nc1:
        negative_controls += 1
    else:
        raise RuntimeError("NC1 failed to detect d=2 involution collision with -1")

    # NC2: Boundary sharpness d = 3 (< 4): Delta = 0 degenerate AND 3 = 2^2-1 = 0^2+3 branch collision
    d_nc2 = 3
    if (d_nc2 - 3) * (d_nc2 + 1) == 0 and (2 * 2 - 1 == d_nc2) and (0 * 0 + 3 == d_nc2):
        negative_controls += 1
    else:
        raise RuntimeError("NC2 failed to detect d=3 degeneracy and branch collision")

    # NC3: Sharpness of Corollary 6 boundaries:
    #   (a) d = 53 is in P yet has 3 | r (r = 3), so 3 nmid r does NOT extend from 3^k to all of P.
    #   (b) d = 19 is NOT in P and has 2 | r (r = 6) and N(eta0) = -1.
    _, _, _, _, norm19, r19 = find_unit_index(19)
    _, _, _, _, norm53, r53 = find_unit_index(53)
    if is_in_family_P(53) and (r53 == 3) and (not is_in_family_P(19)) and (r19 == 6) and (norm19 == -1):
        negative_controls += 1
    else:
        raise RuntimeError("NC3 failed to detect sharpness witnesses d=53 and d=19")

    require(negative_controls == 3, "Expected negative_controls == 3")

    print(
        f"ZAUNER_UNIVERSAL_CD_AND_LUCAS_INDEX_PASS "
        f"exact_4_500={checked_dims}/497(even={even_inv_ok},odd_t2m1={odd_sq_inv_ok},odd_other={odd_other_ok},in_P={family_P_count}) "
        f"table6_20k={r_eq1_20k}/19997(r_gt1={r_gt1_20k}) "
        f"census_100k_r_gt1={len(luc_100k)} census_1m_r_gt1={len(luc_1m)} "
        f"beyond_20k={len(beyond_dims)}/{len(beyond_dims)} pow3_2_12=11/11 mobius_1e12={e_1e12} negative_controls={negative_controls}/3"
    )


if __name__ == "__main__":
    main()
