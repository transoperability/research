"""
Pure-integer, zero-division, argument-free, read-only verification script for:
"The delta = 10 Even-Weight Relation Code Classification, First Appearance of
Dimension k_R = 5 and Seven Isospectral Pairs, and Sharp Depth-10 Analytic
Exclusions n_0(12) <= 46, n_0(14) <= 91, and n_0(15) <= 129 = 2^7 + 1"
(Version 1.0.0, 16 December 2026).

All arithmetic uses exact Python arbitrary-precision integers with zero
floating-point operations, zero `/` or `//` operators, zero `assert`
statements, and zero file I/O.
"""

import sys


def fail(msg):
    sys.stdout.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def bit_len(x):
    n = 0
    while x:
        x >>= 1
        n += 1
    return n


def int_divmod(a, b):
    if b <= 0:
        fail("non-positive divisor")
    if a < 0:
        fail("negative dividend")
    q = 0
    rem = a
    shift = 0
    while (b << (shift + 1)) <= rem:
        shift += 1
    while shift >= 0:
        shifted = b << shift
        if shifted <= rem:
            rem -= shifted
            q |= (1 << shift)
        shift -= 1
    return q, rem


def dual_weight_dist(delta, basis):
    dist = [0] * (delta + 1)
    for v_vec in range(1 << delta):
        ok = True
        for b in basis:
            if (popcount(v_vec & b) & 1) != 0:
                ok = False
                break
        if ok:
            dist[popcount(v_vec)] += 1
    return (tuple(dist), delta - len(basis))


def code_weight_dist(delta, basis):
    span = [0]
    for b in basis:
        span = span + [s ^ b for s in span]
    dist = [0] * (delta + 1)
    for s in span:
        dist[popcount(s)] += 1
    return tuple(dist)


def canonical_code_form(delta, basis):
    k = len(basis)
    if k == 0:
        return (0,) * delta
    cols = []
    for j in range(delta):
        v = 0
        for i in range(k):
            if (basis[i] >> j) & 1:
                v |= (1 << i)
        cols.append(v)
    mult = {}
    for c in cols:
        if c != 0:
            mult[c] = mult.get(c, 0) + 1
    nz_vals = sorted(mult.keys())
    max_m0 = max(mult.values())
    best = [None]

    def rec_cols(chosen_cols, rref_rows):
        d = len(chosen_cols)
        if d == k:
            mat = [0] * k
            inv = [1 << i for i in range(k)]
            for r_idx in range(k):
                row = 0
                for c_idx in range(k):
                    if (chosen_cols[c_idx] >> r_idx) & 1:
                        row |= (1 << c_idx)
                mat[r_idx] = row
            for col in range(k):
                piv = -1
                for r_idx in range(col, k):
                    if (mat[r_idx] >> col) & 1:
                        piv = r_idx
                        break
                if piv == -1:
                    return
                if piv != col:
                    mat[col], mat[piv] = mat[piv], mat[col]
                    inv[col], inv[piv] = inv[piv], inv[col]
                for r_idx in range(k):
                    if r_idx != col and ((mat[r_idx] >> col) & 1):
                        mat[r_idx] ^= mat[col]
                        inv[r_idx] ^= inv[col]
            transformed = []
            for v in cols:
                nv = 0
                for r_idx in range(k):
                    if popcount(inv[r_idx] & v) & 1:
                        nv |= (1 << r_idx)
                transformed.append(nv)
            transformed.sort()
            t_tup = tuple(transformed)
            if best[0] is None or t_tup < best[0]:
                best[0] = t_tup
            return
        if d == 0:
            cand_v = [v for v in nz_vals if mult[v] == max_m0]
        elif d == 1:
            rem_m = max(mult[v] for v in nz_vals if v != chosen_cols[0])
            cand_v = [v for v in nz_vals if v != chosen_cols[0] and mult[v] == rem_m]
        else:
            cand_v = nz_vals
        for v in cand_v:
            x = v
            for rr in rref_rows:
                msb = bit_len(rr) - 1
                if (x >> msb) & 1:
                    x ^= rr
            if x == 0:
                continue
            rec_cols(chosen_cols + (v,), rref_rows + (x,))

    rec_cols((), ())
    return best[0]


def generate_delta_types(delta, max_k, exp_cands, exp_counts, exp_dual):
    cands = []
    for x in range(1, 1 << delta):
        w = popcount(x)
        if w >= 4 and (w & 1) == 0:
            cands.append(x)
    if len(cands) != exp_cands:
        fail("unexpected candidate count for delta=" + str(delta))

    levels = {0: {canonical_code_form(delta, ()): ()}}
    for k in range(max_k):
        nxt = {}
        for _, basis in levels[k].items():
            span = [0]
            for b in basis:
                span = span + [s ^ b for s in span]
            span_set = set(span)
            for c in cands:
                if c in span_set:
                    continue
                is_min = True
                valid = True
                for s in span:
                    x = s ^ c
                    if x < c:
                        is_min = False
                        break
                    if x != 0:
                        wx = popcount(x)
                        if wx < 4 or (wx & 1) != 0:
                            valid = False
                            break
                if not is_min or not valid:
                    continue
                nb = basis + (c,)
                cf = canonical_code_form(delta, nb)
                if cf not in nxt:
                    nxt[cf] = nb
        levels[k + 1] = nxt

    counts = [len(levels[k]) for k in range(max_k + 1)]
    if counts != exp_counts:
        fail("unexpected class counts for delta=" + str(delta) + ": " + str(counts))

    dual_map = {}
    for k in range(max_k + 1):
        for cf, basis in levels[k].items():
            dw = dual_weight_dist(delta, basis)
            wd = code_weight_dist(delta, basis)
            dual_map.setdefault((k, dw), []).append((cf, basis, wd))
    if len(dual_map) != exp_dual:
        fail("unexpected dual type count for delta=" + str(delta) + ": " + str(len(dual_map)))

    types_sorted = sorted([key[1] for key in dual_map.keys()], key=lambda x: (-x[1], x[0]))
    return types_sorted, dual_map, levels


def mu_disc(length, s1):
    if length == 0:
        return 0
    q0, rho = int_divmod(s1, length)
    return (length - rho) * q0 * q0 + rho * (q0 + 1) * (q0 + 1)


def psi_box(length, s1, s2, bound):
    if length == 0:
        return 0
    if s1 > length * bound:
        return -1
    if s1 == length * bound:
        if s2 == length * bound * bound:
            return length * bound * bound * bound
        return -1
    num = bound * s1 - s2
    den = length * bound - s1
    if num <= 0:
        q = 0
    else:
        q, _ = int_divmod(num, den)
        if q >= bound:
            q = bound - 1
    return (
        (bound + 2 * q + 1) * s2
        - (bound * (2 * q + 1) + q * (q + 1)) * s1
        + length * bound * q * (q + 1)
    )


def max_psi_sum(r, n, w, t, bound):
    m = (1 << r) - 1 - n
    s1_s = w * t
    s1_bar = ((1 << (r - 1)) - w) * t
    if s1_s > n * bound or s1_bar > m * bound:
        return -1
    s2 = t * (t + 1) * (1 << (r - 2))
    lo = mu_disc(n, s1_s)
    hi = s2 - mu_disc(m, s1_bar)
    if lo > hi:
        return -1
    while lo < hi:
        mid = (lo + hi) >> 1
        f_mid = psi_box(n, s1_s, mid, bound) + psi_box(m, s1_bar, s2 - mid, bound)
        f_next = psi_box(n, s1_s, mid + 1, bound) + psi_box(m, s1_bar, s2 - mid - 1, bound)
        if f_next >= f_mid:
            lo = mid + 1
        else:
            hi = mid
    return psi_box(n, s1_s, lo, bound) + psi_box(m, s1_bar, s2 - lo, bound)


def qk_cross(q_k, s_k, m_k):
    if q_k == 0:
        return 0
    return 2 * mu_disc(q_k, s_k) - 2 * m_k * s_k + q_k * m_k * m_k


def min_weighted_cross(qs, ms, los, his, s1_ext, weights):
    d = len(qs)
    s = [qs[k] * los[k] for k in range(d)]
    s_max = [qs[k] * his[k] for k in range(d)]
    rem = s1_ext - sum(s)
    if rem < 0 or s1_ext > sum(s_max):
        return None
    for _ in range(rem):
        best_k = -1
        best_d = None
        for k in range(d):
            if s[k] < s_max[k]:
                if weights[k] == 0:
                    md = 0
                else:
                    md = weights[k] * (
                        qk_cross(qs[k], s[k] + 1, ms[k]) - qk_cross(qs[k], s[k], ms[k])
                    )
                if best_d is None or md < best_d:
                    best_d = md
                    best_k = k
        s[best_k] += 1
    total = 0
    for k in range(d):
        total += weights[k] * qk_cross(qs[k], s[k], ms[k])
    return total


LCM_TAB = {1: 1, 2: 2, 3: 6, 4: 12, 5: 60, 6: 60, 7: 420, 8: 840, 9: 2520, 10: 2520}


def delta_type_excess(r, n, w, t, delta, b_max, mult_vec, shift):
    if r < shift + 1 or t <= delta:
        return -1
    unit = 1 << (r - 1 - shift)
    ns_cap = [mult_vec[k] * unit - (1 if k == 0 else 0) for k in range(delta + 1)]

    pigeonhole_impossible = True
    for iota in (0, 1):
        rhs_p = 2 * (n - iota) - delta * w - (2 * ns_cap[0] + ns_cap[1])
        if rhs_p <= 0:
            pigeonhole_impossible = False
            break
        min_p01 = (rhs_p + 1) >> 1
        if min_p01 * (t - delta) <= w * t - iota * (t - delta):
            pigeonhole_impossible = False
            break
    if pigeonhole_impossible:
        return 1

    t_low = delta * (t * (t - 1) * (1 << (r - 3)) - (t - delta) * (t - delta))
    ms = [t - delta + 2 * k for k in range(delta + 1)]
    los = [max(k, ms[k] - b_max) for k in range(delta + 1)]
    his = [min(t, b_max, ms[k]) for k in range(delta + 1)]
    weights = [delta - k for k in range(delta + 1)]
    pair_cost = [weights[k] * ((ms[k] * ms[k] + (ms[k] & 1)) >> 1) for k in range(delta + 1)]
    pair_cost2 = [weights[k] * ms[k] * ms[k] for k in range(delta + 1)]
    ul2 = sum(ns_cap[k] * pair_cost2[k] for k in range(delta + 1))
    if ul2 > 2 * t_low:
        return 1

    L = LCM_TAB[delta]
    inv_w = [int_divmod(L, delta - k)[0] for k in range(delta)]
    gap2 = ul2 - 2 * t_low

    best_exc = None

    def dfs_n(k, rem_n, rem_sum, cur_n):
        if k == 0:
            if rem_sum == 0 and 0 <= rem_n <= 2 * ns_cap[0]:
                yield [rem_n] + cur_n
            return
        if ns_cap[k] == 0:
            for tail in dfs_n(k - 1, rem_n, rem_sum, [0] + cur_n):
                yield tail
            return
        q_lim, _ = int_divmod(rem_sum, k)
        max_nk = min(rem_n, q_lim, 2 * ns_cap[k])
        for nk in range(max_nk + 1):
            for tail in dfs_n(k - 1, rem_n - nk, rem_sum - k * nk, [nk] + cur_n):
                yield tail

    def dfs_p(k, ns_arr, rem_s1, cur_p):
        if k == delta + 1:
            yield cur_p, rem_s1
            return
        nk = ns_arr[k]
        mk = ms[k]
        min_pk = max(0, nk - ns_cap[k])
        q_s1, _ = int_divmod(rem_s1, mk)
        max_pk = min(nk >> 1, q_s1)
        for pk in range(min_pk, max_pk + 1):
            qk = nk - 2 * pk
            rk = ns_cap[k] - pk - qk
            if rk >= 0:
                new_rem = rem_s1 - pk * mk
                if new_rem >= qk * los[k]:
                    for tail in dfs_p(k + 1, ns_arr, new_rem, cur_p + [(pk, qk, rk)]):
                        yield tail

    for iota in (0, 1):
        s1_init = w * t - iota * (t - delta)
        if s1_init < 0:
            continue
        for ns_arr in dfs_n(delta, n - iota, delta * w, []):
            for pqr, s1_ext in dfs_p(0, ns_arr, s1_init, []):
                w_inv = 0
                m_star = 0
                for k in range(delta):
                    qk = pqr[k][1]
                    w_inv += qk * inv_w[k]
                    m_star += qk * ms[k]
                if w_inv > 0 and m_star > 2 * s1_ext:
                    diff = m_star - 2 * s1_ext
                    if w_inv * gap2 + L * diff * diff > 0:
                        if best_exc is None or 1 < best_exc:
                            best_exc = 1
                        continue
                qs = [pqr[k][1] for k in range(delta + 1)]
                v_cross = min_weighted_cross(qs, ms, los, his, s1_ext, weights)
                if v_cross is None:
                    continue
                base = 0
                for k in range(delta + 1):
                    pk, _, rk = pqr[k]
                    base += (pk + rk) * pair_cost[k]
                exc = base + v_cross - t_low
                if best_exc is None or exc < best_exc:
                    best_exc = exc
                    if best_exc <= 0:
                        return best_exc
    if best_exc is None:
        return 1
    return best_exc


TYPES = {
    1: [((1, 1), 1)],
    2: [((1, 2, 1), 2)],
    3: [((1, 3, 3, 1), 3)],
    4: [((1, 4, 6, 4, 1), 4), ((1, 0, 6, 0, 1), 3)],
    5: [((1, 5, 10, 10, 5, 1), 5), ((1, 1, 6, 6, 1, 1), 4)],
    6: [
        ((1, 6, 15, 20, 15, 6, 1), 6),
        ((1, 2, 7, 12, 7, 2, 1), 5),
        ((1, 0, 15, 0, 15, 0, 1), 5),
        ((1, 0, 3, 8, 3, 0, 1), 4),
    ],
    7: [
        ((1, 7, 21, 35, 35, 21, 7, 1), 7),
        ((1, 3, 9, 19, 19, 9, 3, 1), 6),
        ((1, 1, 15, 15, 15, 15, 1, 1), 6),
        ((1, 1, 3, 11, 11, 3, 1, 1), 5),
        ((1, 0, 6, 9, 9, 6, 0, 1), 5),
        ((1, 0, 0, 7, 7, 0, 0, 1), 4),
    ],
    8: [
        ((1, 8, 28, 56, 70, 56, 28, 8, 1), 8),
        ((1, 4, 12, 28, 38, 28, 12, 4, 1), 7),
        ((1, 2, 16, 30, 30, 30, 16, 2, 1), 7),
        ((1, 0, 28, 0, 70, 0, 28, 0, 1), 7),
        ((1, 2, 4, 14, 22, 14, 4, 2, 1), 6),
        ((1, 1, 6, 15, 18, 15, 6, 1, 1), 6),
        ((1, 0, 12, 0, 38, 0, 12, 0, 1), 6),
        ((1, 0, 8, 16, 14, 16, 8, 0, 1), 6),
        ((1, 1, 0, 7, 14, 7, 0, 1, 1), 5),
        ((1, 0, 4, 0, 22, 0, 4, 0, 1), 5),
        ((1, 0, 2, 8, 10, 8, 2, 0, 1), 5),
        ((1, 0, 0, 0, 14, 0, 0, 0, 1), 4),
    ],
}


def next_pow2_minus1(z):
    p = 1
    while p - 1 < z:
        p <<= 1
    return p - 1


def s2_case2_subspace_rigidity(r, n, w, t, depth):
    extra_pair = t * t - mu_disc(2, t)
    m = (1 << r) - 1 - n
    best = None
    for iota in (0, 1):
        max_p = (n - iota) >> 1
        for p in range(max_p + 1):
            q = n - iota - 2 * p
            m_rem = m - 1 + iota - q
            if m_rem < 0 or (m_rem & 1) == 1:
                continue
            s1_ext = (w - iota - p) * t
            if s1_ext < 0:
                continue
            base_int = (
                t * t
                + mu_disc(2 * p, p * t)
                + mu_disc(m_rem, (m_rem >> 1) * t)
            )
            max_z_int = p + (m_rem >> 1)
            for n_nz in range(q + 1):
                for k_t in range(n_nz + 1):
                    rem_cnt = n_nz - k_t
                    rem_sum = s1_ext - k_t * t
                    if rem_sum < rem_cnt * (depth + 1):
                        continue
                    if rem_sum > rem_cnt * (t - depth - 1):
                        continue
                    z_cross = (q - n_nz) + k_t
                    z_tot = next_pow2_minus1(z_cross)
                    z_int = z_tot - z_cross
                    if z_int > max_z_int:
                        continue
                    s2_cross = (
                        2 * (k_t * t * t + mu_disc(rem_cnt, rem_sum))
                        - 2 * t * s1_ext
                        + q * t * t
                    )
                    total = base_int + z_int * extra_pair + s2_cross
                    if best is None or total < best:
                        best = total
    if best is None:
        return t * (t + 1) * (1 << (r - 2)) + 1
    return best


def continuous_2nd_moment_cap(r, n, w):
    m = (1 << r) - 1 - n
    h = 1 << (r - 1)
    num = n * m * (1 << (r - 2))
    den = (m * w * w) + (n * (h - w) * (h - w)) - n * m * (1 << (r - 2))
    if den <= 0:
        fail("continuous 2nd moment denominator non-positive")
    q, rem = int_divmod(num, den)
    if rem == 0:
        return q - 1
    return q


def certify_pair(r, n, max_depth):
    tc = continuous_2nd_moment_cap(r, n, 3)
    max_d = 0
    for t in range(n, tc + 1):
        s2 = t * (t + 1) * (1 << (r - 2))
        s3 = t * t * (t + 3) * (1 << (r - 3))
        d_req = None
        for d in range(1, max_depth + 1):
            c1 = s3 - max_psi_sum(r, n, 3, t, t - d - 1)
            c2 = s2_case2_subspace_rigidity(r, n, 3, t, d) - s2
            if c1 > 0 and c2 > 0:
                d_req = d
                break
        if d_req is None:
            fail("Case1/2 failed at r=" + str(r) + " n=" + str(n) + " t=" + str(t))
        if d_req > max_d:
            max_d = d_req
        for dd in range(1, d_req + 1):
            for mv, sh in TYPES[dd]:
                if delta_type_excess(r, n, 3, t, dd, t, mv, sh) <= 0:
                    fail(
                        "Case3 survived at r="
                        + str(r)
                        + " n="
                        + str(n)
                        + " t="
                        + str(t)
                        + " delta="
                        + str(dd)
                    )
    return max_d, tc


def main():
    # Generate delta=9 (19 classes -> 18 dual types) and delta=10 (43 classes -> 36 dual types)
    types9, _, _ = generate_delta_types(9, 5, 219, [1, 3, 6, 6, 3, 0], 18)
    types10, dual_map10, levels10 = generate_delta_types(
        10, 6, 466, [1, 4, 9, 14, 12, 3, 0], 36
    )
    TYPES[9] = types9
    TYPES[10] = types10

    # Verify sphere-packing obstruction for k_R=6 at delta=10: 2^6 * (1 + 9) = 640 > 512 = 2^9
    if (1 << 6) * (1 + 9) <= (1 << 9):
        fail("sphere-packing obstruction check failed")

    # Verify exactly 7 isospectral pairs (4 at k_R=3, 3 at k_R=4)
    iso_k3 = 0
    iso_k4 = 0
    for (k, _), lst in dual_map10.items():
        if len(lst) > 1:
            if len(lst) != 2:
                fail("unexpected isospectral multiplicity")
            if k == 3:
                iso_k3 += 1
            elif k == 4:
                iso_k4 += 1
            else:
                fail("unexpected isospectral dimension k=" + str(k))
    if iso_k3 != 4 or iso_k4 != 3:
        fail("expected 4 k=3 and 3 k=4 isospectral pairs")

    # Verify the 3 extremal k_R=5 classes, including the unique formally self-dual [10,5,4] code
    fsd_found = 0
    for cf, basis in levels10[5].items():
        wd = code_weight_dist(10, basis)
        dw, sh = dual_weight_dist(10, basis)
        if sh != 5:
            fail("unexpected shift for k=5")
        if wd == dw:
            if wd != (1, 0, 0, 0, 15, 0, 15, 0, 0, 0, 1):
                fail("unexpected formally self-dual enumerator")
            # Confirm not strictly self-dual (Gram matrix G G^T != 0 mod 2)
            nonzero_gram = False
            for a in basis:
                for b in basis:
                    if (popcount(a & b) & 1) != 0:
                        nonzero_gram = True
            if not nonzero_gram:
                fail("expected formally self-dual code not to be strictly self-dual")
            fsd_found += 1
    if fsd_found != 1:
        fail("expected unique formally self-dual [10,5,4] code")

    sys.stdout.write(
        "[OK] Theorem 2.1: delta=10 classification verified: 43 classes (1,4,9,14,12,3,0), 36 dual types, 7 isospectral pairs (4 at k=3, 3 at k=4), unique formally self-dual [10,5,4] code\n"
    )

    # Theorem 3.1: r = 12 sharp depth-10 exclusion of [46, 34, >= 3] and negative control [45, 33, >= 3]
    d12_46, tc12_46 = certify_pair(12, 46, 10)
    if d12_46 != 10 or tc12_46 != 113:
        fail("unexpected r=12 n=46 result")
    # Negative control at r=12 n=45: t=45 passes, t in [52,56] fails Case 2 (subspace halving 3t >= 14*11 = 154)
    exp_r12_45 = {45: 19712, 51: 32000, 52: -3800, 53: -1900, 54: -1968, 55: 0, 56: 0, 57: 2048}
    for t_val, exp_c2 in exp_r12_45.items():
        s2 = t_val * (t_val + 1) * (1 << 10)
        got = s2_case2_subspace_rigidity(12, 45, 3, t_val, 10) - s2
        if got != exp_c2:
            fail("r=12 n=45 t=" + str(t_val) + " expected " + str(exp_c2) + " got " + str(got))
    sys.stdout.write(
        "[OK] Theorem 3.1: r=12 [46,34,>=3] excluded at D=10 (tc=113) => n_0(12) <= 46; negative control [45,33,>=3] non-monotone window t in [52,56] verified\n"
    )

    # Theorem 3.2: r = 14 sharp depth-10 exclusion of [92,78,>=3] and [91,77,>=3] => n_0(14) <= 91
    d14_92, tc14_92 = certify_pair(14, 92, 10)
    d14_91, tc14_91 = certify_pair(14, 91, 10)
    if d14_92 != 10 or tc14_92 != 200 or d14_91 != 10 or tc14_91 != 202:
        fail("unexpected r=14 n=92,91 result")
    # Verify resolution of D=9 negative window at n=92 (t=97,98) and cliff shift to t=107
    exp_r14_92 = {97: 208896, 98: 213248, 106: 284928, 107: 36572}
    for t_val, exp_c2 in exp_r14_92.items():
        s2 = t_val * (t_val + 1) * (1 << 12)
        got = s2_case2_subspace_rigidity(14, 92, 3, t_val, 10) - s2
        if got != exp_c2:
            fail("r=14 n=92 D=10 t=" + str(t_val) + " mismatch")
    # Negative control at r=14 n=90: Case 1 fails at t=90 (-230220)
    s3_90 = 90 * 90 * 93 * (1 << 11)
    c1_90 = s3_90 - max_psi_sum(14, 90, 3, 90, 90 - 11)
    if c1_90 != -230220:
        fail("expected c1=-230220 at r=14 n=90 t=90 D=10, got " + str(c1_90))
    sys.stdout.write(
        "[OK] Theorem 3.2: r=14 [92,78,>=3] (tc=200) and [91,77,>=3] (tc=202) excluded at D=10 => n_0(14) <= 91; negative control [90,76,>=3] c1=-230220 verified\n"
    )

    # Theorem 3.3: r = 15 sharp universal-wall +1 analytic exclusion: n_0(15) <= 129 = 2^7 + 1
    if continuous_2nd_moment_cap(15, 186, 3) >= 186:
        fail("expected continuous 2nd moment exclusion at r=15 n=186")
    if continuous_2nd_moment_cap(15, 185, 3) != 187:
        fail("expected t_cont(15,185)=187")

    exp_r15_ladder = {129: 10, 130: 9, 131: 6, 132: 5, 133: 2}
    for n_val in range(129, 186):
        d_req, _ = certify_pair(15, n_val, 10)
        exp_d = exp_r15_ladder.get(n_val, 1)
        if d_req != exp_d:
            fail("r=15 n=" + str(n_val) + " expected max_D=" + str(exp_d) + " got " + str(d_req))
    # Negative control at r=15 n=128 (universal odd-redundancy Case-2 wall)
    s2_128 = 128 * 129 * (1 << 13)
    c2_128 = s2_case2_subspace_rigidity(15, 128, 3, 128, 10) - s2_128
    if c2_128 != 0:
        fail("expected exact Case-2 wall c2=0 at r=15 n=128 D=10, got " + str(c2_128))
    sys.stdout.write(
        "[OK] Theorem 3.3: r=15 analytic exclusion verified for all n in [129,185] (max_D: 134..185->1, 133->2, 132->5, 131->6, 130->9, 129->10) and n>=186 by 2nd moment => n_0(15) <= 129 = 2^7 + 1 (wall c2=0 at n=128 verified)\n"
    )
    sys.stdout.write("ALL_DELTA10_R12_R14_R15_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
