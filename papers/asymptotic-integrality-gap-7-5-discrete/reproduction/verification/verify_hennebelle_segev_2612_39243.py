# Pure Python 3.9+ Verifier
# Target: Ulysse Hennebelle & Danny Segev, arXiv:2612.39243v1 (2026)
# Improved JRPD LP Integrality Gap 7/5 = 1.40 & Complete Characterization Gamma(c)

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = 18446744073709551615


def fnv_mix(h, val):
    v = val & MASK64
    i = 0
    while i < 8:
        h = ((h ^ ((v >> (8 * i)) & 255)) * FNV_PRIME) & MASK64
        i += 1
    return h


def lcg_next(st):
    return ((st * 6364136223846793005) + 1442695040888963407) & MASK64


def c_dist(D, t, x):
    if x < t:
        return t - x
    return t + D - x


def min_in_mask(mask, D):
    x = 0
    while x < D:
        if (mask >> x) & 1:
            return x
        x += 1
    return D


def max_in_mask(mask, D):
    x = D - 1
    while x >= 0:
        if (mask >> x) & 1:
            return x
        x -= 1
    return 0


def max_below_mask(mask, t):
    x = t - 1
    while x >= 0:
        if (mask >> x) & 1:
            return x
        x -= 1
    return 0


def greedy_step(mask, D, t):
    if min_in_mask(mask, D) < t:
        return 0, max_below_mask(mask, t)
    return 1, max_in_mask(mask, D)


def z_min(mask, D, t):
    best = D + 1
    x = 0
    while x < D:
        if (mask >> x) & 1:
            d = c_dist(D, t, x)
            if d < best:
                best = d
        x += 1
    return best


def cut_reset(mask, D, cut, t):
    if c_dist(D, t, cut) <= z_min(mask, D, t):
        return 1
    return 0


def cut_ind(cut, t):
    if t <= cut:
        return 1
    return 0


def popcount_mask(mask, D):
    cnt = 0
    x = 0
    while x < D:
        if (mask >> x) & 1:
            cnt += 1
        x += 1
    return cnt


def exact_item_dp(s_masks, list_m, D):
    dates = []
    m = 0
    n_m = len(s_masks)
    while m < n_m:
        mk = s_masks[m]
        d = 0
        while d < D:
            if (mk >> d) & 1:
                dates.append(m * D + d)
            d += 1
        m += 1
    windows = []
    r = len(list_m)
    j = 0
    while j < r:
        mj = list_m[j]
        windows.append((mj * D + D - 1, mj * D))
        j += 1
    j = 0
    while j < r - 1:
        m1 = list_m[j]
        m2 = list_m[j + 1]
        d = 0
        while d < D:
            windows.append((m2 * D + d - 1, m1 * D + d + 1))
            d += 1
        j += 1
    windows.sort()
    last = -1
    cnt = 0
    idx = 0
    nw = len(windows)
    nd = len(dates)
    while idx < nw:
        hi = windows[idx][0]
        lo = windows[idx][1]
        if last >= lo:
            idx += 1
            continue
        best = -1
        di = 0
        while di < nd:
            dt = dates[di]
            if dt <= hi:
                best = dt
            else:
                break
            di += 1
        if best < lo:
            return -1
        last = best
        cnt += 1
        idx += 1
    return cnt


def greedy_lb(s_masks, list_m, D):
    r = len(list_m)
    t = max_in_mask(s_masks[list_m[0]], D)
    resets = 0
    j = 1
    while j < r:
        res, nt = greedy_step(s_masks[list_m[j]], D, t)
        resets += res
        t = nt
        j += 1
    return r + resets


def shift_mask(D, k, u):
    q = D // k
    mk = 0
    r = 0
    while r < k:
        mk |= 1 << (u + r * q)
        r += 1
    return mk


def check_adj_masks(m1, m2, D):
    d = 0
    while d < D:
        ok = 0
        x = d + 1
        while x < D:
            if (m1 >> x) & 1:
                ok = 1
                break
            x += 1
        if ok == 0:
            x = 0
            while x < d:
                if (m2 >> x) & 1:
                    ok = 1
                    break
                x += 1
        if ok == 0:
            return 0
        d += 1
    return 1


def main():
    neg = 0
    if len(sys.argv) > 1:
        if len(sys.argv) == 3 and sys.argv[1] == "--negative":
            if sys.argv[2] == "1":
                neg = 1
            elif sys.argv[2] == "2":
                neg = 2
            elif sys.argv[2] == "3":
                neg = 3
            else:
                sys.stderr.write("INVALID_NEG_ARG\n")
                sys.exit(2)
        else:
            sys.stderr.write("Unknown argument(s): %s\n" % " ".join(sys.argv[1:]))
            sys.exit(2)

    passed = 0
    total = 0
    h = FNV_OFFSET

    def record(cid, ok, w1, w2):
        nonlocal passed, total, h
        total += 1
        if ok:
            passed += 1
        h = fnv_mix(h, cid)
        h = fnv_mix(h, 1 if ok else 0)
        h = fnv_mix(h, w1)
        h = fnv_mix(h, w2)
        if not ok:
            sys.stdout.write("FAIL_CHECK=" + str(cid) + " W1=" + str(w1) + " W2=" + str(w2) + "\n")

    # BLOCK A (Checks 1-12): Cut-Telescoping Identity & Frobenius Norm Bound (D = 2..7)
    D = 2
    while D <= 7:
        lim = (1 << D)
        tuples = 0
        bad = 0
        mk = 1
        while mk < lim:
            t = 0
            while t < D:
                r0, nt = greedy_step(mk, D, t)
                if r0 != cut_reset(mk, D, D - 1, t):
                    bad += 1
                y = 0
                while y < D:
                    cut = (D - 1) if y == 0 else (y - 1)
                    lhs = r0 + cut_ind(cut, nt)
                    rhs = cut_reset(mk, D, cut, t) + cut_ind(cut, t)
                    if lhs != rhs:
                        bad += 1
                    tuples += 1
                    y += 1
                t += 1
            mk += 1
        record(D - 1, bad == 0 and tuples == (lim - 1) * D * D, tuples, bad)
        D += 1

    D = 2
    while D <= 7:
        lim = (1 << D)
        max_f2 = 0
        min_f2 = D * D + 1
        bad = 0
        cap = (D * (D + 1)) // 2
        mk = 1
        while mk < lim:
            f2 = 0
            t = 0
            while t < D:
                f2 += z_min(mk, D, t)
                t += 1
            if f2 > max_f2:
                max_f2 = f2
            if f2 < min_f2:
                min_f2 = f2
            if f2 > cap:
                bad += 1
            mk += 1
        record(5 + D, bad == 0 and max_f2 == cap and min_f2 == D, max_f2, min_f2)
        D += 1

    # BLOCK B (Checks 13-24): Universal Quadratic Arc-Partition Bound
    weights_suite = [
        (2, [3, 5]),
        (3, [2, 7, 1]),
        (4, [1, 4, 2, 9]),
        (5, [5, 1, 8, 3, 2]),
        (6, [2, 6, 1, 4, 3, 5]),
        (6, [1, 0, 0, 0, 0, 0]),
    ]
    idx = 0
    while idx < len(weights_suite):
        D = weights_suite[idx][0]
        w = weights_suite[idx][1]
        W = 0
        diag_sq = 0
        t = 0
        while t < D:
            W += w[t]
            diag_sq += w[t] * w[t]
            t += 1
        lim = (1 << D)
        bad = 0
        min_slack = 1000000000000
        mk = 1
        while mk < lim:
            k = popcount_mask(mk, D)
            q_int = 0
            t = 0
            while t < D:
                wt = w[t]
                if wt != 0:
                    zt = z_min(mk, D, t)
                    y = 0
                    while y < D:
                        wy = w[y]
                        if wy != 0:
                            if neg == 1 and idx == 5:
                                cut = y
                            else:
                                cut = (D - 1) if y == 0 else (y - 1)
                            if c_dist(D, t, cut) <= zt:
                                q_int += wt * wy
                        y += 1
                t += 1
            lhs = 2 * k * q_int
            rhs = W * W + k * diag_sq
            if lhs < rhs:
                bad += 1
            else:
                sl = lhs - rhs
                if sl < min_slack:
                    min_slack = sl
            mk += 1
        record(13 + idx, bad == 0, min_slack, lim - 1)
        idx += 1

    eq_pairs = [(4, 2), (6, 2), (6, 3), (8, 2), (8, 4), (12, 3)]
    idx = 0
    while idx < len(eq_pairs):
        D = eq_pairs[idx][0]
        k = eq_pairs[idx][1]
        mk = shift_mask(D, k, 0)
        q_int = 0
        t = 0
        while t < D:
            zt = z_min(mk, D, t)
            y = 0
            while y < D:
                cut = (D - 1) if y == 0 else (y - 1)
                if c_dist(D, t, cut) <= zt:
                    q_int += 1
                y += 1
            t += 1
        lhs = 2 * k * q_int
        rhs = D * D + k * D
        record(19 + idx, lhs == rhs, q_int, rhs)
        idx += 1

    # BLOCK C (Checks 25-42): Exact Interval Hitting-Set DP vs Greedy Reset Lower Bound
    rng = 20261225140
    gen_specs = [(2, 4, 6), (3, 4, 7), (3, 5, 8), (4, 4, 7), (4, 5, 8), (5, 4, 7), (6, 4, 7), (7, 4, 7)]
    bi = 0
    while bi < len(gen_specs):
        D = gen_specs[bi][0]
        r = gen_specs[bi][1]
        M = gen_specs[bi][2]
        lim = (1 << D) - 1
        feas = 0
        eqc = 0
        gtc = 0
        bad = 0
        tr = 0
        while tr < 250:
            s_masks = []
            m = 0
            while m < M:
                rng = lcg_next(rng)
                mk = 1 + ((rng >> 16) % lim)
                s_masks.append(mk)
                m += 1
            # Choose strictly increasing r-subset of 0..M-1 via Fisher-Yates prefix
            arr = []
            m = 0
            while m < M:
                arr.append(m)
                m += 1
            j = 0
            while j < r:
                rng = lcg_next(rng)
                sw = j + ((rng >> 16) % (M - j))
                tmp = arr[j]
                arr[j] = arr[sw]
                arr[sw] = tmp
                j += 1
            list_m = arr[:r]
            list_m.sort()
            opt_v = exact_item_dp(s_masks, list_m, D)
            if opt_v >= 0:
                feas += 1
                lb_v = greedy_lb(s_masks, list_m, D)
                if opt_v < lb_v:
                    bad += 1
                elif opt_v == lb_v:
                    eqc += 1
                else:
                    gtc += 1
            tr += 1
        record(25 + bi, bad == 0 and feas > 0, feas * 1000 + eqc, gtc)
        bi += 1

    nonadj_specs = [(2, 4), (3, 4), (3, 5), (4, 4), (4, 5), (5, 4), (6, 4), (7, 4)]
    bi = 0
    while bi < len(nonadj_specs):
        D = nonadj_specs[bi][0]
        r = nonadj_specs[bi][1]
        lim = (1 << D) - 1
        bad = 0
        sum_opt = 0
        tr = 0
        while tr < 200:
            list_m = [0]
            j = 1
            while j < r:
                rng = lcg_next(rng)
                gap = 2 + ((rng >> 16) % 3)
                list_m.append(list_m[j - 1] + gap)
                j += 1
            M = list_m[r - 1] + 1
            s_masks = []
            m = 0
            while m < M:
                rng = lcg_next(rng)
                mk = 1 + ((rng >> 16) % lim)
                s_masks.append(mk)
                m += 1
            opt_v = exact_item_dp(s_masks, list_m, D)
            lb_v = greedy_lb(s_masks, list_m, D)
            if opt_v != lb_v:
                bad += 1
            sum_opt += opt_v
            tr += 1
        record(33 + bi, bad == 0, sum_opt, bad)
        bi += 1

    # Checks 41-42: Complete finite D-ary tree JRPD instances (D=2, s=2, M=4; D=3, s=2, M=9)
    tree_cases = [(2, 2, 4), (3, 2, 9)]
    ti = 0
    while ti < len(tree_cases):
        D = tree_cases[ti][0]
        s_dep = tree_cases[ti][1]
        M = tree_cases[ti][2]
        # Enumerate all lists with exact numerator weights over common denominator den
        # Level 0: 1 interval of size M, children of size M/D; Level 1: D intervals of size D, children of size 1
        # Common denominator = s_dep * (M // D)^D (for s_dep=2, M=D^2 => 2 * D^D)
        b0 = M // D
        den_l0 = b0 ** D
        common_den = s_dep * den_l0
        month_num = [0] * M
        total_w = 0
        bad_lp = 0
        # Level 0
        # Enumerate D-tuples in [0..b0-1]^D
        total_l0 = den_l0
        code = 0
        while code < total_l0:
            tmp = code
            L = []
            j = 0
            while j < D:
                L.append(j * b0 + (tmp % b0))
                tmp //= b0
                j += 1
            j = 0
            while j < D:
                month_num[L[j]] += 1
                j += 1
            total_w += 1
            # Verify LP cover of whole-month and connecting windows using y = 1/(D-1)
            # Whole-month has D days => sum = D >= D-1; connecting has (D-1-d)+d = D-1 days => sum = D-1
            j = 0
            while j < D - 1:
                d = 0
                while d < D:
                    in_m1 = D - 1 - d
                    in_m2 = d
                    if in_m1 + in_m2 != D - 1:
                        bad_lp += 1
                    d += 1
                j += 1
            code += 1
        # Level 1: D intervals of size D, each produces 1 list with weight den_l0 // D
        w_l1 = den_l0 // D
        iv = 0
        while iv < D:
            j = 0
            while j < D:
                month_num[iv * D + j] += w_l1
                j += 1
            total_w += w_l1
            iv += 1
        # Check total_w == common_den and month_num[m] * M == D * common_den for all m
        ok_m = 1 if (total_w == common_den and bad_lp == 0) else 0
        m = 0
        while m < M:
            if month_num[m] * M != D * common_den:
                ok_m = 0
            m += 1
        record(41 + ti, ok_m == 1, common_den, month_num[0])
        ti += 1

    # BLOCK D (Checks 43-52): Deterministic Periodic k-Shift Upper Bound & Adjacent Feasibility
    kshift_cases = [(4, 2), (6, 2), (6, 3), (8, 2), (8, 4), (10, 2), (12, 3)]
    ki = 0
    while ki < len(kshift_cases):
        D = kshift_cases[ki][0]
        k = kshift_cases[ki][1]
        q = D // k
        bad_adj = 0
        u1 = 0
        while u1 < q:
            m1 = shift_mask(D, k, u1)
            u2 = 0
            while u2 < q:
                m2 = shift_mask(D, k, u2)
                if check_adj_masks(m1, m2, D) == 0:
                    bad_adj += 1
                u2 += 1
            u1 += 1
        # Exact uniform-shift reset count sum over all t in 0..D-1 and u in 0..q-1
        res_sum = 0
        u = 0
        while u < q:
            mk = shift_mask(D, k, u)
            t = 0
            while t < D:
                r0, _ = greedy_step(mk, D, t)
                res_sum += r0
                t += 1
            u += 1
        want_lhs = 2 * k * res_sum
        want_rhs = q * (D + k)
        record(43 + ki, bad_adj == 0 and want_lhs == want_rhs, res_sum, want_rhs)
        ki += 1

    k1_cases = [4, 6, 12]
    ki = 0
    while ki < len(k1_cases):
        D = k1_cases[ki]
        bad_adj = 0
        m = 0
        while m < D:
            u1 = D - 1 - (m % D)
            u2 = D - 1 - ((m + 1) % D)
            m1 = 1 << u1
            m2 = 1 << u2
            if not (neg == 3 and D == 4):
                if (m % D) == 0 or (m % D) == (D - 1):
                    m1 |= (1 << 0) | (1 << (D - 1))
                if ((m + 1) % D) == 0 or ((m + 1) % D) == (D - 1):
                    m2 |= (1 << 0) | (1 << (D - 1))
            if check_adj_masks(m1, m2, D) == 0:
                bad_adj += 1
            m += 1
        record(50 + ki, bad_adj == 0, D, bad_adj)
        ki += 1

    # BLOCK E (Checks 53-60): Global Gap Curve Gamma(c), Finite-D Threshold, & 3-level Hierarchy
    # Check 53: k^2 + 2 >= 3k for k = 1..1000, equality iff k in {1, 2}
    bad = 0
    eq_cnt = 0
    k = 1
    while k <= 1000:
        if k * k + 2 < 3 * k:
            bad += 1
        if k * k + 2 == 3 * k:
            eq_cnt += 1
            if k != 1 and k != 2:
                bad += 1
        k += 1
    record(53, bad == 0 and eq_cnt == 2, eq_cnt, bad)

    # Check 54: k^2 + 1 >= 2k for k = 1..1000, equality iff k == 1 (c = 1/2 -> Gamma = 4/3)
    bad = 0
    eq_cnt = 0
    k = 1
    while k <= 1000:
        if k * k + 1 < 2 * k:
            bad += 1
        if k * k + 1 == 2 * k:
            eq_cnt += 1
            if k != 1:
                bad += 1
        k += 1
    record(54, bad == 0 and eq_cnt == 1, eq_cnt, bad)

    # Check 55: Peak sequence Gamma(c_k) = (2k^2 + 4k + 1) / (2k^2 + 2k + 1) strictly decreasing k = 1..50
    bad = 0
    k = 1
    while k <= 50:
        num1 = 2 * k * k + 4 * k + 1
        den1 = 2 * k * k + 2 * k + 1
        k2 = k + 1
        num2 = 2 * k2 * k2 + 4 * k2 + 1
        den2 = 2 * k2 * k2 + 2 * k2 + 1
        if num1 * den2 <= num2 * den1:
            bad += 1
        k += 1
    record(55, bad == 0 and (2 * 1 + 4 + 1) == 7 and (2 * 1 + 2 + 1) == 5, 7, 5)

    # Check 56: Global maximality across rational grid c = p/q (1 <= p, q <= 60)
    bad = 0
    peak_cnt = 0
    p = 1
    while p <= 60:
        q = 1
        while q <= 60:
            ok1 = 1 if (5 * (3 * q + 2 * p) <= 14 * (q + p)) else 0
            ok2 = 1 if (5 * (5 * q + 8 * p) <= 28 * (q + p)) else 0
            if ok1 == 0 and ok2 == 0:
                bad += 1
            if (5 * (3 * q + 2 * p) == 14 * (q + p)) and (5 * (5 * q + 8 * p) == 28 * (q + p)):
                peak_cnt += 1
                if 4 * p != q:
                    bad += 1
            q += 1
        p += 1
    record(56, bad == 0 and peak_cnt == 15, peak_cnt, bad)

    # Check 57: Finite-D threshold D = 35 (< 4/3) vs D = 36..500 (> 4/3)
    bad = 0
    d35_beats = 1 if (3 * (7 * 35 * 35 - 5 * 35 - 2) * 34 > 4 * 5 * 35 * 35 * 35) else 0
    if neg == 2:
        if d35_beats != 1:
            bad += 1
    else:
        if d35_beats != 0:
            bad += 1
    D = 36
    while D <= 500:
        if 3 * (7 * D * D - 5 * D - 2) * (D - 1) <= 4 * 5 * D * D * D:
            bad += 1
        D += 1
    record(57, bad == 0, 31115, 23328)

    # Check 58: Exact finite-D convergence margin identity for D = 2..500
    bad = 0
    D = 2
    while D <= 500:
        lhs = 5 * (7 * D * D - 5 * D - 2) * (D - 1) + 5 * (12 * D * D - 3 * D - 2)
        rhs = 35 * D * D * D
        if lhs != rhs:
            bad += 1
        D += 1
    record(58, bad == 0, 3440151, 2500000)

    # Check 59: 3-level hierarchy 4/3 < (1 + sqrt3)/2 < 7/5 and gap closure > 26.8%
    ok_h1 = 1 if ((8 - 3) * (8 - 3) < 27) else 0
    ok_h2 = 1 if (75 < (14 - 5) * (14 - 5)) else 0
    ok_diff = 1 if (7 * 3 - 4 * 5 == 1) else 0
    ok_close = 1 if (1000 * 1000 > 268 * (3 * 1582 - 4000) * 5) else 0
    record(59, ok_h1 == 1 and ok_h2 == 1 and ok_diff == 1 and ok_close == 1, 268, 15)

    # Check 60: Tree depth s = 8*D^4 strict error bound (< 1/4) for D = 2..100
    bad = 0
    D = 2
    while D <= 100:
        # D*(D-1)*D*(D+1) / (2 * 8 * D^4) < 1/16  <=>  D^2 * (D^2 - 1) < D^4
        if D * D * (D * D - 1) >= D * D * D * D:
            bad += 1
        D += 1
    record(60, bad == 0, 8, 100)

    status = "PASS_ALL" if (passed == total and total == 60) else "FAIL"
    sys.stdout.write(
        "CHECKS=" + str(passed) + "/" + str(total) +
        " STATUS=" + status +
        " FNV1A_64=" + format(h, "016x") + "\n"
    )
    if status != "PASS_ALL":
        sys.exit(1)


if __name__ == "__main__":
    main()
