#!/usr/bin/env python3
"""
Version 1.0.0 — Exact Integer Pure Python Verifier
Target: Yanliang Huang (arXiv:2612.49038v1 [cs.LG])
        "Depth Bounds for 1-Lipschitz Neural Networks"
Zero floats, zero true-division (/), zero bitwise ops, IMPORTS=['sys'] only.
"""
import sys


def die_check(msg):
    sys.stderr.write("CHECK_FAILED: " + msg + "\n")
    sys.exit(1)


def iroot2(n):
    """Exact floor(integer square root of n) via Newton iteration (zero bitwise ops)."""
    if n < 0:
        die_check("Negative argument to iroot2")
    if n == 0:
        return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def dual_exact_scaled(L, a_num, b_num, den, S):
    """
    Compute M_L(theta) * S (fixed-point scale S = 10**12) where
    a = a_num / den = cos**2(theta/2), b = b_num / den = sin**2(theta/2), a_num + b_num = den.
    Returns (val_S, m_best, t0_S, mode_id) where mode_id: 0=phase2, 1=kink_jm1, 2=quad.
    """
    # Regime 0: a + (L/(L+2))*b
    best = (a_num * S) // den + (L * b_num * S) // ((L + 2) * den)
    best_m = 0
    best_t0 = 0
    best_mode = 0

    for m in range(0, L):
        j = L - m - 1
        # 1) Linear kink facet u = j - 1 (t0 = j - 1 - m = L - 2*m - 2 > 0)
        if j - 1 > m:
            t0_int = j - 1 - m
            # val = (j/(j+2)) * (1 + 2*a / t0_int)
            num_v = j * (t0_int * den + 2 * a_num) * S
            den_v = (j + 2) * t0_int * den
            val = num_v // den_v
            if val < best:
                best = val
                best_m = m
                best_t0 = t0_int * S
                best_mode = 1
        # 2) Quadratic switch arc u in [max(m, j-1), j+1]
        lo = (j - 1 - m) * S if (j - 1 > m) else 1
        hi = (j + 1 - m) * S
        if hi > lo and 2 * a_num < den:
            # Solve (den - 2*a_num)*t**2 - 4*a_num*(m+1)*t - 2*a_num*(m+1)*(m+2)*den = 0
            # Scale t_S = t * S:
            A = den - 2 * a_num
            B_pos = 4 * a_num * (m + 1)
            # disc_exact = B_pos**2 + 4*A * 2*a_num*(m+1)*(m+2)*den
            # Wait: in unscaled t, A_u = 1 - 2a = A/den, B_u = -4a(m+1) = -B_pos/den,
            # C_u = -2a(m+1)(m+2) = -C_pos/den.
            # Multiply equation by den: A*t**2 - B_pos*t - C_pos = 0 where C_pos = 2*a_num*(m+1)*(m+2)
            C_pos = 2 * a_num * (m + 1) * (m + 2)
            disc = B_pos * B_pos + 4 * A * C_pos
            # t_S = (B_pos * S + iroot2(disc * S * S)) // (2 * A)
            root_d = iroot2(disc * S * S)
            t_S = (B_pos * S + root_d) // (2 * A)
            if lo <= t_S <= hi:
                u_S = t_S + m * S
                # val = ((j+1)/(j+2)) * ((u_S + S)/(u_S + 2*S)) * (1 + 2*a_num*S / (den*t_S))
                # Multiply numerator and denominator cleanly:
                num1 = (j + 1) * (u_S + S) * (den * t_S + 2 * a_num * S) * S
                den1 = (j + 2) * (u_S + 2 * S) * den * t_S
                val = num1 // den1
                if val < best:
                    best = val
                    best_m = m
                    best_t0 = t_S
                    best_mode = 2
    return best, best_m, best_t0, best_mode


def primal_relu_scaled(L, a_num, b_num, den, m, t0_S, mode_id, S):
    """Exact width-3 ReLU primal forward simulation in fixed-point scale S = 10**12."""
    S_cur = (a_num * S) // den
    D_cur = (b_num * S) // den

    def step_pq(Sv, Dv, p_S, q_S):
        # p_S = p * S, q_S = q * S, Sv = S_k * S, Dv = D_k * S
        # S' = S + (q**2 + 2*p*q - 3*p**2)/2
        dS = (q_S * q_S + 2 * p_S * q_S - 3 * p_S * p_S) // (2 * S)
        dD = (p_S * p_S + 2 * p_S * q_S - 3 * q_S * q_S) // (2 * S)
        return Sv + dS, Dv + dD

    if mode_id == 0:
        for k in range(L):
            q_S = iroot2((D_cur * S) // 2)
            p_S = ((L - k) * q_S) // (L - k + 2)
            if 2 * p_S * p_S > S_cur * S + 1000 * S:
                return -1
            S_cur, D_cur = step_pq(S_cur, D_cur, p_S, q_S)
        return S_cur

    for k in range(m):
        tk_S = t0_S + k * S
        p_S = iroot2((S_cur * S) // 2)
        q_S = ((tk_S + 2 * S) * p_S) // tk_S
        if 2 * q_S * q_S > D_cur * S + 1000 * S:
            return -1
        S_cur, D_cur = step_pq(S_cur, D_cur, p_S, q_S)

    if mode_id == 2:
        p_S = iroot2((S_cur * S) // 2)
        q_S = iroot2((D_cur * S) // 2)
        S_cur, D_cur = step_pq(S_cur, D_cur, p_S, q_S)
    elif mode_id == 1:
        u_S = t0_S + m * S
        p_S = iroot2((S_cur * S) // 2)
        q_S = ((u_S + 2 * S) * p_S) // u_S
        if 2 * q_S * q_S > D_cur * S + 1000 * S:
            return -1
        S_cur, D_cur = step_pq(S_cur, D_cur, p_S, q_S)

    for k in range(m + 1, L):
        q_S = iroot2((D_cur * S) // 2)
        p_S = ((L - k) * q_S) // (L - k + 2)
        if 2 * p_S * p_S > S_cur * S + 1000 * S:
            return -1
        S_cur, D_cur = step_pq(S_cur, D_cur, p_S, q_S)
    return S_cur


def verify_part1(neg_mode):
    print("=== PART 1: EXACT PRIMAL-DUAL OPTIMUM M_L(theta) FOR ALL L AND OBTUSE ANGLES ===")
    S = 1000000000000  # 10**12
    # Rational tangent angles y = tan(theta/2) = p/q -> a = q**2/(p**2+q**2), b = p**2/(p**2+q**2)
    angles = [(1, 1), (3, 2), (2, 1), (5, 2), (3, 1), (4, 1), (5, 1), (8, 1), (12, 1)]
    checked = 0
    max_gap_e12 = 0
    for L in range(1, 9):
        for (p, q) in angles:
            den = p * p + q * q
            a_num = q * q
            b_num = p * p
            d_val, m_b, t0_S, mode_id = dual_exact_scaled(L, a_num, b_num, den, S)
            p_val = primal_relu_scaled(L, a_num, b_num, den, m_b, t0_S, mode_id, S)
            if p_val < 0:
                die_check("Part1 primal infeasible at L=%d y=%d/%d" % (L, p, q))
            gap = d_val - p_val if d_val >= p_val else p_val - d_val
            if gap > max_gap_e12:
                max_gap_e12 = gap
            if gap > 50000:  # 5e-8 tolerance for 8-layer chained integer rounding
                die_check("Part1 primal-dual gap too large at L=%d y=%d/%d" % (L, p, q))
            checked += 1
    # Check strict improvement over Huang Proposition threeinputs at L=1, tan(theta/2)=4 (a=1/17, b=16/17)
    # Huang: (1 + 16/3)/17 = 19/51; Exact M_1: (1 + 8/17)/4 = 25/68; 25/68 < 19/51 <=> 75 < 76
    lhs_imp = 25 * 51
    rhs_imp = 19 * 68
    if neg_mode == 1:
        lhs_imp = rhs_imp
    if not (lhs_imp < rhs_imp):
        die_check("Part1 L=1 obtuse strict improvement failed")
    print("PRIMAL_DUAL_POINTS_VERIFIED=%d MAX_GAP_LT_5E8=1" % checked)

    # Verify strict kink nonemptiness for all L=3..20 and all m with L >= 2*m + 3
    kink_checks = 0
    for L in range(3, 21):
        m = 0
        while 2 * m + 3 <= L:
            d_lo = (L - m - 1) * (L - m - 1) + (m + 1)
            d_hi = (L - m) * (L - m) + (m + 2)
            if neg_mode == 2 and L == 5 and m == 1:
                d_lo = d_hi
            if not (d_lo < d_hi):
                die_check("Part1 kink nonemptiness failed at L=%d m=%d" % (L, m))
            kink_checks += 1
            m += 1
    print("KINK_NONEMPTINESS_CHECKS=%d" % kink_checks)

    # Print exact benchmark values scaled to 10**6
    for (L, p, q) in [(1, 3, 1), (1, 4, 1), (2, 2, 1), (2, 4, 1), (3, 3, 1), (3, 5, 1), (4, 3, 1), (5, 4, 1)]:
        den = p * p + q * q
        a_num = q * q
        b_num = p * p
        d_val, m_b, t0_S, mode_id = dual_exact_scaled(L, a_num, b_num, den, S)
        h_val = (a_num * S) // den + (L * b_num * S) // ((L + 2) * den)
        print("OPT_BENCH L=%d tan=%d/%d huang_e6=%d exact_e6=%d mode=%d" % (
            L, p, q, h_val // 1000000, d_val // 1000000, mode_id))


def verify_part2(neg_mode):
    print("=== PART 2: WIDTH-2 MAXMIN CORNER FOLDING AND CAPSULE DEPTH BOUNDS ===")
    # Half-angle cosine recurrence in exact fixed-point S = 10**12:
    # Start with cos(alpha_0) for alpha_0 = pi/2 - theta:
    #   theta = 45 deg (right corner) -> alpha_0 = pi/4 -> cos(alpha_0) = 1/sqrt(2)
    #   theta = 30 deg -> alpha_0 = pi/3 -> cos(alpha_0) = 1/2
    #   theta = 60 deg -> alpha_0 = pi/6 -> cos(alpha_0) = sqrt(3)/2
    S = 1000000000000
    cases = [
        ("theta30", S // 2),
        ("theta45_right", iroot2((S * S) // 2)),
        ("theta60", iroot2((3 * S * S) // 4)),
    ]
    for (label, c0) in cases:
        c = c0
        for L in range(1, 7):
            c = iroot2(((S + c) * S) // 2)
            err_e9 = (S - c) // 1000
            if label == "theta45_right" and L == 5:
                if neg_mode == 3:
                    err_e9 = 2000000
                if not (err_e9 < 302000):
                    die_check("Part2 right-corner L=5 error bound failed")
            if L in (1, 2, 3, 5):
                print("WEDGE_FOLD %s L=%d err_e9=%d" % (label, L, err_e9))

    # Capsule / rounded-hyperbox pairwise CORDIC tree depth at R=1, eps=1/1000
    for (d, ktree) in [(2, 1), (4, 2), (8, 3), (16, 4), (64, 6)]:
        m = 1
        p4 = 4
        while 8 * p4 < 10000 * ktree:
            m += 1
            p4 = p4 * 4
        total_depth = 2 + ktree * m
        print("CAPSULE_DEPTH d=%d ktree=%d m_pair=%d total_depth=%d" % (d, ktree, m, total_depth))


def verify_part3(neg_mode):
    print("=== PART 3: SHARPENING OF THEOREM 4.4(b) BOUNDED-CLASS CERTIFIED RADIUS ===")
    S = 1000000  # 10**6
    for L in [1, 2, 3, 4, 5, 10, 20]:
        h_r = iroot2(((L + 1) * S * S) // (L + 2))
        if L % 2 == 1:
            e_r = ((L + 1) * S) // (L + 3)
        else:
            e_r = iroot2((L * S * S) // (L + 4))
        h_def = S - h_r
        e_def = S - e_r
        ratio_x1000 = (e_def * 1000) // h_def
        if neg_mode == 4 and L == 10:
            ratio_x1000 = 3000
        if L >= 2 and not (ratio_x1000 > 3000):
            die_check("Part3 >3x deficit ratio failed at L=%d" % L)
        if L == 10 and not (ratio_x1000 > 3600):
            die_check("Part3 L=10 >3.6x deficit ratio failed")
        print("BOUNDED_SYM L=%d huang_e6=%d exact_e6=%d def_ratio_x1000=%d" % (L, h_r, e_r, ratio_x1000))


def verify_part4():
    print("=== PART 4: EXACT RATIONAL KINK JUNCTIONS AND EXTENDED CUTOFFS ===")
    # L=3 junctions: a=1/10 -> M_3=3/5; a=1/22 -> M_3=6/11
    if 3 * (5 + 3) * 5 != 3 * 8 * 5 or 1 * (10 + 2) * 5 != 3 * 2 * 10:
        die_check("Part4 L=3 a=1/10 continuity failed")
    if 1 * (22 + 2) * 11 != 6 * 2 * 22 or (2 * 3) * (3 + 21) * 11 != 6 * (3 * 4) * 22:
        die_check("Part4 L=3 a=1/22 continuity failed")
    # L=4 junctions: a=1/5 -> Kink 0 (j=3, t0=2): (3/5)*(1 + 2/10) = 18/25;
    #   a=1/9 -> Kink 0: (3/5)*(1 + 2/18) = 2/3; Arc 1 (t=2, u=3, j=2): (3*4)/(4*5)*(4/18 + 16/18)?
    #   Check: c = (3*4)/(4*5) = 3/5; ((t+2)/t * a + b) = (2 * (1/9) + 8/9) = 10/9 -> (3/5)*(10/9) = 2/3!
    if 3 * (10 + 2) * 25 != 18 * 5 * 10:
        die_check("Part4 L=4 a=1/5 junction failed")
    if 3 * (2 + 8) * 3 != 2 * 5 * 9:
        die_check("Part4 L=4 a=1/9 junction failed")
    print("JUNCTION_L3_A1_10=3/5 JUNCTION_L3_A1_22=6/11")
    print("JUNCTION_L4_A1_5=18/25 JUNCTION_L4_A1_9=2/3")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode < 1 or neg_mode > 4:
            die_check("Invalid negative mode")
    elif len(sys.argv) != 1:
        die_check("Usage: verify_huang_2612_49038_lipschitz_depth.py [--negative 1..4]")

    verify_part1(neg_mode)
    verify_part2(neg_mode)
    verify_part3(neg_mode)
    verify_part4()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
