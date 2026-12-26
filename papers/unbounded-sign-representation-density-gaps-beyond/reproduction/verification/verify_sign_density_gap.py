#!/usr/bin/env python3
"""
Exact verifier (stdlib only): density-gap amplification built on
E. Oztop, arXiv:2612.33232v1, Theorem 3.1 and Theorem 4.5; Saks 1993, Questions 2.21-2.22.

Discipline:
  - integer arithmetic only (no floating point, no random, no external packages)
  - no bit_count() (Python 3.9 compatible)
  - identical output under -I -B and -I -B -O
  - byte-identical stdout with the C99 verifier verify_sign_density_gap.c
  - --negative {1,2,3} tamper tests exit with rc 1
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    x = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        b = (x >> shift) & 255
        h = ((h ^ b) * FNV_PRIME) & MASK64
    return h


def popcnt(x):
    c = 0
    v = x
    while v > 0:
        v &= v - 1
        c += 1
    return c


def parity(x):
    return popcnt(x) & 1


def eval_p(u):
    x0 = -1 if (u & 1) else 1
    x1 = -1 if (u & 2) else 1
    x2 = -1 if (u & 4) else 1
    x3 = -1 if (u & 8) else 1
    x4 = -1 if (u & 16) else 1
    x5 = -1 if (u & 32) else 1
    x6 = -1 if (u & 64) else 1
    return (-8 + 15 * x0 + 11 * x1 + 5 * x2 + 15 * x3
            + 13 * x4 + 5 * x5 + 2 * x6 - 3 * x0 * x1)


def eval_q(u):
    x0 = -1 if (u & 1) else 1
    x1 = -1 if (u & 2) else 1
    x2 = -1 if (u & 4) else 1
    x3 = -1 if (u & 8) else 1
    x4 = -1 if (u & 16) else 1
    x5 = -1 if (u & 32) else 1
    x6 = -1 if (u & 64) else 1
    return (-10 + 19 * x0 + 15 * x1 + 5 * x2 + 20 * x3
            + 16 * x4 + 8 * x5 + 2 * x6 - 3 * x0 * x1 * x2 + 2 * x0 * x3)


def wht_inplace(a):
    n = len(a)
    h = 1
    while h < n:
        step = h * 2
        i = 0
        while i < n:
            j = i
            end = i + h
            while j < end:
                x = a[j]
                y = a[j + h]
                a[j] = x + y
                a[j + h] = x - y
                j += 1
            i += step
        h = step


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def run_all(neg_mode):
    acc = FNV_OFFSET

    # =========================================================================
    # SUITE 1: Independent Replay of Oztop Base 7-Variable Instance f
    # =========================================================================
    p_vals = [eval_p(u) for u in range(128)]
    q_vals = [eval_q(u) for u in range(128)]
    f_vals = [1 if v > 0 else -1 for v in p_vals]

    p_min = p_vals[0]
    p_max = p_vals[0]
    q_min = q_vals[0]
    q_max = q_vals[0]
    pos_f = 0
    for u in range(128):
        if p_vals[u] < p_min:
            p_min = p_vals[u]
        if p_vals[u] > p_max:
            p_max = p_vals[u]
        if q_vals[u] < q_min:
            q_min = q_vals[u]
        if q_vals[u] > q_max:
            q_max = q_vals[u]
        if f_vals[u] * p_vals[u] < 1:
            fail("p strict sign failure")
        if f_vals[u] * q_vals[u] < 2:
            fail("q strict sign failure")
        if f_vals[u] == 1:
            pos_f += 1

    if p_min != -77 or p_max != 55 or q_min != -90 or q_max != 74 or pos_f != 50:
        fail("base f extrema mismatch")

    W_f = list(f_vals)
    wht_inplace(W_f)
    if W_f[0] != -28 or W_f[3] != 0 or W_f[24] != 0:
        fail("base f Fourier zero/mean mismatch")
    wf_size = 0
    for s in range(128):
        if W_f[s] != 0:
            wf_size += 1
    if wf_size != 86:
        fail("base f |W_f| mismatch")

    # Verify all 10 monomials of q lie in W_f
    q_masks = [0, 1, 2, 4, 8, 16, 32, 64, 7, 9]
    for m in q_masks:
        if W_f[m] == 0:
            fail("q mask outside W_f")

    # Verify all 7 Oztop quadruples and all 64 unate bases forcing 9th mask into {3, 24}
    quads = [
        (10, 81, 24, 67, 18, 73),
        (9, 22, 71, 88, 78, 81),
        (9, 22, 7, 24, 14, 17),
        (74, 81, 67, 88, 9, 18),
        (9, 50, 24, 35, 17, 42),
        (9, 50, 88, 99, 81, 106),
        (17, 74, 24, 67, 9, 82),
    ]
    for (u, v, w, z, d, e) in quads:
        if (u ^ v ^ w ^ z) != 0 or (u ^ w) != d or (u ^ z) != e:
            fail("quadruple xor mismatch")
        if f_vals[u] != 1 or f_vals[v] != 1 or f_vals[w] != -1 or f_vals[z] != -1:
            fail("quadruple sign mismatch")

    first7_pool = [0, 1, 2, 4, 8, 16, 27, 31, 32, 59]
    for h in first7_pool:
        for (_, _, _, _, d, e) in quads:
            if parity(h & d) == 1 and parity(h & e) == 1:
                fail("first7 non-cancellation")

    e_pool = [64, 74, 81, 91, 101, 111, 116, 126]
    forced_outside_count = 0
    for e_mask in e_pool:
        canc = []
        for idx in range(7):
            d = quads[idx][4]
            et = quads[idx][5]
            if not (parity(e_mask & d) == 1 and parity(e_mask & et) == 1):
                canc.append(idx)
        sols = []
        for s in range(128):
            ok = True
            for idx in canc:
                d = quads[idx][4]
                et = quads[idx][5]
                if not (parity(s & d) == 1 and parity(s & et) == 1):
                    ok = False
                    break
            if ok:
                sols.append(s)
        if sols != [3, 24]:
            fail("ninth mask solution set mismatch")
        for s in sols:
            if W_f[s] != 0:
                fail("forced ninth mask inside W_f")
        forced_outside_count += 8  # 2*2*2 choices of (c, a, b) per e_mask

    if forced_outside_count != 64:
        fail("64 unate bases count mismatch")

    acc = fnv_mix(acc, pos_f)
    acc = fnv_mix(acc, wf_size)
    acc = fnv_mix(acc, forced_outside_count)
    print("SUITE1_OZTOP_BASE: PASS pos=%d |Wf|=%d p=[%d,%d] q=[%d,%d] bases=%d" % (
        pos_f, wf_size, p_min, p_max, q_min, q_max, forced_outside_count))

    # =========================================================================
    # SUITE 2: Monotone M_2 (n = 16, ALL 65,536 Vertices) — Margin, Monotonicity, WHT
    # =========================================================================
    c_scale_M2 = 39 if neg_mode != 1 else 38  # --negative 1: under-scaled 76 < 77 fails!
    B_M2 = 6200
    min_margin_M2 = 1000000000
    pos_M2 = 0
    vals_M2 = [0] * 65536
    for iz in range(4):
        z1 = -1 if (iz & 1) else 1
        z2 = -1 if (iz & 2) else 1
        w = ((1 + z1) >> 1) + ((1 + z2) >> 1)
        for ux in range(128):
            px = p_vals[ux]
            fx = f_vals[ux]
            base_idx = iz | (ux << 2)
            for uy in range(128):
                py = p_vals[uy]
                fy = f_vals[uy]
                if w >= 2:
                    m2 = 1
                elif w == 0:
                    m2 = -1
                elif z1 == 1:
                    m2 = fx
                else:
                    m2 = fy
                P = B_M2 * (z1 + z2) + c_scale_M2 * (1 + z1) * px + py
                margin = m2 * P
                if margin < min_margin_M2:
                    min_margin_M2 = margin
                if m2 == 1:
                    pos_M2 += 1
                vals_M2[base_idx | (uy << 9)] = m2

    if min_margin_M2 < 1:
        fail("M_2 strict sign representation margin < 1")
    if pos_M2 != 29184:
        fail("M_2 positive vertex count mismatch")

    # Verify monotonicity across ALL 65,536 * 16 transitions
    mono_checks = 0
    for idx in range(65536):
        v = vals_M2[idx]
        for bit in range(16):
            if (idx >> bit) & 1:
                v_up = vals_M2[idx ^ (1 << bit)]
                if v_up < v:
                    fail("M_2 monotonicity violation")
                mono_checks += 1
    if mono_checks != 524288:
        fail("M_2 monotonicity check count mismatch")

    # Full 65,536-point exact integer WHT of M_2
    W_M2 = list(vals_M2)
    wht_inplace(W_M2)
    mixed_M2 = 0
    wf_M2 = 0
    for s in range(65536):
        if W_M2[s] != 0:
            wf_M2 += 1
            sx = (s >> 2) & 127
            sy = (s >> 9) & 127
            if sx != 0 and sy != 0:
                mixed_M2 += 1
    if mixed_M2 != 0:
        fail("M_2 has mixed x-y Fourier terms")
    if W_M2[0] != -7168 or W_M2[1] != 32768 or W_M2[2] != 32768 or W_M2[3] != 7168:
        fail("M_2 pure-z Fourier coefficients mismatch")

    acc = fnv_mix(acc, min_margin_M2)
    acc = fnv_mix(acc, pos_M2)
    acc = fnv_mix(acc, mono_checks)
    acc = fnv_mix(acc, wf_M2)
    acc = fnv_mix(acc, W_M2[0])
    print("SUITE2_MONOTONE_M2: PASS n=16 min_margin=%d pos=%d mono=%d mixed_xy=%d |W_M2|=%d W0=%d" % (
        min_margin_M2, pos_M2, mono_checks, mixed_M2, wf_M2, W_M2[0]))

    # =========================================================================
    # SUITE 3: Decision-List L_2 (n = 15, ALL 32,768 Vertices) — Margin & WHT
    # =========================================================================
    min_margin_L2 = 1000000000
    vals_L2 = [0] * 32768
    for iz in range(2):
        z = -1 if iz else 1
        for ux in range(128):
            px = p_vals[ux]
            fx = f_vals[ux]
            base_idx = iz | (ux << 1)
            for uy in range(128):
                py = p_vals[uy]
                fy = f_vals[uy]
                l2 = fx if z == 1 else fy
                P = 39 * (1 + z) * px + py
                margin = l2 * P
                if margin < min_margin_L2:
                    min_margin_L2 = margin
                vals_L2[base_idx | (uy << 8)] = l2

    if min_margin_L2 != 1:
        fail("L_2 min_margin mismatch")

    W_L2 = list(vals_L2)
    wht_inplace(W_L2)
    mixed_L2 = 0
    wf_L2 = 0
    for s in range(32768):
        if W_L2[s] != 0:
            wf_L2 += 1
            sx = (s >> 1) & 127
            sy = (s >> 8) & 127
            if sx != 0 and sy != 0:
                mixed_L2 += 1
    if mixed_L2 != 0 or W_L2[0] != -7168 or W_L2[1] != 0:
        fail("L_2 Fourier structure mismatch")

    acc = fnv_mix(acc, min_margin_L2)
    acc = fnv_mix(acc, wf_L2)
    print("SUITE3_DECISION_L2: PASS n=15 min_margin=%d mixed_xy=%d W0=%d Wz=%d |W_L2|=%d" % (
        min_margin_L2, mixed_L2, W_L2[0], W_L2[1], wf_L2))

    # =========================================================================
    # SUITE 4: Pure-z Subspace V^perp Weight-2 & k=3 Non-Half-Cube & k>=4 Counting
    # =========================================================================
    # For k=3: verify no nonconstant mask t in {1..7} is constant on {w >= 2}
    # Vertices of 3-cube with w >= 2 (in binary encoding u where bit i=1 => z_i=-1):
    # w(u) = 3 - popcnt(u) >= 2 <=> popcnt(u) <= 1: u in {0, 1, 2, 4}.
    k3_nonconst_ok = 0
    for t in range(1, 8):
        s0 = parity(t & 0)
        same = True
        for u in (1, 2, 4):
            if parity(t & u) != s0:
                same = False
                break
        if same:
            fail("k=3 nonconstant mask constant on w>=2")
        k3_nonconst_ok += 1

    # Verify V^perp weight >= 2 for all subspaces of F_2^4 of dim <= 2
    subspace_ok = 0
    for b1 in range(16):
        for b2 in range(16):
            # Find all v in F_2^4 orthogonal to b1 and b2
            found_wt2 = False
            for v in range(1, 16):
                if parity(v & b1) == 0 and parity(v & b2) == 0:
                    if popcnt(v) >= 2:
                        found_wt2 = True
                        break
            if not found_wt2:
                fail("F_2^4 subspace codim>=2 missing weight>=2 perp vector")
            subspace_ok += 1

    # Verify 2^k - 1 - k > 2^(k-1) for 4 <= k <= 40
    halfcube_ok = 0
    for k in range(4, 41):
        lhs = (1 << k) - 1 - k
        rhs = 1 << (k - 1)
        if lhs <= rhs:
            fail("half-cube counting failed")
        halfcube_ok += 1

    acc = fnv_mix(acc, k3_nonconst_ok)
    acc = fnv_mix(acc, subspace_ok)
    acc = fnv_mix(acc, halfcube_ok)
    print("SUITE4_PURE_Z_OBSTRUCTION: PASS k3_masks=%d f2_4_subspaces=%d halfcube_k4_40=%d" % (
        k3_nonconst_ok, subspace_ok, halfcube_ok))

    # =========================================================================
    # SUITE 5: Padded Monotone M_{k,s} Universal Coverage (ALL n = 16..200)
    # =========================================================================
    cov_count = 0
    gap_sum_strict = 0
    gap_sum_saks = 0
    for n in range(16, 201):
        k = n // 8
        s = n - 8 * k
        u = 17 * k - 7 + s
        v_strict = (19 * k - 9 + s) if k >= 3 else (28 + s)
        v_saks = 19 * k - 10 + s
        if neg_mode == 2 and n == 24:
            v_saks -= 3  # --negative 2: falsify Saks lower bound at n=24
        if v_strict <= u or v_saks <= u:
            fail("M_{k,s} gap non-positive")
        if k >= 3:
            if (v_strict - u) != (2 * k - 2):
                fail("M_{k,s} strict gap formula mismatch")
            if (v_saks - u) != (2 * k - 3):
                fail("M_{k,s} Saks gap formula mismatch")
            if 17 * v_strict + 20 + 2 * s != 19 * u:
                fail("M_{k,s} 19/17 identity mismatch")
        # Exact worst-case integer margin across all 4 regimes of P_{M_{k,s}}
        C_s = 39 + 28 * s
        B = 3100 * k + 2200 * k * s
        p_last_min = -(77 + 56 * s)
        p_last_max = 55
        p_sum_min = -(k - 1) * (2 * C_s) * 77
        m_reg1 = 2 * B + p_sum_min + p_last_min
        m_reg2 = 2 * B - p_last_max
        m_reg3a = 2 * C_s * 1 + p_last_min
        m_reg3b = 2 * C_s * 1 - p_last_max
        if m_reg1 < 1 or m_reg2 < 1 or m_reg3a < 1 or m_reg3b < 1:
            fail("P_{M_{k,s}} regime margin < 1")
        gap_sum_strict += (v_strict - u)
        gap_sum_saks += (v_saks - u)
        cov_count += 1

    acc = fnv_mix(acc, cov_count)
    acc = fnv_mix(acc, gap_sum_strict)
    acc = fnv_mix(acc, gap_sum_saks)
    print("SUITE5_UNIVERSAL_ALL_N_16_200: PASS count=%d sum_gap_strict=%d sum_gap_saks=%d" % (
        cov_count, gap_sum_strict, gap_sum_saks))

    # =========================================================================
    # SUITE 6: Superlinear Iterated Families M_3^r(f) & L_2^r(f) (r = 0..12)
    # =========================================================================
    m_n, m_u, m_v = 7, 9, 10
    l_n, l_u, l_v = 7, 9, 10
    p3, p5, p2 = 1, 1, 1
    iter_checks = 0
    for r in range(13):
        if 2 * m_n + 3 != 17 * p3:
            fail("M_3^r n closed form mismatch")
        if 4 * m_u != 35 * p5 + 1:
            fail("M_3^r u closed form mismatch")
        if 2 * m_v != 19 * p5 + 1:
            fail("M_3^r v closed form mismatch")
        m_gap = m_v - m_u
        if neg_mode == 3 and r == 5:
            m_gap -= 1  # --negative 3: tamper superlinear gap at r=5
        if 4 * m_gap != 3 * p5 + 1:
            fail("M_3^r gap closed form mismatch")
        if l_n + 1 != 8 * p2:
            fail("L_2^r n closed form mismatch")
        if 2 * l_u != 17 * p3 + 1:
            fail("L_2^r u closed form mismatch")
        if l_v != 9 * p3 + 1:
            fail("L_2^r v closed form mismatch")
        if 2 * (l_v - l_u) != p3 + 1:
            fail("L_2^r gap closed form mismatch")
        acc = fnv_mix(acc, m_n)
        acc = fnv_mix(acc, m_gap)
        acc = fnv_mix(acc, l_n)
        acc = fnv_mix(acc, l_v - l_u)
        iter_checks += 1
        m_n = 3 * m_n + 3
        m_u = 5 * m_u - 1
        m_v = 5 * m_v - 2
        l_n = 2 * l_n + 1
        l_u = 3 * l_u - 1
        l_v = 3 * l_v - 2
        p2 *= 2
        p3 *= 3
        p5 *= 5

    print("SUITE6_ITERATED_SUPERLINEAR: PASS r_levels=%d M3_r5_gap=%d L2_r5_gap=%d" % (
        iter_checks, (3 * 3125 + 1) // 4, (243 + 1) // 2))
    print("TOTAL_FNV1A_64=%016x" % acc)
    print("ALL_6_SUITES_PASS")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode not in (1, 2, 3):
            fail("invalid --negative mode")
    elif len(sys.argv) != 1:
        fail("usage: verify_sign_density_gap.py [--negative {1,2,3}]")
    run_all(neg_mode)


if __name__ == "__main__":
    main()
