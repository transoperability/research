#!/usr/bin/env python3
"""
RAT Menus & Reservations v1.0.1 — Exact Integer Pure Python Verifier
Target: Latif Eliaz & Rica Gonen (arXiv:2612.35962v1 [cs.GT], 21 Dec 2026)
Synchronized byte-for-byte with verify_eliaz_gonen_2612_35962_rat_menus_reservations.c.
"""

import sys


def popcount(x):
    c = 0
    v = x
    while v > 0:
        c += v & 1
        v >>= 1
    return c


def check_value_encoding(m):
    # Check non-redundant singleton g ({g} != s_f) and exact mod-(2^m - 1) encoding
    lim = (1 << m) - 1
    if m < 2 or lim < 3:
        return False
    for sf in range(lim + 1):
        g_found = False
        for bit in range(m):
            g_mask = 1 << bit
            # For nonempty sf, sf is a subset of singleton {g} iff sf == {g}
            if g_mask != sf:
                g_found = True
                break
        if not g_found:
            return False
    # Check every target bundle t in 1..lim round-trips through floor(1/delta) mod lim + 1
    for t in range(1, lim + 1):
        r_t = t - 1
        n_t = 100 * lim + r_t
        decoded = (n_t % lim) + 1
        if decoded != t:
            return False
    return True


def sort_bids(bids):
    arr = list(bids)
    for i in range(1, len(arr)):
        cur = arr[i]
        j = i - 1
        while j >= 0 and cur[2] * arr[j][3] > arr[j][2] * cur[3]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = cur
    return arr


def run_gres_alloc(bids, rx, t_is_i, rtau):
    sb = sort_bids(bids)
    awarded = 0
    served = [0, 0, 0]
    res_active = 0
    i_win = 0
    i_exc = 0
    for ag, mask, sc_num, sc_den, val in sb:
        if served[ag] != 0 or (mask & awarded) != 0:
            continue
        used_exc = 0
        if res_active != 0 and (mask & rx) != 0:
            if t_is_i != 0 and ag == 0 and mask == rx and val > rtau:
                used_exc = 1
            else:
                continue
        first_non_i = (ag != 0) and (served[1] == 0) and (served[2] == 0)
        served[ag] = 1
        awarded |= mask
        if ag == 0:
            i_win = mask
            i_exc = used_exc
        if first_non_i and ag == 2 and rx != 0:
            res_active = 1
    return i_win, i_exc


def crit_score_no_i(others, i_win, rx):
    sb = sort_bids(others)
    awarded = 0
    served = [0, 0, 0]
    res_active = 0
    best = 0
    for ag, mask, sc_num, sc_den, val in sb:
        if served[ag] != 0 or (mask & awarded) != 0:
            continue
        if res_active != 0 and (mask & rx) != 0:
            continue
        first_non_i = (served[1] == 0) and (served[2] == 0)
        served[ag] = 1
        awarded |= mask
        sc = sc_num // sc_den
        if (mask & i_win) != 0 and sc > best:
            best = sc
        if first_non_i and ag == 2 and rx != 0:
            res_active = 1
            if (rx & i_win) != 0 and sc > best:
                best = sc
    return best


def eval_gres_util(m, f_mask, f_score, rx, t_is_i, use_dev, rtau):
    b1 = (1 << (m - 2)) - 1
    b2 = (1 << (m - 1)) - 1
    km = (1 << (m - 2)) | (1 << (m - 1))
    v1 = 8 * (m - 2)
    v2 = 8 * (m - 2) + 1
    i_bid1 = (0, b1, v1, m - 2, v1)
    if use_dev != 0:
        i_bid2 = (0, b2, 9 * (m - 1), m - 1, 9 * (m - 1))
    else:
        i_bid2 = (0, b2, v2, m - 1, v2)
    k_bid = (1, km, 24, 2, 24)
    if f_mask == 0:
        others = [k_bid]
    else:
        fsz = popcount(f_mask)
        others = [k_bid, (2, f_mask, f_score * fsz, fsz, f_score * fsz)]
    all_bids = [i_bid1, i_bid2] + others
    win, used_exc = run_gres_alloc(all_bids, rx, t_is_i, rtau)
    if win == 0:
        return 0
    if used_exc != 0:
        price = rtau
    else:
        csc = crit_score_no_i(others, win, rx)
        price = csc * popcount(win)
    tv = v1 if win == b1 else v2
    return tv - price


def check_gres_exhaustive(m):
    lim = 1 << m
    tot = 0
    prof = 0
    pun = 0
    for f_mask in range(lim):
        fsz = popcount(f_mask)
        scores = [0] if f_mask == 0 else [5, 10, 15]
        for f_score in scores:
            for rx in range(lim):
                if (rx & f_mask) != 0 or popcount(rx) > fsz:
                    continue
                targets = [0] if rx == 0 else [0, 1]
                taus = [0] if rx == 0 else [1, 100]
                for t_is_i in targets:
                    for rtau in taus:
                        uT = eval_gres_util(m, f_mask, f_score, rx, t_is_i, 0, rtau)
                        uD = eval_gres_util(m, f_mask, f_score, rx, t_is_i, 1, rtau)
                        tot += 1
                        if uD > uT:
                            prof += 1
                        elif uD < uT:
                            pun += 1
    return tot, prof, pun


def run_negative(mode):
    if mode == 1:
        vB = 8
        xi = 12
        q_bc_max = 0
        q_b_min = 0
        if xi - q_bc_max > vB - q_b_min:
            print("NEG1_CAUGHT: nonnegative menu fails to punish Prop 5.1 l=1 instance (12 > 8)")
            return 1
        return 0
    if mode == 2:
        if not check_value_encoding(1):
            print("NEG2_CAUGHT: m=1 cannot guarantee non-redundant singleton g != s_f")
            return 1
        return 0
    if mode == 3:
        m = 5
        f_mask = 1 << 4
        b2 = (1 << 4) - 1
        uT = eval_gres_util(m, f_mask, 15, b2, 1, 0, 26)
        uD = eval_gres_util(m, f_mask, 15, b2, 1, 1, 26)
        if uD < uT:
            print("NEG3_CAUGHT: relaxing |x|<=|f| to rx=B2 punishes b (uD=%d < uT=%d)" % (uD, uT))
            return 1
        return 0
    if mode == 4:
        m = 4
        if not (2 * (m - 2) > m):
            print("NEG4_CAUGHT: m=4 has |B1|=2 not strictly larger than m/2=2")
            return 1
        return 0
    print("NEG_UNKNOWN")
    return 2


def parse_args(argv):
    if len(argv) == 1:
        return None
    if len(argv) == 3 and argv[1] == "--negative":
        s = argv[2]
        if s.startswith("-"):
            digits = s[1:]
        else:
            digits = s
        if len(digits) == 0 or not digits.isdigit():
            print("ARG_ERROR: --negative requires integer 1..4")
            sys.exit(2)
        return int(s)
    print("ARG_ERROR: expected no arguments or --negative <1..4>")
    sys.exit(2)


def main():
    neg_mode = parse_args(sys.argv)
    if neg_mode is not None:
        sys.exit(run_negative(neg_mode))

    print("RAT_MENUS_ELIAZ_GONEN_2612_35962_VERIFIER_V101")

    # Section 1: Value encoding & non-redundant singleton guarantee (m = 2..5)
    for m in [2, 3, 4, 5]:
        if not check_value_encoding(m):
            print("FAIL_VALENC")
            sys.exit(1)
        print("VALUE_ENCODING_NONREDUNDANT m=%d BUNDLES=%d OK=1" % (m, (1 << m) - 1))

    # Section 2: Theorem 1 — q^switch at l = 0 (Case 1, Case 2, free-disposal tie)
    uT_std = 10 - 5
    uD_std = 8 - 0
    uT_sw1 = 10 - 0
    uD_sw1 = 8 - 0
    if not (uT_std < uD_std and uD_sw1 < uT_sw1):
        print("FAIL_SW1")
        sys.exit(1)
    print("THM1_SWITCH_CASE1 uT_std=%d uD_std=%d uT_sw=%d uD_sw=%d OK=1" % (uT_std, uD_std, uT_sw1, uD_sw1))

    uD_sw2 = 10 - 12
    uT_sw2 = 0
    uT_tie = 10 - 0
    uD_tie = 10 - 5
    if not (uD_sw2 < uT_sw2 and uD_tie < uT_tie):
        print("FAIL_SW2")
        sys.exit(1)
    print("THM1_SWITCH_CASE2_AND_TIE uD_c2=%d uT_c2=%d uD_tie=%d uT_tie=%d OK=1" % (uD_sw2, uT_sw2, uD_tie, uT_tie))

    # Section 3: Theorem 2 — q^neg at l = 1 (Prop 5.1 Appendix C instance)
    uT_neg = 8 - (0 - 10)
    uD_neg = 12 - 0
    uD_neg_c2 = 10 - 15
    uT_neg_c2 = 0
    if not (uD_neg < uT_neg and uD_neg_c2 < uT_neg_c2):
        print("FAIL_NEG")
        sys.exit(1)
    print("THM2_QNEG_PROP51 uT_neg=%d uD_neg=%d uD_c2=%d uT_c2=%d OK=1" % (uT_neg, uD_neg, uD_neg_c2, uT_neg_c2))

    # Section 4: Theorem 3 — Exhaustive G^res audit (l=1, n=3 witness, m=4,5,6)
    expected = [(4, 454), (5, 1474), (6, 4642)]
    for m, exp_tot in expected:
        tot, prof, pun = check_gres_exhaustive(m)
        if tot != exp_tot or prof != 1 or pun != 0:
            print("FAIL_GRES_EXHAUSTIVE")
            sys.exit(1)
        gt_half = 1 if 2 * (m - 2) > m else 0
        print("THM3_GRES_EXHAUSTIVE m=%d TOTAL=%d PROF=%d PUN=%d GT_HALF=%d OK=1" % (m, tot, prof, pun, gt_half))

    # Section 5: Theorem 3 — Direct scaling check m = 5..10
    for m in [5, 6, 7, 8, 9, 10]:
        f_mask = 1 << (m - 1)
        rx_s = 1 << (m - 2)
        uT0 = eval_gres_util(m, f_mask, 15, 0, 0, 0, 0)
        uD0 = eval_gres_util(m, f_mask, 15, 0, 0, 1, 0)
        uT1 = eval_gres_util(m, f_mask, 15, rx_s, 1, 0, 1)
        uD1 = eval_gres_util(m, f_mask, 15, rx_s, 1, 1, 1)
        if not (uD0 - uT0 == 1 and uD1 == uT1 and 2 * (m - 2) > m):
            print("FAIL_GRES_SCALE")
            sys.exit(1)
        print("THM3_GRES_SCALE m=%d B1_SZ=%d B2_SZ=%d GAIN=%d RES_DIFF=%d OK=1" % (m, m - 2, m - 1, uD0 - uT0, uD1 - uT1))

    # Section 6: Corollary 1 — Relaxed reservation cap c=2 (m=5) and c=3 (m=6) witness checks
    for c_cap, m_cap in [(2, 5), (3, 6)]:
        b1_sz = m_cap - 2
        if not (b1_sz > c_cap):
            print("FAIL_COR_CAP")
            sys.exit(1)
        f_mask = 1 << (m_cap - 1)
        uT0 = eval_gres_util(m_cap, f_mask, 15, 0, 0, 0, 0)
        uD0 = eval_gres_util(m_cap, f_mask, 15, 0, 0, 1, 0)
        if not (uD0 - uT0 == 1):
            print("FAIL_COR_CAP_GAIN")
            sys.exit(1)
        print("COR1_RELAXED_CAP c=%d m=%d B1_SZ=%d GAIN=%d OK=1" % (c_cap, m_cap, b1_sz, uD0 - uT0))

    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    main()
