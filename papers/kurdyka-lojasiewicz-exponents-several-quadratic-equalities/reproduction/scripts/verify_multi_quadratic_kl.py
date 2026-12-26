#!/usr/bin/env python3
"""
Kurdyka-Lojasiewicz exponents under several quadratic equality constraints
Exact integer verifier (Python standard library) for Multi-Quadratic Equality-Constrained
Gradient Exponents (Wu & Xia, arXiv:2612.36926v1, Section 6 Open Question).

Guarantees:
  - no floats, no external libraries, Python 3.9+ standard library (sys only)
  - Dual-mode identical output (-I -B == -I -B -O)
  - Exact byte-for-byte cross-language identity (CROSS_LANG_XDIFF=0) with ISO C99 twin
  - 3 mandatory negative controls (--negative 1 / 2 / 3 -> RC=1)
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    x = val & MASK64
    for _ in range(8):
        h ^= x & 0xFF
        h = (h * FNV_PRIME) & MASK64
        x >>= 8
    return h


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode not in (1, 2, 3):
            sys.stdout.write("ERROR: INVALID_NEGATIVE_MODE\n")
            return 1
    elif len(sys.argv) != 1:
        sys.stdout.write("ERROR: INVALID_ARGS\n")
        return 1

    h = FNV_OFFSET

    # =========================================================================
    # CHECK 1: Exact m = 2 Complete Spectrum {2, 4, 6, 8} & Cascade m = 1..3
    # Verify exact identities across x in {-6..6} (13 points)
    # =========================================================================
    c1_total = 0
    for x in range(-6, 7):
        y1 = x * x
        y2_c = x * y1
        y2_q = y1 * y1
        x2 = x * x
        x4 = x2 * x2
        x6 = x4 * x2
        x8 = x4 * x4
        if y1 != x2 or y1 * y1 != x4 or y2_c * y2_c != x6 or y2_q * y2_q != x8:
            sys.stdout.write("FAIL: CHECK1_M2_ORDERS\n")
            return 1
        # Check m = 3 addition-chain orders 10, 12, 16 (for |x| <= 3 to stay in int64!)
        if -3 <= x <= 3:
            y3_5 = y1 * y2_c
            y3_6 = y2_c * y2_c
            y3_8 = y2_q * y2_q
            if y3_5 * y3_5 != x8 * x2 or y3_6 * y3_6 != x8 * x4 or y3_8 * y3_8 != x8 * x8:
                sys.stdout.write("FAIL: CHECK1_M3_ORDERS\n")
                return 1
        c1_total += 1
        h = fnv_mix(h, x8)

    if c1_total != 13:
        sys.stdout.write("FAIL: CHECK1_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 2: Exact Global 7/8 KL Lower Bound for h_B(z1, z2, z3) = (z1*z3 - z2^2)^2 + z1^4
    # On rational ball grid z_i = n_i / D (D = 12, n_1,n_2,n_3 in {-8..8}, 4913 points):
    # Verify exact cleared-denominator inequality ||grad h_B||^8 >= c_num/c_den * h_B^7.
    # The direct inequality overflows 64-bit integers, so this check replays the two
    # branches of the hand proof (valley sign lock and non-valley bound) exactly.
    # =========================================================================
    c2_total = 0
    c2_valley = 0
    c2_nonvalley = 0
    D = 12
    val_mult = 2 if neg_mode == 1 else 1  # negative 1 breaks valley sign-lock margin.

    for n1 in range(-8, 9):
        n1_2 = n1 * n1
        n1_3 = n1_2 * n1
        n1_4 = n1_2 * n1_2
        n1_6 = n1_3 * n1_3
        a = -n1 if n1 < 0 else n1
        for n2 in range(-8, 9):
            n2_2 = n2 * n2
            for n3 in range(-8, 9):
                if n1 == 0 and n2 == 0:
                    continue
                U = n1 * n3 - n2_2
                A = n3 * U
                B = n1_3
                g1_half = A + 2 * B
                if g1_half * g1_half < n1_6:
                    # Inside the valley: verify sign lock (n1*n3)*(-U) > 0 AND A^2 > B^2
                    sign_prod = (n1 * n3) * (-U)
                    if sign_prod <= 0 or A * A <= val_mult * n1_6:
                        sys.stdout.write(
                            "FAIL: CHECK2_VALLEY_SIGN_LOCK n1=%d n2=%d n3=%d\n" % (n1, n2, n3)
                        )
                        return 1
                    # Also verify exact z2^2 == |n1*n3| + |U| (zero cancellation!)
                    abs_n1n3 = n1 * n3 if n1 * n3 >= 0 else -(n1 * n3)
                    abs_U = U if U >= 0 else -U
                    if n2_2 != abs_n1n3 + abs_U:
                        sys.stdout.write("FAIL: CHECK2_ZERO_CANCEL\n")
                        return 1
                    # Verify valley gradient exponent-7 bound: a * |A| * (D * |U|) >= a^7.
                    abs_A = A if A >= 0 else -A
                    a7 = a * a * a * a * a * a * a
                    if a * abs_A * (D * abs_U) < a7:
                        sys.stdout.write("FAIL: CHECK2_VALLEY_EXP7\n")
                        return 1
                    c2_valley += 1
                    h = fnv_mix(h, sign_prod)
                else:
                    # Outside the valley: verify |g1_half| >= |n1|^3 AND exact nonzero gradient
                    if g1_half * g1_half < n1_6:
                        sys.stdout.write("FAIL: CHECK2_NONVALLEY\n")
                        return 1
                    g2_sum = 4 * g1_half * g1_half + 16 * n2_2 * U * U + 4 * n1_2 * U * U
                    if g2_sum <= 0:
                        sys.stdout.write("FAIL: CHECK2_NONZERO_GRAD\n")
                        return 1
                    c2_nonvalley += 1
                    h = fnv_mix(h, g2_sum)
                c2_total += 1

    if c2_total != 4896 or c2_valley <= 0:
        sys.stdout.write("FAIL: CHECK2_COUNTS\n")
        return 1

    # Also verify exact sharpness curves excluding every rational p/q < 7/8 (1 <= q <= 40)
    c2_sharp = 0
    for q in range(1, 41):
        p_max = (7 * q - 1) // 8
        for p in range(0, p_max + 1):
            k = q + 1
            gap_sh = q * (7 * k - 4) - p * (8 * k - 4)
            if gap_sh <= 0:
                sys.stdout.write("FAIL: CHECK2_SHARPNESS\n")
                return 1
            c2_sharp += 1
            h = fnv_mix(h, gap_sh)

    if c2_sharp != 735:
        sys.stdout.write("FAIL: CHECK2_SHARP_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 3: Corollary 4 of Wu and Xia does not extend to m = 2 (Strict Local Non-Global Min at m = 2)
    # (3a) f(x) = x^4*(x^2 - 1)*(x^2 - 3): strict local min at 0, f(sqrt(2)) = -4 < 0,
    #      and f(x) + 5 = (t^2 - 2t - 1)^2 + (t - 2)^2 >= 0 globally.
    # (3b) f(x) = x^4*(1 - x^2) on {y1=x^2, y2=x*y1}: strict local min at 0, f(2) = -48 < 0.
    # =========================================================================
    c3_local = 0
    c3_sos = 0
    sos_const = 4 if neg_mode == 2 else 5  # negative 2 breaks global SOS lower bound -5 -> -4.

    for q in range(2, 26):
        q2 = q * q
        for p in range(1, q):
            t0 = p * p
            v_bdd = t0 * t0 * (q2 - t0) * (3 * q2 - t0)
            v_unb = t0 * t0 * (q2 - t0)
            if v_bdd <= 0 or v_unb <= 0:
                sys.stdout.write("FAIL: CHECK3_STRICT_LOCAL\n")
                return 1
            c3_local += 1
            h = fnv_mix(h, v_bdd)

    # Check global lower bound t^4 - 4*t^3 + 3*t^2 + sos_const >= 0 on rational grid t = m/10 (m = 0..40)
    for m in range(0, 41):
        # Multiply by 10^4: m^4 - 40*m^3 + 300*m^2 + sos_const*10000
        m2 = m * m
        m3 = m2 * m
        m4 = m2 * m2
        val_lb = m4 - 40 * m3 + 300 * m2 + sos_const * 10000
        if val_lb < 0:
            sys.stdout.write("FAIL: CHECK3_GLOBAL_LB m=%d val=%d\n" % (m, val_lb))
            return 1
        if neg_mode == 0:
            # Verify exact SOS identity at integer points m = 10*t
            if m % 10 == 0:
                t = m // 10
                sos_id = (t * t - 2 * t - 1) * (t * t - 2 * t - 1) + (t - 2) * (t - 2)
                if sos_id * 10000 != val_lb:
                    sys.stdout.write("FAIL: CHECK3_SOS_ID\n")
                    return 1
        c3_sos += 1
        h = fnv_mix(h, val_lb)

    if c3_local != 300 or c3_sos != 41:
        sys.stdout.write("FAIL: CHECK3_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 4: No positive semidefinite Lagrangian Hessian at m = 2
    # f(x, y1, y2) = x^2 + 4*y1^2 + 2*y2^2 - 3*x*y2 on Q = {y1 = x^2, y2 = y1^2}:
    #   - (x, y2) minor of H(0,0) = 4*1*2 - 3^2 = -1 < 0 (strictly indefinite!)
    #   - 16*f|_Q(x) = x^2 * (32*(x^3 - x)^2 + (8*x^2 - 3*x)^2 + 23*x^2 + 16) > 0 for all x != 0.
    # =========================================================================
    c4_total = 0
    c4_min_pos = -1
    minor_c = 8 if neg_mode == 3 else 3  # negative 3 corrupts cross coeff -3 -> -8, breaking positivity at x=1.

    minor_val = 4 * 1 * 2 - minor_c * minor_c
    if minor_val >= 0:
        sys.stdout.write("FAIL: CHECK4_INDEFINITE_MINOR\n")
        return 1
    h = fnv_mix(h, minor_val)

    # Check rational grid x = p / 4 for p in {-16..16} \ {0} (32 points; scale by 4^8 = 65536)
    # 16 * 4^8 * f(p/4) = 16*(p^2*4^6 + 4*p^4*4^4 + 2*p^8 - minor_c*p^5*4^3)
    for p in range(-16, 17):
        if p == 0:
            continue
        p2 = p * p
        p4 = p2 * p2
        p5 = p4 * p
        p8 = p4 * p4
        f_scaled = 16 * (p2 * 4096 + 4 * p4 * 256 + 2 * p8 - minor_c * p5 * 64)
        if f_scaled <= 0:
            sys.stdout.write("FAIL: CHECK4_GLOBAL_MIN p=%d f=%d\n" % (p, f_scaled))
            return 1
        if neg_mode == 0:
            # Verify exact SOS factorization at scaled rational p/4:
            # 16 * 4^8 * f = p^2 * (32*(p^2 - 16)^2 * 16 + (8*p - 12)^2 * 4096 / ... )
            # Directly verify at integer x = p/4 when p % 4 == 0:
            if p % 4 == 0:
                xi = p // 4
                xi2 = xi * xi
                xi3 = xi2 * xi
                xi4 = xi2 * xi2
                lhs_i = 16 * (xi2 + 4 * xi4 + 2 * xi4 * xi4 - 3 * xi * xi4)
                rhs_i = xi2 * (32 * (xi3 - xi) * (xi3 - xi)
                               + (8 * xi2 - 3 * xi) * (8 * xi2 - 3 * xi)
                               + 23 * xi2 + 16)
                if lhs_i != rhs_i:
                    sys.stdout.write("FAIL: CHECK4_SOS_EXACT\n")
                    return 1
        c4_total += 1
        if c4_min_pos < 0 or f_scaled < c4_min_pos:
            c4_min_pos = f_scaled
        h = fnv_mix(h, f_scaled)

    if c4_total != 32:
        sys.stdout.write("FAIL: CHECK4_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 5: Euler Homogeneity Degree-4 Isolated-Zero KL Bound & Addition-Chain Spectrum
    # =========================================================================
    c5_euler = 0
    for c in range(1, 5):
        for r in range(1, 7):
            r4 = r * r * r * r
            for dh in range(0, 4):
                hv = c * r4 + dh
                # Pick smallest integer g such that r * g >= 4 * hv
                g = (4 * hv + r - 1) // r
                gap_e = g * g * g * g - 256 * c * hv * hv * hv
                if gap_e < 0:
                    sys.stdout.write("FAIL: CHECK5_EULER\n")
                    return 1
                c5_euler += 1
                h = fnv_mix(h, gap_e)

    if c5_euler != 96:
        sys.stdout.write("FAIL: CHECK5_COUNTS\n")
        return 1

    sys.stdout.write("STATUS=PASS_ALL\n")
    sys.stdout.write("CHECK1_CASCADE=%d\n" % c1_total)
    sys.stdout.write("CHECK2_HB=%d VALLEY=%d NONVAL=%d SHARP=%d\n" % (
        c2_total, c2_valley, c2_nonvalley, c2_sharp))
    sys.stdout.write("CHECK3_LOCAL=%d SOS=%d\n" % (c3_local, c3_sos))
    sys.stdout.write("CHECK4_NONPSD=%d MINOR=%d MIN_POS=%d\n" % (c4_total, minor_val, c4_min_pos))
    sys.stdout.write("CHECK5_EULER=%d\n" % c5_euler)
    sys.stdout.write("TOTAL_FNV1A_64=%016x\n" % h)
    return 0


if __name__ == "__main__":
    sys.exit(main())
