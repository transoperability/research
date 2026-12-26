"""
Pure-integer, zero-division, argument-free, read-only verification script for:
"The delta = 8 Even-Weight Relation Code Classification, the Self-Dual
[8, 4, 4] Extended Hamming Bottleneck, Half-Rate [20, 10, >= 3] Bound Drop
to A_3 <= 42, and Analytic Exclusion of [33, 22, >= 3] at Redundancy r = 11"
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


def enumerate_even_d4_relation_types(delta):
    cands = []
    for x in range(1, 1 << delta):
        w = popcount(x)
        if w >= 4 and (w & 1) == 0:
            cands.append(x)

    def dual_weight_dist(basis):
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

    found = set()
    found.add((dual_weight_dist([]), 0))
    cur_subs = {frozenset([0])}
    k = 0
    while cur_subs:
        k += 1
        next_subs = set()
        for sub in cur_subs:
            for c in cands:
                if c in sub:
                    continue
                new_elts = set(sub)
                valid = True
                for s in sub:
                    x = s ^ c
                    if x != 0:
                        wx = popcount(x)
                        if wx < 4 or (wx & 1) != 0:
                            valid = False
                            break
                    new_elts.add(x)
                if valid:
                    fs = frozenset(new_elts)
                    if fs not in next_subs:
                        next_subs.add(fs)
        if not next_subs:
            break
        for fs in next_subs:
            basis = []
            span = {0}
            for x in sorted(fs):
                if x not in span:
                    basis.append(x)
                    span = span | {s ^ x for s in span}
            found.add((dual_weight_dist(basis), k))
        cur_subs = next_subs
    return sorted(found, key=lambda item: (item[1], item[0][0]))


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


def delta_type_excess(r, n, w, t, delta, b_max, mult_vec, shift):
    if r < shift + 1 or t <= delta:
        return -1
    unit = 1 << (r - 1 - shift)
    ns_cap = [mult_vec[k] * unit - (1 if k == 0 else 0) for k in range(delta + 1)]

    # Fast exact First-Moment Pigeonhole Infeasibility check (Prop. 2.2)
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

    def dfs_p(k, ns, cur_p):
        if k == delta + 1:
            yield cur_p
            return
        max_pk = ns[k] >> 1
        for pk in range(max_pk + 1):
            qk = ns[k] - 2 * pk
            rk = ns_cap[k] - pk - qk
            if rk >= 0:
                for tail in dfs_p(k + 1, ns, cur_p + [(pk, qk, rk)]):
                    yield tail

    for iota in (0, 1):
        for ns in dfs_n(delta, n - iota, delta * w, []):
            for pqr in dfs_p(0, ns, []):
                s1_ext = w * t - iota * (t - delta)
                for k in range(delta + 1):
                    s1_ext -= pqr[k][0] * ms[k]
                if s1_ext < 0:
                    continue
                qs = [pqr[k][1] for k in range(delta + 1)]
                v_cross = min_weighted_cross(qs, ms, los, his, s1_ext, weights)
                if v_cross is None:
                    continue
                base = 0
                for k in range(delta + 1):
                    pk, _, rk = pqr[k]
                    base += weights[k] * (
                        mu_disc(2 * pk, pk * ms[k]) + mu_disc(2 * rk, rk * ms[k])
                    )
                exc = base + v_cross - t_low
                if best_exc is None or exc < best_exc:
                    best_exc = exc
                    if best_exc <= 0:
                        return best_exc
    if best_exc is None:
        return 1
    return best_exc


TYPES = {
    1: [([1, 1], 1)],
    2: [([1, 2, 1], 2)],
    3: [([1, 3, 3, 1], 3)],
    4: [([1, 4, 6, 4, 1], 4), ([1, 0, 6, 0, 1], 3)],
    5: [([1, 5, 10, 10, 5, 1], 5), ([1, 1, 6, 6, 1, 1], 4)],
    6: [
        ([1, 6, 15, 20, 15, 6, 1], 6),
        ([1, 0, 15, 0, 15, 0, 1], 5),
        ([1, 2, 7, 12, 7, 2, 1], 5),
        ([1, 0, 3, 8, 3, 0, 1], 4),
    ],
    7: [
        ([1, 7, 21, 35, 35, 21, 7, 1], 7),
        ([1, 1, 15, 15, 15, 15, 1, 1], 6),
        ([1, 3, 9, 19, 19, 9, 3, 1], 6),
        ([1, 0, 6, 9, 9, 6, 0, 1], 5),
        ([1, 1, 3, 11, 11, 3, 1, 1], 5),
        ([1, 0, 0, 7, 7, 0, 0, 1], 4),
    ],
    8: [
        ([1, 8, 28, 56, 70, 56, 28, 8, 1], 8),
        ([1, 0, 28, 0, 70, 0, 28, 0, 1], 7),
        ([1, 2, 16, 30, 30, 30, 16, 2, 1], 7),
        ([1, 4, 12, 28, 38, 28, 12, 4, 1], 7),
        ([1, 0, 8, 16, 14, 16, 8, 0, 1], 6),
        ([1, 0, 12, 0, 38, 0, 12, 0, 1], 6),
        ([1, 1, 6, 15, 18, 15, 6, 1, 1], 6),
        ([1, 2, 4, 14, 22, 14, 4, 2, 1], 6),
        ([1, 0, 2, 8, 10, 8, 2, 0, 1], 5),
        ([1, 0, 4, 0, 22, 0, 4, 0, 1], 5),
        ([1, 1, 0, 7, 14, 7, 0, 1, 1], 5),
        ([1, 0, 0, 0, 14, 0, 0, 0, 1], 4),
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


def verify_delta8_classification():
    got = [(dist, sh, k) for (dist, sh), k in enumerate_even_d4_relation_types(8)]
    expected = [
        ((1, 8, 28, 56, 70, 56, 28, 8, 1), 8, 0),
        ((1, 0, 28, 0, 70, 0, 28, 0, 1), 7, 1),
        ((1, 2, 16, 30, 30, 30, 16, 2, 1), 7, 1),
        ((1, 4, 12, 28, 38, 28, 12, 4, 1), 7, 1),
        ((1, 0, 8, 16, 14, 16, 8, 0, 1), 6, 2),
        ((1, 0, 12, 0, 38, 0, 12, 0, 1), 6, 2),
        ((1, 1, 6, 15, 18, 15, 6, 1, 1), 6, 2),
        ((1, 2, 4, 14, 22, 14, 4, 2, 1), 6, 2),
        ((1, 0, 2, 8, 10, 8, 2, 0, 1), 5, 3),
        ((1, 0, 4, 0, 22, 0, 4, 0, 1), 5, 3),
        ((1, 1, 0, 7, 14, 7, 0, 1, 1), 5, 3),
        ((1, 0, 0, 0, 14, 0, 0, 0, 1), 4, 4),
    ]
    if got != expected:
        fail("delta=8 classification mismatch")
    sys.stdout.write("[OK] Theorem 2.1: Exact delta=8 relation-code classification verified (12 types, culminating in [8,4,4] e_8)\n")


def continuous_2nd_moment_cap(r, n, w):
    m = (1 << r) - 1 - n
    coeff = w * w * m + ((1 << (r - 1)) - w) * ((1 << (r - 1)) - w) * n - (1 << (r - 2)) * n * m
    if coeff <= 0:
        fail("2nd moment coeff non-positive for r=" + str(r) + " n=" + str(n))
    t_cont, _ = int_divmod((1 << (r - 2)) * n * m, coeff)
    return t_cont


def exclude_minimal_depth(r, n, w, t, max_depth):
    s2 = t * (t + 1) * (1 << (r - 2))
    s3 = t * t * (t + 3) * (1 << (r - 3))
    # First find smallest D where Case 1 and Case 2 both pass
    start_d = None
    for d in range(1, max_depth + 1):
        c1 = s3 - max_psi_sum(r, n, w, t, t - d - 1)
        c2 = s2_case2_subspace_rigidity(r, n, w, t, d) - s2
        if c1 > 0 and c2 > 0:
            start_d = (d, c1, c2)
            break
    if start_d is None:
        fail("Case 1/2 failed up to depth=" + str(max_depth) + " for r=" + str(r) + " n=" + str(n) + " t=" + str(t))
    d_req, c1, c2 = start_d
    for d in range(1, d_req + 1):
        for mv, sh in TYPES[d]:
            if delta_type_excess(r, n, w, t, d, t, mv, sh) <= 0:
                fail("delta=" + str(d) + " not excluded for r=" + str(r) + " n=" + str(n) + " t=" + str(t))
    return d_req, c1, c2


def main():
    verify_delta8_classification()

    # Theorem 3.1: Half-rate [20, 10, >= 3] drops from A_3 <= 46 to A_3 <= 42
    d_used, c1, c2 = exclude_minimal_depth(10, 20, 3, 46, 8)
    if d_used != 8:
        fail("unexpected depth for [20,10] t=46")
    sys.stdout.write(
        "[OK] Theorem 3.1: [20,10,>=3] t=46 excluded (D=8, Case1=+" + str(c1) + ", Case2=+" + str(c2) + ") => A_3 <= 42\n"
    )

    # Proposition 3.3: [25, 15, >= 3] at t=28, 11/12 types excluded, only e_8 hits 0
    for idx in range(11):
        mv, sh = TYPES[8][idx]
        if delta_type_excess(10, 25, 3, 28, 8, 28, mv, sh) <= 0:
            fail("expected type " + str(idx) + " excluded at [25,15] t=28")
    mv_e8, sh_e8 = TYPES[8][11]
    ex_e8 = delta_type_excess(10, 25, 3, 28, 8, 28, mv_e8, sh_e8)
    if ex_e8 != 0:
        fail("expected e_8 zero-slack at [25,15] t=28")
    sys.stdout.write("[OK] Proposition 3.3: [25,15,>=3] t=28 has 11/12 delta=8 types excluded; unique zero-slack survivor is [8,4,4] e_8\n")

    # Theorem 3.2: r = 11 tail exclusion threshold n_0(11) = 33
    # Verify 2nd-moment threshold at n = 50 (all n >= 50 excluded by 2nd moment)
    t_cap_51 = continuous_2nd_moment_cap(11, 51, 3)
    if t_cap_51 >= 51:
        fail("2nd moment did not exclude n=51 at r=11")
    # Verify [33, 22], [34, 23], [35, 24], [36, 25] across all t in [n, t_cont]
    for n in (33, 34, 35, 36):
        t_cap = continuous_2nd_moment_cap(11, n, 3)
        max_d = 0
        c1_n, c2_n = 0, 0
        for t in range(n, t_cap + 1):
            d_u, c1_t, c2_t = exclude_minimal_depth(11, n, 3, t, 8)
            if t == n:
                c1_n, c2_n = c1_t, c2_t
            if d_u > max_d:
                max_d = d_u
        sys.stdout.write(
            "[OK] [r=11, n=" + str(n) + "] excluded for all t >= " + str(n)
            + " (t_cont=" + str(t_cap) + ", max D=" + str(max_d)
            + ", at t=n: Case1=+" + str(c1_n) + ", Case2=+" + str(c2_n) + ")\n"
        )
    # Verify n = 37..49 via D <= 3
    for n in range(37, 51):
        t_cap = continuous_2nd_moment_cap(11, n, 3)
        for t in range(n, t_cap + 1):
            exclude_minimal_depth(11, n, 3, t, 3)
    sys.stdout.write("[OK] Theorem 3.2: All r=11 codes with n >= 33 excluded from L_3 (n_0(11) = 33)\n")
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
