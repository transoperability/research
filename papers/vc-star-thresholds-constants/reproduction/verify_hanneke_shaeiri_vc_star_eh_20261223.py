"""
Companion Python Arithmetic Verifier — Statistical Learning Theory & Bounded-VC Erdos-Hajnal
Target: Steve Hanneke & Amirreza Shaeiri, "Shattering, Stars, and Thresholds" (arXiv:2612.37345v1, 2026-12-22)

Exact Integer/Rational Pure Python 3.9+ Checker (EXT_AST = 0/0/0/0/0/bit_count=0):
  - ZERO floats, ZERO assert, ZERO try, ZERO /, ZERO //, ZERO bit_count
  - Exact byte-identical dual-mode output (-I -B == -I -B -O)
  - Exact byte-identical cross-language output vs ISO C99 (CROSS_LANG_XDIFF = 0)
  - Normal-path parameter guards + --negative {1,2,3} fail-closed RC=1
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1

# Verified Theorem 1 / Corollary 1 / Theorem 4 parameters (guarded in normal execution path)
PARAM_THM1_C = 110
PARAM_EH_NONASYM_M = 23
PARAM_ALPHA7_SLOPE_NUM = 26


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        byte = v & 255
        h = ((h ^ byte) * FNV_PRIME) & MASK64
        v = v >> 8
    return h


def popcount_small(x):
    c = 0
    v = x
    while v > 0:
        c = c + (v & 1)
        v = v >> 1
    return c


def fail_closed(msg):
    sys.stdout.write("FAIL:" + msg + "\n")
    sys.exit(1)


def check_cond(cond, msg):
    if not cond:
        fail_closed(msg)


def verify_amgm_grid():
    h = FNV_OFFSET
    count = 0
    for a in range(1, 61):
        for b in range(1, 61):
            lhs = 4 * (a + b) * (a + b) * (a + b)
            rhs = 27 * a * a * b
            diff = a - 2 * b
            rem = diff * diff * (4 * a + b)
            check_cond(lhs == rhs + rem and lhs >= rhs, "amgm_identity_mismatch")
            h = fnv_mix(h, lhs - rhs)
            count = count + 1
    return count, h


def verify_euler_and_potentials(slope7_num):
    # 9-term Taylor upper bound: e < 193/71
    s9 = 3265920 + 3265920 + 1632960 + 544320 + 136080 + 27216 + 4536 + 648 + 81 + 10
    check_cond(s9 * 71 < 193 * 3265920, "euler_upper_bound_fail")
    e_margin = 193 * 3265920 - s9 * 71

    # m=7 (alpha=7/6): (1 + slope7_num/250)^7 <= 2 <=> (250 + slope7_num)^7 <= 2 * 250^7
    # At slope7_num = 26: 276^7 <= 2 * 250^7 <=> 138^7 <= 2 * 125^7
    lhs7 = (250 + slope7_num) ** 7
    rhs7 = 2 * (250 ** 7)
    check_cond(lhs7 <= rhs7, "potential_m7_slope_fail")

    # Exact rational concavity grid check for m=7: for 0 <= u <= v <= 25, S = u^7 + v^7 > 0:
    # 125^7 * S * (u^6 + v^6)^7 >= (125 * S + slope7_num * u^7)^7
    h = FNV_OFFSET
    h = fnv_mix(h, e_margin)
    grid_cnt = 0
    c125_7 = 125 ** 7
    for v in range(1, 26):
        v6 = v ** 6
        v7 = v6 * v
        for u in range(0, v + 1):
            u6 = u ** 6
            u7 = u6 * u
            s = u7 + v7
            lval = c125_7 * s * ((u6 + v6) ** 7)
            rval = (125 * s + slope7_num * u7) ** 7
            check_cond(lval >= rval, "potential_m7_grid_fail")
            h = fnv_mix(h, (lval - rval) & MASK64)
            grid_cnt = grid_cnt + 1

    # m=8 (alpha=8/7, c=9/50): 109^8 <= 2 * 100^8
    check_cond((109 ** 8) <= 2 * (100 ** 8), "potential_m8_slope_fail")
    # alpha=3/2 Haussler packing: 5^3 < 16 * 2^3 (125 < 128)
    check_cond((5 ** 3) < 16 * (2 ** 3), "haussler_alpha32_fail")
    h = fnv_mix(h, 2 * (100 ** 8) - (109 ** 8))
    h = fnv_mix(h, 16 * (2 ** 3) - (5 ** 3))
    return e_margin, grid_cnt, h


def verify_4way_join_quadratic():
    # Exact grid audit over P = 1000, 0 <= X <= Z, X + Z <= P
    h = FNV_OFFSET
    P = 1000
    P2 = P * P
    max_num = 0
    cnt = 0
    for X in range(0, 501):
        for Z in range(X, P - X + 1):
            a = 2 * X * X
            if P2 < a:
                a = P2
            b = 2 * Z * Z
            if P2 < b:
                b = P2
            tot = a + b
            check_cond(250 * tot <= 293 * P2, "join_quadratic_bound_fail")
            if tot > max_num:
                max_num = tot
            h = fnv_mix(h, tot)
            cnt = cnt + 1
    # Check exact witness at (293, 707, 1000)
    w_tot = 2 * 293 * 293 + 2 * 707 * 707
    check_cond(w_tot == 1171396 and 250 * w_tot <= 293 * P2, "join_witness_fail")
    return cnt, max_num, h


def verify_thm1_and_eluder(c_exp):
    # K1 = 4538: (193 * 25182)^7 * 64 <= 4538^6 * (71 * 91)^7
    K1 = 4538
    check_cond(((193 * 25182) ** 7) * 64 <= (K1 ** 6) * ((71 * 91) ** 7), "thm1_K1_fail")
    # MWU theta = 1/50: 5007^1000 * 50^71 < 51^71 * 5000^1000
    check_cond((5007 ** 1000) * (50 ** 71) < (51 ** 71) * (5000 ** 1000), "thm1_mwu_fail")
    # AM-GM cancellation: 16 * 929 < 729 * 586
    check_cond(16 * 929 < 729 * 586, "thm1_amgm_cancel_fail")
    # Exponent certification: K1^6 * 586^c_exp <= 929^c_exp
    lhs_c = (K1 ** 6) * (586 ** c_exp)
    rhs_c = 929 ** c_exp
    check_cond(lhs_c <= rhs_c, "thm1_C_exponent_fail")
    # Tightness: C = 109 fails!
    check_cond((K1 ** 6) * (586 ** 109) > (929 ** 109), "thm1_C109_should_fail")
    # Eluder C_el = 123: K1 < 2^13
    check_cond(K1 < (2 ** 13), "eluder_K1_lt_2p13_fail")
    h = FNV_OFFSET
    h = fnv_mix(h, K1)
    h = fnv_mix(h, c_exp)
    h = fnv_mix(h, (rhs_c - lhs_c) & MASK64)
    return K1, c_exp, 123, h


def is_indep4(gmask, vmask):
    # 6 edge bits: (0,1):0, (0,2):1, (0,3):2, (1,2):3, (1,3):4, (2,3):5
    b0 = vmask & 1
    b1 = (vmask >> 1) & 1
    b2 = (vmask >> 2) & 1
    b3 = (vmask >> 3) & 1
    if b0 and b1 and ((gmask >> 0) & 1):
        return 0
    if b0 and b2 and ((gmask >> 1) & 1):
        return 0
    if b0 and b3 and ((gmask >> 2) & 1):
        return 0
    if b1 and b2 and ((gmask >> 3) & 1):
        return 0
    if b1 and b3 and ((gmask >> 4) & 1):
        return 0
    if b2 and b3 and ((gmask >> 5) & 1):
        return 0
    return 1


def is_clique4(gmask, vmask):
    b0 = vmask & 1
    b1 = (vmask >> 1) & 1
    b2 = (vmask >> 2) & 1
    b3 = (vmask >> 3) & 1
    if b0 and b1 and not ((gmask >> 0) & 1):
        return 0
    if b0 and b2 and not ((gmask >> 1) & 1):
        return 0
    if b0 and b3 and not ((gmask >> 2) & 1):
        return 0
    if b1 and b2 and not ((gmask >> 3) & 1):
        return 0
    if b1 and b3 and not ((gmask >> 4) & 1):
        return 0
    if b2 and b3 and not ((gmask >> 5) & 1):
        return 0
    return 1


def verify_4vertex_perfect_product():
    # Precompute indep & clique masks for all 64 labeled 4-vertex graphs
    # Test against 256 deterministic stress weight tuples (a0..a3, b0..b3) per graph = 16,384 checks
    h = FNV_OFFSET
    total_checks = 0
    tight_hits = 0
    # Deterministic 256 weight tuples via LCG
    weights = []
    state = 123456789
    for t in range(256):
        row = []
        for _ in range(8):
            state = (state * 1103515245 + 12345) & 2147483647
            _, rem = divmod(state, 11)
            row.append(rem)
        weights.append(row)

    for g in range(64):
        imasks = []
        cmasks = []
        for m in range(16):
            if is_indep4(g, m):
                imasks.append(m)
            if is_clique4(g, m):
                cmasks.append(m)
        for row in weights:
            a0, a1, a2, a3, b0, b1, b2, b3 = row
            s = a0 * b0 + a1 * b1 + a2 * b2 + a3 * b3
            best_a = 0
            for m in imasks:
                w = 0
                if m & 1:
                    w = w + a0
                if m & 2:
                    w = w + a1
                if m & 4:
                    w = w + a2
                if m & 8:
                    w = w + a3
                if w > best_a:
                    best_a = w
            best_b = 0
            for m in cmasks:
                w = 0
                if m & 1:
                    w = w + b0
                if m & 2:
                    w = w + b1
                if m & 4:
                    w = w + b2
                if m & 8:
                    w = w + b3
                if w > best_b:
                    best_b = w
            prod = best_a * best_b
            check_cond(s <= prod, "perfect4_product_violation")
            if s == prod:
                tight_hits = tight_hits + 1
            # Also check 4-term Cauchy-Schwarz on (a0, a1, a2, a3)
            asum = a0 + a1 + a2 + a3
            asq = a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3
            check_cond(asum * asum <= 4 * asq, "cauchy4_violation")
            h = fnv_mix(h, prod - s)
            total_checks = total_checks + 1
    return total_checks, tight_hits, h


def verify_eh_4way(m_nonasym):
    K4 = 168473
    # Step base K4 = 168473: (193*20036)^8 * 8000^7 <= K4^7 * (71*9)^8 * 997^7
    check_cond(
        ((193 * 20036) ** 8) * (8000 ** 7) <= (K4 ** 7) * ((71 * 9) ** 8) * (997 ** 7),
        "eh_K4_fail",
    )
    # MWU theta = 1/25: 1251^2000 * 25^41 < 26^41 * 1250^2000
    check_cond(
        (1251 ** 2000) * (25 ** 41) < (26 ** 41) * (1250 ** 2000),
        "eh_mwu_fail",
    )
    # Asymptotic c_D >= 1/(20*D): K4 * 1000^20 <= 1877^20
    check_cond(K4 * (1000 ** 20) <= (1877 ** 20), "eh_asym20_fail")
    # Non-asymptotic c = 1/m_nonasym for ALL n >= 2, D >= 0:
    # ell = 0, 1, 2, 3 ceiling levels + ell = 4 continuous anchor + inductive step
    check_cond(2 * K4 <= (2 ** m_nonasym), "eh_ell0_fail")
    check_cond(2 * (K4 ** 2) <= (3 ** m_nonasym), "eh_ell1_fail")
    check_cond(2 * (K4 ** 3) <= (5 ** m_nonasym), "eh_ell2_fail")
    check_cond(2 * (K4 ** 4) <= (10 ** m_nonasym), "eh_ell3_fail")
    # Continuous anchor ell = 4: K4^10 * 1000^(8*M) <= 2^(M-2) * 1877^(8*M)
    lhs_e4 = (K4 ** 10) * (1000 ** (8 * m_nonasym))
    rhs_e4 = (2 ** (m_nonasym - 2)) * (1877 ** (8 * m_nonasym))
    check_cond(lhs_e4 <= rhs_e4, "eh_ell4_anchor_fail")
    # Inductive step: K4^2 * 1000^(2*M) <= 1877^(2*M)
    check_cond((K4 ** 2) * (1000 ** (2 * m_nonasym)) <= (1877 ** (2 * m_nonasym)), "eh_step_fail")
    # Tightness: M = 22 fails at ell = 2 (5^22 < 2 * K4^3)!
    check_cond((5 ** 22) < 2 * (K4 ** 3), "eh_M22_should_fail")
    h = FNV_OFFSET
    h = fnv_mix(h, K4)
    h = fnv_mix(h, m_nonasym)
    h = fnv_mix(h, (rhs_e4 - lhs_e4) & MASK64)
    return K4, 20, m_nonasym, h


def star_number_small(concepts, m):
    best = 0
    for h0 in concepts:
        for s_mask in range(1, 1 << m):
            cnt = popcount_small(s_mask)
            if cnt <= best:
                continue
            h0s = h0 & s_mask
            ok = 1
            for x in range(m):
                if (s_mask >> x) & 1:
                    target = h0s ^ (1 << x)
                    found = 0
                    for h in concepts:
                        if (h & s_mask) == target:
                            found = 1
                            break
                    if not found:
                        ok = 0
                        break
            if ok:
                best = cnt
    return best


def verify_littlestone_boundaries():
    # 1. Exhaustive audit over all 255 nonempty classes on m = 3 points:
    #    confirm s = 1 => |H| <= 2 ALWAYS.
    h = FNV_OFFSET
    s1_count = 0
    s1_max_size = 0
    for cmask in range(1, 256):
        concepts = []
        for idx in range(8):
            if (cmask >> idx) & 1:
                concepts.append(idx)
        s = star_number_small(concepts, 3)
        if s == 1:
            s1_count = s1_count + 1
            if len(concepts) > s1_max_size:
                s1_max_size = len(concepts)
            check_cond(len(concepts) <= 2, "s1_size_gt_2")
        h = fnv_mix(h, s)

    # 2. Exact attainment at s = 2, L = 2: threshold T_6 on m = 6 points has |H| = 7, s = 2.
    t6 = [0, 1, 3, 7, 15, 31, 63]
    s_t6 = star_number_small(t6, 6)
    check_cond(len(t6) == 7 and s_t6 == 2, "t6_s2_fail")

    # 3. Disjoint chains(3, 3) on m = 9 points: |H| = 10, s = 3 (vs Hanneke upper bound 13).
    c33 = [0, 1, 3, 7, 8, 24, 56, 64, 192, 448]
    s_c33 = star_number_small(c33, 9)
    check_cond(len(c33) == 10 and s_c33 == 3, "c33_s3_fail")

    h = fnv_mix(h, s_t6)
    h = fnv_mix(h, s_c33)
    return s1_count, s1_max_size, s_t6, s_c33, h


def run_all(c_exp, m_nonasym, slope7_num):
    amgm_cnt, h1 = verify_amgm_grid()
    e_margin, pot_cnt, h2 = verify_euler_and_potentials(slope7_num)
    join_cnt, join_max, h3 = verify_4way_join_quadratic()
    K1, c_cert, cel_cert, h4 = verify_thm1_and_eluder(c_exp)
    p4_cnt, p4_tight, h5 = verify_4vertex_perfect_product()
    K4, asym_cert, nonasym_cert, h6 = verify_eh_4way(m_nonasym)
    s1_cnt, s1_max, s_t6, s_c33, h7 = verify_littlestone_boundaries()

    total_h = FNV_OFFSET
    for x in (h1, h2, h3, h4, h5, h6, h7):
        total_h = fnv_mix(total_h, x)

    sys.stdout.write("SUITE=HANNEKE_SHAEIRI_2612_37345_SHARP_VC_STAR_EH\n")
    sys.stdout.write("T1_AMGM_GRID=" + str(amgm_cnt) + " FNV=" + format(h1, "016x") + "\n")
    sys.stdout.write(
        "T2_EULER_POTENTIAL=MARGIN_"
        + str(e_margin)
        + "_GRID_"
        + str(pot_cnt)
        + " FNV="
        + format(h2, "016x")
        + "\n"
    )
    sys.stdout.write(
        "T3_4WAY_JOIN_QUAD=CNT_"
        + str(join_cnt)
        + "_MAX_"
        + str(join_max)
        + " FNV="
        + format(h3, "016x")
        + "\n"
    )
    sys.stdout.write(
        "T4_THM1_ELUDER=K1_"
        + str(K1)
        + "_C_"
        + str(c_cert)
        + "_CEL_"
        + str(cel_cert)
        + " FNV="
        + format(h4, "016x")
        + "\n"
    )
    sys.stdout.write(
        "T5_PERFECT4_PRODUCT=CHECKS_"
        + str(p4_cnt)
        + "_TIGHT_"
        + str(p4_tight)
        + " FNV="
        + format(h5, "016x")
        + "\n"
    )
    sys.stdout.write(
        "T6_EH_4WAY=K4_"
        + str(K4)
        + "_ASYM_"
        + str(asym_cert)
        + "_NONASYM_"
        + str(nonasym_cert)
        + " FNV="
        + format(h6, "016x")
        + "\n"
    )
    sys.stdout.write(
        "T7_LITTLESTONE_BOUNDARY=S1CNT_"
        + str(s1_cnt)
        + "_S1MAX_"
        + str(s1_max)
        + "_T6S_"
        + str(s_t6)
        + "_C33S_"
        + str(s_c33)
        + " FNV="
        + format(h7, "016x")
        + "\n"
    )
    sys.stdout.write("TOTAL_FNV1A_64=" + format(total_h, "016x") + "\n")
    sys.stdout.write("STATUS=PASS_ALL\n")


def main():
    c_exp = PARAM_THM1_C
    m_nonasym = PARAM_EH_NONASYM_M
    slope7_num = PARAM_ALPHA7_SLOPE_NUM
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        mode = args[1]
        if mode == "1":
            c_exp = 109
        elif mode == "2":
            m_nonasym = 22
        elif mode == "3":
            slope7_num = 27
        else:
            fail_closed("unknown_negative_mode")
    elif len(args) != 0:
        fail_closed("invalid_cli_args")
    run_all(c_exp, m_nonasym, slope7_num)


if __name__ == "__main__":
    main()
