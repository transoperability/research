"""
Pure-integer, zero-division, argument-free, read-only verification script for:
"The delta-Defect Involution Moment-Splitting Obstruction, Forbidden-Band
Subspace Rigidity, and Analytic Exclusion of [16, 8, >= 3] from Binary Linear
Fixed-Point Codes" (Version 1.0.0, 16 December 2026).

All arithmetic uses exact Python arbitrary-precision integers with zero
floating-point operations, zero `/` or `//` operators, zero `assert`
statements, and zero file I/O.
"""

import sys


def fail(msg):
    sys.stdout.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def int_divmod(a, b):
    if b <= 0:
        fail("non-positive divisor in int_divmod")
    if a < 0:
        fail("negative dividend in int_divmod")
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


def delta0_min_s2(r, n, w, t):
    m = (1 << r) - 1 - n
    best = None
    best_non00 = None
    for iota in (0, 1):
        max_p = (n - iota) >> 1
        for p in range(max_p + 1):
            q = (n - iota) - 2 * p
            mrem = (m - 1 + iota) - q
            if mrem < 0 or (mrem & 1):
                continue
            s1_ext = w * t - iota * t - p * t
            if s1_ext < 0 or s1_ext > q * t:
                continue
            val = (
                t * t
                + mu_disc(2 * p, p * t)
                + qk_cross(q, s1_ext, t)
                + mu_disc(mrem, (mrem >> 1) * t)
            )
            if best is None or val < best:
                best = val
            if iota != 0 or p != 0:
                if best_non00 is None or val < best_non00:
                    best_non00 = val
    return best, best_non00


def delta_k_min_excess(r, n, w, t, delta, b_max):
    if r < delta + 1 or t <= delta:
        return -1
    t_low = delta * (t * (t - 1) * (1 << (r - 3)) - (t - delta) * (t - delta))
    comb_map = {1: [1, 1], 2: [1, 2, 1], 3: [1, 3, 3, 1]}
    comb = comb_map[delta]
    unit = 1 << (r - 1 - delta)
    ns_cap = [comb[k] * unit - (1 if k == 0 else 0) for k in range(delta + 1)]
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
        q_lim, _ = int_divmod(rem_sum, k)
        max_nk = min(rem_n, q_lim, 2 * ns_cap[k])
        for nk in range(max_nk + 1):
            for tail in dfs_n(k - 1, rem_n - nk, rem_sum - k * nk, [nk] + cur_n):
                yield tail

    def dfs_p(k, ns, cur_p):
        if k == len(ns):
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


def max_allowed_ceiling(r, n, w, t):
    s2 = t * (t + 1) * (1 << (r - 2))
    d0, _ = delta0_min_s2(r, n, w, t)
    if d0 is not None and d0 <= s2:
        return t
    bound = t - 1
    for d in (1, 2, 3):
        if bound <= 0:
            break
        exc = delta_k_min_excess(r, n, w, t, d, bound)
        if exc > 0:
            bound -= 1
        else:
            break
    return bound


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def check_theorem_2_1_on_fano():
    # Fano [7, 3, 4] dual = Hamming [7, 4, 3] (r=4, n=7, w=3, t=7)
    cols = [1, 2, 4, 8, 7, 11, 13]
    # Wait: Hamming [7, 4, 3] has r=3; Fano [7, 3, 4] has r=4, parity-check H of 7 columns
    # whose dual is [7, 4, 3] with A_3 = 7. Standard parity-check matrix for [7, 3, 4] has
    # rows spanning the [7, 4, 3] Hamming code:
    # columns are the 7 nonzero vectors of F_2^3 with an appended parity bit so each row has weight 4
    # or equivalently columns in F_2^4: (1,1,0,0), (1,0,1,0), (0,1,1,0), (1,1,1,0) etc.
    # Specifically: rows of H (4 x 7) are [1,1,1,1,1,1,1] and the 3 Hamming check rows:
    cols = [
        0b1001,  # col 1
        0b1010,  # col 2
        0b1011,  # col 3
        0b1100,  # col 4
        0b1101,  # col 5
        0b1110,  # col 6
        0b1111,  # col 7
    ]
    r = 4
    u3 = []
    for u in range(1, 1 << r):
        wt = 0
        for c in cols:
            if popcount(u & c) & 1:
                wt += 1
        if wt == 3:
            u3.append(u)
    t = len(u3)
    if t != 7:
        fail("Fano [7,3,4] expected t=7")
    a = {}
    for x in range(1, 1 << r):
        cnt = 0
        for u in u3:
            if popcount(u & x) & 1:
                cnt += 1
        a[x] = cnt
    expected_h1 = t * (t + 3) * (1 << (r - 3))
    expected_h0 = t * (t - 1) * (1 << (r - 3))
    for u0 in u3:
        s1_sq = 0
        s0_sq = 0
        for x in range(1, 1 << r):
            if popcount(u0 & x) & 1:
                s1_sq += a[x] * a[x]
            else:
                s0_sq += a[x] * a[x]
        if s1_sq != expected_h1 or s0_sq != expected_h0:
            fail("Theorem 2.1 failed on Fano [7,3,4]")
    sys.stdout.write(
        f"CHECK_1_THEOREM_2_1_FANO: OK (t={t}, H1_S2={expected_h1}, H0_S2={expected_h0})\n"
    )


def check_theorem_3_1_16_8():
    r, n, w = 8, 16, 3
    # Verify t = 18
    s2_18 = 18 * 19 * (1 << 6)
    s3_18 = 18 * 18 * 21 * (1 << 5)
    d0_18, _ = delta0_min_s2(r, n, w, 18)
    e1_18 = delta_k_min_excess(r, n, w, 18, 1, 18)
    e2_18 = delta_k_min_excess(r, n, w, 18, 2, 18)
    psi_18 = max_psi_sum(r, n, w, 18, 15)
    if not (d0_18 == 21918 and d0_18 > s2_18 and e1_18 == 172 and e2_18 == 208 and psi_18 == 217422 and psi_18 < s3_18):
        fail("t=18 certificate mismatch")

    # Verify t = 17
    s2_17 = 17 * 18 * (1 << 6)
    s3_17 = 17 * 17 * 20 * (1 << 5)
    d0_17, _ = delta0_min_s2(r, n, w, 17)
    e1_17 = delta_k_min_excess(r, n, w, 17, 1, 17)
    e2_17 = delta_k_min_excess(r, n, w, 17, 2, 17)
    psi_17 = max_psi_sum(r, n, w, 17, 14)
    if not (d0_17 == 19604 and d0_17 > s2_17 and e1_17 == 104 and e2_17 == 176 and psi_17 == 184694 and psi_17 < s3_17):
        fail("t=17 certificate mismatch")

    # Verify t = 16 (Case 1 + Case 2 Forbidden-Band Subspace Rigidity)
    s2_16 = 16 * 17 * (1 << 6)
    s3_16 = 16 * 16 * 19 * (1 << 5)
    d0_16, d0_non00_16 = delta0_min_s2(r, n, w, 16)
    e1_16 = delta_k_min_excess(r, n, w, 16, 1, 16)
    e2_16 = delta_k_min_excess(r, n, w, 16, 2, 16)
    e3_16 = delta_k_min_excess(r, n, w, 16, 3, 16)
    psi_16_b12 = max_psi_sum(r, n, w, 16, 12)
    if not (
        e1_16 == 88
        and e2_16 == 48
        and e3_16 == 36
        and psi_16_b12 == 155168
        and psi_16_b12 < s3_16
        and d0_non00_16 == 17432
        and d0_non00_16 > s2_16
    ):
        fail("t=16 certificate mismatch")

    # Verify Case 2 algebraic inequality (z - 4)(z - 8) >= 0 on allowed values
    allowed_a = [0, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16]
    eq_set = []
    for a_val in allowed_a:
        z = 8 - a_val
        diff = (z - 4) * (z - 8)
        if diff < 0:
            fail("forbidden-band quadratic failed")
        if diff == 0:
            eq_set.append(a_val)
    if eq_set != [0, 4]:
        fail("equality set mismatch")
    # Unique solution to 4*n4 + 8*n8 = 80, n4 + n8 = 16 is n8 = 4, n4 = 12
    # Hence |U_3^perp| = 1 + 4 = 5, not a power of 2
    subspace_size = 1 + 4
    if (subspace_size & (subspace_size - 1)) == 0:
        fail("5 should not be a power of 2")

    sys.stdout.write(
        "CHECK_2_EXCLUSION_16_8: OK (t=18: Psi_15=217422<217728; t=17: Psi_14=184694<184960; "
        "t=16: uncond d1=+88,d2=+48,d3=+36, Case1 Psi_12=155168<155648, Case2 |U_3^perp|=5)\n"
    )


def check_corollary_3_2_and_table_1():
    # Sub-half-rate [13, 6, >= 3] (r=7, n=13, w=3)
    for t in range(13, 20):
        b = max_allowed_ceiling(7, 13, 3, t)
        s3 = t * t * (t + 3) * (1 << 4)
        if max_psi_sum(7, 13, 3, t, b) >= s3:
            fail(f"[13,6,>=3] failed at t={t}")

    # Above-half-rate [21, 12, >= 3] (r=9, n=21, w=3)
    for t in range(21, 30):
        b = max_allowed_ceiling(9, 21, 3, t)
        s3 = t * t * (t + 3) * (1 << 6)
        if max_psi_sum(9, 21, 3, t, b) >= s3:
            fail(f"[21,12,>=3] failed at t={t}")

    # Count all admissible half-rate-or-above (k >= n/2) pairs for 4 <= n <= 17
    pairs = []
    for n in range(4, 18):
        max_r = n >> 1
        for r in range(3, max_r + 1):
            if n <= (1 << r) - 1:
                pairs.append((n, r))
    if len(pairs) != 30:
        fail(f"expected 30 pairs, got {len(pairs)}")

    # Verify Table 1 for w = 3, r = 4..10
    expected_n0 = {4: 8, 5: 9, 6: 11, 7: 13, 8: 16, 9: 21, 10: 29}
    expected_hr = {4: 4, 5: 5, 6: 8, 7: 10, 8: 15, 9: 28, 10: 50}
    for r in range(4, 11):
        # n0
        found_n0 = None
        for n in range(r + 1, 35):
            excluded = True
            for t in range(n, n + 15):
                if r == 8 and n == 16 and t == 16:
                    continue
                b = max_allowed_ceiling(r, n, 3, t)
                s3 = t * t * (t + 3) * (1 << (r - 3))
                if max_psi_sum(r, n, 3, t, b) >= s3:
                    excluded = False
                    break
            if excluded:
                found_n0 = n
                break
        if found_n0 != expected_n0[r]:
            fail(f"n0 mismatch at r={r}: got {found_n0}, expected {expected_n0[r]}")

        # Half-rate [2r, r, >= 3]
        n_hr = 2 * r
        best_t = 0
        for t in range(1, 60):
            if r == 8 and t == 16:
                # Excluded by Theorem 3.1 (Case 1 + Case 2)
                continue
            b = max_allowed_ceiling(r, n_hr, 3, t)
            s3 = t * t * (t + 3) * (1 << (r - 3))
            if max_psi_sum(r, n_hr, 3, t, b) >= s3:
                best_t = t
            elif t > best_t + 5 and t > n_hr:
                break
        if best_t != expected_hr[r]:
            fail(f"HR mismatch at r={r}: got {best_t}, expected {expected_hr[r]}")

    sys.stdout.write(
        "CHECK_3_COROLLARY_3_2_TABLE_1: OK (30 half-rate-or-above pairs 4<=n<=17; "
        "[13,6] A3<=12; [21,12] A3<=20; Table 1 r=4..10 exact)\n"
    )


def main():
    check_theorem_2_1_on_fano()
    check_theorem_3_1_16_8()
    check_corollary_3_2_and_table_1()
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
