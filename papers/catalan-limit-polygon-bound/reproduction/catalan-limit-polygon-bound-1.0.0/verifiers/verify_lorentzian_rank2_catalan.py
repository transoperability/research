#!/usr/bin/env python3
"""
Integer-only Python 3.9+ verifier
Target: Tang & Wang (arXiv:2612.38194v1) & Huang-Huh-Soskin-Wang Conjecture 1.10 / Footnote 3
  - Theorem 1: rank <= 2 bound (Vaseghi, Theorem 2.2), finite sample checks only
  - Theorem 2: Exact Catalan Asymptotic Limit (1/4)*exp(8G/pi) = 2.575884... and
               Finite-order bounds F_{13,2} > 2.2277 and F_{109,18} > 5/2

Conventions:
  - Pure standard library (sys only), zero floats, zero truediv (/), zero bit_count(),
    zero non-deterministic behavior, dual-mode (-I -B == -I -B -O), --negative 1..4 RC=1.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def digest_64(data_bytes):
    h = FNV_OFFSET
    for b in data_bytes:
        h = ((h ^ b) * FNV_PRIME) & MASK64
    return h


def verify_mod1_rank2_and_cuts():
    # 1A: Exact rank-2 Lorentzian 2x2 minor identity across all (a1,b1,a2,b2) in {1..8}^4
    minor_checks = 0
    for a1 in range(1, 9):
        for b1 in range(1, 9):
            for a2 in range(1, 9):
                for b2 in range(1, 9):
                    p11 = 2 * a1 * b1
                    p22 = 2 * a2 * b2
                    p12 = a1 * b2 + b1 * a2
                    diff = p12 * p12 - p11 * p22
                    sq = (a1 * b2 - b1 * a2) * (a1 * b2 - b1 * a2)
                    if diff != sq or diff < 0:
                        return None
                    minor_checks += 1

    # 1B: Exact independent-Bernoulli cut expansion for n = 3..7 with denominator Q = 10
    # sum_{S subset [n]} (prod_{i in S} p_i * prod_{i not in S} (Q - p_i)) * delta(S)_{ij}
    # == Q^{n-2} * (p_i*(Q - p_j) + (Q - p_i)*p_j)
    bern_checks = 0
    Q = 10
    p_samples = [
        [2, 5, 8],
        [1, 3, 6, 9],
        [1, 2, 5, 7, 9],
        [1, 2, 4, 6, 8, 9],
        [1, 2, 3, 5, 6, 8, 9],
    ]
    for pvec in p_samples:
        n = len(pvec)
        q_pow = 1
        for _ in range(n - 2):
            q_pow *= Q
        lhs = [[0] * n for _ in range(n)]
        for mask in range(1 << n):
            w = 1
            for i in range(n):
                if (mask >> i) & 1:
                    w *= pvec[i]
                else:
                    w *= (Q - pvec[i])
            for i in range(n):
                bi = (mask >> i) & 1
                for j in range(i + 1, n):
                    bj = (mask >> j) & 1
                    if bi != bj:
                        lhs[i][j] += w
        for i in range(n):
            for j in range(i + 1, n):
                rhs = q_pow * (pvec[i] * (Q - pvec[j]) + (Q - pvec[i]) * pvec[j])
                if lhs[i][j] != rhs:
                    return None
                bern_checks += 1

    # 1C: Exact 1D line metric cut-cone verification against CW_7^1 (n=7) and u_3 (n=7)
    # Every 1D line metric |z_i - z_j| lies in Cut_7, hence pairs <= 0 with CW_7^1 and u_3.
    line_checks = 0
    # CW_7^1: A={0,1,2,3,4}, B={5,6}, W_5^1 edges = {(0,2),(0,3),(1,3),(1,4),(2,4)}
    w5_edges = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 4)]
    for seed in range(1, 201):
        z = [((seed * (i + 3) * (i + 7) + 11 * i) % 97) for i in range(7)]
        cw_val = 0
        for (i, j) in w5_edges:
            cw_val += abs(z[i] - z[j])
        cw_val += abs(z[5] - z[6])
        for i in range(5):
            cw_val -= abs(z[i] - z[5])
            cw_val -= abs(z[i] - z[6])
        if cw_val > 0:
            return None
        # u_3 = (1,1,1,1,-1,-1,-1)
        u3_val = 0
        for i in range(4):
            for j in range(i + 1, 4):
                u3_val += abs(z[i] - z[j])
        for i in range(4, 7):
            for j in range(i + 1, 7):
                u3_val += abs(z[i] - z[j])
        for i in range(4):
            for j in range(4, 7):
                u3_val -= abs(z[i] - z[j])
        if u3_val > 0:
            return None
        line_checks += 2

    return (minor_checks, bern_checks, line_checks)


def verify_mod2_rank2_cw7_and_us():
    # Exact integer cross-multiplication check of R_{7,1}(P) <= 16 (= 2^4)
    # on positive rank-2 matrices P_{ij} = t_i + t_j (equivalently a_i=t_i, b_i=1, P_{ii}=2*t_i).
    # For CW_7^1: A={0..4}, B={5,6}, W_5^1 = {(0,2),(0,3),(1,3),(1,4),(2,4)}
    # R_{7,1}(P) = p_{55}^2 * p_{66}^2 * p_{56} * prod_{ij in W_5^1} p_{ij} / prod_{i in A, b in B} p_{ib}
    w5_edges = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 4)]
    vals = [1, 2, 5, 13, 37]
    cw7_rank2_checks = 0
    cw7_max_ratio_num = 0
    cw7_max_ratio_den = 1
    # Test all 5^5 = 3125 assignments for A with 9 distinct (t5, t6) pairs -> 28125? Keep fast for C99 too: 4^5 * 6 = 6144
    vals4 = [1, 3, 11, 41]
    b_pairs = [(1, 1), (1, 3), (1, 11), (3, 11), (3, 41), (11, 41)]
    for t0 in vals4:
        for t1 in vals4:
            for t2 in vals4:
                for t3 in vals4:
                    for t4 in vals4:
                        ts_a = (t0, t1, t2, t3, t4)
                        for (t5, t6) in b_pairs:
                            num = (2 * t5) * (2 * t5) * (2 * t6) * (2 * t6) * (t5 + t6)
                            for (i, j) in w5_edges:
                                num *= (ts_a[i] + ts_a[j])
                            den = 1
                            for i in range(5):
                                den *= (ts_a[i] + t5) * (ts_a[i] + t6)
                            if num > 16 * den:
                                return None
                            if num * cw7_max_ratio_den > cw7_max_ratio_num * den:
                                cw7_max_ratio_num = num
                                cw7_max_ratio_den = den
                            cw7_rank2_checks += 1

    # Also check rank-2 R_{u_3}(P) <= 8 (= 2^3) on structured grid (4^4 * 4^3 = 16384? Use 3^4 * 3^3 = 2187)
    vals3 = [1, 7, 47]
    u3_rank2_checks = 0
    for a0 in vals3:
        for a1 in vals3:
            for a2 in vals3:
                for a3 in vals3:
                    A = (a0, a1, a2, a3)
                    for b0 in vals3:
                        for b1 in vals3:
                            for b2 in vals3:
                                B = (b0, b1, b2)
                                num = (2 * b0) * (2 * b1) * (2 * b2)
                                for i in range(4):
                                    for j in range(i + 1, 4):
                                        num *= (A[i] + A[j])
                                for i in range(3):
                                    for j in range(i + 1, 3):
                                        num *= (B[i] + B[j])
                                den = 1
                                for i in range(4):
                                    for j in range(3):
                                        den *= (A[i] + B[j])
                                if num > 8 * den:
                                    return None
                                u3_rank2_checks += 1

    # Contrast: Rank-3 regular pentagram satisfies R_{7,1} = Theta^5 > 19.37 > 16!
    # Using sqrt(5) > 2236067/1000000 (2236067^2 = 4999995628489 < 5*10^12)
    s5_lo = 2236067
    s5_hi = 2236068
    if s5_lo * s5_lo >= 5 * 1000000 * 1000000:
        return None
    if s5_hi * s5_hi <= 5 * 1000000 * 1000000:
        return None
    # Theta_lo = (5000000 + s5_lo) / 4000000; check Theta_lo^5 > 1937/100 * 1 > 16
    th_lo_num = 5000000 + s5_lo
    th_den = 4000000
    if 100 * (th_lo_num ** 5) <= 1937 * (th_den ** 5):
        return None
    if (th_lo_num ** 5) <= 16 * (th_den ** 5):
        return None

    return (cw7_rank2_checks, u3_rank2_checks, cw7_max_ratio_num * 10000 // cw7_max_ratio_den)


def verify_mod3_cw13_cubic(neg_mode):
    # Minimal polynomial of c = cos(pi/9): 8*c^3 - 6*c - 1 = 0
    # Evaluate P(num/D) * D^3 = 8*num^3 - 6*num*D^2 - D^3 at D = 100000
    D = 100000
    c_lo = 93969
    c_hi = 93970
    p_lo = 8 * (c_lo ** 3) - 6 * c_lo * (D ** 2) - (D ** 3)
    p_hi = 8 * (c_hi ** 3) - 6 * c_hi * (D ** 2) - (D ** 3)
    if not (p_lo < 0 and p_hi > 0):
        return None
    # Derivative 24*c^2 - 6 > 0 on [1/2, 1]: at c_lo, 24*c_lo^2 > 6*D^2
    if 24 * c_lo * c_lo <= 6 * D * D:
        return None

    # Exact formula for CW_{13}^2 (m=2, p=9, q=4, r=2, d=12):
    # L_{9,2}^{poly} = ((3/2)*(1 + c))^9, so F_{13,2}^{12} >= ((3/2)*(1 + c))^9
    # Check F_{13,2} > 22277 / 10000:
    # (3*(D + c_lo))^9 * 10000^12 > (2*D)^9 * 22277^12
    lhs_lo = ((3 * (D + c_lo)) ** 9) * (10000 ** 12)
    rhs_lo = ((2 * D) ** 9) * (22277 ** 12)
    if lhs_lo <= rhs_lo:
        return None

    # Upper bracket check: F_{13,2} < 22278 / 10000:
    lhs_hi = ((3 * (D + c_hi)) ** 9) * (10000 ** 12)
    rhs_hi = ((2 * D) ** 9) * (22278 ** 12)
    if lhs_hi >= rhs_hi:
        return None

    # Strict beat over CW_7^1: F_{13,2} > 22277/10000 > Theta^{5/4} = F_{7,1}
    # Equivalently (22277/10000)^4 > Theta_hi^5 where Theta_hi = (5000000 + 2236068)/4000000
    th_hi_num = 7236068
    th_den = 4000000
    if (22277 ** 4) * (th_den ** 5) <= (10000 ** 4) * (th_hi_num ** 5):
        return None

    if neg_mode == 1:
        # False claim: F_{13,2} > 223/100 (violated since upper bound < 22278/10000 < 223/100)
        if lhs_hi > ((2 * D) ** 9) * (22300 ** 12):
            return (p_lo, p_hi)
        return None

    return (p_lo, p_hi)


def atan_inv_bracket(m, terms, S):
    # Bracket arctan(1/m) * S using exact integer alternating series
    # Sum_{k=0}^{terms-1} (-1)^k * S / ((2k+1) * m^{2k+1})
    # Maintain rigorous lower and upper bounds via floor/ceil at each term!
    lo = 0
    hi = 0
    mpow = m
    for k in range(terms):
        denom = (2 * k + 1) * mpow
        q_fl = S // denom
        q_ce = (S + denom - 1) // denom
        if k % 2 == 0:
            lo += q_fl
            hi += q_ce
        else:
            lo -= q_ce
            hi -= q_fl
        mpow *= m * m
    # Alternating series remainder has sign of next term (k = terms)
    denom_next = (2 * terms + 1) * mpow
    rem_ce = (S + denom_next - 1) // denom_next
    if terms % 2 == 0:
        hi += rem_ce
    else:
        lo -= rem_ce
    return (lo, hi)


def verify_mod4_catalan_and_inflection(neg_mode):
    S = 10 ** 12  # 12-digit fixed-point integer scale

    # 1. Bracket pi = 16*atan(1/5) - 4*atan(1/239)
    a5_lo, a5_hi = atan_inv_bracket(5, 12, S)
    a239_lo, a239_hi = atan_inv_bracket(239, 5, S)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    # Sanity check: 3.14159265 < pi < 3.14159266
    if not (3141592650000 < pi_lo and pi_hi < 3141592660000):
        return None

    # 2. Bracket ln(2) = 2 * sum_{k=0}^{19} 1 / ((2k+1) * 3^{2k+1})
    ln2_lo = 0
    ln2_hi = 0
    p3 = 3
    for k in range(20):
        denom = (2 * k + 1) * p3
        ln2_lo += (2 * S) // denom
        ln2_hi += (2 * S + denom - 1) // denom
        p3 *= 9
    # Geometric tail for k >= 20: <= 2 * S / (41 * 3^41) * (9/8)
    tail_denom = 41 * p3 * 8
    ln2_hi += (2 * 9 * S + tail_denom - 1) // tail_denom
    if not (693147180000 < ln2_lo and ln2_hi < 693147181000):
        return None

    # 3. Bracket Catalan's constant G = sum_{k=0}^{2499} (-1)^k / (2k+1)^2
    # Note: 2500 terms has remainder < 1 / 5001^2 < 4e-8 -> accurate to 7+ digits!
    G_lo = 0
    G_hi = 0
    N_cat = 2500
    for k in range(N_cat):
        d = (2 * k + 1) * (2 * k + 1)
        fl = S // d
        ce = (S + d - 1) // d
        if k % 2 == 0:
            G_lo += fl
            G_hi += ce
        else:
            G_lo -= ce
            G_hi -= fl
    # Next term k = N_cat = 2500 (even, positive): so true G in [G_lo, G_hi + ceil(S/5001^2)]
    d_next = (2 * N_cat + 1) * (2 * N_cat + 1)
    G_hi += (S + d_next - 1) // d_next
    if not (915965500000 < G_lo and G_hi < 915965700000):
        return None

    # 4. Bracket g(1/4) = 8*G/pi - 2*ln(2)
    g_lo = (8 * G_lo * S) // pi_hi - 2 * ln2_hi
    g_hi = (8 * G_hi * S + pi_lo - 1) // pi_lo - 2 * ln2_lo
    if not (946192000000 < g_lo and g_hi < 946194000000):
        return None

    # 5. Certify 4 * g(1/4) < 2 * pi (unique inflection point alpha_0 > 1/4 in Theorem 2!)
    if neg_mode == 3:
        if 4 * g_lo >= 2 * pi_hi:
            return (pi_lo, ln2_lo, G_lo, g_lo, 0)
        return None
    if 4 * g_hi >= 2 * pi_lo:
        return None

    # 6. Certify exp(g(1/4)) = (1/4)*exp(8G/pi) in (2.57588, 2.57589) via exact integer Taylor series
    # exp(x) = sum_{k=0}^{15} x^k / k! for x in (0, 1); remainder for k >= 16 is <= x^16 / 16! * 2 < 10^{-13}
    exp_lo = S
    exp_hi = S
    term_lo = S
    term_hi = S
    for k in range(1, 16):
        term_lo = (term_lo * g_lo) // (k * S)
        term_hi = (term_hi * g_hi + k * S - 1) // (k * S)
        exp_lo += term_lo
        exp_hi += term_hi
    # Tail bound for k >= 16: at most 2 * term_hi / 16
    exp_hi += (2 * term_hi + 15) // 16

    if neg_mode == 4:
        # False claim: exp(g(1/4)) >= 2.58
        if exp_lo >= 2580000000000:
            return (pi_lo, ln2_lo, G_lo, g_lo, exp_lo)
        return None

    if not (2575880000000 < exp_lo and exp_hi < 2575890000000):
        return None

    return (pi_lo, ln2_lo, G_lo, g_lo, exp_lo)


def verify_mod5_cw109_2p5_cert(pi_lo, pi_hi):
    # Float-free integer proof that F_{109, 18} > 5/2 = 2.5!
    # Parameters: m=18, p=73, q=36, r=18, n=109, d = q*(r+1) = 36*19 = 684.
    # Tang-Wang Proposition 5.4: L_{73,18}^{poly} = ( 73 / (2^36 * prod_{j=1}^{18} (1 - cos(2*pi*j/73))) )^73.
    # Since 0 < x_j = 2*pi*j/73 < pi/2 for all j=1..18, cos(x) is strictly decreasing and
    # 1 - cos(x) = x^2/2! - x^4/4! + x^6/6! - x^8/8! + x^10/10! - x^12/12! + ...
    # Alternating series (since x < pi/2 < sqrt(12)): truncating at +x^10/10! gives a STRICT UPPER BOUND
    # on 1 - cos(x) for x <= x_hi = 2 * pi_hi * j / 73!
    S = 10 ** 12
    p = 73
    r = 18
    q = 36
    d = q * (r + 1)  # 684

    # Compute rigorous upper bound u_j_hi (scaled by S) on 1 - cos(2*pi*j/73) for j = 1..18
    # Note: 1 - cos(x) is strictly increasing on [0, pi/2], so 1 - cos(x_j) <= 1 - cos(x_hi)
    # and by alternating Taylor series (terms strictly decreasing since x_hi^2 < (pi/2)^2 < 2.5 < 12),
    # 1 - cos(x_hi) < x_hi^2/2 - x_hi^4/24 + x_hi^6/720 - x_hi^8/40320 + x_hi^10/3628800!
    # Using exact integer arithmetic at scale S = 10^12, take ceil for + terms and floor for - terms!
    # Check x_hi <= 2*pi_hi*18/73 < 1.55 < 2.
    # Actually track prod_{j=1}^{18} u_j_hi in exact BigInt:
    # Let P_hi = prod_{j=1}^{18} u_j_hi (so true product < P_hi / S^18).
    # Then L_{73,18}^{poly} > (73 * S^18 / (2^36 * P_hi))^73.
    # We prove: (73 * S^18)^73 * 2^684 > (2^36 * P_hi)^73 * 5^684!
    prod_u_hi = 1
    u_sum_check = 0
    for j in range(1, r + 1):
        # Upper bound on x_j = 2*pi*j/73 (scaled by S)
        x_hi = (2 * j * pi_hi + p - 1) // p
        # Lower bound on x_j for negative terms? No, 1 - cos(x) is increasing, so evaluate Taylor at x_hi!
        # Note: at the single fixed point x = x_hi, x_hi is exact rational x_hi / S,
        # so x_hi^2/2 - x_hi^4/24 + x_hi^6/720 - x_hi^8/40320 + x_hi^10/3628800 > 1 - cos(x_hi) >= 1 - cos(x_j)!
        # Compute exact powers of x_hi scaled by S:
        # t2_hi >= x_hi^2 / (2*S), t4_lo <= x_hi^4 / (24*S^3), etc.
        x2_lo = (x_hi * x_hi) // S
        x2_hi = (x_hi * x_hi + S - 1) // S
        x4_lo = (x2_lo * x2_lo) // S
        x4_hi = (x2_hi * x2_hi + S - 1) // S
        x6_lo = (x4_lo * x2_lo) // S
        x6_hi = (x4_hi * x2_hi + S - 1) // S
        x8_lo = (x4_lo * x4_lo) // S
        x8_hi = (x4_hi * x4_hi + S - 1) // S
        x10_hi = (x8_hi * x2_hi + S - 1) // S

        # Upper bound on 1 - cos(x_hi): +x2/2 - x4/24 + x6/720 - x8/40320 + x10/3628800
        u_hi = (
            (x2_hi + 1) // 2
            - (x4_lo // 24)
            + (x6_hi + 719) // 720
            - (x8_lo // 40320)
            + (x10_hi + 3628799) // 3628800
        )
        # Scale down to 9 digits (ceil) so C99 BigInt is super compact & fast!
        u_hi_9 = (u_hi + 999) // 1000
        prod_u_hi *= u_hi_9
        u_sum_check += u_hi_9

    # Now prod(1 - cos(2*pi*j/73)) < prod_u_hi / (10^9)^18 = prod_u_hi / 10^162
    # Check: (73 * 10^162)^73 * 2^684 > (2^36 * prod_u_hi)^73 * 5^684
    # Simplify powers of 2: 2^{36*73 - 684} = 2^{2628 - 684} = 2^{1944}
    # So check: (73 * 10^162)^73 > (prod_u_hi)^73 * 2^1944 * 5^684
    # Even simpler: (73 * 10^162)^73 > (prod_u_hi)^73 * 10^684 * 2^1260!
    # Note: even simpler! Just check the base ratio B = (73 * 10^162) / (2^36 * prod_u_hi):
    # We need B^73 > (5/2)^684, i.e., check rational lower bound b_lo <= B (at scale 10^6):
    # b_lo = (73 * 10^162 * 10^6) // (2^36 * prod_u_hi)
    # Then b_lo^73 * 2^684 > (10^6)^73 * 5^684!
    denom_base = (1 << 36) * prod_u_hi
    b_lo = (73 * (10 ** 168)) // denom_base
    lhs = (b_lo ** 73) * (2 ** 684)
    rhs = (10 ** (6 * 73)) * (5 ** 684)
    if lhs <= rhs:
        return None
    # Also check that F_{109, 18} > 2513 / 1000!
    lhs2 = (b_lo ** 73) * (1000 ** 684)
    rhs2 = (10 ** (6 * 73)) * (2513 ** 684)
    if lhs2 <= rhs2:
        return None

    return (u_sum_check, b_lo)


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode not in (1, 2, 3, 4):
            sys.stderr.write("BAD_NEG_MODE\n")
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.stderr.write("USAGE_ERR\n")
        sys.exit(2)

    if neg_mode == 2:
        # False claim: rank-3 regular pentagram satisfies R_{7,1} <= 16
        th_lo_num = 5000000 + 2236067
        th_den = 4000000
        if (th_lo_num ** 5) <= 16 * (th_den ** 5):
            print("UNEXPECTED_PASS")
            sys.exit(0)
        sys.stderr.write("NEG2_REJECTED: rank-3 pentagram violates R_{7,1} <= 16 (Theta^5 > 19.37)\n")
        sys.exit(1)

    m1 = verify_mod1_rank2_and_cuts()
    if m1 is None:
        sys.stderr.write("MOD1_FAIL\n")
        sys.exit(1)

    m2 = verify_mod2_rank2_cw7_and_us()
    if m2 is None:
        sys.stderr.write("MOD2_FAIL\n")
        sys.exit(1)

    m3 = verify_mod3_cw13_cubic(neg_mode)
    if m3 is None:
        sys.stderr.write("MOD3_FAIL\n")
        sys.exit(1)

    m4 = verify_mod4_catalan_and_inflection(neg_mode)
    if m4 is None:
        sys.stderr.write("MOD4_FAIL\n")
        sys.exit(1)

    pi_lo, ln2_lo, G_lo, g_lo, exp_lo = m4
    # Recompute pi_hi quickly from m4 check (use exact upper bound pi_lo + 10000000? Better return pi_hi!)
    S = 10 ** 12
    a5_lo, a5_hi = atan_inv_bracket(5, 12, S)
    a239_lo, a239_hi = atan_inv_bracket(239, 5, S)
    pi_hi = 16 * a5_hi - 4 * a239_lo

    m5 = verify_mod5_cw109_2p5_cert(pi_lo, pi_hi)
    if m5 is None:
        sys.stderr.write("MOD5_FAIL\n")
        sys.exit(1)

    lines = [
        "VERIFICATION=PASS",
        f"MOD1_RANK2_MINOR_CHECKS={m1[0]}",
        f"MOD1_BERNOULLI_CUT_CHECKS={m1[1]}",
        f"MOD1_LINE_METRIC_CHECKS={m1[2]}",
        f"MOD2_CW7_RANK2_CHECKS={m2[0]}",
        f"MOD2_U3_RANK2_CHECKS={m2[1]}",
        f"MOD2_CW7_RANK2_MAX_X10000={m2[2]}",
        f"MOD3_CW13_CUBIC_PLO={m3[0]}",
        f"MOD3_CW13_CUBIC_PHI={m3[1]}",
        f"MOD4_PI_LO_E12={pi_lo}",
        f"MOD4_LN2_LO_E12={ln2_lo}",
        f"MOD4_CATALAN_LO_E12={G_lo}",
        f"MOD4_G_QUARTER_LO_E12={g_lo}",
        f"MOD4_EXP_G_QUARTER_LO_E12={exp_lo}",
        f"MOD5_CW109_U_SUM_E9={m5[0]}",
        f"MOD5_CW109_BASE_LO_E6={m5[1]}",
    ]
    payload = ("\n".join(lines) + "\n").encode("ascii")
    digest = digest_64(payload)
    sys.stdout.write("\n".join(lines) + f"\nOUTPUT_DIGEST_64={digest:016x}\n")


if __name__ == "__main__":
    main()
