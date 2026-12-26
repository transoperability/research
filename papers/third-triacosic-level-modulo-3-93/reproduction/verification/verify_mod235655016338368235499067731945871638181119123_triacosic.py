#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Third Triacosic Level Modulo 3^93:
  Thirteen New v_3 = 2 Entries in Q_27(sigma)^30, Window Completion of
  Q_729(sigma)^29 at k = 119, and Frozen Closure of Q_19683(sigma)^28

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} for adversarial negative controls (exits 1).
"""
import math
import sys

MOD_Y = 3 ** 93
MOD_D = 3 ** 90
MOD_PREV = 3 ** 92
MOD_CHK = 3 ** 94
MOD_CHK2 = 3 ** 95
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)


def check(cond, label, counts):
    if cond:
        counts[0] += 1
    else:
        counts[1] += 1
        print("FAIL:", label)


def v3(x):
    if x == 0:
        return 999
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c


def catalan(n):
    return math.comb(2 * n, n) // (n + 1)


def hensel_S_mod(N, mod):
    c3 = [0] * (N + 1)
    c3[0] = (-20) % mod
    c3[1] = 4 % mod
    c2 = [0] * (N + 1)
    c2[0] = 4 % mod
    c2[1] = 16 % mod
    c2[2] = 2 % mod
    c1 = [0] * (N + 1)
    c1[2] = (-4) % mod
    c1[3] = (-4) % mod
    c0 = [0] * (N + 1)
    c0[4] = 1 % mod
    inv4 = pow(4, -1, mod)
    p0 = [0] * (N + 1)
    r0 = [0] * (N + 1)
    P = [0] * (N + 1)
    R = [0] * (N + 1)
    P[0] = 20 % mod
    R[0] = 4 % mod
    for k in range(1, N + 1):
        s0 = sum(r0[i] * R[k - i] for i in range(k)) % mod
        r0[k] = ((c0[k] - s0) * inv4) % mod
        s1 = (
            sum(p0[i] * R[k - i] for i in range(k))
            - sum(r0[i] * P[k - i] for i in range(k + 1))
        ) % mod
        p0[k] = ((c1[k] - s1) * inv4) % mod
        P[k] = (p0[k] - c3[k]) % mod
        s2 = sum(p0[i] * P[k - i] for i in range(k + 1)) % mod
        R[k] = (c2[k] - r0[k] + s2) % mod
    rho = [0] * (N + 1)
    rho[0] = 2
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv4) % mod
    return [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]


def pow_gamma_series(two_p, N, mod):
    out = [0] * (N + 1)
    out[0] = 1
    num = 1
    den = 1
    for k in range(1, N + 1):
        num *= two_p - 2 * (k - 1)
        den *= 4 * k
        while num % 3 == 0 and den % 3 == 0:
            num //= 3
            den //= 3
        out[k] = (num * pow(den, -1, mod)) % mod
    return out


def poly_mul(a, b, N, mod):
    out = [0] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        lim = min(len(b), N + 1 - i)
        for j in range(lim):
            out[i + j] = (out[i + j] + ai * b[j]) % mod
    return out


def poly_mul_dict(a, b, mod):
    out = {}
    for ia, va in a.items():
        if va == 0:
            continue
        for ib, vb in b.items():
            if vb == 0:
                continue
            idx = ia + ib
            if idx < N_SERIES:
                out[idx] = (out.get(idx, 0) + va * vb) % mod
    return {k: v for k, v in out.items() if v != 0}


def poly_pow_dict(a, e, mod):
    res = {0: 1}
    base = {k: v % mod for k, v in a.items() if v % mod != 0}
    while e > 0:
        if e & 1:
            res = poly_mul_dict(res, base, mod)
        base = poly_mul_dict(base, base, mod)
        e >>= 1
    return res


def lift_block_polys(r_start, r_target, mod):
    d = (96 // r_start) + 1
    Bk = 3 ** r_start
    P0 = 1
    F = [0] * (d + 1)
    F[0] = 1
    for j in range(1, Bk):
        if j % 3 == 0:
            continue
        P0 = (P0 * j) % mod
        ij = pow(j, -1, mod)
        for t in range(d, 0, -1):
            F[t] = (F[t] + ij * F[t - 1]) % mod

    def shift_poly(poly, c):
        res = [0] * (d + 1)
        for coef in reversed(poly):
            for t in range(d, 0, -1):
                res[t] = (res[t] * c + res[t - 1]) % mod
            res[0] = (res[0] * c + coef) % mod
        return res

    def pmul(a, b):
        res = [0] * (d + 1)
        for i in range(d + 1):
            ai = a[i]
            if ai == 0:
                continue
            for j in range(d + 1 - i):
                res[i + j] = (res[i + j] + ai * b[j]) % mod
        return res

    for k in range(r_start, r_target):
        Bk = 3 ** k
        f1 = shift_poly(F, Bk)
        f2 = shift_poly(F, (2 * Bk) % mod)
        v1, v2 = f1[0], f2[0]
        P0 = (pow(P0, 3, mod) * v1 * v2) % mod
        iv1, iv2 = pow(v1, -1, mod), pow(v2, -1, mod)
        g1 = [(x * iv1) % mod for x in f1]
        g2 = [(x * iv2) % mod for x in f2]
        F = pmul(pmul(F, g1), g2)
    return 3 ** r_target, P0, F


def main():
    mutate = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        mutate = int(sys.argv[2])

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 235655016338368235499067731945871638181119123, "MOD_Y_exact", counts)
    check(MOD_D == 8727963568087712425891397479476727340041449, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 83..94
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    exp_T = {
        83: 96533059637532836442194048086527693363427494,
        84: 12986188134685604130704438682312423760628658,
        85: 159198534382527177129050634135256575364240257,
        86: 72948535007350386571956494982786968014914333,
        87: 40730496651075991320826521570891394253526762,
        88: 87602893590806298793206248775488633672267877,
        89: 32972306812775802497811946033578747729045474,
        90: 139647417089403398814262359671627637440663184,
        91: 218199089202192810647284936986918183501036225,
        92: 209471125634105098221393539507441456160994776,
        93: 0,
        94: 0,
    }
    exp_q = {
        83: 1787649252546904378559149038639401728952361,
        84: 240484965457140817235267383005785625196827,
        85: 7312102791127692826446636408909781732321470,
        86: 5714880580476270779093041239419603818445064,
        87: 754268456501407246681972621683173967657903,
        88: 5986257591281009894301370013358523552840500,
        89: 610598274310663009218739741362569402389731,
        90: 2586063279433396274338191845770882174827096,
        91: 8404705658158537891599123498755367068188062,
        92: 3879094919150094411507287768656323262240644,
        93: 0,
        94: 0,
    }
    if mutate == 1:
        exp_T[92] = 0
    for k in range(83, 95):
        check(T[k] == exp_T[k], f"T_{k}", counts)
        check(q[k] == exp_q[k], f"q_{k}", counts)

    # 3. Catalan coefficients m = 27..33 mod 3^90
    c = {}
    for m in range(1, 35):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[27] == 627333518441020619869749607051492133529222, "c_27", counts)
    check(c[28] == 8461464248653646726152499451474618254466846, "c_28", counts)
    check(c[29] == 3112853947466125145036712406946432247477060, "c_29", counts)
    check(c[30] == 6141900288654316151553205633705845165214353, "c_30", counts)
    check(c[31] == 0 and c[32] == 0 and c[33] == 0 and c[34] == 0, "c_31_34_zero", counts)
    check(v3(c[28]) == 81 and (c[28] // (3 ** 81)) % 19683 == 19082, "c_28_unit", counts)
    check(v3(c[29]) == 84 and (c[29] // (3 ** 84)) % 729 == 260, "c_29_unit", counts)
    check(v3(c[30]) == 87 and (c[30] // (3 ** 87)) % 27 == 19, "c_30_unit", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p30 = poly_pow_dict(Q_dict, 30, 27)
    p30_prev = poly_pow_dict(Q_dict, 30, 9)
    new30 = sorted((k, v) for k, v in p30.items() if k not in p30_prev)
    exp_new30 = [
        (62, 18), (67, 18), (70, 9), (74, 9), (78, 9), (84, 18),
        (89, 9), (94, 9), (96, 18), (102, 9), (106, 9), (110, 9), (116, 9),
    ]
    if mutate == 2:
        exp_new30 = exp_new30[:-1]
    check(new30 == exp_new30, "Q27_30_new_13_entries", counts)
    check(len(p30) == 33 and min(p30) == 60 and max(p30) == 119, "Q27_30_span", counts)
    check(
        tuple(sum(1 for k in p30 if k % 3 == r) for r in (0, 1, 2)) == (18, 7, 8),
        "Q27_30_split",
        counts,
    )
    check(
        tuple(sum(1 for v in p30.values() if v3(v) == e) for e in range(3)) == (8, 12, 13),
        "Q27_30_v3",
        counts,
    )
    for k, v in new30:
        check(p30[k] == v and v3(v) == 2, f"Q27_30_entry_{k}", counts)

    p29 = poly_pow_dict(Q_dict, 29, 729)
    p29_prev = poly_pow_dict(Q_dict, 29, 243)
    new29 = sorted((k, v) for k, v in p29.items() if k not in p29_prev)
    check(new29 == [(119, 243)], "Q729_29_new_119", counts)
    check(len(p29) == 62 and min(p29) == 58 and max(p29) == 119, "Q729_29_span", counts)
    check(
        tuple(sum(1 for k in p29 if k % 3 == r) for r in (0, 1, 2)) == (20, 21, 21),
        "Q729_29_split",
        counts,
    )
    check(
        tuple(sum(1 for v in p29.values() if v3(v) == e) for e in range(6))
        == (15, 13, 25, 8, 0, 1),
        "Q729_29_v3",
        counts,
    )

    p28 = poly_pow_dict(Q_dict, 28, 19683)
    check(len(p28) == 63 and min(p28) == 56 and max(p28) == 118, "Q19683_28_frozen_63", counts)
    check(
        tuple(sum(1 for k in p28 if k % 3 == r) for r in (0, 1, 2)) == (21, 21, 21),
        "Q19683_28_split_balanced",
        counts,
    )
    check(
        tuple(sum(1 for v in p28.values() if v3(v) == e) for e in range(9))
        == (9, 9, 34, 5, 4, 0, 1, 1, 0),
        "Q19683_28_v3",
        counts,
    )

    # 5. Truncation checks on 0..119
    def build_d(m_max):
        d = [0] * N_SERIES
        g_inv2 = pow_gamma_series(-1, N_SERIES, MOD_D)
        g_inv2_sq = poly_mul(g_inv2, g_inv2, N_SERIES - 1, MOD_D)
        Q_list = [q[k] % MOD_D if k >= 2 else 0 for k in range(N_SERIES)]
        Q_pow = [1] + [0] * (N_SERIES - 1)
        g_pow = g_inv2[:]
        for m in range(1, m_max + 1):
            Q_pow = poly_mul(Q_pow, Q_list, N_SERIES - 1, MOD_D)
            if m > 1:
                g_pow = poly_mul(g_pow, g_inv2_sq, N_SERIES - 1, MOD_D)
            if c[m] == 0:
                continue
            term = poly_mul(Q_pow, g_pow, N_SERIES - 1, MOD_D)
            cm = c[m]
            for k in range(N_SERIES):
                d[k] = (d[k] + cm * term[k]) % MOD_D
        return d

    d_full = build_d(33)
    expected_trunc = {
        30: (0, None, None, {}),
        29: (60, (60, 119), (20, 20, 20), {87: 42, 88: 18}),
        28: (62, (58, 119), (20, 21, 21), {84: 35, 85: 21, 86: 2, 87: 4}),
        27: (64, (56, 119), (21, 21, 22), {81: 21, 82: 23, 83: 10, 84: 7, 85: 2, 88: 1}),
    }
    for m_max, (cnt, spn, spl, vc) in expected_trunc.items():
        d_sub = build_d(m_max)
        diff = [(d_full[k] - d_sub[k]) % MOD_D for k in range(N_SERIES)]
        nz = [k for k, v in enumerate(diff) if v != 0]
        check(len(nz) == cnt, f"trunc_m{m_max}_cnt", counts)
        if cnt > 0:
            check((min(nz), max(nz)) == spn, f"trunc_m{m_max}_span", counts)
            check(
                tuple(sum(1 for k in nz if k % 3 == r) for r in (0, 1, 2)) == spl,
                f"trunc_m{m_max}_split",
                counts,
            )
            got_vc = {
                e: sum(1 for k in nz if v3(diff[k]) == e)
                for e in range(80, 91)
                if sum(1 for k in nz if v3(diff[k]) == e)
            }
            check(got_vc == vc, f"trunc_m{m_max}_v3", counts)

    # 6. Locked B_19 engine confirmation
    B, P0, F = lift_block_polys(12, 19, MOD_CHK2)
    s1 = (B * F[1]) % MOD_CHK2
    b2e2 = (B * B * F[2]) % MOD_CHK2
    defect = (s1 - b2e2) % MOD_CHK2
    if mutate == 3:
        defect = (defect + 1) % MOD_CHK2
    check(P0 % MOD_Y == 89620225750536932330776180506549471809379110, "B19_P0_mod3p93", counts)
    check(s1 % MOD_Y == 43981106290680358223306012546340011250754230, "B19_S1_mod3p93", counts)
    check(defect % MOD_Y == 0 and defect % MOD_CHK == 0, "B19_defect_zero_mod3p94", counts)
    check(defect == 2 * (3 ** 94), "B19_defect_mod3p95", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
