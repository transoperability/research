#!/usr/bin/env python3
"""
Pure-Integer Verifier
for Yu, Ge & Schwartz (arXiv:2612.29650v1, Sec. VI Open Question) and
Bariffi, Cohen, Wachter-Zeh & Yaakobi (arXiv:2612.27023v1, Sec. I q=20).

Zero floats, zero assert, zero try, zero /, zero //, zero bit_count.
Exact sound fixed-point integer arithmetic (10^12 scale) with FNV-1a 64-bit
digest matching ISO C99 byte-for-byte.
"""
import sys

SCALE = 1000000000000  # 10^12


def idiv(a, b):
    q, _ = divmod(a, b)
    return q


def ceil_div(a, b):
    q, r = divmod(a, b)
    return q + (1 if r > 0 else 0)


def check(cond, msg):
    if not cond:
        sys.stderr.write("FAIL: " + msg + "\n")
        sys.exit(1)


def fnv1a_init():
    return 14695981039346656037


def fnv1a_u64(h, x):
    mask = 18446744073709551615
    prime = 1099511628211
    val = x & mask
    for _ in range(8):
        b = val & 255
        h = ((h ^ b) * prime) & mask
        val = val >> 8
    return h


def pow_lower_sound(base_fp, exp):
    """Sound lower bound on (base_fp / SCALE)^exp scaled by SCALE (floor rounding)."""
    res = SCALE
    cur = base_fp
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = idiv(res * cur, SCALE)
        e = e >> 1
        if e > 0:
            cur = idiv(cur * cur, SCALE)
    return res


def pow_upper_sound(base_fp, exp):
    """Sound upper bound on (base_fp / SCALE)^exp scaled by SCALE (ceil rounding)."""
    res = SCALE
    cur = base_fp
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = ceil_div(res * cur, SCALE)
        e = e >> 1
        if e > 0:
            cur = ceil_div(cur * cur, SCALE)
    return res


def one_minus_rat_pow_lower(num, den, exp):
    """Sound lower bound on (1 - num/den)^exp scaled by SCALE."""
    # base_fp = floor((den - num) * SCALE / den) <= (1 - num/den) * SCALE
    base_fp = idiv((den - num) * SCALE, den)
    return pow_lower_sound(base_fp, exp)


def one_minus_rat_pow_upper(num, den, exp):
    """Sound upper bound on (1 - num/den)^exp scaled by SCALE."""
    # base_fp = ceil((den - num) * SCALE / den) >= (1 - num/den) * SCALE
    base_fp = ceil_div((den - num) * SCALE, den)
    return pow_upper_sound(base_fp, exp)


def isqrt_int(n):
    if n <= 0:
        return 0
    x = 1
    while x * x <= n:
        x = x * 2
    lo = idiv(x, 2)
    hi = x
    while lo + 1 < hi:
        mid = idiv(lo + hi, 2)
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def gubarev_params(q, k, t):
    """Returns (a, e) for m_unc = C(q,2) - t*C(k,2) = C(a,2) + e."""
    e_tot = t * idiv(k * (k - 1), 2)
    m_unc = idiv(q * (q - 1), 2) - e_tot
    check(m_unc > 0, "Gubarev m_unc must be positive")
    a = idiv(1 + isqrt_int(1 + 8 * m_unc), 2)
    while idiv(a * (a - 1), 2) > m_unc:
        a = a - 1
    while idiv((a + 1) * a, 2) <= m_unc:
        a = a + 1
    e = m_unc - idiv(a * (a - 1), 2)
    return a, e


def gubarev_poly_upper_at_inv_theta(q, k, t, theta_int):
    """
    Sound upper bound on P_{q, m}(1 / theta_int) scaled by SCALE.
    If < 0, proves strictly that r_Gubarev < 1/theta_int, i.e., Theta_Gubarev > theta_int!
    """
    a, e = gubarev_params(q, k, t)
    # P(z) = (1-z)^a - z*(1-z)^e - (q-a-1)*z
    # Upper bound on P(z): upper((1-z)^a) - floor(z * lower((1-z)^e)) - floor((q-a-1)*z)
    t_a_up = one_minus_rat_pow_upper(1, theta_int, a)
    t_e_lo = one_minus_rat_pow_lower(1, theta_int, e)
    sub1 = idiv(t_e_lo, theta_int)
    sub2 = idiv((q - a - 1) * SCALE, theta_int)
    return t_a_up - sub1 - sub2


def cut_deletion_cert_pass(q, k, t, d0, theta_int, y_num, y_den):
    """
    Sound pure-integer certificate for Theorem 1 at z = 1 / theta_int:
    1) Verify Bernoulli Scott-Sokal criterion: (d0 - 1)*y <= 1 and z <= y*(1 - (d0 - 1)*y)
    2) Verify z * u_max + z * E_cut * max_{w in {w_min, q}} ((1-y)^(-w) / w) < 1
       using sound lower bound L_w <= (1-y)^w * SCALE, so (1-y)^(-w) <= SCALE / L_w!
    Returns True iff certified Theta(q, k, t) < theta_int!
    """
    e_tot = t * idiv(k * (k - 1), 2)
    e_cut = t * idiv(k * k, 4)
    u_max = idiv(2 * e_tot, d0)
    if u_max >= q:
        return False
    w_min = q - u_max
    # Check Scott-Sokal Bernoulli condition:
    # (d0 - 1) * y_num < y_den and y_den^2 <= theta_int * y_num * (y_den - (d0 - 1) * y_num)
    rem_y = y_den - (d0 - 1) * y_num
    if rem_y <= 0:
        return False
    if y_den * y_den > theta_int * y_num * rem_y:
        return False
    # Sound lower bounds L_w <= (1 - y)^w * SCALE for w in {w_min, q}
    L_wmin = one_minus_rat_pow_lower(y_num, y_den, w_min)
    L_q = one_minus_rat_pow_lower(y_num, y_den, q)
    if L_wmin <= 0 or L_q <= 0:
        return False
    # Exact check of:
    # (u_max / theta_int) + (e_cut * SCALE) / (theta_int * w * L_w) < 1
    # <=> u_max * w * L_w + e_cut * SCALE < theta_int * w * L_w
    ok1 = (u_max * w_min * L_wmin + e_cut * SCALE) < (theta_int * w_min * L_wmin)
    ok2 = (u_max * q * L_q + e_cut * SCALE) < (theta_int * q * L_q)
    return ok1 and ok2


def bbbc_max_r(q, k, t, c):
    b = k - c
    best_r = 0
    s = 1
    while 2 * c * s <= q:
        r = c * s
        m = ceil_div(q - r, b)
        if s * m <= t:
            best_r = r
            s = s + 1
        else:
            break
    return best_r


def kr_poly_upper_at_inv_theta(q, r, theta_int):
    """Sound upper bound on (1-z)^(q-r) + (1-z)^r - 1 scaled by SCALE. <0 => Theta(K_{r,q-r}) > theta_int."""
    p1 = one_minus_rat_pow_upper(1, theta_int, q - r)
    p2 = one_minus_rat_pow_upper(1, theta_int, r)
    return p1 + p2 - SCALE


def kr_poly_lower_at_inv_theta(q, r, theta_int):
    """Sound lower bound on (1-z)^(q-r) + (1-z)^r - 1 scaled by SCALE. >0 => Theta(K_{r,q-r}) < theta_int."""
    p1 = one_minus_rat_pow_lower(1, theta_int, q - r)
    p2 = one_minus_rat_pow_lower(1, theta_int, r)
    return p1 + p2 - SCALE


def find_y_for_z(theta_int, d0):
    """Find tight rational y = y_num / y_den (y_den = 10^12) satisfying Bernoulli criterion."""
    y_den = SCALE
    lo = ceil_div(SCALE, theta_int)
    hi = idiv(SCALE, d0)
    while lo + 1 < hi:
        mid = idiv(lo + hi, 2)
        rem = y_den - (d0 - 1) * mid
        if rem > 0 and y_den * y_den <= theta_int * mid * rem:
            hi = mid
        else:
            lo = mid
    return hi, y_den



def core1_explicit_mu_num(denom):
    """
    Exact integer numerator of mu_{G_core1}(1/denom) * denom^5 for the completed 12-channel
    family q=20, k=5, t=12: {{0} u D_j, {1} u D_j} with residual blocks
    [2..5],[6..9],[10..13],[14..17],[16..19] plus padding channels {0,1,2,3,4} and {0,1,6,7,8}.
    The two padding channels add only the single edge {0,1}, turning core {0,1} into K_2: (1 - 2z).
    Residual {2..13} is three disjoint K_4 components: (1 - 4z)^3.
    Overlap subgraph on {14..19} is evaluated by exact independent-set enumeration.
    """
    ov_adj = [0] * 6
    ov_blocks = [[0, 1, 2, 3], [2, 3, 4, 5]]
    for blk in ov_blocks:
        for u in blk:
            for v in blk:
                if u != v:
                    ov_adj[u] = ov_adj[u] | (1 << v)
    i_cnt = [0] * 7
    for mask in range(1 << 6):
        ok = True
        sz = 0
        for u in range(6):
            if (mask >> u) & 1:
                sz = sz + 1
                if (ov_adj[u] & mask) != 0:
                    ok = False
                    break
        if ok:
            i_cnt[sz] = i_cnt[sz] + 1
    ov_num = 0
    for s in range(3):
        sign = 1 if (s & 1) == 0 else -1
        ov_num = ov_num + sign * i_cnt[s] * (denom ** (2 - s))
    return ((denom - 1) ** 2) * (denom ** 3) - (denom ** 3) + ((denom - 4) ** 3) * ov_num - (denom ** 5)


def run_suite():
    h = fnv1a_init()
    lines = []

    # =========================================================================
    # SUITE A: Exact Finite Cut-Deletion Strictly Beating Gubarev (Zero Floats!)
    # =========================================================================
    # Each case certifies:
    #   Theta(K_{r_core1, q-r_core1}) < Theta_BBBC_lo < Theta(q,k,t) < theta_sep < Theta_Gubarev! (leftmost is bipartite proxy)
    suite_a = [
        # (name, q, k, t, d0, theta_core1_hi, theta_bbbc_lo, theta_sep)
        ("A1_q1e6_k4",  1000000,   4,    2000000,   1750,  103000,  105400,  109000),
        ("A2_q1e6_k6",  1000000,   6,    2000000,   2770,  109000,  114200,  119800),
        ("A3_q1e7_k4", 10000000,   4,   50000000,   7500,  910000,  930400,  955000),
        ("A4_q1e7_k6", 10000000,   6,   50000000,  12800,  955000,  999100, 1035000),
        ("A5_q1e8_k4", 100000000,  4, 1000000000,  32100, 8050000, 8177800, 8350000),
        ("A6_q1e8_k6", 100000000,  6, 1000000000,  51000, 8350000, 8700000, 8950000),
    ]
    for name, q, k, t, d0, th_c1_hi, th_bbbc_lo, th_sep in suite_a:
        r_c1 = bbbc_max_r(q, k, t, 1)
        r_bb = bbbc_max_r(q, k, t, idiv(k, 2))
        check(r_bb > r_c1, name + " r_bbbc must exceed r_core1")
        # 1) Certify Theta(K_{r_c1, q-r_c1}) < th_c1_hi
        check(kr_poly_lower_at_inv_theta(q, r_c1, th_c1_hi) > 0, name + " core1 upper cert failed")
        # 2) Certify Theta(K_{r_bb, q-r_bb}) > th_bbbc_lo
        check(kr_poly_upper_at_inv_theta(q, r_bb, th_bbbc_lo) < 0, name + " BBBC lower cert failed")
        check(th_c1_hi < th_bbbc_lo, name + " strict BBBC > core1 gap")
        # 3) Certify Theorem 1 Cut-Deletion Upper Bound: Theta(q,k,t) < th_sep
        y_num, y_den = find_y_for_z(th_sep, d0)
        check(cut_deletion_cert_pass(q, k, t, d0, th_sep, y_num, y_den), name + " CutDel cert failed")
        # 4) Certify Gubarev Upper Bound > th_sep (so Theorem 1 STRICTLY beats Gubarev!)
        check(gubarev_poly_upper_at_inv_theta(q, k, t, th_sep) < 0, name + " Gubarev > th_sep failed")
        h = fnv1a_u64(h, r_c1)
        h = fnv1a_u64(h, r_bb)
        h = fnv1a_u64(h, th_sep)
        h = fnv1a_u64(h, y_num)
        lines.append(
            "SUITE_A " + name
            + " r_c1=" + str(r_c1) + " r_bb=" + str(r_bb)
            + " C1_LT=" + str(th_c1_hi) + " BBBC_GT=" + str(th_bbbc_lo)
            + " CUT_LT=" + str(th_sep) + " GUB_GT=" + str(th_sep)
        )

    # =========================================================================
    # SUITE B: Protein Alphabet q=20 (Bariffi-Cohen-Wachter-Zeh-Yaakobi Sec. I)
    # =========================================================================
    # Concrete construction verification at q=20, k=5, t=12:
    # BBBC: c=2, b=3 -> r=4 (s=2 blocks B0={0,1}, B1={2,3}; A={4..19} covered by 6 blocks of size 3)
    # 2 * 6 = 12 channels of size 5!
    q_prot = 20
    k_prot = 5
    t_prot = 12
    B_blocks = [[0, 1], [2, 3]]
    D_blocks = [
        [4, 5, 6], [7, 8, 9], [10, 11, 12],
        [13, 14, 15], [16, 17, 18], [17, 18, 19],
    ]
    channels = []
    for bb in B_blocks:
        for dd in D_blocks:
            ch = bb + dd
            check(len(ch) == k_prot, "prot channel size")
            channels.append(ch)
    check(len(channels) == t_prot, "prot channel count")
    # Build exact adjacency bitmasks on 20 vertices
    adj = [0] * q_prot
    for ch in channels:
        for u in ch:
            for v in ch:
                if u != v:
                    adj[u] = adj[u] | (1 << v)
    # Verify every core vertex {0,1,2,3} is adjacent to all 16 vertices in {4..19}
    noncore_mask = ((1 << 20) - 1) ^ 15
    for u in range(4):
        check((adj[u] & noncore_mask) == noncore_mask, "prot K_{4,16} containment")
    # Exact polynomial certificate: mu_{K_{4,16}}(1/12) < 0 < mu_{K_{2,18}}(1/12)
    check((11 ** 16) + (11 ** 4) * (12 ** 12) < (12 ** 16), "prot BBBC > 12")
    check((11 ** 18) + (11 ** 2) * (12 ** 16) > (12 ** 18), "prot core1 < 12")
    # Also exact independent-set count polynomial of the actual pairs graph G_prot on 20 vertices!
    # Every IS is either inside {0..3} (B0, B1 cliques -> (1-2z)^2) or inside {4..19} (5 disjoint 3-cliques + overlap)
    # Enumerate exact independent set counts i_s(G_prot) on {4..19} via exact DP over components:
    # {4,5,6}, {7,8,9}, {10,11,12}, {13,14,15} are four disjoint K_3 -> (1 - 3z)^4
    # {16,17,18,19} has edges {16,17},{16,18},{17,18},{17,19},{18,19} (only missing {16,19}!) -> 1 - 4z + z^2
    # Check exact sign of mu_{G_prot}(z) = (1 - 2z)^2 + (1 - 3z)^4 * (1 - 4z + z^2) - 1 at z = 1/13 and z = 1/14!
    # Multiply by 13^6:
    z13_num = ((13 - 2) ** 2) * (13 ** 4) + ((13 - 3) ** 4) * (13 * 13 - 4 * 13 + 1) - (13 ** 6)
    z14_num = ((14 - 2) ** 2) * (14 ** 4) + ((14 - 3) ** 4) * (14 * 14 - 4 * 14 + 1) - (14 ** 6)
    check(z13_num < 0 and z14_num > 0, "prot exact G_prot root bracket (13, 14)")
    # Completed 12-channel explicit core-one family (padded by {0,1,2,3,4}, {0,1,6,7,8}):
    # mu(z) = 1 - 20z + 124z^2 - 400z^3 + 576z^4 - 256z^5
    # Verify exact channel count, distinctness, and that padding adds only edge {0,1}.
    c1_res = [[2, 3, 4, 5], [6, 7, 8, 9], [10, 11, 12, 13], [14, 15, 16, 17], [16, 17, 18, 19]]
    c1_base = [[0] + blk for blk in c1_res] + [[1] + blk for blk in c1_res]
    c1_pad = [[0, 1, 2, 3, 4], [0, 1, 6, 7, 8]]
    c1_full = c1_base + c1_pad
    check(len(c1_full) == 12, "prot explicit core1 12 channels")
    c1_base_adj = [0] * 20
    for ch in c1_base:
        for u in ch:
            for v in ch:
                if u != v:
                    c1_base_adj[u] = c1_base_adj[u] | (1 << v)
    c1_full_adj = [0] * 20
    for ch in c1_full:
        for u in ch:
            for v in ch:
                if u != v:
                    c1_full_adj[u] = c1_full_adj[u] | (1 << v)
    for u in range(20):
        expected = c1_base_adj[u]
        if u == 0:
            expected = expected | (1 << 1)
        elif u == 1:
            expected = expected | (1 << 0)
        check(c1_full_adj[u] == expected, "prot explicit core1 padding adds only {0,1}")
    # mu(1/12) = -5/486 < 0 < 12133/371293 = mu(1/13); Bernstein coeffs on [0, 1/13] all > 0
    c1_12 = core1_explicit_mu_num(12)
    c1_13 = core1_explicit_mu_num(13)
    check(c1_12 * 486 == -5 * (12 ** 5), "prot explicit core1 mu(1/12) exact value")
    check(c1_13 * 371293 == 12133 * (13 ** 5), "prot explicit core1 mu(1/13) exact value")
    check(c1_12 < 0 and c1_13 > 0, "prot explicit core1 root bracket (12, 13)")
    # Degree-5 Bernstein coefficients on [0, 1/13]: all strictly positive => no root in [0, 1/13]
    b_nums = [1, 9, 387, 3063, 20089, 12133]
    b_dens = [1, 13, 845, 10985, 142805, 371293]
    c1_poly = [1, -20, 124, -400, 576, -256]
    comb5 = [1, 5, 10, 10, 5, 1]
    for j in range(6):
        # Compute scaled B_j * 13^j * comb(5,j) using exact integer arithmetic
        # B_j = sum_{i=0}^j (comb(j,i)/comb(5,i)) * a_i / 13^i
        # Multiply by 13^5 * 10 (lcm of comb5 is 10):
        num_scaled = 0
        c_ji = 1
        for i in range(j + 1):
            term = c_ji * idiv(10, comb5[i]) * c1_poly[i] * (13 ** (5 - i))
            num_scaled = num_scaled + term
            c_ji = idiv(c_ji * (j - i), i + 1)
        check(num_scaled > 0, "prot explicit core1 Bernstein coeff > 0")
        check(num_scaled * b_dens[j] == 10 * b_nums[j] * (13 ** 5), "prot explicit core1 Bernstein exact")
    h = fnv1a_u64(h, -z13_num)
    h = fnv1a_u64(h, z14_num)
    h = fnv1a_u64(h, -c1_12)
    h = fnv1a_u64(h, c1_13)
    lines.append("SUITE_B PROT_q20_k5_t12 PROXY_LT=12 CORE1_EXPLICIT_12_13=1 BBBC_KR_GT=12 EXACT_G_BRACKET=13_14")

    # =========================================================================
    # SUITE C: Exact Bipartite Cut Bound vs Core-1 & Gubarev Across k = 3..20
    # =========================================================================
    c_checked = 0
    for k in range(3, 21):
        c_opt = idiv(k, 2)
        cut_val = c_opt * (k - c_opt)
        check(cut_val == idiv(k * k, 4), "Suite C cut formula")
        gub_val = idiv(k * (k - 1), 2)
        check(gub_val > cut_val, "Suite C Gubarev > cut")
        check(3 * cut_val <= 2 * gub_val, "Suite C 3/2 ratio")
        if k >= 4:
            check(cut_val > k - 1, "Suite C BBBC > core1")
        for a in range(k + 1):
            check(a * (k - a) <= cut_val, "Suite C optimality")
        c_checked = c_checked + 1
        h = fnv1a_u64(h, cut_val)
        h = fnv1a_u64(h, gub_val)
    lines.append("SUITE_C K_SWEEP_3_20 COUNT=" + str(c_checked) + " ALL_OK=1")

    lines.append("SUMMARY A=6 B=1 C=" + str(c_checked))
    lines.append("TOTAL_FNV1A_64=" + format(h, "016x"))
    return lines


def run_negative_tests():
    # NEG1: Tampered claim that Cut-Deletion certifies Theta < 105400 at A1 (FALSE! BBBC achieves > 105400!)
    y1, yd1 = find_y_for_z(105400, 1750)
    neg1_caught = not cut_deletion_cert_pass(1000000, 4, 2000000, 1750, 105400, y1, yd1)

    # NEG2: Tampered claim that Gubarev bound at A6 is below 895000 (FALSE! Gubarev > 908000!)
    neg2_caught = gubarev_poly_upper_at_inv_theta(100000000, 6, 1000000000, 8950000) < 0

    # NEG3: Tampered claim that core-1 proxy at q=20, k=5, t=12 exceeds 12 (FALSE! K_{2,18} < 12!)
    neg3_caught = kr_poly_lower_at_inv_theta(20, 2, 12) > 0

    # NEG4: Tampered claim that completed 12-channel core-1 family has Theta > 13 (FALSE! mu(1/13) > 0!)
    neg4_caught = core1_explicit_mu_num(13) > 0

    sys.stdout.write(
        "NEGATIVE_CONTROL NEG1=" + ("1" if neg1_caught else "0")
        + " NEG2=" + ("1" if neg2_caught else "0")
        + " NEG3=" + ("1" if neg3_caught else "0")
        + " NEG4=" + ("1" if neg4_caught else "0") + "\n"
    )
    if neg1_caught and neg2_caught and neg3_caught and neg4_caught:
        sys.exit(1)
    sys.exit(2)


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        for ln in run_suite():
            sys.stdout.write(ln + "\n")
        return
    if len(args) == 1 and args[0] == "--negative":
        run_negative_tests()
        return
    sys.stderr.write("ERROR: unknown arguments\n")
    sys.exit(2)


if __name__ == "__main__":
    main()
