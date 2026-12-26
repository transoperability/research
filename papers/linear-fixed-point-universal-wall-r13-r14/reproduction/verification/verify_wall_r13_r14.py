"""
Pure-integer, zero-division, argument-free, read-only verification script for:
"The Universal Odd-Redundancy Case-2 Subspace-Rigidity Wall, Sharp
Sieve-Functional Exclusion at Redundancy 13, and the Non-Monotone Threshold
Window at Redundancy 14"
(Version 1.0.2, 22 December 2026).

All arithmetic uses exact Python arbitrary-precision integers with zero
floating-point operations, zero `/` or `//` operators, zero `assert`
statements, and zero file I/O.
"""

import sys
from itertools import permutations


def fail(msg):
    sys.stdout.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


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
    nz_vals = sorted(set(c for c in cols if c != 0))
    best = None
    for sub in permutations(nz_vals, k):
        mat = [0] * k
        inv = [1 << i for i in range(k)]
        for r_idx in range(k):
            row = 0
            for c_idx in range(k):
                if (sub[c_idx] >> r_idx) & 1:
                    row |= (1 << c_idx)
            mat[r_idx] = row
        ok = True
        for col in range(k):
            piv = -1
            for r_idx in range(col, k):
                if (mat[r_idx] >> col) & 1:
                    piv = r_idx
                    break
            if piv == -1:
                ok = False
                break
            if piv != col:
                mat[col], mat[piv] = mat[piv], mat[col]
                inv[col], inv[piv] = inv[piv], inv[col]
            for r_idx in range(k):
                if r_idx != col and ((mat[r_idx] >> col) & 1):
                    mat[r_idx] ^= mat[col]
                    inv[r_idx] ^= inv[col]
        if not ok:
            continue
        transformed = []
        for v in cols:
            nv = 0
            for r_idx in range(k):
                if popcount(inv[r_idx] & v) & 1:
                    nv |= (1 << r_idx)
            transformed.append(nv)
        transformed.sort()
        t_tup = tuple(transformed)
        if best is None or t_tup < best:
            best = t_tup
    return best


def generate_delta9_types():
    delta = 9
    cands = []
    for x in range(1, 1 << delta):
        w = popcount(x)
        if w >= 4 and (w & 1) == 0:
            cands.append(x)
    if len(cands) != 219:
        fail("expected 219 even-weight>=4 candidates for delta=9")

    levels = {0: {canonical_code_form(delta, ()): ()}}
    for k in range(5):
        nxt = {}
        for _, basis in levels[k].items():
            span = [0]
            for b in basis:
                span = span + [s ^ b for s in span]
            span_set = set(span)
            for c in cands:
                if c in span_set:
                    continue
                valid = True
                for s in span:
                    x = s ^ c
                    if x != 0:
                        wx = popcount(x)
                        if wx < 4 or (wx & 1) != 0:
                            valid = False
                            break
                if valid:
                    nb = basis + (c,)
                    cf = canonical_code_form(delta, nb)
                    if cf not in nxt:
                        nxt[cf] = nb
        levels[k + 1] = nxt

    counts = [len(levels[k]) for k in range(6)]
    if counts != [1, 3, 6, 6, 3, 0]:
        fail("unexpected delta=9 class counts")

    dual_map = {}
    for k in range(5):
        for cf, basis in levels[k].items():
            dw = dual_weight_dist(delta, basis)
            dual_map.setdefault((k, dw), []).append(cf)
    if len(dual_map) != 18:
        fail("expected 18 distinct dual types for delta=9")

    return sorted([key[1] for key in dual_map.keys()], key=lambda x: (-x[1], x[0]))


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


LCM_TAB = {1: 1, 2: 2, 3: 6, 4: 12, 5: 60, 6: 60, 7: 420, 8: 840, 9: 2520}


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


def main():
    TYPES[9] = generate_delta9_types()

    # Theorem 2.1: Universal Odd-Redundancy Case-2 Wall (r = 2m + 1, n = t = 2^m)
    # and Exact +2^(2m) Jump at n = t = 2^m + 1, plus Even-Redundancy Wall (r = 2m, n = 2^(m-1) + 5).
    for m_idx in (4, 5, 6, 7):
        r_odd = 2 * m_idx + 1
        n_wall = 1 << m_idx
        s2_wall = n_wall * (n_wall + 1) * (1 << (r_odd - 2))
        c2_d1 = s2_case2_subspace_rigidity(r_odd, n_wall, 3, n_wall, 1) - s2_wall
        if c2_d1 >= 0:
            fail("expected negative c2 at d=1 m=" + str(m_idx))
        for d in (5, 9, 15):
            c2_w = s2_case2_subspace_rigidity(r_odd, n_wall, 3, n_wall, d) - s2_wall
            if c2_w != 0:
                fail("odd wall failed at m=" + str(m_idx) + " d=" + str(d))
        n_jump = n_wall + 1
        s2_jump = n_jump * (n_jump + 1) * (1 << (r_odd - 2))
        c2_j = s2_case2_subspace_rigidity(r_odd, n_jump, 3, n_jump, 9) - s2_jump
        if c2_j != (1 << (2 * m_idx)):
            fail("odd +2^(2m) jump failed at m=" + str(m_idx) + ": got " + str(c2_j))

    expected_even = {4: -96, 5: -1600, 6: -14976}
    for m_idx, exp_val in expected_even.items():
        r_even = 2 * m_idx
        n_ew = (1 << (m_idx - 1)) + 5
        s2_ew = n_ew * (n_ew + 1) * (1 << (r_even - 2))
        # Direct closed-form check: 2^(m-2) * (t - 1) * (t + 1 - 2^m)
        closed = (1 << (m_idx - 2)) * (n_ew - 1) * (n_ew + 1 - (1 << m_idx))
        c2_ew = s2_case2_subspace_rigidity(r_even, n_ew, 3, n_ew, 20) - s2_ew
        if closed != exp_val or c2_ew != exp_val:
            fail("even wall mismatch at m=" + str(m_idx))
    sys.stdout.write(
        "[OK] Theorem 2.1: Universal odd wall c2=0 at r=2m+1, n=t=2^m (m=4..7), exact +2^(2m) jump at n=t=2^m+1, and even-r closed-form wall (-96, -1600, -14976) verified\n"
    )

    # Theorem 2.2: Sharp Analytic Exclusion at r = 13 (n_0(13) <= 65 = 2^6 + 1)
    if continuous_2nd_moment_cap(13, 96, 3) >= 96:
        fail("expected continuous 2nd moment exclusion at r=13 n=96")
    if continuous_2nd_moment_cap(13, 95, 3) != 95:
        fail("expected t_cont(13,95)=95")

    r13_maxd = {}
    for n in range(65, 96):
        tc = continuous_2nd_moment_cap(13, n, 3)
        max_d = 0
        for t in range(n, tc + 1):
            s2 = t * (t + 1) * (1 << 11)
            s3 = t * t * (t + 3) * (1 << 10)
            d_req = None
            for d in range(1, 10):
                c1 = s3 - max_psi_sum(13, n, 3, t, t - d - 1)
                c2 = s2_case2_subspace_rigidity(13, n, 3, t, d) - s2
                if c1 > 0 and c2 > 0:
                    d_req = d
                    break
            if d_req is None:
                fail("Case1/2 failed at r=13 n=" + str(n) + " t=" + str(t))
            if d_req > max_d:
                max_d = d_req
            for dd in range(1, d_req + 1):
                for mv, sh in TYPES[dd]:
                    if delta_type_excess(13, n, 3, t, dd, t, mv, sh) <= 0:
                        fail("type survived at r=13 n=" + str(n) + " t=" + str(t) + " delta=" + str(dd))
        r13_maxd[n] = max_d

    if (
        r13_maxd[65] != 9
        or r13_maxd[66] != 8
        or r13_maxd[67] != 6
        or r13_maxd[68] != 5
        or r13_maxd[69] != 2
        or any(r13_maxd[n] != 1 for n in range(70, 96))
    ):
        fail("unexpected r=13 max_D ladder")
    sys.stdout.write(
        "[OK] Theorem 2.2: r=13 analytic exclusion verified for all n in [65,95] (max_D: 70..95 -> 1, 69 -> 2, 68 -> 5, 67 -> 6, 66 -> 8, 65 -> 9) and n>=96 by 2nd moment => n_0(13) <= 65\n"
    )

    # Theorem 2.3: Analytic Exclusion at r = 14 (n_0(14) <= 93)
    if continuous_2nd_moment_cap(14, 133, 3) >= 133:
        fail("expected continuous 2nd moment exclusion at r=14 n=133")
    if continuous_2nd_moment_cap(14, 132, 3) != 134:
        fail("expected t_cont(14,132)=134")

    r14_maxd = {}
    for n in range(93, 133):
        tc = continuous_2nd_moment_cap(14, n, 3)
        max_d = 0
        for t in range(n, tc + 1):
            s2 = t * (t + 1) * (1 << 12)
            s3 = t * t * (t + 3) * (1 << 11)
            d_req = None
            for d in range(1, 10):
                c1 = s3 - max_psi_sum(14, n, 3, t, t - d - 1)
                c2 = s2_case2_subspace_rigidity(14, n, 3, t, d) - s2
                if c1 > 0 and c2 > 0:
                    d_req = d
                    break
            if d_req is None:
                fail("Case1/2 failed at r=14 n=" + str(n) + " t=" + str(t))
            if d_req > max_d:
                max_d = d_req
            for dd in range(1, d_req + 1):
                for mv, sh in TYPES[dd]:
                    if delta_type_excess(14, n, 3, t, dd, t, mv, sh) <= 0:
                        fail("type survived at r=14 n=" + str(n) + " t=" + str(t) + " delta=" + str(dd))
        r14_maxd[n] = max_d

    if (
        r14_maxd[93] != 9
        or r14_maxd[94] != 9
        or r14_maxd[95] != 9
        or r14_maxd[96] != 2
        or any(r14_maxd[n] != 1 for n in range(97, 133))
    ):
        fail("unexpected r=14 max_D ladder")
    sys.stdout.write(
        "[OK] Theorem 2.3: r=14 analytic exclusion verified for all n in [93,132] (max_D: 97..132 -> 1, 96 -> 2, 95..93 -> 9) and n>=133 by 2nd moment => n_0(14) <= 93\n"
    )

    # Theorem 2.4: Non-Monotone t-Threshold Window at r = 14, n = 92 (D = 9)
    expected_92 = {
        92: (106628, 164864),
        96: (653952, 196608),
        97: (919668, -6356),
        98: (967532, -6478),
        99: (1258556, 1580),
        100: (1308972, 1620),
    }
    for t_val, (ec1, ec2) in expected_92.items():
        s2 = t_val * (t_val + 1) * (1 << 12)
        s3 = t_val * t_val * (t_val + 3) * (1 << 11)
        c1 = s3 - max_psi_sum(14, 92, 3, t_val, t_val - 10)
        c2 = s2_case2_subspace_rigidity(14, 92, 3, t_val, 9) - s2
        if (c1, c2) != (ec1, ec2):
            fail("unexpected r=14 n=92 window value at t=" + str(t_val))
    sys.stdout.write(
        "[OK] Theorem 2.4: Non-monotone t-threshold window at [92,78,>=3] D=9 verified (c2: +196608 at t=96 -> -6356 at t=97, -6478 at t=98 -> +1580 at t=99)\n"
    )
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
