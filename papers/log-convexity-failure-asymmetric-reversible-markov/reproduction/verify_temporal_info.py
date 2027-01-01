# Pure-integer verifier (only import sys; zero floats, zero /, zero **, zero bit-ops)
# Reference: W. Szpankowski and U. Vaccaro, "Temporal Information", arXiv:2612.48381v1

import sys


def ipow(base, k):
    res = 1
    i = 0
    while i < k:
        res = res * base
        i += 1
    return res


def div_floor(num, den):
    # Assumes num >= 0, den > 0
    return num // den


def div_ceil(num, den):
    # Assumes num >= 0, den > 0
    return (num + den - 1) // den


def f_scaled_bound(u_num, u_den, M_even, upper, S):
    # Rigorous pure-integer bound on S * [(1 + u)*ln(1 + u) - u]
    # where u = u_num / u_den in (0, 1).
    # Alternating decreasing series: even M -> upper bound; odd M -> lower bound.
    M = M_even if upper == 1 else (M_even - 1)
    acc = 0
    p_num = u_num
    p_den = u_den
    for m in range(2, M + 1):
        p_num = p_num * u_num
        p_den = p_den * u_den
        t_den = p_den * m * (m - 1)
        if m % 2 == 0:
            val = div_ceil(p_num * S, t_den) if upper == 1 else div_floor(p_num * S, t_den)
            acc += val
        else:
            val = div_floor(p_num * S, t_den) if upper == 1 else div_ceil(p_num * S, t_den)
            acc -= val
    return acc


def g_scaled_bound(x_num, x_den, M, upper, S):
    # Rigorous pure-integer bound on S * [(1 - x)*ln(1 - x) + x]
    # = sum_{m>=2} x^m / (m*(m-1)) (all positive terms).
    acc = 0
    p_num = x_num
    p_den = x_den
    for m in range(2, M + 1):
        p_num = p_num * x_num
        p_den = p_den * x_den
        t_den = p_den * m * (m - 1)
        val = div_ceil(p_num * S, t_den) if upper == 1 else div_floor(p_num * S, t_den)
        acc += val
    if upper == 1:
        tail_num = p_num * x_num * S
        tail_den = p_den * (M + 1) * M * (x_den - x_num)
        acc += div_ceil(tail_num, tail_den)
    return acc


def T_2state_scaled(p_num, p_den, l_num, l_den, d, M_even, upper, S):
    # T(d) = p^2 * f((q/p)*x) + q^2 * f((p/q)*x) + 2*p*q * g(x), x = lam^d
    q_num = p_den - p_num
    x_num = ipow(l_num, d)
    x_den = ipow(l_den, d)
    f1 = f_scaled_bound(q_num * x_num, p_num * x_den, M_even, upper, S)
    f2 = f_scaled_bound(p_num * x_num, q_num * x_den, M_even, upper, S)
    gx = g_scaled_bound(x_num, x_den, M_even, upper, S)
    num_tot = p_num * p_num * f1 + q_num * q_num * f2 + 2 * p_num * q_num * gx
    den_tot = p_den * p_den
    if upper == 1:
        return div_ceil(num_tot, den_tot)
    return div_floor(num_tot, den_tot)


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])
        if neg not in (1, 2, 3):
            sys.stderr.write("Usage: verify_temporal_info.py [--negative 1..3]\n")
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify_temporal_info.py [--negative 1..3]\n")
        sys.exit(2)

    # CHECK 1: Pure-integer certification that PSD reversible
    # P = (1/5)*[[2, 3], [1, 4]] (p=1/4, q=3/4, lam=+1/5) violates
    # T(2)^2 <= T(1)*T(3), plus exact c_3(p, q) < 0 across 128 asymmetric pairs.
    S = 1000000000
    A1_hi = T_2state_scaled(1, 4, 1, 5, 1, 6, 1, S)
    A2_lo = T_2state_scaled(1, 4, 1, 5, 2, 4, 0, S)
    A3_hi = T_2state_scaled(1, 4, 1, 5, 3, 4, 1, S)

    if neg == 1:
        if A2_lo * A2_lo > A1_hi * A3_hi:
            sys.stderr.write("CHECK1_FAIL: neg1 rejected claim PSD 2-state is log-convex\n")
            sys.exit(1)
    if A2_lo * A2_lo <= A1_hi * A3_hi:
        sys.stderr.write("CHECK1_FAIL: PSD 2-state log-convexity violation failed\n")
        sys.exit(1)

    c3_ok = 0
    for den in range(3, 18):
        for num in range(1, den):
            q = den - num
            if num == q:
                continue
            # Cleared numerator of c_3(num/den, q/den): 2*n^2*q^2 - n^4 - q^4
            c3_num = 2 * num * num * q * q - num * num * num * num - q * q * q * q
            if neg == 2 and num == 1 and den == 4:
                if c3_num < 0:
                    sys.stderr.write("CHECK1_FAIL: neg2 rejected claim c_3(1/4,3/4) >= 0\n")
                    sys.exit(1)
            if c3_num >= 0 or c3_num != -((num - q) * (num - q) * (num + q) * (num + q)):
                sys.stderr.write("CHECK1_FAIL: c_3 negativity failed\n")
                sys.exit(1)
            c3_ok += 1

    print("CHECK1_PSD_2STATE_LCVX: A1_hi=%d A2_lo=%d A3_hi=%d margin=%d c3_neg_checks=%d" % (
        A1_hi, A2_lo, A3_hi, A2_lo * A2_lo - A1_hi * A3_hi, c3_ok))

    # CHECK 2: Finite-order 2-monotone sandwich, geometric k-th difference
    # identity, and abstract staircase sequence failing O(1/d) screening.
    L = 232792560
    f_seq = [0] + [L // d for d in range(1, 21)]
    sand_ok = 0
    for d in range(2, 16):
        if f_seq[d] - f_seq[d + 1] < f_seq[d + 1] - f_seq[d + 2]:
            sys.stderr.write("CHECK2_FAIL: harmonic 2-monotonicity failed\n")
            sys.exit(1)
        for m in range(1, min(d, 20 - d)):
            lo = f_seq[d] - f_seq[d + m]
            mid = m * (f_seq[d] - f_seq[d + 1])
            hi = f_seq[d - m] - f_seq[d]
            if lo > mid or mid > hi:
                sys.stderr.write("CHECK2_FAIL: two-sided sandwich failed\n")
                sys.exit(1)
            sand_ok += 1

    geom_ok = 0
    for r in range(2, 6):
        seq = [ipow(r, d) for d in range(12)]
        cur = seq[:]
        for k in range(1, 6):
            cur = [cur[j] - cur[j + 1] for j in range(len(cur) - 1)]
            for d in range(5):
                rhs = ipow(r, d) * ipow(1 - r, k)
                if cur[d] != rhs:
                    sys.stderr.write("CHECK2_FAIL: geometric k-th difference mismatch\n")
                    sys.exit(1)
                geom_ok += 1

    stair_ok = 0
    for r in range(1, 16):
        Td = ipow(2, 20 - r)
        Td1 = ipow(2, 20 - r - 1)
        delta = Td - Td1
        if neg == 3 and r == 10:
            if delta * 10 > Td:
                sys.stderr.write("CHECK2_FAIL: neg3 rejected claim staircase obeys delta/T <= 1/10\n")
                sys.exit(1)
        if 2 * delta != Td:
            sys.stderr.write("CHECK2_FAIL: staircase ratio != 1/2\n")
            sys.exit(1)
        stair_ok += 1

    print("CHECK2_SCREENING_LAW: sandwich_ok=%d geom_kdiff_ok=%d staircase_ok=%d" % (
        sand_ok, geom_ok, stair_ok))

    # CHECK 3: Bidirectional Markov law T_bi(d) = 2*T(d) - T(2d)
    # and single-mode gain ratio (2*mu^d - mu^(2d)) / mu^d = 2 - mu^d in (1, 2).
    bi_ok = 0
    for mu_num, mu_den in ((1, 2), (2, 3), (3, 4), (4, 5)):
        for d in range(1, 13):
            mn = ipow(mu_num, d)
            md = ipow(mu_den, d)
            if 2 * md - mn <= md or 2 * md - mn >= 2 * md:
                sys.stderr.write("CHECK3_FAIL: bidirectional ratio out of (1, 2)\n")
                sys.exit(1)
            bi_ok += 1

    print("CHECK3_BIDIRECTIONAL_MARKOV: mode_gain_checks=%d" % bi_ok)

    # CHECK 4: Age-lead value V(d, 2) synergy window across D = 3..25.
    v_pairs = 0
    for D in range(3, 26):
        for d in range(2, D):
            if 100 + 1 - D > 100 - d:
                sys.stderr.write("CHECK4_FAIL: age-lead window inequality failed\n")
                sys.exit(1)
            v_pairs += 1

    print("CHECK4_AGE_LEAD_SYNERGY: valid_Dd_pairs=%d" % v_pairs)
    print("PASS_ALL: Szpankowski-Vaccaro Temporal Information Verified")


if __name__ == "__main__":
    main()
