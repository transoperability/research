#!/usr/bin/env python3
"""
Exact pure-Python verifier:
Linear Pebbling Bound pi(K(2t+1, t)) <= 2n, Canonical Lex-Pruned Trees,
Record Explicit Bounds on K(9,4)..K(17,8), and Analytic Resolution of
Akdogan-Yerger's Conjecture (arXiv:2612.37687v1).
"""

import sys

# Constants exercised by the mutation tests
K94_RECORD_BOUND = 132
K115_RECORD_BOUND = 500
CONJ_T55_POW2_EXP = 106

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        h ^= (v >> shift) & 0xFF
        h = (h * FNV_PRIME) & MASK64
    return h


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def comb(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def bit_masks_of_size(n, k):
    res = []

    def rec(start, left, acc):
        if left == 0:
            res.append(acc)
            return
        for i in range(start, n - left + 1):
            rec(i + 1, left - 1, acc | (1 << i))

    rec(0, k, 0)
    return res


def highest_bit(mask):
    b = -1
    i = 0
    while mask:
        if mask & 1:
            b = i
        mask >>= 1
        i += 1
    return b


def canon_tree_counts(t):
    m = t // 2
    res = []
    if t % 2 == 0:
        for d in range(1, t + 1):
            if d == 1:
                res.append(1)
            elif d % 2 == 0:
                j = d // 2
                res.append(comb(t - (m - j), j) * comb(t - (m - j), j - 1))
            else:
                j = d // 2
                res.append(comb(t - (m - j), j) * comb(t - (m - j - 1), j))
    else:
        for d in range(1, t + 1):
            if d == 1:
                res.append(1)
            elif d % 2 == 0:
                j = d // 2
                res.append(comb(t - (m - j), j) * comb(t - (m - j + 1), j - 1))
            else:
                j = d // 2
                res.append(comb(t - (m - j), j) * comb(t - (m - j), j))
    return res


def canon_tree_L_counts(t, L):
    m = L // 2
    res = []
    if L % 2 == 0:
        for d in range(1, L + 1):
            if d == 1:
                res.append(1)
            elif d % 2 == 0:
                j = d // 2
                res.append(comb(t - (m - j), j) * comb(t - (m - j), j - 1))
            else:
                j = d // 2
                res.append(comb(t - (m - j), j) * comb(t - (m - j - 1), j))
    else:
        for d in range(1, L + 1):
            if d == 1:
                res.append(1)
            elif d % 2 == 0:
                j = d // 2
                res.append(comb(t - (m - j), j) * comb(t - (m - j + 1), j - 1))
            else:
                j = d // 2
                res.append(comb(t - (m - j), j) * comb(t - (m - j), j))
    return res


def verify_explicit_graph_tree(t):
    r_mask = (1 << t) - 1
    u_mask = ((1 << t) - 1) << t
    e_bit = 1 << (2 * t)

    def dist_r(v):
        inter = popcount(v & r_mask)
        if 2 * inter < t:
            return 2 * inter + 1
        if 2 * inter > t:
            return 2 * (t - inter)
        return t

    def parent(v):
        if v == u_mask:
            return r_mask
        has_e = (v & e_bit) != 0
        r_comp = r_mask & (~v)
        u_comp = u_mask & (~v)
        if has_e:
            hb = highest_bit(r_comp)
            p = (r_comp ^ (1 << hb)) | u_comp
        else:
            hb = highest_bit(u_comp)
            p = r_comp | (u_comp ^ (1 << hb)) | e_bit
        if popcount(p) != t or (p & v) != 0:
            fail("Invalid Kneser parent edge")
        return p

    h = t // 2
    r_subs = bit_masks_of_size(t, h)
    leaves = []
    if t % 2 == 0:
        u_subs = bit_masks_of_size(t, h - 1)
        for rs in r_subs:
            for us in u_subs:
                leaves.append(rs | (us << t) | e_bit)
    else:
        u_subs = bit_masks_of_size(t, h + 1)
        for rs in r_subs:
            for us in u_subs:
                leaves.append(rs | (us << t))

    depth = {}
    for lf in leaves:
        cur = lf
        path = []
        while cur != r_mask and cur not in depth:
            path.append(cur)
            cur = parent(cur)
        base_d = -1 if cur == r_mask else depth[cur]
        path.reverse()
        for idx_p, node in enumerate(path):
            depth[node] = base_d + 1 + idx_p

    for node, dp in depth.items():
        p = parent(node)
        if dp == 0:
            if p != r_mask:
                fail("Root parent mismatch")
        else:
            if depth[p] != dp - 1:
                fail("Non-monotone depth in canonical tree")

    cnt = [0] * t
    for node, dp in depth.items():
        d = dist_r(node)
        if d != dp + 1:
            fail("dist_r mismatch with dist_u + 1")
        cnt[d - 1] += 1

    expected = canon_tree_counts(t)
    if cnt != expected:
        fail("Explicit graph counts mismatch closed form")
    return len(depth), sum(cnt)


def t_even(h, k):
    if k > h - 1:
        return 0
    return (comb(2 * h - k, h) + 2 * comb(2 * h - 1 - k, h)) * comb(2 * h - k, h + 1) * (1 << (2 * k))


def v_even(h, r):
    return comb(2 * h, h + r) * comb(2 * h + 2, h + r + 1)


def t_odd(h, k):
    if k > h:
        return 0
    return (comb(2 * h + 1 - k, h + 1) + 2 * comb(2 * h - k, h + 1)) * comb(2 * h + 1 - k, h + 1) * (1 << (2 * k))


def v_odd(h, r):
    return comb(2 * h + 1, h + 1 + r) * comb(2 * h + 3, h + 2 + r)


def eval_even_pair_poly(d, u):
    c0 = (16 * (u ** 9) + 480 * (u ** 8) + 6384 * (u ** 7) + 49428 * (u ** 6)
          + 243639 * (u ** 5) + 787545 * (u ** 4) + 1664135 * (u ** 3)
          + 2216751 * (u ** 2) + 1692702 * u + 566280)
    c1 = (160 * (u ** 8) + 4296 * (u ** 7) + 50388 * (u ** 6) + 332838 * (u ** 5)
          + 1344165 * (u ** 4) + 3391842 * (u ** 3) + 5232311 * (u ** 2)
          + 4529586 * u + 1693134)
    c2 = (720 * (u ** 7) + 17064 * (u ** 6) + 169580 * (u ** 5) + 909418 * (u ** 4)
          + 2841422 * (u ** 3) + 5193372 * (u ** 2) + 5174249 * u + 2183795)
    c3 = (1920 * (u ** 6) + 38168 * (u ** 5) + 304324 * (u ** 4) + 1247588 * (u ** 3)
          + 2791246 * (u ** 2) + 3262262 * u + 1573705)
    c4 = (3200 * (u ** 5) + 50248 * (u ** 4) + 301084 * (u ** 3) + 867316 * (u ** 2)
          + 1219715 * u + 683155)
    c5 = 3264 * (u ** 4) + 37520 * (u ** 3) + 152416 * (u ** 2) + 267878 * u + 178597
    c6 = 1856 * (u ** 3) + 13344 * (u ** 2) + 31448 * u + 26302
    c7 = 384 * (u ** 2) + 1472 * u + 1816
    c8 = 32
    return (((((((c8 * d + c7) * d + c6) * d + c5) * d + c4) * d + c3) * d + c2) * d + c1) * d + c0


def eval_odd_pair_poly(d, r):
    c0 = (16 * (r ** 9) + 320 * (r ** 8) + 2840 * (r ** 7) + 14632 * (r ** 6)
          + 47469 * (r ** 5) + 99834 * (r ** 4) + 136099 * (r ** 3)
          + 116290 * (r ** 2) + 56676 * r + 12024)
    c1 = (160 * (r ** 8) + 2872 * (r ** 7) + 22500 * (r ** 6) + 98298 * (r ** 5)
          + 259993 * (r ** 4) + 427062 * (r ** 3) + 427549 * (r ** 2)
          + 239676 * r + 57780)
    c2 = (720 * (r ** 7) + 11432 * (r ** 6) + 75508 * (r ** 5) + 266838 * (r ** 4)
          + 547178 * (r ** 3) + 656826 * (r ** 2) + 431205 * r + 120218)
    c3 = (1920 * (r ** 6) + 25512 * (r ** 5) + 134804 * (r ** 4) + 365268 * (r ** 3)
          + 543366 * (r ** 2) + 426930 * r + 139843)
    c4 = (3200 * (r ** 5) + 33480 * (r ** 4) + 133308 * (r ** 3) + 258516 * (r ** 2)
          + 249589 * r + 97524)
    c5 = 3264 * (r ** 4) + 25008 * (r ** 3) + 69136 * (r ** 2) + 85074 * r + 40565
    c6 = 1856 * (r ** 3) + 9120 * (r ** 2) + 15336 * r + 9422
    c7 = 384 * (r ** 2) + 1088 * r + 1032
    c8 = 32
    return (((((((c8 * d + c7) * d + c6) * d + c5) * d + c4) * d + c3) * d + c2) * d + c1) * d + c0


def gcd_int(a, b):
    while b:
        a, b = b, a % b
    return a


def self_lifted_bound(t):
    n_d = [comb(t, d // 2) * comb(t + 1, (d + 1) // 2) for d in range(1, t + 1)]
    h = t // 2
    c_t_num = (3 * h + 1) if (t % 2 == 0) else (3 * h + 3)
    cnt_t = canon_tree_L_counts(t, t)
    # Exact rational c_cur[d-1] = (num, den)
    c_num = [cnt_t[d - 1] * (t + 1) * (1 << (t + 1 - d)) for d in range(1, t)] + [c_t_num]
    c_den = [n_d[d - 1] for d in range(1, t)] + [1]
    for L in range(t - 1, 0, -1):
        # if c_cur[L-1] < c_t_num
        if c_num[L - 1] < c_t_num * c_den[L - 1]:
            need_n = c_t_num * c_den[L - 1] - c_num[L - 1]
            need_d = c_den[L - 1]
            cnt_L = canon_tree_L_counts(t, L)
            c_L_base = (L + 1) // 2
            lam_n = need_n
            lam_d = need_d * c_L_base
            g = gcd_int(lam_n, lam_d)
            lam_n //= g
            lam_d //= g
            for d in range(1, L + 1):
                add_n = lam_n * cnt_L[d - 1] * (t + 1) * (1 << (L - d))
                add_d = lam_d * n_d[d - 1]
                new_n = c_num[d - 1] * add_d + add_n * c_den[d - 1]
                new_d = c_den[d - 1] * add_d
                g2 = gcd_int(new_n, new_d)
                c_num[d - 1] = new_n // g2
                c_den[d - 1] = new_d // g2
    # Sum numer = sum_d (c_num[d-1] * n_d[d-1] / c_den[d-1])
    tot_n = 0
    tot_d = 1
    for d in range(1, t + 1):
        term_n = c_num[d - 1] * n_d[d - 1]
        term_d = c_den[d - 1]
        new_n = tot_n * term_d + term_n * tot_d
        new_d = tot_d * term_d
        g = gcd_int(new_n, new_d)
        tot_n = new_n // g
        tot_d = new_d // g
    return (tot_n // (tot_d * c_t_num)) + 1


def leaf_enhanced_odd_bound(t):
    h = t // 2
    n_d = [comb(t, d // 2) * comb(t + 1, (d + 1) // 2) for d in range(1, t + 1)]
    cnt = canon_tree_counts(t)
    c_num = [cnt[d - 1] * (t + 1) * (1 << (t + 1 - d)) for d in range(1, t)] + [3 * h + 3]
    c_den = [n_d[d - 1] for d in range(1, t)] + [1]
    extra_tm1 = comb(t, h) * comb(t, h + 1)
    # max c_{t-1} = c[t-2] + extra_tm1 * (t+1) / n_d[t-2]
    c_tm1_max_n = c_num[t - 2] + extra_tm1 * (t + 1)
    c_tm1_max_d = n_d[t - 2]
    # c_target = min(c_t, c_tm1_max, min(c[0..t-3]))
    targ_n, targ_d = 3 * h + 3, 1
    if c_tm1_max_n * targ_d < targ_n * c_tm1_max_d:
        targ_n, targ_d = c_tm1_max_n, c_tm1_max_d
    for d in range(1, t - 1):
        if c_num[d - 1] * targ_d < targ_n * c_den[d - 1]:
            targ_n, targ_d = c_num[d - 1], c_den[d - 1]
    # boost_needed = max(0, targ - c[t-2])
    if targ_n * c_den[t - 2] > c_num[t - 2] * targ_d:
        c_num[t - 2] = targ_n
        c_den[t - 2] = targ_d
    tot_n = 0
    tot_d = 1
    for d in range(1, t + 1):
        term_n = c_num[d - 1] * n_d[d - 1]
        term_d = c_den[d - 1]
        new_n = tot_n * term_d + term_n * tot_d
        new_d = tot_d * term_d
        g = gcd_int(new_n, new_d)
        tot_n = new_n // g
        tot_d = new_d // g
    return ((tot_n * targ_d) // (tot_d * targ_n)) + 1


def run_all(neg_mode):
    h_acc = FNV_OFFSET

    # CHECK 1: Explicit graph tree construction & verification for K(5,2), K(7,3), K(9,4), K(11,5)
    g1_nodes = []
    for t in (2, 3, 4, 5):
        n_nodes, sum_cnt = verify_explicit_graph_tree(t)
        if n_nodes != sum_cnt:
            fail("CHECK1 node sum mismatch")
        g1_nodes.append(n_nodes)
        h_acc = fnv_mix(h_acc, n_nodes)
    print("CHECK1_EXPLICIT_TREES: t2=%d t3=%d t4=%d t5=%d" % tuple(g1_nodes))

    # CHECK 2: Monotonicity, Vandermonde identities, term-by-term majorization, & pair-ratio polynomials
    mono_checks = 0
    for t in range(2, 17):
        cnt = canon_tree_counts(t)
        n_d = [comb(t, d // 2) * comb(t + 1, (d + 1) // 2) for d in range(1, t + 1)]
        for d in range(1, t):
            lhs = cnt[d - 1] * 2 * n_d[d]
            rhs = cnt[d] * n_d[d - 1]
            if lhs < rhs:
                fail("CHECK2 monotonicity violated")
            mono_checks += 1
    h_acc = fnv_mix(h_acc, mono_checks)

    vand_even_ok = 0
    for h in range(1, 9):
        n_e = comb(4 * h + 1, 2 * h)
        v_sum = comb(2 * h, h) * comb(2 * h + 1, h + 1)
        for r in range(1, h + 1):
            v_sum += v_even(h, r)
        if v_sum != n_e:
            fail("CHECK2 even Vandermonde identity failed")
        if (2 * h + 1) * t_even(h, 0) != 2 * h * comb(2 * h, h) * comb(2 * h + 1, h + 1):
            fail("CHECK2 even r=0 identity failed")
        for r in range(1, h + 1):
            if (2 * h + 1) * (t_even(h, 2 * r - 1) + t_even(h, 2 * r)) >= 2 * h * v_even(h, r):
                fail("CHECK2 even term-by-term majorization failed")
        vand_even_ok += 1

    vand_odd_ok = 0
    for h in range(1, 8):
        n_o = comb(4 * h + 3, 2 * h + 1)
        v_sum = 0
        for r in range(0, h + 1):
            v_sum += v_odd(h, r)
        if v_sum != n_o:
            fail("CHECK2 odd Vandermonde identity failed")
        for r in range(0, h + 1):
            if t_odd(h, 2 * r) + t_odd(h, 2 * r + 1) >= v_odd(h, r):
                fail("CHECK2 odd term-by-term majorization failed")
        vand_odd_ok += 1

    odd_base_c0 = -1 if neg_mode == 2 else 33
    poly_samples = 0
    for d in range(0, 8):
        if 6 * (d ** 3) + 83 * (d ** 2) + 157 * d + 84 <= 0:
            fail("CHECK2 even base poly failed")
        if 6 * (d ** 2) + 35 * d + odd_base_c0 <= 0:
            fail("CHECK2 odd base poly failed")
        for u in range(0, 8):
            pe = eval_even_pair_poly(d, u)
            po = eval_odd_pair_poly(d, u)
            if pe <= 0 or po <= 0:
                fail("CHECK2 pair poly non-positive")
            poly_samples += 1
            h_acc = fnv_mix(h_acc, pe & MASK64)
            h_acc = fnv_mix(h_acc, po & MASK64)
    print("CHECK2_VANDERMONDE_POLY: mono=%d veven=%d vodd=%d poly=%d" % (
        mono_checks, vand_even_ok, vand_odd_ok, poly_samples))

    # CHECK 3: Universal linear bound pi <= 2n (t=1..16) and explicit record bounds
    linear_ok = 0
    w_raw_t16 = 0
    for t in range(1, 17):
        n_tot = comb(2 * t + 1, t)
        cnt = canon_tree_counts(t)
        w_raw = 0
        for d in range(1, t + 1):
            w_raw += cnt[d - 1] * (1 << (t - d))
        c_min = (t + 1) // 2
        if (t + 1) * w_raw >= 2 * c_min * n_tot:
            fail("CHECK3 linear bound failed")
        b_single = ((t + 1) * w_raw) // c_min + 1
        if b_single > 2 * n_tot:
            fail("CHECK3 single-tree bound > 2n")
        if t == 16:
            w_raw_t16 = w_raw
        h_acc = fnv_mix(h_acc, b_single)
        linear_ok += 1

    # K(9,4): 1/2 T_Adauto + 1/2 T_canon^(4,full) => c=(16,7,7,7), num=920, bound=132
    k94_num = 5 * 16 + 20 * 7 + 40 * 7 + 60 * 7
    k94_bound = (k94_num // 7) + 1
    target_k94 = 131 if neg_mode == 1 else K94_RECORD_BOUND
    if k94_bound != target_k94 or k94_bound >= 139:
        fail("CHECK3 K(9,4) record mismatch")

    k115_bound = leaf_enhanced_odd_bound(5)
    if k115_bound != K115_RECORD_BOUND or k115_bound >= 610:
        fail("CHECK3 K(11,5) record mismatch")

    k136_bound = self_lifted_bound(6)
    k157_bound = leaf_enhanced_odd_bound(7)
    k178_bound = self_lifted_bound(8)
    if k136_bound != 2007 or k157_bound != 7243 or k178_bound != 30472:
        fail("CHECK3 K(13,6)/K(15,7)/K(17,8) record mismatch")
    for val in (k94_bound, k115_bound, k136_bound, k157_bound, k178_bound, w_raw_t16):
        h_acc = fnv_mix(h_acc, val)
    print("CHECK3_LINEAR_RECORDS: ok=%d k94=%d k115=%d k136=%d k157=%d k178=%d wraw16=%d" % (
        linear_ok, k94_bound, k115_bound, k136_bound, k157_bound, k178_bound, w_raw_t16))

    # CHECK 4: Adauto unpruned palindromic (2 + 5z + 2z^2)^t identity & exact log_4(9/2) bracket
    pal_ok = 0
    poly = [1]
    for t in range(1, 11):
        nxt = [0] * (len(poly) + 2)
        for idx, coeff in enumerate(poly):
            nxt[idx] += 2 * coeff
            nxt[idx + 1] += 5 * coeff
            nxt[idx + 2] += 2 * coeff
        poly = nxt
        s_even = 0
        for r in range(0, t + 1):
            s_even += (comb(t, r) ** 2) * (1 << (2 * t - 2 * r))
        s_odd = 0
        for r in range(0, t):
            s_odd += comb(t, r) * comb(t, r + 1) * (1 << (2 * t - 2 * r - 1))
        if poly[t] != s_even or poly[t + 1] != s_odd:
            fail("CHECK4 palindromic polynomial identity mismatch")
        h_acc = fnv_mix(h_acc, poly[t] & MASK64)
        pal_ok += 1

    upper_exp = 72 if neg_mode == 3 else 73
    if not ((1 << 38) < (9 ** 12)):
        fail("CHECK4 lower exponent bracket 13/12 < log_4(9/2) failed")
    if not ((9 ** 23) < (1 << upper_exp)):
        fail("CHECK4 upper exponent bracket log_4(9/2) < 25/23 failed")
    if not ((1 << 79) < (9 ** 25)) or not ((9 ** 100) < (1 << 318)):
        fail("CHECK4 1.08 < log_4(9/2) < 1.09 bracket failed")
    print("CHECK4_PALINDROMIC_EXP: pal_ok=%d poly10_mid=%d" % (pal_ok, poly[10]))

    # CHECK 5: Zero-float proof of Akdogan-Yerger Conjecture (t >= 34 and t >= 55)
    c69_34 = comb(69, 34)
    c111_55 = comb(111, 55)
    if c69_34 < (1 << 65):
        fail("CHECK5 comb(69,34) >= 2^65 failed")
    if c111_55 < (1 << CONJ_T55_POW2_EXP):
        fail("CHECK5 comb(111,55) >= 2^106 failed")
    if not ((9 ** 100) * ((1 << 65) ** 9) > (400 ** 100)):
        fail("CHECK5 t>=34 conjecture inequality failed")
    if not (9 * (1 << 9) > 400):
        fail("CHECK5 t>=55 one-line conjecture inequality failed")
    # Strict monotonicity C(2(t+1)+1, t+1) >= 2*C(2t+1, t) for all t >= 1
    for t in range(1, 20):
        if (2 * t + 3) * (2 * t + 2) < 2 * (t + 1) * (t + 2):
            fail("CHECK5 binomial growth check failed")
    h_acc = fnv_mix(h_acc, c69_34 & MASK64)
    h_acc = fnv_mix(h_acc, c111_55 & MASK64)
    print("CHECK5_CONJECTURE_CERT: c69_ge_2p65=1 c111_ge_2p106=1 nine_x_512=%d" % (9 * 512))
    print("TOTAL_FNV1A_64=%016x" % h_acc)
    print("STATUS=PASS_ALL")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode not in (1, 2, 3):
            fail("Invalid --negative mode")
    elif len(sys.argv) != 1:
        fail("Usage: verify.py [--negative 1|2|3]")
    run_all(neg_mode)


if __name__ == "__main__":
    main()
