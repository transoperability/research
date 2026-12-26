"""
Pure-integer, zero-division, argument-free, read-only verification script for:
"Exact Classification of Even-Weight Relation Codes for delta in {5, 6, 7},
the [7, 3, 4] Simplex Relation Type, and Analytic Exclusion of [26, 16, >= 3]
from Binary Linear Fixed-Point Codes" (Version 1.0.0, 16 December 2026).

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
    """Exhaustively enumerate all dual weight distributions of binary linear
    codes R <= F_2^delta whose nonzero codewords all have even weight >= 4."""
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
    t_low = delta * (t * (t - 1) * (1 << (r - 3)) - (t - delta) * (t - delta))
    unit = 1 << (r - 1 - shift)
    ns_cap = [mult_vec[k] * unit - (1 if k == 0 else 0) for k in range(delta + 1)]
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


def verify_classification():
    expected = {
        4: [((1, 4, 6, 4, 1), 4, 0), ((1, 0, 6, 0, 1), 3, 1)],
        5: [((1, 5, 10, 10, 5, 1), 5, 0), ((1, 1, 6, 6, 1, 1), 4, 1)],
        6: [
            ((1, 6, 15, 20, 15, 6, 1), 6, 0),
            ((1, 0, 15, 0, 15, 0, 1), 5, 1),
            ((1, 2, 7, 12, 7, 2, 1), 5, 1),
            ((1, 0, 3, 8, 3, 0, 1), 4, 2),
        ],
        7: [
            ((1, 7, 21, 35, 35, 21, 7, 1), 7, 0),
            ((1, 1, 15, 15, 15, 15, 1, 1), 6, 1),
            ((1, 3, 9, 19, 19, 9, 3, 1), 6, 1),
            ((1, 0, 6, 9, 9, 6, 0, 1), 5, 2),
            ((1, 1, 3, 11, 11, 3, 1, 1), 5, 2),
            ((1, 0, 0, 7, 7, 0, 0, 1), 4, 3),
        ],
    }
    for d in (4, 5, 6, 7):
        got = [
            (dist, sh, k)
            for (dist, sh), k in enumerate_even_d4_relation_types(d)
        ]
        if got != expected[d]:
            fail("classification mismatch at delta=" + str(d))
    sys.stdout.write("[OK] Theorem 2.1: Exact relation-code classification verified (delta=4:2, 5:2, 6:4, 7:6)\n")


def check_excluded_at_depth(r, n, w, t, target_depth):
    for d in range(1, target_depth + 1):
        for mv, sh in TYPES[d]:
            if delta_type_excess(r, n, w, t, d, t, mv, sh) <= 0:
                fail("delta=" + str(d) + " not excluded for r=" + str(r) + " n=" + str(n) + " t=" + str(t))
    s2 = t * (t + 1) * (1 << (r - 2))
    s3 = t * t * (t + 3) * (1 << (r - 3))
    c1 = s3 - max_psi_sum(r, n, w, t, t - target_depth - 1)
    c2 = s2_case2_subspace_rigidity(r, n, w, t, target_depth) - s2
    if c1 <= 0 or c2 <= 0:
        fail("Case 1/2 failed for r=" + str(r) + " n=" + str(n) + " t=" + str(t))
    return c1, c2



def exclude_minimal_depth(r, n, w, t, max_depth):
    s2 = t * (t + 1) * (1 << (r - 2))
    s3 = t * t * (t + 3) * (1 << (r - 3))
    for d in range(1, max_depth + 1):
        for mv, sh in TYPES[d]:
            if delta_type_excess(r, n, w, t, d, t, mv, sh) <= 0:
                fail("delta=" + str(d) + " not excluded for r=" + str(r) + " n=" + str(n) + " t=" + str(t))
        c1 = s3 - max_psi_sum(r, n, w, t, t - d - 1)
        c2 = s2_case2_subspace_rigidity(r, n, w, t, d) - s2
        if c1 > 0 and c2 > 0:
            return d, c1, c2
    fail("not excluded up to depth=" + str(max_depth) + " for r=" + str(r) + " n=" + str(n) + " t=" + str(t))


def check_2nd_moment_cap(r, n, w, t_cap):
    m = (1 << r) - 1 - n
    s2 = (t_cap + 1) * (t_cap + 2) * (1 << (r - 2))
    lhs = mu_disc(n, w * (t_cap + 1)) + mu_disc(m, ((1 << (r - 1)) - w) * (t_cap + 1))
    if lhs <= s2:
        fail("2nd moment cap invalid at t=" + str(t_cap + 1))
    # Also verify exact continuous coefficient positivity:
    # (w^2 * m + (2^{r-1}-w)^2 * n - 2^{r-2} * n * m) > 0
    coeff = w * w * m + ((1 << (r - 1)) - w) * ((1 << (r - 1)) - w) * n - (1 << (r - 2)) * n * m
    if coeff <= 0:
        fail("2nd moment quadratic coeff non-positive")
    # Check continuous inequality for all t >= t_cap + 1:
    # coeff * (t_cap + 1) > 2^{r-2} * n * m
    if coeff * (t_cap + 1) <= (1 << (r - 2)) * n * m:
        fail("continuous 2nd moment threshold not exceeded at t=" + str(t_cap + 1))


def main():
    verify_classification()

    # Theorem 3.1: Analytic exclusion of [26, 16, >= 3] from L_3
    check_2nd_moment_cap(10, 26, 3, 60)
    # t = 26, 27, 28 via D = 7
    for t in (26, 27, 28):
        c1, c2 = check_excluded_at_depth(10, 26, 3, t, 7)
        sys.stdout.write(
            "[OK] [26,16] t=" + str(t) + " excluded (D=7, Case1=+" + str(c1) + ", Case2=+" + str(c2) + ")\n"
        )
    # t = 29..59 via D = 4
    for t in range(29, 61):
        check_excluded_at_depth(10, 26, 3, t, 4)
    sys.stdout.write("[OK] Theorem 3.1: [26,16,>=3] excluded for all t >= 26 (t=26..28 via D=7, t=29..60 via D=4, t>=61 via 2nd moment)\n")

    # Corollary 3.2: Tightened bounds
    # 1. [19,10,>=3]: A_3 <= 21 (t=22 excluded via D=5; t>=23 excluded previously)
    c1, c2 = check_excluded_at_depth(9, 19, 3, 22, 5)
    sys.stdout.write("[OK] [19,10] t=22 excluded (D=5, Case1=+" + str(c1) + ", Case2=+" + str(c2) + ") => A_3 <= 21\n")

    # 2. [18,9,>=3] (half-rate r=9): A_3 <= 25 (t=26 excluded via D=5; t>=27 excluded previously)
    c1, c2 = check_excluded_at_depth(9, 18, 3, 26, 5)
    sys.stdout.write("[OK] [18,9]  t=26 excluded (D=5, Case1=+" + str(c1) + ", Case2=+" + str(c2) + ") => A_3 <= 25\n")

    # 3. [25,15,>=3]: A_3 <= 28 (t=29 excluded via D=7; t=30..63 via D=4; t>=64 via 2nd moment)
    check_2nd_moment_cap(10, 25, 3, 64)
    c1, c2 = check_excluded_at_depth(10, 25, 3, 29, 7)
    max_d_25 = 0
    for t in range(30, 65):
        d_used, _, _ = exclude_minimal_depth(10, 25, 3, t, 7)
        if d_used > max_d_25:
            max_d_25 = d_used
    sys.stdout.write("[OK] [25,15] t=29 excluded (D=7, Case1=+" + str(c1) + ", Case2=+" + str(c2) + ") and t=30..64 (max D=" + str(max_d_25) + "), t>=65 => A_3 <= 28\n")

    # 4. [20,10,>=3] (half-rate r=10): A_3 <= 46 (t=47,48 via D=6; t=43,44,45 via D=7)
    for t in (47, 48):
        c1, c2 = check_excluded_at_depth(10, 20, 3, t, 6)
        sys.stdout.write("[OK] [20,10] t=" + str(t) + " excluded (D=6, Case1=+" + str(c1) + ", Case2=+" + str(c2) + ")\n")
    for t in (43, 44, 45):
        c1, c2 = check_excluded_at_depth(10, 20, 3, t, 7)
        sys.stdout.write("[OK] [20,10] t=" + str(t) + " excluded (D=7, Case1=+" + str(c1) + ", Case2=+" + str(c2) + ")\n")
    sys.stdout.write("[OK] Corollary 3.2: All tightened r=9,10 bounds verified.\n")
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
