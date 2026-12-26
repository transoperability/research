# Exact finite checks for a non-adaptive Unif-robust k-junta lower bound
# Context: arXiv:2611.27033v1 (Chen, Ferreira Pinto Jr., Harms, Servedio), Problem 1.17
# Pure Python, standard library sys only.

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv1a_update(h, val):
    x = val & MASK64
    i = 0
    while i < 8:
        b = (x >> (8 * i)) & 255
        h = ((h ^ b) * FNV_PRIME) & MASK64
        i += 1
    return h


def popcount64(x):
    c = 0
    v = x
    while v > 0:
        v = v & (v - 1)
        c += 1
    return c


def binom_u64(n, k):
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    kk = k
    if kk > n - kk:
        kk = n - kk
    res = 1
    i = 1
    while i <= kk:
        res = (res * (n - kk + i)) // i
        i += 1
    return res


def pow_u64(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i += 1
    return res


def ceil_log2_u64(x):
    if x <= 1:
        return 0
    v = x - 1
    b = 0
    while v > 0:
        v >>= 1
        b += 1
    return b


def extract_bits(x, idxs):
    val = 0
    i = 0
    n_idx = len(idxs)
    while i < n_idx:
        if (x >> idxs[i]) & 1:
            val |= (1 << i)
        i += 1
    return val


def mask_from_idxs(idxs):
    m = 0
    i = 0
    n_idx = len(idxs)
    while i < n_idx:
        m |= (1 << idxs[i])
        i += 1
    return m


def run_suite1(neg_mode, h):
    ks = [4, 8, 12, 16, 20, 24, 32, 48, 64, 96]
    passed = 0
    c56 = 2 * pow_u64(5, 4) < pow_u64(6, 4)
    c34 = 2 * pow_u64(3, 3) < pow_u64(4, 3)
    c45 = 2 * pow_u64(4, 4) < pow_u64(5, 4)
    i = 0
    while i < 10:
        k = ks[i]
        r = k if (k & 1) == 1 else (k + 1)
        m0 = 8 * k * k
        d_star = (m0 // 5) if neg_mode == 1 else (m0 // 6)
        ok_phit = (5 * r * k <= m0 - k)
        ok_2a = (16 * d_star <= 3 * (m0 - k))
        ok_2b = (6 * (m0 - (d_star + 1)) <= 5 * m0)
        ok = ok_phit and ok_2a and ok_2b and c56 and c34 and c45
        if ok:
            passed += 1
        witness = m0 + r + d_star + (m0 - k - 5 * r * k if ok_phit else 0)
        h = fnv1a_update(h, witness)
        i += 1
    print("SUITE1_PARAM_CONTRACTIONS: %d/10" % passed)
    return passed, h


def run_suite2(h):
    cases = [
        (24, 3, 4),
        (30, 3, 5),
        (32, 5, 6),
        (36, 5, 6),
        (40, 5, 7),
        (40, 7, 7),
        (44, 7, 8),
        (48, 7, 9),
        (48, 9, 9),
        (50, 9, 9),
    ]
    passed = 0
    i = 0
    while i < 10:
        m_rem, r, d0 = cases[i]
        t = (r + 1) // 2
        den = binom_u64(m_rem, r)
        tail_num = 0
        j = t
        while j <= r:
            if j <= d0 and (r - j) <= (m_rem - d0):
                tail_num += binom_u64(d0, j) * binom_u64(m_rem - d0, r - j)
            j += 1
        c_mt = binom_u64(m_rem, t)
        c_rt = binom_u64(r, t)
        c_dt = binom_u64(d0, t)
        ok_markov = (tail_num * c_mt <= c_rt * c_dt * den)
        ok_ratio = (16 * d0 <= 3 * m_rem)
        ok_decay = (2 * tail_num * pow_u64(4, t) <= pow_u64(3, t) * den)
        if ok_markov and ok_ratio and ok_decay:
            passed += 1
        h = fnv1a_update(h, tail_num ^ den)
        i += 1
    print("SUITE2_HYPERGEOM_EXACT: %d/10" % passed)
    return passed, h


def eval_g_cube(x, j_idxs, q_cells, a_lists, signs, h_bits, r):
    u = extract_bits(x, j_idxs)
    pos = -1
    idx = 0
    n_q = len(q_cells)
    while idx < n_q:
        if q_cells[idx] == u:
            pos = idx
            break
        idx += 1
    if pos < 0:
        return h_bits[u]
    xa = extract_bits(x, a_lists[pos])
    wt = popcount64(xa ^ signs[pos])
    if 2 * wt < r:
        return h_bits[u]
    return 1 - h_bits[u]


def run_suite3(neg_mode, h):
    configs = [
        (8, [0, 1], [0, 1, 2, 3], [[2, 3, 4], [5, 6, 7], [2, 5, 7], [3, 4, 6]], [0, 2, 5, 7], [0, 1, 1, 0]),
        (8, [0, 2], [0, 1, 2, 3], [[1, 3, 4], [5, 6, 7], [1, 5, 6], [3, 4, 7]], [1, 3, 4, 6], [1, 0, 1, 0]),
        (8, [1, 3], [0, 1, 2, 3], [[0, 2, 4], [5, 6, 7], [0, 5, 7], [2, 4, 6]], [2, 5, 1, 4], [0, 0, 1, 1]),
        (9, [0, 1], [0, 1, 2, 3], [[2, 3, 4], [5, 6, 7], [2, 6, 8], [3, 5, 8]], [0, 3, 5, 6], [1, 1, 0, 0]),
        (9, [2, 5], [0, 1, 2, 3], [[0, 1, 3], [4, 6, 7], [1, 6, 8], [0, 4, 8]], [1, 2, 6, 7], [0, 1, 0, 1]),
        (9, [3, 7], [0, 1, 2, 3], [[0, 1, 2], [4, 5, 6], [0, 5, 8], [1, 4, 8]], [3, 4, 5, 2], [1, 0, 0, 1]),
        (10, [0, 1], [0, 1, 2, 3], [[2, 3, 4], [5, 6, 7], [3, 7, 8], [2, 6, 9]], [0, 1, 2, 3], [0, 1, 1, 0]),
        (10, [1, 4], [0, 1, 2, 3], [[0, 2, 3], [5, 6, 7], [2, 8, 9], [0, 5, 8]], [4, 5, 6, 7], [1, 0, 1, 1]),
        (10, [2, 6], [0, 1, 2, 3], [[0, 1, 3], [4, 5, 7], [1, 8, 9], [3, 4, 9]], [7, 2, 5, 0], [0, 0, 1, 0]),
        (10, [4, 9], [0, 1, 2, 3], [[0, 1, 2], [3, 5, 6], [1, 7, 8], [0, 5, 7]], [6, 3, 1, 4], [1, 1, 0, 1]),
    ]
    passed = 0
    r = 3
    k = 2
    ci = 0
    while ci < 10:
        n, j_idxs, q_cells, a_lists_orig, signs_orig, h_bits = configs[ci]
        if neg_mode == 2:
            a_lists = [a_lists_orig[0], a_lists_orig[0], a_lists_orig[0], a_lists_orig[0]]
            signs = [0, 0, 0, 0]
        else:
            a_lists = a_lists_orig
            signs = signs_orig
        s_pts = []
        s_vals = []
        cell_c0 = [0, 0, 0, 0]
        cell_c1 = [0, 0, 0, 0]
        inv_ok = True
        a_masks = [
            mask_from_idxs(a_lists[0]),
            mask_from_idxs(a_lists[1]),
            mask_from_idxs(a_lists[2]),
            mask_from_idxs(a_lists[3]),
        ]
        total_n = 1 << n
        x = 0
        while x < total_n:
            u = extract_bits(x, j_idxs)
            xa = extract_bits(x, a_lists[u])
            sig = signs[u]
            if xa == sig or xa == (sig ^ 7):
                gv = eval_g_cube(x, j_idxs, q_cells, a_lists, signs, h_bits, r)
                s_pts.append(x)
                s_vals.append(gv)
                if gv == 0:
                    cell_c0[u] += 1
                else:
                    cell_c1[u] += 1
                x_inv = x ^ a_masks[u]
                gv_inv = eval_g_cube(x_inv, j_idxs, q_cells, a_lists, signs, h_bits, r)
                if gv_inv != 1 - gv:
                    inv_ok = False
            x += 1
        s_len = len(s_pts)
        exp_half = 1 << (n - k - r)
        bal_ok = (s_len == 4 * 2 * exp_half)
        u = 0
        while u < 4:
            if cell_c0[u] != exp_half or cell_c1[u] != exp_half:
                bal_ok = False
            u += 1
        global_min_err = s_len + 1
        j1 = 0
        while j1 < n:
            j2 = j1 + 1
            while j2 < n:
                cnt0 = [0, 0, 0, 0]
                cnt1 = [0, 0, 0, 0]
                idx = 0
                while idx < s_len:
                    xp = s_pts[idx]
                    v = ((xp >> j1) & 1) | (((xp >> j2) & 1) << 1)
                    if s_vals[idx] == 0:
                        cnt0[v] += 1
                    else:
                        cnt1[v] += 1
                    idx += 1
                err = 0
                v = 0
                while v < 4:
                    err += cnt0[v] if cnt0[v] < cnt1[v] else cnt1[v]
                    v += 1
                if err < global_min_err:
                    global_min_err = err
                j2 += 1
            j1 += 1
        ok = inv_ok and bal_ok and (4 * global_min_err >= s_len)
        if ok:
            passed += 1
        h = fnv1a_update(h, global_min_err * 10007 + s_len)
        ci += 1
    print("SUITE3_CUBE_SOUNDNESS: %d/10" % passed)
    return passed, h


def run_suite4(h):
    cases = [
        (3, 1),
        (4, 1),
        (5, 1),
        (5, 3),
        (6, 3),
        (7, 3),
        (8, 3),
        (7, 5),
        (8, 5),
        (9, 5),
    ]
    passed = 0
    ci = 0
    while ci < 10:
        m_rem, r = cases[ci]
        a_list = []
        tot_masks = 1 << m_rem
        mask = 0
        while mask < tot_masks:
            if popcount64(mask) == r:
                a_list.append(mask)
            mask += 1
        num_a = len(a_list)
        all_uniform = True
        total_valid = 0
        w = 0
        while w < tot_masks:
            w_cnt = 0
            ai = 0
            while ai < num_a:
                am = a_list[ai]
                wa = w & am
                # Count how many sub-masks sgn subset of am satisfy wa == sgn or wa == (am ^ sgn)
                # Direct exact check via bit projection:
                # For any fixed (w, am), sgn is uniquely determined up to complement on am (2 choices)
                # Verify by scanning all 2^r patterns explicitly:
                sub_cnt = 0
                pat = 0
                n_pat = 1 << r
                # Extract r-bit projection of w on am
                w_proj = 0
                bit_pos = 0
                b = 0
                while b < m_rem:
                    if (am >> b) & 1:
                        if (w >> b) & 1:
                            w_proj |= (1 << bit_pos)
                        bit_pos += 1
                    b += 1
                inv_mask = n_pat - 1
                while pat < n_pat:
                    if w_proj == pat or w_proj == (pat ^ inv_mask):
                        sub_cnt += 1
                    pat += 1
                if sub_cnt != 2:
                    all_uniform = False
                w_cnt += sub_cnt
                ai += 1
            if w_cnt != 2 * num_a:
                all_uniform = False
            total_valid += w_cnt
            w += 1
        ok = all_uniform and (num_a == binom_u64(m_rem, r)) and (total_valid == tot_masks * 2 * num_a)
        if ok:
            passed += 1
        h = fnv1a_update(h, total_valid ^ (2 * num_a))
        ci += 1
    print("SUITE4_PHASE1_BIJECTION: %d/10" % passed)
    return passed, h


def tv_bound_ok(k, s, q):
    e6 = k // 6
    lhs = (s * s * 16 + q * 16 + s * q * 40) * 4
    rhs = 1 << (e6 + 4)
    return lhs < rhs


def run_suite5(neg_mode, h):
    ks = [48, 54, 60, 66, 72, 84, 96, 108, 120, 144]
    passed = 0
    prev_m = 0
    i = 0
    while i < 10:
        k = ks[i]
        m0 = 8 * k * k
        bits_m0 = ceil_log2_u64(m0 + 1)
        # Soundness check: k * bits_m0 + 16 < L / 4 = 2^(k/2 - 2)
        # Since k >= 48, k/2 - 2 >= 22, so 2^(k/2 - 2) >= 4194304 >> k * bits_m0 + 16
        l_quarter = 1 << ((k // 2) - 2) if k <= 120 else (1 << 58)
        ok_sound = (k * bits_m0 + 16 < l_quarter)
        # Binary search exact M_max(k) where s = q = M satisfies Lean thm16 TV inequality
        lo = 1
        hi = 1 << ((k // 12) + 2)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if tv_bound_ok(k, mid, mid):
                lo = mid
            else:
                hi = mid - 1
        m_max = lo
        m_cert = 1 << ((k // 12) - 3)
        test_m = (m_max + 1) if neg_mode == 3 else m_max
        ok_tv = tv_bound_ok(k, test_m, test_m) and (not tv_bound_ok(k, m_max + 1, m_max + 1))
        ok_exp = (m_max >= m_cert) and (m_max >= prev_m)
        if ok_sound and ok_tv and ok_exp:
            passed += 1
        prev_m = m_max
        h = fnv1a_update(h, m_max * 65537 + k)
        i += 1
    print("SUITE5_TV_LADDER: %d/10" % passed)
    return passed, h


def run_suite6(h):
    # Concrete finite-cube coupling + adaptive binary-search coordinate recovery
    configs = [
        (8, [0, 1], [1, 3], [[2, 3, 4], [5, 6, 7]], [0, 5], [0, 1, 1, 0], 12, 111),
        (8, [0, 2], [0, 3], [[1, 3, 4], [5, 6, 7]], [2, 6], [1, 0, 0, 1], 36, 229),
        (8, [1, 3], [1, 2], [[0, 2, 4], [5, 6, 7]], [1, 4], [0, 1, 0, 1], 19, 136),
        (9, [0, 1], [0, 2], [[2, 3, 4], [5, 6, 7]], [3, 7], [1, 0, 1, 0], 28, 354),
        (9, [1, 4], [1, 3], [[0, 2, 3], [5, 6, 8]], [5, 2], [0, 0, 1, 1], 14, 434),
        (9, [2, 5], [0, 3], [[0, 1, 3], [4, 6, 8]], [6, 1], [1, 1, 0, 0], 68, 228),
        (10, [0, 1], [1, 2], [[2, 3, 4], [5, 6, 7]], [0, 3], [0, 1, 0, 1], 13, 226),
        (10, [1, 5], [0, 2], [[0, 2, 3], [6, 7, 8]], [4, 5], [1, 0, 1, 0], 68, 704),
        (10, [2, 6], [1, 3], [[0, 1, 3], [4, 5, 9]], [7, 2], [0, 1, 1, 0], 11, 580),
        (10, [3, 7], [0, 1], [[0, 1, 2], [4, 5, 8]], [1, 6], [1, 0, 0, 1], 16, 40),
    ]
    passed = 0
    r = 3
    t = 2
    ci = 0
    while ci < 10:
        n, j_idxs, q_cells, a_lists, signs, h_bits, x_seed0, x_seed1 = configs[ci]
        # Construct exact valid sample points x_s0 in S_{q_cells[0]} and x_s1 in S_{q_cells[1]}
        x_s = [0, 0]
        seeds = [x_seed0, x_seed1]
        si = 0
        while si < 2:
            x0 = seeds[si]
            u_target = q_cells[si]
            # Force J bits to u_target
            b = 0
            while b < 2:
                if (u_target >> b) & 1:
                    x0 |= (1 << j_idxs[b])
                else:
                    x0 &= ~(1 << j_idxs[b])
                b += 1
            # Force A_{u_target} bits to signs[si] (if si==0) or ~signs[si] (if si==1)
            pat = signs[si] if si == 0 else (signs[si] ^ 7)
            b = 0
            while b < r:
                if (pat >> b) & 1:
                    x0 |= (1 << a_lists[si][b])
                else:
                    x0 &= ~(1 << a_lists[si][b])
                b += 1
            x_s[si] = x0
            si += 1
        # Build coupled YES truth table h_tilde matching g at x_s[0] and x_s[1]
        h_tilde = [h_bits[0], h_bits[1], h_bits[2], h_bits[3]]
        si = 0
        while si < 2:
            u_t = q_cells[si]
            h_tilde[u_t] = eval_g_cube(x_s[si], j_idxs, q_cells, a_lists, signs, h_bits, r)
            si += 1
        # Verify coupling identity across ALL 2^n queries y
        a_masks = [mask_from_idxs(a_lists[0]), mask_from_idxs(a_lists[1])]
        coup_ok = True
        mismatch_cnt = 0
        total_n = 1 << n
        y = 0
        while y < total_n:
            uy = extract_bits(y, j_idxs)
            gy = eval_g_cube(y, j_idxs, q_cells, a_lists, signs, h_bits, r)
            fy = h_tilde[uy]
            if gy != fy:
                mismatch_cnt += 1
            if uy != q_cells[0] and uy != q_cells[1]:
                if gy != fy:
                    coup_ok = False
            else:
                si = 0 if uy == q_cells[0] else 1
                dist_a = popcount64((y ^ x_s[si]) & a_masks[si])
                expect_diff = (dist_a >= t)
                if (gy != fy) != expect_diff:
                    coup_ok = False
            y += 1
        # Verify exact sample agreement
        if eval_g_cube(x_s[0], j_idxs, q_cells, a_lists, signs, h_bits, r) != h_tilde[q_cells[0]]:
            coup_ok = False
        if eval_g_cube(x_s[1], j_idxs, q_cells, a_lists, signs, h_bits, r) != h_tilde[q_cells[1]]:
            coup_ok = False
        # Adaptive binary-search coordinate recovery on non-qualifying cells (witnessing O~(k) adaptive tester!)
        # Find two points y0, y1 outside Q with g(y0) != g(y1)
        non_q = []
        u = 0
        while u < 4:
            if u != q_cells[0] and u != q_cells[1]:
                non_q.append(u)
            u += 1
        # Ensure we find a pair (y_lo, y_hi) outside Q with differing g values; if h_bits agree on non_q, use a pair with differing f_tilde
        y_lo = 0
        y_hi = 0
        found_pair = False
        y = 0
        while y < total_n and not found_pair:
            uy = extract_bits(y, j_idxs)
            if uy == non_q[0]:
                # Flip J bits to non_q[1]
                y2 = y
                b = 0
                while b < 2:
                    if (non_q[1] >> b) & 1:
                        y2 |= (1 << j_idxs[b])
                    else:
                        y2 &= ~(1 << j_idxs[b])
                    b += 1
                if h_tilde[non_q[0]] != h_tilde[non_q[1]]:
                    y_lo = y
                    y_hi = y2
                    found_pair = True
                else:
                    # Use a pair where one is non_q[0] and one is q_cells[0] with opposite h_tilde
                    target_u = q_cells[0] if h_tilde[q_cells[0]] != h_tilde[non_q[0]] else q_cells[1]
                    y2 = y
                    b = 0
                    while b < 2:
                        if (target_u >> b) & 1:
                            y2 |= (1 << j_idxs[b])
                        else:
                            y2 &= ~(1 << j_idxs[b])
                        b += 1
                    if h_tilde[target_u] != h_tilde[non_q[0]]:
                        y_lo = y
                        y_hi = y2
                        found_pair = True
            y += 1
        # Binary search over differing coordinates between y_lo and y_hi on f_tilde (pure k-junta oracle)
        diff_coords = []
        b = 0
        while b < n:
            if ((y_lo >> b) & 1) != ((y_hi >> b) & 1):
                diff_coords.append(b)
            b += 1
        lo_idx = 0
        hi_idx = len(diff_coords)
        cur_x = y_lo
        cur_val = h_tilde[extract_bits(cur_x, j_idxs)]
        ad_queries = 0
        while hi_idx - lo_idx > 1:
            mid_idx = (lo_idx + hi_idx) // 2
            test_x = cur_x
            bi = lo_idx
            while bi < mid_idx:
                test_x ^= (1 << diff_coords[bi])
                bi += 1
            ad_queries += 1
            tval = h_tilde[extract_bits(test_x, j_idxs)]
            if tval != cur_val:
                hi_idx = mid_idx
            else:
                cur_x = test_x
                lo_idx = mid_idx
        recovered_j = diff_coords[lo_idx]
        rec_ok = found_pair and (recovered_j == j_idxs[0] or recovered_j == j_idxs[1]) and (ad_queries <= ceil_log2_u64(n))
        if coup_ok and rec_ok and mismatch_cnt > 0:
            passed += 1
        h = fnv1a_update(h, mismatch_cnt * 131 + recovered_j * 17 + ad_queries)
        ci += 1
    print("SUITE6_COUPLING_AND_ADAPTIVE: %d/10" % passed)
    return passed, h


def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    h = FNV_OFFSET
    p1, h = run_suite1(neg_mode, h)
    p2, h = run_suite2(h)
    p3, h = run_suite3(neg_mode, h)
    p4, h = run_suite4(h)
    p5, h = run_suite5(neg_mode, h)
    p6, h = run_suite6(h)
    tot = p1 + p2 + p3 + p4 + p5 + p6
    print("TOTAL: %d/60" % tot)
    print("FNV1A_64: %016x" % h)
    if tot == 60:
        print("STATUS: PASS_ALL")
        sys.exit(0)
    else:
        print("STATUS: FAIL")
        sys.exit(1)


if __name__ == "__main__":
    main()
