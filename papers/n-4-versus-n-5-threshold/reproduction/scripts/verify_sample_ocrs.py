# Integer replay for single-sample single-item online contention resolution (arXiv:2611.08673).
# Suite 1: n <= 3 and n = 4 schemes (arrival order known).
# Suite 2: n = 4 threshold dual; n = 5 dual for acceptance sets fixed in advance only.
#   The n = 5 bound for all online policies is in check_independent_ocrs.py (part D).
# Suite 3: general-n upper bounds.  Suite 4: threshold-deficit lemma (sampled points).
# Suite 5: lower-bound function on a 50 x 50 x 20 grid only; the continuous region is part G there.
# Suite 6: uniform and unequal instances for Algorithm 3.

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_u64(h, x):
    v = x & MASK64
    for _ in range(8):
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v >>= 8
    return h


def cdiv(a, b):
    return a // b


def trunc_div(a, b):
    if a >= 0:
        return a // b
    return -((-a) // b)


def ex_neg_bounds(x_num, scale):
    s_lo = scale
    s_hi = scale
    t_lo = scale
    t_hi = scale
    for k in range(1, 19):
        den = k * scale
        nt_lo = (t_lo * x_num) // den
        nt_hi = (t_hi * x_num + den - 1) // den
        t_lo = nt_lo
        t_hi = nt_hi
        if k % 2 == 1:
            s_lo -= t_hi
            s_hi -= t_lo
        else:
            s_lo += t_lo
            s_hi += t_hi
    rem_hi = (t_hi * x_num + 19 * scale - 1) // (19 * scale)
    s_lo -= rem_hi
    if s_lo < 0:
        s_lo = 0
    return s_lo, s_hi


def neg_ln_one_minus_hi(x_num, scale):
    tot_hi = 0
    pow_hi = scale
    for j in range(30):
        tot_hi += (pow_hi + j + 1) // (j + 2)
        pow_hi = (pow_hi * x_num + scale - 1) // scale
    tail_den = 32 * (scale - x_num)
    tot_hi += (pow_hi * scale + tail_den - 1) // tail_den
    return tot_hi


def ipow_scaled_bounds(num, den, exp_n, scale):
    lo = scale
    hi = scale
    for _ in range(exp_n):
        lo = (lo * num) // den
        hi = (hi * num + den - 1) // den
    return lo, hi


def n4_direct_eval(D, p1, p2, p3, corrupt_flag):
    w000_0111 = 0 if corrupt_flag else 1
    policy = [
        [(12, 2), (14, w000_0111), (15, 5)],
        [(14, 4), (15, 4)],
        [(12, 4), (15, 4)],
        [(12, 2), (14, 3), (15, 3)],
        [(8, 4), (15, 4)],
        [(8, 2), (10, 2), (14, 1), (15, 3)],
        [(8, 4), (13, 2), (14, 1), (15, 1)],
        [(8, 4), (10, 2), (13, 2)],
    ]
    ps = [p1, p2, p3]
    out = [0, 0, 0, 0]
    for s_mask in range(8):
        prS = 1
        for j in range(3):
            if (s_mask >> j) & 1:
                prS *= ps[j]
            else:
                prS *= (D - ps[j])
        for d_mask, wt in policy[s_mask]:
            reach = 1
            for i in range(4):
                if (d_mask >> i) & 1:
                    out[i] += prS * wt * reach
                    if i < 3:
                        reach *= (D - ps[i])
                else:
                    if i < 3:
                        reach *= D
    return out[0], out[1], out[2], out[3]


def run_all(neg_mode):
    passed = 0
    total = 0
    h = FNV_OFFSET

    def check(tid, cond, wit):
        nonlocal passed, total, h
        total += 1
        ok = 1 if cond else 0
        passed += ok
        h = fnv_u64(h, wit)
        h = fnv_u64(h, ok)
        tag = "PASS" if ok else "FAIL"
        print("TEST %s %s wit=%d" % (tid, tag, wit))

    row_sums = [2 + (0 if neg_mode == 1 else 1) + 5, 4 + 4, 4 + 4, 2 + 3 + 3,
                4 + 4, 2 + 2 + 1 + 3, 4 + 2 + 1 + 1, 4 + 2 + 2]
    all_8 = 1
    tot_r = 0
    for rs in row_sums:
        tot_r += rs
        if rs != 8:
            all_8 = 0
    check("1.1", all_8 == 1 and tot_r == 64, tot_r)

    D3 = 20
    n3_ok = 1
    n3_cnt = 0
    n3_min_margin = 1000000000
    for p1 in range(D3 + 1):
        for p2 in range(D3 - p1 + 1):
            n3_cnt += 1
            t0 = 2 * D3 - p1 - p2
            m1 = D3 * t0 - D3 * D3
            m2 = t0 * (D3 - p1) + p1 * D3 - D3 * D3
            m3 = t0 * (D3 - p1) * (D3 - p2) + p1 * D3 * (D3 - p2) + p2 * D3 * D3 - D3 * D3 * D3
            if m1 < 0 or m2 < 0 or m3 < 0:
                n3_ok = 0
            if m3 < n3_min_margin:
                n3_min_margin = m3
    check("1.2", n3_ok == 1 and n3_cnt == 231 and n3_min_margin == 0, n3_cnt * 1000 + n3_min_margin)

    c3_u = 4 * 2 * 2 + 1 * 3 * 2 + 1 * 3 * 3
    check("1.3", c3_u == 31 and 2 * c3_u > 54, c3_u)

    D4 = 12
    c_id_ok = [1, 1, 1, 1]
    c_ge_ok = [1, 1, 1, 1]
    c_hyp_eq = [1, 1, 1, 1]
    c_acc_sum = [0, 0, 0, 0]
    cnt4 = 0
    hyp4 = 0
    for p1 in range(D4 + 1):
        for p2 in range(D4 - p1 + 1):
            for p3 in range(D4 - p1 - p2 + 1):
                cnt4 += 1
                s = D4 - p1 - p2 - p3
                if s == 0:
                    hyp4 += 1
                v1, v2, v3, v4 = n4_direct_eval(D4, p1, p2, p3, neg_mode == 1)
                h1 = 4 * D4 * D4 * D4
                h2 = h1 * D4
                h3 = h2 * D4
                h4 = h3 * D4
                e1 = h1 + D4 * D4 * s
                e2 = h2 + D4 * D4 * (2 * D4 - p1) * s
                fac = (D4 - p1) * (D4 - p2) + 3 * D4 * D4 - D4 * p2
                e3 = h3 + D4 * D4 * s * fac
                e4 = h4 + D4 * D4 * (D4 - p3) * s * fac
                vals = [v1, v2, v3, v4]
                exps = [e1, e2, e3, e4]
                halfs = [h1, h2, h3, h4]
                for idx in range(4):
                    if vals[idx] != exps[idx]:
                        c_id_ok[idx] = 0
                    if vals[idx] < halfs[idx]:
                        c_ge_ok[idx] = 0
                    if s == 0 and vals[idx] != halfs[idx]:
                        c_hyp_eq[idx] = 0
                    c_acc_sum[idx] += vals[idx] - halfs[idx]
    check("1.4", c_id_ok[0] == 1 and c_ge_ok[0] == 1 and c_hyp_eq[0] == 1 and cnt4 == 455, c_acc_sum[0])
    check("1.5", c_id_ok[1] == 1 and c_ge_ok[1] == 1 and c_hyp_eq[1] == 1, c_acc_sum[1])
    check("1.6", c_id_ok[2] == 1 and c_ge_ok[2] == 1 and c_hyp_eq[2] == 1, c_acc_sum[2])
    check("1.7", c_id_ok[3] == 1 and c_ge_ok[3] == 1 and c_hyp_eq[3] == 1 and hyp4 == 91, c_acc_sum[3])

    v1a, v2a, v3a, v4a = n4_direct_eval(10, 0, 0, 0, neg_mode == 1)
    check("1.8", v1a == 5000 and v2a == 60000 and v3a == 800000 and v4a == 8000000, v1a + v2a)
    v1b, v2b, v3b, v4b = n4_direct_eval(10, 4, 3, 3, neg_mode == 1)
    check("1.9", v1b == 4000 and v2b == 40000 and v3b == 400000 and v4b == 4000000, v3b + v4b)
    v1c, v2c, v3c, v4c = n4_direct_eval(10, 2, 5, 2, neg_mode == 1)
    check("1.10", v1c == 4100 and v2c == 41800 and v3c == 429000 and v4c == 4232000, v4c)

    inst4_num = [
        [1, 1, 0, 0],
        [1, 0, 1, 0],
        [0, 1, 1, 0],
        [1, 1, 1, 0],
    ]
    inst4_den = [2, 2, 2, 3]
    dual4 = [
        (0, 0, 50), (0, 1, 17), (0, 2, 33),
        (1, 0, 67), (1, 1, 33), (1, 3, 67),
        (2, 0, 67), (2, 2, 33), (2, 3, 67),
        (3, 1, 113), (3, 2, 113), (3, 3, 339),
    ]
    thresh_masks = [15, 14, 12, 8, 0]
    LCM4 = 46656
    w4_sum = 0
    for _, _, w in dual4:
        w4_sum += w
    d4_tot = 0
    d4_argmax_hash = 0
    for s_mask in range(8):
        best_s = -1
        best_d = -1
        for d_mask in thresh_masks:
            sc = 0
            for ip, el, w in dual4:
                if not ((d_mask >> el) & 1):
                    continue
                den = inst4_den[ip]
                val = LCM4
                for j in range(3):
                    pj = inst4_num[ip][j]
                    if (s_mask >> j) & 1:
                        val = (val // den) * pj
                    else:
                        val = (val // den) * (den - pj)
                if val == 0:
                    continue
                for j in range(el):
                    if (d_mask >> j) & 1:
                        pj = inst4_num[ip][j]
                        val = (val // den) * (den - pj)
                sc += w * val
            if sc > best_s:
                best_s = sc
                best_d = d_mask
        d4_tot += best_s
        d4_argmax_hash = d4_argmax_hash * 31 + best_d
    check("2.1", w4_sum == 999 and d4_tot == 23229720, d4_tot)
    check("2.2", 2 * d4_tot < LCM4 * w4_sum and d4_tot * 10000 < 4984 * LCM4 * w4_sum, LCM4 * w4_sum - 2 * d4_tot)
    d4_gen_tot = 0
    for s_mask in range(8):
        best_s = -1
        for d_mask in range(16):
            sc = 0
            for ip, el, w in dual4:
                if not ((d_mask >> el) & 1):
                    continue
                den = inst4_den[ip]
                val = LCM4
                for j in range(3):
                    pj = inst4_num[ip][j]
                    if (s_mask >> j) & 1:
                        val = (val // den) * pj
                    else:
                        val = (val // den) * (den - pj)
                if val == 0:
                    continue
                for j in range(el):
                    if (d_mask >> j) & 1:
                        pj = inst4_num[ip][j]
                        val = (val // den) * (den - pj)
                sc += w * val
            if sc > best_s:
                best_s = sc
        d4_gen_tot += best_s
    check("2.3", d4_gen_tot > d4_tot and 2 * d4_gen_tot >= LCM4 * w4_sum, d4_gen_tot - d4_tot)

    inst5_num = [
        [1, 1, 0, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 1, 1, 0],
        [1, 1, 0, 1, 0],
        [1, 0, 1, 1, 0],
        [0, 1, 1, 1, 0],
        [1, 2, 1, 0, 0],
        [1, 1, 2, 0, 0],
        [2, 1, 1, 1, 0],
        [1, 1, 2, 1, 0],
        [1, 1, 1, 2, 0],
        [3, 1, 1, 0, 0],
        [14, 3, 3, 0, 0],
    ]
    inst5_den = [2, 2, 2, 3, 3, 3, 4, 4, 5, 5, 5, 5, 20]
    dual5 = [
        (0, 0, 1887), (0, 1, 1791), (0, 2, 3620),
        (1, 1, 69), (1, 2, 125),
        (2, 0, 36), (2, 1, 108), (2, 2, 459),
        (3, 0, 226), (3, 1, 442), (3, 2, 1126),
        (4, 0, 772), (4, 1, 461), (4, 2, 1050),
        (5, 0, 551), (5, 2, 407), (5, 3, 147), (5, 4, 441),
        (6, 1, 415), (6, 3, 221),
        (7, 0, 611), (7, 1, 310), (7, 2, 2778),
        (8, 0, 1632), (8, 1, 155), (8, 3, 1026), (8, 4, 5129),
        (9, 0, 882), (9, 1, 1860), (9, 3, 2334), (9, 4, 11668),
        (10, 1, 223), (10, 3, 961), (10, 4, 2404),
        (11, 0, 1160), (11, 1, 111), (11, 3, 2066),
        (12, 1, 337),
    ]
    LCM5 = 291600000000
    w5_sum = 0
    for _, _, w in dual5:
        w5_sum += w
    check("2.4", len(dual5) == 38 and w5_sum == 50001, w5_sum)

    inst5_ok = 1
    for ip in range(13):
        s_ip = 0
        for j in range(5):
            s_ip += inst5_num[ip][j]
        if s_ip != inst5_den[ip]:
            inst5_ok = 0
    check("2.5", inst5_ok == 1, 13)

    d5_tot = 0
    d5_per_s = []
    d5_best_d = []
    d5_thresh_tot = 0
    thresh5 = [31, 30, 28, 24, 16, 0]
    for s_mask in range(16):
        best_s = -1
        best_d = -1
        best_th = -1
        for d_mask in range(32):
            sc = 0
            for ip, el, w in dual5:
                if not ((d_mask >> el) & 1):
                    continue
                den = inst5_den[ip]
                val = LCM5
                for j in range(4):
                    pj = inst5_num[ip][j]
                    if (s_mask >> j) & 1:
                        val = (val // den) * pj
                    else:
                        val = (val // den) * (den - pj)
                if val == 0:
                    continue
                for j in range(el):
                    if (d_mask >> j) & 1:
                        pj = inst5_num[ip][j]
                        val = (val // den) * (den - pj)
                sc += w * val
            if sc > best_s:
                best_s = sc
                best_d = d_mask
            if d_mask in thresh5 and sc > best_th:
                best_th = sc
        d5_tot += best_s
        d5_thresh_tot += best_th
        d5_per_s.append(best_s)
        d5_best_d.append(best_d)

    denom5_full = LCM5 * w5_sum
    check("2.6", d5_tot == 7287459895673001 and d5_tot % 81 == 0, d5_tot // 81)
    target_num_5 = 49900 if neg_mode == 2 else 50000
    r5_num = d5_tot // 81
    r5_den = (LCM5 // 81) * w5_sum
    check("2.7", 2 * r5_num < r5_den and r5_num * 1000 < target_num_5 * (r5_den // 100), r5_den - 2 * r5_num)
    check("2.8", r5_num * 1000 < 49982 * (r5_den // 100), r5_num // 1000000)
    check("2.9", d5_thresh_tot < d5_tot, (d5_tot - d5_thresh_tot) // 1000000)
    non_th_cnt = 0
    pos_cnt = 0
    for s_mask in range(16):
        if d5_per_s[s_mask] > 0:
            pos_cnt += 1
        if d5_best_d[s_mask] not in thresh5:
            non_th_cnt += 1
    check("2.10", pos_cnt == 16 and non_th_cnt > 0, non_th_cnt * 100 + pos_cnt)

    S8 = 100000000
    dln_num = 1 * (81 - 8) + 16 * 8
    dln_den = 2 * 16 * 8 + 1 * (12 + 135)
    check("3.1", dln_num == 201 and dln_den == 403, dln_num * 1000 + dln_den)

    e2_lo, e2_hi = ex_neg_bounds(2 * S8, S8)
    e06_lo, e06_hi = ex_neg_bounds(60000000, S8)
    check("3.2", e2_lo > 13533500 and e2_hi < 13533600 and e06_lo > 54881100 and e06_hi < 54881200, e2_lo)

    def ub_million_from_lo(E_lo8, p0_lo8, p1_lo8, q1_n, q1_d):
        E5 = E_lo8 // 1000
        p0_5 = p0_lo8 // 1000
        p1_5 = p1_lo8 // 1000
        S5 = 100000
        num = E5 * (q1_d * S5 - q1_n * p0_5) + q1_n * p0_5 * S5
        den = 2 * q1_n * p0_5 + E5 * (q1_n * p1_5 + S5 * (2 * q1_d - q1_n)) // S5
        E4 = E_lo8 // 10000
        p0_4 = p0_lo8 // 10000
        p1_4 = p1_lo8 // 10000
        S4 = 10000
        num4 = E4 * S4 * (q1_d * S4 - q1_n * p0_4) + q1_n * p0_4 * S4 * S4
        den4 = 2 * q1_n * p0_4 * S4 + E4 * (q1_n * p1_4 + S4 * (2 * q1_d - q1_n))
        return (100 * num4 + den4 - 1) // den4

    u_k3 = ub_million_from_lo(e2_lo, (8 * S8) // 27, (4 * S8) // 9, 1, 3)
    check("3.3", u_k3 < 498200 and u_k3 > 498000, u_k3)

    u_k5 = ub_million_from_lo(e2_lo, (1024 * S8) // 3125, (256 * S8) // 625, 1, 5)
    check("3.4", u_k5 < 497800 and u_k5 > 497600, u_k5)

    fin_params = [(10, 10, 496600), (20, 20, 496300), (30, 30, 496200), (40, 40, 496150)]
    for idx_f, (mf, rf, thr) in enumerate(fin_params):
        E_f_lo, _ = ipow_scaled_bounds(mf - 1, mf, 2 * mf, S8)
        b_num = 5 * rf - 3
        b_den = 5 * rf
        pr_lo, _ = ipow_scaled_bounds(b_num, b_den, rf, S8)
        prm1_lo, _ = ipow_scaled_bounds(b_num, b_den, rf - 1, S8)
        p0_f_lo = (3 * pr_lo) // 5
        p1_f_lo = (2 * pr_lo) // 5 + (9 * prm1_lo) // 25
        c_fin = ub_million_from_lo(E_f_lo, p0_f_lo, p1_f_lo, 2, 5)
        check("3.%d" % (5 + idx_f), c_fin < thr and c_fin > 495900, c_fin)

    p0_lim_lo = (3 * e06_lo) // 5
    p1_lim_lo = (19 * e06_lo) // 25
    c_lim_25 = ub_million_from_lo(e2_lo, p0_lim_lo, p1_lim_lo, 2, 5)
    check("3.9", c_lim_25 < 496000 and c_lim_25 < 495960 and c_lim_25 > 495900, c_lim_25)

    e608_lo, _ = ex_neg_bounds(60800000, S8)
    p0_opt_lo = (76 * e608_lo) // 125
    p1_opt_lo = (11901 * e608_lo) // 15625
    c_lim_opt = ub_million_from_lo(e2_lo, p0_opt_lo, p1_opt_lo, 49, 125)
    check("3.10", c_lim_opt < 495960 and c_lim_opt <= c_lim_25 + 10, c_lim_opt)

    phi_id_ok = 1
    phi_sum = 0
    for z in range(26):
        lhs = (0 if z <= 1 else (z - 1)) + 2
        rhs = (z + 1) + (1 if z == 0 else 0)
        if lhs != rhs:
            phi_id_ok = 0
        phi_sum += lhs
    check("4.1", phi_id_ok == 1 and phi_sum == 352, phi_sum)

    con_ok = 1
    con_min_gap = 1000000000
    for k in range(3, 41):
        gap = (k - 1) * (k - 1) * (k + 2) - k * (k + 1)
        if gap <= 0:
            con_ok = 0
        if gap < con_min_gap:
            con_min_gap = gap
    check("4.2", con_ok == 1 and con_min_gap == 8, con_min_gap)

    def check_a2345_fixed_r(rv):
        D = 10
        ok = 1
        mn = 1000000000000000000
        c2n = rv * (rv - 1)
        c3n = c2n * (rv - 2) if rv >= 3 else 0
        c4n = c3n * (rv - 3) if rv >= 4 else 0
        c5n = c4n * (rv - 4) if rv >= 5 else 0
        for qn in range(1, D + 1):
            t2 = 60 * (rv * rv - c2n) * rv * rv * qn * qn * D * D * D
            t3 = 30 * (rv * rv * rv - c3n) * rv * qn * qn * qn * D * D
            t4 = 9 * (rv * rv * rv * rv - c4n) * qn * qn * qn * qn * D
            val = (t2 - t3 + t4) * rv - 2 * (rv * rv * rv * rv * rv - c5n) * qn * qn * qn * qn * qn
            if val <= 0:
                ok = 0
            if val < mn:
                mn = val
        return ok, mn

    ok_r2, mn_r2 = check_a2345_fixed_r(2)
    check("4.3", ok_r2 == 1 and mn_r2 > 0, mn_r2)
    ok_r3, mn_r3 = check_a2345_fixed_r(3)
    check("4.4", ok_r3 == 1 and mn_r3 > 0, mn_r3)
    ok_r4, mn_r4 = check_a2345_fixed_r(4)
    check("4.5", ok_r4 == 1 and mn_r4 > 0, mn_r4)

    p_ok = 1
    p_min = 1000000000000000000
    Dq = 20
    Du = 100
    for ui in range(21):
        for qi in range(21):
            q1 = qi
            q2 = qi * qi
            q3 = q2 * qi
            u1 = ui
            u2 = ui * ui
            u3 = u2 * ui
            val = (48 * q3 * u3 - 100 * q3 * u2 * Du + 70 * q3 * u1 * Du * Du - 20 * q3 * Du * Du * Du
                   + 54 * q2 * Dq * u2 * Du - 99 * q2 * Dq * u1 * Du * Du + 54 * q2 * Dq * Du * Du * Du
                   + 60 * q1 * Dq * Dq * u1 * Du * Du - 90 * q1 * Dq * Dq * Du * Du * Du
                   + 60 * Dq * Dq * Dq * Du * Du * Du)
            if val <= 0:
                p_ok = 0
            if val < p_min:
                p_min = val
    check("4.6", p_ok == 1 and p_min > 0, p_min // 1000000)

    g3_ok = 1
    g3_min = 1000000000
    for qi in range(21):
        v = 105 * 8000 - 126 * 400 * qi + 70 * 20 * qi * qi - 25 * qi * qi * qi
        if v < 24 * 8000:
            g3_ok = 0
        if v < g3_min:
            g3_min = v
    check("4.7", g3_ok == 1 and g3_min == 24 * 8000, g3_min)

    e1_lo, e1_hi = ex_neg_bounds(S8, S8)
    phi1_lo = (3 * e1_lo) // 2 - S8 // 2
    phi1_hi = (3 * e1_hi + 1) // 2 - S8 // 2
    dln_c_lo = (S8 - e1_hi) // 12
    check("4.8", phi1_lo > 5181900 and phi1_hi < 5181930 and phi1_hi < dln_c_lo, phi1_hi)

    quad_ok = 1
    quad_min_slack = 1000000000
    for k in range(1, 21):
        qn = k * (S8 // 20)
        eq_lo, eq_hi = ex_neg_bounds(qn, S8)
        phi_q_hi = S8 // 2 - ((S8 - eq_hi) * S8) // qn + (eq_hi + 1) // 2
        rhs_lo = (phi1_lo * k * (20 + k)) // 800
        slack = rhs_lo - phi_q_hi
        if k < 20 and slack < 0:
            quad_ok = 0
        if k < 20 and slack < quad_min_slack:
            quad_min_slack = slack
    check("4.9", quad_ok == 1 and quad_min_slack > 0, quad_min_slack)

    gp1_hi = (19 * e1_hi + 3) // 4 - (7 * S8) // 4
    check("4.10", gp1_hi < 0 and gp1_hi > -300000, -gp1_hi)

    sw_ok = 1
    sw_cnt = 0
    for M, c in [(1, 0), (2, 1), (1, 1)]:
        for x in range(11):
            for y in range(x + 1):
                if x + y > 10:
                    continue
                sw_cnt += 1
                lhs = x * (y * (10 - y) * (10 * M - c * y)) - y * (x * (10 - x) * (10 * M - c * x))
                rhs = x * y * (x - y) * ((M + c) * 10 - c * (x + y))
                if lhs != rhs or lhs < 0:
                    sw_ok = 0
    check("5.1", sw_ok == 1 and sw_cnt == 108, sw_cnt)

    tl_ok = 1
    tl_sum = 0
    for a in range(21):
        for x in range(21 - a):
            diff = (20 * a + (20 - a) * x) - (20 - x) * (a + x)
            if diff != x * x:
                tl_ok = 0
            tl_sum += diff
    check("5.2", tl_ok == 1 and tl_sum == 16170, tl_sum)

    S7 = 10000000
    k05_hi = neg_ln_one_minus_hi(5000000, S7)
    check("5.3", k05_hi > 7725880 and k05_hi < 7726000, k05_hi)

    max_s1_ub = 0
    max_smix_ub = 0
    max_loss_alg3 = 0
    max_loss_d014 = 0
    phi1_7_hi = (phi1_hi + 9) // 10
    delta14 = 140000
    G = 50
    for ai in range(G + 1):
        a7 = ai * (S7 // G)
        for bi in range(G - ai + 1):
            b7 = bi * (S7 // G)
            s7 = a7 + b7
            if bi == 0:
                g0 = S7 - a7
                a2 = (a7 * a7) // S7
                s1_v = (a2 * g0) // S7
                sm_v = (s1_v * (S7 - a7 // 2)) // S7
                if s1_v > max_s1_ub:
                    max_s1_ub = s1_v
                if sm_v > max_smix_ub:
                    max_smix_ub = sm_v
                s2_7 = (s7 * s7) // S7
                q_term = (g0 * ((g0 * (S7 + s2_7)) // S7 - s7)) // S7
                l0 = (phi1_7_hi * sm_v + S7 - 1) // S7
                ld = l0 + trunc_div(delta14 * q_term, S7)
                if l0 > max_loss_alg3:
                    max_loss_alg3 = l0
                if ld > max_loss_d014:
                    max_loss_d014 = ld
                continue
            M7 = a7 if a7 < b7 else b7
            kM_hi = S7 // 2 if M7 == 0 else neg_ln_one_minus_hi(M7, S7)
            Wmax = (M7 * b7) // S7
            oma = S7 - a7
            a2_oma = (((a7 * a7) // S7) * oma) // S7
            C1 = S7 + (oma * b7) // S7 - a2_oma
            Cmix = S7 + (oma * b7) // S7 - (a2_oma * (S7 - a7 // 2)) // S7
            eb_lo, eb_hi = ex_neg_bounds(b7 * 10, S8)
            g0_hi = (oma * (eb_hi // 10)) // S7
            for wi in range(21):
                W = (Wmax * wi) // 20
                arg8 = b7 * 10 + ((kM_hi * W + S7 - 1) // S7) * 10
                if arg8 > 2 * S8:
                    arg8 = 2 * S8
                g1_lo8, _ = ex_neg_bounds(arg8, S8)
                g1_lo = g1_lo8 // 10
                g0_lo = (oma * g1_lo) // S7
                w2b = (W * W) // b7
                term1 = C1 + (a7 * W) // S7 + w2b
                s1_ub = S7 - (g1_lo * term1) // S7
                if s1_ub > max_s1_ub:
                    max_s1_ub = s1_ub
                coeff_w2 = (3 * S7 - a7 - M7) // 2
                term_m = Cmix + (3 * a7 * W) // (2 * S7) + (coeff_w2 * w2b) // S7
                sm_ub = S7 - (g1_lo * term_m) // S7
                if sm_ub > max_smix_ub:
                    max_smix_ub = sm_ub
                l0 = (phi1_7_hi * sm_ub + S7 - 1) // S7
                if l0 > max_loss_alg3:
                    max_loss_alg3 = l0
                s2_7 = (s7 * s7) // S7
                q_lo = trunc_div(g0_lo * (trunc_div(g0_lo * (S7 + s2_7), S7) - s7), S7)
                q_hi = trunc_div(g0_hi * (trunc_div(g0_hi * (S7 + s2_7), S7) - s7), S7)
                q_max = q_lo if q_lo > q_hi else q_hi
                ld = l0 + trunc_div(delta14 * q_max, S7) + 1
                if ld > max_loss_d014:
                    max_loss_d014 = ld

    check("5.4", max_s1_ub < 3295000 and max_s1_ub > 3280000, max_s1_ub)
    check("5.5", max_s1_ub * 3 < S7, S7 - 3 * max_s1_ub)
    check("5.6", max_smix_ub < 3045000 and max_smix_ub > 3030000, max_smix_ub)
    lb_alg3 = S7 // 2 - max_loss_alg3
    lb_d014 = S7 // 2 - max_loss_d014
    check("5.7", lb_alg3 > 4842000 and lb_alg3 < 4845000, lb_alg3)
    check("5.8", lb_d014 > 4856000 and lb_d014 < 4860000, lb_d014)
    check("5.9", lb_alg3 - 4802460 > 39500, lb_alg3 - 4802460)
    check("5.10", lb_d014 - 4802460 > 53500, lb_d014 - 4802460)

    def eval_unif_n_alg3(n_val, delta_milli):
        pn_lo, pn_hi = ipow_scaled_bounds(n_val - 1, n_val, n_val, S8)
        pm_lo, pm_hi = ipow_scaled_bounds(n_val - 1, n_val, n_val - 1, S8)
        w0 = 500 - delta_milli
        pT0_lo = pn_lo + (w0 * pm_lo) // 1000
        pT0_hi = pn_hi + (w0 * pm_hi + 999) // 1000
        c_lo = (pT0_hi * pn_lo) // S8 + ((S8 - pT0_hi) * (S8 - pn_lo)) // S8
        c_hi = (pT0_lo * pn_hi + S8 - 1) // S8 + ((S8 - pT0_lo) * (S8 - pn_hi) + S8 - 1) // S8
        return c_lo, c_hi

    u2_lo, u2_hi = eval_unif_n_alg3(2, 0)
    check("6.1", u2_lo == 50000000 and u2_hi == 50000000, u2_lo)
    u3_lo, u3_hi = eval_unif_n_alg3(3, 0)
    check("6.2", u3_lo > 49245500 and u3_hi < 49245600, u3_lo)
    u5_lo, u5_hi = eval_unif_n_alg3(5, 0)
    check("6.3", u5_lo > 48880000 and u5_hi < 48900000, u5_lo)
    u20_lo, u20_hi = eval_unif_n_alg3(20, 0)
    check("6.4", u20_lo > 48660000 and u20_hi < 48680000, u20_lo)

    cpoi_lo = S8 - (5 * e1_hi + 1) // 2 + 3 * e2_lo
    cpoi_hi = S8 - (5 * e1_lo) // 2 + 3 * e2_hi
    check("6.5", cpoi_lo > 48630600 and cpoi_hi < 48630800, cpoi_lo)

    elam_lo, elam_hi = ex_neg_bounds(68000000, S8)
    i0_lo = (25 * (S8 - elam_hi)) // 17
    i0_hi = (25 * (S8 - elam_lo) + 16) // 17
    t_42_hi = (42 * elam_hi + 24) // 25
    t_42_lo = (42 * elam_lo) // 25
    i1_lo = (625 * (S8 - t_42_hi)) // 289
    i1_hi = (625 * (S8 - t_42_lo) + 288) // 289
    phil_lo = S8 // 2 + elam_lo // 2 - i0_hi
    phil_hi = S8 // 2 + (elam_hi + 1) // 2 - i0_lo
    tbp_lo = S8 // 2 + (17 * elam_lo) // 50 - i0_hi + (8 * i1_lo) // 25
    tbp_hi = S8 // 2 + (17 * elam_hi + 49) // 50 - i0_lo + (8 * i1_hi + 24) // 25
    w1_lo = (64 * elam_lo) // 625
    w1_hi = (64 * elam_hi + 624) // 625
    w2_lo = S8 - (914 * elam_hi + 624) // 625
    w2_hi = S8 - (914 * elam_lo) // 625
    loss_asym_lo = (w1_lo * phil_lo) // S8 + (w2_lo * tbp_lo) // S8
    loss_asym_hi = (w1_hi * phil_hi + S8 - 1) // S8 + (w2_hi * tbp_hi + S8 - 1) // S8
    casym_lo = S8 // 2 - loss_asym_hi
    casym_hi = S8 // 2 - loss_asym_lo
    check("6.6", phil_lo > 2770000 and phil_hi < 2780000, phil_lo)
    check("6.7", casym_lo > 48567000 and casym_hi < 48569000, casym_lo)
    thr_68 = 48600000 if neg_mode == 3 else 48569000
    cond_68 = (casym_lo >= thr_68) if neg_mode == 3 else (casym_hi < cpoi_lo and casym_hi < thr_68)
    check("6.8", cond_68, cpoi_lo - casym_hi)

    gain_poi_lo = (e1_lo - 2 * e2_hi) // 80
    cpoi_d_lo = cpoi_lo + gain_poi_lo
    check("6.9", cpoi_d_lo > 48750000 and cpoi_d_lo < 48760000, cpoi_d_lo)

    g_asym_1 = (((8 * elam_lo) // 25) * ((8 * elam_lo) // 25)) // S8
    g_asym_2 = (((17 * elam_lo) // 25) * w2_lo) // S8
    gain_asym_lo = (g_asym_1 + g_asym_2) // 80
    casym_d_lo = casym_lo + gain_asym_lo
    check("6.10", casym_d_lo > 48700000 and casym_d_lo < 48750000, casym_d_lo)

    status = "PASS_ALL" if passed == total else "FAIL"
    print("SUMMARY passed=%d total=%d status=%s FNV1A_64=%016x" % (passed, total, status, h))
    return 0 if passed == total else 1


def main():
    neg = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])
    rc = run_all(neg)
    sys.exit(rc)


if __name__ == "__main__":
    main()
